# 00 - Vision

## Summary

Single-player 3D isometric RPG with real-time combat that can be paused at any time (Baldur's Gate 2 style). The player controls one hero by clicking on tiles. The world is realistic 3D.

## Platform and tech

- Engine: Godot 4.x
- Language: GDScript
- Targets: Windows, Linux, macOS
- Players: single-player only

## Core loop

1. Explore the world by click-to-move (tile select).
2. Encounter enemies and fight in real time.
3. Pause, issue orders, resume.

## Pillars

- **Readable tactics:** the isometric view and pause must make the situation clear at a glance.
- **Click-driven control:** every core action is reachable with mouse and tile selection.

## Non-goals (v1)

- Multiplayer or local co-op
- Party of more than one character (single hero only)
- Gamepad-first controls
- Mobile or web builds
- Stylised or low-poly art direction (the target is realistic 3D)

## Scope risk

Realistic 3D assets and real-time-with-pause combat are both large. Keep them out of the first milestone (see `05-milestones.md`).
