---
where: Broadcast › Interactions
icon: Broadcast
edition: pro
keywords: roulette wheel spin raffle odds penalty dice winner chat command
related: 09-interactions, 53-donation-goal, 51-discord-friends
---
# Roulette and dice

When a donation comes in, the roulette spins and your avatar does what it lands on. You can roll dice too.

## Spin the roulette {#roulette}

1. In the hotbar, open {icon:Broadcast} Broadcast and turn on “Stream roulette” under “Interactions”.
2. Under “Slices & odds”, type names and set their weights. A higher weight comes up more often. The odds appear below.
3. Under “Win action”, choose what happens when a slice wins. Choose an expression, a throw, a sound, a quick action, or reading aloud.
4. Click “Test” to spin it.

    ![The stream roulette](video/g-138.mp4)

## Spin from donations and chat {#auto}

- Donations: Turn on “Donation trigger” and set a minimum amount. It's off at first.
- Chat: Turn on “Chat command” and set a word such as `!roulette`. Set a cooldown too, so it doesn't spin too often.

If several come in at once, each waits its turn. Results are kept in “Winners”, and you can save them to a file. Click “Skip” to pass over the one spinning now, or “Clear” to remove the ones waiting.

## Roll the dice {#dice}

1. Open “Dice” and set the “Count”.
2. Click “Test” to roll the dice on screen.
3. Turn on “Roll on a donation” or “Roll on a chat command”.

Change the size, color, and place under “Look and position”. To make a rolled number do something else, use the [Node editor](09-node-editor.md).

## If something goes wrong {#trouble}

- It doesn't spin on a donation: Check that “Donation trigger” is on and that the platform is on.
- The roulette covers your avatar: Change its place and size under “Overlay”.
