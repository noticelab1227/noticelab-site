#!/usr/bin/env python3
"""2026-12-15 12:00 회차(글 220~222) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261215_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "market-sign-street-thumbnail.png": (1600, ("안내판이 읽는 건", "등록된 정보입니다")),
    "bank-loan-paper-thumbnail.png": (1600, ("금리 6% 초과분은", "원금에서 깎입니다")),
    "messenger-phone-counter-thumbnail.png": (1600, ("창구가 셋이 되면", "답하는 사람이 병목입니다")),
    "market-stall-tray-body.png": (1400, None),
    "loan-passbook-desk-body.png": (1400, None),
    "store-phone-reply-body.png": (1400, None),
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
