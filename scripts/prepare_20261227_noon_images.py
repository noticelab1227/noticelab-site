#!/usr/bin/env python3
"""2026-12-27 정오 회차(글 292~294) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261227_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "kimryangjang-escalator-slow-access-thumbnail.png": (1600, ("김량장역 자동계단이", "느려졌습니다")),
    "naver-ai-briefing-five-week-blog-thumbnail.png": (1600, ("네이버 AI 브리핑", "구매 질문 10번 중 4번")),
    "chatgpt-search-three-factors-agency-thumbnail.png": (1600, ("챗GPT 검색, 오픈AI가 밝힌", "관련성·최신성·의도")),
    "kimryangjang-escalator-slow-access-body.png": (1400, None),
    "naver-ai-briefing-five-week-blog-body.png": (1400, None),
    "chatgpt-search-three-factors-agency-body.png": (1400, None),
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
