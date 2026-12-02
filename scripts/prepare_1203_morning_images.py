#!/usr/bin/env python3
"""2026-12-03 08:00 회차(글 111~113) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_1203_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "powerlink-word-thumbnail.png": (1600, ("엉뚱한 검색어가", "광고비를 먹고 있었다")),
    "notice-paper-thumbnail.png": (1600, ("안내문 수명은", "종이와 코팅에서 갈립니다")),
    "click-index-thumbnail.png": (1600, ("품질지수는 사라지고", "10점짜리 소재 점수")),
    "powerlink-word-body.png": (1400, None),
    "notice-paper-body.png": (1400, None),
    "click-index-body.png": (1400, None),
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
