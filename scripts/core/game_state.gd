extends Node
## Zustand des aktuellen Runs (Autoload "GameState").
## Hält den Run-RNG mit Seed, damit Runs für Debugging reproduzierbar sind, sowie Funken, Beutel, XP, Level, Items
## und die State Machine des Ablaufs nach einer Welle:
##   WAVE -> POST_WAVE -> CRATES (je Karton) -> LEVEL_UP (je Level) -> SHOP -> WAVE

## Phasen eines Runs.
enum Phase { WAVE, POST_WAVE, CRATES, LEVEL_UP, SHOP, ENDED }

var run_seed: int = 0
## Eindeutige Kennung des Runs (Run-Historie: Endlos nach dem Sieg aktualisiert denselben Eintrag).
var run_id: String = ""
var current_wave: int = 0
var is_run_active: bool = false
var rng: RandomNumberGenerator = RandomNumberGenerator.new()

## Währung (1 Funke = 1 Währung + 1 XP).
var sparks: int = 0
## Nicht aufgesammelte Funken der letzten Welle; jeder neue Funke gibt +1 daraus dazu.
var bag: int = 0
var xp: float = 0.0
var level: int = 0
## Level-ups, die am Wellenende abgearbeitet werden.
var pending_level_ups: int = 0
var crates_this_wave: int = 0
## Eingesammelte Kartons, die am Wellenende geöffnet werden.
var pending_crates: int = 0
## Davon legendär (Elites/Boss): garantiert Tier IV.
var pending_legendary_crates: int = 0
## Sonderwellen dieses Runs nach Spannung: Wellennummer -> "elite" oder "horde".
var special_waves: Dictionary[int, String] = {}
var total_sparks_collected: int = 0
var phase: Phase = Phase.WAVE
## Alle gekauften oder aus Kartons genommenen Items (Mehrfachbesitz möglich).
var items: Array[ItemData] = []
## Tags, die der aktuelle Charakter bevorzugt (Shop-Gewichtung).
var preferred_tags: Array[StringName] = []
## Shop-Zustand über die Wellen hinweg (gesperrte Angebote).
var shop: Shop
## Höchste Zahl gleichzeitiger Strukturen in diesem Run (Freischaltung Taschenlampe).
var max_structures: int = 0
## Barrierefreiheit (Optionen): Faktoren 0,25-1,0 auf Gegner-HP, -Schaden und -Tempo, je Run gelesen.
var assist_hp: float = 1.0
var assist_damage: float = 1.0
var assist_speed: float = 1.0
## Gesetzt vom Hauptmenü ("Fortsetzen"): gespeicherter Run, den die Arena wiederherstellt.
var resume_data: Dictionary = {}
## Endlos-Modus nach dem Sieg in der letzten regulären Welle.
var endless: bool = false
var endless_start_wave: int = 0
## Bereits in die Gesamtstatistik übernommen (Endlos-Modus wertet den Run zweimal aus).
var run_reported: bool = false
## Bereits in die Gesamtstatistik übernommene Werte dieses Runs (Statistik-Schlüssel -> Wert).
var reported_totals: Dictionary[String, int] = {}
var run_stats: RunStats = RunStats.new()
## Admin-Modus dieses Runs (Merker und Schalter).
var admin: AdminState = AdminState.new()
## Seelenglas des Irrlichts (wird beim Fortsetzen gespeichert).
var souls: SoulCounter = SoulCounter.new()
## Diener des Grablichts (Gegner-IDs, bleiben über Wellen und beim Fortsetzen erhalten).
var servants: Array[StringName] = []

## Run-Einstellungen aus dem Menü (bleiben über start_run und Neustart erhalten).
var character: CharacterData
var starting_weapon: WeaponData
var difficulty: DifficultyData
## Charakter und Startwaffe beim Start des Runs; "Nochmal" nimmt diese, auch wenn das Admin-Menü den Charakter wechselt.
var setup_character: CharacterData
var setup_weapon: WeaponData


