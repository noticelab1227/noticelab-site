#!/usr/bin/env python3
"""2027-01-01 아침 회차(글 319~321) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20270101_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "newyear-coldwave-store-thumbnail.png": (1600, ("새해 첫날 영하 13도", "해맞이 취소와 문 연 가게")),
    "gasoline-cap-lifted-store-thumbnail.png": (1600, ("휘발유 최고가격 해제", "경유 1,713원·등유 1,320원 동결")),
    "growth-consumption-alley-policy-thumbnail.png": (1600, ("성장률 4.1% vs 민간소비 2.4%", "1~3월에 풀리는 돈")),
    "newyear-coldwave-store-body.png": (1400, None),
    "gasoline-cap-lifted-store-body.png": (1400, None),
    "growth-consumption-alley-policy-body.png": (1400, None),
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
