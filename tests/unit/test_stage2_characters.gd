extends GutTest
## Phase 16, Stufe 2, Etappe 1: Grablicht, Signalfeuer, Brennglas, Hochvoltbirne, Ampel, ihre Waffen,
## Freischaltungen und Sieg-Items.

const PLAYER_SCENE: PackedScene = preload("res://scenes/player/player.tscn")
const ALLY_SCENE: PackedScene = preload("res://scenes/allies/ally.tscn")
const CHARACTERS: Array[String] = ["grablicht", "signalfeuer", "brennglas", "hochvoltbirne", "ampel"]
const WIN_ITEMS: Dictionary[String, String] = {
	"grablicht": "grabgesteck", "signalfeuer": "nebelhorn", "brennglas": "sammellinse",
	"hochvoltbirne": "starkstromkabel", "ampel": "zebrastreifen",
}

var _pool: ObjectPool


func before_each() -> void:
	SaveManager.reset()
	GameState.character = null
	GameState.start_run(77)
	_pool = ObjectPool.new()
	_pool.scene = ALLY_SCENE
	_pool.group_name = Pools.ALLIES
	add_child_autofree(_pool)


func after_all() -> void:
	SaveManager.reset()


func _char(id: String) -> CharacterData:
	return load("res://data/characters/%s.tres" % id)


func _enemy(id: String) -> EnemyData:
	return load("res://data/enemies/%s.tres" % id)


func _player(id: String) -> Player:
	var player: Player = PLAYER_SCENE.instantiate()
	player.rng = RandomNumberGenerator.new()
	add_child_autofree(player)
	player.apply_character(_char(id))
	return player


func _trigger(player: Player, script: Script) -> TriggerEntry:
	for entry: TriggerEntry in player.triggers:
		if entry.effect.get_script() == script:
			return entry
	return null


# --- Daten ---

func test_characters_are_complete_locked_and_have_win_items() -> void:
	for id: String in CHARACTERS:
		var c: CharacterData = _char(id)
		assert_false(c.unlocked_by_default, id)
		assert_not_null(Unlocks.challenge_for(c), "Freischaltung: " + id)
		assert_not_null(c.portrait, id)
		for weapon: WeaponData in c.starting_weapons:
			assert_true(c.can_use_weapon(weapon), "%s darf %s tragen" % [id, weapon.id])
			assert_ne(c.start_weapon_hint(weapon), "", "Hinweis %s/%s" % [id, weapon.id])
		var item: ItemData = load("res://data/items/%s.tres" % WIN_ITEMS[id])
		assert_eq(item.tier, 3, item.id)
		var found: bool = false
		for challenge: ChallengeData in Unlocks.all_challenges():
			if challenge.reward_item == item:
				found = challenge.condition == ChallengeData.Condition.WIN_WITH_CHARACTER and challenge.character == c
		assert_true(found, "Sieg-Challenge für " + id)


# --- Grablicht ---

func test_grablicht_weakens_max_hp_modifications_only() -> void:
	var player: Player = _player("grablicht")
	assert_almost_eq(player.weapon_damage_factor, 1.0, 0.001, "Waffenschaden unverändert (Balancing 29.12.)")
	player.stats.add_modifier(StatModifier.create(Stats.MAX_HP, 10.0))
	var standard: Player = _player("standardbirne")
	standard.stats.add_modifier(StatModifier.create(Stats.MAX_HP, 10.0))
	assert_lt(player.get_max_hp(), standard.get_max_hp(), "Max-HP-Modifikationen -20 %")


func test_servants_fill_up_replace_the_weakest_and_skip_elites() -> void:
	var player: Player = _player("grablicht")
	var entry: TriggerEntry = _trigger(player, ServantEffect)
	var effect: ServantEffect = entry.effect
	var ctx: EffectContext = EffectContext.create(player)
	GameState.current_wave = 10
	for i: int in effect.max_servants + 2:
		effect.on_enemy_killed(ctx, entry, Vector2(100, 0), _enemy("motte"), null)
	assert_eq(GameState.servants.size(), effect.max_servants, "höchstens %d" % effect.max_servants)
	assert_eq(effect.active_allies(entry).size(), effect.max_servants, "alle stehen auf")
	effect.on_enemy_killed(ctx, entry, Vector2(100, 0), _enemy("schattenklotz"), null)
	assert_has(GameState.servants, &"schattenklotz", "stärkerer ersetzt den schwächsten")
	assert_eq(GameState.servants.size(), effect.max_servants)
	effect.on_enemy_killed(ctx, entry, Vector2(100, 0), _enemy("kolbengolem"), null)
	assert_does_not_have(GameState.servants, &"kolbengolem", "keine Elites")
	effect.on_enemy_killed(ctx, entry, Vector2(100, 0), _enemy("zerrspiegel_bild"), null)
	assert_does_not_have(GameState.servants, &"zerrspiegel_bild", "keine Trugbilder")


