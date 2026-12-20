#!/usr/bin/env python3
"""2026-12-21 08:00 회차(글 253~255) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261221_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "seongnam-skate-next-week-thumbnail.png": (1600, ("성남 스케이트장", "다음 주분 오늘 10시")),
    "2027-q1-electricity-thumbnail.png": (1600, ("2027년 1분기 전기요금", "5원 그대로, 고지서 네 칸")),
    "january-2027-tax-calendar-thumbnail.png": (1600, ("1월 11일 원천세", "1월 25일 부가세")),
    "seongnam-skate-next-week-body.png": (1400, None),
    "2027-q1-electricity-body.png": (1400, None),
    "january-2027-tax-calendar-body.png": (1400, None),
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
