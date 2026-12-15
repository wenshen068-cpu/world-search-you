"""Render the I-1b MP4 from the full-song frame numbers."""
from bisect import bisect_right
from functools import lru_cache
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess

import numpy as np
from PIL import Image, ImageDraw

from engine.timeline import ROOT, Timeline
from engine.print_ui import (
    FPS, PALETTES, SIZE, clamp, ease, font, progress_bar, rect, reveal, shift, ui_tick,
)

P = ROOT / "production"
AS = P / "assets/carbon"
import art, plates
FIRST, LAST = 209, 430
T = Timeline()
M = json.loads((ROOT / T.config["source"]).read_text(encoding="utf8"))
PRIOR_TEXT = next(item["text"] for item in M["priors"] if item["id"] == "P2")
C = PALETTES["day"]
INK, PAPER, PURPLE, GOLD = (C[key] for key in ("text", "bg", "meHot", "me"))
DESKTOP, GRID, SHADOW = "#E2DDD3", "#D2CCC0", "#C8C3B8"
BRIGHT, SLOT = "#F8F6F2", "#E5E1D8"
LEFT, RIGHT = (32, 44, 792, 624), (816, 44, 1248, 624)
QUERY = (48, 102, 775, 154)
SEARCH = (579, 105, 769, 150)
ACCEPT, REJECT = (269, 516, 489, 566), (503, 516, 755, 566)
CACHE_MISS, MIRROR_MISS = 252, 255
REJECT_FRAME, DISCONNECT_FRAME = 322, 332
ACTIVE_TEXT = "ACTIVE // world.search(you); // 0 RESULTS"
RESULT = (48, 222, 775, 603)
CARD = (50, 219, 775, 593)
QUERY_START = 385
QUERY_COL = QUERY_START + round(font("mono", 40).getlength("you")) + 4
PRIOR_WIDTH = round(font("mono", 22).getlength(PRIOR_TEXT))
PRIOR_X = 1248 - PRIOR_WIDTH - 4
MASK_BOX = (244, 306, 397, 332)
IDLE_PORTRAIT = AS / "carbon_idle.png"
BEATS = (229, 242, 255)
KICKS = (216, 229, 242, 255, 268, 281, 294, 307, 321, 334, 347, 360, 373, 386, 399, 412, 425)
LEFT_OPEN, RIGHT_OPEN, FOCUS_FRAME = 213, 215, 220


@lru_cache(maxsize=2)
def portrait(path):
    with Image.open(path) as source:
        image = source.convert("RGBA")
    image.thumbnail((180, 266), Image.Resampling.LANCZOS)
    return image


def nod_offset_y(f):
    """One 5px nod, back at rest on F0282."""
    return {275: 1, 276: 3, 277: 5, 278: 5, 279: 4, 280: 2, 281: 1}.get(f, 0)


def text(draw, x, y, value, size=20, color=INK, spacing=0, *, weight=0):
    face = font("mono", size)
    if not spacing:
        draw.text((x, y), value, font=face, anchor="lm", fill=color, stroke_width=weight)
        return
    advance = face.getlength("M") + spacing
    for i, char in enumerate(value):
        draw.text((x + round(i * advance), y), char, font=face, anchor="lm", fill=color)


def out_cubic(t):
    return 1 - (1 - clamp(t)) ** 3


def out_back(t):
    offset = clamp(t) - 1
    return 1 + 2.70158 * offset ** 3 + 1.70158 * offset ** 2


def kick_index(f):
    return bisect_right(KICKS, f) - 1


def kick_age(f):
    i = kick_index(f)
    return f - KICKS[i] if i >= 0 else 13


def relay_age(f, first, end):
    return kick_age(f) if first <= f < end else 13


def outline_pulse(draw, box, age, color=PURPLE):
    if age >= 3:
        return
    offset = (2, -2, 1)[age]
    x0, y0, x1, y1 = box
    rect(draw, (x0 - offset, y0 - offset, x1 + offset, y1 + offset),
         outline=color if age != 1 else GOLD, width=3 if age == 0 else 1)


def status_point(draw, x, y, age, resting=None):
    radius = (5, 2, 4)[age] if age < 3 else 3
    rect(draw, (x - radius, y - radius, x + radius, y + radius),
         fill=(PURPLE if age != 1 else GOLD) if age < 3 else resting,
         outline=C["mute"] if age >= 3 and resting is None else None)


def kick_envelope(f):
    return (1 - kick_age(f) / 13) ** 1.65


def dots(draw, box, color):
    x0, y0, x1, y1 = box
    for y in range(y0, y1 - 1, 6):
        for x in range(x0, x1 - 1, 6):
            draw.ellipse((x, y, x + 1, y + 1), fill=color)


def precision_frame(draw, box, fill):
    x0, y0, x1, y1 = box
    rect(draw, box, fill=fill, outline=INK, width=2)
    rect(draw, (x0 + 4, y0 + 4, x1 - 4, y1 - 4), outline=C["line"])
    for x in (x0 + 5, x1 - 9):
        for y in (y0 + 5, y1 - 9):
            rect(draw, (x, y, x + 4, y + 4), fill=INK)
            dx = 1 if x == x0 + 5 else -1
            dy = 1 if y == y0 + 5 else -1
            draw.line((x + 7 * dx, y + 3 * dy, x + 3 * dx, y + 7 * dy), C["line"])


