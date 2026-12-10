#!/usr/bin/env python3
"""2026-12-11 08:00 회차(글 159~161) 신규 이미지 파생본(WebP·OG 카드)을 만듭니다.

    python3 scripts/prepare_1211_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "foreign-customer-spend-thumbnail.png": (1600, ("골목 미용실 결제가", "91.9% 늘었습니다")),
    "kakao-bizboard-audit-thumbnail.png": (1600, ("'SALE' 한 줄이", "광고를 세웁니다")),
    "platform-ad-placement-thumbnail.png": (1600, ("일식집은 검색창", "치킨집은 혜택")),
    "foreign-customer-spend-body2.png": (1400, None),
    "kakao-bizboard-audit-body.png": (1400, None),
    "platform-ad-placement-body.png": (1400, None),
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
        print(f"[ok] {name} -> {webp} / {og}")

    with open(manifest_path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
