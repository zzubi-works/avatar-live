---
where: Menu › My expressions
icon: Menu
keywords: make expression shape key blendshape anim animation automatic expression smile
related: 05-avatar-menu, 35-tune-face, 25-parts-and-shapes
---
# Make your own expressions

Make expressions your avatar doesn't have, and have them appear on their own when you smile.

## Make a new expression {#make}

1. Open {icon:Menu} Menu in the hotbar and click `+` next to “My expressions”.
2. In the list that opens beside it, move the sliders to shape the face. Type “eye” or “mouth” in “Search” to find things faster.

    ![Making your own expression](img/g-026.png)

    Move “Preview” to see how strongly it shows.

3. Enter a “Name” and save.
4. Click the name under “My expressions” to turn it on, and click it again to turn it off.

For an expression with closed eyes, turn on “No blinking” too. That keeps it from clashing with blinks.

Right-click the name to add it to the hotbar, set a hotkey, duplicate it, or delete it.

## Import expression files {#anim}

Use expressions saved as `.anim` files as they are. Click “Import .anim” and choose files or a folder. You can pick several at once.

To move an expression you made to another avatar, right-click it, save it with “Export .anim…”, and import it on the other avatar. If the two avatars have different blendshape names, some may not move. The setting that turns off blinking isn't saved in the file, so turn it on again after you import.

If your VRM avatar has expressions of its own, the same menu shows “Import all VRM expressions”. Click it to turn them all into your expressions.

## Change expression when you smile {#auto}

1. Open {icon:Motion} Motion in the hotbar and turn on “Automatic expressions”.
2. Choose the ones to use: Smile, Surprise, Angry, Sad, Wink, Pout, or Sleepy.
3. Under “Shows”, choose one of your expressions or one of the avatar's.
4. Look at the camera and make that face. If it doesn't show up well, lower the “Threshold”. If it shows up too often, raise it.

    ![Automatic expressions](img/g-027.png#3x4)

If the expression flickers, raise “Show at least” under “Timing”.

## More settings for each expression {#details}

Set these in the folded sections on the screen where you make an expression.

| Section | What you set |
|---|---|
| “Layer, transition & tracking mask” | How long it takes to turn on and off. When two expressions overlap, the one with the higher “Layer priority” shows. |
| “Material & GameObject targets” | Colors and pictures to change, and things to show or hide, while the expression is on |
| “Shape key limits between keys” | Other shape keys to reduce when one shape key grows. This keeps a face from getting squashed where they overlap. |
| “Turn on by conditions” | The conditions that turn the expression on by itself. Turn on “Enable compound trigger”, then set the shape key and “Threshold”. |

## Create face movement for avatars without it {beta} {#generate}

If your avatar has no expressions for face tracking, turn on “Auto facial” in {icon:Motion} Motion. It makes expressions that follow your face. This item doesn't appear for avatars that already have them.

## If something goes wrong {#trouble}

- There's a warning next to the name: It includes shape keys this avatar doesn't have. The rest still work.
- The expression looks mixed up: An automatic expression and one you turned on are showing together. Turn one off.
