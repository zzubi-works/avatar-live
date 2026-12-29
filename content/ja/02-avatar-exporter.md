---
icon: Menu
keywords: エクスポーター Unity VCC ALCOM vavatar 変換 書き出し VRChat Modular Avatar モジュラー
related: 03-launcher-and-library, 24-outfits-and-colors, 12-troubleshooting
---
# アバターファイルを作成する

UnityにあるVRChatアバターを、Avatar Liveで開くファイルにします。衣装、表情メニュー、揺れ物がそのまま入ります。

`.vavatar`や`.vrm`ファイルがすでにある場合は、このページを飛ばして[そのまま開いてください](03-launcher-and-library.md#open)。

## エクスポーターをインストールする {#install}

1. 下のボタンをクリックして、VCCかALCOMにリポジトリを追加します。

    [VCC · ALCOMにリポジトリを追加](vcc://vpm/addRepo?url=https%3A%2F%2Fraw.githubusercontent.com%2Fzzubi-works%2Favatar-exporter%2Fmain%2Findex.json){button}

2. アバタープロジェクトのパッケージ一覧で、Curious Bobby - Avatar Exporterを追加します。
3. Unityでそのプロジェクトを開きます。

ボタンで開かない場合は、次のアドレスをコピーして、VCCのSettings → Packages → Add Repositoryに入力してください。

```text
https://raw.githubusercontent.com/zzubi-works/avatar-exporter/main/index.json
```

`.unitypackage`で入手した場合は、UnityのAssets → Import Package → Custom Package…で取り込みます。

## ファイルに書き出す {#export}

1. アバターがあるシーンを開きます。
2. Unityの上のメニューで、Curious Bobby → Avatar Exporterをクリックします。

    ![Unityのアバターエクスポーター](img/g-022.png#3x4)

3. アバター欄に自分のアバターがあるか確認します。空の場合は、「アバターを探す」をクリックするか、Hierarchyからドラッグして入れます。
4. Avatar Liveでの表示名と保存フォルダーを決めます。
5. 「.vavatar を書き出す」をクリックします。
6. 終わったら、「ファイルを表示」をクリックして、できたファイルを確認します。
7. Avatar Liveでそのファイルを[開きます](03-launcher-and-library.md#open)。

VRChatにアップロードするときと同じように、Modular AvatarやVRCFuryも一緒に処理されます。別に統合しておく必要はありません。メニューにない表情も使いたい場合は、表情クリップ（任意）を開いて追加してください。

## アバターを直したとき {#again}

Unityで服や髪を変えたあと、同じ方法でもう一度書き出し、Avatar Liveで新しいファイルを開きます。アプリで行った設定は残せます。

> 💡 {icon:Settings} 設定の「設定ファイル」で「書き出しを自動反映」をオンにしておくと、作り直すたびにアプリのアバターが自動で更新されます。

## 小道具ファイルを作る {#props}

帽子、カップ、椅子などの小道具も、Unityで`.vprop`ファイルにして、[部屋に置いたりアバターに付けたり](63-objects.md#add)できます。

1. Unityの上のメニューで、Curious Bobby → Prop Exporterをクリックします。
2. 「オブジェクトまたはプレハブ」欄に、使いたい物をドラッグして入れます。
3. ファイル名と保存フォルダーを決めて、「.vprop を書き出す」をクリックします。

## うまくいかないとき {#trouble}

- 書き出しボタンが押せない: 再生モードをオフにして、Unityがスクリプトをすべて読み込むまで待ちます。コンソールに赤いエラーがある場合は、先に直します。
- 一部がピンク色になる: その部分のマテリアルがUnityで正常に見えるか確認して、もう一度書き出します。
- 服や飾りが出ない: Unityでオフになっていないか確認します。
- 原因がわからない: エクスポーターの「診断を送信」をクリックすると、開発者が調べられます。アバターファイルは暗号化されて一緒に送信されます。

アバターや衣装を配信で使えるかどうかは、制作者の利用規約に従います。[アバターと小道具](13-license.md#avatars)もご確認ください。
