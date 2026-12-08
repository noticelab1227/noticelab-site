#!/usr/bin/env python3
"""2026-12-08 12:00 회차(글 144~146) 신규 이미지 파생본(WebP·OG 카드)을 만듭니다.

    python3 scripts/prepare_1208_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "rainy-week-search-thumbnail.png": (1600, ("비 오는 날 손님은", "다른 말로 검색합니다")),
    "policy-loan-2027-thumbnail.png": (1600, ("4.45%로 빌려주던 돈이", "내년에는 없습니다")),
    "no-show-penalty-thumbnail.png": (1600, ("위약금 40%,", "미리 알려야 받을 수 있습니다")),
    "rainy-week-search-body.png": (1400, None),
    "policy-loan-2027-body.png": (1400, None),
    "no-show-penalty-body.png": (1400, None),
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
