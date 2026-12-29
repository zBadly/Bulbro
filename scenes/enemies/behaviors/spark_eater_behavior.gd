class_name SparkEaterBehavior
extends EnemyBehavior
## Sucht den nächsten liegenden Funken, frisst ihn und wird größer. Ist der Spieler zu nah, flieht er.

var config: SparkEaterData
var eaten: int = 0

var _target: Pickup
var _retarget_left: float = 0.0
var _wander: Vector2 = Vector2.ZERO


func reset() -> void:
	eaten = 0
	_target = null
	_retarget_left = 0.0
	_wander = Vector2.from_angle(enemy.rng.randf() * TAU)


func get_velocity(delta: float) -> Vector2:
	if enemy.distance_to_player() < config.flee_distance:
		return -enemy.direction_to_player() * enemy.speed
	_retarget_left -= delta
	if _retarget_left <= 0.0 or not _is_valid(_target):
		_retarget_left = config.retarget_interval
		_target = _nearest_spark()
	if _target == null:
		return _wander * enemy.speed * config.idle_speed_factor
	var to_target: Vector2 = _target.global_position - enemy.global_position
	if to_target.length() <= config.eat_distance:
		_eat(_target)
		_target = null
		return Vector2.ZERO
	return to_target.normalized() * enemy.speed


func bonus_sparks() -> int:
	return ceili(eaten * config.drop_factor)


func _eat(pickup: Pickup) -> void:
	var value: int = pickup.value
	pickup.release()
	var before: int = mini(eaten, config.max_sparks)
	eaten += value
	var grown: int = mini(eaten, config.max_sparks) - before
	if grown > 0:
		enemy.max_hp += config.hp_per_spark * grown
		enemy.hp += config.hp_per_spark * grown
		enemy.heal(0.0)  # HP-Leiste nachziehen
		enemy.set_body_scale(1.0 + config.scale_per_spark * mini(eaten, config.max_sparks))
	Fx.particles(enemy.get_tree(), ParticleFx.Kind.HIT, enemy.get_hit_position())


func _is_valid(pickup: Pickup) -> bool:
	return pickup != null and is_instance_valid(pickup) and pickup.can_attract()


func _nearest_spark() -> Pickup:
	var pool: ObjectPool = Pools.get_pool(enemy.get_tree(), Pools.PICKUPS)
	if pool == null:
		return null
	var best: Pickup = null
	var best_dist: float = config.seek_radius * config.seek_radius
	for node: Node in pool.get_active():
		var pickup: Pickup = node as Pickup
		if not _is_valid(pickup):
			continue
		var dist: float = pickup.global_position.distance_squared_to(enemy.global_position)
		if dist < best_dist:
			best = pickup
			best_dist = dist
	return best
