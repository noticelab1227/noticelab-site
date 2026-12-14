#!/usr/bin/env python3
"""2026-12-08(Day 22) 인사이트 3편 이미지 파생본을 만듭니다.

day22/images/*.png (세로 원본)을 사이트용 가로 비율로 잘라
assets/images/ 에 넣고, WebP 파생본과 OG 카드를 만듭니다.

    python3 scripts/prepare_1208_images.py          # 파생본 생성
    python3 scripts/prepare_1208_images.py --patch  # 생성 + 글 frontmatter·본문 이미지 채우기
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
SRC = os.path.abspath(os.path.join(ROOT, "..", "day22", "images"))

# (원본, 사이트 파일명, 가로:세로, 최대폭, OG 문구)
ITEMS = [
    ("01-thumb.png", "pogok-receipt-thumbnail.png", (16, 9), 1692,
     ("12월 10일", "계산대의 3분")),
    ("01-body.png", "pogok-receipt-body.png", (4, 3), 1400, None),
    ("02-thumb.png", "fixed-cost-thumbnail.png", (16, 9), 1692,
     ("내년엔 없습니다", "고정비 25만원")),
    ("02-body.png", "fixed-cost-body.png", (4, 3), 1400, None),
    ("03-thumb.png", "january-booking-thumbnail.png", (16, 9), 1692,
     ("1월 예약", "12월에 정해집니다")),
    ("03-body.png", "january-booking-body.png", (4, 3), 1400, None),
]

POSTS = [
    ("posts/123-pogok-receipt-event-store-counter.md",
     "pogok-receipt-thumbnail.png", "비 그친 저녁, 작은 음식점 유리창에 붙은 안내 종이",
     "og-pogok-receipt-thumbnail.jpg", "12월 10일에 끝나는 동네 영수증 이벤트"),
    ("posts/124-fixed-cost-support-ends-2027.md",
     "fixed-cost-thumbnail.png", "12월 오후, 고지서와 계산기가 놓인 가게 카운터",
     "og-fixed-cost-thumbnail.jpg", "내년에는 고정비 25만원이 없습니다"),
    ("posts/125-january-reservation-bottlenecks.md",
     "january-booking-thumbnail.png", "12월 저녁, 계산대에서 작은 카드를 받아 드는 손님",
     "og-january-booking-thumbnail.jpg", "1월 예약을 막는 세 병목"),
]

BODY_LINES = {
    "posts/123-pogok-receipt-event-store-counter.md":
        ("![계산대에서 영수증을 건네는 손](/assets/images/pogok-receipt-body.png "
         "\"안내는 손님이 돈을 내는 순간에 보여야 읽힙니다.\")", "## 가게가 놓치는 3분은 어디서 생기나"),
    "posts/124-fixed-cost-support-ends-2027.md":
        ("![카운터에서 고지서 금액을 확인하는 손](/assets/images/fixed-cost-body.png "
         "\"고정비는 줄이는 대상이 아니라, 먼저 세어 두는 대상입니다.\")", "## 가게의 세 숫자부터 다시 세우기"),
    "posts/125-january-reservation-bottlenecks.md":
        ("![1월 달력과 펜이 놓인 카페 테이블](/assets/images/january-booking-body.png "
         "\"날짜를 정하는 순간은 대개 계산대 앞 30초입니다.\")", "## 통로는 하나로 줄이세요"),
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
