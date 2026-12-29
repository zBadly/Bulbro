extends Node
## Abgleich Simulator gegen Spiel (Phase 16, Paket 14). Spielt dieselbe Situation im echten Spiel (headless,
## beschleunigt) und vergleicht mit dem Modell des Simulators:
##   1. Waffen: Einzelziel-DPS auf den Trainingsdummy, Tier I und IV, Grundwerte und späte Werte,
##      gegen CharacterSim.weapon_model (Schaden je Treffer x Angriffe pro Sekunde).
##   2. Wellen: erschienene Gegner und ihre HP je Welle gegen BalanceModel.wave_load.
##   3. Mehrfachtreffer: Treffer je Angriff gegen eine dichte Dummy-Gruppe gegen BalanceModel.targets_per_attack.
##   4. "field": echte Wellen mit dem Simulator-Build je Waffe (nur diese Waffe, Anzahl und Tier wie im Simulator):
##      verursachter Schaden geteilt durch Angriffe x Modellschaden je Treffer = effektive Treffer je Angriff
##      (mit echter Gegnerdichte und verlorenem Überschuss-Schaden), gegen das Modell.
##   5. "defense": erlittene Trefferversuche pro Sekunde (Treffer + Ausweichen) in echten Wellen mit dem Simulator-Build,
##      für zwei Bots: "square" (läuft stur im Quadrat, pessimistisch) und "evasive" (hält Abstand zu Gegnern, kreist
##      nahe am Arenarand, weicht Projektilen aus). Passt je Bot Trefferrate, Druck-Exponent und Nahkampf-Faktor an;
##      "defense --apply" schreibt sie in data/config/sim_calibration.tres.
## Aufruf: godot --headless --path . res://tools/sim_check.tscn -- [weapons] [crowd] [waves] [spannung=0]
## (ohne Angabe alles außer "field"; "crowd" nur die Mehrfachtreffer; spacing=88 für eine lockerere Gruppe;
## "field" nur die Messung in echten Wellen, etwa 20 Minuten; "field --apply" schreibt data/config/sim_calibration.tres;
## "field weapons=a,b --set ..." misst nur diese Waffen mit geänderten Werten, ohne zu speichern;
## "field weapons=a,b --add" trägt die Messwerte dieser Waffen in die bestehende Kalibrierung ein)
## Spieltempo x SPEED mit ebenso vielen Physikschritten mehr, damit jeder Schritt gleich lang bleibt wie im Spiel.

const MAIN_SCENE: String = "res://scenes/world/main.tscn"
const CHARACTER: String = "res://data/characters/standardbirne.tres"
const DIFFICULTY_PATH: String = "res://data/difficulties/spannung_%d.tres"
const SPEED: float = 4.0
const WARMUP: float = 1.5
const MEASURE: float = 15.0
## Abweichung, ab der eine Zeile markiert wird.
const TOLERANCE: float = 0.2
## Späte Werte (etwa Welle 15 eines fokussierten Builds).
const LATE_STATS: Dictionary[StringName, float] = {
	&"melee_dmg": 40.0, &"ranged_dmg": 40.0, &"elemental_dmg": 40.0, &"engineering": 40.0,
	&"damage_pct": 60.0, &"attack_speed": 40.0, &"crit_chance": 15.0,
}
## Wellen-Abgleich: Spieler tötet alles sofort, damit das Gegnerlimit nicht greift.
const WAVE_DAMAGE_FACTOR: float = 1000.0
const WAVE_WEAPON: String = "res://data/weapons/blitzwerfer.tres"
const WAVE_WEAPON_COUNT: int = 6
## Feldmessung: Wellen, Vorlauf und Messdauer (Spielsekunden), Kreislauf des Spielers.
const FIELD_WAVES: Array[int] = [3, 8, 13, 18]
const FIELD_WARMUP: float = 6.0
const FIELD_MEASURE: float = 30.0
const CIRCLE_LEG: float = 1.2
const DIRECTIONS: Array[StringName] = [&"move_right", &"move_down", &"move_left", &"move_up"]

var arena: Node
var player: Player
var _seen: Dictionary[int, bool] = {}
var _wave_spawned: int = 0
var _wave_hp: float = 0.0
var _wave_killed: int = 0
var _spacing: float = SimCheck.CROWD_SPACING
## Feldmessung nur für diese Waffen-IDs (weapons=a,b); leer = alle.
var _only_weapons: Array = []


