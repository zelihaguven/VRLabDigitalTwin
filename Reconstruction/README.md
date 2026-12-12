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
