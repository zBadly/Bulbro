extends GutTest
## Verhaltenskomponenten der normalen Gegner (Phase 16, #15): Verfolgen, Ansturm, Flucht, Schütze, Kreisschütze.
## Geprüft wird die gewünschte Geschwindigkeit je Physikschritt (get_velocity); Werte kommen aus den Gegnerdaten.

const PLAYER_SCENE: PackedScene = preload("res://scenes/player/player.tscn")
const MARKER_SCENE: PackedScene = preload("res://scenes/world/spawn_marker.tscn")
const ENEMY_PROJECTILE_SCENE: PackedScene = preload("res://scenes/projectiles/enemy_projectile.tscn")
const ARENA_RECT: Rect2 = Rect2(-1000, -650, 2000, 1300)
const STEP: float = 1.0 / 60.0
const ORBIT_STEPS: int = 600

var _player: Player
var _manager: WaveManager
var _projectiles: ObjectPool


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
		if pair[1] == Pools.ENEMY_PROJECTILES:
			_projectiles = pool
	_manager = WaveManager.new()
	add_child_autofree(_manager)
	_manager.start(_player, ARENA_RECT, container)


func _enemy(id: String, at: Vector2) -> Enemy:
	return _manager.spawn_enemy(load("res://data/enemies/%s.tres" % id), at)


func _behavior(enemy: Enemy) -> EnemyBehavior:
	return enemy.get("_behavior") as EnemyBehavior


func test_chase_runs_straight_at_player() -> void:
	var enemy: Enemy = _enemy("schattenling", Vector2(300, 400))
	var velocity: Vector2 = _behavior(enemy).get_velocity(STEP)
	assert_almost_eq(velocity.normalized().dot(enemy.direction_to_player()), 1.0, 0.001, "Richtung zum Spieler")
	assert_almost_eq(velocity.length(), enemy.speed, 0.01, "volles Tempo")


func test_charge_winds_up_then_sprints_in_a_fixed_direction() -> void:
	var enemy: Enemy = _enemy("rammkaefer", Vector2(400, 0))
	var charge: ChargeBehavior = _behavior(enemy) as ChargeBehavior
	assert_not_null(charge)
	var config: ChargeData = charge.config
	charge.get_velocity(config.interval_max + STEP)
	assert_eq(charge.get_velocity(STEP), Vector2.ZERO, "Ausholen: steht still")
	charge.get_velocity(config.windup_time)
	var sprint: Vector2 = charge.get_velocity(STEP)
	assert_almost_eq(sprint.length(), config.charge_speed, 0.01, "Sprint mit Ansturm-Tempo")
	assert_almost_eq(sprint.normalized().x, -1.0, 0.001, "Richtung beim Losrennen: zum Spieler")
	_player.global_position = Vector2(0, 500)
	assert_almost_eq(charge.get_velocity(STEP).normalized().x, -1.0, 0.001, "lenkt während des Sprints nicht nach")
	charge.get_velocity(config.charge_time)
	var after: Vector2 = charge.get_velocity(STEP)
	assert_almost_eq(after.length(), enemy.speed, 0.01, "danach wieder Verfolgen")


func test_flee_runs_away_and_slides_along_walls() -> void:
	var enemy: Enemy = _enemy("funkendieb", Vector2(200, 0))
	var flee: FleeBehavior = _behavior(enemy) as FleeBehavior
	assert_not_null(flee)
	var away: Vector2 = flee.get_velocity(STEP)
	assert_gt(away.x, 0.0, "weg vom Spieler")
	assert_almost_eq(away.length(), enemy.speed, 0.01, "nah am Spieler mit vollem Tempo")
	enemy.global_position = Vector2(flee.config.calm_distance + 100.0, 0)
	assert_almost_eq(flee.get_velocity(STEP).length(), enemy.speed * flee.config.calm_speed_factor, 0.01, "weit weg ruhiger")
	enemy.global_position = Vector2(ARENA_RECT.end.x - 1.0, 0)
	var at_wall: Vector2 = flee.get_velocity(STEP)
	assert_almost_eq(at_wall.x, 0.0, 0.001, "läuft nicht in die Wand")
	assert_gt(at_wall.length(), 0.0, "weicht entlang der Wand aus")


func test_shooter_keeps_its_distance_and_fires_in_range() -> void:
	var enemy: Enemy = _enemy("russspucker", Vector2(100, 0))
	var shooter: ShooterBehavior = _behavior(enemy) as ShooterBehavior
	assert_not_null(shooter)
	var config: ShooterData = shooter.config
	assert_gt(shooter.get_velocity(STEP).x, 0.0, "zu nah: weicht zurück (vom Spieler weg)")
	enemy.global_position = Vector2(config.preferred_distance + config.distance_tolerance + 50.0, 0)
	assert_lt(shooter.get_velocity(STEP).x, 0.0, "zu weit: kommt näher")
	enemy.global_position = Vector2(config.preferred_distance, 0)
	assert_eq(shooter.get_velocity(STEP), Vector2.ZERO, "im Wunschabstand: bleibt stehen")
	var before: int = _projectiles.active_count()
	shooter.get_velocity(config.fire_interval_max + STEP)
	assert_eq(_projectiles.active_count(), before + 1, "feuert, sobald der Takt abgelaufen ist")
	enemy.global_position = Vector2(config.projectile_range + 100.0, 0)
	before = _projectiles.active_count()
	shooter.get_velocity(config.fire_interval_max + STEP)
	assert_eq(_projectiles.active_count(), before, "außer Reichweite kein Schuss")


func test_orbit_shooter_circles_at_its_radius() -> void:
	var enemy: Enemy = _enemy("russschuetze", Vector2(600, 0))
	var orbit: OrbitShooterBehavior = _behavior(enemy) as OrbitShooterBehavior
	assert_not_null(orbit)
	var start_angle: float = enemy.global_position.angle()
	for i: int in ORBIT_STEPS:
		enemy.global_position += orbit.get_velocity(STEP) * STEP
	assert_almost_eq(enemy.distance_to_player(), orbit.config.orbit_radius, orbit.config.orbit_radius * 0.1, "Kreisbahn um den Spieler")
	assert_gt(absf(angle_difference(start_angle, enemy.global_position.angle())), 0.1, "bewegt sich auf der Bahn weiter")
