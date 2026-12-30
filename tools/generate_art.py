#!/usr/bin/env python3
"""Generate the 32x32 pixel-art textures, pack icon and README preview."""
from __future__ import annotations

import json
import math
import random
import re
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "resourcepack"
ITEM_DIR = PACK / "assets" / "foodpack" / "textures" / "item"
DOCS = ROOT / "docs"
SONION_DIR = ROOT / "tools" / "sonioncooking"
SONION_TEX_DIR = SONION_DIR / "textures"
SONION_MODEL_DIR = SONION_DIR / "models"

Color = tuple[int, int, int, int]


def sonion_texture(name: str) -> Image.Image:
    """Loads one 16x16 texture from the SonionCooking source assets in tools/."""
    with Image.open(SONION_TEX_DIR / f"{name}.png") as image:
        return image.convert("RGBA")


def c(hex_code: str) -> Color:
    hex_code = hex_code.lstrip("#")
    return (int(hex_code[0:2], 16), int(hex_code[2:4], 16), int(hex_code[4:6], 16), 255)


class Canvas:
    def __init__(self, width: int = 32, height: int = 32) -> None:
        self.width = width
        self.height = height
        self.img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        self.px = self.img.load()

    def p(self, x: int, y: int, color: Color) -> None:
        if 0 <= x < self.width and 0 <= y < self.height:
            self.px[x, y] = color

    def hline(self, x0: int, x1: int, y: int, color: Color) -> None:
        for x in range(x0, x1 + 1):
            self.p(x, y, color)

    def vline(self, x: int, y0: int, y1: int, color: Color) -> None:
        for y in range(y0, y1 + 1):
            self.p(x, y, color)

    def rect(self, x0: int, y0: int, x1: int, y1: int, color: Color) -> None:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.p(x, y, color)

    def rrect(self, x0: int, y0: int, x1: int, y1: int, radius: int, color: Color) -> None:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                dx = max(x0 + radius - x, 0, x - (x1 - radius))
                dy = max(y0 + radius - y, 0, y - (y1 - radius))
                if dx * dx + dy * dy <= radius * radius:
                    self.p(x, y, color)

    def ellipse(self, x0: int, y0: int, x1: int, y1: int, color: Color) -> None:
        cx = (x0 + x1) / 2
        cy = (y0 + y1) / 2
        rx = (x1 - x0) / 2
        ry = (y1 - y0) / 2
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if rx == 0 or ry == 0:
                    continue
                if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0:
                    self.p(x, y, color)

    def poly(self, points: list[tuple[int, int]], color: Color) -> None:
        ImageDraw.Draw(self.img).polygon(points, fill=color)
        self.px = self.img.load()

    def save(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        self.img.save(path)


# ---------------------------------------------------------------------------
# Burger
# ---------------------------------------------------------------------------
def make_burger() -> Image.Image:
    cv = Canvas()
    OUT = c("#4A1E0A")
    BUN_DARK = c("#8E4616")
    BUN_MID = c("#D97B21")
    BUN_LIGHT = c("#F2A13C")
    BUN_HI = c("#FFC96A")
    SESAME = c("#FFF1C9")
    SESAME_SH = c("#E7BE7A")
    LET_DARK = c("#2C651D")
    LET_MID = c("#4F962A")
    LET_LIGHT = c("#8DCE4B")
    LET_HI = c("#BCE56E")
    TOM_DARK = c("#7E1B0E")
    TOM_MID = c("#C8321F")
    TOM_LIGHT = c("#EE5638")
    TOM_HI = c("#FF8A62")
    CHEESE_DARK = c("#C98613")
    CHEESE = c("#FFD23F")
    CHEESE_LIGHT = c("#FFEE9A")
    PATTY_OUT = c("#2D1106")
    PATTY = c("#54250E")
    PATTY_LIGHT = c("#763A17")
    PATTY_CHAR = c("#1E0A03")

    # Bottom bun (behind everything else).
    cv.rrect(3, 24, 28, 29, 3, OUT)
    cv.rrect(4, 24, 27, 28, 2, BUN_DARK)
    cv.rrect(5, 24, 26, 27, 2, BUN_MID)
    cv.hline(7, 24, 24, BUN_LIGHT)
    cv.hline(8, 21, 25, BUN_LIGHT)
    cv.hline(10, 15, 26, BUN_HI)
    cv.p(6, 25, BUN_LIGHT)
    cv.p(25, 25, BUN_LIGHT)
    cv.p(9, 27, BUN_DARK)
    cv.p(16, 27, BUN_DARK)
    cv.p(22, 27, BUN_DARK)
    cv.p(24, 26, BUN_DARK)

    # Beef patty.
    cv.rrect(3, 19, 29, 25, 2, PATTY_OUT)
    cv.rrect(4, 19, 28, 24, 2, PATTY)
    cv.hline(6, 25, 20, PATTY_LIGHT)
    for x, y in [(6, 21), (9, 22), (12, 20), (15, 22), (17, 21), (20, 23), (23, 21), (25, 22), (8, 23), (13, 23), (19, 20), (26, 20)]:
        cv.p(x, y, PATTY_LIGHT)
    for x, y in [(5, 22), (10, 23), (14, 21), (18, 23), (22, 22), (27, 23), (11, 20), (24, 24), (7, 20)]:
        cv.p(x, y, PATTY_CHAR)
    cv.hline(5, 27, 24, PATTY_OUT)

    # Melted cheese with drips over the patty.
    cv.hline(5, 27, 18, CHEESE_DARK)
    cv.hline(6, 26, 17, CHEESE)
    cv.hline(8, 23, 18, CHEESE_LIGHT)
    for x, y0, y1, col in [
        (5, 19, 21, CHEESE), (6, 19, 23, CHEESE), (7, 19, 21, CHEESE_LIGHT),
        (13, 19, 21, CHEESE), (14, 19, 22, CHEESE), (15, 19, 20, CHEESE_LIGHT),
        (23, 19, 22, CHEESE), (24, 19, 24, CHEESE), (25, 19, 21, CHEESE_LIGHT),
    ]:
        cv.vline(x, y0, y1, col)
        cv.p(x, y1 + 1, CHEESE_DARK)
    cv.p(6, 19, CHEESE_LIGHT)
    cv.p(24, 20, CHEESE_LIGHT)

    # Tomato slices.
    cv.rrect(4, 15, 28, 19, 2, TOM_DARK)
    cv.rrect(5, 15, 27, 18, 2, TOM_MID)
    cv.hline(7, 25, 15, TOM_LIGHT)
    cv.hline(15, 23, 15, TOM_HI)
    # Slice seams and shine.
    for x in (10, 16, 22):
        cv.vline(x, 16, 18, TOM_DARK)
    for x, y in [(6, 17), (8, 16), (12, 17), (14, 16), (18, 17), (20, 16), (24, 17), (26, 16)]:
        cv.p(x, y, TOM_LIGHT)
    cv.p(7, 16, TOM_HI)
    cv.p(13, 17, TOM_HI)
    cv.p(19, 16, TOM_HI)
    cv.hline(6, 26, 19, TOM_DARK)

    # Top bun dome (clipped at the lettuce line).
    bun = Canvas()
    bun.ellipse(2, 2, 29, 22, OUT)
    bun.ellipse(3, 3, 28, 21, BUN_DARK)
    bun.ellipse(4, 4, 27, 20, BUN_MID)
    # Lower edge shading.
    for y in range(11, 15):
        for x in range(1, 31):
            if bun.px[x, y][3] and (x + y) % 2 == 0:
                bun.p(x, y, BUN_DARK)
    bun.ellipse(4, 4, 25, 14, BUN_MID)
    bun.ellipse(6, 4, 24, 12, BUN_LIGHT)
    bun.ellipse(8, 4, 19, 9, BUN_HI)
    # Keep only the dome above the bun's base line.
    for y in range(13, 32):
        for x in range(32):
            bun.px[x, y] = (0, 0, 0, 0)
    cv.img.alpha_composite(bun.img)

    # Sesame seeds on the top bun.
    seeds = [(10, 6), (15, 5), (19, 7), (8, 9), (13, 9), (21, 9), (24, 8), (6, 11), (17, 11), (11, 12), (22, 11)]
    for x, y in seeds:
        cv.p(x, y, SESAME_SH)
        cv.p(x + 1, y, SESAME)
        cv.p(x + 1, y - 1, SESAME)
        cv.p(x, y, SESAME)
    cv.p(12, 7, SESAME)
    cv.p(16, 8, SESAME)

    # Lettuce ruffle under the bun, with a couple of leaves on top.
    lettuce = [
        # (x0, y0, x1, y1, radius, colour)
        (2, 13, 7, 17, 2, LET_DARK),
        (25, 13, 30, 17, 2, LET_DARK),
        (6, 13, 12, 17, 2, LET_DARK),
        (13, 13, 19, 17, 2, LET_DARK),
        (20, 13, 26, 17, 2, LET_DARK),
        (3, 14, 6, 16, 1, LET_MID),
        (26, 14, 29, 16, 1, LET_MID),
        (7, 14, 11, 16, 1, LET_MID),
        (14, 14, 18, 16, 1, LET_MID),
        (21, 14, 25, 16, 1, LET_MID),
    ]
    for x0, y0, x1, y1, r, col in lettuce:
        cv.rrect(x0, y0, x1, y1, r, col)
    # Wavy highlights along the leafy edge.
    for x, y, col in [
        (3, 15, LET_LIGHT), (4, 14, LET_LIGHT), (5, 15, LET_HI),
        (8, 15, LET_LIGHT), (9, 14, LET_HI), (10, 15, LET_LIGHT),
        (11, 16, LET_DARK), (13, 16, LET_LIGHT), (15, 15, LET_HI),
        (16, 14, LET_LIGHT), (17, 15, LET_LIGHT), (18, 16, LET_DARK),
        (21, 15, LET_LIGHT), (22, 14, LET_LIGHT), (23, 15, LET_HI),
        (26, 15, LET_LIGHT), (27, 14, LET_LIGHT), (28, 15, LET_LIGHT),
        (6, 16, LET_MID), (14, 16, LET_MID), (20, 16, LET_DARK),
        (25, 16, LET_MID),
        (2, 14, LET_DARK), (29, 16, LET_DARK), (7, 17, LET_DARK),
        (12, 17, LET_MID), (19, 17, LET_DARK), (24, 17, LET_MID),
    ]:
        cv.p(x, y, col)
    # A crisp dark edge under the top bun.
    cv.hline(4, 27, 13, BUN_DARK)
    cv.hline(6, 25, 12, OUT)
    cv.p(5, 12, BUN_DARK)
    cv.p(26, 12, BUN_DARK)

    return cv.img


# ---------------------------------------------------------------------------
# Orange Juice
# ---------------------------------------------------------------------------
def make_orange_juice() -> Image.Image:
    cv = Canvas()
    OUT = c("#5E2C0C")
    JUICE_DARK = c("#C86A17")
    JUICE = c("#F09C27")
    JUICE_LIGHT = c("#FFC247")
    JUICE_HI = c("#FFE18A")
    CAP_OUT = c("#0B2E2B")
    CAP_DARK = c("#14504A")
    CAP_MID = c("#23786C")
    CAP_LIGHT = c("#43AFA0")
    CAP_HI = c("#8CE0CF")
    LABEL_EDGE = c("#D6BE97")
    LABEL_SHADOW = c("#B89B72")
    LABEL = c("#FFF9EA")
    LABEL_SOFT = c("#F4E8D2")
    INK = c("#B6371D")
    FRUIT_OUT = c("#A84A10")
    FRUIT = c("#F28A1C")
    FRUIT_LIGHT = c("#FFB347")
    FRUIT_HI = c("#FFD67A")
    LEAF_OUT = c("#2D641D")
    LEAF = c("#66A83A")

    # Bottle silhouette rows (inclusive x ranges, outer outline colour).
    silhouette = {
        1: (13, 18), 2: (12, 19), 3: (12, 19), 4: (12, 19), 5: (13, 18),
        6: (13, 18), 7: (13, 18), 8: (13, 18), 9: (13, 18),
        10: (12, 19), 11: (11, 20), 12: (10, 21), 13: (9, 22), 14: (8, 23),
        15: (7, 24), 16: (7, 24), 17: (7, 24), 18: (7, 24), 19: (7, 24),
        20: (7, 24), 21: (7, 24), 22: (7, 24), 23: (7, 24), 24: (7, 24),
        25: (7, 24), 26: (7, 24), 27: (7, 24), 28: (7, 24), 29: (8, 23),
        30: (10, 21),
    }
    for y, (x0, x1) in silhouette.items():
        cv.hline(x0, x1, y, OUT)
    # Fill the interior with juice, leaving a one-pixel outline.
    for y, (x0, x1) in silhouette.items():
        if y <= 9:
            continue
        for x in range(x0 + 1, x1):
            cv.p(x, y, JUICE)
    # Neck fill.
    for y in range(6, 10):
        x0, x1 = silhouette[y]
        cv.hline(x0 + 1, x1 - 1, y, JUICE)
    # Shading and shine on the glass.
    for y in range(10, 30):
        x0, x1 = silhouette[y]
        cv.p(x0 + 1, y, JUICE_LIGHT)
        cv.p(x1 - 1, y, JUICE_DARK)
        if x1 - x0 >= 10:
            cv.p(x1 - 2, y, JUICE_DARK if y % 3 == 0 else JUICE)
    for y in range(11, 15):
        x0, x1 = silhouette[y]
        cv.p(x0 + 2, y, JUICE_HI)
    cv.vline(8, 16, 27, JUICE_LIGHT)
    cv.vline(9, 16, 28, JUICE_HI)
    cv.vline(23, 16, 28, JUICE_DARK)
    cv.vline(22, 16, 28, JUICE_LIGHT if False else JUICE)
    # Bottom highlight.
    cv.hline(10, 21, 29, JUICE_LIGHT)
    cv.p(11, 29, JUICE_HI)
    cv.p(12, 29, JUICE_HI)

    # Cap.
    for y in range(1, 6):
        x0, x1 = silhouette[y]
        cv.hline(x0, x1, y, CAP_OUT)
    cv.hline(13, 18, 1, CAP_OUT)
    cv.hline(13, 18, 2, CAP_DARK)
    cv.hline(13, 18, 3, CAP_MID)
    cv.hline(13, 18, 4, CAP_MID)
    cv.hline(14, 17, 5, CAP_DARK)
    cv.hline(13, 15, 2, CAP_LIGHT)
    cv.p(12, 3, CAP_LIGHT)
    cv.hline(12, 14, 3, CAP_LIGHT)
    cv.p(12, 4, CAP_MID)
    cv.p(13, 2, CAP_HI)
    cv.p(14, 2, CAP_HI)
    cv.p(13, 3, CAP_HI)
    # Cap ridges.
    for x in (15, 17, 19):
        cv.vline(x, 2, 4, CAP_DARK)
    cv.p(19, 2, CAP_MID)
    cv.p(19, 3, CAP_MID)
    cv.p(19, 4, CAP_MID)
    cv.hline(13, 18, 5, CAP_OUT)
    cv.p(13, 4, CAP_DARK)
    cv.p(18, 4, CAP_DARK)
    # Cap rim highlight.
    cv.p(14, 4, CAP_LIGHT)
    cv.p(15, 4, CAP_MID)
    # Separation between cap and neck.
    cv.hline(13, 18, 6, OUT)
    cv.p(13, 6, OUT)
    # Neck shine.
    cv.vline(14, 7, 9, JUICE_HI)
    cv.p(17, 8, JUICE_DARK)
    cv.p(17, 9, JUICE_DARK)

    # Label.
    cv.rrect(10, 15, 21, 27, 1, LABEL_SHADOW)
    cv.rrect(10, 15, 21, 26, 1, LABEL_EDGE)
    cv.rrect(11, 16, 20, 26, 1, LABEL)
    cv.hline(12, 19, 16, LABEL_SOFT)
    cv.hline(12, 19, 15, LABEL_EDGE)
    cv.vline(10, 16, 26, LABEL_EDGE)
    cv.p(21, 26, LABEL_SHADOW)
    cv.p(21, 27, LABEL_SHADOW)
    cv.hline(11, 20, 27, LABEL_SHADOW)
    # Little "OJ" mark in warm red.
    letter_o = ["###", "#.#", "#.#", "#.#", "###"]
    letter_j = ["###", "..#", "..#", "..#", "##."]
    for dy, row in enumerate(letter_o):
        for dx, ch in enumerate(row):
            if ch == "#":
                cv.p(12 + dx, 17 + dy, INK)
    for dy, row in enumerate(letter_j):
        for dx, ch in enumerate(row):
            if ch == "#":
                cv.p(16 + dx, 17 + dy, INK)
    # Orange fruit illustration.
    for y in range(22, 27):
        for x in range(12, 19):
            if ((x - 15) ** 2) / 9.0 + ((y - 24) ** 2) / 4.0 <= 1.0:
                cv.p(x, y, FRUIT)
    for x, y, col in [
        (12, 24, FRUIT_OUT), (13, 22, FRUIT_OUT), (14, 22, FRUIT_LIGHT), (15, 22, FRUIT_LIGHT),
        (16, 22, FRUIT_LIGHT), (17, 22, FRUIT_OUT), (18, 24, FRUIT_OUT), (18, 25, FRUIT_OUT),
        (13, 25, FRUIT_OUT), (14, 26, FRUIT_OUT), (15, 26, FRUIT_OUT), (16, 26, FRUIT_OUT),
        (17, 25, FRUIT_OUT), (13, 23, FRUIT_LIGHT), (14, 23, FRUIT_HI), (15, 23, FRUIT_HI),
        (16, 23, FRUIT_LIGHT), (14, 24, FRUIT_HI), (15, 24, FRUIT_LIGHT), (16, 24, FRUIT),
        (12, 24, FRUIT_LIGHT),
    ]:
        cv.p(x, y, col)
    # Leaf.
    cv.p(16, 21, LEAF_OUT)
    cv.p(17, 21, LEAF)
    cv.p(18, 21, LEAF_OUT)
    cv.p(17, 22, LEAF_OUT)
    cv.p(16, 22, FRUIT_LIGHT)
    cv.p(19, 21, LEAF)
    cv.p(18, 22, LEAF)
    # Glass highlight over the label edge.
    cv.p(11, 24, JUICE_HI)
    cv.p(20, 20, JUICE_HI)
    cv.p(20, 24, JUICE_HI)

    return cv.img


# ---------------------------------------------------------------------------
# Grilled Cheese
# ---------------------------------------------------------------------------
def make_grilled_cheese() -> Image.Image:
    cv = Canvas()
    CRUST_OUT = c("#53230C")
    CRUST_DARK = c("#7B3511")
    CRUST = c("#A9551B")
    CRUST_LIGHT = c("#C97727")
    BREAD_DARK = c("#C66B1C")
    BREAD = c("#E78B25")
    BREAD_LIGHT = c("#F9A63A")
    BREAD_HI = c("#FFC55E")
    TOAST = c("#B75A18")
    TOAST_DARK = c("#8F3F12")
    CHEESE_OUT = c("#C78312")
    CHEESE = c("#FFD23F")
    CHEESE_LIGHT = c("#FFE88A")
    CHEESE_HI = c("#FFF4C2")
    CHEESE_PALE = c("#FFF0BE")

    # Bottom slice: visible as a dark crust edge on the right and bottom.
    cv.rrect(6, 11, 30, 27, 4, CRUST_OUT)
    cv.rrect(7, 11, 29, 26, 4, CRUST_DARK)
    cv.rrect(8, 12, 28, 25, 3, CRUST)
    cv.rrect(9, 12, 27, 24, 3, BREAD)
    cv.hline(11, 25, 13, CRUST_LIGHT)
    cv.hline(10, 26, 24, BREAD_DARK)
    # Bottom crust texture.
    for x, y, col in [
        (25, 14, CRUST_LIGHT), (26, 18, CRUST_LIGHT), (25, 22, CRUST_LIGHT),
        (27, 15, CRUST_DARK), (28, 20, CRUST_DARK), (27, 23, CRUST_DARK),
        (11, 25, CRUST_LIGHT), (15, 26, CRUST), (20, 25, CRUST_LIGHT),
        (17, 25, CRUST_DARK), (23, 26, CRUST_DARK), (29, 22, CRUST_OUT),
        (30, 18, CRUST_OUT), (12, 26, CRUST_DARK),
    ]:
        cv.p(x, y, col)

    # Melted cheese layer running between the two slices.
    for x in range(9, 25):
        cv.p(x, 20, CHEESE_OUT)
        cv.p(x, 21, CHEESE if x % 5 else CHEESE_LIGHT)
    for x, y0, y1, col in [
        (8, 21, 24, CHEESE), (9, 21, 23, CHEESE_LIGHT),
        (14, 21, 24, CHEESE), (15, 21, 25, CHEESE_LIGHT), (16, 21, 23, CHEESE),
        (21, 21, 25, CHEESE), (22, 21, 26, CHEESE_LIGHT), (23, 21, 24, CHEESE),
        (24, 20, 23, CHEESE),
    ]:
        for y in range(y0, y1 + 1):
            cv.p(x, y, col)
        cv.p(x, y1 + 1, CHEESE_OUT)
    cv.p(8, 24, CHEESE_OUT)
    cv.p(15, 25, CHEESE_OUT)
    cv.p(22, 26, CHEESE_OUT)

    # Top slice: golden toast with toasted spots and a pale cheesy centre.
    cv.rrect(1, 4, 25, 21, 4, CRUST_OUT)
    cv.rrect(2, 5, 24, 20, 4, CRUST_DARK)
    cv.rrect(3, 5, 23, 19, 3, CRUST)
    cv.rrect(4, 6, 22, 18, 2, BREAD_DARK)
    cv.rrect(4, 6, 22, 17, 2, BREAD)
    # Top-left warmth.
    cv.rrect(5, 6, 20, 13, 2, BREAD_LIGHT)
    cv.hline(7, 17, 6, BREAD_HI)
    cv.hline(6, 12, 7, BREAD_HI)
    cv.hline(8, 10, 8, BREAD_HI)
    # Toasted patches, deliberately irregular like the reference art.
    for x, y, col in [
        (5, 9, TOAST), (6, 9, TOAST), (7, 12, TOAST), (8, 12, TOAST), (8, 13, TOAST),
        (11, 9, BREAD_HI), (12, 9, BREAD_HI), (13, 10, BREAD_HI), (14, 10, BREAD_HI),
        (10, 11, TOAST), (11, 11, TOAST), (15, 8, TOAST), (16, 8, TOAST),
        (18, 8, BREAD_HI), (19, 8, BREAD_HI), (20, 9, BREAD_HI),
        (17, 11, TOAST), (18, 11, TOAST), (19, 12, TOAST), (20, 12, TOAST),
        (5, 15, TOAST), (6, 15, TOAST), (7, 16, TOAST), (9, 16, TOAST),
        (11, 14, CHEESE_PALE), (12, 14, CHEESE_PALE), (13, 14, CHEESE_LIGHT),
        (14, 15, CHEESE_LIGHT), (15, 15, CHEESE), (16, 15, CHEESE_LIGHT),
        (11, 15, CHEESE), (12, 16, CHEESE), (13, 16, CHEESE_LIGHT), (14, 17, CHEESE),
        (15, 17, CHEESE_OUT), (19, 16, TOAST_DARK), (20, 16, TOAST_DARK),
        (5, 17, TOAST_DARK), (6, 17, TOAST), (17, 17, TOAST), (18, 16, TOAST),
        (8, 8, TOAST_DARK), (9, 8, TOAST), (20, 14, TOAST), (21, 11, BREAD_HI),
        (7, 10, TOAST), (10, 7, TOAST), (16, 12, TOAST),
    ]:
        cv.p(x, y, col)
    # Pale melted cheese areas near the top-right, like the reference image.
    for x, y, col in [
        (17, 6, CHEESE_PALE), (18, 6, CHEESE_HI), (19, 7, CHEESE_HI), (20, 7, CHEESE_PALE),
        (18, 7, CHEESE_LIGHT), (19, 6, CHEESE_HI), (21, 8, CHEESE_LIGHT),
        (16, 7, CHEESE_LIGHT), (17, 7, CHEESE_PALE), (20, 8, CHEESE_LIGHT),
        (7, 11, CHEESE_LIGHT), (8, 11, CHEESE_PALE), (6, 12, CHEESE_LIGHT),
        (18, 13, CHEESE_PALE), (19, 13, CHEESE_LIGHT), (20, 13, CHEESE_LIGHT),
        (14, 12, CHEESE_LIGHT), (15, 12, CHEESE_PALE), (16, 13, CHEESE_LIGHT),
        (10, 13, CHEESE_LIGHT), (9, 14, CHEESE), (10, 14, CHEESE_PALE),
    ]:
        cv.p(x, y, col)
    # Diagonal grill marks on the top slice.
    for i in range(4):
        cv.p(6 + i, 10 + i, TOAST_DARK)
        cv.p(7 + i, 10 + i, TOAST)
    for i in range(5):
        cv.p(15 + i, 13 + i, TOAST_DARK if i < 3 else TOAST)
    # Bright edges.
    cv.hline(4, 20, 5, CRUST_LIGHT)
    cv.hline(3, 21, 6, BREAD)
    cv.hline(25, 25, 14, CRUST_OUT)
    cv.vline(1, 8, 17, CRUST_OUT)
    cv.vline(22, 8, 15, CRUST_LIGHT)
    cv.p(23, 10, CRUST_LIGHT)
    cv.p(24, 13, CRUST)
    # Front lip of the top slice.
    cv.hline(4, 23, 19, CRUST_DARK)
    cv.hline(6, 21, 19, CRUST)
    cv.hline(8, 19, 18, BREAD_LIGHT)
    for x, y, col in [
        (6, 18, CHEESE_LIGHT), (7, 18, CHEESE), (8, 18, CHEESE_LIGHT),
        (17, 18, CHEESE_LIGHT), (18, 18, CHEESE), (19, 18, CHEESE_LIGHT),
        (12, 18, BREAD_HI), (13, 18, BREAD_HI),
    ]:
        cv.p(x, y, col)
    # Extra cheese drip over the bottom slice's right corner.
    for x, y, col in [
        (22, 18, CHEESE), (23, 18, CHEESE_LIGHT), (24, 18, CHEESE), (25, 19, CHEESE),
        (24, 19, CHEESE_LIGHT), (25, 20, CHEESE), (26, 20, CHEESE_OUT), (25, 21, CHEESE_OUT),
    ]:
        cv.p(x, y, col)

    return cv.img


# ---------------------------------------------------------------------------
# Mozzarella Sticks
# ---------------------------------------------------------------------------
def thick_line(cv: Canvas, x0: int, y0: int, x1: int, y1: int, width: int, color: Color) -> None:
    ImageDraw.Draw(cv.img).line((x0, y0, x1, y1), fill=color, width=width)
    cv.px = cv.img.load()


def make_mozzarella_sticks() -> Image.Image:
    cv = Canvas()
    OUT = c("#4A2A08")
    CRUMB_DARK = c("#8A5210")
    CRUMB_SPOT = c("#A96A14")
    GOLD_DARK = c("#C8851F")
    GOLD = c("#EDB43A")
    GOLD_LIGHT = c("#FFD866")
    GOLD_HI = c("#FFEFA8")
    MOZZ_OUT = c("#B8A26A")
    MOZZ_SH = c("#E8D9AE")
    MOZZ = c("#FFF6DC")
    MOZZ_HI = c("#FFFFFF")
    SAUCE_OUT = c("#6E1B0E")
    SAUCE_DARK = c("#A32616")
    SAUCE = c("#D23B22")
    SAUCE_LIGHT = c("#F0654A")
    SAUCE_HI = c("#FFB08A")
    HERB = c("#5E9A3A")

    def stick(x0: int, y0: int, x1: int, y1: int) -> None:
        thick_line(cv, x0, y0, x1, y1, 9, OUT)
        thick_line(cv, x0, y0, x1, y1, 7, CRUMB_DARK)
        thick_line(cv, x0, y0, x1, y1, 5, GOLD)
        thick_line(cv, x0 - 1, y0 - 1, x1 - 1, y1 - 1, 2, GOLD_LIGHT)

    # Back stick runs from upper-left to lower-right.
    stick(7, 6, 23, 22)
    # Front stick runs from lower-left to upper-right.
    stick(7, 25, 25, 7)

    # Breadcrumb speckles: swap a deterministic subset of pixels.
    for y in range(32):
        for x in range(32):
            r, g, b, a = cv.px[x, y]
            if a == 0:
                continue
            if (r, g, b) == CRUMB_DARK[:3] and (x * 5 + y * 11) % 4 == 0:
                cv.px[x, y] = GOLD_DARK
            elif (r, g, b) == GOLD[:3] and (x * 7 + y * 3) % 5 == 0:
                cv.px[x, y] = GOLD_HI
            elif (r, g, b) == GOLD[:3] and (x * 3 + y * 7) % 7 == 0:
                cv.px[x, y] = CRUMB_SPOT

    # Mozzarella showing at the broken top end of the front stick.
    cv.ellipse(23, 4, 28, 9, MOZZ_OUT)
    cv.ellipse(24, 5, 27, 8, MOZZ)
    cv.p(24, 5, MOZZ_HI)
    cv.p(24, 6, MOZZ_HI)
    cv.p(26, 8, MOZZ_SH)
    # Soft cheese drip.
    cv.vline(25, 9, 11, MOZZ_OUT)
    cv.vline(26, 9, 12, MOZZ_OUT)
    cv.vline(25, 9, 10, MOZZ)
    cv.vline(26, 9, 11, MOZZ)
    cv.p(25, 11, MOZZ_SH)
    cv.p(26, 12, MOZZ_OUT)

    # Marinara dipping cup at the bottom-right.
    cv.rrect(21, 24, 30, 30, 2, SAUCE_OUT)
    cv.rrect(22, 25, 29, 29, 1, SAUCE_DARK)
    cv.ellipse(21, 23, 29, 27, SAUCE_OUT)
    cv.ellipse(22, 24, 28, 26, SAUCE)
    cv.ellipse(23, 24, 27, 25, SAUCE_LIGHT)
    cv.hline(24, 26, 24, SAUCE_HI)
    cv.p(23, 27, SAUCE_LIGHT)
    cv.p(24, 28, SAUCE_LIGHT)
    cv.p(27, 27, SAUCE)

    # Herb flakes.
    for x, y in [(5, 14), (6, 15), (17, 12), (19, 14), (12, 21)]:
        cv.p(x, y, HERB)
    return cv.img


# ---------------------------------------------------------------------------
# Block of Cheese
# ---------------------------------------------------------------------------
def make_block_of_cheese() -> Image.Image:
    cv = Canvas()
    OUT = c("#5A3A08")
    SHADE = c("#B87812")
    DARK = c("#D99A16")
    MID = c("#F0B92C")
    BASE = c("#FFD446")
    LIGHT = c("#FFE37F")
    HI = c("#FFF5C4")
    HOLE = c("#C98A16")
    HOLE_DARK = c("#A96A0E")
    HOLE_EDGE = c("#FFF0B0")

    # Outline hexagon.
    for points, color in [
        ([(16, 1), (31, 8), (31, 23), (16, 31), (1, 23), (1, 8)], OUT),
        ([(16, 4), (28, 9), (16, 14), (4, 9)], BASE),
        ([(4, 11), (16, 16), (16, 28), (4, 22)], MID),
        ([(16, 16), (28, 11), (28, 22), (16, 28)], DARK),
        # Top face highlight covering the left half.
        ([(16, 4), (22, 6), (10, 11), (4, 9)], LIGHT),
    ]:
        cv.poly(points, color)

    # Top shine.
    cv.hline(13, 17, 5, HI)
    cv.p(12, 6, HI)
    cv.p(18, 6, HI)
    # Edge lights on the side faces.
    cv.vline(5, 12, 21, LIGHT)
    cv.vline(6, 13, 20, LIGHT)
    cv.p(5, 12, HI)
    cv.p(6, 13, HI)
    cv.vline(28, 12, 20, SHADE)
    cv.vline(27, 12, 20, SHADE)
    cv.p(16, 16, LIGHT)
    cv.p(17, 16, LIGHT)
    cv.hline(5, 15, 22, SHADE)
    cv.hline(17, 27, 22, SHADE)

    # Holes on the top face.
    for x0, y0, x1, y1 in [(8, 8, 11, 10), (18, 7, 21, 9), (13, 11, 15, 12)]:
        cv.ellipse(x0, y0, x1, y1, HOLE)
        cv.p(x0, y0, HOLE_DARK)
        cv.p(x1, y1, HOLE_EDGE)
    # Holes on the left face.
    for x0, y0, x1, y1 in [(7, 14, 10, 17), (10, 19, 12, 21), (6, 19, 7, 20)]:
        cv.ellipse(x0, y0, x1, y1, HOLE)
        cv.p(x0, y0, HOLE_DARK)
        cv.p(x1, y1, LIGHT)
    # Holes on the right face.
    for x0, y0, x1, y1 in [(19, 14, 22, 17), (21, 19, 24, 21), (18, 23, 20, 24)]:
        cv.ellipse(x0, y0, x1, y1, HOLE_DARK)
        cv.p(x0, y0, HOLE)
        cv.p(x1, y1, MID)
    return cv.img


# ---------------------------------------------------------------------------
# Cheese Armor item sprites
# ---------------------------------------------------------------------------
CHEESE_OUT = "#5A3A08"
CHEESE_SHADE = "#C98A16"
CHEESE_DARK = "#E0A420"
CHEESE_BASE = "#FFD446"
CHEESE_LIGHT = "#FFE37F"
CHEESE_HI = "#FFF5C4"
CHEESE_HOLE = "#C98A16"
CHEESE_HOLE_DARK = "#A96A0E"
CHEESE_HOLE_LIGHT = "#FFF0B0"


def cheese_colors() -> dict[str, Color]:
    return {
        "out": c(CHEESE_OUT),
        "shade": c(CHEESE_SHADE),
        "dark": c(CHEESE_DARK),
        "base": c(CHEESE_BASE),
        "light": c(CHEESE_LIGHT),
        "hi": c(CHEESE_HI),
        "hole": c(CHEESE_HOLE),
        "hole_dark": c(CHEESE_HOLE_DARK),
        "hole_light": c(CHEESE_HOLE_LIGHT),
    }


def paint_hole(cv: Canvas, x0: int, y0: int, x1: int, y1: int, outline: Color, fill: Color, shine: Color) -> None:
    cv.ellipse(x0, y0, x1, y1, outline)
    if x1 - x0 >= 2 and y1 - y0 >= 2:
        cv.ellipse(x0 + 1, y0 + 1, x1 - 1, y1 - 1, fill)
    cv.p(x1, y1, shine)


def make_cheese_helmet() -> Image.Image:
    cv = Canvas()
    col = cheese_colors()
    OUT, SHADE, DARK = col["out"], col["shade"], col["dark"]
    BASE, LIGHT, HI = col["base"], col["light"], col["hi"]
    HOLE, HOLE_D, HOLE_L = col["hole_dark"], col["hole"], col["hole_light"]

    # Outer silhouette: one round dome.
    cv.rrect(4, 4, 27, 25, 10, OUT)
    # Inner shell and lower shading band.
    cv.rrect(5, 5, 26, 24, 9, SHADE)
    # Main cheese fill.
    cv.rrect(6, 6, 25, 22, 8, BASE)
    # Soft top-left shine.
    cv.ellipse(8, 5, 19, 12, LIGHT)
    cv.hline(10, 14, 6, HI)
    cv.p(9, 7, HI)
    cv.p(8, 9, HI)

    # Face opening: a small arched hole low in the dome.
    cv.rrect(11, 16, 20, 26, 3, OUT)
    cv.rrect(12, 18, 19, 30, 2, (0, 0, 0, 0))
    cv.vline(11, 19, 25, OUT)
    cv.vline(20, 19, 25, OUT)
    # Brow highlight just above the opening.
    cv.hline(8, 22, 15, LIGHT)
    cv.p(13, 15, HI)
    cv.p(17, 15, HI)
    # Lower rim shading and cheek highlights.
    cv.hline(6, 10, 24, SHADE)
    cv.hline(21, 25, 24, SHADE)
    cv.hline(5, 10, 23, LIGHT)
    cv.hline(21, 26, 23, LIGHT)
    cv.p(6, 22, HI)
    cv.p(7, 22, HI)
    cv.p(24, 21, DARK)
    # A raised center ridge on the crown.
    cv.vline(13, 6, 11, SHADE)
    cv.vline(18, 6, 11, SHADE)
    cv.p(13, 6, HI)
    cv.p(18, 6, HI)
    cv.hline(14, 17, 6, HI)
    # Shade the right side of the dome.
    for y in range(11, 22):
        if cv.px[24, y][3] and cv.px[24, y] == BASE:
            cv.p(24, y, DARK)
    for y in range(9, 23):
        if cv.px[25, y][3] and cv.px[25, y] == BASE:
            cv.p(25, y, DARK)

    # Cheese holes on the dome.
    for x0, y0, x1, y1 in [(8, 8, 10, 10), (21, 9, 23, 11), (14, 11, 16, 12), (21, 16, 23, 17)]:
        paint_hole(cv, x0, y0, x1, y1, HOLE, HOLE_D, HOLE_L)
    return cv.img


def make_cheese_chestplate() -> Image.Image:
    cv = Canvas()
    col = cheese_colors()
    OUT, SHADE, DARK = col["out"], col["shade"], col["dark"]
    BASE, LIGHT, HI = col["base"], col["light"], col["hi"]
    HOLE, HOLE_D, HOLE_L = col["hole_dark"], col["hole"], col["hole_light"]

    # Torso and shoulder pads.
    cv.rrect(8, 6, 23, 27, 5, OUT)
    cv.rrect(9, 7, 22, 26, 4, BASE)
    cv.rrect(2, 9, 11, 19, 4, OUT)
    cv.rrect(20, 9, 29, 19, 4, OUT)
    cv.rrect(3, 10, 10, 18, 3, BASE)
    cv.rrect(21, 10, 28, 18, 3, BASE)

    # Neck collar with a dark rim.
    cv.rrect(12, 4, 19, 10, 4, OUT)
    cv.rrect(13, 6, 18, 11, 3, (0, 0, 0, 0))
    cv.p(12, 4, SHADE)
    cv.p(19, 4, SHADE)

    # Shading and trim.
    cv.hline(10, 21, 24, DARK)
    cv.hline(10, 21, 25, SHADE)
    cv.vline(15, 11, 23, SHADE)
    cv.vline(16, 11, 23, LIGHT)
    cv.hline(4, 8, 11, LIGHT)
    cv.hline(22, 26, 11, LIGHT)
    cv.p(4, 12, HI)
    cv.p(27, 17, DARK)
    cv.hline(9, 11, 19, SHADE)
    cv.hline(20, 22, 19, SHADE)
    cv.hline(21, 23, 9, LIGHT)
    cv.p(12, 8, HI)
    cv.p(13, 8, HI)
    cv.p(14, 9, HI)

    # Cheese holes on the chest and pads.
    for x0, y0, x1, y1 in [
        (11, 12, 14, 14), (18, 13, 20, 15),
        (11, 19, 13, 21), (18, 19, 21, 21),
        (4, 13, 6, 15), (25, 13, 27, 15),
    ]:
        paint_hole(cv, x0, y0, x1, y1, HOLE, HOLE_D, HOLE_L)
    return cv.img


def make_cheese_leggings() -> Image.Image:
    cv = Canvas()
    col = cheese_colors()
    OUT, SHADE, DARK = col["out"], col["shade"], col["dark"]
    BASE, LIGHT, HI = col["base"], col["light"], col["hi"]
    HOLE, HOLE_D, HOLE_L = col["hole_dark"], col["hole"], col["hole_light"]

    # Waist and waistband.
    cv.rrect(7, 5, 24, 14, 3, OUT)
    cv.rrect(8, 6, 23, 13, 2, DARK)
    cv.rrect(8, 9, 23, 13, 2, BASE)
    cv.hline(9, 22, 6, LIGHT)
    cv.p(10, 6, HI)
    cv.p(11, 6, HI)
    cv.hline(9, 22, 9, SHADE)
    # Little knot at the center of the waistband.
    cv.rect(14, 6, 17, 9, SHADE)
    cv.rect(15, 6, 16, 8, LIGHT)
    cv.p(15, 6, HI)

    # Left and right legs.
    cv.rrect(7, 12, 14, 28, 3, OUT)
    cv.rrect(17, 12, 24, 28, 3, OUT)
    cv.rrect(8, 13, 13, 27, 2, BASE)
    cv.rrect(18, 13, 23, 27, 2, BASE)
    # Shading at the outer edges and cuffs.
    cv.vline(8, 16, 25, SHADE)
    cv.vline(23, 16, 25, SHADE)
    cv.hline(9, 12, 26, SHADE)
    cv.hline(19, 22, 26, SHADE)
    cv.hline(9, 11, 20, LIGHT)
    cv.hline(20, 22, 20, LIGHT)
    cv.p(9, 19, HI)
    cv.p(20, 19, HI)

    # Cheese holes.
    for x0, y0, x1, y1 in [
        (9, 14, 11, 16), (10, 21, 12, 23),
        (19, 14, 21, 16), (19, 21, 21, 23),
        (18, 6, 20, 8),
    ]:
        paint_hole(cv, x0, y0, x1, y1, HOLE, HOLE_D, HOLE_L)
    return cv.img


def make_cheese_boots() -> Image.Image:
    cv = Canvas()
    col = cheese_colors()
    OUT, SHADE, DARK = col["out"], col["shade"], col["dark"]
    BASE, LIGHT, HI = col["base"], col["light"], col["hi"]
    HOLE, HOLE_D, HOLE_L = col["hole_dark"], col["hole"], col["hole_light"]

    # Left boot: shaft and toe.
    cv.rrect(4, 7, 11, 24, 2, OUT)
    cv.rrect(4, 19, 14, 28, 3, OUT)
    cv.rrect(5, 8, 10, 23, 1, BASE)
    cv.rrect(5, 20, 13, 27, 2, BASE)
    # Right boot: shaft and toe.
    cv.rrect(20, 7, 27, 24, 2, OUT)
    cv.rrect(17, 19, 27, 28, 3, OUT)
    cv.rrect(21, 8, 26, 23, 1, BASE)
    cv.rrect(18, 20, 26, 27, 2, BASE)

    # Cuff bands.
    cv.hline(5, 10, 8, LIGHT)
    cv.hline(5, 10, 9, HI)
    cv.hline(5, 10, 11, SHADE)
    cv.hline(21, 26, 8, LIGHT)
    cv.hline(21, 26, 9, HI)
    cv.hline(21, 26, 11, SHADE)
    # Soles and toe shine.
    cv.hline(5, 13, 26, SHADE)
    cv.hline(18, 26, 26, SHADE)
    cv.hline(6, 12, 27, DARK)
    cv.hline(18, 25, 27, DARK)
    cv.hline(10, 12, 21, LIGHT)
    cv.p(11, 21, HI)
    cv.hline(18, 20, 21, LIGHT)
    cv.p(19, 21, HI)
    cv.vline(9, 12, 19, SHADE)
    cv.vline(22, 12, 19, SHADE)

    # Cheese holes.
    for x0, y0, x1, y1 in [
        (6, 13, 8, 15), (22, 13, 24, 15),
        (8, 22, 10, 23), (20, 22, 22, 23),
    ]:
        paint_hole(cv, x0, y0, x1, y1, HOLE, HOLE_D, HOLE_L)
    return cv.img


# ---------------------------------------------------------------------------
# Worn Cheese Armor equipment textures (64x32)
# ---------------------------------------------------------------------------
def paint_cheese_face(img: Image.Image, x0: int, y0: int, w: int, h: int, seed: int) -> None:
    rng = random.Random(seed)
    px = img.load()
    base, light, shade, dark = c(CHEESE_BASE), c(CHEESE_LIGHT), c(CHEESE_SHADE), c(CHEESE_DARK)
    hole, hole_dark = c(CHEESE_HOLE), c(CHEESE_HOLE_DARK)
    for y in range(h):
        for x in range(w):
            color = base
            if (x * 5 + y * 3 + seed) % 7 == 0:
                color = dark
            if y == 0 or x == 0:
                color = light
            if y == h - 1 or x == w - 1:
                color = shade
            px[x0 + x, y0 + y] = color

    placed: list[tuple[int, int, int, int]] = []
    for _ in range(3):
        if w >= 8 and h >= 8:
            hw, hh = rng.randint(2, 3), rng.randint(2, 3)
        elif w >= 6 and h >= 6:
            hw, hh = 2, 2
        elif w >= 4 and h >= 8:
            hw, hh = 2, rng.randint(2, 3)
        else:
            continue
        lx = rng.randint(1, max(1, w - hw - 1))
        ly = rng.randint(1, max(1, h - hh - 1))
        rect = (lx, ly, lx + hw, ly + hh)
        if any(not (rect[2] <= p[0] or rect[0] >= p[2] or rect[3] <= p[1] or rect[1] >= p[3]) for p in placed):
            continue
        placed.append(rect)
        for yy in range(ly, ly + hh):
            for xx in range(lx, lx + hw):
                px[x0 + xx, y0 + yy] = hole
        for xx in range(lx, lx + hw):
            px[x0 + xx, y0 + ly + hh - 1] = hole_dark
        px[x0 + lx, y0 + ly] = shade


def make_cheese_worn_textures() -> tuple[Image.Image, Image.Image]:
    humanoid = Image.new("RGBA", (64, 32), (0, 0, 0, 0))
    leggings = Image.new("RGBA", (64, 32), (0, 0, 0, 0))
    base, light = c(CHEESE_BASE), c(CHEESE_LIGHT)
    # Solid cheese fill under every face so no skin shows through.
    for img, x1, y1 in [(humanoid, 55, 31), (leggings, 39, 31)]:
        px = img.load()
        y_start = 0 if img is humanoid else 16
        for y in range(y_start, y1 + 1):
            for x in range(0, x1 + 1):
                px[x, y] = light if (x * 3 + y * 5) % 11 == 0 else base

    head_faces = [
        (8, 0, 8, 8, 1), (16, 0, 8, 8, 2), (0, 8, 8, 8, 3),
        (8, 8, 8, 8, 4), (16, 8, 8, 8, 5), (24, 8, 8, 8, 6),
    ]
    body_faces = [
        (20, 16, 8, 4, 7), (28, 16, 8, 4, 8), (16, 20, 4, 12, 9),
        (20, 20, 8, 12, 10), (28, 20, 4, 12, 11), (32, 20, 8, 12, 12),
    ]
    arm_faces = [
        (44, 16, 4, 4, 13), (48, 16, 4, 4, 14), (40, 20, 4, 12, 15),
        (44, 20, 4, 12, 16), (48, 20, 4, 12, 17), (52, 20, 4, 12, 18),
    ]
    leg_faces = [
        (4, 16, 4, 4, 19), (8, 16, 4, 4, 20), (0, 20, 4, 12, 21),
        (4, 20, 4, 12, 22), (8, 20, 4, 12, 23), (12, 20, 4, 12, 24),
    ]
    for face in head_faces + body_faces + arm_faces + leg_faces:
        paint_cheese_face(humanoid, *face)
    for face in body_faces + leg_faces:
        paint_cheese_face(leggings, *face)
    return humanoid, leggings


def write_cheese_equipment_json() -> None:
    path = PACK / "assets" / "foodpack" / "equipment" / "cheese.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        '{\n'
        '  "layers": {\n'
        '    "humanoid": [\n'
        '      {\n'
        '        "texture": "foodpack:cheese"\n'
        '      }\n'
        '    ],\n'
        '    "humanoid_leggings": [\n'
        '      {\n'
        '        "texture": "foodpack:cheese"\n'
        '      }\n'
        '    ]\n'
        '  }\n'
        '}\n',
        encoding="utf-8",
    )


