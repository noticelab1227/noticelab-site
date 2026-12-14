#!/usr/bin/env python3
"""2026-12-07(Day 21) 인사이트 3편 이미지 파생본을 만듭니다.

day21/images/*.png (세로 원본)을 사이트용 가로 비율로 잘라
assets/images/ 에 넣고, WebP 파생본과 OG 카드를 만듭니다.

    python3 scripts/prepare_1207_images.py          # 파생본 생성
    python3 scripts/prepare_1207_images.py --patch  # 생성 + 글 frontmatter·본문 이미지 채우기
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
SRC = os.path.abspath(os.path.join(ROOT, "..", "day21", "images"))

# (원본, 사이트 파일명, 가로:세로, 최대폭, OG 문구)
ITEMS = [
    ("01-thumb.png", "railway-suji-thumbnail.png", (16, 9), 1692,
     ("철도는 계획안에", "개통은 아닙니다")),
    ("01-body.png", "railway-suji-body.png", (4, 3), 1400, None),
    ("02-thumb.png", "smallbiz-budget-thumbnail.png", (16, 9), 1692,
     ("8조 5,871억", "그냥 오는 돈은 10만 원")),
    ("02-body.png", "smallbiz-budget-body.png", (4, 3), 1400, None),
    ("03-thumb.png", "place-list-thumbnail.png", (16, 9), 1692,
     ("12월 10일", "목록의 두 줄이 바뀝니다")),
    ("03-body.png", "place-list-body.png", (4, 3), 1400, None),
]

POSTS = [
    ("posts/120-railway-plan-rent-contract-suji-gwanggyo.md",
     "railway-suji-thumbnail.png", "비 갠 저녁, 가게 불빛이 비친 골목과 멀리 역사 입구",
     "og-railway-suji-thumbnail.jpg", "철도는 계획안에 들어갔습니다, 개통은 아닙니다"),
    ("posts/121-2027-smallbiz-budget-loan-vs-grant.md",
     "smallbiz-budget-thumbnail.png", "밤늦은 가게 카운터, 계산기와 노트, 창밖의 비",
     "og-smallbiz-budget-thumbnail.jpg", "8조 5,871억, 그냥 오는 돈은 10만 원"),
    ("posts/122-place-list-benefit-cards-december.md",
     "place-list-thumbnail.png", "휴대폰으로 동네 음식점 목록을 보는 손",
     "og-place-list-thumbnail.jpg", "12월 10일, 목록의 두 줄이 바뀝니다"),
]

BODY_LINES = {
    "posts/120-railway-plan-rent-contract-suji-gwanggyo.md":
        ("![비 갠 저녁 골목에 비친 가게 불빛](/assets/images/railway-suji-body.png "
         "\"역이 생기기 전에도 손님은 지금 이 길로 걸어옵니다.\")", "## 계약서에 '철도'를 쓰지 마세요"),
    "posts/121-2027-smallbiz-budget-loan-vs-grant.md":
        ("![매장 테이블 위 영수증과 계산 화면](/assets/images/smallbiz-budget-body.png "
         "\"융자와 보조금을 같은 칸에 넣으면 내년 계산이 틀어집니다.\")", "## 내년부터 달라지는 것 — 이차보전"),
    "posts/122-place-list-benefit-cards-december.md":
        ("![카운터에서 예약 화면을 확인하는 손](/assets/images/place-list-body.png "
         "\"혜택은 걸어 두는 것이 아니라 운영과 맞춰야 합니다.\")", "## 오늘 확인할 세 가지"),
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