def window(draw, box, title, redirected=False):
    x0, y0, x1, y1 = box
    rect(draw, shift(box, 5, 5), fill=SHADOW)
    rect(draw, box, fill=PAPER, outline=INK, width=2)
    title_ink = INK if redirected else PAPER
    rect(draw, (x0, y0, x1, y0 + 32), fill=PURPLE if redirected else INK)
    dot_start = x1 - (115 if box == LEFT else 209)
    dots(draw, (dot_start, y0 + 4, x1 - 100, y0 + 29), "#8058CC" if redirected else "#484C58")
    if box == LEFT:
        text(draw, 432, y0 + 16, "GRID: 40PX", 16, title_ink)
        text(draw, 552, y0 + 16, "SYNC: 138.5", 16, title_ink)
    # Window controls use the same geometry on both title bars.
    for i in range(3):
        x, y = x1 - 88 + i * 26, y0 + 7
        rect(draw, (x, y, x + 20, y + 18), outline=title_ink)
        if i == 0:
            draw.line((x + 5, y + 12, x + 14, y + 12), title_ink)
        elif i == 1:
            rect(draw, (x + 5, y + 4, x + 15, y + 13), outline=title_ink)
        else:
            draw.line((x + 6, y + 5, x + 13, y + 12), title_ink)
            draw.line((x + 13, y + 5, x + 6, y + 12), title_ink)
    text(draw, x0 + 13, y0 + 16, title, 20, title_ink)


@lru_cache(maxsize=1)
def desktop():
    image = Image.new("RGB", SIZE, DESKTOP)
    draw = ImageDraw.Draw(image)
    for x in range(0, SIZE[0], 40):
        draw.line((x, 0, x, 673), GRID)
    for y in range(0, 674, 40):
        draw.line((0, y, 1279, y), GRID)
    for x in range(32, 1249, 8):
        length = 6 if (x - 32) % 40 == 0 else 3
        draw.line((x, 29, x, 29 + length), "#C9C4BA")
    for y in range(44, 625, 8):
        length = 6 if (y - 44) % 40 == 0 else 3
        draw.line((24 - length, y, 24, y), "#C9C4BA")
    for x in range(10, 1270, 13):
        for y in (8, 666):
            draw.line((x, y, min(1269, x + 6), y), "#CEC8BC")
    for y in range(8, 667, 13):
        for x in (9, 1270):
            draw.line((x, y, x, min(666, y + 6)), "#CEC8BC")
    # Coordinate texture is decorative. The OS labels use the readable text tier.
    for y, field in ((644, "0x02C0 / 0x001E"), (661, "0x07D0 / 0x04E0")):
        text(draw, 36, y, field, 14, "#AEA99F")
    return image


def register_targets(draw, f):
    age = relay_age(f, FIRST, 229)
    radius = (9, 5, 7)[min(2, age)]
    ink = "#8D74C0" if age == 0 else "#B39452" if age == 1 else "#AAA497"
    for x in (18, 1261):
        for y in (19, 655):
            draw.ellipse((x - radius, y - radius, x + radius, y + radius), outline=ink)
            draw.line((x - 8, y, x + 8, y), ink)
            draw.line((x, y - 8, x, y + 8), ink)


def mounting(draw, f):
    if not 210 <= f <= 212:
        return
    x0, y0, x1, y1 = box = (443, 322, 837, 390)
    if f == 210:
        rect(draw, shift(box, -2, -1), outline=PURPLE, width=2)
        rect(draw, shift(box, 2, 1), outline=GOLD, width=2)
    rect(draw, box, fill=PAPER, outline=C["line"])
    for x, dx in ((x0, 1), (x1 - 1, -1)):
        for y, dy in ((y0, 1), (y1 - 1, -1)):
            draw.line(((x + 16 * dx, y), (x, y), (x, y + 16 * dy)), INK, 2)
    text(draw, 484, 356, "[ MOUNTING // SEARCH_OS ]", 22)
    draw.line((627, 311, 653, 311), C["mute"])
    draw.line((640, 304, 640, 318), C["mute"])


@lru_cache(maxsize=2)
def windows(redirected):
    image = Image.new("RGBA", SIZE)
    draw = ImageDraw.Draw(image)
    title = "SEARCH_OS // 307_REDIRECT" if redirected else "SEARCH_OS // 01"
    window(draw, LEFT, title, redirected)
    window(draw, RIGHT, "ROUTE_TRACE // 01")
    return image


def opening_windows(scene, f):
    if f >= RIGHT_OPEN:
        return scene
    image = Image.new("RGBA", SIZE)
    if f >= LEFT_OPEN:
        x0, y0, x1, y1 = LEFT
        crop = scene.crop((x0, y0, x1 + 5, y1 + 5))
        image.paste(crop, (x0, y0))
    return image


def mounting_frames(draw, f):
    for box, start in ((LEFT, LEFT_OPEN), (RIGHT, RIGHT_OPEN)):
        if f < start:
            continue
        age = relay_age(f, FIRST, 229)
        if age == 0:
            rect(draw, shift(box, 2, 2), outline=GOLD)
        outline_pulse(draw, box, age)
        x0, y0, x1, y1 = box
        offset = (2, -2, 1)[age] if age < 3 else 0
        for x, dx in ((x0 + 6, 1), (x1 - 6, -1)):
            for y, dy in ((y0 + 34, 1), (y1 - 6, -1)):
                x1_mark, y1_mark = x - dx * offset, y - dy * offset
                draw.line((x1_mark, y1_mark + 7 * dy, x1_mark + 7 * dx, y1_mark),
                          PURPLE if age == 0 else GOLD if age == 1 else C["line"],
                          2 if age == 0 else 1)


@lru_cache(maxsize=1)
def grain():
    rng = np.random.default_rng(307)
    noise = rng.integers(-4, 5, (SIZE[1], SIZE[0]), dtype=np.int16)
    noise[1::6] -= 1
    return noise[:, :, None]


