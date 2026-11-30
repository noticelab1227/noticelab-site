#!/usr/bin/env python3
"""2026-12-01 08:40 회차(글 99~101) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_1201_round_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "gyeonggi-three-cities-december-thumbnail.png": (1600, ("화성 20%, 수원 10%", "손님은 행사로 검색하지 않습니다")),
    "december-bsi-gap-thumbnail.png": (1600, ("기대는 92.4", "지갑은 6.19% 얇아졌습니다")),
    "tops-ten-sentence-thumbnail.png": (1600, ("7,424곳 중 10곳", "달라진 건 한 문장이었습니다")),
    "gyeonggi-three-cities-december-body.png": (1400, None),
    "december-bsi-gap-body.png": (1400, None),
    "tops-ten-sentence-body.png": (1400, None),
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
