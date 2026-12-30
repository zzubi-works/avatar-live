---
where: Output › Broadcast studio
icon: Output
keywords: screen layout layer overlay source scene transition mixer chroma key subtitle clock timer webcam aspect ratio resolution quality FPS vertical 9:16 ultrawide 21:9 32:9 4K
related: 45-go-live, 44-discord-share, 81-record
---
# Design your stream screen

Place your avatar, text, and pictures over a game to make the screen viewers see. Discord screen share, Go live, and broadcast screen recording all use this screen.

## Make a screen {#make}

1. In the hotbar, open {icon:Output} Output and click “Broadcast”.

    ![The Broadcast studio](img/g-107.png)

2. Under “Sources” on the left, click “Window” or “Monitor”. If a list appears, double-click what you want to show. To show your scene without a game, click “Scene”.
3. Drag the avatar on the screen to place it, and drag a corner to resize it.
4. Click `+` next to “Compositions” at the bottom, enter a name, and click “Save”. Next time, just click its picture to get this screen.

When you finish, leave with [[Esc]] or “Close”.

Once you've chosen, clicking “Window”, “Monitor”, or “Scene” switches right away. To change to another game or monitor, click the name that appears just below.

## Choose the aspect ratio, quality, and FPS {#format}

At the top, click the button that shows the current values, such as “16:9 · 1080p · 60”.

| Item | What you can choose |
|---|---|
| “Aspect ratio” | 16:9, 21:9, 32:9, or 9:16 for vertical streams. Click “Match the monitor” or “Match the game” to use the same size as what you're showing now. Type any other size under “Custom size”. |
| “Quality” | 720p or 1080p. 1440p and 4K need {pro}. |
| “FPS” | 30 or 60 |
| “When ratio differs” | For when the game or monitor has a different shape from the broadcast screen. “Show all” leaves black bars in the empty space, and “Fill” cuts off what doesn't fit. |

With {basic}, sizes larger than 1080p go out smaller. If you match a 5120×1440 monitor, 2714×762 goes out.

## Add text, pictures, and your webcam {pro} {#sources}

1. Click `+` next to “Sources” on the left.
2. Choose what to add. You can add up to eight.

    ![The list of sources to add](img/g-108.png#3x4)

3. In the list, drag an item up to show it in front, or down to show it behind.

A game or monitor comes in as large as the screen allows, under your avatar, text, pictures, and webcam. To show it smaller, drag a corner. If you choose only part of a monitor, it comes in small at the top left.

If you add a game or monitor over “Scene”, the room goes away and only your avatar stays, because the room would cover the game. To show the room too, click the avatar, then choose “With the room” under “Background” in the properties at the bottom left. Then drag the game above the avatar in the list, and make it smaller on the screen.

| Choose | When to use it |
|---|---|
| “Game or window”, “Monitor” | To show one more screen |
| “Webcam” | To show your face or hands too |
| “Another studio camera” | To show the avatar again from another angle |
| “Image…”, “Video” | A logo, a frame, or a standby screen |
| “Text” | A title or an announcement |
| “Clock · time left” | The current time, or the time left until the stream starts |
| “Web page” | A donation alert or chat widget |
| “Color” | A background or a box in one color |

On each line, click the eye to hide it, or click the lock to keep it from moving.

## Set exact position and size {#place}

| To do this | Do this |
|---|---|
| Crop | Hold [[Alt]] and drag a side |
| Nudge | Arrow keys. Add [[Shift]] to move farther |
| Move without snapping to lines | Hold [[Shift]] and drag |
| Undo | [[Ctrl+Z]] |

In the properties at the bottom left, you can type a position, rotate, and make items transparent. Under “Layer filters”, add filters such as removing a green background (chroma key), rounded corners, and outlines.

Right-click a source to fit it to the screen or move it to the center. You can also use “Copy place” to give one source the same place as another.

## Switch screens {#switch}

- Click a picture under “Compositions” to switch screens. To choose how the change looks, right-click a composition and pick under “Transition for all compositions”.
- Choose “Prepare · Live” at the top to look at the next screen first. It goes out when you click “Change”.
- Choose “Multiview” to see all your saved compositions as small screens. Click one once to get it ready, and twice to switch to it.
- Click “Cover” to hide the screen for a while. Click it again to bring it back. With the arrow next to it, choose whether to cover with a frozen picture, a black screen, or a saved composition, and set “Mute the sound too”.

![The Prepare and Live screens](img/g-109.png)

### Settings for each composition {#each}

Right-click a composition to see these.

| Choose | What it does |
|---|---|
| “Scene to open with it” | Changes the [scene](60-scenes.md) too when you switch to this composition. |
| “Transition for this composition only” | Uses a different look only when switching to this composition. You can also use your own video as a stinger. |
| “Save windows and sources too” | Also remembers the game window and the sources you added. |
| “Save to a file” | Puts it in one file, pictures and videos included. On another PC, open it with “Add from a file”. |

## See it large on another monitor {#monitor}

If you have two or more monitors, you can fill one of them with the screen your viewers see. While the broadcast screen is on, choose a monitor under “What goes out, on a whole monitor” in “View”. Double-click that screen to close it.

## Balance the sound {#mixer}

In the sound area at the bottom, set the volume with the sliders, and click a speaker to mute. Click `+` in the sound area to include sound from another program. If your voice is quiet, raise the microphone's slider above 0 dB. It goes up to +30 dB. If mouth movement and sound don't match, adjust the delay under “Sound details” on that line.

## If something goes wrong {#trouble}

- “The broadcast screen is off”: Click “Start”, or start your stream.
- You chose a game but it's black: Set the game to borderless window mode.
- Your stream stutters: Look at “Status” at the bottom. If dropped frames go up, your internet is slow. If late or missed frames go up, your PC is struggling.
- It asks whether to save when you switch screens: To keep your changes, choose “Save and apply”.
