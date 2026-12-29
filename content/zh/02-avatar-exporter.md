---
icon: Menu
keywords: 导出器 Unity VCC ALCOM vavatar 转换 导出 VRChat Modular Avatar 模型
related: 03-launcher-and-library, 24-outfits-and-colors, 12-troubleshooting
---
# 制作角色文件

把 Unity 里的 VRChat 角色做成能在 Avatar Live 打开的文件。服装、表情菜单和摆动效果都原样保留。

如果已经有 `.vavatar` 或 `.vrm` 文件，跳过本页，[直接打开](03-launcher-and-library.md#open)。

## 安装导出器 {#install}

1. 点按下面的按钮，把仓库添加到 VCC 或 ALCOM。

    [把仓库添加到 VCC · ALCOM](vcc://vpm/addRepo?url=https%3A%2F%2Fraw.githubusercontent.com%2Fzzubi-works%2Favatar-exporter%2Fmain%2Findex.json){button}

2. 在角色项目的包列表里添加 Curious Bobby - Avatar Exporter。
3. 用 Unity 打开这个项目。

如果按钮打不开，复制下面的地址，填到 VCC 的 Settings → Packages → Add Repository 里。

```text
https://raw.githubusercontent.com/zzubi-works/avatar-exporter/main/index.json
```

如果下载的是 `.unitypackage`，用 Unity 的 Assets → Import Package → Custom Package… 导入。

## 做成文件 {#export}

1. 打开有角色的场景。
2. 在 Unity 顶部菜单点按 Curious Bobby → Avatar Exporter。

    ![Unity 里的角色导出器](img/g-022.png#3x4)

3. 确认角色栏里是你的角色。如果是空的，点按查找角色，或从 Hierarchy 拖进来。
4. 设置在 Avatar Live 中显示的名称和输出文件夹。
5. 点按导出 .vavatar。
6. 完成后点按显示文件，确认做好的文件。
7. 在 Avatar Live 里[打开](03-launcher-and-library.md#open)这个文件。

和上传到 VRChat 时一样，Modular Avatar 和 VRCFury 会一起处理，不用事先合并。菜单里没有的表情也想用的话，展开表情剪辑（可选）来添加。

## 改过角色之后 {#again}

在 Unity 里换了衣服或发型后，用同样的方法重新导出，在 Avatar Live 里打开新文件。在应用里做过的设置可以保留。

> 💡 在 {icon:Settings} 设置的“设置文件”里打开“自动重载导出文件”，每次重新导出，应用里的角色会自动更新。

## 做道具文件 {#props}

帽子、杯子、椅子之类的物件，也可以在 Unity 里做成 `.vprop` 文件，[放进房间或装到角色身上](63-objects.md#add)。

1. 在 Unity 顶部菜单点按 Curious Bobby → Prop Exporter。
2. 把物件拖进对象或预制件栏。
3. 设好文件名和保存文件夹，点按导出 .vprop。

## 出问题时 {#trouble}

- 导出按钮点不动：退出播放模式，等 Unity 读完脚本。控制台里有红色错误时，先修好。
- 部分地方是粉色：确认那部分材质在 Unity 里显示正常，然后重新导出。
- 衣服或饰品没出现：看看它在 Unity 里是否被关掉了。
- 找不到原因：点按导出器的发送诊断，开发者可以帮你查看。角色文件会加密后一起发送。

角色和服装能否用于直播，以制作者的使用规约为准。也请看[角色与道具](13-license.md#avatars)。
