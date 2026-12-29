class_name Player
extends CharacterBody2D
## Spielfigur Bulbro: Bewegung, HP, Regeneration, Trefferablauf und Lebensraub.
## Trefferablauf (GDD 4): Ausweichwurf -> Rüstungsreduktion -> HP abziehen -> Unverwundbarkeit.

signal hp_changed(current: float, maximum: float)
signal damaged(amount: int)
signal dodged
signal died
## Eine Waffe greift an (Zauberzyklus). Spiegelbild-Waffen melden sich nicht.
signal weapon_attacked(weapon: Weapon, target: Damageable)
## Ein Waffen- oder Strukturtreffer (Fluch, Brandchance).
signal enemy_hit(target: Damageable, info: DamageInfo)
## Heilung über Max HP hinaus (Vampirbirne).
signal overhealed(amount: float)
## Ein Effekt hat einen tödlichen Treffer abgefangen (Reservebatterie); `origin` = Herkunft des Effekts.
signal lethal_hit_survived(origin: StringName)

## Sonderregeln, die Charakter-Effekte setzen (PlayerRuleEffect).
enum Rule { NO_REGEN, NO_CRIT }

const GROUP: StringName = &"player"
## Standardanzahl Waffenslots (Charaktere wie die Lichterkette weichen davon ab).
const DEFAULT_WEAPON_SLOTS: int = 6
const AIM_STICK_DEADZONE: float = 0.3
## Effekt-Blitz (Stroboskop): Lichtstärke kurz mal diesem Faktor.
const EFFECT_LIGHT_BOOST: float = 2.5
## Wie schnell das Licht beim Dimmen nachzieht (Anteil der vollen Energie pro Sekunde).
## Ab so vielen Brennpunkt-Einträgen werden abgelaufene entfernt.
const FOCUS_MARK_CLEANUP: int = 64
const LIGHT_DIM_RATE: float = 3.0

@export var config: PlayerConfig

var stats: StatSystem
var current_hp: float = 0.0
var is_dead: bool = false
## Debug-Menü: Treffer werden ignoriert.
var debug_invulnerable: bool = false
## Bewegungsgrenze; leeres Rect = keine Begrenzung. Wird von der Arena gesetzt.
var arena_bounds: Rect2 = Rect2()
## Zufallsquelle für Ausweichen und Lebensraub. Standard: der Run-RNG mit Seed.
var rng: RandomNumberGenerator

var _invulnerable_left: float = 0.0
var _elapsed: float = 0.0
var _last_lifesteal_time: float = -INF
var _known_max_hp: float = 0.0
## Registrierte Trigger-Effekte von Items und Charakter (vom EffectSystem aufgerufen).
var triggers: Array[TriggerEntry] = []
## Herkunft der Effekte, die gerade angewendet werden (Item oder Charakter), für die Trigger.
var _applying_origin: StringName = &""
## Multiplikator für Set-Boni einzelner Klassen (z. B. Kerze: Primitiv doppelt).
var set_bonus_multiplier: Dictionary[StringName, float] = {}

var character: CharacterData
## Klassen-Boni des Charakters (z. B. +50 % Angriffstempo mit Unbewaffnet).
var class_bonuses: Array[ClassBonusEffect] = []
var per_weapon_effects: Array[PerWeaponStatEffect] = []
var standing_still_modifiers: Array[StatModifier] = []
## Boni unter einer HP-Schwelle (Thermosicherung); aktive stehen in `_low_hp_active`.
var low_hp_effects: Array[LowHpStatEffect] = []
var _low_hp_active: Array[LowHpStatEffect] = []

