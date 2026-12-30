---
where: Settings › Performance
icon: Settings
keywords: lag stutter frame rate fps optimize lighter heavy VSync graphics card GPU CPU temperature URP Built-in
related: 12-troubleshooting, 08-camera-effects, 09-output
---
# Keep things light when it's slow

If things stutter while a game is running, try these steps from the top.

## Try these in order {#steps}

1. Under “Performance” in {icon:Settings} Settings, turn on “Show performance on the view” and look at the fps at the top of the screen. If it's far below the value you set, the app is running slowly.
2. Under “Performance” in {icon:Settings} Settings, set “FPS limit” to 60. Lowering it to 30 reduces the load a lot.

    ![Performance](img/g-245.png#3x4)

3. In {icon:Effects} Effects, turn off blur and reflections.
4. In {icon:Lights} Lights, cut down the number of lights with shadows on.
5. In {icon:Output} Output, lower the size to 1080p.
6. In {icon:Input} Devices, change “Tracking quality” under “Webcam” to “Eco”.

## Performance items {#items}

| Item | What it does |
|---|---|
| “FPS limit” | The number of frames drawn each second. Lowering it makes things lighter. |
| “VSync” | Stops the picture from tearing. When it's on, the app follows your monitor instead of the FPS limit. |
| “Shadows” | Turning them off makes things lighter, and the shade under the hair and chin goes away. |
| “Light window on air” | Draws only the app window more lightly while you're sending to a stream. Stream quality stays the same. |
| “Priority, processors and GPU” | Sets the CPU cores and graphics card the app uses. It's usually best left on automatic. |
| “Game FPS saver” | Draws the app window more slowly while you play a full screen game. It's under “Priority, processors and GPU”. |

## Render mode {#render-mode}

“Render mode” has Built-in and URP. After you choose one, click “Restart in URP mode” or “Restart in Built-in mode” below it. The app restarts in that mode. Each avatar has a mode that suits it, so try changing it when colors look odd or something looks pink. If everything looks right, leave it as it is.

## If something goes wrong {#trouble}

- The game stutters: Limit the game's frame rate too. If the game uses the whole graphics card, your avatar stutters.
- It's slow on a laptop: Plug in the power, and set Avatar Live to high performance in the Windows graphics settings.
- It's fine at first and then slows down: [Send us an error report](12-troubleshooting.md#report).
