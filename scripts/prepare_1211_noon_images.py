#!/usr/bin/env python3
"""2026-12-11 12:00 회차(글 162~164) 신규 이미지 파생본(WebP·OG 카드)을 만듭니다.

    python3 scripts/prepare_1211_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "year-in-search-owner-thumbnail.png": (1600, ("올해 검색 1위는 제미나이", "먹는 쪽은 커피·빵·김밥")),
    "live-commerce-owner-thumbnail.png": (1600, ("매주 목요일 오후 2시", "가게 안에서 방송이 켜집니다")),
    "ads-assistant-report-thumbnail.png": (1600, ("광고 화면이", "원인까지 답합니다")),
    "year-in-search-street-body.png": (1400, None),
    "live-commerce-setup-body.png": (1400, None),
    "ads-assistant-review-body.png": (1400, None),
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
