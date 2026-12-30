---
where: Output
icon: Output
keywords: OBS send streaming Discord Zoom capture resolution transparent background chroma key watermark
related: 41-obs, 44-discord-share, 45-go-live
---
# Choose where to send your avatar

Send your avatar to places like OBS, Discord, or CHZZK. Here you choose where it goes and set the quality and background.

## Where do you want to send it? {#choose}

Click {icon:Output} Output in the hotbar to see the places you can send to. Turn on the switch for what fits what you want to do. You can turn on more than one at a time.

| What you want to do | What to turn on |
|---|---|
| Put your avatar in your OBS screen | [“OBS”](41-obs.md) |
| Stream to CHZZK, SOOP, YouTube, Twitch, or Kick without OBS | [“Go live”](45-go-live.md) |
| Show your game and avatar together to Discord friends | [“Discord”](44-discord-share.md) |
| Use it as a camera in Discord or Zoom | [“Virtual camera”](43-virtual-camera.md) |
| Send the picture to another PC | [“NDI®”](42-another-pc.md) |
| Keep your stream screen as a video | [“Record live”](81-record.md#broadcast) {pro} |

![The Output window](img/g-090.png#3x4)

- The small text next to each switch is the picture sent there.
- Click a name to open the settings for that place.
- If it's your first time using OBS, Discord, Virtual camera, or NDI®, open it and click “How to set up”. It shows what to do in the receiving program.

To also move the face of a VRChat avatar made for face tracking, use [“Movement only”](47-send-motion.md) near the bottom of the same window.

> ℹ️ You need {pro} to stream or publish videos. {basic} is the edition for personal, private use.

## See what's being sent {#what-is-sent}

While your picture is being sent somewhere, a red dot and the name of the place appear at the top of the app. Click it to see the outgoing picture. You can click “Stop” for each place.

![The window opened from the indicator at the top](img/g-091.png)

There are two kinds of outgoing picture.

| Picture | What it shows | Used by |
|---|---|---|
| “Avatar” | The avatar and room you see in the app | OBS, Virtual camera, NDI® |
| “Broadcast” | Your avatar, text, and pictures placed over a game | Discord screen share, Go live, Broadcast recording |

You can also send the broadcast picture to OBS, Virtual camera, and NDI®. Click the name to open it, then choose “Broadcast” under “Picture sent”. Design the broadcast picture in the [Broadcast studio](46-broadcast-studio.md).

> ℹ️ If you've placed several cameras and use them on your stream, “Avatar” sends what the [camera on air](66-many-cameras.md) sees.

## Set the size and quality {#picture}

1. In the “Output” window, open “Quality”.
2. Choose the “Resolution” for “Avatar” and for “Broadcast”. You set each one separately.
3. Choose the “FPS”. If you're not sure, leave it at 60.

    ![The Quality card](img/g-092.png#3x4)

The quality for “Go live” is [set separately](45-go-live.md#quality).

It starts at 1080p. You need {pro} to send larger than 1080p, and the {basic} picture has a watermark. For a 32:9 monitor, enter 5120×1440 in “Custom size” under “Resolution”. {pro} sends it as it is, and {basic} sends 2714×762. Recordings can be up to 3840 wide. See [Editions and licenses](13-license.md#editions) for what each edition can do.

## Make the background transparent {#background}

1. Under “Background” at the top of the “Output” window, choose “Avatar only”. The room disappears and only the avatar is sent. Your choice applies to every place at once.

    ![With the room](img/g-093.png) ![Avatar only](img/g-094.png)

2. Objects, pictures, and effects show too at first. To leave them out, click “Background removal” near the bottom and turn them off under “Keep with the avatar”.

Turn on “Show the room in My view” under “Background removal” to send a transparent picture while you still see the room in the app. To send the room again, choose “With the room”.

> 💡 When you add a game or monitor to the broadcast picture, the avatar's room is left out automatically. To show the room too, select the avatar in the [Broadcast studio](46-broadcast-studio.md) and change “Background” to “With the room”. The room covers the game, so make the avatar smaller.

## If something goes wrong {#trouble}

- If the indicator at the top says “Check”, click it. It shows what's wrong and gives you a button to start again.
- If the picture stutters, lower the “Resolution” by one step.
- If that doesn't help, see [Stream and recording problems](12-troubleshooting.md#output).
