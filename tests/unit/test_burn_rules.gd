extends GutTest
## Brand-Mechanik (Phase 16): Varianten über BurnRules (erster Tick sofort, Teil-Ticks, Überspringen beim Tod)
## und das Überlebensmodell des Simulators. Standard (combat_config.tres) ist die bisherige Mechanik.

const PLAYER_SCENE: PackedScene = preload("res://scenes/player/player.tscn")
const ENEMY_SCENE: PackedScene = preload("res://scenes/enemies/enemy.tscn")
const SCHATTENLING: EnemyData = preload("res://data/enemies/schattenling.tres")

var _player: Player


func before_each() -> void:
	GameState.start_run(43)
	_player = PLAYER_SCENE.instantiate()
	add_child_autofree(_player)


func after_each() -> void:
	BurnRules.use_variant({})


func after_all() -> void:
	await wait_process_frames(1)


func _enemy(hp: float, at: Vector2) -> Enemy:
	var enemy: Enemy = ENEMY_SCENE.instantiate()
	add_child_autofree(enemy)
	var data: EnemyData = SCHATTENLING.duplicate()
	data.base_hp = hp
	enemy.setup(data)
	enemy.activate(1, at, _player, Rect2(), _player.rng)
	enemy.set_physics_process(false)
	return enemy


func test_default_mechanic() -> void:
	assert_true(BurnRules.config.burn_first_tick_immediate, "Phase 16: erster Tick sofort")
	assert_eq(BurnRules.split(), 1)
	assert_false(BurnRules.config.burn_jump_on_death)


func test_delayed_first_tick_without_immediate() -> void:
	BurnRules.use_variant({"burn_first_tick_immediate": false})
	var enemy: Enemy = _enemy(100.0, Vector2(400, 0))
	enemy.apply_burn(4.0, 3, _player)
	enemy.call("_update_burn", 0.01)
	assert_almost_eq(enemy.hp, 100.0, 0.001, "kein Tick vor burn_interval")


func test_first_tick_immediate() -> void:
	BurnRules.use_variant({"burn_first_tick_immediate": true})
	var enemy: Enemy = _enemy(100.0, Vector2(400, 0))
	enemy.apply_burn(4.0, 3, _player)
	enemy.call("_update_burn", 0.01)
	assert_almost_eq(enemy.hp, 96.0, 0.001, "erster Tick im nächsten Frame")
	enemy.apply_burn(4.0, 3, _player)
	enemy.call("_update_burn", 0.01)
	assert_almost_eq(enemy.hp, 96.0, 0.001, "Nachlegen auf brennenden Gegner tickt nicht extra")


func test_spread_does_not_tick_immediately() -> void:
	BurnRules.use_variant({"burn_first_tick_immediate": true})
	_player.stats.add_modifier(StatModifier.create(Stats.BURN_SPREAD, 1.0))
	var source: Enemy = _enemy(100.0, Vector2(400, 0))
	var neighbor: Enemy = _enemy(100.0, Vector2(420, 0))
	source.apply_burn(4.0, 3, _player)
	source.call("_update_burn", 0.01)
	assert_true(neighbor.is_burning(), "Ausbreitung beim ersten Tick")
	neighbor.call("_update_burn", 0.01)
	assert_almost_eq(neighbor.hp, 100.0, 0.001, "angesteckter Gegner wartet burn_interval (kein Flächenbrand in einem Frame)")


func test_tick_split_keeps_total_damage_and_duration() -> void:
	BurnRules.use_variant({"burn_tick_split": 2, "burn_first_tick_immediate": false})
	var enemy: Enemy = _enemy(100.0, Vector2(400, 0))
	enemy.apply_burn(3.0, 3, _player)
	var half: float = BurnRules.sub_interval()
	assert_almost_eq(half, BurnRules.CONFIG.burn_interval / 2.0, 0.001)
	var ticks: int = 0
	while enemy.is_burning():
		enemy.call("_update_burn", half)
		ticks += 1
	assert_eq(ticks, 6, "doppelt so viele Ticks")
	assert_almost_eq(enemy.hp, 91.0, 0.001, "Gesamtschaden 3 x 3 trotz Rundung (1,5 je Teil-Tick)")


func test_burn_jumps_to_nearest_on_death() -> void:
	BurnRules.use_variant({"burn_jump_on_death": true})
	var dying: Enemy = _enemy(1.0, Vector2(400, 0))
	var near: Enemy = _enemy(100.0, Vector2(450, 0))
	var nearer: Enemy = _enemy(100.0, Vector2(420, 0))
	var far: Enemy = _enemy(100.0, Vector2(400 + BurnRules.CONFIG.burn_spread_radius + 50.0, 0))
	dying.apply_burn(5.0, 3, _player)
	dying.take_damage(DamageInfo.create(5, false, 0.0, null))
	assert_false(dying.is_alive())
	assert_true(nearer.is_burning(), "nächster Gegner brennt weiter")
	assert_false(near.is_burning())
	assert_false(far.is_burning())
	assert_eq(int(nearer.get("_burn_ticks_left")), 3, "voller Rest, weil vor dem ersten Tick gestorben")


func test_no_jump_by_default() -> void:
	assert_false(BurnRules.config.burn_jump_on_death)
	var dying: Enemy = _enemy(1.0, Vector2(400, 0))
	var near: Enemy = _enemy(100.0, Vector2(420, 0))
	dying.apply_burn(5.0, 3, _player)
	dying.take_damage(DamageInfo.create(5, false, 0.0, null))
	assert_false(near.is_burning())


