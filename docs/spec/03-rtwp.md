# 03 - Real-time with pause (RTWP)

Requirement IDs: `PAU-xx` (pause), `CLK-xx` (game clock), `ORD-xx` (orders). Combat (`RTW-xx`) is deferred to a later milestone.

## CLK-01 Single game clock

- AC: one clock node owns gameplay time. Gameplay code reads its `delta`, never `_process` delta.
- AC: clock has `paused: bool` and emits `pause_changed(paused)`.
- AC: when paused, `delta` is 0 and no gameplay state changes.
- AC: setting the same pause state twice is a no-op (no signal).

## CLK-02 Robust time step

- AC: `delta` is clamped to a max step (e.g. 0.1 s) so a tab switch or hitch does not teleport the hero.
- AC: pause and unpause never add a time jump on resume.

## PAU-01 Pause button

- AC: a pause icon button is on the HUD at all times in gameplay (top-right).
- AC: icon shows pause while running and play while paused. It reads state from the clock signal, not its own copy.
- AC: click or tap toggles pause in the HTML5 build.
- AC: the HUD and button keep working while paused.

## ORD-01 Orders while paused

- AC: click-to-move is accepted while paused and stored as the hero's order.
- AC: the order executes on unpause. Nothing moves while paused.
- AC: a new click replaces the stored order. Only one order is active.

## ORD-02 Order validation

- AC: clicks outside the grid or on blocked tiles are rejected. The current order is kept.
- AC: a rejected order does not change pause state or the hero.
- AC: a click on the hero's current tile clears the order and stops the hero.

## ORD-03 Consistent state

- AC: pausing mid-walk keeps the hero's exact position. Resuming continues to the same target.
- AC: the hero's facing, animation (`Idle`/`Walk`) and order are consistent after any pause or unpause.
