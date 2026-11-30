extends Node3D

# Plays the Idle clip on load. Walk switching comes with click-to-move.


func _ready() -> void:
	var player := find_child("AnimationPlayer", true, false) as AnimationPlayer
	if player:
		player.play("Idle")
