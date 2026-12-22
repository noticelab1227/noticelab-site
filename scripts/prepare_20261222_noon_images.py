#!/usr/bin/env python3
"""2026-12-22 12:00 회차(글 262~264) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261222_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "store-homepage-visits-thumbnail.png": (1600, ("가게 홈페이지 손님 78%는", "검색이 아니라 링크로 옵니다")),
    "smb-finance-2027-thumbnail.png": (1600, ("연 7% 고금리 빚은", "4.5% 고정금리로")),
    "meta-ad-library-long-running-thumbnail.png": (1600, ("반년 넘게 안 끈 가게 광고", "라이브러리에서 보는 세 칸")),
    "store-homepage-visits-body.png": (1400, None),
    "smb-finance-2027-body.png": (1400, None),
    "meta-ad-library-long-running-body.png": (1400, None),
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
