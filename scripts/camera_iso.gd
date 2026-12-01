extends Camera3D

# CAM-02, CAM-05: fixed true-isometric orthographic camera.
# CAM-03: zoom via size, clamped to MIN_ZOOM..MAX_ZOOM.

const PITCH := -35.264
const YAW := 45.0
const DISTANCE := 50.0  # ortho ignores perspective depth; just clear the geometry
const MIN_ZOOM := 10.0
const MAX_ZOOM := 40.0
const DEFAULT_ZOOM := 20.0
const ZOOM_STEP := 2.0


func _ready() -> void:
	projection = PROJECTION_ORTHOGONAL
	size = DEFAULT_ZOOM
	rotation_degrees = Vector3(PITCH, YAW, 0.0)
	var forward := -global_transform.basis.z
	global_position = Vector3.ZERO - forward * DISTANCE


func _unhandled_input(event: InputEvent) -> void:
	var mb := event as InputEventMouseButton
	if mb == null or not mb.pressed:
		return
	if mb.button_index == MOUSE_BUTTON_WHEEL_UP:
		set_zoom(size - ZOOM_STEP)  # smaller size = zoomed in
	elif mb.button_index == MOUSE_BUTTON_WHEEL_DOWN:
		set_zoom(size + ZOOM_STEP)


func set_zoom(value: float) -> void:
	size = clampf(value, MIN_ZOOM, MAX_ZOOM)
