#!/usr/bin/env python3
"""2026-12-10 08:00 회차(글 153~155) 신규 이미지 파생본(WebP·OG 카드)을 만듭니다.

    python3 scripts/prepare_1210_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "place-ai-summary-thumbnail.png": (1600, ("AI가 써 주는 가게 소개,", "재료는 사장님이 갖고 있습니다")),
    "paper-price-january-thumbnail.png": (1600, ("1월 4일부터 종이값 13%", "A4 한 장의 값이 달라집니다")),
    "delivery-total-cost-thumbnail.png": (1600, ("1만 5천 원 팔면", "5,190원이 나갑니다")),
    "place-ai-summary-body.png": (1400, None),
    "paper-price-january-body.png": (1400, None),
    "delivery-total-cost-body.png": (1400, None),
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
        print(f"[ok] {name} -> {webp} / {og}")

    with open(manifest_path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
