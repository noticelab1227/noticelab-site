#!/usr/bin/env python3
"""2026-12-06 12:00 회차(글 132~134) 신규 이미지 파생본(WebP·OG 카드)을 만듭니다.

    python3 scripts/prepare_1206_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "everland-closing-pogok-thumbnail.png": (1600, ("파크가 문 닫는 시간이", "마지막 테이블을 정합니다")),
    "ad-subsidy-fourth-thumbnail.png": (1600, ("내는 돈 55만 원,", "광고는 160만 원")),
    "kakao-reserved-message-thumbnail.png": (1600, ("예약해 둔 카톡이", "12월 29일에 취소됩니다")),
    "everland-closing-pogok-body.png": (1400, None),
    "ad-subsidy-fourth-body.png": (1400, None),
    "kakao-reserved-message-body.png": (1400, None),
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
