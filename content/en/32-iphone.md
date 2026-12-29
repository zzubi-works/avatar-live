---
where: Devices › Tracking sources
icon: Input
keywords: iPhone iPad Face ID iFacialMocap FaceMotion3D ARKit perfect sync VTube Studio MeowFace Android
related: 30-webcam, 35-tune-face, 31-microphone
---
# Move the face with an iPhone

The iPhone's front camera reads your expressions in finer detail. You can use the iPhone for your face and a webcam for your hands.

## Connect {#connect}

Your iPhone needs the iFacialMocap or FaceMotion3D app. These apps are made by other companies, not Avatar Live.

1. Connect your iPhone and PC to the same Wi-Fi.
2. In the hotbar, open {icon:Input} Devices and open “Tracking sources”.
3. Under “Face engine”, choose the app you use.

    ![Choosing an iPhone app under Face engine](img/g-054.png#3x4)

4. Enter this PC's address, shown just below, in the destination address box of the iPhone app.
5. Click “Test connection”.
6. When the face starts moving, look straight ahead for about 3 seconds. It lines up by itself. If it's off, click “Recenter”.

If you turn on “Webcam takes over if it drops”, the webcam moves the face while the iPhone is disconnected.

## Use VTube Studio or MeowFace {#vtube-studio}

1. In the “Devices” window, click “External tracking” and turn on “VTube Studio / MeowFace”.
2. Enter the address shown in the phone app in “Phone IP”.
3. Look straight ahead and click “Recenter head”.

## If something goes wrong {#trouble}

- The phone says connected but nothing moves: If you see “Allow in firewall”, click it. If Windows asks, click “Yes”.
- “Waiting for the phone…” stays on screen: Check that both devices are on the same Wi-Fi, and that the address you entered on the phone is correct.
- A message says the port is in use: Close other programs that receive from the same app.
- Left and right, or up and down, are reversed: Turn on the flip for that direction under “Advanced”.
