#!/usr/bin/env python3
"""2026-12-15 08:00 회차(글 183~185) 신규 이미지의 파생본(WebP 경량본·OG 카드)을 만듭니다.

기존 derivatives.json 항목은 그대로 두고 새 항목만 병합합니다.
    python3 scripts/prepare_1215_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

# 원본 → (경량본 최대 폭, OG 카드 문구). 문구가 None 이면 OG 카드를 만들지 않습니다.
DERIVATIVES = {
    "google-booking-toggle-counter.png": (1600, ("지도에 붙은 예약 버튼", "이제 사장님이 끕니다")),
    "google-map-door-phone-customer.png": (1400, None),
    "delivery-app-market-bag-counter.png": (1600, ("배달 2만 원에 5,500원", "내년엔 1,200억이 그 자리에")),
    "takeout-paper-bag-table.png": (1400, None),
    "voucher-extended-deadline-bills.png": (1600, ("18일 마감이", "31일로 바뀌었습니다")),
    "voucher-calendar-february-mark.png": (1400, None),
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
            print("[skip]", name, "없음")
            continue
        webp = make_webp(name, max_width)
        og = make_og(name, headline) if headline else None
        manifest[name] = {"webp": webp, "og": og}
        print("[ok]", name, "->", webp, (", " + og) if og else "")

    with open(manifest_path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
