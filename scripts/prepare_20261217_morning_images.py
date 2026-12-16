#!/usr/bin/env python3
"""2026-12-17 08:00 회차(글 229~231) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261217_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "yongin-golmok-support-thumbnail.png": (1600, ("골목형상점가 37곳", "특례보증 240억")),
    "traditional-market-delivery-thumbnail.png": (1600, ("전통시장에도", "배달이 들어옵니다")),
    "naver-ad-sunset-thumbnail.png": (1600, ("연말에 꺼지는", "네이버 광고 지면 두 곳")),
    "yongin-golmok-support-body.png": (1400, None),
    "traditional-market-delivery-body.png": (1400, None),
    "naver-ad-sunset-body.png": (1400, None),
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
