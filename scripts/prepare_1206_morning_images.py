#!/usr/bin/env python3
"""2026-12-06 08:00 회차(글 129~131) 이미지 준비.

`images` 명령으로 생성한 한국 현장 실사 스냅 6장을 assets/images/ 로 옮기고
파생본(WebP·OG 카드)을 만듭니다.

    python3 scripts/prepare_1206_morning_images.py
"""

from __future__ import annotations

import json
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORKSPACE = os.path.dirname(os.path.dirname(ROOT))
SRC = os.path.join(WORKSPACE, "images")

COPIES = {
    "ai-agent-booking-thumbnail.png": "2026-12-06-ai-agent-cover.png",
    "ai-agent-booking-body.png": "2026-12-06-ai-agent-body.png",
    "christmas-parcel-thumbnail.png": "2026-12-06-parcel-cover.png",
    "christmas-parcel-body.png": "2026-12-06-parcel-body.png",
    "dark-pattern-thumbnail.png": "2026-12-06-darkpattern-cover.png",
    "dark-pattern-body.png": "2026-12-06-darkpattern-body.png",
}

HEADLINES = {
    "ai-agent-booking-thumbnail.png": ("손님이 검색 대신 부탁합니다", "가게 정보가 문장이어야 합니다"),
    "christmas-parcel-thumbnail.png": ("크리스마스 택배 마감", "12월 21일이 마지막입니다"),
    "dark-pattern-thumbnail.png": ("취소 버튼을 숨기면", "예약이 아니라 과태료가 늘어납니다"),
}


def main() -> int:
    for dest, src in COPIES.items():
        shutil.copyfile(os.path.join(SRC, src), os.path.join(IMG, dest))
        print(f"[copy] {src} -> {dest}")

    manifest_path = os.path.join(IMG, "derivatives.json")
    manifest = {}
    if os.path.exists(manifest_path):
        with open(manifest_path, encoding="utf-8") as fh:
            manifest = json.load(fh)

    for name in COPIES:
        webp = make_webp(name, 1600 if name.endswith("thumbnail.png") else 1400)
        og = make_og(name, HEADLINES[name]) if name in HEADLINES else None
        manifest[name] = {"webp": webp, "og": og}
        print(f"[ok] {name} -> {webp}" + (f", {og}" if og else ""))

    with open(manifest_path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
