class_name MirrorShardsPassive
extends PhasePassiveData
## Zerrspiegel, Phase „Spiegelwand“: Spiegelscherben kreisen um den Gegner. Ein Spieler-Projektil, das eine Scherbe
## berührt, wird nur jedes `reflect_every`-te Mal zurückgeworfen (als Gegnerprojektil auf den Spieler), die übrigen
## fliegen hindurch.

@export var count: int = 0
@export var orbit_radius: float = 0.0
## Umlauf (Grad/s).
@export var orbit_speed_deg: float = 0.0
## Trefferradius einer Scherbe für Projektile (px).
@export var hit_radius: float = 0.0
@export var reflect_every: int = 2
@export var shard_texture: Texture2D
@export var projectile_speed: float = 0.0
@export var projectile_range: float = 0.0
@export var projectile_texture: Texture2D

const SHARDS_KEY: String = "mirror_shards"
const ANGLE_KEY: String = "mirror_angle"
const COUNT_KEY: String = "mirror_count"


func on_enter(enemy: Enemy, state: Dictionary) -> void:
	var shards: Array[MirrorShard] = []
	for i in count:
		var shard: MirrorShard = MirrorShard.new()
		shard.setup(self, enemy, state)
		enemy.get_tree().current_scene.add_child(shard)
		shards.append(shard)
	state[SHARDS_KEY] = shards
	state[ANGLE_KEY] = 0.0
	state[COUNT_KEY] = 0
	tick(enemy, state, 0.0)


func tick(enemy: Enemy, state: Dictionary, delta: float) -> void:
	var angle: float = state.get(ANGLE_KEY, 0.0) + deg_to_rad(orbit_speed_deg) * delta
	state[ANGLE_KEY] = angle
	var shards: Array = state.get(SHARDS_KEY, [])
	for i in shards.size():
		var shard: MirrorShard = shards[i]
		if is_instance_valid(shard):
			var a: float = angle + TAU * i / shards.size()
			shard.global_position = enemy.get_hit_position() + Vector2.from_angle(a) * orbit_radius
			shard.rotation = a + PI * 0.5


## Zählt Berührungen; true = dieses Projektil wird zurückgeworfen.
func should_reflect(state: Dictionary) -> bool:
	var touches: int = state.get(COUNT_KEY, 0) + 1
	state[COUNT_KEY] = touches
	return touches % maxi(1, reflect_every) == 0


func on_exit(_enemy: Enemy, state: Dictionary) -> void:
	for shard: Variant in state.get(SHARDS_KEY, []):
		if is_instance_valid(shard):
			(shard as MirrorShard).queue_free()
	state.erase(SHARDS_KEY)
