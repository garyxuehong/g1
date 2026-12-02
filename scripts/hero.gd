extends Node3D

# Snaps to its start tile, plays Idle, and walks to tapped tiles (M1).

const START_TILE := Vector2i(10, 10)
const SPEED := 3.0  # m/s, ground plane only

var _grid = null  # untyped: GridMap script
var _target := Vector3.ZERO


func _ready() -> void:
	_grid = get_node_or_null("../Map")
	if _grid:
		position = _grid.tile_centre(START_TILE)
		_grid.tile_tapped.connect(_on_tile_tapped)
	_target = position
	var player := find_child("AnimationPlayer", true, false) as AnimationPlayer
	if player:
		player.play("Idle")


func _on_tile_tapped(tile: Vector2i) -> void:
	_target = _grid.tile_centre(tile)


func _process(delta: float) -> void:
	var to := _target - position
	to.y = 0.0
	var dist := to.length()
	if dist < 0.001:
		return
	var step := SPEED * delta
	if step >= dist:
		position = Vector3(_target.x, position.y, _target.z)
	else:
		position += to / dist * step
