# HAP 项目导航

自动收录在 GitHub Release 中提供 `.hap`（HarmonyOS 应用包）附件的开源项目，按工具与实用程序、办公、影音娱乐、阅读、教育、代理工具、游戏、开发、网络浏览器、社交网络、其他分类展示，各类内按最新 Release 发布时间倒序排列。

- 数据更新：每天自动运行一次。
- 数据来源：GitHub Search API（harmonyos / openharmony / hap 关键词）+ 公共 Release 事件 + 手工种子仓库。
- 原始数据：`data/projects.json`。
- 中文简介：`data/descriptions_zh.json` 保存人工翻译及补全，优先于项目原始简介；分类覆盖仍保存在 `data/categories.json`。
- 仓库黑名单：`data/blocklist.json`，按仓库全名匹配（忽略大小写），被排除的项目不再收录或展示。
- 版本展示：优先显示最新 Release；最近含 `.hap` 附件的 Release 及下载信息仍保留在原始数据中。
- 消息推送：Actions 采集及提交成功后，通过 MeoW 推送本轮“今日更新”的日期及项目数量，点击通知打开本仓库的完整列表；无更新时也发送通知。通知正文不包含第三方项目简介及 Release 链接，以减少内容策略拒绝的可能。默认使用已配置的推送地址，可通过仓库 Secret `MEOW_PUSH_URL` 覆盖。推送失败会使工作流报错；若摘要仍返回业务状态码 403，需联系 MeoW 开发者核查策略。
- 本地预览推送：`python scripts/push_today_updates.py --dry-run`（不发送消息）。
- 本地预览完整列表：`python scripts/push_today_updates.py --dry-run --detailed`（仅预览，不用于发送）。

