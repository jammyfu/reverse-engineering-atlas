![Reverse Engineering Atlas](images/atlas-hero.webp)

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# Reverse Engineering Atlas · リバースエンジニアリング・プロジェクトマップ

逆解析プロジェクト、ツール、エージェントのワークフローを対象・プラットフォーム・技術別に整理したカタログです。ゲームの逆コンパイルと再コンパイル、アプリの再実装、Android・JavaScript 解析、プロトコル、ファームウェアの既存成果を探せます。

**633 件の項目 · 627 個の GitHub リポジトリ · 10 種類の skill ワークフロー · 5 言語の README**

Switch 2 は編集上の優先項目であり、人気の実測順位ではありません。各分類は既存の累計 Star スナップショット順で、リアルタイムのトレンドではありません。取得日時は未記録、件数不明の項目は末尾です。全項目を保持しています。

> 特定ツールに依存しない独立したカタログで、REA などの公式ディレクトリではありません。掲載は推奨や、完成度・安全性・利用許諾の保証ではありません。

## 目次

- [使い始めるには](#atlas-start)
- [Skill 技術インデックス](#atlas-skills)
- [範囲・根拠・ライセンス](#atlas-policy)
- [ゲーム](#atlas-games)
  - [Nintendo Switch 2](#nintendo-switch-2)
  - [Nintendo Switch](#nintendo-switch)
  - [ファミコン / NES](#ファミコン--nes)
  - [スーパーファミコン / SNES](#スーパーファミコン--snes)
  - [メガドライブ / Genesis](#メガドライブ--genesis)
  - [セガサターン](#セガサターン)
  - [ゲームボーイ](#ゲームボーイ)
  - [ゲームボーイアドバンス](#ゲームボーイアドバンス)
  - [NINTENDO64](#nintendo64)
  - [ゲームキューブ](#ゲームキューブ)
  - [Wii](#wii)
  - [ニンテンドーDS](#ニンテンドーds)
  - [ニンテンドー3DS](#ニンテンドー3ds)
  - [PlayStation](#playstation)
  - [PlayStation 2](#playstation-2)
  - [Xbox / Xbox 360](#xbox--xbox-360)
  - [PC / DOS / PC-98](#pc--dos--pc-98)
- [アプリ / Electron / デスクトップ](#atlas-app)
- [プロトコル / ハードウェア](#atlas-protocol)
- [ファームウェア / ドライバ](#atlas-firmware)
- [セキュリティ / 評価](#atlas-security)
- [リバースエンジニアリングツール](#atlas-tooling)
- [REA 公式ショーケース](#atlas-official)
- [任意の表示：REA を使用したプロジェクト](#atlas-rea)
- [データと貢献](#atlas-data)

<a id="atlas-start"></a>

## 使い始めるには

- **既存の実装を探す:** [ゲームのプラットフォーム別一覧](#atlas-games)、[デスクトップアプリ / Electron](#atlas-app)、[プロトコル / ハードウェア](#atlas-protocol)、[ファームウェア / ドライバ](#atlas-firmware)を参照。
- **解析手法を選ぶ:** [10 種類の skill マップ](#atlas-skills)から Android、JavaScript、ネイティブバイナリ、CTF、クリーンルーム再実装の手法を探す。
- **ツールを選ぶ:** [逆解析ツール](#atlas-tooling)と[セキュリティ / 評価](#atlas-security)を参照。ツール、skill、再構築されたアプリは役割が異なります。
- **根拠と制限を確認する:** [詳細技術マップ](SKILL_MAP.md)で一次資料、ライセンス、保守状況、機能の制限を確認。

Ctrl+F / Cmd+F で対象名、所有者/リポジトリ、プラットフォームや APK、DEX、Electron、WASM、PS2、firmware などの形式を検索してください。依存関係や最新状況は上流の README で確認します。未掲載でも、関連プロジェクトが存在しないとは限りません。

<a id="atlas-skills"></a>

## Skill 技術インデックス

10 個の skill と関連プロジェクトを技術別に整理しています。技術的な関連は、依存関係や REA の使用を意味しません。

[根拠・ライセンス・制限](SKILL_MAP.md) · [JSON](skill-map.json)

| Skill / 出典 | 技術分野 | 関連プロジェクト |
| --- | --- | --- |
| [REA](https://github.com/morluto/rea) | CLI / MCP, decompilation, cross-references, evidence | [7](SKILL_MAP.md#rea) |
| [reverse-skill](https://github.com/zhaoxuya520/reverse-skill) | target routing, tool discovery, evidence workflows | [6](SKILL_MAP.md#reverse-skill) |
| [android-reverse-engineering-skill](https://github.com/SimoneAvogadro/android-reverse-engineering-skill) | APK / DEX, Kotlin metadata, HTTP API analysis | [7](SKILL_MAP.md#android-reverse-engineering-skill) |
| [replica-skill](https://github.com/Jakeschincariol/replica-skill) | black-box observation, clean-room specs, behavior tests | [5](SKILL_MAP.md#replica-skill) |
| [leanrea](https://github.com/aicodeking/leanrea) | CLI orchestration, target triage, evidence | [6](SKILL_MAP.md#leanrea) |
| [ctf-skills](https://github.com/ljagiello/ctf-skills) | CTF reversing, symbolic execution, emulation | [6](SKILL_MAP.md#ctf-skills) |
| [reverse-skills](https://github.com/P4nda0s/reverse-skills) | decompiler exports, type reconstruction, instrumentation | [6](SKILL_MAP.md#reverse-skills) |
| [hello_js_reverse_skill](https://github.com/WhiteNightShadow/hello_js_reverse_skill) | JavaScript AST, deobfuscation, runtime analysis | [5](SKILL_MAP.md#hello-js-reverse-skill) |
| [Open-ReverseLab](https://github.com/LING71671/open-reverselab) | MCP workbench, native / Android, case reports | [7](SKILL_MAP.md#open-reverselab) |
| [js-reverse-automation--skill](https://github.com/Fausto-404/js-reverse-automation--skill) | CDP, AST, browser runtime, WASM | [7](SKILL_MAP.md#js-reverse-automation-skill) |

<a id="atlas-policy"></a>

## 範囲・根拠・ライセンス

**対象：** 静的/動的解析、逆コンパイル、再コンパイル、クリーンルーム再実装、ソフトウェア保存に関する公開プロジェクトと資料。Skill は手順をまとめるもので、解析エンジンとは限りません。展開ツールは元のソースを復元せず、素材の再利用権も与えません。

**確認範囲：** 技術マップでは 2026-11-07 に 45 プロジェクトの文書を確認しました。古い全項目の再監査ではありません。この確認でプロジェクトのインストール・実行や、性能・安全性の独立した再現は行っていません。

**REA は任意の関係タグ：** Yes は公開された利用根拠がある場合、No は非 REA の手法や独立した代替、Unverified は関係が未確認の場合です。品質やライセンスの評価ではありません。ベンチマークの比較対象にするだけでは REA の実行時利用に当たりません。[REA サブセット](#atlas-rea)は任意の表示です。

**権限と許諾：** 所有するか明示的に許可された対象とデータのみ解析してください。クラック、DRM 回避、海賊版、無許諾のゲーム素材配布は対象外です。公開されていてもオープンソースとは限りません。不明確な許諾、サブディレクトリ限定の許諾、商用依存関係は上流で確認してください。正規に入手した素材が必要な場合があります。

**権利の区別：** このカタログの独自の貢献は [CC0-1.0](LICENSE) です。上流コード、画像、商標などの権利は別です。アーカイブ済みや初期アルファのプロジェクトは歴史的・実験的資料であり、標準的な推奨ではありません。

<a id="atlas-games"></a>

## ゲーム

### Nintendo Switch 2

#### 逆コンパイル / 再コンパイル

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td>—</td><td><a href="https://github.com/Dittobyte/Recompia"><b>Recompia</b></a><br><sub>Dittobyte</sub></td><td>Nintendo Switch 2 の『ポケモン ポコピア』を Windows や Linux で直接動くネイティブ版にし、マルチプレイやモッド、高解像度に対応。自分のゲームファイルが必要です。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RealZotto/oot2-native"><b>oot2-native</b></a><br><sub>RealZotto</sub></td><td>Nintendo Switch 2 版『ゼルダの伝説 時のオカリナ』リメイクを、Windows で直接動くネイティブ版に変換するプロジェクト。自分のゲームデータを用意する必要があります。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

#### リメイク / 移植

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td>—</td><td><a href="https://github.com/adriadam10/mkw-recomp"><b>mkw-recomp</b></a><br><sub>adriadam10</sub></td><td>Nintendo Switch 2 版『マリオカート ワールド』を、エミュレータなしで動くネイティブ Windows/Linux プログラムに静的再コンパイルします。ゲームのダンプは自分で用意。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/Lucas-blip-png/dkb-pc-recomp"><img src="images/dkb-pc-recomp.png" width="160" alt="Lucas-blip-png/dkb-pc-recomp"></a></td><td><a href="https://github.com/Lucas-blip-png/dkb-pc-recomp"><b>dkb-pc-recomp</b></a><br><sub>Lucas-blip-png</sub></td><td>クローズドソースのニンテンドースイッチ2ゲーム『ドンキーコング バナンザ』を静的再コンパイルでネイティブWindowsプログラムにする。自分のダンプが必要、現在はチュートリアルまで。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/sostenesfreitas/ocarina-recomp"><img src="images/ocarina-og.png" width="160" alt="sostenesfreitas/ocarina-recomp"></a></td><td><a href="https://github.com/sostenesfreitas/ocarina-recomp"><b>ocarina-recomp</b></a><br><sub>sostenesfreitas</sub></td><td>自分の Switch 2 版ゼルダの伝説 時のオカリナを、エミュレータなしのネイティブ Windows プログラムに変換する。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/drakolordx7/switch2-recomp">プレビューを表示できません · 元のプロジェクトへ</a></td><td><a href="https://github.com/drakolordx7/switch2-recomp"><b>switch2-recomp</b></a><br><sub>drakolordx7</sub></td><td>Nintendo Switch 2 の『ポケモン ポコピア』を、エミュレータなしで Windows 上でネイティブに動くプログラムに変換します。自分のゲームダンプを使います。</td><td>いいえ</td><td><sub><a href="https://github.com/drakolordx7/switch2-recomp">リポジトリカード</a></sub></td></tr>
<tr><td><a href="https://github.com/SerenityG4K/SpaceAnimalsRecomp"><img src="https://opengraph.githubassets.com/1/SerenityG4K/SpaceAnimalsRecomp" width="160" alt="SerenityG4K/SpaceAnimalsRecomp"></a></td><td><a href="https://github.com/SerenityG4K/SpaceAnimalsRecomp"><b>SpaceAnimalsRecomp</b></a><br><sub>SerenityG4K</sub></td><td>任天堂Switch 2版の『スターフォックス』を静的再コンパイルして、自分の合法的に所有するコピーからビルドするネイティブWindowsプログラムにします。ゲームファイルは含まれていません。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/MIXIDtheSilly/kart-recomp"><b>kart-recomp</b></a><br><sub>MIXIDtheSilly</sub></td><td>Nintendo Switch 2の『カートワールド』を静的リコンパイルしてWindowsでネイティブに動かす。Vulkan描画。自分のダンプを用意。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Chiuauaa/oot-pc-recomp"><b>oot-pc-recomp</b></a><br><sub>Chiuauaa</sub></td><td>『ゼルダの伝説 時のオカリナ』（Switch 2）を静的再コンパイルしてネイティブ PC プログラム（Vulkan）にする。DKB Recomp / TotK Recomp をベース。自分のゲームダンプが必要、ゲームファイルは含まれない。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/NotRexed/Hookshot"><img src="https://opengraph.githubassets.com/1/NotRexed/Hookshot" width="160" alt="NotRexed/Hookshot"></a></td><td><a href="https://github.com/NotRexed/Hookshot"><b>Hookshot</b></a><br><sub>NotRexed</sub></td><td>Nintendo Switch 2 版『ゼルダの伝説 時のオカリナ』を、エミュレータなしで Windows 上でネイティブに動くプログラムに変換します。自分のゲームダンプを使います。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/Goldoire/fefw-recomp"><img src="images/fefw-recomp-og.png" width="160" alt="Goldoire/fefw-recomp"></a></td><td><a href="https://github.com/Goldoire/fefw-recomp"><b>fefw-recomp</b></a><br><sub>Goldoire</sub></td><td>Switch 2の『ファイアーエムブレム フォーチュンズウィーブ』のコードを静的に再コンパイルして、PCでネイティブに動かす。自分のダンプが必要。ゲームファイルは含まれない。</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
</table>

### Nintendo Switch

#### 逆コンパイル / 再コンパイル

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/GRAnimated/MinecraftLCE"><img src="https://opengraph.githubassets.com/1/GRAnimated/MinecraftLCE" width="160" alt="GRAnimated/MinecraftLCE"></a></td><td><a href="https://github.com/GRAnimated/MinecraftLCE"><b>MinecraftLCE</b></a><br><sub>GRAnimated</sub></td><td>クローズドソースのMinecraft Legacy Console Edition（Switch版）を、関数一つずつ丁寧に読みやすいソースコードに戻しているプロジェクト。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Dimi-Sama/OrbitalsPCRecomp"><b>OrbitalsPCRecomp</b></a></td><td>クローズドソースの Nintendo Switch ゲーム Orbitals を静的再コンパイルしてネイティブ PC ポートにする。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/KevinBonnoron/xc2-decomp"><img src="https://opengraph.githubassets.com/1/KevinBonnoron/xc2-decomp" width="160" alt="KevinBonnoron/xc2-decomp"></a></td><td><a href="https://github.com/KevinBonnoron/xc2-decomp"><b>xc2-decomp</b></a><br><sub>KevinBonnoron</sub></td><td>Nintendo Switch版『ゼノブレイド2』のマッチングデコンパイル：オリジナルのゲームバイナリを再現するソース。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/jmars125/xcx-recomp"><b>xcx-recomp</b></a><br><sub>jmars125</sub></td><td>クローズドソースの『ゼノブレイドクロス ディフィニティブエディション』（Switch）を静的再コンパイルして、Windows でネイティブに動くプログラムにしたもの。自分で合法的にダンプしたファイルが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ILFforever/YW4Recomp"><b>YW4Recomp</b></a><br><sub>ILFforever</sub></td><td>任天堂Switchの『妖怪ウォッチ4++』を、独自のVulkanレンダラー付きでWindowsとLinux向けのネイティブプログラムに静的再コンパイル。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/var-flotsam/dread-decomp"><b>dread-decomp</b></a><br><sub>var-flotsam</sub></td><td>任天堂Switch版『メトロイド ドレッド』のバイト単位で一致するデコンパイル。ネイティブPCポートを目指す。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

#### リメイク / 移植

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/Revivedx/SavageWindRecomp"><img src="images/Revivedx-SavageWindRecomp-og.png" width="160" alt="Revivedx/SavageWindRecomp"></a></td><td><a href="https://github.com/Revivedx/SavageWindRecomp"><b>SavageWindRecomp</b></a><br><sub>Revivedx</sub></td><td>クローズドソースの『ゼルダの伝説 ブレス オブ ザ ワイルド』（Switch）を自分のダンプでPCネイティブに</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td><a href="https://github.com/captainj-sparrow/astral-chain-pc-recomp"><img src="images/captainj-sparrow-astral-chain-pc-recomp-og.png" width="160" alt="captainj-sparrow/astral-chain-pc-recomp"></a></td><td><a href="https://github.com/captainj-sparrow/astral-chain-pc-recomp"><b>astral-chain-pc-recomp</b></a><br><sub>captainj-sparrow</sub></td><td>クローズドソースの『アストラルチェイン』（Switch）を自分のダンプでWindowsネイティブに</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Simon3Sarkis/super-odyssey-pc-recomp"><b>super-odyssey-pc-recomp</b></a><br><sub>Simon3Sarkis</sub></td><td>Nintendo Switch 版『スーパーマリオ オデッセイ』を、エミュレータなしで動くネイティブ Windows/Linux プログラムに静的再コンパイルします。ゲームファイルは自分で用意。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/yozander2009-stack/Metroid-Dread-Recomp"><b>Metroid-Dread-Recomp</b></a><br><sub>yozander2009-stack</sub></td><td>クローズドソースの『メトロイド ドレッド』（Switch）を自分のダンプでPCネイティブに</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Zexyen/Witch-Time"><b>Witch-Time</b></a><br><sub>Zexyen</sub></td><td>クローズドソースの『ベヨネッタ3』（Switch）を、自分のダンプがあればPCで動かせるネイティブ版に</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/OpenSmash-Ultimate/OpenSmash-Ultimate"><img src="https://opengraph.githubassets.com/1/OpenSmash-Ultimate/OpenSmash-Ultimate" width="160" alt="OpenSmash-Ultimate/OpenSmash-Ultimate"></a></td><td><a href="https://github.com/OpenSmash-Ultimate/OpenSmash-Ultimate"><b>OpenSmash-Ultimate</b></a><br><sub>OpenSmash-Ultimate</sub></td><td>Nintendo Switchの『大乱闘スマッシュブラザーズ SPECIAL』を静的再コンパイルでネイティブPC版に統合。自分のダンプとキーが必要。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/tukidev-lgtm/Tera-recomp"><b>Tera-recomp</b></a><br><sub>tukidev-lgtm</sub></td><td>Nintendo Switch 版『ポケットモンスター スカーレット』を、Vulkan レンダラ付きのネイティブ Windows プログラムに静的再コンパイルします。ダンプとキーは自分で用意。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/raulzrrs/swsh-recomp"><img src="images/swsh-recomp-og.png" width="160" alt="raulzrrs/swsh-recomp"></a></td><td><a href="https://github.com/raulzrrs/swsh-recomp"><b>swsh-recomp</b></a><br><sub>raulzrrs</sub></td><td>Switch版『ポケモン ソード・シールド』のコードをあらかじめ翻訳して、エミュレーターなしでWindowsで動くネイティブ版にしたプロジェクト。自分で用意した正規のゲームデータが必要です。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RussoPhone/tomodachi-ltd-recomp"><b>tomodachi-ltd-recomp</b></a><br><sub>RussoPhone</sub></td><td>Nintendo Switch の『トモダチコレクション 夢の暮らし』を静的再コンパイルして PC でネイティブに動かせる初期の無料オープンソース移植（自分のダンプが必要）。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/jaigner-hub/metroid-prime-4-recomp"><b>metroid-prime-4-recomp</b></a><br><sub>jaigner-hub</sub></td><td>Nintendo Switch のゲーム『メトロイドプライム4 ビヨンド』を静的再コンパイルでネイティブな Windows プログラムにする。自分のゲームダンプが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/aoxzh/bayo3-recomp"><img src="https://opengraph.githubassets.com/1/aoxzh/bayo3-recomp" width="160" alt="aoxzh/bayo3-recomp"></a></td><td><a href="https://github.com/aoxzh/bayo3-recomp"><b>bayo3-recomp</b></a><br><sub>aoxzh</sub></td><td>Nintendo Switchの『Bayonetta 3』を静的再コンパイルしてVulkan対応のネイティブWindows/Linux/Android版に。自分のダンプが必要。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/smm2recomp/smm2recomp"><b>smm2recomp</b></a><br><sub>smm2recomp</sub></td><td>クローズドソースの Switch『スーパーマリオメーカー2』を静的再コンパイルして PC・Mac・Linux などでネイティブに動くアプリにしたもの。自分のダンプが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/valentderah/totk-pc-recomp"><img src="images/totk-pc-recomp-card.png" width="160" alt="valentderah/totk-pc-recomp"></a></td><td><a href="https://github.com/valentderah/totk-pc-recomp"><b>totk-pc-recomp</b></a><br><sub>valentderah</sub></td><td>Nintendo Switch 版『ゼルダの伝説 ティアーズ オブ ザ キングダム』を、エミュレータなしで動くネイティブ Windows プログラムに静的再コンパイルします。ゲームファイルは自分で用意。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/linuxopt/mp4-recomp"><b>mp4-recomp</b></a><br><sub>linuxopt</sub></td><td>任天堂Switchのゲーム『メトロイドプライム4 ビヨンド』の無料オープンソースLinuxネイティブ版。自分のゲームダンプを使ってエミュレータなしで遊べる。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/peiikai/LASRecomp"><img src="https://opengraph.githubassets.com/1/peiikai/LASRecomp" width="160" alt="peiikai/LASRecomp"></a></td><td><a href="https://github.com/peiikai/LASRecomp"><b>LASRecomp</b></a><br><sub>peiikai</sub></td><td>2019年のNintendo Switch版『ゼルダの伝説 夢をみる島』を、Windows・macOS・Linuxでネイティブに動くプログラムに変換します。自分のゲームダンプを使います。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
</table>

<details>
<summary>このカテゴリをすべて表示 (+1)</summary>

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/IamWilmar/xenoblade3-recomp"><img src="https://raw.githubusercontent.com/IamWilmar/xenoblade3-recomp/main/docs/icon.png" width="160" alt="IamWilmar/xenoblade3-recomp"></a></td><td><a href="https://github.com/IamWilmar/xenoblade3-recomp"><b>xenoblade3-recomp</b></a><br><sub>IamWilmar</sub></td><td>特定ハンドヘルド向けクローズドソースXenoblade Chronicles 3の無料オープンソースネイティブAndroidポート。ゲーム自身のARM64コードがネイティブ実行され、SDKは再実装。自分の抽出ファイルが必要。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
</table>

</details>


### ファミコン / NES

#### 逆コンパイル / 再コンパイル

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/aldonunez/zelda1-disassembly"><img src="https://upload.wikimedia.org/wikipedia/en/4/41/Legend_of_zelda_cover_%28with_cartridge%29_gold.png" width="160" alt="aldonunez/zelda1-disassembly"></a></td><td><a href="https://github.com/aldonunez/zelda1-disassembly"><b>zelda1-disassembly</b></a><br><sub>aldonunez</sub></td><td>初代ゼルダの伝説（FC）を完全逆アセンブル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/4/41/Legend_of_zelda_cover_%28with_cartridge%29_gold.png">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/captainsouthbird/smb3"><b>smb3</b></a><br><sub>captainsouthbird</sub></td><td>『スーパーマリオブラザーズ3』（北米 NES PRG1）のバイト一致 NESASM ディスアセンブリ。元の 6502 バンク構成を再現。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

#### リメイク / 移植

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/formae-group/ducktales-recompiled"><img src="https://opengraph.githubassets.com/1/formae-group/ducktales-recompiled" width="160" alt="formae-group/ducktales-recompiled"></a></td><td><a href="https://github.com/formae-group/ducktales-recompiled"><b>ducktales-recompiled</b></a><br><sub>formae-group</sub></td><td>クラシックNESゲーム『ダックテイルズ』の元のバイナリをNESRecompで翻訳し、エミュレータなしでPCで遊べるようにした無料オープンソースプロジェクト。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
</table>

#### アセット抽出・ツール

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/SourMesen/Mesen2"><img src="https://opengraph.githubassets.com/1/SourMesen/Mesen2" width="160" alt="SourMesen/Mesen2"></a></td><td><a href="https://github.com/SourMesen/Mesen2"><b>Mesen2</b></a><br><sub>SourMesen</sub></td><td>強力なデバッグ機能付きのマルチシステムエミュレータ</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
</table>

### スーパーファミコン / SNES

#### 逆コンパイル / 再コンパイル

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/snesrev/zelda3"><img src="https://upload.wikimedia.org/wikipedia/en/2/21/The_Legend_of_Zelda_A_Link_to_the_Past_SNES_Game_Cover.jpg" width="160" alt="snesrev/zelda3"></a></td><td><a href="https://github.com/snesrev/zelda3"><b>zelda3</b></a><br><sub>snesrev</sub></td><td>神々のトライフォースを C で再実装、ワイド対応（ROM は各自）</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/2/21/The_Legend_of_Zelda_A_Link_to_the_Past_SNES_Game_Cover.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/snesrev/sm"><img src="https://upload.wikimedia.org/wikipedia/en/e/e4/Smetroidbox.jpg" width="160" alt="snesrev/sm"></a></td><td><a href="https://github.com/snesrev/sm"><b>sm</b></a><br><sub>snesrev</sub></td><td>スーパーメトロイドを C で再実装（ROM は各自）</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/e/e4/Smetroidbox.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/MaChInEgUn3/tg3000-decomp"><b>tg3000-decomp</b></a><br><sub>MaChInEgUn3</sub></td><td>SNESのレースゲーム『トップギア3000』の注釈付き逆アセンブリと、オリジナルとルーチン単位で検証された読みやすいCコード。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Herringway/ebsrc"><b>ebsrc</b></a><br><sub>Herringway</sub></td><td>『MOTHER2 / アースバウンド』の進行中 65816 ディスアセンブリ。C デコンパイルへの前段。自分の ROM が必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

#### リメイク / 移植

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td>—</td><td><a href="https://github.com/rac08241988/MegaMan7-Recomp"><b>MegaMan7-Recomp</b></a><br><sub>rac08241988</sub></td><td>クローズドソースのSFCゲーム『ロックマン7』を静的リコンパイルで非公式ネイティブPC版に。ROMは自分で用意。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/snesrev/smw"><img src="https://upload.wikimedia.org/wikipedia/en/3/32/Super_Mario_World_Coverart.png" width="160" alt="snesrev/smw"></a></td><td><a href="https://github.com/snesrev/smw"><b>smw</b></a><br><sub>snesrev</sub></td><td>スーパーマリオワールドを C で再実装（ROM は各自）</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/3/32/Super_Mario_World_Coverart.png">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/MrJackSpade/SuperMetroidDecomp"><img src="images/supermetroid-decomp.png" width="160" alt="MrJackSpade/SuperMetroidDecomp"></a></td><td><a href="https://github.com/MrJackSpade/SuperMetroidDecomp"><b>SuperMetroidDecomp</b></a><br><sub>MrJackSpade</sub></td><td>クローズドソースのSNESゲーム『スーパーメトロイド』をC#で再実装したソースポート。自分のROMからアセットを抽出し、モダンなWindowsとAndroidで動作。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
</table>

### メガドライブ / Genesis

#### 逆コンパイル / 再コンパイル

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/sonicretro/s1disasm"><img src="https://upload.wikimedia.org/wikipedia/en/b/ba/Sonic_the_Hedgehog_1_Genesis_box_art.jpg" width="160" alt="sonicretro/s1disasm"></a></td><td><a href="https://github.com/sonicretro/s1disasm"><b>s1disasm</b></a><br><sub>sonicretro</sub></td><td>ソニック・ザ・ヘッジホッグ（メガドライブ）を完全逆アセンブル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/b/ba/Sonic_the_Hedgehog_1_Genesis_box_art.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/sonicretro/s2disasm"><img src="https://upload.wikimedia.org/wikipedia/en/0/0c/Sonic_2_US_Cover.jpg" width="160" alt="sonicretro/s2disasm"></a></td><td><a href="https://github.com/sonicretro/s2disasm"><b>s2disasm</b></a><br><sub>sonicretro</sub></td><td>ソニック 2（メガドライブ）を完全逆アセンブル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/0/0c/Sonic_2_US_Cover.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/sonicretro/skdisasm"><img src="https://upload.wikimedia.org/wikipedia/en/d/d3/Sonic_%26_Knuckles_cover.jpg" width="160" alt="sonicretro/skdisasm"></a></td><td><a href="https://github.com/sonicretro/skdisasm"><b>skdisasm</b></a><br><sub>sonicretro</sub></td><td>ソニック 3 &amp; ナックルズを完全逆アセンブル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/d/d3/Sonic_%26_Knuckles_cover.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/crabsmack/xmen2-pc"><b>xmen2-pc</b></a><br><sub>crabsmack</sub></td><td>1995年のジェネシスゲーム『X-Men 2: Clone Wars』を完全なデコンパイルからネイティブPCゲームに再構築。ワイドスクリーン、高フレームレート、最大4人ローカル/オンライン対応。自分のROMが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

#### リメイク / 移植

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/RSDKModding/RSDKv4-Decompilation"><img src="https://raw.githubusercontent.com/RSDKModding/RSDKv4-Decompilation/main/header.png?raw=true" width="160" alt="RSDKModding/RSDKv4-Decompilation"></a></td><td><a href="https://github.com/RSDKModding/RSDKv4-Decompilation"><b>RSDKv4-Decompilation</b></a><br><sub>RSDKModding</sub></td><td>ソニック 1・2（2013）のエンジンを逆コンパイル</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/RSDKModding/RSDKv5-Decompilation"><img src="https://raw.githubusercontent.com/RSDKModding/RSDKv5-Decompilation/master/header.png?raw=true" width="160" alt="RSDKModding/RSDKv5-Decompilation"></a></td><td><a href="https://github.com/RSDKModding/RSDKv5-Decompilation"><b>RSDKv5-Decompilation</b></a><br><sub>RSDKModding</sub></td><td>ソニックマニアのエンジンを逆コンパイル（手持ちのデータを使用）</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/YuutaTsubasa/ChaotixRecompiled"><b>ChaotixRecompiled</b></a><br><sub>YuutaTsubasa</sub></td><td>1995年のセガ32Xゲーム『ナックルズ・カオティクス』のコードを事前翻訳して、真のワイドスクリーン対応のネイティブ多プラットフォーム版にした。自分のROMが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RuiNelson/StreetsOfRageProject"><b>StreetsOfRageProject</b></a><br><sub>RuiNelson</sub></td><td>セガのメガドライブ名作『ベア・ナックル』（Streets of Rage）をゼロから再コンパイルしたプロジェクト。自分の合法的なROMを使って現代のPCでプレイ・研究できます。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

### セガサターン

#### 逆コンパイル / 再コンパイル

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/yaz0r/Azel"><img src="https://github.com/user-attachments/assets/71f6a246-24cc-4d64-9673-53b9e4c3e4df" width="160" alt="yaz0r/Azel"></a></td><td><a href="https://github.com/yaz0r/Azel"><b>Azel</b></a><br><sub>yaz0r</sub></td><td>アゼル -パンツァードラグーン RPG- を解析・再実装</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/indieindie7/congo-decomp"><b>congo-decomp</b></a><br><sub>indieindie7</sub></td><td>クローズドソースのセガサターンゲーム『コンゴ：失われたジンジの都』の名前のみの逆コンパイル。Ghidraの関数名を提供し、ゲームデータは含まない。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/TheShmupDev/terra-diver-recomp"><img src="images/terra-diver-recomp-og.png" width="160" alt="TheShmupDev/terra-diver-recomp"></a></td><td><a href="https://github.com/TheShmupDev/terra-diver-recomp"><b>terra-diver-recomp</b></a><br><sub>TheShmupDev</sub></td><td>セガサターンとアーケード版の Terra Diver（蒼穹紅蓮隊）をネイティブ PC に静的再コンパイル。自分のディスクから現代のパソコンで遊べる。</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
</table>

#### リメイク / 移植

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td>—</td><td><a href="https://github.com/mattkuhnQAAI/sfiii-native"><b>sfiii-native</b></a><br><sub>mattkuhnQAAI</sub></td><td>セガサターン『シャイニング・フォースIII』（シナリオ1～3）の実験的ネイティブ PC 静的再コンパイルポート。ワイドスクリーンプレビュー付き</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

### ゲームボーイ

#### 逆コンパイル / 再コンパイル

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/pret/pokered"><img src="https://upload.wikimedia.org/wikipedia/en/a/af/Pok%C3%A9mon_Red_and_Blue_cover_art.webp" width="160" alt="pret/pokered"></a></td><td><a href="https://github.com/pret/pokered"><b>pokered</b></a><br><sub>pret</sub></td><td>ポケモン 赤・緑（Red/Blue）を完全逆アセンブル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/a/af/Pok%C3%A9mon_Red_and_Blue_cover_art.webp">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/pret/pokecrystal"><img src="https://github.com/user-attachments/assets/c39cb860-bb9c-4204-9184-b2761ead0a74" width="160" alt="pret/pokecrystal"></a></td><td><a href="https://github.com/pret/pokecrystal"><b>pokecrystal</b></a><br><sub>pret</sub></td><td>ポケモン クリスタルを完全逆アセンブル</td><td>いいえ</td><td><sub>メンテナー投稿</sub></td></tr>
<tr><td><a href="https://github.com/zladx/LADX-Disassembly"><img src="https://raw.githubusercontent.com/zladx/LADX-Disassembly/main/docs/entities.png" width="160" alt="zladx/LADX-Disassembly"></a></td><td><a href="https://github.com/zladx/LADX-Disassembly"><b>LADX-Disassembly</b></a><br><sub>zladx</sub></td><td>ゼルダの伝説 夢をみる島 DX を完全逆アセンブル</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/pret/pokeyellow"><img src="https://upload.wikimedia.org/wikipedia/en/a/af/Pok%C3%A9mon_Red_and_Blue_cover_art.webp" width="160" alt="pret/pokeyellow"></a></td><td><a href="https://github.com/pret/pokeyellow"><b>pokeyellow</b></a><br><sub>pret</sub></td><td>ポケモン ピカチュウ（Yellow）を完全逆アセンブル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/a/af/Pok%C3%A9mon_Red_and_Blue_cover_art.webp">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/pret/pokegold"><img src="https://upload.wikimedia.org/wikipedia/en/4/4c/Pok%C3%A9mon_box_art_-_Gold_Version.png" width="160" alt="pret/pokegold"></a></td><td><a href="https://github.com/pret/pokegold"><b>pokegold</b></a><br><sub>pret</sub></td><td>ポケモン 金・銀を完全逆アセンブル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/4/4c/Pok%C3%A9mon_box_art_-_Gold_Version.png">Wikipedia（© 権利者）</a></sub></td></tr>
</table>

#### リメイク / 移植

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/bryanthaboi/gen1recomp"><img src="https://raw.githubusercontent.com/bryanthaboi/gen1recomp/refs/heads/dev/assets/logo/logo.png" width="160" alt="bryanthaboi/gen1recomp"></a></td><td><a href="https://github.com/bryanthaboi/gen1recomp"><b>gen1recomp</b></a><br><sub>bryanthaboi</sub></td><td>Lua と LÖVE2D を使ってポケモン第1・2・3世代をネイティブに再現したプロジェクト。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
</table>

### ゲームボーイアドバンス

#### 逆コンパイル / 再コンパイル

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/pret/pokeemerald"><img src="https://user-images.githubusercontent.com/35422415/226195894-bd8307ea-f6be-46cc-85ec-dd28b4f2d144.gif" width="160" alt="pret/pokeemerald"></a></td><td><a href="https://github.com/pret/pokeemerald"><b>pokeemerald</b></a><br><sub>pret</sub></td><td>ポケモン エメラルドの C ソース、数多の改造の土台</td><td>いいえ</td><td><sub>メンテナー投稿</sub></td></tr>
<tr><td><a href="https://github.com/pret/pokefirered"><img src="https://upload.wikimedia.org/wikipedia/en/a/a7/Pokemon_LeafGreen_box.jpg" width="160" alt="pret/pokefirered"></a></td><td><a href="https://github.com/pret/pokefirered"><b>pokefirered</b></a><br><sub>pret</sub></td><td>ポケモン ファイアレッド・リーフグリーンの C ソース</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/a/a7/Pokemon_LeafGreen_box.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/pret/pokeruby"><img src="https://upload.wikimedia.org/wikipedia/en/b/be/PokemonRubySapphireBox.jpg" width="160" alt="pret/pokeruby"></a></td><td><a href="https://github.com/pret/pokeruby"><b>pokeruby</b></a><br><sub>pret</sub></td><td>ポケモン ルビー・サファイアの C ソース</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/b/be/PokemonRubySapphireBox.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/zeldaret/tmc"><img src="https://upload.wikimedia.org/wikipedia/en/0/0a/TLOZ-_Minish_Cap_NA_Box_art.png" width="160" alt="zeldaret/tmc"></a></td><td><a href="https://github.com/zeldaret/tmc"><b>tmc</b></a><br><sub>zeldaret</sub></td><td>ゼルダの伝説 ふしぎのぼうしを C へ逆コンパイル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/0/0a/TLOZ-_Minish_Cap_NA_Box_art.png">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/SAT-R/sa2"><b>sa2</b></a><br><sub>SAT-R</sub></td><td>『ソニックアドバンス』1 と 2 のマッチング逆コンパイル。SDL などの移植あり。自分の ROM が必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/FireEmblemUniverse/fireemblem8u"><b>fireemblem8u</b></a><br><sub>FireEmblemUniverse</sub></td><td>『ファイアーエムブレム 聖魔の光石』（北米 GBA）のマッチングディスアセンブリ。自分の ROM が必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/jiangzhengwenjz/katam"><img src="https://upload.wikimedia.org/wikipedia/en/0/0b/Kirby_%26_the_Amazing_Mirror.jpg" width="160" alt="jiangzhengwenjz/katam"></a></td><td><a href="https://github.com/jiangzhengwenjz/katam"><b>katam</b></a><br><sub>jiangzhengwenjz</sub></td><td>星のカービィ 鏡の大迷宮を C へ逆コンパイル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/0/0b/Kirby_%26_the_Amazing_Mirror.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/SAT-R/sa3"><img src="https://opengraph.githubassets.com/04a7ad56b46d58e3f1461ea3dd8693293ee4f6390b18767a4d84d13fdc417270/SAT-R/sa3" width="160" alt="SAT-R/sa3"></a></td><td><a href="https://github.com/SAT-R/sa3"><b>sa3</b></a><br><sub>SAT-R</sub></td><td>ゲームボーイアドバンス版『ソニックアドバンス3』のマッチング逆コンパイル。読みやすい C コードから元の欧州版 ROM をバイト単位で再現。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/SlickAmogus/GTAAdvanceRecomp"><b>GTAAdvanceRecomp</b></a><br><sub>SlickAmogus</sub></td><td>クローズドソースのGBAゲーム「Grand Theft Auto Advance」をgbarecompでPCへ静的再コンパイル。現代的な操作に対応。自分のROMとBIOSが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/pret/pmd-red"><img src="https://upload.wikimedia.org/wikipedia/en/d/d3/Pok%C3%A9mon_Mystery_Dungeon_Blue_and_Red_Rescue_Team_cover_arts.jpg" width="160" alt="pret/pmd-red"></a></td><td><a href="https://github.com/pret/pmd-red"><b>pmd-red</b></a><br><sub>pret</sub></td><td>ポケモン不思議のダンジョン 赤の救助隊を C へ逆コンパイル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/d/d3/Pok%C3%A9mon_Mystery_Dungeon_Blue_and_Red_Rescue_Team_cover_arts.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/dexedrne/txra-decomp"><img src="https://opengraph.githubassets.com/1/dexedrne/txra-decomp" width="160" alt="dexedrne/txra-decomp"></a></td><td><a href="https://github.com/dexedrne/txra-decomp"><b>txra-decomp</b></a><br><sub>dexedrne</sub></td><td>GBA レーシングゲーム『東京エクストリームレーサー Advance』の完全マッチング逆コンパイルと、ネイティブ PC 再コンパイラ。自分の ROM が必要。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/wishofalifetime/re2gba-decomp"><b>re2gba-decomp</b></a><br><sub>wishofalifetime</sub></td><td>クローズドソースの GBA 版『バイオハザード 2』を、元のバイトに一致するソースに戻すデコンパイル。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

#### アセット抽出・ツール

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/JRickey/gba-recomp"><img src="https://opengraph.githubassets.com/a6e352b31e5b7d48951e9ab98bc83c43c868913e9c4def1d606aabdf2959054b/JRickey/gba-recomp" width="160" alt="JRickey/gba-recomp"></a></td><td><a href="https://github.com/JRickey/gba-recomp"><b>gba-recomp</b></a><br><sub>JRickey</sub></td><td>ゲームボーイアドバンスのカートリッジを、現代のパソコンで直接動くネイティブプログラムに変換する無料ツールキット。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
</table>

### NINTENDO64

#### 逆コンパイル / 再コンパイル

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/N64Recomp/N64Recomp"><img src="https://opengraph.githubassets.com/1/N64Recomp/N64Recomp" width="160" alt="N64Recomp/N64Recomp"></a></td><td><a href="https://github.com/N64Recomp/N64Recomp"><b>N64Recomp</b></a><br><sub>N64Recomp</sub></td><td>N64 ゲームをそのままネイティブコードへ再コンパイル</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/zeldaret/oot"><img src="https://github.com/user-attachments/assets/70b4a529-9a5e-4b9c-ac45-48f9f2183eed" width="160" alt="zeldaret/oot"></a></td><td><a href="https://github.com/zeldaret/oot"><b>oot</b></a><br><sub>zeldaret</sub></td><td>時のオカリナを C へ完全逆コンパイル（ROM は含まない）</td><td>いいえ</td><td><sub>メンテナー投稿</sub></td></tr>
<tr><td><a href="https://github.com/zeldaret/mm"><img src="https://user-images.githubusercontent.com/12245827/191111633-e72abfd3-b53c-4d13-82d1-44e6718f1fb0.png" width="160" alt="zeldaret/mm"></a></td><td><a href="https://github.com/zeldaret/mm"><b>mm</b></a><br><sub>zeldaret</sub></td><td>ゼルダの伝説 ムジュラの仮面を C へ逆コンパイル</td><td>いいえ</td><td><sub>メンテナー投稿</sub></td></tr>
<tr><td><a href="https://github.com/DinosaurPlanetRecomp/dino-recomp"><img src="images/dino-recomp-card.png" width="160" alt="DinosaurPlanetRecomp/dino-recomp"></a></td><td><a href="https://github.com/DinosaurPlanetRecomp/dino-recomp"><b>dino-recomp</b></a><br><sub>DinosaurPlanetRecomp</sub></td><td>N64 プロトタイプの Dinosaur Planet を静的再コンパイルでネイティブ PC ポートに。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Kirby64Ret/kirby64"><b>kirby64</b></a><br><sub>Kirby64Ret</sub></td><td>『星のカービィ64』の進行中デコンパイル。自分の ROM が必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/fliperama86/cvlod_recomp"><b>cvlod_recomp</b></a><br><sub>fliperama86</sub></td><td>N64Recomp を使って任天堂64の『悪魔城ドラキュラ 黙示録外伝』を、PCで直接動くネイティブ版にする。自分のROMが必要です。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/bryantmh/rush2recompiled"><img src="images/rush2recompiled-card.png" width="160" alt="bryantmh/rush2recompiled"></a></td><td><a href="https://github.com/bryantmh/rush2recompiled"><b>rush2recompiled</b></a><br><sub>bryantmh</sub></td><td>N64 の Rush 2 を事前に翻訳して、ネイティブ PC で動かすプロジェクト。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/djsaunde/1080-decomp"><img src="images/1080-decomp-og.png" width="160" alt="djsaunde/1080-decomp"></a></td><td><a href="https://github.com/djsaunde/1080-decomp"><b>1080-decomp</b></a><br><sub>djsaunde</sub></td><td>N64ゲーム『1080°スノーボーディング』の完全なマッチングデコンパイル。読みやすいC/C++ソースからバイト単位で同一のROMを再構築。</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/v-rally-decomp"><b>v-rally-decomp</b></a><br><sub>RetroReversing</sub></td><td>N64ゲーム『V-Rally Edition 99』（欧州版）のマッチングデコンパイル。AI支援でROMから復元し、オリジナルROMとバイト単位で検証。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/turok-decomp"><b>turok-decomp</b></a><br><sub>RetroReversing</sub></td><td>N64ゲーム『Turok: Dinosaur Hunter』（欧州版）の部分マッチングデコンパイル。AI支援でROMから復元。自分のROMが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/alemigav/re2-64-decomp"><img src="https://opengraph.githubassets.com/1/alemigav/re2-64-decomp" width="160" alt="alemigav/re2-64-decomp"></a></td><td><a href="https://github.com/alemigav/re2-64-decomp"><b>re2-64-decomp</b></a><br><sub>alemigav</sub></td><td>AIツール（REA + Ghidra）でニンテンドー64版『バイオハザード2』を解析。数千のデコンパイル関数と検証スイートあり。ゲームROMは含まれません。</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/n64decomp/sm64"><img src="https://upload.wikimedia.org/wikipedia/en/e/e9/Super_Mario_64.png" width="160" alt="n64decomp/sm64"></a></td><td><a href="https://github.com/n64decomp/sm64"><b>sm64</b></a><br><sub>n64decomp</sub></td><td>ビルド可能なスーパーマリオ 64 の C ソース（ROM は含まない）</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/e/e9/Super_Mario_64.png">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/HarbourMasters/Starship"><img src="https://upload.wikimedia.org/wikipedia/en/6/63/StarFox64_N64_Game_Box.jpg" width="160" alt="HarbourMasters/Starship"></a></td><td><a href="https://github.com/HarbourMasters/Starship"><b>Starship</b></a><br><sub>HarbourMasters</sub></td><td>スターフォックス 64 を PC でネイティブに（ROM は各自）</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/6/63/StarFox64_N64_Game_Box.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/n64decomp/mk64"><img src="https://upload.wikimedia.org/wikipedia/en/a/a1/Mario_Kart_64.jpg" width="160" alt="n64decomp/mk64"></a></td><td><a href="https://github.com/n64decomp/mk64"><b>mk64</b></a><br><sub>n64decomp</sub></td><td>マリオカート 64 を C へ逆コンパイル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/a/a1/Mario_Kart_64.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/pmret/papermario"><img src="https://upload.wikimedia.org/wikipedia/en/6/61/Papermario.jpg" width="160" alt="pmret/papermario"></a></td><td><a href="https://github.com/pmret/papermario"><b>papermario</b></a><br><sub>pmret</sub></td><td>マリオストーリー（N64）を C へ逆コンパイル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/6/61/Papermario.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
</table>

<details>
<summary>このカテゴリをすべて表示 (+8)</summary>

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/n64decomp/perfect_dark"><img src="https://upload.wikimedia.org/wikipedia/en/3/32/Perfect_dark_box.jpg" width="160" alt="n64decomp/perfect_dark"></a></td><td><a href="https://github.com/n64decomp/perfect_dark"><b>perfect_dark</b></a><br><sub>n64decomp</sub></td><td>パーフェクトダーク（N64）を C へ逆コンパイル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/3/32/Perfect_dark_box.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/RetroReversing/penny-racers-decomp"><img src="images/penny-racers-decomp-og.png" width="160" alt="RetroReversing/penny-racers-decomp"></a></td><td><a href="https://github.com/RetroReversing/penny-racers-decomp"><b>penny-racers-decomp</b></a><br><sub>RetroReversing</sub></td><td>ニンテンドウ64『Penny Racers』のマッチング逆コンパイルの公開進捗。AI エージェントは元のバイトを正確に再現する C だけを残す。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/twine-n64-decomp"><b>twine-n64-decomp</b></a><br><sub>RetroReversing</sub></td><td>クローズドソースのN64ゲーム「007 ワールド・イズ・ノット・イナフ」（TWINE）のマッチング逆コンパイル。数百の関数をオリジナルとバイト単位で一致するCに再構築。自分のROMが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/n64decomp/banjo-kazooie"><b>banjo-kazooie</b></a><br><sub>n64decomp</sub></td><td>『バンジョーとカズーイの大冒険』のマッチング逆コンパイル。C から元の N64 ROM を再構築。GitLab の GitHub ミラー。CC0-1.0。自分の ROM が必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/sholdee/conker-decomp"><b>conker-decomp</b></a><br><sub>sholdee</sub></td><td>クローズドソースの N64 ゲーム Conker&#x27;s Bad Fur Day（US 版）をバイト単位で一致するソースコードに逆コンパイルした。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/asteroids-hyper-64-decomp"><b>Asteroids Hyper 64 decompilation</b></a></td><td>N64用ゲーム『Asteroids Hyper 64』を、元の機械語と一致するCコードに戻すデコンパイル。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/rugrats-in-paris-n64-decomp"><b>Rugrats in Paris N64 decomp</b></a></td><td>N64のプラットフォームゲーム『Rugrats in Paris』の進行中の逆コンパイル。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/micromachines64turbo-n64-decomp"><b>Micro Machines 64 Turbo decomp</b></a></td><td>N64のレーシングゲーム『Micro Machines 64 Turbo』の逆コンパイル。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

</details>


#### リメイク / 移植

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/Zelda64Recomp/Zelda64Recomp"><img src="https://raw.githubusercontent.com/Zelda64Recomp/Zelda64Recomp/dev/docs/deck_gyro_1.jpg" width="160" alt="Zelda64Recomp/Zelda64Recomp"></a></td><td><a href="https://github.com/Zelda64Recomp/Zelda64Recomp"><b>Zelda64Recomp</b></a><br><sub>Zelda64Recomp</sub></td><td>ムジュラの仮面を PC 向けに再コンパイル、現代的な操作に（ROM は各自）</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/2ship2harkinian/2ship2harkinian"><img src="https://upload.wikimedia.org/wikipedia/en/6/60/The_Legend_of_Zelda_-_Majora%27s_Mask_Box_Art.jpg" width="160" alt="2ship2harkinian/2ship2harkinian"></a></td><td><a href="https://github.com/2ship2harkinian/2ship2harkinian"><b>2ship2harkinian</b></a><br><sub>2ship2harkinian</sub></td><td>ムジュラの仮面を PC でネイティブに（ROM は各自）</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/6/60/The_Legend_of_Zelda_-_Majora%27s_Mask_Box_Art.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/TK22-26/JetForceGemini-Recomp"><img src="images/jfg-recomp-og.png" width="160" alt="TK22-26/JetForceGemini-Recomp"></a></td><td><a href="https://github.com/TK22-26/JetForceGemini-Recomp"><b>JetForceGemini-Recomp</b></a><br><sub>TK22-26</sub></td><td>1999年のN64ゲーム『ジェットフォースジェミニ』のコードをWindowsでネイティブに動くプログラムに変換。自分のROMが必要。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/RetroPulse03/WinBackRecomp"><img src="https://opengraph.githubassets.com/1/RetroPulse03/WinBackRecomp" width="160" alt="RetroPulse03/WinBackRecomp"></a></td><td><a href="https://github.com/RetroPulse03/WinBackRecomp"><b>WinBackRecomp</b></a><br><sub>RetroPulse03</sub></td><td>N64の『WinBack: Covert Operations』を静的リコンパイルで作ったネイティブPCポート。ROMは含まれません。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Dimi42FR/OcaDim"><b>OcaDim</b></a><br><sub>Dimi42FR</sub></td><td>『ゼルダの伝説 時のオカリナ』をPCでネイティブに動かす無料オープンソース再コンパイル版。AMDフレーム生成と高フレームレート対応を追加。自分のゲームファイルからコンパイル。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/HarbourMasters/Shipwright"><img src="https://upload.wikimedia.org/wikipedia/en/5/57/The_Legend_of_Zelda_Ocarina_of_Time.jpg" width="160" alt="HarbourMasters/Shipwright"></a></td><td><a href="https://github.com/HarbourMasters/Shipwright"><b>Shipwright</b></a><br><sub>HarbourMasters</sub></td><td>ゼルダの伝説 時のオカリナを PC でネイティブに（ROM は各自）</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/5/57/The_Legend_of_Zelda_Ocarina_of_Time.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/HarvestMoon64Recomp/HarvestMoon64Recomp"><img src="https://opengraph.githubassets.com/86e2d9b8d8fe1518620b6dcb9ff3fdd3de17ad0557d3ff9640c41e53be2b8f25/HarvestMoon64Recomp/HarvestMoon64Recomp" width="160" alt="HarvestMoon64Recomp/HarvestMoon64Recomp"></a></td><td><a href="https://github.com/HarvestMoon64Recomp/HarvestMoon64Recomp"><b>HarvestMoon64Recomp</b></a><br><sub>HarvestMoon64Recomp</sub></td><td>現代PCで『牧場物語64』を遊べる：N64原作を静的再コンパイルしたネイティブ移植版。グラフィック強化とMOD対応。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
</table>

#### アセット抽出・ツール

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/ethteck/splat">プレビューを表示できません · 元のプロジェクトへ</a></td><td><a href="https://github.com/ethteck/splat"><b>splat</b></a><br><sub>ethteck</sub></td><td>N64・PS1 のバイナリを逆コンパイル用プロジェクトに分割</td><td>いいえ</td><td><sub><a href="https://github.com/ethteck/splat">リポジトリカード</a></sub></td></tr>
<tr><td><a href="https://github.com/NEstelami/ZAPD"><img src="https://raw.githubusercontent.com/NEstelami/ZAPD/master/docs/zapd_warning_example.png?raw=true" width="160" alt="NEstelami/ZAPD"></a></td><td><a href="https://github.com/NEstelami/ZAPD"><b>ZAPD</b></a><br><sub>NEstelami</sub></td><td>ゼルダ 64 のアセットを編集可能なソースへ変換</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
</table>

### ゲームキューブ

#### 逆コンパイル / 再コンパイル

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/doldecomp/melee"><img src="https://upload.wikimedia.org/wikipedia/en/7/75/Super_Smash_Bros_Melee_box_art.png" width="160" alt="doldecomp/melee"></a></td><td><a href="https://github.com/doldecomp/melee"><b>melee</b></a><br><sub>doldecomp</sub></td><td>大乱闘スマッシュブラザーズ DX を C へ逆コンパイル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/7/75/Super_Smash_Bros_Melee_box_art.png">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/zeldaret/tp"><img src="https://upload.wikimedia.org/wikipedia/en/0/0e/The_Legend_of_Zelda_Twilight_Princess_Game_Cover.jpg" width="160" alt="zeldaret/tp"></a></td><td><a href="https://github.com/zeldaret/tp"><b>tp</b></a><br><sub>zeldaret</sub></td><td>ゼルダの伝説 トワイライトプリンセスを C++ へ逆コンパイル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/0/0e/The_Legend_of_Zelda_Twilight_Princess_Game_Cover.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/zeldaret/tww"><img src="https://upload.wikimedia.org/wikipedia/en/7/79/The_Legend_of_Zelda_The_Wind_Waker.jpg" width="160" alt="zeldaret/tww"></a></td><td><a href="https://github.com/zeldaret/tww"><b>tww</b></a><br><sub>zeldaret</sub></td><td>ゼルダの伝説 風のタクトを C へ逆コンパイル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/7/79/The_Legend_of_Zelda_The_Wind_Waker.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/projectPiki/pikmin2"><img src="https://upload.wikimedia.org/wikipedia/en/3/38/Pikmin_2_Case.jpg" width="160" alt="projectPiki/pikmin2"></a></td><td><a href="https://github.com/projectPiki/pikmin2"><b>pikmin2</b></a><br><sub>projectPiki</sub></td><td>ピクミン 2 を C++ へ逆コンパイル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/3/38/Pikmin_2_Case.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/doldecomp/sms"><img src="https://upload.wikimedia.org/wikipedia/en/0/05/Super_Mario_Sunshine_Box_Art.png" width="160" alt="doldecomp/sms"></a></td><td><a href="https://github.com/doldecomp/sms"><b>sms</b></a><br><sub>doldecomp</sub></td><td>スーパーマリオサンシャインを C++ へ逆コンパイル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/0/05/Super_Mario_Sunshine_Box_Art.png">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/projectPiki/pikmin"><b>pikmin</b></a><br><sub>projectPiki</sub></td><td>ゲームキューブ版『ピクミン』のマッチング逆コンパイル。CC0-1.0。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/doldecomp/ttyd"><b>ttyd</b></a><br><sub>doldecomp</sub></td><td>『ペーパーマリオRPG』（日本版 G8MJ01）の進行中マッチング逆コンパイル。MIT。自分のディスクが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/dev-camo/shadow-decomp"><img src="images/shadow-decomp.png" width="160" alt="dev-camo/shadow-decomp"></a></td><td><a href="https://github.com/dev-camo/shadow-decomp"><b>shadow-decomp</b></a><br><sub>dev-camo</sub></td><td>クローズドソースのゲームキューブゲーム『シャドウ・ザ・ヘッジホッグ』のマッチング逆コンパイル進行中プロジェクト。自分のゲームコピーが必要。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/karamzov123/fzero-gx-decomp"><b>fzero-gx-decomp</b></a><br><sub>karamzov123</sub></td><td>ゲームキューブのレーサー『F-Zero GX』（北米版）のマッチングデコンパイル。元のバイナリをバイト単位で再現</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/octavioCuatrochio/nfsu2-gcpc"><img src="https://opengraph.githubassets.com/1/octavioCuatrochio/nfsu2-gcpc" width="160" alt="octavioCuatrochio/nfsu2-gcpc"></a></td><td><a href="https://github.com/octavioCuatrochio/nfsu2-gcpc"><b>nfsu2-gcpc</b></a><br><sub>octavioCuatrochio</sub></td><td>『ニード・フォー・スピード アンダーグラウンド2』を関数単位で書き換え、元のPC版の動作と一致させます。ゲームキューブ版のデバッグシンボルで名前と型を取得し、プロキシDLLで元のゲーム内で動作します。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
</table>

#### リメイク / 移植

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td>—</td><td><a href="https://github.com/Trick230/DualizeRecomp"><b>DualizeRecomp</b></a><br><sub>Trick230</sub></td><td>Wii ゲーム『NiGHTS: Journey of Dreams』を静的再コンパイルでネイティブ PC プログラムに</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Producdevity/sms-linux-arm-port"><b>sms-linux-arm-port</b></a><br><sub>Producdevity</sub></td><td>公開されている逆コンパイルを使って、Linux ARM の携帯機（PortMaster など）でゲームキューブの『スーパーマリオサンシャイン』をネイティブに遊ぶ。自分のディスクイメージが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/Hero88go/melee-unlocked"><img src="images/melee-unlocked-card.png" width="160" alt="Hero88go/melee-unlocked"></a></td><td><a href="https://github.com/Hero88go/melee-unlocked"><b>melee-unlocked</b></a><br><sub>Hero88go</sub></td><td>Super Smash Bros. Melee のデコンパイルソースからネイティブ Windows ビルドを作り、フレームレートを解除。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Odrannnn/MetroidPrime2Port"><b>MetroidPrime2Port</b></a><br><sub>Odrannnn</sub></td><td>非公開ソースのゲームキューブ版『メトロイドプライム2 エコーズ』をデコンパイルからネイティブ移植したもの。エミュレータなしでPCやAndroidなどで遊べます。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Odrannnn/MetroidPrimePort"><b>MetroidPrimePort</b></a><br><sub>Odrannnn</sub></td><td>非公開ソースのゲームキューブ版『メトロイドプライム』をマッチングデコンパイルからネイティブ移植。エミュなしで動作し、リマスター版モデルも読み込めます。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

#### アセット抽出・ツール

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/encounter/objdiff"><img src="https://raw.githubusercontent.com/encounter/objdiff/main/assets/screen-symbols.png" width="160" alt="encounter/objdiff"></a></td><td><a href="https://github.com/encounter/objdiff"><b>objdiff</b></a><br><sub>encounter</sub></td><td>逆コンパイルした関数のどこが違うか一目で分かる</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/encounter/decomp-toolkit"><img src="https://opengraph.githubassets.com/1/encounter/decomp-toolkit" width="160" alt="encounter/decomp-toolkit"></a></td><td><a href="https://github.com/encounter/decomp-toolkit"><b>decomp-toolkit</b></a><br><sub>encounter</sub></td><td>多くの GameCube・Wii 逆コンパイルを支えるツールキット</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
</table>

### Wii

#### 逆コンパイル / 再コンパイル

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/zeldaret/ss"><img src="https://upload.wikimedia.org/wikipedia/en/9/99/Legend_of_Zelda_Skyward_Sword_boxart.png" width="160" alt="zeldaret/ss"></a></td><td><a href="https://github.com/zeldaret/ss"><b>ss</b></a><br><sub>zeldaret</sub></td><td>ゼルダの伝説 スカイウォードソードを C へ逆コンパイル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/9/99/Legend_of_Zelda_Skyward_Sword_boxart.png">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/DarkRTA/rb3"><img src="https://upload.wikimedia.org/wikipedia/en/3/3b/Rock_Band_3_Game_Cover.jpg" width="160" alt="DarkRTA/rb3"></a></td><td><a href="https://github.com/DarkRTA/rb3"><b>rb3</b></a><br><sub>DarkRTA</sub></td><td>ロックバンド 3（Wii）を C++ へ逆コンパイル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/3/3b/Rock_Band_3_Game_Cover.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/VoltTMC/SonicColorsRecomp"><b>SonicColorsRecomp</b></a><br><sub>VoltTMC</sub></td><td>クローズドソースの Wii ゲーム『ソニック カラーズ』を静的リコンパイルして PC ネイティブで動かせるようにしたもの。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/Cenzo239/radiant-dawn-decomp"><img src="https://opengraph.githubassets.com/1/Cenzo239/radiant-dawn-decomp" width="160" alt="Cenzo239/radiant-dawn-decomp"></a></td><td><a href="https://github.com/Cenzo239/radiant-dawn-decomp"><b>radiant-dawn-decomp</b></a><br><sub>Cenzo239</sub></td><td>クローズドソースWiiゲーム『ファイアーエムブレム 暁の女神』のリテールROMからバイト単位で元のソースコードを再構築するマッチング逆コンパイルプロジェクト。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/frootloops-1/SlopSportsResort"><b>SlopSportsResort</b></a><br><sub>frootloops-1</sub></td><td>クローズドソースの『Wii Sports Resort』をAI支援で逆コンパイルし、コードを再構築しようとするプロジェクト。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/lemiur/shsm-decomp"><img src="https://opengraph.githubassets.com/1/lemiur/shsm-decomp" width="160" alt="lemiur/shsm-decomp"></a></td><td><a href="https://github.com/lemiur/shsm-decomp"><b>shsm-decomp</b></a><br><sub>lemiur</sub></td><td>Wii のホラーゲーム『サイレントヒル シャッタードメモリーズ』のマッチング逆コンパイル。元のコンパイラが同じコードを出力する。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/persecom/fe10-decomp"><b>fe10-decomp</b></a><br><sub>persecom</sub></td><td>クローズドソースの Wii ゲーム『ファイアーエムブレム 暁の女神』を、自分のダンプからバイト単位で一致するソースに戻すデコンパイル。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/snailspeed3/mkw"><b>mkw</b></a><br><sub>snailspeed3</sub></td><td>『マリオカートWii』（PAL RMCP01）の進行中マッチング逆コンパイル。旧リポジトリは riidefi/mkw。CC0-1.0。自分のディスクが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

#### リメイク / 移植

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td>—</td><td><a href="https://github.com/RivierGrullon/kirby-epic-yarn-recomp"><b>kirby-epic-yarn-recomp</b></a><br><sub>RivierGrullon</sub></td><td>Wiiの『毛糸のカービィ』を静的リコンパイルでネイティブLinuxプログラムにする試作。Vulkan使用。自分のディスクイメージを用意。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/arelkair/wiiparty-recomp"><img src="images/wiiparty-og.png" width="160" alt="arelkair/wiiparty-recomp"></a></td><td><a href="https://github.com/arelkair/wiiparty-recomp"><b>wiiparty-recomp</b></a><br><sub>arelkair</sub></td><td>クローズドソースの Wii Party を事前にコードを翻訳してネイティブ PC プログラムにし、自分のディスクで高解像度のボードゲームやミニゲームを遊べるようにする。</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/darkuni/resident-evil-darkside-chronicles-recomp"><b>resident-evil-darkside-chronicles-recomp</b></a><br><sub>darkuni</sub></td><td>クローズドソースのWiiゲーム『バイオハザード ダークサイド・クロニクルズ』を静的リコンパイルでネイティブWindows/Linux版に。現在プレイ可能。ディスクイメージは自分で用意。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/josiahg2502-glitch/BrawlRecompiled"><b>BrawlRecompiled</b></a><br><sub>josiahg2502-glitch</sub></td><td>2008年のWiiゲーム『大乱闘スマッシュブラザーズX』のPowerPCコードを事前翻訳して、4K・高フレームレート・MOD対応のネイティブPC版にした。自分のディスクが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

### ニンテンドーDS

#### 逆コンパイル / 再コンパイル

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/pret/pokeheartgold"><img src="https://upload.wikimedia.org/wikipedia/en/c/cb/PokemonHGSSBox.jpg" width="160" alt="pret/pokeheartgold"></a></td><td><a href="https://github.com/pret/pokeheartgold"><b>pokeheartgold</b></a><br><sub>pret</sub></td><td>ポケモン ハートゴールド・ソウルシルバーを C へ逆コンパイル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/c/cb/PokemonHGSSBox.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/pret/pokeplatinum"><img src="https://github.com/user-attachments/assets/157f7c15-4684-48e9-aacb-eefefbcffcec" width="160" alt="pret/pokeplatinum"></a></td><td><a href="https://github.com/pret/pokeplatinum"><b>pokeplatinum</b></a><br><sub>pret</sub></td><td>ポケモン プラチナの C ソース</td><td>いいえ</td><td><sub>メンテナー投稿</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/pret/pokediamond"><b>pokediamond</b></a><br><sub>pret</sub></td><td>『ポケットモンスター ダイヤモンド・パール』（北米版）の進行中マッチング逆コンパイル。自分の ROM が必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/tangosdev/sm64ds-decomp"><img src="images/sm64ds-decomp-card.png" width="160" alt="tangosdev/sm64ds-decomp"></a></td><td><a href="https://github.com/tangosdev/sm64ds-decomp"><b>sm64ds-decomp</b></a><br><sub>tangosdev</sub></td><td>『スーパーマリオ64 DS』をゼロからバイト単位で一致させる逆コンパイルプロジェクト。元のDS版を読みやすいC/C++ソースに復元。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/zeldaret/ph"><img src="https://upload.wikimedia.org/wikipedia/en/5/5e/The_Legend_of_Zelda_Phantom_Hourglass_Game_Cover.jpg" width="160" alt="zeldaret/ph"></a></td><td><a href="https://github.com/zeldaret/ph"><b>ph</b></a><br><sub>zeldaret</sub></td><td>ゼルダの伝説 夢幻の砂時計を C へ逆コンパイル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/5/5e/The_Legend_of_Zelda_Phantom_Hourglass_Game_Cover.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/zeldaret/st"><b>st</b></a><br><sub>zeldaret</sub></td><td>ニンテンドーDS『ゼルダの伝説 大地の汽笛』の進行中デコンパイル。CC0-1.0。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/DQIX/dqix-decomp"><img src="images/dqix-decomp-og.png" width="160" alt="DQIX/dqix-decomp"></a></td><td><a href="https://github.com/DQIX/dqix-decomp"><b>dqix-decomp</b></a><br><sub>DQIX</sub></td><td>ニンテンドーDSの『ドラゴンクエストIX』をマッチング逆コンパイルし、元のROMをバイト単位で再現できるC++ソースにしています。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/fuddlesworth/pokebw2"><b>pokebw2</b></a><br><sub>fuddlesworth</sub></td><td>クローズドソースのニンテンドーDSゲーム『ポケットモンスター ブラック2 / ホワイト2』のデコンパイルプロジェクト。ソースを復元して理解と保存を進める。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/nextcode4u/jEnesisDS-Decomp-REA"><b>jEnesisDS-Decomp-REA</b></a><br><sub>nextcode4u</sub></td><td>REAとGhidraを使ったクローズドソースjEnesisDS 0.7.4（ニンテンドーDSのセガジェネシスエミュレータ）の無料オープンソース静的逆コンパイル。バイト単位で一致するROM再ビルド付き。</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/pret/pmd-sky"><b>pmd-sky</b></a><br><sub>pret</sub></td><td>『ポケモン不思議のダンジョン 空の探検隊』の進行中ディスアセンブリ。自分の ROM が必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Pokemon-PC/pokeblack2-pc"><b>pokeblack2-pc</b></a></td><td>クローズドソースの DS ゲーム ポケモン ブラック2 のデコンパイル結果を静的再コンパイルしてネイティブ PC ポートにする。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/jwfeniello/Warioware-D.I.Y.-decomp"><b>Warioware-D.I.Y.-decomp</b></a><br><sub>jwfeniello</sub></td><td>ニンテンドーDS 版 WarioWare: D.I.Y. の初期マッチングデコンパイル。アメリカ版 ROM からソースを再構築。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

#### リメイク / 移植

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/tangosdev/sm64ds-pc-port"><img src="https://opengraph.githubassets.com/1/tangosdev/sm64ds-pc-port" width="160" alt="tangosdev/sm64ds-pc-port"></a></td><td><a href="https://github.com/tangosdev/sm64ds-pc-port"><b>sm64ds-pc-port</b></a><br><sub>tangosdev</sub></td><td>マッチング逆コンパイルに基づくクローズドソーススーパーマリオ64 DSの無料オープンソースネイティブWindowsポート。自分の欧州版ROMが必要。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
</table>

### ニンテンドー3DS

#### 逆コンパイル / 再コンパイル

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td>—</td><td><a href="https://github.com/zeldaret/oot3d"><b>oot3d</b></a><br><sub>zeldaret</sub></td><td>『ゼルダの伝説 時のオカリナ 3D』（北米版）の進行中デコンパイル。CC0-1.0。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Tsukimi-Labs/Solstice"><b>Solstice</b></a><br><sub>Tsukimi-Labs</sub></td><td>クローズドソースの3DSゲーム『ポケットモンスター ウルトラサン/ウルトラムーン』のマッチングデコンパイル。元のarmccコンパイラでゲームのバイトに戻るC++ソース。ゲームファイルなし。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

#### リメイク / 移植

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td>—</td><td><a href="https://github.com/spacestate1/albw-native"><b>albw-native</b></a><br><sub>spacestate1</sub></td><td>任天堂3DSのゲーム『ゼルダの伝説 神々のトライフォース2』を、逆コンパイルしたソースコードを使ってLinux・Windows・Androidで直接動くプログラムに変える。自分の復号済みゲームファイルが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Okxmir/chibi-robo-zip-lash-recompiled"><b>chibi-robo-zip-lash-recompiled</b></a><br><sub>Okxmir</sub></td><td>3DS のゲーム『ちびロボ！ジップラッシュ』を自分のカートリッジイメージで Windows や Linux 上でネイティブに動かす。コードは事前に翻訳済み。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/Okxmir/super-mario-3d-land-recompiled"><img src="images/Okxmir-super-mario-3d-land-recompiled-og.png" width="160" alt="Okxmir/super-mario-3d-land-recompiled"></a></td><td><a href="https://github.com/Okxmir/super-mario-3d-land-recompiled"><b>super-mario-3d-land-recompiled</b></a><br><sub>Okxmir</sub></td><td>3DSの『スーパーマリオ3Dランド』のコードを翻訳して、エミュレーターなしでWindowsとLinuxで動くようにしたプロジェクト。自分のROMが必要です。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
</table>

#### アセット抽出・ツール

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/3DSGuy/Project_CTR"><img src="https://opengraph.githubassets.com/1/3DSGuy/Project_CTR" width="160" alt="3DSGuy/Project_CTR"></a></td><td><a href="https://github.com/3DSGuy/Project_CTR"><b>Project_CTR</b></a><br><sub>3DSGuy</sub></td><td>3DS のファイル形式を作成・解析（ctrtool / makerom）</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
</table>

### PlayStation

#### 逆コンパイル / 再コンパイル

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/Xeeynamo/sotn-decomp"><img src="https://github.com/user-attachments/assets/fff7ddb2-736f-4e7d-b0ee-3c1151649773" width="160" alt="Xeeynamo/sotn-decomp"></a></td><td><a href="https://github.com/Xeeynamo/sotn-decomp"><b>sotn-decomp</b></a><br><sub>Xeeynamo</sub></td><td>悪魔城ドラキュラX 月下の夜想曲を C へ逆コンパイル</td><td>いいえ</td><td><sub>メンテナー投稿</sub></td></tr>
<tr><td><a href="https://github.com/SlickAmogus/silent-hill-decomp"><img src="images/silent-hill-decomp-card.png" width="160" alt="SlickAmogus/silent-hill-decomp"></a></td><td><a href="https://github.com/SlickAmogus/silent-hill-decomp"><b>silent-hill-decomp</b></a><br><sub>SlickAmogus</sub></td><td>オリジナルの『サイレントヒル1』（PS1版）を逆コンパイルして作った、現代のPCで遊べるオープンソース移植版。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/Legend-of-Dragoon-Modding/Severed-Chains"><img src="https://opengraph.githubassets.com/10bd7d8cef87660d7a82830694e937426745d56724ce5b1fe0ed98ad756d1dd2/Legend-of-Dragoon-Modding/Severed-Chains" width="160" alt="Legend-of-Dragoon-Modding/Severed-Chains"></a></td><td><a href="https://github.com/Legend-of-Dragoon-Modding/Severed-Chains"><b>Severed-Chains</b></a><br><sub>Legend-of-Dragoon-Modding</sub></td><td>クラシックな PS1 RPG『レジェンド・オブ・ドラグーン』を読みやすい Java に完全逆コンパイル。PC でネイティブに動き、バグ修正と Mod 対応</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/Tokatta007/OpenTM2"><img src="https://opengraph.githubassets.com/1/Tokatta007/OpenTM2" width="160" alt="Tokatta007/OpenTM2"></a></td><td><a href="https://github.com/Tokatta007/OpenTM2"><b>OpenTM2</b></a><br><sub>Tokatta007</sub></td><td>1996年のPlayStationゲーム『Twisted Metal 2』を、元のコードを翻訳してWindowsでネイティブに動く無料PC版にしたもの。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/TekRantGaming/muppet-racemania-recompiled"><b>muppet-racemania-recompiled</b></a><br><sub>TekRantGaming</sub></td><td>クローズドソースの『Muppet RaceMania』（PlayStation）を静的再コンパイルして作った PC ネイティブ版。16:9 と 60fps 対応。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/raulcorreia7/bof3-decomp"><img src="images/bof3-decomp.png" width="160" alt="raulcorreia7/bof3-decomp"></a></td><td><a href="https://github.com/raulcorreia7/bof3-decomp"><b>bof3-decomp</b></a><br><sub>raulcorreia7</sub></td><td>クローズドソースのプレイステーションゲーム『ブレス オブ ファイアIII』（北米版）のマッチング逆コンパイル。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/cdlewis/snowboardkidsplus-decomp">プレビューを表示できません · 元のプロジェクトへ</a></td><td><a href="https://github.com/cdlewis/snowboardkidsplus-decomp"><b>snowboardkidsplus-decomp</b></a><br><sub>cdlewis</sub></td><td>クローズドソースのプレイステーションゲーム『スノーボードキッズプラス』のマッチング逆コンパイル。</td><td>いいえ</td><td><sub><a href="https://github.com/cdlewis/snowboardkidsplus-decomp">リポジトリカード</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/TheSaltsmith69/chronocross_decomp"><b>chronocross_decomp</b></a><br><sub>TheSaltsmith69</sub></td><td>クローズドソースのPS1ゲーム「クロノ・クロス」（USA版）のバイト単位マッチング逆コンパイル進行中。メインEXEはすでに同一に再構築可能。自分のディスクが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/shdecompilations/silent-hill-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/9/96/Silent_Hill_video_game_cover.png" width="160" alt="shdecompilations/silent-hill-decomp"></a></td><td><a href="https://github.com/shdecompilations/silent-hill-decomp"><b>silent-hill-decomp</b></a><br><sub>shdecompilations</sub></td><td>サイレントヒル（PS1）を C へ逆コンパイル中</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/9/96/Silent_Hill_video_game_cover.png">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/jamescoward/ff8-decomp"><b>ff8-decomp</b></a><br><sub>jamescoward</sub></td><td>クラシックな PS1 ゲーム『ファイナルファンタジー VIII』のコードをゼロから書き直すオープンソースの逆アセンブル／デコンパイルプロジェクト。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/gage-marshall/psx-bios-decomp"><b>psx-bios-decomp</b></a><br><sub>gage-marshall</sub></td><td>オリジナルの PlayStation BIOS の全バージョンをゼロからデコンパイルし、コンパイル結果が元のバイト列と完全に一致するように再構築したプロジェクト。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

#### リメイク / 移植

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td>—</td><td><a href="https://github.com/AndrewAltimit/legend-of-legaia-re"><b>legend-of-legaia-re</b></a><br><sub>AndrewAltimit</sub></td><td>Ghidra で逆解析したフォーマットとロジックに基づき、1999年のクローズドソース PS1 ゲーム『レジェンド・オブ・レガイア』を Rust でゼロから再実装したプロジェクト。自分のディスクイメージが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/sal063/AC3-decomp"><img src="https://opengraph.githubassets.com/1/sal063/AC3-decomp" width="160" alt="sal063/AC3-decomp"></a></td><td><a href="https://github.com/sal063/AC3-decomp"><b>AC3-decomp</b></a><br><sub>sal063</sub></td><td>PS1 のフライトコンバットゲーム『エースコンバット 3 エレクトロスフィア』を C++ と Vulkan でネイティブ Windows 向けに書き直したもの。元のディスクをより高解像度で遊べる。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/carlhako/puchicarat-recomp"><b>puchicarat-recomp</b></a><br><sub>carlhako</sub></td><td>クローズドソースのPSXパズルゲーム『プチカラット』を静的リコンパイルでネイティブLinux版に。MIPS→CリコンパイラとPSXハードウェアランタイム付き。ゲームデータなし。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

### PlayStation 2

#### 逆コンパイル / 再コンパイル

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/ran-j/PS2Recomp"><img src="https://opengraph.githubassets.com/1/ran-j/PS2Recomp" width="160" alt="ran-j/PS2Recomp"></a></td><td><a href="https://github.com/ran-j/PS2Recomp"><b>PS2Recomp</b></a><br><sub>ran-j</sub></td><td>PS2 ゲームをネイティブ PC 実行ファイルへ再コンパイル</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/Destinity13/TimeSplitters-2-Native-Linux-Recomp"><img src="images/ts2-ps2-recomp-og.png" width="160" alt="Destinity13/TimeSplitters-2-Native-Linux-Recomp"></a></td><td><a href="https://github.com/Destinity13/TimeSplitters-2-Native-Linux-Recomp"><b>TimeSplitters-2-Native-Linux-Recomp</b></a><br><sub>Destinity13</sub></td><td>オリジナルの PlayStation 2『TimeSplitters 2』を、自分のディスクを使って Linux と Steam Deck で 60fps・本物のワイドスクリーンで動くネイティブゲームに変える。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/batinium/gta-stories-recompiled"><img src="https://raw.githubusercontent.com/batinium/gta-stories-recompiled/main/docs/media/hero_portland_sunset.jpg" width="160" alt="batinium/gta-stories-recompiled"></a></td><td><a href="https://github.com/batinium/gta-stories-recompiled"><b>gta-stories-recompiled</b></a><br><sub>batinium</sub></td><td>クローズドソースのPS2ゲーム「GTA Liberty City Stories」と「Vice City Stories」をPCとAndroidへ静的再コンパイル。両都市を一つの世界に結合し、モッドローダー付き。自分のディスクが必要。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Yaz-Myst/ZOE-Recompiled"><b>ZOE-Recompiled</b></a><br><sub>Yaz-Myst</sub></td><td>クローズドソースの『ゾーン・オブ・エンダーズ』（PS2）を静的再コンパイルして Windows でネイティブに動くようにしたもの。自分のディスクが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/TheRealestNwah/sotc-decomp"><img src="images/sotc-decomp-card.png" width="160" alt="TheRealestNwah/sotc-decomp"></a></td><td><a href="https://github.com/TheRealestNwah/sotc-decomp"><b>sotc-decomp</b></a><br><sub>TheRealestNwah</sub></td><td>『ワンダと巨像』（PS2版）のマッチング逆コンパイル。オリジナルのゲームコードを復元し、ネイティブPC移植を目指す。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/C-GBL/P3FES-Decompilation">プレビューを表示できません · 元のプロジェクトへ</a></td><td><a href="https://github.com/C-GBL/P3FES-Decompilation"><b>P3FES-Decompilation</b></a><br><sub>C-GBL</sub></td><td>クローズドソースの『ペルソナ3 FES』（PS2）を静的再コンパイルして C++ にし、Windows でネイティブに動くようにしたもの。自分のコピーが必要。</td><td>いいえ</td><td><sub><a href="https://github.com/C-GBL/P3FES-Decompilation">プロジェクト README</a></sub></td></tr>
<tr><td><a href="https://github.com/TekRantGaming/cartoon-network-racing-recompiled"><img src="https://raw.githubusercontent.com/TekRantGaming/cartoon-network-racing-recompiled/main/docs/images/header.jpg" width="160" alt="TekRantGaming/cartoon-network-racing-recompiled"></a></td><td><a href="https://github.com/TekRantGaming/cartoon-network-racing-recompiled"><b>cartoon-network-racing-recompiled</b></a><br><sub>TekRantGaming</sub></td><td>クローズドソースの『Cartoon Network Racing』（PS2）を静的再コンパイルして作った PC ネイティブ版。ワイドスクリーンと高フレームレート対応。自分のディスクが必要。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/WeAreTommyBruh/Legaia2-Decomp"><img src="https://raw.githubusercontent.com/WeAreTommyBruh/Legaia2-Decomp/main/logo.png" width="160" alt="WeAreTommyBruh/Legaia2-Decomp"></a></td><td><a href="https://github.com/WeAreTommyBruh/Legaia2-Decomp"><b>Legaia2-Decomp</b></a><br><sub>WeAreTommyBruh</sub></td><td>クローズドソースの PlayStation 2 ゲーム『Legaia 2: Duel Saga』を可読な C にデコンパイルし、元の実行ファイルをバイト単位で一致させて再構築することを目指すプロジェクト。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Voicedrew11/sta-decomp"><b>sta-decomp</b></a></td><td>FromSoftware のクローズドソース PS2 ゲーム Shadow Tower Abyss のマッチング・デコンパイル。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/andrewnakas/thug-decomp"><b>thug-decomp</b></a><br><sub>andrewnakas</sub></td><td>PlayStation 2のゲーム『トニー・ホークス アンダーグラウンド』のマッチングデコンパイル。元のC++ソースを関数ごとに復元し、小売版とバイト単位で一致する。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/zanettevini/ProtectorOfEarth-Recomp"><img src="images/protector-title.png" width="160" alt="zanettevini/ProtectorOfEarth-Recomp"></a></td><td><a href="https://github.com/zanettevini/ProtectorOfEarth-Recomp"><b>ProtectorOfEarth-Recomp</b></a><br><sub>zanettevini</sub></td><td>クローズドソースの PS2 ゲーム『Ben 10: Protector of Earth』を静的リコンパイルして PC ネイティブで動かすプロジェクト。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/KushagraSingh78/MotorStormAEPS2Recomp"><b>MotorStormAEPS2Recomp</b></a><br><sub>KushagraSingh78</sub></td><td>PlayStation 2 版 MotorStorm: Arctic Edge をネイティブ Windows プログラムに静的再コンパイル。現代的なグラフィックスと高フレームレートに対応。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/open-goal/jak-project"><img src="https://raw.githubusercontent.com/open-goal/jak-project/master/docs/img/promosmall1.png" width="160" alt="open-goal/jak-project"></a></td><td><a href="https://github.com/open-goal/jak-project"><b>jak-project</b></a><br><sub>open-goal</sub></td><td>ジャック×ダクスターを PC でネイティブに（ディスクは各自）</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/OpenRAC/rac1-decomp"><img src="https://opengraph.githubassets.com/1/OpenRAC/rac1-decomp" width="160" alt="OpenRAC/rac1-decomp"></a></td><td><a href="https://github.com/OpenRAC/rac1-decomp"><b>rac1-decomp</b></a><br><sub>OpenRAC</sub></td><td>オリジナルPS2『ラチェット＆クランク』のマッチングデコンパイル：小売版実行ファイルをバイト単位で再現するC/C++ソース。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/OpenRAC/rac5-sm-decomp"><b>rac5-sm-decomp</b></a><br><sub>OpenRAC</sub></td><td>PS2 ゲーム『ラチェット＆クランク サイズ・マターズ』のマッチング逆コンパイル。元のバイナリを生成できる可読 C コードの復元を目指す。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

<details>
<summary>このカテゴリをすべて表示 (+8)</summary>

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td>—</td><td><a href="https://github.com/Megami-Decomps/smt3-decomp"><b>smt3-decomp</b></a><br><sub>Megami-Decomps</sub></td><td>PS2 RPG『真・女神転生III NOCTURNE』のマッチング逆コンパイルプロジェクト。元に近い C コードの復元を行う。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/OpenRAC/rac2-decomp"><b>rac2-decomp</b></a><br><sub>OpenRAC</sub></td><td>クローズドソースの PlayStation 2 ゲーム『Ratchet &amp; Clank: Going Commando』（USA v1.01）のバイト単位一致再構築ツールとマッチングデコンパイル研究。ゲームアセットなし。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/Megami-Decomps/raidou-decomp"><img src="https://opengraph.githubassets.com/1/Megami-Decomps/raidou-decomp" width="160" alt="Megami-Decomps/raidou-decomp"></a></td><td><a href="https://github.com/Megami-Decomps/raidou-decomp"><b>raidou-decomp</b></a><br><sub>Megami-Decomps</sub></td><td>『真・女神転生 デビルサマナー 葛葉ライドウ』1と2（PS2）の閉ソースを、元のバイナリと完全一致するCコードに再構築するマッチング逆コンパイル。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/gekoii/grandia_xtreme"><img src="images/grandia-xtreme-og.png" width="160" alt="gekoii/grandia_xtreme"></a></td><td><a href="https://github.com/gekoii/grandia_xtreme"><b>grandia_xtreme</b></a><br><sub>gekoii</sub></td><td>非公開ソースのPS2ゲーム『グランディア エクストリーム』をゼロから逆コンパイルし、ほぼ全体をCで復元。Windowsネイティブ移植も付属。自分のディスクを用意。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/willzmkv/gta-vcs-recomp"><b>gta-vcs-recomp</b></a><br><sub>willzmkv</sub></td><td>グランド・セフト・オート・バイスシティ・ストーリーズ（元PS2ゲーム）の強化版ネイティブPCポート。静的再コンパイルの上に、より詳細な都市、MOD対応、改良されたランチャーを追加。自分のディスクが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ManoloEightBits/whirl-tour-ps2-decomp"><b>whirl-tour-ps2-decomp</b></a><br><sub>ManoloEightBits</sub></td><td>PS2 ゲーム『Whirl Tour』のバイナリを読みやすい C++ ソースに戻す初期段階の趣味プロジェクト。自分のディスクを用意してください。ゲームファイルは含まれていません。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/verdite-project/sta-decomp"><b>sta-decomp</b></a><br><sub>verdite-project</sub></td><td>クローズドソースの PS2 ゲーム Shadow Tower Abyss（FromSoftware、2003）のマッチング逆コンパイル。カバー部分は元の ROM とバイト単位で一致する。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Megami-Decomps/p3fes-decomp"><b>p3fes-decomp</b></a><br><sub>Megami-Decomps</sub></td><td>PlayStation 2 版ペルソナ3 FES のマッチングデコンパイル。ゲームの C ソースを復元し、リテールバイナリと一致させる。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

</details>


#### リメイク / 移植

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td>—</td><td><a href="https://github.com/AsobiCodes/rac-rs"><b>rac-rs</b></a><br><sub>AsobiCodes</sub></td><td>2002年のPS2ゲーム『ラチェット＆クランク』のコードを事前に翻訳して、エミュレーターなしで動くネイティブPC版にした。自分のディスクが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/thiagordsfx/urban-reign-recomp"><img src="images/urban-reign-recomp-card.png" width="160" alt="thiagordsfx/urban-reign-recomp"></a></td><td><a href="https://github.com/thiagordsfx/urban-reign-recomp"><b>urban-reign-recomp</b></a><br><sub>thiagordsfx</sub></td><td>PS2の格闘ゲーム『Urban Reign』を静的リコンパイルしてネイティブPC移植版に。60FPS・高解像度・HDテクスチャ対応。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/ptfpinho23/rule-of-rose-recomp"><img src="https://opengraph.githubassets.com/1/ptfpinho23/rule-of-rose-recomp" width="160" alt="ptfpinho23/rule-of-rose-recomp"></a></td><td><a href="https://github.com/ptfpinho23/rule-of-rose-recomp"><b>rule-of-rose-recomp</b></a><br><sub>ptfpinho23</sub></td><td>カルト的PS2サバイバルホラー『ルール・オブ・ローズ』の元のバイナリを静的再コンパイルしてネイティブPC版にした無料オープンソースプロジェクト。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/TheBozos/VP2S_Recomp"><img src="images/vp2s-recomp.png" width="160" alt="TheBozos/VP2S_Recomp"></a></td><td><a href="https://github.com/TheBozos/VP2S_Recomp"><b>VP2S_Recomp</b></a><br><sub>TheBozos</sub></td><td>クローズドソースのプレイステーション2ゲーム『ヴァルキリープロファイル2 シルメリア』を静的再コンパイルでネイティブPC移植。自分のディスクが必要、ゲームファイルは含まず。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Renzo-MGRR/Tenkaichi3Decomp"><b>Tenkaichi3Decomp</b></a><br><sub>Renzo-MGRR</sub></td><td>既存の逆コンパイル成果を基に、クローズドソースの『ドラゴンボールZ 武道会3』をPS3に移植したプロジェクト。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/TheBozos/ChampionsOfNorrath_Recomp"><b>ChampionsOfNorrath_Recomp</b></a><br><sub>TheBozos</sub></td><td>PS2 アクション RPG『Champions of Norrath』を静的再コンパイルして PC でネイティブに動かせるコードにする（自分のディスクが必要）。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Ptraaah/godhand-recompiled-android"><b>godhand-recompiled-android</b></a><br><sub>Ptraaah</sub></td><td>PS2 のベルトスクロールアクション『God Hand』を静的再コンパイルして Android スマホでネイティブに動かせる無料プロジェクト（自分のコピーが必要）。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Wifly413/ape-escape-3-recomp"><b>ape-escape-3-recomp</b></a><br><sub>Wifly413</sub></td><td>クローズドソースのPS2ゲーム『サルゲッチュ3』（PAL版）を静的リコンパイルでネイティブPCランチャーに。エミュレータ不要、ディスクイメージは自分で用意。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Krilliac/OmegaStrain-Reimplementation"><b>OmegaStrain-Reimplementation</b></a><br><sub>Krilliac</sub></td><td>PS2 ゲーム『サイフォンフィルター：オメガストレイン』のクリーンルーム純ネイティブ再実装研究。PCSX2 を動作の参考にし、自分の正規ゲームデータが必要。オリジナルのコードやアセットは含まれない。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/gothamor/gta-vcs-recomp"><b>gta-vcs-recomp</b></a><br><sub>gothamor</sub></td><td>元の PS2 ゲーム『グランド・セフト・オート：バイスシティ・ストーリーズ』の実行ファイルを再コンパイルして、ネイティブの Windows / Linux 版を作ります。ディスクイメージは自分で用意。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Mikompilation/ReiPan"><b>ReiPan</b></a><br><sub>Mikompilation</sub></td><td>AIを使ってゼロから書き直した『零〜紅い蝶〜』（PS2、海外名 Fatal Frame III）のPC移植版。自分の欧州版ディスクが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Mikompilation/MioPan"><b>MioPan</b></a><br><sub>Mikompilation</sub></td><td>プロトタイプから関数ごとにAIを使ってコードを再構築した『零〜紅い蝶〜』（PS2）の初期ネイティブPC移植。自分の欧州版ディスクが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

### Xbox / Xbox 360

#### 逆コンパイル / 再コンパイル

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/FoxWorkshop/ShadowRecomp"><img src="images/shadow-recomp-cover.jpg" width="160" alt="FoxWorkshop/ShadowRecomp"></a></td><td><a href="https://github.com/FoxWorkshop/ShadowRecomp"><b>ShadowRecomp</b></a><br><sub>FoxWorkshop</sub></td><td>2005年のXbox版『シャドウ・ザ・ヘッジホッグ』のコードを静的再コンパイルして、現代のWindows/Linuxでネイティブに動くPCポート。自分のゲームファイルが必要。</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RenanQueiroz/mcla-recomp"><b>mcla-recomp</b></a><br><sub>RenanQueiroz</sub></td><td>静的再コンパイルで Xbox 360 の『ミッドナイトクラブ：ロサンゼルス』コンプリートエディションを、PC（と PS5）で直接動くネイティブ版にする。自分のディスクイメージからビルドします。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/cdetv/conker-live-recompiled"><img src="https://raw.githubusercontent.com/cdetv/conker-live-recompiled/main/images/logo.png" width="160" alt="cdetv/conker-live-recompiled"></a></td><td><a href="https://github.com/cdetv/conker-live-recompiled"><b>conker-live-recompiled</b></a><br><sub>cdetv</sub></td><td>クローズドソースの『コンカー：ライブ＆リローデッド』（初代 Xbox）を静的再コンパイルして、Windows でネイティブに動くようにしたもの。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/comoria08/defjam_recomp"><b>defjam_recomp</b></a><br><sub>comoria08</sub></td><td>静的再コンパイルで初代 Xbox の『Def Jam: Fight for NY』を、Windows で直接動くネイティブ版にする。自分のディスクからビルドします。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/NextrixVFX/Hydro-Recomp"><b>Hydro-Recomp</b></a><br><sub>NextrixVFX</sub></td><td>Xbox 360 のボートレースゲーム『Hydro Thunder Hurricane』の進行中マッチング逆コンパイル（C++ で記述）。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Tacitts/Peggle2Recomp"><b>Peggle2Recomp</b></a></td><td>クローズドソースの Xbox 360 版 Peggle 2 を静的再コンパイルして Windows でネイティブに動くプログラムにする。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ShawnGengar/islands-of-wakfu-recomp"><b>islands-of-wakfu-recomp</b></a></td><td>クローズドソースの Xbox 360 ゲーム Islands of Wakfu を静的再コンパイルして Vulkan 付きのネイティブ PC プログラムにする。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/hedge-dev/XenonRecomp"><img src="https://opengraph.githubassets.com/1/hedge-dev/XenonRecomp" width="160" alt="hedge-dev/XenonRecomp"></a></td><td><a href="https://github.com/hedge-dev/XenonRecomp"><b>XenonRecomp</b></a><br><sub>hedge-dev</sub></td><td>Xbox 360 ゲームをネイティブ C++ へ再コンパイル</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/jkoehler11/stargate-alliance-decomp"><b>stargate-alliance-decomp</b></a><br><sub>jkoehler11</sub></td><td>クローズドソースの 2005 年 Xbox プロトタイプ『Stargate SG-1: The Alliance』のデコンパイル。UnrealScript、ネイティブシンボルマップ、起動可能な再構築を含む。ゲームデータなし。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/phobos665/split2-recomp"><img src="images/ts2-xbox-recomp-og.png" width="160" alt="phobos665/split2-recomp"></a></td><td><a href="https://github.com/phobos665/split2-recomp"><b>split2-recomp</b></a><br><sub>phobos665</sub></td><td>オリジナルの Xbox『TimeSplitters 2』を、自分のディスクから Windows・Mac・Linux 向けのネイティブプログラムに再コンパイルする。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/owmyback/backbreaker-recomp"><b>backbreaker-recomp</b></a><br><sub>owmyback</sub></td><td>クローズドソースのXbox 360ゲーム「Backbreaker」をXenonRecompでネイティブLinuxへ静的再コンパイル。自分のゲームファイルが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/ItsNotRexed/Leonida"><img src="https://opengraph.githubassets.com/e2ed14ff168386c7a825b3a6ca154fb10eace2f651af9d75b51c6f326f5a9646/ItsNotRexed/Leonida" width="160" alt="ItsNotRexed/Leonida"></a></td><td><a href="https://github.com/ItsNotRexed/Leonida"><b>Leonida</b></a><br><sub>ItsNotRexed</sub></td><td>自分の Xbox Series 版『グランド・セフト・オートVI』を Windows 上でネイティブ実行することを目指す早期の静的リコンパイルプロジェクト。ゲームコードはそのまま動き、コンソールのシステムソフトは再実装され、GPUシェーダーは Vulkan 用に翻訳される。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/kirklandsig/halo2-decompiled"><b>halo2-decompiled</b></a><br><sub>kirklandsig</sub></td><td>クローズドソースの初代 Xbox 版『Halo 2』を、小売版実行ファイルとバイト単位で一致する読みやすい C/C++ ソースに復元。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/yassinsolim/aw-recomp"><b>aw-recomp</b></a></td><td>クローズドソースの Xbox 360 版 Call of Duty: Advanced Warfare を静的再コンパイルして Android でネイティブに動くポートにする。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/zonehammer/darksector-recomp"><b>darksector-recomp</b></a></td><td>クローズドソースの Xbox 360 ゲーム Dark Sector の静的再コンパイル。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

<details>
<summary>このカテゴリをすべて表示 (+1)</summary>

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td>—</td><td><a href="https://github.com/pixl27/ProjectReCity"><b>ProjectReCity</b></a></td><td>クローズドソースの Xbox Series 版 Grand Theft Auto VI を静的再コンパイルしてネイティブ Windows プログラムにするプロジェクト。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

</details>


#### リメイク / 移植

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/arcanite24/pinyon-shift"><img src="images/pinyon-shift-og.png" width="160" alt="arcanite24/pinyon-shift"></a></td><td><a href="https://github.com/arcanite24/pinyon-shift"><b>pinyon-shift</b></a><br><sub>arcanite24</sub></td><td>Xbox 360の『Forza Horizon』のコードをあらかじめ翻訳して、Windows・Linux・macOS・Androidでネイティブに遊べる。自分のディスクが必要。</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Shagg88/COGBox"><b>COGBox</b></a><br><sub>Shagg88</sub></td><td>Xbox 360 版『Gears of War 2』『3』『Judgment』を静的再コンパイルして Windows PC でネイティブに動かせる無料オープンソースプロジェクト（自分の正規版が必要）。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/NoRain211/doaxvb-re"><b>doaxvb-re</b></a><br><sub>NoRain211</sub></td><td>Xboxの『Dead or Alive Xtreme Beach Volleyball』を静的再コンパイルでネイティブPC版にしたポート。自分のディスクが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/i2kiselev/fm4-static-recomp"><b>fm4-static-recomp</b></a><br><sub>i2kiselev</sub></td><td>Xbox 360のレーシングゲーム『Forza Motorsport 4』を高フレームレート・DLSS/FSR・最大4K対応のネイティブWindows版にした。自分のディスクが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/santiquiroz/gears-of-war-2-pc-port"><img src="https://opengraph.githubassets.com/1/santiquiroz/gears-of-war-2-pc-port" width="160" alt="santiquiroz/gears-of-war-2-pc-port"></a></td><td><a href="https://github.com/santiquiroz/gears-of-war-2-pc-port"><b>gears-of-war-2-pc-port</b></a><br><sub>santiquiroz</sub></td><td>2008年のXbox 360シューター『Gears of War 2』を静的再コンパイルで非公式ネイティブPC版に。自分の小売版が必要。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/Dipshet/GracemeriaRecomp"><img src="images/gracemeria-recomp-og.png" width="160" alt="Dipshet/GracemeriaRecomp"></a></td><td><a href="https://github.com/Dipshet/GracemeriaRecomp"><b>GracemeriaRecomp</b></a><br><sub>Dipshet</sub></td><td>Xbox 360のフライトゲーム『エースコンバット6』のコードを自動翻訳して、現代のPCで直接動くようにしたプロジェクト。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/ChupathingyCE/chupathingyce"><img src="images/chupathingy-og.png" width="160" alt="ChupathingyCE/chupathingyce"></a></td><td><a href="https://github.com/ChupathingyCE/chupathingyce"><b>chupathingyce</b></a><br><sub>ChupathingyCE</sub></td><td>オリジナルXboxゲーム『Halo: Combat Evolved』をPC、Mac、Linux、Androidなどに移植したクロスプラットフォーム版。自分のディスクイメージが必要。</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td><a href="https://github.com/YuutaTsubasa/Free-Riders-Recompiled"><img src="https://opengraph.githubassets.com/abbf4aa90eccf866346e51dd357ec97f17006d27d33f5c651c4aa3b748603fff/YuutaTsubasa/Free-Riders-Recompiled" width="160" alt="YuutaTsubasa/Free-Riders-Recompiled"></a></td><td><a href="https://github.com/YuutaTsubasa/Free-Riders-Recompiled"><b>Free-Riders-Recompiled</b></a><br><sub>YuutaTsubasa</sub></td><td>Xbox 360の『ソニック・フリーライダーズ』を静的再コンパイルしてWindows・Linux・Androidでネイティブに動くようにした非公式移植。自分のゲームディスクが必要です。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ElKev118/ghostrecon2-recomp"><b>ghostrecon2-recomp</b></a><br><sub>ElKev118</sub></td><td>非公開ソースの初代Xbox版『ゴーストリコン2』を静的リコンパイルしてネイティブWindows移植。Vulkanレンダラーで動作。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/itsbybanshee/wwe2k14-pc"><b>wwe2k14-pc</b></a><br><sub>itsbybanshee</sub></td><td>Xbox 360のレスリングゲーム『WWE 2K14』をランチャー付きのネイティブPC版に。MOD対応、高解像度、現代的な操作。自分のゲームファイルが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Lazaer-YZY/ff13-lr-recomp"><b>ff13-lr-recomp</b></a><br><sub>Lazaer-YZY</sub></td><td>Xbox 360の『ライトニング リターンズ ファイナルファンタジーXIII』を静的リコンパイルしてAndroid arm64でネイティブ実行。Vulkan。自分のコピーを用意。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ElKev118/summitstrike-recomp"><b>summitstrike-recomp</b></a><br><sub>ElKev118</sub></td><td>非公開ソースのXbox拡張『ゴーストリコン2：サミットストライク』を静的リコンパイルしたネイティブWindows移植。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/sp00nznet/saintsrow"><b>saintsrow</b></a><br><sub>sp00nznet</sub></td><td>2006年のクローズドソース Xbox 360 ゲーム『セインツロウ』の PowerPC コードをネイティブ x86-64 C++ に静的再コンパイルし、エミュレータなしで現代の Windows 上で動かすプロジェクト。自分のゲームファイルが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/LomoXSoft/ZoidsAssaultRecomp"><b>ZoidsAssaultRecomp</b></a><br><sub>LomoXSoft</sub></td><td>クローズドソースのXbox 360ゲーム『ゾイドアサルト』をReXGlueで静的リコンパイルしネイティブWindows x64版に。ソースのみ、ディスクは自分で用意。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/Aghostinbloom/otogi2-recomp"><img src="https://opengraph.githubassets.com/1/Aghostinbloom/otogi2-recomp" width="160" alt="Aghostinbloom/otogi2-recomp"></a></td><td><a href="https://github.com/Aghostinbloom/otogi2-recomp"><b>otogi2-recomp</b></a><br><sub>Aghostinbloom</sub></td><td>初代Xboxゲーム『御伽 2：不朽の戦士』のバイナリを静的再コンパイルしてネイティブWindows版にした無料オープンソースプロジェクト（ゲームデータは含まず）。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
</table>

<details>
<summary>このカテゴリをすべて表示 (+6)</summary>

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td>—</td><td><a href="https://github.com/Gl1ch5555/f1-2012-android"><b>f1-2012-android</b></a><br><sub>Gl1ch5555</sub></td><td>非公開ソースのXbox 360レーシングゲーム『F1 2012』を静的再コンパイルでAndroidネイティブアプリにした移植版。自分のダンプを用意。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/hedge-dev/UnleashedRecomp"><img src="https://upload.wikimedia.org/wikipedia/en/a/a0/Sonic_unleashed_boxart.jpg" width="160" alt="hedge-dev/UnleashedRecomp"></a></td><td><a href="https://github.com/hedge-dev/UnleashedRecomp"><b>UnleashedRecomp</b></a><br><sub>hedge-dev</sub></td><td>ソニック ワールドアドベンチャーを PC でネイティブに（製品は各自）</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/a/a0/Sonic_unleashed_boxart.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/MysteriousAeon/rayman3-hd-recompiled"><b>rayman3-hd-recompiled</b></a><br><sub>MysteriousAeon</sub></td><td>クローズドソースの Xbox 360『レイマン3 HD』を静的再コンパイルして Windows でネイティブに動くプログラムにしたもの。自分のゲームパッケージが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/hk21x/pgr2-recomp"><img src="https://raw.githubusercontent.com/hk21x/pgr2-recomp/main/docs/images/pgr2-pc-port.webp" width="160" alt="hk21x/pgr2-recomp"></a></td><td><a href="https://github.com/hk21x/pgr2-recomp"><b>pgr2-recomp</b></a><br><sub>hk21x</sub></td><td>オリジナルXboxの『プロジェクトゴッサムレーシング2』を静的リコンパイルして作ったネイティブPC版。自分のディスクが必要。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/MrPowerUp82/superman_returns_recomp"><b>superman_returns_recomp</b></a><br><sub>MrPowerUp82</sub></td><td>ReXGlue を使ってクローズドソースの Xbox 360 ゲーム『Superman Returns』をネイティブ PC に実験的に静的再コンパイル。ゲームファイルは含まれず自分で用意。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Minuteworld94/Dawn-of-the-dragon-recomp"><b>Dawn-of-the-dragon-recomp</b></a><br><sub>Minuteworld94</sub></td><td>クローズドソースの『スパイロ：ドーン・オブ・ザ・ドラゴン』（Xbox 360）を自分のディスクでWindowsネイティブに</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

</details>


#### アセット抽出・ツール

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/Freminet/ScarlettX"><img src="https://opengraph.githubassets.com/1/Freminet/ScarlettX" width="160" alt="Freminet/ScarlettX"></a></td><td><a href="https://github.com/Freminet/ScarlettX"><b>ScarlettX</b></a><br><sub>Freminet</sub></td><td>XboxのOSを真似することで、Xbox Series X|Sのゲームを普通のWindows PCで動かせる実験的な無料ソフト。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/xemu-project/xemu"><img src="https://user-images.githubusercontent.com/71127352/144098855-dbc7b12a-d715-4102-b45c-faeb46deabde.png" width="160" alt="xemu-project/xemu"></a></td><td><a href="https://github.com/xemu-project/xemu"><b>xemu</b></a><br><sub>xemu-project</sub></td><td>初代 Xbox のゲームを Windows・macOS・Linux で</td><td>いいえ</td><td><sub>メンテナー投稿</sub></td></tr>
</table>

### PC / DOS / PC-98

#### 逆コンパイル / 再コンパイル

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/diasurgical/DevilutionX"><img src="https://github.com/user-attachments/assets/7ac73801-ef7b-4cc1-8442-a191a2a0a1ce" width="160" alt="diasurgical/DevilutionX"></a></td><td><a href="https://github.com/diasurgical/DevilutionX"><b>DevilutionX</b></a><br><sub>diasurgical</sub></td><td>ディアブロを現行 OS で（手持ちの DIABDAT.MPQ を使用）</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/isledecomp/isle"><img src="https://upload.wikimedia.org/wikipedia/en/a/a1/Lego-island.jpg" width="160" alt="isledecomp/isle"></a></td><td><a href="https://github.com/isledecomp/isle"><b>isle</b></a><br><sub>isledecomp</sub></td><td>レゴアイランド（1997）を C++ へ逆コンパイル</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/a/a1/Lego-island.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/isledecomp/isle-portable"><img src="images/isle-portable-cover.jpg" width="160" alt="isledecomp/isle-portable"></a></td><td><a href="https://github.com/isledecomp/isle-portable"><b>isle-portable</b></a><br><sub>isledecomp</sub></td><td>1997年の LEGO Island を逆コンパイルから作った現代的なポータブル版。Windows、Mac、Linux などでネイティブに動きます。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/timboat/demons-souls-recomp"><b>demons-souls-recomp</b></a><br><sub>timboat</sub></td><td>ps3recomp による静的再コンパイルで、クローズドソースの『Demon&#x27;s Souls』（PS3）を Windows でネイティブに動くようにしたもの。自分のディスクイメージが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/ps4star/WhiteRecomp"><img src="https://opengraph.githubassets.com/1/ps4star/WhiteRecomp" width="160" alt="ps4star/WhiteRecomp"></a></td><td><a href="https://github.com/ps4star/WhiteRecomp"><b>WhiteRecomp</b></a><br><sub>ps4star</sub></td><td>自分のSteam版クローズドソースFINAL FANTASY XIIIを静的再コンパイルで現代のWindows/Linuxネイティブプログラムにする無料オープンソースツール。ゲームデータは含まれない。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/dx-ball"><img src="https://raw.githubusercontent.com/N0zoM1z0/dx-ball/main/resources/dxball-title.png" width="160" alt="N0zoM1z0/dx-ball"></a></td><td><a href="https://github.com/N0zoM1z0/dx-ball"><b>dx-ball</b></a><br><sub>N0zoM1z0</sub></td><td>DX-Ball 1.07 を C/C++ で再構築、元の x86 と照合テスト</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/isledecomp/racers"><b>racers</b></a><br><sub>isledecomp</sub></td><td>1999年のクローズドソースPCゲーム『LEGO レーサーズ』を、元の機械語とほぼ一致する読みやすい C++ ソースコードに逆コンパイルしたプロジェクト。再コンパイルしたものはすでにプレイ可能。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/momusdigital/f3_decomp"><img src="https://opengraph.githubassets.com/1/momusdigital/f3_decomp" width="160" alt="momusdigital/f3_decomp"></a></td><td><a href="https://github.com/momusdigital/f3_decomp"><b>f3_decomp</b></a><br><sub>momusdigital</sub></td><td>元のクローズドソースの『Fallout 3』を、公式PC版とまったく同じ機械語になる読みやすいC++ソースコードに戻したもの。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/jaenster/redivivus"><img src="https://opengraph.githubassets.com/ce8ce2c0ac6db493b405cf772277fa6be2875329f6c748cb70fcf73124483364/jaenster/redivivus" width="160" alt="jaenster/redivivus"></a></td><td><a href="https://github.com/jaenster/redivivus"><b>redivivus</b></a><br><sub>jaenster</sub></td><td>クローズドソースのディアブロII 1.14dを関数ごとにビルドして動くC++ソースへ復元</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/LemonHaze420/shenmue"><img src="https://opengraph.githubassets.com/e003de0019a2a07d76e39559d0d599677adcb84551e818dc640f17ddba1d4d30/LemonHaze420/shenmue" width="160" alt="LemonHaze420/shenmue"></a></td><td><a href="https://github.com/LemonHaze420/shenmue"><b>shenmue</b></a><br><sub>LemonHaze420</sub></td><td>完成したデコンパイルに基づき、元々クローズドソースだった『シェンムー I &amp; II』（ドリームキャスト、Xbox、PC版）を C/C++ でゼロから書き直したもの。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/NightSightProductions/DOOM-Recomp"><b>DOOM-Recomp</b></a><br><sub>NightSightProductions</sub></td><td>クローズドソースのDOOM（2016）Windows版を、エミュレータなしでApple Silicon Mac上でネイティブに動くアプリに変換したもの。ゲームのコピーは自分で用意する必要があります。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/almost-drowned-rat/Grand-Theft-Auto-2-Recompiled"><b>Grand-Theft-Auto-2-Recompiled</b></a></td><td>クローズドソースの PC 版 Grand Theft Auto 2 を静的再コンパイルして Vulkan レンダラー付きのネイティブ Linux/Windows/Android ビルドにする。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/awarebayes/skyrim_decomp"><b>skyrim_decomp</b></a><br><sub>awarebayes</sub></td><td>『スカイリム スペシャルエディション』のマッチングデコンパイル。すべての関数をオリジナルと同じバイトのC++に再構築することを目指す。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th08"><img src="https://raw.githubusercontent.com/N0zoM1z0/th08/main/resources/title-screen.png" width="160" alt="N0zoM1z0/th08"></a></td><td><a href="https://github.com/N0zoM1z0/th08"><b>th08</b></a><br><sub>N0zoM1z0</sub></td><td>東方永夜抄をソースコードとして再構築</td><td>❔ 未確認</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/AdventureT/OpenToshi"><img src="images/opentoshi-og.jpg" width="160" alt="OpenToshi"></a></td><td><a href="https://github.com/AdventureT/OpenToshi"><b>OpenToshi</b></a></td><td>クローズドソースのToshiゲームエンジン（de BlobなどBlue Tongue Entertainment作品で使用）の進行中の逆コンパイル。研究や将来の移植のためにオリジナルコードを復元。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
</table>

<details>
<summary>このカテゴリをすべて表示 (+43)</summary>

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th04"><img src="https://raw.githubusercontent.com/N0zoM1z0/th04/main/resources/title-screen.png" width="160" alt="N0zoM1z0/th04"></a></td><td><a href="https://github.com/N0zoM1z0/th04"><b>th04</b></a><br><sub>N0zoM1z0</sub></td><td>東方幻想郷（PC-98）を読めるソースに、当時のコンパイラで検証</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/cheviman/simpsons-decomp"><b>simpsons-decomp</b></a><br><sub>cheviman</sub></td><td>コナミの1991年アーケード『ザ・シンプソンズ』を読みやすいCコードに逆コンパイル。フレーム単位でオリジナルと一致。ROMは自分で用意。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/0xd34db8/LF2-decomp"><b>LF2-decomp</b></a><br><sub>0xd34db8</sub></td><td>クローズドソースの『Little Fighter 2』を現代の C++20 ソースに完全に逆コンパイルしたもの。元の x86 機械語とバイト単位で一致する。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/cheviman/segasonic-decomp"><b>SegaSonic The Hedgehog decomp</b></a></td><td>1993 年のセガ System 32 アーケードゲーム『セガソニック・ザ・ヘッジホッグ』をゼロから可読な C にデコンパイルし、エミュレータなしのネイティブポートも用意（ROM は自分で用意）。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th105"><img src="https://raw.githubusercontent.com/N0zoM1z0/th105/main/resources/title-screen.jpg" width="160" alt="N0zoM1z0/th105"></a></td><td><a href="https://github.com/N0zoM1z0/th105"><b>th105</b></a><br><sub>N0zoM1z0</sub></td><td>東方緋想天をソースコードとして再構築</td><td>❔ 未確認</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/macielrecomp/triunit-recomp"><b>triunit-recomp</b></a><br><sub>macielrecomp</sub></td><td>TMS34010 アーケード基板（T-Unit、Wolf Unit）向けの静的再コンパイラ。自分の ROM のプログラムを Windows 向けネイティブ C++ に変える。ゲームファイルは含まれない。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th10"><img src="https://raw.githubusercontent.com/N0zoM1z0/th10/main/resources/title-screen.png" width="160" alt="N0zoM1z0/th10"></a></td><td><a href="https://github.com/N0zoM1z0/th10"><b>th10</b></a><br><sub>N0zoM1z0</sub></td><td>東方風神録をソースコードとして再構築</td><td>❔ 未確認</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th09"><img src="https://raw.githubusercontent.com/N0zoM1z0/th09/main/resources/title-screen.png" width="160" alt="N0zoM1z0/th09"></a></td><td><a href="https://github.com/N0zoM1z0/th09"><b>th09</b></a><br><sub>N0zoM1z0</sub></td><td>東方花映塚をソースコードとして再構築</td><td>❔ 未確認</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th095"><img src="https://raw.githubusercontent.com/N0zoM1z0/th095/main/resources/title-screen.jpg" width="160" alt="N0zoM1z0/th095"></a></td><td><a href="https://github.com/N0zoM1z0/th095"><b>th095</b></a><br><sub>N0zoM1z0</sub></td><td>東方文花帖をソースコードとして再構築</td><td>❔ 未確認</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/touhou-reverse-engineering"><img src="https://opengraph.githubassets.com/1/N0zoM1z0/touhou-reverse-engineering" width="160" alt="N0zoM1z0/touhou-reverse-engineering"></a></td><td><a href="https://github.com/N0zoM1z0/touhou-reverse-engineering"><b>touhou-reverse-engineering</b></a><br><sub>N0zoM1z0</sub></td><td>証拠重視の東方 IDA ノート、実行時パッチ実験付き</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Subarasheese/pwrstn-decomp"><b>pwrstn-decomp</b></a><br><sub>Subarasheese</sub></td><td>クローズドソースのドリームキャスト格闘ゲーム『パワーストーン』をオープンソースのCでデコンパイル。バイト単位で元の実行ファイルを再現。ゲームデータは含まれない。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/deoka31/gp4-decomp"><img src="https://opengraph.githubassets.com/1/deoka31/gp4-decomp" width="160" alt="deoka31/gp4-decomp"></a></td><td><a href="https://github.com/deoka31/gp4-decomp"><b>gp4-decomp</b></a><br><sub>deoka31</sub></td><td>PC レーシングゲーム『グランプリ 4』のアセンブリ部分をバイト一致で文書化した復元。C++ 部分は未着手。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/NightSightProductions/Wolfenstein-TOB-Recomp"><b>Wolfenstein-TOB-Recomp</b></a></td><td>クローズドソースの Wolfenstein: The Old Blood を静的再コンパイルして Apple Silicon でネイティブに動くポートにする。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/awkto/deadly-tide-decomp"><b>deadly-tide-decomp</b></a><br><sub>awkto</sub></td><td>1996年のクローズドソースゲーム『Deadly Tide』のリバースエンジニアリングと、現代の WebAssembly による再実装。元のゲームデータは含まれない。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/LuckyLuke00/sadx-decomp"><img src="images/sadx-decomp.png" width="160" alt="LuckyLuke00/sadx-decomp"></a></td><td><a href="https://github.com/LuckyLuke00/sadx-decomp"><b>sadx-decomp</b></a><br><sub>LuckyLuke00</sub></td><td>クローズドソースの2014年Steam版『ソニックアドベンチャーDX』のマッチング逆コンパイル、マシンコードがバイト単位で一致することを目指す。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/dudhasch/ff7-pc-decomp"><b>ff7-pc-decomp</b></a><br><sub>dudhasch</sub></td><td>1998年のクローズドソースPC版『ファイナルファンタジーVII』をC/C++でゼロから再構築。当時のツールチェーンでバイト単位で同一のff7.exeを生成。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/OpenSCCT/scct-decomp"><b>scct-decomp</b></a><br><sub>OpenSCCT</sub></td><td>クローズドソースの『スプリンターセル：カオスセオリー』（PC・PS2）を、元のバイトと完全一致する読みやすい C/C++ に戻すプロジェクト。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/LostArtefacts/tr01"><img src="https://opengraph.githubassets.com/c3468ed1535c650ff7a109a6497529f084b0a6421f089b4a5fa835a2069a851a/LostArtefacts/tr01" width="160" alt="LostArtefacts/tr01"></a></td><td><a href="https://github.com/LostArtefacts/tr01"><b>tr01</b></a><br><sub>LostArtefacts</sub></td><td>1996 年の DOS 版『トゥームレイダー』のマッチング逆コンパイル。C とアセンブリが元の TOMB.EXE とバイト単位で一致する</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/bmbelo87/decomp-it-up-Perfect-Collection"><img src="https://raw.githubusercontent.com/bmbelo87/decomp-it-up-Perfect-Collection/main/LogoIA.png" width="160" alt="bmbelo87/decomp-it-up-Perfect-Collection"></a></td><td><a href="https://github.com/bmbelo87/decomp-it-up-Perfect-Collection"><b>decomp-it-up-Perfect-Collection</b></a><br><sub>bmbelo87</sub></td><td>クローズドソースのDOS版『Pump It Up Perfect Collection』（2000年のPIU.EXE）をCで一から再実装し、元のゲームと同じように遊べるようにしたもの。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/LostArtefacts/tr04"><b>tr04</b></a><br><sub>LostArtefacts</sub></td><td>クローズドソースのWindowsゲーム「トゥームレイダー4：ラスト・リベレーション」（1999）のマッチング逆コンパイル。Wine上でオリジナルのMSVC 6を使ってビルドと検証。自分のゲームが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/openblack/bw1-decomp"><img src="images/bw1-decomp-card.png" width="160" alt="openblack/bw1-decomp"></a></td><td><a href="https://github.com/openblack/bw1-decomp"><b>bw1-decomp</b></a><br><sub>openblack</sub></td><td>クラシックPC神ゲーム『Black &amp; White 1』の逆コンパイル。元のクローズドソースをオープンソースに再構築。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/yamahuser/mhfz-decomp"><b>mhfz-decomp</b></a><br><sub>yamahuser</sub></td><td>『モンスターハンター フロンティアZ』オンラインクライアントのリバースエンジニアリング：関数名、仕様、補助ツール。カプコンのオリジナルコードは含みません。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/kazuyette/senjin-recomped"><b>senjin-recomped</b></a><br><sub>kazuyette</sub></td><td>クローズドソースのアーケードゲーム『戦刃』/Senjin Aleste（APM3）を静的再コンパイルして Linux x86-64 ネイティブバイナリにしたもの。Windows 用の置換 DLL も付属。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/phys-winner/pc_decomp_ut3"><b>pc_decomp_ut3</b></a><br><sub>phys-winner</sub></td><td>クローズドソースの『Unreal Tournament 3』（PC版）を静的再コンパイルして Android ARM64 ネイティブコードにしたもの。元の Win32/Direct3D 9 呼び出し用の互換レイヤー付き。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/albovsky/nd-blackmoor-decomp"><b>nd-blackmoor-decomp</b></a><br><sub>albovsky</sub></td><td>PC アドベンチャー『Nancy Drew: Curse of Blackmoor Manor』の実行ファイルをマッチングするネイティブ C コードに再構築し、macOS ARM64 移植も提供するプロジェクト。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/Open-BFME/Open-BFME-1"><img src="https://opengraph.githubassets.com/6e61087d192d2ca439dcfc002c615a58e1e2b117568508112c1cba84bee30301/Open-BFME/Open-BFME-1" width="160" alt="Open-BFME/Open-BFME-1"></a></td><td><a href="https://github.com/Open-BFME/Open-BFME-1"><b>Open-BFME-1</b></a><br><sub>Open-BFME</sub></td><td>ゼロから C++ で『ロード・オブ・ザ・リング：バトル・フォー・ミドルアース』1 を書き直し、元のゲーム EXE とバイト単位で一致するコードに</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/sirgwain/stars-decompile"><img src="images/stars-decompile-og.png" width="160" alt="sirgwain/stars-decompile"></a></td><td><a href="https://github.com/sirgwain/stars-decompile"><b>stars-decompile</b></a><br><sub>sirgwain</sub></td><td>古い Windows の Stars! 4X 戦略ゲームをバイナリとデバッグシンボルから逆コンパイルし、現代の C で書き直して再び動かせるようにしています。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/RangerXT/terminator-1991-decomp"><img src="https://opengraph.githubassets.com/1/RangerXT/terminator-1991-decomp" width="160" alt="RangerXT/terminator-1991-decomp"></a></td><td><a href="https://github.com/RangerXT/terminator-1991-decomp"><b>terminator-1991-decomp</b></a><br><sub>RangerXT</sub></td><td>クローズドソースのThe Terminator（1991年DOSゲーム）の無料オープンソース完全C逆コンパイル。すべてのルーチンをエミュレータ上のオリジナルと検証。ゲームファイルなし。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/MarquitoK/TTTRecomp"><img src="https://opengraph.githubassets.com/1/MarquitoK/TTTRecomp" width="160" alt="MarquitoK/TTTRecomp"></a></td><td><a href="https://github.com/MarquitoK/TTTRecomp"><b>TTTRecomp</b></a><br><sub>MarquitoK</sub></td><td>クローズドソースのDragon Ball Z: Tenkaichi Tag Team（PSP）の無料オープンソースネイティブWindows静的再コンパイル。自分のISOが必要。ゲームデータなし。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Jstar269/Nakagawa-Recomp"><b>Nakagawa-Recomp</b></a><br><sub>Jstar269</sub></td><td>自分の持っている PSP ゲームを静的再コンパイルで Windows のネイティブプログラムに変える。自分のディスクイメージが必要で、ゲームデータは含まれない。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/Mudcrab-Team/skyrim_decomp"><img src="https://opengraph.githubassets.com/7c08f77a5ca023a3be42e3d2ba363ed4534f202cf60645ad2b1b96328bcceb91/Mudcrab-Team/skyrim_decomp" width="160" alt="Mudcrab-Team/skyrim_decomp"></a></td><td><a href="https://github.com/Mudcrab-Team/skyrim_decomp"><b>skyrim_decomp</b></a><br><sub>Mudcrab-Team</sub></td><td>AIエージェントがスカイリム特別版を関数ごとにバイト単位で一致するC++へデコンパイル中</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/sebsebseb1982/crusader-no-regret-decomp"><img src="images/crusader-no-regret-shot.jpg" width="160" alt="Crusader: No Regret DECOMP"></a></td><td><a href="https://github.com/sebsebseb1982/crusader-no-regret-decomp"><b>Crusader: No Regret DECOMP</b></a></td><td>1996年のOrigin製クローズドソース等距シューター『Crusader: No Regret』のエンジンをゼロから書き直したオープンソース実装。自分のゲームデータを使って現代のWindowsとLinuxでネイティブに遊べる。</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td><a href="https://github.com/sebsebseb1982/crusader-no-remorse-decomp"><img src="images/crusader-no-remorse-og.jpg" width="160" alt="Crusader: No Remorse DECOMP"></a></td><td><a href="https://github.com/sebsebseb1982/crusader-no-remorse-decomp"><b>Crusader: No Remorse DECOMP</b></a></td><td>1995年のOrigin製クローズドソース等距シューター『Crusader: No Remorse』のエンジンをゼロから書き直したオープンソース実装。自分のゲームデータで現代のWindowsとLinuxで完全にプレイ可能、3Dライティングやゲームパッド対応などの現代機能も追加。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/Jstar269/LBP-PSP-Decomp"><img src="images/lbp-psp-decomp-og.jpg" width="160" alt="LBP-PSP-Decomp"></a></td><td><a href="https://github.com/Jstar269/LBP-PSP-Decomp"><b>LBP-PSP-Decomp</b></a></td><td>クローズドソースの『LittleBigPlanet』PSP版のマッチング逆コンパイル。ゲームコードを元のバイトと完全一致するC/C++に復元。ソースのみ、自分のディスクが必要。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/otonomy/vampire-decomp"><img src="https://opengraph.githubassets.com/1/otonomy/vampire-decomp" width="160" alt="otonomy/vampire-decomp"></a></td><td><a href="https://github.com/otonomy/vampire-decomp"><b>vampire-decomp</b></a><br><sub>otonomy</sub></td><td>クローズドソースPCゲーム『ヴァンパイア：ザ・マスカレード – ブラッドラインズ』のリテールバイナリから元のソースコードを再構築するマッチング逆コンパイル。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/gibbo101/ra2-decomp"><b>ra2-decomp</b></a><br><sub>gibbo101</sub></td><td>クローズドソースの『コマンド＆コンカー：レッドアラート2 ユーリの復讐』を、元のバイナリとバイト単位で一致する読みやすい C++ ソースに復元。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/smurflabs/league_decomp"><b>league_decomp</b></a><br><sub>smurflabs</sub></td><td>旧バージョンの League of Legends クライアント（パッチ 4.20）をバイト単位で一致する C/C++ ソースに戻したデコンパイル。CC0。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Syn34/openTIT"><b>openTIT</b></a><br><sub>Syn34</sub></td><td>PS3 ゲーム『Sly Cooper: Thieves in Time』を読みやすい C++ に戻し、PC でビルドして動かせるようにするデコンパイル。進捗約 29%。ゲームデータなし。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ComfyShorts/Carnage-Heart-EXA-Decomp"><b>Carnage-Heart-EXA-Decomp</b></a><br><sub>ComfyShorts</sub></td><td>クローズドソースの PSP ゲーム Carnage Heart EXA をソースコードに逆コンパイルした。自分のダンプが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/vital101/crystal-caves"><b>Crystal Caves clean-room decomp</b></a></td><td>1991年のApogeeシェアウェア『Crystal Caves』をゼロから純CとWebAssemblyで再実装し、元のゲームとフレーム単位で一致させた。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/smokingonthatgeorgebush/morrowind-decomp"><img src="images/morrowind-decomp-og.png" width="160" alt="smokingonthatgeorgebush/morrowind-decomp"></a></td><td><a href="https://github.com/smokingonthatgeorgebush/morrowind-decomp"><b>morrowind-decomp</b></a><br><sub>smokingonthatgeorgebush</sub></td><td>Morrowind の C++ ソースを関数ごとに再構築し、元のバイナリとバイト単位で一致させるマッチングデコンパイル。</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/biggestsonicfan/vf2-decomp"><b>Virtua Fighter 2 decomp</b></a></td><td>バーチャファイター2をゼロから書き直したクリーンルームCコード。セガ Model 2 のバイナリから元のゲームロジックを復元。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/mdonaberger/hwh-decompiled"><img src="images/hwh-decompiled.png" width="160" alt="Hollywood High decompiled"></a></td><td><a href="https://github.com/mdonaberger/hwh-decompiled"><b>Hollywood High decompiled</b></a></td><td>1996年の教育ゲーム『Hollywood High』（Theatrix Interactive）の保存向け逆コンパイルと静的再コンパイル。現代システムでネイティブ動作。</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
</table>

</details>


#### リメイク / 移植

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/OpenTTD/OpenTTD"><img src="https://upload.wikimedia.org/wikipedia/commons/b/ba/OpenTTD-15.3-en.png" width="160" alt="OpenTTD/OpenTTD"></a></td><td><a href="https://github.com/OpenTTD/OpenTTD"><b>OpenTTD</b></a><br><sub>OpenTTD</sub></td><td>トランスポートタイクーン デラックスをオープンソースで、今も進化中</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/commons/b/ba/OpenTTD-15.3-en.png">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/CorsixTH/CorsixTH"><b>CorsixTH</b></a><br><sub>CorsixTH</sub></td><td>『テーマホスピタル』のオープンソース再実装。現行 OS で動作。元のゲームデータが必要で、著作権のある資産は同梱しない。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/OpenXcom/OpenXcom"><img src="https://opengraph.githubassets.com/1/OpenXcom/OpenXcom" width="160" alt="OpenXcom/OpenXcom"></a></td><td><a href="https://github.com/OpenXcom/OpenXcom"><b>OpenXcom</b></a><br><sub>OpenXcom</sub></td><td>初代 UFO / X-COM を最新のオープンソースエンジンで</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/ZeldaWWHDRecomp/ZeldaWWHDRecomp"><img src="https://opengraph.githubassets.com/1e02dc858b2318a3b34805bcc53362be09927d7cf64d66834b3f9bc1afb531ad/ZeldaWWHDRecomp/ZeldaWWHDRecomp" width="160" alt="ZeldaWWHDRecomp/ZeldaWWHDRecomp"></a></td><td><a href="https://github.com/ZeldaWWHDRecomp/ZeldaWWHDRecomp"><b>ZeldaWWHDRecomp</b></a><br><sub>ZeldaWWHDRecomp</sub></td><td>『ゼルダの伝説 風のタクト HD』を現代の PC に移植する静的リコンパイルプロジェクト。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/Try/OpenGothic"><img src="https://repository-images.githubusercontent.com/165291205/4e9ba700-3269-11ea-8bcf-92fabf93b98a" width="160" alt="Try/OpenGothic"></a></td><td><a href="https://github.com/Try/OpenGothic"><b>OpenGothic</b></a><br><sub>Try</sub></td><td>『Gothic 2: Night of the Raven』のゲームエンジンをオープンソースで再実装したもの。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/dkfans/keeperfx"><b>keeperfx</b></a><br><sub>dkfans</sub></td><td>『ダンジョンキーパー』のオープンソースリメイク／ファン拡張。デコンパイルから出発。元のゲームファイルが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/AksharDP/xc2-recomp"><b>xc2-recomp</b></a><br><sub>AksharDP</sub></td><td>任天堂Switchのゲーム『ゼノブレイド2』の無料オープンソースWindowsネイティブ版。自分のゲームダンプを静的リコンパイルしてVulkanレンダラー付きのネイティブ実行ファイルにする。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/BLSNCVS/Castlevania-Grimoire-of-Souls-Recomp"><b>Castlevania-Grimoire-of-Souls-Recomp</b></a><br><sub>BLSNCVS</sub></td><td>Apple Arcade / macOS版『悪魔城ドラキュラ ソウル魔典』をエミュレーターなしで動くネイティブWindows版にしたもの。自分のゲームファイルが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/tmcleroy/cps2recomp"><img src="images/cps2recomp-card.png" width="160" alt="tmcleroy/cps2recomp"></a></td><td><a href="https://github.com/tmcleroy/cps2recomp"><b>cps2recomp</b></a><br><sub>tmcleroy</sub></td><td>カプコンCPS-2アーケードゲーム（ストリートファイターα2など）を静的リコンパイルで作った非公式ネイティブPC移植版。ROMは自分で用意。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/fallout2-ce/fallout2-ce"><img src="https://raw.githubusercontent.com/fallout2-ce/fallout2-ce/main/docs/images/two-column-inventory.jpg" width="160" alt="fallout2-ce/fallout2-ce"></a></td><td><a href="https://github.com/fallout2-ce/fallout2-ce"><b>fallout2-ce</b></a><br><sub>fallout2-ce</sub></td><td>Fallout 2 を現行 OS で（手持ちのゲームデータを使用）</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/cheviman/outrunners-port"><b>outrunners-port</b></a><br><sub>cheviman</sub></td><td>1992年セガアーケードゲーム『OutRunners』を、一致する C デコンパイルを基に PC とコンソール向けネイティブ移植。ROM は自分で用意。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/bhuiyah/ff7-recomp-android"><img src="images/ff7-android-og.png" width="160" alt="bhuiyah/ff7-recomp-android"></a></td><td><a href="https://github.com/bhuiyah/ff7-recomp-android"><b>ff7-recomp-android</b></a><br><sub>bhuiyah</sub></td><td>クローズドソースのファイナルファンタジーVII Steam版をデバイス上でPC実行ファイルを翻訳してネイティブAndroidアプリにし、モダンなレンダラーとMOD対応で自分のゲームファイルを使う。</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/mr-finster/vf3-recomp"><b>vf3-recomp</b></a><br><sub>mr-finster</sub></td><td>1996年のクローズドソース Sega Model 3 アーケードゲーム『バーチャファイター3』の PowerPC プログラムをネイティブ PC コードに静的再コンパイルし、最大6倍解像度と120fpsに対応。自分の ROM が必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/axx0/Civ2-clone"><img src="https://opengraph.githubassets.com/7dfdf9294fa6d4c34a64ff75b01b2dbc9c07f2d8e17ecc743a1aadd801d6ba99/axx0/Civ2-clone" width="160" alt="axx0/Civ2-clone"></a></td><td><a href="https://github.com/axx0/Civ2-clone"><b>Civ2-clone</b></a><br><sub>axx0</sub></td><td>クラシック戦略ゲーム『シヴィライゼーションII』をゼロから書き直した無料オープンソースのリメイク</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/bhuiyah/infamous2-recomp"><img src="images/infamous2-recomp.png" width="160" alt="bhuiyah/infamous2-recomp"></a></td><td><a href="https://github.com/bhuiyah/infamous2-recomp"><b>infamous2-recomp</b></a><br><sub>bhuiyah</sub></td><td>PS3 のゲーム inFamous 2 を、エミュレータなしで Windows 上で動くネイティブ版にしたプロジェクト。自分のゲームディスクとアップデートが必要。</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
</table>

<details>
<summary>このカテゴリをすべて表示 (+45)</summary>

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/PQMarine/UnderworldRevisited"><img src="https://opengraph.githubassets.com/1/PQMarine/UnderworldRevisited" width="160" alt="PQMarine/UnderworldRevisited"></a></td><td><a href="https://github.com/PQMarine/UnderworldRevisited"><b>UnderworldRevisited</b></a><br><sub>PQMarine</sub></td><td>1992年のダンジョンRPG『Ultima Underworld: The Stygian Abyss』をUnityでゼロから書き直したもの。自分のゲームデータで完全に遊べます。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/Atlantean98/Alien-Trilogy-Remastered"><img src="images/alien-trilogy-remastered.png" width="160" alt="Alien Trilogy: Remastered"></a></td><td><a href="https://github.com/Atlantean98/Alien-Trilogy-Remastered"><b>Alien Trilogy: Remastered</b></a></td><td>1996年のFPS『エイリアン・トリロジー』の無料オープンソースネイティブWindows版。オリジナル実行ファイルからゲームロジックを復元。PS1ディスクは自前で。</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td><a href="https://github.com/AsyncFinn/rook"><img src="https://opengraph.githubassets.com/1/AsyncFinn/rook" width="160" alt="AsyncFinn/rook"></a></td><td><a href="https://github.com/AsyncFinn/rook"><b>rook</b></a><br><sub>AsyncFinn</sub></td><td>Studio と照合してテストする Rust 製 Roblox 互換エンジン</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/a-barzanti/ai-rebuilds">プレビューを表示できません · 元のプロジェクトへ</a></td><td><a href="https://github.com/a-barzanti/ai-rebuilds"><b>ai-rebuilds</b></a><br><sub>a-barzanti</sub></td><td>見捨てられたゲームをブラウザで復活、元ファイルは含まない</td><td>✅ はい</td><td><sub><a href="https://github.com/a-barzanti/ai-rebuilds">リポジトリカード</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ccbury/MGSPOStaticRecomp"><b>MGSPOStaticRecomp</b></a><br><sub>ccbury</sub></td><td>PSPゲーム『メタルギアソリッド ポータブル・オプス』をエミュレーターなしのネイティブWindows版に静的再コンパイル。現在ゲーム内まで到達。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/egeozcan/glasnost"><img src="images/glasnost-og.png" width="160" alt="egeozcan/glasnost"></a></td><td><a href="https://github.com/egeozcan/glasnost"><b>glasnost</b></a><br><sub>egeozcan</sub></td><td>無料オープンソースのクリーンルームエンジンリメイク。自分のゲームファイルを使って『コマンド&amp;コンカー：ユーリの復讐』をブラウザまたはデスクトップでプレイ可能。</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/sunkpoet-lang/SUNSET-RIDERS-RECOMP"><b>SUNSET-RIDERS-RECOMP</b></a><br><sub>sunkpoet-lang</sub></td><td>コナミ1991年アーケード『サンセットライダーズ』の実験的PC移植。4人ローカルプレイ対応。完全な静的リコンパイルは進行中。ROMは自分で。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ectrc/dishonoredrecompiled"><b>dishonoredrecompiled</b></a><br><sub>ectrc</sub></td><td>Claude AIエージェントを使って2012年PCゲーム『Dishonored』のWin32実行ファイルから機能的に再構築。メニュー起動と序盤ミッションプレイ可能。自分のゲームファイルが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th08-web"><img src="https://raw.githubusercontent.com/N0zoM1z0/th08-web/main/resources/th08-web-social-preview.jpg" width="160" alt="N0zoM1z0/th08-web"></a></td><td><a href="https://github.com/N0zoM1z0/th08-web"><b>th08-web</b></a><br><sub>N0zoM1z0</sub></td><td>th08 の再構築をもとにブラウザで遊べる永夜抄</td><td>❔ 未確認</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/tallowmere/free-heroes4"><img src="https://upload.wikimedia.org/wikipedia/en/c/cc/Heroes_of_Might_and_Magic_IV_box.jpg" width="160" alt="tallowmere/free-heroes4"></a></td><td><a href="https://github.com/tallowmere/free-heroes4"><b>free-heroes4</b></a><br><sub>tallowmere</sub></td><td>マイト・アンド・マジック ヒーローズ IV を C++23 の新エンジンで（GOG 版を使用）</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/c/cc/Heroes_of_Might_and_Magic_IV_box.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/ucodia/desktop-games-nostalgia"><img src="https://raw.githubusercontent.com/ucodia/desktop-games-nostalgia/main/docs/demo.gif" width="160" alt="ucodia/desktop-games-nostalgia"></a></td><td><a href="https://github.com/ucodia/desktop-games-nostalgia"><b>desktop-games-nostalgia</b></a><br><sub>ucodia</sub></td><td>デスクトップをまた壊そう：Gemtree の 2000 年作を macOS とブラウザへ</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/master4824/gta4-reversed"><b>gta4-reversed</b></a><br><sub>master4824</sub></td><td>グランド・セフト・オートIV（PC版）をゼロからC++20のプラグインとして書き直し、本物のゲームに注入して関数を一つずつ置き換える。自分のコピーが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/XDD0043/dotd-decomp"><img src="https://opengraph.githubassets.com/1/XDD0043/dotd-decomp" width="160" alt="XDD0043/dotd-decomp"></a></td><td><a href="https://github.com/XDD0043/dotd-decomp"><b>dotd-decomp</b></a><br><sub>XDD0043</sub></td><td>PS3の『The Legend of Spyro: Dawn of the Dragon』を、元のゲームと同じ動きをする無料版にゼロから作り直し、Windowsやウェブブラウザで動かせるようにしたもの。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/tuunanet/rea-ski-or-die-reconstruction"><img src="https://raw.githubusercontent.com/tuunanet/rea-ski-or-die-reconstruction/main/docs/snowball-war.gif" width="160" alt="tuunanet/rea-ski-or-die-reconstruction"></a></td><td><a href="https://github.com/tuunanet/rea-ski-or-die-reconstruction"><b>rea-ski-or-die-reconstruction</b></a><br><sub>tuunanet</sub></td><td>Ski or Die の雪合戦を Rust + SDL2 で再現（素材は各自用意）</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Buyukcaglar/worms-united"><b>worms-united</b></a><br><sub>Buyukcaglar</sub></td><td>1996 年のクローズドソース DOS ゲーム Worms United を静的再コンパイルでネイティブ 64 ビット Windows プログラムにした。自分のコピーが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/YuutaTsubasa/MarbleKnightsRecompiled"><b>MarbleKnightsRecompiled</b></a><br><sub>YuutaTsubasa</sub></td><td>クローズドソースの Apple Arcade ゲーム『Marble Knights』（Unity IL2CPP、iOS ARM64）を静的再コンパイルしてネイティブ Windows ビルドにする非公式プロジェクト。ゲームデータは含まれず、自分で用意する必要あり。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/saintiron82/macross30-recomp"><img src="https://opengraph.githubassets.com/1/saintiron82/macross30-recomp" width="160" alt="saintiron82/macross30-recomp"></a></td><td><a href="https://github.com/saintiron82/macross30-recomp"><b>macross30-recomp</b></a><br><sub>saintiron82</sub></td><td>2013年のPS3ゲーム『マクロス30 銀河を繋ぐ歌声』を静的再コンパイルでWindows版に。自分のISOが必要。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/Moxnatiy/OpenBattlefield2"><img src="https://raw.githubusercontent.com/Moxnatiy/OpenBattlefield2/master/docs/screenshots/menu-main.png" width="160" alt="Moxnatiy/OpenBattlefield2"></a></td><td><a href="https://github.com/Moxnatiy/OpenBattlefield2"><b>OpenBattlefield2</b></a><br><sub>Moxnatiy</sub></td><td>バトルフィールド 2 のエンジンを C++20 でクリーンルーム再実装（手持ちの製品版を使用）</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/OpenRsG/GunZRs"><img src="https://raw.githubusercontent.com/OpenRsG/GunZRs/main/docs/media/menu.jpg" width="160" alt="OpenRsG/GunZRs"></a></td><td><a href="https://github.com/OpenRsG/GunZRs"><b>GunZRs</b></a><br><sub>OpenRsG</sub></td><td>GunZ: The Duel を Rust + Bevy で復活</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/OpenRCT2/OpenRCT2"><img src="https://github.com/user-attachments/assets/fa893cc8-1484-4751-94be-4ead00a6c8f9" width="160" alt="OpenRCT2/OpenRCT2"></a></td><td><a href="https://github.com/OpenRCT2/OpenRCT2"><b>OpenRCT2</b></a><br><sub>OpenRCT2</sub></td><td>ローラーコースタータイクーン 2 をオープンソースで現行 OS に</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/OpenMW/openmw"><img src="https://upload.wikimedia.org/wikipedia/commons/9/9e/OpenMW_with_example_suit_2.png" width="160" alt="OpenMW/openmw"></a></td><td><a href="https://github.com/OpenMW/openmw"><b>openmw</b></a><br><sub>OpenMW</sub></td><td>モロウウィンドを最新のオープンソースエンジンで</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/commons/9/9e/OpenMW_with_example_suit_2.png">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td><a href="https://github.com/julianxhokaxhiu/FFNx"><img src="https://raw.githubusercontent.com/julianxhokaxhiu/FFNx/master/.screens/ff7.png" width="160" alt="julianxhokaxhiu/FFNx"></a></td><td><a href="https://github.com/julianxhokaxhiu/FFNx"><b>FFNx</b></a><br><sub>julianxhokaxhiu</sub></td><td>PC 版 FF7/FF8 向けの最新ドライバー兼 Mod 基盤</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/Interkarma/daggerfall-unity"><img src="https://github.com/Interkarma/daggerfall-unity/assets/10426244/4f176f9d-6332-47b3-a4d7-317ed8d6b38b" width="160" alt="Interkarma/daggerfall-unity"></a></td><td><a href="https://github.com/Interkarma/daggerfall-unity"><b>daggerfall-unity</b></a><br><sub>Interkarma</sub></td><td>ダガーフォールを Unity で再現（手持ちのゲームデータを使用）</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/scummvm/scummvm"><img src="https://www.scummvm.org/data/screenshots/prince/prince/prince_win_en_1_3_full.png" width="160" alt="scummvm/scummvm"></a></td><td><a href="https://github.com/scummvm/scummvm"><b>scummvm</b></a><br><sub>scummvm</sub></td><td>名作ポイント＆クリック ADV をほぼ何でも動かす</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/OpenRA/OpenRA"><img src="https://www.openra.net/images/news/20260222-generators.gif" width="160" alt="OpenRA/OpenRA"></a></td><td><a href="https://github.com/OpenRA/OpenRA"><b>OpenRA</b></a><br><sub>OpenRA</sub></td><td>名作コマンド＆コンカーを現代のオンライン対戦向けに再構築</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/perfect-dark-pc-port/perfect_dark"><img src="https://upload.wikimedia.org/wikipedia/en/3/32/Perfect_dark_box.jpg" width="160" alt="perfect-dark-pc-port/perfect_dark"></a></td><td><a href="https://github.com/perfect-dark-pc-port/perfect_dark"><b>perfect_dark</b></a><br><sub>perfect-dark-pc-port</sub></td><td>パーフェクトダークを PC でネイティブに（ROM は各自）</td><td>いいえ</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/3/32/Perfect_dark_box.jpg">Wikipedia（© 権利者）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/carlhako/keen-clone"><b>keen-clone</b></a><br><sub>carlhako</sub></td><td>REA + Ghidra で関数単位に復元した Commander Keen 1 のネイティブ Linux/SDL2 再実装</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/NathanKanaeru/samp-client-re"><b>samp-client-re</b></a><br><sub>NathanKanaeru</sub></td><td>REA/Ghidra でアーキテクチャを復元した SA-MP 0.3.DL-R1 のクリーンルームクライアント再実装</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/openage/openage"><b>openage</b></a><br><sub>openage</sub></td><td>Age of Empires II など RTS のオープンソースエンジン再実装</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/thepoprock/mudbrick"><b>mudbrick</b></a><br><sub>thepoprock</sub></td><td>クローズドソースの『シド・マイヤーのシヴィライゼーション II』（1996年）を、クリーンルーム方式でゼロから TypeScript で書き直した無料オープンソースのブラウザ版。MIT ライセンス。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/NostalgiaRealm/A2-Racer-4"><b>A2-Racer-4</b></a><br><sub>NostalgiaRealm</sub></td><td>クローズドソースの『A2 Racer 4』（Davilex、2000年）のブラウザ／デスクトップ移植版。ゲームの x86 コードを WebAssembly に再コンパイルし、メニューは手書きで書き直したもの。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/pablocpas/OpenCMR2"><b>OpenCMR2</b></a><br><sub>pablocpas</sub></td><td>マッチング逆コンパイルを基に、2000年のクローズドソース PC ゲーム『Colin McRae Rally 2.0』を現代のマルチプラットフォーム向けネイティブ移植にしたもの。古い DirectX の代わりに SDL3 を使用。自分のゲームファイルが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Karlos-fr/fun-tracks-recomp-releases"><b>fun-tracks-recomp-releases</b></a><br><sub>Karlos-fr</sub></td><td>クローズドソースの 1997 年ゲーム『Fun Tracks』のデコンパイル／再コンパイルのマルチプラットフォーム（Windows、Android）リリース。オリジナルのゲームファイルが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Mava-b/folklore-decomp"><b>folklore-decomp</b></a><br><sub>Mava-b</sub></td><td>2007 年の PS3 ゲーム『Folklore』を静的再コンパイルで Windows ネイティブポート（60FPS・ウルトラワイド対応）</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/vahokif/I26"><b>I26</b></a><br><sub>vahokif</sub></td><td>1997年のカーコンバットゲーム『Interstate &#x27;76』をGodotで一から書き直した無料のオープンソース版。現代的なグラフィックとマルチプレイ対応。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/OpenReliant/openreliant"><img src="https://opengraph.githubassets.com/fb57741559b03427ef4d7964c66f66ce6d1414f53da1d5e6ef67f667d117b20b/OpenReliant/openreliant" width="160" alt="OpenReliant/openreliant"></a></td><td><a href="https://github.com/OpenReliant/openreliant"><b>openreliant</b></a><br><sub>OpenReliant</sub></td><td>2000年の宇宙戦闘ゲーム『スターランサー』を現代のPCで：クリーンルームで書き直したエンジン。自分のゲームファイルを使い、高解像度とMOD対応。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/gminustwo/RondoRecomp"><img src="https://opengraph.githubassets.com/1/gminustwo/RondoRecomp" width="160" alt="gminustwo/RondoRecomp"></a></td><td><a href="https://github.com/gminustwo/RondoRecomp"><b>RondoRecomp</b></a><br><sub>gminustwo</sub></td><td>クラシックなPCエンジンゲーム『悪魔城ドラキュラX 血の輪廻』を静的再コンパイルして、自分のディスクイメージからネイティブWindowsやLinuxアプリにします。巻き戻し、セーブ、RetroAchievementsに対応。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/OpenIGI/OpenIGI"><b>OpenIGI</b></a><br><sub>OpenIGI</sub></td><td>C#でゼロから書き直したProject I.G.I.とI.G.I. 2のゲームエンジンの無料オープンソース版。自分の正規インストールからオリジナルのミッションとスクリプトを読み、現代的な描画を追加。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/horizon-rust/horizon"><img src="images/horizon-cover.jpg" width="160" alt="horizon-rust/horizon"></a></td><td><a href="https://github.com/horizon-rust/horizon"><b>horizon</b></a><br><sub>horizon-rust</sub></td><td>Rustでゼロから書き直したMinecraft Java版26.3の無料オープンソース版。既存のワールドを開けて同じルールで動き、数百のテストで原版と照合。REAツールでJavaバイトコードを検査。</td><td>✅ はい</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/open-conche/OpenConche"><b>OpenConche</b></a><br><sub>open-conche</sub></td><td>古いクローズドソースのチョコレート経営ゲーム「Chocolatier」シリーズを現代のパソコンで遊べるようにした無料オープンソースエンジン。元のゲームのコピーは自分で用意する必要があります。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/pedryvo/comanche3-decomp"><b>comanche3-decomp</b></a><br><sub>pedryvo</sub></td><td>クローズドソースのDOSゲーム「Comanche 3」のリバースエンジニアリングと、現代の無料Rustによる再実装。プレイ可能なMVPはオリジナル地形を読み込んで訓練ミッションを飛行可能。自分のゲームデータが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/oliverjessner/OpenEmperor"><b>OpenEmperor</b></a><br><sub>oliverjessner</sub></td><td>都市建設ゲーム『Emperor: Rise of the Middle Kingdom』をゼロから書き直したクリーンルーム再実装。C++20 と SDL3 で作られ、Apple Silicon macOS から対応。オリジナルのゲームデータが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/JonathanDC64/Soulbrandt"><img src="https://opengraph.githubassets.com/1/JonathanDC64/Soulbrandt" width="160" alt="JonathanDC64/Soulbrandt"></a></td><td><a href="https://github.com/JonathanDC64/Soulbrandt"><b>Soulbrandt</b></a><br><sub>JonathanDC64</sub></td><td>2009年のPS3アクションRPG『Demon&#x27;s Souls』を静的再コンパイルでネイティブPC版にした。エミュレーターなしで動作。自分のコピーが必要。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/demerest/boogerman-pc"><b>boogerman-pc</b></a><br><sub>demerest</sub></td><td>クローズドソースの Mega Drive ゲーム Boogerman を静的再コンパイルでネイティブ PC / Steam Deck 版にした。自分のダンプが必要。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/slaterain/nv-rs"><b>nv-rs</b></a></td><td>クローズドソースのFallout: New VegasをモダンなRustで作り直し、オリジナル通りに遊べる64ビットエンジンにする。自分のゲームファイルを使う。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

</details>


#### アセット抽出・ツール

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/Perfare/AssetStudio"><img src="https://opengraph.githubassets.com/1/Perfare/AssetStudio" width="160" alt="Perfare/AssetStudio"></a></td><td><a href="https://github.com/Perfare/AssetStudio"><b>AssetStudio</b></a><br><sub>Perfare</sub></td><td>Unity ゲームのアセットを閲覧・書き出し</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/AssetRipper/AssetRipper"><img src="https://raw.githubusercontent.com/AssetRipper/AssetRipper/master/docs/articles/images/RunningOnMac/004.png" width="160" alt="AssetRipper/AssetRipper"></a></td><td><a href="https://github.com/AssetRipper/AssetRipper"><b>AssetRipper</b></a><br><sub>AssetRipper</sub></td><td>Unity のビルドを編集可能なプロジェクトに戻す</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/ata4/disunity"><img src="https://opengraph.githubassets.com/1/ata4/disunity" width="160" alt="ata4/disunity"></a></td><td><a href="https://github.com/ata4/disunity"><b>disunity</b></a><br><sub>ata4</sub></td><td>Unity アセットファイルを調べる初期のツール群</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/rodneypantonial/sims3-modernization"><b>sims3-modernization</b></a><br><sub>rodneypantonial</sub></td><td>最新 PC でシムズ3 のカクつきとクラッシュを減らす</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/s-b-repo/nfsmw-2005-re"><b>nfsmw-2005-re</b></a><br><sub>s-b-repo</sub></td><td>ニード・フォー・スピード モスト・ウォンテッド（2005 PC版）のリバースエンジニアリングメモとツール。クローズドソースゲームの内部動作を記録し、属性ハッシュを解析し、サンプルMODを含む。ゲームファイルは含まない。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/touhou-reconstruction-factory"><img src="https://opengraph.githubassets.com/1/N0zoM1z0/touhou-reconstruction-factory" width="160" alt="N0zoM1z0/touhou-reconstruction-factory"></a></td><td><a href="https://github.com/N0zoM1z0/touhou-reconstruction-factory"><b>touhou-reconstruction-factory</b></a><br><sub>N0zoM1z0</sub></td><td>東方シリーズ再構築を支えるエージェントパイプライン</td><td>❔ 未確認</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/ladislav-zezula/CascLib"><img src="https://opengraph.githubassets.com/1/ladislav-zezula/CascLib" width="160" alt="ladislav-zezula/CascLib"></a></td><td><a href="https://github.com/ladislav-zezula/CascLib"><b>CascLib</b></a><br><sub>ladislav-zezula</sub></td><td>Blizzard の CASC アーカイブを読み込む</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/PipeKnight/dirt3-apple-silicon-launcher"><b>dirt3-apple-silicon-launcher</b></a><br><sub>PipeKnight</sub></td><td>macOS compatibility launcher that runs the original 32-bit Intel Mac port of DiRT 3 Complete Edition on Apple silicon via mac32 dynamic recompilation. Requires an installed Mac copy, Rosetta and macOS 15 or later.</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

<a id="atlas-app"></a>

## アプリ / Electron / デスクトップ

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/storytold/photocraft"><img src="https://raw.githubusercontent.com/storytold/photocraft/main/docs/images/photocraft-demo.jpg" width="160" alt="storytold/photocraft"></a></td><td><a href="https://github.com/storytold/photocraft"><b>photocraft</b></a><br><sub>storytold</sub></td><td>Adobe Photoshop のような写真編集ソフトをゼロから書き直した無料のオープンソース版。Rust 製でレイヤー・マスク・PSD に対応するが、Adobe のコードは一切使っていない。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/pdfcraft"><b>pdfcraft</b></a><br><sub>storytold</sub></td><td>純 Rust のクリーンルーム PDF リーダー/エディタ</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/filmcraft"><b>filmcraft</b></a><br><sub>storytold</sub></td><td>Adobe Premiere Pro のような動画編集ソフトをゼロから作った無料のオープンソース版。Rust 製で、Adobe のコードは使っていない。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/ruffle-rs/ruffle"><img src="https://repository-images.githubusercontent.com/183483988/fa5f20a5-0018-452c-adf9-9d70c9fe8253" width="160" alt="ruffle-rs/ruffle"></a></td><td><a href="https://github.com/ruffle-rs/ruffle"><b>ruffle</b></a><br><sub>ruffle-rs</sub></td><td>Rust で書かれたオープンソースの Flash Player エミュレータ。古い Adobe Flash コンテンツを現代のブラウザやデスクトップで実行できます。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/wordcraft"><b>wordcraft</b></a><br><sub>storytold</sub></td><td>純 Rust のクリーンルームワードプロセッサ</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/storytold/lightcraft"><img src="images/lightcraft-card.jpg" width="160" alt="storytold/lightcraft"></a></td><td><a href="https://github.com/storytold/lightcraft"><b>lightcraft</b></a><br><sub>storytold</sub></td><td>Adobe Lightroom のような写真管理・RAW 現像ツールをゼロから書き直したオープンソース版。純 Rust 製。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/dail8859/NotepadNext"><img src="https://repository-images.githubusercontent.com/224468265/85a97400-96c9-11eb-9836-e8abb8e901b9" width="160" alt="dail8859/NotepadNext"></a></td><td><a href="https://github.com/dail8859/NotepadNext"><b>NotepadNext</b></a><br><sub>dail8859</sub></td><td>定番テキストエディタ Notepad++ のクロスプラットフォームなオープンソース再実装。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/storytold/vectorcraft"><img src="images/vectorcraft-card.jpg" width="160" alt="storytold/vectorcraft"></a></td><td><a href="https://github.com/storytold/vectorcraft"><b>vectorcraft</b></a><br><sub>storytold</sub></td><td>Adobe Illustrator のようなベクター描画ツールをゼロから書き直したオープンソース版。純 Rust 製で、Adobe のコードは使っていない。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/captbaritone/webamp"><img src="https://raw.githubusercontent.com/captbaritone/webamp/master/packages/webamp-demo/images/preview.png" width="160" alt="captbaritone/webamp"></a></td><td><a href="https://github.com/captbaritone/webamp"><b>webamp</b></a><br><sub>captbaritone</sub></td><td>クラシックな音楽プレーヤー Winamp 2 のウェブ版オープンソース再実装。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/effectcraft"><b>effectcraft</b></a><br><sub>storytold</sub></td><td>Adobe After Effects のようなモーショングラフィックスと VFX ソフトをゼロから書き直したオープンソース版。Rust 製。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/cadcraft"><b>cadcraft</b></a><br><sub>storytold</sub></td><td>AutoCAD のような CAD・製図ソフトをゼロから書き直したオープンソース版。純 Rust 製。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/gridcraft"><b>gridcraft</b></a><br><sub>storytold</sub></td><td>Excel のようなスプレッドシートをゼロから作った無料のオープンソース版。Rust 製。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/figcraft"><b>figcraft</b></a><br><sub>storytold</sub></td><td>Figma のような UI デザインとプロトタイピングツールをゼロから作った無料のオープンソース版。Rust 製。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/designcraft"><b>designcraft</b></a><br><sub>storytold</sub></td><td>Adobe InDesign のようなページレイアウト・出版エディタをゼロから書き直したオープンソース版。Rust 製。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/deckcraft"><b>deckcraft</b></a><br><sub>storytold</sub></td><td>PowerPoint のようなプレゼンソフトをゼロから書き直したオープンソース版。Rust 製。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

<details>
<summary>このカテゴリをすべて表示 (+32)</summary>

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/soundcraft"><b>soundcraft</b></a><br><sub>storytold</sub></td><td>Pro Tools のような DAW をゼロから書き直したオープンソース版。Rust 製。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/electron/asar"><img src="images/asar-terminal.png" width="160" alt="electron/asar"></a></td><td><a href="https://github.com/electron/asar"><b>asar</b></a><br><sub>electron</sub></td><td>Electron アプリ内のアーカイブを作成・展開</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Caho1/open-claude-ui"><b>open-claude-ui</b></a><br><sub>Caho1</sub></td><td>REA で Claude Desktop の UI とインタラクション物理を抽出した高忠実度リビルド</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/GLinnik21/plx-native"><img src="https://raw.githubusercontent.com/GLinnik21/plx-native/main/docs/screenshots/home.jpg" width="160" alt="GLinnik21/plx-native"></a></td><td><a href="https://github.com/GLinnik21/plx-native"><b>plx-native</b></a><br><sub>GLinnik21</sub></td><td>LG テレビ向けの高速なネイティブ Plex クライアント</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/calfonso/rusternetes"><b>rusternetes</b></a><br><sub>calfonso</sub></td><td>クラウドアプリのほとんどを動かしている Kubernetes を、元の Go コードを包むのではなく Rust でゼロから全部書き直したプロジェクト。公式互換性テストのほとんどをすでに通過している。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/ruvnet/open-claude-code"><img src="https://opengraph.githubassets.com/2dc114b57310b94d39a13829b0f33da68e8640012e263fd2c8a71ca1c7acd1f8/ruvnet/open-claude-code" width="160" alt="ruvnet/open-claude-code"></a></td><td><a href="https://github.com/ruvnet/open-claude-code"><b>open-claude-code</b></a><br><sub>ruvnet</sub></td><td>Anthropic の Claude Code CLI を毎日逆コンパイルしてクリーンルームで再構築したオープン版。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/michaelshimeles/terminal-rs"><img src="https://raw.githubusercontent.com/michaelshimeles/terminal-rs/master/docs/img/overview.png" width="160" alt="michaelshimeles/terminal-rs"></a></td><td><a href="https://github.com/michaelshimeles/terminal-rs"><b>terminal-rs</b></a><br><sub>michaelshimeles</sub></td><td>Rust 製の Bloomberg 風トレーディング端末</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/fabox-os/Pro-Wave"><b>Pro-Wave</b></a><br><sub>fabox-os</sub></td><td>Apple の Logic Pro に似たワークフローを持つ、純粋な Rust でゼロから書き直した無料のオープンソース音楽制作ソフト。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/AlienTechSoftware/notecraft"><b>notecraft</b></a><br><sub>AlienTechSoftware</sub></td><td>Microsoft OneNote をゼロから書き直したオープンソースのクリーンルーム再実装。純正 Rust で作られている。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Xiangyu-CAS/rea-capcut"><b>rea-capcut</b></a><br><sub>Xiangyu-CAS</sub></td><td>REA で CapCut を調べて作り直したオープンソースのオフライン動画編集</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/michaelshimeles/rec-rs"><img src="https://raw.githubusercontent.com/michaelshimeles/rec-rs/main/docs/screenshots/main.png" width="160" alt="michaelshimeles/rec-rs"></a></td><td><a href="https://github.com/michaelshimeles/rec-rs"><b>rec-rs</b></a><br><sub>michaelshimeles</sub></td><td>OBS を参考にした Rust 製の高速 macOS 録画ツール</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/michaelshimeles/sketch"><img src="https://raw.githubusercontent.com/michaelshimeles/sketch/main/docs/screenshots/app_demo.png" width="160" alt="michaelshimeles/sketch"></a></td><td><a href="https://github.com/michaelshimeles/sketch"><b>sketch</b></a><br><sub>michaelshimeles</sub></td><td>Paper を研究して作った Rust 製の無限デザインキャンバス</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/Berny23/slingshot-animals-recomp"><img src="images/Berny23-slingshot-animals-recomp-og.png" width="160" alt="Berny23/slingshot-animals-recomp"></a></td><td><a href="https://github.com/Berny23/slingshot-animals-recomp"><b>slingshot-animals-recomp</b></a><br><sub>Berny23</sub></td><td>昔のAndroid版『アングリーバード』シリーズを、現代のPCやスマホ、Switchのホームブリューでも直接動くように再コンパイルしたプロジェクト。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/lxistired/ledger-reborn"><img src="https://raw.githubusercontent.com/lxistired/ledger-reborn/main/docs/screenshots/accounting.png" width="160" alt="lxistired/ledger-reborn"></a></td><td><a href="https://github.com/lxistired/ledger-reborn"><b>ledger-reborn</b></a><br><sub>lxistired</sub></td><td>QuickBooks for Mac を参考にしたローカル優先の会計アプリ</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/LilZeeCN/zee-rp"><img src="https://raw.githubusercontent.com/LilZeeCN/zee-rp/main/examples/screenshot/source.png" width="160" alt="LilZeeCN/zee-rp"></a></td><td><a href="https://github.com/LilZeeCN/zee-rp"><b>zee-rp</b></a><br><sub>LilZeeCN</sub></td><td>CLI や MCP から Axure RP のプロトタイプを読み書き</td><td>❔ 未確認</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/daijro/paint.rs"><b>paint.rs</b></a><br><sub>daijro</sub></td><td>Paint.NET をゼロから書き直したオープンソースのクリーンルーム再実装。Rust で作られ、Windows・macOS・Linux・ウェブに対応。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/aliasfoxkde/FireCraft"><b>FireCraft</b></a><br><sub>aliasfoxkde</sub></td><td>Adobe Fireworks をゼロから書き直したオープンソースのクリーンルーム再実装。純正 Rust で作られている。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/cudanexus/vd-streamer-linux"><img src="https://opengraph.githubassets.com/1/cudanexus/vd-streamer-linux" width="160" alt="cudanexus/vd-streamer-linux"></a></td><td><a href="https://github.com/cudanexus/vd-streamer-linux"><b>vd-streamer-linux</b></a><br><sub>cudanexus</sub></td><td>Linux デスクトップを Quest・Pico へストリーミング</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Dicklesworthstone/frankentorch"><b>frankentorch</b></a><br><sub>Dicklesworthstone</sub></td><td>PyTorchと同じように動くことを目指した、安全なRustによるゼロからの再実装。勾配計算も含め、決定性と耐久性を追加。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/iammukeshm/hexgrab"><img src="https://opengraph.githubassets.com/1/iammukeshm/hexgrab" width="160" alt="iammukeshm/hexgrab"></a></td><td><a href="https://github.com/iammukeshm/hexgrab"><b>hexgrab</b></a><br><sub>iammukeshm</sub></td><td>PowerToys のバイナリを調べて作った小さな Windows カラーピッカー</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/az9713/wispr-flow-rea-teardown"><img src="https://img.youtube.com/vi/FnB9tHKBJXQ/maxresdefault.jpg" width="160" alt="az9713/wispr-flow-rea-teardown"></a></td><td><a href="https://github.com/az9713/wispr-flow-rea-teardown"><b>wispr-flow-rea-teardown</b></a><br><sub>az9713</sub></td><td>Wispr Flow の音声パイプラインを分解、64 行の再実装付き</td><td>✅ はい</td><td><sub><a href="https://img.youtube.com/vi/FnB9tHKBJXQ/maxresdefault.jpg">動画サムネイル</a></sub></td></tr>
<tr><td><a href="https://github.com/monatis/okur"><img src="images/okur-card.png" width="160" alt="monatis/okur"></a></td><td><a href="https://github.com/monatis/okur"><b>okur</b></a><br><sub>monatis</sub></td><td>JAWS のように動くオープンソースのスクリーンリーダー。JAWS の発話を観察してゼロから再実装。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ripleyXLR8/basecraft"><b>basecraft</b></a><br><sub>ripleyXLR8</sub></td><td>クローズドソースの FileMaker Pro 26 に似た、無料のオープンソースデータベースアプリを純粋な Rust でゼロから作り直し、本物の .fmp12 ファイルを読み書きできる。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/AdamLinCodes/AdamTerm"><img src="https://raw.githubusercontent.com/AdamLinCodes/AdamTerm/main/docs/adamterm.png" width="160" alt="AdamLinCodes/AdamTerm"></a></td><td><a href="https://github.com/AdamLinCodes/AdamTerm"><b>AdamTerm</b></a><br><sub>AdamLinCodes</sub></td><td>Ghostty を調べて作ったミニマルな macOS ターミナル</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/KarlssonChristoffer/DiskLens"><img src="https://opengraph.githubassets.com/1/KarlssonChristoffer/DiskLens" width="160" alt="KarlssonChristoffer/DiskLens"></a></td><td><a href="https://github.com/KarlssonChristoffer/DiskLens"><b>DiskLens</b></a><br><sub>KarlssonChristoffer</sub></td><td>WinDirStat 風に Windows 11 のディスク使用量を可視化</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/sickpyramid/ReaFuse"><img src="https://opengraph.githubassets.com/1/sickpyramid/ReaFuse" width="160" alt="sickpyramid/ReaFuse"></a></td><td><a href="https://github.com/sickpyramid/ReaFuse"><b>ReaFuse</b></a><br><sub>sickpyramid</sub></td><td>REA を使って 2 つの JS/TS プロジェクトを融合</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/laaielichter/Reverseport"><img src="https://raw.githubusercontent.com/laaielichter/Reverseport/main/docs/assets/demo.gif" width="160" alt="laaielichter/Reverseport"></a></td><td><a href="https://github.com/laaielichter/Reverseport"><b>Reverseport</b></a><br><sub>laaielichter</sub></td><td>解析結果を Godot・Unity・Unreal・three.js へ移植</td><td>❔ 未確認</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/chilliesdev/fmseasonhub-re"><b>fmseasonhub-re</b></a><br><sub>chilliesdev</sub></td><td>REA で FM Season Hub アプリを解析したノート</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/glauberlima/open-scrantic"><b>open-scrantic</b></a><br><sub>glauberlima</sub></td><td>REA で逆解析した 1992 年 Johnny Castaway スクリーンセーバーの Rust 再実装</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/pingw33n/OpenRB-338"><img src="https://opengraph.githubassets.com/6166b208fd77e37c32d866e3e3abc15bd2f5860ee0a7fbb76c35044d9273a56f/pingw33n/OpenRB-338" width="160" alt="pingw33n/OpenRB-338"></a></td><td><a href="https://github.com/pingw33n/OpenRB-338"><b>OpenRB-338</b></a><br><sub>pingw33n</sub></td><td>クラシックな ReBirth RB-338 をゼロから書き直した無料のオープンソース版。仮想の TB-303 とドラムマシンでアシッドハウスが作れる</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/OpenMaker-Dev/openmaker"><img src="https://raw.githubusercontent.com/OpenMaker-Dev/openmaker/main/docs/assets/openmaker-logo.svg" width="160" alt="OpenMaker-Dev/openmaker"></a></td><td><a href="https://github.com/OpenMaker-Dev/openmaker"><b>openmaker</b></a><br><sub>OpenMaker-Dev</sub></td><td>クローズドソースのClaris FileMaker Proデータベースアプリの無料オープンソースクリーンルームRust再実装。.fmp12ファイルを開きFileMaker Serverと連携。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/AgentJim26/Rested-RE"><b>Rested-RE</b></a></td><td>クローズドソースの macOS REST クライアント Rested 2.7.1 のクリーンルーム再構築ノート。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

</details>


<a id="atlas-protocol"></a>

## プロトコル / ハードウェア

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/mitmproxy/mitmproxy"><img src="https://mitmproxy.org/screenshot.png" width="160" alt="mitmproxy/mitmproxy"></a></td><td><a href="https://github.com/mitmproxy/mitmproxy"><b>mitmproxy</b></a><br><sub>mitmproxy</sub></td><td>HTTPS 通信をその場で見て書き換える</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/a-funk/open-appleremote"><img src="https://opengraph.githubassets.com/1/a-funk/open-appleremote" width="160" alt="a-funk/open-appleremote"></a></td><td><a href="https://github.com/a-funk/open-appleremote"><b>open-appleremote</b></a><br><sub>a-funk</sub></td><td>初代 Siri Remote を Linux で、ジェスチャーまで対応</td><td>❔ 未確認</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/Slyvan25/OpenGHub"><img src="https://raw.githubusercontent.com/Slyvan25/OpenGHub/master/docs/screenshots/devices.png" width="160" alt="Slyvan25/OpenGHub"></a></td><td><a href="https://github.com/Slyvan25/OpenGHub"><b>OpenGHub</b></a><br><sub>Slyvan25</sub></td><td>G HUB なしで Linux から Logitech 機器を操作</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/EndLess728/MiTV-Remote"><b>MiTV-Remote</b></a><br><sub>EndLess728</sub></td><td>Mac・Android・iPhone から Wi-Fi で Xiaomi テレビを操作</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/B-Howell/soundconnect-desktop"><b>soundconnect-desktop</b></a><br><sub>B-Howell</sub></td><td>Windows デスクトップから Sony の Bluetooth ヘッドホンを操作</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/squirelworks/Graal_analysis"><b>Graal_analysis</b></a><br><sub>squirelworks</sub></td><td>古いオンラインゲーム『Graal』の詳細なリバースエンジニアリングノート。ネットワークプロトコル、ファイル形式、NPCスクリプト言語、クライアント内部をカバー。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ethanntann/massage-chair-mcp"><b>massage-chair-mcp</b></a><br><sub>ethanntann</sub></td><td>クローズドソースのOSIM uDiva3マッサージチェアのBluetooth LEプロトコルを逆解析し、AIエージェントが椅子を操作できるMCPサーバーにした。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/postlund/pyatv"><img src="https://opengraph.githubassets.com/1/postlund/pyatv" width="160" alt="postlund/pyatv"></a></td><td><a href="https://github.com/postlund/pyatv"><b>pyatv</b></a><br><sub>postlund</sub></td><td>Python から Apple TV や AirPlay 機器を操作</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/wireshark/wireshark"><img src="images/wireshark-gui.png" width="160" alt="wireshark/wireshark"></a></td><td><a href="https://github.com/wireshark/wireshark"><b>wireshark</b></a><br><sub>wireshark</sub></td><td>ネットワーク上のパケットをすべてデコードして見る</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/secdev/scapy"><b>scapy</b></a><br><sub>secdev</sub></td><td>パケットの生成・捕捉・解析を行う Python ライブラリ。ネットワークプロトコルの逆解析と検証に使う。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

<a id="atlas-firmware"></a>

## ファームウェア / ドライバ

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/ReFirmLabs/binwalk"><img src="https://raw.githubusercontent.com/ReFirmLabs/binwalk/master/images/output.png" width="160" alt="ReFirmLabs/binwalk"></a></td><td><a href="https://github.com/ReFirmLabs/binwalk"><b>binwalk</b></a><br><sub>ReFirmLabs</sub></td><td>ファームウェアイメージの中身を見つけて取り出す</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/qilingframework/qiling"><img src="https://raw.githubusercontent.com/qilingframework/theme.qiling.io/master/source/img/fuzzer.jpg?raw=true" width="160" alt="qilingframework/qiling"></a></td><td><a href="https://github.com/qilingframework/qiling"><b>qiling</b></a><br><sub>qilingframework</sub></td><td>OS や CPU をまたいでバイナリをエミュレート・計測</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/LongSoft/UEFITool"><b>UEFITool</b></a><br><sub>LongSoft</sub></td><td>UEFI ファームウェアイメージの閲覧・編集ツール。新エンジンの編集機能は未完成。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/QuixiAI/nvdriver"><img src="images/nvdriver.png" width="160" alt="nvdriver"></a></td><td><a href="https://github.com/QuixiAI/nvdriver"><b>nvdriver</b></a></td><td>NVIDIA GPU向けオープンソースのRust製Linuxカーネルドライバー。クローズドソースドライバーをAI（REA含む）で逆解析。ドロップイン置換可能。</td><td>✅ はい</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/chipsec/chipsec"><b>chipsec</b></a><br><sub>chipsec</sub></td><td>Intel / AMD システムのプラットフォームファームウェア、BIOS、UEFI セキュリティを評価するフレームワーク。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/attify/firmware-analysis-toolkit">プレビューを表示できません · 元のプロジェクトへ</a></td><td><a href="https://github.com/attify/firmware-analysis-toolkit"><b>firmware-analysis-toolkit</b></a><br><sub>attify</sub></td><td>IoT ファームをエミュレートして安全に調べる</td><td>いいえ</td><td><sub><a href="https://github.com/attify/firmware-analysis-toolkit">リポジトリカード</a></sub></td></tr>
<tr><td><a href="https://github.com/travisgoodspeed/md380tools">プレビューを表示できません · 元のプロジェクトへ</a></td><td><a href="https://github.com/travisgoodspeed/md380tools"><b>md380tools</b></a><br><sub>travisgoodspeed</sub></td><td>TYT MD-380 無線機用のカスタムファームパッチ</td><td>いいえ</td><td><sub><a href="https://github.com/travisgoodspeed/md380tools">リポジトリカード</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/iampaulc/lumix-upd-toolkit"><b>Lumix UPD Toolkit</b></a></td><td>パナソニックの Lumix カメラのクローズドソースファームウェアを復号・展開・完全にデコンパイルできるコマンドラインツール。研究や改造に使えます。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/grisuno/VSL-DSP"><img src="https://opengraph.githubassets.com/1/grisuno/VSL-DSP" width="160" alt="grisuno/VSL-DSP"></a></td><td><a href="https://github.com/grisuno/VSL-DSP"><b>VSL-DSP</b></a><br><sub>grisuno</sub></td><td>PreSonus AudioBox VSL 用の Linux カーネルモジュール</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/ghidraninja/game-and-watch-backup"><img src="https://img.youtube.com/vi/-MzmoEFs0bQ/maxresdefault.jpg" width="160" alt="ghidraninja/game-and-watch-backup"></a></td><td><a href="https://github.com/ghidraninja/game-and-watch-backup"><b>game-and-watch-backup</b></a><br><sub>ghidraninja</sub></td><td>手持ちの Game &amp; Watch のファームをバックアップ・復元</td><td>いいえ</td><td><sub><a href="https://img.youtube.com/vi/-MzmoEFs0bQ/maxresdefault.jpg">動画サムネイル</a></sub></td></tr>
<tr><td><a href="https://github.com/onekey-sec/unblob"><img src="images/unblob-terminal.png" width="160" alt="onekey-sec/unblob"></a></td><td><a href="https://github.com/onekey-sec/unblob"><b>unblob</b></a><br><sub>onekey-sec</sub></td><td>ほぼあらゆるファームやコンテナ形式を再帰的に展開</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/nicolvus/a6000-fw-decomp"><b>a6000-fw-decomp</b></a><br><sub>nicolvus</sub></td><td>REA と Ghidra で Sony A6000 のファームウェアを解析</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/mwdmwd/sc26re"><img src="https://opengraph.githubassets.com/74949174984222a78faaa819af4b7e2ef4275ea8b59fcd9ba4cb250b2f0d1bde/mwdmwd/sc26re" width="160" alt="mwdmwd/sc26re"></a></td><td><a href="https://github.com/mwdmwd/sc26re"><b>sc26re</b></a><br><sub>mwdmwd</sub></td><td>2026年のSteamコントローラー公式ファームウェアを置き換えることを目指した実験的なオープンソースファームウェアと、その解析ツール。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
</table>

<a id="atlas-security"></a>

## セキュリティ / 評価

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/morluto/rea/discussions/2254"><img src="images/rea-discussion-2254.png" width="160" alt="REA discussion #2254"></a></td><td><a href="https://github.com/morluto/rea/discussions/2254"><b>REA discussion #2254</b></a></td><td>シンボルなし bzip2 を解析し、元のビルドと照合</td><td>✅ はい</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RyanDFIR/hindsight"><b>hindsight</b></a><br><sub>RyanDFIR</sub></td><td>Browser-forensics parser that correlates Chromium and Firefox profile artifacts into timelines and exportable reports.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/doyensec/electronegativity"><b>electronegativity</b></a><br><sub>doyensec</sub></td><td>Archived Electron static-analysis scanner for security misconfigurations and anti-patterns.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/doyensec/ElectroNG"><b>ElectroNG</b></a><br><sub>doyensec</sub></td><td>Open-source successor to Electronegativity for auditing Electron security configurations and implementation patterns.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/UnknownHacker1/rea-groundtruth"><img src="https://opengraph.githubassets.com/1/UnknownHacker1/rea-groundtruth" width="160" alt="UnknownHacker1/rea-groundtruth"></a></td><td><a href="https://github.com/UnknownHacker1/rea-groundtruth"><b>rea-groundtruth</b></a><br><sub>UnknownHacker1</sub></td><td>REA のレポートを実際のソースと突き合わせる</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/az9713/REA-demo"><img src="https://opengraph.githubassets.com/1/az9713/REA-demo" width="160" alt="az9713/REA-demo"></a></td><td><a href="https://github.com/az9713/REA-demo"><b>REA-demo</b></a><br><sub>az9713</sub></td><td>REA が自分自身を解析、反証可能な予測付き</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/NullLabTests/OpenBSD_netcat_REA"><img src="https://raw.githubusercontent.com/NullLabTests/OpenBSD_netcat_REA/main/assets/rea-pipeline.png" width="160" alt="NullLabTests/OpenBSD_netcat_REA"></a></td><td><a href="https://github.com/NullLabTests/OpenBSD_netcat_REA"><b>OpenBSD_netcat_REA</b></a><br><sub>NullLabTests</sub></td><td>REA と Ghidra で netcat-openbsd を静的解析</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/pablodiazjorge/rea-lab"><img src="https://opengraph.githubassets.com/1/pablodiazjorge/rea-lab" width="160" alt="pablodiazjorge/rea-lab"></a></td><td><a href="https://github.com/pablodiazjorge/rea-lab"><b>rea-lab</b></a><br><sub>pablodiazjorge</sub></td><td>Windows + Ghidra の演習と事前登録した REA 評価</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ljagiello/ctf-skills"><b>ctf-skills</b></a><br><sub>ljagiello</sub></td><td>CTF agent skills for reversing and related challenge categories, with challenge routing and reproducible writeups.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/MobSF/Mobile-Security-Framework-MobSF"><b>Mobile-Security-Framework-MobSF</b></a><br><sub>MobSF</sub></td><td>Automated mobile application security assessment workbench with static and dynamic analysis; not a source-reconstruction engine.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
</table>

<a id="atlas-tooling"></a>

## リバースエンジニアリングツール

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td>—</td><td><a href="https://github.com/morluto/rea"><b>rea</b></a><br><sub>morluto</sub></td><td>Evidence-oriented CLI and MCP toolkit for native, Android, JavaScript/Electron and firmware analysis; third-party engines are separate.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/NationalSecurityAgency/ghidra"><img src="images/ghidra-gui.png" width="160" alt="NationalSecurityAgency/ghidra"></a></td><td><a href="https://github.com/NationalSecurityAgency/ghidra"><b>ghidra</b></a><br><sub>NationalSecurityAgency</sub></td><td>NSA が公開する無料の逆コンパイラ・逆アセンブラ</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ChromeDevTools/chrome-devtools-mcp"><b>chrome-devtools-mcp</b></a><br><sub>ChromeDevTools</sub></td><td>Official Chrome DevTools integration for agent-driven browser inspection, network debugging, performance traces and automation.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/WerWolv/ImHex"><img src="images/imhex-gui.png" width="160" alt="WerWolv/ImHex"></a></td><td><a href="https://github.com/WerWolv/ImHex"><b>ImHex</b></a><br><sub>WerWolv</sub></td><td>構造を自動で読み解くパターン言語付きの HEX エディタ</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/craft-anything"><b>craft-anything</b></a><br><sub>storytold</sub></td><td>Web・アプリ・ゲーム向けの Rust 製逆解析・AI 再構築基盤。CLI/MCP 対応の初期アルファ版で、一部の動的解析・エージェント連携は未検証。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/zhaoxuya520/reverse-skill"><b>reverse-skill</b></a><br><sub>zhaoxuya520</sub></td><td>Agent skill router and playbooks for Android, native binaries, JavaScript, CTF and firmware, with evidence and reporting workflows.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/microsoft/playwright-mcp"><b>playwright-mcp</b></a><br><sub>microsoft</sub></td><td>Official Playwright MCP server for structured accessibility-based browser interaction and exploratory testing.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/iBotPeaches/Apktool"><img src="images/apktool-terminal.png" width="160" alt="iBotPeaches/Apktool"></a></td><td><a href="https://github.com/iBotPeaches/Apktool"><b>Apktool</b></a><br><sub>iBotPeaches</sub></td><td>Android APK を展開・解析・再ビルド</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td><a href="https://github.com/icsharpcode/ILSpy"><img src="https://opengraph.githubassets.com/1/icsharpcode/ILSpy" width="160" alt="icsharpcode/ILSpy"></a></td><td><a href="https://github.com/icsharpcode/ILSpy"><b>ILSpy</b></a><br><sub>icsharpcode</sub></td><td>どんな .NET アセンブリも C# に戻す</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/radareorg/radare2"><img src="https://raw.githubusercontent.com/radareorg/radare2/master/doc/images/shot.png" width="160" alt="radareorg/radare2"></a></td><td><a href="https://github.com/radareorg/radare2"><b>radare2</b></a><br><sub>radareorg</sub></td><td>スクリプト可能なコマンドラインのリバースエンジニアリング基盤</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/rizinorg/cutter"><img src="https://raw.githubusercontent.com/rizinorg/cutter/dev/docs/source/images/screenshot.png" width="160" alt="rizinorg/cutter"></a></td><td><a href="https://github.com/rizinorg/cutter"><b>cutter</b></a><br><sub>rizinorg</sub></td><td>Rizin ベースの使いやすいリバースエンジニアリング GUI</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/microsoft/playwright-cli"><b>playwright-cli</b></a><br><sub>microsoft</sub></td><td>Playwright command-line browser actions and reusable agent skills for screenshots, selectors, recordings and testing.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Gallopsled/pwntools"><b>pwntools</b></a><br><sub>Gallopsled</sub></td><td>Python framework for CTF experiments and binary-analysis automation; component licenses vary.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/mrexodia/ida-pro-mcp"><img src="https://img.youtube.com/vi/iFxNuk3kxhk/0.jpg" width="160" alt="mrexodia/ida-pro-mcp"></a></td><td><a href="https://github.com/mrexodia/ida-pro-mcp"><b>ida-pro-mcp</b></a><br><sub>mrexodia</sub></td><td>IDA Pro 用 MCP ブリッジ。現在は公式 HexRaysSA/ida-mcp を推奨。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/LaurieWired/GhidraMCP"><img src="https://github.com/user-attachments/assets/4986d702-be3f-4697-acce-aea55cd79ad3" width="160" alt="LaurieWired/GhidraMCP"></a></td><td><a href="https://github.com/LaurieWired/GhidraMCP"><b>GhidraMCP</b></a><br><sub>LaurieWired</sub></td><td>AI アシスタント（Claude など）が無料のリバースエンジニアリングツール Ghidra を直接操作できるようにする橋。AI がデコンパイルや関数リネームを代行できる。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
</table>

<details>
<summary>このカテゴリをすべて表示 (+145)</summary>

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/dnSpyEx/dnSpy"><img src="https://raw.githubusercontent.com/dnSpyEx/dnSpy/master/images/debug-animated.gif" width="160" alt="dnSpyEx/dnSpy"></a></td><td><a href="https://github.com/dnSpyEx/dnSpy"><b>dnSpy</b></a><br><sub>dnSpyEx</sub></td><td>ソースなしで .NET アセンブリをデバッグ・編集</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/pwndbg/pwndbg"><b>pwndbg</b></a><br><sub>pwndbg</sub></td><td>GDB and LLDB extension for low-level debugging and reverse engineering; LLDB support is still early-stage.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/unicorn-engine/unicorn"><b>unicorn</b></a><br><sub>unicorn-engine</sub></td><td>Multi-architecture CPU emulation framework for isolated code execution, instrumentation and reverse-engineering experiments.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/angr/angr">プレビューを表示できません · 元のプロジェクトへ</a></td><td><a href="https://github.com/angr/angr"><b>angr</b></a><br><sub>angr</sub></td><td>Python でシンボリック実行とバイナリ解析</td><td>いいえ</td><td><sub><a href="https://github.com/angr/angr">リポジトリカード</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/capstone-engine/capstone"><b>capstone</b></a><br><sub>capstone-engine</sub></td><td>リバースエンジニアリングツールの基盤として使われるマルチアーキテクチャ・ディスアセンブリフレームワーク。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/SimoneAvogadro/android-reverse-engineering-skill"><b>android-reverse-engineering-skill</b></a><br><sub>SimoneAvogadro</sub></td><td>Android static-analysis skill for APK/XAPK/JAR/AAR inspection, Kotlin metadata recovery and HTTP API documentation.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/avast/retdec"><img src="https://user-images.githubusercontent.com/20342097/35865940-2288d66a-0b56-11e8-9a92-d154b7111053.png" width="160" alt="avast/retdec"></a></td><td><a href="https://github.com/avast/retdec"><b>retdec</b></a><br><sub>avast</sub></td><td>多様なアーキテクチャの機械語を C へ逆コンパイル</td><td>いいえ</td><td><sub>メンテナー投稿</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/WebAssembly/wabt"><b>wabt</b></a><br><sub>WebAssembly</sub></td><td>WebAssembly toolkit for binary/text conversion, validation, disassembly, interpretation and C translation.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/qybaihe/bla"><img src="images/bla-og.png" width="160" alt="qybaihe/bla"></a></td><td><a href="https://github.com/qybaihe/bla"><b>bla</b></a><br><sub>qybaihe</sub></td><td>ソフトウェアのビルド成果物にデコイとノイズを加えて、AI 逆解析ツールがトークンを浪費するようにし、プログラム自体は全く同じように動作させる。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/albertan017/LLM4Decompile"><b>LLM4Decompile</b></a><br><sub>albertan017</sub></td><td>LLM ベースのバイナリデコンパイル向け研究モデルとツール（オープンウェイト）。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/androguard/androguard"><b>androguard</b></a><br><sub>androguard</sub></td><td>Python framework for APK/DEX structure and cross-reference analysis; development-branch capabilities may differ from PyPI releases.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/bethington/ghidra-mcp"><img src="https://opengraph.githubassets.com/644e077ce9f66c8c04b0eb062e65f17bc2869f1f79bcf2ae86302fa537cc8e5a/bethington/ghidra-mcp" width="160" alt="bethington/ghidra-mcp"></a></td><td><a href="https://github.com/bethington/ghidra-mcp"><b>ghidra-mcp</b></a><br><sub>bethington</sub></td><td>Ghidra の中で AI エージェントが 200 以上のツールを使ってリバースエンジニアリングできるようにする MCP サーバー。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/mandiant/capa"><img src="https://raw.githubusercontent.com/mandiant/capa/master/doc/img/capa_web_explorer.png" width="160" alt="mandiant/capa"></a></td><td><a href="https://github.com/mandiant/capa"><b>capa</b></a><br><sub>mandiant</sub></td><td>実行ファイルに「何ができるか」を聞き、ATT&amp;CK 付きで答えを得る</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/aicodeking/leanrea"><b>leanrea</b></a><br><sub>aicodeking</sub></td><td>REA の MCP 層を置き換える軽量スキル。エージェントが CLI ツールを直接駆動</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/alphaSeclab/awesome-reverse-engineering"><b>awesome-reverse-engineering</b></a><br><sub>alphaSeclab</sub></td><td>主要プラットフォームと領域をカバーする大規模なリバースエンジニアリングツール/リソース集。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/elripalda/RecompLauncher"><b>RecompLauncher</b></a></td><td>PCの再コンパイルプロジェクトを一か所で探して、インストールして、更新して、遊べるランチャー。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/rizinorg/rizin"><img src="https://rizin.re/images/rizin_preview.png" width="160" alt="rizinorg/rizin"></a></td><td><a href="https://github.com/rizinorg/rizin"><b>rizin</b></a><br><sub>rizinorg</sub></td><td>radare2 から派生した UNIX 流のリバースエンジニアリング基盤</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/mandiant/flare-floss"><img src="images/floss-terminal.png" width="160" alt="mandiant/flare-floss"></a></td><td><a href="https://github.com/mandiant/flare-floss"><b>flare-floss</b></a><br><sub>mandiant</sub></td><td>マルウェアに隠された難読化文字列を取り出す</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/SubmitGame/awesome-decomp-games"><b>awesome-decomp-games</b></a><br><sub>SubmitGame</sub></td><td>評価付き・自動更新のゲーム decomp / recomp / ソースポート / エンジンリメイク一覧</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/j4k0xb/webcrack"><b>webcrack</b></a><br><sub>j4k0xb</sub></td><td>JavaScript deobfuscation and bundle-unpacking tool for supported obfuscator.io, webpack and Browserify patterns.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/zinja-coder/jadx-ai-mcp"><b>jadx-ai-mcp</b></a><br><sub>zinja-coder</sub></td><td>JADX 用 MCP プラグイン。AI エージェントが Android APK/DEX をデコンパイル・ナビゲート可能。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/morluto/awesome-reverse-engineering"><b>awesome-reverse-engineering</b></a><br><sub>morluto</sub></td><td>RE ツールと学習リソースの厳選入門リスト（バイナリ、アプリ、ファームウェア、フォーマット、プロトコル）。REA 作者による。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/P4nda0s/reverse-skills"><b>reverse-skills</b></a><br><sub>P4nda0s</sub></td><td>Skills for interpreting IDA exports, recovering symbols and structures, and Frida/Unicorn-assisted analysis; MIT is claimed only in the README.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/cranebeaker/coop-anything"><b>coop-anything</b></a><br><sub>cranebeaker</sub></td><td>REA でエントリポイントを調査し、シングルプレイゲームに協力モードを追加する MCP サーバー</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/R0Y00/Xbox2Windows"><b>Xbox2Windows</b></a><br><sub>R0Y00</sub></td><td>Xbox Series X|S（Scarlett）の静的再コンパイル研究。マシンコードを C++、シェーダーを DXIL に変換し、x64 Windows + D3D12 でネイティブ実行。ソースビルドの CPU/GPU テストあり。フルゲーム起動は未検証。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/P4nda0s/IDA-NO-MCP"><b>IDA-NO-MCP</b></a><br><sub>P4nda0s</sub></td><td>Exports IDA decompilation and call relationships into agent-readable files; no explicit root license file was found.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/alexgaoth/awesome-reverse-engineered"><b>awesome-reverse-engineered</b></a><br><sub>alexgaoth</sub></td><td>誰かがクローズドなアプリ・ゲーム・API・デバイスをリバースエンジニアリングした結果生まれたオープンソースプロジェクトを 1.7 万以上集めた検索可能なカタログ。検索サイトと MCP サーバー付き。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/WhiteNightShadow/hello_js_reverse_skill"><b>hello_js_reverse_skill</b></a><br><sub>WhiteNightShadow</sub></td><td>A JavaScript-analysis skill that routes signature, obfuscation, cookie and WASM investigations through controlled experiments and browser evidence.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/LING71671/open-reverselab"><b>open-reverselab</b></a><br><sub>LING71671</sub></td><td>Agent-oriented reverse-engineering workbench combining MCP tools, a knowledge base and evidence workspaces; review the license and disclaimer.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Noelo-Lab/kuna"><b>kuna</b></a><br><sub>Noelo-Lab</sub></td><td>AIエージェント優先のデコンパイラ。元々GhidraからRustに移植され、AIエージェントが自動的に改善し続けられるように設計されている。</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/cyberkaida/reverse-engineering-assistant"><img src="images/reva-card.jpg" width="160" alt="cyberkaida/reverse-engineering-assistant"></a></td><td><a href="https://github.com/cyberkaida/reverse-engineering-assistant"><b>reverse-engineering-assistant</b></a><br><sub>cyberkaida</sub></td><td>AI が Ghidra（NSA の無料リバースエンジニアリングツール）を操作するもう一つの方法。AI に小さく集中したツールを与え、大きなプログラムでも混乱しにくくする。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/zinja-coder/jadx-mcp-server"><b>jadx-mcp-server</b></a><br><sub>zinja-coder</sub></td><td>MCP server that exposes Android decompilation context through the companion JADX-AI-MCP plugin.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/symgraph/GhidrAssist"><b>GhidrAssist</b></a><br><sub>symgraph</sub></td><td>Ghidra 用 LLM 拡張。デコンパイル結果のリネーム・説明・解析を支援。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/decompme/decomp.me"><img src="https://opengraph.githubassets.com/1/decompme/decomp.me" width="160" alt="decompme/decomp.me"></a></td><td><a href="https://github.com/decompme/decomp.me"><b>decomp.me</b></a><br><sub>decompme</sub></td><td>ブラウザで共同逆コンパイル、一致ビルドを目指す</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/1llu50ry/mcp-reverse"><b>mcp-reverse</b></a><br><sub>1llu50ry</sub></td><td>多数のリバースエンジニアリングツールとスキルベースをまとめた MCP サーバー。AI エージェントがバイナリやゲームを解析できる</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/1llu50ry/Decompile"><b>Decompile</b></a><br><sub>1llu50ry</sub></td><td>AIエージェントが Ghidra、IDA、radare2、Frida など多数のリバースエンジニアリングツールを使えるようにする MCP サーバー。スキル知識ベースも付属。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Fausto-404/js-reverse-automation--skill"><b>js-reverse-automation--skill</b></a><br><sub>Fausto-404</sub></td><td>An evidence-driven JavaScript workflow that combines Chrome DevTools MCP with runtime probes and JSRPC, Flask and Burp artifact generation.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/WhiteNightShadow/camoufox-reverse-mcp"><b>camoufox-reverse-mcp</b></a><br><sub>WhiteNightShadow</sub></td><td>Camoufox-based MCP server for JavaScript runtime inspection, script search, network capture, hooks and offline signer verification.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/radareorg/r2ai"><b>r2ai</b></a><br><sub>radareorg</sub></td><td>radare2 用の LLM ベースのリバースツールとプラグイン</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/dnakov/frida-mcp"><b>frida-mcp</b></a><br><sub>dnakov</sub></td><td>Community MCP bridge for Frida devices, processes and JavaScript sessions; check maintenance and version compatibility.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/songshikang0111/awesome-REA-cases"><b>awesome-REA-cases</b></a><br><sub>songshikang0111</sub></td><td>AI エージェントと REA がクローズドなソフトウェアやゲームをリバースエンジニアリングまたは再構築した事例の頻繁に更新されるコレクション。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/fosdickio/binary_ninja_mcp"><b>binary_ninja_mcp</b></a><br><sub>fosdickio</sub></td><td>LLM エージェントが Binary Ninja を操作できる MCP サーバー（デコンパイル、xref、リネームなど）。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/maluramichael/awesome-reverse-engineer-anything"><b>awesome-reverse-engineer-anything</b></a><br><sub>maluramichael</sub></td><td>クローズドなアプリやゲーム、コンソール、デバイスをリバースエンジニアリングしたオープンプロジェクトと、使われたツールの毎日更新リスト。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/abedegno/borland-reborn"><b>borland-reborn</b></a><br><sub>abedegno</sub></td><td>クローズドソースのBorland DOSコンパイラをオープンソースで復元。バイト単位で元のバイナリを再構築。最初はBorland C++ 2.0のBCC.EXE。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/radareorg/radare2-mcp"><b>radare2-mcp</b></a><br><sub>radareorg</sub></td><td>radare2 公式 MCP stdio サーバー</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/TGP482/XboxXBERecomp"><img src="https://opengraph.githubassets.com/2b79758b5e714943b2cb78b128723b30c24d721fff1df78e36a7bf0a76ce48da/TGP482/XboxXBERecomp" width="160" alt="TGP482/XboxXBERecomp"></a></td><td><a href="https://github.com/TGP482/XboxXBERecomp"><b>XboxXBERecomp</b></a><br><sub>TGP482</sub></td><td>オリジナルの Xbox ゲームファイルを、エミュレーターなしで Windows 上で動くネイティブプログラムに変換する無料ツール。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/exoteric33/ps2-native-recomp"><b>ps2-native-recomp</b></a><br><sub>exoteric33</sub></td><td>自分の持っている PS2 ディスクを静的再コンパイルでネイティブ Windows/Linux プログラムに</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/Laupetin/OpenAssetTools"><img src="https://opengraph.githubassets.com/19c0498d73fabb1337ca6bb478c40dc162c6274623afecd9390029cb06b0cbd3/Laupetin/OpenAssetTools" width="160" alt="Laupetin/OpenAssetTools"></a></td><td><a href="https://github.com/Laupetin/OpenAssetTools"><b>OpenAssetTools</b></a><br><sub>Laupetin</sub></td><td>古い Call of Duty シリーズのアセットを抽出・改造するためのオープンソースツール。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/sp00nznet/pcrecomp"><b>pcrecomp</b></a><br><sub>sp00nznet</sub></td><td>古いPCソフト（DOS、Windows 16/32/64bitなど）を分解して、エミュレータなしで現代のネイティブコードとして再構築する統合ツールボックス。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/isledecomp/reccmp"><img src="images/reccmp-og.png" width="160" alt="isledecomp/reccmp"></a></td><td><a href="https://github.com/isledecomp/reccmp"><b>reccmp</b></a><br><sub>isledecomp</sub></td><td>書き直したゲームコードが元のバイナリと一致するかを確認するツール群。LEGO Island の逆コンパイルから生まれました。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/crowdere/Awesome-RE-MCP"><b>Awesome-RE-MCP</b></a><br><sub>crowdere</sub></td><td>MCP サーバーを持つリバースエンジニアリングツールの厳選リスト。AI アシスタントが Ghidra や IDA などを駆動できるようにする。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/SwitchRECOMP-Dev/Switch2RECOMP"><img src="https://opengraph.githubassets.com/1/SwitchRECOMP-Dev/Switch2RECOMP" width="160" alt="SwitchRECOMP-Dev/Switch2RECOMP"></a></td><td><a href="https://github.com/SwitchRECOMP-Dev/Switch2RECOMP"><b>Switch2RECOMP</b></a><br><sub>SwitchRECOMP-Dev</sub></td><td>任天堂SwitchとSwitch 2のゲームのマシンコードを一度翻訳して、ネイティブのWindowsやLinuxプログラムに変える無料のオープンソースツール。自分のコピーをエミュレータなしでPCで遊べます。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/ruvnet/rudevolution"><img src="images/rudevolution-og.jpg" width="160" alt="ruvnet/rudevolution"></a></td><td><a href="https://github.com/ruvnet/rudevolution"><b>rudevolution</b></a><br><sub>ruvnet</sub></td><td>圧縮された JavaScript バンドルを AI で逆コンパイルし、読みやすい名前やモジュール構造を復元し、完全性チェックを付けて閉じたウェブアプリを調べやすくするツール。</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td><a href="https://github.com/GF007/game-rebuild-kit"><img src="https://opengraph.githubassets.com/1/GF007/game-rebuild-kit" width="160" alt="GF007/game-rebuild-kit"></a></td><td><a href="https://github.com/GF007/game-rebuild-kit"><b>game-rebuild-kit</b></a><br><sub>GF007</sub></td><td>どんなクローズドソースのゲームでもAIエージェントが分解して、ロジックやアニメーション、グラフィックの仕組みを理解し、面白い部分を作り直せるようにするツールキットとスキル。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Wholiver/metis-reverse"><b>metis-reverse</b></a></td><td>AI コーディングエージェントがクローズドソースのバイナリを解析し、証拠付きで関数を逆コンパイルできるオープンソースの MCP ツール。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/ShadowSwaps/REA-Reconstruction-Companion"><img src="https://opengraph.githubassets.com/1/ShadowSwaps/REA-Reconstruction-Companion" width="160" alt="ShadowSwaps/REA-Reconstruction-Companion"></a></td><td><a href="https://github.com/ShadowSwaps/REA-Reconstruction-Companion"><b>REA-Reconstruction-Companion</b></a><br><sub>ShadowSwaps</sub></td><td>再構築を常に証拠と結びつけるエージェントスキル</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/DiscoverBox/awesome-ai-reverse-engineering"><img src="images/awesome-ai-re-og.jpg" width="160" alt="DiscoverBox/awesome-ai-reverse-engineering"></a></td><td><a href="https://github.com/DiscoverBox/awesome-ai-reverse-engineering"><b>awesome-ai-reverse-engineering</b></a><br><sub>DiscoverBox</sub></td><td>ウェブサイト、ネイティブバイナリ、Android/iOS アプリ、ネットワークトラフィックを対象とした AI 支援リバースエンジニアリングツール、MCP サーバー、スキル、エージェントの厳選リスト。</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td><a href="https://github.com/czcdr/dsh-plugin-rea"><img src="https://raw.githubusercontent.com/czcdr/dsh-plugin-rea/main/assets/screenshot-1.png" width="160" alt="czcdr/dsh-plugin-rea"></a></td><td><a href="https://github.com/czcdr/dsh-plugin-rea"><b>dsh-plugin-rea</b></a><br><sub>czcdr</sub></td><td>DeepSeek Harness で REA を、Ghidra も自動導入</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/FurkanAnc/totk-launcher"><b>totk-launcher</b></a><br><sub>FurkanAnc</sub></td><td>既存の『ゼルダの伝説 ティアーズ オブ ザ キングダム』PC 再コンパイル版用のランチャー。設定変更、キー割り当て、実績、セーブバックアップ、チートができる。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/rizinorg/jsdec"><img src="https://opengraph.githubassets.com/1/rizinorg/jsdec" width="160" alt="rizinorg/jsdec"></a></td><td><a href="https://github.com/rizinorg/jsdec"><b>jsdec</b></a><br><sub>rizinorg</sub></td><td>手書きアセンブリからも読みやすい疑似 C を出す Rizin 用デコンパイラ</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/0xshlomil/ida-free-mcp"><img src="https://opengraph.githubassets.com/1/0xshlomil/ida-free-mcp" width="160" alt="0xshlomil/ida-free-mcp"></a></td><td><a href="https://github.com/0xshlomil/ida-free-mcp"><b>ida-free-mcp</b></a><br><sub>0xshlomil</sub></td><td>MCP 経由で AI エージェントから IDA Free を使う</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/Artesiana/bridge-anything"><img src="https://opengraph.githubassets.com/1/Artesiana/bridge-anything" width="160" alt="Artesiana/bridge-anything"></a></td><td><a href="https://github.com/Artesiana/bridge-anything"><b>bridge-anything</b></a><br><sub>Artesiana</sub></td><td>APIのない古いソフトの中をREAという逆解析ツールで調べ、自分のアプリがそのデータと話せる小さな橋を作る、AIコーディングエージェント向けのスキル。</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/akitaonrails/rea-launcher-sdk"><img src="images/launcher-sdk-og.png" width="160" alt="akitaonrails/rea-launcher-sdk"></a></td><td><a href="https://github.com/akitaonrails/rea-launcher-sdk"><b>rea-launcher-sdk</b></a><br><sub>akitaonrails</sub></td><td>AIコーディングエージェントが古いPCゲーム用のモダンなランチャーを作るのを助けるツールキット。REAのリバースエンジニアリングツールを使って、AIが元のゲームを解析し、今のパソコンでより良く動くようにする。</td><td>✅ はい</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/NightSightProductions/Recomp-Framework"><b>Recomp-Framework</b></a><br><sub>NightSightProductions</sub></td><td>Windowsゲームや古いMacゲームを静的再コンパイルして、Apple Silicon Mac上でネイティブに動かせるようにするオープンソースツール。DOOM（2016）Recompなどのポート作成に使われています。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/dav1dngy/era-agent"><img src="https://raw.githubusercontent.com/dav1dngy/era-agent/main/docs/assets/screenshots/01-main-workspace.png" width="160" alt="dav1dngy/era-agent"></a></td><td><a href="https://github.com/dav1dngy/era-agent"><b>era-agent</b></a><br><sub>dav1dngy</sub></td><td>証拠駆動で自己改善を試みるリバースエンジニアリング用エージェント</td><td>❔ 未確認</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/bloodborne-native/bloodborne-recomp"><img src="https://opengraph.githubassets.com/63258707a7e013050b276ecbff0bd2b5e5e4255f40a90cde2cff85163246831a/bloodborne-native/bloodborne-recomp" width="160" alt="bloodborne-native/bloodborne-recomp"></a></td><td><a href="https://github.com/bloodborne-native/bloodborne-recomp"><b>bloodborne-recomp</b></a><br><sub>bloodborne-native</sub></td><td>自分の持っている PS4 ゲーム『Bloodborne』を、エミュレーターなしでパソコン上で動くネイティブコードに変換する無料ツール。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/ratman-bit/Rewind-IL2CPP-Decompiler"><img src="https://opengraph.githubassets.com/1/ratman-bit/Rewind-IL2CPP-Decompiler" width="160" alt="ratman-bit/Rewind-IL2CPP-Decompiler"></a></td><td><a href="https://github.com/ratman-bit/Rewind-IL2CPP-Decompiler"><b>Rewind-IL2CPP-Decompiler</b></a><br><sub>ratman-bit</sub></td><td>IL2CPP でネイティブコードにコンパイルされた Unity ゲームを、実際のメソッド本体付きの読める C# に復元するツール。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/tanepiper/game-frame"><b>game-frame</b></a><br><sub>tanepiper</sub></td><td>配布ファイルからエージェントがゲームを解析するフレームワーク</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/alexmi256/rea-agent-docker"><img src="https://opengraph.githubassets.com/1/alexmi256/rea-agent-docker" width="160" alt="alexmi256/rea-agent-docker"></a></td><td><a href="https://github.com/alexmi256/rea-agent-docker"><b>rea-agent-docker</b></a><br><sub>alexmi256</sub></td><td>Ghidra・Hopper・IDA 版がある REA の Docker イメージ</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/BurnoutDecomp/BP-Decomp_Workflow"><img src="https://opengraph.githubassets.com/1/BurnoutDecomp/BP-Decomp_Workflow" width="160" alt="BurnoutDecomp/BP-Decomp_Workflow"></a></td><td><a href="https://github.com/BurnoutDecomp/BP-Decomp_Workflow"><b>BP-Decomp_Workflow</b></a><br><sub>BurnoutDecomp</sub></td><td>『バーンアウトパラダイス』の逆解析・デコンパイルを助けるツールとワークフローのリポジトリ。スクリプト、IDAデータベース、エージェント調整を含む。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/sp00nznet/snesrecomp"><img src="https://opengraph.githubassets.com/7d6ac1995d211cb9762cf6f1d99ffde8ed93c0c982a794314e59abdfe8699c76/sp00nznet/snesrecomp" width="160" alt="sp00nznet/snesrecomp"></a></td><td><a href="https://github.com/sp00nznet/snesrecomp"><b>snesrecomp</b></a><br><sub>sp00nznet</sub></td><td>再コンパイルしたSNESゲームコードを、本物の画面と音付きのネイティブ移植にするためのハードウェアライブラリ。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/DatanoiseTV/revenant"><img src="images/revenant-card.png" width="160" alt="DatanoiseTV/revenant"></a></td><td><a href="https://github.com/DatanoiseTV/revenant"><b>revenant</b></a><br><sub>DatanoiseTV</sub></td><td>放棄されたファームウェアやバイナリを LLM で自動解析し、ピンマップや再実装を生成。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/T4ctica1YT/UEWASM"><b>UEWASM</b></a><br><sub>T4ctica1YT</sub></td><td>Windows x64 の Unreal Engine 4/5 ゲームを静的再コンパイルして WebAssembly にし、ブラウザで動かせるようにする。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/RetroReversing/decompdecomp"><img src="https://opengraph.githubassets.com/1/RetroReversing/decompdecomp" width="160" alt="RetroReversing/decompdecomp"></a></td><td><a href="https://github.com/RetroReversing/decompdecomp"><b>decompdecomp</b></a><br><sub>RetroReversing</sub></td><td>所有しているゲームを、元のバイナリをバイト単位で再現する C/C++ に AI エージェントが逆コンパイルするデスクトップアプリ。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/hqkh4nh/dejared-mcp"><b>dejared-mcp</b></a></td><td>AI コーディングエージェントが Java の JAR/WAR/AAR を開き、バイトコードを検索し、CFR・Vineflower・Procyon でクラスを逆コンパイルできる MCP サーバー。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ValveResourceFormat/Source2Mcp"><b>Source2Mcp</b></a><br><sub>ValveResourceFormat</sub></td><td>CS2やDota 2、DeadlockなどのSource 2ゲームをAIが起動・操作できるようにするMCPサーバー。コンソールコマンド、カメラ移動、スクリーンショット。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/agioracle/rea-unity-game"><b>rea-unity-game</b></a><br><sub>agioracle</sub></td><td>エージェントで Unity ゲームを解析するワークフロー</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/jaenster/ghidra-reconstruct"><img src="https://opengraph.githubassets.com/1/jaenster/ghidra-reconstruct" width="160" alt="jaenster/ghidra-reconstruct"></a></td><td><a href="https://github.com/jaenster/ghidra-reconstruct"><b>ghidra-reconstruct</b></a><br><sub>jaenster</sub></td><td>Ghidra が吐き出すごちゃごちゃした逆コンパイル結果を、きれいに整理されたコンパイル可能な C++ ソースに変換します。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/DanimanX/Taitof3Decomp"><img src="images/taitof3-banner.png" width="160" alt="DanimanX/Taitof3Decomp"></a></td><td><a href="https://github.com/DanimanX/Taitof3Decomp"><b>Taitof3Decomp</b></a><br><sub>DanimanX</sub></td><td>Taito F3 アーケードゲーム（Darius Gaiden など）を、元のバイトに一致する読みやすい C コードに戻すフレームワーク。Ghidra と MAME のリアルタイム検証付き。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/zhaofeng130/dsh-rea"><img src="https://opengraph.githubassets.com/1/zhaofeng130/dsh-rea" width="160" alt="zhaofeng130/dsh-rea"></a></td><td><a href="https://github.com/zhaofeng130/dsh-rea"><b>dsh-rea</b></a><br><sub>zhaofeng130</sub></td><td>DeepSeek Harness に REA のスキルとツールを追加</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/andrewnakas/recompsoftware"><img src="images/recompsoftware-og.png" width="160" alt="andrewnakas/recompsoftware"></a></td><td><a href="https://github.com/andrewnakas/recompsoftware"><b>recompsoftware</b></a><br><sub>andrewnakas</sub></td><td>機械語から古いゲームやソフトを再構築している数千のプロジェクトをリアルタイムで追跡するサイト。進捗グラフとリリース情報付き。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Producdevity/gc-recomp"><b>gc-recomp</b></a><br><sub>Producdevity</sub></td><td>クローズドソースのゲームキューブゲームをLinux AArch64ネイティブコードに変換するオープンソース静的リコンパイラとランタイム。初回起動時にプレイヤーのディスクを翻訳。ゲームコードは同梱しない。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/DimitriFourny/open-decomp"><b>Open Decomp</b></a></td><td>ネイティブバイナリ（Mac、Windows、Linux）向けの純粋 TypeScript デコンパイラ。JVM なしで AI エージェントに読みやすい擬似コードを提供。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/sandraschi/reversing-mcp"><b>reversing-mcp</b></a></td><td>Ghidra や IDA などのツールを使ってアプリやハードウェアの静的リバースエンジニアリングを AI エージェントに統一的に提供する FastMCP サーバー。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/jaenster/setup-msvc"><b>setup-msvc</b></a><br><sub>jaenster</sub></td><td>CI で正確な歴史的 Microsoft Visual C++ ツールチェーン（6.0～2010）をセットアップするヘルパー。逆コンパイル／再コンパイルプロジェクトが元のコンパイラとバイト単位で一致できるようにする。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/itsgrimetime/decomp-me-mcp"><img src="https://opengraph.githubassets.com/7458f398787fde962c153ffea2ca633ffcaea020f7fc69c617063d3640bd9bdb/itsgrimetime/decomp-me-mcp" width="160" alt="itsgrimetime/decomp-me-mcp"></a></td><td><a href="https://github.com/itsgrimetime/decomp-me-mcp"><b>decomp-me-mcp</b></a><br><sub>itsgrimetime</sub></td><td>AIコーディングエージェントが decomp.me 上のマッチング逆コンパイル作業を調べ、コンパイルし、改善できるようにする MCP サーバー。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Stijnus/dsh-rev-eng"><b>dsh-rev-eng</b></a><br><sub>Stijnus</sub></td><td>REA スキルとオプションの MCP をパッケージした DSH プラグイン。リバースエンジニアリングと Mac アプリ構築用。</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/Sage-is/CleanRoom"><img src="images/cleanroom-card.png" width="160" alt="Sage-is/CleanRoom"></a></td><td><a href="https://github.com/Sage-is/CleanRoom"><b>CleanRoom</b></a><br><sub>Sage-is</sub></td><td>REA のローカル版を Python でシンプルに再実装した MCP サーバーと CLI。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/LexLuthorPrimero/rxre-cleanroom"><img src="images/rxre-cleanroom.png" width="160" alt="LexLuthorPrimero/rxre-cleanroom"></a></td><td><a href="https://github.com/LexLuthorPrimero/rxre-cleanroom"><b>rxre-cleanroom</b></a><br><sub>LexLuthorPrimero</sub></td><td>Linux の ls コマンドのバージョン並び替えロジックと wc の単語カウント機能を、コンパイル済みバイナリだけからゼロから書き直し、数千のテストでオリジナルと一致することを証明したプロジェクト。</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/protonspy/opencode-rea"><b>opencode-rea</b></a></td><td>OpenCode をアブレーション済みモデルで起動し、REA リバースエンジニアリング MCP サーバーを接続するランチャー。</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/cognixws/picode-rea">プレビューを表示できません · 元のプロジェクトへ</a></td><td><a href="https://github.com/cognixws/picode-rea"><b>picode-rea</b></a><br><sub>cognixws</sub></td><td>PiCode から REA の静的解析ツールを使う</td><td>✅ はい</td><td><sub><a href="https://github.com/cognixws/picode-rea">リポジトリカード</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/LostArtefacts/decomp-tools"><b>decomp-tools</b></a><br><sub>LostArtefacts</sub></td><td>Windows 版トゥームレイダー2～5の一致するデコンパイルを支援するツール。Wine 上でオリジナルの MSVC 5/6 コンパイラを使用。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/bio-colab/bintra"><b>bintra</b></a><br><sub>bio-colab</sub></td><td>Windowsプログラム（.exe/.dll）向けのAI支援リバースエンジニアリングフレームワーク。難読化されたコードの分析、バイナリパッチ、Ghidra連携を支援。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/RivaExits0/patchlens"><img src="images/patchlens-og.png" width="160" alt="RivaExits0/patchlens"></a></td><td><a href="https://github.com/RivaExits0/patchlens"><b>patchlens</b></a><br><sub>RivaExits0</sub></td><td>2つの閉源Windows PEバイナリを比較し、どの関数が変わったかを正確に示すオープンソースCLI＋AIエージェント用ツール。パッチ解析向け。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/skylot/jadx"><img src="https://user-images.githubusercontent.com/118523/142730720-839f017e-38db-423e-b53f-39f5f0a0316f.png" width="160" alt="skylot/jadx"></a></td><td><a href="https://github.com/skylot/jadx"><b>jadx</b></a><br><sub>skylot</sub></td><td>Android APK を読める Java に戻す</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/x64dbg/x64dbg"><img src="https://raw.githubusercontent.com/x64dbg/x64dbg/development/.github/screenshots/cpu-light.png" width="160" alt="x64dbg/x64dbg"></a></td><td><a href="https://github.com/x64dbg/x64dbg"><b>x64dbg</b></a><br><sub>x64dbg</sub></td><td>Windows バイナリ定番のオープンソースデバッガ</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/ghidraninja/ghidra_scripts"><img src="https://raw.githubusercontent.com/ghidraninja/ghidra_scripts/master/images/binwalk.png" width="160" alt="ghidraninja/ghidra_scripts"></a></td><td><a href="https://github.com/ghidraninja/ghidra_scripts"><b>ghidra_scripts</b></a><br><sub>ghidraninja</sub></td><td>binwalk 連携から YARA まで、便利な Ghidra スクリプト集</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/frida/frida"><img src="images/frida-terminal.png" width="160" alt="frida/frida"></a></td><td><a href="https://github.com/frida/frida"><b>frida</b></a><br><sub>frida</sub></td><td>実行中のアプリにフックし、その場で挙動を書き換える</td><td>いいえ</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td><a href="https://github.com/google/bindiff"><img src="https://zynamics.com/images/bindiff_scr1_s.gif" width="160" alt="google/bindiff"></a></td><td><a href="https://github.com/google/bindiff"><b>bindiff</b></a><br><sub>google</sub></td><td>2 つのバイナリ間の違いを見つける</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/HexRaysSA/ida-mcp"><img src="https://opengraph.githubassets.com/1/HexRaysSA/ida-mcp" width="160" alt="HexRaysSA/ida-mcp"></a></td><td><a href="https://github.com/HexRaysSA/ida-mcp"><b>ida-mcp</b></a><br><sub>HexRaysSA</sub></td><td>Hex-Rays 公式の IDA 用 MCP サーバー</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/Nowng/rea-mcp"><img src="https://opengraph.githubassets.com/1/Nowng/rea-mcp" width="160" alt="Nowng/rea-mcp"></a></td><td><a href="https://github.com/Nowng/rea-mcp"><b>rea-mcp</b></a><br><sub>Nowng</sub></td><td>LM Studio のローカルモデルで REA を使う</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/sheilacraig/dsh-rea-mcp"><img src="https://opengraph.githubassets.com/1/sheilacraig/dsh-rea-mcp" width="160" alt="sheilacraig/dsh-rea-mcp"></a></td><td><a href="https://github.com/sheilacraig/dsh-rea-mcp"><b>dsh-rea-mcp</b></a><br><sub>sheilacraig</sub></td><td>設定だけで DeepSeek Harness に REA を組み込む</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/ya123-4/rea-dsh-plugin"><img src="https://opengraph.githubassets.com/1/ya123-4/rea-dsh-plugin" width="160" alt="ya123-4/rea-dsh-plugin"></a></td><td><a href="https://github.com/ya123-4/rea-dsh-plugin"><b>rea-dsh-plugin</b></a><br><sub>ya123-4</sub></td><td>DeepSeek Harness に REA の MCP ツールを登録</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/pablodiazjorge/rea-casebook"><img src="https://raw.githubusercontent.com/pablodiazjorge/rea-casebook/main/media/session-dark.png" width="160" alt="pablodiazjorge/rea-casebook"></a></td><td><a href="https://github.com/pablodiazjorge/rea-casebook"><b>rea-casebook</b></a><br><sub>pablodiazjorge</sub></td><td>Claude Code の結論すべてに実際の REA 証拠を引用させる</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/jinshi666888/rea-playbook"><img src="https://raw.githubusercontent.com/jinshi666888/rea-playbook/main/docs/assets/demo.gif" width="160" alt="jinshi666888/rea-playbook"></a></td><td><a href="https://github.com/jinshi666888/rea-playbook"><b>rea-playbook</b></a><br><sub>jinshi666888</sub></td><td>小さな Electron ターゲット付きの REA ハンズオン</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/MiaAI-Lab/sparkDash"><b>sparkDash</b></a><br><sub>MiaAI-Lab</sub></td><td>長時間の REA 分析ジョブを統合し、結果をオンデマンドで読み込むマルチデバイスダッシュボード</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/orikami048/gea"><img src="images/gea-card.png" width="160" alt="orikami048/gea"></a></td><td><a href="https://github.com/orikami048/gea"><b>gea</b></a><br><sub>orikami048</sub></td><td>ゲームのリバースエンジニアリング、アセット抽出、Cocos/Three.js 再現のための MCP と CLI。morluto/rea に着想。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/CurLeaf/dsh-command-rea"><b>dsh-command-rea</b></a><br><sub>CurLeaf</sub></td><td>DSH の /rea スラッシュコマンド。リクエストを REA スキルと MCP ツールにルーティング。</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/wtsxdev/reverse-engineering"><b>reverse-engineering</b></a><br><sub>wtsxDev</sub></td><td>クラシックなリバースエンジニアリングのリソース・ツール・学習資料リスト</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/JusticeRage/Gepetto"><b>Gepetto</b></a><br><sub>JusticeRage</sub></td><td>IDA Pro プラグイン。言語モデルで関数の説明・リネーム・コメントを支援。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/nforest/awesome-decompilation"><b>awesome-decompilation</b></a><br><sub>nforest</sub></td><td>デコンパイル関連リソース、論文、中間表現、プロジェクトの厳選リスト。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/giveen/decomp.anything"><b>decomp.anything</b></a><br><sub>giveen</sub></td><td>更新停止したマッチング型デコンパイラ decomp.wtf の継続フォーク。Windows/Linux バイナリ対応と REA 連携を追加し、ゲーム以外のプログラムもエージェントが解析できるようにした。</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/MistblastClear/UEBulkExport-rpocket"><b>UEBulkExport-rpocket</b></a><br><sub>MistblastClear</sub></td><td>Unreal Engine のゲームコンテナ（.pak / .utoc / .ucas）を丸ごと、テクスチャ・メッシュ・アニメ・音声・レベルが入ったフォルダに一括書き出すコマンドラインツール。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/yefan911/automated-recompilers"><b>automated-recompilers</b></a><br><sub>yefan911</sub></td><td>コンソール ROM の実行ファイルを静的再コンパイルでネイティブ PC アプリケーションに自動翻訳するフレームワーク。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/zarvox32/vb-native-decompiler"><b>vb-native-decompiler</b></a><br><sub>zarvox32</sub></td><td>クローズドソースの Visual Basic 5/6 ネイティブコードプログラムを読みやすい VB ソースに逆コンパイルし、すべてのプロシージャを元の機械語と照合して検証するツール。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/gryszzz/reverse-engineer-everything"><b>reverse-engineer-everything</b></a><br><sub>gryszzz</sub></td><td>REA エンジン上に構築されたローカルワークベンチと調査スタジオ。ファイルをアップロードせずに証拠に基づくソフトウェア分析を行う。</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/veritr1x/recomp-kit"><b>recomp-kit</b></a><br><sub>veritr1x</sub></td><td>古い32ビットx86 Windowsゲームを、エミュレータやJITなしでmacOS/iOS/Android/Linux/Windowsのネイティブアプリに変換する静的再コンパイルキット。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/MarkMcCaskey/dolphin-decomp-mcp"><b>dolphin-decomp-mcp</b></a><br><sub>MarkMcCaskey</sub></td><td>AIエージェントがDolphinエミュレータ上で動くGameCubeとWiiのゲームをライブデバッグできるMCPサーバーとコマンドラインツール。リバースエンジニアリングやマッチングデコンパイルに便利。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/lemonadesaltbagel/crab"><b>crab</b></a><br><sub>lemonadesaltbagel</sub></td><td>どんなソフトウェアでもコードを見ずに純粋なブラックボックスとして観察し、動作が一致するクリーンルーム版をAIに作らせるMCPツール。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/sensepost/objection"><b>objection</b></a><br><sub>sensepost</sub></td><td>Frida-based runtime exploration and security assessment toolkit for authorized Android and iOS applications.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Jakeschincariol/replica-skill"><b>replica-skill</b></a><br><sub>Jakeschincariol</sub></td><td>A clean-room product-reconstruction skill suite for researching public interfaces, planning original implementations and checking functional and visual parity.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/pionxzh/wakaru"><b>wakaru</b></a><br><sub>pionxzh</sub></td><td>JavaScript decompiler and bundle unpacker that recovers readable modules and modern syntax from minified or transpiled production builds.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/webrecorder/browsertrix-crawler"><b>browsertrix-crawler</b></a><br><sub>webrecorder</sub></td><td>High-fidelity browser-based crawler that captures web content through CDP inside a standalone container.</td><td>❔ 未確認</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/n-delic/decompdecomp"><b>decompdecomp</b></a><br><sub>n-delic</sub></td><td>自分が所有するゲームを、AIエージェントがバイト単位で一致するC/C++にデコンパイルするデスクトップアプリ。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/seifhassine/REasy"><img src="images/reasy-og.png" width="160" alt="seifhassine/REasy"></a></td><td><a href="https://github.com/seifhassine/REasy"><b>REasy</b></a><br><sub>seifhassine</sub></td><td>カプコンのREエンジンを使うゲーム（バイオハザードやモンスターハンターなど）のファイルを開いて編集・再パックできる無料ツールキット。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/austinkregel/corpus_mcp"><b>corpus_mcp</b></a><br><sub>austinkregel</sub></td><td>AIエージェントがGhidraの逆コンパイル結果やLuaコード、プロジェクト文書を検索できるようにするMCPサーバー。クローズドソースの逆解析を高速化。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/romangalaxys10-spec/zcode-rea"><b>zcode-rea</b></a><br><sub>romangalaxys10-spec</sub></td><td>公式REAツールキットをラップしたZCodeプラグイン。AIエージェントが証拠付きでクローズドソースのバイナリやアプリ、サイトを逆解析できるようにする。</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/sosiman/re-code-mode"><b>re-code-mode</b></a><br><sub>sosiman</sub></td><td>AIエージェントにradare2やbinwalkなどの逆解析ツールを提供するツールボックス。クローズドソースのバイナリを分析し、大きな出力をローカルでフィルタしてモデルを溢れさせない。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/AnvitDevadiga/ree"><b>ree</b></a><br><sub>AnvitDevadiga</sub></td><td>Electron アプリや JavaScript、WASM、バイナリから AI を騙すためのおとりや罠を取り除き、逆エンジニアリング用のモデルが本物のコードだけを見るようにするツール。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/kadohack12/binscope"><b>binscope</b></a><br><sub>kadohack12</sub></td><td>Linux や Windows のプログラムを見て、どんな入力を期待していて実際に何をするのかを素早く教えてくれるコマンドラインツール。マルウェア解析や CTF 向け。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/MisterAlex95/Xrecomp"><b>Xrecomp</b></a><br><sub>MisterAlex95</sub></td><td>すでに持っているXbox/N64/PS1/GBAゲームのマシンコードを、エミュレータなしで本物のAndroidやPCネイティブアプリに変換するオープンソースツール。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/PumLFxTH-Code/deeptrace"><b>deeptrace</b></a><br><sub>PumLFxTH-Code</sub></td><td>AIエージェントに閉源バイナリ・Androidアプリ・ネイティブコードを調べるための本格的なリバースエンジニアリング作業台を提供する無料オープンソースWindowsデスクトップアプリ。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/jindrapetrik/jpexs-decompiler"><img src="https://opengraph.githubassets.com/09d3f466eb016a2b461e6bbdcdc6c315e0326711842654edc2fd7dd9d77f5eaf/jindrapetrik/jpexs-decompiler" width="160" alt="jindrapetrik/jpexs-decompiler"></a></td><td><a href="https://github.com/jindrapetrik/jpexs-decompiler"><b>jpexs-decompiler</b></a><br><sub>jindrapetrik</sub></td><td>Adobe Flash の SWF ファイルを逆コンパイル・編集できる無料オープンソースツール。ActionScript や画像、音声を抽出できます。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/venshine/decompile-apk"><img src="https://raw.githubusercontent.com/venshine/decompile-apk/master/screenshot/demo.gif" width="160" alt="venshine/decompile-apk"></a></td><td><a href="https://github.com/venshine/decompile-apk"><b>decompile-apk</b></a><br><sub>venshine</sub></td><td>Android の APK ファイルを読みやすい Java ソースとリソースに自動で逆コンパイルするオープンソースツール。</td><td>いいえ</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/decomp-repair"><b>decomp-repair</b></a><br><sub>RetroReversing</sub></td><td>クローズドソースゲームのマッチング逆コンパイル向けに、ターゲットを絞ったCの書き換え案を提案する無料オープンソースツール。コンパイラが敏感な変更を意図的に提案するが、一致判定は行わない。ランダムなパーミューターを補完。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/lingbol088-spec/local-binary-index"><img src="https://opengraph.githubassets.com/1/lingbol088-spec/local-binary-index" width="160" alt="lingbol088-spec/local-binary-index"></a></td><td><a href="https://github.com/lingbol088-spec/local-binary-index"><b>local-binary-index</b></a><br><sub>lingbol088-spec</sub></td><td>Windowsプログラムファイルの中を調べてパッカーや元の入口、インポートテーブル、アンチデバッグを見つけ、MCPでAIエージェントと話せる無料オフラインツール。</td><td>いいえ</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/bwalsh321/dc-recomp"><b>dc-recomp</b></a><br><sub>bwalsh321</sub></td><td>セガ・ドリームキャストのゲーム機械語を、エミュレータなしで PC 上でネイティブに動く C プログラムに変換するツール。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/JidouGhost-TL/gbakit"><b>gbakit</b></a><br><sub>JidouGhost-TL</sub></td><td>任天堂のコードを一切使わずに、GBA の ROM・セーブ・グラフィック・サウンド形式を読み書きするクリーンルームのオープンソースツールキット。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/sirebacon/psxrecomp-decomp-bridge"><b>psxrecomp-decomp-bridge</b></a></td><td>PlayStation ゲームのデコンパイルから関数名と境界を psxrecomp の静的リコンパイルに渡して、生成コードに func_80191B94 ではなく意味のある名前をつけるツール。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/decomp-assets"><b>decomp-assets</b></a><br><sub>RetroReversing</sub></td><td>ゲームごとにオフセット表を用意しなくても、ファイル構造からアセットを認識してプレビューできるツール。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/leonardochappuis/open-recomp"><b>open-recomp</b></a><br><sub>leonardochappuis</sub></td><td>多くの人が自分のコーディングエージェントを使って同じコンソールのリコンパイルプロジェクトに参加できるようにする共有知識システム。中央サーバーなしで GitHub をバックエンドに使う。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/nullbrik/RageForge"><b>RageForge</b></a><br><sub>nullbrik</sub></td><td>Rockstar の RAGE エンジン（GTA V、GTA VI、レッド・デッド・リデンプション2 で使われている）をリバースエンジニアリングするための独立したツールキット。ファイル形式とアセット検査に重点。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/johnathanwbranson-commits/ReverseForge"><b>ReverseForge</b></a></td><td>REA とその他のリバースエンジニアリングツールを一つのグラフィカルな画面にまとめた無料の Windows アプリ。クローズドソースのソフトを調べて、その結果をコーディング AI に渡せます。</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/clang-retro/softgfx"><b>softgfx</b></a><br><sub>clang-retro</sub></td><td>古い WinG や DirectDraw などのグラフィックス API をクリーンルームで再実装し、クラシック PC ゲームを現代の Unix・Mac・DOS で動かせるようにする。</td><td>いいえ</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/praydog/re-engine-mcp"><b>re-engine-mcp</b></a><br><sub>praydog</sub></td><td>REFramework を通じて動作中の RE Engine ゲーム（バイオハザード、モンスターハンターなど）を AI コーディングエージェントが検査・改変できる MCP サーバー。</td><td>いいえ</td><td><sub>—</sub></td></tr>
</table>

</details>


<a id="atlas-official"></a>

## REA 公式ショーケース

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://rea.tools/showcase/dx-ball/"><img src="images/showcase-dx-ball.png" width="160" alt="DX-Ball: sound-pan function"></a></td><td><a href="https://rea.tools/showcase/dx-ball/"><b>DX-Ball: sound-pan function</b></a></td><td>REA が DX-Ball の音響関数をバイト単位で一致する C に戻す過程</td><td>✅ はい</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td><a href="https://rea.tools/showcase/notion/"><img src="images/showcase-notion.png" width="160" alt="Notion: Electron clipboard bridge"></a></td><td><a href="https://rea.tools/showcase/notion/"><b>Notion: Electron clipboard bridge</b></a></td><td>Notion のコピー操作をページから IPC、メインプロセスまで追跡</td><td>✅ はい</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td><a href="https://rea.tools/showcase/th04/"><img src="images/showcase-th04.png" width="160" alt="TH04: PC-98 bullet-ring maths"></a></td><td><a href="https://rea.tools/showcase/th04/"><b>TH04: PC-98 bullet-ring maths</b></a></td><td>16 ビット DOS コードから東方幻想郷の弾幕角度計算を復元</td><td>✅ はい</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td><a href="https://rea.tools/showcase/aegis/"><img src="images/showcase-aegis.png" width="160" alt="Aegis: TOTP code generation"></a></td><td><a href="https://rea.tools/showcase/aegis/"><b>Aegis: TOTP code generation</b></a></td><td>Aegis（Android）が二段階認証コードを生成する仕組みを解明</td><td>✅ はい</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td><a href="https://rea.tools/showcase/ctf/"><img src="images/showcase-ctf.png" width="160" alt="CTF: flag checker"></a></td><td><a href="https://rea.tools/showcase/ctf/"><b>CTF: flag checker</b></a></td><td>DownUnderCTF 2023 のリバーシング問題を順に解く</td><td>✅ はい</td><td><sub>当リポジトリの撮影</sub></td></tr>
</table>

<a id="atlas-rea"></a>

## 任意の表示：REA を使用したプロジェクト

この根拠付きサブセットは上のプラットフォーム・分野別一覧の項目を再掲します。REA に依存しない独立したツールやプロジェクトも収録しています。

<details>
<summary>REA タグ付き 66 項目を展開</summary>

<table>
<tr><th width="170">画像</th><th>プロジェクト</th><th>概要</th><th>rea 使用</th><th>画像の出典</th></tr>
<tr><td><a href="https://github.com/morluto/rea/discussions/2254"><img src="images/rea-discussion-2254.png" width="160" alt="REA discussion #2254"></a></td><td><a href="https://github.com/morluto/rea/discussions/2254"><b>REA discussion #2254</b></a></td><td>シンボルなし bzip2 を解析し、元のビルドと照合</td><td>✅ はい</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td><a href="https://github.com/QuixiAI/nvdriver"><img src="images/nvdriver.png" width="160" alt="nvdriver"></a></td><td><a href="https://github.com/QuixiAI/nvdriver"><b>nvdriver</b></a></td><td>NVIDIA GPU向けオープンソースのRust製Linuxカーネルドライバー。クローズドソースドライバーをAI（REA含む）で逆解析。ドロップイン置換可能。</td><td>✅ はい</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/cranebeaker/coop-anything"><b>coop-anything</b></a><br><sub>cranebeaker</sub></td><td>REA でエントリポイントを調査し、シングルプレイゲームに協力モードを追加する MCP サーバー</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Caho1/open-claude-ui"><b>open-claude-ui</b></a><br><sub>Caho1</sub></td><td>REA で Claude Desktop の UI とインタラクション物理を抽出した高忠実度リビルド</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Noelo-Lab/kuna"><b>kuna</b></a><br><sub>Noelo-Lab</sub></td><td>AIエージェント優先のデコンパイラ。元々GhidraからRustに移植され、AIエージェントが自動的に改善し続けられるように設計されている。</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/michaelshimeles/terminal-rs"><img src="https://raw.githubusercontent.com/michaelshimeles/terminal-rs/master/docs/img/overview.png" width="160" alt="michaelshimeles/terminal-rs"></a></td><td><a href="https://github.com/michaelshimeles/terminal-rs"><b>terminal-rs</b></a><br><sub>michaelshimeles</sub></td><td>Rust 製の Bloomberg 風トレーディング端末</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Xiangyu-CAS/rea-capcut"><b>rea-capcut</b></a><br><sub>Xiangyu-CAS</sub></td><td>REA で CapCut を調べて作り直したオープンソースのオフライン動画編集</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/ShadowSwaps/REA-Reconstruction-Companion"><img src="https://opengraph.githubassets.com/1/ShadowSwaps/REA-Reconstruction-Companion" width="160" alt="ShadowSwaps/REA-Reconstruction-Companion"></a></td><td><a href="https://github.com/ShadowSwaps/REA-Reconstruction-Companion"><b>REA-Reconstruction-Companion</b></a><br><sub>ShadowSwaps</sub></td><td>再構築を常に証拠と結びつけるエージェントスキル</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/michaelshimeles/rec-rs"><img src="https://raw.githubusercontent.com/michaelshimeles/rec-rs/main/docs/screenshots/main.png" width="160" alt="michaelshimeles/rec-rs"></a></td><td><a href="https://github.com/michaelshimeles/rec-rs"><b>rec-rs</b></a><br><sub>michaelshimeles</sub></td><td>OBS を参考にした Rust 製の高速 macOS 録画ツール</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/dx-ball"><img src="https://raw.githubusercontent.com/N0zoM1z0/dx-ball/main/resources/dxball-title.png" width="160" alt="N0zoM1z0/dx-ball"></a></td><td><a href="https://github.com/N0zoM1z0/dx-ball"><b>dx-ball</b></a><br><sub>N0zoM1z0</sub></td><td>DX-Ball 1.07 を C/C++ で再構築、元の x86 と照合テスト</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/michaelshimeles/sketch"><img src="https://raw.githubusercontent.com/michaelshimeles/sketch/main/docs/screenshots/app_demo.png" width="160" alt="michaelshimeles/sketch"></a></td><td><a href="https://github.com/michaelshimeles/sketch"><b>sketch</b></a><br><sub>michaelshimeles</sub></td><td>Paper を研究して作った Rust 製の無限デザインキャンバス</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/czcdr/dsh-plugin-rea"><img src="https://raw.githubusercontent.com/czcdr/dsh-plugin-rea/main/assets/screenshot-1.png" width="160" alt="czcdr/dsh-plugin-rea"></a></td><td><a href="https://github.com/czcdr/dsh-plugin-rea"><b>dsh-plugin-rea</b></a><br><sub>czcdr</sub></td><td>DeepSeek Harness で REA を、Ghidra も自動導入</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/0xshlomil/ida-free-mcp"><img src="https://opengraph.githubassets.com/1/0xshlomil/ida-free-mcp" width="160" alt="0xshlomil/ida-free-mcp"></a></td><td><a href="https://github.com/0xshlomil/ida-free-mcp"><b>ida-free-mcp</b></a><br><sub>0xshlomil</sub></td><td>MCP 経由で AI エージェントから IDA Free を使う</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/Artesiana/bridge-anything"><img src="https://opengraph.githubassets.com/1/Artesiana/bridge-anything" width="160" alt="Artesiana/bridge-anything"></a></td><td><a href="https://github.com/Artesiana/bridge-anything"><b>bridge-anything</b></a><br><sub>Artesiana</sub></td><td>APIのない古いソフトの中をREAという逆解析ツールで調べ、自分のアプリがそのデータと話せる小さな橋を作る、AIコーディングエージェント向けのスキル。</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/akitaonrails/rea-launcher-sdk"><img src="images/launcher-sdk-og.png" width="160" alt="akitaonrails/rea-launcher-sdk"></a></td><td><a href="https://github.com/akitaonrails/rea-launcher-sdk"><b>rea-launcher-sdk</b></a><br><sub>akitaonrails</sub></td><td>AIコーディングエージェントが古いPCゲーム用のモダンなランチャーを作るのを助けるツールキット。REAのリバースエンジニアリングツールを使って、AIが元のゲームを解析し、今のパソコンでより良く動くようにする。</td><td>✅ はい</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td><a href="https://github.com/lxistired/ledger-reborn"><img src="https://raw.githubusercontent.com/lxistired/ledger-reborn/main/docs/screenshots/accounting.png" width="160" alt="lxistired/ledger-reborn"></a></td><td><a href="https://github.com/lxistired/ledger-reborn"><b>ledger-reborn</b></a><br><sub>lxistired</sub></td><td>QuickBooks for Mac を参考にしたローカル優先の会計アプリ</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th04"><img src="https://raw.githubusercontent.com/N0zoM1z0/th04/main/resources/title-screen.png" width="160" alt="N0zoM1z0/th04"></a></td><td><a href="https://github.com/N0zoM1z0/th04"><b>th04</b></a><br><sub>N0zoM1z0</sub></td><td>東方幻想郷（PC-98）を読めるソースに、当時のコンパイラで検証</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/tanepiper/game-frame"><b>game-frame</b></a><br><sub>tanepiper</sub></td><td>配布ファイルからエージェントがゲームを解析するフレームワーク</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/alexmi256/rea-agent-docker"><img src="https://opengraph.githubassets.com/1/alexmi256/rea-agent-docker" width="160" alt="alexmi256/rea-agent-docker"></a></td><td><a href="https://github.com/alexmi256/rea-agent-docker"><b>rea-agent-docker</b></a><br><sub>alexmi256</sub></td><td>Ghidra・Hopper・IDA 版がある REA の Docker イメージ</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/rodneypantonial/sims3-modernization"><b>sims3-modernization</b></a><br><sub>rodneypantonial</sub></td><td>最新 PC でシムズ3 のカクつきとクラッシュを減らす</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/cudanexus/vd-streamer-linux"><img src="https://opengraph.githubassets.com/1/cudanexus/vd-streamer-linux" width="160" alt="cudanexus/vd-streamer-linux"></a></td><td><a href="https://github.com/cudanexus/vd-streamer-linux"><b>vd-streamer-linux</b></a><br><sub>cudanexus</sub></td><td>Linux デスクトップを Quest・Pico へストリーミング</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/a-barzanti/ai-rebuilds">プレビューを表示できません · 元のプロジェクトへ</a></td><td><a href="https://github.com/a-barzanti/ai-rebuilds"><b>ai-rebuilds</b></a><br><sub>a-barzanti</sub></td><td>見捨てられたゲームをブラウザで復活、元ファイルは含まない</td><td>✅ はい</td><td><sub><a href="https://github.com/a-barzanti/ai-rebuilds">リポジトリカード</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/EndLess728/MiTV-Remote"><b>MiTV-Remote</b></a><br><sub>EndLess728</sub></td><td>Mac・Android・iPhone から Wi-Fi で Xiaomi テレビを操作</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/ucodia/desktop-games-nostalgia"><img src="https://raw.githubusercontent.com/ucodia/desktop-games-nostalgia/main/docs/demo.gif" width="160" alt="ucodia/desktop-games-nostalgia"></a></td><td><a href="https://github.com/ucodia/desktop-games-nostalgia"><b>desktop-games-nostalgia</b></a><br><sub>ucodia</sub></td><td>デスクトップをまた壊そう：Gemtree の 2000 年作を macOS とブラウザへ</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/iammukeshm/hexgrab"><img src="https://opengraph.githubassets.com/1/iammukeshm/hexgrab" width="160" alt="iammukeshm/hexgrab"></a></td><td><a href="https://github.com/iammukeshm/hexgrab"><b>hexgrab</b></a><br><sub>iammukeshm</sub></td><td>PowerToys のバイナリを調べて作った小さな Windows カラーピッカー</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/B-Howell/soundconnect-desktop"><b>soundconnect-desktop</b></a><br><sub>B-Howell</sub></td><td>Windows デスクトップから Sony の Bluetooth ヘッドホンを操作</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/tuunanet/rea-ski-or-die-reconstruction"><img src="https://raw.githubusercontent.com/tuunanet/rea-ski-or-die-reconstruction/main/docs/snowball-war.gif" width="160" alt="tuunanet/rea-ski-or-die-reconstruction"></a></td><td><a href="https://github.com/tuunanet/rea-ski-or-die-reconstruction"><b>rea-ski-or-die-reconstruction</b></a><br><sub>tuunanet</sub></td><td>Ski or Die の雪合戦を Rust + SDL2 で再現（素材は各自用意）</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/zhaofeng130/dsh-rea"><img src="https://opengraph.githubassets.com/1/zhaofeng130/dsh-rea" width="160" alt="zhaofeng130/dsh-rea"></a></td><td><a href="https://github.com/zhaofeng130/dsh-rea"><b>dsh-rea</b></a><br><sub>zhaofeng130</sub></td><td>DeepSeek Harness に REA のスキルとツールを追加</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/az9713/wispr-flow-rea-teardown"><img src="https://img.youtube.com/vi/FnB9tHKBJXQ/maxresdefault.jpg" width="160" alt="az9713/wispr-flow-rea-teardown"></a></td><td><a href="https://github.com/az9713/wispr-flow-rea-teardown"><b>wispr-flow-rea-teardown</b></a><br><sub>az9713</sub></td><td>Wispr Flow の音声パイプラインを分解、64 行の再実装付き</td><td>✅ はい</td><td><sub><a href="https://img.youtube.com/vi/FnB9tHKBJXQ/maxresdefault.jpg">動画サムネイル</a></sub></td></tr>
<tr><td><a href="https://github.com/UnknownHacker1/rea-groundtruth"><img src="https://opengraph.githubassets.com/1/UnknownHacker1/rea-groundtruth" width="160" alt="UnknownHacker1/rea-groundtruth"></a></td><td><a href="https://github.com/UnknownHacker1/rea-groundtruth"><b>rea-groundtruth</b></a><br><sub>UnknownHacker1</sub></td><td>REA のレポートを実際のソースと突き合わせる</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/az9713/REA-demo"><img src="https://opengraph.githubassets.com/1/az9713/REA-demo" width="160" alt="az9713/REA-demo"></a></td><td><a href="https://github.com/az9713/REA-demo"><b>REA-demo</b></a><br><sub>az9713</sub></td><td>REA が自分自身を解析、反証可能な予測付き</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Stijnus/dsh-rev-eng"><b>dsh-rev-eng</b></a><br><sub>Stijnus</sub></td><td>REA スキルとオプションの MCP をパッケージした DSH プラグイン。リバースエンジニアリングと Mac アプリ構築用。</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/alemigav/re2-64-decomp"><img src="https://opengraph.githubassets.com/1/alemigav/re2-64-decomp" width="160" alt="alemigav/re2-64-decomp"></a></td><td><a href="https://github.com/alemigav/re2-64-decomp"><b>re2-64-decomp</b></a><br><sub>alemigav</sub></td><td>AIツール（REA + Ghidra）でニンテンドー64版『バイオハザード2』を解析。数千のデコンパイル関数と検証スイートあり。ゲームROMは含まれません。</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/protonspy/opencode-rea"><b>opencode-rea</b></a></td><td>OpenCode をアブレーション済みモデルで起動し、REA リバースエンジニアリング MCP サーバーを接続するランチャー。</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/cognixws/picode-rea">プレビューを表示できません · 元のプロジェクトへ</a></td><td><a href="https://github.com/cognixws/picode-rea"><b>picode-rea</b></a><br><sub>cognixws</sub></td><td>PiCode から REA の静的解析ツールを使う</td><td>✅ はい</td><td><sub><a href="https://github.com/cognixws/picode-rea">リポジトリカード</a></sub></td></tr>
<tr><td><a href="https://github.com/Moxnatiy/OpenBattlefield2"><img src="https://raw.githubusercontent.com/Moxnatiy/OpenBattlefield2/master/docs/screenshots/menu-main.png" width="160" alt="Moxnatiy/OpenBattlefield2"></a></td><td><a href="https://github.com/Moxnatiy/OpenBattlefield2"><b>OpenBattlefield2</b></a><br><sub>Moxnatiy</sub></td><td>バトルフィールド 2 のエンジンを C++20 でクリーンルーム再実装（手持ちの製品版を使用）</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/OpenRsG/GunZRs"><img src="https://raw.githubusercontent.com/OpenRsG/GunZRs/main/docs/media/menu.jpg" width="160" alt="OpenRsG/GunZRs"></a></td><td><a href="https://github.com/OpenRsG/GunZRs"><b>GunZRs</b></a><br><sub>OpenRsG</sub></td><td>GunZ: The Duel を Rust + Bevy で復活</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/AdamLinCodes/AdamTerm"><img src="https://raw.githubusercontent.com/AdamLinCodes/AdamTerm/main/docs/adamterm.png" width="160" alt="AdamLinCodes/AdamTerm"></a></td><td><a href="https://github.com/AdamLinCodes/AdamTerm"><b>AdamTerm</b></a><br><sub>AdamLinCodes</sub></td><td>Ghostty を調べて作ったミニマルな macOS ターミナル</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/grisuno/VSL-DSP"><img src="https://opengraph.githubassets.com/1/grisuno/VSL-DSP" width="160" alt="grisuno/VSL-DSP"></a></td><td><a href="https://github.com/grisuno/VSL-DSP"><b>VSL-DSP</b></a><br><sub>grisuno</sub></td><td>PreSonus AudioBox VSL 用の Linux カーネルモジュール</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/NullLabTests/OpenBSD_netcat_REA"><img src="https://raw.githubusercontent.com/NullLabTests/OpenBSD_netcat_REA/main/assets/rea-pipeline.png" width="160" alt="NullLabTests/OpenBSD_netcat_REA"></a></td><td><a href="https://github.com/NullLabTests/OpenBSD_netcat_REA"><b>OpenBSD_netcat_REA</b></a><br><sub>NullLabTests</sub></td><td>REA と Ghidra で netcat-openbsd を静的解析</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/KarlssonChristoffer/DiskLens"><img src="https://opengraph.githubassets.com/1/KarlssonChristoffer/DiskLens" width="160" alt="KarlssonChristoffer/DiskLens"></a></td><td><a href="https://github.com/KarlssonChristoffer/DiskLens"><b>DiskLens</b></a><br><sub>KarlssonChristoffer</sub></td><td>WinDirStat 風に Windows 11 のディスク使用量を可視化</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/sickpyramid/ReaFuse"><img src="https://opengraph.githubassets.com/1/sickpyramid/ReaFuse" width="160" alt="sickpyramid/ReaFuse"></a></td><td><a href="https://github.com/sickpyramid/ReaFuse"><b>ReaFuse</b></a><br><sub>sickpyramid</sub></td><td>REA を使って 2 つの JS/TS プロジェクトを融合</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/Nowng/rea-mcp"><img src="https://opengraph.githubassets.com/1/Nowng/rea-mcp" width="160" alt="Nowng/rea-mcp"></a></td><td><a href="https://github.com/Nowng/rea-mcp"><b>rea-mcp</b></a><br><sub>Nowng</sub></td><td>LM Studio のローカルモデルで REA を使う</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/sheilacraig/dsh-rea-mcp"><img src="https://opengraph.githubassets.com/1/sheilacraig/dsh-rea-mcp" width="160" alt="sheilacraig/dsh-rea-mcp"></a></td><td><a href="https://github.com/sheilacraig/dsh-rea-mcp"><b>dsh-rea-mcp</b></a><br><sub>sheilacraig</sub></td><td>設定だけで DeepSeek Harness に REA を組み込む</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/ya123-4/rea-dsh-plugin"><img src="https://opengraph.githubassets.com/1/ya123-4/rea-dsh-plugin" width="160" alt="ya123-4/rea-dsh-plugin"></a></td><td><a href="https://github.com/ya123-4/rea-dsh-plugin"><b>rea-dsh-plugin</b></a><br><sub>ya123-4</sub></td><td>DeepSeek Harness に REA の MCP ツールを登録</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td><a href="https://github.com/pablodiazjorge/rea-casebook"><img src="https://raw.githubusercontent.com/pablodiazjorge/rea-casebook/main/media/session-dark.png" width="160" alt="pablodiazjorge/rea-casebook"></a></td><td><a href="https://github.com/pablodiazjorge/rea-casebook"><b>rea-casebook</b></a><br><sub>pablodiazjorge</sub></td><td>Claude Code の結論すべてに実際の REA 証拠を引用させる</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/jinshi666888/rea-playbook"><img src="https://raw.githubusercontent.com/jinshi666888/rea-playbook/main/docs/assets/demo.gif" width="160" alt="jinshi666888/rea-playbook"></a></td><td><a href="https://github.com/jinshi666888/rea-playbook"><b>rea-playbook</b></a><br><sub>jinshi666888</sub></td><td>小さな Electron ターゲット付きの REA ハンズオン</td><td>✅ はい</td><td><sub>プロジェクト README</sub></td></tr>
<tr><td><a href="https://github.com/pablodiazjorge/rea-lab"><img src="https://opengraph.githubassets.com/1/pablodiazjorge/rea-lab" width="160" alt="pablodiazjorge/rea-lab"></a></td><td><a href="https://github.com/pablodiazjorge/rea-lab"><b>rea-lab</b></a><br><sub>pablodiazjorge</sub></td><td>Windows + Ghidra の演習と事前登録した REA 評価</td><td>✅ はい</td><td><sub>リポジトリカード</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/chilliesdev/fmseasonhub-re"><b>fmseasonhub-re</b></a><br><sub>chilliesdev</sub></td><td>REA で FM Season Hub アプリを解析したノート</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/nicolvus/a6000-fw-decomp"><b>a6000-fw-decomp</b></a><br><sub>nicolvus</sub></td><td>REA と Ghidra で Sony A6000 のファームウェアを解析</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/glauberlima/open-scrantic"><b>open-scrantic</b></a><br><sub>glauberlima</sub></td><td>REA で逆解析した 1992 年 Johnny Castaway スクリーンセーバーの Rust 再実装</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/MiaAI-Lab/sparkDash"><b>sparkDash</b></a><br><sub>MiaAI-Lab</sub></td><td>長時間の REA 分析ジョブを統合し、結果をオンデマンドで読み込むマルチデバイスダッシュボード</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/carlhako/keen-clone"><b>keen-clone</b></a><br><sub>carlhako</sub></td><td>REA + Ghidra で関数単位に復元した Commander Keen 1 のネイティブ Linux/SDL2 再実装</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/NathanKanaeru/samp-client-re"><b>samp-client-re</b></a><br><sub>NathanKanaeru</sub></td><td>REA/Ghidra でアーキテクチャを復元した SA-MP 0.3.DL-R1 のクリーンルームクライアント再実装</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/CurLeaf/dsh-command-rea"><b>dsh-command-rea</b></a><br><sub>CurLeaf</sub></td><td>DSH の /rea スラッシュコマンド。リクエストを REA スキルと MCP ツールにルーティング。</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/giveen/decomp.anything"><b>decomp.anything</b></a><br><sub>giveen</sub></td><td>更新停止したマッチング型デコンパイラ decomp.wtf の継続フォーク。Windows/Linux バイナリ対応と REA 連携を追加し、ゲーム以外のプログラムもエージェントが解析できるようにした。</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/gryszzz/reverse-engineer-everything"><b>reverse-engineer-everything</b></a><br><sub>gryszzz</sub></td><td>REA エンジン上に構築されたローカルワークベンチと調査スタジオ。ファイルをアップロードせずに証拠に基づくソフトウェア分析を行う。</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/romangalaxys10-spec/zcode-rea"><b>zcode-rea</b></a><br><sub>romangalaxys10-spec</sub></td><td>公式REAツールキットをラップしたZCodeプラグイン。AIエージェントが証拠付きでクローズドソースのバイナリやアプリ、サイトを逆解析できるようにする。</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/horizon-rust/horizon"><img src="images/horizon-cover.jpg" width="160" alt="horizon-rust/horizon"></a></td><td><a href="https://github.com/horizon-rust/horizon"><b>horizon</b></a><br><sub>horizon-rust</sub></td><td>Rustでゼロから書き直したMinecraft Java版26.3の無料オープンソース版。既存のワールドを開けて同じルールで動き、数百のテストで原版と照合。REAツールでJavaバイトコードを検査。</td><td>✅ はい</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/nextcode4u/jEnesisDS-Decomp-REA"><b>jEnesisDS-Decomp-REA</b></a><br><sub>nextcode4u</sub></td><td>REAとGhidraを使ったクローズドソースjEnesisDS 0.7.4（ニンテンドーDSのセガジェネシスエミュレータ）の無料オープンソース静的逆コンパイル。バイト単位で一致するROM再ビルド付き。</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/johnathanwbranson-commits/ReverseForge"><b>ReverseForge</b></a></td><td>REA とその他のリバースエンジニアリングツールを一つのグラフィカルな画面にまとめた無料の Windows アプリ。クローズドソースのソフトを調べて、その結果をコーディング AI に渡せます。</td><td>✅ はい</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://rea.tools/showcase/dx-ball/"><img src="images/showcase-dx-ball.png" width="160" alt="DX-Ball: sound-pan function"></a></td><td><a href="https://rea.tools/showcase/dx-ball/"><b>DX-Ball: sound-pan function</b></a></td><td>REA が DX-Ball の音響関数をバイト単位で一致する C に戻す過程</td><td>✅ はい</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td><a href="https://rea.tools/showcase/notion/"><img src="images/showcase-notion.png" width="160" alt="Notion: Electron clipboard bridge"></a></td><td><a href="https://rea.tools/showcase/notion/"><b>Notion: Electron clipboard bridge</b></a></td><td>Notion のコピー操作をページから IPC、メインプロセスまで追跡</td><td>✅ はい</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td><a href="https://rea.tools/showcase/th04/"><img src="images/showcase-th04.png" width="160" alt="TH04: PC-98 bullet-ring maths"></a></td><td><a href="https://rea.tools/showcase/th04/"><b>TH04: PC-98 bullet-ring maths</b></a></td><td>16 ビット DOS コードから東方幻想郷の弾幕角度計算を復元</td><td>✅ はい</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td><a href="https://rea.tools/showcase/aegis/"><img src="images/showcase-aegis.png" width="160" alt="Aegis: TOTP code generation"></a></td><td><a href="https://rea.tools/showcase/aegis/"><b>Aegis: TOTP code generation</b></a></td><td>Aegis（Android）が二段階認証コードを生成する仕組みを解明</td><td>✅ はい</td><td><sub>当リポジトリの撮影</sub></td></tr>
<tr><td><a href="https://rea.tools/showcase/ctf/"><img src="images/showcase-ctf.png" width="160" alt="CTF: flag checker"></a></td><td><a href="https://rea.tools/showcase/ctf/"><b>CTF: flag checker</b></a></td><td>DownUnderCTF 2023 のリバーシング問題を順に解く</td><td>✅ はい</td><td><sub>当リポジトリの撮影</sub></td></tr>
</table>

</details>

<a id="atlas-data"></a>

## データと貢献

[data.json](data.json) は項目、[descriptions.json](descriptions.json) は表示用説明、[skill-map.json](skill-map.json) は技術分類と根拠、[llms.txt](llms.txt) はエージェント向けの簡潔な索引です。

追加・修正は [CONTRIBUTING.md](CONTRIBUTING.md) を参照し、元データを編集して `python render.py` と `python validate.py` を実行してください。生成された README は直接編集しません。一部の並び順は [stars.json](stars.json) の過去の記録に基づき、最新の人気や品質の順位ではありません。

---

関連リスト／謝辞：REA コミュニティの多くの項目は [AIshihzong/awesome-reverse-engineer-anything](https://github.com/AIshihzong/awesome-reverse-engineer-anything) を参照・照合しました。

貢献方法は [CONTRIBUTING.md](CONTRIBUTING.md)、ライセンスは [CC0-1.0](LICENSE)。
