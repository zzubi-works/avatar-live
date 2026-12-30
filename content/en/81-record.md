---
where: Capture
icon: Photo
edition: pro
keywords: record video mp4 GIF animated APNG vertical Shorts Reels TikTok music lyrics karaoke camcorder
related: 80-take-photo, 84-edit-video, 74-motion-play
---
# Record videos and animations

Record your avatar directly, without OBS. You can make vertical videos and animated pictures too.

## Record {#record}

1. In the hotbar, open {icon:Photo} Capture and open “Studio recording”.
2. Choose the size and frame rate.
3. Click “Record”. Click it again to stop and save.

    ![Studio recording](img/g-222.png#3x4)

“Studio recording” captures only your avatar and room. To include your game too, use broadcast recording, described below.

## Record with your game {#broadcast}

Record the screen you made in [Broadcast studio](46-broadcast-studio.md) just as it is.

1. In Broadcast studio, choose a game or monitor and place your avatar.
2. In {icon:Output} Output, turn on the switch for “Record live”.
3. Turn off the switch to stop and save.

You can also record from “Broadcast recording” in {icon:Photo} Capture. For a sharper result, raise “Quality” under “Recording settings” there. Click “Capture shared screen” to save the same screen as a photo.

## Add sound {#sound}

Turn on your microphone and app sound under “Recording sound”. Set this before you record.

“App sound” here applies only to studio recordings. A recording of the broadcast screen includes Avatar Live's sound from the start. If you can't hear it, check whether Avatar Live is muted under “Sound details” in the [Broadcast studio](46-broadcast-studio.md#mixer).

## Record vertically {#vertical}

1. Turn on “Camera screen”.
2. Choose 9:16 as the ratio.
3. Under “Look”, choose a frame such as a phone or camcorder. It's optional.

    ![A vertical video](video/g-223.mp4#3x4)

### Lines for framing {#grid}

Choose “My view” under “Grid” in “Camera screen” to see lines that split the screen into thirds. Only you see them.

### Shoot like the real thing {#shoot}

Choose a camcorder or phone under “Look” to get “Shooting controls”.

- “REC look”: Shows a red dot and “Timecode” as if you were recording. You can click the numbers to type a start time. Start the actual recording separately.
- “Filter” and “Exposure”: Change the color and brightness of the screen.
- Zoom, “Flash”, and “Night mode”: Give the feel of handling a camera.

## Make an animation {#gif}

Choose GIF or APNG as the format in “Studio recording”. You can record up to 10 seconds. For a transparent background, APNG is better because its edges are clean.

## Make a song video {#music}

1. Under “Music”, click “Open audio…”.
2. Under “Lyrics”, open an `.lrc` file. If it has the same name as the music, it opens along with it.
3. To fill in color like karaoke, turn on “Karaoke highlight”.

    ![Lyrics on screen](video/g-224.mp4)

If the lyrics are late or early, adjust “Offset”.

## If something goes wrong {#trouble}

- Recording doesn't start: Read the reason shown on screen. Usually the drive you save to has no space. It may also ask you to update your graphics driver. Windows N editions need the Media Feature Pack.
- There's no sound: Check that “Recording sound” was on. For a recording of the broadcast screen, also check that Avatar Live isn't muted in the Broadcast studio.
- It stutters: Lower from 1080p60 to 1080p30. Dance videos made in the [Motion Sequencer](74-motion-play.md#video) don't stutter.
