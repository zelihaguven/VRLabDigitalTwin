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
- `Env_Lab` prefab: splat, floor collider, 3 teleport anchors at photo positions (only the anchors are teleport targets)
- XR Origin starts at the corridor view, eye height 1.45 m, snap turn + teleport only, fade on teleport
- Training flow for the **Nüve NF 1200R** centrifuge:
  - `TrainingEvents` (all events), `TrainingManager`, 7 `TrainingStep` assets in `Data/Centrifuge`
  - Device stand-in next to the window anchor: select the body (info), grab the tube into the rotor socket,
    power and start buttons, speed panel (1500 / 3000 / 5000 rpm), screen lights up when on
  - Panels: welcome + mode choice, device info, safety checklist, step instructions with warnings, result
  - 3 or more errors = training failed

**Known limits**
- The device is a simple stand-in placed in front of the window anchor, not on the real centrifuge.
  The camera geometry puts the real one at an odd height, so exact alignment was left out.
- The splat looks good only near the photo positions; that is why movement is teleport only.

**Next**
- Quest Link test and FPS check, target 72 FPS
- Test with real controllers (ray on buttons, grabbing the tube)

## Try it without a headset (XR simulator)
1. Open `Main.unity`, set the Game view to **Game** (not Simulator), press Play.
2. Hold the right mouse button and drag to look. `]` = right controller, `[` = left, `H` = head.
3. Panel buttons use the **trigger** (`T` in the simulator). Device parts (body, buttons, tube) use the
   **grip** (`G`). Point at **Eğitim Modu** and press `T`. You are teleported to the centrifuge.
4. Follow the steps on the panel: tick the 2 checklist items, grab the tube (`G`) and drop it on top of the
   device, grip the red button, choose 3000, grip the green button, grip the red button again.
5. Wrong actions show a red warning and add to the error count. The result panel shows time and errors.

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
