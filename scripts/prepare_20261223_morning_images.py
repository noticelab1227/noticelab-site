#!/usr/bin/env python3
"""2026-12-23 08:00 회차(글 265~267) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261223_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "suwon-hwaseong-tree-winter-thumbnail.png": (1600, ("수원 화성행궁 트리 1월 21일까지", "겨울 나들이 손님이 가게를 찾는 순서")),
    "seocheon-earthquake-store-check-thumbnail.png": (1600, ("어젯밤 서천 3.6 지진", "가게가 아침에 잠가 둘 것 세 가지")),
    "owner-hourly-wage-marketing-thumbnail.png": (1600, ("월 300만 원 남는 부부 식당", "사장님 시급 5,770원")),
    "suwon-hwaseong-tree-winter-body.png": (1400, None),
    "seocheon-earthquake-store-check-body.png": (1400, None),
    "owner-hourly-wage-marketing-body.png": (1400, None),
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
