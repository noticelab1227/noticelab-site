#!/usr/bin/env python3
"""2026-12-01 08:00 회차 본문 두 번째 이미지의 WebP 파생본을 추가합니다."""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_webp  # noqa: E402

EXTRA = ["gyeonggi-money-body2.png", "december-bsi-gap-body2.png", "tops-sentence-body2.png"]


def main() -> int:
    path = os.path.join(IMG, "derivatives.json")
    manifest = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    for name in EXTRA:
        if not os.path.exists(os.path.join(IMG, name)):
            print("[skip]", name)
            continue
        webp = make_webp(name, 1400)
        manifest[name] = {"webp": webp, "og": None}
        print("[ok]", name, "->", webp)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
