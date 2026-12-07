#!/usr/bin/env python3
"""2026-12-07 12:00 회차(글 138~140) 신규 이미지 파생본(WebP·OG 카드)을 만듭니다.

    python3 scripts/prepare_1207_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "google-traffic-share-thumbnail.png": (1600, ("구글로 들어온 손님이", "1년 만에 최고였습니다")),
    "december-print-lead-time-thumbnail.png": (1600, ("24일에 붙이려면", "17일까지 맡겨야 합니다")),
    "instagram-original-content-thumbnail.png": (1600, ("퍼온 영상으로는", "새 손님에게 안 갑니다")),
    "google-traffic-share-body.png": (1400, None),
    "december-print-lead-time-body.png": (1400, None),
    "instagram-original-content-body.png": (1400, None),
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
