#!/usr/bin/env python3
"""2026-12-11(글 132~134) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_1211_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "christmas-market-gyeonggi-thumbnail.png": (1600, ("행사장에서 10분", "가게가 채울 세 칸")),
    "art-market-family-body.png": (1400, None),
    "delivery-payment-fee-thumbnail.png": (1600, ("카드 0.4%", "배달앱 결제 3.0%")),
    "receipt-counter-body.png": (1400, None),
    "saturday-clear-shopfront-thumbnail.png": (1600, ("이번 주 맑은 날은", "토요일 하루")),
    "cafe-window-empty-body.png": (1400, None),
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
