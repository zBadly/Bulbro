class_name PlayerDebuffs
extends RefCounted
## Kurzzeitige Schwächungen des Spielers durch Gegner (Phase 16, Stufe 2): Lichtfresser dimmt die Reichweite,
## Teer bremst das Tempo. Je Art gilt der stärkste Faktor; Gegner erneuern ihre Wirkung jedes Bild für kurze Zeit,
## damit sie sofort endet, wenn der Spieler die Zone verlässt oder der Gegner stirbt.

const RANGE: StringName = &"range"
const SPEED: StringName = &"speed"

## Art -> [Faktor, Restzeit]
var _active: Dictionary[StringName, Vector2] = {}


## Faktor (0..1) für `duration` Sekunden; ein schwächerer Faktor verdrängt keinen stärkeren, verlängert aber nichts.
func apply(kind: StringName, factor: float, duration: float) -> void:
	var current: Vector2 = _active.get(kind, Vector2(1.0, 0.0))
	if factor < current.x or current.y <= 0.0:
		_active[kind] = Vector2(factor, duration)
	elif is_equal_approx(factor, current.x):
		_active[kind] = Vector2(factor, maxf(duration, current.y))


func tick(delta: float) -> void:
	for kind: StringName in _active.keys():
		var entry: Vector2 = _active[kind]
		entry.y -= delta
		if entry.y <= 0.0:
			_active.erase(kind)
		else:
			_active[kind] = entry


## Aktueller Faktor einer Art (1 = keine Schwächung).
func factor(kind: StringName) -> float:
	return _active[kind].x if _active.has(kind) else 1.0


func is_active(kind: StringName) -> bool:
	return _active.has(kind)


func clear() -> void:
	_active.clear()
