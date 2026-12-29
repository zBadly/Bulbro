class_name RunStats
extends RefCounted
## Werte eines Runs für Freischaltungen und die Build-Übersicht am Run-Ende.

## Ganzzahlige Zähler für Achievements und Gesamtstatistik (Paket 9), gespeichert unter ihrem Feldnamen.
const SAVED_COUNTERS: PackedStringArray = [
	"max_weapons", "max_class_weapons", "tier4_bought", "tier4_combined", "max_uniques", "max_pet_tier", "max_towers",
	"best_clean_wave", "max_hit", "max_allies", "ally_kills", "max_frozen", "cursed_kills", "elite_kills", "boss_kills",
	"overloads", "max_crit_pct", "max_surge", "max_classes",
]

var healed: float = 0.0
var max_damage_pct: float = 0.0
var max_speed_pct: float = 0.0
var max_distinct_weapons: int = 0
var primitive_only: bool = true
var enemies_killed: int = 0
## Kills durch Brand-Ticks (Zündkerze).
var burn_kills: int = 0
## Höchstzahl gleichzeitig verfluchter Gegner (Schwarzlicht).
var max_cursed: int = 0
## Durch Lebensraub geheilte HP (Vampirbirne).
var lifesteal_healed: float = 0.0
var crystals_destroyed: int = 0
## Kills pro Waffen-ID (Schwarzlicht: Voodoo-Nadel).
var weapon_kills: Dictionary[StringName, int] = {}
## Höchster Strom-Wert in diesem Run (Kronleuchter).
var max_elemental: float = 0.0
## Höchste Zahl gleicher Waffen beim Ende einer Welle (Spiegelkugel).
var max_same_weapons: int = 0
## Ein Item mit positivem Ausweichen genommen (Stroboskop).
var dodge_item_taken: bool = false
## Gerade stehende Lampentürme; bleibt nach dem Wellenende stehen, damit das Run-Ende ihn kennt (Drohnenleuchte).
var current_turrets: int = 0
## Kills und verursachter Schaden je Herkunft (DamageSource, z. B. "weapon/ast", "item/supernova", "ally").
## Grundlage für Tooltips und die Run-Statistik.
var source_kills: Dictionary[StringName, int] = {}
var source_damage: Dictionary[StringName, int] = {}
## Sonderzähler der Begleiter je Herkunft (geblockte Projektile, eingesammelte Funken).
var pet_events: Dictionary[StringName, int] = {}
## Kampfzeit (Summe der Wellenzeiten) beim ersten Treffer je Herkunft: DPS zählt erst ab da (Paket 5).
var first_hit_time: Dictionary[StringName, float] = {}
## Run-Ende-Statistik (Phase 15, Paket 5).
var damage_taken: int = 0
var dodges: int = 0
var sparks_spent: int = 0
## Rerolls im Shop und bei Level-ups.
var rerolls: int = 0
## Besiegte Boss-Zyklen im Endlos-Modus (Paket 6).
var boss_cycles: int = 0
## Kampfzeit je abgeschlossener Welle (s); Shop und Pausen zählen nicht.
var wave_times: Array[float] = []
## Schaden je abgeschlossener Welle: Zuwachs der Summe von source_damage (kein eigener Zähler).
var wave_damage: Array[int] = []
## Kampfzeit der laufenden Welle (wird nicht gespeichert, der Fortsetzen-Stand liegt immer im Shop).
var current_wave_time: float = 0.0
var wave_open: bool = false

# --- Achievements und Gesamtstatistik (Phase 15, Paket 9) ---
## Höchstzahl Waffen gleichzeitig (Minimalist) und gleichzeitiger Waffen derselben Klasse.
var max_weapons: int = 0
var max_class_weapons: int = 0
## Im Shop gekaufte Tier-IV-Waffen; durch Kombinieren entstandene Tier-IV-Waffen.
var tier4_bought: int = 0
var tier4_combined: int = 0
## Höchstzahl gleichzeitig besessener Einzigartiger Items.
var max_uniques: int = 0
var max_pet_tier: int = 0
## Höchstzahl gleichzeitig stehender Türme (alle Turmarten, ohne Ranken und Minen).
var max_towers: int = 0
## Höchste Welle, die ohne erlittenen Schaden beendet wurde.
var best_clean_wave: int = 0
## Größter einzelner Treffer gegen einen Gegner.
var max_hit: int = 0
## Höchstzahl gleichzeitiger Schattengeister; gleichzeitig eingefrorener oder festgehaltener Gegner.
var max_allies: int = 0
## Signalfeuer: Überladungen; höchste Krit-Chance in % (Brennglas); höchste Überlast (Hochvoltbirne).
var overloads: int = 0
var max_crit_pct: int = 0
var max_surge: int = 0
## Höchstzahl verschiedener Waffenklassen gleichzeitig (Ampel).
var max_classes: int = 0
var max_frozen: int = 0
## Kills durch Verbündete (Schattengeister des Irrlichts).
var ally_kills: int = 0
## Gegner, die verflucht gestorben sind.
var cursed_kills: int = 0
var elite_kills: int = 0
var boss_kills: int = 0
## Schnellster Bosskill in Sekunden Kampfzeit nach dem Erscheinen (0 = noch keiner).
var fastest_boss_kill: float = 0.0
## Kills je Gegnertyp (EnemyData.id) und Käufe je Waffe/Item/Begleiter (id).
var enemy_kills: Dictionary[StringName, int] = {}
var purchases: Dictionary[StringName, int] = {}
## Sammlungen dieses Runs (Name -> IDs), z. B. "uniques", "pets", "bosses", "boss_phases"; gehen am Run-Ende in den Spielstand.
var collections: Dictionary[String, Array] = {}
## Spielzeit inklusive Shop und Wellenende (ohne Pausemenü), in Sekunden.
var play_time: float = 0.0
## Erlittener Schaden beim Wellenbeginn (Welle ohne Schaden).
var _wave_damage_start: int = 0


