![Reverse Engineering Atlas](images/atlas-hero.webp)

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# Reverse Engineering Atlas · 逆向工程项目地图

按目标、平台和技术整理逆向项目、工具与 Agent 工作流。开始自己动手前，先看看已有成果：游戏反编译与重编译、应用重实现、Android 与 JavaScript 分析、协议、固件及配套工具。

**633 条目录记录 · 627 个 GitHub 仓库 · 10 类 skill 工作流 · 5 种 README 语言**

Switch 2 按编辑优先级置顶，不代表实测热度。分类内沿用累计 Star 快照排序，不是实时趋势；原快照未记录采集时间，缺失计数排在最后。所有条目均保留。

> 独立整理，不绑定某一工具，也不是 REA 或其他上游项目的官方目录。收录不代表背书，不保证项目已完成、安全或适合你的许可用途。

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

**目录与项目权利分开：** 本目录原创贡献采用 [CC0-1.0](LICENSE)。上游代码、截图、商标与其他第三方内容仍受各自权利约束。归档或早期 Alpha 项目仅作为历史/实验参考，不等于默认推荐。

<a id="atlas-games"></a>

## 游戏

### Nintendo Switch 2

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td>—</td><td><a href="https://github.com/Dittobyte/Recompia"><b>Recompia</b></a><br><sub>Dittobyte</sub></td><td>把任天堂 Switch 2 上的《宝可梦 宝可乐园》变成可以在 Windows 或 Linux 上直接运行的原生程序，支持联机、模组和更高分辨率。需要自己准备游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RealZotto/oot2-native"><b>oot2-native</b></a><br><sub>RealZotto</sub></td><td>把任天堂 Switch 2 上的《塞尔达传说：时之笛》重制版变成可以在电脑上直接运行的原生程序。需要自己准备游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td>—</td><td><a href="https://github.com/adriadam10/mkw-recomp"><b>mkw-recomp</b></a><br><sub>adriadam10</sub></td><td>把任天堂 Switch 2 上的《马里奥卡丁车世界》静态重编译成原生 Windows 或 Linux 程序，不用模拟器就能玩。需要自己提供游戏转储文件。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/Lucas-blip-png/dkb-pc-recomp"><img src="images/dkb-pc-recomp.png" width="160" alt="Lucas-blip-png/dkb-pc-recomp"></a></td><td><a href="https://github.com/Lucas-blip-png/dkb-pc-recomp"><b>dkb-pc-recomp</b></a><br><sub>Lucas-blip-png</sub></td><td>把闭源的任天堂 Switch 2 游戏《大金刚 香蕉狂欢》通过静态重编译做成能在 Windows 上原生运行的程序。需要自己的转储，目前能进教程。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/sostenesfreitas/ocarina-recomp"><img src="images/ocarina-og.png" width="160" alt="sostenesfreitas/ocarina-recomp"></a></td><td><a href="https://github.com/sostenesfreitas/ocarina-recomp"><b>ocarina-recomp</b></a><br><sub>sostenesfreitas</sub></td><td>把你自己的 Switch 2 版《塞尔达传说：时之笛》重制成原生 Windows 程序，不需要模拟器。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/drakolordx7/switch2-recomp">预览暂不可用 · 查看原项目</a></td><td><a href="https://github.com/drakolordx7/switch2-recomp"><b>switch2-recomp</b></a><br><sub>drakolordx7</sub></td><td>把任天堂 Switch 2 上的《宝可梦 波克皮亚》变成可以在 Windows 上原生运行的程序，不需要模拟器，用你自己的游戏转储。</td><td>否</td><td><sub><a href="https://github.com/drakolordx7/switch2-recomp">仓库卡片</a></sub></td></tr>
<tr><td><a href="https://github.com/SerenityG4K/SpaceAnimalsRecomp"><img src="https://opengraph.githubassets.com/1/SerenityG4K/SpaceAnimalsRecomp" width="160" alt="SerenityG4K/SpaceAnimalsRecomp"></a></td><td><a href="https://github.com/SerenityG4K/SpaceAnimalsRecomp"><b>SpaceAnimalsRecomp</b></a><br><sub>SerenityG4K</sub></td><td>把任天堂 Switch 2 版的《星际火狐》静态重编译成可以在 Windows 上原生运行的程序，你需要提供自己合法拥有的游戏副本。仓库里不含游戏文件。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/MIXIDtheSilly/kart-recomp"><b>kart-recomp</b></a><br><sub>MIXIDtheSilly</sub></td><td>把任天堂Switch 2的《卡丁车世界》静态重编译成原生Windows程序，用Vulkan渲染。需要自备游戏dump。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Chiuauaa/oot-pc-recomp"><b>oot-pc-recomp</b></a><br><sub>Chiuauaa</sub></td><td>把《塞尔达传说：时之笛》（Switch 2）通过静态重编译做成原生 PC 程序（Vulkan 渲染）。基于 DKB Recomp / TotK Recomp。需要自备游戏 dump，不包含任何游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/NotRexed/Hookshot"><img src="https://opengraph.githubassets.com/1/NotRexed/Hookshot" width="160" alt="NotRexed/Hookshot"></a></td><td><a href="https://github.com/NotRexed/Hookshot"><b>Hookshot</b></a><br><sub>NotRexed</sub></td><td>把任天堂 Switch 2 上的《塞尔达传说：时之笛》重制版变成可以在 Windows 上原生运行的程序，不需要模拟器，用你自己的游戏转储。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/Goldoire/fefw-recomp"><img src="images/fefw-recomp-og.png" width="160" alt="Goldoire/fefw-recomp"></a></td><td><a href="https://github.com/Goldoire/fefw-recomp"><b>fefw-recomp</b></a><br><sub>Goldoire</sub></td><td>把 Switch 2 的《火焰纹章：命运之织》代码静态重编译成原生 PC 程序来玩。需要你自己提供游戏转储，项目里不含任何游戏文件。</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
</table>

### Nintendo Switch

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/GRAnimated/MinecraftLCE"><img src="https://opengraph.githubassets.com/1/GRAnimated/MinecraftLCE" width="160" alt="GRAnimated/MinecraftLCE"></a></td><td><a href="https://github.com/GRAnimated/MinecraftLCE"><b>MinecraftLCE</b></a><br><sub>GRAnimated</sub></td><td>大家正在一点一点地把闭源的《我的世界》主机版（任天堂 Switch 版）还原成可读的源代码。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Dimi-Sama/OrbitalsPCRecomp"><b>OrbitalsPCRecomp</b></a></td><td>用静态重编译把闭源的任天堂 Switch 游戏 Orbitals 做成原生 PC 版本。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/KevinBonnoron/xc2-decomp"><img src="https://opengraph.githubassets.com/1/KevinBonnoron/xc2-decomp" width="160" alt="KevinBonnoron/xc2-decomp"></a></td><td><a href="https://github.com/KevinBonnoron/xc2-decomp"><b>xc2-decomp</b></a><br><sub>KevinBonnoron</sub></td><td>任天堂Switch版《异度神剑2》的匹配反编译：能重建原版游戏二进制的源码项目。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/jmars125/xcx-recomp"><b>xcx-recomp</b></a><br><sub>jmars125</sub></td><td>把闭源的《异度神剑 X 终极版》（Switch）通过静态重编译做成了能在 Windows 上原生运行的程序。需要自己提供合法转储的游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ILFforever/YW4Recomp"><b>YW4Recomp</b></a><br><sub>ILFforever</sub></td><td>把任天堂Switch上的《妖怪手表4++》静态重编译成原生Windows和Linux程序，自带Vulkan渲染器。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/var-flotsam/dread-decomp"><b>dread-decomp</b></a><br><sub>var-flotsam</sub></td><td>对任天堂Switch上的《密特罗德 生存恐惧》做逐字节匹配的反编译，目标是做出真正的原生PC移植版。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/Revivedx/SavageWindRecomp"><img src="images/Revivedx-SavageWindRecomp-og.png" width="160" alt="Revivedx/SavageWindRecomp"></a></td><td><a href="https://github.com/Revivedx/SavageWindRecomp"><b>SavageWindRecomp</b></a><br><sub>Revivedx</sub></td><td>把闭源的《塞尔达传说：旷野之息》（Switch）变成你能在 Windows/Linux 上跑的原生程序（需自备文件）</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td><a href="https://github.com/captainj-sparrow/astral-chain-pc-recomp"><img src="images/captainj-sparrow-astral-chain-pc-recomp-og.png" width="160" alt="captainj-sparrow/astral-chain-pc-recomp"></a></td><td><a href="https://github.com/captainj-sparrow/astral-chain-pc-recomp"><b>astral-chain-pc-recomp</b></a><br><sub>captainj-sparrow</sub></td><td>把闭源的《异界锁链》（Switch）变成你能在 Windows 上跑的原生程序（需自备游戏文件）</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Simon3Sarkis/super-odyssey-pc-recomp"><b>super-odyssey-pc-recomp</b></a><br><sub>Simon3Sarkis</sub></td><td>把任天堂 Switch 上的《超级马里奥 奥德赛》静态重编译成原生 Windows 或 Linux 程序，不用模拟器就能玩。需要自己提供游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/yozander2009-stack/Metroid-Dread-Recomp"><b>Metroid-Dread-Recomp</b></a><br><sub>yozander2009-stack</sub></td><td>把闭源的《银河战士：生存恐惧》（Switch）变成你能在电脑上跑的原生程序（需自备文件）</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Zexyen/Witch-Time"><b>Witch-Time</b></a><br><sub>Zexyen</sub></td><td>把闭源的《猎天使魔女3》（Switch）变成你能在电脑上跑的原生程序（需自备游戏文件）</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/OpenSmash-Ultimate/OpenSmash-Ultimate"><img src="https://opengraph.githubassets.com/1/OpenSmash-Ultimate/OpenSmash-Ultimate" width="160" alt="OpenSmash-Ultimate/OpenSmash-Ultimate"></a></td><td><a href="https://github.com/OpenSmash-Ultimate/OpenSmash-Ultimate"><b>OpenSmash-Ultimate</b></a><br><sub>OpenSmash-Ultimate</sub></td><td>把任天堂 Switch 上的《Super Smash Bros. Ultimate》通过静态重编译合并做成原生 PC 版。需要自备转储和密钥。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/tukidev-lgtm/Tera-recomp"><b>Tera-recomp</b></a><br><sub>tukidev-lgtm</sub></td><td>把任天堂 Switch 上的《宝可梦 朱》静态重编译成带 Vulkan 渲染的原生 Windows 程序，不用模拟器就能玩。需要自己提供游戏转储和密钥。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/raulzrrs/swsh-recomp"><img src="images/swsh-recomp-og.png" width="160" alt="raulzrrs/swsh-recomp"></a></td><td><a href="https://github.com/raulzrrs/swsh-recomp"><b>swsh-recomp</b></a><br><sub>raulzrrs</sub></td><td>把 Switch 上的《宝可梦 剑/盾》游戏代码提前翻译成电脑能直接跑的程序，不用模拟器就能在 Windows 上玩。你得自己准备正版游戏文件。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RussoPhone/tomodachi-ltd-recomp"><b>tomodachi-ltd-recomp</b></a><br><sub>RussoPhone</sub></td><td>把任天堂 Switch 游戏《朋友收集：梦想生活》静态重编译成可在 PC 上原生运行的早期免费开源移植（需要自备 dump）。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/jaigner-hub/metroid-prime-4-recomp"><b>metroid-prime-4-recomp</b></a><br><sub>jaigner-hub</sub></td><td>把任天堂 Switch 游戏《密特罗德 Prime 4：超越》通过静态重编译做成能在 Windows 上原生运行的程序。需要自己的游戏转储。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/aoxzh/bayo3-recomp"><img src="https://opengraph.githubassets.com/1/aoxzh/bayo3-recomp" width="160" alt="aoxzh/bayo3-recomp"></a></td><td><a href="https://github.com/aoxzh/bayo3-recomp"><b>bayo3-recomp</b></a><br><sub>aoxzh</sub></td><td>把任天堂 Switch 上的《Bayonetta 3》通过静态重编译做成原生 Windows/Linux/Android 程序，用 Vulkan 渲染。需要自备转储。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/smm2recomp/smm2recomp"><b>smm2recomp</b></a><br><sub>smm2recomp</sub></td><td>用静态重编译把闭源的 Switch《超级马里奥制造2》做成能在电脑、Mac、Linux 等平台原生运行的程序；需要你自己提供游戏转储。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/valentderah/totk-pc-recomp"><img src="images/totk-pc-recomp-card.png" width="160" alt="valentderah/totk-pc-recomp"></a></td><td><a href="https://github.com/valentderah/totk-pc-recomp"><b>totk-pc-recomp</b></a><br><sub>valentderah</sub></td><td>把任天堂 Switch 上的《塞尔达传说：王国之泪》静态重编译成原生 Windows 程序，不用模拟器就能玩。需要自己提供游戏文件。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/linuxopt/mp4-recomp"><b>mp4-recomp</b></a><br><sub>linuxopt</sub></td><td>从零重写的任天堂Switch游戏《密特罗德 究极4：超越》的免费开源Linux原生版。用你自己的游戏dump就能玩，不用模拟器。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/peiikai/LASRecomp"><img src="https://opengraph.githubassets.com/1/peiikai/LASRecomp" width="160" alt="peiikai/LASRecomp"></a></td><td><a href="https://github.com/peiikai/LASRecomp"><b>LASRecomp</b></a><br><sub>peiikai</sub></td><td>把 2019 年任天堂 Switch 版《塞尔达传说：织梦岛》变成可以在 Windows、macOS 或 Linux 上原生运行的程序，用你自己的游戏转储。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+1)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/IamWilmar/xenoblade3-recomp"><img src="https://raw.githubusercontent.com/IamWilmar/xenoblade3-recomp/main/docs/icon.png" width="160" alt="IamWilmar/xenoblade3-recomp"></a></td><td><a href="https://github.com/IamWilmar/xenoblade3-recomp"><b>xenoblade3-recomp</b></a><br><sub>IamWilmar</sub></td><td>一个免费开源的闭源《异度神剑3》原生Android移植（针对特定掌机）。游戏自己的ARM64代码原生运行，SDK被重新实现。需要你自己提取的文件。</td><td>否</td><td><sub>项目 README</sub></td></tr>
</table>

</details>


### NES / FC

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/aldonunez/zelda1-disassembly"><img src="https://upload.wikimedia.org/wikipedia/en/4/41/Legend_of_zelda_cover_%28with_cartridge%29_gold.png" width="160" alt="aldonunez/zelda1-disassembly"></a></td><td><a href="https://github.com/aldonunez/zelda1-disassembly"><b>zelda1-disassembly</b></a><br><sub>aldonunez</sub></td><td>初代塞尔达传说（FC）完整反汇编</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/4/41/Legend_of_zelda_cover_%28with_cartridge%29_gold.png">维基百科（© 版权方）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/captainsouthbird/smb3"><b>smb3</b></a><br><sub>captainsouthbird</sub></td><td>《超级马里奥兄弟3》美版 NES PRG1 的逐字节一致 NESASM 反汇编，还原原始 6502 分 bank 布局。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/formae-group/ducktales-recompiled"><img src="https://opengraph.githubassets.com/1/formae-group/ducktales-recompiled" width="160" alt="formae-group/ducktales-recompiled"></a></td><td><a href="https://github.com/formae-group/ducktales-recompiled"><b>ducktales-recompiled</b></a><br><sub>formae-group</sub></td><td>把经典 NES 游戏《唐老鸭历险记》的原始二进制用 NESRecomp 翻译成原生 PC 程序的免费开源项目，不用模拟器就能玩。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
</table>

#### 资源提取与工具

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/SourMesen/Mesen2"><img src="https://opengraph.githubassets.com/1/SourMesen/Mesen2" width="160" alt="SourMesen/Mesen2"></a></td><td><a href="https://github.com/SourMesen/Mesen2"><b>Mesen2</b></a><br><sub>SourMesen</sub></td><td>带强大调试工具的多机种模拟器</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
</table>

### SFC / SNES

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/snesrev/zelda3"><img src="https://upload.wikimedia.org/wikipedia/en/2/21/The_Legend_of_Zelda_A_Link_to_the_Past_SNES_Game_Cover.jpg" width="160" alt="snesrev/zelda3"></a></td><td><a href="https://github.com/snesrev/zelda3"><b>zelda3</b></a><br><sub>snesrev</sub></td><td>用 C 重写的众神的三角力量，支持宽屏（ROM 自备）</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/2/21/The_Legend_of_Zelda_A_Link_to_the_Past_SNES_Game_Cover.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/snesrev/sm"><img src="https://upload.wikimedia.org/wikipedia/en/e/e4/Smetroidbox.jpg" width="160" alt="snesrev/sm"></a></td><td><a href="https://github.com/snesrev/sm"><b>sm</b></a><br><sub>snesrev</sub></td><td>用 C 重写的超级银河战士（ROM 自备）</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/e/e4/Smetroidbox.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/MaChInEgUn3/tg3000-decomp"><b>tg3000-decomp</b></a><br><sub>MaChInEgUn3</sub></td><td>对SNES赛车游戏《最高速3000》做带注释的反汇编，并把游戏逻辑重写成可读的C代码，逐个函数对照原版验证正确性。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Herringway/ebsrc"><b>ebsrc</b></a><br><sub>Herringway</sub></td><td>《地球冒险 / Mother 2》的进行中 65816 反汇编，目标是进一步做成 C 反编译。需要自备 ROM。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td>—</td><td><a href="https://github.com/rac08241988/MegaMan7-Recomp"><b>MegaMan7-Recomp</b></a><br><sub>rac08241988</sub></td><td>把闭源SNES游戏《洛克人7》通过静态重编译做成非官方原生PC版。需自备ROM。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/snesrev/smw"><img src="https://upload.wikimedia.org/wikipedia/en/3/32/Super_Mario_World_Coverart.png" width="160" alt="snesrev/smw"></a></td><td><a href="https://github.com/snesrev/smw"><b>smw</b></a><br><sub>snesrev</sub></td><td>用 C 重写的超级马里奥世界（ROM 自备）</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/3/32/Super_Mario_World_Coverart.png">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/MrJackSpade/SuperMetroidDecomp"><img src="images/supermetroid-decomp.png" width="160" alt="MrJackSpade/SuperMetroidDecomp"></a></td><td><a href="https://github.com/MrJackSpade/SuperMetroidDecomp"><b>SuperMetroidDecomp</b></a><br><sub>MrJackSpade</sub></td><td>把闭源的 SNES 游戏《超级银河战士》用 C# 重实现成源码移植，从你自己的 ROM 提取资源，支持现代 Windows 和 Android。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
</table>

### MD / Genesis

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/sonicretro/s1disasm"><img src="https://upload.wikimedia.org/wikipedia/en/b/ba/Sonic_the_Hedgehog_1_Genesis_box_art.jpg" width="160" alt="sonicretro/s1disasm"></a></td><td><a href="https://github.com/sonicretro/s1disasm"><b>s1disasm</b></a><br><sub>sonicretro</sub></td><td>刺猬索尼克（MD）完整反汇编</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/b/ba/Sonic_the_Hedgehog_1_Genesis_box_art.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/sonicretro/s2disasm"><img src="https://upload.wikimedia.org/wikipedia/en/0/0c/Sonic_2_US_Cover.jpg" width="160" alt="sonicretro/s2disasm"></a></td><td><a href="https://github.com/sonicretro/s2disasm"><b>s2disasm</b></a><br><sub>sonicretro</sub></td><td>索尼克 2（MD）完整反汇编</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/0/0c/Sonic_2_US_Cover.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/sonicretro/skdisasm"><img src="https://upload.wikimedia.org/wikipedia/en/d/d3/Sonic_%26_Knuckles_cover.jpg" width="160" alt="sonicretro/skdisasm"></a></td><td><a href="https://github.com/sonicretro/skdisasm"><b>skdisasm</b></a><br><sub>sonicretro</sub></td><td>索尼克 3 &amp; 纳克鲁斯完整反汇编</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/d/d3/Sonic_%26_Knuckles_cover.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/crabsmack/xmen2-pc"><b>xmen2-pc</b></a><br><sub>crabsmack</sub></td><td>把 1995 年 Genesis 游戏《X-Men 2: Clone Wars》从完整反编译重建成原生 PC 游戏，支持宽屏、高帧率和最多 4 人本地或在线合作。需要自己的 ROM。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/RSDKModding/RSDKv4-Decompilation"><img src="https://raw.githubusercontent.com/RSDKModding/RSDKv4-Decompilation/main/header.png?raw=true" width="160" alt="RSDKModding/RSDKv4-Decompilation"></a></td><td><a href="https://github.com/RSDKModding/RSDKv4-Decompilation"><b>RSDKv4-Decompilation</b></a><br><sub>RSDKModding</sub></td><td>索尼克 1、2（2013）引擎的反编译</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/RSDKModding/RSDKv5-Decompilation"><img src="https://raw.githubusercontent.com/RSDKModding/RSDKv5-Decompilation/master/header.png?raw=true" width="160" alt="RSDKModding/RSDKv5-Decompilation"></a></td><td><a href="https://github.com/RSDKModding/RSDKv5-Decompilation"><b>RSDKv5-Decompilation</b></a><br><sub>RSDKModding</sub></td><td>索尼克狂热的引擎反编译（读取你自己的数据文件）</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/YuutaTsubasa/ChaotixRecompiled"><b>ChaotixRecompiled</b></a><br><sub>YuutaTsubasa</sub></td><td>把 1995 年 Sega 32X 游戏《Knuckles&#x27; Chaotix》静态重编译成原生多平台程序（Windows/Linux/macOS/Android），支持真正宽屏。需要自己的 ROM。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RuiNelson/StreetsOfRageProject"><b>StreetsOfRageProject</b></a><br><sub>RuiNelson</sub></td><td>从零重写并重编译了世嘉Mega Drive经典游戏《怒之铁拳》（Streets of Rage），让你可以在现代电脑上用自己合法拥有的ROM玩和研究它。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

### 世嘉土星

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/yaz0r/Azel"><img src="https://github.com/user-attachments/assets/71f6a246-24cc-4d64-9673-53b9e4c3e4df" width="160" alt="yaz0r/Azel"></a></td><td><a href="https://github.com/yaz0r/Azel"><b>Azel</b></a><br><sub>yaz0r</sub></td><td>逆向并重新实现的铁甲飞龙 Saga</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/indieindie7/congo-decomp"><b>congo-decomp</b></a><br><sub>indieindie7</sub></td><td>对闭源的世嘉土星游戏《刚果：失落的津吉城》做的仅命名反编译，提供 Ghidra 函数名，不含任何游戏数据。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/TheShmupDev/terra-diver-recomp"><img src="images/terra-diver-recomp-og.png" width="160" alt="TheShmupDev/terra-diver-recomp"></a></td><td><a href="https://github.com/TheShmupDev/terra-diver-recomp"><b>terra-diver-recomp</b></a><br><sub>TheShmupDev</sub></td><td>把世嘉土星和街机版《苍穹红莲队》（Terra Diver）静态重编译成原生 PC 程序，用自己的盘就能在现代电脑上玩这款射击游戏。</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td>—</td><td><a href="https://github.com/mattkuhnQAAI/sfiii-native"><b>sfiii-native</b></a><br><sub>mattkuhnQAAI</sub></td><td>世嘉土星《Shining Force III》（情景 1–3）的实验性原生 PC 静态重编译移植，支持宽屏预览</td><td>否</td><td><sub>—</sub></td></tr>
</table>

### Game Boy

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/pret/pokered"><img src="https://upload.wikimedia.org/wikipedia/en/a/af/Pok%C3%A9mon_Red_and_Blue_cover_art.webp" width="160" alt="pret/pokered"></a></td><td><a href="https://github.com/pret/pokered"><b>pokered</b></a><br><sub>pret</sub></td><td>宝可梦红/蓝完整反汇编</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/a/af/Pok%C3%A9mon_Red_and_Blue_cover_art.webp">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/pret/pokecrystal"><img src="https://github.com/user-attachments/assets/c39cb860-bb9c-4204-9184-b2761ead0a74" width="160" alt="pret/pokecrystal"></a></td><td><a href="https://github.com/pret/pokecrystal"><b>pokecrystal</b></a><br><sub>pret</sub></td><td>宝可梦水晶完整反汇编</td><td>否</td><td><sub>维护者发布</sub></td></tr>
<tr><td><a href="https://github.com/zladx/LADX-Disassembly"><img src="https://raw.githubusercontent.com/zladx/LADX-Disassembly/main/docs/entities.png" width="160" alt="zladx/LADX-Disassembly"></a></td><td><a href="https://github.com/zladx/LADX-Disassembly"><b>LADX-Disassembly</b></a><br><sub>zladx</sub></td><td>塞尔达：织梦岛 DX 完整反汇编</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/pret/pokeyellow"><img src="https://upload.wikimedia.org/wikipedia/en/a/af/Pok%C3%A9mon_Red_and_Blue_cover_art.webp" width="160" alt="pret/pokeyellow"></a></td><td><a href="https://github.com/pret/pokeyellow"><b>pokeyellow</b></a><br><sub>pret</sub></td><td>宝可梦皮卡丘版完整反汇编</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/a/af/Pok%C3%A9mon_Red_and_Blue_cover_art.webp">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/pret/pokegold"><img src="https://upload.wikimedia.org/wikipedia/en/4/4c/Pok%C3%A9mon_box_art_-_Gold_Version.png" width="160" alt="pret/pokegold"></a></td><td><a href="https://github.com/pret/pokegold"><b>pokegold</b></a><br><sub>pret</sub></td><td>宝可梦金/银完整反汇编</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/4/4c/Pok%C3%A9mon_box_art_-_Gold_Version.png">维基百科（© 版权方）</a></sub></td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/bryanthaboi/gen1recomp"><img src="https://raw.githubusercontent.com/bryanthaboi/gen1recomp/refs/heads/dev/assets/logo/logo.png" width="160" alt="bryanthaboi/gen1recomp"></a></td><td><a href="https://github.com/bryanthaboi/gen1recomp"><b>gen1recomp</b></a><br><sub>bryanthaboi</sub></td><td>用 Lua 和 LÖVE2D 从零重写的原版宝可梦第一、二、三代游戏。</td><td>否</td><td><sub>项目 README</sub></td></tr>
</table>

### GBA

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/pret/pokeemerald"><img src="https://user-images.githubusercontent.com/35422415/226195894-bd8307ea-f6be-46cc-85ec-dd28b4f2d144.gif" width="160" alt="pret/pokeemerald"></a></td><td><a href="https://github.com/pret/pokeemerald"><b>pokeemerald</b></a><br><sub>pret</sub></td><td>宝可梦绿宝石的 C 源码，无数改版的起点</td><td>否</td><td><sub>维护者发布</sub></td></tr>
<tr><td><a href="https://github.com/pret/pokefirered"><img src="https://upload.wikimedia.org/wikipedia/en/a/a7/Pokemon_LeafGreen_box.jpg" width="160" alt="pret/pokefirered"></a></td><td><a href="https://github.com/pret/pokefirered"><b>pokefirered</b></a><br><sub>pret</sub></td><td>宝可梦火红/叶绿的 C 源码</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/a/a7/Pokemon_LeafGreen_box.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/pret/pokeruby"><img src="https://upload.wikimedia.org/wikipedia/en/b/be/PokemonRubySapphireBox.jpg" width="160" alt="pret/pokeruby"></a></td><td><a href="https://github.com/pret/pokeruby"><b>pokeruby</b></a><br><sub>pret</sub></td><td>宝可梦红宝石/蓝宝石的 C 源码</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/b/be/PokemonRubySapphireBox.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/zeldaret/tmc"><img src="https://upload.wikimedia.org/wikipedia/en/0/0a/TLOZ-_Minish_Cap_NA_Box_art.png" width="160" alt="zeldaret/tmc"></a></td><td><a href="https://github.com/zeldaret/tmc"><b>tmc</b></a><br><sub>zeldaret</sub></td><td>塞尔达：缩小帽，反编译为 C</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/0/0a/TLOZ-_Minish_Cap_NA_Box_art.png">维基百科（© 版权方）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/SAT-R/sa2"><b>sa2</b></a><br><sub>SAT-R</sub></td><td>《索尼克冲刺》1 与 2 的匹配反编译，并带有 SDL 等移植。需要自备 ROM。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/FireEmblemUniverse/fireemblem8u"><b>fireemblem8u</b></a><br><sub>FireEmblemUniverse</sub></td><td>《火焰纹章：圣魔之光石》（美版 GBA）的匹配反汇编。需要自备 ROM。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/jiangzhengwenjz/katam"><img src="https://upload.wikimedia.org/wikipedia/en/0/0b/Kirby_%26_the_Amazing_Mirror.jpg" width="160" alt="jiangzhengwenjz/katam"></a></td><td><a href="https://github.com/jiangzhengwenjz/katam"><b>katam</b></a><br><sub>jiangzhengwenjz</sub></td><td>星之卡比：镜之大迷宫，反编译为 C</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/0/0b/Kirby_%26_the_Amazing_Mirror.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/SAT-R/sa3"><img src="https://opengraph.githubassets.com/04a7ad56b46d58e3f1461ea3dd8693293ee4f6390b18767a4d84d13fdc417270/SAT-R/sa3" width="160" alt="SAT-R/sa3"></a></td><td><a href="https://github.com/SAT-R/sa3"><b>sa3</b></a><br><sub>SAT-R</sub></td><td>把 GBA 上的《索尼克冲刺 3》逆向成可编译的 C 代码，能逐字节还原出原版欧洲 ROM。</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/SlickAmogus/GTAAdvanceRecomp"><b>GTAAdvanceRecomp</b></a><br><sub>SlickAmogus</sub></td><td>用gbarecomp把闭源GBA游戏《侠盗猎车手Advance》静态重编译到PC，带现代控制。需要自备ROM和BIOS。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/pret/pmd-red"><img src="https://upload.wikimedia.org/wikipedia/en/d/d3/Pok%C3%A9mon_Mystery_Dungeon_Blue_and_Red_Rescue_Team_cover_arts.jpg" width="160" alt="pret/pmd-red"></a></td><td><a href="https://github.com/pret/pmd-red"><b>pmd-red</b></a><br><sub>pret</sub></td><td>宝可梦不可思议的迷宫 赤之救助队，反编译为 C</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/d/d3/Pok%C3%A9mon_Mystery_Dungeon_Blue_and_Red_Rescue_Team_cover_arts.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/dexedrne/txra-decomp"><img src="https://opengraph.githubassets.com/1/dexedrne/txra-decomp" width="160" alt="dexedrne/txra-decomp"></a></td><td><a href="https://github.com/dexedrne/txra-decomp"><b>txra-decomp</b></a><br><sub>dexedrne</sub></td><td>对 GBA 赛车游戏《东京极限赛 Advance》的完整匹配反编译，还附带原生 PC 重编译器。需要自己的 ROM。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/wishofalifetime/re2gba-decomp"><b>re2gba-decomp</b></a><br><sub>wishofalifetime</sub></td><td>把闭源的 GBA 版《生化危机 2》还原成能对上原版字节的源代码。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