func _ready() -> void:
	var args: PackedStringArray = OS.get_cmdline_user_args()
	var level: int = 0
	for arg: String in args:
		if arg.begins_with("spannung="):
			level = int(arg.get_slice("=", 1))
	if "--set" in args:
		SimCheck.apply_overrides(args.slice(args.find("--set") + 1))
	for arg: String in args:
		if arg.begins_with("weapons="):
			_only_weapons = Array(arg.get_slice("=", 1).split(","))
	if "defense" in args:
		await get_tree().process_frame
		await _check_defense("--apply" in args)
		print("SIM CHECK DONE")
		get_tree().quit()
		return
	if "burn" in args:
		await get_tree().process_frame
		await _check_burn(load(DIFFICULTY_PATH % level), "--apply" in args)
		print("SIM CHECK DONE")
		get_tree().quit()
		return
	if "field" in args:
		await get_tree().process_frame
		await _check_field(load(DIFFICULTY_PATH % level))
		print("SIM CHECK DONE")
		get_tree().quit()
		return
	var only_crowd: bool = "crowd" in args
	for arg: String in args:
		if arg.begins_with("spacing="):
			_spacing = float(arg.get_slice("=", 1))
	var do_weapons: bool = "weapons" in args or only_crowd or not "waves" in args
	var do_waves: bool = "waves" in args or not ("weapons" in args or only_crowd)
	await get_tree().process_frame
	var difficulty: DifficultyData = load(DIFFICULTY_PATH % level)
	GameState.set_run_setup(load(CHARACTER), null, difficulty)
	var main: Node = load(MAIN_SCENE).instantiate()
	get_tree().root.add_child(main)
	arena = main.get_node("Arena")
	player = arena.get("player")
	await _frames(5)
	GameState.admin.used = true
	GameState.admin.infinite_hp = true
	SimCheck.set_speed(SPEED)
	if do_weapons:
		await _check_weapons(only_crowd)
	if do_waves:
		await _check_waves(difficulty)
	SimCheck.set_speed(1.0)
	print("SIM CHECK DONE")
	get_tree().quit()


# --- Waffen ---

func _check_weapons(only_crowd: bool = false) -> void:
	GameState.admin.time_frozen = true
	arena.wave_manager.clear_enemies()
	var dummy: TrainingDummy = SimCheck.add_dummy(arena.get_node("Entities"))
	var late: Array[StatModifier] = []
	for stat: StringName in LATE_STATS:
		late.append(StatModifier.create(stat, LATE_STATS[stat]))
	print("\nWaffen: Einzelziel-DPS auf den Dummy, %d s je Messung (Spiel x%.0f)" % [MEASURE, SPEED])
	print("| Waffe | Tier | Werte | Modell | Spiel | Abweichung | Treffer je Angriff (Modell) |")
	print("|---|---|---|---|---|---|---|")
	var weapons: Array[WeaponData] = []
	for res: Resource in DataRegistry.get_all("weapons"):
		weapons.append(res as WeaponData)
	weapons.sort_custom(func(a: WeaponData, b: WeaponData) -> bool: return String(a.id) < String(b.id))
	var flagged: int = 0
	var rows: int = 0
	var single_target: Array[WeaponData] = []
	if not only_crowd:
		single_target = weapons
	for weapon_data: WeaponData in single_target:
		for tier: int in [WeaponData.MIN_TIER, WeaponData.MAX_TIER]:
			for with_late: bool in [false, true]:
				if with_late:
					player.stats.add_modifiers(late)
				var result: Dictionary = await SimCheck.measure_weapon(player, dummy, weapon_data, tier, WARMUP, MEASURE)
				if with_late:
					player.stats.remove_modifiers(late)
				var deviation: float = SimCheck.deviation(result)
				var mark: String = " **" if absf(deviation) > TOLERANCE else ""
				if mark != "":
					flagged += 1
				rows += 1
				print("| %s | %d | %s | %.1f | %.1f | %+.0f %%%s | %.2f |" % [weapon_data.id, tier, "spät" if with_late else "Grund",
					result["model"], result["real"], deviation * 100.0, mark, result["targets"]])
	print("Waffen außerhalb ±%.0f %%: %d von %d Messungen" % [TOLERANCE * 100.0, flagged, rows])
	await _check_crowd(weapons, dummy)
	dummy.queue_free()
	for weapon: Weapon in player.weapon_slots.get_weapons():
		player.weapon_slots.remove_weapon(weapon)
	GameState.admin.time_frozen = false


## Mehrfachtreffer gegen eine dichte Gruppe (Tier IV, Grundwerte): echte Treffer je Angriff gegen das Modell.
func _check_crowd(weapons: Array[WeaponData], dummy: TrainingDummy) -> void:
	var crowd: Array[TrainingDummy] = []
	for i: int in SimCheck.CROWD_RING:
		crowd.append(SimCheck.add_dummy(arena.get_node("Entities")))
	print("\nMehrfachtreffer: Treffer je Angriff gegen %d Dummys im Abstand %.0f px (Tier IV, Grundwerte)" % [
		SimCheck.CROWD_RING + 1, _spacing])
	print("| Waffe | Modell | Spiel | Abweichung |")
	print("|---|---|---|---|")
	for weapon_data: WeaponData in weapons:
		var result: Dictionary = await SimCheck.measure_crowd(player, dummy, crowd, weapon_data, WeaponData.MAX_TIER, WARMUP, MEASURE, _spacing)
		var deviation: float = SimCheck.deviation(result)
		print("| %s | %.2f | %.2f | %+.0f %%%s |" % [weapon_data.id, result["model"], result["real"], deviation * 100.0,
			" **" if absf(deviation) > TOLERANCE else ""])
	for other: TrainingDummy in crowd:
		other.queue_free()


