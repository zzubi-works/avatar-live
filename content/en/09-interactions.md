---
where: Broadcast › Interactions
icon: Broadcast
edition: pro
keywords: donation live reactions toy hammer head pat reaction throw splash water sticker chat command follow subscribe rule cooldown knock down star balloon channel points
related: 50-connect-channels, 53-donation-goal, 09-node-editor
---
# React to donations and chat

A donation sends things flying, and a subscription pours water. Turn on a ready-made set, or set it up exactly the way you want.

## Turn on ready-made reactions {#ready}

This is the easiest way. First, [connect your streaming account](50-connect-channels.md).

1. In the hotbar, open {icon:Broadcast} Broadcast and click “Interactions”.
2. Under “Donation reactions”, turn on the switch of a row you like.
3. Click `▶` to see how it looks.

    ![Donation reactions](video/g-133.mp4)

It reacts to donations of 1,000 KRW or more. “Bigger with the amount” throws things for small donations, and splashes water or makes the head bigger for large ones.

## Make your own {#make}

1. Click `+` next to “Simple setup”.
2. On the left, choose the platform you stream on.
3. Turn on the ones you'll use from “Throw objects”, “Stick stickers”, and “Splash liquid”.
4. Click which events to react to. For donations, click again to set the amount.
5. Click “Make”. A rule appears in the list.

    ![Simple setup](img/g-134.png)

## Use reactions you bought {dlc} {#reactions}

Reactions sold separately, such as the toy hammer and the head pat, work once you [register your order number](08-rooms.md#packs). You need {pro} to set them off with donations or chat.

1. Under “Live Reactions” in “Simple setup”, click the picture of the reaction you want. This makes a rule that plays it for a donation of KRW 1,000 or more.
2. To change the amount or have chat trigger it, [open the rule and edit it](#rule).
3. Click `▶` to try it.

To change the face your avatar makes, open the rule and click “Expressions”. Choose one for each moment, such as “When hit” or “After the hit”. You can use My expressions too. If you choose several, they play in order. Each avatar keeps its own choices.

To do it with nodes, see [Use reactions in the node editor](09-node-editor.md#reactions).

In {basic}, use a hotkey. In {icon:Settings} Settings, open “Hotkeys · Hotbar”, click “Add a hotkey”, then type a name such as toy hammer in the search field and choose it.

## Ideas to try {#examples}

| What you want | Trigger | Action |
|---|---|---|
| Throw things on a follow | Twitch follow | Throw |
| Splash water above 10,000 KRW | CHZZK donation, minimum 10000 | Liquid |
| A big head for 100 star balloons | SOOP star balloon, minimum 100 | Proportions |
| Change lights with channel points | Twitch reward | Lighting |
| Dance when chat types `!dance` | Chat, message contains `!dance` | Avatar |

## Edit a rule {#rule}

Click a rule to open it. Turn it on or off with the switch, and right-click to rename, duplicate, or delete it.

![An open rule](img/g-135.png#3x4)

### When to react {#triggers}

Set this under “Triggers”. One rule can include several platforms.

- Donations and star balloons: Set a minimum and maximum amount.
- Chat: Type the words that must be included.
- Channel points: Type the reward's title.
- Discord: Choose the button a friend clicks and its value, or a mini-game result.
- “Me”: Reacts when you make an expression, blow, or [say a chosen phrase](55-voice-and-heart.md#voice), or when [your heart rate rises](55-voice-and-heart.md#heart).

### What to do {#actions}

Choose under “Action”.

| Action | What it does |
|---|---|
| Throw | Things fly in and hit your avatar. |
| Liquid | Splashes water, juice, honey, and the like. It runs down the body and gets it wet. |
| Sticker | Sticks a picture or a viewer's profile photo on your avatar. |
| Lighting | Changes color or brightness for a moment. |
| Avatar | Dances or strikes a pose. It can also turn tracking off for a moment. |
| Proportions | The head grows and then returns. |
| One-shot | Plays an animation once. |
| Quick action | Runs one feature you could put in the hotbar. |

### Throw things {#throw}

| Item | What you set |
|---|---|
| “Thing” | What to throw. If you choose several, one of them flies in. |
| “From” and “To” | Where it comes from and which part it hits |
| “Count” | How many to throw at once. Turn on “By amount” to throw more for bigger donations. |
| “Sounds” and “Effects” | The sound on impact and effects such as stars and hearts. Your own sound file works too. |
| “Expression when hit” | The expression to make while being hit |
| “Speed” | How fast it flies. You can change the weight and size too. |
| “More” | How it falls, how long it stays, sticking where it hits, and the trail behind it |

### Splash liquid {#liquid}

Under “Liquid”, choose water, juice, milk, honey, slime, ink, or gold. Set the force with “Speed” and “Amount”, and raise “Thickness” to make it run down slowly. It stops after the time you set, and wet clothes dry by themselves. Set how long drying takes under “Wet look (all liquids)”.

A splat sound is on at first. If you add your own sound, one of the two plays, so turn off the splat sound to use only yours.

### Stick a sticker {#sticker}

Under “Picture”, choose your own image, a web address, or the viewer's profile picture. If you choose a folder, one picture from it is used. You can also choose the part of the face, such as cheek, forehead, or nose. Animated pictures (GIF, APNG, WebP) work too.

### Change the lights {#light}

Choose which light to change, and its color, brightness, or preset. You can also turn lights on or off. After the time you set, the original lighting returns.

### Keep it from happening too often {#cooldown}

Turn on “Cooldown per viewer” so the same person has to wait the set time before the reaction happens again. Always turn it on for rules that react to chat. “Shared cooldown” lets it happen only once during the set time, no matter who sent it.

## Fall down and get up {#fall}

Use Knock the avatar down in the [Node editor](09-node-editor.md) to make your avatar fall when a donation comes in. Under “Falling and getting up”, set how long it lies there, how long it takes to get up, and the “Fall strength”. For an avatar that can't fall, you see a notice under “Test”.

## Try it before you stream {#test}

Click `▶` on a rule to send it a fake donation. Under “Test values”, you can change the amount, nickname, and message.

If it doesn't react to a real donation, check these in order.

1. Whether the platform is connected under “Connections”
2. Whether the rule's switch is on
3. Whether the minimum amount is higher than the donation
4. Whether it was dropped because the cooldown hadn't passed. This shows in “Recent events”.

### Try it without a rule {#test-card}

Under “Test” at the bottom, you can try throwing, knocking down, pouring liquid, and stickers right away. Click “Reset” to remove what stuck and dry what's wet.
