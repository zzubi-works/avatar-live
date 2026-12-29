---
where: 设备 › 追踪来源
icon: Input
keywords: VRCFT VRCFaceTracking Quest Pro Vive 面部追踪器 面捕 头显 表情
related: 33-trackers, 47-send-motion, 35-tune-face
---
# 用 VR 头显驱动面部

用支持面部追踪的 VR 头显驱动表情。直播 VR 游戏时使用。目前还是实验性功能。

## 连接 {#connect}

需要 VRCFaceTracking。它是他人制作的免费软件，可以在 Steam 下载。

1. 关闭 VRChat。如果开着，面部数据会被 VRChat 拿走。
2. 启动 VRCFaceTracking，确认有适用于你头显的模块。
3. 在快捷栏打开 {icon:Input} 设备，在“追踪来源”的“面部引擎”里选择“VRCFT”。旁边写着“VR 头显（实验性）”。

    ![在面部引擎里选择 VRCFT](img/g-058.png#3x4)

4. 头部和手选择 [SteamVR](33-trackers.md#steamvr)。
5. 看向正前方，点按“正面校准”。

## 出问题时 {#trouble}

- 关了 VRChat 还是收不到：关闭 VRCFaceTracking 后重新打开。
- 提示端口 9000 被占用：关闭 Avatar Live 的“OSC 输入”，或更改它的端口。
- 提示没有面部：在 VRCFaceTracking 里确认头显已连接。
