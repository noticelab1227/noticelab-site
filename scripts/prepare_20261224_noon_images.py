#!/usr/bin/env python3
"""2026-12-24 12:00 회차(글 274~276) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261224_noon_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "yongin-p6900-pangyo-bus-stop-thumbnail.png": (1600, ("성복역에서 판교까지 P6900번", "28일부터 하루 한 번, 6900번과 한 글자 차이")),
    "soso-policy-council-smallbiz-thumbnail.png": (1600, ("소소정책협의회 출범", "10개 건의하면 3개는 결실")),
    "ad-video-subcontract-ftc-thumbnail.png": (1600, ("광고영상 계약서, 촬영일이 아니라", "시안을 쓰기 시작한 날")),
    "yongin-p6900-pangyo-bus-stop-body.png": (1400, None),
    "soso-policy-council-smallbiz-body.png": (1400, None),
    "ad-video-subcontract-ftc-body.png": (1400, None),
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
