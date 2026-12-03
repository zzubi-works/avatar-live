# Studio

Arrange backgrounds, lighting, rooms, and objects, manage studio cameras, and save scenes. Screen color grading and lens effects are covered in [Effects](#effects).

## Scene

### Avatar Placement

![Avatar position, rotation, and scale settings](img/guide-studio-avatar.png)

| Control | What it changes |
|---|---|
| Position X | Moves the avatar left or right. |
| Position Y | Moves the avatar up or down. |
| Position Z | Moves the avatar forward or backward. |
| Rotation | Turns the direction the avatar faces. |
| Size | Scales the avatar larger or smaller in the scene. |
| Brightness | Adjusts the brightness applied to the avatar. |
| Back to the centre | Returns the avatar to the default position. |

#### Multiple Avatars (Pro)

Click Add avatar to place additional characters in the same scene. Select an avatar and change the active control target to switch which character receives your tracking input.

- Copy motion: Moves multiple avatars together using the same tracking input.
- Lip sync all: Drives the mouths of all avatars together.
- Lip sync main: Drives only the main controlled avatar's mouth.
- Lip sync off: Disables shared lip sync.

### Posing (Pro)

![Posing controls for creating custom poses](img/guide-posing.png)

1. Turn on Posing mode under Studio → Posing.
2. Select a bone to rotate it with the rotation ring, or switch to the Move tool (`W`) to drag its axis arrows.
3. Click Done to save the pose.
4. Apply the saved pose from the Poses card in Avatar Menu.

| Control or button | Result |
|---|---|
| Select and rotate bone (`E`) | Rotates the selected joint with the rotation ring (hold `Ctrl` for 15° increments). |
| Move along axis (`W`) | Shows X, Y, and Z arrows on the selected bone without leaving Posing mode. Drag an arrow to move along that axis (hold `Ctrl` for 1 cm increments). |
| Drag hands or feet | Moves the end point so the arm or leg follows naturally. |
| Alt + drag | Rotates the direction the elbow or knee points. |
| Symmetry | Mirrors edits onto the opposite side. |
| Flip left / right | Mirrors the entire pose horizontally. |
| Lock | Locks the selected bone so tracking and animations cannot move it. |
| Feet on floor | Aligns the avatar's feet with the floor. |
| Done | Saves the pose you created. |
| Discard | Exits Posing mode without applying your edits. |

While holding a saved pose, the torso and limbs still move subtly with your Breathing and sway settings, while the hands and feet stay naturally anchored.

#### Pose Library (Pro)

![Pose library for browsing and applying pose files](img/guide-pose-library.png)

1. Open Studio → Posing → Pose library.
2. Select the folder containing your `.anim` files.
3. Click a pose thumbnail to apply it.
4. Click Release to return to normal tracking.

Use search and favorites to find poses quickly, and toggle Allow tracking to save per-pose tracking permissions (if no tracking input is active yet, a notice appears). Click Edit motion to edit and save a new motion in Motion Sequencer without overwriting the original file.

#### Motion Sequencer and Motion Player (Pro)

Open Motion Sequencer and Motion Player from the Studio → Posing card to build timeline-based animations and play them across multiple avatars in sync.

![Motion Sequencer for editing timeline motions](img/guide-motion-sequencer.png)

- New motion (`+` button): Starts a fresh 30-second sequence under a new name with one track for each loaded avatar (never overwrites existing files, and `Ctrl+Z` restores your previous motion).
- Export .anim · Export .vmd: Under Playable files, export `.anim` clips (for Unity and the Node editor's animation node, including facial shape keys) or `.vmd` files (for MMD, converting VRM expressions to standard MMD morphs and the first directional light into lighting motion).
- Camera track: Capture camera viewpoint keyframes with Key camera and preview them with Follow track. Moving the camera with your mouse or picking a viewpoint while editing automatically pauses Follow track.
- Expression and timeline editing: Adjust blendshape sliders grouped by mesh with shape search, nudge selected keys one frame at a time with `Alt + ←/→`, drag loop-range endpoints and markers on the ruler (`Alt + click` or right-click to delete), play in reverse with Play backwards (`Shift + Space`), use Save the room too, and animate lighting and prop motion tracks.
- Motion Player: Plays a saved sequence (`.avsequence`) across multiple avatars in the scene on a shared clock (including Play backwards). Turn on Live face per avatar to drive eyes and jaw with live face tracking, or turn it off to play the sequence values as authored. Pick a Look-at target to keep gazing at it during playback, and use Saved places, Camera track, and Use its room to apply the sequence's full setup together.

### Objects (Pro)

Place text, images, shapes, and `.vprop` 3D models in your scene or attach them to an avatar.

![Objects and props library](img/guide-props.png)

- Add object: Adds text, images, shapes, or 3D props.
- Fixed to the world: Keeps the object in place even as the avatar moves.
- Attach to avatar or bone: Moves along with the body, hand, or head.
- Offset: Shifts or rotates the object relative to its attachment point — handy for lining up held items.
- Avatar-owned: Travels with the avatar when you switch scenes.
- Studio-owned: Stays inside the current scene.

Usage rights for props and avatars follow each original creator's terms. See [Avatars and Props](13-license.md#avatars-and-props) for details.

### Room

![Room presets and placement controls](img/guide-room.png)

Use the Pack dropdown to choose Built-in rooms, purchased DLC room packs, or My rooms, then pick a room from the grid. Adjust position, rotation, and scale to align the room with your avatar.

- My rooms (Pro): Click `+` (Add a room) beside the Pack dropdown to import an `.fbx` or `.vprop` model as your own room (you can also register one via Use as a room in the Objects menu). Custom rooms you import are not transmitted to participants in remote collaboration sessions.
- Room sky: Opening a room that includes a sky applies its matching Room sky automatically, and you can also select any room's sky under Studio → Background → Sky.

For additional rooms bought on BOOTH, see [DLC Room Packs](#dlc-room-packs).

### DLC Room Packs

Purchasing add-on (DLC) room packs on BOOTH adds new rooms to Studio's room list, including a Japanese alley (day and night), Japanese apartment, school pool, showroom gallery, classrooms, coworking office, and more.

| Edition | DLC rooms | Built-in rooms · My rooms (FBX) · room editing |
|---|---|---|
| Basic + DLC | Available | Not available |
| Pro + DLC | Available | Available |

DLC rooms appear in the list only after you register your DLC purchase.

#### Buying and Registering in the App

1. Purchase the DLC room pack on BOOTH. It is a separate item from your Avatar Live license.
2. Open Settings → License in the app.
3. Click Enter another code and enter your BOOTH order number.
4. Once the confirmation notice says the rooms are unlocked, you are ready. Your existing license remains unchanged.

Each purchase is for one PC and can be transferred to another PC once.

#### Downloading Rooms

![Room list and placement controls](img/guide-room.png)

1. Open Studio → Room.
2. Rooms you have not downloaded yet display Download and their file size. Click a card to start downloading.
3. Once the progress bar completes, the room opens in your scene.

Click `×` while downloading to pause, and click the card again to resume. Downloaded rooms work identically to built-in rooms.

| On a downloaded room card | What it does |
|---|---|
| Right-click → Delete | Removes the room files from your PC. Your license remains, so you can re-download it anytime. |
| Update badge | Indicates a newer version is available. Right-click → Update to download it. |

#### What Changes When You Choose a Room

DLC rooms come with the lighting and atmosphere of their original scenes.

- Choosing a room applies its ambient light, reflection intensity, fog, and Room sky once to Studio. Afterward, you can adjust them freely in your scene settings.
- Lamp lights: Toggle every light in the room on or off with the Lamp lights switch, adjust overall Brightness, or toggle lights selectively by area.
- Lights the avatar too: On by default. Room lamps illuminate your avatar as well; turning it off restricts room lamps to the room and objects so you can light the avatar purely through [Lighting](#lighting).
- Room look: Applies the pack's light bounce, corner contact shadows, and reflections. Contact shadows in Room look affect walls, floors, and furniture without darkening your avatar's face or skin.
- Room lighting settings save with the scene alongside the room.

#### Walls Blocking the Camera

Enable Hide what blocks the camera to visually hide walls — and props mounted on them — that sit between the output camera and your avatar, while preserving their shadows and lighting. On by default.

#### Tips

- Large rooms such as the alley may take a moment to open the first time.
- The coworking office opens right among the desks inside the office.
- The avatar starts at the spot defined by the pack and can be repositioned with position, rotation, and size controls.

### Camera (Pro)

![Camera list and settings for the selected studio camera](img/guide-studio-camera.png)

1. Click `+` under Camera → Studio camera to create a camera.
2. Click the camera's name to expand its settings.
3. Adjust its target, position, aim, and lens.
4. Select that camera as your output target.

Turn on Grab to show the camera in the scene view so you can move and rotate it like an object. Both Grab and Put on the current view appear on the first row of camera settings and in the camera's `⋯` menu; click Put on the current view to copy your current workspace framing directly onto the camera. Use the single Preview switch to show or hide the broadcast preview.

#### Position Mode

![Camera position mode and follow target](img/guide-camera-position.png)

| Mode | How the camera moves |
|---|---|
| Stays in place | Stays at its fixed coordinates even when the avatar moves. |
| Follow avatar | Attaches directly to the selected bone or point. Picking the head may place the camera inside it. |
| Follow at a distance | Maintains a set X, Y, and Z offset from the target as it moves. |
| Orbit avatar | Orbits around the target at a fixed radius. Change the ring angle for front or side shots. |

- Follows: Picks the avatar and reference point (head, body, etc.) to follow.
- Distance X, Y, Z: Sets how far left/right, up/down, and forward/back the camera sits from the target.
- Smoothing: Higher values follow more gently to reduce jitter; lower values respond immediately.

#### Turn Style

| Option | Behavior when the avatar turns |
|---|---|
| World space | Keeps the camera's offset direction fixed relative to the scene. |
| Loose follow | Trails behind the target as it moves. |
| Turn with the avatar (stay upright) | Follows left/right turning while keeping the horizon level. |
| Turn and tilt with the avatar | Follows left/right and up/down rotation without head roll. |
| Lock to target | Rotates fully with the target, including head tilt. |

Turn style only controls where the camera sits. To keep the face framed continuously, configure Aim Mode below as well.

#### Aim Mode

![Camera aim and lens settings](img/guide-camera-aim.png)

| Mode | Where the lens points |
|---|---|
| Fixed | Keeps aiming in a fixed direction. |
| Follow target facing | Turns with the direction the target faces. |
| Look at it | Continuously points at the chosen face or target point. |
| First person | Looks from the character's point of view relative to the starting angle. |
| Frame it | Rotates the camera so the target stays at a chosen spot on screen. |

- Look-at offset: Shifts the focus point on the target along X, Y, and Z.
- On screen: 0.5 horizontally and vertically is dead center. Change these values to position the avatar elsewhere in the frame.
- Aim smoothing: Higher values pan the lens gently; lower values track immediately.

#### Lens and Transitions

| Control | What it changes |
|---|---|
| Field of view | Lower values zoom in like a telephoto lens; higher values widen the shot. |
| Orthographic size | Higher values show a wider area, making the avatar appear smaller. |
| Near clip plane | Hides objects closer than this distance. Raising it too much can clip faces or props. |
| Far clip plane | Hides objects farther than this distance. |
| Aspect ratio | Changes the frame shape, such as landscape streaming or vertical video. |
| Shake intensity | Higher values add stronger handheld camera shake. 0 disables shake. |
| Shake speed | Higher values make camera shake faster. |
| Cut | Switches instantly to another camera. |
| Crossfade | Blends smoothly between cameras over the transition duration, including transitions between Scene view and a studio camera. |

#### Director and Multiview

![Director mode and Multiview settings](img/guide-camera-multiview.png)

- Director mode: Switches between studio cameras to direct your live feed. While directing a camera output, the workspace Scene view renders lighter to reduce PC load, while Spout2, Virtual camera, recordings, and screen share keep full quality and frame rate.
- Multiview: Displays live previews of multiple cameras in one grid. Enable it with its own switch.
- Grid: Increasing the grid size shows more cameras at once in smaller tiles.
- Downsampling: Higher values lower preview resolution to save GPU load.
- Refresh rate: Lower values make previews update less frequently to reduce PC load.
- Auto switching: Picks the next camera using tags and weights. Cameras with weight 0 are skipped by automatic switching.
- Per-camera Spout2: Outputs a specific camera to OBS under its own sender name (up to 3 additional outputs).

### Saving Scenes

![Scene list and save button](img/guide-scenes.png)

1. Arrange your background, lighting, avatar, and cameras as you want them.
2. Click Save on the Scenes card or press `Ctrl+S`.
3. Click the saved thumbnail anytime later to restore that complete setup.

Scenes also remember avatar positions and poses so everything returns exactly as you saved it. Switching avatars inside a scene sets the new avatar as that scene's avatar, and Avatar Live prompts before overwriting or leaving unsaved changes.

| Control | What it does |
|---|---|
| New scene | Creates a new scene layout. |
| Save (`Ctrl+S`) | Saves the current arrangement and settings. |
| Thumbnail | Loads that saved scene. |
| Search | Filters scenes by name. |
| ⋯ menu | Opens scene actions such as Rename and Duplicate. |

### Background

![Background type options](img/guide-background.png)

| Option | Visible result |
|---|---|
| Color | Fills the background with a solid color. |
| Green | Provides a chroma-key backdrop for OBS. Pick a color that contrasts with your outfit. |
| Transparent | Outputs an alpha background for Spout2 and NDI. The receiving app must also enable alpha compositing. |
| Image | Uses a PNG or JPG picture as the backdrop. |
| Sky | Uses a sky environment or a Room sky from your room packs. |

Zoom scales the background image, while horizontal and vertical position move it around the frame. Turning on Fill crops the edges while preserving aspect ratio to fill the screen.

Camera-screen overlays are located in the Studio → [Photo & Recording](#photo--recording) tab.

### Lighting

![Lighting presets and individual light settings](img/guide-lighting.png)

Pick an overall look from the presets, then select individual lights to fine-tune them. Applying a lighting preset changes only the lights while leaving your scene's ambient light, effects, and sky untouched. Preset groups collapse by category, with your custom saved presets at the top.

| Control | What it changes |
|---|---|
| Intensity | Higher values brighten the light. Too high can blow out skin and hair highlights. |
| Color | Sets the color of the light cast onto the avatar. |
| Color temperature | Lower values shift warmer (orange); higher values shift cooler (blue). |
| Range | Extends how far point and spot lights reach. |
| Spot angle | Narrower angles focus on one spot; wider angles light a broader area. |
| Shadow strength | Higher values make shadows darker. |
| Shadow softness | Higher values soften shadow edges. |
| Ambient light | Brightens areas not struck directly by lights. |

Click the `↺` button beside any slider or field to reset that single value, and use `Ctrl+Z` / `Ctrl+Y` to undo or redo changes made on the Lights card.

#### Position and Target

![Light position, direction, and target controls](img/guide-light-detail.png)

- Follow position: Moves the light along with an avatar or bone.
- Look at target: Aims the light toward a chosen target.
- Smoothing: Higher values ignore small target jitters.
- Light groups: Groups multiple lights to adjust their position, rotation, and brightness together.
- Volumetric spot · lighting effects (Pro): Adds light beams in the air as well as screen-reactive or animated lighting effects. Open any effect's `⋯` or right-click menu and click Reset Effect to restore just that effect to default.

### Effects

Open Studio → Effects. Click an effect's heading to expand its sliders, and toggle the switch on the right to apply it.

![Post effect, Ambient occlusion, and Post-processing cards in Effects](img/guide-effects.png)

| Group | Editions |
|---|---|
| Post-processing | Basic · Pro |
| Post effect | Pro |
| Ambient occlusion | Pro |

Bloom and Depth of Field appear in both Post-processing and Post effect. Start by enabling one group at a time to compare results. Click `↺` on any row to reset that single value; click a group heading's reset icon to reset just that group; or click Reset at the bottom to reset all effects (`Ctrl+Z` undo is supported).

<nav class="effect-index" aria-label="Jump to an effect" markdown="1">

[Anti-aliasing](#anti-aliasing) · [Bloom](#bloom) · [Color grading](#color-grading) · [Vignette](#vignette) · [Film grain](#film-grain) · [Chromatic aberration](#chromatic-aberration) · [Depth of field](#depth-of-field) · [Motion blur](#motion-blur)

Pro: [Color and tone](#color-and-tone) · [Sharpening and dithering](#sharpening-and-dithering) · [Flares](#anamorphic-flares) · [Lens dirt](#lens-dirt) · [Night vision](#night-vision) · [Blur](#blur) · [Pixelation](#pixelation) · [Ambient occlusion](#ambient-occlusion-pro)

</nav>

#### Post-processing

Adjust core color balance, glow, and camera lens effects.

##### Anti-aliasing

![Anti-aliasing method selector](img/guide-post-aa.png)

Smooths jagged edges along hair and clothing silhouettes.

| Option | Visible difference |
|---|---|
| Off | Disables edge smoothing. |
| FXAA | Lightweight smoothing that may slightly soften fine textures. |
| SMAA | Cleans up jagged edges while preserving finer detail. |
| TAA | Stabilizes edges over time, though fast motion can show slight ghosting. |

##### Bloom

![Bloom intensity, threshold, and diffusion controls](img/guide-post-bloom.png)

Adds a soft glow around bright hair highlights and emissive accessories.

| Control | Effect of increasing it |
|---|---|
| Intensity | Strengthens the glow. |
| Threshold | Limits glow to brighter pixels. Lowering it lets ordinary surfaces glow too. |
| Soft knee | Smooths the transition around the brightness threshold. |
| Diffusion | Spreads the glow across a wider radius. |
| Anamorphic ratio | Stretches the glow horizontally or vertically. |
| Color | Sets the tint of the glow. |

##### Color Grading

![Exposure, contrast, saturation, temperature, and tint controls](img/guide-post-color.png)

| Control | What it changes |
|---|---|
| Exposure | Higher brightens the entire frame; lower darkens it. |
| Contrast | Widens the gap between highlights and shadows. |
| Saturation | Makes colors richer; lowering it approaches grayscale. |
| Temperature | Lower values look cooler; higher values look warmer. |
| Tint | Shifts color balance between green and magenta. |

##### Vignette

![Vignette intensity, smoothness, and roundness controls](img/guide-post-vignette.png)

Darkens the outer edges of the frame to draw focus toward the center.

- Intensity: Higher values make the edges darker.
- Smoothness: Higher values widen the fade gradient.
- Roundness: Adjusts the shape of the darkened border.
- Color: Sets the color blended around the edges.

##### Film Grain

![Film grain intensity and particle size controls](img/guide-post-grain.png)

Adds subtle film-style texture to the image.

- Intensity: Makes grain more prominent.
- Size: Makes individual grain particles larger.
- Colored: Uses colored grain instead of monochrome.

##### Chromatic Aberration

![Chromatic aberration controls](img/guide-post-chromatic.png)

Splits red, green, and blue near high-contrast edges for a classic lens fringing look. Higher intensity widens the color split.

##### Depth of Field

![Auto face focus, aperture, and lens controls](img/guide-post-dof.png)

Keeps the face sharp while softly blurring the foreground and background.

| Control | What it changes |
|---|---|
| Auto face focus | Automatically tracks focus onto your moving face. |
| Focus distance | Sets the sharp focus distance manually when auto focus is off. |
| Aperture | Lower f-numbers produce stronger foreground and background blur. |
| Lens | Longer focal lengths blur out-of-focus areas more strongly. |
| Blur quality | Produces smoother blur at a higher GPU cost. |

If the f-number is too low or the focus distance does not match the face, the face itself can blur.

##### Motion Blur

![Motion blur shutter angle and sample count controls](img/guide-post-motion.png)

Adds motion streaks to fast movement.

- Shutter angle: Higher values create longer trails.
- Sample count: Higher values make trails smoother at a higher GPU cost.

#### Post Effects (Pro)

An additional Beautify-powered camera effects suite, shown as Post effect in the app.

##### Color and Tone

![Color and tone settings in Post effect](img/guide-fx-color.png)

| Control | What it changes |
|---|---|
| LUT | Applies a preset color-look filter. |
| LUT intensity | Increases the strength of the chosen LUT. |
| ACES tonemapping | Reshapes how highlights and shadows roll off. |
| Saturation | Boosts color richness. |
| Contrast | Adjusts the separation between light and dark tones. |
| Brightness | Adjusts overall image brightness. |
| Tint color · intensity | Blends a chosen tint over the frame. At intensity 0, the tint is hidden. |

##### Sharpening and Dithering

![Sharpening and dithering controls](img/guide-fx-sharpen.png)

- Sharpen: Crisps up edges. 0 turns it off; setting it too high can make outlines look harsh.
- Dithering: Adds fine noise to hide color banding in smooth background gradients.

##### Bloom

![Post effect bloom distance attenuation and high-quality settings](img/guide-fx-bloom.png)

- Intensity: Strength of the glow.
- Threshold: Higher values restrict bloom to brighter highlights.
- Tint · intensity: Color and strength added to the glow.
- Distance attenuation: Reduces bloom on distant surfaces.
- Near attenuation distance: Range where bloom fades out close to the camera.
- High quality: Improves bloom quality at higher GPU load.

##### Anamorphic Flares

![Anamorphic flare intensity, spread, and direction controls](img/guide-fx-flares.png)

Creates elongated lens flare streaks radiating from bright highlights.

- Intensity: Brightens the flare streaks.
- Threshold: Higher values restrict flares to brighter highlights.
- Spread: Lengthens how far the streaks extend.
- Vertical: On produces vertical streaks; off produces horizontal streaks.
- Tint · intensity: Sets the color and strength of the streaks.

##### Depth of Field

![Post effect depth of field focus and bokeh settings](img/guide-fx-dof.png)

- Focus on the head: Tracks focus automatically onto the avatar's head.
- Focus distance: Sets the sharp distance manually when auto focus is off.
- Focus speed: Higher values refocus faster on moving subjects.
- Lens · aperture: Controls how quickly areas fall out of focus.
- Bokeh: Shapes blurred bright highlights into glowing circles.
- Bokeh threshold: Higher values limit bokeh to brighter highlights.
- Bokeh intensity: Controls bokeh circle brightness.

Turning on Blur below automatically disables this Depth of Field effect.

##### Chromatic Aberration

![Post effect chromatic aberration intensity and smoothing](img/guide-fx-chromatic.png)

- Intensity: Widens color fringing along edges.
- Smoothing: Softens the transition across the frame.

This effect is automatically disabled when using a transparent background.

##### Lens Dirt

![Lens dirt texture and intensity settings](img/guide-fx-dirt.png)

Overlays subtle lens smudges over bright highlights.

- Texture: Picks a dirt pattern. None disables the effect.
- Intensity: Makes smudges more visible.
- Threshold: Brightness required to reveal the smudges.

##### Vignette

![Post effect vignette settings](img/guide-fx-vignette.png)

- Color: Sets the border tint.
- Edge fade: Controls how strongly the edges darken.
- Blink: Simulates eyelids closing across the frame.

##### Night Vision

![Night vision switch and tint color](img/guide-fx-night.png)

Gives the scene a night-vision camera look in your chosen color. Turn on the switch and pick a tint color.

##### Blur

![Full-screen blur controls](img/guide-fx-blur.png)

Blurs the entire frame. Higher intensity blurs more heavily. To keep the face sharp while blurring the background, use Depth of Field instead.

##### Pixelation

![Pixelation switch and pixel size settings](img/guide-fx-pixelate.png)

Turns the frame into square pixels. Raising pixel size creates a chunkier mosaic.

#### Ambient Occlusion (Pro)

![Ambient occlusion radius, intensity, and quality settings](img/guide-fx-hbao.png)

Powered by HBAO, adds soft contact shading where surfaces meet — such as under the chin, inside clothing folds, and in room corners. Facial blush and transparent accessories are protected from unwanted darkening.

| Control | Effect of increasing it |
|---|---|
| Radius | Spreads contact shading over a wider distance. |
| Maximum radius | Raises the maximum screen-space range used for shading. |
| Intensity | Darkens contact shadows. |
| Color | Changes the shadow tint. |
| Quality | Produces smoother shading at a higher GPU cost. |

If areas around the eyes or nose look overly dark, lower Intensity or Radius.

#### Before and After Comparison

These examples show the same avatar and framing with actual effect settings toggled on and off.

<div class="effect-pair" markdown="1">

![Bloom off](img/guide-example-bloom-off.png)

![Bloom on](img/guide-example-bloom-on.png)

</div>

<div class="effect-pair" markdown="1">

![Depth of field off](img/guide-example-dof-off.png)

![Strong depth of field applied](img/guide-example-dof-on.png)

</div>

<div class="effect-pair" markdown="1">

![Vignette off](img/guide-example-vignette-off.png)

![Vignette on](img/guide-example-vignette-on.png)

</div>

<div class="effect-pair" markdown="1">

![Default color grading](img/guide-example-color-off.png)

![Desaturated color grading](img/guide-example-color-on.png)

</div>

<div class="effect-pair" markdown="1">

![Pixelation off](img/guide-example-pixel-off.png)

![Pixelation on](img/guide-example-pixel-on.png)

</div>

### My Expressions

The same My expressions card from Avatar Menu is available here as well. See [My Expressions](05-avatar-menu.md#my-expressions) to learn how to create custom expressions.

## Photo & Recording

The Studio → Photo & Recording tab brings together Camera screen, Photo, Studio recording, and Broadcast recording in order.

![Photo saving and Capture broadcast controls](img/guide-photo-record.png)

- Camera screen (Pro): Adds phone or camcorder-style viewfinder overlays along with custom aspect ratios and Look styles. Even with Look turned on, photos capture the exact framing and pose shown in the window.
- Photo: Saves the current scene as a PNG. All editions support 1080p, 1440p, 4K, 8K (`7680×4320`), and custom resolutions (`64` to `7680` × `64` to `4320`, within what your GPU VRAM allows), so images stay crisp even after cropping.
- Capture broadcast: Click the button below the Photo card (or trigger the Capture broadcast screen hotkey) to save the current broadcast feed as a PNG in your `Pictures/Avatar Live` folder. Works even when the window is hidden to the system tray, on both Basic and Pro.

![Studio recording and Broadcast recording settings](img/guide-broadcast-record.png)

- Studio recording (Pro): Records your Studio output as a standard MP4 video. You can independently toggle Mic sound and App sound (Avatar Live's own audio such as throws, liquid splashes, and sound nodes; on by default).
- Broadcast recording (Pro): Records the combined screen-share output (game, avatar, and layers) as an MP4 video. If the target game feed is not captured yet, it displays waiting and begins recording the moment the game appears.
- Capture shared screen (Pro): Click the button below the Broadcast recording card (or trigger the Capture shared screen hotkey) to save a PNG snapshot matching your shared layout (game, avatar, and layers) to your `Videos/Avatar Live` folder. Works even when hidden to the tray.