#### 资源提取与工具

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/JRickey/gba-recomp"><img src="https://opengraph.githubassets.com/a6e352b31e5b7d48951e9ab98bc83c43c868913e9c4def1d606aabdf2959054b/JRickey/gba-recomp" width="160" alt="JRickey/gba-recomp"></a></td><td><a href="https://github.com/JRickey/gba-recomp"><b>gba-recomp</b></a><br><sub>JRickey</sub></td><td>把 Game Boy Advance 游戏卡带转成能在现代电脑上直接运行的原生程序的免费工具包。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
</table>

### 任天堂 64

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/N64Recomp/N64Recomp"><img src="https://opengraph.githubassets.com/1/N64Recomp/N64Recomp" width="160" alt="N64Recomp/N64Recomp"></a></td><td><a href="https://github.com/N64Recomp/N64Recomp"><b>N64Recomp</b></a><br><sub>N64Recomp</sub></td><td>把 N64 游戏直接重编译成原生代码</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/zeldaret/oot"><img src="https://github.com/user-attachments/assets/70b4a529-9a5e-4b9c-ac45-48f9f2183eed" width="160" alt="zeldaret/oot"></a></td><td><a href="https://github.com/zeldaret/oot"><b>oot</b></a><br><sub>zeldaret</sub></td><td>时之笛完整反编译为 C（不含 ROM）</td><td>否</td><td><sub>维护者发布</sub></td></tr>
<tr><td><a href="https://github.com/zeldaret/mm"><img src="https://user-images.githubusercontent.com/12245827/191111633-e72abfd3-b53c-4d13-82d1-44e6718f1fb0.png" width="160" alt="zeldaret/mm"></a></td><td><a href="https://github.com/zeldaret/mm"><b>mm</b></a><br><sub>zeldaret</sub></td><td>塞尔达：姆吉拉的假面，反编译为 C</td><td>否</td><td><sub>维护者发布</sub></td></tr>
<tr><td><a href="https://github.com/DinosaurPlanetRecomp/dino-recomp"><img src="images/dino-recomp-card.png" width="160" alt="DinosaurPlanetRecomp/dino-recomp"></a></td><td><a href="https://github.com/DinosaurPlanetRecomp/dino-recomp"><b>dino-recomp</b></a><br><sub>DinosaurPlanetRecomp</sub></td><td>把 N64 原型游戏 Dinosaur Planet 静态重编译成原生 PC 移植，带图形增强。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Kirby64Ret/kirby64"><b>kirby64</b></a><br><sub>Kirby64Ret</sub></td><td>《星之卡比64：水晶碎片》的进行中反编译。需要自备 ROM。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/fliperama86/cvlod_recomp"><b>cvlod_recomp</b></a><br><sub>fliperama86</sub></td><td>用 N64Recomp 把任天堂 64 上的《恶魔城：暗夜之光》变成可以在电脑上直接运行的原生程序。需要自己准备 ROM。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/bryantmh/rush2recompiled"><img src="images/rush2recompiled-card.png" width="160" alt="bryantmh/rush2recompiled"></a></td><td><a href="https://github.com/bryantmh/rush2recompiled"><b>rush2recompiled</b></a><br><sub>bryantmh</sub></td><td>把 N64 上的 Rush 2 赛车游戏静态重编译成原生 PC 版本，支持宽屏和高帧率。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/djsaunde/1080-decomp"><img src="images/1080-decomp-og.png" width="160" alt="djsaunde/1080-decomp"></a></td><td><a href="https://github.com/djsaunde/1080-decomp"><b>1080-decomp</b></a><br><sub>djsaunde</sub></td><td>对N64游戏《1080°滑雪》做完整的匹配反编译，用可读的C/C++源码重新生成和原版完全一致的ROM。</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/v-rally-decomp"><b>v-rally-decomp</b></a><br><sub>RetroReversing</sub></td><td>任天堂64游戏《V-Rally 99欧洲版》的匹配反编译项目，用AI辅助从ROM还原，并逐字节验证与原版一致。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/turok-decomp"><b>turok-decomp</b></a><br><sub>RetroReversing</sub></td><td>任天堂64游戏《恐龙猎人》（Turok: Dinosaur Hunter，欧洲版）的部分匹配反编译，用AI辅助从ROM还原。需要你自己拥有的ROM。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/alemigav/re2-64-decomp"><img src="https://opengraph.githubassets.com/1/alemigav/re2-64-decomp" width="160" alt="alemigav/re2-64-decomp"></a></td><td><a href="https://github.com/alemigav/re2-64-decomp"><b>re2-64-decomp</b></a><br><sub>alemigav</sub></td><td>用 AI 工具（REA + Ghidra）拆解任天堂64版《生化危机2》。有数千个反编译函数和验证套件，不含游戏ROM。</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/n64decomp/sm64"><img src="https://upload.wikimedia.org/wikipedia/en/e/e9/Super_Mario_64.png" width="160" alt="n64decomp/sm64"></a></td><td><a href="https://github.com/n64decomp/sm64"><b>sm64</b></a><br><sub>n64decomp</sub></td><td>可构建的超级马里奥 64 C 源码（不含 ROM）</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/e/e9/Super_Mario_64.png">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/HarbourMasters/Starship"><img src="https://upload.wikimedia.org/wikipedia/en/6/63/StarFox64_N64_Game_Box.jpg" width="160" alt="HarbourMasters/Starship"></a></td><td><a href="https://github.com/HarbourMasters/Starship"><b>Starship</b></a><br><sub>HarbourMasters</sub></td><td>在 PC 上原生运行星际火狐 64（ROM 自备）</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/6/63/StarFox64_N64_Game_Box.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/n64decomp/mk64"><img src="https://upload.wikimedia.org/wikipedia/en/a/a1/Mario_Kart_64.jpg" width="160" alt="n64decomp/mk64"></a></td><td><a href="https://github.com/n64decomp/mk64"><b>mk64</b></a><br><sub>n64decomp</sub></td><td>马里奥赛车 64，反编译为 C</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/a/a1/Mario_Kart_64.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/pmret/papermario"><img src="https://upload.wikimedia.org/wikipedia/en/6/61/Papermario.jpg" width="160" alt="pmret/papermario"></a></td><td><a href="https://github.com/pmret/papermario"><b>papermario</b></a><br><sub>pmret</sub></td><td>纸片马里奥（N64），反编译为 C</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/6/61/Papermario.jpg">维基百科（© 版权方）</a></sub></td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+8)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/n64decomp/perfect_dark"><img src="https://upload.wikimedia.org/wikipedia/en/3/32/Perfect_dark_box.jpg" width="160" alt="n64decomp/perfect_dark"></a></td><td><a href="https://github.com/n64decomp/perfect_dark"><b>perfect_dark</b></a><br><sub>n64decomp</sub></td><td>完美黑暗（N64），反编译为 C</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/3/32/Perfect_dark_box.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/RetroReversing/penny-racers-decomp"><img src="images/penny-racers-decomp-og.png" width="160" alt="RetroReversing/penny-racers-decomp"></a></td><td><a href="https://github.com/RetroReversing/penny-racers-decomp"><b>penny-racers-decomp</b></a><br><sub>RetroReversing</sub></td><td>任天堂 64 游戏《Penny Racers》的匹配反编译公开进度，AI 助手只保留能逐字节重建原版的 C 代码。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/twine-n64-decomp"><b>twine-n64-decomp</b></a><br><sub>RetroReversing</sub></td><td>把闭源的任天堂64游戏《007：择日再战》（TWINE）做匹配反编译，已经把几百个函数重写成和原版字节完全一样的C代码。需要自备ROM。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/n64decomp/banjo-kazooie"><b>banjo-kazooie</b></a><br><sub>n64decomp</sub></td><td>《班卓熊大冒险》的匹配反编译，可用 C 代码重建原版 N64 ROM。GitHub 镜像对应 GitLab 主仓。CC0-1.0。需要自备 ROM。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/sholdee/conker-decomp"><b>conker-decomp</b></a><br><sub>sholdee</sub></td><td>把闭源的任天堂 64 游戏《Conker&#x27;s Bad Fur Day》美国版逐字节匹配地反编译成可编译的源代码。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/asteroids-hyper-64-decomp"><b>Asteroids Hyper 64 decompilation</b></a></td><td>把任天堂64游戏《Asteroids Hyper 64》还原成能编译出一模一样机器码的C代码。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/rugrats-in-paris-n64-decomp"><b>Rugrats in Paris N64 decomp</b></a></td><td>正在进行的任天堂64平台游戏《Rugrats in Paris》反编译项目。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/micromachines64turbo-n64-decomp"><b>Micro Machines 64 Turbo decomp</b></a></td><td>任天堂64赛车游戏《Micro Machines 64 Turbo》的反编译项目。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

</details>


#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/Zelda64Recomp/Zelda64Recomp"><img src="https://raw.githubusercontent.com/Zelda64Recomp/Zelda64Recomp/dev/docs/deck_gyro_1.jpg" width="160" alt="Zelda64Recomp/Zelda64Recomp"></a></td><td><a href="https://github.com/Zelda64Recomp/Zelda64Recomp"><b>Zelda64Recomp</b></a><br><sub>Zelda64Recomp</sub></td><td>重编译到 PC 的姆吉拉的假面，支持现代操作（ROM 自备）</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/2ship2harkinian/2ship2harkinian"><img src="https://upload.wikimedia.org/wikipedia/en/6/60/The_Legend_of_Zelda_-_Majora%27s_Mask_Box_Art.jpg" width="160" alt="2ship2harkinian/2ship2harkinian"></a></td><td><a href="https://github.com/2ship2harkinian/2ship2harkinian"><b>2ship2harkinian</b></a><br><sub>2ship2harkinian</sub></td><td>在 PC 上原生运行塞尔达：姆吉拉的假面（ROM 自备）</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/6/60/The_Legend_of_Zelda_-_Majora%27s_Mask_Box_Art.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/TK22-26/JetForceGemini-Recomp"><img src="images/jfg-recomp-og.png" width="160" alt="TK22-26/JetForceGemini-Recomp"></a></td><td><a href="https://github.com/TK22-26/JetForceGemini-Recomp"><b>JetForceGemini-Recomp</b></a><br><sub>TK22-26</sub></td><td>把 1999 年的 N64 游戏《双子星英雄》的代码转成能在 Windows 上原生运行的程序。需要自己的 ROM。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/RetroPulse03/WinBackRecomp"><img src="https://opengraph.githubassets.com/1/RetroPulse03/WinBackRecomp" width="160" alt="RetroPulse03/WinBackRecomp"></a></td><td><a href="https://github.com/RetroPulse03/WinBackRecomp"><b>WinBackRecomp</b></a><br><sub>RetroPulse03</sub></td><td>N64游戏《WinBack：秘密行动》的原生PC移植版，通过静态重编译实现。不含ROM。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Dimi42FR/OcaDim"><b>OcaDim</b></a><br><sub>Dimi42FR</sub></td><td>把《塞尔达传说：时之笛》做成能在电脑上原生跑的免费开源项目，还加了 AMD 插帧和更高帧率优化。自己用正版游戏文件编译。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/HarbourMasters/Shipwright"><img src="https://upload.wikimedia.org/wikipedia/en/5/57/The_Legend_of_Zelda_Ocarina_of_Time.jpg" width="160" alt="HarbourMasters/Shipwright"></a></td><td><a href="https://github.com/HarbourMasters/Shipwright"><b>Shipwright</b></a><br><sub>HarbourMasters</sub></td><td>在 PC 上原生运行塞尔达：时之笛（ROM 自备）</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/5/57/The_Legend_of_Zelda_Ocarina_of_Time.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/HarvestMoon64Recomp/HarvestMoon64Recomp"><img src="https://opengraph.githubassets.com/86e2d9b8d8fe1518620b6dcb9ff3fdd3de17ad0557d3ff9640c41e53be2b8f25/HarvestMoon64Recomp/HarvestMoon64Recomp" width="160" alt="HarvestMoon64Recomp/HarvestMoon64Recomp"></a></td><td><a href="https://github.com/HarvestMoon64Recomp/HarvestMoon64Recomp"><b>HarvestMoon64Recomp</b></a><br><sub>HarvestMoon64Recomp</sub></td><td>用现代电脑玩《牧场物语64》：把原版 N64 游戏静态重编译成原生程序，画质更好，还能装模组。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
</table>

#### 资源提取与工具

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/ethteck/splat">预览暂不可用 · 查看原项目</a></td><td><a href="https://github.com/ethteck/splat"><b>splat</b></a><br><sub>ethteck</sub></td><td>把 N64、PS1 二进制切分成可反编译的工程</td><td>否</td><td><sub><a href="https://github.com/ethteck/splat">仓库卡片</a></sub></td></tr>
<tr><td><a href="https://github.com/NEstelami/ZAPD"><img src="https://raw.githubusercontent.com/NEstelami/ZAPD/master/docs/zapd_warning_example.png?raw=true" width="160" alt="NEstelami/ZAPD"></a></td><td><a href="https://github.com/NEstelami/ZAPD"><b>ZAPD</b></a><br><sub>NEstelami</sub></td><td>把 Zelda 64 的资源转成可编辑的源文件</td><td>否</td><td><sub>项目 README</sub></td></tr>
</table>

### GameCube

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/doldecomp/melee"><img src="https://upload.wikimedia.org/wikipedia/en/7/75/Super_Smash_Bros_Melee_box_art.png" width="160" alt="doldecomp/melee"></a></td><td><a href="https://github.com/doldecomp/melee"><b>melee</b></a><br><sub>doldecomp</sub></td><td>任天堂明星大乱斗 DX，反编译为 C</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/7/75/Super_Smash_Bros_Melee_box_art.png">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/zeldaret/tp"><img src="https://upload.wikimedia.org/wikipedia/en/0/0e/The_Legend_of_Zelda_Twilight_Princess_Game_Cover.jpg" width="160" alt="zeldaret/tp"></a></td><td><a href="https://github.com/zeldaret/tp"><b>tp</b></a><br><sub>zeldaret</sub></td><td>塞尔达：黄昏公主，反编译为 C++</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/0/0e/The_Legend_of_Zelda_Twilight_Princess_Game_Cover.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/zeldaret/tww"><img src="https://upload.wikimedia.org/wikipedia/en/7/79/The_Legend_of_Zelda_The_Wind_Waker.jpg" width="160" alt="zeldaret/tww"></a></td><td><a href="https://github.com/zeldaret/tww"><b>tww</b></a><br><sub>zeldaret</sub></td><td>塞尔达：风之杖，反编译为 C</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/7/79/The_Legend_of_Zelda_The_Wind_Waker.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/projectPiki/pikmin2"><img src="https://upload.wikimedia.org/wikipedia/en/3/38/Pikmin_2_Case.jpg" width="160" alt="projectPiki/pikmin2"></a></td><td><a href="https://github.com/projectPiki/pikmin2"><b>pikmin2</b></a><br><sub>projectPiki</sub></td><td>皮克敏 2，反编译为 C++</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/3/38/Pikmin_2_Case.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/doldecomp/sms"><img src="https://upload.wikimedia.org/wikipedia/en/0/05/Super_Mario_Sunshine_Box_Art.png" width="160" alt="doldecomp/sms"></a></td><td><a href="https://github.com/doldecomp/sms"><b>sms</b></a><br><sub>doldecomp</sub></td><td>超级马里奥阳光，反编译为 C++</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/0/05/Super_Mario_Sunshine_Box_Art.png">维基百科（© 版权方）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/projectPiki/pikmin"><b>pikmin</b></a><br><sub>projectPiki</sub></td><td>GameCube 原版《皮克敏》的匹配反编译。CC0-1.0。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/doldecomp/ttyd"><b>ttyd</b></a><br><sub>doldecomp</sub></td><td>《纸片马里奥：千年之门》（日版 G8MJ01）的进行中匹配反编译。MIT。需要自备光盘。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/dev-camo/shadow-decomp"><img src="images/shadow-decomp.png" width="160" alt="dev-camo/shadow-decomp"></a></td><td><a href="https://github.com/dev-camo/shadow-decomp"><b>shadow-decomp</b></a><br><sub>dev-camo</sub></td><td>对闭源的 GameCube 游戏《刺猬夏特》进行的匹配反编译进行中项目。需要自己的游戏副本。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/karamzov123/fzero-gx-decomp"><b>fzero-gx-decomp</b></a><br><sub>karamzov123</sub></td><td>GameCube 赛车《F-Zero GX》（美版）的匹配反编译，能逐字节还原原版二进制</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/octavioCuatrochio/nfsu2-gcpc"><img src="https://opengraph.githubassets.com/1/octavioCuatrochio/nfsu2-gcpc" width="160" alt="octavioCuatrochio/nfsu2-gcpc"></a></td><td><a href="https://github.com/octavioCuatrochio/nfsu2-gcpc"><b>nfsu2-gcpc</b></a><br><sub>octavioCuatrochio</sub></td><td>对《极品飞车：地下狂飙2》进行函数级重写，行为与原版 PC 游戏一致，借助 GameCube 版的调试符号获得原始名称和类型。通过代理 DLL 在原版游戏内运行。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td>—</td><td><a href="https://github.com/Trick230/DualizeRecomp"><b>DualizeRecomp</b></a><br><sub>Trick230</sub></td><td>把 Wii 游戏《NiGHTS: Journey of Dreams》静态重编译成原生 PC 程序</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Producdevity/sms-linux-arm-port"><b>sms-linux-arm-port</b></a><br><sub>Producdevity</sub></td><td>用公开的反编译成果，在 Linux ARM 掌机（比如跑 PortMaster 的设备）上原生玩 GameCube 的《超级马里奥阳光》，需要自己提供光盘镜像。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/Hero88go/melee-unlocked"><img src="images/melee-unlocked-card.png" width="160" alt="Hero88go/melee-unlocked"></a></td><td><a href="https://github.com/Hero88go/melee-unlocked"><b>melee-unlocked</b></a><br><sub>Hero88go</sub></td><td>把 Super Smash Bros. Melee 的反编译源码编译成原生 Windows 版本，解锁帧率并支持 Slippi 联机。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Odrannnn/MetroidPrime2Port"><b>MetroidPrime2Port</b></a><br><sub>Odrannnn</sub></td><td>从零基于反编译重建的《银河战士Prime 2：回声》原生多平台移植（原闭源GameCube游戏），无需模拟器即可在PC、Linux、安卓等设备上玩。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Odrannnn/MetroidPrimePort"><b>MetroidPrimePort</b></a><br><sub>Odrannnn</sub></td><td>基于匹配反编译重建的《银河战士Prime》原生多平台移植（原闭源GameCube游戏），无需模拟器，还能导入重制版模型。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

#### 资源提取与工具

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/encounter/objdiff"><img src="https://raw.githubusercontent.com/encounter/objdiff/main/assets/screen-symbols.png" width="160" alt="encounter/objdiff"></a></td><td><a href="https://github.com/encounter/objdiff"><b>objdiff</b></a><br><sub>encounter</sub></td><td>一眼看出你的反编译函数还差在哪</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/encounter/decomp-toolkit"><img src="https://opengraph.githubassets.com/1/encounter/decomp-toolkit" width="160" alt="encounter/decomp-toolkit"></a></td><td><a href="https://github.com/encounter/decomp-toolkit"><b>decomp-toolkit</b></a><br><sub>encounter</sub></td><td>众多 GameCube、Wii 反编译项目背后的工具链</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
</table>

### Wii

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/zeldaret/ss"><img src="https://upload.wikimedia.org/wikipedia/en/9/99/Legend_of_Zelda_Skyward_Sword_boxart.png" width="160" alt="zeldaret/ss"></a></td><td><a href="https://github.com/zeldaret/ss"><b>ss</b></a><br><sub>zeldaret</sub></td><td>塞尔达：天空之剑，反编译为 C</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/9/99/Legend_of_Zelda_Skyward_Sword_boxart.png">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/DarkRTA/rb3"><img src="https://upload.wikimedia.org/wikipedia/en/3/3b/Rock_Band_3_Game_Cover.jpg" width="160" alt="DarkRTA/rb3"></a></td><td><a href="https://github.com/DarkRTA/rb3"><b>rb3</b></a><br><sub>DarkRTA</sub></td><td>摇滚乐队 3（Wii），反编译为 C++</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/3/3b/Rock_Band_3_Game_Cover.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/VoltTMC/SonicColorsRecomp"><b>SonicColorsRecomp</b></a><br><sub>VoltTMC</sub></td><td>用静态重编译把闭源的 Wii 游戏《索尼克色彩》做成能在 PC 上原生运行的程序。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/Cenzo239/radiant-dawn-decomp"><img src="https://opengraph.githubassets.com/1/Cenzo239/radiant-dawn-decomp" width="160" alt="Cenzo239/radiant-dawn-decomp"></a></td><td><a href="https://github.com/Cenzo239/radiant-dawn-decomp"><b>radiant-dawn-decomp</b></a><br><sub>Cenzo239</sub></td><td>对闭源 Wii 游戏《火焰之纹章：晓之女神》进行的匹配反编译项目，目标是从零售 ROM 逐字节还原原始源代码。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/frootloops-1/SlopSportsResort"><b>SlopSportsResort</b></a><br><sub>frootloops-1</sub></td><td>用 AI 辅助对闭源的《Wii 运动 度假胜地》进行反编译，试图还原它的代码。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/lemiur/shsm-decomp"><img src="https://opengraph.githubassets.com/1/lemiur/shsm-decomp" width="160" alt="lemiur/shsm-decomp"></a></td><td><a href="https://github.com/lemiur/shsm-decomp"><b>shsm-decomp</b></a><br><sub>lemiur</sub></td><td>从零开始对 Wii 恐怖游戏《寂静岭：破碎记忆》做匹配反编译，让原版编译器编出完全一样的代码。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/persecom/fe10-decomp"><b>fe10-decomp</b></a><br><sub>persecom</sub></td><td>把闭源的 Wii 游戏《火焰纹章：晓之女神》还原成能对上原版字节的源代码，需要自己提供游戏 dump。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/snailspeed3/mkw"><b>mkw</b></a><br><sub>snailspeed3</sub></td><td>《马里奥赛车Wii》（PAL RMCP01）的进行中匹配反编译。原仓库为 riidefi/mkw。CC0-1.0。需要自备光盘。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td>—</td><td><a href="https://github.com/RivierGrullon/kirby-epic-yarn-recomp"><b>kirby-epic-yarn-recomp</b></a><br><sub>RivierGrullon</sub></td><td>把Wii游戏《毛线卡比》静态重编译成原生Linux程序的原型，使用Vulkan。自备光盘镜像。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/arelkair/wiiparty-recomp"><img src="images/wiiparty-og.png" width="160" alt="arelkair/wiiparty-recomp"></a></td><td><a href="https://github.com/arelkair/wiiparty-recomp"><b>wiiparty-recomp</b></a><br><sub>arelkair</sub></td><td>把闭源的 Wii Party 游戏通过提前翻译代码，做成原生电脑程序，用自己的光盘就能在高分辨率下玩桌游和小游戏。</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/darkuni/resident-evil-darkside-chronicles-recomp"><b>resident-evil-darkside-chronicles-recomp</b></a><br><sub>darkuni</sub></td><td>把闭源Wii游戏《生化危机：黑暗编年史》通过静态重编译做成原生Windows和Linux版。目前可玩，需自备光盘镜像。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/josiahg2502-glitch/BrawlRecompiled"><b>BrawlRecompiled</b></a><br><sub>josiahg2502-glitch</sub></td><td>把 2008 年 Wii 游戏《大乱斗 特别版》（Super Smash Bros. Brawl）的 PowerPC 代码静态重编译成原生 PC 程序，支持 4K、高帧率和模组。需要自己的光盘。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

### NDS

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/pret/pokeheartgold"><img src="https://upload.wikimedia.org/wikipedia/en/c/cb/PokemonHGSSBox.jpg" width="160" alt="pret/pokeheartgold"></a></td><td><a href="https://github.com/pret/pokeheartgold"><b>pokeheartgold</b></a><br><sub>pret</sub></td><td>宝可梦心金/魂银，反编译为 C</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/c/cb/PokemonHGSSBox.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/pret/pokeplatinum"><img src="https://github.com/user-attachments/assets/157f7c15-4684-48e9-aacb-eefefbcffcec" width="160" alt="pret/pokeplatinum"></a></td><td><a href="https://github.com/pret/pokeplatinum"><b>pokeplatinum</b></a><br><sub>pret</sub></td><td>宝可梦白金的 C 源码</td><td>否</td><td><sub>维护者发布</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/pret/pokediamond"><b>pokediamond</b></a><br><sub>pret</sub></td><td>《宝可梦 钻石／珍珠》（美版）的进行中匹配反编译。需要自备 ROM。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/tangosdev/sm64ds-decomp"><img src="images/sm64ds-decomp-card.png" width="160" alt="tangosdev/sm64ds-decomp"></a></td><td><a href="https://github.com/tangosdev/sm64ds-decomp"><b>sm64ds-decomp</b></a><br><sub>tangosdev</sub></td><td>从零开始、逐字节匹配的《超级马力欧64 DS》反编译项目，把原版 DS 游戏还原成可读的 C/C++ 源码。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/zeldaret/ph"><img src="https://upload.wikimedia.org/wikipedia/en/5/5e/The_Legend_of_Zelda_Phantom_Hourglass_Game_Cover.jpg" width="160" alt="zeldaret/ph"></a></td><td><a href="https://github.com/zeldaret/ph"><b>ph</b></a><br><sub>zeldaret</sub></td><td>塞尔达：幻影沙漏，反编译为 C</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/5/5e/The_Legend_of_Zelda_Phantom_Hourglass_Game_Cover.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/zeldaret/st"><b>st</b></a><br><sub>zeldaret</sub></td><td>任天堂 DS《塞尔达传说：大地汽笛》的进行中反编译。CC0-1.0。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/DQIX/dqix-decomp"><img src="images/dqix-decomp-og.png" width="160" alt="DQIX/dqix-decomp"></a></td><td><a href="https://github.com/DQIX/dqix-decomp"><b>dqix-decomp</b></a><br><sub>DQIX</sub></td><td>把任天堂 DS 游戏《勇者斗恶龙 IX》的机器码逆向成 C++，目标是逐字节还原出原来的 ROM。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/fuddlesworth/pokebw2"><b>pokebw2</b></a><br><sub>fuddlesworth</sub></td><td>反编译闭源的任天堂 DS 游戏《宝可梦 黑2 / 白2》，恢复源码以便更好理解和保存。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/nextcode4u/jEnesisDS-Decomp-REA"><b>jEnesisDS-Decomp-REA</b></a><br><sub>nextcode4u</sub></td><td>一个免费开源的闭源jEnesisDS 0.7.4（任天堂DS上的世嘉Genesis模拟器）静态反编译项目，使用REA和Ghidra完成，并包含逐字节匹配的ROM重建。</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/pret/pmd-sky"><b>pmd-sky</b></a><br><sub>pret</sub></td><td>《宝可梦不可思议迷宫：空之探险队》的进行中反汇编。需要自备 ROM。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Pokemon-PC/pokeblack2-pc"><b>pokeblack2-pc</b></a></td><td>把闭源的 DS 游戏《宝可梦 黑2》的反编译结果静态重编译成原生 PC 版本。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/jwfeniello/Warioware-D.I.Y.-decomp"><b>Warioware-D.I.Y.-decomp</b></a><br><sub>jwfeniello</sub></td><td>任天堂 DS 游戏《瓦里奥制造：自己做》的早期匹配反编译，从美版 ROM 重建源码。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/tangosdev/sm64ds-pc-port"><img src="https://opengraph.githubassets.com/1/tangosdev/sm64ds-pc-port" width="160" alt="tangosdev/sm64ds-pc-port"></a></td><td><a href="https://github.com/tangosdev/sm64ds-pc-port"><b>sm64ds-pc-port</b></a><br><sub>tangosdev</sub></td><td>一个免费开源的《超级马里奥64 DS》原生Windows移植，基于匹配反编译构建。需要你自己的欧版ROM。</td><td>否</td><td><sub>项目 README</sub></td></tr>
</table>

### 3DS

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td>—</td><td><a href="https://github.com/zeldaret/oot3d"><b>oot3d</b></a><br><sub>zeldaret</sub></td><td>《塞尔达传说：时之笛 3D》（美版）的进行中反编译。CC0-1.0。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Tsukimi-Labs/Solstice"><b>Solstice</b></a><br><sub>Tsukimi-Labs</sub></td><td>对闭源3DS游戏《宝可梦 究极之日/究极之月》进行匹配反编译。提供C++源码，用原版armcc编译器可还原成游戏字节。不含游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td>—</td><td><a href="https://github.com/spacestate1/albw-native"><b>albw-native</b></a><br><sub>spacestate1</sub></td><td>把任天堂 3DS 游戏《塞尔达传说：众神的三角力量2》通过反编译源码变成能在 Linux、Windows 和 Android 上直接运行的程序。需要自己的解密游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Okxmir/chibi-robo-zip-lash-recompiled"><b>chibi-robo-zip-lash-recompiled</b></a><br><sub>Okxmir</sub></td><td>把 3DS 游戏《奇比机器人！拉链鞭》在 Windows 或 Linux 上原生运行，需要自己提供卡带镜像；代码事先翻译成了原生程序。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/Okxmir/super-mario-3d-land-recompiled"><img src="images/Okxmir-super-mario-3d-land-recompiled-og.png" width="160" alt="Okxmir/super-mario-3d-land-recompiled"></a></td><td><a href="https://github.com/Okxmir/super-mario-3d-land-recompiled"><b>super-mario-3d-land-recompiled</b></a><br><sub>Okxmir</sub></td><td>把 3DS 上的《超级马里奥3D乐园》游戏代码翻译成 Windows 和 Linux 能直接运行的程序，用自己的 ROM 就能在电脑上玩，不用模拟器。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
</table>

#### 资源提取与工具

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/3DSGuy/Project_CTR"><img src="https://opengraph.githubassets.com/1/3DSGuy/Project_CTR" width="160" alt="3DSGuy/Project_CTR"></a></td><td><a href="https://github.com/3DSGuy/Project_CTR"><b>Project_CTR</b></a><br><sub>3DSGuy</sub></td><td>构建和查看 3DS 文件格式（ctrtool / makerom）</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
</table>

