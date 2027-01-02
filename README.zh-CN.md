![Reverse Engineering Atlas](images/atlas-hero.webp)

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# Reverse Engineering Atlas · 逆向工程项目地图

按目标、平台和技术整理逆向项目、工具与 Agent 工作流。开始自己动手前，先看看已有成果：游戏反编译与重编译、应用重实现、Android 与 JavaScript 分析、协议、固件及配套工具。

**1044 条目录记录 · 1038 个 GitHub 仓库 · 10 类 skill 工作流 · 5 种 README 语言**

Switch 2 按编辑优先级置顶，不代表实测热度。分类内沿用累计 Star 快照排序，不是实时趋势；原快照未记录采集时间，缺失计数排在最后。所有条目均保留。

> 独立整理，不绑定某一工具，也不是 REA 或其他上游项目的官方目录。收录不代表背书，不保证项目已完成、安全或适合你的许可用途。

<p align="center"><img src="images/hot-switch2-collage.webp" alt="目录中任天堂 Switch 2 作品的官方封面拼贴：马里奥赛车世界、咚奇刚蕉力全开、宝可梦宝可乐园、时之笛 2026 重制、星际火狐 2026 重制、火焰纹章命运之织、星之卡比探索发现 Switch 2 版" width="900"></p>

<sub>官方封面，从左到右：马里奥赛车 世界；咚奇刚 蕉力全开；宝可梦 宝可乐园；塞尔达传说：时之笛（2026 Switch 2 重制）；星际火狐（2026 Switch 2 重制）；火焰纹章：命运之织；星之卡比 探索发现 Nintendo Switch 2 Edition + 星绊之星。来源：维基百科文件页与 Nintendo eShop。© Nintendo / The Pokémon Company，仅供识别。核验日期 2026-12-04（北京）。</sub>

## 目录

- [从这里开始](#atlas-start)
- [Skill 技术索引](#atlas-skills)
- [收录范围、证据与许可](#atlas-policy)
- [游戏](#atlas-games)
  - [Nintendo Switch 2](#nintendo-switch-2)
  - [Nintendo Switch](#nintendo-switch)
  - [NES / FC](#nes--fc)
  - [SFC / SNES](#sfc--snes)
  - [MD / Genesis](#md--genesis)
  - [世嘉土星](#世嘉土星)
  - [Game Boy](#game-boy)
  - [GBA](#gba)
  - [任天堂 64](#任天堂-64)
  - [GameCube](#gamecube)
  - [Wii](#wii)
  - [NDS](#nds)
  - [3DS](#3ds)
  - [PS1](#ps1)
  - [PS2](#ps2)
  - [PSP](#psp)
  - [Xbox / Xbox 360](#xbox--xbox-360)
  - [PC / DOS / PC-98](#pc--dos--pc-98)
- [应用 / Electron / 桌面](#atlas-app)
- [协议 / 硬件](#atlas-protocol)
- [固件 / 驱动](#atlas-firmware)
- [安全 / 评测](#atlas-security)
- [逆向工具](#atlas-tooling)
- [REA 官方 Showcase](#atlas-official)
- [可选视图：使用 REA 的项目](#atlas-rea)
- [数据与贡献](#atlas-data)

<a id="atlas-start"></a>

## 从这里开始

- **找已有成果:** 按 [游戏平台](#atlas-games)、[桌面应用 / Electron](#atlas-app)、[协议 / 硬件](#atlas-protocol) 或 [固件 / 驱动](#atlas-firmware) 浏览。
- **选分析路线:** 用 [十类 skill 技术地图](#atlas-skills) 查 Android、JavaScript、原生二进制、CTF 与净室重实现工作流。
- **选工具:** 查看 [逆向工具](#atlas-tooling) 和 [安全 / 评测](#atlas-security)。工具、skill 和重建后的应用承担不同角色。
- **核查依据与局限:** 打开 [详细技术地图](SKILL_MAP.zh-CN.md)，查看官方来源、许可提醒、维护状态与能力边界。

用 Ctrl+F / Cmd+F 搜索目标名、作者/仓库、平台或文件格式，例如 APK、DEX、Electron、WASM、PS2、firmware。找到条目后，再读上游 README 核对依赖与当前进展。目录没有收录，不代表不存在相关项目。

<a id="atlas-skills"></a>

## Skill 技术索引

按技术整理十个 skill 入口及相关项目。技术相关不代表上游依赖，也不代表使用了 REA。

[证据、许可与局限](SKILL_MAP.zh-CN.md) · [JSON](skill-map.json)

| Skill / 来源 | 技术方向 | 相关项目 |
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

## 收录范围、证据与许可

**收录什么：** 公开项目与资料，覆盖静态/动态分析、反编译、重编译、净室重实现及软件保存。Skill 负责组织方法，不一定是分析引擎；解包工具不等于源码恢复，也不授予素材复用权。

**核验到哪里：** 技术地图记录了 2026-11-07 对 45 个项目的定向文档核查，并非重新审计全部旧条目。本次未安装或运行这些项目，也未独立复现性能与安全声明。

**REA 只是可选关系标记：** Yes 需要公开使用证据；No 表示记录为非 REA 工作流或独立替代方案；Unverified 表示尚未确立这种关系。标记不评价质量或许可。单纯在基准中对比 REA，不等于运行时使用 REA。[REA 子集](#atlas-rea) 只是可选视图，不是本目录的范围。

**授权与许可：** 仅分析自有或明确获授权的目标与数据。不收录破解、DRM 绕过、盗版程序或未经许可分发的游戏素材。公开可见不等于具有开源许可；不明确、仅覆盖子目录或商业依赖的许可须到上游核对。部分项目需要自行提供合法取得的原版资源。

**目录与项目权利分开：** 本目录原创贡献采用 [CC0-1.0](LICENSE)。该许可只覆盖目录文本和本仓库原创代码，**不包括** [images/systems/](images/systems/CREDITS.md) 中的官方系统标识（商标仍归权利人）。上游代码、截图、商标与其他第三方内容仍受各自权利约束。归档或早期 Alpha 项目仅作为历史/实验参考，不等于默认推荐。

<a id="atlas-games"></a>

## 游戏

### Nintendo Switch 2

#### 马里奥赛车 世界

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/adriadam10/mkw-recomp"><img src="images/badged/adriadam10-mkw-recomp.webp" alt="adriadam10/mkw-recomp (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/adriadam10/mkw-recomp"><b>mkw-recomp</b></a><br><sub>adriadam10</sub></td><td>把任天堂 Switch 2 上的《马里奥卡丁车世界》静态重编译成原生 Windows 或 Linux 程序，不用模拟器就能玩。需要自己提供游戏转储文件。</td></tr>
<tr><td><a href="https://github.com/elmonomalvad0/PortWorld-PS5"><img src="images/badged/elmonomalvad0-PortWorld-PS5.webp" alt="elmonomalvad0/PortWorld-PS5 (PlayStation 5)" width="160"></a></td><td><a href="https://github.com/elmonomalvad0/PortWorld-PS5"><b>PortWorld-PS5</b></a><br><sub>elmonomalvad0</sub></td><td>把《马里奥卡丁车世界》移植到已破解的 PlayStation 5 上原生运行</td></tr>
<tr><td><a href="https://github.com/MIXIDtheSilly/kart-recomp"><img src="images/badged/MIXIDtheSilly-kart-recomp.webp" alt="MIXIDtheSilly/kart-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/MIXIDtheSilly/kart-recomp"><b>kart-recomp</b></a><br><sub>MIXIDtheSilly</sub></td><td>把任天堂Switch 2的《卡丁车世界》静态重编译成原生Windows程序，用Vulkan渲染。需要自备游戏dump。</td></tr>
</table>

#### 咚奇刚 蕉力全开

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/Lucas-blip-png/dkb-pc-recomp"><img src="images/badged/Lucas-blip-png-dkb-pc-recomp.webp" alt="Lucas-blip-png/dkb-pc-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/Lucas-blip-png/dkb-pc-recomp"><b>dkb-pc-recomp</b></a><br><sub>Lucas-blip-png</sub></td><td>把闭源的任天堂 Switch 2 游戏《大金刚 香蕉狂欢》通过静态重编译做成能在 Windows 上原生运行的程序。需要自己的转储，目前能进教程。</td></tr>
<tr><td><a href="https://github.com/Cloudiny/dkb-ps5-recomp"><img src="images/badged/Cloudiny-dkb-ps5-recomp.webp" alt="Cloudiny/dkb-ps5-recomp (PlayStation 5)" width="160"></a></td><td><a href="https://github.com/Cloudiny/dkb-ps5-recomp"><b>dkb-ps5-recomp</b></a><br><sub>Cloudiny</sub></td><td>把《大金刚：香蕉》移植到已破解的 PlayStation 5 上原生运行</td></tr>
</table>

#### 宝可梦 宝可乐园

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/Dittobyte/Recompia"><img src="images/badged/Dittobyte-Recompia.webp" alt="Dittobyte/Recompia (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/Dittobyte/Recompia"><b>Recompia</b></a><br><sub>Dittobyte</sub></td><td>把任天堂 Switch 2 上的《宝可梦 宝可乐园》变成可以在 Windows 或 Linux 上直接运行的原生程序，支持联机、模组和更高分辨率。需要自己准备游戏文件。</td></tr>
<tr><td><a href="https://github.com/drakolordx7/switch2-recomp"><img src="images/badged/drakolordx7-switch2-recomp.webp" alt="drakolordx7/switch2-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/drakolordx7/switch2-recomp"><b>switch2-recomp</b></a><br><sub>drakolordx7</sub></td><td>把任天堂 Switch 2 上的《宝可梦 波克皮亚》变成可以在 Windows 上原生运行的程序，不需要模拟器，用你自己的游戏转储。</td></tr>
</table>

#### 塞尔达传说：时之笛（2026 Switch 2 重制版）

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/sostenesfreitas/ocarina-recomp"><img src="images/badged/sostenesfreitas-ocarina-recomp.webp" alt="sostenesfreitas/ocarina-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/sostenesfreitas/ocarina-recomp"><b>ocarina-recomp</b></a><br><sub>sostenesfreitas</sub></td><td>把你自己的 Switch 2 版《塞尔达传说：时之笛》重制成原生 Windows 程序，不需要模拟器。</td></tr>
<tr><td><a href="https://github.com/ItsNotRexed/Hookshot"><img src="images/badged/ItsNotRexed-Hookshot.webp" alt="ItsNotRexed/Hookshot (Windows)" width="160"></a></td><td><a href="https://github.com/ItsNotRexed/Hookshot"><b>Hookshot</b></a><br><sub>ItsNotRexed</sub></td><td>把任天堂 Switch 2 上的《塞尔达传说：时之笛》重制版变成可以在 Windows 上原生运行的程序，不需要模拟器，用你自己的游戏转储。</td></tr>
<tr><td><a href="https://github.com/Chiuauaa/oot-pc-recomp"><img src="images/badged/Chiuauaa-oot-pc-recomp.webp" alt="Chiuauaa/oot-pc-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/Chiuauaa/oot-pc-recomp"><b>oot-pc-recomp</b></a><br><sub>Chiuauaa</sub></td><td>把《塞尔达传说：时之笛》（Switch 2）通过静态重编译做成原生 PC 程序（Vulkan 渲染）。基于 DKB Recomp / TotK Recomp。需要自备游戏 dump，不包含任何游戏文件。</td></tr>
<tr><td><a href="https://github.com/RealZotto/oot2-native"><img src="images/badged/RealZotto-oot2-native.webp" alt="RealZotto/oot2-native (Windows)" width="160"></a></td><td><a href="https://github.com/RealZotto/oot2-native"><b>oot2-native</b></a><br><sub>RealZotto</sub></td><td>把任天堂 Switch 2 上的《塞尔达传说：时之笛》重制版变成可以在电脑上直接运行的原生程序。需要自己准备游戏文件。</td></tr>
<tr><td><a href="https://github.com/Dimi42FR/OcaDim"><img src="images/badged/Dimi42FR-OcaDim.webp" alt="Dimi42FR/OcaDim (Windows)" width="160"></a></td><td><a href="https://github.com/Dimi42FR/OcaDim"><b>OcaDim</b></a><br><sub>Dimi42FR</sub></td><td>把《塞尔达传说：时之笛》做成能在电脑上原生跑的免费开源项目，还加了 AMD 插帧和更高帧率优化。自己用正版游戏文件编译。</td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/metrist38/fefw-recomp"><img src="images/badged/metrist38-fefw-recomp.webp" alt="metrist38/fefw-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/metrist38/fefw-recomp"><b>fefw-recomp</b></a><br><sub>metrist38</sub></td><td>把 Switch 2 的《火焰纹章：命运之织》代码静态重编译成原生 PC 程序来玩。需要你自己提供游戏转储，项目里不含任何游戏文件。</td></tr>
<tr><td><a href="https://github.com/SerenityG4K/SpaceAnimalsRecomp"><img src="images/badged/SerenityG4K-SpaceAnimalsRecomp.webp" alt="SerenityG4K/SpaceAnimalsRecomp (Windows)" width="160"></a></td><td><a href="https://github.com/SerenityG4K/SpaceAnimalsRecomp"><b>SpaceAnimalsRecomp</b></a><br><sub>SerenityG4K</sub></td><td>把任天堂 Switch 2 版的《星际火狐》静态重编译成可以在 Windows 上原生运行的程序，你需要提供自己合法拥有的游戏副本。仓库里不含游戏文件。</td></tr>
<tr><td><a href="https://github.com/mario-ttide/Inhale"><img src="images/badged/mario-ttide-Inhale.webp" alt="mario-ttide/Inhale (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/mario-ttide/Inhale"><b>Inhale</b></a><br><sub>mario-ttide</sub></td><td>把《星之卡比 探索发现》（Switch 2 版）做成能在电脑上原生运行的游戏，不需要模拟器</td></tr>
<tr><td><a href="https://github.com/MorpheusCode117/xc1de-ns2-recomp"><img src="images/badged/icons/windows.webp" alt="MorpheusCode117/xc1de-ns2-recomp (Windows)"></a></td><td><a href="https://github.com/MorpheusCode117/xc1de-ns2-recomp"><b>xc1de-ns2-recomp</b></a><br><sub>MorpheusCode117</sub></td><td>把闭源的 Nintendo Switch 2 版《异度神剑：决定版》通过静态重编译做成能在 Windows 上用 Vulkan 原生运行的程序。需要自己的转储。</td></tr>
</table>

#### 静态重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td></td><td><a href="https://github.com/iCosiSenpai/age-of-decomp"><b>age-of-decomp</b></a><br><sub>iCosiSenpai</sub></td><td>把你自己的《塞尔达无双：封印战记》（Switch 2）转成能在 Windows 或 Linux 上直接跑的程序：先把 ARM64 代码翻译成 C 再编译，带引导启动器和完整设置。</td></tr>
</table>

### Nintendo Switch

#### 密特罗德 生存恐惧

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/yozander2009-stack/Metroid-Dread-Recomp"><img src="images/badged/yozander2009-stack-Metroid-Dread-Recomp.webp" alt="yozander2009-stack/Metroid-Dread-Recomp (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/yozander2009-stack/Metroid-Dread-Recomp"><b>Metroid-Dread-Recomp</b></a><br><sub>yozander2009-stack</sub></td><td>把闭源的《银河战士：生存恐惧》（Switch）变成你能在电脑上跑的原生程序（需自备文件）</td></tr>
<tr><td><a href="https://github.com/var-flotsam/dread-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/f/f7/Metroid_Dread_Banner.png" width="160" alt="var-flotsam/dread-decomp"></a></td><td><a href="https://github.com/var-flotsam/dread-decomp"><b>dread-decomp</b></a><br><sub>var-flotsam</sub></td><td>对任天堂Switch上的《密特罗德 生存恐惧》做逐字节匹配的反编译，目标是做出真正的原生PC移植版。</td></tr>
</table>

#### 猎天使魔女 3

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/Zexyen/Witch-Time"><img src="images/badged/Zexyen-Witch-Time.webp" alt="Zexyen/Witch-Time (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/Zexyen/Witch-Time"><b>Witch-Time</b></a><br><sub>Zexyen</sub></td><td>把闭源的《猎天使魔女3》（Switch）变成你能在电脑上跑的原生程序（需自备游戏文件）</td></tr>
<tr><td><a href="https://github.com/aoxzh/bayo3-recomp"><img src="images/badged/aoxzh-bayo3-recomp.webp" alt="aoxzh/bayo3-recomp (Windows, Linux, Android)" width="160"></a></td><td><a href="https://github.com/aoxzh/bayo3-recomp"><b>bayo3-recomp</b></a><br><sub>aoxzh</sub></td><td>把任天堂 Switch 上的《Bayonetta 3》通过静态重编译做成原生 Windows/Linux/Android 程序，用 Vulkan 渲染。需要自备转储。</td></tr>
</table>

#### 密特罗德 究极 4 穿越未知

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/linuxopt/mp4-recomp"><img src="images/badged/linuxopt-mp4-recomp.webp" alt="linuxopt/mp4-recomp (Linux)" width="160"></a></td><td><a href="https://github.com/linuxopt/mp4-recomp"><b>mp4-recomp</b></a><br><sub>linuxopt</sub></td><td>从零重写的任天堂Switch游戏《密特罗德 究极4：超越》的免费开源Linux原生版。用你自己的游戏dump就能玩，不用模拟器。</td></tr>
<tr><td><a href="https://github.com/jaigner-hub/metroid-prime-4-recomp"><img src="images/badged/jaigner-hub-metroid-prime-4-recomp.webp" alt="jaigner-hub/metroid-prime-4-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/jaigner-hub/metroid-prime-4-recomp"><b>metroid-prime-4-recomp</b></a><br><sub>jaigner-hub</sub></td><td>把任天堂 Switch 游戏《密特罗德 Prime 4：超越》通过静态重编译做成能在 Windows 上原生运行的程序。需要自己的游戏转储。</td></tr>
</table>

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/K0NL/B2recomp"><img src="images/badged/K0NL-B2recomp.webp" alt="K0NL/B2recomp (Windows)" width="160"></a></td><td><a href="https://github.com/K0NL/B2recomp"><b>B2recomp</b></a><br><sub>K0NL</sub></td><td>非官方静态重编译项目，把任天堂 Switch 版《猎天使魔女 2》（Bayonetta 2）变成能在 Windows 上原生运行的游戏。在你自己的电脑上用你拥有的副本转储文件构建。</td></tr>
<tr><td><a href="https://github.com/GRAnimated/MinecraftLCE"><img src="https://opengraph.githubassets.com/1/GRAnimated/MinecraftLCE" width="160" alt="GRAnimated/MinecraftLCE"></a></td><td><a href="https://github.com/GRAnimated/MinecraftLCE"><b>MinecraftLCE</b></a><br><sub>GRAnimated</sub></td><td>大家正在一点一点地把闭源的《我的世界》主机版（任天堂 Switch 版）还原成可读的源代码。</td></tr>
<tr><td><a href="https://github.com/jmars125/xcx-recomp"><img src="images/badged/jmars125-xcx-recomp.webp" alt="jmars125/xcx-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/jmars125/xcx-recomp"><b>xcx-recomp</b></a><br><sub>jmars125</sub></td><td>把闭源的《异度神剑 X 终极版》（Switch）通过静态重编译做成了能在 Windows 上原生运行的程序。需要自己提供合法转储的游戏文件。</td></tr>
<tr><td><a href="https://github.com/Dimi-Sama/OrbitalsPCRecomp"><img src="images/badged/OrbitalsPCRecomp.webp" alt="OrbitalsPCRecomp (Windows)" width="160"></a></td><td><a href="https://github.com/Dimi-Sama/OrbitalsPCRecomp"><b>OrbitalsPCRecomp</b></a></td><td>用静态重编译把闭源的任天堂 Switch 游戏 Orbitals 做成原生 PC 版本。</td></tr>
<tr><td><a href="https://github.com/ILFforever/YW4Recomp"><img src="images/badged/ILFforever-YW4Recomp.webp" alt="ILFforever/YW4Recomp (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/ILFforever/YW4Recomp"><b>YW4Recomp</b></a><br><sub>ILFforever</sub></td><td>把任天堂Switch上的《妖怪手表4++》静态重编译成原生Windows和Linux程序，自带Vulkan渲染器。</td></tr>
<tr><td><a href="https://github.com/KevinBonnoron/xc2-decomp"><img src="https://opengraph.githubassets.com/1/KevinBonnoron/xc2-decomp" width="160" alt="KevinBonnoron/xc2-decomp"></a></td><td><a href="https://github.com/KevinBonnoron/xc2-decomp"><b>xc2-decomp</b></a><br><sub>KevinBonnoron</sub></td><td>任天堂Switch版《异度神剑2》的匹配反编译：能重建原版游戏二进制的源码项目。</td></tr>
<tr><td><a href="https://github.com/Megami-Decomps/p5r-decomp"><img src="https://opengraph.githubassets.com/1/Megami-Decomps/p5r-decomp" width="160" alt="Megami-Decomps/p5r-decomp"></a></td><td><a href="https://github.com/Megami-Decomps/p5r-decomp"><b>p5r-decomp</b></a><br><sub>Megami-Decomps</sub></td><td>正在进行的《女神异闻录5 皇家版》任天堂 Switch 闭源主程序匹配反编译，目标是编译后和原版字节完全一致。</td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/valentderah/totk-pc-recomp"><img src="images/badged/valentderah-totk-pc-recomp.webp" alt="valentderah/totk-pc-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/valentderah/totk-pc-recomp"><b>totk-pc-recomp</b></a><br><sub>valentderah</sub></td><td>把任天堂 Switch 上的《塞尔达传说：王国之泪》静态重编译成原生 Windows 程序，不用模拟器就能玩。需要自己提供游戏文件。</td></tr>
<tr><td><a href="https://github.com/Revivedx/SavageWindRecomp"><img src="images/badged/Revivedx-SavageWindRecomp.webp" alt="Revivedx/SavageWindRecomp (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/Revivedx/SavageWindRecomp"><b>SavageWindRecomp</b></a><br><sub>Revivedx</sub></td><td>把闭源的《塞尔达传说：旷野之息》（Switch）变成你能在 Windows/Linux 上跑的原生程序（需自备文件）</td></tr>
<tr><td><a href="https://github.com/peiikai/LASRecomp"><img src="images/badged/peiikai-LASRecomp.webp" alt="peiikai/LASRecomp (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/peiikai/LASRecomp"><b>LASRecomp</b></a><br><sub>peiikai</sub></td><td>把 2019 年任天堂 Switch 版《塞尔达传说：织梦岛》变成可以在 Windows、macOS 或 Linux 上原生运行的程序，用你自己的游戏转储。</td></tr>
<tr><td><a href="https://github.com/Simon3Sarkis/super-odyssey-pc-recomp"><img src="images/badged/Simon3Sarkis-super-odyssey-pc-recomp.webp" alt="Simon3Sarkis/super-odyssey-pc-recomp (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/Simon3Sarkis/super-odyssey-pc-recomp"><b>super-odyssey-pc-recomp</b></a><br><sub>Simon3Sarkis</sub></td><td>把任天堂 Switch 上的《超级马里奥 奥德赛》静态重编译成原生 Windows 或 Linux 程序，不用模拟器就能玩。需要自己提供游戏文件。</td></tr>
<tr><td><a href="https://github.com/captainj-sparrow/astral-chain-pc-recomp"><img src="images/badged/captainj-sparrow-astral-chain-pc-recomp.webp" alt="captainj-sparrow/astral-chain-pc-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/captainj-sparrow/astral-chain-pc-recomp"><b>astral-chain-pc-recomp</b></a><br><sub>captainj-sparrow</sub></td><td>把闭源的《异界锁链》（Switch）变成你能在 Windows 上跑的原生程序（需自备游戏文件）</td></tr>
<tr><td><a href="https://github.com/OpenSmash-Ultimate/OpenSmash-Ultimate"><img src="images/badged/OpenSmash-Ultimate-OpenSmash-Ultimate.webp" alt="OpenSmash-Ultimate/OpenSmash-Ultimate (Windows)" width="160"></a></td><td><a href="https://github.com/OpenSmash-Ultimate/OpenSmash-Ultimate"><b>OpenSmash-Ultimate</b></a><br><sub>OpenSmash-Ultimate</sub></td><td>把任天堂 Switch 上的《Super Smash Bros. Ultimate》通过静态重编译合并做成原生 PC 版。需要自备转储和密钥。</td></tr>
<tr><td><a href="https://github.com/smm2recomp/smm2recomp"><img src="images/badged/smm2recomp-smm2recomp.webp" alt="smm2recomp/smm2recomp (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/smm2recomp/smm2recomp"><b>smm2recomp</b></a><br><sub>smm2recomp</sub></td><td>用静态重编译把闭源的 Switch《超级马里奥制造2》做成能在电脑、Mac、Linux 等平台原生运行的程序；需要你自己提供游戏转储。</td></tr>
<tr><td><a href="https://github.com/peiikai/ReTri"><img src="images/badged/peiikai-ReTri.webp" alt="peiikai/ReTri (Windows, Linux, macOS, Android, iOS)" width="160"></a></td><td><a href="https://github.com/peiikai/ReTri"><b>ReTri</b></a><br><sub>peiikai</sub></td><td>把任天堂 Switch 游戏《塞尔达传说：智慧的回响》变成能在 Windows、Mac、Linux、手机和平板上直接运行的程序。需要自己拥有游戏正版文件。</td></tr>
<tr><td><a href="https://github.com/tukidev-lgtm/Tera-recomp"><img src="images/badged/tukidev-lgtm-Tera-recomp.webp" alt="tukidev-lgtm/Tera-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/tukidev-lgtm/Tera-recomp"><b>Tera-recomp</b></a><br><sub>tukidev-lgtm</sub></td><td>把任天堂 Switch 上的《宝可梦 朱》静态重编译成带 Vulkan 渲染的原生 Windows 程序，不用模拟器就能玩。需要自己提供游戏转储和密钥。</td></tr>
<tr><td><a href="https://github.com/raulzrrs/swsh-recomp"><img src="images/badged/icons/windows.webp" alt="raulzrrs/swsh-recomp (Windows)"></a></td><td><a href="https://github.com/raulzrrs/swsh-recomp"><b>swsh-recomp</b></a><br><sub>raulzrrs</sub></td><td>把 Switch 上的《宝可梦 剑/盾》游戏代码提前翻译成电脑能直接跑的程序，不用模拟器就能在 Windows 上玩。你得自己准备正版游戏文件。</td></tr>
<tr><td><a href="https://github.com/MithrandirTheBrave/re6-recomp"><img src="images/badged/MithrandirTheBrave-re6-recomp.webp" alt="MithrandirTheBrave/re6-recomp (Android)" width="160"></a></td><td><a href="https://github.com/MithrandirTheBrave/re6-recomp"><b>re6-recomp</b></a><br><sub>MithrandirTheBrave</sub></td><td>把任天堂 Switch 版《生化危机 6》的代码静态重编译，让它能在 Android 手机上原生运行。不是完整模拟器，需要自己从 Switch 导出游戏文件。</td></tr>
<tr><td><a href="https://github.com/RussoPhone/tomodachi-ltd-recomp"><img src="images/badged/RussoPhone-tomodachi-ltd-recomp.webp" alt="RussoPhone/tomodachi-ltd-recomp (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/RussoPhone/tomodachi-ltd-recomp"><b>tomodachi-ltd-recomp</b></a><br><sub>RussoPhone</sub></td><td>把任天堂 Switch 游戏《朋友收集：梦想生活》静态重编译成可在 PC 上原生运行的早期免费开源移植（需要自备 dump）。</td></tr>
<tr><td><a href="https://github.com/godofknife/TMSRecomp"><img src="images/badged/godofknife-TMSRecomp.webp" alt="godofknife/TMSRecomp (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/godofknife/TMSRecomp"><b>TMSRecomp</b></a><br><sub>godofknife</sub></td><td>把《东京幻影会话#FE 安可》做成能在电脑上原生运行的游戏，不需要模拟器</td></tr>
<tr><td><a href="https://github.com/Cloudiny/totk-ps5-recomp"><img src="https://opengraph.githubassets.com/1/Cloudiny/totk-ps5-recomp" width="160" alt="Cloudiny/totk-ps5-recomp"></a></td><td><a href="https://github.com/Cloudiny/totk-ps5-recomp"><b>totk-ps5-recomp</b></a><br><sub>Cloudiny</sub></td><td>把 Switch 上的《塞尔达传说：王国之泪》通过静态重编译做成了能在 PlayStation 5 上原生运行的版本。需要自己提供游戏文件，支持更高分辨率、FSR 帧生成、DualSense 和奖杯。</td></tr>
<tr><td></td><td><a href="https://github.com/Thaolia/FZeroGX-nx"><b>FZeroGX-nx</b></a><br><sub>Thaolia</sub></td><td>基于反编译源码的《F-Zero GX》原生 Nintendo Switch 移植（需自备光盘）</td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+4)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/Lucas-blip-png/smg2-pc-recomp"><img src="images/badged/icons/windows.webp" alt="Lucas-blip-png/smg2-pc-recomp (Windows)"></a></td><td><a href="https://github.com/Lucas-blip-png/smg2-pc-recomp"><b>smg2-pc-recomp</b></a><br><sub>Lucas-blip-png</sub></td><td>把任天堂 Switch 上的《超级马里奥银河 2》静态重编译成原生 PC 程序，不用模拟器就能跑。目前还很早期，能进标题画面。</td></tr>
<tr><td></td><td><a href="https://github.com/Erikssen04/tkdr-nx"><b>tkdr-nx</b></a><br><sub>Erikssen04</sub></td><td>把闭源的 PSP 游戏《铁拳：黑暗复苏》通过静态重编译做成能在 Nintendo Switch 上原生运行的自制软件。需要自己的 ISO。</td></tr>
<tr><td><a href="https://github.com/IamWilmar/xenoblade3-recomp"><img src="images/badged/IamWilmar-xenoblade3-recomp.webp" alt="IamWilmar/xenoblade3-recomp (Android)" width="160"></a></td><td><a href="https://github.com/IamWilmar/xenoblade3-recomp"><b>xenoblade3-recomp</b></a><br><sub>IamWilmar</sub></td><td>一个免费开源的闭源《异度神剑3》原生Android移植（针对特定掌机）。游戏自己的ARM64代码原生运行，SDK被重新实现。需要你自己提取的文件。</td></tr>
<tr><td><a href="https://github.com/savagewindrecomp/savagewind-recomp"><img src="images/badged/savagewindrecomp-savagewind-recomp.webp" alt="savagewindrecomp/savagewind-recomp (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/savagewindrecomp/savagewind-recomp"><b>savagewind-recomp</b></a><br><sub>savagewindrecomp</sub></td><td>把闭源的任天堂 Switch 版《塞尔达传说：旷野之息》静态重编译成可以在 Windows 和 Linux 上原生运行的程序。</td></tr>
</table>

</details>


#### 静态重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/zWalt01/Country-Box"><img src="images/country-box-og.png" width="160" alt="zWalt01/Country-Box"></a></td><td><a href="https://github.com/zWalt01/Country-Box"><b>Country-Box</b></a><br><sub>zWalt01</sub></td><td>把 Switch 版的《大金刚 国家归来 HD》和《大金刚 热带冻原》做成原生 Linux / Steam Deck 游戏，用你自己的卡带提取文件在本地编译。</td></tr>
<tr><td><a href="https://github.com/LoLrD/tlou-nx"><img src="https://opengraph.githubassets.com/1/LoLrD/tlou-nx" width="160" alt="LoLrD/tlou-nx"></a></td><td><a href="https://github.com/LoLrD/tlou-nx"><b>tlou-nx</b></a><br><sub>LoLrD</sub></td><td>用静态重编译把 PS4 的《最后生还者 重制版》做成能在任天堂 Switch 上原生运行的非官方移植（需要自备游戏）</td></tr>
<tr><td><a href="https://github.com/BanhMi93P/watchdogs-nx"><img src="https://opengraph.githubassets.com/1/BanhMi93P/watchdogs-nx" width="160" alt="BanhMi93P/watchdogs-nx"></a></td><td><a href="https://github.com/BanhMi93P/watchdogs-nx"><b>watchdogs-nx</b></a><br><sub>BanhMi93P</sub></td><td>用你自己的 Xbox 360 光盘，在任天堂 Switch 上原生运行看门狗</td></tr>
<tr><td><a href="https://github.com/Furion-93/lamorn-archive"><img src="https://opengraph.githubassets.com/1/Furion-93/lamorn-archive" width="160" alt="Furion-93/lamorn-archive"></a></td><td><a href="https://github.com/Furion-93/lamorn-archive"><b>lamorn-archive</b></a><br><sub>Furion-93</sub></td><td>《密特罗德 Prime 4：超越》的非官方反编译与原生 PC 移植（Windows/Linux），支持 4K、高帧率、超宽屏和键鼠，需自备 Switch 转储</td></tr>
<tr><td><a href="https://github.com/ProjectHorizons/Horizons"><img src="images/horizons-og.png" width="160" alt="ProjectHorizons/Horizons"></a></td><td><a href="https://github.com/ProjectHorizons/Horizons"><b>Horizons</b></a><br><sub>ProjectHorizons</sub></td><td>粉丝制作的静态重编译项目，把任天堂 Switch 上的《动物森友会：新地平线》做成 Windows、Linux、macOS 和 Android 的原生移植。</td></tr>
</table>

### NES / FC

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/aldonunez/zelda1-disassembly"><img src="https://upload.wikimedia.org/wikipedia/en/4/41/Legend_of_zelda_cover_%28with_cartridge%29_gold.png" width="160" alt="aldonunez/zelda1-disassembly"></a></td><td><a href="https://github.com/aldonunez/zelda1-disassembly"><b>zelda1-disassembly</b></a><br><sub>aldonunez</sub></td><td>初代塞尔达传说（FC）完整反汇编</td></tr>
<tr><td><a href="https://github.com/captainsouthbird/smb3"><img src="https://upload.wikimedia.org/wikipedia/en/a/a5/Super_Mario_Bros._3_coverart.png" width="160" alt="captainsouthbird/smb3"></a></td><td><a href="https://github.com/captainsouthbird/smb3"><b>smb3</b></a><br><sub>captainsouthbird</sub></td><td>《超级马里奥兄弟3》美版 NES PRG1 的逐字节一致 NESASM 反汇编，还原原始 6502 分 bank 布局。</td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/formae-group/ducktales-recompiled"><img src="images/badged/formae-group-ducktales-recompiled.webp" alt="formae-group/ducktales-recompiled (Windows)" width="160"></a></td><td><a href="https://github.com/formae-group/ducktales-recompiled"><b>ducktales-recompiled</b></a><br><sub>formae-group</sub></td><td>把经典 NES 游戏《唐老鸭历险记》的原始二进制用 NESRecomp 翻译成原生 PC 程序的免费开源项目，不用模拟器就能玩。</td></tr>
<tr><td></td><td><a href="https://github.com/GrubGrubgit/cv2-recomp"><b>cv2-recomp</b></a><br><sub>GrubGrubgit</sub></td><td>把 NES 经典《恶魔城 II：西蒙的探索》静态重编译成原生代码，还附带一个英语重译版。</td></tr>
</table>

#### 静态重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td></td><td><a href="https://github.com/mstan/MegaMan2NESRecomp"><b>MegaMan2NESRecomp</b></a><br><sub>mstan</sub></td><td>用 NESRecomp 把闭源的《洛克人2》（FC/NES）静态重编译成原生 PC 程序。</td></tr>
<tr><td></td><td><a href="https://github.com/nerooo190/metal-storm-recomp"><b>metal-storm-recomp</b></a><br><sub>nerooo190</sub></td><td>NES 游戏《金属风暴》的非官方增强安卓移植，通过静态 6502 到 C 重编译实现，支持真宽屏和最高 4K</td></tr>
</table>

#### 资源提取与工具

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/SourMesen/Mesen2"><img src="https://opengraph.githubassets.com/1/SourMesen/Mesen2" width="160" alt="SourMesen/Mesen2"></a></td><td><a href="https://github.com/SourMesen/Mesen2"><b>Mesen2</b></a><br><sub>SourMesen</sub></td><td>带强大调试工具的多机种模拟器</td></tr>
</table>

### SFC / SNES

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/snesrev/zelda3"><img src="https://upload.wikimedia.org/wikipedia/en/2/21/The_Legend_of_Zelda_A_Link_to_the_Past_SNES_Game_Cover.jpg" width="160" alt="snesrev/zelda3"></a></td><td><a href="https://github.com/snesrev/zelda3"><b>zelda3</b></a><br><sub>snesrev</sub></td><td>用 C 重写的众神的三角力量，支持宽屏（ROM 自备）</td></tr>
<tr><td><a href="https://github.com/snesrev/sm"><img src="https://upload.wikimedia.org/wikipedia/en/e/e4/Smetroidbox.jpg" width="160" alt="snesrev/sm"></a></td><td><a href="https://github.com/snesrev/sm"><b>sm</b></a><br><sub>snesrev</sub></td><td>用 C 重写的超级银河战士（ROM 自备）</td></tr>
<tr><td><a href="https://github.com/Herringway/ebsrc"><img src="https://upload.wikimedia.org/wikipedia/en/1/1f/EarthBound_Box.jpg" width="160" alt="Herringway/ebsrc"></a></td><td><a href="https://github.com/Herringway/ebsrc"><b>ebsrc</b></a><br><sub>Herringway</sub></td><td>《地球冒险 / Mother 2》的进行中 65816 反汇编，目标是进一步做成 C 反编译。需要自备 ROM。</td></tr>
<tr><td><a href="https://github.com/MaChInEgUn3/tg3000-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/8/80/Top_Gear_3000_Coverart.png" width="160" alt="MaChInEgUn3/tg3000-decomp"></a></td><td><a href="https://github.com/MaChInEgUn3/tg3000-decomp"><b>tg3000-decomp</b></a><br><sub>MaChInEgUn3</sub></td><td>对SNES赛车游戏《最高速3000》做带注释的反汇编，并把游戏逻辑重写成可读的C代码，逐个函数对照原版验证正确性。</td></tr>
<tr><td></td><td><a href="https://github.com/verdite-project/secret-of-mana-decomp"><b>secret-of-mana-decomp</b></a><br><sub>verdite-project</sub></td><td>把 SNES 经典《圣剑传说2》做成带名字的完整反汇编，用你自己的 ROM 就能重新编译出逐字节一样的游戏</td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/snesrev/smw"><img src="https://upload.wikimedia.org/wikipedia/en/3/32/Super_Mario_World_Coverart.png" width="160" alt="snesrev/smw"></a></td><td><a href="https://github.com/snesrev/smw"><b>smw</b></a><br><sub>snesrev</sub></td><td>用 C 重写的超级马里奥世界（ROM 自备）</td></tr>
<tr><td><a href="https://github.com/MrJackSpade/SuperMetroidDecomp"><img src="images/badged/MrJackSpade-SuperMetroidDecomp.webp" alt="MrJackSpade/SuperMetroidDecomp (Windows, Android)" width="160"></a></td><td><a href="https://github.com/MrJackSpade/SuperMetroidDecomp"><b>SuperMetroidDecomp</b></a><br><sub>MrJackSpade</sub></td><td>把闭源的 SNES 游戏《超级银河战士》用 C# 重实现成源码移植，从你自己的 ROM 提取资源，支持现代 Windows 和 Android。</td></tr>
<tr><td><a href="https://github.com/rac08241988/MegaMan7-Recomp"><img src="images/badged/rac08241988-MegaMan7-Recomp.webp" alt="rac08241988/MegaMan7-Recomp (Windows)" width="160"></a></td><td><a href="https://github.com/rac08241988/MegaMan7-Recomp"><b>MegaMan7-Recomp</b></a><br><sub>rac08241988</sub></td><td>把闭源SNES游戏《洛克人7》通过静态重编译做成非官方原生PC版。需自备ROM。</td></tr>
</table>

#### 资源提取与工具

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td></td><td><a href="https://github.com/ViewtifulSlayer/rs1-baserom"><b>rs1-baserom</b></a><br><sub>ViewtifulSlayer</sub></td><td>用来从自己的 ROM 提取、校验并规划如何还原超级任天堂游戏《浪漫沙加》的工具链。</td></tr>
</table>

### MD / Genesis

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/sonicretro/s1disasm"><img src="https://upload.wikimedia.org/wikipedia/en/b/ba/Sonic_the_Hedgehog_1_Genesis_box_art.jpg" width="160" alt="sonicretro/s1disasm"></a></td><td><a href="https://github.com/sonicretro/s1disasm"><b>s1disasm</b></a><br><sub>sonicretro</sub></td><td>刺猬索尼克（MD）完整反汇编</td></tr>
<tr><td><a href="https://github.com/sonicretro/s2disasm"><img src="https://upload.wikimedia.org/wikipedia/en/0/0c/Sonic_2_US_Cover.jpg" width="160" alt="sonicretro/s2disasm"></a></td><td><a href="https://github.com/sonicretro/s2disasm"><b>s2disasm</b></a><br><sub>sonicretro</sub></td><td>索尼克 2（MD）完整反汇编</td></tr>
<tr><td><a href="https://github.com/sonicretro/skdisasm"><img src="https://upload.wikimedia.org/wikipedia/en/d/d3/Sonic_%26_Knuckles_cover.jpg" width="160" alt="sonicretro/skdisasm"></a></td><td><a href="https://github.com/sonicretro/skdisasm"><b>skdisasm</b></a><br><sub>sonicretro</sub></td><td>索尼克 3 &amp; 纳克鲁斯完整反汇编</td></tr>
<tr><td><a href="https://github.com/crabsmack/xmen2-pc"><img src="images/badged/crabsmack-xmen2-pc.webp" alt="crabsmack/xmen2-pc (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/crabsmack/xmen2-pc"><b>xmen2-pc</b></a><br><sub>crabsmack</sub></td><td>把 1995 年 Genesis 游戏《X-Men 2: Clone Wars》从完整反编译重建成原生 PC 游戏，支持宽屏、高帧率和最多 4 人本地或在线合作。需要自己的 ROM。</td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/RSDKModding/RSDKv4-Decompilation"><img src="images/badged/RSDKModding-RSDKv4-Decompilation.webp" alt="RSDKModding/RSDKv4-Decompilation (Windows, Linux, Android)" width="160"></a></td><td><a href="https://github.com/RSDKModding/RSDKv4-Decompilation"><b>RSDKv4-Decompilation</b></a><br><sub>RSDKModding</sub></td><td>索尼克 1、2（2013）引擎的反编译</td></tr>
<tr><td><a href="https://github.com/RSDKModding/RSDKv5-Decompilation"><img src="images/badged/RSDKModding-RSDKv5-Decompilation.webp" alt="RSDKModding/RSDKv5-Decompilation (Windows, Linux, Android)" width="160"></a></td><td><a href="https://github.com/RSDKModding/RSDKv5-Decompilation"><b>RSDKv5-Decompilation</b></a><br><sub>RSDKModding</sub></td><td>索尼克狂热的引擎反编译（读取你自己的数据文件）</td></tr>
<tr><td><a href="https://github.com/YuutaTsubasa/ChaotixRecompiled"><img src="images/badged/YuutaTsubasa-ChaotixRecompiled.webp" alt="YuutaTsubasa/ChaotixRecompiled (Windows, Linux, macOS, Android)" width="160"></a></td><td><a href="https://github.com/YuutaTsubasa/ChaotixRecompiled"><b>ChaotixRecompiled</b></a><br><sub>YuutaTsubasa</sub></td><td>把 1995 年 Sega 32X 游戏《Knuckles&#x27; Chaotix》静态重编译成原生多平台程序（Windows/Linux/macOS/Android），支持真正宽屏。需要自己的 ROM。</td></tr>
<tr><td><a href="https://github.com/RuiNelson/StreetsOfRageProject"><img src="https://upload.wikimedia.org/wikipedia/en/0/06/Streets_of_Rage_%28cover%29.jpg" width="160" alt="RuiNelson/StreetsOfRageProject"></a></td><td><a href="https://github.com/RuiNelson/StreetsOfRageProject"><b>StreetsOfRageProject</b></a><br><sub>RuiNelson</sub></td><td>从零重写并重编译了世嘉Mega Drive经典游戏《怒之铁拳》（Streets of Rage），让你可以在现代电脑上用自己合法拥有的ROM玩和研究它。</td></tr>
</table>

### 世嘉土星

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/yaz0r/Azel"><img src="https://github.com/user-attachments/assets/71f6a246-24cc-4d64-9673-53b9e4c3e4df" width="160" alt="yaz0r/Azel"></a></td><td><a href="https://github.com/yaz0r/Azel"><b>Azel</b></a><br><sub>yaz0r</sub></td><td>逆向并重新实现的铁甲飞龙 Saga</td></tr>
<tr><td><a href="https://github.com/TheShmupDev/terra-diver-enhanced-edition"><img src="images/badged/TheShmupDev-terra-diver-enhanced-edition.webp" alt="TheShmupDev/terra-diver-enhanced-edition (Windows)" width="160"></a></td><td><a href="https://github.com/TheShmupDev/terra-diver-enhanced-edition"><b>terra-diver-enhanced-edition</b></a><br><sub>TheShmupDev</sub></td><td>把世嘉土星和街机版《苍穹红莲队》（Terra Diver）静态重编译成原生 PC 程序，用自己的盘就能在现代电脑上玩这款射击游戏。</td></tr>
<tr><td><a href="https://github.com/indieindie7/congo-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/b/b6/Congo_the_Movie_gamebox.jpg" width="160" alt="indieindie7/congo-decomp"></a></td><td><a href="https://github.com/indieindie7/congo-decomp"><b>congo-decomp</b></a><br><sub>indieindie7</sub></td><td>对闭源的世嘉土星游戏《刚果：失落的津吉城》做的仅命名反编译，提供 Ghidra 函数名，不含任何游戏数据。</td></tr>
<tr><td></td><td><a href="https://github.com/cnobis/rayman-saturn-decomp"><b>rayman-saturn-decomp</b></a><br><sub>cnobis</sub></td><td>对 1995 年世嘉土星平台游戏《雷曼》进行反编译。</td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/mattkuhnQAAI/sfiii-native"><img src="images/badged/mattkuhnQAAI-sfiii-native.webp" alt="mattkuhnQAAI/sfiii-native (Windows)" width="160"></a></td><td><a href="https://github.com/mattkuhnQAAI/sfiii-native"><b>sfiii-native</b></a><br><sub>mattkuhnQAAI</sub></td><td>世嘉土星《Shining Force III》（情景 1–3）的实验性原生 PC 静态重编译移植，支持宽屏预览</td></tr>
</table>

#### 静态重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td></td><td><a href="https://github.com/goodshepherd23/Baroque-SaturnRecomp"><b>Baroque-SaturnRecomp</b></a><br><sub>goodshepherd23</sub></td><td>让你在 Windows 上原生玩 1998 年世嘉土星地下城游戏《巴洛克》。需要自备游戏光盘和 BIOS。</td></tr>
</table>

### Game Boy

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/pret/pokered"><img src="https://upload.wikimedia.org/wikipedia/en/a/af/Pok%C3%A9mon_Red_and_Blue_cover_art.webp" width="160" alt="pret/pokered"></a></td><td><a href="https://github.com/pret/pokered"><b>pokered</b></a><br><sub>pret</sub></td><td>宝可梦红/蓝完整反汇编</td></tr>
<tr><td><a href="https://github.com/pret/pokecrystal"><img src="https://github.com/user-attachments/assets/c39cb860-bb9c-4204-9184-b2761ead0a74" width="160" alt="pret/pokecrystal"></a></td><td><a href="https://github.com/pret/pokecrystal"><b>pokecrystal</b></a><br><sub>pret</sub></td><td>宝可梦水晶完整反汇编</td></tr>
<tr><td><a href="https://github.com/zladx/LADX-Disassembly"><img src="https://raw.githubusercontent.com/zladx/LADX-Disassembly/main/docs/entities.png" width="160" alt="zladx/LADX-Disassembly"></a></td><td><a href="https://github.com/zladx/LADX-Disassembly"><b>LADX-Disassembly</b></a><br><sub>zladx</sub></td><td>塞尔达：织梦岛 DX 完整反汇编</td></tr>
<tr><td><a href="https://github.com/pret/pokeyellow"><img src="https://upload.wikimedia.org/wikipedia/en/a/af/Pok%C3%A9mon_Red_and_Blue_cover_art.webp" width="160" alt="pret/pokeyellow"></a></td><td><a href="https://github.com/pret/pokeyellow"><b>pokeyellow</b></a><br><sub>pret</sub></td><td>宝可梦皮卡丘版完整反汇编</td></tr>
<tr><td><a href="https://github.com/pret/pokegold"><img src="https://upload.wikimedia.org/wikipedia/en/4/4c/Pok%C3%A9mon_box_art_-_Gold_Version.png" width="160" alt="pret/pokegold"></a></td><td><a href="https://github.com/pret/pokegold"><b>pokegold</b></a><br><sub>pret</sub></td><td>宝可梦金/银完整反汇编</td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/bryanthaboi/gen1recomp"><img src="https://raw.githubusercontent.com/bryanthaboi/gen1recomp/refs/heads/dev/assets/logo/logo.png" width="160" alt="bryanthaboi/gen1recomp"></a></td><td><a href="https://github.com/bryanthaboi/gen1recomp"><b>gen1recomp</b></a><br><sub>bryanthaboi</sub></td><td>用 Lua 和 LÖVE2D 从零重写的原版宝可梦第一、二、三代游戏。</td></tr>
</table>

### GBA

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/pret/pokeemerald"><img src="https://user-images.githubusercontent.com/35422415/226195894-bd8307ea-f6be-46cc-85ec-dd28b4f2d144.gif" width="160" alt="pret/pokeemerald"></a></td><td><a href="https://github.com/pret/pokeemerald"><b>pokeemerald</b></a><br><sub>pret</sub></td><td>宝可梦绿宝石的 C 源码，无数改版的起点</td></tr>
<tr><td><a href="https://github.com/pret/pokefirered"><img src="https://upload.wikimedia.org/wikipedia/en/a/a7/Pokemon_LeafGreen_box.jpg" width="160" alt="pret/pokefirered"></a></td><td><a href="https://github.com/pret/pokefirered"><b>pokefirered</b></a><br><sub>pret</sub></td><td>宝可梦火红/叶绿的 C 源码</td></tr>
<tr><td><a href="https://github.com/pret/pokeruby"><img src="https://upload.wikimedia.org/wikipedia/en/b/be/PokemonRubySapphireBox.jpg" width="160" alt="pret/pokeruby"></a></td><td><a href="https://github.com/pret/pokeruby"><b>pokeruby</b></a><br><sub>pret</sub></td><td>宝可梦红宝石/蓝宝石的 C 源码</td></tr>
<tr><td><a href="https://github.com/zeldaret/tmc"><img src="https://upload.wikimedia.org/wikipedia/en/0/0a/TLOZ-_Minish_Cap_NA_Box_art.png" width="160" alt="zeldaret/tmc"></a></td><td><a href="https://github.com/zeldaret/tmc"><b>tmc</b></a><br><sub>zeldaret</sub></td><td>塞尔达：缩小帽，反编译为 C</td></tr>
<tr><td><a href="https://github.com/SAT-R/sa2"><img src="https://upload.wikimedia.org/wikipedia/en/a/a1/Sonic_Advance_2_Coverart.png" width="160" alt="SAT-R/sa2"></a></td><td><a href="https://github.com/SAT-R/sa2"><b>sa2</b></a><br><sub>SAT-R</sub></td><td>《索尼克冲刺》1 与 2 的匹配反编译，并带有 SDL 等移植。需要自备 ROM。</td></tr>
<tr><td><a href="https://github.com/pret/pmd-red"><img src="https://upload.wikimedia.org/wikipedia/en/d/d3/Pok%C3%A9mon_Mystery_Dungeon_Blue_and_Red_Rescue_Team_cover_arts.jpg" width="160" alt="pret/pmd-red"></a></td><td><a href="https://github.com/pret/pmd-red"><b>pmd-red</b></a><br><sub>pret</sub></td><td>宝可梦不可思议的迷宫 赤之救助队，反编译为 C</td></tr>
<tr><td><a href="https://github.com/FireEmblemUniverse/fireemblem8u"><img src="https://upload.wikimedia.org/wikipedia/en/1/1e/Fire_Emblem_The_Sacred_Stones.JPG" width="160" alt="FireEmblemUniverse/fireemblem8u"></a></td><td><a href="https://github.com/FireEmblemUniverse/fireemblem8u"><b>fireemblem8u</b></a><br><sub>FireEmblemUniverse</sub></td><td>《火焰纹章：圣魔之光石》（美版 GBA）的匹配反汇编。需要自备 ROM。</td></tr>
<tr><td><a href="https://github.com/metroidret/mzm"><img src="https://opengraph.githubassets.com/1/metroidret/mzm" width="160" alt="metroidret/mzm"></a></td><td><a href="https://github.com/metroidret/mzm"><b>mzm</b></a><br><sub>metroidret</sub></td><td>《密特罗德：零点任务》GBA版的匹配反编译项目。</td></tr>
<tr><td><a href="https://github.com/jiangzhengwenjz/katam"><img src="https://upload.wikimedia.org/wikipedia/en/0/0b/Kirby_%26_the_Amazing_Mirror.jpg" width="160" alt="jiangzhengwenjz/katam"></a></td><td><a href="https://github.com/jiangzhengwenjz/katam"><b>katam</b></a><br><sub>jiangzhengwenjz</sub></td><td>星之卡比：镜之大迷宫，反编译为 C</td></tr>
<tr><td><a href="https://github.com/SAT-R/sa3"><img src="https://opengraph.githubassets.com/04a7ad56b46d58e3f1461ea3dd8693293ee4f6390b18767a4d84d13fdc417270/SAT-R/sa3" width="160" alt="SAT-R/sa3"></a></td><td><a href="https://github.com/SAT-R/sa3"><b>sa3</b></a><br><sub>SAT-R</sub></td><td>把 GBA 上的《索尼克冲刺 3》逆向成可编译的 C 代码，能逐字节还原出原版欧洲 ROM。</td></tr>
<tr><td><a href="https://github.com/metroidret/mf"><img src="https://opengraph.githubassets.com/1/metroidret/mf" width="160" alt="metroidret/mf"></a></td><td><a href="https://github.com/metroidret/mf"><b>mf</b></a><br><sub>metroidret</sub></td><td>《密特罗德融合》GBA版的匹配反编译项目，力求从源码重编译出与原版完全一致的ROM。</td></tr>
<tr><td><a href="https://github.com/SlickAmogus/GTAAdvanceRecomp"><img src="images/badged/icons/windows.webp" alt="SlickAmogus/GTAAdvanceRecomp (Windows)"></a></td><td><a href="https://github.com/SlickAmogus/GTAAdvanceRecomp"><b>GTAAdvanceRecomp</b></a><br><sub>SlickAmogus</sub></td><td>用gbarecomp把闭源GBA游戏《侠盗猎车手Advance》静态重编译到PC，带现代控制。需要自备ROM和BIOS。</td></tr>
<tr><td></td><td><a href="https://github.com/RetroReversing/jackie-chan-gba-decomp"><b>Jackie Chan GBA decomp</b></a></td><td>用 decompdecomp 辅助的《成龙》（GBA）逐字节匹配反编译。</td></tr>
<tr><td></td><td><a href="https://github.com/MikkoMaggieMore/curious-george-gba-decomp"><b>curious-george-gba-decomp</b></a><br><sub>MikkoMaggieMore</sub></td><td>用 REA 和 Ghidra 把 GBA 游戏《好奇猴乔治》反编译成 C++。重编译版本几乎完全可玩，能通关。</td></tr>
<tr><td><a href="https://github.com/dexedrne/txra-decomp"><img src="images/badged/dexedrne-txra-decomp.webp" alt="dexedrne/txra-decomp (Windows)" width="160"></a></td><td><a href="https://github.com/dexedrne/txra-decomp"><b>txra-decomp</b></a><br><sub>dexedrne</sub></td><td>对 GBA 赛车游戏《东京极限赛 Advance》的完整匹配反编译，还附带原生 PC 重编译器。需要自己的 ROM。</td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+2)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td></td><td><a href="https://github.com/wishofalifetime/re2gba-decomp"><b>re2gba-decomp</b></a><br><sub>wishofalifetime</sub></td><td>把闭源的 GBA 版《生化危机 2》还原成能对上原版字节的源代码。</td></tr>
<tr><td></td><td><a href="https://github.com/Sonic1908/crashblast-decomp"><b>Crash Bandicoot Blast Decomp</b></a></td><td>Game Boy Advance 版《Crash Bandicoot Blast》的匹配反编译项目。目前大约匹配了 25%，提供自己的 ROM 后可以逐字节重建二进制。</td></tr>
</table>

</details>


#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td></td><td><a href="https://github.com/Lofitron/Sacktap"><b>Sacktap</b></a><br><sub>Lofitron</sub></td><td>把 GBA 版《托尼·霍克职业滑板4》静态重编译成带 SDL2 的原生 C 代码</td></tr>
</table>

#### 静态重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/Gaster0215/The-Polar-Ex-Recomp"><img src="https://opengraph.githubassets.com/1/Gaster0215/The-Polar-Ex-Recomp" width="160" alt="Gaster0215/The-Polar-Ex-Recomp"></a></td><td><a href="https://github.com/Gaster0215/The-Polar-Ex-Recomp"><b>The-Polar-Ex-Recomp</b></a><br><sub>Gaster0215</sub></td><td>把闭源的 GBA 游戏《极地特快》非官方静态重编译成支持 16:9 宽屏的版本。不含游戏数据。</td></tr>
</table>

#### 资源提取与工具

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/JRickey/gba-recomp"><img src="https://opengraph.githubassets.com/a6e352b31e5b7d48951e9ab98bc83c43c868913e9c4def1d606aabdf2959054b/JRickey/gba-recomp" width="160" alt="JRickey/gba-recomp"></a></td><td><a href="https://github.com/JRickey/gba-recomp"><b>gba-recomp</b></a><br><sub>JRickey</sub></td><td>把 Game Boy Advance 游戏卡带转成能在现代电脑上直接运行的原生程序的免费工具包。</td></tr>
</table>

### 任天堂 64

#### 塞尔达传说：时之笛（N64）

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/HarbourMasters/Shipwright"><img src="images/badged/HarbourMasters-Shipwright.webp" alt="HarbourMasters/Shipwright (Windows)" width="160"></a></td><td><a href="https://github.com/HarbourMasters/Shipwright"><b>Shipwright</b></a><br><sub>HarbourMasters</sub></td><td>在 PC 上原生运行塞尔达：时之笛（ROM 自备）</td></tr>
<tr><td><a href="https://github.com/zeldaret/oot"><img src="https://github.com/user-attachments/assets/70b4a529-9a5e-4b9c-ac45-48f9f2183eed" width="160" alt="zeldaret/oot"></a></td><td><a href="https://github.com/zeldaret/oot"><b>oot</b></a><br><sub>zeldaret</sub></td><td>时之笛完整反编译为 C（不含 ROM）</td></tr>
</table>

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/n64decomp/sm64"><img src="https://upload.wikimedia.org/wikipedia/en/e/e9/Super_Mario_64.png" width="160" alt="n64decomp/sm64"></a></td><td><a href="https://github.com/n64decomp/sm64"><b>sm64</b></a><br><sub>n64decomp</sub></td><td>可构建的超级马里奥 64 C 源码（不含 ROM）</td></tr>
<tr><td><a href="https://github.com/N64Recomp/N64Recomp"><img src="https://opengraph.githubassets.com/1/N64Recomp/N64Recomp" width="160" alt="N64Recomp/N64Recomp"></a></td><td><a href="https://github.com/N64Recomp/N64Recomp"><b>N64Recomp</b></a><br><sub>N64Recomp</sub></td><td>把 N64 游戏直接重编译成原生代码</td></tr>
<tr><td><a href="https://github.com/HarbourMasters/Starship"><img src="images/badged/HarbourMasters-Starship.webp" alt="HarbourMasters/Starship (Windows)" width="160"></a></td><td><a href="https://github.com/HarbourMasters/Starship"><b>Starship</b></a><br><sub>HarbourMasters</sub></td><td>在 PC 上原生运行星际火狐 64（ROM 自备）</td></tr>
<tr><td><a href="https://github.com/zeldaret/mm"><img src="https://user-images.githubusercontent.com/12245827/191111633-e72abfd3-b53c-4d13-82d1-44e6718f1fb0.png" width="160" alt="zeldaret/mm"></a></td><td><a href="https://github.com/zeldaret/mm"><b>mm</b></a><br><sub>zeldaret</sub></td><td>塞尔达：姆吉拉的假面，反编译为 C</td></tr>
<tr><td><a href="https://github.com/pmret/papermario"><img src="https://upload.wikimedia.org/wikipedia/en/6/61/Papermario.jpg" width="160" alt="pmret/papermario"></a></td><td><a href="https://github.com/pmret/papermario"><b>papermario</b></a><br><sub>pmret</sub></td><td>纸片马里奥（N64），反编译为 C</td></tr>
<tr><td><a href="https://github.com/n64decomp/mk64"><img src="https://upload.wikimedia.org/wikipedia/en/a/a1/Mario_Kart_64.jpg" width="160" alt="n64decomp/mk64"></a></td><td><a href="https://github.com/n64decomp/mk64"><b>mk64</b></a><br><sub>n64decomp</sub></td><td>马里奥赛车 64，反编译为 C</td></tr>
<tr><td><a href="https://github.com/n64decomp/perfect_dark"><img src="https://upload.wikimedia.org/wikipedia/en/3/32/Perfect_dark_box.jpg" width="160" alt="n64decomp/perfect_dark"></a></td><td><a href="https://github.com/n64decomp/perfect_dark"><b>perfect_dark</b></a><br><sub>n64decomp</sub></td><td>完美黑暗（N64），反编译为 C</td></tr>
<tr><td><a href="https://github.com/n64decomp/banjo-kazooie"><img src="https://upload.wikimedia.org/wikipedia/en/1/12/Banjo_Kazooie_Cover.png" width="160" alt="n64decomp/banjo-kazooie"></a></td><td><a href="https://github.com/n64decomp/banjo-kazooie"><b>banjo-kazooie</b></a><br><sub>n64decomp</sub></td><td>《班卓熊大冒险》的匹配反编译，可用 C 代码重建原版 N64 ROM。GitHub 镜像对应 GitLab 主仓。CC0-1.0。需要自备 ROM。</td></tr>
<tr><td><a href="https://github.com/DinosaurPlanetRecomp/dino-recomp"><img src="images/badged/DinosaurPlanetRecomp-dino-recomp.webp" alt="DinosaurPlanetRecomp/dino-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/DinosaurPlanetRecomp/dino-recomp"><b>dino-recomp</b></a><br><sub>DinosaurPlanetRecomp</sub></td><td>把 N64 原型游戏 Dinosaur Planet 静态重编译成原生 PC 移植，带图形增强。</td></tr>
<tr><td><a href="https://github.com/Kirby64Ret/kirby64"><img src="https://upload.wikimedia.org/wikipedia/en/c/c1/Kirby64_box.jpg" width="160" alt="Kirby64Ret/kirby64"></a></td><td><a href="https://github.com/Kirby64Ret/kirby64"><b>kirby64</b></a><br><sub>Kirby64Ret</sub></td><td>《星之卡比64：水晶碎片》的进行中反编译。需要自备 ROM。</td></tr>
<tr><td></td><td><a href="https://github.com/harvestwhisperer/hm64-decomp"><b>hm64-decomp</b></a><br><sub>harvestwhisperer</sub></td><td>任天堂 64 上《牧场物语 64》的字节匹配反编译。美版已完全匹配为 C 代码，方便模组制作。需要自备 ROM。</td></tr>
<tr><td><a href="https://github.com/fliperama86/cvlod_recomp"><img src="images/badged/fliperama86-cvlod_recomp.webp" alt="fliperama86/cvlod_recomp (Windows)" width="160"></a></td><td><a href="https://github.com/fliperama86/cvlod_recomp"><b>cvlod_recomp</b></a><br><sub>fliperama86</sub></td><td>用 N64Recomp 把任天堂 64 上的《恶魔城：暗夜之光》变成可以在电脑上直接运行的原生程序。需要自己准备 ROM。</td></tr>
<tr><td><a href="https://github.com/bryantmh/rush2recompiled"><img src="images/badged/bryantmh-rush2recompiled.webp" alt="bryantmh/rush2recompiled (Windows)" width="160"></a></td><td><a href="https://github.com/bryantmh/rush2recompiled"><b>rush2recompiled</b></a><br><sub>bryantmh</sub></td><td>把 N64 上的 Rush 2 赛车游戏静态重编译成原生 PC 版本，支持宽屏和高帧率。</td></tr>
<tr><td><a href="https://github.com/sholdee/conker-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/9/99/Conkersbfdbox.jpg" width="160" alt="sholdee/conker-decomp"></a></td><td><a href="https://github.com/sholdee/conker-decomp"><b>conker-decomp</b></a><br><sub>sholdee</sub></td><td>把闭源的任天堂 64 游戏《Conker&#x27;s Bad Fur Day》美国版逐字节匹配地反编译成可编译的源代码。</td></tr>
<tr><td><a href="https://github.com/djsaunde/1080-decomp"><img src="images/1080-decomp-og.png" width="160" alt="djsaunde/1080-decomp"></a></td><td><a href="https://github.com/djsaunde/1080-decomp"><b>1080-decomp</b></a><br><sub>djsaunde</sub></td><td>对N64游戏《1080°滑雪》做完整的匹配反编译，用可读的C/C++源码重新生成和原版完全一致的ROM。</td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+20)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td></td><td><a href="https://github.com/RetroReversing/v-rally-decomp"><b>v-rally-decomp</b></a><br><sub>RetroReversing</sub></td><td>任天堂64游戏《V-Rally 99欧洲版》的匹配反编译项目，用AI辅助从ROM还原，并逐字节验证与原版一致。</td></tr>
<tr><td></td><td><a href="https://github.com/MoAttic/BattleTanxDecomp"><b>BattleTanxDecomp</b></a><br><sub>MoAttic</sub></td><td>把闭源的《战车》（Nintendo 64，1998）反编译成可读的 C。</td></tr>
<tr><td><a href="https://github.com/alemigav/re2-64-decomp"><img src="https://opengraph.githubassets.com/1/alemigav/re2-64-decomp" width="160" alt="alemigav/re2-64-decomp"></a></td><td><a href="https://github.com/alemigav/re2-64-decomp"><b>re2-64-decomp</b></a><br><sub>alemigav</sub></td><td>用 AI 工具（REA + Ghidra）拆解任天堂64版《生化危机2》。有数千个反编译函数和验证套件，不含游戏ROM。</td></tr>
<tr><td><a href="https://github.com/RetroReversing/turok-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/8/86/Turok-dinosaur_hunter_n64_cover.png" width="160" alt="RetroReversing/turok-decomp"></a></td><td><a href="https://github.com/RetroReversing/turok-decomp"><b>turok-decomp</b></a><br><sub>RetroReversing</sub></td><td>任天堂64游戏《恐龙猎人》（Turok: Dinosaur Hunter，欧洲版）的部分匹配反编译，用AI辅助从ROM还原。需要你自己拥有的ROM。</td></tr>
<tr><td><a href="https://github.com/RetroReversing/twine-n64-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/1/12/The_World_Is_Not_Enough_Coverart.png" width="160" alt="RetroReversing/twine-n64-decomp"></a></td><td><a href="https://github.com/RetroReversing/twine-n64-decomp"><b>twine-n64-decomp</b></a><br><sub>RetroReversing</sub></td><td>把闭源的任天堂64游戏《007：择日再战》（TWINE）做匹配反编译，已经把几百个函数重写成和原版字节完全一样的C代码。需要自备ROM。</td></tr>
<tr><td></td><td><a href="https://github.com/RetroReversing/rugrats-in-paris-n64-decomp"><b>Rugrats in Paris N64 decomp</b></a></td><td>正在进行的任天堂64平台游戏《Rugrats in Paris》反编译项目。</td></tr>
<tr><td><a href="https://github.com/golem-and-kiln/N64-007-the-world-is-not-enough"><img src="images/badged/icons/windows.webp" alt="golem-and-kiln/N64-007-the-world-is-not-enough (Windows)"></a></td><td><a href="https://github.com/golem-and-kiln/N64-007-the-world-is-not-enough"><b>N64-007-the-world-is-not-enough</b></a><br><sub>golem-and-kiln</sub></td><td>把 N64 游戏《007：末日危机》的闭源代码反编译成可匹配的 C，并做成能在电脑上原生运行的移植版。</td></tr>
<tr><td><a href="https://github.com/RetroReversing/penny-racers-decomp"><img src="images/penny-racers-decomp-og.png" width="160" alt="RetroReversing/penny-racers-decomp"></a></td><td><a href="https://github.com/RetroReversing/penny-racers-decomp"><b>penny-racers-decomp</b></a><br><sub>RetroReversing</sub></td><td>任天堂 64 游戏《Penny Racers》的匹配反编译公开进度，AI 助手只保留能逐字节重建原版的 C 代码。</td></tr>
<tr><td></td><td><a href="https://github.com/RetroReversing/asteroids-hyper-64-decomp"><b>Asteroids Hyper 64 decompilation</b></a></td><td>把任天堂64游戏《Asteroids Hyper 64》还原成能编译出一模一样机器码的C代码。</td></tr>
<tr><td></td><td><a href="https://github.com/RetroReversing/micromachines64turbo-n64-decomp"><b>Micro Machines 64 Turbo decomp</b></a></td><td>任天堂64赛车游戏《Micro Machines 64 Turbo》的反编译项目。</td></tr>
<tr><td><a href="https://github.com/RetroReversing/shadowman-decomp"><img src="https://opengraph.githubassets.com/1/RetroReversing/shadowman-decomp" width="160" alt="RetroReversing/shadowman-decomp"></a></td><td><a href="https://github.com/RetroReversing/shadowman-decomp"><b>shadowman-decomp</b></a><br><sub>RetroReversing</sub></td><td>任天堂64版《暗影人》的匹配反编译项目。</td></tr>
<tr><td></td><td><a href="https://github.com/RetroReversing/brunswickbowling-n64-decomp"><b>Brunswick Bowling N64 decomp</b></a></td><td>用 decompdecomp 辅助的《Brunswick Bowling》（N64）逐字节匹配反编译。</td></tr>
<tr><td></td><td><a href="https://github.com/RetroReversing/a-bugs-life-n64-decomp"><b>A Bug&#x27;s Life N64 decomp</b></a></td><td>用 decompdecomp 辅助的《虫虫危机》（N64）逐字节匹配反编译。</td></tr>
<tr><td></td><td><a href="https://github.com/RetroReversing/new-tetris-n64-decomp"><b>new-tetris-n64-decomp</b></a><br><sub>RetroReversing</sub></td><td>任天堂 64 益智游戏《新俄罗斯方块》的匹配反编译。大部分函数现在编译出来的机器码和原版完全一样。</td></tr>
<tr><td></td><td><a href="https://github.com/RetroReversing/hydro-thunder-n64-decomp"><b>hydro-thunder-n64-decomp</b></a><br><sub>RetroReversing</sub></td><td>《Hydro Thunder》（N64）的匹配反编译：大部分函数已重写成能编译出与原版完全一样字节的 C 代码。从 decompdecomp 起步，需要你自己的 ROM。</td></tr>
<tr><td></td><td><a href="https://github.com/RetroReversing/aero-fighters-assault-decomp"><b>aero-fighters-assault-decomp</b></a><br><sub>RetroReversing</sub></td><td>《Aero Fighters Assault》（N64）的匹配反编译：绝大部分函数已重写成能编译出与原版完全一样字节的 C 代码。从 decompdecomp 起步，需要自备 ROM。</td></tr>
<tr><td><a href="https://github.com/jnmartin84/waverace64-decomp"><img src="https://opengraph.githubassets.com/1/jnmartin84/waverace64-decomp" width="160" alt="jnmartin84/waverace64-decomp"></a></td><td><a href="https://github.com/jnmartin84/waverace64-decomp"><b>waverace64-decomp</b></a><br><sub>jnmartin84</sub></td><td>把闭源的任天堂 64 游戏《水上摩托 64》（美国 Rev A）完整反编译成 C 代码，能逐字节重建原版 ROM。</td></tr>
<tr><td></td><td><a href="https://github.com/RetroReversing/milos-astro-lanes-n64-decomp"><b>milos-astro-lanes-n64-decomp</b></a><br><sub>RetroReversing</sub></td><td>从零重写的闭源 N64 游戏《Milo&#x27;s Astro Lanes》逐字节匹配反编译：用原编译器编译后与原版字节完全一致的 C 代码。</td></tr>
<tr><td></td><td><a href="https://github.com/RetroReversing/gt64-n64-decomp"><b>gt64-n64-decomp</b></a><br><sub>RetroReversing</sub></td><td>闭源 N64 赛车游戏 GT64 的逐字节匹配反编译：用 C 重写函数，原时期编译器能生成与原版完全一致的机器码。</td></tr>
<tr><td></td><td><a href="https://github.com/RetroReversing/tarzan-n64-decomp"><b>tarzan-n64-decomp</b></a><br><sub>RetroReversing</sub></td><td>闭源 N64 游戏《人猿泰山》几乎完成的逐字节匹配反编译：大部分函数已能用游戏原编译器编译出与原版完全一致的字节。</td></tr>
</table>

</details>


#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/Zelda64Recomp/Zelda64Recomp"><img src="images/badged/Zelda64Recomp-Zelda64Recomp.webp" alt="Zelda64Recomp/Zelda64Recomp (Windows)" width="160"></a></td><td><a href="https://github.com/Zelda64Recomp/Zelda64Recomp"><b>Zelda64Recomp</b></a><br><sub>Zelda64Recomp</sub></td><td>重编译到 PC 的姆吉拉的假面，支持现代操作（ROM 自备）</td></tr>
<tr><td><a href="https://github.com/2ship2harkinian/2ship2harkinian"><img src="images/badged/2ship2harkinian-2ship2harkinian.webp" alt="2ship2harkinian/2ship2harkinian (Windows)" width="160"></a></td><td><a href="https://github.com/2ship2harkinian/2ship2harkinian"><b>2ship2harkinian</b></a><br><sub>2ship2harkinian</sub></td><td>在 PC 上原生运行塞尔达：姆吉拉的假面（ROM 自备）</td></tr>
<tr><td><a href="https://github.com/ThatGuyMcd/DKR-R"><img src="https://upload.wikimedia.org/wikipedia/en/7/72/Diddy_Kong_Racing_Cover_Art.png" width="160" alt="DKR-R"></a></td><td><a href="https://github.com/ThatGuyMcd/DKR-R"><b>DKR-R</b></a></td><td>把原版N64的迪迪刚赛车静态重编译成支持在线多人的电脑游戏。需要自己的ROM。</td></tr>
<tr><td><a href="https://github.com/HarvestMoon64Recomp/HarvestMoon64Recomp"><img src="images/badged/HarvestMoon64Recomp-HarvestMoon64Recomp.webp" alt="HarvestMoon64Recomp/HarvestMoon64Recomp (Windows)" width="160"></a></td><td><a href="https://github.com/HarvestMoon64Recomp/HarvestMoon64Recomp"><b>HarvestMoon64Recomp</b></a><br><sub>HarvestMoon64Recomp</sub></td><td>用现代电脑玩《牧场物语64》：把原版 N64 游戏静态重编译成原生程序，画质更好，还能装模组。</td></tr>
<tr><td><a href="https://github.com/TK22-26/JetForceGemini-Recomp"><img src="images/badged/TK22-26-JetForceGemini-Recomp.webp" alt="TK22-26/JetForceGemini-Recomp (Windows)" width="160"></a></td><td><a href="https://github.com/TK22-26/JetForceGemini-Recomp"><b>JetForceGemini-Recomp</b></a><br><sub>TK22-26</sub></td><td>把 1999 年的 N64 游戏《双子星英雄》的代码转成能在 Windows 上原生运行的程序。需要自己的 ROM。</td></tr>
<tr><td><a href="https://github.com/n64hub/mario-party-recomp"><img src="images/badged/Mario-Party-Recompiled.webp" alt="Mario Party: Recompiled (Windows, Web / HTML5)" width="160"></a></td><td><a href="https://github.com/n64hub/mario-party-recomp"><b>Mario Party: Recompiled</b></a></td><td>把原版任天堂64的马里奥派对用静态重编译变成能在电脑和浏览器里直接跑的游戏。需要自己提供ROM。</td></tr>
<tr><td><a href="https://github.com/RetroPulse03/WinBackRecomp"><img src="images/badged/RetroPulse03-WinBackRecomp.webp" alt="RetroPulse03/WinBackRecomp (Windows)" width="160"></a></td><td><a href="https://github.com/RetroPulse03/WinBackRecomp"><b>WinBackRecomp</b></a><br><sub>RetroPulse03</sub></td><td>N64游戏《WinBack：秘密行动》的原生PC移植版，通过静态重编译实现。不含ROM。</td></tr>
<tr><td></td><td><a href="https://github.com/wootbeer/millianhero"><b>millianhero</b></a><br><sub>wootbeer</sub></td><td>用静态重编译把 1998 年 N64 游戏《炸弹人英雄》做成原生 PC 和安卓移植版。需要自己提供 ROM。</td></tr>
</table>

#### 静态重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/n64hub/mario-party-trinity-recomp"><img src="https://opengraph.githubassets.com/1/n64hub/mario-party-trinity-recomp" width="160" alt="n64hub/mario-party-trinity-recomp"></a></td><td><a href="https://github.com/n64hub/mario-party-trinity-recomp"><b>mario-party-trinity-recomp</b></a><br><sub>n64hub</sub></td><td>用 AI 写的静态重编译，把《马里奥派对》1、2、3 合成一个原生 PC 游戏。需要自备 N64 ROM。</td></tr>
<tr><td><a href="https://github.com/ADHD-TISM/South-Park-Recomp"><img src="images/south-park-n64-cover.jpg" width="160" alt="ADHD-TISM/South-Park-Recomp"></a></td><td><a href="https://github.com/ADHD-TISM/South-Park-Recomp"><b>South-Park-Recomp</b></a><br><sub>ADHD-TISM</sub></td><td>早期进行中的项目：把任天堂 64 上的《南方公园》通过静态重编译做成可以在 Windows 上原生运行的版本，不需要模拟器</td></tr>
<tr><td><a href="https://github.com/idealcreativebr/gitlab-sonicdcer--starfox64recomp"><img src="images/starfox64recomp-og.png" width="160" alt="idealcreativebr/gitlab-sonicdcer--starfox64recomp"></a></td><td><a href="https://github.com/idealcreativebr/gitlab-sonicdcer--starfox64recomp"><b>gitlab-sonicdcer--starfox64recomp</b></a><br><sub>idealcreativebr</sub></td><td>一个公开镜像：把原来闭源的 N64 游戏《星际火狐64》通过静态重编译做成现代原生移植版。需要你自己准备 ROM。</td></tr>
<tr><td><a href="https://github.com/idealcreativebr/gitlab-sonicdcer--mariokart64recomp"><img src="images/mariokart64recomp-og.png" width="160" alt="idealcreativebr/gitlab-sonicdcer--mariokart64recomp"></a></td><td><a href="https://github.com/idealcreativebr/gitlab-sonicdcer--mariokart64recomp"><b>gitlab-sonicdcer--mariokart64recomp</b></a><br><sub>idealcreativebr</sub></td><td>一个公开镜像：把原来闭源的 N64 游戏《马里奥赛车64》通过静态重编译做成带增强功能的现代原生移植版。需要你自己准备 ROM。</td></tr>
</table>

#### 资源提取与工具

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/ethteck/splat">预览暂不可用 · 查看原项目</a></td><td><a href="https://github.com/ethteck/splat"><b>splat</b></a><br><sub>ethteck</sub></td><td>把 N64、PS1 二进制切分成可反编译的工程</td></tr>
<tr><td><a href="https://github.com/mr-finster/miyoo64"><img src="https://miyoo-n64.pages.dev/img/montage.jpg" width="160" alt="Miyoo64"></a></td><td><a href="https://github.com/mr-finster/miyoo64"><b>Miyoo64</b></a></td><td>在超迷你的 Miyoo Mini 掌机上原生运行十六款经典 N64 游戏，代码来自社区反编译项目，而不是模拟器。</td></tr>
<tr><td><a href="https://github.com/NEstelami/ZAPD"><img src="https://raw.githubusercontent.com/NEstelami/ZAPD/master/docs/zapd_warning_example.png?raw=true" width="160" alt="NEstelami/ZAPD"></a></td><td><a href="https://github.com/NEstelami/ZAPD"><b>ZAPD</b></a><br><sub>NEstelami</sub></td><td>把 Zelda 64 的资源转成可编辑的源文件</td></tr>
</table>

### GameCube

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/doldecomp/melee"><img src="https://upload.wikimedia.org/wikipedia/en/7/75/Super_Smash_Bros_Melee_box_art.png" width="160" alt="doldecomp/melee"></a></td><td><a href="https://github.com/doldecomp/melee"><b>melee</b></a><br><sub>doldecomp</sub></td><td>任天堂明星大乱斗 DX，反编译为 C</td></tr>
<tr><td><a href="https://github.com/zeldaret/tp"><img src="https://upload.wikimedia.org/wikipedia/en/0/0e/The_Legend_of_Zelda_Twilight_Princess_Game_Cover.jpg" width="160" alt="zeldaret/tp"></a></td><td><a href="https://github.com/zeldaret/tp"><b>tp</b></a><br><sub>zeldaret</sub></td><td>塞尔达：黄昏公主，反编译为 C++</td></tr>
<tr><td><a href="https://github.com/zeldaret/tww"><img src="https://upload.wikimedia.org/wikipedia/en/7/79/The_Legend_of_Zelda_The_Wind_Waker.jpg" width="160" alt="zeldaret/tww"></a></td><td><a href="https://github.com/zeldaret/tww"><b>tww</b></a><br><sub>zeldaret</sub></td><td>塞尔达：风之杖，反编译为 C</td></tr>
<tr><td><a href="https://github.com/projectPiki/pikmin2"><img src="https://upload.wikimedia.org/wikipedia/en/3/38/Pikmin_2_Case.jpg" width="160" alt="projectPiki/pikmin2"></a></td><td><a href="https://github.com/projectPiki/pikmin2"><b>pikmin2</b></a><br><sub>projectPiki</sub></td><td>皮克敏 2，反编译为 C++</td></tr>
<tr><td><a href="https://github.com/doldecomp/sms"><img src="https://upload.wikimedia.org/wikipedia/en/0/05/Super_Mario_Sunshine_Box_Art.png" width="160" alt="doldecomp/sms"></a></td><td><a href="https://github.com/doldecomp/sms"><b>sms</b></a><br><sub>doldecomp</sub></td><td>超级马里奥阳光，反编译为 C++</td></tr>
<tr><td><a href="https://github.com/projectPiki/pikmin"><img src="https://upload.wikimedia.org/wikipedia/en/1/13/Pikmin_cover_art.jpg" width="160" alt="projectPiki/pikmin"></a></td><td><a href="https://github.com/projectPiki/pikmin"><b>pikmin</b></a><br><sub>projectPiki</sub></td><td>GameCube 原版《皮克敏》的匹配反编译。CC0-1.0。</td></tr>
<tr><td><a href="https://github.com/doldecomp/ttyd"><img src="https://upload.wikimedia.org/wikipedia/en/1/18/Paper_Mario_The_Thousand-Year_Door_%28artwork%29.jpg" width="160" alt="doldecomp/ttyd"></a></td><td><a href="https://github.com/doldecomp/ttyd"><b>ttyd</b></a><br><sub>doldecomp</sub></td><td>《纸片马里奥：千年之门》（日版 G8MJ01）的进行中匹配反编译。MIT。需要自备光盘。</td></tr>
<tr><td><a href="https://github.com/karamzov123/fzero-gx-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/6/66/F-Zero_GX_box_artwork.png" width="160" alt="karamzov123/fzero-gx-decomp"></a></td><td><a href="https://github.com/karamzov123/fzero-gx-decomp"><b>fzero-gx-decomp</b></a><br><sub>karamzov123</sub></td><td>GameCube 赛车《F-Zero GX》（美版）的匹配反编译，能逐字节还原原版二进制</td></tr>
<tr><td><a href="https://github.com/ethannicholas/bluestorm-recomp"><img src="images/badged/ethannicholas-bluestorm-recomp.webp" alt="ethannicholas/bluestorm-recomp (Windows, macOS)" width="160"></a></td><td><a href="https://github.com/ethannicholas/bluestorm-recomp"><b>bluestorm-recomp</b></a><br><sub>ethannicholas</sub></td><td>把原版 GameCube 竞速游戏《冲浪赛艇：蓝色风暴》做成原生 PC、Mac、Quest 和 Vision Pro 版本，通过提前翻译机器码实现，支持 VR 和运动模拟器。需要自己的光盘。</td></tr>
<tr><td></td><td><a href="https://github.com/fire-emblem-decomp/fepor"><b>fepor</b></a><br><sub>fire-emblem-decomp</sub></td><td>对 GameCube 上的战略游戏《火焰纹章 苍炎之轨迹》进行字节匹配反编译，并提供用 Aurora 引擎做的 PC 移植版。</td></tr>
<tr><td><a href="https://github.com/octavioCuatrochio/nfsu2-gcpc"><img src="https://opengraph.githubassets.com/1/octavioCuatrochio/nfsu2-gcpc" width="160" alt="octavioCuatrochio/nfsu2-gcpc"></a></td><td><a href="https://github.com/octavioCuatrochio/nfsu2-gcpc"><b>nfsu2-gcpc</b></a><br><sub>octavioCuatrochio</sub></td><td>对《极品飞车：地下狂飙2》进行函数级重写，行为与原版 PC 游戏一致，借助 GameCube 版的调试符号获得原始名称和类型。通过代理 DLL 在原版游戏内运行。</td></tr>
<tr><td></td><td><a href="https://github.com/kyleckroeger/moh-frontline-decomp"><b>moh-frontline-decomp</b></a></td><td>《荣誉勋章：前线》（GameCube）的逐字节匹配反编译，用 C 源码重建原始可执行文件。</td></tr>
<tr><td><a href="https://github.com/dev-camo/shadow-decomp"><img src="images/shadow-decomp.png" width="160" alt="dev-camo/shadow-decomp"></a></td><td><a href="https://github.com/dev-camo/shadow-decomp"><b>shadow-decomp</b></a><br><sub>dev-camo</sub></td><td>对闭源的 GameCube 游戏《刺猬夏特》进行的匹配反编译进行中项目。需要自己的游戏副本。</td></tr>
<tr><td></td><td><a href="https://github.com/alydarus/stw-decomp"><b>Spartan: Total Warrior (GameCube)</b></a></td><td>把 2005 年 GameCube 游戏《斯巴达：全面战争》的源代码从零还原出来，编译后机器码和原版完全一致的匹配反编译项目。</td></tr>
<tr><td><a href="https://github.com/Iska-ni/DigimonBattleChronicleRecomp-Optimize-Mediatek-G100"><img src="images/badged/icons/windows-linux-android.webp" alt="Iska-ni/DigimonBattleChronicleRecomp-Optimize-Mediatek-G100 (Windows, Linux, Android)"></a></td><td><a href="https://github.com/Iska-ni/DigimonBattleChronicleRecomp-Optimize-Mediatek-G100"><b>DigimonBattleChronicleRecomp-Optimize-Mediatek-G100</b></a><br><sub>Iska-ni</sub></td><td>把 GameCube 游戏《数码宝贝格斗编年史》（数码宝贝格斗竞技场2）静态重编译成能在 Windows、Linux 和 Android 上原生运行的版本，不用模拟器。</td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+1)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/TechLovin/zelda-four-swords-decomp"><img src="https://opengraph.githubassets.com/1/TechLovin/zelda-four-swords-decomp" width="160" alt="TechLovin/zelda-four-swords-decomp"></a></td><td><a href="https://github.com/TechLovin/zelda-four-swords-decomp"><b>zelda-four-swords-decomp</b></a><br><sub>TechLovin</sub></td><td>任天堂《塞尔达传说：四支剑》GameCube 版的匹配反编译，用你自己的游戏光盘把 main.dol 逐字节还原</td></tr>
</table>

</details>


#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/Hero88go/melee-unlocked"><img src="images/badged/Hero88go-melee-unlocked.webp" alt="Hero88go/melee-unlocked (Windows)" width="160"></a></td><td><a href="https://github.com/Hero88go/melee-unlocked"><b>melee-unlocked</b></a><br><sub>Hero88go</sub></td><td>把 Super Smash Bros. Melee 的反编译源码编译成原生 Windows 版本，解锁帧率并支持 Slippi 联机。</td></tr>
<tr><td><a href="https://github.com/IlluminaeX/recompful-joe"><img src="images/badged/icons/windows.webp" alt="IlluminaeX/recompful-joe (Windows)"></a></td><td><a href="https://github.com/IlluminaeX/recompful-joe"><b>recompful-joe</b></a><br><sub>IlluminaeX</sub></td><td>把闭源的 GameCube 游戏《Viewtiful Joe》通过静态重编译做成能在 Windows 上原生运行的程序。需要自己的光盘。</td></tr>
<tr><td><a href="https://github.com/Producdevity/sms-linux-arm-port"><img src="images/badged/Producdevity-sms-linux-arm-port.webp" alt="Producdevity/sms-linux-arm-port (Linux)" width="160"></a></td><td><a href="https://github.com/Producdevity/sms-linux-arm-port"><b>sms-linux-arm-port</b></a><br><sub>Producdevity</sub></td><td>用公开的反编译成果，在 Linux ARM 掌机（比如跑 PortMaster 的设备）上原生玩 GameCube 的《超级马里奥阳光》，需要自己提供光盘镜像。</td></tr>
<tr><td><a href="https://github.com/Trick230/DualizeRecomp"><img src="images/badged/Trick230-DualizeRecomp.webp" alt="Trick230/DualizeRecomp (Windows)" width="160"></a></td><td><a href="https://github.com/Trick230/DualizeRecomp"><b>DualizeRecomp</b></a><br><sub>Trick230</sub></td><td>把 Wii 游戏《NiGHTS: Journey of Dreams》静态重编译成原生 PC 程序</td></tr>
<tr><td><a href="https://github.com/Odrannnn/MetroidPrime2Port"><img src="images/badged/Odrannnn-MetroidPrime2Port.webp" alt="Odrannnn/MetroidPrime2Port (Windows, Linux, Android)" width="160"></a></td><td><a href="https://github.com/Odrannnn/MetroidPrime2Port"><b>MetroidPrime2Port</b></a><br><sub>Odrannnn</sub></td><td>从零基于反编译重建的《银河战士Prime 2：回声》原生多平台移植（原闭源GameCube游戏），无需模拟器即可在PC、Linux、安卓等设备上玩。</td></tr>
<tr><td><a href="https://github.com/Odrannnn/MetroidPrimePort"><img src="https://upload.wikimedia.org/wikipedia/en/b/ba/MetroidPrimebox.jpg" width="160" alt="Odrannnn/MetroidPrimePort"></a></td><td><a href="https://github.com/Odrannnn/MetroidPrimePort"><b>MetroidPrimePort</b></a><br><sub>Odrannnn</sub></td><td>基于匹配反编译重建的《银河战士Prime》原生多平台移植（原闭源GameCube游戏），无需模拟器，还能导入重制版模型。</td></tr>
</table>

#### 静态重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td></td><td><a href="https://github.com/teclilla18/sonic-riders-recomp"><b>Sonic Riders Recomp</b></a></td><td>把 2006 年 GameCube 上的滑板竞速游戏《索尼克滑板》用静态重编译做成原生程序，能在电脑、Switch、安卓等设备上直接玩，不用模拟器。需要自备游戏镜像。</td></tr>
<tr><td><a href="https://github.com/Vyzroh/mp7-recomp"><img src="images/mp7-recomp-og.png" width="160" alt="Vyzroh/mp7-recomp"></a></td><td><a href="https://github.com/Vyzroh/mp7-recomp"><b>mp7-recomp</b></a><br><sub>Vyzroh</sub></td><td>把原来闭源的 GameCube 游戏《马里奥派对 7》通过静态重编译做成能在电脑上原生运行的版本。需要你自己准备光盘。</td></tr>
<tr><td></td><td><a href="https://github.com/CBOC-Vita-Lab/mario-party-4-vita"><b>mario-party-4-vita</b></a><br><sub>CBOC-Vita-Lab</sub></td><td>让《马里奥派对4》原生运行在 PS Vita 和 PS TV 上，支持宽屏和多人，不用模拟器。需要自备光盘。</td></tr>
<tr><td><a href="https://github.com/MolotovMan1263/competingworlds-recomp"><img src="https://opengraph.githubassets.com/88319444d9a34d716c11ffaa2723a04e835723727b96bb44f7b1be86bc5ab550/MolotovMan1263/competingworlds-recomp" width="160" alt="Tales of Symphonia GC recomp"></a></td><td><a href="https://github.com/MolotovMan1263/competingworlds-recomp"><b>Tales of Symphonia GC recomp</b></a></td><td>把 GameCube 版《传说的共生》静态重编译成 Windows 和 Android 上能原生运行的程序（用你自己的盘）</td></tr>
</table>

#### 资源提取与工具

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/encounter/objdiff"><img src="https://raw.githubusercontent.com/encounter/objdiff/main/assets/screen-symbols.png" width="160" alt="encounter/objdiff"></a></td><td><a href="https://github.com/encounter/objdiff"><b>objdiff</b></a><br><sub>encounter</sub></td><td>一眼看出你的反编译函数还差在哪</td></tr>
<tr><td><a href="https://github.com/encounter/decomp-toolkit"><img src="https://opengraph.githubassets.com/1/encounter/decomp-toolkit" width="160" alt="encounter/decomp-toolkit"></a></td><td><a href="https://github.com/encounter/decomp-toolkit"><b>decomp-toolkit</b></a><br><sub>encounter</sub></td><td>众多 GameCube、Wii 反编译项目背后的工具链</td></tr>
</table>

### Wii

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/tangerineturtle1/Faceship"><img src="https://opengraph.githubassets.com/1/tangerineturtle1/Faceship" width="160" alt="FaceShip: Super Mario Galaxy 2"></a></td><td><a href="https://github.com/tangerineturtle1/Faceship"><b>FaceShip: Super Mario Galaxy 2</b></a></td><td>把任天堂 Wii 上的《超级马里奥银河 2》原版代码静态重编译成原生 PC 程序，直接在电脑上玩。需要你自己的游戏光盘。</td></tr>
<tr><td><a href="https://github.com/snailspeed3/mkw"><img src="https://upload.wikimedia.org/wikipedia/en/d/d6/Mario_Kart_Wii.png" width="160" alt="snailspeed3/mkw"></a></td><td><a href="https://github.com/snailspeed3/mkw"><b>mkw</b></a><br><sub>snailspeed3</sub></td><td>《马里奥赛车Wii》（PAL RMCP01）的进行中匹配反编译。原仓库为 riidefi/mkw。CC0-1.0。需要自备光盘。</td></tr>
<tr><td><a href="https://github.com/zeldaret/ss"><img src="https://upload.wikimedia.org/wikipedia/en/9/99/Legend_of_Zelda_Skyward_Sword_boxart.png" width="160" alt="zeldaret/ss"></a></td><td><a href="https://github.com/zeldaret/ss"><b>ss</b></a><br><sub>zeldaret</sub></td><td>塞尔达：天空之剑，反编译为 C</td></tr>
<tr><td><a href="https://github.com/DarkRTA/rb3"><img src="https://upload.wikimedia.org/wikipedia/en/3/3b/Rock_Band_3_Game_Cover.jpg" width="160" alt="DarkRTA/rb3"></a></td><td><a href="https://github.com/DarkRTA/rb3"><b>rb3</b></a><br><sub>DarkRTA</sub></td><td>摇滚乐队 3（Wii），反编译为 C++</td></tr>
<tr><td><a href="https://github.com/doldecomp/brawl"><img src="https://opengraph.githubassets.com/d56d59a346b7710e3a8de23a4df292a6b3a906db9e7cd0699bc4d258e8088775/doldecomp/brawl" width="160" alt="doldecomp/brawl"></a></td><td><a href="https://github.com/doldecomp/brawl"><b>brawl</b></a><br><sub>doldecomp</sub></td><td>正在进行的《任天堂明星大乱斗X》（Wii 闭源游戏）逐字节匹配反编译，用 C 源代码重建与原版一致的程序。</td></tr>
<tr><td><a href="https://github.com/VoltTMC/SonicColorsRecomp"><img src="images/badged/VoltTMC-SonicColorsRecomp.webp" alt="VoltTMC/SonicColorsRecomp (Windows)" width="160"></a></td><td><a href="https://github.com/VoltTMC/SonicColorsRecomp"><b>SonicColorsRecomp</b></a><br><sub>VoltTMC</sub></td><td>用静态重编译把闭源的 Wii 游戏《索尼克色彩》做成能在 PC 上原生运行的程序。</td></tr>
<tr><td><a href="https://github.com/Cenzo239/radiant-dawn-decomp"><img src="https://opengraph.githubassets.com/1/Cenzo239/radiant-dawn-decomp" width="160" alt="Cenzo239/radiant-dawn-decomp"></a></td><td><a href="https://github.com/Cenzo239/radiant-dawn-decomp"><b>radiant-dawn-decomp</b></a><br><sub>Cenzo239</sub></td><td>对闭源 Wii 游戏《火焰之纹章：晓之女神》进行的匹配反编译项目，目标是从零售 ROM 逐字节还原原始源代码。</td></tr>
<tr><td><a href="https://github.com/Producdevity/botw-wiiu-decomp"><img src="images/botw-wiiu-decomp-og.png" width="160" alt="Producdevity/botw-wiiu-decomp"></a></td><td><a href="https://github.com/Producdevity/botw-wiiu-decomp"><b>botw-wiiu-decomp</b></a><br><sub>Producdevity</sub></td><td>社区项目，把《塞尔达传说：旷野之息》Wii U 版的代码还原成可匹配的 C++，并提供工具帮助 AI 代理参与贡献。</td></tr>
<tr><td></td><td><a href="https://github.com/Xzyrian/NSMBW_Static_Decompilation_C"><b>NSMBW_Static_Decompilation_C</b></a><br><sub>Xzyrian</sub></td><td>把闭源的《新超级马里奥兄弟 Wii》通过静态反编译，把 PowerPC 指令翻译成 C 代码</td></tr>
<tr><td></td><td><a href="https://github.com/HopeAero/mlbpp08-decomp"><b>MLB Power Pros 2008 decomp</b></a></td><td>把任天堂 Wii 棒球游戏《MLB Power Pros 2008》完整反编译成能匹配原版的 C 源码。需要自备光盘。</td></tr>
<tr><td><a href="https://github.com/lemiur/shsm-decomp">预览暂不可用 · 查看原项目</a></td><td><a href="https://github.com/lemiur/shsm-decomp"><b>shsm-decomp</b></a><br><sub>lemiur</sub></td><td>从零开始对 Wii 恐怖游戏《寂静岭：破碎记忆》做匹配反编译，让原版编译器编出完全一样的代码。</td></tr>
<tr><td><a href="https://github.com/persecom/fe10-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/d/d4/Fire_Emblem_Radiant_Dawn_Box_Art.jpg" width="160" alt="persecom/fe10-decomp"></a></td><td><a href="https://github.com/persecom/fe10-decomp"><b>fe10-decomp</b></a><br><sub>persecom</sub></td><td>把闭源的 Wii 游戏《火焰纹章：晓之女神》还原成能对上原版字节的源代码，需要自己提供游戏 dump。</td></tr>
<tr><td><a href="https://github.com/SomeComputerGuy/paintsplash-decomp"><img src="images/badged/icons/android.webp" alt="SomeComputerGuy/paintsplash-decomp (Android)"></a></td><td><a href="https://github.com/SomeComputerGuy/paintsplash-decomp"><b>paintsplash-decomp</b></a><br><sub>SomeComputerGuy</sub></td><td>把任天堂 Wii U 上的《纸片马里奥：色彩飞溅》一点点还原成可读的 C++ 代码，用来做原生安卓移植。</td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/josiahg2502-glitch/BrawlRecompiled"><img src="images/badged/josiahg2502-glitch-BrawlRecompiled.webp" alt="josiahg2502-glitch/BrawlRecompiled (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/josiahg2502-glitch/BrawlRecompiled"><b>BrawlRecompiled</b></a><br><sub>josiahg2502-glitch</sub></td><td>把 2008 年 Wii 游戏《大乱斗 特别版》（Super Smash Bros. Brawl）的 PowerPC 代码静态重编译成原生 PC 程序，支持 4K、高帧率和模组。需要自己的光盘。</td></tr>
<tr><td><a href="https://github.com/PotatoRecomp/RE4Wii-Android"><img src="images/badged/PotatoRecomp-RE4Wii-Android.webp" alt="PotatoRecomp/RE4Wii-Android (Android)" width="160"></a></td><td><a href="https://github.com/PotatoRecomp/RE4Wii-Android"><b>RE4Wii-Android</b></a><br><sub>PotatoRecomp</sub></td><td>《生化危机4》Wii版的原生Android移植，通过将PowerPC游戏代码静态重编译为C++实现，无需模拟器。需自备光盘。</td></tr>
<tr><td><a href="https://github.com/RivierGrullon/kirby-epic-yarn-recomp"><img src="images/badged/RivierGrullon-kirby-epic-yarn-recomp.webp" alt="RivierGrullon/kirby-epic-yarn-recomp (Linux)" width="160"></a></td><td><a href="https://github.com/RivierGrullon/kirby-epic-yarn-recomp"><b>kirby-epic-yarn-recomp</b></a><br><sub>RivierGrullon</sub></td><td>把Wii游戏《毛线卡比》静态重编译成原生Linux程序的原型，使用Vulkan。自备光盘镜像。</td></tr>
<tr><td><a href="https://github.com/arelkair/wiiparty-recomp"><img src="images/badged/arelkair-wiiparty-recomp.webp" alt="arelkair/wiiparty-recomp (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/arelkair/wiiparty-recomp"><b>wiiparty-recomp</b></a><br><sub>arelkair</sub></td><td>把闭源的 Wii Party 游戏通过提前翻译代码，做成原生电脑程序，用自己的光盘就能在高分辨率下玩桌游和小游戏。</td></tr>
<tr><td><a href="https://github.com/darkuni/resident-evil-darkside-chronicles-recomp"><img src="images/badged/darkuni-resident-evil-darkside-chronicles-recomp.webp" alt="darkuni/resident-evil-darkside-chronicles-recomp (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/darkuni/resident-evil-darkside-chronicles-recomp"><b>resident-evil-darkside-chronicles-recomp</b></a><br><sub>darkuni</sub></td><td>把闭源Wii游戏《生化危机：黑暗编年史》通过静态重编译做成原生Windows和Linux版。目前可玩，需自备光盘镜像。</td></tr>
<tr><td><a href="https://github.com/RenaeTheRaven/BrawlRecompiled-Android"><img src="images/badged/icons/android.webp" alt="RenaeTheRaven/BrawlRecompiled-Android (Android)"></a></td><td><a href="https://github.com/RenaeTheRaven/BrawlRecompiled-Android"><b>BrawlRecompiled-Android</b></a><br><sub>RenaeTheRaven</sub></td><td>非官方 Android 版《任天堂明星大乱斗X》静态重编译移植（需自备光盘）</td></tr>
<tr><td><a href="https://github.com/wootbeer/gwgrecomp"><img src="images/badged/icons/windows.webp" alt="wootbeer/gwgrecomp (Windows)"></a></td><td><a href="https://github.com/wootbeer/gwgrecomp"><b>gwgrecomp</b></a><br><sub>wootbeer</sub></td><td>把 Wii 上的《几何战争：星系》静态重编译成原生 PC 移植，在现代运行时上运行。需要你自己的光盘转储。</td></tr>
<tr><td><a href="https://github.com/eaxiumnet/swbf3-recomp"><img src="images/badged/icons/windows.webp" alt="eaxiumnet/swbf3-recomp (Windows)"></a></td><td><a href="https://github.com/eaxiumnet/swbf3-recomp"><b>swbf3-recomp</b></a><br><sub>eaxiumnet</sub></td><td>把闭源的 Wii 游戏《星球大战：前线 III》通过静态重编译做成能在 PC 上原生运行的程序。需要自己的光盘。</td></tr>
<tr><td><a href="https://github.com/frootloops-1/resortcompiled"><img src="images/badged/frootloops-1-resortcompiled.webp" alt="frootloops-1/resortcompiled (Windows)" width="160"></a></td><td><a href="https://github.com/frootloops-1/resortcompiled"><b>resortcompiled</b></a><br><sub>frootloops-1</sub></td><td>通过静态重编译把 Wii Sports Resort 做成电脑原生版（WiiCompiled + Aurora）。需要自备 PAL 光盘镜像。</td></tr>
</table>

#### 静态重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td></td><td><a href="https://github.com/Vyzroh/smg2-recomp"><b>Super Mario Galaxy 2 Recompiled</b></a></td><td>用 DolRecomp 把 Wii 版《超级马里奥银河 2》静态重编译成可在电脑上直接运行的原生程序，仓库里不包含任何游戏文件。</td></tr>
<tr><td><a href="https://github.com/ScourgeLDK/London2012-Recompiled"><img src="https://opengraph.githubassets.com/1/ScourgeLDK/London2012-Recompiled" width="160" alt="ScourgeLDK/London2012-Recompiled"></a></td><td><a href="https://github.com/ScourgeLDK/London2012-Recompiled"><b>London2012-Recompiled</b></a><br><sub>ScourgeLDK</sub></td><td>让你能在 Windows 上原生运行自己的闭源 Wii 游戏《马里奥与索尼克 2012 伦敦奥运会》，不用模拟器。不含游戏文件。</td></tr>
</table>

### NDS

#### 超级马里奥 64 DS

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/tangosdev/sm64ds-decomp"><img src="images/sm64ds-decomp-card.png" width="160" alt="tangosdev/sm64ds-decomp"></a></td><td><a href="https://github.com/tangosdev/sm64ds-decomp"><b>sm64ds-decomp</b></a><br><sub>tangosdev</sub></td><td>从零开始、逐字节匹配的《超级马力欧64 DS》反编译项目，把原版 DS 游戏还原成可读的 C/C++ 源码。</td></tr>
<tr><td><a href="https://github.com/tangosdev/sm64ds-pc-port"><img src="images/badged/tangosdev-sm64ds-pc-port.webp" alt="tangosdev/sm64ds-pc-port (Windows)" width="160"></a></td><td><a href="https://github.com/tangosdev/sm64ds-pc-port"><b>sm64ds-pc-port</b></a><br><sub>tangosdev</sub></td><td>一个免费开源的《超级马里奥64 DS》原生Windows移植，基于匹配反编译构建。需要你自己的欧版ROM。</td></tr>
</table>

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/pret/pokeheartgold"><img src="https://upload.wikimedia.org/wikipedia/en/c/cb/PokemonHGSSBox.jpg" width="160" alt="pret/pokeheartgold"></a></td><td><a href="https://github.com/pret/pokeheartgold"><b>pokeheartgold</b></a><br><sub>pret</sub></td><td>宝可梦心金/魂银，反编译为 C</td></tr>
<tr><td><a href="https://github.com/pret/pokeplatinum"><img src="https://github.com/user-attachments/assets/157f7c15-4684-48e9-aacb-eefefbcffcec" width="160" alt="pret/pokeplatinum"></a></td><td><a href="https://github.com/pret/pokeplatinum"><b>pokeplatinum</b></a><br><sub>pret</sub></td><td>宝可梦白金的 C 源码</td></tr>
<tr><td><a href="https://github.com/pret/pokediamond"><img src="https://upload.wikimedia.org/wikipedia/en/2/2e/PokemonDiamondPearlBoxArt.jpg" width="160" alt="pret/pokediamond"></a></td><td><a href="https://github.com/pret/pokediamond"><b>pokediamond</b></a><br><sub>pret</sub></td><td>《宝可梦 钻石／珍珠》（美版）的进行中匹配反编译。需要自备 ROM。</td></tr>
<tr><td><a href="https://github.com/pret/pmd-sky"><img src="https://upload.wikimedia.org/wikipedia/en/6/63/Explorers_of_Sky_Cover_art.jpg" width="160" alt="pret/pmd-sky"></a></td><td><a href="https://github.com/pret/pmd-sky"><b>pmd-sky</b></a><br><sub>pret</sub></td><td>《宝可梦不可思议迷宫：空之探险队》的进行中反汇编。需要自备 ROM。</td></tr>
<tr><td><a href="https://github.com/fuddlesworth/pokebw2"><img src="https://upload.wikimedia.org/wikipedia/en/d/dd/Pokemon_White_2.png" width="160" alt="fuddlesworth/pokebw2"></a></td><td><a href="https://github.com/fuddlesworth/pokebw2"><b>pokebw2</b></a><br><sub>fuddlesworth</sub></td><td>反编译闭源的任天堂 DS 游戏《宝可梦 黑2 / 白2》，恢复源码以便更好理解和保存。</td></tr>
<tr><td><a href="https://github.com/zeldaret/ph"><img src="https://upload.wikimedia.org/wikipedia/en/5/5e/The_Legend_of_Zelda_Phantom_Hourglass_Game_Cover.jpg" width="160" alt="zeldaret/ph"></a></td><td><a href="https://github.com/zeldaret/ph"><b>ph</b></a><br><sub>zeldaret</sub></td><td>塞尔达：幻影沙漏，反编译为 C</td></tr>
<tr><td><a href="https://github.com/zeldaret/st"><img src="https://upload.wikimedia.org/wikipedia/en/9/91/The_Legend_of_Zelda_Spirit_Tracks_box_art.jpg" width="160" alt="zeldaret/st"></a></td><td><a href="https://github.com/zeldaret/st"><b>st</b></a><br><sub>zeldaret</sub></td><td>任天堂 DS《塞尔达传说：大地汽笛》的进行中反编译。CC0-1.0。</td></tr>
<tr><td><a href="https://github.com/DQIX/dqix-decomp"><img src="images/dqix-decomp-og.png" width="160" alt="DQIX/dqix-decomp"></a></td><td><a href="https://github.com/DQIX/dqix-decomp"><b>dqix-decomp</b></a><br><sub>DQIX</sub></td><td>把任天堂 DS 游戏《勇者斗恶龙 IX》的机器码逆向成 C++，目标是逐字节还原出原来的 ROM。</td></tr>
<tr><td><a href="https://github.com/Wiesel-1A4/Harvest_Moon_DS_EU_decomp"><img src="https://opengraph.githubassets.com/1/Wiesel-1A4/Harvest_Moon_DS_EU_decomp" width="160" alt="Wiesel-1A4/Harvest_Moon_DS_EU_decomp"></a></td><td><a href="https://github.com/Wiesel-1A4/Harvest_Moon_DS_EU_decomp"><b>Harvest_Moon_DS_EU_decomp</b></a><br><sub>Wiesel-1A4</sub></td><td>把闭源的《牧场物语 DS》（欧版）反编译成能逐字节匹配原 ROM 的 C/C++ 源码。</td></tr>
<tr><td><a href="https://github.com/jwfeniello/Warioware-D.I.Y.-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/8/81/WarioWare_D.I.Y._box_art.png" width="160" alt="jwfeniello/Warioware-D.I.Y.-decomp"></a></td><td><a href="https://github.com/jwfeniello/Warioware-D.I.Y.-decomp"><b>Warioware-D.I.Y.-decomp</b></a><br><sub>jwfeniello</sub></td><td>任天堂 DS 游戏《瓦里奥制造：自己做》的早期匹配反编译，从美版 ROM 重建源码。</td></tr>
<tr><td></td><td><a href="https://github.com/xabier2012/yugioh2011decomp"><b>yugioh2011decomp</b></a></td><td>《游戏王 5D&#x27;s 世界冠军赛 2011：超越连结》（Nintendo DS）的匹配反编译。</td></tr>
<tr><td><a href="https://github.com/999sian/four-swords-anniversary-decomp"><img src="https://opengraph.githubassets.com/1/999sian/four-swords-anniversary-decomp" width="160" alt="999sian/four-swords-anniversary-decomp"></a></td><td><a href="https://github.com/999sian/four-swords-anniversary-decomp"><b>four-swords-anniversary-decomp</b></a><br><sub>999sian</sub></td><td>把任天堂 DSiWare 上的塞尔达《四支剑 周年纪念版》做匹配反编译，把二进制还原成可读的 C/C++ 源码</td></tr>
<tr><td></td><td><a href="https://github.com/nextcode4u/jEnesisDS-Decomp-REA"><b>jEnesisDS-Decomp-REA</b></a><br><sub>nextcode4u</sub></td><td>一个免费开源的闭源jEnesisDS 0.7.4（任天堂DS上的世嘉Genesis模拟器）静态反编译项目，使用REA和Ghidra完成，并包含逐字节匹配的ROM重建。</td></tr>
<tr><td><a href="https://github.com/Pokemon-PC/pokeblack2-pc"><img src="images/badged/pokeblack2-pc.webp" alt="pokeblack2-pc (Windows)" width="160"></a></td><td><a href="https://github.com/Pokemon-PC/pokeblack2-pc"><b>pokeblack2-pc</b></a></td><td>把闭源的 DS 游戏《宝可梦 黑2》的反编译结果静态重编译成原生 PC 版本。</td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/rockenrooster/Smash64DS_Port"><img src="https://opengraph.githubassets.com/1/rockenrooster/Smash64DS_Port" width="160" alt="rockenrooster/Smash64DS_Port"></a></td><td><a href="https://github.com/rockenrooster/Smash64DS_Port"><b>Smash64DS_Port</b></a><br><sub>rockenrooster</sub></td><td>基于已有的 BattleShip 反编译，把闭源的《超级马力欧兄弟64》移植到任天堂 DS 的源码移植版。</td></tr>
<tr><td></td><td><a href="https://github.com/To-Recomp/toh-recomp"><b>Tales of Hearts Recomp</b></a></td><td>把任天堂 DS RPG《心灵传说》通过静态重编译变成能直接在 PC 上跑的原生程序。需要自备 ROM。</td></tr>
</table>

### 3DS

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/zeldaret/oot3d"><img src="https://upload.wikimedia.org/wikipedia/en/3/30/The_Legend_of_Zelda_Ocarina_of_Time_3D_box_art.png" width="160" alt="zeldaret/oot3d"></a></td><td><a href="https://github.com/zeldaret/oot3d"><b>oot3d</b></a><br><sub>zeldaret</sub></td><td>《塞尔达传说：时之笛 3D》（美版）的进行中反编译。CC0-1.0。</td></tr>
<tr><td></td><td><a href="https://github.com/lovinitvernon/oras-decomp"><b>oras-decomp</b></a><br><sub>lovinitvernon</sub></td><td>正在进行的匹配反编译：把闭源的《宝可梦 欧米伽红宝石/阿尔法蓝宝石》（Nintendo 3DS）还原成能编译出原版字节的 C++。</td></tr>
<tr><td><a href="https://github.com/ShiromiyaG/Solstice"><img src="https://upload.wikimedia.org/wikipedia/en/f/f7/Pokemon_Ultra_Sun_and_Ultra_Moon_cover_art.jpg" width="160" alt="ShiromiyaG/Solstice"></a></td><td><a href="https://github.com/ShiromiyaG/Solstice"><b>Solstice</b></a><br><sub>ShiromiyaG</sub></td><td>对闭源3DS游戏《宝可梦 究极之日/究极之月》进行匹配反编译。提供C++源码，用原版armcc编译器可还原成游戏字节。不含游戏文件。</td></tr>
<tr><td><a href="https://github.com/nojcc/mm3d-decomp"><img src="https://opengraph.githubassets.com/1/nojcc/mm3d-decomp" width="160" alt="Majora&#x27;s Mask 3D decomp"></a></td><td><a href="https://github.com/nojcc/mm3d-decomp"><b>Majora&#x27;s Mask 3D decomp</b></a></td><td>对任天堂 3DS 上《塞尔达传说：穆修拉的假面 3D》进行逆向工程和反编译，从零售版二进制中恢复原游戏的代码结构。</td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/spacestate1/albw-native"><img src="images/badged/spacestate1-albw-native.webp" alt="spacestate1/albw-native (Windows, Linux, Android)" width="160"></a></td><td><a href="https://github.com/spacestate1/albw-native"><b>albw-native</b></a><br><sub>spacestate1</sub></td><td>把任天堂 3DS 游戏《塞尔达传说：众神的三角力量2》通过反编译源码变成能在 Linux、Windows 和 Android 上直接运行的程序。需要自己的解密游戏文件。</td></tr>
<tr><td><a href="https://github.com/Okxmir/super-mario-3d-land-recompiled"><img src="images/badged/icons/windows-linux.webp" alt="Okxmir/super-mario-3d-land-recompiled (Windows, Linux)"></a></td><td><a href="https://github.com/Okxmir/super-mario-3d-land-recompiled"><b>super-mario-3d-land-recompiled</b></a><br><sub>Okxmir</sub></td><td>把 3DS 上的《超级马里奥3D乐园》游戏代码翻译成 Windows 和 Linux 能直接运行的程序，用自己的 ROM 就能在电脑上玩，不用模拟器。</td></tr>
<tr><td><a href="https://github.com/williamlavant7-dev/LM2-Recomp"><img src="images/badged/williamlavant7-dev-LM2-Recomp.webp" alt="williamlavant7-dev/LM2-Recomp (Windows)" width="160"></a></td><td><a href="https://github.com/williamlavant7-dev/LM2-Recomp"><b>LM2-Recomp</b></a><br><sub>williamlavant7-dev</sub></td><td>用你自己合法拥有的游戏文件，通过静态重编译做出的路易吉洋馆2 HD 的原生 PC 移植版。</td></tr>
<tr><td><a href="https://github.com/Okxmir/chibi-robo-zip-lash-recompiled"><img src="images/badged/Okxmir-chibi-robo-zip-lash-recompiled.webp" alt="Okxmir/chibi-robo-zip-lash-recompiled (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/Okxmir/chibi-robo-zip-lash-recompiled"><b>chibi-robo-zip-lash-recompiled</b></a><br><sub>Okxmir</sub></td><td>把 3DS 游戏《奇比机器人！拉链鞭》在 Windows 或 Linux 上原生运行，需要自己提供卡带镜像；代码事先翻译成了原生程序。</td></tr>
<tr><td><a href="https://github.com/Recoi1/RE-DEX"><img src="images/badged/Recoi1-RE-DEX.webp" alt="Recoi1/RE-DEX (Windows)" width="160"></a></td><td><a href="https://github.com/Recoi1/RE-DEX"><b>RE-DEX</b></a><br><sub>Recoi1</sub></td><td>把闭源的 3DS 版《宝可梦 X/Y》静态重编译成原生 PC 游戏，并带有 X 和 Y 玩家可以一起玩的共享在线世界。</td></tr>
</table>

#### 静态重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/Angle-Brackets/UprisingRecompiled"><img src="https://opengraph.githubassets.com/placeholder" width="160" alt="Angle-Brackets/UprisingRecompiled"></a></td><td><a href="https://github.com/Angle-Brackets/UprisingRecompiled"><b>UprisingRecompiled</b></a><br><sub>Angle-Brackets</sub></td><td>把 3DS 上的《新光神话 帕尔提娜之镜》静态重编译成可在 Windows、macOS、Linux 和 Switch 上原生运行的版本。需要自备解密 ROM。</td></tr>
<tr><td></td><td><a href="https://github.com/meandmydawgcoco-collab/sonic-generations-pc"><b>sonic-generations-pc</b></a><br><sub>meandmydawgcoco-collab</sub></td><td>通过静态重编译，把闭源的《索尼克世代》（Nintendo 3DS）做成原生 Windows 程序。</td></tr>
<tr><td></td><td><a href="https://github.com/vVKamiVv/New-Persona-3D"><b>New-Persona-3D</b></a><br><sub>vVKamiVv</sub></td><td>把 3DS 游戏《Persona Q》和《Persona Q2》通过静态重编译做成了能在电脑上原生运行的版本。需要自备游戏ROM。</td></tr>
<tr><td><a href="https://github.com/maceromsdahl/mk7recomp"><img src="https://opengraph.githubassets.com/1/maceromsdahl/mk7recomp" width="160" alt="maceromsdahl/mk7recomp"></a></td><td><a href="https://github.com/maceromsdahl/mk7recomp"><b>mk7recomp</b></a><br><sub>maceromsdahl</sub></td><td>用纯 Rust 写的静态重编译器，把闭源的 3DS 游戏《马里奥卡丁车 7》变成能在 Linux 上原生运行的程序。需要自备解密后的 .cia。</td></tr>
</table>

#### 资源提取与工具

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/3DSGuy/Project_CTR"><img src="https://opengraph.githubassets.com/1/3DSGuy/Project_CTR" width="160" alt="3DSGuy/Project_CTR"></a></td><td><a href="https://github.com/3DSGuy/Project_CTR"><b>Project_CTR</b></a><br><sub>3DSGuy</sub></td><td>构建和查看 3DS 文件格式（ctrtool / makerom）</td></tr>
</table>

### PS1

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/Xeeynamo/sotn-decomp"><img src="https://github.com/user-attachments/assets/fff7ddb2-736f-4e7d-b0ee-3c1151649773" width="160" alt="Xeeynamo/sotn-decomp"></a></td><td><a href="https://github.com/Xeeynamo/sotn-decomp"><b>sotn-decomp</b></a><br><sub>Xeeynamo</sub></td><td>恶魔城：月下夜想曲，反编译为 C</td></tr>
<tr><td><a href="https://github.com/SlickAmogus/silent-hill-decomp"><img src="images/silent-hill-decomp-card.png" width="160" alt="SlickAmogus/silent-hill-decomp"></a></td><td><a href="https://github.com/SlickAmogus/silent-hill-decomp"><b>silent-hill-decomp</b></a><br><sub>SlickAmogus</sub></td><td>基于对原版《寂静岭1》PS1 版本的反编译，做成了可以在多平台玩的开源移植版。</td></tr>
<tr><td><a href="https://github.com/shdecompilations/silent-hill-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/9/96/Silent_Hill_video_game_cover.png" width="160" alt="shdecompilations/silent-hill-decomp"></a></td><td><a href="https://github.com/shdecompilations/silent-hill-decomp"><b>silent-hill-decomp</b></a><br><sub>shdecompilations</sub></td><td>寂静岭（PS1）反编译进行中</td></tr>
<tr><td><a href="https://github.com/Legend-of-Dragoon-Modding/Severed-Chains"><img src="images/badged/Legend-of-Dragoon-Modding-Severed-Chains.webp" alt="Legend-of-Dragoon-Modding/Severed-Chains (Windows)" width="160"></a></td><td><a href="https://github.com/Legend-of-Dragoon-Modding/Severed-Chains"><b>Severed-Chains</b></a><br><sub>Legend-of-Dragoon-Modding</sub></td><td>经典 PS1 角色扮演游戏《龙骑士传说》被完整反编译成可读的 Java，可以在电脑上原生运行，还修了原版的 bug 并支持模组</td></tr>
<tr><td><a href="https://github.com/CTR-tools/ctr-native"><img src="images/ctr-native-og.png" width="160" alt="CTR-tools/ctr-native"></a></td><td><a href="https://github.com/CTR-tools/ctr-native"><b>ctr-native</b></a><br><sub>CTR-tools</sub></td><td>1999 年 PlayStation 游戏《古惑狼赛车》的逐字节匹配反编译与原生 PC 移植；同一套源码既能生成与原版完全一致的 PS1 二进制，也能构建 Windows/Linux 原生可执行文件。</td></tr>
<tr><td></td><td><a href="https://github.com/virtualonno/lain"><b>lain</b></a><br><sub>virtualonno</sub></td><td>把 PS1 的《玲音》逐函数反编译，争取跟原版字节完全一样</td></tr>
<tr><td><a href="https://github.com/gage-marshall/psx-bios-decomp"><img src="https://raw.githubusercontent.com/gage-marshall/psx-bios-decomp/main/docs/demo.gif" width="160" alt="gage-marshall/psx-bios-decomp"></a></td><td><a href="https://github.com/gage-marshall/psx-bios-decomp"><b>psx-bios-decomp</b></a><br><sub>gage-marshall</sub></td><td>把所有版本的原版 PlayStation BIOS 从零反编译并重写，编译出来的代码和原版二进制逐字节完全一致。</td></tr>
<tr><td><a href="https://github.com/Tokatta007/OpenTM2"><img src="images/badged/Tokatta007-OpenTM2.webp" alt="Tokatta007/OpenTM2 (Windows)" width="160"></a></td><td><a href="https://github.com/Tokatta007/OpenTM2"><b>OpenTM2</b></a><br><sub>Tokatta007</sub></td><td>把 1996 年的 PlayStation 游戏《Twisted Metal 2》重编译成能在 Windows 上原生运行的免费 PC 版。</td></tr>
<tr><td></td><td><a href="https://github.com/kazuyette/rr-decomp"><b>rr-decomp</b></a><br><sub>kazuyette</sub></td><td>1994 年原版 PS1《Ridge Racer》的逐字节匹配反编译，另外还有一个能在现代电脑上原生启动并游玩的静态重编译版本。自己准备光盘。</td></tr>
<tr><td><a href="https://github.com/afsenovilla/Tombi-Decomp"><img src="images/badged/afsenovilla-Tombi-Decomp.webp" alt="afsenovilla/Tombi-Decomp (Windows, Android)" width="160"></a></td><td><a href="https://github.com/afsenovilla/Tombi-Decomp"><b>Tombi-Decomp</b></a><br><sub>afsenovilla</sub></td><td>把 PS1 平台跳跃游戏《Tombi!》（北美叫 Tomba!）做成字节级匹配的 C 反编译，并提供原生 PC、安卓和 3DS 移植。需要自备光盘镜像。</td></tr>
<tr><td><a href="https://github.com/TekRantGaming/muppet-racemania-recompiled"><img src="images/badged/TekRantGaming-muppet-racemania-recompiled.webp" alt="TekRantGaming/muppet-racemania-recompiled (Windows)" width="160"></a></td><td><a href="https://github.com/TekRantGaming/muppet-racemania-recompiled"><b>muppet-racemania-recompiled</b></a><br><sub>TekRantGaming</sub></td><td>把闭源的《布偶赛车》（PlayStation）通过静态重编译做成了 PC 原生版。支持 16:9 和 60 帧。</td></tr>
<tr><td><a href="https://github.com/raulcorreia7/bof3-decomp"><img src="images/bof3-decomp.png" width="160" alt="raulcorreia7/bof3-decomp"></a></td><td><a href="https://github.com/raulcorreia7/bof3-decomp"><b>bof3-decomp</b></a><br><sub>raulcorreia7</sub></td><td>对闭源的 PlayStation 游戏《龙战士 III》（美版）进行的匹配反编译。</td></tr>
<tr><td></td><td><a href="https://github.com/ch3mic4l/mega_man_legends_1_decompiled"><b>mega_man_legends_1_decompiled</b></a><br><sub>ch3mic4l</sub></td><td>把 PS1 的《洛克人传奇》做成匹配反编译，同时用同一份源码做成原生 PC 移植</td></tr>
<tr><td><a href="https://github.com/cdlewis/snowboardkidsplus-decomp">预览暂不可用 · 查看原项目</a></td><td><a href="https://github.com/cdlewis/snowboardkidsplus-decomp"><b>snowboardkidsplus-decomp</b></a><br><sub>cdlewis</sub></td><td>对闭源的 PlayStation 游戏《滑雪板小子 Plus》进行的匹配反编译。</td></tr>
<tr><td><a href="https://github.com/TheSaltsmith69/chronocross_decomp"><img src="https://upload.wikimedia.org/wikipedia/en/9/9a/Chronocrossbox.jpg" width="160" alt="TheSaltsmith69/chronocross_decomp"></a></td><td><a href="https://github.com/TheSaltsmith69/chronocross_decomp"><b>chronocross_decomp</b></a><br><sub>TheSaltsmith69</sub></td><td>正在进行的、对闭源PS1游戏《时空之轮》（美版）做字节级匹配反编译。目前主程序已经能重建成完全一样的文件。需要自备光盘。</td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+8)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/jamescoward/ff8-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/5/5d/Final_Fantasy_8_ntsc-front.jpg" width="160" alt="jamescoward/ff8-decomp"></a></td><td><a href="https://github.com/jamescoward/ff8-decomp"><b>ff8-decomp</b></a><br><sub>jamescoward</sub></td><td>从零重写经典 PS1 游戏《最终幻想 VIII》代码的开源项目，正在进行反编译，方便重建和研究。</td></tr>
<tr><td></td><td><a href="https://github.com/SomeoneIsWorking/toystory2-decomp"><b>toystory2-decomp</b></a><br><sub>SomeoneIsWorking</sub></td><td>针对闭源 PS1 游戏《玩具总动员 2：巴斯光年拯救行动》的反编译设置，使用 splat（需自备光盘）</td></tr>
<tr><td></td><td><a href="https://github.com/lunavyqo/persona-decomp"><b>Revelations: Persona decomp</b></a></td><td>从零开始、严格洁净室的项目，把 PS1 游戏《女神异闻录》逐字节还原成能对上原版的 C 源码。</td></tr>
<tr><td><a href="https://github.com/CodaLilitari/OpenMKSF"><img src="images/badged/icons/windows.webp" alt="CodaLilitari/OpenMKSF (Windows)"></a></td><td><a href="https://github.com/CodaLilitari/OpenMKSF"><b>OpenMKSF</b></a><br><sub>CodaLilitari</sub></td><td>用 psyq-recomp 工具从你自己的光盘把 PlayStation 游戏《真人快打：特种部队》重写成能在 PC 上原生运行的版本。</td></tr>
<tr><td></td><td><a href="https://github.com/SomeoneIsWorking/crash3-decomp"><b>crash3-decomp</b></a><br><sub>SomeoneIsWorking</sub></td><td>针对闭源 PS1 游戏《古惑狼 3：扭曲》的早期反编译，包含 splat 配置和符号表（需自备光盘）</td></tr>
<tr><td><a href="https://github.com/reynelfe/H-P-1-PIEDRA-FILOSOFAL-RECOMP"><img src="images/badged/Harry-Potter-PS1-recomp.webp" alt="Harry Potter PS1 recomp (Windows)" width="160"></a></td><td><a href="https://github.com/reynelfe/H-P-1-PIEDRA-FILOSOFAL-RECOMP"><b>Harry Potter PS1 recomp</b></a></td><td>将闭源 PS1 游戏《哈利·波特与魔法石》静态重编译成原生 PC 运行时，用于保存并用自己的正版副本游玩。</td></tr>
<tr><td></td><td><a href="https://github.com/RetroByteWorks/Mega-Man-8-decompilation"><b>Mega-Man-8-decompilation</b></a><br><sub>RetroByteWorks</sub></td><td>正在还原《洛克人 8》（PlayStation）的源代码，目标是让还原出的 C 代码编译后与原版机器码逐字节一致。</td></tr>
<tr><td></td><td><a href="https://github.com/fmil95/bbvirtual-decomp"><b>Beavis and Butt-Head: Virtual Stupidity decomp</b></a></td><td>把 PlayStation 1 冒险游戏《Beavis and Butt-Head: Virtual Stupidity》反编译成能匹配原版的源码。</td></tr>
</table>

</details>


#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/AndrewAltimit/legend-of-legaia-re"><img src="images/badged/AndrewAltimit-legend-of-legaia-re.webp" alt="AndrewAltimit/legend-of-legaia-re (Windows, Linux, macOS, Web / HTML5)" width="160"></a></td><td><a href="https://github.com/AndrewAltimit/legend-of-legaia-re"><b>legend-of-legaia-re</b></a><br><sub>AndrewAltimit</sub></td><td>用 Rust 从零重写 1999 年闭源 PS1 游戏《雷盖亚传说》（Legend of Legaia），基于 Ghidra 逆向出的格式和逻辑文档。需要自备光盘镜像。</td></tr>
<tr><td><a href="https://github.com/leoncon99/Spyro-Recomp-Trilogy"><img src="images/badged/icons/windows.webp" alt="leoncon99/Spyro-Recomp-Trilogy (Windows)"></a></td><td><a href="https://github.com/leoncon99/Spyro-Recomp-Trilogy"><b>Spyro-Recomp-Trilogy</b></a><br><sub>leoncon99</sub></td><td>把初代 PlayStation《小龙斯派罗》三部曲静态重编译成现代 PC 版</td></tr>
<tr><td><a href="https://github.com/noprompt/rood-boi"><img src="https://opengraph.githubassets.com/1/noprompt/rood-boi" width="160" alt="noprompt/rood-boi"></a></td><td><a href="https://github.com/noprompt/rood-boi"><b>rood-boi</b></a><br><sub>noprompt</sub></td><td>基于逐字节匹配的反编译，在 PC 上用现代 Vulkan 光追图形原生运行《放浪者》</td></tr>
<tr><td><a href="https://github.com/Cloudiny/orb-ps5-recomp"><img src="images/badged/Cloudiny-orb-ps5-recomp.webp" alt="Cloudiny/orb-ps5-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/Cloudiny/orb-ps5-recomp"><b>orb-ps5-recomp</b></a><br><sub>Cloudiny</sub></td><td>静态重编译项目，把闭源的 PS5 游戏转成原生 PC 移植。不含任何游戏文件、密钥或固件，需自行提供合法转储。</td></tr>
<tr><td></td><td><a href="https://github.com/Feerdus95/dw3-native-port"><b>dw3-native-port</b></a><br><sub>Feerdus95</sub></td><td>从反编译出发，把 PS1 的《数码宝贝世界3》做成原生 Windows 移植，游戏以真正的 PC 代码运行，需要你自己的光盘</td></tr>
<tr><td><a href="https://github.com/sal063/AC3-decomp"><img src="images/badged/sal063-AC3-decomp.webp" alt="sal063/AC3-decomp (Windows)" width="160"></a></td><td><a href="https://github.com/sal063/AC3-decomp"><b>AC3-decomp</b></a><br><sub>sal063</sub></td><td>用 C++ 和 Vulkan 从零重写的《皇牌空战 3：电圈》原生 Windows 版，可以更高分辨率玩原版光盘。</td></tr>
<tr><td><a href="https://github.com/Mabec-games/ISSDRecomp"><img src="images/badged/icons/windows.webp" alt="Mabec-games/ISSDRecomp (Windows)"></a></td><td><a href="https://github.com/Mabec-games/ISSDRecomp"><b>ISSDRecomp</b></a><br><sub>Mabec-games</sub></td><td>把闭源的 PS1 游戏《国际超级明星足球豪华版》通过静态重编译做成能在 PC 上原生运行的程序，支持宽屏和在线对战。需要自己的光盘。</td></tr>
<tr><td><a href="https://github.com/unbalanced69/ThrillKillRecomp"><img src="images/badged/icons/windows.webp" alt="unbalanced69/ThrillKillRecomp (Windows)"></a></td><td><a href="https://github.com/unbalanced69/ThrillKillRecomp"><b>ThrillKillRecomp</b></a><br><sub>unbalanced69</sub></td><td>从机器码把被取消的 PS1 游戏《Thrill Kill》重做成能在 Windows 上原生运行的程序</td></tr>
<tr><td></td><td><a href="https://github.com/Keyaku/OpenGroove"><b>OpenGroove</b></a><br><sub>Keyaku</sub></td><td>开源引擎，让你用自己的光盘在现代设备上玩 PS1 舞蹈游戏《Bust a Groove》</td></tr>
<tr><td><a href="https://github.com/ADHD-TISM/N2O-Nitrous-Oxide-Recomp"><img src="images/badged/icons/windows.webp" alt="ADHD-TISM/N2O-Nitrous-Oxide-Recomp (Windows)"></a></td><td><a href="https://github.com/ADHD-TISM/N2O-Nitrous-Oxide-Recomp"><b>N2O-Nitrous-Oxide-Recomp</b></a><br><sub>ADHD-TISM</sub></td><td>把老的PlayStation游戏《N2O: Nitrous Oxide》做成可以在电脑上直接运行的开源项目，不用模拟器。需要自己有游戏光盘。</td></tr>
<tr><td><a href="https://github.com/aitorcachero/breath4-recomp"><img src="images/badged/aitorcachero-breath4-recomp.webp" alt="aitorcachero/breath4-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/aitorcachero/breath4-recomp"><b>breath4-recomp</b></a><br><sub>aitorcachero</sub></td><td>把原版 PlayStation 1 的《最终幻想外传 龙之气息 IV》变成可以直接在电脑上跑的程序，不用模拟器。需要自备游戏盘。</td></tr>
<tr><td><a href="https://github.com/aoxzh/digimon-rumble-arena-recomp"><img src="images/badged/aoxzh-digimon-rumble-arena-recomp.webp" alt="aoxzh/digimon-rumble-arena-recomp (Windows, Linux, Android)" width="160"></a></td><td><a href="https://github.com/aoxzh/digimon-rumble-arena-recomp"><b>digimon-rumble-arena-recomp</b></a><br><sub>aoxzh</sub></td><td>把原版 PlayStation 的《数码宝贝格斗竞技场》（以及日版《数码宝贝驯兽师：战斗进化》）的代码静态重编译成可在 Windows、Linux 和 Android 上原生运行的游戏。不需要模拟器，自己提供光盘镜像即可。</td></tr>
<tr><td><a href="https://github.com/carlhako/puchicarat-recomp"><img src="images/badged/carlhako-puchicarat-recomp.webp" alt="carlhako/puchicarat-recomp (Linux)" width="160"></a></td><td><a href="https://github.com/carlhako/puchicarat-recomp"><b>puchicarat-recomp</b></a><br><sub>carlhako</sub></td><td>把闭源PSX益智游戏《Puchi Carat》通过静态重编译做成原生Linux版。包含MIPS转C重编译器和PSX硬件运行时。不含游戏数据。</td></tr>
</table>

#### 静态重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/castanhojfc/HogsOfWarRecomp"><img src="images/hogs-of-war-cover.jpg" width="160" alt="castanhojfc/HogsOfWarRecomp"></a></td><td><a href="https://github.com/castanhojfc/HogsOfWarRecomp"><b>HogsOfWarRecomp</b></a><br><sub>castanhojfc</sub></td><td>把经典 PS1 回合制策略游戏《猪猪大战》(Hogs of War) 通过静态重编译做成原生 PC 版，支持宽屏和更快加载</td></tr>
<tr><td><a href="https://github.com/BenGlut/RaymanRecomp"><img src="https://opengraph.githubassets.com/1/BenGlut/RaymanRecomp" width="160" alt="BenGlut/RaymanRecomp"></a></td><td><a href="https://github.com/BenGlut/RaymanRecomp"><b>RaymanRecomp</b></a><br><sub>BenGlut</sub></td><td>把原来闭源的 PS1 游戏《雷曼》通过静态重编译做成能在电脑上原生运行的版本。需要自备游戏盘。</td></tr>
<tr><td></td><td><a href="https://github.com/TerpToke/SmashingRecomp"><b>SmashingRecomp</b></a><br><sub>TerpToke</sub></td><td>把 PS1 上的闭源游戏《野生刺毛人：动物冒险》静态重编译成可在 Windows 上原生运行的程序</td></tr>
<tr><td><a href="https://github.com/BenGlut/Wipeout3Recomp"><img src="https://opengraph.githubassets.com/1/BenGlut/Wipeout3Recomp" width="160" alt="BenGlut/Wipeout3Recomp"></a></td><td><a href="https://github.com/BenGlut/Wipeout3Recomp"><b>Wipeout3Recomp</b></a><br><sub>BenGlut</sub></td><td>把闭源的 PlayStation 游戏《Wipeout 3 Special Edition》静态重编译成可在 Windows、macOS 和 Linux 上原生运行的程序。需要自己的光盘。</td></tr>
</table>

### PS2

#### 女神异闻录 3 FES

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/C-GBL/P3FES-Decompilation"><img src="images/badged/icons/windows.webp" alt="C-GBL/P3FES-Decompilation (Windows)"></a></td><td><a href="https://github.com/C-GBL/P3FES-Decompilation"><b>P3FES-Decompilation</b></a><br><sub>C-GBL</sub></td><td>把闭源的《女神异闻录3 FES》（PS2）通过静态重编译成 C++，做成能在 Windows 上原生运行的版本。需要自己带游戏。</td></tr>
<tr><td></td><td><a href="https://github.com/Megami-Decomps/p3fes-decomp"><b>p3fes-decomp</b></a><br><sub>Megami-Decomps</sub></td><td>《女神异闻录3 FES》PS2 版的匹配反编译，把游戏的 C 源码恢复到与零售版可执行文件一致。</td></tr>
</table>

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/ran-j/PS2Recomp"><img src="images/badged/ran-j-PS2Recomp.webp" alt="ran-j/PS2Recomp (Windows)" width="160"></a></td><td><a href="https://github.com/ran-j/PS2Recomp"><b>PS2Recomp</b></a><br><sub>ran-j</sub></td><td>把 PS2 游戏重编译成原生 PC 程序</td></tr>
<tr><td><a href="https://github.com/open-goal/jak-project"><img src="images/badged/open-goal-jak-project.webp" alt="open-goal/jak-project (Windows)" width="160"></a></td><td><a href="https://github.com/open-goal/jak-project"><b>jak-project</b></a><br><sub>open-goal</sub></td><td>在 PC 上原生运行杰克与达斯特（光盘自备）</td></tr>
<tr><td><a href="https://github.com/OpenRAC/OpenRAC"><img src="images/badged/OpenRAC-OpenRAC.webp" alt="OpenRAC/OpenRAC (Windows, Linux, macOS, Android)" width="160"></a></td><td><a href="https://github.com/OpenRAC/OpenRAC"><b>OpenRAC</b></a><br><sub>OpenRAC</sub></td><td>把 PS2 上的《瑞奇与叮当》系列从零反编译，做成能在电脑上原生运行的游戏</td></tr>
<tr><td><a href="https://github.com/batinium/gta-stories-recompiled"><img src="images/badged/icons/windows-android.webp" alt="batinium/gta-stories-recompiled (Windows, Android)"></a></td><td><a href="https://github.com/batinium/gta-stories-recompiled"><b>gta-stories-recompiled</b></a><br><sub>batinium</sub></td><td>把闭源的PS2游戏《GTA自由城故事》和《罪恶都市故事》静态重编译到PC和安卓，并把两个城市连成一个世界，还带模组加载器。需要自备光盘。</td></tr>
<tr><td></td><td><a href="https://github.com/gustavocanepa/gt4-decomp"><b>gt4-decomp</b></a><br><sub>gustavocanepa</sub></td><td>用 AI 辅助把 PS2《GT 赛车 4》的引擎做匹配反编译（不含游戏数据）</td></tr>
<tr><td><a href="https://github.com/Destinity13/TimeSplitters-2-Native-Recomp-Windows-Linux-SteamDeck"><img src="images/badged/Destinity13-TimeSplitters-2-Native-Recomp-Windows-Linux-SteamDeck.webp" alt="Destinity13/TimeSplitters-2-Native-Recomp-Windows-Linux-SteamDeck (Linux)" width="160"></a></td><td><a href="https://github.com/Destinity13/TimeSplitters-2-Native-Recomp-Windows-Linux-SteamDeck"><b>TimeSplitters-2-Native-Recomp-Windows-Linux-SteamDeck</b></a><br><sub>Destinity13</sub></td><td>把原版 PlayStation 2《时空分裂者2》变成能在 Linux 和 Steam Deck 上以 60 帧、真正宽屏运行的原生游戏，用你自己的光盘。</td></tr>
<tr><td><a href="https://github.com/OpenRAC/rac1-decomp"><img src="https://opengraph.githubassets.com/1/OpenRAC/rac1-decomp" width="160" alt="OpenRAC/rac1-decomp"></a></td><td><a href="https://github.com/OpenRAC/rac1-decomp"><b>rac1-decomp</b></a><br><sub>OpenRAC</sub></td><td>PS2原版《瑞奇与叮当》的匹配反编译：能逐字节重建原版可执行文件的C/C++源码。</td></tr>
<tr><td><a href="https://github.com/Yaz-Myst/ZOE-Recompiled"><img src="images/badged/Yaz-Myst-ZOE-Recompiled.webp" alt="Yaz-Myst/ZOE-Recompiled (Windows)" width="160"></a></td><td><a href="https://github.com/Yaz-Myst/ZOE-Recompiled"><b>ZOE-Recompiled</b></a><br><sub>Yaz-Myst</sub></td><td>把闭源的《终极地带》（PS2）通过静态重编译做成了能在 Windows 上原生跑的版本。需要自己带原版光盘。</td></tr>
<tr><td><a href="https://github.com/TheRealestNwah/sotc-decomp"><img src="images/sotc-decomp-card.png" width="160" alt="TheRealestNwah/sotc-decomp"></a></td><td><a href="https://github.com/TheRealestNwah/sotc-decomp"><b>sotc-decomp</b></a><br><sub>TheRealestNwah</sub></td><td>《旺达与巨像》（PS2）的匹配反编译项目，目标是还原原版游戏代码，最终做成原生 PC 移植。</td></tr>
<tr><td><a href="https://github.com/TheBozos/SoulCaliburIII_Recomp"><img src="images/sc3-recomp-og.png" width="160" alt="TheBozos/SoulCaliburIII_Recomp"></a></td><td><a href="https://github.com/TheBozos/SoulCaliburIII_Recomp"><b>SoulCaliburIII_Recomp</b></a><br><sub>TheBozos</sub></td><td>针对 PS2 游戏《灵魂能力 III》的静态重编译项目，提供配置和笔记，方便你在自己电脑上原生重建。不包含任何游戏数据。</td></tr>
<tr><td><a href="https://github.com/OpenRAC/rac2-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/a/a4/Ratchet_and_clank_gc_image.jpg" width="160" alt="OpenRAC/rac2-decomp"></a></td><td><a href="https://github.com/OpenRAC/rac2-decomp"><b>rac2-decomp</b></a><br><sub>OpenRAC</sub></td><td>针对闭源 PlayStation 2 游戏《Ratchet &amp; Clank: Going Commando》（USA v1.01）的字节级精确重建工具和匹配反编译研究。不含游戏资源。</td></tr>
<tr><td><a href="https://github.com/Trejomonster/SHSMRe"><img src="https://raw.githubusercontent.com/Trejomonster/SHSMRe/main/docs/images/cover.jpg" width="160" alt="SHSMRe: Silent Hill Shattered Memories"></a></td><td><a href="https://github.com/Trejomonster/SHSMRe"><b>SHSMRe: Silent Hill Shattered Memories</b></a></td><td>把 PS2 上的《寂静岭：破碎的记忆》原版代码静态重编译成原生 Windows 程序，支持高帧率和 DualSense。需要你自己的光盘。</td></tr>
<tr><td><a href="https://github.com/willzmkv/gta-vcs-recomp"><img src="images/badged/icons/windows.webp" alt="willzmkv/gta-vcs-recomp (Windows)"></a></td><td><a href="https://github.com/willzmkv/gta-vcs-recomp"><b>gta-vcs-recomp</b></a><br><sub>willzmkv</sub></td><td>《侠盗猎车手：罪恶城故事》（原PS2游戏）的增强版原生PC移植。在静态重编译基础上增加了更好的城市细节、模组支持和更好的启动器。需要自己的光盘。</td></tr>
<tr><td><a href="https://github.com/KushagraSingh78/MotorStormAEPS2Recomp"><img src="images/badged/KushagraSingh78-MotorStormAEPS2Recomp.webp" alt="KushagraSingh78/MotorStormAEPS2Recomp (Windows)" width="160"></a></td><td><a href="https://github.com/KushagraSingh78/MotorStormAEPS2Recomp"><b>MotorStormAEPS2Recomp</b></a><br><sub>KushagraSingh78</sub></td><td>把 PS2 版《摩托风暴：极地边缘》静态重编译成原生 Windows 程序，支持现代图形和更高帧率。</td></tr>
<tr><td><a href="https://github.com/TekRantGaming/cartoon-network-racing-recompiled"><img src="images/badged/TekRantGaming-cartoon-network-racing-recompiled.webp" alt="TekRantGaming/cartoon-network-racing-recompiled (Windows)" width="160"></a></td><td><a href="https://github.com/TekRantGaming/cartoon-network-racing-recompiled"><b>cartoon-network-racing-recompiled</b></a><br><sub>TekRantGaming</sub></td><td>把闭源的《卡通频道赛车》（PS2）通过静态重编译做成了 PC 原生版。支持宽屏和高帧率。需要自己带光盘。</td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+23)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/notmanrivera/ruleofrose-decomp"><img src="https://opengraph.githubassets.com/779bfabd064a0dc464d27619d8ce0d8e4c68f320bb51fab19cc0822b142ae3bd/notmanrivera/ruleofrose-decomp" width="160" alt="Rule of Rose PS2 decomp"></a></td><td><a href="https://github.com/notmanrivera/ruleofrose-decomp"><b>Rule of Rose PS2 decomp</b></a></td><td>把 PS2 恐怖游戏《Rule of Rose》几乎完整地逐字节反编译成 C++，用来做原生移植</td></tr>
<tr><td></td><td><a href="https://github.com/khasinski/final-fantasy-x-decomp"><b>final-fantasy-x-decomp</b></a><br><sub>khasinski</sub></td><td>《最终幻想10》（PS2，PAL 版）的逐字节匹配反编译项目</td></tr>
<tr><td><a href="https://github.com/OpenRAC/rac5-sm-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/4/44/Size_Matters.jpg" width="160" alt="OpenRAC/rac5-sm-decomp"></a></td><td><a href="https://github.com/OpenRAC/rac5-sm-decomp"><b>rac5-sm-decomp</b></a><br><sub>OpenRAC</sub></td><td>对 PS2 游戏《瑞奇与叮当：大小战争》进行匹配式反编译，目标是还原出能编译出原始二进制的可读 C 代码。</td></tr>
<tr><td><a href="https://github.com/TheWishin/Tekken4Recomp"><img src="images/badged/TheWishin-Tekken4Recomp.webp" alt="TheWishin/Tekken4Recomp (Windows)" width="160"></a></td><td><a href="https://github.com/TheWishin/Tekken4Recomp"><b>Tekken4Recomp</b></a><br><sub>TheWishin</sub></td><td>把原版 PlayStation 2 格斗游戏《铁拳 4》做成原生 Windows 版本，通过静态重编译实现，无需模拟器即可运行，并带有在线回滚网络代码。需要自己的光盘镜像。</td></tr>
<tr><td><a href="https://github.com/Megami-Decomps/smt3-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/7/7c/Shin_Megami_Tensei_Nocturne_NA_cover.png" width="160" alt="Megami-Decomps/smt3-decomp"></a></td><td><a href="https://github.com/Megami-Decomps/smt3-decomp"><b>smt3-decomp</b></a><br><sub>Megami-Decomps</sub></td><td>对 PS2 RPG《真·女神转生 III：夜曲》进行匹配式反编译，还原出接近原始的 C 代码。</td></tr>
<tr><td></td><td><a href="https://github.com/gustavocanepa/tt-decomp"><b>tt-decomp</b></a><br><sub>gustavocanepa</sub></td><td>PS2 摩托车竞速游戏《Tourist Trophy》的逐字节匹配反编译，重写的代码编译出来和原版完全一样。和 GT4 反编译是姐妹项目。自己准备光盘。</td></tr>
<tr><td><a href="https://github.com/WeAreTommyBruh/Legaia2-Decomp"><img src="https://raw.githubusercontent.com/WeAreTommyBruh/Legaia2-Decomp/main/logo.png" width="160" alt="WeAreTommyBruh/Legaia2-Decomp"></a></td><td><a href="https://github.com/WeAreTommyBruh/Legaia2-Decomp"><b>Legaia2-Decomp</b></a><br><sub>WeAreTommyBruh</sub></td><td>把闭源的 PlayStation 2 游戏《Legaia 2: Duel Saga》反编译成可读的 C 代码，目标是字节级一致地重建原版可执行文件。</td></tr>
<tr><td><a href="https://github.com/verdite-project/sta-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/0/01/Shadow_Tower_Abyss.jpg" width="160" alt="verdite-project/sta-decomp"></a></td><td><a href="https://github.com/verdite-project/sta-decomp"><b>sta-decomp</b></a><br><sub>verdite-project</sub></td><td>把闭源的 PS2 游戏《Shadow Tower Abyss》（FromSoftware，2003）做匹配反编译，覆盖部分能逐字节还原成原版 ROM。</td></tr>
<tr><td><a href="https://github.com/andrewnakas/thug-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/9/98/Tony_Hawk%27s_Underground_PlayStation2_box_art_cover.jpg" width="160" alt="andrewnakas/thug-decomp"></a></td><td><a href="https://github.com/andrewnakas/thug-decomp"><b>thug-decomp</b></a><br><sub>andrewnakas</sub></td><td>PlayStation 2游戏《托尼·霍克地下世界》的匹配反编译。把原始C++源码逐函数还原，编译后和零售版光盘字节完全一致。</td></tr>
<tr><td></td><td><a href="https://github.com/HUNK2/silent-hill-3-decomp"><b>silent-hill-3-decomp</b></a><br><sub>HUNK2</sub></td><td>把 PlayStation 2 恐怖游戏《寂静岭3》反编译成可读的 C 代码，编译后和原版二进制完全一致。</td></tr>
<tr><td><a href="https://github.com/zanettevini/ProtectorOfEarth-Recomp"><img src="images/badged/zanettevini-ProtectorOfEarth-Recomp.webp" alt="zanettevini/ProtectorOfEarth-Recomp (Windows)" width="160"></a></td><td><a href="https://github.com/zanettevini/ProtectorOfEarth-Recomp"><b>ProtectorOfEarth-Recomp</b></a><br><sub>zanettevini</sub></td><td>用静态重编译把闭源的 PS2 游戏《Ben 10：地球保卫者》做成能在 PC 上原生运行的程序。</td></tr>
<tr><td><a href="https://github.com/almost-drowned-rat/ZoneOfTheEnders-Recompiled"><img src="images/badged/almost-drowned-rat-ZoneOfTheEnders-Recompiled.webp" alt="almost-drowned-rat/ZoneOfTheEnders-Recompiled (Windows)" width="160"></a></td><td><a href="https://github.com/almost-drowned-rat/ZoneOfTheEnders-Recompiled"><b>ZoneOfTheEnders-Recompiled</b></a><br><sub>almost-drowned-rat</sub></td><td>把 PS2 游戏《终极地带》（Zone of the Enders）静态重编译成带 Vulkan 图形的原生电脑程序。第一次运行时会处理你自己的光盘。</td></tr>
<tr><td><a href="https://github.com/no-thanks-bro/resident-evil-4-decomp"><img src="https://repository-images.githubusercontent.com/1507714297/655ad51d-795d-4860-8383-8d1f60daf6f9" width="160" alt="no-thanks-bro/resident-evil-4-decomp"></a></td><td><a href="https://github.com/no-thanks-bro/resident-evil-4-decomp"><b>resident-evil-4-decomp</b></a><br><sub>no-thanks-bro</sub></td><td>把闭源 PS2 游戏《生化危机4》（美版）完整地逐字节反编译成 C++，重新编译后主程序和所有代码模块与原版完全一致。</td></tr>
<tr><td><a href="https://github.com/Megami-Decomps/raidou-decomp"><img src="https://opengraph.githubassets.com/1/Megami-Decomps/raidou-decomp" width="160" alt="Megami-Decomps/raidou-decomp"></a></td><td><a href="https://github.com/Megami-Decomps/raidou-decomp"><b>raidou-decomp</b></a><br><sub>Megami-Decomps</sub></td><td>把《真·女神转生 恶魔召唤师 晓月》1和2（PS2）的闭源代码从零还原成能编译出一模一样原版程序的 C 代码。</td></tr>
<tr><td></td><td><a href="https://github.com/MoAttic/TimeSplittersDecomp"><b>TimeSplittersDecomp</b></a><br><sub>MoAttic</sub></td><td>把闭源的《时空分裂者》（PlayStation 2，2000）匹配反编译成可读的 C。</td></tr>
<tr><td><a href="https://github.com/gekoii/grandia_xtreme"><img src="images/badged/gekoii-grandia_xtreme.webp" alt="gekoii/grandia_xtreme (Windows)" width="160"></a></td><td><a href="https://github.com/gekoii/grandia_xtreme"><b>grandia_xtreme</b></a><br><sub>gekoii</sub></td><td>从零反编译了闭源的 PS2 游戏《格兰蒂亚 极限》，大部分代码还原成 C，还能在 Windows 上原生运行。自己准备光盘。</td></tr>
<tr><td><a href="https://github.com/ApisitKhorchitklang/fatal-frame-2-decomp"><img src="https://opengraph.githubassets.com/1/ApisitKhorchitklang/fatal-frame-2-decomp" width="160" alt="Fatal Frame II decomp"></a></td><td><a href="https://github.com/ApisitKhorchitklang/fatal-frame-2-decomp"><b>Fatal Frame II decomp</b></a></td><td>《零～红蝶～》（PS2）的匹配反编译，将原闭源游戏可执行文件还原成能逐字节重建的可读 C 代码。</td></tr>
<tr><td></td><td><a href="https://github.com/ObeseCatLord/Galaxy-Angel-II-Decompilation"><b>Galaxy-Angel-II-Decompilation</b></a><br><sub>ObeseCatLord</sub></td><td>把《银河天使II》PS2 三部曲按函数逐个反编译成原生 C++，目标是做出 PC 移植版。</td></tr>
<tr><td></td><td><a href="https://github.com/ManoloEightBits/timesplitters-fp-ps2-decomp"><b>timesplitters-fp-ps2-decomp</b></a><br><sub>ManoloEightBits</sub></td><td>时光危机：未来完美（PS2）的早期匹配反编译项目，目标是用干净 C/C++ 重建出与原版完全一致的可执行文件。</td></tr>
<tr><td><a href="https://github.com/lemiur/xgiii-europe-decomp"><img src="https://opengraph.githubassets.com/1/lemiur/xgiii-europe-decomp" width="160" alt="lemiur/xgiii-europe-decomp"></a></td><td><a href="https://github.com/lemiur/xgiii-europe-decomp"><b>xgiii-europe-decomp</b></a><br><sub>lemiur</sub></td><td>把闭源的 PS2 游戏《XGIII：极限摩托》（欧版）反编译成匹配的源码。</td></tr>
<tr><td><a href="https://github.com/ManoloEightBits/whirl-tour-ps2-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/a/ad/Whirl_Tour.jpg" width="160" alt="ManoloEightBits/whirl-tour-ps2-decomp"></a></td><td><a href="https://github.com/ManoloEightBits/whirl-tour-ps2-decomp"><b>whirl-tour-ps2-decomp</b></a><br><sub>ManoloEightBits</sub></td><td>把 PS2 游戏《Whirl Tour》的二进制从零还原成可读 C++ 源码的早期爱好者项目。需要自备游戏盘，仓库里没有游戏文件。</td></tr>
<tr><td></td><td><a href="https://github.com/klNuno/pk-decomp"><b>pk-decomp</b></a><br><sub>klNuno</sub></td><td>把迪士尼的《PK：暗影之外》（PS2，2002）逐字节还原成可编译的 C 和 C++ 源码的匹配反编译项目。</td></tr>
<tr><td></td><td><a href="https://github.com/Aftonstjarna/armored-core-2-decomp"><b>Armored Core 2 decomp</b></a></td><td>把 PlayStation 2 机甲游戏《装甲核心 2》（美版）反编译成能匹配原版的 C 源码。</td></tr>
</table>

</details>


#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/gothamor/gta-vcs-recomp"><img src="images/badged/gothamor-gta-vcs-recomp.webp" alt="gothamor/gta-vcs-recomp (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/gothamor/gta-vcs-recomp"><b>gta-vcs-recomp</b></a><br><sub>gothamor</sub></td><td>把原版 PS2 游戏《GTA：罪恶都市传奇》的可执行文件重编译成原生 Windows 和 Linux 程序。需要自己提供光盘镜像。</td></tr>
<tr><td><a href="https://github.com/skuza-oss/downhill-revived"><img src="images/badged/icons/windows-linux.webp" alt="skuza-oss/downhill-revived (Windows, Linux)"></a></td><td><a href="https://github.com/skuza-oss/downhill-revived"><b>downhill-revived</b></a><br><sub>skuza-oss</sub></td><td>把 PS2 的《滑板登山》用匹配反编译做成能在电脑上原生玩的游戏</td></tr>
<tr><td><a href="https://github.com/AsobiCodes/rac-rs"><img src="images/badged/AsobiCodes-rac-rs.webp" alt="AsobiCodes/rac-rs (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/AsobiCodes/rac-rs"><b>rac-rs</b></a><br><sub>AsobiCodes</sub></td><td>把 2002 年的 PS2 游戏《Ratchet &amp; Clank》（拉切特与克拉克）静态重编译成原生 PC 程序，无需模拟器即可运行。需要自己的光盘。</td></tr>
<tr><td><a href="https://github.com/ptfpinho23/rule-of-rose-recomp"><img src="images/badged/ptfpinho23-rule-of-rose-recomp.webp" alt="ptfpinho23/rule-of-rose-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/ptfpinho23/rule-of-rose-recomp"><b>rule-of-rose-recomp</b></a><br><sub>ptfpinho23</sub></td><td>把 PS2 邪典生存恐怖游戏《蔷薇守则》的原始二进制静态重编译成原生 PC 版的免费开源项目。</td></tr>
<tr><td><a href="https://github.com/thiagordsfx/urban-reign-recomp"><img src="images/badged/thiagordsfx-urban-reign-recomp.webp" alt="thiagordsfx/urban-reign-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/thiagordsfx/urban-reign-recomp"><b>urban-reign-recomp</b></a><br><sub>thiagordsfx</sub></td><td>把 PS2 格斗游戏《都市统治》通过静态重编译做成原生 PC 移植版，支持 60 帧、高分辨率和 HD 贴图。</td></tr>
<tr><td><a href="https://github.com/TheBozos/VP2S_Recomp"><img src="images/badged/TheBozos-VP2S_Recomp.webp" alt="TheBozos/VP2S_Recomp (Windows)" width="160"></a></td><td><a href="https://github.com/TheBozos/VP2S_Recomp"><b>VP2S_Recomp</b></a><br><sub>TheBozos</sub></td><td>把闭源的 PlayStation 2 游戏《女神侧写 2：希尔梅莉娅》通过静态重编译做成原生 PC 移植。需要自己的光盘，仓库不含游戏文件。</td></tr>
<tr><td><a href="https://github.com/almost-drowned-rat/God-of-War-2-Recompiled"><img src="images/badged/icons/windows.webp" alt="God of War II Recompiled (Windows)"></a></td><td><a href="https://github.com/almost-drowned-rat/God-of-War-2-Recompiled"><b>God of War II Recompiled</b></a></td><td>把原版战神2的PS2光盘变成一个不用模拟器就能在电脑上玩的原生游戏</td></tr>
<tr><td><a href="https://github.com/Mikompilation/ReiPan"><img src="images/badged/Mikompilation-ReiPan.webp" alt="Mikompilation/ReiPan (Windows)" width="160"></a></td><td><a href="https://github.com/Mikompilation/ReiPan"><b>ReiPan</b></a><br><sub>Mikompilation</sub></td><td>用 AI 辅助从零重写的《零：红蝶》（PS2，欧美名 Fatal Frame III）电脑移植版。需要自己的欧版光盘。</td></tr>
<tr><td><a href="https://github.com/Mikompilation/MioPan"><img src="images/badged/Mikompilation-MioPan.webp" alt="Mikompilation/MioPan (Windows)" width="160"></a></td><td><a href="https://github.com/Mikompilation/MioPan"><b>MioPan</b></a><br><sub>Mikompilation</sub></td><td>正在进行的《零：红蝶》（PS2）原生电脑移植，用 AI 辅助从原型逐函数重建代码。需要自己的欧版光盘。</td></tr>
<tr><td></td><td><a href="https://github.com/DabDavis/eqoa-rust-client-vanilla"><b>eqoa-rust-client-vanilla</b></a><br><sub>DabDavis</sub></td><td>用 Rust 从零重写的闭源 PS2 游戏《无尽的任务：在线冒险：前线》原生客户端，基于其匹配反编译（不含游戏数据）</td></tr>
<tr><td><a href="https://github.com/TheBozos/ChampionsOfNorrath_Recomp"><img src="images/badged/TheBozos-ChampionsOfNorrath_Recomp.webp" alt="TheBozos/ChampionsOfNorrath_Recomp (Windows)" width="160"></a></td><td><a href="https://github.com/TheBozos/ChampionsOfNorrath_Recomp"><b>ChampionsOfNorrath_Recomp</b></a><br><sub>TheBozos</sub></td><td>把 PS2 动作 RPG《诺拉斯的勇士》静态重编译成可在 PC 上原生运行的代码（需要自备光盘）。</td></tr>
<tr><td><a href="https://github.com/Renzo-MGRR/Tenkaichi3Decomp"><img src="images/badged/Renzo-MGRR-Tenkaichi3Decomp.webp" alt="Renzo-MGRR/Tenkaichi3Decomp (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/Renzo-MGRR/Tenkaichi3Decomp"><b>Tenkaichi3Decomp</b></a><br><sub>Renzo-MGRR</sub></td><td>基于已有的反编译成果，把闭源的《龙珠 Z 武道会 3》移植到了 PS3。</td></tr>
<tr><td><a href="https://github.com/dea7hsmiless/Sakura-Wars-So-Long-My-Love-Rebloom"><img src="images/badged/dea7hsmiless-Sakura-Wars-So-Long-My-Love-Rebloom.webp" alt="dea7hsmiless/Sakura-Wars-So-Long-My-Love-Rebloom (Windows, Linux, Android, iOS)" width="160"></a></td><td><a href="https://github.com/dea7hsmiless/Sakura-Wars-So-Long-My-Love-Rebloom"><b>Sakura-Wars-So-Long-My-Love-Rebloom</b></a><br><sub>dea7hsmiless</sub></td><td>把闭源的 PS2 版《樱花大战：再见吾爱》静态重编译成可以在 Windows、Linux、Android 和 iOS 上原生运行的程序。</td></tr>
<tr><td><a href="https://github.com/TheBozos/YuGiOh_The_Duelists_Of_The_Roses_Recomp"><img src="images/badged/TheBozos-YuGiOh_The_Duelists_Of_The_Roses_Recomp.webp" alt="TheBozos/YuGiOh_The_Duelists_Of_The_Roses_Recomp (Windows)" width="160"></a></td><td><a href="https://github.com/TheBozos/YuGiOh_The_Duelists_Of_The_Roses_Recomp"><b>YuGiOh_The_Duelists_Of_The_Roses_Recomp</b></a><br><sub>TheBozos</sub></td><td>把闭源的 PlayStation 2 游戏《游戏王：决斗者传说》通过静态重编译，变成可以在 Windows 上原生运行的程序。</td></tr>
<tr><td><a href="https://github.com/ADHD-TISM/Dave-Mirra-2-Recomp"><img src="images/badged/ADHD-TISM-Dave-Mirra-2-Recomp.webp" alt="ADHD-TISM/Dave-Mirra-2-Recomp (Windows)" width="160"></a></td><td><a href="https://github.com/ADHD-TISM/Dave-Mirra-2-Recomp"><b>Dave-Mirra-2-Recomp</b></a><br><sub>ADHD-TISM</sub></td><td>用静态重编译把闭源的 PS2 版《戴夫·米拉自由式 BMX 2》变成可以在 Windows 上原生运行的程序（需自备光盘）。</td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+4)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/Ptraaah/godhand-recompiled-android"><img src="images/badged/Ptraaah-godhand-recompiled-android.webp" alt="Ptraaah/godhand-recompiled-android (Android)" width="160"></a></td><td><a href="https://github.com/Ptraaah/godhand-recompiled-android"><b>godhand-recompiled-android</b></a><br><sub>Ptraaah</sub></td><td>把 PS2 格斗游戏《神之手》静态重编译，使其能在 Android 手机上原生运行的免费项目（需要自备游戏拷贝）。</td></tr>
<tr><td><a href="https://github.com/Wifly413/ape-escape-3-recomp"><img src="images/badged/Wifly413-ape-escape-3-recomp.webp" alt="Wifly413/ape-escape-3-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/Wifly413/ape-escape-3-recomp"><b>ape-escape-3-recomp</b></a><br><sub>Wifly413</sub></td><td>把闭源PS2游戏《猿人逃出3》（PAL版）通过静态重编译做成原生PC启动器。无需模拟器，需自备光盘镜像。</td></tr>
<tr><td><a href="https://github.com/Krilliac/OmegaStrain-Reimplementation"><img src="https://upload.wikimedia.org/wikipedia/en/9/9d/Syphon_Filter_The_Omega_Strain.jpg" width="160" alt="Krilliac/OmegaStrain-Reimplementation"></a></td><td><a href="https://github.com/Krilliac/OmegaStrain-Reimplementation"><b>OmegaStrain-Reimplementation</b></a><br><sub>Krilliac</sub></td><td>从零重写《虹吸战士：欧米茄行动》（PS2）的纯原生兼容研究项目。以 PCSX2 作为行为参考，需要自备正版游戏数据。不包含任何原版代码或资源。</td></tr>
<tr><td><a href="https://github.com/DannyGT97/BT2-DX-Recomp"><img src="https://raw.githubusercontent.com/DannyGT97/BT2-DX-Recomp/master/assets/BT2%20Recomp%20Banner.png" width="160" alt="DannyGT97/BT2-DX-Recomp"></a></td><td><a href="https://github.com/DannyGT97/BT2-DX-Recomp"><b>BT2-DX-Recomp</b></a><br><sub>DannyGT97</sub></td><td>把现有的《龙珠 Z 武道会 2》原生重编译端口适配到修改版 DX V1.04 光盘。</td></tr>
</table>

</details>


#### 静态重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/batinium/gta-sa-ps2-recompiled"><img src="https://raw.githubusercontent.com/batinium/gta-sa-ps2-recompiled/main/docs/images/cover.jpg" width="160" alt="batinium/gta-sa-ps2-recompiled"></a></td><td><a href="https://github.com/batinium/gta-sa-ps2-recompiled"><b>gta-sa-ps2-recompiled</b></a><br><sub>batinium</sub></td><td>把闭源的《侠盗猎车手：圣安地列斯》PS2 版重编译成原生 Windows/Mac/Linux 程序。需要自备光盘，不含游戏文件。</td></tr>
<tr><td></td><td><a href="https://github.com/Squall1904/ffx-recomp"><b>FFX Recomp</b></a></td><td>把 PS2 欧版/国际版《最终幻想 X》静态重编译成可在电脑上原生运行的程序，需要自己提供游戏光盘镜像，仓库不含任何游戏数据。</td></tr>
<tr><td><a href="https://github.com/awakening-of-mono/awakening-of-mono"><img src="https://opengraph.githubassets.com/1/awakening-of-mono/awakening-of-mono" width="160" alt="awakening-of-mono/awakening-of-mono"></a></td><td><a href="https://github.com/awakening-of-mono/awakening-of-mono"><b>awakening-of-mono</b></a><br><sub>awakening-of-mono</sub></td><td>把 PS2 经典《旺达与巨像》从零做成可在 Windows、Linux 和安卓上玩的免费开源版（需要自备光盘）</td></tr>
<tr><td></td><td><a href="https://github.com/jyjubileu/PS2Native-Maximo-Recomp"><b>Maximo vs. Army of Zin Recomp</b></a></td><td>研究项目：把 PS2 动作游戏《Maximo vs. Army of Zin》做成原生重编译版本。需要自备游戏。</td></tr>
<tr><td></td><td><a href="https://github.com/PotatoRecomp/HCTP-PS2Recomp"><b>HCTP-PS2Recomp</b></a><br><sub>PotatoRecomp</sub></td><td>把老 PS2 摔跤游戏《WWE SmackDown! Here Comes the Pain》变成能在现代电脑和安卓手机上原生运行的程序，自己提供游戏光盘即可。</td></tr>
<tr><td></td><td><a href="https://github.com/BigDaddyJRich/hctp-recomp"><b>hctp-recomp</b></a><br><sub>BigDaddyJRich</sub></td><td>另一个社区项目：把经典 PS2 摔跤游戏《WWE SmackDown! Here Comes the Pain》用静态重编译变成能在 Windows 上原生运行的程序，自己提供光盘。</td></tr>
<tr><td><a href="https://github.com/PotatoRecomp/UltramanNexus-PS2Recomp"><img src="images/ultraman-nexus-ps2recomp.png" width="160" alt="PotatoRecomp/UltramanNexus-PS2Recomp"></a></td><td><a href="https://github.com/PotatoRecomp/UltramanNexus-PS2Recomp"><b>UltramanNexus-PS2Recomp</b></a><br><sub>PotatoRecomp</sub></td><td>用静态重编译把闭源的 PS2 游戏《奥特曼 Nexus》做成能在电脑和安卓上原生运行的版本。需要自己提供游戏文件。</td></tr>
<tr><td></td><td><a href="https://github.com/ChunMargin/ac5recomp-android"><b>ac5recomp-android</b></a><br><sub>ChunMargin</sub></td><td>《皇牌空战5》静态重编译的非官方安卓移植版，用 JIT 和 Vulkan 在手机上原生运行这款 PS2 游戏</td></tr>
<tr><td><a href="https://github.com/PotatoRecomp/MotoGP08-PS2Recomp"><img src="images/motogp08-ps2recomp.png" width="160" alt="PotatoRecomp/MotoGP08-PS2Recomp"></a></td><td><a href="https://github.com/PotatoRecomp/MotoGP08-PS2Recomp"><b>MotoGP08-PS2Recomp</b></a><br><sub>PotatoRecomp</sub></td><td>用静态重编译把闭源的 PS2 游戏《MotoGP 08》做成能在安卓和电脑上原生运行的版本。需要自己提供游戏文件。</td></tr>
<tr><td></td><td><a href="https://github.com/gotolouco/ChronoVan"><b>ChronoVan (Sly Cooper: Thieves in Time)</b></a></td><td>把 PS Vita 版《神偷奶爸：时光之盗》静态重编译成原生 Windows 程序，不靠模拟器运行，需要自己提供游戏文件。</td></tr>
<tr><td></td><td><a href="https://github.com/kuzituri/kaido3-recomp"><b>kaido3-recomp</b></a><br><sub>kuzituri</sub></td><td>把街机赛车游戏 KAIDO（东京极限赛：漂移2）从零重写成原生 PC 程序，读取你自己的光盘数据。</td></tr>
</table>

### PSP

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td></td><td><a href="https://github.com/KurigohantoKamehameha/ccc-decomp"><b>ccc-decomp</b></a><br><sub>KurigohantoKamehameha</sub></td><td>把 PSP 游戏《Fate/Extra CCC》的闭源代码逐字节还原成能重新编译出一模一样可执行文件的 C/C++。</td></tr>
<tr><td></td><td><a href="https://github.com/IIIzaninIII/ctw-psp-decomp"><b>GTA: Chinatown Wars (PSP) decomp</b></a></td><td>把 PSP 版《侠盗猎车手：唐人街战争》的机器码反编译成可读的 C 代码，编译后能和原版游戏文件逐字节一致。</td></tr>
</table>

#### 静态重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/PotatoRecomp/Attack-on-Titan-Recomp"><img src="images/attack-on-titan-recomp.png" width="160" alt="PotatoRecomp/Attack-on-Titan-Recomp"></a></td><td><a href="https://github.com/PotatoRecomp/Attack-on-Titan-Recomp"><b>Attack-on-Titan-Recomp</b></a><br><sub>PotatoRecomp</sub></td><td>用静态重编译把闭源的 PS Vita 游戏《进击的巨人》做成能在安卓上原生运行的版本。需要自己提供游戏文件。</td></tr>
<tr><td></td><td><a href="https://github.com/giogosgame8/AnyPSP"><b>AnyPSP</b></a><br><sub>giogosgame8</sub></td><td>把解密后的 PSP 游戏可执行文件静态重编译成原生 Windows/Linux 程序，不用完整模拟器。</td></tr>
</table>

### Xbox / Xbox 360

#### 侠盗猎车手 VI

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/pixl27/ProjectReCity"><img src="images/badged/icons/windows.webp" alt="ProjectReCity (Windows)"></a></td><td><a href="https://github.com/pixl27/ProjectReCity"><b>ProjectReCity</b></a></td><td>把闭源的 Xbox Series 版《侠盗猎车手 VI》静态重编译成原生 Windows 程序的项目。</td></tr>
<tr><td><a href="https://github.com/ItsNotRexed/Leonida"><img src="https://opengraph.githubassets.com/e2ed14ff168386c7a825b3a6ca154fb10eace2f651af9d75b51c6f326f5a9646/ItsNotRexed/Leonida" width="160" alt="ItsNotRexed/Leonida"></a></td><td><a href="https://github.com/ItsNotRexed/Leonida"><b>Leonida</b></a><br><sub>ItsNotRexed</sub></td><td>早期静态重编译项目，目标是用你自己的 Xbox Series 版《侠盗猎车手 VI》在 Windows 上原生运行。游戏代码直接执行，主机系统软件被重新实现，GPU 着色器被翻译成 Vulkan 用。</td></tr>
</table>

#### 午夜俱乐部：洛杉矶

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/RenanQueiroz/mcla-recomp"><img src="images/badged/RenanQueiroz-mcla-recomp.webp" alt="RenanQueiroz/mcla-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/RenanQueiroz/mcla-recomp"><b>mcla-recomp</b></a><br><sub>RenanQueiroz</sub></td><td>通过静态重编译，把 Xbox 360 上的《午夜俱乐部：洛杉矶》完整版变成可以在电脑（和 PS5）上直接运行的原生程序。用自己的光盘镜像来构建。</td></tr>
<tr><td><a href="https://github.com/holdmysocks/mcla-recomp"><img src="images/badged/Midnight-Club-Los-Angeles-Recomp.webp" alt="Midnight Club: Los Angeles Recomp (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/holdmysocks/mcla-recomp"><b>Midnight Club: Los Angeles Recomp</b></a></td><td>把 Xbox 360 上的经典赛车游戏《午夜俱乐部：洛杉矶》通过静态重编译做成可以在 Windows、Linux 和 PS5 上原生运行的版本，不用模拟器就能玩。</td></tr>
</table>

#### 幽灵行动2

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/PepperBelly01/GR2-XBERecomp"><img src="images/badged/Ghost-Recon-2-XBE-Recomp.webp" alt="Ghost Recon 2 XBE Recomp (Windows)" width="160"></a></td><td><a href="https://github.com/PepperBelly01/GR2-XBERecomp"><b>Ghost Recon 2 XBE Recomp</b></a></td><td>用 Xbox XBE 静态重编译工具做的《幽灵行动2》（原版 Xbox）非官方原生 PC 移植。需自备游戏。</td></tr>
<tr><td><a href="https://github.com/ElKev118/ghostrecon2-recomp"><img src="images/badged/ElKev118-ghostrecon2-recomp.webp" alt="ElKev118/ghostrecon2-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/ElKev118/ghostrecon2-recomp"><b>ghostrecon2-recomp</b></a><br><sub>ElKev118</sub></td><td>通过静态重编译把原闭源Xbox游戏《幽灵行动2》做成原生Windows版，用现代Vulkan渲染器运行。</td></tr>
</table>

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/hedge-dev/XenonRecomp"><img src="https://opengraph.githubassets.com/1/hedge-dev/XenonRecomp" width="160" alt="hedge-dev/XenonRecomp"></a></td><td><a href="https://github.com/hedge-dev/XenonRecomp"><b>XenonRecomp</b></a><br><sub>hedge-dev</sub></td><td>把 Xbox 360 游戏重编译为原生 C++</td></tr>
<tr><td><a href="https://github.com/FoxWorkshop/ShadowRecomp"><img src="images/badged/FoxWorkshop-ShadowRecomp.webp" alt="FoxWorkshop/ShadowRecomp (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/FoxWorkshop/ShadowRecomp"><b>ShadowRecomp</b></a><br><sub>FoxWorkshop</sub></td><td>把 2005 年 Xbox 版《索尼克：暗影刺猬》的代码静态重编译成可在现代 Windows/Linux 上原生运行的 PC 移植版。需要自己提供游戏文件。</td></tr>
<tr><td><a href="https://github.com/kirklandsig/halo2-decompiled"><img src="https://upload.wikimedia.org/wikipedia/en/9/92/Halo2-cover.png" width="160" alt="kirklandsig/halo2-decompiled"></a></td><td><a href="https://github.com/kirklandsig/halo2-decompiled"><b>halo2-decompiled</b></a><br><sub>kirklandsig</sub></td><td>把闭源的原版 Xbox《光环2》逆向还原成可读的 C/C++ 源码，编译后和零售版可执行文件逐字节一致。</td></tr>
<tr><td><a href="https://github.com/VinceIP/fci-recomp"><img src="images/badged/icons/windows.webp" alt="Far Cry Instincts / Evolution recomp (Windows)"></a></td><td><a href="https://github.com/VinceIP/fci-recomp"><b>Far Cry Instincts / Evolution recomp</b></a></td><td>把原版 Xbox 的《孤岛惊魂：本能》系列游戏通过静态重编译做成原生 Windows 程序，支持更好的画质和多人联机。</td></tr>
<tr><td><a href="https://github.com/phobos665/split2-recomp"><img src="images/badged/phobos665-split2-recomp.webp" alt="phobos665/split2-recomp (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/phobos665/split2-recomp"><b>split2-recomp</b></a><br><sub>phobos665</sub></td><td>把原版 Xbox《时空分裂者2》重新编译成可在 Windows、Mac 和 Linux 上运行的原生程序，用你自己的光盘构建。</td></tr>
<tr><td><a href="https://github.com/OpenCommunityEdition/halo2"><img src="https://opengraph.githubassets.com/1/OpenCommunityEdition/halo2" width="160" alt="OpenCommunityEdition/halo2"></a></td><td><a href="https://github.com/OpenCommunityEdition/halo2"><b>halo2</b></a><br><sub>OpenCommunityEdition</sub></td><td>把原版 Xbox 和 Windows 版《光环2》（包括工具）反编译成能编译回完全一样代码的源码</td></tr>
<tr><td><a href="https://github.com/yassinsolim/aw-recomp"><img src="images/badged/aw-recomp.webp" alt="aw-recomp (Android)" width="160"></a></td><td><a href="https://github.com/yassinsolim/aw-recomp"><b>aw-recomp</b></a></td><td>用静态重编译把闭源的 Xbox 360 版使命召唤：高级战争做成能在 Android 上原生运行的版本。</td></tr>
<tr><td><a href="https://github.com/almost-drowned-rat/THPS2X-Recompiled"><img src="images/badged/almost-drowned-rat-THPS2X-Recompiled.webp" alt="almost-drowned-rat/THPS2X-Recompiled (Windows)" width="160"></a></td><td><a href="https://github.com/almost-drowned-rat/THPS2X-Recompiled"><b>THPS2X-Recompiled</b></a><br><sub>almost-drowned-rat</sub></td><td>把原版 Xbox 上的《托尼·霍克职业滑板 2X》静态重编译成带 Vulkan 渲染的原生 Windows 程序。需要自己提供游戏文件。</td></tr>
<tr><td><a href="https://github.com/cdetv/conker-live-recompiled"><img src="images/badged/cdetv-conker-live-recompiled.webp" alt="cdetv/conker-live-recompiled (Windows)" width="160"></a></td><td><a href="https://github.com/cdetv/conker-live-recompiled"><b>conker-live-recompiled</b></a><br><sub>cdetv</sub></td><td>把闭源的《康克：复活》（原版 Xbox）通过静态重编译做成了能在 Windows 上原生运行的版本。</td></tr>
<tr><td><a href="https://github.com/comoria08/defjam_recomp"><img src="images/badged/comoria08-defjam_recomp.webp" alt="comoria08/defjam_recomp (Windows)" width="160"></a></td><td><a href="https://github.com/comoria08/defjam_recomp"><b>defjam_recomp</b></a><br><sub>comoria08</sub></td><td>通过静态重编译，把初代 Xbox 上的《Def Jam：纽约之战》变成可以在 Windows 上直接运行的原生程序。用自己的光盘来构建。</td></tr>
<tr><td><a href="https://github.com/almost-drowned-rat/Orta-Recompiled"><img src="images/badged/almost-drowned-rat-Orta-Recompiled.webp" alt="almost-drowned-rat/Orta-Recompiled (Windows)" width="160"></a></td><td><a href="https://github.com/almost-drowned-rat/Orta-Recompiled"><b>Orta-Recompiled</b></a><br><sub>almost-drowned-rat</sub></td><td>把原版 Xbox 游戏《Panzer Dragoon Orta》（铁甲飞龙中代）重编译成能在电脑上原生运行的程序，不需要模拟器。你需要自己提供游戏光盘或文件。</td></tr>
<tr><td></td><td><a href="https://github.com/2Jet2Set/Jet2Decomp"><b>Jet2Decomp</b></a><br><sub>2Jet2Set</sub></td><td>把《喷射组合未来》完整反编译回源码，可以重新编译出和原版 Xbox 完全一致的文件。</td></tr>
<tr><td><a href="https://github.com/Tacitts/Peggle2Recomp"><img src="images/badged/Peggle2Recomp.webp" alt="Peggle2Recomp (Windows)" width="160"></a></td><td><a href="https://github.com/Tacitts/Peggle2Recomp"><b>Peggle2Recomp</b></a></td><td>把闭源的 Xbox 360 版 Peggle 2 通过静态重编译做成能在 Windows 上原生运行的程序。</td></tr>
<tr><td><a href="https://github.com/AsukaNeo/titanium-legion"><img src="https://opengraph.githubassets.com/1/AsukaNeo/titanium-legion" width="160" alt="Titanium Legion: Steel Battalion"></a></td><td><a href="https://github.com/AsukaNeo/titanium-legion"><b>Titanium Legion: Steel Battalion</b></a></td><td>把原版 Xbox 上的《钢铁之魂》静态重编译成原生 Windows 程序，用普通手柄代替巨大专用控制器来玩。需要你自己的游戏副本。</td></tr>
<tr><td><a href="https://github.com/jkoehler11/stargate-alliance-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/a/a7/StargateSG1TheAlliance_Logo.png" width="160" alt="jkoehler11/stargate-alliance-decomp"></a></td><td><a href="https://github.com/jkoehler11/stargate-alliance-decomp"><b>stargate-alliance-decomp</b></a><br><sub>jkoehler11</sub></td><td>反编译闭源的 2005 年 Xbox 原型游戏《星际之门 SG-1：联盟》，包含 UnrealScript、原生符号映射和可启动重建。不含游戏数据。</td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+8)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td></td><td><a href="https://github.com/Pallypots/Project-Soul-Robber"><b>Project-Soul-Robber</b></a><br><sub>Pallypots</sub></td><td>《圣诞夜惊魂：奥吉的复仇》（Xbox 2005）的源代码重构与反编译项目</td></tr>
<tr><td></td><td><a href="https://github.com/summers-aaron/halo-3-xbox-360"><b>halo-3-xbox-360</b></a><br><sub>summers-aaron</sub></td><td>把 Xbox 360 上的《光环3》完全反编译成和原版字节完全一致的 C 代码。</td></tr>
<tr><td><a href="https://github.com/owmyback/backbreaker-recomp"><img src="images/badged/owmyback-backbreaker-recomp.webp" alt="owmyback/backbreaker-recomp (Linux)" width="160"></a></td><td><a href="https://github.com/owmyback/backbreaker-recomp"><b>backbreaker-recomp</b></a><br><sub>owmyback</sub></td><td>用XenonRecomp把闭源Xbox 360游戏《Backbreaker》静态重编译成原生Linux程序。需要自备游戏文件。</td></tr>
<tr><td><a href="https://github.com/NextrixVFX/Hydro-Recomp"><img src="https://upload.wikimedia.org/wikipedia/en/1/1e/Hydro-thunder-hurricane-cover-01.png" width="160" alt="NextrixVFX/Hydro-Recomp"></a></td><td><a href="https://github.com/NextrixVFX/Hydro-Recomp"><b>Hydro-Recomp</b></a><br><sub>NextrixVFX</sub></td><td>对 Xbox 360 赛艇游戏《Hydro Thunder Hurricane》进行进行中的匹配式反编译（用 C++ 编写）。</td></tr>
<tr><td><a href="https://github.com/ShawnGengar/islands-of-wakfu-recomp"><img src="images/badged/islands-of-wakfu-recomp.webp" alt="islands-of-wakfu-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/ShawnGengar/islands-of-wakfu-recomp"><b>islands-of-wakfu-recomp</b></a></td><td>把闭源的 Xbox 360 游戏 Islands of Wakfu 静态重编译成带 Vulkan 的原生 PC 程序。</td></tr>
<tr><td><a href="https://github.com/zonehammer/darksector-recomp"><img src="https://upload.wikimedia.org/wikipedia/en/4/43/Darksector.jpg" width="160" alt="darksector-recomp"></a></td><td><a href="https://github.com/zonehammer/darksector-recomp"><b>darksector-recomp</b></a></td><td>闭源 Xbox 360 游戏 Dark Sector 的静态重编译项目。</td></tr>
<tr><td></td><td><a href="https://github.com/Thumos96/ddr-ultramix2-recomp"><b>ddr-ultramix2-recomp</b></a><br><sub>Thumos96</sub></td><td>把 Xbox 游戏《劲舞革命 Ultramix 2》静态重编译成能在现代系统上跑的原生代码。</td></tr>
<tr><td></td><td><a href="https://github.com/Zekken01/prey360-decomp"><b>prey360-decomp</b></a><br><sub>Zekken01</sub></td><td>把 Xbox 360 版《掠食》做成字节匹配的反编译，源代码重新编译后和零售版可执行文件一样</td></tr>
</table>

</details>


#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/hedge-dev/UnleashedRecomp"><img src="images/badged/hedge-dev-UnleashedRecomp.webp" alt="hedge-dev/UnleashedRecomp (Windows)" width="160"></a></td><td><a href="https://github.com/hedge-dev/UnleashedRecomp"><b>UnleashedRecomp</b></a><br><sub>hedge-dev</sub></td><td>在 PC 上原生运行索尼克：释放（游戏自备）</td></tr>
<tr><td><a href="https://github.com/arcanite24/pinyon-shift"><img src="images/badged/arcanite24-pinyon-shift.webp" alt="arcanite24/pinyon-shift (Windows, Linux, macOS, Android)" width="160"></a></td><td><a href="https://github.com/arcanite24/pinyon-shift"><b>pinyon-shift</b></a><br><sub>arcanite24</sub></td><td>把 Xbox 360 的《极限竞速：地平线》代码提前翻译成电脑能跑的原生程序，在 Windows、Linux、macOS 甚至安卓上玩。需要你自己提供光盘。</td></tr>
<tr><td><a href="https://github.com/freefrank/LostOdysseyRecomp"><img src="images/badged/icons/windows.webp" alt="Lost Odyssey recomp (Windows)"></a></td><td><a href="https://github.com/freefrank/LostOdysseyRecomp"><b>Lost Odyssey recomp</b></a></td><td>用静态重编译把 Xbox 360 JRPG《Lost Odyssey》做成实验性原生 PC 版（需要自备游戏文件）。</td></tr>
<tr><td><a href="https://github.com/andrewnakas/gtav-recomp"><img src="images/badged/andrewnakas-gtav-recomp.webp" alt="andrewnakas/gtav-recomp (Windows, macOS, Android, iOS)" width="160"></a></td><td><a href="https://github.com/andrewnakas/gtav-recomp"><b>gtav-recomp</b></a><br><sub>andrewnakas</sub></td><td>把 Xbox 360 上的《GTA V》用静态重编译做成能在电脑、Mac、iPhone 和安卓上原生运行的程序。需要自己的光盘。</td></tr>
<tr><td><a href="https://github.com/vyanhursky/DefJamFFNY-recomp"><img src="images/badged/icons/windows-linux-macos.webp" alt="vyanhursky/DefJamFFNY-recomp (Windows, Linux, macOS)"></a></td><td><a href="https://github.com/vyanhursky/DefJamFFNY-recomp"><b>DefJamFFNY-recomp</b></a><br><sub>vyanhursky</sub></td><td>把原版 Xbox 格斗游戏《Def Jam: Fight for NY》静态重编译成现代 Windows、macOS 和 Linux 移植，支持更高分辨率和模组。</td></tr>
<tr><td><a href="https://github.com/NoRain211/doaxvb-re"><img src="images/badged/NoRain211-doaxvb-re.webp" alt="NoRain211/doaxvb-re (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/NoRain211/doaxvb-re"><b>doaxvb-re</b></a><br><sub>NoRain211</sub></td><td>用静态重编译把 Xbox 游戏《Dead or Alive Xtreme Beach Volleyball》做成原生 PC 版（需要自备光盘）。</td></tr>
<tr><td><a href="https://github.com/i2kiselev/fm4-static-recomp"><img src="images/badged/i2kiselev-fm4-static-recomp.webp" alt="i2kiselev/fm4-static-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/i2kiselev/fm4-static-recomp"><b>fm4-static-recomp</b></a><br><sub>i2kiselev</sub></td><td>把 Xbox 360 竞速游戏《极限竞速 4》（Forza Motorsport 4）静态重编译成原生 Windows 程序，支持高帧率、DLSS/FSR 和最高 4K。需要自己的光盘。</td></tr>
<tr><td><a href="https://github.com/santiquiroz/gears-of-war-2-pc-port"><img src="images/badged/santiquiroz-gears-of-war-2-pc-port.webp" alt="santiquiroz/gears-of-war-2-pc-port (Windows)" width="160"></a></td><td><a href="https://github.com/santiquiroz/gears-of-war-2-pc-port"><b>gears-of-war-2-pc-port</b></a><br><sub>santiquiroz</sub></td><td>把 2008 年 Xbox 360 上的射击游戏《Gears of War 2》通过静态重编译做成非官方原生 PC 版。需要自备零售版。</td></tr>
<tr><td><a href="https://github.com/OpenPortroid/ArmyOfTwoRecompilation"><img src="images/badged/OpenPortroid-ArmyOfTwoRecompilation.webp" alt="OpenPortroid/ArmyOfTwoRecompilation (Windows)" width="160"></a></td><td><a href="https://github.com/OpenPortroid/ArmyOfTwoRecompilation"><b>ArmyOfTwoRecompilation</b></a><br><sub>OpenPortroid</sub></td><td>把 2008 年 Xbox 360 游戏《Army of Two》重做成能直接在 Windows 上跑的免费非官方版本。</td></tr>
<tr><td><a href="https://github.com/ChupathingyCE/chupathingyce"><img src="images/badged/ChupathingyCE-chupathingyce.webp" alt="ChupathingyCE/chupathingyce (Windows, Linux, macOS, Android)" width="160"></a></td><td><a href="https://github.com/ChupathingyCE/chupathingyce"><b>chupathingyce</b></a><br><sub>ChupathingyCE</sub></td><td>把原版Xbox游戏《光环：战斗进化》移植到PC、Mac、Linux、Android等多平台；需要自备游戏镜像文件。</td></tr>
<tr><td><a href="https://github.com/MysteriousAeon/rayman3-hd-recompiled"><img src="images/badged/icons/windows.webp" alt="MysteriousAeon/rayman3-hd-recompiled (Windows)"></a></td><td><a href="https://github.com/MysteriousAeon/rayman3-hd-recompiled"><b>rayman3-hd-recompiled</b></a><br><sub>MysteriousAeon</sub></td><td>把闭源的 Xbox 360《雷曼3 HD》通过静态重编译做成能在 Windows 上原生运行的程序；需要你自己提供游戏包。</td></tr>
<tr><td><a href="https://github.com/YuutaTsubasa/Free-Riders-Recompiled"><img src="images/badged/YuutaTsubasa-Free-Riders-Recompiled.webp" alt="YuutaTsubasa/Free-Riders-Recompiled (Windows, Linux, Android)" width="160"></a></td><td><a href="https://github.com/YuutaTsubasa/Free-Riders-Recompiled"><b>Free-Riders-Recompiled</b></a><br><sub>YuutaTsubasa</sub></td><td>把 Xbox 360 上的《索尼克自由滑板》通过静态再编译做成能在电脑和安卓上直接跑的版本，需要你自己的正版光盘。</td></tr>
<tr><td><a href="https://github.com/hk21x/pgr2-recomp"><img src="images/badged/hk21x-pgr2-recomp.webp" alt="hk21x/pgr2-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/hk21x/pgr2-recomp"><b>pgr2-recomp</b></a><br><sub>hk21x</sub></td><td>把原版Xbox游戏《哥谭赛车2》通过静态重编译做成的免费原生PC版。需要自备游戏光盘。</td></tr>
<tr><td><a href="https://github.com/nacholuver1/Crimson-Skies-High-Road-To-Revenge-Repo"><img src="images/badged/icons/windows.webp" alt="nacholuver1/Crimson-Skies-High-Road-To-Revenge-Repo (Windows)"></a></td><td><a href="https://github.com/nacholuver1/Crimson-Skies-High-Road-To-Revenge-Repo"><b>Crimson-Skies-High-Road-To-Revenge-Repo</b></a><br><sub>nacholuver1</sub></td><td>把 Xbox 游戏《赤色空战：复仇之路》的机器码提前静态重编译，做成能在 Windows 上原生运行的版本。</td></tr>
<tr><td><a href="https://github.com/PotatoRecomp/Tekken6-XEXRecomp"><img src="images/badged/icons/windows.webp" alt="PotatoRecomp/Tekken6-XEXRecomp (Windows)"></a></td><td><a href="https://github.com/PotatoRecomp/Tekken6-XEXRecomp"><b>Tekken6-XEXRecomp</b></a><br><sub>PotatoRecomp</sub></td><td>把 Xbox 360 版《铁拳6》静态重编译成原生 PC 版本，不用模拟器就能跑。自己准备游戏文件。</td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+18)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/dalves408/automodellista-recomp"><img src="images/badged/dalves408-automodellista-recomp.webp" alt="dalves408/automodellista-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/dalves408/automodellista-recomp"><b>automodellista-recomp</b></a><br><sub>dalves408</sub></td><td>把 2003 年 Xbox 赛车游戏《汽车模型家》重编译成能在现代 Windows 上原生运行的程序。需要自己提供原版光盘。</td></tr>
<tr><td><a href="https://github.com/itsbybanshee/wwe2k14-pc"><img src="images/badged/itsbybanshee-wwe2k14-pc.webp" alt="itsbybanshee/wwe2k14-pc (Windows)" width="160"></a></td><td><a href="https://github.com/itsbybanshee/wwe2k14-pc"><b>wwe2k14-pc</b></a><br><sub>itsbybanshee</sub></td><td>把 Xbox 360 的摔跤游戏《WWE 2K14》做成原生 PC 版，带启动器、模组支持、更高分辨率和现代操控。需要自己的游戏文件。</td></tr>
<tr><td><a href="https://github.com/MrPowerUp82/superman_returns_recomp"><img src="images/badged/MrPowerUp82-superman_returns_recomp.webp" alt="MrPowerUp82/superman_returns_recomp (Windows)" width="160"></a></td><td><a href="https://github.com/MrPowerUp82/superman_returns_recomp"><b>superman_returns_recomp</b></a><br><sub>MrPowerUp82</sub></td><td>用 ReXGlue 把闭源的 Xbox 360 游戏《Superman Returns》实验性静态重编译到原生 PC。需要自备游戏副本，不含游戏文件。</td></tr>
<tr><td><a href="https://github.com/Lazaer-YZY/ff13-lr-recomp"><img src="images/badged/Lazaer-YZY-ff13-lr-recomp.webp" alt="Lazaer-YZY/ff13-lr-recomp (Android)" width="160"></a></td><td><a href="https://github.com/Lazaer-YZY/ff13-lr-recomp"><b>ff13-lr-recomp</b></a><br><sub>Lazaer-YZY</sub></td><td>把Xbox 360的《最终幻想13：雷霆归来》静态重编译到Android arm64，用Vulkan渲染。自备游戏副本。</td></tr>
<tr><td><a href="https://github.com/jeremybris/Riddick-Recompiled"><img src="images/badged/icons/windows.webp" alt="jeremybris/Riddick-Recompiled (Windows)"></a></td><td><a href="https://github.com/jeremybris/Riddick-Recompiled"><b>Riddick-Recompiled</b></a><br><sub>jeremybris</sub></td><td>把闭源的 Xbox 游戏《星际战警：逃离屠夫湾》通过静态重编译做成能在 PC 上原生运行的程序。需要自己的游戏文件。</td></tr>
<tr><td><a href="https://github.com/ElKev118/summitstrike-recomp"><img src="images/badged/ElKev118-summitstrike-recomp.webp" alt="ElKev118/summitstrike-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/ElKev118/summitstrike-recomp"><b>summitstrike-recomp</b></a><br><sub>ElKev118</sub></td><td>通过静态重编译把原闭源Xbox扩展包《幽灵行动2：巅峰行动》做成原生Windows版。</td></tr>
<tr><td><a href="https://github.com/760hdz-creator/Project-Blacklist-360"><img src="images/badged/icons/windows.webp" alt="760hdz-creator/Project-Blacklist-360 (Windows)"></a></td><td><a href="https://github.com/760hdz-creator/Project-Blacklist-360"><b>Project-Blacklist-360</b></a><br><sub>760hdz-creator</sub></td><td>把 Xbox 360 版《细胞分裂：黑名单》静态重编译成原生 PC 程序</td></tr>
<tr><td><a href="https://github.com/sp00nznet/saintsrow"><img src="images/badged/sp00nznet-saintsrow.webp" alt="sp00nznet/saintsrow (Windows)" width="160"></a></td><td><a href="https://github.com/sp00nznet/saintsrow"><b>saintsrow</b></a><br><sub>sp00nznet</sub></td><td>把 2006 年闭源 Xbox 360 游戏《黑道圣徒》（Saints Row）的 PowerPC 代码静态重编译成原生 x86-64 C++，在现代 Windows 上直接运行，不需要模拟器。需要自备游戏文件。</td></tr>
<tr><td><a href="https://github.com/Minuteworld94/Dawn-of-the-dragon-recomp"><img src="images/badged/Minuteworld94-Dawn-of-the-dragon-recomp.webp" alt="Minuteworld94/Dawn-of-the-dragon-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/Minuteworld94/Dawn-of-the-dragon-recomp"><b>Dawn-of-the-dragon-recomp</b></a><br><sub>Minuteworld94</sub></td><td>把闭源的《小龙斯派罗：黎明之龙》（Xbox 360）变成你能在 Windows 上跑的原生程序（需自备光盘）</td></tr>
<tr><td><a href="https://github.com/PanosK92/sega_gt_online_recompilation"><img src="images/badged/icons/windows.webp" alt="PanosK92/sega_gt_online_recompilation (Windows)"></a></td><td><a href="https://github.com/PanosK92/sega_gt_online_recompilation"><b>sega_gt_online_recompilation</b></a><br><sub>PanosK92</sub></td><td>把初代 Xbox 赛车游戏《世嘉GT在线》重编译成 PC 版</td></tr>
<tr><td><a href="https://github.com/BlashtedPC/Uno-2006-Xbox-360-Recompilation"><img src="images/badged/icons/windows.webp" alt="BlashtedPC/Uno-2006-Xbox-360-Recompilation (Windows)"></a></td><td><a href="https://github.com/BlashtedPC/Uno-2006-Xbox-360-Recompilation"><b>Uno-2006-Xbox-360-Recompilation</b></a><br><sub>BlashtedPC</sub></td><td>把 2006 年 Xbox 360 版的《UNO》重编译成带多人联机的原生 PC 游戏</td></tr>
<tr><td><a href="https://github.com/LomoXSoft/ZoidsAssaultRecomp"><img src="images/badged/icons/windows.webp" alt="LomoXSoft/ZoidsAssaultRecomp (Windows)"></a></td><td><a href="https://github.com/LomoXSoft/ZoidsAssaultRecomp"><b>ZoidsAssaultRecomp</b></a><br><sub>LomoXSoft</sub></td><td>把闭源Xbox 360游戏《索斯兽袭击》用ReXGlue静态重编译成原生Windows x64版。仅提供源码，需自备光盘。</td></tr>
<tr><td><a href="https://github.com/Aghostinbloom/otogi2-recomp"><img src="images/badged/Aghostinbloom-otogi2-recomp.webp" alt="Aghostinbloom/otogi2-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/Aghostinbloom/otogi2-recomp"><b>otogi2-recomp</b></a><br><sub>Aghostinbloom</sub></td><td>把初代 Xbox 游戏《御伽 2：不朽的战士》的二进制静态重编译成原生 Windows 版的免费开源项目（不含游戏数据）。</td></tr>
<tr><td><a href="https://github.com/Gl1ch5555/f1-2012-android"><img src="images/badged/Gl1ch5555-f1-2012-android.webp" alt="Gl1ch5555/f1-2012-android (Android)" width="160"></a></td><td><a href="https://github.com/Gl1ch5555/f1-2012-android"><b>f1-2012-android</b></a><br><sub>Gl1ch5555</sub></td><td>把闭源的 Xbox 360 赛车游戏《F1 2012》通过静态重编译做成能在安卓上原生运行的程序。自己准备游戏文件。</td></tr>
<tr><td><a href="https://github.com/possessed1911/AATS-XEXRecomp"><img src="images/badged/possessed1911-AATS-XEXRecomp.webp" alt="possessed1911/AATS-XEXRecomp (Windows)" width="160"></a></td><td><a href="https://github.com/possessed1911/AATS-XEXRecomp"><b>AATS-XEXRecomp</b></a><br><sub>possessed1911</sub></td><td>把 Xbox 360 上的《美国陆军：真正的士兵》用静态重编译做成能在 Windows 上原生运行的程序。需要自己提供合法游戏文件。</td></tr>
<tr><td><a href="https://github.com/gw2/armored-core-4-recomp"><img src="images/badged/icons/windows.webp" alt="gw2/armored-core-4-recomp (Windows)"></a></td><td><a href="https://github.com/gw2/armored-core-4-recomp"><b>armored-core-4-recomp</b></a><br><sub>gw2</sub></td><td>用ReXGlue把Xbox 360游戏《装甲核心4》静态重编译成可以在Windows上直接运行的版本。需要自己有游戏光盘。里面还有早期的《装甲核心：答案》移植。</td></tr>
<tr><td><a href="https://github.com/Shagg88/COGBox"><img src="images/badged/icons/windows.webp" alt="Shagg88/COGBox (Windows)"></a></td><td><a href="https://github.com/Shagg88/COGBox"><b>COGBox</b></a><br><sub>Shagg88</sub></td><td>把 Xbox 360 上的《战争机器 2》《战争机器 3》和《战争机器：审判》静态重编译成可在 Windows PC 上原生运行的免费开源项目（需要自备合法拷贝）。</td></tr>
<tr><td><a href="https://github.com/Dipshet/GracemeriaRecomp"><img src="images/badged/icons/windows.webp" alt="Dipshet/GracemeriaRecomp (Windows)"></a></td><td><a href="https://github.com/Dipshet/GracemeriaRecomp"><b>GracemeriaRecomp</b></a><br><sub>Dipshet</sub></td><td>把 Xbox 360 上的飞行游戏《皇牌空战6》代码自动翻译成现代电脑能直接运行的版本，不用原主机也能玩。</td></tr>
</table>

</details>


#### 静态重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td></td><td><a href="https://github.com/mchughalex/skate3recomp"><b>skate3recomp</b></a><br><sub>mchughalex</sub></td><td>把 Xbox 360 的《滑板3》做成原生 PC 重编译，带现代 D3D12/Vulkan 渲染器，需要你自己的游戏转储</td></tr>
<tr><td></td><td><a href="https://github.com/TGP482/BLACK-XBERecomp"><b>BLACK-XBERecomp</b></a><br><sub>TGP482</sub></td><td>把原版 Xbox 游戏《BLACK》（2006）静态重编译成可在 Windows 上原生运行的程序。需要自备游戏文件。</td></tr>
<tr><td><a href="https://github.com/machinebreak/mk9-lauta"><img src="images/mk9-lauta-og.png" width="160" alt="machinebreak/mk9-lauta"></a></td><td><a href="https://github.com/machinebreak/mk9-lauta"><b>mk9-lauta</b></a><br><sub>machinebreak</sub></td><td>把 Xbox 360 版《真人快打9 完整版》做成原生 Windows/Linux 游戏，带回滚联机，用你自己的光盘镜像在本地构建。</td></tr>
<tr><td><a href="https://github.com/TheRealAfsan/Path-of-Neo-Remastered-Recomp"><img src="https://opengraph.githubassets.com/1/TheRealAfsan/Path-of-Neo-Remastered-Recomp" width="160" alt="TheRealAfsan/Path-of-Neo-Remastered-Recomp"></a></td><td><a href="https://github.com/TheRealAfsan/Path-of-Neo-Remastered-Recomp"><b>Path-of-Neo-Remastered-Recomp</b></a><br><sub>TheRealAfsan</sub></td><td>把 Xbox 上的《黑客帝国：尼奥之路》用静态重编译做成能在现代 PC 上跑的原版（需要自备光盘）</td></tr>
<tr><td><a href="https://github.com/nikolaygorb/WetRecomp"><img src="https://opengraph.githubassets.com/1/nikolaygorb/WetRecomp" width="160" alt="nikolaygorb/WetRecomp"></a></td><td><a href="https://github.com/nikolaygorb/WetRecomp"><b>WetRecomp</b></a><br><sub>nikolaygorb</sub></td><td>用你自己的光盘，在 Windows 或 Linux 上原生运行 2009 年 Xbox 360 游戏 WET</td></tr>
<tr><td></td><td><a href="https://github.com/Spooky098529/ITC-Recomp"><b>ITC-Recomp (Import Tuner Challenge)</b></a></td><td>把闭源的 Xbox 360 赛车游戏《Import Tuner Challenge》重写成可以在 Windows 和 Linux 上原生运行的免费程序，你需要自己提供游戏文件。最初用 ReXGlue 做静态重编译，现在有独立的 Vulkan 和 Direct3D 渲染器，还带实验性光线追踪。</td></tr>
<tr><td></td><td><a href="https://github.com/dalves408/mvsc2-recomp"><b>Marvel vs. Capcom 2 Recomp</b></a></td><td>把原版 Xbox 上的《漫威对卡普空2》用静态重编译做成能在 Windows、Linux 和安卓上直接运行的原生游戏，还带联机对战。需要自备光盘。</td></tr>
<tr><td></td><td><a href="https://github.com/fromsoftserve/ACFA-Recomp"><b>ACFA-Recomp (Armored Core: For Answer)</b></a></td><td>让闭源的 Xbox 360 机甲游戏《装甲核心：答案》在你自己提供游戏文件后能在 Windows 上原生运行。用 ReXGlue 静态重编译器做的，带独立启动器和可选的 DirectX 12 画质增强。</td></tr>
<tr><td></td><td><a href="https://github.com/Erikssen04/pes13-nx"><b>pes13-nx</b></a><br><sub>Erikssen04</sub></td><td>把 Xbox 360 版《实况足球 2013》静态重编译成原生任天堂 Switch 自制软件，比赛中可以跑 60 帧。</td></tr>
<tr><td></td><td><a href="https://github.com/Claudio5702/Cristalis"><b>Cristalis (Crystal Defenders Recomp)</b></a></td><td>用静态重编译把 Xbox 360 上的塔防游戏《水晶守卫者》做成电脑原生移植版。需要自备游戏文件。</td></tr>
<tr><td><a href="https://github.com/BlashtedPC/Full-Auto-Xbox-360-Recompilation"><img src="https://opengraph.githubassets.com/5331fe7c1500a7bb71710bc16496d9dde5d159fc65941c31f61ab8a25e24c321/BlashtedPC/Full-Auto-Xbox-360-Recompilation" width="160" alt="Full Auto Xbox 360 recomp"></a></td><td><a href="https://github.com/BlashtedPC/Full-Auto-Xbox-360-Recompilation"><b>Full Auto Xbox 360 recomp</b></a></td><td>把 Xbox 360 的战斗赛车游戏《Full Auto》做成能在 PC 上原生玩的版本（用你自己的盘）</td></tr>
<tr><td></td><td><a href="https://github.com/Simon3Sarkis/graw-pc-recomp"><b>graw-pc-recomp</b></a><br><sub>Simon3Sarkis</sub></td><td>用静态重编译把闭源的《幽灵行动：高级战士》（Xbox 360 游戏）变成可在 Windows 上原生运行的程序</td></tr>
<tr><td></td><td><a href="https://github.com/PopeyeP1ay/Dead-Island-Riptide-Recompiled"><b>Dead-Island-Riptide-Recompiled</b></a><br><sub>PopeyeP1ay</sub></td><td>把 Xbox 360 版《死亡岛：激流》（2013）通过静态重编译转成原生 Windows 程序（Vulkan 渲染），无需模拟器就能玩这款闭源主机游戏。</td></tr>
<tr><td></td><td><a href="https://github.com/PrdnID/NSV3-Android"><b>NSV3-Android</b></a><br><sub>PrdnID</sub></td><td>用静态重编译把闭源的《NBA Street V3》（Xbox 游戏）变成可在 Android 上原生运行的程序（Vulkan + SDL3，需要自备正版光盘）</td></tr>
<tr><td><a href="https://github.com/djultra64/Ninety-Nine-Nights-Recomp"><img src="https://opengraph.githubassets.com/1/djultra64/Ninety-Nine-Nights-Recomp" width="160" alt="djultra64/Ninety-Nine-Nights-Recomp"></a></td><td><a href="https://github.com/djultra64/Ninety-Nine-Nights-Recomp"><b>Ninety-Nine-Nights-Recomp</b></a><br><sub>djultra64</sub></td><td>把闭源的 Xbox 360 游戏《九十九夜》静态重编译成能在 Windows 和 Linux 上原生运行的版本。需要自备游戏盘。</td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+2)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td></td><td><a href="https://github.com/zapiltar/KungFuPandaRecomp"><b>KungFuPandaRecomp</b></a><br><sub>zapiltar</sub></td><td>把 Xbox 360 上的闭源游戏《功夫熊猫》静态重编译成可在 Android 上运行的程序</td></tr>
<tr><td></td><td><a href="https://github.com/nvd123-YT/CastleCrashersXBLA-Recomp"><b>CastleCrashersXBLA-Recomp</b></a><br><sub>nvd123-YT</sub></td><td>把 Xbox 360 上的闭源游戏城堡破坏者（Castle Crashers）静态重编译成可在现代电脑上原生运行的程序</td></tr>
</table>

</details>


#### 资源提取与工具

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/xemu-project/xemu"><img src="https://user-images.githubusercontent.com/71127352/144098855-dbc7b12a-d715-4102-b45c-faeb46deabde.png" width="160" alt="xemu-project/xemu"></a></td><td><a href="https://github.com/xemu-project/xemu"><b>xemu</b></a><br><sub>xemu-project</sub></td><td>在 Windows、macOS、Linux 上玩初代 Xbox 游戏</td></tr>
<tr><td><a href="https://github.com/Freminet/ScarlettX"><img src="https://opengraph.githubassets.com/1/Freminet/ScarlettX" width="160" alt="Freminet/ScarlettX"></a></td><td><a href="https://github.com/Freminet/ScarlettX"><b>ScarlettX</b></a><br><sub>Freminet</sub></td><td>一个实验性的免费软件，通过模拟 Xbox 操作系统，让 Xbox Series X|S 的游戏能在普通 Windows 电脑上运行。</td></tr>
</table>

### PC / DOS / PC-98

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/diasurgical/DevilutionX"><img src="https://github.com/user-attachments/assets/7ac73801-ef7b-4cc1-8442-a191a2a0a1ce" width="160" alt="diasurgical/DevilutionX"></a></td><td><a href="https://github.com/diasurgical/DevilutionX"><b>DevilutionX</b></a><br><sub>diasurgical</sub></td><td>在现代系统上玩暗黑破坏神（需你自己的 DIABDAT.MPQ）</td></tr>
<tr><td><a href="https://github.com/isledecomp/isle"><img src="https://upload.wikimedia.org/wikipedia/en/a/a1/Lego-island.jpg" width="160" alt="isledecomp/isle"></a></td><td><a href="https://github.com/isledecomp/isle"><b>isle</b></a><br><sub>isledecomp</sub></td><td>乐高岛（1997），反编译为 C++</td></tr>
<tr><td><a href="https://github.com/isledecomp/isle-portable"><img src="images/badged/isledecomp-isle-portable.webp" alt="isledecomp/isle-portable (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/isledecomp/isle-portable"><b>isle-portable</b></a><br><sub>isledecomp</sub></td><td>基于《乐高岛》反编译做出的现代可移植版本，让这款 1997 年的游戏能在 Windows、Mac、Linux 等系统上原生运行。</td></tr>
<tr><td><a href="https://github.com/TeamGDB/Yakumo"><img src="images/badged/TeamGDB-Yakumo.webp" alt="TeamGDB/Yakumo (Windows)" width="160"></a></td><td><a href="https://github.com/TeamGDB/Yakumo"><b>Yakumo</b></a><br><sub>TeamGDB</sub></td><td>把 PSP 游戏《怪物猎人携带版 3rd HD 版》通过提前翻译代码的方式做成原生电脑（及其他平台）程序，而不是用模拟器。需要自己提供游戏副本。</td></tr>
<tr><td><a href="https://github.com/timboat/demons-souls-recomp"><img src="images/badged/timboat-demons-souls-recomp.webp" alt="timboat/demons-souls-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/timboat/demons-souls-recomp"><b>demons-souls-recomp</b></a><br><sub>timboat</sub></td><td>用 ps3recomp 静态重编译把闭源的《恶魔之魂》（PS3）做成了能在 Windows 上原生运行的版本。需要自己带光盘镜像。</td></tr>
<tr><td><a href="https://github.com/ps4star/WhiteRecomp"><img src="images/badged/ps4star-WhiteRecomp.webp" alt="ps4star/WhiteRecomp (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/ps4star/WhiteRecomp"><b>WhiteRecomp</b></a><br><sub>ps4star</sub></td><td>一个免费开源工具，通过静态重编译把你自己的Steam版闭源《最终幻想13》变成能在现代Windows或Linux上原生运行的程序。不含任何游戏数据。</td></tr>
<tr><td><a href="https://github.com/momusdigital/f4_decomp"><img src="https://opengraph.githubassets.com/35b4410253d668c653a52fe162a27ebdfa5fd4775796126d1f24d7517256ccde/momusdigital/f4_decomp" width="160" alt="momusdigital/f4_decomp"></a></td><td><a href="https://github.com/momusdigital/f4_decomp"><b>f4_decomp</b></a><br><sub>momusdigital</sub></td><td>把闭源 PC 游戏《辐射4》（1.10.163 版）几乎完整地逐字节反编译回 C++ 源代码，重新编译后与原版机器码一致。</td></tr>
<tr><td><a href="https://github.com/gibbo101/ra2-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/d/d2/Cncyr-cover.jpg" width="160" alt="gibbo101/ra2-decomp"></a></td><td><a href="https://github.com/gibbo101/ra2-decomp"><b>ra2-decomp</b></a><br><sub>gibbo101</sub></td><td>把闭源的《命令与征服：红色警戒2 尤里的复仇》逆向还原成可读的 C++ 源码，编译后和原版逐字节一致。</td></tr>
<tr><td><a href="https://github.com/Open-BFME/Open-BFME-1"><img src="https://opengraph.githubassets.com/6e61087d192d2ca439dcfc002c615a58e1e2b117568508112c1cba84bee30301/Open-BFME/Open-BFME-1" width="160" alt="Open-BFME/Open-BFME-1"></a></td><td><a href="https://github.com/Open-BFME/Open-BFME-1"><b>Open-BFME-1</b></a><br><sub>Open-BFME</sub></td><td>从零用 C++ 重写了《指环王：中土大战》第一部，让代码能逐字节还原原版游戏可执行文件</td></tr>
<tr><td><a href="https://github.com/momusdigital/f3_decomp"><img src="https://opengraph.githubassets.com/1/momusdigital/f3_decomp" width="160" alt="momusdigital/f3_decomp"></a></td><td><a href="https://github.com/momusdigital/f3_decomp"><b>f3_decomp</b></a><br><sub>momusdigital</sub></td><td>把原本闭源的《辐射3》游戏还原成可读的 C++ 源码，编译出来和官方 PC 版完全一样的机器码。</td></tr>
<tr><td><a href="https://github.com/jaenster/redivivus"><img src="https://opengraph.githubassets.com/ce8ce2c0ac6db493b405cf772277fa6be2875329f6c748cb70fcf73124483364/jaenster/redivivus" width="160" alt="jaenster/redivivus"></a></td><td><a href="https://github.com/jaenster/redivivus"><b>redivivus</b></a><br><sub>jaenster</sub></td><td>把闭源的《暗黑破坏神II》1.14d 一个函数一个函数还原成能编译运行的 C++ 源码</td></tr>
<tr><td></td><td><a href="https://github.com/Almamu/gtasa-pc-matching"><b>gtasa-pc-matching</b></a><br><sub>Almamu</sub></td><td>《侠盗猎车手：圣安地列斯》PC 版可执行文件的紧凑逐字节匹配反编译</td></tr>
<tr><td><a href="https://github.com/dashr9230/SA-MP"><img src="https://opengraph.githubassets.com/1/dashr9230/SA-MP" width="160" alt="dashr9230/SA-MP"></a></td><td><a href="https://github.com/dashr9230/SA-MP"><b>SA-MP</b></a><br><sub>dashr9230</sub></td><td>《圣安地列斯多人游戏》（SA-MP）0.3.7版客户端与服务器二进制的匹配反编译项目。</td></tr>
<tr><td><a href="https://github.com/openblack/bw1-decomp"><img src="images/bw1-decomp-card.png" width="160" alt="openblack/bw1-decomp"></a></td><td><a href="https://github.com/openblack/bw1-decomp"><b>bw1-decomp</b></a><br><sub>openblack</sub></td><td>经典 PC 神游戏《黑与白1》的反编译项目，把原版闭源代码重建成开源。</td></tr>
<tr><td><a href="https://github.com/Mudcrab-Team/skyrim_decomp"><img src="https://opengraph.githubassets.com/7c08f77a5ca023a3be42e3d2ba363ed4534f202cf60645ad2b1b96328bcceb91/Mudcrab-Team/skyrim_decomp" width="160" alt="Mudcrab-Team/skyrim_decomp"></a></td><td><a href="https://github.com/Mudcrab-Team/skyrim_decomp"><b>skyrim_decomp</b></a><br><sub>Mudcrab-Team</sub></td><td>AI 代理正在把《上古卷轴5：天际》特别版一个函数一个函数地还原成逐字节一致的 C++</td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+97)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/reshaped/sonic-adventure"><img src="https://raw.githubusercontent.com/reshaped/sonic-adventure/main/.github/logo.png" width="160" alt="reshaped/sonic-adventure"></a></td><td><a href="https://github.com/reshaped/sonic-adventure"><b>sonic-adventure</b></a><br><sub>reshaped</sub></td><td>把初代 Dreamcast《索尼克大冒险》完整匹配反编译，并做出增强移植版</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/dx-ball"><img src="https://raw.githubusercontent.com/N0zoM1z0/dx-ball/main/resources/dxball-title.png" width="160" alt="N0zoM1z0/dx-ball"></a></td><td><a href="https://github.com/N0zoM1z0/dx-ball"><b>dx-ball</b></a><br><sub>N0zoM1z0</sub></td><td>用 C/C++ 重建 DX-Ball 1.07，并对照原版 x86 测试</td></tr>
<tr><td><a href="https://github.com/isledecomp/racers"><img src="https://upload.wikimedia.org/wikipedia/en/9/91/Lego_Racers_cover.png" width="160" alt="isledecomp/racers"></a></td><td><a href="https://github.com/isledecomp/racers"><b>racers</b></a><br><sub>isledecomp</sub></td><td>把 1999 年的闭源 PC 游戏《乐高赛车》（LEGO Racers）反编译成可读的 C++ 源码，尽量与原版机器码逐字节匹配，重编译后已经可以玩。</td></tr>
<tr><td></td><td><a href="https://github.com/gibletto/cvs2-naomi-dc"><b>cvs2-naomi-dc</b></a><br><sub>gibletto</sub></td><td>街机 NAOMI 平台《Capcom vs. SNK 2》的 100% 字节匹配反编译与移植。支持 MiSTer 等目标。需要自备游戏数据。</td></tr>
<tr><td><a href="https://github.com/LemonHaze420/shenmue"><img src="https://opengraph.githubassets.com/e003de0019a2a07d76e39559d0d599677adcb84551e818dc640f17ddba1d4d30/LemonHaze420/shenmue" width="160" alt="LemonHaze420/shenmue"></a></td><td><a href="https://github.com/LemonHaze420/shenmue"><b>shenmue</b></a><br><sub>LemonHaze420</sub></td><td>基于已完成的反编译，从零用 C/C++ 重写了原本闭源的《莎木 I &amp; II》（Dreamcast、Xbox 和 PC 版）。</td></tr>
<tr><td><a href="https://github.com/NightSightProductions/DOOM-Recomp"><img src="images/badged/NightSightProductions-DOOM-Recomp.webp" alt="NightSightProductions/DOOM-Recomp (Windows, macOS)" width="160"></a></td><td><a href="https://github.com/NightSightProductions/DOOM-Recomp"><b>DOOM-Recomp</b></a><br><sub>NightSightProductions</sub></td><td>把闭源的《毁灭战士》（2016）Windows 版通过静态重编译做成能在苹果芯片 Mac 上原生运行的程序。你需要自己提供游戏副本，仓库里不包含游戏文件。</td></tr>
<tr><td><a href="https://github.com/macielrecomp/triunit-recomp"><img src="images/badged/macielrecomp-triunit-recomp.webp" alt="macielrecomp/triunit-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/macielrecomp/triunit-recomp"><b>triunit-recomp</b></a><br><sub>macielrecomp</sub></td><td>面向 TMS34010 街机板（T-Unit、Wolf Unit）的静态重编译器。把你自己 ROM 里的程序变成能在 Windows 上原生运行的 C++。不包含任何游戏文件。</td></tr>
<tr><td><a href="https://github.com/almost-drowned-rat/Grand-Theft-Auto-2-Recompiled"><img src="images/badged/Grand-Theft-Auto-2-Recompiled.webp" alt="Grand-Theft-Auto-2-Recompiled (Windows, Linux, Android)" width="160"></a></td><td><a href="https://github.com/almost-drowned-rat/Grand-Theft-Auto-2-Recompiled"><b>Grand-Theft-Auto-2-Recompiled</b></a></td><td>把闭源的 PC 版侠盗猎车手 2 静态重编译成带 Vulkan 渲染的原生 Linux/Windows/Android 版本。</td></tr>
<tr><td><a href="https://github.com/sushi-shi/homm3-decomp"><img src="images/homm3-decomp-og.png" width="160" alt="sushi-shi/homm3-decomp"></a></td><td><a href="https://github.com/sushi-shi/homm3-decomp"><b>homm3-decomp</b></a><br><sub>sushi-shi</sub></td><td>经典 PC 策略游戏《英雄无敌 III》的匹配反编译项目，把原版代码还原成可重新编译、便于理解的源代码。</td></tr>
<tr><td><a href="https://github.com/sebsebseb1982/crusader-no-remorse-decomp"><img src="images/crusader-no-remorse-og.jpg" width="160" alt="Crusader: No Remorse DECOMP"></a></td><td><a href="https://github.com/sebsebseb1982/crusader-no-remorse-decomp"><b>Crusader: No Remorse DECOMP</b></a></td><td>从零重写的开源引擎，对应 1995 年 Origin 出品的闭源等距射击游戏《Crusader: No Remorse》，用自己的原版数据就能在现代 Windows 和 Linux 上完整游玩，还加了 3D 光照和手柄支持等现代功能。</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th08"><img src="https://raw.githubusercontent.com/N0zoM1z0/th08/main/resources/title-screen.png" width="160" alt="N0zoM1z0/th08"></a></td><td><a href="https://github.com/N0zoM1z0/th08"><b>th08</b></a><br><sub>N0zoM1z0</sub></td><td>东方永夜抄，重建为源码</td></tr>
<tr><td><a href="https://github.com/Jstar269/Nakagawa-Recomp"><img src="images/badged/Jstar269-Nakagawa-Recomp.webp" alt="Jstar269/Nakagawa-Recomp (Windows)" width="160"></a></td><td><a href="https://github.com/Jstar269/Nakagawa-Recomp"><b>Nakagawa-Recomp</b></a><br><sub>Jstar269</sub></td><td>把你自己拥有的 PSP 游戏通过静态重编译变成能在 Windows 上原生运行的程序。需要自己的光盘镜像，不包含任何游戏数据。</td></tr>
<tr><td><a href="https://github.com/Dryxio/samp-source"><img src="https://opengraph.githubassets.com/1/Dryxio/samp-source" width="160" alt="Dryxio/samp-source"></a></td><td><a href="https://github.com/Dryxio/samp-source"><b>samp-source</b></a><br><sub>Dryxio</sub></td><td>用AI辅助对SA-MP 0.3.7 R5的samp.dll进行匹配重建，目标是从源码编译出与原版完全一致的二进制。</td></tr>
<tr><td><a href="https://github.com/AdventureT/OpenToshi"><img src="images/opentoshi-og.jpg" width="160" alt="OpenToshi"></a></td><td><a href="https://github.com/AdventureT/OpenToshi"><b>OpenToshi</b></a></td><td>对闭源的 Toshi 游戏引擎（用于《de Blob》等 Blue Tongue Entertainment 游戏）的持续反编译，把原版代码还原出来供研究和可能的移植使用。</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th04"><img src="https://raw.githubusercontent.com/N0zoM1z0/th04/main/resources/title-screen.png" width="160" alt="N0zoM1z0/th04"></a></td><td><a href="https://github.com/N0zoM1z0/th04"><b>th04</b></a><br><sub>N0zoM1z0</sub></td><td>东方幻想乡（PC-98）的可读源码，对照原编译器校验</td></tr>
<tr><td><a href="https://github.com/otonomy/vampire-decomp"><img src="https://opengraph.githubassets.com/1/otonomy/vampire-decomp" width="160" alt="otonomy/vampire-decomp"></a></td><td><a href="https://github.com/otonomy/vampire-decomp"><b>vampire-decomp</b></a><br><sub>otonomy</sub></td><td>社区对闭源 PC 游戏《吸血鬼：避世血族》进行的匹配反编译，从零售二进制还原原始源代码。</td></tr>
<tr><td><a href="https://github.com/isledecomp/racers-portable"><img src="https://opengraph.githubassets.com/fb79e41b758dd81a56e9e1b68407a370b1e8c494132542e87fcaf3322c3d960b/isledecomp/racers-portable" width="160" alt="isledecomp/racers-portable"></a></td><td><a href="https://github.com/isledecomp/racers-portable"><b>racers-portable</b></a><br><sub>isledecomp</sub></td><td>基于 LEGO Racers（1999 年 PC 游戏）的逐字节匹配反编译，重写的现代跨平台版本，可在 Windows、Mac、Linux 甚至浏览器中原生运行。</td></tr>
<tr><td><a href="https://github.com/sebsebseb1982/crusader-no-regret-decomp"><img src="images/badged/Crusader-No-Regret-DECOMP.webp" alt="Crusader: No Regret DECOMP (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/sebsebseb1982/crusader-no-regret-decomp"><b>Crusader: No Regret DECOMP</b></a></td><td>从零重写的开源引擎，对应 1996 年 Origin 出品的闭源等距射击游戏《Crusader: No Regret》，让你用自己的原版游戏数据在现代 Windows 和 Linux 上原生运行。</td></tr>
<tr><td><a href="https://github.com/cheviman/simpsons-decomp"><img src="https://upload.wikimedia.org/wikipedia/commons/0/00/The_Simpsons_Arcade_Game.jpg" width="160" alt="cheviman/simpsons-decomp"></a></td><td><a href="https://github.com/cheviman/simpsons-decomp"><b>simpsons-decomp</b></a><br><sub>cheviman</sub></td><td>把科乐美1991年街机游戏《辛普森一家》反编译成可读的C代码，逐帧与原版一致。需要自备ROM。</td></tr>
<tr><td></td><td><a href="https://github.com/Torisutan/rayman2-pc-sdl"><b>rayman2-pc-sdl</b></a><br><sub>Torisutan</sub></td><td>把《雷曼2：大逃亡》的 PC 版反编译源码改造成可移植的开源引擎，能在 Windows 和 Linux 上运行（需要原版游戏资源）。</td></tr>
<tr><td><a href="https://github.com/skyre-project/skyre"><img src="https://opengraph.githubassets.com/1/skyre-project/skyre" width="160" alt="skyre-project/skyre"></a></td><td><a href="https://github.com/skyre-project/skyre"><b>skyre</b></a><br><sub>skyre-project</sub></td><td>从《上古卷轴5：天际》特别版可执行文件重建出的可读 C++ 源码，方便研究和修改引擎。需要自备游戏正版。</td></tr>
<tr><td><a href="https://github.com/NightSightProductions/DOOM-The-Dark-Ages-Recomp"><img src="images/badged/icons/windows-macos.webp" alt="NightSightProductions/DOOM-The-Dark-Ages-Recomp (Windows, macOS)"></a></td><td><a href="https://github.com/NightSightProductions/DOOM-The-Dark-Ages-Recomp"><b>DOOM-The-Dark-Ages-Recomp</b></a><br><sub>NightSightProductions</sub></td><td>把新出的闭源游戏《DOOM: The Dark Ages》（2025 Windows 版）变成能在苹果芯片 Mac 上用 Metal 原生运行的版本，自己提供 Steam 正版即可。</td></tr>
<tr><td><a href="https://github.com/phys-winner/pc_decomp_ut3"><img src="images/badged/phys-winner-pc_decomp_ut3.webp" alt="phys-winner/pc_decomp_ut3 (Android)" width="160"></a></td><td><a href="https://github.com/phys-winner/pc_decomp_ut3"><b>pc_decomp_ut3</b></a><br><sub>phys-winner</sub></td><td>把闭源的《虚幻竞技场3》（PC 版）静态重编译成了能在 Android ARM64 上原生运行的代码，还做了原版 Win32/Direct3D 9 的兼容层。</td></tr>
<tr><td><a href="https://github.com/0xd34db8/LF2-decomp"><img src="https://raw.githubusercontent.com/0xd34db8/LF2-decomp/main/assets/hero.png" width="160" alt="0xd34db8/LF2-decomp"></a></td><td><a href="https://github.com/0xd34db8/LF2-decomp"><b>LF2-decomp</b></a><br><sub>0xd34db8</sub></td><td>把闭源的《小小大乱斗2》完整反编译成了现代 C++20 源码，能和原版 x86 机器码逐字节对应。</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th105"><img src="https://raw.githubusercontent.com/N0zoM1z0/th105/main/resources/title-screen.jpg" width="160" alt="N0zoM1z0/th105"></a></td><td><a href="https://github.com/N0zoM1z0/th105"><b>th105</b></a><br><sub>N0zoM1z0</sub></td><td>东方绯想天，重建为源码</td></tr>
<tr><td><a href="https://github.com/cheviman/segasonic-decomp"><img src="https://raw.githubusercontent.com/cheviman/segasonic-decomp/main/docs/screenshots/title.png" width="160" alt="SegaSonic The Hedgehog decomp"></a></td><td><a href="https://github.com/cheviman/segasonic-decomp"><b>SegaSonic The Hedgehog decomp</b></a></td><td>把 1993 年世嘉 System 32 街机游戏《世嘉索尼克》从零反编译成可读 C 代码，并做了不需要模拟器的原生移植（需自备 ROM）。</td></tr>
<tr><td></td><td><a href="https://github.com/CanuckAussieKev/thug2-decomp"><b>thug2-decomp</b></a></td><td>用可读的 C++ 重写了《托尼霍克地下滑板2》（PC版），用自己的游戏文件就能编译运行，还加了现代画质和工具。</td></tr>
<tr><td><a href="https://github.com/N3rdL0rd/DeadCellsDecomp"><img src="https://opengraph.githubassets.com/8ba9ed38d29f30a631af9c54000d5fd5b198c755f37d58971c755bbd0bb151f0/N3rdL0rd/DeadCellsDecomp" width="160" alt="Dead Cells v35 decomp"></a></td><td><a href="https://github.com/N3rdL0rd/DeadCellsDecomp"><b>Dead Cells v35 decomp</b></a></td><td>把动作游戏《死亡细胞》v35 的 Haxe 源码从零重写出来，方便研究它怎么运作</td></tr>
<tr><td></td><td><a href="https://github.com/ploppable-llama/SimCity4-Decomp"><b>SimCity4-Decomp</b></a><br><sub>ploppable-llama</sub></td><td>把闭源的《模拟城市4》（PC，2003）逐字节还原成可读的 C++，重新编译后和原版二进制一致。</td></tr>
<tr><td><a href="https://github.com/majbal87/silent-hill-4-decomp"><img src="https://opengraph.githubassets.com/62266fab7b0b475ba376bfd01b5241d82256ab8af3e180a1cf74c6e390048517/majbal87/silent-hill-4-decomp" width="160" alt="majbal87/silent-hill-4-decomp"></a></td><td><a href="https://github.com/majbal87/silent-hill-4-decomp"><b>silent-hill-4-decomp</b></a><br><sub>majbal87</sub></td><td>把闭源 PC 游戏《寂静岭4：密室》（GOG 版）逐字节反编译回 C/C++ 源代码，重新编译后与原版可执行文件完全一致。</td></tr>
<tr><td><a href="https://github.com/kazuyette/senjin-recomped"><img src="images/badged/icons/windows-linux.webp" alt="kazuyette/senjin-recomped (Windows, Linux)"></a></td><td><a href="https://github.com/kazuyette/senjin-recomped"><b>senjin-recomped</b></a><br><sub>kazuyette</sub></td><td>把闭源的街机游戏《战刃》/Senjin Aleste（APM3）静态重编译成了能在 Linux x86-64 上原生运行的程序，还附带 Windows 用的 DLL 替换。</td></tr>
<tr><td><a href="https://github.com/MarquitoK/TTTRecomp"><img src="images/badged/MarquitoK-TTTRecomp.webp" alt="MarquitoK/TTTRecomp (Windows)" width="160"></a></td><td><a href="https://github.com/MarquitoK/TTTRecomp"><b>TTTRecomp</b></a><br><sub>MarquitoK</sub></td><td>一个免费开源的闭源《龙珠Z：天下第一武道会》（PSP）原生Windows静态重编译。需要你自己的ISO，不含游戏数据。</td></tr>
<tr><td><a href="https://github.com/NL-Retro-Decomps/a2racer2"><img src="https://opengraph.githubassets.com/1/NL-Retro-Decomps/a2racer2" width="160" alt="NL-Retro-Decomps/a2racer2"></a></td><td><a href="https://github.com/NL-Retro-Decomps/a2racer2"><b>a2racer2</b></a><br><sub>NL-Retro-Decomps</sub></td><td>1998 年荷兰赛车游戏《A2 Racer II》的逐字节匹配反编译，并提供 Linux 和浏览器可运行的移植。需要自备游戏。</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th10"><img src="https://raw.githubusercontent.com/N0zoM1z0/th10/main/resources/title-screen.png" width="160" alt="N0zoM1z0/th10"></a></td><td><a href="https://github.com/N0zoM1z0/th10"><b>th10</b></a><br><sub>N0zoM1z0</sub></td><td>东方风神录，重建为源码</td></tr>
<tr><td><a href="https://github.com/Subarasheese/powerstone-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/c/cd/Power_Stone_Dreamcast.jpg" width="160" alt="Subarasheese/powerstone-decomp"></a></td><td><a href="https://github.com/Subarasheese/powerstone-decomp"><b>powerstone-decomp</b></a><br><sub>Subarasheese</sub></td><td>把闭源的 Dreamcast 格斗游戏《力量宝石》反编译成开源 C 代码，能逐字节还原原版可执行文件。不含游戏数据。</td></tr>
<tr><td><a href="https://github.com/mutterbutter123/sims2-decomp"><img src="https://opengraph.githubassets.com/1/mutterbutter123/sims2-decomp" width="160" alt="mutterbutter123/sims2-decomp"></a></td><td><a href="https://github.com/mutterbutter123/sims2-decomp"><b>sims2-decomp</b></a><br><sub>mutterbutter123</sub></td><td>把闭源的《模拟人生 2 遗产合集》反编译成匹配的源码。不含游戏文件。</td></tr>
<tr><td></td><td><a href="https://github.com/maluramichael/re-stta"><b>re-stta</b></a><br><sub>maluramichael</sub></td><td>把 2000 年的即时战略游戏《星河战队：地球升天》按函数逐个逆向重写成能运行的可执行文件（需要自己的游戏副本）。</td></tr>
<tr><td><a href="https://github.com/Shank-Mods/WinDAS-Decomp"><img src="https://opengraph.githubassets.com/1/Shank-Mods/WinDAS-Decomp" width="160" alt="Shank-Mods/WinDAS-Decomp"></a></td><td><a href="https://github.com/Shank-Mods/WinDAS-Decomp"><b>WinDAS-Decomp</b></a><br><sub>Shank-Mods</sub></td><td>用 AI 把索尼当年给维修人员校准 CRT 显示器的 WinDAS 工具反编译了。这个 2002 年的闭源 Windows 程序现在变成了可读的 C++，还能重新编译出和原版一样的二进制。</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th09"><img src="https://raw.githubusercontent.com/N0zoM1z0/th09/main/resources/title-screen.png" width="160" alt="N0zoM1z0/th09"></a></td><td><a href="https://github.com/N0zoM1z0/th09"><b>th09</b></a><br><sub>N0zoM1z0</sub></td><td>东方花映冢，重建为源码</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th095"><img src="https://raw.githubusercontent.com/N0zoM1z0/th095/main/resources/title-screen.jpg" width="160" alt="N0zoM1z0/th095"></a></td><td><a href="https://github.com/N0zoM1z0/th095"><b>th095</b></a><br><sub>N0zoM1z0</sub></td><td>东方文花帖，重建为源码</td></tr>
<tr><td><a href="https://github.com/Jstar269/LBP-PSP-Decomp"><img src="images/lbp-psp-decomp-og.jpg" width="160" alt="LBP-PSP-Decomp"></a></td><td><a href="https://github.com/Jstar269/LBP-PSP-Decomp"><b>LBP-PSP-Decomp</b></a></td><td>对闭源的《小小大星球》PSP 版的匹配反编译：把游戏代码还原成能编译回原版逐字节一致的 C/C++。只有源码，需要你自己的光盘。</td></tr>
<tr><td><a href="https://github.com/smokingonthatgeorgebush/morrowind-decomp"><img src="images/morrowind-decomp-og.png" width="160" alt="smokingonthatgeorgebush/morrowind-decomp"></a></td><td><a href="https://github.com/smokingonthatgeorgebush/morrowind-decomp"><b>morrowind-decomp</b></a><br><sub>smokingonthatgeorgebush</sub></td><td>逐函数匹配反编译，把《上古卷轴3：晨风》的 C++ 源码重建到与原版可执行文件字节级一致。</td></tr>
<tr><td></td><td><a href="https://github.com/anyalink99/OpenCossacks3"><b>OpenCossacks3</b></a><br><sub>anyalink99</sub></td><td>把电脑策略游戏《哥萨克 3》的闭源可执行文件完全逐字节还原，并重写成现代的 64 位开源引擎。</td></tr>
<tr><td><a href="https://github.com/dudhasch/ff7-pc-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/c/c2/Final_Fantasy_VII_Box_Art.jpg" width="160" alt="dudhasch/ff7-pc-decomp"></a></td><td><a href="https://github.com/dudhasch/ff7-pc-decomp"><b>ff7-pc-decomp</b></a><br><sub>dudhasch</sub></td><td>把1998年闭源PC版《最终幻想7》用C/C++从零重建，能用当年的编译工具链生成与原版逐字节一致的 ff7.exe。</td></tr>
<tr><td><a href="https://github.com/TheSaltySorcerer/bl2_decomp"><img src="https://opengraph.githubassets.com/1/TheSaltySorcerer/bl2_decomp" width="160" alt="TheSaltySorcerer/bl2_decomp"></a></td><td><a href="https://github.com/TheSaltySorcerer/bl2_decomp"><b>bl2_decomp</b></a><br><sub>TheSaltySorcerer</sub></td><td>社区项目，把闭源的《无主之地2》（PC版）从二进制还原成精确的 C++ 源码，能逐字节匹配原版。</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/touhou-reverse-engineering"><img src="https://opengraph.githubassets.com/1/N0zoM1z0/touhou-reverse-engineering" width="160" alt="N0zoM1z0/touhou-reverse-engineering"></a></td><td><a href="https://github.com/N0zoM1z0/touhou-reverse-engineering"><b>touhou-reverse-engineering</b></a><br><sub>N0zoM1z0</sub></td><td>以证据为先的东方 IDA 笔记，附运行时补丁实验</td></tr>
<tr><td><a href="https://github.com/OpenSCCT/scct-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/1/17/Tom_Clancy%27s_Splinter_Cell_-_Chaos_Theory_Coverart.png" width="160" alt="OpenSCCT/scct-decomp"></a></td><td><a href="https://github.com/OpenSCCT/scct-decomp"><b>scct-decomp</b></a><br><sub>OpenSCCT</sub></td><td>把闭源的《细胞分裂：混沌理论》（PC 和 PS2 版）还原成可读的 C/C++，编译出来的字节和原版一模一样。</td></tr>
<tr><td><a href="https://github.com/NightSightProductions/Wolfenstein-TOB-Recomp"><img src="images/badged/Wolfenstein-TOB-Recomp.webp" alt="Wolfenstein-TOB-Recomp (macOS)" width="160"></a></td><td><a href="https://github.com/NightSightProductions/Wolfenstein-TOB-Recomp"><b>Wolfenstein-TOB-Recomp</b></a></td><td>用静态重编译把闭源游戏《德军总部：旧血脉》做成能在 Apple Silicon 上原生运行的版本。</td></tr>
<tr><td><a href="https://github.com/deoka31/gp4-decomp"><img src="https://opengraph.githubassets.com/1/deoka31/gp4-decomp" width="160" alt="deoka31/gp4-decomp"></a></td><td><a href="https://github.com/deoka31/gp4-decomp"><b>gp4-decomp</b></a><br><sub>deoka31</sub></td><td>对 PC 赛车游戏《大奖赛 4》的汇编核心做了逐字节一致、带注释的还原。C++ 部分还没开始。</td></tr>
<tr><td><a href="https://github.com/sirgwain/stars-decompile"><img src="images/stars-decompile-og.png" width="160" alt="sirgwain/stars-decompile"></a></td><td><a href="https://github.com/sirgwain/stars-decompile"><b>stars-decompile</b></a><br><sub>sirgwain</sub></td><td>有人正在从二进制和调试符号里把老旧的 Windows Stars! 4X 策略游戏逆向出来，用现代 C 重写，让它能重新跑起来。</td></tr>
<tr><td></td><td><a href="https://github.com/aBothe/open-s4"><b>S4Rebuild</b></a></td><td>用C++重写了《工人物语4》原版主程序里的重要函数，让老游戏能在现代系统上跑得更稳，同时不改动原文件</td></tr>
<tr><td><a href="https://github.com/second-impressions/caesar2-reconstruction"><img src="https://opengraph.githubassets.com/1/second-impressions/caesar2-reconstruction" width="160" alt="second-impressions/caesar2-reconstruction"></a></td><td><a href="https://github.com/second-impressions/caesar2-reconstruction"><b>caesar2-reconstruction</b></a><br><sub>second-impressions</sub></td><td>从零重写了 1995 年的 DOS 城市建造游戏《凯撒二世》，编译后和原版二进制完全一致</td></tr>
<tr><td><a href="https://github.com/yamahuser/mhfz-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/4/48/Monster_Hunter_Frontier.jpg" width="160" alt="yamahuser/mhfz-decomp"></a></td><td><a href="https://github.com/yamahuser/mhfz-decomp"><b>mhfz-decomp</b></a><br><sub>yamahuser</sub></td><td>针对《怪物猎人边境Z》在线客户端的逆向工程：整理函数名、规格和辅助工具。不包含卡普空的原始代码。</td></tr>
<tr><td><a href="https://github.com/LuckyLuke00/sadx-decomp"><img src="images/sadx-decomp.png" width="160" alt="LuckyLuke00/sadx-decomp"></a></td><td><a href="https://github.com/LuckyLuke00/sadx-decomp"><b>sadx-decomp</b></a><br><sub>LuckyLuke00</sub></td><td>对闭源的 2014 年 Steam 版《索尼克大冒险 DX》进行的匹配反编译，目标是机器码逐字节一致。</td></tr>
<tr><td></td><td><a href="https://github.com/pivasik-decomp/postal2-decomp"><b>postal2-decomp</b></a><br><sub>pivasik-decomp</sub></td><td>对电脑游戏《Postal 2》进行非官方的匹配反编译。</td></tr>
<tr><td><a href="https://github.com/ComfyShorts/Carnage-Heart-EXA-Decomp"><img src="https://www.artdink.co.jp/japanese/title/che/img/product_umd.jpg" width="160" alt="ComfyShorts/Carnage-Heart-EXA-Decomp"></a></td><td><a href="https://github.com/ComfyShorts/Carnage-Heart-EXA-Decomp"><b>Carnage-Heart-EXA-Decomp</b></a><br><sub>ComfyShorts</sub></td><td>把闭源的 PSP 游戏《Carnage Heart EXA》反编译成源代码。需要自备转储。</td></tr>
<tr><td><a href="https://github.com/llesieur99/rac6-totd-decomp"><img src="https://opengraph.githubassets.com/2e9ba5d81ef90eb5397ec4e81d8def0d47faf828aaa2eaf8f7653e3565b6c597/llesieur99/rac6-totd-decomp" width="160" alt="llesieur99/rac6-totd-decomp"></a></td><td><a href="https://github.com/llesieur99/rac6-totd-decomp"><b>rac6-totd-decomp</b></a><br><sub>llesieur99</sub></td><td>把 PS3 游戏《瑞奇与叮当：未来 毁灭工具》的代码做匹配反编译，重写成与原二进制逐字节一致的 C 代码。</td></tr>
<tr><td></td><td><a href="https://github.com/Torisutan/rayman3-pc-decomp"><b>rayman3-pc-decomp</b></a><br><sub>Torisutan</sub></td><td>正在把闭源的《雷曼3：强盗入侵》PC 版还原成可读的 C 代码，目标是编译出和原版一模一样的可执行文件。</td></tr>
<tr><td><a href="https://github.com/awkto/deadly-tide-decomp"><img src="images/badged/awkto-deadly-tide-decomp.webp" alt="awkto/deadly-tide-decomp (Web / HTML5)" width="160"></a></td><td><a href="https://github.com/awkto/deadly-tide-decomp"><b>deadly-tide-decomp</b></a><br><sub>awkto</sub></td><td>对 1996 年闭源游戏《致命潮汐》做的逆向工程，以及用现代 WebAssembly 重写的实现。不包含任何原版游戏数据。</td></tr>
<tr><td><a href="https://github.com/Torisutan/racers2-pc-decomp"><img src="https://opengraph.githubassets.com/1/Torisutan/racers2-pc-decomp" width="160" alt="Torisutan/racers2-pc-decomp"></a></td><td><a href="https://github.com/Torisutan/racers2-pc-decomp"><b>racers2-pc-decomp</b></a><br><sub>Torisutan</sub></td><td>从零开始反编译闭源的电脑版《乐高赛车 2》，目标是重新编译后跟原版二进制完全一致。</td></tr>
<tr><td><a href="https://github.com/amritadyne/White-Knight-Chronicles-2-JP-Byte-Match"><img src="images/wkc2-jp-decomp-og.png" width="160" alt="amritadyne/White-Knight-Chronicles-2-JP-Byte-Match"></a></td><td><a href="https://github.com/amritadyne/White-Knight-Chronicles-2-JP-Byte-Match"><b>White-Knight-Chronicles-2-JP-Byte-Match</b></a><br><sub>amritadyne</sub></td><td>对原来闭源的日版 PS3 游戏《白骑士物语2》进行匹配反编译（最终补丁 1.15）。</td></tr>
<tr><td><a href="https://github.com/sushi-shi/homm4-decomp"><img src="https://opengraph.githubassets.com/1/sushi-shi/homm4-decomp" width="160" alt="sushi-shi/homm4-decomp"></a></td><td><a href="https://github.com/sushi-shi/homm4-decomp"><b>homm4-decomp</b></a><br><sub>sushi-shi</sub></td><td>对经典 PC 策略游戏《魔法门之英雄无敌 IV》做匹配反编译，从二进制还原出原始源码</td></tr>
<tr><td><a href="https://github.com/Maikiller/d3-decomp"><img src="https://opengraph.githubassets.com/1/Maikiller/d3-decomp" width="160" alt="Maikiller/d3-decomp"></a></td><td><a href="https://github.com/Maikiller/d3-decomp"><b>d3-decomp</b></a><br><sub>Maikiller</sub></td><td>把闭源的《暗黑破坏神 III》2.8.0 Windows 客户端逐函数反编译成可读的 C/C++，编译后能和原版字节完全一致。</td></tr>
<tr><td><a href="https://github.com/LostArtefacts/tr01"><img src="https://opengraph.githubassets.com/c3468ed1535c650ff7a109a6497529f084b0a6421f089b4a5fa835a2069a851a/LostArtefacts/tr01" width="160" alt="LostArtefacts/tr01"></a></td><td><a href="https://github.com/LostArtefacts/tr01"><b>tr01</b></a><br><sub>LostArtefacts</sub></td><td>对 1996 年 DOS 版《古墓丽影》做匹配反编译，让 C 和汇编能编译回原版 TOMB.EXE 的精确字节</td></tr>
<tr><td><a href="https://github.com/bmbelo87/decomp-it-up-Perfect-Collection"><img src="images/badged/bmbelo87-decomp-it-up-Perfect-Collection.webp" alt="bmbelo87/decomp-it-up-Perfect-Collection (Linux, macOS)" width="160"></a></td><td><a href="https://github.com/bmbelo87/decomp-it-up-Perfect-Collection"><b>decomp-it-up-Perfect-Collection</b></a><br><sub>bmbelo87</sub></td><td>从零用 C 重写了闭源的 DOS 版《Pump It Up Perfect Collection》（2000 年 PIU.EXE），玩起来和原版一样。</td></tr>
<tr><td></td><td><a href="https://github.com/Zekken01/prey-decomp"><b>prey-decomp</b></a><br><sub>Zekken01</sub></td><td>对2006年游戏《掠食》（Prey）的字节级匹配反编译，针对的是原闭源游戏的Mac i386版本。</td></tr>
<tr><td></td><td><a href="https://github.com/opensagadev/lij2"><b>lij2</b></a><br><sub>opensagadev</sub></td><td>把 PC 版《乐高印第安纳琼斯2：冒险继续》反编译成和原版匹配的代码。</td></tr>
<tr><td></td><td><a href="https://github.com/N0zoM1z0/th128"><b>th128</b></a><br><sub>N0zoM1z0</sub></td><td>把东方三月精（妖精大战争）的源码从零还原出来，让你可以用自己的游戏文件重新编译和研究。</td></tr>
<tr><td><a href="https://github.com/LostArtefacts/tr04"><img src="https://upload.wikimedia.org/wikipedia/en/a/aa/Tomb_Raider_-_The_Last_Revelation.png" width="160" alt="LostArtefacts/tr04"></a></td><td><a href="https://github.com/LostArtefacts/tr04"><b>tr04</b></a><br><sub>LostArtefacts</sub></td><td>对闭源Windows游戏《古墓丽影4：最后的启示》（1999）做匹配反编译。在Linux上用Wine和原版MSVC 6编译并验证。需要自备游戏。</td></tr>
<tr><td><a href="https://github.com/RangerXT/terminator-1991-decomp"><img src="https://opengraph.githubassets.com/1/RangerXT/terminator-1991-decomp" width="160" alt="RangerXT/terminator-1991-decomp"></a></td><td><a href="https://github.com/RangerXT/terminator-1991-decomp"><b>terminator-1991-decomp</b></a><br><sub>RangerXT</sub></td><td>一个免费开源的闭源《终结者》（1991年DOS游戏）完整C语言反编译。每个例程都在模拟器中对照原版验证过。不含游戏文件。</td></tr>
<tr><td></td><td><a href="https://github.com/vital101/crystal-caves"><b>Crystal Caves clean-room decomp</b></a></td><td>从零重写了 1991 年 Apogee 的共享版游戏《水晶洞穴》，做成纯 C 和 WebAssembly，逐帧和原版一致。</td></tr>
<tr><td></td><td><a href="https://github.com/b63691816-beep/Spore-Decomp"><b>Spore decompilation</b></a></td><td>社区项目，正在从二进制文件还原 2008 年游戏《孢子》的源代码，目标是做出能对上的 C++ 反编译。</td></tr>
<tr><td><a href="https://github.com/consolesplayingconsoles/crazy-taxi-naomi-decomp"><img src="images/crazy-taxi-naomi-og.png" width="160" alt="consolesplayingconsoles/crazy-taxi-naomi-decomp"></a></td><td><a href="https://github.com/consolesplayingconsoles/crazy-taxi-naomi-decomp"><b>crazy-taxi-naomi-decomp</b></a><br><sub>consolesplayingconsoles</sub></td><td>世嘉 NAOMI 街机游戏《疯狂出租车》的反编译项目，附带示例模组。用你自己的卡带构建，仓库里不含原版代码。</td></tr>
<tr><td></td><td><a href="https://github.com/N0zoM1z0/th18"><b>th18</b></a><br><sub>N0zoM1z0</sub></td><td>把东方虹龙洞（Touhou 18）原版日文 1.00a 的闭源程序重建成可编译的源代码</td></tr>
<tr><td></td><td><a href="https://github.com/consolesplayingconsoles/jet-set-radio-decomp"><b>jet-set-radio-decomp</b></a><br><sub>consolesplayingconsoles</sub></td><td>把闭源的《喷射电台》（Sega Dreamcast）完整反编译成可读源码。用自己的光盘构建。</td></tr>
<tr><td></td><td><a href="https://github.com/Byrgenwerth-Labs/sev2-decomp"><b>sev2-decomp</b></a><br><sub>Byrgenwerth-Labs</sub></td><td>把狙击精英V2的专用服务器做成逐函数匹配的反编译，C++ 重新编译后和原版二进制一样</td></tr>
<tr><td></td><td><a href="https://github.com/Shank-Mods/SonyDAS-Decomp"><b>SonyDAS-Decomp</b></a><br><sub>Shank-Mods</sub></td><td>用 AI 辅助反编译，把索尼老旧的 DOS 版显示器校准工具 SonyDAS 还原成可读的 C++，而且编译出来的机器码和原版一致</td></tr>
<tr><td><a href="https://github.com/maluramichael/re-funkflitzer"><img src="https://opengraph.githubassets.com/1/maluramichael/re-funkflitzer" width="160" alt="maluramichael/re-funkflitzer"></a></td><td><a href="https://github.com/maluramichael/re-funkflitzer"><b>re-funkflitzer</b></a><br><sub>maluramichael</sub></td><td>1999 年遥控赛车游戏《Funk-Flitzer》（又名 3-D Ultra Radio Control Racers）的开源 C++ 引擎和匹配反编译。需要自备游戏。</td></tr>
<tr><td><a href="https://github.com/opensagadev/lsw2"><img src="https://opengraph.githubassets.com/02da8b9300a202ecb5ee5cd67a0c2b0d01d877bf7ab2ef2baa82c4c9e67f082d/opensagadev/lsw2" width="160" alt="LEGO Star Wars II PC decomp"></a></td><td><a href="https://github.com/opensagadev/lsw2"><b>LEGO Star Wars II PC decomp</b></a></td><td>把 PC 版《乐高星球大战 II》做了逐字节匹配的反编译，源码能还原成原来的程序</td></tr>
<tr><td></td><td><a href="https://github.com/taumpp/moorhuhn-decomp"><b>moorhuhn-decomp</b></a><br><sub>taumpp</sub></td><td>把 1999 年经典 PC 射击游戏《 Moorhuhnjagd》反编译成能编译回原版机器码的 C 代码。</td></tr>
<tr><td></td><td><a href="https://github.com/Torisutan/club2-pc-decomp"><b>Midnight Club 2 PC decomp</b></a></td><td>把 2003 年 PC 赛车游戏《午夜俱乐部 2》反编译成能逐字节匹配原版的 C++ 源码。需要自备游戏。</td></tr>
<tr><td><a href="https://github.com/albovsky/nd-blackmoor-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/7/7e/Curse_of_Blackmoor_Manor_Coverart.png" width="160" alt="albovsky/nd-blackmoor-decomp"></a></td><td><a href="https://github.com/albovsky/nd-blackmoor-decomp"><b>nd-blackmoor-decomp</b></a><br><sub>albovsky</sub></td><td>把 PC 冒险游戏《南希·德鲁：布莱克摩尔庄园的诅咒》的可执行文件反编译重建成匹配的原生 C 代码，并提供 macOS ARM64 移植。</td></tr>
<tr><td><a href="https://github.com/smurflabs/league_decomp"><img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/d/d8/League_of_Legends_2019_vector.svg/960px-League_of_Legends_2019_vector.svg.png" width="160" alt="smurflabs/league_decomp"></a></td><td><a href="https://github.com/smurflabs/league_decomp"><b>league_decomp</b></a><br><sub>smurflabs</sub></td><td>把旧版《英雄联盟》客户端（4.20 补丁）的二进制还原成逐字节匹配的 C/C++ 源码。CC0 协议。</td></tr>
<tr><td><a href="https://github.com/Syn34/openTIT"><img src="https://upload.wikimedia.org/wikipedia/en/4/40/Sly_Cooper_-_Thieves_in_Time_Cover_Art.jpg" width="160" alt="Syn34/openTIT"></a></td><td><a href="https://github.com/Syn34/openTIT"><b>openTIT</b></a><br><sub>Syn34</sub></td><td>把 PS3 游戏《Sly Cooper: Thieves in Time》的代码还原成可读的 C++，目标是能在 PC 上编译运行。进度约 29%。没有游戏数据。</td></tr>
<tr><td><a href="https://github.com/biggestsonicfan/vf2-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/0/01/Virtua-fighter-2-box.jpg" width="160" alt="Virtua Fighter 2 decomp"></a></td><td><a href="https://github.com/biggestsonicfan/vf2-decomp"><b>Virtua Fighter 2 decomp</b></a></td><td>从零重写 Virtua Fighter 2 的干净室 C 代码，从世嘉 Model 2 的原始程序还原游戏逻辑。</td></tr>
<tr><td><a href="https://github.com/mdonaberger/hwh-decompiled"><img src="images/badged/Hollywood-High-decompiled.webp" alt="Hollywood High decompiled (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/mdonaberger/hwh-decompiled"><b>Hollywood High decompiled</b></a></td><td>面向保存的《好莱坞高中》（1996 教育游戏，Theatrix Interactive）反编译与静态重编译。可在现代系统原生运行。</td></tr>
<tr><td></td><td><a href="https://github.com/UniqueName54321/gd1recomp"><b>gd1recomp</b></a><br><sub>UniqueName54321</sub></td><td>把安卓版几何冲刺（Geometry Dash）1.0 的二进制还原成可验证的 C++ 源码，做到逐字节一致（不是可玩的移植版）。</td></tr>
<tr><td></td><td><a href="https://github.com/RobinDigitalPro/yr-1001-decomp"><b>yr-1001-decomp</b></a><br><sub>RobinDigitalPro</sub></td><td>把 Steam 版《命令与征服：尤里的复仇》1.001 的 exe 还原成可读的 C++ 源码，编译出来和原版逐字节一致。</td></tr>
<tr><td></td><td><a href="https://github.com/scarface-decomp/scarface_decomp"><b>Scarface: The World Is Yours decompilation</b></a></td><td>把 2006 年 PC 游戏《疤面煞星：你的世界》的原始 C/C++ 源码反编译出来，做到逐字节一致重建，方便改模和保存。</td></tr>
<tr><td><a href="https://github.com/zwaetschge/outlast-android"><img src="images/badged/zwaetschge-outlast-android.webp" alt="zwaetschge/outlast-android (Linux, Android)" width="160"></a></td><td><a href="https://github.com/zwaetschge/outlast-android"><b>outlast-android</b></a><br><sub>zwaetschge</sub></td><td>一款免费的安卓应用，能让原始的 Outlast 恐怖游戏（虚幻引擎 3 Linux 版）在 ARM 手机上原生运行，通过即时翻译代码实现。需要自己提供合法副本。</td></tr>
<tr><td></td><td><a href="https://github.com/Zekken01/prey95-decomp"><b>prey95-decomp</b></a><br><sub>Zekken01</sub></td><td>把 1995 年 Prey 的 DOS 原型（闭源 3D Realms 游戏）逐字节还原成可编译的源代码</td></tr>
<tr><td><a href="https://github.com/acortes085/faceoff-port-pc"><img src="images/badged/Face-Off-Amiga-to-PC-Port.webp" alt="Face-Off Amiga to PC Port (Windows)" width="160"></a></td><td><a href="https://github.com/acortes085/faceoff-port-pc"><b>Face-Off Amiga to PC Port</b></a></td><td>1991 年 Amiga 冰球游戏《Face-Off》的原生 Windows 移植版。68000 代码被用 C 重写，只模拟了必要的 Amiga 硬件（屏幕、Blitter、声音），看起来和听起来一样。</td></tr>
<tr><td></td><td><a href="https://github.com/rethiocantalt/DrugDealerSim1Decomp"><b>DrugDealerSim1Decomp</b></a><br><sub>rethiocantalt</sub></td><td>把闭源的《毒贩模拟器1》（UE4 PC 游戏）还原成可读的 C++ 源码，目标是逐字节匹配原二进制或行为一致</td></tr>
<tr><td></td><td><a href="https://github.com/SomeoneIsWorking/bl2-decomp"><b>Borderlands 2 decomp</b></a></td><td>《无主之地 2》Windows 版的逆向工程：符号映射、布局笔记和镜像验证。需要自备游戏安装。</td></tr>
<tr><td></td><td><a href="https://github.com/d4n3436/as2-decomp"><b>as2-decomp</b></a><br><sub>d4n3436</sub></td><td>对电脑游戏《Alien Shooter 2》进行匹配反编译。</td></tr>
<tr><td></td><td><a href="https://github.com/Shank-Mods/Rock-Raiders-Decomp"><b>Rock-Raiders-Decomp</b></a><br><sub>Shank-Mods</sub></td><td>对电脑游戏《Lego Rock Raiders》进行完整的字节匹配反编译。</td></tr>
<tr><td></td><td><a href="https://github.com/Madderose/hexplore-decomp"><b>Hexplore decomp</b></a></td><td>把 1998 年 PC 动作 RPG《Hexplore》以洁净室方式反编译成能逐字节匹配的源码。</td></tr>
</table>

</details>


#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/OpenRA/OpenRA"><img src="https://www.openra.net/images/news/20260222-generators.gif" width="160" alt="OpenRA/OpenRA"></a></td><td><a href="https://github.com/OpenRA/OpenRA"><b>OpenRA</b></a><br><sub>OpenRA</sub></td><td>为现代联机重建的经典命令与征服</td></tr>
<tr><td><a href="https://github.com/OpenRCT2/OpenRCT2"><img src="https://github.com/user-attachments/assets/fa893cc8-1484-4751-94be-4ead00a6c8f9" width="160" alt="OpenRCT2/OpenRCT2"></a></td><td><a href="https://github.com/OpenRCT2/OpenRCT2"><b>OpenRCT2</b></a><br><sub>OpenRCT2</sub></td><td>开源版过山车大亨 2，在现代系统上继续运行</td></tr>
<tr><td><a href="https://github.com/horizon-rust/horizon"><img src="images/horizon-cover.jpg" width="160" alt="horizon-rust/horizon"></a></td><td><a href="https://github.com/horizon-rust/horizon"><b>horizon</b></a><br><sub>horizon-rust</sub></td><td>用 Rust 从零重写的 Minecraft Java 版 26.3 免费开源版。能打开你已有的世界并遵循相同规则，用数百个测试与原版对比验证。使用 REA 工具检查 Java 字节码。</td></tr>
<tr><td><a href="https://github.com/SFTtech/openage"><img src="images/badged/SFTtech-openage.webp" alt="SFTtech/openage (Windows, macOS)" width="160"></a></td><td><a href="https://github.com/SFTtech/openage"><b>openage</b></a><br><sub>SFTtech</sub></td><td>帝国时代 2 及其他 RTS 的开源引擎重实现</td></tr>
<tr><td><a href="https://github.com/OpenTTD/OpenTTD"><img src="images/badged/OpenTTD-OpenTTD.webp" alt="OpenTTD/OpenTTD (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/OpenTTD/OpenTTD"><b>OpenTTD</b></a><br><sub>OpenTTD</sub></td><td>开源的运输大亨，至今仍在更新</td></tr>
<tr><td><a href="https://github.com/OpenMW/openmw"><img src="images/badged/OpenMW-openmw.webp" alt="OpenMW/openmw (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/OpenMW/openmw"><b>openmw</b></a><br><sub>OpenMW</sub></td><td>在现代开源引擎上玩晨风</td></tr>
<tr><td><a href="https://github.com/CorsixTH/CorsixTH"><img src="images/badged/CorsixTH-CorsixTH.webp" alt="CorsixTH/CorsixTH (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/CorsixTH/CorsixTH"><b>CorsixTH</b></a><br><sub>CorsixTH</sub></td><td>《主题医院》的开源重实现，可在现代系统上运行。需要原版游戏数据，不附带受版权保护的资源。</td></tr>
<tr><td><a href="https://github.com/Interkarma/daggerfall-unity"><img src="images/badged/Interkarma-daggerfall-unity.webp" alt="Interkarma/daggerfall-unity (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/Interkarma/daggerfall-unity"><b>daggerfall-unity</b></a><br><sub>Interkarma</sub></td><td>用 Unity 重现的匕首雨（读取你自己的游戏数据）</td></tr>
<tr><td><a href="https://github.com/scummvm/scummvm"><img src="https://www.scummvm.org/data/screenshots/prince/prince/prince_win_en_1_3_full.png" width="160" alt="scummvm/scummvm"></a></td><td><a href="https://github.com/scummvm/scummvm"><b>scummvm</b></a><br><sub>scummvm</sub></td><td>在几乎任何设备上玩经典点击冒险游戏</td></tr>
<tr><td><a href="https://github.com/OpenXcom/OpenXcom"><img src="images/badged/OpenXcom-OpenXcom.webp" alt="OpenXcom/OpenXcom (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/OpenXcom/OpenXcom"><b>OpenXcom</b></a><br><sub>OpenXcom</sub></td><td>在现代开源引擎上玩初代 UFO / X-COM</td></tr>
<tr><td><a href="https://github.com/perfect-dark-pc-port/perfect_dark"><img src="images/badged/perfect-dark-pc-port-perfect_dark.webp" alt="perfect-dark-pc-port/perfect_dark (Windows)" width="160"></a></td><td><a href="https://github.com/perfect-dark-pc-port/perfect_dark"><b>perfect_dark</b></a><br><sub>perfect-dark-pc-port</sub></td><td>在 PC 上原生运行完美黑暗（ROM 自备）</td></tr>
<tr><td><a href="https://github.com/ZeldaWWHDRecomp/ZeldaWWHDRecomp"><img src="images/badged/ZeldaWWHDRecomp-ZeldaWWHDRecomp.webp" alt="ZeldaWWHDRecomp/ZeldaWWHDRecomp (Windows)" width="160"></a></td><td><a href="https://github.com/ZeldaWWHDRecomp/ZeldaWWHDRecomp"><b>ZeldaWWHDRecomp</b></a><br><sub>ZeldaWWHDRecomp</sub></td><td>静态重编译项目，把《塞尔达传说：风之杖 HD》带到现代 PC 上。</td></tr>
<tr><td><a href="https://github.com/Try/OpenGothic"><img src="images/badged/Try-OpenGothic.webp" alt="Try/OpenGothic (Windows, Linux, macOS, Android)" width="160"></a></td><td><a href="https://github.com/Try/OpenGothic"><b>OpenGothic</b></a><br><sub>Try</sub></td><td>开源重写的《哥特王朝 2：夜之鸦》游戏引擎。</td></tr>
<tr><td><a href="https://github.com/dkfans/keeperfx"><img src="images/badged/dkfans-keeperfx.webp" alt="dkfans/keeperfx (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/dkfans/keeperfx"><b>keeperfx</b></a><br><sub>dkfans</sub></td><td>《地下城守护者》的开源重制与粉丝扩展，起步于反编译。需要原版游戏文件。</td></tr>
<tr><td><a href="https://github.com/JonathanDC64/Soulbrandt"><img src="images/badged/JonathanDC64-Soulbrandt.webp" alt="JonathanDC64/Soulbrandt (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/JonathanDC64/Soulbrandt"><b>Soulbrandt</b></a><br><sub>JonathanDC64</sub></td><td>把 2009 年 PS3 上的动作 RPG《Demon&#x27;s Souls》通过静态重编译做成原生 PC 版，不用模拟器就能跑。需要自备游戏。</td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+80)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/julianxhokaxhiu/FFNx"><img src="images/badged/julianxhokaxhiu-FFNx.webp" alt="julianxhokaxhiu/FFNx (Windows)" width="160"></a></td><td><a href="https://github.com/julianxhokaxhiu/FFNx"><b>FFNx</b></a><br><sub>julianxhokaxhiu</sub></td><td>PC 版 FF7/FF8 的现代驱动与 Mod 平台</td></tr>
<tr><td><a href="https://github.com/AksharDP/xc2-recomp"><img src="images/badged/AksharDP-xc2-recomp.webp" alt="AksharDP/xc2-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/AksharDP/xc2-recomp"><b>xc2-recomp</b></a><br><sub>AksharDP</sub></td><td>从零重写的任天堂Switch游戏《异度神剑2》的免费开源Windows原生版。用你自己的游戏dump静态重编译成原生程序，配Vulkan渲染器。</td></tr>
<tr><td><a href="https://github.com/soyjxck/dod3-recomp"><img src="images/badged/soyjxck-dod3-recomp.webp" alt="soyjxck/dod3-recomp (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/soyjxck/dod3-recomp"><b>dod3-recomp</b></a><br><sub>soyjxck</sub></td><td>把 PlayStation 3 游戏《龙背上的骑士 3》的代码静态重编译成可在 Windows、macOS 和 Linux 上原生运行的端口。需要自己提供美版游戏光盘或数字版以及补丁。</td></tr>
<tr><td><a href="https://github.com/slaterain/nv-rs"><img src="https://upload.wikimedia.org/wikipedia/commons/4/43/Free_depiction_of_the_Fallout_New_Vegas_Xbox_360_box_art_%28cropped%29.png" width="160" alt="nv-rs"></a></td><td><a href="https://github.com/slaterain/nv-rs"><b>nv-rs</b></a></td><td>用现代Rust从零重写闭源的辐射：新维加斯，尽量玩起来跟原版一模一样，但变成64位引擎。需要自己的游戏文件。</td></tr>
<tr><td><a href="https://github.com/tmcleroy/cps2recomp"><img src="images/badged/tmcleroy-cps2recomp.webp" alt="tmcleroy/cps2recomp (Windows)" width="160"></a></td><td><a href="https://github.com/tmcleroy/cps2recomp"><b>cps2recomp</b></a><br><sub>tmcleroy</sub></td><td>通过静态重编译做成的卡普空 CPS-2 街机游戏（街头霸王 Alpha 2 等）非官方原生 PC 移植版。需自备 ROM。</td></tr>
<tr><td><a href="https://github.com/pablocpas/OpenCMR2"><img src="images/badged/pablocpas-OpenCMR2.webp" alt="pablocpas/OpenCMR2 (Windows, Linux, macOS, Android)" width="160"></a></td><td><a href="https://github.com/pablocpas/OpenCMR2"><b>OpenCMR2</b></a><br><sub>pablocpas</sub></td><td>基于匹配反编译，把 2000 年闭源 PC 游戏《柯林麦克雷拉力赛 2.0》（Colin McRae Rally 2.0）做成现代多平台原生移植，用 SDL3 替换了老的 DirectX。需要自备游戏文件。</td></tr>
<tr><td><a href="https://github.com/BLSNCVS/Castlevania-Grimoire-of-Souls-Recomp"><img src="images/badged/icons/windows-macos.webp" alt="BLSNCVS/Castlevania-Grimoire-of-Souls-Recomp (Windows, macOS)"></a></td><td><a href="https://github.com/BLSNCVS/Castlevania-Grimoire-of-Souls-Recomp"><b>Castlevania-Grimoire-of-Souls-Recomp</b></a><br><sub>BLSNCVS</sub></td><td>把 Apple Arcade / macOS 版的《恶魔城：灵魂魔典》做成原生 Windows 程序，不用模拟器就能玩，需要自己的游戏文件。</td></tr>
<tr><td><a href="https://github.com/OpenIGI/OpenIGI"><img src="images/badged/OpenIGI-OpenIGI.webp" alt="OpenIGI/OpenIGI (Windows, Linux, macOS, Web / HTML5)" width="160"></a></td><td><a href="https://github.com/OpenIGI/OpenIGI"><b>OpenIGI</b></a><br><sub>OpenIGI</sub></td><td>用 C# 从零重写的 Project I.G.I. 和 I.G.I. 2 游戏引擎免费开源版。读取你自己正版游戏安装里的原版关卡和脚本，并加上现代渲染。</td></tr>
<tr><td><a href="https://github.com/fallout2-ce/fallout2-ce"><img src="images/badged/fallout2-ce-fallout2-ce.webp" alt="fallout2-ce/fallout2-ce (Windows, Linux, macOS, Android, iOS, Web / HTML5)" width="160"></a></td><td><a href="https://github.com/fallout2-ce/fallout2-ce"><b>fallout2-ce</b></a><br><sub>fallout2-ce</sub></td><td>在现代系统上玩辐射 2（读取你自己的游戏数据）</td></tr>
<tr><td><a href="https://github.com/bhuiyah/ff7-recomp-android"><img src="images/badged/bhuiyah-ff7-recomp-android.webp" alt="bhuiyah/ff7-recomp-android (Android)" width="160"></a></td><td><a href="https://github.com/bhuiyah/ff7-recomp-android"><b>ff7-recomp-android</b></a><br><sub>bhuiyah</sub></td><td>把闭源的《最终幻想 VII》Steam 版通过在设备上翻译 PC 可执行文件，做成原生安卓应用，带现代渲染器和模组支持，用自己的游戏文件。</td></tr>
<tr><td><a href="https://github.com/cheviman/outrunners-port"><img src="images/badged/cheviman-outrunners-port.webp" alt="cheviman/outrunners-port (Windows)" width="160"></a></td><td><a href="https://github.com/cheviman/outrunners-port"><b>outrunners-port</b></a><br><sub>cheviman</sub></td><td>基于逐字节匹配的 C 反编译，把 1992 年世嘉街机游戏《OutRunners》移植成原生 PC 和主机版本。需要自己提供 ROM。</td></tr>
<tr><td><a href="https://github.com/mr-finster/vf3-recomp"><img src="images/badged/mr-finster-vf3-recomp.webp" alt="mr-finster/vf3-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/mr-finster/vf3-recomp"><b>vf3-recomp</b></a><br><sub>mr-finster</sub></td><td>把 1996 年闭源的世嘉 Model 3 街机游戏《VR战士 3》（Virtua Fighter 3）的 PowerPC 程序静态重编译成原生 PC 代码，支持最高 6 倍分辨率和 120 帧。需要自备 ROM。</td></tr>
<tr><td><a href="https://github.com/loremipsum1077/NSD3Recomp"><img src="https://opengraph.githubassets.com/1/loremipsum1077/NSD3Recomp" width="160" alt="loremipsum1077/NSD3Recomp"></a></td><td><a href="https://github.com/loremipsum1077/NSD3Recomp"><b>NSD3Recomp</b></a><br><sub>loremipsum1077</sub></td><td>从反编译出的源码重新构建闭源的《暗黑破坏神III：永恒之战收藏版》（暴雪的动作角色扮演游戏），支持现代平台。</td></tr>
<tr><td><a href="https://github.com/psi29a/d2decomped"><img src="images/badged/psi29a-d2decomped.webp" alt="psi29a/d2decomped (Linux)" width="160"></a></td><td><a href="https://github.com/psi29a/d2decomped"><b>d2decomped</b></a><br><sub>psi29a</sub></td><td>从零重写了一个类似《暗黑破坏神2》的免费开源引擎，让你能在 Linux 等系统上原生玩这款经典游戏（需要自己的游戏文件）。</td></tr>
<tr><td><a href="https://github.com/gminustwo/RondoRecomp"><img src="images/badged/gminustwo-RondoRecomp.webp" alt="gminustwo/RondoRecomp (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/gminustwo/RondoRecomp"><b>RondoRecomp</b></a><br><sub>gminustwo</sub></td><td>把经典的 PC Engine 游戏《恶魔城：血之轮回》静态重编译成原生 Windows 或 Linux 程序，你提供自己的光盘镜像即可。支持倒带、存档和 RetroAchievements。</td></tr>
<tr><td><a href="https://github.com/axx0/Civ2-clone"><img src="https://opengraph.githubassets.com/7dfdf9294fa6d4c34a64ff75b01b2dbc9c07f2d8e17ecc743a1aadd801d6ba99/axx0/Civ2-clone" width="160" alt="axx0/Civ2-clone"></a></td><td><a href="https://github.com/axx0/Civ2-clone"><b>Civ2-clone</b></a><br><sub>axx0</sub></td><td>从零重写的免费开源《文明II》重制版，用 C# 写的策略游戏</td></tr>
<tr><td><a href="https://github.com/Mava-b/folklore-decomp"><img src="images/badged/Mava-b-folklore-decomp.webp" alt="Mava-b/folklore-decomp (Windows)" width="160"></a></td><td><a href="https://github.com/Mava-b/folklore-decomp"><b>folklore-decomp</b></a><br><sub>Mava-b</sub></td><td>把 2007 年 PS3 游戏《Folklore》静态重编译成可在 Windows 上原生运行的版本（支持 60 帧、超宽屏）</td></tr>
<tr><td><a href="https://github.com/bhuiyah/infamous2-recomp"><img src="images/badged/bhuiyah-infamous2-recomp.webp" alt="bhuiyah/infamous2-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/bhuiyah/infamous2-recomp"><b>infamous2-recomp</b></a><br><sub>bhuiyah</sub></td><td>把 PS3 上的《inFamous 2》游戏翻译成能直接在 Windows 电脑上跑的原生程序，不用模拟器。你需要自己有游戏光盘和更新。</td></tr>
<tr><td><a href="https://github.com/vahokif/I26"><img src="https://upload.wikimedia.org/wikipedia/en/b/b3/Interstate_%2776_Coverart.png" width="160" alt="vahokif/I26"></a></td><td><a href="https://github.com/vahokif/I26"><b>I26</b></a><br><sub>vahokif</sub></td><td>用 Godot 从零重写的 1997 年汽车战斗游戏 Interstate &#x27;76，支持现代画面和多人联机。</td></tr>
<tr><td><a href="https://github.com/Moxnatiy/OpenBattlefield2"><img src="images/badged/Moxnatiy-OpenBattlefield2.webp" alt="Moxnatiy/OpenBattlefield2 (Windows, macOS)" width="160"></a></td><td><a href="https://github.com/Moxnatiy/OpenBattlefield2"><b>OpenBattlefield2</b></a><br><sub>Moxnatiy</sub></td><td>战地 2 引擎的 C++20 净室重写（读取你自己的游戏）</td></tr>
<tr><td><a href="https://github.com/AsyncFinn/rook"><img src="https://opengraph.githubassets.com/1/AsyncFinn/rook" width="160" alt="AsyncFinn/rook"></a></td><td><a href="https://github.com/AsyncFinn/rook"><b>rook</b></a><br><sub>AsyncFinn</sub></td><td>Rust 写的 Roblox 兼容引擎，对照 Studio 测试</td></tr>
<tr><td><a href="https://github.com/Atlantean98/Alien-Trilogy-Remastered"><img src="images/badged/Alien-Trilogy-Remastered.webp" alt="Alien Trilogy: Remastered (Windows)" width="160"></a></td><td><a href="https://github.com/Atlantean98/Alien-Trilogy-Remastered"><b>Alien Trilogy: Remastered</b></a></td><td>从零重写的免费开源原生 Windows 版《异形三部曲》（1996 FPS），游戏逻辑从原可执行文件中还原。需自备 PS1 光盘。</td></tr>
<tr><td><a href="https://github.com/OpenReliant/openreliant"><img src="images/badged/OpenReliant-openreliant.webp" alt="OpenReliant/openreliant (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/OpenReliant/openreliant"><b>openreliant</b></a><br><sub>OpenReliant</sub></td><td>用现代电脑玩 2000 年的太空战斗游戏《星际航线》：从零重写的引擎，使用你自己的游戏文件，支持高分辨率和模组。</td></tr>
<tr><td></td><td><a href="https://github.com/fthomys/ReSettlered2"><b>ReSettlered2</b></a><br><sub>fthomys</sub></td><td>把《工人物语2：黄金版》静态重编译成带 SDL3 的原生 C 代码</td></tr>
<tr><td><a href="https://github.com/PQMarine/UnderworldRevisited"><img src="https://opengraph.githubassets.com/1/PQMarine/UnderworldRevisited" width="160" alt="PQMarine/UnderworldRevisited"></a></td><td><a href="https://github.com/PQMarine/UnderworldRevisited"><b>UnderworldRevisited</b></a><br><sub>PQMarine</sub></td><td>用 Unity 从零重写了 1992 年的经典地牢 RPG《Ultima Underworld: The Stygian Abyss》，可以用你自己的游戏数据完整游玩。</td></tr>
<tr><td><a href="https://github.com/Karlos-fr/fun-tracks-recomp-releases"><img src="images/badged/Karlos-fr-fun-tracks-recomp-releases.webp" alt="Karlos-fr/fun-tracks-recomp-releases (Windows, Android)" width="160"></a></td><td><a href="https://github.com/Karlos-fr/fun-tracks-recomp-releases"><b>fun-tracks-recomp-releases</b></a><br><sub>Karlos-fr</sub></td><td>闭源 1997 年游戏《Fun Tracks》的反编译与重编译多平台（Windows、Android）发布。需要原版游戏文件。</td></tr>
<tr><td><a href="https://github.com/oliverjessner/OpenEmperor"><img src="images/badged/oliverjessner-OpenEmperor.webp" alt="oliverjessner/OpenEmperor (macOS)" width="160"></a></td><td><a href="https://github.com/oliverjessner/OpenEmperor"><b>OpenEmperor</b></a><br><sub>oliverjessner</sub></td><td>从零重写的开源《皇帝：龙之崛起》城市建造游戏引擎，用 C++20 和 SDL3 写的干净室重实现，优先支持苹果芯片 macOS。需要自己的原版游戏数据。</td></tr>
<tr><td><a href="https://github.com/master4824/gta4-reversed"><img src="images/badged/icons/windows.webp" alt="master4824/gta4-reversed (Windows)"></a></td><td><a href="https://github.com/master4824/gta4-reversed"><b>gta4-reversed</b></a><br><sub>master4824</sub></td><td>从零重写《侠盗猎车手IV》（PC版）的C++20插件，注入真实游戏并逐个替换函数。需要自己拥有游戏副本。</td></tr>
<tr><td><a href="https://github.com/a-barzanti/ai-rebuilds"><img src="images/badged/icons/web.webp" alt="a-barzanti/ai-rebuilds (Web / HTML5)"></a></td><td><a href="https://github.com/a-barzanti/ai-rebuilds"><b>ai-rebuilds</b></a><br><sub>a-barzanti</sub></td><td>被遗弃的老游戏重回浏览器，不含任何原版文件</td></tr>
<tr><td><a href="https://github.com/nynjardin/motorstorm-apocalypse-recomp"><img src="images/badged/nynjardin-motorstorm-apocalypse-recomp.webp" alt="nynjardin/motorstorm-apocalypse-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/nynjardin/motorstorm-apocalypse-recomp"><b>motorstorm-apocalypse-recomp</b></a><br><sub>nynjardin</sub></td><td>用静态重编译把闭源的 PS3 版《摩托风暴：天启》变成可以在 Windows 上原生运行的程序（需自备光盘和固件）。</td></tr>
<tr><td><a href="https://github.com/PocketLucho/Virtua-Tennis---Recompilation"><img src="images/badged/PocketLucho-Virtua-Tennis---Recompilation.webp" alt="PocketLucho/Virtua-Tennis---Recompilation (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/PocketLucho/Virtua-Tennis---Recompilation"><b>Virtua-Tennis---Recompilation</b></a><br><sub>PocketLucho</sub></td><td>用静态重编译把街机《VR网球》和《VR网球2》（Sega NAOMI）做成能在 Windows 和 Linux 上原生运行的版本。需要自己的 ROM。</td></tr>
<tr><td><a href="https://github.com/ccbury/MGSPOStaticRecomp"><img src="images/badged/ccbury-MGSPOStaticRecomp.webp" alt="ccbury/MGSPOStaticRecomp (Windows)" width="160"></a></td><td><a href="https://github.com/ccbury/MGSPOStaticRecomp"><b>MGSPOStaticRecomp</b></a><br><sub>ccbury</sub></td><td>把 PSP 游戏《合金装备：掌上行动》静态重编译成原生 Windows 程序，不用模拟器就能跑。目前已经能进游戏。</td></tr>
<tr><td></td><td><a href="https://github.com/hruayala/openkami"><b>openkami</b></a><br><sub>hruayala</sub></td><td>从零重写的大神 HD 免费开源引擎，能直接跑你自己的正版 PC 版游戏文件，用 SDL3 做渲染。</td></tr>
<tr><td><a href="https://github.com/egeozcan/glasnost"><img src="images/badged/egeozcan-glasnost.webp" alt="egeozcan/glasnost (Web / HTML5)" width="160"></a></td><td><a href="https://github.com/egeozcan/glasnost"><b>glasnost</b></a><br><sub>egeozcan</sub></td><td>一个免费开源的洁净室引擎重制，让你用自己拥有的游戏文件在浏览器或桌面端玩《命令与征服：尤里的复仇》。</td></tr>
<tr><td><a href="https://github.com/mashed-reverse-engineering/MFL-recomp"><img src="images/badged/icons/windows.webp" alt="Mashed: Fully Loaded recomp (Windows)"></a></td><td><a href="https://github.com/mashed-reverse-engineering/MFL-recomp"><b>Mashed: Fully Loaded recomp</b></a></td><td>把 2004 年 PC 赛车游戏《Mashed: Fully Loaded》用可读的 C 重新编译出来，在现代 Windows 上能干净运行。</td></tr>
<tr><td><a href="https://github.com/sunkpoet-lang/SUNSET-RIDERS-RECOMP"><img src="images/badged/sunkpoet-lang-SUNSET-RIDERS-RECOMP.webp" alt="sunkpoet-lang/SUNSET-RIDERS-RECOMP (Windows)" width="160"></a></td><td><a href="https://github.com/sunkpoet-lang/SUNSET-RIDERS-RECOMP"><b>SUNSET-RIDERS-RECOMP</b></a><br><sub>sunkpoet-lang</sub></td><td>科乐美1991年街机《日落骑士》的实验性PC移植，支持四人本地游戏。完整静态重编译仍在进行中。自备ROM。</td></tr>
<tr><td><a href="https://github.com/ectrc/dishonoredrecompiled"><img src="images/badged/ectrc-dishonoredrecompiled.webp" alt="ectrc/dishonoredrecompiled (Windows)" width="160"></a></td><td><a href="https://github.com/ectrc/dishonoredrecompiled"><b>dishonoredrecompiled</b></a><br><sub>ectrc</sub></td><td>用Claude AI代理从原版Win32可执行文件重建了2012年PC游戏《耻辱》（Dishonored），能进主菜单并玩开头任务；需要你自己拥有的游戏文件。</td></tr>
<tr><td><a href="https://github.com/RetroWave64/re3-recomp"><img src="images/badged/icons/windows-android.webp" alt="RetroWave64/re3-recomp (Windows, Android)"></a></td><td><a href="https://github.com/RetroWave64/re3-recomp"><b>re3-recomp</b></a><br><sub>RetroWave64</sub></td><td>把 PC 版《生化危机 3》通过静态重编译做成能在安卓上原生运行的程序</td></tr>
<tr><td><a href="https://github.com/tallowmere/free-heroes4"><img src="https://upload.wikimedia.org/wikipedia/en/c/cc/Heroes_of_Might_and_Magic_IV_box.jpg" width="160" alt="tallowmere/free-heroes4"></a></td><td><a href="https://github.com/tallowmere/free-heroes4"><b>free-heroes4</b></a><br><sub>tallowmere</sub></td><td>英雄无敌 IV 的 C++23 新引擎（读取你的 GOG 文件）</td></tr>
<tr><td><a href="https://github.com/Decomp-And-Recomp/Call-Of-Mini-Squad"><img src="images/badged/icons/windows.webp" alt="Call of Mini Squad (Windows)"></a></td><td><a href="https://github.com/Decomp-And-Recomp/Call-Of-Mini-Squad"><b>Call of Mini Squad</b></a></td><td>把 Call of Mini Squad 重新编译成 Unity 项目，让它能在 PC 上运行和修改。</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th08-web"><img src="images/badged/N0zoM1z0-th08-web.webp" alt="N0zoM1z0/th08-web (Web / HTML5)" width="160"></a></td><td><a href="https://github.com/N0zoM1z0/th08-web"><b>th08-web</b></a><br><sub>N0zoM1z0</sub></td><td>在浏览器里玩永夜抄，基于 th08 重建</td></tr>
<tr><td><a href="https://github.com/ucodia/desktop-games-nostalgia"><img src="images/badged/ucodia-desktop-games-nostalgia.webp" alt="ucodia/desktop-games-nostalgia (macOS, Web / HTML5)" width="160"></a></td><td><a href="https://github.com/ucodia/desktop-games-nostalgia"><b>desktop-games-nostalgia</b></a><br><sub>ucodia</sub></td><td>再砸一次桌面：Gemtree 2000 年的小玩具登上 macOS 和网页</td></tr>
<tr><td></td><td><a href="https://github.com/FrankHardman/Recompiled-At-Dawn"><b>Recompiled-At-Dawn</b></a><br><sub>FrankHardman</sub></td><td>把 PS3 上的《战神：起源合集》（奥林匹斯之链 + 斯巴达之魂）静态重编译成原生 Windows x64 版。需要自己的解密光盘。</td></tr>
<tr><td><a href="https://github.com/Linkatplug/DoubleTroubleRecomp"><img src="images/badged/icons/windows.webp" alt="Linkatplug/DoubleTroubleRecomp (Windows)"></a></td><td><a href="https://github.com/Linkatplug/DoubleTroubleRecomp"><b>DoubleTroubleRecomp</b></a><br><sub>Linkatplug</sub></td><td>把 1996 年的 DOS 冒险游戏《Bud Tucker in Double Trouble》静态重编译成原生 C 代码，支持 HD/4K 和模组（需要自己的游戏副本）。</td></tr>
<tr><td><a href="https://github.com/OpenRsG/GunZRs"><img src="images/badged/OpenRsG-GunZRs.webp" alt="OpenRsG/GunZRs (Windows, Linux, Web / HTML5)" width="160"></a></td><td><a href="https://github.com/OpenRsG/GunZRs"><b>GunZRs</b></a><br><sub>OpenRsG</sub></td><td>GunZ：The Duel 用 Rust + Bevy 重生</td></tr>
<tr><td><a href="https://github.com/XDD0043/dotd-decomp"><img src="images/badged/XDD0043-dotd-decomp.webp" alt="XDD0043/dotd-decomp (Windows, Web / HTML5)" width="160"></a></td><td><a href="https://github.com/XDD0043/dotd-decomp"><b>dotd-decomp</b></a><br><sub>XDD0043</sub></td><td>把 PS3 上的《神龙战士：黎明巨龙》从零重做成行为完全一样的免费版本，可以在 Windows 或网页浏览器里运行。</td></tr>
<tr><td><a href="https://github.com/matrixblad77/mtg-dreamcast-recomp-alpha"><img src="images/badged/matrixblad77-mtg-dreamcast-recomp-alpha.webp" alt="matrixblad77/mtg-dreamcast-recomp-alpha (Windows)" width="160"></a></td><td><a href="https://github.com/matrixblad77/mtg-dreamcast-recomp-alpha"><b>mtg-dreamcast-recomp-alpha</b></a><br><sub>matrixblad77</sub></td><td>通过静态重编译，把闭源的 Dreamcast 版《万智牌》做成早期 Windows 可运行版本。</td></tr>
<tr><td></td><td><a href="https://github.com/DarkArshyn/reJade"><b>reJade</b></a><br><sub>DarkArshyn</sub></td><td>从零重写育碧 Jade 引擎的开源实现，让《波斯王子：时之砂》等经典游戏能在现代系统上运行，不再依赖原来的闭源引擎。</td></tr>
<tr><td><a href="https://github.com/maluramichael/re-sacredgold"><img src="https://opengraph.githubassets.com/1/maluramichael/re-sacredgold" width="160" alt="Sacred Gold reimplementation"></a></td><td><a href="https://github.com/maluramichael/re-sacredgold"><b>Sacred Gold reimplementation</b></a></td><td>从零重写的开源 C++ 引擎，重新实现闭源动作 RPG《圣域：黄金版》，读取并运行原游戏数据文件。</td></tr>
<tr><td><a href="https://github.com/LoptrGit/rayman2-dc-port"><img src="images/badged/icons/windows.webp" alt="LoptrGit/rayman2-dc-port (Windows)"></a></td><td><a href="https://github.com/LoptrGit/rayman2-dc-port"><b>rayman2-dc-port</b></a><br><sub>LoptrGit</sub></td><td>把 Dreamcast 版《雷曼2：大逃亡》静态重编译成原生 Windows 程序</td></tr>
<tr><td><a href="https://github.com/Buyukcaglar/worms-united"><img src="images/badged/icons/windows.webp" alt="Buyukcaglar/worms-united (Windows)"></a></td><td><a href="https://github.com/Buyukcaglar/worms-united"><b>worms-united</b></a><br><sub>Buyukcaglar</sub></td><td>把 1996 年闭源 DOS 游戏《Worms United》通过静态重编译做成原生 64 位 Windows 程序。需要自备游戏。</td></tr>
<tr><td><a href="https://github.com/albertoha94/Rust.Recomp.RE4"><img src="images/badged/albertoha94-Rust.Recomp.RE4.webp" alt="albertoha94/Rust.Recomp.RE4 (Windows, iOS)" width="160"></a></td><td><a href="https://github.com/albertoha94/Rust.Recomp.RE4"><b>Rust.Recomp.RE4</b></a><br><sub>albertoha94</sub></td><td>把 iOS 版《生化危机 4》的 ARM 机器码静态重编译，做成能在电脑上原生运行的版本。</td></tr>
<tr><td><a href="https://github.com/tuunanet/rea-ski-or-die-reconstruction"><img src="https://raw.githubusercontent.com/tuunanet/rea-ski-or-die-reconstruction/main/docs/snowball-war.gif" width="160" alt="tuunanet/rea-ski-or-die-reconstruction"></a></td><td><a href="https://github.com/tuunanet/rea-ski-or-die-reconstruction"><b>rea-ski-or-die-reconstruction</b></a><br><sub>tuunanet</sub></td><td>Ski or Die 的雪球大战，用 Rust + SDL2 重做（素材自备）</td></tr>
<tr><td><a href="https://github.com/NostalgiaRealm/A2-Racer-4"><img src="images/badged/icons/web.webp" alt="NostalgiaRealm/A2-Racer-4 (Web / HTML5)"></a></td><td><a href="https://github.com/NostalgiaRealm/A2-Racer-4"><b>A2-Racer-4</b></a><br><sub>NostalgiaRealm</sub></td><td>闭源游戏《A2 赛车 4》（Davilex，2000）的浏览器和桌面移植版。游戏的 x86 代码被重编译成了 WebAssembly，菜单是手写重做的。</td></tr>
<tr><td><a href="https://github.com/simonizer2409/EverybodysTennis-Recomp"><img src="images/badged/simonizer2409-EverybodysTennis-Recomp.webp" alt="simonizer2409/EverybodysTennis-Recomp (Windows)" width="160"></a></td><td><a href="https://github.com/simonizer2409/EverybodysTennis-Recomp"><b>EverybodysTennis-Recomp</b></a><br><sub>simonizer2409</sub></td><td>把 PSP 游戏《大家一起打网球》（北美叫 Hot Shots Tennis）变成能在 Windows 上直接运行的程序，支持更高分辨率和本地双人对战。需要自己的光盘镜像。</td></tr>
<tr><td><a href="https://github.com/open-conche/OpenConche"><img src="https://upload.wikimedia.org/wikipedia/en/7/7d/Chocolatier_logo_big_splash.jpg" width="160" alt="open-conche/OpenConche"></a></td><td><a href="https://github.com/open-conche/OpenConche"><b>OpenConche</b></a><br><sub>open-conche</sub></td><td>从零重写的免费开源引擎，能在现代电脑上运行那些闭源的巧克力商人经营游戏《Chocolatier》系列。你需要自己准备原版游戏资源。</td></tr>
<tr><td><a href="https://github.com/pedryvo/comanche3-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/7/73/Comanche_3.jpg" width="160" alt="pedryvo/comanche3-decomp"></a></td><td><a href="https://github.com/pedryvo/comanche3-decomp"><b>comanche3-decomp</b></a><br><sub>pedryvo</sub></td><td>对闭源DOS游戏《科曼奇3》做逆向工程，并用现代免费Rust从零重写了一个可玩的引擎。MVP已经能加载原版地形并飞行训练任务。需要自备游戏数据。</td></tr>
<tr><td><a href="https://github.com/ErikBergamim/ben10-vilgax-attacks-recomp"><img src="images/badged/icons/linux.webp" alt="ErikBergamim/ben10-vilgax-attacks-recomp (Linux)"></a></td><td><a href="https://github.com/ErikBergamim/ben10-vilgax-attacks-recomp"><b>ben10-vilgax-attacks-recomp</b></a><br><sub>ErikBergamim</sub></td><td>实验性地把《Ben 10：异形力量 – Vilgax 攻击》静态重编译成原生 Linux 程序（需要自己提供游戏文件）。</td></tr>
<tr><td><a href="https://github.com/Vorlain/PhantasyStarPortable-Recomp"><img src="images/badged/icons/windows.webp" alt="Vorlain/PhantasyStarPortable-Recomp (Windows)"></a></td><td><a href="https://github.com/Vorlain/PhantasyStarPortable-Recomp"><b>PhantasyStarPortable-Recomp</b></a><br><sub>Vorlain</sub></td><td>把 PSP 游戏《梦幻之星 Portable》1 和 2 通过静态重编译做成原生 PC 程序</td></tr>
<tr><td><a href="https://github.com/YuutaTsubasa/MarbleKnightsRecompiled"><img src="images/badged/icons/windows.webp" alt="YuutaTsubasa/MarbleKnightsRecompiled (Windows)"></a></td><td><a href="https://github.com/YuutaTsubasa/MarbleKnightsRecompiled"><b>MarbleKnightsRecompiled</b></a><br><sub>YuutaTsubasa</sub></td><td>把闭源的 Apple Arcade 游戏《Marble Knights》（Unity IL2CPP，iOS ARM64）静态重编译成原生 Windows 版本。需要自备游戏文件，不含任何游戏数据。</td></tr>
<tr><td><a href="https://github.com/kejoat/open-atrain4"><img src="https://opengraph.githubassets.com/1/kejoat/open-atrain4" width="160" alt="kejoat/open-atrain4"></a></td><td><a href="https://github.com/kejoat/open-atrain4"><b>open-atrain4</b></a><br><sub>kejoat</sub></td><td>对 1995 年闭源 DOS 铁路模拟游戏《A列车 IV》进行开源逆向和现代化重写。</td></tr>
<tr><td></td><td><a href="https://github.com/davetha/Open82"><b>Open82</b></a><br><sub>davetha</sub></td><td>用 Rust 从零重写了一个类似 1999 年车辆对战游戏《Interstate &#x27;82》的免费开源引擎，还支持通过 WebAssembly 在浏览器里运行。需要自备游戏文件。</td></tr>
<tr><td><a href="https://github.com/saintiron82/macross30-recomp"><img src="images/badged/saintiron82-macross30-recomp.webp" alt="saintiron82/macross30-recomp (Windows)" width="160"></a></td><td><a href="https://github.com/saintiron82/macross30-recomp"><b>macross30-recomp</b></a><br><sub>saintiron82</sub></td><td>把 2013 年 PS3 上的《Macross 30: Voices across the Galaxy》通过静态重编译做成 Windows 版。需要自备 ISO。</td></tr>
<tr><td></td><td><a href="https://github.com/Plastic-time/System35-rs"><b>System35-rs</b></a><br><sub>Plastic-time</sub></td><td>用 Rust 从零重写的 AliceSoft System 3.5 视觉小说引擎，可以运行原版游戏（需要自己提供游戏文件）。</td></tr>
<tr><td></td><td><a href="https://github.com/CodaLilitari/OpenHellbender"><b>OpenHellbender</b></a><br><sub>CodaLilitari</sub></td><td>从零重写了一个类似 1996 年闭源游戏 Hellbender 的免费开源现代版</td></tr>
<tr><td><a href="https://github.com/maluramichael/re-freelancer"><img src="images/badged/icons/windows-macos.webp" alt="maluramichael/re-freelancer (Windows, macOS)"></a></td><td><a href="https://github.com/maluramichael/re-freelancer"><b>re-freelancer</b></a><br><sub>maluramichael</sub></td><td>从零重写的引擎，让你用自己的《自由空间》（Freelancer，2003）游戏文件在现代 Windows 上玩这款太空模拟游戏。</td></tr>
<tr><td></td><td><a href="https://github.com/RedMadKnight/sablewood"><b>sablewood</b></a><br><sub>RedMadKnight</sub></td><td>用 Godot 从零写的非官方离线单机暗黑破坏神4引擎，方便你改自己的游戏文件。</td></tr>
<tr><td></td><td><a href="https://github.com/ZoliQua/Prehistorik-2-Reboot"><b>Prehistorik-2-Reboot</b></a><br><sub>ZoliQua</sub></td><td>把 1993 年的 DOS 游戏《Prehistorik 2》做成了可以在 macOS 和浏览器里玩的免费开源移植版。需要自备游戏数据。</td></tr>
<tr><td></td><td><a href="https://github.com/jeremybris/Afrika-PS3-Recompiled"><b>Afrika PS3 Recompiled</b></a></td><td>通过静态重编译把 PlayStation 3 摄影狩猎游戏《Afrika》变成能直接在 Windows 上跑的非官方原生程序。需要自备游戏。</td></tr>
<tr><td><a href="https://github.com/carlhako/keen-clone"><img src="images/badged/carlhako-keen-clone.webp" alt="carlhako/keen-clone (Linux)" width="160"></a></td><td><a href="https://github.com/carlhako/keen-clone"><b>keen-clone</b></a><br><sub>carlhako</sub></td><td>用 REA + Ghidra 函数级还原的 Commander Keen 1 原生 Linux/SDL2 重实现</td></tr>
<tr><td></td><td><a href="https://github.com/NathanKanaeru/samp-client-re"><b>samp-client-re</b></a><br><sub>NathanKanaeru</sub></td><td>用 REA/Ghidra 恢复架构的 SA-MP 0.3.DL-R1 clean-room 客户端重实现</td></tr>
<tr><td><a href="https://github.com/thepoprock/mudbrick"><img src="images/badged/thepoprock-mudbrick.webp" alt="thepoprock/mudbrick (Web / HTML5)" width="160"></a></td><td><a href="https://github.com/thepoprock/mudbrick"><b>mudbrick</b></a><br><sub>thepoprock</sub></td><td>从零开始、清洁室方式重写的免费开源浏览器版《文明2》（1996 年闭源经典）。用 TypeScript 写，MIT 协议。</td></tr>
<tr><td><a href="https://github.com/demerest/boogerman-pc"><img src="images/badged/demerest-boogerman-pc.webp" alt="demerest/boogerman-pc (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/demerest/boogerman-pc"><b>boogerman-pc</b></a><br><sub>demerest</sub></td><td>把闭源的 Mega Drive 游戏《Boogerman》通过静态重编译做成原生 PC / Steam Deck 版。需要自备转储。</td></tr>
<tr><td></td><td><a href="https://github.com/maximo1400/RobinHood"><b>Robin Hood: The Legend of Sherwood</b></a></td><td>用 Rust 从零重写了一个类似《罗宾汉：舍伍德传奇》（2002）的开源游戏引擎，需要你自己提供原版游戏数据才能玩。</td></tr>
<tr><td></td><td><a href="https://github.com/darkuni/mrdo-arcade"><b>Mr. Do!+ native port</b></a></td><td>把 1982 年街机游戏《嘟嘟先生》（Mr. Do!）做成原生 Go 程序，直接跑原版 ROM，还加了宽屏布局和侧边统计面板。</td></tr>
<tr><td><a href="https://github.com/eendor/battle-realms-recomp"><img src="images/badged/icons/windows-android.webp" alt="eendor/battle-realms-recomp (Windows, Android)"></a></td><td><a href="https://github.com/eendor/battle-realms-recomp"><b>battle-realms-recomp</b></a><br><sub>eendor</sub></td><td>把闭源的 PC 游戏《战神》（Battle Realms）通过代码翻译变成能在安卓上跑的原生程序</td></tr>
<tr><td><a href="https://github.com/zwaetschge/assassins-creed-revelations-android"><img src="images/badged/icons/android.webp" alt="zwaetschge/assassins-creed-revelations-android (Android)"></a></td><td><a href="https://github.com/zwaetschge/assassins-creed-revelations-android"><b>assassins-creed-revelations-android</b></a><br><sub>zwaetschge</sub></td><td>把闭源的 PC 游戏《刺客信条：启示录》通过洁净室惰性 JIT 和静态重编译做成能在 Android 上原生运行的应用。需要自己的 Steam 副本。</td></tr>
<tr><td></td><td><a href="https://github.com/roxas458/XRay-Rust"><b>XRay-Rust</b></a><br><sub>roxas458</sub></td><td>用 Rust 从零重写《潜行者》（S.T.A.L.K.E.R.）三部曲使用的 X-Ray 引擎，目标是在现代平台上运行这些游戏。</td></tr>
<tr><td></td><td><a href="https://github.com/ADHD-TISM/Kingdom-Hearts-Recomp"><b>Kingdom Hearts Recomp</b></a></td><td>通过静态重编译把 PlayStation 2 游戏《王国之心》变成能直接在 Windows 上跑的原生程序。目前能玩到第一个存档点。需要自备光盘。</td></tr>
<tr><td><a href="https://github.com/Ald3b4r4n/Etheria"><img src="https://opengraph.githubassets.com/1/Ald3b4r4n/Etheria" width="160" alt="Ald3b4r4n/Etheria"></a></td><td><a href="https://github.com/Ald3b4r4n/Etheria"><b>Etheria</b></a><br><sub>Ald3b4r4n</sub></td><td>《战神战争3》引擎的原生安卓和 Windows 重写，从零用 C++20 和 Vulkan 写成，支持 AMD FSR、触控和模组。需自备游戏数据</td></tr>
</table>

</details>


#### 静态重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/MormonFTP-hub/gt5-recomp"><img src="https://opengraph.githubassets.com/288de9bedcbbe4cc4a4e8c1dc84aa94bb01469bff7f803004d9bdc583b44d887/MormonFTP-hub/gt5-recomp" width="160" alt="MormonFTP-hub/gt5-recomp"></a></td><td><a href="https://github.com/MormonFTP-hub/gt5-recomp"><b>gt5-recomp</b></a><br><sub>MormonFTP-hub</sub></td><td>把 PS3 赛车游戏《GT赛车5》的代码静态重编译成原生 PC 端口，用自己的光盘就能在更高分辨率和帧率下玩。</td></tr>
<tr><td><a href="https://github.com/NoRain211/doa2u-re"><img src="https://opengraph.githubassets.com/4ac4d7696116f0e89c3a08b4c38e60fe3da9b2cd43a796979ee8e5cc126d21ce/NoRain211/doa2u-re" width="160" alt="NoRain211/doa2u-re"></a></td><td><a href="https://github.com/NoRain211/doa2u-re"><b>doa2u-re</b></a><br><sub>NoRain211</sub></td><td>把原版 Xbox 的格斗游戏《死或生 2 终极版》通过静态重编译做成原生 Windows 程序，拥有光盘的话就能直接玩，不用模拟器。</td></tr>
<tr><td></td><td><a href="https://github.com/Simon3Sarkis/resistance-fall-of-man-pc-recomp"><b>resistance-fall-of-man-pc-recomp</b></a><br><sub>Simon3Sarkis</sub></td><td>把原来的 PS3 游戏《Resistance: Fall of Man》用静态重编译做成了不用模拟器就能在电脑上原生运行的版本，还加了高帧率和超分辨率等现代功能。需要自备游戏文件。</td></tr>
<tr><td></td><td><a href="https://github.com/mathewdouglas/Project-Tourline-5"><b>Project-Tourline-5</b></a><br><sub>mathewdouglas</sub></td><td>把 PS3 赛车游戏《GT赛车5》做成能在电脑上原生跑的版本，支持 60 帧、DLSS/FSR 和实验性硬件光追。需要自备光盘。</td></tr>
<tr><td></td><td><a href="https://github.com/zer0ducksgiven/Gran-Turismo-4-ReGPU"><b>Gran Turismo 4 ReGPU</b></a></td><td>把《GT赛车4》的反编译代码编译成原生 Windows 程序，并用 Direct3D 12 替换 PS2 硬件，自己带光盘就能玩。</td></tr>
<tr><td></td><td><a href="https://github.com/davidptrssvea/HOTD4-recomp"><b>HOTD4-recomp</b></a><br><sub>davidptrssvea</sub></td><td>把街机光枪射击游戏《死亡之屋4》静态重编译成可在 PC 上运行的版本，还加了奖杯、章节选择、Sinden 光枪和 4K 支持（需要自己的 ROM）。</td></tr>
<tr><td><a href="https://github.com/davidptrssvea/OutRun-2-SP-SDX-Recomp"><img src="https://opengraph.githubassets.com/1/davidptrssvea/OutRun-2-SP-SDX-Recomp" width="160" alt="davidptrssvea/OutRun-2-SP-SDX-Recomp"></a></td><td><a href="https://github.com/davidptrssvea/OutRun-2-SP-SDX-Recomp"><b>OutRun-2-SP-SDX-Recomp</b></a><br><sub>davidptrssvea</sub></td><td>把街机经典赛车《OutRun 2 SP SDX》重编译成能在 Windows 上玩的版本，支持分屏等现代功能（需要自备街机文件）</td></tr>
<tr><td></td><td><a href="https://github.com/PepperBelly01/RS3-XBERecomp"><b>Rainbow Six 3 and Black Arrow XBE Recomp</b></a></td><td>把原版 Xbox 的《彩虹六号3》和《黑箭》在电脑上原生运行，支持更高分辨率和现代功能。代码是从你自己拥有的 Xbox 游戏文件翻译过来的。</td></tr>
<tr><td><a href="https://github.com/ogdanimal/FFDimensions-Recomp"><img src="images/ffdimensions-recomp-og.png" width="160" alt="ogdanimal/FFDimensions-Recomp"></a></td><td><a href="https://github.com/ogdanimal/FFDimensions-Recomp"><b>FFDimensions-Recomp</b></a><br><sub>ogdanimal</sub></td><td>通过静态重编译，把原来闭源的安卓游戏《最终幻想维度》做成能在 Windows、Linux、macOS 上原生运行的版本。需要你自己准备游戏。</td></tr>
<tr><td></td><td><a href="https://github.com/PabloVSouza/typex2-recomp"><b>typex2-recomp</b></a><br><sub>PabloVSouza</sub></td><td>把泰东 Type X / Type X2 街机游戏重编译成能在安卓平板、Mac 等设备上原生运行的程序，不需要模拟器。需要自备游戏文件。</td></tr>
<tr><td></td><td><a href="https://github.com/klark231/ge3-recomp"><b>ge3-recomp</b></a><br><sub>klark231</sub></td><td>为《噬神者3》重写它依赖的主机系统部分，让游戏自己的代码能在安卓手机上直接跑。需要自备游戏文件。</td></tr>
<tr><td></td><td><a href="https://github.com/KG2G/ghostsquad-recomp"><b>Ghost Squad Recomp</b></a></td><td>在 Windows 或 Linux 上原生玩街机光枪游戏《幽灵小队》（Sega Chihiro），支持宽屏、更高分辨率和现代光枪/手柄。不包含任何游戏数据。</td></tr>
<tr><td></td><td><a href="https://github.com/Jauidev/halo4recomp"><b>halo4recomp</b></a><br><sub>Jauidev</sub></td><td>把 Xbox 360 上的《光环4》做成能在安卓手机上直接跑的原生应用，自带 Vulkan 画面。需要自备游戏文件。</td></tr>
<tr><td></td><td><a href="https://github.com/MDashK/Daytona-USA-PC-Recomp"><b>Daytona-USA-PC-Recomp</b></a><br><sub>MDashK</sub></td><td>把老旧的 Windows 95 版《Daytona USA》（土星赛车游戏的 PC 移植版）用静态重编译做成能在现代电脑、PS Vita 和 Xbox 360 上原生运行的版本。需要自备游戏。</td></tr>
<tr><td></td><td><a href="https://github.com/hcc35980-ai/FASTRMX-Recomp"><b>FASTRMX-Recomp</b></a><br><sub>hcc35980-ai</sub></td><td>把 Switch 竞速游戏《FAST RMX》翻译成能在 Windows 上高分辨率直接运行的程序。需要自备游戏文件。</td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+25)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/rages4calm/g-nome-recomp"><img src="images/g-nome-recomp-og.png" width="160" alt="rages4calm/g-nome-recomp"></a></td><td><a href="https://github.com/rages4calm/g-nome-recomp"><b>g-nome-recomp</b></a><br><sub>rages4calm</sub></td><td>把 1997 年闭源的电脑机甲游戏《G-Nome》重新编译成能在现代 Windows 上原生运行的版本，支持更好画质和多人联机。需要你自己准备光盘。</td></tr>
<tr><td><a href="https://github.com/Torisutan/flatout-pc-sdl"><img src="https://opengraph.githubassets.com/1/Torisutan/flatout-pc-sdl" width="160" alt="Torisutan/flatout-pc-sdl"></a></td><td><a href="https://github.com/Torisutan/flatout-pc-sdl"><b>flatout-pc-sdl</b></a><br><sub>Torisutan</sub></td><td>基于反编译成果，用 SDL3 把 2004 年 PC 赛车游戏《FlatOut》做成物理完全一致的跨平台移植（需要自备游戏）</td></tr>
<tr><td></td><td><a href="https://github.com/LUCKYnWILD/Lucky-and-Wild-Reloaded-HD"><b>Lucky &amp; Wild Reloaded HD</b></a></td><td>把南梦宫闭源的 1993 年街机游戏《Lucky &amp; Wild》重写成免费的原生 Windows 程序，你需要自己提供 ROM。68000 代码被静态重编译成 C，支持最高 4K 分辨率、光枪、手柄和方向盘。</td></tr>
<tr><td></td><td><a href="https://github.com/tworth801/eviltwin-recomp"><b>eviltwin-recomp</b></a><br><sub>tworth801</sub></td><td>把 2001 年的游戏《Evil Twin: Cyprien&#x27;s Chronicles》做成了现代原生 Windows 版，支持更好的画质和操作。需要自备原版游戏。</td></tr>
<tr><td></td><td><a href="https://github.com/Isaaki87/Tekken5NativeRecomp"><b>Tekken 5 Native Recomp</b></a></td><td>把《铁拳5》（PS2 PAL 版）变成原生 Windows 程序运行，而不是用模拟器。游戏在你电脑上从自己的光盘生成，下载里不包含任何游戏内容。</td></tr>
<tr><td><a href="https://github.com/rigaz29/Origins-R"><img src="https://opengraph.githubassets.com/1/rigaz29/Origins-R" width="160" alt="rigaz29/Origins-R"></a></td><td><a href="https://github.com/rigaz29/Origins-R"><b>Origins-R</b></a><br><sub>rigaz29</sub></td><td>通过静态重编译把闭源的 PS3 游戏《战神：起源合集》移植到 PC。不含游戏文件。</td></tr>
<tr><td></td><td><a href="https://github.com/SageChaozu/hook-arcade-recomp"><b>hook-arcade-recomp</b></a><br><sub>SageChaozu</sub></td><td>把 1992 年 Irem 的街机清版动作游戏《Hook》静态重编译成原生 Windows C 代码，还加了联机多人功能（需要自己的 ROM）。</td></tr>
<tr><td><a href="https://github.com/caos-obliquo/tboi-recomp"><img src="https://opengraph.githubassets.com/1/caos-obliquo/tboi-recomp" width="160" alt="caos-obliquo/tboi-recomp"></a></td><td><a href="https://github.com/caos-obliquo/tboi-recomp"><b>tboi-recomp</b></a><br><sub>caos-obliquo</sub></td><td>把《以撒的结合：忏悔+》做成能在安卓手机上原生运行的版本（素材自己从 Steam 拷）</td></tr>
<tr><td></td><td><a href="https://github.com/ff4tay-pixel/ff4tay-recomp"><b>Final Fantasy IV: The After Years Recomp</b></a></td><td>在 Windows 上原生玩《最终幻想IV：月之归来》（原 WiiWare 版）。代码从你拥有的游戏重编译而来，增加了高分辨率、怪物图鉴、音乐播放器和可选模组。</td></tr>
<tr><td><a href="https://github.com/bdkoeh/typing-of-the-dead-dreamcast-pc-recompilation"><img src="https://opengraph.githubassets.com/1/bdkoeh/typing-of-the-dead-dreamcast-pc-recompilation" width="160" alt="bdkoeh/typing-of-the-dead-dreamcast-pc-recompilation"></a></td><td><a href="https://github.com/bdkoeh/typing-of-the-dead-dreamcast-pc-recompilation"><b>typing-of-the-dead-dreamcast-pc-recompilation</b></a><br><sub>bdkoeh</sub></td><td>《死亡打字机》Dreamcast 版的原生 Windows 移植，通过静态重编译 SH-4 代码实现（不是模拟器）。需要自备光盘镜像。</td></tr>
<tr><td><a href="https://github.com/DCRecomp/IllbleedRecomp"><img src="https://opengraph.githubassets.com/fe2af8e3d0e6e0123ca441963be2cfc2d3ccb9dd0d5df27405dc65d8ce0c67ef/DCRecomp/IllbleedRecomp" width="160" alt="Illbleed (Dreamcast) recomp"></a></td><td><a href="https://github.com/DCRecomp/IllbleedRecomp"><b>Illbleed (Dreamcast) recomp</b></a></td><td>把 Dreamcast 恐怖游戏《Illbleed》静态重编译成能在 Windows 上原生运行的程序（用你自己的盘）</td></tr>
<tr><td></td><td><a href="https://github.com/soarqin/dos-recomp"><b>dos-recomp</b></a><br><sub>soarqin</sub></td><td>把天使帝国 II 等经典 DOS 游戏通过静态重编译，变成能在电脑、网页和手机上原生运行的程序。</td></tr>
<tr><td><a href="https://github.com/johnatan28/GabrielRecomp"><img src="https://opengraph.githubassets.com/39d54dcc98dbecf61ae92e9e67a255992b1c223b2d6fe9d1567b64b486696b50/johnatan28/GabrielRecomp" width="160" alt="johnatan28/GabrielRecomp"></a></td><td><a href="https://github.com/johnatan28/GabrielRecomp"><b>GabrielRecomp</b></a><br><sub>johnatan28</sub></td><td>把 2004 年原版 Xbox 的动作游戏《范海辛》通过静态重编译做成原生 Windows 程序，拥有光盘就能在现代电脑上玩。</td></tr>
<tr><td><a href="https://github.com/kiiro94/ViperRecomp"><img src="images/viperrecomp-og.png" width="160" alt="kiiro94/ViperRecomp"></a></td><td><a href="https://github.com/kiiro94/ViperRecomp"><b>ViperRecomp</b></a><br><sub>kiiro94</sub></td><td>把 1998 年的 PC 赛车游戏《Viper Racing》静态重编译成现代 Linux 和 Windows 的原生程序，不用模拟器就能玩原版。</td></tr>
<tr><td></td><td><a href="https://github.com/artem03r/alien-front-recomp"><b>Alien Front Online Recomp</b></a></td><td>《异形前线在线》（Dreamcast）的原生 Windows 重编译版本，支持 Vulkan 渲染、更高分辨率，并实验性地通过 Dreamcast Live 联网。需自备光盘。</td></tr>
<tr><td></td><td><a href="https://github.com/fredwurd/Friday13thRecomp"><b>Friday the 13th NES Recomp</b></a></td><td>NES 游戏《十三号星期五》的原生 Windows 版本，用 NESRecomp 把 6502 代码翻译过来。不包含 ROM，支持双人、存档状态和现代手柄。</td></tr>
<tr><td><a href="https://github.com/jeremybris/Mercenaries2-PS3-Recompiled"><img src="https://opengraph.githubassets.com/1/jeremybris/Mercenaries2-PS3-Recompiled" width="160" alt="jeremybris/Mercenaries2-PS3-Recompiled"></a></td><td><a href="https://github.com/jeremybris/Mercenaries2-PS3-Recompiled"><b>Mercenaries2-PS3-Recompiled</b></a><br><sub>jeremybris</sub></td><td>《雇佣兵2：战火世界》PlayStation 3 版的非官方原生 Windows 移植，通过静态重编译实现，支持分屏和在线合作。需自备游戏</td></tr>
<tr><td></td><td><a href="https://github.com/TheAndersMadsen/d2-recomp"><b>d2-recomp</b></a><br><sub>TheAndersMadsen</sub></td><td>把《暗黑破坏神2：毁灭之王》的程序翻译成能在 Linux、手机等设备上直接运行的原生代码，不用模拟器。还在实验阶段。</td></tr>
<tr><td><a href="https://github.com/chrisc06/NFS-The-Run-android-Recomp"><img src="images/nfs-the-run-recomp-og.png" width="160" alt="chrisc06/NFS-The-Run-android-Recomp"></a></td><td><a href="https://github.com/chrisc06/NFS-The-Run-android-Recomp"><b>NFS-The-Run-android-Recomp</b></a><br><sub>chrisc06</sub></td><td>把原来闭源的安卓版《极品飞车：亡命狂飙》通过重编译做成能在电脑上原生运行的版本。需要你自己准备游戏文件。</td></tr>
<tr><td><a href="https://github.com/sp00nznet/capplus-recomp"><img src="https://opengraph.githubassets.com/1/sp00nznet/capplus-recomp" width="160" alt="sp00nznet/capplus-recomp"></a></td><td><a href="https://github.com/sp00nznet/capplus-recomp"><b>capplus-recomp</b></a><br><sub>sp00nznet</sub></td><td>把闭源的经营模拟游戏《资本主义加强版》（Enlight，1997）静态重编译成能在现代系统上跑的原生 C。需要自备原版。</td></tr>
<tr><td><a href="https://github.com/sp00nznet/expinball-recomp"><img src="https://opengraph.githubassets.com/1/sp00nznet/expinball-recomp" width="160" alt="sp00nznet/expinball-recomp"></a></td><td><a href="https://github.com/sp00nznet/expinball-recomp"><b>expinball-recomp</b></a><br><sub>sp00nznet</sub></td><td>把闭源的弹球游戏《极限弹球》（Epic MegaGames，1995）静态重编译成带声音、四张台面都能玩的原生 C。需要自备原版。</td></tr>
<tr><td></td><td><a href="https://github.com/eadaradhiraj/whacked-recomp"><b>whacked-recomp</b></a><br><sub>eadaradhiraj</sub></td><td>把老 Xbox 游戏《Whacked!》的机器码翻译成能在电脑上直接跑的程序，不用模拟器。需要自备游戏盘。</td></tr>
<tr><td></td><td><a href="https://github.com/xeij/strongholdcrusader-recomp"><b>strongholdcrusader-recomp</b></a><br><sub>xeij</sub></td><td>通过静态重编译把 Windows 策略游戏《要塞十字军东征 HD》（2002）移植到苹果芯片 Mac：把 x86 代码提升成 C++ 再编译成 arm64，并用 Metal 替代老的 DirectDraw。</td></tr>
<tr><td><a href="https://github.com/sp00nznet/nfs-recomp"><img src="https://opengraph.githubassets.com/1/sp00nznet/nfs-recomp" width="160" alt="sp00nznet/nfs-recomp"></a></td><td><a href="https://github.com/sp00nznet/nfs-recomp"><b>nfs-recomp</b></a><br><sub>sp00nznet</sub></td><td>把闭源的经典 DOS 游戏《极品飞车》（EA，1995）静态重编译成能在现代系统上跑的原生 C 代码。需要自备原版。</td></tr>
<tr><td></td><td><a href="https://github.com/zhangmu34/RR7Recomp"><b>RR7Recomp</b></a><br><sub>zhangmu34</sub></td><td>把 PS3 上的赛车游戏《山脊赛车7》做成了能在 Windows 上原生跑的版本，支持 Vulkan 和 Direct3D 12。需要你自己准备游戏光盘。</td></tr>
</table>

</details>


#### 资源提取与工具

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/Perfare/AssetStudio"><img src="https://opengraph.githubassets.com/1/Perfare/AssetStudio" width="160" alt="Perfare/AssetStudio"></a></td><td><a href="https://github.com/Perfare/AssetStudio"><b>AssetStudio</b></a><br><sub>Perfare</sub></td><td>浏览并导出 Unity 游戏资源</td></tr>
<tr><td><a href="https://github.com/AssetRipper/AssetRipper">预览暂不可用 · 查看原项目</a></td><td><a href="https://github.com/AssetRipper/AssetRipper"><b>AssetRipper</b></a><br><sub>AssetRipper</sub></td><td>把 Unity 构建产物还原成可编辑的工程</td></tr>
<tr><td><a href="https://github.com/ata4/disunity"><img src="https://opengraph.githubassets.com/1/ata4/disunity" width="160" alt="ata4/disunity"></a></td><td><a href="https://github.com/ata4/disunity"><b>disunity</b></a><br><sub>ata4</sub></td><td>早期的 Unity 资源文件探查工具</td></tr>
<tr><td><a href="https://github.com/ladislav-zezula/CascLib"><img src="https://opengraph.githubassets.com/1/ladislav-zezula/CascLib" width="160" alt="ladislav-zezula/CascLib"></a></td><td><a href="https://github.com/ladislav-zezula/CascLib"><b>CascLib</b></a><br><sub>ladislav-zezula</sub></td><td>读取暴雪 CASC 游戏存档格式</td></tr>
<tr><td><a href="https://github.com/rodneypantonial/sims3-modernization"><img src="https://upload.wikimedia.org/wikipedia/en/6/6f/Sims3cover.jpg" width="160" alt="rodneypantonial/sims3-modernization"></a></td><td><a href="https://github.com/rodneypantonial/sims3-modernization"><b>sims3-modernization</b></a><br><sub>rodneypantonial</sub></td><td>让模拟人生 3 在新电脑上少卡顿、少崩溃</td></tr>
<tr><td></td><td><a href="https://github.com/s-b-repo/nfsmw-2005-re"><b>nfsmw-2005-re</b></a><br><sub>s-b-repo</sub></td><td>《极品飞车：最高通缉》（2005 PC版）的逆向工程笔记和工具。记录闭源游戏内部如何运作，破解属性哈希，并包含示例模组。不包含游戏文件。</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/touhou-reconstruction-factory"><img src="https://opengraph.githubassets.com/1/N0zoM1z0/touhou-reconstruction-factory" width="160" alt="N0zoM1z0/touhou-reconstruction-factory"></a></td><td><a href="https://github.com/N0zoM1z0/touhou-reconstruction-factory"><b>touhou-reconstruction-factory</b></a><br><sub>N0zoM1z0</sub></td><td>东方系列重建背后的智能体流水线</td></tr>
</table>

<a id="atlas-app"></a>

## 应用 / Electron / 桌面

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/storytold/photocraft"><img src="https://raw.githubusercontent.com/storytold/photocraft/main/docs/images/photocraft-demo.jpg" width="160" alt="storytold/photocraft"></a></td><td><a href="https://github.com/storytold/photocraft"><b>photocraft</b></a><br><sub>storytold</sub></td><td>有人从零重写了一个类似 Adobe Photoshop 的免费开源修图软件。用 Rust 写的，支持图层、蒙版、PSD 文件，但完全没用 Adobe 的代码。</td></tr>
<tr><td><a href="https://github.com/walidboulanouar/freefall"><img src="https://raw.githubusercontent.com/walidboulanouar/freefall/main/assets/freefall-logo-light.png" width="160" alt="walidboulanouar/freefall"></a></td><td><a href="https://github.com/walidboulanouar/freefall"><b>freefall</b></a><br><sub>walidboulanouar</sub></td><td>免费开源的桌面智能体，能看屏幕、听语音或文字指令，像 OpenAI Skydive 但可以用任何模型。</td></tr>
<tr><td><a href="https://github.com/storytold/pdfcraft"><img src="https://raw.githubusercontent.com/storytold/pdfcraft/main/docs/images/pdfcraft-viewer.png" width="160" alt="storytold/pdfcraft"></a></td><td><a href="https://github.com/storytold/pdfcraft"><b>pdfcraft</b></a><br><sub>storytold</sub></td><td>纯 Rust 洁净室 PDF 阅读与编辑器</td></tr>
<tr><td><a href="https://github.com/storytold/filmcraft"><img src="images/badged/storytold-filmcraft.webp" alt="storytold/filmcraft (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/storytold/filmcraft"><b>filmcraft</b></a><br><sub>storytold</sub></td><td>有人从零做了一个类似 Adobe Premiere Pro 的免费视频剪辑软件。用 Rust 写的，可以剪片子、加特效、调色，完全没用 Adobe 的代码。</td></tr>
<tr><td><a href="https://github.com/storytold/wordcraft"><img src="images/badged/storytold-wordcraft.webp" alt="storytold/wordcraft (Windows, Linux, macOS, Web / HTML5)" width="160"></a></td><td><a href="https://github.com/storytold/wordcraft"><b>wordcraft</b></a><br><sub>storytold</sub></td><td>纯 Rust 洁净室文字处理器</td></tr>
<tr><td><a href="https://github.com/ruffle-rs/ruffle"><img src="images/badged/ruffle-rs-ruffle.webp" alt="ruffle-rs/ruffle (Web / HTML5)" width="160"></a></td><td><a href="https://github.com/ruffle-rs/ruffle"><b>ruffle</b></a><br><sub>ruffle-rs</sub></td><td>用 Rust 写的开源 Flash Player 模拟器，可以在现代浏览器和桌面上运行老的 Adobe Flash 内容。</td></tr>
<tr><td><a href="https://github.com/storytold/lightcraft"><img src="images/lightcraft-card.jpg" width="160" alt="storytold/lightcraft"></a></td><td><a href="https://github.com/storytold/lightcraft"><b>lightcraft</b></a><br><sub>storytold</sub></td><td>从零重写的类似 Adobe Lightroom 的照片管理和 RAW 冲印工具。纯 Rust 实现，用来整理和编辑照片，完全没用 Adobe 的代码。</td></tr>
<tr><td><a href="https://github.com/dail8859/NotepadNext"><img src="images/badged/dail8859-NotepadNext.webp" alt="dail8859/NotepadNext (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/dail8859/NotepadNext"><b>NotepadNext</b></a><br><sub>dail8859</sub></td><td>跨平台开源重写的经典文本编辑器 Notepad++。</td></tr>
<tr><td><a href="https://github.com/storytold/vectorcraft"><img src="images/badged/storytold-vectorcraft.webp" alt="storytold/vectorcraft (Windows, Linux, macOS, Web / HTML5)" width="160"></a></td><td><a href="https://github.com/storytold/vectorcraft"><b>vectorcraft</b></a><br><sub>storytold</sub></td><td>从零重写的类似 Adobe Illustrator 的矢量绘图工具。纯 Rust 实现，可以画海报、Logo、插画，完全没用 Adobe 的代码。</td></tr>
<tr><td><a href="https://github.com/captbaritone/webamp"><img src="images/badged/captbaritone-webamp.webp" alt="captbaritone/webamp (Web / HTML5)" width="160"></a></td><td><a href="https://github.com/captbaritone/webamp"><b>webamp</b></a><br><sub>captbaritone</sub></td><td>基于网页的开源重写版经典音乐播放器 Winamp 2。</td></tr>
<tr><td><a href="https://github.com/storytold/effectcraft"><img src="images/badged/storytold-effectcraft.webp" alt="storytold/effectcraft (Windows, Web / HTML5)" width="160"></a></td><td><a href="https://github.com/storytold/effectcraft"><b>effectcraft</b></a><br><sub>storytold</sub></td><td>从零重写的类似 Adobe After Effects 的动效和视觉特效软件。用 Rust 写的，可以做动画标题和合成，完全没用 Adobe 的代码。</td></tr>
<tr><td><a href="https://github.com/storytold/cadcraft"><img src="images/badged/storytold-cadcraft.webp" alt="storytold/cadcraft (Windows, Linux, macOS, Web / HTML5)" width="160"></a></td><td><a href="https://github.com/storytold/cadcraft"><b>cadcraft</b></a><br><sub>storytold</sub></td><td>从零重写的类似 AutoCAD 的 CAD 制图软件。纯 Rust 实现。</td></tr>
<tr><td><a href="https://github.com/storytold/gridcraft"><img src="images/badged/storytold-gridcraft.webp" alt="storytold/gridcraft (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/storytold/gridcraft"><b>gridcraft</b></a><br><sub>storytold</sub></td><td>有人从零做了一个类似 Excel 的免费电子表格软件。用 Rust 写的。</td></tr>
<tr><td><a href="https://github.com/storytold/figcraft"><img src="https://raw.githubusercontent.com/storytold/figcraft/main/docs/images/shot-9-devmode-measure.png" width="160" alt="storytold/figcraft"></a></td><td><a href="https://github.com/storytold/figcraft"><b>figcraft</b></a><br><sub>storytold</sub></td><td>有人从零做了一个类似 Figma 的免费界面设计和原型工具。用 Rust 写的。</td></tr>
<tr><td><a href="https://github.com/storytold/designcraft"><img src="images/badged/storytold-designcraft.webp" alt="storytold/designcraft (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/storytold/designcraft"><b>designcraft</b></a><br><sub>storytold</sub></td><td>从零重写的类似 Adobe InDesign 的排版出版工具。纯 Rust 实现。</td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+43)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/storytold/deckcraft"><img src="images/badged/storytold-deckcraft.webp" alt="storytold/deckcraft (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/storytold/deckcraft"><b>deckcraft</b></a><br><sub>storytold</sub></td><td>从零重写的类似 PowerPoint 的演示文稿软件。用 Rust 写的，做幻灯片不用微软的代码。</td></tr>
<tr><td><a href="https://github.com/storytold/soundcraft"><img src="images/badged/storytold-soundcraft.webp" alt="storytold/soundcraft (Windows, Linux, macOS, Web / HTML5)" width="160"></a></td><td><a href="https://github.com/storytold/soundcraft"><b>soundcraft</b></a><br><sub>storytold</sub></td><td>从零重写的类似 Pro Tools 的数字音频工作站。纯 Rust 实现。</td></tr>
<tr><td><a href="https://github.com/electron/asar"><img src="images/asar-terminal.png" width="160" alt="electron/asar"></a></td><td><a href="https://github.com/electron/asar"><b>asar</b></a><br><sub>electron</sub></td><td>打包、解包 Electron 应用里的归档</td></tr>
<tr><td><a href="https://github.com/Caho1/open-claude-ui"><img src="https://openclaudeui.com/og/site/home.png" width="160" alt="Caho1/open-claude-ui"></a></td><td><a href="https://github.com/Caho1/open-claude-ui"><b>open-claude-ui</b></a><br><sub>Caho1</sub></td><td>用 REA 深度拆解并高保真还原 Claude 桌面端 UI 组件与交互物理</td></tr>
<tr><td><a href="https://github.com/plxnative/plx-native"><img src="https://raw.githubusercontent.com/plxnative/plx-native/main/docs/screenshots/home.jpg" width="160" alt="plxnative/plx-native"></a></td><td><a href="https://github.com/plxnative/plx-native"><b>plx-native</b></a><br><sub>plxnative</sub></td><td>LG 电视上更快的原生 Plex 客户端</td></tr>
<tr><td><a href="https://github.com/calfonso/rusternetes"><img src="https://raw.githubusercontent.com/calfonso/rusternetes/main/docs/screenshots/thumbs/console-workloads.png" width="160" alt="calfonso/rusternetes"></a></td><td><a href="https://github.com/calfonso/rusternetes"><b>rusternetes</b></a><br><sub>calfonso</sub></td><td>有人用 Rust 语言从零重写了 Kubernetes（现在大多数云应用都靠它跑），不是套原来的 Go 代码，而是自己全部实现，已经通过了大部分官方兼容性测试。</td></tr>
<tr><td><a href="https://github.com/px86-dev/Encore-Lite"><img src="images/encore-lite-og.png" width="160" alt="px86-dev/Encore-Lite"></a></td><td><a href="https://github.com/px86-dev/Encore-Lite"><b>Encore-Lite</b></a><br><sub>px86-dev</sub></td><td>在越狱设备上改写 App Store 应用，让需要更高 iOS 版本的程序也能在旧系统上跑起来。</td></tr>
<tr><td><a href="https://github.com/AlienTechSoftware/notecraft"><img src="images/badged/AlienTechSoftware-notecraft.webp" alt="AlienTechSoftware/notecraft (Windows, Linux)" width="160"></a></td><td><a href="https://github.com/AlienTechSoftware/notecraft"><b>notecraft</b></a><br><sub>AlienTechSoftware</sub></td><td>从零重写的开源微软 OneNote 替代品，用纯 Rust 做的干净室重实现。</td></tr>
<tr><td><a href="https://github.com/ruvnet/open-claude-code"><img src="https://opengraph.githubassets.com/2dc114b57310b94d39a13829b0f33da68e8640012e263fd2c8a71ca1c7acd1f8/ruvnet/open-claude-code" width="160" alt="ruvnet/open-claude-code"></a></td><td><a href="https://github.com/ruvnet/open-claude-code"><b>open-claude-code</b></a><br><sub>ruvnet</sub></td><td>每天更新的、逆向工程并洁净室重写的 Anthropic Claude Code 命令行工具开源版。</td></tr>
<tr><td><a href="https://github.com/pingw33n/OpenRB-338"><img src="https://opengraph.githubassets.com/6166b208fd77e37c32d866e3e3abc15bd2f5860ee0a7fbb76c35044d9273a56f/pingw33n/OpenRB-338" width="160" alt="pingw33n/OpenRB-338"></a></td><td><a href="https://github.com/pingw33n/OpenRB-338"><b>OpenRB-338</b></a><br><sub>pingw33n</sub></td><td>从零重写的免费开源版 ReBirth RB-338，可以用虚拟的 TB-303 和鼓机做酸性浩室音乐</td></tr>
<tr><td><a href="https://github.com/michaelshimeles/terminal"><img src="https://raw.githubusercontent.com/michaelshimeles/terminal/master/docs/img/overview.png" width="160" alt="michaelshimeles/terminal"></a></td><td><a href="https://github.com/michaelshimeles/terminal"><b>terminal</b></a><br><sub>michaelshimeles</sub></td><td>Rust 写的彭博风格交易终端</td></tr>
<tr><td><a href="https://github.com/fabox-os/Pro-Wave"><img src="images/badged/fabox-os-Pro-Wave.webp" alt="fabox-os/Pro-Wave (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/fabox-os/Pro-Wave"><b>Pro-Wave</b></a><br><sub>fabox-os</sub></td><td>从零用纯 Rust 重写了一个类似 Apple Logic Pro 的免费开源音乐制作软件（DAW）。</td></tr>
<tr><td></td><td><a href="https://github.com/luohoa97/cordial"><b>cordial</b></a><br><sub>luohoa97</sub></td><td>不用 Wine 也不用模拟器，直接在 Linux 上原生运行官方 Roblox 客户端的开源方案。</td></tr>
<tr><td><a href="https://github.com/Xiangyu-CAS/ReaCut"><img src="https://raw.githubusercontent.com/Xiangyu-CAS/ReaCut/main/docs/screenshots/reacut-chatgpt-sidebar.png" width="160" alt="Xiangyu-CAS/ReaCut"></a></td><td><a href="https://github.com/Xiangyu-CAS/ReaCut"><b>ReaCut</b></a><br><sub>Xiangyu-CAS</sub></td><td>用 REA 研究剪映后重做的开源离线剪辑软件</td></tr>
<tr><td><a href="https://github.com/michaelshimeles/rec-rs"><img src="images/badged/michaelshimeles-rec-rs.webp" alt="michaelshimeles/rec-rs (macOS)" width="160"></a></td><td><a href="https://github.com/michaelshimeles/rec-rs"><b>rec-rs</b></a><br><sub>michaelshimeles</sub></td><td>Rust 写的 macOS 快速录屏工具，参照 OBS 设计</td></tr>
<tr><td><a href="https://github.com/kvthweatt/IDEKA"><img src="https://opengraph.githubassets.com/1/kvthweatt/IDEKA" width="160" alt="kvthweatt/IDEKA"></a></td><td><a href="https://github.com/kvthweatt/IDEKA"><b>IDEKA</b></a><br><sub>kvthweatt</sub></td><td>作者自称是逆向工程出来的衔尾蛇语言的自托管系统编程语言。包含原生编译器、语言服务器和包管理器。</td></tr>
<tr><td><a href="https://github.com/michaelshimeles/sketch"><img src="images/badged/michaelshimeles-sketch.webp" alt="michaelshimeles/sketch (Linux, macOS)" width="160"></a></td><td><a href="https://github.com/michaelshimeles/sketch"><b>sketch</b></a><br><sub>michaelshimeles</sub></td><td>Rust 写的无限设计画布，研究 Paper 后重建</td></tr>
<tr><td><a href="https://github.com/Berny23/slingshot-animals-recomp"><img src="images/badged/icons/linux-macos-android.webp" alt="Berny23/slingshot-animals-recomp (Linux, macOS, Android)"></a></td><td><a href="https://github.com/Berny23/slingshot-animals-recomp"><b>slingshot-animals-recomp</b></a><br><sub>Berny23</sub></td><td>把经典的安卓《愤怒的小鸟》系列游戏重新编译成能在现代电脑、手机甚至 Switch 自制系统上直接运行的版本。</td></tr>
<tr><td><a href="https://github.com/YexuanXiao/corehost"><img src="https://opengraph.githubassets.com/68b548eed525068de72e783ce181ace6d04af7e9fe25b0a69927e070c85518ae/YexuanXiao/corehost" width="160" alt="corehost"></a></td><td><a href="https://github.com/YexuanXiao/corehost"><b>corehost</b></a></td><td>从零重写了 Windows 的 conhost（经典控制台窗口的宿主程序），开源替代品</td></tr>
<tr><td><a href="https://github.com/glauberlima/open-scrantic"><img src="images/badged/glauberlima-open-scrantic.webp" alt="glauberlima/open-scrantic (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/glauberlima/open-scrantic"><b>open-scrantic</b></a><br><sub>glauberlima</sub></td><td>用 REA 逆向并重写的 1992 年 Johnny Castaway 屏保（Rust）</td></tr>
<tr><td><a href="https://github.com/LilZeeCN/zee-rp"><img src="images/badged/LilZeeCN-zee-rp.webp" alt="LilZeeCN/zee-rp (Windows, macOS)" width="160"></a></td><td><a href="https://github.com/LilZeeCN/zee-rp"><b>zee-rp</b></a><br><sub>LilZeeCN</sub></td><td>用命令行或 MCP 读写 Axure RP 原型文件</td></tr>
<tr><td><a href="https://github.com/daijro/paint.rs"><img src="images/badged/daijro-paint.rs.webp" alt="daijro/paint.rs (Windows, Linux, macOS, Web / HTML5)" width="160"></a></td><td><a href="https://github.com/daijro/paint.rs"><b>paint.rs</b></a><br><sub>daijro</sub></td><td>从零重写的开源 Paint.NET 替代品，用 Rust 做的干净室重实现，支持 Windows、macOS、Linux 和网页。</td></tr>
<tr><td><a href="https://github.com/lxistired/ledger-reborn"><img src="images/badged/lxistired-ledger-reborn.webp" alt="lxistired/ledger-reborn (macOS)" width="160"></a></td><td><a href="https://github.com/lxistired/ledger-reborn"><b>ledger-reborn</b></a><br><sub>lxistired</sub></td><td>本地优先的记账应用，参照 QuickBooks Mac 版</td></tr>
<tr><td><a href="https://github.com/laaielichter/Reverseport"><img src="https://raw.githubusercontent.com/laaielichter/Reverseport/main/docs/assets/demo.gif" width="160" alt="laaielichter/Reverseport"></a></td><td><a href="https://github.com/laaielichter/Reverseport"><b>Reverseport</b></a><br><sub>laaielichter</sub></td><td>把逆向成果移植到 Godot、Unity、Unreal 或 three.js</td></tr>
<tr><td><a href="https://github.com/aliasfoxkde/FireCraft"><img src="https://raw.githubusercontent.com/aliasfoxkde/FireCraft/main/docs/img/app-main.png" width="160" alt="aliasfoxkde/FireCraft"></a></td><td><a href="https://github.com/aliasfoxkde/FireCraft"><b>FireCraft</b></a><br><sub>aliasfoxkde</sub></td><td>从零重写的开源 Adobe Fireworks 替代品，用纯 Rust 做的干净室重实现。</td></tr>
<tr><td><a href="https://github.com/cudanexus/vd-streamer-linux"><img src="images/badged/cudanexus-vd-streamer-linux.webp" alt="cudanexus/vd-streamer-linux (Linux)" width="160"></a></td><td><a href="https://github.com/cudanexus/vd-streamer-linux"><b>vd-streamer-linux</b></a><br><sub>cudanexus</sub></td><td>把 Linux 桌面串流到 Quest、Pico 头显</td></tr>
<tr><td><a href="https://github.com/sickpyramid/ReaFuse"><img src="https://opengraph.githubassets.com/1/sickpyramid/ReaFuse" width="160" alt="sickpyramid/ReaFuse"></a></td><td><a href="https://github.com/sickpyramid/ReaFuse"><b>ReaFuse</b></a><br><sub>sickpyramid</sub></td><td>借助 REA 把两个 JS/TS 项目融合成一个</td></tr>
<tr><td><a href="https://github.com/Dicklesworthstone/frankentorch"><img src="https://raw.githubusercontent.com/Dicklesworthstone/frankentorch/main/frankentorch_illustration.webp" width="160" alt="Dicklesworthstone/frankentorch"></a></td><td><a href="https://github.com/Dicklesworthstone/frankentorch"><b>frankentorch</b></a><br><sub>Dicklesworthstone</sub></td><td>从零用安全的 Rust 重写了一个和 PyTorch 行为完全一样的机器学习库，包括梯度计算，还加了确定性与耐久性功能。</td></tr>
<tr><td><a href="https://github.com/monatis/okur"><img src="images/badged/monatis-okur.webp" alt="monatis/okur (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/monatis/okur"><b>okur</b></a><br><sub>monatis</sub></td><td>从零重写的开源屏幕阅读器，行为像 JAWS，通过观察 JAWS 的语音输出来实现。</td></tr>
<tr><td><a href="https://github.com/ripleyXLR8/basecraft"><img src="images/badged/ripleyXLR8-basecraft.webp" alt="ripleyXLR8/basecraft (Windows, Linux, macOS, Web / HTML5)" width="160"></a></td><td><a href="https://github.com/ripleyXLR8/basecraft"><b>basecraft</b></a><br><sub>ripleyXLR8</sub></td><td>用纯 Rust 从零重写了一个类似闭源软件 FileMaker Pro 26 的免费开源数据库工具，能读写真正的 .fmp12 文件。</td></tr>
<tr><td><a href="https://github.com/iammukeshm/hexgrab"><img src="images/badged/iammukeshm-hexgrab.webp" alt="iammukeshm/hexgrab (Windows)" width="160"></a></td><td><a href="https://github.com/iammukeshm/hexgrab"><b>hexgrab</b></a><br><sub>iammukeshm</sub></td><td>迷你 Windows 取色器，从 PowerToys 二进制研究而来</td></tr>
<tr><td><a href="https://github.com/az9713/wispr-flow-rea-teardown"><img src="https://img.youtube.com/vi/FnB9tHKBJXQ/maxresdefault.jpg" width="160" alt="az9713/wispr-flow-rea-teardown"></a></td><td><a href="https://github.com/az9713/wispr-flow-rea-teardown"><b>wispr-flow-rea-teardown</b></a><br><sub>az9713</sub></td><td>拆解 Wispr Flow 语音管线，附 64 行重写版</td></tr>
<tr><td><a href="https://github.com/KarlssonChristoffer/DiskLens"><img src="images/badged/KarlssonChristoffer-DiskLens.webp" alt="KarlssonChristoffer/DiskLens (Windows)" width="160"></a></td><td><a href="https://github.com/KarlssonChristoffer/DiskLens"><b>DiskLens</b></a><br><sub>KarlssonChristoffer</sub></td><td>像 WinDirStat 一样看清 Windows 11 磁盘被什么占满</td></tr>
<tr><td><a href="https://github.com/AdamLinCodes/AdamTerm"><img src="images/badged/AdamLinCodes-AdamTerm.webp" alt="AdamLinCodes/AdamTerm (macOS)" width="160"></a></td><td><a href="https://github.com/AdamLinCodes/AdamTerm"><b>AdamTerm</b></a><br><sub>AdamLinCodes</sub></td><td>研究 Ghostty 后做出的极简 macOS 终端</td></tr>
<tr><td><a href="https://github.com/mewisme/file-locksmith"><img src="images/badged/icons/windows.webp" alt="File Locksmith RS (Windows)"></a></td><td><a href="https://github.com/mewisme/file-locksmith"><b>File Locksmith RS</b></a></td><td>用 Rust 从零重写了微软 PowerToys 里的「文件锁匠」工具：能查出哪个进程占着文件不放，还能把它们关掉。</td></tr>
<tr><td></td><td><a href="https://github.com/thatuniversaltv/chroisen2r"><b>chroisen2r</b></a><br><sub>thatuniversaltv</sub></td><td>把老韩国手机 RPG《The Chronicles of Chroisen 2》反编译成逐字节一致的可读 C，并做了 Linux/Android 移植。</td></tr>
<tr><td></td><td><a href="https://github.com/OpenGangstar/grio-decomp"><b>grio-decomp</b></a><br><sub>OpenGangstar</sub></td><td>对安卓游戏《Gangstar Rio: City of Saints》的原生库进行匹配反编译，把它变回可以和原二进制逐字节对比的可读 C/C++ 源码。</td></tr>
<tr><td><a href="https://github.com/chilliesdev/fmseasonhub-re"><img src="images/badged/icons/macos.webp" alt="chilliesdev/fmseasonhub-re (macOS)"></a></td><td><a href="https://github.com/chilliesdev/fmseasonhub-re"><b>fmseasonhub-re</b></a><br><sub>chilliesdev</sub></td><td>用 REA 拆解 FM Season Hub 应用的分析笔记</td></tr>
<tr><td><a href="https://github.com/OpenMaker-Dev/openmaker"><img src="images/badged/icons/ios.webp" alt="OpenMaker-Dev/openmaker (iOS)"></a></td><td><a href="https://github.com/OpenMaker-Dev/openmaker"><b>openmaker</b></a><br><sub>OpenMaker-Dev</sub></td><td>一个免费开源的闭源Claris FileMaker Pro数据库应用的洁净室Rust重写。可以打开.fmp12文件并与FileMaker Server配合使用。</td></tr>
<tr><td><a href="https://github.com/AgentJim26/Rested-RE"><img src="images/badged/icons/macos.webp" alt="Rested-RE (macOS)"></a></td><td><a href="https://github.com/AgentJim26/Rested-RE"><b>Rested-RE</b></a></td><td>闭源 macOS REST 客户端 Rested 2.7.1 的清洁室重构笔记。</td></tr>
<tr><td><a href="https://github.com/NivedV1/stranded2-mysteries-of-time-decompilation"><img src="images/stranded2-decomp-og.png" width="160" alt="NivedV1/stranded2-mysteries-of-time-decompilation"></a></td><td><a href="https://github.com/NivedV1/stranded2-mysteries-of-time-decompilation"><b>stranded2-mysteries-of-time-decompilation</b></a><br><sub>NivedV1</sub></td><td>反编译并分析原来闭源的 J2ME 手机游戏《搁浅2：时间之谜》，还原它的地图、精灵和资源。</td></tr>
<tr><td></td><td><a href="https://github.com/CodaLilitari/OpenVChat"><b>OpenVChat</b></a><br><sub>CodaLilitari</sub></td><td>从零重写了一个类似微软 1998 年闭源软件 V-Chat 2.0 的免费开源版</td></tr>
<tr><td></td><td><a href="https://github.com/Naxeron/snakes-decomp"><b>snakes-decomp</b></a><br><sub>Naxeron</sub></td><td>对老款诺基亚 N-Gage 游戏《Snakes》做的干净室反编译，并附带一个能在电脑和安卓上玩的高清 OpenGL 移植版。需要自备游戏文件。</td></tr>
</table>

</details>


<a id="atlas-protocol"></a>

## 协议 / 硬件

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/mitmproxy/mitmproxy"><img src="https://mitmproxy.org/screenshot.png" width="160" alt="mitmproxy/mitmproxy"></a></td><td><a href="https://github.com/mitmproxy/mitmproxy"><b>mitmproxy</b></a><br><sub>mitmproxy</sub></td><td>实时查看和修改 HTTPS 流量</td></tr>
<tr><td><a href="https://github.com/secdev/scapy"><img src="https://raw.githubusercontent.com/secdev/scapy/master/doc/scapy/graphics/scapy_logo.png" width="160" alt="secdev/scapy"></a></td><td><a href="https://github.com/secdev/scapy"><b>scapy</b></a><br><sub>secdev</sub></td><td>用 Python 构造、捕获和解析数据包的库，常用于网络协议逆向与测试。</td></tr>
<tr><td><a href="https://github.com/wireshark/wireshark"><img src="images/wireshark-gui.png" width="160" alt="wireshark/wireshark"></a></td><td><a href="https://github.com/wireshark/wireshark"><b>wireshark</b></a><br><sub>wireshark</sub></td><td>看清网络上的每一个数据包</td></tr>
<tr><td><a href="https://github.com/postlund/pyatv"><img src="https://opengraph.githubassets.com/1/postlund/pyatv" width="160" alt="postlund/pyatv"></a></td><td><a href="https://github.com/postlund/pyatv"><b>pyatv</b></a><br><sub>postlund</sub></td><td>用 Python 控制 Apple TV 和 AirPlay 设备</td></tr>
<tr><td><a href="https://github.com/ehmo/imsg"><img src="images/ehmo-imsg-og.png" width="160" alt="ehmo/imsg"></a></td><td><a href="https://github.com/ehmo/imsg"><b>imsg</b></a><br><sub>ehmo</sub></td><td>用纯 Rust 从零重写了苹果闭源的 iMessage 协议，让你不用苹果软件也能收发消息。</td></tr>
<tr><td><a href="https://github.com/a-funk/open-appleremote"><img src="images/badged/a-funk-open-appleremote.webp" alt="a-funk/open-appleremote (Linux)" width="160"></a></td><td><a href="https://github.com/a-funk/open-appleremote"><b>open-appleremote</b></a><br><sub>a-funk</sub></td><td>在 Linux 上用第一代 Siri 遥控器，连手势也支持</td></tr>
<tr><td></td><td><a href="https://github.com/unixoide/5th-echelon"><b>5th Echelon</b></a></td><td>社区运营的专用服务器，让《细胞分裂》系列（尤其是《黑名单》）在官方服务器关闭后还能继续多人联机。</td></tr>
<tr><td></td><td><a href="https://github.com/DarkEnergyProcessor/NPPS4"><b>NPPS4</b></a></td><td>开源的私人服务器，复现已停服的手游《Love Live! 学园偶像祭》的在线功能。</td></tr>
<tr><td><a href="https://github.com/Slyvan25/OpenGHub"><img src="images/badged/Slyvan25-OpenGHub.webp" alt="Slyvan25/OpenGHub (Linux)" width="160"></a></td><td><a href="https://github.com/Slyvan25/OpenGHub"><b>OpenGHub</b></a><br><sub>Slyvan25</sub></td><td>在 Linux 上不用 G HUB 也能控制罗技外设</td></tr>
<tr><td></td><td><a href="https://github.com/Echiiiro453/muse-gateway"><b>muse-gateway</b></a><br><sub>Echiiiro453</sub></td><td>通过逆向工程还原了 Meta Muse AI 的闭源通信协议，做成了本地可用的 API 网关</td></tr>
<tr><td><a href="https://github.com/EndLess728/MiTV-Remote"><img src="images/badged/EndLess728-MiTV-Remote.webp" alt="EndLess728/MiTV-Remote (macOS, Android, iOS)" width="160"></a></td><td><a href="https://github.com/EndLess728/MiTV-Remote"><b>MiTV-Remote</b></a><br><sub>EndLess728</sub></td><td>在 Mac、安卓、iPhone 上用 Wi-Fi 遥控小米电视</td></tr>
<tr><td><a href="https://github.com/B-Howell/soundconnect-desktop"><img src="images/badged/B-Howell-soundconnect-desktop.webp" alt="B-Howell/soundconnect-desktop (Windows)" width="160"></a></td><td><a href="https://github.com/B-Howell/soundconnect-desktop"><b>soundconnect-desktop</b></a><br><sub>B-Howell</sub></td><td>在 Windows 桌面上控制索尼蓝牙耳机</td></tr>
<tr><td></td><td><a href="https://github.com/ethanntann/massage-chair-mcp"><b>massage-chair-mcp</b></a><br><sub>ethanntann</sub></td><td>逆向了闭源的 OSIM uDiva3 按摩椅蓝牙协议，做成 MCP 服务器，让 AI 智能体可以控制这把椅子。</td></tr>
<tr><td><a href="https://github.com/notBlubbll/pg-decomp"><img src="https://opengraph.githubassets.com/1/notBlubbll/pg-decomp" width="160" alt="pg-decomp"></a></td><td><a href="https://github.com/notBlubbll/pg-decomp"><b>pg-decomp</b></a></td><td>通过纯粹逆向已发布的二进制文件，还原 2014 年闭源游戏 Pangenesis 的网络协议和服务器行为的文档。</td></tr>
<tr><td></td><td><a href="https://github.com/Chrissieleinchen/dooya-nobily-cc1101"><b>dooya-nobily-cc1101</b></a></td><td>Dooya/Nobily（PR5）433 MHz 卷帘门协议的逆向工程，带 ESP32 + CC1101 嗅探器、发送器和 Web UI 固件。</td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+4)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td></td><td><a href="https://github.com/squirelworks/Graal_analysis"><b>Graal_analysis</b></a><br><sub>squirelworks</sub></td><td>对老牌在线游戏《Graal》的详细逆向工程笔记，涵盖网络协议、文件格式、NPC脚本语言和客户端内部机制。</td></tr>
<tr><td><a href="https://github.com/koprjaa/gree-local"><img src="https://opengraph.githubassets.com/1/koprjaa/gree-local" width="160" alt="gree-local"></a></td><td><a href="https://github.com/koprjaa/gree-local"><b>gree-local</b></a></td><td>通过逆向格力空调闭源 WiFi 模块协议，实现的开源本地控制器，无需厂商云端或官方 App 即可控制。</td></tr>
<tr><td></td><td><a href="https://github.com/OhrElyon26/dplayx"><b>dplayx</b></a><br><sub>OhrElyon26</sub></td><td>用Rust从零干净重写了微软老的DirectPlay网络库（2/3/4版加Lobby），让Windows程序不用原来的闭源DLL也能用它。</td></tr>
<tr><td></td><td><a href="https://github.com/zhendongjia/feishu-open-client"><b>feishu-open-client</b></a><br><sub>zhendongjia</sub></td><td>独立重写了飞书桌面端协议的开源客户端，不用官方软件也能连接。</td></tr>
</table>

</details>


<a id="atlas-firmware"></a>

## 固件 / 驱动

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/ReFirmLabs/binwalk"><img src="https://raw.githubusercontent.com/ReFirmLabs/binwalk/master/images/output.png" width="160" alt="ReFirmLabs/binwalk"></a></td><td><a href="https://github.com/ReFirmLabs/binwalk"><b>binwalk</b></a><br><sub>ReFirmLabs</sub></td><td>找出并提取固件镜像里藏着的东西</td></tr>
<tr><td><a href="https://github.com/QuixiAI/nvdriver"><img src="images/nvdriver.png" width="160" alt="nvdriver"></a></td><td><a href="https://github.com/QuixiAI/nvdriver"><b>nvdriver</b></a></td><td>用 Rust 写的开源 Linux 内核 NVIDIA 显卡驱动，从闭源驱动逆向而来（借助 AI 和 REA）。可直接替代官方驱动使用。</td></tr>
<tr><td><a href="https://github.com/qilingframework/qiling"><img src="https://raw.githubusercontent.com/qilingframework/theme.qiling.io/master/source/img/fuzzer.jpg?raw=true" width="160" alt="qilingframework/qiling"></a></td><td><a href="https://github.com/qilingframework/qiling"><b>qiling</b></a><br><sub>qilingframework</sub></td><td>跨系统、跨 CPU 模拟并插桩二进制</td></tr>
<tr><td></td><td><a href="https://github.com/LongSoft/UEFITool"><b>UEFITool</b></a><br><sub>LongSoft</sub></td><td>UEFI 固件镜像查看与编辑工具。新引擎的编辑功能仍未完成。</td></tr>
<tr><td><a href="https://github.com/chipsec/chipsec"><img src="https://chipsec.github.io/_static/chipsec_logo_transparent.png" width="160" alt="chipsec/chipsec"></a></td><td><a href="https://github.com/chipsec/chipsec"><b>chipsec</b></a><br><sub>chipsec</sub></td><td>用于评估 Intel/AMD 平台固件、BIOS 与 UEFI 安全性的分析框架。</td></tr>
<tr><td><a href="https://github.com/onekey-sec/unblob"><img src="images/unblob-terminal.png" width="160" alt="onekey-sec/unblob"></a></td><td><a href="https://github.com/onekey-sec/unblob"><b>unblob</b></a><br><sub>onekey-sec</sub></td><td>递归解包几乎所有固件和容器格式</td></tr>
<tr><td><a href="https://github.com/attify/firmware-analysis-toolkit">预览暂不可用 · 查看原项目</a></td><td><a href="https://github.com/attify/firmware-analysis-toolkit"><b>firmware-analysis-toolkit</b></a><br><sub>attify</sub></td><td>模拟运行物联网固件，安全地研究它</td></tr>
<tr><td><a href="https://github.com/travisgoodspeed/md380tools">预览暂不可用 · 查看原项目</a></td><td><a href="https://github.com/travisgoodspeed/md380tools"><b>md380tools</b></a><br><sub>travisgoodspeed</sub></td><td>TYT MD-380 对讲机的自制固件补丁</td></tr>
<tr><td><a href="https://github.com/ghidraninja/game-and-watch-backup"><img src="https://img.youtube.com/vi/-MzmoEFs0bQ/maxresdefault.jpg" width="160" alt="ghidraninja/game-and-watch-backup"></a></td><td><a href="https://github.com/ghidraninja/game-and-watch-backup"><b>game-and-watch-backup</b></a><br><sub>ghidraninja</sub></td><td>备份并恢复你自己的 Game &amp; Watch 固件</td></tr>
<tr><td></td><td><a href="https://github.com/iampaulc/open-camera-firmware"><b>Lumix UPD Toolkit</b></a></td><td>一个命令行工具，用来解密、解包并完整反编译松下 Lumix 相机的闭源固件，方便研究和改装。</td></tr>
<tr><td></td><td><a href="https://github.com/nicolvus/a6000-fw-decomp"><b>a6000-fw-decomp</b></a><br><sub>nicolvus</sub></td><td>用 REA 和 Ghidra 拆索尼 A6000 相机固件</td></tr>
<tr><td><a href="https://github.com/mwdmwd/sc26re"><img src="https://opengraph.githubassets.com/74949174984222a78faaa819af4b7e2ef4275ea8b59fcd9ba4cb250b2f0d1bde/mwdmwd/sc26re" width="160" alt="mwdmwd/sc26re"></a></td><td><a href="https://github.com/mwdmwd/sc26re"><b>sc26re</b></a><br><sub>mwdmwd</sub></td><td>尝试从零重写 2026 年 Steam 手柄官方固件的实验性开源固件，附带逆向工具。</td></tr>
<tr><td><a href="https://github.com/rwjblue/ft-891-firmware-study"><img src="https://opengraph.githubassets.com/1/rwjblue/ft-891-firmware-study" width="160" alt="rwjblue/ft-891-firmware-study"></a></td><td><a href="https://github.com/rwjblue/ft-891-firmware-study"><b>ft-891-firmware-study</b></a><br><sub>rwjblue</sub></td><td>对闭源的八重洲 FT-891 业余无线电固件的开源研究，包含清洁室实现的 H8SX 双 MCU 模拟器，以及对比原版与补丁版行为的 WebAssembly 实时演示。</td></tr>
<tr><td></td><td><a href="https://github.com/dbalsom/uPD765"><b>uPD765</b></a><br><sub>dbalsom</sub></td><td>对许多老电脑里用过的经典 NEC μPD765 软盘控制器芯片进行逆向工程。</td></tr>
<tr><td><a href="https://github.com/grisuno/VSL-DSP"><img src="https://opengraph.githubassets.com/1/grisuno/VSL-DSP" width="160" alt="grisuno/VSL-DSP"></a></td><td><a href="https://github.com/grisuno/VSL-DSP"><b>VSL-DSP</b></a><br><sub>grisuno</sub></td><td>PreSonus AudioBox VSL 声卡的 Linux 内核模块</td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+10)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td></td><td><a href="https://github.com/yuyoi/Sp-808-rosetta-looper-OS-"><b>Sp-808-rosetta-looper-OS-</b></a><br><sub>yuyoi</sub></td><td>逆向工程了罗兰 SP-808 采样器的系统后，做成可以当吉他循环器和 MPC 风格鼓机用的自定义固件。</td></tr>
<tr><td><a href="https://github.com/AZGDO/PROJECTNORTH"><img src="https://opengraph.githubassets.com/1/AZGDO/PROJECTNORTH" width="160" alt="PROJECTNORTH"></a></td><td><a href="https://github.com/AZGDO/PROJECTNORTH"><b>PROJECTNORTH</b></a></td><td>从零干净室重写的开源 Rust 实现，重新实现闭源的 Windows NT 内核，目标是兼容真实 Windows 驱动和行为。</td></tr>
<tr><td></td><td><a href="https://github.com/maci0/ad5m-decomp"><b>ad5m-decomp</b></a><br><sub>maci0</sub></td><td>从零重写并实现字节级完全一致的 FlashForge Adventurer 5M / 5M Pro 3D 打印机原版闭源固件和操作系统重建。</td></tr>
<tr><td></td><td><a href="https://github.com/Gadorach/dms3-firmware-analysis"><b>DMS3 firmware analysis</b></a></td><td>DMS3 PS2 改装芯片固件 2.4 Beta 7 的逆向工程和反编译：LFSR 闪存镜像、内核补丁、EELOAD、配置菜单和 FPGA 笔记。</td></tr>
<tr><td></td><td><a href="https://github.com/yukarikaname/open-mt7927-fw"><b>open-mt7927-fw</b></a></td><td>联发科 MT7927/MT6639（Filogic 380）WiFi 7 组合芯片的开源洁净室逆向工程和最小响应固件。在原版 mt7925e 驱动下实现真正的 Wi-Fi。</td></tr>
<tr><td></td><td><a href="https://github.com/alphalinux/mbm-decompiler"><b>mbm-decompiler</b></a></td><td>把老式 AlphaServer 机器上闭源的 Marvel MBM 固件反编译成 NASM 汇编，重新汇编后和原固件逐位一致，方便在源码层面打补丁。</td></tr>
<tr><td></td><td><a href="https://github.com/palaashatri/vostro-1550-touchpad-driver"><b>vostro-1550-touchpad-driver</b></a><br><sub>palaashatri</sub></td><td>戴尔 Vostro 1550 闭源 Alps 触控板的开源 Windows 驱动，用 REA 从厂商驱动逆向而来，已在真机测试。</td></tr>
<tr><td></td><td><a href="https://github.com/MohammadMD1383/dynacord-usb-linux"><b>dynacord-usb-linux</b></a></td><td>Dynacord PowerMate 3 / CMS 3 USB 数字音频与 MIDI 接口的洁净室逆向工程和 Linux Rust 驱动。</td></tr>
<tr><td><a href="https://github.com/ElDavoo/open-qca9377-firmware"><img src="https://opengraph.githubassets.com/1/ElDavoo/open-qca9377-firmware" width="160" alt="ElDavoo/open-qca9377-firmware"></a></td><td><a href="https://github.com/ElDavoo/open-qca9377-firmware"><b>open-qca9377-firmware</b></a><br><sub>ElDavoo</sub></td><td>为闭源的高通 Atheros QCA9377 Wi-Fi 芯片（部分三星平板使用）写的开源固件，支持监听模式并带硬件文档。</td></tr>
<tr><td></td><td><a href="https://github.com/asprintf/EspressifDecomp"><b>EspressifDecomp</b></a><br><sub>asprintf</sub></td><td>对 ESP32-H2 微控制器的 BootROM 进行字节匹配反编译。</td></tr>
</table>

</details>


<a id="atlas-security"></a>

## 安全 / 评测

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/morluto/rea/discussions/2254"><img src="images/rea-discussion-2254.png" width="160" alt="REA discussion #2254"></a></td><td><a href="https://github.com/morluto/rea/discussions/2254"><b>REA discussion #2254</b></a></td><td>分析去符号的 bzip2，并对照真实构建验证</td></tr>
<tr><td><a href="https://github.com/MobSF/Mobile-Security-Framework-MobSF"><img src="https://user-images.githubusercontent.com/4301109/76340877-a3dc4f00-62d2-11ea-8631-b4cc8d9e42ed.png" width="160" alt="MobSF/Mobile-Security-Framework-MobSF"></a></td><td><a href="https://github.com/MobSF/Mobile-Security-Framework-MobSF"><b>Mobile-Security-Framework-MobSF</b></a><br><sub>MobSF</sub></td><td>Automated mobile application security assessment workbench with static and dynamic analysis; not a source-reconstruction engine.</td></tr>
<tr><td></td><td><a href="https://github.com/ljagiello/ctf-skills"><b>ctf-skills</b></a><br><sub>ljagiello</sub></td><td>CTF agent skills for reversing and related challenge categories, with challenge routing and reproducible writeups.</td></tr>
<tr><td><a href="https://github.com/RyanDFIR/hindsight"><img src="https://raw.githubusercontent.com/RyanDFIR/hindsight/main/documentation/clearer-in-hindsight.jpg" width="160" alt="RyanDFIR/hindsight"></a></td><td><a href="https://github.com/RyanDFIR/hindsight"><b>hindsight</b></a><br><sub>RyanDFIR</sub></td><td>Browser-forensics parser that correlates Chromium and Firefox profile artifacts into timelines and exportable reports.</td></tr>
<tr><td><a href="https://github.com/doyensec/electronegativity"><img src="https://raw.githubusercontent.com/doyensec/electronegativity/master/docs/resources/img/electrodemo.gif" width="160" alt="doyensec/electronegativity"></a></td><td><a href="https://github.com/doyensec/electronegativity"><b>electronegativity</b></a><br><sub>doyensec</sub></td><td>Archived Electron static-analysis scanner for security misconfigurations and anti-patterns.</td></tr>
<tr><td><a href="https://github.com/pablodiazjorge/rea-lab"><img src="https://opengraph.githubassets.com/1/pablodiazjorge/rea-lab" width="160" alt="pablodiazjorge/rea-lab"></a></td><td><a href="https://github.com/pablodiazjorge/rea-lab"><b>rea-lab</b></a><br><sub>pablodiazjorge</sub></td><td>Windows + Ghidra 练习题和预注册的 REA 评测</td></tr>
<tr><td></td><td><a href="https://github.com/doyensec/ElectroNG"><b>ElectroNG</b></a><br><sub>doyensec</sub></td><td>Open-source successor to Electronegativity for auditing Electron security configurations and implementation patterns.</td></tr>
<tr><td></td><td><a href="https://github.com/yyy1093884946-dev/vm-forensics-re-lab"><b>VM Forensics RE Lab</b></a></td><td>在隔离的 Windows 虚拟机里逆向分析恶意样本的工具集。包含动态取证、内存重建，以及一个 MCP 服务器让 AI 代理控制整个实验室。</td></tr>
<tr><td><a href="https://github.com/NullLabTests/OpenBSD_netcat_REA"><img src="https://raw.githubusercontent.com/NullLabTests/OpenBSD_netcat_REA/main/assets/rea-pipeline.png" width="160" alt="NullLabTests/OpenBSD_netcat_REA"></a></td><td><a href="https://github.com/NullLabTests/OpenBSD_netcat_REA"><b>OpenBSD_netcat_REA</b></a><br><sub>NullLabTests</sub></td><td>用 REA + Ghidra 静态分析 netcat-openbsd</td></tr>
<tr><td><a href="https://github.com/UnknownHacker1/rea-groundtruth"><img src="https://opengraph.githubassets.com/1/UnknownHacker1/rea-groundtruth" width="160" alt="UnknownHacker1/rea-groundtruth"></a></td><td><a href="https://github.com/UnknownHacker1/rea-groundtruth"><b>rea-groundtruth</b></a><br><sub>UnknownHacker1</sub></td><td>拿真实源码检验 REA 的分析报告</td></tr>
<tr><td><a href="https://github.com/az9713/REA-demo"><img src="https://opengraph.githubassets.com/1/az9713/REA-demo" width="160" alt="az9713/REA-demo"></a></td><td><a href="https://github.com/az9713/REA-demo"><b>REA-demo</b></a><br><sub>az9713</sub></td><td>让 REA 分析它自己，附可证伪的预测</td></tr>
</table>

<a id="atlas-tooling"></a>

## 逆向工具

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/morluto/rea"><img src="https://raw.githubusercontent.com/morluto/rea/main/docs/assets/rea-hopper-analysis.png" width="160" alt="morluto/rea"></a></td><td><a href="https://github.com/morluto/rea"><b>rea</b></a><br><sub>morluto</sub></td><td>Evidence-oriented CLI and MCP toolkit for native, Android, JavaScript/Electron and firmware analysis; third-party engines are separate.</td></tr>
<tr><td><a href="https://github.com/NationalSecurityAgency/ghidra"><img src="images/ghidra-gui.png" width="160" alt="NationalSecurityAgency/ghidra"></a></td><td><a href="https://github.com/NationalSecurityAgency/ghidra"><b>ghidra</b></a><br><sub>NationalSecurityAgency</sub></td><td>NSA 开源的免费反编译/反汇编套件</td></tr>
<tr><td></td><td><a href="https://github.com/ChromeDevTools/chrome-devtools-mcp"><b>chrome-devtools-mcp</b></a><br><sub>ChromeDevTools</sub></td><td>Official Chrome DevTools integration for agent-driven browser inspection, network debugging, performance traces and automation.</td></tr>
<tr><td><a href="https://github.com/storytold/craft-anything"><img src="https://raw.githubusercontent.com/storytold/craft-anything/main/docs/images/workbench.png" width="160" alt="storytold/craft-anything"></a></td><td><a href="https://github.com/storytold/craft-anything"><b>craft-anything</b></a><br><sub>storytold</sub></td><td>面向网站、应用与游戏的 Rust 逆向分析和 AI 重建工作台，提供 CLI/MCP；处于早期 Alpha，部分动态分析与代理集成尚未充分验证。</td></tr>
<tr><td><a href="https://github.com/WerWolv/ImHex"><img src="images/imhex-gui.png" width="160" alt="WerWolv/ImHex"></a></td><td><a href="https://github.com/WerWolv/ImHex"><b>ImHex</b></a><br><sub>WerWolv</sub></td><td>带模式语言、能帮你解析结构的十六进制编辑器</td></tr>
<tr><td><a href="https://github.com/skylot/jadx"><img src="https://user-images.githubusercontent.com/118523/142730720-839f017e-38db-423e-b53f-39f5f0a0316f.png" width="160" alt="skylot/jadx"></a></td><td><a href="https://github.com/skylot/jadx"><b>jadx</b></a><br><sub>skylot</sub></td><td>把安卓 APK 还原成可读的 Java</td></tr>
<tr><td><a href="https://github.com/x64dbg/x64dbg"><img src="https://raw.githubusercontent.com/x64dbg/x64dbg/development/.github/screenshots/cpu-light.png" width="160" alt="x64dbg/x64dbg"></a></td><td><a href="https://github.com/x64dbg/x64dbg"><b>x64dbg</b></a><br><sub>x64dbg</sub></td><td>Windows 程序首选的开源调试器</td></tr>
<tr><td><a href="https://github.com/zhaoxuya520/reverse-skill"><img src="https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@main/reverse-skill/reverse-skill.webp" width="160" alt="zhaoxuya520/reverse-skill"></a></td><td><a href="https://github.com/zhaoxuya520/reverse-skill"><b>reverse-skill</b></a><br><sub>zhaoxuya520</sub></td><td>Agent skill router and playbooks for Android, native binaries, JavaScript, CTF and firmware, with evidence and reporting workflows.</td></tr>
<tr><td></td><td><a href="https://github.com/microsoft/playwright-mcp"><b>playwright-mcp</b></a><br><sub>microsoft</sub></td><td>Official Playwright MCP server for structured accessibility-based browser interaction and exploratory testing.</td></tr>
<tr><td><a href="https://github.com/iBotPeaches/Apktool"><img src="images/apktool-terminal.png" width="160" alt="iBotPeaches/Apktool"></a></td><td><a href="https://github.com/iBotPeaches/Apktool"><b>Apktool</b></a><br><sub>iBotPeaches</sub></td><td>解包、阅读并重新打包安卓 APK</td></tr>
<tr><td><a href="https://github.com/icsharpcode/ILSpy"><img src="https://opengraph.githubassets.com/1/icsharpcode/ILSpy" width="160" alt="icsharpcode/ILSpy"></a></td><td><a href="https://github.com/icsharpcode/ILSpy"><b>ILSpy</b></a><br><sub>icsharpcode</sub></td><td>把任意 .NET 程序集还原成 C#</td></tr>
<tr><td><a href="https://github.com/radareorg/radare2"><img src="https://raw.githubusercontent.com/radareorg/radare2/master/doc/images/shot.png" width="160" alt="radareorg/radare2"></a></td><td><a href="https://github.com/radareorg/radare2"><b>radare2</b></a><br><sub>radareorg</sub></td><td>可脚本化的命令行逆向框架</td></tr>
<tr><td><a href="https://github.com/frida/frida"><img src="images/frida-terminal.png" width="160" alt="frida/frida"></a></td><td><a href="https://github.com/frida/frida"><b>frida</b></a><br><sub>frida</sub></td><td>注入任意平台上运行中的程序，实时改写行为</td></tr>
<tr><td><a href="https://github.com/rizinorg/cutter"><img src="https://raw.githubusercontent.com/rizinorg/cutter/dev/docs/source/images/screenshot.png" width="160" alt="rizinorg/cutter"></a></td><td><a href="https://github.com/rizinorg/cutter"><b>cutter</b></a><br><sub>rizinorg</sub></td><td>基于 Rizin 的友好逆向图形界面</td></tr>
<tr><td><a href="https://github.com/kalil0321/reverse-api-engineer"><img src="images/reverse-api-engineer.png" width="160" alt="kalil0321/reverse-api-engineer"></a></td><td><a href="https://github.com/kalil0321/reverse-api-engineer"><b>reverse-api-engineer</b></a><br><sub>kalil0321</sub></td><td>一个命令行工具，观察网站在浏览器里的网络请求，然后让 AI 编程助手把发现的隐藏接口写成可以直接调用的类型安全客户端。支持 Claude Code、Codex、Cursor 等。MIT 协议。</td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+216)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/microsoft/playwright-cli"><img src="https://github.com/user-attachments/assets/99df739d-106a-4520-b004-bb315db41da7" width="160" alt="microsoft/playwright-cli"></a></td><td><a href="https://github.com/microsoft/playwright-cli"><b>playwright-cli</b></a><br><sub>microsoft</sub></td><td>Playwright command-line browser actions and reusable agent skills for screenshots, selectors, recordings and testing.</td></tr>
<tr><td><a href="https://github.com/Gallopsled/pwntools"><img src="https://raw.githubusercontent.com/Gallopsled/pwntools/stable/docs/source/logo.png?raw=true" width="160" alt="Gallopsled/pwntools"></a></td><td><a href="https://github.com/Gallopsled/pwntools"><b>pwntools</b></a><br><sub>Gallopsled</sub></td><td>Python framework for CTF experiments and binary-analysis automation; component licenses vary.</td></tr>
<tr><td><a href="https://github.com/mrexodia/ida-pro-mcp"><img src="https://img.youtube.com/vi/iFxNuk3kxhk/0.jpg" width="160" alt="mrexodia/ida-pro-mcp"></a></td><td><a href="https://github.com/mrexodia/ida-pro-mcp"><b>ida-pro-mcp</b></a><br><sub>mrexodia</sub></td><td>IDA Pro MCP 桥接；上游现推荐使用 Hex-Rays 官方 HexRaysSA/ida-mcp。</td></tr>
<tr><td></td><td><a href="https://github.com/Jakeschincariol/replica-skill"><b>replica-skill</b></a><br><sub>Jakeschincariol</sub></td><td>A clean-room product-reconstruction skill suite for researching public interfaces, planning original implementations and checking functional and visual parity.</td></tr>
<tr><td><a href="https://github.com/LaurieWired/GhidraMCP"><img src="https://github.com/user-attachments/assets/4986d702-be3f-4697-acce-aea55cd79ad3" width="160" alt="LaurieWired/GhidraMCP"></a></td><td><a href="https://github.com/LaurieWired/GhidraMCP"><b>GhidraMCP</b></a><br><sub>LaurieWired</sub></td><td>一个桥接工具，让 AI 助手（比如 Claude）能直接控制免费的逆向工具 Ghidra。AI 可以帮你反编译程序、给函数改名、分析二进制文件。</td></tr>
<tr><td><a href="https://github.com/dnSpyEx/dnSpy"><img src="https://raw.githubusercontent.com/dnSpyEx/dnSpy/master/images/debug-animated.gif" width="160" alt="dnSpyEx/dnSpy"></a></td><td><a href="https://github.com/dnSpyEx/dnSpy"><b>dnSpy</b></a><br><sub>dnSpyEx</sub></td><td>无需源码即可调试和修改 .NET 程序集</td></tr>
<tr><td><a href="https://github.com/pwndbg/pwndbg"><img src="https://github.com/pwndbg/pwndbg/assets/150354584/77b2e438-898f-416f-a989-4bef30759627" width="160" alt="pwndbg/pwndbg"></a></td><td><a href="https://github.com/pwndbg/pwndbg"><b>pwndbg</b></a><br><sub>pwndbg</sub></td><td>GDB and LLDB extension for low-level debugging and reverse engineering; LLDB support is still early-stage.</td></tr>
<tr><td></td><td><a href="https://github.com/wtsxdev/reverse-engineering"><b>reverse-engineering</b></a><br><sub>wtsxDev</sub></td><td>经典的逆向工程资源、工具与学习资料精选列表</td></tr>
<tr><td><a href="https://github.com/unicorn-engine/unicorn"><img src="https://raw.githubusercontent.com/unicorn-engine/unicorn/master/docs/unicorn-logo.png" width="160" alt="unicorn-engine/unicorn"></a></td><td><a href="https://github.com/unicorn-engine/unicorn"><b>unicorn</b></a><br><sub>unicorn-engine</sub></td><td>Multi-architecture CPU emulation framework for isolated code execution, instrumentation and reverse-engineering experiments.</td></tr>
<tr><td><a href="https://github.com/sensepost/objection"><img src="https://raw.githubusercontent.com/sensepost/objection/master/images/objection.png" width="160" alt="sensepost/objection"></a></td><td><a href="https://github.com/sensepost/objection"><b>objection</b></a><br><sub>sensepost</sub></td><td>Frida-based runtime exploration and security assessment toolkit for authorized Android and iOS applications.</td></tr>
<tr><td><a href="https://github.com/angr/angr">预览暂不可用 · 查看原项目</a></td><td><a href="https://github.com/angr/angr"><b>angr</b></a><br><sub>angr</sub></td><td>在 Python 里做符号执行和二进制分析</td></tr>
<tr><td><a href="https://github.com/qybaihe/bla"><img src="images/bla-og.png" width="160" alt="qybaihe/bla"></a></td><td><a href="https://github.com/qybaihe/bla"><b>bla</b></a><br><sub>qybaihe</sub></td><td>给软件构建产物加上诱饵和噪声，让 AI 逆向工具浪费大量 token，程序本身运行完全一样。</td></tr>
<tr><td><a href="https://github.com/capstone-engine/capstone"><img src="https://www.capstone-engine.org/img/capstone.png" width="160" alt="capstone-engine/capstone"></a></td><td><a href="https://github.com/capstone-engine/capstone"><b>capstone</b></a><br><sub>capstone-engine</sub></td><td>多架构反汇编框架，常被逆向工具作为底层引擎使用。</td></tr>
<tr><td></td><td><a href="https://github.com/4lwayz/portwatch-vi"><b>portwatch-vi</b></a><br><sub>4lwayz</sub></td><td>实时追踪社区把《GTA6》重编译或模拟到 PC 的进展</td></tr>
<tr><td></td><td><a href="https://github.com/SimoneAvogadro/android-reverse-engineering-skill"><b>android-reverse-engineering-skill</b></a><br><sub>SimoneAvogadro</sub></td><td>Android static-analysis skill for APK/XAPK/JAR/AAR inspection, Kotlin metadata recovery and HTTP API documentation.</td></tr>
<tr><td><a href="https://github.com/avast/retdec"><img src="https://user-images.githubusercontent.com/20342097/35865940-2288d66a-0b56-11e8-9a92-d154b7111053.png" width="160" alt="avast/retdec"></a></td><td><a href="https://github.com/avast/retdec"><b>retdec</b></a><br><sub>avast</sub></td><td>把多种架构的机器码反编译成 C</td></tr>
<tr><td></td><td><a href="https://github.com/WebAssembly/wabt"><b>wabt</b></a><br><sub>WebAssembly</sub></td><td>WebAssembly toolkit for binary/text conversion, validation, disassembly, interpretation and C translation.</td></tr>
<tr><td></td><td><a href="https://github.com/elripalda/RecompLauncher"><b>RecompLauncher</b></a></td><td>一个启动器，能一站式查找、安装、更新和游玩各种 PC 重编译项目。</td></tr>
<tr><td><a href="https://github.com/sai2fast/zword"><img src="images/zword-og.png" width="160" alt="sai2fast/zword"></a></td><td><a href="https://github.com/sai2fast/zword"><b>zword</b></a><br><sub>sai2fast</sub></td><td>专为 AI 代理打造的快速逆向工程引擎：几秒钟内反编译整个二进制文件，每个答案都有原始字节作为证据。</td></tr>
<tr><td><a href="https://github.com/albertan017/LLM4Decompile"><img src="https://raw.githubusercontent.com/albertan017/LLM4Decompile/main/samples/results_refine_final.png" width="160" alt="albertan017/LLM4Decompile"></a></td><td><a href="https://github.com/albertan017/LLM4Decompile"><b>LLM4Decompile</b></a><br><sub>albertan017</sub></td><td>基于 LLM 的二进制反编译研究模型与工具（开源权重）。</td></tr>
<tr><td><a href="https://github.com/bethington/ghidra-mcp"><img src="https://opengraph.githubassets.com/644e077ce9f66c8c04b0eb062e65f17bc2869f1f79bcf2ae86302fa537cc8e5a/bethington/ghidra-mcp" width="160" alt="bethington/ghidra-mcp"></a></td><td><a href="https://github.com/bethington/ghidra-mcp"><b>ghidra-mcp</b></a><br><sub>bethington</sub></td><td>给 AI 代理提供 200 多个工具的 MCP 服务器，让它们能在 Ghidra 里做逆向工程。</td></tr>
<tr><td><a href="https://github.com/mandiant/capa"><img src="https://raw.githubusercontent.com/mandiant/capa/master/doc/img/capa_web_explorer.png" width="160" alt="mandiant/capa"></a></td><td><a href="https://github.com/mandiant/capa"><b>capa</b></a><br><sub>mandiant</sub></td><td>问一个程序“你能干什么”，得到映射到 ATT&amp;CK 的答案</td></tr>
<tr><td></td><td><a href="https://github.com/androguard/androguard"><b>androguard</b></a><br><sub>androguard</sub></td><td>Python framework for APK/DEX structure and cross-reference analysis; development-branch capabilities may differ from PyPI releases.</td></tr>
<tr><td><a href="https://github.com/jindrapetrik/jpexs-decompiler"><img src="https://opengraph.githubassets.com/09d3f466eb016a2b461e6bbdcdc6c315e0326711842654edc2fd7dd9d77f5eaf/jindrapetrik/jpexs-decompiler" width="160" alt="jindrapetrik/jpexs-decompiler"></a></td><td><a href="https://github.com/jindrapetrik/jpexs-decompiler"><b>jpexs-decompiler</b></a><br><sub>jindrapetrik</sub></td><td>免费开源的 Adobe Flash SWF 反编译器和编辑器，可以提取和修改 ActionScript、图片和声音。</td></tr>
<tr><td></td><td><a href="https://github.com/aicodeking/leanrea"><b>leanrea</b></a><br><sub>aicodeking</sub></td><td>轻量 skill，替代 REA 的 MCP 层，让 agent 直接调用 CLI 工具</td></tr>
<tr><td></td><td><a href="https://github.com/alphaSeclab/awesome-reverse-engineering"><b>awesome-reverse-engineering</b></a><br><sub>alphaSeclab</sub></td><td>覆盖主流平台与领域的大型逆向工程工具与资源精选列表。</td></tr>
<tr><td><a href="https://github.com/rizinorg/rizin"><img src="https://rizin.re/images/rizin_preview.png" width="160" alt="rizinorg/rizin"></a></td><td><a href="https://github.com/rizinorg/rizin"><b>rizin</b></a><br><sub>rizinorg</sub></td><td>源自 radare2 的 UNIX 风格逆向框架</td></tr>
<tr><td><a href="https://github.com/mandiant/flare-floss"><img src="images/floss-terminal.png" width="160" alt="mandiant/flare-floss"></a></td><td><a href="https://github.com/mandiant/flare-floss"><b>flare-floss</b></a><br><sub>mandiant</sub></td><td>把恶意软件里隐藏、混淆的字符串挖出来</td></tr>
<tr><td><a href="https://github.com/JusticeRage/Gepetto"><img src="https://raw.githubusercontent.com/JusticeRage/Gepetto/main/readme/usage.png?raw=true" width="160" alt="JusticeRage/Gepetto"></a></td><td><a href="https://github.com/JusticeRage/Gepetto"><b>Gepetto</b></a><br><sub>JusticeRage</sub></td><td>IDA Pro 插件，用语言模型在逆向过程中解释、重命名和注释函数。</td></tr>
<tr><td></td><td><a href="https://github.com/SubmitGame/awesome-decomp-games"><b>awesome-decomp-games</b></a><br><sub>SubmitGame</sub></td><td>评级并自动刷新的游戏反编译、静态重编译、源码移植与引擎重制列表</td></tr>
<tr><td><a href="https://github.com/google/bindiff"><img src="https://zynamics.com/images/bindiff_scr1_s.gif" width="160" alt="google/bindiff"></a></td><td><a href="https://github.com/google/bindiff"><b>bindiff</b></a><br><sub>google</sub></td><td>找出两个版本二进制之间改了什么</td></tr>
<tr><td><a href="https://github.com/zinja-coder/jadx-ai-mcp"><img src="https://raw.githubusercontent.com/zinja-coder/jadx-ai-mcp/jadx-ai/docs/assets/img_3.png" width="160" alt="zinja-coder/jadx-ai-mcp"></a></td><td><a href="https://github.com/zinja-coder/jadx-ai-mcp"><b>jadx-ai-mcp</b></a><br><sub>zinja-coder</sub></td><td>JADX 的 MCP 插件，让 AI Agent 反编译并浏览 Android APK / DEX。</td></tr>
<tr><td><a href="https://github.com/j4k0xb/webcrack"><img src="https://user-images.githubusercontent.com/55899582/231488871-e83fb827-1b25-4ec9-a326-b14244677e87.png" width="160" alt="j4k0xb/webcrack"></a></td><td><a href="https://github.com/j4k0xb/webcrack"><b>webcrack</b></a><br><sub>j4k0xb</sub></td><td>JavaScript deobfuscation and bundle-unpacking tool for supported obfuscator.io, webpack and Browserify patterns.</td></tr>
<tr><td></td><td><a href="https://github.com/morluto/awesome-reverse-engineering"><b>awesome-reverse-engineering</b></a><br><sub>morluto</sub></td><td>逆向工具与学习资源的精选入门列表（二进制、应用、固件、格式、协议）。由 REA 作者维护。</td></tr>
<tr><td></td><td><a href="https://github.com/P4nda0s/reverse-skills"><b>reverse-skills</b></a><br><sub>P4nda0s</sub></td><td>Skills for interpreting IDA exports, recovering symbols and structures, and Frida/Unicorn-assisted analysis; MIT is claimed only in the README.</td></tr>
<tr><td><a href="https://github.com/cranebeaker/coop-anything"><img src="https://coopanything.app/assets/share/home.jpg?v=36a840d06a" width="160" alt="cranebeaker/coop-anything"></a></td><td><a href="https://github.com/cranebeaker/coop-anything"><b>coop-anything</b></a><br><sub>cranebeaker</sub></td><td>用 REA 调查入口，为单机游戏添加合作模式的 MCP 服务器与技能</td></tr>
<tr><td></td><td><a href="https://github.com/vmoranv/jshookmcp"><b>jshookmcp</b></a><br><sub>vmoranv</sub></td><td>给 AI 代理用的一个 MCP 服务器：能挂钩网页、抓网络流量、还原混淆的 JavaScript、反汇编 WASM 并检查进程，内置 700 多个工具，先从轻量档位开始，不会一下子把模型撑爆。</td></tr>
<tr><td></td><td><a href="https://github.com/P4nda0s/IDA-NO-MCP"><b>IDA-NO-MCP</b></a><br><sub>P4nda0s</sub></td><td>Exports IDA decompilation and call relationships into agent-readable files; no explicit root license file was found.</td></tr>
<tr><td><a href="https://github.com/alexgaoth/awesome-reverse-engineered"><img src="https://raw.githubusercontent.com/alexgaoth/awesome-reverse-engineered/main/assets/site.png" width="160" alt="alexgaoth/awesome-reverse-engineered"></a></td><td><a href="https://github.com/alexgaoth/awesome-reverse-engineered"><b>awesome-reverse-engineered</b></a><br><sub>alexgaoth</sub></td><td>一个很大的可搜索目录，收录了超过 1.7 万个开源项目。这些项目存在是因为有人把闭源的应用、游戏、API 或设备逆向了。它还有自己的搜索网站和 MCP，方便 AI 查询。</td></tr>
<tr><td><a href="https://github.com/HexRaysSA/ida-mcp"><img src="https://opengraph.githubassets.com/1/HexRaysSA/ida-mcp" width="160" alt="HexRaysSA/ida-mcp"></a></td><td><a href="https://github.com/HexRaysSA/ida-mcp"><b>ida-mcp</b></a><br><sub>HexRaysSA</sub></td><td>Hex-Rays 官方的 IDA MCP 服务</td></tr>
<tr><td></td><td><a href="https://github.com/revng/revng"><b>revng</b></a><br><sub>revng</sub></td><td>开源反编译器和二进制分析工具，把机器码变成可读的 C 代码，新出的 rev.ng Studio 让 AI 代理能直接用它</td></tr>
<tr><td><a href="https://github.com/emirmrkaljevic/usb-rea"><img src="https://opengraph.githubassets.com/6e873c6821a4c8480f570968565e8061c94187676f2e91e4e3003b77284bc52c/emirmrkaljevic/usb-rea" width="160" alt="emirmrkaljevic/usb-rea"></a></td><td><a href="https://github.com/emirmrkaljevic/usb-rea"><b>usb-rea</b></a><br><sub>emirmrkaljevic</sub></td><td>读取闭源 Windows 厂商软件的 USB 抓包，推断出通信协议，并生成可在 Linux 上使用的免费开源 Python 驱动。</td></tr>
<tr><td></td><td><a href="https://github.com/WhiteNightShadow/hello_js_reverse_skill"><b>hello_js_reverse_skill</b></a><br><sub>WhiteNightShadow</sub></td><td>A JavaScript-analysis skill that routes signature, obfuscation, cookie and WASM investigations through controlled experiments and browser evidence.</td></tr>
<tr><td></td><td><a href="https://github.com/LING71671/open-reverselab"><b>open-reverselab</b></a><br><sub>LING71671</sub></td><td>Agent-oriented reverse-engineering workbench combining MCP tools, a knowledge base and evidence workspaces; review the license and disclaimer.</td></tr>
<tr><td><a href="https://github.com/Noelo-Lab/kuna"><img src="https://raw.githubusercontent.com/Noelo-Lab/kuna/main/assets/kuna_transparent.png" width="160" alt="Noelo-Lab/kuna"></a></td><td><a href="https://github.com/Noelo-Lab/kuna"><b>kuna</b></a><br><sub>Noelo-Lab</sub></td><td>一个面向AI智能体优先的反编译器，用Rust从Ghidra移植而来，专门设计成让AI代理能自动持续改进它。</td></tr>
<tr><td></td><td><a href="https://github.com/webrecorder/browsertrix-crawler"><b>browsertrix-crawler</b></a><br><sub>webrecorder</sub></td><td>High-fidelity browser-based crawler that captures web content through CDP inside a standalone container.</td></tr>
<tr><td><a href="https://github.com/ghidraninja/ghidra_scripts"><img src="https://raw.githubusercontent.com/ghidraninja/ghidra_scripts/master/images/binwalk.png" width="160" alt="ghidraninja/ghidra_scripts"></a></td><td><a href="https://github.com/ghidraninja/ghidra_scripts"><b>ghidra_scripts</b></a><br><sub>ghidraninja</sub></td><td>实用 Ghidra 脚本合集，从 binwalk 到 YARA</td></tr>
<tr><td><a href="https://github.com/pionxzh/wakaru"><img src="https://wakarujs.com/public/og.png" width="160" alt="pionxzh/wakaru"></a></td><td><a href="https://github.com/pionxzh/wakaru"><b>wakaru</b></a><br><sub>pionxzh</sub></td><td>JavaScript decompiler and bundle unpacker that recovers readable modules and modern syntax from minified or transpiled production builds.</td></tr>
<tr><td><a href="https://github.com/MiaAI-Lab/sparkDash"><img src="https://mia-ai.net/assets/img/lab/projects/sparkdash/overview-1600.webp" width="160" alt="MiaAI-Lab/sparkDash"></a></td><td><a href="https://github.com/MiaAI-Lab/sparkDash"><b>sparkDash</b></a><br><sub>MiaAI-Lab</sub></td><td>集成 REA 长时分析任务、按需加载结果的多设备仪表盘</td></tr>
<tr><td><a href="https://github.com/cyberkaida/reverse-engineering-assistant"><img src="images/reva-card.jpg" width="160" alt="cyberkaida/reverse-engineering-assistant"></a></td><td><a href="https://github.com/cyberkaida/reverse-engineering-assistant"><b>reverse-engineering-assistant</b></a><br><sub>cyberkaida</sub></td><td>另一种让 AI 控制 Ghidra（NSA 出的免费逆向工具）的方法。它给 AI 很多小而专注的工具，这样分析大程序时不容易晕。</td></tr>
<tr><td><a href="https://github.com/blacktop/ida-mcp-rs"><img src="https://opengraph.githubassets.com/8729f700f6267ca12213d15d55e25f6672c02f157cf8ee6b90047f3319becc44/blacktop/ida-mcp-rs" width="160" alt="blacktop/ida-mcp-rs"></a></td><td><a href="https://github.com/blacktop/ida-mcp-rs"><b>ida-mcp-rs</b></a><br><sub>blacktop</sub></td><td>一个快速的无界面 MCP 服务器，让 AI 智能体不用图形界面就能驱动 IDA Pro，特别适合苹果二进制和共享缓存。</td></tr>
<tr><td><a href="https://github.com/zinja-coder/jadx-mcp-server"><img src="https://raw.githubusercontent.com/zinja-coder/jadx-mcp-server/main/static/image.png" width="160" alt="zinja-coder/jadx-mcp-server"></a></td><td><a href="https://github.com/zinja-coder/jadx-mcp-server"><b>jadx-mcp-server</b></a><br><sub>zinja-coder</sub></td><td>MCP server that exposes Android decompilation context through the companion JADX-AI-MCP plugin.</td></tr>
<tr><td><a href="https://github.com/venshine/decompile-apk"><img src="https://raw.githubusercontent.com/venshine/decompile-apk/master/screenshot/demo.gif" width="160" alt="venshine/decompile-apk"></a></td><td><a href="https://github.com/venshine/decompile-apk"><b>decompile-apk</b></a><br><sub>venshine</sub></td><td>自动化开源工具，把 Android APK 反编译成可读的 Java 源码和资源文件。</td></tr>
<tr><td><a href="https://github.com/symgraph/GhidrAssist"><img src="https://github.com/user-attachments/assets/f5476e0d-5e30-4855-90a9-e0dbf39e16c7" width="160" alt="symgraph/GhidrAssist"></a></td><td><a href="https://github.com/symgraph/GhidrAssist"><b>GhidrAssist</b></a><br><sub>symgraph</sub></td><td>Ghidra 的 LLM 扩展，辅助重命名、解释和分析反编译代码。</td></tr>
<tr><td></td><td><a href="https://github.com/nforest/awesome-decompilation"><b>awesome-decompilation</b></a><br><sub>nforest</sub></td><td>反编译相关资源、论文、中间表示与项目的精选列表。</td></tr>
<tr><td><a href="https://github.com/1llu50ry/Decompile"><img src="https://repository-images.githubusercontent.com/1405229384/ac247ced-48ee-41ea-a637-b9da6ee7f8bc" width="160" alt="1llu50ry/Decompile"></a></td><td><a href="https://github.com/1llu50ry/Decompile"><b>Decompile</b></a><br><sub>1llu50ry</sub></td><td>一个 MCP 服务器，让 AI 智能体能调用几十种逆向工具（Ghidra、IDA、radare2、Frida 等），还带大量技能知识库，用来分析二进制和游戏。</td></tr>
<tr><td><a href="https://github.com/decompme/decomp.me"><img src="images/badged/decompme-decomp.me.webp" alt="decompme/decomp.me (Web / HTML5)" width="160"></a></td><td><a href="https://github.com/decompme/decomp.me"><b>decomp.me</b></a><br><sub>decompme</sub></td><td>在浏览器里协作反编译，一起冲击完全匹配</td></tr>
<tr><td></td><td><a href="https://github.com/WhiteNightShadow/camoufox-reverse-mcp"><b>camoufox-reverse-mcp</b></a><br><sub>WhiteNightShadow</sub></td><td>Camoufox-based MCP server for JavaScript runtime inspection, script search, network capture, hooks and offline signer verification.</td></tr>
<tr><td><a href="https://github.com/Fausto-404/js-reverse-automation--skill"><img src="https://github.com/user-attachments/assets/fc13f276-f667-486a-8506-221c0c55507e" width="160" alt="Fausto-404/js-reverse-automation--skill"></a></td><td><a href="https://github.com/Fausto-404/js-reverse-automation--skill"><b>js-reverse-automation--skill</b></a><br><sub>Fausto-404</sub></td><td>An evidence-driven JavaScript workflow that combines Chrome DevTools MCP with runtime probes and JSRPC, Flask and Burp artifact generation.</td></tr>
<tr><td></td><td><a href="https://github.com/lemonadesaltbagel/crab"><b>crab</b></a><br><sub>lemonadesaltbagel</sub></td><td>一个 MCP 工具，让 AI 把任何软件当成纯黑盒来观察（只看它做什么，不看代码），然后做一个行为完全一样的干净室版本。</td></tr>
<tr><td><a href="https://github.com/NeverSight/NeverD"><img src="https://raw.githubusercontent.com/NeverSight/NeverD/main/docs/assets/neverd-logo-light.svg" width="160" alt="NeverSight/NeverD"></a></td><td><a href="https://github.com/NeverSight/NeverD"><b>NeverD</b></a><br><sub>NeverSight</sub></td><td>开源工具（开发中），能分析并反编译闭源二进制文件（PE/ELF/Mach-O 等），设计成对 AI 智能体友好。</td></tr>
<tr><td><a href="https://github.com/Artesiana/bridge-anything"><img src="https://opengraph.githubassets.com/1/Artesiana/bridge-anything" width="160" alt="Artesiana/bridge-anything"></a></td><td><a href="https://github.com/Artesiana/bridge-anything"><b>bridge-anything</b></a><br><sub>Artesiana</sub></td><td>给 AI 编程代理用的技能，借助 REA 逆向工具去看那些没有公开接口的老软件内部，然后建一个小桥让你的应用能读写它的数据。</td></tr>
<tr><td><a href="https://github.com/songshikang0111/awesome-REA-cases"><img src="https://raw.githubusercontent.com/songshikang0111/awesome-REA-cases/main/assets/rea-banner.png" width="160" alt="songshikang0111/awesome-REA-cases"></a></td><td><a href="https://github.com/songshikang0111/awesome-REA-cases"><b>awesome-REA-cases</b></a><br><sub>songshikang0111</sub></td><td>经常更新的案例集，记录 AI 代理和 REA 如何逆向或重写闭源软件和游戏。</td></tr>
<tr><td></td><td><a href="https://github.com/radareorg/r2ai"><b>r2ai</b></a><br><sub>radareorg</sub></td><td>radare2 的基于 LLM 的逆向工具与插件</td></tr>
<tr><td></td><td><a href="https://github.com/abedegno/borland-reborn"><b>borland-reborn</b></a><br><sub>abedegno</sub></td><td>把闭源的 Borland DOS 编译器还原成开源代码，能逐字节重建原版二进制文件。首发覆盖 Borland C++ 2.0 的 BCC.EXE。</td></tr>
<tr><td></td><td><a href="https://github.com/maluramichael/awesome-reverse-engineer-anything"><b>awesome-reverse-engineer-anything</b></a><br><sub>maluramichael</sub></td><td>每天更新的列表，收录那些把闭源应用、游戏、主机和设备逆向成开源项目的作品，以及他们用到的工具。</td></tr>
<tr><td></td><td><a href="https://github.com/dnakov/frida-mcp"><b>frida-mcp</b></a><br><sub>dnakov</sub></td><td>Community MCP bridge for Frida devices, processes and JavaScript sessions; check maintenance and version compatibility.</td></tr>
<tr><td><a href="https://github.com/fosdickio/binary_ninja_mcp"><img src="https://raw.githubusercontent.com/fosdickio/binary_ninja_mcp/main/images/plugin-manager-listing.png" width="160" alt="fosdickio/binary_ninja_mcp"></a></td><td><a href="https://github.com/fosdickio/binary_ninja_mcp"><b>binary_ninja_mcp</b></a><br><sub>fosdickio</sub></td><td>让 LLM Agent 驱动 Binary Ninja 的 MCP 服务器（反编译、交叉引用、重命名、注释）。</td></tr>
<tr><td><a href="https://github.com/allthingsida/idasql"><img src="https://opengraph.githubassets.com/a7ac32cbafe06981598fd4c07ab03a682fc7e89243ad012e3f69cedc6e9f646f/allthingsida/idasql" width="160" alt="allthingsida/idasql"></a></td><td><a href="https://github.com/allthingsida/idasql"><b>idasql</b></a><br><sub>allthingsida</sub></td><td>把正在打开的 IDA Pro 数据库变成 SQL 表，让 AI 智能体用日常语言查询和修改。</td></tr>
<tr><td><a href="https://github.com/MeroZemory/ida-multi-mcp"><img src="https://opengraph.githubassets.com/f9283b2f91eeb161ac3ca8ca7947d78352d8edfaf79784b58951987bfdbfdf74/MeroZemory/ida-multi-mcp" width="160" alt="MeroZemory/ida-multi-mcp"></a></td><td><a href="https://github.com/MeroZemory/ida-multi-mcp"><b>ida-multi-mcp</b></a><br><sub>MeroZemory</sub></td><td>一个 MCP 端点同时连接多个 IDA Pro 实例，让智能体能同时分析好几份二进制。</td></tr>
<tr><td><a href="https://github.com/radareorg/radare2-mcp"><img src="https://raw.githubusercontent.com/radareorg/radare2-mcp/main/r2mcp.png" width="160" alt="radareorg/radare2-mcp"></a></td><td><a href="https://github.com/radareorg/radare2-mcp"><b>radare2-mcp</b></a><br><sub>radareorg</sub></td><td>radare2 官方 MCP stdio 服务器</td></tr>
<tr><td><a href="https://github.com/yibie/awesome-rea"><img src="https://opengraph.githubassets.com/fe10811d3ebbb1d1bb2ac634e90a1342b2a663a8c826d0f7c607a2f38d62be9a/yibie/awesome-rea" width="160" alt="awesome-rea"></a></td><td><a href="https://github.com/yibie/awesome-rea"><b>awesome-rea</b></a></td><td>一份精选目录，收录那些明确说明如何证明自己重建结果与原闭源软件一致的 AI 辅助逆向工程项目。</td></tr>
<tr><td><a href="https://github.com/TGP482/XboxXBERecomp"><img src="https://opengraph.githubassets.com/2b79758b5e714943b2cb78b128723b30c24d721fff1df78e36a7bf0a76ce48da/TGP482/XboxXBERecomp" width="160" alt="TGP482/XboxXBERecomp"></a></td><td><a href="https://github.com/TGP482/XboxXBERecomp"><b>XboxXBERecomp</b></a><br><sub>TGP482</sub></td><td>把原版 Xbox 游戏文件转成能直接在 Windows 上跑的原生程序的免费工具，不用模拟器。</td></tr>
<tr><td></td><td><a href="https://github.com/exoteric33/ps2-native-recomp"><b>ps2-native-recomp</b></a><br><sub>exoteric33</sub></td><td>把你自己的 PS2 游戏光盘静态重编译成原生 Windows/Linux 程序</td></tr>
<tr><td><a href="https://github.com/GF007/game-rebuild-kit"><img src="https://opengraph.githubassets.com/1/GF007/game-rebuild-kit" width="160" alt="GF007/game-rebuild-kit"></a></td><td><a href="https://github.com/GF007/game-rebuild-kit"><b>game-rebuild-kit</b></a><br><sub>GF007</sub></td><td>一套工具和技能，帮助 AI 代理把任何闭源游戏拆开，弄懂它的逻辑、动画和画面是怎么工作的，然后把有意思的部分重新做出来。</td></tr>
<tr><td><a href="https://github.com/replicraft/remade"><img src="https://opengraph.githubassets.com/3e9713faacef0d62d83adff0c43dd9e684b98b730f521a395dc727ab22e1faa5/replicraft/remade" width="160" alt="Remade"></a></td><td><a href="https://github.com/replicraft/remade"><b>Remade</b></a></td><td>一个社区目录，大家可以浏览、请求或贡献从零重写的闭源软件开源替代品。</td></tr>
<tr><td></td><td><a href="https://github.com/n-delic/decompdecomp"><b>decompdecomp</b></a><br><sub>n-delic</sub></td><td>一款桌面应用，让 AI 智能体把你拥有的游戏反编译成与原版逐字节一致的 C 代码</td></tr>
<tr><td><a href="https://github.com/decompteam/decompdecomp"><img src="images/decompteam-decompdecomp-og.png" width="160" alt="decompteam/decompdecomp"></a></td><td><a href="https://github.com/decompteam/decompdecomp"><b>decompdecomp</b></a><br><sub>decompteam</sub></td><td>一款桌面应用，让 AI 助手帮你把拥有的游戏反编译成与原版二进制完全一致的 C 代码。</td></tr>
<tr><td></td><td><a href="https://github.com/lemiur/Game-Decompilation-Skill-For-Claude"><b>Game-Decompilation-Skill-For-Claude</b></a><br><sub>lemiur</sub></td><td>一套给 Claude Code 用的技能包，教 AI 代理怎么做游戏的逐字节匹配反编译，让重写的代码编译出来和原版二进制完全一致。</td></tr>
<tr><td><a href="https://github.com/Laupetin/OpenAssetTools"><img src="https://opengraph.githubassets.com/19c0498d73fabb1337ca6bb478c40dc162c6274623afecd9390029cb06b0cbd3/Laupetin/OpenAssetTools" width="160" alt="Laupetin/OpenAssetTools"></a></td><td><a href="https://github.com/Laupetin/OpenAssetTools"><b>OpenAssetTools</b></a><br><sub>Laupetin</sub></td><td>开源工具集，用来提取和修改老版《使命召唤》游戏的资源文件。</td></tr>
<tr><td><a href="https://github.com/EynaExp/reva"><img src="images/reva-og.png" width="160" alt="EynaExp/reva"></a></td><td><a href="https://github.com/EynaExp/reva"><b>reva</b></a><br><sub>EynaExp</sub></td><td>自托管的逆向工程工作台：每个文件在独立 Docker 沙箱中运行真实工具（通过 REA MCP），AI 分析师可进行反编译、反汇编、加密检查，并保留带证据的发现。</td></tr>
<tr><td></td><td><a href="https://github.com/sp00nznet/pcrecomp"><b>pcrecomp</b></a><br><sub>sp00nznet</sub></td><td>一套统一工具箱，用来拆解老旧PC软件（DOS、Windows 16/32/64位等），然后重新编译成现代原生代码，在Windows、Linux等系统上直接运行，不需要模拟器。</td></tr>
<tr><td><a href="https://github.com/forgoneops/blood-craft-anything"><img src="https://opengraph.githubassets.com/1/forgoneops/blood-craft-anything" width="160" alt="forgoneops/blood-craft-anything"></a></td><td><a href="https://github.com/forgoneops/blood-craft-anything"><b>blood-craft-anything</b></a><br><sub>forgoneops</sub></td><td>BloodCraft Anything：用纯 Blood 语言写的洁净室逆向工程引擎，带 104+ 个 MCP 和命令行工具，能查看二进制、包、固件或游戏怎么工作，然后原生重写</td></tr>
<tr><td><a href="https://github.com/SwitchRECOMP-Dev/Switch2RECOMP"><img src="https://opengraph.githubassets.com/1/SwitchRECOMP-Dev/Switch2RECOMP" width="160" alt="SwitchRECOMP-Dev/Switch2RECOMP"></a></td><td><a href="https://github.com/SwitchRECOMP-Dev/Switch2RECOMP"><b>Switch2RECOMP</b></a><br><sub>SwitchRECOMP-Dev</sub></td><td>一个免费开源工具，能把任天堂 Switch 和 Switch 2 游戏的机器码一次性翻译成原生 Windows 或 Linux 程序，让你用自己的游戏副本在电脑上直接玩，不用模拟器。</td></tr>
<tr><td><a href="https://github.com/isledecomp/reccmp"><img src="images/reccmp-og.png" width="160" alt="isledecomp/reccmp"></a></td><td><a href="https://github.com/isledecomp/reccmp"><b>reccmp</b></a><br><sub>isledecomp</sub></td><td>一套帮人检查重写的游戏代码是否和原版二进制一致的工具，最早是为《乐高岛》反编译项目做的。</td></tr>
<tr><td><a href="https://github.com/huangzhuzhu75-bit/game-release-guard"><img src="images/game-release-guard.png" width="160" alt="huangzhuzhu75-bit/game-release-guard"></a></td><td><a href="https://github.com/huangzhuzhu75-bit/game-release-guard"><b>game-release-guard</b></a><br><sub>huangzhuzhu75-bit</sub></td><td>一个小巧的离线工具，发版前帮你清理游戏包：剥离调试符号、检查是否误带了源码或资源，并对 Unity、Godot、Unreal、Cocos、GameMaker 做轻度加固，让简单的解包工具和 AI 逆向工具更难下手。MIT。</td></tr>
<tr><td></td><td><a href="https://github.com/crowdere/Awesome-RE-MCP"><b>Awesome-RE-MCP</b></a><br><sub>crowdere</sub></td><td>精选带 MCP 服务器的逆向工程工具列表，方便 AI 助手驱动 Ghidra、IDA 等工具进行分析。</td></tr>
<tr><td><a href="https://github.com/DiscoverBox/awesome-ai-reverse-engineering"><img src="images/awesome-ai-re-og.jpg" width="160" alt="DiscoverBox/awesome-ai-reverse-engineering"></a></td><td><a href="https://github.com/DiscoverBox/awesome-ai-reverse-engineering"><b>awesome-ai-reverse-engineering</b></a><br><sub>DiscoverBox</sub></td><td>一份精心整理的 AI 逆向工程工具清单，收录 MCP 服务器、技能、插件和智能体，覆盖网站、原生二进制、安卓/iOS 应用和网络流量。</td></tr>
<tr><td><a href="https://github.com/ruvnet/rudevolution"><img src="images/rudevolution-og.jpg" width="160" alt="ruvnet/rudevolution"></a></td><td><a href="https://github.com/ruvnet/rudevolution"><b>rudevolution</b></a><br><sub>ruvnet</sub></td><td>用 AI 把压缩后的 JavaScript 包反编译成可读代码，恢复函数名和模块结构，并带完整性校验，方便研究闭源网页应用。</td></tr>
<tr><td><a href="https://github.com/bgyss/SwitchRecomp"><img src="images/SwitchRecomp.png" width="160" alt="bgyss/SwitchRecomp"></a></td><td><a href="https://github.com/bgyss/SwitchRecomp"><b>SwitchRecomp</b></a><br><sub>bgyss</sub></td><td>面向任天堂 Switch 游戏的、以保存为目的的静态重编译研究文档和规范草案。不包含任何游戏资源。</td></tr>
<tr><td><a href="https://github.com/ShadowSwaps/REA-Reconstruction-Companion"><img src="https://opengraph.githubassets.com/1/ShadowSwaps/REA-Reconstruction-Companion" width="160" alt="ShadowSwaps/REA-Reconstruction-Companion"></a></td><td><a href="https://github.com/ShadowSwaps/REA-Reconstruction-Companion"><b>REA-Reconstruction-Companion</b></a><br><sub>ShadowSwaps</sub></td><td>让重建过程始终有证据可查的智能体技能</td></tr>
<tr><td><a href="https://github.com/Wholiver/metis-reverse"><img src="https://raw.githubusercontent.com/Wholiver/metis-reverse/main/docs/images/readme/en/verify-v2.png" width="160" alt="metis-reverse"></a></td><td><a href="https://github.com/Wholiver/metis-reverse"><b>metis-reverse</b></a></td><td>给 AI 编程助手用的开源 MCP 工具，可以分析闭源二进制、反编译函数，并把证据一起带上。</td></tr>
<tr><td><a href="https://github.com/Seren0721/FE"><img src="https://opengraph.githubassets.com/1/Seren0721/FE" width="160" alt="FE: Android APK reverse workbench"></a></td><td><a href="https://github.com/Seren0721/FE"><b>FE: Android APK reverse workbench</b></a></td><td>纯 Rust 写的 Android APK 逆向工作台，不用 JVM 也不用 Android SDK 就能反编译、安全审计和重打包 APK，带桌面界面和给 AI 用的 MCP 接口。</td></tr>
<tr><td><a href="https://github.com/ArthurReboulSalze/RetroRecomp"><img src="https://opengraph.githubassets.com/f0b96fd8cd917c32906eac2bbe15fc4baec712f5d10bd3dda9a086f29911704a/ArthurReboulSalze/RetroRecomp" width="160" alt="ArthurReboulSalze/RetroRecomp"></a></td><td><a href="https://github.com/ArthurReboulSalze/RetroRecomp"><b>RetroRecomp</b></a><br><sub>ArthurReboulSalze</sub></td><td>一个静态重编译工具，能把 26 种老主机和电脑的游戏 ROM 变成独立的原生 Windows/Linux 程序，还带在线联机。</td></tr>
<tr><td><a href="https://github.com/seifhassine/REasy"><img src="images/reasy-og.png" width="160" alt="seifhassine/REasy"></a></td><td><a href="https://github.com/seifhassine/REasy"><b>REasy</b></a><br><sub>seifhassine</sub></td><td>一个免费工具包，可以打开、编辑并重新打包卡普空 RE 引擎游戏（如生化危机、怪物猎人）用的文件。</td></tr>
<tr><td></td><td><a href="https://github.com/giveen/decomp.anything"><b>decomp.anything</b></a><br><sub>giveen</sub></td><td>停更的匹配式反编译器 decomp.wtf 的活跃分支；增加了 Windows/Linux 二进制支持，并接入 REA，让 AI 也能逆向非游戏程序。</td></tr>
<tr><td><a href="https://github.com/DatanoiseTV/revenant"><img src="images/revenant-card.png" width="160" alt="DatanoiseTV/revenant"></a></td><td><a href="https://github.com/DatanoiseTV/revenant"><b>revenant</b></a><br><sub>DatanoiseTV</sub></td><td>用大模型自动逆向被厂商抛弃的固件和二进制程序，生成引脚图、设备树或开源重实现。</td></tr>
<tr><td></td><td><a href="https://github.com/NightSightProductions/Recomp-Framework"><b>Recomp-Framework</b></a><br><sub>NightSightProductions</sub></td><td>一个开源工具，能把 Windows 游戏和老旧 Mac 游戏静态重编译成可在苹果芯片 Mac 上原生运行的程序。被用来制作《毁灭战士》（2016）重编译版等项目。</td></tr>
<tr><td><a href="https://github.com/czcdr/dsh-plugin-rea"><img src="https://raw.githubusercontent.com/czcdr/dsh-plugin-rea/main/assets/screenshot-1.png" width="160" alt="czcdr/dsh-plugin-rea"></a></td><td><a href="https://github.com/czcdr/dsh-plugin-rea"><b>dsh-plugin-rea</b></a><br><sub>czcdr</sub></td><td>在 DeepSeek Harness 里用 REA，自动装好 Ghidra</td></tr>
<tr><td><a href="https://github.com/FurkanAnc/totk-launcher"><img src="https://raw.githubusercontent.com/FurkanAnc/totk-launcher/main/docs/settings.png" width="160" alt="FurkanAnc/totk-launcher"></a></td><td><a href="https://github.com/FurkanAnc/totk-launcher"><b>totk-launcher</b></a><br><sub>FurkanAnc</sub></td><td>给现有的《塞尔达传说 王国之泪》PC 重编译版做的启动器：改设置、改按键、成就、存档备份和作弊。</td></tr>
<tr><td><a href="https://github.com/0xshlomil/ida-free-mcp"><img src="https://opengraph.githubassets.com/1/0xshlomil/ida-free-mcp" width="160" alt="0xshlomil/ida-free-mcp"></a></td><td><a href="https://github.com/0xshlomil/ida-free-mcp"><b>ida-free-mcp</b></a><br><sub>0xshlomil</sub></td><td>通过 MCP 让 AI 智能体使用免费版 IDA</td></tr>
<tr><td><a href="https://github.com/sqwu/rea-gems"><img src="images/rea-gems-og.png" width="160" alt="sqwu/rea-gems"></a></td><td><a href="https://github.com/sqwu/rea-gems"><b>rea-gems</b></a><br><sub>sqwu</sub></td><td>精选并自动更新的 REA 工具包优秀逆向工程案例画廊。</td></tr>
<tr><td><a href="https://github.com/akitaonrails/rea-launcher-sdk"><img src="images/launcher-sdk-og.png" width="160" alt="akitaonrails/rea-launcher-sdk"></a></td><td><a href="https://github.com/akitaonrails/rea-launcher-sdk"><b>rea-launcher-sdk</b></a><br><sub>akitaonrails</sub></td><td>一个帮助 AI 编程助手为老 PC 游戏制作现代启动器的工具包。它配合 REA 逆向工程工具，让 AI 能分析原版游戏并让它在现在的电脑上跑得更好。</td></tr>
<tr><td><a href="https://github.com/rizinorg/jsdec"><img src="https://opengraph.githubassets.com/1/rizinorg/jsdec" width="160" alt="rizinorg/jsdec"></a></td><td><a href="https://github.com/rizinorg/jsdec"><b>jsdec</b></a><br><sub>rizinorg</sub></td><td>为 Rizin 生成可读伪 C，手写汇编也行</td></tr>
<tr><td><a href="https://github.com/ratman-bit/Rewind-IL2CPP-Decompiler"><img src="https://opengraph.githubassets.com/1/ratman-bit/Rewind-IL2CPP-Decompiler" width="160" alt="ratman-bit/Rewind-IL2CPP-Decompiler"></a></td><td><a href="https://github.com/ratman-bit/Rewind-IL2CPP-Decompiler"><b>Rewind-IL2CPP-Decompiler</b></a><br><sub>ratman-bit</sub></td><td>把用 IL2CPP 编译成原生代码的 Unity 游戏重新还原成带真实方法体的可读 C# 代码。</td></tr>
<tr><td><a href="https://github.com/bloodborne-native/bloodborne-recomp"><img src="https://opengraph.githubassets.com/63258707a7e013050b276ecbff0bd2b5e5e4255f40a90cde2cff85163246831a/bloodborne-native/bloodborne-recomp" width="160" alt="bloodborne-native/bloodborne-recomp"></a></td><td><a href="https://github.com/bloodborne-native/bloodborne-recomp"><b>bloodborne-recomp</b></a><br><sub>bloodborne-native</sub></td><td>把你自己拥有的 PS4 游戏《Bloodborne》转成能在电脑上直接跑的原生代码的免费工具，不用模拟器。</td></tr>
<tr><td><a href="https://github.com/imjustprism/borer"><img src="images/borer.png" width="160" alt="imjustprism/borer"></a></td><td><a href="https://github.com/imjustprism/borer"><b>borer</b></a><br><sub>imjustprism</sub></td><td>完全用 Rust 写的逆向工程引擎。能加载二进制、找出函数、反编译成类似 C 的代码，可以通过桌面程序、命令行或 MCP 服务器驱动，让 AI 助手在不依赖 Ghidra 或 IDA 的情况下分析程序。早期阶段，AGPL。</td></tr>
<tr><td><a href="https://github.com/MooPuu/droid-recomp"><img src="https://opengraph.githubassets.com/1/MooPuu/droid-recomp" width="160" alt="MooPuu/droid-recomp"></a></td><td><a href="https://github.com/MooPuu/droid-recomp"><b>droid-recomp</b></a><br><sub>MooPuu</sub></td><td>原生 Android 游戏重编译、源码移植和已验证模拟器的目录与启动器。收录数百个把闭源主机/PC 游戏重编译为可在 Android 上原生运行的项目。</td></tr>
<tr><td><a href="https://github.com/dav1dngy/era-agent"><img src="https://raw.githubusercontent.com/dav1dngy/era-agent/main/docs/assets/screenshots/01-main-workspace.png" width="160" alt="dav1dngy/era-agent"></a></td><td><a href="https://github.com/dav1dngy/era-agent"><b>era-agent</b></a><br><sub>dav1dngy</sub></td><td>以证据驱动、会尝试自我改进的逆向智能体</td></tr>
<tr><td><a href="https://github.com/praydog/re-engine-mcp"><img src="https://raw.githubusercontent.com/praydog/re-engine-mcp/master/images/re2dashboard.png" width="160" alt="praydog/re-engine-mcp"></a></td><td><a href="https://github.com/praydog/re-engine-mcp"><b>re-engine-mcp</b></a><br><sub>praydog</sub></td><td>MCP 服务器，让 AI 编程代理通过 REFramework 实时查看和修改正在运行的 RE Engine 游戏（生化危机、怪物猎人等）。</td></tr>
<tr><td></td><td><a href="https://github.com/tanepiper/game-frame"><b>game-frame</b></a><br><sub>tanepiper</sub></td><td>让 AI agent 从发行文件逆向游戏的框架</td></tr>
<tr><td><a href="https://github.com/gryszzz/reverse-engineer-everything"><img src="https://raw.githubusercontent.com/gryszzz/reverse-engineer-everything/main/docs/assets/studio/theater.png" width="160" alt="gryszzz/reverse-engineer-everything"></a></td><td><a href="https://github.com/gryszzz/reverse-engineer-everything"><b>reverse-engineer-everything</b></a><br><sub>gryszzz</sub></td><td>基于 REA 引擎的本地工作台和调查工作室，用于有证据支持的软件分析，文件不上云。</td></tr>
<tr><td></td><td><a href="https://github.com/veritr1x/recomp-kit"><b>recomp-kit</b></a><br><sub>veritr1x</sub></td><td>一套静态重编译工具包，把老的32位x86 Windows游戏变成macOS、iOS、Android、Linux和Windows上的原生程序，完全不需要模拟器或JIT。</td></tr>
<tr><td><a href="https://github.com/alexmi256/rea-agent-docker"><img src="https://opengraph.githubassets.com/1/alexmi256/rea-agent-docker" width="160" alt="alexmi256/rea-agent-docker"></a></td><td><a href="https://github.com/alexmi256/rea-agent-docker"><b>rea-agent-docker</b></a><br><sub>alexmi256</sub></td><td>REA 的 Docker 镜像，含 Ghidra/Hopper/IDA 版本</td></tr>
<tr><td></td><td><a href="https://github.com/MisterAlex95/Xrecomp"><b>Xrecomp</b></a><br><sub>MisterAlex95</sub></td><td>开源工具：把你已经拥有的 Xbox / N64 / PS1 / GBA 游戏机器码，编译成真正的原生安卓或电脑程序，不用模拟器。</td></tr>
<tr><td></td><td><a href="https://github.com/Arsylk/dexrs"><b>dexrs</b></a><br><sub>Arsylk</sub></td><td>用 Rust 从零写的 Android APK/DEX 反汇编器和 Java/Kotlin 反编译器，带分析功能，还能选装字符串解密插件。</td></tr>
<tr><td><a href="https://github.com/BurnoutDecomp/BP-Decomp_Workflow"><img src="https://opengraph.githubassets.com/1/BurnoutDecomp/BP-Decomp_Workflow" width="160" alt="BurnoutDecomp/BP-Decomp_Workflow"></a></td><td><a href="https://github.com/BurnoutDecomp/BP-Decomp_Workflow"><b>BP-Decomp_Workflow</b></a><br><sub>BurnoutDecomp</sub></td><td>帮助逆向和反编译《横冲直撞：天堂》的工具与工作流仓库。包含脚本、IDA数据库和代理编排。</td></tr>
<tr><td></td><td><a href="https://github.com/mweinbach/apple-silicon-port-factory"><b>apple-silicon-port-factory</b></a><br><sub>mweinbach</sub></td><td>实验性的干净室工具包，帮助把你已拥有的 Windows x86-64 游戏移植到苹果芯片 Mac，使用原生 Metal 图形和 ARM64 运行时，不依赖原闭源代码。</td></tr>
<tr><td></td><td><a href="https://github.com/sp00nznet/recompclass"><b>recompclass</b></a><br><sub>sp00nznet</sub></td><td>一门公开课程，教你静态二进制重编译：如何把已编译的程序提升成 C 代码再编译到现代硬件上运行，附带实验和参考解答。</td></tr>
<tr><td><a href="https://github.com/koute/ghidra-decompiler"><img src="https://opengraph.githubassets.com/1/koute/ghidra-decompiler" width="160" alt="koute/ghidra-decompiler"></a></td><td><a href="https://github.com/koute/ghidra-decompiler"><b>ghidra-decompiler</b></a><br><sub>koute</sub></td><td>把 Ghidra（NSA 开源的逆向工程框架）的反编译器纯用 Rust 重写，不依赖任何 C/C++/Java。</td></tr>
<tr><td><a href="https://github.com/sp00nznet/snesrecomp"><img src="https://opengraph.githubassets.com/7d6ac1995d211cb9762cf6f1d99ffde8ed93c0c982a794314e59abdfe8699c76/sp00nznet/snesrecomp" width="160" alt="sp00nznet/snesrecomp"></a></td><td><a href="https://github.com/sp00nznet/snesrecomp"><b>snesrecomp</b></a><br><sub>sp00nznet</sub></td><td>一套现成的 SNES 硬件库，让你把重编译出来的 SNES 游戏代码直接做成带正常画面和声音的原生移植。</td></tr>
<tr><td></td><td><a href="https://github.com/Componentopierce/redec"><b>redec</b></a><br><sub>Componentopierce</sub></td><td>用 Rust 写的快速 x86/x64 反编译器，还能当 MCP 服务器给 Claude 这类 AI 助手用。</td></tr>
<tr><td></td><td><a href="https://github.com/T4ctica1YT/UEWASM"><b>UEWASM</b></a><br><sub>T4ctica1YT</sub></td><td>把 Windows x64 的虚幻引擎 4/5 游戏静态重编译成 WebAssembly，方便在浏览器里运行。</td></tr>
<tr><td></td><td><a href="https://github.com/Sarks0/binary-mcp"><b>binary-mcp</b></a><br><sub>Sarks0</sub></td><td>一个MCP服务器，让AI编程助手能调用Ghidra做静态分析、用x64dbg/WinDbg做调试，以及用ILSpy反编译.NET程序。</td></tr>
<tr><td><a href="https://github.com/yefan911/automated-recompilers"><img src="https://raw.githubusercontent.com/yefan911/automated-recompilers/main/docs/demo/recompiler_terminal_walkthrough.gif" width="160" alt="yefan911/automated-recompilers"></a></td><td><a href="https://github.com/yefan911/automated-recompilers"><b>automated-recompilers</b></a><br><sub>yefan911</sub></td><td>一个自动化框架，能把主机 ROM 可执行文件通过静态重编译翻译成能在 PC 上原生运行的程序。</td></tr>
<tr><td><a href="https://github.com/isledecomp/reprobit"><img src="images/reprobit-og.png" width="160" alt="isledecomp/reprobit"></a></td><td><a href="https://github.com/isledecomp/reprobit"><b>reprobit</b></a><br><sub>isledecomp</sub></td><td>帮助匹配反编译项目用原版编译器逐字节重建老软件，并证明结果可信。</td></tr>
<tr><td></td><td><a href="https://github.com/RetroReversing/decompdecomp"><b>decompdecomp</b></a><br><sub>RetroReversing</sub></td><td>decompdecomp 的分支，让 AI 辅助的游戏匹配反编译更快更省钱</td></tr>
<tr><td><a href="https://github.com/isneoz1/revelix"><img src="images/isneoz1-revelix-og.png" width="160" alt="isneoz1/revelix"></a></td><td><a href="https://github.com/isneoz1/revelix"><b>revelix</b></a><br><sub>isneoz1</sub></td><td>开源逆向工程工具包，内置编译成 WebAssembly 的 Ghidra 反编译器，可作为 MCP 服务器、命令行或网页界面，供 AI 代理和人使用。</td></tr>
<tr><td></td><td><a href="https://github.com/isneoz1/opsis"><b>opsis</b></a><br><sub>isneoz1</sub></td><td>Opsis：给人和 AI 代理用的开源逆向工程平台。带 MCP 服务器、命令行和网页界面，内嵌 Ghidra 反编译器，支持 Rust、.NET、Java/Android 等，不需要装 Java 或 Python</td></tr>
<tr><td><a href="https://github.com/lingbol088-spec/local-binary-index"><img src="https://opengraph.githubassets.com/1/lingbol088-spec/local-binary-index" width="160" alt="lingbol088-spec/local-binary-index"></a></td><td><a href="https://github.com/lingbol088-spec/local-binary-index"><b>local-binary-index</b></a><br><sub>lingbol088-spec</sub></td><td>一个免费的离线工具，能检查 Windows 程序文件里的加壳、原始入口、导入表和反调试手段，并通过 MCP 跟 AI 代理对话。</td></tr>
<tr><td><a href="https://github.com/giacomo-folli/awesome-ai-craft"><img src="images/awesome-ai-craft-og.png" width="160" alt="giacomo-folli/awesome-ai-craft"></a></td><td><a href="https://github.com/giacomo-folli/awesome-ai-craft"><b>awesome-ai-craft</b></a><br><sub>giacomo-folli</sub></td><td>精选列表：用 AI 驱动的净室重实现和逆向工程从零重写的软件与游戏。</td></tr>
<tr><td><a href="https://github.com/DanimanX/Taitof3Decomp"><img src="images/taitof3-banner.png" width="160" alt="DanimanX/Taitof3Decomp"></a></td><td><a href="https://github.com/DanimanX/Taitof3Decomp"><b>Taitof3Decomp</b></a><br><sub>DanimanX</sub></td><td>把 Taito F3 街机游戏（比如 Darius Gaiden）还原成可读、能对上原版字节的 C 代码的框架，用 Ghidra 加实时 MAME 验证。</td></tr>
<tr><td></td><td><a href="https://github.com/hqkh4nh/dejared-mcp"><b>dejared-mcp</b></a></td><td>让 AI 编程助手打开 Java 的 JAR/WAR/AAR 文件、搜索字节码，并用 CFR、Vineflower 或 Procyon 反编译类的 MCP 服务器。</td></tr>
<tr><td></td><td><a href="https://github.com/agioracle/rea-unity-game"><b>rea-unity-game</b></a><br><sub>agioracle</sub></td><td>用 agent 逆向 Unity 游戏的工作流</td></tr>
<tr><td></td><td><a href="https://github.com/ValveResourceFormat/Source2Mcp"><b>Source2Mcp</b></a><br><sub>ValveResourceFormat</sub></td><td>一个 MCP 服务器，让 AI 能启动并控制 CS2、Dota 2 或 Deadlock 这类 Source 2 游戏：跑控制台命令、移动镜头、截图。</td></tr>
<tr><td><a href="https://github.com/alex09x/xref"><img src="https://repository-images.githubusercontent.com/1441448861/5056fab4-d5ab-4962-a538-c011bedf6948" width="160" alt="alex09x/xref"></a></td><td><a href="https://github.com/alex09x/xref"><b>xref</b></a><br><sub>alex09x</sub></td><td>一个超快的逆向工程工具，能分析 x86-64 Linux 和 macOS 二进制文件，显示交叉引用、调用图和可读的伪 C 代码，适合人和 AI 代理使用。</td></tr>
<tr><td><a href="https://github.com/Nowng/rea-mcp"><img src="https://opengraph.githubassets.com/1/Nowng/rea-mcp" width="160" alt="Nowng/rea-mcp"></a></td><td><a href="https://github.com/Nowng/rea-mcp"><b>rea-mcp</b></a><br><sub>Nowng</sub></td><td>在 LM Studio 里配合本地模型用 REA</td></tr>
<tr><td></td><td><a href="https://github.com/NoahBPeterson/MSVC-2012-Decomp"><b>MSVC-2012-Decomp</b></a><br><sub>NoahBPeterson</sub></td><td>对闭源的 Visual C++ 2012 编译器后端（c2.dll）做匹配反编译，让生成的代码和原版一致。</td></tr>
<tr><td></td><td><a href="https://github.com/kidoz/sleuthre"><b>sleuthre</b></a><br><sub>kidoz</sub></td><td>用Rust写的免费开源桌面逆向工程软件，自带反编译器，还能把反编译结果重新编译来检查是否和原程序一致。</td></tr>
<tr><td></td><td><a href="https://github.com/andrewnakas/recompsoftware"><b>recompsoftware</b></a><br><sub>andrewnakas</sub></td><td>一个实时网站，追踪数千个反编译、重编译和净室重写项目</td></tr>
<tr><td></td><td><a href="https://github.com/evonar543/ASSETMCP"><b>ASSETMCP</b></a><br><sub>evonar543</sub></td><td>一个 MCP 服务器，帮助 AI 智能体安全地搜索、下载、解压和检查来自公开来源的免费游戏素材</td></tr>
<tr><td><a href="https://github.com/jaenster/ghidra-reconstruct"><img src="https://opengraph.githubassets.com/1/jaenster/ghidra-reconstruct" width="160" alt="jaenster/ghidra-reconstruct"></a></td><td><a href="https://github.com/jaenster/ghidra-reconstruct"><b>ghidra-reconstruct</b></a><br><sub>jaenster</sub></td><td>把 Ghidra 反编译出来的乱糟糟代码整理成干净、有命名空间的 C++ 源码，让你可以真正编译构建。</td></tr>
<tr><td><a href="https://github.com/Producdevity/gc-recomp"><img src="images/badged/icons/linux.webp" alt="Producdevity/gc-recomp (Linux)"></a></td><td><a href="https://github.com/Producdevity/gc-recomp"><b>gc-recomp</b></a><br><sub>Producdevity</sub></td><td>开源的GameCube静态重编译器和运行时，能把闭源GameCube游戏转成Linux AArch64原生代码，适合掌机。首次启动时翻译玩家自己的光盘，不包含任何游戏代码。</td></tr>
<tr><td></td><td><a href="https://github.com/sandraschi/reversing-mcp"><b>reversing-mcp</b></a></td><td>一个 FastMCP 服务器，让 AI 助手可以用 Ghidra、IDA 等工具统一做应用和硬件的静态逆向。</td></tr>
<tr><td></td><td><a href="https://github.com/doritoman90000/universal-game-modder"><b>universal-game-modder</b></a><br><sub>doritoman90000</sub></td><td>一个 MCP 服务器，让 AI 智能体自动识别游戏引擎，并分析或修补其二进制文件来制作 Mod</td></tr>
<tr><td><a href="https://github.com/zhaofeng130/dsh-rea"><img src="https://opengraph.githubassets.com/1/zhaofeng130/dsh-rea" width="160" alt="zhaofeng130/dsh-rea"></a></td><td><a href="https://github.com/zhaofeng130/dsh-rea"><b>dsh-rea</b></a><br><sub>zhaofeng130</sub></td><td>给 DeepSeek Harness 加上 REA 技能和工具</td></tr>
<tr><td><a href="https://github.com/pablodiazjorge/rea-casebook"><img src="https://raw.githubusercontent.com/pablodiazjorge/rea-casebook/main/media/session-dark.png" width="160" alt="pablodiazjorge/rea-casebook"></a></td><td><a href="https://github.com/pablodiazjorge/rea-casebook"><b>rea-casebook</b></a><br><sub>pablodiazjorge</sub></td><td>让 Claude Code 的每条结论都引用真实 REA 证据</td></tr>
<tr><td></td><td><a href="https://github.com/jaenster/setup-msvc"><b>setup-msvc</b></a><br><sub>jaenster</sub></td><td>一个 CI 助手，能安装精确的历史版本微软 Visual C++ 工具链（6.0 到 2010），方便反编译和重编译项目做到和原版编译器逐字节匹配。</td></tr>
<tr><td></td><td><a href="https://github.com/chaosen3/open-decomp-library"><b>open-decomp-library</b></a><br><sub>chaosen3</sub></td><td>匹配反编译用的开放工具库：编译器验证过的知识库、多架构差异分析、MCP 服务器和隔离验证农场。</td></tr>
<tr><td><a href="https://github.com/sheilacraig/dsh-rea-mcp"><img src="https://opengraph.githubassets.com/1/sheilacraig/dsh-rea-mcp" width="160" alt="sheilacraig/dsh-rea-mcp"></a></td><td><a href="https://github.com/sheilacraig/dsh-rea-mcp"><b>dsh-rea-mcp</b></a><br><sub>sheilacraig</sub></td><td>只靠配置就把 REA 挂进 DeepSeek Harness</td></tr>
<tr><td></td><td><a href="https://github.com/Stijnus/dsh-rev-eng"><b>dsh-rev-eng</b></a><br><sub>Stijnus</sub></td><td>将 REA 技能与可选 MCP 打包为 DSH 插件，用于逆向工程与 Mac 应用构建。</td></tr>
<tr><td><a href="https://github.com/itsgrimetime/decomp-me-mcp"><img src="https://opengraph.githubassets.com/7458f398787fde962c153ffea2ca633ffcaea020f7fc69c617063d3640bd9bdb/itsgrimetime/decomp-me-mcp" width="160" alt="itsgrimetime/decomp-me-mcp"></a></td><td><a href="https://github.com/itsgrimetime/decomp-me-mcp"><b>decomp-me-mcp</b></a><br><sub>itsgrimetime</sub></td><td>让 AI 编程助手能直接在 decomp.me 上查看、编译并改进游戏反编译草稿的 MCP 服务器。</td></tr>
<tr><td></td><td><a href="https://github.com/Veyra-rust/Veyra"><b>Veyra</b></a><br><sub>Veyra-rust</sub></td><td>用 Rust 写的命令行工具，能在终端里直接查看原生二进制文件并进行反编译。</td></tr>
<tr><td></td><td><a href="https://github.com/txchen/cpp2cs"><b>cpp2cs</b></a><br><sub>txchen</sub></td><td>从 Unity IL2CPP 游戏二进制文件中恢复经过验证的 C# 源代码，无需运行游戏</td></tr>
<tr><td><a href="https://github.com/ethannicholas/gcn-recomp"><img src="https://opengraph.githubassets.com/fd379342e8c0a665b22c940d39f418db70d008dffc5e7790f6bd0178e87e3d19/ethannicholas/gcn-recomp" width="160" alt="ethannicholas/gcn-recomp"></a></td><td><a href="https://github.com/ethannicholas/gcn-recomp"><b>gcn-recomp</b></a><br><sub>ethannicholas</sub></td><td>一套共享工具包，把任天堂 GameCube 游戏的二进制文件转成原生 C 代码，并提供硬件替代层，让多个 GameCube 游戏可以不用模拟器直接移植到 PC。</td></tr>
<tr><td></td><td><a href="https://github.com/Flankrat/RecompArch"><b>RecompArch</b></a><br><sub>Flankrat</sub></td><td>一个带友好界面的多主机静态重编译器，可以把你自己的游戏光盘直接变成原生 PC 程序，类似专门做重编译的 RetroArch</td></tr>
<tr><td><a href="https://github.com/ya123-4/rea-dsh-plugin"><img src="https://opengraph.githubassets.com/1/ya123-4/rea-dsh-plugin" width="160" alt="ya123-4/rea-dsh-plugin"></a></td><td><a href="https://github.com/ya123-4/rea-dsh-plugin"><b>rea-dsh-plugin</b></a><br><sub>ya123-4</sub></td><td>在 DeepSeek Harness 中注册 REA 的 MCP 工具</td></tr>
<tr><td><a href="https://github.com/jinshi666888/rea-playbook"><img src="https://raw.githubusercontent.com/jinshi666888/rea-playbook/main/docs/assets/demo.gif" width="160" alt="jinshi666888/rea-playbook"></a></td><td><a href="https://github.com/jinshi666888/rea-playbook"><b>rea-playbook</b></a><br><sub>jinshi666888</sub></td><td>带迷你 Electron 靶子的 REA 动手实验</td></tr>
<tr><td><a href="https://github.com/orikami048/gea"><img src="images/gea-card.png" width="160" alt="orikami048/gea"></a></td><td><a href="https://github.com/orikami048/gea"><b>gea</b></a><br><sub>orikami048</sub></td><td>游戏逆向、资源提取与 Cocos/Three.js 重现的 MCP 与 CLI；受 morluto/rea 启发。</td></tr>
<tr><td><a href="https://github.com/Sage-is/CleanRoom"><img src="images/cleanroom-card.png" width="160" alt="Sage-is/CleanRoom"></a></td><td><a href="https://github.com/Sage-is/CleanRoom"><b>CleanRoom</b></a><br><sub>Sage-is</sub></td><td>用 Python 从零重写的本地 REA（逆向任何东西）MCP 服务器和命令行工具。</td></tr>
<tr><td><a href="https://github.com/LexLuthorPrimero/rxre-cleanroom"><img src="images/rxre-cleanroom.png" width="160" alt="LexLuthorPrimero/rxre-cleanroom"></a></td><td><a href="https://github.com/LexLuthorPrimero/rxre-cleanroom"><b>rxre-cleanroom</b></a><br><sub>LexLuthorPrimero</sub></td><td>有人只看编译后的二进制，把 Linux ls 命令里的版本排序逻辑和 wc 字数统计工具从零重写了一遍，还用上万个测试证明跟原版完全一致。</td></tr>
<tr><td><a href="https://github.com/bio-colab/bintra"><img src="https://raw.githubusercontent.com/bio-colab/bintra/main/assets/hero.jpg" width="160" alt="bio-colab/bintra"></a></td><td><a href="https://github.com/bio-colab/bintra"><b>bintra</b></a><br><sub>bio-colab</sub></td><td>面向Windows程序（.exe/.dll）的AI辅助逆向工程框架。帮助分析混淆代码、修补二进制，并与Ghidra集成。</td></tr>
<tr><td></td><td><a href="https://github.com/protonspy/opencode-rea"><b>opencode-rea</b></a></td><td>一键启动 OpenCode 并挂上 REA 逆向工程 MCP 服务器的启动器。</td></tr>
<tr><td></td><td><a href="https://github.com/openrecomp/open-recomp"><b>open-recomp</b></a><br><sub>openrecomp</sub></td><td>一个共享知识系统，让很多人用自己的编程 AI 代理一起做主机游戏重编译项目，不需要中央服务器，直接用 GitHub 当后端。</td></tr>
<tr><td></td><td><a href="https://github.com/760hdz-creator/Xbox360-Recomp-Tools"><b>Xbox360-Recomp-Tools</b></a><br><sub>760hdz-creator</sub></td><td>把静态重编译 Xbox 360 游戏到 PC 时常用的工具都收集到一起的开源套件（运行时、光盘工具、音频/GPU 辅助等）。</td></tr>
<tr><td><a href="https://github.com/finalpantasy/recomp-forge"><img src="images/recomp-forge-og.png" width="160" alt="finalpantasy/recomp-forge"></a></td><td><a href="https://github.com/finalpantasy/recomp-forge"><b>recomp-forge</b></a><br><sub>finalpantasy</sub></td><td>用 Rust 写的免费开源工具箱，能把你已经拥有的 PC 游戏或任天堂 Switch 游戏的机器码转换成可读的 C 或 Rust 代码，从而原生运行，并支持从 Ghidra 和 REA 导出。</td></tr>
<tr><td></td><td><a href="https://github.com/hammerill/universal-decompiler"><b>universal-decompiler</b></a><br><sub>hammerill</sub></td><td>一套给AI代理用的技能和命令行工具，指导AI把你拥有的任意二进制程序逆向成可以编译的C++源代码。</td></tr>
<tr><td><a href="https://github.com/cognixws/cognix-rea">预览暂不可用 · 查看原项目</a></td><td><a href="https://github.com/cognixws/cognix-rea"><b>cognix-rea</b></a><br><sub>cognixws</sub></td><td>在 PiCode 里使用 REA 的静态分析工具</td></tr>
<tr><td></td><td><a href="https://github.com/LostArtefacts/decomp-tools"><b>decomp-tools</b></a><br><sub>LostArtefacts</sub></td><td>帮助对 Windows 版《古墓丽影2》到《古墓丽影5》做逐字节匹配反编译的工具，使用 Wine 下的原版 MSVC 5/6 编译器。</td></tr>
<tr><td></td><td><a href="https://github.com/zarvox32/vb-native-decompiler"><b>vb-native-decompiler</b></a><br><sub>zarvox32</sub></td><td>一个工具，能把闭源的 Visual Basic 5/6 原生代码程序反编译回可读的 VB 源码，并且逐个过程对照原版机器码做验证。</td></tr>
<tr><td></td><td><a href="https://github.com/MarkMcCaskey/dolphin-decomp-mcp"><b>dolphin-decomp-mcp</b></a><br><sub>MarkMcCaskey</sub></td><td>一个MCP服务器和命令行工具，让AI代理可以实时调试在海豚模拟器里跑的GameCube和Wii游戏。适合做逆向工程和匹配反编译。</td></tr>
<tr><td></td><td><a href="https://github.com/AnvitDevadiga/ree"><b>ree</b></a><br><sub>AnvitDevadiga</sub></td><td>一个工具，会把 Electron 应用、JavaScript、WASM 和二进制文件里那些专门骗 AI 的诱饵和陷阱清掉，让逆向工程模型只看到真正的代码。</td></tr>
<tr><td><a href="https://github.com/kadohack12/binscope"><img src="https://raw.githubusercontent.com/kadohack12/binscope/main/docs/demo.svg" width="160" alt="kadohack12/binscope"></a></td><td><a href="https://github.com/kadohack12/binscope"><b>binscope</b></a><br><sub>kadohack12</sub></td><td>一个简单的命令行工具，看一下 Linux 或 Windows 程序就能快速告诉你它想要什么输入、实际会做什么，适合分析恶意软件或打 CTF。</td></tr>
<tr><td><a href="https://github.com/RivaExits0/patchlens"><img src="images/patchlens-og.png" width="160" alt="RivaExits0/patchlens"></a></td><td><a href="https://github.com/RivaExits0/patchlens"><b>patchlens</b></a><br><sub>RivaExits0</sub></td><td>开源命令行和 AI 工具，对比两个闭源 Windows PE 程序，精确告诉你哪些函数被改了，适合分析补丁。</td></tr>
<tr><td><a href="https://github.com/Mnehmos/mnehmos.reverse-engineer.mcp"><img src="images/remcp.png" width="160" alt="Mnehmos/mnehmos.reverse-engineer.mcp"></a></td><td><a href="https://github.com/Mnehmos/mnehmos.reverse-engineer.mcp"><b>mnehmos.reverse-engineer.mcp</b></a><br><sub>Mnehmos</sub></td><td>一个给 AI 编程助手用的只读逆向工具，能分析二进制文件、反汇编，还能把 JVM 字节码还原成可读 Java</td></tr>
<tr><td></td><td><a href="https://github.com/mashbox-labs/mashbox-decomp"><b>mashbox-decomp</b></a></td><td>用 Rust 写的快速静态反编译器，能把 x86-64 和 ARM 二进制（包括 Linux/Windows 驱动）变成可读的类 C 代码，还带 MCP 服务器给 AI 智能体用。</td></tr>
<tr><td><a href="https://github.com/zevatov/RetroTAS"><img src="https://opengraph.githubassets.com/1/zevatov/RetroTAS" width="160" alt="zevatov/RetroTAS"></a></td><td><a href="https://github.com/zevatov/RetroTAS"><b>RetroTAS</b></a><br><sub>zevatov</sub></td><td>一个本地 MCP 服务器和命令行工具，帮助逆向 NES 游戏、找漏洞、自动做 TAS 速通。</td></tr>
<tr><td></td><td><a href="https://github.com/charles-cty/Win32Wasmify"><b>Win32Wasmify</b></a><br><sub>charles-cty</sub></td><td>用形式化 Sail 模型把 Windows Win32 二进制（x86/x64）翻译成 WebAssembly</td></tr>
<tr><td></td><td><a href="https://github.com/nabvbl/kestrel"><b>kestrel</b></a><br><sub>nabvbl</sub></td><td>高性能 64 位 Windows 进程内存扫描器、结构剖析器和逆向工程工作站</td></tr>
<tr><td></td><td><a href="https://github.com/azlan/hhd"><b>hhd</b></a><br><sub>azlan</sub></td><td>从零干净重写了一个类似著名十六进制编辑器HxD的开源Rust版本，支持超大文件、现代界面、数据检查、查找替换和校验和。</td></tr>
<tr><td></td><td><a href="https://github.com/kotop21/regraph"><b>regraph</b></a><br><sub>kotop21</sub></td><td>从 Ghidra、IDA 或 Binary Ninja 导出的调用图进行索引和导航的命令行工具</td></tr>
<tr><td></td><td><a href="https://github.com/hmatt1/ds-decomp-more-tools"><b>ds-decomp-more-tools</b></a><br><sub>hmatt1</sub></td><td>为匹配反编译额外准备的工具：离线寄存器分配模拟器和并行变体扫描运行器。</td></tr>
<tr><td></td><td><a href="https://github.com/SonnevCo/zrea"><b>zrea</b></a><br><sub>SonnevCo</sub></td><td>一个极小的 MCP 服务器和命令行工具，只提供 5 个工具，让 AI 智能体逆向分析应用和二进制，并支持本地脱敏与净室验证</td></tr>
<tr><td></td><td><a href="https://github.com/MetalSJ13/RecompStation"><b>RecompStation</b></a><br><sub>MetalSJ13</sub></td><td>把各种老主机游戏的静态重编译项目收集到一个可以用手柄操作的统一启动器里。</td></tr>
<tr><td></td><td><a href="https://github.com/whatsmyfuture/OhMyBinary"><b>OhMyBinary</b></a></td><td>便携式 Windows 逆向工程 IDE，带有经过验证的 SSA-C99/ARM64 反编译器、100% 静态引导符号去混淆器、内置 MCP 服务器和 Win32 x64 调试器。</td></tr>
<tr><td></td><td><a href="https://github.com/nihilus/DecompilationCraft"><b>DecompilationCraft</b></a><br><sub>nihilus</sub></td><td>用 Rust 从零写了一个免费开源的反汇编和反编译工具，界面和功能类似 Ghidra 或 IDA Pro。</td></tr>
<tr><td></td><td><a href="https://github.com/CurLeaf/dsh-command-rea"><b>dsh-command-rea</b></a><br><sub>CurLeaf</sub></td><td>DSH /rea 斜杠命令，将逆向分析请求路由到 REA 技能与 MCP 工具。</td></tr>
<tr><td></td><td><a href="https://github.com/MistblastClear/UEBulkExport-rpocket"><b>UEBulkExport-rpocket</b></a><br><sub>MistblastClear</sub></td><td>一个命令行工具，能把整个虚幻引擎游戏包（.pak / .utoc / .ucas）一次性导出成纹理、模型、动画、音频和关卡文件夹。</td></tr>
<tr><td></td><td><a href="https://github.com/austinkregel/corpus_mcp"><b>corpus_mcp</b></a><br><sub>austinkregel</sub></td><td>一个 MCP 服务器，让 AI 智能体能搜索 Ghidra 反编译结果、Lua 代码和项目文档，加快对闭源程序的逆向。</td></tr>
<tr><td></td><td><a href="https://github.com/romangalaxys10-spec/zcode-rea"><b>zcode-rea</b></a><br><sub>romangalaxys10-spec</sub></td><td>ZCode 插件，封装了官方 REA 工具包，让 AI 智能体能带证据地对闭源二进制、应用和网站做逆向。</td></tr>
<tr><td></td><td><a href="https://github.com/sosiman/re-code-mode"><b>re-code-mode</b></a><br><sub>sosiman</sub></td><td>给 AI 智能体提供 radare2、binwalk 等逆向工具的工具箱，专门分析闭源程序，并在本地过滤大输出以免撑爆模型上下文。</td></tr>
<tr><td><a href="https://github.com/PumLFxTH-Code/deeptrace"><img src="images/badged/icons/windows.webp" alt="PumLFxTH-Code/deeptrace (Windows)"></a></td><td><a href="https://github.com/PumLFxTH-Code/deeptrace"><b>deeptrace</b></a><br><sub>PumLFxTH-Code</sub></td><td>免费开源的 Windows 桌面程序，给 AI 智能体一个完整的逆向工作台，用来拆解闭源二进制、安卓应用和原生代码。</td></tr>
<tr><td></td><td><a href="https://github.com/RetroReversing/decomp-repair"><b>decomp-repair</b></a><br><sub>RetroReversing</sub></td><td>一个建议小改动 C 代码的工具，帮助反编译项目与原二进制完全匹配</td></tr>
<tr><td></td><td><a href="https://github.com/bwalsh321/dc-recomp"><b>dc-recomp</b></a><br><sub>bwalsh321</sub></td><td>把世嘉 Dreamcast 游戏的机器码直接翻译成能在 PC 上原生运行的 C 程序的工具，不需要模拟器。</td></tr>
<tr><td></td><td><a href="https://github.com/JidouGhost-TL/gbakit"><b>gbakit</b></a><br><sub>JidouGhost-TL</sub></td><td>从零重写的开源工具包，用来读写 GBA 的 ROM、存档、图形和声音格式，完全不看任天堂的代码。</td></tr>
<tr><td></td><td><a href="https://github.com/R0Y00/Xbox2Windows"><b>Xbox2Windows</b></a><br><sub>R0Y00</sub></td><td>Xbox Series X|S（Scarlett）静态重编译研究：把机器码译成 C++、着色器译成 DXIL，在 x64 Windows + D3D12 上原生运行。含源码构建的 CPU/GPU 测试。完整游戏启动尚未验证。</td></tr>
<tr><td></td><td><a href="https://github.com/sirebacon/psxrecomp-decomp-bridge"><b>psxrecomp-decomp-bridge</b></a></td><td>把 PlayStation 游戏反编译里的函数名和边界喂给 psxrecomp 静态重编译，让生成的代码有可读名字而不是 func_80191B94。</td></tr>
<tr><td></td><td><a href="https://github.com/DimitriFourny/open-decomp"><b>Open Decomp</b></a></td><td>纯 TypeScript 写的原生二进制反编译器，支持 Mac、Windows、Linux，给 AI 智能体提供可读伪代码，不需要 JVM。</td></tr>
<tr><td></td><td><a href="https://github.com/RetroReversing/decomp-assets"><b>decomp-assets</b></a><br><sub>RetroReversing</sub></td><td>一个按文件结构识别并预览游戏资源的工具，不需要为每个游戏单独写偏移表。</td></tr>
<tr><td></td><td><a href="https://github.com/nullbrik/RageForge"><b>RageForge</b></a><br><sub>nullbrik</sub></td><td>一个独立的工具箱，专门用来逆向 Rockstar 的 RAGE 引擎（GTA V、GTA VI 和荒野大镖客2 用的引擎），重点看文件格式和资源检查。</td></tr>
<tr><td><a href="https://github.com/johnathanwbranson-commits/ReverseForge"><img src="images/badged/ReverseForge.webp" alt="ReverseForge (Windows)" width="160"></a></td><td><a href="https://github.com/johnathanwbranson-commits/ReverseForge"><b>ReverseForge</b></a></td><td>一款免费的 Windows 桌面程序，把 REA 和其他逆向工具整合进一个图形界面，方便你分析闭源软件，然后把结果交给编程 AI。</td></tr>
<tr><td></td><td><a href="https://github.com/clang-retro/softgfx"><b>softgfx</b></a><br><sub>clang-retro</sub></td><td>从零重写老式 WinG、DirectDraw 等图形 API，让经典 PC 游戏能在现代 Unix、Mac 和 DOS 系统上运行。</td></tr>
<tr><td><a href="https://github.com/JungHoonGhae/binstudio"><img src="https://raw.githubusercontent.com/JungHoonGhae/binstudio/main/assets/banner-light.svg" width="160" alt="JungHoonGhae/binstudio"></a></td><td><a href="https://github.com/JungHoonGhae/binstudio"><b>binstudio</b></a><br><sub>JungHoonGhae</sub></td><td>桌面工具，能快速把编译好的 Windows/macOS/Linux 程序转成可读的 C 代码和流程图，让 AI 助手当场给函数起名并解释。</td></tr>
<tr><td><a href="https://github.com/AdilKhan19/patchhound"><img src="https://opengraph.githubassets.com/1/AdilKhan19/patchhound" width="160" alt="PatchHound"></a></td><td><a href="https://github.com/AdilKhan19/patchhound"><b>PatchHound</b></a></td><td>本地优先工具，对比两个闭源二进制版本（如游戏补丁或固件），找出变化的函数，并用本地 AI 解释安全修复，还带有给智能体用的 MCP 服务器。</td></tr>
<tr><td></td><td><a href="https://github.com/kumarjayaranga/buildbac"><b>buildbac</b></a><br><sub>kumarjayaranga</sub></td><td>一个零依赖的逆向工程命令行工具加 MCP 服务器，让 AI 编程代理能检查网站、应用和二进制文件，并帮助重写类似的原创版本。</td></tr>
<tr><td></td><td><a href="https://github.com/EthanBird/ghidra-largefile"><b>ghidra-largefile</b></a><br><sub>EthanBird</sub></td><td>用 Ghidra 预览和分析超大闭源 Windows PE 文件的工具</td></tr>
<tr><td></td><td><a href="https://github.com/jumpeip/rust-fid"><b>rust-fid</b></a><br><sub>jumpeip</sub></td><td>帮 Ghidra 识别闭源 Rust 程序里常用函数的 Function ID 数据库</td></tr>
<tr><td></td><td><a href="https://github.com/fission-systems/fission-python"><b>fission-python</b></a><br><sub>fission-systems</sub></td><td>Fission（一个开源的逆向工程和反编译框架）的 Python 绑定</td></tr>
<tr><td></td><td><a href="https://github.com/CodaLilitari/psyq-recomp"><b>psyq-recomp</b></a><br><sub>CodaLilitari</sub></td><td>一套工具箱，把用索尼 PSY-Q 开发的 PlayStation 游戏代码重编译成 C，并用原生 PC 库替换原来的库，从而做成原生 PC 移植。</td></tr>
<tr><td></td><td><a href="https://github.com/mathewsbinny/win2win"><b>win2win</b></a><br><sub>mathewsbinny</sub></td><td>针对闭源 Windows 程序的 Win32（PE32/i386）源码重建与原生 64 位拓宽流水线，带差分验证。</td></tr>
<tr><td></td><td><a href="https://github.com/NL-Retro-Decomps/decomp-mcp"><b>decomp.me MCP Server</b></a></td><td>一个 MCP 服务器，让 AI 编程代理能和 decomp.me 实例对话。代理可以获取已有的反编译 scratch、编译、搜索，以及创建新的。</td></tr>
<tr><td></td><td><a href="https://github.com/codefather-labs/autoreverse"><b>autoreverse</b></a><br><sub>codefather-labs</sub></td><td>一个开源的逆向工程工具，能有条理地分析安卓APK、Linux程序、Windows程序、macOS程序和Electron应用。</td></tr>
<tr><td></td><td><a href="https://github.com/open-source-arcade/gouki"><b>Gouki</b></a></td><td>卡普空 CPS2 格斗游戏的逆向工具和笔记。读取原始 ROM 提取动画、精灵、碰撞框和帧数据。吸血鬼救世主完成度最高。</td></tr>
<tr><td></td><td><a href="https://github.com/NBeing/phobos"><b>Phobos</b></a></td><td>吸血鬼救世主（CPS2）的训练模式、RAM 映射和逆向工程工具。</td></tr>
<tr><td><a href="https://github.com/md1qamar/harforge"><img src="https://opengraph.githubassets.com/1/md1qamar/harforge" width="160" alt="md1qamar/harforge"></a></td><td><a href="https://github.com/md1qamar/harforge"><b>harforge</b></a><br><sub>md1qamar</sub></td><td>一个工具，能从 HAR 记录、cURL 日志和 JS 包里逆向分析闭源或无文档的网页 API，然后自动生成带类型的 TypeScript SDK 和 OpenAPI 规范。</td></tr>
<tr><td><a href="https://github.com/k1yr5/binlens-mcp"><img src="https://opengraph.githubassets.com/1/k1yr5/binlens-mcp" width="160" alt="k1yr5/binlens-mcp"></a></td><td><a href="https://github.com/k1yr5/binlens-mcp"><b>binlens-mcp</b></a><br><sub>k1yr5</sub></td><td>给 AI 代理用的开源 MCP 服务器和命令行工具，能静态分析 PE/ELF/Mach-O 二进制：提取字符串、导入表、熵、IOC 等</td></tr>
</table>

</details>


<a id="atlas-official"></a>

## REA 官方 Showcase

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://rea.tools/showcase/dx-ball/"><img src="images/showcase-dx-ball.png" width="160" alt="DX-Ball: sound-pan function"></a></td><td><a href="https://rea.tools/showcase/dx-ball/"><b>DX-Ball: sound-pan function</b></a></td><td>看 REA 把 DX-Ball 的一个音效函数还原成逐字节一致的 C</td></tr>
<tr><td><a href="https://rea.tools/showcase/notion/"><img src="images/showcase-notion.png" width="160" alt="Notion: Electron clipboard bridge"></a></td><td><a href="https://rea.tools/showcase/notion/"><b>Notion: Electron clipboard bridge</b></a></td><td>跟着一次 Notion 复制操作，从页面一路追到 IPC 和主进程</td></tr>
<tr><td><a href="https://rea.tools/showcase/th04/"><img src="images/showcase-th04.png" width="160" alt="TH04: PC-98 bullet-ring maths"></a></td><td><a href="https://rea.tools/showcase/th04/"><b>TH04: PC-98 bullet-ring maths</b></a></td><td>从 16 位 DOS 代码里找回东方幻想乡的弹幕角度算法</td></tr>
<tr><td><a href="https://rea.tools/showcase/aegis/"><img src="images/badged/Aegis-TOTP-code-generation.webp" alt="Aegis: TOTP code generation (Android)" width="160"></a></td><td><a href="https://rea.tools/showcase/aegis/"><b>Aegis: TOTP code generation</b></a></td><td>看清 Aegis 安卓应用是怎样生成两步验证码的</td></tr>
<tr><td><a href="https://rea.tools/showcase/ctf/"><img src="images/showcase-ctf.png" width="160" alt="CTF: flag checker"></a></td><td><a href="https://rea.tools/showcase/ctf/"><b>CTF: flag checker</b></a></td><td>一步步解开 DownUnderCTF 2023 的逆向题</td></tr>
</table>

<a id="atlas-rea"></a>

## 可选视图：使用 REA 的项目

这个证据标记子集复用上方平台与主题目录中的条目。本地图同样收录不依赖 REA 的独立工具与项目。

<details>
<summary>展开 72 条 REA 标记记录</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th></tr>
<tr><td><a href="https://github.com/morluto/rea/discussions/2254"><img src="images/rea-discussion-2254.png" width="160" alt="REA discussion #2254"></a></td><td><a href="https://github.com/morluto/rea/discussions/2254"><b>REA discussion #2254</b></a></td><td>分析去符号的 bzip2，并对照真实构建验证</td></tr>
<tr><td><a href="https://github.com/horizon-rust/horizon"><img src="images/horizon-cover.jpg" width="160" alt="horizon-rust/horizon"></a></td><td><a href="https://github.com/horizon-rust/horizon"><b>horizon</b></a><br><sub>horizon-rust</sub></td><td>用 Rust 从零重写的 Minecraft Java 版 26.3 免费开源版。能打开你已有的世界并遵循相同规则，用数百个测试与原版对比验证。使用 REA 工具检查 Java 字节码。</td></tr>
<tr><td><a href="https://github.com/QuixiAI/nvdriver"><img src="images/nvdriver.png" width="160" alt="nvdriver"></a></td><td><a href="https://github.com/QuixiAI/nvdriver"><b>nvdriver</b></a></td><td>用 Rust 写的开源 Linux 内核 NVIDIA 显卡驱动，从闭源驱动逆向而来（借助 AI 和 REA）。可直接替代官方驱动使用。</td></tr>
<tr><td><a href="https://github.com/cranebeaker/coop-anything"><img src="https://coopanything.app/assets/share/home.jpg?v=36a840d06a" width="160" alt="cranebeaker/coop-anything"></a></td><td><a href="https://github.com/cranebeaker/coop-anything"><b>coop-anything</b></a><br><sub>cranebeaker</sub></td><td>用 REA 调查入口，为单机游戏添加合作模式的 MCP 服务器与技能</td></tr>
<tr><td><a href="https://github.com/Caho1/open-claude-ui"><img src="https://openclaudeui.com/og/site/home.png" width="160" alt="Caho1/open-claude-ui"></a></td><td><a href="https://github.com/Caho1/open-claude-ui"><b>open-claude-ui</b></a><br><sub>Caho1</sub></td><td>用 REA 深度拆解并高保真还原 Claude 桌面端 UI 组件与交互物理</td></tr>
<tr><td><a href="https://github.com/Noelo-Lab/kuna"><img src="https://raw.githubusercontent.com/Noelo-Lab/kuna/main/assets/kuna_transparent.png" width="160" alt="Noelo-Lab/kuna"></a></td><td><a href="https://github.com/Noelo-Lab/kuna"><b>kuna</b></a><br><sub>Noelo-Lab</sub></td><td>一个面向AI智能体优先的反编译器，用Rust从Ghidra移植而来，专门设计成让AI代理能自动持续改进它。</td></tr>
<tr><td><a href="https://github.com/MiaAI-Lab/sparkDash"><img src="https://mia-ai.net/assets/img/lab/projects/sparkdash/overview-1600.webp" width="160" alt="MiaAI-Lab/sparkDash"></a></td><td><a href="https://github.com/MiaAI-Lab/sparkDash"><b>sparkDash</b></a><br><sub>MiaAI-Lab</sub></td><td>集成 REA 长时分析任务、按需加载结果的多设备仪表盘</td></tr>
<tr><td><a href="https://github.com/Artesiana/bridge-anything"><img src="https://opengraph.githubassets.com/1/Artesiana/bridge-anything" width="160" alt="Artesiana/bridge-anything"></a></td><td><a href="https://github.com/Artesiana/bridge-anything"><b>bridge-anything</b></a><br><sub>Artesiana</sub></td><td>给 AI 编程代理用的技能，借助 REA 逆向工具去看那些没有公开接口的老软件内部，然后建一个小桥让你的应用能读写它的数据。</td></tr>
<tr><td><a href="https://github.com/michaelshimeles/terminal"><img src="https://raw.githubusercontent.com/michaelshimeles/terminal/master/docs/img/overview.png" width="160" alt="michaelshimeles/terminal"></a></td><td><a href="https://github.com/michaelshimeles/terminal"><b>terminal</b></a><br><sub>michaelshimeles</sub></td><td>Rust 写的彭博风格交易终端</td></tr>
<tr><td><a href="https://github.com/EynaExp/reva"><img src="images/reva-og.png" width="160" alt="EynaExp/reva"></a></td><td><a href="https://github.com/EynaExp/reva"><b>reva</b></a><br><sub>EynaExp</sub></td><td>自托管的逆向工程工作台：每个文件在独立 Docker 沙箱中运行真实工具（通过 REA MCP），AI 分析师可进行反编译、反汇编、加密检查，并保留带证据的发现。</td></tr>
<tr><td><a href="https://github.com/Xiangyu-CAS/ReaCut"><img src="https://raw.githubusercontent.com/Xiangyu-CAS/ReaCut/main/docs/screenshots/reacut-chatgpt-sidebar.png" width="160" alt="Xiangyu-CAS/ReaCut"></a></td><td><a href="https://github.com/Xiangyu-CAS/ReaCut"><b>ReaCut</b></a><br><sub>Xiangyu-CAS</sub></td><td>用 REA 研究剪映后重做的开源离线剪辑软件</td></tr>
<tr><td><a href="https://github.com/ShadowSwaps/REA-Reconstruction-Companion"><img src="https://opengraph.githubassets.com/1/ShadowSwaps/REA-Reconstruction-Companion" width="160" alt="ShadowSwaps/REA-Reconstruction-Companion"></a></td><td><a href="https://github.com/ShadowSwaps/REA-Reconstruction-Companion"><b>REA-Reconstruction-Companion</b></a><br><sub>ShadowSwaps</sub></td><td>让重建过程始终有证据可查的智能体技能</td></tr>
<tr><td><a href="https://github.com/michaelshimeles/rec-rs"><img src="images/badged/michaelshimeles-rec-rs.webp" alt="michaelshimeles/rec-rs (macOS)" width="160"></a></td><td><a href="https://github.com/michaelshimeles/rec-rs"><b>rec-rs</b></a><br><sub>michaelshimeles</sub></td><td>Rust 写的 macOS 快速录屏工具，参照 OBS 设计</td></tr>
<tr><td><a href="https://github.com/michaelshimeles/sketch"><img src="images/badged/michaelshimeles-sketch.webp" alt="michaelshimeles/sketch (Linux, macOS)" width="160"></a></td><td><a href="https://github.com/michaelshimeles/sketch"><b>sketch</b></a><br><sub>michaelshimeles</sub></td><td>Rust 写的无限设计画布，研究 Paper 后重建</td></tr>
<tr><td></td><td><a href="https://github.com/giveen/decomp.anything"><b>decomp.anything</b></a><br><sub>giveen</sub></td><td>停更的匹配式反编译器 decomp.wtf 的活跃分支；增加了 Windows/Linux 二进制支持，并接入 REA，让 AI 也能逆向非游戏程序。</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/dx-ball"><img src="https://raw.githubusercontent.com/N0zoM1z0/dx-ball/main/resources/dxball-title.png" width="160" alt="N0zoM1z0/dx-ball"></a></td><td><a href="https://github.com/N0zoM1z0/dx-ball"><b>dx-ball</b></a><br><sub>N0zoM1z0</sub></td><td>用 C/C++ 重建 DX-Ball 1.07，并对照原版 x86 测试</td></tr>
<tr><td><a href="https://github.com/czcdr/dsh-plugin-rea"><img src="https://raw.githubusercontent.com/czcdr/dsh-plugin-rea/main/assets/screenshot-1.png" width="160" alt="czcdr/dsh-plugin-rea"></a></td><td><a href="https://github.com/czcdr/dsh-plugin-rea"><b>dsh-plugin-rea</b></a><br><sub>czcdr</sub></td><td>在 DeepSeek Harness 里用 REA，自动装好 Ghidra</td></tr>
<tr><td><a href="https://github.com/glauberlima/open-scrantic"><img src="images/badged/glauberlima-open-scrantic.webp" alt="glauberlima/open-scrantic (Windows, Linux, macOS)" width="160"></a></td><td><a href="https://github.com/glauberlima/open-scrantic"><b>open-scrantic</b></a><br><sub>glauberlima</sub></td><td>用 REA 逆向并重写的 1992 年 Johnny Castaway 屏保（Rust）</td></tr>
<tr><td><a href="https://github.com/Moxnatiy/OpenBattlefield2"><img src="images/badged/Moxnatiy-OpenBattlefield2.webp" alt="Moxnatiy/OpenBattlefield2 (Windows, macOS)" width="160"></a></td><td><a href="https://github.com/Moxnatiy/OpenBattlefield2"><b>OpenBattlefield2</b></a><br><sub>Moxnatiy</sub></td><td>战地 2 引擎的 C++20 净室重写（读取你自己的游戏）</td></tr>
<tr><td><a href="https://github.com/0xshlomil/ida-free-mcp"><img src="https://opengraph.githubassets.com/1/0xshlomil/ida-free-mcp" width="160" alt="0xshlomil/ida-free-mcp"></a></td><td><a href="https://github.com/0xshlomil/ida-free-mcp"><b>ida-free-mcp</b></a><br><sub>0xshlomil</sub></td><td>通过 MCP 让 AI 智能体使用免费版 IDA</td></tr>
<tr><td></td><td><a href="https://github.com/nicolvus/a6000-fw-decomp"><b>a6000-fw-decomp</b></a><br><sub>nicolvus</sub></td><td>用 REA 和 Ghidra 拆索尼 A6000 相机固件</td></tr>
<tr><td><a href="https://github.com/sqwu/rea-gems"><img src="images/rea-gems-og.png" width="160" alt="sqwu/rea-gems"></a></td><td><a href="https://github.com/sqwu/rea-gems"><b>rea-gems</b></a><br><sub>sqwu</sub></td><td>精选并自动更新的 REA 工具包优秀逆向工程案例画廊。</td></tr>
<tr><td><a href="https://github.com/akitaonrails/rea-launcher-sdk"><img src="images/launcher-sdk-og.png" width="160" alt="akitaonrails/rea-launcher-sdk"></a></td><td><a href="https://github.com/akitaonrails/rea-launcher-sdk"><b>rea-launcher-sdk</b></a><br><sub>akitaonrails</sub></td><td>一个帮助 AI 编程助手为老 PC 游戏制作现代启动器的工具包。它配合 REA 逆向工程工具，让 AI 能分析原版游戏并让它在现在的电脑上跑得更好。</td></tr>
<tr><td><a href="https://github.com/lxistired/ledger-reborn"><img src="images/badged/lxistired-ledger-reborn.webp" alt="lxistired/ledger-reborn (macOS)" width="160"></a></td><td><a href="https://github.com/lxistired/ledger-reborn"><b>ledger-reborn</b></a><br><sub>lxistired</sub></td><td>本地优先的记账应用，参照 QuickBooks Mac 版</td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th04"><img src="https://raw.githubusercontent.com/N0zoM1z0/th04/main/resources/title-screen.png" width="160" alt="N0zoM1z0/th04"></a></td><td><a href="https://github.com/N0zoM1z0/th04"><b>th04</b></a><br><sub>N0zoM1z0</sub></td><td>东方幻想乡（PC-98）的可读源码，对照原编译器校验</td></tr>
<tr><td></td><td><a href="https://github.com/tanepiper/game-frame"><b>game-frame</b></a><br><sub>tanepiper</sub></td><td>让 AI agent 从发行文件逆向游戏的框架</td></tr>
<tr><td><a href="https://github.com/gryszzz/reverse-engineer-everything"><img src="https://raw.githubusercontent.com/gryszzz/reverse-engineer-everything/main/docs/assets/studio/theater.png" width="160" alt="gryszzz/reverse-engineer-everything"></a></td><td><a href="https://github.com/gryszzz/reverse-engineer-everything"><b>reverse-engineer-everything</b></a><br><sub>gryszzz</sub></td><td>基于 REA 引擎的本地工作台和调查工作室，用于有证据支持的软件分析，文件不上云。</td></tr>
<tr><td><a href="https://github.com/a-barzanti/ai-rebuilds"><img src="images/badged/icons/web.webp" alt="a-barzanti/ai-rebuilds (Web / HTML5)"></a></td><td><a href="https://github.com/a-barzanti/ai-rebuilds"><b>ai-rebuilds</b></a><br><sub>a-barzanti</sub></td><td>被遗弃的老游戏重回浏览器，不含任何原版文件</td></tr>
<tr><td><a href="https://github.com/rodneypantonial/sims3-modernization"><img src="https://upload.wikimedia.org/wikipedia/en/6/6f/Sims3cover.jpg" width="160" alt="rodneypantonial/sims3-modernization"></a></td><td><a href="https://github.com/rodneypantonial/sims3-modernization"><b>sims3-modernization</b></a><br><sub>rodneypantonial</sub></td><td>让模拟人生 3 在新电脑上少卡顿、少崩溃</td></tr>
<tr><td><a href="https://github.com/alexmi256/rea-agent-docker"><img src="https://opengraph.githubassets.com/1/alexmi256/rea-agent-docker" width="160" alt="alexmi256/rea-agent-docker"></a></td><td><a href="https://github.com/alexmi256/rea-agent-docker"><b>rea-agent-docker</b></a><br><sub>alexmi256</sub></td><td>REA 的 Docker 镜像，含 Ghidra/Hopper/IDA 版本</td></tr>
<tr><td><a href="https://github.com/cudanexus/vd-streamer-linux"><img src="images/badged/cudanexus-vd-streamer-linux.webp" alt="cudanexus/vd-streamer-linux (Linux)" width="160"></a></td><td><a href="https://github.com/cudanexus/vd-streamer-linux"><b>vd-streamer-linux</b></a><br><sub>cudanexus</sub></td><td>把 Linux 桌面串流到 Quest、Pico 头显</td></tr>
<tr><td><a href="https://github.com/pablodiazjorge/rea-lab"><img src="https://opengraph.githubassets.com/1/pablodiazjorge/rea-lab" width="160" alt="pablodiazjorge/rea-lab"></a></td><td><a href="https://github.com/pablodiazjorge/rea-lab"><b>rea-lab</b></a><br><sub>pablodiazjorge</sub></td><td>Windows + Ghidra 练习题和预注册的 REA 评测</td></tr>
<tr><td><a href="https://github.com/EndLess728/MiTV-Remote"><img src="images/badged/EndLess728-MiTV-Remote.webp" alt="EndLess728/MiTV-Remote (macOS, Android, iOS)" width="160"></a></td><td><a href="https://github.com/EndLess728/MiTV-Remote"><b>MiTV-Remote</b></a><br><sub>EndLess728</sub></td><td>在 Mac、安卓、iPhone 上用 Wi-Fi 遥控小米电视</td></tr>
<tr><td><a href="https://github.com/sickpyramid/ReaFuse"><img src="https://opengraph.githubassets.com/1/sickpyramid/ReaFuse" width="160" alt="sickpyramid/ReaFuse"></a></td><td><a href="https://github.com/sickpyramid/ReaFuse"><b>ReaFuse</b></a><br><sub>sickpyramid</sub></td><td>借助 REA 把两个 JS/TS 项目融合成一个</td></tr>
<tr><td><a href="https://github.com/ucodia/desktop-games-nostalgia"><img src="images/badged/ucodia-desktop-games-nostalgia.webp" alt="ucodia/desktop-games-nostalgia (macOS, Web / HTML5)" width="160"></a></td><td><a href="https://github.com/ucodia/desktop-games-nostalgia"><b>desktop-games-nostalgia</b></a><br><sub>ucodia</sub></td><td>再砸一次桌面：Gemtree 2000 年的小玩具登上 macOS 和网页</td></tr>
<tr><td><a href="https://github.com/B-Howell/soundconnect-desktop"><img src="images/badged/B-Howell-soundconnect-desktop.webp" alt="B-Howell/soundconnect-desktop (Windows)" width="160"></a></td><td><a href="https://github.com/B-Howell/soundconnect-desktop"><b>soundconnect-desktop</b></a><br><sub>B-Howell</sub></td><td>在 Windows 桌面上控制索尼蓝牙耳机</td></tr>
<tr><td><a href="https://github.com/OpenRsG/GunZRs"><img src="images/badged/OpenRsG-GunZRs.webp" alt="OpenRsG/GunZRs (Windows, Linux, Web / HTML5)" width="160"></a></td><td><a href="https://github.com/OpenRsG/GunZRs"><b>GunZRs</b></a><br><sub>OpenRsG</sub></td><td>GunZ：The Duel 用 Rust + Bevy 重生</td></tr>
<tr><td><a href="https://github.com/iammukeshm/hexgrab"><img src="images/badged/iammukeshm-hexgrab.webp" alt="iammukeshm/hexgrab (Windows)" width="160"></a></td><td><a href="https://github.com/iammukeshm/hexgrab"><b>hexgrab</b></a><br><sub>iammukeshm</sub></td><td>迷你 Windows 取色器，从 PowerToys 二进制研究而来</td></tr>
<tr><td><a href="https://github.com/Nowng/rea-mcp"><img src="https://opengraph.githubassets.com/1/Nowng/rea-mcp" width="160" alt="Nowng/rea-mcp"></a></td><td><a href="https://github.com/Nowng/rea-mcp"><b>rea-mcp</b></a><br><sub>Nowng</sub></td><td>在 LM Studio 里配合本地模型用 REA</td></tr>
<tr><td><a href="https://github.com/grisuno/VSL-DSP"><img src="https://opengraph.githubassets.com/1/grisuno/VSL-DSP" width="160" alt="grisuno/VSL-DSP"></a></td><td><a href="https://github.com/grisuno/VSL-DSP"><b>VSL-DSP</b></a><br><sub>grisuno</sub></td><td>PreSonus AudioBox VSL 声卡的 Linux 内核模块</td></tr>
<tr><td><a href="https://github.com/NullLabTests/OpenBSD_netcat_REA"><img src="https://raw.githubusercontent.com/NullLabTests/OpenBSD_netcat_REA/main/assets/rea-pipeline.png" width="160" alt="NullLabTests/OpenBSD_netcat_REA"></a></td><td><a href="https://github.com/NullLabTests/OpenBSD_netcat_REA"><b>OpenBSD_netcat_REA</b></a><br><sub>NullLabTests</sub></td><td>用 REA + Ghidra 静态分析 netcat-openbsd</td></tr>
<tr><td><a href="https://github.com/tuunanet/rea-ski-or-die-reconstruction"><img src="https://raw.githubusercontent.com/tuunanet/rea-ski-or-die-reconstruction/main/docs/snowball-war.gif" width="160" alt="tuunanet/rea-ski-or-die-reconstruction"></a></td><td><a href="https://github.com/tuunanet/rea-ski-or-die-reconstruction"><b>rea-ski-or-die-reconstruction</b></a><br><sub>tuunanet</sub></td><td>Ski or Die 的雪球大战，用 Rust + SDL2 重做（素材自备）</td></tr>
<tr><td><a href="https://github.com/az9713/wispr-flow-rea-teardown"><img src="https://img.youtube.com/vi/FnB9tHKBJXQ/maxresdefault.jpg" width="160" alt="az9713/wispr-flow-rea-teardown"></a></td><td><a href="https://github.com/az9713/wispr-flow-rea-teardown"><b>wispr-flow-rea-teardown</b></a><br><sub>az9713</sub></td><td>拆解 Wispr Flow 语音管线，附 64 行重写版</td></tr>
<tr><td><a href="https://github.com/zhaofeng130/dsh-rea"><img src="https://opengraph.githubassets.com/1/zhaofeng130/dsh-rea" width="160" alt="zhaofeng130/dsh-rea"></a></td><td><a href="https://github.com/zhaofeng130/dsh-rea"><b>dsh-rea</b></a><br><sub>zhaofeng130</sub></td><td>给 DeepSeek Harness 加上 REA 技能和工具</td></tr>
<tr><td><a href="https://github.com/pablodiazjorge/rea-casebook"><img src="https://raw.githubusercontent.com/pablodiazjorge/rea-casebook/main/media/session-dark.png" width="160" alt="pablodiazjorge/rea-casebook"></a></td><td><a href="https://github.com/pablodiazjorge/rea-casebook"><b>rea-casebook</b></a><br><sub>pablodiazjorge</sub></td><td>让 Claude Code 的每条结论都引用真实 REA 证据</td></tr>
<tr><td><a href="https://github.com/KarlssonChristoffer/DiskLens"><img src="images/badged/KarlssonChristoffer-DiskLens.webp" alt="KarlssonChristoffer/DiskLens (Windows)" width="160"></a></td><td><a href="https://github.com/KarlssonChristoffer/DiskLens"><b>DiskLens</b></a><br><sub>KarlssonChristoffer</sub></td><td>像 WinDirStat 一样看清 Windows 11 磁盘被什么占满</td></tr>
<tr><td><a href="https://github.com/sheilacraig/dsh-rea-mcp"><img src="https://opengraph.githubassets.com/1/sheilacraig/dsh-rea-mcp" width="160" alt="sheilacraig/dsh-rea-mcp"></a></td><td><a href="https://github.com/sheilacraig/dsh-rea-mcp"><b>dsh-rea-mcp</b></a><br><sub>sheilacraig</sub></td><td>只靠配置就把 REA 挂进 DeepSeek Harness</td></tr>
<tr><td></td><td><a href="https://github.com/Stijnus/dsh-rev-eng"><b>dsh-rev-eng</b></a><br><sub>Stijnus</sub></td><td>将 REA 技能与可选 MCP 打包为 DSH 插件，用于逆向工程与 Mac 应用构建。</td></tr>
<tr><td><a href="https://github.com/alemigav/re2-64-decomp"><img src="https://opengraph.githubassets.com/1/alemigav/re2-64-decomp" width="160" alt="alemigav/re2-64-decomp"></a></td><td><a href="https://github.com/alemigav/re2-64-decomp"><b>re2-64-decomp</b></a><br><sub>alemigav</sub></td><td>用 AI 工具（REA + Ghidra）拆解任天堂64版《生化危机2》。有数千个反编译函数和验证套件，不含游戏ROM。</td></tr>
<tr><td><a href="https://github.com/ya123-4/rea-dsh-plugin"><img src="https://opengraph.githubassets.com/1/ya123-4/rea-dsh-plugin" width="160" alt="ya123-4/rea-dsh-plugin"></a></td><td><a href="https://github.com/ya123-4/rea-dsh-plugin"><b>rea-dsh-plugin</b></a><br><sub>ya123-4</sub></td><td>在 DeepSeek Harness 中注册 REA 的 MCP 工具</td></tr>
<tr><td><a href="https://github.com/jinshi666888/rea-playbook"><img src="https://raw.githubusercontent.com/jinshi666888/rea-playbook/main/docs/assets/demo.gif" width="160" alt="jinshi666888/rea-playbook"></a></td><td><a href="https://github.com/jinshi666888/rea-playbook"><b>rea-playbook</b></a><br><sub>jinshi666888</sub></td><td>带迷你 Electron 靶子的 REA 动手实验</td></tr>
<tr><td><a href="https://github.com/UnknownHacker1/rea-groundtruth"><img src="https://opengraph.githubassets.com/1/UnknownHacker1/rea-groundtruth" width="160" alt="UnknownHacker1/rea-groundtruth"></a></td><td><a href="https://github.com/UnknownHacker1/rea-groundtruth"><b>rea-groundtruth</b></a><br><sub>UnknownHacker1</sub></td><td>拿真实源码检验 REA 的分析报告</td></tr>
<tr><td><a href="https://github.com/az9713/REA-demo"><img src="https://opengraph.githubassets.com/1/az9713/REA-demo" width="160" alt="az9713/REA-demo"></a></td><td><a href="https://github.com/az9713/REA-demo"><b>REA-demo</b></a><br><sub>az9713</sub></td><td>让 REA 分析它自己，附可证伪的预测</td></tr>
<tr><td></td><td><a href="https://github.com/protonspy/opencode-rea"><b>opencode-rea</b></a></td><td>一键启动 OpenCode 并挂上 REA 逆向工程 MCP 服务器的启动器。</td></tr>
<tr><td><a href="https://github.com/finalpantasy/recomp-forge"><img src="images/recomp-forge-og.png" width="160" alt="finalpantasy/recomp-forge"></a></td><td><a href="https://github.com/finalpantasy/recomp-forge"><b>recomp-forge</b></a><br><sub>finalpantasy</sub></td><td>用 Rust 写的免费开源工具箱，能把你已经拥有的 PC 游戏或任天堂 Switch 游戏的机器码转换成可读的 C 或 Rust 代码，从而原生运行，并支持从 Ghidra 和 REA 导出。</td></tr>
<tr><td><a href="https://github.com/AdamLinCodes/AdamTerm"><img src="images/badged/AdamLinCodes-AdamTerm.webp" alt="AdamLinCodes/AdamTerm (macOS)" width="160"></a></td><td><a href="https://github.com/AdamLinCodes/AdamTerm"><b>AdamTerm</b></a><br><sub>AdamLinCodes</sub></td><td>研究 Ghostty 后做出的极简 macOS 终端</td></tr>
<tr><td><a href="https://github.com/cognixws/cognix-rea">预览暂不可用 · 查看原项目</a></td><td><a href="https://github.com/cognixws/cognix-rea"><b>cognix-rea</b></a><br><sub>cognixws</sub></td><td>在 PiCode 里使用 REA 的静态分析工具</td></tr>
<tr><td></td><td><a href="https://github.com/MikkoMaggieMore/curious-george-gba-decomp"><b>curious-george-gba-decomp</b></a><br><sub>MikkoMaggieMore</sub></td><td>用 REA 和 Ghidra 把 GBA 游戏《好奇猴乔治》反编译成 C++。重编译版本几乎完全可玩，能通关。</td></tr>
<tr><td></td><td><a href="https://github.com/N0zoM1z0/th18"><b>th18</b></a><br><sub>N0zoM1z0</sub></td><td>把东方虹龙洞（Touhou 18）原版日文 1.00a 的闭源程序重建成可编译的源代码</td></tr>
<tr><td><a href="https://github.com/chilliesdev/fmseasonhub-re"><img src="images/badged/icons/macos.webp" alt="chilliesdev/fmseasonhub-re (macOS)"></a></td><td><a href="https://github.com/chilliesdev/fmseasonhub-re"><b>fmseasonhub-re</b></a><br><sub>chilliesdev</sub></td><td>用 REA 拆解 FM Season Hub 应用的分析笔记</td></tr>
<tr><td><a href="https://github.com/carlhako/keen-clone"><img src="images/badged/carlhako-keen-clone.webp" alt="carlhako/keen-clone (Linux)" width="160"></a></td><td><a href="https://github.com/carlhako/keen-clone"><b>keen-clone</b></a><br><sub>carlhako</sub></td><td>用 REA + Ghidra 函数级还原的 Commander Keen 1 原生 Linux/SDL2 重实现</td></tr>
<tr><td></td><td><a href="https://github.com/NathanKanaeru/samp-client-re"><b>samp-client-re</b></a><br><sub>NathanKanaeru</sub></td><td>用 REA/Ghidra 恢复架构的 SA-MP 0.3.DL-R1 clean-room 客户端重实现</td></tr>
<tr><td></td><td><a href="https://github.com/CurLeaf/dsh-command-rea"><b>dsh-command-rea</b></a><br><sub>CurLeaf</sub></td><td>DSH /rea 斜杠命令，将逆向分析请求路由到 REA 技能与 MCP 工具。</td></tr>
<tr><td></td><td><a href="https://github.com/romangalaxys10-spec/zcode-rea"><b>zcode-rea</b></a><br><sub>romangalaxys10-spec</sub></td><td>ZCode 插件，封装了官方 REA 工具包，让 AI 智能体能带证据地对闭源二进制、应用和网站做逆向。</td></tr>
<tr><td></td><td><a href="https://github.com/nextcode4u/jEnesisDS-Decomp-REA"><b>jEnesisDS-Decomp-REA</b></a><br><sub>nextcode4u</sub></td><td>一个免费开源的闭源jEnesisDS 0.7.4（任天堂DS上的世嘉Genesis模拟器）静态反编译项目，使用REA和Ghidra完成，并包含逐字节匹配的ROM重建。</td></tr>
<tr><td><a href="https://github.com/johnathanwbranson-commits/ReverseForge"><img src="images/badged/ReverseForge.webp" alt="ReverseForge (Windows)" width="160"></a></td><td><a href="https://github.com/johnathanwbranson-commits/ReverseForge"><b>ReverseForge</b></a></td><td>一款免费的 Windows 桌面程序，把 REA 和其他逆向工具整合进一个图形界面，方便你分析闭源软件，然后把结果交给编程 AI。</td></tr>
<tr><td></td><td><a href="https://github.com/palaashatri/vostro-1550-touchpad-driver"><b>vostro-1550-touchpad-driver</b></a><br><sub>palaashatri</sub></td><td>戴尔 Vostro 1550 闭源 Alps 触控板的开源 Windows 驱动，用 REA 从厂商驱动逆向而来，已在真机测试。</td></tr>
<tr><td><a href="https://rea.tools/showcase/dx-ball/"><img src="images/showcase-dx-ball.png" width="160" alt="DX-Ball: sound-pan function"></a></td><td><a href="https://rea.tools/showcase/dx-ball/"><b>DX-Ball: sound-pan function</b></a></td><td>看 REA 把 DX-Ball 的一个音效函数还原成逐字节一致的 C</td></tr>
<tr><td><a href="https://rea.tools/showcase/notion/"><img src="images/showcase-notion.png" width="160" alt="Notion: Electron clipboard bridge"></a></td><td><a href="https://rea.tools/showcase/notion/"><b>Notion: Electron clipboard bridge</b></a></td><td>跟着一次 Notion 复制操作，从页面一路追到 IPC 和主进程</td></tr>
<tr><td><a href="https://rea.tools/showcase/th04/"><img src="images/showcase-th04.png" width="160" alt="TH04: PC-98 bullet-ring maths"></a></td><td><a href="https://rea.tools/showcase/th04/"><b>TH04: PC-98 bullet-ring maths</b></a></td><td>从 16 位 DOS 代码里找回东方幻想乡的弹幕角度算法</td></tr>
<tr><td><a href="https://rea.tools/showcase/aegis/"><img src="images/badged/Aegis-TOTP-code-generation.webp" alt="Aegis: TOTP code generation (Android)" width="160"></a></td><td><a href="https://rea.tools/showcase/aegis/"><b>Aegis: TOTP code generation</b></a></td><td>看清 Aegis 安卓应用是怎样生成两步验证码的</td></tr>
<tr><td><a href="https://rea.tools/showcase/ctf/"><img src="images/showcase-ctf.png" width="160" alt="CTF: flag checker"></a></td><td><a href="https://rea.tools/showcase/ctf/"><b>CTF: flag checker</b></a></td><td>一步步解开 DownUnderCTF 2023 的逆向题</td></tr>
</table>

</details>

<a id="atlas-data"></a>

## 数据与贡献

[data.json](data.json) 保存目录条目，[descriptions.json](descriptions.json) 保存展示简介；[game_groups.json](game_groups.json) 把同一游戏的独立项目归在一起；[target_systems.json](target_systems.json) 记录有依据的目标运行系统，用于配图标识；[skill-map.json](skill-map.json) 保存技术映射与来源证据；[llms.txt](llms.txt) 提供面向 Agent 的简明索引。

新增或纠错请先读 [CONTRIBUTING.md](CONTRIBUTING.md)，修改源数据后运行 `python render.py` 和 `python validate.py`，不要直接改生成的 README。部分排序采用 [stars.json](stars.json) 中的历史快照，不代表实时热度或质量排名。

---

另见 / 致谢：许多 REA 社区条目参考并核对了 [AIshihzong/awesome-reverse-engineer-anything](https://github.com/AIshihzong/awesome-reverse-engineer-anything)。

贡献指南见 [CONTRIBUTING.md](CONTRIBUTING.md)。许可：[CC0-1.0](LICENSE)。
