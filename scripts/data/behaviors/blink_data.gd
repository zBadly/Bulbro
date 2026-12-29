class_name BlinkData
extends BehaviorData
## Schattenspringer: verfolgt langsam, markiert in Abständen einen Punkt neben dem Spieler, teleportiert dorthin
## und schlägt sofort zu.

@export var interval_min: float = 0.0
@export var interval_max: float = 0.0
## Vorwarnzeit der Markierung; so lange steht der Springer verblassend still.
@export var warning_time: float = 0.0
## Abstand der Markierung zum Spieler (px).
@export var offset_min: float = 0.0
@export var offset_max: float = 0.0
## Hieb trifft den Spieler, wenn er bei der Ankunft näher als das steht.
@export var strike_radius: float = 0.0
@export var strike_damage_factor: float = 1.0
## Sichtbarkeit am Ende der Vorwarnzeit (verblasst).
@export_range(0.0, 1.0) var fade_alpha: float = 0.3


func create_behavior() -> EnemyBehavior:
	var behavior: BlinkBehavior = BlinkBehavior.new()
	behavior.config = self
	return behavior
