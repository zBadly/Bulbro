class_name BlinkBehavior
extends EnemyBehavior
## Verfolgen -> Markierung neben dem Spieler (Vorwarnung, verblassen) -> Teleport mit Hieb -> Verfolgen.

enum State { CHASE, WARN }

## Kurzes Zusammendrücken bei der Ankunft.
const ARRIVAL_SQUASH_TIME: float = 0.12

var config: BlinkData

var _state: State = State.CHASE
var _timer: float = 0.0
var _target_point: Vector2 = Vector2.ZERO


func reset() -> void:
	_enter_chase()
	enemy.visual.modulate.a = 1.0


func get_velocity(delta: float) -> Vector2:
	_timer -= delta
	match _state:
		State.CHASE:
			if _timer <= 0.0:
				_begin_warning()
				return Vector2.ZERO
			return enemy.direction_to_player() * enemy.speed
		_:
			var progress: float = 1.0 - clampf(_timer / maxf(config.warning_time, 0.001), 0.0, 1.0)
			enemy.visual.modulate.a = lerpf(1.0, config.fade_alpha, progress)
			if _timer <= 0.0:
				_strike()
				_enter_chase()
			return Vector2.ZERO


func on_removed() -> void:
	enemy.visual.modulate.a = 1.0
	_state = State.CHASE


func _begin_warning() -> void:
	_state = State.WARN
	_timer = config.warning_time
	var rng: RandomNumberGenerator = enemy.rng
	var offset: Vector2 = Vector2.from_angle(rng.randf() * TAU) * rng.randf_range(config.offset_min, config.offset_max)
	_target_point = enemy.player.global_position + offset
	if enemy.arena_bounds.has_area():
		var margin: Vector2 = Vector2.ONE * enemy.data.collision_radius
		_target_point = _target_point.clamp(enemy.arena_bounds.position + margin, enemy.arena_bounds.end - margin)
	Fx.zone_warning(enemy.get_tree(), _target_point, config.strike_radius, config.warning_time)


func _strike() -> void:
	Fx.particles(enemy.get_tree(), ParticleFx.Kind.HIT, enemy.get_hit_position())
	enemy.global_position = _target_point
	enemy.visual.modulate.a = 1.0
	Juice.telegraph(enemy.visual, ARRIVAL_SQUASH_TIME)
	if not enemy.player.is_dead and enemy.player.global_position.distance_to(_target_point) <= config.strike_radius:
		enemy.player.take_hit(enemy.damage * config.strike_damage_factor)


func _enter_chase() -> void:
	_state = State.CHASE
	_timer = enemy.rng.randf_range(config.interval_min, config.interval_max)
