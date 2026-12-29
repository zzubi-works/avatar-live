---
where: Effects
icon: Effects
keywords: post processing filter color grading bloom background blur depth of field vignette grain LUT anti-aliasing retouch glow
related: 64-lights, 65-camera, 82-edit-photo
---
# Add screen effects

Add color, glow, and background blur to your whole stream screen. They go into your recordings and streams as you see them.

## Choose a color look {#presets}

1. In the hotbar, open {icon:Effects} Effects.
2. Rest your pointer on a picture under “Preset” to preview it, then click it.
3. If it's too strong, lower “Preset strength”.

    ![Changing the color look with a preset](video/g-186.mp4)

To remove all effects, click “Original” at the front.

![Original](img/g-187.png) ![Pastel](img/g-188.png)

If a preset makes your face too bright or too dark, turn on “Fit to the avatar”. To use a different color look for each avatar, turn on “Only for this avatar”.

Hold “Original” at the top of the window to see how it looked before, or click “Halves” to compare the two side by side. It works like the [Lights window](64-lights.md#compare).

## Adjust brightness and color {#grading}

Use the sliders under “Adjust” to set brightness, contrast, saturation, and color temperature. You add color files (LUTs) here too, and you can use `.cube` files. Click “More” for finer settings such as color wheels.

## Add effects {#add}

1. Under “Effects”, open a group. “Post-processing” is open from the start.
2. Click a picture. The effect turns on and its strength appears right below it.
3. Set the strength with the slider.

    ![Turning on an effect and setting its strength](img/g-189.png)

Click it once more to turn it off. Your settings are kept. Turn off a group's switch to turn off every effect in it.

If you know the name or what you want to do, type a word from the tables below into the search box. Right-click an effect you use often and click “Add to favorites” to collect it at the top.

### Light {#light}

| What you want | Search for |
|---|---|
| A soft glow around bright areas {basic} | bloom |
| Long horizontal streaks from sparkles {pro} | flare |
| Light rays coming through a window {pro} | god rays |
| Fog {pro} | fog |
| Natural shading in corners {pro} | occlusion |
| A reflection on the floor {pro} | mirror |
| Smudges on the lens {pro} | dirt |

### Blur {#blur}

| What you want | Search for |
|---|---|
| A sharp face with a blurry background {basic} | depth of field |
| Round bokeh from lights behind {pro} | bokeh |
| Trails when moving fast {basic} | motion blur |
| A toy-like look {pro} | tilt |
| Blur the whole screen {pro} | blur |

![A blurred background](img/g-190.png)

### Color and film {#film}

| What you want | Search for |
|---|---|
| Darker edges {basic} | vignette |
| Rough film-like grain {basic} | grain |
| Slightly offset colors {basic} | chromatic |
| Film camera color {pro} | halation |
| Different colors for bright and dark areas {pro} | duotone |
| A green night shot {pro} | night vision |

### Like a drawing {pro} {#art}

| What you want | Search for |
|---|---|
| Watercolor, oil painting, sketch | painting |
| An outline around your avatar | outline |
| Comic-style dots | halftone |
| Blocky pixels | mosaic |

## Avatar only or background only {pro} {#target}

For effects such as drawing styles and outlines, choose All, Avatars, or Background under “Target”, next to the effect. Under “More” in “Adjust”, you can change color with “Avatar and background apart”.

## Smooth jagged edges {#quality}

Choose under “Anti-aliasing” at the bottom of “Effects”. The options are Off, FXAA, SMAA, and TAA. Each one is smoother than the one before it, but also a little blurrier.

If it looks blurry, open “Sharpen & upscale” and raise “Sharpen” ({pro}).

If you see bands of color in the sky or a dark wall, raise “Dither” in the same place ({pro}).

If your graphics card struggles, choose FSR or DLSS under “Sharpen & upscale”. The picture is drawn smaller and then enlarged, so it's lighter to run. DLSS works on NVIDIA RTX.

## Start over {#reset}

Right-click one effect and choose “Back to first values”. For all of them, click “Reset effects…” in `⋯` at the top of the window. Saved presets are kept.

## If something goes wrong {#trouble}

- Some effects don't show with a transparent background: Some effects can't be applied to a transparent background. Check the warning next to the effect.
- Fog or light effects look weaker than you set: When several overlap, they are toned down so the screen doesn't wash out to white. To see them as set, turn off “Reduce overlapping light” at the bottom of the “Photo filters” group.
- It got slow: Blur and reflections are heavy. Turn them off one at a time. See [When it's slow](92-performance.md) too.
- Your face is blurry too: Change the depth of field focus to the face.
