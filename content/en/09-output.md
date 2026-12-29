---
where: Output
icon: Output
keywords: OBS send streaming Discord Zoom capture resolution transparent background chroma key watermark
related: 41-obs, 44-discord-share, 45-go-live
---
# Choose where to send your avatar

Send your avatar to places like OBS, Discord, or CHZZK. Here you choose where it goes and set the quality and background.

## Where do you want to send it? {#choose}

Click {icon:Output} Output in the hotbar to see “Send to”. Choose what fits what you want to do.

| What you want to do | What to choose |
|---|---|
| Put your avatar in your OBS screen | [“Broadcast program”](41-obs.md) |
| Stream to CHZZK, SOOP, YouTube, Twitch, or Kick without OBS | [“Go live”](45-go-live.md) |
| Show your game and avatar together to Discord friends | [“Discord screen share”](44-discord-share.md) |
| Use it as a camera in Discord or Zoom | [“Virtual camera”](43-virtual-camera.md) |
| Send the picture to another PC | [“NDI®”](42-another-pc.md) |
| Keep your stream screen as a video | [“Broadcast recording”](81-record.md) {pro} |

![Send to in the Output window](img/g-090.png#3x4)

- Click a name to open a setup window that takes you through it step by step.
- Once a place is set up, turn it on and off with the circle on its left.
- You can turn on more than one at a time.

To move your VRChat avatar along with this one, use [“Movement only”](47-send-motion.md) near the bottom of the same window.

> ℹ️ You need {pro} to stream or publish videos. {basic} is the edition for personal, private use.

## See what's being sent {#what-is-sent}

While your picture is being sent somewhere, a red dot and the name of the place appear at the top of the app. Click it to see the outgoing picture. You can click “Stop” for each place.

![The window opened from the indicator at the top](img/g-091.png)

There are two kinds of outgoing picture.

| Picture | What it shows | Used by |
|---|---|---|
| “My view” | The avatar and room you see in the app | Broadcast program, Virtual camera, NDI® |
| “Broadcast picture” | Your avatar, text, and pictures placed over a game | Discord screen share, Go live, Broadcast recording |

You can also choose “Broadcast picture” in the setup windows for Broadcast program, Virtual camera, and NDI®. Design it in the [Broadcast studio](46-broadcast-studio.md).

> ℹ️ If you've placed several cameras and use them on your stream, the picture from the [camera on air](66-many-cameras.md) is sent instead of My view.

## Set the size and quality {#picture}

1. In the “Output” window, open “Quality”.
2. Choose the “Resolution” for “My view” and for “Broadcast picture”. You set each one separately.
3. Choose the “FPS”. If you're not sure, leave it at 60.

    ![The Quality card](img/g-092.png#3x4)

It starts at 1080p. You need {pro} to send larger than 1080p, and the {basic} picture has a watermark. See [Editions and licenses](13-license.md#editions) for what each edition can do.

## Make the background transparent {#background}

1. In the “Output” window, open “Background”.
2. Choose “Avatar only”. The room disappears and only the avatar is sent.

    ![With the room](img/g-093.png) ![Avatar only](img/g-094.png)

3. Under “Keep with the avatar”, turn on what you still want to show, such as objects, pictures, and effects.

Turn on “Show the room in My view” to send a transparent picture while you still see the room in the app. To send the room again, choose “With the room”.

> ⚠️ A change here also changes your other outputs. To leave out the room only in Discord screen share and Go live, select the avatar in the [Broadcast studio](46-broadcast-studio.md) and change “Background” to “Avatar only”.

## If something goes wrong {#trouble}

- If the indicator at the top says “Check”, click it. It shows what's wrong and gives you a button to start again.
- If the picture stutters, lower the “Resolution” by one step.
- If that doesn't help, see [Stream and recording problems](12-troubleshooting.md#output).
