---
icon: Help
keywords: エラー 不具合 動かない 反応しない 固まる 黒い画面 音が出ない 重い 遅い カクつく ピンク 故障 問い合わせ バグ
related: 05-find-and-undo, 93-updates-and-backup, 13-license
---
# 困ったときに解決する

症状を選んで、上から順に試してください。設定の場所がわからないときは、アプリで[[Ctrl+F]]を押して名前で探します。

## 起動とアバター {#start}

<details markdown="1"><summary>アプリが起動の途中で止まる</summary>

1. [[Shift]]を押しながらアプリを起動します。Web カメラとマイクなしで起動します。
2. 起動したら、{icon:Input} デバイスで1つずつオンにして、原因を探します。
3. それでも止まる場合は、別のアバターで起動してみます。

</details>

<details markdown="1"><summary>ファイルが変更されたと表示される</summary>

BOOTHの購入履歴からZIPをもう一度ダウンロードし、新しいフォルダーに展開して起動します。ウイルス対策ソフトがファイルを削除した場合は、そのフォルダーを検査の対象から外してください。アバターと設定はそのまま残ります。

</details>

<details markdown="1"><summary>アバターが画面に表示されない</summary>

[[Ctrl+3]]を押して、全身が見えるように合わせます。それでも表示されない場合は、{icon:Menu} メニューウィンドウの`⋯`で「カメラを開始ビューへ」をクリックします。最後に、同じ場所の「すべてリセット」をクリックします。衣装、表情、位置、大きさも最初の状態に戻ります。

</details>

<details markdown="1"><summary>一部がピンク色になる、または表示されない</summary>

