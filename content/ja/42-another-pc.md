---
where: 出力 › NDI®
icon: Output
keywords: NDI 2PC配信 2台 配信用PC ネットワーク DistroAV
related: 41-obs, 09-output
---
# 別のPCへ送る

配信用のPCが別にあるときは、家のネットワークを使ってアバターの映像を送ります。

## 接続する {#connect}

2台のPCは、同じルーターにつないでおきます。受け取る側のPCのOBSには、NDI®を受信するプラグインが必要です。

1. 受け取る側のPCに[DistroAV](https://github.com/DistroAV/DistroAV/releases)をインストールし、その案内に従ってNDI Runtimeもインストールします。終わったらOBSを再起動します。
2. アバターがあるPCで、ホットバーの{icon:Output} 出力を開き、「NDI®」のスイッチをオンにします。

    ![出力ウィンドウで開いたNDI®](img/g-099.png#3x4)

3. 部屋なしでアバターだけを送るには、ウィンドウのいちばん上にある「背景」で「アバターのみ」を選びます。
4. 受け取る側のPCのOBSで、ソースの`+` → NDI Sourceを追加し、名前にAvatar Liveが含まれるものを選びます。

OBSを使わずに届いているかだけ確かめたい場合は、[NDI Tools](https://ndi.video/tools/)のStudio Monitorも使えます。

## カメラを別々に送る {pro} {#per-camera}

{icon:Camera} カメラウィンドウでカメラを開き、「NDIで別に送る」をオンにします。3台まで送れます。「NDIソース名」を空欄にすると、カメラの名前で送られます。

## うまくいかないとき {#trouble}

- 名前が表示されない: 2台のPCが同じルーターにつながっているか、受け取る側のPCのファイアウォールがブロックしていないか確認します。
- 映像がカクつく: 無線ではなくLANケーブルでつなぐか、「画質」で解像度を下げます。

NDI®はVizrt NDI ABの登録商標です。利用条件は[NDIに関する表記](13-license.md#ndi)をご覧ください。
