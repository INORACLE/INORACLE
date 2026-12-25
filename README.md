<div align="center">

<img src="./assets/header.png" alt="INORACLE · Co+2Fe=coffee · Minecraft mod developer · Java · server tools" width="100%">

<br>

# ☕ 你好，我是 INORACLE

**Minecraft 模组 / 服务端工具开发者 · Java · 喜欢把小事做稳**

[![GitHub](https://img.shields.io/badge/GitHub-INORACLE-181717?logo=github&logoColor=white&style=flat-square)](https://github.com/INORACLE)
[![Email](https://img.shields.io/badge/Email-qwer2721451793%40outlook.com-2F6F4E?logo=gmail&logoColor=white&style=flat-square)](mailto:qwer2721451793@outlook.com)
[![QQ](https://img.shields.io/badge/QQ-2721451793-12B7F3?logo=tencentqq&logoColor=white&style=flat-square)](https://wpa.qq.com/msgrd?v=3&uin=2721451793&site=qq&menu=yes)
[![Bilibili](https://img.shields.io/badge/Bilibili-%E6%9A%AE%E6%9A%AE%E4%BD%91%E6%9C%9D%E6%9C%9D-00A1D6?logo=bilibili&logoColor=white&style=flat-square)](https://space.bilibili.com/392813249)

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=22&pause=1200&color=D9A066&center=true&vCenter=true&width=680&lines=Minecraft+mods+for+Fabric+%26+NeoForge+%26+Forge;Yunzai-Bot+plugins+for+QQ+groups;Building+in+public+since+September+2026" alt="Minecraft mods · Yunzai plugins · building in public">

</div>

<img src="./assets/section-about.png" alt="01 关于我" width="100%">

<table>
<tr>
<td width="50%" valign="top">

**🔭 我现在在做**

- 让 Minecraft 服务端更稳：内存监控、闲置区块卸载、分阶段清理（[JustMemoryCleaner](https://github.com/INORACLE/JustMemoryCleaner)）
- 登录认证的跨加载器移植：Fabric 1.21.1、NeoForge 1.21.1、NeoForge 26.1.2（[RaLP](https://github.com/INORACLE/RaLP)）
- 把好玩的网页小游戏搬进 QQ 群（[woyiba-plugin](https://github.com/INORACLE/woyiba-plugin)、[FX-Plugin](https://github.com/INORACLE/FX-Plugin)）
- Minecraft 聊天与 QQ 群互通：维度前缀、OneBot 反向 WebSocket、账号绑定（[ChatHub-2.0](https://github.com/INORACLE/ChatHub-2.0)）

</td>
<td width="50%" valign="top">

**🌱 我在学 / 想聊**

- Kotlin、Fabric 生态、JVM 调优与 Gradle 多加载器工程
- 把大模型工具接进日常开发流程
- 适合一起折腾服务器、做有趣小项目的人，随时来信
- 趣事：ID 的来历是 `Co + 2Fe = coffee` —— 钴与铁，加两笔就是咖啡

</td>
</tr>
</table>

<div align="center">

> 我做事的方式：**先跑起来，再打磨；能测的就测，不能测的写明。**

</div>

<img src="./assets/section-focus.png" alt="02 精选项目" width="100%">

<div align="center">

**三个我最想让你先看到的东西**

<table>
<tr>
<td width="50%" valign="top"><img src="./assets/focus-justmemorycleaner.png" alt="JustMemoryCleaner" width="100%"></td>
<td width="50%" valign="top"><img src="./assets/focus-ralp.png" alt="RaLP" width="100%"></td>
</tr>
<tr>
<td colspan="2" valign="top"><img src="./assets/focus-woyiba.png" alt="woyiba-plugin · 窝一把 战舰世界猜船 Yunzai 插件" width="100%"></td>
</tr>
</table>

</div>

### 🧹 JustMemoryCleaner —— 服务端内存清理模组

> [!IMPORTANT]
> 自动清理闲置区块与失效的玩家引用，并在内存占用到达阈值时按策略回收。支持 **Fabric 1.20.1 / Fabric 1.21.1 / NeoForge 1.21.1**；已在 GitHub Releases 发布 `v1.21.1-1.0.1`，其他版本由 Actions 构建，源码分三个分支维护。

- **命令**：`/mc clean`、`/mc status`、`/mc setting ...`（`/memorycleaner` 为别名）
- **渐进式清理**：默认每批 50 个区块、间隔 5 tick，间距可调，避免一次性卡顿
- **常用配置**（`config/memorycleaner-server.json`）：阈值 `80%`、自动清理间隔 `10 分钟`、冷却 `60 秒`、单次最多 `1000` 区块；客户端阈值另有 `85%`
- **许可证**：MIT

### 🔐 RaLP —— 登录认证模组

> [!IMPORTANT]
> 玩家进服即进入旁观模式并锁定移动与全部命令，直到通过 `/register` 或 `/login` 完成认证。它是原 Forge 1.20.1 插件反编译后移植的单仓工程：**Fabric 1.21.1、NeoForge 1.21.1、NeoForge 26.1.2** 三条构建线并行，已发布 `v0.0.3` 与 `v0.0.3-nf26.1.2`。

- **命令**：`/register <密码> <确认>`、`/login <密码>`、`/changepassword`；管理员 `/unreg <玩家>`、`/ralp set max-attempts|block-time|min-length|language`、`/ralp reload`
- **安全细节**：密码只保存 SHA-256 哈希；可按失败次数封禁；界面消息支持 12 种语言
- **兼容性**：Fabric 侧走 Fabric Permissions API，有 LuckPerms 等权限提供方时开箱即用；NeoForge 26.1.2 仅服务端运行
- **许可证**：GPL-3.0（原项目版权归原作者）

### 🚢 woyiba-plugin —— 战舰世界猜船，搬进 QQ 群

> [!IMPORTANT]
> [Yunzai-Bot](https://github.com/TimeRainStarSky/Yunzai) 插件，复刻网页游戏「窝一把」的猜船玩法：内置 **854 艘战舰、26 项属性**，离线可玩；每次猜测把 12 项属性逐项比对并渲染成图片卡片。

- **玩法**：每日挑战（00:00 换题、连胜统计）、无限随机、按等级练习、多人房间（BO1 / BO3 / BO5，6 位房间码、限时回合、实时比分）
- **指令**：`#窝一把每日`、`#窝一把开始 [普通|困难]`、`#窝一把猜 大和`、`#窝一把创建房间 BO3`、`#窝一把图鉴 日本 9 战列`、`#窝一把战绩`、`#窝一把排行`
- **环境**：Node.js ≥ 18，无额外 npm 依赖；数据是本地 JSON，成绩存在插件目录；渲染失败自动退回文字
- **许可证**：MIT · 舰船数据来自 iwarship 公开数据库，与 woyiba.com 官方无关

<img src="./assets/section-stack.png" alt="03 技术栈" width="100%">

<div align="center">

<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/java/java-original.svg" alt="Java" height="34" title="Java">
&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/javascript/javascript-original.svg" alt="JavaScript" height="34" title="JavaScript">
&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/nodejs/nodejs-original.svg" alt="Node.js" height="34" title="Node.js">
&nbsp;
<img src="./assets/minecraft.svg" alt="Minecraft" height="34" title="Minecraft">
&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/kotlin/kotlin-original.svg" alt="Kotlin" height="34" title="Kotlin（学习中）">
&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/gradle/gradle-original.svg" alt="Gradle" height="34" title="Gradle">
&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/git/git-original.svg" alt="Git" height="34" title="Git">
&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/github/github-original.svg" alt="GitHub Actions" height="34" title="GitHub">
&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" alt="Python" height="34" title="Python">
&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/markdown/markdown-original.svg" alt="Markdown" height="34" title="Markdown">

</div>

<table>
<tr>
<td width="22%" valign="top"><b>🧱 Minecraft</b></td>
<td valign="top">Fabric 1.20.1 / 1.21.1 · NeoForge 21.1 / 26.1.2 · Forge 1.20.1 · 模组与端口 · 服务端优化 · 数据包 / mcfunction</td>
</tr>
<tr>
<td valign="top"><b>☕ JVM</b></td>
<td valign="top">Java 17 / 21 / 25 工具链 · 内存与 GC 调优 · 线程与并发 · Gradle 构建</td>
</tr>
<tr>
<td valign="top"><b>🤖 QQ 生态</b></td>
<td valign="top">Yunzai-Bot（TRSS / Miao）· OneBot 反向 WebSocket · QQ 官方机器人 API · Puppeteer 图片卡片 · Redis / JSON 存储</td>
</tr>
<tr>
<td valign="top"><b>🧰 其他</b></td>
<td valign="top">JavaScript（Node.js ≥ 18）· Python + Pillow 生成图像 · Git / GitHub Actions · Markdown 文档</td>
</tr>
</table>

<img src="./assets/section-projects.png" alt="04 全部公开项目" width="100%">

### 原创项目 · 全部公开仓库

<table>
<tr>
<th align="left">项目</th>
<th align="left">是什么</th>
<th align="left">技术</th>
<th align="center">版本</th>
<th align="left">协议</th>
</tr>
<tr>
<td><a href="https://github.com/INORACLE/JustMemoryCleaner"><b>JustMemoryCleaner</b></a> ★2</td>
<td>服务端 / 客户端内存清理模组：闲置区块卸载、失效玩家引用清理、阈值触发自动清理、渐进批量回收</td>
<td>Java · Fabric · NeoForge</td>
<td align="center">v1.21.1-1.0.1</td>
<td>MIT</td>
</tr>
<tr>
<td><a href="https://github.com/INORACLE/RaLP"><b>RaLP</b></a></td>
<td>服务器注册 / 登录认证模组：旁观锁定、未认证禁言禁行、密码哈希、失败封禁、12 种语言</td>
<td>Java · Fabric · NeoForge</td>
<td align="center">v0.0.3 / nf26.1.2</td>
<td>GPL-3.0</td>
</tr>
<tr>
<td><a href="https://github.com/INORACLE/woyiba-plugin"><b>woyiba-plugin</b></a></td>
<td>Yunzai 插件「窝一把 · 战舰世界猜船」：854 艘舰船、每日挑战、练习、多人房间、图鉴、战绩排行、图片卡片</td>
<td>JavaScript · Node.js · Puppeteer</td>
<td align="center">v1.0.0</td>
<td>MIT</td>
</tr>
<tr>
<td><a href="https://github.com/INORACLE/ChatHub-2.0"><b>ChatHub-2.0</b></a> ★1</td>
<td>Forge 1.20.1 单服聊天增强：昵称前显示维度、游戏 ↔ QQ 群互转、在线查询、账号绑定</td>
<td>Java · Forge</td>
<td align="center">源码</td>
<td>GPL-3.0</td>
</tr>
<tr>
<td><a href="https://github.com/INORACLE/FX-Plugin"><b>FX-Plugin</b></a></td>
<td>Yunzai 外汇模拟交易游戏「FX 简单!」：$10,000 起始资金、1–100× 杠杆、7 个货币对、4 场历史战役、ASCII 走势图</td>
<td>JavaScript · HTML</td>
<td align="center">v1.0.0</td>
<td>MIT</td>
</tr>
<tr>
<td><a href="https://github.com/INORACLE/Tab-List"><b>Tab-List</b></a></td>
<td>可自定义的玩家列表页眉 / 页脚：颜色代码、自动换行与 #TPS #MSPT #PLAYERCOUNT #PING 变量（Fabric 1.21.1 的 TPS / MSPT 需要安装 Spark；NeoForge 26.1.2 读取服务端自身 tick 计时）</td>
<td>Java · Fabric · NeoForge</td>
<td align="center">v1.0.2 / v1.0.3</td>
<td>MIT</td>
</tr>
<tr>
<td><a href="https://github.com/INORACLE/FZ-Survival-modpack"><b>FZ-Survival-modpack</b></a></td>
<td>把 FZ Survival 生存数据包完整封装为 Forge 1.20.1 模组：计分板、方块交互器、自动安装</td>
<td>mcfunction · Java · Forge</td>
<td align="center">v3.1.15</td>
<td>GPL-3.0</td>
</tr>
<tr>
<td><a href="https://github.com/INORACLE/essential-commands-forge"><b>essential-commands-forge</b></a></td>
<td>Essential Commands 的 Forge 1.20.1 移植：传送、家、地标、昵称、飞行与基础管理命令，逐命令权限可配</td>
<td>Java · Forge</td>
<td align="center">v0.35.3</td>
<td>MIT</td>
</tr>
<tr>
<td><a href="https://github.com/INORACLE"><b>INORACLE</b></a></td>
<td>你正在看的这个主页：头图、分区横幅、数据卡片全部由仓库内 Python 脚本生成</td>
<td>Python · Pillow</td>
<td align="center">—</td>
<td>—</td>
</tr>
</table>

### Fork 与致谢

下面这些仓库是上游项目的 Fork 或移植，**版权与署名归原作者所有**：

<table>
<tr>
<th align="left">仓库</th>
<th align="left">上游 / 来源</th>
<th align="left">说明</th>
</tr>
<tr>
<td><a href="https://github.com/INORACLE/LiteLoaderQQNT-Grab-RedBag">LiteLoaderQQNT-Grab-RedBag</a></td>
<td><a href="https://github.com/WJZ-P/LiteLoaderQQNT-Grab-RedBag">WJZ-P</a></td>
<td>Fork（EPL-2.0）</td>
</tr>
<tr>
<td><a href="https://github.com/INORACLE/essential-commands-forge">essential-commands-forge</a></td>
<td><a href="https://github.com/John-Paul-R/Essential-Commands">John-Paul-R/Essential-Commands</a></td>
<td>非官方 Forge 1.20.1 移植（MIT）</td>
</tr>
<tr>
<td><a href="https://github.com/INORACLE/FZ-Survival-modpack">FZ-Survival-modpack</a></td>
<td>「FZ Survival 数据包」v3.1.14</td>
<td>数据包 100% 保留，移植为 Forge 模组（GPL-3.0）</td>
</tr>
<tr>
<td><a href="https://github.com/INORACLE/ChatHub-2.0">ChatHub-2.0</a></td>
<td>原 ChatHub 代理端聊天同步插件</td>
<td>移植为单服 Forge 版，并保留 QQ 互通（GPL-3.0）</td>
</tr>
<tr>
<td><a href="https://github.com/INORACLE/RaLP">RaLP</a></td>
<td>原 RaLP-Forge-1.20-0.0.1 插件</td>
<td>反编译后移植到新加载器（GPL-3.0）</td>
</tr>
<tr>
<td><a href="https://github.com/INORACLE/Tab-List">Tab-List</a></td>
<td>原 NeoForge 版 TabList</td>
<td>扩展到 Fabric 1.21.1 与 NeoForge 26.1.2（MIT）</td>
</tr>
</table>

<img src="./assets/section-stats.png" alt="05 GitHub 数据" width="100%">

<div align="center">

<img src="./assets/stats-overview.png" alt="INORACLE 的 GitHub 数据：70 次贡献、56 次提交、16 个活跃日、3 颗星" width="100%">

<br>

<img src="./assets/stats-languages.png" alt="语言占比：Java 63.2%、mcfunction 21.2%、JavaScript 14.1%、HTML 1.3%、Python 0.2%" width="100%">

<br>

<img src="./assets/stats-calendar.png" alt="2025-12-21 至 2026-12-26 的贡献日历" width="100%">

<br><br>

**数据说明**：以上三张图由 [`scripts/make_stats.py`](scripts/make_stats.py) 直接读取 GitHub GraphQL API 实时绘制（统计时点 2026-12-26），不依赖第三方卡片服务。贡献数含私有仓库提交；语言占比按 8 个原创公开仓库的代码字节数计算（不含主页仓库）。

</div>

<table>
<tr>
<td align="center" width="25%"><b>70</b><br><sub>总贡献</sub></td>
<td align="center" width="25%"><b>56</b><br><sub>提交</sub></td>
<td align="center" width="25%"><b>16</b><br><sub>活跃日</sub></td>
<td align="center" width="25%"><b>8</b><br><sub>原创公开项目</sub></td>
</tr>
</table>

<img src="./assets/section-contact.png" alt="06 联系我" width="100%">

<div align="center">

合作、问题反馈，或者只是想聊聊 Minecraft 服务器与 QQ 机器人，都欢迎来信。

[![Email](https://img.shields.io/badge/Email-qwer2721451793%40outlook.com-C57C3F?logo=gmail&logoColor=white&style=for-the-badge)](mailto:qwer2721451793@outlook.com)
[![QQ](https://img.shields.io/badge/QQ-2721451793-12B7F3?logo=tencentqq&logoColor=white&style=for-the-badge)](https://wpa.qq.com/msgrd?v=3&uin=2721451793&site=qq&menu=yes)
[![Bilibili](https://img.shields.io/badge/Bilibili-%E6%9A%AE%E6%9A%AE%E4%BD%91%E6%9C%9D%E6%9C%9D-00A1D6?logo=bilibili&logoColor=white&style=for-the-badge)](https://space.bilibili.com/392813249)

<br>

**Co + 2Fe = coffee** ☕

<sub>头图、分区横幅、项目焦点图与数据卡片均由本仓库 <code>scripts/</code> 下的 Python 脚本生成 · 最后更新 2026-12-26</sub>

</div>