### PS1

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/Xeeynamo/sotn-decomp"><img src="https://github.com/user-attachments/assets/fff7ddb2-736f-4e7d-b0ee-3c1151649773" width="160" alt="Xeeynamo/sotn-decomp"></a></td><td><a href="https://github.com/Xeeynamo/sotn-decomp"><b>sotn-decomp</b></a><br><sub>Xeeynamo</sub></td><td>恶魔城：月下夜想曲，反编译为 C</td><td>否</td><td><sub>维护者发布</sub></td></tr>
<tr><td><a href="https://github.com/SlickAmogus/silent-hill-decomp"><img src="images/silent-hill-decomp-card.png" width="160" alt="SlickAmogus/silent-hill-decomp"></a></td><td><a href="https://github.com/SlickAmogus/silent-hill-decomp"><b>silent-hill-decomp</b></a><br><sub>SlickAmogus</sub></td><td>基于对原版《寂静岭1》PS1 版本的反编译，做成了可以在多平台玩的开源移植版。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/Legend-of-Dragoon-Modding/Severed-Chains"><img src="https://opengraph.githubassets.com/10bd7d8cef87660d7a82830694e937426745d56724ce5b1fe0ed98ad756d1dd2/Legend-of-Dragoon-Modding/Severed-Chains" width="160" alt="Legend-of-Dragoon-Modding/Severed-Chains"></a></td><td><a href="https://github.com/Legend-of-Dragoon-Modding/Severed-Chains"><b>Severed-Chains</b></a><br><sub>Legend-of-Dragoon-Modding</sub></td><td>经典 PS1 角色扮演游戏《龙骑士传说》被完整反编译成可读的 Java，可以在电脑上原生运行，还修了原版的 bug 并支持模组</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/Tokatta007/OpenTM2"><img src="https://opengraph.githubassets.com/1/Tokatta007/OpenTM2" width="160" alt="Tokatta007/OpenTM2"></a></td><td><a href="https://github.com/Tokatta007/OpenTM2"><b>OpenTM2</b></a><br><sub>Tokatta007</sub></td><td>把 1996 年的 PlayStation 游戏《Twisted Metal 2》重编译成能在 Windows 上原生运行的免费 PC 版。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/TekRantGaming/muppet-racemania-recompiled"><b>muppet-racemania-recompiled</b></a><br><sub>TekRantGaming</sub></td><td>把闭源的《布偶赛车》（PlayStation）通过静态重编译做成了 PC 原生版。支持 16:9 和 60 帧。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/raulcorreia7/bof3-decomp"><img src="images/bof3-decomp.png" width="160" alt="raulcorreia7/bof3-decomp"></a></td><td><a href="https://github.com/raulcorreia7/bof3-decomp"><b>bof3-decomp</b></a><br><sub>raulcorreia7</sub></td><td>对闭源的 PlayStation 游戏《龙战士 III》（美版）进行的匹配反编译。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/cdlewis/snowboardkidsplus-decomp">预览暂不可用 · 查看原项目</a></td><td><a href="https://github.com/cdlewis/snowboardkidsplus-decomp"><b>snowboardkidsplus-decomp</b></a><br><sub>cdlewis</sub></td><td>对闭源的 PlayStation 游戏《滑雪板小子 Plus》进行的匹配反编译。</td><td>否</td><td><sub><a href="https://github.com/cdlewis/snowboardkidsplus-decomp">仓库卡片</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/TheSaltsmith69/chronocross_decomp"><b>chronocross_decomp</b></a><br><sub>TheSaltsmith69</sub></td><td>正在进行的、对闭源PS1游戏《时空之轮》（美版）做字节级匹配反编译。目前主程序已经能重建成完全一样的文件。需要自备光盘。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/shdecompilations/silent-hill-decomp"><img src="https://upload.wikimedia.org/wikipedia/en/9/96/Silent_Hill_video_game_cover.png" width="160" alt="shdecompilations/silent-hill-decomp"></a></td><td><a href="https://github.com/shdecompilations/silent-hill-decomp"><b>silent-hill-decomp</b></a><br><sub>shdecompilations</sub></td><td>寂静岭（PS1）反编译进行中</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/9/96/Silent_Hill_video_game_cover.png">维基百科（© 版权方）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/jamescoward/ff8-decomp"><b>ff8-decomp</b></a><br><sub>jamescoward</sub></td><td>从零重写经典 PS1 游戏《最终幻想 VIII》代码的开源项目，正在进行反编译，方便重建和研究。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/gage-marshall/psx-bios-decomp"><b>psx-bios-decomp</b></a><br><sub>gage-marshall</sub></td><td>把所有版本的原版 PlayStation BIOS 从零反编译并重写，编译出来的代码和原版二进制逐字节完全一致。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td>—</td><td><a href="https://github.com/AndrewAltimit/legend-of-legaia-re"><b>legend-of-legaia-re</b></a><br><sub>AndrewAltimit</sub></td><td>用 Rust 从零重写 1999 年闭源 PS1 游戏《雷盖亚传说》（Legend of Legaia），基于 Ghidra 逆向出的格式和逻辑文档。需要自备光盘镜像。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/sal063/AC3-decomp"><img src="https://opengraph.githubassets.com/1/sal063/AC3-decomp" width="160" alt="sal063/AC3-decomp"></a></td><td><a href="https://github.com/sal063/AC3-decomp"><b>AC3-decomp</b></a><br><sub>sal063</sub></td><td>用 C++ 和 Vulkan 从零重写的《皇牌空战 3：电圈》原生 Windows 版，可以更高分辨率玩原版光盘。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/carlhako/puchicarat-recomp"><b>puchicarat-recomp</b></a><br><sub>carlhako</sub></td><td>把闭源PSX益智游戏《Puchi Carat》通过静态重编译做成原生Linux版。包含MIPS转C重编译器和PSX硬件运行时。不含游戏数据。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

### PS2

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/ran-j/PS2Recomp"><img src="https://opengraph.githubassets.com/1/ran-j/PS2Recomp" width="160" alt="ran-j/PS2Recomp"></a></td><td><a href="https://github.com/ran-j/PS2Recomp"><b>PS2Recomp</b></a><br><sub>ran-j</sub></td><td>把 PS2 游戏重编译成原生 PC 程序</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/Destinity13/TimeSplitters-2-Native-Linux-Recomp"><img src="images/ts2-ps2-recomp-og.png" width="160" alt="Destinity13/TimeSplitters-2-Native-Linux-Recomp"></a></td><td><a href="https://github.com/Destinity13/TimeSplitters-2-Native-Linux-Recomp"><b>TimeSplitters-2-Native-Linux-Recomp</b></a><br><sub>Destinity13</sub></td><td>把原版 PlayStation 2《时空分裂者2》变成能在 Linux 和 Steam Deck 上以 60 帧、真正宽屏运行的原生游戏，用你自己的光盘。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/batinium/gta-stories-recompiled"><img src="https://raw.githubusercontent.com/batinium/gta-stories-recompiled/main/docs/media/hero_portland_sunset.jpg" width="160" alt="batinium/gta-stories-recompiled"></a></td><td><a href="https://github.com/batinium/gta-stories-recompiled"><b>gta-stories-recompiled</b></a><br><sub>batinium</sub></td><td>把闭源的PS2游戏《GTA自由城故事》和《罪恶都市故事》静态重编译到PC和安卓，并把两个城市连成一个世界，还带模组加载器。需要自备光盘。</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Yaz-Myst/ZOE-Recompiled"><b>ZOE-Recompiled</b></a><br><sub>Yaz-Myst</sub></td><td>把闭源的《终极地带》（PS2）通过静态重编译做成了能在 Windows 上原生跑的版本。需要自己带原版光盘。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/TheRealestNwah/sotc-decomp"><img src="images/sotc-decomp-card.png" width="160" alt="TheRealestNwah/sotc-decomp"></a></td><td><a href="https://github.com/TheRealestNwah/sotc-decomp"><b>sotc-decomp</b></a><br><sub>TheRealestNwah</sub></td><td>《旺达与巨像》（PS2）的匹配反编译项目，目标是还原原版游戏代码，最终做成原生 PC 移植。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/C-GBL/P3FES-Decompilation">预览暂不可用 · 查看原项目</a></td><td><a href="https://github.com/C-GBL/P3FES-Decompilation"><b>P3FES-Decompilation</b></a><br><sub>C-GBL</sub></td><td>把闭源的《女神异闻录3 FES》（PS2）通过静态重编译成 C++，做成能在 Windows 上原生运行的版本。需要自己带游戏。</td><td>否</td><td><sub><a href="https://github.com/C-GBL/P3FES-Decompilation">项目 README</a></sub></td></tr>
<tr><td><a href="https://github.com/TekRantGaming/cartoon-network-racing-recompiled"><img src="https://raw.githubusercontent.com/TekRantGaming/cartoon-network-racing-recompiled/main/docs/images/header.jpg" width="160" alt="TekRantGaming/cartoon-network-racing-recompiled"></a></td><td><a href="https://github.com/TekRantGaming/cartoon-network-racing-recompiled"><b>cartoon-network-racing-recompiled</b></a><br><sub>TekRantGaming</sub></td><td>把闭源的《卡通频道赛车》（PS2）通过静态重编译做成了 PC 原生版。支持宽屏和高帧率。需要自己带光盘。</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/WeAreTommyBruh/Legaia2-Decomp"><img src="https://raw.githubusercontent.com/WeAreTommyBruh/Legaia2-Decomp/main/logo.png" width="160" alt="WeAreTommyBruh/Legaia2-Decomp"></a></td><td><a href="https://github.com/WeAreTommyBruh/Legaia2-Decomp"><b>Legaia2-Decomp</b></a><br><sub>WeAreTommyBruh</sub></td><td>把闭源的 PlayStation 2 游戏《Legaia 2: Duel Saga》反编译成可读的 C 代码，目标是字节级一致地重建原版可执行文件。</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Voicedrew11/sta-decomp"><b>sta-decomp</b></a></td><td>FromSoftware 闭源 PS2 游戏《暗塔深渊》的匹配反编译项目。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/andrewnakas/thug-decomp"><b>thug-decomp</b></a><br><sub>andrewnakas</sub></td><td>PlayStation 2游戏《托尼·霍克地下世界》的匹配反编译。把原始C++源码逐函数还原，编译后和零售版光盘字节完全一致。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/zanettevini/ProtectorOfEarth-Recomp"><img src="images/protector-title.png" width="160" alt="zanettevini/ProtectorOfEarth-Recomp"></a></td><td><a href="https://github.com/zanettevini/ProtectorOfEarth-Recomp"><b>ProtectorOfEarth-Recomp</b></a><br><sub>zanettevini</sub></td><td>用静态重编译把闭源的 PS2 游戏《Ben 10：地球保卫者》做成能在 PC 上原生运行的程序。</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/KushagraSingh78/MotorStormAEPS2Recomp"><b>MotorStormAEPS2Recomp</b></a><br><sub>KushagraSingh78</sub></td><td>把 PS2 版《摩托风暴：极地边缘》静态重编译成原生 Windows 程序，支持现代图形和更高帧率。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/open-goal/jak-project"><img src="https://raw.githubusercontent.com/open-goal/jak-project/master/docs/img/promosmall1.png" width="160" alt="open-goal/jak-project"></a></td><td><a href="https://github.com/open-goal/jak-project"><b>jak-project</b></a><br><sub>open-goal</sub></td><td>在 PC 上原生运行杰克与达斯特（光盘自备）</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/OpenRAC/rac1-decomp"><img src="https://opengraph.githubassets.com/1/OpenRAC/rac1-decomp" width="160" alt="OpenRAC/rac1-decomp"></a></td><td><a href="https://github.com/OpenRAC/rac1-decomp"><b>rac1-decomp</b></a><br><sub>OpenRAC</sub></td><td>PS2原版《瑞奇与叮当》的匹配反编译：能逐字节重建原版可执行文件的C/C++源码。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/OpenRAC/rac5-sm-decomp"><b>rac5-sm-decomp</b></a><br><sub>OpenRAC</sub></td><td>对 PS2 游戏《瑞奇与叮当：大小战争》进行匹配式反编译，目标是还原出能编译出原始二进制的可读 C 代码。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+8)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td>—</td><td><a href="https://github.com/Megami-Decomps/smt3-decomp"><b>smt3-decomp</b></a><br><sub>Megami-Decomps</sub></td><td>对 PS2 RPG《真·女神转生 III：夜曲》进行匹配式反编译，还原出接近原始的 C 代码。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/OpenRAC/rac2-decomp"><b>rac2-decomp</b></a><br><sub>OpenRAC</sub></td><td>针对闭源 PlayStation 2 游戏《Ratchet &amp; Clank: Going Commando》（USA v1.01）的字节级精确重建工具和匹配反编译研究。不含游戏资源。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/Megami-Decomps/raidou-decomp"><img src="https://opengraph.githubassets.com/1/Megami-Decomps/raidou-decomp" width="160" alt="Megami-Decomps/raidou-decomp"></a></td><td><a href="https://github.com/Megami-Decomps/raidou-decomp"><b>raidou-decomp</b></a><br><sub>Megami-Decomps</sub></td><td>把《真·女神转生 恶魔召唤师 晓月》1和2（PS2）的闭源代码从零还原成能编译出一模一样原版程序的 C 代码。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/gekoii/grandia_xtreme"><img src="images/grandia-xtreme-og.png" width="160" alt="gekoii/grandia_xtreme"></a></td><td><a href="https://github.com/gekoii/grandia_xtreme"><b>grandia_xtreme</b></a><br><sub>gekoii</sub></td><td>从零反编译了闭源的 PS2 游戏《格兰蒂亚 极限》，大部分代码还原成 C，还能在 Windows 上原生运行。自己准备光盘。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/willzmkv/gta-vcs-recomp"><b>gta-vcs-recomp</b></a><br><sub>willzmkv</sub></td><td>《侠盗猎车手：罪恶城故事》（原PS2游戏）的增强版原生PC移植。在静态重编译基础上增加了更好的城市细节、模组支持和更好的启动器。需要自己的光盘。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ManoloEightBits/whirl-tour-ps2-decomp"><b>whirl-tour-ps2-decomp</b></a><br><sub>ManoloEightBits</sub></td><td>把 PS2 游戏《Whirl Tour》的二进制从零还原成可读 C++ 源码的早期爱好者项目。需要自备游戏盘，仓库里没有游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/verdite-project/sta-decomp"><b>sta-decomp</b></a><br><sub>verdite-project</sub></td><td>把闭源的 PS2 游戏《Shadow Tower Abyss》（FromSoftware，2003）做匹配反编译，覆盖部分能逐字节还原成原版 ROM。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Megami-Decomps/p3fes-decomp"><b>p3fes-decomp</b></a><br><sub>Megami-Decomps</sub></td><td>《女神异闻录3 FES》PS2 版的匹配反编译，把游戏的 C 源码恢复到与零售版可执行文件一致。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

</details>


#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td>—</td><td><a href="https://github.com/AsobiCodes/rac-rs"><b>rac-rs</b></a><br><sub>AsobiCodes</sub></td><td>把 2002 年的 PS2 游戏《Ratchet &amp; Clank》（拉切特与克拉克）静态重编译成原生 PC 程序，无需模拟器即可运行。需要自己的光盘。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/thiagordsfx/urban-reign-recomp"><img src="images/urban-reign-recomp-card.png" width="160" alt="thiagordsfx/urban-reign-recomp"></a></td><td><a href="https://github.com/thiagordsfx/urban-reign-recomp"><b>urban-reign-recomp</b></a><br><sub>thiagordsfx</sub></td><td>把 PS2 格斗游戏《都市统治》通过静态重编译做成原生 PC 移植版，支持 60 帧、高分辨率和 HD 贴图。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/ptfpinho23/rule-of-rose-recomp"><img src="https://opengraph.githubassets.com/1/ptfpinho23/rule-of-rose-recomp" width="160" alt="ptfpinho23/rule-of-rose-recomp"></a></td><td><a href="https://github.com/ptfpinho23/rule-of-rose-recomp"><b>rule-of-rose-recomp</b></a><br><sub>ptfpinho23</sub></td><td>把 PS2 邪典生存恐怖游戏《蔷薇守则》的原始二进制静态重编译成原生 PC 版的免费开源项目。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/TheBozos/VP2S_Recomp"><img src="images/vp2s-recomp.png" width="160" alt="TheBozos/VP2S_Recomp"></a></td><td><a href="https://github.com/TheBozos/VP2S_Recomp"><b>VP2S_Recomp</b></a><br><sub>TheBozos</sub></td><td>把闭源的 PlayStation 2 游戏《女神侧写 2：希尔梅莉娅》通过静态重编译做成原生 PC 移植。需要自己的光盘，仓库不含游戏文件。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Renzo-MGRR/Tenkaichi3Decomp"><b>Tenkaichi3Decomp</b></a><br><sub>Renzo-MGRR</sub></td><td>基于已有的反编译成果，把闭源的《龙珠 Z 武道会 3》移植到了 PS3。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/TheBozos/ChampionsOfNorrath_Recomp"><b>ChampionsOfNorrath_Recomp</b></a><br><sub>TheBozos</sub></td><td>把 PS2 动作 RPG《诺拉斯的勇士》静态重编译成可在 PC 上原生运行的代码（需要自备光盘）。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Ptraaah/godhand-recompiled-android"><b>godhand-recompiled-android</b></a><br><sub>Ptraaah</sub></td><td>把 PS2 格斗游戏《神之手》静态重编译，使其能在 Android 手机上原生运行的免费项目（需要自备游戏拷贝）。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Wifly413/ape-escape-3-recomp"><b>ape-escape-3-recomp</b></a><br><sub>Wifly413</sub></td><td>把闭源PS2游戏《猿人逃出3》（PAL版）通过静态重编译做成原生PC启动器。无需模拟器，需自备光盘镜像。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Krilliac/OmegaStrain-Reimplementation"><b>OmegaStrain-Reimplementation</b></a><br><sub>Krilliac</sub></td><td>从零重写《虹吸战士：欧米茄行动》（PS2）的纯原生兼容研究项目。以 PCSX2 作为行为参考，需要自备正版游戏数据。不包含任何原版代码或资源。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/gothamor/gta-vcs-recomp"><b>gta-vcs-recomp</b></a><br><sub>gothamor</sub></td><td>把原版 PS2 游戏《GTA：罪恶都市传奇》的可执行文件重编译成原生 Windows 和 Linux 程序。需要自己提供光盘镜像。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Mikompilation/ReiPan"><b>ReiPan</b></a><br><sub>Mikompilation</sub></td><td>用 AI 辅助从零重写的《零：红蝶》（PS2，欧美名 Fatal Frame III）电脑移植版。需要自己的欧版光盘。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Mikompilation/MioPan"><b>MioPan</b></a><br><sub>Mikompilation</sub></td><td>正在进行的《零：红蝶》（PS2）原生电脑移植，用 AI 辅助从原型逐函数重建代码。需要自己的欧版光盘。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

### Xbox / Xbox 360

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/FoxWorkshop/ShadowRecomp"><img src="images/shadow-recomp-cover.jpg" width="160" alt="FoxWorkshop/ShadowRecomp"></a></td><td><a href="https://github.com/FoxWorkshop/ShadowRecomp"><b>ShadowRecomp</b></a><br><sub>FoxWorkshop</sub></td><td>把 2005 年 Xbox 版《索尼克：暗影刺猬》的代码静态重编译成可在现代 Windows/Linux 上原生运行的 PC 移植版。需要自己提供游戏文件。</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RenanQueiroz/mcla-recomp"><b>mcla-recomp</b></a><br><sub>RenanQueiroz</sub></td><td>通过静态重编译，把 Xbox 360 上的《午夜俱乐部：洛杉矶》完整版变成可以在电脑（和 PS5）上直接运行的原生程序。用自己的光盘镜像来构建。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/cdetv/conker-live-recompiled"><img src="https://raw.githubusercontent.com/cdetv/conker-live-recompiled/main/images/logo.png" width="160" alt="cdetv/conker-live-recompiled"></a></td><td><a href="https://github.com/cdetv/conker-live-recompiled"><b>conker-live-recompiled</b></a><br><sub>cdetv</sub></td><td>把闭源的《康克：复活》（原版 Xbox）通过静态重编译做成了能在 Windows 上原生运行的版本。</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/comoria08/defjam_recomp"><b>defjam_recomp</b></a><br><sub>comoria08</sub></td><td>通过静态重编译，把初代 Xbox 上的《Def Jam：纽约之战》变成可以在 Windows 上直接运行的原生程序。用自己的光盘来构建。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/NextrixVFX/Hydro-Recomp"><b>Hydro-Recomp</b></a><br><sub>NextrixVFX</sub></td><td>对 Xbox 360 赛艇游戏《Hydro Thunder Hurricane》进行进行中的匹配式反编译（用 C++ 编写）。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Tacitts/Peggle2Recomp"><b>Peggle2Recomp</b></a></td><td>把闭源的 Xbox 360 版 Peggle 2 通过静态重编译做成能在 Windows 上原生运行的程序。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ShawnGengar/islands-of-wakfu-recomp"><b>islands-of-wakfu-recomp</b></a></td><td>把闭源的 Xbox 360 游戏 Islands of Wakfu 静态重编译成带 Vulkan 的原生 PC 程序。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/hedge-dev/XenonRecomp"><img src="https://opengraph.githubassets.com/1/hedge-dev/XenonRecomp" width="160" alt="hedge-dev/XenonRecomp"></a></td><td><a href="https://github.com/hedge-dev/XenonRecomp"><b>XenonRecomp</b></a><br><sub>hedge-dev</sub></td><td>把 Xbox 360 游戏重编译为原生 C++</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/jkoehler11/stargate-alliance-decomp"><b>stargate-alliance-decomp</b></a><br><sub>jkoehler11</sub></td><td>反编译闭源的 2005 年 Xbox 原型游戏《星际之门 SG-1：联盟》，包含 UnrealScript、原生符号映射和可启动重建。不含游戏数据。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/phobos665/split2-recomp"><img src="images/ts2-xbox-recomp-og.png" width="160" alt="phobos665/split2-recomp"></a></td><td><a href="https://github.com/phobos665/split2-recomp"><b>split2-recomp</b></a><br><sub>phobos665</sub></td><td>把原版 Xbox《时空分裂者2》重新编译成可在 Windows、Mac 和 Linux 上运行的原生程序，用你自己的光盘构建。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/owmyback/backbreaker-recomp"><b>backbreaker-recomp</b></a><br><sub>owmyback</sub></td><td>用XenonRecomp把闭源Xbox 360游戏《Backbreaker》静态重编译成原生Linux程序。需要自备游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/ItsNotRexed/Leonida"><img src="https://opengraph.githubassets.com/e2ed14ff168386c7a825b3a6ca154fb10eace2f651af9d75b51c6f326f5a9646/ItsNotRexed/Leonida" width="160" alt="ItsNotRexed/Leonida"></a></td><td><a href="https://github.com/ItsNotRexed/Leonida"><b>Leonida</b></a><br><sub>ItsNotRexed</sub></td><td>早期静态重编译项目，目标是用你自己的 Xbox Series 版《侠盗猎车手 VI》在 Windows 上原生运行。游戏代码直接执行，主机系统软件被重新实现，GPU 着色器被翻译成 Vulkan 用。</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/kirklandsig/halo2-decompiled"><b>halo2-decompiled</b></a><br><sub>kirklandsig</sub></td><td>把闭源的原版 Xbox《光环2》逆向还原成可读的 C/C++ 源码，编译后和零售版可执行文件逐字节一致。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/yassinsolim/aw-recomp"><b>aw-recomp</b></a></td><td>用静态重编译把闭源的 Xbox 360 版使命召唤：高级战争做成能在 Android 上原生运行的版本。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/zonehammer/darksector-recomp"><b>darksector-recomp</b></a></td><td>闭源 Xbox 360 游戏 Dark Sector 的静态重编译项目。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+1)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td>—</td><td><a href="https://github.com/pixl27/ProjectReCity"><b>ProjectReCity</b></a></td><td>把闭源的 Xbox Series 版《侠盗猎车手 VI》静态重编译成原生 Windows 程序的项目。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

</details>


#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/arcanite24/pinyon-shift"><img src="images/pinyon-shift-og.png" width="160" alt="arcanite24/pinyon-shift"></a></td><td><a href="https://github.com/arcanite24/pinyon-shift"><b>pinyon-shift</b></a><br><sub>arcanite24</sub></td><td>把 Xbox 360 的《极限竞速：地平线》代码提前翻译成电脑能跑的原生程序，在 Windows、Linux、macOS 甚至安卓上玩。需要你自己提供光盘。</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Shagg88/COGBox"><b>COGBox</b></a><br><sub>Shagg88</sub></td><td>把 Xbox 360 上的《战争机器 2》《战争机器 3》和《战争机器：审判》静态重编译成可在 Windows PC 上原生运行的免费开源项目（需要自备合法拷贝）。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/NoRain211/doaxvb-re"><b>doaxvb-re</b></a><br><sub>NoRain211</sub></td><td>用静态重编译把 Xbox 游戏《Dead or Alive Xtreme Beach Volleyball》做成原生 PC 版（需要自备光盘）。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/i2kiselev/fm4-static-recomp"><b>fm4-static-recomp</b></a><br><sub>i2kiselev</sub></td><td>把 Xbox 360 竞速游戏《极限竞速 4》（Forza Motorsport 4）静态重编译成原生 Windows 程序，支持高帧率、DLSS/FSR 和最高 4K。需要自己的光盘。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/santiquiroz/gears-of-war-2-pc-port"><img src="https://opengraph.githubassets.com/1/santiquiroz/gears-of-war-2-pc-port" width="160" alt="santiquiroz/gears-of-war-2-pc-port"></a></td><td><a href="https://github.com/santiquiroz/gears-of-war-2-pc-port"><b>gears-of-war-2-pc-port</b></a><br><sub>santiquiroz</sub></td><td>把 2008 年 Xbox 360 上的射击游戏《Gears of War 2》通过静态重编译做成非官方原生 PC 版。需要自备零售版。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/Dipshet/GracemeriaRecomp"><img src="images/gracemeria-recomp-og.png" width="160" alt="Dipshet/GracemeriaRecomp"></a></td><td><a href="https://github.com/Dipshet/GracemeriaRecomp"><b>GracemeriaRecomp</b></a><br><sub>Dipshet</sub></td><td>把 Xbox 360 上的飞行游戏《皇牌空战6》代码自动翻译成现代电脑能直接运行的版本，不用原主机也能玩。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/ChupathingyCE/chupathingyce"><img src="images/chupathingy-og.png" width="160" alt="ChupathingyCE/chupathingyce"></a></td><td><a href="https://github.com/ChupathingyCE/chupathingyce"><b>chupathingyce</b></a><br><sub>ChupathingyCE</sub></td><td>把原版Xbox游戏《光环：战斗进化》移植到PC、Mac、Linux、Android等多平台；需要自备游戏镜像文件。</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td><a href="https://github.com/YuutaTsubasa/Free-Riders-Recompiled"><img src="https://opengraph.githubassets.com/abbf4aa90eccf866346e51dd357ec97f17006d27d33f5c651c4aa3b748603fff/YuutaTsubasa/Free-Riders-Recompiled" width="160" alt="YuutaTsubasa/Free-Riders-Recompiled"></a></td><td><a href="https://github.com/YuutaTsubasa/Free-Riders-Recompiled"><b>Free-Riders-Recompiled</b></a><br><sub>YuutaTsubasa</sub></td><td>把 Xbox 360 上的《索尼克自由滑板》通过静态再编译做成能在电脑和安卓上直接跑的版本，需要你自己的正版光盘。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ElKev118/ghostrecon2-recomp"><b>ghostrecon2-recomp</b></a><br><sub>ElKev118</sub></td><td>通过静态重编译把原闭源Xbox游戏《幽灵行动2》做成原生Windows版，用现代Vulkan渲染器运行。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/itsbybanshee/wwe2k14-pc"><b>wwe2k14-pc</b></a><br><sub>itsbybanshee</sub></td><td>把 Xbox 360 的摔跤游戏《WWE 2K14》做成原生 PC 版，带启动器、模组支持、更高分辨率和现代操控。需要自己的游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Lazaer-YZY/ff13-lr-recomp"><b>ff13-lr-recomp</b></a><br><sub>Lazaer-YZY</sub></td><td>把Xbox 360的《最终幻想13：雷霆归来》静态重编译到Android arm64，用Vulkan渲染。自备游戏副本。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ElKev118/summitstrike-recomp"><b>summitstrike-recomp</b></a><br><sub>ElKev118</sub></td><td>通过静态重编译把原闭源Xbox扩展包《幽灵行动2：巅峰行动》做成原生Windows版。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/sp00nznet/saintsrow"><b>saintsrow</b></a><br><sub>sp00nznet</sub></td><td>把 2006 年闭源 Xbox 360 游戏《黑道圣徒》（Saints Row）的 PowerPC 代码静态重编译成原生 x86-64 C++，在现代 Windows 上直接运行，不需要模拟器。需要自备游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/LomoXSoft/ZoidsAssaultRecomp"><b>ZoidsAssaultRecomp</b></a><br><sub>LomoXSoft</sub></td><td>把闭源Xbox 360游戏《索斯兽袭击》用ReXGlue静态重编译成原生Windows x64版。仅提供源码，需自备光盘。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/Aghostinbloom/otogi2-recomp"><img src="https://opengraph.githubassets.com/1/Aghostinbloom/otogi2-recomp" width="160" alt="Aghostinbloom/otogi2-recomp"></a></td><td><a href="https://github.com/Aghostinbloom/otogi2-recomp"><b>otogi2-recomp</b></a><br><sub>Aghostinbloom</sub></td><td>把初代 Xbox 游戏《御伽 2：不朽的战士》的二进制静态重编译成原生 Windows 版的免费开源项目（不含游戏数据）。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+6)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td>—</td><td><a href="https://github.com/Gl1ch5555/f1-2012-android"><b>f1-2012-android</b></a><br><sub>Gl1ch5555</sub></td><td>把闭源的 Xbox 360 赛车游戏《F1 2012》通过静态重编译做成能在安卓上原生运行的程序。自己准备游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/hedge-dev/UnleashedRecomp"><img src="https://upload.wikimedia.org/wikipedia/en/a/a0/Sonic_unleashed_boxart.jpg" width="160" alt="hedge-dev/UnleashedRecomp"></a></td><td><a href="https://github.com/hedge-dev/UnleashedRecomp"><b>UnleashedRecomp</b></a><br><sub>hedge-dev</sub></td><td>在 PC 上原生运行索尼克：释放（游戏自备）</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/a/a0/Sonic_unleashed_boxart.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/MysteriousAeon/rayman3-hd-recompiled"><b>rayman3-hd-recompiled</b></a><br><sub>MysteriousAeon</sub></td><td>把闭源的 Xbox 360《雷曼3 HD》通过静态重编译做成能在 Windows 上原生运行的程序；需要你自己提供游戏包。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/hk21x/pgr2-recomp"><img src="https://raw.githubusercontent.com/hk21x/pgr2-recomp/main/docs/images/pgr2-pc-port.webp" width="160" alt="hk21x/pgr2-recomp"></a></td><td><a href="https://github.com/hk21x/pgr2-recomp"><b>pgr2-recomp</b></a><br><sub>hk21x</sub></td><td>把原版Xbox游戏《哥谭赛车2》通过静态重编译做成的免费原生PC版。需要自备游戏光盘。</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/MrPowerUp82/superman_returns_recomp"><b>superman_returns_recomp</b></a><br><sub>MrPowerUp82</sub></td><td>用 ReXGlue 把闭源的 Xbox 360 游戏《Superman Returns》实验性静态重编译到原生 PC。需要自备游戏副本，不含游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Minuteworld94/Dawn-of-the-dragon-recomp"><b>Dawn-of-the-dragon-recomp</b></a><br><sub>Minuteworld94</sub></td><td>把闭源的《小龙斯派罗：黎明之龙》（Xbox 360）变成你能在 Windows 上跑的原生程序（需自备光盘）</td><td>否</td><td><sub>—</sub></td></tr>
</table>

