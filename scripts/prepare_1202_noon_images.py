#!/usr/bin/env python3
"""2026-12-02 12:00 회차(글 108~110) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_1202_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "ai-product-shelf-thumbnail.png": (1600, ("AI 답변 아래에", "상품이 붙습니다")),
    "cpi-split-thumbnail.png": (1600, ("재료는 내렸고", "외식은 올랐습니다")),
    "geo-price-thumbnail.png": (1600, ("AI 검색 최적화", "계약 전에 물을 세 줄")),
    "ai-product-shelf-body.png": (1400, None),
    "cpi-split-body.png": (1400, None),
    "geo-price-body.png": (1400, None),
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
