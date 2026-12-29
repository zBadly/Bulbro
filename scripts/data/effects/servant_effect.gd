class_name ServantEffect
extends ItemEffect
## Grablicht: Getötete Gegner stehen als Diener auf (Skelett, Ghul oder Geist, EnemyData.servant_texture) und kämpfen
## mit `contact_share` ihres Kontaktschadens der aktuellen Welle plus Skalierung. Diener sind unverwundbar und
## dauerhaft: Die Liste (GameState.servants) bleibt über Wellen und beim Fortsetzen erhalten; zu jeder Welle stehen
## sie am Spieler wieder auf. Höchstens `max_servants`; ein stärkerer neuer ersetzt den schwächsten.
## Elites, Bosse und Gegner ohne Dienergrafik (Trugbilder) werden keine Diener.

const STATUS: StatusConfig = preload("res://data/config/status_config.tres")
const ALLIES_KEY: String = "servants"

@export var max_servants: int = 0
## Anteil am Kontaktschaden des Gegnertyps in der aktuellen Welle (0..1).
@export var contact_share: float = 0.0
@export var scalings: Dictionary[StringName, float] = {}
## Abstand, in dem die Diener zu Wellenbeginn um den Spieler aufstehen.
@export var rise_radius: float = 0.0
@export var look: AllyLook


func is_trigger() -> bool:
	return true


## Kontaktschaden eines Dieners dieses Gegnertyps in der aktuellen Welle (für Vergleich und Anzeige).
func servant_damage(ctx: EffectContext, data: EnemyData) -> int:
	var wave: int = maxi(1, GameState.current_wave)
	return ctx.effect_damage(data.damage_for_wave(wave) * contact_share, scalings)


static func can_serve(data: EnemyData) -> bool:
	return data != null and data.servant_texture != null and not data.is_elite and not data.is_boss


func on_enemy_killed(ctx: EffectContext, entry: TriggerEntry, position: Vector2, data: EnemyData, _info: DamageInfo) -> void:
	if not can_serve(data):
		return
	var servants: Array[StringName] = GameState.servants
	if servants.size() < max_servants:
		servants.append(data.id)
		_rise(ctx, entry, data, position)
		return
	var weakest: int = _weakest_index(servants)
	if weakest < 0 or data.damage_for_wave(GameState.current_wave) <= _strength(servants[weakest]):
		return
	var old_id: StringName = servants[weakest]
	servants[weakest] = data.id
	for ally: Ally in active_allies(entry):
		if ally.data.id == old_id:
			ally.dismiss()
			break
	_rise(ctx, entry, data, position)


func on_wave_started(ctx: EffectContext, entry: TriggerEntry) -> void:
	super.on_wave_started(ctx, entry)
	entry.state.erase(ALLIES_KEY)
	var servants: Array[StringName] = GameState.servants
	for i: int in servants.size():
		var data: EnemyData = _data_for(servants[i])
		if data == null:
			continue
		var angle: float = TAU * i / maxf(1.0, servants.size())
		_rise(ctx, entry, data, ctx.player.global_position + Vector2.from_angle(angle) * rise_radius)


func on_wave_ended(_ctx: EffectContext, entry: TriggerEntry) -> void:
	for ally: Ally in active_allies(entry):
		ally.dismiss()
	entry.state.erase(ALLIES_KEY)


func _rise(ctx: EffectContext, entry: TriggerEntry, data: EnemyData, position: Vector2) -> void:
	if Ally.active_count(ctx.tree) >= STATUS.ally_global_max:
		return
	var pool: ObjectPool = Pools.get_pool(ctx.tree, Pools.ALLIES)
	if pool == null:
		return
	var ally: Ally = pool.acquire() as Ally
	ally.summon(data, position, servant_damage(ctx, data), INF, ctx.player.arena_bounds, data.servant_texture, look)
	var allies: Array = entry.state.get_or_add(ALLIES_KEY, [])
	allies.append(ally)


## Index des schwächsten Dieners (Kontaktschaden in der aktuellen Welle), -1 bei leerer Liste.
func _weakest_index(servants: Array[StringName]) -> int:
	var best: int = -1
	var best_damage: float = INF
	for i: int in servants.size():
		var value: float = _strength(servants[i])
		if value < best_damage:
			best = i
			best_damage = value
	return best


static func _strength(id: StringName) -> float:
	var data: EnemyData = _data_for(id)
	return data.damage_for_wave(GameState.current_wave) if data != null else -INF


static func _data_for(id: StringName) -> EnemyData:
	for res: Resource in DataRegistry.get_all("enemies"):
		if (res as EnemyData).id == id:
			return res as EnemyData
	return null


## Noch stehende Diener dieses Effekts.
func active_allies(entry: TriggerEntry) -> Array[Ally]:
	var result: Array[Ally] = []
	for ally: Variant in entry.state.get(ALLIES_KEY, []):
		if is_instance_valid(ally) and (ally as Ally).is_active():
			result.append(ally)
	return result


func describe() -> PackedStringArray:
	return [TextFormat.t("EFFECT_SERVANTS") % [roundi(contact_share * 100.0), EffectAction.damage_text(0.0, scalings).trim_prefix("0 "), max_servants]]
