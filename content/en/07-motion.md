# Motion

Control how strongly and smoothly your expressions and movements map onto your avatar. Settings are saved per avatar.

## Face

![Face tracking and expression sensitivity controls](img/guide-motion-face.png)

| Setting | What it changes |
|---|---|
| Face tracking | Turns facial expression tracking on or off. |
| Mirror | Flips left and right movement like a mirror. |
| Gestures → expressions | Triggers avatar expressions bound to hand gestures. |
| Expression sensitivity | Higher values amplify subtle expressions; lower values keep them understated. |
| Smoothness | Higher values reduce jitter; lower values make expressions react faster. |

### Automatic Face Setup

![Automatic face setup calibration guide](img/guide-face-calibration.png)

1. Click Automatic face setup.
2. Follow the on-screen prompts to look straight ahead and make each expression.
3. Click Measure and continue through each step.
4. Click Apply when finished.

### Face Adjustment

![Face adjustment controls for eyes, eyebrows, mouth, and cheeks](img/guide-face-adjust.png)

- Eyes, eyebrows, mouth, cheeks: Fine-tune how strongly each facial region responds.
- Edit left and right together: Applies changes symmetrically to both sides.
- Smoothing: Dampens small facial micro-jitter. Setting it too high adds noticeable lag.

### If Expressions Do Not Appear

Avatar Live can only animate expressions that exist on the avatar model. If the avatar includes VRCFaceTracking setups or ARKit shape keys, Avatar Live uses them automatically. Raising sensitivity cannot create expressions that the model does not have.

## Eyes and Gaze

![Blink and eye gaze settings](img/guide-motion-eyes.png)

| Setting | Result |
|---|---|
| Separate blinking | Closes the left and right eyes independently so you can wink. |
| Synced blinking | Closes both eyes together. |
| Blink automatically | Blinks at natural intervals even without eye tracking input. |
| Eye gaze tracking | Follows the direction your eyes are looking. |
| Face camera | Directs the avatar's eyes toward the camera. |
| Look-at target | Picks what the eyes follow, such as the camera or another avatar. |

Head tracking, facial tracking, and Face camera are controlled independently, so your eyes can look at the camera even when your head is locked in a pose.

## Mouth and Expressions

![Microphone lip sync and mouth settings](img/guide-motion-mouth.png)

- Mouth: Displays how wide your voice opens the mouth and which vowel shape is currently active.
- Auto level: Automatically learns your room's noise floor and speaking volume to scale mouth opening. When on, it displays the learned noise floor and voice peak in dB.
- Sensitivity: Appears when Auto level is off. Ranges from 0% to 100% (higher is more sensitive: 100% responds to whispers, while 0% responds only to loud voices). Hover for a tooltip showing the opening threshold in dB.
- What moves the mouth: Shows which source currently drives the mouth. Change it in [Devices](06-devices.md) › Tracking sources under Mouth.
- Mic → face: Controls whether voice also drives face-tracking mouth shapes. Auto sends voice only when face tracking is driving the avatar's mouth. Shown only when the microphone drives the mouth.
- Voice calibration: Pronounce the prompted vowels to tune lip sync to your voice.
- Tongue · cheek puff (experimental): Trigger these expressions with a button or hotkey. Shown only when the model includes the needed expressions; click the `×` (Clear the key) button beside an assigned key to clear it.

### Automatic Expressions

![Automatic expressions mapping](img/guide-auto-expression.png)

Turn this on under Motion → Automatic expressions. Link expressions you saved in My expressions to detected expressions such as smile, surprise, or wink so they trigger automatically when you make those faces.

## Head

![Head and body motion settings](img/guide-motion-body.png)

| Setting | What it changes |
|---|---|
| Head motion | Picks the overall range of head movement: small, natural, or large. |
| Response | Choose `Low latency`, `Balanced`, or `Smooth`. Low latency reduces smoothing for snappier response; Smooth increases smoothing for steadier motion. Default is Balanced. |

## Body

| Setting | What it changes |
|---|---|
| Body follow | Turns the upper body naturally when your head turns. |
| Natural motion | Adds subtle idle movement even when you sit still. |
| Breathing | Gently rises and falls the shoulders and chest with breathing. Even while tracking or holding a pose, hands stay anchored while breathing remains visible. |
| Upper body · full body | Applies body motion received from your tracking device. |

## Hands

![Arm, hand tracking, and desk motion controls](img/guide-motion-hands.png)

| Setting | What it changes |
|---|---|
| Arm and hand smoothness | Higher values reduce jitter, while fast gestures follow with slightly more delay. |
| Dynamic | Uses arm solving that reflects how far your hands reach forward or back. |
| Legacy | Uses the classic arm-solving method so you can compare the two. |
| Estimate depth | Estimates forward/backward hand distance from a webcam. Experimental — turn it off if your arms twist. |
| Hand return speed | Controls how quickly the hands return to their resting pose when out of view. |

## Desk

When your hands are out of the webcam's view, the avatar's hands animate in response to your keyboard and mouse activity.

- Hand default pose: Adjusts desk height, hand spacing, and wrist angle.
- Keyboard response: Controls how much the hands and fingers move when you type.
- Mouse response: Controls how far the hand follows your mouse movement.
- Raising your hands back into view seamlessly returns to live hand tracking.

## Held Controller Poses (Pro)

Have your avatar hold a game controller, racing wheel, arcade stick, flight stick, pen tablet, or rhythm controller, with fingers and hardware parts animating live from controllers connected to your PC. Pick a controller under Motion → Hands → When hand tracking is lost, and the Hand default pose card directly above switches to that controller's settings.

![Held controller pose settings with Game controller selected](img/guide-held-pose.png)

| Category | Supported types (10 total) | Dedicated controls |
|---|---|---|
| Game controller | Xbox style · PlayStation style | Button layout, Thumb on the stick (left and right independently) |
| Racing wheel | Racing wheel | Rotation range (`270°` · `540°` · `900°`), automatic hand-over-hand repositioning on wide turns |
| Arcade controller | Lever · Buttons (leverless) | Movement input style, Lever side (left or right) |
| Flight stick | Flight stick (optional throttle) | Stick hand (left or right), Throttle toggle, size, and position |
| Pen tablet | Pen tablet · Display tablet | Pen hand, tablet type, Other hand (`On the keyboard` · `Tablet edge`), pen size |
| Rhythm controller | Keys + turntable · Knobs + buttons | Layout style, Turntable side (left or right) |

### Adjusting Size, Position, and Hand Shape

- Position and size: Height, distance from body, left/right offset, size (shown in approximate cm), tilt, yaw, roll, wrist angle, and finger curl are saved separately for each controller type.
- Prop visibility and live input: Toggle prop visibility, Finger motion, and React to a controller on this PC to mirror real gamepad, wheel, stick, pen, and mouse input.
- Thumb on the stick (Game controller): Adjust Thumb forward / back, Thumb left / right, and Lift / press independently for left and right hands, or click Back to automatic to reset.
- Fine-tune the hand shape (posing mode): Click Fine-tune the hand shape (posing mode) to tweak hand and finger angles plus elbow orientation (`Alt + drag`) while holding the controller, then save. Saved tweaks can be reset all at once or separately for hands, fingers, elbows, or thumbs.
- Seated pose adaptation: When the avatar is seated, the controller and hands lift naturally above the lap so they do not clip through the thighs.
