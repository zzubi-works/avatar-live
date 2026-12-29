---
where: 设备 › 追踪来源
icon: Input
keywords: 苹果手机 iPhone iPad 面容 ID iFacialMocap FaceMotion3D ARKit 完美同步 VTube Studio MeowFace 安卓
related: 30-webcam, 35-tune-face, 31-microphone
---
# 用 iPhone 驱动面部

用 iPhone 的前置摄像头，更细腻地识别表情。可以面部用 iPhone、手用摄像头一起使用。

## 连接 {#connect}

iPhone 上需要有 iFacialMocap 或 FaceMotion3D 应用。它们是其他公司的应用，不属于 Avatar Live。

1. 把 iPhone 和电脑连到同一个 Wi-Fi。
2. 在快捷栏打开 {icon:Input} 设备，展开“追踪来源”。
3. 在“面部引擎”里选择你用的应用。

    ![在面部引擎里选择 iPhone 应用](img/g-054.png#3x4)

4. 把下面显示的这台电脑的地址，填进 iPhone 应用的发送地址栏。
5. 点按“测试连接”。
6. 角色的脸开始动以后，看向正前方约 3 秒。会自动对齐。如果有偏差，点按“正面校准”。

打开“断开时由摄像头接替”后，iPhone 连接中断期间由摄像头驱动面部。

## 使用 VTube Studio 或 MeowFace {#vtube-studio}

1. 在“设备”窗口点按“外部追踪”，打开“VTube Studio / MeowFace”。
2. 把手机应用上显示的地址填入“手机 IP”。
3. 看向正前方，点按“重置头部中心”。

## 出问题时 {#trouble}

- 手机显示已连接但角色不动：如果看到“在防火墙中允许”就点按它。Windows 询问时点按“是”。
- 一直显示“正在等待 iPhone…”：确认两台设备在同一个 Wi-Fi 上，手机里填的地址正确。
- 提示端口被占用：关掉接收同一个应用数据的其他软件。
- 左右或上下相反：在“高级”里打开那个方向的反转。
