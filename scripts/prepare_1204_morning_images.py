#!/usr/bin/env python3
"""2026-12-04 08:00 회차(글 117~119) 이미지 준비.

이미지 생성 크레딧이 소진되어(429 insufficient_quota) 새 촬영분을 만들 수 없어,
보유 실사 스냅을 다른 구도로 다시 잘라 쓰고 파생본(WebP·OG)을 만듭니다.

    python3 scripts/prepare_1204_morning_images.py
"""

from __future__ import annotations

import json
import os
import sys

from PIL import Image, ImageEnhance

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prepare_images import IMG, make_og, make_webp  # noqa: E402

TARGET = (1086, 1448)

# 결과 이름: (원본, 가로 크롭 위치 0~1, 세로 크롭 위치 0~1, 줌 배율, 채도 보정)
CROPS = {
    "place-benefit-list-thumbnail.png": ("place-plus-filter-body.png", 0.42, 0.38, 1.18, 1.02),
    "place-benefit-list-body.png": ("place-badge-body.png", 0.55, 0.45, 1.24, 1.00),
    "delivery-prepay-fee-thumbnail.png": ("delivery-cap-thumbnail.png", 0.48, 0.40, 1.12, 1.02),
    "delivery-prepay-fee-body.png": ("pos-ranking-thumbnail.png", 0.46, 0.42, 1.28, 1.00),
    "review-agency-contract-thumbnail.png": ("auto-ad-counter-body.png", 0.42, 0.40, 1.15, 1.00),
    "review-agency-contract-body.png": ("review-receipt-counter.png", 0.50, 0.45, 1.22, 1.02),
}

HEADLINES = {
    "place-benefit-list-thumbnail.png": ("12월 10일부터", "목록에 혜택 두 칸"),
    "delivery-prepay-fee-thumbnail.png": ("카드 40만 원", "앱 결제 300만 원"),
    "review-agency-contract-thumbnail.png": ("보장한다는 문장", "계약서에서 확인"),
}


def recrop(src: str, dest: str, cx: float, cy: float, zoom: float, saturation: float) -> None:
    im = Image.open(os.path.join(IMG, src)).convert("RGB")
    w, h = im.size
    target_ratio = TARGET[0] / TARGET[1]

    # 잘라낼 영역: 3:4 비율 유지, zoom 만큼 확대
    base_w = min(w, h * target_ratio)
    crop_w = base_w / zoom
    crop_h = crop_w / target_ratio

    left = max(0.0, min(w - crop_w, cx * w - crop_w / 2))
    top = max(0.0, min(h - crop_h, cy * h - crop_h / 2))
    im = im.crop((round(left), round(top), round(left + crop_w), round(top + crop_h)))
    im = im.resize(TARGET, Image.LANCZOS)

    if saturation != 1.0:
        im = ImageEnhance.Color(im).enhance(saturation)
    im.save(os.path.join(IMG, dest), "PNG")


def main() -> int:
    for dest, (src, cx, cy, zoom, sat) in CROPS.items():
        recrop(src, dest, cx, cy, zoom, sat)
        print(f"[crop] {src} -> {dest}")

    manifest_path = os.path.join(IMG, "derivatives.json")
    manifest = {}
    if os.path.exists(manifest_path):
        with open(manifest_path, encoding="utf-8") as fh:
            manifest = json.load(fh)

    for name in CROPS:
        webp = make_webp(name, 1600 if name.endswith("thumbnail.png") else 1400)
        og = make_og(name, HEADLINES[name]) if name in HEADLINES else None
        manifest[name] = {"webp": webp, "og": og}
        print(f"[ok] {name} -> {webp}" + (f", {og}" if og else ""))

    with open(manifest_path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
