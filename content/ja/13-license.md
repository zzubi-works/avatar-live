# エディションとライセンス

Avatar Live の利用権、外部ツールの利用権、アバター・小道具の利用権はそれぞれ別個に定められています。

## エディション

| 項目 | Basic | Pro |
|---|---|---|
| 利用範囲 | 個人・非公開での利用 | 配信・動画公開・商用利用 |
| 価格 | 1,990円 | 3,980円 |
| トラッキング・アバターメニュー・風/重力（PhysBone） | 対応 | 対応 |
| OBS・仮想カメラ・VRChat OSC・Stream Deck・MCP | 対応 | 対応 |
| 基本画面エフェクト | 対応 | 対応 |
| 写真保存・配信画面キャプチャ | 最大 1080p | 最大 8K |
| 最大出力 | 1080p | 4K |
| ウォーターマーク | あり | なし |
| 手に持つポーズ（9 種コントローラー） | — | 対応 |
| ポージング・ポーズライブラリ・モーションシーケンサー・モーションプレーヤー | — | 対応 |
| オブジェクト・追加共有ソース（画像・テキスト含む） | — | 対応 |
| 複数アバター・スタジオカメラ | — | 対応 |
| リモートセッション・MP4 録画・共有画面キャプチャ | — | 対応 |
| 追加画面エフェクト | — | 対応 |
| 配信連携・かんたん設定（ベータ） | — | 対応 |
| ノードエディター（ベータ） | 閲覧のみ | 対応 |
| 内蔵の部屋・自分の部屋（FBX）・部屋の編集 | — | 対応 |
| DLC部屋パック | 別途購入 | 別途購入 |

価格および販売条件は BOOTH 商品ページの表記に従います。

OBS・カメラ出力には Spout2・NDI・仮想カメラが含まれます。基本画面エフェクトはポストプロセッシング、追加画面エフェクトはポストエフェクトと環境光遮蔽です。MCP は Basic でも接続できますが、Pro 専用機能（ノード編集・Pro ライティングなど）は Pro でのみ利用できます。

## 有効化とアップグレード

- 1 ライセンスにつき、1 名が PC 1 台で使用できます。
- 有効化とライセンス確認にはインターネット接続が必要です。
- 別の PC へのセルフ移行は 1 回まで可能です。それ以降の移行はお問い合わせにて確認します。
- Basic → Pro：アップグレードを購入し、設定 → ライセンス → 別のコードを入力へ入力します。
- 体験版からの購入：設定 → ライセンス → 別のコードを入力へライセンスコードを入力します。
- DLC部屋パック：BOOTH の注文番号を同じ別のコードを入力へ入力します。現在のライセンスは変わらず、その PC で部屋パックをダウンロードできるようになります。別の PC への移行は 1 回まで可能です。

アプリやライセンスコードの再配布・貸与・共有・改変、および保護機能の回避は禁止されています。詳しくは [利用規約](legal-terms.md) を確認してください。

## NDI

