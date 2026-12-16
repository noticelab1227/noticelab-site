#!/usr/bin/env python3
"""2026-12-16 12:00 회차(글 226~228) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261216_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "bird-app-phone-thumbnail.png": (1600, ("예약은 AI가 찾고", "확정은 손님이 합니다")),
    "owner-loan-desk-thumbnail.png": (1600, ("차입금이 매출보다 많아도", "부실징후는 아닙니다")),
    "ad-contract-desk-thumbnail.png": (1600, ("서명 전에 물어야 할", "네 줄")),
    "bird-app-counter-body.png": (1400, None),
    "owner-loan-calc-body.png": (1400, None),
    "ad-contract-sign-body.png": (1400, None),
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
