![Reverse Engineering Atlas](images/atlas-hero.webp)

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# Reverse Engineering Atlas · 逆向工程專案地圖

依目標、平台與技術整理逆向專案、工具及 Agent 工作流程。開始實作前先查看既有成果：遊戲反編譯與重編譯、應用程式重新實作、Android 與 JavaScript 分析、協定、韌體及配套工具。

**663 筆目錄記錄 · 657 個 GitHub 儲存庫 · 10 類 skill 工作流程 · 5 種 README 語言**

Switch 2 依編輯優先順序置頂，不代表實測熱門程度。分類內沿用累計 Star 快照排序，並非即時趨勢；原快照未記錄擷取時間，缺少數據者排在最後。所有項目皆保留。

> 獨立整理，不綁定單一工具，也不是 REA 或其他上游專案的官方目錄。收錄不代表背書，不保證專案已完成、安全或符合你的授權用途。

<p align="center"><img src="images/hot-switch2-collage.webp" alt="目錄中任天堂 Switch 2 作品的官方封面拼貼：瑪利歐賽車世界、咚奇剛蕉力全開、寶可夢寶可樂園、時之笛 2026 重製、星際火狐 2026 重製、聖火降魔錄命運之織、星之卡比探索發現 Switch 2 版" width="900"></p>

<sub>官方封面，由左至右：瑪利歐賽車 世界；咚奇剛 蕉力全開；寶可夢 寶可樂園；薩爾達傳說：時之笛（2026 Switch 2 重製）；星際火狐（2026 Switch 2 重製）；聖火降魔錄 命運之織；星之卡比 探索發現 Nintendo Switch 2 Edition + 星絆之星。來源：維基百科檔案頁與 Nintendo eShop。© Nintendo / The Pokémon Company，僅供識別。查核日期 2026-12-04（北京）。</sub>

## 目錄

- [從這裡開始](#atlas-start)
- [Skill 技術索引](#atlas-skills)
- [收錄範圍、證據與授權](#atlas-policy)
- [遊戲](#atlas-games)
  - [Nintendo Switch 2](#nintendo-switch-2)
  - [Nintendo Switch](#nintendo-switch)
  - [NES / FC](#nes--fc)
  - [SFC / SNES](#sfc--snes)
  - [MD / Genesis](#md--genesis)
  - [SEGA Saturn](#sega-saturn)
  - [Game Boy](#game-boy)
  - [GBA](#gba)
  - [Nintendo 64](#nintendo-64)
  - [GameCube](#gamecube)
  - [Wii](#wii)
  - [NDS](#nds)
  - [3DS](#3ds)
  - [PS1](#ps1)
  - [PS2](#ps2)
  - [Xbox / Xbox 360](#xbox--xbox-360)
  - [PC / DOS / PC-98](#pc--dos--pc-98)
- [應用程式 / Electron / 桌面](#atlas-app)
- [協定 / 硬體](#atlas-protocol)
- [韌體 / 驅動](#atlas-firmware)
- [資安 / 評測](#atlas-security)
- [逆向工具](#atlas-tooling)
- [REA 官方 Showcase](#atlas-official)
- [選用視圖：使用 REA 的專案](#atlas-rea)
- [資料與貢獻](#atlas-data)

<a id="atlas-start"></a>

## 從這裡開始

- **尋找既有成果:** 依 [遊戲平台](#atlas-games)、[桌面應用程式 / Electron](#atlas-app)、[協定 / 硬體](#atlas-protocol) 或 [韌體 / 驅動程式](#atlas-firmware) 瀏覽。
- **選擇分析方法:** 透過 [十類 skill 技術地圖](#atlas-skills) 尋找 Android、JavaScript、原生二進位、CTF 與淨室重新實作流程。
- **選擇工具:** 查看 [逆向工具](#atlas-tooling) 和 [資安 / 評測](#atlas-security)。工具、skill 與重建後的應用程式有不同用途。
- **確認依據與限制:** 閱讀 [詳細技術地圖](SKILL_MAP.zh-CN.md)，確認官方來源、授權提醒、維護狀態與能力邊界。

使用 Ctrl+F / Cmd+F 搜尋目標名稱、作者/儲存庫、平台或格式，例如 APK、DEX、Electron、WASM、PS2、firmware。找到記錄後，請到上游 README 核對相依套件與目前進度。未收錄不代表沒有相關專案。

<a id="atlas-skills"></a>

## Skill 技術索引

依技術整理十個 skill 入口及相關專案。技術相關不代表上游相依，也不代表使用了 REA。

[證據、授權與限制](SKILL_MAP.zh-CN.md) · [JSON](skill-map.json)

| Skill / 來源 | 技術方向 | 相關專案 |
| --- | --- | --- |
| [REA](https://github.com/morluto/rea) | CLI / MCP, decompilation, cross-references, evidence | [7](SKILL_MAP.zh-CN.md#rea) |
| [reverse-skill](https://github.com/zhaoxuya520/reverse-skill) | target routing, tool discovery, evidence workflows | [6](SKILL_MAP.zh-CN.md#reverse-skill) |
| [android-reverse-engineering-skill](https://github.com/SimoneAvogadro/android-reverse-engineering-skill) | APK / DEX, Kotlin metadata, HTTP API analysis | [7](SKILL_MAP.zh-CN.md#android-reverse-engineering-skill) |
| [replica-skill](https://github.com/Jakeschincariol/replica-skill) | black-box observation, clean-room specs, behavior tests | [5](SKILL_MAP.zh-CN.md#replica-skill) |
| [leanrea](https://github.com/aicodeking/leanrea) | CLI orchestration, target triage, evidence | [6](SKILL_MAP.zh-CN.md#leanrea) |
| [ctf-skills](https://github.com/ljagiello/ctf-skills) | CTF reversing, symbolic execution, emulation | [6](SKILL_MAP.zh-CN.md#ctf-skills) |
| [reverse-skills](https://github.com/P4nda0s/reverse-skills) | decompiler exports, type reconstruction, instrumentation | [6](SKILL_MAP.zh-CN.md#reverse-skills) |
| [hello_js_reverse_skill](https://github.com/WhiteNightShadow/hello_js_reverse_skill) | JavaScript AST, deobfuscation, runtime analysis | [5](SKILL_MAP.zh-CN.md#hello-js-reverse-skill) |
| [Open-ReverseLab](https://github.com/LING71671/open-reverselab) | MCP workbench, native / Android, case reports | [7](SKILL_MAP.zh-CN.md#open-reverselab) |
| [js-reverse-automation--skill](https://github.com/Fausto-404/js-reverse-automation--skill) | CDP, AST, browser runtime, WASM | [7](SKILL_MAP.zh-CN.md#js-reverse-automation-skill) |

<a id="atlas-policy"></a>

## 收錄範圍、證據與授權

**收錄內容：** 公開專案與資料，涵蓋靜態/動態分析、反編譯、重編譯、淨室重新實作及軟體保存。Skill 組織方法，不一定是分析引擎；解包工具不等於原始碼還原，也不授予素材重用權。

**查核範圍：** 技術地圖記錄了 2026-11-07 對 45 個專案的文件查核，並非重新稽核所有舊記錄。本次未安裝或執行這些專案，也未獨立重現效能及安全宣稱。

**REA 僅是選用關係標記：** Yes 需要公開使用證據；No 記錄非 REA 流程或獨立替代方案；Unverified 表示尚未確認此關係。標記不評定品質或授權。僅在基準測試比較 REA 不等於執行時使用 REA。[REA 子集](#atlas-rea) 是選用視圖，不是目錄範圍。

**授權與許可：** 僅分析自有或明確獲授權的目標及資料。不收錄破解、DRM 繞過、盜版程式或未獲許可散布的遊戲素材。公開可見不代表開源授權；不明確、僅限子目錄或商業相依項目的授權須向上游確認。部分專案需要自行提供合法取得的原版資源。

**目錄與專案權利分開：** 本目錄原創貢獻採 [CC0-1.0](LICENSE)。上游程式碼、截圖、商標與第三方內容仍有各自權利限制。封存或早期 Alpha 專案是歷史/實驗參考，不是預設推薦。

<a id="atlas-games"></a>

## 遊戲

### Nintendo Switch 2

#### 瑪利歐賽車 世界

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/adriadam10/mkw-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/6/65/Mario_Kart_World_Cover_Artwork.png" width="160" alt="adriadam10/mkw-recomp"></a></td><td><a href="https://github.com/adriadam10/mkw-recomp"><b>mkw-recomp</b></a><br><sub>adriadam10</sub></td><td>把任天堂 Switch 2 上的《瑪利歐賽車世界》靜態重編譯成原生 Windows 或 Linux 程式，不用模擬器就能玩。需要自己提供遊戲轉儲檔案。</td></tr>
<tr><td><a href="https://github.com/elmonomalvad0/PortWorld-PS5"><img src="https://upload.wikimedia.org/wikipedia/en/6/65/Mario_Kart_World_Cover_Artwork.png" width="160" alt="elmonomalvad0/PortWorld-PS5"></a></td><td><a href="https://github.com/elmonomalvad0/PortWorld-PS5"><b>PortWorld-PS5</b></a><br><sub>elmonomalvad0</sub></td><td>把《瑪利歐賽車世界》移植到已破解的 PlayStation 5 上原生執行</td></tr>
<tr><td><a href="https://github.com/MIXIDtheSilly/kart-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/6/65/Mario_Kart_World_Cover_Artwork.png" width="160" alt="MIXIDtheSilly/kart-recomp"></a></td><td><a href="https://github.com/MIXIDtheSilly/kart-recomp"><b>kart-recomp</b></a><br><sub>MIXIDtheSilly</sub></td><td>把任天堂Switch 2的《卡丁車世界》靜態重編譯成原生Windows程式，用Vulkan渲染。需要自備遊戲dump。</td></tr>
</table>

#### 咚奇剛 蕉力全開

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/Lucas-blip-png/dkb-pc-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/0/01/Donkey_Kong_Bananza_updated_box_art.png" width="160" alt="Lucas-blip-png/dkb-pc-recomp"></a></td><td><a href="https://github.com/Lucas-blip-png/dkb-pc-recomp"><b>dkb-pc-recomp</b></a><br><sub>Lucas-blip-png</sub></td><td>把閉源的任天堂 Switch 2 遊戲《大金剛 香蕉狂歡》透過靜態重編譯做成能在 Windows 上原生執行的程式。需要自己的轉儲，目前能進教學。</td></tr>
<tr><td><a href="https://github.com/Cloudiny/dkb-ps5-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/0/01/Donkey_Kong_Bananza_updated_box_art.png" width="160" alt="Cloudiny/dkb-ps5-recomp"></a></td><td><a href="https://github.com/Cloudiny/dkb-ps5-recomp"><b>dkb-ps5-recomp</b></a><br><sub>Cloudiny</sub></td><td>把《大金剛：香蕉》移植到已破解的 PlayStation 5 上原生執行</td></tr>
</table>

#### 薩爾達傳說：時之笛（2026 Switch 2 重製版）

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/sostenesfreitas/ocarina-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/7/7a/OcarinaofTime2026.jpeg" width="160" alt="sostenesfreitas/ocarina-recomp"></a></td><td><a href="https://github.com/sostenesfreitas/ocarina-recomp"><b>ocarina-recomp</b></a><br><sub>sostenesfreitas</sub></td><td>把你自己的 Switch 2 版《薩爾達傳說：時之笛》重製成原生 Windows 程式，不需要模擬器。</td></tr>
<tr><td><a href="https://github.com/ItsNotRexed/Hookshot"><img src="https://upload.wikimedia.org/wikipedia/en/7/7a/OcarinaofTime2026.jpeg" width="160" alt="ItsNotRexed/Hookshot"></a></td><td><a href="https://github.com/ItsNotRexed/Hookshot"><b>Hookshot</b></a><br><sub>ItsNotRexed</sub></td><td>把任天堂 Switch 2 上的《薩爾達傳說：時之笛》重製版變成可以在 Windows 上原生執行的程式，不需要模擬器，用你自己的遊戲轉儲。</td></tr>
<tr><td><a href="https://github.com/Chiuauaa/oot-pc-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/7/7a/OcarinaofTime2026.jpeg" width="160" alt="Chiuauaa/oot-pc-recomp"></a></td><td><a href="https://github.com/Chiuauaa/oot-pc-recomp"><b>oot-pc-recomp</b></a><br><sub>Chiuauaa</sub></td><td>把《薩爾達傳說：時之笛》（Switch 2）透過靜態重編譯做成原生 PC 程式（Vulkan 渲染）。基於 DKB Recomp / TotK Recomp。需要自備遊戲 dump，不包含任何遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/RealZotto/oot2-native"><img src="https://upload.wikimedia.org/wikipedia/en/7/7a/OcarinaofTime2026.jpeg" width="160" alt="RealZotto/oot2-native"></a></td><td><a href="https://github.com/RealZotto/oot2-native"><b>oot2-native</b></a><br><sub>RealZotto</sub></td><td>把任天堂 Switch 2 上的《薩爾達傳說：時之笛》重製版變成可以在電腦上直接執行的原生程式。需要自己準備遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/Dimi42FR/OcaDim"><img src="https://upload.wikimedia.org/wikipedia/en/7/7a/OcarinaofTime2026.jpeg" width="160" alt="Dimi42FR/OcaDim"></a></td><td><a href="https://github.com/Dimi42FR/OcaDim"><b>OcaDim</b></a><br><sub>Dimi42FR</sub></td><td>把《薩爾達傳說：時之笛》做成能在電腦上原生跑的免費開源專案，還加了 AMD 插幀和更高幀率優化。自己用正版遊戲檔案編譯。</td></tr>
</table>

#### 寶可夢 寶可樂園

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/Dittobyte/Recompia"><img src="https://upload.wikimedia.org/wikipedia/en/6/6a/Pok%C3%A9mon_Pokopia_box_art.png" width="160" alt="Dittobyte/Recompia"></a></td><td><a href="https://github.com/Dittobyte/Recompia"><b>Recompia</b></a><br><sub>Dittobyte</sub></td><td>把任天堂 Switch 2 上的《寶可夢 寶可樂園》變成可以在 Windows 或 Linux 上直接執行的原生程式，支援連線、模組和更高解析度。需要自己準備遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/drakolordx7/switch2-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/6/6a/Pok%C3%A9mon_Pokopia_box_art.png" width="160" alt="drakolordx7/switch2-recomp"></a></td><td><a href="https://github.com/drakolordx7/switch2-recomp"><b>switch2-recomp</b></a><br><sub>drakolordx7</sub></td><td>把任天堂 Switch 2 上的《寶可夢 波克皮亞》變成可以在 Windows 上原生執行的程式，不需要模擬器，用你自己的遊戲轉儲。</td></tr>
</table>

#### 重製 / 移植

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/metrist38/fefw-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/a/af/Fire_Emblem_Fortune%27s_Weave_cover.jpg" width="160" alt="metrist38/fefw-recomp"></a></td><td><a href="https://github.com/metrist38/fefw-recomp"><b>fefw-recomp</b></a><br><sub>metrist38</sub></td><td>把 Switch 2 的《火焰紋章：命運之織》程式碼靜態重編譯成原生 PC 程式來玩。需要你自己提供遊戲轉儲，專案裡不含任何遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/SerenityG4K/SpaceAnimalsRecomp"><img src="https://upload.wikimedia.org/wikipedia/en/0/03/StarFox2026Cover.jpg" width="160" alt="SerenityG4K/SpaceAnimalsRecomp"></a></td><td><a href="https://github.com/SerenityG4K/SpaceAnimalsRecomp"><b>SpaceAnimalsRecomp</b></a><br><sub>SerenityG4K</sub></td><td>把任天堂 Switch 2 版的《星際火狐》靜態重編譯成可以在 Windows 上原生運行的程式，你需要提供自己合法擁有的遊戲副本。倉庫裡不含遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/mario-ttide/Inhale"><img src="https://assets.nintendo.com/image/upload/q_auto/f_auto/store/software/switch2/70010000096829/0a06bf277f1eb585fcbb7ddeb4f70014fd1c860d326eb33c8accf4d4827ade72" width="160" alt="mario-ttide/Inhale"></a></td><td><a href="https://github.com/mario-ttide/Inhale"><b>Inhale</b></a><br><sub>mario-ttide</sub></td><td>把《星之卡比 探索發現》（Switch 2 版）做成能在電腦上原生執行的遊戲，不需要模擬器</td></tr>
</table>

### Nintendo Switch

#### 密特羅德 生存恐懼

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/yozander2009-stack/Metroid-Dread-Recomp"><img src="https://upload.wikimedia.org/wikipedia/en/f/f7/Metroid_Dread_Banner.png" width="160" alt="yozander2009-stack/Metroid-Dread-Recomp"></a></td><td><a href="https://github.com/yozander2009-stack/Metroid-Dread-Recomp"><b>Metroid-Dread-Recomp</b></a><br><sub>yozander2009-stack</sub></td><td>把閉源的《銀河戰士：生存恐懼》（Switch）變成你能在電腦上跑的原生程式（需自備檔案）</td></tr>
<tr><td><a href="https://github.com/var-flotsam/dread-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/f/f7/Metroid_Dread_Banner.png" width="160" alt="var-flotsam/dread-decomp"></a></td><td><a href="https://github.com/var-flotsam/dread-decomp"><b>dread-decomp</b></a><br><sub>var-flotsam</sub></td><td>對任天堂Switch上的《密特羅德 生存恐懼》做逐位元組匹配的反編譯，目標是做出真正的原生PC移植版。</td></tr>
</table>

#### 魔兵驚天錄 3

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/Zexyen/Witch-Time"><img src="https://upload.wikimedia.org/wikipedia/en/f/fe/Bayonetta_3_cover.webp" width="160" alt="Zexyen/Witch-Time"></a></td><td><a href="https://github.com/Zexyen/Witch-Time"><b>Witch-Time</b></a><br><sub>Zexyen</sub></td><td>把閉源的《獵天使魔女3》（Switch）變成你能在電腦上跑的原生程式（需自備遊戲檔）</td></tr>
<tr><td><a href="https://github.com/aoxzh/bayo3-recomp"><img src="https://opengraph.githubassets.com/1/aoxzh/bayo3-recomp" width="160" alt="aoxzh/bayo3-recomp"></a></td><td><a href="https://github.com/aoxzh/bayo3-recomp"><b>bayo3-recomp</b></a><br><sub>aoxzh</sub></td><td>把任天堂 Switch 上的《Bayonetta 3》透過靜態重編譯做成原生 Windows/Linux/Android 程式，用 Vulkan 渲染。需要自備轉儲。</td></tr>
</table>

#### 密特羅德 究極 4 穿越未知

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/linuxopt/mp4-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/4/48/Metroid_Prime_4_Beyond_cover_art.png" width="160" alt="linuxopt/mp4-recomp"></a></td><td><a href="https://github.com/linuxopt/mp4-recomp"><b>mp4-recomp</b></a><br><sub>linuxopt</sub></td><td>從零重寫的任天堂Switch遊戲《密特羅德 究極4：超越》的免費開源Linux原生版。用你自己的遊戲dump就能玩，不用模擬器。</td></tr>
<tr><td><a href="https://github.com/jaigner-hub/metroid-prime-4-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/4/48/Metroid_Prime_4_Beyond_cover_art.png" width="160" alt="jaigner-hub/metroid-prime-4-recomp"></a></td><td><a href="https://github.com/jaigner-hub/metroid-prime-4-recomp"><b>metroid-prime-4-recomp</b></a><br><sub>jaigner-hub</sub></td><td>把任天堂 Switch 遊戲《密特羅德 Prime 4：超越》透過靜態重編譯做成能在 Windows 上原生執行的程式。需要自己的遊戲轉儲。</td></tr>
</table>

#### 反編譯 / 重編譯

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/GRAnimated/MinecraftLCE"><img src="https://opengraph.githubassets.com/1/GRAnimated/MinecraftLCE" width="160" alt="GRAnimated/MinecraftLCE"></a></td><td><a href="https://github.com/GRAnimated/MinecraftLCE"><b>MinecraftLCE</b></a><br><sub>GRAnimated</sub></td><td>大家正在一點一點地把閉源的《Minecraft》主機版（任天堂 Switch 版）還原成可讀的原始碼。</td></tr>
<tr><td><a href="https://github.com/jmars125/xcx-recomp"><img src="https://assets.nintendo.com/image/upload/q_auto/f_auto/store/software/switch/70010000088832/d33ed7f51de601b10cafa5814fd786bbad317b0421a43d54917a2c647be2f23b" width="160" alt="jmars125/xcx-recomp"></a></td><td><a href="https://github.com/jmars125/xcx-recomp"><b>xcx-recomp</b></a><br><sub>jmars125</sub></td><td>把閉源的《異度神劍 X 終極版》（Switch）透過靜態重編譯做成能在 Windows 上原生執行的程式。需要自己提供合法轉儲的遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/Dimi-Sama/OrbitalsPCRecomp"><img src="https://upload.wikimedia.org/wikipedia/en/1/1b/Orbitals_cover_art.jpg" width="160" alt="OrbitalsPCRecomp"></a></td><td><a href="https://github.com/Dimi-Sama/OrbitalsPCRecomp"><b>OrbitalsPCRecomp</b></a></td><td>用靜態重編譯把閉源的任天堂 Switch 遊戲 Orbitals 做成原生 PC 版本。</td></tr>
<tr><td><a href="https://github.com/ILFforever/YW4Recomp"><img src="https://upload.wikimedia.org/wikipedia/en/8/87/Yokai_Watch_4.jpg" width="160" alt="ILFforever/YW4Recomp"></a></td><td><a href="https://github.com/ILFforever/YW4Recomp"><b>YW4Recomp</b></a><br><sub>ILFforever</sub></td><td>把任天堂Switch上的《妖怪手錶4++》靜態重編譯成原生Windows和Linux程式，自帶Vulkan渲染器。</td></tr>
<tr><td><a href="https://github.com/KevinBonnoron/xc2-decomp"><img src="https://opengraph.githubassets.com/1/KevinBonnoron/xc2-decomp" width="160" alt="KevinBonnoron/xc2-decomp"></a></td><td><a href="https://github.com/KevinBonnoron/xc2-decomp"><b>xc2-decomp</b></a><br><sub>KevinBonnoron</sub></td><td>任天堂Switch版《異度神劍2》的匹配反編譯：能重建原版遊戲二進位的原始碼專案。</td></tr>
</table>

#### 重製 / 移植

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/valentderah/totk-pc-recomp"><img src="images/totk-pc-recomp-card.png" width="160" alt="valentderah/totk-pc-recomp"></a></td><td><a href="https://github.com/valentderah/totk-pc-recomp"><b>totk-pc-recomp</b></a><br><sub>valentderah</sub></td><td>把任天堂 Switch 上的《薩爾達傳說：王國之淚》靜態重編譯成原生 Windows 程式，不用模擬器就能玩。需要自己提供遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/Revivedx/SavageWindRecomp"><img src="images/Revivedx-SavageWindRecomp-og.png" width="160" alt="Revivedx/SavageWindRecomp"></a></td><td><a href="https://github.com/Revivedx/SavageWindRecomp"><b>SavageWindRecomp</b></a><br><sub>Revivedx</sub></td><td>把閉源的《薩爾達傳說：曠野之息》（Switch）變成你能在 Windows/Linux 上跑的原生程式（需自備檔案）</td></tr>
<tr><td><a href="https://github.com/peiikai/LASRecomp"><img src="https://opengraph.githubassets.com/1/peiikai/LASRecomp" width="160" alt="peiikai/LASRecomp"></a></td><td><a href="https://github.com/peiikai/LASRecomp"><b>LASRecomp</b></a><br><sub>peiikai</sub></td><td>把 2019 年任天堂 Switch 版《薩爾達傳說：織夢島》變成可以在 Windows、macOS 或 Linux 上原生執行的程式，用你自己的遊戲轉儲。</td></tr>
<tr><td><a href="https://github.com/captainj-sparrow/astral-chain-pc-recomp"><img src="images/captainj-sparrow-astral-chain-pc-recomp-og.png" width="160" alt="captainj-sparrow/astral-chain-pc-recomp"></a></td><td><a href="https://github.com/captainj-sparrow/astral-chain-pc-recomp"><b>astral-chain-pc-recomp</b></a><br><sub>captainj-sparrow</sub></td><td>把閉源的《異界鎖鏈》（Switch）變成你能在 Windows 上跑的原生程式（需自備遊戲檔）</td></tr>
<tr><td><a href="https://github.com/Simon3Sarkis/super-odyssey-pc-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/8/8d/Super_Mario_Odyssey.jpg" width="160" alt="Simon3Sarkis/super-odyssey-pc-recomp"></a></td><td><a href="https://github.com/Simon3Sarkis/super-odyssey-pc-recomp"><b>super-odyssey-pc-recomp</b></a><br><sub>Simon3Sarkis</sub></td><td>把任天堂 Switch 上的《超級瑪利歐 奧德賽》靜態重編譯成原生 Windows 或 Linux 程式，不用模擬器就能玩。需要自己提供遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/OpenSmash-Ultimate/OpenSmash-Ultimate"><img src="https://opengraph.githubassets.com/1/OpenSmash-Ultimate/OpenSmash-Ultimate" width="160" alt="OpenSmash-Ultimate/OpenSmash-Ultimate"></a></td><td><a href="https://github.com/OpenSmash-Ultimate/OpenSmash-Ultimate"><b>OpenSmash-Ultimate</b></a><br><sub>OpenSmash-Ultimate</sub></td><td>把任天堂 Switch 上的《Super Smash Bros. Ultimate》透過靜態重編譯合併做成原生 PC 版。需要自備轉儲和金鑰。</td></tr>
<tr><td><a href="https://github.com/smm2recomp/smm2recomp"><img src="https://upload.wikimedia.org/wikipedia/en/c/c7/Super_Mario_Maker_2.jpg" width="160" alt="smm2recomp/smm2recomp"></a></td><td><a href="https://github.com/smm2recomp/smm2recomp"><b>smm2recomp</b></a><br><sub>smm2recomp</sub></td><td>用靜態重編譯把閉源的 Switch《超級瑪利歐製造2》做成能在電腦、Mac、Linux 等平台原生執行的程式；需要你自己提供遊戲轉儲。</td></tr>
<tr><td><a href="https://github.com/peiikai/ReTri"><img src="https://upload.wikimedia.org/wikipedia/en/1/1e/The_Legend_of_Zelda_%E2%80%93_Echoes_of_Wisdom.jpg" width="160" alt="peiikai/ReTri"></a></td><td><a href="https://github.com/peiikai/ReTri"><b>ReTri</b></a><br><sub>peiikai</sub></td><td>把任天堂 Switch 遊戲《薩爾達傳說：智慧的回響》變成能在 Windows、Mac、Linux、手機和平板上直接執行的程式。需要自己擁有遊戲正版檔案。</td></tr>
<tr><td><a href="https://github.com/tukidev-lgtm/Tera-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/0/00/Pok%C3%A9mon_Scarlet_and_Violet_banner.png" width="160" alt="tukidev-lgtm/Tera-recomp"></a></td><td><a href="https://github.com/tukidev-lgtm/Tera-recomp"><b>Tera-recomp</b></a><br><sub>tukidev-lgtm</sub></td><td>把任天堂 Switch 上的《寶可夢 朱》靜態重編譯成帶 Vulkan 渲染的原生 Windows 程式，不用模擬器就能玩。需要自己提供遊戲轉儲和金鑰。</td></tr>
<tr><td><a href="https://github.com/raulzrrs/swsh-recomp">預覽暫時無法顯示 · 查看原始專案</a></td><td><a href="https://github.com/raulzrrs/swsh-recomp"><b>swsh-recomp</b></a><br><sub>raulzrrs</sub></td><td>把 Switch 上的《寶可夢 劍／盾》遊戲程式碼提前翻譯成電腦能直接跑的程式，不用模擬器就能在 Windows 上玩。你得自己準備正版遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/RussoPhone/tomodachi-ltd-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/d/d7/Tomodachi_Life_-_Living_The_Dream.jpeg" width="160" alt="RussoPhone/tomodachi-ltd-recomp"></a></td><td><a href="https://github.com/RussoPhone/tomodachi-ltd-recomp"><b>tomodachi-ltd-recomp</b></a><br><sub>RussoPhone</sub></td><td>把任天堂 Switch 遊戲《朋友收集：夢想生活》靜態重編譯成可在 PC 上原生執行的早期免費開源移植（需要自備 dump）。</td></tr>
<tr><td><a href="https://github.com/godofknife/TMSRecomp"><img src="images/tmsrecomp.png" width="160" alt="godofknife/TMSRecomp"></a></td><td><a href="https://github.com/godofknife/TMSRecomp"><b>TMSRecomp</b></a><br><sub>godofknife</sub></td><td>把《東京幻影會話#FE 安可》做成能在電腦上原生執行的遊戲，不需要模擬器</td></tr>
<tr><td><a href="https://github.com/IamWilmar/xenoblade3-recomp"><img src="https://raw.githubusercontent.com/IamWilmar/xenoblade3-recomp/main/docs/icon.png" width="160" alt="IamWilmar/xenoblade3-recomp"></a></td><td><a href="https://github.com/IamWilmar/xenoblade3-recomp"><b>xenoblade3-recomp</b></a><br><sub>IamWilmar</sub></td><td>一個免費開源的閉源《異度神劍3》原生Android移植（針對特定掌機）。遊戲自己的ARM64程式碼原生執行，SDK被重新實作。需要你自己提取的檔案。</td></tr>
<tr><td><a href="https://github.com/savagewindrecomp/savagewind-recomp"><img src="https://opengraph.githubassets.com/1/savagewindrecomp/savagewind-recomp" width="160" alt="savagewindrecomp/savagewind-recomp"></a></td><td><a href="https://github.com/savagewindrecomp/savagewind-recomp"><b>savagewind-recomp</b></a><br><sub>savagewindrecomp</sub></td><td>把閉源的任天堂 Switch 版《薩爾達傳說：曠野之息》靜態重編譯成可以在 Windows 和 Linux 上原生執行的程式。</td></tr>
</table>

### NES / FC

#### 反編譯 / 重編譯

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/aldonunez/zelda1-disassembly"><img src="https://upload.wikimedia.org/wikipedia/en/4/41/Legend_of_zelda_cover_%28with_cartridge%29_gold.png" width="160" alt="aldonunez/zelda1-disassembly"></a></td><td><a href="https://github.com/aldonunez/zelda1-disassembly"><b>zelda1-disassembly</b></a><br><sub>aldonunez</sub></td><td>初代薩爾達傳說（FC）完整反組譯</td></tr>
<tr><td><a href="https://github.com/captainsouthbird/smb3"><img src="https://upload.wikimedia.org/wikipedia/en/a/a5/Super_Mario_Bros._3_coverart.png" width="160" alt="captainsouthbird/smb3"></a></td><td><a href="https://github.com/captainsouthbird/smb3"><b>smb3</b></a><br><sub>captainsouthbird</sub></td><td>《超級瑪利歐兄弟3》美版 NES PRG1 的逐位元組一致 NESASM 反組譯，還原原始 6502 分 bank 配置。</td></tr>
</table>

#### 重製 / 移植

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/formae-group/ducktales-recompiled"><img src="https://opengraph.githubassets.com/1/formae-group/ducktales-recompiled" width="160" alt="formae-group/ducktales-recompiled"></a></td><td><a href="https://github.com/formae-group/ducktales-recompiled"><b>ducktales-recompiled</b></a><br><sub>formae-group</sub></td><td>把經典 NES 遊戲《唐老鴨歷險記》的原始二進位用 NESRecomp 翻譯成原生 PC 程式的免費開源專案，不用模擬器就能玩。</td></tr>
<tr><td>—</td><td><a href="https://github.com/GrubGrubgit/cv2-recomp"><b>cv2-recomp</b></a><br><sub>GrubGrubgit</sub></td><td>把 NES 經典《惡魔城 II：西蒙的探索》靜態重編譯成原生程式碼，還附帶一個英語重譯版。</td></tr>
</table>

#### 資源擷取與工具

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/SourMesen/Mesen2"><img src="https://opengraph.githubassets.com/1/SourMesen/Mesen2" width="160" alt="SourMesen/Mesen2"></a></td><td><a href="https://github.com/SourMesen/Mesen2"><b>Mesen2</b></a><br><sub>SourMesen</sub></td><td>內建強大除錯工具的多機種模擬器</td></tr>
</table>

### SFC / SNES

#### 反編譯 / 重編譯

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/snesrev/zelda3"><img src="https://upload.wikimedia.org/wikipedia/en/2/21/The_Legend_of_Zelda_A_Link_to_the_Past_SNES_Game_Cover.jpg" width="160" alt="snesrev/zelda3"></a></td><td><a href="https://github.com/snesrev/zelda3"><b>zelda3</b></a><br><sub>snesrev</sub></td><td>以 C 重寫的薩爾達傳說 眾神的三角力量，支援寬螢幕（ROM 需自備）</td></tr>
<tr><td><a href="https://github.com/snesrev/sm"><img src="https://upload.wikimedia.org/wikipedia/en/e/e4/Smetroidbox.jpg" width="160" alt="snesrev/sm"></a></td><td><a href="https://github.com/snesrev/sm"><b>sm</b></a><br><sub>snesrev</sub></td><td>以 C 重寫的超級銀河戰士（ROM 需自備）</td></tr>
<tr><td><a href="https://github.com/Herringway/ebsrc"><img src="https://upload.wikimedia.org/wikipedia/en/1/1f/EarthBound_Box.jpg" width="160" alt="Herringway/ebsrc"></a></td><td><a href="https://github.com/Herringway/ebsrc"><b>ebsrc</b></a><br><sub>Herringway</sub></td><td>《地球冒險 / Mother 2》的進行中 65816 反組譯，目標是進一步做成 C 反編譯。需要自備 ROM。</td></tr>
<tr><td><a href="https://github.com/MaChInEgUn3/tg3000-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/8/80/Top_Gear_3000_Coverart.png" width="160" alt="MaChInEgUn3/tg3000-decomp"></a></td><td><a href="https://github.com/MaChInEgUn3/tg3000-decomp"><b>tg3000-decomp</b></a><br><sub>MaChInEgUn3</sub></td><td>對SNES賽車遊戲《最高速3000》做帶註解的反組譯，並把遊戲邏輯重寫成可讀的C程式碼，逐個函式對照原版驗證正確性。</td></tr>
</table>

#### 重製 / 移植

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/snesrev/smw"><img src="https://upload.wikimedia.org/wikipedia/en/3/32/Super_Mario_World_Coverart.png" width="160" alt="snesrev/smw"></a></td><td><a href="https://github.com/snesrev/smw"><b>smw</b></a><br><sub>snesrev</sub></td><td>以 C 重寫的超級瑪利歐世界（ROM 需自備）</td></tr>
<tr><td><a href="https://github.com/MrJackSpade/SuperMetroidDecomp"><img src="images/supermetroid-decomp.png" width="160" alt="MrJackSpade/SuperMetroidDecomp"></a></td><td><a href="https://github.com/MrJackSpade/SuperMetroidDecomp"><b>SuperMetroidDecomp</b></a><br><sub>MrJackSpade</sub></td><td>把閉源的 SNES 遊戲《超級銀河戰士》用 C# 重實現成原始碼移植，從你自己的 ROM 提取資源，支援現代 Windows 和 Android。</td></tr>
<tr><td><a href="https://github.com/rac08241988/MegaMan7-Recomp"><img src="https://upload.wikimedia.org/wikipedia/en/2/27/Mega_Man_7_Coverart.jpg" width="160" alt="rac08241988/MegaMan7-Recomp"></a></td><td><a href="https://github.com/rac08241988/MegaMan7-Recomp"><b>MegaMan7-Recomp</b></a><br><sub>rac08241988</sub></td><td>把閉源SNES遊戲《洛克人7》透過靜態重編譯做成非官方原生PC版。需自備ROM。</td></tr>
</table>

### MD / Genesis

#### 反編譯 / 重編譯

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/sonicretro/s1disasm"><img src="https://upload.wikimedia.org/wikipedia/en/b/ba/Sonic_the_Hedgehog_1_Genesis_box_art.jpg" width="160" alt="sonicretro/s1disasm"></a></td><td><a href="https://github.com/sonicretro/s1disasm"><b>s1disasm</b></a><br><sub>sonicretro</sub></td><td>音速小子（MD）完整反組譯</td></tr>
<tr><td><a href="https://github.com/sonicretro/s2disasm"><img src="https://upload.wikimedia.org/wikipedia/en/0/0c/Sonic_2_US_Cover.jpg" width="160" alt="sonicretro/s2disasm"></a></td><td><a href="https://github.com/sonicretro/s2disasm"><b>s2disasm</b></a><br><sub>sonicretro</sub></td><td>音速小子 2（MD）完整反組譯</td></tr>
<tr><td><a href="https://github.com/sonicretro/skdisasm"><img src="https://upload.wikimedia.org/wikipedia/en/d/d3/Sonic_%26_Knuckles_cover.jpg" width="160" alt="sonicretro/skdisasm"></a></td><td><a href="https://github.com/sonicretro/skdisasm"><b>skdisasm</b></a><br><sub>sonicretro</sub></td><td>Sonic 3 &amp; Knuckles 完整反組譯</td></tr>
<tr><td><a href="https://github.com/crabsmack/xmen2-pc"><img src="https://upload.wikimedia.org/wikipedia/en/a/aa/X-Men_2_Clone_Wars_cover.jpg" width="160" alt="crabsmack/xmen2-pc"></a></td><td><a href="https://github.com/crabsmack/xmen2-pc"><b>xmen2-pc</b></a><br><sub>crabsmack</sub></td><td>把 1995 年 Genesis 遊戲《X-Men 2: Clone Wars》從完整反編譯重建成原生 PC 遊戲，支援寬屏、高幀率和最多 4 人本地或線上合作。需要自己的 ROM。</td></tr>
</table>

#### 重製 / 移植

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/RSDKModding/RSDKv4-Decompilation"><img src="https://raw.githubusercontent.com/RSDKModding/RSDKv4-Decompilation/main/header.png?raw=true" width="160" alt="RSDKModding/RSDKv4-Decompilation"></a></td><td><a href="https://github.com/RSDKModding/RSDKv4-Decompilation"><b>RSDKv4-Decompilation</b></a><br><sub>RSDKModding</sub></td><td>音速小子 1、2（2013）引擎的反編譯</td></tr>
<tr><td><a href="https://github.com/RSDKModding/RSDKv5-Decompilation"><img src="https://raw.githubusercontent.com/RSDKModding/RSDKv5-Decompilation/master/header.png?raw=true" width="160" alt="RSDKModding/RSDKv5-Decompilation"></a></td><td><a href="https://github.com/RSDKModding/RSDKv5-Decompilation"><b>RSDKv5-Decompilation</b></a><br><sub>RSDKModding</sub></td><td>Sonic Mania 的引擎反編譯（讀取你自己的資料檔）</td></tr>
<tr><td><a href="https://github.com/YuutaTsubasa/ChaotixRecompiled"><img src="https://upload.wikimedia.org/wikipedia/en/d/dd/Knuckles%27_Chaotix_Coverart.png" width="160" alt="YuutaTsubasa/ChaotixRecompiled"></a></td><td><a href="https://github.com/YuutaTsubasa/ChaotixRecompiled"><b>ChaotixRecompiled</b></a><br><sub>YuutaTsubasa</sub></td><td>把 1995 年 Sega 32X 遊戲《Knuckles&#x27; Chaotix》靜態重編譯成原生多平台程式（Windows/Linux/macOS/Android），支援真正寬屏。需要自己的 ROM。</td></tr>
<tr><td><a href="https://github.com/RuiNelson/StreetsOfRageProject"><img src="https://upload.wikimedia.org/wikipedia/en/0/06/Streets_of_Rage_%28cover%29.jpg" width="160" alt="RuiNelson/StreetsOfRageProject"></a></td><td><a href="https://github.com/RuiNelson/StreetsOfRageProject"><b>StreetsOfRageProject</b></a><br><sub>RuiNelson</sub></td><td>從零重寫並重編譯了世嘉Mega Drive經典遊戲《怒之鐵拳》（Streets of Rage），讓你可以在現代電腦上用自己合法擁有的ROM玩和研究它。</td></tr>
</table>

### SEGA Saturn

#### 反編譯 / 重編譯

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/yaz0r/Azel"><img src="https://github.com/user-attachments/assets/71f6a246-24cc-4d64-9673-53b9e4c3e4df" width="160" alt="yaz0r/Azel"></a></td><td><a href="https://github.com/yaz0r/Azel"><b>Azel</b></a><br><sub>yaz0r</sub></td><td>經逆向後重新實作的 Panzer Dragoon Saga</td></tr>
<tr><td><a href="https://github.com/TheShmupDev/terra-diver-enhanced-edition"><img src="images/terra-diver-recomp-og.png" width="160" alt="TheShmupDev/terra-diver-enhanced-edition"></a></td><td><a href="https://github.com/TheShmupDev/terra-diver-enhanced-edition"><b>terra-diver-enhanced-edition</b></a><br><sub>TheShmupDev</sub></td><td>把世嘉土星和街機版《蒼穹紅蓮隊》（Terra Diver）靜態重編譯成原生 PC 程式，用自己的碟就能在現代電腦上玩這款射擊遊戲。</td></tr>
<tr><td><a href="https://github.com/indieindie7/congo-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/b/b6/Congo_the_Movie_gamebox.jpg" width="160" alt="indieindie7/congo-decomp"></a></td><td><a href="https://github.com/indieindie7/congo-decomp"><b>congo-decomp</b></a><br><sub>indieindie7</sub></td><td>對閉源的世嘉土星遊戲《剛果：失落的津吉城》做的僅命名反編譯，提供 Ghidra 函式名，不含任何遊戲資料。</td></tr>
</table>

#### 重製 / 移植

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/mattkuhnQAAI/sfiii-native"><img src="https://upload.wikimedia.org/wikipedia/en/d/dc/Shining_Force_III_cover.jpg" width="160" alt="mattkuhnQAAI/sfiii-native"></a></td><td><a href="https://github.com/mattkuhnQAAI/sfiii-native"><b>sfiii-native</b></a><br><sub>mattkuhnQAAI</sub></td><td>世嘉土星《Shining Force III》（情景 1–3）的實驗性原生 PC 靜態重編譯移植，支援寬螢幕預覽</td></tr>
</table>

### Game Boy

#### 反編譯 / 重編譯

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/pret/pokered"><img src="https://upload.wikimedia.org/wikipedia/en/a/af/Pok%C3%A9mon_Red_and_Blue_cover_art.webp" width="160" alt="pret/pokered"></a></td><td><a href="https://github.com/pret/pokered"><b>pokered</b></a><br><sub>pret</sub></td><td>寶可夢 紅/藍完整反組譯</td></tr>
<tr><td><a href="https://github.com/pret/pokecrystal"><img src="https://github.com/user-attachments/assets/c39cb860-bb9c-4204-9184-b2761ead0a74" width="160" alt="pret/pokecrystal"></a></td><td><a href="https://github.com/pret/pokecrystal"><b>pokecrystal</b></a><br><sub>pret</sub></td><td>寶可夢 水晶完整反組譯</td></tr>
<tr><td><a href="https://github.com/zladx/LADX-Disassembly"><img src="https://raw.githubusercontent.com/zladx/LADX-Disassembly/main/docs/entities.png" width="160" alt="zladx/LADX-Disassembly"></a></td><td><a href="https://github.com/zladx/LADX-Disassembly"><b>LADX-Disassembly</b></a><br><sub>zladx</sub></td><td>薩爾達傳說 織夢島 DX 完整反組譯</td></tr>
<tr><td><a href="https://github.com/pret/pokeyellow"><img src="https://upload.wikimedia.org/wikipedia/en/a/af/Pok%C3%A9mon_Red_and_Blue_cover_art.webp" width="160" alt="pret/pokeyellow"></a></td><td><a href="https://github.com/pret/pokeyellow"><b>pokeyellow</b></a><br><sub>pret</sub></td><td>寶可夢 皮卡丘完整反組譯</td></tr>
<tr><td><a href="https://github.com/pret/pokegold"><img src="https://upload.wikimedia.org/wikipedia/en/4/4c/Pok%C3%A9mon_box_art_-_Gold_Version.png" width="160" alt="pret/pokegold"></a></td><td><a href="https://github.com/pret/pokegold"><b>pokegold</b></a><br><sub>pret</sub></td><td>寶可夢 金/銀完整反組譯</td></tr>
</table>

#### 重製 / 移植

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/bryanthaboi/gen1recomp"><img src="https://raw.githubusercontent.com/bryanthaboi/gen1recomp/refs/heads/dev/assets/logo/logo.png" width="160" alt="bryanthaboi/gen1recomp"></a></td><td><a href="https://github.com/bryanthaboi/gen1recomp"><b>gen1recomp</b></a><br><sub>bryanthaboi</sub></td><td>用 Lua 和 LÖVE2D 從零重寫的原版寶可夢第一、二、三代遊戲。</td></tr>
</table>

### GBA

#### 反編譯 / 重編譯

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/pret/pokeemerald"><img src="https://user-images.githubusercontent.com/35422415/226195894-bd8307ea-f6be-46cc-85ec-dd28b4f2d144.gif" width="160" alt="pret/pokeemerald"></a></td><td><a href="https://github.com/pret/pokeemerald"><b>pokeemerald</b></a><br><sub>pret</sub></td><td>寶可夢 綠寶石的 C 原始碼，無數改版的起點</td></tr>
<tr><td><a href="https://github.com/pret/pokefirered"><img src="https://upload.wikimedia.org/wikipedia/en/a/a7/Pokemon_LeafGreen_box.jpg" width="160" alt="pret/pokefirered"></a></td><td><a href="https://github.com/pret/pokefirered"><b>pokefirered</b></a><br><sub>pret</sub></td><td>寶可夢 火紅/葉綠的 C 原始碼</td></tr>
<tr><td><a href="https://github.com/pret/pokeruby"><img src="https://upload.wikimedia.org/wikipedia/en/b/be/PokemonRubySapphireBox.jpg" width="160" alt="pret/pokeruby"></a></td><td><a href="https://github.com/pret/pokeruby"><b>pokeruby</b></a><br><sub>pret</sub></td><td>寶可夢 紅寶石/藍寶石的 C 原始碼</td></tr>
<tr><td><a href="https://github.com/zeldaret/tmc"><img src="https://upload.wikimedia.org/wikipedia/en/0/0a/TLOZ-_Minish_Cap_NA_Box_art.png" width="160" alt="zeldaret/tmc"></a></td><td><a href="https://github.com/zeldaret/tmc"><b>tmc</b></a><br><sub>zeldaret</sub></td><td>薩爾達傳說 縮小帽，反編譯為 C</td></tr>
<tr><td><a href="https://github.com/SAT-R/sa2"><img src="https://upload.wikimedia.org/wikipedia/en/a/a1/Sonic_Advance_2_Coverart.png" width="160" alt="SAT-R/sa2"></a></td><td><a href="https://github.com/SAT-R/sa2"><b>sa2</b></a><br><sub>SAT-R</sub></td><td>《索尼克衝刺》1 與 2 的匹配反編譯，並帶有 SDL 等移植。需要自備 ROM。</td></tr>
<tr><td><a href="https://github.com/pret/pmd-red"><img src="https://upload.wikimedia.org/wikipedia/en/d/d3/Pok%C3%A9mon_Mystery_Dungeon_Blue_and_Red_Rescue_Team_cover_arts.jpg" width="160" alt="pret/pmd-red"></a></td><td><a href="https://github.com/pret/pmd-red"><b>pmd-red</b></a><br><sub>pret</sub></td><td>寶可夢不可思議的迷宮 紅之救助隊，反編譯為 C</td></tr>
<tr><td><a href="https://github.com/FireEmblemUniverse/fireemblem8u"><img src="https://upload.wikimedia.org/wikipedia/en/1/1e/Fire_Emblem_The_Sacred_Stones.JPG" width="160" alt="FireEmblemUniverse/fireemblem8u"></a></td><td><a href="https://github.com/FireEmblemUniverse/fireemblem8u"><b>fireemblem8u</b></a><br><sub>FireEmblemUniverse</sub></td><td>《聖火降魔錄 聖魔之光石》（美版 GBA）的匹配反組譯。需要自備 ROM。</td></tr>
<tr><td><a href="https://github.com/jiangzhengwenjz/katam"><img src="https://upload.wikimedia.org/wikipedia/en/0/0b/Kirby_%26_the_Amazing_Mirror.jpg" width="160" alt="jiangzhengwenjz/katam"></a></td><td><a href="https://github.com/jiangzhengwenjz/katam"><b>katam</b></a><br><sub>jiangzhengwenjz</sub></td><td>星之卡比 鏡之大迷宮，反編譯為 C</td></tr>
<tr><td><a href="https://github.com/SAT-R/sa3"><img src="https://opengraph.githubassets.com/04a7ad56b46d58e3f1461ea3dd8693293ee4f6390b18767a4d84d13fdc417270/SAT-R/sa3" width="160" alt="SAT-R/sa3"></a></td><td><a href="https://github.com/SAT-R/sa3"><b>sa3</b></a><br><sub>SAT-R</sub></td><td>把 GBA 上的《索尼克衝刺 3》逆向成可編譯的 C 程式碼，能逐位元組還原出原版歐洲 ROM。</td></tr>
<tr><td>—</td><td><a href="https://github.com/SlickAmogus/GTAAdvanceRecomp"><b>GTAAdvanceRecomp</b></a><br><sub>SlickAmogus</sub></td><td>用gbarecomp把閉源GBA遊戲《俠盜獵車手Advance》靜態重編譯到PC，帶現代控制。需要自備ROM和BIOS。</td></tr>
<tr><td><a href="https://github.com/dexedrne/txra-decomp"><img src="https://opengraph.githubassets.com/1/dexedrne/txra-decomp" width="160" alt="dexedrne/txra-decomp"></a></td><td><a href="https://github.com/dexedrne/txra-decomp"><b>txra-decomp</b></a><br><sub>dexedrne</sub></td><td>對 GBA 賽車遊戲《東京極限賽 Advance》的完整匹配反編譯，還附帶原生 PC 重編譯器。需要自己的 ROM。</td></tr>
<tr><td>—</td><td><a href="https://github.com/wishofalifetime/re2gba-decomp"><b>re2gba-decomp</b></a><br><sub>wishofalifetime</sub></td><td>把閉源的 GBA 版《惡靈古堡 2》還原成能對上原版位元組的原始碼。</td></tr>
</table>

#### 資源擷取與工具

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/JRickey/gba-recomp"><img src="https://opengraph.githubassets.com/a6e352b31e5b7d48951e9ab98bc83c43c868913e9c4def1d606aabdf2959054b/JRickey/gba-recomp" width="160" alt="JRickey/gba-recomp"></a></td><td><a href="https://github.com/JRickey/gba-recomp"><b>gba-recomp</b></a><br><sub>JRickey</sub></td><td>把 Game Boy Advance 遊戲卡帶轉成能在現代電腦上直接運行的原生程式的免費工具包。</td></tr>
</table>

### Nintendo 64

#### 薩爾達傳說：時之笛（N64）

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/HarbourMasters/Shipwright"><img src="https://upload.wikimedia.org/wikipedia/en/5/57/The_Legend_of_Zelda_Ocarina_of_Time.jpg" width="160" alt="HarbourMasters/Shipwright"></a></td><td><a href="https://github.com/HarbourMasters/Shipwright"><b>Shipwright</b></a><br><sub>HarbourMasters</sub></td><td>在 PC 上原生執行薩爾達傳說 時之笛（ROM 需自備）</td></tr>
<tr><td><a href="https://github.com/zeldaret/oot"><img src="https://github.com/user-attachments/assets/70b4a529-9a5e-4b9c-ac45-48f9f2183eed" width="160" alt="zeldaret/oot"></a></td><td><a href="https://github.com/zeldaret/oot"><b>oot</b></a><br><sub>zeldaret</sub></td><td>薩爾達傳說 時之笛完整反編譯為 C（不含 ROM）</td></tr>
</table>

#### 反編譯 / 重編譯

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/n64decomp/sm64"><img src="https://upload.wikimedia.org/wikipedia/en/e/e9/Super_Mario_64.png" width="160" alt="n64decomp/sm64"></a></td><td><a href="https://github.com/n64decomp/sm64"><b>sm64</b></a><br><sub>n64decomp</sub></td><td>可建置的超級瑪利歐 64 C 原始碼（不含 ROM）</td></tr>
<tr><td><a href="https://github.com/N64Recomp/N64Recomp"><img src="https://opengraph.githubassets.com/1/N64Recomp/N64Recomp" width="160" alt="N64Recomp/N64Recomp"></a></td><td><a href="https://github.com/N64Recomp/N64Recomp"><b>N64Recomp</b></a><br><sub>N64Recomp</sub></td><td>把 N64 遊戲直接重新編譯成原生程式碼</td></tr>
<tr><td><a href="https://github.com/HarbourMasters/Starship"><img src="https://upload.wikimedia.org/wikipedia/en/6/63/StarFox64_N64_Game_Box.jpg" width="160" alt="HarbourMasters/Starship"></a></td><td><a href="https://github.com/HarbourMasters/Starship"><b>Starship</b></a><br><sub>HarbourMasters</sub></td><td>在 PC 上原生執行星際火狐 64（ROM 需自備）</td></tr>
<tr><td><a href="https://github.com/zeldaret/mm"><img src="https://user-images.githubusercontent.com/12245827/191111633-e72abfd3-b53c-4d13-82d1-44e6718f1fb0.png" width="160" alt="zeldaret/mm"></a></td><td><a href="https://github.com/zeldaret/mm"><b>mm</b></a><br><sub>zeldaret</sub></td><td>薩爾達傳說 穆修拉的假面，反編譯為 C</td></tr>
<tr><td><a href="https://github.com/pmret/papermario"><img src="https://upload.wikimedia.org/wikipedia/en/6/61/Papermario.jpg" width="160" alt="pmret/papermario"></a></td><td><a href="https://github.com/pmret/papermario"><b>papermario</b></a><br><sub>pmret</sub></td><td>紙片瑪利歐（N64），反編譯為 C</td></tr>
<tr><td><a href="https://github.com/n64decomp/mk64"><img src="https://upload.wikimedia.org/wikipedia/en/a/a1/Mario_Kart_64.jpg" width="160" alt="n64decomp/mk64"></a></td><td><a href="https://github.com/n64decomp/mk64"><b>mk64</b></a><br><sub>n64decomp</sub></td><td>瑪利歐賽車 64，反編譯為 C</td></tr>
<tr><td><a href="https://github.com/n64decomp/perfect_dark"><img src="https://upload.wikimedia.org/wikipedia/en/3/32/Perfect_dark_box.jpg" width="160" alt="n64decomp/perfect_dark"></a></td><td><a href="https://github.com/n64decomp/perfect_dark"><b>perfect_dark</b></a><br><sub>n64decomp</sub></td><td>Perfect Dark（N64），反編譯為 C</td></tr>
<tr><td><a href="https://github.com/n64decomp/banjo-kazooie"><img src="https://upload.wikimedia.org/wikipedia/en/1/12/Banjo_Kazooie_Cover.png" width="160" alt="n64decomp/banjo-kazooie"></a></td><td><a href="https://github.com/n64decomp/banjo-kazooie"><b>banjo-kazooie</b></a><br><sub>n64decomp</sub></td><td>《班卓熊大冒險》的匹配反編譯，可用 C 程式碼重建原版 N64 ROM。GitHub 鏡像對應 GitLab 主倉。CC0-1.0。需要自備 ROM。</td></tr>
<tr><td><a href="https://github.com/DinosaurPlanetRecomp/dino-recomp"><img src="images/dino-recomp-card.png" width="160" alt="DinosaurPlanetRecomp/dino-recomp"></a></td><td><a href="https://github.com/DinosaurPlanetRecomp/dino-recomp"><b>dino-recomp</b></a><br><sub>DinosaurPlanetRecomp</sub></td><td>把 N64 原型遊戲 Dinosaur Planet 靜態重編譯成原生 PC 移植，帶圖形增強。</td></tr>
<tr><td><a href="https://github.com/Kirby64Ret/kirby64"><img src="https://upload.wikimedia.org/wikipedia/en/c/c1/Kirby64_box.jpg" width="160" alt="Kirby64Ret/kirby64"></a></td><td><a href="https://github.com/Kirby64Ret/kirby64"><b>kirby64</b></a><br><sub>Kirby64Ret</sub></td><td>《星之卡比64：水晶碎片》的進行中反編譯。需要自備 ROM。</td></tr>
<tr><td><a href="https://github.com/fliperama86/cvlod_recomp"><img src="https://upload.wikimedia.org/wikipedia/en/3/37/Castlevania_Legacy_of_Darkness.jpg" width="160" alt="fliperama86/cvlod_recomp"></a></td><td><a href="https://github.com/fliperama86/cvlod_recomp"><b>cvlod_recomp</b></a><br><sub>fliperama86</sub></td><td>用 N64Recomp 把任天堂 64 上的《惡魔城：暗夜之光》變成可以在電腦上直接執行的原生程式。需要自己準備 ROM。</td></tr>
<tr><td><a href="https://github.com/bryantmh/rush2recompiled"><img src="images/rush2recompiled-card.png" width="160" alt="bryantmh/rush2recompiled"></a></td><td><a href="https://github.com/bryantmh/rush2recompiled"><b>rush2recompiled</b></a><br><sub>bryantmh</sub></td><td>把 N64 上的 Rush 2 賽車遊戲靜態重編譯成原生 PC 版本，支援寬螢幕和高幀率。</td></tr>
<tr><td><a href="https://github.com/sholdee/conker-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/9/99/Conkersbfdbox.jpg" width="160" alt="sholdee/conker-decomp"></a></td><td><a href="https://github.com/sholdee/conker-decomp"><b>conker-decomp</b></a><br><sub>sholdee</sub></td><td>把閉源的任天堂 64 遊戲《Conker&#x27;s Bad Fur Day》美國版逐位元組匹配地反編譯成可編譯的原始碼。</td></tr>
<tr><td><a href="https://github.com/djsaunde/1080-decomp"><img src="images/1080-decomp-og.png" width="160" alt="djsaunde/1080-decomp"></a></td><td><a href="https://github.com/djsaunde/1080-decomp"><b>1080-decomp</b></a><br><sub>djsaunde</sub></td><td>對N64遊戲《1080°滑雪》做完整的匹配反編譯，用可讀的C/C++原始碼重新生成和原版完全一致的ROM。</td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/v-rally-decomp"><b>v-rally-decomp</b></a><br><sub>RetroReversing</sub></td><td>任天堂64遊戲《V-Rally 99歐洲版》的匹配反編譯專案，用AI輔助從ROM還原，並逐位元組驗證與原版一致。</td></tr>
</table>

<details>
<summary>查看此分類的所有專案 (+7)</summary>

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/RetroReversing/turok-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/8/86/Turok-dinosaur_hunter_n64_cover.png" width="160" alt="RetroReversing/turok-decomp"></a></td><td><a href="https://github.com/RetroReversing/turok-decomp"><b>turok-decomp</b></a><br><sub>RetroReversing</sub></td><td>任天堂64遊戲《恐龍獵人》（Turok: Dinosaur Hunter，歐洲版）的部分匹配反編譯，用AI輔助從ROM還原。需要你自己擁有的ROM。</td></tr>
<tr><td><a href="https://github.com/alemigav/re2-64-decomp"><img src="https://opengraph.githubassets.com/1/alemigav/re2-64-decomp" width="160" alt="alemigav/re2-64-decomp"></a></td><td><a href="https://github.com/alemigav/re2-64-decomp"><b>re2-64-decomp</b></a><br><sub>alemigav</sub></td><td>用 AI 工具（REA + Ghidra）拆解任天堂64版《惡靈古堡2》。有數千個反編譯函式和驗證套件，不含遊戲ROM。</td></tr>
<tr><td><a href="https://github.com/RetroReversing/penny-racers-decomp"><img src="images/penny-racers-decomp-og.png" width="160" alt="RetroReversing/penny-racers-decomp"></a></td><td><a href="https://github.com/RetroReversing/penny-racers-decomp"><b>penny-racers-decomp</b></a><br><sub>RetroReversing</sub></td><td>任天堂 64 遊戲《Penny Racers》的匹配反編譯公開進度，AI 助手只保留能逐位元組重建原版的 C 程式碼。</td></tr>
<tr><td><a href="https://github.com/RetroReversing/twine-n64-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/1/12/The_World_Is_Not_Enough_Coverart.png" width="160" alt="RetroReversing/twine-n64-decomp"></a></td><td><a href="https://github.com/RetroReversing/twine-n64-decomp"><b>twine-n64-decomp</b></a><br><sub>RetroReversing</sub></td><td>把閉源的任天堂64遊戲《007：擇日再戰》（TWINE）做匹配反編譯，已經把幾百個函數重寫成和原版位元組完全一樣的C程式碼。需要自備ROM。</td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/asteroids-hyper-64-decomp"><b>Asteroids Hyper 64 decompilation</b></a></td><td>把任天堂64遊戲《Asteroids Hyper 64》還原成能編譯出一模一樣機器碼的C程式碼。</td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/rugrats-in-paris-n64-decomp"><b>Rugrats in Paris N64 decomp</b></a></td><td>正在進行的任天堂64平台遊戲《Rugrats in Paris》反編譯專案。</td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/micromachines64turbo-n64-decomp"><b>Micro Machines 64 Turbo decomp</b></a></td><td>任天堂64賽車遊戲《Micro Machines 64 Turbo》的反編譯專案。</td></tr>
</table>

</details>


#### 重製 / 移植

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/Zelda64Recomp/Zelda64Recomp"><img src="https://raw.githubusercontent.com/Zelda64Recomp/Zelda64Recomp/dev/docs/deck_gyro_1.jpg" width="160" alt="Zelda64Recomp/Zelda64Recomp"></a></td><td><a href="https://github.com/Zelda64Recomp/Zelda64Recomp"><b>Zelda64Recomp</b></a><br><sub>Zelda64Recomp</sub></td><td>重新編譯到 PC 的薩爾達傳說 穆修拉的假面，支援現代操作（ROM 需自備）</td></tr>
<tr><td><a href="https://github.com/2ship2harkinian/2ship2harkinian"><img src="https://upload.wikimedia.org/wikipedia/en/6/60/The_Legend_of_Zelda_-_Majora%27s_Mask_Box_Art.jpg" width="160" alt="2ship2harkinian/2ship2harkinian"></a></td><td><a href="https://github.com/2ship2harkinian/2ship2harkinian"><b>2ship2harkinian</b></a><br><sub>2ship2harkinian</sub></td><td>在 PC 上原生執行薩爾達傳說 穆修拉的假面（ROM 需自備）</td></tr>
<tr><td><a href="https://github.com/ThatGuyMcd/DKR-R"><img src="https://upload.wikimedia.org/wikipedia/en/7/72/Diddy_Kong_Racing_Cover_Art.png" width="160" alt="DKR-R"></a></td><td><a href="https://github.com/ThatGuyMcd/DKR-R"><b>DKR-R</b></a></td><td>把原版N64的迪迪剛賽車靜態重編譯成支持線上多人的電腦遊戲。需要自己的ROM。</td></tr>
<tr><td><a href="https://github.com/HarvestMoon64Recomp/HarvestMoon64Recomp"><img src="https://opengraph.githubassets.com/86e2d9b8d8fe1518620b6dcb9ff3fdd3de17ad0557d3ff9640c41e53be2b8f25/HarvestMoon64Recomp/HarvestMoon64Recomp" width="160" alt="HarvestMoon64Recomp/HarvestMoon64Recomp"></a></td><td><a href="https://github.com/HarvestMoon64Recomp/HarvestMoon64Recomp"><b>HarvestMoon64Recomp</b></a><br><sub>HarvestMoon64Recomp</sub></td><td>用現代電腦玩《牧場物語64》：把原版 N64 遊戲靜態重編譯成原生程式，畫質更好，還能裝模組。</td></tr>
<tr><td><a href="https://github.com/TK22-26/JetForceGemini-Recomp"><img src="images/jfg-recomp-og.png" width="160" alt="TK22-26/JetForceGemini-Recomp"></a></td><td><a href="https://github.com/TK22-26/JetForceGemini-Recomp"><b>JetForceGemini-Recomp</b></a><br><sub>TK22-26</sub></td><td>把 1999 年的 N64 遊戲《雙子星英雄》的程式碼轉成能在 Windows 上原生執行的程式。需要自己的 ROM。</td></tr>
<tr><td><a href="https://github.com/n64hub/mario-party-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/c/cd/Marioparty1.jpg" width="160" alt="Mario Party: Recompiled"></a></td><td><a href="https://github.com/n64hub/mario-party-recomp"><b>Mario Party: Recompiled</b></a></td><td>把原版任天堂64的瑪利歐派對用靜態重編譯變成能在電腦和瀏覽器裡直接跑的遊戲。需要自己提供ROM。</td></tr>
<tr><td><a href="https://github.com/RetroPulse03/WinBackRecomp"><img src="https://opengraph.githubassets.com/1/RetroPulse03/WinBackRecomp" width="160" alt="RetroPulse03/WinBackRecomp"></a></td><td><a href="https://github.com/RetroPulse03/WinBackRecomp"><b>WinBackRecomp</b></a><br><sub>RetroPulse03</sub></td><td>N64遊戲《WinBack：秘密行動》的原生PC移植版，透過靜態重編譯實現。不含ROM。</td></tr>
</table>

#### 資源擷取與工具

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/ethteck/splat">預覽暫時無法顯示 · 查看原始專案</a></td><td><a href="https://github.com/ethteck/splat"><b>splat</b></a><br><sub>ethteck</sub></td><td>把 N64、PS1 二進位檔切分成可反編譯的專案</td></tr>
<tr><td><a href="https://github.com/NEstelami/ZAPD"><img src="https://raw.githubusercontent.com/NEstelami/ZAPD/master/docs/zapd_warning_example.png?raw=true" width="160" alt="NEstelami/ZAPD"></a></td><td><a href="https://github.com/NEstelami/ZAPD"><b>ZAPD</b></a><br><sub>NEstelami</sub></td><td>把 Zelda 64 的資源轉成可編輯的原始檔</td></tr>
</table>

### GameCube

#### 反編譯 / 重編譯

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/doldecomp/melee"><img src="https://upload.wikimedia.org/wikipedia/en/7/75/Super_Smash_Bros_Melee_box_art.png" width="160" alt="doldecomp/melee"></a></td><td><a href="https://github.com/doldecomp/melee"><b>melee</b></a><br><sub>doldecomp</sub></td><td>任天堂明星大亂鬥 DX，反編譯為 C</td></tr>
<tr><td><a href="https://github.com/zeldaret/tp"><img src="https://upload.wikimedia.org/wikipedia/en/0/0e/The_Legend_of_Zelda_Twilight_Princess_Game_Cover.jpg" width="160" alt="zeldaret/tp"></a></td><td><a href="https://github.com/zeldaret/tp"><b>tp</b></a><br><sub>zeldaret</sub></td><td>薩爾達傳說 曙光公主，反編譯為 C++</td></tr>
<tr><td><a href="https://github.com/zeldaret/tww"><img src="https://upload.wikimedia.org/wikipedia/en/7/79/The_Legend_of_Zelda_The_Wind_Waker.jpg" width="160" alt="zeldaret/tww"></a></td><td><a href="https://github.com/zeldaret/tww"><b>tww</b></a><br><sub>zeldaret</sub></td><td>薩爾達傳說 風之律動，反編譯為 C</td></tr>
<tr><td><a href="https://github.com/projectPiki/pikmin2"><img src="https://upload.wikimedia.org/wikipedia/en/3/38/Pikmin_2_Case.jpg" width="160" alt="projectPiki/pikmin2"></a></td><td><a href="https://github.com/projectPiki/pikmin2"><b>pikmin2</b></a><br><sub>projectPiki</sub></td><td>皮克敏 2，反編譯為 C++</td></tr>
<tr><td><a href="https://github.com/doldecomp/sms"><img src="https://upload.wikimedia.org/wikipedia/en/0/05/Super_Mario_Sunshine_Box_Art.png" width="160" alt="doldecomp/sms"></a></td><td><a href="https://github.com/doldecomp/sms"><b>sms</b></a><br><sub>doldecomp</sub></td><td>超級瑪利歐陽光，反編譯為 C++</td></tr>
<tr><td><a href="https://github.com/projectPiki/pikmin"><img src="https://upload.wikimedia.org/wikipedia/en/1/13/Pikmin_cover_art.jpg" width="160" alt="projectPiki/pikmin"></a></td><td><a href="https://github.com/projectPiki/pikmin"><b>pikmin</b></a><br><sub>projectPiki</sub></td><td>GameCube 原版《皮克敏》的匹配反編譯。CC0-1.0。</td></tr>
<tr><td><a href="https://github.com/doldecomp/ttyd"><img src="https://upload.wikimedia.org/wikipedia/en/1/18/Paper_Mario_The_Thousand-Year_Door_%28artwork%29.jpg" width="160" alt="doldecomp/ttyd"></a></td><td><a href="https://github.com/doldecomp/ttyd"><b>ttyd</b></a><br><sub>doldecomp</sub></td><td>《紙片瑪利歐 千年之門》（日版 G8MJ01）的進行中匹配反編譯。MIT。需要自備光碟。</td></tr>
<tr><td><a href="https://github.com/karamzov123/fzero-gx-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/6/66/F-Zero_GX_box_artwork.png" width="160" alt="karamzov123/fzero-gx-decomp"></a></td><td><a href="https://github.com/karamzov123/fzero-gx-decomp"><b>fzero-gx-decomp</b></a><br><sub>karamzov123</sub></td><td>GameCube 賽車《F-Zero GX》（美版）的匹配反編譯，能逐位元組還原原版二進位</td></tr>
<tr><td><a href="https://github.com/octavioCuatrochio/nfsu2-gcpc"><img src="https://opengraph.githubassets.com/1/octavioCuatrochio/nfsu2-gcpc" width="160" alt="octavioCuatrochio/nfsu2-gcpc"></a></td><td><a href="https://github.com/octavioCuatrochio/nfsu2-gcpc"><b>nfsu2-gcpc</b></a><br><sub>octavioCuatrochio</sub></td><td>對《極品飛車：地下狂飆2》進行函數級重寫，行為與原版 PC 遊戲一致，借助 GameCube 版的除錯符號獲得原始名稱和類型。透過代理 DLL 在原版遊戲內運行。</td></tr>
<tr><td><a href="https://github.com/dev-camo/shadow-decomp"><img src="images/shadow-decomp.png" width="160" alt="dev-camo/shadow-decomp"></a></td><td><a href="https://github.com/dev-camo/shadow-decomp"><b>shadow-decomp</b></a><br><sub>dev-camo</sub></td><td>對閉源的 GameCube 遊戲《刺蝟夏特》進行的匹配反編譯進行中專案。需要自己的遊戲副本。</td></tr>
<tr><td>—</td><td><a href="https://github.com/alydarus/stw-decomp"><b>Spartan: Total Warrior (GameCube)</b></a></td><td>把 2005 年 GameCube 遊戲《斯巴達：全面戰爭》的原始碼從零還原出來，編譯後機器碼和原版完全一致的匹配反編譯專案。</td></tr>
</table>

#### 重製 / 移植

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/Hero88go/melee-unlocked"><img src="images/melee-unlocked-card.png" width="160" alt="Hero88go/melee-unlocked"></a></td><td><a href="https://github.com/Hero88go/melee-unlocked"><b>melee-unlocked</b></a><br><sub>Hero88go</sub></td><td>把 Super Smash Bros. Melee 的反編譯源碼編譯成原生 Windows 版本，解鎖幀率並支援 Slippi 連線。</td></tr>
<tr><td><a href="https://github.com/Trick230/DualizeRecomp"><img src="https://upload.wikimedia.org/wikipedia/en/d/da/NiGHTS.jpg" width="160" alt="Trick230/DualizeRecomp"></a></td><td><a href="https://github.com/Trick230/DualizeRecomp"><b>DualizeRecomp</b></a><br><sub>Trick230</sub></td><td>把 Wii 遊戲《NiGHTS: Journey of Dreams》靜態重編譯成原生 PC 程式</td></tr>
<tr><td><a href="https://github.com/Producdevity/sms-linux-arm-port"><img src="https://upload.wikimedia.org/wikipedia/en/0/05/Super_Mario_Sunshine_Box_Art.png" width="160" alt="Producdevity/sms-linux-arm-port"></a></td><td><a href="https://github.com/Producdevity/sms-linux-arm-port"><b>sms-linux-arm-port</b></a><br><sub>Producdevity</sub></td><td>用公開的反編譯成果，在 Linux ARM 掌機（例如跑 PortMaster 的裝置）上原生玩 GameCube 的《超級瑪利歐陽光》，需要自己提供光碟映像。</td></tr>
<tr><td><a href="https://github.com/Odrannnn/MetroidPrime2Port"><img src="https://upload.wikimedia.org/wikipedia/en/6/6e/Echoesboxart_%28Large%29.jpg" width="160" alt="Odrannnn/MetroidPrime2Port"></a></td><td><a href="https://github.com/Odrannnn/MetroidPrime2Port"><b>MetroidPrime2Port</b></a><br><sub>Odrannnn</sub></td><td>從零基於反編譯重建的《銀河戰士Prime 2：回聲》原生多平台移植（原閉源GameCube遊戲），無需模擬器即可在PC、Linux、安卓等裝置上玩。</td></tr>
<tr><td><a href="https://github.com/Odrannnn/MetroidPrimePort"><img src="https://upload.wikimedia.org/wikipedia/en/b/ba/MetroidPrimebox.jpg" width="160" alt="Odrannnn/MetroidPrimePort"></a></td><td><a href="https://github.com/Odrannnn/MetroidPrimePort"><b>MetroidPrimePort</b></a><br><sub>Odrannnn</sub></td><td>基於匹配反編譯重建的《銀河戰士Prime》原生多平台移植（原閉源GameCube遊戲），無需模擬器，還能匯入重製版模型。</td></tr>
</table>

#### 資源擷取與工具

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/encounter/objdiff"><img src="https://raw.githubusercontent.com/encounter/objdiff/main/assets/screen-symbols.png" width="160" alt="encounter/objdiff"></a></td><td><a href="https://github.com/encounter/objdiff"><b>objdiff</b></a><br><sub>encounter</sub></td><td>一眼看出你反編譯的函式還差在哪裡</td></tr>
<tr><td><a href="https://github.com/encounter/decomp-toolkit"><img src="https://opengraph.githubassets.com/1/encounter/decomp-toolkit" width="160" alt="encounter/decomp-toolkit"></a></td><td><a href="https://github.com/encounter/decomp-toolkit"><b>decomp-toolkit</b></a><br><sub>encounter</sub></td><td>眾多 GameCube、Wii 反編譯專案背後的工具鏈</td></tr>
</table>

### Wii

#### 反編譯 / 重編譯

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/snailspeed3/mkw"><img src="https://upload.wikimedia.org/wikipedia/en/d/d6/Mario_Kart_Wii.png" width="160" alt="snailspeed3/mkw"></a></td><td><a href="https://github.com/snailspeed3/mkw"><b>mkw</b></a><br><sub>snailspeed3</sub></td><td>《瑪利歐賽車Wii》（PAL RMCP01）的進行中匹配反編譯。原倉庫為 riidefi/mkw。CC0-1.0。需要自備光碟。</td></tr>
<tr><td><a href="https://github.com/zeldaret/ss"><img src="https://upload.wikimedia.org/wikipedia/en/9/99/Legend_of_Zelda_Skyward_Sword_boxart.png" width="160" alt="zeldaret/ss"></a></td><td><a href="https://github.com/zeldaret/ss"><b>ss</b></a><br><sub>zeldaret</sub></td><td>薩爾達傳說 禦天之劍，反編譯為 C</td></tr>
<tr><td><a href="https://github.com/DarkRTA/rb3"><img src="https://upload.wikimedia.org/wikipedia/en/3/3b/Rock_Band_3_Game_Cover.jpg" width="160" alt="DarkRTA/rb3"></a></td><td><a href="https://github.com/DarkRTA/rb3"><b>rb3</b></a><br><sub>DarkRTA</sub></td><td>Rock Band 3（Wii），反編譯為 C++</td></tr>
<tr><td><a href="https://github.com/VoltTMC/SonicColorsRecomp"><img src="https://upload.wikimedia.org/wikipedia/en/4/45/Sonic_Colors_box_artwork.png" width="160" alt="VoltTMC/SonicColorsRecomp"></a></td><td><a href="https://github.com/VoltTMC/SonicColorsRecomp"><b>SonicColorsRecomp</b></a><br><sub>VoltTMC</sub></td><td>用靜態重編譯把閉源的 Wii 遊戲《音速小子：色彩》做成能在 PC 上原生執行的程式。</td></tr>
<tr><td><a href="https://github.com/Cenzo239/radiant-dawn-decomp"><img src="https://opengraph.githubassets.com/1/Cenzo239/radiant-dawn-decomp" width="160" alt="Cenzo239/radiant-dawn-decomp"></a></td><td><a href="https://github.com/Cenzo239/radiant-dawn-decomp"><b>radiant-dawn-decomp</b></a><br><sub>Cenzo239</sub></td><td>對閉源 Wii 遊戲《火焰之紋章：曉之女神》進行的匹配反編譯專案，目標是從零售 ROM 逐位元組還原原始原始碼。</td></tr>
<tr><td><a href="https://github.com/lemiur/shsm-decomp">預覽暫時無法顯示 · 查看原始專案</a></td><td><a href="https://github.com/lemiur/shsm-decomp"><b>shsm-decomp</b></a><br><sub>lemiur</sub></td><td>從零開始對 Wii 恐怖遊戲《寂靜嶺：破碎記憶》做匹配反編譯，讓原版編譯器編出完全一樣的程式碼。</td></tr>
<tr><td><a href="https://github.com/persecom/fe10-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/d/d4/Fire_Emblem_Radiant_Dawn_Box_Art.jpg" width="160" alt="persecom/fe10-decomp"></a></td><td><a href="https://github.com/persecom/fe10-decomp"><b>fe10-decomp</b></a><br><sub>persecom</sub></td><td>把閉源的 Wii 遊戲《火焰之紋章：曉之女神》還原成能對上原版位元組的原始碼，需要自己提供遊戲 dump。</td></tr>
</table>

#### 重製 / 移植

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/josiahg2502-glitch/BrawlRecompiled"><img src="https://upload.wikimedia.org/wikipedia/en/f/f3/SSBB_Cover.jpg" width="160" alt="josiahg2502-glitch/BrawlRecompiled"></a></td><td><a href="https://github.com/josiahg2502-glitch/BrawlRecompiled"><b>BrawlRecompiled</b></a><br><sub>josiahg2502-glitch</sub></td><td>把 2008 年 Wii 遊戲《大亂鬥 特別版》（Super Smash Bros. Brawl）的 PowerPC 程式碼靜態重編譯成原生 PC 程式，支援 4K、高幀率和模組。需要自己的光碟。</td></tr>
<tr><td><a href="https://github.com/RivierGrullon/kirby-epic-yarn-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/e/e3/Kirby%27s_Epic_Yarn_Title.png" width="160" alt="RivierGrullon/kirby-epic-yarn-recomp"></a></td><td><a href="https://github.com/RivierGrullon/kirby-epic-yarn-recomp"><b>kirby-epic-yarn-recomp</b></a><br><sub>RivierGrullon</sub></td><td>把Wii遊戲《毛線卡比》靜態重編譯成原生Linux程式的原型，使用Vulkan。自備光碟鏡像。</td></tr>
<tr><td><a href="https://github.com/arelkair/wiiparty-recomp"><img src="images/wiiparty-og.png" width="160" alt="arelkair/wiiparty-recomp"></a></td><td><a href="https://github.com/arelkair/wiiparty-recomp"><b>wiiparty-recomp</b></a><br><sub>arelkair</sub></td><td>把閉源的 Wii Party 遊戲透過提前翻譯程式碼，做成原生電腦程式，用自己的光碟就能在高解析度下玩桌遊和小遊戲。</td></tr>
<tr><td><a href="https://github.com/darkuni/resident-evil-darkside-chronicles-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/9/91/REDC_Cover.jpg" width="160" alt="darkuni/resident-evil-darkside-chronicles-recomp"></a></td><td><a href="https://github.com/darkuni/resident-evil-darkside-chronicles-recomp"><b>resident-evil-darkside-chronicles-recomp</b></a><br><sub>darkuni</sub></td><td>把閉源Wii遊戲《惡靈古堡：黑暗編年史》透過靜態重編譯做成原生Windows和Linux版。目前可玩，需自備光碟映像。</td></tr>
<tr><td><a href="https://github.com/frootloops-1/resortcompiled"><img src="https://upload.wikimedia.org/wikipedia/en/1/16/Wii_Sports_Resort_boxart.png" width="160" alt="frootloops-1/resortcompiled"></a></td><td><a href="https://github.com/frootloops-1/resortcompiled"><b>resortcompiled</b></a><br><sub>frootloops-1</sub></td><td>透過靜態重編譯把 Wii Sports Resort 做成電腦原生版（WiiCompiled + Aurora）。需要自備 PAL 光碟映像。</td></tr>
</table>

### NDS

#### 超級瑪利歐 64 DS

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/tangosdev/sm64ds-decomp"><img src="images/sm64ds-decomp-card.png" width="160" alt="tangosdev/sm64ds-decomp"></a></td><td><a href="https://github.com/tangosdev/sm64ds-decomp"><b>sm64ds-decomp</b></a><br><sub>tangosdev</sub></td><td>從零開始、逐位元組匹配的《超級瑪利歐64 DS》反編譯專案，把原版 DS 遊戲還原成可讀的 C/C++ 原始碼。</td></tr>
<tr><td><a href="https://github.com/tangosdev/sm64ds-pc-port"><img src="https://opengraph.githubassets.com/1/tangosdev/sm64ds-pc-port" width="160" alt="tangosdev/sm64ds-pc-port"></a></td><td><a href="https://github.com/tangosdev/sm64ds-pc-port"><b>sm64ds-pc-port</b></a><br><sub>tangosdev</sub></td><td>一個免費開源的《超級瑪利歐64 DS》原生Windows移植，基於匹配反編譯構建。需要你自己的歐版ROM。</td></tr>
</table>

#### 反編譯 / 重編譯

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/pret/pokeheartgold"><img src="https://upload.wikimedia.org/wikipedia/en/c/cb/PokemonHGSSBox.jpg" width="160" alt="pret/pokeheartgold"></a></td><td><a href="https://github.com/pret/pokeheartgold"><b>pokeheartgold</b></a><br><sub>pret</sub></td><td>寶可夢 心金/魂銀，反編譯為 C</td></tr>
<tr><td><a href="https://github.com/pret/pokeplatinum"><img src="https://github.com/user-attachments/assets/157f7c15-4684-48e9-aacb-eefefbcffcec" width="160" alt="pret/pokeplatinum"></a></td><td><a href="https://github.com/pret/pokeplatinum"><b>pokeplatinum</b></a><br><sub>pret</sub></td><td>寶可夢 白金的 C 原始碼</td></tr>
<tr><td><a href="https://github.com/pret/pokediamond"><img src="https://upload.wikimedia.org/wikipedia/en/2/2e/PokemonDiamondPearlBoxArt.jpg" width="160" alt="pret/pokediamond"></a></td><td><a href="https://github.com/pret/pokediamond"><b>pokediamond</b></a><br><sub>pret</sub></td><td>《寶可夢 鑽石／珍珠》（美版）的進行中匹配反編譯。需要自備 ROM。</td></tr>
<tr><td><a href="https://github.com/pret/pmd-sky"><img src="https://upload.wikimedia.org/wikipedia/en/6/63/Explorers_of_Sky_Cover_art.jpg" width="160" alt="pret/pmd-sky"></a></td><td><a href="https://github.com/pret/pmd-sky"><b>pmd-sky</b></a><br><sub>pret</sub></td><td>《寶可夢不可思議迷宮 空之探險隊》的進行中反組譯。需要自備 ROM。</td></tr>
<tr><td><a href="https://github.com/zeldaret/ph"><img src="https://upload.wikimedia.org/wikipedia/en/5/5e/The_Legend_of_Zelda_Phantom_Hourglass_Game_Cover.jpg" width="160" alt="zeldaret/ph"></a></td><td><a href="https://github.com/zeldaret/ph"><b>ph</b></a><br><sub>zeldaret</sub></td><td>薩爾達傳說 夢幻的砂時計，反編譯為 C</td></tr>
<tr><td><a href="https://github.com/fuddlesworth/pokebw2"><img src="https://upload.wikimedia.org/wikipedia/en/d/dd/Pokemon_White_2.png" width="160" alt="fuddlesworth/pokebw2"></a></td><td><a href="https://github.com/fuddlesworth/pokebw2"><b>pokebw2</b></a><br><sub>fuddlesworth</sub></td><td>反編譯閉源的任天堂 DS 遊戲《寶可夢 黑2 / 白2》，恢復原始碼以便更好理解和保存。</td></tr>
<tr><td><a href="https://github.com/zeldaret/st"><img src="https://upload.wikimedia.org/wikipedia/en/9/91/The_Legend_of_Zelda_Spirit_Tracks_box_art.jpg" width="160" alt="zeldaret/st"></a></td><td><a href="https://github.com/zeldaret/st"><b>st</b></a><br><sub>zeldaret</sub></td><td>任天堂 DS《薩爾達傳說 大地汽笛》的進行中反編譯。CC0-1.0。</td></tr>
<tr><td><a href="https://github.com/DQIX/dqix-decomp"><img src="images/dqix-decomp-og.png" width="160" alt="DQIX/dqix-decomp"></a></td><td><a href="https://github.com/DQIX/dqix-decomp"><b>dqix-decomp</b></a><br><sub>DQIX</sub></td><td>把任天堂 DS 遊戲《勇者鬥惡龍 IX》的機器碼逆向成 C++，目標是逐位元組還原出原來的 ROM。</td></tr>
<tr><td>—</td><td><a href="https://github.com/nextcode4u/jEnesisDS-Decomp-REA"><b>jEnesisDS-Decomp-REA</b></a><br><sub>nextcode4u</sub></td><td>一個免費開源的閉源jEnesisDS 0.7.4（任天堂DS上的Sega Genesis模擬器）靜態反編譯專案，使用REA和Ghidra完成，並包含逐位元組匹配的ROM重建。</td></tr>
<tr><td><a href="https://github.com/Pokemon-PC/pokeblack2-pc"><img src="https://upload.wikimedia.org/wikipedia/en/d/dd/Pokemon_White_2.png" width="160" alt="pokeblack2-pc"></a></td><td><a href="https://github.com/Pokemon-PC/pokeblack2-pc"><b>pokeblack2-pc</b></a></td><td>把閉源的 DS 遊戲《寶可夢 黑2》的反編譯結果靜態重編譯成原生 PC 版本。</td></tr>
<tr><td><a href="https://github.com/jwfeniello/Warioware-D.I.Y.-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/8/81/WarioWare_D.I.Y._box_art.png" width="160" alt="jwfeniello/Warioware-D.I.Y.-decomp"></a></td><td><a href="https://github.com/jwfeniello/Warioware-D.I.Y.-decomp"><b>Warioware-D.I.Y.-decomp</b></a><br><sub>jwfeniello</sub></td><td>任天堂 DS 遊戲《瓦里歐製造：自己做》的早期匹配反編譯，從美版 ROM 重建原始碼。</td></tr>
</table>

### 3DS

#### 反編譯 / 重編譯

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/zeldaret/oot3d"><img src="https://upload.wikimedia.org/wikipedia/en/3/30/The_Legend_of_Zelda_Ocarina_of_Time_3D_box_art.png" width="160" alt="zeldaret/oot3d"></a></td><td><a href="https://github.com/zeldaret/oot3d"><b>oot3d</b></a><br><sub>zeldaret</sub></td><td>《薩爾達傳說 時之笛 3D》（美版）的進行中反編譯。CC0-1.0。</td></tr>
<tr><td><a href="https://github.com/ShiromiyaG/Solstice"><img src="https://upload.wikimedia.org/wikipedia/en/f/f7/Pokemon_Ultra_Sun_and_Ultra_Moon_cover_art.jpg" width="160" alt="ShiromiyaG/Solstice"></a></td><td><a href="https://github.com/ShiromiyaG/Solstice"><b>Solstice</b></a><br><sub>ShiromiyaG</sub></td><td>對閉源3DS遊戲《寶可夢 究極之日/究極之月》進行匹配反編譯。提供C++原始碼，用原版armcc編譯器可還原成遊戲位元組。不含遊戲檔案。</td></tr>
</table>

#### 重製 / 移植

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/spacestate1/albw-native"><img src="https://upload.wikimedia.org/wikipedia/en/1/1b/The_Legend_of_Zelda_A_Link_Between_Worlds_NA_cover.jpg" width="160" alt="spacestate1/albw-native"></a></td><td><a href="https://github.com/spacestate1/albw-native"><b>albw-native</b></a><br><sub>spacestate1</sub></td><td>把任天堂 3DS 遊戲《薩爾達傳說：眾神的三角力量2》透過反編譯源碼變成能在 Linux、Windows 和 Android 上直接執行的程式。需要自己的解密遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/Okxmir/super-mario-3d-land-recompiled">預覽暫時無法顯示 · 查看原始專案</a></td><td><a href="https://github.com/Okxmir/super-mario-3d-land-recompiled"><b>super-mario-3d-land-recompiled</b></a><br><sub>Okxmir</sub></td><td>把 3DS 上的《超級瑪利歐3D樂園》遊戲程式碼翻譯成 Windows 和 Linux 能直接執行的程式，用自己的 ROM 就能在電腦上玩，不用模擬器。</td></tr>
<tr><td><a href="https://github.com/williamlavant7-dev/LM2-Recomp"><img src="https://assets.nintendo.com/image/upload/q_auto/f_auto/store/software/switch/70010000072954/00eac347ef3029bfe156b030be64c0274cd5dea1df4df57b12855c823ef7deb4" width="160" alt="williamlavant7-dev/LM2-Recomp"></a></td><td><a href="https://github.com/williamlavant7-dev/LM2-Recomp"><b>LM2-Recomp</b></a><br><sub>williamlavant7-dev</sub></td><td>用你自己合法擁有的遊戲檔案，透過靜態重編譯做出的路易吉洋館2 HD 的原生 PC 移植版。</td></tr>
<tr><td><a href="https://github.com/Okxmir/chibi-robo-zip-lash-recompiled"><img src="https://upload.wikimedia.org/wikipedia/en/7/70/ChibiRoboZipLash3DSboxart.png" width="160" alt="Okxmir/chibi-robo-zip-lash-recompiled"></a></td><td><a href="https://github.com/Okxmir/chibi-robo-zip-lash-recompiled"><b>chibi-robo-zip-lash-recompiled</b></a><br><sub>Okxmir</sub></td><td>把 3DS 遊戲《奇比機器人！拉鍊鞭》在 Windows 或 Linux 上原生執行，需要自己提供卡帶映像；程式碼事先翻譯成了原生程式。</td></tr>
<tr><td><a href="https://github.com/Recoi1/RE-DEX"><img src="https://upload.wikimedia.org/wikipedia/en/d/dc/Pokemon_X_and_Y_box_art.jpg" width="160" alt="Recoi1/RE-DEX"></a></td><td><a href="https://github.com/Recoi1/RE-DEX"><b>RE-DEX</b></a><br><sub>Recoi1</sub></td><td>把閉源的 3DS 版《寶可夢 X/Y》靜態重編譯成原生 PC 遊戲，並帶有 X 和 Y 玩家可以一起玩的共享線上世界。</td></tr>
</table>

#### 資源擷取與工具

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/3DSGuy/Project_CTR"><img src="https://opengraph.githubassets.com/1/3DSGuy/Project_CTR" width="160" alt="3DSGuy/Project_CTR"></a></td><td><a href="https://github.com/3DSGuy/Project_CTR"><b>Project_CTR</b></a><br><sub>3DSGuy</sub></td><td>建置與檢視 3DS 檔案格式（ctrtool / makerom）</td></tr>
</table>

### PS1

#### 反編譯 / 重編譯

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/Xeeynamo/sotn-decomp"><img src="https://github.com/user-attachments/assets/fff7ddb2-736f-4e7d-b0ee-3c1151649773" width="160" alt="Xeeynamo/sotn-decomp"></a></td><td><a href="https://github.com/Xeeynamo/sotn-decomp"><b>sotn-decomp</b></a><br><sub>Xeeynamo</sub></td><td>惡魔城：月下夜想曲，反編譯為 C</td></tr>
<tr><td><a href="https://github.com/shdecompilations/silent-hill-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/9/96/Silent_Hill_video_game_cover.png" width="160" alt="shdecompilations/silent-hill-decomp"></a></td><td><a href="https://github.com/shdecompilations/silent-hill-decomp"><b>silent-hill-decomp</b></a><br><sub>shdecompilations</sub></td><td>沉默之丘（PS1）反編譯進行中</td></tr>
<tr><td><a href="https://github.com/SlickAmogus/silent-hill-decomp"><img src="images/silent-hill-decomp-card.png" width="160" alt="SlickAmogus/silent-hill-decomp"></a></td><td><a href="https://github.com/SlickAmogus/silent-hill-decomp"><b>silent-hill-decomp</b></a><br><sub>SlickAmogus</sub></td><td>基於對原版《沉默之丘1》PS1 版本的反編譯，做成了可以在多平台玩的開源移植版。</td></tr>
<tr><td><a href="https://github.com/Legend-of-Dragoon-Modding/Severed-Chains"><img src="https://opengraph.githubassets.com/10bd7d8cef87660d7a82830694e937426745d56724ce5b1fe0ed98ad756d1dd2/Legend-of-Dragoon-Modding/Severed-Chains" width="160" alt="Legend-of-Dragoon-Modding/Severed-Chains"></a></td><td><a href="https://github.com/Legend-of-Dragoon-Modding/Severed-Chains"><b>Severed-Chains</b></a><br><sub>Legend-of-Dragoon-Modding</sub></td><td>經典 PS1 角色扮演遊戲《龍騎士傳說》被完整反編譯成可讀的 Java，可以在電腦上原生執行，還修了原版的 bug 並支援模組</td></tr>
<tr><td><a href="https://github.com/gage-marshall/psx-bios-decomp"><img src="https://raw.githubusercontent.com/gage-marshall/psx-bios-decomp/main/docs/demo.gif" width="160" alt="gage-marshall/psx-bios-decomp"></a></td><td><a href="https://github.com/gage-marshall/psx-bios-decomp"><b>psx-bios-decomp</b></a><br><sub>gage-marshall</sub></td><td>把所有版本的原版 PlayStation BIOS 從零反編譯並重寫，編譯出來的程式碼和原版二進位檔逐位元組完全一致。</td></tr>
<tr><td><a href="https://github.com/Tokatta007/OpenTM2"><img src="https://opengraph.githubassets.com/1/Tokatta007/OpenTM2" width="160" alt="Tokatta007/OpenTM2"></a></td><td><a href="https://github.com/Tokatta007/OpenTM2"><b>OpenTM2</b></a><br><sub>Tokatta007</sub></td><td>把 1996 年的 PlayStation 遊戲《Twisted Metal 2》重編譯成能在 Windows 上原生執行的免費 PC 版。</td></tr>
<tr><td><a href="https://github.com/TekRantGaming/muppet-racemania-recompiled"><img src="https://upload.wikimedia.org/wikipedia/en/3/3c/Muppet_RaceMania.jpg" width="160" alt="TekRantGaming/muppet-racemania-recompiled"></a></td><td><a href="https://github.com/TekRantGaming/muppet-racemania-recompiled"><b>muppet-racemania-recompiled</b></a><br><sub>TekRantGaming</sub></td><td>把閉源的《布偶賽車》（PlayStation）透過靜態重編譯做成了 PC 原生版。支援 16:9 和 60 幀。</td></tr>
<tr><td><a href="https://github.com/raulcorreia7/bof3-decomp"><img src="images/bof3-decomp.png" width="160" alt="raulcorreia7/bof3-decomp"></a></td><td><a href="https://github.com/raulcorreia7/bof3-decomp"><b>bof3-decomp</b></a><br><sub>raulcorreia7</sub></td><td>對閉源的 PlayStation 遊戲《龍戰士 III》（美版）進行的匹配反編譯。</td></tr>
<tr><td><a href="https://github.com/cdlewis/snowboardkidsplus-decomp">預覽暫時無法顯示 · 查看原始專案</a></td><td><a href="https://github.com/cdlewis/snowboardkidsplus-decomp"><b>snowboardkidsplus-decomp</b></a><br><sub>cdlewis</sub></td><td>對閉源的 PlayStation 遊戲《滑雪板小子 Plus》進行的匹配反編譯。</td></tr>
<tr><td>—</td><td><a href="https://github.com/lunavyqo/persona-decomp"><b>Revelations: Persona decomp</b></a></td><td>從零開始、嚴格潔淨室的專案，把 PS1 遊戲《女神異聞錄》逐位元組還原成能對上原版的 C 原始碼。</td></tr>
<tr><td><a href="https://github.com/TheSaltsmith69/chronocross_decomp"><img src="https://upload.wikimedia.org/wikipedia/en/9/9a/Chronocrossbox.jpg" width="160" alt="TheSaltsmith69/chronocross_decomp"></a></td><td><a href="https://github.com/TheSaltsmith69/chronocross_decomp"><b>chronocross_decomp</b></a><br><sub>TheSaltsmith69</sub></td><td>正在進行的、對閉源PS1遊戲《時空之輪》（美版）做位元組級匹配反編譯。目前主程式已經能重建成完全一樣的檔案。需要自備光碟。</td></tr>
<tr><td><a href="https://github.com/jamescoward/ff8-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/5/5d/Final_Fantasy_8_ntsc-front.jpg" width="160" alt="jamescoward/ff8-decomp"></a></td><td><a href="https://github.com/jamescoward/ff8-decomp"><b>ff8-decomp</b></a><br><sub>jamescoward</sub></td><td>從零重寫經典 PS1 遊戲《最終幻想 VIII》程式碼的開源專案，正在進行反編譯，方便重建和研究。</td></tr>
</table>

#### 重製 / 移植

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/AndrewAltimit/legend-of-legaia-re"><img src="https://upload.wikimedia.org/wikipedia/en/3/3f/Legend_of_Legaia_cover.jpg" width="160" alt="AndrewAltimit/legend-of-legaia-re"></a></td><td><a href="https://github.com/AndrewAltimit/legend-of-legaia-re"><b>legend-of-legaia-re</b></a><br><sub>AndrewAltimit</sub></td><td>用 Rust 從零重寫 1999 年閉源 PS1 遊戲《雷蓋亞傳說》（Legend of Legaia），基於 Ghidra 逆向出的格式和邏輯文件。需要自備光碟映像。</td></tr>
<tr><td><a href="https://github.com/sal063/AC3-decomp"><img src="https://opengraph.githubassets.com/1/sal063/AC3-decomp" width="160" alt="sal063/AC3-decomp"></a></td><td><a href="https://github.com/sal063/AC3-decomp"><b>AC3-decomp</b></a><br><sub>sal063</sub></td><td>用 C++ 和 Vulkan 從零重寫的《皇牌空戰 3：電圈》原生 Windows 版，可以更高解析度玩原版光碟。</td></tr>
<tr><td><a href="https://github.com/carlhako/puchicarat-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/b/b1/Puchi_Carat.jpg" width="160" alt="carlhako/puchicarat-recomp"></a></td><td><a href="https://github.com/carlhako/puchicarat-recomp"><b>puchicarat-recomp</b></a><br><sub>carlhako</sub></td><td>把閉源PSX益智遊戲《Puchi Carat》透過靜態重編譯做成原生Linux版。包含MIPS轉C重編譯器和PSX硬體執行環境。不含遊戲資料。</td></tr>
<tr><td><a href="https://github.com/aitorcachero/breath4-recomp"><img src="https://opengraph.githubassets.com/1/aitorcachero/breath4-recomp" width="160" alt="aitorcachero/breath4-recomp"></a></td><td><a href="https://github.com/aitorcachero/breath4-recomp"><b>breath4-recomp</b></a><br><sub>aitorcachero</sub></td><td>把原版 PlayStation 1 的《最終幻想外傳 龍之氣息 IV》變成可以直接在電腦上跑的程式，不用模擬器。需要自備遊戲盤。</td></tr>
</table>

### PS2

#### 女神異聞錄 3 FES

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/C-GBL/P3FES-Decompilation">預覽暫時無法顯示 · 查看原始專案</a></td><td><a href="https://github.com/C-GBL/P3FES-Decompilation"><b>P3FES-Decompilation</b></a><br><sub>C-GBL</sub></td><td>把閉源的《女神異聞錄3 FES》（PS2）透過靜態重編譯成 C++，做成能在 Windows 上原生執行的版本。需要自己帶遊戲。</td></tr>
<tr><td>—</td><td><a href="https://github.com/Megami-Decomps/p3fes-decomp"><b>p3fes-decomp</b></a><br><sub>Megami-Decomps</sub></td><td>《女神異聞錄3 FES》PS2 版的匹配反編譯，把遊戲的 C 原始碼恢復到與零售版執行檔一致。</td></tr>
</table>

#### 反編譯 / 重編譯

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/ran-j/PS2Recomp"><img src="https://opengraph.githubassets.com/1/ran-j/PS2Recomp" width="160" alt="ran-j/PS2Recomp"></a></td><td><a href="https://github.com/ran-j/PS2Recomp"><b>PS2Recomp</b></a><br><sub>ran-j</sub></td><td>把 PS2 遊戲重新編譯成原生 PC 程式</td></tr>
<tr><td><a href="https://github.com/open-goal/jak-project"><img src="https://raw.githubusercontent.com/open-goal/jak-project/master/docs/img/promosmall1.png" width="160" alt="open-goal/jak-project"></a></td><td><a href="https://github.com/open-goal/jak-project"><b>jak-project</b></a><br><sub>open-goal</sub></td><td>在 PC 上原生執行 Jak and Daxter（光碟需自備）</td></tr>
<tr><td><a href="https://github.com/batinium/gta-stories-recompiled"><img src="https://raw.githubusercontent.com/batinium/gta-stories-recompiled/main/docs/media/hero_portland_sunset.jpg" width="160" alt="batinium/gta-stories-recompiled"></a></td><td><a href="https://github.com/batinium/gta-stories-recompiled"><b>gta-stories-recompiled</b></a><br><sub>batinium</sub></td><td>把閉源的PS2遊戲《GTA自由城故事》和《罪惡都市故事》靜態重編譯到PC和安卓，並把兩個城市連成一個世界，還帶模組載入器。需要自備光碟。</td></tr>
<tr><td><a href="https://github.com/Destinity13/TimeSplitters-2-Native-Recomp-Windows-Linux-SteamDeck"><img src="images/ts2-ps2-recomp-og.png" width="160" alt="Destinity13/TimeSplitters-2-Native-Recomp-Windows-Linux-SteamDeck"></a></td><td><a href="https://github.com/Destinity13/TimeSplitters-2-Native-Recomp-Windows-Linux-SteamDeck"><b>TimeSplitters-2-Native-Recomp-Windows-Linux-SteamDeck</b></a><br><sub>Destinity13</sub></td><td>把原版 PlayStation 2《時空分裂者2》變成能在 Linux 和 Steam Deck 上以 60 幀、真正寬螢幕執行的原生遊戲，用你自己的光碟。</td></tr>
<tr><td><a href="https://github.com/Yaz-Myst/ZOE-Recompiled"><img src="https://upload.wikimedia.org/wikipedia/en/8/8b/Zone_of_the_Enders_Cover.jpg" width="160" alt="Yaz-Myst/ZOE-Recompiled"></a></td><td><a href="https://github.com/Yaz-Myst/ZOE-Recompiled"><b>ZOE-Recompiled</b></a><br><sub>Yaz-Myst</sub></td><td>把閉源的《終極地帶》（PS2）透過靜態重編譯做成能在 Windows 上原生跑的版本。需要自己帶原版光碟。</td></tr>
<tr><td><a href="https://github.com/OpenRAC/rac1-decomp"><img src="https://opengraph.githubassets.com/1/OpenRAC/rac1-decomp" width="160" alt="OpenRAC/rac1-decomp"></a></td><td><a href="https://github.com/OpenRAC/rac1-decomp"><b>rac1-decomp</b></a><br><sub>OpenRAC</sub></td><td>PS2原版《瑞奇與叮噹》的匹配反編譯：能逐位元組重建原版執行檔的C/C++原始碼。</td></tr>
<tr><td><a href="https://github.com/TheRealestNwah/sotc-decomp"><img src="images/sotc-decomp-card.png" width="160" alt="TheRealestNwah/sotc-decomp"></a></td><td><a href="https://github.com/TheRealestNwah/sotc-decomp"><b>sotc-decomp</b></a><br><sub>TheRealestNwah</sub></td><td>《汪達與巨像》（PS2）的匹配反編譯專案，目標是還原原版遊戲程式碼，最終做成原生 PC 移植。</td></tr>
<tr><td><a href="https://github.com/OpenRAC/rac2-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/a/a4/Ratchet_and_clank_gc_image.jpg" width="160" alt="OpenRAC/rac2-decomp"></a></td><td><a href="https://github.com/OpenRAC/rac2-decomp"><b>rac2-decomp</b></a><br><sub>OpenRAC</sub></td><td>針對閉源 PlayStation 2 遊戲《Ratchet &amp; Clank: Going Commando》（USA v1.01）的位元組級精確重建工具和匹配反編譯研究。不含遊戲資源。</td></tr>
<tr><td><a href="https://github.com/KushagraSingh78/MotorStormAEPS2Recomp"><img src="https://upload.wikimedia.org/wikipedia/en/f/f7/MotorStorm_Arctic_Edge.jpg" width="160" alt="KushagraSingh78/MotorStormAEPS2Recomp"></a></td><td><a href="https://github.com/KushagraSingh78/MotorStormAEPS2Recomp"><b>MotorStormAEPS2Recomp</b></a><br><sub>KushagraSingh78</sub></td><td>把 PS2 版《摩托風暴：極地邊緣》靜態重編譯成原生 Windows 程式，支援現代圖形和更高幀率。</td></tr>
<tr><td><a href="https://github.com/TekRantGaming/cartoon-network-racing-recompiled"><img src="https://raw.githubusercontent.com/TekRantGaming/cartoon-network-racing-recompiled/main/docs/images/header.jpg" width="160" alt="TekRantGaming/cartoon-network-racing-recompiled"></a></td><td><a href="https://github.com/TekRantGaming/cartoon-network-racing-recompiled"><b>cartoon-network-racing-recompiled</b></a><br><sub>TekRantGaming</sub></td><td>把閉源的《卡通頻道賽車》（PS2）透過靜態重編譯做成了 PC 原生版。支援寬螢幕和高幀率。需要自己帶光碟。</td></tr>
<tr><td>—</td><td><a href="https://github.com/willzmkv/gta-vcs-recomp"><b>gta-vcs-recomp</b></a><br><sub>willzmkv</sub></td><td>《俠盜獵車手：罪惡城故事》（原PS2遊戲）的增強版原生PC移植。在靜態重編譯基礎上增加了更好的城市細節、模組支援和更好的啟動器。需要自己的光碟。</td></tr>
<tr><td><a href="https://github.com/OpenRAC/rac5-sm-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/4/44/Size_Matters.jpg" width="160" alt="OpenRAC/rac5-sm-decomp"></a></td><td><a href="https://github.com/OpenRAC/rac5-sm-decomp"><b>rac5-sm-decomp</b></a><br><sub>OpenRAC</sub></td><td>對 PS2 遊戲《瑞奇與叮噹：大小戰爭》進行匹配式反編譯，目標是還原出能編譯出原始二進位的可讀 C 程式碼。</td></tr>
<tr><td><a href="https://github.com/Megami-Decomps/smt3-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/7/7c/Shin_Megami_Tensei_Nocturne_NA_cover.png" width="160" alt="Megami-Decomps/smt3-decomp"></a></td><td><a href="https://github.com/Megami-Decomps/smt3-decomp"><b>smt3-decomp</b></a><br><sub>Megami-Decomps</sub></td><td>對 PS2 RPG《真·女神轉生 III：夜曲》進行匹配式反編譯，還原出接近原始的 C 程式碼。</td></tr>
<tr><td><a href="https://github.com/WeAreTommyBruh/Legaia2-Decomp"><img src="https://raw.githubusercontent.com/WeAreTommyBruh/Legaia2-Decomp/main/logo.png" width="160" alt="WeAreTommyBruh/Legaia2-Decomp"></a></td><td><a href="https://github.com/WeAreTommyBruh/Legaia2-Decomp"><b>Legaia2-Decomp</b></a><br><sub>WeAreTommyBruh</sub></td><td>把閉源的 PlayStation 2 遊戲《Legaia 2: Duel Saga》反編譯成可讀的 C 程式碼，目標是位元組級一致地重建原版可執行檔。</td></tr>
<tr><td><a href="https://github.com/verdite-project/sta-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/0/01/Shadow_Tower_Abyss.jpg" width="160" alt="verdite-project/sta-decomp"></a></td><td><a href="https://github.com/verdite-project/sta-decomp"><b>sta-decomp</b></a><br><sub>verdite-project</sub></td><td>把閉源的 PS2 遊戲《Shadow Tower Abyss》（FromSoftware，2003）做匹配反編譯，覆蓋部分能逐位元組還原成原版 ROM。</td></tr>
</table>

<details>
<summary>查看此分類的所有專案 (+5)</summary>

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/andrewnakas/thug-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/9/98/Tony_Hawk%27s_Underground_PlayStation2_box_art_cover.jpg" width="160" alt="andrewnakas/thug-decomp"></a></td><td><a href="https://github.com/andrewnakas/thug-decomp"><b>thug-decomp</b></a><br><sub>andrewnakas</sub></td><td>PlayStation 2遊戲《東尼·霍克地下世界》的匹配反編譯。把原始C++源碼逐函數還原，編譯後和零售版光碟位元組完全一致。</td></tr>
<tr><td><a href="https://github.com/zanettevini/ProtectorOfEarth-Recomp"><img src="images/protector-title.png" width="160" alt="zanettevini/ProtectorOfEarth-Recomp"></a></td><td><a href="https://github.com/zanettevini/ProtectorOfEarth-Recomp"><b>ProtectorOfEarth-Recomp</b></a><br><sub>zanettevini</sub></td><td>用靜態重編譯把閉源的 PS2 遊戲《Ben 10：地球保衛者》做成能在 PC 上原生執行的程式。</td></tr>
<tr><td><a href="https://github.com/Megami-Decomps/raidou-decomp"><img src="https://opengraph.githubassets.com/1/Megami-Decomps/raidou-decomp" width="160" alt="Megami-Decomps/raidou-decomp"></a></td><td><a href="https://github.com/Megami-Decomps/raidou-decomp"><b>raidou-decomp</b></a><br><sub>Megami-Decomps</sub></td><td>把《真·女神轉生 惡魔召喚師 曉月》1和2（PS2）的閉源程式從零還原成能編譯出一模一樣原版執行檔的 C 程式碼。</td></tr>
<tr><td><a href="https://github.com/gekoii/grandia_xtreme"><img src="images/grandia-xtreme-og.png" width="160" alt="gekoii/grandia_xtreme"></a></td><td><a href="https://github.com/gekoii/grandia_xtreme"><b>grandia_xtreme</b></a><br><sub>gekoii</sub></td><td>從零反編譯了閉源的 PS2 遊戲《Grandia Xtreme》，大部分程式碼還原成 C，還能在 Windows 上原生執行。自己準備光碟。</td></tr>
<tr><td><a href="https://github.com/ManoloEightBits/whirl-tour-ps2-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/a/ad/Whirl_Tour.jpg" width="160" alt="ManoloEightBits/whirl-tour-ps2-decomp"></a></td><td><a href="https://github.com/ManoloEightBits/whirl-tour-ps2-decomp"><b>whirl-tour-ps2-decomp</b></a><br><sub>ManoloEightBits</sub></td><td>把 PS2 遊戲《Whirl Tour》的二進位從零還原成可讀 C++ 原始碼的早期愛好者專案。需要自備遊戲光碟，倉庫裡沒有遊戲檔案。</td></tr>
</table>

</details>


#### 重製 / 移植

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/gothamor/gta-vcs-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/3/3e/GTA_Vice_City_Stories_PSP_boxart.jpg" width="160" alt="gothamor/gta-vcs-recomp"></a></td><td><a href="https://github.com/gothamor/gta-vcs-recomp"><b>gta-vcs-recomp</b></a><br><sub>gothamor</sub></td><td>把原版 PS2 遊戲《GTA：罪惡都市傳奇》的可執行檔重編譯成原生 Windows 和 Linux 程式。需要自己提供光碟映像。</td></tr>
<tr><td><a href="https://github.com/AsobiCodes/rac-rs"><img src="https://upload.wikimedia.org/wikipedia/en/b/b6/RaCbox.jpg" width="160" alt="AsobiCodes/rac-rs"></a></td><td><a href="https://github.com/AsobiCodes/rac-rs"><b>rac-rs</b></a><br><sub>AsobiCodes</sub></td><td>把 2002 年的 PS2 遊戲《Ratchet &amp; Clank》（拉切特與克拉克）靜態重編譯成原生 PC 程式，無需模擬器即可運行。需要自己的光碟。</td></tr>
<tr><td><a href="https://github.com/thiagordsfx/urban-reign-recomp"><img src="images/urban-reign-recomp-card.png" width="160" alt="thiagordsfx/urban-reign-recomp"></a></td><td><a href="https://github.com/thiagordsfx/urban-reign-recomp"><b>urban-reign-recomp</b></a><br><sub>thiagordsfx</sub></td><td>把 PS2 格鬥遊戲《都市統治》透過靜態重編譯做成原生 PC 移植版，支援 60 幀、高解析度和 HD 貼圖。</td></tr>
<tr><td><a href="https://github.com/ptfpinho23/rule-of-rose-recomp"><img src="https://opengraph.githubassets.com/1/ptfpinho23/rule-of-rose-recomp" width="160" alt="ptfpinho23/rule-of-rose-recomp"></a></td><td><a href="https://github.com/ptfpinho23/rule-of-rose-recomp"><b>rule-of-rose-recomp</b></a><br><sub>ptfpinho23</sub></td><td>把 PS2 邪典生存恐怖遊戲《薔薇守則》的原始二進位靜態重編譯成原生 PC 版的免費開源專案。</td></tr>
<tr><td><a href="https://github.com/TheBozos/VP2S_Recomp"><img src="images/vp2s-recomp.png" width="160" alt="TheBozos/VP2S_Recomp"></a></td><td><a href="https://github.com/TheBozos/VP2S_Recomp"><b>VP2S_Recomp</b></a><br><sub>TheBozos</sub></td><td>把閉源的 PlayStation 2 遊戲《女神側寫 2：希爾梅莉婭》透過靜態重編譯做成原生 PC 移植。需要自己的光碟，倉庫不含遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/Mikompilation/MioPan"><img src="https://upload.wikimedia.org/wikipedia/en/a/af/Fatal_Frame_II_-_Crimson_Butterfly.jpg" width="160" alt="Mikompilation/MioPan"></a></td><td><a href="https://github.com/Mikompilation/MioPan"><b>MioPan</b></a><br><sub>Mikompilation</sub></td><td>正在進行的《零：紅蝶》（PS2）原生電腦移植，用 AI 輔助從原型逐函式重建程式碼。需要自己的歐版光碟。</td></tr>
<tr><td><a href="https://github.com/Mikompilation/ReiPan"><img src="https://upload.wikimedia.org/wikipedia/en/d/de/FatalFrame3Box.jpg" width="160" alt="Mikompilation/ReiPan"></a></td><td><a href="https://github.com/Mikompilation/ReiPan"><b>ReiPan</b></a><br><sub>Mikompilation</sub></td><td>用 AI 輔助從零重寫的《零：紅蝶》（PS2，歐美名 Fatal Frame III）電腦移植版。需要自己的歐版光碟。</td></tr>
<tr><td><a href="https://github.com/Renzo-MGRR/Tenkaichi3Decomp"><img src="https://upload.wikimedia.org/wikipedia/en/d/df/DBZ_Budokai_Tenkaichi_3_Cover.jpg" width="160" alt="Renzo-MGRR/Tenkaichi3Decomp"></a></td><td><a href="https://github.com/Renzo-MGRR/Tenkaichi3Decomp"><b>Tenkaichi3Decomp</b></a><br><sub>Renzo-MGRR</sub></td><td>基於已有的反編譯成果，把閉源的《龍珠 Z 武道會 3》移植到了 PS3。</td></tr>
<tr><td><a href="https://github.com/TheBozos/ChampionsOfNorrath_Recomp"><img src="https://upload.wikimedia.org/wikipedia/en/e/e1/Champions_of_Norrath_Coverart.png" width="160" alt="TheBozos/ChampionsOfNorrath_Recomp"></a></td><td><a href="https://github.com/TheBozos/ChampionsOfNorrath_Recomp"><b>ChampionsOfNorrath_Recomp</b></a><br><sub>TheBozos</sub></td><td>把 PS2 動作 RPG《諾拉斯的勇士》靜態重編譯成可在 PC 上原生執行的程式碼（需要自備光碟）。</td></tr>
<tr><td><a href="https://github.com/dea7hsmiless/Sakura-Wars-So-Long-My-Love-Rebloom"><img src="https://upload.wikimedia.org/wikipedia/en/3/33/Sakura_Wars-_So_Long%2C_My_Love_-_Cover.jpg" width="160" alt="dea7hsmiless/Sakura-Wars-So-Long-My-Love-Rebloom"></a></td><td><a href="https://github.com/dea7hsmiless/Sakura-Wars-So-Long-My-Love-Rebloom"><b>Sakura-Wars-So-Long-My-Love-Rebloom</b></a><br><sub>dea7hsmiless</sub></td><td>把閉源的 PS2 版《櫻花大戰：再見吾愛》靜態重編譯成可以在 Windows、Linux、Android 和 iOS 上原生執行的程式。</td></tr>
<tr><td><a href="https://github.com/ADHD-TISM/Dave-Mirra-2-Recomp"><img src="https://upload.wikimedia.org/wikipedia/en/8/8d/Dave_Mirra_Freestyle_BMX_2_Coverart.png" width="160" alt="ADHD-TISM/Dave-Mirra-2-Recomp"></a></td><td><a href="https://github.com/ADHD-TISM/Dave-Mirra-2-Recomp"><b>Dave-Mirra-2-Recomp</b></a><br><sub>ADHD-TISM</sub></td><td>用靜態重編譯把閉源的 PS2 版《戴夫·米拉自由式 BMX 2》變成可以在 Windows 上原生執行的程式（需自備光碟）。</td></tr>
<tr><td><a href="https://github.com/Ptraaah/godhand-recompiled-android"><img src="https://upload.wikimedia.org/wikipedia/en/e/e9/God_Hand_%282006_Playstation_2%29_video_game_cover_art.jpg" width="160" alt="Ptraaah/godhand-recompiled-android"></a></td><td><a href="https://github.com/Ptraaah/godhand-recompiled-android"><b>godhand-recompiled-android</b></a><br><sub>Ptraaah</sub></td><td>把 PS2 格鬥遊戲《神之手》靜態重編譯，使其能在 Android 手機上原生執行的免費專案（需要自備遊戲拷貝）。</td></tr>
<tr><td><a href="https://github.com/Wifly413/ape-escape-3-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/7/75/Ape_Escape_3_Coverart.png" width="160" alt="Wifly413/ape-escape-3-recomp"></a></td><td><a href="https://github.com/Wifly413/ape-escape-3-recomp"><b>ape-escape-3-recomp</b></a><br><sub>Wifly413</sub></td><td>把閉源PS2遊戲《猿人逃出3》（PAL版）透過靜態重編譯做成原生PC啟動器。無需模擬器，需自備光碟映像。</td></tr>
<tr><td><a href="https://github.com/Krilliac/OmegaStrain-Reimplementation"><img src="https://upload.wikimedia.org/wikipedia/en/9/9d/Syphon_Filter_The_Omega_Strain.jpg" width="160" alt="Krilliac/OmegaStrain-Reimplementation"></a></td><td><a href="https://github.com/Krilliac/OmegaStrain-Reimplementation"><b>OmegaStrain-Reimplementation</b></a><br><sub>Krilliac</sub></td><td>從零重寫《虹吸戰士：歐米茄行動》（PS2）的純原生相容研究專案。以 PCSX2 作為行為參考，需要自備正版遊戲資料。不包含任何原版程式碼或資源。</td></tr>
<tr><td><a href="https://github.com/TheBozos/YuGiOh_The_Duelists_Of_The_Roses_Recomp"><img src="https://raw.githubusercontent.com/TheBozos/YuGiOh_The_Duelists_Of_The_Roses_Recomp/main/docs/branding/dotr_banner.png" width="160" alt="TheBozos/YuGiOh_The_Duelists_Of_The_Roses_Recomp"></a></td><td><a href="https://github.com/TheBozos/YuGiOh_The_Duelists_Of_The_Roses_Recomp"><b>YuGiOh_The_Duelists_Of_The_Roses_Recomp</b></a><br><sub>TheBozos</sub></td><td>把閉源的 PlayStation 2 遊戲《遊戲王：決鬥者傳說》透過靜態重編譯，變成可以在 Windows 上原生執行的程式。</td></tr>
</table>

<details>
<summary>查看此分類的所有專案 (+1)</summary>

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/DannyGT97/BT2-DX-Recomp"><img src="https://raw.githubusercontent.com/DannyGT97/BT2-DX-Recomp/master/assets/BT2%20Recomp%20Banner.png" width="160" alt="DannyGT97/BT2-DX-Recomp"></a></td><td><a href="https://github.com/DannyGT97/BT2-DX-Recomp"><b>BT2-DX-Recomp</b></a><br><sub>DannyGT97</sub></td><td>把現有的《七龍珠 Z 武道會 2》原生重編譯端口適配到修改版 DX V1.04 光碟。</td></tr>
</table>

</details>


### Xbox / Xbox 360

#### 午夜俱樂部：洛杉磯

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/RenanQueiroz/mcla-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/e/ea/Midnight_Club-Los_Angeles.jpg" width="160" alt="RenanQueiroz/mcla-recomp"></a></td><td><a href="https://github.com/RenanQueiroz/mcla-recomp"><b>mcla-recomp</b></a><br><sub>RenanQueiroz</sub></td><td>透過靜態重編譯，把 Xbox 360 上的《午夜俱樂部：洛杉磯》完整版變成可以在電腦（和 PS5）上直接執行的原生程式。用自己的光碟映像來建構。</td></tr>
<tr><td><a href="https://github.com/holdmysocks/mcla-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/e/ea/Midnight_Club-Los_Angeles.jpg" width="160" alt="Midnight Club: Los Angeles Recomp"></a></td><td><a href="https://github.com/holdmysocks/mcla-recomp"><b>Midnight Club: Los Angeles Recomp</b></a></td><td>把 Xbox 360 上的經典賽車遊戲《午夜俱樂部：洛杉磯》透過靜態重編譯做成可以在 Windows、Linux 和 PS5 上原生執行的版本，不用模擬器就能玩。</td></tr>
</table>

#### 俠盜獵車手 VI

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td>—</td><td><a href="https://github.com/pixl27/ProjectReCity"><b>ProjectReCity</b></a></td><td>把閉源的 Xbox Series 版《俠盜獵車手 VI》靜態重編譯成原生 Windows 程式的專案。</td></tr>
<tr><td><a href="https://github.com/ItsNotRexed/Leonida"><img src="https://opengraph.githubassets.com/e2ed14ff168386c7a825b3a6ca154fb10eace2f651af9d75b51c6f326f5a9646/ItsNotRexed/Leonida" width="160" alt="ItsNotRexed/Leonida"></a></td><td><a href="https://github.com/ItsNotRexed/Leonida"><b>Leonida</b></a><br><sub>ItsNotRexed</sub></td><td>早期靜態重編譯專案，目標是用你自己的 Xbox Series 版《俠盜獵車手 VI》在 Windows 上原生執行。遊戲程式碼直接執行，主機系統軟體被重新實作，GPU 著色器被翻譯成 Vulkan 用。</td></tr>
</table>

#### 火線獵殺 2

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/ElKev118/ghostrecon2-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/f/f8/Tom_Clancy%27s_Ghost_Recon_2.jpg" width="160" alt="ElKev118/ghostrecon2-recomp"></a></td><td><a href="https://github.com/ElKev118/ghostrecon2-recomp"><b>ghostrecon2-recomp</b></a><br><sub>ElKev118</sub></td><td>透過靜態重編譯把原閉源Xbox遊戲《幽靈行動2》做成原生Windows版，用現代Vulkan渲染器運行。</td></tr>
<tr><td><a href="https://github.com/PepperBelly01/GR2-XBERecomp"><img src="images/gr2-recomp.png" width="160" alt="Ghost Recon 2 XBE Recomp"></a></td><td><a href="https://github.com/PepperBelly01/GR2-XBERecomp"><b>Ghost Recon 2 XBE Recomp</b></a></td><td>用 Xbox XBE 靜態重編譯工具做的《幽靈行動2》（原版 Xbox）非官方原生 PC 移植。需自備遊戲。</td></tr>
</table>

#### 反編譯 / 重編譯

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/hedge-dev/XenonRecomp"><img src="https://opengraph.githubassets.com/1/hedge-dev/XenonRecomp" width="160" alt="hedge-dev/XenonRecomp"></a></td><td><a href="https://github.com/hedge-dev/XenonRecomp"><b>XenonRecomp</b></a><br><sub>hedge-dev</sub></td><td>把 Xbox 360 遊戲重新編譯為原生 C++</td></tr>
<tr><td><a href="https://github.com/FoxWorkshop/ShadowRecomp"><img src="images/shadow-recomp-cover.jpg" width="160" alt="FoxWorkshop/ShadowRecomp"></a></td><td><a href="https://github.com/FoxWorkshop/ShadowRecomp"><b>ShadowRecomp</b></a><br><sub>FoxWorkshop</sub></td><td>把 2005 年 Xbox 版《索尼克：暗影刺猬》的程式碼靜態重編譯成可在現代 Windows/Linux 上原生執行的 PC 移植版。需要自己提供遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/kirklandsig/halo2-decompiled"><img src="https://upload.wikimedia.org/wikipedia/en/9/92/Halo2-cover.png" width="160" alt="kirklandsig/halo2-decompiled"></a></td><td><a href="https://github.com/kirklandsig/halo2-decompiled"><b>halo2-decompiled</b></a><br><sub>kirklandsig</sub></td><td>把閉源的原版 Xbox《光環2》逆向還原成可讀的 C/C++ 原始碼，編譯後和零售版執行檔逐位元組一致。</td></tr>
<tr><td>—</td><td><a href="https://github.com/VinceIP/fci-recomp"><b>Far Cry Instincts / Evolution recomp</b></a></td><td>把原版 Xbox 的《極地戰嚎：本能》系列遊戲透過靜態重編譯做成原生 Windows 程式，支援更好的畫質和多人連線。</td></tr>
<tr><td><a href="https://github.com/phobos665/split2-recomp"><img src="images/ts2-xbox-recomp-og.png" width="160" alt="phobos665/split2-recomp"></a></td><td><a href="https://github.com/phobos665/split2-recomp"><b>split2-recomp</b></a><br><sub>phobos665</sub></td><td>把原版 Xbox《時空分裂者2》重新編譯成可在 Windows、Mac 和 Linux 上執行的原生程式，用你自己的光碟建置。</td></tr>
<tr><td><a href="https://github.com/yassinsolim/aw-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/3/3b/Advanced_Warfare.jpg" width="160" alt="aw-recomp"></a></td><td><a href="https://github.com/yassinsolim/aw-recomp"><b>aw-recomp</b></a></td><td>用靜態重編譯把閉源的 Xbox 360 版使命召喚：先進戰爭做成能在 Android 上原生執行的版本。</td></tr>
<tr><td><a href="https://github.com/cdetv/conker-live-recompiled"><img src="https://raw.githubusercontent.com/cdetv/conker-live-recompiled/main/images/logo.png" width="160" alt="cdetv/conker-live-recompiled"></a></td><td><a href="https://github.com/cdetv/conker-live-recompiled"><b>conker-live-recompiled</b></a><br><sub>cdetv</sub></td><td>把閉源的《康克：復活》（原版 Xbox）透過靜態重編譯做成能在 Windows 上原生執行的版本。</td></tr>
<tr><td><a href="https://github.com/comoria08/defjam_recomp"><img src="https://upload.wikimedia.org/wikipedia/en/3/3a/Def_Jam_Fight_for_NY.jpg" width="160" alt="comoria08/defjam_recomp"></a></td><td><a href="https://github.com/comoria08/defjam_recomp"><b>defjam_recomp</b></a><br><sub>comoria08</sub></td><td>透過靜態重編譯，把初代 Xbox 上的《Def Jam：紐約之戰》變成可以在 Windows 上直接執行的原生程式。用自己的光碟來建構。</td></tr>
<tr><td><a href="https://github.com/jkoehler11/stargate-alliance-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/a/a7/StargateSG1TheAlliance_Logo.png" width="160" alt="jkoehler11/stargate-alliance-decomp"></a></td><td><a href="https://github.com/jkoehler11/stargate-alliance-decomp"><b>stargate-alliance-decomp</b></a><br><sub>jkoehler11</sub></td><td>反編譯閉源的 2005 年 Xbox 原型遊戲《星際之門 SG-1：聯盟》，包含 UnrealScript、原生符號映射和可啟動重建。不含遊戲資料。</td></tr>
<tr><td><a href="https://github.com/NextrixVFX/Hydro-Recomp"><img src="https://upload.wikimedia.org/wikipedia/en/1/1e/Hydro-thunder-hurricane-cover-01.png" width="160" alt="NextrixVFX/Hydro-Recomp"></a></td><td><a href="https://github.com/NextrixVFX/Hydro-Recomp"><b>Hydro-Recomp</b></a><br><sub>NextrixVFX</sub></td><td>對 Xbox 360 賽艇遊戲《Hydro Thunder Hurricane》進行進行中的匹配式反編譯（用 C++ 撰寫）。</td></tr>
<tr><td><a href="https://github.com/owmyback/backbreaker-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/f/ff/Backbreaker_boxart.jpg" width="160" alt="owmyback/backbreaker-recomp"></a></td><td><a href="https://github.com/owmyback/backbreaker-recomp"><b>backbreaker-recomp</b></a><br><sub>owmyback</sub></td><td>用XenonRecomp把閉源Xbox 360遊戲《Backbreaker》靜態重編譯成原生Linux程式。需要自備遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/Tacitts/Peggle2Recomp"><img src="https://upload.wikimedia.org/wikipedia/en/d/d7/Peggle_2_icon.jpg" width="160" alt="Peggle2Recomp"></a></td><td><a href="https://github.com/Tacitts/Peggle2Recomp"><b>Peggle2Recomp</b></a></td><td>把閉源的 Xbox 360 版 Peggle 2 透過靜態重編譯做成能在 Windows 上原生執行的程式。</td></tr>
<tr><td><a href="https://github.com/ShawnGengar/islands-of-wakfu-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/6/67/Islandsofwakfuart.jpg" width="160" alt="islands-of-wakfu-recomp"></a></td><td><a href="https://github.com/ShawnGengar/islands-of-wakfu-recomp"><b>islands-of-wakfu-recomp</b></a></td><td>把閉源的 Xbox 360 遊戲 Islands of Wakfu 靜態重編譯成帶 Vulkan 的原生 PC 程式。</td></tr>
<tr><td><a href="https://github.com/zonehammer/darksector-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/4/43/Darksector.jpg" width="160" alt="darksector-recomp"></a></td><td><a href="https://github.com/zonehammer/darksector-recomp"><b>darksector-recomp</b></a></td><td>閉源 Xbox 360 遊戲 Dark Sector 的靜態重編譯專案。</td></tr>
</table>

#### 重製 / 移植

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/hedge-dev/UnleashedRecomp"><img src="https://upload.wikimedia.org/wikipedia/en/a/a0/Sonic_unleashed_boxart.jpg" width="160" alt="hedge-dev/UnleashedRecomp"></a></td><td><a href="https://github.com/hedge-dev/UnleashedRecomp"><b>UnleashedRecomp</b></a><br><sub>hedge-dev</sub></td><td>在 PC 上原生執行 Sonic Unleashed（遊戲需自備）</td></tr>
<tr><td><a href="https://github.com/arcanite24/pinyon-shift"><img src="images/pinyon-shift-og.png" width="160" alt="arcanite24/pinyon-shift"></a></td><td><a href="https://github.com/arcanite24/pinyon-shift"><b>pinyon-shift</b></a><br><sub>arcanite24</sub></td><td>把 Xbox 360 的《極限競速：地平線》程式碼事先翻譯成電腦能跑的原生程式，在 Windows、Linux、macOS 甚至安卓上玩。需要你自己提供光碟。</td></tr>
<tr><td>—</td><td><a href="https://github.com/freefrank/LostOdysseyRecomp"><b>Lost Odyssey recomp</b></a></td><td>用靜態重編譯把 Xbox 360 JRPG《Lost Odyssey》做成實驗性原生 PC 版（需要自備遊戲檔）。</td></tr>
<tr><td>—</td><td><a href="https://github.com/Shagg88/COGBox"><b>COGBox</b></a><br><sub>Shagg88</sub></td><td>把 Xbox 360 上的《戰爭機器 2》《戰爭機器 3》和《戰爭機器：審判》靜態重編譯成可在 Windows PC 上原生執行的免費開源專案（需要自備合法拷貝）。</td></tr>
<tr><td><a href="https://github.com/andrewnakas/gtav-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/a/a5/Grand_Theft_Auto_V.png" width="160" alt="andrewnakas/gtav-recomp"></a></td><td><a href="https://github.com/andrewnakas/gtav-recomp"><b>gtav-recomp</b></a><br><sub>andrewnakas</sub></td><td>把 Xbox 360 上的《GTA V》用靜態重編譯做成能在電腦、Mac、iPhone 和安卓上原生執行的程式。需要自己的光碟。</td></tr>
<tr><td><a href="https://github.com/NoRain211/doaxvb-re"><img src="https://upload.wikimedia.org/wikipedia/en/8/8d/Doaxbvbox.jpg" width="160" alt="NoRain211/doaxvb-re"></a></td><td><a href="https://github.com/NoRain211/doaxvb-re"><b>doaxvb-re</b></a><br><sub>NoRain211</sub></td><td>用靜態重編譯把 Xbox 遊戲《Dead or Alive Xtreme Beach Volleyball》做成原生 PC 版（需要自備光碟）。</td></tr>
<tr><td><a href="https://github.com/i2kiselev/fm4-static-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/f/f1/Forza_Motorsport_4_cover.jpg" width="160" alt="i2kiselev/fm4-static-recomp"></a></td><td><a href="https://github.com/i2kiselev/fm4-static-recomp"><b>fm4-static-recomp</b></a><br><sub>i2kiselev</sub></td><td>把 Xbox 360 競速遊戲《極限競速 4》（Forza Motorsport 4）靜態重編譯成原生 Windows 程式，支援高幀率、DLSS/FSR 和最高 4K。需要自己的光碟。</td></tr>
<tr><td><a href="https://github.com/santiquiroz/gears-of-war-2-pc-port"><img src="https://opengraph.githubassets.com/1/santiquiroz/gears-of-war-2-pc-port" width="160" alt="santiquiroz/gears-of-war-2-pc-port"></a></td><td><a href="https://github.com/santiquiroz/gears-of-war-2-pc-port"><b>gears-of-war-2-pc-port</b></a><br><sub>santiquiroz</sub></td><td>把 2008 年 Xbox 360 上的射擊遊戲《Gears of War 2》透過靜態重編譯做成非官方原生 PC 版。需要自備零售版。</td></tr>
<tr><td><a href="https://github.com/OpenPortroid/ArmyOfTwoRecompilation"><img src="https://opengraph.githubassets.com/3b0fee632f18e2a3e45ffd2f7e8594fb537c6a5cdd8dacf98aa9bba2a739d768/OpenPortroid/ArmyOfTwoRecompilation" width="160" alt="OpenPortroid/ArmyOfTwoRecompilation"></a></td><td><a href="https://github.com/OpenPortroid/ArmyOfTwoRecompilation"><b>ArmyOfTwoRecompilation</b></a><br><sub>OpenPortroid</sub></td><td>把 2008 年 Xbox 360 遊戲《Army of Two》重做成能直接在 Windows 上跑的免費非官方版本。</td></tr>
<tr><td><a href="https://github.com/Dipshet/GracemeriaRecomp">預覽暫時無法顯示 · 查看原始專案</a></td><td><a href="https://github.com/Dipshet/GracemeriaRecomp"><b>GracemeriaRecomp</b></a><br><sub>Dipshet</sub></td><td>把 Xbox 360 上的飛行遊戲《皇牌空戰6》程式碼自動翻譯成現代電腦能直接執行的版本，不用原主機也能玩。</td></tr>
<tr><td><a href="https://github.com/ChupathingyCE/chupathingyce"><img src="images/chupathingy-og.png" width="160" alt="ChupathingyCE/chupathingyce"></a></td><td><a href="https://github.com/ChupathingyCE/chupathingyce"><b>chupathingyce</b></a><br><sub>ChupathingyCE</sub></td><td>把原版Xbox遊戲《光環：戰鬥進化》移植到PC、Mac、Linux、Android等多平台；需要自備遊戲映像檔。</td></tr>
<tr><td><a href="https://github.com/hk21x/pgr2-recomp"><img src="https://raw.githubusercontent.com/hk21x/pgr2-recomp/main/docs/images/pgr2-hero.webp" width="160" alt="hk21x/pgr2-recomp"></a></td><td><a href="https://github.com/hk21x/pgr2-recomp"><b>pgr2-recomp</b></a><br><sub>hk21x</sub></td><td>把原版Xbox遊戲《哥譚賽車2》透過靜態重編譯做成的免費原生PC版。需要自備遊戲光碟。</td></tr>
<tr><td><a href="https://github.com/YuutaTsubasa/Free-Riders-Recompiled"><img src="https://opengraph.githubassets.com/abbf4aa90eccf866346e51dd357ec97f17006d27d33f5c651c4aa3b748603fff/YuutaTsubasa/Free-Riders-Recompiled" width="160" alt="YuutaTsubasa/Free-Riders-Recompiled"></a></td><td><a href="https://github.com/YuutaTsubasa/Free-Riders-Recompiled"><b>Free-Riders-Recompiled</b></a><br><sub>YuutaTsubasa</sub></td><td>把 Xbox 360 上的《索尼克自由滑板》透過靜態再編譯做成能在電腦和安卓上直接跑的版本，需要你自己的正版光碟。</td></tr>
<tr><td>—</td><td><a href="https://github.com/MysteriousAeon/rayman3-hd-recompiled"><b>rayman3-hd-recompiled</b></a><br><sub>MysteriousAeon</sub></td><td>把閉源的 Xbox 360《雷曼3 HD》透過靜態重編譯做成能在 Windows 上原生執行的程式；需要你自己提供遊戲包。</td></tr>
<tr><td><a href="https://github.com/itsbybanshee/wwe2k14-pc"><img src="https://upload.wikimedia.org/wikipedia/en/e/ec/WWE_2K14_cover.jpg" width="160" alt="itsbybanshee/wwe2k14-pc"></a></td><td><a href="https://github.com/itsbybanshee/wwe2k14-pc"><b>wwe2k14-pc</b></a><br><sub>itsbybanshee</sub></td><td>把 Xbox 360 的摔跤遊戲《WWE 2K14》做成原生 PC 版，帶啟動器、模組支援、更高解析度和現代操控。需要自己的遊戲檔案。</td></tr>
</table>

<details>
<summary>查看此分類的所有專案 (+10)</summary>

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/Lazaer-YZY/ff13-lr-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/1/1d/Lightning_Returns_Final_Fantasy_XIII_Cover_Art.png" width="160" alt="Lazaer-YZY/ff13-lr-recomp"></a></td><td><a href="https://github.com/Lazaer-YZY/ff13-lr-recomp"><b>ff13-lr-recomp</b></a><br><sub>Lazaer-YZY</sub></td><td>把Xbox 360的《最終幻想13：雷霆歸來》靜態重編譯到Android arm64，用Vulkan渲染。自備遊戲副本。</td></tr>
<tr><td><a href="https://github.com/MrPowerUp82/superman_returns_recomp"><img src="https://upload.wikimedia.org/wikipedia/en/c/c2/Superman_Returns_coverart.jpg" width="160" alt="MrPowerUp82/superman_returns_recomp"></a></td><td><a href="https://github.com/MrPowerUp82/superman_returns_recomp"><b>superman_returns_recomp</b></a><br><sub>MrPowerUp82</sub></td><td>用 ReXGlue 把閉源的 Xbox 360 遊戲《Superman Returns》實驗性靜態重編譯到原生 PC。需要自備遊戲副本，不含遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/ElKev118/summitstrike-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/d/d1/GhostRecon2SSCover.jpg" width="160" alt="ElKev118/summitstrike-recomp"></a></td><td><a href="https://github.com/ElKev118/summitstrike-recomp"><b>summitstrike-recomp</b></a><br><sub>ElKev118</sub></td><td>透過靜態重編譯把原閉源Xbox擴充包《幽靈行動2：巔峰行動》做成原生Windows版。</td></tr>
<tr><td><a href="https://github.com/sp00nznet/saintsrow"><img src="https://upload.wikimedia.org/wikipedia/en/5/59/Saints_Row_Box_Art.jpg" width="160" alt="sp00nznet/saintsrow"></a></td><td><a href="https://github.com/sp00nznet/saintsrow"><b>saintsrow</b></a><br><sub>sp00nznet</sub></td><td>把 2006 年閉源 Xbox 360 遊戲《黑道聖徒》（Saints Row）的 PowerPC 程式碼靜態重編譯成原生 x86-64 C++，在現代 Windows 上直接執行，不需要模擬器。需要自備遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/Minuteworld94/Dawn-of-the-dragon-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/b/b4/Spyro_Dawn_of_the_DragonCover.webp" width="160" alt="Minuteworld94/Dawn-of-the-dragon-recomp"></a></td><td><a href="https://github.com/Minuteworld94/Dawn-of-the-dragon-recomp"><b>Dawn-of-the-dragon-recomp</b></a><br><sub>Minuteworld94</sub></td><td>把閉源的《小龍史派羅：黎明之龍》（Xbox 360）變成你能在 Windows 上跑的原生程式（需自備光碟）</td></tr>
<tr><td><a href="https://github.com/dalves408/automodellista-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/5/53/Auto_Modellista_Coverart.png" width="160" alt="dalves408/automodellista-recomp"></a></td><td><a href="https://github.com/dalves408/automodellista-recomp"><b>automodellista-recomp</b></a><br><sub>dalves408</sub></td><td>把 2003 年 Xbox 賽車遊戲《汽車模型家》重編譯成能在現代 Windows 上原生執行的程式。需要自己提供原版光碟。</td></tr>
<tr><td>—</td><td><a href="https://github.com/LomoXSoft/ZoidsAssaultRecomp"><b>ZoidsAssaultRecomp</b></a><br><sub>LomoXSoft</sub></td><td>把閉源Xbox 360遊戲《索斯獸襲擊》用ReXGlue靜態重編譯成原生Windows x64版。僅提供原始碼，需自備光碟。</td></tr>
<tr><td><a href="https://github.com/Aghostinbloom/otogi2-recomp"><img src="https://opengraph.githubassets.com/1/Aghostinbloom/otogi2-recomp" width="160" alt="Aghostinbloom/otogi2-recomp"></a></td><td><a href="https://github.com/Aghostinbloom/otogi2-recomp"><b>otogi2-recomp</b></a><br><sub>Aghostinbloom</sub></td><td>把初代 Xbox 遊戲《御伽 2：不朽的戰士》的二進位靜態重編譯成原生 Windows 版的免費開源專案（不含遊戲資料）。</td></tr>
<tr><td><a href="https://github.com/Gl1ch5555/f1-2012-android"><img src="https://upload.wikimedia.org/wikipedia/en/a/a1/F1_2012_cover.png" width="160" alt="Gl1ch5555/f1-2012-android"></a></td><td><a href="https://github.com/Gl1ch5555/f1-2012-android"><b>f1-2012-android</b></a><br><sub>Gl1ch5555</sub></td><td>把閉源的 Xbox 360 賽車遊戲《F1 2012》透過靜態重編譯做成能在 Android 上原生執行的程式。自己準備遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/possessed1911/AATS-XEXRecomp"><img src="https://upload.wikimedia.org/wikipedia/en/8/80/America%27sArmyTrueSoldiers%28Full%29.jpg" width="160" alt="possessed1911/AATS-XEXRecomp"></a></td><td><a href="https://github.com/possessed1911/AATS-XEXRecomp"><b>AATS-XEXRecomp</b></a><br><sub>possessed1911</sub></td><td>把 Xbox 360 上的《美國陸軍：真正的士兵》用靜態重編譯做成能在 Windows 上原生執行的程式。需要自己提供合法遊戲檔案。</td></tr>
</table>

</details>


#### 資源擷取與工具

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/xemu-project/xemu"><img src="https://user-images.githubusercontent.com/71127352/144098855-dbc7b12a-d715-4102-b45c-faeb46deabde.png" width="160" alt="xemu-project/xemu"></a></td><td><a href="https://github.com/xemu-project/xemu"><b>xemu</b></a><br><sub>xemu-project</sub></td><td>在 Windows、macOS、Linux 上玩初代 Xbox 遊戲</td></tr>
<tr><td><a href="https://github.com/Freminet/ScarlettX"><img src="https://opengraph.githubassets.com/1/Freminet/ScarlettX" width="160" alt="Freminet/ScarlettX"></a></td><td><a href="https://github.com/Freminet/ScarlettX"><b>ScarlettX</b></a><br><sub>Freminet</sub></td><td>一個實驗性的免費軟體，透過模擬 Xbox 作業系統，讓 Xbox Series X|S 的遊戲能在普通 Windows 電腦上執行。</td></tr>
</table>

### PC / DOS / PC-98

#### 反編譯 / 重編譯

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/diasurgical/DevilutionX"><img src="https://github.com/user-attachments/assets/7ac73801-ef7b-4cc1-8442-a191a2a0a1ce" width="160" alt="diasurgical/DevilutionX"></a></td><td><a href="https://github.com/diasurgical/DevilutionX"><b>DevilutionX</b></a><br><sub>diasurgical</sub></td><td>在現代系統上玩暗黑破壞神（需自備 DIABDAT.MPQ）</td></tr>
<tr><td><a href="https://github.com/isledecomp/isle"><img src="https://upload.wikimedia.org/wikipedia/en/a/a1/Lego-island.jpg" width="160" alt="isledecomp/isle"></a></td><td><a href="https://github.com/isledecomp/isle"><b>isle</b></a><br><sub>isledecomp</sub></td><td>LEGO Island（1997），反編譯為 C++</td></tr>
<tr><td><a href="https://github.com/isledecomp/isle-portable"><img src="images/isle-portable-cover.jpg" width="160" alt="isledecomp/isle-portable"></a></td><td><a href="https://github.com/isledecomp/isle-portable"><b>isle-portable</b></a><br><sub>isledecomp</sub></td><td>基於《樂高島》反編譯做出的現代可攜版本，讓這款 1997 年的遊戲能在 Windows、Mac、Linux 等系統上原生執行。</td></tr>
<tr><td><a href="https://github.com/timboat/demons-souls-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/9/91/Demon%27s_Souls_Cover.jpg" width="160" alt="timboat/demons-souls-recomp"></a></td><td><a href="https://github.com/timboat/demons-souls-recomp"><b>demons-souls-recomp</b></a><br><sub>timboat</sub></td><td>用 ps3recomp 靜態重編譯把閉源的《惡魔之魂》（PS3）做成能在 Windows 上原生執行的版本。需要自己帶光碟映像。</td></tr>
<tr><td><a href="https://github.com/ps4star/WhiteRecomp"><img src="https://opengraph.githubassets.com/1/ps4star/WhiteRecomp" width="160" alt="ps4star/WhiteRecomp"></a></td><td><a href="https://github.com/ps4star/WhiteRecomp"><b>WhiteRecomp</b></a><br><sub>ps4star</sub></td><td>一個免費開源工具，透過靜態重編譯把你自己的Steam版閉源《最終幻想13》變成能在現代Windows或Linux上原生執行的程式。不含任何遊戲資料。</td></tr>
<tr><td><a href="https://github.com/Open-BFME/Open-BFME-1"><img src="https://opengraph.githubassets.com/6e61087d192d2ca439dcfc002c615a58e1e2b117568508112c1cba84bee30301/Open-BFME/Open-BFME-1" width="160" alt="Open-BFME/Open-BFME-1"></a></td><td><a href="https://github.com/Open-BFME/Open-BFME-1"><b>Open-BFME-1</b></a><br><sub>Open-BFME</sub></td><td>從零用 C++ 重寫了《魔戒：中土大戰》第一部，讓程式碼能逐位元組還原原版遊戲執行檔</td></tr>
<tr><td><a href="https://github.com/openblack/bw1-decomp"><img src="images/bw1-decomp-card.png" width="160" alt="openblack/bw1-decomp"></a></td><td><a href="https://github.com/openblack/bw1-decomp"><b>bw1-decomp</b></a><br><sub>openblack</sub></td><td>經典 PC 神遊戲《黑與白1》的反編譯專案，把原版閉源程式碼重建成開源。</td></tr>
<tr><td><a href="https://github.com/momusdigital/f3_decomp"><img src="https://opengraph.githubassets.com/1/momusdigital/f3_decomp" width="160" alt="momusdigital/f3_decomp"></a></td><td><a href="https://github.com/momusdigital/f3_decomp"><b>f3_decomp</b></a><br><sub>momusdigital</sub></td><td>把原本閉源的《異塵餘生3》遊戲還原成可讀的 C++ 原始碼，編譯出來和官方 PC 版完全一樣的機器碼。</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/dx-ball"><img src="https://raw.githubusercontent.com/N0zoM1z0/dx-ball/main/resources/dxball-title.png" width="160" alt="N0zoM1z0/dx-ball"></a></td><td><a href="https://github.com/N0zoM1z0/dx-ball"><b>dx-ball</b></a><br><sub>N0zoM1z0</sub></td><td>用 C/C++ 重建 DX-Ball 1.07，並對照原版 x86 測試</td></tr>
<tr><td><a href="https://github.com/isledecomp/racers"><img src="https://upload.wikimedia.org/wikipedia/en/9/91/Lego_Racers_cover.png" width="160" alt="isledecomp/racers"></a></td><td><a href="https://github.com/isledecomp/racers"><b>racers</b></a><br><sub>isledecomp</sub></td><td>把 1999 年的閉源 PC 遊戲《樂高賽車》（LEGO Racers）反編譯成可讀的 C++ 原始碼，盡量與原版機器碼逐位元組匹配，重新編譯後已經可以玩。</td></tr>
<tr><td><a href="https://github.com/jaenster/redivivus"><img src="https://opengraph.githubassets.com/ce8ce2c0ac6db493b405cf772277fa6be2875329f6c748cb70fcf73124483364/jaenster/redivivus" width="160" alt="jaenster/redivivus"></a></td><td><a href="https://github.com/jaenster/redivivus"><b>redivivus</b></a><br><sub>jaenster</sub></td><td>把閉源的《暗黑破壞神II》1.14d 一個函式一個函式還原成能編譯執行的 C++ 原始碼</td></tr>
<tr><td><a href="https://github.com/LemonHaze420/shenmue"><img src="https://opengraph.githubassets.com/e003de0019a2a07d76e39559d0d599677adcb84551e818dc640f17ddba1d4d30/LemonHaze420/shenmue" width="160" alt="LemonHaze420/shenmue"></a></td><td><a href="https://github.com/LemonHaze420/shenmue"><b>shenmue</b></a><br><sub>LemonHaze420</sub></td><td>基於已完成的反編譯，從零用 C/C++ 重寫了原本閉源的《莎木 I &amp; II》（Dreamcast、Xbox 和 PC 版）。</td></tr>
<tr><td><a href="https://github.com/NightSightProductions/DOOM-Recomp"><img src="https://upload.wikimedia.org/wikipedia/en/2/28/Doom_Cover.jpg" width="160" alt="NightSightProductions/DOOM-Recomp"></a></td><td><a href="https://github.com/NightSightProductions/DOOM-Recomp"><b>DOOM-Recomp</b></a><br><sub>NightSightProductions</sub></td><td>把閉源的《毀滅戰士》（2016）Windows 版透過靜態重編譯做成能在蘋果晶片 Mac 上原生執行的程式。你需要自己提供遊戲副本，倉庫裡不包含遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/Mudcrab-Team/skyrim_decomp"><img src="https://opengraph.githubassets.com/7c08f77a5ca023a3be42e3d2ba363ed4534f202cf60645ad2b1b96328bcceb91/Mudcrab-Team/skyrim_decomp" width="160" alt="Mudcrab-Team/skyrim_decomp"></a></td><td><a href="https://github.com/Mudcrab-Team/skyrim_decomp"><b>skyrim_decomp</b></a><br><sub>Mudcrab-Team</sub></td><td>AI 代理正在把《上古卷軸5：天際》特別版一個函式一個函式地還原成逐位元組一致的 C++</td></tr>
<tr><td><a href="https://github.com/almost-drowned-rat/Grand-Theft-Auto-2-Recompiled"><img src="https://upload.wikimedia.org/wikipedia/en/2/2e/GTA2_Box_art.jpg" width="160" alt="Grand-Theft-Auto-2-Recompiled"></a></td><td><a href="https://github.com/almost-drowned-rat/Grand-Theft-Auto-2-Recompiled"><b>Grand-Theft-Auto-2-Recompiled</b></a></td><td>把閉源的 PC 版俠盜獵車手 2 靜態重編譯成帶 Vulkan 渲染的原生 Linux/Windows/Android 版本。</td></tr>
</table>

<details>
<summary>查看此分類的所有專案 (+46)</summary>

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th08"><img src="https://raw.githubusercontent.com/N0zoM1z0/th08/main/resources/title-screen.png" width="160" alt="N0zoM1z0/th08"></a></td><td><a href="https://github.com/N0zoM1z0/th08"><b>th08</b></a><br><sub>N0zoM1z0</sub></td><td>東方永夜抄，重建成原始碼</td></tr>
<tr><td><a href="https://github.com/sebsebseb1982/crusader-no-remorse-decomp"><img src="images/crusader-no-remorse-og.jpg" width="160" alt="Crusader: No Remorse DECOMP"></a></td><td><a href="https://github.com/sebsebseb1982/crusader-no-remorse-decomp"><b>Crusader: No Remorse DECOMP</b></a></td><td>從零重寫的開源引擎，對應 1995 年 Origin 出品的閉源等距射擊遊戲《Crusader: No Remorse》，用自己的原版資料就能在現代 Windows 和 Linux 上完整遊玩，還加了 3D 光照和手把支援等現代功能。</td></tr>
<tr><td><a href="https://github.com/AdventureT/OpenToshi"><img src="images/opentoshi-og.jpg" width="160" alt="OpenToshi"></a></td><td><a href="https://github.com/AdventureT/OpenToshi"><b>OpenToshi</b></a></td><td>對閉源的 Toshi 遊戲引擎（用於《de Blob》等 Blue Tongue Entertainment 遊戲）的持續反編譯，把原版程式碼還原出來供研究和可能的移植使用。</td></tr>
<tr><td><a href="https://github.com/Jstar269/Nakagawa-Recomp"><img src="https://raw.githubusercontent.com/Jstar269/Nakagawa-Recomp/main/docs/images/showcase-ge-scene.gif" width="160" alt="Jstar269/Nakagawa-Recomp"></a></td><td><a href="https://github.com/Jstar269/Nakagawa-Recomp"><b>Nakagawa-Recomp</b></a><br><sub>Jstar269</sub></td><td>把你自己擁有的 PSP 遊戲透過靜態重編譯變成能在 Windows 上原生執行的程式。需要自己的光碟映像，不包含任何遊戲資料。</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th04"><img src="https://raw.githubusercontent.com/N0zoM1z0/th04/main/resources/title-screen.png" width="160" alt="N0zoM1z0/th04"></a></td><td><a href="https://github.com/N0zoM1z0/th04"><b>th04</b></a><br><sub>N0zoM1z0</sub></td><td>東方幻想鄉（PC-98）的可讀原始碼，並以原版編譯器驗證</td></tr>
<tr><td><a href="https://github.com/otonomy/vampire-decomp"><img src="https://opengraph.githubassets.com/1/otonomy/vampire-decomp" width="160" alt="otonomy/vampire-decomp"></a></td><td><a href="https://github.com/otonomy/vampire-decomp"><b>vampire-decomp</b></a><br><sub>otonomy</sub></td><td>社群對閉源 PC 遊戲《吸血鬼：避世血族》進行的匹配反編譯，從零售二進位還原原始原始碼。</td></tr>
<tr><td><a href="https://github.com/sebsebseb1982/crusader-no-regret-decomp"><img src="images/crusader-no-regret-shot.jpg" width="160" alt="Crusader: No Regret DECOMP"></a></td><td><a href="https://github.com/sebsebseb1982/crusader-no-regret-decomp"><b>Crusader: No Regret DECOMP</b></a></td><td>從零重寫的開源引擎，對應 1996 年 Origin 出品的閉源等距射擊遊戲《Crusader: No Regret》，讓你用自己的原版遊戲資料在現代 Windows 和 Linux 上原生執行。</td></tr>
<tr><td><a href="https://github.com/gibbo101/ra2-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/d/d2/Cncyr-cover.jpg" width="160" alt="gibbo101/ra2-decomp"></a></td><td><a href="https://github.com/gibbo101/ra2-decomp"><b>ra2-decomp</b></a><br><sub>gibbo101</sub></td><td>把閉源的《命令與征服：紅色警戒2 尤里的復仇》逆向還原成可讀的 C++ 原始碼，編譯後和原版逐位元組一致。</td></tr>
<tr><td><a href="https://github.com/cheviman/simpsons-decomp"><img src="https://upload.wikimedia.org/wikipedia/commons/0/00/The_Simpsons_Arcade_Game.jpg" width="160" alt="cheviman/simpsons-decomp"></a></td><td><a href="https://github.com/cheviman/simpsons-decomp"><b>simpsons-decomp</b></a><br><sub>cheviman</sub></td><td>把科樂美1991年街機遊戲《辛普森一家》反編譯成可讀的C程式碼，逐幀與原版一致。需要自備ROM。</td></tr>
<tr><td><a href="https://github.com/0xd34db8/LF2-decomp"><img src="https://raw.githubusercontent.com/0xd34db8/LF2-decomp/main/assets/hero.png" width="160" alt="0xd34db8/LF2-decomp"></a></td><td><a href="https://github.com/0xd34db8/LF2-decomp"><b>LF2-decomp</b></a><br><sub>0xd34db8</sub></td><td>把閉源的《小小大亂鬥2》完整反編譯成了現代 C++20 原始碼，能和原版 x86 機器碼逐位元組對應。</td></tr>
<tr><td><a href="https://github.com/cheviman/segasonic-decomp"><img src="https://raw.githubusercontent.com/cheviman/segasonic-decomp/main/docs/screenshots/title.png" width="160" alt="SegaSonic The Hedgehog decomp"></a></td><td><a href="https://github.com/cheviman/segasonic-decomp"><b>SegaSonic The Hedgehog decomp</b></a></td><td>把 1993 年世嘉 System 32 街機遊戲《世嘉索尼克》從零反編譯成可讀 C 程式碼，並做了不需要模擬器的原生移植（需自備 ROM）。</td></tr>
<tr><td><a href="https://github.com/phys-winner/pc_decomp_ut3"><img src="https://upload.wikimedia.org/wikipedia/en/d/d9/Unreal_Tournament_3.jpg" width="160" alt="phys-winner/pc_decomp_ut3"></a></td><td><a href="https://github.com/phys-winner/pc_decomp_ut3"><b>pc_decomp_ut3</b></a><br><sub>phys-winner</sub></td><td>把閉源的《虛幻競技場3》（PC 版）靜態重編譯成能在 Android ARM64 上原生執行的程式碼，還做了原版 Win32/Direct3D 9 的相容層。</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th105"><img src="https://raw.githubusercontent.com/N0zoM1z0/th105/main/resources/title-screen.jpg" width="160" alt="N0zoM1z0/th105"></a></td><td><a href="https://github.com/N0zoM1z0/th105"><b>th105</b></a><br><sub>N0zoM1z0</sub></td><td>東方緋想天，重建成原始碼</td></tr>
<tr><td>—</td><td><a href="https://github.com/kazuyette/senjin-recomped"><b>senjin-recomped</b></a><br><sub>kazuyette</sub></td><td>把閉源的街機遊戲《戰刃》/Senjin Aleste（APM3）靜態重編譯成能在 Linux x86-64 上原生執行的程式，還附帶 Windows 用的 DLL 替換。</td></tr>
<tr><td><a href="https://github.com/macielrecomp/triunit-recomp"><img src="https://raw.githubusercontent.com/macielrecomp/triunit-recomp/main/docs/assets/brand/triunit-cabinets.webp" width="160" alt="macielrecomp/triunit-recomp"></a></td><td><a href="https://github.com/macielrecomp/triunit-recomp"><b>triunit-recomp</b></a><br><sub>macielrecomp</sub></td><td>面向 TMS34010 街機板（T-Unit、Wolf Unit）的靜態重編譯器。把你自己 ROM 裡的程式變成能在 Windows 上原生執行的 C++。不包含任何遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th10"><img src="https://raw.githubusercontent.com/N0zoM1z0/th10/main/resources/title-screen.png" width="160" alt="N0zoM1z0/th10"></a></td><td><a href="https://github.com/N0zoM1z0/th10"><b>th10</b></a><br><sub>N0zoM1z0</sub></td><td>東方風神錄，重建成原始碼</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th09"><img src="https://raw.githubusercontent.com/N0zoM1z0/th09/main/resources/title-screen.png" width="160" alt="N0zoM1z0/th09"></a></td><td><a href="https://github.com/N0zoM1z0/th09"><b>th09</b></a><br><sub>N0zoM1z0</sub></td><td>東方花映塚，重建成原始碼</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th095"><img src="https://raw.githubusercontent.com/N0zoM1z0/th095/main/resources/title-screen.jpg" width="160" alt="N0zoM1z0/th095"></a></td><td><a href="https://github.com/N0zoM1z0/th095"><b>th095</b></a><br><sub>N0zoM1z0</sub></td><td>東方文花帖，重建成原始碼</td></tr>
<tr><td><a href="https://github.com/MarquitoK/TTTRecomp"><img src="https://opengraph.githubassets.com/1/MarquitoK/TTTRecomp" width="160" alt="MarquitoK/TTTRecomp"></a></td><td><a href="https://github.com/MarquitoK/TTTRecomp"><b>TTTRecomp</b></a><br><sub>MarquitoK</sub></td><td>一個免費開源的閉源《七龍珠Z：天下第一武道會》（PSP）原生Windows靜態重編譯。需要你自己的ISO，不含遊戲資料。</td></tr>
<tr><td><a href="https://github.com/Subarasheese/powerstone-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/c/cd/Power_Stone_Dreamcast.jpg" width="160" alt="Subarasheese/powerstone-decomp"></a></td><td><a href="https://github.com/Subarasheese/powerstone-decomp"><b>powerstone-decomp</b></a><br><sub>Subarasheese</sub></td><td>把閉源的 Dreamcast 格鬥遊戲《力量寶石》反編譯成開源 C 程式碼，能逐位元組還原原版可執行檔。不含遊戲資料。</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/touhou-reverse-engineering"><img src="https://opengraph.githubassets.com/1/N0zoM1z0/touhou-reverse-engineering" width="160" alt="N0zoM1z0/touhou-reverse-engineering"></a></td><td><a href="https://github.com/N0zoM1z0/touhou-reverse-engineering"><b>touhou-reverse-engineering</b></a><br><sub>N0zoM1z0</sub></td><td>證據優先的東方 IDA 筆記，附執行期修補實驗</td></tr>
<tr><td><a href="https://github.com/deoka31/gp4-decomp"><img src="https://opengraph.githubassets.com/1/deoka31/gp4-decomp" width="160" alt="deoka31/gp4-decomp"></a></td><td><a href="https://github.com/deoka31/gp4-decomp"><b>gp4-decomp</b></a><br><sub>deoka31</sub></td><td>對 PC 賽車遊戲《大獎賽 4》的組合語言核心做了逐位元組一致、帶註解的還原。C++ 部分還沒開始。</td></tr>
<tr><td><a href="https://github.com/NightSightProductions/Wolfenstein-TOB-Recomp"><img src="https://upload.wikimedia.org/wikipedia/en/0/0d/Wolfenstein_The_Old_Blood_cover.jpg" width="160" alt="Wolfenstein-TOB-Recomp"></a></td><td><a href="https://github.com/NightSightProductions/Wolfenstein-TOB-Recomp"><b>Wolfenstein-TOB-Recomp</b></a></td><td>用靜態重編譯把閉源遊戲《德軍總部：舊血脈》做成能在 Apple Silicon 上原生執行的版本。</td></tr>
<tr><td><a href="https://github.com/yamahuser/mhfz-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/4/48/Monster_Hunter_Frontier.jpg" width="160" alt="yamahuser/mhfz-decomp"></a></td><td><a href="https://github.com/yamahuser/mhfz-decomp"><b>mhfz-decomp</b></a><br><sub>yamahuser</sub></td><td>針對《魔物獵人前線Z》線上客戶端的逆向工程：整理函式名稱、規格和輔助工具。不包含卡普空的原始程式碼。</td></tr>
<tr><td><a href="https://github.com/sirgwain/stars-decompile"><img src="images/stars-decompile-og.png" width="160" alt="sirgwain/stars-decompile"></a></td><td><a href="https://github.com/sirgwain/stars-decompile"><b>stars-decompile</b></a><br><sub>sirgwain</sub></td><td>有人正在從二進位和除錯符號裡把老舊的 Windows Stars! 4X 策略遊戲逆向出來，用現代 C 重寫，讓它能重新跑起來。</td></tr>
<tr><td><a href="https://github.com/Jstar269/LBP-PSP-Decomp"><img src="images/lbp-psp-decomp-og.jpg" width="160" alt="LBP-PSP-Decomp"></a></td><td><a href="https://github.com/Jstar269/LBP-PSP-Decomp"><b>LBP-PSP-Decomp</b></a></td><td>對閉源的《小小大星球》PSP 版的匹配反編譯：把遊戲程式碼還原成能編譯回原版逐位元組一致的 C/C++。只有源碼，需要你自己的光碟。</td></tr>
<tr><td><a href="https://github.com/awkto/deadly-tide-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/6/69/Deadly_Tide_Cover.jpg" width="160" alt="awkto/deadly-tide-decomp"></a></td><td><a href="https://github.com/awkto/deadly-tide-decomp"><b>deadly-tide-decomp</b></a><br><sub>awkto</sub></td><td>對 1996 年閉源遊戲《致命潮汐》做的逆向工程，以及用現代 WebAssembly 重寫的實作。不包含任何原版遊戲資料。</td></tr>
<tr><td><a href="https://github.com/LuckyLuke00/sadx-decomp"><img src="images/sadx-decomp.png" width="160" alt="LuckyLuke00/sadx-decomp"></a></td><td><a href="https://github.com/LuckyLuke00/sadx-decomp"><b>sadx-decomp</b></a><br><sub>LuckyLuke00</sub></td><td>對閉源的 2014 年 Steam 版《音速小子大冒險 DX》進行的匹配反編譯，目標是機器碼逐位元組一致。</td></tr>
<tr><td><a href="https://github.com/dudhasch/ff7-pc-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/c/c2/Final_Fantasy_VII_Box_Art.jpg" width="160" alt="dudhasch/ff7-pc-decomp"></a></td><td><a href="https://github.com/dudhasch/ff7-pc-decomp"><b>ff7-pc-decomp</b></a><br><sub>dudhasch</sub></td><td>把1998年閉源PC版《最終幻想7》用C/C++從零重建，能用當年的編譯工具鏈生成與原版逐位元組一致的 ff7.exe。</td></tr>
<tr><td><a href="https://github.com/OpenSCCT/scct-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/1/17/Tom_Clancy%27s_Splinter_Cell_-_Chaos_Theory_Coverart.png" width="160" alt="OpenSCCT/scct-decomp"></a></td><td><a href="https://github.com/OpenSCCT/scct-decomp"><b>scct-decomp</b></a><br><sub>OpenSCCT</sub></td><td>把閉源的《细胞分裂：混沌理論》（PC 與 PS2 版）還原成可讀的 C/C++，編譯出來的位元組和原版一模一樣。</td></tr>
<tr><td><a href="https://github.com/LostArtefacts/tr01"><img src="https://opengraph.githubassets.com/c3468ed1535c650ff7a109a6497529f084b0a6421f089b4a5fa835a2069a851a/LostArtefacts/tr01" width="160" alt="LostArtefacts/tr01"></a></td><td><a href="https://github.com/LostArtefacts/tr01"><b>tr01</b></a><br><sub>LostArtefacts</sub></td><td>對 1996 年 DOS 版《古墓奇兵》做匹配反編譯，讓 C 和組合語言能編譯回原版 TOMB.EXE 的精確位元組</td></tr>
<tr><td><a href="https://github.com/bmbelo87/decomp-it-up-Perfect-Collection"><img src="https://raw.githubusercontent.com/bmbelo87/decomp-it-up-Perfect-Collection/main/LogoIA.png" width="160" alt="bmbelo87/decomp-it-up-Perfect-Collection"></a></td><td><a href="https://github.com/bmbelo87/decomp-it-up-Perfect-Collection"><b>decomp-it-up-Perfect-Collection</b></a><br><sub>bmbelo87</sub></td><td>從零用 C 重寫了閉源的 DOS 版《Pump It Up Perfect Collection》（2000 年 PIU.EXE），玩起來和原版一樣。</td></tr>
<tr><td><a href="https://github.com/smokingonthatgeorgebush/morrowind-decomp"><img src="images/morrowind-decomp-og.png" width="160" alt="smokingonthatgeorgebush/morrowind-decomp"></a></td><td><a href="https://github.com/smokingonthatgeorgebush/morrowind-decomp"><b>morrowind-decomp</b></a><br><sub>smokingonthatgeorgebush</sub></td><td>逐函式匹配反編譯，把《上古卷軸3：晨風》的 C++ 原始碼重建到與原版執行檔位元組級一致。</td></tr>
<tr><td><a href="https://github.com/LostArtefacts/tr04"><img src="https://upload.wikimedia.org/wikipedia/en/a/aa/Tomb_Raider_-_The_Last_Revelation.png" width="160" alt="LostArtefacts/tr04"></a></td><td><a href="https://github.com/LostArtefacts/tr04"><b>tr04</b></a><br><sub>LostArtefacts</sub></td><td>對閉源Windows遊戲《古墓麗影4：最後的啟示》（1999）做匹配反編譯。在Linux上用Wine和原版MSVC 6編譯並驗證。需要自備遊戲。</td></tr>
<tr><td><a href="https://github.com/ComfyShorts/Carnage-Heart-EXA-Decomp"><img src="https://www.artdink.co.jp/japanese/title/che/img/product_umd.jpg" width="160" alt="ComfyShorts/Carnage-Heart-EXA-Decomp"></a></td><td><a href="https://github.com/ComfyShorts/Carnage-Heart-EXA-Decomp"><b>Carnage-Heart-EXA-Decomp</b></a><br><sub>ComfyShorts</sub></td><td>把閉源的 PSP 遊戲《Carnage Heart EXA》反編譯成原始碼。需要自備轉儲。</td></tr>
<tr><td>—</td><td><a href="https://github.com/vital101/crystal-caves"><b>Crystal Caves clean-room decomp</b></a></td><td>從零重寫了 1991 年 Apogee 的共享版遊戲《水晶洞穴》，做成純 C 和 WebAssembly，逐幀和原版一致。</td></tr>
<tr><td><a href="https://github.com/mdonaberger/hwh-decompiled"><img src="images/hwh-decompiled.png" width="160" alt="Hollywood High decompiled"></a></td><td><a href="https://github.com/mdonaberger/hwh-decompiled"><b>Hollywood High decompiled</b></a></td><td>面向保存的《好萊塢高中》（1996 教育遊戲，Theatrix Interactive）反編譯與靜態重編譯。可在現代系統原生運行。</td></tr>
<tr><td>—</td><td><a href="https://github.com/b63691816-beep/Spore-Decomp"><b>Spore decompilation</b></a></td><td>社群專案，正在從二進位檔還原 2008 年遊戲《孢子》的原始碼，目標是做出能對上的 C++ 反編譯。</td></tr>
<tr><td><a href="https://github.com/albovsky/nd-blackmoor-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/7/7e/Curse_of_Blackmoor_Manor_Coverart.png" width="160" alt="albovsky/nd-blackmoor-decomp"></a></td><td><a href="https://github.com/albovsky/nd-blackmoor-decomp"><b>nd-blackmoor-decomp</b></a><br><sub>albovsky</sub></td><td>把 PC 冒險遊戲《南希·德魯：布萊克摩爾莊園的詛咒》的可執行檔反編譯重建成匹配的原生 C 程式碼，並提供 macOS ARM64 移植。</td></tr>
<tr><td><a href="https://github.com/RangerXT/terminator-1991-decomp"><img src="https://opengraph.githubassets.com/1/RangerXT/terminator-1991-decomp" width="160" alt="RangerXT/terminator-1991-decomp"></a></td><td><a href="https://github.com/RangerXT/terminator-1991-decomp"><b>terminator-1991-decomp</b></a><br><sub>RangerXT</sub></td><td>一個免費開源的閉源《魔鬼終結者》（1991年DOS遊戲）完整C語言反編譯。每個例程都在模擬器中對照原版驗證過。不含遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/smurflabs/league_decomp"><img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/d/d8/League_of_Legends_2019_vector.svg/960px-League_of_Legends_2019_vector.svg.png" width="160" alt="smurflabs/league_decomp"></a></td><td><a href="https://github.com/smurflabs/league_decomp"><b>league_decomp</b></a><br><sub>smurflabs</sub></td><td>把舊版《英雄聯盟》客戶端（4.20 補丁）的二進位還原成逐位元組匹配的 C/C++ 原始碼。CC0 協議。</td></tr>
<tr><td><a href="https://github.com/Syn34/openTIT"><img src="https://upload.wikimedia.org/wikipedia/en/4/40/Sly_Cooper_-_Thieves_in_Time_Cover_Art.jpg" width="160" alt="Syn34/openTIT"></a></td><td><a href="https://github.com/Syn34/openTIT"><b>openTIT</b></a><br><sub>Syn34</sub></td><td>把 PS3 遊戲《Sly Cooper: Thieves in Time》的程式碼還原成可讀的 C++，目標是能在 PC 上編譯執行。進度約 29%。沒有遊戲資料。</td></tr>
<tr><td><a href="https://github.com/biggestsonicfan/vf2-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/0/01/Virtua-fighter-2-box.jpg" width="160" alt="Virtua Fighter 2 decomp"></a></td><td><a href="https://github.com/biggestsonicfan/vf2-decomp"><b>Virtua Fighter 2 decomp</b></a></td><td>從零重寫 Virtua Fighter 2 的乾淨室 C 程式碼，從世嘉 Model 2 的原始程式還原遊戲邏輯。</td></tr>
<tr><td><a href="https://github.com/Torisutan/racers2-pc-decomp"><img src="https://opengraph.githubassets.com/1/Torisutan/racers2-pc-decomp" width="160" alt="Torisutan/racers2-pc-decomp"></a></td><td><a href="https://github.com/Torisutan/racers2-pc-decomp"><b>racers2-pc-decomp</b></a><br><sub>Torisutan</sub></td><td>從零開始反編譯閉源的電腦版《樂高賽車 2》，目標是重新編譯後跟原版二進位完全一致。</td></tr>
<tr><td>—</td><td><a href="https://github.com/UniqueName54321/gd1recomp"><b>gd1recomp</b></a><br><sub>UniqueName54321</sub></td><td>把 Android 版幾何衝刺（Geometry Dash）1.0 的二進位檔還原成可驗證的 C++ 原始碼，做到逐位元組一致（不是可玩的移植版）。</td></tr>
<tr><td>—</td><td><a href="https://github.com/RobinDigitalPro/yr-1001-decomp"><b>yr-1001-decomp</b></a><br><sub>RobinDigitalPro</sub></td><td>把 Steam 版《命令與征服：尤里的復仇》1.001 的 exe 還原成可讀的 C++ 原始碼，編譯出來和原版逐位元組一致。</td></tr>
</table>

</details>


#### 重製 / 移植

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/OpenRA/OpenRA"><img src="https://www.openra.net/images/news/20260222-generators.gif" width="160" alt="OpenRA/OpenRA"></a></td><td><a href="https://github.com/OpenRA/OpenRA"><b>OpenRA</b></a><br><sub>OpenRA</sub></td><td>為現代連線對戰重建的經典終極動員令</td></tr>
<tr><td><a href="https://github.com/OpenRCT2/OpenRCT2"><img src="https://github.com/user-attachments/assets/fa893cc8-1484-4751-94be-4ead00a6c8f9" width="160" alt="OpenRCT2/OpenRCT2"></a></td><td><a href="https://github.com/OpenRCT2/OpenRCT2"><b>OpenRCT2</b></a><br><sub>OpenRCT2</sub></td><td>開源版 RollerCoaster Tycoon 2，在現代系統上繼續執行</td></tr>
<tr><td><a href="https://github.com/SFTtech/openage"><img src="https://upload.wikimedia.org/wikipedia/en/5/56/Age_of_Empires_II_-_The_Age_of_Kings_Coverart.png" width="160" alt="SFTtech/openage"></a></td><td><a href="https://github.com/SFTtech/openage"><b>openage</b></a><br><sub>SFTtech</sub></td><td>帝國時代 2 及其他 RTS 的開源引擎重實現</td></tr>
<tr><td><a href="https://github.com/OpenTTD/OpenTTD"><img src="https://upload.wikimedia.org/wikipedia/commons/b/ba/OpenTTD-15.3-en.png" width="160" alt="OpenTTD/OpenTTD"></a></td><td><a href="https://github.com/OpenTTD/OpenTTD"><b>OpenTTD</b></a><br><sub>OpenTTD</sub></td><td>開源版 Transport Tycoon，至今仍持續更新</td></tr>
<tr><td><a href="https://github.com/OpenMW/openmw"><img src="https://upload.wikimedia.org/wikipedia/commons/9/9e/OpenMW_with_example_suit_2.png" width="160" alt="OpenMW/openmw"></a></td><td><a href="https://github.com/OpenMW/openmw"><b>openmw</b></a><br><sub>OpenMW</sub></td><td>在現代開源引擎上玩 Morrowind</td></tr>
<tr><td><a href="https://github.com/CorsixTH/CorsixTH"><img src="https://upload.wikimedia.org/wikipedia/en/2/26/Theme_Hospital.front_cover.jpg" width="160" alt="CorsixTH/CorsixTH"></a></td><td><a href="https://github.com/CorsixTH/CorsixTH"><b>CorsixTH</b></a><br><sub>CorsixTH</sub></td><td>《主題醫院》的開源重實現，可在現代系統上執行。需要原版遊戲資料，不附帶受版權保護的資源。</td></tr>
<tr><td><a href="https://github.com/Interkarma/daggerfall-unity"><img src="https://github.com/Interkarma/daggerfall-unity/assets/10426244/4f176f9d-6332-47b3-a4d7-317ed8d6b38b" width="160" alt="Interkarma/daggerfall-unity"></a></td><td><a href="https://github.com/Interkarma/daggerfall-unity"><b>daggerfall-unity</b></a><br><sub>Interkarma</sub></td><td>以 Unity 重現的 Daggerfall（讀取你自己的遊戲資料）</td></tr>
<tr><td><a href="https://github.com/scummvm/scummvm"><img src="https://www.scummvm.org/data/screenshots/prince/prince/prince_win_en_1_3_full.png" width="160" alt="scummvm/scummvm"></a></td><td><a href="https://github.com/scummvm/scummvm"><b>scummvm</b></a><br><sub>scummvm</sub></td><td>在幾乎任何裝置上玩經典點擊式冒險遊戲</td></tr>
<tr><td><a href="https://github.com/OpenXcom/OpenXcom"><img src="https://opengraph.githubassets.com/1/OpenXcom/OpenXcom" width="160" alt="OpenXcom/OpenXcom"></a></td><td><a href="https://github.com/OpenXcom/OpenXcom"><b>OpenXcom</b></a><br><sub>OpenXcom</sub></td><td>在現代開源引擎上玩初代 UFO / X-COM</td></tr>
<tr><td><a href="https://github.com/perfect-dark-pc-port/perfect_dark"><img src="https://upload.wikimedia.org/wikipedia/en/3/32/Perfect_dark_box.jpg" width="160" alt="perfect-dark-pc-port/perfect_dark"></a></td><td><a href="https://github.com/perfect-dark-pc-port/perfect_dark"><b>perfect_dark</b></a><br><sub>perfect-dark-pc-port</sub></td><td>在 PC 上原生執行 Perfect Dark（ROM 需自備）</td></tr>
<tr><td><a href="https://github.com/ZeldaWWHDRecomp/ZeldaWWHDRecomp"><img src="https://opengraph.githubassets.com/1e02dc858b2318a3b34805bcc53362be09927d7cf64d66834b3f9bc1afb531ad/ZeldaWWHDRecomp/ZeldaWWHDRecomp" width="160" alt="ZeldaWWHDRecomp/ZeldaWWHDRecomp"></a></td><td><a href="https://github.com/ZeldaWWHDRecomp/ZeldaWWHDRecomp"><b>ZeldaWWHDRecomp</b></a><br><sub>ZeldaWWHDRecomp</sub></td><td>靜態重編譯專案，把《薩爾達傳說：風之杖 HD》帶到現代 PC 上。</td></tr>
<tr><td><a href="https://github.com/Try/OpenGothic"><img src="https://repository-images.githubusercontent.com/165291205/4e9ba700-3269-11ea-8bcf-92fabf93b98a" width="160" alt="Try/OpenGothic"></a></td><td><a href="https://github.com/Try/OpenGothic"><b>OpenGothic</b></a><br><sub>Try</sub></td><td>開源重寫的《哥特王朝 2：夜之鴉》遊戲引擎。</td></tr>
<tr><td><a href="https://github.com/dkfans/keeperfx"><img src="https://upload.wikimedia.org/wikipedia/en/4/4b/Dungkeep.jpg" width="160" alt="dkfans/keeperfx"></a></td><td><a href="https://github.com/dkfans/keeperfx"><b>keeperfx</b></a><br><sub>dkfans</sub></td><td>《地下城守護者》的開源重製與粉絲擴充，起步於反編譯。需要原版遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/JonathanDC64/Soulbrandt"><img src="https://opengraph.githubassets.com/1/JonathanDC64/Soulbrandt" width="160" alt="JonathanDC64/Soulbrandt"></a></td><td><a href="https://github.com/JonathanDC64/Soulbrandt"><b>Soulbrandt</b></a><br><sub>JonathanDC64</sub></td><td>把 2009 年 PS3 上的動作 RPG《Demon&#x27;s Souls》透過靜態重編譯做成原生 PC 版，不用模擬器就能跑。需要自備遊戲。</td></tr>
<tr><td><a href="https://github.com/julianxhokaxhiu/FFNx"><img src="https://raw.githubusercontent.com/julianxhokaxhiu/FFNx/master/.screens/ff7.png" width="160" alt="julianxhokaxhiu/FFNx"></a></td><td><a href="https://github.com/julianxhokaxhiu/FFNx"><b>FFNx</b></a><br><sub>julianxhokaxhiu</sub></td><td>PC 版 FF7/FF8 的現代驅動程式與 Mod 平台</td></tr>
</table>

<details>
<summary>查看此分類的所有專案 (+58)</summary>

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/AksharDP/xc2-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/4/4a/Xenoblade_Chronicles_2.jpg" width="160" alt="AksharDP/xc2-recomp"></a></td><td><a href="https://github.com/AksharDP/xc2-recomp"><b>xc2-recomp</b></a><br><sub>AksharDP</sub></td><td>從零重寫的任天堂Switch遊戲《異度神劍2》的免費開源Windows原生版。用你自己的遊戲dump靜態重編譯成原生程式，配Vulkan渲染器。</td></tr>
<tr><td><a href="https://github.com/slaterain/nv-rs"><img src="https://upload.wikimedia.org/wikipedia/commons/4/43/Free_depiction_of_the_Fallout_New_Vegas_Xbox_360_box_art_%28cropped%29.png" width="160" alt="nv-rs"></a></td><td><a href="https://github.com/slaterain/nv-rs"><b>nv-rs</b></a></td><td>用現代Rust從零重寫閉源的異塵餘生：新維加斯，盡量玩起來跟原版一模一樣，但變成64位引擎。需要自己的遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/tmcleroy/cps2recomp"><img src="images/cps2recomp-card.png" width="160" alt="tmcleroy/cps2recomp"></a></td><td><a href="https://github.com/tmcleroy/cps2recomp"><b>cps2recomp</b></a><br><sub>tmcleroy</sub></td><td>透過靜態重編譯做成的卡普空 CPS-2 街機遊戲（街頭霸王 Alpha 2 等）非官方原生 PC 移植版。需自備 ROM。</td></tr>
<tr><td><a href="https://github.com/pablocpas/OpenCMR2"><img src="https://upload.wikimedia.org/wikipedia/en/9/9e/Colin_McRae_Rally_2_cover.jpg" width="160" alt="pablocpas/OpenCMR2"></a></td><td><a href="https://github.com/pablocpas/OpenCMR2"><b>OpenCMR2</b></a><br><sub>pablocpas</sub></td><td>基於匹配反編譯，把 2000 年閉源 PC 遊戲《柯林麥克雷拉力賽 2.0》（Colin McRae Rally 2.0）做成現代多平台原生移植，用 SDL3 替換了老的 DirectX。需要自備遊戲檔案。</td></tr>
<tr><td>—</td><td><a href="https://github.com/BLSNCVS/Castlevania-Grimoire-of-Souls-Recomp"><b>Castlevania-Grimoire-of-Souls-Recomp</b></a><br><sub>BLSNCVS</sub></td><td>把 Apple Arcade / macOS 版的《惡魔城：靈魂魔典》做成原生 Windows 程式，不用模擬器就能玩，需要自己的遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/OpenIGI/OpenIGI"><img src="https://upload.wikimedia.org/wikipedia/en/f/fe/Project_I.G.I._I%27m_Going_In_%28cover%29.jpg" width="160" alt="OpenIGI/OpenIGI"></a></td><td><a href="https://github.com/OpenIGI/OpenIGI"><b>OpenIGI</b></a><br><sub>OpenIGI</sub></td><td>用 C# 從零重寫的 Project I.G.I. 和 I.G.I. 2 遊戲引擎免費開源版。讀取你自己正版遊戲安裝裡的原版關卡和腳本，並加上現代渲染。</td></tr>
<tr><td><a href="https://github.com/fallout2-ce/fallout2-ce"><img src="https://raw.githubusercontent.com/fallout2-ce/fallout2-ce/main/docs/images/two-column-inventory.jpg" width="160" alt="fallout2-ce/fallout2-ce"></a></td><td><a href="https://github.com/fallout2-ce/fallout2-ce"><b>fallout2-ce</b></a><br><sub>fallout2-ce</sub></td><td>在現代系統上玩異塵餘生 2（讀取你自己的遊戲資料）</td></tr>
<tr><td><a href="https://github.com/cheviman/outrunners-port"><img src="https://upload.wikimedia.org/wikipedia/en/7/76/OutRunners.jpg" width="160" alt="cheviman/outrunners-port"></a></td><td><a href="https://github.com/cheviman/outrunners-port"><b>outrunners-port</b></a><br><sub>cheviman</sub></td><td>基於逐位元組匹配的 C 反編譯，把 1992 年世嘉街機遊戲《OutRunners》移植成原生 PC 和主機版本。需要自己提供 ROM。</td></tr>
<tr><td><a href="https://github.com/bhuiyah/ff7-recomp-android"><img src="images/ff7-android-og.png" width="160" alt="bhuiyah/ff7-recomp-android"></a></td><td><a href="https://github.com/bhuiyah/ff7-recomp-android"><b>ff7-recomp-android</b></a><br><sub>bhuiyah</sub></td><td>把閉源的《最終幻想 VII》Steam 版透過在裝置上翻譯 PC 可執行檔，做成原生安卓應用，帶現代渲染器和模組支援，用自己的遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/mr-finster/vf3-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/8/85/Virtua_Fighter_3_flyer.jpg" width="160" alt="mr-finster/vf3-recomp"></a></td><td><a href="https://github.com/mr-finster/vf3-recomp"><b>vf3-recomp</b></a><br><sub>mr-finster</sub></td><td>把 1996 年閉源的世嘉 Model 3 街機遊戲《VR 戰士 3》（Virtua Fighter 3）的 PowerPC 程式靜態重編譯成原生 PC 程式碼，支援最高 6 倍解析度和 120 幀。需要自備 ROM。</td></tr>
<tr><td><a href="https://github.com/axx0/Civ2-clone"><img src="https://opengraph.githubassets.com/7dfdf9294fa6d4c34a64ff75b01b2dbc9c07f2d8e17ecc743a1aadd801d6ba99/axx0/Civ2-clone" width="160" alt="axx0/Civ2-clone"></a></td><td><a href="https://github.com/axx0/Civ2-clone"><b>Civ2-clone</b></a><br><sub>axx0</sub></td><td>從零重寫的免費開源《文明II》重製版，用 C# 寫的策略遊戲</td></tr>
<tr><td><a href="https://github.com/Mava-b/folklore-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/d/de/Folklore_%28videogame%29_boxart.jpg" width="160" alt="Mava-b/folklore-decomp"></a></td><td><a href="https://github.com/Mava-b/folklore-decomp"><b>folklore-decomp</b></a><br><sub>Mava-b</sub></td><td>把 2007 年 PS3 遊戲《Folklore》靜態重編譯成可在 Windows 上原生執行的版本（支援 60 幀、超寬螢幕）</td></tr>
<tr><td><a href="https://github.com/gminustwo/RondoRecomp"><img src="https://opengraph.githubassets.com/1/gminustwo/RondoRecomp" width="160" alt="gminustwo/RondoRecomp"></a></td><td><a href="https://github.com/gminustwo/RondoRecomp"><b>RondoRecomp</b></a><br><sub>gminustwo</sub></td><td>把經典的 PC Engine 遊戲《惡魔城：血之輪迴》靜態重編譯成原生 Windows 或 Linux 程式，你提供自己的光碟映像即可。支援倒帶、存檔和 RetroAchievements。</td></tr>
<tr><td><a href="https://github.com/bhuiyah/infamous2-recomp"><img src="images/infamous2-recomp.png" width="160" alt="bhuiyah/infamous2-recomp"></a></td><td><a href="https://github.com/bhuiyah/infamous2-recomp"><b>infamous2-recomp</b></a><br><sub>bhuiyah</sub></td><td>把 PS3 上的《inFamous 2》遊戲翻譯成能直接在 Windows 電腦上跑的原生程式，不用模擬器。你需要自己有遊戲光碟和更新。</td></tr>
<tr><td><a href="https://github.com/Moxnatiy/OpenBattlefield2"><img src="https://raw.githubusercontent.com/Moxnatiy/OpenBattlefield2/master/docs/screenshots/menu-main.png" width="160" alt="Moxnatiy/OpenBattlefield2"></a></td><td><a href="https://github.com/Moxnatiy/OpenBattlefield2"><b>OpenBattlefield2</b></a><br><sub>Moxnatiy</sub></td><td>戰地風雲 2 引擎的 C++20 淨室重寫（讀取你自己的遊戲檔案）</td></tr>
<tr><td><a href="https://github.com/vahokif/I26"><img src="https://upload.wikimedia.org/wikipedia/en/b/b3/Interstate_%2776_Coverart.png" width="160" alt="vahokif/I26"></a></td><td><a href="https://github.com/vahokif/I26"><b>I26</b></a><br><sub>vahokif</sub></td><td>用 Godot 從零重寫的 1997 年汽車戰鬥遊戲 Interstate &#x27;76，支援現代畫面和多人連線。</td></tr>
<tr><td><a href="https://github.com/OpenReliant/openreliant"><img src="https://opengraph.githubassets.com/fb57741559b03427ef4d7964c66f66ce6d1414f53da1d5e6ef67f667d117b20b/OpenReliant/openreliant" width="160" alt="OpenReliant/openreliant"></a></td><td><a href="https://github.com/OpenReliant/openreliant"><b>openreliant</b></a><br><sub>OpenReliant</sub></td><td>用現代電腦玩 2000 年的太空戰鬥遊戲《星際航線》：從零重寫的引擎，使用你自己的遊戲檔案，支援高解析度和模組。</td></tr>
<tr><td><a href="https://github.com/Karlos-fr/fun-tracks-recomp-releases"><img src="https://raw.githubusercontent.com/Karlos-fr/fun-tracks-recomp-releases/main/video/fun_tracks_recomp_trailer.jpg" width="160" alt="Karlos-fr/fun-tracks-recomp-releases"></a></td><td><a href="https://github.com/Karlos-fr/fun-tracks-recomp-releases"><b>fun-tracks-recomp-releases</b></a><br><sub>Karlos-fr</sub></td><td>閉源 1997 年遊戲《Fun Tracks》的反編譯與重編譯多平台（Windows、Android）發布。需要原版遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/Atlantean98/Alien-Trilogy-Remastered"><img src="images/alien-trilogy-remastered.png" width="160" alt="Alien Trilogy: Remastered"></a></td><td><a href="https://github.com/Atlantean98/Alien-Trilogy-Remastered"><b>Alien Trilogy: Remastered</b></a></td><td>從零重寫的免費開源原生 Windows 版《異形三部曲》（1996 FPS），遊戲邏輯從原可執行檔中還原。需自備 PS1 光碟。</td></tr>
<tr><td><a href="https://github.com/PQMarine/UnderworldRevisited"><img src="https://opengraph.githubassets.com/1/PQMarine/UnderworldRevisited" width="160" alt="PQMarine/UnderworldRevisited"></a></td><td><a href="https://github.com/PQMarine/UnderworldRevisited"><b>UnderworldRevisited</b></a><br><sub>PQMarine</sub></td><td>用 Unity 從零重寫了 1992 年的經典地牢 RPG《Ultima Underworld: The Stygian Abyss》，可以用你自己的遊戲資料完整遊玩。</td></tr>
<tr><td><a href="https://github.com/oliverjessner/OpenEmperor"><img src="https://upload.wikimedia.org/wikipedia/en/8/85/Emperor_-_Rise_of_the_Middle_Kingdom_Coverart.jpg" width="160" alt="oliverjessner/OpenEmperor"></a></td><td><a href="https://github.com/oliverjessner/OpenEmperor"><b>OpenEmperor</b></a><br><sub>oliverjessner</sub></td><td>從零重寫的開源《皇帝：龍之崛起》城市建造遊戲引擎，用 C++20 和 SDL3 寫的乾淨室重實現，優先支援蘋果晶片 macOS。需要自己的原版遊戲資料。</td></tr>
<tr><td><a href="https://github.com/AsyncFinn/rook"><img src="https://opengraph.githubassets.com/1/AsyncFinn/rook" width="160" alt="AsyncFinn/rook"></a></td><td><a href="https://github.com/AsyncFinn/rook"><b>rook</b></a><br><sub>AsyncFinn</sub></td><td>以 Rust 寫成的 Roblox 相容引擎，對照 Studio 測試</td></tr>
<tr><td><a href="https://github.com/PocketLucho/Virtua-Tennis---Recompilation"><img src="https://upload.wikimedia.org/wikipedia/en/2/2b/Virtua_Tennis_logo.png" width="160" alt="PocketLucho/Virtua-Tennis---Recompilation"></a></td><td><a href="https://github.com/PocketLucho/Virtua-Tennis---Recompilation"><b>Virtua-Tennis---Recompilation</b></a><br><sub>PocketLucho</sub></td><td>用靜態重編譯把街機《VR網球》和《VR網球2》（Sega NAOMI）做成能在 Windows 和 Linux 上原生執行的版本。需要自己的 ROM。</td></tr>
<tr><td><a href="https://github.com/a-barzanti/ai-rebuilds">預覽暫時無法顯示 · 查看原始專案</a></td><td><a href="https://github.com/a-barzanti/ai-rebuilds"><b>ai-rebuilds</b></a><br><sub>a-barzanti</sub></td><td>被遺棄的老遊戲重回瀏覽器，不含任何原版檔案</td></tr>
<tr><td><a href="https://github.com/ccbury/MGSPOStaticRecomp"><img src="https://upload.wikimedia.org/wikipedia/en/d/d2/Metal_Gear_Solid_Portable_Ops_cover.jpg" width="160" alt="ccbury/MGSPOStaticRecomp"></a></td><td><a href="https://github.com/ccbury/MGSPOStaticRecomp"><b>MGSPOStaticRecomp</b></a><br><sub>ccbury</sub></td><td>把 PSP 遊戲《合金裝備：掌上行動》靜態重編譯成原生 Windows 程式，不用模擬器就能跑。目前已經能進遊戲。</td></tr>
<tr><td><a href="https://github.com/egeozcan/glasnost"><img src="images/glasnost-og.png" width="160" alt="egeozcan/glasnost"></a></td><td><a href="https://github.com/egeozcan/glasnost"><b>glasnost</b></a><br><sub>egeozcan</sub></td><td>一個免費開源的潔淨室引擎重製，讓你用自己擁有的遊戲檔案在瀏覽器或桌面端玩《命令與征服：尤里的復仇》。</td></tr>
<tr><td><a href="https://github.com/sunkpoet-lang/SUNSET-RIDERS-RECOMP"><img src="https://upload.wikimedia.org/wikipedia/en/a/a1/Sunset_Riders_Arcade_Flyer.png" width="160" alt="sunkpoet-lang/SUNSET-RIDERS-RECOMP"></a></td><td><a href="https://github.com/sunkpoet-lang/SUNSET-RIDERS-RECOMP"><b>SUNSET-RIDERS-RECOMP</b></a><br><sub>sunkpoet-lang</sub></td><td>科樂美1991年街機《日落騎士》的實驗性PC移植，支援四人本地遊戲。完整靜態重編譯仍在進行中。自備ROM。</td></tr>
<tr><td><a href="https://github.com/ectrc/dishonoredrecompiled"><img src="https://upload.wikimedia.org/wikipedia/en/6/65/Dishonored_box_art_Bethesda.jpg" width="160" alt="ectrc/dishonoredrecompiled"></a></td><td><a href="https://github.com/ectrc/dishonoredrecompiled"><b>dishonoredrecompiled</b></a><br><sub>ectrc</sub></td><td>用Claude AI代理從原版Win32可執行檔重建了2012年PC遊戲《恥辱》（Dishonored），能進主選單並玩開頭任務；需要你自己擁有的遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/nynjardin/motorstorm-apocalypse-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/e/e2/MotorStorm_Apocalypse.png" width="160" alt="nynjardin/motorstorm-apocalypse-recomp"></a></td><td><a href="https://github.com/nynjardin/motorstorm-apocalypse-recomp"><b>motorstorm-apocalypse-recomp</b></a><br><sub>nynjardin</sub></td><td>用靜態重編譯把閉源的 PS3 版《摩托風暴：天啟》變成可以在 Windows 上原生執行的程式（需自備光碟和韌體）。</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th08-web"><img src="https://raw.githubusercontent.com/N0zoM1z0/th08-web/main/resources/th08-web-social-preview.jpg" width="160" alt="N0zoM1z0/th08-web"></a></td><td><a href="https://github.com/N0zoM1z0/th08-web"><b>th08-web</b></a><br><sub>N0zoM1z0</sub></td><td>在瀏覽器裡玩永夜抄，以 th08 重建版為基礎</td></tr>
<tr><td><a href="https://github.com/tallowmere/free-heroes4"><img src="https://upload.wikimedia.org/wikipedia/en/c/cc/Heroes_of_Might_and_Magic_IV_box.jpg" width="160" alt="tallowmere/free-heroes4"></a></td><td><a href="https://github.com/tallowmere/free-heroes4"><b>free-heroes4</b></a><br><sub>tallowmere</sub></td><td>魔法門之英雄無敵 IV 的 C++23 新引擎（讀取你的 GOG 檔案）</td></tr>
<tr><td>—</td><td><a href="https://github.com/mashed-reverse-engineering/MFL-recomp"><b>Mashed: Fully Loaded recomp</b></a></td><td>把 2004 年 PC 賽車遊戲《Mashed: Fully Loaded》用可讀的 C 重新編譯出來，在現代 Windows 上能乾淨運行。</td></tr>
<tr><td>—</td><td><a href="https://github.com/Decomp-And-Recomp/Call-Of-Mini-Squad"><b>Call of Mini Squad</b></a></td><td>把 Call of Mini Squad 重新編譯成 Unity 專案，讓它能在 PC 上執行和修改。</td></tr>
<tr><td><a href="https://github.com/ucodia/desktop-games-nostalgia"><img src="https://raw.githubusercontent.com/ucodia/desktop-games-nostalgia/main/docs/demo.gif" width="160" alt="ucodia/desktop-games-nostalgia"></a></td><td><a href="https://github.com/ucodia/desktop-games-nostalgia"><b>desktop-games-nostalgia</b></a><br><sub>ucodia</sub></td><td>再砸一次桌面：Gemtree 2000 年的小玩具登上 macOS 和網頁</td></tr>
<tr><td>—</td><td><a href="https://github.com/master4824/gta4-reversed"><b>gta4-reversed</b></a><br><sub>master4824</sub></td><td>從零重寫《俠盜獵車手IV》（PC版）的C++20插件，注入真實遊戲並逐個替換函式。需要自己擁有遊戲副本。</td></tr>
<tr><td><a href="https://github.com/OpenRsG/GunZRs"><img src="https://raw.githubusercontent.com/OpenRsG/GunZRs/main/docs/media/menu.jpg" width="160" alt="OpenRsG/GunZRs"></a></td><td><a href="https://github.com/OpenRsG/GunZRs"><b>GunZRs</b></a><br><sub>OpenRsG</sub></td><td>GunZ: The Duel 以 Rust + Bevy 重生</td></tr>
<tr><td><a href="https://github.com/XDD0043/dotd-decomp"><img src="https://opengraph.githubassets.com/1/XDD0043/dotd-decomp" width="160" alt="XDD0043/dotd-decomp"></a></td><td><a href="https://github.com/XDD0043/dotd-decomp"><b>dotd-decomp</b></a><br><sub>XDD0043</sub></td><td>把 PS3 上的《神龍戰士：黎明巨龍》從零重做成行為完全一樣的免費版本，可以在 Windows 或網頁瀏覽器裡執行。</td></tr>
<tr><td><a href="https://github.com/tuunanet/rea-ski-or-die-reconstruction"><img src="https://raw.githubusercontent.com/tuunanet/rea-ski-or-die-reconstruction/main/docs/snowball-war.gif" width="160" alt="tuunanet/rea-ski-or-die-reconstruction"></a></td><td><a href="https://github.com/tuunanet/rea-ski-or-die-reconstruction"><b>rea-ski-or-die-reconstruction</b></a><br><sub>tuunanet</sub></td><td>Ski or Die 的雪球大戰，以 Rust + SDL2 重製（素材需自備）</td></tr>
<tr><td><a href="https://github.com/simonizer2409/EverybodysTennis-Recomp"><img src="https://upload.wikimedia.org/wikipedia/en/e/e3/Everybodys_Tennis_PSP.jpg" width="160" alt="simonizer2409/EverybodysTennis-Recomp"></a></td><td><a href="https://github.com/simonizer2409/EverybodysTennis-Recomp"><b>EverybodysTennis-Recomp</b></a><br><sub>simonizer2409</sub></td><td>把 PSP 遊戲《大家一起打網球》（北美叫 Hot Shots Tennis）變成能在 Windows 上直接執行的程式，支援更高解析度和本地雙人對戰。需要自己的光碟映像。</td></tr>
<tr><td><a href="https://github.com/open-conche/OpenConche"><img src="https://upload.wikimedia.org/wikipedia/en/7/7d/Chocolatier_logo_big_splash.jpg" width="160" alt="open-conche/OpenConche"></a></td><td><a href="https://github.com/open-conche/OpenConche"><b>OpenConche</b></a><br><sub>open-conche</sub></td><td>從零重寫的免費開源引擎，能在現代電腦上執行那些閉源的巧克力商人經營遊戲《Chocolatier》系列。你需要自己準備原版遊戲資源。</td></tr>
<tr><td>—</td><td><a href="https://github.com/Buyukcaglar/worms-united"><b>worms-united</b></a><br><sub>Buyukcaglar</sub></td><td>把 1996 年閉源 DOS 遊戲《Worms United》透過靜態重編譯做成原生 64 位元 Windows 程式。需要自備遊戲。</td></tr>
<tr><td>—</td><td><a href="https://github.com/NostalgiaRealm/A2-Racer-4"><b>A2-Racer-4</b></a><br><sub>NostalgiaRealm</sub></td><td>閉源遊戲《A2 賽車 4》（Davilex，2000）的瀏覽器和桌面移植版。遊戲的 x86 程式碼被重編譯成了 WebAssembly，選單是手寫重做的。</td></tr>
<tr><td>—</td><td><a href="https://github.com/YuutaTsubasa/MarbleKnightsRecompiled"><b>MarbleKnightsRecompiled</b></a><br><sub>YuutaTsubasa</sub></td><td>把閉源的 Apple Arcade 遊戲《Marble Knights》（Unity IL2CPP，iOS ARM64）靜態重編譯成原生 Windows 版本。需要自備遊戲檔案，不含任何遊戲資料。</td></tr>
<tr><td><a href="https://github.com/pedryvo/comanche3-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/7/73/Comanche_3.jpg" width="160" alt="pedryvo/comanche3-decomp"></a></td><td><a href="https://github.com/pedryvo/comanche3-decomp"><b>comanche3-decomp</b></a><br><sub>pedryvo</sub></td><td>對閉源DOS遊戲《科曼奇3》做逆向工程，並用現代免費Rust從零重寫了一個可玩的引擎。MVP已經能載入原版地形並飛行訓練任務。需要自備遊戲資料。</td></tr>
<tr><td><a href="https://github.com/saintiron82/macross30-recomp"><img src="https://opengraph.githubassets.com/1/saintiron82/macross30-recomp" width="160" alt="saintiron82/macross30-recomp"></a></td><td><a href="https://github.com/saintiron82/macross30-recomp"><b>macross30-recomp</b></a><br><sub>saintiron82</sub></td><td>把 2013 年 PS3 上的《Macross 30: Voices across the Galaxy》透過靜態重編譯做成 Windows 版。需要自備 ISO。</td></tr>
<tr><td><a href="https://github.com/carlhako/keen-clone"><img src="https://upload.wikimedia.org/wikipedia/en/b/b9/Commander_Keen_Marooned_on_Mars_Title.png" width="160" alt="carlhako/keen-clone"></a></td><td><a href="https://github.com/carlhako/keen-clone"><b>keen-clone</b></a><br><sub>carlhako</sub></td><td>用 REA + Ghidra 函式級還原的 Commander Keen 1 原生 Linux/SDL2 重實現</td></tr>
<tr><td>—</td><td><a href="https://github.com/NathanKanaeru/samp-client-re"><b>samp-client-re</b></a><br><sub>NathanKanaeru</sub></td><td>用 REA/Ghidra 恢復架構的 SA-MP 0.3.DL-R1 clean-room 客戶端重實現</td></tr>
<tr><td><a href="https://github.com/thepoprock/mudbrick"><img src="https://upload.wikimedia.org/wikipedia/en/7/73/Civ2boxart.jpg" width="160" alt="thepoprock/mudbrick"></a></td><td><a href="https://github.com/thepoprock/mudbrick"><b>mudbrick</b></a><br><sub>thepoprock</sub></td><td>從零開始、清潔室方式重寫的免費開源瀏覽器版《文明2》（1996 年閉源經典）。用 TypeScript 寫，MIT 協議。</td></tr>
<tr><td><a href="https://github.com/horizon-rust/horizon"><img src="images/horizon-cover.jpg" width="160" alt="horizon-rust/horizon"></a></td><td><a href="https://github.com/horizon-rust/horizon"><b>horizon</b></a><br><sub>horizon-rust</sub></td><td>用 Rust 從零重寫的 Minecraft Java 版 26.3 免費開源版。能打開你已有的世界並遵循相同規則，用數百個測試與原版對比驗證。使用 REA 工具檢查 Java 位元組碼。</td></tr>
<tr><td><a href="https://github.com/demerest/boogerman-pc"><img src="https://upload.wikimedia.org/wikipedia/en/b/be/Boogerman_-_A_Pick_and_Flick_Adventure_Coverart.png" width="160" alt="demerest/boogerman-pc"></a></td><td><a href="https://github.com/demerest/boogerman-pc"><b>boogerman-pc</b></a><br><sub>demerest</sub></td><td>把閉源的 Mega Drive 遊戲《Boogerman》透過靜態重編譯做成原生 PC / Steam Deck 版。需要自備轉儲。</td></tr>
<tr><td>—</td><td><a href="https://github.com/maximo1400/RobinHood"><b>Robin Hood: The Legend of Sherwood</b></a></td><td>用 Rust 從零重寫了一個類似《羅賓漢：舍伍德傳奇》（2002）的開源遊戲引擎，需要你自己提供原版遊戲資料才能玩。</td></tr>
<tr><td>—</td><td><a href="https://github.com/darkuni/mrdo-arcade"><b>Mr. Do!+ native port</b></a></td><td>把 1982 年街機遊戲《嘟嘟先生》（Mr. Do!）做成原生 Go 程式，直接跑原版 ROM，還加了寬螢幕佈局和側邊統計面板。</td></tr>
<tr><td><a href="https://github.com/kejoat/open-atrain4"><img src="https://opengraph.githubassets.com/1/kejoat/open-atrain4" width="160" alt="kejoat/open-atrain4"></a></td><td><a href="https://github.com/kejoat/open-atrain4"><b>open-atrain4</b></a><br><sub>kejoat</sub></td><td>對 1995 年閉源 DOS 鐵路模擬遊戲《A列車 IV》進行開源逆向和現代化重寫。</td></tr>
<tr><td><a href="https://github.com/matrixblad77/mtg-dreamcast-recomp-alpha"><img src="https://raw.githubusercontent.com/matrixblad77/mtg-dreamcast-recomp-alpha/main/assets/screenshots/training.png" width="160" alt="matrixblad77/mtg-dreamcast-recomp-alpha"></a></td><td><a href="https://github.com/matrixblad77/mtg-dreamcast-recomp-alpha"><b>mtg-dreamcast-recomp-alpha</b></a><br><sub>matrixblad77</sub></td><td>透過靜態重編譯，把閉源的 Dreamcast 版《萬智牌》做成早期 Windows 可執行版本。</td></tr>
<tr><td>—</td><td><a href="https://github.com/Plastic-time/System35-rs"><b>System35-rs</b></a><br><sub>Plastic-time</sub></td><td>用 Rust 從零重寫的 AliceSoft System 3.5 視覺小說引擎，可以執行原版遊戲（需要自己提供遊戲檔案）。</td></tr>
<tr><td>—</td><td><a href="https://github.com/ErikBergamim/ben10-vilgax-attacks-recomp"><b>ben10-vilgax-attacks-recomp</b></a><br><sub>ErikBergamim</sub></td><td>實驗性地把《Ben 10：異形力量 – Vilgax 攻擊》靜態重編譯成原生 Linux 程式（需要自己提供遊戲檔案）。</td></tr>
<tr><td>—</td><td><a href="https://github.com/Linkatplug/DoubleTroubleRecomp"><b>DoubleTroubleRecomp</b></a><br><sub>Linkatplug</sub></td><td>把 1996 年的 DOS 冒險遊戲《Bud Tucker in Double Trouble》靜態重編譯成原生 C 程式碼，支援 HD/4K 和模組（需要自己的遊戲副本）。</td></tr>
<tr><td>—</td><td><a href="https://github.com/PipeKnight/drig-race-driver"><b>drig-race-driver</b></a><br><sub>PipeKnight</sub></td><td>Rust/Bevy reimplementation of Race Driver: GRID (2008), with playable races and ongoing fidelity work. Requires the original PC game files.</td></tr>
</table>

</details>


#### 資源擷取與工具

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/Perfare/AssetStudio"><img src="https://opengraph.githubassets.com/1/Perfare/AssetStudio" width="160" alt="Perfare/AssetStudio"></a></td><td><a href="https://github.com/Perfare/AssetStudio"><b>AssetStudio</b></a><br><sub>Perfare</sub></td><td>瀏覽並匯出 Unity 遊戲資源</td></tr>
<tr><td><a href="https://github.com/AssetRipper/AssetRipper">預覽暫時無法顯示 · 查看原始專案</a></td><td><a href="https://github.com/AssetRipper/AssetRipper"><b>AssetRipper</b></a><br><sub>AssetRipper</sub></td><td>把 Unity 建置產物還原成可編輯的專案</td></tr>
<tr><td><a href="https://github.com/ata4/disunity"><img src="https://opengraph.githubassets.com/1/ata4/disunity" width="160" alt="ata4/disunity"></a></td><td><a href="https://github.com/ata4/disunity"><b>disunity</b></a><br><sub>ata4</sub></td><td>早期的 Unity 資源檔檢視工具</td></tr>
<tr><td><a href="https://github.com/ladislav-zezula/CascLib"><img src="https://opengraph.githubassets.com/1/ladislav-zezula/CascLib" width="160" alt="ladislav-zezula/CascLib"></a></td><td><a href="https://github.com/ladislav-zezula/CascLib"><b>CascLib</b></a><br><sub>ladislav-zezula</sub></td><td>讀取暴雪 CASC 遊戲儲存格式</td></tr>
<tr><td><a href="https://github.com/rodneypantonial/sims3-modernization"><img src="https://upload.wikimedia.org/wikipedia/en/6/6f/Sims3cover.jpg" width="160" alt="rodneypantonial/sims3-modernization"></a></td><td><a href="https://github.com/rodneypantonial/sims3-modernization"><b>sims3-modernization</b></a><br><sub>rodneypantonial</sub></td><td>讓模擬市民 3 在新電腦上少卡頓、少當機</td></tr>
<tr><td>—</td><td><a href="https://github.com/s-b-repo/nfsmw-2005-re"><b>nfsmw-2005-re</b></a><br><sub>s-b-repo</sub></td><td>《極品飛車：最高通緝》（2005 PC版）的逆向工程筆記和工具。記錄閉源遊戲內部如何運作，破解屬性雜湊，並包含示例模組。不包含遊戲檔案。</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/touhou-reconstruction-factory"><img src="https://opengraph.githubassets.com/1/N0zoM1z0/touhou-reconstruction-factory" width="160" alt="N0zoM1z0/touhou-reconstruction-factory"></a></td><td><a href="https://github.com/N0zoM1z0/touhou-reconstruction-factory"><b>touhou-reconstruction-factory</b></a><br><sub>N0zoM1z0</sub></td><td>東方系列重建背後的 AI 代理流水線</td></tr>
</table>

<a id="atlas-app"></a>

## 應用程式 / Electron / 桌面

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/storytold/photocraft"><img src="https://raw.githubusercontent.com/storytold/photocraft/main/docs/images/photocraft-demo.jpg" width="160" alt="storytold/photocraft"></a></td><td><a href="https://github.com/storytold/photocraft"><b>photocraft</b></a><br><sub>storytold</sub></td><td>有人從零重寫了一個類似 Adobe Photoshop 的免費開源修圖軟體。用 Rust 寫的，支援圖層、遮色片、PSD 檔案，但完全沒用 Adobe 的程式碼。</td></tr>
<tr><td><a href="https://github.com/storytold/pdfcraft"><img src="https://raw.githubusercontent.com/storytold/pdfcraft/main/docs/images/pdfcraft-viewer.png" width="160" alt="storytold/pdfcraft"></a></td><td><a href="https://github.com/storytold/pdfcraft"><b>pdfcraft</b></a><br><sub>storytold</sub></td><td>純 Rust 潔淨室 PDF 閱讀與編輯器</td></tr>
<tr><td><a href="https://github.com/storytold/filmcraft"><img src="https://raw.githubusercontent.com/storytold/filmcraft/main/docs/images/filmcraft-timeline.png" width="160" alt="storytold/filmcraft"></a></td><td><a href="https://github.com/storytold/filmcraft"><b>filmcraft</b></a><br><sub>storytold</sub></td><td>有人從零做了一個類似 Adobe Premiere Pro 的免費影片剪輯軟體。用 Rust 寫的，可以剪片子、加特效、調色，完全沒用 Adobe 的程式碼。</td></tr>
<tr><td><a href="https://github.com/ruffle-rs/ruffle"><img src="https://repository-images.githubusercontent.com/183483988/fa5f20a5-0018-452c-adf9-9d70c9fe8253" width="160" alt="ruffle-rs/ruffle"></a></td><td><a href="https://github.com/ruffle-rs/ruffle"><b>ruffle</b></a><br><sub>ruffle-rs</sub></td><td>用 Rust 寫的開源 Flash Player 模擬器，可以在現代瀏覽器和桌面上執行老的 Adobe Flash 內容。</td></tr>
<tr><td><a href="https://github.com/storytold/wordcraft"><img src="https://raw.githubusercontent.com/storytold/wordcraft/main/docs/images/review.png" width="160" alt="storytold/wordcraft"></a></td><td><a href="https://github.com/storytold/wordcraft"><b>wordcraft</b></a><br><sub>storytold</sub></td><td>純 Rust 潔淨室文字處理器</td></tr>
<tr><td><a href="https://github.com/storytold/lightcraft"><img src="images/lightcraft-card.jpg" width="160" alt="storytold/lightcraft"></a></td><td><a href="https://github.com/storytold/lightcraft"><b>lightcraft</b></a><br><sub>storytold</sub></td><td>從零重寫的類似 Adobe Lightroom 的照片管理與 RAW 沖印工具。純 Rust 實作，用來整理和編輯照片，完全沒用 Adobe 的程式碼。</td></tr>
<tr><td><a href="https://github.com/dail8859/NotepadNext"><img src="https://repository-images.githubusercontent.com/224468265/85a97400-96c9-11eb-9836-e8abb8e901b9" width="160" alt="dail8859/NotepadNext"></a></td><td><a href="https://github.com/dail8859/NotepadNext"><b>NotepadNext</b></a><br><sub>dail8859</sub></td><td>跨平台開源重寫的經典文字編輯器 Notepad++。</td></tr>
<tr><td><a href="https://github.com/storytold/vectorcraft"><img src="images/vectorcraft-card.jpg" width="160" alt="storytold/vectorcraft"></a></td><td><a href="https://github.com/storytold/vectorcraft"><b>vectorcraft</b></a><br><sub>storytold</sub></td><td>從零重寫的類似 Adobe Illustrator 的向量繪圖工具。純 Rust 實作，可以畫海報、Logo、插畫，完全沒用 Adobe 的程式碼。</td></tr>
<tr><td><a href="https://github.com/captbaritone/webamp"><img src="https://raw.githubusercontent.com/captbaritone/webamp/master/packages/webamp-demo/images/preview.png" width="160" alt="captbaritone/webamp"></a></td><td><a href="https://github.com/captbaritone/webamp"><b>webamp</b></a><br><sub>captbaritone</sub></td><td>基於網頁的開源重寫版經典音樂播放器 Winamp 2。</td></tr>
<tr><td><a href="https://github.com/storytold/effectcraft"><img src="https://raw.githubusercontent.com/storytold/effectcraft/main/docs/images/effectcraft-render-queue.png" width="160" alt="storytold/effectcraft"></a></td><td><a href="https://github.com/storytold/effectcraft"><b>effectcraft</b></a><br><sub>storytold</sub></td><td>從零重寫的類似 Adobe After Effects 的動效與視覺特效軟體。用 Rust 寫的，可以做動畫標題和合成，完全沒用 Adobe 的程式碼。</td></tr>
<tr><td><a href="https://github.com/storytold/cadcraft"><img src="https://raw.githubusercontent.com/storytold/cadcraft/main/docs/images/ui-layout.png" width="160" alt="storytold/cadcraft"></a></td><td><a href="https://github.com/storytold/cadcraft"><b>cadcraft</b></a><br><sub>storytold</sub></td><td>從零重寫的類似 AutoCAD 的 CAD 製圖軟體。純 Rust 實作。</td></tr>
<tr><td><a href="https://github.com/storytold/gridcraft"><img src="https://raw.githubusercontent.com/storytold/gridcraft/main/docs/images/pivot.png" width="160" alt="storytold/gridcraft"></a></td><td><a href="https://github.com/storytold/gridcraft"><b>gridcraft</b></a><br><sub>storytold</sub></td><td>有人從零做了一個類似 Excel 的免費試算表軟體。用 Rust 寫的。</td></tr>
<tr><td><a href="https://github.com/storytold/figcraft"><img src="https://raw.githubusercontent.com/storytold/figcraft/main/docs/images/shot-9-devmode-measure.png" width="160" alt="storytold/figcraft"></a></td><td><a href="https://github.com/storytold/figcraft"><b>figcraft</b></a><br><sub>storytold</sub></td><td>有人從零做了一個類似 Figma 的免費介面設計與原型工具。用 Rust 寫的。</td></tr>
<tr><td><a href="https://github.com/storytold/designcraft"><img src="https://raw.githubusercontent.com/storytold/designcraft/main/docs/images/ui-spread.png" width="160" alt="storytold/designcraft"></a></td><td><a href="https://github.com/storytold/designcraft"><b>designcraft</b></a><br><sub>storytold</sub></td><td>從零重寫的類似 Adobe InDesign 的排版出版工具。純 Rust 實作。</td></tr>
<tr><td><a href="https://github.com/storytold/deckcraft"><img src="https://raw.githubusercontent.com/storytold/deckcraft/main/docs/images/slide-sorter.png" width="160" alt="storytold/deckcraft"></a></td><td><a href="https://github.com/storytold/deckcraft"><b>deckcraft</b></a><br><sub>storytold</sub></td><td>從零重寫的類似 PowerPoint 的簡報軟體。用 Rust 寫的，做投影片不用微軟的程式碼。</td></tr>
</table>

<details>
<summary>查看此分類的所有專案 (+33)</summary>

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/storytold/soundcraft"><img src="https://raw.githubusercontent.com/storytold/soundcraft/main/docs/images/video.png" width="160" alt="storytold/soundcraft"></a></td><td><a href="https://github.com/storytold/soundcraft"><b>soundcraft</b></a><br><sub>storytold</sub></td><td>從零重寫的類似 Pro Tools 的數位音訊工作站。純 Rust 實作。</td></tr>
<tr><td><a href="https://github.com/electron/asar"><img src="images/asar-terminal.png" width="160" alt="electron/asar"></a></td><td><a href="https://github.com/electron/asar"><b>asar</b></a><br><sub>electron</sub></td><td>封裝、解包 Electron 應用程式裡的封存檔</td></tr>
<tr><td><a href="https://github.com/Caho1/open-claude-ui"><img src="https://openclaudeui.com/og/site/home.png" width="160" alt="Caho1/open-claude-ui"></a></td><td><a href="https://github.com/Caho1/open-claude-ui"><b>open-claude-ui</b></a><br><sub>Caho1</sub></td><td>用 REA 深度拆解並高保真還原 Claude 桌面端 UI 元件與互動物理</td></tr>
<tr><td><a href="https://github.com/plxnative/plx-native"><img src="https://raw.githubusercontent.com/plxnative/plx-native/main/docs/screenshots/home.jpg" width="160" alt="plxnative/plx-native"></a></td><td><a href="https://github.com/plxnative/plx-native"><b>plx-native</b></a><br><sub>plxnative</sub></td><td>LG 電視上更快的原生 Plex 用戶端</td></tr>
<tr><td><a href="https://github.com/calfonso/rusternetes"><img src="https://raw.githubusercontent.com/calfonso/rusternetes/main/docs/screenshots/thumbs/console-workloads.png" width="160" alt="calfonso/rusternetes"></a></td><td><a href="https://github.com/calfonso/rusternetes"><b>rusternetes</b></a><br><sub>calfonso</sub></td><td>有人用 Rust 語言從零重寫了 Kubernetes（現在大多數雲應用都靠它跑），不是套原來的 Go 程式碼，而是自己全部實現，已經通過了大部分官方相容性測試。</td></tr>
<tr><td><a href="https://github.com/ruvnet/open-claude-code"><img src="https://opengraph.githubassets.com/2dc114b57310b94d39a13829b0f33da68e8640012e263fd2c8a71ca1c7acd1f8/ruvnet/open-claude-code" width="160" alt="ruvnet/open-claude-code"></a></td><td><a href="https://github.com/ruvnet/open-claude-code"><b>open-claude-code</b></a><br><sub>ruvnet</sub></td><td>每天更新的、逆向工程並潔淨室重寫的 Anthropic Claude Code 命令列工具開源版。</td></tr>
<tr><td><a href="https://github.com/pingw33n/OpenRB-338"><img src="https://opengraph.githubassets.com/6166b208fd77e37c32d866e3e3abc15bd2f5860ee0a7fbb76c35044d9273a56f/pingw33n/OpenRB-338" width="160" alt="pingw33n/OpenRB-338"></a></td><td><a href="https://github.com/pingw33n/OpenRB-338"><b>OpenRB-338</b></a><br><sub>pingw33n</sub></td><td>從零重寫的免費開源版 ReBirth RB-338，可以用虛擬的 TB-303 和鼓機做酸性浩室音樂</td></tr>
<tr><td><a href="https://github.com/michaelshimeles/terminal"><img src="https://raw.githubusercontent.com/michaelshimeles/terminal/master/docs/img/overview.png" width="160" alt="michaelshimeles/terminal"></a></td><td><a href="https://github.com/michaelshimeles/terminal"><b>terminal</b></a><br><sub>michaelshimeles</sub></td><td>以 Rust 寫成的彭博風格交易終端機</td></tr>
<tr><td><a href="https://github.com/fabox-os/Pro-Wave"><img src="https://raw.githubusercontent.com/fabox-os/Pro-Wave/main/docs/screenshots/tracks-and-mixer.webp" width="160" alt="fabox-os/Pro-Wave"></a></td><td><a href="https://github.com/fabox-os/Pro-Wave"><b>Pro-Wave</b></a><br><sub>fabox-os</sub></td><td>從零用純 Rust 重寫了一個類似 Apple Logic Pro 的免費開源音樂製作軟體（DAW）。</td></tr>
<tr><td><a href="https://github.com/AlienTechSoftware/notecraft"><img src="https://raw.githubusercontent.com/AlienTechSoftware/notecraft/main/docs/images/tags.png" width="160" alt="AlienTechSoftware/notecraft"></a></td><td><a href="https://github.com/AlienTechSoftware/notecraft"><b>notecraft</b></a><br><sub>AlienTechSoftware</sub></td><td>從零重寫的開源微軟 OneNote 替代品，用純 Rust 做的乾淨室重實現。</td></tr>
<tr><td><a href="https://github.com/Xiangyu-CAS/ReaCut"><img src="https://raw.githubusercontent.com/Xiangyu-CAS/ReaCut/main/docs/screenshots/reacut-chatgpt-sidebar.png" width="160" alt="Xiangyu-CAS/ReaCut"></a></td><td><a href="https://github.com/Xiangyu-CAS/ReaCut"><b>ReaCut</b></a><br><sub>Xiangyu-CAS</sub></td><td>用 REA 研究剪映後重做的開源離線剪輯軟體</td></tr>
<tr><td><a href="https://github.com/michaelshimeles/rec-rs"><img src="https://raw.githubusercontent.com/michaelshimeles/rec-rs/main/docs/screenshots/main.png" width="160" alt="michaelshimeles/rec-rs"></a></td><td><a href="https://github.com/michaelshimeles/rec-rs"><b>rec-rs</b></a><br><sub>michaelshimeles</sub></td><td>以 Rust 寫成的 macOS 快速螢幕錄影工具，參考 OBS 設計</td></tr>
<tr><td><a href="https://github.com/michaelshimeles/sketch"><img src="https://raw.githubusercontent.com/michaelshimeles/sketch/main/docs/screenshots/app_demo.png" width="160" alt="michaelshimeles/sketch"></a></td><td><a href="https://github.com/michaelshimeles/sketch"><b>sketch</b></a><br><sub>michaelshimeles</sub></td><td>以 Rust 寫成的無限設計畫布，研究 Paper 後重建</td></tr>
<tr><td><a href="https://github.com/glauberlima/open-scrantic"><img src="https://raw.githubusercontent.com/glauberlima/open-scrantic/main/docs/images/open-scrantic-logo.png" width="160" alt="glauberlima/open-scrantic"></a></td><td><a href="https://github.com/glauberlima/open-scrantic"><b>open-scrantic</b></a><br><sub>glauberlima</sub></td><td>用 REA 逆向並重寫的 1992 年 Johnny Castaway 螢幕保護程式（Rust）</td></tr>
<tr><td><a href="https://github.com/Berny23/slingshot-animals-recomp">預覽暫時無法顯示 · 查看原始專案</a></td><td><a href="https://github.com/Berny23/slingshot-animals-recomp"><b>slingshot-animals-recomp</b></a><br><sub>Berny23</sub></td><td>把經典的 Android《憤怒的小鳥》系列遊戲重新編譯成能在現代電腦、手機甚至 Switch 自製系統上直接執行的版本。</td></tr>
<tr><td><a href="https://github.com/LilZeeCN/zee-rp"><img src="https://raw.githubusercontent.com/LilZeeCN/zee-rp/main/examples/screenshot/source.png" width="160" alt="LilZeeCN/zee-rp"></a></td><td><a href="https://github.com/LilZeeCN/zee-rp"><b>zee-rp</b></a><br><sub>LilZeeCN</sub></td><td>以命令列或 MCP 讀寫 Axure RP 原型檔</td></tr>
<tr><td><a href="https://github.com/lxistired/ledger-reborn"><img src="https://raw.githubusercontent.com/lxistired/ledger-reborn/main/docs/screenshots/accounting.png" width="160" alt="lxistired/ledger-reborn"></a></td><td><a href="https://github.com/lxistired/ledger-reborn"><b>ledger-reborn</b></a><br><sub>lxistired</sub></td><td>本機優先的記帳 App，參考 QuickBooks Mac 版</td></tr>
<tr><td><a href="https://github.com/daijro/paint.rs"><img src="https://raw.githubusercontent.com/daijro/paint.rs/main/assets/screenshots/25-object-selection.png" width="160" alt="daijro/paint.rs"></a></td><td><a href="https://github.com/daijro/paint.rs"><b>paint.rs</b></a><br><sub>daijro</sub></td><td>從零重寫的開源 Paint.NET 替代品，用 Rust 做的乾淨室重實現，支援 Windows、macOS、Linux 和網頁。</td></tr>
<tr><td><a href="https://github.com/laaielichter/Reverseport"><img src="https://raw.githubusercontent.com/laaielichter/Reverseport/main/docs/assets/demo.gif" width="160" alt="laaielichter/Reverseport"></a></td><td><a href="https://github.com/laaielichter/Reverseport"><b>Reverseport</b></a><br><sub>laaielichter</sub></td><td>把逆向成果移植到 Godot、Unity、Unreal 或 three.js</td></tr>
<tr><td><a href="https://github.com/aliasfoxkde/FireCraft"><img src="https://raw.githubusercontent.com/aliasfoxkde/FireCraft/main/docs/img/app-main.png" width="160" alt="aliasfoxkde/FireCraft"></a></td><td><a href="https://github.com/aliasfoxkde/FireCraft"><b>FireCraft</b></a><br><sub>aliasfoxkde</sub></td><td>從零重寫的開源 Adobe Fireworks 替代品，用純 Rust 做的乾淨室重實現。</td></tr>
<tr><td><a href="https://github.com/cudanexus/vd-streamer-linux"><img src="https://opengraph.githubassets.com/1/cudanexus/vd-streamer-linux" width="160" alt="cudanexus/vd-streamer-linux"></a></td><td><a href="https://github.com/cudanexus/vd-streamer-linux"><b>vd-streamer-linux</b></a><br><sub>cudanexus</sub></td><td>把 Linux 桌面串流到 Quest、Pico 頭戴裝置</td></tr>
<tr><td><a href="https://github.com/Dicklesworthstone/frankentorch"><img src="https://raw.githubusercontent.com/Dicklesworthstone/frankentorch/main/frankentorch_illustration.webp" width="160" alt="Dicklesworthstone/frankentorch"></a></td><td><a href="https://github.com/Dicklesworthstone/frankentorch"><b>frankentorch</b></a><br><sub>Dicklesworthstone</sub></td><td>從零用安全的 Rust 重寫了一個和 PyTorch 行為完全一樣的機器學習庫，包括梯度計算，還加了確定性與耐久性功能。</td></tr>
<tr><td><a href="https://github.com/sickpyramid/ReaFuse"><img src="https://opengraph.githubassets.com/1/sickpyramid/ReaFuse" width="160" alt="sickpyramid/ReaFuse"></a></td><td><a href="https://github.com/sickpyramid/ReaFuse"><b>ReaFuse</b></a><br><sub>sickpyramid</sub></td><td>藉助 REA 把兩個 JS/TS 專案合併成一個</td></tr>
<tr><td><a href="https://github.com/OpenMaker-Dev/openmaker"><img src="https://raw.githubusercontent.com/OpenMaker-Dev/openmaker/main/docs/assets/openmaker-logo.svg" width="160" alt="OpenMaker-Dev/openmaker"></a></td><td><a href="https://github.com/OpenMaker-Dev/openmaker"><b>openmaker</b></a><br><sub>OpenMaker-Dev</sub></td><td>一個免費開源的閉源Claris FileMaker Pro資料庫應用程式的潔淨室Rust重寫。可以開啟.fmp12檔案並與FileMaker Server配合使用。</td></tr>
<tr><td><a href="https://github.com/iammukeshm/hexgrab"><img src="https://opengraph.githubassets.com/1/iammukeshm/hexgrab" width="160" alt="iammukeshm/hexgrab"></a></td><td><a href="https://github.com/iammukeshm/hexgrab"><b>hexgrab</b></a><br><sub>iammukeshm</sub></td><td>迷你 Windows 取色工具，從 PowerToys 二進位檔研究而來</td></tr>
<tr><td><a href="https://github.com/az9713/wispr-flow-rea-teardown"><img src="https://img.youtube.com/vi/FnB9tHKBJXQ/maxresdefault.jpg" width="160" alt="az9713/wispr-flow-rea-teardown"></a></td><td><a href="https://github.com/az9713/wispr-flow-rea-teardown"><b>wispr-flow-rea-teardown</b></a><br><sub>az9713</sub></td><td>拆解 Wispr Flow 的語音管線，附 64 行重寫版</td></tr>
<tr><td><a href="https://github.com/monatis/okur"><img src="images/okur-card.png" width="160" alt="monatis/okur"></a></td><td><a href="https://github.com/monatis/okur"><b>okur</b></a><br><sub>monatis</sub></td><td>從零重寫的開源螢幕閱讀器，行為像 JAWS，透過觀察 JAWS 的語音輸出來實現。</td></tr>
<tr><td><a href="https://github.com/KarlssonChristoffer/DiskLens"><img src="https://opengraph.githubassets.com/1/KarlssonChristoffer/DiskLens" width="160" alt="KarlssonChristoffer/DiskLens"></a></td><td><a href="https://github.com/KarlssonChristoffer/DiskLens"><b>DiskLens</b></a><br><sub>KarlssonChristoffer</sub></td><td>像 WinDirStat 一樣看清 Windows 11 磁碟被什麼佔滿</td></tr>
<tr><td><a href="https://github.com/ripleyXLR8/basecraft"><img src="https://raw.githubusercontent.com/ripleyXLR8/basecraft/main/assets/icon/basecraft-256.png" width="160" alt="ripleyXLR8/basecraft"></a></td><td><a href="https://github.com/ripleyXLR8/basecraft"><b>basecraft</b></a><br><sub>ripleyXLR8</sub></td><td>用純 Rust 從零重寫了一個類似閉源軟體 FileMaker Pro 26 的免費開源資料庫工具，能讀寫真正的 .fmp12 檔案。</td></tr>
<tr><td><a href="https://github.com/AdamLinCodes/AdamTerm"><img src="https://raw.githubusercontent.com/AdamLinCodes/AdamTerm/main/docs/adamterm.png" width="160" alt="AdamLinCodes/AdamTerm"></a></td><td><a href="https://github.com/AdamLinCodes/AdamTerm"><b>AdamTerm</b></a><br><sub>AdamLinCodes</sub></td><td>研究 Ghostty 後做出的極簡 macOS 終端機</td></tr>
<tr><td>—</td><td><a href="https://github.com/chilliesdev/fmseasonhub-re"><b>fmseasonhub-re</b></a><br><sub>chilliesdev</sub></td><td>用 REA 拆解 FM Season Hub 應用程式的分析筆記</td></tr>
<tr><td>—</td><td><a href="https://github.com/AgentJim26/Rested-RE"><b>Rested-RE</b></a></td><td>閉源 macOS REST 客戶端 Rested 2.7.1 的清潔室重構筆記。</td></tr>
<tr><td>—</td><td><a href="https://github.com/mewisme/file-locksmith"><b>File Locksmith RS</b></a></td><td>用 Rust 從零重寫了微軟 PowerToys 裡的「檔案鎖匠」工具：能查出哪個行程佔著檔案不放，還能把它們關掉。</td></tr>
</table>

</details>


<a id="atlas-protocol"></a>

## 協定 / 硬體

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/mitmproxy/mitmproxy"><img src="https://mitmproxy.org/screenshot.png" width="160" alt="mitmproxy/mitmproxy"></a></td><td><a href="https://github.com/mitmproxy/mitmproxy"><b>mitmproxy</b></a><br><sub>mitmproxy</sub></td><td>即時檢視和修改 HTTPS 流量</td></tr>
<tr><td><a href="https://github.com/secdev/scapy"><img src="https://raw.githubusercontent.com/secdev/scapy/master/doc/scapy/graphics/scapy_logo.png" width="160" alt="secdev/scapy"></a></td><td><a href="https://github.com/secdev/scapy"><b>scapy</b></a><br><sub>secdev</sub></td><td>用 Python 構造、擷取和解析封包的函式庫，常用於網路協定逆向與測試。</td></tr>
<tr><td><a href="https://github.com/wireshark/wireshark"><img src="images/wireshark-gui.png" width="160" alt="wireshark/wireshark"></a></td><td><a href="https://github.com/wireshark/wireshark"><b>wireshark</b></a><br><sub>wireshark</sub></td><td>看清網路上的每一個封包</td></tr>
<tr><td><a href="https://github.com/postlund/pyatv"><img src="https://opengraph.githubassets.com/1/postlund/pyatv" width="160" alt="postlund/pyatv"></a></td><td><a href="https://github.com/postlund/pyatv"><b>pyatv</b></a><br><sub>postlund</sub></td><td>以 Python 控制 Apple TV 和 AirPlay 裝置</td></tr>
<tr><td><a href="https://github.com/a-funk/open-appleremote"><img src="https://opengraph.githubassets.com/1/a-funk/open-appleremote" width="160" alt="a-funk/open-appleremote"></a></td><td><a href="https://github.com/a-funk/open-appleremote"><b>open-appleremote</b></a><br><sub>a-funk</sub></td><td>在 Linux 上使用第一代 Siri 遙控器，連手勢都支援</td></tr>
<tr><td>—</td><td><a href="https://github.com/unixoide/5th-echelon"><b>5th Echelon</b></a></td><td>社群營運的專用伺服器，讓《细胞分裂》系列（尤其是《黑名單》）在官方伺服器關閉後還能繼續多人連線。</td></tr>
<tr><td>—</td><td><a href="https://github.com/DarkEnergyProcessor/NPPS4"><b>NPPS4</b></a></td><td>開源的私人伺服器，重現已停服的手遊《Love Live! 學園偶像祭》的線上功能。</td></tr>
<tr><td><a href="https://github.com/Slyvan25/OpenGHub"><img src="https://raw.githubusercontent.com/Slyvan25/OpenGHub/master/docs/screenshots/devices.png" width="160" alt="Slyvan25/OpenGHub"></a></td><td><a href="https://github.com/Slyvan25/OpenGHub"><b>OpenGHub</b></a><br><sub>Slyvan25</sub></td><td>在 Linux 上不用 G HUB 也能控制羅技周邊</td></tr>
<tr><td><a href="https://github.com/EndLess728/MiTV-Remote"><img src="https://raw.githubusercontent.com/EndLess728/MiTV-Remote/main/docs/demo.gif" width="160" alt="EndLess728/MiTV-Remote"></a></td><td><a href="https://github.com/EndLess728/MiTV-Remote"><b>MiTV-Remote</b></a><br><sub>EndLess728</sub></td><td>在 Mac、Android、iPhone 上用 Wi-Fi 遙控小米電視</td></tr>
<tr><td><a href="https://github.com/B-Howell/soundconnect-desktop"><img src="https://raw.githubusercontent.com/B-Howell/soundconnect-desktop/main/docs/readme/soundconnect-windows-audio-dark.png" width="160" alt="B-Howell/soundconnect-desktop"></a></td><td><a href="https://github.com/B-Howell/soundconnect-desktop"><b>soundconnect-desktop</b></a><br><sub>B-Howell</sub></td><td>在 Windows 桌面上控制 Sony 藍牙耳機</td></tr>
<tr><td>—</td><td><a href="https://github.com/squirelworks/Graal_analysis"><b>Graal_analysis</b></a><br><sub>squirelworks</sub></td><td>對老牌線上遊戲《Graal》的詳細逆向工程筆記，涵蓋網路協定、檔案格式、NPC腳本語言和客戶端內部機制。</td></tr>
<tr><td>—</td><td><a href="https://github.com/ethanntann/massage-chair-mcp"><b>massage-chair-mcp</b></a><br><sub>ethanntann</sub></td><td>逆向了閉源的 OSIM uDiva3 按摩椅藍牙協議，做成 MCP 伺服器，讓 AI 智能體可以控制這把椅子。</td></tr>
</table>

<a id="atlas-firmware"></a>

## 韌體 / 驅動

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/ReFirmLabs/binwalk"><img src="https://raw.githubusercontent.com/ReFirmLabs/binwalk/master/images/output.png" width="160" alt="ReFirmLabs/binwalk"></a></td><td><a href="https://github.com/ReFirmLabs/binwalk"><b>binwalk</b></a><br><sub>ReFirmLabs</sub></td><td>找出並擷取韌體映像檔裡藏著的東西</td></tr>
<tr><td><a href="https://github.com/QuixiAI/nvdriver"><img src="images/nvdriver.png" width="160" alt="nvdriver"></a></td><td><a href="https://github.com/QuixiAI/nvdriver"><b>nvdriver</b></a></td><td>用 Rust 寫的開源 Linux 內核 NVIDIA 顯示卡驅動，從閉源驅動逆向而來（借助 AI 和 REA）。可直接替代官方驅動使用。</td></tr>
<tr><td><a href="https://github.com/qilingframework/qiling"><img src="https://raw.githubusercontent.com/qilingframework/theme.qiling.io/master/source/img/fuzzer.jpg?raw=true" width="160" alt="qilingframework/qiling"></a></td><td><a href="https://github.com/qilingframework/qiling"><b>qiling</b></a><br><sub>qilingframework</sub></td><td>跨作業系統、跨 CPU 模擬並插樁二進位檔</td></tr>
<tr><td>—</td><td><a href="https://github.com/LongSoft/UEFITool"><b>UEFITool</b></a><br><sub>LongSoft</sub></td><td>UEFI 韌體映像檢視與編輯工具。新引擎的編輯功能仍未完成。</td></tr>
<tr><td><a href="https://github.com/chipsec/chipsec"><img src="https://chipsec.github.io/_static/chipsec_logo_transparent.png" width="160" alt="chipsec/chipsec"></a></td><td><a href="https://github.com/chipsec/chipsec"><b>chipsec</b></a><br><sub>chipsec</sub></td><td>用於評估 Intel/AMD 平台韌體、BIOS 與 UEFI 安全性的分析框架。</td></tr>
<tr><td><a href="https://github.com/onekey-sec/unblob"><img src="images/unblob-terminal.png" width="160" alt="onekey-sec/unblob"></a></td><td><a href="https://github.com/onekey-sec/unblob"><b>unblob</b></a><br><sub>onekey-sec</sub></td><td>遞迴解包幾乎所有韌體與容器格式</td></tr>
<tr><td><a href="https://github.com/attify/firmware-analysis-toolkit">預覽暫時無法顯示 · 查看原始專案</a></td><td><a href="https://github.com/attify/firmware-analysis-toolkit"><b>firmware-analysis-toolkit</b></a><br><sub>attify</sub></td><td>模擬執行物聯網韌體，安全地進行研究</td></tr>
<tr><td><a href="https://github.com/travisgoodspeed/md380tools">預覽暫時無法顯示 · 查看原始專案</a></td><td><a href="https://github.com/travisgoodspeed/md380tools"><b>md380tools</b></a><br><sub>travisgoodspeed</sub></td><td>TYT MD-380 對講機的自製韌體修補</td></tr>
<tr><td><a href="https://github.com/ghidraninja/game-and-watch-backup"><img src="https://img.youtube.com/vi/-MzmoEFs0bQ/maxresdefault.jpg" width="160" alt="ghidraninja/game-and-watch-backup"></a></td><td><a href="https://github.com/ghidraninja/game-and-watch-backup"><b>game-and-watch-backup</b></a><br><sub>ghidraninja</sub></td><td>備份並還原你自己的 Game &amp; Watch 韌體</td></tr>
<tr><td>—</td><td><a href="https://github.com/nicolvus/a6000-fw-decomp"><b>a6000-fw-decomp</b></a><br><sub>nicolvus</sub></td><td>用 REA 和 Ghidra 拆 Sony A6000 相機韌體</td></tr>
<tr><td>—</td><td><a href="https://github.com/iampaulc/open-camera-firmware"><b>Lumix UPD Toolkit</b></a></td><td>一個命令列工具，用來解密、解包並完整反編譯 Panasonic Lumix 相機的閉源韌體，方便研究和改裝。</td></tr>
<tr><td><a href="https://github.com/mwdmwd/sc26re"><img src="https://opengraph.githubassets.com/74949174984222a78faaa819af4b7e2ef4275ea8b59fcd9ba4cb250b2f0d1bde/mwdmwd/sc26re" width="160" alt="mwdmwd/sc26re"></a></td><td><a href="https://github.com/mwdmwd/sc26re"><b>sc26re</b></a><br><sub>mwdmwd</sub></td><td>嘗試從零重寫 2026 年 Steam 手把官方韌體的實驗性開源韌體，附帶逆向工具。</td></tr>
<tr><td><a href="https://github.com/grisuno/VSL-DSP"><img src="https://opengraph.githubassets.com/1/grisuno/VSL-DSP" width="160" alt="grisuno/VSL-DSP"></a></td><td><a href="https://github.com/grisuno/VSL-DSP"><b>VSL-DSP</b></a><br><sub>grisuno</sub></td><td>PreSonus AudioBox VSL 音效卡的 Linux 核心模組</td></tr>
</table>

<a id="atlas-security"></a>

## 資安 / 評測

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/morluto/rea/discussions/2254"><img src="images/rea-discussion-2254.png" width="160" alt="REA discussion #2254"></a></td><td><a href="https://github.com/morluto/rea/discussions/2254"><b>REA discussion #2254</b></a></td><td>分析去除符號的 bzip2，並與實際建置結果比對驗證</td></tr>
<tr><td><a href="https://github.com/MobSF/Mobile-Security-Framework-MobSF"><img src="https://user-images.githubusercontent.com/4301109/76340877-a3dc4f00-62d2-11ea-8631-b4cc8d9e42ed.png" width="160" alt="MobSF/Mobile-Security-Framework-MobSF"></a></td><td><a href="https://github.com/MobSF/Mobile-Security-Framework-MobSF"><b>Mobile-Security-Framework-MobSF</b></a><br><sub>MobSF</sub></td><td>Automated mobile application security assessment workbench with static and dynamic analysis; not a source-reconstruction engine.</td></tr>
<tr><td>—</td><td><a href="https://github.com/ljagiello/ctf-skills"><b>ctf-skills</b></a><br><sub>ljagiello</sub></td><td>CTF agent skills for reversing and related challenge categories, with challenge routing and reproducible writeups.</td></tr>
<tr><td><a href="https://github.com/RyanDFIR/hindsight"><img src="https://raw.githubusercontent.com/RyanDFIR/hindsight/main/documentation/clearer-in-hindsight.jpg" width="160" alt="RyanDFIR/hindsight"></a></td><td><a href="https://github.com/RyanDFIR/hindsight"><b>hindsight</b></a><br><sub>RyanDFIR</sub></td><td>Browser-forensics parser that correlates Chromium and Firefox profile artifacts into timelines and exportable reports.</td></tr>
<tr><td><a href="https://github.com/doyensec/electronegativity"><img src="https://raw.githubusercontent.com/doyensec/electronegativity/master/docs/resources/img/electrodemo.gif" width="160" alt="doyensec/electronegativity"></a></td><td><a href="https://github.com/doyensec/electronegativity"><b>electronegativity</b></a><br><sub>doyensec</sub></td><td>Archived Electron static-analysis scanner for security misconfigurations and anti-patterns.</td></tr>
<tr><td><a href="https://github.com/pablodiazjorge/rea-lab"><img src="https://opengraph.githubassets.com/1/pablodiazjorge/rea-lab" width="160" alt="pablodiazjorge/rea-lab"></a></td><td><a href="https://github.com/pablodiazjorge/rea-lab"><b>rea-lab</b></a><br><sub>pablodiazjorge</sub></td><td>Windows + Ghidra 練習題與預先登記的 REA 評測</td></tr>
<tr><td>—</td><td><a href="https://github.com/doyensec/ElectroNG"><b>ElectroNG</b></a><br><sub>doyensec</sub></td><td>Open-source successor to Electronegativity for auditing Electron security configurations and implementation patterns.</td></tr>
<tr><td><a href="https://github.com/NullLabTests/OpenBSD_netcat_REA"><img src="https://raw.githubusercontent.com/NullLabTests/OpenBSD_netcat_REA/main/assets/rea-pipeline.png" width="160" alt="NullLabTests/OpenBSD_netcat_REA"></a></td><td><a href="https://github.com/NullLabTests/OpenBSD_netcat_REA"><b>OpenBSD_netcat_REA</b></a><br><sub>NullLabTests</sub></td><td>以 REA + Ghidra 靜態分析 netcat-openbsd</td></tr>
<tr><td><a href="https://github.com/UnknownHacker1/rea-groundtruth"><img src="https://opengraph.githubassets.com/1/UnknownHacker1/rea-groundtruth" width="160" alt="UnknownHacker1/rea-groundtruth"></a></td><td><a href="https://github.com/UnknownHacker1/rea-groundtruth"><b>rea-groundtruth</b></a><br><sub>UnknownHacker1</sub></td><td>以真實原始碼檢驗 REA 的分析報告</td></tr>
<tr><td><a href="https://github.com/az9713/REA-demo"><img src="https://opengraph.githubassets.com/1/az9713/REA-demo" width="160" alt="az9713/REA-demo"></a></td><td><a href="https://github.com/az9713/REA-demo"><b>REA-demo</b></a><br><sub>az9713</sub></td><td>讓 REA 分析它自己，附可證偽的預測</td></tr>
</table>

<a id="atlas-tooling"></a>

## 逆向工具

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/morluto/rea"><img src="https://raw.githubusercontent.com/morluto/rea/main/docs/assets/rea-hopper-analysis.png" width="160" alt="morluto/rea"></a></td><td><a href="https://github.com/morluto/rea"><b>rea</b></a><br><sub>morluto</sub></td><td>Evidence-oriented CLI and MCP toolkit for native, Android, JavaScript/Electron and firmware analysis; third-party engines are separate.</td></tr>
<tr><td><a href="https://github.com/NationalSecurityAgency/ghidra"><img src="images/ghidra-gui.png" width="160" alt="NationalSecurityAgency/ghidra"></a></td><td><a href="https://github.com/NationalSecurityAgency/ghidra"><b>ghidra</b></a><br><sub>NationalSecurityAgency</sub></td><td>NSA 開源的免費反編譯/反組譯套件</td></tr>
<tr><td>—</td><td><a href="https://github.com/ChromeDevTools/chrome-devtools-mcp"><b>chrome-devtools-mcp</b></a><br><sub>ChromeDevTools</sub></td><td>Official Chrome DevTools integration for agent-driven browser inspection, network debugging, performance traces and automation.</td></tr>
<tr><td><a href="https://github.com/WerWolv/ImHex"><img src="images/imhex-gui.png" width="160" alt="WerWolv/ImHex"></a></td><td><a href="https://github.com/WerWolv/ImHex"><b>ImHex</b></a><br><sub>WerWolv</sub></td><td>內建模式語言、能幫你解析結構的十六進位編輯器</td></tr>
<tr><td><a href="https://github.com/skylot/jadx"><img src="https://user-images.githubusercontent.com/118523/142730720-839f017e-38db-423e-b53f-39f5f0a0316f.png" width="160" alt="skylot/jadx"></a></td><td><a href="https://github.com/skylot/jadx"><b>jadx</b></a><br><sub>skylot</sub></td><td>把 Android APK 還原成可讀的 Java</td></tr>
<tr><td><a href="https://github.com/x64dbg/x64dbg"><img src="https://raw.githubusercontent.com/x64dbg/x64dbg/development/.github/screenshots/cpu-light.png" width="160" alt="x64dbg/x64dbg"></a></td><td><a href="https://github.com/x64dbg/x64dbg"><b>x64dbg</b></a><br><sub>x64dbg</sub></td><td>Windows 程式首選的開源除錯器</td></tr>
<tr><td><a href="https://github.com/storytold/craft-anything"><img src="https://raw.githubusercontent.com/storytold/craft-anything/main/docs/images/workbench.png" width="160" alt="storytold/craft-anything"></a></td><td><a href="https://github.com/storytold/craft-anything"><b>craft-anything</b></a><br><sub>storytold</sub></td><td>面向網站、應用與遊戲的 Rust 逆向分析和 AI 重建工作台，提供 CLI/MCP；處於早期 Alpha，部分動態分析與代理整合尚未充分驗證。</td></tr>
<tr><td><a href="https://github.com/zhaoxuya520/reverse-skill"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@main/reverse-skill/reverse-skill.webp" width="160" alt="zhaoxuya520/reverse-skill"></a></td><td><a href="https://github.com/zhaoxuya520/reverse-skill"><b>reverse-skill</b></a><br><sub>zhaoxuya520</sub></td><td>Agent skill router and playbooks for Android, native binaries, JavaScript, CTF and firmware, with evidence and reporting workflows.</td></tr>
<tr><td>—</td><td><a href="https://github.com/microsoft/playwright-mcp"><b>playwright-mcp</b></a><br><sub>microsoft</sub></td><td>Official Playwright MCP server for structured accessibility-based browser interaction and exploratory testing.</td></tr>
<tr><td><a href="https://github.com/iBotPeaches/Apktool"><img src="images/apktool-terminal.png" width="160" alt="iBotPeaches/Apktool"></a></td><td><a href="https://github.com/iBotPeaches/Apktool"><b>Apktool</b></a><br><sub>iBotPeaches</sub></td><td>解包、閱讀並重新封裝 Android APK</td></tr>
<tr><td><a href="https://github.com/icsharpcode/ILSpy"><img src="https://opengraph.githubassets.com/1/icsharpcode/ILSpy" width="160" alt="icsharpcode/ILSpy"></a></td><td><a href="https://github.com/icsharpcode/ILSpy"><b>ILSpy</b></a><br><sub>icsharpcode</sub></td><td>把任何 .NET 組件還原成 C#</td></tr>
<tr><td><a href="https://github.com/radareorg/radare2"><img src="https://raw.githubusercontent.com/radareorg/radare2/master/doc/images/shot.png" width="160" alt="radareorg/radare2"></a></td><td><a href="https://github.com/radareorg/radare2"><b>radare2</b></a><br><sub>radareorg</sub></td><td>可用腳本操控的命令列逆向工程框架</td></tr>
<tr><td><a href="https://github.com/frida/frida"><img src="images/frida-terminal.png" width="160" alt="frida/frida"></a></td><td><a href="https://github.com/frida/frida"><b>frida</b></a><br><sub>frida</sub></td><td>注入任何平台上執行中的程式，即時改寫其行為</td></tr>
<tr><td><a href="https://github.com/rizinorg/cutter"><img src="https://raw.githubusercontent.com/rizinorg/cutter/dev/docs/source/images/screenshot.png" width="160" alt="rizinorg/cutter"></a></td><td><a href="https://github.com/rizinorg/cutter"><b>cutter</b></a><br><sub>rizinorg</sub></td><td>基於 Rizin、容易上手的逆向工程圖形介面</td></tr>
<tr><td><a href="https://github.com/microsoft/playwright-cli"><img src="https://github.com/user-attachments/assets/99df739d-106a-4520-b004-bb315db41da7" width="160" alt="microsoft/playwright-cli"></a></td><td><a href="https://github.com/microsoft/playwright-cli"><b>playwright-cli</b></a><br><sub>microsoft</sub></td><td>Playwright command-line browser actions and reusable agent skills for screenshots, selectors, recordings and testing.</td></tr>
</table>

<details>
<summary>查看此分類的所有專案 (+151)</summary>

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/Gallopsled/pwntools"><img src="https://raw.githubusercontent.com/Gallopsled/pwntools/stable/docs/source/logo.png?raw=true" width="160" alt="Gallopsled/pwntools"></a></td><td><a href="https://github.com/Gallopsled/pwntools"><b>pwntools</b></a><br><sub>Gallopsled</sub></td><td>Python framework for CTF experiments and binary-analysis automation; component licenses vary.</td></tr>
<tr><td><a href="https://github.com/mrexodia/ida-pro-mcp"><img src="https://img.youtube.com/vi/iFxNuk3kxhk/0.jpg" width="160" alt="mrexodia/ida-pro-mcp"></a></td><td><a href="https://github.com/mrexodia/ida-pro-mcp"><b>ida-pro-mcp</b></a><br><sub>mrexodia</sub></td><td>IDA Pro MCP 橋接；上游現建議使用 Hex-Rays 官方 HexRaysSA/ida-mcp。</td></tr>
<tr><td><a href="https://github.com/LaurieWired/GhidraMCP"><img src="https://github.com/user-attachments/assets/4986d702-be3f-4697-acce-aea55cd79ad3" width="160" alt="LaurieWired/GhidraMCP"></a></td><td><a href="https://github.com/LaurieWired/GhidraMCP"><b>GhidraMCP</b></a><br><sub>LaurieWired</sub></td><td>一個橋接工具，讓 AI 助手（比如 Claude）能直接控制免費的逆向工具 Ghidra。AI 可以幫你反編譯程式、給函式改名、分析二進位檔案。</td></tr>
<tr><td><a href="https://github.com/dnSpyEx/dnSpy"><img src="https://raw.githubusercontent.com/dnSpyEx/dnSpy/master/images/debug-animated.gif" width="160" alt="dnSpyEx/dnSpy"></a></td><td><a href="https://github.com/dnSpyEx/dnSpy"><b>dnSpy</b></a><br><sub>dnSpyEx</sub></td><td>不需原始碼即可除錯和修改 .NET 組件</td></tr>
<tr><td>—</td><td><a href="https://github.com/Jakeschincariol/replica-skill"><b>replica-skill</b></a><br><sub>Jakeschincariol</sub></td><td>A clean-room product-reconstruction skill suite for researching public interfaces, planning original implementations and checking functional and visual parity.</td></tr>
<tr><td><a href="https://github.com/pwndbg/pwndbg"><img src="https://github.com/pwndbg/pwndbg/assets/150354584/77b2e438-898f-416f-a989-4bef30759627" width="160" alt="pwndbg/pwndbg"></a></td><td><a href="https://github.com/pwndbg/pwndbg"><b>pwndbg</b></a><br><sub>pwndbg</sub></td><td>GDB and LLDB extension for low-level debugging and reverse engineering; LLDB support is still early-stage.</td></tr>
<tr><td>—</td><td><a href="https://github.com/wtsxdev/reverse-engineering"><b>reverse-engineering</b></a><br><sub>wtsxDev</sub></td><td>經典的逆向工程資源、工具與學習資料精選列表</td></tr>
<tr><td><a href="https://github.com/unicorn-engine/unicorn"><img src="https://raw.githubusercontent.com/unicorn-engine/unicorn/master/docs/unicorn-logo.png" width="160" alt="unicorn-engine/unicorn"></a></td><td><a href="https://github.com/unicorn-engine/unicorn"><b>unicorn</b></a><br><sub>unicorn-engine</sub></td><td>Multi-architecture CPU emulation framework for isolated code execution, instrumentation and reverse-engineering experiments.</td></tr>
<tr><td><a href="https://github.com/sensepost/objection"><img src="https://raw.githubusercontent.com/sensepost/objection/master/images/objection.png" width="160" alt="sensepost/objection"></a></td><td><a href="https://github.com/sensepost/objection"><b>objection</b></a><br><sub>sensepost</sub></td><td>Frida-based runtime exploration and security assessment toolkit for authorized Android and iOS applications.</td></tr>
<tr><td><a href="https://github.com/angr/angr">預覽暫時無法顯示 · 查看原始專案</a></td><td><a href="https://github.com/angr/angr"><b>angr</b></a><br><sub>angr</sub></td><td>在 Python 裡進行符號執行與二進位分析</td></tr>
<tr><td><a href="https://github.com/capstone-engine/capstone"><img src="https://www.capstone-engine.org/img/capstone.png" width="160" alt="capstone-engine/capstone"></a></td><td><a href="https://github.com/capstone-engine/capstone"><b>capstone</b></a><br><sub>capstone-engine</sub></td><td>多架構反組譯框架，常被逆向工具作為底層引擎使用。</td></tr>
<tr><td>—</td><td><a href="https://github.com/SimoneAvogadro/android-reverse-engineering-skill"><b>android-reverse-engineering-skill</b></a><br><sub>SimoneAvogadro</sub></td><td>Android static-analysis skill for APK/XAPK/JAR/AAR inspection, Kotlin metadata recovery and HTTP API documentation.</td></tr>
<tr><td><a href="https://github.com/avast/retdec"><img src="https://user-images.githubusercontent.com/20342097/35865940-2288d66a-0b56-11e8-9a92-d154b7111053.png" width="160" alt="avast/retdec"></a></td><td><a href="https://github.com/avast/retdec"><b>retdec</b></a><br><sub>avast</sub></td><td>把多種架構的機器碼反編譯成 C</td></tr>
<tr><td><a href="https://github.com/qybaihe/bla"><img src="images/bla-og.png" width="160" alt="qybaihe/bla"></a></td><td><a href="https://github.com/qybaihe/bla"><b>bla</b></a><br><sub>qybaihe</sub></td><td>給軟體建置產物加上誘餌和雜訊，讓 AI 逆向工具浪費大量 token，程式本身執行完全一樣。</td></tr>
<tr><td>—</td><td><a href="https://github.com/WebAssembly/wabt"><b>wabt</b></a><br><sub>WebAssembly</sub></td><td>WebAssembly toolkit for binary/text conversion, validation, disassembly, interpretation and C translation.</td></tr>
<tr><td><a href="https://github.com/albertan017/LLM4Decompile"><img src="https://raw.githubusercontent.com/albertan017/LLM4Decompile/main/samples/results_refine_final.png" width="160" alt="albertan017/LLM4Decompile"></a></td><td><a href="https://github.com/albertan017/LLM4Decompile"><b>LLM4Decompile</b></a><br><sub>albertan017</sub></td><td>基於 LLM 的二進位反編譯研究模型與工具（開源權重）。</td></tr>
<tr><td>—</td><td><a href="https://github.com/androguard/androguard"><b>androguard</b></a><br><sub>androguard</sub></td><td>Python framework for APK/DEX structure and cross-reference analysis; development-branch capabilities may differ from PyPI releases.</td></tr>
<tr><td><a href="https://github.com/bethington/ghidra-mcp"><img src="https://opengraph.githubassets.com/644e077ce9f66c8c04b0eb062e65f17bc2869f1f79bcf2ae86302fa537cc8e5a/bethington/ghidra-mcp" width="160" alt="bethington/ghidra-mcp"></a></td><td><a href="https://github.com/bethington/ghidra-mcp"><b>ghidra-mcp</b></a><br><sub>bethington</sub></td><td>給 AI 代理提供 200 多個工具的 MCP 伺服器，讓它們能在 Ghidra 裡做逆向工程。</td></tr>
<tr><td><a href="https://github.com/mandiant/capa"><img src="https://raw.githubusercontent.com/mandiant/capa/master/doc/img/capa_web_explorer.png" width="160" alt="mandiant/capa"></a></td><td><a href="https://github.com/mandiant/capa"><b>capa</b></a><br><sub>mandiant</sub></td><td>問程式一句「你能做什麼」，得到對應 ATT&amp;CK 的答案</td></tr>
<tr><td><a href="https://github.com/jindrapetrik/jpexs-decompiler"><img src="https://opengraph.githubassets.com/09d3f466eb016a2b461e6bbdcdc6c315e0326711842654edc2fd7dd9d77f5eaf/jindrapetrik/jpexs-decompiler" width="160" alt="jindrapetrik/jpexs-decompiler"></a></td><td><a href="https://github.com/jindrapetrik/jpexs-decompiler"><b>jpexs-decompiler</b></a><br><sub>jindrapetrik</sub></td><td>免費開源的 Adobe Flash SWF 反編譯器和編輯器，可以提取和修改 ActionScript、圖片和聲音。</td></tr>
<tr><td>—</td><td><a href="https://github.com/aicodeking/leanrea"><b>leanrea</b></a><br><sub>aicodeking</sub></td><td>輕量 skill，替代 REA 的 MCP 層，讓 agent 直接呼叫 CLI 工具</td></tr>
<tr><td>—</td><td><a href="https://github.com/alphaSeclab/awesome-reverse-engineering"><b>awesome-reverse-engineering</b></a><br><sub>alphaSeclab</sub></td><td>涵蓋主流平台與領域的大型逆向工程工具與資源精選列表。</td></tr>
<tr><td>—</td><td><a href="https://github.com/elripalda/RecompLauncher"><b>RecompLauncher</b></a></td><td>一個啟動器，能一站式查找、安裝、更新和遊玩各種 PC 重編譯專案。</td></tr>
<tr><td><a href="https://github.com/rizinorg/rizin"><img src="https://rizin.re/images/rizin_preview.png" width="160" alt="rizinorg/rizin"></a></td><td><a href="https://github.com/rizinorg/rizin"><b>rizin</b></a><br><sub>rizinorg</sub></td><td>源自 radare2 的 UNIX 風格逆向工程框架</td></tr>
<tr><td><a href="https://github.com/mandiant/flare-floss"><img src="images/floss-terminal.png" width="160" alt="mandiant/flare-floss"></a></td><td><a href="https://github.com/mandiant/flare-floss"><b>flare-floss</b></a><br><sub>mandiant</sub></td><td>把惡意軟體裡隱藏、混淆過的字串挖出來</td></tr>
<tr><td><a href="https://github.com/JusticeRage/Gepetto"><img src="https://raw.githubusercontent.com/JusticeRage/Gepetto/main/readme/usage.png?raw=true" width="160" alt="JusticeRage/Gepetto"></a></td><td><a href="https://github.com/JusticeRage/Gepetto"><b>Gepetto</b></a><br><sub>JusticeRage</sub></td><td>IDA Pro 外掛，用語言模型在逆向過程中解釋、重新命名與註解函式。</td></tr>
<tr><td>—</td><td><a href="https://github.com/SubmitGame/awesome-decomp-games"><b>awesome-decomp-games</b></a><br><sub>SubmitGame</sub></td><td>評級並自動刷新的遊戲反編譯、靜態重編譯、源碼移植與引擎重製列表</td></tr>
<tr><td><a href="https://github.com/google/bindiff"><img src="https://zynamics.com/images/bindiff_scr1_s.gif" width="160" alt="google/bindiff"></a></td><td><a href="https://github.com/google/bindiff"><b>bindiff</b></a><br><sub>google</sub></td><td>找出兩個版本的二進位檔之間改了什麼</td></tr>
<tr><td><a href="https://github.com/j4k0xb/webcrack"><img src="https://user-images.githubusercontent.com/55899582/231488871-e83fb827-1b25-4ec9-a326-b14244677e87.png" width="160" alt="j4k0xb/webcrack"></a></td><td><a href="https://github.com/j4k0xb/webcrack"><b>webcrack</b></a><br><sub>j4k0xb</sub></td><td>JavaScript deobfuscation and bundle-unpacking tool for supported obfuscator.io, webpack and Browserify patterns.</td></tr>
<tr><td><a href="https://github.com/zinja-coder/jadx-ai-mcp"><img src="https://raw.githubusercontent.com/zinja-coder/jadx-ai-mcp/jadx-ai/docs/assets/img_3.png" width="160" alt="zinja-coder/jadx-ai-mcp"></a></td><td><a href="https://github.com/zinja-coder/jadx-ai-mcp"><b>jadx-ai-mcp</b></a><br><sub>zinja-coder</sub></td><td>JADX 的 MCP 外掛，讓 AI Agent 反編譯並瀏覽 Android APK / DEX。</td></tr>
<tr><td>—</td><td><a href="https://github.com/morluto/awesome-reverse-engineering"><b>awesome-reverse-engineering</b></a><br><sub>morluto</sub></td><td>逆向工具與學習資源的精選入門列表（二進位、應用、韌體、格式、協定）。由 REA 作者維護。</td></tr>
<tr><td>—</td><td><a href="https://github.com/P4nda0s/reverse-skills"><b>reverse-skills</b></a><br><sub>P4nda0s</sub></td><td>Skills for interpreting IDA exports, recovering symbols and structures, and Frida/Unicorn-assisted analysis; MIT is claimed only in the README.</td></tr>
<tr><td><a href="https://github.com/cranebeaker/coop-anything"><img src="https://coopanything.app/assets/share/home.jpg?v=36a840d06a" width="160" alt="cranebeaker/coop-anything"></a></td><td><a href="https://github.com/cranebeaker/coop-anything"><b>coop-anything</b></a><br><sub>cranebeaker</sub></td><td>用 REA 調查入口，為單機遊戲添加合作模式的 MCP 伺服器與技能</td></tr>
<tr><td>—</td><td><a href="https://github.com/R0Y00/Xbox2Windows"><b>Xbox2Windows</b></a><br><sub>R0Y00</sub></td><td>Xbox Series X|S（Scarlett）靜態重編譯研究：把機器碼譯成 C++、著色器譯成 DXIL，在 x64 Windows + D3D12 上原生執行。含原始碼建置的 CPU/GPU 測試。完整遊戲啟動尚未驗證。</td></tr>
<tr><td>—</td><td><a href="https://github.com/P4nda0s/IDA-NO-MCP"><b>IDA-NO-MCP</b></a><br><sub>P4nda0s</sub></td><td>Exports IDA decompilation and call relationships into agent-readable files; no explicit root license file was found.</td></tr>
<tr><td><a href="https://github.com/alexgaoth/awesome-reverse-engineered"><img src="https://raw.githubusercontent.com/alexgaoth/awesome-reverse-engineered/main/assets/site.png" width="160" alt="alexgaoth/awesome-reverse-engineered"></a></td><td><a href="https://github.com/alexgaoth/awesome-reverse-engineered"><b>awesome-reverse-engineered</b></a><br><sub>alexgaoth</sub></td><td>一個很大的可搜尋目錄，收錄了超過 1.7 萬個開源專案。這些專案存在是因為有人把閉源的應用、遊戲、API 或裝置逆向了。它還有自己的搜尋網站和 MCP，方便 AI 查詢。</td></tr>
<tr><td><a href="https://github.com/HexRaysSA/ida-mcp"><img src="https://opengraph.githubassets.com/1/HexRaysSA/ida-mcp" width="160" alt="HexRaysSA/ida-mcp"></a></td><td><a href="https://github.com/HexRaysSA/ida-mcp"><b>ida-mcp</b></a><br><sub>HexRaysSA</sub></td><td>Hex-Rays 官方的 IDA MCP 服務</td></tr>
<tr><td>—</td><td><a href="https://github.com/WhiteNightShadow/hello_js_reverse_skill"><b>hello_js_reverse_skill</b></a><br><sub>WhiteNightShadow</sub></td><td>A JavaScript-analysis skill that routes signature, obfuscation, cookie and WASM investigations through controlled experiments and browser evidence.</td></tr>
<tr><td>—</td><td><a href="https://github.com/LING71671/open-reverselab"><b>open-reverselab</b></a><br><sub>LING71671</sub></td><td>Agent-oriented reverse-engineering workbench combining MCP tools, a knowledge base and evidence workspaces; review the license and disclaimer.</td></tr>
<tr><td>—</td><td><a href="https://github.com/webrecorder/browsertrix-crawler"><b>browsertrix-crawler</b></a><br><sub>webrecorder</sub></td><td>High-fidelity browser-based crawler that captures web content through CDP inside a standalone container.</td></tr>
<tr><td><a href="https://github.com/ghidraninja/ghidra_scripts"><img src="https://raw.githubusercontent.com/ghidraninja/ghidra_scripts/master/images/binwalk.png" width="160" alt="ghidraninja/ghidra_scripts"></a></td><td><a href="https://github.com/ghidraninja/ghidra_scripts"><b>ghidra_scripts</b></a><br><sub>ghidraninja</sub></td><td>實用 Ghidra 腳本合集，從 binwalk 到 YARA</td></tr>
<tr><td><a href="https://github.com/pionxzh/wakaru"><img src="https://wakarujs.com/public/og.png" width="160" alt="pionxzh/wakaru"></a></td><td><a href="https://github.com/pionxzh/wakaru"><b>wakaru</b></a><br><sub>pionxzh</sub></td><td>JavaScript decompiler and bundle unpacker that recovers readable modules and modern syntax from minified or transpiled production builds.</td></tr>
<tr><td><a href="https://github.com/Noelo-Lab/kuna"><img src="https://raw.githubusercontent.com/Noelo-Lab/kuna/main/assets/kuna_transparent.png" width="160" alt="Noelo-Lab/kuna"></a></td><td><a href="https://github.com/Noelo-Lab/kuna"><b>kuna</b></a><br><sub>Noelo-Lab</sub></td><td>一個面向AI智能體優先的反編譯器，用Rust從Ghidra移植而來，專門設計成讓AI代理能自動持續改進它。</td></tr>
<tr><td><a href="https://github.com/cyberkaida/reverse-engineering-assistant"><img src="images/reva-card.jpg" width="160" alt="cyberkaida/reverse-engineering-assistant"></a></td><td><a href="https://github.com/cyberkaida/reverse-engineering-assistant"><b>reverse-engineering-assistant</b></a><br><sub>cyberkaida</sub></td><td>另一種讓 AI 控制 Ghidra（NSA 出的免費逆向工具）的方法。它給 AI 很多小而專注的工具，這樣分析大程式時不容易暈。</td></tr>
<tr><td><a href="https://github.com/MiaAI-Lab/sparkDash"><img src="https://mia-ai.net/assets/img/lab/projects/sparkdash/overview-1600.webp" width="160" alt="MiaAI-Lab/sparkDash"></a></td><td><a href="https://github.com/MiaAI-Lab/sparkDash"><b>sparkDash</b></a><br><sub>MiaAI-Lab</sub></td><td>整合 REA 長時分析任務、按需載入結果的多裝置儀表板</td></tr>
<tr><td><a href="https://github.com/zinja-coder/jadx-mcp-server"><img src="https://raw.githubusercontent.com/zinja-coder/jadx-mcp-server/main/static/image.png" width="160" alt="zinja-coder/jadx-mcp-server"></a></td><td><a href="https://github.com/zinja-coder/jadx-mcp-server"><b>jadx-mcp-server</b></a><br><sub>zinja-coder</sub></td><td>MCP server that exposes Android decompilation context through the companion JADX-AI-MCP plugin.</td></tr>
<tr><td><a href="https://github.com/venshine/decompile-apk"><img src="https://raw.githubusercontent.com/venshine/decompile-apk/master/screenshot/demo.gif" width="160" alt="venshine/decompile-apk"></a></td><td><a href="https://github.com/venshine/decompile-apk"><b>decompile-apk</b></a><br><sub>venshine</sub></td><td>自動化開源工具，把 Android APK 反編譯成可讀的 Java 原始碼和資源檔案。</td></tr>
<tr><td><a href="https://github.com/symgraph/GhidrAssist"><img src="https://github.com/user-attachments/assets/f5476e0d-5e30-4855-90a9-e0dbf39e16c7" width="160" alt="symgraph/GhidrAssist"></a></td><td><a href="https://github.com/symgraph/GhidrAssist"><b>GhidrAssist</b></a><br><sub>symgraph</sub></td><td>Ghidra 的 LLM 擴充，輔助重新命名、解釋與分析反編譯程式碼。</td></tr>
<tr><td>—</td><td><a href="https://github.com/nforest/awesome-decompilation"><b>awesome-decompilation</b></a><br><sub>nforest</sub></td><td>反編譯相關資源、論文、中間表示與專案的精選列表。</td></tr>
<tr><td><a href="https://github.com/decompme/decomp.me"><img src="https://opengraph.githubassets.com/1/decompme/decomp.me" width="160" alt="decompme/decomp.me"></a></td><td><a href="https://github.com/decompme/decomp.me"><b>decomp.me</b></a><br><sub>decompme</sub></td><td>在瀏覽器裡協作反編譯，一起挑戰完全匹配</td></tr>
<tr><td><a href="https://github.com/1llu50ry/Decompile"><img src="https://repository-images.githubusercontent.com/1405229384/ac247ced-48ee-41ea-a637-b9da6ee7f8bc" width="160" alt="1llu50ry/Decompile"></a></td><td><a href="https://github.com/1llu50ry/Decompile"><b>Decompile</b></a><br><sub>1llu50ry</sub></td><td>一個 MCP 伺服器，讓 AI 智能體能呼叫幾十種逆向工具（Ghidra、IDA、radare2、Frida 等），還帶大量技能知識庫，用來分析二進位和遊戲。</td></tr>
<tr><td><a href="https://github.com/Fausto-404/js-reverse-automation--skill"><img src="https://github.com/user-attachments/assets/fc13f276-f667-486a-8506-221c0c55507e" width="160" alt="Fausto-404/js-reverse-automation--skill"></a></td><td><a href="https://github.com/Fausto-404/js-reverse-automation--skill"><b>js-reverse-automation--skill</b></a><br><sub>Fausto-404</sub></td><td>An evidence-driven JavaScript workflow that combines Chrome DevTools MCP with runtime probes and JSRPC, Flask and Burp artifact generation.</td></tr>
<tr><td>—</td><td><a href="https://github.com/WhiteNightShadow/camoufox-reverse-mcp"><b>camoufox-reverse-mcp</b></a><br><sub>WhiteNightShadow</sub></td><td>Camoufox-based MCP server for JavaScript runtime inspection, script search, network capture, hooks and offline signer verification.</td></tr>
<tr><td>—</td><td><a href="https://github.com/lemonadesaltbagel/crab"><b>crab</b></a><br><sub>lemonadesaltbagel</sub></td><td>一個 MCP 工具，讓 AI 把任何軟體當成純黑盒來觀察（只看它做什麼，不看程式碼），然後做一個行為完全一樣的乾淨室版本。</td></tr>
<tr><td>—</td><td><a href="https://github.com/radareorg/r2ai"><b>r2ai</b></a><br><sub>radareorg</sub></td><td>radare2 的基於 LLM 的逆向工具與插件</td></tr>
<tr><td>—</td><td><a href="https://github.com/dnakov/frida-mcp"><b>frida-mcp</b></a><br><sub>dnakov</sub></td><td>Community MCP bridge for Frida devices, processes and JavaScript sessions; check maintenance and version compatibility.</td></tr>
<tr><td><a href="https://github.com/fosdickio/binary_ninja_mcp"><img src="https://raw.githubusercontent.com/fosdickio/binary_ninja_mcp/main/images/plugin-manager-listing.png" width="160" alt="fosdickio/binary_ninja_mcp"></a></td><td><a href="https://github.com/fosdickio/binary_ninja_mcp"><b>binary_ninja_mcp</b></a><br><sub>fosdickio</sub></td><td>讓 LLM Agent 驅動 Binary Ninja 的 MCP 伺服器（反編譯、交叉參照、重新命名、註解）。</td></tr>
<tr><td>—</td><td><a href="https://github.com/abedegno/borland-reborn"><b>borland-reborn</b></a><br><sub>abedegno</sub></td><td>把閉源的 Borland DOS 編譯器還原成開源程式碼，能逐位元組重建原版二進位檔。首發涵蓋 Borland C++ 2.0 的 BCC.EXE。</td></tr>
<tr><td><a href="https://github.com/songshikang0111/awesome-REA-cases"><img src="https://raw.githubusercontent.com/songshikang0111/awesome-REA-cases/main/assets/rea-banner.png" width="160" alt="songshikang0111/awesome-REA-cases"></a></td><td><a href="https://github.com/songshikang0111/awesome-REA-cases"><b>awesome-REA-cases</b></a><br><sub>songshikang0111</sub></td><td>經常更新的案例集，記錄 AI 代理和 REA 如何逆向或重寫閉源軟體和遊戲。</td></tr>
<tr><td>—</td><td><a href="https://github.com/maluramichael/awesome-reverse-engineer-anything"><b>awesome-reverse-engineer-anything</b></a><br><sub>maluramichael</sub></td><td>每天更新的列表，收錄那些把閉源應用、遊戲、主機和裝置逆向成開源專案的作品，以及他們用到的工具。</td></tr>
<tr><td><a href="https://github.com/radareorg/radare2-mcp"><img src="https://raw.githubusercontent.com/radareorg/radare2-mcp/main/r2mcp.png" width="160" alt="radareorg/radare2-mcp"></a></td><td><a href="https://github.com/radareorg/radare2-mcp"><b>radare2-mcp</b></a><br><sub>radareorg</sub></td><td>radare2 官方 MCP stdio 伺服器</td></tr>
<tr><td><a href="https://github.com/TGP482/XboxXBERecomp"><img src="https://opengraph.githubassets.com/2b79758b5e714943b2cb78b128723b30c24d721fff1df78e36a7bf0a76ce48da/TGP482/XboxXBERecomp" width="160" alt="TGP482/XboxXBERecomp"></a></td><td><a href="https://github.com/TGP482/XboxXBERecomp"><b>XboxXBERecomp</b></a><br><sub>TGP482</sub></td><td>把原版 Xbox 遊戲檔案轉成能直接在 Windows 上跑的原生程式的免費工具，不用模擬器。</td></tr>
<tr><td><a href="https://github.com/n-delic/decompdecomp"><img src="https://decomp.ndelic.com/og.png" width="160" alt="n-delic/decompdecomp"></a></td><td><a href="https://github.com/n-delic/decompdecomp"><b>decompdecomp</b></a><br><sub>n-delic</sub></td><td>讓 AI 代理把你擁有的遊戲反編譯成能逐位元組重建原版的 C/C++ 的桌面工具。</td></tr>
<tr><td>—</td><td><a href="https://github.com/exoteric33/ps2-native-recomp"><b>ps2-native-recomp</b></a><br><sub>exoteric33</sub></td><td>把你自己的 PS2 遊戲光碟靜態重編譯成原生 Windows/Linux 程式</td></tr>
<tr><td><a href="https://github.com/Laupetin/OpenAssetTools"><img src="https://opengraph.githubassets.com/19c0498d73fabb1337ca6bb478c40dc162c6274623afecd9390029cb06b0cbd3/Laupetin/OpenAssetTools" width="160" alt="Laupetin/OpenAssetTools"></a></td><td><a href="https://github.com/Laupetin/OpenAssetTools"><b>OpenAssetTools</b></a><br><sub>Laupetin</sub></td><td>開源工具集，用來提取和修改老版《決勝時刻》遊戲的資源檔案。</td></tr>
<tr><td>—</td><td><a href="https://github.com/sp00nznet/pcrecomp"><b>pcrecomp</b></a><br><sub>sp00nznet</sub></td><td>一套統一工具箱，用來拆解老舊PC軟體（DOS、Windows 16/32/64位等），然後重新編譯成現代原生程式碼，在Windows、Linux等系統上直接執行，不需要模擬器。</td></tr>
<tr><td><a href="https://github.com/isledecomp/reccmp"><img src="images/reccmp-og.png" width="160" alt="isledecomp/reccmp"></a></td><td><a href="https://github.com/isledecomp/reccmp"><b>reccmp</b></a><br><sub>isledecomp</sub></td><td>一套幫人檢查重寫的遊戲程式碼是否和原版二進位一致的工具，最早是為《樂高島》反編譯專案做的。</td></tr>
<tr><td><a href="https://github.com/SwitchRECOMP-Dev/Switch2RECOMP"><img src="https://opengraph.githubassets.com/1/SwitchRECOMP-Dev/Switch2RECOMP" width="160" alt="SwitchRECOMP-Dev/Switch2RECOMP"></a></td><td><a href="https://github.com/SwitchRECOMP-Dev/Switch2RECOMP"><b>Switch2RECOMP</b></a><br><sub>SwitchRECOMP-Dev</sub></td><td>一個免費開源工具，能把任天堂 Switch 和 Switch 2 遊戲的機器碼一次性翻譯成原生 Windows 或 Linux 程式，讓你用自己的遊戲副本在電腦上直接玩，不用模擬器。</td></tr>
<tr><td>—</td><td><a href="https://github.com/crowdere/Awesome-RE-MCP"><b>Awesome-RE-MCP</b></a><br><sub>crowdere</sub></td><td>精選帶 MCP 伺服器的逆向工程工具列表，方便 AI 助手驅動 Ghidra、IDA 等工具進行分析。</td></tr>
<tr><td><a href="https://github.com/ruvnet/rudevolution"><img src="images/rudevolution-og.jpg" width="160" alt="ruvnet/rudevolution"></a></td><td><a href="https://github.com/ruvnet/rudevolution"><b>rudevolution</b></a><br><sub>ruvnet</sub></td><td>用 AI 把壓縮後的 JavaScript 套件反編譯成可讀程式碼，恢復函式名稱與模組結構，並附完整性檢查，方便研究閉源網頁應用。</td></tr>
<tr><td><a href="https://github.com/GF007/game-rebuild-kit"><img src="https://opengraph.githubassets.com/1/GF007/game-rebuild-kit" width="160" alt="GF007/game-rebuild-kit"></a></td><td><a href="https://github.com/GF007/game-rebuild-kit"><b>game-rebuild-kit</b></a><br><sub>GF007</sub></td><td>一套工具和技能，幫助 AI 代理把任何閉源遊戲拆開，弄懂它的邏輯、動畫和畫面是怎麼工作的，然後把有意思的部分重新做出來。</td></tr>
<tr><td><a href="https://github.com/Wholiver/metis-reverse"><img src="https://raw.githubusercontent.com/Wholiver/metis-reverse/main/docs/images/readme/en/verify-v2.png" width="160" alt="metis-reverse"></a></td><td><a href="https://github.com/Wholiver/metis-reverse"><b>metis-reverse</b></a></td><td>給 AI 程式助手用的開源 MCP 工具，可以分析閉源二進位、反編譯函式，並把證據一起帶上。</td></tr>
<tr><td><a href="https://github.com/DiscoverBox/awesome-ai-reverse-engineering"><img src="images/awesome-ai-re-og.jpg" width="160" alt="DiscoverBox/awesome-ai-reverse-engineering"></a></td><td><a href="https://github.com/DiscoverBox/awesome-ai-reverse-engineering"><b>awesome-ai-reverse-engineering</b></a><br><sub>DiscoverBox</sub></td><td>一份精心整理的 AI 逆向工程工具清單，收錄 MCP 伺服器、技能、外掛與智能體，涵蓋網站、原生二進位、Android/iOS 應用與網路流量。</td></tr>
<tr><td><a href="https://github.com/ShadowSwaps/REA-Reconstruction-Companion"><img src="https://opengraph.githubassets.com/1/ShadowSwaps/REA-Reconstruction-Companion" width="160" alt="ShadowSwaps/REA-Reconstruction-Companion"></a></td><td><a href="https://github.com/ShadowSwaps/REA-Reconstruction-Companion"><b>REA-Reconstruction-Companion</b></a><br><sub>ShadowSwaps</sub></td><td>讓重建過程隨時有證據可查的 AI 代理技能</td></tr>
<tr><td><a href="https://github.com/seifhassine/REasy"><img src="images/reasy-og.png" width="160" alt="seifhassine/REasy"></a></td><td><a href="https://github.com/seifhassine/REasy"><b>REasy</b></a><br><sub>seifhassine</sub></td><td>一個免費工具包，可以開啟、編輯並重新打包卡普空 RE 引擎遊戲（如惡靈古堡、魔物獵人）用的檔案。</td></tr>
<tr><td>—</td><td><a href="https://github.com/giveen/decomp.anything"><b>decomp.anything</b></a><br><sub>giveen</sub></td><td>停更的匹配式反編譯器 decomp.wtf 的活躍分支；增加了 Windows/Linux 二進位支援，並接入 REA，讓 AI 也能逆向非遊戲程式。</td></tr>
<tr><td><a href="https://github.com/czcdr/dsh-plugin-rea"><img src="https://raw.githubusercontent.com/czcdr/dsh-plugin-rea/main/assets/screenshot-1.png" width="160" alt="czcdr/dsh-plugin-rea"></a></td><td><a href="https://github.com/czcdr/dsh-plugin-rea"><b>dsh-plugin-rea</b></a><br><sub>czcdr</sub></td><td>在 DeepSeek Harness 裡使用 REA，自動裝好 Ghidra</td></tr>
<tr><td><a href="https://github.com/FurkanAnc/totk-launcher"><img src="https://raw.githubusercontent.com/FurkanAnc/totk-launcher/main/docs/settings.png" width="160" alt="FurkanAnc/totk-launcher"></a></td><td><a href="https://github.com/FurkanAnc/totk-launcher"><b>totk-launcher</b></a><br><sub>FurkanAnc</sub></td><td>給現有的《薩爾達傳說 王國之淚》PC 重編譯版做的啟動器：改設定、改按鍵、成就、存檔備份和作弊。</td></tr>
<tr><td><a href="https://github.com/rizinorg/jsdec"><img src="https://opengraph.githubassets.com/1/rizinorg/jsdec" width="160" alt="rizinorg/jsdec"></a></td><td><a href="https://github.com/rizinorg/jsdec"><b>jsdec</b></a><br><sub>rizinorg</sub></td><td>為 Rizin 產生可讀的虛擬 C 碼，手寫組合語言也行</td></tr>
<tr><td><a href="https://github.com/0xshlomil/ida-free-mcp"><img src="https://opengraph.githubassets.com/1/0xshlomil/ida-free-mcp" width="160" alt="0xshlomil/ida-free-mcp"></a></td><td><a href="https://github.com/0xshlomil/ida-free-mcp"><b>ida-free-mcp</b></a><br><sub>0xshlomil</sub></td><td>透過 MCP 讓 AI 代理使用免費版 IDA</td></tr>
<tr><td><a href="https://github.com/akitaonrails/rea-launcher-sdk"><img src="images/launcher-sdk-og.png" width="160" alt="akitaonrails/rea-launcher-sdk"></a></td><td><a href="https://github.com/akitaonrails/rea-launcher-sdk"><b>rea-launcher-sdk</b></a><br><sub>akitaonrails</sub></td><td>一個幫助 AI 程式助手為老 PC 遊戲製作現代啟動器的工具包。它配合 REA 逆向工程工具，讓 AI 能分析原版遊戲並讓它在現在的電腦上跑得更好。</td></tr>
<tr><td><a href="https://github.com/Artesiana/bridge-anything"><img src="https://opengraph.githubassets.com/1/Artesiana/bridge-anything" width="160" alt="Artesiana/bridge-anything"></a></td><td><a href="https://github.com/Artesiana/bridge-anything"><b>bridge-anything</b></a><br><sub>Artesiana</sub></td><td>給 AI 程式代理用的技能，借助 REA 逆向工具去看那些沒有公開介面的老軟體內部，然後建一個小橋讓你的應用能讀寫它的資料。</td></tr>
<tr><td>—</td><td><a href="https://github.com/NightSightProductions/Recomp-Framework"><b>Recomp-Framework</b></a><br><sub>NightSightProductions</sub></td><td>一個開源工具，能把 Windows 遊戲和老舊 Mac 遊戲靜態重編譯成可在蘋果晶片 Mac 上原生執行的程式。被用來製作《毀滅戰士》（2016）重編譯版等專案。</td></tr>
<tr><td><a href="https://github.com/dav1dngy/era-agent"><img src="https://raw.githubusercontent.com/dav1dngy/era-agent/main/docs/assets/screenshots/01-main-workspace.png" width="160" alt="dav1dngy/era-agent"></a></td><td><a href="https://github.com/dav1dngy/era-agent"><b>era-agent</b></a><br><sub>dav1dngy</sub></td><td>證據驅動、會嘗試自我改進的逆向工程 AI 代理</td></tr>
<tr><td><a href="https://github.com/bloodborne-native/bloodborne-recomp"><img src="https://opengraph.githubassets.com/63258707a7e013050b276ecbff0bd2b5e5e4255f40a90cde2cff85163246831a/bloodborne-native/bloodborne-recomp" width="160" alt="bloodborne-native/bloodborne-recomp"></a></td><td><a href="https://github.com/bloodborne-native/bloodborne-recomp"><b>bloodborne-recomp</b></a><br><sub>bloodborne-native</sub></td><td>把你自己擁有的 PS4 遊戲《Bloodborne》轉成能在電腦上直接跑的原生程式碼的免費工具，不用模擬器。</td></tr>
<tr><td><a href="https://github.com/ratman-bit/Rewind-IL2CPP-Decompiler"><img src="https://opengraph.githubassets.com/1/ratman-bit/Rewind-IL2CPP-Decompiler" width="160" alt="ratman-bit/Rewind-IL2CPP-Decompiler"></a></td><td><a href="https://github.com/ratman-bit/Rewind-IL2CPP-Decompiler"><b>Rewind-IL2CPP-Decompiler</b></a><br><sub>ratman-bit</sub></td><td>把用 IL2CPP 編譯成原生程式碼的 Unity 遊戲重新還原成帶真實方法體的可讀 C# 程式碼。</td></tr>
<tr><td><a href="https://github.com/praydog/re-engine-mcp"><img src="https://raw.githubusercontent.com/praydog/re-engine-mcp/master/images/re2dashboard.png" width="160" alt="praydog/re-engine-mcp"></a></td><td><a href="https://github.com/praydog/re-engine-mcp"><b>re-engine-mcp</b></a><br><sub>praydog</sub></td><td>MCP 伺服器，讓 AI 程式代理透過 REFramework 即時查看和修改正在執行的 RE Engine 遊戲（惡靈古堡、魔物獵人等）。</td></tr>
<tr><td>—</td><td><a href="https://github.com/tanepiper/game-frame"><b>game-frame</b></a><br><sub>tanepiper</sub></td><td>讓 AI agent 從發行檔案逆向遊戲的框架</td></tr>
<tr><td><a href="https://github.com/gryszzz/reverse-engineer-everything"><img src="https://raw.githubusercontent.com/gryszzz/reverse-engineer-everything/main/docs/assets/studio/theater.png" width="160" alt="gryszzz/reverse-engineer-everything"></a></td><td><a href="https://github.com/gryszzz/reverse-engineer-everything"><b>reverse-engineer-everything</b></a><br><sub>gryszzz</sub></td><td>基於 REA 引擎的本地工作台和調查工作室，用於有證據支持的軟體分析，檔案不上雲。</td></tr>
<tr><td>—</td><td><a href="https://github.com/nullbrik/RageForge"><b>RageForge</b></a><br><sub>nullbrik</sub></td><td>一個獨立的工具箱，專門用來逆向 Rockstar 的 RAGE 引擎（GTA V、GTA VI 和荒野大鏢客2 用的引擎），重點看檔案格式和資源檢查。</td></tr>
<tr><td><a href="https://github.com/alexmi256/rea-agent-docker"><img src="https://opengraph.githubassets.com/1/alexmi256/rea-agent-docker" width="160" alt="alexmi256/rea-agent-docker"></a></td><td><a href="https://github.com/alexmi256/rea-agent-docker"><b>rea-agent-docker</b></a><br><sub>alexmi256</sub></td><td>REA 的 Docker 映像檔，含 Ghidra/Hopper/IDA 版本</td></tr>
<tr><td>—</td><td><a href="https://github.com/veritr1x/recomp-kit"><b>recomp-kit</b></a><br><sub>veritr1x</sub></td><td>一套靜態重編譯工具包，把老的32位x86 Windows遊戲變成macOS、iOS、Android、Linux和Windows上的原生程式，完全不需要模擬器或JIT。</td></tr>
<tr><td><a href="https://github.com/BurnoutDecomp/BP-Decomp_Workflow"><img src="https://opengraph.githubassets.com/1/BurnoutDecomp/BP-Decomp_Workflow" width="160" alt="BurnoutDecomp/BP-Decomp_Workflow"></a></td><td><a href="https://github.com/BurnoutDecomp/BP-Decomp_Workflow"><b>BP-Decomp_Workflow</b></a><br><sub>BurnoutDecomp</sub></td><td>幫助逆向和反編譯《橫衝直撞：天堂》的工具與工作流倉庫。包含腳本、IDA資料庫和代理編排。</td></tr>
<tr><td><a href="https://github.com/sp00nznet/snesrecomp"><img src="https://opengraph.githubassets.com/7d6ac1995d211cb9762cf6f1d99ffde8ed93c0c982a794314e59abdfe8699c76/sp00nznet/snesrecomp" width="160" alt="sp00nznet/snesrecomp"></a></td><td><a href="https://github.com/sp00nznet/snesrecomp"><b>snesrecomp</b></a><br><sub>sp00nznet</sub></td><td>一套現成的 SNES 硬體庫，讓你把重編譯出來的 SNES 遊戲程式碼直接做成帶正常畫面和聲音的原生移植。</td></tr>
<tr><td>—</td><td><a href="https://github.com/MisterAlex95/Xrecomp"><b>Xrecomp</b></a><br><sub>MisterAlex95</sub></td><td>開源工具：把你已經擁有的 Xbox / N64 / PS1 / GBA 遊戲機器碼，編譯成真正的原生 Android 或電腦程式，不用模擬器。</td></tr>
<tr><td><a href="https://github.com/yefan911/automated-recompilers"><img src="https://raw.githubusercontent.com/yefan911/automated-recompilers/main/docs/demo/recompiler_terminal_walkthrough.gif" width="160" alt="yefan911/automated-recompilers"></a></td><td><a href="https://github.com/yefan911/automated-recompilers"><b>automated-recompilers</b></a><br><sub>yefan911</sub></td><td>一個自動化框架，能把主機 ROM 可執行檔透過靜態重編譯翻譯成能在 PC 上原生執行的程式。</td></tr>
<tr><td><a href="https://github.com/DatanoiseTV/revenant"><img src="images/revenant-card.png" width="160" alt="DatanoiseTV/revenant"></a></td><td><a href="https://github.com/DatanoiseTV/revenant"><b>revenant</b></a><br><sub>DatanoiseTV</sub></td><td>用大模型自動逆向被廠商拋棄的韌體和二進位程式，生成腳位圖、設備樹或開源重實現。</td></tr>
<tr><td>—</td><td><a href="https://github.com/T4ctica1YT/UEWASM"><b>UEWASM</b></a><br><sub>T4ctica1YT</sub></td><td>把 Windows x64 的虛幻引擎 4/5 遊戲靜態重編譯成 WebAssembly，方便在瀏覽器裡執行。</td></tr>
<tr><td><a href="https://github.com/RetroReversing/decompdecomp"><img src="https://opengraph.githubassets.com/1/RetroReversing/decompdecomp" width="160" alt="RetroReversing/decompdecomp"></a></td><td><a href="https://github.com/RetroReversing/decompdecomp"><b>decompdecomp</b></a><br><sub>RetroReversing</sub></td><td>一個桌面應用，讓 AI 智慧體把你擁有的遊戲反編譯成能逐位元組重建原版二進位檔的 C 或 C++。</td></tr>
<tr><td><a href="https://github.com/lingbol088-spec/local-binary-index"><img src="https://opengraph.githubassets.com/1/lingbol088-spec/local-binary-index" width="160" alt="lingbol088-spec/local-binary-index"></a></td><td><a href="https://github.com/lingbol088-spec/local-binary-index"><b>local-binary-index</b></a><br><sub>lingbol088-spec</sub></td><td>一個免費的離線工具，能檢查 Windows 程式檔案裡的加殼、原始入口、導入表和反除錯手段，並透過 MCP 跟 AI 代理對話。</td></tr>
<tr><td>—</td><td><a href="https://github.com/hqkh4nh/dejared-mcp"><b>dejared-mcp</b></a></td><td>讓 AI 程式助手打開 Java 的 JAR/WAR/AAR 檔案、搜尋位元組碼，並用 CFR、Vineflower 或 Procyon 反編譯類別的 MCP 伺服器。</td></tr>
<tr><td>—</td><td><a href="https://github.com/ValveResourceFormat/Source2Mcp"><b>Source2Mcp</b></a><br><sub>ValveResourceFormat</sub></td><td>一個 MCP 伺服器，讓 AI 能啟動並控制 CS2、Dota 2 或 Deadlock 這類 Source 2 遊戲：跑控制台命令、移動鏡頭、截圖。</td></tr>
<tr><td><a href="https://github.com/Nowng/rea-mcp"><img src="https://opengraph.githubassets.com/1/Nowng/rea-mcp" width="160" alt="Nowng/rea-mcp"></a></td><td><a href="https://github.com/Nowng/rea-mcp"><b>rea-mcp</b></a><br><sub>Nowng</sub></td><td>在 LM Studio 裡搭配本機模型使用 REA</td></tr>
<tr><td><a href="https://github.com/DanimanX/Taitof3Decomp"><img src="images/taitof3-banner.png" width="160" alt="DanimanX/Taitof3Decomp"></a></td><td><a href="https://github.com/DanimanX/Taitof3Decomp"><b>Taitof3Decomp</b></a><br><sub>DanimanX</sub></td><td>把 Taito F3 街機遊戲（例如 Darius Gaiden）還原成可讀、能對上原版位元組的 C 程式碼的框架，用 Ghidra 加即時 MAME 驗證。</td></tr>
<tr><td>—</td><td><a href="https://github.com/agioracle/rea-unity-game"><b>rea-unity-game</b></a><br><sub>agioracle</sub></td><td>用 agent 逆向 Unity 遊戲的工作流程</td></tr>
<tr><td><a href="https://github.com/jaenster/ghidra-reconstruct"><img src="https://opengraph.githubassets.com/1/jaenster/ghidra-reconstruct" width="160" alt="jaenster/ghidra-reconstruct"></a></td><td><a href="https://github.com/jaenster/ghidra-reconstruct"><b>ghidra-reconstruct</b></a><br><sub>jaenster</sub></td><td>把 Ghidra 反編譯出來的亂糟糟程式碼整理成乾淨、有命名空間的 C++ 原始碼，讓你可以真正編譯建置。</td></tr>
<tr><td><a href="https://github.com/zhaofeng130/dsh-rea"><img src="https://opengraph.githubassets.com/1/zhaofeng130/dsh-rea" width="160" alt="zhaofeng130/dsh-rea"></a></td><td><a href="https://github.com/zhaofeng130/dsh-rea"><b>dsh-rea</b></a><br><sub>zhaofeng130</sub></td><td>給 DeepSeek Harness 加上 REA 技能和工具</td></tr>
<tr><td><a href="https://github.com/pablodiazjorge/rea-casebook"><img src="https://raw.githubusercontent.com/pablodiazjorge/rea-casebook/main/media/session-dark.png" width="160" alt="pablodiazjorge/rea-casebook"></a></td><td><a href="https://github.com/pablodiazjorge/rea-casebook"><b>rea-casebook</b></a><br><sub>pablodiazjorge</sub></td><td>讓 Claude Code 的每項結論都引用真實的 REA 證據</td></tr>
<tr><td><a href="https://github.com/andrewnakas/recompsoftware"><img src="images/recompsoftware-og.png" width="160" alt="andrewnakas/recompsoftware"></a></td><td><a href="https://github.com/andrewnakas/recompsoftware"><b>recompsoftware</b></a><br><sub>andrewnakas</sub></td><td>一個即時網站，追蹤數千個從機器碼重建老遊戲和軟體的專案，附帶進度圖和發布記錄。</td></tr>
<tr><td>—</td><td><a href="https://github.com/Producdevity/gc-recomp"><b>gc-recomp</b></a><br><sub>Producdevity</sub></td><td>開源的GameCube靜態重編譯器和執行環境，能把閉源GameCube遊戲轉成Linux AArch64原生程式碼，適合掌機。首次啟動時翻譯玩家自己的光碟，不包含任何遊戲程式碼。</td></tr>
<tr><td>—</td><td><a href="https://github.com/DimitriFourny/open-decomp"><b>Open Decomp</b></a></td><td>純 TypeScript 寫的原生二進位反編譯器，支援 Mac、Windows、Linux，給 AI 代理提供可讀偽程式碼，不需要 JVM。</td></tr>
<tr><td>—</td><td><a href="https://github.com/sandraschi/reversing-mcp"><b>reversing-mcp</b></a></td><td>一個 FastMCP 伺服器，讓 AI 助手可以用 Ghidra、IDA 等工具統一做應用程式和硬體的靜態逆向。</td></tr>
<tr><td>—</td><td><a href="https://github.com/jaenster/setup-msvc"><b>setup-msvc</b></a><br><sub>jaenster</sub></td><td>一個 CI 助手，能安裝精確的歷史版本微軟 Visual C++ 工具鏈（6.0 到 2010），方便反編譯和重編譯專案做到和原版編譯器逐位元組匹配。</td></tr>
<tr><td><a href="https://github.com/sheilacraig/dsh-rea-mcp"><img src="https://opengraph.githubassets.com/1/sheilacraig/dsh-rea-mcp" width="160" alt="sheilacraig/dsh-rea-mcp"></a></td><td><a href="https://github.com/sheilacraig/dsh-rea-mcp"><b>dsh-rea-mcp</b></a><br><sub>sheilacraig</sub></td><td>只靠設定就把 REA 接進 DeepSeek Harness</td></tr>
<tr><td><a href="https://github.com/itsgrimetime/decomp-me-mcp"><img src="https://opengraph.githubassets.com/7458f398787fde962c153ffea2ca633ffcaea020f7fc69c617063d3640bd9bdb/itsgrimetime/decomp-me-mcp" width="160" alt="itsgrimetime/decomp-me-mcp"></a></td><td><a href="https://github.com/itsgrimetime/decomp-me-mcp"><b>decomp-me-mcp</b></a><br><sub>itsgrimetime</sub></td><td>讓 AI 程式助手能直接在 decomp.me 上查看、編譯並改進遊戲反編譯草稿的 MCP 伺服器。</td></tr>
<tr><td><a href="https://github.com/ya123-4/rea-dsh-plugin"><img src="https://opengraph.githubassets.com/1/ya123-4/rea-dsh-plugin" width="160" alt="ya123-4/rea-dsh-plugin"></a></td><td><a href="https://github.com/ya123-4/rea-dsh-plugin"><b>rea-dsh-plugin</b></a><br><sub>ya123-4</sub></td><td>在 DeepSeek Harness 中註冊 REA 的 MCP 工具</td></tr>
<tr><td><a href="https://github.com/jinshi666888/rea-playbook"><img src="https://raw.githubusercontent.com/jinshi666888/rea-playbook/main/docs/assets/demo.gif" width="160" alt="jinshi666888/rea-playbook"></a></td><td><a href="https://github.com/jinshi666888/rea-playbook"><b>rea-playbook</b></a><br><sub>jinshi666888</sub></td><td>附迷你 Electron 靶機的 REA 實作練習</td></tr>
<tr><td>—</td><td><a href="https://github.com/Stijnus/dsh-rev-eng"><b>dsh-rev-eng</b></a><br><sub>Stijnus</sub></td><td>將 REA 技能與可選 MCP 打包為 DSH 插件，用於逆向工程與 Mac 應用建構。</td></tr>
<tr><td><a href="https://github.com/Sage-is/CleanRoom"><img src="images/cleanroom-card.png" width="160" alt="Sage-is/CleanRoom"></a></td><td><a href="https://github.com/Sage-is/CleanRoom"><b>CleanRoom</b></a><br><sub>Sage-is</sub></td><td>用 Python 從零重寫的本地 REA（逆向任何東西）MCP 伺服器和命令列工具。</td></tr>
<tr><td><a href="https://github.com/LexLuthorPrimero/rxre-cleanroom"><img src="images/rxre-cleanroom.png" width="160" alt="LexLuthorPrimero/rxre-cleanroom"></a></td><td><a href="https://github.com/LexLuthorPrimero/rxre-cleanroom"><b>rxre-cleanroom</b></a><br><sub>LexLuthorPrimero</sub></td><td>有人只看編譯後的二進位檔，把 Linux ls 命令裡的版本排序邏輯和 wc 字數統計工具從零重寫了一遍，還用上萬個測試證明跟原版完全一致。</td></tr>
<tr><td>—</td><td><a href="https://github.com/protonspy/opencode-rea"><b>opencode-rea</b></a></td><td>一鍵啟動 OpenCode 並掛上 REA 逆向工程 MCP 伺服器的啟動器。</td></tr>
<tr><td>—</td><td><a href="https://github.com/openrecomp/open-recomp"><b>open-recomp</b></a><br><sub>openrecomp</sub></td><td>一個共享知識系統，讓很多人用自己的程式設計 AI 代理一起做主機遊戲重編譯專案，不需要中央伺服器，直接用 GitHub 當後端。</td></tr>
<tr><td>—</td><td><a href="https://github.com/760hdz-creator/Xbox360-Recomp-Tools"><b>Xbox360-Recomp-Tools</b></a><br><sub>760hdz-creator</sub></td><td>把靜態重編譯 Xbox 360 遊戲到 PC 時常用的工具都收集到一起的開源套件（執行時、光碟工具、音訊/GPU 輔助等）。</td></tr>
<tr><td><a href="https://github.com/cognixws/cognix-rea">預覽暫時無法顯示 · 查看原始專案</a></td><td><a href="https://github.com/cognixws/cognix-rea"><b>cognix-rea</b></a><br><sub>cognixws</sub></td><td>在 PiCode 裡使用 REA 的靜態分析工具</td></tr>
<tr><td><a href="https://github.com/orikami048/gea"><img src="images/gea-card.png" width="160" alt="orikami048/gea"></a></td><td><a href="https://github.com/orikami048/gea"><b>gea</b></a><br><sub>orikami048</sub></td><td>遊戲逆向、資源提取與 Cocos/Three.js 重現的 MCP 與 CLI；受 morluto/rea 啟發。</td></tr>
<tr><td>—</td><td><a href="https://github.com/LostArtefacts/decomp-tools"><b>decomp-tools</b></a><br><sub>LostArtefacts</sub></td><td>幫助對 Windows 版《古墓奇兵2》到《古墓奇兵5》做逐位元組匹配反編譯的工具，使用 Wine 下的原版 MSVC 5/6 編譯器。</td></tr>
<tr><td>—</td><td><a href="https://github.com/zarvox32/vb-native-decompiler"><b>vb-native-decompiler</b></a><br><sub>zarvox32</sub></td><td>一個工具，能把閉源的 Visual Basic 5/6 原生程式碼程式反編譯回可讀的 VB 原始碼，並且逐個過程對照原版機器碼做驗證。</td></tr>
<tr><td>—</td><td><a href="https://github.com/MarkMcCaskey/dolphin-decomp-mcp"><b>dolphin-decomp-mcp</b></a><br><sub>MarkMcCaskey</sub></td><td>一個MCP伺服器和命令列工具，讓AI代理可以即時除錯在海豚模擬器裡跑的GameCube和Wii遊戲。適合做逆向工程和匹配反編譯。</td></tr>
<tr><td><a href="https://github.com/bio-colab/bintra"><img src="https://raw.githubusercontent.com/bio-colab/bintra/main/assets/hero.jpg" width="160" alt="bio-colab/bintra"></a></td><td><a href="https://github.com/bio-colab/bintra"><b>bintra</b></a><br><sub>bio-colab</sub></td><td>面向Windows程式（.exe/.dll）的AI輔助逆向工程框架。幫助分析混淆程式碼、修補二進位，並與Ghidra整合。</td></tr>
<tr><td><a href="https://github.com/kadohack12/binscope"><img src="https://raw.githubusercontent.com/kadohack12/binscope/main/docs/demo.svg" width="160" alt="kadohack12/binscope"></a></td><td><a href="https://github.com/kadohack12/binscope"><b>binscope</b></a><br><sub>kadohack12</sub></td><td>一個簡單的命令列工具，看一下 Linux 或 Windows 程式就能快速告訴你它想要什麼輸入、實際會做什麼，適合分析惡意軟體或打 CTF。</td></tr>
<tr><td><a href="https://github.com/RivaExits0/patchlens"><img src="images/patchlens-og.png" width="160" alt="RivaExits0/patchlens"></a></td><td><a href="https://github.com/RivaExits0/patchlens"><b>patchlens</b></a><br><sub>RivaExits0</sub></td><td>開源命令列和 AI 工具，對比兩個閉源 Windows PE 程式，精確告訴你哪些函式被改了，適合分析修補程式。</td></tr>
<tr><td><a href="https://github.com/johnathanwbranson-commits/ReverseForge"><img src="https://raw.githubusercontent.com/johnathanwbranson-commits/ReverseForge/main/docs/assets/reverseforge-banner.png" width="160" alt="ReverseForge"></a></td><td><a href="https://github.com/johnathanwbranson-commits/ReverseForge"><b>ReverseForge</b></a></td><td>一款免費的 Windows 桌面程式，把 REA 和其他逆向工具整合進一個圖形介面，方便你分析閉源軟體，然後把結果交給程式 AI。</td></tr>
<tr><td><a href="https://github.com/Mnehmos/mnehmos.reverse-engineer.mcp"><img src="images/remcp.png" width="160" alt="Mnehmos/mnehmos.reverse-engineer.mcp"></a></td><td><a href="https://github.com/Mnehmos/mnehmos.reverse-engineer.mcp"><b>mnehmos.reverse-engineer.mcp</b></a><br><sub>Mnehmos</sub></td><td>一個給 AI 程式助手用的唯讀逆向工具，能分析二進位檔案、反組譯，還能把 JVM 位元組碼還原成可讀 Java</td></tr>
<tr><td><a href="https://github.com/zevatov/RetroTAS"><img src="https://opengraph.githubassets.com/1/zevatov/RetroTAS" width="160" alt="zevatov/RetroTAS"></a></td><td><a href="https://github.com/zevatov/RetroTAS"><b>RetroTAS</b></a><br><sub>zevatov</sub></td><td>一個本地 MCP 伺服器和命令列工具，幫助逆向 NES 遊戲、找漏洞、自動做 TAS 速通。</td></tr>
<tr><td>—</td><td><a href="https://github.com/CurLeaf/dsh-command-rea"><b>dsh-command-rea</b></a><br><sub>CurLeaf</sub></td><td>DSH /rea 斜線命令，將逆向分析請求路由到 REA 技能與 MCP 工具。</td></tr>
<tr><td>—</td><td><a href="https://github.com/MistblastClear/UEBulkExport-rpocket"><b>UEBulkExport-rpocket</b></a><br><sub>MistblastClear</sub></td><td>一個命令列工具，能把整個虛幻引擎遊戲包（.pak / .utoc / .ucas）一次匯出成紋理、模型、動畫、音訊和關卡資料夾。</td></tr>
<tr><td>—</td><td><a href="https://github.com/austinkregel/corpus_mcp"><b>corpus_mcp</b></a><br><sub>austinkregel</sub></td><td>一個 MCP 伺服器，讓 AI 智能體能搜尋 Ghidra 反編譯結果、Lua 程式碼和專案文件，加快對閉源程式的逆向。</td></tr>
<tr><td>—</td><td><a href="https://github.com/romangalaxys10-spec/zcode-rea"><b>zcode-rea</b></a><br><sub>romangalaxys10-spec</sub></td><td>ZCode 插件，封裝了官方 REA 工具包，讓 AI 智能體能帶證據地對閉源二進位、應用和網站做逆向。</td></tr>
<tr><td>—</td><td><a href="https://github.com/sosiman/re-code-mode"><b>re-code-mode</b></a><br><sub>sosiman</sub></td><td>給 AI 智能體提供 radare2、binwalk 等逆向工具的工具箱，專門分析閉源程式，並在本地過濾大輸出以免撐爆模型上下文。</td></tr>
<tr><td>—</td><td><a href="https://github.com/AnvitDevadiga/ree"><b>ree</b></a><br><sub>AnvitDevadiga</sub></td><td>一個工具，會把 Electron 應用程式、JavaScript、WASM 和二進位檔裡那些專門騙 AI 的誘餌和陷阱清掉，讓逆向工程模型只看到真正的程式碼。</td></tr>
<tr><td>—</td><td><a href="https://github.com/PumLFxTH-Code/deeptrace"><b>deeptrace</b></a><br><sub>PumLFxTH-Code</sub></td><td>免費開源的 Windows 桌面程式，給 AI 智能體一個完整的逆向工作台，用來拆解閉源二進位、Android 應用程式和原生程式碼。</td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/decomp-repair"><b>decomp-repair</b></a><br><sub>RetroReversing</sub></td><td>一個免費開源工具，專門給閉源遊戲的匹配反編譯提供針對性的C程式碼重寫建議：它會提出編譯器敏感的刻意改動，但從不自己判斷是否匹配。是隨機排列工具的補充。</td></tr>
<tr><td>—</td><td><a href="https://github.com/bwalsh321/dc-recomp"><b>dc-recomp</b></a><br><sub>bwalsh321</sub></td><td>把 SEGA Dreamcast 遊戲的機器碼直接翻譯成能在 PC 上原生執行的 C 程式的工具，不需要模擬器。</td></tr>
<tr><td>—</td><td><a href="https://github.com/JidouGhost-TL/gbakit"><b>gbakit</b></a><br><sub>JidouGhost-TL</sub></td><td>從零重寫的開源工具包，用來讀寫 GBA 的 ROM、存檔、圖形和聲音格式，完全不看任天堂的程式碼。</td></tr>
<tr><td>—</td><td><a href="https://github.com/sirebacon/psxrecomp-decomp-bridge"><b>psxrecomp-decomp-bridge</b></a></td><td>把 PlayStation 遊戲反編譯裡的函式名稱和邊界餵給 psxrecomp 靜態重編譯，讓產生的程式碼有可讀名稱而不是 func_80191B94。</td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/decomp-assets"><b>decomp-assets</b></a><br><sub>RetroReversing</sub></td><td>一個按檔案結構辨識並預覽遊戲資源的工具，不需要為每個遊戲單獨寫偏移表。</td></tr>
<tr><td>—</td><td><a href="https://github.com/clang-retro/softgfx"><b>softgfx</b></a><br><sub>clang-retro</sub></td><td>從零重寫老式 WinG、DirectDraw 等圖形 API，讓經典 PC 遊戲能在現代 Unix、Mac 和 DOS 系統上執行。</td></tr>
<tr><td>—</td><td><a href="https://github.com/mashbox-labs/mashbox-decomp"><b>mashbox-decomp</b></a></td><td>用 Rust 寫的快速靜態反編譯器，能把 x86-64 和 ARM 二進位（包括 Linux/Windows 驅動）變成可讀的類 C 程式碼，還帶 MCP 伺服器給 AI 代理用。</td></tr>
<tr><td><a href="https://github.com/JungHoonGhae/binstudio"><img src="https://raw.githubusercontent.com/JungHoonGhae/binstudio/main/assets/banner-light.svg" width="160" alt="JungHoonGhae/binstudio"></a></td><td><a href="https://github.com/JungHoonGhae/binstudio"><b>binstudio</b></a><br><sub>JungHoonGhae</sub></td><td>桌面工具，能快速把編譯好的 Windows/macOS/Linux 程式轉成可讀的 C 程式碼和流程圖，讓 AI 助手當場給函式起名並解釋。</td></tr>
<tr><td>—</td><td><a href="https://github.com/Componentopierce/redec"><b>redec</b></a><br><sub>Componentopierce</sub></td><td>用 Rust 寫的快速 x86/x64 反編譯器，還能當 MCP 伺服器給 Claude 這類 AI 助手用。</td></tr>
<tr><td>—</td><td><a href="https://github.com/Veyra-rust/Veyra"><b>Veyra</b></a><br><sub>Veyra-rust</sub></td><td>用 Rust 寫的命令列工具，能在終端機裡直接查看原生二進位檔並進行反編譯。</td></tr>
</table>

</details>


<a id="atlas-official"></a>

## REA 官方 Showcase

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://rea.tools/showcase/dx-ball/"><img src="images/showcase-dx-ball.png" width="160" alt="DX-Ball: sound-pan function"></a></td><td><a href="https://rea.tools/showcase/dx-ball/"><b>DX-Ball: sound-pan function</b></a></td><td>看 REA 把 DX-Ball 的一個音效函式還原成逐位元組一致的 C</td></tr>
<tr><td><a href="https://rea.tools/showcase/notion/"><img src="images/showcase-notion.png" width="160" alt="Notion: Electron clipboard bridge"></a></td><td><a href="https://rea.tools/showcase/notion/"><b>Notion: Electron clipboard bridge</b></a></td><td>跟著一次 Notion 複製操作，從頁面一路追進 IPC 和主行程</td></tr>
<tr><td><a href="https://rea.tools/showcase/th04/"><img src="images/showcase-th04.png" width="160" alt="TH04: PC-98 bullet-ring maths"></a></td><td><a href="https://rea.tools/showcase/th04/"><b>TH04: PC-98 bullet-ring maths</b></a></td><td>從 16 位元 DOS 程式碼裡找回東方幻想鄉的彈幕角度演算法</td></tr>
<tr><td><a href="https://rea.tools/showcase/aegis/"><img src="images/showcase-aegis.png" width="160" alt="Aegis: TOTP code generation"></a></td><td><a href="https://rea.tools/showcase/aegis/"><b>Aegis: TOTP code generation</b></a></td><td>看清 Aegis Android App 究竟如何產生兩步驟驗證碼</td></tr>
<tr><td><a href="https://rea.tools/showcase/ctf/"><img src="images/showcase-ctf.png" width="160" alt="CTF: flag checker"></a></td><td><a href="https://rea.tools/showcase/ctf/"><b>CTF: flag checker</b></a></td><td>一步步解開 DownUnderCTF 2023 的逆向題</td></tr>
</table>

<a id="atlas-rea"></a>

## 選用視圖：使用 REA 的專案

此證據標記子集重用上方平台與主題目錄的記錄。本地圖也收錄不依賴 REA 的獨立工具及專案。

<details>
<summary>展開 66 筆 REA 標記記錄</summary>

<table>
<tr><th width="170">圖片</th><th>專案</th><th>簡介</th></tr>
<tr><td><a href="https://github.com/morluto/rea/discussions/2254"><img src="images/rea-discussion-2254.png" width="160" alt="REA discussion #2254"></a></td><td><a href="https://github.com/morluto/rea/discussions/2254"><b>REA discussion #2254</b></a></td><td>分析去除符號的 bzip2，並與實際建置結果比對驗證</td></tr>
<tr><td><a href="https://github.com/QuixiAI/nvdriver"><img src="images/nvdriver.png" width="160" alt="nvdriver"></a></td><td><a href="https://github.com/QuixiAI/nvdriver"><b>nvdriver</b></a></td><td>用 Rust 寫的開源 Linux 內核 NVIDIA 顯示卡驅動，從閉源驅動逆向而來（借助 AI 和 REA）。可直接替代官方驅動使用。</td></tr>
<tr><td><a href="https://github.com/cranebeaker/coop-anything"><img src="https://coopanything.app/assets/share/home.jpg?v=36a840d06a" width="160" alt="cranebeaker/coop-anything"></a></td><td><a href="https://github.com/cranebeaker/coop-anything"><b>coop-anything</b></a><br><sub>cranebeaker</sub></td><td>用 REA 調查入口，為單機遊戲添加合作模式的 MCP 伺服器與技能</td></tr>
<tr><td><a href="https://github.com/Caho1/open-claude-ui"><img src="https://openclaudeui.com/og/site/home.png" width="160" alt="Caho1/open-claude-ui"></a></td><td><a href="https://github.com/Caho1/open-claude-ui"><b>open-claude-ui</b></a><br><sub>Caho1</sub></td><td>用 REA 深度拆解並高保真還原 Claude 桌面端 UI 元件與互動物理</td></tr>
<tr><td><a href="https://github.com/Noelo-Lab/kuna"><img src="https://raw.githubusercontent.com/Noelo-Lab/kuna/main/assets/kuna_transparent.png" width="160" alt="Noelo-Lab/kuna"></a></td><td><a href="https://github.com/Noelo-Lab/kuna"><b>kuna</b></a><br><sub>Noelo-Lab</sub></td><td>一個面向AI智能體優先的反編譯器，用Rust從Ghidra移植而來，專門設計成讓AI代理能自動持續改進它。</td></tr>
<tr><td><a href="https://github.com/MiaAI-Lab/sparkDash"><img src="https://mia-ai.net/assets/img/lab/projects/sparkdash/overview-1600.webp" width="160" alt="MiaAI-Lab/sparkDash"></a></td><td><a href="https://github.com/MiaAI-Lab/sparkDash"><b>sparkDash</b></a><br><sub>MiaAI-Lab</sub></td><td>整合 REA 長時分析任務、按需載入結果的多裝置儀表板</td></tr>
<tr><td><a href="https://github.com/michaelshimeles/terminal"><img src="https://raw.githubusercontent.com/michaelshimeles/terminal/master/docs/img/overview.png" width="160" alt="michaelshimeles/terminal"></a></td><td><a href="https://github.com/michaelshimeles/terminal"><b>terminal</b></a><br><sub>michaelshimeles</sub></td><td>以 Rust 寫成的彭博風格交易終端機</td></tr>
<tr><td><a href="https://github.com/Xiangyu-CAS/ReaCut"><img src="https://raw.githubusercontent.com/Xiangyu-CAS/ReaCut/main/docs/screenshots/reacut-chatgpt-sidebar.png" width="160" alt="Xiangyu-CAS/ReaCut"></a></td><td><a href="https://github.com/Xiangyu-CAS/ReaCut"><b>ReaCut</b></a><br><sub>Xiangyu-CAS</sub></td><td>用 REA 研究剪映後重做的開源離線剪輯軟體</td></tr>
<tr><td><a href="https://github.com/ShadowSwaps/REA-Reconstruction-Companion"><img src="https://opengraph.githubassets.com/1/ShadowSwaps/REA-Reconstruction-Companion" width="160" alt="ShadowSwaps/REA-Reconstruction-Companion"></a></td><td><a href="https://github.com/ShadowSwaps/REA-Reconstruction-Companion"><b>REA-Reconstruction-Companion</b></a><br><sub>ShadowSwaps</sub></td><td>讓重建過程隨時有證據可查的 AI 代理技能</td></tr>
<tr><td><a href="https://github.com/michaelshimeles/rec-rs"><img src="https://raw.githubusercontent.com/michaelshimeles/rec-rs/main/docs/screenshots/main.png" width="160" alt="michaelshimeles/rec-rs"></a></td><td><a href="https://github.com/michaelshimeles/rec-rs"><b>rec-rs</b></a><br><sub>michaelshimeles</sub></td><td>以 Rust 寫成的 macOS 快速螢幕錄影工具，參考 OBS 設計</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/dx-ball"><img src="https://raw.githubusercontent.com/N0zoM1z0/dx-ball/main/resources/dxball-title.png" width="160" alt="N0zoM1z0/dx-ball"></a></td><td><a href="https://github.com/N0zoM1z0/dx-ball"><b>dx-ball</b></a><br><sub>N0zoM1z0</sub></td><td>用 C/C++ 重建 DX-Ball 1.07，並對照原版 x86 測試</td></tr>
<tr><td>—</td><td><a href="https://github.com/giveen/decomp.anything"><b>decomp.anything</b></a><br><sub>giveen</sub></td><td>停更的匹配式反編譯器 decomp.wtf 的活躍分支；增加了 Windows/Linux 二進位支援，並接入 REA，讓 AI 也能逆向非遊戲程式。</td></tr>
<tr><td><a href="https://github.com/michaelshimeles/sketch"><img src="https://raw.githubusercontent.com/michaelshimeles/sketch/main/docs/screenshots/app_demo.png" width="160" alt="michaelshimeles/sketch"></a></td><td><a href="https://github.com/michaelshimeles/sketch"><b>sketch</b></a><br><sub>michaelshimeles</sub></td><td>以 Rust 寫成的無限設計畫布，研究 Paper 後重建</td></tr>
<tr><td><a href="https://github.com/czcdr/dsh-plugin-rea"><img src="https://raw.githubusercontent.com/czcdr/dsh-plugin-rea/main/assets/screenshot-1.png" width="160" alt="czcdr/dsh-plugin-rea"></a></td><td><a href="https://github.com/czcdr/dsh-plugin-rea"><b>dsh-plugin-rea</b></a><br><sub>czcdr</sub></td><td>在 DeepSeek Harness 裡使用 REA，自動裝好 Ghidra</td></tr>
<tr><td><a href="https://github.com/glauberlima/open-scrantic"><img src="https://raw.githubusercontent.com/glauberlima/open-scrantic/main/docs/images/open-scrantic-logo.png" width="160" alt="glauberlima/open-scrantic"></a></td><td><a href="https://github.com/glauberlima/open-scrantic"><b>open-scrantic</b></a><br><sub>glauberlima</sub></td><td>用 REA 逆向並重寫的 1992 年 Johnny Castaway 螢幕保護程式（Rust）</td></tr>
<tr><td><a href="https://github.com/Moxnatiy/OpenBattlefield2"><img src="https://raw.githubusercontent.com/Moxnatiy/OpenBattlefield2/master/docs/screenshots/menu-main.png" width="160" alt="Moxnatiy/OpenBattlefield2"></a></td><td><a href="https://github.com/Moxnatiy/OpenBattlefield2"><b>OpenBattlefield2</b></a><br><sub>Moxnatiy</sub></td><td>戰地風雲 2 引擎的 C++20 淨室重寫（讀取你自己的遊戲檔案）</td></tr>
<tr><td><a href="https://github.com/0xshlomil/ida-free-mcp"><img src="https://opengraph.githubassets.com/1/0xshlomil/ida-free-mcp" width="160" alt="0xshlomil/ida-free-mcp"></a></td><td><a href="https://github.com/0xshlomil/ida-free-mcp"><b>ida-free-mcp</b></a><br><sub>0xshlomil</sub></td><td>透過 MCP 讓 AI 代理使用免費版 IDA</td></tr>
<tr><td>—</td><td><a href="https://github.com/nicolvus/a6000-fw-decomp"><b>a6000-fw-decomp</b></a><br><sub>nicolvus</sub></td><td>用 REA 和 Ghidra 拆 Sony A6000 相機韌體</td></tr>
<tr><td><a href="https://github.com/akitaonrails/rea-launcher-sdk"><img src="images/launcher-sdk-og.png" width="160" alt="akitaonrails/rea-launcher-sdk"></a></td><td><a href="https://github.com/akitaonrails/rea-launcher-sdk"><b>rea-launcher-sdk</b></a><br><sub>akitaonrails</sub></td><td>一個幫助 AI 程式助手為老 PC 遊戲製作現代啟動器的工具包。它配合 REA 逆向工程工具，讓 AI 能分析原版遊戲並讓它在現在的電腦上跑得更好。</td></tr>
<tr><td><a href="https://github.com/Artesiana/bridge-anything"><img src="https://opengraph.githubassets.com/1/Artesiana/bridge-anything" width="160" alt="Artesiana/bridge-anything"></a></td><td><a href="https://github.com/Artesiana/bridge-anything"><b>bridge-anything</b></a><br><sub>Artesiana</sub></td><td>給 AI 程式代理用的技能，借助 REA 逆向工具去看那些沒有公開介面的老軟體內部，然後建一個小橋讓你的應用能讀寫它的資料。</td></tr>
<tr><td><a href="https://github.com/lxistired/ledger-reborn"><img src="https://raw.githubusercontent.com/lxistired/ledger-reborn/main/docs/screenshots/accounting.png" width="160" alt="lxistired/ledger-reborn"></a></td><td><a href="https://github.com/lxistired/ledger-reborn"><b>ledger-reborn</b></a><br><sub>lxistired</sub></td><td>本機優先的記帳 App，參考 QuickBooks Mac 版</td></tr>
<tr><td>—</td><td><a href="https://github.com/tanepiper/game-frame"><b>game-frame</b></a><br><sub>tanepiper</sub></td><td>讓 AI agent 從發行檔案逆向遊戲的框架</td></tr>
<tr><td><a href="https://github.com/gryszzz/reverse-engineer-everything"><img src="https://raw.githubusercontent.com/gryszzz/reverse-engineer-everything/main/docs/assets/studio/theater.png" width="160" alt="gryszzz/reverse-engineer-everything"></a></td><td><a href="https://github.com/gryszzz/reverse-engineer-everything"><b>reverse-engineer-everything</b></a><br><sub>gryszzz</sub></td><td>基於 REA 引擎的本地工作台和調查工作室，用於有證據支持的軟體分析，檔案不上雲。</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th04"><img src="https://raw.githubusercontent.com/N0zoM1z0/th04/main/resources/title-screen.png" width="160" alt="N0zoM1z0/th04"></a></td><td><a href="https://github.com/N0zoM1z0/th04"><b>th04</b></a><br><sub>N0zoM1z0</sub></td><td>東方幻想鄉（PC-98）的可讀原始碼，並以原版編譯器驗證</td></tr>
<tr><td><a href="https://github.com/alexmi256/rea-agent-docker"><img src="https://opengraph.githubassets.com/1/alexmi256/rea-agent-docker" width="160" alt="alexmi256/rea-agent-docker"></a></td><td><a href="https://github.com/alexmi256/rea-agent-docker"><b>rea-agent-docker</b></a><br><sub>alexmi256</sub></td><td>REA 的 Docker 映像檔，含 Ghidra/Hopper/IDA 版本</td></tr>
<tr><td><a href="https://github.com/rodneypantonial/sims3-modernization"><img src="https://upload.wikimedia.org/wikipedia/en/6/6f/Sims3cover.jpg" width="160" alt="rodneypantonial/sims3-modernization"></a></td><td><a href="https://github.com/rodneypantonial/sims3-modernization"><b>sims3-modernization</b></a><br><sub>rodneypantonial</sub></td><td>讓模擬市民 3 在新電腦上少卡頓、少當機</td></tr>
<tr><td><a href="https://github.com/a-barzanti/ai-rebuilds">預覽暫時無法顯示 · 查看原始專案</a></td><td><a href="https://github.com/a-barzanti/ai-rebuilds"><b>ai-rebuilds</b></a><br><sub>a-barzanti</sub></td><td>被遺棄的老遊戲重回瀏覽器，不含任何原版檔案</td></tr>
<tr><td><a href="https://github.com/cudanexus/vd-streamer-linux"><img src="https://opengraph.githubassets.com/1/cudanexus/vd-streamer-linux" width="160" alt="cudanexus/vd-streamer-linux"></a></td><td><a href="https://github.com/cudanexus/vd-streamer-linux"><b>vd-streamer-linux</b></a><br><sub>cudanexus</sub></td><td>把 Linux 桌面串流到 Quest、Pico 頭戴裝置</td></tr>
<tr><td><a href="https://github.com/pablodiazjorge/rea-lab"><img src="https://opengraph.githubassets.com/1/pablodiazjorge/rea-lab" width="160" alt="pablodiazjorge/rea-lab"></a></td><td><a href="https://github.com/pablodiazjorge/rea-lab"><b>rea-lab</b></a><br><sub>pablodiazjorge</sub></td><td>Windows + Ghidra 練習題與預先登記的 REA 評測</td></tr>
<tr><td><a href="https://github.com/EndLess728/MiTV-Remote"><img src="https://raw.githubusercontent.com/EndLess728/MiTV-Remote/main/docs/demo.gif" width="160" alt="EndLess728/MiTV-Remote"></a></td><td><a href="https://github.com/EndLess728/MiTV-Remote"><b>MiTV-Remote</b></a><br><sub>EndLess728</sub></td><td>在 Mac、Android、iPhone 上用 Wi-Fi 遙控小米電視</td></tr>
<tr><td><a href="https://github.com/sickpyramid/ReaFuse"><img src="https://opengraph.githubassets.com/1/sickpyramid/ReaFuse" width="160" alt="sickpyramid/ReaFuse"></a></td><td><a href="https://github.com/sickpyramid/ReaFuse"><b>ReaFuse</b></a><br><sub>sickpyramid</sub></td><td>藉助 REA 把兩個 JS/TS 專案合併成一個</td></tr>
<tr><td><a href="https://github.com/ucodia/desktop-games-nostalgia"><img src="https://raw.githubusercontent.com/ucodia/desktop-games-nostalgia/main/docs/demo.gif" width="160" alt="ucodia/desktop-games-nostalgia"></a></td><td><a href="https://github.com/ucodia/desktop-games-nostalgia"><b>desktop-games-nostalgia</b></a><br><sub>ucodia</sub></td><td>再砸一次桌面：Gemtree 2000 年的小玩具登上 macOS 和網頁</td></tr>
<tr><td><a href="https://github.com/Nowng/rea-mcp"><img src="https://opengraph.githubassets.com/1/Nowng/rea-mcp" width="160" alt="Nowng/rea-mcp"></a></td><td><a href="https://github.com/Nowng/rea-mcp"><b>rea-mcp</b></a><br><sub>Nowng</sub></td><td>在 LM Studio 裡搭配本機模型使用 REA</td></tr>
<tr><td><a href="https://github.com/OpenRsG/GunZRs"><img src="https://raw.githubusercontent.com/OpenRsG/GunZRs/main/docs/media/menu.jpg" width="160" alt="OpenRsG/GunZRs"></a></td><td><a href="https://github.com/OpenRsG/GunZRs"><b>GunZRs</b></a><br><sub>OpenRsG</sub></td><td>GunZ: The Duel 以 Rust + Bevy 重生</td></tr>
<tr><td><a href="https://github.com/iammukeshm/hexgrab"><img src="https://opengraph.githubassets.com/1/iammukeshm/hexgrab" width="160" alt="iammukeshm/hexgrab"></a></td><td><a href="https://github.com/iammukeshm/hexgrab"><b>hexgrab</b></a><br><sub>iammukeshm</sub></td><td>迷你 Windows 取色工具，從 PowerToys 二進位檔研究而來</td></tr>
<tr><td><a href="https://github.com/B-Howell/soundconnect-desktop"><img src="https://raw.githubusercontent.com/B-Howell/soundconnect-desktop/main/docs/readme/soundconnect-windows-audio-dark.png" width="160" alt="B-Howell/soundconnect-desktop"></a></td><td><a href="https://github.com/B-Howell/soundconnect-desktop"><b>soundconnect-desktop</b></a><br><sub>B-Howell</sub></td><td>在 Windows 桌面上控制 Sony 藍牙耳機</td></tr>
<tr><td><a href="https://github.com/NullLabTests/OpenBSD_netcat_REA"><img src="https://raw.githubusercontent.com/NullLabTests/OpenBSD_netcat_REA/main/assets/rea-pipeline.png" width="160" alt="NullLabTests/OpenBSD_netcat_REA"></a></td><td><a href="https://github.com/NullLabTests/OpenBSD_netcat_REA"><b>OpenBSD_netcat_REA</b></a><br><sub>NullLabTests</sub></td><td>以 REA + Ghidra 靜態分析 netcat-openbsd</td></tr>
<tr><td><a href="https://github.com/grisuno/VSL-DSP"><img src="https://opengraph.githubassets.com/1/grisuno/VSL-DSP" width="160" alt="grisuno/VSL-DSP"></a></td><td><a href="https://github.com/grisuno/VSL-DSP"><b>VSL-DSP</b></a><br><sub>grisuno</sub></td><td>PreSonus AudioBox VSL 音效卡的 Linux 核心模組</td></tr>
<tr><td><a href="https://github.com/tuunanet/rea-ski-or-die-reconstruction"><img src="https://raw.githubusercontent.com/tuunanet/rea-ski-or-die-reconstruction/main/docs/snowball-war.gif" width="160" alt="tuunanet/rea-ski-or-die-reconstruction"></a></td><td><a href="https://github.com/tuunanet/rea-ski-or-die-reconstruction"><b>rea-ski-or-die-reconstruction</b></a><br><sub>tuunanet</sub></td><td>Ski or Die 的雪球大戰，以 Rust + SDL2 重製（素材需自備）</td></tr>
<tr><td><a href="https://github.com/zhaofeng130/dsh-rea"><img src="https://opengraph.githubassets.com/1/zhaofeng130/dsh-rea" width="160" alt="zhaofeng130/dsh-rea"></a></td><td><a href="https://github.com/zhaofeng130/dsh-rea"><b>dsh-rea</b></a><br><sub>zhaofeng130</sub></td><td>給 DeepSeek Harness 加上 REA 技能和工具</td></tr>
<tr><td><a href="https://github.com/pablodiazjorge/rea-casebook"><img src="https://raw.githubusercontent.com/pablodiazjorge/rea-casebook/main/media/session-dark.png" width="160" alt="pablodiazjorge/rea-casebook"></a></td><td><a href="https://github.com/pablodiazjorge/rea-casebook"><b>rea-casebook</b></a><br><sub>pablodiazjorge</sub></td><td>讓 Claude Code 的每項結論都引用真實的 REA 證據</td></tr>
<tr><td><a href="https://github.com/az9713/wispr-flow-rea-teardown"><img src="https://img.youtube.com/vi/FnB9tHKBJXQ/maxresdefault.jpg" width="160" alt="az9713/wispr-flow-rea-teardown"></a></td><td><a href="https://github.com/az9713/wispr-flow-rea-teardown"><b>wispr-flow-rea-teardown</b></a><br><sub>az9713</sub></td><td>拆解 Wispr Flow 的語音管線，附 64 行重寫版</td></tr>
<tr><td><a href="https://github.com/KarlssonChristoffer/DiskLens"><img src="https://opengraph.githubassets.com/1/KarlssonChristoffer/DiskLens" width="160" alt="KarlssonChristoffer/DiskLens"></a></td><td><a href="https://github.com/KarlssonChristoffer/DiskLens"><b>DiskLens</b></a><br><sub>KarlssonChristoffer</sub></td><td>像 WinDirStat 一樣看清 Windows 11 磁碟被什麼佔滿</td></tr>
<tr><td><a href="https://github.com/sheilacraig/dsh-rea-mcp"><img src="https://opengraph.githubassets.com/1/sheilacraig/dsh-rea-mcp" width="160" alt="sheilacraig/dsh-rea-mcp"></a></td><td><a href="https://github.com/sheilacraig/dsh-rea-mcp"><b>dsh-rea-mcp</b></a><br><sub>sheilacraig</sub></td><td>只靠設定就把 REA 接進 DeepSeek Harness</td></tr>
<tr><td><a href="https://github.com/ya123-4/rea-dsh-plugin"><img src="https://opengraph.githubassets.com/1/ya123-4/rea-dsh-plugin" width="160" alt="ya123-4/rea-dsh-plugin"></a></td><td><a href="https://github.com/ya123-4/rea-dsh-plugin"><b>rea-dsh-plugin</b></a><br><sub>ya123-4</sub></td><td>在 DeepSeek Harness 中註冊 REA 的 MCP 工具</td></tr>
<tr><td><a href="https://github.com/jinshi666888/rea-playbook"><img src="https://raw.githubusercontent.com/jinshi666888/rea-playbook/main/docs/assets/demo.gif" width="160" alt="jinshi666888/rea-playbook"></a></td><td><a href="https://github.com/jinshi666888/rea-playbook"><b>rea-playbook</b></a><br><sub>jinshi666888</sub></td><td>附迷你 Electron 靶機的 REA 實作練習</td></tr>
<tr><td><a href="https://github.com/UnknownHacker1/rea-groundtruth"><img src="https://opengraph.githubassets.com/1/UnknownHacker1/rea-groundtruth" width="160" alt="UnknownHacker1/rea-groundtruth"></a></td><td><a href="https://github.com/UnknownHacker1/rea-groundtruth"><b>rea-groundtruth</b></a><br><sub>UnknownHacker1</sub></td><td>以真實原始碼檢驗 REA 的分析報告</td></tr>
<tr><td><a href="https://github.com/az9713/REA-demo"><img src="https://opengraph.githubassets.com/1/az9713/REA-demo" width="160" alt="az9713/REA-demo"></a></td><td><a href="https://github.com/az9713/REA-demo"><b>REA-demo</b></a><br><sub>az9713</sub></td><td>讓 REA 分析它自己，附可證偽的預測</td></tr>
<tr><td>—</td><td><a href="https://github.com/Stijnus/dsh-rev-eng"><b>dsh-rev-eng</b></a><br><sub>Stijnus</sub></td><td>將 REA 技能與可選 MCP 打包為 DSH 插件，用於逆向工程與 Mac 應用建構。</td></tr>
<tr><td><a href="https://github.com/alemigav/re2-64-decomp"><img src="https://opengraph.githubassets.com/1/alemigav/re2-64-decomp" width="160" alt="alemigav/re2-64-decomp"></a></td><td><a href="https://github.com/alemigav/re2-64-decomp"><b>re2-64-decomp</b></a><br><sub>alemigav</sub></td><td>用 AI 工具（REA + Ghidra）拆解任天堂64版《惡靈古堡2》。有數千個反編譯函式和驗證套件，不含遊戲ROM。</td></tr>
<tr><td>—</td><td><a href="https://github.com/protonspy/opencode-rea"><b>opencode-rea</b></a></td><td>一鍵啟動 OpenCode 並掛上 REA 逆向工程 MCP 伺服器的啟動器。</td></tr>
<tr><td><a href="https://github.com/cognixws/cognix-rea">預覽暫時無法顯示 · 查看原始專案</a></td><td><a href="https://github.com/cognixws/cognix-rea"><b>cognix-rea</b></a><br><sub>cognixws</sub></td><td>在 PiCode 裡使用 REA 的靜態分析工具</td></tr>
<tr><td><a href="https://github.com/johnathanwbranson-commits/ReverseForge"><img src="https://raw.githubusercontent.com/johnathanwbranson-commits/ReverseForge/main/docs/assets/reverseforge-banner.png" width="160" alt="ReverseForge"></a></td><td><a href="https://github.com/johnathanwbranson-commits/ReverseForge"><b>ReverseForge</b></a></td><td>一款免費的 Windows 桌面程式，把 REA 和其他逆向工具整合進一個圖形介面，方便你分析閉源軟體，然後把結果交給程式 AI。</td></tr>
<tr><td><a href="https://github.com/AdamLinCodes/AdamTerm"><img src="https://raw.githubusercontent.com/AdamLinCodes/AdamTerm/main/docs/adamterm.png" width="160" alt="AdamLinCodes/AdamTerm"></a></td><td><a href="https://github.com/AdamLinCodes/AdamTerm"><b>AdamTerm</b></a><br><sub>AdamLinCodes</sub></td><td>研究 Ghostty 後做出的極簡 macOS 終端機</td></tr>
<tr><td>—</td><td><a href="https://github.com/chilliesdev/fmseasonhub-re"><b>fmseasonhub-re</b></a><br><sub>chilliesdev</sub></td><td>用 REA 拆解 FM Season Hub 應用程式的分析筆記</td></tr>
<tr><td><a href="https://github.com/carlhako/keen-clone"><img src="https://upload.wikimedia.org/wikipedia/en/b/b9/Commander_Keen_Marooned_on_Mars_Title.png" width="160" alt="carlhako/keen-clone"></a></td><td><a href="https://github.com/carlhako/keen-clone"><b>keen-clone</b></a><br><sub>carlhako</sub></td><td>用 REA + Ghidra 函式級還原的 Commander Keen 1 原生 Linux/SDL2 重實現</td></tr>
<tr><td>—</td><td><a href="https://github.com/NathanKanaeru/samp-client-re"><b>samp-client-re</b></a><br><sub>NathanKanaeru</sub></td><td>用 REA/Ghidra 恢復架構的 SA-MP 0.3.DL-R1 clean-room 客戶端重實現</td></tr>
<tr><td>—</td><td><a href="https://github.com/CurLeaf/dsh-command-rea"><b>dsh-command-rea</b></a><br><sub>CurLeaf</sub></td><td>DSH /rea 斜線命令，將逆向分析請求路由到 REA 技能與 MCP 工具。</td></tr>
<tr><td>—</td><td><a href="https://github.com/romangalaxys10-spec/zcode-rea"><b>zcode-rea</b></a><br><sub>romangalaxys10-spec</sub></td><td>ZCode 插件，封裝了官方 REA 工具包，讓 AI 智能體能帶證據地對閉源二進位、應用和網站做逆向。</td></tr>
<tr><td><a href="https://github.com/horizon-rust/horizon"><img src="images/horizon-cover.jpg" width="160" alt="horizon-rust/horizon"></a></td><td><a href="https://github.com/horizon-rust/horizon"><b>horizon</b></a><br><sub>horizon-rust</sub></td><td>用 Rust 從零重寫的 Minecraft Java 版 26.3 免費開源版。能打開你已有的世界並遵循相同規則，用數百個測試與原版對比驗證。使用 REA 工具檢查 Java 位元組碼。</td></tr>
<tr><td>—</td><td><a href="https://github.com/nextcode4u/jEnesisDS-Decomp-REA"><b>jEnesisDS-Decomp-REA</b></a><br><sub>nextcode4u</sub></td><td>一個免費開源的閉源jEnesisDS 0.7.4（任天堂DS上的Sega Genesis模擬器）靜態反編譯專案，使用REA和Ghidra完成，並包含逐位元組匹配的ROM重建。</td></tr>
<tr><td><a href="https://rea.tools/showcase/dx-ball/"><img src="images/showcase-dx-ball.png" width="160" alt="DX-Ball: sound-pan function"></a></td><td><a href="https://rea.tools/showcase/dx-ball/"><b>DX-Ball: sound-pan function</b></a></td><td>看 REA 把 DX-Ball 的一個音效函式還原成逐位元組一致的 C</td></tr>
<tr><td><a href="https://rea.tools/showcase/notion/"><img src="images/showcase-notion.png" width="160" alt="Notion: Electron clipboard bridge"></a></td><td><a href="https://rea.tools/showcase/notion/"><b>Notion: Electron clipboard bridge</b></a></td><td>跟著一次 Notion 複製操作，從頁面一路追進 IPC 和主行程</td></tr>
<tr><td><a href="https://rea.tools/showcase/th04/"><img src="images/showcase-th04.png" width="160" alt="TH04: PC-98 bullet-ring maths"></a></td><td><a href="https://rea.tools/showcase/th04/"><b>TH04: PC-98 bullet-ring maths</b></a></td><td>從 16 位元 DOS 程式碼裡找回東方幻想鄉的彈幕角度演算法</td></tr>
<tr><td><a href="https://rea.tools/showcase/aegis/"><img src="images/showcase-aegis.png" width="160" alt="Aegis: TOTP code generation"></a></td><td><a href="https://rea.tools/showcase/aegis/"><b>Aegis: TOTP code generation</b></a></td><td>看清 Aegis Android App 究竟如何產生兩步驟驗證碼</td></tr>
<tr><td><a href="https://rea.tools/showcase/ctf/"><img src="images/showcase-ctf.png" width="160" alt="CTF: flag checker"></a></td><td><a href="https://rea.tools/showcase/ctf/"><b>CTF: flag checker</b></a></td><td>一步步解開 DownUnderCTF 2023 的逆向題</td></tr>
</table>

</details>

<a id="atlas-data"></a>

## 資料與貢獻

[data.json](data.json) 儲存目錄記錄，[descriptions.json](descriptions.json) 儲存顯示簡介；[game_groups.json](game_groups.json) 把同一遊戲的獨立專案歸在一起；[skill-map.json](skill-map.json) 儲存技術映射與來源證據；[llms.txt](llms.txt) 提供 Agent 簡明索引。

新增或更正前請閱讀 [CONTRIBUTING.md](CONTRIBUTING.md)，修改來源資料後執行 `python render.py` 與 `python validate.py`，不要直接修改生成的 README。部分排序使用 [stars.json](stars.json) 歷史快照，不代表即時熱門程度或品質排名。

---

另見 / 致謝：許多 REA 社群條目參考並比對了 [AIshihzong/awesome-reverse-engineer-anything](https://github.com/AIshihzong/awesome-reverse-engineer-anything)。

貢獻指南見 [CONTRIBUTING.md](CONTRIBUTING.md)。授權：[CC0-1.0](LICENSE)。