安装工具推荐：
[HoKit](https://github.com/yabi-zzh/HoKit)

<details>
<summary>分类口径</summary>

按应用的主要用途归类，每个项目只归入一个分类；“今日更新”另作汇总。当前项目已逐项复核，分类保存在 `data/categories.json`；新增项目先按名称和完整简介自动分类，再通过人工配置修正。

| 分类 | 收录范围 |
|:-----|:---------|
| 工具与实用程序 | 文件管理与传输、下载、输入法、密码与验证、AI 通用助手、远程桌面、设备与路由管理、系统工具及生活实用应用 |
| 办公 | 邮件、笔记、待办、日记、写作、翻译、白板及事务协同 |
| 影音娱乐 | 音乐、视频、直播、播客、相册与插画浏览、音视频创作处理、AI 角色扮演及桌宠 |
| 阅读 | 小说、漫画、电子书、听书、RSS、文献及文化内容阅读 |
| 教育 | 背词与词典、Anki、刷题、课表与教务、学生校园服务及 Scratch 积木编程 |
| 代理工具 | VPN、代理客户端、组网与隧道工具及其管理面板 |
| 游戏 | 游戏本体、游戏模拟器、启动器、游戏串流及游戏配套工具 |
| 开发 | IDE、终端、编程代理与 Harness、调试测试、组件框架、构建流水线及开发示例 |
| 网络浏览器 | 通用浏览器、Web 应用容器及 PWA 管理器 |
| 社交网络 | 即时通信、社交平台、论坛及社区客户端 |
| 其他 | 现有信息不足以确认主要用途的项目，待补充说明后复核 |

边界说明：专用应用按实际用途归类，使用 WebView 不影响其归属；“免代理”“仅供学习交流”以及简介中的技术栈不单独决定分类。远程桌面归工具，游戏串流归游戏；校园安全事件处置归办公，学生教务服务归教育；词典归教育，文化读物和听书归阅读。

</details>

<!-- HAP_TABLE_START -->
<!-- 自动生成，请勿手动编辑 -->
**共收录 589 个项目** · 更新于 2027-01-02T04:48 (UTC)

<a id="hap-menu" name="hap-menu"></a>

- [今日更新：47](#hap-today)
- [工具与实用程序：152](#hap-utilities)
- [办公：20](#hap-office)
- [影音娱乐：109](#hap-media)
- [阅读：56](#hap-reading)
- [教育：25](#hap-education)
- [代理工具：46](#hap-proxy)
- [游戏：39](#hap-games)
- [开发：85](#hap-development)
- [网络浏览器：17](#hap-browsers)
- [社交网络：40](#hap-social)
- [其他：0](#hap-other)

<a id="hap-today" name="hap-today"></a>

<details open>
<summary><strong>今日更新</strong>（47 个项目）</summary>

统计日期：2027-01-01（UTC），项目同时保留在下方原分类中。

| 项目 | 简介 | ⭐ Stars | 📅 更新日期 | 🏷️ 最新版本 |
|:-----|:-----|:-------:|:-----------:|:------------|
| [**ClashBox-Enhanced**](https://github.com/ykandbl/ClashBox-Enhanced)<br><sub>ykandbl</sub> | HarmonyOS NEXT 版 ClashBox 自维护增强分支，改进 VPN 稳定性、订阅兼容性、节点测试并提… | 38 | 2027-01-01 | [v2.<wbr>5.<wbr>0](https://github.com/ykandbl/ClashBox-Enhanced/releases/tag/v2.5.0) |
| [**next-orca-harmony**](https://github.com/warecast/next-orca-harmony)<br><sub>warecast</sub> | Orca（Next Orca）非官方社区鸿蒙客户端 | 11 | 2027-01-01 | [v2027.<wbr>1.<wbr>4](https://github.com/warecast/next-orca-harmony/releases/tag/v2027.1.4) |
| [**Pvz-Gardendless-harmony**](https://github.com/WingedFin1251/Pvz-Gardendless-harmony)<br><sub>WingedFin1251</sub> | Pvz Gardendless的鸿蒙移植版 | 10 | 2027-01-01 | [v0.<wbr>16.<wbr>44](https://github.com/WingedFin1251/Pvz-Gardendless-harmony/releases/tag/v0.16.44) |
| [**PiliPro**](https://github.com/Oearawa/PiliPro)<br><sub>Oearawa</sub> | 基于 PiliPlus 适配的鸿蒙版（HarmonyOS NEXT）第三方客户端，内置多线程拉流加速，提升高码率视… | 7 | 2027-01-01 | [2.<wbr>2.<wbr>2.<wbr>270102](https://github.com/Oearawa/PiliPro/releases/tag/2.2.2.270102) |
| [**Hupu_Luna**](https://github.com/FluxMind-O/Hupu_Luna)<br><sub>FluxMind-O</sub> | 纯净轻快的 HarmonyOS  第三方虎扑客户端 | 13 | 2027-01-01 | [v0.<wbr>14.<wbr>0](https://github.com/FluxMind-O/Hupu_Luna/releases/tag/v0.14.0) |
| [**mrds-harmony**](https://github.com/lujih/mrds-harmony)<br><sub>lujih</sub> | 「每日大赛」的非官方鸿蒙客户端，支持图文浏览和视频播放（含成人内容） | 10 | 2027-01-01 | [v1.<wbr>9.<wbr>3](https://github.com/lujih/mrds-harmony/releases/tag/v1.9.3) |
| [**NHShelf**](https://github.com/styxyyc/NHShelf)<br><sub>styxyyc</sub> | 18+ \| 本地优先的跨平台漫画阅读器与个人书库。Local-<wbr>first comic reader and lib… | 4 | 2027-01-01 | [v6.<wbr>1.<wbr>2](https://github.com/styxyyc/NHShelf/releases/tag/v6.1.2) |
| [**Flutify**](https://github.com/is-hp-is-mad/Flutify)<br><sub>is-hp-is-mad</sub> | Flutter + Rust 驱动的跨平台 Spotify 第三方客户端，支持 HarmonyOS 等多端 | 317 | 2027-01-01 | [v1.<wbr>0.<wbr>643-<wbr>selftest](https://github.com/is-hp-is-mad/Flutify/releases/tag/v1.0.643-selftest) |
| [**aegisub-ohos**](https://github.com/qiorz/aegisub-ohos)<br><sub>qiorz</sub> | Aegisub 移植到鸿蒙（OHOS）arm64 | 0 | 2027-01-01 | [v1.<wbr>4.<wbr>1](https://github.com/qiorz/aegisub-ohos/releases/tag/v1.4.1) |
| [**lingxi-flow-agent**](https://github.com/XCNXNXNX/lingxi-flow-agent)<br><sub>XCNXNXNX</sub> | 灵犀流序（Lingxi Flow）：运行在 HarmonyOS NEXT 上的 AI 智能体（Agent）个人助理… | 6 | 2027-01-01 | [v2.<wbr>0.<wbr>0](https://github.com/XCNXNXNX/lingxi-flow-agent/releases/tag/v2.0.0) |
| [**tvbox-harmony**](https://github.com/Wyf841015/tvbox-harmony)<br><sub>Wyf841015</sub> | 鸿视 — HarmonyOS TVBox /<wbr> 影视仓客户端（ArkTS + QuickJS + 规则驱动 Guar… | 9 | 2027-01-01 | [v0.<wbr>16.<wbr>0](https://github.com/Wyf841015/tvbox-harmony/releases/tag/v0.16.0) |
| [**ReadRss**](https://github.com/junytang/ReadRss)<br><sub>junytang</sub> | 鸿蒙平台 RSS 阅读器 | 0 | 2027-01-01 | [harmonyos-<wbr>v1.<wbr>5.<wbr>4](https://github.com/junytang/ReadRss/releases/tag/harmonyos-v1.5.4) |
| [**BYKEY-release**](https://github.com/muleos/BYKEY-release)<br><sub>muleos</sub> | BY KEY｜鸿蒙手机端比亚迪蓝牙数字钥匙 App（沿用官方手表钥匙授权通道）。只发安装包，仅提供 HAP。 | 22 | 2027-01-01 | [v2.<wbr>5.<wbr>7](https://github.com/muleos/BYKEY-release/releases/tag/v2.5.7) |
| [**XPlayer**](https://github.com/sanren1/XPlayer)<br><sub>sanren1</sub> | 面向 HarmonyOS 平板的开源视频播放器（AVPlayer /<wbr> mpv 双引擎）。支持本地文件夹与海报墙、N… | 2 | 2027-01-01 | [v1.<wbr>3.<wbr>2](https://github.com/sanren1/XPlayer/releases/tag/v1.3.2) |
| [**liuli-browser**](https://github.com/GUIGUIJI/liuli-browser)<br><sub>GUIGUIJI</sub> | 流璃浏览器 Liuli Browser：Safari 风格 × 鸿蒙沉浸光感浏览器（HarmonyOS ArkTS… | 1 | 2027-01-01 | [v1.<wbr>1.<wbr>1](https://github.com/GUIGUIJI/liuli-browser/releases/tag/v1.1.1) |
| [**reddy**](https://github.com/hyjprprr/reddy)<br><sub>hyjprprr</sub> | Reddy 是一款基于 HarmonyOS NEXT 的 Redis 图形化客户端，面向手机、平板与 2in1 设… | 1 | 2027-01-01 | [v2.<wbr>0.<wbr>0](https://github.com/hyjprprr/reddy/releases/tag/v2.0.0) |
| [**pilink**](https://github.com/chai2shi-spec/pilink)<br><sub>chai2shi-spec</sub> | 原生鸿蒙B站客户端，集成空降助手，手势操控，ai总结，云同步数据功能。流畅又丰富。 | 33 | 2027-01-01 | [v1.<wbr>3.<wbr>3](https://github.com/chai2shi-spec/pilink/releases/tag/v1.3.3) |
| [**Cimoc**](https://github.com/SYTKILLER/Cimoc)<br><sub>SYTKILLER</sub> | 原生鸿蒙（API 24）下的免费漫画阅读器软件。 | 6 | 2027-01-01 | [v1.<wbr>6.<wbr>0](https://github.com/SYTKILLER/Cimoc/releases/tag/v1.6.0) |
| [**ShinkiEMU**](https://github.com/Project-Shinkirou/ShinkiEMU)<br><sub>Project-Shinkirou</sub> | 跨平台视觉小说库管理器与原生引擎内核（Windows、Linux、macOS、Android、iOS、OpenHa… | 26 | 2027-01-01 | [1.<wbr>0.<wbr>1](https://github.com/Project-Shinkirou/ShinkiEMU/releases/tag/1.0.1) |
| [**balabala**](https://github.com/hyfdracula/balabala)<br><sub>hyfdracula</sub> | BalaBala — 100% 鸿蒙原生 (HarmonyOS NEXT API 26 /<wbr> ArkTS) 开源 B… | 54 | 2027-01-01 | [v1.<wbr>8.<wbr>23](https://github.com/hyfdracula/balabala/releases/tag/v1.8.23) |
| [**remote-control**](https://github.com/Peteroooooooo/remote-control)<br><sub>Peteroooooooo</sub> | 免账号跨平台远程桌面、终端与 AI Agent 控制工具，支持 Windows、macOS、Linux、Andro… | 1,111 | 2027-01-01 | [v1.<wbr>5.<wbr>8-<wbr>prerelease.<wbr>1](https://github.com/Peteroooooooo/remote-control/releases/tag/v1.5.8-prerelease.1) |
| [**dsh-ohos**](https://github.com/dengxiangtian114-cloud/dsh-ohos)<br><sub>dengxiangtian114-cloud</sub> | DeepSeek Harness 的鸿蒙应用外壳 | 1 | 2027-01-01 | [v0.<wbr>2.<wbr>14](https://github.com/dengxiangtian114-cloud/dsh-ohos/releases/tag/v0.2.14) |
| [**Homowarden**](https://github.com/DreamistW/Homowarden)<br><sub>DreamistW</sub> | 跨平台开源密码管理应用 Bitwarden 的鸿蒙平台实现 | 47 | 2027-01-01 | [oh-<wbr>v2.<wbr>1.<wbr>5](https://github.com/DreamistW/Homowarden/releases/tag/oh-v2.1.5) |
| [**counter**](https://github.com/Fourleven/counter)<br><sub>Fourleven</sub> | 连接自建 Hermes Agent 的鸿蒙客户端，支持对话、审批、通知与内嵌 Tailscale | 2 | 2027-01-01 | [v1.<wbr>1.<wbr>0](https://github.com/Fourleven/counter/releases/tag/v1.1.0) |
| [**PixLume**](https://github.com/SYTKILLER/PixLume)<br><sub>SYTKILLER</sub> | 为 HarmonyOS 打造的原生轻量级 Pixiv 第三方客户端。 \| A native lightweight… | 12 | 2027-01-01 | [v1.<wbr>7.<wbr>2](https://github.com/SYTKILLER/PixLume/releases/tag/v1.7.2) |
| [**via-on-HarmonyOS**](https://github.com/morozov130300/via-on-HarmonyOS)<br><sub>morozov130300</sub> | 对via进行完整鸿蒙移植。 | 20 | 2027-01-01 | [v7.<wbr>7.<wbr>0-<wbr>nightly-<wbr>build](https://github.com/morozov130300/via-on-HarmonyOS/releases/tag/v7.7.0-nightly-build) |
| [**NeriPlayer-HarmonyOS**](https://github.com/suyunxing/NeriPlayer-HarmonyOS)<br><sub>suyunxing</sub> | NeriPlayer的HarmonyOS移植 | 30 | 2027-01-01 | [v1.<wbr>6.<wbr>0-<wbr>beta.<wbr>1](https://github.com/suyunxing/NeriPlayer-HarmonyOS/releases/tag/v1.6.0-beta.1) |
| [**LxMine**](https://github.com/YuriLin1028/LxMine)<br><sub>YuriLin1028</sub> | LxMine：融合 LX Music 音源与 Mineradio 沉浸视觉的跨端音乐播放器（Windows /<wbr> H… | 69 | 2027-01-01 | [v1.<wbr>4.<wbr>3](https://github.com/YuriLin1028/LxMine/releases/tag/v1.4.3) |
| [**onedm-harmonyos**](https://github.com/zuoshuo3/onedm-harmonyos)<br><sub>zuoshuo3</sub> | OneDM 鸿蒙版（仓库未提供简介） | 9 | 2027-01-01 | [v3.<wbr>1.<wbr>421](https://github.com/zuoshuo3/onedm-harmonyos/releases/tag/v3.1.421) |
| [**ente-auth-harmonyos**](https://github.com/october-pig/ente-auth-harmonyos)<br><sub>october-pig</sub> | Ente Auth 的 ArkTS／ArkUI 原生鸿蒙移植——非官方社区项目，Alpha／开发中 | 0 | 2027-01-01 | [v0.<wbr>2.<wbr>0-<wbr>alpha](https://github.com/october-pig/ente-auth-harmonyos/releases/tag/v0.2.0-alpha) |
| [**Android-SSH-Codex**](https://github.com/wkj2333666/Android-SSH-Codex)<br><sub>wkj2333666</sub> | Codex 桌面风格移动界面，可在 Android 与 OpenHarmony 上通过 SSH 安全控制远程 Codex | 4 | 2027-01-01 | [v0.<wbr>5.<wbr>13](https://github.com/wkj2333666/Android-SSH-Codex/releases/tag/v0.5.13) |
| [**SecureVault**](https://github.com/NovanJex/SecureVault)<br><sub>NovanJex</sub> | 本地优先的桌面密码管理器，支持 Windows、macOS、Linux 与 HarmonyOS PC（Tauri … | 6 | 2027-01-01 | [v1.<wbr>10.<wbr>1](https://github.com/NovanJex/SecureVault/releases/tag/v1.10.1) |
| [**SecureVault-Mobile**](https://github.com/NovanJex/SecureVault-Mobile)<br><sub>NovanJex</sub> | 本地优先的移动端密码管理与双重验证器，支持 HarmonyOS NEXT、Android 与 iOS；基于共享 R… | 2 | 2027-01-01 | [v1.<wbr>1.<wbr>1](https://github.com/NovanJex/SecureVault-Mobile/releases/tag/v1.1.1) |
| [**lessagent**](https://github.com/DASungta/lessagent)<br><sub>DASungta</sub> | 简码（LessAgent）— 独立第三方 T3 Code 鸿蒙原生客户端（ArkTS /<wbr> ArkUI）｜Indep… | 12 | 2027-01-01 | [v0.<wbr>1.<wbr>31](https://github.com/DASungta/lessagent/releases/tag/v0.1.31) |
| [**NeoWarp-for-HarmonyOS**](https://github.com/NeoWarpEditor/NeoWarp-for-HarmonyOS)<br><sub>NeoWarpEditor</sub> | 适配HarmonyOS的NeoWarp，一款基于TurboWarp的全功能编辑器，https:/<wbr>/<wbr>github.<wbr>c… | 4 | 2027-01-01 | [1.<wbr>0.<wbr>0](https://github.com/NeoWarpEditor/NeoWarp-for-HarmonyOS/releases/tag/1.0.0) |
| [**CFLark-Harmony**](https://github.com/Bailin-Love/CFLark-Harmony)<br><sub>Bailin-Love</sub> | CFLark（CFLark-<wbr>Harmony）：鸿蒙 HarmonyOS NEXT 原生 Cloudflare 节点… | 37 | 2027-01-01 | [v1.<wbr>4.<wbr>7](https://github.com/Bailin-Love/CFLark-Harmony/releases/tag/v1.4.7) |
| [**MuLi**](https://github.com/yqamm/MuLi)<br><sub>yqamm</sub> | 鸿蒙端bilibili移植 | 5 | 2027-01-01 | [V2.<wbr>2.<wbr>6](https://github.com/yqamm/MuLi/releases/tag/V2.2.6) |
| [**KgdDesk**](https://github.com/KGDJudy/KgdDesk)<br><sub>KGDJudy</sub> | KgdDesk 远程控制软件 · 自用远程桌面套件：鸿蒙手机/<wbr>平板客户端 + Windows 被控端 + 鸿蒙 P… | 5 | 2027-01-01 | [windows-<wbr>v1.<wbr>7.<wbr>8](https://github.com/KGDJudy/KgdDesk/releases/tag/windows-v1.7.8) |
| [**orca-harmony**](https://github.com/Gelis826/orca-harmony)<br><sub>Gelis826</sub> | Orca（Orcea）鸿蒙社区适配版，作为桌面端编码代理配对端，支持会话、代码 Diff、交互式终端与任务自动化 | 11 | 2027-01-01 | [v0.<wbr>0.<wbr>89-<wbr>hm.<wbr>4](https://github.com/Gelis826/orca-harmony/releases/tag/v0.0.89-hm.4) |
| [**osmium-next**](https://github.com/heing8848/osmium-next)<br><sub>heing8848</sub> | 4K 240FPS 免费开源远程桌面 & Tailscale 原生直连｜支持 3D 游戏硬件 HID 键鼠、BBR… | 16 | 2027-01-01 | [next-<wbr>3.<wbr>0.<wbr>1](https://github.com/heing8848/osmium-next/releases/tag/next-3.0.1) |
| [**Soutu-ohos-release**](https://github.com/muleos/Soutu-ohos-release)<br><sub>muleos</sub> | 搜图神器Lite（com.<wbr>hmos.<wbr>soutulite）鸿蒙侧载包发布 | 1 | 2027-01-01 | [v2.<wbr>5.<wbr>30](https://github.com/muleos/Soutu-ohos-release/releases/tag/v2.5.30) |
| [**MiHome-Client**](https://github.com/SKL-666666/MiHome-Client)<br><sub>SKL-666666</sub> | 鸿蒙版米家移植 —— HarmonyOS NEXT 上的第三方米家客户端米居 | 31 | 2027-01-01 | [v1.<wbr>6.<wbr>0](https://github.com/SKL-666666/MiHome-Client/releases/tag/v1.6.0) |
| [**pocket-harness-ohos**](https://github.com/snoworwind/pocket-harness-ohos)<br><sub>snoworwind</sub> | DeepSeek Harness 的 HarmonyOS 原生版：官方 Web GUI + IEC 原生执行核 +… | 3 | 2027-01-01 | [v0.<wbr>3.<wbr>0.<wbr>4](https://github.com/snoworwind/pocket-harness-ohos/releases/tag/v0.3.0.4) |
| [**harmonyos**](https://github.com/KettuAI/harmonyos)<br><sub>KettuAI</sub> | Kettu 鸿蒙版（社区驱动）：原生 ArkTS／ArkUI 配对端，可端到端加密管理电脑上的 Claude Co… | 12 | 2027-01-01 | [v0.<wbr>1.<wbr>33](https://github.com/KettuAI/harmonyos/releases/tag/v0.1.33) |
| [**MoviePilot-App**](https://github.com/jxxghp/MoviePilot-App)<br><sub>jxxghp</sub> | MoviePilot Apple · Android · HarmonyOS NEXT 全原生客户端 | 200 | 2027-01-01 | [v2.<wbr>2.<wbr>3](https://github.com/jxxghp/MoviePilot-App/releases/tag/v2.2.3) |
| [**NexHub**](https://github.com/nexhub-app/NexHub)<br><sub>nexhub-app</sub> | NexHub 是一个基于 Flutter 构建的跨平台媒体聚合客户端，把「动漫、漫画、小说、影视、音频、直播」内容… | 120 | 2027-01-01 | [v4.<wbr>0.<wbr>0-<wbr>beta.<wbr>11](https://github.com/nexhub-app/NexHub/releases/tag/v4.0.0-beta.11) |
| [**VeneraX**](https://github.com/Kyosee/VeneraX)<br><sub>Kyosee</sub> | 基于 Venera 增强的跨平台漫画阅读器，支持 AI 翻译、鸿蒙系统及更多功能。 \| An enhanced, … | 1,596 | 2027-01-01 | [v3.<wbr>0.<wbr>8](https://github.com/Kyosee/VeneraX/releases/tag/v3.0.8) |

[↑ 返回菜单](#hap-menu)

</details>

<a id="hap-utilities" name="hap-utilities"></a>

<details open>
<summary><strong>工具与实用程序</strong>（152 个项目）</summary>

| 项目 | 简介 | ⭐ Stars | 📅 更新日期 | 🏷️ 最新版本 |
|:-----|:-----|:-------:|:-----------:|:------------|
| [**MatchdaySiu**](https://github.com/FakeCarinoS/MatchdaySiu)<br><sub>FakeCarinoS</sub> | HarmonyOS 足球赛程与主队数据中心：五大联赛与欧冠赛程、积分榜、阵容、球队资料与新闻 | 0 | 2027-01-02 | [v0.<wbr>2.<wbr>0](https://github.com/FakeCarinoS/MatchdaySiu/releases/tag/v0.2.0) |
| [**lingxi-flow-agent**](https://github.com/XCNXNXNX/lingxi-flow-agent)<br><sub>XCNXNXNX</sub> | 灵犀流序（Lingxi Flow）：运行在 HarmonyOS NEXT 上的 AI 智能体（Agent）个人助理… | 6 | 2027-01-01 | [v2.<wbr>0.<wbr>0](https://github.com/XCNXNXNX/lingxi-flow-agent/releases/tag/v2.0.0) |
| [**BYKEY-release**](https://github.com/muleos/BYKEY-release)<br><sub>muleos</sub> | BY KEY｜鸿蒙手机端比亚迪蓝牙数字钥匙 App（沿用官方手表钥匙授权通道）。只发安装包，仅提供 HAP。 | 22 | 2027-01-01 | [v2.<wbr>5.<wbr>7](https://github.com/muleos/BYKEY-release/releases/tag/v2.5.7) |
| [**remote-control**](https://github.com/Peteroooooooo/remote-control)<br><sub>Peteroooooooo</sub> | 免账号跨平台远程桌面、终端与 AI Agent 控制工具，支持 Windows、macOS、Linux、Andro… | 1,111 | 2027-01-01 | [v1.<wbr>5.<wbr>8-<wbr>prerelease.<wbr>1](https://github.com/Peteroooooooo/remote-control/releases/tag/v1.5.8-prerelease.1) |
| [**Homowarden**](https://github.com/DreamistW/Homowarden)<br><sub>DreamistW</sub> | 跨平台开源密码管理应用 Bitwarden 的鸿蒙平台实现 | 47 | 2027-01-01 | [oh-<wbr>v2.<wbr>1.<wbr>5](https://github.com/DreamistW/Homowarden/releases/tag/oh-v2.1.5) |
| [**onedm-harmonyos**](https://github.com/zuoshuo3/onedm-harmonyos)<br><sub>zuoshuo3</sub> | OneDM 鸿蒙版（仓库未提供简介） | 9 | 2027-01-01 | [v3.<wbr>1.<wbr>421](https://github.com/zuoshuo3/onedm-harmonyos/releases/tag/v3.1.421) |
| [**ente-auth-harmonyos**](https://github.com/october-pig/ente-auth-harmonyos)<br><sub>october-pig</sub> | Ente Auth 的 ArkTS／ArkUI 原生鸿蒙移植——非官方社区项目，Alpha／开发中 | 0 | 2027-01-01 | [v0.<wbr>2.<wbr>0-<wbr>alpha](https://github.com/october-pig/ente-auth-harmonyos/releases/tag/v0.2.0-alpha) |
| [**SecureVault**](https://github.com/NovanJex/SecureVault)<br><sub>NovanJex</sub> | 本地优先的桌面密码管理器，支持 Windows、macOS、Linux 与 HarmonyOS PC（Tauri … | 6 | 2027-01-01 | [v1.<wbr>10.<wbr>1](https://github.com/NovanJex/SecureVault/releases/tag/v1.10.1) |
| [**SecureVault-Mobile**](https://github.com/NovanJex/SecureVault-Mobile)<br><sub>NovanJex</sub> | 本地优先的移动端密码管理与双重验证器，支持 HarmonyOS NEXT、Android 与 iOS；基于共享 R… | 2 | 2027-01-01 | [v1.<wbr>1.<wbr>1](https://github.com/NovanJex/SecureVault-Mobile/releases/tag/v1.1.1) |
| [**CFLark-Harmony**](https://github.com/Bailin-Love/CFLark-Harmony)<br><sub>Bailin-Love</sub> | CFLark（CFLark-<wbr>Harmony）：鸿蒙 HarmonyOS NEXT 原生 Cloudflare 节点… | 37 | 2027-01-01 | [v1.<wbr>4.<wbr>7](https://github.com/Bailin-Love/CFLark-Harmony/releases/tag/v1.4.7) |
| [**KgdDesk**](https://github.com/KGDJudy/KgdDesk)<br><sub>KGDJudy</sub> | KgdDesk 远程控制软件 · 自用远程桌面套件：鸿蒙手机/<wbr>平板客户端 + Windows 被控端 + 鸿蒙 P… | 5 | 2027-01-01 | [windows-<wbr>v1.<wbr>7.<wbr>8](https://github.com/KGDJudy/KgdDesk/releases/tag/windows-v1.7.8) |
| [**osmium-next**](https://github.com/heing8848/osmium-next)<br><sub>heing8848</sub> | 4K 240FPS 免费开源远程桌面 & Tailscale 原生直连｜支持 3D 游戏硬件 HID 键鼠、BBR… | 16 | 2027-01-01 | [next-<wbr>3.<wbr>0.<wbr>1](https://github.com/heing8848/osmium-next/releases/tag/next-3.0.1) |
| [**Soutu-ohos-release**](https://github.com/muleos/Soutu-ohos-release)<br><sub>muleos</sub> | 搜图神器Lite（com.<wbr>hmos.<wbr>soutulite）鸿蒙侧载包发布 | 1 | 2027-01-01 | [v2.<wbr>5.<wbr>30](https://github.com/muleos/Soutu-ohos-release/releases/tag/v2.5.30) |
| [**MiHome-Client**](https://github.com/SKL-666666/MiHome-Client)<br><sub>SKL-666666</sub> | 鸿蒙版米家移植 —— HarmonyOS NEXT 上的第三方米家客户端米居 | 31 | 2027-01-01 | [v1.<wbr>6.<wbr>0](https://github.com/SKL-666666/MiHome-Client/releases/tag/v1.6.0) |
| [**desk-mate**](https://github.com/SupremacySakura/desk-mate)<br><sub>SupremacySakura</sub> | 桌伴副屏（DeskMate）：一根 USB-<wbr>C 线，将鸿蒙（HarmonyOS NEXT）与 Android 平板… | 95 | 2026-12-31 | [v2.<wbr>6.<wbr>1](https://github.com/SupremacySakura/desk-mate/releases/tag/v2.6.1) |
| [**123Pan-Harmony**](https://github.com/weige146/123Pan-Harmony)<br><sub>weige146</sub> | 123云盘第三方鸿蒙原生客户端 | 5 | 2026-12-31 | [v1.<wbr>2.<wbr>8](https://github.com/weige146/123Pan-Harmony/releases/tag/v1.2.8) |
| [**YunX-HarmonyOS**](https://github.com/hanx591/YunX-HarmonyOS)<br><sub>hanx591</sub> | 云析（YunX）鸿蒙版，支持网盘分享链接与视频的解析和下载 | 11 | 2026-12-31 | [v1.<wbr>0.<wbr>41](https://github.com/hanx591/YunX-HarmonyOS/releases/tag/v1.0.41) |
| [**hermee-app**](https://github.com/PeninsulaWhispering/hermee-app)<br><sub>PeninsulaWhispering</sub> | 鹤觅 — Hermes Agent 的第三方鸿蒙客户端 · 连接自建网关 · 在手机上随时与 AI 助手对话 | 3 | 2026-12-31 | [v1.<wbr>0.<wbr>21](https://github.com/PeninsulaWhispering/hermee-app/releases/tag/v1.0.21) |
| [**lvlian-view-hm**](https://github.com/fhf2022/lvlian-view-hm)<br><sub>fhf2022</sub> | 联文件｜基于 ArkTS /<wbr> ArkUI 的 HarmonyOS NEXT 第三方绿联 NAS 文件管理器，支持图… | 3 | 2026-12-31 | [v1.<wbr>0.<wbr>27](https://github.com/fhf2022/lvlian-view-hm/releases/tag/v1.0.27) |
| [**qmart**](https://github.com/llnode/qmart)<br><sub>llnode</sub> | Qmart — HarmonyOS NEXT 原生应用商店与侧载平台 (https:/<wbr>/<wbr>mart.<wbr>qabc.<wbr>net) | 48 | 2026-12-31 | [v1.<wbr>0.<wbr>75](https://github.com/llnode/qmart/releases/tag/v1.0.75) |
| [**fusion-desk**](https://github.com/dahai80/fusion-desk)<br><sub>dahai80</sub> | 本地优先的远程桌面工具，基于 Headscale/<wbr>WireGuard 组网、无需公网端口且失败即拒绝；macOS … | 1 | 2026-12-31 | [v0.<wbr>5.<wbr>6](https://github.com/dahai80/fusion-desk/releases/tag/v0.5.6) |
| [**KomiStore-HarmonyOS**](https://github.com/taslord/KomiStore-HarmonyOS)<br><sub>taslord</sub> | Komi Store 鸿蒙版（HarmonyOS 7 /<wbr> API 26 原生 ArkTS）：GitHub 开源软件… | 19 | 2026-12-31 | [v1.<wbr>4.<wbr>10](https://github.com/taslord/KomiStore-HarmonyOS/releases/tag/v1.4.10) |
| [**ParallelWin**](https://github.com/hackeris/ParallelWin)<br><sub>hackeris</sub> | 基于 PocketNT 移植的鸿蒙 PC /<wbr> 平板 Windows 11 运行环境，支持镜像导入与触控操作 | 10 | 2026-12-30 | [v0.<wbr>1.<wbr>2](https://github.com/hackeris/ParallelWin/releases/tag/v0.1.2) |
| [**UUHarmony**](https://github.com/real-LEONEAST/UUHarmony)<br><sub>real-LEONEAST</sub> | 面向鸿蒙手机、折叠屏、平板与电脑的开源远程桌面工具，兼容网易 UU 远程，支持多屏远控、远程光标、按键方案、文件传… | 8 | 2026-12-30 | [v1.<wbr>3.<wbr>0](https://github.com/real-LEONEAST/UUHarmony/releases/tag/v1.3.0) |
| [**oppo-moondrop-buds-hmos**](https://github.com/GUIGUIJI/oppo-moondrop-buds-hmos)<br><sub>GUIGUIJI</sub> | HarmonyOS 蓝牙耳机管理工具，支持 OPPO Enco /<wbr> 一加 /<wbr> realme /<wbr> 水月雨 PILL … | 1 | 2026-12-30 | [v1.<wbr>0.<wbr>2](https://github.com/GUIGUIJI/oppo-moondrop-buds-hmos/releases/tag/v1.0.2) |
| [**ha-companion-harmonyos**](https://github.com/duanyudan86/ha-companion-harmonyos)<br><sub>duanyudan86</sub> | 面向 HarmonyOS NEXT 的 Home Assistant 原生伴侣应用。 | 8 | 2026-12-29 | [v1.<wbr>4.<wbr>7](https://github.com/duanyudan86/ha-companion-harmonyos/releases/tag/v1.4.7) |
| [**HMOSHapURL**](https://github.com/xiaobaigroup/HMOSHapURL)<br><sub>xiaobaigroup</sub> | 一个鸿蒙应用仓库收藏集，致力于收藏展示适配鸿蒙平台项目 | 110 | 2026-12-29 | [2.<wbr>0.<wbr>4](https://github.com/xiaobaigroup/HMOSHapURL/releases/tag/2.0.4) |
| [**localsend-ohos**](https://github.com/Jupiter0818/localsend-ohos)<br><sub>Jupiter0818</sub> | LocalSend 鸿蒙原生版：基于 ArkTS/<wbr>ArkUI 与 Rust NAPI 内核的局域网文件互传工具 | 2 | 2026-12-29 | [v0.<wbr>1.<wbr>0](https://github.com/Jupiter0818/localsend-ohos/releases/tag/v0.1.0) |
| [**HarmoNiLink**](https://github.com/Octopustank/HarmoNiLink)<br><sub>Octopustank</sub> | 原生HarmonyOS平台尼康相机蓝牙GPS信息传输工具 | 13 | 2026-12-29 | [v2.<wbr>5.<wbr>7](https://github.com/Octopustank/HarmoNiLink/releases/tag/v2.5.7) |
| [**Harmonios**](https://github.com/oboard/Harmonios)<br><sub>oboard</sub> | 果易通：面向鸿蒙和 Android 的 iOS 应用兼容运行环境 | 158 | 2026-12-29 | [v0.<wbr>3.<wbr>0](https://github.com/oboard/Harmonios/releases/tag/v0.3.0) |
| [**HandySend**](https://github.com/springtwr/HandySend)<br><sub>springtwr</sub> | 鸿蒙跨设备文件传输应用，兼容 LocalSend 协议与互传联盟（MTA） | 4 | 2026-12-28 | [v2.<wbr>9.<wbr>1](https://github.com/springtwr/HandySend/releases/tag/v2.9.1) |
| [**kelivo**](https://github.com/Chevey339/kelivo)<br><sub>Chevey339</sub> | Flutter 编写的 LLM 聊天客户端，支持移动端与桌面端 | 5,270 | 2026-12-28 | [v1.<wbr>3.<wbr>11](https://github.com/Chevey339/kelivo/releases/tag/v1.3.11) |
| [**quietstart-pro**](https://github.com/thx853068675-dev/quietstart-pro)<br><sub>thx853068675-dev</sub> | 轻启 Pro · HarmonyOS 自动化与网络工具预览版发布 | 37 | 2026-12-28 | [v1.<wbr>0.<wbr>9-<wbr>preview-<wbr>1340173](https://github.com/thx853068675-dev/quietstart-pro/releases/tag/v1.0.9-preview-1340173) |
| [**quietstart**](https://github.com/thx853068675-dev/quietstart)<br><sub>thx853068675-dev</sub> | HarmonyOS 原生页面控件识别辅助工具。按提示对页面识别与学习，自动生成规则。 | 370 | 2026-12-28 | [v1.<wbr>3.<wbr>5](https://github.com/thx853068675-dev/quietstart/releases/tag/v1.3.5) |
| [**ARCUS**](https://github.com/LQME333/ARCUS)<br><sub>LQME333</sub> | 同一 Wi‑Fi 下在 Mac、Windows、Linux、Android、HarmonyOS 与网页间传输文件、… | 0 | 2026-12-27 | [v1.<wbr>0.<wbr>7](https://github.com/LQME333/ARCUS/releases/tag/v1.0.7) |
| [**site-mark**](https://github.com/WikG1018/site-mark)<br><sub>WikG1018</sub> | 无广告、离线优先的工程水印相机——Android（稳定）、HarmonyOS NEXT 原生、iOS（签名中）；使… | 3 | 2026-12-27 | [v1.<wbr>0.<wbr>37](https://github.com/WikG1018/site-mark/releases/tag/v1.0.37) |
| [**YunX-Harmony**](https://github.com/Alanine-gH/YunX-Harmony)<br><sub>Alanine-gH</sub> | 云析（YunX）鸿蒙原生版，支持网盘分享链接与视频平台解析高速下载 | 1 | 2026-12-27 | [0.<wbr>0.<wbr>2](https://github.com/Alanine-gH/YunX-Harmony/releases/tag/0.0.2) |
| [**carkey-harmony**](https://github.com/w-async-owl/carkey-harmony)<br><sub>w-async-owl</sub> | 适用于比亚迪秦 Plus 老钥匙的 HarmonyOS 手机钥匙：BLE 无感解锁、车况与控车、ESP32 车机联… | 1 | 2026-12-27 | [v1.<wbr>4.<wbr>5](https://github.com/w-async-owl/carkey-harmony/releases/tag/v1.4.5) |
| [**orca-ohos**](https://github.com/VitoCoooper/orca-ohos)<br><sub>VitoCoooper</sub> | Orca 鸿蒙版客户端（仓库未提供简介） | 1 | 2026-12-26 | [v1.<wbr>0.<wbr>0](https://github.com/VitoCoooper/orca-ohos/releases/tag/v1.0.0) |
| [**DeepSeekNext**](https://github.com/Boxxuan123/DeepSeekNext)<br><sub>Boxxuan123</sub> | 面向 HarmonyOS 的原生 DeepSeek 客户端 | 4 | 2026-12-26 | [v1.<wbr>3.<wbr>2](https://github.com/Boxxuan123/DeepSeekNext/releases/tag/v1.3.2) |
| [**XGhub**](https://github.com/biubiup0/XGhub)<br><sub>biubiup0</sub> | XGhub — 鸿蒙版 guoapp 二改（HarmonyOS HAP + 独立站源模块 ZIP 下载安装） | 5 | 2026-12-24 | [v2.<wbr>0.<wbr>7-<wbr>ohos](https://github.com/biubiup0/XGhub/releases/tag/v2.0.7-ohos) |
| [**NextShare**](https://github.com/SolidFaker/NextShare)<br><sub>SolidFaker</sub> | Windows 与 HarmonyOS 之间的键鼠与剪贴板互通 | 6 | 2026-12-24 | [v0.<wbr>3.<wbr>2](https://github.com/SolidFaker/NextShare/releases/tag/v0.3.2) |
| [**openwebui-harmonyos**](https://github.com/HUAYIN2008/openwebui-harmonyos)<br><sub>HUAYIN2008</sub> | Open WebUI 的鸿蒙客户端，可连接自建服务器进行 AI 对话 | 1 | 2026-12-24 | [v1.<wbr>3.<wbr>1](https://github.com/HUAYIN2008/openwebui-harmonyos/releases/tag/v1.3.1) |
| [**msime**](https://github.com/metasequoiaime/msime)<br><sub>metasequoiaime</sub> | 下一代跨平台水杉输入法（MSIME）：面向 Android、iOS、macOS、Linux、Windows 与 H… | 1,764 | 2026-12-24 | [android-<wbr>v0.<wbr>11.<wbr>0](https://github.com/metasequoiaime/msime/releases/tag/android-v0.11.0) |
| [**wenxi-OH**](https://github.com/gudianxingkongmeng/wenxi-OH)<br><sub>gudianxingkongmeng</sub> | 文析助手 AsterLink 鸿蒙版的在线资源搜索规则组，覆盖网盘与磁力站点 | 2 | 2026-12-23 | [v0.<wbr>1.<wbr>3-<wbr>20261223](https://github.com/gudianxingkongmeng/wenxi-OH/releases/tag/v0.1.3-20261223) |
| [**X-Agnt-HUB**](https://github.com/zhouyongxin7/X-Agnt-HUB)<br><sub>zhouyongxin7</sub> | 跨平台 AI 助手，集成多家 AI 服务，支持多智能体协作与自动化任务管理 | 1 | 2026-12-22 | [V26.<wbr>12.<wbr>24](https://github.com/zhouyongxin7/X-Agnt-HUB/releases/tag/V26.12.24) |
| [**DeepSeekGo-Harmony**](https://github.com/APXS114514/DeepSeekGo-Harmony)<br><sub>APXS114514</sub> | 基于 DeepSeek 官方 Chat Demo 开发的第三方 HarmonyOS 客户端，支持系统语音输入、图片… | 6 | 2026-12-22 | [v1.<wbr>8.<wbr>0](https://github.com/APXS114514/DeepSeekGo-Harmony/releases/tag/v1.8.0) |
| [**ohos-apt**](https://github.com/HanversionOvO/ohos-apt)<br><sub>HanversionOvO</sub> | 面向鸿蒙 PC 的原生 APT 包管理器 | 2 | 2026-12-21 | [v1.<wbr>0.<wbr>0](https://github.com/HanversionOvO/ohos-apt/releases/tag/v1.0.0) |
| [**ClipBar**](https://github.com/skydivingd/ClipBar)<br><sub>skydivingd</sub> | 一个类似于macos上popclip的复制即用划词工具条 · HarmonyOS PC | 1 | 2026-12-21 | [ClipBarV1.<wbr>0.<wbr>1](https://github.com/skydivingd/ClipBar/releases/tag/ClipBarV1.0.1) |
| [**DeepSeek-Re-for-HarmonyOS**](https://github.com/forwardz666/DeepSeek-Re-for-HarmonyOS)<br><sub>forwardz666</sub> | DeepSeek App Replica 的 HarmonyOS/<wbr>OpenHarmony 适配版：ArkUI + … | 4 | 2026-12-21 | [v1.<wbr>0.<wbr>83](https://github.com/forwardz666/DeepSeek-Re-for-HarmonyOS/releases/tag/v1.0.83) |
| [**HarkForward**](https://github.com/eDream0812/HarkForward)<br><sub>eDream0812</sub> | 将鸿蒙设备的通知通过网络转发到其他设备的鸿蒙应用 | 9 | 2026-12-20 | [Ver2.<wbr>9.<wbr>0](https://github.com/eDream0812/HarkForward/releases/tag/Ver2.9.0) |
| [**YunX-for-OHOS-x86_64**](https://github.com/Positive2007/YunX-for-OHOS-x86_64)<br><sub>Positive2007</sub> | 云析网盘与视频解析下载工具的开鸿 x86_<wbr>64 适配版（API 23） | 0 | 2026-12-20 | [v1.<wbr>0.<wbr>38](https://github.com/Positive2007/YunX-for-OHOS-x86_64/releases/tag/v1.0.38) |
| [**chips-os**](https://github.com/RisanYu/chips-os)<br><sub>RisanYu</sub> | 薯条 OS (Chips OS) — 原生 OpenHarmony TNT 桌面：真锤子/<wbr>R2 资产、一步、闪念胶… | 1 | 2026-12-20 | [launcher-<wbr>2026-<wbr>12-<wbr>20-<wbr>r3](https://github.com/RisanYu/chips-os/releases/tag/launcher-2026-12-20-r3) |
| [**FlClash-ohos**](https://github.com/riyueGHB/FlClash-ohos)<br><sub>riyueGHB</sub> | tljk/<wbr>FlClash-<wbr>ohos 的备份仓库，搬运 Claude Clash 内核的鸿蒙移植版 | 2 | 2026-12-17 | [v0.<wbr>8.<wbr>99+202611200<wbr>1](https://github.com/riyueGHB/FlClash-ohos/releases/tag/v0.8.99%2B2026112001) |
| [**turbo-ai-lab-harmonyos**](https://github.com/Torry2022/turbo-ai-lab-harmonyos)<br><sub>Torry2022</sub> | 在 HarmonyOS NEXT 上运行与管理兼容的 MNN 模型，提供本地推理 API 与 Turbo CLI | 1 | 2026-12-17 | [v2.<wbr>6.<wbr>4](https://github.com/Torry2022/turbo-ai-lab-harmonyos/releases/tag/v2.6.4) |
| [**ChatGPTHarmony**](https://github.com/YUHN666/ChatGPTHarmony)<br><sub>YUHN666</sub> | 原生鸿蒙GPT适配，自备必要工具 | 8 | 2026-12-17 | [v2.<wbr>9.<wbr>5](https://github.com/YUHN666/ChatGPTHarmony/releases/tag/v2.9.5) |
| [**istore-pilot**](https://github.com/zifeng-chen/istore-pilot)<br><sub>zifeng-chen</sub> | iStoreOS 路由管理全家桶：路由器 Python Agent + Android /<wbr> HarmonyOS /<wbr>… | 5 | 2026-12-16 | [v0.<wbr>4.<wbr>8](https://github.com/zifeng-chen/istore-pilot/releases/tag/v0.4.8) |
| [**opendisplay-harmony**](https://github.com/mengyuefeitian/opendisplay-harmony)<br><sub>mengyuefeitian</sub> | OpenDisplay 的 HarmonyOS NEXT 接收端，通过 Wi‑Fi 使用 pv3 协议（GPL-<wbr>3.<wbr>0） | 1 | 2026-12-15 | [v1.<wbr>2.<wbr>1](https://github.com/mengyuefeitian/opendisplay-harmony/releases/tag/v1.2.1) |
| [**RokBot-for-HarmonyOS-NEXT**](https://github.com/qq124414/RokBot-for-HarmonyOS-NEXT)<br><sub>qq124414</sub> | RokBot 的 HarmonyOS NEXT 版（仓库未提供简介） | 17 | 2026-12-14 | [v1.<wbr>31.<wbr>0](https://github.com/qq124414/RokBot-for-HarmonyOS-NEXT/releases/tag/v1.31.0) |
| [**DouSaver**](https://github.com/yuyi2023/DouSaver)<br><sub>yuyi2023</sub> | 鸿蒙抖音视频/<wbr>图集下载器：解析、画质选择、下载队列、相册保存、内置播放 | 2 | 2026-12-13 | [v1.<wbr>1.<wbr>0](https://github.com/yuyi2023/DouSaver/releases/tag/v1.1.0) |
| [**qemu-hmos**](https://github.com/AetheriumSimulator/qemu-hmos)<br><sub>AetheriumSimulator</sub> | 面向华为鸿蒙平板与笔记本的 QEMU 发行版，开发中 | 41 | 2026-12-10 | [test-<wbr>2e174d3c5815<wbr>be1d8b6954b9<wbr>…](https://github.com/AetheriumSimulator/qemu-hmos/releases/tag/test-2e174d3c5815be1d8b6954b93765aacef605bc5a) |
| [**Syncthing-for-HarmonyOS**](https://github.com/forwardz666/Syncthing-for-HarmonyOS)<br><sub>forwardz666</sub> | HarmonyOS NEXT 版 Syncthing 客户端，内嵌原版 Go Syncthing 内核，支持应用沙… | 23 | 2026-12-09 | [v2.<wbr>0.<wbr>3](https://github.com/forwardz666/Syncthing-for-HarmonyOS/releases/tag/v2.0.3) |
| [**sony-headphones-harmony**](https://github.com/wadasudent/sony-headphones-harmony)<br><sub>wadasudent</sub> | Headphone Control for HarmonyOS.<wbr> An unofficial Sony Sound… | 1 | 2026-12-07 | [v0.<wbr>5.<wbr>2](https://github.com/wadasudent/sony-headphones-harmony/releases/tag/v0.5.2) |
| [**Undamap**](https://github.com/simon2137/Undamap)<br><sub>simon2137</sub> | Undamap——鸿蒙 Wi‑Fi 热力图工具，由 Daniel Hnyk 的 wifi-<wbr>heatmapper 移… | 1 | 2026-12-04 | [v1.<wbr>0.<wbr>2](https://github.com/simon2137/Undamap/releases/tag/v1.0.2) |
| [**qishui-wallpaper-harmonyos**](https://github.com/Tzking/qishui-wallpaper-harmonyos)<br><sub>Tzking</sub> | 使用 ArkTS 与 ArkUI 制作的独立鸿蒙壁纸客户端 | 4 | 2026-12-04 | [v2.<wbr>3.<wbr>11-<wbr>public](https://github.com/Tzking/qishui-wallpaper-harmonyos/releases/tag/v2.3.11-public) |
| [**hapstore**](https://github.com/zhailinlang/hapstore)<br><sub>zhailinlang</sub> | 鸿蒙 HAP 应用商店（仓库未提供简介） | 82 | 2026-12-04 | [v1.<wbr>0.<wbr>3](https://github.com/zhailinlang/hapstore/releases/tag/v1.0.3) |
| [**GHStore-HarmonyOS**](https://github.com/Lukasmo2013/GHStore-HarmonyOS)<br><sub>Lukasmo2013</sub> | GHStore -<wbr> HarmonyOS NEXT 开源应用商店客户端，鸿蒙 7 液态玻璃 UI，基于 Komi S… | 7 | 2026-12-03 | [v2.<wbr>4.<wbr>1](https://github.com/Lukasmo2013/GHStore-HarmonyOS/releases/tag/v2.4.1) |
| [**flux-usb-transfer**](https://github.com/HaJiMiManBoo111/flux-usb-transfer)<br><sub>HaJiMiManBoo111</sub> | Flux — Windows ↔ 鸿蒙电脑：一套键鼠 + 双向文件传输 + 剪贴板，走 USB 数据线（hdc），… | 2 | 2026-12-03 | [v1.<wbr>27.<wbr>1](https://github.com/HaJiMiManBoo111/flux-usb-transfer/releases/tag/v1.27.1) |
| [**HType**](https://github.com/HTypeOpensource/HType)<br><sub>HTypeOpensource</sub> | 开源鸿蒙屏幕键盘（输入法），使用 ArkTS 编写，支持德语、英语、阿拉伯语、滑行输入与自动纠错 | 1 | 2026-12-01 | [v1.<wbr>0.<wbr>75](https://github.com/HTypeOpensource/HType/releases/tag/v1.0.75) |
| [**Wake-HarmonyOS**](https://github.com/azhuge233/Wake-HarmonyOS)<br><sub>azhuge233</sub> | HarmonyOS NEXT 平台远程唤醒（WoL）工具 | 0 | 2026-12-01 | [2.<wbr>9.<wbr>0-<wbr>2](https://github.com/azhuge233/Wake-HarmonyOS/releases/tag/2.9.0-2) |
| [**pikpak-for-Harmonyos**](https://github.com/design-1996/pikpak-for-Harmonyos)<br><sub>design-1996</sub> | 非官方的 PikPak 云盘 HarmonyOS 客户端，基于 ArkUI从零移植，适配 API 26 | 2 | 2026-11-30 | [2.<wbr>0.<wbr>2](https://github.com/design-1996/pikpak-for-Harmonyos/releases/tag/2.0.2) |
| [**Huawei-Watch-Files**](https://github.com/Leggerezza/Huawei-Watch-Files)<br><sub>Leggerezza</sub> | 华为手表文件管理相关项目，确为自由开源软件，仍在长期开发中 | 0 | 2026-11-30 | [v1-<wbr>ftp-<wbr>final](https://github.com/Leggerezza/Huawei-Watch-Files/releases/tag/v1-ftp-final) |
| [**Archive-OHOS**](https://github.com/Cysime/Archive-OHOS)<br><sub>Cysime</sub> | Archive — 画廊与档案浏览 Android 客户端（Kotlin + Compose，支持离线归档 /<wbr> 订… | 0 | 2026-11-27 | [v1.<wbr>0.<wbr>4-<wbr>ohos.<wbr>2](https://github.com/Cysime/Archive-OHOS/releases/tag/v1.0.4-ohos.2) |
| [**ohos-archiver**](https://github.com/BytinIsDead/ohos-archiver)<br><sub>BytinIsDead</sub> | 鸿蒙平台文件浏览器与 ZIP 压缩包管理器（ArkTS，MPL-<wbr>2.<wbr>0 Exhibit B） | 0 | 2026-11-22 | [v1.<wbr>0.<wbr>0](https://github.com/BytinIsDead/ohos-archiver/releases/tag/v1.0.0) |
| [**harmonyOS-usbip**](https://github.com/volcano911/harmonyOS-usbip)<br><sub>volcano911</sub> | 鸿蒙 USB/<wbr>IP 工具，用于通过网络共享和访问 USB 设备 | 2 | 2026-11-22 | [v1.<wbr>0.<wbr>2](https://github.com/volcano911/harmonyOS-usbip/releases/tag/v1.0.2) |
| [**qts-nas-harmony**](https://github.com/Lukasmo2013/qts-nas-harmony)<br><sub>Lukasmo2013</sub> | 威联通（QNAP NAS）鸿蒙原生应用：文件管理、容器、自动备份与内置 Tailscale | 0 | 2026-11-22 | [v2.<wbr>1.<wbr>10](https://github.com/Lukasmo2013/qts-nas-harmony/releases/tag/v2.1.10) |
| [**WineHua**](https://github.com/winehua/WineHua)<br><sub>winehua</sub> | 基于 box64 与 Wine 在鸿蒙上运行 Windows exe 程序 | 164 | 2026-11-18 | [rc-<wbr>1.<wbr>0.<wbr>32](https://github.com/winehua/WineHua/releases/tag/rc-1.0.32) |
| [**Olex2-HarmonyPC**](https://github.com/huihui200739/Olex2-HarmonyPC)<br><sub>huihui200739</sub> | Olex2（晶体学软件）的 HarmonyOS PC 移植：上游 commit 固定 + 122 份补丁 + N-<wbr>… | 1 | 2026-11-17 | [0.<wbr>22.<wbr>62](https://github.com/huihui200739/Olex2-HarmonyPC/releases/tag/0.22.62) |
| [**OctopLink**](https://github.com/DingXiaoWu0512/OctopLink)<br><sub>DingXiaoWu0512</sub> | OctopLink——腾讯云 Octop 智能体平台的鸿蒙（ArkTS）原生客户端 | 11 | 2026-11-17 | [v1.<wbr>0.<wbr>0](https://github.com/DingXiaoWu0512/OctopLink/releases/tag/v1.0.0) |
| [**StarPilot**](https://github.com/wenyaoxuan/StarPilot)<br><sub>wenyaoxuan</sub> | 华为 WATCH 5 可穿戴天文与深空摄影助手（鸿蒙／ArkTS）：12 点校准指向、1198 个天体目录、AR … | 1 | 2026-11-13 | [v0.<wbr>1.<wbr>1](https://github.com/wenyaoxuan/StarPilot/releases/tag/v0.1.1) |
| [**ai-guardian-star**](https://github.com/zmuxuny/ai-guardian-star)<br><sub>zmuxuny</sub> | AI 守护星（AI Guardian Star）是一款基于华为昇腾 Atlas 边缘计算平台与鸿蒙 OS 生态的智… | 7 | 2026-11-13 | [v1.<wbr>0.<wbr>1](https://github.com/zmuxuny/ai-guardian-star/releases/tag/v1.0.1) |
| [**MiniCPM-V-Apps**](https://github.com/OpenBMB/MiniCPM-V-Apps)<br><sub>OpenBMB</sub> | MiniCPM-<wbr>V 应用：iOS／Android／HarmonyOS 上完全离线的多模态聊天 | 585 | 2026-11-12 | [v2.<wbr>6](https://github.com/OpenBMB/MiniCPM-V-Apps/releases/tag/v2.6) |
| [**AggPay**](https://github.com/l9970509/AggPay)<br><sub>l9970509</sub> | 鸿蒙聚合支付 · 一键直达微信/<wbr>支付宝付款码与扫码 | 1 | 2026-11-09 | [v1.<wbr>0.<wbr>0](https://github.com/l9970509/AggPay/releases/tag/v1.0.0) |
| [**LanDrop**](https://github.com/wchhhhhhhhhhhhh/LanDrop)<br><sub>wchhhhhhhhhhhhh</sub> | 局域网文件互传 · macOS /<wbr> Windows /<wbr> Android /<wbr> HarmonyOS 四端原生客户端。U… | 0 | 2026-11-09 | [v2.<wbr>0.<wbr>0](https://github.com/wchhhhhhhhhhhhh/LanDrop/releases/tag/v2.0.0) |
| [**HarmonySkip**](https://github.com/mengyixiao001-code/HarmonySkip)<br><sub>mengyixiao001-code</sub> | 轻跳：鸿蒙开屏广告跳过助手 | 3 | 2026-11-08 | [v0.<wbr>3.<wbr>9](https://github.com/mengyixiao001-code/HarmonySkip/releases/tag/v0.3.9) |
| [**Deepin-HarmonyOS-Bridge**](https://github.com/THUDou/Deepin-HarmonyOS-Bridge)<br><sub>THUDou</sub> | DHB alpha 源码：C++ 内核 + 鸿蒙 HAP + 文档，Gate A／B 与 HAP 运行时尚未验证，… | 24 | 2026-11-07 | [v0.<wbr>1.<wbr>0-<wbr>alpha.<wbr>4](https://github.com/THUDou/Deepin-HarmonyOS-Bridge/releases/tag/v0.1.0-alpha.4) |
| [**iStore**](https://github.com/HWYWL/iStore)<br><sub>HWYWL</sub> | 鸿蒙版本的OpenWRT管理APP，开发中。。。 | 17 | 2026-11-06 | [v3.<wbr>7.<wbr>0](https://github.com/HWYWL/iStore/releases/tag/v3.7.0) |
| [**harmony-bridge**](https://github.com/chinachenkeke-source/harmony-bridge)<br><sub>chinachenkeke-source</sub> | HarmonyOS ↔ macOS 投屏、操作与文件互传｜USB /<wbr> Wi-<wbr>Fi | 1 | 2026-11-05 | [v1.<wbr>0.<wbr>0](https://github.com/chinachenkeke-source/harmony-bridge/releases/tag/v1.0.0) |
| [**ha-companion-harmonyos**](https://github.com/xiasi0/ha-companion-harmonyos)<br><sub>xiasi0</sub> | Home Assistant 伴侣鸿蒙版（仓库未提供简介） | 52 | 2026-10-31 | [v1.<wbr>4.<wbr>4](https://github.com/xiasi0/ha-companion-harmonyos/releases/tag/v1.4.4) |
| [**MiniPC**](https://github.com/Keanu2/MiniPC)<br><sub>Keanu2</sub> | 鸿蒙附近聊天：模拟手机与聊天手机 | 3 | 2026-10-31 | [pad-<wbr>2026.<wbr>10.<wbr>31](https://github.com/Keanu2/MiniPC/releases/tag/pad-2026.10.31) |
| [**lanqi-aqua**](https://github.com/Alt-2-cyber/lanqi-aqua)<br><sub>Alt-2-cyber</sub> | 澜启渔新 · 智慧水产养殖 Web 管理端 + 原生鸿蒙 App + 共享设备 API，明确演示模式与真实网关边界。 | 0 | 2026-10-28 | [v1.<wbr>0.<wbr>0](https://github.com/Alt-2-cyber/lanqi-aqua/releases/tag/v1.0.0) |
| [**uu-harmonyos-next**](https://github.com/FloatingdreamWEDK/uu-harmonyos-next)<br><sub>FloatingdreamWEDK</sub> | 将uu远程适配鸿蒙平板和手机 | 6 | 2026-10-27 | [uu](https://github.com/FloatingdreamWEDK/uu-harmonyos-next/releases/tag/uu) |
| [**dsh-meter**](https://github.com/ZsqNQ/dsh-meter)<br><sub>ZsqNQ</sub> | 轻测光 · 鸿蒙原生测光表，给胶片摄影师用的 EV 反算 App（AGPL-<wbr>3.<wbr>0 开源） | 0 | 2026-10-24 | [v1.<wbr>2.<wbr>1](https://github.com/ZsqNQ/dsh-meter/releases/tag/v1.2.1) |
| [**USBArc**](https://github.com/RockyMtnWolf/USBArc)<br><sub>RockyMtnWolf</sub> | 面向 HarmonyOS API 26 PC 与二合一设备的原生 USB/<wbr>IP 服务端，支持 USBManager… | 0 | 2026-10-23 | [v1.<wbr>0.<wbr>1](https://github.com/RockyMtnWolf/USBArc/releases/tag/v1.0.1) |
| [**RemoteDeskHarmonyOS**](https://github.com/Mydstiny/RemoteDeskHarmonyOS)<br><sub>Mydstiny</sub> | RemoteDesktop · 面向 HarmonyOS NEXT 的原生远程连接工作台 · RDP /<wbr> Rust… | 16 | 2026-10-22 | [v1.<wbr>2.<wbr>2-<wbr>unsigned.<wbr>1](https://github.com/Mydstiny/RemoteDeskHarmonyOS/releases/tag/v1.2.2-unsigned.1) |
| [**ixiachu_ohos**](https://github.com/muleos/ixiachu_ohos)<br><sub>muleos</sub> | I下厨 —— 鸿蒙原生(HarmonyOS/<wbr>ArkTS)菜谱管理与点菜助手：菜单库/<wbr>点菜/<wbr>采购清单/<wbr>食材管理，HD… | 1 | 2026-10-21 | [v1.<wbr>13.<wbr>5](https://github.com/muleos/ixiachu_ohos/releases/tag/v1.13.5) |
| [**UU-HarmonyOS**](https://github.com/lukedd666-sudo/UU-HarmonyOS)<br><sub>lukedd666-sudo</sub> | 面向鸿蒙电脑的独立远程控制实验客户端，对接本人官方网易 UU Mac /<wbr> Windows 客户端。 | 2 | 2026-10-20 | [v0.<wbr>1.<wbr>0](https://github.com/lukedd666-sudo/UU-HarmonyOS/releases/tag/v0.1.0) |
| [**Homeassistant-APP-For-HarmonyOS-Watch**](https://github.com/ElmGates/Homeassistant-APP-For-HarmonyOS-Watch)<br><sub>ElmGates</sub> | 一款基于 HarmonyOS6 的Homeassistant远程控制APP，需要全智能手表（华为Watch5以上机… | 0 | 2026-10-20 | [v1.<wbr>9.<wbr>11](https://github.com/ElmGates/Homeassistant-APP-For-HarmonyOS-Watch/releases/tag/v1.9.11) |
| [**miha_hm**](https://github.com/MrCashmere/miha_hm)<br><sub>MrCashmere</sub> | 基于 HarmonyOS NEXT 原生 ArkTS /<wbr> ArkUI 开发的小米家庭 /<wbr> 米家（MIoT）控制应用… | 26 | 2026-10-19 | [v1.<wbr>1.<wbr>9](https://github.com/MrCashmere/miha_hm/releases/tag/v1.1.9) |
| [**LANShare-Harmony**](https://github.com/fgsq-team/LANShare-Harmony)<br><sub>fgsq-team</sub> | LANShare 鸿蒙版 | 0 | 2026-10-19 | [v5.<wbr>3.<wbr>14](https://github.com/fgsq-team/LANShare-Harmony/releases/tag/v5.3.14) |
| [**traccar-client-harmony**](https://github.com/simon2137/traccar-client-harmony)<br><sub>simon2137</sub> | 鸿蒙版 Traccar 客户端：traccar-<wbr>client 与 traccar-<wbr>client-<wbr>sdk 的 Ark… | 0 | 2026-10-14 | [v1.<wbr>0.<wbr>0](https://github.com/simon2137/traccar-client-harmony/releases/tag/v1.0.0) |
| [**facilis-recording**](https://github.com/CloudWhiteTower/facilis-recording)<br><sub>CloudWhiteTower</sub> | 使用 ArkTS 与 ArkUI 构建的简洁、离线优先的原生鸿蒙录音机 | 0 | 2026-10-09 | [v3.<wbr>0.<wbr>2](https://github.com/CloudWhiteTower/facilis-recording/releases/tag/v3.0.2) |
| [**DiPlay-Harmony**](https://github.com/Tedfaraday/DiPlay-Harmony)<br><sub>Tedfaraday</sub> | 基于 DiPlay 协议实现的原生 HarmonyOS NEXT 无线 CarPlay 显示接收端，使用 ArkT… | 14 | 2026-10-08 | [v0.<wbr>13.<wbr>11-<wbr>preview](https://github.com/Tedfaraday/DiPlay-Harmony/releases/tag/v0.13.11-preview) |
| [**hermes-harmony**](https://github.com/topyang519/hermes-harmony)<br><sub>topyang519</sub> | 赫默狮 · HarmonyOS client and Python connector for a paired … | 3 | 2026-10-06 | [v0.<wbr>6.<wbr>8](https://github.com/topyang519/hermes-harmony/releases/tag/v0.6.8) |
| [**crush-bench**](https://github.com/yuyayolin/crush-bench)<br><sub>yuyayolin</sub> | 鸿蒙原生性能测试应用 | 1 | 2026-10-06 | [Harmony](https://github.com/yuyayolin/crush-bench/releases/tag/Harmony) |
| [**soutu_ohos**](https://github.com/muleos/soutu_ohos)<br><sub>muleos</sub> | 搜图神器 鸿蒙网页封装（soutushenqi.<wbr>com 网页端移植） | 1 | 2026-10-06 | [v1.<wbr>2.<wbr>10](https://github.com/muleos/soutu_ohos/releases/tag/v1.2.10) |
| [**ohos-ipcam-streamer**](https://github.com/LinuxSuRen/ohos-ipcam-streamer)<br><sub>LinuxSuRen</sub> | 将鸿蒙手机摄像头变为 IP 摄像机的网关（RTSP + ONVIF），支持 H.<wbr>264 硬件编码与旋转 | 2 | 2026-10-05 | [v0.<wbr>1.<wbr>0](https://github.com/LinuxSuRen/ohos-ipcam-streamer/releases/tag/v0.1.0) |
| [**collection_ohos**](https://github.com/muleos/collection_ohos)<br><sub>muleos</sub> | 小红书无压缩无水印原图下载器鸿蒙版 | 13 | 2026-10-04 | [v1.<wbr>29.<wbr>0](https://github.com/muleos/collection_ohos/releases/tag/v1.29.0) |
| [**vision-assist**](https://github.com/Junk-debug/vision-assist)<br><sub>Junk-debug</sub> | Vision Assist：通过语音引导帮助鸿蒙视障用户寻找物品，端侧运行并可借助 SAM 3 云端增强（Hack… | 0 | 2026-10-04 | [v1.<wbr>0.<wbr>0](https://github.com/Junk-debug/vision-assist/releases/tag/v1.0.0) |
| [**WRT**](https://github.com/abookkkk/WRT)<br><sub>abookkkk</sub> | 鸿蒙系统监控openwrt | 2 | 2026-10-04 | [v1.<wbr>0.<wbr>9](https://github.com/abookkkk/WRT/releases/tag/v1.0.9) |
| [**citytour**](https://github.com/Svetoslav47/citytour)<br><sub>Svetoslav47</sub> | HackYeah 2026 华为挑战项目：鸿蒙（ArkTS）步行导览，跟随位置与朝向，用英语、波兰语和中文讲解附近地点 | 0 | 2026-10-04 | [v1.<wbr>0.<wbr>4-<wbr>hackyeah](https://github.com/Svetoslav47/citytour/releases/tag/v1.0.4-hackyeah) |
| [**wisp-gym**](https://github.com/BOT-K4CP3R/wisp-gym)<br><sub>BOT-K4CP3R</sub> | Wisp Gym：随真实训练成长的小生物，面向 OpenHarmony／HarmonyOS 的原生 ArkTS／A… | 0 | 2026-10-04 | [v1.<wbr>3.<wbr>1](https://github.com/BOT-K4CP3R/wisp-gym/releases/tag/v1.3.1) |
| [**michomo**](https://github.com/dakkidaze/michomo)<br><sub>dakkidaze</sub> | MicYou 协议的 HarmonyOS NEXT 客户端——把手机变成电脑麦克风，非官方，GPL-<wbr>3.<wbr>0 | 0 | 2026-10-01 | [v1.<wbr>0.<wbr>1](https://github.com/dakkidaze/michomo/releases/tag/v1.0.1) |
| [**hap-installer**](https://github.com/LMV475/hap-installer)<br><sub>LMV475</sub> | 在手机上为鸿蒙应用签名、安装与管理调试证书，无需 PC。 | 33 | 2026-09-28 | [v1.<wbr>0.<wbr>0](https://github.com/LMV475/hap-installer/releases/tag/v1.0.0) |
| [**beegent**](https://github.com/XiaoLuoLYG/beegent)<br><sub>XiaoLuoLYG</sub> | 你的代理触手可及——WorkSwarm／JiuwenSwarm 的原生 Android 与鸿蒙配对端，可在手机上聊… | 1 | 2026-09-28 | [v0.<wbr>2.<wbr>0](https://github.com/XiaoLuoLYG/beegent/releases/tag/v0.2.0) |
| [**CalculatorX**](https://github.com/StartYR/CalculatorX)<br><sub>StartYR</sub> | HarmonyOS端的专业科学符号计算器 | 22 | 2026-09-18 | [v1.<wbr>6.<wbr>5](https://github.com/StartYR/CalculatorX/releases/tag/v1.6.5) |
| [**FluxDownCover-OHOS**](https://github.com/Pkeji/FluxDownCover-OHOS)<br><sub>Pkeji</sub> | FluxDownCover 鸿蒙版（仓库未提供简介） | 6 | 2026-09-17 | [v1.<wbr>2.<wbr>4.<wbr>205](https://github.com/Pkeji/FluxDownCover-OHOS/releases/tag/v1.2.4.205) |
| [**komari-harmonyos-client**](https://github.com/lky005/komari-harmonyos-client)<br><sub>lky005</sub> | 在手机上查看 Komari 服务器监控数据的 HarmonyOS 客户端（ArkTS） | 2 | 2026-09-16 | [v1.<wbr>2.<wbr>0](https://github.com/lky005/komari-harmonyos-client/releases/tag/v1.2.0) |
| [**openharmony-bb10-keyboard**](https://github.com/dragan-novakovic/openharmony-bb10-keyboard)<br><sub>dragan-novakovic</sub> | 受 BlackBerry 10 启发的 OpenHarmony 键盘 | 0 | 2026-08-22 | [v0.<wbr>1.<wbr>0](https://github.com/dragan-novakovic/openharmony-bb10-keyboard/releases/tag/v0.1.0) |
| [**hap_release_kit**](https://github.com/kamalovecz/hap_release_kit)<br><sub>kamalovecz</sub> | 鸿蒙 HAP 签名安装套件：绕过小白调试助手 50424 自动签名死链，本机 signer.<wbr>exe 签名（自动代码… | 19 | 2026-08-22 | [v1.<wbr>7.<wbr>4](https://github.com/kamalovecz/hap_release_kit/releases/tag/v1.7.4) |
| [**Appless-Phone**](https://github.com/XiaoLuoLYG/Appless-Phone)<br><sub>XiaoLuoLYG</sub> | 设备本地运行的鸿蒙智能体手机原型：智能体成为入口，应用成为工具 | 12 | 2026-08-22 | [v0.<wbr>1.<wbr>0-<wbr>appgallery-<wbr>10000-<wbr>b2](https://github.com/XiaoLuoLYG/Appless-Phone/releases/tag/v0.1.0-appgallery-10000-b2) |
| [**PocketHana**](https://github.com/Bokiiii02/PocketHana)<br><sub>Bokiiii02</sub> | 个人适配的HanaAgent鸿蒙端壳应用 | 7 | 2026-08-20 | [v1.<wbr>3.<wbr>0](https://github.com/Bokiiii02/PocketHana/releases/tag/v1.3.0) |
| [**mnn-local-ai-chat**](https://github.com/SKL-666666/mnn-local-ai-chat)<br><sub>SKL-666666</sub> | HarmonyOS 本地 AI 对话应用：MNN + llama.<wbr>cpp 双引擎，完全离线运行大模型推理 /<wbr> On… | 3 | 2026-08-14 | [v1.<wbr>2.<wbr>0](https://github.com/SKL-666666/mnn-local-ai-chat/releases/tag/v1.2.0) |
| [**qingtu-harmony**](https://github.com/SKL-666666/qingtu-harmony)<br><sub>SKL-666666</sub> | 青图 -<wbr> HarmonyOS 图像处理应用：AI 超分辨率 + 智能压缩 + 专业相机 /<wbr> QingTu -<wbr> Ha… | 1 | 2026-08-10 | [v1.<wbr>0.<wbr>3](https://github.com/SKL-666666/qingtu-harmony/releases/tag/v1.0.3) |
| [**hime-ohos**](https://github.com/ruanxiaomei/hime-ohos)<br><sub>ruanxiaomei</sub> | 一款面向 HarmonyOS 的 Rime 中文输入法 | 8 | 2026-07-31 | [1.<wbr>0.<wbr>1.<wbr>10062](https://github.com/ruanxiaomei/hime-ohos/releases/tag/1.0.1.10062) |
| [**ohtotptoken**](https://github.com/OHOTP/ohtotptoken)<br><sub>OHOTP</sub> | HarmonyOS NEXT 平台 TOTP 与 Forti Token 验证器 | 135 | 2026-07-30 | [1.<wbr>2.<wbr>5](https://github.com/OHOTP/ohtotptoken/releases/tag/1.2.5) |
| [**DevControl_openHarmony**](https://github.com/VoidInHeart/DevControl_openHarmony)<br><sub>VoidInHeart</sub> | OpenHarmony 开发控制工具（仓库未提供简介） | 1 | 2026-07-26 | [1.<wbr>0.<wbr>0](https://github.com/VoidInHeart/DevControl_openHarmony/releases/tag/1.0.0) |
| [**doubao-watermark-lab**](https://github.com/littlestone0806/doubao-watermark-lab)<br><sub>littlestone0806</sub> | 批量图片去水印桌面工具：Electron + 豆包网页版自动化，拦截接口直取无水印原图。支持 macOS /<wbr> Wi… | 1 | 2026-07-20 | [v1.<wbr>2.<wbr>0](https://github.com/littlestone0806/doubao-watermark-lab/releases/tag/v1.2.0) |
| [**rustdesk-harmonyos**](https://github.com/hongvyd10-cloud/rustdesk-harmonyos)<br><sub>hongvyd10-cloud</sub> | 社区移植的鸿蒙版 RustDesk 客户端 | 4 | 2026-07-16 | [ohos-<wbr>nightly-<wbr>20260717](https://github.com/hongvyd10-cloud/rustdesk-harmonyos/releases/tag/ohos-nightly-20260717) |
| [**skipface**](https://github.com/LZZLHY/skipface)<br><sub>LZZLHY</sub> | SkipFace · 隐匿 — HarmonyOS 本地人脸隐匿工具：自动识别人脸，表情/<wbr>模糊/<wbr>像素/<wbr>半色调遮挡，… | 8 | 2026-07-02 | [v1.<wbr>0.<wbr>0](https://github.com/LZZLHY/skipface/releases/tag/v1.0.0) |
| [**OHBittorrent**](https://github.com/HanversionOvO/OHBittorrent)<br><sub>HanversionOvO</sub> | 面向 HarmonyOS 2in1 和平板设备的 qBittorrent | 19 | 2026-06-12 | [v1.<wbr>0.<wbr>0](https://github.com/HanversionOvO/OHBittorrent/releases/tag/v1.0.0) |
| [**AudioRecorder**](https://github.com/94run/AudioRecorder)<br><sub>94run</sub> | 鸿蒙录音机（仓库未提供简介） | 1 | 2026-06-07 | [v1.<wbr>0.<wbr>0](https://github.com/94run/AudioRecorder/releases/tag/v1.0.0) |
| [**Everglow**](https://github.com/Ivy-reverie-vine/Everglow)<br><sub>Ivy-reverie-vine</sub> | 原生鸿蒙ArkTs 前台悬浮窗保持屏幕常亮 | 0 | 2026-06-02 | [v1.<wbr>0](https://github.com/Ivy-reverie-vine/Everglow/releases/tag/v1.0) |
| [**OHtrix**](https://github.com/HanversionOvO/OHtrix)<br><sub>HanversionOvO</sub> | 鸿蒙 PC 版 Aria2 下载器 | 16 | 2026-06-01 | [v1.<wbr>0.<wbr>0](https://github.com/HanversionOvO/OHtrix/releases/tag/v1.0.0) |
| [**Deepseek-Harmony**](https://github.com/SakuraNeko/Deepseek-Harmony)<br><sub>SakuraNeko</sub> | 基于 HarmonyOS WebView 封装的 DeepSeek AI 对话客户端，支持手机、平板和 2in1 设备。 | 13 | 2026-05-21 | [1.<wbr>1.<wbr>4](https://github.com/SakuraNeko/Deepseek-Harmony/releases/tag/1.1.4) |
| [**sys_AItoolkit_ohos**](https://github.com/sys2008/sys_AItoolkit_ohos)<br><sub>sys2008</sub> | 宋阳烁开发的鸿蒙原生本地大模型工具箱，包括保留根号分数的科学计算器、解方程、llamacpp和mnn模型本地运行等功能 | 2 | 2026-04-19 | [v4.<wbr>1.<wbr>1](https://github.com/sys2008/sys_AItoolkit_ohos/releases/tag/v4.1.1) |
| [**auto-installer**](https://github.com/likuai2010/auto-installer)<br><sub>likuai2010</sub> | HarmonyOS NEXT HAP 安装器 | 3,300 | 2026-03-25 | [3.<wbr>1.<wbr>0](https://github.com/likuai2010/auto-installer/releases/tag/3.1.0) |
| [**Spaceow**](https://github.com/awaLiny2333/Spaceow)<br><sub>awaLiny2333</sub> | 扫描并可视化磁盘空间占用的鸿蒙应用 | 7 | 2026-02-18 | [1.<wbr>0.<wbr>0](https://github.com/awaLiny2333/Spaceow/releases/tag/1.0.0) |
| [**aria2-ohos**](https://github.com/SwimmingTiger/aria2-ohos)<br><sub>SwimmingTiger</sub> | OpenHarmony 与 Harmony Next 5.<wbr>x 上的 aria2 命令行工具 | 25 | 2026-01-20 | [v1.<wbr>0.<wbr>1-<wbr>hnp](https://github.com/SwimmingTiger/aria2-ohos/releases/tag/v1.0.1-hnp) |
| [**OpenHarmony_Calculator**](https://github.com/JiangYanjie12/OpenHarmony_Calculator)<br><sub>JiangYanjie12</sub> | OpenHarmony 计算器（仓库未提供简介） | 0 | 2025-12-17 | [OpenHarmony](https://github.com/JiangYanjie12/OpenHarmony_Calculator/releases/tag/OpenHarmony) |
| [**fcitx5-harmony**](https://github.com/fcitx-contrib/fcitx5-harmony)<br><sub>fcitx-contrib</sub> | Fcitx5 Harmony edition, currently not launched.<wbr> 小企鹅输入法鸿蒙版… | 41 | 2025-12-05 | [latest](https://github.com/fcitx-contrib/fcitx5-harmony/releases/tag/latest) |
| [**NextAI**](https://github.com/Chen-ce/NextAI)<br><sub>Chen-ce</sub> | 基于鸿蒙 HarmonyOS NEXT 原生组件构建的本地 AI 助手，支持接入 OpenAI、DeepSeek、… | 2 | 2025-10-31 | [1.<wbr>0.<wbr>0](https://github.com/Chen-ce/NextAI/releases/tag/1.0.0) |
| [**soc-search**](https://github.com/Amview/soc-search)<br><sub>Amview</sub> | soc性能排行 | 5 | 2025-09-23 | [1.<wbr>0.<wbr>25](https://github.com/Amview/soc-search/releases/tag/1.0.25) |
| [**HMOS-AppBundleNameForShared**](https://github.com/SummerKaze/HMOS-AppBundleNameForShared)<br><sub>SummerKaze</sub> | 查看鸿蒙应用 BundleName 的工具（仓库未提供简介） | 23 | 2025-09-14 | [V1.<wbr>2](https://github.com/SummerKaze/HMOS-AppBundleNameForShared/releases/tag/V1.2) |
| [**kelivo-ohos**](https://github.com/Chevey339/kelivo-ohos)<br><sub>Chevey339</sub> | Kelivo 鸿蒙版（仓库未提供简介） | 57 | 2025-09-12 | [beta](https://github.com/Chevey339/kelivo-ohos/releases/tag/beta) |
| [**Spaceow_NEXT**](https://github.com/awaLiny2333/Spaceow_NEXT)<br><sub>awaLiny2333</sub> | HarmonyOS／OpenHarmony 平台空间分析工具 | 20 | 2025-08-03 | [v0.<wbr>0.<wbr>2](https://github.com/awaLiny2333/Spaceow_NEXT/releases/tag/v0.0.2) |
| [**OpenHarmony_HeartBeat_Monitor**](https://github.com/LaNasilDark/OpenHarmony_HeartBeat_Monitor)<br><sub>LaNasilDark</sub> | OpenHarmony OS 5.<wbr>0.<wbr>0.<wbr>71 心率监测器 | 0 | 2025-07-15 | [OpenHarmony_<wbr>HeartBeat_<wbr>Monitor](https://github.com/LaNasilDark/OpenHarmony_HeartBeat_Monitor/releases/tag/OpenHarmony_HeartBeat_Monitor) |
| [**neon-ohos**](https://github.com/shokakucarrier/neon-ohos)<br><sub>shokakucarrier</sub> | 使用 Flutter 构建融合式跨平台 Nextcloud 客户端的框架 | 4 | 2025-07-01 | [neon-<wbr>ohos-<wbr>v1.<wbr>0.<wbr>0](https://github.com/shokakucarrier/neon-ohos/releases/tag/neon-ohos-v1.0.0) |
| [**LocalSendLite_HarmonyOS_NEXT**](https://github.com/Gokr-ble/LocalSendLite_HarmonyOS_NEXT)<br><sub>Gokr-ble</sub> | LocalSend 协议的 HarmonyOS NEXT 第三方实现 | 20 | 2025-05-31 | [1.<wbr>0.<wbr>0](https://github.com/Gokr-ble/LocalSendLite_HarmonyOS_NEXT/releases/tag/1.0.0) |
| [**localsend-ohos**](https://github.com/Aloereed/localsend-ohos)<br><sub>Aloereed</sub> | 开源跨平台的 AirDrop 替代方案，支持 HarmonyOS NEXT | 159 | 2025-04-15 | [1.<wbr>17.<wbr>2+60](https://github.com/Aloereed/localsend-ohos/releases/tag/1.17.2%2B60) |
| [**Aigis**](https://github.com/iamhyc/Aigis)<br><sub>iamhyc</sub> | 又一款 HarmonyOS NEXT 平台 TOTP 双重验证器 | 53 | 2024-12-26 | [v1.<wbr>0.<wbr>0](https://github.com/iamhyc/Aigis/releases/tag/v1.0.0) |
| [**tickauth**](https://github.com/conradsheeran/tickauth)<br><sub>conradsheeran</sub> | A HarmonyOS application developed using ArkTS to implemen… | 4 | 2024-12-09 | [v1.<wbr>6.<wbr>3](https://github.com/conradsheeran/tickauth/releases/tag/v1.6.3) |

[↑ 返回菜单](#hap-menu)

</details>

<a id="hap-office" name="hap-office"></a>

<details open>
<summary><strong>办公</strong>（20 个项目）</summary>

| 项目 | 简介 | ⭐ Stars | 📅 更新日期 | 🏷️ 最新版本 |
|:-----|:-----|:-------:|:-----------:|:------------|
| [**ArkGenie**](https://github.com/GeorgeGcs/ArkGenie)<br><sub>GeorgeGcs</sub> | HarmonyOS ArkUI 开源组件套件，提供 AI 对话、流式 SSE、Markdown 渲染和 A2UI … | 105 | 2026-12-31 | [v1.<wbr>4.<wbr>0](https://github.com/GeorgeGcs/ArkGenie/releases/tag/v1.4.0) |
| [**OHSidian**](https://github.com/PCFXPCFX/OHSidian)<br><sub>PCFXPCFX</sub> | 在鸿蒙电脑或平板上使用 Obsidian | 15 | 2026-12-31 | [v2.<wbr>5.<wbr>1](https://github.com/PCFXPCFX/OHSidian/releases/tag/v2.5.1) |
| [**Qly-Mail**](https://github.com/llnode/Qly-Mail)<br><sub>llnode</sub> | Qly 巧理 · 原生 HarmonyOS AI 邮件客户端 · 未签名 HAP 发布仓库 | 9 | 2026-12-30 | [v1.<wbr>1.<wbr>115](https://github.com/llnode/Qly-Mail/releases/tag/v1.1.115) |
| [**seal-office**](https://github.com/fangzhouxiaohai/seal-office)<br><sub>fangzhouxiaohai</sub> | 永久免费强大的AI办公软件，支持windows，macos，Android，IOS，鸿蒙平台，Web;已上架联想应… | 107 | 2026-12-22 | [v2.<wbr>8.<wbr>7](https://github.com/fangzhouxiaohai/seal-office/releases/tag/v2.8.7) |
| [**LexiNote**](https://github.com/peryixing-lab/LexiNote)<br><sub>peryixing-lab</sub> | 知萤 LexiNote：本地 Markdown 笔记与知识整理应用 | 2 | 2026-12-19 | [v2.<wbr>1.<wbr>0](https://github.com/peryixing-lab/LexiNote/releases/tag/v2.1.0) |
| [**MarkNote**](https://github.com/Consciencieux/MarkNote)<br><sub>Consciencieux</sub> | 使用 ArkTS 编写的本地优先鸿蒙文档编辑器，采用 ArkUI 编辑，并通过 ArkWeb 离线预览 Markd… | 3 | 2026-12-17 | [v1.<wbr>2.<wbr>2](https://github.com/Consciencieux/MarkNote/releases/tag/v1.2.2) |
| [**personalasset**](https://github.com/nfhd2007/personalasset)<br><sub>nfhd2007</sub> | 鸿蒙上的纯本地记账 App：不联网、无账号、无广告。账单导入、本机 OCR 识别、净资产曲线与分类预算，ArkTS… | 1 | 2026-12-16 | [v1.<wbr>0.<wbr>3](https://github.com/nfhd2007/personalasset/releases/tag/v1.0.3) |
| [**fusheng-yiji**](https://github.com/light-FY/fusheng-yiji)<br><sub>light-FY</sub> | 浮生一记 · 本地优先的日记 App：写字、贴图、地图标记、天气、时间筛选。数据只存在本机，导出为明文 zip。A… | 1 | 2026-11-28 | [v1.<wbr>0.<wbr>6](https://github.com/light-FY/fusheng-yiji/releases/tag/v1.0.6) |
| [**ClipboardMerger**](https://github.com/xiaobailong/ClipboardMerger)<br><sub>xiaobailong</sub> | ClipboardMerger（简记）是免费、非商业的开源剪贴板合并工具，支持 Android 与 HarmonyOS | 0 | 2026-11-21 | [harmony-<wbr>v2.<wbr>0.<wbr>14](https://github.com/xiaobailong/ClipboardMerger/releases/tag/harmony-v2.0.14) |
| [**MLID-HarmonyOS**](https://github.com/K-W7/MLID-HarmonyOS)<br><sub>K-W7</sub> | 时叙 MLID · 鸿蒙原生情绪日记（HarmonyOS /<wbr> ArkTS） | 1 | 2026-11-15 | [v1.<wbr>3.<wbr>3](https://github.com/K-W7/MLID-HarmonyOS/releases/tag/v1.3.3) |
| [**WengzhouVela-AnOpenSourceNovelEditorAndManager**](https://github.com/KingPennymore/WengzhouVela-AnOpenSourceNovelEditorAndManager)<br><sub>KingPennymore</sub> | 文舟是一款面向 HarmonyOS NEXT 的写作软件。界面参考 Acode 的文件标签、行号和编辑操作，并加入… | 67 | 2026-10-31 | [v0.<wbr>9.<wbr>9.<wbr>9](https://github.com/KingPennymore/WengzhouVela-AnOpenSourceNovelEditorAndManager/releases/tag/v0.9.9.9) |
| [**cloud-mail-for-harmonyos**](https://github.com/Riordon666/cloud-mail-for-harmonyos)<br><sub>Riordon666</sub> | Cloud Mail移植的HarmonyOS鸿蒙原生应用的邮件客户端 | 10 | 2026-10-25 | [v1.<wbr>3.<wbr>0](https://github.com/Riordon666/cloud-mail-for-harmonyos/releases/tag/v1.3.0) |
| [**musehroom**](https://github.com/Lobing11/musehroom)<br><sub>Lobing11</sub> | 灵感菇 —— 三秒记下灵感的本地优先 HarmonyOS 笔记应用 | 2 | 2026-10-18 | [v1.<wbr>2.<wbr>0](https://github.com/Lobing11/musehroom/releases/tag/v1.2.0) |
| [**transharmony**](https://github.com/TonyKingWJX/transharmony)<br><sub>TonyKingWJX</sub> | 鸿蒙 HarmonyOS NEXT 原生 AI 翻译应用 · 多引擎聚合对比 · BYOK 大模型 · 支持 Bo… | 6 | 2026-09-27 | [v1.<wbr>0.<wbr>9](https://github.com/TonyKingWJX/transharmony/releases/tag/v1.0.9) |
| [**Campus-Safety-Connect**](https://github.com/CDUESTC-OpenAtom-Open-Source-Club/Campus-Safety-Connect)<br><sub>CDUESTC-OpenAtom-Open-Source-Club</sub> | 校安通(Campus-<wbr>Safety-<wbr>Connect)——基于 OpenHarmony 的校园安全协同应用，面向校园… | 4 | 2026-09-10 | [v0.<wbr>2.<wbr>0](https://github.com/CDUESTC-OpenAtom-Open-Source-Club/Campus-Safety-Connect/releases/tag/v0.2.0) |
| [**harmony-inkboard**](https://github.com/yewse/harmony-inkboard)<br><sub>yewse</sub> | 墨板：无登录实时协作白板（鸿蒙 /<wbr> 安卓） | 0 | 2026-09-04 | [v1.<wbr>0.<wbr>7](https://github.com/yewse/harmony-inkboard/releases/tag/v1.0.7) |
| [**MemoFlow**](https://github.com/spring-soft/MemoFlow)<br><sub>spring-soft</sub> | MemoFlow — 鸿蒙NEXT备忘录 \| 沉浸光感UI \| 笔记/<wbr>待办/<wbr>番茄钟 \| 平板适配 | 6 | 2026-06-30 | [v2.<wbr>2.<wbr>0](https://github.com/spring-soft/MemoFlow/releases/tag/v2.2.0) |
| [**OHSidian**](https://github.com/HanversionOvO/OHSidian)<br><sub>HanversionOvO</sub> | 在鸿蒙电脑或平板上使用 Obsidian | 185 | 2026-05-30 | [latest](https://github.com/HanversionOvO/OHSidian/releases/tag/latest) |
| [**ClipLink**](https://github.com/xiebyapps/ClipLink)<br><sub>xiebyapps</sub> | SyncClipboard 的鸿蒙实现，名为 ClipLink | 8 | 2026-04-16 | [v0.<wbr>0.<wbr>1](https://github.com/xiebyapps/ClipLink/releases/tag/v0.0.1) |
| [**Voot**](https://github.com/YANGZX22/Voot)<br><sub>YANGZX22</sub> | 由大语言模型 API 驱动的鸿蒙实时翻译器 | 7 | 2026-03-12 | [1.<wbr>2.<wbr>7](https://github.com/YANGZX22/Voot/releases/tag/1.2.7) |

[↑ 返回菜单](#hap-menu)

</details>

<a id="hap-media" name="hap-media"></a>

<details open>
<summary><strong>影音娱乐</strong>（109 个项目）</summary>

| 项目 | 简介 | ⭐ Stars | 📅 更新日期 | 🏷️ 最新版本 |
|:-----|:-----|:-------:|:-----------:|:------------|
| [**PiliPro**](https://github.com/Oearawa/PiliPro)<br><sub>Oearawa</sub> | 基于 PiliPlus 适配的鸿蒙版（HarmonyOS NEXT）第三方客户端，内置多线程拉流加速，提升高码率视… | 7 | 2027-01-01 | [2.<wbr>2.<wbr>2.<wbr>270102](https://github.com/Oearawa/PiliPro/releases/tag/2.2.2.270102) |
| [**mrds-harmony**](https://github.com/lujih/mrds-harmony)<br><sub>lujih</sub> | 「每日大赛」的非官方鸿蒙客户端，支持图文浏览和视频播放（含成人内容） | 10 | 2027-01-01 | [v1.<wbr>9.<wbr>3](https://github.com/lujih/mrds-harmony/releases/tag/v1.9.3) |
| [**Flutify**](https://github.com/is-hp-is-mad/Flutify)<br><sub>is-hp-is-mad</sub> | Flutter + Rust 驱动的跨平台 Spotify 第三方客户端，支持 HarmonyOS 等多端 | 317 | 2027-01-01 | [v1.<wbr>0.<wbr>643-<wbr>selftest](https://github.com/is-hp-is-mad/Flutify/releases/tag/v1.0.643-selftest) |
| [**aegisub-ohos**](https://github.com/qiorz/aegisub-ohos)<br><sub>qiorz</sub> | Aegisub 移植到鸿蒙（OHOS）arm64 | 0 | 2027-01-01 | [v1.<wbr>4.<wbr>1](https://github.com/qiorz/aegisub-ohos/releases/tag/v1.4.1) |
| [**tvbox-harmony**](https://github.com/Wyf841015/tvbox-harmony)<br><sub>Wyf841015</sub> | 鸿视 — HarmonyOS TVBox /<wbr> 影视仓客户端（ArkTS + QuickJS + 规则驱动 Guar… | 9 | 2027-01-01 | [v0.<wbr>16.<wbr>0](https://github.com/Wyf841015/tvbox-harmony/releases/tag/v0.16.0) |
| [**XPlayer**](https://github.com/sanren1/XPlayer)<br><sub>sanren1</sub> | 面向 HarmonyOS 平板的开源视频播放器（AVPlayer /<wbr> mpv 双引擎）。支持本地文件夹与海报墙、N… | 2 | 2027-01-01 | [v1.<wbr>3.<wbr>2](https://github.com/sanren1/XPlayer/releases/tag/v1.3.2) |
| [**pilink**](https://github.com/chai2shi-spec/pilink)<br><sub>chai2shi-spec</sub> | 原生鸿蒙B站客户端，集成空降助手，手势操控，ai总结，云同步数据功能。流畅又丰富。 | 33 | 2027-01-01 | [v1.<wbr>3.<wbr>3](https://github.com/chai2shi-spec/pilink/releases/tag/v1.3.3) |
| [**balabala**](https://github.com/hyfdracula/balabala)<br><sub>hyfdracula</sub> | BalaBala — 100% 鸿蒙原生 (HarmonyOS NEXT API 26 /<wbr> ArkTS) 开源 B… | 54 | 2027-01-01 | [v1.<wbr>8.<wbr>23](https://github.com/hyfdracula/balabala/releases/tag/v1.8.23) |
| [**PixLume**](https://github.com/SYTKILLER/PixLume)<br><sub>SYTKILLER</sub> | 为 HarmonyOS 打造的原生轻量级 Pixiv 第三方客户端。 \| A native lightweight… | 12 | 2027-01-01 | [v1.<wbr>7.<wbr>2](https://github.com/SYTKILLER/PixLume/releases/tag/v1.7.2) |
| [**NeriPlayer-HarmonyOS**](https://github.com/suyunxing/NeriPlayer-HarmonyOS)<br><sub>suyunxing</sub> | NeriPlayer的HarmonyOS移植 | 30 | 2027-01-01 | [v1.<wbr>6.<wbr>0-<wbr>beta.<wbr>1](https://github.com/suyunxing/NeriPlayer-HarmonyOS/releases/tag/v1.6.0-beta.1) |
| [**LxMine**](https://github.com/YuriLin1028/LxMine)<br><sub>YuriLin1028</sub> | LxMine：融合 LX Music 音源与 Mineradio 沉浸视觉的跨端音乐播放器（Windows /<wbr> H… | 69 | 2027-01-01 | [v1.<wbr>4.<wbr>3](https://github.com/YuriLin1028/LxMine/releases/tag/v1.4.3) |
| [**MuLi**](https://github.com/yqamm/MuLi)<br><sub>yqamm</sub> | 鸿蒙端bilibili移植 | 5 | 2027-01-01 | [V2.<wbr>2.<wbr>6](https://github.com/yqamm/MuLi/releases/tag/V2.2.6) |
| [**MoviePilot-App**](https://github.com/jxxghp/MoviePilot-App)<br><sub>jxxghp</sub> | MoviePilot Apple · Android · HarmonyOS NEXT 全原生客户端 | 200 | 2027-01-01 | [v2.<wbr>2.<wbr>3](https://github.com/jxxghp/MoviePilot-App/releases/tag/v2.2.3) |
| [**NekoCloudMusic-HarmonyOS**](https://github.com/frestoy5/NekoCloudMusic-HarmonyOS)<br><sub>frestoy5</sub> | YuefanBox /<wbr> NekoCloudMusic 的 HarmonyOS 原生 ArkTS 版：网易云搜索、歌… | 0 | 2026-12-31 | [v1.<wbr>0.<wbr>7](https://github.com/frestoy5/NekoCloudMusic-HarmonyOS/releases/tag/v1.0.7) |
| [**folia-harmonyos**](https://github.com/EVA-Hollow001/folia-harmonyos)<br><sub>EVA-Hollow001</sub> | 开源歌词播放器 Folia 的鸿蒙深度定制版，覆盖平板 Electron 与手机 ArkUI 双端 | 0 | 2026-12-31 | [v0.<wbr>8.<wbr>6-<wbr>mobile.<wbr>243](https://github.com/EVA-Hollow001/folia-harmonyos/releases/tag/v0.8.6-mobile.243) |
| [**PiliPlus**](https://github.com/dev4harmony/PiliPlus)<br><sub>dev4harmony</sub> | PiliPlus 鸿蒙版 | 428 | 2026-12-31 | [2.<wbr>2.<wbr>2-<wbr>pre3-<wbr>ohos](https://github.com/dev4harmony/PiliPlus/releases/tag/2.2.2-pre3-ohos) |
| [**tiktoh**](https://github.com/DUDUXXR2/tiktoh)<br><sub>DUDUXXR2</sub> | 鸿蒙短视频客户端 TikToh —— 仅分发安装包与更新日志，不含源码 | 195 | 2026-12-31 | [v0.<wbr>5.<wbr>7](https://github.com/DUDUXXR2/tiktoh/releases/tag/v0.5.7) |
| [**LivePool**](https://github.com/YANGYBoom/LivePool)<br><sub>YANGYBoom</sub> | LivePool · 直播聚合播放器 —— 开源的第三方多平台直播聚合播放器（HarmonyOS NEXT 移植版… | 4 | 2026-12-31 | [v2.<wbr>1.<wbr>0-<wbr>build.<wbr>13](https://github.com/YANGYBoom/LivePool/releases/tag/v2.1.0-build.13) |
| [**KgdPlayer**](https://github.com/KGDJudy/KgdPlayer)<br><sub>KGDJudy</sub> | 多源聚合的 KaihongOS 桌面（x86_<wbr>64）深色影音播放器：Emby /<wbr> Jellyfin /<wbr> Plex … | 0 | 2026-12-31 | [v1.<wbr>1](https://github.com/KGDJudy/KgdPlayer/releases/tag/v1.1) |
| [**NipaPlay-Reload**](https://github.com/AimesSoft/NipaPlay-Reload)<br><sub>AimesSoft</sub> | NipaPlay-<wbr>Reload 是一个现代化的跨平台本地视频播放器，支持 Windows、macOS、Linux、… | 1,953 | 2026-12-30 | [v2.<wbr>0.<wbr>0-<wbr>alpha.<wbr>9](https://github.com/AimesSoft/NipaPlay-Reload/releases/tag/v2.0.0-alpha.9) |
| [**BiliMusic-Desktop**](https://github.com/licpp/BiliMusic-Desktop)<br><sub>licpp</sub> | B站音乐播放器，整理自己的音乐库。支持 macOS、Windows、Android、iOS 自签版、鸿蒙自签版，可… | 411 | 2026-12-30 | [v0.<wbr>7.<wbr>0](https://github.com/licpp/BiliMusic-Desktop/releases/tag/v0.7.0) |
| [**MarcoMovie**](https://github.com/Pilipala9919/MarcoMovie)<br><sub>Pilipala9919</sub> | 由 Pilipala 开发的多端自适应播放器（支持 Android 电视/<wbr>手机/<wbr>平板、Apple TV、Harmo… | 2,761 | 2026-12-30 | [android-<wbr>tv-<wbr>v0.<wbr>7.<wbr>40](https://github.com/Pilipala9919/MarcoMovie/releases/tag/android-tv-v0.7.40) |
| [**pixez-flutter-ohos**](https://github.com/bgli100/pixez-flutter-ohos)<br><sub>bgli100</sub> | 一个支持免代理直连及查看动图的OpenHarmony平台第三方Pixiv flutter客户端 | 153 | 2026-12-30 | [0.<wbr>9.<wbr>115.<wbr>3](https://github.com/bgli100/pixez-flutter-ohos/releases/tag/0.9.115.3) |
| [**EcoHub-for-OHOS**](https://github.com/fe-spark/EcoHub-for-OHOS)<br><sub>fe-spark</sub> | EcoHub原生客户端，提供极致流畅的多源聚合观影体验，支持灵活配置与切换私有软件源 | 43 | 2026-12-30 | [v1.<wbr>7.<wbr>1](https://github.com/fe-spark/EcoHub-for-OHOS/releases/tag/v1.7.1) |
| [**Qtube**](https://github.com/llnode/Qtube)<br><sub>llnode</sub> | Qtube，开源鸿蒙视频播放器 | 9 | 2026-12-30 | [v1.<wbr>2.<wbr>58](https://github.com/llnode/Qtube/releases/tag/v1.2.58) |
| [**LuminaPlay**](https://github.com/yuxisu28-ops/LuminaPlay)<br><sub>yuxisu28-ops</sub> | 兼容 HGhub 插件生态的 Flutter + Rust 原生跨平台媒体播放器（Windows /<wbr> macOS … | 1 | 2026-12-30 | [v1.<wbr>0.<wbr>2](https://github.com/yuxisu28-ops/LuminaPlay/releases/tag/v1.0.2) |
| [**Kazumi**](https://github.com/ErBWs/Kazumi)<br><sub>ErBWs</sub> | 该分支仓库目前用于发布 HarmonyOS NEXT 版本 hap 包 | 350 | 2026-12-28 | [2.<wbr>5.<wbr>2](https://github.com/ErBWs/Kazumi/releases/tag/2.5.2) |
| [**immich_ohos**](https://github.com/dgh1818/immich_ohos)<br><sub>dgh1818</sub> | 华为应用市场测试版链接：immich 鸿蒙客户端（详见发布页） | 98 | 2026-12-28 | [v4.<wbr>0.<wbr>0-<wbr>ohos-<wbr>v0.<wbr>0.<wbr>4](https://github.com/dgh1818/immich_ohos/releases/tag/v4.0.0-ohos-v0.0.4) |
| [**BiliLiteOHOS**](https://github.com/cyke262/BiliLiteOHOS)<br><sub>cyke262</sub> | 极简鸿蒙原生 B 站客户端，纯 ArkTS/<wbr>ArkUI 实现，支持登录、搜索、播放与个人数据 | 1 | 2026-12-28 | [v1.<wbr>3.<wbr>0](https://github.com/cyke262/BiliLiteOHOS/releases/tag/v1.3.0) |
| [**emby-ohos**](https://github.com/tljk/emby-ohos)<br><sub>tljk</sub> | 封装 Emby 界面的原生 OpenHarmony 客户端，使用 mpv 播放 | 0 | 2026-12-28 | [v0.<wbr>0.<wbr>2](https://github.com/tljk/emby-ohos/releases/tag/v0.0.2) |
| [**Amane-Harmony**](https://github.com/dogmicats/Amane-Harmony)<br><sub>dogmicats</sub> | HarmonyOS NEXT 原生 Amane 媒体库客户端：高级筛选、随机抽卡、自动补字幕、自然语言搜索、剧情小… | 11 | 2026-12-28 | [v3.<wbr>0.<wbr>2](https://github.com/dogmicats/Amane-Harmony/releases/tag/v3.0.2) |
| [**HyperMusic-releases**](https://github.com/bpcd-tech/HyperMusic-releases)<br><sub>bpcd-tech</sub> | HyperMusic 发行版 · 安装包下载与 SHA256 校验（本仓库不含源代码） | 11 | 2026-12-28 | [v2.<wbr>0.<wbr>0+26](https://github.com/bpcd-tech/HyperMusic-releases/releases/tag/v2.0.0%2B26) |
| [**PiliNara**](https://github.com/dev4harmony/PiliNara)<br><sub>dev4harmony</sub> | PiliNara 鸿蒙移植版（ohos-<wbr>Flutter），将基于 PiliPlus 的 ohos 平台层合并进 P… | 107 | 2026-12-28 | [2.<wbr>2.<wbr>2-<wbr>ohos](https://github.com/dev4harmony/PiliNara/releases/tag/2.2.2-ohos) |
| [**immich-mesh-sync**](https://github.com/yingchao6622/immich-mesh-sync)<br><sub>yingchao6622</sub> | Cross-<wbr>platform (Android /<wbr> HarmonyOS 5·6·7 /<wbr> iOS) full-<wbr>mir… | 2 | 2026-12-27 | [v0.<wbr>12.<wbr>0](https://github.com/yingchao6622/immich-mesh-sync/releases/tag/v0.12.0) |
| [**tiktoq-hap**](https://github.com/llnode/tiktoq-hap)<br><sub>llnode</sub> | Tiktoq 鸿蒙原生 TikTok 双模式客户端安装包发布仓库，支持本地直连与自托管 Tiktoq Cloud | 9 | 2026-12-27 | [v1.<wbr>1.<wbr>12](https://github.com/llnode/tiktoq-hap/releases/tag/v1.1.12) |
| [**bilimusic**](https://github.com/NaivG/bilimusic)<br><sub>NaivG</sub> | 跨平台的哔哩哔哩音乐播放器 | 387 | 2026-12-27 | [1.<wbr>12.<wbr>3+442](https://github.com/NaivG/bilimusic/releases/tag/1.12.3%2B442) |
| [**YourPipe**](https://github.com/Ember5843/YourPipe)<br><sub>Ember5843</sub> | 一个基于New pipe extractor的鸿蒙youtube客户端实现 | 136 | 2026-12-27 | [v0.<wbr>7.<wbr>3-<wbr>1000037](https://github.com/Ember5843/YourPipe/releases/tag/v0.7.3-1000037) |
| [**harmonyos-yingcun**](https://github.com/dososo/harmonyos-yingcun)<br><sub>dososo</sub> | 映存 · 鸿蒙原生视频下载工具。视频、封面、文案，一页就够了。七个平台，一个用法。看 60 秒演示，跟着图解安装、… | 1 | 2026-12-27 | [v0.<wbr>0.<wbr>25](https://github.com/dososo/harmonyos-yingcun/releases/tag/v0.0.25) |
| [**ComfyPilot**](https://github.com/Fly-Noz/ComfyPilot)<br><sub>Fly-Noz</sub> | 使用 Kotlin Multiplatform 构建的 Android／鸿蒙 ComfyUI 客户端 | 17 | 2026-12-27 | [v0.<wbr>4.<wbr>2](https://github.com/Fly-Noz/ComfyPilot/releases/tag/v0.4.2) |
| [**Hajimi**](https://github.com/FlandrasYiMa/Hajimi)<br><sub>FlandrasYiMa</sub> | 哈气机 · 鸿蒙原生猫咪哈气自定义音板应用：低延迟音频播放、波形分段、连招编排与现场采音 | 0 | 2026-12-27 | [v1.<wbr>0.<wbr>0](https://github.com/FlandrasYiMa/Hajimi/releases/tag/v1.0.0) |
| [**EchoMusic_OHOS**](https://github.com/HU-WEITAO/EchoMusic_OHOS)<br><sub>HU-WEITAO</sub> | 🎵 EchoMusic 的 HarmonyOS（鸿蒙）移植版｜本仓库是开源项目 hoowhoami/<wbr>EchoMus… | 4 | 2026-12-24 | [v2.<wbr>3.<wbr>3](https://github.com/HU-WEITAO/EchoMusic_OHOS/releases/tag/v2.3.3) |
| [**PuraPily-for-OHOS-x86_64**](https://github.com/Positive2007/PuraPily-for-OHOS-x86_64)<br><sub>Positive2007</sub> | 哔哩哔哩第三方客户端 PuraPily 的开鸿 x86_<wbr>64 适配版（API 23） | 0 | 2026-12-22 | [v2.<wbr>7.<wbr>10](https://github.com/Positive2007/PuraPily-for-OHOS-x86_64/releases/tag/v2.7.10) |
| [**AniCh**](https://github.com/Sle2p/AniCh)<br><sub>Sle2p</sub> | 一个支持超分辨率的在线动漫弹幕APP。多平台，多番剧源，多弹幕，高清无广告。追番看番必备软件。 | 9,805 | 2026-12-19 | [1.<wbr>5.<wbr>32](https://github.com/Sle2p/AniCh/releases/tag/1.5.32) |
| [**QYFM-HM**](https://github.com/zzg341125/QYFM-HM)<br><sub>zzg341125</sub> | QYFM 鸿蒙原生电台应用 | 3 | 2026-12-18 | [harmony-<wbr>v1.<wbr>0.<wbr>57](https://github.com/zzg341125/QYFM-HM/releases/tag/harmony-v1.0.57) |
| [**Pixark**](https://github.com/XHXYT/Pixark)<br><sub>XHXYT</sub> | 一个支持查看插画的第三方Pixiv鸿蒙客户端 | 59 | 2026-12-17 | [v1.<wbr>2.<wbr>4](https://github.com/XHXYT/Pixark/releases/tag/v1.2.4) |
| [**ohos-magnet**](https://github.com/ches2010/ohos-magnet)<br><sub>ches2010</sub> | HarmonyOS (7.<wbr>0+) 磁力链接在线解析与在线播放：libtorrent 交叉编译 + NAPI 桥接 … | 1 | 2026-12-17 | [v0.<wbr>3.<wbr>1](https://github.com/ches2010/ohos-magnet/releases/tag/v0.3.1) |
| [**blueberry-theater**](https://github.com/docomola/blueberry-theater)<br><sub>docomola</sub> | 蓝莓剧场 · HarmonyOS NEXT 原生短剧聚合播放器（仅发布安装包，不含源代码） | 1 | 2026-12-15 | [v1.<wbr>0.<wbr>10](https://github.com/docomola/blueberry-theater/releases/tag/v1.0.10) |
| [**PiliPlusX**](https://github.com/cnctem/PiliPlusX)<br><sub>cnctem</sub> | PiliPlusX 鸿蒙版（仓库未提供简介） | 266 | 2026-12-10 | [v1.<wbr>1.<wbr>7.<wbr>0](https://github.com/cnctem/PiliPlusX/releases/tag/v1.1.7.0) |
| [**comfy-suishen**](https://github.com/ikeWangXL/comfy-suishen)<br><sub>ikeWangXL</sub> | ComfyUI 随身后处理器鸿蒙版（仓库未提供简介） | 4 | 2026-12-10 | [v1.<wbr>1.<wbr>0](https://github.com/ikeWangXL/comfy-suishen/releases/tag/v1.1.0) |
| [**hongguo-harmony**](https://github.com/yuyi2023/hongguo-harmony)<br><sub>yuyi2023</sub> | 鸿果短剧 HarmonyOS 客户端 · guoapp 鸿蒙移植（GPL-<wbr>3.<wbr>0） | 21 | 2026-12-09 | [v2.<wbr>0.<wbr>13](https://github.com/yuyi2023/hongguo-harmony/releases/tag/v2.0.13) |
| [**Han1meViewer**](https://github.com/Mobius-0105/Han1meViewer)<br><sub>Mobius-0105</sub> | Han1meViewer — HarmonyOS NEXT 移植版（ArkTS） | 11 | 2026-12-09 | [v1.<wbr>31.<wbr>30](https://github.com/Mobius-0105/Han1meViewer/releases/tag/v1.31.30) |
| [**FreeTV**](https://github.com/pys0916/FreeTV)<br><sub>pys0916</sub> | 开源鸿蒙免费追剧软件 | 2 | 2026-12-08 | [v1.<wbr>0.<wbr>0](https://github.com/pys0916/FreeTV/releases/tag/v1.0.0) |
| [**HarmonyOSMusicPlayer**](https://github.com/bilibiliales/HarmonyOSMusicPlayer)<br><sub>bilibiliales</sub> | 一款用 ArkTS 为 HarmonyOS NEXT 构建的在线音乐播放器。一款受网易云音乐平台启发的现代化鸿蒙轻… | 5 | 2026-12-02 | [v1.<wbr>0.<wbr>8](https://github.com/bilibiliales/HarmonyOSMusicPlayer/releases/tag/v1.0.8) |
| [**Oplayer**](https://github.com/yucen-z/Oplayer)<br><sub>yucen-z</sub> | HarmonyOS 网盘视频播放器，内置 OpenList。A cloud drive video player … | 1 | 2026-12-01 | [v1.<wbr>2.<wbr>2](https://github.com/yucen-z/Oplayer/releases/tag/v1.2.2) |
| [**soundcraft-hmos**](https://github.com/shaliuxin/soundcraft-hmos)<br><sub>shaliuxin</sub> | SoundCraft v0.<wbr>20.<wbr>1 数字音频工作站移植到鸿蒙（OHOS）：ArkTS + C++ NAPI + … | 0 | 2026-11-30 | [v0.<wbr>21.<wbr>0](https://github.com/shaliuxin/soundcraft-hmos/releases/tag/v0.21.0) |
| [**BiliRadio-HM**](https://github.com/Link-Z-233/BiliRadio-HM)<br><sub>Link-Z-233</sub> | 一款以bilibil内容作为播客源的鸿蒙NEXT客户端 | 4 | 2026-11-30 | [v0.<wbr>8.<wbr>0](https://github.com/Link-Z-233/BiliRadio-HM/releases/tag/v0.8.0) |
| [**pure_live_ohos**](https://github.com/docomola/pure_live_ohos)<br><sub>docomola</sub> | 纯粹直播 Pure Live 的 HarmonyOS NEXT 鸿蒙原生移植版 (AGPL-<wbr>3.<wbr>0 fork of… | 7 | 2026-11-29 | [v1.<wbr>2.<wbr>0](https://github.com/docomola/pure_live_ohos/releases/tag/v1.2.0) |
| [**app-vlc-ohos**](https://github.com/eclipse-oniro4openharmony/app-vlc-ohos)<br><sub>eclipse-oniro4openharmony</sub> | 面向 Oniro、OpenHarmony 与 HarmonyOS 的 VLC 播放器 | 9 | 2026-11-23 | [v1.<wbr>0.<wbr>2](https://github.com/eclipse-oniro4openharmony/app-vlc-ohos/releases/tag/v1.0.2) |
| [**blender-harmonyos**](https://github.com/chenchen-008/blender-harmonyos)<br><sub>chenchen-008</sub> | Blender 4.<wbr>5.<wbr>16 LTS 鸿蒙版：HAP 外壳、DSHM 插件、OHOS 补丁与无头工作端概念验证 | 0 | 2026-11-14 | [v4.<wbr>5.<wbr>16-<wbr>ohos](https://github.com/chenchen-008/blender-harmonyos/releases/tag/v4.5.16-ohos) |
| [**TVBoxTV**](https://github.com/xxl6097/TVBoxTV)<br><sub>xxl6097</sub> | 夜帧影视 是面向 HarmonyOS 大屏重写的 TVBox 类播放器：纯 ArkTS + ArkUI 实现，不依… | 11 | 2026-11-09 | [v1.<wbr>1.<wbr>0](https://github.com/xxl6097/TVBoxTV/releases/tag/v1.1.0) |
| [**PiliPlus-Harmony**](https://github.com/2751833085/PiliPlus-Harmony)<br><sub>2751833085</sub> | PiliPlus 鸿蒙版：针对运行HarmonyOS的手机、平板与折叠屏适配，可选鸿蒙风格、智感握姿、竖屏短视频与… | 11 | 2026-11-08 | [v1.<wbr>1.<wbr>0-<wbr>beta+6254](https://github.com/2751833085/PiliPlus-Harmony/releases/tag/v1.1.0-beta%2B6254) |
| [**THLRedGuo**](https://github.com/never88gone/THLRedGuo)<br><sub>never88gone</sub> | 全平台端侧独立短剧播放器 \| Short-<wbr>drama player for iOS, CarPlay, Andro… | 475 | 2026-11-07 | [v1.<wbr>0.<wbr>0](https://github.com/never88gone/THLRedGuo/releases/tag/v1.0.0) |
| [**HO-FMusic-Folia**](https://github.com/abc123-hubish/HO-FMusic-Folia)<br><sub>abc123-hubish</sub> | FMusic HarmonyOS 音乐播放器 · 完整源码、版本说明与 HAP 下载 | 6 | 2026-11-02 | [v2.<wbr>0.<wbr>3](https://github.com/abc123-hubish/HO-FMusic-Folia/releases/tag/v2.0.3) |
| [**HomenaPod**](https://github.com/TomoeMami/HomenaPod)<br><sub>TomoeMami</sub> | 开源播客应用 AntennaPod 的 HarmonyOS /<wbr> 鸿蒙 原生移植版 | 14 | 2026-10-28 | [v1.<wbr>0.<wbr>19](https://github.com/TomoeMami/HomenaPod/releases/tag/v1.0.19) |
| [**folia-mobile**](https://github.com/zonglvye/folia-mobile)<br><sub>zonglvye</sub> | Folia 非官方移动端移植：同一套 Web 构建内容封装在 WebView（Android）或 ArkWeb（鸿… | 4 | 2026-10-28 | [v0.<wbr>6.<wbr>18](https://github.com/zonglvye/folia-mobile/releases/tag/v0.6.18) |
| [**WristMusic**](https://github.com/Lyx721188/WristMusic)<br><sub>Lyx721188</sub> | 第三方鸿蒙手表网易云音乐客户端（HarmonyOS wearable · ArkTS/<wbr>ArkUI） | 0 | 2026-10-27 | [v1.<wbr>0.<wbr>0](https://github.com/Lyx721188/WristMusic/releases/tag/v1.0.0) |
| [**LibreTV-for-HarmonyOS**](https://github.com/panhaichen-creator/LibreTV-for-HarmonyOS)<br><sub>panhaichen-creator</sub> | LibreTV的鸿蒙原生客户端 · ArkTS + ArkUI · HarmonyOS NEXT | 117 | 2026-10-27 | [2.<wbr>3.<wbr>6](https://github.com/panhaichen-creator/LibreTV-for-HarmonyOS/releases/tag/2.3.6) |
| [**kazuhomo**](https://github.com/point258/kazuhomo)<br><sub>point258</sub> | Kazumi 的鸿蒙原生客户端 · HarmonyOS native client for Kazumi (Ark… | 7 | 2026-10-27 | [v2.<wbr>4.<wbr>2.<wbr>4](https://github.com/point258/kazuhomo/releases/tag/v2.4.2.4) |
| [**Arknights-Angelina-Pet-YuYuan-HarmonyOS-NEXT**](https://github.com/JNGKZbird/Arknights-Angelina-Pet-YuYuan-HarmonyOS-NEXT)<br><sub>JNGKZbird</sub> | 予愿安洁莉娜桌宠（正式名：酸橙味的信）· 鸿蒙版（HarmonyOS NEXT）：Arknights-<wbr>Angeli… | 1 | 2026-10-23 | [v3.<wbr>1](https://github.com/JNGKZbird/Arknights-Angelina-Pet-YuYuan-HarmonyOS-NEXT/releases/tag/v3.1) |
| [**handbrake-ohos**](https://github.com/qiorz/handbrake-ohos)<br><sub>qiorz</sub> | HandBrake 移植到鸿蒙（OHOS）arm64 | 2 | 2026-10-22 | [v3.<wbr>1.<wbr>0](https://github.com/qiorz/handbrake-ohos/releases/tag/v3.1.0) |
| [**FMphoto**](https://github.com/jonas-pi/FMphoto)<br><sub>jonas-pi</sub> | 飞马相册-<wbr>第三方飞牛相册鸿蒙端实现 | 24 | 2026-10-22 | [v1.<wbr>4.<wbr>2.<wbr>12](https://github.com/jonas-pi/FMphoto/releases/tag/v1.4.2.12) |
| [**EMDY**](https://github.com/zzh407/EMDY)<br><sub>zzh407</sub> | 类似抖音的 OpenHarmony Emby 客户端 | 0 | 2026-10-17 | [v1.<wbr>4.<wbr>1](https://github.com/zzh407/EMDY/releases/tag/v1.4.1) |
| [**MuWan**](https://github.com/qitinyu/MuWan)<br><sub>qitinyu</sub> | 基于Arkts/<wbr>OpenHarmony的鸿蒙原生音乐软件,回归音乐本质 | 9 | 2026-10-14 | [v3.<wbr>0.<wbr>1](https://github.com/qitinyu/MuWan/releases/tag/v3.0.1) |
| [**lx-music-harmony**](https://github.com/k-brother/lx-music-harmony)<br><sub>k-brother</sub> | 落雪鸿蒙 | 17 | 2026-10-13 | [v1.<wbr>0.<wbr>0](https://github.com/k-brother/lx-music-harmony/releases/tag/v1.0.0) |
| [**lumen-harmony**](https://github.com/xxz-0308/lumen-harmony)<br><sub>xxz-0308</sub> | Lumen：虎牙 /<wbr> 斗鱼 /<wbr> B站的 HarmonyOS 原生直播客户端，ArkTS、ijkplayer、平板优先。 | 3 | 2026-10-12 | [v2.<wbr>0.<wbr>0](https://github.com/xxz-0308/lumen-harmony/releases/tag/v2.0.0) |
| [**float-VisualPhone-for-harmony**](https://github.com/likee-Evernight/float-VisualPhone-for-harmony)<br><sub>likee-Evernight</sub> | float-<wbr>VisualPhone-<wbr>for-<wbr>harmony。为鸿蒙系统打包的float小手机 | 3 | 2026-09-30 | [v1.<wbr>0.<wbr>0](https://github.com/likee-Evernight/float-VisualPhone-for-harmony/releases/tag/v1.0.0) |
| [**jellyfin_ohos**](https://github.com/zhonxinya/jellyfin_ohos)<br><sub>zhonxinya</sub> | Jellyfin 鸿蒙客户端（仓库未提供简介） | 1 | 2026-09-19 | [v1.<wbr>1.<wbr>0](https://github.com/zhonxinya/jellyfin_ohos/releases/tag/v1.1.0) |
| [**pixiv-ohos**](https://github.com/yearsyan/pixiv-ohos)<br><sub>yearsyan</sub> | pixiv鸿蒙第三方客户端 | 1 | 2026-09-13 | [v1.<wbr>0.<wbr>0](https://github.com/yearsyan/pixiv-ohos/releases/tag/v1.0.0) |
| [**Melotopia-HMOS**](https://github.com/Chenlvin/Melotopia-HMOS)<br><sub>Chenlvin</sub> | Melotopia 鸿蒙版 | 272 | 2026-08-31 | [v1.<wbr>15.<wbr>3](https://github.com/Chenlvin/Melotopia-HMOS/releases/tag/v1.15.3) |
| [**HM_pixiv**](https://github.com/sunny-luoyun/HM_pixiv)<br><sub>sunny-luoyun</sub> | 鸿蒙版 Pixiv 客户端 | 9 | 2026-08-29 | [2.<wbr>9.<wbr>0](https://github.com/sunny-luoyun/HM_pixiv/releases/tag/2.9.0) |
| [**WitBili-OH**](https://github.com/LecAfyc/WitBili-OH)<br><sub>LecAfyc</sub> | 面向 HarmonyOS Next 手表的哔哩哔哩客户端 | 16 | 2026-08-25 | [v1.<wbr>1.<wbr>6](https://github.com/LecAfyc/WitBili-OH/releases/tag/v1.1.6) |
| [**ArkTavernSolo**](https://github.com/wangxulove-jpg/ArkTavernSolo)<br><sub>wangxulove-jpg</sub> | 原生 HarmonyOS NEXT /<wbr> ArkTS /<wbr> ArkUI AI 角色扮演聊天客户端(类 SillyTav… | 4 | 2026-08-24 | [v1.<wbr>0.<wbr>0](https://github.com/wangxulove-jpg/ArkTavernSolo/releases/tag/v1.0.0) |
| [**livify-ohos**](https://github.com/yabi-zzh/livify-ohos)<br><sub>yabi-zzh</sub> | HarmonyOS NEXT 纯原生直播聚合（聚映）。mpv 内核，支持 HDR、硬件解码与系统投屏。推荐使用 H… | 35 | 2026-08-22 | [v1.<wbr>1.<wbr>0](https://github.com/yabi-zzh/livify-ohos/releases/tag/v1.1.0) |
| [**FNMusic_H**](https://github.com/chashaochang/FNMusic_H)<br><sub>chashaochang</sub> | 飞牛音乐鸿蒙版 | 5 | 2026-08-18 | [1.<wbr>0.<wbr>3](https://github.com/chashaochang/FNMusic_H/releases/tag/1.0.3) |
| [**vlc-qt6-ohos**](https://github.com/Aloereed/vlc-qt6-ohos)<br><sub>Aloereed</sub> | 采用 Qt6 界面的 VLC 媒体播放器鸿蒙版 | 8 | 2026-08-02 | [3.<wbr>0.<wbr>21](https://github.com/Aloereed/vlc-qt6-ohos/releases/tag/3.0.21) |
| [**PiliPlusX_ohos**](https://github.com/Wodlie/PiliPlusX_ohos)<br><sub>Wodlie</sub> | PiliPlusX 鸿蒙版（仓库未提供简介） | 1 | 2026-07-29 | [v0.<wbr>0.<wbr>3](https://github.com/Wodlie/PiliPlusX_ohos/releases/tag/v0.0.3) |
| [**PiliOH**](https://github.com/w0scan/PiliOH)<br><sub>w0scan</sub> | PiliPlus的鸿蒙分支 | 9 | 2026-07-13 | [2.<wbr>1.<wbr>0](https://github.com/w0scan/PiliOH/releases/tag/2.1.0) |
| [**LinMusic**](https://github.com/NekofoxPOT/LinMusic)<br><sub>NekofoxPOT</sub> | 一个在HarmonyOS的本地音乐播放器 | 8 | 2026-07-02 | [0.<wbr>8](https://github.com/NekofoxPOT/LinMusic/releases/tag/0.8) |
| [**Harmonic**](https://github.com/shanyan-wcx/Harmonic)<br><sub>shanyan-wcx</sub> | Navidrome的鸿蒙原生客户端 | 104 | 2026-06-21 | [v2.<wbr>1.<wbr>7](https://github.com/shanyan-wcx/Harmonic/releases/tag/v2.1.7) |
| [**Community_OH**](https://github.com/Edge-Music/Community_OH)<br><sub>Edge-Music</sub> | openharmony支持，只是单纯改了个json，删了些不必要东西。 | 9 | 2026-06-20 | [API14](https://github.com/Edge-Music/Community_OH/releases/tag/API14) |
| [**FFmpegLiteNative**](https://github.com/AkirTech/FFmpegLiteNative)<br><sub>AkirTech</sub> | 面向鸿蒙用户的 FFmpeg 图形界面 | 1 | 2026-06-03 | [1.<wbr>0.<wbr>2](https://github.com/AkirTech/FFmpegLiteNative/releases/tag/1.0.2) |
| [**wyyhm6**](https://github.com/Hanmiao33/wyyhm6)<br><sub>Hanmiao33</sub> | 基于原生鸿蒙开发的网易云音乐 | 5 | 2026-05-31 | [1.<wbr>0](https://github.com/Hanmiao33/wyyhm6/releases/tag/1.0) |
| [**videoJX**](https://github.com/xiaomoHM/videoJX)<br><sub>xiaomoHM</sub> | 解析视频小软件-<wbr>HM | 17 | 2026-05-28 | [HM](https://github.com/xiaomoHM/videoJX/releases/tag/HM) |
| [**blender-harmonyos-meta**](https://github.com/panedioic/blender-harmonyos-meta)<br><sub>panedioic</sub> | 鸿蒙 Blender 项目的说明与工具 | 24 | 2026-05-27 | [0.<wbr>0.<wbr>2](https://github.com/panedioic/blender-harmonyos-meta/releases/tag/0.0.2) |
| [**alistplayer_ohos**](https://github.com/duckeaty/alistplayer_ohos)<br><sub>duckeaty</sub> | 鸿蒙OS首个ALIST播放器，支持MPV硬解 | 2 | 2026-05-15 | [1.<wbr>0.<wbr>0](https://github.com/duckeaty/alistplayer_ohos/releases/tag/1.0.0) |
| [**simple-live-ohos**](https://github.com/yabi-zzh/simple-live-ohos)<br><sub>yabi-zzh</sub> | 简洁的多平台直播聚合应用 HarmonyOS NEXT 版，支持B站/<wbr>斗鱼/<wbr>虎牙/<wbr>抖音 | 40 | 2026-04-24 | [v2.<wbr>0.<wbr>2](https://github.com/yabi-zzh/simple-live-ohos/releases/tag/v2.0.2) |
| [**Harflix**](https://github.com/Actrlq/Harflix)<br><sub>Actrlq</sub> | 鸿蒙Emby播放器， Emby Video Player For HarmonyOS | 39 | 2026-03-15 | [V1.<wbr>0.<wbr>6](https://github.com/Actrlq/Harflix/releases/tag/V1.0.6) |
| [**niceleep**](https://github.com/qinshah/niceleep)<br><sub>qinshah</sub> | 睡眠辅助应用（仓库未提供简介） | 9 | 2026-02-11 | [v1.<wbr>1.<wbr>0](https://github.com/qinshah/niceleep/releases/tag/v1.1.0) |
| [**NetEaseCloudMusic-ohos**](https://github.com/littlestone0806/NetEaseCloudMusic-ohos)<br><sub>littlestone0806</sub> | 网易云音乐鸿蒙版（仓库未提供简介） | 16 | 2026-01-07 | [v1.<wbr>1.<wbr>0](https://github.com/littlestone0806/NetEaseCloudMusic-ohos/releases/tag/v1.1.0) |
| [**bujuan-harmony**](https://github.com/AnmSleepalone/bujuan-harmony)<br><sub>AnmSleepalone</sub> | Flutter移动端+桌面端三方网易云播放器-<wbr>适配鸿蒙 | 18 | 2025-12-15 | [harmonyos](https://github.com/AnmSleepalone/bujuan-harmony/releases/tag/harmonyos) |
| [**Melotopia**](https://github.com/XiaoChuangll/Melotopia)<br><sub>XiaoChuangll</sub> | 鸿蒙原生音乐播放器 -<wbr> 全场景设备适配 本项目为第三方应用，应用本身不提供在线服务，仅提供UI界面 | 24 | 2025-09-30 | [v1.<wbr>9.<wbr>3-<wbr>release](https://github.com/XiaoChuangll/Melotopia/releases/tag/v1.9.3-release) |
| [**Player**](https://github.com/RohyTeam/Player)<br><sub>RohyTeam</sub> | 基于 ArkUI 的 HarmonyOS NEXT 原生视频播放器 | 37 | 2025-09-13 | [0.<wbr>3.<wbr>4](https://github.com/RohyTeam/Player/releases/tag/0.3.4) |
| [**AwesomeResume**](https://github.com/Luo-A-Chen/AwesomeResume)<br><sub>Luo-A-Chen</sub> | springboot3+flutter，前后端分离项目。 | 30 | 2025-08-02 | [v2025.<wbr>8.<wbr>3+2](https://github.com/Luo-A-Chen/AwesomeResume/releases/tag/v2025.8.3%2B2) |
| [**JellyFin_HarmonyOS**](https://github.com/chashaochang/JellyFin_HarmonyOS)<br><sub>chashaochang</sub> | Jellyfin 鸿蒙客户端（仓库未提供简介） | 67 | 2025-08-02 | [v1.<wbr>0.<wbr>4](https://github.com/chashaochang/JellyFin_HarmonyOS/releases/tag/v1.0.4) |
| [**Community**](https://github.com/Edge-Music/Community)<br><sub>Edge-Music</sub> | 这是一个基于鸿蒙HarmonyOS Next API 15版本全新重构开发的网络音乐播放器统一UI容器。2.<wbr>0版本… | 24 | 2025-04-30 | [v2.<wbr>1.<wbr>114514](https://github.com/Edge-Music/Community/releases/tag/v2.1.114514) |
| [**CloudMusic-HarmonyOSNext**](https://github.com/Chenlvin/CloudMusic-HarmonyOSNext)<br><sub>Chenlvin</sub> | 网易云音乐 HarmonyOS NEXT 版 | 148 | 2025-04-15 | [v1.<wbr>4.<wbr>6](https://github.com/Chenlvin/CloudMusic-HarmonyOSNext/releases/tag/v1.4.6) |
| [**harmony-next-music-sharing**](https://github.com/Okysu/harmony-next-music-sharing)<br><sub>Okysu</sub> | 这是基于Harmony OS Next API12 版本的鸿蒙端面向通用的网络音乐播放器UI容器 | 77 | 2025-02-03 | [v1.<wbr>0.<wbr>4.<wbr>6patch02](https://github.com/Okysu/harmony-next-music-sharing/releases/tag/v1.0.4.6patch02) |
| [**CatPawOpen**](https://github.com/CatPawApp/CatPawOpen)<br><sub>CatPawApp</sub> | CatVodOpen 项目的继续开发 | 252 | 2025-01-15 | [beta](https://github.com/CatPawApp/CatPawOpen/releases/tag/beta) |
| [**AnimeZ**](https://github.com/Z-P-J/AnimeZ)<br><sub>Z-P-J</sub> | AnimeZ，OpenHarmony开源看动漫应用 | 101 | 2023-11-18 | [v1.<wbr>0.<wbr>1](https://github.com/Z-P-J/AnimeZ/releases/tag/v1.0.1) |

[↑ 返回菜单](#hap-menu)

</details>

<a id="hap-reading" name="hap-reading"></a>

<details open>
<summary><strong>阅读</strong>（56 个项目）</summary>

| 项目 | 简介 | ⭐ Stars | 📅 更新日期 | 🏷️ 最新版本 |
|:-----|:-----|:-------:|:-----------:|:------------|
| [**NHShelf**](https://github.com/styxyyc/NHShelf)<br><sub>styxyyc</sub> | 18+ \| 本地优先的跨平台漫画阅读器与个人书库。Local-<wbr>first comic reader and lib… | 4 | 2027-01-01 | [v6.<wbr>1.<wbr>2](https://github.com/styxyyc/NHShelf/releases/tag/v6.1.2) |
| [**ReadRss**](https://github.com/junytang/ReadRss)<br><sub>junytang</sub> | 鸿蒙平台 RSS 阅读器 | 0 | 2027-01-01 | [harmonyos-<wbr>v1.<wbr>5.<wbr>4](https://github.com/junytang/ReadRss/releases/tag/harmonyos-v1.5.4) |
| [**Cimoc**](https://github.com/SYTKILLER/Cimoc)<br><sub>SYTKILLER</sub> | 原生鸿蒙（API 24）下的免费漫画阅读器软件。 | 6 | 2027-01-01 | [v1.<wbr>6.<wbr>0](https://github.com/SYTKILLER/Cimoc/releases/tag/v1.6.0) |
| [**NexHub**](https://github.com/nexhub-app/NexHub)<br><sub>nexhub-app</sub> | NexHub 是一个基于 Flutter 构建的跨平台媒体聚合客户端，把「动漫、漫画、小说、影视、音频、直播」内容… | 120 | 2027-01-01 | [v4.<wbr>0.<wbr>0-<wbr>beta.<wbr>11](https://github.com/nexhub-app/NexHub/releases/tag/v4.0.0-beta.11) |
| [**VeneraX**](https://github.com/Kyosee/VeneraX)<br><sub>Kyosee</sub> | 基于 Venera 增强的跨平台漫画阅读器，支持 AI 翻译、鸿蒙系统及更多功能。 \| An enhanced, … | 1,596 | 2027-01-01 | [v3.<wbr>0.<wbr>8](https://github.com/Kyosee/VeneraX/releases/tag/v3.0.8) |
| [**Venera-Next**](https://github.com/CyrilPeng/Venera-Next)<br><sub>CyrilPeng</sub> | VeneraNext 是一个跨平台漫画阅读器，支持本地漫画、WebDAV 漫画源、第三方网络漫画源，支持 Andr… | 3,183 | 2026-12-31 | [v1.<wbr>22.<wbr>0](https://github.com/CyrilPeng/Venera-Next/releases/tag/v1.22.0) |
| [**YeYin**](https://github.com/VON1215/YeYin)<br><sub>VON1215</sub> | 页音 · YeYin｜HarmonyOS 原生阅读与听书，按内容识别书籍，改名或移出书架后重导同一原书可恢复保留的… | 2 | 2026-12-31 | [v0.<wbr>2.<wbr>5-<wbr>yeyin.<wbr>9](https://github.com/VON1215/YeYin/releases/tag/v0.2.5-yeyin.9) |
| [**HarmonyOS-EhViewer**](https://github.com/MinamiJogen/HarmonyOS-EhViewer)<br><sub>MinamiJogen</sub> | 鸿蒙 EhViewer /<wbr> HarmonyOS 原生 EhViewer 客户端，ArkTS 开发，支持 Harmo… | 73 | 2026-12-31 | [v1.<wbr>2.<wbr>0](https://github.com/MinamiJogen/HarmonyOS-EhViewer/releases/tag/v1.2.0) |
| [**legado-harmony**](https://github.com/Wyf841015/legado-harmony)<br><sub>Wyf841015</sub> | 阅读 app 的 HarmonyOS 移植（上游 legado-<wbr>with-<wbr>MD3） | 6 | 2026-12-31 | [v1.<wbr>5.<wbr>1](https://github.com/Wyf841015/legado-harmony/releases/tag/v1.5.1) |
| [**Breeze-ohos**](https://github.com/tianmeng-xiu/Breeze-ohos)<br><sub>tianmeng-xiu</sub> | HarmonyOS /<wbr> OpenHarmony 原生漫画阅读器：ArkTS 应用 + Rust 编写的 Quick… | 1 | 2026-12-30 | [v1.<wbr>25.<wbr>0](https://github.com/tianmeng-xiu/Breeze-ohos/releases/tag/v1.25.0) |
| [**JMComic-HarmonyOS**](https://github.com/YuanChu-Tec/JMComic-HarmonyOS)<br><sub>YuanChu-Tec</sub> | JMComic对HarmonyOS的适配版本 | 248 | 2026-12-30 | [JMComic1.<wbr>2.<wbr>2](https://github.com/YuanChu-Tec/JMComic-HarmonyOS/releases/tag/JMComic1.2.2) |
| [**Ehviewer_OHOS**](https://github.com/suibianqwe/Ehviewer_OHOS)<br><sub>suibianqwe</sub> | Ehviewer on Harmony OS，原生构建，纵享丝滑。还原安卓版多数功能，同时添加了一些实用功能。现已… | 70 | 2026-12-29 | [v0.<wbr>7.<wbr>9](https://github.com/suibianqwe/Ehviewer_OHOS/releases/tag/v0.7.9) |
| [**Koma**](https://github.com/honjow/Koma)<br><sub>honjow</sub> | HarmonyOS 多源漫画阅读器 | 68 | 2026-12-28 | [v1.<wbr>8.<wbr>7](https://github.com/honjow/Koma/releases/tag/v1.8.7) |
| [**NoyACG**](https://github.com/Oearawa/NoyACG)<br><sub>Oearawa</sub> | NoyACG 第三方鸿蒙（HarmonyOS）阅读客户端 | 7 | 2026-12-28 | [v1.<wbr>0.<wbr>4](https://github.com/Oearawa/NoyACG/releases/tag/v1.0.4) |
| [**fanqie-oh**](https://github.com/fredqin2006-X/fanqie-oh)<br><sub>fredqin2006-X</sub> | 番茄OH -<wbr> HarmonyOS 6.<wbr>1+ 小说、漫画、短剧与听书客户端 | 14 | 2026-12-28 | [v1.<wbr>5.<wbr>1](https://github.com/fredqin2006-X/fanqie-oh/releases/tag/v1.5.1) |
| [**NextE**](https://github.com/erosTeam/NextE)<br><sub>erosTeam</sub> | 鸿蒙原生 E-<wbr>Hentai /<wbr> ExHentai 客户端 | 86 | 2026-12-27 | [v1.<wbr>4.<wbr>3](https://github.com/erosTeam/NextE/releases/tag/v1.4.3) |
| [**JMComic-HarmonyOS**](https://github.com/LovelyFlash/JMComic-HarmonyOS)<br><sub>LovelyFlash</sub> | 禁漫天堂（JMComic）鸿蒙原生漫画阅读器 \| HarmonyOS NEXT (API 26+) native … | 108 | 2026-12-26 | [v1.<wbr>3.<wbr>0](https://github.com/LovelyFlash/JMComic-HarmonyOS/releases/tag/v1.3.0) |
| [**Honya**](https://github.com/Twfun/Honya)<br><sub>Twfun</sub> | Honya 是基于 Mihon 二次开发的鸿蒙原生漫画阅读器，支持手机和平板，提供本地漫画导入、图源订阅、离线下载… | 9 | 2026-12-26 | [v0.<wbr>1.<wbr>6](https://github.com/Twfun/Honya/releases/tag/v0.1.6) |
| [**Bika-HarmonyOS**](https://github.com/LoMoCatAp/Bika-HarmonyOS)<br><sub>LoMoCatAp</sub> | 鸿蒙原生哔咔客户端 | 107 | 2026-12-24 | [v1.<wbr>5.<wbr>5](https://github.com/LoMoCatAp/Bika-HarmonyOS/releases/tag/v1.5.5) |
| [**wikix-harmony**](https://github.com/xiashi11/wikix-harmony)<br><sub>xiashi11</sub> | Wikipedia 的 HarmonyOS 原生客户端。ArkTS + ArkUI 开发，非官方项目。 | 1 | 2026-12-22 | [1.<wbr>3](https://github.com/xiashi11/wikix-harmony/releases/tag/1.3) |
| [**ChengJian-HarmonyOS**](https://github.com/FengHDSL/ChengJian-HarmonyOS)<br><sub>FengHDSL</sub> | 澄笺写作（ChéngJiān）是一款 HarmonyOS 原生的 Markdown 阅读器与写作工具：卡片化排版、… | 4 | 2026-12-21 | [v1.<wbr>2.<wbr>7](https://github.com/FengHDSL/ChengJian-HarmonyOS/releases/tag/v1.2.7) |
| [**Ehviewer_ohos**](https://github.com/vaple/Ehviewer_ohos)<br><sub>vaple</sub> | E-<wbr>Hentai /<wbr> ExHentai 的 HarmonyOS NEXT 客户端 | 2 | 2026-12-19 | [v1.<wbr>4.<wbr>0](https://github.com/vaple/Ehviewer_ohos/releases/tag/v1.4.0) |
| [**FreshRSS-Harmony**](https://github.com/wtronfi/FreshRSS-Harmony)<br><sub>wtronfi</sub> | 基于 HarmonyOS 的 FreshRSS 原生客户端，面向自托管用户打造的 RSS 阅读体验。 | 3 | 2026-12-18 | [2.<wbr>65](https://github.com/wtronfi/FreshRSS-Harmony/releases/tag/2.65) |
| [**Readeck-flutter-ohos**](https://github.com/seabodylibra/Readeck-flutter-ohos)<br><sub>seabodylibra</sub> | 移植到鸿蒙（OpenHarmony）的 Readeck Flutter 客户端，GPL-<wbr>3.<wbr>0-<wbr>or-<wbr>later | 2 | 2026-12-15 | [v0.<wbr>3.<wbr>4-<wbr>ohos-<wbr>release-<wbr>6](https://github.com/seabodylibra/Readeck-flutter-ohos/releases/tag/v0.3.4-ohos-release-6) |
| [**manting-ohos**](https://github.com/gudianxingkongmeng/manting-ohos)<br><sub>gudianxingkongmeng</sub> | 一个harmonyNext OS的广播听书软件 | 1 | 2026-12-15 | [v0.<wbr>0.<wbr>5](https://github.com/gudianxingkongmeng/manting-ohos/releases/tag/v0.0.5) |
| [**copyhomo**](https://github.com/CCHHHHD/copyhomo)<br><sub>CCHHHHD</sub> | 拷贝漫画 · 原生鸿蒙移植（基于 point258/<wbr>copyhomo 继续开发） | 8 | 2026-12-13 | [v1.<wbr>3.<wbr>8](https://github.com/CCHHHHD/copyhomo/releases/tag/v1.3.8) |
| [**Tangyuan-Audiobook**](https://github.com/Gentleman-Yuan/Tangyuan-Audiobook)<br><sub>Gentleman-Yuan</sub> | 鸿蒙有声书客户端 · 仅分发安装包与更新日志，不含源码 | 2 | 2026-12-11 | [1.<wbr>4.<wbr>0](https://github.com/Gentleman-Yuan/Tangyuan-Audiobook/releases/tag/1.4.0) |
| [**fleet-public**](https://github.com/wuqiangroy/fleet-public)<br><sub>wuqiangroy</sub> | 优雅、流畅、简介的鸿蒙最强 RSS 阅读器 | 3 | 2026-12-04 | [v3.<wbr>1.<wbr>0](https://github.com/wuqiangroy/fleet-public/releases/tag/v3.1.0) |
| [**VenHM**](https://github.com/CangShui/VenHM)<br><sub>CangShui</sub> | 兼容Venera源的鸿蒙开源漫画阅读器 | 24 | 2026-12-03 | [v1.<wbr>0.<wbr>12](https://github.com/CangShui/VenHM/releases/tag/v1.0.12) |
| [**legado-with-md3-harmonyos**](https://github.com/hbxs0571/legado-with-md3-harmonyos)<br><sub>hbxs0571</sub> | 支持 MD3 风格的 Legado 阅读器鸿蒙版 | 9 | 2026-11-29 | [v0.<wbr>2.<wbr>0](https://github.com/hbxs0571/legado-with-md3-harmonyos/releases/tag/v0.2.0) |
| [**PicaComic_ohos**](https://github.com/nimmi114514/PicaComic_ohos)<br><sub>nimmi114514</sub> | 鸿蒙next版PicaComic，适配HarmonyOS | 138 | 2026-11-29 | [v5.<wbr>1.<wbr>3](https://github.com/nimmi114514/PicaComic_ohos/releases/tag/v5.1.3) |
| [**manxia**](https://github.com/DaLongZhuaZi/manxia)<br><sub>DaLongZhuaZi</sub> | 漫匣是一款专为 HarmonyOS Next 平台开发的漫画阅读应用 | 65 | 2026-11-25 | [latest](https://github.com/DaLongZhuaZi/manxia/releases/tag/latest) |
| [**Anomicon**](https://github.com/Suixin04/Anomicon)<br><sub>Suixin04</sub> | 面向 HarmonyOS 的非官方 SCP 中文阅读与探索应用，支持档案与故事浏览、本地收藏、阅读历史及交互式 3… | 3 | 2026-11-25 | [v1.<wbr>2.<wbr>11(1020011)](https://github.com/Suixin04/Anomicon/releases/tag/v1.2.11(1020011)) |
| [**EhViewer-Harmony**](https://github.com/Timk-ztls/EhViewer-Harmony)<br><sub>Timk-ztls</sub> | EhViewer ported to HarmonyOS (ArkTS /<wbr> API 20) 为爱发电 | 4 | 2026-11-23 | [v2.<wbr>0.<wbr>2.<wbr>7.<wbr>4](https://github.com/Timk-ztls/EhViewer-Harmony/releases/tag/v2.0.2.7.4) |
| [**mybooks_ohos**](https://github.com/zhonxinya/mybooks_ohos)<br><sub>zhonxinya</sub> | mybooks 鸿蒙阅读器（仓库未提供简介） | 5 | 2026-11-23 | [v1.<wbr>9.<wbr>1](https://github.com/zhonxinya/mybooks_ohos/releases/tag/v1.9.1) |
| [**Sheaf-Reader**](https://github.com/simon2137/Sheaf-Reader)<br><sub>simon2137</sub> | 面向 HarmonyOS NEXT（平板 /<wbr> 2-<wbr>in-<wbr>1）的 RSS 阅读器，由 AI 移植自 Fluent R… | 3 | 2026-11-22 | [v1.<wbr>0.<wbr>8](https://github.com/simon2137/Sheaf-Reader/releases/tag/v1.0.8) |
| [**yuedu-harmony**](https://github.com/TZYLXS/yuedu-harmony)<br><sub>TZYLXS</sub> | 阅读（yuedu）HarmonyOS 客户端：接入 FnReader 的 /<wbr>api/<wbr>m/<wbr>* 手机 API、Lega… | 1 | 2026-11-07 | [v1.<wbr>0.<wbr>1](https://github.com/TZYLXS/yuedu-harmony/releases/tag/v1.0.1) |
| [**NextN**](https://github.com/erosTeam/NextN)<br><sub>erosTeam</sub> | 原生 HarmonyOS NEXT 的 nhentai（NH）非官方客户端 | 38 | 2026-11-04 | [v1.<wbr>0.<wbr>9](https://github.com/erosTeam/NextN/releases/tag/v1.0.9) |
| [**legado-Harmony**](https://github.com/mgz0227/legado-Harmony)<br><sub>mgz0227</sub> | 开源阅读鸿蒙版仓库 | 2,292 | 2026-10-26 | [V1.<wbr>0.<wbr>6.<wbr>218](https://github.com/mgz0227/legado-Harmony/releases/tag/V1.0.6.218) |
| [**qingman-reader**](https://github.com/DQ-Look/qingman-reader)<br><sub>DQ-Look</sub> | 基于 HarmonyOS (ArkTS) 的开源漫画 & 小说阅读器，支持自定义书源 \| Open-<wbr>source … | 3 | 2026-10-23 | [v1.<wbr>0.<wbr>0](https://github.com/DQ-Look/qingman-reader/releases/tag/v1.0.0) |
| [**READ-BOOKS**](https://github.com/healing1/READ-BOOKS)<br><sub>healing1</sub> | HarmonyOS 原生阅读器 · Apple 设计语言 · TXT /<wbr> EPUB /<wbr> PDF | 1 | 2026-10-22 | [v0.<wbr>2.<wbr>1](https://github.com/healing1/READ-BOOKS/releases/tag/v0.2.1) |
| [**copyhomo**](https://github.com/point258/copyhomo)<br><sub>point258</sub> | 一个原生的拷贝三方鸿蒙app | 23 | 2026-10-22 | [1.<wbr>3.<wbr>5](https://github.com/point258/copyhomo/releases/tag/1.3.5) |
| [**mangacopy-ohos**](https://github.com/dakkidaze/mangacopy-ohos)<br><sub>dakkidaze</sub> | 拷贝漫画（mangacopy.<wbr>com）的 HarmonyOS NEXT 第三方客户端（Flutter + ArkW… | 4 | 2026-10-13 | [v0.<wbr>5.<wbr>1](https://github.com/dakkidaze/mangacopy-ohos/releases/tag/v0.5.1) |
| [**gt4-ebook-reader**](https://github.com/shuhuang-1/gt4-ebook-reader)<br><sub>shuhuang-1</sub> | 华为 WATCH GT4 手表本地电子书阅读器 | 1 | 2026-10-07 | [v0.<wbr>2](https://github.com/shuhuang-1/gt4-ebook-reader/releases/tag/v0.2) |
| [**Rock-Reader**](https://github.com/Rocktier/Rock-Reader)<br><sub>Rocktier</sub> | 鸿蒙阅读应用 | 2 | 2026-09-20 | [v0.<wbr>1.<wbr>0-<wbr>alpha.<wbr>1](https://github.com/Rocktier/Rock-Reader/releases/tag/v0.1.0-alpha.1) |
| [**mr**](https://github.com/DandanLLab/mr)<br><sub>DandanLLab</sub> | 阅读类应用 mr（仓库未提供简介） | 115 | 2026-09-12 | [v2609127-<wbr>dev](https://github.com/DandanLLab/mr/releases/tag/v2609127-dev) |
| [**jm**](https://github.com/Dou-art/jm)<br><sub>Dou-art</sub> | AI移植的鸿蒙禁漫 | 1 | 2026-06-27 | [v1.<wbr>0.<wbr>0](https://github.com/Dou-art/jm/releases/tag/v1.0.0) |
| [**hlib**](https://github.com/LZZLHY/hlib)<br><sub>LZZLHY</sub> | 海阅 (HLib) -<wbr> HarmonyOS 第三方电子图书阅读客户端，基于 Z-<wbr>Library 公开镜像 API | 36 | 2026-06-27 | [v1.<wbr>0.<wbr>1](https://github.com/LZZLHY/hlib/releases/tag/v1.0.1) |
| [**Harmshelf**](https://github.com/shanyan-wcx/Harmshelf)<br><sub>shanyan-wcx</sub> | Audiobookshelf的鸿蒙原生客户端 | 38 | 2026-06-16 | [v2.<wbr>3.<wbr>0](https://github.com/shanyan-wcx/Harmshelf/releases/tag/v2.3.0) |
| [**litradar-harmonyos**](https://github.com/ZhuoxiaoYang/litradar-harmonyos)<br><sub>ZhuoxiaoYang</sub> | 📚 LitRadar — 生物医学文献追踪系统 \| 鸿蒙PC纯原生 \| PubMed + Europe PMC 直… | 0 | 2026-06-14 | [v2.<wbr>0.<wbr>0](https://github.com/ZhuoxiaoYang/litradar-harmonyos/releases/tag/v2.0.0) |
| [**Ohentai**](https://github.com/Ibukitofu/Ohentai)<br><sub>Ibukitofu</sub> | HarmonyOS版本的 E-<wbr>hentai 阅读工具 | 30 | 2026-06-13 | [0.<wbr>5.<wbr>4](https://github.com/Ibukitofu/Ohentai/releases/tag/0.5.4) |
| [**read**](https://github.com/autobcb/read)<br><sub>autobcb</sub> | 轻阅读一个全移动端可用的阅读应用，支持多端同步阅读进度，适配各种屏幕尺寸。 后端搭建视频教程：https:/<wbr>/<wbr>sp… | 926 | 2026-05-14 | [3.<wbr>4.<wbr>6b3](https://github.com/autobcb/read/releases/tag/3.4.6b3) |
| [**jingmo-for-HarmonyOS**](https://github.com/hefengbao/jingmo-for-HarmonyOS)<br><sub>hefengbao</sub> | 京墨（鸿蒙版）,技术栈使用官方提供的 ArkTS、ArkUI、ArkData、ArkWeb、NetworkKit 等 | 56 | 2026-01-15 | [v1.<wbr>2.<wbr>1](https://github.com/hefengbao/jingmo-for-HarmonyOS/releases/tag/v1.2.1) |
| [**copi-ohos**](https://github.com/niuhuan/copi-ohos)<br><sub>niuhuan</sub> | 鸿蒙NEXT 拷贝漫画客户端 | 83 | 2025-06-23 | [v0.<wbr>0.<wbr>6](https://github.com/niuhuan/copi-ohos/releases/tag/v0.0.6) |
| [**PicACG_Next**](https://github.com/Luxcis/PicACG_Next)<br><sub>Luxcis</sub> | 哔咔漫画 鸿蒙NEXT版 | 112 | 2024-12-15 | [v1.<wbr>0.<wbr>0](https://github.com/Luxcis/PicACG_Next/releases/tag/v1.0.0) |
| [**WanAndroidHarmoney**](https://github.com/RedRackham1994/WanAndroidHarmoney)<br><sub>RedRackham1994</sub> | 使用ArkTS API9实现的鸿蒙玩安卓客户端 | 11 | 2024-06-05 | [1.<wbr>0.<wbr>0](https://github.com/RedRackham1994/WanAndroidHarmoney/releases/tag/1.0.0) |

[↑ 返回菜单](#hap-menu)

</details>

<a id="hap-education" name="hap-education"></a>

<details open>
<summary><strong>教育</strong>（25 个项目）</summary>

| 项目 | 简介 | ⭐ Stars | 📅 更新日期 | 🏷️ 最新版本 |
|:-----|:-----|:-------:|:-----------:|:------------|
| [**NeoWarp-for-HarmonyOS**](https://github.com/NeoWarpEditor/NeoWarp-for-HarmonyOS)<br><sub>NeoWarpEditor</sub> | 适配HarmonyOS的NeoWarp，一款基于TurboWarp的全功能编辑器，https:/<wbr>/<wbr>github.<wbr>c… | 4 | 2027-01-01 | [1.<wbr>0.<wbr>0](https://github.com/NeoWarpEditor/NeoWarp-for-HarmonyOS/releases/tag/1.0.0) |
| [**ShuYoHarmony**](https://github.com/rskzayton/ShuYoHarmony)<br><sub>rskzayton</sub> | SHU友 原生鸿蒙版 — 专为上海大学师生设计的校园一站式服务 HarmonyOS 应用 | 1 | 2026-12-30 | [v0.<wbr>9.<wbr>2](https://github.com/rskzayton/ShuYoHarmony/releases/tag/v0.9.2) |
| [**hyacinthus**](https://github.com/ZYTEric/hyacinthus)<br><sub>ZYTEric</sub> | 跨平台学生客户端，支持实时同步课件、离线缓存与导出 PDF | 5 | 2026-12-20 | [1.<wbr>1.<wbr>3](https://github.com/ZYTEric/hyacinthus/releases/tag/1.1.3) |
| [**njuschedule-hmos**](https://github.com/WheretoSleepinNJU/njuschedule-hmos)<br><sub>WheretoSleepinNJU</sub> | 呢喃课表（NJU Schedule NEXT）—— 南哪课表 App 的 HarmonyOS /<wbr> ArkTS 原生重写版 | 1 | 2026-12-20 | [v0.<wbr>3.<wbr>5](https://github.com/WheretoSleepinNJU/njuschedule-hmos/releases/tag/v0.3.5) |
| [**LexiGlow**](https://github.com/peryixing-lab/LexiGlow)<br><sub>peryixing-lab</sub> | 词萤 · LexiGlow — HarmonyOS 英语单词记忆应用（间隔重复 · 离线词库 · 桌面卡片） | 1 | 2026-12-20 | [v2.<wbr>0.<wbr>0](https://github.com/peryixing-lab/LexiGlow/releases/tag/v2.0.0) |
| [**UBAA-Ark**](https://github.com/li-peipeipeipei/UBAA-Ark)<br><sub>li-peipeipeipei</sub> | UBAA 的 HarmonyOS 原生特别版 · ArkTS /<wbr> ArkUI /<wbr> HDS · Make BUAA … | 1 | 2026-12-08 | [v0.<wbr>9.<wbr>3](https://github.com/li-peipeipeipei/UBAA-Ark/releases/tag/v0.9.3) |
| [**hangyuantong**](https://github.com/Marchematics/hangyuantong)<br><sub>Marchematics</sub> | 航院通 · 郑航课表/<wbr>考试/<wbr>成绩/<wbr>空闲教室/<wbr>校园公告｜原作者 @hobson2233 的 MIT 开源项目，本仓库… | 1 | 2026-12-08 | [v0.<wbr>61.<wbr>0](https://github.com/Marchematics/hangyuantong/releases/tag/v0.61.0) |
| [**DanXi_HarmonyOS**](https://github.com/GoodNima/DanXi_HarmonyOS)<br><sub>GoodNima</sub> | 旦挞（DanTa）· DanXi 原生鸿蒙移植版 · ArkTS /<wbr> ArkUI · HarmonyOS API … | 1 | 2026-12-07 | [v0.<wbr>2.<wbr>0.<wbr>0-<wbr>alpha](https://github.com/GoodNima/DanXi_HarmonyOS/releases/tag/v0.2.0.0-alpha) |
| [**DailyNic_HMOS**](https://github.com/Your-USTC/DailyNic_HMOS)<br><sub>Your-USTC</sub> | 为鸿蒙 NEXT 打造的中科大本科生生活类 App | 33 | 2026-12-06 | [3.<wbr>0.<wbr>0](https://github.com/Your-USTC/DailyNic_HMOS/releases/tag/3.0.0) |
| [**NJMUHelper**](https://github.com/PengXio-ai/NJMUHelper)<br><sub>PengXio-ai</sub> | 南依助手 · 南京医科大学教务信息的鸿蒙原生客户端 | 2 | 2026-12-03 | [v2.<wbr>10.<wbr>63](https://github.com/PengXio-ai/NJMUHelper/releases/tag/v2.10.63) |
| [**zhifan**](https://github.com/Kicklice/zhifan)<br><sub>Kicklice</sub> | 知反——AI 错题本（提供未签名 HAP 发布） | 2 | 2026-11-30 | [v1.<wbr>1.<wbr>1](https://github.com/Kicklice/zhifan/releases/tag/v1.1.1) |
| [**class-tools-harmony**](https://github.com/Link0Kong/class-tools-harmony)<br><sub>Link0Kong</sub> | 班级工具站 · HarmonyOS 原生客户端：ArkTS + ArkUI（Stage 模型），零第三方运行依赖，… | 1 | 2026-11-27 | [v1.<wbr>0.<wbr>21](https://github.com/Link0Kong/class-tools-harmony/releases/tag/v1.0.21) |
| [**koma**](https://github.com/TNXG/koma)<br><sub>TNXG</sub> | 大学课表应用。支持教务直连自动同步、本地 OCR 验证码识别、AI 识图与 JSON 离线导入。 | 6 | 2026-11-24 | [v0.<wbr>0.<wbr>3](https://github.com/TNXG/koma/releases/tag/v0.0.3) |
| [**sdmuApplication**](https://github.com/Alanine-gH/sdmuApplication)<br><sub>Alanine-gH</sub> | 山东管理学院校园服务客户端鸿蒙原生复刻版，覆盖门户、课表、一卡通、通讯录与消息待办 | 0 | 2026-11-23 | [v3.<wbr>3.<wbr>0](https://github.com/Alanine-gH/sdmuApplication/releases/tag/v3.3.0) |
| [**Tesslo**](https://github.com/yuanbaobaoo/Tesslo)<br><sub>yuanbaobaoo</sub> | Tesslo 是一个以 Scratch3 为核心、面向 HarmonyOS 平台的积木编程桌面应用。 | 1 | 2026-11-20 | [v1.<wbr>1.<wbr>2](https://github.com/yuanbaobaoo/Tesslo/releases/tag/v1.1.2) |
| [**Fuxiaowai**](https://github.com/kmmiku/Fuxiaowai)<br><sub>kmmiku</sub> | 福小外 · 福州外语外贸学院课表软件 ｜ HarmonyOS 鸿蒙版 0.<wbr>1.<wbr>1，Android 版预留 | 0 | 2026-11-15 | [android-<wbr>v0.<wbr>1.<wbr>1](https://github.com/kmmiku/Fuxiaowai/releases/tag/android-v0.1.1) |
| [**jidecards-anki-harmonyos**](https://github.com/wuweiyouzuoju/jidecards-anki-harmonyos)<br><sub>wuweiyouzuoju</sub> | 基于 HarmonyOS 的 Anki 卡片学习客户端，复用 Anki Rust 后端 | 29 | 2026-11-14 | [v26.<wbr>11.<wbr>15.<wbr>15](https://github.com/wuweiyouzuoju/jidecards-anki-harmonyos/releases/tag/v26.11.15.15) |
| [**duolinguo-harmonyos**](https://github.com/zywbjj/duolinguo-harmonyos)<br><sub>zywbjj</sub> | 多邻国（Duolingo）鸿蒙版（仓库未提供简介） | 5 | 2026-10-29 | [v1.<wbr>0.<wbr>13](https://github.com/zywbjj/duolinguo-harmonyos/releases/tag/v1.0.13) |
| [**deepquest**](https://github.com/meowqwe/deepquest)<br><sub>meowqwe</sub> | 深问 DeepQuest · 期末刷题神器｜导入 PDF/<wbr>Word/<wbr>TXT 题库，离线刷题、错题本、SM-<wbr>2 自动复习。 | 3 | 2026-10-22 | [v0.<wbr>1.<wbr>11](https://github.com/meowqwe/deepquest/releases/tag/v0.1.11) |
| [**word-assistant**](https://github.com/mmcc65/word-assistant)<br><sub>mmcc65</sub> | 本地优先、跨平台、可自定义连续播报的开源生词助手，支持 Windows、PWA、Android 与 HarmonyOS。 | 3 | 2026-09-27 | [v1.<wbr>1.<wbr>4](https://github.com/mmcc65/word-assistant/releases/tag/v1.1.4) |
| [**HiXD**](https://github.com/PollenWang6/HiXD)<br><sub>PollenWang6</sub> | XDU鸿蒙校园助手 | 4 | 2026-08-05 | [v1.<wbr>5.<wbr>0](https://github.com/PollenWang6/HiXD/releases/tag/v1.5.0) |
| [**zju-learning-assistant-OH**](https://github.com/picklerick422/zju-learning-assistant-OH)<br><sub>picklerick422</sub> | 浙江大学学习助手的鸿蒙移植版 | 1 | 2026-06-16 | [v0.<wbr>1.<wbr>1](https://github.com/picklerick422/zju-learning-assistant-OH/releases/tag/v0.1.1) |
| [**ShuaTi**](https://github.com/xiaomoHM/ShuaTi)<br><sub>xiaomoHM</sub> | 刷题宝-<wbr> 一款离线、开源、鸿蒙应用刷题神器 | 3 | 2026-06-10 | [ShuaTi](https://github.com/xiaomoHM/ShuaTi/releases/tag/ShuaTi) |
| [**Dictionareow**](https://github.com/awaLiny2333/Dictionareow)<br><sub>awaLiny2333</sub> | 可读取 MDict 词典的 HarmonyOS／OpenHarmony 应用 | 9 | 2026-02-12 | [0.<wbr>1.<wbr>2](https://github.com/awaLiny2333/Dictionareow/releases/tag/0.1.2) |
| [**idut-HarmonyOS-Next**](https://github.com/tianlongbaobao/idut-HarmonyOS-Next)<br><sub>tianlongbaobao</sub> | 原生鸿蒙i大工社区版 | 14 | 2025-09-04 | [6.<wbr>7.<wbr>2](https://github.com/tianlongbaobao/idut-HarmonyOS-Next/releases/tag/6.7.2) |

[↑ 返回菜单](#hap-menu)

</details>

<a id="hap-proxy" name="hap-proxy"></a>

<details open>
<summary><strong>代理工具</strong>（46 个项目）</summary>

| 项目 | 简介 | ⭐ Stars | 📅 更新日期 | 🏷️ 最新版本 |
|:-----|:-----|:-------:|:-----------:|:------------|
| [**ClashBox-Enhanced**](https://github.com/ykandbl/ClashBox-Enhanced)<br><sub>ykandbl</sub> | HarmonyOS NEXT 版 ClashBox 自维护增强分支，改进 VPN 稳定性、订阅兼容性、节点测试并提… | 38 | 2027-01-01 | [v2.<wbr>5.<wbr>0](https://github.com/ykandbl/ClashBox-Enhanced/releases/tag/v2.5.0) |
| [**bowel-ohos**](https://github.com/weiba1699/bowel-ohos)<br><sub>weiba1699</sub> | Bowel（mihomo 内核）鸿蒙移植版代理客户端，支持订阅管理、分应用路由与 VPN 扩展 | 10 | 2026-12-31 | [v1.<wbr>0.<wbr>0-<wbr>fix58](https://github.com/weiba1699/bowel-ohos/releases/tag/v1.0.0-fix58) |
| [**HarmonyOS-sing-box**](https://github.com/huixiao666/HarmonyOS-sing-box)<br><sub>huixiao666</sub> | 鸿蒙版 sing-<wbr>box：基于 VpnExtensionAbility 与 Go 内核（非官方） | 7 | 2026-12-31 | [1.<wbr>1.<wbr>6](https://github.com/huixiao666/HarmonyOS-sing-box/releases/tag/1.1.6) |
| [**Mihu**](https://github.com/YasinTian/Mihu)<br><sub>YasinTian</sub> | 米湖（Mihu）：100% 开源的 HarmonyOS NEXT 原生代理客户端，基于 mihomo 内核 | 0 | 2026-12-31 | [v1.<wbr>0.<wbr>3](https://github.com/YasinTian/Mihu/releases/tag/v1.0.3) |
| [**ArkClash**](https://github.com/VOD-Studio/ArkClash)<br><sub>VOD-Studio</sub> | 原生 HarmonyOS NEXT 代理客户端：mihomo 内核，ArkTS/<wbr>ArkUI 界面，交互参考 FlC… | 210 | 2026-12-30 | [v0.<wbr>7.<wbr>5-<wbr>beta.<wbr>2](https://github.com/VOD-Studio/ArkClash/releases/tag/v0.7.5-beta.2) |
| [**Bettbox**](https://github.com/htoay/Bettbox)<br><sub>htoay</sub> | 又一款更好用的鸿蒙 Mihomo（Clash.<wbr>Meta）客户端 | 108 | 2026-12-30 | [ohos-<wbr>v1.<wbr>20.<wbr>6](https://github.com/htoay/Bettbox/releases/tag/ohos-v1.20.6) |
| [**clashh**](https://github.com/LanceC417/clashh)<br><sub>LanceC417</sub> | ClashH · 基于 mihomo 的 HarmonyOS 原生网络代理客户端，支持手机、平板和独立电脑预览版 | 58 | 2026-12-30 | [v0.<wbr>4.<wbr>2](https://github.com/LanceC417/clashh/releases/tag/v0.4.2) |
| [**Clash-Via-for-HarmonyOS-NEXT**](https://github.com/xyxkgjx/Clash-Via-for-HarmonyOS-NEXT)<br><sub>xyxkgjx</sub> | Clash Via 是一款 HarmonyOS NEXT 原生代理客户端，内置 Mihomo 内核，适配手机、折叠… | 10 | 2026-12-30 | [v1.<wbr>1.<wbr>2-<wbr>beta.<wbr>2](https://github.com/xyxkgjx/Clash-Via-for-HarmonyOS-NEXT/releases/tag/v1.1.2-beta.2) |
| [**v2rayH**](https://github.com/JuckyLee668/v2rayH)<br><sub>JuckyLee668</sub> | 此项目是基于鸿蒙平台开发的xray和sing-<wbr>box双内核代理工具，适用于Harmony OS NEXT 6.<wbr>1及以上。 | 70 | 2026-12-30 | [v0.<wbr>3.<wbr>8](https://github.com/JuckyLee668/v2rayH/releases/tag/v0.3.8) |
| [**tailscale-hos**](https://github.com/adlsdztony/tailscale-hos)<br><sub>adlsdztony</sub> | 面向 HarmonyOS PC（ARM64）的实验性原生 Tailscale 客户端 | 1 | 2026-12-29 | [v1.<wbr>0.<wbr>0-<wbr>beta.<wbr>4](https://github.com/adlsdztony/tailscale-hos/releases/tag/v1.0.0-beta.4) |
| [**home-cloud-shield**](https://github.com/Tlntin/home-cloud-shield)<br><sub>Tlntin</sub> | 鸿蒙家庭云防护客户端（仓库未提供简介） | 74 | 2026-12-29 | [v0.<wbr>2.<wbr>9](https://github.com/Tlntin/home-cloud-shield/releases/tag/v0.2.9) |
| [**proxypane**](https://github.com/shpirt/proxypane)<br><sub>shpirt</sub> | 鸿蒙代理客户端（优先支持 sing-<wbr>box，其次 Clash 系列） | 3 | 2026-12-29 | [v0.<wbr>1.<wbr>8](https://github.com/shpirt/proxypane/releases/tag/v0.1.8) |
| [**TunBox**](https://github.com/xiaoli8571/TunBox)<br><sub>xiaoli8571</sub> | TunBox 的 HarmonyOS NEXT 客户端：1.<wbr>0 起基于 Concord（Rust）内核的原生代理工… | 167 | 2026-12-29 | [v1.<wbr>0.<wbr>0](https://github.com/xiaoli8571/TunBox/releases/tag/v1.0.0) |
| [**FlClash-HarmonyOS**](https://github.com/se-planet/FlClash-HarmonyOS)<br><sub>se-planet</sub> | FlClash 鸿蒙版 · 基于 Concord 的 HarmonyOS 7 开源代理客户端。支持按应用分流、订阅… | 1 | 2026-12-28 | [v0.<wbr>9.<wbr>6.<wbr>8](https://github.com/se-planet/FlClash-HarmonyOS/releases/tag/v0.9.6.8) |
| [**hiddify_harmonyOs**](https://github.com/sitkinYip/hiddify_harmonyOs)<br><sub>sitkinYip</sub> | Hiddify 鸿蒙版第三方代理客户端，支持订阅导入、节点测速、分应用路由与 VPN 转发 | 0 | 2026-12-28 | [v0.<wbr>1.<wbr>2](https://github.com/sitkinYip/hiddify_harmonyOs/releases/tag/v0.1.2) |
| [**hongmengVPN**](https://github.com/zhangC2625/hongmengVPN)<br><sub>zhangC2625</sub> | 轻量型VPN，适用于鸿蒙 | 2 | 2026-12-28 | [v1.<wbr>1.<wbr>0](https://github.com/zhangC2625/hongmengVPN/releases/tag/v1.1.0) |
| [**VelaLink**](https://github.com/mo-miller-685/VelaLink)<br><sub>mo-miller-685</sub> | 面向 HarmonyOS 与 Windows 的网络配置、流量分流与连接诊断客户端 | 1 | 2026-12-26 | [harmony-<wbr>v0.<wbr>25.<wbr>0-<wbr>preview.<wbr>1](https://github.com/mo-miller-685/VelaLink/releases/tag/harmony-v0.25.0-preview.1) |
| [**MeshArc**](https://github.com/flypigJ/MeshArc)<br><sub>flypigJ</sub> | MeshArc——HarmonyOS NEXT 原生 Tailscale 客户端：连接设备、传输文件并浏览远程存储 | 82 | 2026-12-26 | [v2.<wbr>3.<wbr>0](https://github.com/flypigJ/MeshArc/releases/tag/v2.3.0) |
| [**LexiClash**](https://github.com/peryixing-lab/LexiClash)<br><sub>peryixing-lab</sub> | 由 OHClash 迭代而来的 HarmonyOS 7 原生代理客户端，基于 ArkTS /<wbr> ArkUI 与 mi… | 25 | 2026-12-25 | [v1.<wbr>5.<wbr>0-<wbr>beta](https://github.com/peryixing-lab/LexiClash/releases/tag/v1.5.0-beta) |
| [**Cexing**](https://github.com/Starfie1d1272/Cexing)<br><sub>Starfie1d1272</sub> | 策星 · Cexing — HarmonyOS 原生智能分流代理客户端｜导入订阅即用，Mihomo Smart 自… | 4 | 2026-12-23 | [v1.<wbr>0.<wbr>0](https://github.com/Starfie1d1272/Cexing/releases/tag/v1.0.0) |
| [**FlClash-ohos**](https://github.com/Kepler16f/FlClash-ohos)<br><sub>Kepler16f</sub> | FlClash 鸿蒙原生版：基于 Concord 内核的代理客户端，支持 TUN 模式、分应用代理、订阅管理与内置… | 71 | 2026-12-22 | [v0.<wbr>9.<wbr>7-<wbr>ohos](https://github.com/Kepler16f/FlClash-ohos/releases/tag/v0.9.7-ohos) |
| [**weavepath-harmonyos**](https://github.com/BruceCheung666/weavepath-harmonyos)<br><sub>BruceCheung666</sub> | 织径 WeavePath · 非官方 HarmonyOS 原生 Tailscale 客户端，支持 MagicDNS… | 1 | 2026-12-18 | [v0.<wbr>2.<wbr>1](https://github.com/BruceCheung666/weavepath-harmonyos/releases/tag/v0.2.1) |
| [**harmony-kslmkf-karing-hap**](https://github.com/ks-lm-kf/harmony-kslmkf-karing-hap)<br><sub>ks-lm-kf</sub> | 基于 Karing／sing-<wbr>box 构建的鸿蒙 HAP 测试版 | 100 | 2026-12-14 | [v1.<wbr>12.<wbr>1](https://github.com/ks-lm-kf/harmony-kslmkf-karing-hap/releases/tag/v1.12.1) |
| [**FlClash-ohos**](https://github.com/tljk/FlClash-ohos)<br><sub>tljk</sub> | 基于 ClashMeta 的多平台代理客户端，简洁易用、开源无广告 | 457 | 2026-12-12 | [v0.<wbr>8.<wbr>99+202612120<wbr>1](https://github.com/tljk/FlClash-ohos/releases/tag/v0.8.99%2B2026121201) |
| [**afrp-client**](https://github.com/afrpnet/afrp-client)<br><sub>afrpnet</sub> | AFRP OIDC 客户端（Windows／macOS／Linux／Android／HarmonyOS／OpenWrt） | 3 | 2026-12-11 | [v1.<wbr>4.<wbr>10](https://github.com/afrpnet/afrp-client/releases/tag/v1.4.10) |
| [**HarmoTail-Releases**](https://github.com/wuwu888/HarmoTail-Releases)<br><sub>wuwu888</sub> | HarmoTail -<wbr> Tailscale for HarmonyOS NEXT /<wbr> 鸿蒙 Tailscale /<wbr>… | 28 | 2026-11-29 | [v0.<wbr>17.<wbr>6](https://github.com/wuwu888/HarmoTail-Releases/releases/tag/v0.17.6) |
| [**way-harmonyos**](https://github.com/being123321/way-harmonyos)<br><sub>being123321</sub> | 非官方鸿蒙移植的 xray 客户端（HarmonyOS /<wbr> ArkTS，内核 aimalygin/<wbr>xray-<wbr>rus… | 4 | 2026-11-27 | [v0.<wbr>10.<wbr>21](https://github.com/being123321/way-harmonyos/releases/tag/v0.10.21) |
| [**V2ray_ohos**](https://github.com/ches2010/V2ray_ohos)<br><sub>ches2010</sub> | V2RayNG 移植到 HarmonyOS NEXT（ArkTS + ArkUI + NAPI，通过 ohos-<wbr>g… | 1 | 2026-11-24 | [v2.<wbr>0.<wbr>1](https://github.com/ches2010/V2ray_ohos/releases/tag/v2.0.1) |
| [**sing-box-for-harmonyos**](https://github.com/being123321/sing-box-for-harmonyos)<br><sub>being123321</sub> | 非官方鸿蒙 sing-<wbr>box 客户端：ArkUI 界面、VPN Extension，参考 SFA 的配置与仪表盘 | 26 | 2026-11-22 | [fix-<wbr>groups-<wbr>bg-<wbr>beta-<wbr>r1](https://github.com/being123321/sing-box-for-harmonyos/releases/tag/fix-groups-bg-beta-r1) |
| [**ReedBox**](https://github.com/RzdPai/ReedBox)<br><sub>RzdPai</sub> | HarmonyOS NEXT 平台 sing-<wbr>box 客户端 | 6 | 2026-11-21 | [v0.<wbr>5.<wbr>70](https://github.com/RzdPai/ReedBox/releases/tag/v0.5.70) |
| [**harmonyOS-wireguard-client**](https://github.com/volcano911/harmonyOS-wireguard-client)<br><sub>volcano911</sub> | 鸿蒙7上能用的WireGuard client。用C重写 | 4 | 2026-11-18 | [v1.<wbr>3.<wbr>4](https://github.com/volcano911/harmonyOS-wireguard-client/releases/tag/v1.3.4) |
| [**v2raym-hos**](https://github.com/ansun1714/v2raym-hos)<br><sub>ansun1714</sub> | HarmonyOS 上的 V2rayM 客户端：ArkTS UI + mihomo (Go) 内核 + NAPI … | 3 | 2026-11-08 | [hap-<wbr>latest](https://github.com/ansun1714/v2raym-hos/releases/tag/hap-latest) |
| [**ClashOhos**](https://github.com/ls965526741/ClashOhos)<br><sub>ls965526741</sub> | HarmonyOS NEXT 非官方 Clash.<wbr>Meta 客户端：VPN 扩展加载 mihomo，UI 仅 RE… | 8 | 2026-11-01 | [v0.<wbr>1.<wbr>0](https://github.com/ls965526741/ClashOhos/releases/tag/v0.1.0) |
| [**NekoBox4Harmony**](https://github.com/xiaoli8571/NekoBox4Harmony)<br><sub>xiaoli8571</sub> | HarmonyOS NEXT 版 NekoBox 风格 VPN 客户端：进程内 sing-<wbr>box 1.<wbr>11.<wbr>9 c… | 103 | 2026-11-01 | [v2.<wbr>7.<wbr>0](https://github.com/xiaoli8571/NekoBox4Harmony/releases/tag/v2.7.0) |
| [**Clash-Mate-for-HarmonyOS**](https://github.com/levinrinco/Clash-Mate-for-HarmonyOS)<br><sub>levinrinco</sub> | HarmonyOS 原生 Clash 客户端，基于 mihomo。IPv4/<wbr>IPv6 双栈，支持桌面卡片、长时任务… | 63 | 2026-10-23 | [v2.<wbr>11.<wbr>36.<wbr>1](https://github.com/levinrinco/Clash-Mate-for-HarmonyOS/releases/tag/v2.11.36.1) |
| [**TunnelArk**](https://github.com/RockyMtnWolf/TunnelArk)<br><sub>RockyMtnWolf</sub> | 隧舟 TunnelArk: independent HarmonyOS Tailscale and FRP cli… | 14 | 2026-10-16 | [v1.<wbr>1.<wbr>3](https://github.com/RockyMtnWolf/TunnelArk/releases/tag/v1.1.3) |
| [**Paws**](https://github.com/richerfu/Paws)<br><sub>richerfu</sub> | 基于 Clash／mihomo 的 OpenHarmony 客户端，原生 ArkUI 界面，由 meow-<wbr>rs 与… | 36 | 2026-10-16 | [v1.<wbr>2.<wbr>0](https://github.com/richerfu/Paws/releases/tag/v1.2.0) |
| [**clash-dashboard-ho**](https://github.com/zhisibi/clash-dashboard-ho)<br><sub>zhisibi</sub> | 鸿蒙版clash面板。 | 1 | 2026-10-11 | [v1.<wbr>2.<wbr>10](https://github.com/zhisibi/clash-dashboard-ho/releases/tag/v1.2.10) |
| [**SSRVPN_Harmony**](https://github.com/xiaoli8571/SSRVPN_Harmony)<br><sub>xiaoli8571</sub> | SSRVPN（Clash／Mihomo）移植到 HarmonyOS NEXT：ArkTS 界面 + 进程内 c-<wbr>s… | 16 | 2026-09-24 | [v5.<wbr>7.<wbr>0-<wbr>smart](https://github.com/xiaoli8571/SSRVPN_Harmony/releases/tag/v5.7.0-smart) |
| [**OhosXray**](https://github.com/Henry-Fox/OhosXray)<br><sub>Henry-Fox</sub> | HarmonyOS /<wbr> 鸿蒙系统级 VPN（VpnExtensionAbility + Xray-<wbr>core）示例；… | 6 | 2026-09-16 | [v1.<wbr>2.<wbr>3](https://github.com/Henry-Fox/OhosXray/releases/tag/v1.2.3) |
| [**lumine-for-harmonyos**](https://github.com/SnishaperTeam/lumine-for-harmonyos)<br><sub>SnishaperTeam</sub> | lumine在HarmonyOS平台的clash风格实现 | 4 | 2026-09-12 | [v0.<wbr>1.<wbr>0](https://github.com/SnishaperTeam/lumine-for-harmonyos/releases/tag/v0.1.0) |
| [**tailmesh**](https://github.com/wanmeime/tailmesh)<br><sub>wanmeime</sub> | HarmonyOS NEXT 平台 Tailscale 协议客户端 | 13 | 2026-08-29 | [v1.<wbr>0.<wbr>0](https://github.com/wanmeime/tailmesh/releases/tag/v1.0.0) |
| [**ClashHM**](https://github.com/maxin0324/ClashHM)<br><sub>maxin0324</sub> | 鸿蒙版 Clash 客户端 | 8 | 2026-07-17 | [v0.<wbr>1.<wbr>0](https://github.com/maxin0324/ClashHM/releases/tag/v0.1.0) |
| [**ClashBox**](https://github.com/xiaobaigroup/ClashBox)<br><sub>xiaobaigroup</sub> | HarmonyOS NEXT的代理软件 | 5,212 | 2026-04-02 | [1.<wbr>7.<wbr>4](https://github.com/xiaobaigroup/ClashBox/releases/tag/1.7.4) |
| [**etohos**](https://github.com/collaborative-creation/etohos)<br><sub>collaborative-creation</sub> | EasyTier for 鸿蒙 | 33 | 2026-03-31 | [v1.<wbr>0.<wbr>9](https://github.com/collaborative-creation/etohos/releases/tag/v1.0.9) |
| [**Clash-For-HarmonyOS**](https://github.com/2766859801/Clash-For-HarmonyOS)<br><sub>2766859801</sub> | 鸿蒙版 Clash 代理客户端（仓库未提供简介） | 29 | 2024-11-18 | [v1.<wbr>0](https://github.com/2766859801/Clash-For-HarmonyOS/releases/tag/v1.0) |

[↑ 返回菜单](#hap-menu)

</details>

<a id="hap-games" name="hap-games"></a>

<details open>
<summary><strong>游戏</strong>（39 个项目）</summary>

| 项目 | 简介 | ⭐ Stars | 📅 更新日期 | 🏷️ 最新版本 |
|:-----|:-----|:-------:|:-----------:|:------------|
| [**Pvz-Gardendless-harmony**](https://github.com/WingedFin1251/Pvz-Gardendless-harmony)<br><sub>WingedFin1251</sub> | Pvz Gardendless的鸿蒙移植版 | 10 | 2027-01-01 | [v0.<wbr>16.<wbr>44](https://github.com/WingedFin1251/Pvz-Gardendless-harmony/releases/tag/v0.16.44) |
| [**ShinkiEMU**](https://github.com/Project-Shinkirou/ShinkiEMU)<br><sub>Project-Shinkirou</sub> | 跨平台视觉小说库管理器与原生引擎内核（Windows、Linux、macOS、Android、iOS、OpenHa… | 26 | 2027-01-01 | [1.<wbr>0.<wbr>1](https://github.com/Project-Shinkirou/ShinkiEMU/releases/tag/1.0.1) |
| [**amcl**](https://github.com/LZZLHY/amcl)<br><sub>LZZLHY</sub> | AMCL 是面向 HarmonyOS NEXT 的独立第三方 Minecraft Java 版启动器。Indepe… | 141 | 2026-12-31 | [v1.<wbr>0.<wbr>10](https://github.com/LZZLHY/amcl/releases/tag/v1.0.10) |
| [**nxohos**](https://github.com/hashiqi12138/nxohos)<br><sub>hashiqi12138</sub> | 在 HarmonyOS NEXT 上原生运行 Switch 游戏：NSO AArch64 静态重写、Horizon… | 22 | 2026-12-30 | [v0.<wbr>8.<wbr>9](https://github.com/hashiqi12138/nxohos/releases/tag/v0.8.9) |
| [**hollow-knight-silksong-harmonyos**](https://github.com/rosabea666/hollow-knight-silksong-harmonyos)<br><sub>rosabea666</sub> | 《空洞骑士：丝之歌》的鸿蒙 7 原生移植构建工具，面向 ARM64 与 Vulkan | 6 | 2026-12-30 | [v2.<wbr>0.<wbr>2-<wbr>harmonyos.<wbr>20261230](https://github.com/rosabea666/hollow-knight-silksong-harmonyos/releases/tag/v2.0.2-harmonyos.20261230) |
| [**ASFShortcut-HN**](https://github.com/azhuge233/ASFShortcut-HN)<br><sub>azhuge233</sub> | HarmonyOS NEXT 版 ArchiSteamFarm 客户端 | 0 | 2026-12-29 | [1.<wbr>8.<wbr>1-<wbr>1](https://github.com/azhuge233/ASFShortcut-HN/releases/tag/1.8.1-1) |
| [**KantaiHomo**](https://github.com/CsCesium/KantaiHomo)<br><sub>CsCesium</sub> | 鸿蒙平台舰队 Collection（KantaiCollection）查看器 | 6 | 2026-12-28 | [v1.<wbr>3.<wbr>0](https://github.com/CsCesium/KantaiHomo/releases/tag/v1.3.0) |
| [**labyrinth-huawei**](https://github.com/Eastman1734/labyrinth-huawei)<br><sub>Eastman1734</sub> | 华为 WATCH 5／6 上的滚球迷宫游戏，通过倾斜手表控制小球，移植自 Wear OS 版 | 1 | 2026-12-23 | [v1.<wbr>0.<wbr>0](https://github.com/Eastman1734/labyrinth-huawei/releases/tag/v1.0.0) |
| [**Phigros_HarmonyOS_adapter**](https://github.com/sxyzc233/Phigros_HarmonyOS_adapter)<br><sub>sxyzc233</sub> | Phigros 鸿蒙适配版（仓库未提供简介） | 26 | 2026-12-21 | [v4.<wbr>2.<wbr>0-<wbr>frame-<wbr>pacing](https://github.com/sxyzc233/Phigros_HarmonyOS_adapter/releases/tag/v4.2.0-frame-pacing) |
| [**horizon-ohos**](https://github.com/ks-lm-kf/horizon-ohos)<br><sub>ks-lm-kf</sub> | Horizon 鸿蒙移植版：用 Rust 实现的《我的世界》Java 版 26.<wbr>3 | 0 | 2026-12-21 | [v0.<wbr>1.<wbr>1-<wbr>preview](https://github.com/ks-lm-kf/horizon-ohos/releases/tag/v0.1.1-preview) |
| [**HRA20K**](https://github.com/IChuJianI/HRA20K)<br><sub>IChuJianI</sub> | VERA20K的纯血鸿蒙移植版本 | 11 | 2026-12-19 | [v1.<wbr>5](https://github.com/IChuJianI/HRA20K/releases/tag/v1.5) |
| [**HOpenRA**](https://github.com/IChuJianI/HOpenRA)<br><sub>IChuJianI</sub> | OpenRA的鸿蒙移植版 | 2 | 2026-12-18 | [v1.<wbr>0.<wbr>28](https://github.com/IChuJianI/HOpenRA/releases/tag/v1.0.28) |
| [**TravelerNote**](https://github.com/having5548/TravelerNote)<br><sub>having5548</sub> | 一个安卓/<wbr>鸿蒙的旅行者便携工具 | 1 | 2026-12-13 | [v1.<wbr>3.<wbr>5](https://github.com/having5548/TravelerNote/releases/tag/v1.3.5) |
| [**d2r-mobile**](https://github.com/jhaizhou-ops/d2r-mobile)<br><sub>jhaizhou-ops</sub> | Open-<wbr>source compatibility layer for Diablo II: Resurrecte… | 5,548 | 2026-12-07 | [v2.<wbr>3.<wbr>9](https://github.com/jhaizhou-ops/d2r-mobile/releases/tag/v2.3.9) |
| [**Pokemon_SA_for_HarmonyOS**](https://github.com/GoodNima/Pokemon_SA_for_HarmonyOS)<br><sub>GoodNima</sub> | 鸿蒙原生移植版宝可梦SA，基于PC原版，本仓库仅发布hap安装包。 | 12 | 2026-12-07 | [1.<wbr>2.<wbr>0.<wbr>0](https://github.com/GoodNima/Pokemon_SA_for_HarmonyOS/releases/tag/1.2.0.0) |
| [**HiloadSender**](https://github.com/azhuge233/HiloadSender)<br><sub>azhuge233</sub> | 鸿蒙（6.<wbr>0+）平台的 PS4／PS5 payload 发送器 | 0 | 2026-12-01 | [1.<wbr>1.<wbr>1](https://github.com/azhuge233/HiloadSender/releases/tag/1.1.1) |
| [**las-recomp-ohos**](https://github.com/xiaoheng11111/las-recomp-ohos)<br><sub>xiaoheng11111</sub> | Las 重新编译版鸿蒙移植（仓库未提供简介） | 0 | 2026-11-24 | [v17.<wbr>8](https://github.com/xiaoheng11111/las-recomp-ohos/releases/tag/v17.8) |
| [**MC4HOS**](https://github.com/BytinIsDead/MC4HOS)<br><sub>BytinIsDead</sub> | HarmonyOS／OpenHarmony 版 Minecraft | 1 | 2026-11-22 | [v1.<wbr>0.<wbr>1](https://github.com/BytinIsDead/MC4HOS/releases/tag/v1.0.1) |
| [**saltline-harmonyos**](https://github.com/Faster-001/saltline-harmonyos)<br><sub>Faster-001</sub> | Saltline 游戏鸿蒙版 | 3 | 2026-11-21 | [1.<wbr>0.<wbr>1](https://github.com/Faster-001/saltline-harmonyos/releases/tag/1.0.1) |
| [**GardendlessLoader**](https://github.com/Dey410/GardendlessLoader)<br><sub>Dey410</sub> | 轻量级跨平台加载器，可在本地导入并运行 Gardendless 网页资源；作者附个人社交渠道 | 102 | 2026-11-15 | [v0.<wbr>9.<wbr>1](https://github.com/Dey410/GardendlessLoader/releases/tag/v0.9.1) |
| [**touchable-ohos**](https://github.com/F7s/touchable-ohos)<br><sub>F7s</sub> | 《节奏天国 Groove》独立鸿蒙移植：应用外壳 + 预构建内核，需自备游戏文件，不含游戏数据 | 3 | 2026-11-13 | [v1.<wbr>0.<wbr>0](https://github.com/F7s/touchable-ohos/releases/tag/v1.0.0) |
| [**MindustryArk**](https://github.com/haohandc/MindustryArk)<br><sub>haohandc</sub> | 一款鸿蒙版Mindustry启动器 \| A launcher that runs Mindustry on Har… | 9 | 2026-11-12 | [v2.<wbr>2.<wbr>0](https://github.com/haohandc/MindustryArk/releases/tag/v2.2.0) |
| [**shattered-pixel-dungeon-harmony**](https://github.com/xir0905/shattered-pixel-dungeon-harmony)<br><sub>xir0905</sub> | 破碎像素地牢鸿蒙移植 | 2 | 2026-11-10 | [v4.<wbr>0.<wbr>2.<wbr>1-<wbr>port.<wbr>1](https://github.com/xir0905/shattered-pixel-dungeon-harmony/releases/tag/v4.0.2.1-port.1) |
| [**Hps2**](https://github.com/ljq123ok/Hps2)<br><sub>ljq123ok</sub> | HPS2——HarmonyOS／OpenHarmony 平台 PS2 模拟器 | 8 | 2026-11-09 | [v0.<wbr>18](https://github.com/ljq123ok/Hps2/releases/tag/v0.18) |
| [**HarmonyOS-GTA-V**](https://github.com/MinamiJogen/HarmonyOS-GTA-V)<br><sub>MinamiJogen</sub> | 鸿蒙原生运行的GTA V | 15 | 2026-10-27 | [v1.<wbr>0.<wbr>1](https://github.com/MinamiJogen/HarmonyOS-GTA-V/releases/tag/v1.0.1) |
| [**OpenCMR2-ohos**](https://github.com/GetZ110/OpenCMR2-ohos)<br><sub>GetZ110</sub> | OpenCMR2 鸿蒙手机移植版，基于官方 SDL3/<wbr>Vulkan，支持触控操作与 ZIP 游戏资源导入，目前仅适… | 0 | 2026-10-20 | [ohos-<wbr>v0.<wbr>1.<wbr>0-<wbr>preview.<wbr>1](https://github.com/GetZ110/OpenCMR2-ohos/releases/tag/ohos-v0.1.0-preview.1) |
| [**ABCL**](https://github.com/ABCmouren/ABCL)<br><sub>ABCmouren</sub> | ABCL — HarmonyOS 上的 Minecraft Java 版启动器（HMCL 移植版） | 0 | 2026-10-05 | [v2.<wbr>0.<wbr>0](https://github.com/ABCmouren/ABCL/releases/tag/v2.0.0) |
| [**OH-OpenTTD**](https://github.com/TennousuAthena/OH-OpenTTD)<br><sub>TennousuAthena</sub> | OH-<wbr>OpenTTD：基于《运输大亨豪华版》的开源模拟游戏鸿蒙版 | 1 | 2026-10-03 | [15.<wbr>3-<wbr>harmonyos.<wbr>2](https://github.com/TennousuAthena/OH-OpenTTD/releases/tag/15.3-harmonyos.2) |
| [**bibilabu--harmonyos**](https://github.com/point258/bibilabu--harmonyos)<br><sub>point258</sub> | 一个以封装web为基础的cs饰品比价程序，暂时弥补网易buff和悠悠有品暂未上架的遗憾 | 3 | 2026-09-26 | [1.<wbr>0](https://github.com/point258/bibilabu--harmonyos/releases/tag/1.0) |
| [**HX360E**](https://github.com/1440196924/HX360E)<br><sub>1440196924</sub> | 鸿蒙XBOX360模拟器，基于Xenia移植 | 10 | 2026-09-18 | [1.<wbr>0.<wbr>2](https://github.com/1440196924/HX360E/releases/tag/1.0.2) |
| [**vmrp-ohos**](https://github.com/Jiagu1218/vmrp-ohos)<br><sub>Jiagu1218</sub> | vmrp MRP 模拟器移植到鸿蒙 | 2 | 2026-08-09 | [v0.<wbr>3.<wbr>1](https://github.com/Jiagu1218/vmrp-ohos/releases/tag/v0.3.1) |
| [**HarmonyOS-McCraftLaucher**](https://github.com/BOMODCN/HarmonyOS-McCraftLaucher)<br><sub>BOMODCN</sub> | 基于HarmonyOS的我的世界启动器 | 3 | 2026-06-03 | [1.<wbr>0.<wbr>0](https://github.com/BOMODCN/HarmonyOS-McCraftLaucher/releases/tag/1.0.0) |
| [**HomoLauncher**](https://github.com/xiaobaigroup/HomoLauncher)<br><sub>xiaobaigroup</sub> | 面向 HarmonyOS NEXT 的 Minecraft Java 版启动器 | 62 | 2026-02-27 | [1.<wbr>1.<wbr>0](https://github.com/xiaobaigroup/HomoLauncher/releases/tag/1.1.0) |
| [**harmonyos-libretro-emulator**](https://github.com/daugf2527/harmonyos-libretro-emulator)<br><sub>daugf2527</sub> | 鸿蒙 Libretro 模拟器前端：ArkTS + C++ + XComponent（GLES／Vulkan），支… | 7 | 2026-02-10 | [v0.<wbr>0.<wbr>0-<wbr>stage123-<wbr>202602101246<wbr>06](https://github.com/daugf2527/harmonyos-libretro-emulator/releases/tag/v0.0.0-stage123-20260210124606) |
| [**moonlight-harmonyos**](https://github.com/likuai2010/moonlight-harmonyos)<br><sub>likuai2010</sub> | Moonlight 游戏串流鸿蒙版（仓库未提供简介） | 121 | 2025-11-24 | [remote-<wbr>desktop](https://github.com/likuai2010/moonlight-harmonyos/releases/tag/remote-desktop) |
| [**MCB_OHOS**](https://github.com/lxdklp/MCB_OHOS)<br><sub>lxdklp</sub> | Minecraft Box的鸿蒙版仓库 | 15 | 2025-10-11 | [v1.<wbr>2.<wbr>0](https://github.com/lxdklp/MCB_OHOS/releases/tag/v1.2.0) |
| [**Pokedex_Next**](https://github.com/Luxcis/Pokedex_Next)<br><sub>Luxcis</sub> | 宝可梦图鉴 鸿蒙版 | 9 | 2025-01-07 | [v1.<wbr>0.<wbr>0](https://github.com/Luxcis/Pokedex_Next/releases/tag/v1.0.0) |
| [**buttercup**](https://github.com/Cateners/buttercup)<br><sub>Cateners</sub> | 给原生鸿蒙/<wbr>纯血鸿蒙/<wbr>鸿蒙Next的JoiPlay/<wbr>Tyranor模拟器替代 | 13 | 2024-12-24 | [v0.<wbr>0.<wbr>1](https://github.com/Cateners/buttercup/releases/tag/v0.0.1) |
| [**Snake_NEXT**](https://github.com/awaLiny2333/Snake_NEXT)<br><sub>awaLiny2333</sub> | HarmonyOS NEXT 平台贪吃蛇游戏 | 3 | 2024-08-13 | [v1.<wbr>0.<wbr>0](https://github.com/awaLiny2333/Snake_NEXT/releases/tag/v1.0.0) |

[↑ 返回菜单](#hap-menu)

</details>

<a id="hap-development" name="hap-development"></a>

<details open>
<summary><strong>开发</strong>（85 个项目）</summary>

| 项目 | 简介 | ⭐ Stars | 📅 更新日期 | 🏷️ 最新版本 |
|:-----|:-----|:-------:|:-----------:|:------------|
| [**next-orca-harmony**](https://github.com/warecast/next-orca-harmony)<br><sub>warecast</sub> | Orca（Next Orca）非官方社区鸿蒙客户端 | 11 | 2027-01-01 | [v2027.<wbr>1.<wbr>4](https://github.com/warecast/next-orca-harmony/releases/tag/v2027.1.4) |
| [**reddy**](https://github.com/hyjprprr/reddy)<br><sub>hyjprprr</sub> | Reddy 是一款基于 HarmonyOS NEXT 的 Redis 图形化客户端，面向手机、平板与 2in1 设… | 1 | 2027-01-01 | [v2.<wbr>0.<wbr>0](https://github.com/hyjprprr/reddy/releases/tag/v2.0.0) |
| [**dsh-ohos**](https://github.com/dengxiangtian114-cloud/dsh-ohos)<br><sub>dengxiangtian114-cloud</sub> | DeepSeek Harness 的鸿蒙应用外壳 | 1 | 2027-01-01 | [v0.<wbr>2.<wbr>14](https://github.com/dengxiangtian114-cloud/dsh-ohos/releases/tag/v0.2.14) |
| [**counter**](https://github.com/Fourleven/counter)<br><sub>Fourleven</sub> | 连接自建 Hermes Agent 的鸿蒙客户端，支持对话、审批、通知与内嵌 Tailscale | 2 | 2027-01-01 | [v1.<wbr>1.<wbr>0](https://github.com/Fourleven/counter/releases/tag/v1.1.0) |
| [**Android-SSH-Codex**](https://github.com/wkj2333666/Android-SSH-Codex)<br><sub>wkj2333666</sub> | Codex 桌面风格移动界面，可在 Android 与 OpenHarmony 上通过 SSH 安全控制远程 Codex | 4 | 2027-01-01 | [v0.<wbr>5.<wbr>13](https://github.com/wkj2333666/Android-SSH-Codex/releases/tag/v0.5.13) |
| [**lessagent**](https://github.com/DASungta/lessagent)<br><sub>DASungta</sub> | 简码（LessAgent）— 独立第三方 T3 Code 鸿蒙原生客户端（ArkTS /<wbr> ArkUI）｜Indep… | 12 | 2027-01-01 | [v0.<wbr>1.<wbr>31](https://github.com/DASungta/lessagent/releases/tag/v0.1.31) |
| [**orca-harmony**](https://github.com/Gelis826/orca-harmony)<br><sub>Gelis826</sub> | Orca（Orcea）鸿蒙社区适配版，作为桌面端编码代理配对端，支持会话、代码 Diff、交互式终端与任务自动化 | 11 | 2027-01-01 | [v0.<wbr>0.<wbr>89-<wbr>hm.<wbr>4](https://github.com/Gelis826/orca-harmony/releases/tag/v0.0.89-hm.4) |
| [**pocket-harness-ohos**](https://github.com/snoworwind/pocket-harness-ohos)<br><sub>snoworwind</sub> | DeepSeek Harness 的 HarmonyOS 原生版：官方 Web GUI + IEC 原生执行核 +… | 3 | 2027-01-01 | [v0.<wbr>3.<wbr>0.<wbr>4](https://github.com/snoworwind/pocket-harness-ohos/releases/tag/v0.3.0.4) |
| [**harmonyos**](https://github.com/KettuAI/harmonyos)<br><sub>KettuAI</sub> | Kettu 鸿蒙版（社区驱动）：原生 ArkTS／ArkUI 配对端，可端到端加密管理电脑上的 Claude Co… | 12 | 2027-01-01 | [v0.<wbr>1.<wbr>33](https://github.com/KettuAI/harmonyos/releases/tag/v0.1.33) |
| [**arkgravity**](https://github.com/geoqypm-bit/arkgravity)<br><sub>geoqypm-bit</sub> | 鸿蒙 PC /<wbr> 平板上的 Google Antigravity 增强版，支持原生权限、本机 CUA 操控与 MCP 直连 | 1 | 2026-12-31 | [v2.<wbr>43.<wbr>1](https://github.com/geoqypm-bit/arkgravity/releases/tag/v2.43.1) |
| [**dsh-mobile**](https://github.com/hyfdracula/dsh-mobile)<br><sub>hyfdracula</sub> | 用手机远程控制本机 DeepSeek Harness：鸿蒙客户端 + 配对网关插件 | 63 | 2026-12-30 | [v3.<wbr>6.<wbr>2](https://github.com/hyfdracula/dsh-mobile/releases/tag/v3.6.2) |
| [**OrcaNext**](https://github.com/real-LEONEAST/OrcaNext)<br><sub>real-LEONEAST</sub> | 原生 HarmonyOS NEXT 版 Orca 配对端，可在手机、平板与 MateBook 上管理编码代理、工作… | 8 | 2026-12-30 | [v0.<wbr>4.<wbr>3](https://github.com/real-LEONEAST/OrcaNext/releases/tag/v0.4.3) |
| [**alma-ohos**](https://github.com/VitoCoooper/alma-ohos)<br><sub>VitoCoooper</sub> | Alma Next 非官方鸿蒙原生配对端，连接电脑上的 Alma 继续对话、查看工具输出与切换模型 | 0 | 2026-12-29 | [v0.<wbr>2.<wbr>0](https://github.com/VitoCoooper/alma-ohos/releases/tag/v0.2.0) |
| [**ohos-workload**](https://github.com/springmin/ohos-workload)<br><sub>springmin</sub> | 面向 OpenHarmony 的 .<wbr>NET 平台工作负载，包含 MSBuild 包、ArkTS 外壳、原生宿主与测试套件 | 0 | 2026-12-29 | [x64-<wbr>kaihongos-<wbr>publicnet-<wbr>probe…](https://github.com/springmin/ohos-workload/releases/tag/x64-kaihongos-publicnet-probe-20261229) |
| [**dsh-desktop-hos**](https://github.com/fellow99/dsh-desktop-hos)<br><sub>fellow99</sub> | Electron 37 on HarmonyOS /<wbr> OpenHarmony — run DeepSeek Har… | 6 | 2026-12-28 | [v0.<wbr>4.<wbr>0](https://github.com/fellow99/dsh-desktop-hos/releases/tag/v0.4.0) |
| [**pi-desktop-ark**](https://github.com/fellow99/pi-desktop-ark)<br><sub>fellow99</sub> | HarmonyOS Edition（HarmonyOS 版），进程内 Node.<wbr>js 运行时（@fellow99/<wbr>… | 2 | 2026-12-28 | [v0.<wbr>26.<wbr>1](https://github.com/fellow99/pi-desktop-ark/releases/tag/v0.26.1) |
| [**pi-desktop-hos**](https://github.com/fellow99/pi-desktop-hos)<br><sub>fellow99</sub> | 基于 Electron 的桌面封装，可在 HarmonyOS／OpenHarmony 上运行 pi desktop… | 1 | 2026-12-28 | [v0.<wbr>26.<wbr>1](https://github.com/fellow99/pi-desktop-hos/releases/tag/v0.26.1) |
| [**dsh-desktop-ark**](https://github.com/fellow99/dsh-desktop-ark)<br><sub>fellow99</sub> | 官方 DeepSeek Harness（DSH）Web UI 原样运行在鸿蒙 2in1／平板的系统 ArkWeb … | 6 | 2026-12-28 | [v0.<wbr>4.<wbr>0](https://github.com/fellow99/dsh-desktop-ark/releases/tag/v0.4.0) |
| [**Qodex**](https://github.com/llnode/Qodex)<br><sub>llnode</sub> | 面向鸿蒙手机与平板的原生 AI 开发工作台 | 11 | 2026-12-27 | [v2.<wbr>5.<wbr>10](https://github.com/llnode/Qodex/releases/tag/v2.5.10) |
| [**DSH-HarmonyOS**](https://github.com/2676368593/DSH-HarmonyOS)<br><sub>2676368593</sub> | DeepSeek Harness 的 HarmonyOS 端社区重建仓库：上游 dsh-<wbr>Go 无法兼顾鸿蒙，这里用… | 1 | 2026-12-27 | [v1.<wbr>0.<wbr>0](https://github.com/2676368593/DSH-HarmonyOS/releases/tag/v1.0.0) |
| [**DSH-Harmony**](https://github.com/stlin256/DSH-Harmony)<br><sub>stlin256</sub> | DeepSeek Harness 的 HarmonyOS 原生客户端（ArkUI/<wbr>ArkTS）：会话、工具调用、审… | 34 | 2026-12-27 | [v0.<wbr>5.<wbr>1](https://github.com/stlin256/DSH-Harmony/releases/tag/v0.5.1) |
| [**ZCodeX**](https://github.com/yuanbaobaoo/ZCodeX)<br><sub>yuanbaobaoo</sub> | ZCodeX -<wbr> ZCode Desktop 鸿蒙系统（HarmonyOS）适配版本 | 26 | 2026-12-27 | [v4.<wbr>2.<wbr>0-<wbr>ohos-<wbr>patch3](https://github.com/yuanbaobaoo/ZCodeX/releases/tag/v4.2.0-ohos-patch3) |
| [**XAiStudio**](https://github.com/Snortom/XAiStudio)<br><sub>Snortom</sub> | Coder Studio官方发行仓库 | 3 | 2026-12-27 | [2.<wbr>0.<wbr>8](https://github.com/Snortom/XAiStudio/releases/tag/2.0.8) |
| [**swai**](https://github.com/shuwei-ai/swai)<br><sub>shuwei-ai</sub> | HarmonyOS NEXT 个人智能体 | 77 | 2026-12-26 | [v1.<wbr>0.<wbr>14](https://github.com/shuwei-ai/swai/releases/tag/v1.0.14) |
| [**Shuyuan-AgentOS**](https://github.com/cnbprd/Shuyuan-AgentOS)<br><sub>cnbprd</sub> | 枢元智能体操作系统（Shuyuan AgentOS）：基于 OpenHarmony 的五层 SystemAbili… | 0 | 2026-12-26 | [usb-<wbr>maker-<wbr>v2.<wbr>3.<wbr>1](https://github.com/cnbprd/Shuyuan-AgentOS/releases/tag/usb-maker-v2.3.1) |
| [**dsh-go-ohos-v4**](https://github.com/2676368593/dsh-go-ohos-v4)<br><sub>2676368593</sub> | DSH Go 鸿蒙侧构建 v5.<wbr>0：跟上上游 1.<wbr>5.<wbr>0，含引擎失败卡片阈值与扫码/<wbr>语音/<wbr>分享修复（上游 ccch… | 5 | 2026-12-26 | [v7.<wbr>0](https://github.com/2676368593/dsh-go-ohos-v4/releases/tag/v7.0) |
| [**oc-desktop-hos**](https://github.com/fellow99/oc-desktop-hos)<br><sub>fellow99</sub> | 基于 Electron 的 opencode 桌面代理封装，运行于 HarmonyOS /<wbr> OpenHarmony… | 0 | 2026-12-25 | [v2.<wbr>5.<wbr>1](https://github.com/fellow99/oc-desktop-hos/releases/tag/v2.5.1) |
| [**Guncat-Work-for-hmos**](https://github.com/zhubowen-bot/Guncat-Work-for-hmos)<br><sub>zhubowen-bot</sub> | 鸿蒙原生 AI 工作台｜不止电脑，鸿蒙手机也能用：鸿蒙原生 shell 容器（命令是 HarmonyOS .<wbr>so，… | 28 | 2026-12-25 | [v8.<wbr>0.<wbr>0](https://github.com/zhubowen-bot/Guncat-Work-for-hmos/releases/tag/v8.0.0) |
| [**blender-harmonyos**](https://github.com/tzhazuma/blender-harmonyos)<br><sub>tzhazuma</sub> | Blender 核心库的 OpenHarmony 移植与地形渲染演示，并非完整 Blender 应用 | 0 | 2026-12-24 | [v5.<wbr>3.<wbr>0-<wbr>alpha-<wbr>ohos-<wbr>core1](https://github.com/tzhazuma/blender-harmonyos/releases/tag/v5.3.0-alpha-ohos-core1) |
| [**qt6-openharmony**](https://github.com/tzhazuma/qt6-openharmony)<br><sub>tzhazuma</sub> | Qt 6.<wbr>8.<wbr>3 的 OpenHarmony 移植补丁，支持交叉构建 Qt 核心库、图形库与平台插件 | 0 | 2026-12-24 | [qt6.<wbr>8.<wbr>3-<wbr>ohos-<wbr>demo-<wbr>hap-<wbr>v1](https://github.com/tzhazuma/qt6-openharmony/releases/tag/qt6.8.3-ohos-demo-hap-v1) |
| [**XCube**](https://github.com/YANGZX22/XCube)<br><sub>YANGZX22</sub> | 面向 HarmonyOS 7 的原生 AI 代理 Harness | 3 | 2026-12-24 | [v2.<wbr>3.<wbr>0](https://github.com/YANGZX22/XCube/releases/tag/v2.3.0) |
| [**VSCode2theMoon**](https://github.com/Xinkun-WANG/VSCode2theMoon)<br><sub>Xinkun-WANG</sub> | 面向鸿蒙电脑的 VSCodium 代码编辑器移植版 | 1 | 2026-12-20 | [v1.<wbr>143.<wbr>1-<wbr>h1.<wbr>2.<wbr>012](https://github.com/Xinkun-WANG/VSCode2theMoon/releases/tag/v1.143.1-h1.2.012) |
| [**rove**](https://github.com/noahlann/rove)<br><sub>noahlann</sub> | 自托管的 CLI 移动工作台。在手机上接回电脑中的 Codex 会话，查看 Diff、回答提问、处理审批，连接 C… | 3 | 2026-12-20 | [v1.<wbr>0.<wbr>4](https://github.com/noahlann/rove/releases/tag/v1.0.4) |
| [**ylcs-kmp**](https://github.com/rachel-ylcs/ylcs-kmp)<br><sub>rachel-ylcs</sub> | Kotlin Multiplatform跨平台框架☀ Rachel  Theme组件库 ☀ 官方示例银临茶舍APP | 33 | 2026-12-15 | [release3.<wbr>7.<wbr>4](https://github.com/rachel-ylcs/ylcs-kmp/releases/tag/release3.7.4) |
| [**StarPivot**](https://github.com/XiotenStellar67/StarPivot)<br><sub>XiotenStellar67</sub> | 星枢 StarPivot —— 鸿蒙版Shizuku，把 HDC 的 shell 能力封装成本机 HTTP 接口 | 63 | 2026-12-12 | [v1.<wbr>2.<wbr>7.<wbr>43](https://github.com/XiotenStellar67/StarPivot/releases/tag/v1.2.7.43) |
| [**servo**](https://github.com/servo/servo)<br><sub>servo</sub> | Servo 旨在为开发者提供轻量、高性能方案，用于在应用中嵌入 Web 技术 | 39,343 | 2026-12-11 | [v0.<wbr>9.<wbr>0](https://github.com/servo/servo/releases/tag/v0.9.0) |
| [**openharmony-hello-world**](https://github.com/xinzi1229/openharmony-hello-world)<br><sub>xinzi1229</sub> | OpenHarmony Hello World——点击按钮显示 Hello World | 0 | 2026-12-06 | [latest](https://github.com/xinzi1229/openharmony-hello-world/releases/tag/latest) |
| [**dsh-harmony**](https://github.com/enoughpower/dsh-harmony)<br><sub>enoughpower</sub> | DSH Harmony 客户端 搭配 dsh-<wbr>pocket 使用 | 8 | 2026-12-03 | [v2.<wbr>0.<wbr>4](https://github.com/enoughpower/dsh-harmony/releases/tag/v2.0.4) |
| [**DS-Bot-HarmonyOS**](https://github.com/DingXiaoWu0512/DS-Bot-HarmonyOS)<br><sub>DingXiaoWu0512</sub> | DS Bot 鸿蒙版——DS Bot 移动应用的 HarmonyOS 5.<wbr>0（API 26）移植，具备 Noise… | 5 | 2026-11-24 | [v0.<wbr>3.<wbr>10](https://github.com/DingXiaoWu0512/DS-Bot-HarmonyOS/releases/tag/v0.3.10) |
| [**dsh-hos**](https://github.com/Jerrylee2044/dsh-hos)<br><sub>Jerrylee2044</sub> | DSH HOS — 在 HarmonyOS 上运行完整 DeepSeek Harness 的自研原生运行时；Mat… | 1 | 2026-11-24 | [v0.<wbr>2.<wbr>3-<wbr>alpha.<wbr>2-<wbr>hos.<wbr>425](https://github.com/Jerrylee2044/dsh-hos/releases/tag/v0.2.3-alpha.2-hos.425) |
| [**cc-haha-mobile-for-harmony**](https://github.com/KOTMMMMM/cc-haha-mobile-for-harmony)<br><sub>KOTMMMMM</sub> | Claude Code（cc-<wbr>haha）鸿蒙 NEXT 客户端：流式聊天、工具权限审批、内置 Tailscale … | 0 | 2026-11-22 | [v1.<wbr>1.<wbr>0](https://github.com/KOTMMMMM/cc-haha-mobile-for-harmony/releases/tag/v1.1.0) |
| [**ohos-terminal**](https://github.com/BytinIsDead/ohos-terminal)<br><sub>BytinIsDead</sub> | 鸿蒙平台终端、SSH／SFTP 客户端与双栏文件浏览器（ArkTS + libssh2/<wbr>mbedTLS） | 0 | 2026-11-22 | [v1.<wbr>0.<wbr>0](https://github.com/BytinIsDead/ohos-terminal/releases/tag/v1.0.0) |
| [**t3code-harmony**](https://github.com/EwhenJoo/t3code-harmony)<br><sub>EwhenJoo</sub> | Unofficial native HarmonyOS client for T3 Code (ArkTS /<wbr> A… | 0 | 2026-11-18 | [v0.<wbr>1.<wbr>0](https://github.com/EwhenJoo/t3code-harmony/releases/tag/v0.1.0) |
| [**dsh-phone**](https://github.com/VB085/dsh-phone)<br><sub>VB085</sub> | 基于 DSHM 的 DeepSeek Harness 鸿蒙手机本地运行适配 · Phone preview | 0 | 2026-11-04 | [v0.<wbr>1.<wbr>0-<wbr>phone-<wbr>preview.<wbr>2](https://github.com/VB085/dsh-phone/releases/tag/v0.1.0-phone-preview.2) |
| [**kdevelop-ohos-artifacts**](https://github.com/2847181243-ops/kdevelop-ohos-artifacts)<br><sub>2847181243-ops</sub> | KDevelop 鸿蒙 PC 版 HAP 构建产物（仅发布包；源码位于 atomgit.<wbr>com/<wbr>jumping_<wbr>g… | 0 | 2026-10-31 | [v0.<wbr>9.<wbr>62](https://github.com/2847181243-ops/kdevelop-ohos-artifacts/releases/tag/v0.9.62) |
| [**openharmony-pqc-mlkem**](https://github.com/Chayd-Sun/openharmony-pqc-mlkem)<br><sub>Chayd-Sun</sub> | 面向 OpenHarmony DAYU200（RK3568）的 ML-<wbr>KEM-<wbr>512 实现、AArch64 优化与… | 1 | 2026-10-23 | [v1.<wbr>0.<wbr>2](https://github.com/Chayd-Sun/openharmony-pqc-mlkem/releases/tag/v1.0.2) |
| [**harmonyos-imu-rate-probe**](https://github.com/Lin-Ruipeng/harmonyos-imu-rate-probe)<br><sub>Lin-Ruipeng</sub> | 鸿蒙原生 IMU 采样率探针：API22 应用，来自 Mate 80 Pro Max 的可复现报告与原始 CSV（… | 0 | 2026-10-21 | [validation-<wbr>2026-<wbr>10-<wbr>21](https://github.com/Lin-Ruipeng/harmonyos-imu-rate-probe/releases/tag/validation-2026-10-21) |
| [**GoTally**](https://github.com/WingedFin1251/GoTally)<br><sub>WingedFin1251</sub> | 本地优先的 OpenCode Go 用量统计面板 — HarmonyOS 原生应用（ArkTS）：配额窗口、Tok… | 0 | 2026-10-10 | [v1.<wbr>7.<wbr>1](https://github.com/WingedFin1251/GoTally/releases/tag/v1.7.1) |
| [**NGF**](https://github.com/DaLongZhuaZi/NGF)<br><sub>DaLongZhuaZi</sub> | 一款面向 HarmonyOS Next 的可复用软件开发框架 | 10 | 2026-10-07 | [nightly](https://github.com/DaLongZhuaZi/NGF/releases/tag/nightly) |
| [**arkcat**](https://github.com/ZM-BAD/arkcat)<br><sub>ZM-BAD</sub> | ArkCat——纯鸿蒙 GitHub 客户端 | 25 | 2026-10-05 | [v1.<wbr>0.<wbr>1](https://github.com/ZM-BAD/arkcat/releases/tag/v1.0.1) |
| [**dsh-harmonyos-pc**](https://github.com/QinpanWan/dsh-harmonyos-pc)<br><sub>QinpanWan</sub> | 让 DeepSeek Harness(dsh) 在 HarmonyOS 完整跑起来：缓存优化对话预设 + 启动补丁… | 51 | 2026-09-25 | [v1.<wbr>0.<wbr>0-<wbr>pc](https://github.com/QinpanWan/dsh-harmonyos-pc/releases/tag/v1.0.0-pc) |
| [**KuiklyNotification**](https://github.com/AriaLEntropy/KuiklyNotification)<br><sub>AriaLEntropy</sub> | 基于 Kuikly 的跨端本地通知组件（Android /<wbr> iOS /<wbr> 鸿蒙） | 0 | 2026-09-25 | [1.<wbr>0.<wbr>0](https://github.com/AriaLEntropy/KuiklyNotification/releases/tag/1.0.0) |
| [**Ateng-Flutter**](https://github.com/atengk/Ateng-Flutter)<br><sub>atengk</sub> | 🚀 基于 Flutter & Dart 的跨平台演示工程，集成 GitHub Actions 全平台全架构自动化构… | 0 | 2026-09-23 | [v1.<wbr>0.<wbr>0](https://github.com/atengk/Ateng-Flutter/releases/tag/v1.0.0) |
| [**dbx-ohos**](https://github.com/GetZ110/dbx-ohos)<br><sub>GetZ110</sub> | DBX 数据库客户端在 HarmonyOS 上的移植工程：ArkUI Web + Rust NAPI 内嵌 dbx… | 8 | 2026-09-19 | [v1.<wbr>4.<wbr>1-<wbr>dbx0.<wbr>6.<wbr>9](https://github.com/GetZ110/dbx-ohos/releases/tag/v1.4.1-dbx0.6.9) |
| [**HarmonyOS_ArkUI_Demo_API26**](https://github.com/MrCashmere/HarmonyOS_ArkUI_Demo_API26)<br><sub>MrCashmere</sub> | 一个自包含的 HarmonyOS NEXT 工程（不依赖任何其它工程即可编译运行）， 用来把「应用内主题色怎么做到… | 5 | 2026-09-16 | [v1](https://github.com/MrCashmere/HarmonyOS_ArkUI_Demo_API26/releases/tag/v1) |
| [**ohos-apps**](https://github.com/shihuan1999/ohos-apps)<br><sub>shihuan1999</sub> | 面向 openJiuwen 设备应用商店的 OpenHarmony riscv64（K3 pico）应用发布 | 0 | 2026-09-07 | [v1.<wbr>1.<wbr>0](https://github.com/shihuan1999/ohos-apps/releases/tag/v1.1.0) |
| [**OHEmacs**](https://github.com/Abhi-Flex1/OHEmacs)<br><sub>Abhi-Flex1</sub> | Emacs 移植并适配到 OpenHarmony 与基于鸿蒙的系统 | 9 | 2026-09-05 | [v0.<wbr>1.<wbr>0](https://github.com/Abhi-Flex1/OHEmacs/releases/tag/v0.1.0) |
| [**terminAI**](https://github.com/GarhinZhou/terminAI)<br><sub>GarhinZhou</sub> | 鸿蒙CLI-<wbr>Agent管理器 | 5 | 2026-08-31 | [v1.<wbr>1.<wbr>0](https://github.com/GarhinZhou/terminAI/releases/tag/v1.1.0) |
| [**openjiuwen-ohos-port**](https://github.com/shihuan1999/openjiuwen-ohos-port)<br><sub>shihuan1999</sub> | openJiuwen + KB 代理 + Agent Store + kbapp HAP 在 OpenHarmon… | 0 | 2026-08-29 | [v1.<wbr>0.<wbr>0](https://github.com/shihuan1999/openjiuwen-ohos-port/releases/tag/v1.0.0) |
| [**Hey**](https://github.com/xiaoli8571/Hey)<br><sub>xiaoli8571</sub> | HarmonyOS NEXT 原生网络隧道与协议调试客户端，需自备服务器 | 5 | 2026-08-17 | [v1.<wbr>3.<wbr>4](https://github.com/xiaoli8571/Hey/releases/tag/v1.3.4) |
| [**dsh-harmonyos**](https://github.com/xiaogouyo/dsh-harmonyos)<br><sub>xiaogouyo</sub> | DeepSeek Harness 鸿蒙客户端：Electron 壳应用 + HAP 打包（ohos_<wbr>electro… | 5 | 2026-08-15 | [v1.<wbr>0.<wbr>4-<wbr>diag](https://github.com/xiaogouyo/dsh-harmonyos/releases/tag/v1.0.4-diag) |
| [**HmHex**](https://github.com/GarhinZhou/HmHex)<br><sub>GarhinZhou</sub> | ImHex 鸿蒙版 | 5 | 2026-08-13 | [v1.<wbr>38.<wbr>1-<wbr>hmhex.<wbr>1](https://github.com/GarhinZhou/HmHex/releases/tag/v1.38.1-hmhex.1) |
| [**HarmonyDemo**](https://github.com/cvabm/HarmonyDemo)<br><sub>cvabm</sub> | 鸿蒙demo | 0 | 2026-08-11 | [v1.<wbr>0.<wbr>0](https://github.com/cvabm/HarmonyDemo/releases/tag/v1.0.0) |
| [**ohos-scrcpy-app**](https://github.com/guoxiucai/ohos-scrcpy-app)<br><sub>guoxiucai</sub> | 鸿镜是一个类似安卓Scrcpy，面向 OpenHarmony 设备的投屏开发调试工具。客户端基于Flutter 跨… | 22 | 2026-07-30 | [1.<wbr>0.<wbr>3](https://github.com/guoxiucai/ohos-scrcpy-app/releases/tag/1.0.3) |
| [**ohos-bindtest-app**](https://github.com/AuroraMaster/ohos-bindtest-app)<br><sub>AuroraMaster</sub> | HarmonyOS／OpenHarmony Rust NDK 绑定的端侧测试台：每个绑定对应一项 napi 检查，… | 0 | 2026-07-22 | [v0.<wbr>1.<wbr>0](https://github.com/AuroraMaster/ohos-bindtest-app/releases/tag/v0.1.0) |
| [**OHcodex**](https://github.com/HanversionOvO/OHcodex)<br><sub>HanversionOvO</sub> | 在鸿蒙 PC 上通过 HiShell 使用 codex-<wbr>cli | 19 | 2026-06-17 | [v1.<wbr>0.<wbr>0](https://github.com/HanversionOvO/OHcodex/releases/tag/v1.0.0) |
| [**OHcode**](https://github.com/HanversionOvO/OHcode)<br><sub>HanversionOvO</sub> | 在鸿蒙电脑上运行 VS Code | 144 | 2026-06-10 | [v1.<wbr>0.<wbr>0](https://github.com/HanversionOvO/OHcode/releases/tag/v1.0.0) |
| [**HiSH**](https://github.com/harmoninux/HiSH)<br><sub>harmoninux</sub> | 在鸿蒙上运行Linux Shell，支持手机、平板、2in1/<wbr>PC | 733 | 2026-05-16 | [release-<wbr>20260516](https://github.com/harmoninux/HiSH/releases/tag/release-20260516) |
| [**turbo-ai-chat-harmonyos**](https://github.com/Turbo1123/turbo-ai-chat-harmonyos)<br><sub>Turbo1123</sub> | HarmonyOS NEXT 原生 Gemma 4 MNN 端侧大模型聊天演示 | 5 | 2026-05-09 | [v0.<wbr>1.<wbr>0](https://github.com/Turbo1123/turbo-ai-chat-harmonyos/releases/tag/v0.1.0) |
| [**tauri-ohos-test**](https://github.com/Islatri/tauri-ohos-test)<br><sub>Islatri</sub> | Tauri API 在鸿蒙上的测试 | 5 | 2026-04-15 | [v0.<wbr>1.<wbr>3](https://github.com/Islatri/tauri-ohos-test/releases/tag/v0.1.3) |
| [**ServoDemo**](https://github.com/jschwe/ServoDemo)<br><sub>jschwe</sub> | 使用 Servo 渲染网页的 OpenHarmony 浏览器演示应用 | 20 | 2026-01-22 | [servo-<wbr>v0.<wbr>0.<wbr>4](https://github.com/jschwe/ServoDemo/releases/tag/servo-v0.0.4) |
| [**OpenHarmony**](https://github.com/chenghancheng/OpenHarmony)<br><sub>chenghancheng</sub> | 鸿蒙开发课 | 0 | 2025-12-17 | [1.<wbr>0.<wbr>0](https://github.com/chenghancheng/OpenHarmony/releases/tag/1.0.0) |
| [**guess-a-music-openharmony**](https://github.com/gongthyssen-crypto/guess-a-music-openharmony)<br><sub>gongthyssen-crypto</sub> | 用 ArkTS 编写的猜歌游戏演示，修改根目录 build-<wbr>profile.<wbr>json5 即可在 OpenHarmo… | 1 | 2025-12-16 | [ori](https://github.com/gongthyssen-crypto/guess-a-music-openharmony/releases/tag/ori) |
| [**harmonyTarget**](https://github.com/mistrainn/harmonyTarget)<br><sub>mistrainn</sub> | 鸿蒙客户端测试靶场 | 32 | 2025-12-04 | [v1.<wbr>1](https://github.com/mistrainn/harmonyTarget/releases/tag/v1.1) |
| [**OpenHarmonyScreenCaptureSample**](https://github.com/zhaozihanzzh/OpenHarmonyScreenCaptureSample)<br><sub>zhaozihanzzh</sub> | OpenHarmony 官方 repo 中的录屏工具 Sample Demo，可以录制屏幕（应该需要 OH5.<wbr>0+） | 0 | 2025-08-31 | [2025-<wbr>07](https://github.com/zhaozihanzzh/OpenHarmonyScreenCaptureSample/releases/tag/2025-07) |
| [**Harmonix**](https://github.com/harmoninux/Harmonix)<br><sub>harmoninux</sub> | 在鸿蒙电脑上运行 Linux ELF 程序的终端 | 120 | 2025-08-30 | [v0.<wbr>0.<wbr>11](https://github.com/harmoninux/Harmonix/releases/tag/v0.0.11) |
| [**Symbolu_NEXT**](https://github.com/awaLiny2333/Symbolu_NEXT)<br><sub>awaLiny2333</sub> | 以混乱方式展示所有 HarmonyOS 符号的趣味应用 | 7 | 2025-08-03 | [v0.<wbr>0.<wbr>1](https://github.com/awaLiny2333/Symbolu_NEXT/releases/tag/v0.0.1) |
| [**DarcyHarmonyNext**](https://github.com/darcycui/DarcyHarmonyNext)<br><sub>darcycui</sub> | 鸿蒙Next ArkUI实现的App。  集成企业微信自定义状态管理框架DataList。 | 6 | 2025-07-31 | [V1.<wbr>0.<wbr>3](https://github.com/darcycui/DarcyHarmonyNext/releases/tag/V1.0.3) |
| [**ohos_electron_hap**](https://github.com/ohosvscode/ohos_electron_hap)<br><sub>ohosvscode</sub> | 📱 一个基于 HarmonyOS 平台的 Electron 应用程序包（HAP）项目模板，提供完整的工具链和示例代… | 56 | 2025-07-17 | [v1.<wbr>0.<wbr>0](https://github.com/ohosvscode/ohos_electron_hap/releases/tag/v1.0.0) |
| [**harmony-next-pipeline**](https://github.com/ohosvscode/harmony-next-pipeline)<br><sub>ohosvscode</sub> | 🤖 harmony-<wbr>next-<wbr>pipeline 是一个用于自动化构建、测试和部署 HarmonyOS 应用程序的 … | 15 | 2025-01-24 | [v1.<wbr>0.<wbr>1](https://github.com/ohosvscode/harmony-next-pipeline/releases/tag/v1.0.1) |
| [**llama.cpp-server-ohos**](https://github.com/Aloereed/llama.cpp-server-ohos)<br><sub>Aloereed</sub> | OpenHarmony 平台 llama.<wbr>cpp 服务端 | 13 | 2025-01-15 | [1.<wbr>0](https://github.com/Aloereed/llama.cpp-server-ohos/releases/tag/1.0) |
| [**SmoothCard_NEXT**](https://github.com/awaLiny2333/SmoothCard_NEXT)<br><sub>awaLiny2333</sub> | HarmonyOS NEXT 平台翻卡动画演示 | 4 | 2024-08-14 | [v1.<wbr>0.<wbr>0](https://github.com/awaLiny2333/SmoothCard_NEXT/releases/tag/v1.0.0) |
| [**harmonyos-github-action-example**](https://github.com/harmonyos-dev/harmonyos-github-action-example)<br><sub>harmonyos-dev</sub> | HarmonyOS GitHub Action 示例 | 7 | 2024-02-28 | [v0.<wbr>0.<wbr>1](https://github.com/harmonyos-dev/harmonyos-github-action-example/releases/tag/v0.0.1) |
| [**aigc-harmonyos-sample**](https://github.com/harmonyos-dev/aigc-harmonyos-sample)<br><sub>harmonyos-dev</sub> | AutoDev AI for HarmonyOS sample，适用于鸿蒙操作系统的 AutoDev AI 示例 | 8 | 2024-02-28 | [v0.<wbr>0.<wbr>3](https://github.com/harmonyos-dev/aigc-harmonyos-sample/releases/tag/v0.0.3) |
| [**OpenHarmony_Router**](https://github.com/hydrotho/OpenHarmony_Router)<br><sub>hydrotho</sub> | OpenHarmony 北向应用花式页面跳转 ~~~ A collection of several method… | 1 | 2022-09-06 | [v1.<wbr>0.<wbr>0](https://github.com/hydrotho/OpenHarmony_Router/releases/tag/v1.0.0) |

[↑ 返回菜单](#hap-menu)

</details>

<a id="hap-browsers" name="hap-browsers"></a>

<details open>
<summary><strong>网络浏览器</strong>（17 个项目）</summary>

| 项目 | 简介 | ⭐ Stars | 📅 更新日期 | 🏷️ 最新版本 |
|:-----|:-----|:-------:|:-----------:|:------------|
| [**liuli-browser**](https://github.com/GUIGUIJI/liuli-browser)<br><sub>GUIGUIJI</sub> | 流璃浏览器 Liuli Browser：Safari 风格 × 鸿蒙沉浸光感浏览器（HarmonyOS ArkTS… | 1 | 2027-01-01 | [v1.<wbr>1.<wbr>1](https://github.com/GUIGUIJI/liuli-browser/releases/tag/v1.1.1) |
| [**via-on-HarmonyOS**](https://github.com/morozov130300/via-on-HarmonyOS)<br><sub>morozov130300</sub> | 对via进行完整鸿蒙移植。 | 20 | 2027-01-01 | [v7.<wbr>7.<wbr>0-<wbr>nightly-<wbr>build](https://github.com/morozov130300/via-on-HarmonyOS/releases/tag/v7.7.0-nightly-build) |
| [**fenwing**](https://github.com/qiorz/fenwing)<br><sub>qiorz</sub> | Fenwing：基于 Gecko 内核的 HarmonyOS/<wbr>OpenHarmony arm64 浏览器，ArkT… | 0 | 2026-12-31 | [v2.<wbr>0.<wbr>0](https://github.com/qiorz/fenwing/releases/tag/v2.0.0) |
| [**chromium-desktop-ohos**](https://github.com/nimmi114514/chromium-desktop-ohos)<br><sub>nimmi114514</sub> | 鸿蒙系统chromium移植产物 | 59 | 2026-12-30 | [v1.<wbr>1.<wbr>4](https://github.com/nimmi114514/chromium-desktop-ohos/releases/tag/v1.1.4) |
| [**aira-browser**](https://github.com/mason173/aira-browser)<br><sub>mason173</sub> | Aira Browser · 鸿蒙原生浏览器 | 272 | 2026-12-30 | [v4.<wbr>9.<wbr>30](https://github.com/mason173/aira-browser/releases/tag/v4.9.30) |
| [**firefox-ohos**](https://github.com/algoideas/firefox-ohos)<br><sub>algoideas</sub> | 面向 OpenHarmony 和 HarmonyOS 的 Firefox 浏览器移植版 | 3 | 2026-12-30 | [v0.<wbr>0.<wbr>2](https://github.com/algoideas/firefox-ohos/releases/tag/v0.0.2) |
| [**orbira-browser**](https://github.com/ShixmSimon/orbira-browser)<br><sub>ShixmSimon</sub> | Orbira 浏览器，一款鸿蒙浏览器，Chromium内核，开放扩展插件（基于 https:/<wbr>/<wbr>github.<wbr>co… | 14 | 2026-12-29 | [v1.<wbr>3.<wbr>6](https://github.com/ShixmSimon/orbira-browser/releases/tag/v1.3.6) |
| [**OniroBrowser**](https://github.com/frankplus/OniroBrowser)<br><sub>frankplus</sub> | 面向 OpenHarmony（Oniro）平台的浏览器 | 2 | 2026-12-21 | [v1.<wbr>2.<wbr>0](https://github.com/frankplus/OniroBrowser/releases/tag/v1.2.0) |
| [**Qinghong**](https://github.com/XHXYT/Qinghong)<br><sub>XHXYT</sub> | 一款为 HarmonyOS 打造的轻快好用浏览器 | 10 | 2026-12-15 | [v1.<wbr>0.<wbr>4](https://github.com/XHXYT/Qinghong/releases/tag/v1.0.4) |
| [**ZormeBrowser-OpenHarmony**](https://github.com/lmxdg/ZormeBrowser-OpenHarmony)<br><sub>lmxdg</sub> | OpenHarmony版本的ZormeBrowser浏览器 | 4 | 2026-11-18 | [v1.<wbr>1.<wbr>5](https://github.com/lmxdg/ZormeBrowser-OpenHarmony/releases/tag/v1.1.5) |
| [**servo-ohos-browser**](https://github.com/KevinLu-ohos/servo-ohos-browser)<br><sub>KevinLu-ohos</sub> | 基于 Servo 的鸿蒙浏览器（仓库未提供简介） | 1 | 2026-10-27 | [v0.<wbr>10.<wbr>72](https://github.com/KevinLu-ohos/servo-ohos-browser/releases/tag/v0.10.72) |
| [**LinysBrowser_NEXT**](https://github.com/awaLiny2333/LinysBrowser_NEXT)<br><sub>awaLiny2333</sub> | 一款简洁的 HarmonyOS NEXT 浏览器 | 296 | 2026-10-21 | [v2.<wbr>1.<wbr>1-<wbr>beta](https://github.com/awaLiny2333/LinysBrowser_NEXT/releases/tag/v2.1.1-beta) |
| [**AnyPWA**](https://github.com/ShwStone/AnyPWA)<br><sub>ShwStone</sub> | 鸿蒙 PC／二合一设备原生 Web 应用与 PWA 管理器 | 4 | 2026-08-28 | [v1.<wbr>2.<wbr>0](https://github.com/ShwStone/AnyPWA/releases/tag/v1.2.0) |
| [**nas_nav_hormony**](https://github.com/duckeaty/nas_nav_hormony)<br><sub>duckeaty</sub> | 鸿蒙网页封装，把网页当独立应用使用。 | 8 | 2026-01-08 | [1.<wbr>0.<wbr>6](https://github.com/duckeaty/nas_nav_hormony/releases/tag/1.0.6) |
| [**WebApp-ohos**](https://github.com/littlestone0806/WebApp-ohos)<br><sub>littlestone0806</sub> | Web 应用封装容器鸿蒙版（仓库未提供简介） | 17 | 2025-07-14 | [V1.<wbr>0](https://github.com/littlestone0806/WebApp-ohos/releases/tag/V1.0) |
| [**HarmonyOS_Next_Webapp**](https://github.com/Aloereed/HarmonyOS_Next_Webapp)<br><sub>Aloereed</sub> | HarmonyOS NEXT 网页封装（WebView）应用 | 19 | 2024-12-30 | [chatbox](https://github.com/Aloereed/HarmonyOS_Next_Webapp/releases/tag/chatbox) |
| [**Webapp**](https://github.com/shanyan-wcx/Webapp)<br><sub>shanyan-wcx</sub> | 鸿蒙next的Webapp | 14 | 2024-10-13 | [v1.<wbr>0.<wbr>0](https://github.com/shanyan-wcx/Webapp/releases/tag/v1.0.0) |

[↑ 返回菜单](#hap-menu)

</details>

<a id="hap-social" name="hap-social"></a>

<details open>
<summary><strong>社交网络</strong>（40 个项目）</summary>

| 项目 | 简介 | ⭐ Stars | 📅 更新日期 | 🏷️ 最新版本 |
|:-----|:-----|:-------:|:-----------:|:------------|
| [**Hupu_Luna**](https://github.com/FluxMind-O/Hupu_Luna)<br><sub>FluxMind-O</sub> | 纯净轻快的 HarmonyOS  第三方虎扑客户端 | 13 | 2027-01-01 | [v0.<wbr>14.<wbr>0](https://github.com/FluxMind-O/Hupu_Luna/releases/tag/v0.14.0) |
| [**hmos-qwitter**](https://github.com/llnode/hmos-qwitter)<br><sub>llnode</sub> | Qwitter — 云上鸿蒙原生 X 客户端，支持本地直连与私人 VPS 中继双引擎、XChat 加密私信与表情互… | 41 | 2026-12-31 | [v1.<wbr>0.<wbr>120](https://github.com/llnode/hmos-qwitter/releases/tag/v1.0.120) |
| [**hyoushe**](https://github.com/MrCashmere/hyoushe)<br><sub>MrCashmere</sub> | 米游社第三方HarmonyOS移植 | 21 | 2026-12-31 | [v3.<wbr>0.<wbr>5](https://github.com/MrCashmere/hyoushe/releases/tag/v3.0.5) |
| [**mute**](https://github.com/azhuge233/mute)<br><sub>azhuge233</sub> | 支持按关键词和作者过滤的微博鸿蒙客户端 | 2 | 2026-12-30 | [1.<wbr>10.<wbr>0](https://github.com/azhuge233/mute/releases/tag/1.10.0) |
| [**lnga_harmony**](https://github.com/apap6628114/lnga_harmony)<br><sub>apap6628114</sub> | Harmony鸿蒙原生开源NGA | 36 | 2026-12-30 | [1.<wbr>3.<wbr>4](https://github.com/apap6628114/lnga_harmony/releases/tag/1.3.4) |
| [**TiebaArk**](https://github.com/Gmuyaa/TiebaArk)<br><sub>Gmuyaa</sub> | TiebaArk（贴吧Ark）— HarmonyOS 第三方贴吧客户端 | 23 | 2026-12-30 | [v1.<wbr>3.<wbr>3](https://github.com/Gmuyaa/TiebaArk/releases/tag/v1.3.3) |
| [**qilo-hap**](https://github.com/llnode/qilo-hap)<br><sub>llnode</sub> | Qilo 鸿蒙原生版（官方未签名 HAP 发布仓库）：面向手机、平板、2in1 PC 与车机的多协议即时通讯客户端 | 3 | 2026-12-29 | [v2.<wbr>1.<wbr>19](https://github.com/llnode/qilo-hap/releases/tag/v2.1.19) |
| [**OopzHM**](https://github.com/real-LEONEAST/OopzHM)<br><sub>real-LEONEAST</sub> | LEONEAST 开发的第三方 Oopz 鸿蒙原生客户端，面向手机、平板和鸿蒙电脑，支持域与频道浏览、文字聊天和实… | 2 | 2026-12-29 | [v0.<wbr>7.<wbr>2](https://github.com/real-LEONEAST/OopzHM/releases/tag/v0.7.2) |
| [**VHome-release**](https://github.com/muleos/VHome-release)<br><sub>muleos</sub> | VHome (com.<wbr>hmos.<wbr>VHome) 发布包仓库 — HarmonyOS .<wbr>hap releases | 1 | 2026-12-28 | [v3.<wbr>4.<wbr>68](https://github.com/muleos/VHome-release/releases/tag/v3.4.68) |
| [**zhihu-plus-plus-HMOS**](https://github.com/zhuoyi233/zhihu-plus-plus-HMOS)<br><sub>zhuoyi233</sub> | Zhihu++ For HarmonyOS \| 知乎++鸿蒙原生版 | 84 | 2026-12-28 | [HMOSv0.<wbr>6.<wbr>3](https://github.com/zhuoyi233/zhihu-plus-plus-HMOS/releases/tag/HMOSv0.6.3) |
| [**Petrel**](https://github.com/miramira8295/Petrel)<br><sub>miramira8295</sub> | Petrelgram：基于 TDLib 的鸿蒙 Telegram 非官方客户端，支持多账号、通话与 Stories | 327 | 2026-12-28 | [v1.<wbr>7.<wbr>4](https://github.com/miramira8295/Petrel/releases/tag/v1.7.4) |
| [**QSStore**](https://github.com/thx853068675-dev/QSStore)<br><sub>thx853068675-dev</sub> | 一款面向 HarmonyOS NEXT 生态的开源应用商店，集开源应用发现、签名安装与社区交流于一体。 | 163 | 2026-12-28 | [v0.<wbr>5.<wbr>5](https://github.com/thx853068675-dev/QSStore/releases/tag/v0.5.5) |
| [**openboard**](https://github.com/openboard-chat/openboard)<br><sub>openboard-chat</sub> | 自托管即时通信 · Self-<wbr>hosted IM running on Cloudflare's free tie… | 109 | 2026-12-27 | [v10.<wbr>4.<wbr>2](https://github.com/openboard-chat/openboard/releases/tag/v10.4.2) |
| [**SSEMarket-X**](https://github.com/SysuMirror/SSEMarket-X)<br><sub>SysuMirror</sub> | 基于 Flutter 构建的集市多端应用，支持 Android /<wbr> iOS /<wbr> HarmonyOS /<wbr> Windo… | 4 | 2026-12-27 | [v0.<wbr>7.<wbr>3-<wbr>beta](https://github.com/SysuMirror/SSEMarket-X/releases/tag/v0.7.3-beta) |
| [**hipda-oh**](https://github.com/sis5595/hipda-oh)<br><sub>sis5595</sub> | HiPDA·OH：体验与 HiPDA·NG 对齐的原生鸿蒙 4D4Y 非官方客户端。 | 4 | 2026-12-26 | [v1.<wbr>0.<wbr>0-<wbr>beta.<wbr>7](https://github.com/sis5595/hipda-oh/releases/tag/v1.0.0-beta.7) |
| [**S1-Orange**](https://github.com/wly5556/S1-Orange)<br><sub>wly5556</sub> | 开源Stage1st论坛客户端，适用鸿蒙平台 | 51 | 2026-12-26 | [v1.<wbr>5.<wbr>9](https://github.com/wly5556/S1-Orange/releases/tag/v1.5.9) |
| [**TiebaPura**](https://github.com/a307608689-afk/TiebaPura)<br><sub>a307608689-afk</sub> | HarmonyOS 7 /<wbr> API 26 原生 ArkTS /<wbr> ArkUI 实现的第三方百度贴吧客户端原型（非官方… | 36 | 2026-12-18 | [v2.<wbr>0.<wbr>4](https://github.com/a307608689-afk/TiebaPura/releases/tag/v2.0.4) |
| [**harlgram**](https://github.com/GaryChangCN/harlgram)<br><sub>GaryChangCN</sub> | 鸿蒙 HarmonyOS NEXT 原生 Telegram 第三方客户端，基于 ArkUI + TDLib，开源，… | 16 | 2026-12-16 | [v1.<wbr>0.<wbr>0-<wbr>preview.<wbr>1](https://github.com/GaryChangCN/harlgram/releases/tag/v1.0.0-preview.1) |
| [**LinMinHaoChat**](https://github.com/93857536-pixel/LinMinHaoChat)<br><sub>93857536-pixel</sub> | 端到端加密聊天(E2EE):免注册临时聊天 /<wbr> 邀请群聊(6位码门禁) /<wbr> 永久账号(已读回执·加密附件·在线状态… | 1 | 2026-12-12 | [v1.<wbr>1-<wbr>unsigned-<wbr>ios43](https://github.com/93857536-pixel/LinMinHaoChat/releases/tag/v1.1-unsigned-ios43) |
| [**mtbbs_app_ohos**](https://github.com/qcxs/mtbbs_app_ohos)<br><sub>qcxs</sub> | MT论坛app（qcxs/<wbr>mtbbs_<wbr>app）鸿蒙独立仓库 | 0 | 2026-12-12 | [v1.<wbr>1.<wbr>1](https://github.com/qcxs/mtbbs_app_ohos/releases/tag/v1.1.1) |
| [**Pinmony**](https://github.com/Torotar/Pinmony)<br><sub>Torotar</sub> | Pinmony——鸿蒙 ArkTS 灵感收集应用 | 11 | 2026-12-07 | [v3.<wbr>3.<wbr>0](https://github.com/Torotar/Pinmony/releases/tag/v3.3.0) |
| [**HarmonyX**](https://github.com/haohaoai0/HarmonyX)<br><sub>haohaoai0</sub> | Harmony X 鸿蒙版：应用下载、更新说明与文档 | 89 | 2026-11-30 | [v4.<wbr>2.<wbr>8](https://github.com/haohaoai0/HarmonyX/releases/tag/v4.2.8) |
| [**Xora**](https://github.com/zggnice/Xora)<br><sub>zggnice</sub> | 鸿蒙原生 X 客户端——Harmony X+ | 4 | 2026-11-30 | [v1.<wbr>0.<wbr>0](https://github.com/zggnice/Xora/releases/tag/v1.0.0) |
| [**harmony-tdgram**](https://github.com/game-loader/harmony-tdgram)<br><sub>game-loader</sub> | 原生鸿蒙 Telegram 客户端：ArkTS／ArkUI 界面 + 通过 NAPI 调用 TDLib（C++） | 4 | 2026-11-10 | [v0.<wbr>2.<wbr>0](https://github.com/game-loader/harmony-tdgram/releases/tag/v0.2.0) |
| [**Instamony**](https://github.com/ShiYi070415/Instamony)<br><sub>ShiYi070415</sub> | 面向 HarmonyOS 的原生 ins 客户端 | 57 | 2026-11-05 | [v2.<wbr>0.<wbr>0](https://github.com/ShiYi070415/Instamony/releases/tag/v2.0.0) |
| [**Next2V**](https://github.com/honjow/Next2V)<br><sub>honjow</sub> | Next2V 是一个面向 HarmonyOS 的原生 V2EX 第三方客户端。  项目目标是提供更贴近系统体验的 … | 31 | 2026-11-04 | [v1.<wbr>0.<wbr>14](https://github.com/honjow/Next2V/releases/tag/v1.0.14) |
| [**linuxdo-harmony**](https://github.com/xyuuii/linuxdo-harmony)<br><sub>xyuuii</sub> | HarmonyOS NEXT／HarmonyOS 7 原生 LINUX DO 客户端，受 xuemk/<wbr>linuxd… | 9 | 2026-10-30 | [v0.<wbr>4.<wbr>1](https://github.com/xyuuii/linuxdo-harmony/releases/tag/v0.4.1) |
| [**tieba-lite-harmony**](https://github.com/137458/tieba-lite-harmony)<br><sub>137458</sub> | 贴吧lite · HarmonyOS NEXT 移植版 | 67 | 2026-10-22 | [v1.<wbr>4.<wbr>0](https://github.com/137458/tieba-lite-harmony/releases/tag/v1.4.0) |
| [**X-HarmonyOS**](https://github.com/Starchaser-Cyber/X-HarmonyOS)<br><sub>Starchaser-Cyber</sub> | HarmonyOS NEXT 版 X（Twitter）客户端——ArkWeb 封装，使用 Chrome UA，支持… | 8 | 2026-10-17 | [v1.<wbr>1.<wbr>0](https://github.com/Starchaser-Cyber/X-HarmonyOS/releases/tag/v1.1.0) |
| [**c001apk-ohos-releases**](https://github.com/muleos/c001apk-ohos-releases)<br><sub>muleos</sub> | c001apk 鸿蒙客户端安装包发布（Release）— 源码仓库私有 | 10 | 2026-09-30 | [v1.<wbr>3.<wbr>6](https://github.com/muleos/c001apk-ohos-releases/releases/tag/v1.3.6) |
| [**watch-client**](https://github.com/qbw101/watch-client)<br><sub>qbw101</sub> | 华为 WATCH 5 抖音私信客户端 · HarmonyOS ArkTS 穿戴应用，圆屏适配 /<wbr> 旋转表冠 /<wbr> 智… | 1 | 2026-09-24 | [1.<wbr>0.<wbr>0.<wbr>0](https://github.com/qbw101/watch-client/releases/tag/1.0.0.0) |
| [**OpenTwit-Web**](https://github.com/Abhi-Flex1/OpenTwit-Web)<br><sub>Abhi-Flex1</sub> | Twitter／X 网页在鸿蒙上的适配版 | 7 | 2026-09-22 | [v1.<wbr>1.<wbr>0](https://github.com/Abhi-Flex1/OpenTwit-Web/releases/tag/v1.1.0) |
| [**WeiboPura**](https://github.com/haohaoai0/WeiboPura)<br><sub>haohaoai0</sub> | HarmonyOS 7 /<wbr> API 26 原生 ArkTS /<wbr> ArkUI 实现的第三方百度贴吧客户端原型（非官方… | 49 | 2026-09-18 | [v1.<wbr>0.<wbr>0-<wbr>weibopura](https://github.com/haohaoai0/WeiboPura/releases/tag/v1.0.0-weibopura) |
| [**v2ex-harmonyos**](https://github.com/qinlinglong/v2ex-harmonyos)<br><sub>qinlinglong</sub> | V2Halo 是 V2EX 的 HarmonyOS 原生客户端 | 3 | 2026-09-11 | [v1.<wbr>0.<wbr>1](https://github.com/qinlinglong/v2ex-harmonyos/releases/tag/v1.0.1) |
| [**Wpixelgram-for-HarmonyOS**](https://github.com/1055235342/Wpixelgram-for-HarmonyOS)<br><sub>1055235342</sub> | Wpixelgram 鸿蒙版（仓库未提供简介） | 34 | 2026-07-03 | [v0.<wbr>1.<wbr>0](https://github.com/1055235342/Wpixelgram-for-HarmonyOS/releases/tag/v0.1.0) |
| [**OHgram**](https://github.com/HanversionOvO/OHgram)<br><sub>HanversionOvO</sub> | 面向 HarmonyOS 2in1／平板设备的 Telegram 第三方客户端 | 43 | 2026-06-17 | [v1.<wbr>0.<wbr>0](https://github.com/HanversionOvO/OHgram/releases/tag/v1.0.0) |
| [**HMTG**](https://github.com/YuanChu-Tec/HMTG)<br><sub>YuanChu-Tec</sub> | 鸿蒙版 Telegram | 57 | 2026-05-25 | [HMTG1.<wbr>0.<wbr>4](https://github.com/YuanChu-Tec/HMTG/releases/tag/HMTG1.0.4) |
| [**HMTG_Archive**](https://github.com/YuanChu-Tec/HMTG_Archive)<br><sub>YuanChu-Tec</sub> | 鸿蒙版 Telegram（归档仓库） | 49 | 2026-05-25 | [HMTG1.<wbr>0.<wbr>4](https://github.com/YuanChu-Tec/HMTG_Archive/releases/tag/HMTG1.0.4) |
| [**fishpi-harmony**](https://github.com/FishPiOffical/fishpi-harmony)<br><sub>FishPiOffical</sub> | 摸鱼派鸿蒙Next App(开发中) | 4 | 2025-10-10 | [pre-<wbr>V0.<wbr>0.<wbr>1](https://github.com/FishPiOffical/fishpi-harmony/releases/tag/pre-V0.0.1) |
| [**Web-Telegram-for-OpenHarmony**](https://github.com/XHXYT/Web-Telegram-for-OpenHarmony)<br><sub>XHXYT</sub> | 一个使用网页版电报封装的OpenHarmony平台应用，支持文件的下载与上传等功能。 | 52 | 2024-10-28 | [1.<wbr>3.<wbr>5](https://github.com/XHXYT/Web-Telegram-for-OpenHarmony/releases/tag/1.3.5) |

[↑ 返回菜单](#hap-menu)

</details>

<a id="hap-other" name="hap-other"></a>

<details open>
<summary><strong>其他</strong>（0 个项目）</summary>

| 项目 | 简介 | ⭐ Stars | 📅 更新日期 | 🏷️ 最新版本 |
|:-----|:-----|:-------:|:-----------:|:------------|

暂无项目。

[↑ 返回菜单](#hap-menu)

</details>
<!-- HAP_TABLE_END -->
