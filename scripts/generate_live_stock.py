#!/usr/bin/env python3
"""Generate LIVE-STOCK.md and refresh README stats from vps.roveyy.com API.

Zero third-party dependencies (Python standard library only).
"""

from __future__ import annotations

import argparse
import http.client
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SITE_URL = "https://vps.roveyy.com"
DEFAULT_PLANS_URL = f"{SITE_URL}/api/plans?in_stock=true&limit=1500"
DEFAULT_PROVIDERS_URL = f"{SITE_URL}/api/providers"
USER_AGENT = f"Mozilla/5.0 (compatible; VPSRadarStockBot/1.0; +{SITE_URL})"

STATS_START = "<!-- LIVE_STATS_START -->"
STATS_END = "<!-- LIVE_STATS_END -->"

# T0/T1 high-priority providers highlighted in the curated table
CORE_PROVIDERS: tuple[str, ...] = (
    "bandwagonhost",
    "dmit",
    "racknerd",
    "zgovps",
    "lisahost",
    "cloudcone",
    "greencloudvps",
    "vps_hosting",
    "vmiss",
)

PROVIDER_GUIDE_LINKS: dict[str, str] = {
    "bandwagonhost": "./guides/bandwagonhost-restock-guide.md",
    "dmit": "./guides/dmit-restock-guide.md",
    "racknerd": "./guides/racknerd-vps-guide.md",
    "zgovps": "./guides/zgovps-vps-guide.md",
    "lisahost": "./guides/lisahost-vps-guide.md",
}


def fetch_json(url: str, timeout: int = 30, retries: int = 3) -> dict[str, Any]:
    """Fetch JSON payload with browser-like User-Agent and retry backoff."""
    last_err: Exception | None = None
    for attempt in range(1, max(1, retries) + 1):
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": USER_AGENT,
                "Accept": "application/json",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read().decode("utf-8")
            data = json.loads(raw)
            if not isinstance(data, dict):
                raise ValueError(f"Expected JSON object from {url}")
            return data
        except (
            urllib.error.URLError,
            urllib.error.HTTPError,
            http.client.HTTPException,
            TimeoutError,
            OSError,
            json.JSONDecodeError,
            ValueError,
        ) as exc:
            last_err = exc
            if isinstance(exc, urllib.error.HTTPError) and exc.code in (400, 401, 403, 404):
                break
            if attempt < retries:
                time.sleep(attempt * 1.5)
    raise RuntimeError(f"Failed to fetch {url}: {last_err}") from last_err


def _parse_iso_utc(raw: Any) -> datetime | None:
    """Parse ISO-8601 UTC string into timezone-aware UTC datetime."""
    if not isinstance(raw, str) or not raw.strip():
        return None
    s = raw.strip()
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(s)
    except ValueError:
        return None
    if dt.tzinfo is None:
        return dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def resolve_snapshot_time(providers: list[dict[str, Any]], plans: list[dict[str, Any]]) -> str:
    """Derive deterministic snapshot timestamp from upstream scrape timestamps."""
    candidates: list[datetime] = []
    for pr in providers:
        for field in ("last_success_at", "last_scrape_at"):
            dt = _parse_iso_utc(pr.get(field))
            if dt is not None:
                candidates.append(dt)
    if not candidates:
        for p in plans:
            dt = _parse_iso_utc(p.get("updated_at"))
            if dt is not None:
                candidates.append(dt)
    if not candidates:
        return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    latest = max(candidates)
    return latest.strftime("%Y-%m-%d %H:%M UTC")


def _escape_md(text: Any) -> str:
    """Escape pipe characters and normalize whitespace for Markdown table cells."""
    s = str(text if text is not None else "").replace("\r", " ").replace("\n", " ")
    s = " ".join(s.split())
    return s.replace("|", "\\|")


def _fmt_num(val: float) -> str:
    return f"{val:g}"


def _fmt_price(price: Any, currency: str = "USD") -> str:
    if price is None:
        return "—"
    try:
        num = float(price)
    except (TypeError, ValueError):
        return "—"
    cur = (currency or "USD").upper()
    prefix = "$" if cur == "USD" else f"{cur} "
    return f"{prefix}{num:.2f}/月"


