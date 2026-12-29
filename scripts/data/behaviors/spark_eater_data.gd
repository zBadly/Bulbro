class_name SparkEaterData
extends BehaviorData
## Funkenfresser: läuft zu liegenden Funken und frisst sie (wächst, mehr HP), meidet den Spieler.
## Beim Tod gibt er das Gefressene mal `drop_factor` zurück.

## Suchradius für liegende Funken (px).
@export var seek_radius: float = 0.0
@export var eat_distance: float = 0.0
## Näher als hier am Spieler: Flucht statt Fressen.
@export var flee_distance: float = 0.0
@export var hp_per_spark: float = 0.0
## Größenzuwachs je gefressenem Funken (Anteil), höchstens bis `max_sparks`.
@export var scale_per_spark: float = 0.0
@export var max_sparks: int = 0
@export var drop_factor: float = 1.0
## Ohne Funken in Reichweite: langsames Umherstreifen (Anteil des Tempos).
@export_range(0.0, 1.0) var idle_speed_factor: float = 0.0
@export var retarget_interval: float = 0.0


func create_behavior() -> EnemyBehavior:
	var behavior: SparkEaterBehavior = SparkEaterBehavior.new()
	behavior.config = self
	return behavior
