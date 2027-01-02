---
where: Edit avatar
icon: Avatar
edition: pro
beta: yes
keywords: dress up outfit change clothes coordinate dye recolor makeup body shape chest waist unitypackage sway toggle
related: 05-avatar-menu, 25-parts-and-shapes, 02-avatar-exporter
---
# Change clothes and colors

Put on new clothes and change hair color, clothing color, and body shape without opening Unity.

## Put on clothes {#wear}

1. Open {icon:Avatar} Edit avatar from {icon:All} All Features.
2. Drag a clothing file into the window. You can drop in the `.unitypackage` or `.zip` you got from BOOTH as it is.
3. Under “Clothes”, click a picture to put it on, and click it again to take it off.

    ![Edit avatar](img/g-028.png)

If it asks which avatar the clothes are for, choose the right one. Clothes fit well only when they were made for your avatar. Turn off the clothes your avatar already had under “Came with the avatar”.

![Changing clothes](video/g-029.mp4)

### Put one garment on the hotbar or a hotkey {#garment-keys}

1. Right-click a picture under “Clothes”.
2. Click “Add to the hotbar” or “Set hotkey…”. For Stream Deck, click “Set hotkey…” and press the [Stream Deck button](91-hotkeys.md#stream-deck).

Press once to put it on and again to take it off. It takes the place of what is worn on the same part. With hair and clothes on separate buttons, you can mix them freely without saving every combination as an outfit.

You can do the same under “Came with the avatar” by right-clicking a name. Each press shows or hides only that item.

## Save an outfit {#outfit}

Keep the clothes and accessories you have on with “Save” under “Saved outfits”. After that, one click on the picture changes into it. Under “Transition”, you can choose light or dissolve.

Right-click it and add it to the hotbar to change clothes right away during a stream.

## Change colors {#colour}

1. Open “Colors” and click the part of your avatar you want to change on the screen.
2. Choose the color you want under “Color”.
3. When you like it, click “Save combination”.

If one part has several colors, turn on “Only this color” and adjust “Color range”. Dyeing just the inside or the tips of hair, patterns, and makeup are done in the same place.

![Original color](img/g-030.png) ![Changed color](img/g-031.png)

If you can see a line between the face and body, use “Blend seams”.

To give a part the same color as another, click “Match another part” and click that part. If only the skin that came with new clothes is lighter or darker, turn on “Match the skin's brightness” for those clothes.

## Change body shape {#body}

Under “Body”, change head size, shoulders, waist, and the length and thickness of arms and legs. Click `↺` next to a name to go back to the original shape.

## Make clothes sway without clipping {#cloth}

- Stiff skirts or straps: Choose them under “Add sway”. Set the feel with “Softness” and “Bounce”.
- When clothes go through the body: Turn on “Collide with the body”. Then open “Keep from clipping” and raise “Distance from the body”, or turn on “Cover the gaps”.
- If it still goes through: Click `+` under “Colliders” and choose where to attach one. Drag the shape that appears on the body to cover the spot that goes through. Turn on “Both sides together” to change the other side too.

## Make an on and off button {#toggle}

Under “Toggles”, click `+` and choose what to show and hide when it's on. The toggle you make also appears in the {icon:Menu} Menu window.

### Put shape keys in a toggle {#toggle-shapes}

A toggle can also change shape keys of the clothes, the body, and the face.

1. Open a toggle and click “Choose” next to “Shape keys”.
2. Find the shape keys by name, choose them, and click “Done”. You can choose several.
3. Use the sliders to set the values for when the toggle is on.

The shape keys take those values while the toggle is on and go back when it's off. The toggle keeps working when you change to another color of the same garment.

## If something goes wrong {#trouble}

- The clothes don't fit: Check that they're made for your avatar. You can also right-click them and click “Check the fit again”.
- It says the color can't be changed: That material has a fixed color. Pick another part.
- The result looks odd: Avatars are built in different ways, so things may not fit well. Your original files aren't changed, so feel free to undo.
