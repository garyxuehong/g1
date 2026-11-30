# 01 - Camera

## CAM-01 Orthographic projection

The camera uses `PROJECTION_ORTHOGONAL`.

- AC: two identical meshes placed on different grid cells render at the same pixel size.

## CAM-02 Fixed true-isometric angle

Pitch `-35.264` degrees, yaw `45` degrees, roll `0`. Fixed in v1 (not player-adjustable).

- AC: a unit cube's silhouette is a regular hexagon at default zoom.
- Decision: `decisions/0001-true-isometric-camera.md`

## CAM-03 Zoom

Zoom is implemented by changing the orthographic `size`.

- AC: `size` is clamped to `[MIN_ZOOM, MAX_ZOOM]`. Values are defined in one place in code.
- Values: to be set during the vertical slice.

## CAM-04 Follow target

The camera follows the hero's position on the XZ plane. Height (Y) is not followed.

- AC: when the hero moves across the map, the hero stays at the screen centre within a set deadzone.

## CAM-05 Reference implementation

```gdscript
extends Camera3D

const PITCH := -35.264
const YAW := 45.0
const DISTANCE := 50.0  # ortho ignores perspective depth; just clear the geometry

func _ready() -> void:
	projection = PROJECTION_ORTHOGONAL
	size = 20.0
	rotation_degrees = Vector3(PITCH, YAW, 0.0)
	var forward := -global_transform.basis.z
	global_position = Vector3.ZERO - forward * DISTANCE
```
