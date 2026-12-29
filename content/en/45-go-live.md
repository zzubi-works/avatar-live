---
where: Output › Go live
icon: Output
keywords: CHZZK SOOP YouTube Twitch Kick stream key RTMP multistream simulcast without OBS bitrate delay
related: 46-broadcast-studio, 50-connect-channels, 81-record
---
# Go live without OBS

Stream to CHZZK, SOOP, Twitch, YouTube, or Kick right from Avatar Live. You can also stream to several places at once.

> ℹ️ You need {pro} to stream. {basic} is the edition for personal, private use.

## Start your stream {#start}

1. Open {icon:Output} Output in the hotbar and click “Go live”.

    ![The Go live setup window](img/g-106.png)

2. On the left, turn on the place you want to stream to.
3. Click the button for getting a stream key to open that platform's settings page, then copy your stream key.
4. Paste it into the “Stream key” field and click “Check the key”. You're set when you see “The platform takes this key”. This doesn't start your stream.
5. Click “Picture sent” and make the screen your viewers will see in the [Broadcast studio](46-broadcast-studio.md).
6. To send your voice too, turn on “Microphone sound”.
7. Click “Go live”.

> 🔒 A stream key is like a password. Don't let it show on your stream or give it to anyone.

To end your stream, click the stream indicator at the top of the app and click “End stream”.

## Stream to several places at once {#many}

Turn on more places on the left and enter their keys. To add a place that isn't in the list, use “Another server — RTMP” and enter the “Server URL” and “Stream key” that place gave you.

The more places you add, the more internet upload speed you need. Each platform has its own rules about streaming to several places, so check them first.

## Set the quality {#quality}

Open “Quality” to change it. It starts at 1080p, 60 FPS, and 6000.

| Item | What changing it does |
|---|---|
| “Resolution” | If your internet is slow, lower it to 720p. |
| “FPS” | 30 is enough for streams without much movement. |
| “Video bitrate” | A higher value looks sharper and uses more upload. CHZZK allows up to 8000. |
| “Platform limits” | Changes everything at once to values that fit the places you turned on. |

## Delay your stream {#delay}

Use this when you don't want people to follow your game through the stream and get in your way.

1. Before you go live, open the [Broadcast studio](46-broadcast-studio.md).
2. Under “Stream delay” in the status area, choose from 5 seconds to 15 minutes.
3. Start your stream. Viewers see it that much later.

When you end your stream, the remaining footage keeps going out. To stop right away, click “End now”.

## Save what just happened {#replay}

1. In the status area of the Broadcast studio, choose a length under “Keep for replay”. You can pick from 15 seconds to 5 minutes.
2. Start streaming or recording. From then on, the app remembers what just went by.
3. When something you want to keep happens, click the button with the length on it, such as “Save 30 s”, in the top row of the Broadcast studio.

The video is saved in the `Videos\Avatar Live` folder. To save while you're streaming, set “Save the last moments” as a [hotkey](91-hotkeys.md).

## If something goes wrong {#trouble}

- “The platform does not take this key”: Copy the key again and paste it in. If you made a new key on the platform, enter the new one.
- “The platform could not be reached”: Check your internet connection and the server URL.
- You can't click “Go live”: Turn on at least one place on the left.
- You clicked it but the stream doesn't start: Check that every place you turned on has a stream key.
- The stream keeps cutting out: Lower the “Video bitrate”.