## Modifikatoren aus dem Run (Level-up-Wahl, Max HP pro Level, Aufladungs-Wachstum) – für Fortsetzen gespeichert.
var run_modifiers: Array[StatModifier] = []
## Manuelles Zielen: Waffen feuern in Richtung Maus/rechter Stick statt auf den nächsten Gegner.
var manual_aim: bool = false
## Faktor auf den Mindestabstand zwischen zwei Lebensraub-Heilungen (0,5 = doppeltes Limit).
var lifesteal_interval_factor: float = 1.0
var rules: Dictionary[Rule, bool] = {}
## Vorschau-Spieler (Tooltips der Startwaffen-Auswahl): nicht in der Spielergruppe, ändert keine Run-Werte.
var preview: bool = false

## Schwächungen durch Gegner (Lichtfresser: Reichweite, Teer: Tempo).
var debuffs: PlayerDebuffs = PlayerDebuffs.new()
## Brennglas: Krit-Regeln für Waffentreffer (null = normale Regeln).
var crit_focus: CritFocusEffect
## Faktor auf allen Waffenschaden (Grablicht: 0,8).
var weapon_damage_factor: float = 1.0
## Hochvoltbirne: Stapel je Welle, als dynamische Modifikatoren in update_weapon_modifiers.
var wave_stack_effects: Array[WaveStackEffect] = []
## Ampel: Modifikatoren der aktuellen Phase.
var _stance_modifiers: Array[StatModifier] = []
## Brennpunkt-Markierungen: Instanz-ID des Ziels -> Ablaufzeit (in _elapsed).
var _focus_marks: Dictionary[int, float] = {}
## Zusätzliche Bewegung von außen in diesem Bild (Sog des Nachtschlunds), wird nach der Bewegung geleert.
var _push_velocity: Vector2 = Vector2.ZERO
var _set_modifiers: Array[StatModifier] = []
var _still_active: bool = false
var _aim_direction: Vector2 = Vector2.RIGHT
## Nachschwingendes Zusatzteil des Charakters (Kronleuchter-Kristalle), sonst null.
var _swing: Sprite2D
var _animator: FigureAnimator = FigureAnimator.new()

@onready var _visual: Node2D = $Visual
@onready var _sprite: Sprite2D = $Visual/Sprite
@onready var _light: PointLight2D = $Light
@onready var weapon_slots: WeaponSlots = $WeaponSlots
## Begleiter (Phase 15, Paket 8); rebuild() lässt sie unverändert.
@onready var pet_slots: PetSlots = $PetSlots
@onready var _collision: CollisionShape2D = $CollisionShape


func _ready() -> void:
	if not preview:
		add_to_group(GROUP)
	if rng == null:
		rng = GameState.rng
	stats = StatSystem.new(config.base_stats)
	_seed_sources()
	stats.stats_changed.connect(_on_stats_changed)
	_known_max_hp = get_max_hp()
	current_hp = _known_max_hp
	_light.color = config.light_color
	_light.energy = config.light_energy
	_light.texture_scale = config.light_texture_scale
	weapon_slots.player = self
	weapon_slots.max_slots = config.weapon_slots
	weapon_slots.orbit_radius = config.weapon_orbit_radius
	weapon_slots.weapons_changed.connect(update_weapon_modifiers)
	weapon_slots.weapons_changed.connect(_track_run)
	pet_slots.player = self
	weapon_slots.weapons_changed.connect(pet_slots.refresh_weapons)
	pet_slots.pets_changed.connect(_track_pets)
	Juice.idle_bob(_visual)
	Events.level_up.connect(_on_level_up)
	Events.wave_ended.connect(_on_wave_ended)
	Events.sparks_changed.connect(func(sparks: int, _bag: int) -> void: stats.set_source(Stats.SOURCE_SPARKS, sparks))
	Events.xp_changed.connect(func(_xp: float, _needed: float, level: int) -> void: stats.set_source(Stats.SOURCE_LEVEL, level))
	hp_changed.connect(func(_current: float, _maximum: float) -> void: update_low_hp())
	manual_aim = SaveManager.get_option(SaveManager.MANUAL_AIM_KEY, false)
	hp_changed.emit(current_hp, _known_max_hp)


