"""Draw the README pictures from readme.html into docs/images.

    uv run --no-project --with playwright --with pillow python tools/readme/draw.py

Uses the installed Chrome or Edge (`--channel msedge`), so no browser download is needed.
"""

import argparse
import io
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / "docs" / "images"
# picture name, section, colour scheme, pixels per CSS pixel
PICTURES = [
    ("banner", "#banner", "light", 2),
    ("social", "#social", "light", 1),
    *[(f"{name}-{scheme}", f"#{name}", scheme, 2) for name in ("example", "results", "flow") for scheme in ("light", "dark")],
]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--channel", default="chrome", help="installed browser to draw with: chrome or msedge")
    channel = parser.parse_args().channel
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel=channel)
        for name, section, scheme, scale in PICTURES:
            page = browser.new_page(color_scheme=scheme, device_scale_factor=scale, viewport={"width": 1280, "height": 900})
            page.goto((HERE / "readme.html").as_uri())
            page.evaluate("document.fonts.ready")
            image = Image.open(io.BytesIO(page.locator(section).screenshot(omit_background=True)))
            # GitHub takes the social card as JPEG or PNG only.
            path = OUT / (f"{name}.jpg" if section == "#social" else f"{name}.webp")
            image.convert("RGB").save(path, quality=90) if path.suffix == ".jpg" else image.save(path, quality=90)
            print(path.name, image.size)
            page.close()
        browser.close()


if __name__ == "__main__":
    main()
