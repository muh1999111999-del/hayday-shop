"""تنزيل صور منتجات Hay Day من ويكي اللعبة إلى مجلد الموقع.

الاستخدام:  python scripts/fetch_images.py [--force]
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

from image_sources import CANDIDATES

BASE_DIR = Path(__file__).resolve().parent.parent
OUT_DIR = BASE_DIR / "app" / "static" / "images" / "products"
MANIFEST = OUT_DIR / "manifest.json"

API = "https://hayday.fandom.com/api.php"
BROWSER_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
)
HEADERS = {
    "User-Agent": BROWSER_UA,
    "Accept": "image/avif,image/webp,image/png,image/jpeg,*/*",
    "Accept-Encoding": "identity",
    "Referer": "https://hayday.fandom.com/",
}

EXT_BY_TYPE = {
    "image/png": ".png",
    "image/jpeg": ".jpg",
    "image/webp": ".webp",
    "image/gif": ".gif",
}
ALL_EXTENSIONS = (".webp", ".png", ".jpg", ".jpeg", ".gif")


def api_get(params: dict[str, str]) -> dict:
    url = API + "?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def lookup(titles: list[str]) -> dict[str, str]:
    """يرجع خريطة اسم الملف -> رابط الصورة للملفات الموجودة."""
    found: dict[str, str] = {}
    for start in range(0, len(titles), 45):
        chunk = titles[start : start + 45]
        data = api_get(
            {
                "action": "query",
                "titles": "|".join(f"File:{name}.png" for name in chunk),
                "prop": "imageinfo",
                "iiprop": "url",
                "format": "json",
                "redirects": "1",
            }
        )
        pages = data.get("query", {}).get("pages", {})
        for page in pages.values():
            info = page.get("imageinfo")
            if not info:
                continue
            title = page.get("title", "")
            name = title.removeprefix("File:").rsplit(".", 1)[0]
            found[name] = info[0]["url"]
    return found


def download(url: str, destination_stem: Path) -> Path | None:
    """تنزيل صورة عبر curl (يتجاوز حماية ويكي اللعبة التي تصدّ urllib)."""
    curl = shutil.which("curl.exe") or shutil.which("curl")
    if not curl:
        raise RuntimeError("curl غير متوفر لتنزيل الصور")

    temp = destination_stem.with_suffix(".download")
    result = subprocess.run(
        [
            curl,
            "-sS",
            "-L",
            "--fail",
            "--max-time",
            "60",
            "-A",
            BROWSER_UA,
            "-e",
            "https://hayday.fandom.com/",
            "-H",
            "Accept: image/avif,image/webp,image/png,image/jpeg,*/*",
            "-H",
            "Accept-Encoding: identity",
            "-o",
            str(temp),
            "-w",
            "%{content_type}",
            url,
        ],
        capture_output=True,
        text=True,
        timeout=90,
    )
    if result.returncode != 0:
        temp.unlink(missing_ok=True)
        raise RuntimeError(result.stderr.strip() or f"curl exit {result.returncode}")

    content_type = (result.stdout or "").split(";")[0].strip().lower()
    payload = temp.read_bytes()
    temp.unlink(missing_ok=True)
    if not payload:
        return None

    extension = EXT_BY_TYPE.get(content_type)
    if extension is None:
        path = urllib.parse.urlparse(url).path
        suffix = Path(path).suffix.lower()
        extension = suffix if suffix in ALL_EXTENSIONS else ".png"
        if extension == ".jpeg":
            extension = ".jpg"
    destination = destination_stem.with_suffix(extension)
    destination.write_bytes(payload)
    return destination


def existing_image(product_id: str) -> Path | None:
    for extension in ALL_EXTENSIONS:
        candidate = OUT_DIR / f"{product_id}{extension}"
        if candidate.is_file() and candidate.stat().st_size > 0:
            return candidate
    return None


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    force = "--force" in sys.argv[1:]
    all_names = [name for names in CANDIDATES.values() for name in names]
    print(f"looking up {len(all_names)} file names on the wiki...")
    urls = lookup(sorted(set(all_names)))
    print(f"found {len(urls)} image files")

    manifest: dict[str, str] = {}
    missing: list[str] = []

    for product_id, names in CANDIDATES.items():
        existing = existing_image(product_id)
        if existing is not None and not force:
            manifest[product_id] = existing.name
            print(f"  {product_id:<22} = موجودة")
            continue

        source = next(((name, urls[name]) for name in names if name in urls), None)
        if source is None:
            missing.append(product_id)
            print(f"  {product_id:<22} ! ما فيه صورة")
            continue
        name, url = source
        try:
            file_path = download(url, OUT_DIR / product_id)
        except Exception as exc:  # noqa: BLE001
            print(f"  {product_id:<22} FAILED: {exc}")
            missing.append(product_id)
            continue
        if file_path is None:
            missing.append(product_id)
            continue
        manifest[product_id] = file_path.name
        print(f"  {product_id:<22} <- {name} ({file_path.stat().st_size // 1024} KB)")

    MANIFEST.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(f"\nmanifest: {len(manifest)} images -> {MANIFEST}")
    if missing:
        print("بدون صورة (سيظهر الإيموجي): " + ", ".join(missing))
    return 0


if __name__ == "__main__":
    sys.exit(main())
