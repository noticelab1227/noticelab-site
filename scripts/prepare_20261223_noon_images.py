#!/usr/bin/env python3
"""2026-12-23 12:00 회차(글 268~270) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261223_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "yongin-health-certificate-free-thumbnail.png": (1600, ("용인은 1월 1일부터 보건증 무료", "구인 공고에 건강진단결과서도 같이")),
    "self-employed-interest-1698-thumbnail.png": (1600, ("이자 1,698만 원", "취약은 소득의 60.9%")),
    "strong-smallbiz-milestone-estimate-thumbnail.png": (1600, ("성장 전략부터 점검까지", "대행 견적서도 이 순서")),
    "yongin-health-certificate-free-body.png": (1400, None),
    "self-employed-interest-1698-body.png": (1400, None),
    "strong-smallbiz-milestone-estimate-body.png": (1400, None),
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
