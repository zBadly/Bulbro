class_name FigureAnimConfig
extends Resource
## Leichte Figuren-Animation (Phase 16, Stufe 3): Wechsel zwischen Grundbild und Zusatzbildern (wackelnde Teile)
## sowie kurzes Blinzeln. Werte stehen in res://data/config/figure_anim_config.tres.

## Sekunden je Bild beim Wechsel zwischen Grundbild und Zusatzbildern.
@export var frame_time: float = 0.0
## Zufällige Streuung der Bilddauer je Figur (Anteil), damit Gruppen nicht im Gleichtakt wackeln.
@export_range(0.0, 1.0) var frame_time_jitter: float = 0.0
## Abstand zwischen zwei Blinzlern in Sekunden (zufällig zwischen min und max).
@export var blink_interval_min: float = 0.0
@export var blink_interval_max: float = 0.0
## Wie lange die Augen beim Blinzeln geschlossen bleiben.
@export var blink_duration: float = 0.0
