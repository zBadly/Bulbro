extends GutTest
## Phase 16, UI-Paket: Bilder in allen Listen (aus der Resource, gesperrt als Silhouette) und das
## Charakter-Porträt mit Tooltip im Shop.

const PLAYER_SCENE: PackedScene = preload("res://scenes/player/player.tscn")
const TEST_PATH: String = "user://test_ui_icons.json"


func before_each() -> void:
	SaveManager.use_path(TEST_PATH)
	SaveManager.reset()


func after_each() -> void:
	if FileAccess.file_exists(TEST_PATH):
		DirAccess.remove_absolute(TEST_PATH)
	SaveManager.use_path("user://test_save.json")


func _player(id: String) -> Player:
	var player: Player = PLAYER_SCENE.instantiate()
	player.rng = RandomNumberGenerator.new()
	add_child_autofree(player)
	player.apply_character(load("res://data/characters/%s.tres" % id))
	return player


func test_icon_comes_from_the_resource() -> void:
	var character: CharacterData = load("res://data/characters/standardbirne.tres")
	assert_eq(DataIcons.of(character), character.get_portrait(), "Charakter: Porträt")
	var weapon: WeaponData = load("res://data/weapons/funkenpistole.tres")
	assert_eq(DataIcons.of(weapon), weapon.texture)
	var item: ItemData = DataRegistry.get_all("items")[0] as ItemData
	assert_eq(DataIcons.of(item), item.icon)
	var enemy: EnemyData = load("res://data/enemies/schattenling.tres")
	assert_eq(DataIcons.of(enemy), enemy.texture)
	assert_null(DataIcons.of(null))


func test_bbcode_marks_locked_entries_as_silhouette() -> void:
	var weapon: WeaponData = load("res://data/weapons/funkenpistole.tres")
	var open: String = DataIcons.bbcode_of(weapon)
	assert_string_contains(open, weapon.texture.resource_path)
	assert_false(open.contains("color="), "freigeschaltet in Originalfarben")
	assert_string_contains(DataIcons.bbcode_of(weapon, true), "color=#000000", "gesperrt als Silhouette")
	assert_eq(DataIcons.bbcode(null), "")


func test_every_list_entry_has_an_image() -> void:
	for category: String in ["weapons", "items", "pets", "enemies"]:
		for res: Resource in DataRegistry.get_all(category):
			assert_not_null(DataIcons.of(res), "%s %s ohne Bild" % [category, res.get("id")])
	for character: CharacterData in Unlocks.all_characters():
		assert_not_null(DataIcons.of(character), "%s ohne Bild" % character.id)


func test_stats_tables_show_images() -> void:
	var rows: Array[PackedStringArray] = MetaStats.character_rows()
	var locked: int = 0
	for row: PackedStringArray in rows.slice(1):
		assert_string_contains(row[0], "[img=", "Charakterzeile mit Bild")
		if row[0].contains("color=#000000"):
			locked += 1
	var expected_locked: int = 0
	for character: CharacterData in Unlocks.all_characters():
		if not Unlocks.is_unlocked(character):
			expected_locked += 1
	assert_eq(locked, expected_locked, "gesperrte Charaktere als Silhouette")
	for row: PackedStringArray in MetaStats.weapon_rows().slice(1):
		assert_string_contains(row[0], "[img=")
	for row: PackedStringArray in MetaStats.enemy_rows().slice(1):
		assert_string_contains(row[0], "[img=")


func test_history_shows_character_and_weapon_images() -> void:
	var entry: Dictionary = {"character": "standardbirne", "weapon": "funkenpistole", "date": 0, "difficulty": 0,
		"result": RunHistory.RESULT_VICTORY, "wave": 20, "top_sources": [{"source": String(DamageSource.weapon(&"funkenpistole")),
		"damage": 100, "kills": 5}]}
	assert_eq(MetaStats.history_icon(entry), (load("res://data/characters/standardbirne.tres") as CharacterData).get_portrait())
	var text: String = str(MetaStats.history_rows(entry))
	assert_string_contains(text, "funkenpistole")
	assert_string_contains(str(MetaStats.history_source_rows(entry)[1]), "[img=")


func test_character_tooltip_uses_lexicon_texts() -> void:
	var player: Player = _player("zuendkerze")
	var text: String = TooltipText.character(player)
	assert_string_contains(text, tr("CHAR_ZUENDKERZE"))
	assert_string_contains(text, tr("LEX_STATS"))
	assert_string_contains(text, TextFormat.describe_character_stats(player.character))
	for line: String in TextFormat.character_special_lines(player.character):
		assert_string_contains(text, line)


func test_character_tooltip_shows_soul_jar_progress() -> void:
	var player: Player = _player("irrlicht")
	GameState.souls.souls = 7
	var text: String = TooltipText.character(player)
	assert_string_contains(text, tr("TOOLTIP_PROGRESS"))
	assert_string_contains(text, tr("TOOLTIP_SOUL_JAR") % [7, GameState.souls.max_souls])
	GameState.souls.souls = 0


func test_stat_panel_shows_portrait_header() -> void:
	var panel: StatPanel = StatPanel.new()
	add_child_autofree(panel)
	assert_false(panel.get_header().visible, "ohne Charakter keine Kopfzeile")
	var character: CharacterData = load("res://data/characters/standardbirne.tres")
	var header: Control = panel.show_character(character)
	assert_true(header.visible)
	assert_eq(header.focus_mode, Control.FOCUS_ALL, "per Gamepad erreichbar")