## Sammlungen im Spielstand und in RunStats.collections (Achievements, Phase 15, Paket 9).
const COLLECTION_UNIQUES: String = "uniques"
const COLLECTION_PETS: String = "pets"
const COLLECTION_BOSSES: String = "bosses"
const COLLECTION_BOSS_PHASES: String = "boss_phases"
const TOWERS: TowerConfig = preload("res://data/config/tower_config.tres")

## Pausemenü offen: die Spielzeit läuft nicht weiter.
var _pause_menu_open: bool = false


func _ready() -> void:
	# Spielzeit zählt auch im Shop (Baum pausiert), nur nicht im Pausemenü.
	process_mode = Node.PROCESS_MODE_ALWAYS
	Events.pause_toggled.connect(func(is_paused: bool) -> void: _pause_menu_open = is_paused)
	Events.boss_spawned.connect(_on_boss_spawned)
	Events.boss_phase_changed.connect(_on_boss_phase_changed)
	Events.enemy_killed.connect(_on_enemy_killed)
	Events.enemy_damaged.connect(func(origin: StringName, amount: int) -> void: run_stats.record_damage(origin, amount))
	Events.crystal_destroyed.connect(func(_position: Vector2) -> void: run_stats.crystals_destroyed += 1)
	Events.wave_started.connect(func(_wave_number: int) -> void: run_stats.begin_wave())
	Events.wave_ended.connect(func(wave_number: int) -> void: run_stats.end_wave(wave_number))


func _process(delta: float) -> void:
	if is_run_active and not _pause_menu_open:
		run_stats.play_time += delta


func _on_enemy_killed(data: EnemyData, _position: Vector2, info: DamageInfo) -> void:
	run_stats.enemies_killed += 1
	if data != null:
		run_stats.record_enemy_kill(data.id)
		if data.is_elite:
			run_stats.elite_kills += 1
		if data.is_boss:
			run_stats.boss_kills += 1
			run_stats.add_to_collection(COLLECTION_BOSSES, data.id)
	if info == null:
		return
	run_stats.record_kill(info.origin)
	if DamageSource.kind_of(info.origin) == DamageSource.ALLY:
		run_stats.ally_kills += 1
	if info.is_burn:
		run_stats.burn_kills += 1
	var weapon: Weapon = info.source as Weapon if is_instance_valid(info.source) else null
	if weapon != null and weapon.data != null and weapon.origin_override == &"":
		run_stats.weapon_kills[weapon.data.id] = run_stats.weapon_kills.get(weapon.data.id, 0) + 1


## Boss-Phase 1 gilt beim Erscheinen als erlebt (Achievement Phasenwandler).
func _on_boss_spawned(enemy: Enemy) -> void:
	if enemy.data.is_boss:
		run_stats.add_to_collection(COLLECTION_BOSS_PHASES, boss_phase_id(enemy.data.id, 0))


func _on_boss_phase_changed(enemy: Enemy, phase_index: int) -> void:
	if enemy.data.is_boss:
		run_stats.add_to_collection(COLLECTION_BOSS_PHASES, boss_phase_id(enemy.data.id, phase_index))


## "dimmer_2" für die zweite Phase des Dimmers.
static func boss_phase_id(boss_id: StringName, phase_index: int) -> StringName:
	return StringName("%s_%d" % [boss_id, phase_index + 1])


