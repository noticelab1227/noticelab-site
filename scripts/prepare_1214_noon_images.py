#!/usr/bin/env python3
"""2026-12-14 12:00 회차(글 180~182) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

기존 derivatives.json 항목은 그대로 두고 새 항목만 병합합니다.
    python3 scripts/prepare_1214_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "danggn-ad-card-owner-phone.png": (1600, ("당근 광고가 네 장으로", "두 번째 장은 광고비로 못 삽니다")),
    "danggn-neighborhood-alley-evening.png": (1400, None),
    "payroll-minimum-wage-counter.png": (1600, ("1월부터 시급 380원", "통장에서 나가는 돈은 따로 있습니다")),
    "parttime-shift-talk-kitchen.png": (1400, None),
    "ad-agency-refund-desk-statement.png": (1600, ("환불이 막히는 건", "사기라서가 아닙니다")),
    "contract-envelope-receipts-desk.png": (1400, None),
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
