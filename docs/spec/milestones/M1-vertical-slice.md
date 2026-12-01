# M1 - Vertical slice: click-to-move + isometric camera

Goal: prove the camera and click-to-move control work in one area.

## In scope

- Isometric camera per `CAM-01` to `CAM-05`
- One hero, click-to-move on a tile grid
- One area (a single small map)
- Placeholder art (primitives are acceptable here)

## Acceptance

- The hero moves to any clicked tile on the grid.
- The camera angle and projection match `CAM-01` and `CAM-02`.
- Zoom and follow behave per `CAM-03` and `CAM-04`.
- The hero is 1.8 m tall in the scene (`HERO-01`).
- The hero plays `Idle` when stationary and `Walk` while moving (`HERO-02`).

## Out of scope

- Combat, pause, enemies
- Dialogue, quests, inventory
- Realistic 3D assets, except the hero
