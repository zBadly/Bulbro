class_name Enemy
extends Damageable
## Gepoolter Gegner. Werte kommen aus EnemyData, die Bewegung aus einer Verhaltens-Komponente.
## Kontaktschaden per Abstandsprüfung (günstiger als Area2D bei 100 Gegnern).

signal died(enemy: Enemy)
## Bitte an den WaveManager, Gegner zu erzeugen (Beschwörung, Brutsack).
signal summon_requested(data: EnemyData, count: int, position: Vector2)

const OUTLINE_SHADER: Shader = preload("res://art/shaders/outline.gdshader")
const BUFF_OUTLINE_PARAM: StringName = &"outline_color"
const BUFF_COLOR: Color = Color("#E74C3C")
## Status-Farbton im Shader (Alpha = Stärke); NO_TINT = kein Status.
const TINT_PARAM: StringName = &"tint_color"
const NO_TINT: Color = Color(1.0, 1.0, 1.0, 0.0)

const COMBAT: CombatConfig = preload("res://data/config/combat_config.tres")
const STATUS: StatusConfig = preload("res://data/config/status_config.tres")
const PHASES: BossPhaseConfig = preload("res://data/config/boss_phase_config.tres")
const OUTLINE_WIDTH_PARAM: StringName = &"outline_width"
const BLOCKED_TEXT_KEY: String = "BLOCKED_TEXT"
## Gruppe der gerade verfluchten Gegner (Zähler für die Schwarzlicht-Freischaltung).
const CURSED_GROUP: StringName = &"cursed_enemies"
const BURN_TEXTURE: Texture2D = preload("res://art/fx/burn_flames.svg")
const ICE_TEXTURE: Texture2D = preload("res://art/fx/ice_crystals.svg")
const ROOT_TEXTURE: Texture2D = preload("res://art/fx/root_vines.svg")

var data: EnemyData
var pool: ObjectPool
var player: Player
var arena_bounds: Rect2 = Rect2()
var rng: RandomNumberGenerator
var wave: int = 1
var max_hp: float = 0.0
var hp: float = 0.0
var damage: float = 0.0
var speed: float = 0.0
var projectile_damage: float = 0.0
## Multiplikator auf alle Tempos (Gegnertempo-Stat, Verstärker-Buff).
var speed_factor: float = 1.0
var is_buffed: bool = false
## Zusätzlicher HP-Faktor für diesen Spawn (z. B. Elites auf Welle 11/12, doppelter Boss).
var hp_multiplier: float = 1.0
## Faktor auf Kontakt- und Projektilschaden (Endlos-Bosse je Zyklus), beim Spawn gesetzt.
var damage_multiplier: float = 1.0
var curse: CurseStatus = CurseStatus.new()
var slow: SlowStatus = SlowStatus.new()

var _alive: bool = false
var _behavior: EnemyBehavior
var _contact_distance: float = 0.0
var _last_hit: DamageInfo
var _burn_damage: float = 0.0
var _burn_ticks_left: int = 0
var _burn_timer: float = 0.0
## Rundungsrest der Teil-Ticks (CombatConfig.burn_tick_split)
var _burn_carry: float = 0.0
var _burn_source: Player
## Herkunft von Brand und Fluch (Run-Statistik).
var _burn_origin: StringName = &""
var _curse_origin: StringName = &""
var _flash_material: ShaderMaterial
var _buff_material: ShaderMaterial
## Phasen-Aura der Elites und Bosse (Kontur in der Farbe der aktuellen Phase), erst bei Bedarf erzeugt.
var _aura_material: ShaderMaterial
## Unverwundbar nach einem Phasenwechsel (s); Treffer zeigen dann gedrosselt "Immun".
var _invulnerable_left: float = 0.0
var _immune_text_cooldown: float = 0.0
var _root_immune_left: float = 0.0
var _curse_marker: CurseMarker
## Flammen auf brennenden Gegnern und Eis/Ranken an den Füßen (eingefroren/festgehalten).
var _burn_fx: Sprite2D
var _hold_fx: Sprite2D
var _burn_fx_scale: Vector2 = Vector2.ONE
var _rooted: bool = false
var _frost_particle_left: float = 0.0
## HP-Leiste unter normalen Gegnern (null bei Elites und Bossen).
var _hp_bar: EnemyHpBar
## Kampfzeit beim Erscheinen (Elites und Bosse: Achievement "Kurzer Prozess").
var _spawn_combat_time: float = 0.0
## Zählung der gleichzeitig Eingefrorenen/Festgehaltenen ist für dieses Bild schon angefordert.
static var _frozen_count_queued: bool = false

