---
icon: Help
keywords: 错误 报错 不能用 打不开 没反应 黑屏 没声音 卡顿 变慢 粉色 故障 反馈 问题
related: 05-find-and-undo, 93-updates-and-backup, 13-license
---
# 解决问题

找到符合的症状，从上往下依次尝试。不知道设置在哪里时，在应用里按 [[Ctrl+F]] 按名称查找。

## 启动与角色 {#start}

<details markdown="1"><summary>应用启动到一半停住了</summary>

1. 按住 [[Shift]] 启动应用。这样启动时不开启摄像头和麦克风。
2. 打开后，在 {icon:Input} 设备里一个一个开启，找出问题出在哪里。
3. 还是停住的话，换一个角色启动试试。

</details>

<details markdown="1"><summary>提示文件已被修改</summary>

从 BOOTH 购买记录重新下载 ZIP，解压到新文件夹再启动。如果是杀毒软件删掉了文件，请把那个文件夹排除在扫描之外。角色和设置都会保留。

</details>

<details markdown="1"><summary>画面里看不到角色</summary>

按 [[Ctrl+3]]，让全身进入画面。还是看不到，就在 {icon:Menu} 菜单窗口的 `⋯` 里点按“摄像机回到初始视图”。最后点按同一处的“全部重置”。服装、表情、位置和大小也会回到最初状态。

</details>

<details markdown="1"><summary>部分地方是粉色或不显示</summary>

