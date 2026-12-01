extends Node3D

# Snaps to its start tile on the map and plays Idle. Walk comes with click-to-move.

const START_TILE := Vector2i(10, 10)


func _ready() -> void:
	var grid = get_node_or_null("../Map")  # untyped: calls GridMap script method
	if grid:
		position = grid.tile_centre(START_TILE)
	var player := find_child("AnimationPlayer", true, false) as AnimationPlayer
	if player:
		player.play("Idle")