var _animator: FigureAnimator = FigureAnimator.new()

@onready var visual: Node2D = $Visual
@onready var _sprite: Sprite2D = $Visual/Sprite
@onready var _shape: CollisionShape2D = $CollisionShape


## Einmalig nach dem Erzeugen im Pool: legt Grafik, Kollision und Verhalten fest.
func setup(p_data: EnemyData) -> void:
	data = p_data
	_sprite.texture = data.texture
	var half_height: float = data.texture.get_height() * 0.5
	_sprite.offset = Vector2(0.0, -half_height)
	hit_height = data.hit_height if data.hit_height > 0.0 else half_height
	_shape.position = Vector2(0.0, -hit_height)
	_animator.setup(data.texture, data.anim_frames, data.blink_texture)
	(_shape.shape as CircleShape2D).radius = data.collision_radius
	_flash_material = _sprite.material as ShaderMaterial
	_buff_material = ShaderMaterial.new()
	_buff_material.shader = OUTLINE_SHADER
	_buff_material.set_shader_parameter(BUFF_OUTLINE_PARAM, BUFF_COLOR)
	_curse_marker = CurseMarker.new()
	_curse_marker.position = Vector2(0.0, -data.texture.get_height() - STATUS.curse_marker_gap)
	visual.add_child(_curse_marker)
	var body_width: float = data.collision_radius * 2.0 * STATUS.status_overlay_scale
	_hold_fx = _make_overlay(visual, Vector2(0.0, -ICE_TEXTURE.get_height() * 0.35 * body_width / ICE_TEXTURE.get_width()), body_width / ICE_TEXTURE.get_width())
	_burn_fx = _make_overlay(visual, Vector2(0.0, -half_height * 0.9), body_width * 0.8 / BURN_TEXTURE.get_width())
	_burn_fx.texture = BURN_TEXTURE
	_burn_fx_scale = _burn_fx.scale
	if not data.is_elite and not data.is_boss and not data.hide_hp_bar:
		_hp_bar = EnemyHpBar.new()
		_hp_bar.setup(data.collision_radius)
		add_child(_hp_bar)
	_behavior = data.behavior.create_behavior()
	_behavior.enemy = self
	add_child(_behavior)


func _make_overlay(parent: Node2D, at: Vector2, factor: float) -> Sprite2D:
	var overlay: Sprite2D = Sprite2D.new()
	overlay.position = at
	overlay.scale = Vector2.ONE * factor
	overlay.visible = false
	parent.add_child(overlay)
	return overlay


