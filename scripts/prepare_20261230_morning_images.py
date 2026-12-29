#!/usr/bin/env python3
"""2026-12-30 아침 회차(글 307~309) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261230_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "poeun-media-facade-thumbnail.png": (1600, ("포은아트홀 미디어파사드", "31일 밤 11시 55분부터")),
    "seoul-dining-night-sales-thumbnail.png": (1600, ("서울 외식 카드매출", "3주 연속 감소·야간 -8.8%")),
    "franchisee-group-negotiation-thumbnail.png": (1600, ("가맹점주 5명이면 협의", "12월 31일 시행")),
    "poeun-media-facade-body.png": (1400, None),
    "seoul-dining-night-sales-body.png": (1400, None),
    "franchisee-group-negotiation-body.png": (1400, None),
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
