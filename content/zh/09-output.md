# 输出

将制作好的角色画面发送到 OBS、Discord、Zoom、VRChat，或配置屏幕共享。

## 该使用哪种方式？

| 使用需求 | 对应功能 |
|---|---|
| 接入本机 OBS 并保留透明背景 | Spout2 |
| 将画面发送到局域网内另一台电脑 | NDI® |
| 作为视频通话软件的摄像头使用 | 虚拟摄像头 |
| 将角色手臂与表情发送到 VRChat | VRChat OSC |
| 将游戏与角色同屏共享 | 屏幕共享 |
| 与好友角色同台远程联播 | [远程联播](09-broadcast.md#远程联播)（直播 → 连接） |
| 拍摄照片或录制视频文件 | [照片与录制](08-scene.md#照片与录制)（演播室 → 照片与录制） |

NDI® 是 Vizrt NDI AB 的注册商标。[NDI 官方介绍](https://ndi.video/)

## 推流输出

### 输出画面

![输出分辨率与帧率设置](img/guide-output-image.png)

| 项目 | 调整效果 |
|---|---|
| 分辨率 | 可在 720p、1080p、1440p、4K、竖屏、21:9 或自定义尺寸中选择。分辨率越高画面越清晰，电脑负载也相应增加。 |
| FPS | 应用每秒渲染的帧数。Spout2 与 NDI 按此帧率输出；虚拟摄像头固定为 30fps；屏幕共享的帧率则在屏幕共享选项卡中单独设置。 |
| 输出目标 | 选择输出工作用的场景视图，或输出指定的演播室摄像机画面。 |

Basic 支持最高 1080p 输出并带有水印，Pro 支持最高 4K 无水印输出。

### Spout2

在同一台 Windows 电脑上将 Avatar Live 画面无损低延迟地传给 OBS。

![Spout2 推流输出设置](img/guide-spout.png)

1. 先退出 OBS，再安装 [OBS Spout2 插件](https://github.com/Off-World-Live/obs-spout2-plugin/releases)。
2. 重新启动 OBS。
3. 在 Avatar Live 中打开输出 → 推流输出 → Spout2 Capture 开关。
4. 在 OBS 的来源 → `+` → Spout2 Capture 中选择 Avatar Live。
5. 如需透明背景，请在演播室 → 背景中选择透明，并在 OBS 中勾选 Composite with alpha。

| 项目 | 作用 |
|---|---|
| Spout2 开关 | 开启或停止画面发送。 |
| 发送端名称 | 显示在 OBS 来源列表中的发送名称。 |
| 发送透明度 | 同时传输背景的 Alpha 透明通道。 |

Spout2 与 OBS 接收插件的使用条款请参阅 [Spout2 声明](13-license.md#spout2)。

### NDI

通过局域网将画面发送到另一台电脑的 OBS 等软件，Basic 与 Pro 均支持。

![NDI 推流输出设置](img/guide-ndi.png)

1. 先退出接收端电脑上的 OBS。
2. 安装 [DistroAV](https://github.com/DistroAV/DistroAV/releases) 以及该版本要求的 NDI Runtime。
3. 在 Avatar Live 中开启输出 → 推流输出 → NDI®。
4. 在接收端 OBS 的来源 → `+` → NDI Source 中选择 Avatar Live。

如果没有安装 OBS，也可用 [NDI Tools 的 Studio Monitor](https://ndi.video/tools/) 测试画面。发送端与接收端电脑需处于可互相通信的网络中。

NDI Runtime、NDI Tools 与 DistroAV 的使用条件请分别参阅 [NDI 声明](13-license.md#ndi)。

### 虚拟摄像头

让角色直接出现在 Discord、Zoom 等通话软件的摄像头列表中。

![虚拟摄像头安装与推流设置](img/guide-virtual-camera.png)

1. 点击安装虚拟摄像头…注册驱动设备（需要 Windows 管理员授权）。
2. 打开虚拟摄像头开关。
3. 在目标软件的摄像头列表中选择 Avatar Live Camera。

虚拟摄像头最高以 1920×1080、30fps 稳定输出，不支持传输透明背景。若移动了应用目录或路径包含中文导致摄像头打不开，请点击卡片上的重新注册为“Avatar Live Camera”…按钮重新注册，然后将使用该摄像头的软件从系统托盘彻底退出后再重新打开。

### VRChat OSC

在输出 → 推流输出 → 外部输出中，可将所选角色的手臂、上身与表情实时发送到 VRChat，Basic 与 Pro 均支持。

![外部输出中的 VRChat OSC 与 VMC 输出设置](img/guide-vrchat-osc.png)

1. 在输出 → 推流输出 → 外部输出中打开 VRChat OSC 开关。
2. 确认目标地址（`127.0.0.1`）与端口（`9000`）。
3. 在 VRChat 中开启 OSC，Avatar Live 的动作便会实时同步过去。

| 项目 | 作用 |
|---|---|
| 配合VRChat自拍追踪 | 开启后显示用于配合 VRChat 自拍追踪的上身、头部和骨盆追踪选项；关闭时则可选择手臂和手腕以及手臂、头部和手指压缩发送。 |
| 面部表情 | 发送角色的面部表情参数。 |
| VRCFaceTracking (FT/v2) | 按 VRCFaceTracking（FT/v2）格式发送面部参数。 |
| 快速更新 (60 Hz) | 开启为 60 Hz 发送，关闭为 30 Hz 发送。 |

VRChat 默认使用 9000 端口。如果 Avatar Live 的 OSC 输入或 [VRCFT 面部输入](06-devices.md#vr-头显面部追踪vrcft) 正在占用 9000 端口，请先关闭或将输入端口改为 9002。同一外部输出卡片中还可开关用于向其他软件发送骨骼与形态键的 VMC 输出（默认端口 39540）。

## 屏幕共享

将角色、图片和文字叠加在游戏或应用窗口上，直接共享给 Discord 等软件。HDR 显示器画面也会自动映射为与 SDR 一致的正常亮度。

![屏幕共享的共享状态、来源、音频与布局预设](img/guide-share.png)

1. 打开输出 → 屏幕共享。
2. 在共享状态中选择分辨率、FPS（30/60）以及要共享的游戏窗口或显示器。
3. 在来源与布局中调好角色与各来源的位置和大小，然后打开共享开关。
4. 在 Discord 的屏幕共享 → 应用程序中选择 Avatar Live Share Output。

### 来源编辑工作区与布局预设

点击来源与布局预览区右上角的在大视图中编辑布局（共享布局编辑），即可在独立大视图工作区中一站式管理来源、音频、精确布局与布局预设。

![共享布局编辑工作区](img/guide-share-workspace.png)

| 项目 | 作用 |
|---|---|
| 来源 · 添加来源 (Pro) | 在同一列表中拖动主画面、角色与额外来源（窗口、显示器、图片…、文字，最多 8 个）即可调整叠加层级，越靠上显示在越前景。 |
| 锁定 / 解锁 | 点击来源行旁的锁图标或在右键菜单中选择锁定后，预览区中不会误拖或误改大小；仍可通过数值输入和对齐按钮精确调整。 |
| 精确布局 | 在大视图编辑器中选择锚点（3×3 九宫格）并直接输入输出像素单位的 `X`、`Y`、`W`、`H`，实现像素级定位。 |
| 布局预设 | 点击 `+ 新建预设` 保存当前角色、来源布局及锁定状态并一键切换；勾选包含来源配置后还会一并保存来源列表。 |
| 音频 · Avatar Live 声音 | 除了游戏、桌面或指定应用声音外，还可开启 Avatar Live 声音（投掷、泼水、声音节点等应用音效）并独立调节音量（0–200%）。 |

若想将合成后的共享画面录制成 MP4 或截屏保存为 PNG，请使用 [演播室 › 照片与录制](08-scene.md#照片与录制) 中的直播画面录制与截取共享画面 (Pro)。

### 共享没有声音时

如果虚拟音频设备被设为了 Windows 默认播放设备或默认通信设备，共享声音将无法传入 Discord。此时开启共享时会弹出提醒，同时在输出 → 屏幕共享顶部显示问题设备名称和打开声音设置…按钮。在声音设置中右键你平时使用的耳机或音箱，同时设为默认设备和默认通信设备即可立即解决。

若提示未检测到虚拟音频设备，可点击安装虚拟音频驱动安装 VB-Audio 的 VB-CABLE。VB-CABLE 属于第三方制作者的 Donationware，使用条款请参阅 [VB-CABLE 声明](13-license.md#vb-cable)。

## 遇到问题时

- [OBS 中找不到来源或画面黑屏](12-troubleshooting.md#obs-与画面输出)
- [游戏画面共享黑屏或没有声音](12-troubleshooting.md#屏幕共享)
- [无法连接远程联播](09-broadcast.md#连接故障排查)
