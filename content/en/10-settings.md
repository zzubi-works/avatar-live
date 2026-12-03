# Settings

Configure window behavior, performance, language, Hotkeys, Stream Deck, MCP, licensing, and app updates.

## General

### Language and UI Scale

![Language and UI appearance settings](img/guide-settings-ui.png)

Choose 한국어, English, 日本語, 简体中文, or 繁體中文 under Language. Customize the theme, panel position, and text size under UI — increase UI scale if text looks too small. Drag the outer edge of the settings drawer to resize its width, or double-click the edge to restore the default width.

### Hotkeys

![Hotkey settings linking actions to keyboard keys](img/guide-hotkeys.png)

1. Click + Add a hotkey.
2. Choose the action to trigger.
3. Assign a key combination.
4. For expressions and toggles, choose whether the action applies only while held or toggles on and off with each press.

Global hotkeys continue working even when a game is focused or the Avatar Live window is hidden to the system tray (including Capture broadcast screen and Capture shared screen on Pro). Pick combinations that do not conflict with keys you frequently use in other apps.

#### Stream Deck

![Stream Deck connection settings inside the Hotkeys card](img/guide-streamdeck.png)

Under Settings → Hotkeys → Stream Deck, click Install plugin to install the dedicated plugin and turn on Connect. You can then press a Stream Deck button directly when assigning a hotkey. Add without a key is also supported for Stream Deck-only bindings, available on both Basic and Pro.

### Find Settings

Type any setting name — such as AFK, Mirror, Spout2, Stream Deck, MCP, VRChat OSC, Room, or Donation display — into the top magnifying glass (or press `Ctrl+F`). Clicking a search result jumps straight to that menu and expands the card.

## Window and Performance

### Window

![Window size and close button settings](img/guide-settings-window.png)

| Setting | What it changes |
|---|---|
| Window size | Sets how much space the Avatar Live window occupies on your monitor. |
| Fullscreen | Displays Avatar Live full screen. |
| Always on top | Keeps the window floating above other applications. |
| Close button | Chooses whether clicking `X` exits the app or hides it to the system tray. |

Your broadcast output resolution is configured separately under [Output Image](09-output.md#output-image).

### Performance

![Frame rate and quality settings](img/guide-settings-performance.png)

- FPS limit: Higher limits look smoother at higher PC load; lower limits reduce power draw.
- Graphics quality: Higher presets sharpen detail at higher GPU load.
- Shadows: Turning shadows off lowers GPU load, while removing shading under hair and the chin.
- Priority, processors and GPU: On dual-CCD X3D CPUs, automatic core selection places Avatar Live on the opposite CCD from your game; raising Tracking FPS also lifts efficiency-mode throttling in Eco mode to keep tracking steady.
- Post-processing: Reduce demanding effects one by one under [Effects](08-scene.md#effects).

## Files and About

### MCP (Connect Your AI)

Connect local AI apps installed on this PC (such as Claude Code, Codex CLI, Claude Desktop, and Cursor) over localhost (`127.0.0.1`) to direct Avatar Live together. Both Basic and Pro can enable MCP, while individual actions remain bound to your current edition's features.

![Settings › MCP (connect your AI) card](img/guide-settings-mcp.png)

1. Turn on Allow AI connections under Settings → MCP (connect your AI).
2. For Claude Desktop, click Install extension to install directly. For Claude Code, Codex CLI, and Cursor, click Set the key and paste the snippet from Copy setup for your app.
3. Your AI app can then read settings and diagnostics, and propose changes to lighting and presets, game lighting sync, rooms, Simple setup rules, output, screen-share layouts, and node graphs.

- Approval and undo: Every proposed change waits for your review in a popup or under Settings → MCP — click Apply to accept or Reject to decline, and use Undo the last AI change at any time to revert.
- Flash safety limits: AI apps cannot enable or modify rapid flashing effects, and any AI-driven light animations stay within safe flash limits.
- Other apps (JSON) stores the key in plaintext inside that app's configuration file. Click New key twice to issue a fresh key.

### License and Diagnostics

![License management and diagnostics controls](img/guide-settings-diagnostics.png)

- Enter another code: Enter license keys, Pro upgrade codes, and BOOTH order numbers for [DLC Room Packs](08-scene.md#dlc-room-packs) here. Registering a DLC order never alters your existing license.
- Notices: View recent announcements.
- Send an error report: Submits a problem description along with diagnostic logs. When broadcast integration is active, connection states and recent events are included as well. See [When Broadcast Integration Does Not Work](12-troubleshooting.md#when-broadcast-integration-does-not-work) for details.
- Send a suggestion: Share feature requests or feedback about rough edges.
- Open log folder: Opens the folder containing diagnostic log files.

### About

![App information and Official Discord link](img/guide-settings-about.png)

Check the `.vavatar` format version and developer links under Settings → About. Join the Official Discord link for news and support, or use Send a suggestion to propose features.

### Updates

![Checking for new versions and installation options](img/guide-settings-updates.png)

| Control | What it does |
|---|---|
| Check now | Checks whether a newer version is available. |
| Download | Downloads the update package. |
| Auto-download updates | Automatically downloads new updates in the background. |
| Restart to install | Restarts Avatar Live immediately to apply the update. |
| Install when quitting | Applies the downloaded update the next time you exit the app. |

Avatar Live checks once for updates on startup, and the update notice displays only what changed in the new release. Update notifications may still appear even with Auto-download updates turned off.
