# 海外高性价比 VPS 选机与回国优化线路指南（2027）

**简体中文** | [English (`README.en.md`)](./README.en.md) | [每日实时有货榜单 (`LIVE-STOCK.md`)](./LIVE-STOCK.md) | [3 分钟免费接入推送 & 徽章](./guides/embed-and-webhook-guide.md)

[![VPS Radar Providers](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fvps.roveyy.com%2Fapi%2Fproviders&query=%24.total&label=VPS%20Providers&suffix=%20monitored&color=10b981)](https://vps.roveyy.com)
[![VPS Radar In-Stock Plans](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fvps.roveyy.com%2Fapi%2Fplans%3Fin_stock%3Dtrue%26limit%3D1&query=%24.total&label=In-Stock%20VPS&suffix=%20available&color=22c55e)](https://vps.roveyy.com)
[![Telegram @vps_leida](https://img.shields.io/badge/Telegram-@vps__leida-26A5E4?logo=telegram&logoColor=white)](https://t.me/vps_leida)
[![RSS Restock Feed](https://img.shields.io/badge/RSS-Restock%20Feed-f97316?logo=rss&logoColor=white)](https://vps.roveyy.com/rss.xml)

一份面向中国大陆网络环境的海外 VPS 选机速查手册：帮你 3 分钟搞懂 **CN2 GIA / AS9929 / CMIN2 / AS4837** 的区别，附 **26 家热门商家实时库存雷达、最新优惠码与开源测速/RSS 补货推送脚本**。

<!-- LIVE_STATS_START -->
> 📊 **实时库存快照**（自动同步于 `2027-01-01 00:38 UTC`）：当前实时监控 **26** 家商家、**1,561** 款套餐，其中 **646** 款在售（最低折算 **$1.07/月**；CN2 GIA 在售 **32** 款 / AS9929 **43** 款 / CMIN2 **10** 款 / 双 ISP 住宅 **183** 款）
> 👉 查看今日完整在售排行与线路分类清单：[**LIVE-STOCK.md（每日 UTC 00:00 自动更新）**](./LIVE-STOCK.md)
<!-- LIVE_STATS_END -->

> 🔔 **实时库存、专题指南与秒级补货工具**  
> - **在线雷达看板**：[https://vps.roveyy.com](https://vps.roveyy.com)（实时监控 26 家商家上千款套餐，支持按地区 / 线路 / 预算筛选、折算月价与横向对比）  
> - **四大免费独立工具（免登录）**：[IP 实验室 V3（纯净度 / 10 大黑名单 / BGP）](https://vps.roveyy.com/tools/ip-check) · [全球在线 Ping & MTR 路由追踪](https://vps.roveyy.com/tools/ping) · [VPS 剩余价值计算器（10 币种导图）](https://vps.roveyy.com/tools/calculator) · [一键验机脚本与 Looking Glass 汇总](https://vps.roveyy.com/tools/scripts)  
> - **全站精选专题与教程**：[监控工具横向对比指南](https://vps.roveyy.com/guides/vps-restock-monitors) · [2027 元旦跨年特惠专场](https://vps.roveyy.com/new-year-2027) · [双语博客教程中心（24 篇）](https://vps.roveyy.com/blog) · [VPS 黑话避坑词典](https://vps.roveyy.com/glossary) · [商家对比总汇](https://vps.roveyy.com/vs)  
> - **热门单商家实测与补货专题**：[DMIT 补货指南](./guides/dmit-restock-guide.md) · [搬瓦工限量版指南](./guides/bandwagonhost-restock-guide.md) · [RackNerd 低价年付指南](./guides/racknerd-vps-guide.md) · [ZgoVPS 选机指南](./guides/zgovps-vps-guide.md) · [丽萨主机双 ISP 指南](./guides/lisahost-vps-guide.md)  
> - **每日自动更新榜单**：[`LIVE-STOCK.md`](./LIVE-STOCK.md)（每天 UTC 00:00 由 GitHub Actions 自动同步实时有货排行与线路分类）  
> - **Telegram 性价比补货频道**：[@vps_leida](https://t.me/vps_leida)（仅播报月付 `$30` 以内高性价比补货，防刷屏）  
> - **Telegram 自定义私信提醒 Bot**：[@vps_roveyy_bot](https://t.me/vps_roveyy_bot)（按商家 / 线路 / 预算订阅，有货一对一私信）  
> - **RSS 补货订阅源**：[`https://vps.roveyy.com/rss.xml`](https://vps.roveyy.com/rss.xml)（配合本仓库 [`scripts/rss_restock_notifier.py`](./scripts/rss_restock_notifier.py) 可自建定向提醒）  
> - **站长 / 群主 3 分钟免费接入推送 & 博客徽章**：[**自助接入指南（RSS / Webhook / Shields.io 动态徽章）**](./guides/embed-and-webhook-guide.md)（支持 TG / Discord / 飞书 / 企业微信 / 钉钉 / GitHub Actions 零服务器托管）  
> - **AI / 大模型站点摘要**：[`llms.txt`](https://vps.roveyy.com/llms.txt) · [`llms-full.txt`](https://vps.roveyy.com/llms-full.txt) · [`llms-en.txt`](https://vps.roveyy.com/llms-en.txt)

---

## 一、三网回国优化线路一表看懂

| 线路名称 | 所属运营商 | 核心特点 | 最适合哪类用户 | 实时有货监控 |
| :--- | :--- | :--- | :--- | :--- |
| **CN2 GIA** | 中国电信精品网 | 晚高峰丢包率极低、延迟稳、三网体验都好 | 电信主力、建站/远程办公首选 | [CN2 GIA 实时库存](https://vps.roveyy.com/lines/cn2-gia) |
| **AS9929** | 中国联通 A 网 | 联通精品链路，人少不拥堵、性价比高于 GIA | 联通主力、兼顾电信/移动 | [AS9929 实时库存](https://vps.roveyy.com/lines/9929) |
| **CMIN2** | 中国移动精品网 | 移动国际高端回国通道，晚高峰表现稳 | 移动主力、亚太/美西优化 | [CMIN2 实时库存](https://vps.roveyy.com/lines/cmin2) |
| **AS4837** | 中国联通 169 网 | 带宽大、价格便宜，日常够用但高峰偶有波动 | 预算有限、大流量场景 | [AS4837 实时库存](https://vps.roveyy.com/lines/4837) |
| **CN2 (GT)** | 中国电信半程 CN2 | 仅部分段走 CN2，晚高峰稳定性弱于 GIA | 轻量用途、预算介于普通与 GIA 之间 | [CN2 实时库存](https://vps.roveyy.com/lines/cn2) |

👉 更详细的选机避坑、地域延迟规律与运营商匹配建议，见：[三网回国线路深度指南](./guides/cn-routes-guide.md)

---

## 二、按地区查看实时库存

- 🇺🇸 **美国 / 北美机房**（洛杉矶、圣何塞、纽约等低价与优化主力）：[美国 VPS 实时库存](https://vps.roveyy.com/regions/us)
- 🌏 **亚太机房**（香港、日本东京/大阪、新加坡等低延迟）：[亚太 VPS 实时库存](https://vps.roveyy.com/regions/apac)
- 🇪🇺 **欧洲机房**（德国法兰克福、荷兰阿姆斯特丹、英国等）：[欧洲 VPS 实时库存](https://vps.roveyy.com/regions/eu)

---

## 三、热门 VPS 商家实时库存与补货历史索引

> 下表商家均由 [VPS 雷达](https://vps.roveyy.com) 自动巡检官网公开页，点击即可查看当前在售套餐、折算月价与近 30 天补货记录；预算分层速查见 [商家预算分层速查表](./guides/providers-cheatsheet.md)。

| 商家 | 常见热门定位 | 实时库存与补货记录页 |
| :--- | :--- | :--- |
| **BandwagonHost（搬瓦工）** | 传家宝限量版、美西 CN2 GIA / 日本软银 | [查看实时库存](https://vps.roveyy.com/provider/bandwagonhost) |
| **DMIT** | 美西 / 香港 CN2 GIA、稳如老狗代表 | [查看实时库存](https://vps.roveyy.com/provider/dmit) |
| **RackNerd** | 年付 `$10~$20` 超低价美西入门机 | [查看实时库存](https://vps.roveyy.com/provider/racknerd) |
| **CloudCone** | 洛杉矶 MC 机房特价闪购、按小时计费 | [查看实时库存](https://vps.roveyy.com/provider/cloudcone) |
| **ZgoVPS** | 美西 / 日本 / 欧洲 9929 / CMIN2 / 性价比款 | [查看实时库存](https://vps.roveyy.com/provider/zgovps) |
| **LisaHost（丽萨主机）** | 美西/香港/日本/台湾/英国双 ISP 住宅 IP | [查看实时库存](https://vps.roveyy.com/provider/lisahost) |
| **GreenCloudVPS（绿云）** | 日本/新加坡/欧美多机房、大硬盘与促销款 | [查看实时库存](https://vps.roveyy.com/provider/greencloudvps) |
| **DediRock** | 美西 LA / 美东 NY 超低年付小鸡 | [查看实时库存](https://vps.roveyy.com/provider/dedirock) |
| **ColoCrossing** | 美西/美东低价促销年付机 | [查看实时库存](https://vps.roveyy.com/provider/colocrossing) |
| **V.PS (vps_hosting)** | 欧美/香港/日本多机房 9929 / CN2 GIA / CMIN2 | [查看实时库存](https://vps.roveyy.com/provider/vps_hosting) |
| **VMRack** | 洛杉矶三网优化与高防配置 | [查看实时库存](https://vps.roveyy.com/provider/vmrack) |
| **GoMami** | 亚太与美西多线路小鸡 | [查看实时库存](https://vps.roveyy.com/provider/gomami) |
| **ANDNODE** | 香港/日本/美西优化与住宅节点 | [查看实时库存](https://vps.roveyy.com/provider/andnode) |
| **春风云（chunfengyun）** | 香港/日本/美国多线路小鸡（支持人民币折算） | [查看实时库存](https://vps.roveyy.com/provider/chunfengyun) |
| **HHOST** | 香港/日本等亚太线路节点 | [查看实时库存](https://vps.roveyy.com/provider/hhost) |
| **PanStar** | 美西/香港等高性价比多线路套餐 | [查看实时库存](https://vps.roveyy.com/provider/panstar) |
| **闪盾（shandun）** | 多机房优化与高防产品 | [查看实时库存](https://vps.roveyy.com/provider/shandun) |
| **VMISS** | 日本 / 香港 / 美西 CN2 GIA、IIJ 与 9929/CMIN2 | [查看实时库存](https://vps.roveyy.com/provider/vmiss) |
| **YUNYOO** | 日本 / 香港等高性价比轻量云服务器 | [查看实时库存](https://vps.roveyy.com/provider/yunyoo) |

---

## 四、常见 VPS 实时库存监控工具横向对比

如果你主要想蹲 **DMIT、搬瓦工、RackNerd** 等热门商家的静默补货，社区常见免费工具对比如下：

| 监控工具 / 站名 | 核心监控定位 | 推送与订阅特点 | 适用人群 |
| :--- | :--- | :--- | :--- |
| **[VPS 雷达 (vps.roveyy.com)](https://vps.roveyy.com)** | 覆盖 26 家热门 VPS 商家，含优惠码与近 30 天补货记录 | 年/季付统一**折算月价与人民币参考价**；`@vps_leida` 仅推 `$30` 内性价比款防刷屏；`@vps_roveyy_bot` 支持一对一按商家/线路/预算私信；提供标准 `/rss.xml` 与免费 IP 检测 | 不想被高价冷门款刷屏、需要多商家比价与精确条件通知的用户 |
| **HostMonit (`stock.hostmonit.com`)** | 老牌全球 VPS 库存监控站 | 覆盖商家数量多，`@hostmonit` 频道历史久、动态全 | 习惯在全量频道里自己盯特定关键词的老玩家 |
| **VPS 丁 (`vpsding.com`)** | 常见中文 VPS 库存聚合页面 | 提供商家独立汇总页与实时在售列表 | 快速翻看各商家当前库存状态 |
| **Qixi (`stock.qixi.me`)** | 轻量库存状态查询看板 | 页面简洁，方便直接核对单个热门商家余量 | 临时打开网页人工复查有货情况 |

👉 针对热门商家的专项攻略：
- [DMIT（大妈）补货监控与选机抢购指南](./guides/dmit-restock-guide.md)
- [搬瓦工（BandwagonHost）限量版补货监控与抢购指南](./guides/bandwagonhost-restock-guide.md)
- [RackNerd VPS 实测选机与低价年付避坑指南](./guides/racknerd-vps-guide.md)
- [ZgoVPS（ZGO）选机与高频补货蹲守指南](./guides/zgovps-vps-guide.md)
- [LisaHost（丽萨主机）双 ISP 住宅 IP 选机与纯净度实战指南](./guides/lisahost-vps-guide.md)

---

## 五、自建定向补货提醒：零依赖 Python RSS 推送脚本

不想加太多大频道？本仓库内置了零第三方依赖的 [`scripts/rss_restock_notifier.py`](./scripts/rss_restock_notifier.py)（仅用 Python 标准库），3 行命令即可定时抓取 [`https://vps.roveyy.com/rss.xml`](https://vps.roveyy.com/rss.xml) 并按商家、关键词和月价过滤推送：

```bash
git clone https://github.com/guyang693-sys/vpsroveyy.git && cd vpsroveyy
# 干跑测试：只筛选 DMIT 或搬瓦工且月价 <= $30 的最新补货
python scripts/rss_restock_notifier.py --providers DMIT,BANDWAGONHOST --max-price 30 --once --dry-run
```

支持通过环境变量 `TG_BOT_TOKEN` / `TG_CHAT_ID` 推到你自己的 Telegram，或通过 `NOTIFY_WEBHOOK_URL` 自动适配 **Discord / 飞书 / 企业微信 / 钉钉 / Bark / 通用 Webhook**（消息自带 `Powered by VPS 雷达 (https://vps.roveyy.com)` 归因回链）。

👉 完整 3 分钟接入教程（含 GitHub Actions 零服务器定时推群 & 博客动态 Shields.io 徽章代码）：[**3 分钟免费接入 VPS 雷达补货推送与实时徽章**](./guides/embed-and-webhook-guide.md)

---

## 六、买完 VPS 怎么验货？（常用开源检测命令）

拿到新机器后，建议跑下面几个社区常用的开源检测脚本验证 CPU、磁盘 I/O、流媒体解锁与真实回程路由（切勿使用来路不明的闭源脚本）：

1. **综合融合怪测评（ECS）**：
   ```bash
   curl -L https://gitlab.com/spiritysdx/za/-/raw/main/ecs.sh -o ecs.sh && chmod +x ecs.sh && bash ecs.sh
   ```
2. **三网回程路由快速测试（BackTrace）**：
   ```bash
   curl https://raw.githubusercontent.com/zhanghanyun/backtrace/main/install.sh -sSf | sh
   ```
3. **IP 纯净度 & 当前出口状态网页自检**：
   - 直接打开 [VPS 雷达 IP 纯净度检测](https://vps.roveyy.com/#/ip)（支持手动输入任意 IPv4/IPv6 检查数据中心/住宅属性）。

---

## 七、免责声明与贡献

- 本仓库整理的网络线路知识、开源测试命令及商家页面索引仅供学习与技术选型参考，购买前请以各商家官网实时条款与价格为准。
- 欢迎提 Issue 补充你常蹲的冷门性价比商家或线路勘误，我们会同步评估收录进 [VPS 雷达](https://vps.roveyy.com)。
