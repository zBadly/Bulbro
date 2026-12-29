extends GutTest
## Neue Gegner und Elites aus Phase 16, Stufe 2: Lichtfresser, Funkenfresser, Schirmling, Klecks,
## Schattenspringer, Teerschnecke, Rußzwillinge, Nachtschlund, Zerrspiegel.

const PLAYER_SCENE: PackedScene = preload("res://scenes/player/player.tscn")
const MARKER_SCENE: PackedScene = preload("res://scenes/world/spawn_marker.tscn")
const ENEMY_PROJECTILE_SCENE: PackedScene = preload("res://scenes/projectiles/enemy_projectile.tscn")
const ARENA_RECT: Rect2 = Rect2(-1000, -650, 2000, 1300)
const STEP: float = 1.0 / 60.0
const HUGE_DAMAGE: int = 100000
## Erste Welle je neuem Gegner (Wellenplan Stufe 2)
const FIRST_WAVE: Dictionary[String, int] = {
	"funkenfresser": 5, "lichtfresser": 6, "klecks": 7, "teerschnecke": 9,
	"schirmling": 10, "schattenspringer": 12, "russzwilling": 15,
}

var _player: Player
var _manager: WaveManager


func before_each() -> void:
	GameState.difficulty = null
	GameState.start_run(21)
	_player = PLAYER_SCENE.instantiate()
	add_child_autofree(_player)
	_player.debug_invulnerable = true
	_player.global_position = Vector2.ZERO
	var container: Node2D = Node2D.new()
	add_child_autofree(container)
	for pair: Array in [[MARKER_SCENE, Pools.SPAWN_MARKERS], [ENEMY_PROJECTILE_SCENE, Pools.ENEMY_PROJECTILES]]:
		var pool: ObjectPool = ObjectPool.new()
		pool.scene = pair[0]
		pool.group_name = pair[1]
		add_child_autofree(pool)
	_manager = WaveManager.new()
	add_child_autofree(_manager)
	_manager.start(_player, ARENA_RECT, container)


func _enemy(id: String, at: Vector2) -> Enemy:
	return _manager.spawn_enemy(load("res://data/enemies/%s.tres" % id), at)


func _behavior(enemy: Enemy) -> EnemyBehavior:
	return enemy.get("_behavior") as EnemyBehavior


func _hit_from(direction: Vector2, area: bool = false, burn: bool = false) -> DamageInfo:
	var info: DamageInfo = DamageInfo.create(1, false, 0.0, null)
	info.knockback_dir = direction
	info.is_area = area
	info.is_burn = burn
	return info


func test_debuffs_keep_the_strongest_factor_and_expire() -> void:
	var debuffs: PlayerDebuffs = PlayerDebuffs.new()
	assert_eq(debuffs.factor(PlayerDebuffs.RANGE), 1.0, "ohne Schwächung 1")
	debuffs.apply(PlayerDebuffs.RANGE, 0.7, 0.5)
	debuffs.apply(PlayerDebuffs.RANGE, 0.9, 2.0)
	assert_almost_eq(debuffs.factor(PlayerDebuffs.RANGE), 0.7, 0.001, "stärkerer Faktor bleibt")
	debuffs.tick(0.6)
	assert_false(debuffs.is_active(PlayerDebuffs.RANGE), "läuft ab")
	assert_eq(debuffs.factor(PlayerDebuffs.SPEED), 1.0, "andere Art unberührt")


func test_light_eater_aura_shortens_range() -> void:
	var enemy: Enemy = _enemy("lichtfresser", Vector2(100, 0))
	var light: LightEaterBehavior = _behavior(enemy) as LightEaterBehavior
	assert_not_null(light)
	light.get_velocity(STEP)
	assert_almost_eq(_player.debuffs.factor(PlayerDebuffs.RANGE), light.config.range_factor, 0.001, "Reichweite gedimmt")
	_player.debuffs.clear()
	enemy.global_position = Vector2(light.config.aura_radius + 50.0, 0)
	light.get_velocity(STEP)
	assert_false(_player.debuffs.is_active(PlayerDebuffs.RANGE), "außerhalb der Aura keine Wirkung")


func test_tar_snail_slows_player_on_its_trail() -> void:
	var enemy: Enemy = _enemy("teerschnecke", Vector2(10, 0))
	var tar: TarTrailBehavior = _behavior(enemy) as TarTrailBehavior
	assert_not_null(tar)
	tar.get_velocity(STEP)
	assert_almost_eq(_player.debuffs.factor(PlayerDebuffs.SPEED), tar.config.slow_factor, 0.001, "Teer bremst")


