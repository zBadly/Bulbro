class_name AuraRing
extends Node2D
## Flacher Kreis mit Rand um einen Gegner (Lichtfresser-Aura). Liegt unter den Figuren, über dem Boden.

## Zeichenebene über dem Boden (z -10), unter den Figuren.
const FLOOR_Z: int = -5
const RIM_WIDTH: float = 2.5
const RIM_ALPHA_FACTOR: float = 2.2
const PULSE_SPEED: float = 2.0
const PULSE_AMOUNT: float = 0.06

var _radius: float = 0.0
var _color: Color = Color.BLACK
var _time: float = 0.0


func setup(radius: float, color: Color) -> void:
	_radius = radius
	_color = color
	z_as_relative = false
	z_index = FLOOR_Z
	queue_redraw()



func _process(delta: float) -> void:
	_time += delta
	scale = Vector2.ONE * (1.0 + sin(_time * PULSE_SPEED) * PULSE_AMOUNT)


func _draw() -> void:
	draw_circle(Vector2.ZERO, _radius, _color)
	draw_arc(Vector2.ZERO, _radius, 0.0, TAU, 48, Color(_color, minf(1.0, _color.a * RIM_ALPHA_FACTOR)), RIM_WIDTH, true)
