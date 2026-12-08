# 3 分钟免费接入 VPS 雷达补货推送与实时徽章（自助接入指南）

[简体中文接入指南](#简体中文接入指南) | [English Integration Guide](#english-integration-guide) | [返回中文首页](../README.md) | [English README](../README.en.md)

---

## 简体中文接入指南

如果你正在维护 **个人博客、VPS 导航站、Telegram 交流群、Discord 频道、飞书/企业微信/钉钉技术群**，希望不用自己写 19 家商家爬虫就能实时获得高性价比 VPS 补货提醒或展示最新在售数据，下面 3 种零门槛方案**全部永久免费开放**，最快 3 分钟即可跑通。

> 🌐 **实时数据源与官方样板**：
> - 在线实时看板：[https://vps.roveyy.com](https://vps.roveyy.com)（实时监控 19 家商家、1,100+ 套餐、支持折算月均价与优惠码）
> - 官方精选低噪补货频道：[@vps_leida](https://t.me/vps_leida)（常规仅推 `$30/月` 内高性价比补货，可先看样板风格）
> - 一对一私信自定义订阅 Bot：[@vps_roveyy_bot](https://t.me/vps_roveyy_bot)

---

### 方案一：零代码直接订阅 `https://vps.roveyy.com/rss.xml`（最快 1 分钟）

最适合 **Telegram 群直接拉现成 RSS 机器人、RSS 阅读器（Follow / Inoreader / Feedly / FreshRSS）、以及静态博客定时构建**。

- **标准 RSS 2.0 订阅源地址**：
  ```text
  https://vps.roveyy.com/rss.xml
  ```
- **包含字段**：实时输出最近 **50 条**真实补货事件，每条均已自动整理好商家名、套餐名、机房位置、网络线路、配置摘要、**折算月均 USD 价格**，并附带对应商家的实时监控详情页（`https://vps.roveyy.com/provider/<slug>`）。
- **常见极简接法**：
  1. **Telegram 群 / 频道**：在群里添加任意支持 RSS 的开源 Telegram Bot，输入订阅命令指向 `https://vps.roveyy.com/rss.xml` 即可自动播报。
  2. **RSS 阅读器 / 桌面客户端**：直接粘贴上述 URL 作为新订阅源，即可按关键词（如 `DMIT`、`CN2 GIA`、`ISP`）配置本地高亮过滤。
  3. **独立博客 / 导航站直调公开 JSON 接口（免 Key）**：
     - 全部监控商家健康与在售数量概览：`https://vps.roveyy.com/api/providers`
     - 当前在售套餐列表（按月价升序）：`https://vps.roveyy.com/api/plans?in_stock=true&limit=100`
     - 按商家单页引流外链模板：`https://vps.roveyy.com/provider/bandwagonhost`、`https://vps.roveyy.com/provider/dmit`、`https://vps.roveyy.com/provider/racknerd`、`https://vps.roveyy.com/provider/lisahost`

> 💡 **礼貌引用建议**：所有 RSS 与公开接口免费使用。若将补货流接入你的公开站点或社群，欢迎在群公告或页面页脚保留来源说明：`数据来自 VPS 雷达 (https://vps.roveyy.com) · 频道 @vps_leida`。

---

### 方案二：3 行命令运行 `scripts/rss_restock_notifier.py` 推到任意 Webhook

如果你觉得全量 50 条 RSS 太多、只希望把 **指定商家 / 指定线路 / 指定月价预算** 内的补货推到 **Telegram、Discord、飞书、企业微信、钉钉或 Bark**，直接运行本仓库内置的 [`scripts/rss_restock_notifier.py`](../scripts/rss_restock_notifier.py)。

- **零第三方依赖**：仅用 Python 标准库（Python 3.9+），不需要 `pip install` 任何依赖包；
- **自带去重**：自动把已推送的 `guid` 保存在 `~/.vps_radar_rss_state.json`，不会重复刷屏；
- **多平台 Webhook 自动适配**：脚本会自动根据 Webhook 域名识别平台载荷格式（也可通过 `--webhook-format` 手动指定）；
- **默认自带来源归因**：每条推送消息底部自动附带 `Powered by VPS 雷达 (https://vps.roveyy.com) · 频道 @vps_leida`。

#### 1. 3 行命令快速跑通（本地干跑 + 真实推群）

**Linux / macOS（Bash）：**

```bash
git clone https://github.com/guyang693-sys/vpsroveyy.git && cd vpsroveyy
export NOTIFY_WEBHOOK_URL="你的群机器人Webhook地址"
python3 scripts/rss_restock_notifier.py --providers DMIT,BANDWAGONHOST,RACKNERD --max-price 30 --once
```

**Windows（PowerShell）：**

```powershell
git clone https://github.com/guyang693-sys/vpsroveyy.git; cd vpsroveyy
$env:NOTIFY_WEBHOOK_URL = "你的群机器人Webhook地址"
python scripts/rss_restock_notifier.py --providers DMIT,BANDWAGONHOST,RACKNERD --max-price 30 --once
```

想先看筛选效果、不发实际消息，只需加上 `--dry-run`：

```bash
python scripts/rss_restock_notifier.py --providers YUNYOO,VMISS --max-price 10 --once --dry-run
```

**干跑实测输出示例：**

```text
[DRY-RUN] [webhook=discord] [补货] YUNYOO - 洛杉矶C.Std.T - Basic (美国洛杉矶) | $2.78
商家: YUNYOO · 套餐: 洛杉矶C.Std.T - Basic · 机房: 美国洛杉矶 · 线路: CMIN2+9929 · 配置: 2 核 / 1GB 内存 / 200GB 盘 / 600GB 流量 · 月价: $2.78
详情页: https://vps.roveyy.com/provider/yunyoo
时间: Tue, 08 Dec 2026 14:25:34 GMT
Powered by VPS 雷达 (https://vps.roveyy.com) · 频道 @vps_leida
----------------------------------------
```

#### 2. 各大群聊 / 推送渠道配置说明

| 目标平台 | Webhook / 环境变量写法 | 自动识别协议 | 注意事项 |
| :--- | :--- | :--- | :--- |
| **Telegram Bot** | 设置 `TG_BOT_TOKEN` + `TG_CHAT_ID`（无需设 `NOTIFY_WEBHOOK_URL`） | Telegram `sendMessage` | 群或频道 ID 可为负数（如 `-100...`）或公开 `@channel` |
| **Discord** | `NOTIFY_WEBHOOK_URL="https://discord.com/api/webhooks/..."` | `discord` (`{"content": ...}`) | 频道设置 → 整合 → Webhooks 复制 URL 即可 |
| **飞书 / Lark** | `NOTIFY_WEBHOOK_URL="https://open.feishu.cn/open-apis/bot/v2/hook/..."` | `feishu` (`msg_type: text`) | 如开启自定义关键词校验，可填 `VPS` 或 `补货` |
| **企业微信** | `NOTIFY_WEBHOOK_URL="https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=..."` | `wecom` (`msgtype: text`) | 群聊右上角 → 添加群机器人 → 复制 Webhook |
| **钉钉** | `NOTIFY_WEBHOOK_URL="https://oapi.dingtalk.com/robot/send?access_token=..."` | `dingtalk` (`msgtype: text`) | 安全设置选「自定义关键词」时填 `VPS` 或 `补货` 即可命中 |
| **Bark (iOS)** | `NOTIFY_WEBHOOK_URL="https://api.day.app/你的Key"` | `bark` (`title`/`body`/`url`) | 支持点击通知直达对应商家库存页 |
| **通用 Webhook** | `NOTIFY_WEBHOOK_URL="https://你的接收端"` | `generic` | 发送含 `title`/`description`/`link`/`text`/`source` 的 JSON |

> 🔒 **安全铁律**：所有 `TG_BOT_TOKEN`、`NOTIFY_WEBHOOK_URL` 必须通过环境变量或 GitHub Secrets 传入，**严禁直接写死在脚本或公开提交到 GitHub 仓库**。

#### 3. 常用筛选组合参考

```bash
# 只盯三网优化线路（CN2 / 9929 / CMIN2），且月付 <= $30
python scripts/rss_restock_notifier.py --keywords CN2,9929,CMIN2 --max-price 30 --interval 300

# 只盯双 ISP / 原生住宅 IP 补货
python scripts/rss_restock_notifier.py --providers LISAHOST,ANDNODE,YUNYOO --keywords ISP,住宅,原生 --interval 300

# 后台常驻全量筛选（每 2 分钟轮询一次，推荐配合 systemd / screen / Docker）
python scripts/rss_restock_notifier.py --max-price 20 --interval 120
```

#### 4. 进阶零服务器托管：用免费 GitHub Actions 定时推送

如果不想自己买一台 VPS 挂脚本，可以直接 **Fork 本仓库**，在 GitHub 仓库的 `Settings -> Secrets and variables -> Actions` 中添加 `NOTIFY_WEBHOOK_URL`（或 `TG_BOT_TOKEN` + `TG_CHAT_ID`），然后在你的仓库新增 `.github/workflows/vps-notify.yml`：

```yaml
name: VPS Restock Webhook Notifier

on:
  schedule:
    - cron: "*/15 * * * *"
  workflow_dispatch:

jobs:
  notify:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - uses: actions/cache@v4
        with:
          path: ~/.vps_radar_rss_state.json
          key: vps-rss-state-${{ github.run_id }}
          restore-keys: |
            vps-rss-state-
      - name: Check RSS and Push Alerts
        env:
          NOTIFY_WEBHOOK_URL: ${{ secrets.NOTIFY_WEBHOOK_URL }}
        run: |
          python scripts/rss_restock_notifier.py --providers DMIT,BANDWAGONHOST,RACKNERD --max-price 30 --once
```

---

### 方案三：博客 / GitHub README 动态 Shields.io 徽章（直接复制）

以下徽章全部通过 Shields.io 实时请求 `https://vps.roveyy.com` 公开 API 动态渲染，数字会随着线上监控自动变化，且全部链接至 `https://vps.roveyy.com` 或 `@vps_leida`。

#### 实时预览效果

[![VPS Radar Providers](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fvps.roveyy.com%2Fapi%2Fproviders&query=%24.total&label=VPS%20Providers&suffix=%20monitored&color=10b981)](https://vps.roveyy.com)
[![VPS Radar Tracked Plans](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fvps.roveyy.com%2Fapi%2Fplans%3Fin_stock%3Dtrue%26limit%3D1&query=%24.all_total&label=Tracked%20Plans&suffix=%20plans&color=3b82f6)](https://vps.roveyy.com)
[![VPS Radar In-Stock Plans](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fvps.roveyy.com%2Fapi%2Fplans%3Fin_stock%3Dtrue%26limit%3D1&query=%24.total&label=In-Stock%20VPS&suffix=%20available&color=22c55e)](https://vps.roveyy.com)
[![Telegram @vps_leida](https://img.shields.io/badge/Telegram-@vps__leida-26A5E4?logo=telegram&logoColor=white)](https://t.me/vps_leida)
[![RSS Restock Feed](https://img.shields.io/badge/RSS-Restock%20Feed-f97316?logo=rss&logoColor=white)](https://vps.roveyy.com/rss.xml)

#### 1. Markdown 代码（适用于 GitHub README / Hugo / Hexo / Halo / Notion）

```markdown
[![VPS Radar Providers](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fvps.roveyy.com%2Fapi%2Fproviders&query=%24.total&label=VPS%20Providers&suffix=%20monitored&color=10b981)](https://vps.roveyy.com)
[![VPS Radar Tracked Plans](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fvps.roveyy.com%2Fapi%2Fplans%3Fin_stock%3Dtrue%26limit%3D1&query=%24.all_total&label=Tracked%20Plans&suffix=%20plans&color=3b82f6)](https://vps.roveyy.com)
[![VPS Radar In-Stock Plans](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fvps.roveyy.com%2Fapi%2Fplans%3Fin_stock%3Dtrue%26limit%3D1&query=%24.total&label=In-Stock%20VPS&suffix=%20available&color=22c55e)](https://vps.roveyy.com)
[![Telegram @vps_leida](https://img.shields.io/badge/Telegram-@vps__leida-26A5E4?logo=telegram&logoColor=white)](https://t.me/vps_leida)
[![RSS Restock Feed](https://img.shields.io/badge/RSS-Restock%20Feed-f97316?logo=rss&logoColor=white)](https://vps.roveyy.com/rss.xml)
```

#### 2. HTML 代码（适用于 WordPress / Typecho / 独立博客侧边栏）

```html
<p>
  <a href="https://vps.roveyy.com" target="_blank" rel="noopener">
    <img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fvps.roveyy.com%2Fapi%2Fproviders&query=%24.total&label=VPS%20Providers&suffix=%20monitored&color=10b981" alt="VPS Radar Monitored Providers" />
  </a>
  <a href="https://vps.roveyy.com" target="_blank" rel="noopener">
    <img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fvps.roveyy.com%2Fapi%2Fplans%3Fin_stock%3Dtrue%26limit%3D1&query=%24.total&label=In-Stock%20VPS&suffix=%20available&color=22c55e" alt="VPS Radar In-Stock Plans" />
  </a>
  <a href="https://t.me/vps_leida" target="_blank" rel="noopener">
    <img src="https://img.shields.io/badge/Telegram-@vps__leida-26A5E4?logo=telegram&logoColor=white" alt="Telegram @vps_leida" />
  </a>
</p>
```

---

## English Integration Guide

If you maintain a **developer blog, self-hosted tools list, Discord server, or Telegram community**, you can integrate live VPS inventory and restock alerts from **[VPS Radar](https://vps.roveyy.com)** in under 3 minutes — completely free, zero API keys required.

### Option 1: Subscribe Directly to the Standard RSS 2.0 Feed

- **RSS Feed URL**: `https://vps.roveyy.com/rss.xml` (latest 50 real-time restock events with monthly-normalized USD pricing, location, network route, and direct provider radar links).
- **Public JSON Endpoints (no auth required)**:
  - Provider overview & health: `https://vps.roveyy.com/api/providers`
  - Live in-stock plans (sorted by monthly price): `https://vps.roveyy.com/api/plans?in_stock=true&limit=100`
- **Live Example Channel**: Preview curated low-noise alerts at [@vps_leida](https://t.me/vps_leida) or configure 1-on-1 custom alerts via [@vps_roveyy_bot](https://t.me/vps_roveyy_bot).

### Option 2: Run the Zero-Dependency Webhook Notifier (3 Commands)

Filter restocks by provider (`--providers`), route keyword (`--keywords`), or monthly USD price cap (`--max-price`) and forward matching alerts to **Telegram, Discord, Feishu/Lark, DingTalk, WeCom, Bark, or any generic JSON webhook** using only Python's standard library (`scripts/rss_restock_notifier.py`).

```bash
git clone https://github.com/guyang693-sys/vpsroveyy.git && cd vpsroveyy
export NOTIFY_WEBHOOK_URL="https://discord.com/api/webhooks/YOUR_WEBHOOK_ID/YOUR_TOKEN"
python3 scripts/rss_restock_notifier.py --providers DMIT,BANDWAGONHOST,RACKNERD --max-price 30 --once
```

- **Auto-detected Webhook Formats**: Discord (`{"content": ...}`), Feishu/Lark (`msg_type: text`), DingTalk/WeCom (`msgtype: text`), Bark, and generic JSON payloads (`--webhook-format` overrides auto-detection if needed).
- **Attribution Footer**: Every dispatched message includes `Powered by VPS 雷达 (https://vps.roveyy.com) · 频道 @vps_leida` so your community members can always open live stock history and verified promo codes.
- **Dry-Run Verification**: Add `--dry-run` to preview matched events locally without sending messages or modifying `~/.vps_radar_rss_state.json`.

### Option 3: Embed Live Shields.io Badges in Your README or Blog

All dynamic JSON badges below pull live counts straight from `https://vps.roveyy.com/api/*` and link back to [https://vps.roveyy.com](https://vps.roveyy.com):

```markdown
[![VPS Radar Providers](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fvps.roveyy.com%2Fapi%2Fproviders&query=%24.total&label=VPS%20Providers&suffix=%20monitored&color=10b981)](https://vps.roveyy.com)
[![VPS Radar Tracked Plans](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fvps.roveyy.com%2Fapi%2Fplans%3Fin_stock%3Dtrue%26limit%3D1&query=%24.all_total&label=Tracked%20Plans&suffix=%20plans&color=3b82f6)](https://vps.roveyy.com)
[![VPS Radar In-Stock Plans](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fvps.roveyy.com%2Fapi%2Fplans%3Fin_stock%3Dtrue%26limit%3D1&query=%24.total&label=In-Stock%20VPS&suffix=%20available&color=22c55e)](https://vps.roveyy.com)
[![Telegram @vps_leida](https://img.shields.io/badge/Telegram-@vps__leida-26A5E4?logo=telegram&logoColor=white)](https://t.me/vps_leida)
[![RSS Restock Feed](https://img.shields.io/badge/RSS-Restock%20Feed-f97316?logo=rss&logoColor=white)](https://vps.roveyy.com/rss.xml)
```
