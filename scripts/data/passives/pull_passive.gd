class_name PullPassive
extends PhasePassiveData
## Nachtschlund, Phase „Sog“: zieht den Spieler im Radius zu sich und saugt liegende Funken an. Gefressene Funken
## heilen ihn um einen Anteil seiner Max HP.

@export var radius: float = 0.0
## Zug auf den Spieler (px/s); er kann mit vollem Tempo dagegen anlaufen.
@export var pull_speed: float = 0.0
@export var spark_radius: float = 0.0
@export var spark_speed: float = 0.0
@export var eat_distance: float = 0.0
## Heilung je gefressenem Funken in % der Max HP.
@export var heal_pct_per_spark: float = 0.0
@export var ring_color: Color = Color(0.0, 0.0, 0.0, 0.25)

const RING_KEY: String = "pull_ring"


func on_enter(enemy: Enemy, state: Dictionary) -> void:
	var ring: AuraRing = AuraRing.new()
	enemy.add_child(ring)
	enemy.move_child(ring, 0)
	ring.setup(radius, ring_color)
	state[RING_KEY] = ring


func tick(enemy: Enemy, _state: Dictionary, delta: float) -> void:
	var player: Player = enemy.player
	if not player.is_dead and enemy.distance_to_player() <= radius:
		player.push(-enemy.direction_to_player() * pull_speed)
	var pool: ObjectPool = Pools.get_pool(enemy.get_tree(), Pools.PICKUPS)
	if pool == null:
		return
	var center: Vector2 = enemy.global_position
	for node: Node in pool.get_active():
		var pickup: Pickup = node as Pickup
		if pickup == null or not pickup.can_attract():
			continue
		var distance: float = pickup.global_position.distance_to(center)
		if distance > spark_radius:
			continue
		if distance <= eat_distance:
			pickup.release()
			enemy.heal(enemy.max_hp * heal_pct_per_spark / CombatMath.PERCENT)
		else:
			pickup.global_position = pickup.global_position.move_toward(center, spark_speed * delta)


func on_exit(_enemy: Enemy, state: Dictionary) -> void:
	var ring: AuraRing = state.get(RING_KEY)
	if is_instance_valid(ring):
		ring.queue_free()
	state.erase(RING_KEY)