## Beim Holen aus dem Pool: setzt Werte für die Welle und spielt das Pop-in.
func activate(p_wave: int, spawn_position: Vector2, p_player: Player, bounds: Rect2, p_rng: RandomNumberGenerator) -> void:
	wave = p_wave
	player = p_player
	arena_bounds = bounds
	rng = p_rng
	global_position = spawn_position
	var difficulty: DifficultyData = GameState.difficulty
	var hp_factor: float = 1.0 + (difficulty.enemy_hp_pct / CombatMath.PERCENT if difficulty != null else 0.0)
	var damage_factor: float = 1.0 + (difficulty.enemy_damage_pct / CombatMath.PERCENT if difficulty != null else 0.0)
	var endless_level: int = GameState.endless_level()
	hp_factor *= EndlessRules.hp_factor(endless_level)
	damage_factor *= EndlessRules.damage_factor(endless_level) * damage_multiplier
	max_hp = data.hp_for_wave(wave) * hp_factor * hp_multiplier * GameState.assist_hp
	hp = max_hp
	damage = data.damage_for_wave(wave) * damage_factor * GameState.assist_damage
	projectile_damage = data.projectile_damage_for_wave(wave) * damage_factor * GameState.assist_damage
	speed_factor = maxf(0.0, 1.0 + p_player.stats.get_stat(Stats.ENEMY_SPEED_PCT) / CombatMath.PERCENT) * GameState.assist_speed * EndlessRules.speed_factor(endless_level)
	speed = rng.randf_range(data.speed_min, data.speed_max) * speed_factor
	is_buffed = false
	_sprite.material = _flash_material
	_invulnerable_left = 0.0
	_immune_text_cooldown = 0.0
	_flash_material.set_shader_parameter(Juice.FLASH_PARAM, 0.0)
	knockback_velocity = Vector2.ZERO
	_last_hit = null
	_burn_ticks_left = 0
	_clear_statuses()
	_contact_distance = data.collision_radius + player.config.collision_radius
	_sprite.flip_h = false
	visual.rotation = 0.0
	_animator.reset()
	_sprite.texture = data.texture
	_sprite.scale = Vector2.ONE
	(_shape.shape as CircleShape2D).radius = data.collision_radius
	_shape.position = Vector2(0.0, -hit_height)
	_alive = true
	_update_hp_bar()
	_behavior.reset()
	Juice.spawn_pop(visual).finished.connect(_on_spawned, CONNECT_ONE_SHOT)
	if data.is_boss or data.is_elite:
		_spawn_combat_time = GameState.run_stats.combat_time()
		Events.boss_spawned.emit(self)


func is_alive() -> bool:
	return _alive


func direction_to_player() -> Vector2:
	return global_position.direction_to(player.global_position)


func distance_to_player() -> float:
	return global_position.distance_to(player.global_position)


func take_damage(info: DamageInfo) -> void:
	if not _alive:
		return
	if _invulnerable_left > 0.0:
		_show_immune()
		return
	if _behavior.blocks_hit(info):
		_show_blocked()
		return
	var amount: int = info.amount
	if GameState.admin.damage_factor != 1.0:
		amount = roundi(amount * GameState.admin.damage_factor)
	if curse.is_active():
		amount = maxi(CombatMath.MIN_DAMAGE, roundi(amount * curse.damage_taken_factor()))
	# Gezählt wird nur der Schaden, den der Gegner wirklich verliert (kein Overkill).
	var dealt: int = mini(amount, ceili(hp))
	_last_hit = info
	if info.is_burn:
		Events.enemy_burn_damaged.emit(info.origin, dealt)
	if info.bonus_origin.is_empty():
		Events.enemy_damaged.emit(info.origin, dealt)
	else:
		# Verstärkter Angriff: Zusatzschaden für das Item; tötet erst der Zusatz, zählt auch der Kill dafür.
		var bonus: int = roundi(dealt * info.bonus_share)
		Events.enemy_damaged.emit(info.origin, dealt - bonus)
		Events.enemy_damaged.emit(info.bonus_origin, bonus)
		if float(amount - roundi(amount * info.bonus_share)) < hp and amount >= hp:
			_last_hit = info.with_origin(info.bonus_origin)
	hp -= amount
	GameState.run_stats.max_hit = maxi(GameState.run_stats.max_hit, amount)
	_update_hp_bar()
	Juice.hit_flash(_sprite)
	AudioManager.play(&"hit_crit" if info.is_crit else &"hit")
	Fx.particles(get_tree(), ParticleFx.Kind.HIT, get_hit_position(), info.knockback_dir)
	if info.is_crit:
		Fx.hit_stop(get_tree())
	Pools.spawn_damage_number(get_tree(), amount, info.is_crit, get_hit_position())
	apply_knockback(info.knockback_dir * info.knockback * COMBAT.knockback_to_speed * (1.0 - data.knockback_resistance))
	if hp <= 0.0:
		die()