def paper_finish(image):
    pixels = np.asarray(image, dtype=np.int16)
    return Image.fromarray(np.clip(pixels + grain(), 1, 255).astype("uint8"))


def mechanical_key(draw, box, fill, pressed=False):
    if not pressed:
        rect(draw, shift(box, 3, 3), fill=INK)
    face = shift(box, 3, 3) if pressed else box
    x0, y0, x1, _ = face
    rect(draw, face, fill=fill, outline=INK, width=2)
    draw.line((x0 + 3, y0 + 2, x1 - 4, y0 + 2), INK if pressed else BRIGHT)
    return face


def press_key(draw, box, value, fill, pressed=False, *, enter=False):
    mechanical_key(draw, box, fill, pressed)
    x0, y0, x1, y1 = box
    mid = (y0 + y1) // 2
    text(draw, x0 + 15, mid, value, 20, C["sub"] if fill == SLOT else INK)
    if enter:
        x = x0 + 124
        draw.line([(x + 15, mid - 7), (x + 15, mid + 4), (x, mid + 4)], INK, 2)
        draw.line([(x + 5, mid - 1), (x, mid + 4), (x + 5, mid + 9)], INK, 2)
        text(draw, x1 - 31, mid, "]")


def taskbar(draw, clock, f):
    rect(draw, (0, 674, 1280, 720), fill=INK)
    draw.line((0, 674, 1279, 674), PURPLE if 265 <= f < 370 else C["sub"], 2)
    age = kick_age(f)
    if age < 5:
        x = 24 + 288 * age
        color = "#8C919B" if f >= 373 else GOLD if kick_index(f) % 2 else PURPLE
        rect(draw, (x, 674, x + 48, 676), fill=color)
    badge = (24, 681, 131, 712)
    mechanical_key(draw, badge, "#FBD779" if f == RIGHT_OPEN else GOLD)
    if f == RIGHT_OPEN:
        rect(draw, (22, 679, 134, 715), outline=PURPLE, width=2)
    text(draw, 34, 696, "[", 18)
    draw.polygon(((52, 696), (58, 690), (64, 696), (58, 702)), outline=INK, width=2)
    text(draw, 70, 696, "OS ]", 18)

    rect(draw, (145, 681, 354, 712), fill=BRIGHT)
    rect(draw, (145, 709, 354, 712), fill=PURPLE)
    rect(draw, (173, 692, 181, 700), fill=INK)
    text(draw, 156, 695, "[   SEARCH_OS ]", 18)
    rect(draw, (368, 681, 586, 712), fill="#3D424F")
    rect(draw, (396, 692, 404, 700), outline=PAPER)
    text(draw, 379, 696, "[   ROUTE_TRACE ]", 18, PAPER)
    text(draw, 614, 696, "CASSIE WEI / YAMATO KASAI", 16, "#A4AED6")

    # The EQ lives outside the network tray so the time stays in the same position.
    envelope = kick_envelope(f) * (.3 if f >= 373 else 1)
    for i, gain in enumerate((.62, .88, 1, .80, .53, .37)):
        x = 867 + 8 * i
        height = max(2, round(14 * envelope * gain))
        rect(draw, (x, 704 - height, x + 5, 704),
             fill=PAPER if (i + kick_index(f)) % 3 == 0 else PURPLE)

    rect(draw, (924, 681, 1250, 713), fill="#161F3A", outline="#3A4880")
    rect(draw, (938, 693, 945, 700), fill="#475475")
    text(draw, 954, 697, "NET: 0", 18, PAPER)
    draw.line((1033, 686, 1033, 708), "#3A4880")
    clock_ink = "#F8F4EE"
    if f < 370 or ui_tick(f) % 12 < 6:
        text(draw, 1048, 697, clock, 20, clock_ink)
    else:
        text(draw, 1048, 697, clock.replace(":", " "), 20, clock_ink)
        advance = font("mono", 20).getlength("0")
        for i, char in enumerate(clock):
            if char == ":":
                text(draw, 1048 + round(i * advance), 697, char, 20, "#8C98B9")


def focus_marks(draw, f):
    center = 421
    spread = 90 * out_cubic((f - FOCUS_FRAME + 1) / 4)
    spread -= 35 * out_back((f - 246) / 10)
    height = round(17 * out_cubic((f - FOCUS_FRAME + 1) / 4))
    age = relay_age(f, 229, 265)
    pulse = (2, -2, 1)[age] if age < 3 else 0
    offsets = ((-3, PURPLE), (3, GOLD)) if 255 <= f <= 256 else ()
    for offset, color in (*offsets, (0, PURPLE)):
        for symbol, side in (("(", -1), (")", 1)):
            x = round(center + side * spread) + offset
            text(draw, x - 12 + side * pulse, 126, symbol, 40, color)
            edge = x + side * (15 + pulse)
            inward = edge - side * 7
            draw.line([(inward, 127 - height), (edge, 127 - height), (edge, 127 + height),
                       (inward, 127 + height)], color, 2)


