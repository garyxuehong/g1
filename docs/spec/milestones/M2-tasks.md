# M2 tasks

Track progress against [M2](M2-rtwp-mechanics.md). Tick when done and merged.

## Clock (CLK-01, CLK-02)

- [x] Add `game_clock.gd` node: `paused`, `delta`, `pause_changed` signal
- [x] Setting same pause state is a no-op
- [x] Clamp `delta` to max step
- [x] Hero movement reads `clock.delta`, not `_process` delta
- [ ] Unit tests: pause/unpause idempotent, delta is 0 while paused, clamp works (written, not yet run: no Godot in session)

## Pause button (PAU-01)

- [x] Add HUD `CanvasLayer` with pause icon button, top-right, process mode Always
- [x] Icon subscribes to `pause_changed` and swaps pause/play
- [ ] Verify click and tap toggle in HTML5 build (not yet run: no Godot or browser in session)

## Orders (ORD-01, ORD-02)

- [ ] Order state machine: `Idle`, `Moving(target)`, `Paused` (orders accepted)
- [ ] Store click as order while paused; execute on unpause
- [ ] New click replaces order
- [ ] Reject off-grid and blocked tiles, keep current order
- [ ] Click on current tile clears order and stops hero
- [ ] Unit tests for each state transition and rejection

## Consistency (ORD-03)

- [ ] Pause mid-walk keeps exact position; resume reaches same target
- [ ] Facing, `Idle`/`Walk`, and order stay consistent after pause/unpause
- [ ] Test: long hitch does not teleport hero

## Done when

- [ ] All M2 acceptance criteria in [M2](M2-rtwp-mechanics.md) pass
- [ ] Headless tests pass on Godot 4.7.1
- [ ] Spec and task checkboxes match
