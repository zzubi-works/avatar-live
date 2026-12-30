---
where: 输出 › 仅发送动作
icon: Output
keywords: VRChat OSC VMC 自拍追踪 表情 面捕 VRCFT
related: 34-vr-face, 33-trackers, 09-output
---
# 把动作发送到 VRChat 和其他应用

不发画面，只发动作。用摄像头就能让支持面部追踪的 VRChat 角色做出表情。

## 让 VRChat 角色动起来 {#osc}

1. 在 VRChat 里打开动作菜单，开启 Options → OSC → Enabled。
2. 在 Avatar Live 的快捷栏打开 {icon:Output} 输出，在下方的“仅发送动作”里打开“VRChat OSC”的开关。
3. 点按“VRChat OSC”展开，打开“VRCFaceTracking (FT/v2)”。“面部表情”也保持打开。

    ![仅发送动作](img/g-110.png#3x4)

| 项目 | 打开后 |
|---|---|
| “配合VRChat自拍追踪” | 不发送手臂，避免和 VRChat 的自拍追踪冲突。 |
| “上身、头部和骨盆追踪” | 发送上半身、头部和骨盆的动作。只有带有接收设置的角色才会动。 |
| “面部表情” | 发送表情。 |
| “VRCFaceTracking (FT/v2)” | 让为面部追踪制作的角色做出表情。在 Avatar Live 里也要打开同一个角色。 |
| “快速更新 (60 Hz)” | 发送得更流畅。 |

地址 `127.0.0.1` 和端口 `9000` 保持不变即可。只有当 VRChat 在另一台电脑上时，才改成那台电脑的地址。

## 发送到其他应用 {#vmc}

对于能接收 VMC 的应用，打开“VMC 输出”的开关，再点按名称展开，填入接收应用上标明的“端口”。默认值是 `39540`。如果也要发送表情，保持“形态键”打开。

## 出问题时 {#trouble}

- 提示 VRChat 占用了端口：关闭 Avatar Live 的“OSC 输入”，或把它的端口改成 `9002`。
- 表情不动：确认 VRChat 里开启了 OSC，Avatar Live 里打开了“VRCFaceTracking (FT/v2)”，并且那个角色带有面部追踪。
- 手臂或身体不动：只有带有手臂和身体接收设置的角色才会动。没有这个设置时，支持面部追踪的角色也只有表情会动。
- “请更换端口，以免接收自己发出的数据。”：把接收端口和发送端口设成不同的值。
