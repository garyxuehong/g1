# 0001 - True isometric camera

Status: accepted

## Context

"Isometric 45 degrees" can mean either a true isometric view (pitch about 35.26 degrees) or a dimetric 2:1 view (pitch about 30 degrees). Both use 45 degrees of yaw.

## Decision

Use true isometric: pitch `-35.264` degrees, yaw `45` degrees.

## Consequences

- Equal foreshortening on all three axes.
- Tile grid aligns cleanly with the screen.
- Switching to dimetric later only requires changing `PITCH` in `CAM-02`.
