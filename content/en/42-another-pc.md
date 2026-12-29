---
where: Output › NDI®
icon: Output
keywords: NDI dual PC two PC streaming PC network DistroAV
related: 41-obs, 09-output
---
# Send to another PC

If you stream from a separate PC, send your avatar's picture over your home network.

## Connect {#connect}

Both PCs must be connected to the same router. OBS on the receiving PC needs a plugin that receives NDI®.

1. On the receiving PC, install [DistroAV](https://github.com/DistroAV/DistroAV/releases), and install NDI Runtime as its instructions say. Then restart OBS.
2. On the PC with your avatar, open {icon:Output} Output in the hotbar and turn on the switch for “NDI®”.

    ![NDI® opened in the Output window](img/g-099.png#3x4)

3. To send only your avatar without the room, choose “Avatar only” under “Background” at the top of the window.
4. In OBS on the receiving PC, add a source with `+` → NDI Source, and choose the one with Avatar Live in its name.

To check the picture without OBS, you can use Studio Monitor from [NDI Tools](https://ndi.video/tools/).

## Send each camera separately {pro} {#per-camera}

In the {icon:Camera} Camera window, open a camera and turn on “Own NDI feed”. You can do this for up to three. If you leave “NDI source name” empty, the camera's name is used.

## If something goes wrong {#trouble}

- The name doesn't appear: Check that both PCs are on the same router, and that the firewall on the receiving PC isn't blocking it.
- The picture stutters: Use a network cable instead of Wi-Fi, or lower the resolution under “Quality”.

NDI® is a registered trademark of Vizrt NDI AB. For terms of use, see the [NDI notice](13-license.md#ndi).