</details>


#### 资源提取与工具

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/Freminet/ScarlettX"><img src="https://opengraph.githubassets.com/1/Freminet/ScarlettX" width="160" alt="Freminet/ScarlettX"></a></td><td><a href="https://github.com/Freminet/ScarlettX"><b>ScarlettX</b></a><br><sub>Freminet</sub></td><td>一个实验性的免费软件，通过模拟 Xbox 操作系统，让 Xbox Series X|S 的游戏能在普通 Windows 电脑上运行。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/xemu-project/xemu"><img src="https://user-images.githubusercontent.com/71127352/144098855-dbc7b12a-d715-4102-b45c-faeb46deabde.png" width="160" alt="xemu-project/xemu"></a></td><td><a href="https://github.com/xemu-project/xemu"><b>xemu</b></a><br><sub>xemu-project</sub></td><td>在 Windows、macOS、Linux 上玩初代 Xbox 游戏</td><td>否</td><td><sub>维护者发布</sub></td></tr>
</table>

### PC / DOS / PC-98

#### 反编译 / 重编译

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/diasurgical/DevilutionX"><img src="https://github.com/user-attachments/assets/7ac73801-ef7b-4cc1-8442-a191a2a0a1ce" width="160" alt="diasurgical/DevilutionX"></a></td><td><a href="https://github.com/diasurgical/DevilutionX"><b>DevilutionX</b></a><br><sub>diasurgical</sub></td><td>在现代系统上玩暗黑破坏神（需你自己的 DIABDAT.MPQ）</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/isledecomp/isle"><img src="https://upload.wikimedia.org/wikipedia/en/a/a1/Lego-island.jpg" width="160" alt="isledecomp/isle"></a></td><td><a href="https://github.com/isledecomp/isle"><b>isle</b></a><br><sub>isledecomp</sub></td><td>乐高岛（1997），反编译为 C++</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/a/a1/Lego-island.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/isledecomp/isle-portable"><img src="images/isle-portable-cover.jpg" width="160" alt="isledecomp/isle-portable"></a></td><td><a href="https://github.com/isledecomp/isle-portable"><b>isle-portable</b></a><br><sub>isledecomp</sub></td><td>基于《乐高岛》反编译做出的现代可移植版本，让这款 1997 年的游戏能在 Windows、Mac、Linux 等系统上原生运行。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/timboat/demons-souls-recomp"><b>demons-souls-recomp</b></a><br><sub>timboat</sub></td><td>用 ps3recomp 静态重编译把闭源的《恶魔之魂》（PS3）做成了能在 Windows 上原生运行的版本。需要自己带光盘镜像。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/ps4star/WhiteRecomp"><img src="https://opengraph.githubassets.com/1/ps4star/WhiteRecomp" width="160" alt="ps4star/WhiteRecomp"></a></td><td><a href="https://github.com/ps4star/WhiteRecomp"><b>WhiteRecomp</b></a><br><sub>ps4star</sub></td><td>一个免费开源工具，通过静态重编译把你自己的Steam版闭源《最终幻想13》变成能在现代Windows或Linux上原生运行的程序。不含任何游戏数据。</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/dx-ball"><img src="https://raw.githubusercontent.com/N0zoM1z0/dx-ball/main/resources/dxball-title.png" width="160" alt="N0zoM1z0/dx-ball"></a></td><td><a href="https://github.com/N0zoM1z0/dx-ball"><b>dx-ball</b></a><br><sub>N0zoM1z0</sub></td><td>用 C/C++ 重建 DX-Ball 1.07，并对照原版 x86 测试</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/isledecomp/racers"><b>racers</b></a><br><sub>isledecomp</sub></td><td>把 1999 年的闭源 PC 游戏《乐高赛车》（LEGO Racers）反编译成可读的 C++ 源码，尽量与原版机器码逐字节匹配，重编译后已经可以玩。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/momusdigital/f3_decomp"><img src="https://opengraph.githubassets.com/1/momusdigital/f3_decomp" width="160" alt="momusdigital/f3_decomp"></a></td><td><a href="https://github.com/momusdigital/f3_decomp"><b>f3_decomp</b></a><br><sub>momusdigital</sub></td><td>把原本闭源的《辐射3》游戏还原成可读的 C++ 源码，编译出来和官方 PC 版完全一样的机器码。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/jaenster/redivivus"><img src="https://opengraph.githubassets.com/ce8ce2c0ac6db493b405cf772277fa6be2875329f6c748cb70fcf73124483364/jaenster/redivivus" width="160" alt="jaenster/redivivus"></a></td><td><a href="https://github.com/jaenster/redivivus"><b>redivivus</b></a><br><sub>jaenster</sub></td><td>把闭源的《暗黑破坏神II》1.14d 一个函数一个函数还原成能编译运行的 C++ 源码</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/LemonHaze420/shenmue"><img src="https://opengraph.githubassets.com/e003de0019a2a07d76e39559d0d599677adcb84551e818dc640f17ddba1d4d30/LemonHaze420/shenmue" width="160" alt="LemonHaze420/shenmue"></a></td><td><a href="https://github.com/LemonHaze420/shenmue"><b>shenmue</b></a><br><sub>LemonHaze420</sub></td><td>基于已完成的反编译，从零用 C/C++ 重写了原本闭源的《莎木 I &amp; II》（Dreamcast、Xbox 和 PC 版）。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/NightSightProductions/DOOM-Recomp"><b>DOOM-Recomp</b></a><br><sub>NightSightProductions</sub></td><td>把闭源的《毁灭战士》（2016）Windows 版通过静态重编译做成能在苹果芯片 Mac 上原生运行的程序。你需要自己提供游戏副本，仓库里不包含游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/almost-drowned-rat/Grand-Theft-Auto-2-Recompiled"><b>Grand-Theft-Auto-2-Recompiled</b></a></td><td>把闭源的 PC 版侠盗猎车手 2 静态重编译成带 Vulkan 渲染的原生 Linux/Windows/Android 版本。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/awarebayes/skyrim_decomp"><b>skyrim_decomp</b></a><br><sub>awarebayes</sub></td><td>对《上古卷轴5：天际》特别版做匹配反编译，目标是用C++把每一个函数都还原成和原游戏字节完全一致的代码。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th08"><img src="https://raw.githubusercontent.com/N0zoM1z0/th08/main/resources/title-screen.png" width="160" alt="N0zoM1z0/th08"></a></td><td><a href="https://github.com/N0zoM1z0/th08"><b>th08</b></a><br><sub>N0zoM1z0</sub></td><td>东方永夜抄，重建为源码</td><td>❔ 待验证</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/AdventureT/OpenToshi"><img src="images/opentoshi-og.jpg" width="160" alt="OpenToshi"></a></td><td><a href="https://github.com/AdventureT/OpenToshi"><b>OpenToshi</b></a></td><td>对闭源的 Toshi 游戏引擎（用于《de Blob》等 Blue Tongue Entertainment 游戏）的持续反编译，把原版代码还原出来供研究和可能的移植使用。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+43)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th04"><img src="https://raw.githubusercontent.com/N0zoM1z0/th04/main/resources/title-screen.png" width="160" alt="N0zoM1z0/th04"></a></td><td><a href="https://github.com/N0zoM1z0/th04"><b>th04</b></a><br><sub>N0zoM1z0</sub></td><td>东方幻想乡（PC-98）的可读源码，对照原编译器校验</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/cheviman/simpsons-decomp"><b>simpsons-decomp</b></a><br><sub>cheviman</sub></td><td>把科乐美1991年街机游戏《辛普森一家》反编译成可读的C代码，逐帧与原版一致。需要自备ROM。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/0xd34db8/LF2-decomp"><b>LF2-decomp</b></a><br><sub>0xd34db8</sub></td><td>把闭源的《小小大乱斗2》完整反编译成了现代 C++20 源码，能和原版 x86 机器码逐字节对应。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/cheviman/segasonic-decomp"><b>SegaSonic The Hedgehog decomp</b></a></td><td>把 1993 年世嘉 System 32 街机游戏《世嘉索尼克》从零反编译成可读 C 代码，并做了不需要模拟器的原生移植（需自备 ROM）。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th105"><img src="https://raw.githubusercontent.com/N0zoM1z0/th105/main/resources/title-screen.jpg" width="160" alt="N0zoM1z0/th105"></a></td><td><a href="https://github.com/N0zoM1z0/th105"><b>th105</b></a><br><sub>N0zoM1z0</sub></td><td>东方绯想天，重建为源码</td><td>❔ 待验证</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/macielrecomp/triunit-recomp"><b>triunit-recomp</b></a><br><sub>macielrecomp</sub></td><td>面向 TMS34010 街机板（T-Unit、Wolf Unit）的静态重编译器。把你自己 ROM 里的程序变成能在 Windows 上原生运行的 C++。不包含任何游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th10"><img src="https://raw.githubusercontent.com/N0zoM1z0/th10/main/resources/title-screen.png" width="160" alt="N0zoM1z0/th10"></a></td><td><a href="https://github.com/N0zoM1z0/th10"><b>th10</b></a><br><sub>N0zoM1z0</sub></td><td>东方风神录，重建为源码</td><td>❔ 待验证</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th09"><img src="https://raw.githubusercontent.com/N0zoM1z0/th09/main/resources/title-screen.png" width="160" alt="N0zoM1z0/th09"></a></td><td><a href="https://github.com/N0zoM1z0/th09"><b>th09</b></a><br><sub>N0zoM1z0</sub></td><td>东方花映冢，重建为源码</td><td>❔ 待验证</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th095"><img src="https://raw.githubusercontent.com/N0zoM1z0/th095/main/resources/title-screen.jpg" width="160" alt="N0zoM1z0/th095"></a></td><td><a href="https://github.com/N0zoM1z0/th095"><b>th095</b></a><br><sub>N0zoM1z0</sub></td><td>东方文花帖，重建为源码</td><td>❔ 待验证</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/touhou-reverse-engineering"><img src="https://opengraph.githubassets.com/1/N0zoM1z0/touhou-reverse-engineering" width="160" alt="N0zoM1z0/touhou-reverse-engineering"></a></td><td><a href="https://github.com/N0zoM1z0/touhou-reverse-engineering"><b>touhou-reverse-engineering</b></a><br><sub>N0zoM1z0</sub></td><td>以证据为先的东方 IDA 笔记，附运行时补丁实验</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Subarasheese/pwrstn-decomp"><b>pwrstn-decomp</b></a><br><sub>Subarasheese</sub></td><td>把闭源的 Dreamcast 格斗游戏《力量宝石》反编译成开源 C 代码，能逐字节还原原版可执行文件。不含游戏数据。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/deoka31/gp4-decomp"><img src="https://opengraph.githubassets.com/1/deoka31/gp4-decomp" width="160" alt="deoka31/gp4-decomp"></a></td><td><a href="https://github.com/deoka31/gp4-decomp"><b>gp4-decomp</b></a><br><sub>deoka31</sub></td><td>对 PC 赛车游戏《大奖赛 4》的汇编核心做了逐字节一致、带注释的还原。C++ 部分还没开始。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/NightSightProductions/Wolfenstein-TOB-Recomp"><b>Wolfenstein-TOB-Recomp</b></a></td><td>用静态重编译把闭源游戏《德军总部：旧血脉》做成能在 Apple Silicon 上原生运行的版本。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/awkto/deadly-tide-decomp"><b>deadly-tide-decomp</b></a><br><sub>awkto</sub></td><td>对 1996 年闭源游戏《致命潮汐》做的逆向工程，以及用现代 WebAssembly 重写的实现。不包含任何原版游戏数据。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/LuckyLuke00/sadx-decomp"><img src="images/sadx-decomp.png" width="160" alt="LuckyLuke00/sadx-decomp"></a></td><td><a href="https://github.com/LuckyLuke00/sadx-decomp"><b>sadx-decomp</b></a><br><sub>LuckyLuke00</sub></td><td>对闭源的 2014 年 Steam 版《索尼克大冒险 DX》进行的匹配反编译，目标是机器码逐字节一致。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/dudhasch/ff7-pc-decomp"><b>ff7-pc-decomp</b></a><br><sub>dudhasch</sub></td><td>把1998年闭源PC版《最终幻想7》用C/C++从零重建，能用当年的编译工具链生成与原版逐字节一致的 ff7.exe。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/OpenSCCT/scct-decomp"><b>scct-decomp</b></a><br><sub>OpenSCCT</sub></td><td>把闭源的《细胞分裂：混沌理论》（PC 和 PS2 版）还原成可读的 C/C++，编译出来的字节和原版一模一样。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/LostArtefacts/tr01"><img src="https://opengraph.githubassets.com/c3468ed1535c650ff7a109a6497529f084b0a6421f089b4a5fa835a2069a851a/LostArtefacts/tr01" width="160" alt="LostArtefacts/tr01"></a></td><td><a href="https://github.com/LostArtefacts/tr01"><b>tr01</b></a><br><sub>LostArtefacts</sub></td><td>对 1996 年 DOS 版《古墓丽影》做匹配反编译，让 C 和汇编能编译回原版 TOMB.EXE 的精确字节</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/bmbelo87/decomp-it-up-Perfect-Collection"><img src="https://raw.githubusercontent.com/bmbelo87/decomp-it-up-Perfect-Collection/main/LogoIA.png" width="160" alt="bmbelo87/decomp-it-up-Perfect-Collection"></a></td><td><a href="https://github.com/bmbelo87/decomp-it-up-Perfect-Collection"><b>decomp-it-up-Perfect-Collection</b></a><br><sub>bmbelo87</sub></td><td>从零用 C 重写了闭源的 DOS 版《Pump It Up Perfect Collection》（2000 年 PIU.EXE），玩起来和原版一样。</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/LostArtefacts/tr04"><b>tr04</b></a><br><sub>LostArtefacts</sub></td><td>对闭源Windows游戏《古墓丽影4：最后的启示》（1999）做匹配反编译。在Linux上用Wine和原版MSVC 6编译并验证。需要自备游戏。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/openblack/bw1-decomp"><img src="images/bw1-decomp-card.png" width="160" alt="openblack/bw1-decomp"></a></td><td><a href="https://github.com/openblack/bw1-decomp"><b>bw1-decomp</b></a><br><sub>openblack</sub></td><td>经典 PC 神游戏《黑与白1》的反编译项目，把原版闭源代码重建成开源。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/yamahuser/mhfz-decomp"><b>mhfz-decomp</b></a><br><sub>yamahuser</sub></td><td>针对《怪物猎人边境Z》在线客户端的逆向工程：整理函数名、规格和辅助工具。不包含卡普空的原始代码。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/kazuyette/senjin-recomped"><b>senjin-recomped</b></a><br><sub>kazuyette</sub></td><td>把闭源的街机游戏《战刃》/Senjin Aleste（APM3）静态重编译成了能在 Linux x86-64 上原生运行的程序，还附带 Windows 用的 DLL 替换。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/phys-winner/pc_decomp_ut3"><b>pc_decomp_ut3</b></a><br><sub>phys-winner</sub></td><td>把闭源的《虚幻竞技场3》（PC 版）静态重编译成了能在 Android ARM64 上原生运行的代码，还做了原版 Win32/Direct3D 9 的兼容层。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/albovsky/nd-blackmoor-decomp"><b>nd-blackmoor-decomp</b></a><br><sub>albovsky</sub></td><td>把 PC 冒险游戏《南希·德鲁：布莱克摩尔庄园的诅咒》的可执行文件反编译重建成匹配的原生 C 代码，并提供 macOS ARM64 移植。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/Open-BFME/Open-BFME-1"><img src="https://opengraph.githubassets.com/6e61087d192d2ca439dcfc002c615a58e1e2b117568508112c1cba84bee30301/Open-BFME/Open-BFME-1" width="160" alt="Open-BFME/Open-BFME-1"></a></td><td><a href="https://github.com/Open-BFME/Open-BFME-1"><b>Open-BFME-1</b></a><br><sub>Open-BFME</sub></td><td>从零用 C++ 重写了《指环王：中土大战》第一部，让代码能逐字节还原原版游戏可执行文件</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/sirgwain/stars-decompile"><img src="images/stars-decompile-og.png" width="160" alt="sirgwain/stars-decompile"></a></td><td><a href="https://github.com/sirgwain/stars-decompile"><b>stars-decompile</b></a><br><sub>sirgwain</sub></td><td>有人正在从二进制和调试符号里把老旧的 Windows Stars! 4X 策略游戏逆向出来，用现代 C 重写，让它能重新跑起来。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/RangerXT/terminator-1991-decomp"><img src="https://opengraph.githubassets.com/1/RangerXT/terminator-1991-decomp" width="160" alt="RangerXT/terminator-1991-decomp"></a></td><td><a href="https://github.com/RangerXT/terminator-1991-decomp"><b>terminator-1991-decomp</b></a><br><sub>RangerXT</sub></td><td>一个免费开源的闭源《终结者》（1991年DOS游戏）完整C语言反编译。每个例程都在模拟器中对照原版验证过。不含游戏文件。</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/MarquitoK/TTTRecomp"><img src="https://opengraph.githubassets.com/1/MarquitoK/TTTRecomp" width="160" alt="MarquitoK/TTTRecomp"></a></td><td><a href="https://github.com/MarquitoK/TTTRecomp"><b>TTTRecomp</b></a><br><sub>MarquitoK</sub></td><td>一个免费开源的闭源《龙珠Z：天下第一武道会》（PSP）原生Windows静态重编译。需要你自己的ISO，不含游戏数据。</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Jstar269/Nakagawa-Recomp"><b>Nakagawa-Recomp</b></a><br><sub>Jstar269</sub></td><td>把你自己拥有的 PSP 游戏通过静态重编译变成能在 Windows 上原生运行的程序。需要自己的光盘镜像，不包含任何游戏数据。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/Mudcrab-Team/skyrim_decomp"><img src="https://opengraph.githubassets.com/7c08f77a5ca023a3be42e3d2ba363ed4534f202cf60645ad2b1b96328bcceb91/Mudcrab-Team/skyrim_decomp" width="160" alt="Mudcrab-Team/skyrim_decomp"></a></td><td><a href="https://github.com/Mudcrab-Team/skyrim_decomp"><b>skyrim_decomp</b></a><br><sub>Mudcrab-Team</sub></td><td>AI 代理正在把《上古卷轴5：天际》特别版一个函数一个函数地还原成逐字节一致的 C++</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/sebsebseb1982/crusader-no-regret-decomp"><img src="images/crusader-no-regret-shot.jpg" width="160" alt="Crusader: No Regret DECOMP"></a></td><td><a href="https://github.com/sebsebseb1982/crusader-no-regret-decomp"><b>Crusader: No Regret DECOMP</b></a></td><td>从零重写的开源引擎，对应 1996 年 Origin 出品的闭源等距射击游戏《Crusader: No Regret》，让你用自己的原版游戏数据在现代 Windows 和 Linux 上原生运行。</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td><a href="https://github.com/sebsebseb1982/crusader-no-remorse-decomp"><img src="images/crusader-no-remorse-og.jpg" width="160" alt="Crusader: No Remorse DECOMP"></a></td><td><a href="https://github.com/sebsebseb1982/crusader-no-remorse-decomp"><b>Crusader: No Remorse DECOMP</b></a></td><td>从零重写的开源引擎，对应 1995 年 Origin 出品的闭源等距射击游戏《Crusader: No Remorse》，用自己的原版数据就能在现代 Windows 和 Linux 上完整游玩，还加了 3D 光照和手柄支持等现代功能。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/Jstar269/LBP-PSP-Decomp"><img src="images/lbp-psp-decomp-og.jpg" width="160" alt="LBP-PSP-Decomp"></a></td><td><a href="https://github.com/Jstar269/LBP-PSP-Decomp"><b>LBP-PSP-Decomp</b></a></td><td>对闭源的《小小大星球》PSP 版的匹配反编译：把游戏代码还原成能编译回原版逐字节一致的 C/C++。只有源码，需要你自己的光盘。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/otonomy/vampire-decomp"><img src="https://opengraph.githubassets.com/1/otonomy/vampire-decomp" width="160" alt="otonomy/vampire-decomp"></a></td><td><a href="https://github.com/otonomy/vampire-decomp"><b>vampire-decomp</b></a><br><sub>otonomy</sub></td><td>社区对闭源 PC 游戏《吸血鬼：避世血族》进行的匹配反编译，从零售二进制还原原始源代码。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/gibbo101/ra2-decomp"><b>ra2-decomp</b></a><br><sub>gibbo101</sub></td><td>把闭源的《命令与征服：红色警戒2 尤里的复仇》逆向还原成可读的 C++ 源码，编译后和原版逐字节一致。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/smurflabs/league_decomp"><b>league_decomp</b></a><br><sub>smurflabs</sub></td><td>把旧版《英雄联盟》客户端（4.20 补丁）的二进制还原成逐字节匹配的 C/C++ 源码。CC0 协议。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Syn34/openTIT"><b>openTIT</b></a><br><sub>Syn34</sub></td><td>把 PS3 游戏《Sly Cooper: Thieves in Time》的代码还原成可读的 C++，目标是能在 PC 上编译运行。进度约 29%。没有游戏数据。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ComfyShorts/Carnage-Heart-EXA-Decomp"><b>Carnage-Heart-EXA-Decomp</b></a><br><sub>ComfyShorts</sub></td><td>把闭源的 PSP 游戏《Carnage Heart EXA》反编译成源代码。需要自备转储。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/vital101/crystal-caves"><b>Crystal Caves clean-room decomp</b></a></td><td>从零重写了 1991 年 Apogee 的共享版游戏《水晶洞穴》，做成纯 C 和 WebAssembly，逐帧和原版一致。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/smokingonthatgeorgebush/morrowind-decomp"><img src="images/morrowind-decomp-og.png" width="160" alt="smokingonthatgeorgebush/morrowind-decomp"></a></td><td><a href="https://github.com/smokingonthatgeorgebush/morrowind-decomp"><b>morrowind-decomp</b></a><br><sub>smokingonthatgeorgebush</sub></td><td>逐函数匹配反编译，把《上古卷轴3：晨风》的 C++ 源码重建到与原版可执行文件字节级一致。</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/biggestsonicfan/vf2-decomp"><b>Virtua Fighter 2 decomp</b></a></td><td>从零重写 Virtua Fighter 2 的干净室 C 代码，从世嘉 Model 2 的原始程序还原游戏逻辑。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/mdonaberger/hwh-decompiled"><img src="images/hwh-decompiled.png" width="160" alt="Hollywood High decompiled"></a></td><td><a href="https://github.com/mdonaberger/hwh-decompiled"><b>Hollywood High decompiled</b></a></td><td>面向保存的《好莱坞高中》（1996 教育游戏，Theatrix Interactive）反编译与静态重编译。可在现代系统原生运行。</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
</table>

</details>


