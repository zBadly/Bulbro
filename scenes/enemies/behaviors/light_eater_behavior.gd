class_name LightEaterBehavior
extends EnemyBehavior
## Hält Abstand wie ein Schütze, schießt aber nicht. Die Aura (dunkler Kreis) schwächt die Reichweite des Spielers.

var config: LightEaterData

var _aura: AuraRing


func reset() -> void:
	if _aura == null:
		_aura = AuraRing.new()
		enemy.add_child(_aura)
		enemy.move_child(_aura, 0)
	_aura.setup(config.aura_radius, config.aura_color)
	_aura.show()


func get_velocity(_delta: float) -> Vector2:
	var distance: float = enemy.distance_to_player()
	if distance <= config.aura_radius:
		enemy.player.debuffs.apply(PlayerDebuffs.RANGE, config.range_factor, config.linger)
	if distance > config.preferred_distance + config.distance_tolerance:
		return enemy.direction_to_player() * enemy.speed
	if distance < config.preferred_distance - config.distance_tolerance:
		return -enemy.direction_to_player() * enemy.speed
	return Vector2.ZERO


func on_removed() -> void:
	if _aura != null:
		_aura.hide()
