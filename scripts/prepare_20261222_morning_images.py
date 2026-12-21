#!/usr/bin/env python3
"""2026-12-22 08:00 회차(글 259~261) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261222_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "hwaseong-smb-policy-2027-thumbnail.png": (1600, ("화성 특례보증 370억", "지역화폐 1조, 가게가 적어 둘 세 줄")),
    "cold-wave-weekend-store-check-thumbnail.png": (1600, ("27일 아침 수원 영하 10도", "성탄절 전에 잠가 둘 세 가지")),
    "smallbiz-cost-structure-thumbnail.png": (1600, ("정부가 가게 지출을 뜯어봅니다", "연말 결산, 적어 둘 네 칸")),
    "hwaseong-smb-policy-2027-body.png": (1400, None),
    "cold-wave-weekend-store-check-body.png": (1400, None),
    "smallbiz-cost-structure-body.png": (1400, None),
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
