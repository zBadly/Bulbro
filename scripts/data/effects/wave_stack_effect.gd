class_name WaveStackEffect
extends ItemEffect
## Hochvoltbirne: zu Beginn jeder Welle +1 Stapel (Welle N = N Stapel, höchstens `max_stacks`, auch im Endlos-Modus).
## Jeder Stapel bringt `per_stack` (Stat-Modifikatoren, mit der Stapelzahl multipliziert). Die Stapel hängen nur an
## der Wellennummer, deshalb braucht das Fortsetzen keinen eigenen Speicherplatz.

@export var max_stacks: int = 0
@export var per_stack: Array[StatModifier] = []


func apply(player: Player) -> void:
	player.wave_stack_effects.append(self)
	super.apply(player)


func is_trigger() -> bool:
	return true


func stacks() -> int:
	return clampi(GameState.current_wave, 1, max_stacks)


func modifiers_for(count: int) -> Array[StatModifier]:
	var result: Array[StatModifier] = []
	for mod: StatModifier in per_stack:
		result.append(StatModifier.create(mod.stat, mod.value * count, mod.kind))
	return result


func on_wave_started(ctx: EffectContext, entry: TriggerEntry) -> void:
	super.on_wave_started(ctx, entry)
	ctx.player.update_weapon_modifiers()
	GameState.run_stats.max_surge = maxi(GameState.run_stats.max_surge, stacks())



func describe() -> PackedStringArray:
	var parts: PackedStringArray = []
	for mod: StatModifier in per_stack:
		parts.append(TextFormat.modifier_line(mod))
	return [TextFormat.t("EFFECT_WAVE_STACK") % [max_stacks, ", ".join(parts)]]
