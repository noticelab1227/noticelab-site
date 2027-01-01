#!/usr/bin/env python3
"""2027-01-02 08:30 회차(글 325~327) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20270102_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "jan-2-sale-store-search-thumbnail.png": (1600, ("1월 2일 신년 정기세일", "코스트코 재개·경기 남부 한파·눈")),
    "seoul-dining-10000-menu-board-thumbnail.png": (1600, ("서울 1만 원 이하 외식 3개", "김밥 3,923원·칼국수 1만 115원")),
    "himart-zero-subscription-contract-thumbnail.png": (1600, ("하이마트 '0원 구독'의 조건", "제휴카드·36개월·월 30만 원")),
    "jan-2-sale-store-search-body.png": (1400, None),
    "seoul-dining-10000-menu-board-body.png": (1400, None),
    "himart-zero-subscription-contract-body.png": (1400, None),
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