def _fmt_price_en(price: Any, currency: str = "USD") -> str:
    if price is None:
        return "—"
    try:
        num = float(price)
    except (TypeError, ValueError):
        return "—"
    cur = (currency or "USD").upper()
    prefix = "$" if cur == "USD" else f"{cur} "
    return f"{prefix}{num:.2f}/mo"


def _fmt_spec(plan: dict[str, Any]) -> str:
    """Format compact CPU / RAM / Disk / Traffic summary."""
    parts: list[str] = []
    cpu = plan.get("cpu")
    if cpu:
        parts.append(f"{_fmt_num(float(cpu))}C")
    mem = plan.get("memory_mb")
    if mem:
        gb = float(mem) / 1024.0
        parts.append(f"{_fmt_num(gb)}G" if gb >= 1 else f"{int(mem)}M")
    disk = plan.get("disk_gb")
    if disk:
        d = float(disk)
        parts.append(f"{_fmt_num(d)}G" if d < 1024 else f"{_fmt_num(d / 1024.0)}T")
    traffic = plan.get("traffic_gb")
    if traffic is not None:
        tr = float(traffic)
        if tr <= 0:
            parts.append("不限流量")
        elif tr < 1024:
            parts.append(f"{_fmt_num(round(tr, 2))}G 流量")
        else:
            parts.append(f"{_fmt_num(round(tr / 1024.0, 2))}T 流量")
    return " / ".join(parts) or "—"


def _provider_url(slug: str) -> str:
    return f"{SITE_URL}/provider/{urllib.parse.quote(slug)}"


def _valid_price(plan: dict[str, Any]) -> float | None:
    raw = plan.get("monthly_price")
    if raw is None:
        return None
    try:
        val = float(raw)
    except (TypeError, ValueError):
        return None
    return val if val > 0 else None


