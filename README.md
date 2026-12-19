<p align="left">
  <img src="./stats_card.svg" alt="CatEacc GitHub Stats" />
</p>

<p align="left">
  <img src="https://komarev.com/ghpvc/?username=CatEacc&label=Profile%20views&color=0e75b6&style=flat-square" alt="Profile views" />
  <a href="https://t.me/yuanshenSHBot"><img src="https://img.shields.io/badge/%E5%8E%9F%E7%94%9F%E5%AE%B6%E5%AE%BD%E5%92%A8%E8%AF%A2-%40yuanshenSHBot-10b981?style=flat-square&logo=telegram&logoColor=white" alt="Support Bot" /></a>
  <a href="https://t.me/CatCryptoMaster"><img src="https://img.shields.io/badge/Telegram-%E9%A2%91%E9%81%93-26A5E4?style=flat-square&logo=telegram" alt="TG Channel" /></a>
  <a href="https://t.me/loorigroup"><img src="https://img.shields.io/badge/Telegram-%E4%BA%A4%E6%B5%81%E7%BE%A4-26A5E4?style=flat-square&logo=telegram" alt="TG Group" /></a>
  <a href="https://cateacc.github.io/"><img src="https://img.shields.io/badge/Portal-cateacc.github.io-18181b?style=flat-square" alt="Portal" /></a>
</p>

# Hi, I'm 猫e/acc (CatEacc)

> 猫e的技术 & 生活日记 · 农村人喜欢去城里玩
> 深耕底层网络与极致性能：VPS、软路由、Homelab 爱好者
> 专注纯正双 ISP 住宅 VPS 静态本地画像
> **只相信延迟与吞吐量的数据，拒绝机房风控与 IP 漂移。**

---

### 开源项目导航 / Open-Source Suite