#### 重制 / 移植

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/OpenTTD/OpenTTD"><img src="https://upload.wikimedia.org/wikipedia/commons/b/ba/OpenTTD-15.3-en.png" width="160" alt="OpenTTD/OpenTTD"></a></td><td><a href="https://github.com/OpenTTD/OpenTTD"><b>OpenTTD</b></a><br><sub>OpenTTD</sub></td><td>开源的运输大亨，至今仍在更新</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/commons/b/ba/OpenTTD-15.3-en.png">维基百科（© 版权方）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/CorsixTH/CorsixTH"><b>CorsixTH</b></a><br><sub>CorsixTH</sub></td><td>《主题医院》的开源重实现，可在现代系统上运行。需要原版游戏数据，不附带受版权保护的资源。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/OpenXcom/OpenXcom"><img src="https://opengraph.githubassets.com/1/OpenXcom/OpenXcom" width="160" alt="OpenXcom/OpenXcom"></a></td><td><a href="https://github.com/OpenXcom/OpenXcom"><b>OpenXcom</b></a><br><sub>OpenXcom</sub></td><td>在现代开源引擎上玩初代 UFO / X-COM</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/ZeldaWWHDRecomp/ZeldaWWHDRecomp"><img src="https://opengraph.githubassets.com/1e02dc858b2318a3b34805bcc53362be09927d7cf64d66834b3f9bc1afb531ad/ZeldaWWHDRecomp/ZeldaWWHDRecomp" width="160" alt="ZeldaWWHDRecomp/ZeldaWWHDRecomp"></a></td><td><a href="https://github.com/ZeldaWWHDRecomp/ZeldaWWHDRecomp"><b>ZeldaWWHDRecomp</b></a><br><sub>ZeldaWWHDRecomp</sub></td><td>静态重编译项目，把《塞尔达传说：风之杖 HD》带到现代 PC 上。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/Try/OpenGothic"><img src="https://repository-images.githubusercontent.com/165291205/4e9ba700-3269-11ea-8bcf-92fabf93b98a" width="160" alt="Try/OpenGothic"></a></td><td><a href="https://github.com/Try/OpenGothic"><b>OpenGothic</b></a><br><sub>Try</sub></td><td>开源重写的《哥特王朝 2：夜之鸦》游戏引擎。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/dkfans/keeperfx"><b>keeperfx</b></a><br><sub>dkfans</sub></td><td>《地下城守护者》的开源重制与粉丝扩展，起步于反编译。需要原版游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/AksharDP/xc2-recomp"><b>xc2-recomp</b></a><br><sub>AksharDP</sub></td><td>从零重写的任天堂Switch游戏《异度神剑2》的免费开源Windows原生版。用你自己的游戏dump静态重编译成原生程序，配Vulkan渲染器。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/BLSNCVS/Castlevania-Grimoire-of-Souls-Recomp"><b>Castlevania-Grimoire-of-Souls-Recomp</b></a><br><sub>BLSNCVS</sub></td><td>把 Apple Arcade / macOS 版的《恶魔城：灵魂魔典》做成原生 Windows 程序，不用模拟器就能玩，需要自己的游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/tmcleroy/cps2recomp"><img src="images/cps2recomp-card.png" width="160" alt="tmcleroy/cps2recomp"></a></td><td><a href="https://github.com/tmcleroy/cps2recomp"><b>cps2recomp</b></a><br><sub>tmcleroy</sub></td><td>通过静态重编译做成的卡普空 CPS-2 街机游戏（街头霸王 Alpha 2 等）非官方原生 PC 移植版。需自备 ROM。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/fallout2-ce/fallout2-ce"><img src="https://raw.githubusercontent.com/fallout2-ce/fallout2-ce/main/docs/images/two-column-inventory.jpg" width="160" alt="fallout2-ce/fallout2-ce"></a></td><td><a href="https://github.com/fallout2-ce/fallout2-ce"><b>fallout2-ce</b></a><br><sub>fallout2-ce</sub></td><td>在现代系统上玩辐射 2（读取你自己的游戏数据）</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/cheviman/outrunners-port"><b>outrunners-port</b></a><br><sub>cheviman</sub></td><td>基于逐字节匹配的 C 反编译，把 1992 年世嘉街机游戏《OutRunners》移植成原生 PC 和主机版本。需要自己提供 ROM。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/bhuiyah/ff7-recomp-android"><img src="images/ff7-android-og.png" width="160" alt="bhuiyah/ff7-recomp-android"></a></td><td><a href="https://github.com/bhuiyah/ff7-recomp-android"><b>ff7-recomp-android</b></a><br><sub>bhuiyah</sub></td><td>把闭源的《最终幻想 VII》Steam 版通过在设备上翻译 PC 可执行文件，做成原生安卓应用，带现代渲染器和模组支持，用自己的游戏文件。</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/mr-finster/vf3-recomp"><b>vf3-recomp</b></a><br><sub>mr-finster</sub></td><td>把 1996 年闭源的世嘉 Model 3 街机游戏《VR战士 3》（Virtua Fighter 3）的 PowerPC 程序静态重编译成原生 PC 代码，支持最高 6 倍分辨率和 120 帧。需要自备 ROM。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/axx0/Civ2-clone"><img src="https://opengraph.githubassets.com/7dfdf9294fa6d4c34a64ff75b01b2dbc9c07f2d8e17ecc743a1aadd801d6ba99/axx0/Civ2-clone" width="160" alt="axx0/Civ2-clone"></a></td><td><a href="https://github.com/axx0/Civ2-clone"><b>Civ2-clone</b></a><br><sub>axx0</sub></td><td>从零重写的免费开源《文明II》重制版，用 C# 写的策略游戏</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/bhuiyah/infamous2-recomp"><img src="images/infamous2-recomp.png" width="160" alt="bhuiyah/infamous2-recomp"></a></td><td><a href="https://github.com/bhuiyah/infamous2-recomp"><b>infamous2-recomp</b></a><br><sub>bhuiyah</sub></td><td>把 PS3 上的《inFamous 2》游戏翻译成能直接在 Windows 电脑上跑的原生程序，不用模拟器。你需要自己有游戏光盘和更新。</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+45)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/PQMarine/UnderworldRevisited"><img src="https://opengraph.githubassets.com/1/PQMarine/UnderworldRevisited" width="160" alt="PQMarine/UnderworldRevisited"></a></td><td><a href="https://github.com/PQMarine/UnderworldRevisited"><b>UnderworldRevisited</b></a><br><sub>PQMarine</sub></td><td>用 Unity 从零重写了 1992 年的经典地牢 RPG《Ultima Underworld: The Stygian Abyss》，可以用你自己的游戏数据完整游玩。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/Atlantean98/Alien-Trilogy-Remastered"><img src="images/alien-trilogy-remastered.png" width="160" alt="Alien Trilogy: Remastered"></a></td><td><a href="https://github.com/Atlantean98/Alien-Trilogy-Remastered"><b>Alien Trilogy: Remastered</b></a></td><td>从零重写的免费开源原生 Windows 版《异形三部曲》（1996 FPS），游戏逻辑从原可执行文件中还原。需自备 PS1 光盘。</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td><a href="https://github.com/AsyncFinn/rook"><img src="https://opengraph.githubassets.com/1/AsyncFinn/rook" width="160" alt="AsyncFinn/rook"></a></td><td><a href="https://github.com/AsyncFinn/rook"><b>rook</b></a><br><sub>AsyncFinn</sub></td><td>Rust 写的 Roblox 兼容引擎，对照 Studio 测试</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/a-barzanti/ai-rebuilds">预览暂不可用 · 查看原项目</a></td><td><a href="https://github.com/a-barzanti/ai-rebuilds"><b>ai-rebuilds</b></a><br><sub>a-barzanti</sub></td><td>被遗弃的老游戏重回浏览器，不含任何原版文件</td><td>✅ 是</td><td><sub><a href="https://github.com/a-barzanti/ai-rebuilds">仓库卡片</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ccbury/MGSPOStaticRecomp"><b>MGSPOStaticRecomp</b></a><br><sub>ccbury</sub></td><td>把 PSP 游戏《合金装备：掌上行动》静态重编译成原生 Windows 程序，不用模拟器就能跑。目前已经能进游戏。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/egeozcan/glasnost"><img src="images/glasnost-og.png" width="160" alt="egeozcan/glasnost"></a></td><td><a href="https://github.com/egeozcan/glasnost"><b>glasnost</b></a><br><sub>egeozcan</sub></td><td>一个免费开源的洁净室引擎重制，让你用自己拥有的游戏文件在浏览器或桌面端玩《命令与征服：尤里的复仇》。</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/sunkpoet-lang/SUNSET-RIDERS-RECOMP"><b>SUNSET-RIDERS-RECOMP</b></a><br><sub>sunkpoet-lang</sub></td><td>科乐美1991年街机《日落骑士》的实验性PC移植，支持四人本地游戏。完整静态重编译仍在进行中。自备ROM。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ectrc/dishonoredrecompiled"><b>dishonoredrecompiled</b></a><br><sub>ectrc</sub></td><td>用Claude AI代理从原版Win32可执行文件重建了2012年PC游戏《耻辱》（Dishonored），能进主菜单并玩开头任务；需要你自己拥有的游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th08-web"><img src="https://raw.githubusercontent.com/N0zoM1z0/th08-web/main/resources/th08-web-social-preview.jpg" width="160" alt="N0zoM1z0/th08-web"></a></td><td><a href="https://github.com/N0zoM1z0/th08-web"><b>th08-web</b></a><br><sub>N0zoM1z0</sub></td><td>在浏览器里玩永夜抄，基于 th08 重建</td><td>❔ 待验证</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/tallowmere/free-heroes4"><img src="https://upload.wikimedia.org/wikipedia/en/c/cc/Heroes_of_Might_and_Magic_IV_box.jpg" width="160" alt="tallowmere/free-heroes4"></a></td><td><a href="https://github.com/tallowmere/free-heroes4"><b>free-heroes4</b></a><br><sub>tallowmere</sub></td><td>英雄无敌 IV 的 C++23 新引擎（读取你的 GOG 文件）</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/c/cc/Heroes_of_Might_and_Magic_IV_box.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/ucodia/desktop-games-nostalgia"><img src="https://raw.githubusercontent.com/ucodia/desktop-games-nostalgia/main/docs/demo.gif" width="160" alt="ucodia/desktop-games-nostalgia"></a></td><td><a href="https://github.com/ucodia/desktop-games-nostalgia"><b>desktop-games-nostalgia</b></a><br><sub>ucodia</sub></td><td>再砸一次桌面：Gemtree 2000 年的小玩具登上 macOS 和网页</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/master4824/gta4-reversed"><b>gta4-reversed</b></a><br><sub>master4824</sub></td><td>从零重写《侠盗猎车手IV》（PC版）的C++20插件，注入真实游戏并逐个替换函数。需要自己拥有游戏副本。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/XDD0043/dotd-decomp"><img src="https://opengraph.githubassets.com/1/XDD0043/dotd-decomp" width="160" alt="XDD0043/dotd-decomp"></a></td><td><a href="https://github.com/XDD0043/dotd-decomp"><b>dotd-decomp</b></a><br><sub>XDD0043</sub></td><td>把 PS3 上的《神龙战士：黎明巨龙》从零重做成行为完全一样的免费版本，可以在 Windows 或网页浏览器里运行。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/tuunanet/rea-ski-or-die-reconstruction"><img src="https://raw.githubusercontent.com/tuunanet/rea-ski-or-die-reconstruction/main/docs/snowball-war.gif" width="160" alt="tuunanet/rea-ski-or-die-reconstruction"></a></td><td><a href="https://github.com/tuunanet/rea-ski-or-die-reconstruction"><b>rea-ski-or-die-reconstruction</b></a><br><sub>tuunanet</sub></td><td>Ski or Die 的雪球大战，用 Rust + SDL2 重做（素材自备）</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Buyukcaglar/worms-united"><b>worms-united</b></a><br><sub>Buyukcaglar</sub></td><td>把 1996 年闭源 DOS 游戏《Worms United》通过静态重编译做成原生 64 位 Windows 程序。需要自备游戏。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/YuutaTsubasa/MarbleKnightsRecompiled"><b>MarbleKnightsRecompiled</b></a><br><sub>YuutaTsubasa</sub></td><td>把闭源的 Apple Arcade 游戏《Marble Knights》（Unity IL2CPP，iOS ARM64）静态重编译成原生 Windows 版本。需要自备游戏文件，不含任何游戏数据。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/saintiron82/macross30-recomp"><img src="https://opengraph.githubassets.com/1/saintiron82/macross30-recomp" width="160" alt="saintiron82/macross30-recomp"></a></td><td><a href="https://github.com/saintiron82/macross30-recomp"><b>macross30-recomp</b></a><br><sub>saintiron82</sub></td><td>把 2013 年 PS3 上的《Macross 30: Voices across the Galaxy》通过静态重编译做成 Windows 版。需要自备 ISO。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/Moxnatiy/OpenBattlefield2"><img src="https://raw.githubusercontent.com/Moxnatiy/OpenBattlefield2/master/docs/screenshots/menu-main.png" width="160" alt="Moxnatiy/OpenBattlefield2"></a></td><td><a href="https://github.com/Moxnatiy/OpenBattlefield2"><b>OpenBattlefield2</b></a><br><sub>Moxnatiy</sub></td><td>战地 2 引擎的 C++20 净室重写（读取你自己的游戏）</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/OpenRsG/GunZRs"><img src="https://raw.githubusercontent.com/OpenRsG/GunZRs/main/docs/media/menu.jpg" width="160" alt="OpenRsG/GunZRs"></a></td><td><a href="https://github.com/OpenRsG/GunZRs"><b>GunZRs</b></a><br><sub>OpenRsG</sub></td><td>GunZ：The Duel 用 Rust + Bevy 重生</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/OpenRCT2/OpenRCT2"><img src="https://github.com/user-attachments/assets/fa893cc8-1484-4751-94be-4ead00a6c8f9" width="160" alt="OpenRCT2/OpenRCT2"></a></td><td><a href="https://github.com/OpenRCT2/OpenRCT2"><b>OpenRCT2</b></a><br><sub>OpenRCT2</sub></td><td>开源版过山车大亨 2，在现代系统上继续运行</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/OpenMW/openmw"><img src="https://upload.wikimedia.org/wikipedia/commons/9/9e/OpenMW_with_example_suit_2.png" width="160" alt="OpenMW/openmw"></a></td><td><a href="https://github.com/OpenMW/openmw"><b>openmw</b></a><br><sub>OpenMW</sub></td><td>在现代开源引擎上玩晨风</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/commons/9/9e/OpenMW_with_example_suit_2.png">维基百科（© 版权方）</a></sub></td></tr>
<tr><td><a href="https://github.com/julianxhokaxhiu/FFNx"><img src="https://raw.githubusercontent.com/julianxhokaxhiu/FFNx/master/.screens/ff7.png" width="160" alt="julianxhokaxhiu/FFNx"></a></td><td><a href="https://github.com/julianxhokaxhiu/FFNx"><b>FFNx</b></a><br><sub>julianxhokaxhiu</sub></td><td>PC 版 FF7/FF8 的现代驱动与 Mod 平台</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/Interkarma/daggerfall-unity"><img src="https://github.com/Interkarma/daggerfall-unity/assets/10426244/4f176f9d-6332-47b3-a4d7-317ed8d6b38b" width="160" alt="Interkarma/daggerfall-unity"></a></td><td><a href="https://github.com/Interkarma/daggerfall-unity"><b>daggerfall-unity</b></a><br><sub>Interkarma</sub></td><td>用 Unity 重现的匕首雨（读取你自己的游戏数据）</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/scummvm/scummvm"><img src="https://www.scummvm.org/data/screenshots/prince/prince/prince_win_en_1_3_full.png" width="160" alt="scummvm/scummvm"></a></td><td><a href="https://github.com/scummvm/scummvm"><b>scummvm</b></a><br><sub>scummvm</sub></td><td>在几乎任何设备上玩经典点击冒险游戏</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/OpenRA/OpenRA"><img src="https://www.openra.net/images/news/20260222-generators.gif" width="160" alt="OpenRA/OpenRA"></a></td><td><a href="https://github.com/OpenRA/OpenRA"><b>OpenRA</b></a><br><sub>OpenRA</sub></td><td>为现代联机重建的经典命令与征服</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/perfect-dark-pc-port/perfect_dark"><img src="https://upload.wikimedia.org/wikipedia/en/3/32/Perfect_dark_box.jpg" width="160" alt="perfect-dark-pc-port/perfect_dark"></a></td><td><a href="https://github.com/perfect-dark-pc-port/perfect_dark"><b>perfect_dark</b></a><br><sub>perfect-dark-pc-port</sub></td><td>在 PC 上原生运行完美黑暗（ROM 自备）</td><td>否</td><td><sub><a href="https://upload.wikimedia.org/wikipedia/en/3/32/Perfect_dark_box.jpg">维基百科（© 版权方）</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/carlhako/keen-clone"><b>keen-clone</b></a><br><sub>carlhako</sub></td><td>用 REA + Ghidra 函数级还原的 Commander Keen 1 原生 Linux/SDL2 重实现</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/NathanKanaeru/samp-client-re"><b>samp-client-re</b></a><br><sub>NathanKanaeru</sub></td><td>用 REA/Ghidra 恢复架构的 SA-MP 0.3.DL-R1 clean-room 客户端重实现</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/openage/openage"><b>openage</b></a><br><sub>openage</sub></td><td>帝国时代 2 及其他 RTS 的开源引擎重实现</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/thepoprock/mudbrick"><b>mudbrick</b></a><br><sub>thepoprock</sub></td><td>从零开始、清洁室方式重写的免费开源浏览器版《文明2》（1996 年闭源经典）。用 TypeScript 写，MIT 协议。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/NostalgiaRealm/A2-Racer-4"><b>A2-Racer-4</b></a><br><sub>NostalgiaRealm</sub></td><td>闭源游戏《A2 赛车 4》（Davilex，2000）的浏览器和桌面移植版。游戏的 x86 代码被重编译成了 WebAssembly，菜单是手写重做的。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/pablocpas/OpenCMR2"><b>OpenCMR2</b></a><br><sub>pablocpas</sub></td><td>基于匹配反编译，把 2000 年闭源 PC 游戏《柯林麦克雷拉力赛 2.0》（Colin McRae Rally 2.0）做成现代多平台原生移植，用 SDL3 替换了老的 DirectX。需要自备游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Karlos-fr/fun-tracks-recomp-releases"><b>fun-tracks-recomp-releases</b></a><br><sub>Karlos-fr</sub></td><td>闭源 1997 年游戏《Fun Tracks》的反编译与重编译多平台（Windows、Android）发布。需要原版游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Mava-b/folklore-decomp"><b>folklore-decomp</b></a><br><sub>Mava-b</sub></td><td>把 2007 年 PS3 游戏《Folklore》静态重编译成可在 Windows 上原生运行的版本（支持 60 帧、超宽屏）</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/vahokif/I26"><b>I26</b></a><br><sub>vahokif</sub></td><td>用 Godot 从零重写的 1997 年汽车战斗游戏 Interstate &#x27;76，支持现代画面和多人联机。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/OpenReliant/openreliant"><img src="https://opengraph.githubassets.com/fb57741559b03427ef4d7964c66f66ce6d1414f53da1d5e6ef67f667d117b20b/OpenReliant/openreliant" width="160" alt="OpenReliant/openreliant"></a></td><td><a href="https://github.com/OpenReliant/openreliant"><b>openreliant</b></a><br><sub>OpenReliant</sub></td><td>用现代电脑玩 2000 年的太空战斗游戏《星际航线》：从零重写的引擎，使用你自己的游戏文件，支持高分辨率和模组。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/gminustwo/RondoRecomp"><img src="https://opengraph.githubassets.com/1/gminustwo/RondoRecomp" width="160" alt="gminustwo/RondoRecomp"></a></td><td><a href="https://github.com/gminustwo/RondoRecomp"><b>RondoRecomp</b></a><br><sub>gminustwo</sub></td><td>把经典的 PC Engine 游戏《恶魔城：血之轮回》静态重编译成原生 Windows 或 Linux 程序，你提供自己的光盘镜像即可。支持倒带、存档和 RetroAchievements。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/OpenIGI/OpenIGI"><b>OpenIGI</b></a><br><sub>OpenIGI</sub></td><td>用 C# 从零重写的 Project I.G.I. 和 I.G.I. 2 游戏引擎免费开源版。读取你自己正版游戏安装里的原版关卡和脚本，并加上现代渲染。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/horizon-rust/horizon"><img src="images/horizon-cover.jpg" width="160" alt="horizon-rust/horizon"></a></td><td><a href="https://github.com/horizon-rust/horizon"><b>horizon</b></a><br><sub>horizon-rust</sub></td><td>用 Rust 从零重写的 Minecraft Java 版 26.3 免费开源版。能打开你已有的世界并遵循相同规则，用数百个测试与原版对比验证。使用 REA 工具检查 Java 字节码。</td><td>✅ 是</td><td><sub>本仓库截图</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/open-conche/OpenConche"><b>OpenConche</b></a><br><sub>open-conche</sub></td><td>从零重写的免费开源引擎，能在现代电脑上运行那些闭源的巧克力商人经营游戏《Chocolatier》系列。你需要自己准备原版游戏资源。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/pedryvo/comanche3-decomp"><b>comanche3-decomp</b></a><br><sub>pedryvo</sub></td><td>对闭源DOS游戏《科曼奇3》做逆向工程，并用现代免费Rust从零重写了一个可玩的引擎。MVP已经能加载原版地形并飞行训练任务。需要自备游戏数据。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/oliverjessner/OpenEmperor"><b>OpenEmperor</b></a><br><sub>oliverjessner</sub></td><td>从零重写的开源《皇帝：龙之崛起》城市建造游戏引擎，用 C++20 和 SDL3 写的干净室重实现，优先支持苹果芯片 macOS。需要自己的原版游戏数据。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/JonathanDC64/Soulbrandt"><img src="https://opengraph.githubassets.com/1/JonathanDC64/Soulbrandt" width="160" alt="JonathanDC64/Soulbrandt"></a></td><td><a href="https://github.com/JonathanDC64/Soulbrandt"><b>Soulbrandt</b></a><br><sub>JonathanDC64</sub></td><td>把 2009 年 PS3 上的动作 RPG《Demon&#x27;s Souls》通过静态重编译做成原生 PC 版，不用模拟器就能跑。需要自备游戏。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/demerest/boogerman-pc"><b>boogerman-pc</b></a><br><sub>demerest</sub></td><td>把闭源的 Mega Drive 游戏《Boogerman》通过静态重编译做成原生 PC / Steam Deck 版。需要自备转储。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/slaterain/nv-rs"><b>nv-rs</b></a></td><td>用现代Rust从零重写闭源的辐射：新维加斯，尽量玩起来跟原版一模一样，但变成64位引擎。需要自己的游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

</details>


#### 资源提取与工具

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/Perfare/AssetStudio"><img src="https://opengraph.githubassets.com/1/Perfare/AssetStudio" width="160" alt="Perfare/AssetStudio"></a></td><td><a href="https://github.com/Perfare/AssetStudio"><b>AssetStudio</b></a><br><sub>Perfare</sub></td><td>浏览并导出 Unity 游戏资源</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/AssetRipper/AssetRipper"><img src="https://raw.githubusercontent.com/AssetRipper/AssetRipper/master/docs/articles/images/RunningOnMac/004.png" width="160" alt="AssetRipper/AssetRipper"></a></td><td><a href="https://github.com/AssetRipper/AssetRipper"><b>AssetRipper</b></a><br><sub>AssetRipper</sub></td><td>把 Unity 构建产物还原成可编辑的工程</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/ata4/disunity"><img src="https://opengraph.githubassets.com/1/ata4/disunity" width="160" alt="ata4/disunity"></a></td><td><a href="https://github.com/ata4/disunity"><b>disunity</b></a><br><sub>ata4</sub></td><td>早期的 Unity 资源文件探查工具</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/rodneypantonial/sims3-modernization"><b>sims3-modernization</b></a><br><sub>rodneypantonial</sub></td><td>让模拟人生 3 在新电脑上少卡顿、少崩溃</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/s-b-repo/nfsmw-2005-re"><b>nfsmw-2005-re</b></a><br><sub>s-b-repo</sub></td><td>《极品飞车：最高通缉》（2005 PC版）的逆向工程笔记和工具。记录闭源游戏内部如何运作，破解属性哈希，并包含示例模组。不包含游戏文件。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/touhou-reconstruction-factory"><img src="https://opengraph.githubassets.com/1/N0zoM1z0/touhou-reconstruction-factory" width="160" alt="N0zoM1z0/touhou-reconstruction-factory"></a></td><td><a href="https://github.com/N0zoM1z0/touhou-reconstruction-factory"><b>touhou-reconstruction-factory</b></a><br><sub>N0zoM1z0</sub></td><td>东方系列重建背后的智能体流水线</td><td>❔ 待验证</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/ladislav-zezula/CascLib"><img src="https://opengraph.githubassets.com/1/ladislav-zezula/CascLib" width="160" alt="ladislav-zezula/CascLib"></a></td><td><a href="https://github.com/ladislav-zezula/CascLib"><b>CascLib</b></a><br><sub>ladislav-zezula</sub></td><td>读取暴雪 CASC 游戏存档格式</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/PipeKnight/dirt3-apple-silicon-launcher"><b>dirt3-apple-silicon-launcher</b></a><br><sub>PipeKnight</sub></td><td>macOS compatibility launcher that runs the original 32-bit Intel Mac port of DiRT 3 Complete Edition on Apple silicon via mac32 dynamic recompilation. Requires an installed Mac copy, Rosetta and macOS 15 or later.</td><td>否</td><td><sub>—</sub></td></tr>
</table>

<a id="atlas-app"></a>

## 应用 / Electron / 桌面

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/storytold/photocraft"><img src="https://raw.githubusercontent.com/storytold/photocraft/main/docs/images/photocraft-demo.jpg" width="160" alt="storytold/photocraft"></a></td><td><a href="https://github.com/storytold/photocraft"><b>photocraft</b></a><br><sub>storytold</sub></td><td>有人从零重写了一个类似 Adobe Photoshop 的免费开源修图软件。用 Rust 写的，支持图层、蒙版、PSD 文件，但完全没用 Adobe 的代码。</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/pdfcraft"><b>pdfcraft</b></a><br><sub>storytold</sub></td><td>纯 Rust 洁净室 PDF 阅读与编辑器</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/filmcraft"><b>filmcraft</b></a><br><sub>storytold</sub></td><td>有人从零做了一个类似 Adobe Premiere Pro 的免费视频剪辑软件。用 Rust 写的，可以剪片子、加特效、调色，完全没用 Adobe 的代码。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/ruffle-rs/ruffle"><img src="https://repository-images.githubusercontent.com/183483988/fa5f20a5-0018-452c-adf9-9d70c9fe8253" width="160" alt="ruffle-rs/ruffle"></a></td><td><a href="https://github.com/ruffle-rs/ruffle"><b>ruffle</b></a><br><sub>ruffle-rs</sub></td><td>用 Rust 写的开源 Flash Player 模拟器，可以在现代浏览器和桌面上运行老的 Adobe Flash 内容。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/wordcraft"><b>wordcraft</b></a><br><sub>storytold</sub></td><td>纯 Rust 洁净室文字处理器</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/storytold/lightcraft"><img src="images/lightcraft-card.jpg" width="160" alt="storytold/lightcraft"></a></td><td><a href="https://github.com/storytold/lightcraft"><b>lightcraft</b></a><br><sub>storytold</sub></td><td>从零重写的类似 Adobe Lightroom 的照片管理和 RAW 冲印工具。纯 Rust 实现，用来整理和编辑照片，完全没用 Adobe 的代码。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/dail8859/NotepadNext"><img src="https://repository-images.githubusercontent.com/224468265/85a97400-96c9-11eb-9836-e8abb8e901b9" width="160" alt="dail8859/NotepadNext"></a></td><td><a href="https://github.com/dail8859/NotepadNext"><b>NotepadNext</b></a><br><sub>dail8859</sub></td><td>跨平台开源重写的经典文本编辑器 Notepad++。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/storytold/vectorcraft"><img src="images/vectorcraft-card.jpg" width="160" alt="storytold/vectorcraft"></a></td><td><a href="https://github.com/storytold/vectorcraft"><b>vectorcraft</b></a><br><sub>storytold</sub></td><td>从零重写的类似 Adobe Illustrator 的矢量绘图工具。纯 Rust 实现，可以画海报、Logo、插画，完全没用 Adobe 的代码。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/captbaritone/webamp"><img src="https://raw.githubusercontent.com/captbaritone/webamp/master/packages/webamp-demo/images/preview.png" width="160" alt="captbaritone/webamp"></a></td><td><a href="https://github.com/captbaritone/webamp"><b>webamp</b></a><br><sub>captbaritone</sub></td><td>基于网页的开源重写版经典音乐播放器 Winamp 2。</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/effectcraft"><b>effectcraft</b></a><br><sub>storytold</sub></td><td>从零重写的类似 Adobe After Effects 的动效和视觉特效软件。用 Rust 写的，可以做动画标题和合成，完全没用 Adobe 的代码。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/cadcraft"><b>cadcraft</b></a><br><sub>storytold</sub></td><td>从零重写的类似 AutoCAD 的 CAD 制图软件。纯 Rust 实现。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/gridcraft"><b>gridcraft</b></a><br><sub>storytold</sub></td><td>有人从零做了一个类似 Excel 的免费电子表格软件。用 Rust 写的。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/figcraft"><b>figcraft</b></a><br><sub>storytold</sub></td><td>有人从零做了一个类似 Figma 的免费界面设计和原型工具。用 Rust 写的。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/designcraft"><b>designcraft</b></a><br><sub>storytold</sub></td><td>从零重写的类似 Adobe InDesign 的排版出版工具。纯 Rust 实现。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/deckcraft"><b>deckcraft</b></a><br><sub>storytold</sub></td><td>从零重写的类似 PowerPoint 的演示文稿软件。用 Rust 写的，做幻灯片不用微软的代码。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+32)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/soundcraft"><b>soundcraft</b></a><br><sub>storytold</sub></td><td>从零重写的类似 Pro Tools 的数字音频工作站。纯 Rust 实现。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/electron/asar"><img src="images/asar-terminal.png" width="160" alt="electron/asar"></a></td><td><a href="https://github.com/electron/asar"><b>asar</b></a><br><sub>electron</sub></td><td>打包、解包 Electron 应用里的归档</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Caho1/open-claude-ui"><b>open-claude-ui</b></a><br><sub>Caho1</sub></td><td>用 REA 深度拆解并高保真还原 Claude 桌面端 UI 组件与交互物理</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/GLinnik21/plx-native"><img src="https://raw.githubusercontent.com/GLinnik21/plx-native/main/docs/screenshots/home.jpg" width="160" alt="GLinnik21/plx-native"></a></td><td><a href="https://github.com/GLinnik21/plx-native"><b>plx-native</b></a><br><sub>GLinnik21</sub></td><td>LG 电视上更快的原生 Plex 客户端</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/calfonso/rusternetes"><b>rusternetes</b></a><br><sub>calfonso</sub></td><td>有人用 Rust 语言从零重写了 Kubernetes（现在大多数云应用都靠它跑），不是套原来的 Go 代码，而是自己全部实现，已经通过了大部分官方兼容性测试。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/ruvnet/open-claude-code"><img src="https://opengraph.githubassets.com/2dc114b57310b94d39a13829b0f33da68e8640012e263fd2c8a71ca1c7acd1f8/ruvnet/open-claude-code" width="160" alt="ruvnet/open-claude-code"></a></td><td><a href="https://github.com/ruvnet/open-claude-code"><b>open-claude-code</b></a><br><sub>ruvnet</sub></td><td>每天更新的、逆向工程并洁净室重写的 Anthropic Claude Code 命令行工具开源版。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/michaelshimeles/terminal-rs"><img src="https://raw.githubusercontent.com/michaelshimeles/terminal-rs/master/docs/img/overview.png" width="160" alt="michaelshimeles/terminal-rs"></a></td><td><a href="https://github.com/michaelshimeles/terminal-rs"><b>terminal-rs</b></a><br><sub>michaelshimeles</sub></td><td>Rust 写的彭博风格交易终端</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/fabox-os/Pro-Wave"><b>Pro-Wave</b></a><br><sub>fabox-os</sub></td><td>从零用纯 Rust 重写了一个类似 Apple Logic Pro 的免费开源音乐制作软件（DAW）。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/AlienTechSoftware/notecraft"><b>notecraft</b></a><br><sub>AlienTechSoftware</sub></td><td>从零重写的开源微软 OneNote 替代品，用纯 Rust 做的干净室重实现。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Xiangyu-CAS/rea-capcut"><b>rea-capcut</b></a><br><sub>Xiangyu-CAS</sub></td><td>用 REA 研究剪映后重做的开源离线剪辑软件</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/michaelshimeles/rec-rs"><img src="https://raw.githubusercontent.com/michaelshimeles/rec-rs/main/docs/screenshots/main.png" width="160" alt="michaelshimeles/rec-rs"></a></td><td><a href="https://github.com/michaelshimeles/rec-rs"><b>rec-rs</b></a><br><sub>michaelshimeles</sub></td><td>Rust 写的 macOS 快速录屏工具，参照 OBS 设计</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/michaelshimeles/sketch"><img src="https://raw.githubusercontent.com/michaelshimeles/sketch/main/docs/screenshots/app_demo.png" width="160" alt="michaelshimeles/sketch"></a></td><td><a href="https://github.com/michaelshimeles/sketch"><b>sketch</b></a><br><sub>michaelshimeles</sub></td><td>Rust 写的无限设计画布，研究 Paper 后重建</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/Berny23/slingshot-animals-recomp"><img src="images/Berny23-slingshot-animals-recomp-og.png" width="160" alt="Berny23/slingshot-animals-recomp"></a></td><td><a href="https://github.com/Berny23/slingshot-animals-recomp"><b>slingshot-animals-recomp</b></a><br><sub>Berny23</sub></td><td>把经典的安卓《愤怒的小鸟》系列游戏重新编译成能在现代电脑、手机甚至 Switch 自制系统上直接运行的版本。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/lxistired/ledger-reborn"><img src="https://raw.githubusercontent.com/lxistired/ledger-reborn/main/docs/screenshots/accounting.png" width="160" alt="lxistired/ledger-reborn"></a></td><td><a href="https://github.com/lxistired/ledger-reborn"><b>ledger-reborn</b></a><br><sub>lxistired</sub></td><td>本地优先的记账应用，参照 QuickBooks Mac 版</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/LilZeeCN/zee-rp"><img src="https://raw.githubusercontent.com/LilZeeCN/zee-rp/main/examples/screenshot/source.png" width="160" alt="LilZeeCN/zee-rp"></a></td><td><a href="https://github.com/LilZeeCN/zee-rp"><b>zee-rp</b></a><br><sub>LilZeeCN</sub></td><td>用命令行或 MCP 读写 Axure RP 原型文件</td><td>❔ 待验证</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/daijro/paint.rs"><b>paint.rs</b></a><br><sub>daijro</sub></td><td>从零重写的开源 Paint.NET 替代品，用 Rust 做的干净室重实现，支持 Windows、macOS、Linux 和网页。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/aliasfoxkde/FireCraft"><b>FireCraft</b></a><br><sub>aliasfoxkde</sub></td><td>从零重写的开源 Adobe Fireworks 替代品，用纯 Rust 做的干净室重实现。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/cudanexus/vd-streamer-linux"><img src="https://opengraph.githubassets.com/1/cudanexus/vd-streamer-linux" width="160" alt="cudanexus/vd-streamer-linux"></a></td><td><a href="https://github.com/cudanexus/vd-streamer-linux"><b>vd-streamer-linux</b></a><br><sub>cudanexus</sub></td><td>把 Linux 桌面串流到 Quest、Pico 头显</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Dicklesworthstone/frankentorch"><b>frankentorch</b></a><br><sub>Dicklesworthstone</sub></td><td>从零用安全的 Rust 重写了一个和 PyTorch 行为完全一样的机器学习库，包括梯度计算，还加了确定性与耐久性功能。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/iammukeshm/hexgrab"><img src="https://opengraph.githubassets.com/1/iammukeshm/hexgrab" width="160" alt="iammukeshm/hexgrab"></a></td><td><a href="https://github.com/iammukeshm/hexgrab"><b>hexgrab</b></a><br><sub>iammukeshm</sub></td><td>迷你 Windows 取色器，从 PowerToys 二进制研究而来</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/az9713/wispr-flow-rea-teardown"><img src="https://img.youtube.com/vi/FnB9tHKBJXQ/maxresdefault.jpg" width="160" alt="az9713/wispr-flow-rea-teardown"></a></td><td><a href="https://github.com/az9713/wispr-flow-rea-teardown"><b>wispr-flow-rea-teardown</b></a><br><sub>az9713</sub></td><td>拆解 Wispr Flow 语音管线，附 64 行重写版</td><td>✅ 是</td><td><sub><a href="https://img.youtube.com/vi/FnB9tHKBJXQ/maxresdefault.jpg">视频封面</a></sub></td></tr>
<tr><td><a href="https://github.com/monatis/okur"><img src="images/okur-card.png" width="160" alt="monatis/okur"></a></td><td><a href="https://github.com/monatis/okur"><b>okur</b></a><br><sub>monatis</sub></td><td>从零重写的开源屏幕阅读器，行为像 JAWS，通过观察 JAWS 的语音输出来实现。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ripleyXLR8/basecraft"><b>basecraft</b></a><br><sub>ripleyXLR8</sub></td><td>用纯 Rust 从零重写了一个类似闭源软件 FileMaker Pro 26 的免费开源数据库工具，能读写真正的 .fmp12 文件。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/AdamLinCodes/AdamTerm"><img src="https://raw.githubusercontent.com/AdamLinCodes/AdamTerm/main/docs/adamterm.png" width="160" alt="AdamLinCodes/AdamTerm"></a></td><td><a href="https://github.com/AdamLinCodes/AdamTerm"><b>AdamTerm</b></a><br><sub>AdamLinCodes</sub></td><td>研究 Ghostty 后做出的极简 macOS 终端</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/KarlssonChristoffer/DiskLens"><img src="https://opengraph.githubassets.com/1/KarlssonChristoffer/DiskLens" width="160" alt="KarlssonChristoffer/DiskLens"></a></td><td><a href="https://github.com/KarlssonChristoffer/DiskLens"><b>DiskLens</b></a><br><sub>KarlssonChristoffer</sub></td><td>像 WinDirStat 一样看清 Windows 11 磁盘被什么占满</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/sickpyramid/ReaFuse"><img src="https://opengraph.githubassets.com/1/sickpyramid/ReaFuse" width="160" alt="sickpyramid/ReaFuse"></a></td><td><a href="https://github.com/sickpyramid/ReaFuse"><b>ReaFuse</b></a><br><sub>sickpyramid</sub></td><td>借助 REA 把两个 JS/TS 项目融合成一个</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/laaielichter/Reverseport"><img src="https://raw.githubusercontent.com/laaielichter/Reverseport/main/docs/assets/demo.gif" width="160" alt="laaielichter/Reverseport"></a></td><td><a href="https://github.com/laaielichter/Reverseport"><b>Reverseport</b></a><br><sub>laaielichter</sub></td><td>把逆向成果移植到 Godot、Unity、Unreal 或 three.js</td><td>❔ 待验证</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/chilliesdev/fmseasonhub-re"><b>fmseasonhub-re</b></a><br><sub>chilliesdev</sub></td><td>用 REA 拆解 FM Season Hub 应用的分析笔记</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/glauberlima/open-scrantic"><b>open-scrantic</b></a><br><sub>glauberlima</sub></td><td>用 REA 逆向并重写的 1992 年 Johnny Castaway 屏保（Rust）</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/pingw33n/OpenRB-338"><img src="https://opengraph.githubassets.com/6166b208fd77e37c32d866e3e3abc15bd2f5860ee0a7fbb76c35044d9273a56f/pingw33n/OpenRB-338" width="160" alt="pingw33n/OpenRB-338"></a></td><td><a href="https://github.com/pingw33n/OpenRB-338"><b>OpenRB-338</b></a><br><sub>pingw33n</sub></td><td>从零重写的免费开源版 ReBirth RB-338，可以用虚拟的 TB-303 和鼓机做酸性浩室音乐</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/OpenMaker-Dev/openmaker"><img src="https://raw.githubusercontent.com/OpenMaker-Dev/openmaker/main/docs/assets/openmaker-logo.svg" width="160" alt="OpenMaker-Dev/openmaker"></a></td><td><a href="https://github.com/OpenMaker-Dev/openmaker"><b>openmaker</b></a><br><sub>OpenMaker-Dev</sub></td><td>一个免费开源的闭源Claris FileMaker Pro数据库应用的洁净室Rust重写。可以打开.fmp12文件并与FileMaker Server配合使用。</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/AgentJim26/Rested-RE"><b>Rested-RE</b></a></td><td>闭源 macOS REST 客户端 Rested 2.7.1 的清洁室重构笔记。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

