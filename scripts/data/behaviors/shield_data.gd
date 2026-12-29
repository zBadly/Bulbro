class_name ShieldData
extends BehaviorData
## Schirmling: verfolgt den Spieler, ein Schirm vorne blockt Treffer aus einem Kegel. Der Schirm dreht sich nur
## langsam zum Spieler; Flächenschaden, Brand, Fluch und Treffer von der Seite oder von hinten wirken.

## Drehtempo des Schirms (Grad/s).
@export var turn_speed_deg: float = 0.0
## Halber Öffnungswinkel des geschützten Kegels (Grad), 60 = 120° vorne.
@export var block_half_angle_deg: float = 0.0
@export var shield_texture: Texture2D
## Abstand der Schirmmitte von der Körpermitte (px).
@export var shield_offset: float = 0.0


func create_behavior() -> EnemyBehavior:
	var behavior: ShieldBehavior = ShieldBehavior.new()
	behavior.config = self
	return behavior
