class_name TarTrailBehavior
extends EnemyBehavior
## Verfolgt den Spieler und legt in festen Abständen Teerflecken an die eigene Position.

var config: TarTrailData

var _trail: TarTrail
var _drop_left: float = 0.0


func reset() -> void:
	if _trail == null:
		_trail = TarTrail.new()
		enemy.add_child(_trail)
	_trail.setup(config.puddle_lifetime, config.puddle_radius, config.puddle_color)
	_trail.show()
	_drop_left = 0.0


func get_velocity(delta: float) -> Vector2:
	_drop_left -= delta
	if _drop_left <= 0.0:
		_drop_left = config.drop_interval
		_trail.add_puddle(enemy.global_position)
	_trail.tick(delta)
	if _trail.covers(enemy.player.global_position, enemy.player.config.collision_radius):
		enemy.player.debuffs.apply(PlayerDebuffs.SPEED, config.slow_factor, config.linger)
	return enemy.direction_to_player() * enemy.speed


func on_removed() -> void:
	if _trail != null:
		_trail.clear()
