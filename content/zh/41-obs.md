---
where: 输出 › OBS
icon: Output
keywords: OBS Spout2 透明 插件 Streamlabs 色度键 绿幕 推流软件
related: 09-output, 66-many-cameras, 46-broadcast-studio
---
# 把角色放进 OBS

把角色放进 OBS 画面。背景是透明的，可以直接叠在游戏上。

## 连接 {#connect}

只需做一次。OBS 和 Avatar Live 要在同一台电脑上。

1. 在快捷栏打开 {icon:Output} 输出，打开“OBS”的开关。从这时起开始送出画面。
2. 要叠在游戏上，就在窗口最上方的“背景”里选择“仅角色”。
3. 点按“OBS”展开，再点按“设置方法”。

    ![在输出窗口里展开的 OBS](img/g-095.png#3x4)

4. 点按“打开下载页面”，安装 OBS 用的 Spout2 插件，然后退出 OBS 再重新打开。如果显示“OBS 已有 Spout2”，说明已经装好了，直接跳过。
5. 在 OBS 的来源列表点按 `+`，选择 Spout2 Capture。

    ![OBS 的添加来源列表](img/g-096.png)

6. 在发送端名称里选 Avatar Live。OBS 里就会出现角色。

以后只要打开“OBS”的开关即可。

## 透明叠加 {#alpha}

如果角色后面是黑色的，检查三处。

1. 看看“输出”窗口最上方的“背景”是不是“仅角色”。
2. 点按“OBS”展开，看看“发送透明度”是否打开。
3. 在 OBS 里双击 Spout2 Capture，把合成方式（Composite mode）改为使用 Alpha 的方式。

![黑色背景](img/g-097.png) ![透明背景](img/g-098.png)

## 分别送出各个摄像机 {pro} {#per-camera}

放了多台摄像机时，可以让每台摄像机作为 OBS 里的单独来源送出。最多三台。

1. 在快捷栏打开 {icon:Camera} 摄像机，展开要送出的摄像机。
2. 打开“通过 Spout2 单独发送”，在弹出的窗口里点按“开启”。
3. 在 OBS 里再添加一个 Spout2 Capture，选择“接收端中的名称”里写的那个名称。

> ⚠️ 每开启一台摄像机，就要多画一次画面，显卡会更忙。卡顿时把“尺寸”调小。

## 出问题时 {#trouble}

- 来源列表里没有 Spout2 Capture：安装插件后，完全退出 OBS 再打开。
- 发送端名称里没有 Avatar Live：确认应用里“OBS”的开关是打开的。
- 改过“发送端名称”后不显示了：在 OBS 里重新选择新名称。

Spout2 的使用条款见 [Spout2 声明](13-license.md#spout2)。
