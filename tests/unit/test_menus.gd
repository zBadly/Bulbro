extends GutTest
## Pausemenü und Optionen (Phase 16, #15): Öffnen/Schließen per Eingabe, Pause des Baums, Sperren außerhalb der
## Welle, Aufgeben, Optionen speichern und melden.

const TEST_PATH: String = "user://test_menus.json"

var _pause: PauseMenu


func before_each() -> void:
	SaveManager.use_path(TEST_PATH)
	SaveManager.reset()
	GameState.start_run(31)
	GameState.set_phase(GameState.Phase.WAVE)
	_pause = PauseMenu.new()
	add_child_autofree(_pause)


func after_each() -> void:
	get_tree().paused = false
	GameState.is_run_active = false
	if FileAccess.file_exists(TEST_PATH):
		DirAccess.remove_absolute(TEST_PATH)
	SaveManager.use_path("user://test_save.json")
	SaveManager.reset()


func _press(action: StringName) -> void:
	var event: InputEventAction = InputEventAction.new()
	event.action = action
	event.pressed = true
	Input.parse_input_event(event)
	await wait_process_frames(2)


func test_pause_key_toggles_menu_and_tree() -> void:
	watch_signals(Events)
	await _press(&"pause")
	assert_true(_pause.visible, "Menü offen")
	assert_true(get_tree().paused, "Spiel angehalten")
	assert_signal_emitted_with_parameters(Events, "pause_toggled", [true])
	await _press(&"pause")
	assert_false(_pause.visible, "Menü zu")
	assert_false(get_tree().paused, "Spiel läuft weiter")


func test_pause_only_during_waves_and_when_enabled() -> void:
	GameState.set_phase(GameState.Phase.SHOP)
	await _press(&"pause")
	assert_false(_pause.visible, "im Shop nicht")
	GameState.set_phase(GameState.Phase.WAVE)
	_pause.enabled = false
	await _press(&"pause")
	assert_false(_pause.visible, "gesperrt (z. B. Run-Ende)")


func test_give_up_closes_menu_and_signals() -> void:
	watch_signals(_pause)
	await _press(&"pause")
	_pause.call("_give_up")
	assert_false(_pause.visible)
	assert_false(get_tree().paused)
	assert_signal_emitted(_pause, "give_up_requested")


func test_options_save_and_notify_on_close() -> void:
	var options: OptionsMenu = OptionsMenu.new()
	add_child_autofree(options)
	options.open()
	assert_true(options.visible)
	var toggles: Array[Node] = options.find_children("*", "CheckButton", true, false)
	assert_gt(toggles.size(), 0, "Schalter vorhanden")
	var first: CheckButton = toggles[0] as CheckButton
	var before: bool = first.button_pressed
	first.button_pressed = not before
	assert_eq(SaveManager.get_option(SaveManager.LIGHTING_KEY, true), not before, "Licht-Schalter sofort übernommen")
	watch_signals(options)
	watch_signals(Events)
	await _press(&"ui_cancel")
	assert_false(options.visible, "Esc schließt")
	assert_signal_emitted(options, "closed")
	assert_signal_emitted(Events, "options_changed")
	SaveManager.load_game()
	assert_eq(SaveManager.get_option(SaveManager.LIGHTING_KEY, true), not before, "gespeichert")
