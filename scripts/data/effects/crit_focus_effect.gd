class_name CritFocusEffect
extends ItemEffect
## Brennglas: Krit über 100 % wird 1:1 zu Krit-Schaden, ein Krit markiert das Ziel als Brennpunkt (der nächste Krit
## darauf macht `mark_bonus`-fachen Schaden), Treffer ohne Krit machen nur `non_crit_factor`-fachen Schaden.
## Die Krit-Modifikationen +50 % sind ein normaler StatEffect (GAIN_PERCENT) am Charakter.

## Krit-Schaden je Prozentpunkt Krit über 100 % (1 = 1:1).
@export var overflow_ratio: float = 1.0
@export var mark_duration: float = 0.0
@export var mark_bonus: float = 1.0
@export var non_crit_factor: float = 1.0


func apply(player: Player) -> void:
	player.crit_focus = self


## Schadensfaktor eines Waffentreffers; `chance` ist die ungedeckelte Krit-Chance (0..x).
func damage_factor(player: Player, target: Object, crit: bool, chance: float) -> float:
	if not crit:
		return non_crit_factor
	var factor: float = 1.0 + maxf(0.0, chance - 1.0) * overflow_ratio
	if target != null and is_instance_valid(target):
		if player.consume_focus_mark(target):
			factor *= mark_bonus
		player.set_focus_mark(target, mark_duration)
	return factor


func describe() -> PackedStringArray:
	return [TextFormat.t("EFFECT_CRIT_FOCUS") % [TextFormat.number(mark_duration), roundi((mark_bonus - 1.0) * 100.0),
		roundi((1.0 - non_crit_factor) * 100.0)]]
