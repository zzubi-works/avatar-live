---
where: Output › Movement only
icon: Output
keywords: VRChat OSC VMC face facial tracking VRCFT
related: 34-vr-face, 33-trackers, 09-output
---
# Send movement to VRChat and other apps

Send only the movement instead of the picture. You can move the face of a VRChat avatar made for face tracking with a webcam.

## Move your VRChat avatar's face {#osc}

1. In VRChat, open the Action Menu and turn on Options → OSC → Enabled.
2. In Avatar Live, open the same avatar that you use in VRChat. It must be an avatar made for face tracking.
3. In the hotbar, open {icon:Output} Output. Under “Movement only” near the bottom, turn on the switch for “VRChat OSC”. Your expressions are sent right away.

    ![Movement only](img/g-110.png#3x4)

Click “VRChat OSC” to see “Address”, “Port”, and “Fast updates (60 Hz)”. Keep “Fast updates (60 Hz)” on for smoother expressions. Leave the address `127.0.0.1` and port `9000` as they are. Change the address only if VRChat is on another PC, and enter that PC's address.

## Send to other apps {#vmc}

For an app that receives VMC, turn on the switch for “VMC output”. Then click its name and enter the “Port” shown in the receiving app. The default is `39540`. To send expressions too, keep “Shape keys” on.

## If something goes wrong {#trouble}

- A message says VRChat is using the port: Turn off “OSC input” in Avatar Live, or change its port to `9002`.
- The face doesn't move: First, check that the avatar's face moves in Avatar Live. Then check that OSC is on in VRChat, and that you use the same avatar in VRChat and Avatar Live.
- “Nothing is sent: this avatar has no face tracking values.”: Open an avatar made for face tracking.
- “Choose another port to avoid receiving yourself.”: Use different ports for receiving and sending.
