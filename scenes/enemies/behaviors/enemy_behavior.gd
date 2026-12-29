class_name EnemyBehavior
extends Node
## Basis der Verhaltens-Komponenten. Liefert pro Physik-Frame die gewünschte Geschwindigkeit.

var enemy: Enemy


## Beim (Wieder-)Aktivieren aus dem Pool aufgerufen.
func reset() -> void:
	pass


func get_velocity(_delta: float) -> Vector2:
	return Vector2.ZERO


## Schirmling: true = der Treffer prallt ab (kein Schaden).
func blocks_hit(_info: DamageInfo) -> bool:
	return false


## Zusätzliche Funken beim Tod (Funkenfresser gibt Gefressenes zurück).
func bonus_sparks() -> int:
	return 0


## Tod oder Verschwinden: eigene Effekte aufräumen (Teerspur, Band, Aura).
func on_removed() -> void:
	pass
