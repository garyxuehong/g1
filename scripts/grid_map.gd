extends Node3D

# M1: flat test map. 1 m tiles, centred on origin, thin grid lines.

const TILE_SIZE := 1.0
const MAP_TILES := 20
const LINE_WIDTH := 0.04
const FLOOR_COLOR := Color(0.36, 0.5, 0.36)
const LINE_COLOR := Color(0.12, 0.16, 0.12)
const OUT_OF_MAP := Vector2i(-1, -1)

signal tile_tapped(tile: Vector2i)


func _ready() -> void:
	var extent := MAP_TILES * TILE_SIZE
	var half := extent * 0.5

	var floor_mesh := PlaneMesh.new()
	floor_mesh.size = Vector2(extent, extent)
	var floor_inst := MeshInstance3D.new()
	floor_inst.mesh = floor_mesh
	floor_inst.material_override = _mat(FLOOR_COLOR)
	add_child(floor_inst)

	var line_mat := _mat(LINE_COLOR)
	for i in MAP_TILES + 1:
		var p := -half + i * TILE_SIZE
		_add_line(Vector3(p, 0.005, 0.0), Vector3(LINE_WIDTH, 0.01, extent), line_mat)
		_add_line(Vector3(0.0, 0.005, p), Vector3(extent, 0.01, LINE_WIDTH), line_mat)


# Tap or left click: ray from camera through the point, hit on floor (y = 0), to tile.
func _unhandled_input(event: InputEvent) -> void:
	var mb := event as InputEventMouseButton
	if mb == null or not mb.pressed or mb.button_index != MOUSE_BUTTON_LEFT:
		return
	var cam := get_viewport().get_camera_3d()
	if cam == null:
		return
	var tile := screen_to_tile(cam, mb.position)
	if tile != OUT_OF_MAP:
		tile_tapped.emit(tile)


func screen_to_tile(cam: Camera3D, screen_pos: Vector2) -> Vector2i:
	var origin := cam.project_ray_origin(screen_pos)
	var dir := cam.project_ray_normal(screen_pos)
	if absf(dir.y) < 0.0001:
		return OUT_OF_MAP
	var t := -origin.y / dir.y
	if t < 0.0:
		return OUT_OF_MAP
	var hit := origin + dir * t
	var half := MAP_TILES * TILE_SIZE * 0.5
	var ix := int(floor((hit.x + half) / TILE_SIZE))
	var iy := int(floor((hit.z + half) / TILE_SIZE))
	if ix < 0 or iy < 0 or ix >= MAP_TILES or iy >= MAP_TILES:
		return OUT_OF_MAP
	return Vector2i(ix, iy)


# World position of a tile's centre on the floor (y = 0).
func tile_centre(tile: Vector2i) -> Vector3:
	var half := MAP_TILES * TILE_SIZE * 0.5
	return Vector3(-half + (tile.x + 0.5) * TILE_SIZE, 0.0, -half + (tile.y + 0.5) * TILE_SIZE)


func _add_line(pos: Vector3, size: Vector3, mat: StandardMaterial3D) -> void:
	var box := BoxMesh.new()
	box.size = size
	var m := MeshInstance3D.new()
	m.mesh = box
	m.material_override = mat
	m.position = pos
	add_child(m)


func _mat(c: Color) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.albedo_color = c
	return m