func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed(&"toggle_aim") and GameState.phase == GameState.Phase.WAVE:
		manual_aim = not manual_aim
		get_viewport().set_input_as_handled()


## Zielrichtung beim manuellen Zielen: rechter Stick, sonst Maus.
func get_aim_direction() -> Vector2:
	var stick: Vector2 = Vector2(Input.get_joy_axis(0, JOY_AXIS_RIGHT_X), Input.get_joy_axis(0, JOY_AXIS_RIGHT_Y))
	if stick.length() > AIM_STICK_DEADZONE:
		_aim_direction = stick.normalized()
	elif is_inside_tree():
		var to_mouse: Vector2 = get_global_mouse_position() - get_center()
		if not to_mouse.is_zero_approx():
			_aim_direction = to_mouse.normalized()
	return _aim_direction


func add_run_modifier(mod: StatModifier) -> void:
	run_modifiers.append(mod)
	stats.add_modifier(mod)


func _physics_process(delta: float) -> void:
	_elapsed += delta
	if _invulnerable_left > 0.0:
		_invulnerable_left -= delta
	if is_dead:
		return
	if _animator.is_animated():
		_sprite.texture = _animator.advance(delta)
	debuffs.tick(delta)
	_update_light_dim()
	var direction: Vector2 = Input.get_vector(&"move_left", &"move_right", &"move_up", &"move_down")
	velocity = direction * get_move_speed()
	var own_velocity: Vector2 = velocity
	velocity += _push_velocity
	_push_velocity = Vector2.ZERO
	move_and_slide()
	velocity = own_velocity
	_clamp_to_arena()
	Juice.walk_tilt(_visual, velocity)
	if _swing != null:
		Juice.swing(_swing, velocity, delta)
	_update_standing_still()
	_regenerate(delta)


func get_max_hp() -> float:
	return CombatMath.effective_max_hp(stats.get_stat(Stats.MAX_HP))


func get_move_speed() -> float:
	return CombatMath.move_speed(config.base_move_speed, stats.get_stat(Stats.SPEED)) * debuffs.factor(PlayerDebuffs.SPEED)


## Bewegung von außen für dieses Bild (z. B. Sog); mehrere Quellen addieren sich.
func push(push_velocity: Vector2) -> void:
	_push_velocity += push_velocity


## Lichtfresser: Das Licht wird so stark gedimmt wie die Reichweite (sichtbarer Hinweis auf die Schwächung).
func _update_light_dim() -> void:
	var target: float = config.light_energy * debuffs.factor(PlayerDebuffs.RANGE)
	if _light.energy >= target and not debuffs.is_active(PlayerDebuffs.RANGE):
		return  # kein Dimmen aktiv; ein Effekt-Blitz (effect_flash) darf heller sein
	_light.energy = move_toward(_light.energy, target, config.light_energy * get_physics_process_delta_time() * LIGHT_DIM_RATE)


func get_pickup_radius() -> float:
	return Economy.pickup_radius(config.pickup_radius, stats.get_stat(Stats.PICKUP_RANGE_PCT))


func get_body_texture() -> Texture2D:
	# Grundbild statt des gerade gezeigten Animationsbilds (sonst übernimmt z. B. das Spiegelbild ein Blinzeln).
	return character.texture if character != null else _sprite.texture


## Körpermitte in Weltkoordinaten (Ziel für Pickups).
func get_center() -> Vector2:
	return _collision.global_position


func is_invulnerable() -> bool:
	return _invulnerable_left > 0.0


## Wendet einen gegnerischen Treffer an. Gibt den tatsächlich erlittenen Schaden zurück (0 = ausgewichen oder unverwundbar).
func take_hit(raw_damage: float) -> int:
	if is_dead or is_invulnerable() or debug_invulnerable:
		return 0
	var amount: int = CombatMath.resolve_incoming_damage(
		raw_damage, stats.get_stat(Stats.ARMOR), stats.get_stat(Stats.DODGE), config.dodge_cap, rng.randf())
	if amount == 0:
		GameState.run_stats.dodges += 1
		dodged.emit()
		return 0
	GameState.run_stats.damage_taken += amount
	if not GameState.admin.infinite_hp:
		current_hp = maxf(0.0, current_hp - amount)
	_invulnerable_left = config.invulnerability_time
	Juice.hit_flash(_sprite)
	if current_hp <= 0.0:
		_prevent_death()
	damaged.emit(amount)
	hp_changed.emit(current_hp, get_max_hp())
	if current_hp <= 0.0:
		_die()
	return amount


