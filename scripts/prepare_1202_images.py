#!/usr/bin/env python3
"""2026-12-02(Day 16) 인사이트 3편 이미지 파생본을 만듭니다."""

from __future__ import annotations

import json
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.abspath(os.path.join(ROOT, "..", "day16", "images"))

# (원본, 사이트 파일명, 최대폭, OG 문구)
ITEMS = [
    ("01-thumb.png", "december-deadline-thumbnail.png", 1600,
     ("12월 10일, 11일, 14일", "닫히는 신청 다섯 건")),
    ("01-body.png", "december-deadline-body.png", 1400, None),
    ("02-thumb.png", "policy-loan-2027-thumbnail.png", 1600,
     ("한도는 1억, 기간은 3년", "월 상환액이 달라집니다")),
    ("02-body.png", "policy-loan-2027-body.png", 1400, None),
    ("03-thumb.png", "cake-presale-thumbnail.png", 1600,
     ("마트는 12월 7일부터", "동네 가게는 5일에 열어야")),
    ("03-body.png", "cake-presale-body.png", 1400, None),
]


def main() -> int:
    path = os.path.join(IMG, "derivatives.json")
    manifest = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    for src_name, dst_name, width, headline in ITEMS:
        src = os.path.join(SRC, src_name)
        if not os.path.exists(src):
            print("[skip]", src_name)
            continue
        shutil.copyfile(src, os.path.join(IMG, dst_name))
        webp = make_webp(dst_name, width)
        og = make_og(dst_name, headline) if headline else None
        manifest[dst_name] = {"webp": webp, "og": og}
        print("[ok]", dst_name, "->", webp, og or "")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