## Tod durch Schaden: Drops auslösen und Tod-Animation abspielen.
func die() -> void:
	if not _alive:
		return
	_alive = false
	if _hp_bar != null:
		_hp_bar.hide()
	if is_burning():
		Events.burning_enemy_killed.emit(global_position)
		_jump_burn()
	if is_cursed():
		GameState.run_stats.cursed_kills += 1
	if data.is_boss:
		GameState.run_stats.record_boss_kill(GameState.run_stats.combat_time() - _spawn_combat_time)
	Events.enemy_killed.emit(data, global_position, _last_hit)
	var bonus: int = _behavior.bonus_sparks()
	if bonus > 0:
		Events.extra_sparks_dropped.emit(bonus, global_position)
	if data.death_attack != null:
		data.death_attack.execute(self, 0)
	_behavior.on_removed()
	_clear_statuses()
	if data.death_spawn != null and data.death_spawn_count > 0:
		summon_requested.emit(data.death_spawn, data.death_spawn_count, global_position)
	died.emit(self)
	Juice.squash_pop(visual).finished.connect(_release, CONNECT_ONE_SHOT)


## Verschwinden ohne Drop: sofort (Gegnerlimit) oder mit Pop-Animation (Wellenende).
func despawn(animated: bool = false) -> void:
	if not _alive:
		return
	_alive = false
	if _hp_bar != null:
		_hp_bar.hide()
	_behavior.on_removed()
	_clear_statuses()
	died.emit(self)
	if animated:
		Juice.squash_pop(visual).finished.connect(_release, CONNECT_ONE_SHOT)
	else:
		_release()


func fire_projectile(direction: Vector2, projectile_speed: float, projectile_range: float, texture: Texture2D) -> void:
	fire_projectile_from(get_hit_position(), direction, projectile_speed, projectile_range, texture)


func fire_projectile_from(origin: Vector2, direction: Vector2, projectile_speed: float, projectile_range: float, texture: Texture2D) -> void:
	var projectile_pool: ObjectPool = Pools.get_pool(get_tree(), Pools.ENEMY_PROJECTILES)
	if projectile_pool == null:
		return
	var projectile: EnemyProjectile = projectile_pool.acquire() as EnemyProjectile
	projectile.launch(origin, direction, projectile_speed, projectile_range, projectile_damage, texture)


func heal(amount: float) -> void:
	if _alive:
		hp = minf(max_hp, hp + amount)
		_update_hp_bar()


## Verstärker-Buff: mehr HP, Schaden und Tempo, rote Kontur. Wirkt nur einmal.
func apply_buff(hp_mult: float, damage_mult: float, speed_mult: float) -> void:
	if not _alive or is_buffed:
		return
	is_buffed = true
	max_hp *= hp_mult
	hp *= hp_mult
	damage *= damage_mult
	projectile_damage *= damage_mult
	speed *= speed_mult
	speed_factor *= speed_mult
	_sprite.material = _buff_material


## Phasen-Verhalten der Elites und Bosse (null bei normalen Gegnern).
func phased_behavior() -> PhasedBehavior:
	return _behavior as PhasedBehavior


func is_invulnerable() -> bool:
	return _invulnerable_left > 0.0


## Phasenwechsel eines Elites/Bosses: kurz unverwundbar mit Schimmern und Zusammendrücken, danach Aura in Phasenfarbe.
func begin_phase(aura: Color) -> void:
	_invulnerable_left = PHASES.invulnerable_time
	set_phase_aura(aura)
	Juice.telegraph(visual, PHASES.invulnerable_time)