## Fragt die Trigger-Effekte, ob einer den tödlichen Treffer abfängt (setzt dann selbst die HP).
func _prevent_death() -> void:
	var ctx: EffectContext = EffectContext.create(self)
	for entry: TriggerEntry in triggers:
		ctx.origin = entry.origin
		if entry.effect.on_lethal_hit(ctx, entry):
			lethal_hit_survived.emit(entry.origin)
			return


## Herkunft der Effekte, die gerade angewendet werden (für Umrechnungen und Trigger).
func applying_origin() -> StringName:
	return _applying_origin


func apply_item(item: ItemData) -> void:
	_applying_origin = DamageSource.item(item.id)
	for effect: ItemEffect in item.effects:
		effect.apply(self)
	_applying_origin = &""


## Charakter anwenden: Grafik, Waffenslots, Effekte, Sonderregeln, Shop-Vorlieben.
func apply_character(data: CharacterData) -> void:
	character = data
	_apply_character_visuals(data)
	_apply_character_rules(data)
	update_weapon_modifiers()


## Waffenslots, Set-Multiplikatoren, Effekte und Shop-Vorlieben (ohne Grafik).
func _apply_character_rules(data: CharacterData) -> void:
	if data.weapon_slots > 0:
		weapon_slots.max_slots = data.weapon_slots
	set_bonus_multiplier = data.set_bonus_multiplier.duplicate()
	if data.no_set_bonuses:
		for weapon_class: StringName in WeaponClasses.ALL:
			set_bonus_multiplier[weapon_class] = 0.0
	weapon_slots.overload_pct = data.overload_damage_pct
	_applying_origin = DamageSource.character(data.id)
	for effect: ItemEffect in data.effects:
		_apply_character_effect(effect)
	_applying_origin = &""
	GameState.preferred_tags = data.preferred_tags.duplicate()


## Baut alle Werte neu auf: Grundwerte, Charakter, Items (in Kaufreihenfolge), Run-Modifikatoren, Set-Boni.
## Ergibt dieselben Werte wie der normale Aufbau im Run. Trigger-Effekte, die es weiterhin gibt, behalten ihren
## Zustand (Timer, Zähler, erzeugte Drohnen/Spiegelbild/Geister); weggefallene räumen ihre Knoten auf,
## neue starten während einer Welle sofort. Waffen und aktuelle HP bleiben (HP höchstens bis Max HP).
func rebuild() -> void:
	var hp: float = current_hp
	var old_triggers: Array[TriggerEntry] = triggers.duplicate()
	triggers.clear()
	stats.stats_changed.disconnect(_on_stats_changed)
	stats = StatSystem.new(config.base_stats)
	_seed_sources()
	class_bonuses.clear()
	per_weapon_effects.clear()
	standing_still_modifiers.clear()
	wave_stack_effects.clear()
	_stance_modifiers = []
	weapon_damage_factor = 1.0
	weapon_slots.overload_pct = 0.0
	_still_active = false
	low_hp_effects.clear()
	_low_hp_active.clear()
	rules.clear()
	crit_focus = null
	lifesteal_interval_factor = 1.0
	set_bonus_multiplier.clear()
	_set_modifiers = []
	weapon_slots.max_slots = config.weapon_slots
	if character != null:
		_apply_character_rules(character)
	for item: ItemData in GameState.items:
		apply_item(item)
	stats.add_modifiers(run_modifiers)
	update_weapon_modifiers()
	_reconcile_triggers(old_triggers)
	stats.stats_changed.connect(_on_stats_changed)
	_known_max_hp = get_max_hp()
	current_hp = minf(hp, _known_max_hp)
	hp_changed.emit(current_hp, _known_max_hp)