NDI® は Vizrt NDI AB の登録商標です。[NDI 公式サイト](https://ndi.video/)

ネットワーク経由で映像を伝送するための外部技術です。

- Avatar Live に同梱されている NDI Runtime は NDI SDK ライセンスに従います。
- ライセンス全文はアプリ内の `AvatarLive_Data/Plugins/x86_64/Processing.NDI.Lib.Licenses.txt` に収録されています。
- [NDI Tools](https://ndi.video/tools/) は別途ダウンロードするソフトであり、Avatar Live には同梱されていません。
- OBS 側で受信に使う [DistroAV](https://github.com/DistroAV/DistroAV) は別プロジェクトであり、同プロジェクトのライセンスに従います。

[NDI SDK 利用条件](https://docs.ndi.video/all/developing-with-ndi/sdk/licensing) · [NDI 接続方法](09-output.md#ndi)

## Spout2

同じ Windows PC 内のアプリ間で映像をやり取りするための外部技術です。

- Avatar Live の Spout2 連携に使用している [KlakSpout](https://github.com/keijiro/KlakSpout) は Unlicense に従います。配布パッケージ内のサードパーティ告知で全文を確認できます。
- [OBS Spout2 Capture プラグイン](https://github.com/Off-World-Live/obs-spout2-plugin) は別途インストールするソフトであり、同プロジェクトの GPL v2 条件に従います。
- Avatar Live の購入によって OBS プラグインの著作権や個別の権利が移転することはありません。

[Spout2 接続方法](09-output.md#spout2)

## VB-CABLE

[VB-Audio Software](https://vb-audio.com/Cable/) が制作した外部の仮想オーディオドライバーです。

- VB-CABLE は Donationware であり、利用・配布・ライセンス条件は VB-Audio が定めています。
- インストールボタンは VB-Audio のオリジナルドライバーを導入する経路であり、Avatar Live が開発したドライバーではありません。
- 必要なライセンスや寄付については [VB-Audio 公式ライセンス案内](https://vb-audio.com/Services/licensing.htm) を確認してください。
- Avatar Live の購入や Pro アップグレードによって VB-CABLE の個別ライセンスが付与されるものではありません。

## アバターと小道具

アバター・衣装・テクスチャ・シェーダー・ポーズ・3D 小道具などの権利は、それぞれの原制作者に帰属します。

配信や動画で利用する際は、以下の項目と各原制作者の利用規約を事前に確認してください。

| 確認する点 | チェックすべき規約 |
|---|---|
| 配信・動画公開 | 原制作者が配信や商用利用を許可しているか確認します。 |
| ファイルの改変・変換 | 原制作者の改変・変換条件を確認します。 |
| リモートセッションでの送信 | ほかの PC へのデータ送信や一時保存が許可されているか確認します。 |
| 第三者への提供 | 再配布や第三者提供の可否を確認します。 |

アバターや小道具を使用する前に、各原制作者の権利と利用規約を確認してください。必要な許諾の取得と規約遵守の責任は利用者にあります。

Avatar Live の購入や機能利用は、コンテンツの利用許諾に代わるものではありません。Avatar Live および開発元は、利用者によるコンテンツの使用・改変・送信・配布に起因する権利侵害や紛争について一切の責任を負いません。

## NiloToon 互換シェーダー（MIT オープンソースベースの独自実装）

Avatar Live は有料商用版 NiloToon Pro を同梱・再配布していません。別途有料シェーダーライセンスなしで URP 環境の NiloToon 系アバターを描画できるよう、MIT ライセンスで公開されている [UnityURPToonLitShaderExample](https://github.com/ColinLeung-NiloCat/UnityURPToonLitShaderExample) オープンソースサンプルをベースに独自フォーク・実装した互換シェーダーを搭載しています。

- 公式有料版 NiloToon Pro および元アプリとは一部描画表現・特殊パラメーター・機能が異なる場合があり、原作者との公式な提携・公認関係はありません。
- 今後、自社オリジナルシェーダー **BobbyToon** への置き換え・移行を予定しています。
- `.meligo`・`.vsfavatar`・`.warudo`・`.vrm`・`.glb`/`.gltf` 形式および PotaToon 互換機能は相互運用性のための独自実装です。すべての商標および製品名の権利は各所有者に帰属し、一部のシェーダー・物理・コンポーネントの挙動は元アプリと異なる場合があります。
- 著作権表示：`Copyright (c) 2020 ColinLeung-NiloCat`（MIT License）。ライセンス全文はアプリ配布パッケージ内の `THIRD_PARTY_NOTICES.md` で確認できます。

## Lua

Avatar Live のスクリプト機能で使う [Lua](https://www.lua.org/) 5.4.9 は、配布物の `AvatarLiveLua.dll` に含まれています。Lua は MIT ライセンスに従います。

```text
Copyright (C) 1994-2026 Lua.org, PUC-Rio.

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

The above copyright notice and this permission notice shall be
included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY
CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT,
TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE
SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
```

## オープンソースと独立性

同梱されているオープンソースコンポーネントは各ライセンスに従います。アプリおよび Exporter に同梱された告知文書を確認してください。

Avatar Live および Avatar Exporter は Curious Bobby Co. の独立した製品です。VRChat SDK・NDMF・Modular Avatar・VRCFury を配布しておらず、各開発元の公式製品または公認製品ではありません。VRChat のアカウントやサーバーへ接続することはありません。

## 実験的機能

アプリ内で実験的と記載されている機能は、デバイスや環境によって動作が異なる場合があります。ご購入前に必要な環境と [サポート範囲](12-troubleshooting.md#サポート範囲) を確認してください。

## 関連文書

[利用規約](legal-terms.md) · [プライバシーポリシー](legal-privacy.md) · [返金ポリシー](legal-refund.md) · [販売者情報](legal-seller.md)