func test_servants_persist_between_waves_and_rise_again() -> void:
	var player: Player = _player("grablicht")
	var entry: TriggerEntry = _trigger(player, ServantEffect)
	var effect: ServantEffect = entry.effect
	var ctx: EffectContext = EffectContext.create(player)
	GameState.current_wave = 3
	effect.on_enemy_killed(ctx, entry, Vector2.ZERO, _enemy("rammkaefer"), null)
	effect.on_enemy_killed(ctx, entry, Vector2.ZERO, _enemy("russspucker"), null)
	effect.on_wave_ended(ctx, entry)
	assert_eq(effect.active_allies(entry).size(), 0, "zwischen den Wellen weg")
	assert_eq(GameState.servants.size(), 2, "Liste bleibt")
	GameState.current_wave = 4
	effect.on_wave_started(ctx, entry)
	var allies: Array[Ally] = effect.active_allies(entry)
	assert_eq(allies.size(), 2, "stehen zur neuen Welle wieder auf")
	assert_eq(allies[0].damage, effect.servant_damage(ctx, _enemy("rammkaefer")), "Schaden der aktuellen Welle")


func test_servant_list_is_saved_for_continue() -> void:
	GameState.servants.assign([&"motte", &"hetzer"] as Array[StringName])
	var player: Player = _player("grablicht")
	GameState.character = _char("grablicht")
	GameState.starting_weapon = _char("grablicht").starting_weapons[0]
	GameState.difficulty = load("res://data/difficulties/spannung_0.tres")
	var data: Dictionary = RunSave.capture(player)
	GameState.servants.clear()
	RunSave.restore_state(data)
	assert_eq(GameState.servants, [&"motte", &"hetzer"] as Array[StringName])


func test_every_normal_enemy_can_serve() -> void:
	for res: Resource in DataRegistry.get_all("enemies"):
		var data: EnemyData = res as EnemyData
		if data.is_elite or data.is_boss or data.no_drops:
			assert_false(ServantEffect.can_serve(data), String(data.id))
		else:
			assert_true(ServantEffect.can_serve(data), "Dienergrafik: " + String(data.id))


# --- Signalfeuer ---

func test_signalfeuer_single_slot_no_sets_and_overload() -> void:
	var player: Player = _player("signalfeuer")
	assert_eq(player.weapon_slots.max_slots, 1)
	for weapon_class: StringName in WeaponClasses.ALL:
		assert_eq(player.set_bonus_multiplier.get(weapon_class, 1.0), 0.0, "kein Set-Bonus: " + String(weapon_class))
	var pistol: WeaponData = load("res://data/weapons/funkenpistole.tres")
	player.weapon_slots.add_weapon(pistol, WeaponData.MAX_TIER)
	assert_true(player.weapon_slots.can_accept(pistol, 1), "Kopie über Tier IV wird angenommen")
	assert_false(player.weapon_slots.can_accept(load("res://data/weapons/glasscherbe.tres"), 1), "andere Waffe nicht")
	var before: float = player.stats.get_stat(Stats.DAMAGE_PCT)
	player.weapon_slots.add_or_combine(pistol, 1)
	assert_true(player.weapon_slots.last_was_overload)
	assert_almost_eq(player.stats.get_stat(Stats.DAMAGE_PCT), before + 15.0, 0.001, "Überladung +15 %")
	assert_eq(player.weapon_slots.get_weapons().size(), 1)
	assert_eq(GameState.run_stats.overloads, 1)


func test_overload_is_off_for_other_characters() -> void:
	var player: Player = _player("standardbirne")
	var pistol: WeaponData = load("res://data/weapons/funkenpistole.tres")
	for i: int in player.weapon_slots.max_slots:
		player.weapon_slots.add_weapon(pistol, WeaponData.MAX_TIER)
	assert_false(player.weapon_slots.can_accept(pistol, 1))


# --- Brennglas ---

func test_brennglas_crit_rules() -> void:
	var player: Player = _player("brennglas")
	var focus: CritFocusEffect = player.crit_focus
	assert_not_null(focus)
	var target: Node = Node.new()
	add_child_autofree(target)
	assert_almost_eq(focus.damage_factor(player, target, false, 0.5), 0.8, 0.001, "ohne Krit -20 %")
	assert_almost_eq(focus.damage_factor(player, target, true, 1.3), 1.3, 0.001, "30 % über 100 werden Krit-Schaden")
	assert_almost_eq(focus.damage_factor(player, target, true, 1.0), 2.0, 0.001, "Brennpunkt: nächster Krit +100 %")
	assert_almost_eq(focus.damage_factor(player, target, true, 1.0), 2.0, 0.001, "der Krit markiert erneut")
	var standard: Player = _player("standardbirne")
	standard.stats.add_modifier(StatModifier.create(Stats.CRIT_CHANCE, 10.0))
	player.stats.add_modifier(StatModifier.create(Stats.CRIT_CHANCE, 10.0))
	assert_almost_eq(player.stats.get_stat(Stats.CRIT_CHANCE) - standard.stats.get_stat(Stats.CRIT_CHANCE), 7.5, 0.01,
		"Krit-Modifikationen +75 %")


