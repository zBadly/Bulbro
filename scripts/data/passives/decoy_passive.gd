class_name DecoyPassive
extends PhasePassiveData
## Zerrspiegel, Phase „Scherbenbild“: ruft Spiegelbilder herbei, die wie das Original aussehen, aber keinen Schatten
## werfen und beim ersten Treffer zu einem Splitterring zerplatzen. Sind alle zerplatzt, kommen nach einer Pause neue.
## Endet die Phase (Tod des Originals), verschwinden die Bilder.

@export var decoy: EnemyData
@export var count: int = 0
@export var respawn_delay: float = 0.0

const TIMER_KEY: String = "decoy_timer"


func on_enter(enemy: Enemy, state: Dictionary) -> void:
	enemy.summon_requested.emit(decoy, count, enemy.global_position)
	state[TIMER_KEY] = 0.0


func tick(enemy: Enemy, state: Dictionary, delta: float) -> void:
	if _alive_decoys(enemy).is_empty():
		state[TIMER_KEY] = state.get(TIMER_KEY, 0.0) + delta
		if state[TIMER_KEY] >= respawn_delay:
			state[TIMER_KEY] = 0.0
			enemy.summon_requested.emit(decoy, count, enemy.global_position)


func on_exit(enemy: Enemy, _state: Dictionary) -> void:
	for other: Enemy in _alive_decoys(enemy):
		other.despawn(true)


func _alive_decoys(enemy: Enemy) -> Array[Enemy]:
	var result: Array[Enemy] = []
	for target: Damageable in Hits.alive_targets(enemy.get_tree()):
		var other: Enemy = target as Enemy
		if other != null and other.data == decoy:
			result.append(other)
	return result
