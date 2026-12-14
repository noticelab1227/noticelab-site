#!/usr/bin/env python3
"""2026-12-06(Day 20) 인사이트 3편 이미지 파생본을 만듭니다.

day20/images/*.png (3:4 세로 원본)을 사이트용 가로 비율로 잘라
assets/images/ 에 넣고, WebP 파생본과 OG 카드를 만듭니다.

    python3 scripts/prepare_1206_images.py          # 파생본 생성
    python3 scripts/prepare_1206_images.py --patch  # 생성 + 글 frontmatter·본문 이미지 채우기

그 뒤 `python3 build.py --clean && python3 verify.py --verbose` → commit → push.
"""

from __future__ import annotations

import json
import os
import re
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.abspath(os.path.join(ROOT, "..", "day20", "images"))

# (원본, 사이트 파일명, 가로:세로, 최대폭, OG 문구)
ITEMS = [
    ("01-thumb.png", "everland-dinner-thumbnail.png", (16, 9), 1692,
     ("에버랜드 8시 폐장", "포곡 골목 저녁 손님")),
    ("01-body.png", "everland-dinner-body.png", (4, 3), 1400, None),
    ("02-thumb.png", "december-rain-thumbnail.png", (16, 9), 1692,
     ("12월에 50.6mm", "비 오는 날의 세 가지")),
    ("02-body.png", "december-rain-body.png", (4, 3), 1400, None),
    ("03-thumb.png", "ad-support-thumbnail.png", (16, 9), 1692,
     ("55만 원으로", "160만 원 광고")),
    ("03-body.png", "ad-support-body.png", (4, 3), 1400, None),
]

POSTS = [
    ("posts/117-everland-winter-evening-diners-pogok.md",
     "everland-dinner-thumbnail.png", "해가 진 테마파크 주차장을 걸어가는 가족",
     "og-everland-dinner-thumbnail.jpg", "에버랜드 8시 폐장, 포곡 골목 저녁 손님"),
    ("posts/118-december-rain-record-store-checklist.md",
     "december-rain-thumbnail.png", "비 내리는 저녁 골목, 가게 불빛 쪽으로 걷는 손님",
     "og-december-rain-thumbnail.jpg", "12월에 50.6mm, 비 오는 날의 세 가지"),
    ("posts/119-online-ad-support-55man-160man.md",
     "ad-support-thumbnail.png", "밤늦은 가게 카운터, 노트북 화면과 계산기",
     "og-ad-support-thumbnail.jpg", "55만 원으로 160만 원 광고, 12월 10일 마감"),
]

BODY_LINES = {
    "posts/117-everland-winter-evening-diners-pogok.md":
        ("![저녁 불빛이 켜진 식당 테이블](/assets/images/everland-dinner-body.png "
         "\"저녁에 찍은 사진 한 장이 낮 사진 열 장보다 낫습니다.\")", "## 오늘 30분 안에 할 일"),
    "posts/118-december-rain-record-store-checklist.md":
        ("![젖은 골목에 비친 가게 불빛](/assets/images/december-rain-body.png "
         "\"비 오는 날 손님이 보는 것은 영업시간·포장·주차입니다.\")", "## 가게가 준비할 것 — 표 하나로"),
    "posts/119-online-ad-support-55man-160man.md":
        ("![책상 위 서류와 도장](/assets/images/ad-support-body.png "
         "\"신청 전에 서류 네 장과 1월 일정을 먼저 확인합니다.\")", "## 신청 전 확인할 다섯 줄"),
}


def crop_ratio(src: str, ratio: tuple[int, int], max_width: int) -> Image.Image:
    im = Image.open(src).convert("RGB")
    target = ratio[0] / ratio[1]
    w, h = im.size
    if w / h > target:
        new_w = round(h * target)
        left = (w - new_w) // 2
        im = im.crop((left, 0, left + new_w, h))
    else:
        new_h = round(w / target)
        top = int((h - new_h) * 0.42)
        im = im.crop((0, top, w, top + new_h))
    if im.width > max_width:
        im = im.resize((max_width, round(im.height * max_width / im.width)), Image.LANCZOS)
    return im


def main() -> int:
    path = os.path.join(IMG, "derivatives.json")
    manifest = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    for src_name, dst_name, ratio, width, headline in ITEMS:
        src = os.path.join(SRC, src_name)
        if not os.path.exists(src):
            print("[skip]", src_name, "(원본 없음 — 이미지 생성 먼저)")
            continue
        crop_ratio(src, ratio, width).save(os.path.join(IMG, dst_name), "PNG")
        webp = make_webp(dst_name, width)
        og = make_og(dst_name, headline) if headline else None
        manifest[dst_name] = {"webp": webp, "og": og}
        print("[ok]", dst_name, "->", webp, og or "")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2)

    if "--patch" not in sys.argv:
        print("frontmatter 는 건드리지 않았습니다(--patch 로 채울 수 있습니다).")
        return 0

    for rel, cover, cover_alt, og, og_alt in POSTS:
        fp = os.path.join(ROOT, rel)
        if not os.path.exists(os.path.join(IMG, cover)):
            print("[skip patch]", rel)
            continue
        text = open(fp, encoding="utf-8").read()
        text = re.sub(r"^cover:.*$", f"cover: /assets/images/{cover}", text, count=1, flags=re.M)
        text = re.sub(r"^cover_alt:.*$", f'cover_alt: "{cover_alt}"', text, count=1, flags=re.M)
        text = re.sub(r"^og_image:.*$", f"og_image: /assets/images/{og}", text, count=1, flags=re.M)
        text = re.sub(r"^og_image_alt:.*$", f'og_image_alt: "{og_alt}"', text, count=1, flags=re.M)
        body, anchor = BODY_LINES[rel]
        if body not in text and anchor in text:
            text = text.replace(anchor, body + "\n\n" + anchor, 1)
        open(fp, "w", encoding="utf-8").write(text)
        print("[patched]", rel)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
