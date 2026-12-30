---
where: Camera
icon: Camera
edition: pro
keywords: multicam switcher director transition split screen auto camera sets multiview singing dance
related: 65-camera, 46-broadcast-studio, 41-obs
---
# Stream with several cameras

Set up several cameras and switch between them while you stream. They can switch by themselves or share one screen.

## Start with a camera set {#sets}

1. In the hotbar, open {icon:Camera} Camera.
2. Under “Camera sets”, click “Singing”, “Chatting”, or “Dancing”.

    ![Cameras set up for dancing](video/g-183.mp4)

Matching cameras are made and go on air right away. Click it again to return to My view.

## Switch yourself {#director}

Click “Put on air” on a camera's picture to switch the stream to that camera. The camera on air shows “On air”.

Moving My view doesn't change the stream. So you can set up the next shot while you're live. Turn on “Small on-air picture” under View on the camera bar to see what's going out in a corner.

### Set how it changes {#blend}

Choose under “Transition” in the camera's settings. “Cut (at once)” changes right away. “Ease in-out (both ends soft)” and “Linear” move from one camera to the next over the “Transition time”. With two or more cameras, you can change them all at once under “Transition for every camera”.

### See them all {#multiview}

Turn on multiview to show every camera on one screen. Click a box to put that camera on air.

![Multiview](img/g-184.png)

## Switch automatically {#auto}

The easiest way is the [camera sets](#sets) above. Click one and the cameras switch by themselves.

To set it up yourself, do this.

1. In each camera's settings, open “Advanced” and type a name under “Tags”.
2. Turn on “Auto switching” under “Switch by itself”, and click “Add rule”.
3. Open the rule, put tags in with “Add tag”, and type a number next to each. A tag with 0 never comes up, and a higher number comes up more often.

When the current camera's animation ends, it moves to the next camera. So keep “Animation” on for each camera.

### Make one camera move {#animate}

Turn on “Animation” in the camera's settings, and choose the position or field of view under “Moving values”. It moves from the start value to the end value over the time you set. You also choose whether it goes once or back and forth.

## Split the screen {#split}

1. Turn on “Split Screen”.
2. Choose a shape under “Layout”.
3. Click the name in a box and choose a camera.
4. Click a box and drag to set its framing.

    ![A split screen](img/g-185.png)

Drag the line between boxes to change their width. You can have up to 4 boxes. Save a layout you like under “More settings”. You can save up to six.

To have saved layouts or cameras change by themselves, turn on “Auto Play” under “Take turns”. They can appear in order, on repeat, or shuffled.

## Send each camera separately {#send}

To take the cameras separately in OBS and mix them there, see [Send each camera](41-obs.md#per-camera).

## If something goes wrong {#trouble}

- You see “Standby” instead of “On air”: [Output](09-output.md) is off.
- It gets slow: Each camera draws the picture once more. Use fewer split boxes or turn on “Light rendering”. In multiview, lower “Updates/frame”.
- You want the app and stream to match again: Put “My view” on air.
