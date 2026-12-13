"""إرسال الطلبات إلى بوت تيليقرام.

التوكن ومعرف المحادثة يُقرآن من متغيرات البيئة فقط، ولا يظهران في الواجهة.
"""

from __future__ import annotations

import html
import logging
import os
from datetime import datetime, timezone

import httpx

logger = logging.getLogger("hayday_shop.telegram")


class TelegramNotConfigured(Exception):
    """لم يتم ضبط توكن البوت أو معرف المحادثة."""


class TelegramError(Exception):
    """فشل إرسال الرسالة إلى تيليقرام."""


def _config() -> tuple[str, str]:
    return (
        os.getenv("TELEGRAM_BOT_TOKEN", "").strip(),
        os.getenv("TELEGRAM_CHAT_ID", "").strip(),
    )


def is_configured() -> bool:
    token, chat_id = _config()
    if os.getenv("TELEGRAM_MOCK", "") == "1":
        return True
    return bool(token and chat_id)


def format_order(
    order_id: str,
    name: str,
    contact: str,
    notes: str,
    items: list[tuple[str, str, int]],
) -> str:
    """تجهيز نص الرسالة. items = [(emoji, اسم المنتج, الكمية)]."""
    total_pieces = sum(quantity for _, _, quantity in items)
    lines = [
        "🛒 <b>طلب جديد</b> — <code>{}</code>".format(html.escape(order_id)),
        "",
        "👤 الاسم: {}".format(html.escape(name)),
        "📞 التواصل: {}".format(html.escape(contact)),
    ]
    if notes:
        lines.append("📝 ملاحظات: {}".format(html.escape(notes)))

    lines += ["", "📦 <b>العناصر ({}):</b>".format(len(items))]
    for emoji, product_name, quantity in items:
        lines.append(
            "• {} {} × {}".format(emoji, html.escape(product_name), quantity)
        )

    lines += [
        "",
        "──────────",
        "🔢 إجمالي القطع: {}".format(total_pieces),
        "🕒 {}".format(
            datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        ),
    ]
    return "\n".join(lines)


async def send_message(text: str) -> None:
    """إرسال رسالة نصية إلى محادثة البوت."""
    if os.getenv("TELEGRAM_MOCK", "") == "1":
        logger.info("TELEGRAM_MOCK order:\n%s", text)
        return

    token, chat_id = _config()
    if not token or not chat_id:
        raise TelegramNotConfigured

    api_base = os.getenv("TELEGRAM_API_BASE", "https://api.telegram.org").rstrip("/")
    url = f"{api_base}/bot{token}/sendMessage"

    try:
        async with httpx.AsyncClient(timeout=15) as client:
            response = await client.post(
                url,
                json={
                    "chat_id": chat_id,
                    "text": text,
                    "parse_mode": "HTML",
                    "disable_web_page_preview": True,
                },
            )
    except httpx.HTTPError as exc:
        logger.error("Telegram request failed: %s", exc)
        raise TelegramError from exc

    if response.status_code != 200:
        logger.error(
            "Telegram rejected message (%s): %s",
            response.status_code,
            response.text[:500],
        )
        raise TelegramError
