#!/usr/bin/env python3
"""2026-12-25 아침 회차(글 277~279) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261225_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "yongin-special-city-19-permits-thumbnail.png": (1600, ("용인특례시가 경기도 사무 19개를", "직접 맡습니다 · 2027년 6월 3일")),
    "self-gifting-1to4man-gift-thumbnail.png": (1600, ("남에게는 1~4만 원", "나에게는 여행과 건강")),
    "year-end-first-round-only-delivery-thumbnail.png": (1600, ("송년회는 1차만 짧게", "음식·음료 카드 7주 연속 감소")),
    "yongin-special-city-19-permits-body.png": (1400, None),
    "self-gifting-1to4man-gift-body.png": (1400, None),
    "year-end-first-round-only-delivery-body.png": (1400, None),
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