</details>


<a id="atlas-protocol"></a>

## 协议 / 硬件

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/mitmproxy/mitmproxy"><img src="https://mitmproxy.org/screenshot.png" width="160" alt="mitmproxy/mitmproxy"></a></td><td><a href="https://github.com/mitmproxy/mitmproxy"><b>mitmproxy</b></a><br><sub>mitmproxy</sub></td><td>实时查看和修改 HTTPS 流量</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/a-funk/open-appleremote"><img src="https://opengraph.githubassets.com/1/a-funk/open-appleremote" width="160" alt="a-funk/open-appleremote"></a></td><td><a href="https://github.com/a-funk/open-appleremote"><b>open-appleremote</b></a><br><sub>a-funk</sub></td><td>在 Linux 上用第一代 Siri 遥控器，连手势也支持</td><td>❔ 待验证</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/Slyvan25/OpenGHub"><img src="https://raw.githubusercontent.com/Slyvan25/OpenGHub/master/docs/screenshots/devices.png" width="160" alt="Slyvan25/OpenGHub"></a></td><td><a href="https://github.com/Slyvan25/OpenGHub"><b>OpenGHub</b></a><br><sub>Slyvan25</sub></td><td>在 Linux 上不用 G HUB 也能控制罗技外设</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/EndLess728/MiTV-Remote"><b>MiTV-Remote</b></a><br><sub>EndLess728</sub></td><td>在 Mac、安卓、iPhone 上用 Wi-Fi 遥控小米电视</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/B-Howell/soundconnect-desktop"><b>soundconnect-desktop</b></a><br><sub>B-Howell</sub></td><td>在 Windows 桌面上控制索尼蓝牙耳机</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/squirelworks/Graal_analysis"><b>Graal_analysis</b></a><br><sub>squirelworks</sub></td><td>对老牌在线游戏《Graal》的详细逆向工程笔记，涵盖网络协议、文件格式、NPC脚本语言和客户端内部机制。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ethanntann/massage-chair-mcp"><b>massage-chair-mcp</b></a><br><sub>ethanntann</sub></td><td>逆向了闭源的 OSIM uDiva3 按摩椅蓝牙协议，做成 MCP 服务器，让 AI 智能体可以控制这把椅子。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/postlund/pyatv"><img src="https://opengraph.githubassets.com/1/postlund/pyatv" width="160" alt="postlund/pyatv"></a></td><td><a href="https://github.com/postlund/pyatv"><b>pyatv</b></a><br><sub>postlund</sub></td><td>用 Python 控制 Apple TV 和 AirPlay 设备</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/wireshark/wireshark"><img src="images/wireshark-gui.png" width="160" alt="wireshark/wireshark"></a></td><td><a href="https://github.com/wireshark/wireshark"><b>wireshark</b></a><br><sub>wireshark</sub></td><td>看清网络上的每一个数据包</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/secdev/scapy"><b>scapy</b></a><br><sub>secdev</sub></td><td>用 Python 构造、捕获和解析数据包的库，常用于网络协议逆向与测试。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

<a id="atlas-firmware"></a>

## 固件 / 驱动

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/ReFirmLabs/binwalk"><img src="https://raw.githubusercontent.com/ReFirmLabs/binwalk/master/images/output.png" width="160" alt="ReFirmLabs/binwalk"></a></td><td><a href="https://github.com/ReFirmLabs/binwalk"><b>binwalk</b></a><br><sub>ReFirmLabs</sub></td><td>找出并提取固件镜像里藏着的东西</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/qilingframework/qiling"><img src="https://raw.githubusercontent.com/qilingframework/theme.qiling.io/master/source/img/fuzzer.jpg?raw=true" width="160" alt="qilingframework/qiling"></a></td><td><a href="https://github.com/qilingframework/qiling"><b>qiling</b></a><br><sub>qilingframework</sub></td><td>跨系统、跨 CPU 模拟并插桩二进制</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/LongSoft/UEFITool"><b>UEFITool</b></a><br><sub>LongSoft</sub></td><td>UEFI 固件镜像查看与编辑工具。新引擎的编辑功能仍未完成。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/QuixiAI/nvdriver"><img src="images/nvdriver.png" width="160" alt="nvdriver"></a></td><td><a href="https://github.com/QuixiAI/nvdriver"><b>nvdriver</b></a></td><td>用 Rust 写的开源 Linux 内核 NVIDIA 显卡驱动，从闭源驱动逆向而来（借助 AI 和 REA）。可直接替代官方驱动使用。</td><td>✅ 是</td><td><sub>本仓库截图</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/chipsec/chipsec"><b>chipsec</b></a><br><sub>chipsec</sub></td><td>用于评估 Intel/AMD 平台固件、BIOS 与 UEFI 安全性的分析框架。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/attify/firmware-analysis-toolkit">预览暂不可用 · 查看原项目</a></td><td><a href="https://github.com/attify/firmware-analysis-toolkit"><b>firmware-analysis-toolkit</b></a><br><sub>attify</sub></td><td>模拟运行物联网固件，安全地研究它</td><td>否</td><td><sub><a href="https://github.com/attify/firmware-analysis-toolkit">仓库卡片</a></sub></td></tr>
<tr><td><a href="https://github.com/travisgoodspeed/md380tools">预览暂不可用 · 查看原项目</a></td><td><a href="https://github.com/travisgoodspeed/md380tools"><b>md380tools</b></a><br><sub>travisgoodspeed</sub></td><td>TYT MD-380 对讲机的自制固件补丁</td><td>否</td><td><sub><a href="https://github.com/travisgoodspeed/md380tools">仓库卡片</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/iampaulc/lumix-upd-toolkit"><b>Lumix UPD Toolkit</b></a></td><td>一个命令行工具，用来解密、解包并完整反编译松下 Lumix 相机的闭源固件，方便研究和改装。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/grisuno/VSL-DSP"><img src="https://opengraph.githubassets.com/1/grisuno/VSL-DSP" width="160" alt="grisuno/VSL-DSP"></a></td><td><a href="https://github.com/grisuno/VSL-DSP"><b>VSL-DSP</b></a><br><sub>grisuno</sub></td><td>PreSonus AudioBox VSL 声卡的 Linux 内核模块</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/ghidraninja/game-and-watch-backup"><img src="https://img.youtube.com/vi/-MzmoEFs0bQ/maxresdefault.jpg" width="160" alt="ghidraninja/game-and-watch-backup"></a></td><td><a href="https://github.com/ghidraninja/game-and-watch-backup"><b>game-and-watch-backup</b></a><br><sub>ghidraninja</sub></td><td>备份并恢复你自己的 Game &amp; Watch 固件</td><td>否</td><td><sub><a href="https://img.youtube.com/vi/-MzmoEFs0bQ/maxresdefault.jpg">视频封面</a></sub></td></tr>
<tr><td><a href="https://github.com/onekey-sec/unblob"><img src="images/unblob-terminal.png" width="160" alt="onekey-sec/unblob"></a></td><td><a href="https://github.com/onekey-sec/unblob"><b>unblob</b></a><br><sub>onekey-sec</sub></td><td>递归解包几乎所有固件和容器格式</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/nicolvus/a6000-fw-decomp"><b>a6000-fw-decomp</b></a><br><sub>nicolvus</sub></td><td>用 REA 和 Ghidra 拆索尼 A6000 相机固件</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/mwdmwd/sc26re"><img src="https://opengraph.githubassets.com/74949174984222a78faaa819af4b7e2ef4275ea8b59fcd9ba4cb250b2f0d1bde/mwdmwd/sc26re" width="160" alt="mwdmwd/sc26re"></a></td><td><a href="https://github.com/mwdmwd/sc26re"><b>sc26re</b></a><br><sub>mwdmwd</sub></td><td>尝试从零重写 2026 年 Steam 手柄官方固件的实验性开源固件，附带逆向工具。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
</table>

<a id="atlas-security"></a>

## 安全 / 评测

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/morluto/rea/discussions/2254"><img src="images/rea-discussion-2254.png" width="160" alt="REA discussion #2254"></a></td><td><a href="https://github.com/morluto/rea/discussions/2254"><b>REA discussion #2254</b></a></td><td>分析去符号的 bzip2，并对照真实构建验证</td><td>✅ 是</td><td><sub>本仓库截图</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RyanDFIR/hindsight"><b>hindsight</b></a><br><sub>RyanDFIR</sub></td><td>Browser-forensics parser that correlates Chromium and Firefox profile artifacts into timelines and exportable reports.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/doyensec/electronegativity"><b>electronegativity</b></a><br><sub>doyensec</sub></td><td>Archived Electron static-analysis scanner for security misconfigurations and anti-patterns.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/doyensec/ElectroNG"><b>ElectroNG</b></a><br><sub>doyensec</sub></td><td>Open-source successor to Electronegativity for auditing Electron security configurations and implementation patterns.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/UnknownHacker1/rea-groundtruth"><img src="https://opengraph.githubassets.com/1/UnknownHacker1/rea-groundtruth" width="160" alt="UnknownHacker1/rea-groundtruth"></a></td><td><a href="https://github.com/UnknownHacker1/rea-groundtruth"><b>rea-groundtruth</b></a><br><sub>UnknownHacker1</sub></td><td>拿真实源码检验 REA 的分析报告</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/az9713/REA-demo"><img src="https://opengraph.githubassets.com/1/az9713/REA-demo" width="160" alt="az9713/REA-demo"></a></td><td><a href="https://github.com/az9713/REA-demo"><b>REA-demo</b></a><br><sub>az9713</sub></td><td>让 REA 分析它自己，附可证伪的预测</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/NullLabTests/OpenBSD_netcat_REA"><img src="https://raw.githubusercontent.com/NullLabTests/OpenBSD_netcat_REA/main/assets/rea-pipeline.png" width="160" alt="NullLabTests/OpenBSD_netcat_REA"></a></td><td><a href="https://github.com/NullLabTests/OpenBSD_netcat_REA"><b>OpenBSD_netcat_REA</b></a><br><sub>NullLabTests</sub></td><td>用 REA + Ghidra 静态分析 netcat-openbsd</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/pablodiazjorge/rea-lab"><img src="https://opengraph.githubassets.com/1/pablodiazjorge/rea-lab" width="160" alt="pablodiazjorge/rea-lab"></a></td><td><a href="https://github.com/pablodiazjorge/rea-lab"><b>rea-lab</b></a><br><sub>pablodiazjorge</sub></td><td>Windows + Ghidra 练习题和预注册的 REA 评测</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ljagiello/ctf-skills"><b>ctf-skills</b></a><br><sub>ljagiello</sub></td><td>CTF agent skills for reversing and related challenge categories, with challenge routing and reproducible writeups.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/MobSF/Mobile-Security-Framework-MobSF"><b>Mobile-Security-Framework-MobSF</b></a><br><sub>MobSF</sub></td><td>Automated mobile application security assessment workbench with static and dynamic analysis; not a source-reconstruction engine.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
</table>

<a id="atlas-tooling"></a>

## 逆向工具

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td>—</td><td><a href="https://github.com/morluto/rea"><b>rea</b></a><br><sub>morluto</sub></td><td>Evidence-oriented CLI and MCP toolkit for native, Android, JavaScript/Electron and firmware analysis; third-party engines are separate.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/NationalSecurityAgency/ghidra"><img src="images/ghidra-gui.png" width="160" alt="NationalSecurityAgency/ghidra"></a></td><td><a href="https://github.com/NationalSecurityAgency/ghidra"><b>ghidra</b></a><br><sub>NationalSecurityAgency</sub></td><td>NSA 开源的免费反编译/反汇编套件</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ChromeDevTools/chrome-devtools-mcp"><b>chrome-devtools-mcp</b></a><br><sub>ChromeDevTools</sub></td><td>Official Chrome DevTools integration for agent-driven browser inspection, network debugging, performance traces and automation.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/WerWolv/ImHex"><img src="images/imhex-gui.png" width="160" alt="WerWolv/ImHex"></a></td><td><a href="https://github.com/WerWolv/ImHex"><b>ImHex</b></a><br><sub>WerWolv</sub></td><td>带模式语言、能帮你解析结构的十六进制编辑器</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/storytold/craft-anything"><b>craft-anything</b></a><br><sub>storytold</sub></td><td>面向网站、应用与游戏的 Rust 逆向分析和 AI 重建工作台，提供 CLI/MCP；处于早期 Alpha，部分动态分析与代理集成尚未充分验证。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/zhaoxuya520/reverse-skill"><b>reverse-skill</b></a><br><sub>zhaoxuya520</sub></td><td>Agent skill router and playbooks for Android, native binaries, JavaScript, CTF and firmware, with evidence and reporting workflows.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/microsoft/playwright-mcp"><b>playwright-mcp</b></a><br><sub>microsoft</sub></td><td>Official Playwright MCP server for structured accessibility-based browser interaction and exploratory testing.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/iBotPeaches/Apktool"><img src="images/apktool-terminal.png" width="160" alt="iBotPeaches/Apktool"></a></td><td><a href="https://github.com/iBotPeaches/Apktool"><b>Apktool</b></a><br><sub>iBotPeaches</sub></td><td>解包、阅读并重新打包安卓 APK</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td><a href="https://github.com/icsharpcode/ILSpy"><img src="https://opengraph.githubassets.com/1/icsharpcode/ILSpy" width="160" alt="icsharpcode/ILSpy"></a></td><td><a href="https://github.com/icsharpcode/ILSpy"><b>ILSpy</b></a><br><sub>icsharpcode</sub></td><td>把任意 .NET 程序集还原成 C#</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/radareorg/radare2"><img src="https://raw.githubusercontent.com/radareorg/radare2/master/doc/images/shot.png" width="160" alt="radareorg/radare2"></a></td><td><a href="https://github.com/radareorg/radare2"><b>radare2</b></a><br><sub>radareorg</sub></td><td>可脚本化的命令行逆向框架</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/rizinorg/cutter"><img src="https://raw.githubusercontent.com/rizinorg/cutter/dev/docs/source/images/screenshot.png" width="160" alt="rizinorg/cutter"></a></td><td><a href="https://github.com/rizinorg/cutter"><b>cutter</b></a><br><sub>rizinorg</sub></td><td>基于 Rizin 的友好逆向图形界面</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/microsoft/playwright-cli"><b>playwright-cli</b></a><br><sub>microsoft</sub></td><td>Playwright command-line browser actions and reusable agent skills for screenshots, selectors, recordings and testing.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Gallopsled/pwntools"><b>pwntools</b></a><br><sub>Gallopsled</sub></td><td>Python framework for CTF experiments and binary-analysis automation; component licenses vary.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/mrexodia/ida-pro-mcp"><img src="https://img.youtube.com/vi/iFxNuk3kxhk/0.jpg" width="160" alt="mrexodia/ida-pro-mcp"></a></td><td><a href="https://github.com/mrexodia/ida-pro-mcp"><b>ida-pro-mcp</b></a><br><sub>mrexodia</sub></td><td>IDA Pro MCP 桥接；上游现推荐使用 Hex-Rays 官方 HexRaysSA/ida-mcp。</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/LaurieWired/GhidraMCP"><img src="https://github.com/user-attachments/assets/4986d702-be3f-4697-acce-aea55cd79ad3" width="160" alt="LaurieWired/GhidraMCP"></a></td><td><a href="https://github.com/LaurieWired/GhidraMCP"><b>GhidraMCP</b></a><br><sub>LaurieWired</sub></td><td>一个桥接工具，让 AI 助手（比如 Claude）能直接控制免费的逆向工具 Ghidra。AI 可以帮你反编译程序、给函数改名、分析二进制文件。</td><td>否</td><td><sub>项目 README</sub></td></tr>
</table>

