---
where: Effects
icon: Effects
keywords: post processing filter color grading bloom background blur depth of field vignette grain LUT anti-aliasing retouch glow
related: 64-lights, 65-camera, 80-take-photo
---
# Add screen effects

Add color, glow, and background blur to your whole stream screen. They go into your recordings and streams as you see them.

## Choose a color look {#presets}

1. In the hotbar, open {icon:Effects} Effects.
2. Rest your pointer on a preset picture to preview it, then click it.
3. If it's too strong, lower “Preset strength”.

    ![Changing the color look with a preset](video/g-186.mp4)

To remove all effects, click “Original” at the front.

![Original](img/g-187.png) ![Pastel](img/g-188.png)

## Adjust brightness and color {#grading}

Use the sliders under “Adjust” to set brightness, contrast, color strength, and warmth. Click “More” for color wheels and color files (LUTs). You can use `.cube` files.

## Add effects {#add}

1. Click “Add effect”.
2. Type a word from the tables below into the search box.
3. Click an effect to turn it on. Its strength appears beside it.

    ![Finding an effect](img/g-189.png)

Click it again or turn off its switch to turn it off. Your settings are kept.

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

For effects such as drawing styles and outlines, choose all, avatar, or background in the target beside it. Under “More” in “Adjust”, you can change color with “Avatar and background apart”.

## Smooth jagged edges {#quality}

In the quality section at the bottom of the window, choose anti-aliasing. From Off, FXAA, SMAA, to TAA, each is smoother than the one before, but a little blurrier. Raise sharpen to make it crisper ({pro}).

If you see bands of color in the sky or a dark wall, raise “Dither” in the same “Quality” section ({pro}).

## Start over {#reset}

Right-click one effect and choose “Back to first values”. For all of them, click “Reset effects…” in `⋯` at the top of the window. Saved presets are kept.

## If something goes wrong {#trouble}

- Some effects don't show with a transparent background: Some effects can't be applied to a transparent background. Check the warning next to the effect.
- It got slow: Blur and reflections are heavy. Turn them off one at a time. See [When it's slow](92-performance.md) too.
- Your face is blurry too: Change the depth of field focus to the face.
