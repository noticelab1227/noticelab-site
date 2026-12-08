#!/usr/bin/env python3
"""2026-12-09(글 126~128) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_1209_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "rail-strike-station-cafe-thumbnail.png": (1600, ("12월 10일, 전철이 75%만", "역에서 오던 손님이 끊기는 사흘")),
    "rail-strike-commuters-body.png": (1400, None),
    "place-ai-answer-thumbnail.png": (1600, ("손님이 AI에게 묻습니다", "가게 정보가 답이 되려면")),
    "place-ai-agent-body.png": (1400, None),
    "year-end-hours-notice-thumbnail.png": (1600, ("31일은 몇 시까지 하냐고", "묻기 전에 세 곳에 적어 두세요")),
    "year-end-hours-notice-body.png": (1400, None),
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
