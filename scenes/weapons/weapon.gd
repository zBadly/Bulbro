class_name Weapon
extends Node2D
## Eine schwebende Waffe: sucht das nächste Ziel in Reichweite, dreht sich hin und greift mit eigener Abklingzeit an.
## Nahkampf: Stoß oder Schwung mit Hitbox, trifft mehrere Gegner. Fernkampf: gepoolte Projektile.

const COMBAT: CombatConfig = preload("res://data/config/combat_config.tres")
const HUD: HudConfig = preload("res://data/config/hud_config.tres")
const FLAME: FlameTongueConfig = preload("res://data/config/flame_tongue_config.tres")
const OUTLINE_SHADER: Shader = preload("res://art/shaders/outline.gdshader")
const OUTLINE_COLOR_PARAM: StringName = &"outline_color"
const OUTLINE_WIDTH_PARAM: StringName = &"outline_width"

var data: WeaponData
var tier: int = WeaponData.MIN_TIER
var player: Player
## Ruheposition relativ zu den WeaponSlots (vom Slot-Layout gesetzt).
var rest_position: Vector2 = Vector2.ZERO
## Spiegelbild-Kopie: weniger Schaden, kein Lebensraub, löst keine Angriffs-Effekte aus.
var is_clone: bool = false
var damage_factor: float = 1.0
## Herkunft für die Run-Statistik statt der Waffe (Kopie in der Hand eines Begleiters); leer = die Waffe selbst.
var origin_override: StringName = &""
## Verstärkung nur für den nächsten Angriff (Kondensator); der Zusatzschaden zählt für `_bonus_origin`.
var _bonus_factor: float = 1.0
var _bonus_origin: StringName = &""

var _cooldown_left: float = 0.0
var _retarget_left: float = 0.0
var _target: Damageable
var _aim_angle: float = 0.0
var _attacking: bool = false
var _attack_info: DamageInfo
var _hit_ids: Dictionary[int, bool] = {}
## Optische Flammenzunge (nur bei WeaponData.flame_tongue)
var _flame: FlameTongue
## Dauerstrahl: sichtbare Linie zum Ziel, aktuelles Ziel und Treffer in Folge darauf.
var _beam_line: Line2D
var _beam_target_id: int = 0
var _beam_streak: int = 0
var _beam_flash_left: float = 0.0

@onready var _sprite: Sprite2D = $Sprite
@onready var _hitbox: Area2D = $Hitbox
@onready var _hitbox_shape: CollisionShape2D = $Hitbox/Shape


func setup(p_data: WeaponData, p_tier: int, p_player: Player) -> void:
	data = p_data
	tier = p_tier
	player = p_player
	if is_node_ready():
		_apply_data()


func _ready() -> void:
	_hitbox.monitoring = false
	(_hitbox_shape.shape as CircleShape2D).radius = COMBAT.melee_hitbox_radius
	if data != null:
		_apply_data()


func _apply_data() -> void:
	_sprite.texture = data.texture
	_sprite.rotation = deg_to_rad(data.sprite_rotation_deg)
	_sprite.material = tier_outline_material(tier)
	if data.flame_tongue and _flame == null:
		_flame = FlameTongue.new()
		_flame.z_index = -1
		add_child(_flame)
	elif not data.flame_tongue and _flame != null:
		_flame.queue_free()
		_flame = null
	if data.beam and _beam_line == null:
		_beam_line = Line2D.new()
		_beam_line.top_level = true
		_beam_line.width = data.beam_width
		_beam_line.default_color = data.beam_color
		_beam_line.begin_cap_mode = Line2D.LINE_CAP_ROUND
		_beam_line.end_cap_mode = Line2D.LINE_CAP_ROUND
		_beam_line.z_index = 1
		_beam_line.hide()
		add_child(_beam_line)
	elif not data.beam and _beam_line != null:
		_beam_line.queue_free()
		_beam_line = null


## Kontur in der Tier-Farbe, damit das Tier auch im Getümmel erkennbar ist.
static func tier_outline_material(p_tier: int) -> ShaderMaterial:
	var material: ShaderMaterial = ShaderMaterial.new()
	material.shader = OUTLINE_SHADER
	var color: Color = UiStyle.tier_color(p_tier)
	color.a = HUD.weapon_outline_alpha
	material.set_shader_parameter(OUTLINE_COLOR_PARAM, color)
	material.set_shader_parameter(OUTLINE_WIDTH_PARAM, HUD.weapon_outline_width)
	return material


func get_tier_stats() -> WeaponTierStats:
	return data.get_tier(tier)


