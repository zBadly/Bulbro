extends GutTest
## Level-up-Bildschirm (Phase 16, #9): Icons aller Upgrades, Vorschau "aktuell » neu" und Anzeige "1/3" bei
## mehreren Level-ups nach einer Welle.

const PLAYER_SCENE: PackedScene = preload("res://scenes/player/player.tscn")

var _player: Player
var _screen: LevelUpScreen


func before_each() -> void:
	GameState.start_run(61)
	_player = PLAYER_SCENE.instantiate()
	add_child_autofree(_player)
	_screen = LevelUpScreen.new()
	_screen.player = _player
	add_child_autofree(_screen)


func test_every_upgrade_has_an_icon() -> void:
	for res: Resource in DataRegistry.get_all("upgrades"):
		var upgrade: UpgradeData = res as UpgradeData
		assert_not_null(upgrade.icon, "Icon: " + String(upgrade.id))


func test_preview_shows_current_and_new_value() -> void:
	var before: float = _player.stats.get_stat(Stats.ARMOR)
	var mod: StatModifier = StatModifier.create(Stats.ARMOR, 2.0)
	var text: String = Lexicon.strip_bbcode(_screen.preview_line(mod))
	assert_true(text.contains(tr("LEVEL_UP_CURRENT")))
	assert_true(text.contains(TextFormat.stat_value(Stats.ARMOR, before) + StatPanel.ARROW + TextFormat.stat_value(Stats.ARMOR, before + 2.0)),
		"aktuell » neu: " + text)


func test_batch_position_counts_level_ups_of_this_wave_end() -> void:
	GameState.pending_level_ups = 3
	assert_eq(_screen.batch_position(), Vector2i(1, 3))
	_screen.call("_on_choose", StatModifier.create(Stats.ARMOR, 1.0))
	GameState.pending_level_ups = 2
	assert_eq(_screen.batch_position(), Vector2i(2, 3), "zweite von drei")
	_screen.call("_on_choose", StatModifier.create(Stats.ARMOR, 1.0))
	GameState.pending_level_ups = 1
	assert_eq(_screen.batch_position(), Vector2i(3, 3))
	_screen.call("_on_choose", StatModifier.create(Stats.ARMOR, 1.0))
	GameState.pending_level_ups = 1
	assert_eq(_screen.batch_position(), Vector2i(1, 1), "nächstes Wellenende beginnt neu")
