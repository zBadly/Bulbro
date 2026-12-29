class_name PhasePassiveData
extends Resource
## Dauerwirkung einer Elite-/Boss-Phase (Phase 16, Stufe 2): läuft jedes Bild, solange die Phase aktiv ist.
## Zustand je Gegner liegt in `state` (vom PhasedBehavior verwaltet), nie in der Resource.


## Phase beginnt.
func on_enter(_enemy: Enemy, _state: Dictionary) -> void:
	pass


func tick(_enemy: Enemy, _state: Dictionary, _delta: float) -> void:
	pass


## Phase endet (Wechsel, Tod, Verschwinden): erzeugte Knoten aufräumen.
func on_exit(_enemy: Enemy, _state: Dictionary) -> void:
	pass
