# Troubleshooting

Start with the section matching your issue. If you are not sure where a setting lives, search for its name with the top magnifying glass (`Ctrl+F`).

## Startup and Avatars

| Symptom | What to try first |
|---|---|
| Startup fails or freezes | Hold Shift while launching to open Safe Start with the webcam and microphone disabled. |
| App reports modified files | Extract the original ZIP downloaded from your store into a clean folder and run it from there. **If it appears on every launch after the first run of 4.0.0,** delete `AvatarLive_Data\Plugins\x86_64\VuplexWebViewChromium\log-chromium.txt` in the install folder, start the app, and update to 4.0.1 from the in-app update (fixed in 4.0.1). |
| Avatar is not visible | Reset framing using Face, Upper Body, or Full Body on the bottom camera toolbar. |
| Some parts look pink | Check the materials and shaders in the original Unity project, then re-export. |
| Hair or clothes look tangled | Click the top Reset button. |

## Face and Hands

| Symptom | What to try first |
|---|---|
| Webcam will not turn on | Check whether another app is already using the camera. To share it with other apps, enable Use the webcam in other apps too under Devices › Webcam. |
| Avatar Live Webcam does not appear in other apps | Run Install the virtual camera… again under Output › Stream › Virtual camera, then completely restart the receiving app. |
| Avatar does not move | Under Devices → Tracking sources, confirm each body part is assigned to the device you actually connected. |
| Face points the wrong way | Look straight ahead and click Recenter. |
| Winking does not work | Switch blinking to Separate blinking. |
| Expressions look too strong or too weak | Run Automatic face setup or fine-tune sensitivity under Face adjustment. |
| Fingers jitter | Increase Steadiness slightly. |
| Arms twist when reaching forward | Turn off experimental Estimate depth and compare with Legacy arm mode. |
| Avatar does not enter AFK pose | Assign an AFK pose and check the Wait duration under Avatar Menu → Default & AFK pose. |
| iPhone or VMC shows connected, but no data arrives | Click Allow in firewall if shown on the card. If "Block all incoming connections" is enabled, turn it off in Windows Security. |
| VR headset face tracking (VRCFT) does not work | Make sure VRChat is closed, then restart VRCFaceTracking once. Also check for port 9000 conflicts with OSC input or VRChat OSC output. |
| VMC pose looks misaligned | Verify input status and recalibrate with T-pose or Align. |

## OBS and Video Output

| Symptom | What to try first |
|---|---|
| Spout2 Capture is missing | Install the OBS Spout2 plugin and restart OBS. |
| NDI Source is missing | Install DistroAV and the NDI Runtime version it requires. |
| Background looks black instead of transparent | Set Studio → Background to Transparent and enable Composite with alpha in OBS. |
| Feed disappears after changing Sender name | Re-select the new sender name in your OBS source properties. |
| Virtual camera is missing or will not open | Click Install or Register again under Output › Stream › Virtual camera, then fully quit the receiving app from the system tray and reopen it. |
| My work view and broadcast framing differ | Check whether Output target is set to Scene view or a Studio camera. |

See [Output](09-output.md) for complete installation steps.

## Screen Share

- Missing in Discord: Turn on Screen share, then look for Avatar Live Share Output in Discord's Applications tab.
- Game screen looks black: Switch the game to borderless windowed mode.
- No shared audio: If a virtual audio device is set as Windows' Default Device or Default Communication Device, Output → Screen share shows a notice with an Open Sound settings… button. Set your everyday headphones or speakers as both Default Device and Default Communication Device. If prompted about a missing virtual audio driver, see the [VB-CABLE guide](13-license.md#vb-cable).
- Call audio echoes back: Check whether Discord itself is included among the shared audio apps.

## Remote Collaboration

Collaboration sessions live at the bottom of Broadcast → Connections. First verify that the host's server is turned on and that the address, port, and password match. If a friend on another network cannot connect, expand the port-forwarding and firewall sections under [Troubleshooting Connections](09-broadcast.md#troubleshooting-connections).

If another participant shows as a substitute avatar, check avatar viewing and data-sharing consent. Keep a substitute avatar selected for models that do not permit transfer.

## When Broadcast Integration Does Not Work

Broadcast integration is currently in beta. If live events arrive but your avatar does not respond, check each item in order:

1. Under Broadcast → Connections, confirm the platform card shows Connected. If your login expired, toggle the switch off and back on to sign in again.
2. Under Broadcast → Interactions, confirm the rule's switch is on and that trigger thresholds (such as minimum amount or reward title) match.
3. Click `▶` on the rule to run a test. If even the test does not fire, check the action fields (for example, make sure objects or images are not empty).
4. Identical events do not re-trigger while inside the rule's cooldown window.
5. For Discord, Avatar Live must be running and the channel must appear in Linked channels. If friends see a message that it is off, either Avatar Live or the Discord switch is off.

If it still does not work, send a report right after the issue happens via Settings → Diagnostics → Send an error report. The report includes diagnostic details that help trace the cause:

- Per-platform and Discord connection history (disconnect reasons and codes), login scopes, subscription responses, and failed requests
- The 16 most recent events, along with what each Simple setup rule or node graph did for each event (or why it skipped it)

> 🔒 Tokens, auth headers, cookies, codes, session keys, order numbers, email addresses, and file paths are masked in diagnostic data. Reports are sent only when you choose to submit them.

## When Performance Is Slow or the Image Is Blurry

1. Lower your output resolution and FPS.
2. Reduce the Multiview refresh rate and grid count.
3. Turn off per-camera Spout2 outputs you are not using.
4. Disable demanding effects one by one, such as Ambient occlusion, Depth of field, and volumetric lighting.
5. If the whole image looks hazy, check Bloom intensity, Bloom threshold, and Blur.

## If the Problem Persists

Open Settings → Diagnostics → Send an error report and describe:

- Which buttons you clicked or settings you changed
- What looked wrong or unexpected
- Your tracking devices and avatar file type
- The steps to reproduce the issue

## Supported Scope

- `.vavatar` and VRM 0.x / 1.0 avatars
- Supported avatar features including Expressions menus, Animators, and PhysBones
- Face-tracking setups and expressions included in the avatar
- Webcams (60/120fps), microphones, iPhone, VMC, SteamVR, Ultraleap, controllers (Pro), and VR headset face tracking (VRCFT, experimental)

Some VRM 0.x models with specialized shaders may not be supported. Features labeled experimental in the app may behave differently depending on your hardware and environment.
