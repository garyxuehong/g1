# M1 tasks

Track progress against [M1](M1-vertical-slice.md). Tick when done and merged.

## Camera

- [ ] Scene camera set to `PROJECTION_ORTHOGONAL` (CAM-01)
- [ ] Fixed pitch/yaw/roll per CAM-02 (`-35.264`, `45`, `0`)
- [ ] Verify unit cube silhouette is a regular hexagon at default zoom (CAM-02)
- [ ] Zoom via `size`, clamped to `MIN_ZOOM`/`MAX_ZOOM` defined in one place (CAM-03)
- [ ] Pick and set `MIN_ZOOM`/`MAX_ZOOM` values (CAM-03)
- [ ] Follow hero on XZ plane, Y not followed (CAM-04)
- [ ] Hero stays at screen centre within deadzone while moving (CAM-04)
- [ ] Verify two identical meshes on different cells render at the same pixel size (CAM-01)

## Grid and movement

- [ ] Tile grid for one small map
- [ ] Hero placed on grid
- [ ] Click-to-tile raycast (screen to grid cell)
- [ ] Hero moves to any clicked tile (M1 acceptance)

## Map and art

- [ ] One small test map
- [ ] Placeholder primitives for terrain

## Hero art

- [ ] Import realistic hero model (glTF/`.glb`) into `assets/`
- [ ] Scale hero to 1.8 m height, matching the placeholder capsule
- [ ] Replace capsule and red material in `scenes/main.tscn` with the hero model

## Done when

- [ ] All M1 acceptance criteria in [M1](M1-vertical-slice.md) pass
