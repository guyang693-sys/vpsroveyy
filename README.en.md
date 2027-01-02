# VPS Radar: Live Cloud & Budget KVM VPS Stock Tracker, CN-Route Guide & Restock Alerts (2027)

[简体中文](./README.md) | **English** | [Live Stock Leaderboard (`LIVE-STOCK.md`)](./LIVE-STOCK.md) | [3-Min Embed, Webhook & Badges Guide](./guides/embed-and-webhook-guide.md#english-integration-guide)

[![VPS Radar Providers](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fvps.roveyy.com%2Fapi%2Fproviders&query=%24.total&label=VPS%20Providers&suffix=%20monitored&color=10b981)](https://vps.roveyy.com)
[![VPS Radar In-Stock Plans](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fvps.roveyy.com%2Fapi%2Fplans%3Fin_stock%3Dtrue%26limit%3D1&query=%24.total&label=In-Stock%20VPS&suffix=%20available&color=22c55e)](https://vps.roveyy.com)
[![Telegram @vps_leida](https://img.shields.io/badge/Telegram-@vps__leida-26A5E4?logo=telegram&logoColor=white)](https://t.me/vps_leida)
[![RSS Restock Feed](https://img.shields.io/badge/RSS-Restock%20Feed-f97316?logo=rss&logoColor=white)](https://vps.roveyy.com/rss.xml)

An open-source, real-time VPS inventory radar and route selection guide for developers, DevOps engineers, and homelab builders. Track live availability across **26 VPS providers** (including **RackNerd, CloudCone, ColoCrossing, DediRock, GreenCloudVPS, BandwagonHost, DMIT, ZgoVPS, V.PS, VMISS, LisaHost**), compare normalized monthly pricing, check IP datacenter/residential purity, and automate restock alerts with zero third-party dependencies.

<!-- LIVE_STATS_START -->
> 📊 **Live Inventory Snapshot** (synced `2027-01-02 04:48 UTC`): Tracking **26** providers and **1,561** VPS plans, with **645** currently in stock (starting from **$1.07/mo**; CN2 GIA: **30** / AS9929: **34** / CMIN2: **10** / Dual-ISP Residential: **174**)
> 👉 Browse today's full ranked in-stock tables: [**LIVE-STOCK.md (Auto-updated daily at 00:00 UTC)**](./LIVE-STOCK.md)
<!-- LIVE_STATS_END -->

> 🔗 **Live Dashboards, Feeds & Free Developer Tools (`vps.roveyy.com`)**
> - **Web Stock & Price Radar**: [https://vps.roveyy.com/en](https://vps.roveyy.com/en) — Monitoring **26 VPS providers** and 1,100+ plans with normalized monthly pricing (converting annual/quarterly/semi-annual cycles to true monthly USD cost).
> - **Free Network & VPS Toolkit (No Login)**: [IP Lab V3 (Purity, 10 Blocklists & BGP)](https://vps.roveyy.com/en/tools/ip-check) · [Global Online Ping & MTR Tracer](https://vps.roveyy.com/en/tools/ping) · [VPS Value Calculator (10 Currencies)](https://vps.roveyy.com/en/tools/calculator) · [Benchmark Scripts & Looking Glass Hub](https://vps.roveyy.com/en/tools/scripts)
> - **Guides, Rankings & Tutorials**: [Restock Monitors Compared (2027)](https://vps.roveyy.com/en/guides/vps-restock-monitors) · [Comparison Hub](https://vps.roveyy.com/en/vs) · [VPS Glossary](https://vps.roveyy.com/en/glossary) · [Technical Blog (12 EN + 12 ZH Guides)](https://vps.roveyy.com/en/blog)
> - **Daily Auto-Updated Stock Leaderboard**: [`LIVE-STOCK.md`](./LIVE-STOCK.md) — Regenerated daily at `00:00 UTC` via GitHub Actions from live API data.
> - **RSS 2.0 Restock Feed**: [`https://vps.roveyy.com/rss.xml`](https://vps.roveyy.com/rss.xml) — Latest 50 restock events, ready for [`scripts/rss_restock_notifier.py`](./scripts/rss_restock_notifier.py).
> - **3-Min Embed, Webhook & Dynamic Badges Kit**: [**Self-Serve Integration Guide**](./guides/embed-and-webhook-guide.md#english-integration-guide) — Zero-cost RSS/Discord/Telegram/Feishu/DingTalk/WeCom alerts & live Shields.io badges.
> - **Telegram Budget Alert Channel**: [@vps_leida](https://t.me/vps_leida) — Curated high-value restocks (anti-spam filtered), plus custom 1-on-1 alerts via [@vps_roveyy_bot](https://t.me/vps_roveyy_bot).
> - **LLM / AI Index**: [`llms.txt`](https://vps.roveyy.com/llms.txt) · [`llms-full.txt`](https://vps.roveyy.com/llms-full.txt) · [`llms-en.txt`](https://vps.roveyy.com/llms-en.txt)

---

## 1. Quick Start for Global & US/EU Developers

Whether you are looking for ultra-cheap annual KVM instances under `$2/mo` for side projects, high-storage nodes in Europe/North America, or China-optimized premium routes (`CN2 GIA` / `AS9929` / `CMIN2`) for cross-border latency, start here:

| Use Case | Recommended Providers | Monthly Equivalent Range | Live Stock Link |
| :--- | :--- | :--- | :--- |
| **Ultra-Budget Annual KVM / Lab** | **RackNerd**, **DediRock**, **CloudCone**, **ColoCrossing** | `$1.07 ~ $5.00/mo` | [US Live Stock](https://vps.roveyy.com/regions/us) · [RackNerd Guide](./guides/racknerd-vps-guide.md) |
| **Storage & Multi-Region Promos** | **GreenCloudVPS**, **DediRock**, **V.PS** | `$2.42 ~ $20.00/mo` | [EU Live Stock](https://vps.roveyy.com/regions/eu) · [APAC Live Stock](https://vps.roveyy.com/regions/apac) |
| **Premium China-Optimized Routes** | **DMIT**, **BandwagonHost**, **ZgoVPS**, **VMISS** | `$3.75 ~ $50.00/mo` | [CN2 GIA](https://vps.roveyy.com/lines/cn2-gia) · [AS9929](https://vps.roveyy.com/lines/9929) · [CMIN2](https://vps.roveyy.com/lines/cmin2) |
| **Dual-ISP / Residential Native IP** | **LisaHost**, **ANDNODE**, **ZgoVPS (LAX ISP)** | `$4.62 ~ $24.00/mo` | [LisaHost Guide](./guides/lisahost-vps-guide.md) · [IP Checker](https://vps.roveyy.com/#/ip) |

---

## 2. Understanding China-Optimized Routing (CN2 GIA / AS9929 / CMIN2)

If your applications or users connect between North America / Europe / APAC and Mainland China, standard international BGP often suffers severe packet loss during evening peak hours (`12:00–16:00 UTC` / `20:00–24:00 UTC+8`). Here is the quick routing cheat sheet:

| Route / Network | Carrier | Key Characteristics | Best For | Live Inventory |
| :--- | :--- | :--- | :--- | :--- |
| **CN2 GIA** | China Telecom Global Premium | Lowest packet loss and jitter during peak hours across all 3 ISPs | Production sites, remote dev, Telecom users | [CN2 GIA Plans](https://vps.roveyy.com/lines/cn2-gia) |
| **AS9929** | China Unicom Premium (CUII) | Less congested enterprise backbone; high performance-to-price ratio | Unicom / mixed traffic, balanced cost | [AS9929 Plans](https://vps.roveyy.com/lines/9929) |
| **CMIN2** | China Mobile Premium | Dedicated high-priority international return path for China Mobile | China Mobile heavy traffic, LAX/EU nodes | [CMIN2 Plans](https://vps.roveyy.com/lines/cmin2) |
| **AS4837** | China Unicom 169 | Generous bandwidth (`1–10 Gbps`) at budget pricing; occasional peak jitter | High-bandwidth workloads on a budget | [AS4837 Plans](https://vps.roveyy.com/lines/4837) |
| **CN2 (GT)** | China Telecom Semi-CN2 | Partial CN2 routing; better than standard 163 but weaker than GIA at peak | Entry-level optimization | [CN2 Plans](https://vps.roveyy.com/lines/cn2) |

---

## 3. Monitored VPS Providers Directory

All 26 providers below are continuously polled from public pricing and checkout pages by [VPS Radar](https://vps.roveyy.com). Click any provider to view real-time stock, verified promo codes, Looking Glass speed-test links, and 30-day restock frequency:

| Provider | Primary Focus & Regions | Live Radar & Restock History | Deep-Dive Guide |
| :--- | :--- | :--- | :--- |
| **RackNerd** | Budget annual KVM in LA, San Jose, Dallas, NY, Chicago, Ashburn | [Live Stock](https://vps.roveyy.com/provider/racknerd) | [RackNerd Guide](./guides/racknerd-vps-guide.md) |
| **DMIT** | Tier-1 LAX/HKG CN2 GIA, AS9929/CMIN2 Eyeball & Tokyo nodes | [Live Stock](https://vps.roveyy.com/provider/dmit) | [DMIT Guide](./guides/dmit-restock-guide.md) |
| **BandwagonHost** | Multi-location DC6/DC9 CN2 GIA-E, Osaka/Singapore GIA & limited promos | [Live Stock](https://vps.roveyy.com/provider/bandwagonhost) | [BWH Guide](./guides/bandwagonhost-restock-guide.md) |
| **ZgoVPS (ZGO)** | High-value AMD/Ryzen9 9929, CMIN2, LAX ISP & Osaka/Tokyo/Frankfurt | [Live Stock](https://vps.roveyy.com/provider/zgovps) | [ZgoVPS Guide](./guides/zgovps-vps-guide.md) |
| **LisaHost** | Dual-ISP / residential native IPs across US, HK, JP, TW, SG, KR, UK, DE | [Live Stock](https://vps.roveyy.com/provider/lisahost) | [LisaHost Guide](./guides/lisahost-vps-guide.md) |
| **CloudCone** | Hourly-billed LA MC SSD VPS & flash sales | [Live Stock](https://vps.roveyy.com/provider/cloudcone) | — |
| **GreenCloudVPS** | Global locations, high-storage KVM & seasonal specials | [Live Stock](https://vps.roveyy.com/provider/greencloudvps) | — |
| **DediRock** | Ultra-budget LA & Buffalo NY annual KVM and storage offers | [Live Stock](https://vps.roveyy.com/provider/dedirock) | — |
| **ColoCrossing** | Direct datacenter budget VPS across US locations | [Live Stock](https://vps.roveyy.com/provider/colocrossing) | — |
| **V.PS (xTom)** | Global multi-DC (HK/JP/US/EU) performance & optimized routes | [Live Stock](https://vps.roveyy.com/provider/vps_hosting) | — |
| **VMISS** | HK/JP/US/KR BGP, IIJ, CN2 GIA & CMIN2 | [Live Stock](https://vps.roveyy.com/provider/vmiss) | — |
| **YUNYOO** | Budget APAC & US (Kansas/LA) KVM & ISP nodes | [Live Stock](https://vps.roveyy.com/provider/yunyoo) | — |
| **ANDNODE / HHOST / GoMami / VMRack / PanStar / ChunFengYun / ShanDun** | APAC & US specialized routes & native IP options | [Browse All on VPS Radar](https://vps.roveyy.com/) | — |

---

## 4. Open-Source Automation Scripts (Zero Dependencies)

This repository includes pure Python Standard Library tools so you can self-host alerts or generate custom markdown reports without installing `pip` packages:

### 4.1 Real-Time Restock Notifier (`scripts/rss_restock_notifier.py`)

Poll [`https://vps.roveyy.com/rss.xml`](https://vps.roveyy.com/rss.xml) and filter by provider, route keyword, or monthly price cap (`--max-price`), pushing matches to your own Telegram Bot (`TG_BOT_TOKEN` / `TG_CHAT_ID`) or auto-formatted **Discord / Feishu / DingTalk / WeCom / Bark / generic JSON webhooks** (`NOTIFY_WEBHOOK_URL`), with built-in attribution linking back to `https://vps.roveyy.com` & `@vps_leida`:

```bash
git clone https://github.com/guyang693-sys/vpsroveyy.git && cd vpsroveyy
# Dry run: filter DMIT or BandwagonHost restocks under $30/mo
python scripts/rss_restock_notifier.py --providers DMIT,BANDWAGONHOST --max-price 30 --once --dry-run
```

👉 Full copy-paste examples (including GitHub Actions serverless cron & live Shields.io README badges): [**Embed, Webhook & Badges Guide**](./guides/embed-and-webhook-guide.md#english-integration-guide).

### 4.2 Daily Stock Leaderboard Generator (`scripts/generate_live_stock.py`)

Fetch live in-stock inventory from `https://vps.roveyy.com/api/plans?in_stock=true&limit=1500` and `https://vps.roveyy.com/api/providers` to build [`LIVE-STOCK.md`](./LIVE-STOCK.md) and update repository stats automatically via [`.github/workflows/update-stock.yml`](./.github/workflows/update-stock.yml):

```bash
# Dry run locally without modifying files
python scripts/generate_live_stock.py --dry-run
```

---

## 5. Open-Source Server Benchmarking After Provisioning

Always verify hardware specs, disk I/O, and network return routes on a newly provisioned VPS using audited open-source scripts:

1. **YABS (Yet Another Bench Script)** — Geekbench CPU, fio disk I/O, and iperf3 network speeds:
   ```bash
   curl -sL yabs.sh | bash
   ```
2. **ECS Fusion Benchmark** — Hardware, streaming unlocks, and China return routes:
   ```bash
   curl -L https://gitlab.com/spiritysdx/za/-/raw/main/ecs.sh -o ecs.sh && chmod +x ecs.sh && bash ecs.sh
   ```
3. **BackTrace (3-Carrier Return Route Check)**:
   ```bash
   curl https://raw.githubusercontent.com/zhanghanyun/backtrace/main/install.sh -sSf | sh
   ```
4. **IP Purity & Datacenter/Residential Check**:
   - Paste any IPv4/IPv6 into [https://vps.roveyy.com/#/ip](https://vps.roveyy.com/#/ip).

---

## 6. Disclaimer & Contributing

- Pricing, stock status, and specs are automatically parsed from provider public pages for technical reference; always verify final checkout terms and renewal pricing on the provider's official checkout page before ordering.
- Issues and Pull Requests for route corrections or additional provider tracking requests are welcome and evaluated for [VPS Radar](https://vps.roveyy.com).