# ---------------------------------------------------------------------------
# Warm "Oven & Parchment" palette shared by the menu tiles, chest windows and
# inventory screens (dark chocolate, ember orange, amber and warm cream).
# ---------------------------------------------------------------------------
WARM_INK = c("#241007")
WARM_DEEP = c("#32170B")
WARM_PANEL = c("#3E1D0E")
WARM_PANEL_LT = c("#4A2412")
WARM_PANEL_DK = c("#301509")
WARM_SLOT_TOP = c("#3C1C0E")
WARM_SLOT_BOT = c("#291208")
WARM_ORANGE_D = c("#8A3E10")
WARM_ORANGE = c("#DC7C20")
WARM_ORANGE_L = c("#F3A13A")
WARM_ORANGE_HI = c("#FFC15C")
WARM_GOLD = c("#FFD172")
WARM_GOLD_D = c("#B35917")
WARM_AMBER_CELL = c("#C26A20")
WARM_CREAM = c("#F8DCA8")
WARM_CREAM_LT = c("#FFE9BE")
WARM_CREAM_DK = c("#EFCF95")
WARM_CREAM_SH = c("#D6A468")
WARM_CREAM_DEEP = c("#B98247")


def _oven_panel_pixel(x: int, y: int, w: int = 16, h: int = 16) -> Color:
    """Dark chocolate panel fill with a faint vertical shade and wood-grain flecks."""
    t = y / max(1, h - 1)
    base = ui_mix(WARM_PANEL_LT, WARM_PANEL_DK, t)
    n = (x * 13 + y * 29 + (x * y) % 7) % 31
    if n == 0:
        base = ui_mix(base, WARM_PANEL_LT, 0.32)
    elif n == 1:
        base = ui_mix(base, WARM_INK, 0.18)
    elif n == 2:
        base = ui_mix(base, WARM_PANEL, 0.40)
    return base


def _oven_slot_pixel(x: int, y: int) -> Color:
    """16x16 dark slot interior. The same pixels fill generic_54 slot windows and the slot tile."""
    t = y / 15.0
    base = ui_mix(WARM_SLOT_TOP, WARM_SLOT_BOT, t)
    if y == 0:
        base = ui_mix(base, WARM_INK, 0.24)
    elif y == 15:
        base = ui_mix(base, WARM_ORANGE_D, 0.34)
    if x == 0:
        base = ui_mix(base, WARM_INK, 0.16)
    elif x == 15:
        base = ui_mix(base, WARM_ORANGE_D, 0.20)
    if 0 < x < 15 and 0 < y < 15:
        n = (x * 7 + y * 11) % 41
        if n == 0:
            base = ui_mix(base, WARM_PANEL_LT, 0.20)
        elif n == 6:
            base = ui_mix(base, WARM_INK, 0.14)
    return base


def _page_pixel(x: int, y: int) -> Color:
    """16x16 warm parchment fill for the Recipe Book and /customfoods pages."""
    t = y / 15.0
    base = ui_mix(WARM_CREAM_LT, WARM_CREAM_DK, t * 0.8)
    if y == 0:
        base = ui_mix(base, WARM_CREAM_LT, 0.50)
    elif y == 15:
        base = ui_mix(base, WARM_CREAM_SH, 0.28)
    if (x * 5 + y * 3) % 37 == 0:
        base = ui_mix(base, WARM_CREAM_LT, 0.42)
    elif (x * 11 + y * 7) % 43 == 0:
        base = ui_mix(base, WARM_CREAM_SH, 0.20)
    return base


def _cream_panel_pixel(x: int, y: int, w: int = 176, h: int = 96) -> Color:
    """Light cream inventory fill with a gentle top-to-bottom shade."""
    t = y / max(1, h - 1)
    base = ui_mix(WARM_CREAM_LT, WARM_CREAM, 0.35 + 0.55 * t)
    n = (x * 17 + y * 31 + (x * y) % 13) % 53
    if n == 0:
        base = ui_mix(base, WARM_CREAM_LT, 0.34)
    elif n == 1:
        base = ui_mix(base, WARM_CREAM_SH, 0.16)
    return base


def _paint_warm_slot_cell(cv: Canvas, x0: int, y0: int) -> None:
    """18x18 slot cell: burnt-orange bevel rim and a dark chocolate 16x16 item window.

    The 16x16 interior is `_oven_slot_pixel`, the exact same art as the `slot`
    menu tile, so real items (which replace a tile in the slot) sit on the same
    background as the surrounding UI. The `bg` tile uses the lighter panel
    pixels instead.
    """
    for ly in range(18):
        for lx in range(18):
            if 1 <= lx <= 16 and 1 <= ly <= 16:
                col = _oven_slot_pixel(lx - 1, ly - 1)
            elif ly == 0 and lx == 0:
                col = ui_mix(WARM_INK, WARM_ORANGE_D, 0.35)
            elif ly == 17 and lx == 17:
                col = WARM_ORANGE_L
            elif ly == 0:
                col = ui_mix(WARM_ORANGE_D, WARM_INK, 0.22) if lx < 17 else WARM_AMBER_CELL
            elif lx == 0:
                col = ui_mix(WARM_ORANGE_D, WARM_INK, 0.38) if ly < 17 else WARM_AMBER_CELL
            elif ly == 17:
                col = WARM_AMBER_CELL
            else:  # lx == 17, right edge
                col = ui_mix(WARM_AMBER_CELL, WARM_ORANGE, 0.35) if ly < 17 else WARM_ORANGE
            cv.p(x0 + lx, y0 + ly, col)


def _warm_border_tile(edges: tuple[str, ...], page: bool = False) -> Image.Image:
    """16x16 rounded frame tile. `page` draws a parchment page with an amber rim;
    otherwise a dark chocolate panel with an orange rim."""
    cv = Canvas(16, 16)
    edge_set = set(edges)

    def base_px(x: int, y: int) -> Color:
        return _page_pixel(x, y) if page else _oven_panel_pixel(x, y)

    for y in range(16):
        for x in range(16):
            d_top = y if "top" in edge_set else 99
            d_bottom = 15 - y if "bottom" in edge_set else 99
            d_left = x if "left" in edge_set else 99
            d_right = 15 - x if "right" in edge_set else 99
            d = min(d_top, d_bottom, d_left, d_right)
            # round the outer corners where two adjacent edges meet
            if "top" in edge_set and "left" in edge_set and d_top < 5 and d_left < 5:
                d = (d_top + d_left + 1) // 2
            elif "top" in edge_set and "right" in edge_set and d_top < 5 and d_right < 5:
                d = (d_top + d_right + 1) // 2
            elif "bottom" in edge_set and "left" in edge_set and d_bottom < 5 and d_left < 5:
                d = (d_bottom + d_left + 1) // 2
            elif "bottom" in edge_set and "right" in edge_set and d_bottom < 5 and d_right < 5:
                d = (d_bottom + d_right + 1) // 2
            if d == 0:
                col = WARM_INK
            elif d == 1:
                col = WARM_ORANGE_L
            elif d == 2:
                col = WARM_ORANGE if ("top" in edge_set or "left" in edge_set) else WARM_AMBER_CELL
            elif d == 3:
                col = WARM_ORANGE_D if not page else WARM_CREAM_SH
            elif d == 4 and page:
                col = ui_mix(base_px(x, y), WARM_CREAM_SH, 0.25)
            else:
                col = base_px(x, y)
            cv.p(x, y, col)
    return cv.img


