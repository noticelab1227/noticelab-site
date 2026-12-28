#!/usr/bin/env python3
"""2026-12-29 아침 회차(글 301~303) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261229_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "suwon-pay-300k-thumbnail.png": (1600, ("수원페이 월 30만 원", "1월 1일부터, 10%는 그대로")),
    "seongnam-quasi-budget-thumbnail.png": (1600, ("성남시 예산 부결", "4년 만에 준예산 위기")),
    "smallbiz-notice-2027-thumbnail.png": (1600, ("2027 소상공인 통합 공고", "선착순 폐지·건강검진 10만 원")),
    "suwon-pay-300k-body.png": (1400, None),
    "seongnam-quasi-budget-body.png": (1400, None),
    "smallbiz-notice-2027-body.png": (1400, None),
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
