extends GutTest
## Phase 16, Stufe 3: neu gezeichnete Figuren (tools/make_figures.py) mit Animation (FigureAnimator), unveränderten
## Hitboxen und dem Spieler über den Gegnern.

const ENEMY_SCENE: PackedScene = preload("res://scenes/enemies/enemy.tscn")
const PLAYER_SCENE: PackedScene = preload("res://scenes/player/player.tscn")
const ANIM_CONFIG: FigureAnimConfig = preload("res://data/config/figure_anim_config.tres")
const ARENA_CONFIG: ArenaConfig = preload("res://data/config/arena_config.tres")
const TEST_PATH: String = "user://test_figures.json"
const SETTLE_FRAMES: int = 10
## Hitbox-Höhe (halbe alte Texturhöhe) der Gegner vor dem Neuzeichnen.
const OLD_HIT_HEIGHTS: Dictionary[String, float] = {
	"schattenling": 28.0, "rammkaefer": 28.0, "russspucker": 30.0, "flackerer": 32.0, "motte": 24.0,
	"kolbengolem": 75.0, "dimmer": 115.0, "brutsack": 32.0, "funkendieb": 30.0, "helmmotte": 28.0, "hetzer": 28.0,
	"russschuetze": 24.0, "schattenklotz": 34.0, "verstaerker": 32.0,
	"russmutter": 75.0, "schattenweber": 70.0, "finsternis": 115.0,
}


func _player() -> Player:
	var player: Player = PLAYER_SCENE.instantiate()
	player.rng = RandomNumberGenerator.new()
	add_child_autofree(player)
	player.apply_character(load("res://data/characters/standardbirne.tres"))
	return player


func _all_enemies() -> Array[EnemyData]:
	var out: Array[EnemyData] = []
	for file: String in DirAccess.get_files_at("res://data/enemies"):
		if file.ends_with(".tres"):
			out.append(load("res://data/enemies/" + file) as EnemyData)
	return out


func _all_characters() -> Array[CharacterData]:
	var out: Array[CharacterData] = []
	for file: String in DirAccess.get_files_at("res://data/characters"):
		if file.ends_with(".tres"):
			out.append(load("res://data/characters/" + file) as CharacterData)
	return out


func test_animator_cycles_frames_and_blinks() -> void:
	var base: Texture2D = PlaceholderTexture2D.new()
	var extra: Texture2D = PlaceholderTexture2D.new()
	var blink: Texture2D = PlaceholderTexture2D.new()
	var animator: FigureAnimator = FigureAnimator.new()
	animator.setup(base, [extra], blink)
	assert_true(animator.is_animated())
	var seen: Dictionary = {}
	var step: float = ANIM_CONFIG.blink_duration * 0.5
	var t: float = 0.0
	while t < ANIM_CONFIG.blink_interval_max * 2.0 + ANIM_CONFIG.frame_time * 4.0:
		seen[animator.advance(step)] = true
		t += step
	assert_true(seen.has(base), "Grundbild")
	assert_true(seen.has(extra), "Zusatzbild")
	assert_true(seen.has(blink), "Blinzeln")


func test_animator_without_frames_keeps_the_base() -> void:
	var base: Texture2D = PlaceholderTexture2D.new()
	var animator: FigureAnimator = FigureAnimator.new()
	var none: Array[Texture2D] = []
	animator.setup(base, none, null)
	assert_false(animator.is_animated())
	assert_eq(animator.advance(10.0), base)


func test_redrawn_enemies_keep_their_hitbox() -> void:
	var player: Player = _player()
	for id: String in OLD_HIT_HEIGHTS:
		var data: EnemyData = load("res://data/enemies/%s.tres" % id)
		assert_eq(data.hit_height, OLD_HIT_HEIGHTS[id], "%s: hit_height" % id)
		var enemy: Enemy = ENEMY_SCENE.instantiate()
		add_child_autofree(enemy)
		enemy.setup(data)
		enemy.activate(1, Vector2.ZERO, player, Rect2(), player.rng)
		enemy.set_physics_process(false)
		assert_eq(enemy.hit_height, OLD_HIT_HEIGHTS[id], "%s: Trefferhöhe wie früher" % id)
		var shape: CollisionShape2D = enemy.get_node("CollisionShape")
		assert_eq(shape.position.y, -OLD_HIT_HEIGHTS[id], "%s: Hitbox-Position wie früher" % id)


func test_animation_frames_match_the_base_texture() -> void:
	var sources: Array[Resource] = []
	sources.append_array(_all_enemies())
	sources.append_array(_all_characters())
	for data: Resource in sources:
		var base: Texture2D = data.get("texture")
		var frames: Array[Texture2D] = data.get("anim_frames")
		var blink: Texture2D = data.get("blink_texture")
		for frame: Texture2D in frames:
			assert_eq(frame.get_size(), base.get_size(), "%s: Zusatzbild deckungsgleich" % data.get("id"))
		if blink != null:
			assert_eq(blink.get_size(), base.get_size(), "%s: Blinzel-Bild deckungsgleich" % data.get("id"))


func test_redrawn_figures_are_animated() -> void:
	for id: String in OLD_HIT_HEIGHTS:
		var data: EnemyData = load("res://data/enemies/%s.tres" % id)
		assert_true(not data.anim_frames.is_empty() or data.blink_texture != null, "%s animiert" % id)
	for character: CharacterData in _all_characters():
		assert_not_null(character.blink_texture, "%s blinzelt" % character.id)
		assert_false(character.anim_frames.is_empty(), "%s bewegt sich" % character.id)


