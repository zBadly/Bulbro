class_name DarknessOverlay
extends CanvasLayer
## Vollbild-Dunkelheit mit Lichtkreis um den Spieler (Nachtschlund). Liegt über der Welt, unter dem HUD.

const SHADER: Shader = preload("res://art/shaders/darkness_circle.gdshader")
## Unter dem HUD (CanvasLayer 1+), über der Welt.
const LAYER: int = 0
const FADE_OUT_TIME: float = 0.6

var _player: Player
var _rect: ColorRect
var _material: ShaderMaterial


func setup(player: Player, radius: float, softness: float, color: Color, fade_time: float) -> void:
	_player = player
	layer = LAYER
	follow_viewport_enabled = false
	_material = ShaderMaterial.new()
	_material.shader = SHADER
	_material.set_shader_parameter(&"radius", radius)
	_material.set_shader_parameter(&"softness", softness)
	_material.set_shader_parameter(&"darkness", color)
	_material.set_shader_parameter(&"strength", 0.0)
	_rect = ColorRect.new()
	_rect.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_rect.set_anchors_preset(Control.PRESET_FULL_RECT)
	_rect.material = _material
	add_child(_rect)
	var tween: Tween = create_tween()
	tween.tween_method(_set_strength, 0.0, 1.0, fade_time)
	_update_center()


func fade_out() -> void:
	var tween: Tween = create_tween()
	tween.tween_method(_set_strength, _material.get_shader_parameter(&"strength"), 0.0, FADE_OUT_TIME)
	tween.finished.connect(queue_free)


func _process(_delta: float) -> void:
	_update_center()


func _update_center() -> void:
	if not is_instance_valid(_player) or not _player.is_inside_tree():
		return
	var screen: Vector2 = _player.get_global_transform_with_canvas() * (_player.get_center() - _player.global_position)
	var zoom: float = _player.get_viewport().get_canvas_transform().get_scale().x
	_material.set_shader_parameter(&"center", screen)
	_material.set_shader_parameter(&"zoom", zoom)
	_material.set_shader_parameter(&"size", _rect.size)


func _set_strength(value: float) -> void:
	_material.set_shader_parameter(&"strength", value)