## Quellen der Umrechnungen (Level, Funken) aus dem Run übernehmen.
func _seed_sources() -> void:
	stats.set_source(Stats.SOURCE_LEVEL, GameState.level)
	stats.set_source(Stats.SOURCE_SPARKS, GameState.sparks)


## Neu registrierte Trigger übernehmen den Zustand ihres Vorgängers (gleiche Effekt-Resource, gleiche Reihenfolge).
func _reconcile_triggers(old_triggers: Array[TriggerEntry]) -> void:
	var ctx: EffectContext = EffectContext.create(self)
	var in_wave: bool = GameState.is_run_active and GameState.phase == GameState.Phase.WAVE
	var unmatched: Array[TriggerEntry] = old_triggers.duplicate()
	for i in triggers.size():
		var fresh: TriggerEntry = triggers[i]
		var previous: TriggerEntry = null
		for old: TriggerEntry in unmatched:
			if old.effect == fresh.effect:
				previous = old
				break
		if previous != null:
			unmatched.erase(previous)
			triggers[i] = previous
		elif in_wave:
			ctx.origin = fresh.origin
			fresh.effect.on_wave_started(ctx, fresh)
	for old: TriggerEntry in unmatched:
		ctx.origin = old.origin
		old.effect.on_wave_ended(ctx, old)


## Admin: Charakter wechseln. Werte werden neu berechnet, Waffen bleiben (auch über dem neuen Slot-Limit).
## Laufende Werte des Runs (Seelenglas, Zähler von Items) bleiben, Effekte des alten Charakters enden.
func switch_character(data: CharacterData) -> void:
	character = data
	_reset_character_visuals()
	_apply_character_visuals(data)
	rebuild()
	GameState.character = data


func _reset_character_visuals() -> void:
	Juice.stop_idle(_visual)
	Juice.stop_flicker(_sprite)
	Juice.idle_bob(_visual)
	_light.color = config.light_color
	if _swing != null:
		_swing.queue_free()
		_swing = null


## Admin: Level direkt setzen. Der Max-HP-Bonus pro Level wird angepasst, Upgrade-Karten gibt es nicht.
func admin_set_level(level: int) -> void:
	var delta: int = level - GameState.level
	GameState.level = maxi(0, level)
	GameState.xp = 0.0
	if delta > 0:
		for i in delta:
			add_run_modifier(StatModifier.create(Stats.MAX_HP, config.max_hp_per_level))
	else:
		for i in -delta:
			for j in range(run_modifiers.size() - 1, -1, -1):
				var mod: StatModifier = run_modifiers[j]
				if mod.stat == Stats.MAX_HP and mod.kind == StatModifier.Kind.FLAT and is_equal_approx(mod.value, config.max_hp_per_level):
					run_modifiers.remove_at(j)
					stats.remove_modifier(mod)
					break
	Events.xp_changed.emit(GameState.xp, GameState.xp_needed(), GameState.level)


## Lichtfarbe, Animationsstil und nachschwingende Teile des Charakters.
func _apply_character_visuals(data: CharacterData) -> void:
	_sprite.texture = data.texture
	_sprite.offset = Vector2(0.0, -data.texture.get_height() * 0.5)
	_animator.setup(data.texture, data.anim_frames, data.blink_texture)
	if data.light_color.a > 0.0:
		_light.color = data.light_color
	if data.idle_style == CharacterData.IdleStyle.HOVER_FLICKER:
		Juice.hover(_visual)
		Juice.flicker(_sprite)
	if data.swing_texture != null:
		var size: Vector2 = data.texture.get_size()
		_swing = Sprite2D.new()
		_swing.texture = data.swing_texture
		_swing.centered = false
		_swing.material = _sprite.material
		_swing.position = Vector2(data.swing_pivot.x - size.x * 0.5, data.swing_pivot.y - size.y)
		_swing.offset = -data.swing_pivot
		_visual.add_child(_swing)


