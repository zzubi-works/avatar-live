# Broadcast

Connect Twitch, CHZZK, and SOOP viewer events or Discord friend reactions so your avatar responds live. Broadcast integration is a Pro feature currently in beta. If you hit an issue during a live stream, please send an [error report](12-troubleshooting.md#when-broadcast-integration-does-not-work).

The Broadcast page has two tabs:

| Tab | What it does |
|---|---|
| Interactions | Configures how your avatar responds to incoming events, including [Simple setup](#simple-setup), the [Node editor](#node-editor), and [Falling, Donation display, and Test](#falling-and-getting-up). |
| Connections | Connects streaming accounts and Discord channels, and manages WebSocket and [Remote collaboration](#remote-collaboration) sessions. |

![Platform list on the Broadcast › Connections tab](img/guide-broadcast-connect.png)

## Connections

### Connecting Twitch, CHZZK, and SOOP

1. Open Broadcast → Connections.
2. Turn on the switch for the platform you want to connect.
3. In the browser login window that opens, sign in with your streaming account and approve the permissions.
4. Once the card shows Connected, Avatar Live is ready to receive events.

![Whisper and Debug log settings on the Twitch card](img/guide-twitch.png)

| Platform | Supported events |
|---|---|
| Twitch | Channel point redemptions, chat, follows, subscriptions (including gifts and resub messages), bits, raids, hype trains, whispers |
| CHZZK | Chat, donations (chat donations and video donations), subscriptions |
| SOOP | Chat, star balloons, ad balloons, video balloons, stickers, subscriptions, gifts |

Turning a switch off pauses incoming events without deleting your saved login or rules. Turn on Debug log to record incoming event details in the diagnostic log.

> 🔒 Twitch, CHZZK, and SOOP logins authenticate through the Avatar Live server. Your credentials are stored only on your PC and are never retained on the server.

### Connecting Discord

Friends do not even need to be watching your stream — they can trigger avatar reactions right from a Discord channel using buttons or the `/react` command. Works whenever Avatar Live is running.

![Reactions list on the Discord card](img/guide-discord.png)

#### 1. Add the Discord App

Open [Add the Avatar Live Discord app](https://discord.com/oauth2/authorize?client_id=1563157504995754014) and choose where to install it. The app requests only the commands (`applications.commands`) permission — it cannot read channel messages or manage your server.

| Install location | When to use it |
|---|---|
| Add to server | Use in a channel on your Discord server (requires Manage Server permission). Friends do not need to install anything. |
| Add to my account | Use without a server or inside group DMs. Friends who want to type commands in a group DM must also add the app to their own accounts, while anyone can click the buttons you post. |

#### 2. Link a Channel

1. Turn on Broadcast → Connections → Discord in Avatar Live.
2. Click Make a connect code. An 8-character code stays valid for 10 minutes.
3. In the Discord channel you want to link, run `/link` and enter that code in the code field.
4. When Avatar Live prompts to link the channel, confirm the server and channel name and click Connect.
5. The channel now appears in Linked channels.

Each code works once, and a channel already linked by another user cannot be linked again.

#### 3. Post Reaction Buttons

1. Send `/panel` in the linked channel to post your Reactions list as clickable buttons.
2. Whenever a friend clicks a button or picks a reaction with `/react`, the assigned rule executes.
3. Discord replies with who triggered which reaction.

In the Reactions list, set each button's name, emoji, value (up to 1,000,000), and handling rule. The value is evaluated by the rule's minimum and maximum count conditions. Clicking the rule button cycles through available rules and enables that rule's Discord reaction trigger.

#### Discord Commands

| Command | Who | What it does |
|---|---|---|
| `/link code:` | You | Links the channel to your Avatar Live app. |
| `/unlink` | You or a server admin | Unlinks the channel. |
| `/panel` | You or a server admin | Posts reaction buttons (works in group DMs too). |
| `/react` | Friends | Triggers a chosen reaction, or the first reaction if none is picked. |
| `/points` `/daily` `/gift` `/rank` | Friends | Checks, earns, and shares points for Point games. |
| `/roulette` `/slots` `/highlow` `/blackjack` `/duel` `/predict` `/lottery` `/race` `/quiz` `/boss` | Friends | Point-game mini-games. |

If your Discord client language is Korean, Japanese, or Chinese, Discord displays localized command names such as `/연결`, `/接続`, or `/连接`.

Configure point-game rules and payouts under Point games on the Discord card. Points are stored locally on your PC per channel.

> 🔒 The developer's server relays messages between Discord and your app. Friends' Discord display names and avatars are passed to your app for display cards and stickers. The app never posts to Discord unprompted — it only replies to friend commands.

### WebSocket

![Port setting on the WebSocket card](img/guide-websocket.png)

Allows local programs on the same PC to exchange events with Avatar Live. Off by default, using port 19190. Only local software on this PC can connect via `ws://127.0.0.1:port`, and messages are handled using WebSocket nodes in the [Node editor](#node-editor).

### Remote Collaboration

Bring avatars tracked on different PCs together into one studio scene. Every participant needs Pro and the same Avatar Live version.

Open the Session card at the bottom of Broadcast → Connections. One person hosts the server and everyone else joins using the host's address. The room and props arranged by the host are shared with participants as well (except custom My rooms imported directly from a file on the host's PC).

#### Host: Opening a Room

![Session settings with an example connection address](img/guide-session.png)

1. Expand Open a server.
2. Set your display name, password, and maximum number of people.
3. Turn on the Server switch.
4. Share your connection address and password with participants.

| Setting | What it configures |
|---|---|
| Port | Connection port (47700 by default). |
| Maximum people | Total participant limit, including the host. |
| Password | Password required to join the room. |
| Server switch | Opens or closes the room. Closing it disconnects all participants. |
| My address | The host PC's local LAN address. Give friends on outside networks your public IP address and port instead. |

If friends cannot connect, see [Troubleshooting Connections](#troubleshooting-connections).

#### Participant: Joining a Room

1. Expand Join.
2. Enter the `address:port` shared by the host.
3. Enter your display name and the room password.
4. Turn on the Connect switch. On your first join, review and accept the session notice.
5. Confirm that everyone's names appear in the participant list.

Turn off Connect to leave the room.

#### Avatar Display and Placement

![Participant display, avatar sharing, and layout settings](img/guide-session-options.png)

| Setting | Effect |
|---|---|
| Share data with the session | Single toggle to exchange avatar data with participants. Off by default. |
| Individual settings | Expand to control viewing others' avatars and sending your own avatar separately. |
| Substitute avatar | Selects a fallback avatar when another participant's model cannot be shown. |
| Layout sync | Applies the host's room layout together with individual offsets. |
| Lock places | Lets the host restrict participants from changing position, rotation, or scale. |
| Position, rotation, scale | Adjusts placement for the selected participant. |
| Find again | Re-scans local folders for a matching VRM file you already own. |

Manual adjustments you make to another participant's position may only apply on your screen. Use Layout sync when everyone needs the same arrangement.

#### Before Sending Your Avatar

Whether you are permitted to transmit an avatar, outfit, or prop depends on each creator's terms. Purchasing Pro or using encryption does not grant sharing rights. VRM models whose license forbids redistribution are never transmitted.

If transfer is not permitted, leave sending your avatar turned off and use a substitute avatar instead. Check [Avatars and Props](13-license.md#avatars-and-props) for permissions and responsibilities.

#### Troubleshooting Connections

First verify that the host's server is turned on, the address, port, and password match, and everyone is running the same Avatar Live version.

<details markdown="1">
<summary>A friend on another network cannot join — port forwarding</summary>

Configure port forwarding on the host's router to direct incoming traffic to the host PC.

1. Check the host PC's local IPv4 address.
2. Open the Port Forwarding or Port Mapping section of your router's admin page.
3. Add the following rule:

| Setting | Value |
|---|---|
| Internal IP | Host PC's IPv4 address |
| External port | 47700 |
| Internal port | 47700 |
| Protocol | Both TCP and UDP |

If you changed the port in Avatar Live, update both ports to match. Friends outside your home must connect using your router's public IP address and port — local `192.168.x.x` addresses cannot be reached from outside networks.

</details>

<details markdown="1">
<summary>Address and port are right, but there is no response — firewall</summary>

Make sure Windows Firewall on the host PC allows Avatar Live. If you create rules manually, permit inbound TCP and UDP on the session port — you do not need to disable the firewall completely.

If the host PC's local IP address changes, update your router's port-forwarding rule to match. Setting a DHCP reservation on your router helps prevent the PC's local IP from changing.

</details>

<details markdown="1">
<summary>Port forwarding and firewall are configured, yet connections still fail — router or ISP</summary>

If your router's WAN address is private or your ISP uses CGNAT, port forwarding on your router alone may not expose incoming connections. Check upstream routers or ask your ISP about public IP availability.

Testing your own public IP from the same Wi-Fi network can fail if your router lacks NAT loopback. Always test with someone on a separate network.

</details>

#### Session Data Notice

- One participant's PC acts as the host server. Avatar Live's servers never store your avatars.
- Avatar data shared with consent is encrypted with AES-256-GCM and stored in a temporary session cache on the host and receiving PCs.
- When the session ends or you leave, temporary caches are deleted and decryption keys are discarded.
- Real-time pose, expression, and control messages travel separately from avatar files and do not use the same end-to-end encryption.
- File encryption does not create redistribution rights for avatars, outfits, or props.

## Interactions

### Simple Setup

Simple setup lets you build one-line "when this event arrives, react like this" rules — such as throwing an object on a follow or splashing water on a 10,000-won donation. Requires Pro and is currently in beta.

Create rules on the Simple setup card under Broadcast → Interactions.

![Simple setup list on the Interactions tab](img/guide-interactions.png)

| Row element | Meaning |
|---|---|
| Platform icon | The platform this rule listens to. |
| Name | The rule's name (defaults to names like "Rule 1"). |
| Trigger → Action | Summarizes what triggers the rule and what reaction runs. |
| ▶ | Fires a simulated event so you can test the rule right away. |
| ⋯ | Menu to rename, duplicate, enable/disable, or delete the rule. Right-clicking the row opens it too. |
| Switch | Turns each rule on or off directly. Rules edited in the node editor (`Edited`) can still be switched on or off here. |

#### Creating a New Rule

1. Click `+` on the Simple setup card.
2. In the Platform step, switch on one or more platforms to listen to.
3. Click Next.
4. In the Connect step, verify you are logged in to those platforms, or click Login to connect.
5. In the Throw, Sticker, and Liquid steps, pick an event for each reaction you want to create (unselected steps are skipped).
6. Click Create to add the rules to your list.

![Platform selection step in Simple setup](img/guide-simple-setup.png)

![Login guidance in the Connect step](img/guide-simple-setup-connect.png)

Fields left blank are prefilled with default objects, sounds, effects, and sticker folders so rules work right away. Expand a rule later to customize any detail.

#### Examples

| Goal | Trigger | Action |
|---|---|---|
| Throw an object on a follow | Twitch Follow | Throw |
| Splash water for a 10,000-won+ donation | CHZZK Donation, minimum amount 10000 | Liquid |
| Splash water for 100+ star balloons | SOOP Star Balloon, minimum count 100 | Liquid |
| Throw an object from a Discord reaction | Discord reaction | Throw |
| Change lighting with channel points | Twitch Reward, reward title | Light |

Action parameters for these examples are detailed below starting at [Throw](#throw).

#### Expanding a Rule

Click the arrow on the right edge of a rule row to expand its settings.

![Expanded rule showing a channel points Reward trigger](img/guide-rule-trigger.png)

##### Triggers

Triggers are grouped by platform. Click `+` beside a platform to add more triggers — a single rule can combine triggers across multiple platforms.

| Trigger | Condition |
|---|---|
| Reward (Twitch) | Matches a channel points reward with the specified title |
| Chat | Text that must appear in the chat message |
| Bits, donations, star balloons | Minimum and maximum amount or count (up to 1,000,000) |
| Subscribe | New, resub, or gift subscriptions |
| Discord reaction | Reaction to match, plus minimum and maximum count |
| Discord mini-game result | Specific game, jackpot-only filter, and minimum points won |

Expand Test values to set the sender name, amount, and message sent when you click `▶`.

##### Actions

![Object, From, and To controls for the Throw action](img/guide-rule-throw.png)

| Action | What it does |
|---|---|
| Quick Action | Executes a saved Quick Action. |
| One-shot | Plays a one-shot animation once. |
| Throw | Throws props at the avatar, optionally scaling the count with donation amount. |
| Liquid | Pours liquid such as water or milk onto the avatar. |
| Sticker | Places an image on the avatar, including the viewer's profile picture. |
| Light | Temporarily toggles a light or switches color, brightness, effect, or preset before restoring it. |
| Avatar | Disables tracking, loops a dance, or holds a pose temporarily. |

Avatar reactions triggered by [Simple setup](#simple-setup) and the [Node editor](#node-editor) work with any avatar and any camera.

##### Throw

Launches props from the props library at your avatar. On impact, the avatar recoils naturally while staying on its feet.

| Setting | What it does |
|---|---|
| Object | Picks props by thumbnail, category, or search. Selecting multiple throws one at random each time. |
| From | Sets the launch origin: off screen, screen edge, above the head, or in front of the face. |
| To | Targets anywhere on the body or a specific part such as head, chest, or hands. |
| Speed, Weight, Size | Controls travel speed, impact force, and prop scale. |
| Count | Sets how many objects are thrown per event and the spacing between them. Turn on scaling by amount to throw more for bigger donations. |
| Sound | Launch and hit sounds; you can also add your own audio files. |
| Effect | Plays Impact, Sparkle, Stars, Dust, Hearts, Drops, or Confetti on hit. |
| Expression when hit | Chooses the facial expression played while being hit. |
| More | Configures gravity, spin, linger duration, vanish on hit, stick on hit, trail amount, and Trail size (0.25–3x). |

##### Liquid

![Speed, Amount, and Stop controls for the Liquid action](img/guide-rule-liquid.png)

Pick a liquid (water, juice, milk, honey, slime, ink, or gold) to pour onto your avatar. Liquid streams down the body from the impact point and leaves a wet sheen that gradually dries.

| Setting | What it does |
|---|---|
| From, To | Chooses where the stream originates and aims — including directly in front of the face. |
| Speed, Amount | Controls stream force and volume. |
| Auto stop, Stop after | Stops pouring after a set duration. When off, pouring continues until you turn off the rule or connection. |
| Thickness | 0 flows like water; 1 flows thickly like syrup. |
| Sound | The default "Splat" plays an initial splash over pouring and flowing audio. Choosing another sound loops it while pouring; selecting none stays silent. Leaving the default "Splat · random" enabled alongside a custom sound chooses randomly between them, so turn off the default if you want only your sound. |
| Look and flow | Visual properties such as color, glow, reflection, and surface tension. PCs that cannot run fluid simulation render simple droplets instead. |
| Wet look | Controls wet appearance and drying time across all liquids (dries in 30 seconds by default). |

##### Sticker

Attaches local image files, a random image from a folder, an online image, or animated GIF, APNG, and WebP files onto the avatar. Choosing the viewer's profile picture fetches and applies the avatar of the viewer who triggered the event. Under More, you can also adjust trail amount and Trail size (0.25–3x).

##### Light

![On/off and hold-time settings for the Light action](img/guide-rule-light.png)

Turns a light on, off, or toggles its state, or temporarily applies a color, brightness, effect, or lighting preset. Your previous lighting restores once the hold time ends (minimum 1 second).

##### Cooldown and Per-Viewer Limits

| Option | What it does |
|---|---|
| Cooldown (s) | Minimum wait time between triggers. |
| Per viewer | Tracks cooldown separately for each viewer. |
| Delete this rule | Permanently removes the rule. |
| Open in the node editor… | Opens the underlying graph for this rule in the [Node editor](#node-editor). |

#### Testing and Troubleshooting

- Click `▶` to test any rule without going live.
- If live events do not trigger, check the platform connection, rule switch, cooldown, and minimum amount in order.
- If the issue persists, see [When Broadcast Integration Does Not Work](12-troubleshooting.md#when-broadcast-integration-does-not-work) and send an error report.

### Falling and Getting Up

![Falling and getting up settings](img/guide-fall.png)

When struck hard or triggered by a knock-down action, your avatar collapses to the floor and slowly gets back up. Configure this under Broadcast → Interactions → Falling and getting up.

| Setting | What it does |
|---|---|
| Fall strength | How far the avatar is knocked backward when falling. At 0, it collapses straight down in place. |
| Time lying down | How long the avatar stays on the floor before standing up. Knock-down nodes use their own wait time. |
| Getting up time | How long it takes to stand back up into the normal pose. 0 stands up immediately. |

If an avatar does not support falling, the test displays "This avatar cannot fall".

### Donation Display

![Donation display box settings](img/guide-donation.png)

Displays donor names and messages as floating cards inside a box in your scene. Off by default.

| Setting | What it does |
|---|---|
| Size and text | Adjusts the box's width, maximum height, text size, scrolling, and resets to default size or default position. |
| Card | Chooses whether to show badges, nicknames, messages, and amounts. |
| Events | Chooses which events appear: CHZZK donations, Twitch bits, subscriptions, and channel points. |
| Stack | Controls card count, display duration, message length, and minimum amount. |
| Colors by amount | Assigns distinct card colors to different donation tiers. |
| Test card | Enter a sample nickname, message, and amount to preview a card. |

### Node Editor

Wire nodes together to create custom "when this event happens, under these conditions, run these actions" logic whenever [Simple setup](#simple-setup) is not enough. Editing and running require Pro; Basic allows viewing, panning, and zooming only.

> 💡 To build node graphs, lighting, and rules with an AI app, see [Settings › MCP (Connect Your AI)](10-settings.md#mcp-connect-your-ai).

#### How Is It Different from Simple Setup?

| | Simple setup | Node editor |
|---|---|---|
| How you build | Pick triggers and actions from dropdown lists. | Drag nodes onto a canvas and wire them together. |
| What it can do | Preset reactions like Throw, Liquid, Sticker, Light, and Avatar actions | Around 400 nodes covering math, variables, branches, loops, playing sound, cameras, lights, expressions, blendshapes, bones, showing/hiding avatars, screen capture, WebSocket, and more |
| Best for | One reaction per event | Combining multiple conditions or chaining sequenced reactions |

Simple setup rules actually run as node graphs under the hood. Expand any rule and click Open in the node editor… to inspect its generated graph.

#### Opening the Editor

1. Open Broadcast → Interactions.
2. Click Open node editor on the Node editor card.
3. The editor opens inside Avatar Live. Click Open in a separate window at the top to pop it out into its own independent Windows window that you can move, resize, and maximize freely.

The main window and separate window stay synced in real time. Even if you edit a live graph, active waits, cooldowns, poses, and variable values keep running smoothly. If both windows edit the same graph at once, Avatar Live warns you instead of overwriting and preserves pending edits. Closing the editor leaves your enabled graphs running.

![Node editor with graph list and node list open](img/guide-node-editor-lists.png)

| Area | What it does |
|---|---|
| Top-left book icon | Shows or hides the graph list. |
| Choose a graph | Picks the graph to edit. Use the eye icon to enable or disable a graph. |
| Right panel (Nodes · Variables) | Opens the categorized node list (`Ctrl+K` to search, star to favorite) and the Variables tab to add and manage variables. |
| Buttons under graph list | Add, delete, duplicate, rename, or group graphs, plus the `⋯` menu (Format layout, import, and export). |
| Open in a separate window | Pops the editor out into an independent Windows window. |
| Minimap | Shows an overview of the entire graph at the bottom right; click to jump anywhere. |
| Undo · Redo | `Ctrl+Z`, `Ctrl+Y` |

New graphs start disabled. Turn on the eye icon once your graph is ready to run.

#### Nodes and Links

- Drag nodes from the node list onto the canvas to add them.
- Drag from a node's right dot (output) to another node's left dot (input) to wire them together.
- Flow links (green wires) control execution order, running from EXIT to ENTER.
- Value links (gray wires) carry data such as amounts or usernames.
- Flow and value sockets cannot be connected together; dropping an invalid wire explains why.
- Right-click input fields to Copy value or Paste value, and drag numeric labels left or right to scrub values quickly (hold `Shift` for 10x, `Alt` for 0.1x). Drag the left handle (`Drag to reorder`) to reorder items in a list.
- Notable nodes: Play sound (segment playback, fade in/out, open sounds folder), read/write Variables, Switch the camera director, Set a value of a scene object (including toggling scene effects), Show or hide an avatar / Avatar shown (hidden avatars pause rendering and physics to save PC load), Capture broadcast screen · Capture shared screen, and Play animation (supports Motion Sequencer `.anim` clips with facial shape keys).

#### Example: Pour Water for a Donation of 10,000 Won or More

![CHZZK donation → integer comparison → If → Pour liquid graph](img/guide-node-editor.png)

1. Click `+` in the graph list to create a new graph.
2. From the CHZZK category in the node list, drag in CHZZK donation. When a donation arrives, flow exits EXIT and outputs Amount (won).
3. From Math and text, add Integer: A ≥ B, wire Amount (won) into A, and enter 10000 in B.
4. From Control flow, add If. Wire the donation node's EXIT to ENTER, and wire the comparison result to Condition.
5. From Interactions, add Pour liquid and wire the If node's If true output to ENTER.
6. Enable the graph with its eye icon.
7. Enter 15000 in the donation node's Test amount field and click Test to confirm water pours. Change it to 5000 and test again — nothing should pour.

Every event node includes test fields and a Test button so you can test offline. Disabled graphs will not run tests either.

#### Editing a Simple Setup Rule in the Node Editor

- Once edited in the node editor, the rule displays Edited and stops regenerating its graph from Simple setup. The graph now controls its behavior, while the Simple setup switch still turns it on and off.
- Choose Back to Simple setup from the rule's menu to rebuild the graph from the Simple setup fields (discarding node-editor edits).
- If nodes in an auto-generated graph overlap, run Format layout from the `⋯` menu.

#### Sharing Graphs

Use Export to clipboard in the `⋯` menu to copy a graph as text, and Import from clipboard or Import from file… to load one. Imported graphs arrive disabled — always review graphs received from others before turning them on.

### Test

![Interaction Test card](img/guide-interaction-test.png)

Use the Test card at the bottom of Broadcast → Interactions to try reactions immediately without setting up rules or events. Each button runs its reaction once.

| Button | What it does |
|---|---|
| Throw | Throws props using your chosen target, force, and count (picks randomly from the library if none is selected). |
| Knock down | Knocks the avatar down. |
| Hit | Plays a single hit reaction on the chosen body part. Turn on Throw a small object to launch a prop as well. |
| Pour liquid | Pours liquid with your chosen amount and direction (at the face, from above, left, or right). |
| Sticker | Applies one of your pictures at random. |
| Reset | Clears active props, liquid, and stickers and restores the avatar's normal pose. |

## Basic and Pro

| Feature | Basic | Pro |
|---|---|---|
| View the Broadcast page | Available | Available |
| Platform, Discord, and WebSocket connections | Locked | Available |
| Simple setup, Donation display, Test | Locked | Available |
| Node editor | View, pan, and zoom only | Edit and run |

Even on Basic, your saved logins, rules, and graphs remain safely stored while locked.
