class_name WeaponDamageEffect
extends ItemEffect
## Faktor auf allen Waffenschaden, unabhängig von Schaden-% (Grablicht: Diener und Effekte bleiben unberührt).

@export var factor: float = 1.0


func apply(player: Player) -> void:
	player.weapon_damage_factor *= factor


func describe() -> PackedStringArray:
	return [TextFormat.t("EFFECT_WEAPON_DAMAGE") % roundi((factor - 1.0) * 100.0)]
