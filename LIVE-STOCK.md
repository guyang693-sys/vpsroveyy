# VPS 雷达实时有货库存排行榜与线路清单（Live Stock）

[简体中文指南](./README.md) | [English README](./README.en.md) | [在线实时看板](https://vps.roveyy.com/)

> ⏱️ **最近数据快照**：`2027-01-01 00:38 UTC`（由 GitHub Actions 每天 `00:00 UTC` 自动拉取 `https://vps.roveyy.com/api/plans?in_stock=true&limit=1500` 与 `/api/providers` 生成）  
> 📊 **全站实时规模**：监控 **26** 家商家 · 收录 **1,561** 款套餐 · 当前在售 **646** 款 · 最低折算月价 **$1.07/月**  
> 🔔 **秒级补货订阅**：[TG 性价比频道 @vps_leida](https://t.me/vps_leida) · [一对一私信 Bot @vps_roveyy_bot](https://t.me/vps_roveyy_bot) · [RSS 订阅源](https://vps.roveyy.com/rss.xml) · [IP 纯净度检测](https://vps.roveyy.com/#/ip)

---

## 一、全部监控商家实时库存总览

> 点击商家名称即可直达 `vps.roveyy.com` 查看该商家完整参数、可用优惠码、近 30 天补货记录与购买入口（部分商家链接含联盟推广参数）。

| 商家 (Provider) | 总收录 | 当前在售 | 最低在售月价 | 抓取通道 | 巡检状态 | 专题指南 |
| :--- | ---: | ---: | ---: | :---: | :---: | :--- |
| [绿云](https://vps.roveyy.com/provider/greencloudvps) (`greencloudvps`) | 362 | 114 | **$6.00/月** | `httpx` | 🟢 正常 | — |
| [丽萨主机](https://vps.roveyy.com/provider/lisahost) (`lisahost`) | 123 | 107 | **$3.46/月** | `httpx` | 🟢 正常 | [选机指南](./guides/lisahost-vps-guide.md) |
| [六六云](https://vps.roveyy.com/provider/clouds666) (`clouds666`) | 60 | 53 | **$2.88/月** | `httpx` | 🟢 正常 | — |
| [ACEBGP](https://vps.roveyy.com/provider/acebgp) (`acebgp`) | 69 | 52 | **$4.14/月** | `httpx` | 🟢 正常 | — |
| [PanStar](https://vps.roveyy.com/provider/panstar) (`panstar`) | 135 | 49 | **$2.99/月** | `httpx` | 🟢 正常 | — |
| [春风云](https://vps.roveyy.com/provider/chunfengyun) (`chunfengyun`) | 52 | 44 | **$2.08/月** | `httpx` | 🟢 正常 | — |
| [AkileCloud](https://vps.roveyy.com/provider/akile) (`akile`) | 143 | 42 | **$3.47/月** | `httpx` | 🟢 正常 | — |
| [VMISS](https://vps.roveyy.com/provider/vmiss) (`vmiss`) | 58 | 32 | **$1.81/月** | `flaresolverr` | 🟢 正常 | — |
| [HostDare](https://vps.roveyy.com/provider/hostdare) (`hostdare`) | 51 | 27 | **$3.33/月** | `httpx` | 🟢 正常 | — |
| [HHOST](https://vps.roveyy.com/provider/hhost) (`hhost`) | 24 | 20 | **$3.00/月** | `httpx` | 🟢 正常 | — |
| [DediRock](https://vps.roveyy.com/provider/dedirock) (`dedirock`) | 31 | 18 | **$1.07/月** | `flaresolverr` | 🟢 正常 | — |
| [搬瓦工 BandwagonHost](https://vps.roveyy.com/provider/bandwagonhost) (`bandwagonhost`) | 17 | 17 | **$8.33/月** | `httpx` | 🟢 正常 | [选机指南](./guides/bandwagonhost-restock-guide.md) |
| [V.PS](https://vps.roveyy.com/provider/vps_hosting) (`vps_hosting`) | 98 | 14 | **$7.55/月** | `httpx` | 🟢 正常 | — |
| [ANDNODE](https://vps.roveyy.com/provider/andnode) (`andnode`) | 30 | 10 | **$2.50/月** | `httpx` | 🟢 正常 | — |
| [ZGO](https://vps.roveyy.com/provider/zgovps) (`zgovps`) | 27 | 10 | **$4.83/月** | `httpx` | 🟢 正常 | [选机指南](./guides/zgovps-vps-guide.md) |
| [云悠 YUNYOO](https://vps.roveyy.com/provider/yunyoo) (`yunyoo`) | 65 | 8 | **$2.50/月** | `httpx` | 🟢 正常 | — |
| [CloudCone](https://vps.roveyy.com/provider/cloudcone) (`cloudcone`) | 6 | 6 | **$2.33/月** | `httpx` | 🟢 正常 | — |
| [RackNerd](https://vps.roveyy.com/provider/racknerd) (`racknerd`) | 6 | 6 | **$1.83/月** | `httpx` | 🟢 正常 | [选机指南](./guides/racknerd-vps-guide.md) |
| [ATTVPS](https://vps.roveyy.com/provider/attvps) (`attvps`) | 4 | 4 | **$28.88/月** | `httpx` | 🟢 正常 | — |
| [ColoCrossing](https://vps.roveyy.com/provider/colocrossing) (`colocrossing`) | 6 | 4 | **$3.95/月** | `curl_cffi` | 🟢 正常 | — |
| [GoMami](https://vps.roveyy.com/provider/gomami) (`gomami`) | 13 | 4 | **$29.00/月** | `flaresolverr` | 🟢 正常 | — |
| [干杯Cloud](https://vps.roveyy.com/provider/ganbei) (`ganbei`) | 18 | 3 | **$9.72/月** | `curl_cffi` | 🟢 正常 | — |
| [闪盾VPS](https://vps.roveyy.com/provider/shandun) (`shandun`) | 11 | 1 | **$4.99/月** | `httpx` | 🟡 重试中（保留缓存） | — |
| [VMRack](https://vps.roveyy.com/provider/vmrack) (`vmrack`) | 17 | 1 | **$66.00/月** | `httpx` | 🟢 正常 | — |
| [DMIT](https://vps.roveyy.com/provider/dmit) (`dmit`) | 79 | 0 | — | `flaresolverr` | 🟢 正常 | [选机指南](./guides/dmit-restock-guide.md) |
| [Spartan Host](https://vps.roveyy.com/provider/spartanhost) (`spartanhost`) | 56 | 0 | — | `httpx` | 🟢 正常 | — |

---

## 二、全库高性价比有货排行榜 Top 25（按折算月价从低到高）

> 说明：所有年付/季付/半年付套餐均已统一折算为**月均价（USD）**，方便直接横向比价。

| # | 商家 | 套餐名称 | 机房 / 地区 | 配置 (CPU/内存/盘/流量) | 线路 | 折算月价 | 周期 |
| :---: | :--- | :--- | :--- | :--- | :--- | ---: | :--- |
| 1 | [DEDIROCK](https://vps.roveyy.com/provider/dedirock) | Promo 2 GB KVM VPS NY | 美国纽约州布法罗 · 北美 | 1C / 2G / 30G / 2T 流量 | PROMO VPS NY | **$1.07/月** | Annually |
| 2 | [VMISS](https://vps.roveyy.com/provider/vmiss) | CN.HK.INTL.Basic | 中国香港 · 亚太 | 1C / 1G / 10G / 1000G 流量 | 香港国际 BGP | **$1.81/月** | Annually |
| 3 | [RACKNERD](https://vps.roveyy.com/provider/racknerd) | 1 GB KVM VPS | Deploy in Multiple Locations · 北美 | 1C / 1G / 20G / 3T 流量 | 普通线路 | **$1.83/月** | annually |
| 4 | [DEDIROCK](https://vps.roveyy.com/provider/dedirock) | Promo Performance VPS NY Core | 美国纽约州布法罗 · 北美 | 1C / 2G / 30G / 2T 流量 | PROMO Performance | **$2.07/月** | Annually |
| 5 | [CHUNFENGYUN](https://vps.roveyy.com/provider/chunfengyun) | 香港 2H2G | 中国香港 · 亚太 | 2C / 2G / 20G | 香港特惠 | **$2.08/月** | Monthly |
| 6 | [CHUNFENGYUN](https://vps.roveyy.com/provider/chunfengyun) | 年付特惠 - A | 中国香港/美国 · 亚太 | 4C / 4G / 60G | 年付特惠 | **$2.30/月** | Annually |
| 7 | [CLOUDCONE](https://vps.roveyy.com/provider/cloudcone) | SSD VPS 1 | Datacenters in USA · 北美 | 2C / 1G / 30G / 4T 流量 | — | **$2.33/月** | — |
| 8 | [RACKNERD](https://vps.roveyy.com/provider/racknerd) | 2.5 GB KVM VPS | Deploy in Multiple Locations · 北美 | 2C / 2.5G / 30G / 6T 流量 | 普通线路 | **$2.33/月** | annually |
| 9 | [DEDIROCK](https://vps.roveyy.com/provider/dedirock) | 4K Write 256 GB NY | 美国 · 北美 | 1C / 2G / 256G / 2T 流量 | 4K Write Sensation | **$2.42/月** | Annually |
| 10 | [YUNYOO](https://vps.roveyy.com/provider/yunyoo) | 香港将军澳 TCVM - Mini | 中国香港将军澳 · 亚太 | 1C / 1G / 100G / 4T 流量 | 国际大带宽 | **$2.50/月** | Monthly |
| 11 | [ANDNODE](https://vps.roveyy.com/provider/andnode) | 香港云-标准型 | 中国香港 · 亚太 | 2C / 2G / 30G | 香港云 | **$2.50/月** | Monthly |
| 12 | [CHUNFENGYUN](https://vps.roveyy.com/provider/chunfengyun) | 美国 4H4G 60M | 美国 · 北美 | 4C / 4G / 50G | 美国特惠 | **$2.64/月** | Monthly |
| 13 | [CHUNFENGYUN](https://vps.roveyy.com/provider/chunfengyun) | 香港 4H4G 10M | 中国香港 · 亚太 | 4C / 4G / 50G | 香港特惠 | **$2.64/月** | Monthly |
| 14 | [ANDNODE](https://vps.roveyy.com/provider/andnode) | 香港云-双十一C型 | 活动区 · 亚太 | 4C / 4G / 50G / 500G 流量 | 活动特惠 | **$2.76/月** | Monthly |
| 15 | [CHUNFENGYUN](https://vps.roveyy.com/provider/chunfengyun) | 美国精品网-A型 | 美国 · 北美 | 2C / 2G / 30G | CN2 GIA | **$2.78/月** | Monthly |
| 16 | [CHUNFENGYUN](https://vps.roveyy.com/provider/chunfengyun) | 香港BGP大带宽 - A型 | 中国香港 · 亚太 | 2C / 2G / 30G | BGP 大带宽 | **$2.78/月** | Monthly |
| 17 | [CHUNFENGYUN](https://vps.roveyy.com/provider/chunfengyun) | 香港CN2 - A型 | 中国香港 · 亚太 | 2C / 2G / 30G | CN2 | **$2.78/月** | Monthly |
| 18 | [CHUNFENGYUN](https://vps.roveyy.com/provider/chunfengyun) | 香港CN2 - A型 - A | 中国香港 · 亚太 | 2C / 2G / 30G | CN2 | **$2.78/月** | Monthly |
| 19 | [CHUNFENGYUN](https://vps.roveyy.com/provider/chunfengyun) | 香港优化高防 - A型 | 中国香港 · 亚太 | 2C / 2G / 30G | CN2 高防 | **$2.78/月** | Monthly |
| 20 | [CLOUDS666](https://vps.roveyy.com/provider/clouds666) | 德国优化线路 - 年付特价 1核1G | 德国 · 欧洲 | 1C / 1G / 15G / 820G 流量 | — | **$2.88/月** | Annually |
| 21 | [DEDIROCK](https://vps.roveyy.com/provider/dedirock) | Promo Performance VPS NY Plus | 美国纽约州布法罗 · 北美 | 1C / 3G / 40G / 4T 流量 | PROMO Performance | **$2.91/月** | Annually |
| 22 | [DEDIROCK](https://vps.roveyy.com/provider/dedirock) | i9 VPS NY Core | 美国 · 北美 | 1C / 2G / 30G / 2T 流量 | The i9 Dream | **$2.92/月** | Annually |
| 23 | [PANSTAR](https://vps.roveyy.com/provider/panstar) | UKLite Nano | 英国伦敦 · 欧洲 | 1C / 512M / 5G / 1T 流量 | UK Lite | **$2.99/月** | Monthly |
| 24 | [RACKNERD](https://vps.roveyy.com/provider/racknerd) | 2 GB KVM VPS | Deploy in Multiple Locations · 北美 | 2C / 2G / 35G / 5T 流量 | 普通线路 | **$3.00/月** | annually |
| 25 | [HHOST](https://vps.roveyy.com/provider/hhost) | HK Global Including CNIX · New Territories 2 #27 | 中国香港 · 亚太 | 1C / 1G / 10G / 500G 流量 | BGP | **$3.00/月** | Monthly |

---

## 三、口碑主力商家（T0 / T1）精选在售榜

> 聚焦社区长期口碑与续费稳定性较高的核心商家（搬瓦工、DMIT、RackNerd、ZgoVPS、LisaHost、CloudCone、绿云、V.PS、VMISS），每家选取当前在售最低价代表款。

| # | 商家 | 套餐名称 | 机房 / 地区 | 配置 (CPU/内存/盘/流量) | 线路 | 折算月价 | 周期 |
| :---: | :--- | :--- | :--- | :--- | :--- | ---: | :--- |
| 1 | [VMISS](https://vps.roveyy.com/provider/vmiss) | CN.HK.INTL.Basic | 中国香港 · 亚太 | 1C / 1G / 10G / 1000G 流量 | 香港国际 BGP | **$1.81/月** | Annually |
| 2 | [RACKNERD](https://vps.roveyy.com/provider/racknerd) | 1 GB KVM VPS | Deploy in Multiple Locations · 北美 | 1C / 1G / 20G / 3T 流量 | 普通线路 | **$1.83/月** | annually |
| 3 | [CLOUDCONE](https://vps.roveyy.com/provider/cloudcone) | SSD VPS 1 | Datacenters in USA · 北美 | 2C / 1G / 30G / 4T 流量 | — | **$2.33/月** | — |
| 4 | [RACKNERD](https://vps.roveyy.com/provider/racknerd) | 2.5 GB KVM VPS | Deploy in Multiple Locations · 北美 | 2C / 2.5G / 30G / 6T 流量 | 普通线路 | **$2.33/月** | annually |
| 5 | [RACKNERD](https://vps.roveyy.com/provider/racknerd) | 2 GB KVM VPS | Deploy in Multiple Locations · 北美 | 2C / 2G / 35G / 5T 流量 | 普通线路 | **$3.00/月** | annually |
| 6 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 美国9929精品网 - 美国原生ip | 美国 · 北美 | 1C / 1G / 10G / 400G 流量 | 年付特价 | **$3.46/月** | Annually |
| 7 | [VMISS](https://vps.roveyy.com/provider/vmiss) | CN.HK.INTL.Core | 中国香港 · 亚太 | 1C / 1G / 15G / 1.95T 流量 | 香港国际 BGP | **$3.62/月** | Annually |
| 8 | [CLOUDCONE](https://vps.roveyy.com/provider/cloudcone) | SSD VPS 2 | Datacenters in USA · 北美 | 4C / 2G / 60G / 7T 流量 | — | **$3.83/月** | — |
| 9 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 【特价年付】美国4837特价年付版 | 美国 · 北美 | 1C / 1G / 10G / 600G 流量 | 4837 不限流量 | **$4.62/月** | Annually |
| 10 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 【特价年付】美国纽约双isp家宽住宅原生VPS - 特价年付版 | 美国纽约 · 北美 | 1C / 1G / 10G / 600G 流量 | 大带宽 不限流量 | **$4.62/月** | Annually |
| 11 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 【特价年付】美国芝加哥双isp家宽住宅原生VPS - 特价年付版 | 美国芝加哥 · 北美 | 1C / 1G / 10G / 600G 流量 | 大带宽 不限流量 | **$4.62/月** | Annually |
| 12 | [ZGOVPS](https://vps.roveyy.com/provider/zgovps) | HongKong AMD VPS - Specials - Starter | 中国香港 · 亚太 | 1C / 1G / 10G / 500G 流量 | 特惠 | **$4.83/月** | Annually |
| 13 | [RACKNERD](https://vps.roveyy.com/provider/racknerd) | 4 GB KVM VPS | Deploy in Multiple Locations · 北美 | 3C / 4G / 60G / 7T 流量 | 普通线路 | **$5.00/月** | annually |
| 14 | [CLOUDCONE](https://vps.roveyy.com/provider/cloudcone) | SSD VPS 3 | Datacenters in USA · 北美 | 6C / 3G / 90G / 8.5T 流量 | — | **$5.75/月** | — |
| 15 | [GREENCLOUDVPS](https://vps.roveyy.com/provider/greencloudvps) | KVMAZ-1 | 美国 · 北美 | 1C / 1G / 15G / 1.5T 流量 | 普通线路 | **$6.00/月** | Monthly |
| 16 | [GREENCLOUDVPS](https://vps.roveyy.com/provider/greencloudvps) | KVMDE-1 | 德国 · 欧洲 | 1C / 1G / 15G / 1.5T 流量 | 普通线路 | **$6.00/月** | Monthly |
| 17 | [GREENCLOUDVPS](https://vps.roveyy.com/provider/greencloudvps) | KVMHK1-1 | 中国香港 · 亚太 | 1C / 1G / 15G / 750G 流量 | 普通线路 | **$6.00/月** | Monthly |
| 18 | [GREENCLOUDVPS](https://vps.roveyy.com/provider/greencloudvps) | KVMHK2-1 | 中国香港 · 亚太 | 1C / 1G / 15G / 750G 流量 | 普通线路 | **$6.00/月** | Monthly |
| 19 | [VMISS](https://vps.roveyy.com/provider/vmiss) | CN.HK.INTL.Pro | 中国香港 · 亚太 | 1C / 2G / 20G / 2.93T 流量 | 香港国际 BGP | **$6.52/月** | Semi-Annually |
| 20 | [VMISS](https://vps.roveyy.com/provider/vmiss) | KR.SEL.INTL.Core | 韩国首尔 · 亚太 | 1C / 1G / 15G / 600G 流量 | 韩国国际 | **$7.25/月** | Monthly |
| 21 | [ZGOVPS](https://vps.roveyy.com/provider/zgovps) | DE Frankfurt AMD VPS - Specials - Standard | 德国 · 欧洲 | 2C / 2G / 20G / 2T 流量 | 特惠 | **$7.33/月** | Annually |
| 22 | [VPS_HOSTING](https://vps.roveyy.com/provider/vps_hosting) | Starter | 中国香港 · 亚太 | 2C / 1G / 20G / 1T 流量 | Cloud KVM | **$7.55/月** | Monthly |
| 23 | [VPS_HOSTING](https://vps.roveyy.com/provider/vps_hosting) | Starter | 德国杜塞尔多夫 · 欧洲 | 2C / 1G / 20G / 1T 流量 | Cloud KVM | **$7.55/月** | Monthly |
| 24 | [VPS_HOSTING](https://vps.roveyy.com/provider/vps_hosting) | Starter | 爱沙尼亚塔林 · 欧洲 | 2C / 1G / 20G / 1T 流量 | Cloud KVM | **$7.55/月** | Monthly |
| 25 | [VPS_HOSTING](https://vps.roveyy.com/provider/vps_hosting) | Starter | 美国纽约 · 北美 | 2C / 1G / 20G / 1T 流量 | Cloud KVM | **$7.55/月** | Monthly |
| 26 | [CLOUDCONE](https://vps.roveyy.com/provider/cloudcone) | SSD VPS 4 | Datacenters in USA · 北美 | 8C / 4G / 120G / 10T 流量 | — | **$7.66/月** | — |
| 27 | [BANDWAGONHOST](https://vps.roveyy.com/provider/bandwagonhost) | 40G KVM - PROMO | EUNL_2, USCA_2, USCA_FMT, CABC_1, USNY_6 · 北美 | 3C / 2G / 40G / 1.95T 流量 | — | **$8.33/月** | — |
| 28 | [ZGOVPS](https://vps.roveyy.com/provider/zgovps) | HongKong AMD VPS - Specials - Standard | 中国香港 · 亚太 | 2C / 2G / 20G / 1T 流量 | 特惠 | **$9.00/月** | Annually |
| 29 | [ZGOVPS](https://vps.roveyy.com/provider/zgovps) | Standard | 德国法兰克福 · 欧洲 | 2C / 2G / 20G / 2T 流量 | 普通线路 | **$10.67/月** | Quarterly |
| 30 | [BANDWAGONHOST](https://vps.roveyy.com/provider/bandwagonhost) | 80G KVM - PROMO | EUNL_2, USCA_2, USCA_FMT, CABC_1, USNY_6 · 北美 | 4C / 4G / 80G / 2.93T 流量 | — | **$16.67/月** | — |

---

## 四、按回国优化线路与场景分类清单

### 4.1 CN2 GIA 精品回国路线（电信主力 / 晚高峰极稳）

共 **32** 款在售 · 👉 [查看 CN2 GIA 专页](https://vps.roveyy.com/lines/cn2-gia)

| # | 商家 | 套餐名称 | 机房 / 地区 | 配置 (CPU/内存/盘/流量) | 线路 | 折算月价 | 周期 |
| :---: | :--- | :--- | :--- | :--- | :--- | ---: | :--- |
| 1 | [CHUNFENGYUN](https://vps.roveyy.com/provider/chunfengyun) | 美国精品网-A型 | 美国 · 北美 | 2C / 2G / 30G | CN2 GIA | **$2.78/月** | Monthly |
| 2 | [CHUNFENGYUN](https://vps.roveyy.com/provider/chunfengyun) | 美国精品网-B型 | 美国 · 北美 | 2C / 4G / 50G | CN2 GIA | **$3.47/月** | Monthly |
| 3 | [CHUNFENGYUN](https://vps.roveyy.com/provider/chunfengyun) | 美国精品网-C型 | 美国 · 北美 | 4C / 4G / 60G | CN2 GIA | **$3.75/月** | Monthly |
| 4 | [CHUNFENGYUN](https://vps.roveyy.com/provider/chunfengyun) | 美国精品网-D型 | 美国 · 北美 | 4C / 9G / 60G | CN2 GIA | **$4.86/月** | Monthly |
| 5 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | HK-CN2GIA-Core | 中国香港 · 亚太 | 1C / 1G / 20G | 香港 CN2 GIA | **$6.81/月** | Monthly |
| 6 | [CHUNFENGYUN](https://vps.roveyy.com/provider/chunfengyun) | 美国精品网-E型 | 美国 · 北美 | 8C / 8G / 90G | CN2 GIA | **$7.64/月** | Monthly |
| 7 | [HOSTDARE](https://vps.roveyy.com/provider/hostdare) | CSSD2 | 美国洛杉矶 · 北美 | 2C / 2G / 50G / 1T 流量 | CN2 GIA NVMe | **$9.67/月** | Annually |
| 8 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | US-CN2-Core | 美国洛杉矶 · 北美 | 1C / 1G / 20G / 1000G 流量 | CN2 GIA + 9929 + CMIN2 三网优化 | **$10.97/月** | Monthly |
| 9 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 美国CERA CN2高防 - 进阶版 | 美国 · 北美 | 2C / 2G / 20G / 1.17T 流量 | CERA 高防 CN2 GIA | **$11.85/月** | Quarterly |
| 10 | [HOSTDARE](https://vps.roveyy.com/provider/hostdare) | CAMD2 | 美国洛杉矶 · 北美 | 2C / 2G / 50G / 1T 流量 | CN2 GIA AMD NVMe | **$12.66/月** | Semi-Annually |
| 11 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | HK-CN2GIA-Boost | 中国香港 · 亚太 | 2C / 2G / 40G | 香港 CN2 GIA | **$13.75/月** | Monthly |
| 12 | [CLOUDS666](https://vps.roveyy.com/provider/clouds666) | 美国原生IP三网CN2 GIA大带宽 2核2G | 美国洛杉矶 · 北美 | 2C / 2G / 30G / 1.24T 流量 | CN2 GIA 原生IP | **$15.28/月** | Monthly |
| 13 | [CHUNFENGYUN](https://vps.roveyy.com/provider/chunfengyun) | 美国精品网-G型 | 美国 · 北美 | 16C / 16G / 100G | CN2 GIA | **$15.97/月** | Monthly |
| 14 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | US-CN2-Boost | 美国洛杉矶 · 北美 | 2C / 4G / 40G / 1.95T 流量 | CN2 GIA + 9929 + CMIN2 三网优化 | **$22.08/月** | Monthly |
| 15 | [BANDWAGONHOST](https://vps.roveyy.com/provider/bandwagonhost) | SPECIAL 40G KVM PROMO V5 - CN2 GIA ECOMMERCE | USCA_6, JPOS_1, USCA_9, USCA_SJC5, CABC_6, USCA_2, USCA_FMT, USNY_6, CABC_1, EUNL_2, EUNL_9, AEDXB_1, USNY_8, EUNL_1, JPTY_1 · 北美 | 3C / 2G / 40G / 1.95T 流量 | CN2 GIA | **$25.00/月** | — |

### 4.2 AS9929 联通精品路线（三网高性价比优化）

共 **43** 款在售 · 👉 [查看 AS9929 专页](https://vps.roveyy.com/lines/9929)

| # | 商家 | 套餐名称 | 机房 / 地区 | 配置 (CPU/内存/盘/流量) | 线路 | 折算月价 | 周期 |
| :---: | :--- | :--- | :--- | :--- | :--- | ---: | :--- |
| 1 | [YUNYOO](https://vps.roveyy.com/provider/yunyoo) | 法兰克福C.Std - Plus | 德国法兰克福 · 欧洲 | 2C / 2G / 100G / 800G 流量 | 9929 回国优化 | **$3.75/月** | Monthly |
| 2 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | US-DualX-Mini | 美国洛杉矶 · 北美 | 1G / 10G | 9929/CMIN2 双ISP住宅 | **$4.14/月** | Monthly |
| 3 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | DE-9929-Mini | 德国 · 欧洲 | 1C / 1G / 20G / 500G 流量 | 德国双程 AS9929 | **$4.15/月** | Monthly |
| 4 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | US-9929-Core | 美国洛杉矶 · 北美 | 1G / 20G / 1T 流量 | 双程 AS9929 | **$4.17/月** | Monthly |
| 5 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | DE-9929-Core | 德国 · 欧洲 | 1C / 1G / 20G / 1T 流量 | 德国双程 AS9929 | **$4.97/月** | Monthly |
| 6 | [SHANDUN](https://vps.roveyy.com/provider/shandun) | US 9929 Anti-DDoS | 美国 · 北美 | — | CN2/9929/4837 | **$4.99/月** | Monthly |
| 7 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | US-DualX-Core | 美国洛杉矶 · 北美 | 1G / 20G | 9929/CMIN2 双ISP住宅 | **$5.11/月** | Monthly |
| 8 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 【特价年付】美国9929精品网络双ISP住宅IP VPS - 特价年付版 | 美国 · 北美 | 1C / 1G / 10G / 600G 流量 | 9929 双ISP住宅 | **$5.78/月** | Annually |
| 9 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 美国精品网络- 基础版 | 美国 · 北美 | 1C / 1G / 20G / 1.95T 流量 | 9929 原生IP | **$6.11/月** | Quarterly |
| 10 | [PANSTAR](https://vps.roveyy.com/provider/panstar) | LAXPre.DC2 Nano | 美国洛杉矶 · 北美 | 1C / 1G / 10G / 512G 流量 | CN2+9929 Premium DC2 | **$6.99/月** | Monthly |
| 11 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | US-9929-Boost | 美国洛杉矶 · 北美 | 2G / 40G / 2T 流量 | 双程 AS9929 | **$8.19/月** | Monthly |
| 12 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 美国9929精品网络双ISP住宅IP VPS - 精简版 | 美国 · 北美 | 1C / 1G / 10G / 1000G 流量 | 9929 双ISP住宅 | **$9.44/月** | Monthly |
| 13 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | US-DualX-Boost | 美国洛杉矶 · 北美 | 2G / 40G | 9929/CMIN2 双ISP住宅 | **$9.69/月** | Monthly |
| 14 | [PANSTAR](https://vps.roveyy.com/provider/panstar) | LAXPre.DC2.LC Mini | 美国洛杉矶 · 北美 | 1C / 2G / 20G / 512G 流量 | CN2+9929 Premium DC2 | **$9.99/月** | Monthly |
| 15 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 美国精品网络 - 进阶版 | 美国 · 北美 | 2C / 2G / 40G / 3.91T 流量 | 9929 原生IP | **$10.32/月** | Quarterly |

### 4.3 CMIN2 移动精品路线（移动国际高端回国通道）

共 **10** 款在售 · 👉 [查看 CMIN2 专页](https://vps.roveyy.com/lines/cmin2)

| # | 商家 | 套餐名称 | 机房 / 地区 | 配置 (CPU/内存/盘/流量) | 线路 | 折算月价 | 周期 |
| :---: | :--- | :--- | :--- | :--- | :--- | ---: | :--- |
| 1 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | US-DualX-Mini | 美国洛杉矶 · 北美 | 1G / 10G | 9929/CMIN2 双ISP住宅 | **$4.14/月** | Monthly |
| 2 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | US-DualX-Core | 美国洛杉矶 · 北美 | 1G / 20G | 9929/CMIN2 双ISP住宅 | **$5.11/月** | Monthly |
| 3 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | US-DualX-Boost | 美国洛杉矶 · 北美 | 2G / 40G | 9929/CMIN2 双ISP住宅 | **$9.69/月** | Monthly |
| 4 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | US-CN2-Core | 美国洛杉矶 · 北美 | 1C / 1G / 20G / 1000G 流量 | CN2 GIA + 9929 + CMIN2 三网优化 | **$10.97/月** | Monthly |
| 5 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | US-DualX-Xtreme | 美国洛杉矶 · 北美 | 4G / 80G | 9929/CMIN2 双ISP住宅 | **$21.36/月** | Monthly |
| 6 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | US-CN2-Boost | 美国洛杉矶 · 北美 | 2C / 4G / 40G / 1.95T 流量 | CN2 GIA + 9929 + CMIN2 三网优化 | **$22.08/月** | Monthly |
| 7 | [VMISS](https://vps.roveyy.com/provider/vmiss) | US.LA.CMIN2.Elite | 美国洛杉矶 · 北美 | 2C / 4G / 40G / 2.44T 流量 | CMIN2 | **$27.54/月** | Monthly |
| 8 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | US-CN2-Xtreme | 美国洛杉矶 · 北美 | 4C / 4G / 80G | CN2 GIA + 9929 + CMIN2 三网优化 | **$44.17/月** | Monthly |
| 9 | [VMISS](https://vps.roveyy.com/provider/vmiss) | US.LA.CMIN2.Ultra | 美国洛杉矶 · 北美 | 4C / 8G / 80G / 3.91T 流量 | CMIN2 | **$54.35/月** | Monthly |
| 10 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | US-CN2-Prime | 美国洛杉矶 · 北美 | 8G / 120G | CN2 GIA + 9929 + CMIN2 三网优化 | **$85.83/月** | Monthly |

### 4.4 AS4837 联通大带宽路线（大流量性价比）

共 **13** 款在售 · 👉 [查看 AS4837 专页](https://vps.roveyy.com/lines/4837)

| # | 商家 | 套餐名称 | 机房 / 地区 | 配置 (CPU/内存/盘/流量) | 线路 | 折算月价 | 周期 |
| :---: | :--- | :--- | :--- | :--- | :--- | ---: | :--- |
| 1 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 【特价年付】美国4837特价年付版 | 美国 · 北美 | 1C / 1G / 10G / 600G 流量 | 4837 不限流量 | **$4.62/月** | Annually |
| 2 | [SHANDUN](https://vps.roveyy.com/provider/shandun) | US 9929 Anti-DDoS | 美国 · 北美 | — | CN2/9929/4837 | **$4.99/月** | Monthly |
| 3 | [CLOUDS666](https://vps.roveyy.com/provider/clouds666) | 美国双向4837优化 1核1G · 1TB | 美国洛杉矶 · 北美 | 1C / 1G / 15G / 1T 流量 | 双向4837优化 | **$6.94/月** | Monthly |
| 4 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 美国4837基础版 | 美国 · 北美 | 1C / 1G / 20G / 2.93T 流量 | 4837 不限流量 | **$9.44/月** | Monthly |
| 5 | [CLOUDS666](https://vps.roveyy.com/provider/clouds666) | 美西原生IP双ISP /CU4837/G口 1核1G · 2TB | 美国洛杉矶 · 北美 | 1C / 1G / 20G / 2T 流量 | CU4837 双ISP住宅 | **$11.11/月** | Monthly |
| 6 | [CLOUDS666](https://vps.roveyy.com/provider/clouds666) | 美国双向4837优化 2核2G · 2TB | 美国洛杉矶 · 北美 | 2C / 2G / 30G / 2T 流量 | 双向4837优化 | **$13.89/月** | Monthly |
| 7 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 美国4837进阶版 | 美国 · 北美 | 2C / 2G / 40G / 7.81T 流量 | 4837 不限流量 | **$13.89/月** | Monthly |
| 8 | [CLOUDS666](https://vps.roveyy.com/provider/clouds666) | 美西原生IP双ISP /CU4837/G口 2核2G · 3TB | 美国洛杉矶 · 北美 | 2C / 2G / 30G / 3T 流量 | CU4837 双ISP住宅 | **$22.22/月** | Monthly |
| 9 | [CLOUDS666](https://vps.roveyy.com/provider/clouds666) | 美国双向4837优化 4核4G · 3TB | 美国洛杉矶 · 北美 | 4C / 4G / 60G / 3T 流量 | 双向4837优化 | **$27.78/月** | Monthly |
| 10 | [CLOUDS666](https://vps.roveyy.com/provider/clouds666) | 美西原生IP双ISP /CU4837/G口 4核4G · 5TB | 美国洛杉矶 · 北美 | 4C / 4G / 60G / 5T 流量 | CU4837 双ISP住宅 | **$44.44/月** | Monthly |
| 11 | [CLOUDS666](https://vps.roveyy.com/provider/clouds666) | 美国双向4837优化 8核8G · 4TB | 美国洛杉矶 · 北美 | 8C / 8G / 120G / 4T 流量 | 双向4837优化 | **$55.56/月** | Monthly |
| 12 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 美国4837不限流量Lite | 美国 · 北美 | 2C / 2G / 20G | 4837 不限流量 | **$96.94/月** | Monthly |
| 13 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 美国4837豪华版 | 美国 · 北美 | 4C / 4G / 80G / 19.53T 流量 | 4837 不限流量 | **$97.08/月** | Monthly |

### 4.5 双 ISP / 住宅原生 IP（跨境电商、流媒体与高纯净度需求）

共 **183** 款在售 · 👉 [IP 纯净度免费检测](https://vps.roveyy.com/#/ip) · [丽萨主机专题](./guides/lisahost-vps-guide.md)

| # | 商家 | 套餐名称 | 机房 / 地区 | 配置 (CPU/内存/盘/流量) | 线路 | 折算月价 | 周期 |
| :---: | :--- | :--- | :--- | :--- | :--- | ---: | :--- |
| 1 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 美国9929精品网 - 美国原生ip | 美国 · 北美 | 1C / 1G / 10G / 400G 流量 | 年付特价 | **$3.46/月** | Annually |
| 2 | [YUNYOO](https://vps.roveyy.com/provider/yunyoo) | 洛杉矶4837ISP-TCVM - Mini | 美国洛杉矶 · 北美 | 1C / 1G / 100G / 500G 流量 | 双 ISP 原生 | **$3.47/月** | Monthly |
| 3 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | US-BGP-Mini | 美国洛杉矶 · 北美 | 1G / 10G | 美西 BGP 双ISP住宅 | **$4.14/月** | Monthly |
| 4 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | US-DualX-Mini | 美国洛杉矶 · 北美 | 1G / 10G | 9929/CMIN2 双ISP住宅 | **$4.14/月** | Monthly |
| 5 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 【特价年付】美国纽约双isp家宽住宅原生VPS - 特价年付版 | 美国纽约 · 北美 | 1C / 1G / 10G / 600G 流量 | 大带宽 不限流量 | **$4.62/月** | Annually |
| 6 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 【特价年付】美国芝加哥双isp家宽住宅原生VPS - 特价年付版 | 美国芝加哥 · 北美 | 1C / 1G / 10G / 600G 流量 | 大带宽 不限流量 | **$4.62/月** | Annually |
| 7 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 美国4837三网大陆回程优化 - 双ISP家宽住宅美国原生IP | 美国 · 北美 | 1C / 1G / 10G / 600G 流量 | 年付特价 | **$4.62/月** | Annually |
| 8 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 美国纽约双isp家宽住宅原生VPS - 特价年付版 | 美国纽约 · 北美 | 1C / 1G / 10G / 600G 流量 | 年付特价 | **$4.62/月** | Annually |
| 9 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 美国芝加哥双isp家宽住宅原生VPS - 特价年付版 | 美国芝加哥 · 北美 | 1C / 1G / 10G / 600G 流量 | 年付特价 | **$4.62/月** | Annually |
| 10 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | HK-BGP-Mini | 中国香港 · 亚太 | 1C / 1G / 20G / 1T 流量 | 香港 BGP 双ISP住宅 | **$4.83/月** | Monthly |
| 11 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | NY-BGP-Mini | 美国纽约 · 北美 | 1C / 1G / 20G / 1T 流量 | 纽约 BGP 双ISP住宅 | **$4.83/月** | Monthly |
| 12 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | US-BGP-Core | 美国洛杉矶 · 北美 | 1G / 10G | 美西 BGP 双ISP住宅 | **$5.11/月** | Monthly |
| 13 | [ACEBGP](https://vps.roveyy.com/provider/acebgp) | US-DualX-Core | 美国洛杉矶 · 北美 | 1G / 20G | 9929/CMIN2 双ISP住宅 | **$5.11/月** | Monthly |
| 14 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 【特价年付】新加坡原生IP VPS - 特价年付版 | 新加坡 · 亚太 | 1C / 1G / 10G / 1.95T 流量 | 原生IP 大带宽 | **$5.39/月** | Annually |
| 15 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 【特价年付】英国双ISP住宅IP VPS - 特价年付版 | 英国 · 欧洲 | 1C / 1G / 10G / 1.95T 流量 | 双ISP住宅 | **$5.39/月** | Annually |
| 16 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 新加坡原生IP VPS - 特价年付版 | 新加坡 · 亚太 | 1C / 1G / 10G / 1.95T 流量 | 年付特价 | **$5.39/月** | Annually |
| 17 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 英国双ISP住宅IP VPS - 特价年付版 | 英国 · 欧洲 | 1C / 1G / 10G / 1.95T 流量 | 年付特价 | **$5.39/月** | Annually |
| 18 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 【特价年付】日本原生IP大带宽VPS - 特价年付版 | 日本 · 亚太 | 1C / 1G / 10G / 600G 流量 | 三网优化 原生IP | **$5.78/月** | Annually |
| 19 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 【特价年付】美国9929精品网络双ISP住宅IP VPS - 特价年付版 | 美国 · 北美 | 1C / 1G / 10G / 600G 流量 | 9929 双ISP住宅 | **$5.78/月** | Annually |
| 20 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 日本原生IP大带宽VPS - IIJ国际线路优化 | 日本 · 亚太 | 1C / 1G / 10G / 600G 流量 | 年付特价 | **$5.78/月** | Annually |

### 4.6 欧美超低价入门款（月均 ≤ $3.50，练手 / 探针 / 轻量服务）

👉 [美国机房实时库存](https://vps.roveyy.com/regions/us) · [欧洲机房实时库存](https://vps.roveyy.com/regions/eu) · [RackNerd 专题](./guides/racknerd-vps-guide.md)

| # | 商家 | 套餐名称 | 机房 / 地区 | 配置 (CPU/内存/盘/流量) | 线路 | 折算月价 | 周期 |
| :---: | :--- | :--- | :--- | :--- | :--- | ---: | :--- |
| 1 | [DEDIROCK](https://vps.roveyy.com/provider/dedirock) | Promo 2 GB KVM VPS NY | 美国纽约州布法罗 · 北美 | 1C / 2G / 30G / 2T 流量 | PROMO VPS NY | **$1.07/月** | Annually |
| 2 | [RACKNERD](https://vps.roveyy.com/provider/racknerd) | 1 GB KVM VPS | Deploy in Multiple Locations · 北美 | 1C / 1G / 20G / 3T 流量 | 普通线路 | **$1.83/月** | annually |
| 3 | [DEDIROCK](https://vps.roveyy.com/provider/dedirock) | Promo Performance VPS NY Core | 美国纽约州布法罗 · 北美 | 1C / 2G / 30G / 2T 流量 | PROMO Performance | **$2.07/月** | Annually |
| 4 | [CHUNFENGYUN](https://vps.roveyy.com/provider/chunfengyun) | 年付特惠 - A | 中国香港/美国 · 亚太 | 4C / 4G / 60G | 年付特惠 | **$2.30/月** | Annually |
| 5 | [CLOUDCONE](https://vps.roveyy.com/provider/cloudcone) | SSD VPS 1 | Datacenters in USA · 北美 | 2C / 1G / 30G / 4T 流量 | — | **$2.33/月** | — |
| 6 | [RACKNERD](https://vps.roveyy.com/provider/racknerd) | 2.5 GB KVM VPS | Deploy in Multiple Locations · 北美 | 2C / 2.5G / 30G / 6T 流量 | 普通线路 | **$2.33/月** | annually |
| 7 | [DEDIROCK](https://vps.roveyy.com/provider/dedirock) | 4K Write 256 GB NY | 美国 · 北美 | 1C / 2G / 256G / 2T 流量 | 4K Write Sensation | **$2.42/月** | Annually |
| 8 | [CHUNFENGYUN](https://vps.roveyy.com/provider/chunfengyun) | 美国 4H4G 60M | 美国 · 北美 | 4C / 4G / 50G | 美国特惠 | **$2.64/月** | Monthly |
| 9 | [CHUNFENGYUN](https://vps.roveyy.com/provider/chunfengyun) | 美国精品网-A型 | 美国 · 北美 | 2C / 2G / 30G | CN2 GIA | **$2.78/月** | Monthly |
| 10 | [CLOUDS666](https://vps.roveyy.com/provider/clouds666) | 德国优化线路 - 年付特价 1核1G | 德国 · 欧洲 | 1C / 1G / 15G / 820G 流量 | — | **$2.88/月** | Annually |
| 11 | [DEDIROCK](https://vps.roveyy.com/provider/dedirock) | Promo Performance VPS NY Plus | 美国纽约州布法罗 · 北美 | 1C / 3G / 40G / 4T 流量 | PROMO Performance | **$2.91/月** | Annually |
| 12 | [DEDIROCK](https://vps.roveyy.com/provider/dedirock) | i9 VPS NY Core | 美国 · 北美 | 1C / 2G / 30G / 2T 流量 | The i9 Dream | **$2.92/月** | Annually |
| 13 | [PANSTAR](https://vps.roveyy.com/provider/panstar) | UKLite Nano | 英国伦敦 · 欧洲 | 1C / 512M / 5G / 1T 流量 | UK Lite | **$2.99/月** | Monthly |
| 14 | [RACKNERD](https://vps.roveyy.com/provider/racknerd) | 2 GB KVM VPS | Deploy in Multiple Locations · 北美 | 2C / 2G / 35G / 5T 流量 | 普通线路 | **$3.00/月** | annually |
| 15 | [YUNYOO](https://vps.roveyy.com/provider/yunyoo) | 英国纽卡斯尔 TCVM - Basic | 英国纽卡斯尔 · 欧洲 | 2C / 1G / 100G / 8T 流量 | 国际大带宽 | **$3.33/月** | Monthly |
| 16 | [HOSTDARE](https://vps.roveyy.com/provider/hostdare) | BGSSD1 | 保加利亚 · 欧洲 | 1C / 1G / 25G / 10T 流量 | 欧洲普通线路 | **$3.33/月** | Annually |
| 17 | [HOSTDARE](https://vps.roveyy.com/provider/hostdare) | SSD1 | 美国洛杉矶 · 北美 | 1C / 1G / 25G / 1T 流量 | 美西普通线路 NVMe | **$3.33/月** | Annually |
| 18 | [CHUNFENGYUN](https://vps.roveyy.com/provider/chunfengyun) | 年付特惠 - B | 中国香港/美国 · 亚太 | 8C / 8G / 60G | 年付特惠 | **$3.46/月** | Annually |
| 19 | [LISAHOST](https://vps.roveyy.com/provider/lisahost) | 美国9929精品网 - 美国原生ip | 美国 · 北美 | 1C / 1G / 10G / 400G 流量 | 年付特价 | **$3.46/月** | Annually |
| 20 | [YUNYOO](https://vps.roveyy.com/provider/yunyoo) | 洛杉矶4837ISP-TCVM - Mini | 美国洛杉矶 · 北美 | 1C / 1G / 100G / 500G 流量 | 双 ISP 原生 | **$3.47/月** | Monthly |

---

## 五、自建与本地更新说明

- 本页面由 [`scripts/generate_live_stock.py`](./scripts/generate_live_stock.py) 零依赖脚本自动生成（仅使用 Python 标准库）。
- 实时全量库存筛选、历史补货趋势与免费 IP 纯净度检测请访问 **[VPS 雷达 (https://vps.roveyy.com)](https://vps.roveyy.com/)**。
- 想只盯特定商家或预算？可使用仓库自带的 [`scripts/rss_restock_notifier.py`](./scripts/rss_restock_notifier.py) 定时监听 `https://vps.roveyy.com/rss.xml`。
