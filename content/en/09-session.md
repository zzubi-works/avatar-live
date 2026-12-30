---
where: Broadcast › Connections › Session
icon: Broadcast
edition: pro
keywords: collab collaboration remote multiplayer port forwarding firewall server friend together
related: 68-several-avatars, 51-discord-friends, 13-license
---
# Stream with a faraway friend on one screen

Bring avatars on different PCs into one room. Your friend's movements show up on your screen as they happen.

Everyone needs {pro} and the latest version of Avatar Live. Version 5.0.2 and earlier can't connect to 5.1.0. One person opens the room and the others join.

## Open a room {#host}

1. In the hotbar, open {icon:Broadcast} Broadcast and open “Session” at the bottom of “Connections”.
2. Under “Open a server”, set a “Password” and “Max people”.
3. Turn on “Server”. The first time, read the notice, agree, and click “Enter”.
4. Give your friends the address and password.

    ![Open a server](img/g-143.png#3x4)

If your friend is in the same house, give them the “LAN address”. If they're in another home, give them the public (external) IP shown in your router's settings and the port `47700`, and [set up your router](#trouble).

## Join a room {#join}

1. Open “Join” under “Session”.
2. Enter the address you got in “Address”, and type “My name” and “Password”.
3. Turn on “Connect”. The first time, read the notice and agree.

To leave, turn off “Connect”.

## See each other's avatars {#place}

- Turn on “Share data” to see each other's avatars as they are. The first time, it turns on only after you check the consent box that appears just below. With it off, you see stand-in avatars for each other.
- Turn on “Layout sync” to stand where the host set.
- Turn on “Share the host's scene” to make the room and lights match too. A room bought separately must also be owned by the person receiving it.
- You also see the videos the host plays on screens in the room. Everyone must agree to “Share data”, and people who join must turn on “Share the host's scene”. Each file can be up to 384 MB.
- To hear those videos, turn on “Host video sound” under “Individual settings”. The sound may also go out on your stream.
- Under “People”, move each person or choose an avatar to show in their place. Places you move yourself change only on your screen.
- Turn on “Lock places” so only the host can move places.
- Under “Individual settings”, choose separately whether to send your avatar and room, and whether to receive theirs.
- The person who opened the room can click “Kick” or “Ban” under “People”. A banned name can't come in again.

![Avatars gathered on one screen](img/g-144.png)

## Before you send your avatar {#before-sending}

First check the creator's terms to see whether you may send your avatar to another person's PC. If it isn't allowed, turn off “Send my avatar”. VRM files that forbid redistribution aren't sent. For details, see [Avatars and props](13-license.md#avatars).

## When it won't connect {#trouble}

First check that the server is on, the address and password are correct, and everyone has the latest version.

<details markdown="1"><summary>A friend in another home can't get in</summary>

The host must open a port on their router.

1. Find the IPv4 address of the host PC. It's shown as “LAN address” in the app.
2. Open the port forwarding menu in your router settings.
3. Enter the following.

| Setting | Value |
|---|---|
| Internal IP | The host PC's address |
| External port, internal port | `47700` |
| Protocol | Both TCP and UDP |

If you changed the port in the app, enter that number. Friends in another home can't connect to an address that starts with `192.168`. If it stops working a few days later, the PC's address changed. Reserve a DHCP address on the router to keep it the same.

</details>

<details markdown="1"><summary>The address is right but there's no answer</summary>

Allow Avatar Live in the Windows firewall on the host PC. You don't need to turn the whole firewall off. If you make the rule yourself, allow TCP and UDP inbound on the session port.

</details>

<details markdown="1"><summary>Port and firewall are set but it still doesn't work</summary>

If your internet provider shares one address among many homes (CGNAT), no one can connect from outside. Ask your provider whether you can use a public IP. If two routers are chained, open the port on the outer router too. Some routers don't work when tested on the same Wi-Fi, so try with a friend somewhere else.

</details>

<details markdown="1"><summary>Your friend's avatar doesn't appear</summary>

VRM files that forbid redistribution aren't sent. Put the same file into the folder opened by “Open folder” on the receiving PC, and click “Find again”.

</details>

## What gets sent {#data}

- The host's PC acts as the server. Avatar Live's servers don't store avatars.
- Avatar files are sent encrypted and deleted from the receiving PC when the session ends.
- The signals that carry movements and expressions don't use the same encryption as avatar files.
