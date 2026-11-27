#!/usr/bin/env python3
"""Draw the front page for news-image-20261127 (Friday 27 November 2026).

Fresh implementation, written for this edition only. Renders entry.png
(1024x1024) with Python + PIL from the day's verified news. Deterministic:
no timestamps, no randomness, fixed strings only.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (26, 26, 26)
RED = (163, 22, 33)
GRAY = (96, 96, 96)
RULE = (70, 70, 70)
WHITE = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, leading):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return lines, y


def fit_lines(draw, text, fnt, max_w, max_lines):
    """Wrap text, truncating with an ellipsis if it exceeds max_lines."""
    lines = wrap(draw, text, fnt, max_w)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines and draw.textlength(lines[-1] + " …", font=fnt) > max_w:
            lines[-1] = lines[-1].rsplit(" ", 1)[0]
        lines[-1] = lines[-1] + " …"
    return lines


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 40                      # side margin
    CW = W - 2 * MX              # content width = 944

    # ---- Masthead -------------------------------------------------------
    name_f = font(SERIF_B, 56)
    name = "THE WORLD IN ONE DAY"
    nw = d.textlength(name, font=name_f)
    d.text(((W - nw) / 2, 26), name, font=name_f, fill=INK)
    d.line([(MX, 96), (MX + CW, 96)], fill=RULE, width=2)

    date_f = font(SANS_B, 21)
    date = "FRIDAY  —  27 NOVEMBER 2026"
    dw = d.textlength(date, font=date_f)
    d.text(((W - dw) / 2, 108), date, font=date_f, fill=RED)
    d.line([(MX, 142), (MX + CW, 142)], fill=INK, width=3)
    d.line([(MX, 147), (MX + CW, 147)], fill=INK, width=1)

    # ---- Lead story (red box) ------------------------------------------
    lx, ly = MX, 162
    lw = CW
    pad = 24
    inner = lw - 2 * pad
    band_h = 36
    # Measure headline + body first so the box fits its content exactly.
    head_f = font(SERIF_B, 40)
    head = "TWO ITALIANS KILLED IN KUWAIT DRONE ATTACK"
    head_lines = fit_lines(d, head, head_f, inner, 2)
    body_f = font(SERIF, 21)
    body = (
        "Two Rheinmetall Italia technicians — Antonio Saccoccio, 65, and "
        "Emanuele Lo Russo, 36 — were killed when drones struck an "
        "air-defence station in Kuwait where they were servicing Skyguard "
        "antennas. Kuwait and Italy blame Iran; Tehran denies any role, "
        "calls the strike a \u201cfalse flag\u201d and offers a joint inquiry. "
        "PM Meloni sent condolences to the families."
    )
    body_lines = fit_lines(d, body, body_f, inner, 6)
    lead_h = band_h + 14 + len(head_lines) * 50 + 10 + len(body_lines) * 28 + 18
    print(f"lead: headline {len(head_lines)} lines, body {len(body_lines)} lines, box h={lead_h}")
    assert len(head_lines) <= 2 and len(body_lines) <= 6, "lead text overflow"
    d.rectangle([lx, ly, lx + lw, ly + lead_h], outline=RED, width=3)
    d.rectangle([lx, ly, lx + lw, ly + band_h], fill=RED)
    kick_f = font(SANS_B, 18)
    d.text((lx + pad, ly + 8), "GULF CRISIS  —  DRONE STRIKE ON KUWAIT",
           font=kick_f, fill=WHITE)
    y = ly + band_h + 14
    for ln in head_lines:
        d.text((lx + pad, y), ln, font=head_f, fill=INK)
        y += 50
    y += 10
    for ln in body_lines:
        d.text((lx + pad, y), ln, font=body_f, fill=INK)
        y += 28

    # ---- 6-cell grid, 2 rows x 3 cols -----------------------------------
    gx0, gy0 = MX, ly + lead_h + 18
    gutter = 16
    col_w = (CW - 2 * gutter) // 3          # 304
    grid_h = 428
    row_h = (grid_h - gutter) // 2          # 206
    col_x = [gx0, gx0 + col_w + gutter, gx0 + 2 * (col_w + gutter)]
    row_y = [gy0, gy0 + row_h + gutter]
    # Divider rules: verticals span the grid only; the horizontal rule sits
    # exactly on the row boundary with clear space above the next kickers.
    for vx in (col_x[1] - gutter // 2, col_x[2] - gutter // 2):
        d.line([(vx, gy0), (vx, gy0 + grid_h)], fill=RULE, width=1)
    d.line([(gx0, row_y[1] - gutter // 2), (gx0 + CW, row_y[1] - gutter // 2)],
           fill=RULE, width=1)

    cells = [
        ("UNITED STATES",
         "THANKSGIVING STORM BLACKS OUT 960,000",
         "A nor\u2019easter battered the East Coast, blacking out nearly a "
         "million homes. Macy\u2019s 100th parade was postponed to Saturday "
         "— a first."),
        ("SAUDI ARABIA",
         "ARAMCO REFINERY HIT, ONE WORKER KILLED",
         "A strike on the Jazan refinery halted part of operations. The "
         "Saudi-led coalition blames Houthi rebels."),
        ("BRUSSELS",
         "EU LEADERS BLOCK \u20ac45BN UKRAINE LOAN",
         "Several states balked at the \u20ac45bn package at the Brussels "
         "summit. Budget talks resume in December."),
        ("PYONGYANG",
         "NORTH KOREA HALTS AID TO RUSSIA",
         "Pyongyang has suspended arms shipments to Moscow, Ukrainian "
         "intelligence reports."),
        ("CONGO",
         "EBOLA CASES PASS 12,000",
         "The outbreak reached 12,021 cases and 5,904 deaths as fighting "
         "forces aid workers to evacuate."),
        ("THAILAND",
         "BLAST AT BANGKOK OIL PLANT INJURES SEVEN",
         "An explosion and fire at a major oil facility forced nearby "
         "residents to evacuate."),
    ]
    k_f = font(SANS_B, 13)
    h_f = font(SERIF_B, 21)
    b_f = font(SERIF, 15)
    for i, (kicker, headline, text) in enumerate(cells):
        cx = col_x[i % 3]
        cy = row_y[i // 3]
        d.text((cx, cy), kicker, font=k_f, fill=RED)
        hl = fit_lines(d, headline, h_f, col_w, 3)
        y = cy + 20
        for ln in hl:
            d.text((cx, y), ln, font=h_f, fill=INK)
            y += 26
        y += 4
        bl = fit_lines(d, text, b_f, col_w, 4)
        for ln in bl:
            d.text((cx, y), ln, font=b_f, fill=INK)
            y += 20
        print(f"cell {i+1}: headline {len(hl)} lines, body {len(bl)} lines, "
              f"bottom={y} (row bottom={cy + row_h})")
        assert y <= cy + row_h, f"cell {i+1} overflow"

    # ---- Footer ----------------------------------------------------------
    fy = gy0 + grid_h + 16
    d.line([(MX, fy), (MX + CW, fy)], fill=RULE, width=2)
    foot_f = font(SANS, 13)
    foot = ("ALSO:  Iran says two tankers hit mines off Hormuz  ·  Bangladesh "
            "garment workers clash with police over wages  ·  Britain calls "
            "up 100,000 veterans")
    fl = fit_lines(d, foot, foot_f, CW, 2)
    y = fy + 10
    for ln in fl:
        lw_ = d.textlength(ln, font=foot_f)
        d.text(((W - lw_) / 2, y), ln, font=foot_f, fill=GRAY)
        y += 18
    print(f"footer bottom={y}, canvas={H}")
    assert y <= H - 12, "footer overflow"

    img.save(OUT)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    main()