func test_survival_model_reproduces_measurement_today() -> void:
	BurnRules.use_variant({"burn_first_tick_immediate": false})
	var result: Dictionary = CharacterSim.burn_survival(0.12, 0.0, 1.0, 3.0, BurnRules.CONFIG.burn_interval)
	assert_almost_eq(float(result["ticks"]), 0.12, 0.002, "heutige Mechanik = Messung")
	assert_almost_eq(float(result["deaths"]), 1.0, 0.001)


func test_survival_model_orders_variants() -> void:
	var interval: float = BurnRules.CONFIG.burn_interval
	BurnRules.use_variant({"burn_first_tick_immediate": false})
	var today: float = CharacterSim.burn_survival(0.12, 0.0, 1.0, 3.0, interval)["ticks"]
	BurnRules.use_variant({"burn_first_tick_immediate": true})
	var immediate: Dictionary = CharacterSim.burn_survival(0.12, 0.0, 1.0, 3.0, interval)
	BurnRules.use_variant({"burn_tick_split": 2, "burn_first_tick_immediate": false})
	var split: float = CharacterSim.burn_survival(0.12, 0.0, 1.0, 3.0, interval)["ticks"]
	BurnRules.use_variant({"burn_jump_on_death": true, "burn_first_tick_immediate": false})
	var jump: Dictionary = CharacterSim.burn_survival(0.12, 0.0, 1.0, 3.0, interval)
	assert_gt(float(immediate["ticks"]), split, "sofort > Teil-Ticks")
	assert_gt(split, today)
	assert_gt(float(jump["ticks"]), today)
	assert_gt(float(jump["deaths"]), 1.5, "Überspringen: mehr Tode im Brand")
	assert_almost_eq(float(immediate["deaths"]), 1.0, 0.001, "sofort: Tode im Brand aus der Messung (hier 1)")


## Zwei Messungen (heute und Tick sofort): Modell trifft beide, ein Teil stirbt am anzündenden Treffer.
func test_two_measurements_are_reproduced() -> void:
	var interval: float = BurnRules.CONFIG.burn_interval
	BurnRules.use_variant({"burn_first_tick_immediate": false})
	var today: Dictionary = CharacterSim.burn_survival(0.15, 0.22, 1.8, 3.0, interval)
	assert_almost_eq(float(today["ticks"]), 0.15, 0.003)
	assert_almost_eq(float(today["deaths"]), 1.0, 0.001)
	assert_lt(float(today["keep"]), 0.5, "die meisten sterben am anzündenden Treffer")
	BurnRules.use_variant({"burn_first_tick_immediate": true})
	var immediate: Dictionary = CharacterSim.burn_survival(0.15, 0.22, 1.8, 3.0, interval)
	assert_almost_eq(float(immediate["ticks"]), 0.22, 0.003, "Messung mit Tick sofort")
	assert_almost_eq(float(immediate["deaths"]), 1.8, 0.01, "gemessene Explosionen")


func test_long_lifetime_realizes_all_ticks() -> void:
	var outcome: Dictionary = CharacterSim.burn_outcome(1000.0, 3, 1.0, false, 1, 0.0)
	assert_almost_eq(float(outcome["ticks"]), 1.0, 0.01)
	var instant: Dictionary = CharacterSim.burn_outcome(0.001, 3, 1.0, true, 1, 0.0)
	assert_almost_eq(float(instant["ticks"]), 1.0 / 3.0, 0.01, "sofort-Tick kommt immer an")


func test_weapon_burn_scales_with_stats() -> void:
	var tier: WeaponTierStats = (load("res://data/weapons/feuerzeugwerfer.tres") as WeaponData).get_tier(1)
	assert_almost_eq(tier.burn_tick(_player.stats), tier.burn_damage + CombatMath.scaling_bonus(tier.burn_scalings, _player.stats), 0.001)
	_player.stats.add_modifier(StatModifier.create(Stats.ELEMENTAL_DMG, 10.0))
	assert_gt(tier.burn_tick(_player.stats), tier.burn_damage, "Feuerzeugwerfer-Brand wächst mit Strom")
	var lines: String = " ".join(TextFormat.weapon_special_lines(load("res://data/weapons/feuerzeugwerfer.tres"), 1))
	assert_string_contains(lines, "30 %", "Tooltip nennt die Brand-Skalierung")


## Flammenzunge (rein optisch): nur beim Feuerzeugwerfer, Form = Reichweite und Streuung, Treffer unverändert.
func test_flame_tongue_matches_range_and_spread() -> void:
	var lighter: WeaponData = load("res://data/weapons/feuerzeugwerfer.tres")
	assert_true(lighter.flame_tongue)
	assert_false((load("res://data/weapons/funkenpistole.tres") as WeaponData).flame_tongue)
	var weapon: Weapon = _player.weapon_slots.add_weapon(lighter, 1)
	var flame: FlameTongue = weapon.get("_flame")
	assert_not_null(flame, "Feuerzeugwerfer hat eine Flammenzunge")
	weapon.call("_update_flame", true)
	assert_almost_eq(float(flame.get("_length")) + float(flame.get("_start")), weapon.get_range(), 0.01, "so lang wie die Reichweite")
	assert_almost_eq(float(flame.get("_spread")), deg_to_rad(weapon.get_tier_stats().spread_deg), 0.001, "so breit wie die Streuung")
	flame.call("_process", 1.0)
	assert_true(flame.is_shown(), "eingeblendet mit Ziel")
	weapon.call("_update_flame", false)
	flame.call("_process", 1.0)
	assert_false(flame.is_shown(), "ausgeblendet ohne Ziel")
