#!/usr/bin/env python3
"""VPS 雷达 RSS 补货监控推送脚本（零第三方依赖，仅使用 Python 标准库）。

功能：
1. 轮询 https://vps.roveyy.com/rss.xml 获取最新 VPS 补货事件；
2. 支持按商家（--providers）、关键词（--keywords）、月价上限（--max-price）过滤；
3. 使用本地 JSON 状态文件对已推送事件 guid 去重，避免重复告警；
4. 支持推送到 Telegram Bot、Discord、飞书、企业微信、钉钉、Bark 或任意通用 JSON Webhook（支持环境变量，严禁硬编码密钥）；
5. 默认消息模板附带清晰的 Powered by VPS 雷达 (https://vps.roveyy.com) 与 @vps_leida 来源归因回链。

使用示例：
  python scripts/rss_restock_notifier.py --providers DMIT,BANDWAGONHOST --max-price 30 --once --dry-run
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

SITE_URL = "https://vps.roveyy.com"
DEFAULT_RSS_URL = f"{SITE_URL}/rss.xml"
ATTRIBUTION_LINE = f"Powered by VPS 雷达 ({SITE_URL}) · 频道 @vps_leida"
DEFAULT_STATE_FILE = Path.home() / ".vps_radar_rss_state.json"
SUPPORTED_WEBHOOK_FORMATS = ("auto", "generic", "discord", "feishu", "dingtalk", "wecom", "bark")
_PRICE_RE = re.compile(r"\$\s*([0-9]+(?:\.[0-9]+)?)")
_MAX_SEEN_GUIDS = 500


def fetch_rss_items(rss_url: str, timeout: int = 30) -> list[dict[str, str]]:
    """抓取并解析 RSS 2.0 频道条目，返回标准化字典列表。"""
    req = urllib.request.Request(
        rss_url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; VPSRadarRSS/1.0)"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw_xml = resp.read()

    root = ET.fromstring(raw_xml)
    items: list[dict[str, str]] = []
    for node in root.findall("./channel/item"):
        title = (node.findtext("title") or "").strip()
        link = (node.findtext("link") or "").strip()
        guid = (node.findtext("guid") or link or title).strip()
        pub_date = (node.findtext("pubDate") or "").strip()
        description = (node.findtext("description") or "").strip()
        if not title and not guid:
            continue
        items.append(
            {
                "guid": guid,
                "title": title,
                "link": link,
                "pub_date": pub_date,
                "description": description,
            }
        )
    return items


def extract_price(text: str) -> float | None:
    """从 RSS 标题或描述中提取首个美元价格数值，未匹配返回 None。"""
    m = _PRICE_RE.search(text or "")
    if not m:
        return None
    try:
        return float(m.group(1))
    except ValueError:
        return None


def match_item(
    item: dict[str, str],
    providers: list[str],
    keywords: list[str],
    max_price: float | None,
) -> bool:
    """判断单条补货记录是否命中商家、关键词与月价上限条件。"""
    haystack = f"{item.get('title', '')} {item.get('description', '')}".lower()

    if providers:
        # 标题常规格式为 "[补货] DMIT - ..."，同时兼容描述里的 "商家: DMIT"
        if not any(p in haystack for p in providers):
            return False

    if keywords:
        if not any(k in haystack for k in keywords):
            return False

    if max_price is not None:
        price = extract_price(item.get("title", "")) or extract_price(item.get("description", ""))
        if price is not None and price > max_price:
            return False

    return True


def load_seen_guids(state_file: Path) -> list[str]:
    """读取已推送的 guid 列表（保留时间顺序用于截断）。"""
    if not state_file.is_file():
        return []
    try:
        data = json.loads(state_file.read_text(encoding="utf-8"))
        guids = data.get("seen_guids", [])
        return [str(g) for g in guids] if isinstance(guids, list) else []
    except (OSError, json.JSONDecodeError):
        return []


def save_seen_guids(state_file: Path, seen_guids: list[str]) -> None:
    """将已推送 guid 持久化到本地状态文件，最多保留最近 500 条。"""
    state_file.parent.mkdir(parents=True, exist_ok=True)
    trimmed = seen_guids[-_MAX_SEEN_GUIDS:]
    payload = {"seen_guids": trimmed}
    state_file.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def post_json(url: str, body: dict[str, Any], timeout: int = 15) -> None:
    """发送 HTTP POST JSON 请求。"""
    data = json.dumps(body, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": f"Mozilla/5.0 (compatible; VPSRadarRSS/1.0; +{SITE_URL})",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        if resp.status >= 400:
            raise RuntimeError(f"HTTP {resp.status}")


def detect_webhook_format(webhook_url: str) -> str:
    """根据 Webhook 域名自动识别目标平台消息格式，避免群机器人校验失败。"""
    host = urllib.parse.urlparse(webhook_url).netloc.lower()
    if host in ("discord.com", "discordapp.com") or host.endswith(".discord.com"):
        return "discord"
    if host in ("open.feishu.cn", "open.larksuite.com"):
        return "feishu"
    if host == "oapi.dingtalk.com":
        return "dingtalk"
    if host == "qyapi.weixin.qq.com":
        return "wecom"
    if host == "api.day.app":
        return "bark"
    return "generic"


def build_webhook_payload(
    item: dict[str, str],
    text: str,
    webhook_format: str = "generic",
) -> dict[str, Any]:
    """按目标 Webhook 平台协议构造 JSON 载荷（均保留 VPS 雷达来源归因）。"""
    fmt = (webhook_format or "generic").strip().lower()
    link = item.get("link", "").strip() or SITE_URL

    if fmt == "discord":
        # Discord Webhook text content limit is 2000 characters.
        return {"content": text[:1990]}

    if fmt == "feishu":
        return {
            "msg_type": "text",
            "content": {"text": text},
        }

    if fmt in ("dingtalk", "wecom"):
        return {
            "msgtype": "text",
            "text": {"content": text},
        }

    if fmt == "bark":
        body_parts = [p for p in (item.get("description", "").strip(), ATTRIBUTION_LINE) if p]
        return {
            "title": item.get("title", "VPS 补货提醒"),
            "body": "\n".join(body_parts),
            "url": link,
            "group": "VPS雷达",
        }

    return {
        "title": item.get("title", ""),
        "description": item.get("description", ""),
        "link": link,
        "pub_date": item.get("pub_date", ""),
        "text": text,
        "source": f"VPS 雷达 ({SITE_URL})",
        "telegram_channel": "@vps_leida",
    }


def format_message(item: dict[str, str]) -> str:
    """格式化推送消息文本，并默认附带 VPS 雷达归因回链。"""
    link = item.get("link", "").strip() or SITE_URL
    lines = [
        item.get("title", "VPS 补货提醒"),
        item.get("description", ""),
        f"详情页: {link}",
    ]
    if item.get("pub_date"):
        lines.append(f"时间: {item['pub_date']}")
    lines.append(ATTRIBUTION_LINE)
    return "\n".join(line for line in lines if line)


def dispatch_notification(
    item: dict[str, str],
    tg_token: str,
    tg_chat_id: str,
    webhook_url: str,
    dry_run: bool,
    webhook_format: str = "auto",
) -> None:
    """将命中的补货记录发送到配置的通知通道。"""
    text = format_message(item)
    resolved_fmt = (
        detect_webhook_format(webhook_url)
        if webhook_url and webhook_format == "auto"
        else webhook_format
    )
    if dry_run:
        fmt_hint = f" [webhook={resolved_fmt}]" if webhook_url else ""
        print(f"[DRY-RUN]{fmt_hint} {text}\n{'-' * 40}")
        return

    sent = False
    if tg_token and tg_chat_id:
        tg_api = f"https://api.telegram.org/bot{tg_token}/sendMessage"
        post_json(
            tg_api,
            {
                "chat_id": tg_chat_id,
                "text": text,
                "disable_web_page_preview": True,
            },
        )
        sent = True

    if webhook_url:
        if not webhook_url.startswith(("https://", "http://")):
            raise ValueError("Webhook URL 必须以 http:// 或 https:// 开头")
        payload = build_webhook_payload(item, text=text, webhook_format=resolved_fmt)
        post_json(webhook_url, payload)
        sent = True

    if not sent:
        print(f"[MATCH] {text}\n{'-' * 40}")


def run_once(args: argparse.Namespace) -> int:
    """执行单轮抓取、过滤与推送，返回本轮新命中条数。"""
    items = fetch_rss_items(args.rss_url, timeout=args.timeout)
    seen_list = load_seen_guids(Path(args.state_file))
    seen_set = set(seen_list)

    providers = [s.strip().lower() for s in args.providers.split(",") if s.strip()]
    keywords = [s.strip().lower() for s in args.keywords.split(",") if s.strip()]

    matched_new: list[dict[str, str]] = []
    # 倒序处理，按从旧到新的顺序推送
    for item in reversed(items):
        guid = item["guid"]
        if guid in seen_set:
            continue
        if match_item(item, providers, keywords, args.max_price):
            matched_new.append(item)

    for item in matched_new:
        dispatch_notification(
            item=item,
            tg_token=args.tg_token,
            tg_chat_id=args.tg_chat_id,
            webhook_url=args.webhook,
            dry_run=args.dry_run,
            webhook_format=args.webhook_format,
        )
        if not args.dry_run:
            seen_list.append(item["guid"])
            seen_set.add(item["guid"])

    if not args.dry_run and matched_new:
        save_seen_guids(Path(args.state_file), seen_list)

    print(
        f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] "
        f"共读取 {len(items)} 条 RSS，本轮新命中 {len(matched_new)} 条。"
    )
    return len(matched_new)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="订阅 VPS 雷达 (/rss.xml) 并在命中指定商家/线路/预算时自动推送提醒。"
    )
    parser.add_argument("--rss-url", default=DEFAULT_RSS_URL, help=f"RSS 地址（默认 {DEFAULT_RSS_URL}）")
    parser.add_argument("--providers", default="", help="按商家过滤，逗号分隔，如 DMIT,BANDWAGONHOST")
    parser.add_argument("--keywords", default="", help="按关键词过滤，逗号分隔，如 CN2,HKG,MINI")
    parser.add_argument("--max-price", type=float, default=None, help="月价上限（美元），如 30")
    parser.add_argument("--state-file", default=str(DEFAULT_STATE_FILE), help="去重状态文件路径")
    parser.add_argument("--tg-token", default=os.getenv("TG_BOT_TOKEN", ""), help="Telegram Bot Token（默认读取 TG_BOT_TOKEN）")
    parser.add_argument("--tg-chat-id", default=os.getenv("TG_CHAT_ID", ""), help="Telegram Chat ID（默认读取 TG_CHAT_ID）")
    parser.add_argument("--webhook", default=os.getenv("NOTIFY_WEBHOOK_URL", ""), help="群机器人或通用 JSON Webhook 地址（默认读取 NOTIFY_WEBHOOK_URL）")
    parser.add_argument(
        "--webhook-format",
        choices=SUPPORTED_WEBHOOK_FORMATS,
        default=os.getenv("NOTIFY_WEBHOOK_FORMAT", "auto"),
        help="Webhook 载荷格式（默认 auto 自动识别 discord/feishu/dingtalk/wecom/bark/generic）",
    )
    parser.add_argument("--interval", type=int, default=60, help="循环轮询间隔秒数（默认 60）")
    parser.add_argument("--timeout", type=int, default=30, help="HTTP 请求超时秒数（默认 30）")
    parser.add_argument("--once", action="store_true", help="仅执行一次后退出（适合 crontab / GitHub Actions）")
    parser.add_argument("--dry-run", action="store_true", help="仅打印命中条目，不发实际推送也不写状态文件")
    return parser


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except OSError:
                pass

    parser = build_parser()
    args = parser.parse_args()

    while True:
        try:
            run_once(args)
        except (urllib.error.URLError, ET.ParseError, TimeoutError, OSError, RuntimeError, ValueError) as exc:
            print(f"[WARN] 本轮执行失败: {exc}", file=sys.stderr)
            if args.once:
                return 1
        if args.once:
            break
        time.sleep(max(10, args.interval))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
