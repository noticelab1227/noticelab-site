#!/usr/bin/env python3
"""2026-12-26 점심 회차(글 286~288) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261226_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "naver-place-pick-review-first-screen-thumbnail.png": (1600, ("네이버 리뷰 탭 맨 위 세 줄은", "사장님이 고릅니다")),
    "lodging-food-business-loan-100m-margin-87-thumbnail.png": (1600, ("매출 100만 원 팔면", "8만 7,000원이 남습니다")),
    "closure-624000-holiday-peak-agency-renewal-check-thumbnail.png": (1600, ("상반기 폐업 62만 4,000건", "창업은 47만 건")),
    "naver-place-pick-review-first-screen-body.png": (1400, None),
    "lodging-food-business-loan-100m-margin-87-body.png": (1400, None),
    "closure-624000-holiday-peak-agency-renewal-check-body.png": (1400, None),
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
