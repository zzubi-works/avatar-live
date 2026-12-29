---
where: Scene › Background
icon: Studio
keywords: chroma key green screen transparent image photo sky HDRI solid color 2D background
related: 08-rooms, 64-lights, 09-output
---
# Change the background

Put a color, photo, or sky behind your avatar. To remove the background in OBS, choose transparent or green.

## Choose a background {#choose}

1. In the hotbar, open {icon:Studio} Scene and open “Background”.
2. Click a picture to switch to it right away.

    ![Backgrounds](img/g-162.png#3x4)

## Which one to choose {#kinds}

| Background | When |
|---|---|
| “2D set” | To stand your avatar in a room made of pictures. |
| “My photos” | To use a PNG or JPG you have. |
| “Sky” | To have a sky that continues as you turn around. |
| “Solid” | To fill with one color. |
| “Green” | To remove it with chroma key in OBS. |
| “Transparent” | To send only your avatar, with no background, [when sending to OBS through Spout2](41-obs.md#alpha). |

With Transparent, the background looks black in the app. In your streaming software, it's empty.

Add sky pictures you have with “Add sky file…” under “Sky”. `.hdr` and `.exr` files work too.

## Add your own photo {#photo}

1. Under “My photos”, click “Add photo…” and choose one.
2. If it isn't placed right, open “More” and adjust “Zoom”, “Left / right”, and “Up / down”.

For a photo with a different shape from your screen, turn on “Crop to fill the view” to remove the empty areas.

### Layer in front and behind {#layers}

If you have a picture that goes in front of your avatar, such as a desk, click “Front and back” and then “Add a picture”. For each picture, choose all the way back, behind the avatar, or in front of the avatar.

![Pictures layered in front and behind](img/g-163.png)

## Blend in with a 2D background {#two-d}

With a 2D background, you can change the time to day, sunset, or night. Turn on “Match avatar light” to match your avatar's lighting to the picture. Click “Fit the camera” to frame the shot to the picture.

![Day and night](video/g-164.mp4)

## Make a studio backdrop {#horizon}

Turn on “Horizon backdrop” under “More” for a photo studio where the floor curves smoothly into the wall. You can change its color and width.

## If something goes wrong {#trouble}

- The tips of your hair are green: Use “Transparent” with [Spout2](41-obs.md) instead of chroma key.
- The room disappeared when you chose a 2D background: You can't use both. Press [[Ctrl+Z]] to undo.
- The sky looks different: A sky used in {pro} shows as the default sky in {basic}.
