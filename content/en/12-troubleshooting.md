---
icon: Help
keywords: error not working broken frozen black screen no sound lag slow pink support bug report problem
related: 05-find-and-undo, 93-updates-and-backup, 13-license
---
# Fix problems

Pick your symptom and try the steps from the top. If you don't know where a setting is, press [[Ctrl+F]] in the app and search for its name.

## Starting up and avatars {#start}

<details markdown="1"><summary>The app freezes while opening</summary>

1. Hold [[Shift]] as you open the app. It starts without the webcam and microphone.
2. Once it opens, turn them on one at a time in {icon:Input} Devices to find the problem.
3. If it still freezes, try starting with a different avatar.

</details>

<details markdown="1"><summary>It says a file has been changed</summary>

Download the ZIP again from your BOOTH purchase history, extract it into a new folder, and open the app. If your antivirus deleted a file, exclude that folder from scans. Your avatars and settings stay.

</details>

<details markdown="1"><summary>The avatar isn't on the screen</summary>

Press [[Ctrl+3]] to fit the whole body in view. If you still don't see it, open `⋯` in the {icon:Menu} Menu window and click “Camera to the start view”. As a last step, click “Reset everything” in the same place. This also returns outfits, expressions, position, and size to the start.

</details>

<details markdown="1"><summary>Some parts are pink or missing</summary>

