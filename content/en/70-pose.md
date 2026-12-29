---
where: Scene › Posing
icon: Studio
edition: pro
keywords: pose posing bone IK hand shape finger heart peace sign eye gaze anim
related: 71-pose-library, 05-avatar-menu, 80-take-photo
---
# Make a pose

Drag your avatar's hands and feet into the pose you want, save it, and call it up in one click.

## Make your first pose {#make}

1. In the hotbar, open {icon:Studio} Scene and turn on “Posing mode” under “Posing”. Dots appear on your avatar and “Pose tools” opens.
2. Under “Pose” in “Pose tools”, click a pose close to what you want. With “Apply to”, you can also choose to apply it only to parts such as the upper body or arms.
3. Drag the dot on a hand or foot to move it. The arm or leg follows.
4. Click “Done” at the top of the screen. It appears in “Saved poses”.

    ![Making a pose by dragging a hand](video/g-200.mp4)

To stop, click “Discard”. If you discarded by mistake, press [[Ctrl+Z]] right away.

## Work with the dots {#points}

| To do this | Do this |
|---|---|
| Move an arm or leg | Drag the dot on a hand or foot |
| Move the whole body | Drag the dot on the hips |
| Rotate | Click a dot and drag the rings |
| Direct an elbow or knee | Hold [[Alt]] and drag a hand or foot |
| Select several | Hold [[Ctrl]] and click |
| Turn the camera | Drag with the right button |
| Undo | [[Ctrl+Z]] |

Blue dots are parts that are following your webcam right now, so you can't select them.

## Shape the hands {#hands}

1. Open “Hands” in “Pose tools”.
2. Choose the right hand, both hands, or the left hand.
3. Under “Hand on body”, click where to put the hand, such as a cheek, a heart, or a salute.
4. Choose a finger shape under “Hand shape”. You can also bend each finger separately.

    ![Hand on body and hand shape](img/g-201.png)

## Look at the camera {#gaze}

Under “Eyes” in “Pose”, turn on “Face camera”. Choose whether only the eyes look or the head turns too.

## Left, right, and floor {#mirror}

Use the bar at the top of the screen.

- “Symmetry”: Moving one side moves the other side too.
- “Left / right”: Flips the pose, or copies one side to the other.
- “Feet on floor”: Puts floating feet on the floor.

To keep a foot or hand in place and move only the body, turn on “Hold in place” under “Joints”.

## Use saved poses {#use}

Click a pose in “Saved poses” or under “Poses” in the {icon:Menu} Menu to strike it. Right-click it to add it to the hotbar, set a hotkey, or use it as your everyday pose.

To change a pose, right-click it and click “Edit pose”. Click “Use when tracking is lost” to have your avatar take this pose when the camera loses you.

Load several `.anim` poses you have at once with “Add pose”. When you have many, make a new folder and drag them into it.

To move only your face and hands while holding a pose, [allow tracking](05-avatar-menu.md#pose-tracking).

## If something goes wrong {#trouble}

- You can't select a dot: If it's blue, turn off that part in [tracking](36-tune-body.md#parts).
- A joint won't turn any farther: Turn off “Joint limits” under “Joints”.
- There are no dots on the fingers: Turn on “Show finger bones” under “Posing”.