## Werte dieses Runs, die in die Gesamtstatistik einfließen (Statistik-Schlüssel -> Wert).
## Zuwächse zählen über reported_totals nur einmal, auch wenn der Run zweimal ausgewertet wird (Endlos).
func run_totals() -> Dictionary[String, int]:
	var totals: Dictionary[String, int] = {
		SaveManager.STAT_TOTAL_SPARKS: total_sparks_collected,
		SaveManager.STAT_KILLS: run_stats.enemies_killed,
		SaveManager.STAT_BURN_KILLS: run_stats.burn_kills,
		SaveManager.STAT_CRYSTALS: run_stats.crystals_destroyed,
		SaveManager.STAT_PLAY_TIME: floori(run_stats.play_time),
		SaveManager.STAT_ELITE_KILLS: run_stats.elite_kills,
		SaveManager.STAT_BOSS_KILLS: run_stats.boss_kills,
		SaveManager.STAT_CURSED_KILLS: run_stats.cursed_kills,
	}
	var tower_kills: int = 0
	for origin: StringName in run_stats.source_kills:
		totals[SaveManager.SOURCE_KILLS_PREFIX + String(origin)] = run_stats.source_kills[origin]
		if DamageSource.kind_of(origin) == DamageSource.STRUCTURE and DamageSource.id_of(origin) in TOWERS.tower_kill_ids:
			tower_kills += run_stats.source_kills[origin]
	totals[SaveManager.STAT_TOWER_KILLS] = tower_kills
	for enemy_id: StringName in run_stats.enemy_kills:
		totals[SaveManager.ENEMY_KILLS_PREFIX + String(enemy_id)] = run_stats.enemy_kills[enemy_id]
	for id: StringName in run_stats.purchases:
		totals[SaveManager.PURCHASES_PREFIX + String(id)] = run_stats.purchases[id]
	for weapon_id: StringName in run_stats.weapon_kills:
		totals[SaveManager.weapon_kills_key(weapon_id)] = run_stats.weapon_kills[weapon_id]
	if character != null:
		totals[SaveManager.CHARACTER_RUNS_PREFIX + String(character.id)] = 1
		for weapon_id: StringName in run_stats.weapon_kills:
			totals[SaveManager.character_kills_key(character.id, weapon_id)] = run_stats.weapon_kills[weapon_id]
	return totals


## Startet einen neuen Run. Ohne Seed wird ein zufälliger gewählt.
func start_run(seed_value: int = 0) -> void:
	if seed_value == 0:
		rng.randomize()
		run_seed = rng.seed
	else:
		run_seed = seed_value
	rng.seed = run_seed
	run_id = "%d_%d" % [int(Time.get_unix_time_from_system()), run_seed]
	current_wave = 0
	sparks = 0
	bag = 0
	xp = 0.0
	level = 0
	pending_level_ups = 0
	crates_this_wave = 0
	pending_crates = 0
	pending_legendary_crates = 0
	special_waves.clear()
	total_sparks_collected = 0
	items.clear()
	preferred_tags.clear()
	shop = Shop.create_from_registry()
	max_structures = 0
	run_stats = RunStats.new()
	admin = AdminState.new()
	souls = SoulCounter.new()
	servants.clear()
	endless = false
	endless_start_wave = 0
	run_reported = false
	reported_totals.clear()
	assist_hp = SaveManager.get_assist_factor(SaveManager.ENEMY_HP_KEY)
	assist_damage = SaveManager.get_assist_factor(SaveManager.ENEMY_DAMAGE_KEY)
	assist_speed = SaveManager.get_assist_factor(SaveManager.ENEMY_SPEED_KEY)
	_ensure_setup()
	phase = Phase.WAVE
	is_run_active = true
	Events.run_started.emit(run_seed)


const DEFAULT_CHARACTER: String = "res://data/characters/standardbirne.tres"
const DEFAULT_DIFFICULTY: String = "res://data/difficulties/spannung_0.tres"


## Ohne Menü (Szene direkt gestartet, Tests): Standardbirne, erste Startwaffe, Spannung 0.
func _ensure_setup() -> void:
	if character == null:
		character = load(DEFAULT_CHARACTER)
	if starting_weapon == null or not character.can_use_weapon(starting_weapon):
		starting_weapon = character.starting_weapons[0] if not character.starting_weapons.is_empty() else null
	if difficulty == null:
		difficulty = load(DEFAULT_DIFFICULTY)


## Anzahl Endloswellen bisher (0 vor dem Endlos-Modus).
func endless_level() -> int:
	return maxi(0, current_wave - endless_start_wave) if endless else 0


