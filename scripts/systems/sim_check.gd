class_name SimCheck
extends RefCounted
## Abgleich Simulator gegen Spiel (Phase 16, Paket 14): misst im laufenden Spiel und liefert das Simulator-Modell
## derselben Situation. Genutzt von tools/sim_check.tscn (alle Waffen und Wellen) und tests/unit/test_sim_check.gd.

const DUMMY_SCENE: PackedScene = preload("res://scenes/enemies/training_dummy.tscn")
## Abstand zum Dummy als Anteil der Reichweite (Nahkampf mindestens MIN_DISTANCE).
const DISTANCE_SHARE: float = 0.6
const MIN_DISTANCE: float = 70.0
## Gruppe für Mehrfachtreffer: Ring aus Dummys um das Ziel, Abstand etwa zwei Gegnerradien (dichte Gruppe).
const CROWD_RING: int = 6
const CROWD_SPACING: float = 44.0
const BASE_TICKS: int = 60
const BASE_MAX_STEPS: int = 8


## Spieltempo erhöhen, ohne die Physik zu verfälschen: ebenso viele Physikschritte mehr, jeder bleibt 1/60 s lang.
static func set_speed(speed: float) -> void:
	Engine.physics_ticks_per_second = roundi(BASE_TICKS * speed)
	Engine.max_physics_steps_per_frame = roundi(BASE_MAX_STEPS * speed)
	Engine.time_scale = speed


## Unbeweglicher Trainingsdummy in der Arena (Waffen zielen auf ihn wie auf Gegner).
static func add_dummy(parent: Node) -> TrainingDummy:
	var dummy: TrainingDummy = DUMMY_SCENE.instantiate()
	dummy.knockback_resistance = 1.0
	parent.add_child(dummy)
	return dummy


## Einzelziel-DPS einer Waffe: Modell (CharacterSim.weapon_model) und Messung am Dummy über `measure` Spielsekunden.
static func measure_weapon(player: Player, dummy: TrainingDummy, weapon_data: WeaponData, tier: int, warmup: float,
		measure: float) -> Dictionary:
	for old: Weapon in player.weapon_slots.get_weapons():
		player.weapon_slots.remove_weapon(old)
	var weapon: Weapon = player.weapon_slots.add_weapon(weapon_data, tier)
	await player.get_tree().process_frame
	var distance: float = maxf(MIN_DISTANCE, weapon.get_range() * DISTANCE_SHARE)
	dummy.global_position = player.global_position + Vector2(distance, 0.0)
	dummy.set_anchor(dummy.global_position)
	var model: Dictionary = CharacterSim.weapon_model(player, weapon)
	await game_seconds(player.get_tree(), warmup)
	var start: int = dummy.total_damage
	await game_seconds(player.get_tree(), measure)
	return {"model": float(model["per_hit"]) * float(model["rate"]), "real": (dummy.total_damage - start) / measure,
		"targets": model["targets"]}


## Treffer je Angriff gegen eine dichte Gruppe: Gesamtschaden aller Dummys geteilt durch den Einzelziel-Schaden
## (Modell), gegen BalanceModel.targets_per_attack. `crowd`: weitere Dummys, die measure_crowd um das Ziel stellt.
static func measure_crowd(player: Player, dummy: TrainingDummy, crowd: Array[TrainingDummy], weapon_data: WeaponData,
		tier: int, warmup: float, measure: float, spacing: float = CROWD_SPACING) -> Dictionary:
	for old: Weapon in player.weapon_slots.get_weapons():
		player.weapon_slots.remove_weapon(old)
	var weapon: Weapon = player.weapon_slots.add_weapon(weapon_data, tier)
	await player.get_tree().process_frame
	var distance: float = maxf(MIN_DISTANCE, weapon.get_range() * DISTANCE_SHARE)
	var center: Vector2 = player.global_position + Vector2(distance, 0.0)
	dummy.global_position = center
	dummy.set_anchor(center)
	for i: int in crowd.size():
		# Ring hinter und neben dem Ziel, nie zwischen Spieler und Ziel
		var angle: float = lerpf(-PI * 0.6, PI * 0.6, float(i) / maxf(1.0, crowd.size() - 1.0))
		crowd[i].global_position = center + Vector2.from_angle(angle) * spacing
		crowd[i].set_anchor(crowd[i].global_position)
	var model: Dictionary = CharacterSim.weapon_model(player, weapon)
	await game_seconds(player.get_tree(), warmup)
	var start: int = _total(dummy, crowd)
	await game_seconds(player.get_tree(), measure)
	var single: float = float(model["per_hit"]) * float(model["rate"])
	return {"model": model["targets"], "real": (_total(dummy, crowd) - start) / measure / maxf(single, 0.01)}


static func _total(dummy: TrainingDummy, crowd: Array[TrainingDummy]) -> int:
	var total: int = dummy.total_damage
	for other: TrainingDummy in crowd:
		total += other.total_damage
	return total


## Datenwerte nur für diesen Lauf ändern: "res://pfad.tres:feld.0.wert=x" je Eintrag bis zum nächsten "--"-Flag.
## Gemeinsam genutzt von balance_sim (--set) und sim_check (--set), damit Messung und Simulator dieselben Werte sehen.
static func apply_overrides(specs: PackedStringArray) -> void:
	for spec: String in specs:
		if spec.begins_with("--"):
			break
		var path: String = spec.get_slice(":", 0) + ":" + spec.get_slice(":", 1)
		var chain: PackedStringArray = spec.trim_prefix(path + ":").get_slice("=", 0).split(".")
		var text: String = spec.get_slice("=", 1)
		var target: Variant = load(path)
		for part: String in chain.slice(0, chain.size() - 1):
			target = target[int(part)] if target is Array else (target as Object).get(part)
		if target is Dictionary:
			# Dictionary-Eintrag (z. B. scalings.elemental_dmg): neu anlegen, falls er fehlt
			var dict: Dictionary = target
			var dict_key: StringName = StringName(chain[chain.size() - 1])
			var before: float = float(dict.get(dict_key, 0.0))
			dict[dict_key] = float(spec.get_slice("=", 1))
			print("Override: %s %s: %s -> %s" % [path.get_file(), ".".join(chain), str(before), str(dict[dict_key])])
			continue
		var key: String = chain[chain.size() - 1]
		var old: Variant = target[int(key)] if target is Array else (target as Object).get(key)
		var value: Variant = float(text)
		if old is bool:
			value = text == "true" or text == "1"
		elif old is int:
			value = int(text)
		elif old is StringName:
			value = StringName(text)
		if target is Array:
			target[int(key)] = value
		else:
			(target as Object).set(key, value)
		print("Override: %s %s: %s -> %s" % [path.get_file(), ".".join(chain), str(old), str(value)])


static func deviation(result: Dictionary) -> float:
	return float(result["real"]) / maxf(float(result["model"]), 0.01) - 1.0


## Wartet `seconds` Spielsekunden (Summe der Physikschritte).
static func game_seconds(tree: SceneTree, seconds: float) -> void:
	var left: float = seconds
	while left > 0.0:
		await tree.physics_frame
		left -= 1.0 / Engine.physics_ticks_per_second * Engine.time_scale
