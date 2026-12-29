class_name TarTrailData
extends BehaviorData
## Teerschnecke: kriecht langsam auf den Spieler zu und hinterlässt Teerflecken, die den Spieler bremsen.

@export var drop_interval: float = 0.0
@export var puddle_lifetime: float = 0.0
@export var puddle_radius: float = 0.0
## Tempo-Faktor des Spielers im Teer (0,65 = -35 %).
@export_range(0.0, 1.0) var slow_factor: float = 1.0
## Nachwirkung nach dem Verlassen (s).
@export var linger: float = 0.0
@export var puddle_color: Color = Color(0.1, 0.08, 0.12, 0.7)


func create_behavior() -> EnemyBehavior:
	var behavior: TarTrailBehavior = TarTrailBehavior.new()
	behavior.config = self
	return behavior
