#!/usr/bin/env python3
"""Build icc-ethics-2569.pdf from index.html (A4, all <details> expanded).

Requires Playwright:  pip install playwright && playwright install chromium
Run from the repo root:  python scripts/build_pdf.py
Optional: set CHROME_PATH to reuse an existing Chrome/Chromium binary.
"""
import os
import pathlib

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "index.html"
OUT = ROOT / "icc-ethics-2569.pdf"


def main() -> None:
    exe = os.environ.get("CHROME_PATH") or None
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=exe) if exe else pw.chromium.launch()
        page = browser.new_page()
        page.goto(SRC.as_uri())
        page.wait_for_load_state("networkidle")
        page.evaluate("document.fonts.ready")
        page.emulate_media(media="print")
        page.evaluate("document.querySelectorAll('details').forEach((d) => { d.open = true; })")
        page.pdf(
            path=str(OUT),
            format="A4",
            print_background=True,
            prefer_css_page_size=True,
        )
        browser.close()
    print(f"wrote {OUT.name} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
