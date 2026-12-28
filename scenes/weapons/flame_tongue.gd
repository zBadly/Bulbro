class_name FlameTongue
extends Node2D
## Optische Flammenzunge einer Waffe (WeaponData.flame_tongue): Kegel entlang der lokalen x-Achse ab der Mündung,
## so lang wie die Reichweite, Öffnungswinkel = Streuung. Blendet ein, solange ein Ziel in Reichweite ist.
## Rein optisch: Treffer machen weiterhin die Flammen-Projektile.

const CONFIG: FlameTongueConfig = preload("res://data/config/flame_tongue_config.tres")

var _length: float = 0.0
var _spread: float = 0.0
var _start: float = 0.0
var _alpha: float = 0.0
var _wanted: bool = false
var _time: float = 0.0
var _reduced: bool = false
var _points: PackedVector2Array = []
var _colors: PackedColorArray = []


func _ready() -> void:
	_reduced = SaveManager.get_option(SaveManager.REDUCED_FX_KEY, false)
	visible = false
	# Leuchtet wie eine Flamme: additiv und unabhängig von der Lichtstimmung der Arena
	var material_fx: CanvasItemMaterial = CanvasItemMaterial.new()
	material_fx.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	material_fx.light_mode = CanvasItemMaterial.LIGHT_MODE_UNSHADED
	material = material_fx


## Mündungsabstand, Reichweite und Streuung (Radiant) in lokalen Koordinaten der Waffe.
func set_shape(start: float, length: float, spread: float) -> void:
	_start = start
	_length = maxf(0.0, length - start)
	_spread = spread


func set_active(active: bool) -> void:
	_wanted = active


func is_shown() -> bool:
	return visible and _alpha > 0.0


func _process(delta: float) -> void:
	var step: float = delta / maxf(CONFIG.fade_in if _wanted else CONFIG.fade_out, 0.001)
	_alpha = move_toward(_alpha, 1.0 if _wanted else 0.0, step)
	visible = _alpha > 0.0
	if not visible:
		return
	_time += delta
	queue_redraw()


func _draw() -> void:
	var flicker: float = 0.0 if _reduced else CONFIG.flicker_amount * sin(_time * CONFIG.flicker_speed * TAU)
	var length: float = _length * (1.0 + flicker)
	var factor: float = _alpha * (CONFIG.reduced_alpha_factor if _reduced else 1.0)
	_draw_cone(length, _spread, CONFIG.color_inner, CONFIG.color_outer, factor)
	_draw_cone(length * (1.0 - CONFIG.flicker_amount), _spread * CONFIG.core_width, CONFIG.color_core, Color(CONFIG.color_core, 0.0), factor)


func _draw_cone(length: float, spread: float, inner: Color, outer: Color, factor: float) -> void:
	var count: int = maxi(2, CONFIG.arc_points)
	_points.resize(count + 1)
	_colors.resize(count + 1)
	_points[0] = Vector2(_start, 0.0)
	_colors[0] = Color(inner, inner.a * factor)
	for i in count:
		var angle: float = lerpf(-spread * 0.5, spread * 0.5, float(i) / float(count - 1))
		_points[i + 1] = Vector2(_start, 0.0) + Vector2.from_angle(angle) * length
		_colors[i + 1] = Color(outer, outer.a * factor)
	draw_polygon(_points, _colors)
