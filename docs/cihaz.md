# Cihaz: Nüve NF 1200R santrifüj

Written for: team members (Taha, Isra, Zeliha) who build or test the VR lab.

## 1. Device
- **Name:** Nüve NF 1200R, benchtop centrifuge
- **Manufacturer:** Nüve (Turkish manufacturer)
- **Use in the lab:** spinning sample tubes to separate liquids and solids. Used in the training as the first device.
- **Where it is in the real lab:** on the centrifuge bench (Santrifüj Tezgahı spot), near the sink and the chemical shelves.

## 2. Physical description (from the photos in the team repo)
- Grey metal body with a grey lid on top.
- Front panel: two small displays, a blue rotary knob in the middle (speed / start-stop), and two small buttons on the left.
- Vent slots on the right side of the body.
- Model label **NF 1200R** and the Nüve logo on the front panel.
- A sticker with a QR code and safety text on the lower left of the front panel.

**Not yet measured:** overall width, depth, height and weight. Measure these on the real device and add them here.

## 3. Parts and controls
| Part | Role in the training | VR object (stand-in) |
|---|---|---|
| Body | Click for device information | `Device/DeviceBody` (placeholder) |
| Lid / rotor socket | Tube goes into the rotor here | `Device/PartSocket` |
| Tube | Grab with grip and place into the socket | `Device/Part` |
| Power button | Turn the device on | `Device/PowerButton` |
| Start button | Start the spin | `Device/StartButton` |
| Speed panel | Choose 1500, 3000 or 5000 rpm | `Device/ParameterPanel` |

**Note:** in the VR scene these are placeholder shapes, not models of the real device. The real device's buttons and knob are not modelled.

## 4. Safety (training checklist)
From the project's training design (PRD):
1. Wear gloves, a lab coat and goggles.
2. Check that the tubes are balanced (opposite tubes have equal weight).
3. Make sure the lid is closed before starting.

**Limits to confirm against the manufacturer's manual before the presentation:**
- Maximum rotor speed: the PRD says **4,100 rpm** with the rotor. Confirm this in the manual, since the speed choices in the training (1500 / 3000 / 5000 rpm) go above it.
- Operating temperature: the PRD says **-9 °C to +40 °C**. Confirm.

## 5. In VR (current state)
- The device is a simple stand-in, placed near the window anchor, not on the real centrifuge.
- The real device is at a different height and position in the lab, so exact alignment was not done.
- See `Reconstruction/README.md` for the splat and anchor positions.

## 6. Known gaps
- Device dimensions not measured.
- Safety limits not confirmed from the manual.
- The stand-in is not aligned with the real device.
- No device model (FBX) exists in the project. Models must come from the team before alignment is possible.
- The training flow itself lives in the panorama project (`VRLabPanorama`), not in this repo.

## Sources
- Team repo `VRLabPanorama`: device photos (`Assets/_Project/Textures/centrifuge_photo.jpg`, `centrifuge_front.jpg`) and the project PRD (`Docs/PRD.pdf`).
- Team README (`zeliha/vr-training`): device name and training steps.
