#!/usr/bin/env python3
"""2026-12-18 08:00 회차(글 235~237) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261218_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "alley-district-300-thumbnail.png": (1600, ("골목상권 300곳에", "새 지원이 붙습니다")),
    "marriage-grant-100-thumbnail.png": (1600, ("1월 1일 혼인신고부터", "부부 100만 원")),
    "bank-hack-channel-thumbnail.png": (1600, ("4대 은행 모두", "뚫렸습니다")),
    "alley-district-300-body.png": (1400, None),
    "marriage-grant-100-body.png": (1400, None),
    "bank-hack-channel-body.png": (1400, None),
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
