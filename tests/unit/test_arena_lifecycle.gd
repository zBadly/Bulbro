extends GutTest
## Arena verlassen, während Wartezeiten laufen (Phase 16, #15): Nach dem Wellenende und nach dem Tod wartet die
## Arena kurz. Wird sie in dieser Zeit entfernt (Szenenwechsel), darf danach nichts mehr am Spielzustand passieren.

const TEST_PATH: String = "user://test_arena_lifecycle.json"
const ARENA_SCENE: PackedScene = preload("res://scenes/world/arena.tscn")
const WAVES: WaveConfig = preload("res://data/config/wave_config.tres")
const SETTLE_FRAMES: int = 10


func before_each() -> void:
	SaveManager.use_path(TEST_PATH)
	SaveManager.reset()
	GameState.character = null
	GameState.difficulty = null


func after_each() -> void:
	get_tree().paused = false
	GameState.is_run_active = false
	if FileAccess.file_exists(TEST_PATH):
		DirAccess.remove_absolute(TEST_PATH)
	SaveManager.use_path("user://test_save.json")
	SaveManager.reset()


func _arena() -> Arena:
	var arena: Arena = ARENA_SCENE.instantiate()
	add_child(arena)
	for i: int in SETTLE_FRAMES:
		await get_tree().process_frame
	return arena


func test_leaving_during_intermission_does_not_advance() -> void:
	var arena: Arena = await _arena()
	arena.wave_manager.skip_wave()
	assert_eq(GameState.phase, GameState.Phase.POST_WAVE, "Wartezeit nach dem Wellenende")
	arena.queue_free()
	await wait_seconds(WAVES.intermission_time + 0.3)
	assert_eq(GameState.phase, GameState.Phase.POST_WAVE, "nach dem Entfernen keine Kartons/Level-ups/Shop mehr")
	assert_false(get_tree().paused, "Baum nicht von einer entfernten Arena angehalten")


func test_leaving_during_game_over_delay_is_safe() -> void:
	var arena: Arena = await _arena()
	arena.player.kill()
	arena.queue_free()
	await wait_seconds(WAVES.game_over_delay + 0.3)
	assert_eq(GameState.phase, GameState.Phase.ENDED, "Run beendet, Run-Ende-Bildschirm einer entfernten Arena bleibt aus")


## #8: Rund um die Arena liegt abgedunkelter Boden, damit die Kamera am Rand nie leere Fläche zeigt.
func test_outside_floor_covers_camera_margin() -> void:
	var arena: Arena = await _arena()
	var outside: Sprite2D = arena.get_node("OutsideFloor") as Sprite2D
	assert_not_null(outside)
	var covered: Vector2 = outside.region_rect.size
	var config: ArenaConfig = arena.config
	assert_gt(config.outside_margin, config.camera_margin, "reicht weiter als die Kamera über den Rand schaut")
	assert_eq(covered, config.size + Vector2.ONE * config.outside_margin * 2.0)
	assert_lt(outside.z_index, (arena.get_node("Floor") as Sprite2D).z_index, "liegt unter dem Arenaboden")
	arena.queue_free()
