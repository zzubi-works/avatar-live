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

1. Open {icon:Output} Output in the hotbar and click “Go live” to open its settings.
2. Turn on the switch for the platform you want to stream to. A “Stream key” field appears right below it.

    ![Go live opened in the Output window](img/g-106.png#3x4)

3. Click the button with the platform's name, such as “Open CHZZK…”, to open that platform's settings page. Then copy your stream key.
4. Paste it into the “Stream key” field and click “Save”.
5. To show a game too, click “Window” or “Monitor” under “Broadcast” near the bottom of the window. If a list appears, double-click what you want to show. Change the avatar's position and size in the [Broadcast studio](46-broadcast-studio.md).
6. To send your voice too, check that “Microphone sound” is on.
7. Turn on the switch for “Go live”, then click “Go live” in the window that appears.

> 🔒 A stream key is like a password. Don't let it show on your stream or give it to anyone.

[If you're logged in to Kick in the Broadcast window](50-connect-channels.md#connect), just click “Get it from Kick” to fill in the key. The first time, Kick asks for permission in your browser.

To end your stream, turn off the switch for “Go live” and click “End stream”. You can also end it by clicking the stream indicator at the top of the app.

### Change a key or server address {#edit-key}

1. Open “Go live” and click the name of the platform you want to change. “Advanced” opens.
2. Change the “Server URL” or “Stream key”.
3. Click “Save”. You need to save or cancel your changes before you can go live.

To check a saved key ahead of time, click “Check the key” under “Advanced”. You're set when you see “The platform takes this key”. This doesn't start your stream.

## Stream to several places at once {#many}

Turn on the switch for each extra platform and enter its key. To add a place that isn't in the list:

1. Click “Another server — RTMP” and turn on the switch on the new line.
2. Under “Advanced”, which is already open, enter the “Server URL” that place gave you.
3. Enter the key in the “Stream key” field below the new line, and click “Save”.

The more places you add, the more internet upload speed you need. Each platform has its own rules about streaming to several places, so check them first.

## Set the quality {#quality}

Open “Quality” under “Go live” to change it. It starts at 1080p, 60 FPS, and 6000.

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

The video is saved in the `Videos\Avatar Live` folder. To save while you're streaming, set “Save replay” as a [hotkey](91-hotkeys.md).

## If something goes wrong {#trouble}

- “The platform does not take this key” or “The server refused it. Check the stream key.”: Copy the key again and paste it in. If you made a new key on the platform, enter the new one.
- “The platform could not be reached” or “Could not reach the server. Check the internet and the server address.”: Check your internet connection and the server URL.
- Turning on the switch only opens the settings and the stream doesn't start: Check that at least one platform is on, and enter a key where you see “Key needed”.
- You're asked to save or cancel your changes: Click “Save” or “Cancel” under “Advanced”.
- The stream keeps cutting out: Lower the “Video bitrate”.