# --- Feldmessung ---

var _field_weapon: WeaponData
var _field_attacks: int = 0
var _field_damage: int = 0


func _check_field(difficulty: DifficultyData) -> void:
	var weapons: Array[WeaponData] = []
	for res: Resource in DataRegistry.get_all("weapons"):
		weapons.append(res as WeaponData)
	weapons.sort_custom(func(a: WeaponData, b: WeaponData) -> bool: return String(a.id) < String(b.id))
	if not _only_weapons.is_empty():
		weapons = weapons.filter(func(w: WeaponData) -> bool: return String(w.id) in _only_weapons)
	print("\nFeld: effektive Treffer je Angriff in echten Wellen (Simulator-Build, %s, %d s je Messung)" % [
		tr(difficulty.name_key), FIELD_MEASURE])
	print("| Waffe | Art | Welle | Waffen x Tier | Modell | Spiel | Abweichung |")
	print("|---|---|---|---|---|---|---|")
	var table: SimCalibration = SimCalibration.new()
	table.waves = FIELD_WAVES.duplicate()
	for weapon_data: WeaponData in weapons:
		var values: PackedFloat32Array = []
		for wave: int in FIELD_WAVES:
			var result: Dictionary = await _measure_field(weapon_data, wave, difficulty)
			values.append(snappedf(float(result["real"]), 0.01))
			print("| %s | %s | %d | %s | %.2f | %.2f | %+.0f %% |" % [weapon_data.id, WeaponData.Kind.keys()[weapon_data.kind],
				wave, result["build"], result["model"], result["real"], SimCheck.deviation(result) * 100.0])
		table.targets[weapon_data.id] = values
	if "--apply" in OS.get_cmdline_user_args() and _only_weapons.is_empty():
		# Nur Wellen und Treffer je Angriff ersetzen; Verteidigung (auch "human") und Brand bleiben erhalten
		var saved: SimCalibration = CharacterSim.calibration()
		if saved != null:
			saved.waves = table.waves
			saved.targets = table.targets
			table = saved
		var err: Error = ResourceSaver.save(table, CharacterSim.CALIBRATION_PATH)
		print("Kalibrierung gespeichert: %s (%s)" % [CharacterSim.CALIBRATION_PATH, error_string(err)])
	elif "--add" in OS.get_cmdline_user_args() and not _only_weapons.is_empty():
		# Neue Waffen nachtragen, ohne die übrigen Messwerte zu ändern
		var existing: SimCalibration = CharacterSim.calibration()
		for id: StringName in table.targets:
			existing.targets[id] = table.targets[id]
		var err: Error = ResourceSaver.save(existing, CharacterSim.CALIBRATION_PATH)
		print("Kalibrierung ergänzt: %s (%s)" % [CharacterSim.CALIBRATION_PATH, error_string(err)])


## Brand rechnet der Simulator getrennt: für die Messung eine Kopie der Waffe ohne Brand.
func _without_burn(weapon_data: WeaponData) -> WeaponData:
	var has_burn: bool = false
	for t: WeaponTierStats in weapon_data.tiers:
		has_burn = has_burn or t.burn_damage > 0.0
	if not has_burn:
		return weapon_data
	var copy: WeaponData = weapon_data.duplicate(true)
	for t: WeaponTierStats in copy.tiers:
		t.burn_damage = 0.0
	return copy


func _measure_field(weapon_data: WeaponData, wave: int, difficulty: DifficultyData) -> Dictionary:
	if is_instance_valid(arena):
		arena.get_parent().queue_free()
		await _frames(3)
	GameState.set_run_setup(load(CHARACTER), null, difficulty)
	var main: Node = load(MAIN_SCENE).instantiate()
	get_tree().root.add_child(main)
	arena = main.get_node("Arena")
	player = arena.get("player")
	await _frames(5)
	GameState.admin.used = true
	GameState.admin.infinite_hp = true
	# Build wie im Simulator: Wachstum bis zur Welle, Waffenzahl und Tier nach Formel, nur Kopien dieser Waffe
	weapon_data = _without_burn(weapon_data)
	var sim: CharacterSim = CharacterSim.new(self)
	var state: Dictionary = {"xp": 0.0, "level": 0, "weapon_ids": [weapon_data], "focus": {}}
	for number: int in range(2, wave + 1):
		sim.call("_grow", player, number, weapon_data, 1.0, state)
	var empty: Array[WeaponData] = []
	sim.call("_update_weapons", player, wave, weapon_data, empty, GameState.rng, state)
	var weapons: Array[Weapon] = player.weapon_slots.get_weapons()
	var model: Dictionary = CharacterSim.weapon_model(player, weapons[0])
	SimCheck.set_speed(SPEED)
	arena.wave_manager.admin_jump_to_wave(wave)
	_field_weapon = weapon_data
	var origin: StringName = DamageSource.weapon(weapon_data.id)
	var on_attack: Callable = func(weapon: Weapon, _target: Node) -> void:
		if weapon.data == _field_weapon:
			_field_attacks += 1
	var on_damage: Callable = func(from: StringName, amount: int) -> void:
		if from == origin:
			_field_damage += amount
	var wave_data: WaveData = DataRegistry.get_all("waves").filter(func(w: Resource) -> bool: return (w as WaveData).wave_number == wave)[0]
	var measure: float = minf(FIELD_MEASURE, wave_data.duration - FIELD_WARMUP - 1.0)
	await _circle(FIELD_WARMUP)
	_field_attacks = 0
	_field_damage = 0
	player.weapon_attacked.connect(on_attack)
	Events.enemy_damaged.connect(on_damage)
	await _circle(measure)
	Events.enemy_damaged.disconnect(on_damage)
	player.weapon_attacked.disconnect(on_attack)
	SimCheck.set_speed(1.0)
	var per_attack: float = float(model["per_hit"]) * maxf(1.0, _field_attacks)
	return {"model": model["targets"], "real": _field_damage / per_attack,
		"build": "%d x T%d" % [weapons.size(), weapons[0].tier]}


