#!/usr/bin/env python3
"""2026-12-20 08:00 회차(글 247~249) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261220_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "yongin-gwangju-expressway-thumbnail.png": (1600, ("용인에서 성남까지", "77분이 48분 됩니다")),
    "kakao-self-gift-thumbnail.png": (1600, ("남보다 나에게,", "4,100만 개")),
    "smallbiz-ai-training-thumbnail.png": (1600, ("블로그 방문 3.3배,", "사장님의 프롬프트 15개")),
    "yongin-gwangju-expressway-body.png": (1400, None),
    "kakao-self-gift-body.png": (1400, None),
    "smallbiz-ai-training-body.png": (1400, None),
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
