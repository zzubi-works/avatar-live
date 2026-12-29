---
where: Devices › Webcam
icon: Input
keywords: camera cam tracking face hands body full body recenter MediaPipe OpenSeeFace fps
related: 31-microphone, 35-tune-face, 36-tune-body
---
# Move with your webcam

One webcam moves your avatar's face, hands, and upper body. You don't need any other equipment.

## Turn on the webcam {#connect}

1. Click {icon:Input} Devices in the hotbar.
2. Under “Webcam”, click the name box, choose your webcam, and turn on the switch. After a moment, the avatar follows your movements.

    ![The Webcam card in the Devices window](img/g-050.png#3x4)

3. Look straight at the screen and click “Recenter”.

Place the camera at the top center of your monitor, and keep a bright light on your face. A bright window behind you makes your face dark and harder to read.

> 💡 If the avatar looks to the side after you shift in your seat, just click “Recenter” again.

## Move your hands and body too {#body}

Your hands are followed automatically when the camera can see them. To turn each part on or off, open “Tracking sources”.

| Item | What it does |
|---|---|
| “Finger joints” | Follows every finger joint. |
| “Steadiness” | A higher value means less shaking, but quick gestures follow a little later. |
| “Upper body gain” | Changes how much your upper body moves. |
| “Full body” | Moves the legs too when the camera can see your whole body. |
| “Torso follows” | Choose whether your upper body moves from your head alone, or also from the shoulders and hips the camera sees. |

Legs hidden behind a desk can't be read. Choose the pose for when your hands leave the camera in [When your hands are lost](36-tune-body.md#lost).

## Use a different device for each part {#sources}

You can mix devices, for example an iPhone for your face and a webcam for your hands.

1. In the “Devices” window, open “Tracking sources”.
2. Choose a device from the list for the part you want to change.

    ![Tracking sources](img/g-052.png#3x4)

Common combinations are in “Tracking templates”. Click “Apply” to change every part at once.

“Face engine” is how your face is read. We recommend the default, “Auto”. OpenSeeFace reads only your face, so your arms and hands don't move. The first time you choose it, about 126 MB is downloaded.

## Make it smoother or lighter {#quality}

Under “Webcam”, open “Tracking quality” and choose one.

| Choose | When |
|---|---|
| “Smooth” | Your PC has power to spare and you want the smoothest movement |
| “Balanced” | You play a game at the same time |
| “Eco” | Your PC is struggling |

If you have a 60 FPS camera, try raising “Tracking FPS” to 60. The avatar reacts faster. If your face looks small to the camera, raise “Camera resolution” under “Advanced”.

If expressions stutter, turn on “Face first” under “Advanced”. When your PC is busy, it reads your face before your hands and body. To read hands and body less often, lower “Hand updates” and “Body updates”.

If you move the face with an iPhone or other equipment, turn off “Webcam face tracking”. The webcam then reads only your hands and body.

## Share the webcam with other apps {#share}

While Avatar Live uses your webcam, you can use the same webcam in Discord or VRChat too.

1. Under “Webcam”, turn on “Share the webcam”.
2. If you see “Install the virtual camera…”, click it, and click “Yes” when Windows asks.
3. In the other app's camera list, choose Avatar Live Webcam.

> ⚠️ This camera shows you, not your avatar. To send your avatar, use the [virtual camera](43-virtual-camera.md).

## If something goes wrong {#trouble}

- The camera doesn't turn on: Check whether another app is using it. Also check the camera permission in Windows Settings.
- “This camera is not connected.” appears: Plug the webcam back in, or click the name box under “Webcam” and choose another camera. It doesn't switch to another camera by itself.
- It's on but nothing moves: In “Tracking sources”, check that the part is set to the webcam.
- Only the arms and hands don't move: If “Face engine” is OpenSeeFace, change it to “Auto”.
- Tracking keeps dropping: Brighten the room, and sit back a little so your face and hands fit in the picture.
- “Share the webcam” doesn't appear: Change “Face engine” to “Auto”.