在 Unity 项目里检查那部分的材质和着色器，然后[重新制作](02-avatar-exporter.md#again)。某些着色器在 {icon:Settings} 设置的“性能”里更换“渲染模式”后也能显示出来。

</details>

<details markdown="1"><summary>头发或衣服缠在一起了</summary>

在 {icon:Menu} 菜单窗口的 `⋯` 里点按“重置”。

</details>

## 面部与手 {#tracking}

<details markdown="1"><summary>摄像头打不开</summary>

1. 退出 Discord、Zoom、OBS 等正在用摄像头的应用。
2. 在 Windows 设置里确认应用可以使用摄像头。
3. 重新插上摄像头，在 {icon:Input} 设备的“摄像头”里重新选择。

要和其他应用一起用，打开[“共享摄像头”](30-webcam.md#share)。

</details>

<details markdown="1"><summary>已经开启，角色却不动</summary>

在 {icon:Input} 设备的“追踪来源”里，确认不动的部位选的是自己连接的设备。如果正在摆姿势，先[解除姿势](05-avatar-menu.md#poses)。

</details>

<details markdown="1"><summary>脸朝向一边</summary>

看着正前方，点按“摄像头”里的“正面校准”。

</details>

<details markdown="1"><summary>无法眨单眼，或眼睛闭不严</summary>

在 {icon:Motion} 动作的面部里，把“眨眼”的模式改为“智能”。如果闭得不够，做一次[“自动面部设置”](35-tune-face.md#auto)。

</details>

<details markdown="1"><summary>手抖动，或手臂扭曲</summary>

调高“追踪来源”里的“手部防抖”。手臂扭曲时，重新做一次[“校准距离”](36-tune-body.md#arms)。

</details>

<details markdown="1"><summary>收不到 iPhone 或其他应用的动作</summary>

1. 确认两台设备在同一个 Wi-Fi 下。
2. 如果看到“在防火墙中允许”，点按它。
3. 如果没有看到，检查 Windows 安全中心的防火墙是否阻止了所有传入连接。阻止的话请解除。

</details>

## 直播与录制 {#output}

<details markdown="1"><summary>OBS 里没有 Spout2 Capture</summary>

安装[OBS 用插件](41-obs.md#connect)，然后重启 OBS。

</details>

<details markdown="1"><summary>OBS 里角色后面是黑的</summary>

在 {icon:Output} 输出最上方的“背景”里选择“仅角色”，再在 OBS 的 Spout2 Capture 里选择使用 Alpha 的合成方式。步骤见[透明叠加](41-obs.md#alpha)。

</details>

<details markdown="1"><summary>Discord 或 Zoom 里看不到摄像头</summary>

从系统托盘完全退出那个程序，再重新打开。还是没有的话，在 {icon:Output} 输出里点按“虚拟摄像头”展开，如果出现“安装…”或“重新注册…”，就点按它。

</details>

<details markdown="1"><summary>直播里的样子和我的画面不一样</summary>

使用多台摄像机时，送出的是正在播出的摄像机画面。点按应用顶部的直播提示，查看[正在送出的画面](09-output.md#what-is-sent)。

</details>

<details markdown="1"><summary>无法录制，或录制中断</summary>

检查保存的磁盘是否还有空间。把显卡驱动更新到最新，并确认能在 `视频\Avatar Live` 文件夹里创建文件。如果是 Windows N 版本，需要安装媒体功能包。

</details>

## Discord 屏幕共享 {#share}

<details markdown="1"><summary>列表里没有 Avatar Live</summary>

在 {icon:Output} 输出里打开“Discord”的开关，然后在 Discord 的应用程序栏里找 Avatar Live Share Output。

</details>

<details markdown="1"><summary>游戏画面是黑的</summary>

把游戏改为无边框窗口模式。如果是以管理员身份启动的 Avatar Live，请改用普通方式启动。

</details>

<details markdown="1"><summary>声音传不出去，或通话声音传回来</summary>

按顺序检查[没有声音时](44-discord-share.md#sound)。如果声音传回来，确认 Windows 的默认设备是平时听声音用的耳机。

</details>

## 打赏与聊天反应 {#broadcast}

<details markdown="1"><summary>收到打赏，角色却没有反应</summary>

1. 在 {icon:Broadcast} 直播窗口的“连接”里确认该平台已连接。如果登录失效，请重新登录。
2. 在“互动”里确认该反应已开启，最低金额也正确。
3. 点按反应的 `▶` 试一下。这样也不出现的话，检查物体或图片是否为空。
4. 刚出现过的反应，要过了设定的时间才会再次出现。

</details>

<details markdown="1"><summary>Discord 里好友看到应用已关闭的提示</summary>

Avatar Live 要处于运行状态，“连接”里的“Discord”也要打开。还要确认那个频道是[已连接的频道](51-discord-friends.md#connect)。

</details>

## 一起直播 {#session}

<details markdown="1"><summary>进不了好友的房间</summary>

先看大家是否都是最新版本。5.0.2 及更早的版本无法和 5.1.0 连接。再确认开房的人已开启服务器，地址、端口和密码正确。如果是家庭网络以外的好友，请按照[连接不上时](09-session.md#trouble)的说明操作。

</details>

<details markdown="1"><summary>对方显示成别的角色</summary>

确认对方是否同意发送角色。不允许发送的角色会显示为替代角色。

</details>

## 卡顿或模糊时 {#slow}

从上往下依次尝试，有好转就停下。

1. 在 {icon:Output} 输出的“画质”里把分辨率降低一档。
2. 在 {icon:Effects} 效果里把开着的效果一个一个关掉看看。
3. 关掉按摄像机分别送出的功能。
4. 在 {icon:Input} 设备的“追踪质量”里改为“均衡”或“节能”。

如果画面发白发糊，在 {icon:Effects} 效果里调弱光晕类效果和模糊。更多方法见[让应用更轻快](92-performance.md)。

## 还是不行，请告诉我们 {#report}

1. 问题刚发生后，点按 {icon:Settings} 设置的“诊断”，再点按“发送错误报告”。
2. 写下当时在做什么、结果怎样。写上使用的设备和角色类型，能更快找到原因。
3. 想收到回复就写上联系方式，然后发送。

    ![错误报告窗口](img/g-320.png#3x4)

> 🔒 只有点按发送时，错误报告才会传出。你写的内容会和诊断信息一起发送。

## 支持与不支持的内容 {#support}

| 类别 | 支持的内容 |
|---|---|
| 角色 | `.vavatar`、`.vrm`（0.x 和 1.0）、`.warudo`、`.vsfavatar`、`.meligo` |
| 角色的功能 | 表情菜单、动画控制器、PhysBone、面部追踪表情 |
| 设备 | 摄像头、麦克风、iPhone、VMC、SteamVR、Ultraleap、游戏手柄（拿在手里需要 {pro}）、VR 头显面部追踪（实验性） |

`.warudo`、`.vsfavatar`、`.meligo` 文件，以及 VRM 0.x 的特殊着色器，看起来可能和原应用不同。应用里标为实验性的功能，结果可能因设备和环境而异。