## Aura (Kontur) in Phasenfarbe; Alpha 0 = keine Aura. Die rote Verstärker-Kontur hat Vorrang.
func set_phase_aura(color: Color) -> void:
	if is_buffed:
		return
	if color.a <= 0.0:
		_sprite.material = _flash_material
		return
	if _aura_material == null:
		_aura_material = ShaderMaterial.new()
		_aura_material.shader = OUTLINE_SHADER
		_aura_material.set_shader_parameter(OUTLINE_WIDTH_PARAM, PHASES.aura_width)
	_aura_material.set_shader_parameter(BUFF_OUTLINE_PARAM, color)
	_sprite.material = _aura_material


## Schirmling: abgeprallter Treffer, gedrosselt wie "Immun".
func _show_blocked() -> void:
	if _immune_text_cooldown > 0.0:
		return
	_immune_text_cooldown = PHASES.immune_text_interval
	Pools.spawn_immune_text(get_tree(), get_hit_position(), BLOCKED_TEXT_KEY)


## Größe der Figur samt Hitbox (Funkenfresser wächst); 1 = normal.
func set_body_scale(factor: float) -> void:
	_sprite.scale = Vector2.ONE * factor
	_sprite.offset = Vector2(0.0, -data.texture.get_height() * 0.5)
	_sprite.position = Vector2.ZERO
	(_shape.shape as CircleShape2D).radius = data.collision_radius * factor
	_shape.position = Vector2(0.0, -hit_height * factor)
	_contact_distance = data.collision_radius * factor + player.config.collision_radius


## Rote Kontur ohne Werteänderung (Rußzwilling in Raserei); Werte ändert das Verhalten selbst.
func show_rage() -> void:
	_sprite.material = _buff_material


func _show_immune() -> void:
	if _immune_text_cooldown > 0.0:
		return
	_immune_text_cooldown = PHASES.immune_text_interval
	Pools.spawn_immune_text(get_tree(), get_hit_position())


## Schimmern während der Unverwundbarkeit; endet mit flash_amount 0.
func _update_invulnerability(delta: float) -> void:
	_immune_text_cooldown = maxf(0.0, _immune_text_cooldown - delta)
	if _invulnerable_left <= 0.0:
		return
	_invulnerable_left = maxf(0.0, _invulnerable_left - delta)
	var mat: ShaderMaterial = _sprite.material as ShaderMaterial
	if mat == null:
		return
	var wave_t: float = (PHASES.invulnerable_time - _invulnerable_left) * PHASES.shimmer_rate * TAU
	var amount: float = PHASES.shimmer_strength * (0.5 - 0.5 * cos(wave_t)) if _invulnerable_left > 0.0 else 0.0
	mat.set_shader_parameter(Juice.FLASH_PARAM, amount)


func _update_hp_bar() -> void:
	if _hp_bar != null:
		_hp_bar.set_ratio(hp / max_hp if max_hp > 0.0 else 0.0)


## Nächster lebender Verbündeter (für Heiler).
func nearest_ally() -> Enemy:
	var best: Enemy = null
	var best_dist: float = INF
	for target: Damageable in Hits.alive_targets(get_tree()):
		var other: Enemy = target as Enemy
		if other == null or other == self:
			continue
		var dist: float = other.global_position.distance_squared_to(global_position)
		if dist < best_dist:
			best = other
			best_dist = dist
	return best


## Überspannung: Brandschaden über Zeit. Ein stärkerer oder längerer Brand ersetzt den alten.
## Werte in Einheiten der Daten (Schaden je Tick, Ticks); intern in Teil-Ticks (CombatConfig.burn_tick_split).
func apply_burn(damage_per_tick: float, ticks: int, source: Player, origin: StringName = &"") -> void:
	var split: int = BurnRules.split()
	_set_burn(damage_per_tick / split, ticks * split, source, origin, true)


