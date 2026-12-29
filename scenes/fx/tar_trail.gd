class_name TarTrail
extends Node2D
## Teerflecken in Weltkoordinaten (top_level), die nach ihrer Lebenszeit ausblenden. Gezeichnet unter den Figuren.

## Anteil der Lebenszeit, in dem ein Fleck am Ende ausblendet.
const FADE_SHARE: float = 0.3
const FLOOR_Z: int = -6
## Leichte Unregelmäßigkeit der Flecken (Anteil des Radius).
const WOBBLE: float = 0.18

var _lifetime: float = 0.0
var _radius: float = 0.0
var _color: Color = Color.BLACK
## Je Fleck: Position und Restzeit
var _puddles: Array[Vector3] = []


func setup(lifetime: float, radius: float, color: Color) -> void:
	top_level = true
	z_as_relative = false
	z_index = FLOOR_Z
	global_position = Vector2.ZERO
	_lifetime = lifetime
	_radius = radius
	_color = color
	_puddles.clear()
	queue_redraw()


func add_puddle(at: Vector2) -> void:
	_puddles.append(Vector3(at.x, at.y, _lifetime))
	queue_redraw()


func tick(delta: float) -> void:
	if _puddles.is_empty():
		return
	for i in range(_puddles.size() - 1, -1, -1):
		_puddles[i].z -= delta
		if _puddles[i].z <= 0.0:
			_puddles.remove_at(i)
	queue_redraw()


## Liegt ein Kreis (Mitte, Radius) auf einem Fleck?
func covers(point: Vector2, extra_radius: float) -> bool:
	var reach: float = _radius + extra_radius
	for puddle: Vector3 in _puddles:
		if point.distance_squared_to(Vector2(puddle.x, puddle.y)) <= reach * reach:
			return true
	return false


func clear() -> void:
	_puddles.clear()
	queue_redraw()


func _draw() -> void:
	for i in _puddles.size():
		var puddle: Vector3 = _puddles[i]
		var alpha: float = clampf(puddle.z / (_lifetime * FADE_SHARE), 0.0, 1.0)
		var center: Vector2 = Vector2(puddle.x, puddle.y)
		var squash: float = 1.0 + sin(i * 1.7) * WOBBLE
		draw_set_transform(center, 0.0, Vector2(squash, 1.0 / squash * 0.7))
		draw_circle(Vector2.ZERO, _radius, Color(_color, _color.a * alpha))
	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)
