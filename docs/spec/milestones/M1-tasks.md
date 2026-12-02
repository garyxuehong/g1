# M1 tasks

Track progress against [M1](M1-vertical-slice.md). Tick when done and merged.

## Camera

- [x] Scene camera set to `PROJECTION_ORTHOGONAL` (CAM-01)
- [x] Fixed pitch/yaw/roll per CAM-02 (`-35.264`, `45`, `0`)
- [x] Verify unit cube silhouette is a regular hexagon at default zoom (CAM-02)
- [x] Zoom via `size`, clamped to `MIN_ZOOM`/`MAX_ZOOM` defined in one place (CAM-03)
- [x] Pick and set `MIN_ZOOM`/`MAX_ZOOM` values (CAM-03)
- [x] Follow hero on XZ plane, Y not followed (CAM-04)
- [x] Hero stays at screen centre within deadzone while moving (CAM-04)
- [x] Verify two identical meshes on different cells render at the same pixel size (CAM-01)

## Grid and movement

- [x] Tile grid for one small map
- [x] Hero placed on grid
- [x] Click-to-tile raycast (screen to grid cell)
- [x] Hero moves to any clicked tile (M1 acceptance)

## Map and art

- [x] One small test map
- [x] Placeholder primitives for terrain

## Hero art

- [x] Source CC0 rigged hero, add to `assets/characters/hero.glb` (HERO-01, HERO-03)
- [ ] Import hero in Godot (generate `.import`); check 1.8 m height (HERO-01)
- [x] Replace capsule and red material in `scenes/main.tscn` with the hero (HERO-01)
- [ ] Play `Idle` when stationary, `Walk` while moving (HERO-02)

## Done when

- [ ] All M1 acceptance criteria in [M1](M1-vertical-slice.md) pass