## Spieler läuft im Quadrat (alle CIRCLE_LEG Spielsekunden eine Vierteldrehung).
func _circle(seconds: float) -> void:
	var left: float = seconds
	var leg: float = 0.0
	var direction: int = 0
	Input.action_press(DIRECTIONS[direction])
	while left > 0.0 and GameState.phase == GameState.Phase.WAVE:
		await get_tree().physics_frame
		var step: float = 1.0 / Engine.physics_ticks_per_second * Engine.time_scale
		left -= step
		leg += step
		if leg >= CIRCLE_LEG:
			leg = 0.0
			Input.action_release(DIRECTIONS[direction])
			direction = (direction + 1) % DIRECTIONS.size()
			Input.action_press(DIRECTIONS[direction])
	Input.action_release(DIRECTIONS[direction])


# --- Brand ---

## Brand-Messung: echter Charakter mit Simulator-Build in echten Wellen; Schaden je Quelle gegen die Modell-Anteile.
## [Charakter, Startwaffe, Flammentürme]
const BURN_CASES: Array[Array] = [
	["standardbirne", "feuerzeugwerfer", 0], ["zuendkerze", "feuerzeugwerfer", 0], ["zuendkerze", "blitzwerfer", 0],
	["standardbirne", "funkenpistole", 3], ["taschenlampe", "taschenlampenstrahl", 3]]
const BURN_TOWER_ITEM: String = "res://data/items/flammenturm.tres"
const BURN_PARTS: Array[String] = ["Waffen", "Brand", "Bei Kill", "Turm-Items"]

var _burn_by_part: Dictionary[String, float] = {}
var _burn_origins: Dictionary[StringName, float] = {}


func _check_burn(difficulty: DifficultyData, apply: bool) -> void:
	print("\nBrand: Schaden pro Sekunde je Quelle in echten Wellen (Simulator-Build, %s, Spieler im Quadrat)" % tr(difficulty.name_key))
	print("| Charakter | Startwaffe | Türme | Welle | Waffen Modell / Spiel | Brand Modell / Spiel | Bei Kill Modell / Spiel | Turm Modell / Spiel | Faktor Brand / Kill / Turm |")
	print("|---|---|---|---|---|---|---|---|---|")
	var factors: Dictionary[int, Array] = {}
	var kill_factors: Dictionary[int, Array] = {}
	for case: Array in BURN_CASES:
		for wave: int in FIELD_WAVES:
			var result: Dictionary = await _measure_burn(load("res://data/characters/%s.tres" % case[0]),
				load("res://data/weapons/%s.tres" % case[1]), int(case[2]), wave, difficulty)
			var model: Dictionary = result["model"]
			var real: Dictionary = result["real"]
			var factor: float = _share_factor(model, real, "Brand")
			if float(model.get("Brand", 0.0)) > 0.5:
				var list: Array = factors.get(wave, [])
				list.append(factor)
				factors[wave] = list
			if float(model.get("Bei Kill", 0.0)) > 0.5:
				var kill_list: Array = kill_factors.get(wave, [])
				kill_list.append(_share_factor(model, real, "Bei Kill"))
				kill_factors[wave] = kill_list
			var cells: PackedStringArray = []
			for part: String in BURN_PARTS:
				cells.append("%.0f / %.0f" % [float(model.get(part, 0.0)), float(real.get(part, 0.0))])
			print("| %s | %s | %d | %d | %s | %.2f / %.2f / %.2f |" % [case[0], case[1], case[2], wave, " | ".join(cells), factor,
				_share_factor(model, real, "Bei Kill"), _share_factor(model, real, "Turm-Items")])
			print("  Herkunft im Spiel: %s" % str(result["origins"]))
	print("")
	var table: SimCalibration = CharacterSim.calibration()
	if table != null:
		table.waves = FIELD_WAVES.duplicate()
	var burn_values: PackedFloat32Array = []
	var kill_values: PackedFloat32Array = []
	# Gemessen wird gegen das aktuelle Modell (mit vorhandener Kalibrierung): neue Faktoren = alte x Messung
	for wave: int in FIELD_WAVES:
		var old_burn: float = table.factor_for(table.burn, wave) if table != null else 1.0
		var old_kill: float = table.factor_for(table.burning_kill, wave) if table != null else 1.0
		burn_values.append(snappedf(old_burn * _median(factors.get(wave, [1.0])), 0.01))
		kill_values.append(snappedf(old_kill * _median(kill_factors.get(wave, [1.0])), 0.01))
	print("Brand-Faktor je Welle (Median): %s, Explosion bei Kill: %s" % [str(burn_values), str(kill_values)])
	if apply and table != null:
		table.burn = burn_values
		table.burning_kill = kill_values
		print("Kalibrierung gespeichert: %s (%s)" % [CharacterSim.CALIBRATION_PATH, error_string(ResourceSaver.save(table, CharacterSim.CALIBRATION_PATH))])


