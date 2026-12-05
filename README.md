# 🏎️ Nimbo-Numba-Whon

> *"The Cheeky Distraction of Drangleic"* — An automated 3D character, rigging, and modding pipeline for Tyler & Nimbo.

## Overview
**Nimbo-Numba-Whon** is a hybrid multi-agent 3D asset and game-modding pipeline. It transforms raw generative 3D meshes into game-ready, rigged, physics-enabled character assets for Dark Souls 2 (Scholar of the First Sin) and Dark Souls 3, as well as live desktop companion widgets.

## The Two-Tier AI Architecture
To maximize quality while minimizing token burn, this project uses a strict two-tier architecture:

1. **Tier 1: Architectural MoA Council (`lean_swarm`)**
   - 6-seat Mixture-of-Agents council debates and refines pipeline specifications, mesh topologies, bone weighting strategies, and mod compatibility.
   - Cost: < $0.01 per council run.
2. **Tier 2: Fast Worker Subagent (`fast_worker` / Headless Blender CLI)**
   - High-throughput, low-cost worker executes the Python scripts, batch processing, mesh welding, and renders autonomously.
   - Executed locally on Tyler's 5K iMac (Blender 3.6 LTS Metal backend).

## Pipeline Stages
- **Stage 1: Mesh Cauterization & Healing** — Automated boundary seam welding (`dist=0.012`), removal of non-manifold edges, and porcelain surface smoothing.
- **Stage 2: Facial Geometry Refinement** — Tapered jawline, upturned button nose, apple cheek volume, and soft pout mouth geometry replacing flat 2D textures.
- **Stage 3: 24-Joint Combat Rigging** — Full humanoid skeleton binding with dedicated `RightHand` and `LeftHand` weapon attachment sockets.
- **Stage 4: Dual-Wield Smelter Loadout** — Molten Volcanic Orange Smelter Sword (Right) + Radiant Blue Magic Aged Smelter Sword (Left) with custom emission shaders.
- **Stage 5: Secondary Motion & Physics** — Dynamic hair bounce and hip sway for idle and combat taunts.
- **Stage 6: Game Engine Export** — Dark Souls 2 FLVER model injection replacing the Desert Sorceress armor set.
