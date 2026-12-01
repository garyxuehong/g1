extends Node3D

# M1: flat test map. 1 m tiles, centred on origin, thin grid lines.

const TILE_SIZE := 1.0
const MAP_TILES := 20
const LINE_WIDTH := 0.04
const FLOOR_COLOR := Color(0.36, 0.5, 0.36)
const LINE_COLOR := Color(0.12, 0.16, 0.12)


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
