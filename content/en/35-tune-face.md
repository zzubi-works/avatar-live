---
where: Motion › Face
icon: Motion
keywords: adjust expression eye blink wink gaze mouth size sensitivity calibration tongue cheeks
related: 30-webcam, 32-iphone, 23-my-expressions
---
# Tune expressions and gaze

Fit the size of expressions, blinking, and eye movement to your own face.

## Set it up automatically {#auto}

If this is your first time, start here. It takes about a minute.

1. Turn on the webcam and open {icon:Motion} Motion in the hotbar.
2. Click “Automatic face setup”.
3. Copy the face shown on screen and click “Capture”. If one is hard to do, click “Skip”.

    ![Automatic face setup](img/g-059.png)

4. When you're done, click “Apply”.

## Size of expressions {#style}

Choose one under “Face style”. “Expressive” makes big expressions and “Smooth” keeps them calm. With “Custom”, you set strength and smoothness with sliders.

![Natural](img/g-060.png) ![Expressive](img/g-061.png)

## Fine-tune each part {#adjust}

1. Under “Face adjustment”, turn on “Adjust the face values”.
2. Choose eyes, brows, mouth, or cheeks and nose, and click the line you want to change.
3. If it moves too little, raise “Sensitivity”. If it shakes, raise “Smoothing”.

To set one eye differently, turn off “Edit left and right together”.

If raising a value isn't enough, try changing these.

- “Camera face tuning”: The standard the camera uses to read closed eyes and an open mouth. Adjust it when your eyes don't close all the way even though you shut them, or your mouth doesn't open enough.
- “Shape key limits”: Sets a limit where an expression grows too large and squashes the face.

## Eyes and blinking {#eyes}

| What you want to do | What to change |
|---|---|
| Wink | Set the “Blink” mode to “Smart” |
| Always blink both eyes together | Set the “Blink” mode to “Synchronized” |
| When the eyes don't close all the way | Raise the “Blink” strength |
| Always look at the camera | Under “Looks at”, choose “Look at a target” and pick a camera |
| How far the pupils move | Horizontal and vertical under “Eye movement” |

Turn on “Screen gaze” under “Look-at target”, and your avatar looks where you look on the screen. After you turn it on, look at the dots on the screen one by one to set it up. It's an experimental feature, so it may not be accurate, and it's off each time you start the app.

## Tongue and cheeks {#tongue}

Under “Mouth · tongue · cheeks”, turn on sticking out your tongue and puffing your cheeks. The camera can read them, or they can show while you hold a key. Your avatar needs to have those expressions.

## When your face is lost {#lost}

Set how your avatar looks when you turn your head and your face can't be seen under “When the face is lost”. It holds the last expression for a moment and then goes back to a neutral face.

## When expressions don't show {#missing}

- Nothing moves at all: Check that “Face tracking” is on, and that the face in “Tracking sources” is set to your device.
- Only a few don't move: Under “Face compatibility”, check that those parts are linked to the avatar. You can move them one at a time with “Test face movements”.
- The avatar has no face tracking expressions: Turn on [“Auto facial”](23-my-expressions.md#generate).
- The mouth doesn't close: Look straight ahead and run “Automatic face setup” again.
