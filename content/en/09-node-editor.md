---
where: Broadcast › Interactions › Node editor
icon: Nodes
edition: pro
keywords: blueprint graph script WebSocket automation advanced variable condition reaction toy hammer head pat
related: 09-interactions, 56-scripts, 94-ai
---
# Build your own with nodes

Connect boxes with lines to make your own reactions. Use it for complex things Simple setup can't do. With {basic}, you can only look.

## When to use it {#when}

| What you want | What to use |
|---|---|
| Throw things on a donation | [Simple setup](09-interactions.md) |
| Dance once after three donations | Node editor |
| Change the lights when a die rolls 6 | Node editor |
| Receive signals from another program | Node editor |

## Open it {#open}

1. In the hotbar, open {icon:Broadcast} Broadcast, and under “Interactions”, click “Open” for the “Node editor”.
2. Choose a graph from the list on the left, or make a new one with `+`.

    ![The Node editor](img/g-141.png)

Click “Open in a separate window” to use it on another monitor. Graphs you turned on keep running after you close the window.

## Place and connect nodes {#nodes}

| To do this | Do this |
|---|---|
| Add a node | Drag it from the list on the right. To search by name, press [[Ctrl+K]] |
| Connect | Drag from a dot on one node to a dot on another. |
| Move around | Drag an empty spot. |
| Zoom in or out | Roll the wheel. |
| Select several | Drag a box with the right button. |
| Delete | Select it and press [[Delete]] |
| Copy, paste | [[Ctrl+C]], [[Ctrl+V]] |
| Undo | [[Ctrl+Z]] |

To remember a value, use “Variables”. They're handy for counting how many donations came in. When you have many graphs, group them at the bottom of the list.

Set the order of things by connecting a node's EXIT to the next node's ENTER. Connect values such as amounts and names to each other.

## Follow along: splash water above 10,000 KRW {#example}

1. Make a new graph with `+`.
2. Under CHZZK in the list, drag out CHZZK donation.
3. Add Integer: A ≥ B. Connect the donation node's Amount (won) to A, and enter `10000` in B.
4. Add If. Connect the donation node's EXIT to ENTER, and the comparison result to Condition.
5. Add Pour liquid, and connect If true of the If node to its ENTER.
6. Turn on the graph's switch.
7. Enter `15000` in the donation node's Test amount and click Test. If water splashes, it works.

    ![The finished graph](img/g-142.png)

## Use reactions you bought {dlc} {#reactions}

Reactions such as the toy hammer and the head pat don't have a node each. You choose them inside one node, “Do a reaction”.

1. In the list on the right, find “Do a reaction” and drag it out. It's under “Actions”.
2. Under “Reaction” in the node, choose the one you want, such as the toy hammer or the head pat.
3. Connect the donation node's EXIT to the ENTER of “Do a reaction”.

> ℹ️ This node is in the list only on a PC with at least one reaction you bought. After buying one, [register your order number](08-rooms.md#packs).

## Find the nodes that slow the app {pro} {#cost}

1. Click “Time” on the right and turn on “Measure run time”.
2. Stream as usual, or click Test.
3. The graphs and nodes that take long appear at the top. Start by cutting down the ones under “Every frame”. Those nodes run without stopping.

## Continue from Simple setup {#from-rule}

Open a rule and click “Open in editor…” to open that rule as nodes. After you change it, Simple setup shows “Edited”, and from then on it runs as the nodes say. Click “Back to Simple” to discard the changes made in nodes.

## Share what you made {#share}

Click “Export to clipboard” in `⋯` below the list to copy it as text. The other person clicks “Import from clipboard”. If they received a file, they click “Import from file…”. Imported graphs are off, so look over what they do before turning them on.

## Connect other programs {#websocket}

Turn on “WebSocket” under “Connections” in {icon:Broadcast} Broadcast, and programs on the same PC can send and receive signals at `ws://127.0.0.1:19190`. Handle incoming signals with the On WebSocket message node.

## If something goes wrong {#trouble}

- Nothing happens when you click test: Check that the graph's switch is on.
- A reaction you bought isn't in the node list: You can't find it by a name such as toy hammer. Search for “Do a reaction”. If it still isn't there, check that you registered your order number.
- Nodes won't connect: The value types are different, or the line would loop back to itself.
- Nodes overlap: Click “Format layout” in `⋯`.
