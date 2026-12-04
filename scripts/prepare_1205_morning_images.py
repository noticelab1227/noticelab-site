#!/usr/bin/env python3
"""2026-12-05 08:00 회차(글 123~125) 이미지 준비.

이번 회차는 `images` 명령으로 한국 현장 실사 스냅 7장을 새로 생성해 사용했습니다.
(크레딧 정상 동작) 생성 원본을 assets/images/ 로 옮기고 파생본(WebP·OG)을 만듭니다.

    python3 scripts/prepare_1205_morning_images.py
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
    "ai-local-pack-thumbnail.png": "2026-12-05-hours-cover.png",
    "ai-local-pack-body.png": "2026-12-05-year-end-body.png",
    "tax-reversal-thumbnail.png": "2026-12-05-tax-cover.png",
    "tax-reversal-body.png": "2026-12-05-tax-body.png",
    "advboost-report-thumbnail.png": "2026-12-05-year-end-cover.png",
    "advboost-report-body.png": "2026-12-05-advboost-body.png",
}

HEADLINES = {
    "ai-local-pack-thumbnail.png": ("AI 답변의 동네 목록", "버튼이 사라지면"),
    "tax-reversal-thumbnail.png": ("12월 2일 국회가", "두 숫자를 바꿨습니다"),
    "advboost-report-thumbnail.png": ("전환 매출 125%", "총광고비는 25% 늘었습니다"),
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