## Kurzes Aufleuchten von Figur und Licht, wenn ein Effekt auslöst (Stroboskop-Blitz).
func effect_flash() -> void:
	Juice.effect_flash(_sprite)
	var tween: Tween = _light.create_tween()
	tween.tween_property(_light, "energy", config.light_energy * EFFECT_LIGHT_BOOST, Juice.EFFECT_FLASH_TIME * 0.3)
	tween.tween_property(_light, "energy", config.light_energy, Juice.EFFECT_FLASH_TIME * 0.7)


## Flache Stat-Boni des Charakters gehen in die Basis: "X-Modifikationen" wirken nur auf spätere Zuwächse.
func _apply_character_effect(effect: ItemEffect) -> void:
	var stat_effect: StatEffect = effect as StatEffect
	if stat_effect == null:
		effect.apply(self)
		return
	for mod: StatModifier in stat_effect.modifiers:
		if mod.kind == StatModifier.Kind.FLAT:
			stats.add_base_value(mod.stat, mod.value)
		else:
			stats.add_modifier(mod)


func can_use_weapon(weapon: WeaponData) -> bool:
	return character == null or character.can_use_weapon(weapon)


## Summe der Klassen-Boni auf `stat` für eine Waffe mit diesen Klassen.
func class_bonus(stat: StringName, classes: Array[StringName]) -> float:
	var total: float = 0.0
	for bonus: ClassBonusEffect in class_bonuses:
		if bonus.stat == stat and bonus.weapon_class in classes:
			total += bonus.value
	return total


## Waffenabhängige Modifikatoren neu berechnen: Klassen-Set-Boni (GDD 8) und Effekte pro Waffe.
func update_weapon_modifiers() -> void:
	var counts: Dictionary[StringName, int] = {}
	for weapon: Weapon in weapon_slots.get_weapons():
		for weapon_class: StringName in weapon.data.classes:
			counts[weapon_class] = counts.get(weapon_class, 0) + 1
	var new_mods: Array[StatModifier] = []
	for res: Resource in DataRegistry.get_all("sets"):
		var set_bonus: SetBonusData = res as SetBonusData
		var factor: float = set_bonus_multiplier.get(set_bonus.weapon_class, 1.0)
		for mod: StatModifier in set_bonus.modifiers_for(counts.get(set_bonus.weapon_class, 0)):
			new_mods.append(StatModifier.create(mod.stat, mod.value * factor, mod.kind))
	var weapon_count: int = weapon_slots.get_weapons().size()
	for effect: PerWeaponStatEffect in per_weapon_effects:
		new_mods.append(StatModifier.create(effect.stat, effect.value_per_weapon * weapon_count))
	for effect: WaveStackEffect in wave_stack_effects:
		new_mods.append_array(effect.modifiers_for(effect.stacks()))
	stats.remove_modifiers(_set_modifiers)
	_set_modifiers = new_mods
	stats.add_modifiers(new_mods)


func get_set_modifiers() -> Array[StatModifier]:
	return _set_modifiers


func add_trigger(effect: ItemEffect) -> void:
	triggers.append(TriggerEntry.create(effect, _applying_origin))


## Heilt und gibt die tatsächlich geheilten HP zurück. Überschuss meldet `overhealed`.
func heal(amount: float) -> float:
	if is_dead or amount <= 0.0:
		return 0.0
	var before: float = current_hp
	current_hp = minf(current_hp + amount, get_max_hp())
	var healed: float = current_hp - before
	GameState.run_stats.healed += healed
	hp_changed.emit(current_hp, get_max_hp())
	if amount > healed:
		overhealed.emit(amount - healed)
	return healed


