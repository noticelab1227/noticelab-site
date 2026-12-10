#!/usr/bin/env python3
"""2026-12-10 12:00 회차(글 156~158) 신규 이미지 파생본(WebP·OG 카드)을 만듭니다.

    python3 scripts/prepare_1210_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "place-ad-keyword-thumbnail.png": (1600, ("12월 16일, 광고비를", "걸러내던 칸이 사라집니다")),
    "december-group-booking-thumbnail.png": (1600, ("12월 매출은", "날짜가 만듭니다")),
    "threads-reply-thumbnail.png": (1600, ("팔로워 1만보다", "올린 뒤 1시간")),
    "place-ad-keyword-body.png": (1400, None),
    "december-group-booking-body.png": (1400, None),
    "threads-reply-body.png": (1400, None),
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
