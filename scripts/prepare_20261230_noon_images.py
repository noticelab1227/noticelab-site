#!/usr/bin/env python3
"""2026-12-30 점심 회차(글 310~312) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261230_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "yongin-jungang-market-complex-thumbnail.png": (1600, ("용인중앙시장 복합편의시설", "48억 원 · 2028년 4월 준공")),
    "consumption-coupon-2027-thumbnail.png": (1600, ("민생회복 소비쿠폰", "검색 2위 · 2027년 3차는 없다")),
    "agency-fee-break-even-thumbnail.png": (1600, ("월 29만 원 대행비", "손님 스무 명 값으로 바꾸기")),
    "yongin-jungang-market-complex-body.png": (1400, None),
    "consumption-coupon-2027-body.png": (1400, None),
    "agency-fee-break-even-body.png": (1400, None),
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
