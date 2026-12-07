#!/usr/bin/env python3
"""2026-12-08 08:00 회차(글 141~143) 신규 이미지 파생본(WebP·OG 카드)을 만듭니다.

    python3 scripts/prepare_1208_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "google-collected-info-thumbnail.png": (1600, ("연휴 영업시간은", "누가 받는 전화에서 정해집니다")),
    "coupang-eats-arrival-thumbnail.png": (1600, ("1분 늦으면 1,000원,", "그 돈은 사장님이 내지 않습니다")),
    "live-commerce-trust-thumbnail.png": (1600, ("라이브에서 멈추는 건", "가격이 아니라 신뢰입니다")),
    "google-collected-info-body.png": (1400, None),
    "coupang-eats-arrival-body.png": (1400, None),
    "live-commerce-trust-body.png": (1400, None),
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
