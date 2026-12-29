---
where: Devices › Tracking sources
icon: Input
keywords: VRCFT VRCFaceTracking Quest Pro Vive facial tracker headset face expressions
related: 33-trackers, 47-send-motion, 35-tune-face
---
# Move the face with a VR headset

Move your avatar's expressions with a VR headset that tracks your face. Use this when you stream VR games. This feature is still experimental.

## Connect {#connect}

You need VRCFaceTracking. It's a free program made by others, and you can get it on Steam.

1. Close VRChat. If it's running, VRChat takes the face data.
2. Open VRCFaceTracking and check that there's a module for your headset.
3. In the hotbar, open {icon:Input} Devices, and under “Face engine” in “Tracking sources”, choose “VRCFT”. It has “VR headset (experimental)” beside it.

    ![Choosing VRCFT under Face engine](img/g-058.png#3x4)

4. For your head and hands, choose [SteamVR](33-trackers.md#steamvr).
5. Look straight ahead and click “Recenter”.

## If something goes wrong {#trouble}

- Nothing arrives even after closing VRChat: Close VRCFaceTracking and open it again.
- A message says port 9000 is in use: Turn off “OSC input” in Avatar Live, or change its port.
- A message says there's no face: In VRCFaceTracking, check that the headset is connected.
