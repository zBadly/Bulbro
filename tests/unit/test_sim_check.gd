extends GutTest
## Abgleich Simulator gegen Spiel (Phase 16, Paket 14), Stichprobe: Einzelziel-DPS am Trainingsdummy im echten
## Spiel gegen CharacterSim.weapon_model, dazu die Gegnerzahl einer Welle gegen BalanceModel.wave_load.
## Volle Tabelle (alle Waffen, Tier I/IV, Grund- und späte Werte, alle Wellen): tools/sim_check.tscn.

const TEST_PATH: String = "user://test_sim_check.json"
const ARENA_SCENE: PackedScene = preload("res://scenes/world/arena.tscn")
const SPEED: float = 4.0
const WARMUP: float = 1.5
const MEASURE: float = 15.0
## Die volle Tabelle lag bei der Einführung überall innerhalb ±16 % (15 s je Messung, Krits streuen bei kürzeren Messungen stark).
const TOLERANCE: float = 0.25
const SAMPLES: Array[Array] = [
	["res://data/weapons/funkenpistole.tres", 1],
	["res://data/weapons/glasscherbe.tres", 4],
	["res://data/weapons/lampenhammer.tres", 4],
]
const SETTLE_FRAMES: int = 10

var _arena: Arena


func before_each() -> void:
	SaveManager.use_path(TEST_PATH)
	SaveManager.reset()
	GameState.character = load("res://data/characters/standardbirne.tres")
	GameState.starting_weapon = null
	GameState.difficulty = load("res://data/difficulties/spannung_0.tres")
	_arena = ARENA_SCENE.instantiate()
	add_child_autofree(_arena)
	for i: int in SETTLE_FRAMES:
		await get_tree().process_frame
	GameState.admin.used = true
	GameState.admin.infinite_hp = true
	SimCheck.set_speed(SPEED)


func after_each() -> void:
	SimCheck.set_speed(1.0)
	get_tree().paused = false
	GameState.is_run_active = false
	GameState.character = null
	GameState.difficulty = null
	if FileAccess.file_exists(TEST_PATH):
		DirAccess.remove_absolute(TEST_PATH)
	SaveManager.use_path("user://test_save.json")
	SaveManager.reset()


func test_weapon_dps_matches_model() -> void:
	GameState.admin.time_frozen = true
	_arena.wave_manager.clear_enemies()
	var dummy: TrainingDummy = SimCheck.add_dummy(_arena.get_node("Entities"))
	for sample: Array in SAMPLES:
		var weapon: WeaponData = load(sample[0])
		var result: Dictionary = await SimCheck.measure_weapon(_arena.player, dummy, weapon, sample[1], WARMUP, MEASURE)
		assert_gt(float(result["real"]), 0.0, "Waffe trifft den Dummy: %s" % weapon.id)
		assert_lt(absf(SimCheck.deviation(result)), TOLERANCE, "%s T%d: Modell %.1f, Spiel %.1f DPS" % [
			weapon.id, sample[1], result["model"], result["real"]])
	dummy.queue_free()


func test_game_speed_keeps_physics_step() -> void:
	assert_eq(Engine.time_scale, SPEED)
	assert_almost_eq(Engine.time_scale / Engine.physics_ticks_per_second, 1.0 / SimCheck.BASE_TICKS, 0.0001,
		"jeder Physikschritt bleibt 1/60 s lang")
