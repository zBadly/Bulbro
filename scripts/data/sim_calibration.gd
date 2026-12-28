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
## Brand (tools/sim_check.tscn -- burn --apply): echter Brandschaden / Modell-Brandschaden je Welle in `waves`.
@export var burn: PackedFloat32Array = []
## Effekte bei Tod eines brennenden Gegners (Zündkerze-Explosion): echt / Modell je Welle in `waves`.
@export var burning_kill: PackedFloat32Array = []
## Dieselben Messungen mit erstem Tick sofort (burn_first_tick_immediate): echter Anteil der Ticks, die ankommen, und
## Faktor der Explosion bei Kill. Mit `burn` zusammen trennt das den Anteil der Gegner, die am anzündenden Treffer
## sterben, von der Restlebensdauer der übrigen (CharacterSim.burn_survival).
@export var burn_immediate: PackedFloat32Array = []
@export var burning_kill_immediate: PackedFloat32Array = []


func has_values(values: PackedFloat32Array) -> bool:
	return not waves.is_empty() and values.size() == waves.size()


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


## Faktor je Welle aus einer Liste parallel zu `waves`, linear dazwischen; ohne Messung 1.
func factor_for(values: PackedFloat32Array, wave: int) -> float:
	if values.size() != waves.size() or waves.is_empty() or wave <= 0:
		return 1.0
	if wave <= waves[0]:
		return values[0]
	for i: int in range(1, waves.size()):
		if wave <= waves[i]:
			var share: float = float(wave - waves[i - 1]) / float(waves[i] - waves[i - 1])
			return lerpf(values[i - 1], values[i], share)
	return values[values.size() - 1]
