"""خادم موقع كاتلوج Hay Day + استقبال الطلبات وإرسالها لتيليقرام."""

from __future__ import annotations

import json
import logging
import os
import secrets
import time
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from . import catalog, telegram
from .models import OrderCreate

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
logger = logging.getLogger("hayday_shop")

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
IMAGES_MANIFEST = STATIC_DIR / "images" / "products" / "manifest.json"

app = FastAPI(title="Hay Day Shop", docs_url=None, redoc_url=None)

_image_cache: tuple[float, dict[str, str]] | None = None


def product_images() -> dict[str, str]:
    """خريطة معرّف المنتج -> رابط صورته من manifest.json (تُحدَّث تلقائياً)."""
    global _image_cache
    try:
        mtime = IMAGES_MANIFEST.stat().st_mtime
    except OSError:
        return {}

    if _image_cache is None or _image_cache[0] != mtime:
        try:
            raw = json.loads(IMAGES_MANIFEST.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {}
        images = {
            str(key): f"/static/images/products/{value}"
            for key, value in raw.items()
            if isinstance(value, str)
            and value
            and "/" not in value
            and "\\" not in value
        }
        _image_cache = (mtime, images)

    return _image_cache[1]

# حد بسيط لمنع الإغراق: 5 طلبات كل 10 دقائق لكل IP
_RATE_LIMIT = 5
_RATE_WINDOW = 600
_recent: dict[str, list[float]] = {}


def _rate_limited(ip: str) -> bool:
    now = time.monotonic()
    hits = [t for t in _recent.get(ip, []) if now - t < _RATE_WINDOW]
    hits.append(now)
    _recent[ip] = hits
    return len(hits) > _RATE_LIMIT


@app.get("/api/catalog")
def read_catalog() -> dict:
    images = product_images()
    return {
        "shop_name": os.getenv("SHOP_NAME", "Hay Day Levi"),
        "owner_contact": os.getenv("OWNER_CONTACT", "@Levi1m"),
        "contact_type": "telegram",
        "configured": telegram.is_configured(),
        "categories": catalog.CATEGORIES,
        "products": [
            {**product, "image": images.get(product["id"], "")}
            for product in catalog.PRODUCTS
        ],
    }


@app.post("/api/orders")
async def create_order(payload: OrderCreate, request: Request) -> dict:
    # مصيدة البوتات: الحقل المخفي لازم يبقى فاضي
    if payload.website:
        raise HTTPException(status_code=400, detail="طلب غير صالح.")

    ip = request.client.host if request.client else "unknown"
    if _rate_limited(ip):
        raise HTTPException(
            status_code=429,
            detail="كثرت الطلبات. انتظر شوي ثم حاول مرة ثانية.",
        )

    # التحقق من يوزر تيليقرام (@username)
    contact = payload.contact.strip()
    if not (contact.startswith("@") and 4 <= len(contact) <= 33 and contact[1:].replace("_","").isalnum()):
        raise HTTPException(
            status_code=422,
            detail="اكتب يوزر التيليقرام بشكل صحيح مثل @username",
        )

    # دمج العناصر المتكررة والتحقق من وجودها في الكاتلوج
    merged: dict[str, int] = {}
    for item in payload.items:
        if item.id not in catalog.PRODUCT_BY_ID:
            raise HTTPException(
                status_code=422,
                detail=f"عنصر غير معروف: {item.id}",
            )
        merged[item.id] = min(999, merged.get(item.id, 0) + item.quantity)

    order_id = "HD-" + secrets.token_hex(3).upper()
    lines = [
        (
            catalog.PRODUCT_BY_ID[product_id]["emoji"],
            catalog.PRODUCT_BY_ID[product_id]["name"],
            quantity,
        )
        for product_id, quantity in merged.items()
    ]
    message = telegram.format_order(
        order_id=order_id,
        name=payload.name,
        contact=contact,
        notes=payload.notes,
        items=lines,
    )

    if not telegram.is_configured():
        logger.error("Order %s rejected: Telegram is not configured", order_id)
        raise HTTPException(
            status_code=503,
            detail="استقبال الطلبات غير مفعّل حالياً. تواصل معنا مباشرة.",
        )

    images = product_images()
    photo_items = [
        (
            catalog.PRODUCT_BY_ID[product_id]["emoji"],
            catalog.PRODUCT_BY_ID[product_id]["name"],
            quantity,
            images.get(product_id, ""),
        )
        for product_id, quantity in merged.items()
    ]

    try:
        # أرسل تفاصيل الطلب كنص دائماً، ثم أرفق صور المنتجات (إن وُجدت) بدون كابشن طويل.
        await telegram.send_message(message)
        if photo_items and any(img for _, _, _, img in photo_items):
            try:
                await telegram.send_order_photos(photo_items, caption="")
            except Exception:
                logger.exception("Photo send failed for %s (text already sent)", order_id)
    except telegram.TelegramError:
        raise HTTPException(
            status_code=502,
            detail="تعذّر إرسال الطلب. حاول مرة ثانية بعد قليل.",
        )

    logger.info("Order %s received (%s items)", order_id, len(lines))
    return {"order_id": order_id, "items": len(lines)}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