## Brand in Teil-Tick-Einheiten setzen (Ausbreitung und Überspringen geben ihren Rest so weiter).
## `direct`: direktes Anzünden (Treffer, Turm, Effekt). Nur dann tickt der erste Tick sofort
## (burn_first_tick_immediate); Ausbreitung und Überspringen warten, sonst läuft ein Flächenbrand in einem Frame
## durch die ganze Gruppe.
func _set_burn(sub_damage: float, sub_ticks: int, source: Player, origin: StringName, direct: bool = false) -> void:
	if not _alive or sub_ticks <= 0:
		return
	var was_burning: bool = _burn_ticks_left > 0
	_burn_damage = maxf(_burn_damage if was_burning else 0.0, sub_damage)
	_burn_ticks_left = maxi(_burn_ticks_left, sub_ticks)
	_burn_source = source
	_burn_origin = origin
	if not was_burning:
		_burn_carry = 0.0
		if direct and BurnRules.config.burn_first_tick_immediate:
			# Nächster Frame tickt (nicht direkt hier: apply_burn läuft mitten in der Trefferverarbeitung)
			_burn_timer = BurnRules.sub_interval()
		elif BurnRules.config.burn_first_tick_immediate:
			_burn_timer = 0.0
	_update_tint()



func is_burning() -> bool:
	return _burn_ticks_left > 0


func _update_burn(delta: float) -> void:
	if _burn_ticks_left <= 0:
		return
	var speed_pct: float = _burn_source.stats.get_stat(Stats.BURN_SPEED_PCT) if is_instance_valid(_burn_source) else 0.0
	_burn_timer += delta * CombatMath.burn_speed_factor(speed_pct)
	var interval: float = BurnRules.sub_interval()
	if _burn_timer < interval:
		return
	_burn_timer -= interval
	_burn_ticks_left -= 1
	if _burn_ticks_left <= 0:
		_update_tint()
	# Ausbreitung einmal je ganzem Tick der Daten, auch bei Teil-Ticks
	if _burn_ticks_left % BurnRules.split() == 0:
		_spread_burn()
	var amount: int = maxi(CombatMath.MIN_DAMAGE, roundi(_burn_damage))
	if BurnRules.split() > 1:
		# Teil-Ticks: Rundungsrest mitzählen, damit der Gesamtschaden gleich bleibt
		var exact: float = _burn_damage + _burn_carry
		amount = maxi(CombatMath.MIN_DAMAGE, roundi(exact))
		_burn_carry = exact - amount
	var info: DamageInfo = DamageInfo.create(amount, false, 0.0, null, _burn_origin)
	info.is_burn = true
	take_damage(info)


## Brandausbreitung: so viele nahe, nicht brennende Gegner wie der Stat burn_spread angibt.
func _spread_burn() -> void:
	if not is_instance_valid(_burn_source):
		return
	var spread: int = roundi(_burn_source.stats.get_stat(Stats.BURN_SPREAD))
	if spread <= 0:
		return
	for target: Damageable in Hits.alive_targets(get_tree()):
		if spread <= 0:
			break
		var other: Enemy = target as Enemy
		if other == null or other == self or other.is_burning():
			continue
		if other.global_position.distance_to(global_position) <= COMBAT.burn_spread_radius:
			other._set_burn(_burn_damage, _burn_ticks_left + BurnRules.split(), _burn_source, _burn_origin)
			spread -= 1


## Überspringen beim Tod (CombatConfig.burn_jump_on_death): der Rest geht an den nächsten nicht brennenden Gegner
## im Ausbreitungsradius.
func _jump_burn() -> void:
	if not BurnRules.config.burn_jump_on_death or _burn_ticks_left <= 0:
		return
	var best: Enemy = null
	var best_distance: float = COMBAT.burn_spread_radius
	for target: Damageable in Hits.alive_targets(get_tree()):
		var other: Enemy = target as Enemy
		if other == null or other == self or not other.is_alive() or other.is_burning():
			continue
		var distance: float = other.global_position.distance_to(global_position)
		if distance <= best_distance:
			best = other
			best_distance = distance
	if best != null:
		best._set_burn(_burn_damage, _burn_ticks_left, _burn_source, _burn_origin)


