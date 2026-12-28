class_name FlameTongueConfig
extends Resource
## Optik der Flammenzunge (Feuerzeugwerfer, Phase 16): Kegel in Zielrichtung, so lang wie die Reichweite und so breit
## wie die Streuung. Rein optisch, ändert keine Treffer. Dazu das Wachsen der Flammen-Projektile beim Fliegen.

## Farbe an der Mündung und am Ende des Kegels (Alpha = Deckkraft bei voller Einblendung).
@export var color_inner: Color = Color.WHITE
@export var color_outer: Color = Color.WHITE
## Heller Kern: Anteil der Kegelbreite und Farbe.
@export_range(0.0, 1.0) var core_width: float = 0.4
@export var color_core: Color = Color.WHITE
## Ein- und Ausblenden in Sekunden.
@export var fade_in: float = 0.08
@export var fade_out: float = 0.15
## Flackern: Frequenz (1/s) und Stärke (Anteil der Länge).
@export var flicker_speed: float = 14.0
@export_range(0.0, 0.5) var flicker_amount: float = 0.06
## Punkte auf dem Kegelbogen.
@export_range(2, 32) var arc_points: int = 10
## Option "Effekte reduzieren": Deckkraft-Faktor, kein Flackern.
@export_range(0.0, 1.0) var reduced_alpha_factor: float = 0.45
## Flammen-Projektile: Größe beim Abschuss und am Ende der Reichweite (nur das Bild, nicht die Trefferfläche).
@export var projectile_scale_start: float = 1.0
@export var projectile_scale_end: float = 1.0
