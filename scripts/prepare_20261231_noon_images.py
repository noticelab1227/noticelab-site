#!/usr/bin/env python3
"""2026-12-31 낮 회차(글 316~318) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261231_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "yongin-m4166-bus-thumbnail.png": (1600, ("M4166 1월 11일 개통", "강남대역~서울역, 가게가 적을 세 줄")),
    "traditional-market-bundled-delivery-thumbnail.png": (1600, ("전통시장 새벽배송·묶음배송", "시장당 1년 최대 3억 원")),
    "storefront-vacancy-conversion-thumbnail.png": (1600, ("1층 공실률 6.9%", "대행 갱신 전에 전환부터 세세요")),
    "yongin-m4166-bus-body.png": (1400, None),
    "traditional-market-bundled-delivery-body.png": (1400, None),
    "storefront-vacancy-conversion-body.png": (1400, None),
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
