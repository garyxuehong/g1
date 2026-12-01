extends Camera3D

# CAM-02, CAM-05: fixed true-isometric orthographic camera.
# CAM-03: zoom via size, clamped to MIN_ZOOM..MAX_ZOOM.
# CAM-04: follows target on XZ only; Y fixed. Hero stays within DEADZONE of centre.

const PITCH := -35.264
const YAW := 45.0
const DISTANCE := 50.0  # ortho ignores perspective depth; just clear the geometry
const MIN_ZOOM := 10.0
const MAX_ZOOM := 40.0
const DEFAULT_ZOOM := 20.0
const ZOOM_STEP := 2.0
const DEADZONE := 2.0  # screen units (world units at ortho size)

var target: Node3D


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


func _process(_delta: float) -> void:
	if target == null:
		target = get_node_or_null("../Hero") as Node3D
		if target == null:
			return
	# Hero's offset from the camera, in screen axes.
	var rel := target.global_position - global_position
	var right := global_transform.basis.x
	var up := global_transform.basis.y
	var ground_fwd := -global_transform.basis.z
	ground_fwd.y = 0.0
	ground_fwd = ground_fwd.normalized()
	var k := ground_fwd.dot(up)  # screen-up change per unit of ground move
	if absf(k) < 0.001:
		return
	var ox := rel.dot(right)
	var oy := rel.dot(up)
	# Move the camera on XZ only, just enough to pull the hero back inside the deadzone.
	var ex := ox - clampf(ox, -DEADZONE, DEADZONE)
	var ey := oy - clampf(oy, -DEADZONE, DEADZONE)
	global_position += right * ex + ground_fwd * (ey / k)
