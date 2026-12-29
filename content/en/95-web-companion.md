---
where: Settings › Web companion
icon: Settings
keywords: browser control remote MIDI controller knob pad keys
related: 91-hotkeys, 94-ai, 09-node-editor
---
# Control with a browser or MIDI

Change your avatar and lights with buttons in a browser or knobs on a MIDI controller, without opening app windows.

## Control from a browser {#browser}

1. In {icon:Settings} Settings, under “Web companion”, turn on “Allow browser control”.
2. Click “Open”. The control screen opens in your browser.

    ![Web companion](img/g-250.png)

To use it inside OBS, copy the “Address” into a custom browser dock in OBS. When it asks for a key, copy the “Key” and paste it in. It opens only on the same PC. Choose what to block under “What the companion may change”.

## Use a MIDI controller {#midi}

1. Connect the controller with USB.
2. Open {icon:Broadcast} Broadcast in the hotbar and turn on “MIDI Controller” under “Connections”.
3. Add a binding to the list, then move the key or knob you want to use.
4. Choose what it changes under “Controls”.

    ![MIDI controller](img/g-251.png#3x4)

Knobs work well for things that change bit by bit, like light brightness. Pads work well for expressions and framings.

## If something goes wrong {#trouble}

- It doesn't open in the browser: Another program is using the same port. Change the number under “Port”.
- The MIDI device doesn't show up: If a music program is holding the device, close it. Check whether a signal appears under “Last input”.