## HP-Verlust ohne Ausweichen, Rüstung und Unverwundbarkeit (Vampirbirne); nie unter `min_hp`.
func drain_hp(amount: float, min_hp: float) -> void:
	if is_dead or current_hp <= min_hp:
		return
	current_hp = maxf(min_hp, current_hp - amount)
	hp_changed.emit(current_hp, get_max_hp())


func has_rule(rule: Rule) -> bool:
	return rules.get(rule, false)


## Von Waffen bei jedem Treffer aufgerufen. Gibt true zurück, wenn Lebensraub geheilt hat.
func try_lifesteal() -> bool:
	if not CombatMath.lifesteal_ready(_elapsed, _last_lifesteal_time, lifesteal_interval_factor):
		return false
	if rng.randf() >= CombatMath.lifesteal_chance(stats.get_stat(Stats.LIFESTEAL)):
		return false
	_last_lifesteal_time = _elapsed
	GameState.run_stats.lifesteal_healed += heal(1.0)
	return true


func _regenerate(delta: float) -> void:
	if has_rule(Rule.NO_REGEN):
		return
	var per_second: float = CombatMath.hp_regen_per_second(stats.get_stat(Stats.HP_REGEN))
	if per_second > 0.0 and current_hp < get_max_hp():
		heal(per_second * delta)


func _clamp_to_arena() -> void:
	if not arena_bounds.has_area():
		return
	var margin: Vector2 = Vector2.ONE * config.collision_radius
	global_position = global_position.clamp(arena_bounds.position + margin, arena_bounds.end - margin)


## Blitzlicht: Modifikatoren gelten nur, solange der Spieler stillsteht.
func _update_standing_still() -> void:
	if standing_still_modifiers.is_empty():
		return
	var still: bool = velocity.is_zero_approx()
	if still == _still_active:
		return
	_still_active = still
	if still:
		stats.add_modifiers(standing_still_modifiers)
	else:
		stats.remove_modifiers(standing_still_modifiers)


## Thermosicherung: Boni gelten, solange die HP unter der Schwelle des Effekts liegen.
func update_low_hp() -> void:
	if low_hp_effects.is_empty():
		return
	var share: float = current_hp / maxf(get_max_hp(), 1.0) * CombatMath.PERCENT
	for effect: LowHpStatEffect in low_hp_effects:
		var active: bool = not is_dead and share < effect.hp_below_pct
		if active == (effect in _low_hp_active):
			continue
		if active:
			_low_hp_active.append(effect)
			stats.add_modifiers(effect.modifiers)
		else:
			_low_hp_active.erase(effect)
			stats.remove_modifiers(effect.modifiers)


func is_low_hp_active(effect: LowHpStatEffect) -> bool:
	return effect in _low_hp_active


## Werte für Freischaltungen mitschreiben (höchster Schaden-%, Tempo-%, verschiedene Waffen, nur Primitiv).
func _track_run() -> void:
	if preview:
		return
	var run: RunStats = GameState.run_stats
	run.max_damage_pct = maxf(run.max_damage_pct, stats.get_stat(Stats.DAMAGE_PCT))
	run.max_speed_pct = maxf(run.max_speed_pct, stats.get_stat(Stats.SPEED))
	run.max_elemental = maxf(run.max_elemental, stats.get_stat(Stats.ELEMENTAL_DMG))
	run.max_crit_pct = maxi(run.max_crit_pct, floori(stats.get_stat(Stats.CRIT_CHANCE)))
	var ids: Dictionary[StringName, bool] = {}
	var classes: Dictionary[StringName, int] = {}
	for weapon: Weapon in weapon_slots.get_weapons():
		ids[weapon.data.id] = true
		if WeaponClasses.PRIMITIVE not in weapon.data.classes:
			run.primitive_only = false
		for weapon_class: StringName in weapon.data.classes:
			classes[weapon_class] = classes.get(weapon_class, 0) + 1
	run.max_distinct_weapons = maxi(run.max_distinct_weapons, ids.size())
	run.max_classes = maxi(run.max_classes, classes.size())
	run.max_weapons = maxi(run.max_weapons, weapon_slots.get_weapons().size())
	run.max_class_weapons = maxi(run.max_class_weapons, classes.values().max() if not classes.is_empty() else 0)