## Grundschaden des Tiers plus Bonus für gleiche Waffen (vor Skalierung und Schaden-%).
func get_base_damage() -> float:
	var base: float = get_tier_stats().base_damage
	if data.damage_per_same_weapon != 0.0:
		base += data.damage_per_same_weapon * (player.weapon_slots.count_of(data.id) - 1)
	return base


func get_range() -> float:
	var range_stat: float = player.stats.get_stat(Stats.RANGE) + player.class_bonus(Stats.RANGE, data.classes)
	return CombatMath.effective_range(get_tier_stats().range, range_stat, data.is_melee()) * player.debuffs.factor(PlayerDebuffs.RANGE)


func get_cooldown() -> float:
	var attack_speed: float = player.stats.get_stat(Stats.ATTACK_SPEED) + player.class_bonus(Stats.ATTACK_SPEED, data.classes)
	return CombatMath.attack_cooldown(get_tier_stats().cooldown, attack_speed)


func is_attacking() -> bool:
	return _attacking


func _physics_process(delta: float) -> void:
	if player == null or data == null or player.is_dead:
		if _flame != null:
			_flame.set_active(false)
		_update_beam(delta)
		return
	_cooldown_left -= delta
	if _attacking:
		_process_melee_hits()
		return
	_retarget_left -= delta
	# Erst die Instanz prüfen: ein freigegebener Gegner (z. B. Klecks-Teil, Trugbild) scheitert schon am typisierten Parameter
	if _retarget_left <= 0.0 or not is_instance_valid(_target) or not _is_valid_target(_target):
		_target = _find_target()
		_retarget_left = COMBAT.target_refresh_interval
	if player.manual_aim:
		_aim(player.get_aim_direction().angle())
		if _target == null:
			return
	elif _target == null:
		_aim(rest_position.angle())
		_update_flame(false)
		return
	else:
		_aim((_target.get_hit_position() - global_position).angle())
	_update_flame(_target != null)
	_update_beam(delta)
	if _cooldown_left <= 0.0:
		_cooldown_left = get_cooldown()
		if not is_clone:
			player.weapon_attacked.emit(self, _target)
		if data.pulse_ring:
			_pulse()
		elif data.beam:
			_beam_hit()
		elif data.kind == WeaponData.Kind.RANGED:
			_fire()
		else:
			_melee()
		_bonus_factor = 1.0
		_bonus_origin = &""


func get_origin() -> StringName:
	return origin_override if origin_override != &"" else DamageSource.weapon(data.id)


## Der nächste Angriff macht `factor`-fachen Schaden (wird im selben Frame vor dem Angriff gesetzt).
func charge_next_attack(factor: float, origin: StringName) -> void:
	_bonus_factor = factor
	_bonus_origin = origin
	Juice.effect_flash(_sprite)


func is_charged() -> bool:
	return _bonus_factor != 1.0


func _is_valid_target(enemy: Damageable) -> bool:
	if enemy == null or not is_instance_valid(enemy) or not enemy.is_alive():
		return false
	var reach: float = get_range()
	return global_position.distance_squared_to(enemy.get_hit_position()) <= reach * reach


func _find_target() -> Damageable:
	var reach_sq: float = get_range() * get_range()
	var best: Damageable = null
	var best_dist: float = INF
	for node: Node in get_tree().get_nodes_in_group(Damageable.GROUP):
		var enemy: Damageable = node as Damageable
		if enemy == null or not enemy.is_alive():
			continue
		var dist: float = global_position.distance_squared_to(enemy.get_hit_position())
		if dist <= reach_sq and dist < best_dist:
			best = enemy
			best_dist = dist
	return best


## Flammenzunge: sichtbar, solange ein Ziel in Reichweite ist; Form folgt Reichweite und Streuung.
func _update_flame(active: bool) -> void:
	if _flame == null:
		return
	_flame.set_shape(COMBAT.muzzle_offset, get_range(), deg_to_rad(get_tier_stats().spread_deg))
	_flame.set_active(active)


func _aim(angle: float) -> void:
	_aim_angle = angle
	rotation = angle
	scale.y = -1.0 if absf(angle) > PI * 0.5 else 1.0


