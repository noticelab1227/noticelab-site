#!/usr/bin/env python3
"""2026-12-09 12:00 회차(글 150~152) 신규 이미지 파생본(WebP·OG 카드)을 만듭니다.

    python3 scripts/prepare_1209_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "google-booking-switch-thumbnail.png": (1600, ("예약 버튼에", "끄기 스위치가 생겼습니다")),
    "price-list-print-timing-thumbnail.png": (1600, ("가격표를 12월에 찍으면", "두 번 냅니다")),
    "voucher-dec18-thumbnail.png": (1600, ("25만 원, 12월 18일에", "신청이 닫힙니다")),
    "google-booking-switch-body.png": (1400, None),
    "price-list-print-timing-body.png": (1400, None),
    "voucher-dec18-body.png": (1400, None),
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
