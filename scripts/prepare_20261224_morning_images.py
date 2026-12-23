#!/usr/bin/env python3
"""2026-12-24 08:00 회차(글 271~273) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261224_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "gwangju-taejeon-ramp-route3-thumbnail.png": (1600, ("광주 태전동 국도 3호선 램프", "24일 개통식, 오시는 길 세 줄")),
    "zero-revenue-business-357000-thumbnail.png": (1600, ("매출 0원 사업자 35만 7천 명", "4명 중 3명은 월 100만 원 미만")),
    "hope-return-package-3153-thumbnail.png": (1600, ("희망리턴패키지 3,153억 원", "경영진단 5,000→8,000건")),
    "gwangju-taejeon-ramp-route3-body.png": (1400, None),
    "zero-revenue-business-357000-body.png": (1400, None),
    "hope-return-package-3153-body.png": (1400, None),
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
