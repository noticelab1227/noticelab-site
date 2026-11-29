#!/usr/bin/env python3
"""2026-11-29 12:00 회차(글 90~92) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_day29_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "place-badge-thumbnail.png": (1600, ("가게 이름 아래 뱃지", "광고비로는 못 삽니다")),
    "npay-voucher-thumbnail.png": (1600, ("메뉴 하나 단위로만", "12월 23일까지 10% 더")),
    "legal-visit-thumbnail.png": (1600, ("무료 방문 상담 100곳", "물을 것을 정해 두면")),
    "place-badge-body.png": (1400, None),
    "npay-voucher-body.png": (1400, None),
    "legal-visit-body.png": (1400, None),
}


def main() -> int:
    manifest_path = os.path.join(IMG, "derivatives.json")
    manifest = {}
    if os.path.exists(manifest_path):
        with open(manifest_path, encoding="utf-8") as fh:
            manifest = json.load(fh)

    for name, (max_width, headline) in DERIVATIVES.items():
        src = os.path.join(IMG, name)
        if not os.path.exists(src):
            print(f"[skip] {name} 없음")
            continue
        webp = make_webp(name, max_width)
        og = make_og(name, headline) if headline else None
        manifest[name] = {"webp": webp, "og": og}
        print(f"[ok] {name} -> {webp}" + (f", {og}" if og else ""))

    with open(manifest_path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
