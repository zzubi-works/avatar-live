---
where: Broadcast › Connections
icon: Broadcast
edition: pro
keywords: Twitch CHZZK SOOP YouTube Kick Toonation Bilibili log in account donation chat connect star balloon SuperChat
related: 09-interactions, 51-discord-friends, 45-go-live
---
# Connect your streaming accounts

Let Avatar Live receive the donations, chat, and subscriptions from your stream. Log in once, and it connects by itself from then on.

## Log in {#connect}

1. In the hotbar, open {icon:Broadcast} Broadcast and click “Connections”.
2. Click the round icon of the platform you stream on to turn it on. Click its name to open its settings.

    ![The Connections tab](img/g-130.png#3x4)

3. In the browser page that opens, log in with your streaming account and click Allow.
4. Return to the app and check that it shows Connected.

For YouTube, turn it on, click its name, and click “Sign in with Google”. When a code appears, click “Copy”, then “Open Google”, and paste the code into the page that opens.

Once it shows Connected, you can make your avatar [react to donations and chat](09-interactions.md).

> 🔒 CHZZK and SOOP logins go through the Avatar Live server and aren't kept on the server. Your login is saved on this PC. For Kick, your login token and channel information are stored on the Avatar Live server, and the token is encrypted. They're deleted once Kick is disconnected on every linked PC. [Privacy Policy](legal-privacy.md)

## What each platform sends {#platforms}

| Platform | What you receive |
|---|---|
| CHZZK | Chat, donations, subscriptions |
| SOOP | Chat, star balloons, ad balloons, video balloons, stickers, subscriptions, gifts, battle missions |
| Twitch | Chat, channel points, subscriptions, bits, follows, raids, hype trains, whispers |
| Kick | Subscriptions, gifted subscriptions, channel points, KICKs. Chat isn't received. |
| YouTube {beta} | Chat, SuperChat, memberships |
| Bilibili {beta} | Danmaku chat, gifts, SuperChat, guards |
| Toonation | Donations |

Douyin can't be used yet.

## Platforms where you can enter a key instead {#keys}

- Toonation: Copy the key from the address of your Toonation alert widget, paste it into “Alert key”, and click “Save”.
- YouTube: If “Sign in with Google” doesn't work, you can enter an “API key” instead. In “Video”, enter the address of the video you're streaming. YouTube limits how much can be checked in a day, so a long stream may stop receiving chat and donations.
- Bilibili: Choose web danmaku and enter your room number or address. If nicknames appear hidden, also enter “Cookie”. To use the official Open Live, you need all of the access key ID, secret, app ID, and identity code.

## What each edition can do {#editions}

Connecting streaming accounts and reacting work in {pro}. With {basic}, you can only show chat on the chat panel of a room you bought separately.

## If something goes wrong {#trouble}

- You're asked to log in again: Turn that platform off and on, then log in.
- SOOP says the stream isn't on: Start your stream, and it connects by itself after a moment.
- “Receive whispers” on Twitch won't change: You can change it only before you log in.
- It says another program is using the port: Restart your PC and open Avatar Live first.
- It's connected but nothing happens: Check whether donations or chat show up in “Recent events”. If they do, check your [reaction settings](09-interactions.md#test).
