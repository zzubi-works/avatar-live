---
where: 输出 › NDI®
icon: Output
keywords: NDI 双机 双电脑直播 推流机 网络 局域网 DistroAV
related: 41-obs, 09-output
---
# 发送到另一台电脑

直播用另一台电脑时，通过家里的网络把角色画面发过去。

## 连接 {#connect}

两台电脑要连在同一个路由器上。接收电脑的 OBS 需要能接收 NDI® 的插件。

1. 在接收电脑上安装 [DistroAV](https://github.com/DistroAV/DistroAV/releases)，并按它的说明安装 NDI Runtime。装完后重启 OBS。
2. 在运行角色的电脑上，打开快捷栏的 {icon:Output} 输出，打开“NDI®”的开关。

    ![在输出窗口里展开的 NDI®](img/g-099.png#3x4)

3. 不要房间、只送出角色的话，在窗口最上方的“背景”里选择“仅角色”。
4. 在接收电脑的 OBS 里添加来源 `+` → NDI Source，选名称里带 Avatar Live 的那个。

不用 OBS、只想确认画面是否传到，也可以用 [NDI Tools](https://ndi.video/tools/) 里的 Studio Monitor。

## 各摄像机分开发送 {pro} {#per-camera}

在 {icon:Camera} 摄像机窗口里展开摄像机，打开“通过 NDI 单独发送”。最多三个。“NDI 源名称”留空时，用摄像机名称发送。

## 出问题时 {#trouble}

- 看不到名称：确认两台电脑在同一个路由器上，接收电脑的防火墙没有阻挡。
- 画面卡顿：用网线代替无线连接，或在“画质”里降低分辨率。

NDI® 是 Vizrt NDI AB 的注册商标。使用条款见 [NDI 声明](13-license.md#ndi)。
