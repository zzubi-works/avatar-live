---
icon: Menu
keywords: load open VRM vavatar import library list start screen switch warudo vseeface
related: 02-avatar-exporter, 05-avatar-menu, 68-several-avatars
---
# Open and switch avatars

Open your avatar file, and switch to another avatar while you use the app.

## Open it the first time {#open}

1. Open Avatar Live. The start screen appears, where you choose an avatar.
2. Drag an avatar file onto the window, or click “Open Avatar…”.

    ![The start screen](img/g-020.png)

3. Choose an avatar and click “Start Avatar Live”. You can also double-click the avatar.

| File you have | How to open it |
|---|---|
| `.vavatar` | Open it as it is. |
| `.vrm` | Open it as it is. VRM 0.x and 1.0 both work. |
| Unity avatar project | [Make an avatar file](02-avatar-exporter.md) to get a `.vavatar`, then open it. |

You can also open `.warudo`, `.vsfavatar`, and `.meligo` files. They may look or move a little differently than in their original app.

## Choose on the start screen {#start-screen}

- “Recent”, “Folders”, “Imported”: See avatars you used before, avatars in folders you chose, and avatars imported into the app.
- If you have saved scenes, choose which scene to open at startup.
- Right-click an avatar to see “Set as default”, “Show file”, and “Remove”. Removing it from the list keeps the file. Avatars imported into the app also have “Delete imported avatar…”. It deletes the copy in the app, and you can't undo it. The settings and the original file stay.

## Devices to turn on at startup {#start-devices}

Choose and turn on a camera and microphone on the start screen, and the avatar moves as soon as it appears. The camera's “Preview” shows only the tracking at first.

> 🔒 If you click “Show my camera video (face visible)”, your real face appears on the screen. Be careful if you're live.

## Skip the start screen next time {#next-start}

Choose under “Startup”.

| Choose | Next time you open the app |
|---|---|
| “Ask” | You choose an avatar on the start screen. |
| “Last used” | It starts right away with the last avatar. |
| “Default” | It starts right away with the avatar you picked with “Set as default”. |

To change this while you use the app, open “Start-up” under {icon:Settings} Settings. Click “Use this one” to make the current avatar the default.

## Switch while using the app {#switch}

1. Click the avatar picture at the top of the hotbar.
2. In the list, click the avatar you want. It changes right away, and the background and lights stay as they are. To open a new file, use “Add an avatar file…”.

    ![The avatar list](img/g-021.png#3x4)

To place several avatars on one screen, see [Stand several avatars together](68-several-avatars.md).

### Copy another avatar's settings {#copy-settings}

Move the values you set up for an earlier avatar to the current one.

1. In the avatar list, right-click the avatar whose settings you want.
2. Click “Copy settings to the avatar in use”.
3. From face tracking, hands and desk, mouse hand, motion, graphs, and hotkeys, keep only the ones you want to copy.
4. Click “Copy settings”.

If the avatar still has its default settings, a line such as “(avatar name)'s settings” appears under “Avatar” in {icon:Studio} Scene. You can click “Copy…” next to it instead.

> ⚠️ This changes the current avatar's settings, and you can't undo it.

## Open an updated avatar {#update}

If you changed the same avatar in Unity and made it again, just open the new file. When asked whether to keep your settings, choose “Update & keep presets”.

## If something goes wrong {#trouble}

- Some parts are pink or missing: Check the materials in Unity and [make the file again](02-avatar-exporter.md#again).
- You see “Missing”: The file was moved. Use “Locate…” to point the app to it again.
- A message says the avatar didn't finish loading last time: Choose another avatar, or choose Safe Start.
- A VRM 1.0 avatar's body moves twisted: Click the avatar picture at the top of the hotbar, turn on “Auto-normalize VRM 1.0 bones”, and open the avatar again.
