# VR Lab Digital Twin

VR course project (Group 7). A real university chemistry lab, captured with
3D Gaussian Splatting (3DGS), shown in Unity as a VR training app for Meta Quest.

**Team:** Taha Zeeshan (3DGS environment), Isra Sytari (VR interactions), Zeliha Ilgın Güven (training flow and UI)

## Tech
- Unity 6.3 LTS (6000.3.28f1), URP
- OpenXR + XR Interaction Toolkit 3.3.2
- [UnityGaussianSplatting](https://github.com/aras-p/UnityGaussianSplatting) (aras-p) for the splat
- Headset: Meta Quest 2 (to be confirmed) → shown through **Quest Link** on a Windows PC

## Getting started
1. Clone the repo and open it with Unity 6000.3.28f1. The splat package downloads on first open.
2. Get `lab_splat_clean.ply` from the team Drive and put it in `Assets/StreamingAssets/`.
   It is not in git (205 MB).
3. Open `Assets/_Project/Scenes/Main.unity` and look at the **Game** view.

## Current status
**Done**
- 3DGS model of the lab: COLMAP → camera cleanup → training on Kaggle → pruning (868k Gaussians).
  Details: [`Reconstruction/README.md`](Reconstruction/README.md)
- Splat placed in Unity at real scale (1 unit ≈ 1 m, floor at y = 0)
- `Env_Lab` prefab: splat, floor (teleport area), 3 teleport anchors at photo positions
- XR Origin starts at the corridor view

**Next**
- Table and wall colliders, device and part meshes aligned with the splat (Taha)
- Teleport and Quest Link test, FPS check, target 72 FPS (Isra, Taha)
- `TrainingEvents`, `TrainingManager` and UI panels (Zeliha)
- `docs/cihaz.md`: device info and training steps (Taha)

## Project structure
```
Assets/_Project/
  Scenes/      Main
  Prefabs/     Environment (Env_Lab), Interaction, UI
  Scripts/     Core, Interaction, Training, UI
  Materials/   Models/   Splats/   Audio/   Data/
Assets/StreamingAssets/   splat .ply files (not in git)
Reconstruction/           COLMAP model and 3DGS scripts
```

## Rules
- Work on your own branch (`name/task`) and merge with a pull request.
- Never commit `.ply` files or `Library/`, `Temp/`, `Logs/`, `UserSettings/`.