def search_ui(draw, f, typed):
    active = f >= FOCUS_FRAME
    rect(draw, QUERY, fill=BRIGHT if active else "#E6E2D9",
         outline=INK if active else C["line"], width=2)
    rect(draw, (49, 103, 180, 153), fill=INK if active else "#DFDBD2")
    draw.line((180, 104, 180, 151), INK, 2)
    selector_ink = PAPER if active else INK
    text(draw, 60, 127, "[ world.", 18, selector_ink)
    draw.polygon(((145, 124), (155, 124), (150, 131)),
                 outline=selector_ink, width=2)
    text(draw, 163, 127, "]", 18, selector_ink)
    text(draw, 208, 127, "search", 27, INK if active else "#8C919B")
    if active:
        focus_marks(draw, f)
        text(draw, QUERY_START, 127, typed, 40, weight=1)
        if f < 260 or f >= 419:
            x = QUERY_START + round(font("mono", 40).getlength(typed)) + 4
            color = INK if f < 375 else C["mute"]
            draw.line((x, 109, x, 145), color, 2)
            if 229 <= f < BEATS[1]:
                ghost = "#A8ACB5" if f < 232 else "#D9D8D7"
                text(draw, x + 7, 128, "Ar", 16, ghost)
                for i in range(3):
                    left = x + 30 + 8 * i
                    rect(draw, (left, 122, left + 6, 134), fill=ghost)
    fill = GOLD if 256 <= f < 265 else BRIGHT if active else SLOT
    press_key(draw, SEARCH, "[ SEARCH", fill, 260 <= f < 265, enter=True)
    age = relay_age(f, 229, 265)
    outline_pulse(draw, QUERY, age)
    outline_pulse(draw, SEARCH, age)
    if age < 3:
        y = QUERY[3] + (2, -2, 1)[age]
        draw.line((QUERY[0] + 5, y, SEARCH[0] - 7, y), PURPLE, 2)

    x = 48
    for value in ("[ SCOPE: ALL ]", "[ INDEX: LOCAL ]", "[ CACHE: CHECK ]",
                  "[ GROUNDING: 0_SOURCES ]"):
        width = round(font("mono", 16).getlength(value)) + 4
        rect(draw, (x, 175, x + width, 205), fill=SLOT, outline=C["line"])
        text(draw, x + 2, 190, value, 16)
        x += width + 3


@lru_cache(maxsize=5)
def watermark_mask(value):
    mask = Image.new("L", (695, 170))
    draw = ImageDraw.Draw(mask)
    size = 152 if value != "NONE" else 163
    draw.text((14, 83), value, font=font("mono", size), anchor="lm",
              fill=0, stroke_width=1, stroke_fill=23)
    if value == "NONE":
        mask = mask.transform(mask.size, Image.Transform.AFFINE, (1, .22, -34, 0, 1, 0),
                              resample=Image.Resampling.NEAREST)
    return mask


def watermark(image, f, typed):
    if f < FOCUS_FRAME or 265 <= f < 370:
        return
    value = "NONE" if f >= 370 else f"( {typed.upper()} )"
    x = 72 if value == "NONE" else 65 + 2 * (len(typed) % 2)
    image.paste(INK, (x, 425), watermark_mask(value))


