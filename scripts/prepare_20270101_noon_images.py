#!/usr/bin/env python3
"""2027-01-01 12:00 회차(글 322~324) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20270101_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "yongin-semiconductor-cluster-water-thumbnail.png": (1600, ("용인반도체클러스터", "공업용수 가동·2월 장비 반입")),
    "december-cpi-29-store-costs-thumbnail.png": (1600, ("12월 물가 2.9%", "가공식품 4.0% vs 신선식품 -3.4%")),
    "newstart-fund-2027-agency-order-thumbnail.png": (1600, ("새출발기금 확대", "대행 계약 전에 볼 세 줄")),
    "yongin-semiconductor-cluster-water-body.png": (1400, None),
    "december-cpi-29-store-costs-body.png": (1400, None),
    "newstart-fund-2027-agency-order-body.png": (1400, None),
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
