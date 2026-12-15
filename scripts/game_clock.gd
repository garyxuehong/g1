extends Node

# Single source of gameplay time (CLK-01). Runs first so readers see this frame's delta.

signal pause_changed(paused: bool)

const MAX_STEP := 0.1  # s; clamps hitches and tab switches (CLK-02)

var paused := false:
	set = set_paused
var delta := 0.0  # s of game time this frame; 0 while paused


func _ready() -> void:
	process_priority = -100


func _process(real_delta: float) -> void:
	delta = 0.0 if paused else minf(real_delta, MAX_STEP)


func set_paused(value: bool) -> void:
	if value == paused:
		return
	paused = value
	delta = 0.0
	pause_changed.emit(paused)
