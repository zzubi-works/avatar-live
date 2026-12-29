---
where: デバイス › トラッキングソース
icon: Input
keywords: アイフォン iPhone iPad Face ID iFacialMocap FaceMotion3D ARKit パーフェクトシンク VTube Studio MeowFace Android
related: 30-webcam, 35-tune-face, 31-microphone
---
# iPhoneで顔を動かす

iPhoneの前面カメラで、表情をより細かく読み取ります。顔はiPhone、手はWeb カメラのように一緒に使えます。

## 接続する {#connect}

iPhoneに、iFacialMocapかFaceMotion3Dのアプリが必要です。どちらもAvatar Liveとは別の会社のアプリです。

1. iPhoneとPCを同じWi-Fiにつなぎます。
2. ホットバーで{icon:Input} デバイスを開き、「トラッキングソース」を開きます。
3. 「顔エンジン」で、使うアプリを選びます。

    ![顔エンジンでiPhoneのアプリを選ぶ](img/g-054.png#3x4)

4. すぐ下に表示されたこのPCのアドレスを、iPhoneのアプリの送信先アドレス欄に入力します。
5. 「接続テスト」をクリックします。
6. 顔が動き始めたら、3秒ほど正面を向きます。自動で合います。ずれる場合は「正面補正」をクリックします。

「途切れたらウェブカメラで代替」をオンにしておくと、iPhoneの接続が切れている間は、Web カメラが代わりに顔を動かします。

## VTube StudioやMeowFaceを使う {#vtube-studio}

1. 「デバイス」ウィンドウで「外部トラッキング」をクリックし、「VTube Studio / MeowFace」をオンにします。
2. スマホのアプリに表示されるアドレスを、「スマホ IP」に入力します。
3. 正面を向いて、「頭の位置をリセット」をクリックします。

## うまくいかないとき {#trouble}

- スマホでは接続済みなのに動かない: 「ファイアウォールで許可」が表示されていたらクリックします。Windowsに確認されたら「はい」を押してください。
- 「iPhone を待っています…」が消えない: 2つの機器が同じWi-Fiにあるか、スマホに入力したアドレスが正しいか確認します。
- ポートが使用中と表示される: 同じアプリから受信しているほかのソフトを終了します。
- 左右や上下が逆になる: 「詳細」で、その方向の反転をオンにします。
