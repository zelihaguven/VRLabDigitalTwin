# Lab 3DGS reconstruction

## Result
- Final splat: `lab_splat_clean.ply` (868k Gaussians, 205 MB).
- It is **not in git** (too big). Get it from the team Drive and put it in `Assets/StreamingAssets/`.

## How it was made
1. **COLMAP** (Taha): 115 of 119 images registered. Model: `colmap_sparse_model/`.
   Training data = `undist1200` (undistorted images + model), on the team Drive.
2. **Camera cleanup**: 19 cameras had wrong poses (some 300–1500 units away),
   which broke training. `scripts/clean_colmap.py` removes them → 96 images.
3. **Training** on Kaggle (free T4 GPU): `scripts/train_3dgs_kaggle.ipynb`.
   gsplat v1.5.3, default strategy, 30k steps, ~25 min. Output: 1.54M Gaussians.
4. **Pruning**: `scripts/prune_splat.py` removes floaters and everything outside the lab → 868k.

## Unity setup (scene object `Lab_3DGS`, inside prefab `Env_Lab`)
| Setting | Value |
|---|---|
| Source file | `lab_splat_clean.ply` |
| Position | -0.636, 1.630, 6.071 |
| Rotation | -90, 116.9, 0 |
| Scale | -2.037, 2.037, 2.037 (negative X fixes mirroring) |
| Splat Scale / Opacity Scale | 1 / 1 |

- 1 unit ≈ 1 m. Floor is at y = 0, ceiling ≈ 3.5 m.
- XR Origin start = position of the corridor photo (`video/vid_020`), eye height 1.45 m.
- The splat looks good only near the photo positions. That is why we use
  teleport anchors at photo positions: `Anchor_Koridor`, `Anchor_KimyasalDolap`, `Anchor_Tezgah`.

## Headset
Quest 2 → the splat is shown through **Quest Link** (Windows PC), not as a standalone Android build.

## Colliders (added by Taha)
Added inside prefab `Env_Lab` as a new child group `Colliders`. No existing object, value or component was changed
(Lab_3DGS, Floor, anchors and XR Origin are exactly as listed above).

| Object | Type | Center (world = prefab local) | Size |
|---|---|---|---|
| `Colliders/Bench_Left_Corridor` | BoxCollider | -2.03, 0.425, 4.25 | 0.74, 0.85, 3.30 |

- This is the long left-hand bench/cabinet block you see from `Anchor_Koridor`. Front face at x = -1.66, top at y = 0.85 m,
  covering z = 2.6 to 5.9. It does not touch the Floor or any teleport anchor.
- How it was measured: the Gaussians of `lab_splat_clean.ply` were transformed into Unity space with the `Lab_3DGS` transform,
  then the bench base line and top edge were read from screenshots rendered through the real splat renderer.
  Agreement with the render is about 5-10 cm.
- **Not done yet:** the other tables, the walls and the right-hand cabinets. In those places the splat is sparse or blurry
  (README above: it only looks good near the photo positions), so positions could not be measured reliably.
  Rather than add a wrong collider, they are left out. They need to be placed by eye in the Unity Editor.
- Note: the rig only teleports (no walking controller), so these colliders mainly stop teleport rays and physical
  interactions; they cannot stop a user who walks around inside their real room.

Tested headless in Unity 6000.3.28f1 (splat loads with 867,788 Gaussians, no missing references, no console errors,
protected values unchanged, rays hit the bench where expected, none of the 3 anchors blocked).
Quest Link and the 72 FPS target have NOT been tested.

## COLMAP to splat transform (added by Taha)
- File: Reconstruction/colmap_to_splat_transform.json (from Zeliha; same COLMAP frame as colmap_sparse_model/).
- Formula: p_splat = scale * R @ p_colmap + t, then Unity: world = T + Rot(-90, 116.9, 0) * (S * p_splat) with the Lab_3DGS values above.
- Checks that passed:
  - Clean set rebuilt with scripts/clean_colmap.py: 96 images, 18,970 points (same as the team's numbers).
  - Camera ideo/vid_020.jpg maps to world (0.199, 1.452, 0.301). Anchor_Koridor is at (0.20, 0, 0.30) and the eye height is 1.45 m.
- Not yet verified: wall and table positions. Plane fits on the clean points give candidates, but the floor is sparse in the points, and the bench top (0.85 m) is only a weak signal. No new colliders were added from these fits.
