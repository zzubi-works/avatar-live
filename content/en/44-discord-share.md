---
where: Output › Discord
icon: Output
keywords: screen share game audio sound VB-CABLE go live Discord stream
related: 46-broadcast-studio, 43-virtual-camera, 48-desktop-avatar
---
# Show your game and avatar on Discord

Put your avatar over your game and show it with Discord screen share. The game sound goes out too.

## Share {#share}

1. In the hotbar, open {icon:Output} Output. Under “Broadcast” near the bottom, click “Window” or “Monitor”.
2. If a list appears, double-click what you want to show.

    ![Choosing the window to show](img/g-103.png)

3. Turn on the switch for “Discord”.

    ![Discord turned on in the Output window](img/g-102.png#3x4)

4. In a Discord call, click screen share.
5. Under Applications, choose Avatar Live Share Output and turn on sound sharing.

    ![Discord's screen share window](img/g-104.png)

To change to another game or monitor, click the name that appears under “Window”. Click “Scene” to take the game away and send only your scene. To hide the avatar for a while, turn off the switch for “Avatar”. Change the avatar's position and size in the [Broadcast studio](46-broadcast-studio.md).

With {basic}, you can show one game or monitor. With {pro}, you can put more on the screen with “Add a game or monitor”.

> 💡 When you choose a monitor, drag over its picture to send only that area.

An HDR monitor's picture also goes out at the same brightness as a regular screen.

## Choose the sound that goes out {#audio}

1. In the “Output” window, click “Broadcast”. The Broadcast studio opens.
2. In the sound area at the bottom, use the sliders to set the volume of the game and Avatar Live.
3. To send sound from another app too, such as a music player, click `+` in the sound area.

![The sound area](img/g-105.png)

When you show a whole monitor, open “Sound details” from `⋯` in the sound area, then choose “Desktop audio”, “Added apps only”, or “No audio” under “PC sound”. Desktop audio doesn't include the voices from your Discord call.

## If there's no sound {#sound}

To send sound to Discord, your PC needs a virtual audio device. If there's a problem, the lower part of the “Output” window shows why.

| Message | What to do |
|---|---|
| A virtual audio device is needed | Click “Install virtual audio driver”, then restart your PC when it finishes. |
| It's set as a Windows default device | Click “Open Sound settings…” and set the headphones you normally use as the default device and default communication device. |
| The selected device can't be found | Click “Auto”. |

Also check that you turned on sound sharing in Discord. If you hear the sound before you see the picture, raise “Audio delay” under “Sound details” in Broadcast studio. The virtual audio driver is VB-CABLE, made by another company. For its terms of use, see the [VB-CABLE notice](13-license.md#vb-cable).

## If something goes wrong {#trouble}

- It's not in Discord's list: Check that the switch for “Discord” is on in the app, and look under Applications in Discord.
- The screen is black: Set the game to borderless window mode. If you opened Avatar Live as administrator, close it and open it normally.
- The game still isn't captured: In [Broadcast studio](46-broadcast-studio.md), click the game and change “Capture method”. If you change to the monitor, other windows on top of the game also show.
- A movie or show appears black: Windows blocks protected video.
- You closed and reopened the game: Leave it as it is, and it connects again.
