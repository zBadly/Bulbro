class_name TwinData
extends BehaviorData
## Rußzwillinge: kommen paarweise und sind durch ein Schattenband verbunden, das den Spieler trifft. Sie laufen
## seitlich versetzt auf den Spieler zu, damit das Band über ihn streicht. Stirbt einer, rast der andere.

## Größter Abstand, bei dem das Band noch hält (px); weiter auseinander ist es unterbrochen.
@export var tether_max_length: float = 0.0
@export var tether_width: float = 0.0
## Seitlicher Versatz zum Spieler, den jeder Zwilling ansteuert (px).
@export var side_offset: float = 0.0
## Suchradius für den Partner beim Erscheinen (px).
@export var pair_radius: float = 0.0
@export var enrage_speed_factor: float = 1.0
@export var enrage_damage_factor: float = 1.0
@export var tether_color: Color = Color(0.2, 0.1, 0.3, 0.9)


func create_behavior() -> EnemyBehavior:
	var behavior: TwinBehavior = TwinBehavior.new()
	behavior.config = self
	return behavior
