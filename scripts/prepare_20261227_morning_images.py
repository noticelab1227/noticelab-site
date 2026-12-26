#!/usr/bin/env python3
"""2026-12-27 아침 회차(글 289~291) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261227_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "mapyeong-free-parking-12-spots-thumbnail.png": (1600, ("용인 마평동 무료 주차장 12면", "2029년 7월까지 무료")),
    "winter-snack-price-rise-thumbnail.png": (1600, ("호떡 4,630원·핫도그 10,422원", "겨울 간식 값이 먼저 올랐습니다")),
    "freelancer-withholding-22-percent-thumbnail.png": (1600, ("프리랜서 원천징수 3.3%→2.2%", "1월 1일 지급분부터")),
    "mapyeong-free-parking-12-spots-body.png": (1400, None),
    "winter-snack-price-rise-body.png": (1400, None),
    "freelancer-withholding-22-percent-body.png": (1400, None),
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
