---
where: 输出 › 仅发送动作
icon: Output
keywords: VRChat OSC VMC 表情 面捕 VRCFT
related: 34-vr-face, 33-trackers, 09-output
---
# 把动作发送到 VRChat 和其他应用

不发画面，只发动作。用摄像头就能让支持面部追踪的 VRChat 角色做出表情。

## 让 VRChat 角色做出表情 {#osc}

1. 在 VRChat 里打开动作菜单，开启 Options → OSC → Enabled。
2. 在 Avatar Live 里打开和 VRChat 中相同的角色。需要使用支持面部追踪的角色。
3. 在快捷栏打开 {icon:Output} 输出，在下方的“仅发送动作”里打开“VRChat OSC”的开关。表情会马上开始发送。

    ![仅发送动作](img/g-110.png#3x4)

点按“VRChat OSC”，会展开“地址”“端口”和“快速更新 (60 Hz)”。打开“快速更新 (60 Hz)”，表情会更流畅。地址 `127.0.0.1` 和端口 `9000` 保持不变即可。只有当 VRChat 在另一台电脑上时，才改成那台电脑的地址。

## 发送到其他应用 {#vmc}

对于能接收 VMC 的应用，打开“VMC 输出”的开关，再点按名称展开，填入接收应用上标明的“端口”。默认值是 `39540`。如果也要发送表情，保持“形态键”打开。

## 出问题时 {#trouble}

- 提示 VRChat 占用了端口：关闭 Avatar Live 的“OSC 输入”，或把它的端口改成 `9002`。
- 表情不动：先确认角色的表情在 Avatar Live 里会动。再确认 VRChat 里开启了 OSC，并且 VRChat 和 Avatar Live 用的是同一个角色。
- “此角色没有面部追踪参数，因此不会发送。”：打开支持面部追踪的角色。
- “请更换端口，以免接收自己发出的数据。”：把接收端口和发送端口设成不同的值。
