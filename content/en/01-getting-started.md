# Getting Started

Get up and running by loading your avatar, connecting your tracking devices, and sending your video to a streaming or call app.

## Installing and Running

1. Download the Avatar Live ZIP file from your BOOTH purchase history.
2. Extract all files to a folder of your choice.
3. Run `AvatarLive.exe` inside that folder.
4. On the activation screen, enter the code provided with your purchase and click Activate.

Windows 10 or 11 (64-bit) and a DirectX 11-compatible graphics card are required. Prepare a webcam to track your face and hands, and a microphone if you want your voice to move the avatar's mouth.

## Export Avatar

Convert an avatar from your Unity project into a `.vavatar` file for Avatar Live. If you already have a `.vavatar` or `.vrm` file, skip ahead to [1. Open Your Avatar](#1-open-your-avatar).

### Install the Exporter

1. Click the button below to add the repository to VCC or ALCOM, then confirm when the prompt appears.
2. Add Curious Bobby - Avatar Exporter to your avatar project.
3. Open that project in Unity.

<p><a class="btn btn-primary" href="vcc://vpm/addRepo?url=https%3A%2F%2Fraw.githubusercontent.com%2Fzzubi-works%2Favatar-exporter%2Fmain%2Findex.json">Add to VCC · ALCOM</a></p>

If the button does not open VCC, copy the URL below and paste it under Settings → Packages → Add Repository.

```text
https://raw.githubusercontent.com/zzubi-works/avatar-exporter/main/index.json
```

If you downloaded a `.unitypackage` instead, import it in Unity via Assets → Import Package → Custom Package….

### Create an Avatar File

1. In Unity's top menu bar, open Curious Bobby → Avatar Exporter.
2. Drag your avatar from the Hierarchy into the Avatar field.
3. Set the display name and output folder.
4. Click Export .vavatar.
5. When the export finishes, click Show File to open the folder containing the exported file.
6. Load that file via Open Avatar… in Avatar Live.

| Field | What it does |
|---|---|
| Avatar | Chooses the character to export. |
| Display name | Sets the name shown in Avatar Live's avatar list. |
| Expression clips | Includes selected expression animations. You can still export without any. |
| Output folder | Chooses where the exported `.vavatar` file is saved. |
| Export .vavatar | Builds the `.vavatar` file from the selected avatar. |
| Show File | Opens the folder containing the exported file. |

### Updating Your Avatar

After changing outfits, hair, or other parts in Unity, export the same avatar again. Load the new file in Avatar Live to apply your updated look right away.

### If Exporting Fails

- Make sure the avatar itself has no errors in Unity.
- Check that your authoring tools and Avatar Exporter are up to date, then export again.
- If the file exports but parts appear pink or missing, check the materials, shaders, and active state of those parts in the original Unity project.

Permitted streaming and sharing uses for avatars, outfits, and props follow each creator's terms. See [Avatars and Props](13-license.md#avatars-and-props) for details.

## 1. Open Your Avatar

![Start screen for choosing an avatar and startup devices](img/guide-launcher.png)

1. Click Open Avatar… or drag and drop your avatar file onto the window.
2. Select the character you want to use from the avatar list.
3. Click Start Avatar Live. If a scene list appears, pick the scene you want to start in.

| File type | How to open it |
|---|---|
| `.vavatar` | Open directly. |
| `.vrm` | Open directly. Both VRM 0.x and 1.0 are supported. |
| Unity avatar project | Export a `.vavatar` file with [Export Avatar](#export-avatar), then open it. |

## 2. Connect Your Tracking

![Devices panel for enabling your webcam and microphone](img/guide-devices.png)

1. Open Devices from the left menu.
2. Pick your camera from the webcam list and turn on its switch.
3. Look straight at the screen and click Recenter.
4. To move the mouth with your voice, pick a microphone and turn on its switch as well.

For iPhone or external trackers, see [Devices](06-devices.md).

## 3. Set the Background and Framing

![Main screen showing the sidebar menu and avatar together](img/guide-main.png)

- Outfits and expressions: Pick them in Avatar Menu on the left.
- Face and hand movement: Fine-tune them in Motion.
- Background and lighting: Configure them in Studio.
- Framing: Pick Face, Upper Body, or Full Body on the bottom camera toolbar.

Press F1 to hide the menus and view only the avatar. Press F1 again to bring them back.

## 4. Connect to Streaming Apps

| What you want to do | Where to open |
|---|---|
| Add your avatar to OBS on this PC | [Spout2](09-output.md#spout2) |
| Send video to OBS on another PC | [NDI](09-output.md#ndi) |
| Use your avatar as a camera in Discord or Zoom | [Virtual Camera](09-output.md#virtual-camera) |
| Send avatar arms and expressions to VRChat | [VRChat OSC](09-output.md#vrchat-osc) |
| Share a game and your avatar together | [Screen Share](09-output.md#screen-share) |
| Stream together with a friend's avatar | [Remote Collaboration](09-broadcast.md#remote-collaboration) |
| Make your avatar react to viewer events | [Broadcast](09-broadcast.md) |

Before going live, check the actual feed in OBS or on the receiving app. Your working view and your output camera framing can differ.

## Avatar Library

Manage your avatar files, pick a character, and choose your starting scene.

### Start Screen

![Avatar list and startup options on the start screen](img/guide-launcher.png)

| Button or item | What it does |
|---|---|
| Open Avatar… | Adds a `.vavatar` or `.vrm` file to the list. You can also drag and drop files onto the window. |
| Recent | Shows recently used avatars. |
| Folder | Shows avatar files in your chosen avatar folder. |
| Imported | Shows avatars imported into the library. |
| Avatar thumbnail | Selects the character to launch with. |
| Set as default | Marks the character to load when starting with the default avatar. |
| Preview | Lets you inspect the selected character before launching. |
| Scene list | Chooses which Studio scene to load on startup. |
| Start Avatar Live | Opens the main screen with the chosen avatar and scene. |

### Choose Startup Devices

![Camera, microphone, and launch controls on the start screen](img/guide-launcher-start.png)

- Camera: Turn on the switch to start the selected webcam automatically on launch.
- Microphone: Turn on to begin microphone lip sync automatically on launch.
- Face and hands: Pick the tracking method for each body part. You can change these later in Devices.

### Avatar for Next Launch

| Startup option | Behavior on next launch |
|---|---|
| Ask every time | Opens the start screen so you can pick an avatar. |
| Last used | Launches directly with the last avatar you used. |
| Default avatar | Launches directly with the avatar marked as default. |

### Switching Avatars While Running

![Avatar library opened from the main screen](img/guide-avatar-library.png)

1. Click your avatar's name in the top-left corner.
2. Select the avatar you want to switch to from the list.
3. Click Add an avatar file… to import a new file.

Use this list to swap out the active avatar. To place multiple characters in the same scene, use [Studio › Multiple Avatars (Pro)](08-scene.md#multiple-avatars-pro).

### If Startup Fails

Hold Shift while launching Avatar Live to open Safe Start, which leaves your webcam and microphone off. Once you have checked for device conflicts, turn them back on one by one in Devices.

## Main Screen

Pick settings from the panel on the left and watch your avatar update in the center view.

![Main screen layout](img/guide-main.png)

### Left Menu

| Menu | What you can do |
|---|---|
| [Avatar Menu](05-avatar-menu.md) | Toggle outfits, expressions, hand gestures, and saved poses. |
| [Devices](06-devices.md) | Connect webcams, microphones, iPhones, and trackers. |
| [Motion](07-motion.md) | Adjust face, body, hand, and held-controller movement. |
| [Studio](08-scene.md) | Set up backgrounds, lighting, rooms, objects, avatars, studio cameras, photos, and recordings. |
| [Output](09-output.md) | Configure OBS output, Virtual camera, VRChat OSC, and Screen share. |
| [Broadcast](09-broadcast.md) | Set up Twitch, CHZZK, SOOP, and Discord reactions, plus remote collaboration sessions. |
| [Settings](10-settings.md) | Configure window behavior, performance, language, Hotkeys, Stream Deck, MCP, and Updates. |

### Using the Settings Panel

- Card title: Click to expand or collapse detailed controls.
- Switch: Turns a feature on or off independently of expanding its card.
- Pin: Keeps the settings panel open even when you click outside it.
- Drawer width: Drag the outer edge of the panel to resize it, or double-click the edge to restore the default width.
- Reset this value to its default (`↺`): Click the `↺` button beside a slider, switch, or dropdown to reset that single value.
- Number fields: Type an exact value or drag the slider next to it.
- Drag card titles: Reorder cards to keep the ones you use most at the top.
- Top magnifying glass (`Ctrl+F`): Opens Find settings so you can search by name and jump straight to a setting.

### Camera Toolbar

![Bottom camera toolbar and framing controls](img/guide-camera-toolbar.png)

| Control | What it changes |
|---|---|
| Face, Upper Body, Full Body | Frames the selected avatar at the chosen shot size. |
| Saved views | Returns the camera to a saved position and angle. |
| Save current view | Saves the current camera framing. |
| Lock the camera | Prevents mouse input from moving the camera while the avatar keeps moving. |
| Field of view | Lower values zoom in tightly on the avatar; higher values show more of the surroundings. |
| Fixed, Free, Orbit | Changes how the mouse moves the camera in the work view. |

Scrolling the mouse wheel over the settings panel scrolls the controls; scrolling over the avatar view changes the camera distance. Hold `Alt + right-drag` to zoom smoothly without scroll-wheel steps (drag right or down to zoom in; drag left or up to zoom out).

#### Wind and Gravity (PhysBones)

Open the camera settings on the bottom camera toolbar to find Wind and gravity (PhysBones). Use it to add a gentle breeze to hair and clothing for photos or videos, or add extra downward pull so upright hair drapes naturally. It is off by default.

![Wind and gravity (PhysBones) in camera settings](img/guide-pb-wind.png)

| Control | What it changes |
|---|---|
| Wind strength | Higher values push PhysBones further in the wind direction. 0% means no wind. |
| Wind direction | Direction the wind blows relative to the avatar (0° back, 90° left, 180° front, 270° right). |
| Wind slope | Tilts the wind direction upward or downward. |
| Gusts · Gust speed | At 0%, wind pressure stays steady; higher values make it swell and ebb in waves. |
| Extra gravity | Pulls PhysBones further downward on top of their built-in gravity. |
| Pick PhysBones in the view | Overlays PhysBone lines on the avatar so you can pick directly which parts react to wind. |
| PhysBones in the wind | Toggle wind and gravity on or off by name, or click All on to restore every bone. |

When Pick PhysBones in the view is active, bones affected by wind appear in cyan and excluded bones appear in coral. Click a bone to toggle it, or click and drag across multiple bones to toggle them together, then press `Done` or `Esc` to finish. You can exclude parts such as chests or ears where wind looks unnatural, and your selections save automatically. Wind does not affect PhysBones you are grabbing with the mouse or holding in a fixed pose.

### Work View and Output View

| View | Who sees it | What happens when you move it |
|---|---|---|
| Scene view | Your workspace view while editing | Moves your editing viewpoint. If Scene view is selected as the output target, your stream view moves with it. |
| Studio camera | Viewers watching the chosen output camera | Framing follows that studio camera's own settings. |

To edit lighting or props without disturbing your live framing, set a [Studio camera](08-scene.md#camera-pro) as your output target.

### Common Controls

| Control | Result |
|---|---|
| F1 | Hides the UI menus. Press again to show them. |
| Alt + right-drag | Zooms the camera smoothly without wheel steps. |
| Ctrl+S | Saves the current scene. |
| Ctrl+Z · Ctrl+Y | Undoes or redoes supported edits across posing, placement, lighting, and effects. |
| Ctrl+F | Opens Find settings to search menus and controls. |
| Top Reset button | Resets tracking, hand poses, and physics. |
| Bottom-left power button | Exits Avatar Live. |

Reset all affects a wider range of settings, including outfits and avatar position. If your hair simply got tangled, try the regular Reset button first.

## Editions and Exiting

Basic is for personal, private use, while Pro is for streaming, publishing videos, and commercial use. See [Editions and Licenses](13-license.md) to compare editions.

Use the power button at the bottom left to quit the app. If the window's Close button (`X`) is set to hide to the system tray, closing the window leaves your output running in the background. You can change the `X` button behavior in Settings → Window.
