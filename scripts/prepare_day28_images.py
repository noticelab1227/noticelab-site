#!/usr/bin/env python3
"""2026-11-29 08:00 회차(글 87~89) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_day28_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "vacancy-thumbnail.png": (1600, ("옆 가게가 비었습니다", "임대료보다 먼저 볼 숫자")),
    "december-orders-thumbnail.png": (1600, ("12월 예약이 0건일 때", "기다리지 말고 하는 세 가지")),
    "four-hour-break-thumbnail.png": (1600, ("알바가 30분 안 쉬고 간다면", "사장님이 남길 것")),
    "vacancy-body.png": (1400, None),
    "december-orders-body.png": (1400, None),
    "four-hour-break-body.png": (1400, None),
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