| 项目 | 定位与核心特性 | 文档 |
| :--- | :--- | :---: |
| **[vps-xray-runbook](https://github.com/CatEacc/vps-xray-runbook)** | Xray 生产级一键脚本与底层内核调优：`setup.sh`（3x-ui v3.12 面板版）& `pure.sh`（~25MB 无面板纯 JSON + AI Agent Skill），原生支持 **VLESS Encryption 后量子零 TLS 加密（ML-KEM-768 / X25519）**、同端口多客户、住宅代理分流、48 站非 CF 优选 REALITY SNI 每日巡检、Argo 救活、WARP 解锁、自有域名 HTTPS 订阅与封 TCP 25（[5 分钟图文教程](https://github.com/CatEacc/vps-xray-runbook/blob/main/BEGINNER_GUIDE.md)） | [中文](https://github.com/CatEacc/vps-xray-runbook) / [EN](https://github.com/CatEacc/vps-xray-runbook/blob/main/README_EN.md) / [RU](https://github.com/CatEacc/vps-xray-runbook/blob/main/README_RU.md) |
| **[vps-singbox-runbook](https://github.com/CatEacc/vps-singbox-runbook)** | sing-box v1.14.8 零弃用语法无面板极简一键脚本（~20MB 内存 + AI Agent Skill）：直连节点 / 家宽落地部署、同端口多客户、住宅代理分流、REALITY / CF 优选 / Hy2 火蜥蜴混淆、Argo 救活、WARP 解锁与自有域名 HTTPS 订阅（[256M NAT 图文教程](https://github.com/CatEacc/vps-singbox-runbook/blob/main/BEGINNER_GUIDE.md)） | [中文](https://github.com/CatEacc/vps-singbox-runbook) / [EN](https://github.com/CatEacc/vps-singbox-runbook/blob/main/README_EN.md) / [RU](https://github.com/CatEacc/vps-singbox-runbook/blob/main/README_RU.md) |
| **[vps-ip-check](https://github.com/CatEacc/vps-ip-check)** | 多库客观出口体检（IPinfo / IP2Location / RDAP / DoH PTR）、6 步 Claude 深度防漏审计（`240e/2408/2409` 国内 IPv6 前缀 / 开发镜像源 / 时区比对）、中转漏流审计、多端防漏规则生成，内置 **[Docker 双容器零泄露隔离沙箱](https://github.com/CatEacc/vps-ip-check/blob/main/docker/claude-sandbox/README.md)**（内置 Xray 纯全局 + `iptables` 物理断网锁） | [中文](https://github.com/CatEacc/vps-ip-check) / [EN](https://github.com/CatEacc/vps-ip-check/blob/main/README_EN.md) |
| **[vps-clash-runbook](https://github.com/CatEacc/vps-clash-runbook)** | Mihomo / Clash Verge Rev 零泄露 Fake-IP DNS 配置、官方 `mrs` 规则集、`clash.sh` 一键生成与 `override.js` 链式家宽分流覆写 | [中文](https://github.com/CatEacc/vps-clash-runbook) / [EN](https://github.com/CatEacc/vps-clash-runbook/blob/main/README_EN.md) |
| **[vps-linux-tuning](https://github.com/CatEacc/vps-linux-tuning)** | 纯 Linux 底层内核与内存调优一键脚本：BBR + fq 自动开启、512M 防 OOM 分档缓冲、Journald 限容、默认封出站 TCP 25、独立 REALITY SNI 体检 / 禁用 BT 子脚本与一键无损回滚 | [中文](https://github.com/CatEacc/vps-linux-tuning) / [EN](https://github.com/CatEacc/vps-linux-tuning/blob/main/README_EN.md) |
| **[android-remote](https://github.com/CatEacc/android-remote)** | 零依赖开源双向 60 FPS 远控与 AI Phone-Use MCP 平台：原生 Windows `AR远控.exe`、NVENC 手机 60 FPS 控电脑（虚拟鼠标 / 三栏电脑键盘 / 双向文件互传 / 静音锁屏）、电脑 60 FPS 控安卓（原画 / 48kHz 音频 / 熄屏控）、369 KB 工业双主题 APK（应用内一键更新）、BYO 永久隧道、10 个 AI MCP 工具（[MCP 教程](https://github.com/CatEacc/android-remote/blob/main/docs/MCP_GUIDE.md)）与加密中继（[跨网教程](https://github.com/CatEacc/android-remote/blob/main/docs/VPS_RELAY_GUIDE.md)） | [中文](https://github.com/CatEacc/android-remote) |

---

### 原生双 ISP 住宅家宽（LooriHost 自营）

不想自己折腾选机房 + 搭中转 + 验家宽纯净度？提供开箱即用的纯正双 ISP 住宅静态线路：
- **可选落地**：美国 **ATT / Verizon**、台湾 **HiNet** 原生双 ISP 家宽
- **传输架构**：搭配 **DMIT CN2 GIA** 双线主备中转，晚高峰低丢包，支持小火箭 / Clash / v2rayN 一键导入，附赠四端 AI 防漏分流规则
- **适用场景**：Claude / ChatGPT / TikTok / 跨境业务防风控，**合租 / 独享按需定制，私信客服看实测与报价**
- **咨询入口**：私信客服 [**`@yuanshenSHBot`**](https://t.me/yuanshenSHBot) ｜ TG 频道 [**`@CatCryptoMaster`**](https://t.me/CatCryptoMaster) ｜ 交流群 [**`@loorigroup`**](https://t.me/loorigroup)

---

### 交流与频道 / Links

- **开源脚本门户**：[https://cateacc.github.io/](https://cateacc.github.io/) · [100 分网络防泄漏在线自检](https://cateacc.github.io/check.html)
- **每日 48 站非 CF 优选 SNI 巡检看板**：[SNI_STATUS.md](https://github.com/CatEacc/vps-xray-runbook/blob/main/SNI_STATUS.md)
- **原生家宽咨询与售后**：[https://t.me/yuanshenSHBot](https://t.me/yuanshenSHBot)
- **Telegram 频道**：[https://t.me/CatCryptoMaster](https://t.me/CatCryptoMaster)
- **Telegram 交流群**：[https://t.me/loorigroup](https://t.me/loorigroup)
