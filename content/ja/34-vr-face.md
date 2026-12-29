---
where: デバイス › トラッキングソース
icon: Input
keywords: VRCFT VRCFaceTracking Quest Pro VIVE フェイシャルトラッカー ヘッドセット 表情
related: 33-trackers, 47-send-motion, 35-tune-face
---
# VRヘッドセットで顔を動かす

顔トラッキングに対応したVRヘッドセットで、表情を動かします。VRゲームを配信するときに使います。まだ実験的な機能です。

## 接続する {#connect}

VRCFaceTrackingが必要です。外部で作られた無料のソフトで、Steamから入手できます。

1. VRChatを終了します。起動していると、VRChatが顔のデータを受け取ってしまいます。
2. VRCFaceTrackingを起動し、自分のヘッドセット用のモジュールがあるか確認します。
3. ホットバーで{icon:Input} デバイスを開き、「トラッキングソース」の「顔エンジン」で「VRCFT」を選びます。横に「VR ヘッドセット（実験的）」と書かれています。

    ![顔エンジンでVRCFTを選ぶ](img/g-058.png#3x4)

4. 頭と手は[SteamVR](33-trackers.md#steamvr)を選びます。
5. 正面を向いて、「正面補正」をクリックします。

## うまくいかないとき {#trouble}

- VRChatを終了しても届かない: VRCFaceTrackingを終了して、もう一度起動します。
- ポート9000が使用中と表示される: Avatar Liveの「OSC 入力」をオフにするか、そのポートを変えます。
- 顔がないと表示される: VRCFaceTrackingでヘッドセットが接続されているか確認します。
