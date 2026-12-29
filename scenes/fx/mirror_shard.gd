class_name MirrorShard
extends Sprite2D
## Kreisende Spiegelscherbe des Zerrspiegels. Spieler-Projektile fragen sie über die Gruppe REFLECTOR_GROUP ab.

const REFLECTOR_GROUP: StringName = &"projectile_reflectors"

var _passive: MirrorShardsPassive
var _enemy: Enemy
var _state: Dictionary


func setup(passive: MirrorShardsPassive, enemy: Enemy, state: Dictionary) -> void:
	_passive = passive
	_enemy = enemy
	_state = state
	texture = passive.shard_texture
	add_to_group(REFLECTOR_GROUP)


func hit_radius() -> float:
	return _passive.hit_radius


## Ein Projektil berührt die Scherbe zum ersten Mal: true = zurückgeworfen (das Projektil verschwindet).
func touch(at: Vector2) -> bool:
	if not is_instance_valid(_enemy) or not _enemy.is_alive():
		return false
	if not _passive.should_reflect(_state):
		return false
	var direction: Vector2 = at.direction_to(_enemy.player.get_center())
	_enemy.fire_projectile_from(at, direction, _passive.projectile_speed, _passive.projectile_range, _passive.projectile_texture)
	Fx.particles(get_tree(), ParticleFx.Kind.HIT, at)
	Juice.hit_flash(self)
	return true
