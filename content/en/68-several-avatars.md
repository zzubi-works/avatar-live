---
where: Scene › Avatar
icon: Studio
edition: pro
keywords: two avatars multiple duet friend together stand follow control
related: 09-session, 74-motion-play, 65-camera
---
# Stand several avatars together

Put two or more avatars on one screen. Move just one, or have them all follow you.

## Add more {#add}

1. In the hotbar, open {icon:Studio} Scene and open “Avatar”.
2. Choose an avatar in the “Library” and click “Add to this scene”. If you have it as a file, open it with “Add avatar”. It stands next to the others.
3. Click an avatar on screen and drag the arrows to place it.

    ![Avatars standing side by side](img/g-191.png)

## Choose who moves {#control}

Right-click the avatar you want to move and click “Take control”. That avatar follows your face and hands.

- “Everyone follows”: Every avatar moves just like you.
- “Lip sync”: When you talk, choose whether all mouths move, only the controlled avatar's, or none.

![Everyone follows](video/g-192.mp4)

Under “On hand-over”, choose what an avatar does after you move control to another one.

### Each avatar on its own {#each}

These appear when you open an avatar. You choose the first three under “Mode”.

| Choose | That avatar |
|---|---|
| “Hold” | Stops in its current pose. |
| “Rest” | Takes a resting pose. |
| “Own motion” | Plays the motion built into the avatar. |
| “Hide” | Disappears from the screen. |
| “Replace” | Changes to another avatar. |

### A different voice for each avatar {#voice}

Use this for a stream where two people talk. Open an avatar and, under “Lip sync input”, choose the sound that moves its mouth. It can be another microphone or the sound of a running app. After you choose, turn on “Listen”.

### Different equipment for each avatar {#source}

If a friend wearing trackers is next to you, set “Added avatars” to “Independent source” under “External tracking” in {icon:Input} Devices. Only that avatar follows the [motion received separately](33-trackers.md#vmc-more).

## Change clothes and expressions {#toggles}

Open an avatar and click “Avatar toggles”. You can change the clothes of avatars you don't control too.

## Hold hands {#touch}

Make scenes such as holding hands or leaning on a shoulder with the [Motion Sequencer](73-motion-edit.md#contact). To have them dance together, use the [Motion Player](74-motion-play.md).

## If something goes wrong {#trouble}

- It got slow: Each avatar adds more to draw. Click “Remove” on avatars you aren't using.
- A different avatar moves: Check which avatar shows “Controlled”.