func set_run_setup(p_character: CharacterData, p_weapon: WeaponData, p_difficulty: DifficultyData) -> void:
	character = p_character
	starting_weapon = p_weapon
	difficulty = p_difficulty
	setup_character = p_character
	setup_weapon = p_weapon


## Vor "Nochmal": Charakter und Startwaffe des letzten Run-Starts wiederherstellen.
func restore_run_setup() -> void:
	if setup_character != null:
		character = setup_character
		starting_weapon = setup_weapon


func end_run(victory: bool) -> void:
	is_run_active = false
	# Tod mitten in der Welle: deren Kampfzeit und Schaden zählen mit.
	run_stats.end_wave()
	set_phase(Phase.ENDED)
	Events.run_ended.emit(victory)


func set_phase(new_phase: Phase) -> void:
	phase = new_phase
	Events.run_phase_changed.emit(new_phase)


## Nächster Schritt nach einer Welle: erst alle Kartons, dann alle Level-ups, dann der Shop.
func advance_post_wave() -> void:
	if pending_crates > 0:
		set_phase(Phase.CRATES)
	elif pending_level_ups > 0:
		set_phase(Phase.LEVEL_UP)
	else:
		set_phase(Phase.SHOP)


func finish_crate() -> void:
	pending_crates = maxi(0, pending_crates - 1)
	pending_legendary_crates = maxi(0, pending_legendary_crates - 1)
	advance_post_wave()


func finish_level_up() -> void:
	pending_level_ups = maxi(0, pending_level_ups - 1)
	Events.xp_changed.emit(xp, xp_needed(), level)
	advance_post_wave()


## Level, dessen Upgrade gerade gewählt wird (für die garantierte Seltenheit).
func level_being_upgraded() -> int:
	return level - pending_level_ups + 1


func item_count(item_id: StringName) -> int:
	var count: int = 0
	for item: ItemData in items:
		if item.id == item_id:
			count += 1
	return count


func item_counts() -> Dictionary[StringName, int]:
	var counts: Dictionary[StringName, int] = {}
	for item: ItemData in items:
		counts[item.id] = counts.get(item.id, 0) + 1
	return counts


func add_item(item: ItemData) -> void:
	items.append(item)
	if item.is_unique():
		run_stats.add_to_collection(COLLECTION_UNIQUES, item.id)
		run_stats.max_uniques = maxi(run_stats.max_uniques, items.filter(func(i: ItemData) -> bool: return i.is_unique()).size())
	for mod: StatModifier in item.get_modifiers():
		if mod.stat == Stats.DODGE and mod.value > 0.0:
			run_stats.dodge_item_taken = true
	Events.item_added.emit(item)


## Zieht Funken ab, wenn genug vorhanden sind.
func spend(amount: int) -> bool:
	if amount > sparks:
		return false
	run_stats.sparks_spent += amount
	add_sparks(-amount)
	return true


func xp_needed() -> float:
	return Economy.xp_for_level(level)


## Ein Funke wurde aufgesammelt. Gibt den tatsächlichen Wert inkl. Beutel-Bonus zurück.
func collect_spark(value: int, xp_gain_pct: float) -> int:
	var bonus: int = mini(bag, value)
	bag -= bonus
	var total: int = value + bonus
	total_sparks_collected += total
	add_sparks(total)
	add_xp(Economy.xp_gain(total, xp_gain_pct))
	return total


func add_sparks(amount: int) -> void:
	sparks = maxi(0, sparks + amount)
	Events.sparks_changed.emit(sparks, bag)


func add_to_bag(amount: int) -> void:
	bag += amount
	Events.sparks_changed.emit(sparks, bag)


func add_xp(amount: float) -> void:
	xp += amount
	while xp >= xp_needed():
		xp -= xp_needed()
		level += 1
		pending_level_ups += 1
		Events.level_up.emit(level)
	Events.xp_changed.emit(xp, xp_needed(), level)


func add_crate(legendary: bool = false) -> void:
	pending_crates += 1
	if legendary:
		pending_legendary_crates += 1
	Events.crate_collected.emit(pending_crates)