# --- Hochvoltbirne ---

func test_hochvoltbirne_stacks_with_waves_up_to_ten() -> void:
	var player: Player = _player("hochvoltbirne")
	GameState.current_wave = 1
	player.update_weapon_modifiers()
	var one: float = player.stats.get_stat(Stats.ENEMIES_PCT)
	assert_almost_eq(one, 6.0, 0.001, "Welle 1: eine Stufe")
	GameState.current_wave = 5
	player.update_weapon_modifiers()
	assert_almost_eq(player.stats.get_stat(Stats.ENEMIES_PCT), 30.0, 0.001)
	assert_almost_eq(player.stats.get_stat(Stats.ENEMY_SPEED_PCT), 15.0, 0.001)
	GameState.current_wave = 25
	player.update_weapon_modifiers()
	assert_almost_eq(player.stats.get_stat(Stats.ENEMIES_PCT), 60.0, 0.001, "höchstens 10 Stufen, auch endlos")


# --- Ampel ---

func test_ampel_cycles_green_yellow_red() -> void:
	var player: Player = _player("ampel")
	var entry: TriggerEntry = _trigger(player, StanceCycleEffect)
	var cycle: StanceCycleEffect = entry.effect
	var ctx: EffectContext = EffectContext.create(player)
	var base_speed: float = player.stats.get_stat(Stats.SPEED)
	cycle.on_wave_started(ctx, entry)
	assert_almost_eq(player.stats.get_stat(Stats.SPEED), base_speed + 30.0, 0.001, "Grün")
	cycle.on_wave_tick(ctx, entry, cycle.phase_duration)
	assert_eq(cycle.phase_index(entry), 1, "Gelb")
	assert_almost_eq(player.stats.get_stat(Stats.SPEED), base_speed, 0.001, "Grün-Bonus weg")
	cycle.on_wave_tick(ctx, entry, cycle.phase_duration)
	assert_almost_eq(player.stats.get_stat(Stats.SPEED), base_speed - 40.0, 0.001, "Rot")
	assert_eq(player.get_figure_sprite().texture, cycle.phases[2].texture, "rote Lampe leuchtet")
	cycle.on_wave_tick(ctx, entry, cycle.phase_duration)
	assert_eq(cycle.phase_index(entry), 0, "wieder Grün")


# --- Freischaltungen ---

func test_unlock_conditions() -> void:
	var grablicht: ChallengeData = Unlocks.challenge_for(_char("grablicht"))
	GameState.character = _char("irrlicht")
	GameState.current_wave = 15
	assert_true(grablicht.is_met(Unlocks.make_context(false, false)), "Welle 15 mit Irrlicht")
	GameState.character = _char("standardbirne")
	assert_false(grablicht.is_met(Unlocks.make_context(false, false)), "anderer Charakter zählt nicht")
	var signal_fire: ChallengeData = Unlocks.challenge_for(_char("signalfeuer"))
	GameState.current_wave = 12
	GameState.run_stats.max_weapons = 1
	assert_true(signal_fire.is_met(Unlocks.make_context(false, false)), "Welle 12 mit einer Waffe")
	GameState.run_stats.max_weapons = 2
	assert_false(signal_fire.is_met(Unlocks.make_context(false, false)))
	var lens: ChallengeData = Unlocks.challenge_for(_char("brennglas"))
	GameState.run_stats.max_crit_pct = 50
	assert_true(lens.is_met(Unlocks.make_context(false, false)), "50 % Krit")
	var light: ChallengeData = Unlocks.challenge_for(_char("ampel"))
	GameState.run_stats.max_classes = int(light.value)
	assert_false(light.is_met(Unlocks.make_context(false, false)), "nur mit Sieg")
	assert_true(light.is_met(Unlocks.make_context(true, true)))
	for id: String in CHARACTERS:
		var text: String = Unlocks.challenge_for(_char(id)).condition_text()
		assert_false(text.begins_with("CHALLENGE_") or text.contains("%s") or text.contains("%d"), "Text: " + text)


# --- Waffen ---

func test_new_weapons_describe_their_specials() -> void:
	var bell: WeaponData = load("res://data/weapons/totenglocke.tres")
	var lens: WeaponData = load("res://data/weapons/brennlinse.tres")
	assert_true(bell.pulse_ring and bell.is_melee())
	assert_true(lens.beam and not lens.is_melee())
	assert_eq(TextFormat.weapon_special_lines(bell, 1).size() > 0, true)
	for line: String in TextFormat.weapon_special_lines(lens, 1):
		assert_false(line.contains("WEAPON_"), line)
