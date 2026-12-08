#!/usr/bin/env python3
"""2026-12-09 08:00 회차(글 147~149) 신규 이미지 파생본(WebP·OG 카드)을 만듭니다.

    python3 scripts/prepare_1209_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "naver-ai-agent-question-thumbnail.png": (1600, ("주차 되나요?", "이제 AI가 먼저 묻습니다")),
    "voucher-cut-2027-thumbnail.png": (1600, ("공과금 25만 원이", "내년 예산에서 빠졌습니다")),
    "meta-advantage-creative-thumbnail.png": (1600, ("AI가 바꾼 광고 사진,", "책임은 광고주에게")),
    "naver-ai-agent-question-body.png": (1400, None),
    "voucher-cut-2027-body.png": (1400, None),
    "meta-advantage-creative-body.png": (1400, None),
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
