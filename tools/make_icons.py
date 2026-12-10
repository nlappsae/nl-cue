"""Render the PNG app icons for NL Cue for Tablets from icon.svg (needs Playwright + Chromium)."""
import asyncio, pathlib, re
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
svg = (ROOT / "icon.svg").read_text()
inner = svg[svg.index(">", svg.index("<svg")) + 1 : svg.rindex("</svg>")]
square = inner.replace('rx="46"', 'rx="0"')            # full-bleed tile: iPadOS/Android apply their own mask
VB = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="{s}" height="{s}">{body}</svg>'
# Maskable: keep the artwork inside the central safe zone.
bg = re.search(r'<rect width="200" height="200"[^>]*/>', square).group(0)
art = square.replace(bg, "")
maskable = bg + '<g transform="translate(100 100) scale(0.78) translate(-100 -100)">' + art + "</g>"
jobs = [("icon-192.png", 192, inner), ("icon-512.png", 512, inner),
        ("maskable-512.png", 512, maskable), ("apple-touch-icon.png", 180, square)]

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page()
        for name, size, body in jobs:
            await pg.set_viewport_size({"width": size, "height": size})
            await pg.set_content('<style>html,body{margin:0;background:transparent}</style>' + VB.format(s=size, body=body))
            await pg.screenshot(path=str(ROOT / "docs" / "icons" / name), omit_background=True)
        await b.close()
asyncio.run(main())
