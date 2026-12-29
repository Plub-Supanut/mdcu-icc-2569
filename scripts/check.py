#!/usr/bin/env python3
"""Repository gate for mdcu-icc-2569.

Complements the existing content checks in .github/workflows/ci.yml: verifies
the required files, the guide's internal references, the print PDF, the OG card
and release notes, that every JSON file parses, and that no secret was committed.
Run locally with `python scripts/check.py`.
"""
from __future__ import annotations

import json
import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "index.html",
    "icc-ethics-2569.pdf",
    "assets/og-card.png",
    "docs/preview.png",
    "docs/releases/v1.0.0.md",
    "docs/releases/v2.0.0.md",
    "docs/releases/v3.0.0.md",
    "docs/releases/v4.0.0.md",
    "scripts/build_pdf.py",
    "README.md",
    "CHANGELOG.md",
    "LICENSE",
    ".nojekyll",
]

SKIP_DIRS = {".git", "node_modules"}
TEXT_SUFFIXES = {
    ".html", ".css", ".js", ".json", ".md", ".py", ".yml", ".yaml", ".txt", ".svg",
}
SECRET_PATTERNS = [
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"), "GitHub token"),
    (re.compile(r"sk-[A-Za-z0-9]{32,}"), "API key"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "AWS access key"),
    (re.compile("-----BEGIN " + r"(?:RSA |EC |OPENSSH )?" + "PRIVATE KEY" + "-----"), "private key"),
]
PLACEHOLDER = re.compile(r"(?i)(your[-_ ]|<[^>]+>|\.\.\.|example|placeholder)")

errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def tracked_files() -> list[Path]:
    return [
        path
        for path in sorted(ROOT.rglob("*"))
        if path.is_file() and not any(part in SKIP_DIRS for part in path.parts)
    ]


def check_required_files() -> None:
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            fail(f"missing required file: {rel}")


def check_index_html() -> None:
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    if len(html) < 40_000:
        fail(f"index.html is only {len(html)} chars — expected the full one-page guide")
    for headline in (
        "3000591 Introduction to Clinical Clerkship (ICC)",
        "3000457 Clinical Ethics and Laws",
    ):
        if headline not in html:
            fail(f"index.html is missing the headline: {headline}")
    for ref in re.findall(r'(?:href|src)="([^"]+)"', html):
        if ref.startswith(("http://", "https://", "mailto:", "data:", "#")):
            continue
        target = ref.split("#")[0].split("?")[0]
        if target and not (ROOT / target).exists():
            fail(f"index.html references a missing file: {target}")


def check_pdf() -> None:
    pdf = (ROOT / "icc-ethics-2569.pdf").read_bytes()
    if not pdf.startswith(b"%PDF"):
        fail("icc-ethics-2569.pdf is not a PDF")
    if len(pdf) < 10_000:
        fail(f"icc-ethics-2569.pdf looks empty ({len(pdf)} bytes)")


def check_og_card() -> None:
    card = (ROOT / "assets/og-card.png").read_bytes()
    if card[:8] != b"\x89PNG\r\n\x1a\n":
        fail("assets/og-card.png is not a PNG")
        return
    width, height = struct.unpack(">II", card[16:24])
    if (width, height) != (1280, 640):
        fail(f"assets/og-card.png is {width}x{height}, expected 1280x640")
    if len(card) > 1024 * 1024:
        fail(f"assets/og-card.png is {len(card)} bytes — over 1 MB")


def check_json_files() -> None:
    for path in tracked_files():
        if path.suffix.lower() == ".json":
            try:
                json.loads(path.read_text(encoding="utf-8-sig"))
            except Exception as exc:  # noqa: BLE001 - report the parse error as-is
                fail(f"{path.relative_to(ROOT)} does not parse as JSON: {exc}")


def check_secrets() -> None:
    for path in tracked_files():
        if path.suffix.lower() not in TEXT_SUFFIXES or path.name == "check.py":
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for lineno, line in enumerate(text.splitlines(), start=1):
            if PLACEHOLDER.search(line):
                continue
            for pattern, label in SECRET_PATTERNS:
                if pattern.search(line):
                    fail(f"possible {label} in {path.relative_to(ROOT)}:{lineno}")


def main() -> int:
    check_required_files()
    check_index_html()
    check_pdf()
    check_og_card()
    check_json_files()
    check_secrets()

    if errors:
        print("Gate failed:", file=sys.stderr)
        for message in errors:
            print(f"  - {message}", file=sys.stderr)
        return 1
    print("Gate passed: required files, index.html references, PDF, OG card, JSON, secret scan.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
