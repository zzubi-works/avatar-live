# Devices

Connect your webcam, microphone, and trackers, and choose which input drives each part of your avatar.

## Camera and Microphone

![Webcam and microphone controls in Devices](img/guide-devices.png)

| Control | How it works |
|---|---|
| Webcam switch | Starts or stops tracking with the selected camera. If no body part uses the webcam, it enters standby after a short time to save camera resources. |
| Camera list | Selects which webcam to use. |
| Recenter | Sets the direction you are currently looking as the avatar's forward direction. |
| Use the webcam in other apps too | Experimental. Outputs the raw webcam feed to the `Avatar Live Webcam` virtual camera so other apps can use it at the same time. |
| Tracking quality | Smooth updates tracking more frequently; Balanced and Eco reduce CPU load. |
| Microphone switch | Starts or stops voice-driven lip sync with the selected microphone. |
| Input meter | Displays incoming voice level. Check that it reacts when you speak. |
| Noise gate | Keeps quiet background sounds from opening the avatar's mouth. |
| Measure background noise | Samples room noise while you are silent to calibrate the noise threshold. |

Raising the noise gate threshold filters out keyboard clicks better, but may also ignore quiet speech. If the mouth rarely opens, try lowering the threshold.

### Advanced Tracking Quality and Webcam Sharing

![Webcam Tracking FPS and Advanced quality settings](img/guide-webcam-advanced.png)

Expand Tracking quality on the webcam card to set Tracking FPS to `Preset`, `30`, `60`, `120`, or `Auto`. On a 60fps webcam, choosing `60` analyzes your face roughly 60 times per second to cut latency dramatically; `Auto` picks between 60 and 30 based on your camera and CPU headroom. The status row below shows face analysis FPS, camera FPS, render FPS, and any bottleneck.

Expand Advanced for finer performance controls:

| Control | What it changes |
|---|---|
| Camera resolution | Choose `Preset`, `640×480`, `1280×720`, or `1920×1080`. Raising this helps if your face appears small in the frame. It is independent of your stream output resolution. |
| Hand updates · Body updates | Caps maximum updates per second to `Preset`, `Match face`, `30`, or `15`. When no hands are in view, hand detection runs at most 20 times per second to save CPU. |
| Face first | Temporarily defers hand and body analysis under heavy load to protect face tracking responsiveness. |

Turning on Use the webcam in other apps too (experimental) sends an unmirrored, uncropped raw feed to the `Avatar Live Webcam` virtual camera. This lets you share the same webcam with VRChat Selfie Expression or video call apps while Avatar Live tracks it. If you installed the virtual camera before this option existed, run Install the virtual camera… shown on the card once more.

## Tracking

### Tracking Sources

![Tracking sources assigning inputs to each body part](img/guide-tracking-sources.png)

Assign an input source individually for face, mouth, head, eyes, arms, hands, fingers, and body.

| Source | When to use it |
|---|---|
| Webcam | Tracks your face, body, and hands from your camera. |
| iPhone | Drives facial expressions and head motion from an iPhone face-tracking app. |
| VRCFT | Experimental. Receives VR headset face tracking via VRCFaceTracking. |
| VMC | Receives pose or expression data from other motion-capture or tracker apps. |
| Ultraleap | Tracks hands with a dedicated Ultraleap hand tracker. |
| SteamVR | Maps SteamVR headsets, controllers, and trackers to body parts. |
| Off | Disables tracking input for that body part. |

For example, you can track your face with an iPhone while tracking your arms and hands with a webcam. Even if a device is connected, a body part will not move unless its source is assigned to that device.

#### Mouth

Choose what drives the mouth in one place: the Mouth row in Tracking sources. Motion › Mouth then shows only the settings for that active source.

| Source | How the mouth moves |
|---|---|
| Face | Follows the mouth shape tracked by your webcam or iPhone. |
| Face + mic | Combines face tracking and microphone lip sync. Pick how they blend right below. |
| Mic | Uses voice lip sync only. The mouth stays closed without sound, even if you open your mouth silently. |
| Off | Leaves mouth movement to the avatar's own animations instead of tracking. |

When face tracking comes from an iPhone or VMC, "Face" appears as "iPhone" or "VMC".

When you choose Face + mic, a blending option appears below it and saves per avatar:

- Mic when speaking: Your voice drives the mouth while you speak, and face tracking takes over when you are silent.
- Maximum: For each mouth shape, uses whichever opens wider — face tracking or voice. Holding your mouth wide open stays open even while you speak.

The difference between blend modes only shows on avatars whose mouth is driven by face tracking (avatars with face-tracking or Perfect Sync mouth shapes). On avatars with standard VRChat visemes only, voice drives the visemes either way, so both modes look identical.

