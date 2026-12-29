class_name WeaponData
extends Resource
## Definition einer Waffe mit Werten für Tier I-IV (GDD Abschnitt 8).

enum Kind {
	THRUST, ## Nahkampf, gerader Stoß
	SWING, ## Nahkampf, Bogen
	RANGED, ## Fernkampf mit Projektilen
}

const MIN_TIER: int = 1
const MAX_TIER: int = 4

@export var id: StringName
## Übersetzungsschlüssel des Namens, z. B. WEAPON_FUNKENPISTOLE.
@export var name_key: String = ""
@export var kind: Kind = Kind.THRUST
@export var classes: Array[StringName] = []
@export var texture: Texture2D
## Drehung der Grafik, damit sie bei Rotation 0 nach rechts zeigt.
@export var sprite_rotation_deg: float = 0.0
## Index 0 = Tier I ... Index 3 = Tier IV.
@export var tiers: Array[WeaponTierStats] = []
## Lexikon: Übersetzungsschlüssel eines witzigen Satzes (Glühbirnen-Thema).
@export var lore_text: String = ""

@export_group("Fernkampf")
@export var projectile_texture: Texture2D
@export var projectile_speed: float = 0.0
## Grafik der Splitter (Kristallstab).
@export var split_projectile_texture: Texture2D
## Optische Flammenzunge in Zielrichtung (Länge = Reichweite, Breite = Streuung), Flammen wachsen beim Fliegen
## (FlameTongueConfig). Rein optisch.
@export var flame_tongue: bool = false

@export_group("Besonderheiten")
## Zusätzlicher Grundschaden pro weiterer Waffe derselben Art (Ast).
@export var damage_per_same_weapon: float = 0.0
## Baut zu Beginn jeder Welle diese Struktur (Schraubenzieher -> Lampenturm).
@export var structure: StructureData
## Glockenschlag (Totenglocke): Jeder Angriff ist ein Ring um den Spieler, der alle Gegner in Reichweite trifft und
## um `pulse_slow_pct` % für `pulse_slow_duration` Sekunden verlangsamt.
@export var pulse_ring: bool = false
@export var pulse_slow_pct: float = 0.0
@export var pulse_slow_duration: float = 0.0
@export var pulse_color: Color = Color.WHITE
## Dauerstrahl (Brennlinse): trifft das Ziel direkt ohne Projektil. Jeder Treffer auf dasselbe Ziel erhöht die
## Krit-Chance um `beam_crit_per_hit` (0..1), höchstens `beam_crit_max`; ein Zielwechsel setzt zurück.
@export var beam: bool = false
@export var beam_crit_per_hit: float = 0.0
@export var beam_crit_max: float = 0.0
@export var beam_color: Color = Color.WHITE
@export var beam_width: float = 0.0


func is_melee() -> bool:
	return kind != Kind.RANGED


func get_tier(tier: int) -> WeaponTierStats:
	return tiers[clampi(tier, MIN_TIER, tiers.size()) - 1]
