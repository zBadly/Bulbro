class_name BurnRules
extends RefCounted
## Brand-Mechanik zur Laufzeit (Tick-Abstand, erster Tick, Teil-Ticks, Überspringen beim Tod).
## Über eine Variable statt einer const-Resource, damit Mess- und Simulator-Läufe Varianten setzen können
## (Zugriffe auf eine const-Resource wertet GDScript beim Kompilieren aus).

const CONFIG: CombatConfig = preload("res://data/config/combat_config.tres")

static var config: CombatConfig = CONFIG


## Abstand zwischen zwei Teil-Ticks in Sekunden (ohne Brandtempo).
static func sub_interval() -> float:
	return config.burn_interval / maxi(1, config.burn_tick_split)


static func split() -> int:
	return maxi(1, config.burn_tick_split)


## Variante setzen (Kopie der Konfiguration); leeres Dictionary = Daten aus combat_config.tres.
static func use_variant(values: Dictionary) -> void:
	if values.is_empty():
		config = CONFIG
		return
	config = CONFIG.duplicate() as CombatConfig
	for key: String in values:
		config.set(key, values[key])
