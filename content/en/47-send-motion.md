---
where: Output › Movement only
icon: Output
keywords: VRChat OSC VMC selfie expression face facial tracking VRCFT
related: 34-vr-face, 33-trackers, 09-output
---
# Send movement to VRChat and other apps

Send only the movement instead of the picture. You can move your VRChat avatar's arms and face with a webcam.

## Move your VRChat avatar {#osc}

1. In VRChat, open the Action Menu and turn on Options → OSC → Enabled.
2. In the Avatar Live hotbar, open {icon:Output} Output. Under “Movement only” near the bottom, turn on the switch for “VRChat OSC”.
3. Click “VRChat OSC” to open its settings and choose what to send.

    ![Movement only](img/g-110.png#3x4)

| Item | When on |
|---|---|
| “Use with Selfie Expression” | Sends your upper body, head, and hips so they don't clash with VRChat's Selfie Expression. |
| “Face expressions” | Sends your expressions. |
| “VRCFaceTracking (FT/v2)” | Moves the expressions of avatars made for face tracking. |
| “Fast updates (60 Hz)” | Sends more smoothly. |

Leave the address `127.0.0.1` and port `9000` as they are. Change the address only if VRChat is on another PC, and enter that PC's address.

## Send to other apps {#vmc}

For an app that receives VMC, turn on the switch for “VMC output”. Then click its name and enter the “Port” shown in the receiving app. The default is `39540`. To send expressions too, keep “Shape keys” on.

## If something goes wrong {#trouble}

- A message says VRChat is using the port: Turn off “OSC input” in Avatar Live, or change its port to `9002`.
- The avatar doesn't move: Check that OSC is on in VRChat, and that the avatar has face tracking.
- “Choose another port to avoid receiving yourself.”: Use different ports for receiving and sending.
