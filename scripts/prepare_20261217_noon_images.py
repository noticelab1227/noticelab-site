#!/usr/bin/env python3
"""2026-12-17 12:00 회차(글 232~234) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261217_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "kakao-map-ai-manager-thumbnail.png": (1600, ("사장님 가게를 먼저", "만나는 손님의 AI")),
    "detailpage-content-support-thumbnail.png": (1600, ("상세페이지 제작비", "정부가 90% 냅니다")),
    "naver-ad-placement-check-thumbnail.png": (1600, ("한 달에 광고 자리 12곳", "내 광고비는 어디서")),
    "kakao-map-ai-manager-body.png": (1400, None),
    "detailpage-content-support-body.png": (1400, None),
    "naver-ad-placement-check-body.png": (1400, None),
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
