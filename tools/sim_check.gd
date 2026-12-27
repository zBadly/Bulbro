extends Node
## Abgleich Simulator gegen Spiel (Phase 16, Paket 14). Spielt dieselbe Situation im echten Spiel (headless,
## beschleunigt) und vergleicht mit dem Modell des Simulators:
##   1. Waffen: Einzelziel-DPS auf den Trainingsdummy, Tier I und IV, Grundwerte und späte Werte,
##      gegen CharacterSim.weapon_model (Schaden je Treffer x Angriffe pro Sekunde).
##   2. Wellen: erschienene Gegner und ihre HP je Welle gegen BalanceModel.wave_load.
##   3. Mehrfachtreffer: Treffer je Angriff gegen eine dichte Dummy-Gruppe gegen BalanceModel.targets_per_attack.
## Aufruf: godot --headless --path . res://tools/sim_check.tscn -- [weapons] [crowd] [waves] [spannung=0]
## (ohne Angabe alles; "crowd" nur die Mehrfachtreffer; spacing=88 für eine lockerere Gruppe)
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

var arena: Node
var player: Player
var _seen: Dictionary[int, bool] = {}
var _wave_spawned: int = 0
var _wave_hp: float = 0.0
var _wave_killed: int = 0
var _spacing: float = SimCheck.CROWD_SPACING


func _ready() -> void:
	var args: PackedStringArray = OS.get_cmdline_user_args()
	var level: int = 0
	for arg: String in args:
		if arg.begins_with("spannung="):
			level = int(arg.get_slice("=", 1))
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
