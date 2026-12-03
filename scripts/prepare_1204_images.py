#!/usr/bin/env python3
"""2026-12-04(Day 18) 인사이트 3편 이미지 파생본을 만듭니다.

이미지 크레딧이 충전된 뒤 `noticelab/day18/images/01~03-thumb.png`·`01~03-body.png`
6장을 만든 다음 이 스크립트를 실행하세요.

    python3 scripts/prepare_1204_images.py          # 파생본 생성
    python3 scripts/prepare_1204_images.py --patch  # 생성 + 글 frontmatter의 cover/og 채우기

그 뒤 `python3 build.py --clean && python3 verify.py --verbose` → commit → push.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.abspath(os.path.join(ROOT, "..", "day18", "images"))

# (원본, 사이트 파일명, 최대폭, OG 문구)
ITEMS = [
    ("01-thumb.png", "tongkeun-sale-thumbnail.png", 1600,
     ("지역화폐 20% 페이백", "목록에 없는 가게가 놓치는 손님")),
    ("01-body.png", "tongkeun-sale-body.png", 1400, None),
    ("02-thumb.png", "exchange-rate-thumbnail.png", 1600,
     ("환율 1,321원", "재료비는 언제 내려올까요")),
    ("02-body.png", "exchange-rate-body.png", 1400, None),
    ("03-thumb.png", "after-sale-thumbnail.png", 1600,
     ("행사 뒤 3주", "연락 세 번이면 충분합니다")),
    ("03-body.png", "after-sale-body.png", 1400, None),
]

# 글 파일 → (cover 파일명, alt, og 파일명, og alt)
POSTS = [
    ("posts/111-gyeonggi-tongkeun-sale-store-visibility.md",
     "tongkeun-sale-thumbnail.png", "겨울 오전 시장 골목에서 휴대폰을 든 손님",
     "og-tongkeun-sale-thumbnail.jpg", "지역화폐 20% 페이백, 목록에 없는 가게가 놓치는 손님"),
    ("posts/112-exchange-rate-1321-ingredient-cost.md",
     "exchange-rate-thumbnail.png", "카페 작업대 위 원두 봉투와 밀가루 자루",
     "og-exchange-rate-thumbnail.jpg", "환율 1,321원, 재료비는 언제 내려올까요"),
    ("posts/113-after-sale-three-weeks-return-visit.md",
     "after-sale-thumbnail.png", "저녁 카운터에서 휴대폰을 보는 사장님",
     "og-after-sale-thumbnail.jpg", "행사 뒤 3주, 연락 세 번이면 충분합니다"),
]

BODY_LINES = {
    "posts/111-gyeonggi-tongkeun-sale-store-visibility.md":
        ("![시장 골목에서 휴대폰으로 결제하는 손님](/assets/images/tongkeun-sale-body.png "
         "\"지역화폐는 카드형·앱 결제만 페이백됩니다.\")", "## 페이백은 2만 원부터입니다"),
    "posts/112-exchange-rate-1321-ingredient-cost.md":
        ("![카페 카운터 위의 원두 봉투와 계산기](/assets/images/exchange-rate-body.png "
         "\"계약 통화와 결제일을 모르면 환율은 원가에 반영되지 않습니다.\")", "## 숫자 둘 — 재고를 며칠 들고 있나"),
    "posts/113-after-sale-three-weeks-return-visit.md":
        ("![카운터에서 문자를 작성하는 사장님의 손](/assets/images/after-sale-body.png "
         "\"문자는 많이 보내는 것보다 시점이 중요합니다.\")", "## 보내기 전에 지켜야 할 세 줄"),
}


def main() -> int:
    path = os.path.join(IMG, "derivatives.json")
    manifest = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    for src_name, dst_name, width, headline in ITEMS:
        src = os.path.join(SRC, src_name)
        if not os.path.exists(src):
            print("[skip]", src_name, "(원본 없음 — 이미지 생성 먼저)")
            continue
        shutil.copyfile(src, os.path.join(IMG, dst_name))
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
        text = re.sub(r"^cover:.*$", f'cover: /assets/images/{cover}', text, count=1, flags=re.M)
        text = re.sub(r"^cover_alt:.*$", f'cover_alt: "{cover_alt}"', text, count=1, flags=re.M)
        text = re.sub(r"^og_image:.*$", f'og_image: /assets/images/{og}', text, count=1, flags=re.M)
        text = re.sub(r"^og_image_alt:.*$", f'og_image_alt: "{og_alt}"', text, count=1, flags=re.M)
        body, anchor = BODY_LINES[rel]
        if body not in text and anchor in text:
            text = text.replace(anchor, body + "\n\n" + anchor, 1)
        open(fp, "w", encoding="utf-8").write(text)
        print("[patched]", rel)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
