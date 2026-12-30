---
where: Motion Sequencer
icon: Sequencer
edition: pro
keywords: key curve graph easing layer clip cut foot sliding lip sync camera work contact hold hands shortcuts record
related: 72-motion-start, 74-motion-play, 70-pose
---
# Polish your motion

Make movements smooth, stop feet from sliding, and add cameras and expressions.

To see a row for each part of the body, click “Advanced” at the top right.

## Move keys {#keys}

| To do this | Do this |
|---|---|
| Change the time | Drag a key left or right |
| Select several | Drag a box from an empty spot |
| Copy, paste | [[Ctrl+C]], [[Ctrl+V]] |
| Paste with left and right swapped | [[Ctrl+Shift+V]] |
| Stretch or shrink the spacing | Press [[S]] once, then move the mouse |
| Delete | [[Delete]] |
| Zoom the timeline | Hold [[Ctrl]] and roll the wheel |

### Repeat one part {#loop}

Turn on loop in the play bar, and drag both ends of the loop range on the ruler above the timeline to repeat only that part. Press [[M]] to put a marker at a time you want to remember. Drag a marker to move it, and hold [[Alt]] and click to delete it.

## Make it move smoothly {#curves}

1. Select a key.
2. Under “To the next key” in “Properties”, choose “Smooth” or “Spring”.
3. To change it in more detail, switch the timeline to “Curves” and drag the handles.

    ![Editing curves](video/g-205.mp4)

If the movement shakes, select all the keys and reduce the shaking with “Tidy the picked keys”.

## Cut and join motions {#clips}

A loaded motion appears as a bar. This is called a clip.

- Drag an end to shorten it, or drag the middle to move it.
- Press [[Ctrl+K]] to split it in two at the current time.
- Overlap two clips to blend smoothly between them.
- To fix only one part, right-click the clip and convert it to keys.

## Stop feet from sliding {#feet}

1. Click the avatar's row.
2. Under “Feet and floor” in “Properties”, click “Fix sliding feet”.

    ![Before and after the fix](video/g-206.mp4)

If feet sink into the floor, turn on “Keep feet above the floor”. To keep a hand or foot in place while the body moves, turn on “Stays in place” under that bone's “Property”.

## Music and mouth shapes {#sound}

1. Choose sound under “Add” on the timeline and open a music file.
2. To match the beat, find the beats in the sound's “Properties”. Keys snap to the beats.
3. To move the mouth, click “Make the mouth speak it” under “Speech” in the face row.

A file with only the voice works better than a song mixed with backing music.

## Add expressions {#face}

Choose face expressions under “Add”, and click an expression at the time you want. To change the eyes and mouth separately, open “Details”.

## Add a camera {#camera}

1. Choose a camera under “Add”.
2. Turn the view to the framing you want and add a key. Move to another time and add one again, and the camera moves between them.

![A dance with a moving camera](video/g-207.mp4)

You can also load an MMD camera `.vmd` file.

To use several cameras, click “Add a camera” under the camera's “Property”. Go to the time where you want to change, and click “Cut to this camera here” to switch the view. Turn on “Follow someone” and the camera turns to follow your avatar.

## Move lights and props {#lights}

Choose a light or prop under “Add” to change its brightness, color, or place over time. Light tracks need {pro}.

To keep the room as well, turn on “Save the room too” when you save.

## Check as you edit {#compare}

“Compare original” is the eye icon in the tools on the left. For the other two, click the gear below it.

- “Poses before and after”: The poses before and after show faintly at the same time.
- “The bone's path”: A line shows where a hand or foot travels. Select a bone to see it. Drag a large dot on the line to change the key.
- “Compare original”: Compares with the motion as it was before your changes.

To show a picture or video to copy from, use “Reference picture or video” under “Add”. It doesn't appear in your stream or saved videos.

## Hold hands and hold things {#contact}

With two avatars, choose holding hands or a hug from contacts under “Add”. Set where they touch and when it starts and ends, and the hands stay together. Use this to make them hold a prop too.

## Record your own movement {#record}

Choose “Record face and body” under “Add” and click “Record new take”. What you do in front of the camera is kept as is, and you can turn it into keys and polish it.

## Shortcuts {#shortcuts}

| Keys | What it does |
|---|---|
| [[Space]] / [[Shift+Space]] | Play and pause, play backward |
| [[←]] [[→]] | One frame at a time |
| [[↑]] [[↓]] | Next key, previous key |
| [[I]] / [[Shift+I]] | Key on what's selected, key on the whole body |
| [[Q]] [[W]] [[E]] [[R]] | Select, move, rotate, scale |
| [[G]] / [[S]] | Move keys, stretch keys |
| [[Ctrl+K]] | Cut a clip |
| [[M]] | Marker |
| [[F]] / [[Shift+F]] | View selected keys, view full body |
| [[Home]] | View the whole time |
| [[T]] / [[N]] | Left panel, right panel |

With nothing selected, open “Shortcuts” at the bottom of “Properties” to see and change them all.

## If something goes wrong {#trouble}

- It says no planted foot was found: Raise the speed or height under “Feet and floor”.
- Keys snap to odd places: Hold [[Shift]] while dragging to stop snapping.
- The camera doesn't move: Click the camera's row and check that “Follow the keys in playback” is on under “Properties”.