<details>
<summary>查看该分类全部项目 (+145)</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/dnSpyEx/dnSpy"><img src="https://raw.githubusercontent.com/dnSpyEx/dnSpy/master/images/debug-animated.gif" width="160" alt="dnSpyEx/dnSpy"></a></td><td><a href="https://github.com/dnSpyEx/dnSpy"><b>dnSpy</b></a><br><sub>dnSpyEx</sub></td><td>无需源码即可调试和修改 .NET 程序集</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/pwndbg/pwndbg"><b>pwndbg</b></a><br><sub>pwndbg</sub></td><td>GDB and LLDB extension for low-level debugging and reverse engineering; LLDB support is still early-stage.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/unicorn-engine/unicorn"><b>unicorn</b></a><br><sub>unicorn-engine</sub></td><td>Multi-architecture CPU emulation framework for isolated code execution, instrumentation and reverse-engineering experiments.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/angr/angr">预览暂不可用 · 查看原项目</a></td><td><a href="https://github.com/angr/angr"><b>angr</b></a><br><sub>angr</sub></td><td>在 Python 里做符号执行和二进制分析</td><td>否</td><td><sub><a href="https://github.com/angr/angr">仓库卡片</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/capstone-engine/capstone"><b>capstone</b></a><br><sub>capstone-engine</sub></td><td>多架构反汇编框架，常被逆向工具作为底层引擎使用。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/SimoneAvogadro/android-reverse-engineering-skill"><b>android-reverse-engineering-skill</b></a><br><sub>SimoneAvogadro</sub></td><td>Android static-analysis skill for APK/XAPK/JAR/AAR inspection, Kotlin metadata recovery and HTTP API documentation.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/avast/retdec"><img src="https://user-images.githubusercontent.com/20342097/35865940-2288d66a-0b56-11e8-9a92-d154b7111053.png" width="160" alt="avast/retdec"></a></td><td><a href="https://github.com/avast/retdec"><b>retdec</b></a><br><sub>avast</sub></td><td>把多种架构的机器码反编译成 C</td><td>否</td><td><sub>维护者发布</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/WebAssembly/wabt"><b>wabt</b></a><br><sub>WebAssembly</sub></td><td>WebAssembly toolkit for binary/text conversion, validation, disassembly, interpretation and C translation.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/qybaihe/bla"><img src="images/bla-og.png" width="160" alt="qybaihe/bla"></a></td><td><a href="https://github.com/qybaihe/bla"><b>bla</b></a><br><sub>qybaihe</sub></td><td>给软件构建产物加上诱饵和噪声，让 AI 逆向工具浪费大量 token，程序本身运行完全一样。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/albertan017/LLM4Decompile"><b>LLM4Decompile</b></a><br><sub>albertan017</sub></td><td>基于 LLM 的二进制反编译研究模型与工具（开源权重）。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/androguard/androguard"><b>androguard</b></a><br><sub>androguard</sub></td><td>Python framework for APK/DEX structure and cross-reference analysis; development-branch capabilities may differ from PyPI releases.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/bethington/ghidra-mcp"><img src="https://opengraph.githubassets.com/644e077ce9f66c8c04b0eb062e65f17bc2869f1f79bcf2ae86302fa537cc8e5a/bethington/ghidra-mcp" width="160" alt="bethington/ghidra-mcp"></a></td><td><a href="https://github.com/bethington/ghidra-mcp"><b>ghidra-mcp</b></a><br><sub>bethington</sub></td><td>给 AI 代理提供 200 多个工具的 MCP 服务器，让它们能在 Ghidra 里做逆向工程。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/mandiant/capa"><img src="https://raw.githubusercontent.com/mandiant/capa/master/doc/img/capa_web_explorer.png" width="160" alt="mandiant/capa"></a></td><td><a href="https://github.com/mandiant/capa"><b>capa</b></a><br><sub>mandiant</sub></td><td>问一个程序“你能干什么”，得到映射到 ATT&amp;CK 的答案</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/aicodeking/leanrea"><b>leanrea</b></a><br><sub>aicodeking</sub></td><td>轻量 skill，替代 REA 的 MCP 层，让 agent 直接调用 CLI 工具</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/alphaSeclab/awesome-reverse-engineering"><b>awesome-reverse-engineering</b></a><br><sub>alphaSeclab</sub></td><td>覆盖主流平台与领域的大型逆向工程工具与资源精选列表。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/elripalda/RecompLauncher"><b>RecompLauncher</b></a></td><td>一个启动器，能一站式查找、安装、更新和游玩各种 PC 重编译项目。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/rizinorg/rizin"><img src="https://rizin.re/images/rizin_preview.png" width="160" alt="rizinorg/rizin"></a></td><td><a href="https://github.com/rizinorg/rizin"><b>rizin</b></a><br><sub>rizinorg</sub></td><td>源自 radare2 的 UNIX 风格逆向框架</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/mandiant/flare-floss"><img src="images/floss-terminal.png" width="160" alt="mandiant/flare-floss"></a></td><td><a href="https://github.com/mandiant/flare-floss"><b>flare-floss</b></a><br><sub>mandiant</sub></td><td>把恶意软件里隐藏、混淆的字符串挖出来</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/SubmitGame/awesome-decomp-games"><b>awesome-decomp-games</b></a><br><sub>SubmitGame</sub></td><td>评级并自动刷新的游戏反编译、静态重编译、源码移植与引擎重制列表</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/j4k0xb/webcrack"><b>webcrack</b></a><br><sub>j4k0xb</sub></td><td>JavaScript deobfuscation and bundle-unpacking tool for supported obfuscator.io, webpack and Browserify patterns.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/zinja-coder/jadx-ai-mcp"><b>jadx-ai-mcp</b></a><br><sub>zinja-coder</sub></td><td>JADX 的 MCP 插件，让 AI Agent 反编译并浏览 Android APK / DEX。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/morluto/awesome-reverse-engineering"><b>awesome-reverse-engineering</b></a><br><sub>morluto</sub></td><td>逆向工具与学习资源的精选入门列表（二进制、应用、固件、格式、协议）。由 REA 作者维护。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/P4nda0s/reverse-skills"><b>reverse-skills</b></a><br><sub>P4nda0s</sub></td><td>Skills for interpreting IDA exports, recovering symbols and structures, and Frida/Unicorn-assisted analysis; MIT is claimed only in the README.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/cranebeaker/coop-anything"><b>coop-anything</b></a><br><sub>cranebeaker</sub></td><td>用 REA 调查入口，为单机游戏添加合作模式的 MCP 服务器与技能</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/R0Y00/Xbox2Windows"><b>Xbox2Windows</b></a><br><sub>R0Y00</sub></td><td>Xbox Series X|S（Scarlett）静态重编译研究：把机器码译成 C++、着色器译成 DXIL，在 x64 Windows + D3D12 上原生运行。含源码构建的 CPU/GPU 测试。完整游戏启动尚未验证。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/P4nda0s/IDA-NO-MCP"><b>IDA-NO-MCP</b></a><br><sub>P4nda0s</sub></td><td>Exports IDA decompilation and call relationships into agent-readable files; no explicit root license file was found.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/alexgaoth/awesome-reverse-engineered"><b>awesome-reverse-engineered</b></a><br><sub>alexgaoth</sub></td><td>一个很大的可搜索目录，收录了超过 1.7 万个开源项目。这些项目存在是因为有人把闭源的应用、游戏、API 或设备逆向了。它还有自己的搜索网站和 MCP，方便 AI 查询。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/WhiteNightShadow/hello_js_reverse_skill"><b>hello_js_reverse_skill</b></a><br><sub>WhiteNightShadow</sub></td><td>A JavaScript-analysis skill that routes signature, obfuscation, cookie and WASM investigations through controlled experiments and browser evidence.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/LING71671/open-reverselab"><b>open-reverselab</b></a><br><sub>LING71671</sub></td><td>Agent-oriented reverse-engineering workbench combining MCP tools, a knowledge base and evidence workspaces; review the license and disclaimer.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Noelo-Lab/kuna"><b>kuna</b></a><br><sub>Noelo-Lab</sub></td><td>一个面向AI智能体优先的反编译器，用Rust从Ghidra移植而来，专门设计成让AI代理能自动持续改进它。</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/cyberkaida/reverse-engineering-assistant"><img src="images/reva-card.jpg" width="160" alt="cyberkaida/reverse-engineering-assistant"></a></td><td><a href="https://github.com/cyberkaida/reverse-engineering-assistant"><b>reverse-engineering-assistant</b></a><br><sub>cyberkaida</sub></td><td>另一种让 AI 控制 Ghidra（NSA 出的免费逆向工具）的方法。它给 AI 很多小而专注的工具，这样分析大程序时不容易晕。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/zinja-coder/jadx-mcp-server"><b>jadx-mcp-server</b></a><br><sub>zinja-coder</sub></td><td>MCP server that exposes Android decompilation context through the companion JADX-AI-MCP plugin.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/symgraph/GhidrAssist"><b>GhidrAssist</b></a><br><sub>symgraph</sub></td><td>Ghidra 的 LLM 扩展，辅助重命名、解释和分析反编译代码。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/decompme/decomp.me"><img src="https://opengraph.githubassets.com/1/decompme/decomp.me" width="160" alt="decompme/decomp.me"></a></td><td><a href="https://github.com/decompme/decomp.me"><b>decomp.me</b></a><br><sub>decompme</sub></td><td>在浏览器里协作反编译，一起冲击完全匹配</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/1llu50ry/mcp-reverse"><b>mcp-reverse</b></a><br><sub>1llu50ry</sub></td><td>一个 MCP 服务器，把多种逆向工具和大量技能库打包起来，让 AI 代理能分析二进制和游戏</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/1llu50ry/Decompile"><b>Decompile</b></a><br><sub>1llu50ry</sub></td><td>一个 MCP 服务器，让 AI 智能体能调用几十种逆向工具（Ghidra、IDA、radare2、Frida 等），还带大量技能知识库，用来分析二进制和游戏。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Fausto-404/js-reverse-automation--skill"><b>js-reverse-automation--skill</b></a><br><sub>Fausto-404</sub></td><td>An evidence-driven JavaScript workflow that combines Chrome DevTools MCP with runtime probes and JSRPC, Flask and Burp artifact generation.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/WhiteNightShadow/camoufox-reverse-mcp"><b>camoufox-reverse-mcp</b></a><br><sub>WhiteNightShadow</sub></td><td>Camoufox-based MCP server for JavaScript runtime inspection, script search, network capture, hooks and offline signer verification.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/radareorg/r2ai"><b>r2ai</b></a><br><sub>radareorg</sub></td><td>radare2 的基于 LLM 的逆向工具与插件</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/dnakov/frida-mcp"><b>frida-mcp</b></a><br><sub>dnakov</sub></td><td>Community MCP bridge for Frida devices, processes and JavaScript sessions; check maintenance and version compatibility.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/songshikang0111/awesome-REA-cases"><b>awesome-REA-cases</b></a><br><sub>songshikang0111</sub></td><td>经常更新的案例集，记录 AI 代理和 REA 如何逆向或重写闭源软件和游戏。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/fosdickio/binary_ninja_mcp"><b>binary_ninja_mcp</b></a><br><sub>fosdickio</sub></td><td>让 LLM Agent 驱动 Binary Ninja 的 MCP 服务器（反编译、交叉引用、重命名、注释）。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/maluramichael/awesome-reverse-engineer-anything"><b>awesome-reverse-engineer-anything</b></a><br><sub>maluramichael</sub></td><td>每天更新的列表，收录那些把闭源应用、游戏、主机和设备逆向成开源项目的作品，以及他们用到的工具。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/abedegno/borland-reborn"><b>borland-reborn</b></a><br><sub>abedegno</sub></td><td>把闭源的 Borland DOS 编译器还原成开源代码，能逐字节重建原版二进制文件。首发覆盖 Borland C++ 2.0 的 BCC.EXE。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/radareorg/radare2-mcp"><b>radare2-mcp</b></a><br><sub>radareorg</sub></td><td>radare2 官方 MCP stdio 服务器</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/TGP482/XboxXBERecomp"><img src="https://opengraph.githubassets.com/2b79758b5e714943b2cb78b128723b30c24d721fff1df78e36a7bf0a76ce48da/TGP482/XboxXBERecomp" width="160" alt="TGP482/XboxXBERecomp"></a></td><td><a href="https://github.com/TGP482/XboxXBERecomp"><b>XboxXBERecomp</b></a><br><sub>TGP482</sub></td><td>把原版 Xbox 游戏文件转成能直接在 Windows 上跑的原生程序的免费工具，不用模拟器。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/exoteric33/ps2-native-recomp"><b>ps2-native-recomp</b></a><br><sub>exoteric33</sub></td><td>把你自己的 PS2 游戏光盘静态重编译成原生 Windows/Linux 程序</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/Laupetin/OpenAssetTools"><img src="https://opengraph.githubassets.com/19c0498d73fabb1337ca6bb478c40dc162c6274623afecd9390029cb06b0cbd3/Laupetin/OpenAssetTools" width="160" alt="Laupetin/OpenAssetTools"></a></td><td><a href="https://github.com/Laupetin/OpenAssetTools"><b>OpenAssetTools</b></a><br><sub>Laupetin</sub></td><td>开源工具集，用来提取和修改老版《使命召唤》游戏的资源文件。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/sp00nznet/pcrecomp"><b>pcrecomp</b></a><br><sub>sp00nznet</sub></td><td>一套统一工具箱，用来拆解老旧PC软件（DOS、Windows 16/32/64位等），然后重新编译成现代原生代码，在Windows、Linux等系统上直接运行，不需要模拟器。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/isledecomp/reccmp"><img src="images/reccmp-og.png" width="160" alt="isledecomp/reccmp"></a></td><td><a href="https://github.com/isledecomp/reccmp"><b>reccmp</b></a><br><sub>isledecomp</sub></td><td>一套帮人检查重写的游戏代码是否和原版二进制一致的工具，最早是为《乐高岛》反编译项目做的。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/crowdere/Awesome-RE-MCP"><b>Awesome-RE-MCP</b></a><br><sub>crowdere</sub></td><td>精选带 MCP 服务器的逆向工程工具列表，方便 AI 助手驱动 Ghidra、IDA 等工具进行分析。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/SwitchRECOMP-Dev/Switch2RECOMP"><img src="https://opengraph.githubassets.com/1/SwitchRECOMP-Dev/Switch2RECOMP" width="160" alt="SwitchRECOMP-Dev/Switch2RECOMP"></a></td><td><a href="https://github.com/SwitchRECOMP-Dev/Switch2RECOMP"><b>Switch2RECOMP</b></a><br><sub>SwitchRECOMP-Dev</sub></td><td>一个免费开源工具，能把任天堂 Switch 和 Switch 2 游戏的机器码一次性翻译成原生 Windows 或 Linux 程序，让你用自己的游戏副本在电脑上直接玩，不用模拟器。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/ruvnet/rudevolution"><img src="images/rudevolution-og.jpg" width="160" alt="ruvnet/rudevolution"></a></td><td><a href="https://github.com/ruvnet/rudevolution"><b>rudevolution</b></a><br><sub>ruvnet</sub></td><td>用 AI 把压缩后的 JavaScript 包反编译成可读代码，恢复函数名和模块结构，并带完整性校验，方便研究闭源网页应用。</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td><a href="https://github.com/GF007/game-rebuild-kit"><img src="https://opengraph.githubassets.com/1/GF007/game-rebuild-kit" width="160" alt="GF007/game-rebuild-kit"></a></td><td><a href="https://github.com/GF007/game-rebuild-kit"><b>game-rebuild-kit</b></a><br><sub>GF007</sub></td><td>一套工具和技能，帮助 AI 代理把任何闭源游戏拆开，弄懂它的逻辑、动画和画面是怎么工作的，然后把有意思的部分重新做出来。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Wholiver/metis-reverse"><b>metis-reverse</b></a></td><td>给 AI 编程助手用的开源 MCP 工具，可以分析闭源二进制、反编译函数，并把证据一起带上。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/ShadowSwaps/REA-Reconstruction-Companion"><img src="https://opengraph.githubassets.com/1/ShadowSwaps/REA-Reconstruction-Companion" width="160" alt="ShadowSwaps/REA-Reconstruction-Companion"></a></td><td><a href="https://github.com/ShadowSwaps/REA-Reconstruction-Companion"><b>REA-Reconstruction-Companion</b></a><br><sub>ShadowSwaps</sub></td><td>让重建过程始终有证据可查的智能体技能</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/DiscoverBox/awesome-ai-reverse-engineering"><img src="images/awesome-ai-re-og.jpg" width="160" alt="DiscoverBox/awesome-ai-reverse-engineering"></a></td><td><a href="https://github.com/DiscoverBox/awesome-ai-reverse-engineering"><b>awesome-ai-reverse-engineering</b></a><br><sub>DiscoverBox</sub></td><td>一份精心整理的 AI 逆向工程工具清单，收录 MCP 服务器、技能、插件和智能体，覆盖网站、原生二进制、安卓/iOS 应用和网络流量。</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td><a href="https://github.com/czcdr/dsh-plugin-rea"><img src="https://raw.githubusercontent.com/czcdr/dsh-plugin-rea/main/assets/screenshot-1.png" width="160" alt="czcdr/dsh-plugin-rea"></a></td><td><a href="https://github.com/czcdr/dsh-plugin-rea"><b>dsh-plugin-rea</b></a><br><sub>czcdr</sub></td><td>在 DeepSeek Harness 里用 REA，自动装好 Ghidra</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/FurkanAnc/totk-launcher"><b>totk-launcher</b></a><br><sub>FurkanAnc</sub></td><td>给现有的《塞尔达传说 王国之泪》PC 重编译版做的启动器：改设置、改按键、成就、存档备份和作弊。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/rizinorg/jsdec"><img src="https://opengraph.githubassets.com/1/rizinorg/jsdec" width="160" alt="rizinorg/jsdec"></a></td><td><a href="https://github.com/rizinorg/jsdec"><b>jsdec</b></a><br><sub>rizinorg</sub></td><td>为 Rizin 生成可读伪 C，手写汇编也行</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/0xshlomil/ida-free-mcp"><img src="https://opengraph.githubassets.com/1/0xshlomil/ida-free-mcp" width="160" alt="0xshlomil/ida-free-mcp"></a></td><td><a href="https://github.com/0xshlomil/ida-free-mcp"><b>ida-free-mcp</b></a><br><sub>0xshlomil</sub></td><td>通过 MCP 让 AI 智能体使用免费版 IDA</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/Artesiana/bridge-anything"><img src="https://opengraph.githubassets.com/1/Artesiana/bridge-anything" width="160" alt="Artesiana/bridge-anything"></a></td><td><a href="https://github.com/Artesiana/bridge-anything"><b>bridge-anything</b></a><br><sub>Artesiana</sub></td><td>给 AI 编程代理用的技能，借助 REA 逆向工具去看那些没有公开接口的老软件内部，然后建一个小桥让你的应用能读写它的数据。</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/akitaonrails/rea-launcher-sdk"><img src="images/launcher-sdk-og.png" width="160" alt="akitaonrails/rea-launcher-sdk"></a></td><td><a href="https://github.com/akitaonrails/rea-launcher-sdk"><b>rea-launcher-sdk</b></a><br><sub>akitaonrails</sub></td><td>一个帮助 AI 编程助手为老 PC 游戏制作现代启动器的工具包。它配合 REA 逆向工程工具，让 AI 能分析原版游戏并让它在现在的电脑上跑得更好。</td><td>✅ 是</td><td><sub>本仓库截图</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/NightSightProductions/Recomp-Framework"><b>Recomp-Framework</b></a><br><sub>NightSightProductions</sub></td><td>一个开源工具，能把 Windows 游戏和老旧 Mac 游戏静态重编译成可在苹果芯片 Mac 上原生运行的程序。被用来制作《毁灭战士》（2016）重编译版等项目。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/dav1dngy/era-agent"><img src="https://raw.githubusercontent.com/dav1dngy/era-agent/main/docs/assets/screenshots/01-main-workspace.png" width="160" alt="dav1dngy/era-agent"></a></td><td><a href="https://github.com/dav1dngy/era-agent"><b>era-agent</b></a><br><sub>dav1dngy</sub></td><td>以证据驱动、会尝试自我改进的逆向智能体</td><td>❔ 待验证</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/bloodborne-native/bloodborne-recomp"><img src="https://opengraph.githubassets.com/63258707a7e013050b276ecbff0bd2b5e5e4255f40a90cde2cff85163246831a/bloodborne-native/bloodborne-recomp" width="160" alt="bloodborne-native/bloodborne-recomp"></a></td><td><a href="https://github.com/bloodborne-native/bloodborne-recomp"><b>bloodborne-recomp</b></a><br><sub>bloodborne-native</sub></td><td>把你自己拥有的 PS4 游戏《Bloodborne》转成能在电脑上直接跑的原生代码的免费工具，不用模拟器。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/ratman-bit/Rewind-IL2CPP-Decompiler"><img src="https://opengraph.githubassets.com/1/ratman-bit/Rewind-IL2CPP-Decompiler" width="160" alt="ratman-bit/Rewind-IL2CPP-Decompiler"></a></td><td><a href="https://github.com/ratman-bit/Rewind-IL2CPP-Decompiler"><b>Rewind-IL2CPP-Decompiler</b></a><br><sub>ratman-bit</sub></td><td>把用 IL2CPP 编译成原生代码的 Unity 游戏重新还原成带真实方法体的可读 C# 代码。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/tanepiper/game-frame"><b>game-frame</b></a><br><sub>tanepiper</sub></td><td>让 AI agent 从发行文件逆向游戏的框架</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/alexmi256/rea-agent-docker"><img src="https://opengraph.githubassets.com/1/alexmi256/rea-agent-docker" width="160" alt="alexmi256/rea-agent-docker"></a></td><td><a href="https://github.com/alexmi256/rea-agent-docker"><b>rea-agent-docker</b></a><br><sub>alexmi256</sub></td><td>REA 的 Docker 镜像，含 Ghidra/Hopper/IDA 版本</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/BurnoutDecomp/BP-Decomp_Workflow"><img src="https://opengraph.githubassets.com/1/BurnoutDecomp/BP-Decomp_Workflow" width="160" alt="BurnoutDecomp/BP-Decomp_Workflow"></a></td><td><a href="https://github.com/BurnoutDecomp/BP-Decomp_Workflow"><b>BP-Decomp_Workflow</b></a><br><sub>BurnoutDecomp</sub></td><td>帮助逆向和反编译《横冲直撞：天堂》的工具与工作流仓库。包含脚本、IDA数据库和代理编排。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/sp00nznet/snesrecomp"><img src="https://opengraph.githubassets.com/7d6ac1995d211cb9762cf6f1d99ffde8ed93c0c982a794314e59abdfe8699c76/sp00nznet/snesrecomp" width="160" alt="sp00nznet/snesrecomp"></a></td><td><a href="https://github.com/sp00nznet/snesrecomp"><b>snesrecomp</b></a><br><sub>sp00nznet</sub></td><td>一套现成的 SNES 硬件库，让你把重编译出来的 SNES 游戏代码直接做成带正常画面和声音的原生移植。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/DatanoiseTV/revenant"><img src="images/revenant-card.png" width="160" alt="DatanoiseTV/revenant"></a></td><td><a href="https://github.com/DatanoiseTV/revenant"><b>revenant</b></a><br><sub>DatanoiseTV</sub></td><td>用大模型自动逆向被厂商抛弃的固件和二进制程序，生成引脚图、设备树或开源重实现。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/T4ctica1YT/UEWASM"><b>UEWASM</b></a><br><sub>T4ctica1YT</sub></td><td>把 Windows x64 的虚幻引擎 4/5 游戏静态重编译成 WebAssembly，方便在浏览器里运行。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/RetroReversing/decompdecomp"><img src="https://opengraph.githubassets.com/1/RetroReversing/decompdecomp" width="160" alt="RetroReversing/decompdecomp"></a></td><td><a href="https://github.com/RetroReversing/decompdecomp"><b>decompdecomp</b></a><br><sub>RetroReversing</sub></td><td>一个桌面应用，让 AI 智能体把你拥有的游戏反编译成能逐字节重建原版二进制的 C 或 C++。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/hqkh4nh/dejared-mcp"><b>dejared-mcp</b></a></td><td>让 AI 编程助手打开 Java 的 JAR/WAR/AAR 文件、搜索字节码，并用 CFR、Vineflower 或 Procyon 反编译类的 MCP 服务器。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/ValveResourceFormat/Source2Mcp"><b>Source2Mcp</b></a><br><sub>ValveResourceFormat</sub></td><td>一个 MCP 服务器，让 AI 能启动并控制 CS2、Dota 2 或 Deadlock 这类 Source 2 游戏：跑控制台命令、移动镜头、截图。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/agioracle/rea-unity-game"><b>rea-unity-game</b></a><br><sub>agioracle</sub></td><td>用 agent 逆向 Unity 游戏的工作流</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/jaenster/ghidra-reconstruct"><img src="https://opengraph.githubassets.com/1/jaenster/ghidra-reconstruct" width="160" alt="jaenster/ghidra-reconstruct"></a></td><td><a href="https://github.com/jaenster/ghidra-reconstruct"><b>ghidra-reconstruct</b></a><br><sub>jaenster</sub></td><td>把 Ghidra 反编译出来的乱糟糟代码整理成干净、有命名空间的 C++ 源码，让你可以真正编译构建。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/DanimanX/Taitof3Decomp"><img src="images/taitof3-banner.png" width="160" alt="DanimanX/Taitof3Decomp"></a></td><td><a href="https://github.com/DanimanX/Taitof3Decomp"><b>Taitof3Decomp</b></a><br><sub>DanimanX</sub></td><td>把 Taito F3 街机游戏（比如 Darius Gaiden）还原成可读、能对上原版字节的 C 代码的框架，用 Ghidra 加实时 MAME 验证。</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/zhaofeng130/dsh-rea"><img src="https://opengraph.githubassets.com/1/zhaofeng130/dsh-rea" width="160" alt="zhaofeng130/dsh-rea"></a></td><td><a href="https://github.com/zhaofeng130/dsh-rea"><b>dsh-rea</b></a><br><sub>zhaofeng130</sub></td><td>给 DeepSeek Harness 加上 REA 技能和工具</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/andrewnakas/recompsoftware"><img src="images/recompsoftware-og.png" width="160" alt="andrewnakas/recompsoftware"></a></td><td><a href="https://github.com/andrewnakas/recompsoftware"><b>recompsoftware</b></a><br><sub>andrewnakas</sub></td><td>一个实时网站，追踪数千个从机器码重建老游戏和软件的项目，附带进度图和发布记录。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Producdevity/gc-recomp"><b>gc-recomp</b></a><br><sub>Producdevity</sub></td><td>开源的GameCube静态重编译器和运行时，能把闭源GameCube游戏转成Linux AArch64原生代码，适合掌机。首次启动时翻译玩家自己的光盘，不包含任何游戏代码。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/DimitriFourny/open-decomp"><b>Open Decomp</b></a></td><td>纯 TypeScript 写的原生二进制反编译器，支持 Mac、Windows、Linux，给 AI 智能体提供可读伪代码，不需要 JVM。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/sandraschi/reversing-mcp"><b>reversing-mcp</b></a></td><td>一个 FastMCP 服务器，让 AI 助手可以用 Ghidra、IDA 等工具统一做应用和硬件的静态逆向。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/jaenster/setup-msvc"><b>setup-msvc</b></a><br><sub>jaenster</sub></td><td>一个 CI 助手，能安装精确的历史版本微软 Visual C++ 工具链（6.0 到 2010），方便反编译和重编译项目做到和原版编译器逐字节匹配。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/itsgrimetime/decomp-me-mcp"><img src="https://opengraph.githubassets.com/7458f398787fde962c153ffea2ca633ffcaea020f7fc69c617063d3640bd9bdb/itsgrimetime/decomp-me-mcp" width="160" alt="itsgrimetime/decomp-me-mcp"></a></td><td><a href="https://github.com/itsgrimetime/decomp-me-mcp"><b>decomp-me-mcp</b></a><br><sub>itsgrimetime</sub></td><td>让 AI 编程助手能直接在 decomp.me 上查看、编译并改进游戏反编译草稿的 MCP 服务器。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Stijnus/dsh-rev-eng"><b>dsh-rev-eng</b></a><br><sub>Stijnus</sub></td><td>将 REA 技能与可选 MCP 打包为 DSH 插件，用于逆向工程与 Mac 应用构建。</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/Sage-is/CleanRoom"><img src="images/cleanroom-card.png" width="160" alt="Sage-is/CleanRoom"></a></td><td><a href="https://github.com/Sage-is/CleanRoom"><b>CleanRoom</b></a><br><sub>Sage-is</sub></td><td>用 Python 从零重写的本地 REA（逆向任何东西）MCP 服务器和命令行工具。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/LexLuthorPrimero/rxre-cleanroom"><img src="images/rxre-cleanroom.png" width="160" alt="LexLuthorPrimero/rxre-cleanroom"></a></td><td><a href="https://github.com/LexLuthorPrimero/rxre-cleanroom"><b>rxre-cleanroom</b></a><br><sub>LexLuthorPrimero</sub></td><td>有人只看编译后的二进制，把 Linux ls 命令里的版本排序逻辑和 wc 字数统计工具从零重写了一遍，还用上万个测试证明跟原版完全一致。</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/protonspy/opencode-rea"><b>opencode-rea</b></a></td><td>一键启动 OpenCode 并挂上 REA 逆向工程 MCP 服务器的启动器。</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/cognixws/picode-rea">预览暂不可用 · 查看原项目</a></td><td><a href="https://github.com/cognixws/picode-rea"><b>picode-rea</b></a><br><sub>cognixws</sub></td><td>在 PiCode 里使用 REA 的静态分析工具</td><td>✅ 是</td><td><sub><a href="https://github.com/cognixws/picode-rea">仓库卡片</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/LostArtefacts/decomp-tools"><b>decomp-tools</b></a><br><sub>LostArtefacts</sub></td><td>帮助对 Windows 版《古墓丽影2》到《古墓丽影5》做逐字节匹配反编译的工具，使用 Wine 下的原版 MSVC 5/6 编译器。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/bio-colab/bintra"><b>bintra</b></a><br><sub>bio-colab</sub></td><td>面向Windows程序（.exe/.dll）的AI辅助逆向工程框架。帮助分析混淆代码、修补二进制，并与Ghidra集成。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/RivaExits0/patchlens"><img src="images/patchlens-og.png" width="160" alt="RivaExits0/patchlens"></a></td><td><a href="https://github.com/RivaExits0/patchlens"><b>patchlens</b></a><br><sub>RivaExits0</sub></td><td>开源命令行和 AI 工具，对比两个闭源 Windows PE 程序，精确告诉你哪些函数被改了，适合分析补丁。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/skylot/jadx"><img src="https://user-images.githubusercontent.com/118523/142730720-839f017e-38db-423e-b53f-39f5f0a0316f.png" width="160" alt="skylot/jadx"></a></td><td><a href="https://github.com/skylot/jadx"><b>jadx</b></a><br><sub>skylot</sub></td><td>把安卓 APK 还原成可读的 Java</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/x64dbg/x64dbg"><img src="https://raw.githubusercontent.com/x64dbg/x64dbg/development/.github/screenshots/cpu-light.png" width="160" alt="x64dbg/x64dbg"></a></td><td><a href="https://github.com/x64dbg/x64dbg"><b>x64dbg</b></a><br><sub>x64dbg</sub></td><td>Windows 程序首选的开源调试器</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/ghidraninja/ghidra_scripts"><img src="https://raw.githubusercontent.com/ghidraninja/ghidra_scripts/master/images/binwalk.png" width="160" alt="ghidraninja/ghidra_scripts"></a></td><td><a href="https://github.com/ghidraninja/ghidra_scripts"><b>ghidra_scripts</b></a><br><sub>ghidraninja</sub></td><td>实用 Ghidra 脚本合集，从 binwalk 到 YARA</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/frida/frida"><img src="images/frida-terminal.png" width="160" alt="frida/frida"></a></td><td><a href="https://github.com/frida/frida"><b>frida</b></a><br><sub>frida</sub></td><td>注入任意平台上运行中的程序，实时改写行为</td><td>否</td><td><sub>本仓库截图</sub></td></tr>
<tr><td><a href="https://github.com/google/bindiff"><img src="https://zynamics.com/images/bindiff_scr1_s.gif" width="160" alt="google/bindiff"></a></td><td><a href="https://github.com/google/bindiff"><b>bindiff</b></a><br><sub>google</sub></td><td>找出两个版本二进制之间改了什么</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/HexRaysSA/ida-mcp"><img src="https://opengraph.githubassets.com/1/HexRaysSA/ida-mcp" width="160" alt="HexRaysSA/ida-mcp"></a></td><td><a href="https://github.com/HexRaysSA/ida-mcp"><b>ida-mcp</b></a><br><sub>HexRaysSA</sub></td><td>Hex-Rays 官方的 IDA MCP 服务</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/Nowng/rea-mcp"><img src="https://opengraph.githubassets.com/1/Nowng/rea-mcp" width="160" alt="Nowng/rea-mcp"></a></td><td><a href="https://github.com/Nowng/rea-mcp"><b>rea-mcp</b></a><br><sub>Nowng</sub></td><td>在 LM Studio 里配合本地模型用 REA</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/sheilacraig/dsh-rea-mcp"><img src="https://opengraph.githubassets.com/1/sheilacraig/dsh-rea-mcp" width="160" alt="sheilacraig/dsh-rea-mcp"></a></td><td><a href="https://github.com/sheilacraig/dsh-rea-mcp"><b>dsh-rea-mcp</b></a><br><sub>sheilacraig</sub></td><td>只靠配置就把 REA 挂进 DeepSeek Harness</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/ya123-4/rea-dsh-plugin"><img src="https://opengraph.githubassets.com/1/ya123-4/rea-dsh-plugin" width="160" alt="ya123-4/rea-dsh-plugin"></a></td><td><a href="https://github.com/ya123-4/rea-dsh-plugin"><b>rea-dsh-plugin</b></a><br><sub>ya123-4</sub></td><td>在 DeepSeek Harness 中注册 REA 的 MCP 工具</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/pablodiazjorge/rea-casebook"><img src="https://raw.githubusercontent.com/pablodiazjorge/rea-casebook/main/media/session-dark.png" width="160" alt="pablodiazjorge/rea-casebook"></a></td><td><a href="https://github.com/pablodiazjorge/rea-casebook"><b>rea-casebook</b></a><br><sub>pablodiazjorge</sub></td><td>让 Claude Code 的每条结论都引用真实 REA 证据</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/jinshi666888/rea-playbook"><img src="https://raw.githubusercontent.com/jinshi666888/rea-playbook/main/docs/assets/demo.gif" width="160" alt="jinshi666888/rea-playbook"></a></td><td><a href="https://github.com/jinshi666888/rea-playbook"><b>rea-playbook</b></a><br><sub>jinshi666888</sub></td><td>带迷你 Electron 靶子的 REA 动手实验</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/MiaAI-Lab/sparkDash"><b>sparkDash</b></a><br><sub>MiaAI-Lab</sub></td><td>集成 REA 长时分析任务、按需加载结果的多设备仪表盘</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/orikami048/gea"><img src="images/gea-card.png" width="160" alt="orikami048/gea"></a></td><td><a href="https://github.com/orikami048/gea"><b>gea</b></a><br><sub>orikami048</sub></td><td>游戏逆向、资源提取与 Cocos/Three.js 重现的 MCP 与 CLI；受 morluto/rea 启发。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/CurLeaf/dsh-command-rea"><b>dsh-command-rea</b></a><br><sub>CurLeaf</sub></td><td>DSH /rea 斜杠命令，将逆向分析请求路由到 REA 技能与 MCP 工具。</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/wtsxdev/reverse-engineering"><b>reverse-engineering</b></a><br><sub>wtsxDev</sub></td><td>经典的逆向工程资源、工具与学习资料精选列表</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/JusticeRage/Gepetto"><b>Gepetto</b></a><br><sub>JusticeRage</sub></td><td>IDA Pro 插件，用语言模型在逆向过程中解释、重命名和注释函数。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/nforest/awesome-decompilation"><b>awesome-decompilation</b></a><br><sub>nforest</sub></td><td>反编译相关资源、论文、中间表示与项目的精选列表。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/giveen/decomp.anything"><b>decomp.anything</b></a><br><sub>giveen</sub></td><td>停更的匹配式反编译器 decomp.wtf 的活跃分支；增加了 Windows/Linux 二进制支持，并接入 REA，让 AI 也能逆向非游戏程序。</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/MistblastClear/UEBulkExport-rpocket"><b>UEBulkExport-rpocket</b></a><br><sub>MistblastClear</sub></td><td>一个命令行工具，能把整个虚幻引擎游戏包（.pak / .utoc / .ucas）一次性导出成纹理、模型、动画、音频和关卡文件夹。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/yefan911/automated-recompilers"><b>automated-recompilers</b></a><br><sub>yefan911</sub></td><td>一个自动化框架，能把主机 ROM 可执行文件通过静态重编译翻译成能在 PC 上原生运行的程序。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/zarvox32/vb-native-decompiler"><b>vb-native-decompiler</b></a><br><sub>zarvox32</sub></td><td>一个工具，能把闭源的 Visual Basic 5/6 原生代码程序反编译回可读的 VB 源码，并且逐个过程对照原版机器码做验证。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/gryszzz/reverse-engineer-everything"><b>reverse-engineer-everything</b></a><br><sub>gryszzz</sub></td><td>基于 REA 引擎的本地工作台和调查工作室，用于有证据支持的软件分析，文件不上云。</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/veritr1x/recomp-kit"><b>recomp-kit</b></a><br><sub>veritr1x</sub></td><td>一套静态重编译工具包，把老的32位x86 Windows游戏变成macOS、iOS、Android、Linux和Windows上的原生程序，完全不需要模拟器或JIT。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/MarkMcCaskey/dolphin-decomp-mcp"><b>dolphin-decomp-mcp</b></a><br><sub>MarkMcCaskey</sub></td><td>一个MCP服务器和命令行工具，让AI代理可以实时调试在海豚模拟器里跑的GameCube和Wii游戏。适合做逆向工程和匹配反编译。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/lemonadesaltbagel/crab"><b>crab</b></a><br><sub>lemonadesaltbagel</sub></td><td>一个 MCP 工具，让 AI 把任何软件当成纯黑盒来观察（只看它做什么，不看代码），然后做一个行为完全一样的干净室版本。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/sensepost/objection"><b>objection</b></a><br><sub>sensepost</sub></td><td>Frida-based runtime exploration and security assessment toolkit for authorized Android and iOS applications.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Jakeschincariol/replica-skill"><b>replica-skill</b></a><br><sub>Jakeschincariol</sub></td><td>A clean-room product-reconstruction skill suite for researching public interfaces, planning original implementations and checking functional and visual parity.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/pionxzh/wakaru"><b>wakaru</b></a><br><sub>pionxzh</sub></td><td>JavaScript decompiler and bundle unpacker that recovers readable modules and modern syntax from minified or transpiled production builds.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/webrecorder/browsertrix-crawler"><b>browsertrix-crawler</b></a><br><sub>webrecorder</sub></td><td>High-fidelity browser-based crawler that captures web content through CDP inside a standalone container.</td><td>❔ 待验证</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/n-delic/decompdecomp"><b>decompdecomp</b></a><br><sub>n-delic</sub></td><td>让 AI 代理把你拥有的游戏反编译成能逐字节重建原版的 C/C++ 的桌面工具。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/seifhassine/REasy"><img src="images/reasy-og.png" width="160" alt="seifhassine/REasy"></a></td><td><a href="https://github.com/seifhassine/REasy"><b>REasy</b></a><br><sub>seifhassine</sub></td><td>一个免费工具包，可以打开、编辑并重新打包卡普空 RE 引擎游戏（如生化危机、怪物猎人）用的文件。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/austinkregel/corpus_mcp"><b>corpus_mcp</b></a><br><sub>austinkregel</sub></td><td>一个 MCP 服务器，让 AI 智能体能搜索 Ghidra 反编译结果、Lua 代码和项目文档，加快对闭源程序的逆向。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/romangalaxys10-spec/zcode-rea"><b>zcode-rea</b></a><br><sub>romangalaxys10-spec</sub></td><td>ZCode 插件，封装了官方 REA 工具包，让 AI 智能体能带证据地对闭源二进制、应用和网站做逆向。</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/sosiman/re-code-mode"><b>re-code-mode</b></a><br><sub>sosiman</sub></td><td>给 AI 智能体提供 radare2、binwalk 等逆向工具的工具箱，专门分析闭源程序，并在本地过滤大输出以免撑爆模型上下文。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/AnvitDevadiga/ree"><b>ree</b></a><br><sub>AnvitDevadiga</sub></td><td>一个工具，会把 Electron 应用、JavaScript、WASM 和二进制文件里那些专门骗 AI 的诱饵和陷阱清掉，让逆向工程模型只看到真正的代码。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/kadohack12/binscope"><b>binscope</b></a><br><sub>kadohack12</sub></td><td>一个简单的命令行工具，看一下 Linux 或 Windows 程序就能快速告诉你它想要什么输入、实际会做什么，适合分析恶意软件或打 CTF。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/MisterAlex95/Xrecomp"><b>Xrecomp</b></a><br><sub>MisterAlex95</sub></td><td>开源工具：把你已经拥有的 Xbox / N64 / PS1 / GBA 游戏机器码，编译成真正的原生安卓或电脑程序，不用模拟器。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/PumLFxTH-Code/deeptrace"><b>deeptrace</b></a><br><sub>PumLFxTH-Code</sub></td><td>免费开源的 Windows 桌面程序，给 AI 智能体一个完整的逆向工作台，用来拆解闭源二进制、安卓应用和原生代码。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/jindrapetrik/jpexs-decompiler"><img src="https://opengraph.githubassets.com/09d3f466eb016a2b461e6bbdcdc6c315e0326711842654edc2fd7dd9d77f5eaf/jindrapetrik/jpexs-decompiler" width="160" alt="jindrapetrik/jpexs-decompiler"></a></td><td><a href="https://github.com/jindrapetrik/jpexs-decompiler"><b>jpexs-decompiler</b></a><br><sub>jindrapetrik</sub></td><td>免费开源的 Adobe Flash SWF 反编译器和编辑器，可以提取和修改 ActionScript、图片和声音。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/venshine/decompile-apk"><img src="https://raw.githubusercontent.com/venshine/decompile-apk/master/screenshot/demo.gif" width="160" alt="venshine/decompile-apk"></a></td><td><a href="https://github.com/venshine/decompile-apk"><b>decompile-apk</b></a><br><sub>venshine</sub></td><td>自动化开源工具，把 Android APK 反编译成可读的 Java 源码和资源文件。</td><td>否</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/decomp-repair"><b>decomp-repair</b></a><br><sub>RetroReversing</sub></td><td>一个免费开源工具，专门给闭源游戏的匹配反编译提供针对性的C代码重写建议：它会提出编译器敏感的刻意改动，但从不自己判断是否匹配。是随机排列工具的补充。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/lingbol088-spec/local-binary-index"><img src="https://opengraph.githubassets.com/1/lingbol088-spec/local-binary-index" width="160" alt="lingbol088-spec/local-binary-index"></a></td><td><a href="https://github.com/lingbol088-spec/local-binary-index"><b>local-binary-index</b></a><br><sub>lingbol088-spec</sub></td><td>一个免费的离线工具，能检查 Windows 程序文件里的加壳、原始入口、导入表和反调试手段，并通过 MCP 跟 AI 代理对话。</td><td>否</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/bwalsh321/dc-recomp"><b>dc-recomp</b></a><br><sub>bwalsh321</sub></td><td>把世嘉 Dreamcast 游戏的机器码直接翻译成能在 PC 上原生运行的 C 程序的工具，不需要模拟器。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/JidouGhost-TL/gbakit"><b>gbakit</b></a><br><sub>JidouGhost-TL</sub></td><td>从零重写的开源工具包，用来读写 GBA 的 ROM、存档、图形和声音格式，完全不看任天堂的代码。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/sirebacon/psxrecomp-decomp-bridge"><b>psxrecomp-decomp-bridge</b></a></td><td>把 PlayStation 游戏反编译里的函数名和边界喂给 psxrecomp 静态重编译，让生成的代码有可读名字而不是 func_80191B94。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/RetroReversing/decomp-assets"><b>decomp-assets</b></a><br><sub>RetroReversing</sub></td><td>一个按文件结构识别并预览游戏资源的工具，不需要为每个游戏单独写偏移表。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/leonardochappuis/open-recomp"><b>open-recomp</b></a><br><sub>leonardochappuis</sub></td><td>一个共享知识系统，让很多人用自己的编程 AI 代理一起做主机游戏重编译项目，不需要中央服务器，直接用 GitHub 当后端。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/nullbrik/RageForge"><b>RageForge</b></a><br><sub>nullbrik</sub></td><td>一个独立的工具箱，专门用来逆向 Rockstar 的 RAGE 引擎（GTA V、GTA VI 和荒野大镖客2 用的引擎），重点看文件格式和资源检查。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/johnathanwbranson-commits/ReverseForge"><b>ReverseForge</b></a></td><td>一款免费的 Windows 桌面程序，把 REA 和其他逆向工具整合进一个图形界面，方便你分析闭源软件，然后把结果交给编程 AI。</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/clang-retro/softgfx"><b>softgfx</b></a><br><sub>clang-retro</sub></td><td>从零重写老式 WinG、DirectDraw 等图形 API，让经典 PC 游戏能在现代 Unix、Mac 和 DOS 系统上运行。</td><td>否</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/praydog/re-engine-mcp"><b>re-engine-mcp</b></a><br><sub>praydog</sub></td><td>MCP 服务器，让 AI 编程代理通过 REFramework 实时查看和修改正在运行的 RE Engine 游戏（生化危机、怪物猎人等）。</td><td>否</td><td><sub>—</sub></td></tr>
</table>

