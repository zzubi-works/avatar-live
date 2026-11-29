# Output

Send your avatar feed to OBS, Discord, Zoom, or VRChat, or set up Screen share.

## Which Method Should You Use?

| What you want to do | Feature to use |
|---|---|
| Add a transparent avatar to OBS on this PC | Spout2 |
| Send video to another PC over the network | NDI® |
| Use your avatar as a camera in video calls | Virtual camera |
| Send avatar arms and expressions to VRChat | VRChat OSC |
| Share a game and your avatar together | Screen share |
| Stream with a friend's avatar in one scene | [Remote Collaboration](09-broadcast.md#remote-collaboration) (Broadcast → Connections) |
| Save photos or MP4 recordings | [Photo & Recording](08-scene.md#photo--recording) (Studio → Photo & Recording) |

NDI® is a registered trademark of Vizrt NDI AB. [Official NDI website](https://ndi.video/)

## Stream

### Output Image

![Output resolution and frame-rate settings](img/guide-output-image.png)

| Setting | What it changes |
|---|---|
| Resolution | Pick from 720p, 1080p, 1440p, 4K, vertical, 21:9, or a custom size. Higher resolutions look sharper but demand more GPU power. |
| FPS | Controls the app's rendering frame rate. Spout2 and NDI output at this FPS; Virtual camera is fixed at 30fps; Screen share sets its own FPS on the Screen share tab. |
| Output target | Chooses whether to send your workspace Scene view or a specific studio camera. |

Basic outputs up to 1080p with a watermark; Pro outputs up to 4K with no watermark.

### Spout2

Sends video directly from Avatar Live to OBS on the same Windows PC.

![Spout2 Capture settings](img/guide-spout.png)

1. Close OBS and install the [OBS Spout2 plugin](https://github.com/Off-World-Live/obs-spout2-plugin/releases).
2. Reopen OBS.
3. In Avatar Live, enable Output → Stream → Spout2 Capture.
4. In OBS, open Sources → `+` → Spout2 Capture and pick Avatar Live.
5. For a transparent background, set Studio → Background → Transparent, and enable Composite with alpha in OBS.

| Control | What it does |
|---|---|
| Spout2 switch | Starts or stops Spout2 output. |
| Sender name | Sets the source name shown in OBS. |
| Send transparency | Includes background alpha transparency in the feed. |

Licensing terms for Spout2 and the OBS plugin are listed in the [Spout2 Notice](13-license.md#spout2).

### NDI

Streams video over your network to OBS or another app on a second PC. Supported on both Basic and Pro.

![NDI output settings](img/guide-ndi.png)

1. Close OBS on the receiving PC.
2. Install [DistroAV](https://github.com/DistroAV/DistroAV/releases) and the matching NDI Runtime version it requires.
3. In Avatar Live, turn on Output → Stream → NDI®.
4. On the receiving PC's OBS, open Sources → `+` → NDI Source and choose Avatar Live.

To preview without OBS, use [Studio Monitor from NDI Tools](https://ndi.video/tools/). Both PCs must be able to reach each other on the network.

Review license terms for NDI Runtime, NDI Tools, and DistroAV in the [NDI Notice](13-license.md#ndi).

### Virtual Camera

Exposes your avatar as a standard webcam inside apps such as Discord and Zoom.

![Virtual camera installation and output controls](img/guide-virtual-camera.png)

1. Click Install the virtual camera… to register the device (requires Windows administrator approval).
2. Turn on the Virtual camera switch.
3. Choose Avatar Live Camera from the camera list in your call app.

Virtual camera outputs steadily at up to 1920×1080, 30fps, without background transparency. If you moved the app folder or your folder path contains non-ASCII characters and apps cannot open the camera, click Register again as 'Avatar Live Camera'… on the card once, then completely quit the receiving app from the system tray and reopen it.

### VRChat OSC

Send the selected avatar's arms, upper body, and facial expressions to VRChat from Output → Stream → External output. Supported on both Basic and Pro.

![VRChat OSC and VMC output settings in External output](img/guide-vrchat-osc.png)

1. Turn on the VRChat OSC switch under Output → Stream → External output.
2. Confirm the address (`127.0.0.1`) and port (`9000`).
3. Enable OSC inside VRChat to receive motion from Avatar Live.

| Option | What it does |
|---|---|
| Use with VRChat Selfie Expression | When on, reveals Upper body, head and pelvis so Avatar Live works alongside VRChat Selfie Expression. When off, choose Arms and wrists and Packed arms, head and fingers. |
| Face expressions | Sends your avatar's facial expression parameters. |
| VRCFaceTracking (FT/v2) | Sends face parameters in VRCFaceTracking (FT/v2) format. |
| Fast updates (60 Hz) | Sends updates at 60 Hz when on, or 30 Hz when off. |

VRChat listens on port 9000. If Avatar Live's OSC input or [VRCFT face input](06-devices.md#vr-headset-face-tracking-vrcft) is using port 9000, turn it off or change its input port to 9002. In the same External output card, you can also enable VMC output (default port 39540) to send bones and blendshapes to other apps.

## Screen Share

Overlay your avatar, images, and text on top of a game or window to share in Discord and other apps. HDR displays are automatically tone-mapped to SDR brightness.

![Share status, sources, audio, and layout presets in Screen share](img/guide-share.png)

1. Open Output → Screen share.
2. Under Share status, pick your resolution, FPS (30 or 60), and the game or display to capture.
3. Arrange your avatar and sources under Sources and layout, then turn on the share switch.
4. In Discord's Screen Share → Applications tab, select Avatar Live Share Output.

### Layout Editor Workspace and Presets

Click the expand button at the top right of the Sources and layout preview (Edit the layout in a large view) to open the full Share layout workspace for sources, audio, precise placement, and layout presets.

![Share layout editor workspace](img/guide-share-workspace.png)

| Feature | What it does |
|---|---|
| Sources · Add source (Pro) | Drag the base screen, avatar, and extra sources (windows, displays, Image…, Text — up to 8 total) within one list to change layer order. Higher items appear in front. |
| Lock / Unlock | Click a row's lock icon or right-click and choose Lock so you do not accidentally drag or resize it in the preview. You can still adjust locked sources via numeric fields and alignment buttons. |
| Precise placement | In the large editor, set an Anchor point (3×3 grid) and enter exact `X`, `Y`, `W`, and `H` coordinates in output pixels. |
| Layout presets | Click `+ New preset` to save and recall avatar/source layouts and lock states in one click. Enable Include capture sources to save the source list as well. |
| Audio · Avatar Live sound | Mix game, desktop, or selected app audio together with Avatar Live sound (throws, liquid splashes, sound nodes, etc.) and adjust volume from 0% to 200%. |

To record the shared screen as an MP4 or capture it as a PNG, use Broadcast recording and Capture shared screen (Pro) under [Studio › Photo & Recording](08-scene.md#photo--recording).

### If Shared Audio Does Not Play

Shared audio cannot reach Discord if a virtual audio device is set as Windows' default playback or default communication device. When this happens, Avatar Live alerts you upon starting Screen share and displays the conflicting device name along with an Open Sound settings… button at the top of Output → Screen share. In Windows Sound settings, right-click your everyday headphones or speakers and set them as both Default Device and Default Communication Device.

If you see a prompt that no virtual audio device is installed, click Install virtual audio driver to install VB-Audio's VB-CABLE. VB-CABLE is third-party donationware; see the [VB-CABLE Notice](13-license.md#vb-cable) for licensing terms.

## Troubleshooting

- [Source missing in OBS or output looks black](12-troubleshooting.md#obs-and-video-output)
- [Shared game screen is black or has no audio](12-troubleshooting.md#screen-share)
- [Cannot connect to a remote collaboration session](09-broadcast.md#troubleshooting-connections)
