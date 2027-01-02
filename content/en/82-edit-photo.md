---
where: Photo editor
icon: PhotoEditor
edition: pro
addon: yes
keywords: retouch Lightroom exposure contrast temperature tone curve crop blemish preset xmp LUT export JPEG
related: 83-edit-photo-mask, 80-take-photo, 08-camera-effects
---
# Edit your photos

Adjust the light and color of the photos you took, crop them, and remove blemishes. The original stays as it is.

## Install and open {#open}

1. In {icon:All} All Features, click {icon:PhotoEditor} Photo editor with the `+` on it. The download starts.
2. When it finishes, click it again. Your most recent photo opens. If you haven't taken any photos, the Capture window opens.

    ![The Photo editor](img/g-225.png)

For another photo, choose it under “Saved photos” in {icon:Photo} Capture and click “Edit”. Inside the editor, switch photos in the row of pictures at the bottom.

To put it large on another monitor, click “Move out of the app”.

## Adjust light and color {#light}

1. Try “Auto” under “Adjust” on the right.
2. Under “Light”, adjust exposure, contrast, highlights, and shadows.
3. Under “Color”, adjust temperature and vibrance.

    ![Before editing](img/g-226.png) ![After editing](img/g-227.png)

When the whole photo fits on screen, hold down on it to see how it was before. Click the compare icon on the bar below the photo to see before and after in a split view.

## Use presets {#presets}

Click a picture under “Photo presets” and set the strength. You can also bring in Lightroom presets (`.xmp`, `.lrtemplate`) with “Import presets” under More.

## Crop and rotate {#crop}

Click “Crop”, choose a shape, and drag a corner. Drag outside the frame to rotate the photo. For a tilted photo, click “Level”.

## Remove blemishes {#heal}

1. Click “Retouch”.
2. Roll the wheel to set the size, and paint over what you want to remove. Hold [[Shift]] and roll the wheel to change how soft the edge is.

    ![Removing](video/g-228.mp4)

The spot is filled in using another part of the photo. If it looks odd, click “Other source”. Roll the wheel over a spot you already removed to change its size.

To zoom the photo, hold [[Ctrl]] and roll the wheel.

## Blur the background {#blur}

Raise “Blur” under “Lens blur”. It finds the person or avatar, keeps it sharp, and blurs the rest.

If the wrong area stays sharp, click “Find subject”, or choose a [mask](83-edit-photo-mask.md) you made under “In focus”. The first time you use “Find subject”, it asks whether to download a model. Read the terms of use and click “Download”.

## Go back to an earlier edit {#versions}

Open “Versions” in the tools on the right. Click “Save a version” to keep how the photo looks now. After you try other changes, click that line to return to it. In “History”, you can step back through your changes one by one.

## Save {#save}

1. Click the export icon at the top right.
2. Click “Save to same folder (PNG)”. If you need a JPEG, TIFF, WebP, AVIF, or Photoshop file, click the format under “Save as”.

The original is never overwritten.

Your edits are kept when you close, so you can continue next time. To give several photos the same feel, use “Copy edits” under More.

## Shortcuts {#shortcuts}

Rest your pointer on a button to see its shortcut. These are the ones you'll use most.

| Key | What it does |
|---|---|
| [[R]] | “Crop” |
| [[Q]] | “Retouch” |
| [[Shift+W]] | “Masks” |
| [[K]] | Paint a mask with a brush |
| <kbd>[</kbd> <kbd>]</kbd> | Make the brush smaller, larger |
| [[O]] | Turn “Show mask” on or off |
| [[\]] | See “Before” |
| [[Y]] | Turn “Compare” on or off |
| [[Z]] | Zoom to actual size, and back to the whole photo |
| [[Ctrl+Z]] / [[Ctrl+Shift+Z]] | Undo, redo |
| [[Ctrl+C]] / [[Ctrl+V]] | “Copy edits”, “Paste edits” |
| [[←]] [[→]] | Previous photo, next photo |

## If something goes wrong {#trouble}

- You can't download it: Check your internet connection, and download it again under “Add-ons” in {icon:Settings} Settings.
- “Update” appears at the top right: There is a new version of the editor. Click it, and the editor closes and “Add-ons” opens. Your edits are kept.
- A message says the editor stopped: Close it and open it again. Your edits are kept.
- You want to change only one part: Use a [mask](83-edit-photo-mask.md).
