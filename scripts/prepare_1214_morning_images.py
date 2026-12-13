#!/usr/bin/env python3
"""2026-12-14 08:00 회차(글 177~179) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

기존 derivatives.json 항목은 그대로 두고 새 항목만 병합합니다.
    python3 scripts/prepare_1214_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

# 원본 → (경량본 최대 폭, OG 카드 문구). 문구가 None 이면 OG 카드를 만들지 않습니다.
DERIVATIVES = {
    "new-year-notice-door-hand-phone.png": (1600, ("1월 1일 검색은 사흘", "12월 30일까지 올려야 보입니다")),
    "new-year-morning-alley-closed-shop.png": (1400, None),
    "payroll-notebook-calculator-hand.png": (1400, None),
    "part-time-schedule-counter-talk.png": (1600, ("내년 3일 연휴가 열 번", "4월과 11월엔 빨간 날이 없습니다")),
    "owner-phone-message-counter.png": (1600, ("예약 확정 문자에", "'이번 주 20%' 한 줄")),
    "reservation-desk-phone-waiting-customer.png": (1400, None),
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