## Würfelt Krit und berechnet den Schaden für einen Angriff.
func _roll_damage() -> DamageInfo:
	var t: WeaponTierStats = get_tier_stats()
	var s: StatSystem = player.stats
	var base: float = get_base_damage()
	var chance: float = CombatMath.raw_crit_chance(t.crit_chance, s.get_stat(Stats.CRIT_CHANCE)) + _beam_crit_bonus()
	var crit: bool = not player.has_rule(Player.Rule.NO_CRIT) and player.rng.randf() < chance
	var amount: int = CombatMath.weapon_damage(
		base, CombatMath.scaling_bonus(t.scalings, s), s.get_stat(Stats.DAMAGE_PCT), t.crit_multiplier if crit else 1.0)
	var factor: float = damage_factor * player.weapon_damage_factor
	if player.crit_focus != null:
		var focus_target: Object = _target if is_instance_valid(_target) else null
		factor *= player.crit_focus.damage_factor(player, focus_target, crit, chance)
	if factor != 1.0:
		amount = maxi(CombatMath.MIN_DAMAGE, roundi(amount * factor))
	if _bonus_factor != 1.0:
		amount = maxi(CombatMath.MIN_DAMAGE, roundi(amount * _bonus_factor))
	var info: DamageInfo = DamageInfo.create(amount, crit, t.knockback + s.get_stat(Stats.KNOCKBACK), self, get_origin())
	if _bonus_factor > 1.0:
		info.bonus_origin = _bonus_origin
		info.bonus_share = 1.0 - 1.0 / _bonus_factor
	info.burn_damage = t.burn_tick(s)
	info.burn_ticks = t.burn_ticks
	info.burn_chance = t.burn_chance
	info.root_chance = t.root_chance
	info.root_duration = t.root_duration
	info.extra_souls = t.extra_souls
	info.heal_on_hit_chance = t.heal_on_hit_chance
	info.spark_on_kill_chance = t.spark_on_kill_chance
	return info


# --- Fernkampf ---

func _fire() -> void:
	var pool: ObjectPool = Pools.get_pool(get_tree(), Pools.PLAYER_PROJECTILES)
	if pool == null:
		return
	var t: WeaponTierStats = get_tier_stats()
	var count: int = maxi(1, t.projectile_count)
	var spread: float = deg_to_rad(t.spread_deg)
	var piercing: int = t.piercing + roundi(player.stats.get_stat(Stats.PIERCING))
	var bounces: int = t.bounces + roundi(player.stats.get_stat(Stats.BOUNCES))
	for i in count:
		var angle: float = _aim_angle
		if count > 1:
			angle += lerpf(-spread * 0.5, spread * 0.5, float(i) / float(count - 1))
		elif spread > 0.0:
			angle += player.rng.randf_range(-spread * 0.5, spread * 0.5)
		var spec: ProjectileSpec = ProjectileSpec.new()
		spec.texture = data.projectile_texture
		if data.flame_tongue:
			spec.sprite_scale_start = FLAME.projectile_scale_start
			spec.sprite_scale_end = FLAME.projectile_scale_end
		spec.speed = data.projectile_speed
		spec.max_range = get_range()
		spec.info = _roll_damage()
		spec.piercing = piercing
		spec.bounces = bounces
		spec.chain_count = t.chain_count
		spec.chain_range = t.chain_range
		spec.explosion_radius = t.explosion_radius
		spec.homing_turn_deg = t.homing_turn_deg
		spec.split_count = t.split_count
		spec.split_damage_pct = t.split_damage_pct
		spec.split_texture = data.split_projectile_texture
		spec.player = player
		spec.lifesteal = not is_clone
		(pool.acquire() as Projectile).launch(global_position + Vector2.from_angle(angle) * COMBAT.muzzle_offset, angle, spec)
	AudioManager.play(&"shoot")
	var muzzle: Vector2 = global_position + Vector2.from_angle(_aim_angle) * COMBAT.muzzle_offset
	Fx.particles(get_tree(), ParticleFx.Kind.MUZZLE, muzzle, Vector2.from_angle(_aim_angle))
	_recoil()


func _recoil() -> void:
	var tween: Tween = create_tween()
	tween.tween_property(_sprite, "position:x", -COMBAT.recoil_distance, COMBAT.recoil_time * 0.3)
	tween.tween_property(_sprite, "position:x", 0.0, COMBAT.recoil_time * 0.7)


# --- Glockenschlag und Dauerstrahl ---

## Glockenschlag: ein Ring um den Spieler trifft alle Gegner in Reichweite und verlangsamt sie.
func _pulse() -> void:
	var center: Vector2 = player.get_center()
	var radius: float = get_range()
	var info: DamageInfo = _roll_damage()
	info.is_area = true
	Fx.pulse(get_tree(), center, radius, data.pulse_color)
	AudioManager.play(&"swing")
	for target: Damageable in Hits.alive_targets(get_tree()):
		if center.distance_to(target.get_hit_position()) > radius:
			continue
		info.knockback_dir = (target.global_position - center).normalized()
		Hits.apply_weapon_hit(target, info, player, not is_clone)
		var enemy: Enemy = target as Enemy
		if enemy != null and enemy.is_alive():
			enemy.apply_slow(1.0 - data.pulse_slow_pct / CombatMath.PERCENT, data.pulse_slow_duration)
	_recoil()


