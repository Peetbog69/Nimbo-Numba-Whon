# MoA Council Review: Nimbo-Numba-Whon Architecture

**Verdict**: Approved with Architecture Split.

## 1. The Two-Rig Architecture
- **Desktop Mascot Rig**:
  - Uses Blender Wiggle 2 / Spring bones for secondary hair bounce and hip sway.
  - 8–12 hair chains (2–3 bones each), cap total wiggle bones at ~25.
  - Overdamped physics: stiffness `0.3–0.7`, damping `0.5–0.8` to prevent endless oscillation.
  - Authored at 30 FPS with context-override NLA pose baking.
  - Rendered via Cycles + Metal on Tyler's iMac (avoiding headless EEVEE OpenGL blackouts).
- **Dark Souls 2 In-Game FLVER Rig**:
  - Dark Souls 2 has no spring-bone runtime for player armor. Hair weighted 100% to Head node.
  - Must use the exact vanilla bone hierarchy and index order dumped from the Desert Sorceress asset.
  - Armor slots require exact open boundary loop vertices matching vanilla neck/wrist/ankle seams.
  - Power stance requirement: 1.5× Smelter Sword base stats = **60 STR / 15 DEX**.

## 2. Worker Execution Rules
- Python scripts are frozen and unit-tested by the architect.
- Cheap worker models run fixed entry points (`blender -b -P script.py -- --config cfg.json`) and inspect exit codes/logs.
