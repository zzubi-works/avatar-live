---
where: Output › OBS
icon: Output
keywords: OBS Spout2 transparent plugin Streamlabs chroma key
related: 09-output, 66-many-cameras, 46-broadcast-studio
---
# Put your avatar in OBS

Add your avatar to your OBS screen. The background is transparent, so you can place it right over a game.

## Connect {#connect}

You only do this once. OBS and Avatar Live need to be on the same PC.

1. Open {icon:Output} Output in the hotbar and turn on the switch for “OBS”. The picture is sent from now on.
2. To place your avatar over a game, choose “Avatar only” under “Background” at the top of the window.
3. Click “OBS” to open its settings, then click “How to set up”.

    ![OBS opened in the Output window](img/g-095.png#3x4)

4. Click “Open the download page”, install the Spout2 plugin for OBS, then close OBS and open it again. If you see “OBS has Spout2”, you already have it, so move on.
5. In the OBS source list, click `+` and choose Spout2 Capture.

    ![The list for adding a source in OBS](img/g-096.png)

6. Choose Avatar Live as the sender name. Your avatar appears in OBS.

From now on, just turn on the switch for “OBS”.

## Layer it with transparency {#alpha}

If you see black behind your avatar, check three things.

1. Check that “Background” at the top of the “Output” window is set to “Avatar only”.
2. Click “OBS” to open its settings, and check that “Send transparency” is on.
3. In OBS, double-click Spout2 Capture and change Composite mode to one that uses alpha.

![Black background](img/g-097.png) ![Transparent background](img/g-098.png)

## Send each camera separately {pro} {#per-camera}

If you've placed several cameras, you can send each one to OBS as its own source. This works for up to three cameras.

1. Open {icon:Camera} Camera in the hotbar and open the camera you want to send.
2. Turn on “Own Spout2 feed”, and click “Turn on” in the window that appears.
3. In OBS, add another Spout2 Capture and choose the name shown after “Name in receivers”.

> ⚠️ Each camera you turn on draws the picture one more time, so your graphics card works harder. If it stutters, lower the “Size”.

## If something goes wrong {#trouble}

- Spout2 Capture isn't in the source list: After installing the plugin, close OBS completely and open it again.
- Avatar Live isn't in the sender names: Check that the switch for “OBS” is on in the app.
- Nothing shows after you change the “Sender name”: Choose the new name again in OBS.

For the terms that apply to Spout2, see the [Spout2 notice](13-license.md#spout2).