def masked_id(draw, f, top):
    dy = top - 278
    box = shift(MASK_BOX, dy=dy)
    rect(draw, box, fill=INK)
    x0, y0, x1, y1 = box
    mid = (y0 + y1) // 2
    text(draw, x0 + 6, mid, "[", 20, PAPER)
    text(draw, x1 - 18, mid, "]", 20, PAPER)
    exposed = 244 <= f < CACHE_MISS
    for i in range(5):
        if exposed and i < 2:
            continue
        x = x0 + 25 + i * 20
        color = (PURPLE if (ui_tick(f) + i) % 3 else "#8058CC") if exposed else PAPER
        height = 12 + 3 * (ui_tick(f) % 2) if exposed else 13
        rect(draw, (x, mid - height // 2, x + 17, mid + (height + 1) // 2), fill=color)
    if exposed:
        if f < 246:
            text(draw, x0 + 23, mid - 1, "Ar", 20, PURPLE)
            text(draw, x0 + 27, mid + 1, "Ar", 20, GOLD)
        text(draw, x0 + 25, mid, "Ar", 20, PAPER)
        rect(draw, (403, y0, 537, y1), fill=PURPLE)
        text(draw, 410, mid, "[ MASKED_ID ]", 16)
    if 242 <= f <= 247:
        x = x0 + 2 + round((x1 - x0 - 5) * (f - 242) / 5)
        draw.line((x, y0 + 1, x, y1 - 2), PURPLE, 2)


def suggestions(draw, f):
    text(draw, 66, 249, "SEARCH SUGGESTIONS", 20)
    text(draw, 578, 249, "MATCH / INDEX", 18, C["mute"])
    for i, (name, miss) in enumerate((("01 LOCAL_CACHE", CACHE_MISS), ("02 MIRROR_NODE", MIRROR_MISS))):
        start = 220 + 3 * i
        if f < start:
            continue
        top = 278 + i * 98
        highlight = i == 0 and 242 <= f < CACHE_MISS
        rect(draw, (65, top, 755, top + 82), fill=BRIGHT,
             outline=PURPLE if highlight else C["line"], width=2)
        if highlight:
            rect(draw, (65, top, 69, top + 82), fill=PURPLE)
        text(draw, 81, top + 41, name, 18)
        if i == 0:
            masked_id(draw, f, top)
        progress = clamp((ui_tick(f) - ui_tick(229 + 13 * i)) / 9)
        progress_bar(draw, (552, top + 28, 642, top + 54), C, progress, segments=8)
        text(draw, 665, top + 41, "MISS" if f >= miss else "CHECK", 18, C["mute"], 1)


def empty_receipt(image, draw, f):
    receipt = (65, 283, 755, 400)
    closed_fill = "#D8D6D3"
    precision_frame(draw, receipt, closed_fill)
    watermark(image, f, "")
    text(draw, 65, 253, "SEARCH RECEIPT / EMPTY_INDEX", 20)
    for x in range(86, 163, 11):
        draw.line((x, 334, x + 9, 322), C["mute"], 2)
    text(draw, 182, 331, "0 RESULTS", 40)
    text(draw, 86, 371, "// CACHE: NONE // MIRROR: NONE", 20)
    entry = "REDIRECT: gemini-4-carbon [REJECTED]"
    text(draw, 67, 429, entry, 18)
    width = round(font("mono", 18).getlength(entry))
    draw.line((67, 430, 67 + width, 430), C["mute"], 2)



def tooltip(card, f):
    fold = min(clamp((f - 277) / 3), clamp((305 - f) / 2))
    if not fold:
        return
    image = Image.new("RGB", (370, 42), INK)
    draw = ImageDraw.Draw(image)
    text(draw, 14, 21, "SWITCH_MODEL (^", 20, PAPER)
    x = 14 + round(font("mono", 20).getlength("SWITCH_MODEL (^")) + 4
    draw.polygon([(x, 21), (x + 10, 10), (x + 20, 21), (x + 15, 21),
                  (x + 15, 31), (x + 5, 31), (x + 5, 21)], outline=PAPER, width=2)
    text(draw, x + 24, 21, "M)", 20, PAPER)
    h = max(1, round(42 * fold))
    top = (42 - h) // 2
    card.paste(image.crop((0, top, 370, top + h)), (389, 374 + top))


def redirect_actions(draw, f, tick):
    rejected = f >= REJECT_FRAME
    mechanical_key(draw, ACCEPT, "#D8D6D3" if rejected else INK)
    x0, y0, x1, y1 = ACCEPT
    cy = (y0 + y1) // 2
    color = C["sub"] if rejected else PAPER
    if not rejected:
        rect(draw, (x0 + 5, y0 + 5, x1 - 5, y1 - 5), outline=PURPLE)
    text(draw, x0 + 13, cy, "[ ACCEPT / CHAT", 18, color)
    x = x0 + 179
    draw.line([(x + 12, cy - 7), (x + 12, cy + 3), (x, cy + 3)], color, 2)
    draw.line([(x + 5, cy - 2), (x, cy + 3), (x + 5, cy + 8)], color, 2)
    text(draw, x0 + 202, cy, "]", 18, color)
    choice_age = relay_age(f, 294, 347)
    outline_pulse(draw, ACCEPT, choice_age)
    if f < DISCONNECT_FRAME:
        fill = GOLD if rejected else "#FAE5AC" if f >= REJECT_FRAME - 6 else BRIGHT
        impact = REJECT_FRAME <= f <= REJECT_FRAME + 2
        mechanical_key(draw, REJECT, INK if f == REJECT_FRAME else fill, rejected)
        text(draw, REJECT[0] + 14, (REJECT[1] + REJECT[3]) // 2, "[ REJECT_REDIRECT ]",
             18, PAPER if f == REJECT_FRAME else INK)
        outline_pulse(draw, REJECT, f - REJECT_FRAME if impact else choice_age)
        return
    x0, y0, x1, y1 = REJECT
    cutoff = relay_age(f, 347, 373)
    rect(draw, REJECT, fill=INK if cutoff == 0 else SLOT, outline=INK, width=2)
    text(draw, x0 + 12, y0 + 16, "DISCONNECTING...", 16, PAPER if cutoff == 0 else INK)
    outline_pulse(draw, REJECT, cutoff if f >= 347 else choice_age)
    count = min(9, tick + 1)
    for i in range(9):
        x = x0 + 13 + i * 25
        rect(draw, (x, y0 + 32, x + 20, y1 - 7), fill=PURPLE if i < count else C["line"])


def pose(f):
    return ('entry','idle','K01','K02','K03','K04','K05','idle')[bisect_right([268,285,288,290,293,295,299],f)]

@lru_cache(None)
def cards():
    raw=subprocess.check_output(['node',str(Path(__file__).with_name('card.cjs'))])
    size=724*724*4
    box=(65,242,261,565)
    a=Image.open(P/'art_fill_v4_1/23_CAR/CAR_card_v001.png').convert('RGBA').crop(box)
    t,n,e=[Image.frombytes('RGBA',(724,724),raw[i:i+size]).crop(box) for i in range(0,len(raw),size)]
    return dict(idle=a,entry=e,K01=a,K02=t,K03=n,K04=t,K05=a)

def modal_surface(image, f):
    """Clip the modal at its original top edge without resizing its contents."""
    if f >= 365:
        if f < 368:
            length = (725, 247, 1)[f - 365]
            x = (CARD[0] + CARD[2] - length) // 2
            draw = ImageDraw.Draw(image)
            rect(draw, (x, CARD[1], x + length, CARD[1] + 1), fill=PURPLE)
            if length > 1:
                rect(draw, (x, CARD[1] + 1, x + length, CARD[1] + 2), fill=INK)
        return
    x0, y0, x1, y1 = (34, 76, 790, 622)
    matte = image.crop((x0, y0, x1, y1))
    matte_ink = Image.new(matte.mode, matte.size, INK)
    tinted = Image.blend(matte, matte_ink, .15)
    screen = Image.new("1", matte.size)
    hatch = ImageDraw.Draw(screen)
    for x in range(-matte.height, matte.width, 5):
        hatch.line((x, matte.height - 1, x + matte.height - 1, 0), 1, 2)
    t = clamp((f - 355) / 9)
    close = 2 ** (10 * (t - 1)) if t else 0
    rise = round(matte.height * out_cubic((f - 264) / 8) * (1 - close))
    if rise:
        hatch.rectangle((0, rise, matte.width, matte.height), fill=0)
        matte.paste(tinted, (0, 0), screen)

    card = Image.new("RGBA", SIZE)
    draw = ImageDraw.Draw(card)
    tick = ui_tick(min(f, 354)) - ui_tick(DISCONNECT_FRAME)
    if 265 <= f <= 266:
        polarity = 1 if f == 265 else -1
        rect(draw, shift(CARD, -4 * polarity, -2), fill=PURPLE)
        rect(draw, shift(CARD, 4 * polarity, 2), fill=GOLD)
    sx0, sy0, sx1, _ = shift(CARD, 7, 7)
    rect(draw, (sx0, sy0, sx1, 595), fill=INK)
    precision_frame(draw, CARD, BRIGHT)
    art.bill(card,f)
    choice_age = relay_age(f, 294, 347)
    outline_pulse(draw, CARD, choice_age)
    for x, dx_corner in ((48, 1), (777, -1)):
        for y, dy_corner in ((217, 1), (595, -1)):
            draw.line([(x + 13 * dx_corner, y), (x, y), (x, y + 13 * dy_corner)],
                      PURPLE, 2)
    dots(draw, (711, 235, 764, 276), "#D8D4CB")
    dots(draw, (710, 543, 764, 580), "#D8D4CB")

    tile=cards()[pose(f)]
    card.alpha_composite(tile,(65,242))
    avatar=tile.crop((5,9,185,272))
    avatar_y=251

    text(draw, 271, 266, "STATUS: 307_SILENT_REDIRECT", 24)
    probe_age = relay_age(f, 265, 294)
    for x, label in ((278, "LOCAL_CACHE"), (508, "MIRROR_NODE")):
        status_point(draw, x, 290, probe_age)
        text(draw, x + 14, 290, f"{label} // MISS", 16, C["mute"])
    hover = 280 <= f <= 304
    rect(draw, (269, 309, 757, 365), fill=PURPLE if hover else SLOT, outline=INK, width=2)
    text(draw, 282, 337, "ENDPOINT: gemini-4-carbon // READY", 21)
    rect(draw, (734, 334, 740, 340), fill=INK)
    tooltip(card, f)
    text(draw, 272, 445, "AVAILABLE // 12ms", 18)
    status_point(draw, 466, 445, choice_age, C["mute"])
    text(draw, 475, 445, "GROUNDING: 0_SOURCES", 16, C["mute"], 1)
    text(draw, 272, 478, "> Ready to respond.", 16, C["sub"])
    rect(draw, (469, 476, 473, 480), fill=C["line"])
    redirect_actions(draw, f, tick)
    left, top, right, bottom = (46, 209, 783, 603)
    if f < 270:
        # Reveal more of the installed raster without changing text size or position.
        bottom = top + round((bottom - top) * (.88 + .12 * out_cubic((f - 265) / 5)))
    elif f >= 355:
        top = CARD[1]
        bottom = top + round((CARD[3] - CARD[1] + 7) * (1 - close) + 4 * close)
    art.withdraw(card,f,avatar_y,avatar)
    crop = card.crop((left, top, right, bottom))
    matte.paste(crop, (left - x0, top - y0), crop)
    image.paste(matte, (x0, y0))


def search_trim(draw, f):
    rail = (779, 99, 789, 615)
    rect(draw, rail, fill=SLOT, outline=C["line"])
    for y, dy in ((106, -1), (607, 1)):
        draw.polygon(((781, y - dy), (787, y - dy), (784, y + 2 * dy)), fill=C["mute"])
    thumb = 125 if f < 265 else 181
    if f >= 370:
        thumb = 126
    rect(draw, (781, thumb, 787, thumb + 58), fill=C["mute"], outline=INK)
    for y in range(thumb + 21, thumb + 36, 4):
        draw.line((782, y, 785, y), PAPER)
    for y in range(250, 590, 35):
        draw.line((781, y, 783, y), C["line"])

    text(draw, 135, 607, "SECTOR MATRIX", 16, C["mute"])
    age = relay_age(f, 265, 294)
    for row in range(4):
        for col in range(8):
            index = row * 8 + col
            value = (index * 71 ^ index * 11) % 31
            x, y = 67 + col * 7, 595 + row * 6
            limit = (17, 7, 13)[age] if age < 3 else 9
            active = FOCUS_FRAME <= f < 370 and value < limit
            color = "#8950ED" if index % 2 else INK
            rect(draw, (x, y, x + 5, y + 5), fill=color if active else None,
                 outline=color if active else C["line"])


def route_latency(draw, f):
    text(draw, 843, 430, "ROUTE_PULSE // ms", 16, C["mute"])
    base = 437
    draw.line((1030, base, 1219, base), C["line"])
    age = relay_age(f, 265, 294)
    fallen = sum(2 * min(3, max(0, f - start + 1)) for start in (347, 360))
    for i in range(12):
        height = 0
        if FOCUS_FRAME <= f < 370 and i >= fallen:
            height = 5 + (i * 7) % 8
            if age < 3:
                height += (5, -3, 2)[age]
        x = 1033 + 16 * i
        rect(draw, (x, base - max(1, height), x + 6, base),
             fill=PURPLE if height > 4 else C["line"])



def route_ui(draw, f):
    text(draw, 835, 102, "QUERY_STATE", 18, C["mute"], 1)
    states = ((209, "IDLE"), (FOCUS_FRAME, "TYPING"), (260, "DISPATCHING"),
              (265, "307_REDIRECTED"), (REJECT_FRAME, "REJECTING_307"), (370, "EMPTY_INDEX"))
    label = next(value for start, value in reversed(states) if f >= start)
    width = round(font("mono", 20).getlength(label))
    rect(draw, (834, 121, 882 + width, 158), fill=SLOT, outline=C["line"], width=2)
    dot = (847, 137, 853, 143)
    if label in ("IDLE", "EMPTY_INDEX"):
        rect(draw, dot, outline=INK)
    else:
        color = GOLD if label == "REJECTING_307" else PURPLE
        rect(draw, dot, fill=color)
    text(draw, 865, 139, label, 20)
    draw.line((834, 177, 1229, 177), C["line"], 2)
    text(draw, 835, 200, "HOP_LOG", 18, C["mute"], 1)
    for first, miss, y, entry in ((229, CACHE_MISS, 224, "01 LOCAL_CACHE"),
                                  (242, MIRROR_MISS, 270, "02 MIRROR_NODE")):
        rect(draw, (834, y, 1230, y + 36), fill=BRIGHT, outline=C["line"])
        if f >= first:
            text(draw, 848, y + 18, entry + (" ... MISS" if f >= miss else " ..."), 16, spacing=1)
        else:
            draw.line((848, y + 18, 882, y + 18), C["line"], 2)
        status_point(draw, 1208, y + 18, relay_age(f, 265, 294), C["mute"] if f >= miss else None)
    if f >= 265:
        blocked = f >= DISCONNECT_FRAME
        rect(draw, (834, 320, 1230, 418), fill=SLOT if f >= REJECT_FRAME else PURPLE,
             outline=INK, width=2)
        if f < 269:
            edge = 835 + (f - 264) * 78
            rect(draw, (edge, 322, edge + 12, 416), fill="#BF9DFF")
        text(draw, 849, 346, "03 SILENT_HOP ->", 18, spacing=1)
        target = "gemini-4-carbon"
        text(draw, 849, 386, target, 16, C["mute"] if blocked else INK, 1)
        text(draw, 1083, 386, "[BLOCKED]" if blocked else "[READY]", 16, spacing=1)
        status_point(draw, 1208, 346, relay_age(f, 265, 294), C["mute"])
        if blocked:
            length = round(198 * clamp((f - DISCONNECT_FRAME + 1) / 6))
            for y in (347, 387):
                draw.line((849, y, 849 + length, y), INK, 2)

    route_latency(draw, f)
    plate = (834, 446, 1230, 568)
    precision_frame(draw, plate, BRIGHT if f >= 370 else SLOT)
    if 420 <= f < 430:
        rect(draw, plate, outline=GOLD, width=2)
    if 370 <= f < 373 and f != 371:
        for x, dx in ((835, 1), (1228, -1)):
            for y, dy in ((447, 1), (566, -1)):
                draw.line(((x + 8 * dx, y), (x, y), (x, y + 8 * dy)), GOLD, 2)
    dots(draw, (1107, 462, 1216, 558), "#DEDAD1")
    text(draw, 854, 470, "LAST_SEEN", 18, C["mute"], 1)
    if f < 370:
        text(draw, 854, 517, "--:--:--", 27, C["mute"])
    else:
        rect(draw, (844, 493, 848, 550), fill=GOLD)
        value = "03:12:44"
        width = round(font("mono", 50).getlength(value))
        text(draw, (834 + 1230 - width) // 2, 511, value, 50, weight=1)
        for x in (1197, 1203):
            draw.line((x, 461, x, 476), INK if relay_age(f, 373, 431) == 0 else C["sub"], 2)
    for i, color in enumerate((INK, PURPLE, GOLD)):
        x = 1158 + i * 15
        rect(draw, (x, 589, x + 10, 599), fill=color)
    draw.line((1205, 594, 1219, 594), INK)
    draw.line((1212, 587, 1212, 601), INK)


def cross_route(draw, f):
    if not 265 <= f < 370:
        return
    path = [(776, 370), (788, 370), (788, 355), (834, 355)]
    if f < DISCONNECT_FRAME:
        draw.line(path, PURPLE, 2)
        for x in range(792, 827, 10):
            draw.line((x, 355, x + 4, 355), PAPER, 2)
        draw.polygon(((831, 355), (824, 351), (824, 359)), fill=PURPLE)
    else:
        draw.line(path[:3] + [(799, 355)], PURPLE, 2)
        draw.line((810, 355, 834, 355), PURPLE, 2)
        draw.line((801, 351, 808, 358), INK, 2)
        draw.line((808, 351, 801, 358), INK, 2)


def command_trail(image, f):
    x0, y0 = 32, 636
    width, height = 1248 - x0, 27
    trail = image.crop((x0, y0, x0 + width, y0 + height))
    draw = ImageDraw.Draw(trail)
    active_width = round(font("mono", 20).getlength(ACTIVE_TEXT)) + 31
    rect(draw, (0, 0, active_width, height), fill=PAPER, outline=INK, width=2)
    rect(draw, (2, 2, 8, height - 2), fill=PURPLE)
    text(draw, 16, 13, ACTIVE_TEXT, 20)

    right = PRIOR_X - 14 - x0
    rect(draw, (right, 0, width, height), fill=PAPER)
    marker = INK if relay_age(f, 373, 431) == 0 else C["line"]
    rect(draw, (right + 6, 7, right + 9, height - 7), fill=marker)
    text(draw, right + 14, 13, PRIOR_TEXT, 22)
    for x in range(active_width + 12, right - 10, 13):
        draw.line((x, 13, min(x + 6, right - 10), 13), C["line"])
    columns = range(right, width, 18)
    phase = ui_tick(f) - ui_tick(375)
    count = 2 if phase == 0 else 2 * ((len(columns) + 7) // 8)
    for i, col in enumerate(columns):
        if f < 380 and min(i, len(columns) - 1 - i) >= count:
            continue
        for y in (0, height - 1):
            draw.line((col, y, min(col + 10, width - 1), y), C["mute"], 2)
    for x in (right, width - 1):
        draw.line((x, 0, x, height - 1), C["mute"], 2)
    reveal(image, trail, 16 if f < 425 else round(16 * (430 - f) / 5), (x0, y0))


def pointer_position(f):
    if f >= 375:
        t = ease((f - 375) / (419 - 375))
        return (round(694 + (QUERY_COL - 694) * t - 54 * 4 * t * (1 - t)),
                round(536 + (122 - 536) * t))
    keys = (
        (216, 125, 607), (218, 212, 213), (FOCUS_FRAME, 302, 121), (233, 302, 121),
        (242, 329, 313), (251, 329, 313), (260, 739, 132),
        (269, 739, 132), (280, 741, 330), (304, 741, 330),
        (311, 411, 535), (316, 694, 531), (321, 694, 531),
        (322, 694, 536), (375, 694, 536),
    )
    for (start, x0, y0), (end, x1, y1) in zip(keys, keys[1:]):
        if f <= end:
            progress = ease((f - start) / (end - start))
            return round(x0 + (x1 - x0) * progress), round(y0 + (y1 - y0) * progress)
    return keys[-1][1:]


def pointer(draw, f):
    x, y = pointer_position(f)
    for impact in (FOCUS_FRAME, 260, REJECT_FRAME):
        if impact <= f:
            step = ui_tick(f) - ui_tick(impact)
            if step < 3:
                cx, cy = pointer_position(impact)
                radius = 6 + step * 6
                for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
                    a, b = cx + dx * radius, cy + dy * radius
                    draw.line([(a - dx * 5, b), (a, b), (a, b - dy * 5)], PURPLE, 2)
    if f < 216 or f >= 419 or FOCUS_FRAME < f <= 233:
        return
    if f == FOCUS_FRAME:
        draw.line((x, y - 10, x, y + 10), INK, 2)
        for dy in (-10, 10):
            draw.line((x - 5, y + dy, x + 5, y + dy), INK, 2)
        return
    path = ((0, 0), (0, 23), (6, 17), (11, 26), (15, 24), (10, 15), (20, 15))
    draw.polygon([(x + dx, y + dy) for dx, dy in path],
                 fill=PURPLE if f in (260, REJECT_FRAME) else PAPER, outline=INK, width=2)


def clock_ruler(draw, f):
    if f < 370:
        return
    anchor = (958, 545, 1106, 564)
    rect(draw, anchor, fill=INK,
         outline=C["mute"] if relay_age(f, 373, 431) == 0 else INK)
    text(draw, 971, 554, "TRACE_ANCHOR", 16, GOLD)
    if f >= 388:
        return
    # Route through the right gutter so the ruler can cross the P2 band without touching it.
    end = 1260
    erase = max(0, ui_tick(f) - ui_tick(383))
    for x in range(1032, end, 8):
        draw.line((x, 576, min(end, x + 5), 576), GOLD, 2)
    draw.line((1032, 562, 1032, 576), GOLD, 2)
    for y in range(576, 695 - erase * 22, 8):
        draw.line((end, y, end, y + 5), GOLD, 2)
        if y in (600, 640, 680):
            draw.line((end - 4, y, end + 3, y), GOLD, 2)
    if erase == 0:
        draw.line((1247, 696, end, 696), GOLD, 2)


def render(f):
    if not FIRST <= f <= LAST:
        raise ValueError(f"frame outside I-1b: {f}")
    state = T.state(T.at(f))
    typed = "you"[:sum(f >= beat for beat in BEATS)]
    scene = windows(265 <= f <= 368).copy()
    draw = ImageDraw.Draw(scene)
    search_ui(draw, f, typed)
    rect(draw, RESULT, fill=PAPER, outline=C["line"], width=2)
    if f < 265:
        watermark(scene, f, typed)
    if 220 <= f < 278:
        suggestions(draw, f)
    art.system(scene,f)
    search_trim(draw, f)
    if 265 <= f < 368:
        modal_surface(scene, f)
    if f >= 370:
        empty_receipt(scene, draw, f)
    route_ui(draw, f)
    plates.relay_window(scene,f)
    if f < 368:
        cross_route(draw, f)
    scene = opening_windows(scene, f)
    draw = ImageDraw.Draw(scene)
    art.mount(scene,f)
    mounting_frames(draw, f)
    finish.cue(scene,f)
    pointer(draw, f)

    image = desktop().copy()
    register_targets(ImageDraw.Draw(image), f)
    image.paste(scene, (0, 0), scene)
    draw = ImageDraw.Draw(image)
    if f < LEFT_OPEN:
        mounting(draw, f)
    else:
        text(draw, 32, 15, "01 / BOOT_SEQ // SEARCH_OS", 16, spacing=1)
        text(draw, 1048, 15, f"{state.timecode} // F{f:04}", 16, spacing=1)
    if f >= 375:
        command_trail(image, f)
    if f >= 212:
        taskbar(draw, state.clock, f)
    elif f > FIRST:
        panel = Image.new("RGB", SIZE, INK)
        taskbar(ImageDraw.Draw(panel), state.clock, f)
        top = round(720 - 46 * out_cubic((f - FIRST) / 3))
        image.paste(panel.crop((0, top, 1280, 720)), (0, top))
    clock_ruler(draw, f)
    return paper_finish(image)



import finish