def make_menu_tiles() -> dict[str, Image.Image]:
    """Warm brown/amber/cream 16x16 tiles for the cooking menu, Recipe Book and food menu."""
    tiles: dict[str, Image.Image] = {}

    # Dark chocolate panel and slot interiors (same pixels as the generic_54 cell windows).
    bg = Canvas(16, 16)
    slot = Canvas(16, 16)
    for y in range(16):
        for x in range(16):
            bg.p(x, y, _oven_panel_pixel(x, y))
            slot.p(x, y, _oven_slot_pixel(x, y))
    tiles["bg"] = bg.img
    tiles["slot"] = slot.img

    # Parchment page background.
    page_bg = Canvas(16, 16)
    for y in range(16):
        for x in range(16):
            page_bg.p(x, y, _page_pixel(x, y))
    tiles["page_bg"] = page_bg.img

    # Dark oven panel frame and parchment page frame.
    edge_map = {
        "tl": ("top", "left"),
        "t": ("top",),
        "tr": ("top", "right"),
        "l": ("left",),
        "r": ("right",),
        "bl": ("bottom", "left"),
        "b": ("bottom",),
        "br": ("bottom", "right"),
    }
    for key, edges in edge_map.items():
        tiles[f"border_{key}"] = _warm_border_tile(edges, page=False)
        tiles[f"page_border_{key}"] = _warm_border_tile(edges, page=True)

    # Sparkle accents: one for the dark panel, one for parchment pages.
    def sparkle(page: bool) -> Image.Image:
        cv = Canvas(16, 16)
        for y in range(16):
            for x in range(16):
                cv.p(x, y, _page_pixel(x, y) if page else _oven_panel_pixel(x, y))
        star = (
            "...o...",
            "..oGo..",
            ".oGhGo.",
            "oGhhhGo",
            ".oGhGo.",
            "..oGo..",
            "...o...",
        )
        pal = {"o": WARM_ORANGE, "G": WARM_GOLD, "h": WARM_CREAM_LT}
        for ry, row in enumerate(star):
            for rx, ch in enumerate(row):
                if ch in pal:
                    cv.p(4 + rx, 4 + ry, pal[ch])
        cv.p(4, 4, WARM_ORANGE_L)
        cv.p(11, 5, WARM_ORANGE_L if page else WARM_GOLD_D)
        cv.p(5, 11, WARM_ORANGE_L if page else WARM_GOLD_D)
        cv.p(11, 11, WARM_CREAM if not page else WARM_ORANGE_L)
        return cv.img

    tiles["accent"] = sparkle(page=False)
    tiles["page_accent"] = sparkle(page=True)

    # Empty oven result slot: a glowing golden ring plate with a dark centre.
    res = Canvas(16, 16)
    for y in range(16):
        for x in range(16):
            cv_col = _oven_panel_pixel(x, y)
            dx, dy = x - 7.5, y - 7.5
            d = (dx * dx + dy * dy) ** 0.5
            if d <= 7.4:
                if d > 6.7:
                    cv_col = WARM_INK
                elif d > 5.8:
                    cv_col = WARM_GOLD if (y <= 7 or x <= 6) else WARM_ORANGE
                elif d > 5.1:
                    cv_col = WARM_CREAM_LT if (y <= 6 and x <= 8) else WARM_ORANGE_L
                elif d > 4.7:
                    cv_col = WARM_ORANGE_D
                else:
                    cv_col = _oven_slot_pixel(x, y)
            res.p(x, y, cv_col)
    # four little sparkles around the ring
    for sx, sy, col in ((1, 2, WARM_ORANGE_L), (14, 2, WARM_GOLD), (1, 13, WARM_ORANGE), (14, 13, WARM_ORANGE_L)):
        res.p(sx, sy, col)
    tiles["result"] = res.img

    # Warm pixel flames: unlit embers and three growing fire stages.
    FLAME_PALETTE = {
        "a": c("#6E260B"),
        "b": c("#B84312"),
        "c": c("#F07E1E"),
        "d": c("#FFC23E"),
        "e": c("#FFF0A8"),
    }
    FLAME_FRAMES = {
        1: [
            "................",
            "................",
            "................",
            "................",
            "................",
            "................",
            "................",
            "........a.......",
            ".......aba......",
            "......abcba.....",
            "......abcdca....",
            ".....abcddca....",
            ".....abcddca....",
            "......abbba.....",
            ".......aaa......",
            "................",
        ],
        2: [
            "................",
            "................",
            "................",
            ".......a........",
            "......aba.......",
            "......aba.......",
            ".....abca..a....",
            ".....abcdcaaba..",
            "....abcddccbca..",
            "....abcddccbba..",
            "....abcddccbca..",
            "...abcddccdcbba.",
            "...abcddccdcbba.",
            "....abcddccba...",
            ".....aabbbaa....",
            "......aaaaa.....",
        ],
        3: [
            "................",
            "................",
            "........a.......",
            ".......aba......",
            ".......aba...a..",
            "......abca..aba.",
            "......abca..aba.",
            ".....abcdcaabca.",
            "..a..abcdcabcba.",
            ".aba.abcddccdcb.",
            ".abcaabcddccdcb.",
            "abcddabcddccdcba",
            "abcddabcddccdcba",
            "abcdddccddccddcb",
            "abdddddddddddddb",
            "aabbbbbbbbbbbbaa",
        ],
    }
    unlit = Canvas(16, 16)
    for y in range(16):
        for x in range(16):
            col = _oven_panel_pixel(x, y)
            if y == 13 and x in (4, 5, 8, 9, 11):
                col = ui_mix(WARM_ORANGE_D, WARM_PANEL_DK, 0.35)
            elif y == 14 and x in (5, 6, 7, 8, 9, 10):
                col = ui_mix(WARM_ORANGE_D, WARM_PANEL_DK, 0.50)
            unlit.p(x, y, col)
    tiles["flame_0"] = unlit.img
    for stage, rows in FLAME_FRAMES.items():
        assert len(rows) == 16 and all(len(row) == 16 for row in rows), "flame stage " + str(stage)
        fl = Canvas(16, 16)
        for y in range(16):
            for x in range(16):
                ch = rows[y][x]
                if ch in FLAME_PALETTE:
                    col = FLAME_PALETTE[ch]
                    if ch == "d" and 9 <= y <= 13 and 6 <= x <= 9:
                        col = FLAME_PALETTE["e"]
                    fl.p(x, y, col)
                else:
                    fl.p(x, y, _oven_panel_pixel(x, y))
        tiles[f"flame_{stage}"] = fl.img

    # Warm gold progress arrow. Stage 0 is dim embers; 1-4 fill from left to right.
    arrow_mask: set[tuple[int, int]] = set()
    for x in range(2, 11):
        for y in range(6, 10):
            arrow_mask.add((x, y))
    for x in range(10, 15):
        half = 14 - x
        ys = (7, 8) if half == 0 else range(8 - half, 8 + half)
        for y in ys:
            arrow_mask.add((x, y))
    arrow_outline = {
        (x, y) for x, y in arrow_mask
        if any((x + dx, y + dy) not in arrow_mask for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    }
    for stage, threshold in enumerate((0, 4, 7, 10, 14)):
        ar = Canvas(16, 16)
        for y in range(16):
            for x in range(16):
                ar.p(x, y, _oven_panel_pixel(x, y))
        for x, y in sorted(arrow_mask):
            if (x, y) in arrow_outline:
                col = WARM_INK
            elif stage > 0 and x <= threshold:
                if y <= 6:
                    col = WARM_CREAM_LT
                elif y <= 8:
                    col = WARM_GOLD
                elif y <= 9:
                    col = WARM_ORANGE_L
                else:
                    col = WARM_ORANGE
            else:
                col = ui_mix(WARM_ORANGE_D, WARM_PANEL_DK, 0.35 if y <= 7 else 0.55)
            ar.p(x, y, col)
        if stage == 0:
            for x in range(3, 9):
                ar.p(x, 7, ui_mix(WARM_ORANGE_D, WARM_ORANGE, 0.30))
        tiles[f"arrow_{stage}"] = ar.img
    return tiles


def make_generic_chest_texture() -> Image.Image:
    """256x256 generic_54.png override for 26.2 chest menus.

    The client blits rows 0..rows*18+16 (dark chocolate top panel + orange-framed
    slots) and rows 126..221 (warm cream inventory with dark slots, orange rims
    and a framed hotbar tray) below it. The 'Inventory' label is drawn by the
    client in dark gray at the top of the cream area.
    """
    cv = Canvas(256, 256)
    w = 176

    # --- top panel: source y 0..124 (cropped by the client at rows*18+17) ---
    top_h = 125
    for y in range(top_h):
        for x in range(w):
            if x + y < 3 or (w - 1 - x) + y < 3:
                continue  # rounded top corners
            d_top = y
            d_left = x
            d_right = w - 1 - x
            if x < 5 and y < 5:
                d = (d_top + d_left + 1) // 2
            elif d_right < 5 and y < 5:
                d = (d_top + d_right + 1) // 2
            else:
                d = min(d_top, d_left, d_right)
            if d == 0:
                col = WARM_INK
            elif d == 1:
                col = WARM_ORANGE_HI if d_top <= 1 else WARM_ORANGE_L
            elif d == 2:
                col = WARM_ORANGE_L if d_top <= 2 else WARM_ORANGE
            elif d == 3:
                col = WARM_ORANGE if d_top <= 3 else WARM_ORANGE_D
            elif d == 4:
                col = WARM_ORANGE_D
            else:
                col = _oven_panel_pixel(x, y, w, top_h)
                if y > 4:
                    col = ui_mix(col, WARM_PANEL_LT, 0.12)
            cv.p(x, y, col)

    # six chest rows of orange-framed dark cells (rows 0..5, cell origin 7, 17+18r)
    for r in range(6):
        for c in range(9):
            _paint_warm_slot_cell(cv, 7 + 18 * c, 17 + 18 * r)

    # --- bottom inventory slice: source y 126..221 (96 px) ---
    by0, by1 = 126, 221
    for y in range(by0, by1 + 1):
        for x in range(w):
            dx_bl = x
            dy_bl = by1 - y
            dx_br = w - 1 - x
            if dx_bl + dy_bl < 3 or dx_br + dy_bl < 3:
                continue  # rounded bottom corners
            d_left = x
            d_right = w - 1 - x
            d_bottom = by1 - y
            d_top = y - by0
            if d_left < 5 and dy_bl < 5:
                d = (d_left + dy_bl + 1) // 2
            elif d_right < 5 and dy_bl < 5:
                d = (d_right + dy_bl + 1) // 2
            else:
                d = min(d_left, d_right, d_bottom)
            if d_top == 0:
                col = WARM_INK
            elif d_top == 1:
                col = WARM_ORANGE_HI
            elif d_top == 2:
                col = WARM_ORANGE
            elif d == 0:
                col = WARM_INK
            elif d == 1:
                col = WARM_ORANGE_L if d_top > 3 else WARM_ORANGE
            elif d == 2:
                col = WARM_ORANGE
            elif d == 3:
                col = WARM_ORANGE_D if d_top > 3 else WARM_CREAM_SH
            elif d == 4:
                col = WARM_CREAM_SH
            else:
                col = _cream_panel_pixel(x, y, w, 96)
                if d_top == 3:
                    col = ui_mix(col, WARM_ORANGE, 0.28)
                elif d_bottom == 2:
                    col = ui_mix(col, WARM_CREAM_SH, 0.35)
            cv.p(x, y, col)

    # hotbar tray around the 9 hotbar cells (cells x 7..168, y 197..214)
    tx0, ty0, tx1, ty1 = 4, 194, 171, 217
    for y in range(ty0, ty1 + 1):
        for x in range(tx0, tx1 + 1):
            if not _corner_in(x, y, tx0, ty0, tx1, ty1, 2):
                continue
            dl, dr, dt, db = x - tx0, tx1 - x, y - ty0, ty1 - y
            if dl < 4 and dt < 4:
                d = (dl + dt + 1) // 2
            elif dr < 4 and dt < 4:
                d = (dr + dt + 1) // 2
            elif dl < 4 and db < 4:
                d = (dl + db + 1) // 2
            elif dr < 4 and db < 4:
                d = (dr + db + 1) // 2
            else:
                d = min(dl, dr, dt, db)
            if d == 0:
                col = WARM_INK
            elif d == 1:
                col = WARM_ORANGE_L if (dt <= 1 or dl <= 1) else WARM_ORANGE
            elif d == 2:
                col = WARM_ORANGE if dt <= 2 else WARM_ORANGE_D
            else:
                col = _oven_panel_pixel(x, y, tx1 - tx0 + 1, ty1 - ty0 + 1)
            cv.p(x, y, col)
    # gold studs on the tray corners
    for sx, sy, col in ((6, 196, WARM_CREAM_LT), (169, 196, WARM_GOLD), (6, 215, WARM_GOLD), (169, 215, WARM_ORANGE_L)):
        cv.p(sx, sy, col)

    # main inventory slots (3 rows) and the hotbar row
    for r in range(3):
        for c in range(9):
            _paint_warm_slot_cell(cv, 7 + 18 * c, 139 + 18 * r)
    for c in range(9):
        _paint_warm_slot_cell(cv, 7 + 18 * c, 197)
    return cv.img


def write_menu_tiles(tiles: dict[str, Image.Image]) -> None:
    """Saves the menu tile textures plus their item model definitions."""
    items_dir = PACK / "assets" / "foodpack" / "items" / "menu"
    models_dir = PACK / "assets" / "foodpack" / "models" / "item" / "menu"
    tex_dir = ITEM_DIR / "menu"
    items_dir.mkdir(parents=True, exist_ok=True)
    models_dir.mkdir(parents=True, exist_ok=True)
    tex_dir.mkdir(parents=True, exist_ok=True)
    for name, img in tiles.items():
        img.save(tex_dir / f"{name}.png")
        model = f"foodpack:item/menu/{name}"
        (items_dir / f"{name}.json").write_text(
            json.dumps({"model": {"type": "minecraft:model", "model": model}}, indent=2) + "\n",
            encoding="utf-8",
        )
        (models_dir / f"{name}.json").write_text(
            json.dumps({"parent": "minecraft:item/generated", "textures": {"layer0": model}}, indent=2) + "\n",
            encoding="utf-8",
        )


def _result_ring_overlay(tile: Image.Image) -> Image.Image:
    """Ring-only overlay of the result tile: transparent centre, corners and outline."""
    overlay = Image.new("RGBA", tile.size, (0, 0, 0, 0))
    src = tile.load()
    dst = overlay.load()
    for y in range(tile.height):
        for x in range(tile.width):
            r, g, b, a = src[x, y]
            if a > 0 and r >= 100:
                dst[x, y] = (r, g, b, 255)
    return overlay


def write_layered_ui_assets(tiles: dict[str, Image.Image], oven_tex: dict[str, Image.Image], pan_item: Image.Image) -> None:
    """Saves the ring overlay, flat cookware page icons and the layered item
    models that keep item backgrounds matched to the UI.

    The parchment-page buttons use `minecraft:item/generated` with two texture
    layers: layer0 is the `page_bg` tile and layer1 is the icon. The oven result
    uses layer0 of the dish texture and layer1 of the ring-only overlay (the
    generated item model builder offsets each layer by 0.1, so the ring draws
    over the dish)."""
    root = PACK / "assets" / "foodpack"
    tex_ui = ITEM_DIR / "ui"
    tex_ui.mkdir(parents=True, exist_ok=True)
    _result_ring_overlay(tiles["result"]).save(tex_ui / "result_ring.png")
    oven_item_icon(oven_tex, 32).resize((16, 16), Image.Resampling.NEAREST).save(tex_ui / "oven.png")
    pan_item.resize((16, 16), Image.Resampling.NEAREST).save(tex_ui / "pan.png")

    def write_generated_model(path: Path, layers: list[str]) -> None:
        textures = {f"layer{i}": layer for i, layer in enumerate(layers)}
        path.write_text(
            json.dumps({"parent": "minecraft:item/generated", "textures": textures}, indent=2) + "\n",
            encoding="utf-8",
        )

    def write_item_definition(path: Path, model: str) -> None:
        path.write_text(
            json.dumps({"model": {"type": "minecraft:model", "model": model}}, indent=2) + "\n",
            encoding="utf-8",
        )

    page_models_dir = root / "models" / "item" / "page"
    page_items_dir = root / "items" / "page"
    result_models_dir = root / "models" / "item" / "result"
    result_items_dir = root / "items" / "result"
    for directory in (page_models_dir, page_items_dir, result_models_dir, result_items_dir):
        directory.mkdir(parents=True, exist_ok=True)

    page_layers: dict[str, str] = {food_id: f"foodpack:item/{food_id}" for food_id in FOOD_IDS}
    for piece in ("cheese_helmet", "cheese_chestplate", "cheese_leggings", "cheese_boots"):
        page_layers[piece] = f"foodpack:item/{piece}"
    page_layers["oven"] = "foodpack:item/ui/oven"
    page_layers["pan"] = "foodpack:item/ui/pan"
    page_layers["nav_arrow"] = "minecraft:item/arrow"
    for name, icon_layer in page_layers.items():
        model = f"foodpack:item/page/{name}"
        write_generated_model(page_models_dir / f"{name}.json", ["foodpack:item/menu/page_bg", icon_layer])
        write_item_definition(page_items_dir / f"{name}.json", model)

    for dish_id in SONION_DISH_TEXTURES:
        model = f"foodpack:item/result/{dish_id}"
        write_generated_model(result_models_dir / f"{dish_id}.json", [f"foodpack:item/{dish_id}", "foodpack:item/ui/result_ring"])
        write_item_definition(result_items_dir / f"{dish_id}.json", model)


def _preview_fonts():
    font_dir = Path(__file__).resolve().parent / "fonts"
    try:
        title = ImageFont.truetype(str(font_dir / "PressStart2P-Regular.ttf"), 20)
        label = ImageFont.truetype(str(font_dir / "VT323-Regular.ttf"), 34)
        caption = ImageFont.truetype(str(font_dir / "VT323-Regular.ttf"), 26)
    except OSError:
        title = label = caption = ImageFont.load_default()
    return title, label, caption


def _preview_arrow_icon(back: bool = False) -> Image.Image:
    """16x16 warm arrow button for the menu pages (mock item, like the vanilla arrow button)."""
    cv = Canvas(16, 16)
    OUT = WARM_INK
    WOOD = c("#D99A52")
    WOOD_L = c("#FFE0A8")
    FEATHER = c("#FFF4DC")
    FEATHER_D = c("#C9A16A")
    # shaft from lower-left to upper-right
    for k in range(9):
        x, y = 3 + k, 11 - k
        cv.p(x, y, OUT)
        cv.p(x, y - 1, OUT)
        cv.p(x + 1, y, OUT)
        cv.p(x, y - 2, OUT)
        cv.p(x + 1, y - 1, WOOD)
        cv.p(x + 2, y, WOOD)
        cv.p(x, y - 1, WOOD)
        cv.p(x + 1, y - 2, WOOD_L)
    # arrow head
    for x, y, col in (
        (11, 2, OUT), (12, 2, OUT), (13, 2, OUT), (14, 2, OUT),
        (11, 3, OUT), (12, 3, FEATHER), (13, 3, FEATHER), (14, 3, OUT),
        (10, 4, OUT), (11, 4, FEATHER), (12, 4, FEATHER), (13, 4, FEATHER), (14, 4, OUT),
        (10, 5, OUT), (11, 5, FEATHER), (12, 5, FEATHER_D), (13, 5, OUT),
        (9, 6, OUT), (10, 6, FEATHER_D), (11, 6, OUT),
        (2, 12, OUT), (3, 12, OUT), (1, 13, OUT), (2, 13, FEATHER_D), (0, 14, OUT),
    ):
        cv.p(x, y, col)
    if back:
        cv = cv.img.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    else:
        cv = cv.img
    return cv


def _preview_cook_icon() -> Image.Image:
    """16x16 furnace-style Cook button icon for the menu mock-ups."""
    cv = Canvas(16, 16)
    OUT = WARM_INK
    STONE = c("#6E6259")
    STONE_L = c("#9A8C80")
    STONE_D = c("#4C423B")
    FIRE = c("#FFB02E")
    FIRE_L = c("#FFF0A8")
    cv.rect(2, 2, 13, 14, OUT)
    cv.rect(3, 3, 12, 13, STONE)
    cv.hline(4, 11, 4, STONE_L)
    cv.vline(3, 4, 13, STONE_L)
    cv.hline(4, 11, 12, STONE_D)
    cv.rect(4, 8, 11, 12, OUT)
    cv.rect(5, 9, 10, 11, FIRE)
    cv.rect(6, 9, 8, 11, FIRE_L)
    cv.hline(5, 10, 11, c("#E06A1F"))
    cv.p(7, 1, STONE_L)
    cv.p(8, 1, STONE_L)
    return cv.img


def _preview_book_icon() -> Image.Image:
    cv = Canvas(16, 16)
    OUT, COVER, COVER_L, PAGES, PAGES_D, RIBBON = WARM_INK, c("#9A4A1A"), c("#D07A2C"), c("#FFF1D2"), c("#D8B888"), c("#C83A32")
    cv.rect(2, 1, 12, 14, OUT)
    cv.rect(3, 2, 11, 13, COVER)
    cv.rect(3, 2, 5, 13, COVER_L)
    cv.rect(6, 3, 11, 12, PAGES)
    cv.hline(7, 10, 5, PAGES_D)
    cv.hline(7, 10, 8, PAGES_D)
    cv.hline(7, 10, 11, PAGES_D)
    cv.rect(12, 1, 13, 13, OUT)
    cv.rect(12, 2, 12, 12, COVER)
    cv.rect(12, 3, 13, 8, RIBBON)
    return cv.img


def _preview_border_tile(tiles: dict[str, Image.Image], row: int, col: int, rows: int, prefix: str) -> str:
    if row == 0 and col == 0:
        key = "tl"
    elif row == 0 and col == 8:
        key = "tr"
    elif row == rows - 1 and col == 0:
        key = "bl"
    elif row == rows - 1 and col == 8:
        key = "br"
    elif row == 0:
        key = "t"
    elif row == rows - 1:
        key = "b"
    elif col == 0:
        key = "l"
    elif col == 8:
        key = "r"
    else:
        return ""
    return f"{prefix}_{key}" if key else ""


def _render_chest_window(generic: Image.Image, tiles: dict[str, Image.Image], rows: int, title: str,
                         slot_art: dict[int, str | Image.Image | list[str | Image.Image]], scale: int = 4) -> Image.Image:
    """Renders a chest screen with the real generic_54 background, tile items and item sprites at 4x.
    A slot value may be one layer or a list of layers drawn in order (two-layer item models)."""
    w = 176
    top_h = rows * 18 + 17
    h = top_h + 96
    win = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    win.alpha_composite(generic.crop((0, 0, w, top_h)), (0, 0))
    win.alpha_composite(generic.crop((0, 126, w, 222)), (0, top_h))
    for slot, art in slot_art.items():
        r, c = divmod(slot, 9)
        if r >= rows:
            continue
        x = 7 + 18 * c + 1
        y = 17 + 18 * r + 1
        layers = art if isinstance(art, (list, tuple)) else (art,)
        for layer in layers:
            if isinstance(layer, str):
                win.alpha_composite(tiles[layer], (x, y))
            else:
                icon = layer.resize((16, 16), Image.Resampling.NEAREST)
                win.alpha_composite(icon, (x, y))
    scaled = win.resize((w * scale, h * scale), Image.Resampling.NEAREST)

    d = ImageDraw.Draw(scaled)
    title_font, label_font, _caption_font = _preview_fonts()
    # Vanilla chest title at (8, 6), drawn with a drop shadow
    d.text((8 * scale + 3, 6 * scale + 3), title, font=title_font, fill=(20, 8, 3, 255))
    d.text((8 * scale, 6 * scale), title, font=title_font, fill=WARM_CREAM_LT)
    # Client-drawn "Inventory" label at (8, imageHeight - 94), dark gray on the cream area
    label_y = (rows * 18 + 20) * scale
    d.text((8 * scale + 2, label_y + 2), "Inventory", font=label_font, fill=(255, 233, 190, 150))
    d.text((8 * scale, label_y), "Inventory", font=label_font, fill=(64, 40, 24, 255))
    return scaled


@lru_cache(maxsize=None)
def _caption_font_for(caption: str, max_width: int):
    """Cached caption font: largest VT323 size (26..18) that fits the card width."""
    fallback = _preview_fonts()[2]
    font_dir = Path(__file__).resolve().parent / "fonts"
    for size in (26, 24, 22, 20, 18):
        try:
            candidate = ImageFont.truetype(str(font_dir / "VT323-Regular.ttf"), size)
        except OSError:
            return fallback
        if candidate.getlength(caption) <= max_width:
            return candidate
    return fallback


def _compose_menu_preview(cards: list[tuple[Image.Image, str]]) -> Image.Image:
    """Places rendered 4x chest windows on a dark warm backdrop with captions."""
    pad = 18
    top = 14
    caption_h = 48
    win_h = max(img.height for img, _ in cards)
    total_w = sum(img.width for img, _ in cards) + pad * (len(cards) + 1)
    total_h = top + win_h + 12 + caption_h
    page = Image.new("RGBA", (total_w, total_h), c("#17110D"))
    d = ImageDraw.Draw(page)
    for y in range(total_h):
        t = y / max(1, total_h - 1)
        d.line((0, y, total_w, y), fill=ui_mix(c("#17110D"), c("#2D1E14"), t))
    checker = Image.new("RGBA", (total_w, total_h), (0, 0, 0, 0))
    cd = ImageDraw.Draw(checker)
    for y in range(0, total_h, 30):
        for x in range(0, total_w, 30):
            if (x // 30 + y // 30) % 2 == 0:
                cd.rectangle((x, y, x + 29, y + 29), fill=(255, 205, 130, 7))
    page = Image.alpha_composite(page, checker)
    d = ImageDraw.Draw(page)
    _, _, caption_font = _preview_fonts()
    x = pad
    for img, caption in cards:
        # soft opaque shadow around the window mock-up
        d.rounded_rectangle((x - 5, top - 5 + 6, x + img.width + 4, top + img.height + 4 + 6), radius=10, fill=(8, 5, 3, 255))
        page.alpha_composite(img, (x, top))
        cap_font = _caption_font_for(caption, img.width - 16)
        bb = d.textbbox((0, 0), caption, font=cap_font)
        cw = bb[2] - bb[0]
        d.text((x + (img.width - cw) // 2, top + win_h + 14), caption, font=cap_font, fill=WARM_CREAM_SH)
        x += img.width + pad
    return page


def _page_slot_art(tiles: dict[str, Image.Image], rows: int, icons: dict[int, Image.Image],
                   accents: set[int]) -> dict[int, str | Image.Image | list[str | Image.Image]]:
    """Slot art for a parchment page. Icon buttons draw the page_bg tile behind the
    icon, matching the plugin's two-layer page items."""
    art: dict[int, str | Image.Image | list[str | Image.Image]] = {}
    for slot in range(rows * 9):
        r, c = divmod(slot, 9)
        border = _preview_border_tile(tiles, r, c, rows, "page_border")
        if border:
            art[slot] = border
        elif slot in accents:
            art[slot] = "page_accent"
        elif slot in icons:
            art[slot] = ["page_bg", icons[slot]]
        else:
            art[slot] = "page_bg"
    return art


def make_gui_preview(tiles: dict[str, Image.Image], sprites: dict[str, Image.Image], dishes: dict[str, Image.Image],
                     pan_item: Image.Image, oven_tex: dict[str, Image.Image], generic: Image.Image) -> Image.Image:
    """Renders mock-ups of the two /customfoods menu pages (Main and Cooked Dishes) for the README."""
    rows = 6
    title = "Tasty Treats"

    main_icons: dict[int, Image.Image] = {}
    for slot_index, name in {11: "burger", 12: "orange_juice", 13: "grilled_cheese", 14: "mozzarella_sticks", 15: "block_of_cheese"}.items():
        main_icons[slot_index] = sprites[name]
    for slot_index, name in {28: "cheese_helmet", 30: "cheese_chestplate", 32: "cheese_leggings", 34: "cheese_boots"}.items():
        main_icons[slot_index] = sprites[name]
    main_icons[40] = _preview_arrow_icon(False)
    main_page = _render_chest_window(generic, tiles, rows, title, _page_slot_art(tiles, rows, main_icons, {22}))

    cooked_positions = [10, 11, 12, 13, 14, 15, 16, 19, 20, 21, 22, 23, 24, 25]
    cooked_ids = [dish_id for dish_id, _name, _seconds in COOKED_DISH_LABELS]
    cooked_icons: dict[int, Image.Image] = {}
    for slot_index, dish_id in zip(cooked_positions, cooked_ids):
        cooked_icons[slot_index] = dishes[dish_id]
    cooked_icons[30] = oven_item_icon(oven_tex, 32)
    cooked_icons[32] = pan_item
    cooked_icons[40] = _preview_arrow_icon(True)
    cooked_page = _render_chest_window(generic, tiles, rows, title, _page_slot_art(tiles, rows, cooked_icons, {28, 34}))

    return _compose_menu_preview([
        (main_page, "Main page: foods on a parchment page, item cells match the page, arrow = Cooked Dishes"),
        (cooked_page, "Cooked Dishes: 14 dishes, the Oven and Frying Pan; arrow = back"),
    ])


def make_cook_menu_preview(tiles: dict[str, Image.Image], sprites: dict[str, Image.Image], dishes: dict[str, Image.Image],
                           oven_tex: dict[str, Image.Image], pan_item: Image.Image, generic: Image.Image) -> Image.Image:
    """Mock-up of the 27-slot furnace-shaped Oven menu in its cooking and ready states."""
    rows = 3
    title = "Oven"
    pan_icon = pan_item.resize((16, 16), Image.Resampling.NEAREST)
    cook_icon = _preview_cook_icon()
    book_icon = _preview_book_icon()
    ring_overlay = _result_ring_overlay(tiles["result"])

    def state_art(flame: str, arrow: str, result_icon: Image.Image | None,
                  ingredients: dict[int, Image.Image]) -> dict[int, str | Image.Image | list[str | Image.Image]]:
        art: dict[int, str | Image.Image | list[str | Image.Image]] = {}
        for slot in range(27):
            r, c = divmod(slot, 9)
            if r == 0:
                border = _preview_border_tile(tiles, r, c, rows, "border")
                art[slot] = border
            elif c == 0:
                art[slot] = "border_bl" if r == rows - 1 else "border_l"
            elif c == 8:
                art[slot] = "border_br" if r == rows - 1 else "border_r"
            else:
                art[slot] = "bg"
        art[11] = ingredients.get(11, "slot")
        art[12] = ingredients.get(12, "slot")
        art[20] = ingredients.get(20, "slot")
        art[21] = ingredients.get(21, "slot")
        art[13] = flame
        art[14] = arrow
        art[15] = [result_icon, ring_overlay] if result_icon is not None else "result"
        art[22] = pan_icon
        art[23] = cook_icon
        art[24] = "bg"
        art[25] = book_icon
        return art

    cooking_page = _render_chest_window(generic, tiles, rows, title, state_art(
        "flame_2", "arrow_2", None, {11: dishes["fried_egg"], 12: sprites["block_of_cheese"]}))
    ready_page = _render_chest_window(generic, tiles, rows, title, state_art(
        "flame_3", "arrow_4", dishes["breakfast_plate"], {}))
    return _compose_menu_preview([
        (cooking_page, "Cooking: the flame and arrow fill while the dish cooks"),
        (ready_page, "Ready: click the result slot to take the finished dish"),
    ])


def make_recipe_book_preview(tiles: dict[str, Image.Image], dishes: dict[str, Image.Image], generic: Image.Image) -> Image.Image:
    """Mock-up of the Recipe Book page: 14 oven recipes on a framed parchment page."""
    rows = 6
    title = "Recipe Book"
    recipe_slots = [10, 11, 12, 13, 14, 15, 16, 19, 20, 21, 22, 23, 24, 25]
    cooked_ids = [dish_id for dish_id, _name, _seconds in COOKED_DISH_LABELS]
    icons = {slot: dishes[dish_id] for slot, dish_id in zip(recipe_slots, cooked_ids)}
    icons[40] = _preview_arrow_icon(True)
    accents = {28, 34}
    art = _page_slot_art(tiles, rows, icons, accents)
    page = _render_chest_window(generic, tiles, rows, title, art)
    return _compose_menu_preview([
        (page, "Recipe Book: 14 dishes on a framed parchment page; click one to load it"),
    ])



# ---------------------------------------------------------------------------
# Placed Block of Cheese (3D bite models and 32x32 block textures)
# ---------------------------------------------------------------------------
def make_cheese_block_textures() -> dict[str, Image.Image]:
    """Builds the 32x32 textures for a placed Block of Cheese."""
    OUT = c("#5A3A08")
    SHADE = c("#B87812")
    DARK = c("#D99A16")
    MID = c("#F0B92C")
    BASE = c("#FFD446")
    LIGHT = c("#FFE37F")
    HI = c("#FFF5C4")
    HOLE = c("#C98A16")
    HOLE_DARK = c("#A96A0E")
    HOLE_LIGHT = c("#FFF0B0")
    CUT_BASE = c("#FFE88A")
    CUT_LIGHT = c("#FFF2B8")
    CUT_SHADE = c("#F5D262")

    def hole(cv: Canvas, x0: int, y0: int, x1: int, y1: int,
             fill: Color = HOLE, dark: Color = HOLE_DARK, light: Color = HOLE_LIGHT) -> None:
        cv.ellipse(x0, y0, x1, y1, dark)
        cv.ellipse(x0 + 1, y0 + 1, x1 - 1, y1 - 1, fill)
        cv.p(x0 + 1, y0 + 1, light)

    # Top face: yellow cheese with a light bevel, a soft sheen and holes.
    top = Canvas()
    top.rect(0, 0, 31, 31, BASE)
    top.rect(2, 2, 29, 29, BASE)
    top.hline(2, 29, 2, LIGHT)
    top.vline(2, 2, 29, LIGHT)
    top.hline(2, 29, 29, SHADE)
    top.vline(29, 2, 29, SHADE)
    top.rect(4, 4, 13, 7, LIGHT)
    top.hline(5, 9, 4, HI)
    top.p(5, 5, HI)
    hole(top, 8, 10, 13, 15)
    hole(top, 19, 6, 25, 11)
    hole(top, 15, 18, 20, 22)
    hole(top, 23, 20, 27, 24)
    hole(top, 6, 21, 11, 25)
    hole(top, 11, 13, 14, 15, fill=DARK, dark=HOLE, light=LIGHT)

    # Side face: the lower half of the texture is what side faces show.
    side = Canvas()
    side.rect(0, 0, 31, 31, MID)
    side.hline(2, 29, 16, LIGHT)
    side.hline(3, 28, 17, BASE)
    side.rect(2, 18, 29, 27, BASE)
    side.hline(4, 10, 18, LIGHT)
    side.hline(20, 26, 25, LIGHT)
    side.vline(3, 17, 27, LIGHT)
    side.vline(2, 17, 28, SHADE)
    side.vline(29, 17, 28, SHADE)
    side.rect(2, 28, 29, 30, SHADE)
    side.hline(2, 29, 31, DARK)
    hole(side, 8, 20, 13, 24)
    hole(side, 20, 19, 25, 23)
    hole(side, 14, 24, 17, 26, fill=DARK, dark=HOLE, light=LIGHT)

    # Cut face: pale cheese inside, shown on the side a slice was taken from.
    cut = Canvas()
    cut.rect(0, 0, 31, 31, CUT_BASE)
    cut.hline(2, 29, 16, CUT_LIGHT)
    cut.hline(2, 29, 17, HI)
    cut.rect(5, 19, 11, 21, CUT_LIGHT)
    cut.rect(18, 25, 26, 27, CUT_SHADE)
    cut.vline(2, 16, 30, CUT_SHADE)
    cut.vline(29, 16, 30, CUT_SHADE)
    cut.hline(2, 29, 30, CUT_SHADE)
    cut.hline(2, 29, 31, SHADE)
    hole(cut, 9, 21, 13, 24, fill=CUT_SHADE, dark=HOLE, light=HOLE_LIGHT)
    hole(cut, 20, 18, 24, 21, fill=CUT_SHADE, dark=HOLE, light=HOLE_LIGHT)
    hole(cut, 15, 25, 17, 27, fill=CUT_SHADE, dark=HOLE, light=HOLE_LIGHT)

    # Bottom face: darker rind, mostly hidden on the ground.
    bottom = Canvas()
    bottom.rect(0, 0, 31, 31, DARK)
    bottom.rect(2, 2, 29, 29, DARK)
    bottom.hline(2, 29, 2, MID)
    bottom.vline(2, 2, 29, MID)
    bottom.hline(2, 29, 29, SHADE)
    bottom.vline(29, 2, 29, SHADE)
    for y in (7, 13, 19, 25):
        bottom.hline(4, 27, y, SHADE)
    hole(bottom, 8, 9, 12, 12, fill=HOLE, dark=OUT, light=MID)
    hole(bottom, 19, 17, 24, 21, fill=HOLE, dark=OUT, light=MID)
    return {"top": top.img, "side": side.img, "cut": cut.img, "bottom": bottom.img}


def write_cheese_block_assets(textures: dict[str, Image.Image]) -> None:
    """Saves the block textures, the seven bite models, and their item model definitions."""
    root = PACK / "assets" / "foodpack"
    tex_dir = root / "textures" / "block"
    items_dir = root / "items" / "cheese"
    models_dir = root / "models" / "block" / "cheese"
    for directory in (tex_dir, items_dir, models_dir):
        directory.mkdir(parents=True, exist_ok=True)
    for name, img in textures.items():
        img.save(tex_dir / f"cheese_{name}.png")
    for bites in range(7):
        model_id = f"foodpack:block/cheese/bites_{bites}"
        (items_dir / f"bites_{bites}.json").write_text(
            json.dumps({"model": {"type": "minecraft:model", "model": model_id}}, indent=2) + "\n",
            encoding="utf-8",
        )
        x0 = 1 + 2 * bites
        west = "#inside" if bites > 0 else "#side"
        model = {
            "textures": {
                "particle": "foodpack:block/cheese_side",
                "top": "foodpack:block/cheese_top",
                "bottom": "foodpack:block/cheese_bottom",
                "side": "foodpack:block/cheese_side",
                "inside": "foodpack:block/cheese_cut",
            },
            "elements": [
                {
                    "from": [x0, 0, 1],
                    "to": [15, 8, 15],
                    "faces": {
                        "down": {"texture": "#bottom"},
                        "up": {"texture": "#top"},
                        "north": {"texture": "#side"},
                        "south": {"texture": "#side"},
                        "west": {"texture": west},
                        "east": {"texture": "#side"},
                    },
                }
            ],
        }
        (models_dir / f"bites_{bites}.json").write_text(json.dumps(model, indent=2) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# Pack icon and README preview
# ---------------------------------------------------------------------------
def make_icon(sprites: dict[str, Image.Image]) -> Image.Image:
    size = 128
    icon = Image.new("RGBA", (size, size), c("#152A2B"))
    px = icon.load()
    for y in range(size):
        for x in range(size):
            px[x, y] = c("#1B3535") if ((x // 8) + (y // 8)) % 2 == 0 else c("#173030")
    d = ImageDraw.Draw(icon)
    d.rounded_rectangle((5, 5, 122, 122), radius=14, fill=c("#21423E"), outline=c("#E3A53A"), width=3)
    d.rounded_rectangle((10, 10, 117, 117), radius=10, outline=c("#8C5B22"), width=1)
    for x, y in [(17, 17), (110, 19), (19, 105), (108, 108), (64, 15)]:
        d.rectangle((x - 1, y - 1, x + 1, y + 1), fill=c("#FFD66B"))

    def place(name: str, box: int, x: int, y: int) -> None:
        sprite = sprites[name].resize((box, box), Image.Resampling.NEAREST)
        icon.alpha_composite(sprite, (x, y))

    place("burger", 60, 12, 14)
    place("orange_juice", 50, 74, 14)
    place("grilled_cheese", 50, 14, 70)
    place("cheese_helmet", 50, 72, 70)
    return icon


def make_preview(sprites: dict[str, Image.Image]) -> Image.Image:
    width, height = 1200, 960
    base = Image.new("RGBA", (width, height), c("#101F21"))
    d = ImageDraw.Draw(base)
    for y in range(height):
        t = y / height
        d.line((0, y, width, y), fill=(int(13 + 10 * t), int(26 + 18 * t), int(28 + 16 * t), 255))
    overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for y in range(0, height, 40):
        for x in range(0, width, 40):
            if (x // 40 + y // 40) % 2 == 0:
                od.rectangle((x, y, x + 39, y + 39), fill=(255, 255, 255, 7))
    glow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((100, 30, 1100, 930), fill=(49, 131, 119, 28))
    img = Image.alpha_composite(Image.alpha_composite(base, overlay), glow)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, width, 8), fill=c("#E3A53A"))
    d.rectangle((0, height - 8, width, height), fill=c("#2E7D74"))

    font_dir = Path(__file__).resolve().parent / "fonts"
    try:
        title_font = ImageFont.truetype(str(font_dir / "PressStart2P-Regular.ttf"), 34)
        sub_font = ImageFont.truetype(str(font_dir / "VT323-Regular.ttf"), 34)
        card_title = ImageFont.truetype(str(font_dir / "PressStart2P-Regular.ttf"), 16)
        card_title_small = ImageFont.truetype(str(font_dir / "PressStart2P-Regular.ttf"), 13)
        badge_font = ImageFont.truetype(str(font_dir / "PressStart2P-Regular.ttf"), 11)
        card_font = ImageFont.truetype(str(font_dir / "VT323-Regular.ttf"), 27)
        small_font = ImageFont.truetype(str(font_dir / "VT323-Regular.ttf"), 25)
        footer_font = ImageFont.truetype(str(font_dir / "VT323-Regular.ttf"), 27)
    except OSError:
        title_font = sub_font = card_title = card_title_small = badge_font = card_font = small_font = footer_font = ImageFont.load_default()

    d.text((46, 30), "TASTY TREATS", font=title_font, fill=c("#FFF4D6"))
    d.text((48, 80), "Minecraft Java 26.2  /  Paper 26.2 + Java 25  /  Resource Pack + Plugin", font=sub_font, fill=c("#A9CCC5"))
    badge_text = "19 FOODS + OVEN + PAN"
    bb = d.textbbox((0, 0), badge_text, font=badge_font)
    bw = bb[2] - bb[0]
    bx1 = 1154
    bx0 = bx1 - bw - 36
    d.rounded_rectangle((bx0, 38, bx1, 76), radius=8, fill=c("#1A3334"), outline=c("#3A6763"), width=2)
    d.text((bx0 + 18, 50), badge_text, font=badge_font, fill=c("#FFD66B"))

    card_w, card_h, gap = 356, 350, 22
    start_x = (width - (card_w * 3 + gap * 2)) // 2
    rows = [130, 498]
    cards = [
        (0, "burger", "Burger", "#FFB347", ["+35% size", "-25% movement speed", "+8 max health (4 hearts)"], "Big, tough, and slow for 3:00", "3:00"),
        (0, "orange_juice", "Orange Juice", "#FF9F43", ["-30% size", "+35% movement speed", "Drinkable bottle"], "Small, quick, and zesty for 3:00", "3:00"),
        (0, "grilled_cheese", "Grilled Cheese", "#FFD66B", ["-35% movement speed", "Regeneration I"], "Slow and healing for 3:00", "3:00"),
        (1, "mozzarella_sticks", "Mozzarella Sticks", "#FFC85A", ["+20% movement speed", "+4 max health (2 hearts)"], "Crisp, melty, and quick for 3:00", "3:00"),
        (1, "block_of_cheese", "Block of Cheese", "#FFD83D", ["-40% movement speed", "+12 max health (6 hearts)"], "Place it, then eat 7 slices like cake", "3:00"),
        (1, "cheese_armor", "Cheese Armor", "#FFE066", ["+30 armor, +20 toughness", "Protection IV on every piece", "Set: Resistance II, Fire Res."], "The best armor in the world", "SET"),
    ]
    row_index = {0: 0, 1: 0}
    for row, key, name, accent, lines, blurb, pill in cards:
        index = row_index[row]
        row_index[row] += 1
        x0 = start_x + index * (card_w + gap)
        top = rows[row]
        d.rounded_rectangle((x0 + 4, top + 6, x0 + card_w + 4, top + card_h + 6), radius=20, fill=(3, 10, 11, 110))
        d.rounded_rectangle((x0, top, x0 + card_w, top + card_h), radius=20, fill=c("#183032"), outline=c("#37605D"), width=2)
        d.rounded_rectangle((x0 + 2, top + 2, x0 + card_w - 2, top + 60), radius=18, fill=c("#203D3E"))
        d.rectangle((x0 + 2, top + 40, x0 + card_w - 2, top + 60), fill=c("#203D3E"))
        d.line((x0 + 2, top + 60, x0 + card_w - 2, top + 60), fill=c("#3D6A66"), width=2)
        d.rectangle((x0 + 20, top + 20, x0 + 25, top + 42), fill=c(accent))
        name_font = card_title_small if len(name) > 11 else card_title
        d.text((x0 + 34, top + (25 if len(name) > 11 else 22)), name, font=name_font, fill=c(accent))
        tb = d.textbbox((0, 0), pill, font=badge_font)
        pw = tb[2] - tb[0] + 18
        d.rounded_rectangle((x0 + card_w - pw - 14, top + 18, x0 + card_w - 14, top + 44), radius=9, fill=c("#152A2B"), outline=c("#3D6A66"), width=1)
        d.text((x0 + card_w - pw - 5, top + 26), pill, font=badge_font, fill=c("#A9CCC5"))

        if key == "cheese_armor":
            pieces = ["cheese_helmet", "cheese_chestplate", "cheese_leggings", "cheese_boots"]
            cell, cell_gap = 68, 8
            gx = x0 + (card_w - (cell * 2 + cell_gap)) // 2
            gy = top + 66
            for i, piece in enumerate(pieces):
                px0 = gx + (i % 2) * (cell + cell_gap)
                py0 = gy + (i // 2) * (cell + cell_gap)
                sprite = sprites[piece].resize((cell, cell), Image.Resampling.NEAREST)
                img.alpha_composite(sprite, (px0, py0))
            d = ImageDraw.Draw(img)
            line_y = top + 228
        else:
            sprite = sprites[key].resize((160, 160), Image.Resampling.NEAREST)
            shadow = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
            shadow.putalpha(sprite.getchannel("A").point(lambda a: int(a * 0.35)))
            sx = x0 + (card_w - 160) // 2
            sy = top + 68
            img.alpha_composite(shadow, (sx + 5, sy + 7))
            img.alpha_composite(sprite, (sx, sy))
            d = ImageDraw.Draw(img)
            line_y = top + 236

        for line in lines:
            col = c("#FF8A6B") if line.startswith("-") else c("#9FE07A")
            d.ellipse((x0 + 24, line_y + 9, x0 + 30, line_y + 15), fill=col)
            d.text((x0 + 39, line_y), line, font=card_font, fill=c("#E6F1EE"))
            line_y += 26
        d.line((x0 + 22, top + 314, x0 + card_w - 22, top + 314), fill=c("#2D504E"), width=1)
        d.text((x0 + 22, top + 320), blurb, font=small_font, fill=c("#8FB3AD"))

    d = ImageDraw.Draw(img)
    hints = [
        "Menu:  /customfoods  -  click for a stack, shift-click for one  -  19 foods, Oven + Pan",
        "Oven:  craft Oven + Pan, place Oven, add Pan, right-click  -  14 dishes in the Recipe Book",
    ]
    for i, hint in enumerate(hints):
        tb = d.textbbox((0, 0), hint, font=footer_font)
        d.text(((width - (tb[2] - tb[0])) // 2, 868 + i * 30), hint, font=footer_font, fill=c("#7EA29C"))
    return img


# ---------------------------------------------------------------------------
# Oven cooking: 14 dish sprites, Oven and Pan textures, 3D models, mock-up
# ---------------------------------------------------------------------------

FOOD_IDS = [
    "burger", "orange_juice", "grilled_cheese", "mozzarella_sticks", "block_of_cheese",
    "fried_egg", "bacon", "cheesy_omelette", "breakfast_plate", "pancakes", "chorus_crepe", "donut",
    "fish_and_chips", "seared_salmon", "steak_dinner", "nuggets", "veggie_stir_fry", "loaded_fries",
    "gourmet_meal",
]

# Cooked dish id -> SonionCooking 16x16 texture name. The five classic foods keep
# their own sprites, except Burger which uses the SonionCooking burger texture.
SONION_DISH_TEXTURES = {
    "fried_egg": "fried_egg",
    "bacon": "bacon",
    "cheesy_omelette": "omelette",
    "breakfast_plate": "breakfast_plate",
    "pancakes": "pancakes",
    "chorus_crepe": "chorus_crepe",
    "donut": "donut",
    "fish_and_chips": "fish_and_chips",
    "seared_salmon": "seared_salmon",
    "steak_dinner": "steak_dinner",
    "nuggets": "nuggets",
    "veggie_stir_fry": "stir_fry",
    "loaded_fries": "fries",
    "gourmet_meal": "gourmet_meal",
}


def make_fried_egg() -> Image.Image:
    cv = Canvas()
    W_OUT, W_SH, W, W_HI = c("#B8A98C"), c("#E8DCC0"), c("#FFF8E6"), c("#FFFFFF")
    CRISP_D, CRISP = c("#B07A2A"), c("#D9A441")
    Y_OUT, Y_D, Y, Y_L, Y_HI = c("#B85C00"), c("#E88A10"), c("#FFB81F"), c("#FFD84A"), c("#FFF3A8")
    cv.ellipse(3, 5, 28, 27, W_OUT)
    cv.ellipse(4, 6, 27, 26, W_SH)
    cv.ellipse(5, 7, 26, 25, W)
    cv.ellipse(7, 9, 22, 20, W_HI)
    for x, y in [(4, 12), (5, 13), (4, 16), (5, 17), (6, 20), (7, 21), (9, 24), (10, 25), (14, 26), (18, 26), (22, 25), (25, 23), (27, 20), (27, 17), (26, 13), (24, 9), (21, 7), (17, 6)]:
        cv.p(x, y, CRISP)
    for x, y in [(4, 14), (5, 18), (8, 22), (12, 25), (20, 25), (26, 21), (27, 15), (23, 8)]:
        cv.p(x, y, CRISP_D)
    cv.ellipse(11, 10, 22, 21, Y_OUT)
    cv.ellipse(12, 11, 21, 20, Y_D)
    cv.ellipse(12, 12, 21, 20, Y)
    cv.ellipse(13, 12, 20, 18, Y_L)
    cv.ellipse(14, 12, 17, 14, Y_HI)
    cv.p(15, 12, W_HI)
    return cv.img


def make_bacon() -> Image.Image:
    cv = Canvas()
    OUT = c("#3E1006")
    DARK = c("#8A2412")
    MID = c("#C43C1C")
    RED = c("#E4612E")
    FAT = c("#F6C59A")
    FAT_D = c("#DC9A6A")
    FAT_HI = c("#FFE6CC")

    def strip(base_y: int, phase: float, fat_shift: int) -> None:
        for x in range(3, 29):
            top = base_y + int(round(math.sin(x / 3.0 + phase) * 1.7))
            for dy in range(7):
                if x in (3, 28) and dy in (0, 6):
                    continue
                y = top + dy
                if dy in (0, 6) or x in (3, 28):
                    col = OUT
                elif dy == 1:
                    col = RED
                elif dy == 5:
                    col = DARK
                elif dy in (2, 3, 4) and (x + fat_shift) % 6 in (0, 1):
                    col = FAT if (dy == 2 or (x + fat_shift) % 6 == 0) else FAT_D
                elif dy == 2 and (x + fat_shift) % 6 == 2:
                    col = FAT_HI
                else:
                    col = MID
                cv.p(x, y, col)

    strip(6, 0.4, 0)
    strip(18, 2.2, 3)
    return cv.img


def make_cheesy_omelette() -> Image.Image:
    cv = Canvas()
    OUT = c("#6A3E0A")
    EDGE = c("#C98A1C")
    GOLD_D = c("#E8A62A")
    GOLD = c("#FFC94A")
    LIGHT = c("#FFE08A")
    HI = c("#FFF3C4")
    CH_OUT = c("#B8781A")
    CH = c("#FFD84A")
    CH_HI = c("#FFF2A8")
    FOLD = c("#B0721A")
    # Lower fold of the omelette.
    cv.ellipse(3, 14, 28, 28, OUT)
    cv.ellipse(4, 15, 27, 27, EDGE)
    cv.ellipse(5, 16, 26, 26, GOLD_D)
    cv.ellipse(6, 17, 25, 25, GOLD)
    cv.hline(8, 22, 23, EDGE)
    cv.hline(9, 20, 24, GOLD_D)
    # Dome top, cut off at the fold line.
    dome = Canvas()
    dome.ellipse(3, 4, 28, 30, OUT)
    dome.ellipse(4, 5, 27, 29, EDGE)
    dome.ellipse(5, 6, 26, 28, GOLD_D)
    dome.ellipse(6, 7, 25, 27, GOLD)
    dome.ellipse(8, 7, 21, 16, LIGHT)
    dome.ellipse(10, 7, 17, 12, HI)
    for y in range(19, 32):
        for x in range(32):
            if dome.px[x, y][3]:
                dome.px[x, y] = (0, 0, 0, 0)
    cv.img.alpha_composite(dome.img)
    cv.hline(6, 25, 18, FOLD)
    cv.hline(8, 23, 19, EDGE)
    # Melted cheese oozing over the fold.
    cv.rrect(8, 17, 23, 21, 2, CH_OUT)
    cv.rrect(9, 17, 22, 20, 2, CH)
    cv.hline(10, 16, 17, CH_HI)
    for x, y1 in [(10, 24), (15, 26), (20, 23), (12, 22), (18, 22)]:
        cv.vline(x, 20, y1, CH)
        cv.p(x, y1 + 1, CH_OUT)
        cv.vline(x + 1, 21, y1, CH_OUT)
    return cv.img


def make_hash_browns() -> Image.Image:
    cv = Canvas()
    OUT = c("#4A2A0C")
    SH = c("#A8641A")
    MID = c("#D6902C")
    GOLD = c("#F2B44A")
    LIGHT = c("#FFD476")
    HI = c("#FFEBB0")

    def patty(x0: int, y0: int, x1: int, y1: int) -> None:
        cv.ellipse(x0, y0, x1, y1, OUT)
        cv.ellipse(x0 + 1, y0 + 1, x1 - 1, y1 - 1, SH)
        cv.ellipse(x0 + 2, y0 + 2, x1 - 2, y1 - 2, MID)
        cv.ellipse(x0 + 3, y0 + 2, x1 - 5, y0 + 6, GOLD)

    patty(3, 5, 21, 18)
    patty(10, 13, 29, 27)
    for x, y, length in [(6, 9, 4), (8, 12, 5), (13, 8, 4), (5, 14, 3), (15, 18, 6), (18, 21, 5), (22, 17, 4), (12, 22, 4), (20, 24, 5), (24, 21, 3)]:
        for i in range(length):
            cv.p(x + i, y + (i % 2), LIGHT if (x + i + y) % 3 else GOLD)
    for x, y in [(7, 11), (11, 9), (16, 23), (21, 20), (25, 18), (14, 25), (23, 25)]:
        cv.p(x, y, SH)
    for x, y in [(6, 8), (9, 13), (13, 7), (16, 19), (19, 20), (13, 21), (21, 23), (25, 22)]:
        cv.p(x, y, HI)
    return cv.img


def make_pancakes() -> Image.Image:
    cv = Canvas()
    OUT = c("#5A3410")
    SH = c("#B87A28")
    MID = c("#E0A345")
    GOLD = c("#F6C264")
    LIGHT = c("#FFDFA0")
    HI = c("#FFF2CE")
    SYRUP_D = c("#8A4A10")
    SYRUP = c("#C8781E")
    SYRUP_HI = c("#EEA53C")
    BUTTER_D = c("#E0B030")
    BUTTER = c("#FFE66D")
    BUTTER_HI = c("#FFF7C4")

    def cake(x0: int, y0: int, x1: int, y1: int) -> None:
        cv.ellipse(x0, y0, x1, y1, OUT)
        cv.ellipse(x0 + 1, y0 + 1, x1 - 1, y1 - 1, SH)
        cv.ellipse(x0 + 2, y0 + 2, x1 - 2, y1 - 1, MID)
        cv.ellipse(x0 + 3, y0 + 2, x1 - 3, y1 - 3, GOLD)
        cv.ellipse(x0 + 5, y0 + 2, x1 - 7, y1 - 6, LIGHT)

    cake(3, 20, 29, 29)
    cake(2, 13, 30, 23)
    cake(4, 6, 28, 17)
    cv.hline(6, 26, 29, SH)
    cv.hline(6, 26, 23, SH)
    cv.hline(8, 24, 17, SH)
    cv.hline(9, 20, 8, HI)
    cv.ellipse(9, 7, 23, 13, SYRUP_D)
    cv.ellipse(10, 8, 22, 12, SYRUP)
    cv.hline(12, 17, 8, SYRUP_HI)
    for x, y1 in [(10, 19), (13, 22), (19, 20), (22, 17), (16, 16)]:
        cv.vline(x, 11, y1, SYRUP)
        cv.p(x, y1 + 1, SYRUP_D)
        cv.vline(x + 1, 12, y1, SYRUP_D)
    cv.p(11, 13, SYRUP_HI)
    cv.p(20, 12, SYRUP_HI)
    cv.rect(13, 3, 19, 7, BUTTER_D)
    cv.rect(13, 3, 18, 6, BUTTER)
    cv.hline(14, 17, 3, BUTTER_HI)
    cv.vline(19, 4, 7, BUTTER_D)
    return cv.img


def make_french_toast() -> Image.Image:
    cv = Canvas()
    OUT = c("#5A2E0C")
    CRUST = c("#A8641E")
    GOLD_D = c("#D9962E")
    GOLD = c("#F2B84E")
    LIGHT = c("#FFD98A")
    HI = c("#FFF0C8")
    SYRUP_D = c("#8A4A10")
    SYRUP = c("#C8781E")
    BUTTER = c("#FFE66D")
    BUTTER_HI = c("#FFF7C4")
    BUTTER_D = c("#E0B030")
    cv.poly([(4, 12), (16, 4), (28, 12), (16, 22)], OUT)
    cv.poly([(6, 12), (16, 6), (26, 12), (16, 20)], CRUST)
    cv.poly([(8, 12), (16, 8), (24, 12), (16, 18)], GOLD_D)
    cv.poly([(9, 12), (16, 9), (22, 12), (16, 17)], GOLD)
    cv.poly([(11, 12), (16, 10), (19, 12), (16, 14)], LIGHT)
    cv.poly([(3, 20), (16, 12), (29, 20), (16, 30)], OUT)
    cv.poly([(5, 20), (16, 14), (27, 20), (16, 28)], CRUST)
    cv.poly([(7, 20), (16, 15), (25, 20), (16, 26)], GOLD_D)
    cv.poly([(8, 20), (16, 16), (23, 20), (16, 25)], GOLD)
    cv.poly([(10, 20), (16, 17), (20, 20), (16, 23)], LIGHT)
    for x, y in [(9, 20), (11, 19), (13, 18), (15, 18), (17, 18), (19, 19), (21, 20), (22, 21)]:
        cv.p(x, y, SYRUP)
        cv.p(x, y + 1, SYRUP_D)
    for x, y in [(10, 21), (14, 20), (18, 20), (20, 22)]:
        cv.p(x, y + 1, SYRUP)
    cv.rect(14, 9, 18, 11, BUTTER)
    cv.hline(14, 17, 9, BUTTER_HI)
    cv.vline(18, 9, 11, BUTTER_D)
    for x, y in [(8, 17), (12, 15), (20, 15), (24, 18), (16, 13)]:
        cv.p(x, y, HI)
    return cv.img


def make_waffles() -> Image.Image:
    cv = Canvas()
    OUT = c("#4E2A0A")
    SH = c("#B06E20")
    MID = c("#E09A34")
    GOLD = c("#F8BC52")
    LIGHT = c("#FFD880")
    POOL = c("#8A4A10")
    POOL_HI = c("#C8781E")
    BUTTER = c("#FFE66D")
    BUTTER_HI = c("#FFF7C4")
    BUTTER_D = c("#E0B030")
    cv.ellipse(3, 5, 28, 29, OUT)
    cv.ellipse(4, 6, 27, 28, SH)
    cv.ellipse(5, 7, 26, 27, MID)
    cv.ellipse(6, 8, 25, 26, GOLD)
    for r in range(4):
        for q in range(4):
            px = 6 + q * 5 + (r % 2) * 2
            py = 9 + r * 5
            if ((px + 1.5 - 15.5) / 10.5) ** 2 + ((py + 1.5 - 17.0) / 10.5) ** 2 > 0.78:
                continue
            cv.rrect(px, py, px + 3, py + 3, 1, SH)
            cv.rrect(px, py, px + 2, py + 2, 1, POOL)
            cv.p(px, py, POOL_HI)
    cv.rect(12, 10, 19, 15, POOL)
    cv.rect(13, 11, 18, 14, BUTTER)
    cv.hline(14, 17, 11, BUTTER_HI)
    cv.vline(18, 12, 14, BUTTER_D)
    for x, y in [(8, 8), (10, 7), (13, 7), (21, 10), (24, 14)]:
        cv.p(x, y, LIGHT)
    return cv.img


def make_fish_and_chips() -> Image.Image:
    cv = Canvas()
    PLATE_OUT = c("#4A5560")
    PLATE = c("#C8D2DC")
    PLATE_HI = c("#EEF3F8")
    cv.ellipse(2, 15, 30, 30, PLATE_OUT)
    cv.ellipse(3, 16, 29, 29, PLATE)
    cv.ellipse(5, 18, 24, 27, PLATE_HI)
    FRY_OUT = c("#6A3E0C")
    FRY_D = c("#D9962A")
    FRY = c("#FFC94A")
    FRY_HI = c("#FFE9A0")
    for x0, y0, x1, y1 in [(19, 11, 23, 24), (23, 13, 27, 25), (16, 14, 20, 26), (21, 9, 25, 16)]:
        cv.rect(x0, y0, x1, y1, FRY_OUT)
        cv.rect(x0 + 1, y0 + 1, x1 - 1, y1 - 1, FRY_D)
        cv.vline(x0 + 1, y0 + 1, y1 - 1, FRY)
        cv.vline(x0 + 2, y0 + 2, y1 - 2, FRY_HI)
        cv.hline(x0 + 1, x1 - 1, y0 + 1, FRY)
    BAT_OUT = c("#6A3E0C")
    BAT_D = c("#C9881E")
    BAT = c("#F2B43C")
    BAT_L = c("#FFD874")
    BAT_HI = c("#FFF0B8")
    cv.ellipse(2, 5, 21, 21, BAT_OUT)
    cv.ellipse(3, 6, 20, 20, BAT_D)
    cv.ellipse(4, 7, 19, 19, BAT)
    cv.ellipse(5, 7, 16, 15, BAT_L)
    cv.ellipse(7, 8, 12, 11, BAT_HI)
    for x, y in [(6, 16), (9, 17), (13, 16), (16, 14), (17, 11), (8, 12), (12, 13)]:
        cv.p(x, y, BAT_D)
    for x, y in [(7, 15), (11, 15), (15, 13), (5, 11)]:
        cv.p(x, y, BAT_HI)
    for x, y in [(4, 24), (7, 25), (11, 24)]:
        cv.p(x, y, c("#6FBF3A"))
        cv.p(x + 1, y, c("#9BE05A"))
    return cv.img


def make_seared_salmon() -> Image.Image:
    cv = Canvas()
    PLATE_OUT = c("#3A2E3E")
    PLATE = c("#E8E0EA")
    PLATE_SH = c("#B8AEC0")
    cv.ellipse(2, 12, 30, 29, PLATE_OUT)
    cv.ellipse(3, 13, 29, 28, PLATE)
    cv.ellipse(5, 16, 26, 27, PLATE_SH)
    cv.ellipse(5, 16, 25, 26, c("#F6F1F8"))
    OUT = c("#7A2418")
    CRUST = c("#B84A2A")
    FISH = c("#FF8A6E")
    FAT = c("#FFE0D2")
    cv.poly([(5, 14), (22, 8), (28, 12), (11, 19)], OUT)
    cv.poly([(6, 14), (22, 9), (27, 12), (11, 18)], CRUST)
    cv.poly([(7, 14), (22, 10), (25, 12), (11, 17)], FISH)
    for i in range(4):
        x0 = 10 + i * 4
        thick_line(cv, x0, 15 - i, x0 + 3, 11 - i, 1, FAT)
    for x, y in [(9, 12), (13, 11), (17, 10), (21, 9)]:
        cv.p(x, y, c("#FFB49C"))
    BERRY_D = c("#8A1A2A")
    BERRY = c("#E03A4A")
    BERRY_HI = c("#FF8A90")
    for bx, by in [(21, 21), (24, 19), (18, 23)]:
        cv.ellipse(bx, by, bx + 3, by + 3, BERRY_D)
        cv.ellipse(bx, by, bx + 2, by + 2, BERRY)
        cv.p(bx, by, BERRY_HI)
    for x, y in [(7, 22), (10, 24), (14, 21)]:
        cv.p(x, y, c("#6FBF3A"))
    return cv.img


def make_roast_chicken() -> Image.Image:
    cv = Canvas()
    PLATE_OUT = c("#3E4E66")
    PLATE = c("#DCE6F2")
    PLATE_HI = c("#F4F8FD")
    PLATE_SH = c("#A9B8CC")
    cv.ellipse(1, 15, 31, 30, PLATE_OUT)
    cv.ellipse(2, 16, 30, 29, PLATE)
    cv.ellipse(4, 18, 26, 27, PLATE_HI)
    cv.hline(6, 26, 28, PLATE_SH)
    OUT = c("#4A2408")
    SH = c("#9A5416")
    MID = c("#C97A22")
    GOLD = c("#E89A32")
    LIGHT = c("#FFC45C")
    HI = c("#FFE39A")
    BONE = c("#F4EEDC")
    BONE_OUT = c("#B8A98C")
    cv.ellipse(5, 6, 27, 25, OUT)
    cv.ellipse(6, 7, 26, 24, SH)
    cv.ellipse(7, 8, 25, 23, MID)
    cv.ellipse(8, 8, 22, 19, GOLD)
    cv.ellipse(9, 8, 18, 14, LIGHT)
    cv.ellipse(11, 8, 15, 11, HI)
    for x, y in [(12, 14), (16, 16), (19, 13), (14, 19), (21, 18)]:
        cv.p(x, y, SH)
    for bx, by, left in [(23, 4, False), (3, 8, True)]:
        cv.ellipse(bx, by, bx + 6, by + 8, OUT)
        cv.ellipse(bx + 1, by + 1, bx + 5, by + 7, MID)
        cv.ellipse(bx + 1, by + 1, bx + 3, by + 4, LIGHT)
        bone_x = bx + (5 if not left else 0)
        cv.rect(bone_x, by - 2, bone_x + 2, by, BONE_OUT)
        cv.rect(bone_x, by - 2, bone_x + 1, by - 1, BONE)
    for x, y in [(3, 24), (6, 25), (8, 24), (25, 22), (28, 21)]:
        cv.p(x, y, c("#6FBF3A"))
        cv.p(x + 1, y, c("#9BE05A"))
    return cv.img


def make_beef_stew() -> Image.Image:
    cv = Canvas()
    STEAM = c("#D8D2E0")
    for x, y0, y1 in [(11, 1, 5), (16, 0, 4), (21, 1, 5)]:
        for y in range(y0, y1 + 1):
            xx = x + (1 if (y // 2) % 2 == 0 else 0)
            cv.p(xx, y, STEAM)
            cv.p(xx + 1, y + 1, STEAM)
    OUT = c("#2E1608")
    RIM = c("#B8672A")
    RIM_L = c("#E89A4C")
    RIM_D = c("#7A3C14")
    BOWL = c("#8A4A1C")
    BOWL_D = c("#5A2A0E")
    BOWL_L = c("#B86A30")
    bowl = Canvas()
    bowl.ellipse(2, 8, 29, 32, OUT)
    bowl.ellipse(3, 9, 28, 31, BOWL_D)
    bowl.ellipse(4, 10, 27, 30, BOWL)
    bowl.vline(6, 19, 26, BOWL_L)
    bowl.vline(7, 21, 25, BOWL_L)
    for y in range(0, 15):
        for x in range(32):
            bowl.px[x, y] = (0, 0, 0, 0)
    cv.img.alpha_composite(bowl.img)
    cv.ellipse(2, 7, 29, 16, OUT)
    cv.ellipse(3, 8, 28, 15, RIM_D)
    cv.ellipse(4, 9, 27, 14, RIM)
    cv.hline(7, 22, 9, RIM_L)
    ST_OUT = c("#3A1A08")
    ST = c("#7A3A16")
    cv.ellipse(6, 10, 25, 14, ST_OUT)
    cv.ellipse(7, 10, 24, 13, ST)
    BEEF_D = c("#5A2410")
    BEEF = c("#8A3E1C")
    BEEF_L = c("#B0522A")
    CARROT_D = c("#C8561A")
    CARROT = c("#FF8A2A")
    CARROT_L = c("#FFB45C")
    POTATO = c("#F2D27A")
    POTATO_HI = c("#FFF0B8")
    for x, y in [(9, 10), (12, 12), (18, 10), (21, 12)]:
        cv.rect(x, y, x + 2, y + 1, BEEF)
        cv.p(x, y, BEEF_L)
        cv.p(x + 2, y + 1, BEEF_D)
    for x, y in [(14, 10), (23, 10), (7, 12)]:
        cv.rect(x, y, x + 1, y + 1, CARROT)
        cv.p(x, y, CARROT_L)
        cv.p(x + 1, y + 1, CARROT_D)
    for x, y in [(10, 12), (16, 12), (20, 13)]:
        cv.rect(x, y, x + 2, y + 1, POTATO)
        cv.p(x, y, POTATO_HI)
    for x, y in [(15, 10), (19, 12), (8, 10), (24, 13), (13, 13)]:
        cv.p(x, y, c("#6FBF3A"))
    return cv.img


def make_veggie_stir_fry() -> Image.Image:
    cv = Canvas()
    PLATE_OUT = c("#3A4452")
    PLATE = c("#E2E8F0")
    PLATE_SH = c("#B4C0CE")
    cv.ellipse(2, 8, 30, 29, PLATE_OUT)
    cv.ellipse(3, 9, 29, 28, PLATE)
    cv.ellipse(5, 12, 26, 26, PLATE_SH)
    cv.ellipse(5, 12, 25, 25, c("#F3F6FA"))
    GREEN_D = c("#2E6A18")
    GREEN = c("#5EA82C")
    GREEN_L = c("#9BE05A")
    CARROT_D, CARROT, CARROT_L = c("#B84A12"), c("#FF8A2A"), c("#FFB45C")
    BEET_D, BEET, BEET_L = c("#5A1450"), c("#9A2A86"), c("#D46ABA")
    MUSH_D, MUSH, MUSH_L = c("#5A3A22"), c("#9A6A44"), c("#D0A47A")
    WHEAT_D, WHEAT, WHEAT_L = c("#A8701C"), c("#E0A838"), c("#FFD67A")
    cv.ellipse(7, 10, 24, 22, GREEN_D)
    cv.ellipse(8, 11, 23, 21, GREEN)
    for x, y in [(10, 12), (13, 11), (17, 13), (20, 12), (11, 17), (15, 18), (19, 17), (21, 15), (9, 15)]:
        cv.p(x, y, GREEN_L)
    for bx, by in [(9, 13), (18, 15), (13, 19)]:
        cv.ellipse(bx, by, bx + 4, by + 3, CARROT_D)
        cv.ellipse(bx, by, bx + 3, by + 2, CARROT)
        cv.p(bx + 1, by, CARROT_L)
    for x, y in [(15, 11), (8, 17), (21, 11), (16, 21)]:
        cv.rect(x, y, x + 3, y + 2, BEET_D)
        cv.rect(x, y, x + 2, y + 1, BEET)
        cv.p(x, y, BEET_L)
    for x, y in [(12, 14), (20, 19), (10, 20)]:
        cv.rect(x, y, x + 3, y + 1, MUSH_D)
        cv.rect(x, y, x + 2, y, MUSH)
        cv.p(x + 1, y, (MUSH_L))
    for x, y, length in [(14, 12, 4), (18, 18, 4), (12, 22, 3)]:
        for i in range(length):
            cv.p(x + i, y + (i % 2), WHEAT)
            cv.p(x + i, y + 1 + (i % 2), WHEAT_D)
        cv.p(x, y, WHEAT_L)
    for x, y in [(11, 11), (16, 15), (22, 17), (14, 16), (19, 22)]:
        cv.p(x, y, c("#FFF0C8"))
    return cv.img


def make_loaded_fries() -> Image.Image:
    cv = Canvas()
    CARTON_OUT = c("#6A0E14")
    CARTON_D = c("#B01E26")
    CARTON = c("#E0323A")
    CARTON_L = c("#FF6A64")
    FRY_OUT = c("#6A3E0C")
    FRY_D = c("#D9962A")
    FRY = c("#FFC94A")
    FRY_HI = c("#FFE9A0")
    for x0, y0, x1, y1 in [(8, 3, 12, 20), (12, 1, 16, 20), (16, 2, 20, 20), (20, 5, 24, 20), (10, 6, 14, 20), (18, 6, 22, 20)]:
        cv.rect(x0, y0, x1, y1, FRY_OUT)
        cv.rect(x0 + 1, y0 + 1, x1 - 1, y1 - 1, FRY_D)
        cv.vline(x0 + 1, y0 + 1, y1 - 1, FRY)
        cv.vline(x0 + 2, y0 + 2, y1 - 2, FRY_HI)
        cv.hline(x0 + 1, x1 - 1, y0 + 1, FRY)
    cv.poly([(7, 12), (25, 12), (23, 30), (9, 30)], CARTON_OUT)
    cv.poly([(8, 13), (24, 13), (22, 29), (10, 29)], CARTON_D)
    cv.poly([(9, 13), (23, 13), (22, 22), (10, 22)], CARTON)
    cv.hline(9, 23, 12, CARTON_L)
    CH_D = c("#C98613")
    CH = c("#FFD23F")
    CH_L = c("#FFEE9A")
    for x, y0, y1 in [(9, 8, 16), (10, 7, 19), (11, 8, 15), (13, 6, 17), (14, 5, 20), (15, 6, 16), (17, 7, 18), (18, 6, 21), (19, 8, 16), (21, 7, 18), (22, 9, 15)]:
        cv.vline(x, y0, y1, CH)
    for x, y in [(10, 8), (14, 6), (18, 7), (21, 8), (13, 7), (17, 8)]:
        cv.p(x, y, CH_L)
    cv.hline(9, 22, 15, CH_D)
    BACON_D = c("#7A2412")
    BACON = c("#D8562A")
    for x, y in [(11, 22), (14, 24), (18, 23), (20, 25), (12, 26), (16, 26)]:
        cv.rect(x, y, x + 1, y, BACON_D)
        cv.p(x, y, BACON)
    for x, y in [(13, 22), (17, 25), (21, 22), (10, 24), (15, 27)]:
        cv.p(x, y, c("#7CD14A"))
    return cv.img


def make_gourmet_meal() -> Image.Image:
    cv = Canvas()
    RIM_OUT = c("#6A4A12")
    RIM_D = c("#B8862A")
    RIM = c("#FFD75E")
    RIM_HI = c("#FFF3B8")
    PLATE = c("#F6F1E6")
    PLATE_SH = c("#D8D0C0")
    cv.ellipse(1, 9, 31, 30, RIM_OUT)
    cv.ellipse(2, 10, 30, 29, RIM_D)
    cv.ellipse(3, 11, 29, 28, RIM)
    cv.ellipse(4, 12, 28, 27, PLATE)
    cv.ellipse(6, 14, 26, 25, PLATE_SH)
    cv.ellipse(6, 14, 25, 24, c("#FBF8F0"))
    cv.hline(8, 16, 12, RIM_HI)
    cv.p(10, 11, RIM_HI)
    cv.p(20, 11, RIM_HI)
    ST_OUT = c("#3A1408")
    ST_D = c("#6E2A12")
    ST = c("#9A4220")
    ST_L = c("#C25E30")
    GRILL = c("#3A1408")
    cv.ellipse(7, 11, 21, 22, ST_OUT)
    cv.ellipse(8, 12, 20, 21, ST_D)
    cv.ellipse(9, 12, 20, 20, ST)
    cv.ellipse(10, 12, 17, 16, ST_L)
    for x0 in (12, 16, 20):
        for j in range(5):
            cv.p(x0 - j, 12 + j, GRILL)
            cv.p(x0 - j + 1, 12 + j, ST_D)
    CARROT_D, CARROT, CARROT_L = c("#B84A12"), c("#FF8A2A"), c("#FFB45C")
    for bx, by in [(20, 19), (23, 17), (21, 22)]:
        cv.ellipse(bx, by, bx + 3, by + 2, CARROT_D)
        cv.ellipse(bx, by, bx + 2, by + 1, CARROT)
        cv.p(bx, by, CARROT_L)
    GREEN_D, GREEN, GREEN_L = c("#2E6A18"), c("#5EA82C"), c("#9BE05A")
    for x, y in [(7, 20), (9, 22), (12, 23), (15, 24)]:
        cv.ellipse(x, y, x + 4, y + 2, GREEN_D)
        cv.ellipse(x + 1, y, x + 3, y + 1, GREEN)
        cv.p(x + 1, y, GREEN_L)
    cv.ellipse(23, 14, 26, 17, c("#8A1A2A"))
    cv.ellipse(23, 14, 25, 16, c("#E03A4A"))
    cv.p(23, 14, c("#FF8A90"))
    GOLD = c("#FFD75E")
    GOLD_HI = c("#FFF7D0")
    cv.p(27, 4, GOLD)
    cv.p(26, 5, GOLD)
    cv.p(28, 5, GOLD)
    cv.p(27, 6, GOLD)
    cv.p(27, 3, GOLD)
    cv.p(27, 7, GOLD)
    cv.p(25, 5, GOLD)
    cv.p(29, 5, GOLD)
    cv.p(27, 5, GOLD_HI)
    return cv.img


def make_pan_item() -> Image.Image:
    cv = Canvas()
    P_OUT = c("#0E0C12")
    P_DARK = c("#23202C")
    P_BASE = c("#353147")
    RIM_M = c("#514B66")
    P_LIGHT = c("#6A637F")
    P_HI = c("#9A92B8")
    WOOD = c("#6B4529")
    WOOD_L = c("#9A6A40")
    WOOD_HI = c("#C99660")
    BRASS = c("#D99A2E")
    BRASS_L = c("#FFD75E")
    thick_line(cv, 24, 9, 30, 3, 3, P_OUT)
    thick_line(cv, 24, 9, 30, 3, 1, WOOD_L)
    cv.p(27, 6, WOOD_HI)
    cv.ellipse(2, 7, 26, 30, P_OUT)
    cv.ellipse(3, 8, 25, 29, RIM_M)
    cv.ellipse(4, 9, 24, 28, P_LIGHT)
    cv.ellipse(5, 10, 23, 27, P_BASE)
    cv.ellipse(6, 11, 22, 26, P_DARK)
    cv.ellipse(8, 12, 20, 22, c("#1B1824"))
    cv.ellipse(6, 10, 13, 15, P_HI)
    cv.ellipse(7, 11, 12, 14, P_LIGHT)
    cv.p(6, 12, c("#FFFFFF"))
    cv.p(7, 10, c("#FFFFFF"))
    cv.p(23, 9, BRASS)
    cv.p(24, 8, BRASS_L)
    cv.p(24, 9, BRASS)
    return cv.img


# ---------------------------------------------------------------------------
# Oven cooking: cookware textures, 3D models, item definitions, mock-up
# ---------------------------------------------------------------------------

COOKED_DISH_LABELS = [
    ("fried_egg", "Fried Egg", "4s"),
    ("bacon", "Bacon", "5s"),
    ("cheesy_omelette", "Cheesy Omelette", "6s"),
    ("breakfast_plate", "Breakfast Plate", "6s"),
    ("pancakes", "Pancakes", "6s"),
    ("chorus_crepe", "Chorus Crepe", "5s"),
    ("donut", "Donut", "7s"),
    ("fish_and_chips", "Fish and Chips", "8s"),
    ("seared_salmon", "Seared Salmon", "7s"),
    ("steak_dinner", "Steak Dinner", "9s"),
    ("nuggets", "Chicken Nuggets", "6s"),
    ("veggie_stir_fry", "Veggie Stir-Fry", "7s"),
    ("loaded_fries", "Loaded Fries", "8s"),
    ("gourmet_meal", "Gourmet Meal", "12s"),
]


def make_cookware_textures() -> tuple[dict[str, Image.Image], dict[str, Image.Image]]:
    """Builds the 16x16 face textures for the Oven and Frying Pan models."""
    IRON_D = c("#17141C")
    IRON = c("#262230")
    IRON_M = c("#312C3E")
    IRON_L = c("#454056")
    IRON_HI = c("#5E5878")
    BRASS_D = c("#9A6A1C")
    BRASS = c("#D99A2E")
    BRASS_L = c("#FFD75E")
    GLOW_D = c("#7A1A08")
    GLOW = c("#E8521A")
    GLOW_L = c("#FFB43A")
    EMBER = c("#FFE66D")

    # ---- Oven faces ----
    front = Canvas(16, 16)
    front.rect(0, 0, 15, 15, IRON)
    front.hline(0, 15, 0, IRON_L)
    front.hline(0, 15, 15, IRON_D)
    front.vline(0, 0, 15, IRON_M)
    front.vline(15, 0, 15, IRON_D)
    front.rect(1, 1, 14, 3, IRON_D)
    for kx in (2, 7, 12):
        front.rect(kx, 1, kx + 1, 3, BRASS_D)
        front.rect(kx, 1, kx + 1, 2, BRASS)
        front.p(kx, 1, BRASS_L)
    front.hline(1, 14, 4, IRON_L)
    front.rect(3, 6, 12, 12, IRON_D)
    front.rect(4, 7, 11, 11, IRON_L)
    front.rect(5, 8, 10, 11, GLOW_D)
    front.rect(5, 9, 10, 11, GLOW)
    front.rect(6, 10, 9, 11, GLOW_L)
    front.p(6, 10, EMBER)
    front.p(9, 11, EMBER)
    front.p(8, 9, GLOW_L)
    front.rect(4, 4, 11, 5, BRASS_D)
    front.hline(4, 11, 4, BRASS_L)
    front.hline(5, 10, 5, BRASS)
    front.hline(1, 14, 14, IRON_D)
    front.hline(2, 13, 13, IRON_M)

    side = Canvas(16, 16)
    side.rect(0, 0, 15, 15, IRON)
    side.hline(0, 15, 0, IRON_L)
    side.hline(0, 15, 15, IRON_D)
    side.vline(0, 0, 15, IRON_M)
    side.vline(15, 0, 15, IRON_D)
    side.rect(1, 1, 14, 14, IRON)
    side.hline(2, 13, 2, IRON_M)
    for y in (5, 7, 9):
        side.hline(4, 11, y, IRON_D)
        side.hline(4, 11, y + 1, IRON_L)
    side.hline(1, 14, 14, IRON_D)
    side.hline(1, 14, 13, IRON_M)
    for x, y in [(2, 2), (12, 2), (2, 12), (12, 12), (2, 5), (12, 5)]:
        side.rect(x, y, x + 1, y + 1, IRON_L)
        side.p(x, y, IRON_HI)

    top = Canvas(16, 16)
    top.rect(0, 0, 15, 15, IRON_D)
    top.rect(1, 1, 14, 14, IRON_M)
    top.rect(2, 2, 13, 13, IRON)
    top.ellipse(3, 3, 12, 12, IRON_D)
    top.ellipse(4, 4, 11, 11, IRON_L)
    top.ellipse(5, 5, 10, 10, IRON)
    top.ellipse(6, 6, 9, 9, IRON_D)
    top.ellipse(7, 7, 8, 8, GLOW)
    for x, y in [(4, 7), (11, 8), (7, 4), (8, 11)]:
        top.p(x, y, GLOW_D)
    top.p(5, 6, IRON_HI)
    top.p(6, 5, IRON_HI)
    for x, y in [(1, 1), (13, 1), (1, 13), (13, 13)]:
        top.rect(x, y, x + 1, y + 1, BRASS_D)
        top.p(x, y, BRASS_L)

    bottom = Canvas(16, 16)
    bottom.rect(0, 0, 15, 15, IRON_D)
    bottom.rect(1, 1, 14, 14, c("#121018"))
    bottom.hline(1, 14, 1, IRON)
    bottom.vline(1, 1, 14, IRON)
    bottom.hline(1, 14, 14, c("#0C0A12"))
    bottom.vline(14, 1, 14, c("#0C0A12"))
    for x, y in [(2, 2), (12, 2), (2, 12), (12, 12)]:
        bottom.rect(x, y, x + 1, y + 1, c("#1E1A26"))

    rim = Canvas(16, 16)
    rim.rect(0, 0, 15, 15, IRON_M)
    for y in (0, 1):
        rim.hline(0, 15, y, IRON_HI)
    for y in (2, 3, 4):
        rim.hline(0, 15, y, IRON_L)
    for y in (5, 6, 7, 8):
        rim.hline(0, 15, y, IRON_M)
    for y in (12, 13, 14):
        rim.hline(0, 15, y, IRON_D)
    rim.hline(0, 15, 15, c("#0F0D14"))
    for x in range(0, 16, 4):
        rim.p(x, 3, IRON_HI)

    # ---- Pan faces ----
    P_DARK = c("#1B1824")
    P_BASE = c("#2C2838")
    P_MID = c("#3A3548")
    P_LIGHT = c("#514B66")
    P_HI = c("#6A637F")
    RIM_M = c("#514B66")
    RIM_L = c("#6A637F")
    RIM_HI = c("#9A92B8")

    pan_floor = Canvas(16, 16)
    pan_floor.rect(0, 0, 15, 15, P_BASE)
    for x, y in [(2, 3), (4, 8), (7, 2), (10, 5), (12, 10), (5, 12), (9, 13), (13, 3), (3, 6), (11, 14)]:
        pan_floor.p(x, y, P_MID)
    for x, y in [(8, 4), (3, 10), (12, 7), (6, 14)]:
        pan_floor.p(x, y, P_LIGHT)
    pan_floor.hline(0, 15, 0, P_DARK)
    pan_floor.vline(0, 0, 15, P_DARK)
    pan_floor.hline(0, 15, 15, P_DARK)
    pan_floor.vline(15, 0, 15, P_DARK)

    pan_wall = Canvas(16, 16)
    pan_wall.rect(0, 0, 15, 15, P_MID)
    pan_wall.hline(0, 15, 0, P_HI)
    pan_wall.hline(0, 15, 1, P_LIGHT)
    for y in (2, 3, 4, 5, 6, 7, 8, 9, 10, 11):
        pan_wall.hline(0, 15, y, P_MID)
    for y in (12, 13):
        pan_wall.hline(0, 15, y, P_BASE)
    for y in (14, 15):
        pan_wall.hline(0, 15, y, P_DARK)

    pan_rim = Canvas(16, 16)
    pan_rim.rect(0, 0, 15, 15, RIM_M)
    pan_rim.hline(0, 15, 0, RIM_L)
    pan_rim.hline(0, 15, 15, P_BASE)
    for x, y in [(3, 4), (9, 7), (13, 3), (5, 11), (11, 12), (1, 8)]:
        pan_rim.p(x, y, RIM_L)
    pan_rim.p(7, 5, RIM_HI)

    WOOD_D = c("#3A2316")
    WOOD = c("#6B4529")
    WOOD_L = c("#9A6A40")
    WOOD_HI = c("#C99660")
    pan_handle = Canvas(16, 16)
    pan_handle.rect(0, 0, 15, 15, WOOD)
    pan_handle.hline(0, 15, 0, WOOD_HI)
    pan_handle.hline(0, 15, 1, WOOD_L)
    pan_handle.hline(0, 15, 2, WOOD_L)
    pan_handle.hline(0, 15, 3, WOOD)
    for y in (11, 12, 13, 14):
        pan_handle.hline(0, 15, y, WOOD_D)
    pan_handle.hline(0, 15, 15, c("#1A0E08"))
    pan_handle.rect(3, 0, 4, 15, BRASS_D)
    pan_handle.vline(3, 0, 15, BRASS)
    pan_handle.p(3, 1, BRASS_L)
    pan_handle.rect(9, 6, 10, 8, BRASS_D)
    pan_handle.p(9, 6, BRASS_L)
    pan_handle.p(9, 7, BRASS)

    oven = {"front": front.img, "side": side.img, "top": top.img, "bottom": bottom.img, "rim": rim.img}
    pan = {"floor": pan_floor.img, "wall": pan_wall.img, "rim": pan_rim.img, "handle": pan_handle.img}
    return oven, pan


def _full_face(texture: str) -> dict:
    """A model face that stretches its 16x16 texture over the whole face."""
    return {"texture": texture, "uv": [0, 0, 16, 16]}


def _all_faces(texture: str) -> dict:
    return {name: _full_face(texture) for name in ("north", "south", "east", "west", "up", "down")}


def build_oven_model() -> dict:
    """3D model of the Oven: four legs, a cast-iron body and an overhanging cooktop slab.

    Model front is north. 0..16 px maps to one block, so the cooktop surface
    sits at y = 14 px = 0.875 blocks above the oven base.
    """

    def box(x0: float, y0: float, z0: float, x1: float, y1: float, z1: float, faces: dict) -> dict:
        return {"from": [x0, y0, z0], "to": [x1, y1, z1], "faces": faces}

    leg = _all_faces("#side")
    elements = [
        # Legs sink 0.2 px into the body so that no faces share a plane.
        box(1.5, 0, 1.5, 3.5, 1.2, 3.5, leg),
        box(12.5, 0, 1.5, 14.5, 1.2, 3.5, leg),
        box(1.5, 0, 12.5, 3.5, 1.2, 14.5, leg),
        box(12.5, 0, 12.5, 14.5, 1.2, 14.5, leg),
        # Body: north is the oven front. The top rises 0.05 px into the slab.
        box(1, 1, 1, 15, 12.05, 15, {
            "north": _full_face("#front"),
            "south": _full_face("#side"),
            "east": _full_face("#side"),
            "west": _full_face("#side"),
            "up": _full_face("#top"),
            "down": _full_face("#bottom"),
        }),
        # Overhanging cooktop slab: 0.5..15.5 px wide, 12..14 px high.
        box(0.5, 12, 0.5, 15.5, 14, 15.5, {
            "north": _full_face("#rim"),
            "south": _full_face("#rim"),
            "east": _full_face("#rim"),
            "west": _full_face("#rim"),
            "up": _full_face("#top"),
            "down": _full_face("#bottom"),
        }),
    ]
    return {
        "parent": "minecraft:block/block",
        "textures": {
            "particle": "foodpack:block/cook/oven_side",
            "front": "foodpack:block/cook/oven_front",
            "side": "foodpack:block/cook/oven_side",
            "top": "foodpack:block/cook/oven_top",
            "bottom": "foodpack:block/cook/oven_bottom",
            "rim": "foodpack:block/cook/oven_rim",
        },
        "elements": elements,
    }


def build_pan_model() -> dict:
    """3D model of the Frying Pan: an octagonal skillet with a wooden handle.

    The pan is 14 px across with walls 2 px tall. The four diagonal corner
    walls are separate boxes rotated 45 degrees around the model centre.
    The handle points to +X (east). The pan floor bottom is at y = 0 so the
    pan rests on the cooktop at y = 14 px in the resource-pack model.
    """

    def box(x0: float, y0: float, z0: float, x1: float, y1: float, z1: float, faces: dict, rotation: dict | None = None) -> dict:
        element = {"from": [x0, y0, z0], "to": [x1, y1, z1], "faces": faces}
        if rotation is not None:
            element["rotation"] = rotation
        return element

    def corner(angle: int) -> dict:
        return {"origin": [8, 8, 8], "axis": "y", "angle": angle, "rescale": False}

    floor = _all_faces("#floor")
    wall = _all_faces("#wall")
    rim = _all_faces("#rim")
    handle = _all_faces("#handle")
    elements = [
        # Octagonal floor, 1 px thick.
        box(1, 0, 4, 15, 1, 12, floor),
        box(4, 0, 1, 12, 1, 4, floor),
        box(4, 0, 12, 12, 1, 15, floor),
        box(2.6, 0, 2.6, 4, 1, 4, floor),
        box(12, 0,2.6, 13.4, 1, 4, floor),
        box(2.6, 0, 12, 4, 1, 13.4, floor),
        box(12, 0, 12, 13.4, 1, 13.4, floor),
        # Straight walls, 1 px thick and 2 px tall (the corner walls rise to 2.05 px).
        box(4, 1, 1, 12, 3, 2, wall),
        box(4, 1, 14, 12, 3, 15, wall),
        box(1, 1, 4, 2, 3, 12, wall),
        box(14, 1, 4, 15, 3, 12, wall),
        # Diagonal corner walls: the north boxes rotate to north-west (+45) and
        # north-east (-45); the south boxes rotate to south-east (+45) and south-west (-45).
        box(5.6, 1, 0.222, 10.4, 3.05, 1.222, wall, corner(45)),
        box(5.6, 1, 0.222, 10.4, 3.05, 1.222, wall, corner(-45)),
        box(5.6, 1, 14.778, 10.4, 3.05, 15.778, wall, corner(45)),
        box(5.6, 1, 14.778, 10.4, 3.05, 15.778, wall, corner(-45)),
        # Handle: neck, wooden grip and end cap.
        box(14, 2, 7.4, 16.5, 3.2, 8.6, rim),
        box(16.5, 1.8, 6.9, 24, 3.4, 9.1, handle),
        box(24, 2.2, 7.3, 24.6, 3.0, 8.7, rim),
    ]
    return {
        "parent": "minecraft:block/block",
        "textures": {
            "particle": "foodpack:block/cook/pan_wall",
            "floor": "foodpack:block/cook/pan_floor",
            "wall": "foodpack:block/cook/pan_wall",
            "rim": "foodpack:block/cook/pan_rim",
            "handle": "foodpack:block/cook/pan_handle",
        },
        "elements": elements,
    }


def write_food_item_assets() -> None:
    """Saves the item models of all 19 foods and the cookie item definition that selects them."""
    root = PACK / "assets" / "foodpack"
    models_dir = root / "models" / "item"
    models_dir.mkdir(parents=True, exist_ok=True)
    for food_id in FOOD_IDS:
        model = {"parent": "minecraft:item/generated", "textures": {"layer0": f"foodpack:item/{food_id}"}}
        (models_dir / f"{food_id}.json").write_text(json.dumps(model, indent=2) + "\n", encoding="utf-8")
    cookie_dir = PACK / "assets" / "minecraft" / "items"
    cookie_dir.mkdir(parents=True, exist_ok=True)
    cookie = {
        "model": {
            "type": "minecraft:select",
            "property": "minecraft:custom_model_data",
            "index": 0,
            "cases": [
                {"when": food_id, "model": {"type": "minecraft:model", "model": f"foodpack:item/{food_id}"}}
                for food_id in FOOD_IDS
            ],
            "fallback": {"type": "minecraft:model", "model": "minecraft:item/cookie"},
        }
    }
    (cookie_dir / "cookie.json").write_text(json.dumps(cookie, indent=2) + "\n", encoding="utf-8")


def make_sonion_cookware() -> tuple[dict[str, Image.Image], dict[str, Image.Image]]:
    """Loads the SonionCooking Oven and Frying Pan 16x16 face textures."""
    oven = {name: sonion_texture(f"oven_{name}") for name in ("front", "side", "top", "knob", "metal")}
    pan = {name: sonion_texture(f"pan_{name}") for name in ("metal", "inside", "handle")}
    return oven, pan


def _rewrite_sonion_textures(value):
    """Moves texture ids in a SonionCooking model into the foodpack block namespace."""
    if isinstance(value, str):
        return value.replace("sonioncooking:item/", "foodpack:block/cook/")
    if isinstance(value, list):
        return [_rewrite_sonion_textures(item) for item in value]
    if isinstance(value, dict):
        return {key: _rewrite_sonion_textures(item) for key, item in value.items()}
    return value


def write_cookware_assets(oven_textures: dict[str, Image.Image], pan_textures: dict[str, Image.Image]) -> None:
    """Saves the SonionCooking Oven and Pan textures, 3D models and item definitions."""
    root = PACK / "assets" / "foodpack"
    tex_dir = root / "textures" / "block" / "cook"
    block_models_dir = root / "models" / "block" / "cook"
    for directory in (tex_dir, block_models_dir):
        directory.mkdir(parents=True, exist_ok=True)
    for name, img in oven_textures.items():
        img.save(tex_dir / f"oven_{name}.png")
    for name, img in pan_textures.items():
        img.save(tex_dir / f"pan_{name}.png")
    for name in ("oven", "pan"):
        model = json.loads((SONION_MODEL_DIR / f"{name}.json").read_text(encoding="utf-8"))
        (block_models_dir / f"{name}.json").write_text(
            json.dumps(_rewrite_sonion_textures(model), indent=2) + "\n",
            encoding="utf-8",
        )
    # Item model ids used by the item_model component of the cookware items and displays.
    definitions = {
        "cook/oven": "foodpack:block/cook/oven",
        "cook/pan": "foodpack:block/cook/pan",
    }
    for rel, model in definitions.items():
        path = root / "items" / f"{rel}.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"model": {"type": "minecraft:model", "model": model}}, indent=2) + "\n", encoding="utf-8")


def oven_item_icon(oven_tex: dict[str, Image.Image], size: int = 32) -> Image.Image:
    """Small isometric Oven icon for the README mock-ups."""
    icon = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    s = int(size * 0.5)
    x = int(size * 0.125)
    y = int(size * 0.86)
    dx, dy = 0.5 * s, -0.42 * s
    front = oven_tex["front"].resize((s, s), Image.Resampling.NEAREST)
    top = oven_tex["top"].resize((s, s), Image.Resampling.NEAREST)
    side = oven_tex["side"].resize((s, s), Image.Resampling.NEAREST)
    draw_texture_quad(icon, front, (x, y - s), (x + s, y - s), (x, y))
    draw_texture_quad(icon, top, (x + dx, y - s + dy), (x + s + dx, y - s + dy), (x, y - s))
    draw_texture_quad(icon, side, (x + s, y - s), (x + s + dx, y - s + dy), (x + s, y), 0.72)
    return icon


def make_pan_top_view() -> Image.Image:
    """Top-down view of the SonionCooking pan, used only in the README mock-ups."""
    size = 32
    view = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    px = view.load()
    metal = sonion_texture("pan_metal")
    inside = sonion_texture("pan_inside")
    handle = sonion_texture("pan_handle")

    def sample(tex: Image.Image, x: int, y: int, scale: float = 1.0) -> Color:
        tx = max(0, min(15, int(x * 16 / size)))
        ty = max(0, min(15, int(y * 16 / size)))
        r, g, b, _a = tex.getpixel((tx, ty))
        return (min(255, int(r * scale)), min(255, int(g * scale)), min(255, int(b * scale)), 255)

    # Circular pan body: dark outline, dark metal rim, lighter wall and inner floor.
    for y in range(size):
        for x in range(size):
            d = ((x - 14.0) / 14.0) ** 2 + ((y - 16.0) / 13.5) ** 2
            if d > 1.0:
                continue
            if d > 0.83:
                px[x, y] = sample(metal, x, y, 0.5)
            elif d > 0.58:
                px[x, y] = sample(metal, x, y, 1.0)
            elif d > 0.40:
                px[x, y] = sample(inside, x, y, 1.0)
            else:
                px[x, y] = sample(inside, x, y, 1.12)

    # Wooden handle pointing east, drawn over the pan rim so it stays visible.
    hx0, hy0, hx1, hy1 = 22, 12, 31, 21
    for y in range(hy0, hy1 + 1):
        for x in range(hx0, hx1 + 1):
            if y in (hy0, hy1) or x == hx1:
                px[x, y] = c("#2A1A0E")
            elif x < 25:
                px[x, y] = (58, 58, 68, 255) if y in (hy0 + 1, hy1 - 1) else (90, 90, 102, 255)
            else:
                r, g, b, _a = handle.getpixel((max(0, min(15, x - 21)), max(0, min(15, y - 12))))
                px[x, y] = (r, g, b, 255)
    return view


def draw_texture_quad(dest: Image.Image, tex: Image.Image, p0, p1, p3, shade: float = 1.0) -> None:
    """Draws tex on dest over the parallelogram p0, p0+u (p1), p0+v (p3)."""
    src = tex.convert("RGBA")
    tw, th = src.size
    px = src.load()
    dpx = dest.load()
    ux, uy = p1[0] - p0[0], p1[1] - p0[1]
    vx, vy = p3[0] - p0[0], p3[1] - p0[1]
    det = ux * vy - uy * vx
    if abs(det) < 1.0e-9:
        return
    corners = [(p0[0], p0[1]), (p1[0], p1[1]), (p3[0], p3[1]), (p1[0] + vx, p1[1] + vy)]
    x0 = max(0, int(min(pt[0] for pt in corners)) - 1)
    x1 = min(dest.size[0] - 1, int(max(pt[0] for pt in corners)) + 1)
    y0 = max(0, int(min(pt[1] for pt in corners)) - 1)
    y1 = min(dest.size[1] - 1, int(max(pt[1] for pt in corners)) + 1)
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            dx, dy = x - p0[0], y - p0[1]
            a = (dx * vy - dy * vx) / det
            b = (ux * dy - uy * dx) / det
            if 0.0 <= a < 1.0 and 0.0 <= b < 1.0:
                tx = min(tw - 1, int(a * tw))
                ty = min(th - 1, int(b * th))
                r, g, bl, al = px[tx, ty]
                if al == 0:
                    continue
                r = min(255, int(r * shade))
                g = min(255, int(g * shade))
                bl = min(255, int(bl * shade))
                old = dpx[x, y]
                if al < 255:
                    fa = al / 255.0
                    r = int(r * fa + old[0] * (1.0 - fa))
                    g = int(g * fa + old[1] * (1.0 - fa))
                    bl = int(bl * fa + old[2] * (1.0 - fa))
                dpx[x, y] = (r, g, bl, 255)


def make_cooking_preview(dishes: dict[str, Image.Image], pan_item: Image.Image, oven_tex: dict[str, Image.Image]) -> Image.Image:
    """README mock-up: the placed oven with the pan on top, and the 14 oven dishes."""
    width, height = 1000, 700
    img = Image.new("RGBA", (width, height), c("#10201F"))
    d = ImageDraw.Draw(img)
    for y in range(0, height, 16):
        for x in range(0, width, 16):
            if ((x // 16) + (y // 16)) % 2 == 0:
                d.rectangle((x, y, x + 15, y + 15), fill=c("#132524"))
    title_font = ImageFont.truetype(str(ROOT / "tools" / "fonts" / "PressStart2P-Regular.ttf"), 19)
    label_font = ImageFont.truetype(str(ROOT / "tools" / "fonts" / "VT323-Regular.ttf"), 28)
    text_font = ImageFont.truetype(str(ROOT / "tools" / "fonts" / "VT323-Regular.ttf"), 19)
    d.rounded_rectangle((16, 14, width - 17, height - 15), radius=14, fill=c("#152A2B"), outline=c("#E3A53A"), width=3)
    d.rounded_rectangle((22, 20, width - 23, height - 21), radius=10, outline=c("#8C5B22"), width=1)
    title = "CUSTOM COOKING: OVEN + FRYING PAN"
    tb = d.textbbox((0, 0), title, font=title_font)
    d.text(((width - (tb[2] - tb[0])) // 2, 32), title, font=title_font, fill=c("#FFD66B"))
    sub = "Place the Oven, put the Frying Pan on top, right-click it. 14 dishes in the Recipe Book."
    sb = d.textbbox((0, 0), sub, font=text_font)
    d.text(((width - (sb[2] - sb[0])) // 2, 60), sub, font=text_font, fill=c("#B9D6CF"))

    # ---- left panel: the placed oven with the pan on its cooktop ----
    d.rounded_rectangle((34, 92, 446, 676), radius=12, fill=c("#122425"), outline=c("#3C6A62"), width=2)
    scene = Image.new("RGBA", (412, 470), (0, 0, 0, 0))
    S = 150
    ox, oy = 72, 392
    depth_x, depth_y = 0.55 * S, -0.45 * S
    a = (ox, oy - S)
    b = (ox + S, oy - S)
    cp = (b[0] + depth_x, b[1] + depth_y)
    dp = (a[0] + depth_x, a[1] + depth_y)
    draw_texture_quad(scene, oven_tex["front"].resize((S, S), Image.Resampling.NEAREST), a, b, (ox, oy))
    draw_texture_quad(scene, oven_tex["top"].resize((S, S), Image.Resampling.NEAREST), dp, cp, a)
    draw_texture_quad(scene, oven_tex["side"].resize((S, S), Image.Resampling.NEAREST), b, cp, (b[0], b[1] + S), 0.72)

    def mix(p, q, t):
        return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)

    back_l = mix(dp, a, 0.06)
    back_r = mix(cp, b, 0.06)
    front_l = mix(dp, a, 0.94)
    front_r = mix(cp, b, 0.94)
    p0 = mix(back_l, back_r, 0.07)
    p1 = mix(back_l, back_r, 0.93)
    p3 = mix(front_l, front_r, 0.07)
    draw_texture_quad(scene, make_pan_top_view().resize((160, 160), Image.Resampling.NEAREST), p0, p1, p3)
    img.alpha_composite(scene, (34, 96))
    d.text((52, 570), "Placed oven with pan on top (hitbox 0.9 x 1.0)", font=text_font, fill=c("#B9D6CF"))
    d.text((52, 594), "Models: SonionCooking oven and pan.", font=text_font, fill=c("#8FB3AC"))
    icon = Image.new("RGBA", (380, 64), (0, 0, 0, 0))
    S2 = 40
    ox2, oy2 = 10, 54
    dx2, dy2 = 0.55 * S2, -0.45 * S2
    a2 = (ox2, oy2 - S2)
    b2 = (ox2 + S2, oy2 - S2)
    c2 = (b2[0] + dx2, b2[1] + dy2)
    d2 = (a2[0] + dx2, a2[1] + dy2)
    draw_texture_quad(icon, oven_tex["front"].resize((S2, S2), Image.Resampling.NEAREST), a2, b2, (ox2, oy2))
    draw_texture_quad(icon, oven_tex["top"].resize((S2, S2), Image.Resampling.NEAREST), d2, c2, a2)
    draw_texture_quad(icon, oven_tex["side"].resize((S2, S2), Image.Resampling.NEAREST), b2, c2, (b2[0], b2[1] + S2), 0.72)
    icon.alpha_composite(pan_item.resize((56, 56), Image.Resampling.NEAREST), (166, 6))
    idraw = ImageDraw.Draw(icon)
    idraw.text((86, 30), "Oven item", font=text_font, fill=c("#FFD66B"))
    idraw.text((228, 30), "Frying Pan item", font=text_font, fill=c("#FFD66B"))
    img.alpha_composite(icon, (48, 612))

    # ---- right panel: the 14 oven dishes ----
    d.rounded_rectangle((458, 92, 966, 676), radius=12, fill=c("#122425"), outline=c("#3C6A62"), width=2)
    rp = ImageDraw.Draw(img)
    rp.text((476, 98), "14 SONION OVEN DISHES", font=label_font, fill=c("#FFD66B"))
    for i, (dish_id, _name, _seconds) in enumerate(COOKED_DISH_LABELS):
        col = i % 7
        row = i // 7
        sprite = dishes[dish_id].resize((58, 58), Image.Resampling.NEAREST)
        img.alpha_composite(sprite, (472 + col * 70, 134 + row * 68))
    for i, (_dish_id, name, seconds) in enumerate(COOKED_DISH_LABELS):
        col = i // 7
        row = i % 7
        rp.text((476 + col * 244, 276 + row * 25), f"{name} - {seconds}", font=text_font, fill=c("#EAF4F1"))
    rp.rounded_rectangle((470, 458, 954, 662), radius=10, fill=c("#172E2E"), outline=c("#3C6A62"), width=2)
    rp.text((486, 464), "HOW IT WORKS", font=text_font, fill=c("#FFD66B"))
    info = [
        "1. Craft the Oven and the Frying Pan (see README recipes).",
        "2. Place the Oven, then right-click it with the Pan.",
        "3. Right-click the Oven to open the menu; add up to 4 items.",
        "4. Press Cook, or click a dish in the Recipe Book to load it",
        "    (ingredients come from your inventory).",
        "5. When the timer ends, click the result slot.",
    ]
    for i, line in enumerate(info):
        rp.text((486, 492 + i * 26), line, font=text_font, fill=c("#C9E0DA"))
    return img


# ---------------------------------------------------------------------------
# Sonion MC UI: TAB sidebar font glyphs + hotbar HUD textures
# ---------------------------------------------------------------------------
SONION_NS = PACK / "assets" / "sonion"
SONION_FONT_TEX = SONION_NS / "textures" / "font"
SONION_FONT_DIR = SONION_NS / "font"
HUD_SPRITE_DIR = PACK / "assets" / "minecraft" / "textures" / "gui" / "sprites" / "hud"

UI_INK = c("#0D0618")
UI_PANEL = c("#160B2B")
UI_PURPLE = c("#B44CFF")
UI_PINK = c("#FF6EC7")
UI_GOLD = c("#FFD75E")
UI_GOLD_D = c("#D69420")
UI_CYAN = c("#6FE7FF")
UI_GREEN = c("#7CFFB2")
UI_WHITE = c("#F4EEFF")
UI_LAV = c("#C9B8FF")
UI_MUTED = c("#9D8EC7")


def ui_rgba(hex_code: str, alpha: int = 255) -> Color:
    col = c(hex_code)
    return (col[0], col[1], col[2], alpha)


def ui_alpha(col: Color, alpha: int) -> Color:
    return (col[0], col[1], col[2], alpha)


def ui_mix(a: Color, b: Color, t: float) -> Color:
    t = max(0.0, min(1.0, t))
    return (
        round(a[0] + (b[0] - a[0]) * t),
        round(a[1] + (b[1] - a[1]) * t),
        round(a[2] + (b[2] - a[2]) * t),
        round(a[3] + (b[3] - a[3]) * t),
    )


def _corner_in(x: int, y: int, x0: int, y0: int, x1: int, y1: int, cut: int) -> bool:
    """True when (x, y) is inside the rect, with a diagonal cut of `cut` pixels."""
    if not (x0 <= x <= x1 and y0 <= y <= y1):
        return False
    dx = min(x - x0, x1 - x)
    dy = min(y - y0, y1 - y)
    return dx + dy >= cut


# --- Sonion logo + divider -------------------------------------------------
LOGO_W, LOGO_H = 128, 28
DIVIDER_W, DIVIDER_H = 128, 7
# Decorated sidebar panel drawn behind the text by the title glyph U+E01C
# (26.2 geometry, 15 sidebar lines): 133 px wide (text width 129 + 4 px panel
# padding) and 145 px tall (14 rows of content + one empty padding line).
SIDEBAR_BG_W, SIDEBAR_BG_H = 133, 145
SIDEBAR_BG_ASCENT = 8
SIDEBAR_SPACE_LEFT, SIDEBAR_SPACE_BACK, SIDEBAR_VALUE_PAD = -2.0, -132.0, 4.0
LOGO_LETTERS = {
    "S": ["01110", "10001", "10000", "01110", "00001", "10001", "01110"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "N": ["10001", "11001", "10101", "10101", "10011", "10001", "10001"],
    "I": ["111", "010", "010", "010", "010", "010", "111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
}


def _logo_word_layout() -> list[tuple[str, int, int]]:
    letters: list[tuple[str, int, int]] = []
    x = 0
    for ch in "SONION":
        w = len(LOGO_LETTERS[ch][0])
        letters.append((ch, x, w))
        x += w + 1
    x += 3  # 4 columns in total = 8 px gap between the two words
    for ch in "MC":
        w = len(LOGO_LETTERS[ch][0])
        letters.append((ch, x, w))
        x += w + 1
    return letters


def make_sonion_logo() -> Image.Image:
    cv = Canvas(LOGO_W, LOGO_H)
    # plate: ink outline, gradient rim, dark inset
    for y in range(4, 28):
        for x in range(LOGO_W):
            if _corner_in(x, y, 0, 4, LOGO_W - 1, 27, 4):
                cv.p(x, y, UI_INK)
    for y in range(5, 27):
        for x in range(1, LOGO_W - 1):
            if _corner_in(x, y, 1, 5, LOGO_W - 2, 26, 3):
                base = ui_mix(UI_PURPLE, UI_PINK, x / (LOGO_W - 1))
                if y == 5:
                    base = ui_mix(base, UI_WHITE, 0.45)
                elif y == 26:
                    base = ui_mix(base, UI_INK, 0.35)
                cv.p(x, y, base)
    for y in range(6, 26):
        for x in range(2, LOGO_W - 2):
            if _corner_in(x, y, 2, 6, LOGO_W - 3, 25, 2):
                base = ui_mix(UI_PANEL, ui_rgba("#21123F"), 0.5 if y < 12 else 0.0)
                if y == 6:
                    base = ui_mix(base, UI_PURPLE, 0.28)
                elif y >= 23:
                    base = ui_mix(base, UI_INK, 0.35)
                cv.p(x, y, ui_alpha(base, 248))
    # wordmark
    layout = _logo_word_layout()
    total_cols = max(col + w for _, col, w in layout)
    word_w = (total_cols + 1) * 2
    x_start = (LOGO_W - word_w) // 2
    wy = 9
    mask: set[tuple[int, int]] = set()
    for ch, col0, _w in layout:
        rows = LOGO_LETTERS[ch]
        for ry, row in enumerate(rows):
            for rx, bit in enumerate(row):
                if bit == "1":
                    for sy in range(2):
                        for sx in range(2):
                            mask.add((x_start + col0 * 2 + rx * 2 + sx, wy + ry * 2 + sy))
    for x, y in mask:
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if (dx or dy) and (x + dx, y + dy) not in mask:
                    cv.p(x + dx, y + dy, UI_INK)
    for x, y in mask:
        base = ui_mix(UI_PURPLE, UI_PINK, (x - x_start) / word_w)
        row = (y - wy) // 2
        if row == 0:
            base = ui_mix(base, UI_WHITE, 0.58)
        elif row == 1:
            base = ui_mix(base, UI_WHITE, 0.32)
        elif row == 2:
            base = ui_mix(base, UI_WHITE, 0.12)
        elif row >= 5:
            base = ui_mix(base, c("#7A2BC7"), 0.18 * (row - 4))
        cv.p(x, y, base)

    # side sparkles
    star = ["..g..", ".gWg.", "gWWWg", ".gWg.", "..g.."]
    star_pal = {"g": UI_GOLD, "W": UI_WHITE}
    for cx in (7, 119):
        for ry, row in enumerate(star):
            for rx, ch in enumerate(row):
                if ch in star_pal:
                    cv.p(cx - 2 + rx, 15 - 2 + ry, star_pal[ch])
    for px, py, col in ((11, 11, UI_CYAN), (116, 20, UI_CYAN), (11, 21, UI_PINK), (116, 10, UI_PINK)):
        cv.p(px, py, col)

    # crown on top of the plate
    crown_fill: dict[tuple[int, int], Color] = {}
    for sx in (1, 4, 7):
        crown_fill[(sx, 1)] = UI_CYAN if sx == 4 else UI_WHITE
    for x in (1, 2, 4, 6, 7):
        crown_fill[(x, 2)] = UI_GOLD
    for y in (3, 4):
        for x in range(1, 8):
            crown_fill[(x, y)] = UI_GOLD
    for y in (5, 6):
        for x in range(1, 8):
            crown_fill[(x, y)] = ui_mix(UI_GOLD, UI_GOLD_D, 0.45 if y == 5 else 0.8)
    crown_mask = set(crown_fill)
    origin_x, origin_y = 64 - 4, 0
    for x, y in crown_mask:
        for nxx, nyy in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if 0 <= nxx <= 8 and 0 <= nyy <= 8 and (nxx, nyy) not in crown_mask:
                cv.p(origin_x + nxx, origin_y + nyy, UI_INK)
    for (x, y), col in crown_fill.items():
        cv.p(origin_x + x, origin_y + y, col)
    # crown gems
    cv.p(origin_x + 2, origin_y + 4, UI_CYAN)
    cv.p(origin_x + 4, origin_y + 4, UI_PINK)
    cv.p(origin_x + 6, origin_y + 4, UI_CYAN)
    cv.p(origin_x + 1, origin_y + 7, UI_INK)
    cv.p(origin_x + 2, origin_y + 7, UI_INK)
    cv.p(origin_x + 3, origin_y + 7, UI_INK)
    cv.p(origin_x + 4, origin_y + 7, UI_INK)
    cv.p(origin_x + 5, origin_y + 7, UI_INK)
    cv.p(origin_x + 6, origin_y + 7, UI_INK)
    cv.p(origin_x + 7, origin_y + 7, UI_INK)
    return cv.img


def make_sonion_divider() -> Image.Image:
    cv = Canvas(DIVIDER_W, DIVIDER_H)
    for x in range(DIVIDER_W):
        fade = 1.0
        if x < 6:
            fade = x / 6
        elif x > DIVIDER_W - 7:
            fade = (DIVIDER_W - 1 - x) / 6
        if fade <= 0:
            continue
        hue = ui_mix(UI_PURPLE, UI_PINK, x / (DIVIDER_W - 1))
        cv.p(x, 2, ui_alpha(ui_mix(hue, UI_WHITE, 0.45), round(255 * fade)))
        cv.p(x, 3, ui_alpha(ui_mix(hue, UI_INK, 0.20), round(255 * fade)))
    # centre gem (diamond, 6 px wide)
    cx = 63.5
    for y in range(DIVIDER_H):
        for x in range(DIVIDER_W):
            d = abs(x - cx) + abs(y - 3)
            if d <= 0.5:
                cv.p(x, y, UI_WHITE)
            elif d <= 1.5:
                cv.p(x, y, ui_mix(UI_GOLD, UI_WHITE, 0.35))
            elif d <= 2.5:
                cv.p(x, y, UI_GOLD)
            elif d <= 3.5 and abs(x - cx) <= 1.5:
                cv.p(x, y, UI_GOLD_D)
    # side gems + sparkles
    for gx, col in ((52, UI_PINK), (76, UI_PINK)):
        for dx, dy, cc in ((0, 2, col), (0, 4, col), (-1, 3, ui_mix(col, UI_WHITE, 0.4)), (1, 3, ui_mix(col, UI_WHITE, 0.4)), (0, 3, UI_WHITE)):
            cv.p(gx + dx, dy, cc)
    for sx, sy, col in ((43, 1, UI_CYAN), (85, 5, UI_CYAN), (36, 4, UI_LAV), (92, 2, UI_LAV)):
        cv.p(sx, sy, col)
    return cv.img


# --- Sonion icon sheet (6 x 2 cells of 13 x 9) -----------------------------
ICON_CELL_W, ICON_CELL_H = 13, 9
ICON_COLS, ICON_ROWS = 6, 2
ICON_BARS = [
    UI_PINK,      # 0 player
    UI_GOLD,      # 1 rank
    UI_PURPLE,    # 2 group
    UI_GREEN,     # 3 balance
    UI_CYAN,      # 4 online
    c("#FF9A62"),  # 5 staff
    c("#5BD68A"),  # 6 world
    c("#7FA8FF"),  # 7 ping
    UI_LAV,       # 8 date
    UI_GOLD,      # 9 time
    UI_GOLD,      # 10 star
    c("#FF6E9E"),  # 11 heart
]


def _blank_icon() -> Canvas:
    return Canvas(9, 9)


def _circle_mask(cx: float, cy: float, r: float) -> set[tuple[int, int]]:
    mask: set[tuple[int, int]] = set()
    for y in range(9):
        for x in range(9):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                mask.add((x, y))
    return mask


def _paint_outline(cv: Canvas, mask: set[tuple[int, int]], fill_fn, colour: Color = UI_INK, diagonal: bool = True) -> None:
    offsets = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    if diagonal:
        offsets += [(-1, -1), (1, -1), (-1, 1), (1, 1)]
    for x, y in mask:
        for dx, dy in offsets:
            if (x + dx, y + dy) not in mask:
                cv.p(x + dx, y + dy, colour)
    for x, y in mask:
        cv.p(x, y, fill_fn(x, y) if callable(fill_fn) else fill_fn)


def _icon_player() -> Image.Image:
    cv = _blank_icon()
    pattern = [
        "..kkkkk..",
        ".kwwwwwk.",
        ".kwwlwwk.",
        ".klllllk.",
        "..kkkkk..",
        ".kkkkkkk.",
        "kwwwwwwwk",
        "kwwlllllk",
        "klllllllk",
    ]
    pal = {"k": UI_INK, "w": UI_WHITE, "l": UI_LAV}
    for y, row in enumerate(pattern):
        for x, ch in enumerate(row):
            if ch in pal:
                cv.p(x, y, pal[ch])
    return cv.img


def _icon_rank() -> Image.Image:
    cv = _blank_icon()
    pattern = [
        ".kkkkkkk.",
        "kgygggggk",
        "kgwggggok",
        ".kggggok.",
        "..kggok..",
        "...kgk...",
        "..kgggk..",
        ".kgggggk.",
        ".kkkkkkk.",
    ]
    pal = {
        "k": UI_INK, "g": UI_GOLD, "y": ui_mix(UI_GOLD, UI_WHITE, 0.55), "o": UI_GOLD_D,
        "w": UI_WHITE,
    }
    for y, row in enumerate(pattern):
        for x, ch in enumerate(row):
            if ch in pal:
                cv.p(x, y, pal[ch])
    cv.p(4, 1, ui_mix(UI_GOLD, UI_WHITE, 0.75))
    cv.p(3, 3, UI_PINK)
    cv.p(4, 3, UI_GOLD)
    cv.p(5, 3, UI_CYAN)
    return cv.img


def _icon_group() -> Image.Image:
    cv = _blank_icon()
    pattern = [
        ".kkkkkkk.",
        "kgygggogk",
        "kPpppppdk",
        "kpPpWppdk",
        "kppWWWpdk",
        "kpPpWppdk",
        ".kppppdk.",
        "..kppdk..",
        "...kkk...",
    ]
    pal = {
        "k": UI_INK, "g": UI_GOLD, "y": ui_mix(UI_GOLD, UI_WHITE, 0.5), "o": UI_GOLD_D,
        "P": ui_mix(UI_PURPLE, UI_WHITE, 0.4), "p": UI_PURPLE, "d": c("#7A2BC7"), "W": UI_WHITE,
    }
    for y, row in enumerate(pattern):
        for x, ch in enumerate(row):
            if ch in pal:
                cv.p(x, y, pal[ch])
    return cv.img


def _icon_balance() -> Image.Image:
    cv = _blank_icon()
    back = _circle_mask(5.4, 3.0, 2.3)
    _paint_outline(cv, back, lambda x, y: ui_mix(UI_GOLD_D, UI_GOLD, 0.25 if x <= 5 else 0.0))
    front = _circle_mask(3.4, 5.8, 2.6)

    def fill(x: int, y: int) -> Color:
        if (x, y) in {(3, 5), (3, 6)}:
            return UI_WHITE
        if (x, y) == (4, 6):
            return ui_mix(UI_GOLD, UI_WHITE, 0.5)
        if x >= 5 or y >= 7:
            return UI_GOLD_D
        if (x, y) in {(2, 4), (2, 5), (3, 4)}:
            return ui_mix(UI_GOLD, UI_WHITE, 0.55)
        return UI_GOLD

    _paint_outline(cv, front, fill)
    return cv.img


def _icon_online() -> Image.Image:
    cv = _blank_icon()
    globe = _circle_mask(4, 4, 3.2)
    land = {(2, 2), (3, 2), (3, 3), (2, 3), (5, 4), (6, 4), (5, 5), (4, 6), (5, 6)}

    def fill(x: int, y: int) -> Color:
        if (x, y) in land:
            return ui_mix(UI_GREEN, c("#2FA76B"), 0.35 if y >= 5 else 0.0)
        if x <= 3 and y <= 3:
            return ui_mix(c("#2F8FFF"), UI_CYAN, 0.45)
        if x >= 5 or y >= 6:
            return c("#2F7BE0")
        return c("#3A9BFF")

    _paint_outline(cv, globe, fill)
    return cv.img


def _icon_staff() -> Image.Image:
    cv = _blank_icon()
    fill: dict[tuple[int, int], Color] = {}
    for sx in (1, 4, 7):
        fill[(sx, 1)] = UI_CYAN if sx == 4 else ui_mix(UI_GOLD, UI_WHITE, 0.55)
    for x in (1, 2, 4, 6, 7):
        fill[(x, 2)] = UI_GOLD
    for y in (3, 4):
        for x in range(1, 8):
            fill[(x, y)] = ui_mix(UI_GOLD, UI_WHITE, 0.25) if y == 3 else UI_GOLD
    for y in (5, 6):
        for x in range(1, 8):
            fill[(x, y)] = ui_mix(UI_GOLD, UI_GOLD_D, 0.45 if y == 5 else 0.8)
    _paint_outline(cv, set(fill), lambda x, y: fill[(x, y)], diagonal=False)
    cv.p(2, 4, UI_CYAN)
    cv.p(4, 4, UI_PINK)
    cv.p(6, 4, UI_CYAN)
    return cv.img


def _icon_world() -> Image.Image:
    cv = _blank_icon()
    mask = {(x, y) for y in range(1, 8) for x in range(1, 8)}

    def fill(x: int, y: int) -> Color:
        if y == 1:
            return c("#9CFFC4")
        if y == 2:
            return ui_mix(UI_GREEN, c("#3FCB86"), 0.2 if x <= 4 else 0.55)
        if y == 3:
            if x in (1, 3, 5, 7):
                return c("#43CE88")
            return c("#B06A3B")
        if x >= 6 or y >= 7:
            return c("#7A4426")
        if (x, y) in {(2, 4), (4, 5), (3, 6)}:
            return c("#8F532D")
        return c("#B06A3B")

    _paint_outline(cv, mask, fill)
    return cv.img


def _icon_ping() -> Image.Image:
    cv = _blank_icon()
    bars = [
        (1, 5, ui_mix(UI_GREEN, UI_CYAN, 0.1)),
        (4, 3, ui_mix(UI_GREEN, UI_CYAN, 0.55)),
        (7, 1, UI_CYAN),
    ]
    for x0, top, col in bars:
        for x in (x0, x0 + 1):
            for y in range(top, 9):
                c2 = col
                if y == top:
                    c2 = ui_mix(col, UI_WHITE, 0.6)
                elif x == x0 + 1:
                    c2 = ui_mix(col, UI_INK, 0.25)
                cv.p(x, y, c2)
    return cv.img


def _icon_date() -> Image.Image:
    cv = _blank_icon()
    body = {(x, y) for y in range(2, 8) for x in range(1, 8)}

    def fill(x: int, y: int) -> Color:
        if y <= 3:
            return ui_mix(UI_PINK, c("#C22E8E"), 0.25 if x >= 5 else 0.0)
        if y == 4:
            return ui_mix(UI_WHITE, UI_LAV, 0.25)
        if (x, y) in {(2, 5), (4, 5), (6, 5), (2, 7)}:
            return c("#7A3BD1")
        if (x, y) == (4, 7):
            return UI_PINK
        if (x, y) == (6, 7):
            return c("#7A3BD1")
        return ui_mix(UI_WHITE, UI_LAV, 0.45 if x >= 5 else 0.2)

    _paint_outline(cv, body, fill)
    cv.p(2, 0, UI_GOLD)
    cv.p(2, 1, ui_mix(UI_GOLD, UI_WHITE, 0.4))
    cv.p(6, 0, UI_GOLD)
    cv.p(6, 1, ui_mix(UI_GOLD, UI_WHITE, 0.4))
    return cv.img


def _icon_time() -> Image.Image:
    cv = _blank_icon()
    circle = _circle_mask(4, 4, 3.4)

    def rim(x: int, y: int) -> Color:
        d = (x - 4) ** 2 + (y - 4) ** 2
        if d <= 5.2:
            return c("#1B2447")
        if x >= 5 or y >= 6:
            return UI_GOLD_D
        return ui_mix(UI_GOLD, UI_WHITE, 0.35 if (x <= 3 and y <= 3) else 0.0)

    _paint_outline(cv, circle, rim)
    for x, y in ((4, 2), (4, 3), (4, 4), (5, 4)):
        cv.p(x, y, UI_WHITE)
    cv.p(4, 1, UI_PINK)
    return cv.img


def _icon_star() -> Image.Image:
    cv = _blank_icon()
    for y in range(9):
        for x in range(9):
            d = abs(x - 4) + abs(y - 4)
            if d <= 1:
                cv.p(x, y, UI_WHITE)
            elif d == 2:
                cv.p(x, y, ui_mix(UI_GOLD, UI_WHITE, 0.35))
            elif x == 4 or y == 4:
                cv.p(x, y, ui_mix(UI_GOLD, UI_GOLD_D, 0.25 if d >= 5 else 0.0))
    cv.p(7, 1, UI_CYAN)
    cv.p(1, 7, UI_PINK)
    return cv.img


def _icon_heart() -> Image.Image:
    cv = _blank_icon()
    mask = set()
    rows = {
        1: (2, 3, 5, 6),
        2: (1, 2, 3, 5, 6, 7),
        3: tuple(range(1, 8)),
        4: tuple(range(1, 8)),
        5: (2, 3, 4, 5, 6),
        6: (3, 4, 5),
        7: (4,),
    }
    for y, xs in rows.items():
        for x in xs:
            mask.add((x, y))
    base = c("#FF5C8A")
    light = c("#FFB3CC")
    dark = c("#C22E5A")

    def fill(x: int, y: int) -> Color:
        if (x, y) in {(2, 2), (3, 2), (2, 3)}:
            return light
        if x >= 6 or y >= 6:
            return dark
        return base

    _paint_outline(cv, mask, fill)
    return cv.img


def make_sonion_icons() -> Image.Image:
    sheet = Image.new("RGBA", (ICON_COLS * ICON_CELL_W, ICON_ROWS * ICON_CELL_H), (0, 0, 0, 0))
    builders = [
        _icon_player, _icon_rank, _icon_group, _icon_balance, _icon_online, _icon_staff,
        _icon_world, _icon_ping, _icon_date, _icon_time, _icon_star, _icon_heart,
    ]
    for idx, builder in enumerate(builders):
        gx = (idx % ICON_COLS) * ICON_CELL_W
        gy = (idx // ICON_COLS) * ICON_CELL_H
        bar = ICON_BARS[idx]
        for y in range(9):
            for x in (0, 1):
                if x == 0:
                    col = ui_mix(bar, UI_WHITE, {0: 0.65, 1: 0.25}.get(y, 0.08))
                else:
                    col = ui_mix(bar, UI_INK, {7: 0.15, 8: 0.35}.get(y, 0.0))
                sheet.putpixel((gx + x, gy + y), col)
        icon = builder()
        sheet.alpha_composite(icon, (gx + 4, gy))
    return sheet


def make_sonion_sidebar_bg() -> Image.Image:
    """133x145 decorated panel drawn behind the sidebar text by title glyph U+E01C.

    26.2 Hud.displayScoreboardSidebar geometry with 15 sidebar lines: the panel
    spans content x -2..130 and rows titleY-1 .. titleY+143. Line i text top is
    row 10 + 9*i in this image (line 13, the footer, at row 127; line 14 is the
    empty padding line). Right-aligned values would end on the panel's right
    column, so the trailing spacer U+E004 moves them 4 px left, clear of the
    frame. The logo (title row 0..22) covers the top of the panel.
    """
    cv = Canvas(SIDEBAR_BG_W, SIDEBAR_BG_H)
    px = cv.img.load()
    last_x, last_y = SIDEBAR_BG_W - 1, SIDEBAR_BG_H - 1

    def blend(x: int, y: int, rgb: Color, t: float) -> None:
        if t <= 0 or not (0 <= x <= last_x and 0 <= y <= last_y):
            return
        r, g, b, a = px[x, y]
        if a == 0:
            return
        t = min(1.0, t)
        out_a = 255.0 * t + a * (1.0 - t)
        px[x, y] = (
            round((rgb[0] * 255.0 * t + r * a * (1.0 - t)) / out_a),
            round((rgb[1] * 255.0 * t + g * a * (1.0 - t)) / out_a),
            round((rgb[2] * 255.0 * t + b * a * (1.0 - t)) / out_a),
            round(out_a),
        )

    # Frame: 1 px ink outline, 1 px purple-to-pink rim, translucent dark fill.
    for y in range(SIDEBAR_BG_H):
        for x in range(SIDEBAR_BG_W):
            if not _corner_in(x, y, 0, 0, last_x, last_y, 3):
                continue
            if not _corner_in(x, y, 1, 1, last_x - 1, last_y - 1, 2):
                px[x, y] = UI_INK
                continue
            hue = ui_mix(UI_PURPLE, UI_PINK, x / last_x)
            if not _corner_in(x, y, 2, 2, last_x - 2, last_y - 2, 1):
                col = hue
                if y <= 2:
                    col = ui_mix(col, UI_WHITE, 0.40)
                elif y >= last_y - 2:
                    col = ui_mix(col, UI_INK, 0.66)
                px[x, y] = col
                continue
            t = (y - 2) / (last_y - 4)
            px[x, y] = ui_mix(ui_rgba("#1D1139", 196), ui_rgba("#0C0719", 214), t)

    # Soft glow behind the upper body and behind the footer, plus two faint
    # diagonal sheen streaks.
    for y in range(2, last_y - 1):
        for x in range(2, last_x - 1):
            if not _corner_in(x, y, 2, 2, last_x - 2, last_y - 2, 1):
                continue
            d1 = ((x - 66) ** 2 + (y - 54) ** 2) ** 0.5
            if d1 < 58:
                blend(x, y, UI_PURPLE, 0.13 * (1 - d1 / 58) ** 1.5)
            d2 = ((x - 66) ** 2 + (y - 130) ** 2) ** 0.5
            if d2 < 40:
                blend(x, y, UI_PINK, 0.10 * (1 - d2 / 40) ** 1.5)
            d = x - y
            if -22 <= d < -16:
                blend(x, y, UI_WHITE, 0.045 - 0.008 * abs(d + 19))
            elif -8 <= d < -5:
                blend(x, y, UI_WHITE, 0.03)

    # Header rule under the logo (logo art ends at row 22).
    for x in range(10, last_x - 9):
        fade = min(1.0, (x - 10) / 8.0, (last_x - 10 - x) / 8.0)
        if fade <= 0:
            continue
        hue = ui_mix(UI_PURPLE, UI_PINK, x / last_x)
        blend(x, 25, ui_mix(hue, UI_WHITE, 0.35), 0.80 * fade)
        blend(x, 26, UI_INK, 0.30 * fade)

    # Sparkle ornament in the empty line between the player row and RANK.
    star = (
        "...g...",
        "..gWg..",
        ".gWWWg.",
        "gWWWWWg",
        ".gWWWg.",
        "..gWg..",
        "...g...",
    )
    for ry, row in enumerate(star):
        for rx, ch in enumerate(row):
            if ch == "g":
                blend(63 + rx, 47 + ry, UI_GOLD, 0.90)
            elif ch == "W":
                blend(63 + rx, 47 + ry, UI_WHITE, 0.95)
    blend(57, 49, UI_CYAN, 0.85)
    blend(57, 50, UI_CYAN, 0.40)
    blend(75, 51, UI_PINK, 0.85)
    blend(75, 50, UI_PINK, 0.40)

    # Small ornament in the bottom padding line, under the footer.
    blend(66, 139, UI_GOLD, 0.80)
    blend(66, 140, UI_WHITE, 0.90)
    blend(66, 141, UI_GOLD, 0.80)
    blend(65, 140, UI_GOLD, 0.80)
    blend(67, 140, UI_GOLD, 0.80)
    blend(58, 140, UI_PINK, 0.80)
    blend(56, 140, UI_PINK, 0.40)
    blend(74, 140, UI_CYAN, 0.80)
    blend(76, 140, UI_CYAN, 0.40)

    # Gold studs on the bottom corners (the top corners sit under the logo).
    for sx in (4, last_x - 5):
        blend(sx, last_y - 4, ui_mix(UI_GOLD, UI_WHITE, 0.5), 0.95)
        blend(sx + 1, last_y - 4, UI_GOLD, 0.95)
        blend(sx, last_y - 3, UI_GOLD, 0.95)
        blend(sx + 1, last_y - 3, UI_GOLD_D, 0.95)
    return cv.img


def check_sonion_sidebar_config() -> None:
    """Assert that tab/config.yml matches the decorated sidebar panel geometry."""
    text = (ROOT / "tab" / "config.yml").read_text(encoding="utf-8")
    section = text.split("    scoreboard-1.20.3+:", 1)[1]
    title_m = re.search(r'^ +title: "(.*)"$', section, re.M)
    assert title_m, "sidebar title is missing from tab/config.yml"
    assert title_m.group(1) == "<font:sonion:ui>\\uE002\\uE01C\\uE003\\uE000</font>", "sidebar title must stay E002 E01C E003 E000 in sonion:ui"
    body = section.split("      lines:\n", 1)[1]
    lines: list[str] = []
    for raw in body.splitlines():
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if not stripped.startswith("- "):
            break
        lines.append(stripped[2:].strip().strip('"'))
    assert len(lines) == 15, f"sidebar must have 15 lines (14 content + 1 padding), found {len(lines)}"
    assert lines[0] == "" and lines[1] == "", "two empty lines under the logo are required"
    assert lines[14] == "", "last sidebar line must be empty (panel bottom padding)"
    assert "\\uE001" in lines[12] and "||" not in lines[12], "line 13 must stay the divider glyph alone"
    spacer = "<font:sonion:ui>\\uE004</font>"
    value_lines = [ln for ln in lines if "||" in ln]
    assert len(value_lines) == 8, f"expected 8 right-aligned value lines, found {len(value_lines)}"
    for ln in value_lines:
        assert ln.endswith(spacer), "each right-aligned value must end with the U+E004 spacer"
    assert round(SIDEBAR_VALUE_PAD) == 4, "value spacer advance must match the U+E004 space provider"


def write_sonion_font_assets() -> tuple[Image.Image, Image.Image, Image.Image, Image.Image]:
    logo = make_sonion_logo()
    divider = make_sonion_divider()
    icons = make_sonion_icons()
    sidebar_bg = make_sonion_sidebar_bg()
    SONION_FONT_TEX.mkdir(parents=True, exist_ok=True)
    SONION_FONT_DIR.mkdir(parents=True, exist_ok=True)
    logo.save(SONION_FONT_TEX / "logo.png")
    divider.save(SONION_FONT_TEX / "divider.png")
    icons.save(SONION_FONT_TEX / "icons.png")
    sidebar_bg.save(SONION_FONT_TEX / "sidebar_bg.png")
    # Minecraft 26.2 bitmap fonts take "chars" as a list of row strings, one
    # code point per glyph cell (a list of lists fails to parse with
    # "Not a string ... Expected to find data in codepoint grid").
    icon_chars = [
        "".join(chr(0xE010 + i) for i in range(6)),
        "".join(chr(0xE010 + i) for i in range(6, 12)),
    ]
    bg_provider = {"type": "bitmap", "file": "sonion:font/sidebar_bg.png", "ascent": SIDEBAR_BG_ASCENT, "height": SIDEBAR_BG_H, "chars": ["\ue01c"]}
    # Float space advances (26.2 reads "advances" with Codec.FLOAT, negative
    # values included): U+E002 (-2 px) starts the title 2 px left so the 133 px
    # panel glyph (advance 134) covers the panel box; U+E003 (-132 px) steps
    # back so the 129 px logo follows at the panel's text x and the title width
    # stays 129. U+E004 (+4 px) is the trailing spacer on right-aligned values
    # that moves them 4 px left, clear of the frame.
    space_provider = {"type": "space", "advances": {"\ue002": SIDEBAR_SPACE_LEFT, "\ue003": SIDEBAR_SPACE_BACK, "\ue004": SIDEBAR_VALUE_PAD}}
    font = {
        "providers": [
            {"type": "bitmap", "file": "sonion:font/logo.png", "ascent": 13, "height": LOGO_H, "chars": ["\ue000"]},
            {"type": "bitmap", "file": "sonion:font/divider.png", "ascent": 7, "height": DIVIDER_H, "chars": ["\ue001"]},
            {"type": "bitmap", "file": "sonion:font/icons.png", "ascent": 7, "height": ICON_CELL_H, "chars": icon_chars},
            bg_provider,
            space_provider,
        ]
    }
    for image, provider in zip((logo, divider, icons, sidebar_bg), font["providers"][:4]):
        # 26.2 rules: chars is a list of row strings, the PNG splits into one
        # cell per glyph, and ascent must not exceed height.
        rows = provider["chars"]
        assert all(isinstance(row, str) for row in rows), "26.2 font chars must be strings"
        cols = len(rows[0])
        assert cols > 0 and all(len(row) == cols for row in rows), "font rows differ in length"
        assert image.width % cols == 0 and image.height % len(rows) == 0, "font PNG does not split into cells"
        assert 0 < provider["ascent"] <= provider["height"], "font ascent must fit in height"
    assert sidebar_bg.size == (SIDEBAR_BG_W, SIDEBAR_BG_H), "sidebar panel glyph has the wrong size"
    assert abs((SIDEBAR_SPACE_LEFT + SIDEBAR_BG_W + 1 + SIDEBAR_SPACE_BACK + 129) - 129) < 1e-6, "decorated title must stay 129 px wide"
    check_sonion_sidebar_config()
    (SONION_FONT_DIR / "ui.json").write_text(json.dumps(font, indent=2) + "\n", encoding="utf-8")
    return logo, divider, icons, sidebar_bg


# --- Hotbar HUD textures ----------------------------------------------------
def _hud_hue(x: float) -> Color:
    return ui_mix(UI_PURPLE, UI_PINK, max(0.0, min(1.0, x / 181.0)))


def make_hotbar_texture() -> Image.Image:
    cv = Canvas(182, 22)
    for y in range(22):
        for x in range(182):
            if _corner_in(x, y, 0, 0, 181, 21, 2):
                cv.p(x, y, UI_INK)
    for i in range(9):
        x0 = 1 + 20 * i
        for ly in range(20):
            for lx in range(20):
                gx, gy = x0 + lx, 1 + ly
                hue = _hud_hue(gx)
                interior = 2 <= lx <= 17 and 2 <= ly <= 17
                corner = (lx, ly) in {(2, 2), (17, 2), (2, 17), (17, 17)}
                if interior and not corner:
                    t = (ly - 2) / 15.0
                    base = ui_mix(ui_rgba("#2B1A52"), ui_rgba("#130A28"), t)
                    if ly == 2:
                        base = ui_mix(base, UI_WHITE, 0.10)
                    elif ly == 17:
                        base = ui_mix(base, UI_INK, 0.30)
                    cv.p(gx, gy, ui_alpha(base, 210 + round(6 * t)))
                    continue
                if corner:
                    if ly <= 2:
                        col = ui_mix(hue, UI_INK, 0.30)
                    else:
                        col = ui_mix(hue, UI_INK, 0.52)
                elif ly == 0:
                    col = ui_mix(hue, UI_WHITE, 0.52)
                elif ly == 1:
                    col = ui_mix(hue, UI_WHITE, 0.16)
                elif ly == 18:
                    col = ui_mix(hue, UI_INK, 0.26)
                elif ly == 19:
                    col = ui_mix(hue, UI_INK, 0.55)
                elif lx == 0:
                    col = ui_mix(hue, UI_WHITE, 0.34 if ly < 10 else 0.12)
                elif lx == 1:
                    col = ui_mix(hue, UI_WHITE, 0.06 if ly < 10 else 0.0)
                elif lx == 18:
                    col = ui_mix(hue, UI_INK, 0.22)
                elif lx == 19:
                    col = ui_mix(hue, UI_INK, 0.52)
                else:
                    col = hue
                cv.p(gx, gy, col)
    # gold rivets between the slots
    for i in range(8):
        sx = 20 + 20 * i
        cv.p(sx, 10, ui_mix(UI_GOLD, UI_WHITE, 0.55))
        cv.p(sx + 1, 10, UI_GOLD)
        cv.p(sx, 11, UI_GOLD)
        cv.p(sx + 1, 11, UI_GOLD_D)
    # gold corner studs at the two ends of the bar
    for sx, sy, col in ((1, 1, ui_mix(UI_GOLD, UI_WHITE, 0.5)), (180, 1, UI_GOLD), (1, 20, UI_GOLD_D), (180, 20, UI_GOLD_D)):
        cv.p(sx, sy, col)
    return cv.img


def make_hotbar_selection() -> Image.Image:
    w, h = 24, 23
    cv = Canvas(w, h)
    for y in range(h):
        for x in range(w):
            if not _corner_in(x, y, 0, 0, w - 1, h - 1, 1):
                continue
            if 4 <= x <= 19 and 4 <= y <= 19:
                continue
            ring = min(x, w - 1 - x, y, h - 1 - y)
            hue = ui_mix(UI_PURPLE, UI_PINK, x / (w - 1))
            if ring == 0:
                col = UI_INK
            elif ring == 1:
                light_side = x <= 2 or y <= 2
                col = ui_mix(UI_GOLD, UI_WHITE, 0.45) if light_side else UI_GOLD
                if not light_side and (x >= w - 3 or y >= h - 3):
                    col = UI_GOLD_D
            elif ring == 2:
                col = ui_mix(hue, UI_WHITE, 0.25 if (x <= 3 or y <= 3) else 0.0)
                if x >= w - 4 or y >= h - 4:
                    col = ui_mix(hue, UI_INK, 0.15)
            else:
                col = ui_mix(hue, UI_INK, 0.45)
            cv.p(x, y, col)
    for cx, cy in ((2, 2), (w - 3, 2), (2, h - 3), (w - 3, h - 3)):
        cv.p(cx, cy, UI_WHITE)
        cv.p(cx - 1 if cx < w // 2 else cx + 1, cy, ui_mix(UI_GOLD, UI_WHITE, 0.3))
    # jewel at the top centre
    cv.p(11, 0, UI_WHITE)
    cv.p(12, 0, UI_WHITE)
    cv.p(11, 1, ui_mix(UI_PINK, UI_WHITE, 0.35))
    cv.p(12, 1, UI_PINK)
    return cv.img


def make_hotbar_offhand_left() -> Image.Image:
    w, h = 29, 24
    cv = Canvas(w, h)
    for y in range(1, 23):
        for x in range(0, 22):
            if not _corner_in(x, y, 0, 1, 21, 22, 3):
                continue
            if 3 <= x <= 18 and 4 <= y <= 19:
                continue
            ring = min(x, 21 - x, y - 1, 22 - y)
            t = ((x / 21.0) + ((y - 1) / 21.0)) / 2.0
            hue = ui_mix(UI_PURPLE, UI_PINK, t)
            if ring == 0:
                col = UI_INK
            elif ring == 1:
                light_side = x <= 1 or y <= 2
                col = ui_mix(UI_GOLD, UI_WHITE, 0.4) if light_side else UI_GOLD
                if x >= 20 or y >= 21:
                    col = UI_GOLD_D
            else:
                col = hue
                if x >= 19 or y >= 20:
                    col = ui_mix(hue, UI_INK, 0.2)
                if x <= 2 and y <= 3:
                    col = ui_mix(hue, UI_WHITE, 0.25)
            cv.p(x, y, col)
    for cx, cy in ((2, 3), (19, 3), (2, 20), (19, 20)):
        cv.p(cx, cy, UI_WHITE)
    # jewel at top and bottom centre
    cv.p(10, 2, ui_mix(UI_GOLD, UI_WHITE, 0.7))
    cv.p(11, 2, UI_GOLD)
    cv.p(10, 21, UI_GOLD)
    cv.p(11, 21, UI_GOLD_D)
    return cv.img


def make_xp_bar_textures() -> tuple[Image.Image, Image.Image]:
    bg = Canvas(182, 5)
    prog = Canvas(182, 5)
    for x in range(182):
        hue = _hud_hue(x)
        for y in range(5):
            if x in (0, 181) and y in (0, 4):
                continue
            if x in (0, 181):
                bg.p(x, y, ui_alpha(UI_INK, 235))
                continue
            if y == 0:
                bg.p(x, y, ui_alpha(UI_INK, 235))
                prog.p(x, y, ui_mix(hue, UI_WHITE, 0.58))
            elif y == 1:
                bg.p(x, y, ui_alpha(c("#2B1A52"), 215))
                prog.p(x, y, ui_mix(hue, UI_WHITE, 0.20))
            elif y == 2:
                bg.p(x, y, ui_alpha(UI_PANEL, 225))
                prog.p(x, y, hue)
            elif y == 3:
                bg.p(x, y, ui_alpha(c("#211340"), 215))
                prog.p(x, y, ui_mix(hue, UI_INK, 0.22))
            else:
                bg.p(x, y, ui_alpha(UI_INK, 235))
                prog.p(x, y, ui_mix(hue, UI_INK, 0.45))
    return bg.img, prog.img


_ATK_BG_MASK = [
    "..................",
    "..............##..",
    ".............#..#.",
    "............#...#.",
    "...........#....#.",
    "..........#...#.#.",
    ".........#...##..#",
    "........#...#.#..#",
    ".......#...#.#...#",
    "......#...#..#...#",
    "..#..#...#...#...#",
    ".#.##...#.....#.#.",
    "..#....#.......#..",
    "..#...#...........",
    ".#....#...........",
    "#...##.#..........",
    "#..#..#...........",
    ".##...............",
]
_ATK_PROGRESS_MASK = [
    "..................",
    "..............##..",
    ".............####.",
    "............#####.",
    "...........######.",
    "..........#######.",
    ".........#########",
    "........#####.####",
    ".......#####.#####",
    "......#####..#####",
    "..#..#####...#####",
    ".########.....###.",
    "..######.......#..",
    "..#####...........",
    ".######...........",
    "########..........",
    "####..#...........",
    ".##...............",
]


def make_attack_indicator_textures() -> tuple[Image.Image, Image.Image]:
    bg = Canvas(18, 18)
    prog = Canvas(18, 18)
    for y in range(18):
        for x in range(18):
            on = _ATK_PROGRESS_MASK[y][x] == "#"
            outline = _ATK_BG_MASK[y][x] == "#"
            if outline:
                bg.p(x, y, ui_alpha(ui_rgba("#3A2466"), 225))
            if on:
                t = (x + (17 - y)) / 34.0
                col = ui_mix(UI_GOLD, UI_PINK, t)
                if x + (17 - y) >= 27:
                    col = ui_mix(col, UI_WHITE, 0.35)
                prog.p(x, y, col)
    return bg.img, prog.img


_XHAIR_ATTACK_MASK = [
    "...#............",
    "################",
    "##############..",
    "...#............",
]


# The HUD blits the crosshair attack indicator with RenderPipelines.CROSSHAIR,
# which blends with BlendFunction.INVERT: out = raw + scene - 2 * raw * scene
# per color channel (transparent pixels are discarded). These raw colors are
# tuned for that blend, not for how the PNGs look on their own: the opaque
# purple silhouette, a mid-tone gold hilt that stays gold on dark scenes, a
# purple-to-pink blade edge with a near-white core, and a pale pink plus.
_XHAIR_BG = c("#241A3D")


def make_crosshair_attack_indicator_textures() -> tuple[Image.Image, Image.Image, Image.Image]:
    """26.2 crosshair attack indicator: a 16x4 mini sword below the crosshair.

    Vanilla masks and draw behavior were taken from the 26.2 client: the
    background is blitted at 16x4, the progress sprite is cropped from the left
    (scale * 17 columns), and the 16x16 full sprite (same sword plus a plus mark
    at rows 4-6) is shown when the attack is charged on a target in range.
    """
    bg = Canvas(16, 4)
    prog = Canvas(16, 4)
    grip_light = c("#9E8561")
    grip_dark = c("#705C47")
    guard = c("#C7AD85")
    guard_edge = c("#806B57")
    edge_a, edge_b = UI_PURPLE, UI_PINK
    core_a, core_b = c("#F2D8FF"), c("#FFE8F8")
    white = c("#FFFFFF")
    for y, line in enumerate(_XHAIR_ATTACK_MASK):
        for x, ch in enumerate(line):
            if ch != "#":
                continue
            bg.p(x, y, _XHAIR_BG)
            if x < 3:
                prog.p(x, y, grip_light if x in (0, 2) else grip_dark)
            elif x == 3:
                prog.p(x, y, guard if y in (1, 2) else guard_edge)
            elif y == 1:
                prog.p(x, y, ui_mix(edge_a, edge_b, (x - 4) / 11.0))
            else:  # blade body, row 2 cols 4..13
                col = ui_mix(core_a, core_b, (x - 4) / 9.0)
                prog.p(x, y, ui_mix(col, white, 0.55 if x >= 6 else 0.25))
    full = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    full.alpha_composite(prog.img, (0, 0))
    # Bright tip glint and pale pink plus below the sword when fully charged.
    full.putpixel((15, 1), c("#FFF4FE"))
    for px, py in ((8, 4), (7, 5), (8, 5), (9, 5), (8, 6)):
        full.putpixel((px, py), c("#FFE0F7"))
    return bg.img, prog.img, full


def make_sonion_hud_textures() -> dict[str, Image.Image]:
    HUD_SPRITE_DIR.mkdir(parents=True, exist_ok=True)
    hotbar = make_hotbar_texture()
    hotbar.save(HUD_SPRITE_DIR / "hotbar.png")
    selection = make_hotbar_selection()
    selection.save(HUD_SPRITE_DIR / "hotbar_selection.png")
    offhand = make_hotbar_offhand_left()
    offhand.save(HUD_SPRITE_DIR / "hotbar_offhand_left.png")
    offhand.transpose(Image.Transpose.FLIP_LEFT_RIGHT).save(HUD_SPRITE_DIR / "hotbar_offhand_right.png")
    xp_bg, xp_prog = make_xp_bar_textures()
    xp_bg.save(HUD_SPRITE_DIR / "experience_bar_background.png")
    xp_prog.save(HUD_SPRITE_DIR / "experience_bar_progress.png")
    atk_bg, atk_prog = make_attack_indicator_textures()
    atk_bg.save(HUD_SPRITE_DIR / "hotbar_attack_indicator_background.png")
    atk_prog.save(HUD_SPRITE_DIR / "hotbar_attack_indicator_progress.png")
    xhair_bg, xhair_prog, xhair_full = make_crosshair_attack_indicator_textures()
    xhair_bg.save(HUD_SPRITE_DIR / "crosshair_attack_indicator_background.png")
    xhair_prog.save(HUD_SPRITE_DIR / "crosshair_attack_indicator_progress.png")
    xhair_full.save(HUD_SPRITE_DIR / "crosshair_attack_indicator_full.png")
    return {
        "hotbar": hotbar,
        "selection": selection,
        "offhand_left": offhand,
        "xp_bg": xp_bg,
        "xp_prog": xp_prog,
        "xhair_bg": xhair_bg,
        "xhair_prog": xhair_prog,
        "xhair_full": xhair_full,
    }


# ---------------------------------------------------------------------------
# Warm inventory GUIs: survival inventory + creative inventory (26.2)
# ---------------------------------------------------------------------------
GUI_CONTAINER_DIR = PACK / "assets" / "minecraft" / "textures" / "gui" / "container"
GUI_CREATIVE_DIR = GUI_CONTAINER_DIR / "creative_inventory"
GUI_CREATIVE_SPRITE_DIR = PACK / "assets" / "minecraft" / "textures" / "gui" / "sprites" / "container" / "creative_inventory"
GUI_SLOT_SPRITE_DIR = PACK / "assets" / "minecraft" / "textures" / "gui" / "sprites" / "container" / "slot"

# Light cream panel: the client draws container titles and "Crafting" in dark
# gray (#404040, no shadow), so the panel behind that text stays light cream.
INV_FILL = c("#FCE4B8")
INV_FILL_DK = c("#F5D49C")
INV_FRAME_SIDES = (("top", 0, -1), ("bottom", 0, 1), ("left", -1, 0), ("right", 1, 0))


def _inv_panel_mask(x: int, y: int, w: int, h: int) -> bool:
    """Vanilla 26.2 GUI panel outline: rounded corners cut TL 2, TR 3, BL 3, BR 2."""
    if x < 0 or y < 0 or x >= w or y >= h:
        return False
    return (
        x + y >= 2
        and (w - 1 - x) + y >= 3
        and x + (h - 1 - y) >= 3
        and (w - 1 - x) + (h - 1 - y) >= 2
    )


def _ring_layers(inside: set[tuple[int, int]], count: int):
    """Peel `count` pixel rings off a shape: layer 1 is the hull, layer k the
    pixels next to layer k-1. Also reports which sides face the previous ring."""
    layers: dict[tuple[int, int], int] = {}
    sides: dict[tuple[int, int], set[str]] = {}
    prev: set[tuple[int, int]] = set()
    for layer in range(1, count + 1):
        cur: dict[tuple[int, int], set[str]] = {}
        for (x, y) in inside:
            if (x, y) in layers:
                continue
            found: set[str] = set()
            for name, dx, dy in INV_FRAME_SIDES:
                p = (x + dx, y + dy)
                if layer == 1:
                    if p not in inside:
                        found.add(name)
                elif p in prev:
                    found.add(name)
            if found:
                cur[(x, y)] = found
        for p in cur:
            layers[p] = layer
        sides.update(cur)
        prev = set(cur)
    return layers, sides


def _inv_fill_pixel(x: int, y: int, w: int, h: int) -> Color:
    t = y / max(1, h - 1)
    base = ui_mix(INV_FILL, INV_FILL_DK, 0.15 + 0.55 * t)
    n = (x * 17 + y * 31 + (x * y) % 13) % 61
    if n == 0:
        base = ui_mix(base, WARM_CREAM_LT, 0.42)
    elif n == 1:
        base = ui_mix(base, WARM_CREAM_SH, 0.14)
    return base


def _paint_inv_panel(cv: Canvas, w: int, h: int) -> None:
    """Rounded warm cream panel: deep-brown outline, 2 px orange bevel frame, cream fill."""
    inside = {(x, y) for y in range(h) for x in range(w) if _inv_panel_mask(x, y, w, h)}
    layers, sides = _ring_layers(inside, 3)
    for y in range(h):
        for x in range(w):
            if (x, y) not in inside:
                continue
            layer = layers.get((x, y))
            if layer is None:
                col = _inv_fill_pixel(x, y, w, h)
                if layers.get((x, y - 1)) == 3:
                    col = ui_mix(col, WARM_CREAM_SH, 0.30)
                elif layers.get((x - 1, y)) == 3:
                    col = ui_mix(col, WARM_CREAM_SH, 0.18)
                elif layers.get((x, y + 1)) == 3:
                    col = ui_mix(col, WARM_CREAM_LT, 0.55)
                elif layers.get((x + 1, y)) == 3:
                    col = ui_mix(col, WARM_CREAM_LT, 0.35)
            elif layer == 1:
                col = WARM_INK
            else:
                s = sides[(x, y)]
                if layer == 2:
                    if "top" in s:
                        col = WARM_ORANGE_L
                    elif "left" in s:
                        col = ui_mix(WARM_ORANGE_L, WARM_ORANGE, 0.35)
                    elif "right" in s:
                        col = WARM_ORANGE
                    else:
                        col = WARM_AMBER_CELL
                else:
                    if "top" in s:
                        col = WARM_ORANGE
                    elif "left" in s:
                        col = WARM_ORANGE
                    elif "right" in s:
                        col = WARM_ORANGE_D
                    else:
                        col = WARM_ORANGE_D
            cv.p(x, y, col)


def _paint_inv_slot(cv: Canvas, x0: int, y0: int, w: int) -> None:
    """Standard inventory slot: dark chocolate 16x16 window with an orange bevel rim."""
    _paint_warm_slot_cell(cv, x0, y0)


def _paint_hotbar_tray(cv: Canvas, x0: int, y0: int, w: int) -> None:
    """24 px rounded dark tray (ink outline + orange rim + gold studs) around a 9-slot row."""
    tx0, ty0 = x0 - 3, y0 - 3
    tw, th = 9 * 18 + 6, 24
    inside = {(x, y) for y in range(th) for x in range(tw) if _corner_in(x, y, 0, 0, tw - 1, th - 1, 3)}
    layers, sides = _ring_layers(inside, 3)
    for (lx, ly), layer in layers.items():
        gx, gy = tx0 + lx, ty0 + ly
        if layer == 1:
            col = WARM_INK
        elif layer == 2:
            s = sides[(lx, ly)]
            if "top" in s:
                col = WARM_ORANGE_L
            elif "left" in s:
                col = WARM_ORANGE
            elif "right" in s:
                col = WARM_ORANGE
            else:
                col = WARM_ORANGE_D
        else:
            s = sides[(lx, ly)]
            if "bottom" in s or "right" in s:
                col = WARM_ORANGE_D
            else:
                col = ui_mix(WARM_PANEL_DK, WARM_PANEL, 0.35)
        cv.p(gx, gy, col)
    # fill the tray interior (not covered by _ring_layers) with dark panel
    for ly in range(th):
        for lx in range(tw):
            if (lx, ly) not in layers and _corner_in(lx, ly, 0, 0, tw - 1, th - 1, 3):
                cv.p(tx0 + lx, ty0 + ly, _oven_panel_pixel(lx, ly, tw, th))
    # gold corner studs on the rim
    for lx, ly, col in (
        (3, 2, WARM_CREAM_LT),
        (tw - 4, 2, WARM_GOLD),
        (3, th - 3, WARM_AMBER_CELL),
        (tw - 4, th - 3, WARM_ORANGE_L),
    ):
        cv.p(tx0 + lx, ty0 + ly, col)


def _paint_divider(cv: Canvas, x0: int, x1: int, y: int, w: int) -> None:
    """2 px warm amber line with a small gold jewel at the centre."""
    for x in range(x0, x1 + 1):
        t = (x - x0) / max(1, x1 - x0)
        fade = min(1.0, (x - x0) / 8.0, (x1 - x) / 8.0)
        col = ui_mix(WARM_ORANGE, WARM_CREAM_SH, 0.35 + 0.25 * (1 - abs(t - 0.5) * 2))
        cv.p(x, y, ui_mix(_inv_fill_pixel(x, y, w, w), col, 0.75 * fade))
        cv.p(x, y + 1, ui_mix(_inv_fill_pixel(x, y + 1, w, w), WARM_ORANGE_D, 0.55 * fade))
    cx = (x0 + x1) // 2
    for dx, dy, col in (
        (-3, 1, WARM_INK), (-2, 1, WARM_ORANGE), (-1, 1, WARM_ORANGE_L), (0, 1, WARM_CREAM_LT),
        (1, 1, WARM_CREAM_LT), (2, 1, WARM_ORANGE_L), (3, 1, WARM_ORANGE), (4, 1, WARM_INK),
        (-2, 0, WARM_ORANGE), (-1, 0, WARM_GOLD), (0, 0, WARM_CREAM_LT), (1, 0, WARM_CREAM_LT),
        (2, 0, WARM_GOLD), (3, 0, WARM_ORANGE),
        (-1, -1, WARM_CREAM_SH), (0, -1, WARM_GOLD), (1, -1, WARM_ORANGE_L), (2, -1, WARM_CREAM_SH),
    ):
        cv.p(cx + dx, y + dy, col)


def _paint_framed_window(cv: Canvas, x0: int, y0: int, x1: int, y1: int, w: int, highlight: bool) -> None:
    """Dark chocolate framed window (player preview, search field or scrollbar track)."""
    inside = {(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) if _corner_in(x, y, x0, y0, x1, y1, 1)}
    layers, sides = _ring_layers(inside, 2)
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if (x, y) not in inside:
                continue
            layer = layers.get((x, y))
            if layer == 1:
                col = WARM_INK
            elif layer == 2:
                s = sides[(x, y)]
                if highlight:
                    if "top" in s:
                        col = WARM_ORANGE_L
                    elif "left" in s:
                        col = WARM_ORANGE
                    elif "right" in s:
                        col = WARM_ORANGE_D
                    else:
                        col = WARM_ORANGE_D
                else:
                    if "top" in s or "left" in s:
                        col = WARM_ORANGE_D
                    else:
                        col = WARM_ORANGE
            else:
                t = (y - y0) / max(1, y1 - y0)
                col = ui_mix(ui_rgba("3C1B0D"), ui_rgba("241007"), t)
                if highlight:
                    cx = (x0 + x1) / 2.0
                    half = max(1.0, (x1 - x0) / 2.0)
                    d = abs(x - cx) / half + t * 1.15
                    if d < 1.0:
                        col = ui_mix(col, WARM_ORANGE_D, 0.24 * (1.0 - d))
                    if layers.get((x, y - 1)) == 2:
                        col = ui_mix(col, WARM_INK, 0.40)
                    elif layers.get((x, y + 1)) == 2:
                        col = ui_mix(col, WARM_ORANGE_D, 0.16)
                else:
                    if layers.get((x, y - 1)) == 2:
                        col = ui_mix(col, WARM_INK, 0.45)
                    elif layers.get((x, y + 1)) == 2:
                        col = ui_mix(col, WARM_ORANGE_D, 0.18)
            cv.p(x, y, col)


def _paint_crafting_arrow(cv: Canvas, x0: int, y0: int) -> None:
    """16x13 crafting arrow at (x0, y0), same footprint as the vanilla 26.2 arrow."""
    def in_arrow(dx: int, dy: int) -> bool:
        if 1 <= dx <= 9 and 5 <= dy <= 7:
            return True
        return 9 <= dx <= 14 and abs(dy - 6) <= 14 - dx

    for ly in range(13):
        for lx in range(16):
            if in_arrow(lx, ly):
                if lx <= 9:
                    t = (lx - 1) / 8.0
                    if ly == 5:
                        col = WARM_CREAM_LT
                    elif ly == 7:
                        col = WARM_ORANGE_D
                    elif ly == 6:
                        col = ui_mix(WARM_GOLD, WARM_ORANGE_L, t)
                    else:
                        col = WARM_ORANGE
                else:
                    if ly <= 4:
                        col = WARM_CREAM_LT
                    elif ly <= 7:
                        col = WARM_GOLD
                    else:
                        col = WARM_ORANGE
                cv.p(x0 + lx, y0 + ly, col)
            elif any(in_arrow(lx + dx, ly + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                cv.p(x0 + lx, y0 + ly, WARM_INK)


def _paint_destroy_slot(cv: Canvas, x0: int, y0: int) -> None:
    """18x18 destroy-item slot (creative hotbar tab) in warm red-orange with a bright cream X."""
    for ly in range(18):
        for lx in range(18):
            if 1 <= lx <= 16 and 1 <= ly <= 16:
                t = (ly - 1) / 15.0
                col = ui_mix(ui_rgba("4E1B10"), ui_rgba("2B0D07"), t)
                if ly == 1:
                    col = ui_mix(col, WARM_INK, 0.25)
                elif ly == 16:
                    col = ui_mix(col, WARM_ORANGE_D, 0.30)
            elif ly == 0 and lx == 0:
                col = ui_mix(WARM_INK, WARM_ORANGE_D, 0.28)
            elif ly == 17 and lx == 17:
                col = WARM_CREAM_LT
            elif ly == 0:
                col = WARM_ORANGE_D if lx < 17 else WARM_ORANGE_L
            elif lx == 0:
                col = WARM_ORANGE_D if ly < 17 else WARM_ORANGE
            elif ly == 17:
                col = WARM_ORANGE
            else:
                col = WARM_ORANGE_L
            cv.p(x0 + lx, y0 + ly, col)
    for k in range(11):
        for px_, py_ in ((3 + k, 3 + k), (4 + k, 3 + k), (14 - k, 3 + k), (13 - k, 3 + k)):
            if not (3 <= px_ <= 14 and 3 <= py_ <= 13):
                continue
            if py_ <= 5:
                col = WARM_CREAM_LT
            elif py_ >= 12:
                col = WARM_ORANGE
            else:
                col = WARM_GOLD
            cv.p(x0 + px_, y0 + py_, col)


def _inv_survival_slots() -> list[tuple[int, int]]:
    """Vanilla 26.2 InventoryScreen slot origins (18x18 cells, items sit at +1,+1)."""
    slots = [(7, 7 + 18 * i) for i in range(4)]            # helmet, chestplate, leggings, boots
    slots.append((76, 61))                                  # offhand
    slots += [(97, 17), (115, 17), (97, 35), (115, 35)]    # 2x2 crafting grid
    slots.append((153, 27))                                 # crafting result
    for row in range(3):
        slots += [(7 + 18 * col, 83 + 18 * row) for col in range(9)]
    slots += [(7 + 18 * col, 141) for col in range(9)]      # hotbar row
    return slots


def _inv_creative_slots() -> list[tuple[int, int]]:
    """Vanilla 26.2 creative item tab (5x9 grid at y 17..89) + hotbar row origins."""
    slots = []
    for row in range(5):
        slots += [(8 + 18 * col, 17 + 18 * row) for col in range(9)]
    slots += [(8 + 18 * col, 111) for col in range(9)]
    return slots


def _inv_creative_inventory_tab_slots() -> list[tuple[int, int]]:
    """Vanilla 26.2 creative "Survival Inventory" (HOTBAR type) tab: 5 slots around the preview
    window, a 3x9 grid at y 53/71/89 and the hotbar row. 41 slots; the X slot is painted separately."""
    slots = [(53, 5), (107, 5), (34, 19), (53, 32), (107, 32)]
    for row in range(3):
        slots += [(8 + 18 * col, 53 + 18 * row) for col in range(9)]
    slots += [(8 + 18 * col, 111) for col in range(9)]
    return slots


def make_inventory_background() -> Image.Image:
    w, h = 176, 166
    cv = Canvas(256, 256)  # the client blits the 176x166 region from a 256x256 sheet
    _paint_inv_panel(cv, w, h)
    # framed on the vanilla black player box (26..74, 8..77); the client draws the player model on top
    _paint_framed_window(cv, 26, 8, 74, 77, w, highlight=True)
    _paint_crafting_arrow(cv, 135, 29)
    _paint_divider(cv, 7, 168, 80, w)
    _paint_hotbar_tray(cv, 7, 141, w)
    for (x0, y0) in _inv_survival_slots():
        _paint_inv_slot(cv, x0, y0, w)
    return cv.img


def _make_creative_base(slots: list[tuple[int, int]], preview: tuple[int, int, int, int] | None = None, scroll_track: bool = True) -> Canvas:
    """Creative background (195x136 region on a 256x256 sheet): cream panel, optional scrollbar track,
    optional framed preview window, divider, hotbar tray and the given slot cells."""
    w, h = 195, 136
    cv = Canvas(256, 256)  # the client blits the 195x136 region from a 256x256 sheet
    _paint_inv_panel(cv, w, h)
    if scroll_track:  # vanilla scrollbar track at x 174..187, y 17..128
        _paint_framed_window(cv, 174, 17, 187, 128, w, highlight=False)
    if preview is not None:
        _paint_framed_window(cv, *preview, w, highlight=True)
    _paint_divider(cv, 8, 169, 107, w)
    _paint_hotbar_tray(cv, 8, 111, w)
    for (x0, y0) in slots:
        _paint_inv_slot(cv, x0, y0, w)
    return cv


def make_creative_tab_items() -> Image.Image:
    return _make_creative_base(_inv_creative_slots()).img


def make_creative_tab_search() -> Image.Image:
    cv = _make_creative_base(_inv_creative_slots())
    # vanilla 26.2 search EditBox area: 90x12 at (80, 4); the EditBox text is white on this dark field
    _paint_framed_window(cv, 80, 4, 169, 15, 195, highlight=False)
    return cv.img


def make_creative_tab_inventory() -> Image.Image:
    """Creative "Survival Inventory" (HOTBAR type) tab: no title, no scrollbar, 41 slots + X slot."""
    # framed on the vanilla player box (73..104, 6..48); the client draws the player model on top
    cv = _make_creative_base(_inv_creative_inventory_tab_slots(), preview=(73, 6, 104, 48), scroll_track=False)
    _paint_destroy_slot(cv, 172, 111)
    return cv.img


# --- Creative tab sprites (26x32) -------------------------------------------
# Vanilla 26.2 tab shapes as pixel roles: '#' ink, 'W' highlight, '-' shadow,
# '.' panel fill, 'o' unselected fill, ' ' transparent. Top tabs are drawn 28 px
# above the panel; bottom tabs start 4 px above the panel bottom edge. The client
# draws unselected tabs first, then the panel, then the selected tab on top.
_TAB_SHAPES: dict[tuple[str, bool, int], list[list[str]]] = {}


def _tab_shape(side: str, selected: bool, idx: int) -> list[list[str]]:
    key = (side, selected, idx)
    if key in _TAB_SHAPES:
        return _TAB_SHAPES[key]
    g = [[" "] * 26 for _ in range(32)]

    def row(y: int, x0: int, x1: int, ch: str) -> None:
        for x in range(x0, x1 + 1):
            g[y][x] = ch

    if side == "top":
        if not selected:
            row(2, 2, 22, "#")
            g[3][1] = g[3][23] = "#"
            row(3, 2, 22, "W")
            g[4][0] = g[4][24] = "#"
            row(4, 1, 22, "W")
            g[4][23] = "o"
            g[5][0] = g[5][25] = "#"
            row(5, 1, 3, "W")
            row(5, 4, 22, "o")
            row(5, 23, 24, "-")
            for y in range(6, 32):
                g[y][0] = g[y][25] = "#"
                row(y, 1, 2, "W")
                row(y, 3, 22, "o")
                row(y, 23, 24, "-")
        else:
            row(0, 2, 22, "#")
            g[1][1] = g[1][23] = "#"
            row(1, 2, 22, "W")
            g[2][0] = g[2][24] = "#"
            row(2, 1, 22, "W")
            g[2][23] = "."
            g[3][0] = g[3][25] = "#"
            row(3, 1, 3, "W")
            row(3, 4, 22, ".")
            row(3, 23, 24, "-")
            for y in range(4, 32):
                g[y][0] = g[y][25] = "#"
                row(y, 1, 2, "W")
                row(y, 3, 22, ".")
                row(y, 23, 24, "-")
            row(29, 0, 2, "W")
            row(29, 3, 22, ".")
            g[29][25] = "W"
            row(30, 0, 2, "W")
            row(30, 3, 22, ".")
            g[30][23] = "-"
            g[30][24] = g[30][25] = "W"
            row(31, 0, 25, ".")
            if idx == 1:
                g[29][0] = g[30][0] = "#"
                g[31][0] = "#"
                g[31][1] = g[31][2] = "W"
            elif idx == 7:
                g[29][25] = g[30][25] = "#"
                g[30][24] = "-"
                g[31][23] = g[31][24] = "-"
                g[31][25] = "#"
    else:
        if not selected:
            for y in range(0, 25):
                g[y][0] = g[y][25] = "#"
                row(y, 1, 2, "W")
                row(y, 3, 22, "o")
                row(y, 23, 24, "-")
            g[25][1] = "#"
            g[25][2] = "o"
            row(25, 3, 24, "-")
            g[25][25] = "#"
            g[26][2] = "#"
            row(26, 3, 23, "-")
            g[26][24] = "#"
            row(27, 3, 23, "#")
        else:
            row(0, 0, 25, ".")
            row(1, 0, 1, "-")
            g[1][2] = "W"
            row(1, 3, 22, ".")
            row(1, 23, 25, "-")
            g[2][0] = "-"
            g[2][1] = g[2][2] = "W"
            row(2, 3, 22, ".")
            row(2, 23, 25, "-")
            for y in range(3, 29):
                g[y][0] = g[y][25] = "#"
                row(y, 1, 2, "W")
                row(y, 3, 22, ".")
                row(y, 23, 24, "-")
            g[29][1] = "#"
            g[29][2] = "."
            row(29, 3, 24, "-")
            g[29][25] = "#"
            g[30][2] = "#"
            row(30, 3, 23, "-")
            g[30][24] = "#"
            g[31][3] = g[31][23] = "#"
            row(31, 4, 22, "#")
            if idx == 1:
                for y in (0, 1, 2):
                    g[y][0] = "#"
                g[0][1] = g[0][2] = "W"
                g[1][1] = g[1][2] = "W"
                g[2][1] = g[2][2] = "W"
            elif idx == 7:
                for y in (0, 1, 2):
                    g[y][25] = "#"
                g[0][23] = g[0][24] = "-"
    _TAB_SHAPES[key] = g
    return g


def _tab_pixel_color(role: str, side: str, selected: bool, idx: int, lx: int, y: int, panel_w: int) -> Color | None:
    if role == " ":
        return None
    if role == "#":
        return WARM_INK
    if selected:
        if role == ".":
            return INV_FILL
        # gold crest on the outer edge: top rows 1-2 for top tabs, bottom rows 29-30 for bottom tabs
        if side == "top" and y in (1, 2) and role == "W":
            return WARM_CREAM_LT if y == 1 else WARM_GOLD
        if side == "bottom" and y in (29, 30) and role == "-":
            return WARM_ORANGE_L if y == 29 else WARM_ORANGE_D
        if role == "W":
            if side == "top" and y in (29, 30):
                return WARM_ORANGE_L if y == 29 else WARM_ORANGE
            if side == "bottom" and y in (0, 1, 2):
                return WARM_CREAM_LT if y == 0 else (WARM_ORANGE_L if y == 1 else WARM_ORANGE)
            if lx == 1:
                return WARM_ORANGE_L
            if lx == 2:
                return WARM_ORANGE
            return WARM_AMBER_CELL
        return WARM_ORANGE_D if (side == "bottom" and y in (1, 2)) else WARM_ORANGE_D
    # unselected tab: dark chocolate body with an orange rim and warm highlight
    if role == "o":
        base = ui_mix(ui_rgba("4A2412"), ui_rgba("2B1208"), y / 31.0)
        if (lx + y) % 17 == 0:
            base = ui_mix(base, WARM_PANEL_LT, 0.35)
        return base
    if role == "W":
        if lx <= 3:
            return WARM_ORANGE_L if lx <= 2 else WARM_AMBER_CELL
        return WARM_ORANGE
    if role == "-":
        return WARM_ORANGE_D
    return WARM_ORANGE_D


def make_creative_tab_sprite(side: str, selected: bool, idx: int, panel_w: int = 195) -> Image.Image:
    shape = _tab_shape(side, selected, idx)
    cv = Canvas(26, 32)
    for y in range(32):
        for x in range(26):
            col = _tab_pixel_color(shape[y][x], side, selected, idx, x, y, panel_w)
            if col is not None:
                cv.p(x, y, col)
    return cv.img


def make_creative_scroller(disabled: bool = False) -> Image.Image:
    """12x15 scrollbar grip in the warm orange/chocolate style (same size as the vanilla sprite)."""
    w, h = 12, 15
    cv = Canvas(w, h)
    ink = ui_mix(WARM_INK, c("#4A3226"), 0.45) if disabled else WARM_INK
    for y in range(h):
        for x in range(w):
            if not _corner_in(x, y, 0, 0, w - 1, h - 1, 1):
                continue
            layer = min(x, y, w - 1 - x, h - 1 - y)
            corner_cut = (x, y) in ((1, 1), (w - 2, 1), (1, h - 2), (w - 2, h - 2))
            t = (y - 2) / (h - 5)
            if layer == 0 or corner_cut:
                col = ink
            elif layer == 1:
                if disabled:
                    col = ui_mix(ui_rgba("7A5A44"), ui_rgba("563D2E"), y / (h - 1))
                elif y <= 2:
                    col = WARM_ORANGE_L
                elif y >= h - 3:
                    col = WARM_ORANGE_D
                elif x == 1:
                    col = WARM_ORANGE
                else:
                    col = WARM_ORANGE_D
            elif disabled:
                col = ui_mix(ui_rgba("604838"), ui_rgba("423024"), t)
            else:
                col = ui_mix(ui_rgba("5E2C14"), ui_rgba("35180B"), t)
            cv.p(x, y, col)
    if disabled:
        for gx in range(4, 8):
            cv.p(gx, 7, ui_mix(c("#8F7058"), c("#6B5140"), (gx - 4) / 3.0))
    else:
        for gy in (4, 7, 10):
            for gx in range(3, 9):
                col = ui_mix(WARM_ORANGE, WARM_CREAM_LT, (gx - 3) / 5.0)
                if gy == 4:
                    col = ui_mix(col, WARM_CREAM_LT, 0.45)
                cv.p(gx, gy, col)
    return cv.img


# --- Empty-slot icons (vanilla 26.2 16x16 masks, recoloured for dark slots) ---
_EMPTY_SLOT_MASKS = {
    "helmet": [0x0, 0x0, 0x0, 0x7E0, 0x810, 0x1008, 0x1008, 0x1008, 0x1668, 0x1008, 0x810, 0x810, 0x420, 0x3C0, 0x0, 0x0],
    "chestplate": [0x0, 0x0, 0xFF0, 0x300C, 0x4002, 0x4002, 0x4002, 0x2004, 0x2004, 0x1008, 0x1008, 0x1008, 0x1008, 0x810, 0x7E0, 0x0],
    "leggings": [0x0, 0x0, 0xFF0, 0x1008, 0x1008, 0x1008, 0x1188, 0x1248, 0x1248, 0x1248, 0x1248, 0x1248, 0x1248, 0x1248, 0x1E78, 0x0],
    "boots": [0x0, 0x0, 0x0, 0xE70, 0x1248, 0x1248, 0x1248, 0x1248, 0x1248, 0x2244, 0x4242, 0x4422, 0x781E, 0x0, 0x0, 0x0],
    "shield": [0x0, 0x180, 0xE70, 0x300C, 0x4002, 0x4002, 0x2004, 0x2004, 0x2004, 0x1008, 0x1008, 0x1008, 0x810, 0x660, 0x180, 0x0],
}


def make_empty_slot_icon(name: str) -> Image.Image:
    cv = Canvas(16, 16)
    col = ui_mix(WARM_CREAM_SH, WARM_CREAM_LT, 0.35)
    for y, bits in enumerate(_EMPTY_SLOT_MASKS[name]):
        for x in range(16):
            if bits & (1 << x):
                cv.p(x, y, col)
    return cv.img


def make_sonion_inventory_textures() -> dict[str, Image.Image]:
    GUI_CONTAINER_DIR.mkdir(parents=True, exist_ok=True)
    GUI_CREATIVE_DIR.mkdir(parents=True, exist_ok=True)
    GUI_CREATIVE_SPRITE_DIR.mkdir(parents=True, exist_ok=True)
    GUI_SLOT_SPRITE_DIR.mkdir(parents=True, exist_ok=True)
    out: dict[str, Image.Image] = {}

    def keep(key: str, img: Image.Image, path: Path) -> None:
        img.save(path)
        out[key] = img

    keep("inventory", make_inventory_background(), GUI_CONTAINER_DIR / "inventory.png")
    keep("tab_items", make_creative_tab_items(), GUI_CREATIVE_DIR / "tab_items.png")
    keep("tab_inventory", make_creative_tab_inventory(), GUI_CREATIVE_DIR / "tab_inventory.png")
    keep("tab_item_search", make_creative_tab_search(), GUI_CREATIVE_DIR / "tab_item_search.png")
    for side in ("top", "bottom"):
        for selected in (False, True):
            state = "selected" if selected else "unselected"
            for idx in range(1, 8):
                key = f"tab_{side}_{state}_{idx}"
                keep(key, make_creative_tab_sprite(side, selected, idx), GUI_CREATIVE_SPRITE_DIR / f"{key}.png")
    keep("scroller", make_creative_scroller(False), GUI_CREATIVE_SPRITE_DIR / "scroller.png")
    keep("scroller_disabled", make_creative_scroller(True), GUI_CREATIVE_SPRITE_DIR / "scroller_disabled.png")
    for name in _EMPTY_SLOT_MASKS:
        keep(f"slot/{name}", make_empty_slot_icon(name), GUI_SLOT_SPRITE_DIR / f"{name}.png")
    return out


# ---------------------------------------------------------------------------
# Sonion MC mock-up previews (sidebar + hotbar)
# ---------------------------------------------------------------------------
MOCK_HEART = [
    "..kk.kk..",
    ".kRhkRRk.",
    "kRhRRRRrk",
    "kRRRRRRrk",
    "kRRRRRRrk",
    ".kRRRRrk.",
    "..kRRrk..",
    "...kkk...",
]
MOCK_DRUMSTICK = [
    "...kkkk..",
    "..kmmhhk.",
    ".kmmhmmMk",
    ".kmmmmMMk",
    "..kmmMMk.",
    "..kbkk...",
    ".kbk.....",
    "kbk......",
    "bb.......",
]
MOCK_HEART_PAL = {"k": UI_INK, "R": c("#FF3B55"), "h": c("#FFB3C2"), "r": c("#B3143A")}
MOCK_DRUM_PAL = {"k": UI_INK, "m": c("#B96A3E"), "h": c("#E8A56B"), "M": c("#8A4A28"), "b": UI_WHITE}


def _mock_scene(width: int, height: int, horizon: int) -> Image.Image:
    img = Image.new("RGBA", (width, height), (0, 0, 0, 255))
    px = img.load()
    top = ui_rgba("1B0C33")
    mid = ui_rgba("3D1E6E")
    low = ui_rgba("B857A6")
    for y in range(horizon + 1):
        t = y / max(1, horizon)
        col = ui_mix(top, mid, t / 0.62) if t <= 0.62 else ui_mix(mid, low, (t - 0.62) / 0.38)
        for x in range(width):
            px[x, y] = col
    rnd = random.Random(2626)
    for _ in range(70):
        sx = rnd.randrange(width)
        sy = rnd.randrange(max(1, horizon - 22))
        col = rnd.choice([UI_WHITE, UI_CYAN, UI_LAV, UI_PINK])
        px[sx, sy] = ui_alpha(col, rnd.randint(120, 235))
    # pixel sun
    cx, cy, r = width // 5, horizon - 22, 10
    for y in range(max(0, cy - r - 5), min(horizon, cy + r + 6)):
        for x in range(max(0, cx - r - 5), min(width, cx + r + 6)):
            dist = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if dist <= r:
                px[x, y] = ui_mix(ui_rgba("FFE9A8"), ui_rgba("FF6EC7"), dist / r)
            elif dist <= r + 3.5:
                px[x, y] = ui_mix(px[x, y], ui_rgba("FF8AD8"), 0.30)
            elif dist <= r + 6.5:
                px[x, y] = ui_mix(px[x, y], ui_rgba("FF8AD8"), 0.12)
    # blocky clouds
    for cx0, cy0, cw in ((14, 24, 34), (58, 40, 22), (124, 16, 40), (150, 48, 26), (214, 30, 30)):
        for x in range(cx0, min(width, cx0 + cw)):
            for dy in range(3):
                px[x, cy0 + dy] = ui_mix(px[x, cy0 + dy], ui_rgba("F4EEFF"), 0.16)
        for x in range(cx0 + 5, min(width, cx0 + cw - 5)):
            px[x, cy0 - 1] = ui_mix(px[x, cy0 - 1], ui_rgba("F4EEFF"), 0.16)
            px[x, cy0 + 3] = ui_mix(px[x, cy0 + 3], ui_rgba("F4EEFF"), 0.10)
    # far hills
    far = ui_rgba("3A1F63")
    far_hi = ui_rgba("5B2F8E")
    for x in range(width):
        h = int(horizon - 16 + 9 * math.sin(x * 0.040 + 1.1) + 5 * math.sin(x * 0.13 + 0.3))
        for y in range(max(0, h), horizon + 1):
            px[x, y] = far
        px[x, max(0, h)] = far_hi
        if h + 1 < horizon:
            px[x, h + 1] = ui_mix(far, far_hi, 0.35)
    # near hills
    near = ui_rgba("281445")
    near_hi = ui_rgba("43246E")
    for x in range(width):
        h = int(horizon - 7 + 6 * math.sin(x * 0.075 + 0.5) + 3 * math.sin(x * 0.21))
        for y in range(max(0, h), horizon + 1):
            px[x, y] = near
        px[x, max(0, h)] = near_hi
    # ground blocks
    for y in range(horizon, height):
        dy = y - horizon
        for x in range(width):
            if dy == 0:
                col = c("#63D69A")
            elif dy == 1:
                col = c("#3DA474")
            elif dy == 2:
                col = c("#2B7857")
            else:
                col = c("#3A2A4C") if ((x // 16) + ((y - horizon) // 8)) % 2 == 0 else c("#332442")
                if (x % 16 == 0) or ((y - horizon) % 8 == 0):
                    col = c("#2A1C38")
                elif (x * 7 + y * 13) % 29 == 0:
                    col = c("#47325C")
            px[x, y] = col
    # small blocky tree on the left horizon
    tx, ty = width // 9, horizon - 34
    for y in range(ty + 12, horizon + 2):
        for x in range(tx + 4, tx + 8):
            px[x, y] = c("#3A2440") if x > tx + 4 else c("#513257")
    for dy, half in ((0, 4), (1, 6), (2, 8), (3, 9), (4, 9), (5, 9), (6, 8), (7, 8), (8, 7), (9, 6), (10, 5), (11, 4)):
        for x in range(tx + 6 - half, tx + 6 + half):
            if 0 <= x < width and ty + dy < horizon:
                shade = c("#3C9A76") if (x + dy) % 5 not in (0, 1) else c("#2C7A5B")
                if dy <= 2 and (x + dy) % 3 == 0:
                    shade = c("#5DCB96")
                px[x, ty + dy] = shade
    return img


def _mock_font(size: int) -> ImageFont.ImageFont:
    font_dir = Path(__file__).resolve().parent / "fonts"
    try:
        return ImageFont.truetype(str(font_dir / "VT323-Regular.ttf"), size)
    except OSError:
        return ImageFont.load_default()


def _mock_text(dst: Image.Image, x: int, top: int, text: str, font, color: Color | None = None,
               grad: tuple[Color, Color] | None = None, shadow: bool = True) -> int:
    """Draw one mock-up text line. `top` is the top of the uppercase glyphs."""
    mask = Image.new("L", (max(1, int(font.getlength(text)) + 2), 20), 0)
    ImageDraw.Draw(mask).text((0, 0), text, font=font, fill=255)
    w, h = mask.size
    draw_y = top - 2
    if shadow:
        sh = mask.point(lambda a: int(a * 0.68))
        dst.paste((10, 5, 20, 255), (x + 1, draw_y + 1), sh)
    if grad is not None:
        fill = Image.new("RGBA", (w, h))
        fp = fill.load()
        for xx in range(w):
            col = ui_mix(grad[0], grad[1], xx / max(1, w - 1))
            for yy in range(h):
                fp[xx, yy] = col
        dst.paste(fill, (x, draw_y), mask)
    else:
        dst.paste(color if color is not None else UI_WHITE, (x, draw_y), mask)
    return int(round(font.getlength(text)))


def _mock_icon(icons: Image.Image, idx: int) -> Image.Image:
    gx = (idx % ICON_COLS) * ICON_CELL_W
    gy = (idx // ICON_COLS) * ICON_CELL_H
    return icons.crop((gx, gy, gx + ICON_CELL_W, gy + ICON_CELL_H))


def _mock_finalize(scene: Image.Image, title: str, subtitle: str, badge: str,
                   accent: tuple[Color, Color] = (UI_PURPLE, UI_PINK),
                   badge_fill: Color = c("#1D1238"), badge_text: Color = UI_LAV,
                   subtitle_color: Color = UI_MUTED) -> Image.Image:
    scale = 3
    scaled = scene.resize((scene.width * scale, scene.height * scale), Image.Resampling.NEAREST)
    bar_h = 92
    out = Image.new("RGBA", (scaled.width, scaled.height + bar_h), c("#120C24"))
    out.alpha_composite(scaled, (0, 0))
    d = ImageDraw.Draw(out)
    font_dir = Path(__file__).resolve().parent / "fonts"
    try:
        title_font = ImageFont.truetype(str(font_dir / "PressStart2P-Regular.ttf"), 14)
        sub_font = ImageFont.truetype(str(font_dir / "VT323-Regular.ttf"), 24)
        badge_font = ImageFont.truetype(str(font_dir / "PressStart2P-Regular.ttf"), 8)
    except OSError:
        title_font = sub_font = badge_font = ImageFont.load_default()
    y0 = scaled.height
    for x in range(scaled.width):
        d.line((x, y0, x, y0 + 3), fill=ui_mix(accent[0], accent[1], x / max(1, scaled.width - 1)))
    d.text((24, y0 + 18), title, font=title_font, fill=UI_WHITE)
    d.text((24, y0 + 46), subtitle, font=sub_font, fill=subtitle_color)
    bb = d.textbbox((0, 0), badge, font=badge_font)
    bw = bb[2] - bb[0]
    bx1 = scaled.width - 24
    bx0 = bx1 - bw - 28
    d.rounded_rectangle((bx0, y0 + 22, bx1, y0 + 54), radius=8, fill=badge_fill, outline=accent[0], width=2)
    d.text((bx0 + 14, y0 + 32), badge, font=badge_font, fill=badge_text)
    return out


def make_sonion_scoreboard_preview(logo: Image.Image, divider: Image.Image, icons: Image.Image, sidebar_bg: Image.Image) -> Image.Image:
    W, H = 300, 196
    scene = _mock_scene(W, H, horizon=120)
    content_w = 129
    # Vanilla 26.2 sidebar geometry: panel = text width + 4 px (2 px padding per
    # side); title strip 9 rows at alpha 0.4 above the body at alpha 0.3; sidebar
    # lines 9 px apart; title text 9 px above line 0, logo glyph 6 px above the
    # title text line (5 px above the strip) and 22 px below it. The title glyph
    # U+E01C paints the decorated panel (133x145) over those fills for 15 lines.
    n_lines = 15
    panel_w = content_w + 4
    panel_x = W - panel_w - 8
    cx = panel_x + 2
    strip_top = 28
    r = strip_top + 10
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.rectangle((panel_x, strip_top, panel_x + panel_w - 1, r - 2), fill=(0, 0, 0, 102))
    od.rectangle((panel_x, r - 1, panel_x + panel_w - 1, r + n_lines * 9 - 1), fill=(0, 0, 0, 77))
    scene = Image.alpha_composite(scene, overlay)
    line_y = lambda i: r + i * 9
    scene.alpha_composite(sidebar_bg, (panel_x, strip_top))
    scene.alpha_composite(logo, (cx, r - 15))
    font_num = _mock_font(13)
    # 26.2 Hud.displayScoreboardSidebar draws all sidebar text with
    # dropShadow=false, and right-aligns the score value so its last pixel is
    # the panel's right pixel (cx + content_w + 1, two px right of the text box).
    # Each value in tab/config.yml ends with the 4 px spacer glyph U+E004, which
    # moves the value 4 px left, clear of the decorated frame.
    value_pad = round(SIDEBAR_VALUE_PAD)

    def row(i: int, icon_idx: int, label: str, value: str, value_col: Color, label_col: Color | None = None, label_grad=None, bold=False):
        base_y = line_y(i)
        scene.alpha_composite(_mock_icon(icons, icon_idx), (cx + 4, base_y))
        if label:
            _mock_text(scene, cx + 22, base_y, label, font_num, color=label_col, grad=label_grad, shadow=False)
            if bold:
                # VT323 has no bold face, so draw the label again 1 px to the right.
                mask = Image.new("L", (max(1, int(font_num.getlength(label)) + 2), 20), 0)
                ImageDraw.Draw(mask).text((0, 0), label, font=font_num, fill=255)
                w, h = mask.size
                fill = Image.new("RGBA", (w, h))
                fp = fill.load()
                grad = label_grad or (label_col or UI_WHITE, label_col or UI_WHITE)
                for xx in range(w):
                    col = ui_mix(grad[0], grad[1], xx / max(1, w - 1))
                    for yy in range(h):
                        fp[xx, yy] = col
                scene.paste(fill, (cx + 23, base_y - 2), mask)
        if value:
            vw = int(round(font_num.getlength(value)))
            _mock_text(scene, cx + content_w + 2 - vw - value_pad, base_y, value, font_num, color=value_col, shadow=False)

    row(2, 8, "29/12/2026", "14:32", UI_GOLD, label_col=UI_LAV)
    row(3, 0, "lolzbacon", "", c("#FFFFFF"), label_col=c("#FFFFFF"), bold=True)
    stat_grad = (UI_PURPLE, UI_PINK)
    row(5, 1, "RANK", "Bronze", UI_GOLD, label_grad=stat_grad, bold=True)
    row(6, 2, "GROUP", "owner", c("#FFB1E3"), label_grad=stat_grad, bold=True)
    row(7, 3, "BALANCE", "$12,345", UI_GREEN, label_grad=stat_grad, bold=True)
    row(8, 4, "ONLINE", "5", UI_CYAN, label_grad=stat_grad, bold=True)
    row(9, 5, "STAFF", "5", c("#FF9A62"), label_grad=stat_grad, bold=True)
    row(10, 6, "WORLD", "world", c("#5BD68A"), label_grad=stat_grad, bold=True)
    row(11, 7, "PING", "24ms", c("#7FA8FF"), label_grad=stat_grad, bold=True)
    scene.alpha_composite(divider, (cx, line_y(12)))
    row(13, 11, "Thanks for playing!", "", c("#FF8AD8"), label_col=c("#FF8AD8"))
    return _mock_finalize(
        scene,
        "SONION MC SIDEBAR",
        "Mock-up: TAB sidebar with the Sonion font and the decorated background panel.",
        "tab/config.yml",
    )


def make_sonion_hotbar_preview(sprites: dict[str, Image.Image], hud: dict[str, Image.Image]) -> Image.Image:
    W, H = 300, 136
    scene = _mock_scene(W, H, horizon=80)
    hot = hud["hotbar"]
    sel = hud["selection"]
    off_l = hud["offhand_left"]
    xp_bg, xp_prog = hud["xp_bg"], hud["xp_prog"]
    hx = (W - 182) // 2
    hy = H - 24
    scene.alpha_composite(xp_bg, (hx, hy - 7))
    scene.alpha_composite(xp_prog.crop((0, 0, 148, 5)), (hx, hy - 7))
    for i in range(10):
        hx0 = hx + 1 + i * 8
        for yy, line in enumerate(MOCK_HEART):
            for xx, ch in enumerate(line):
                if ch in MOCK_HEART_PAL:
                    scene.putpixel((hx0 + xx, hy - 20 + yy), MOCK_HEART_PAL[ch])
        dx0 = hx + 182 - 9 - i * 8
        for yy, line in enumerate(MOCK_DRUMSTICK):
            for xx, ch in enumerate(line):
                if ch in MOCK_DRUM_PAL:
                    scene.putpixel((dx0 + xx, hy - 20 + yy), MOCK_DRUM_PAL[ch])
    font_lvl = _mock_font(14)
    lvl = "27"
    lw = int(round(font_lvl.getlength(lvl)))
    _mock_text(scene, hx + 91 - lw // 2, hy - 21, lvl, font_lvl, color=UI_GREEN)
    scene.alpha_composite(hot, (hx, hy))
    scene.alpha_composite(sel, (hx - 1 + 4 * 20, hy - 1))
    ox = hx - 29
    scene.alpha_composite(off_l, (ox, hy - 1))
    slots = ["burger", "orange_juice", "grilled_cheese", "mozzarella_sticks", "block_of_cheese", "cheese_helmet", "cheese_chestplate", "cheese_leggings", "cheese_boots"]
    for i, key in enumerate(slots):
        icon = sprites[key].resize((16, 16), Image.Resampling.LANCZOS)
        scene.alpha_composite(icon, (hx + 3 + 20 * i, hy + 3))
    scene.alpha_composite(sprites["block_of_cheese"].resize((16, 16), Image.Resampling.LANCZOS), (ox + 3, hy + 3))
    return _mock_finalize(
        scene,
        "SONION MC HOTBAR",
        "Mock-up with the pack HUD sprites and all 9 Tasty Treats items.",
        "Tasty Treats pack",
    )


def _invert_blit(scene: Image.Image, sprite: Image.Image, x: int, y: int) -> None:
    """Draw a sprite like the 26.2 CROSSHAIR pipeline (BlendFunction.INVERT).

    out = raw + scene - 2 * raw * scene per channel; pixels with alpha 0 are
    skipped by the shader, so they leave the scene unchanged.
    """
    px = scene.load()
    for sy in range(sprite.height):
        for sx in range(sprite.width):
            r, g, b, a = sprite.getpixel((sx, sy))
            if a == 0:
                continue
            dx, dy = x + sx, y + sy
            if not (0 <= dx < scene.width and 0 <= dy < scene.height):
                continue
            dr, dg, db, _ = px[dx, dy]
            px[dx, dy] = (
                min(255, r + dr - (2 * r * dr + 127) // 255),
                min(255, g + dg - (2 * g * dg + 127) // 255),
                min(255, b + db - (2 * b * db + 127) // 255),
                255,
            )


def _mock_crosshair() -> Image.Image:
    img = Image.new("RGBA", (15, 15), (0, 0, 0, 0))
    for i in range(15):
        img.putpixel((i, 7), (255, 255, 255, 255))
        img.putpixel((7, i), (255, 255, 255, 255))
    return img


def _xhair_tile(kind: str, w: int, h: int) -> Image.Image:
    rnd = random.Random(kind)
    img = Image.new("RGBA", (w, h), (0, 0, 0, 255))
    px = img.load()
    if kind == "day":
        for y in range(h):
            for x in range(w):
                px[x, y] = tuple(round(a + (b - a) * y / (h - 1)) for a, b in zip((92, 142, 250), (164, 204, 255))) + (255,)
        for x in range(8, 34):
            for y in (13, 14, 15):
                px[x, y] = ui_mix(px[x, y], (245, 247, 255, 255), 0.75)
        for x in range(52, 84):
            for y in (36, 37, 38):
                px[x, y] = ui_mix(px[x, y], (245, 247, 255, 255), 0.6)
    elif kind == "cloud":
        for y in range(h):
            for x in range(w):
                c0 = 240 if (x + y * 2) % 23 else 226
                px[x, y] = (c0, c0, min(255, c0 + 5), 255)
    elif kind == "grass":
        for y in range(h):
            for x in range(w):
                v = rnd.choice((0, 0, 0, 8, -10))
                px[x, y] = (91 + v, 154 + v, 51 + v // 2, 255)
        for _ in range(26):
            tx, ty = rnd.randrange(w - 2), rnd.randrange(h - 3)
            for dxx, dyy in ((0, 0), (1, -1), (2, 0), (1, 0)):
                px[tx + dxx, ty + dyy] = (72 + rnd.randrange(-6, 8), 136 + rnd.randrange(-8, 8), 42, 255)
    elif kind == "dusk":
        for y in range(h):
            t = y / (h - 1)
            for x in range(w):
                px[x, y] = (round(66 + 120 * t), round(44 + 54 * t), round(116 + 50 * t), 255)
    elif kind == "night":
        for y in range(h):
            for x in range(w):
                px[x, y] = (18, 18, 42, 255)
        for _ in range(16):
            px[rnd.randrange(w), rnd.randrange(h - 12)] = (215, 220, 255, 255)
    else:  # nether
        for y in range(h):
            for x in range(w):
                v = rnd.choice((-8, 0, 0, 6))
                px[x, y] = (88 + v, 30 + v // 2, 26 + v // 2, 255)
    return img


def make_sonion_crosshair_preview(hud: dict[str, Image.Image]) -> Image.Image:
    W, H = 300, 136
    scene = Image.new("RGBA", (W, H), c("#120C24"))
    bg = hud["xhair_bg"]
    prog = hud["xhair_prog"]
    full = hud["xhair_full"]
    tile_w, tile_h = 90, 57
    scenes = (("day", 9, False), ("cloud", 0, True), ("grass", 12, False), ("dusk", 0, True), ("night", 6, False), ("nether", 0, True))
    cross = _mock_crosshair()
    for i, (kind, cols, ready) in enumerate(scenes):
        tx = 9 + (i % 3) * (tile_w + 6)
        ty = 8 + (i // 3) * (tile_h + 6)
        scene.alpha_composite(_xhair_tile(kind, tile_w, tile_h), (tx, ty))
        cx, cy = tx + tile_w // 2, ty + 24
        _invert_blit(scene, cross, cx - 7, cy - 7)
        ix, iy = cx - 8, cy + 9
        if ready:
            _invert_blit(scene, full, ix, iy)
        else:
            _invert_blit(scene, bg, ix, iy)
            if cols:
                _invert_blit(scene, prog.crop((0, 0, cols, 4)), ix, iy)
    return _mock_finalize(
        scene,
        "SONION MC CROSSHAIR ATTACK",
        "Mock-up: crosshair + attack sword on 6 scenes, 26.2 invert blend.",
        "Tasty Treats pack",
    )


def _mock_grad_bar(dst: Image.Image, cx: int, y: int, width: int, height: int, a: Color = UI_PURPLE, b: Color = UI_PINK) -> None:
    """Mock-up of the 48-space &m -- header/footer divider (192 px in game)."""
    x0 = cx - width // 2
    for x in range(width):
        col = ui_mix(a, b, x / max(1, width - 1))
        for h in range(height):
            dst.putpixel((x0 + x, y + h), col)


def _mock_seg_line(dst: Image.Image, icons: Image.Image, cx: int, top: int, segments, font) -> None:
    """Centered header/footer line. Segments: ('icon', idx), ('gap', px),
    ('text', text, color, bold, grad)."""
    def seg_w(seg) -> int:
        if seg[0] == "icon":
            return ICON_CELL_W + 3
        if seg[0] == "gap":
            return seg[1]
        return int(round(font.getlength(seg[1]))) + (1 if seg[3] else 0)

    total = sum(seg_w(s) for s in segments)
    x = cx - total // 2
    for seg in segments:
        if seg[0] == "icon":
            dst.alpha_composite(_mock_icon(icons, seg[1]), (x, top))
            x += ICON_CELL_W + 3
        elif seg[0] == "gap":
            x += seg[1]
        else:
            _, text, color, bold, grad = seg
            _mock_text(dst, x, top, text, font, color=color, grad=grad)
            if bold:
                # VT323 has no bold face, so draw the text again 1 px to the right.
                _mock_text(dst, x + 1, top, text, font, color=color, grad=grad, shadow=False)
            x += seg_w(seg)


_HEAD_SKINS = ((255, 214, 179), (241, 194, 125), (198, 134, 66), (141, 85, 36), (224, 172, 105))
_HEAD_HAIRS = ("#3B2A20", "#6B4A2F", "#E0B04A", "#B44CFF", "#FF6EC7", "#2B2B33", "#D9D9E0")


def _mock_head(seed: int) -> Image.Image:
    """Tiny pixel face used as a mock player head in the tab list preview."""
    rnd = random.Random(seed * 7919 + 13)
    skin = rnd.choice(_HEAD_SKINS)
    hair = c(rnd.choice(_HEAD_HAIRS))
    dark = tuple(max(0, v - 34) for v in skin) + (255,)
    img = Image.new("RGBA", (8, 8))
    px = img.load()
    for y in range(8):
        for x in range(8):
            col = skin + (255,)
            if y < 2 or (y == 2 and x in (0, 7)):
                col = hair
            px[x, y] = col
    px[3, 6] = dark
    px[4, 6] = dark
    eye = dark if seed % 3 == 2 else (38, 30, 58, 255)
    px[2, 4] = eye
    px[5, 4] = eye
    return img


def make_sonion_tablist_preview(logo: Image.Image, icons: Image.Image, badges: dict[str, tuple[str, str, int, Image.Image]]) -> Image.Image:
    W, H = 330, 232
    scene = _mock_scene(W, H, horizon=170)
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.rounded_rectangle((10, 6, W - 11, H - 7), radius=6, fill=(12, 8, 26, 168), outline=c("#4A3272"), width=1)
    scene = Image.alpha_composite(scene, overlay)
    cx = W // 2
    font = _mock_font(13)
    welcome_end = c("#FF9A3D")

    # Header: divider, logo, welcome line, online/staff line, divider.
    _mock_grad_bar(scene, cx, 12, 192, 2)
    scene.alpha_composite(logo, (cx - 64, 18))
    _mock_seg_line(scene, icons, cx, 49, [
        ("text", "Welcome back, ", UI_WHITE, False, None),
        ("text", "lolzbacon", None, True, (UI_GOLD, welcome_end)),
        ("text", "!", UI_WHITE, False, None),
    ], font)
    _mock_seg_line(scene, icons, cx, 61, [
        ("icon", 4), ("gap", 4),
        ("text", "Players online: ", UI_LAV, False, None), ("text", "6", UI_CYAN, True, None),
        ("gap", 14),
        ("icon", 5), ("gap", 4),
        ("text", "Staff online: ", UI_LAV, False, None), ("text", "5", c("#FF9A62"), True, None),
    ], font)
    _mock_grad_bar(scene, cx, 74, 192, 2)

    # Player list: 6 rows, each with the ranks:ui badge glyph and the player name.
    players = (
        (0, "owner", "lolzbacon", "24ms"),
        (1, "media", "33undee", "27ms"),
        (2, "manager", "KasaiSora", "31ms"),
        (3, "head_admin", "EmberFox", "42ms"),
        (4, "helper", "PixelPine", "57ms"),
        (5, "default", "SkyLark", "68ms"),
    )
    rows = []
    for seed, group, name, ping in players:
        badge = badges[group][3]
        nw = int(round(font.getlength(name)))
        ping_w = int(round(font.getlength(ping)))
        left_w = 8 + 3 + badge.width + 5 + nw
        rows.append((seed, group, name, ping, left_w, ping_w))
    col_w = max(r[4] for r in rows) + 12 + max(r[5] for r in rows)
    col_x = cx - col_w // 2
    y = 84
    for seed, group, name, ping, _left_w, ping_w in rows:
        badge = badges[group][3]
        scene.alpha_composite(_mock_head(seed), (col_x, y + 1))
        x = col_x + 11
        scene.alpha_composite(badge, (x, y - 1))
        x += badge.width + 5
        _mock_text(scene, x, y, name, font, color=UI_WHITE)
        px = col_x + col_w - ping_w
        _mock_text(scene, px, y, ping, font, color=UI_CYAN)
        _mock_text(scene, px + 1, y, ping, font, color=UI_CYAN, shadow=False)
        y += 13

    # Footer: divider, balance + ping, world + time, memory, divider.
    _mock_grad_bar(scene, cx, 172, 192, 2)
    _mock_seg_line(scene, icons, cx, 178, [
        ("icon", 3), ("gap", 4),
        ("text", "Balance: ", UI_LAV, False, None), ("text", "$12,345", UI_GREEN, True, None),
        ("gap", 14),
        ("icon", 7), ("gap", 4),
        ("text", "Ping: ", UI_LAV, False, None), ("text", "24ms", UI_CYAN, True, None),
    ], font)
    _mock_seg_line(scene, icons, cx, 189, [
        ("icon", 6), ("gap", 4),
        ("text", "World: ", UI_LAV, False, None), ("text", "world", UI_LAV, True, None),
        ("gap", 14),
        ("icon", 9), ("gap", 4),
        ("text", "14:32", UI_MUTED, False, None),
    ], font)
    _mock_seg_line(scene, icons, cx, 200, [
        ("text", "Memory: ", UI_MUTED, False, None),
        ("text", "412", UI_LAV, False, None),
        ("text", "/", c("#5A4A7A"), False, None),
        ("text", "1024 MB", UI_LAV, False, None),
    ], font)
    _mock_grad_bar(scene, cx, 212, 192, 2)
    return _mock_finalize(
        scene,
        "SONION MC TAB LIST",
        "Mock-up: TAB header, rank badge glyphs + player names + ping values, footer.",
        "config.yml + groups.yml",
    )


def _mock_avatar_base() -> Image.Image:
    """17x43 blocky stand-in for the player model in the inventory preview windows (mock art, not a skin)."""
    cv = Canvas(17, 43)
    skin, hair, shirt, pants, shoe = c("#F1C27D"), c("#6B4A2F"), WARM_ORANGE, WARM_PANEL_DK, WARM_INK
    cv.rect(2, 0, 14, 12, skin)                 # head
    cv.rect(2, 0, 14, 3, hair)
    cv.rect(2, 4, 3, 6, hair)
    cv.rect(13, 4, 14, 6, hair)
    cv.rect(4, 8, 5, 9, c("#3B2A4A"))           # eyes
    cv.rect(11, 8, 12, 9, c("#3B2A4A"))
    cv.rect(8, 11, 10, 11, c("#C98B6B"))        # mouth
    cv.rect(3, 14, 13, 28, shirt)               # torso
    cv.rect(3, 14, 13, 15, ui_mix(shirt, UI_WHITE, 0.3))
    cv.rect(3, 26, 13, 28, c("#2B1749"))
    cv.rect(7, 16, 9, 18, WARM_GOLD)
    cv.rect(0, 14, 2, 27, shirt)                # arms
    cv.rect(14, 14, 16, 27, shirt)
    cv.rect(0, 24, 2, 27, skin)
    cv.rect(14, 24, 16, 27, skin)
    cv.rect(3, 29, 7, 40, pants)                # legs
    cv.rect(9, 29, 13, 40, pants)
    cv.rect(3, 41, 7, 42, shoe)
    cv.rect(9, 41, 13, 42, shoe)
    return cv.img


def _mock_place_avatar(dst: Image.Image, cx: int, bottom: int, height: int) -> None:
    base = _mock_avatar_base()
    w = max(1, round(base.width * height / base.height))
    img = base.resize((w, height), Image.Resampling.NEAREST)
    dst.alpha_composite(img, (cx - w // 2, bottom - height))


def make_sonion_inventory_preview(sprites: dict[str, Image.Image], inv: dict[str, Image.Image]) -> Image.Image:
    """Mock-up of the survival inventory and the three creative inventory screens, drawn with the real pack textures."""
    W, H = 604, 216
    scene = Image.new("RGBA", (W, H), c("#23160F"))
    sp = scene.load()
    for y in range(H):
        col = ui_mix(c("#23160F"), c("#3D2617"), y / (H - 1))
        for x in range(W):
            sp[x, y] = col
    font = _mock_font(12)
    label = c("#404040")  # vanilla container label color (-12566464)
    cw, ch = 195, 136

    def put_item(x: int, y: int, key: str) -> None:
        icon = sprites[key].resize((16, 16), Image.Resampling.LANCZOS)
        scene.alpha_composite(icon, (x + 1, y + 1))

    def tab_xy(side: str, idx: int, cx: int, cy: int) -> tuple[int, int]:
        """Vanilla 26.2 tab origin for column idx (1..7) relative to the panel origin."""
        if side == "top":
            return cx + 27 * (idx - 1), cy - 28
        return cx + cw - 27 * (8 - idx) + 1, cy + ch - 4

    def creative_screen(cx: int, cy: int, bg: str, selected: tuple[str, int], title: str | None) -> None:
        """Unselected tabs, then panel, then the selected tab on top, in client draw order; panel at (cx, cy)."""
        for idx in range(1, 8):
            for side in ("top", "bottom"):
                if (side, idx) != selected:
                    scene.alpha_composite(inv[f"tab_{side}_unselected_{idx}"], tab_xy(side, idx, cx, cy))
        scene.alpha_composite(inv[bg], (cx, cy))
        side, idx = selected
        scene.alpha_composite(inv[f"tab_{side}_selected_{idx}"], tab_xy(side, idx, cx, cy))
        if title is not None:
            _mock_text(scene, cx + 8, cy + 6, title, font, color=label, shadow=False)

    # --- Survival inventory (left), panel at (8, 26) ---
    sx, sy = 8, 26
    scene.alpha_composite(inv["inventory"], (sx, sy))
    _mock_text(scene, sx + 97, sy + 6, "Crafting", font, color=label, shadow=False)
    _mock_place_avatar(scene, sx + 50, sy + 75, 54)
    for i, key in enumerate(("cheese_helmet", "cheese_chestplate", "cheese_leggings", "cheese_boots")):
        put_item(sx + 7, sy + 7 + 18 * i, key)
    put_item(sx + 76, sy + 61, "block_of_cheese")
    for i, key in enumerate(("block_of_cheese", "block_of_cheese", "mozzarella_sticks", "orange_juice")):
        put_item(sx + (97, 115, 97, 115)[i], sy + (17, 17, 35, 35)[i], key)
    put_item(sx + 153, sy + 27, "burger")
    grid_row0 = ("burger", "orange_juice", "grilled_cheese", "mozzarella_sticks", "block_of_cheese", "block_of_cheese", "block_of_cheese", "cheese_helmet", "cheese_chestplate")
    for i, key in enumerate(grid_row0):
        put_item(sx + 7 + 18 * i, sy + 83, key)
    put_item(sx + 7, sy + 101, "cheese_leggings")
    put_item(sx + 25, sy + 101, "cheese_boots")
    for i, key in enumerate(("burger", "grilled_cheese", "orange_juice")):
        put_item(sx + 7 + 18 * i, sy + 141, key)

    # --- Creative item tab (middle), panel at (194, 44); selected top tab = 2 ---
    ix, iy = 194, 44
    creative_screen(ix, iy, "tab_items", ("top", 2), "Building Blocks")
    scene.alpha_composite(inv["scroller"], (ix + 175, iy + 18))
    for i, key in enumerate(("burger", "orange_juice", "grilled_cheese", "mozzarella_sticks", "block_of_cheese", "cheese_helmet", "cheese_chestplate", "cheese_leggings", "cheese_boots")):
        put_item(ix + 8 + 18 * i, iy + 17, key)
    for i, key in enumerate(("burger", "orange_juice", "grilled_cheese", "mozzarella_sticks", "block_of_cheese")):
        put_item(ix + 8 + 18 * i, iy + 111, key)

    # --- Creative "Survival Inventory" tab (right), panel at (396, 44); selected bottom tab = 7, no title, no scroller ---
    hx, hy = 396, 44
    creative_screen(hx, hy, "tab_inventory", ("bottom", 7), None)
    _mock_place_avatar(scene, hx + 89, hy + 47, 40)
    put_item(hx + 53, hy + 5, "cheese_helmet")
    put_item(hx + 107, hy + 5, "cheese_chestplate")
    put_item(hx + 34, hy + 19, "block_of_cheese")
    put_item(hx + 53, hy + 32, "cheese_leggings")
    put_item(hx + 107, hy + 32, "cheese_boots")
    for i, key in enumerate(grid_row0):
        put_item(hx + 8 + 18 * i, hy + 53, key)
    put_item(hx + 8, hy + 71, "cheese_leggings")
    put_item(hx + 26, hy + 71, "cheese_boots")
    for i, key in enumerate(("burger", "grilled_cheese", "orange_juice", "mozzarella_sticks", "block_of_cheese")):
        put_item(hx + 8 + 18 * i, hy + 111, key)
    return _mock_finalize(
        scene,
        "TASTY TREATS INVENTORIES",
        "Warm brown and cream mock-up: survival inventory, creative item tab and creative Survival Inventory tab, drawn with the pack textures.",
        "Tasty Treats pack",
        accent=(WARM_ORANGE_L, WARM_CREAM_LT),
        badge_fill=WARM_PANEL_DK,
        badge_text=WARM_CREAM_LT,
        subtitle_color=WARM_CREAM_SH,
    )


# ---------------------------------------------------------------------------
# Rank badges: ranks:ui bitmap font (12 rank pills for TAB and LuckPerms)
# ---------------------------------------------------------------------------
RANKS_NS = PACK / "assets" / "ranks"
RANKS_FONT_TEX = RANKS_NS / "textures" / "font"
RANKS_FONT_DIR = RANKS_NS / "font"
RANK_BADGE_H = 9
RANK_BADGE_ASCENT = 8

# (TAB/LuckPerms group id, badge text, base colour, code point, texture name)
RANK_BADGES: list[tuple[str, str, str, int, str]] = [
    ("media", "MEDIA", "#E8307F", 0xE100, "media"),
    ("manager", "MANAGER", "#7A3FD1", 0xE101, "manager"),
    ("owner", "OWNER", "#C62828", 0xE102, "owner"),
    ("co_owner", "CO-OWNER", "#E06A1F", 0xE103, "co_owner"),
    ("developer", "DEVELOPER", "#2F8FE8", 0xE104, "developer"),
    ("head_developer", "HEAD DEVELOPER", "#1D4FB8", 0xE105, "head_developer"),
    ("head_admin", "HEAD ADMIN", "#9B2FD6", 0xE106, "head_admin"),
    ("admin", "ADMIN", "#C2388F", 0xE107, "admin"),
    ("helper", "HELPER", "#17A398", 0xE108, "helper"),
    ("head_builder", "HEAD BUILDER", "#1E7A46", 0xE109, "head_builder"),
    ("builder", "BUILDER", "#43A047", 0xE10A, "builder"),
    ("default", "MEMBER", "#80848C", 0xE10B, "member"),
]

# 5x7 pixel font for the badge labels. Every label uses only A-Z, space and '-'.
RANK_FONT_5X7: dict[str, list[str]] = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01111", "10000", "10000", "10000", "10000", "10000", "01111"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01111", "10000", "10000", "10111", "10001", "10001", "01111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "J": ["00111", "00010", "00010", "00010", "10010", "10010", "01100"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10001", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "W": ["10001", "10001", "10001", "10001", "10101", "11011", "10001"],
    "X": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    "-": ["00000", "00000", "00000", "11111", "00000", "00000", "00000"],
    " ": ["00000", "00000", "00000", "00000", "00000", "00000", "00000"],
}


def rank_text_width(text: str) -> int:
    """Pixel width of 5x7 badge text with a 1 px gap between characters."""
    return len(text) * 6 - 1


def make_rank_badge(text: str, hex_code: str) -> Image.Image:
    """Draws one 9 px rounded rank pill with white 5x7 text, a dark outline and edge shading.

    At ascent 8 the glyph top is y - 1 and its bottom is y + 8 (for text top y),
    so the badge fits a 9 px tab-list row and the 10 px nametag background box
    (y - 1 to y + 9) without overlapping the next row.
    """
    base = c(hex_code)
    white = c("#FFFFFF")
    dark = c("#120E18")
    outline = ui_mix(base, dark, 0.68)
    top_edge = ui_mix(base, white, 0.20)
    left_edge = ui_mix(base, white, 0.10)
    right_edge = ui_mix(base, dark, 0.14)
    bottom_edge = ui_mix(base, dark, 0.26)
    w = rank_text_width(text) + 12
    h = RANK_BADGE_H
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    px = img.load()

    def put(x: int, y: int, color: Color) -> None:
        if 0 <= x < w and 0 <= y < h:
            px[x, y] = color

    # Rounded pixel capsule: 1 px outline, corners cut one step on each side,
    # a lighter inner top edge and a darker inner bottom edge.
    for y in range(h):
        for x in range(w):
            if y in (0, h - 1):
                if 2 <= x <= w - 3:
                    put(x, y, outline)
                continue
            if y in (1, h - 2):
                if x in (1, w - 2):
                    put(x, y, outline)
                elif 2 <= x <= w - 3:
                    put(x, y, top_edge if y == 1 else bottom_edge)
                continue
            if x in (0, w - 1):
                put(x, y, outline)
            elif x == 1:
                put(x, y, left_edge)
            elif x == w - 2:
                put(x, y, right_edge)
            else:
                put(x, y, base)

    # 5x7 white text, one pixel inside the top and bottom outline (rows 1..7).
    cursor = 6
    for ch in text:
        glyph = RANK_FONT_5X7[ch]
        for gy, row in enumerate(glyph):
            for gx, bit in enumerate(row):
                if bit == "1":
                    put(cursor + gx, 1 + gy, white)
        cursor += 6
    return img


def write_rank_font_assets() -> dict[str, tuple[str, str, int, Image.Image]]:
    """Writes the 12 badge PNGs and ranks:ui font; returns id -> (text, hex, cp, image)."""
    RANKS_FONT_TEX.mkdir(parents=True, exist_ok=True)
    RANKS_FONT_DIR.mkdir(parents=True, exist_ok=True)
    badges: dict[str, tuple[str, str, int, Image.Image]] = {}
    providers = []
    seen_cps: set[int] = set()
    for group, label, hex_code, cp, tex_name in RANK_BADGES:
        assert all(ch in RANK_FONT_5X7 for ch in label), f"unsupported badge character in {label!r}"
        assert cp not in seen_cps and 0xE000 <= cp <= 0xF8FF, f"bad code point U+{cp:04X}"
        seen_cps.add(cp)
        image = make_rank_badge(label, hex_code)
        assert image.height == RANK_BADGE_H and 0 < RANK_BADGE_ASCENT <= image.height
        image.save(RANKS_FONT_TEX / f"{tex_name}.png")
        badges[group] = (label, hex_code, cp, image)
        providers.append({
            "type": "bitmap",
            "file": f"ranks:font/{tex_name}.png",
            "ascent": RANK_BADGE_ASCENT,
            "height": RANK_BADGE_H,
            "chars": [chr(cp)],
        })
    font = {"providers": providers}
    (RANKS_FONT_DIR / "ui.json").write_text(json.dumps(font, indent=2) + "\n", encoding="utf-8")
    return badges


def make_rank_badge_preview(badges: dict[str, tuple[str, str, int, Image.Image]]) -> Image.Image:
    """README mock-up: all 12 badges, a nametag row and a tab list row."""
    W, H = 1120, 800
    img = Image.new("RGBA", (W, H), c("#0F1720"))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line((0, y, W, y), fill=(int(12 + 8 * t), int(22 + 10 * t), int(30 + 12 * t), 255))
    font_dir = Path(__file__).resolve().parent / "fonts"
    try:
        title_font = ImageFont.truetype(str(font_dir / "PressStart2P-Regular.ttf"), 22)
        head_font = ImageFont.truetype(str(font_dir / "PressStart2P-Regular.ttf"), 12)
        name_font = ImageFont.truetype(str(font_dir / "PressStart2P-Regular.ttf"), 11)
        text_font = ImageFont.truetype(str(font_dir / "VT323-Regular.ttf"), 26)
        small_font = ImageFont.truetype(str(font_dir / "VT323-Regular.ttf"), 19)
    except OSError:
        title_font = head_font = name_font = text_font = small_font = ImageFont.load_default()

    d.text((34, 24), "RANK BADGES", font=title_font, fill=c("#FFD66B"))
    d.text((36, 62), "One resource pack, twelve rank pills for TAB and LuckPerms - font ranks:ui", font=text_font, fill=c("#B9D6CF"))
    badge_text = "12 RANKS - 1 PACK"
    bb = d.textbbox((0, 0), badge_text, font=head_font)
    bw_text = bb[2] - bb[0]
    d.rounded_rectangle((1088 - bw_text - 32, 26, 1088, 62), radius=8, fill=c("#172A30"), outline=c("#3C6A62"), width=2)
    d.text((1088 - bw_text - 16, 36), badge_text, font=head_font, fill=c("#EAF4F1"))

    # --- Left: all 12 badges at 2x with rank ids, code points and colours ---
    d.rounded_rectangle((28, 104, 704, 768), radius=14, fill=c("#111E26"), outline=c("#3C6A62"), width=2)
    d.text((48, 118), "ALL BADGES - 2x", font=head_font, fill=c("#FFD66B"))
    for i, (group, _label, hex_code, cp, tex_name) in enumerate(RANK_BADGES):
        x, y = 52, 154 + i * 50
        badge = badges[group][3]
        img.alpha_composite(badge.resize((badge.width * 2, badge.height * 2), Image.Resampling.NEAREST), (x, y))
        d.text((284, y - 4), group, font=text_font, fill=c("#EAF4F1"))
        d.text((284, y + 19), f"{tex_name.upper()}  U+{cp:04X}  {hex_code}", font=small_font, fill=c("#8FB3AC"))

    # --- Right top: nametag look (badge + name on a dark translucent plate) ---
    d.rounded_rectangle((720, 104, 1092, 452), radius=14, fill=c("#111E26"), outline=c("#3C6A62"), width=2)
    d.text((740, 118), "NAMETAG LOOK - 2x", font=head_font, fill=c("#FFD66B"))
    sx0, sy0, sx1, sy1 = 740, 152, 1072, 424
    for y in range(sy0, sy1 + 1):
        if y < 328:
            t = (y - sy0) / (328 - sy0)
            col = (int(72 + 34 * t), int(134 + 36 * t), int(190 + 20 * t), 255)
        elif y < 392:
            col = c("#2E6E4B") if (y - 328) % 12 < 8 else c("#3D8459")
        else:
            col = c("#3A2A2C") if (y - 392) % 10 < 6 else c("#4A3436")
        d.line((sx0, y, sx1, y), fill=col)
    d.rectangle((sx0, sy0, sx1, sy1), outline=c("#294A44"), width=2)
    samples = [("media", "33undee", 174), ("owner", "Steve", 246), ("default", "Jamie", 318)]
    plates = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pd = ImageDraw.Draw(plates)
    placed = []
    for group, player, y in samples:
        badge = badges[group][3]
        bw, bh = badge.width * 2, badge.height * 2
        text_w = int(round(name_font.getlength(player)))
        plate_w = bw + 10 + text_w + 16
        x0 = 754
        if x0 + plate_w > sx1 - 6:
            x0 = sx1 - 6 - plate_w
        pd.rectangle((x0, y - 1, x0 + plate_w, y + bh + 1), fill=(0, 0, 0, 105))
        placed.append((group, player, y, x0, bw, bh))
    img.alpha_composite(plates)
    for group, player, y, x0, bw, bh in placed:
        badge = badges[group][3]
        img.alpha_composite(badge.resize((bw, bh), Image.Resampling.NEAREST), (x0 + 6, y))
        nx = x0 + 6 + bw + 10
        d.text((nx + 1, y + 10), player, font=name_font, fill=c("#111111"))
        d.text((nx, y + 9), player, font=name_font, fill=c("#FFFFFF"))
    d.text((740, 428), "Badge + space + name, in tab and nametag.", font=small_font, fill=c("#8FB3AC"))

    # --- Right bottom: tab list look ---
    d.rounded_rectangle((720, 468, 1092, 768), radius=14, fill=c("#111E26"), outline=c("#3C6A62"), width=2)
    d.text((740, 482), "TAB LIST LOOK - 2x", font=head_font, fill=c("#FFD66B"))
    rows = [("media", "33undee", "21 ms"), ("helper", "Alex", "34 ms"), ("builder", "Jamie", "48 ms"), ("default", "DOH_OF_EVIL", "67 ms")]
    for i, (group, player, ping) in enumerate(rows):
        y = 516 + i * 58
        if i % 2 == 0:
            d.rectangle((738, y - 4, 1074, y + 32), fill=c("#16282F"))
        badge = badges[group][3]
        img.alpha_composite(badge.resize((badge.width * 2, badge.height * 2), Image.Resampling.NEAREST), (750, y))
        nx = 750 + badge.width * 2 + 12
        d.text((nx, y + 3), player, font=text_font, fill=c("#FFFFFF"))
        pw = int(round(small_font.getlength(ping)))
        d.text((1068 - pw, y + 8), ping, font=small_font, fill=c("#6FE7FF"))
    return img


def main() -> None:
    ITEM_DIR.mkdir(parents=True, exist_ok=True)
    DOCS.mkdir(parents=True, exist_ok=True)
    sprites = {
        "burger": sonion_texture("burger"),
        "orange_juice": make_orange_juice(),
        "grilled_cheese": make_grilled_cheese(),
        "mozzarella_sticks": make_mozzarella_sticks(),
        "block_of_cheese": make_block_of_cheese(),
        "cheese_helmet": make_cheese_helmet(),
        "cheese_chestplate": make_cheese_chestplate(),
        "cheese_leggings": make_cheese_leggings(),
        "cheese_boots": make_cheese_boots(),
    }
    for name, sprite in sprites.items():
        sprite.save(ITEM_DIR / f"{name}.png")
    dishes = {dish_id: sonion_texture(source) for dish_id, source in SONION_DISH_TEXTURES.items()}
    for name, sprite in dishes.items():
        sprite.save(ITEM_DIR / f"{name}.png")
    pan_item = make_pan_top_view()
    write_food_item_assets()
    oven_textures, pan_textures = make_sonion_cookware()
    write_cookware_assets(oven_textures, pan_textures)
    humanoid, leggings = make_cheese_worn_textures()
    EQUIP_DIR = PACK / "assets" / "foodpack" / "textures" / "entity" / "equipment"
    (EQUIP_DIR / "humanoid").mkdir(parents=True, exist_ok=True)
    (EQUIP_DIR / "humanoid_leggings").mkdir(parents=True, exist_ok=True)
    humanoid.save(EQUIP_DIR / "humanoid" / "cheese.png")
    leggings.save(EQUIP_DIR / "humanoid_leggings" / "cheese.png")
    write_cheese_equipment_json()
    GUI_CONTAINER_DIR.mkdir(parents=True, exist_ok=True)
    generic_chest = make_generic_chest_texture()
    generic_chest.save(GUI_CONTAINER_DIR / "generic_54.png")
    tiles = make_menu_tiles()
    write_menu_tiles(tiles)
    write_layered_ui_assets(tiles, oven_textures, pan_item)
    write_cheese_block_assets(make_cheese_block_textures())
    icon = make_icon(sprites)
    icon.save(PACK / "pack.png")
    preview = make_preview(sprites)
    preview.save(DOCS / "preview.png")
    gui_preview = make_gui_preview(tiles, sprites, dishes, pan_item, oven_textures, generic_chest)
    gui_preview.save(DOCS / "gui_preview.png")
    make_cook_menu_preview(tiles, sprites, dishes, oven_textures, pan_item, generic_chest).save(DOCS / "cook_menu_preview.png")
    make_recipe_book_preview(tiles, dishes, generic_chest).save(DOCS / "recipe_book_preview.png")
    logo, divider, icons, sidebar_bg = write_sonion_font_assets()
    hud = make_sonion_hud_textures()
    inv = make_sonion_inventory_textures()
    make_sonion_scoreboard_preview(logo, divider, icons, sidebar_bg).save(DOCS / "sonion_scoreboard_preview.png")
    make_sonion_hotbar_preview(sprites, hud).save(DOCS / "sonion_hotbar_preview.png")
    make_sonion_crosshair_preview(hud).save(DOCS / "sonion_crosshair_preview.png")
    rank_badges = write_rank_font_assets()
    make_sonion_tablist_preview(logo, icons, rank_badges).save(DOCS / "sonion_tablist_preview.png")
    make_sonion_inventory_preview(sprites, inv).save(DOCS / "sonion_inventory_preview.png")
    make_cooking_preview(dishes, pan_item, oven_textures).save(DOCS / "cooking_preview.png")
    make_rank_badge_preview(rank_badges).save(DOCS / "rank_badges_preview.png")
    print("Wrote textures, 14 cooked dish sprites, SonionCooking cookware models and textures, food item assets, worn armor layers, equipment asset, warm brown/cream menu tiles, generic_54 chest texture, placed cheese models, pack icon, previews, cooking menu and Recipe Book mock-ups, Sonion font glyphs, HUD sprites, warm inventory GUIs, Sonion mock-ups, 12 rank badges (ranks:ui font) and rank badge mock-up.")


if __name__ == "__main__":
    main()