## Achievements: entdeckte Begleiter und höchstes Begleiter-Tier.
func _track_pets() -> void:
	if preview:
		return
	for pet: Pet in pet_slots.get_pets():
		GameState.run_stats.add_to_collection(GameState.COLLECTION_PETS, pet.data.id)
		GameState.run_stats.max_pet_tier = maxi(GameState.run_stats.max_pet_tier, pet.tier)


## Aufgeben im Pausemenü: Run sofort als Niederlage beenden.
func kill() -> void:
	if not is_dead:
		_die()


func _die() -> void:
	is_dead = true
	current_hp = 0.0
	died.emit()
	Events.player_died.emit()
	weapon_slots.hide()
	Juice.squash_pop(_visual)


## Spiegelkugel-Freischaltung: höchste Zahl gleicher Waffen beim Ende einer Welle.
func _on_wave_ended(_wave_number: int) -> void:
	if is_dead:
		return
	var counts: Dictionary[StringName, int] = {}
	for weapon: Weapon in weapon_slots.get_weapons():
		counts[weapon.data.id] = counts.get(weapon.data.id, 0) + 1
	var run: RunStats = GameState.run_stats
	run.max_same_weapons = maxi(run.max_same_weapons, counts.values().max() if not counts.is_empty() else 0)


## Jedes Level-up gibt sofort Max HP; die Upgrade-Auswahl folgt am Wellenende.
func _on_level_up(new_level: int) -> void:
	stats.set_source(Stats.SOURCE_LEVEL, new_level)
	add_run_modifier(StatModifier.create(Stats.MAX_HP, config.max_hp_per_level))


## Steigt Max HP, steigen die aktuellen HP um denselben Betrag; sinkt es, werden sie nur gekappt.
func _on_stats_changed() -> void:
	var new_max: float = get_max_hp()
	if new_max > _known_max_hp:
		current_hp += new_max - _known_max_hp
	current_hp = minf(current_hp, new_max)
	_known_max_hp = new_max
	hp_changed.emit(current_hp, new_max)
	_track_run()


## Brennpunkt setzen (Brennglas).
func set_focus_mark(target: Object, duration: float) -> void:
	_focus_marks[target.get_instance_id()] = _elapsed + duration


## true, wenn das Ziel gerade als Brennpunkt markiert ist; die Markierung wird dabei verbraucht.
func consume_focus_mark(target: Object) -> bool:
	var id: int = target.get_instance_id()
	var until: float = _focus_marks.get(id, -INF)
	_focus_marks.erase(id)
	if _focus_marks.size() > FOCUS_MARK_CLEANUP:
		for key: int in _focus_marks.keys():
			if _focus_marks[key] < _elapsed:
				_focus_marks.erase(key)
	return until >= _elapsed


## Ampel: ersetzt die Modifikatoren der bisherigen Phase.
func set_stance_modifiers(mods: Array[StatModifier]) -> void:
	stats.remove_modifiers(_stance_modifiers)
	_stance_modifiers = mods
	stats.add_modifiers(mods)


## Wechselt das Aussehen (Ampel-Phasen); leere Bilder lassen die Animation weg.
func set_figure(base: Texture2D, frames: Array[Texture2D], blink: Texture2D) -> void:
	_sprite.texture = base
	_animator.setup(base, frames, blink)


## Signalfeuer: eine weitere Kopie der Tier-IV-Waffe wird zu Überladung (+Schaden für den Rest des Runs).
func add_overload(pct: float) -> void:
	add_run_modifier(StatModifier.create(Stats.DAMAGE_PCT, pct))
	GameState.run_stats.overloads += 1


func get_figure_sprite() -> Sprite2D:
	return _sprite
