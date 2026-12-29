class_name LightEaterData
extends BehaviorData
## Lichtfresser: hält Abstand zum Spieler; steht der Spieler in der Aura, wird sein Licht gedimmt und die
## Reichweite seiner Waffen sinkt (PlayerDebuffs.RANGE).

@export var preferred_distance: float = 0.0
@export var distance_tolerance: float = 0.0
@export var aura_radius: float = 0.0
## Faktor auf die Waffenreichweite in der Aura (0,7 = -30 %).
@export_range(0.0, 1.0) var range_factor: float = 1.0
## Wie lange die Wirkung nach dem Verlassen der Aura nachklingt (s).
@export var linger: float = 0.0
@export var aura_color: Color = Color(0.0, 0.0, 0.0, 0.3)


func create_behavior() -> EnemyBehavior:
	var behavior: LightEaterBehavior = LightEaterBehavior.new()
	behavior.config = self
	return behavior
