class_name TwinBehavior
extends EnemyBehavior
## Sucht beim Erscheinen einen freien Zwilling in der Nähe und bildet mit ihm ein Paar. Der Zwilling mit
## `side` 1 zeichnet das Band und prüft den Treffer, damit der Spieler nicht doppelt getroffen wird.

## Erschienene Zwillinge ohne Partner (gleiche Gruppe erscheint im selben Bild).
static var _waiting: Array[TwinBehavior] = []

var config: TwinData
var partner: TwinBehavior
var side: float = 1.0
var enraged: bool = false

var _paired: bool = false
var _band: Line2D


func reset() -> void:
	partner = null
	_paired = false
	enraged = false
	side = 1.0
	if _band == null:
		_band = Line2D.new()
		_band.top_level = true
		_band.width = config.tether_width
		_band.default_color = config.tether_color
		_band.begin_cap_mode = Line2D.LINE_CAP_ROUND
		_band.end_cap_mode = Line2D.LINE_CAP_ROUND
		enemy.add_child(_band)
	_band.hide()
	_waiting.append(self)


func get_velocity(_delta: float) -> Vector2:
	if not _paired:
		_find_partner()
	elif partner != null and not enraged and not _partner_alive():
		_enrage()
	_update_band()
	var to_player: Vector2 = enemy.direction_to_player()
	if not _paired or enraged:
		return to_player * enemy.speed
	var aim: Vector2 = enemy.player.global_position + to_player.orthogonal() * config.side_offset * side
	return enemy.global_position.direction_to(aim) * enemy.speed


func on_removed() -> void:
	_waiting.erase(self)
	if _band != null:
		_band.hide()


func is_alive() -> bool:
	return enemy != null and is_instance_valid(enemy) and enemy.is_alive()


func _partner_alive() -> bool:
	return partner != null and is_instance_valid(partner) and partner.partner == self and partner.is_alive()


func _find_partner() -> void:
	_waiting.erase(self)
	var best: TwinBehavior = null
	var best_dist: float = config.pair_radius * config.pair_radius
	for other: TwinBehavior in _waiting.duplicate():
		if not is_instance_valid(other) or not other.is_alive():
			_waiting.erase(other)
			continue
		var dist: float = other.enemy.global_position.distance_squared_to(enemy.global_position)
		if dist < best_dist:
			best = other
			best_dist = dist
	_paired = true
	if best == null:
		return  # allein erschienen: verhält sich wie ein Verfolger ohne Band
	_waiting.erase(best)
	partner = best
	best.partner = self
	best._paired = true
	side = 1.0
	best.side = -1.0


func _enrage() -> void:
	enraged = true
	enemy.speed *= config.enrage_speed_factor
	enemy.damage *= config.enrage_damage_factor
	enemy.show_rage()
	Juice.telegraph(enemy.visual, Juice.EFFECT_FLASH_TIME)


func _update_band() -> void:
	if side < 0.0 or not _partner_alive() or enemy.is_stopped() or partner.enemy.is_stopped():
		_band.hide()
		return
	var a: Vector2 = enemy.get_hit_position()
	var b: Vector2 = partner.enemy.get_hit_position()
	if a.distance_to(b) > config.tether_max_length:
		_band.hide()
		return
	_band.show()
	_band.points = PackedVector2Array([a, b])
	var player: Player = enemy.player
	if player.is_dead:
		return
	var closest: Vector2 = Geometry2D.get_closest_point_to_segment(player.get_center(), a, b)
	if closest.distance_to(player.get_center()) <= config.tether_width * 0.5 + player.config.collision_radius:
		player.take_hit(enemy.damage)