def _sort_plans(plans: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(
        plans,
        key=lambda p: (
            _valid_price(p) is None,
            _valid_price(p) or 0.0,
            str(p.get("provider") or "").lower(),
            str(p.get("name") or ""),
            str(p.get("location") or ""),
        ),
    )


def _line_matches(plan: dict[str, Any], keywords: tuple[str, ...]) -> bool:
    line_text = str(plan.get("line") or "").lower()
    return any(k in line_text for k in keywords)


def _is_residential(plan: dict[str, Any]) -> bool:
    hay = f"{plan.get('line') or ''} {plan.get('name') or ''}".lower()
    return any(k in hay for k in ("isp", "住宅", "原生", "家宽"))


def _is_budget_us_eu(plan: dict[str, Any]) -> bool:
    price = _valid_price(plan)
    if price is None or price > 3.5:
        return False
    region = str(plan.get("region") or "").lower()
    loc = str(plan.get("location") or "").lower()
    line = str(plan.get("line") or "").lower()
    if any(k in region for k in ("北美", "欧洲", "us", "eu")):
        return True
    if any(k in loc for k in ("usa", "la", "ny", "multiple", "德国", "英国", "美国")):
        return True
    return "普通线路" in line


def compute_summary_metrics(
    providers_data: dict[str, Any],
    plans_data: dict[str, Any],
) -> dict[str, Any]:
    """Compute unified summary metrics used across LIVE-STOCK.md and READMEs."""
    providers = [p for p in providers_data.get("items", []) if isinstance(p, dict)]
    enabled_providers = [p for p in providers if p.get("enabled", True)]
    plans = [p for p in plans_data.get("items", []) if isinstance(p, dict) and p.get("in_stock", True)]

    all_total = int(plans_data.get("all_total") or sum(int(p.get("plan_count") or 0) for p in providers))
    in_stock_total = int(plans_data.get("total") or len(plans))

    valid_prices = [v for p in plans if (v := _valid_price(p)) is not None]
    min_price = min(valid_prices) if valid_prices else None

    return {
        "provider_count": len(enabled_providers) or len(providers),
        "all_total": all_total,
        "in_stock_total": in_stock_total,
        "min_price": min_price,
        "snapshot_time": resolve_snapshot_time(providers, plans),
        "cn2_gia_count": sum(1 for p in plans if _line_matches(p, ("cn2 gia",))),
        "as9929_count": sum(1 for p in plans if _line_matches(p, ("9929",))),
        "cmin2_count": sum(1 for p in plans if _line_matches(p, ("cmin2",))),
        "as4837_count": sum(1 for p in plans if _line_matches(p, ("4837",))),
        "cn2_count": sum(1 for p in plans if _line_matches(p, ("cn2",))),
        "residential_count": sum(1 for p in plans if _is_residential(p)),
    }


def _render_plan_table(plans: list[dict[str, Any]], limit: int | None = None) -> list[str]:
    rows = plans[:limit] if limit is not None else plans
    if not rows:
        return ["_当前暂无符合条件的在售套餐。_"]
    lines = [
        "| # | 商家 | 套餐名称 | 机房 / 地区 | 配置 (CPU/内存/盘/流量) | 线路 | 折算月价 | 周期 |",
        "| :---: | :--- | :--- | :--- | :--- | :--- | ---: | :--- |",
    ]
    for idx, p in enumerate(rows, start=1):
        prov = str(p.get("provider") or "").strip()
        prov_link = f"[{_escape_md(prov.upper())}]({_provider_url(prov)})" if prov else "—"
        name = _escape_md(p.get("name") or "—")
        loc_parts = [str(p.get("location") or "").strip(), str(p.get("region") or "").strip()]
        loc = _escape_md(" · ".join(x for x in loc_parts if x) or "—")
        spec = _escape_md(_fmt_spec(p))
        line = _escape_md(p.get("line") or "—")
        price = _fmt_price(p.get("monthly_price"), str(p.get("currency") or "USD"))
        cycle = _escape_md(p.get("billing_cycle") or "—")
        lines.append(f"| {idx} | {prov_link} | {name} | {loc} | {spec} | {line} | **{price}** | {cycle} |")
    return lines


def generate_live_stock_markdown(
    providers_data: dict[str, Any],
    plans_data: dict[str, Any],
) -> str:
    """Render full LIVE-STOCK.md content from API payloads."""
    providers = [p for p in providers_data.get("items", []) if isinstance(p, dict)]
    plans = [p for p in plans_data.get("items", []) if isinstance(p, dict) and p.get("in_stock", True)]
    metrics = compute_summary_metrics(providers_data, plans_data)

    # Index plans by provider lowercase name for min price & curated showcase
    plans_by_provider: dict[str, list[dict[str, Any]]] = {}
    for p in plans:
        prov = str(p.get("provider") or "").strip().lower()
        if prov:
            plans_by_provider.setdefault(prov, []).append(p)
    for prov_plans in plans_by_provider.values():
        prov_plans.sort(key=lambda x: (_valid_price(x) is None, _valid_price(x) or 0.0, str(x.get("name") or "")))

    min_price_str = f"${metrics['min_price']:.2f}/月" if metrics["min_price"] is not None else "—"

    out: list[str] = [
        "# VPS 雷达实时有货库存排行榜与线路清单（Live Stock）",
        "",
        "[简体中文指南](./README.md) | [English README](./README.en.md) | [在线实时看板](https://vps.roveyy.com/)",
        "",
        f"> ⏱️ **最近数据快照**：`{metrics['snapshot_time']}`（由 GitHub Actions 每天 `00:00 UTC` 自动拉取 `https://vps.roveyy.com/api/plans?in_stock=true&limit=1500` 与 `/api/providers` 生成）  ",
        f"> 📊 **全站实时规模**：监控 **{metrics['provider_count']}** 家商家 · 收录 **{metrics['all_total']:,}** 款套餐 · 当前在售 **{metrics['in_stock_total']:,}** 款 · 最低折算月价 **{min_price_str}**  ",
        "> 🔔 **秒级补货订阅**：[TG 性价比频道 @vps_leida](https://t.me/vps_leida) · [一对一私信 Bot @vps_roveyy_bot](https://t.me/vps_roveyy_bot) · [RSS 订阅源](https://vps.roveyy.com/rss.xml) · [IP 纯净度检测](https://vps.roveyy.com/#/ip)",
        "",
        "---",
        "",
        "## 一、全部监控商家实时库存总览",
        "",
        "> 点击商家名称即可直达 `vps.roveyy.com` 查看该商家完整参数、可用优惠码、近 30 天补货记录与购买入口（部分商家链接含联盟推广参数）。",
        "",
        "| 商家 (Provider) | 总收录 | 当前在售 | 最低在售月价 | 抓取通道 | 巡检状态 | 专题指南 |",
        "| :--- | ---: | ---: | ---: | :---: | :---: | :--- |",
    ]

    providers_sorted = sorted(
        providers,
        key=lambda pr: (-int(pr.get("in_stock_count") or 0), str(pr.get("name") or "").lower()),
    )
    for pr in providers_sorted:
        slug = str(pr.get("name") or "").strip()
        disp = _escape_md(pr.get("display_name") or slug.upper())
        total_cnt = int(pr.get("plan_count") or 0)
        stock_cnt = int(pr.get("in_stock_count") or 0)
        prov_plans = plans_by_provider.get(slug.lower(), [])
        min_p = min((v for x in prov_plans if (v := _valid_price(x)) is not None), default=None)
        min_str = f"**${min_p:.2f}/月**" if min_p is not None else "—"
        channel = _escape_md(pr.get("channel") or "—")
        failures = int(pr.get("consecutive_failures") or 0)
        status = "🟢 正常" if failures == 0 else "🟡 重试中（保留缓存）"
        guide_rel = PROVIDER_GUIDE_LINKS.get(slug.lower())
        guide_cell = f"[选机指南]({guide_rel})" if guide_rel else "—"
        out.append(
            f"| [{disp}]({_provider_url(slug)}) (`{slug}`) | {total_cnt} | {stock_cnt} | {min_str} | `{channel}` | {status} | {guide_cell} |"
        )

    # Section 2: Global Top 25 Cheapest In-Stock
    cheapest_all = _sort_plans([p for p in plans if _valid_price(p) is not None])
    out.extend([
        "",
        "---",
        "",
        "## 二、全库高性价比有货排行榜 Top 25（按折算月价从低到高）",
        "",
        "> 说明：所有年付/季付/半年付套餐均已统一折算为**月均价（USD）**，方便直接横向比价。",
        "",
        *_render_plan_table(cheapest_all, limit=25),
    ])

    # Section 3: Curated T0/T1 Mainstream Providers
    curated_rows: list[dict[str, Any]] = []
    for prov_slug in CORE_PROVIDERS:
        curated_rows.extend(plans_by_provider.get(prov_slug, [])[:4])
    curated_rows = _sort_plans(curated_rows)
    out.extend([
        "",
        "---",
        "",
        "## 三、口碑主力商家（T0 / T1）精选在售榜",
        "",
        "> 聚焦社区长期口碑与续费稳定性较高的核心商家（搬瓦工、DMIT、RackNerd、ZgoVPS、LisaHost、CloudCone、绿云、V.PS、VMISS），每家选取当前在售最低价代表款。",
        "",
        *_render_plan_table(curated_rows, limit=30),
    ])

    # Section 4: Categorized by Route / Use Case
    categories: list[tuple[str, str, list[dict[str, Any]], int]] = [
        (
            "4.1 CN2 GIA 精品回国路线（电信主力 / 晚高峰极稳）",
            f"共 **{metrics['cn2_gia_count']}** 款在售 · 👉 [查看 CN2 GIA 专页]({SITE_URL}/lines/cn2-gia)",
            _sort_plans([p for p in plans if _line_matches(p, ("cn2 gia",))]),
            15,
        ),
        (
            "4.2 AS9929 联通精品路线（三网高性价比优化）",
            f"共 **{metrics['as9929_count']}** 款在售 · 👉 [查看 AS9929 专页]({SITE_URL}/lines/9929)",
            _sort_plans([p for p in plans if _line_matches(p, ("9929",))]),
            15,
        ),
        (
            "4.3 CMIN2 移动精品路线（移动国际高端回国通道）",
            f"共 **{metrics['cmin2_count']}** 款在售 · 👉 [查看 CMIN2 专页]({SITE_URL}/lines/cmin2)",
            _sort_plans([p for p in plans if _line_matches(p, ("cmin2",))]),
            15,
        ),
        (
            "4.4 AS4837 联通大带宽路线（大流量性价比）",
            f"共 **{metrics['as4837_count']}** 款在售 · 👉 [查看 AS4837 专页]({SITE_URL}/lines/4837)",
            _sort_plans([p for p in plans if _line_matches(p, ("4837",))]),
            15,
        ),
        (
            "4.5 双 ISP / 住宅原生 IP（跨境电商、流媒体与高纯净度需求）",
            f"共 **{metrics['residential_count']}** 款在售 · 👉 [IP 纯净度免费检测]({SITE_URL}/#/ip) · [丽萨主机专题](./guides/lisahost-vps-guide.md)",
            _sort_plans([p for p in plans if _is_residential(p)]),
            20,
        ),
        (
            "4.6 欧美超低价入门款（月均 ≤ $3.50，练手 / 探针 / 轻量服务）",
            f"👉 [美国机房实时库存]({SITE_URL}/regions/us) · [欧洲机房实时库存]({SITE_URL}/regions/eu) · [RackNerd 专题](./guides/racknerd-vps-guide.md)",
            _sort_plans([p for p in plans if _is_budget_us_eu(p)]),
            20,
        ),
    ]

    out.extend([
        "",
        "---",
        "",
        "## 四、按回国优化线路与场景分类清单",
    ])
    for title, subtitle, rows, max_rows in categories:
        out.extend([
            "",
            f"### {title}",
            "",
            subtitle,
            "",
            *_render_plan_table(rows, limit=max_rows),
        ])

    out.extend([
        "",
        "---",
        "",
        "## 五、自建与本地更新说明",
        "",
        "- 本页面由 [`scripts/generate_live_stock.py`](./scripts/generate_live_stock.py) 零依赖脚本自动生成（仅使用 Python 标准库）。",
        f"- 实时全量库存筛选、历史补货趋势与免费 IP 纯净度检测请访问 **[VPS 雷达 ({SITE_URL})]({SITE_URL}/)**。",
        "- 想只盯特定商家或预算？可使用仓库自带的 [`scripts/rss_restock_notifier.py`](./scripts/rss_restock_notifier.py) 定时监听 `https://vps.roveyy.com/rss.xml`。",
        "",
    ])
    return "\n".join(out)


def build_zh_stats_block(metrics: dict[str, Any]) -> str:
    min_str = f"${metrics['min_price']:.2f}/月" if metrics["min_price"] is not None else "—"
    return "\n".join([
        STATS_START,
        f"> 📊 **实时库存快照**（自动同步于 `{metrics['snapshot_time']}`）：当前实时监控 **{metrics['provider_count']}** 家商家、**{metrics['all_total']:,}** 款套餐，其中 **{metrics['in_stock_total']:,}** 款在售（最低折算 **{min_str}**；CN2 GIA 在售 **{metrics['cn2_gia_count']}** 款 / AS9929 **{metrics['as9929_count']}** 款 / CMIN2 **{metrics['cmin2_count']}** 款 / 双 ISP 住宅 **{metrics['residential_count']}** 款）",
        "> 👉 查看今日完整在售排行与线路分类清单：[**LIVE-STOCK.md（每日 UTC 00:00 自动更新）**](./LIVE-STOCK.md)",
        STATS_END,
    ])


def build_en_stats_block(metrics: dict[str, Any]) -> str:
    min_str = f"${metrics['min_price']:.2f}/mo" if metrics["min_price"] is not None else "—"
    return "\n".join([
        STATS_START,
        f"> 📊 **Live Inventory Snapshot** (synced `{metrics['snapshot_time']}`): Tracking **{metrics['provider_count']}** providers and **{metrics['all_total']:,}** VPS plans, with **{metrics['in_stock_total']:,}** currently in stock (starting from **{min_str}**; CN2 GIA: **{metrics['cn2_gia_count']}** / AS9929: **{metrics['as9929_count']}** / CMIN2: **{metrics['cmin2_count']}** / Dual-ISP Residential: **{metrics['residential_count']}**)",
        "> 👉 Browse today's full ranked in-stock tables: [**LIVE-STOCK.md (Auto-updated daily at 00:00 UTC)**](./LIVE-STOCK.md)",
        STATS_END,
    ])


def update_readme_content(text: str, metrics: dict[str, Any], lang: str) -> str:
    """Update dynamic live stats block and provider counts in README text."""
    block = build_zh_stats_block(metrics) if lang == "zh" else build_en_stats_block(metrics)
    pattern = re.compile(
        re.escape(STATS_START) + r".*?" + re.escape(STATS_END),
        flags=re.DOTALL,
    )
    updated = pattern.sub(lambda _m: block, text, count=1)

    count = str(metrics["provider_count"])
    if lang == "zh":
        updated = re.sub(r"实时监控 \d+ 家商家", f"实时监控 {count} 家商家", updated)
        updated = re.sub(r"覆盖 \d+ 家热门 VPS 商家", f"覆盖 {count} 家热门 VPS 商家", updated)
        updated = re.sub(r"附 \*\*\d+ 家热门商家", f"附 **{count} 家热门商家", updated)
    else:
        updated = re.sub(r"across \*\*\d+ VPS providers\*\*", f"across **{count} VPS providers**", updated)
        updated = re.sub(r"Monitoring \*\*\d+ VPS providers\*\*", f"Monitoring **{count} VPS providers**", updated)
        updated = re.sub(r"All \d+ providers below", f"All {count} providers below", updated)
    return updated


def write_if_changed(path: Path, new_content: str, dry_run: bool) -> bool:
    """Write UTF-8 LF text if content differs; returns True when changed."""
    normalized = new_content.rstrip("\n") + "\n"
    existing = path.read_text(encoding="utf-8") if path.is_file() else None
    if existing == normalized:
        return False
    if not dry_run:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(normalized, encoding="utf-8", newline="\n")
    return True


def build_parser() -> argparse.ArgumentParser:
    root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(
        description="Fetch live VPS stock from vps.roveyy.com API and update LIVE-STOCK.md & README stats."
    )
    parser.add_argument("--plans-url", default=DEFAULT_PLANS_URL, help="In-stock plans API URL")
    parser.add_argument("--providers-url", default=DEFAULT_PROVIDERS_URL, help="Providers API URL")
    parser.add_argument("--output", default=str(root / "LIVE-STOCK.md"), help="Output path for LIVE-STOCK.md")
    parser.add_argument("--readme", default=str(root / "README.md"), help="Path to Chinese README.md")
    parser.add_argument("--readme-en", default=str(root / "README.en.md"), help="Path to English README.en.md")
    parser.add_argument("--timeout", type=int, default=30, help="HTTP request timeout in seconds")
    parser.add_argument("--dry-run", action="store_true", help="Fetch and render without writing files")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    try:
        providers_data = fetch_json(args.providers_url, timeout=args.timeout)
        plans_data = fetch_json(args.plans_url, timeout=args.timeout)
    except RuntimeError as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1

    metrics = compute_summary_metrics(providers_data, plans_data)
    live_md = generate_live_stock_markdown(providers_data, plans_data)

    out_path = Path(args.output)
    live_changed = write_if_changed(out_path, live_md, dry_run=args.dry_run)

    readme_changed = False
    readme_path = Path(args.readme)
    if readme_path.is_file():
        old_zh = readme_path.read_text(encoding="utf-8")
        new_zh = update_readme_content(old_zh, metrics, lang="zh")
        readme_changed = write_if_changed(readme_path, new_zh, dry_run=args.dry_run)

    readme_en_changed = False
    readme_en_path = Path(args.readme_en)
    if readme_en_path.is_file():
        old_en = readme_en_path.read_text(encoding="utf-8")
        new_en = update_readme_content(old_en, metrics, lang="en")
        readme_en_changed = write_if_changed(readme_en_path, new_en, dry_run=args.dry_run)

    mode = "DRY-RUN" if args.dry_run else "WRITE"
    min_str = f"${metrics['min_price']:.2f}/mo" if metrics["min_price"] is not None else "N/A"
    print(
        f"[{mode}] snapshot={metrics['snapshot_time']} providers={metrics['provider_count']} "
        f"all_plans={metrics['all_total']} in_stock={metrics['in_stock_total']} min_price={min_str}"
    )
    print(
        f"[{mode}] changed: LIVE-STOCK.md={live_changed}, "
        f"README.md={readme_changed}, README.en.md={readme_en_changed}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