## Faktor auf einen Modell-Anteil, mit dem sein Anteil am Gesamtschaden dem echten Anteil entspricht.
## Über Anteile statt absolute DPS, weil ein Build in lockeren Wellen nur so viel Schaden machen kann, wie Gegner-HP da ist.
func _share_factor(model: Dictionary, real: Dictionary, part: String) -> float:
	var model_total: float = 0.0
	for key: String in model:
		model_total += float(model[key])
	var real_total: float = 0.0
	for key: String in real:
		real_total += float(real[key])
	var model_part: float = float(model.get(part, 0.0))
	if model_part <= 0.0 or real_total <= 0.0:
		return 1.0
	var share: float = clampf(float(real.get(part, 0.0)) / real_total, 0.0, 0.95)
	return share * (model_total - model_part) / (1.0 - share) / model_part


func _median(values: Array) -> float:
	var sorted: Array = values.duplicate()
	sorted.sort()
	if sorted.is_empty():
		return 1.0
	if sorted.size() % 2 == 1:
		return float(sorted[sorted.size() / 2])
	return (float(sorted[sorted.size() / 2 - 1]) + float(sorted[sorted.size() / 2])) / 2.0


func _measure_burn(character: CharacterData, weapon_data: WeaponData, towers: int, wave: int, difficulty: DifficultyData) -> Dictionary:
	if is_instance_valid(arena):
		arena.get_parent().queue_free()
		await _frames(3)
	GameState.set_run_setup(character, null, difficulty)
	var main: Node = load(MAIN_SCENE).instantiate()
	get_tree().root.add_child(main)
	arena = main.get_node("Arena")
	player = arena.get("player")
	await _frames(5)
	GameState.admin.used = true
	GameState.admin.infinite_hp = true
	var sim: CharacterSim = CharacterSim.new(self)
	var state: Dictionary = {"xp": 0.0, "level": 0, "weapon_ids": [weapon_data], "focus": {}, "kills": 0.0}
	for number: int in range(2, wave + 1):
		sim.call("_grow", player, number, weapon_data, 1.0, state)
	var empty: Array[WeaponData] = []
	sim.call("_update_weapons", player, wave, weapon_data, empty, GameState.rng, state)
	var tower_item: ItemData = load(BURN_TOWER_ITEM)
	var tower_list: Array = []
	for i in towers:
		GameState.add_item(tower_item)
		player.apply_item(tower_item)
		for effect: ItemEffect in tower_item.effects:
			if effect is TowerItemEffect:
				tower_list.append((effect as TowerItemEffect).structure)
	state["towers"] = tower_list
	# Modell: dieselben Anteile wie CharacterSim._wave_core für diese Welle
	var wave_data: WaveData = DataRegistry.get_all("waves").filter(func(w: Resource) -> bool: return (w as WaveData).wave_number == wave)[0]
	var load_info: Dictionary = BalanceModel.wave_load(wave_data, difficulty)
	var density: float = maxf(0.0, 1.0 + player.stats.get_stat(Stats.ENEMIES_PCT) / CombatMath.PERCENT)
	state["wave"] = wave
	state["density"] = density
	state["kills"] = float(load_info["count"]) * density * 0.5
	var offense: Dictionary = sim.call("_offense", player, state, float(load_info["count"]) * density / wave_data.duration)
	var model: Dictionary = offense["parts"]
	SimCheck.set_speed(SPEED)
	arena.wave_manager.admin_jump_to_wave(wave)
	await _frames(2)
	if towers > 0:
		arena.towers.build_wave()
	_burn_by_part.clear()
	_burn_origins.clear()
	var weapon_origin: StringName = DamageSource.weapon(weapon_data.id)
	var on_damage: Callable = func(from: StringName, amount: int) -> void:
		_burn_origins[from] = _burn_origins.get(from, 0.0) + amount
		var part: String = "Waffen" if from == weapon_origin else ("Turm-Items" if String(from).begins_with(DamageSource.STRUCTURE) else "Bei Kill")
		_burn_by_part[part] = _burn_by_part.get(part, 0.0) + amount
	var on_burn: Callable = func(from: StringName, amount: int) -> void:
		# Brand-Ticks zählen zum Brand statt zu ihrer Quelle (Waffe, Charakter-Effekt oder Turm)
		var part: String = "Waffen" if from == weapon_origin else ("Turm-Items" if String(from).begins_with(DamageSource.STRUCTURE) else "Bei Kill")
		_burn_by_part[part] = _burn_by_part.get(part, 0.0) - amount
		_burn_by_part["Brand"] = _burn_by_part.get("Brand", 0.0) + amount
	var measure: float = minf(FIELD_MEASURE, wave_data.duration - FIELD_WARMUP - 1.0)
	await _circle(FIELD_WARMUP)
	Events.enemy_damaged.connect(on_damage)
	Events.enemy_burn_damaged.connect(on_burn)
	await _circle(measure)
	Events.enemy_burn_damaged.disconnect(on_burn)
	Events.enemy_damaged.disconnect(on_damage)
	SimCheck.set_speed(1.0)
	var real: Dictionary = {}
	for part: String in _burn_by_part:
		real[part] = _burn_by_part[part] / measure
	var origins: Dictionary = {}
	for from: StringName in _burn_origins:
		origins[String(from)] = roundi(_burn_origins[from] / measure)
	return {"model": model, "real": real, "origins": origins}


