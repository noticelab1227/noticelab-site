#!/usr/bin/env python3
"""2026-12-10(글 129~131) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_1210_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "suwon-festival-alley-thumbnail.png": (1600, ("축제 712억은", "축제장 밖에서 나왔습니다")),
    "festival-alley-walk-body.png": (1400, None),
    "startup-fund-2027-thumbnail.png": (1600, ("창업활동자금 500만 원", "내 가게도 대상일까")),
    "startup-plan-notebook-body.png": (1400, None),
    "notice-retract-thumbnail.png": (1600, ("오늘 9시 파업은 없습니다", "어제 안내를 거두는 순서")),
    "station-commuters-body.png": (1400, None),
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
