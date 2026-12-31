---
where: Lights
icon: Lights
keywords: light brightness color temperature rim light backlight shadow preset stage neon game screen color DMX volumetric
related: 08-camera-effects, 61-background, 08-rooms
---
# Change the lighting

Click a picture to change the mood, and move lights one by one if you like.

## Change everything at once {#presets}

1. In the hotbar, open {icon:Lights} Lights.
2. Under “Preset”, choose what you want to change.
3. Rest your pointer on a picture. You see a preview on screen.
4. Click it if you like it.

    ![Changing the lights with a preset](video/g-171.mp4)

| Choose | What changes |
|---|---|
| “All” | The light on the room and the avatar |
| “Avatar” | Only the light on the avatar. The room stays as it is. |
| “Room” | Only the light in the room. The avatar stays as it is. |

You can also right-click a picture under “All” and apply only its avatar or room part.

Click “Show all” to see more. There you can search by name, or turn on “Compare large” to view big pictures. Move “Color of all light” to make everything cooler or warmer.

![A warm evening](img/g-172.png) ![Neon](img/g-173.png)

### Compare with how it was {#compare}

- “Original”: Shows the screen as it was before, while you hold it.
- “Halves”: Half of the screen shows before and half shows after.
- “Only this”: Turns on just the light you chose.

If you want to see a change before your viewers while streaming, turn on “Try first while live” under `⋯` at the top of the window. The preset you click shows only to you, and goes out on your stream when you click “Apply”.

## Save your lights {#save}

1. Click “Save this light” in the first box of the presets and type a name.
2. Under “What to save”, choose All, Avatar, or Room.
3. To include the color look, turn on “Save the effects too”.
4. Click “Save”.

Right-click a saved picture to rename it or add it to the hotbar.

## When your face is dark {#brightness}

Raise “Avatar brightness” under “Avatar lights”. If only the room is dark, raise “Room brightness” under “Scene lights”. To brighten even the shaded areas evenly, raise “Ambient”.

> 💡 Avatar lights follow your avatar. Scene lights stay where they are.

## Add a light {#add}

1. Click “Add light” under “Avatar lights”.
2. Click the light you want, such as a face light or rim light.

    ![Add light](img/g-174.png)

In the list, a light you add is named after its kind, such as “Spot” or “Softbox”. When there are several of the same kind, they get a number, such as “Spot 2”.

Lights such as photo lights, stage beams, neon, and lasers need {pro}.

To put an avatar light in the room, right-click its line and click “Move to scene lights”. To undo this, right-click it again and click “Move to avatar lights”.

For a light you set up with care, right-click its line and click “Save light as preset”. After that it appears under “Saved by me” in “Add light”.

## Move and aim a light {#aim}

1. With the Lights window open, drag the dot you see on screen. The light moves there.
2. Drag the round mark to set where it shines.
3. Click a row to see brightness, color, and distance beside it.

    ![Moving a light by dragging its dot](video/g-175.mp4)

To move lights while looking from above, open “Seen from above” and drag the dots. The avatar is in the middle. Double-click a dot to open that light's settings.

![Seen from above](img/g-176.png)

### Follow your avatar {#follow}

Click a light's row and open “Aim and follow”. Turn on “Follow position” to move the light with your avatar. Turn on “Look at target” to light your avatar from where it is.

### Spread and shadows {#shape}

- “Shape of the light”: Changes the kind of light: Directional, Point, or Spot. You also set the “Range” the light reaches and the “Cone angle” of a spot here. You can't change the kind of a light that has keys in the Motion Sequencer.
- “Shadow details”: Sets how dark shadows are and how soft their edges are.

### Group lights {#group}

In `⋯`, click “New group” and drag lights into it. You can change their brightness and direction all at once.

## Make moving lights {pro} {#animate}

Click a light's row and add pulse, flicker, or color cycle under “Movement and pattern”. Choose “Sound reaction” to make the light change with the music.

> ⚠️ Fast flashing light can trigger photosensitive seizures. By default, flashing is limited to three times a second.

## Catch light from your game {pro} {#game}

Turn on “Game light sync” and choose a screen. Your avatar's face gets brighter when the game does.

![An avatar catching the game's light](video/g-177.mp4)

Use “Influence” to set how much it catches.

## Connect to show lighting {#dmx}

Turn on “Art-Net 4 DMX” to move the app's lights from a lighting program, or to move stage lights with the app's lights.

## If something goes wrong {#trouble}

- Your face is washed out white: Several lights overlap. Turn them off one at a time and lower the brightness.
- Changing lights doesn't change your avatar: The avatar's creator has limited the light. If you see “Take the lights as they are”, turn it on.
- There's a warning next to the title: Many lights, shadows, light beams, or fog can make the picture stutter. Rest your pointer on the warning to see what to turn off. The room's own lights count too.
