class_name ShieldBehavior
extends EnemyBehavior
## Verfolgt den Spieler; der Schirm zeigt in `facing` und dreht sich mit begrenztem Tempo zu ihm.

var config: ShieldData
var facing: Vector2 = Vector2.RIGHT

var _shield: Sprite2D


func reset() -> void:
	if _shield == null:
		_shield = Sprite2D.new()
		_shield.texture = config.shield_texture
		enemy.visual.add_child(_shield)
	facing = enemy.direction_to_player()
	_shield.show()
	_place_shield()


func get_velocity(delta: float) -> Vector2:
	var desired: float = enemy.direction_to_player().angle()
	facing = Vector2.from_angle(rotate_toward(facing.angle(), desired, deg_to_rad(config.turn_speed_deg) * delta))
	_place_shield()
	return enemy.direction_to_player() * enemy.speed


## Treffer mit Richtung aus dem vorderen Kegel prallen ab. Richtungslose Treffer (Brand, Fluch, Verbündete) und
## Flächenschaden gehen durch.
func blocks_hit(info: DamageInfo) -> bool:
	if info.is_area or info.is_burn or info.knockback_dir.is_zero_approx():
		return false
	var from_dir: Vector2 = -info.knockback_dir.normalized()
	return absf(facing.angle_to(from_dir)) <= deg_to_rad(config.block_half_angle_deg)


func on_removed() -> void:
	if _shield != null:
		_shield.hide()


func _place_shield() -> void:
	_shield.position = Vector2(0.0, -enemy.hit_height) + facing * config.shield_offset
	_shield.rotation = facing.angle()
	# Schirm liegt vor dem Körper, wenn er nach unten zeigt, sonst dahinter
	_shield.z_index = 1 if facing.y > -0.2 else -1
