---
where: Output › Movement only
icon: Output
keywords: VRChat OSC VMC selfie expression face facial tracking VRCFT
related: 34-vr-face, 33-trackers, 09-output
---
# Send movement to VRChat and other apps

Send only the movement instead of the picture. You can move the face of a VRChat avatar made for face tracking with a webcam.

## Move your VRChat avatar {#osc}

1. In VRChat, open the Action Menu and turn on Options → OSC → Enabled.
2. In the Avatar Live hotbar, open {icon:Output} Output. Under “Movement only” near the bottom, turn on the switch for “VRChat OSC”.
3. Click “VRChat OSC” to open its settings and turn on “VRCFaceTracking (FT/v2)”. Keep “Face expressions” on too.

    ![Movement only](img/g-110.png#3x4)

| Item | When on |
|---|---|
| “Use with Selfie Expression” | Doesn't send your arms, so they don't clash with VRChat's Selfie Expression. |
| “Torso, head, pelvis” | Sends the movement of your upper body, head, and hips. Only avatars set up to receive it move. |
| “Face expressions” | Sends your expressions. |
| “VRCFaceTracking (FT/v2)” | Moves the expressions of avatars made for face tracking. Open the same avatar in Avatar Live too. |
| “Fast updates (60 Hz)” | Sends more smoothly. |

Leave the address `127.0.0.1` and port `9000` as they are. Change the address only if VRChat is on another PC, and enter that PC's address.

## Send to other apps {#vmc}

For an app that receives VMC, turn on the switch for “VMC output”. Then click its name and enter the “Port” shown in the receiving app. The default is `39540`. To send expressions too, keep “Shape keys” on.

## If something goes wrong {#trouble}

- A message says VRChat is using the port: Turn off “OSC input” in Avatar Live, or change its port to `9002`.
- The face doesn't move: Check that OSC is on in VRChat, that “VRCFaceTracking (FT/v2)” is on in Avatar Live, and that the avatar has face tracking.
- The arms or body don't move: They move only on avatars set up to receive that movement. Without that setup, even an avatar made for face tracking moves only its face.
- “Choose another port to avoid receiving yourself.”: Use different ports for receiving and sending.
