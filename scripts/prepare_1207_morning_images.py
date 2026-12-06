#!/usr/bin/env python3
"""2026-12-07 08:00 회차(글 135~137) 신규 이미지 파생본(WebP·OG 카드)을 만듭니다.

    python3 scripts/prepare_1207_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "kakaomap-news-thumbnail.png": (1600, ("연말 휴무는 지도 세 곳에", "같은 날짜로 적어야 합니다")),
    "sbiz-ai-helper-thumbnail.png": (1600, ("정부가 연 사장님 전용 AI", "12월 2일부터 무료 시범")),
    "meta-ai-label-thumbnail.png": (1600, ("AI로 만든 사진은", "새 손님에게 안 갑니다")),
    "kakaomap-news-body.png": (1400, None),
    "sbiz-ai-helper-body.png": (1400, None),
    "meta-ai-label-body.png": (1400, None),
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
