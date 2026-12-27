extends GutTest
## Splitter (Kristallstab) nach dem Entfernen der Waffe (Phase 16, #15): Wurde die auslösende Waffe gelöscht,
## während das Projektil flog, brach _split mit einem Skriptfehler ab. Jetzt fliegen die Splitter ohne Quelle.

const PROJECTILE_SCENE: PackedScene = preload("res://scenes/projectiles/projectile.tscn")
const SPLIT_COUNT: int = 3
const ORIGIN: StringName = &"weapon/kristallstab"

var _pool: ObjectPool


func before_each() -> void:
	GameState.start_run(51)
	_pool = ObjectPool.new()
	_pool.scene = PROJECTILE_SCENE
	_pool.group_name = Pools.PLAYER_PROJECTILES
	add_child_autofree(_pool)


func after_all() -> void:
	await wait_process_frames(1)


func test_split_after_source_was_freed() -> void:
	var source: Node = Node.new()
	var spec: ProjectileSpec = ProjectileSpec.new()
	spec.speed = 100.0
	spec.max_range = 200.0
	spec.split_count = SPLIT_COUNT
	spec.split_damage_pct = 50.0
	spec.info = DamageInfo.create(20, false, 0.0, source, ORIGIN)
	source.free()
	var projectile: Projectile = _pool.acquire() as Projectile
	var before: int = _pool.active_count()
	projectile.call("_split", Vector2.ZERO, Vector2.RIGHT, spec, 0)
	assert_eq(_pool.active_count(), before + SPLIT_COUNT, "alle Splitter gestartet")
	for node: Node in _pool.get_active():
		var shard: Projectile = node as Projectile
		if shard == projectile:
			continue
		var info: DamageInfo = shard.get("_spec").info
		assert_null(info.source, "keine gelöschte Quelle")
		assert_eq(info.origin, ORIGIN, "Herkunft für die Statistik bleibt")
