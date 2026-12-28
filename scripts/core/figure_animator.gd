class_name FigureAnimator
extends RefCounted
## Spielt die leichte Animation einer Figur ab: Grundbild und Zusatzbilder im Wechsel, dazwischen kurzes Blinzeln.
## Die Bilder kommen aus der Resource (EnemyData/CharacterData) und sind deckungsgleich mit dem Grundbild,
## erzeugt von tools/make_figures.py. Ohne Zusatzbilder und Blinzel-Bild bleibt das Grundbild stehen.

const CONFIG: FigureAnimConfig = preload("res://data/config/figure_anim_config.tres")

var _frames: Array[Texture2D] = []
var _blink: Texture2D
## Eigener Zufall: die Animation darf den Spiel-Zufall (feste Seeds) nicht beeinflussen.
var _rng: RandomNumberGenerator = RandomNumberGenerator.new()
var _frame: int = 0
var _frame_time: float = 0.0
var _frame_left: float = 0.0
var _blink_left: float = 0.0
var _blink_wait: float = 0.0


func setup(base: Texture2D, extra_frames: Array[Texture2D], blink: Texture2D) -> void:
	_rng.randomize()
	_frames = [base]
	_frames.append_array(extra_frames)
	_blink = blink
	reset()


func reset() -> void:
	_frame = 0
	_frame_time = CONFIG.frame_time * (1.0 + _rng.randf_range(-CONFIG.frame_time_jitter, CONFIG.frame_time_jitter))
	_frame_left = _rng.randf_range(0.0, _frame_time)
	_blink_left = 0.0
	_blink_wait = _rng.randf_range(0.0, CONFIG.blink_interval_max)


func is_animated() -> bool:
	return _frames.size() > 1 or _blink != null


## Schreitet die Animation fort und liefert das aktuell zu zeigende Bild.
func advance(delta: float) -> Texture2D:
	if _frames.size() > 1:
		_frame_left -= delta
		if _frame_left <= 0.0:
			_frame_left += _frame_time
			_frame = (_frame + 1) % _frames.size()
	if _blink != null:
		if _blink_left > 0.0:
			_blink_left -= delta
			if _blink_left > 0.0:
				return _blink
		else:
			_blink_wait -= delta
			if _blink_wait <= 0.0:
				_blink_left = CONFIG.blink_duration
				_blink_wait = _rng.randf_range(CONFIG.blink_interval_min, CONFIG.blink_interval_max)
				return _blink
	return _frames[_frame]
