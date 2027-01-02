#!/usr/bin/env python3
"""2027-01-02 12:30 회차(글 328~330) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20270102_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "tteokguktteok-42-seollal-local-search-thumbnail.png": (1600, ("설까지 36일", "떡국떡이 42계단 올랐습니다")),
    "january-2027-water-sewer-notice-thumbnail.png": (1600, ("1월 고지서, 오른 건 하수도", "구리·안성·김포 수도요금")),
    "ax-dx-smartstore-agency-check-thumbnail.png": (1600, ("점포 8천 곳 청년 컨설턴트", "스마트상점 2만 곳, 대행 제안 세 줄")),
    "tteokguktteok-42-seollal-local-search-body.png": (1400, None),
    "january-2027-water-sewer-notice-body.png": (1400, None),
    "ax-dx-smartstore-agency-check-body.png": (1400, None),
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