</details>


<a id="atlas-official"></a>

## REA 官方 Showcase

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://rea.tools/showcase/dx-ball/"><img src="images/showcase-dx-ball.png" width="160" alt="DX-Ball: sound-pan function"></a></td><td><a href="https://rea.tools/showcase/dx-ball/"><b>DX-Ball: sound-pan function</b></a></td><td>看 REA 把 DX-Ball 的一个音效函数还原成逐字节一致的 C</td><td>✅ 是</td><td><sub>本仓库截图</sub></td></tr>
<tr><td><a href="https://rea.tools/showcase/notion/"><img src="images/showcase-notion.png" width="160" alt="Notion: Electron clipboard bridge"></a></td><td><a href="https://rea.tools/showcase/notion/"><b>Notion: Electron clipboard bridge</b></a></td><td>跟着一次 Notion 复制操作，从页面一路追到 IPC 和主进程</td><td>✅ 是</td><td><sub>本仓库截图</sub></td></tr>
<tr><td><a href="https://rea.tools/showcase/th04/"><img src="images/showcase-th04.png" width="160" alt="TH04: PC-98 bullet-ring maths"></a></td><td><a href="https://rea.tools/showcase/th04/"><b>TH04: PC-98 bullet-ring maths</b></a></td><td>从 16 位 DOS 代码里找回东方幻想乡的弹幕角度算法</td><td>✅ 是</td><td><sub>本仓库截图</sub></td></tr>
<tr><td><a href="https://rea.tools/showcase/aegis/"><img src="images/showcase-aegis.png" width="160" alt="Aegis: TOTP code generation"></a></td><td><a href="https://rea.tools/showcase/aegis/"><b>Aegis: TOTP code generation</b></a></td><td>看清 Aegis 安卓应用是怎样生成两步验证码的</td><td>✅ 是</td><td><sub>本仓库截图</sub></td></tr>
<tr><td><a href="https://rea.tools/showcase/ctf/"><img src="images/showcase-ctf.png" width="160" alt="CTF: flag checker"></a></td><td><a href="https://rea.tools/showcase/ctf/"><b>CTF: flag checker</b></a></td><td>一步步解开 DownUnderCTF 2023 的逆向题</td><td>✅ 是</td><td><sub>本仓库截图</sub></td></tr>
</table>

<a id="atlas-rea"></a>

## 可选视图：使用 REA 的项目

这个证据标记子集复用上方平台与主题目录中的条目。本地图同样收录不依赖 REA 的独立工具与项目。

<details>
<summary>展开 66 条 REA 标记记录</summary>

<table>
<tr><th width="170">图片</th><th>项目</th><th>简介</th><th>使用 rea</th><th>图片来源</th></tr>
<tr><td><a href="https://github.com/morluto/rea/discussions/2254"><img src="images/rea-discussion-2254.png" width="160" alt="REA discussion #2254"></a></td><td><a href="https://github.com/morluto/rea/discussions/2254"><b>REA discussion #2254</b></a></td><td>分析去符号的 bzip2，并对照真实构建验证</td><td>✅ 是</td><td><sub>本仓库截图</sub></td></tr>
<tr><td><a href="https://github.com/QuixiAI/nvdriver"><img src="images/nvdriver.png" width="160" alt="nvdriver"></a></td><td><a href="https://github.com/QuixiAI/nvdriver"><b>nvdriver</b></a></td><td>用 Rust 写的开源 Linux 内核 NVIDIA 显卡驱动，从闭源驱动逆向而来（借助 AI 和 REA）。可直接替代官方驱动使用。</td><td>✅ 是</td><td><sub>本仓库截图</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/cranebeaker/coop-anything"><b>coop-anything</b></a><br><sub>cranebeaker</sub></td><td>用 REA 调查入口，为单机游戏添加合作模式的 MCP 服务器与技能</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Caho1/open-claude-ui"><b>open-claude-ui</b></a><br><sub>Caho1</sub></td><td>用 REA 深度拆解并高保真还原 Claude 桌面端 UI 组件与交互物理</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Noelo-Lab/kuna"><b>kuna</b></a><br><sub>Noelo-Lab</sub></td><td>一个面向AI智能体优先的反编译器，用Rust从Ghidra移植而来，专门设计成让AI代理能自动持续改进它。</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/michaelshimeles/terminal-rs"><img src="https://raw.githubusercontent.com/michaelshimeles/terminal-rs/master/docs/img/overview.png" width="160" alt="michaelshimeles/terminal-rs"></a></td><td><a href="https://github.com/michaelshimeles/terminal-rs"><b>terminal-rs</b></a><br><sub>michaelshimeles</sub></td><td>Rust 写的彭博风格交易终端</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Xiangyu-CAS/rea-capcut"><b>rea-capcut</b></a><br><sub>Xiangyu-CAS</sub></td><td>用 REA 研究剪映后重做的开源离线剪辑软件</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/ShadowSwaps/REA-Reconstruction-Companion"><img src="https://opengraph.githubassets.com/1/ShadowSwaps/REA-Reconstruction-Companion" width="160" alt="ShadowSwaps/REA-Reconstruction-Companion"></a></td><td><a href="https://github.com/ShadowSwaps/REA-Reconstruction-Companion"><b>REA-Reconstruction-Companion</b></a><br><sub>ShadowSwaps</sub></td><td>让重建过程始终有证据可查的智能体技能</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/michaelshimeles/rec-rs"><img src="https://raw.githubusercontent.com/michaelshimeles/rec-rs/main/docs/screenshots/main.png" width="160" alt="michaelshimeles/rec-rs"></a></td><td><a href="https://github.com/michaelshimeles/rec-rs"><b>rec-rs</b></a><br><sub>michaelshimeles</sub></td><td>Rust 写的 macOS 快速录屏工具，参照 OBS 设计</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/dx-ball"><img src="https://raw.githubusercontent.com/N0zoM1z0/dx-ball/main/resources/dxball-title.png" width="160" alt="N0zoM1z0/dx-ball"></a></td><td><a href="https://github.com/N0zoM1z0/dx-ball"><b>dx-ball</b></a><br><sub>N0zoM1z0</sub></td><td>用 C/C++ 重建 DX-Ball 1.07，并对照原版 x86 测试</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/michaelshimeles/sketch"><img src="https://raw.githubusercontent.com/michaelshimeles/sketch/main/docs/screenshots/app_demo.png" width="160" alt="michaelshimeles/sketch"></a></td><td><a href="https://github.com/michaelshimeles/sketch"><b>sketch</b></a><br><sub>michaelshimeles</sub></td><td>Rust 写的无限设计画布，研究 Paper 后重建</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/czcdr/dsh-plugin-rea"><img src="https://raw.githubusercontent.com/czcdr/dsh-plugin-rea/main/assets/screenshot-1.png" width="160" alt="czcdr/dsh-plugin-rea"></a></td><td><a href="https://github.com/czcdr/dsh-plugin-rea"><b>dsh-plugin-rea</b></a><br><sub>czcdr</sub></td><td>在 DeepSeek Harness 里用 REA，自动装好 Ghidra</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/0xshlomil/ida-free-mcp"><img src="https://opengraph.githubassets.com/1/0xshlomil/ida-free-mcp" width="160" alt="0xshlomil/ida-free-mcp"></a></td><td><a href="https://github.com/0xshlomil/ida-free-mcp"><b>ida-free-mcp</b></a><br><sub>0xshlomil</sub></td><td>通过 MCP 让 AI 智能体使用免费版 IDA</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/Artesiana/bridge-anything"><img src="https://opengraph.githubassets.com/1/Artesiana/bridge-anything" width="160" alt="Artesiana/bridge-anything"></a></td><td><a href="https://github.com/Artesiana/bridge-anything"><b>bridge-anything</b></a><br><sub>Artesiana</sub></td><td>给 AI 编程代理用的技能，借助 REA 逆向工具去看那些没有公开接口的老软件内部，然后建一个小桥让你的应用能读写它的数据。</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/akitaonrails/rea-launcher-sdk"><img src="images/launcher-sdk-og.png" width="160" alt="akitaonrails/rea-launcher-sdk"></a></td><td><a href="https://github.com/akitaonrails/rea-launcher-sdk"><b>rea-launcher-sdk</b></a><br><sub>akitaonrails</sub></td><td>一个帮助 AI 编程助手为老 PC 游戏制作现代启动器的工具包。它配合 REA 逆向工程工具，让 AI 能分析原版游戏并让它在现在的电脑上跑得更好。</td><td>✅ 是</td><td><sub>本仓库截图</sub></td></tr>
<tr><td><a href="https://github.com/lxistired/ledger-reborn"><img src="https://raw.githubusercontent.com/lxistired/ledger-reborn/main/docs/screenshots/accounting.png" width="160" alt="lxistired/ledger-reborn"></a></td><td><a href="https://github.com/lxistired/ledger-reborn"><b>ledger-reborn</b></a><br><sub>lxistired</sub></td><td>本地优先的记账应用，参照 QuickBooks Mac 版</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/N0zoM1z0/th04"><img src="https://raw.githubusercontent.com/N0zoM1z0/th04/main/resources/title-screen.png" width="160" alt="N0zoM1z0/th04"></a></td><td><a href="https://github.com/N0zoM1z0/th04"><b>th04</b></a><br><sub>N0zoM1z0</sub></td><td>东方幻想乡（PC-98）的可读源码，对照原编译器校验</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/tanepiper/game-frame"><b>game-frame</b></a><br><sub>tanepiper</sub></td><td>让 AI agent 从发行文件逆向游戏的框架</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/alexmi256/rea-agent-docker"><img src="https://opengraph.githubassets.com/1/alexmi256/rea-agent-docker" width="160" alt="alexmi256/rea-agent-docker"></a></td><td><a href="https://github.com/alexmi256/rea-agent-docker"><b>rea-agent-docker</b></a><br><sub>alexmi256</sub></td><td>REA 的 Docker 镜像，含 Ghidra/Hopper/IDA 版本</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/rodneypantonial/sims3-modernization"><b>sims3-modernization</b></a><br><sub>rodneypantonial</sub></td><td>让模拟人生 3 在新电脑上少卡顿、少崩溃</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/cudanexus/vd-streamer-linux"><img src="https://opengraph.githubassets.com/1/cudanexus/vd-streamer-linux" width="160" alt="cudanexus/vd-streamer-linux"></a></td><td><a href="https://github.com/cudanexus/vd-streamer-linux"><b>vd-streamer-linux</b></a><br><sub>cudanexus</sub></td><td>把 Linux 桌面串流到 Quest、Pico 头显</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/a-barzanti/ai-rebuilds">预览暂不可用 · 查看原项目</a></td><td><a href="https://github.com/a-barzanti/ai-rebuilds"><b>ai-rebuilds</b></a><br><sub>a-barzanti</sub></td><td>被遗弃的老游戏重回浏览器，不含任何原版文件</td><td>✅ 是</td><td><sub><a href="https://github.com/a-barzanti/ai-rebuilds">仓库卡片</a></sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/EndLess728/MiTV-Remote"><b>MiTV-Remote</b></a><br><sub>EndLess728</sub></td><td>在 Mac、安卓、iPhone 上用 Wi-Fi 遥控小米电视</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/ucodia/desktop-games-nostalgia"><img src="https://raw.githubusercontent.com/ucodia/desktop-games-nostalgia/main/docs/demo.gif" width="160" alt="ucodia/desktop-games-nostalgia"></a></td><td><a href="https://github.com/ucodia/desktop-games-nostalgia"><b>desktop-games-nostalgia</b></a><br><sub>ucodia</sub></td><td>再砸一次桌面：Gemtree 2000 年的小玩具登上 macOS 和网页</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/iammukeshm/hexgrab"><img src="https://opengraph.githubassets.com/1/iammukeshm/hexgrab" width="160" alt="iammukeshm/hexgrab"></a></td><td><a href="https://github.com/iammukeshm/hexgrab"><b>hexgrab</b></a><br><sub>iammukeshm</sub></td><td>迷你 Windows 取色器，从 PowerToys 二进制研究而来</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/B-Howell/soundconnect-desktop"><b>soundconnect-desktop</b></a><br><sub>B-Howell</sub></td><td>在 Windows 桌面上控制索尼蓝牙耳机</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/tuunanet/rea-ski-or-die-reconstruction"><img src="https://raw.githubusercontent.com/tuunanet/rea-ski-or-die-reconstruction/main/docs/snowball-war.gif" width="160" alt="tuunanet/rea-ski-or-die-reconstruction"></a></td><td><a href="https://github.com/tuunanet/rea-ski-or-die-reconstruction"><b>rea-ski-or-die-reconstruction</b></a><br><sub>tuunanet</sub></td><td>Ski or Die 的雪球大战，用 Rust + SDL2 重做（素材自备）</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/zhaofeng130/dsh-rea"><img src="https://opengraph.githubassets.com/1/zhaofeng130/dsh-rea" width="160" alt="zhaofeng130/dsh-rea"></a></td><td><a href="https://github.com/zhaofeng130/dsh-rea"><b>dsh-rea</b></a><br><sub>zhaofeng130</sub></td><td>给 DeepSeek Harness 加上 REA 技能和工具</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/az9713/wispr-flow-rea-teardown"><img src="https://img.youtube.com/vi/FnB9tHKBJXQ/maxresdefault.jpg" width="160" alt="az9713/wispr-flow-rea-teardown"></a></td><td><a href="https://github.com/az9713/wispr-flow-rea-teardown"><b>wispr-flow-rea-teardown</b></a><br><sub>az9713</sub></td><td>拆解 Wispr Flow 语音管线，附 64 行重写版</td><td>✅ 是</td><td><sub><a href="https://img.youtube.com/vi/FnB9tHKBJXQ/maxresdefault.jpg">视频封面</a></sub></td></tr>
<tr><td><a href="https://github.com/UnknownHacker1/rea-groundtruth"><img src="https://opengraph.githubassets.com/1/UnknownHacker1/rea-groundtruth" width="160" alt="UnknownHacker1/rea-groundtruth"></a></td><td><a href="https://github.com/UnknownHacker1/rea-groundtruth"><b>rea-groundtruth</b></a><br><sub>UnknownHacker1</sub></td><td>拿真实源码检验 REA 的分析报告</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/az9713/REA-demo"><img src="https://opengraph.githubassets.com/1/az9713/REA-demo" width="160" alt="az9713/REA-demo"></a></td><td><a href="https://github.com/az9713/REA-demo"><b>REA-demo</b></a><br><sub>az9713</sub></td><td>让 REA 分析它自己，附可证伪的预测</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/Stijnus/dsh-rev-eng"><b>dsh-rev-eng</b></a><br><sub>Stijnus</sub></td><td>将 REA 技能与可选 MCP 打包为 DSH 插件，用于逆向工程与 Mac 应用构建。</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/alemigav/re2-64-decomp"><img src="https://opengraph.githubassets.com/1/alemigav/re2-64-decomp" width="160" alt="alemigav/re2-64-decomp"></a></td><td><a href="https://github.com/alemigav/re2-64-decomp"><b>re2-64-decomp</b></a><br><sub>alemigav</sub></td><td>用 AI 工具（REA + Ghidra）拆解任天堂64版《生化危机2》。有数千个反编译函数和验证套件，不含游戏ROM。</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/protonspy/opencode-rea"><b>opencode-rea</b></a></td><td>一键启动 OpenCode 并挂上 REA 逆向工程 MCP 服务器的启动器。</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/cognixws/picode-rea">预览暂不可用 · 查看原项目</a></td><td><a href="https://github.com/cognixws/picode-rea"><b>picode-rea</b></a><br><sub>cognixws</sub></td><td>在 PiCode 里使用 REA 的静态分析工具</td><td>✅ 是</td><td><sub><a href="https://github.com/cognixws/picode-rea">仓库卡片</a></sub></td></tr>
<tr><td><a href="https://github.com/Moxnatiy/OpenBattlefield2"><img src="https://raw.githubusercontent.com/Moxnatiy/OpenBattlefield2/master/docs/screenshots/menu-main.png" width="160" alt="Moxnatiy/OpenBattlefield2"></a></td><td><a href="https://github.com/Moxnatiy/OpenBattlefield2"><b>OpenBattlefield2</b></a><br><sub>Moxnatiy</sub></td><td>战地 2 引擎的 C++20 净室重写（读取你自己的游戏）</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/OpenRsG/GunZRs"><img src="https://raw.githubusercontent.com/OpenRsG/GunZRs/main/docs/media/menu.jpg" width="160" alt="OpenRsG/GunZRs"></a></td><td><a href="https://github.com/OpenRsG/GunZRs"><b>GunZRs</b></a><br><sub>OpenRsG</sub></td><td>GunZ：The Duel 用 Rust + Bevy 重生</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/AdamLinCodes/AdamTerm"><img src="https://raw.githubusercontent.com/AdamLinCodes/AdamTerm/main/docs/adamterm.png" width="160" alt="AdamLinCodes/AdamTerm"></a></td><td><a href="https://github.com/AdamLinCodes/AdamTerm"><b>AdamTerm</b></a><br><sub>AdamLinCodes</sub></td><td>研究 Ghostty 后做出的极简 macOS 终端</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/grisuno/VSL-DSP"><img src="https://opengraph.githubassets.com/1/grisuno/VSL-DSP" width="160" alt="grisuno/VSL-DSP"></a></td><td><a href="https://github.com/grisuno/VSL-DSP"><b>VSL-DSP</b></a><br><sub>grisuno</sub></td><td>PreSonus AudioBox VSL 声卡的 Linux 内核模块</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/NullLabTests/OpenBSD_netcat_REA"><img src="https://raw.githubusercontent.com/NullLabTests/OpenBSD_netcat_REA/main/assets/rea-pipeline.png" width="160" alt="NullLabTests/OpenBSD_netcat_REA"></a></td><td><a href="https://github.com/NullLabTests/OpenBSD_netcat_REA"><b>OpenBSD_netcat_REA</b></a><br><sub>NullLabTests</sub></td><td>用 REA + Ghidra 静态分析 netcat-openbsd</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/KarlssonChristoffer/DiskLens"><img src="https://opengraph.githubassets.com/1/KarlssonChristoffer/DiskLens" width="160" alt="KarlssonChristoffer/DiskLens"></a></td><td><a href="https://github.com/KarlssonChristoffer/DiskLens"><b>DiskLens</b></a><br><sub>KarlssonChristoffer</sub></td><td>像 WinDirStat 一样看清 Windows 11 磁盘被什么占满</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/sickpyramid/ReaFuse"><img src="https://opengraph.githubassets.com/1/sickpyramid/ReaFuse" width="160" alt="sickpyramid/ReaFuse"></a></td><td><a href="https://github.com/sickpyramid/ReaFuse"><b>ReaFuse</b></a><br><sub>sickpyramid</sub></td><td>借助 REA 把两个 JS/TS 项目融合成一个</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/Nowng/rea-mcp"><img src="https://opengraph.githubassets.com/1/Nowng/rea-mcp" width="160" alt="Nowng/rea-mcp"></a></td><td><a href="https://github.com/Nowng/rea-mcp"><b>rea-mcp</b></a><br><sub>Nowng</sub></td><td>在 LM Studio 里配合本地模型用 REA</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/sheilacraig/dsh-rea-mcp"><img src="https://opengraph.githubassets.com/1/sheilacraig/dsh-rea-mcp" width="160" alt="sheilacraig/dsh-rea-mcp"></a></td><td><a href="https://github.com/sheilacraig/dsh-rea-mcp"><b>dsh-rea-mcp</b></a><br><sub>sheilacraig</sub></td><td>只靠配置就把 REA 挂进 DeepSeek Harness</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/ya123-4/rea-dsh-plugin"><img src="https://opengraph.githubassets.com/1/ya123-4/rea-dsh-plugin" width="160" alt="ya123-4/rea-dsh-plugin"></a></td><td><a href="https://github.com/ya123-4/rea-dsh-plugin"><b>rea-dsh-plugin</b></a><br><sub>ya123-4</sub></td><td>在 DeepSeek Harness 中注册 REA 的 MCP 工具</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td><a href="https://github.com/pablodiazjorge/rea-casebook"><img src="https://raw.githubusercontent.com/pablodiazjorge/rea-casebook/main/media/session-dark.png" width="160" alt="pablodiazjorge/rea-casebook"></a></td><td><a href="https://github.com/pablodiazjorge/rea-casebook"><b>rea-casebook</b></a><br><sub>pablodiazjorge</sub></td><td>让 Claude Code 的每条结论都引用真实 REA 证据</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/jinshi666888/rea-playbook"><img src="https://raw.githubusercontent.com/jinshi666888/rea-playbook/main/docs/assets/demo.gif" width="160" alt="jinshi666888/rea-playbook"></a></td><td><a href="https://github.com/jinshi666888/rea-playbook"><b>rea-playbook</b></a><br><sub>jinshi666888</sub></td><td>带迷你 Electron 靶子的 REA 动手实验</td><td>✅ 是</td><td><sub>项目 README</sub></td></tr>
<tr><td><a href="https://github.com/pablodiazjorge/rea-lab"><img src="https://opengraph.githubassets.com/1/pablodiazjorge/rea-lab" width="160" alt="pablodiazjorge/rea-lab"></a></td><td><a href="https://github.com/pablodiazjorge/rea-lab"><b>rea-lab</b></a><br><sub>pablodiazjorge</sub></td><td>Windows + Ghidra 练习题和预注册的 REA 评测</td><td>✅ 是</td><td><sub>仓库卡片</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/chilliesdev/fmseasonhub-re"><b>fmseasonhub-re</b></a><br><sub>chilliesdev</sub></td><td>用 REA 拆解 FM Season Hub 应用的分析笔记</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/nicolvus/a6000-fw-decomp"><b>a6000-fw-decomp</b></a><br><sub>nicolvus</sub></td><td>用 REA 和 Ghidra 拆索尼 A6000 相机固件</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/glauberlima/open-scrantic"><b>open-scrantic</b></a><br><sub>glauberlima</sub></td><td>用 REA 逆向并重写的 1992 年 Johnny Castaway 屏保（Rust）</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/MiaAI-Lab/sparkDash"><b>sparkDash</b></a><br><sub>MiaAI-Lab</sub></td><td>集成 REA 长时分析任务、按需加载结果的多设备仪表盘</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/carlhako/keen-clone"><b>keen-clone</b></a><br><sub>carlhako</sub></td><td>用 REA + Ghidra 函数级还原的 Commander Keen 1 原生 Linux/SDL2 重实现</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/NathanKanaeru/samp-client-re"><b>samp-client-re</b></a><br><sub>NathanKanaeru</sub></td><td>用 REA/Ghidra 恢复架构的 SA-MP 0.3.DL-R1 clean-room 客户端重实现</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/CurLeaf/dsh-command-rea"><b>dsh-command-rea</b></a><br><sub>CurLeaf</sub></td><td>DSH /rea 斜杠命令，将逆向分析请求路由到 REA 技能与 MCP 工具。</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/giveen/decomp.anything"><b>decomp.anything</b></a><br><sub>giveen</sub></td><td>停更的匹配式反编译器 decomp.wtf 的活跃分支；增加了 Windows/Linux 二进制支持，并接入 REA，让 AI 也能逆向非游戏程序。</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/gryszzz/reverse-engineer-everything"><b>reverse-engineer-everything</b></a><br><sub>gryszzz</sub></td><td>基于 REA 引擎的本地工作台和调查工作室，用于有证据支持的软件分析，文件不上云。</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/romangalaxys10-spec/zcode-rea"><b>zcode-rea</b></a><br><sub>romangalaxys10-spec</sub></td><td>ZCode 插件，封装了官方 REA 工具包，让 AI 智能体能带证据地对闭源二进制、应用和网站做逆向。</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://github.com/horizon-rust/horizon"><img src="images/horizon-cover.jpg" width="160" alt="horizon-rust/horizon"></a></td><td><a href="https://github.com/horizon-rust/horizon"><b>horizon</b></a><br><sub>horizon-rust</sub></td><td>用 Rust 从零重写的 Minecraft Java 版 26.3 免费开源版。能打开你已有的世界并遵循相同规则，用数百个测试与原版对比验证。使用 REA 工具检查 Java 字节码。</td><td>✅ 是</td><td><sub>本仓库截图</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/nextcode4u/jEnesisDS-Decomp-REA"><b>jEnesisDS-Decomp-REA</b></a><br><sub>nextcode4u</sub></td><td>一个免费开源的闭源jEnesisDS 0.7.4（任天堂DS上的世嘉Genesis模拟器）静态反编译项目，使用REA和Ghidra完成，并包含逐字节匹配的ROM重建。</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td>—</td><td><a href="https://github.com/johnathanwbranson-commits/ReverseForge"><b>ReverseForge</b></a></td><td>一款免费的 Windows 桌面程序，把 REA 和其他逆向工具整合进一个图形界面，方便你分析闭源软件，然后把结果交给编程 AI。</td><td>✅ 是</td><td><sub>—</sub></td></tr>
<tr><td><a href="https://rea.tools/showcase/dx-ball/"><img src="images/showcase-dx-ball.png" width="160" alt="DX-Ball: sound-pan function"></a></td><td><a href="https://rea.tools/showcase/dx-ball/"><b>DX-Ball: sound-pan function</b></a></td><td>看 REA 把 DX-Ball 的一个音效函数还原成逐字节一致的 C</td><td>✅ 是</td><td><sub>本仓库截图</sub></td></tr>
<tr><td><a href="https://rea.tools/showcase/notion/"><img src="images/showcase-notion.png" width="160" alt="Notion: Electron clipboard bridge"></a></td><td><a href="https://rea.tools/showcase/notion/"><b>Notion: Electron clipboard bridge</b></a></td><td>跟着一次 Notion 复制操作，从页面一路追到 IPC 和主进程</td><td>✅ 是</td><td><sub>本仓库截图</sub></td></tr>
<tr><td><a href="https://rea.tools/showcase/th04/"><img src="images/showcase-th04.png" width="160" alt="TH04: PC-98 bullet-ring maths"></a></td><td><a href="https://rea.tools/showcase/th04/"><b>TH04: PC-98 bullet-ring maths</b></a></td><td>从 16 位 DOS 代码里找回东方幻想乡的弹幕角度算法</td><td>✅ 是</td><td><sub>本仓库截图</sub></td></tr>
<tr><td><a href="https://rea.tools/showcase/aegis/"><img src="images/showcase-aegis.png" width="160" alt="Aegis: TOTP code generation"></a></td><td><a href="https://rea.tools/showcase/aegis/"><b>Aegis: TOTP code generation</b></a></td><td>看清 Aegis 安卓应用是怎样生成两步验证码的</td><td>✅ 是</td><td><sub>本仓库截图</sub></td></tr>
<tr><td><a href="https://rea.tools/showcase/ctf/"><img src="images/showcase-ctf.png" width="160" alt="CTF: flag checker"></a></td><td><a href="https://rea.tools/showcase/ctf/"><b>CTF: flag checker</b></a></td><td>一步步解开 DownUnderCTF 2023 的逆向题</td><td>✅ 是</td><td><sub>本仓库截图</sub></td></tr>
</table>

</details>

<a id="atlas-data"></a>

## 数据与贡献

[data.json](data.json) 保存目录条目，[descriptions.json](descriptions.json) 保存展示简介；[skill-map.json](skill-map.json) 保存技术映射与来源证据；[llms.txt](llms.txt) 提供面向 Agent 的简明索引。

新增或纠错请先读 [CONTRIBUTING.md](CONTRIBUTING.md)，修改源数据后运行 `python render.py` 和 `python validate.py`，不要直接改生成的 README。部分排序采用 [stars.json](stars.json) 中的历史快照，不代表实时热度或质量排名。

---

另见 / 致谢：许多 REA 社区条目参考并核对了 [AIshihzong/awesome-reverse-engineer-anything](https://github.com/AIshihzong/awesome-reverse-engineer-anything)。

贡献指南见 [CONTRIBUTING.md](CONTRIBUTING.md)。许可：[CC0-1.0](LICENSE)。
