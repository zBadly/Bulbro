extends GutTest
## Kalibrierung des Simulators (Phase 16, #14): gemessene Treffer je Angriff je Welle, linear dazwischen, außerhalb
## der Messwellen der Randwert; das Waffenmodell nutzt sie, sobald eine Welle bekannt ist.

const PLAYER_SCENE: PackedScene = preload("res://scenes/player/player.tscn")
const LASERPOINTER: WeaponData = preload("res://data/weapons/laserpointer.tres")


func _table() -> SimCalibration:
	var table: SimCalibration = SimCalibration.new()
	table.waves = [3, 13]
	table.targets[&"laserpointer"] = PackedFloat32Array([0.4, 0.8])
	return table


func test_interpolates_between_measured_waves() -> void:
	var table: SimCalibration = _table()
	assert_true(table.has_weapon(&"laserpointer"))
	assert_false(table.has_weapon(&"ast"))
	assert_almost_eq(table.targets_for(&"laserpointer", 3), 0.4, 0.001)
	assert_almost_eq(table.targets_for(&"laserpointer", 8), 0.6, 0.001, "Mitte")
	assert_almost_eq(table.targets_for(&"laserpointer", 1), 0.4, 0.001, "vor der ersten Messwelle")
	assert_almost_eq(table.targets_for(&"laserpointer", 30), 0.8, 0.001, "nach der letzten (Endlos)")


func test_weapon_model_uses_calibration_only_with_wave() -> void:
	GameState.start_run(81)
	var player: Player = PLAYER_SCENE.instantiate()
	add_child_autofree(player)
	var weapon: Weapon = player.weapon_slots.add_weapon(LASERPOINTER, 1)
	var formula: float = CharacterSim.weapon_model(player, weapon)["targets"]
	assert_almost_eq(formula, BalanceModel.targets_per_attack(LASERPOINTER, weapon.get_tier_stats()), 0.001, "ohne Welle feste Faktoren")
	var table: SimCalibration = CharacterSim.calibration()
	if table == null or not table.has_weapon(&"laserpointer"):
		pass_test("keine Kalibrierung vorhanden")
		return
	assert_almost_eq(float(CharacterSim.weapon_model(player, weapon, 8)["targets"]), table.targets_for(&"laserpointer", 8), 0.001,
		"mit Welle der Messwert")


func test_calibration_file_covers_all_weapons() -> void:
	var table: SimCalibration = CharacterSim.calibration()
	if table == null:
		pass_test("noch keine Kalibrierung")
		return
	for res: Resource in DataRegistry.get_all("weapons"):
		assert_true(table.has_weapon((res as WeaponData).id), "kalibriert: " + String((res as WeaponData).id))
