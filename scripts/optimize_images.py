"""تحسين صور المنتجات: قص الفراغ الشفاف، تصغير الحجم، وتحويلها إلى WebP.

الاستخدام:  python scripts/optimize_images.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import Image

BASE_DIR = Path(__file__).resolve().parent.parent
OUT_DIR = BASE_DIR / "app" / "static" / "images" / "products"
MANIFEST = OUT_DIR / "manifest.json"

MAX_SIZE = 192
QUALITY = 88
PADDING = 2


def optimize(source: Path, target: Path) -> bool:
    try:
        image = Image.open(source)
    except Exception as exc:  # noqa: BLE001
        print(f"  SKIP {source.name}: {exc}")
        return False

    if (
        source.suffix.lower() == ".webp"
        and max(image.size) <= MAX_SIZE
        and source.stat().st_size <= 60_000
    ):
        return False

    image = image.convert("RGBA")

    # قص الفراغ الشفاف حول المنتج
    alpha = image.getchannel("A")
    bbox = alpha.getbbox() if alpha.getextrema()[0] < 250 else image.getbbox()
    if bbox:
        left = max(0, bbox[0] - PADDING)
        top = max(0, bbox[1] - PADDING)
        right = min(image.width, bbox[2] + PADDING)
        bottom = min(image.height, bbox[3] + PADDING)
        if right > left and bottom > top:
            image = image.crop((left, top, right, bottom))

    image.thumbnail((MAX_SIZE, MAX_SIZE), Image.LANCZOS)

    before = source.stat().st_size
    image.save(target, format="WEBP", quality=QUALITY, method=6)
    after = target.stat().st_size
    if source != target:
        source.unlink(missing_ok=True)
    print(
        f"  {source.stem:<20} {before // 1024} KB -> {after // 1024} KB"
    )
    return True


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    if not MANIFEST.is_file():
        print("ما فيه manifest. شغّل scripts/fetch_images.py أولاً.")
        return 1

    manifest: dict[str, str] = json.loads(MANIFEST.read_text(encoding="utf-8"))
    updated: dict[str, str] = {}
    total_before = 0
    total_after = 0

    for product_id, filename in sorted(manifest.items()):
        source = OUT_DIR / filename
        if not source.is_file():
            continue
        target = OUT_DIR / f"{product_id}.webp"
        before = source.stat().st_size
        if not optimize(source, target):
            updated[product_id] = filename
            continue
        total_before += before
        total_after += target.stat().st_size
        updated[product_id] = target.name

    MANIFEST.write_text(
        json.dumps(updated, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        f"\n{len(updated)} صورة | {total_before // 1024} KB -> {total_after // 1024} KB"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