Because an iPhone measures your mouth directly, it blends microphone input only when Microphone moves the iPhone's mouth is turned on in the same section. It is off by default, though settings saved in older versions may still have it turned on.

#### Webcam Full Body and Fingers

- Full body: Tracks the torso and legs visible to your camera. Legs hidden behind a desk cannot be tracked accurately.
- Finger joints: Tracks individual finger bending and spreading.
- Steadiness: Higher values smooth out micro-jitter, while slightly delaying rapid hand movements.

### Connecting SteamVR

![SteamVR device assignment settings](img/guide-steamvr.png)

1. Verify that your headset, controllers, and trackers are detected in SteamVR.
2. Turn on Devices → SteamVR.
3. Assign each device to the matching body part (head, hands, body, etc.).
4. Run calibration to align the avatar with your physical devices.

Precise finger tracking (experimental): Enable Precise finger tracking (experimental) under Devices → SteamVR → Settings, then toggle the SteamVR switch off and back on. Index controllers track each finger individually, Quest Touch and Vive reflect the finger ranges their controllers report, and Steam Link or Virtual Desktop hand tracking maps your entire hand onto the avatar's fingers. Off by default.

### Connecting an iPhone

![External face-tracking connection settings for iPhone](img/guide-phone.png)

1. Connect your iPhone and PC to the same Wi-Fi network.
2. Choose iFacialMocap or FaceMotion3D under Face engine.
3. Copy this PC's IP address and enter it as the destination address in the phone app.
4. Turn on the input switch and look straight ahead briefly. Initial calibration runs roughly 3 seconds after the first facial data arrives.
5. Use Test connection to confirm data is arriving.

| Setting | Effect |
|---|---|
| Mirror | Flips left and right movement like a mirror. |
| Webcam takes over if it drops | Automatically falls back to your webcam while the phone connection is interrupted. |
| iPhone address | Used only for setups where you do not enter the PC's address in the phone app. Leave it blank for normal connections. |

If the iPhone app shows connected but no data arrives, Windows Firewall may be blocking it. In that case, a notice and an Allow in firewall button appear on the card; clicking it and granting administrator approval adds a rule allowing only this Avatar Live installation on your current network.

### VR Headset Face Tracking (VRCFT)

![VR headset face tracking (VRCFT) settings](img/guide-vrcft.png)

Experimental. Lets you drive your stream avatar's expressions from your VR headset's face tracker while playing VR games such as Beat Saber.

1. Run the latest Steam version of VRCFaceTracking together with your headset's tracking module.
2. Select VRCFT under Devices → Tracking sources → Face engine.
3. Assign head and hands to SteamVR (headset and controllers).
4. Use Recenter and Webcam takes over if it drops if needed.

This cannot run simultaneously with VRChat. While VRChat is running, VRChat receives the face data; after closing VRChat, restart VRCFaceTracking once. If Avatar Live's OSC input or [VRChat OSC output](09-output.md#vrchat-osc) is using port 9000, turn it off or change its port.

### Connecting VMC

![VMC input and connection status](img/guide-vmc.png)

1. Enable VMC output in the sending app and point it to this PC's receiving IP address and port.
2. Assign the body parts you want to receive to VMC in Tracking sources.
3. Confirm that received bone count and active input status appear in VMC settings.
4. If body orientation or arms look misaligned, use T-pose or Align to recalibrate.

When receiving VMC from another device, an Allow in firewall button appears on the card if Windows Firewall is blocking incoming packets.

#### Multiple VMC Receivers

You can receive inputs on multiple ports at the same time — for example, combining full-body trackers with motion-capture gloves. Under Devices → External tracking → VMC input → Additional VMC receivers, click Add receiver to register three or more receivers.

![Multiple VMC receivers in External tracking](img/guide-vmc-receivers.png)

| Setting | What it configures |
|---|---|
| Receiver name · Port | Label and UDP port number for the receiver. Assign a unique port to each device. |
| Target avatar | Apply data to the Controlled avatar, All avatars, or one specific avatar. |
| Priority | When multiple receivers send the same bone, higher priority wins; ties follow list order. |
| Channels | Individually toggle torso/legs, head, arms, wrist rotation, left/right fingers, eye bones, and facial expressions. |
| Pose sender · Expression sender | When several apps send to the same port, choose which sender drives poses and which drives expressions. |

If one receiver disconnects, the remaining receivers keep running without interruption.

Tested VMC tracking hardware: ReboCap, HTC VIVE Tracker, Tundra Tracker.

If your devices connect normally but movement looks unnatural, check smoothness, calibration, and recovery settings in [Motion](07-motion.md). To send your avatar's arms and expressions out to VRChat, see [Output › VRChat OSC](09-output.md#vrchat-osc).
