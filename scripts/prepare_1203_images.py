#!/usr/bin/env python3
"""2026-12-03(Day 17) 인사이트 3편 이미지 파생본을 만듭니다."""

from __future__ import annotations

import json
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.abspath(os.path.join(ROOT, "..", "day17", "images"))

# (원본, 사이트 파일명, 최대폭, OG 문구)
ITEMS = [
    ("01-thumb.png", "foreign-tourists-thumbnail.png", 1600,
     ("외국인 카드 소비 51% 늘었습니다", "돈은 골목 커피집으로 갔습니다")),
    ("01-body.png", "foreign-tourists-body.png", 1400, None),
    ("02-thumb.png", "budget-2027-thumbnail.png", 1600,
     ("융자 4조 5,500억", "신청은 1월, 준비는 12월")),
    ("02-body.png", "budget-2027-body.png", 1400, None),
    ("03-thumb.png", "rainy-takeout-thumbnail.png", 1600,
     ("토요일 비 94%", "배달과 포장은 남는 돈이 다릅니다")),
    ("03-body.png", "rainy-takeout-body.png", 1400, None),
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