Check the materials and shaders of that part in your Unity project, then [export the avatar again](02-avatar-exporter.md#again). With some shaders, the part shows after you change “Render mode” under “Performance” in {icon:Settings} Settings.

</details>

<details markdown="1"><summary>Hair or clothes are tangled</summary>

Open `⋯` in the {icon:Menu} Menu window and click “Reset”.

</details>

## Face and hands {#tracking}

<details markdown="1"><summary>The webcam doesn't turn on</summary>

1. Close apps that use the camera, such as Discord, Zoom, or OBS.
2. In Windows Settings, check that apps are allowed to use the camera.
3. Plug the camera in again and choose it again under “Webcam” in {icon:Input} Devices.

To use it together with other apps, turn on [“Share the webcam”](30-webcam.md#share).

</details>

<details markdown="1"><summary>It's on but the avatar doesn't move</summary>

In “Tracking sources” in {icon:Input} Devices, check that the part that doesn't move is set to the device you connected. If a pose is on, [turn off the pose](05-avatar-menu.md#poses).

</details>

<details markdown="1"><summary>The face looks to the side</summary>

Look straight ahead and click “Recenter” under “Webcam”.

</details>

<details markdown="1"><summary>Winking doesn't work, or the eyes don't close all the way</summary>

In the face settings in {icon:Motion} Motion, change the “Blink” mode to “Smart”. If the eyes don't close all the way, run [“Automatic face setup”](35-tune-face.md#auto).

</details>

<details markdown="1"><summary>Hands shake or arms twist</summary>

Raise “Steadiness” in “Tracking sources”. If your arms twist, do [“Calibrate distance”](36-tune-body.md#arms) again.

</details>

<details markdown="1"><summary>Movement from an iPhone or another app doesn't come in</summary>

1. Check that both devices are on the same Wi-Fi.
2. If you see “Allow in firewall”, click it.
3. If you don't, check whether the firewall in Windows Security blocks all incoming connections, and turn that off if it does.

</details>

## Streaming and recording {#output}

<details markdown="1"><summary>OBS has no Spout2 Capture</summary>

Install the [plugin for OBS](41-obs.md#connect), then close OBS and open it again.

</details>

<details markdown="1"><summary>It's black behind the avatar in OBS</summary>

Choose “Avatar only” under “Background” at the top of {icon:Output} Output. Then, in Spout2 Capture in OBS, choose a composite mode that uses alpha. The steps are in [Layer it with transparency](41-obs.md#alpha).

</details>

<details markdown="1"><summary>The camera doesn't show up in Discord or Zoom</summary>

Quit that program completely from the system tray, then open it again. If the camera still isn't there, click “Virtual camera” in {icon:Output} Output to open its settings. If you see “Install…” or “Register again…”, click it.

</details>

<details markdown="1"><summary>What's on stream looks different from my screen</summary>

If you use several cameras, the picture from the camera on air is sent. Click the stream indicator at the top of the app to check [what's being sent](09-output.md#what-is-sent).

</details>

<details markdown="1"><summary>Recording doesn't work or stops</summary>

Check that the drive you're saving to has free space. Update your graphics driver, and check that files can be created in the `Videos\Avatar Live` folder. If you have a Windows N edition, you need to install the Media Feature Pack.

</details>

## Discord screen share {#share}

<details markdown="1"><summary>Avatar Live isn't in the list</summary>

In {icon:Output} Output, turn on the switch for “Discord”. Then look for Avatar Live Share Output in the Applications tab in Discord.

</details>

<details markdown="1"><summary>The game screen is black</summary>

Change your game to borderless window mode. If you opened Avatar Live as administrator, open it again the normal way.

</details>

<details markdown="1"><summary>No sound goes out, or call audio echoes back</summary>

Check the steps in [If there's no sound](44-discord-share.md#sound) one by one. If you hear an echo, check that the Windows default device is the headphones you usually listen with.

</details>

## Donation and chat reactions {#broadcast}

<details markdown="1"><summary>The avatar doesn't react to donations</summary>

1. Under “Connections” in the {icon:Broadcast} Broadcast window, check that the platform is connected. If you've been signed out, sign in again.
2. Under “Interactions”, check that the reaction is on and the minimum amount is right.
3. Click `▶` on the reaction. If nothing happens here either, check whether the object or picture is empty.
4. A reaction that just played can't play again until its set time has passed.

</details>

<details markdown="1"><summary>Discord tells my friends the app is off</summary>

Avatar Live needs to be open and “Discord” under “Connections” needs to be on. Also check that the channel is a [linked channel](51-discord-friends.md#connect).

</details>

## Streaming together {#session}

<details markdown="1"><summary>I can't join my friend's room</summary>

First check that everyone has the latest version. Version 5.0.2 and earlier can't connect to 5.1.0. Then check that the person who made the room turned on the server, and that the address, port, and password are right. If your friend is outside your home network, follow [When it won't connect](09-session.md#trouble).

</details>

<details markdown="1"><summary>The other person shows up as a different avatar</summary>

Check whether the other person agreed to send their avatar. An avatar that isn't allowed to be sent shows as a substitute avatar.

</details>

## If it's slow or blurry {#slow}

Try these from the top and stop when things get better.

1. Under “Quality” in {icon:Output} Output, lower the resolution by one step.
2. In {icon:Effects} Effects, turn off what's on, one at a time.
3. Turn off sending each camera separately.
4. In {icon:Input} Devices, change “Tracking quality” to “Balanced” or “Eco”.

If the picture looks hazy, weaken the glow and blur effects in {icon:Effects} Effects. For more, see [Keep things light](92-performance.md).

## Still stuck? Tell us {#report}

1. Right after the problem happens, open “Diagnostics” in {icon:Settings} Settings and click “Send an error report”.
2. Write what you were doing and what happened. Adding your equipment and kind of avatar helps us find the cause faster.
3. If you want a reply, add your contact details, then send it.

    ![The error report window](img/g-320.png#3x4)

> 🔒 An error report is sent only when you click send. Diagnostic information is sent along with what you write.

## What's supported {#support}

| Kind | Supported |
|---|---|
| Avatars | `.vavatar`, `.vrm` (0.x and 1.0), `.warudo`, `.vsfavatar`, `.meligo` |
| Avatar features | Expression menus, Animators, PhysBones, face tracking expressions |
| Equipment | Webcam, microphone, iPhone, VMC, SteamVR, Ultraleap, game controllers (holding one needs {pro}), VR headset face tracking (experimental) |

`.warudo`, `.vsfavatar`, and `.meligo` files and special VRM 0.x shaders may look different from the original app. Features that the app marks as experimental may give different results depending on your equipment and setup.