func record_damage(origin: StringName, amount: int) -> void:
	if origin != &"" and amount > 0:
		if not source_damage.has(origin):
			first_hit_time[origin] = combat_time()
		source_damage[origin] = source_damage.get(origin, 0) + amount


## Neue Welle: eine noch offene (Admin-Sprung ohne Wellenende) wird vorher abgeschlossen.
func begin_wave() -> void:
	end_wave()
	wave_open = true
	current_wave_time = 0.0
	_wave_damage_start = damage_taken


func advance(delta: float) -> void:
	if wave_open:
		current_wave_time += delta


## Schließt die laufende Welle ab (Wellenende oder Tod); ohne offene Welle ohne Wirkung.
## `wave_number` > 0: die Welle wurde überstanden (zählt für "Welle ohne Schaden").
func end_wave(wave_number: int = 0) -> void:
	if not wave_open:
		return
	if wave_number > 0 and damage_taken == _wave_damage_start:
		best_clean_wave = maxi(best_clean_wave, wave_number)
	var before: int = 0
	for amount: int in wave_damage:
		before += amount
	wave_times.append(current_wave_time)
	wave_damage.append(total_damage() - before)
	current_wave_time = 0.0
	wave_open = false


## Bisherige Kampfzeit: alle abgeschlossenen Wellen plus die laufende.
func combat_time() -> float:
	var total: float = current_wave_time
	for seconds: float in wave_times:
		total += seconds
	return total


func total_damage() -> int:
	var total: int = 0
	for origin: StringName in source_damage:
		total += source_damage[origin]
	return total


## Schaden pro Sekunde Kampfzeit seit dem ersten Treffer dieser Herkunft (mindestens `min_time` Sekunden).
func dps_of(origin: StringName, min_time: float) -> float:
	var damage: int = damage_of(origin)
	if damage <= 0:
		return 0.0
	var seconds: float = combat_time() - first_hit_time.get(origin, 0.0)
	return damage / maxf(seconds, min_time)


func record_kill(origin: StringName) -> void:
	if origin != &"":
		source_kills[origin] = source_kills.get(origin, 0) + 1


func kills_of(origin: StringName) -> int:
	return source_kills.get(origin, 0)


func damage_of(origin: StringName) -> int:
	return source_damage.get(origin, 0)


func record_pet_event(origin: StringName, amount: int) -> void:
	pet_events[origin] = pet_events.get(origin, 0) + amount


func pet_events_of(origin: StringName) -> int:
	return pet_events.get(origin, 0)


## Wert für RUN_VALUE-Bedingungen: ein Zahlenfeld dieser Klasse (z. B. "dodges", "max_hit").
func value_of(key: String) -> float:
	var value: Variant = get(key)
	return float(value) if value is int or value is float else 0.0


func add_to_collection(collection: String, id: StringName) -> void:
	var list: Array = collections.get(collection, [])
	if String(id) not in list:
		list.append(String(id))
	collections[collection] = list


func collection_has(collection: String, id: StringName) -> bool:
	return String(id) in collections.get(collection, [])


func record_enemy_kill(enemy_id: StringName) -> void:
	enemy_kills[enemy_id] = enemy_kills.get(enemy_id, 0) + 1


func record_purchase(id: StringName) -> void:
	purchases[id] = purchases.get(id, 0) + 1


func record_boss_kill(seconds: float) -> void:
	if fastest_boss_kill <= 0.0 or seconds < fastest_boss_kill:
		fastest_boss_kill = seconds


