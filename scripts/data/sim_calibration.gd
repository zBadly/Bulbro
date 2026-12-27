class_name SimCalibration
extends Resource
## Kalibrierung des Simulators aus Messungen im echten Spiel (Phase 16, #14): effektive Treffer je Angriff je Waffe
## in mehreren Wellen, gemessen mit tools/sim_check.tscn -- field (schreibt diese Datei mit --apply).
## Enthält die echte Gegnerdichte und verlorenen Überschuss-Schaden; Brand ist herausgerechnet (der Simulator rechnet
## ihn getrennt). Waffen ohne Eintrag nutzen die festen Faktoren aus BalanceModel.targets_per_attack.

## Wellen, in denen gemessen wurde (aufsteigend).
@export var waves: Array[int] = []
## Waffen-ID -> effektive Treffer je Angriff, ein Wert je Eintrag in `waves`.
@export var targets: Dictionary[StringName, PackedFloat32Array] = {}
## Verteidigung je Mess-Bot (tools/sim_check.tscn -- defense --apply): [Trefferrate, Druck-Exponent, Nahkampf-Faktor].
## "square" läuft stur im Quadrat (pessimistisch), "evasive" weicht Gruppen und Projektilen aus (optimistisch).
## "human" ist aus den Runs des Spielers zwischen beiden eingeordnet (Phase 16, 28.12.2026) und der Standard des Simulators.
@export var defense: Dictionary[StringName, PackedFloat32Array] = {}


func has_defense(bot: StringName) -> bool:
	return defense.has(bot) and defense[bot].size() == 3


func has_weapon(weapon_id: StringName) -> bool:
	return targets.has(weapon_id) and targets[weapon_id].size() == waves.size() and not waves.is_empty()


## Linear zwischen den gemessenen Wellen, außerhalb der erste bzw. letzte Wert.
func targets_for(weapon_id: StringName, wave: int) -> float:
	var values: PackedFloat32Array = targets[weapon_id]
	if wave <= waves[0]:
		return values[0]
	for i: int in range(1, waves.size()):
		if wave <= waves[i]:
			var share: float = float(wave - waves[i - 1]) / float(waves[i] - waves[i - 1])
			return lerpf(values[i - 1], values[i], share)
	return values[values.size() - 1]
