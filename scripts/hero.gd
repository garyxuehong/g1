extends Node3D

# Snaps to its start tile, plays Idle, and walks to tapped tiles (M1).

const START_TILE := Vector2i(10, 10)
const SPEED := 3.0  # m/s, ground plane only

var _grid = null  # untyped: GridMap script
var _clock = null  # untyped: game_clock.gd (CLK-01)
var _target := Vector3.ZERO
var _anim: AnimationPlayer
var _walking := false


func _ready() -> void:
	_grid = get_node_or_null("../Map")
	_clock = get_node_or_null("../GameClock")
	if _grid:
		position = _grid.tile_centre(START_TILE)
		_grid.tile_tapped.connect(_on_tile_tapped)
	_target = position
	_anim = find_child("AnimationPlayer", true, false) as AnimationPlayer
	if _anim:
		_anim.get_animation("Walk").loop_mode = Animation.LOOP_LINEAR
		_anim.get_animation("Idle").loop_mode = Animation.LOOP_LINEAR
		_anim.play("Idle")


func _on_tile_tapped(tile: Vector2i) -> void:
	_target = _grid.tile_centre(tile)


func _process(_delta: float) -> void:
	# CLK-01: gameplay time comes from the clock; nothing changes while paused.
	if _clock and _clock.paused:
		return
	var dt: float = _clock.delta if _clock else _delta
	var to := _target - position
	to.y = 0.0
	var dist := to.length()
	var moving := dist >= 0.001
	if moving:
		# HERO-04: face direction of travel (model forward is +Z).
		rotation.y = atan2(to.x, to.z)
		var step := SPEED * dt
		if step >= dist:
			position = Vector3(_target.x, position.y, _target.z)
		else:
			position += to / dist * step
	_set_walking(moving)


# HERO-02: Walk while moving, Idle when stationary.
func _set_walking(walking: bool) -> void:
	if walking == _walking or _anim == null:
		return
	_walking = walking
	_anim.play("Walk" if walking else "Idle")
