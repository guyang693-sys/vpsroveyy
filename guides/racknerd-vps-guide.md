# RackNerd VPS 实测选机与低价年付避坑指南（2026）

RackNerd 是北美及中文社区公认的**入门级高性价比 KVM VPS 代表商家**，主打洛杉矶（DC-02）、圣何塞、达拉斯、纽约、芝加哥、阿什本等多机房促销年付套餐。对于 Linux 练手、个人博客、监控探针、Docker 测试或轻量海外服务，它的价格门槛极低且长期稳定在线。

> 🔗 **RackNerd 实时库存与最新数据直达页**：[https://vps.roveyy.com/provider/racknerd](https://vps.roveyy.com/provider/racknerd)  
> 📊 **每日在售汇总榜**：[LIVE-STOCK.md](../LIVE-STOCK.md) · **英文版仓库说明**：[README.en.md](../README.en.md)

---

## 一、VPS 雷达线上实时数据基线

根据 [VPS 雷达](https://vps.roveyy.com/provider/racknerd) 实时巡检 RackNerd 官方促销页（`specials`）采集的真实线上数据：

- **收录与在售规模**：当前共收录 **6 款** 官方常驻 KVM 促销套餐，**6/6（100%）在售**。
- **计费与价格口径**：RackNerd 促销区全部采用 **年付（Annually）** 计费，VPS 雷达已统一折算为美元月均价方便与月付商家横向比价。
- **当前在售套餐明细（按折算月价从低到高）**：

| 套餐名称 | 配置 (CPU / 内存 / 硬盘) | 月流量 | 线路标注 | 折算月价 | 计费周期 | 实时查看 |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| **1 GB KVM VPS** | 1 vCPU / 1 GB RAM / 20 GB SSD | 3 TB | 普通线路 | **$1.83/月** | 年付 (`annually`) | [查看详情](https://vps.roveyy.com/provider/racknerd) |
| **2.5 GB KVM VPS** | 2 vCPU / 2.5 GB RAM / 30 GB SSD | 6 TB | 普通线路 | **$2.33/月** | 年付 (`annually`) | [查看详情](https://vps.roveyy.com/provider/racknerd) |
| **2 GB KVM VPS** | 2 vCPU / 2 GB RAM / 35 GB SSD | 5 TB | 普通线路 | **$3.00/月** | 年付 (`annually`) | [查看详情](https://vps.roveyy.com/provider/racknerd) |
| **4 GB KVM VPS** | 3 vCPU / 4 GB RAM / 60 GB SSD | 7 TB | 普通线路 | **$5.00/月** | 年付 (`annually`) | [查看详情](https://vps.roveyy.com/provider/racknerd) |
| **6 GB KVM VPS** | 6 vCPU / 6 GB RAM / 100 GB SSD | 12 TB | 普通线路 | **$7.50/月** | 年付 (`annually`) | [查看详情](https://vps.roveyy.com/provider/racknerd) |
| **8 GB KVM VPS** | 7 vCPU / 8 GB RAM / 150 GB SSD | 20 TB | 普通线路 | **$10.00/月** | 年付 (`annually`) | [查看详情](https://vps.roveyy.com/provider/racknerd) |

> 💡 **选款小贴士**：`2.5 GB KVM VPS`（折算 `$2.33/月`）相比 `2 GB KVM VPS`（`$3.00/月`）内存更高、流量更大（6 TB vs 5 TB），在当前促销档位里性价比反而优于 2GB 款，下单前建议先横向对比内存与磁盘需求。

---

## 二、机房选择与网络线路真相（避坑必看）

1. **没有中国三网回国精品优化**：
   - RackNerd 的常规促销 KVM 走的是**普通国际商业线路**（无 CN2 GIA / AS9929 / CMIN2 回程优化）。
   - 如果你的核心诉求是“电信/移动晚高峰 20:00~23:00 极低丢包直连”，RackNerd 并不合适，建议直接对比 [DMIT 指南](./dmit-restock-guide.md)、[搬瓦工指南](./bandwagonhost-restock-guide.md) 或 [ZgoVPS 指南](./zgovps-vps-guide.md)。
2. **机房怎么选？**
   - 下单时页面标注为 `Deploy in Multiple Locations`，可在结账页选择具体机房（常见包括洛杉矶 DC-02、圣何塞、达拉斯、纽约、芝加哥、阿什本等）：
   - **面向中国大陆 / 亚太访问**：优先选 **Los Angeles（洛杉矶 DC-02）** 或 **San Jose（圣何塞）**；
   - **面向欧美用户建站 / 跑海外脚本**：可选 **Dallas / New York / Chicago**。
   - **买前测速**：可在 VPS 雷达 [RackNerd 专页](https://vps.roveyy.com/provider/racknerd) 直接点开官方 **Los Angeles DC-02 Looking Glass** 先测本地 Ping 与丢包。

---

## 三、关于优惠码的真实核查

根据 VPS 雷达每日优惠码守望（`https://vps.roveyy.com/provider/racknerd`）核实：

- 站内收录的官方循环码 `15OFFDEDI`（15% OFF 终身循环）**明确仅限独立服务器（Dedicated Servers）**。
- RackNerd 的上述 KVM VPS 特价款属于**直链特价（Specials）**，结账时**无需、也不支持再叠用常规百分比优惠码**。请勿轻信网上流传的“RackNerd 全场 5 折码”等虚假信息。

---

## 四、同类入门低价机横向对比 & 验机工具

| 对比维度 | RackNerd | DediRock | CloudCone | 适合谁？ |
| :--- | :--- | :--- | :--- | :--- |
| **代表入门价格** | `$1.83/月` 起（年付） | `$1.07/月` 起（年付） | `$2.33/月` 起（可按小时） | 追求极致低成本选 DediRock/RN；想随时删机试用选 CloudCone |
| **实时库存入口** | [RackNerd 专页](https://vps.roveyy.com/provider/racknerd) | [DediRock 专页](https://vps.roveyy.com/provider/dedirock) | [CloudCone 专页](https://vps.roveyy.com/provider/cloudcone) | 统一在 [美国 VPS 榜单](https://vps.roveyy.com/regions/us) 比价 |
| **是否住宅原生 IP** | 否（机房商业 IP） | 否（机房商业 IP） | 否（机房商业 IP） | 若需双 ISP 住宅 IP 请看 [丽萨主机指南](./lisahost-vps-guide.md) |

买到机器后，建议第一时间打开 [VPS 雷达 IP 纯净度检测](https://vps.roveyy.com/#/ip) 查看所分 IP 的 ASN 与风险评级；如果希望在 RackNerd 放出更低价黑五/周年庆闪购时自动收到通知：

- **Telegram 频道**：[@vps_leida](https://t.me/vps_leida)（只推高性价比款，防刷屏）
- **私信 Bot 订阅**：[@vps_roveyy_bot](https://t.me/vps_roveyy_bot)
- **零依赖 RSS 自建脚本**：
  ```bash
  python scripts/rss_restock_notifier.py --providers RACKNERD --max-price 5 --once --dry-run
  ```
