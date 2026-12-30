---
where: Motion
icon: Motion
keywords: arm hand head neck upper body shaking twisting mirror left right breathing distance calibration hands lost
related: 30-webcam, 37-desk-and-held, 33-trackers
---
# Tune body and hand movement

Set how your head, upper body, and arms move, and choose the pose for when your hands can't be seen.

## Choose which parts follow you {#parts}

Open {icon:Motion} Motion in the hotbar to find “Tracking control”.

- “Mirror”: When on, the avatar moves like your reflection. When off, it moves like a person facing you.
- “Arms”, “Hands”, “Fingers”: Parts you turn off don't follow the camera.
- “Neat hand shapes”: Tidies up hearts, peace signs, and pressed palms.

## Head {#head}

Choose how far the head moves under “Head motion”. If the head shakes, change “Response” to “Smooth”. If it lags behind, change it to “Low latency”.

If your head goes too far, open “Head motion limits”, turn it on, and narrow the range with the sliders. If your head leans to one side, click “Recenter head & springs” there. “Head idle motion” moves the head a little when you aren't being tracked.

## Body {#body}

- “Body follow”: Choose how and which way the upper body moves with your head.
- “Natural body motion”: The avatar moves a little even when you're still.
- “Breathing”: The motion of breathing.

## Reach forward with your hands {#arms}

With one camera, it's hard to tell how far forward your hand is. Measure it once, and your arms look much more natural.

1. Under “Webcam arm”, click “Calibrate distance”.
2. Hold one hand beside your ear with the palm facing the camera.
3. Stretch that hand forward as the guide shows.

    ![Calibrating distance](video/g-062.mp4)

If your arms look short or long, adjust “Side scale”, “Height scale”, and “Depth scale”. To set “Depth scale” yourself, turn off “Fit forward reach” first.

## Reduce shaking {#hands}

Raise “Steadiness” in “Tracking sources” in {icon:Input} Devices. If you raise it too much, quick gestures follow late.

## When your hands are lost {#lost}

Choose what happens when your hands leave the camera.

1. Open “When the hands are lost”.
2. Choose one under “Mode”.

| Choose | What the hands do |
|---|---|
| “Desk” | Use a keyboard and mouse on a desk. This is the default. |
| “Arms down” | The arms hang naturally. |
| “Hold pose” | Stop in the last pose. |
| “Animation” | Follow the avatar's original animation. |
| Gamepad, wheel, microphone, and more {pro} | [Hold an object](37-desk-and-held.md#held). |
| “My pose” | Takes the pose you set yourself. |

If the hands keep changing pose, raise “Wait”.

### Set your own pose {#my-rest}

1. Under “Mode”, choose “My pose”.
2. Put your hands where you want them, and click “Save the current pose as my pose” under “Hand default pose”.

### Rest when you lower your hands {#lowered}

If your avatar's hands keep moving because the camera can partly see yours, turn on “Lowered hands rest too”. When a hand goes below “Lowered from”, it takes the resting pose.

## If something goes wrong {#trouble}

- You raise your left hand and the right one goes up: Switch “Mirror”.
- The arms twist: Do “Calibrate distance” again. If they still twist, change “Mode” to “Legacy” and compare.
- The hands go through the body: Turn on “Keep in front”.
