# Completion report: colliders, devices, docs (Taha)

Branch: `zeliha/env-lab`. Date: 2026-12-13.

## 1. What was implemented
- One collider: `Env_Lab/Colliders/Bench_Left_Corridor` (see section 2).
- Headless Unity test pass (26 checks, 0 failures).
- "Colliders" section appended to `Reconstruction/README.md`.

## 2. Colliders added
| Name | Local = world position | Size (m) | Notes |
|---|---|---|---|
| Bench_Left_Corridor | (-2.03, 0.425, 4.25) | 0.74 x 0.85 x 3.30 | Front face x=-1.66, top y=0.85, z 2.6-5.9. Accuracy about 5-10 cm, checked by projecting the box over renders from the real splat renderer. |

No collider is on the splat object.

## 3. Devices and meshes aligned
None. See "Could not do" below.

## 4. Files modified
- `Assets/_Project/Prefabs/Environment/Env_Lab.prefab` (+86 / -0, new `Colliders` child only)
- `Reconstruction/README.md` (+ Colliders section)
- `docs/TAHA_COMPLETION_REPORT.md` (this file)

Protected values (Lab_3DGS, Floor, 3 anchors, XR Origin, camera offset 1.45) are unchanged; verified by test A3-A7.

## 5. docs/cihaz.md
Not completed. The file does not exist in the repo or in `Assets/StreamingAssets/` (only `.ply` splats are there). Taha said it was missing; it is needed to know which device to document.

## 6-7. Tests and results (headless Unity 6000.3.28f1)
| Test | Result |
|---|---|
| A1 splat loads (867,788 Gaussians) | PASS |
| A2 no missing scripts/references | PASS |
| A3 Lab_3DGS transform, splat/opacity/SH = 1/1/3, source file | PASS |
| A4 Floor transform | PASS |
| A5 anchors position + yaw | PASS |
| A6 XR Origin (0.2,0,0.3), camera offset 1.45 | PASS |
| A7 Floor MeshCollider + TeleportationArea kept | PASS |
| A8 no console errors | PASS |
| B0-B2 bench collider exists; rays hit front x=-1.660 and top y=0.850 | PASS |
| D1 bench overlaps no anchor | PASS (x3) |
| D2 downward teleport ray at anchors not blocked | PASS (x3) |
| D3 line of sight between anchors not blocked | PASS |

## 8. Quest Link
NOT tested (no headset available in this session).

## 9. 72 FPS
NOT measured.

## Could not do, with reasons
| Item | Reason | What is needed |
|---|---|---|
| docs/cihaz.md | File is missing from repo and StreamingAssets; I cannot know which device or its procedure. Inventing it would be fabrication. | Taha adds the file (or names the device + steps). |
| Align device and part meshes (Task 2) | No lab device/part models exist: `Assets/_Project/Models/` is empty, only generic XRI demo FBXs. Task forbids inventing models. The `Device` object in Main.unity is an inactive primitive placeholder. | Team supplies the FBX/prefab models; then position them on the bench using the anchors as reference. |
| Colliders: other tables, walls, right cabinets | The splat is sparse/blurry there (far wall is ~10 m away with almost no solid Gaussians). My measured guess for the far wall was wrong by several metres, so I did not add it. Wrong colliders would block teleports. | Place by eye in the Unity Editor Scene view with the splat visible; the Bench collider is a template. |
| Quest Link / headset test | Needs a physical Quest and a person in it. | Taha, with headset. |
| 72 FPS check | Needs a headset build/Link session and a profiler; to be done with Isra. | Taha + Isra. |
| Visual check of Anchor_Tezgah | My headless render (FOV 70, 1280x720) was a heavy blur; the splat is only sharp near the photo positions. I cannot judge headset appearance from stills. | Look at it in the Editor Game view / headset; if blurry, move the anchor or retrain. |
| Test of the other three testing sections in the task (full teleport in VR, interaction) | Requires interactive XR input. | Headset session. |

## Not committed
`lab_splat_clean.ply` (205 MB, repo rule: never commit .ply) and the Unity-generated `lab_splat_clean.ply.meta`.
