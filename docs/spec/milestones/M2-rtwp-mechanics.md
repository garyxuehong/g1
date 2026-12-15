# M2 - RTWP core: pause and orders

Goal: real-time with pause works in the M1 area, on a robust clock and order system. Combat is not in this milestone.

Spec: [03 - RTWP](../03-rtwp.md) (`CLK-01`, `CLK-02`, `PAU-01`, `ORD-01` to `ORD-03`).

## In scope

- Game clock with pause, delta clamp, and change signal (`CLK-01`, `CLK-02`)
- Pause icon button on HUD (`PAU-01`)
- Orders accepted and stored while paused, replaced by new clicks (`ORD-01`)
- Order validation for blocked and off-grid tiles (`ORD-02`)
- Exact resume after mid-walk pause (`ORD-03`)
- Headless tests for clock and order logic

## Acceptance

- Pause stops all hero movement. Unpause resumes it from the same position.
- Clicks while paused are stored; the hero moves only after unpause.
- Off-grid and blocked clicks are ignored and do not change state.
- A tab switch or frame hitch does not move the hero more than the clamped step.
- Headless test suite passes with the pinned Godot version.

## Design notes

- Do not use `SceneTree.paused`. Input and HUD must keep working while paused.
- Clock is a plain node; gameplay nodes subscribe to it or read `clock.delta`.
- Order logic is a small state machine: `Idle`, `Moving(target)`, `Paused` (orders still accepted). Keep it free of rendering code so tests can drive it.
- Tile validity comes from the grid only. Hero and button do not check tiles themselves.

## Out of scope

- Combat, enemies, HP, attacks (deferred to a later milestone)
- Space-bar shortcut (not requested yet)
- Speed controls beyond pause and play
- Save/load
