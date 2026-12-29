class_name DarknessPassive
extends PhasePassiveData
## Nachtschlund, Phase „Neumond“: Der Bildschirm wird dunkel bis auf einen Kreis um den Spieler (unabhängig von
## der Licht-Option, weil es zum Spiel gehört). Der Schlund selbst wird halb durchsichtig („taucht ab“).

@export var light_radius: float = 0.0
## Weicher Rand des Lichtkreises (px).
@export var softness: float = 0.0
@export var darkness: Color = Color(0.0, 0.0, 0.0, 0.9)
@export var fade_time: float = 0.0
## Sichtbarkeit des Schlunds in dieser Phase.
@export_range(0.0, 1.0) var enemy_alpha: float = 1.0

const OVERLAY_KEY: String = "darkness_overlay"


func on_enter(enemy: Enemy, state: Dictionary) -> void:
	var overlay: DarknessOverlay = DarknessOverlay.new()
	enemy.get_tree().current_scene.add_child(overlay)
	overlay.setup(enemy.player, light_radius, softness, darkness, fade_time)
	state[OVERLAY_KEY] = overlay
	enemy.visual.modulate.a = enemy_alpha


func on_exit(enemy: Enemy, state: Dictionary) -> void:
	var overlay: DarknessOverlay = state.get(OVERLAY_KEY)
	if is_instance_valid(overlay):
		overlay.fade_out()
	state.erase(OVERLAY_KEY)
	enemy.visual.modulate.a = 1.0
