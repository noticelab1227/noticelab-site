#!/usr/bin/env python3
"""2026-12-19 12:00 회차(글 244~246) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261219_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "nabiyam-child-meal-app-thumbnail.png": (1600, ("아동급식카드가", "앱 검색창으로 옮겨갔습니다")),
    "delivery-review-policy-thumbnail.png": (1600, ("배달앱 리뷰,", "이제 먼저 걸러 냅니다")),
    "aeo-agency-price-auto-ad-thumbnail.png": (1600, ("AEO를 붙이니", "50만 원이 200만 원")),
    "nabiyam-child-meal-app-body.png": (1400, None),
    "delivery-review-policy-body.png": (1400, None),
    "aeo-agency-price-auto-ad-body.png": (1400, None),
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
