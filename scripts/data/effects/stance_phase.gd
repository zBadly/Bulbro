class_name StancePhase
extends Resource
## Eine Phase der Ampel (StanceCycleEffect): Name, Stat-Modifikatoren und Aussehen.

@export var name_key: String = ""
@export var modifiers: Array[StatModifier] = []
@export var texture: Texture2D
@export var anim_frames: Array[Texture2D] = []
@export var blink_texture: Texture2D