# --- Verteidigung ---

const DEFENSE_WEAPONS: Array[String] = ["funkenpistole", "laserpointer", "funkenfaust", "glasscherbe", "lampenhammer"]
const DEFENSE_DIFFICULTIES: Array[int] = [0, 3]
const DEFENSE_WAVES: Array[int] = [3, 8, 13, 18]
const BOTS: Array[StringName] = [&"square", &"evasive"]
## Ausweich-Bot: Sichtweite für Gegner und Projektile, Ring am Rand (Anteil der halben Arenagröße), Gewichte.
const EVADE_ENEMY_RADIUS: float = 260.0
const EVADE_PROJECTILE_RADIUS: float = 170.0
const EVADE_RING_SHARE: float = 0.78
const EVADE_WEIGHTS: Vector4 = Vector4(1.0, 1.2, 2.2, 3.0)
## Grenzen der Anpassung (Druck-Exponent, Nahkampf-Faktor) und Glättung für Messungen ohne Treffer.
const FIT_EXPONENTS: Vector3 = Vector3(0.3, 3.0, 0.1)
const FIT_MELEE: Vector3 = Vector3(0.5, 2.5, 0.1)
const FIT_SMOOTH: float = 0.02

var _hits: int = 0


func _check_defense(apply: bool) -> void:
	var points: Array[Dictionary] = []
	print("\nVerteidigung: Trefferversuche pro Sekunde in echten Wellen (Simulator-Build, %d s je Messung)" % FIELD_MEASURE)
	print("| Bot | Waffe | Spannung | Welle | Verhältnis DPS | Simulator alt | Spiel |")
	print("|---|---|---|---|---|---|---|")
	for bot: StringName in BOTS:
		for level: int in DEFENSE_DIFFICULTIES:
			var difficulty: DifficultyData = load(DIFFICULTY_PATH % level)
			for id: String in DEFENSE_WEAPONS:
				for wave: int in DEFENSE_WAVES:
					var point: Dictionary = await _measure_defense(load("res://data/weapons/%s.tres" % id), wave, difficulty, bot)
					points.append(point)
					print("| %s | %s | %d | %d | %.2f | %.3f | %.3f |" % [bot, id, level, wave, point["ratio"], point["predicted"], point["real"]])
	var table: SimCalibration = CharacterSim.calibration()
	for bot: StringName in BOTS:
		var fit: PackedFloat32Array = _fit_defense(points.filter(func(p: Dictionary) -> bool: return p["bot"] == bot))
		print("Bot %s: Trefferrate %.3f, Druck-Exponent %.2f, Nahkampf-Faktor %.2f (alt %.3f / %.2f / %.2f)" % [bot, fit[0], fit[1], fit[2],
			CharacterSim.HIT_COEF, CharacterSim.PRESSURE_EXPONENT, CharacterSim.MELEE_HIT_FACTOR])
		if table != null:
			table.defense[bot] = fit
	if apply and table != null:
		print("Kalibrierung gespeichert: %s (%s)" % [CharacterSim.CALIBRATION_PATH, error_string(ResourceSaver.save(table, CharacterSim.CALIBRATION_PATH))])


