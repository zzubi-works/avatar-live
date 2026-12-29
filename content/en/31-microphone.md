---
where: Devices › Microphone
icon: Input
keywords: lip sync mouth voice noise gate background noise keyboard sound mic
related: 30-webcam, 35-tune-face, 32-iphone
---
# Move the mouth with your voice

Your avatar's mouth moves as you speak. You don't need a webcam, and using both makes the mouth shapes clearer.

## Turn on the microphone {#connect}

1. In the hotbar, open {icon:Input} Devices.
2. Under “Microphone”, choose your microphone and turn on the switch.
3. Say something. If the “Input” bar moves, it works.

    ![The Microphone card](img/g-053.png#3x4)

## Keep noise from moving the mouth {#gate}

1. Check that “Noise gate” is on. While it is on, quiet sounds don't move the mouth.
2. Without speaking, click “Measure” for “Background noise”. It listens for 3 seconds.

If keyboard sounds still move the mouth, drag the line on the “Input” bar to the right. If the mouth doesn't open for a quiet voice, drag it to the left.

## Use your face and voice together {#mouth-source}

In the “Devices” window, under “Tracking sources”, choose “Mouth”.

| Choose | When the mouth moves |
|---|---|
| “Face + mic” | Uses both your face and your voice. This is the default. |
| Face | Follows only the mouth shape the camera sees. |
| “Microphone” | Moves only when you make a sound. |
| “Off” | Doesn't move. |

When you choose “Face + mic”, “Mixing” appears just below.

- “Mic when speaking”: Follows your voice while you speak, and your face when you're quiet.
- “Maximum”: Follows whichever opens the mouth wider.

When you move the face with an iPhone, turn on “Mic moves iPhone mouth” to use your voice too.

## How much the mouth moves {#level}

In the hotbar, open {icon:Motion} Motion and open “Mouth · tongue · cheeks”.

- “Auto level”: When on, it adjusts to the volume of your voice. When off, you set “Sensitivity” yourself.
- “Voice calibration”: Hold a vowel button while you make that sound, then click “Save voice profile” for more accurate mouth shapes.
- “Mic → face”: Sets whether your voice also moves the mouth shapes made for face tracking. Usually, leave it on automatic.

## If something goes wrong {#trouble}

- The bar doesn't move: Try another microphone, and check the microphone's mute button and the microphone permission in Windows Settings.
- The bar moves but the mouth stays still: Check that “Mouth” in “Tracking sources” isn't set to “Off”.
- The mouth moves when you're not speaking: Measure “Background noise” again.
