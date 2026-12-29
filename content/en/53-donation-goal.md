---
where: Broadcast › Interactions
icon: Broadcast
edition: pro
keywords: donation alert card goal bar chat box show chat emote overlay
related: 09-interactions, 63-objects, 50-connect-channels
---
# Show donations and chat on screen

Show donors' names and messages, your donation goal, and chat in the space where your avatar is.

## Stack donation cards {#box}

1. In the hotbar, open {icon:Broadcast} Broadcast and turn on “Donation display” under “Interactions”.
2. Drag the box that appears on screen to where you want it.
3. Under “Test card”, click “Add a test card” to see how it looks.

    ![Donation cards](img/g-136.png)

Under “Events”, choose whether bits, subscriptions, and channel points show too. Under “Colors by amount”, change the card color by amount. To leave out small donations, set a minimum amount.

## Donation goal bar {#goal}

1. Turn on “Donation goal”. A bar appears on screen.
2. Enter a “Name” and a “Goal amount”.

The bar fills with every donation. To start over, enter 0 in “Collected”.

![The donation goal bar](img/g-137.png)

## Show chat {#chat}

1. In the hotbar, open {icon:Studio} Scene, and under “Objects”, click “Add object” and choose “Screen”.
2. Under “Shows”, choose “Chat”.
3. Drag the screen into place.

Chat from every connected platform appears. Kick chat doesn't. Set the text size, the number of lines, and whether to show emotes here too.

## If something goes wrong {#trouble}

- A card doesn't appear: Check whether the donation is below the minimum amount, and whether it's turned on under “Events”.
- Donations from SOOP, YouTube, Toonation, or Bilibili don't appear: Keep “CHZZK donation” under “Events” turned on. This switch also turns the donation cards of other platforms on and off.
- The room hides it: Move the box toward the camera.
