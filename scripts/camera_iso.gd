extends Camera3D

# CAM-02, CAM-05: fixed true-isometric orthographic camera.

const PITCH := -35.264
const YAW := 45.0
const DISTANCE := 50.0  # ortho ignores perspective depth; just clear the geometry


func _ready() -> void:
	projection = PROJECTION_ORTHOGONAL
	size = 20.0
	rotation_degrees = Vector3(PITCH, YAW, 0.0)
	var forward := -global_transform.basis.z
	global_position = Vector3.ZERO - forward * DISTANCE
