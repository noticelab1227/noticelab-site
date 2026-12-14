#!/usr/bin/env python3
"""2026-12-05(Day 19) 인사이트 3편 이미지 파생본을 만듭니다.

day19/images/*.png (3:4 세로 원본)을 사이트용 가로 비율로 잘라
assets/images/ 에 넣고, WebP 파생본과 OG 카드를 만듭니다.

    python3 scripts/prepare_1205_images.py          # 파생본 생성
    python3 scripts/prepare_1205_images.py --patch  # 생성 + 글 frontmatter·본문 이미지 채우기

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
SRC = os.path.abspath(os.path.join(ROOT, "..", "day19", "images"))

# (원본, 사이트 파일명, 가로:세로, 최대폭, OG 문구)
ITEMS = [
    ("01-thumb.png", "golmok-arcade-thumbnail.png", (16, 9), 1692,
     ("흥덕·신봉 골목형상점가", "온누리상품권 가맹 7일")),
    ("01-body.png", "golmok-arcade-body.png", (4, 3), 1400, None),
    ("02-thumb.png", "prospect-online-gap-thumbnail.png", (16, 9), 1692,
     ("내년이 더 어렵다 53.4%", "온라인에 이름 있는 가게는 덜 아팠다")),
    ("02-body.png", "prospect-online-gap-body.png", (4, 3), 1400, None),
    ("03-thumb.png", "woori-loan-thumbnail.png", (16, 9), 1692,
     ("5,000만 원 융자", "보증료까지 6.4%대")),
    ("03-body.png", "woori-loan-body.png", (4, 3), 1400, None),
]

POSTS = [
    ("posts/114-yongin-golmok-arcade-onnuri-signup.md",
     "golmok-arcade-thumbnail.png", "비 오는 골목 상가 앞에서 가게 창을 보는 손님",
     "og-golmok-arcade-thumbnail.jpg", "흥덕·신봉 골목형상점가, 온누리상품권 가맹 7일"),
    ("posts/115-2027-prospect-online-gap.md",
     "prospect-online-gap-thumbnail.png", "저녁 카운터에서 장부를 확인하는 사장님의 손",
     "og-prospect-online-gap-thumbnail.jpg", "내년이 더 어렵다 53.4%, 온라인에 이름 있는 가게는 덜 아팠다"),
    ("posts/116-woori-shinbo-50m-loan-check.md",
     "woori-loan-thumbnail.png", "아침 카운터에서 계산기로 상환액을 계산하는 손",
     "og-woori-loan-thumbnail.jpg", "5,000만 원 융자, 보증료까지 6.4%대"),
]

BODY_LINES = {
    "posts/114-yongin-golmok-arcade-onnuri-signup.md":
        ("![카운터 위 결제 단말기](/assets/images/golmok-arcade-body.png "
         "\"가맹 등록은 결제의 문을 여는 일입니다.\")", "## 신청할 때 내는 서류"),
    "posts/115-2027-prospect-online-gap.md":
        ("![휴대폰으로 매장 사진을 정리하는 손](/assets/images/prospect-online-gap-body.png "
         "\"새로 찍지 않아도, 이미 있는 사진으로 채울 수 있습니다.\")", "## 이 숫자를 읽을 때 조심할 것"),
    "posts/116-woori-shinbo-50m-loan-check.md":
        ("![영수증 옆에서 상환액을 계산하는 모습](/assets/images/woori-loan-body.png "
         "\"거치가 끝나는 13개월째부터 매달 나가는 금액을 먼저 계산합니다.\")",
         "## 문자·전화가 왔을 때 확인할 다섯 줄"),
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
