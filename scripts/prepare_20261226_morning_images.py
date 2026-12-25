#!/usr/bin/env python3
"""2026-12-26 아침 회차(글 283~285) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

    python3 scripts/prepare_20261226_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

DERIVATIVES = {
    "gyeonggi-2027-budget-local-currency-thumbnail.png": (1600, ("경기도 2027년 예산 42조 2,562억", "지역화폐 616억 유지 · 똑버스 72.6%↓")),
    "baemin-hangreut-one-person-delivery-thumbnail.png": (1600, ("배민 한그릇 2월 28일까지 연장", "1인 가구 824만 4,000가구")),
    "customs-hack-860000-customer-data-thumbnail.png": (1600, ("관세청 세관신고 웹 AI 해킹", "86만 명 · 손님 정보 맡기기 전 세 줄")),
    "gyeonggi-2027-budget-local-currency-body.png": (1400, None),
    "baemin-hangreut-one-person-delivery-body.png": (1400, None),
    "customs-hack-860000-customer-data-body.png": (1400, None),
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