func _measure_defense(weapon_data: WeaponData, wave: int, difficulty: DifficultyData, bot: StringName) -> Dictionary:
	if is_instance_valid(arena):
		arena.get_parent().queue_free()
		await _frames(3)
	GameState.set_run_setup(load(CHARACTER), null, difficulty)
	var main: Node = load(MAIN_SCENE).instantiate()
	get_tree().root.add_child(main)
	arena = main.get_node("Arena")
	player = arena.get("player")
	await _frames(5)
	GameState.admin.used = true
	GameState.admin.infinite_hp = true
	var sim: CharacterSim = CharacterSim.new(self)
	var state: Dictionary = {"xp": 0.0, "level": 0, "weapon_ids": [weapon_data], "focus": {}, "overheal_dps": 0.0, "kills": 0.0}
	for number: int in range(2, wave + 1):
		sim.call("_grow", player, number, weapon_data, 1.0, state)
	var empty: Array[WeaponData] = []
	sim.call("_update_weapons", player, wave, weapon_data, empty, GameState.rng, state)
	var wave_data: WaveData = DataRegistry.get_all("waves").filter(func(w: Resource) -> bool: return (w as WaveData).wave_number == wave)[0]
	var prediction: Dictionary = sim.predict_wave(player, wave_data, difficulty, state)
	var flows: Dictionary = prediction["flows"]
	SimCheck.set_speed(SPEED)
	arena.wave_manager.admin_jump_to_wave(wave)
	var measure: float = minf(FIELD_MEASURE, wave_data.duration - FIELD_WARMUP - 1.0)
	var on_hit: Callable = func(_amount: int) -> void: _hits += 1
	var on_dodge: Callable = func() -> void: _hits += 1
	await _move(bot, FIELD_WARMUP)
	_hits = 0
	player.damaged.connect(on_hit)
	player.dodged.connect(on_dodge)
	await _move(bot, measure)
	player.damaged.disconnect(on_hit)
	player.dodged.disconnect(on_dodge)
	SimCheck.set_speed(1.0)
	return {"bot": bot, "ratio": prediction["ratio"], "predicted": flows["attempts"], "real": _hits / measure,
		"melee_share": flows["melee_share"], "relief": flows["relief"]}


## Trefferrate, Druck-Exponent und Nahkampf-Faktor so wählen, dass die vorhergesagten Versuche (log) am besten passen.
## Die Rate folgt für jeden Exponenten und Faktor geschlossen aus dem Verhältnis der Summen.
func _fit_defense(points: Array) -> PackedFloat32Array:
	var best: PackedFloat32Array = PackedFloat32Array([CharacterSim.HIT_COEF, CharacterSim.PRESSURE_EXPONENT, CharacterSim.MELEE_HIT_FACTOR])
	var best_error: float = INF
	var exponent: float = FIT_EXPONENTS.x
	while exponent <= FIT_EXPONENTS.y + 0.001:
		var melee: float = FIT_MELEE.x
		while melee <= FIT_MELEE.y + 0.001:
			var shapes: Array[float] = []
			var real_sum: float = 0.0
			var shape_sum: float = 0.0
			for point: Dictionary in points:
				var shape: float = CharacterSim.pressure_for(point["ratio"], exponent) * lerpf(1.0, melee, point["melee_share"]) * float(point["relief"])
				shapes.append(shape)
				real_sum += point["real"]
				shape_sum += shape
			var rate: float = real_sum / maxf(shape_sum, 0.0001)
			var error: float = 0.0
			for i: int in points.size():
				var predicted: float = minf(rate * shapes[i], CharacterSim.MAX_HITS_PER_SECOND)
				error += pow(log(float(points[i]["real"]) + FIT_SMOOTH) - log(predicted + FIT_SMOOTH), 2.0)
			if error < best_error:
				best_error = error
				best = PackedFloat32Array([snappedf(rate, 0.001), snappedf(exponent, 0.01), snappedf(melee, 0.01)])
			melee += FIT_MELEE.z
		exponent += FIT_EXPONENTS.z
	return best


func _move(bot: StringName, seconds: float) -> void:
	if bot == &"square":
		await _circle(seconds)
		return
	var left: float = seconds
	var tangent_sign: float = 1.0
	while left > 0.0 and GameState.phase == GameState.Phase.WAVE:
		await get_tree().physics_frame
		left -= 1.0 / Engine.physics_ticks_per_second * Engine.time_scale
		_steer(_evade_direction(tangent_sign))
	_steer(Vector2.ZERO)


