#!/usr/bin/env python3
"""2026-12-18 12:00 회차(글 238~240) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261218_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "map-discover-tab-thumbnail.png": (1600, ("손님은 검색이 아니라", "발견으로 옵니다")),
    "december-dining-sales-thumbnail.png": (1600, ("12월 첫 두 주,", "저녁 매출 6.9% 감소")),
    "place-membership-data-thumbnail.png": (1600, ("방문 20% 증가,", "그 숫자의 앞뒤")),
    "map-discover-tab-body.png": (1400, None),
    "december-dining-sales-body.png": (1400, None),
    "place-membership-check-body.png": (1400, None),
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