Unityプロジェクトでその部分のマテリアルとシェーダーを確認してから、[もう一度作成します](02-avatar-exporter.md#again)。特定のシェーダーは、{icon:Settings} 設定の「パフォーマンス」で「レンダーモード」を変えると表示されることもあります。

</details>

<details markdown="1"><summary>髪や服が絡まった</summary>

{icon:Menu} メニューウィンドウの`⋯`で「リセット」をクリックします。

</details>

## 顔と手 {#tracking}

<details markdown="1"><summary>Web カメラがオンにならない</summary>

1. Discord、Zoom、OBSなど、カメラを使っているアプリを終了します。
2. Windowsの設定で、アプリがカメラを使えるようになっているか確認します。
3. カメラを接続し直し、{icon:Input} デバイスの「Web カメラ」で選び直します。

ほかのアプリと一緒に使うには、[「Web カメラを共有」](30-webcam.md#share)をオンにします。

</details>

<details markdown="1"><summary>オンにしてもアバターが動かない</summary>

{icon:Input} デバイスの「トラッキングソース」で、動かない部位に自分が接続した機器が選ばれているか確認します。ポーズをとったままの場合は、[ポーズを解除します](05-avatar-menu.md#poses)。

</details>

<details markdown="1"><summary>顔が横を向いている</summary>

正面を見て、「Web カメラ」の「正面補正」をクリックします。

</details>

<details markdown="1"><summary>ウインクができない、または目が閉じきらない</summary>

{icon:Motion} 動きの顔で、「まばたき」の方式を「スマート」に変えます。閉じきらない場合は、[「顔を自動設定」](35-tune-face.md#auto)を行います。

</details>

<details markdown="1"><summary>手が震える、または腕がねじれる</summary>

「トラッキングソース」の「手ぶれ補正」を上げます。腕がねじれる場合は、[「距離を校正」](36-tune-body.md#arms)をやり直します。

</details>

<details markdown="1"><summary>iPhoneやほかのアプリの動きが届かない</summary>

1. 2つの機器が同じWi-Fiにあるか確認します。
2. 「ファイアウォールで許可」が表示されたらクリックします。
3. 表示されない場合は、Windows セキュリティのファイアウォールで受信接続をすべてブロックしていないか確認し、ブロックしていれば解除します。

</details>

## 配信と録画 {#output}

<details markdown="1"><summary>OBSにSpout2 Captureがない</summary>

[OBS用のプラグイン](41-obs.md#connect)をインストールして、OBSを起動し直します。

</details>

<details markdown="1"><summary>OBSでアバターの後ろが黒い</summary>

{icon:Output} 出力のいちばん上にある「背景」で「アバターのみ」を選び、OBSのSpout2 Captureでアルファを使う合成方法を選びます。手順は[透明のまま重ねる](41-obs.md#alpha)にあります。

</details>

<details markdown="1"><summary>DiscordやZoomにカメラが表示されない</summary>

そのアプリをトレイから完全に終了して、起動し直します。それでも表示されない場合は、{icon:Output} 出力の「仮想カメラ」をクリックして開き、「インストール…」か「再登録…」が表示されたらクリックします。

</details>

<details markdown="1"><summary>配信される映像が自分の画面と違う</summary>

複数のカメラを使っていると、配信中のカメラの画面が送られます。アプリの上の配信の表示をクリックして、[今送っている画面](09-output.md#what-is-sent)を確認してください。

</details>

<details markdown="1"><summary>録画できない、または途中で止まる</summary>

保存先のドライブに空き容量があるか確認します。グラフィックドライバーを最新にして、`ビデオ\Avatar Live`フォルダーにファイルを作成できるかも確認してください。Windows Nエディションの場合は、Media Feature Packのインストールが必要です。

</details>

## Discordの画面共有 {#share}

<details markdown="1"><summary>一覧にAvatar Liveがない</summary>

{icon:Output} 出力で「Discord」のスイッチをオンにしてから、Discordのアプリケーション欄でAvatar Live Share Outputを探します。

</details>

<details markdown="1"><summary>ゲーム画面が黒くなる</summary>

ゲームをボーダーレスウィンドウモードにします。Avatar Liveを管理者として起動した場合は、通常の状態で起動し直します。

</details>

<details markdown="1"><summary>音が出ない、または通話の声が返ってくる</summary>

[音が出ないとき](44-discord-share.md#sound)を順に確認します。声が返ってくる場合は、Windowsの既定のデバイスがいつも使っているヘッドホンになっているか確認します。

</details>

## 投げ銭とチャットの反応 {#broadcast}

<details markdown="1"><summary>投げ銭が来てもアバターが反応しない</summary>

1. {icon:Broadcast} 配信ウィンドウの「接続」で、そのプラットフォームが接続されているか確認します。ログインが切れていたら、ログインし直します。
2. 「インタラクション」で、その反応がオンになっているか、最小金額が合っているか確認します。
3. 反応の`▶`をクリックして試します。ここでも出ない場合は、小物や画像が空になっていないか確認します。
4. 出たばかりの反応は、設定した時間がたつまで次が出ません。

</details>

<details markdown="1"><summary>Discordで友達にアプリが起動していないと表示される</summary>

Avatar Liveが起動していて、「接続」の「Discord」がオンになっている必要があります。そのチャンネルが[接続されたチャンネル](51-discord-friends.md#connect)かどうかも確認してください。

</details>

## 一緒に配信する {#session}

<details markdown="1"><summary>友達の部屋に入れない</summary>

まず、全員が最新バージョンか確認します。5.0.2以前は5.1.0とつながりません。次に、部屋を開いた人がサーバーをオンにしたか、アドレス、ポート、パスワードが合っているか確認します。家の外の友達の場合は、[接続できないとき](09-session.md#trouble)の案内に沿って進めてください。

</details>

<details markdown="1"><summary>相手が別のアバターで表示される</summary>

相手がアバターの送信に同意したか確認します。送信が許可されていないアバターは、代わりのアバターで表示されます。

</details>

## 重いとき、ぼやけるとき {#slow}

上から順に試して、改善したらそこで止めます。

1. {icon:Output} 出力の「画質」で、解像度を1段階下げます。
2. {icon:Effects} エフェクトでオンになっているものを、1つずつオフにします。
3. カメラごとに分けて送る機能をオフにします。
4. {icon:Input} デバイスの「トラッキング品質」を「バランス」か「エコ」に変えます。

画面が白っぽくかすむ場合は、{icon:Effects} エフェクトで光がにじむ効果とぼかしを弱くします。詳しくは[軽くして使う](92-performance.md)をご覧ください。

## それでも解決しないときは知らせる {#report}

1. 問題が起きた直後に、{icon:Settings} 設定の「診断」を開いて「エラーレポートを送る」をクリックします。
2. 何をしていて、どうなったかを書きます。使っている機器とアバターの種類も書くと、原因がより早く見つかります。
3. 返事がほしい場合は連絡先を書いて送ります。

    ![エラーレポートのウィンドウ](img/g-320.png#3x4)

> 🔒 エラーレポートは、送信ボタンをクリックしたときだけ送られます。書いた文章と一緒に、診断情報が送信されます。

## できることとできないこと {#support}

| 種類 | 対応しているもの |
|---|---|
| アバター | `.vavatar`、`.vrm`（0.xと1.0）、`.warudo`、`.vsfavatar`、`.meligo` |
| アバターの機能 | 表情メニュー、アニメーター、PhysBone、顔トラッキング用の表情 |
| 機器 | Web カメラ、マイク、iPhone、VMC、SteamVR、Ultraleap、ゲームコントローラー（手に持つには{pro}が必要）、VRヘッドセットの顔トラッキング（実験的） |

`.warudo`、`.vsfavatar`、`.meligo`ファイルと、VRM 0.xの特殊なシェーダーは、元のアプリと見え方が異なる場合があります。アプリで実験的と書かれた機能は、機器や環境によって結果が異なる場合があります。
