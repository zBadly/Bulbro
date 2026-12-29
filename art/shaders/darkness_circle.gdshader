shader_type canvas_item;
// Dunkelheit über dem Bild mit weichem Lichtkreis um `center` (Bildschirmpixel), z. B. Nachtschlund „Neumond“.

uniform vec2 center = vec2(0.0);
uniform float radius = 260.0;
uniform float softness = 80.0;
uniform float zoom = 1.0;
// Größe der Fläche in Viewport-Pixeln (UV * size = Position, unabhängig von der Fenster-Skalierung).
uniform vec2 size = vec2(1920.0, 1080.0);
uniform vec4 darkness : source_color = vec4(0.0, 0.0, 0.0, 0.9);
uniform float strength = 1.0;

void fragment() {
	vec2 pixel = UV * size;
	float dist = distance(pixel, center) / max(zoom, 0.001);
	float shade = smoothstep(radius - softness, radius, dist);
	COLOR = vec4(darkness.rgb, darkness.a * shade * strength);
}