func to_dict() -> Dictionary:
	var kills: Dictionary = {}
	for weapon_id: StringName in weapon_kills:
		kills[String(weapon_id)] = weapon_kills[weapon_id]
	return {"healed": healed, "max_damage_pct": max_damage_pct, "max_speed_pct": max_speed_pct,
		"max_distinct_weapons": max_distinct_weapons, "primitive_only": primitive_only, "kills": enemies_killed,
		"burn_kills": burn_kills, "max_cursed": max_cursed, "lifesteal_healed": lifesteal_healed,
		"crystals": crystals_destroyed, "weapon_kills": kills, "max_elemental": max_elemental,
		"max_same_weapons": max_same_weapons, "dodge_item_taken": dodge_item_taken, "current_turrets": current_turrets,
		"source_kills": _to_plain(source_kills), "source_damage": _to_plain(source_damage),
		"first_hit_time": _to_plain_float(first_hit_time), "damage_taken": damage_taken, "dodges": dodges,
		"sparks_spent": sparks_spent, "rerolls": rerolls, "boss_cycles": boss_cycles, "wave_times": wave_times.duplicate(),
		"wave_damage": wave_damage.duplicate(), "pet_events": _to_plain(pet_events)}.merged(_achievement_dict())


func _achievement_dict() -> Dictionary:
	var data: Dictionary = {"fastest_boss_kill": fastest_boss_kill, "enemy_kills": _to_plain(enemy_kills),
		"purchases": _to_plain(purchases), "collections": collections.duplicate(true), "play_time": play_time}
	for key: String in SAVED_COUNTERS:
		data[key] = get(key)
	return data


static func from_dict(data: Dictionary) -> RunStats:
	var run: RunStats = RunStats.new()
	run.healed = float(data.get("healed", 0.0))
	run.max_damage_pct = float(data.get("max_damage_pct", 0.0))
	run.max_speed_pct = float(data.get("max_speed_pct", 0.0))
	run.max_distinct_weapons = int(data.get("max_distinct_weapons", 0))
	run.primitive_only = bool(data.get("primitive_only", true))
	run.enemies_killed = int(data.get("kills", 0))
	run.burn_kills = int(data.get("burn_kills", 0))
	run.max_cursed = int(data.get("max_cursed", 0))
	run.lifesteal_healed = float(data.get("lifesteal_healed", 0.0))
	run.crystals_destroyed = int(data.get("crystals", 0))
	var kills: Dictionary = data.get("weapon_kills", {})
	for weapon_id: String in kills:
		run.weapon_kills[StringName(weapon_id)] = int(kills[weapon_id])
	run.max_elemental = float(data.get("max_elemental", 0.0))
	run.max_same_weapons = int(data.get("max_same_weapons", 0))
	run.dodge_item_taken = bool(data.get("dodge_item_taken", false))
	run.current_turrets = int(data.get("current_turrets", 0))
	_from_plain(data.get("source_kills", {}), run.source_kills)
	_from_plain(data.get("source_damage", {}), run.source_damage)
	_from_plain(data.get("pet_events", {}), run.pet_events)
	var first_hits: Dictionary = data.get("first_hit_time", {})
	for key: String in first_hits:
		run.first_hit_time[StringName(key)] = float(first_hits[key])
	run.damage_taken = int(data.get("damage_taken", 0))
	run.dodges = int(data.get("dodges", 0))
	run.sparks_spent = int(data.get("sparks_spent", 0))
	run.rerolls = int(data.get("rerolls", 0))
	run.boss_cycles = int(data.get("boss_cycles", 0))
	for seconds: Variant in data.get("wave_times", []):
		run.wave_times.append(float(seconds))
	for amount: Variant in data.get("wave_damage", []):
		run.wave_damage.append(int(amount))
	for key: String in SAVED_COUNTERS:
		run.set(key, int(data.get(key, 0)))
	run.fastest_boss_kill = float(data.get("fastest_boss_kill", 0.0))
	run.play_time = float(data.get("play_time", 0.0))
	_from_plain(data.get("enemy_kills", {}), run.enemy_kills)
	_from_plain(data.get("purchases", {}), run.purchases)
	var stored: Variant = data.get("collections", {})
	if stored is Dictionary:
		for collection: Variant in stored:
			var list: Array = []
			for id: Variant in stored[collection]:
				list.append(String(id))
			run.collections[String(collection)] = list
	return run


static func _to_plain(values: Dictionary[StringName, int]) -> Dictionary:
	var plain: Dictionary = {}
	for key: StringName in values:
		plain[String(key)] = values[key]
	return plain


static func _to_plain_float(values: Dictionary[StringName, float]) -> Dictionary:
	var plain: Dictionary = {}
	for key: StringName in values:
		plain[String(key)] = values[key]
	return plain


static func _from_plain(plain: Dictionary, target: Dictionary[StringName, int]) -> void:
	for key: String in plain:
		target[StringName(key)] = int(plain[key])
