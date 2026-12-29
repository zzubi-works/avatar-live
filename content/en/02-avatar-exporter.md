---
icon: Menu
keywords: exporter Unity VCC ALCOM vavatar convert export VRChat Modular Avatar VRCFury
related: 03-launcher-and-library, 24-outfits-and-colors, 12-troubleshooting
---
# Make an avatar file

Turn your VRChat avatar in Unity into a file that Avatar Live can open. Its outfits, expression menu, and physics come with it.

If you already have a `.vavatar` or `.vrm` file, skip this page and [open it](03-launcher-and-library.md#open).

## Install the exporter {#install}

1. Click the button below to add the repository to VCC or ALCOM.

    [Add the repository to VCC · ALCOM](vcc://vpm/addRepo?url=https%3A%2F%2Fraw.githubusercontent.com%2Fzzubi-works%2Favatar-exporter%2Fmain%2Findex.json){button}

2. In your avatar project's package list, add Curious Bobby - Avatar Exporter.
3. Open that project in Unity.

If the button doesn't open anything, copy the address below and add it in VCC under Settings → Packages → Add Repository.

```text
https://raw.githubusercontent.com/zzubi-works/avatar-exporter/main/index.json
```

If you got a `.unitypackage`, add it in Unity with Assets → Import Package → Custom Package….

## Make the file {#export}

1. Open the scene that has your avatar.
2. In the menu at the top of Unity, click Curious Bobby → Avatar Exporter.

    ![The Avatar Exporter in Unity](img/g-022.png#3x4)

3. Check that your avatar is in the Avatar field. If it's empty, click Find avatars or drag it in from the Hierarchy.
4. Set the name to show in Avatar Live and the output folder.
5. Click Export .vavatar.
6. When it finishes, click Show file to check the file you made.
7. [Open the file](03-launcher-and-library.md#open) in Avatar Live.

Modular Avatar and VRCFury are processed as they are when you upload to VRChat. You don't need to merge anything beforehand. To use expressions that aren't in the menu, open Expression clips (optional) and add them.

## After you change your avatar {#again}

After you change clothes or hair in Unity, export again the same way and open the new file in Avatar Live. You can keep the settings you made in the app.

> 💡 Turn on “Auto-reload exports” under “Settings files” in {icon:Settings} Settings, and the avatar in the app updates each time you export.

## Make a prop file {#props}

You can also turn things such as a hat, a cup, or a chair into a `.vprop` file in Unity, and [place them in a room or attach them to your avatar](63-objects.md#add).

1. In the Unity menu at the top, click Curious Bobby → Prop Exporter.
2. Drag the object into the Object or prefab box.
3. Set the file name and output folder, then click Export .vprop.

## If something goes wrong {#trouble}

- You can't click the export button: Leave Play mode and wait until Unity finishes loading scripts. If there are red errors in the Console, fix them first.
- Some parts are pink: Check that the material of that part looks right in Unity, then export again.
- Clothes or accessories are missing: Check that they aren't turned off in Unity.
- You can't tell what's wrong: Click Send Diagnostics in the exporter so the developer can look into it. Your avatar file is encrypted and sent along.

Whether you may use an avatar or outfit on stream depends on its creator's terms. See also [Avatars and props](13-license.md#avatars).
