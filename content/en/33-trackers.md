---
where: Devices
icon: Input
keywords: SteamVR Vive tracker Quest Index full body FBT VMC mocap motion capture mocopi Rokoko Xsens OptiTrack Leap Motion Ultraleap gloves
related: 34-vr-face, 36-tune-body, 47-send-motion
---
# Connect trackers and motion capture

Move your whole body with VR gear, body trackers, or motion capture equipment.

## VR gear and trackers (SteamVR) {#steamvr}

1. Open SteamVR and check that your headset, controllers, and trackers all appear.
2. In the hotbar, open {icon:Input} Devices and turn on “SteamVR”.
3. Under “Worn on the body”, click “Use suggested devices”. If a device is assigned to the wrong place, choose it for each part yourself.

    ![Worn on the body](img/g-055.png#3x4)

4. Click “Calibrate” for “Calibrate in a T-pose”, and within 5 seconds, stretch your arms straight out to the sides.

    ![Calibrating in a T-pose](video/g-056.mp4)

5. In “Tracking sources”, set the parts you want to move to SteamVR.

One device each for your head and both hands is enough. If you have no trackers on your feet, open “Options” in “SteamVR” and set “Body height” to your own height. To check that your arms are straight, turn on “Calibration guide”.

If you have a device that reads your fingers, such as Index controllers, turn on “Finger tracking” in the same place, then turn the “SteamVR” switch off and on. This is experimental.

## Other motion capture apps (VMC) {#vmc}

You can receive from any app that sends VMC. We have confirmed that ReboCap, HTC VIVE Tracker, and Tundra Tracker work.

1. In the sending app, enter this PC's address and port `39539`. On the same PC, the address is `127.0.0.1`.
2. In the “Devices” window, open “External tracking” and turn on “VMC input”.

    ![VMC input](img/g-057.png#3x4)

3. In “Tracking sources”, set the parts you want to move to VMC.
4. Look straight ahead and click “Align”. If the arms are off, stand in a T-pose and click “T-pose”.

## Receive from several devices {#vmc-more}

Use this to receive from more than two apps, for example trackers for your body and gloves for your fingers.

1. Under “Additional VMC receivers” in “External tracking”, click “Add receiver”.
2. Set a name and port. Each receiver needs a different port.
3. Turn on the parts to receive, and choose the avatar to move.

If two places send the same part, the one with the higher “Priority” wins. Add MOVIN TRACIN in one step with “Add MOVIN TRACIN”.

## Receive directly from motion capture gear {#mocap}

mocopi, Rokoko, OptiTrack (NatNet), and Xsens MVN connect without going through another app.

1. In the device's own program, set it to send to this PC.
2. In the “Devices” window, open “Pro mocap” and turn on your device. The port must match the one on the device side.
3. Turn on “Drive the main avatar”.
4. Stand in a T-pose and click “Capture T-pose”.

## Hand tracker (Ultraleap) {#ultraleap}

In “Tracking sources”, set the arms, hands, or fingers to Ultraleap, and its settings appear below. Choose “Device mounting”, hold both hands over your keyboard with palms down, then click “Calibrate”.

## If something goes wrong {#trouble}

- Data is coming in but nothing moves: In “Tracking sources”, check that the part is set to that device.
- Data from another device doesn't arrive: Turn on “Local network”, and if you see “Allow in firewall”, click it.
- The body is twisted: Calibrate again in a T-pose.
- You see “Start SteamVR?”: SteamVR isn't running. Start it and the app continues.