## Ausweichen: weg von nahen Gegnern (stärker, je näher), quer zu anfliegenden Projektilen, entlang eines Rings
## nahe dem Arenarand kreisen und zum Ring zurückziehen.
func _evade_direction(tangent_sign: float) -> Vector2:
	var pos: Vector2 = player.global_position
	var rect: Rect2 = arena.get("config").call("get_rect")
	var center: Vector2 = rect.get_center()
	var half: Vector2 = rect.size * 0.5
	var offset: Vector2 = (pos - center) / half
	var angle: float = offset.angle()
	var ring_point: Vector2 = center + Vector2(cos(angle), sin(angle)) * half * EVADE_RING_SHARE
	var tangent: Vector2 = Vector2(-sin(angle), cos(angle)) * tangent_sign
	var to_ring: Vector2 = (ring_point - pos) / maxf(half.x, half.y)
	var away: Vector2 = Vector2.ZERO
	for enemy: Enemy in arena.wave_manager.get("_active"):
		var delta: Vector2 = pos - enemy.global_position
		var distance: float = delta.length()
		if distance < EVADE_ENEMY_RADIUS and distance > 0.01:
			away += delta / distance * pow(1.0 - distance / EVADE_ENEMY_RADIUS, 2.0)
	var dodge: Vector2 = Vector2.ZERO
	var projectiles: ObjectPool = Pools.get_pool(get_tree(), Pools.ENEMY_PROJECTILES)
	if projectiles != null:
		for node: Node in projectiles.get_active():
			var projectile: Node2D = node as Node2D
			var delta: Vector2 = pos - projectile.global_position
			var direction: Vector2 = projectile.get("_direction")
			if delta.length() < EVADE_PROJECTILE_RADIUS and direction.dot(delta) > 0.0:
				var side: Vector2 = direction.orthogonal()
				dodge += side * signf(side.dot(delta))
	var steer: Vector2 = tangent * EVADE_WEIGHTS.x + to_ring * EVADE_WEIGHTS.y * 4.0 + away * EVADE_WEIGHTS.z + dodge * EVADE_WEIGHTS.w
	return steer.normalized() if steer.length() > 0.001 else tangent


## Analoge Eingabe aus einer Richtung (die Aktionen mit Stärke drücken).
func _steer(direction: Vector2) -> void:
	for action: StringName in DIRECTIONS:
		Input.action_release(action)
	if direction.x > 0.0:
		Input.action_press(&"move_right", direction.x)
	elif direction.x < 0.0:
		Input.action_press(&"move_left", -direction.x)
	if direction.y > 0.0:
		Input.action_press(&"move_down", direction.y)
	elif direction.y < 0.0:
		Input.action_press(&"move_up", -direction.y)


# --- Wellen ---

func _check_waves(difficulty: DifficultyData) -> void:
	for weapon: Weapon in player.weapon_slots.get_weapons():
		player.weapon_slots.remove_weapon(weapon)
	for i: int in WAVE_WEAPON_COUNT:
		player.weapon_slots.add_weapon(load(WAVE_WEAPON), WeaponData.MAX_TIER)
	GameState.admin.damage_factor = WAVE_DAMAGE_FACTOR
	Events.enemy_killed.connect(func(_d: EnemyData, _p: Vector2, _i: DamageInfo) -> void: _wave_killed += 1)
	print("\nWellen: erschienene Gegner und HP (Spieler tötet sofort), %s" % tr(difficulty.name_key))
	print("| Welle | Gegner Modell | Gegner Spiel | Abw. | HP Modell | HP Spiel | Abw. | durchs Limit entfernt |")
	print("|---|---|---|---|---|---|---|---|")
	var count: int = arena.wave_manager.get_wave_count()
	for number: int in range(1, count):
		await _to_wave()
		arena.wave_manager.admin_jump_to_wave(number)
		await _frames(2)
		_seen.clear()
		_wave_spawned = 0
		_wave_hp = 0.0
		_wave_killed = 0
		var wave: WaveData = DataRegistry.get_all("waves").filter(func(w: Resource) -> bool: return (w as WaveData).wave_number == number)[0]
		while GameState.phase == GameState.Phase.WAVE and GameState.current_wave == number:
			_track_spawns()
			await get_tree().physics_frame
		var load_info: Dictionary = BalanceModel.wave_load(wave, difficulty)
		var removed: int = maxi(0, _wave_spawned - _wave_killed)
		print("| %d | %.0f | %d | %+.0f %% | %.0f | %.0f | %+.0f %% | %d |" % [number, load_info["count"], _wave_spawned,
			(_wave_spawned / maxf(load_info["count"], 1.0) - 1.0) * 100.0, load_info["hp"], _wave_hp,
			(_wave_hp / maxf(load_info["hp"], 1.0) - 1.0) * 100.0, removed])
	GameState.admin.damage_factor = 1.0


## Neue Einträge in der Liste aktiver Gegner zählen (Pool-Objekte werden wiederverwendet: neu = vorher nicht aktiv).
func _track_spawns() -> void:
	var active: Array = arena.wave_manager.get("_active")
	var now: Dictionary[int, bool] = {}
	for enemy: Enemy in active:
		var key: int = enemy.get_instance_id()
		now[key] = true
		if not _seen.has(key) and not enemy.data.is_boss:
			_wave_spawned += 1
			_wave_hp += enemy.max_hp
	_seen = now


## Kartons, Level-ups und Shop ohne Auswahl weiterschalten, bis wieder eine Welle laufen kann.
func _to_wave() -> void:
	for i: int in 400:
		match GameState.phase:
			GameState.Phase.WAVE:
				get_tree().paused = false
				return
			GameState.Phase.CRATES:
				GameState.finish_crate()
			GameState.Phase.LEVEL_UP:
				GameState.finish_level_up()
			GameState.Phase.SHOP:
				GameState.set_phase(GameState.Phase.WAVE)
		await get_tree().create_timer(0.05, true, false, true).timeout


func _frames(count: int) -> void:
	for i: int in count:
		await get_tree().process_frame
