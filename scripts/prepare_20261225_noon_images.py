#!/usr/bin/env python3
"""2026-12-25 12:00 회차(글 280~282) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261225_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "new-year-sunrise-time-thumbnail.png": (1600, ("1월 1일 일출은 용인 7시 45분", "수원 7시 46분 · 해맞이 손님이 새벽에 치는 말")),
    "franchise-289-workers-thumbnail.png": (1600, ("가게는 1만 1,551곳 늘었는데", "일하는 사람은 7만 9,368명 줄었습니다")),
    "ai-ghost-author-agency-thumbnail.png": (1600, ("AI로 쓴 글에 사람 이름을 붙였더니", "182종 폐기 · 대행사에 물을 네 줄")),
    "new-year-sunrise-time-body.png": (1400, None),
    "franchise-289-workers-body.png": (1400, None),
    "ai-ghost-author-agency-body.png": (1400, None),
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
