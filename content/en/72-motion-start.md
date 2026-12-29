---
where: Scene › Posing › Motion Sequencer
icon: Sequencer
edition: pro
keywords: animation timeline keyframe dance vmd MMD fbx bvh motion editing
related: 73-motion-edit, 74-motion-play, 71-pose-library
---
# Start making dances and motions

In the Motion Sequencer, load dance files and string your own poses together over time.

## Open it {#open}

In the hotbar, open {icon:Studio} Scene and click “Motion Sequencer” under “Posing”. To leave, click “Back” at the top left.

To work while watching the app's screen, click “Move out of the app” at the top right. The sequencer comes out as its own window that you can put on another monitor. Click “Move back into the app” to return it.

## Get to know the screen {#parts}

![The Motion Sequencer](img/g-203.png)

| Area | What you do there |
|---|---|
| “Library” on the left | Choose motion files, poses, and avatars. |
| Center | Watch your avatar and drag dots to change the pose. |
| “Properties” on the right | Change the values of what you selected. |
| Timeline at the bottom | Place what moves and when. |

At first, keep it on “Simple” at the top right. Each avatar shows as a single row, which is easier.

## Load a dance {#import}

1. In “Library”, click “Choose a motion folder” and pick the folder with your dance files.
2. Double-click a motion. It goes onto the timeline.
3. Press [[Space]] to watch it.

    ![Loading a dance and playing it](video/g-204.mp4)

It reads `.anim`, `.vrma`, `.bvh`, `.fbx`, `.vmd`, and `.vpd` files. You can add an MMD dance `.vmd` as it is.

## Make one from scratch {#new}

1. Click the file name at the top and choose “New sequence”.
2. Click the dot on a hand on screen and move it.
3. Press [[Shift+I]]. The current pose is kept at this time.
4. Click the ruler on the timeline to go 1 second ahead.
5. Change the pose and press [[Shift+I]] again.
6. Press [[Space]] to see the movement between the two poses.

A pose kept this way is called a key. Turn on “Auto key” to keep one each time you move something.

## Save {#save}

Press [[Ctrl+S]]. If the app closed before you saved, choose Recover from the file name menu next time.

## If something goes wrong {#trouble}

- You add a motion but nothing moves: Check that the avatar's row on the timeline isn't turned off or locked.
- Arms pass into the body: The motion was made for a different body shape. Click the clip and adjust the arm angle in the import settings under “Properties”.
- Avatars that aren't human-shaped can't be used.