# --- Status: Fluch, Verlangsamen, Einfrieren, Festhalten ---

## Fluch (Schwarzlicht): +1 Stapel, Dauer neu, erhöhter erlittener Schaden.
func apply_curse(dps: float, bonus_pct: float, duration: float, max_stacks: int, origin: StringName = &"") -> void:
	if not _alive:
		return
	_curse_origin = origin
	curse.apply(dps, bonus_pct, duration, max_stacks, STATUS.curse_tick_interval)
	if not is_in_group(CURSED_GROUP):
		add_to_group(CURSED_GROUP)
		var run: RunStats = GameState.run_stats
		run.max_cursed = maxi(run.max_cursed, get_tree().get_node_count_in_group(CURSED_GROUP))
	_curse_marker.show_stacks(curse.stacks)
	_update_tint()


func is_cursed() -> bool:
	return curse.is_active()


## Tempo x factor für `duration` Sekunden (Elites/Bosse kürzer). Faktor 0 = eingefroren.
func apply_slow(factor: float, duration: float) -> void:
	if not _alive:
		return
	if data.is_boss or data.is_elite:
		duration *= STATUS.boss_status_factor
	var was_stopped: bool = slow.is_stopped()
	if not slow.is_active():
		_frost_particle_left = randf() * STATUS.frost_particle_interval
	slow.apply(factor, duration)
	if slow.is_stopped() and not was_stopped and not _rooted:
		Fx.particles(get_tree(), ParticleFx.Kind.ICE_POP, get_hit_position())
		_pop_overlay(_hold_fx)
	if slow.is_stopped() and not _frozen_count_queued:
		# Ein Lichtblitz friert viele Gegner im selben Bild ein: einmal am Bildende zählen.
		_frozen_count_queued = true
		_count_frozen.call_deferred()
	_update_tint()


## Achievement "Eiszeit": Höchstzahl gleichzeitig eingefrorener oder festgehaltener Gegner.
func _count_frozen() -> void:
	_frozen_count_queued = false
	if not is_inside_tree():
		return
	var count: int = 0
	for target: Damageable in Hits.alive_targets(get_tree()):
		var enemy: Enemy = target as Enemy
		if enemy != null and enemy.slow.is_stopped():
			count += 1
	GameState.run_stats.max_frozen = maxi(GameState.run_stats.max_frozen, count)


func freeze(duration: float) -> void:
	apply_slow(0.0, duration)


## Festhalten (Ranken): wie Einfrieren, danach kurz geschützt, damit niemand dauerhaft gefangen bleibt.
func root(duration: float) -> bool:
	if not _alive or _root_immune_left > 0.0:
		return false
	var was_stopped: bool = slow.is_stopped()
	_rooted = not was_stopped
	apply_slow(0.0, duration)
	_root_immune_left = duration + STATUS.root_immunity_time
	if _rooted:
		_pop_overlay(_hold_fx)
	return true


func is_rooted() -> bool:
	return _rooted and slow.is_stopped()


## Eingefroren oder festgehalten: kein Laufen, kein Angriff, kein Kontaktschaden.
func is_stopped() -> bool:
	return slow.is_stopped()


func _update_statuses(delta: float) -> void:
	if _root_immune_left > 0.0:
		_root_immune_left -= delta
	if slow.is_active():
		slow.tick(delta)
		if not slow.is_active():
			_rooted = false
			_update_tint()
		elif not _rooted:
			_frost_particle_left -= delta
			if _frost_particle_left <= 0.0:
				_frost_particle_left = STATUS.frost_particle_interval
				Fx.particles(get_tree(), ParticleFx.Kind.FROST, get_hit_position())
	if curse.is_active():
		var damage: int = curse.tick(delta)
		if not curse.is_active():
			_on_curse_ended()
		if damage > 0:
			take_damage(DamageInfo.create(damage, false, 0.0, null, _curse_origin))