func test_shield_blocks_front_hits_only() -> void:
	var enemy: Enemy = _enemy("schirmling", Vector2(300, 0))
	var shield: ShieldBehavior = _behavior(enemy) as ShieldBehavior
	assert_not_null(shield)
	shield.get_velocity(STEP)
	assert_true(shield.blocks_hit(_hit_from(Vector2.RIGHT)), "Schuss vom Spieler (von vorn) prallt ab")
	assert_false(shield.blocks_hit(_hit_from(Vector2.DOWN)), "von der Seite geht durch")
	assert_false(shield.blocks_hit(_hit_from(Vector2.LEFT)), "von hinten geht durch")
	assert_false(shield.blocks_hit(_hit_from(Vector2.RIGHT, true)), "Flächenschaden geht durch")
	assert_false(shield.blocks_hit(_hit_from(Vector2.RIGHT, false, true)), "Brand geht durch")
	var hp: float = enemy.hp
	enemy.take_damage(_hit_from(Vector2.RIGHT))
	assert_eq(enemy.hp, hp, "geblockter Treffer macht keinen Schaden")


func test_spark_eater_drops_eaten_sparks() -> void:
	var enemy: Enemy = _enemy("funkenfresser", Vector2(600, 0))
	var eater: SparkEaterBehavior = _behavior(enemy) as SparkEaterBehavior
	assert_not_null(eater)
	assert_eq(eater.bonus_sparks(), 0, "nichts gefressen")
	eater.eaten = 3
	assert_eq(eater.bonus_sparks(), ceili(3 * eater.config.drop_factor), "gibt Gefressenes mit Faktor zurück")


func test_klecks_splits_twice_into_hidden_parts() -> void:
	var big: EnemyData = load("res://data/enemies/klecks.tres")
	var medium: EnemyData = big.death_spawn
	assert_not_null(medium, "Klecks teilt sich")
	assert_eq(big.death_spawn_count, 2)
	assert_not_null(medium.death_spawn, "mittlerer Klecks teilt sich noch einmal")
	assert_null(medium.death_spawn.death_spawn, "kleiner Klecks ist das Ende")
	assert_true(medium.hide_in_lexicon and medium.death_spawn.hide_in_lexicon, "Teile nicht im Lexikon")


func test_twins_pair_up_and_enrage_when_partner_dies() -> void:
	var a: Enemy = _enemy("russzwilling", Vector2(400, 0))
	var b: Enemy = _enemy("russzwilling", Vector2(450, 0))
	var twin_a: TwinBehavior = _behavior(a) as TwinBehavior
	var twin_b: TwinBehavior = _behavior(b) as TwinBehavior
	twin_a.get_velocity(STEP)
	assert_eq(twin_a.partner, twin_b, "Paar gebildet")
	assert_eq(twin_b.partner, twin_a)
	assert_ne(twin_a.side, twin_b.side, "gegenüberliegende Seiten")
	var speed: float = a.speed
	b.take_damage(DamageInfo.create(HUGE_DAMAGE, false, 0.0, null))
	twin_a.get_velocity(STEP)
	assert_true(twin_a.enraged, "überlebender Zwilling rast")
	assert_almost_eq(a.speed, speed * twin_a.config.enrage_speed_factor, 0.01, "schneller")


func test_solo_twin_does_not_enrage() -> void:
	var a: Enemy = _enemy("russzwilling", Vector2(-800, 500))
	var twin: TwinBehavior = _behavior(a) as TwinBehavior
	for i: int in 3:
		twin.get_velocity(STEP)
	assert_null(twin.partner, "allein erschienen")
	assert_false(twin.enraged)


func test_mirror_shards_reflect_every_second_projectile() -> void:
	var passive: MirrorShardsPassive = MirrorShardsPassive.new()
	passive.reflect_every = 2
	var state: Dictionary = {}
	var results: Array[bool] = []
	for i: int in 4:
		results.append(passive.should_reflect(state))
	assert_eq(results, [false, true, false, true] as Array[bool])


func test_elites_are_registered_and_decoy_is_hidden() -> void:
	for id: String in ["nachtschlund", "zerrspiegel"]:
		var data: EnemyData = load("res://data/enemies/%s.tres" % id)
		assert_true(data.is_elite, "%s ist Elite" % id)
	var decoy: EnemyData = load("res://data/enemies/zerrspiegel_bild.tres")
	assert_true(decoy.no_drops and decoy.hide_hp_bar and decoy.hide_in_lexicon, "Trugbild ohne Beute, Leiste, Lexikon")
	assert_not_null(decoy.death_attack, "Trugbild zerspringt")


func test_lexicon_hides_parts_but_lists_new_enemies() -> void:
	var ids: Array[StringName] = []
	for entry: LexiconEntry in Lexicon.enemy_entries():
		ids.append(entry.id)
	for id: String in FIRST_WAVE.keys():
		assert_has(ids, StringName(id), "%s im Lexikon" % id)
	for hidden: String in ["klecks_mittel", "klecks_klein", "zerrspiegel_bild"]:
		assert_does_not_have(ids, StringName(hidden), "%s versteckt" % hidden)


func test_new_enemies_appear_from_their_wave() -> void:
	for id: String in FIRST_WAVE.keys():
		var first: int = 0
		for wave: int in range(1, 21):
			var data: WaveData = load("res://data/waves/wave_%02d.tres" % wave)
			for group: SpawnGroupData in data.groups:
				if group.enemy != null and group.enemy.id == StringName(id) and first == 0:
					first = wave
		assert_eq(first, FIRST_WAVE[id], "%s ab Welle %d" % [id, FIRST_WAVE[id]])
