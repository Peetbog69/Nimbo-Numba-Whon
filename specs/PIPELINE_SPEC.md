# Nimbo-Numba-Whon Pipeline Specification

## 1. Mesh Topology & Healing Standards
- **Source Mesh**: `nimbo_bikini_redhead` (10/10 body proportions, toned legs, arched posture).
- **Seam Healing**:
  - Distance threshold: `0.005` to `0.012` for opposing boundary loops.
  - Boundary edge target: < 300 boundary edges across entire watertight mesh.
  - Zero non-manifold neck/collar fault lines.

## 2. Facial Features & Expression Target
- **Aesthetic Target**: Nimbo 1st-Edition Card Art & 3D Pink Statue reference.
- **Landmarks**:
  - Jaw/Chin: Delicate anime V-line taper; rounded button chin tip (`wx` narrowing by 18%).
  - Nose: Dainty upturned button nose (`wz ~ 0.732`, bridge slimmed by 12%, tip lifted forward).
  - Mouth: Compact, plump playful pout lips replacing stretched flat toothy textures.
  - Cheeks: Subtle apple cheek volume (`wx ~ ±0.048`, `wz ~ 0.705`).

## 3. Rigging & Weapon Attachment
- **Armature**: 24-joint combat rig with standard humanoid hierarchy.
- **Weapon Sockets**:
  - `RightHand`: Smelter Sword (Molten Orange, scale: 90.0 in bone space, rot: -90°, 0°, +90°).
  - `LeftHand`: Aged Smelter Sword (Magic Blue, scale: 90.0 in bone space, rot: -90°, 0°, -90°).
- **Combat Pose**: Power-stance frame 15 (crouched, blades angled forward/outward).

## 4. Dark Souls 2 Mod Integration
- **Target Replacement**: Desert Sorceress Set (Chest, Gloves, Skirt, Hood) or Player Base Mesh.
- **Build Stats**:
  - 50 STR / 40 DEX (Power Stance Smelter Sword requirements).
  - 30 INT / 30 FTH (Hexer hybrid scaling).
- **Tooling**: UXM (Unpack Dark Souls 2 archive) + DSMapStudio / Yabber for FLVER packing.