func _on_curse_ended() -> void:
	if is_in_group(CURSED_GROUP):
		remove_from_group(CURSED_GROUP)
	_curse_marker.show_stacks(0)
	_update_tint()


func _clear_statuses() -> void:
	curse.clear()
	slow.clear()
	_burn_ticks_left = 0
	_rooted = false
	_root_immune_left = 0.0
	if _curse_marker != null:
		_on_curse_ended()
	else:
		_update_tint()


## Farbton nach Priorität: Frost vor Brand vor Fluch. Dazu Flammen, Eis oder Ranken als eigene Grafik.
func _update_tint() -> void:
	if _burn_fx != null:
		_burn_fx.visible = is_burning()
		_hold_fx.visible = slow.is_stopped()
		_hold_fx.texture = ROOT_TEXTURE if _rooted else ICE_TEXTURE
	var tint: Color = NO_TINT
	if slow.is_active() and not _rooted:
		tint = STATUS.frost_tint
	elif is_burning():
		tint = COMBAT.burn_tint
	elif curse.is_active():
		tint = STATUS.curse_tint
	for mat: ShaderMaterial in [_flash_material, _buff_material, _aura_material]:
		if mat != null:
			mat.set_shader_parameter(TINT_PARAM, tint)


func _physics_process(delta: float) -> void:
	if not _alive:
		return
	_update_burn(delta)
	_update_statuses(delta)
	_update_invulnerability(delta)
	if not _alive:
		return
	if _animator.is_animated() and not slow.is_stopped():
		_sprite.texture = _animator.advance(delta)
	if _burn_fx.visible:
		var wave_t: float = Time.get_ticks_msec() * 0.001 * STATUS.burn_flicker_speed + get_instance_id() % 7
		_burn_fx.scale = _burn_fx_scale * Vector2(1.0 - STATUS.burn_flicker_amount * 0.5 * sin(wave_t), 1.0 + STATUS.burn_flicker_amount * sin(wave_t))
	if slow.is_stopped():
		_move_knockback_only(delta)
		return
	var move: Vector2 = _behavior.get_velocity(delta) * slow.speed_factor()
	velocity = move + knockback_velocity
	knockback_velocity = knockback_velocity.move_toward(Vector2.ZERO, COMBAT.knockback_friction * delta)
	global_position += velocity * delta
	if arena_bounds.has_area():
		var margin: Vector2 = Vector2.ONE * data.collision_radius
		global_position = global_position.clamp(arena_bounds.position + margin, arena_bounds.end - margin)
	if absf(move.x) > 0.0:
		_sprite.flip_h = move.x < 0.0
	Juice.walk_tilt(visual, move)
	if not player.is_dead and global_position.distance_to(player.global_position) < _contact_distance:
		player.take_hit(damage)


## Eingefroren: nur Rückstoß bewegt den Gegner, Verhalten und Kontaktschaden ruhen.
func _move_knockback_only(delta: float) -> void:
	knockback_velocity = knockback_velocity.move_toward(Vector2.ZERO, COMBAT.knockback_friction * delta)
	global_position += knockback_velocity * delta
	if arena_bounds.has_area():
		var margin: Vector2 = Vector2.ONE * data.collision_radius
		global_position = global_position.clamp(arena_bounds.position + margin, arena_bounds.end - margin)


func _pop_overlay(overlay: Sprite2D) -> void:
	if overlay != null and overlay.is_inside_tree():
		Juice.spawn_pop(overlay)


func _on_spawned() -> void:
	if _alive:
		Juice.idle_bob(visual)


func _release() -> void:
	if pool != null:
		pool.release(self)
	else:
		queue_free()
