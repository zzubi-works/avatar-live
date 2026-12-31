---
where: Photo editor › Masks
icon: PhotoEditor
edition: pro
addon: yes
keywords: local adjustment mask subject selection brush gradient sky background only face only
related: 82-edit-photo, 80-take-photo, 64-lights
---
# Edit one part of a photo

Brighten only the face or darken only the background. First choose the part to edit, then change the values.

## Brighten only the face and body {#subject}

1. In {icon:PhotoEditor} Photo editor, click “Masks”.
2. Click “Subject”. It finds the person or avatar and selects it.
3. Raise the exposure under “Light”.

    ![Brightening only the subject](video/g-229.mp4)

The selected area shows in red. Turn off “Show mask” to remove the color.

## Ways to select {#kinds}

| Choose | When to use it |
|---|---|
| “Subject”, “Sky”, “Background” | It finds them for you. |
| “Avatar” | Selects just the avatar, exactly, in a photo taken with a transparent background. |
| “Around the avatar” | Selects the area around the avatar in a photo taken with a transparent background. |
| “Object” | Click a thing in the photo. |
| “Describe” | Type what you want to find. |
| “Brush” | Paint it yourself. |
| “Linear gradient”, “Radial gradient” | Selects gradually from one side, or in a round shape. |
| “Brightness range”, “Color range” | Selects only bright areas or one color. |

The first time you use “Object” or “Describe”, it asks whether to download a model. Read the terms of use and click “Download”. When you describe what to find, type it in English, such as `hair`.

While you paint with “Brush”, roll the wheel to change its size. Hold [[Shift]] and roll the wheel to change how soft its edge is. To zoom the photo, hold [[Ctrl]] and roll the wheel.

## Add and remove areas {#combine}

Choose a mask in the list and click one of these three.

- “Add”: Makes the selected area larger.
- “Subtract”: Takes part of it out. You can remove the clothes from “Subject” with the brush before editing.
- “Overlap”: Keeps only the area that is in both.

To edit another area separately, make a new one with “Add a mask”.

If the edge looks odd, raise “Fit to edges”.

## If something goes wrong {#trouble}

- A message says it couldn't find what to select: Paint it yourself with “Brush”.
- You can't use “Avatar” or “Around the avatar”: The photo must be one [taken with a transparent background](80-take-photo.md#transparent).