func test_swing_parts_match_the_character_texture() -> void:
	for character: CharacterData in _all_characters():
		if character.swing_texture != null:
			assert_eq(character.swing_texture.get_size(), character.texture.get_size(), "%s: Schwingteil deckungsgleich" % character.id)


func test_redrawn_weapons_keep_their_format() -> void:
	for file: String in DirAccess.get_files_at("res://data/weapons"):
		if not file.ends_with(".tres"):
			continue
		var weapon: WeaponData = load("res://data/weapons/" + file) as WeaponData
		assert_eq(weapon.texture.get_size(), Vector2(48, 48), "%s: Waffe bleibt 48 x 48" % weapon.id)
		var svg: String = FileAccess.get_file_as_string(weapon.texture.resource_path)
		assert_string_contains(svg, "make_figures.py", "%s: aus dem Baukasten erzeugt" % weapon.id)


func test_redrawn_item_icons_keep_their_format() -> void:
	for file: String in DirAccess.get_files_at("res://data/items"):
		if not file.ends_with(".tres"):
			continue
		var item: ItemData = load("res://data/items/" + file) as ItemData
		assert_eq(item.icon.get_size(), Vector2(64, 64), "%s: Icon bleibt 64 x 64" % item.id)
		var svg: String = FileAccess.get_file_as_string(item.icon.resource_path)
		assert_string_contains(svg, "make_figures.py", "%s: aus dem Baukasten erzeugt" % item.id)


func test_redrawn_ui_icons_keep_their_format() -> void:
	var sizes: Dictionary[String, Vector2] = {"res://art/ui/clock.svg": Vector2(32, 32), "res://art/ui/lock.svg": Vector2(40, 40)}
	for folder: String in ["res://art/ui/stats", "res://art/achievements"]:
		for file: String in DirAccess.get_files_at(folder):
			if file.ends_with(".svg"):
				sizes["%s/%s" % [folder, file]] = Vector2(64, 64)
	for path: String in sizes:
		assert_eq((load(path) as Texture2D).get_size(), sizes[path], "%s: Größe unverändert" % path)
		assert_string_contains(FileAccess.get_file_as_string(path), "make_figures.py", "%s: aus dem Baukasten erzeugt" % path)


func test_pickups_and_effects_come_from_the_kit() -> void:
	var paths: Array[String] = ["res://art/world/crystal.svg"]
	for folder: String in ["res://art/pickups", "res://art/fx"]:
		for file: String in DirAccess.get_files_at(folder):
			# Partikel bleiben weiße Vorlagen, die das Spiel einfärbt.
			if file.ends_with(".svg") and not file.begins_with("particle_"):
				paths.append("%s/%s" % [folder, file])
	assert_gt(paths.size(), 25, "Pickups und Effekte gefunden")
	for path: String in paths:
		assert_not_null(load(path) as Texture2D, "%s lädt" % path)
		assert_string_contains(FileAccess.get_file_as_string(path), "make_figures.py", "%s: aus dem Baukasten erzeugt" % path)


func test_pets_and_structures_are_animated() -> void:
	var animated: Array[Array] = []
	for file: String in DirAccess.get_files_at("res://data/pets"):
		if file.ends_with(".tres"):
			var pet: PetData = load("res://data/pets/" + file) as PetData
			assert_not_null(pet.blink_texture, "%s blinzelt" % pet.id)
			animated.append([pet.id, pet.texture, pet.anim_frames])
	for file: String in DirAccess.get_files_at("res://data/structures"):
		if file.ends_with(".tres"):
			var structure: StructureData = load("res://data/structures/" + file) as StructureData
			animated.append([structure.id, structure.texture, structure.anim_frames])
			if structure.mine_texture != null:
				animated.append([&"mine", structure.mine_texture, structure.mine_anim_frames])
	for entry: Array in animated:
		var frames: Array[Texture2D] = entry[2]
		assert_false(frames.is_empty(), "%s bewegt sich" % entry[0])
		for frame: Texture2D in frames:
			assert_eq(frame.get_size(), (entry[1] as Texture2D).get_size(), "%s: Wackelbild deckungsgleich" % entry[0])


func test_player_is_drawn_above_enemies_and_below_projectiles() -> void:
	var enemy: Node2D = ENEMY_SCENE.instantiate()
	var projectile: Node2D = load("res://scenes/projectiles/enemy_projectile.tscn").instantiate()
	assert_gt(ARENA_CONFIG.player_z_index, enemy.z_index, "Spieler über Gegnern")
	assert_lt(ARENA_CONFIG.player_z_index, projectile.z_index, "Treffer-Projektile bleiben sichtbar")
	enemy.free()
	projectile.free()


func test_arena_puts_the_player_on_its_layer() -> void:
	SaveManager.use_path(TEST_PATH)
	SaveManager.reset()
	GameState.character = null
	GameState.difficulty = null
	var arena: Arena = load("res://scenes/world/arena.tscn").instantiate()
	add_child(arena)
	for i: int in SETTLE_FRAMES:
		await get_tree().process_frame
	assert_eq(arena.player.z_index, ARENA_CONFIG.player_z_index, "Spieler auf eigener Ebene über den Gegnern")
	arena.queue_free()
	await get_tree().process_frame
	get_tree().paused = false
	GameState.is_run_active = false
	if FileAccess.file_exists(TEST_PATH):
		DirAccess.remove_absolute(TEST_PATH)
	SaveManager.use_path("user://test_save.json")
	SaveManager.reset()
