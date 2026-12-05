#!/usr/bin/env python3
"""2026-12-05 12:00 회차(글 126~128) 이미지 준비.

`images` 명령으로 생성한 한국 현장 실사 스냅 6장을 assets/images/ 로 옮기고
파생본(WebP·OG 카드)을 만듭니다.

    python3 scripts/prepare_1205_noon_images.py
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
    "yongin-market-day-thumbnail.png": "2026-12-05-noon-market-cover.png",
    "yongin-market-day-body.png": "2026-12-05-noon-market-body.png",
    "homeparty-menu-thumbnail.png": "2026-12-05-noon-homeparty-cover.png",
    "homeparty-menu-body.png": "2026-12-05-noon-homeparty-body.png",
    "visiting-consult-thumbnail.png": "2026-12-05-noon-consult-cover.png",
    "visiting-consult-body.png": "2026-12-05-noon-consult-body.png",
}

HEADLINES = {
    "yongin-market-day-thumbnail.png": ("시장에 사람이 오는 날", "마지막 검색은 다릅니다"),
    "homeparty-menu-thumbnail.png": ("12월 24일 홈파티 검색", "메뉴판에 그 단어가 없습니다"),
    "visiting-consult-thumbnail.png": ("상담은 진단부터", "견적은 그다음입니다"),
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
