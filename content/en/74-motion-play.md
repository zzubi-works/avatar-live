---
where: Scene › Posing › Motion Player
icon: Sequencer
edition: pro
keywords: dance playback stream hotkey export anim fbx bvh vrma vmd usd video PNG transparent
related: 72-motion-start, 68-several-avatars, 81-record
---
# Play and export motions

Play the dances you made on stream, and export them as videos or files for other programs.

## Dance on stream {#play}

1. Save in the Motion Sequencer and leave it.
2. In the hotbar, open {icon:Studio} Scene and click “Motion Player” under “Posing”.
3. Choose a saved sequence.
4. Click play.

    ![Avatars dancing together](video/g-208.mp4)

With several avatars, choose an “Avatar” for each role. They all move in time together.

- “Live face”: The dance plays as it is while the face follows you.
- “Camera track”: The camera you made moves too.
- “Saved places”: Dances where they stood when you made it.
- “Use its room”: Opens the room used when you made it.

## Play with one button {#hotkey}

Add it to the hotbar, or set “Play sequence” in [hotkeys](91-hotkeys.md). To dance when a donation comes in, use Play motion sequence in the [Node editor](09-node-editor.md).

## Keep your avatar moving all stream {#layers}

Change what your avatar does when idle, and layer other motions on top.

1. In the hotbar, open {icon:Broadcast} Broadcast, and open “Animation layers” under “Interactions”.
2. In “Idle animation”, choose a motion to play all the time. If it's empty, first choose a folder in the [pose library](71-pose-library.md#open).
3. Click “Add layer”, and choose the motion to layer and the parts it moves.
4. Type a name in “Animation profile” and save.

## Export to a file {#export}

1. Click “Export” at the top right of the Motion Sequencer.
2. Choose “Motion”, then an avatar and a format.
3. Click “Export”.

| Format | Where it's used |
|---|---|
| `.anim` | Unity |
| `.fbx` | Blender, Maya, Unity |
| `.bvh` | Programs that use only the body. Expressions are left out. |
| `.vrma` | Apps that use VRM |
| `.vmd` | MMD. Cameras and lights are saved separately. |
| `.usda` | Blender, Maya, Houdini |

## Make a video {#video}

Choose “Video” under “Export”. Set the size and frame rate to get a video with the music included. Turn on “Clear background” to get a MOV file you can place over another video.

It draws one frame at a time rather than recording live like a stream, so it doesn't stutter even on a slow PC.

## If something goes wrong {#trouble}

- You can't click “Motion Player”: Close the Motion Sequencer first.
- Some expressions don't show: The expressions were made with another avatar. Missing shape keys are skipped.
- Bones don't match in another program: When exporting `.fbx`, try changing “Keep original bone names”.
