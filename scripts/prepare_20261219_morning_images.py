#!/usr/bin/env python3
"""2026-12-19 08:00 회차(글 241~243) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261219_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "hwaseo-station-alley-thumbnail.png": (1600, ("육교가 지나가도,", "골목은 검색됩니다")),
    "naver-blog-report-thumbnail.png": (1600, ("블로그에 3억 편,", "경기 남부가 8·10위")),
    "ai-agent-payment-thumbnail.png": (1600, ("AI가 대신 주문하고", "결제합니다")),
    "hwaseo-station-alley-body.png": (1400, None),
    "naver-blog-report-body.png": (1400, None),
    "ai-agent-payment-body.png": (1400, None),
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
