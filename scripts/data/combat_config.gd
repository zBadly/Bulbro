class_name CombatConfig
extends Resource
## Allgemeine Kampf- und Effektwerte. Werte stehen in res://data/config/combat_config.tres.

@export_group("Rückstoß")
## Umrechnung Rückstoß-Wert der Waffe -> Anfangsgeschwindigkeit in px/s.
@export var knockback_to_speed: float = 0.0
## Abbremsen des Rückstoßes in px/s².
@export var knockback_friction: float = 0.0

@export_group("Waffen")
@export var target_refresh_interval: float = 0.0
@export var melee_hitbox_radius: float = 0.0
@export var melee_attack_time_base: float = 0.0
## Zusätzliche Angriffsdauer pro px Reichweite ("höhere Reichweite verlangsamt leicht").
@export var melee_attack_time_per_range: float = 0.0
## Höchstens dieser Anteil der Abklingzeit darf für die Angriffsanimation verwendet werden.
@export var melee_max_cooldown_share: float = 0.0
@export var swing_arc_deg: float = 0.0
@export var muzzle_offset: float = 0.0
@export var recoil_distance: float = 0.0
@export var recoil_time: float = 0.0

@export_group("Brand und Spezialprojektile")
## Abstand zwischen zwei Brand-Ticks in Sekunden (wird durch Brandtempo verkürzt).
@export var burn_interval: float = 0.0
## Radius, in dem sich Brand auf andere Gegner ausbreitet (Stat burn_spread = Anzahl).
@export var burn_spread_radius: float = 0.0
## Erster Tick sofort beim Anzünden (nur wenn der Gegner noch nicht brennt) statt nach burn_interval.
@export var burn_first_tick_immediate: bool = false
## Teil-Ticks: jeder Tick der Daten wird in so viele Ticks im Abstand burn_interval / Anzahl geteilt,
## Schaden je Teil-Tick entsprechend kleiner (Rest wird mitgezählt). Gesamtschaden und Dauer bleiben gleich.
@export_range(1, 8) var burn_tick_split: int = 1
## Stirbt ein brennender Gegner, springt der restliche Brand auf den nächsten nicht brennenden Gegner
## im Ausbreitungsradius (burn_spread_radius) über.
@export var burn_jump_on_death: bool = false
## Farbton brennender Gegner (Alpha = Stärke der Tönung).
@export var burn_tint: Color = Color.WHITE
@export var homing_retarget_interval: float = 0.0
## Splitter (Kristallstab): Fächerbreite in Grad und Flugweite in px.
@export var split_spread_deg: float = 0.0
@export var split_range: float = 0.0

@export_group("Pools")
@export var projectile_pool_size: int = 0
@export var damage_number_pool_size: int = 0

@export_group("Schadenszahlen")
@export var damage_number_color: Color = Color.WHITE
@export var damage_number_crit_color: Color = Color.WHITE
@export var damage_number_outline_color: Color = Color.BLACK
@export var damage_number_font_size: int = 0
@export var damage_number_crit_font_size: int = 0
@export var damage_number_outline_size: int = 0
@export var damage_number_rise: float = 0.0
@export var damage_number_time: float = 0.0
@export var damage_number_jitter: float = 0.0
@export var damage_number_z_index: int = 0

@export_group("Trainings-Dummy")
@export var dummy_return_speed: float = 0.0
@export var dummy_dps_window: float = 0.0
