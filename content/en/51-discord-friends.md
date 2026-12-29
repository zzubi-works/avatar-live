---
where: Broadcast › Connections › Discord
icon: Broadcast
edition: pro
keywords: Discord bot commands slash reaction buttons points games roulette daily panel
related: 09-interactions, 50-connect-channels, 44-discord-share
---
# React to your Discord friends

When a friend in your Discord channel clicks a button, things fly at your avatar. You can use this even when you aren't streaming.

## Add the app to Discord {#add-app}

[Add the Avatar Live Discord app](https://discord.com/oauth2/authorize?client_id=1563157504995754014){button}

On the page that opens, choose where to add it.

| Choose | When |
|---|---|
| Add to server | You use it in a channel on your Discord server. You need permission to manage the server, and your friends don't have to do anything. |
| Add to my account | You don't have a server, or you use it in a group DM. Friends who want to type commands themselves need to add the app too. Friends who haven't added it click the buttons you post. |

This app doesn't read messages. It only receives commands and answers them.

## Link a channel {#connect}

1. In the Avatar Live hotbar, open {icon:Broadcast} Broadcast, and under “Connections”, click the round icon of “Discord” to turn it on. Then click its name to open it.
2. Click “Make a connect code”, then “Copy the code”. A code works once, within 10 minutes.
3. In the Discord channel, choose `/link`, paste the code, and send it.
4. In the app, check the channel name and click “Connect”.

    ![The Discord card](img/g-131.png#3x4)

## Post reaction buttons {#buttons}

1. In the linked channel, send `/panel`. A message with buttons is posted.
2. When a friend clicks a button, your avatar reacts.

    ![Things flying when a friend clicks a button](video/g-132.mp4)

Change the buttons' names and emoji under “Discord” in the app. You can make up to 25. For each button, choose in “Rule” which [reaction](09-interactions.md) it triggers.

You can also give a button a “Value”. To react bigger to a bigger value, enter that value in the minimum and maximum of the rule.

## Run point games {#games}

Each friend starts with points. They get more as time passes or when they check in, and spend them to send reactions or play games. Open games under “Point games” in “Discord”.

| Game | How to play |
|---|---|
| “Hit guess” | Friends bet on where the next thing thrown will hit. |
| “Face guess” | Friends guess your avatar's expression. |
| “Boss fight” | Friends fight a boss together. |
| “Prediction” | Write the “Question”, write the answers to choose from separated by `|`, and click “Open the prediction”. After “Close the bets”, choose the right answer. |

You can turn each game on or off, and set the highest bet and the number of plays a day. Click “New season” to put everyone back to the starting points. To let a friend run games too, enter that friend's Discord user ID in “Host IDs”.

## All the commands {#commands}

| Command | What it does |
|---|---|
| `/link` | Links this channel to your Avatar Live. |
| `/unlink` | Unlinks it. Only you and server admins can use it. |
| `/panel` | Posts the reaction buttons. Only you and server admins can use it. |
| `/react` | A friend picks a reaction. With none picked, the first one plays. |
| `/points` `/daily` `/gift` `/rank` | Friends check, earn, and share points. |

The commands for the games played with points are `/roulette`, `/slots`, `/highlow`, `/blackjack`, `/duel`, `/predict`, `/lottery`, `/race`, `/quiz`, and `/boss`.

When Discord is set to English, you see these names, such as `/link`, `/panel`, and `/react`. Set how many points are given and which games are open in the point games section of “Discord”. Points are saved on this PC, separately for each channel.

> 🔒 Your friends' Discord names and profile pictures are passed to your app and used for on-screen display and stickers.

## If something goes wrong {#trouble}

- A friend sees that it's off: Avatar Live must be running and “Discord” must be on.
- The code doesn't work: More than 10 minutes passed. Make a new one.
- A button is clicked but the avatar doesn't move: Check that the button's “Rule” isn't empty.
