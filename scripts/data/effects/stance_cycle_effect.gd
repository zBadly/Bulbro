class_name StanceCycleEffect
extends ItemEffect
## Ampel: wechselt während der Welle reihum durch `phases` (je `phase_duration` Sekunden), jede Phase bringt eigene
## Stat-Modifikatoren und ein eigenes Aussehen. Jede Welle beginnt mit der ersten Phase.

const PHASE_KEY: String = "phase"

@export var phase_duration: float = 0.0
@export var phases: Array[StancePhase] = []


func is_trigger() -> bool:
	return true


func on_wave_started(ctx: EffectContext, entry: TriggerEntry) -> void:
	super.on_wave_started(ctx, entry)
	_enter(ctx.player, entry, 0)


func on_wave_tick(ctx: EffectContext, entry: TriggerEntry, delta: float) -> void:
	entry.timer += delta
	if entry.timer < phase_duration:
		return
	entry.timer -= phase_duration
	_enter(ctx.player, entry, (int(entry.state.get(PHASE_KEY, 0)) + 1) % phases.size())


func on_wave_ended(ctx: EffectContext, entry: TriggerEntry) -> void:
	_enter(ctx.player, entry, 0)


func phase_index(entry: TriggerEntry) -> int:
	return int(entry.state.get(PHASE_KEY, 0))


func _enter(player: Player, entry: TriggerEntry, index: int) -> void:
	if phases.is_empty():
		return
	entry.state[PHASE_KEY] = index
	var phase: StancePhase = phases[index]
	player.set_stance_modifiers(phase.modifiers.duplicate())
	if phase.texture != null:
		player.set_figure(phase.texture, phase.anim_frames, phase.blink_texture)
	Juice.effect_flash(player.get_figure_sprite())



func describe() -> PackedStringArray:
	var lines: PackedStringArray = [TextFormat.t("EFFECT_STANCE_CYCLE") % TextFormat.number(phase_duration)]
	for phase: StancePhase in phases:
		var parts: PackedStringArray = []
		for mod: StatModifier in phase.modifiers:
			parts.append(TextFormat.modifier_line(mod))
		lines.append("%s: %s" % [TextFormat.t(phase.name_key), ", ".join(parts)])
	return lines
