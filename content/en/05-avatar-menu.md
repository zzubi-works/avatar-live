# Avatar Menu

Use the outfits, hairstyles, expressions, and other controls built into your avatar by its creator. Available menu names and items vary by model.

## Changing Outfits and Expressions

![Submenu showing expression and outfit controls](img/guide-avatar-menu.png)

| Control | How it works |
|---|---|
| Toggle | Click once to turn on, and click again to turn off. Commonly used for outfits and accessories. |
| Button | Stays active only while held down, and resets when released. |
| Radial slider | Drag the handle to pick a value from 0% to 100%, adjusting linked colors, sizes, or expression strength. |
| 2D puppet | Drag left, right, up, or down to blend multiple expressions or parameters at once. |
| Submenu | Opens a nested menu folder. Click Back to return to the parent menu. |

## Quick Access to Frequent Items

![Context menu for Quick Actions, shortcuts, and favorites opened by right-clicking an item](img/guide-menu-context.png)

- Favorite: Pins the item near the top of the menu for fast access.
- Add to Quick Actions: Places a shortcut button on the bottom toolbar.
- Set shortcut: Assigns a keyboard hotkey or Stream Deck button to trigger the item.

For hotkey behavior, hold mode applies the item only while the key is held down, while toggle mode keeps it active until you press the key again.

## Poses and Tracking (Pro)

![Saved poses and My expressions](img/guide-menu-poses.png)

1. Click a pose tile to apply it.
2. Click the camera icon beside the pose to expand its tracking options.
3. Turn Facial, Head, Arms, Fingers, and Torso on or off individually.

Parts turned on follow your live tracking; parts turned off hold the saved pose. For example, turning Head off and Facial on keeps the head still while your facial expressions continue to move.

### Per-Pose Tracking

![Per-body-part tracking toggles on a pose card](img/guide-pose-tracking.png)

Click the camera icon next to a pose to toggle Facial, Head, Arms, Fingers, and Torso individually.

- Enabled parts: Follow your live tracking input.
- Disabled parts: Hold the saved pose.
- Example: Turn Arms off while leaving Head and Facial on to hold an arm pose while still moving your head and expressions.

## Default and AFK Poses

![Default pose and AFK pose selectors](img/guide-default-pose.png)

| Option | When it is used |
|---|---|
| Default pose | The baseline pose for body parts that are not currently being tracked. |
| AFK pose | The full-body pose applied when tracking is lost. |
| Waiting expression | The expression applied automatically while AFK. |
| Desk pose | The arm and hand pose used when your hands are not visible to the camera. |

Adjust how long Avatar Live waits before entering AFK mode in [When Tracking Is Lost](#when-tracking-is-lost).

### When Tracking Is Lost

![Tracking loss and AFK transition timing](img/guide-motion-afk.png)

AFK is the standby state entered when both face and body tracking are lost. Configure its timing under Avatar Menu → Default & AFK pose.

| Timing | Effect of increasing it |
|---|---|
| Wait | Holds your current pose longer before entering AFK during brief tracking dropouts. |
| Blend in | Transitions into the AFK pose more gradually. |
| Return | Blends back into live tracking more gradually once input resumes. |

Choose the pose and expression used while AFK in [Default and AFK Poses](#default-and-afk-poses).

## My Expressions

Click New expression to sculpt and save a custom face shape, or import a `.anim` expression file. Click a saved tile to apply it, or right-click it to assign it to Quick Actions or a hotkey.

![Custom expressions and add controls in My expressions](img/guide-my-expression.png)

1. Click New expression.
2. Adjust the facial shape keys to build your expression.
3. Use the Preview slider to check the expression from 0% (neutral) to 100%.
4. Save the expression.
5. Click its tile in My expressions to apply it.

You can also click Import .anim to load a Unity expression animation. Animated clips change expressions over time and follow the clip's loop setting.

### Transferring an Expression with .anim

Right-click a tile in My expressions and select Export .anim… to save it as a file. On another avatar that shares the same shape keys, use Import .anim to reuse that expression, or import the clip into Unity. Animated expressions keep their animation curves and loop settings. Blink, eye, and mouth tracking holds are not stored in `.anim` files, so configure those on the target avatar.

## Hand Gestures

![Left and right hand gesture controls](img/guide-gestures.png)

Choose gestures such as Fist, Peace, or Open Hand independently for your left and right hands. If your avatar binds expressions to hand gestures, those expressions change as well. Turn on Gestures from webcam hands to drive gestures from your real hand shapes.

## Resetting Parameters

Open Avatar parameters → Reset to defaults to restore outfit, expression, and other menu values to the avatar's defaults.

## Hierarchy and Shape Keys

![Meshes list and mesh/shape-key search](img/guide-mesh-search.png)

- Hierarchy: Displays your avatar's parts as a tree. Check or uncheck items to turn parts on or off.
- Eye icon: Hides a part visually while keeping it active behind the scenes.
- Meshes · Search meshes: Lists the avatar's visible meshes, and lets you type in Search meshes to find both meshes and shape keys at once. Clicking a shape key in the search results opens the Shape Keys panel already filtered to that query.
- Shape keys: Adjust face and body blendshapes directly. Manually locked values can override live tracking.