## Krit-Bonus des Dauerstrahls für das aktuelle Ziel (0 für andere Waffen).
func _beam_crit_bonus() -> float:
	if not data.beam:
		return 0.0
	return minf(data.beam_crit_max, data.beam_crit_per_hit * _beam_streak)


## Dauerstrahl: trifft das Ziel direkt; Treffer in Folge auf dasselbe Ziel erhöhen die Krit-Chance.
func _beam_hit() -> void:
	if _target == null or not is_instance_valid(_target):
		return
	var id: int = _target.get_instance_id()
	if id != _beam_target_id:
		_beam_target_id = id
		_beam_streak = 0
	var info: DamageInfo = _roll_damage()
	info.knockback_dir = (_target.global_position - player.global_position).normalized()
	_beam_streak += 1
	_beam_flash_left = COMBAT.recoil_time
	Hits.apply_weapon_hit(_target, info, player, not is_clone)


## Linie zum Ziel, solange eins in Reichweite ist; kurz breiter nach jedem Treffer.
func _update_beam(delta: float) -> void:
	if _beam_line == null:
		return
	var active: bool = player != null and not player.is_dead and _target != null and is_instance_valid(_target) \
		and _target.is_alive()
	_beam_line.visible = active
	if not active:
		_beam_streak = 0
		_beam_target_id = 0
		return
	_beam_flash_left = maxf(0.0, _beam_flash_left - delta)
	var muzzle: Vector2 = global_position + Vector2.from_angle(_aim_angle) * COMBAT.muzzle_offset
	_beam_line.points = PackedVector2Array([muzzle, _target.get_hit_position()])
	var heat: float = 1.0 + _beam_crit_bonus() / maxf(data.beam_crit_max, 0.01)
	_beam_line.width = data.beam_width * heat * (1.5 if _beam_flash_left > 0.0 else 1.0)


# --- Nahkampf ---

func _melee() -> void:
	AudioManager.play(&"swing")
	_attacking = true
	_hit_ids.clear()
	_attack_info = _roll_damage()
	_hitbox.monitoring = true
	var duration: float = minf(
		COMBAT.melee_attack_time_base + get_range() * COMBAT.melee_attack_time_per_range,
		get_cooldown() * COMBAT.melee_max_cooldown_share)
	var target_local: Vector2 = _attack_point() - get_parent().global_position
	var tween: Tween = create_tween()
	if data.kind == WeaponData.Kind.SWING:
		var radius: float = clampf(target_local.length(), rest_position.length(), get_range())
		var arc: float = deg_to_rad(COMBAT.swing_arc_deg)
		var center: float = target_local.angle()
		tween.tween_method(_swing_step.bind(radius), center - arc * 0.5, center + arc * 0.5, duration * 0.7)
	else:
		tween.tween_property(self, "position", target_local, duration * 0.4).set_ease(Tween.EASE_OUT)
	tween.tween_property(self, "position", rest_position, duration * 0.6).set_ease(Tween.EASE_IN_OUT)
	tween.finished.connect(_end_melee)


## Zielpunkt des Nahkampfangriffs: der Gegner, beim manuellen Zielen ein Punkt in Zielrichtung.
func _attack_point() -> Vector2:
	if not player.manual_aim:
		return _target.get_hit_position()
	var reach: float = minf(get_range(), global_position.distance_to(_target.get_hit_position()))
	return global_position + Vector2.from_angle(_aim_angle) * reach


func _swing_step(angle: float, radius: float) -> void:
	position = Vector2.from_angle(angle) * radius
	_aim(angle)


func _process_melee_hits() -> void:
	for body: Node2D in _hitbox.get_overlapping_bodies():
		var enemy: Damageable = body as Damageable
		if enemy == null or not enemy.is_alive() or _hit_ids.has(enemy.get_instance_id()):
			continue
		_hit_ids[enemy.get_instance_id()] = true
		_attack_info.knockback_dir = (enemy.global_position - player.global_position).normalized()
		Hits.apply_weapon_hit(enemy, _attack_info, player, not is_clone)


func _end_melee() -> void:
	_attacking = false
	_hitbox.set_deferred("monitoring", false)
	position = rest_position
