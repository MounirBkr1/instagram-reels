"""Reusable cartoon-reel engine: characters, props, backgrounds, captions, synth SFX, render."""
import math, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, S, FPS = 1080, 1920, 2, 30
SR = 44100
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
INK = (30, 20, 20); PINK = (240, 120, 140); WHITE = (255, 255, 255); YEL = (255, 230, 60)
_fonts = {}
def F(sz):
    if sz not in _fonts: _fonts[sz] = ImageFont.truetype(FB, sz * S)
    return _fonts[sz]

KINDS = {
    "cat":     dict(main=(245, 150, 50), dark=(200, 100, 25), muz=(255, 228, 190), ears="pointy", stripes=True),
    "graycat": dict(main=(150, 155, 170), dark=(105, 110, 125), muz=(235, 235, 240), ears="pointy", stripes=True),
    "dog":     dict(main=(200, 140, 80), dark=(130, 80, 40), muz=(250, 225, 190), ears="floppy", snout=True),
    "frog":    dict(main=(110, 200, 90), dark=(70, 150, 60), muz=(200, 240, 160), ears="none", frog=True),
    "bear":    dict(main=(150, 100, 60), dark=(110, 70, 40), muz=(225, 190, 150), ears="round", snout=True),
    "pig":     dict(main=(250, 170, 185), dark=(220, 120, 140), muz=(255, 200, 210), ears="pointy", pig=True),
    "penguin": dict(main=(45, 50, 65), dark=(25, 28, 38), muz=(250, 250, 250), ears="none", beak=True),
    "fox":     dict(main=(235, 115, 45), dark=(180, 75, 25), muz=(255, 250, 245), ears="pointy", snout=True, earcol=(235, 115, 45)),
    "bunny":   dict(main=(240, 236, 232), dark=(200, 195, 190), muz=(255, 255, 255), ears="long"),
    "panda":   dict(main=(250, 250, 250), dark=(40, 40, 45), muz=(255, 255, 255), ears="round", earcol=(40, 40, 45), patches=True, snout=True),
    "mouse":   dict(main=(175, 175, 190), dark=(130, 130, 145), muz=(230, 230, 238), ears="big"),
    "duck":    dict(main=(255, 215, 60), dark=(230, 180, 30), muz=(255, 235, 140), ears="none", duckbill=True),
}

def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def P(x, y): return (x * S, y * S)
def ell(d, cx, cy, rx, ry, fill, outline=INK, w=6):
    d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], fill=fill, outline=outline, width=w * S)
def rect(d, x0, y0, x1, y1, fill, outline=INK, w=8, r=0):
    if r: d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=r * S, fill=fill, outline=outline, width=w * S)
    else: d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill, outline=outline, width=w * S)
def poly(d, pts, fill, outline=INK, w=6):
    d.polygon([P(x, y) for x, y in pts], fill=fill, outline=outline, width=w * S)
def line(d, pts, fill=INK, w=6):
    d.line([P(x, y) for x, y in pts], fill=fill, width=int(w * S), joint="curve")
def arc(d, cx, cy, rx, ry, a0, a1, fill=INK, w=6):
    d.arc([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], a0, a1, fill=fill, width=int(w * S))

def head(d, cx, cy, sc=1.0, kind="cat", eyes="open", mouth="flat", frazzle=0, t=0.0, look=0, blush=False):
    k = KINDS[kind]; M, D, MZ = k["main"], k["dark"], k["muz"]
    r = 170 * sc
    if k["ears"] == "pointy":
        for sgn in (-1, 1):
            ex = cx + sgn * r * 0.62
            poly(d, [(ex - sgn * r * 0.38, cy - r * 0.55), (ex + sgn * r * 0.25, cy - r * 1.25), (ex + sgn * r * 0.38, cy - r * 0.35)], M)
            poly(d, [(ex - sgn * r * 0.18, cy - r * 0.6), (ex + sgn * r * 0.2, cy - r * 1.05), (ex + sgn * r * 0.25, cy - r * 0.5)], PINK, outline=None)
    elif k["ears"] == "long":
        for sgn in (-1, 1):
            ell(d, cx + sgn * r * 0.38, cy - r * 1.3, r * 0.2, r * 0.62, M)
            ell(d, cx + sgn * r * 0.38, cy - r * 1.3, r * 0.1, r * 0.48, PINK, outline=None)
    elif k["ears"] == "big":
        for sgn in (-1, 1):
            ell(d, cx + sgn * r * 0.85, cy - r * 0.65, r * 0.5, r * 0.5, M)
            ell(d, cx + sgn * r * 0.85, cy - r * 0.65, r * 0.32, r * 0.32, PINK, outline=None)
    elif k["ears"] == "round":
        for sgn in (-1, 1):
            ell(d, cx + sgn * r * 0.75, cy - r * 0.75, r * 0.32, r * 0.32, k.get("earcol", M))
            ell(d, cx + sgn * r * 0.75, cy - r * 0.75, r * 0.16, r * 0.16, MZ, outline=None)
    if k.get("frog"):
        for sgn in (-1, 1):
            ell(d, cx + sgn * r * 0.48, cy - r * 0.72, r * 0.36, r * 0.34, M)
    if frazzle:
        n = 14; pts = []
        for i in range(n * 2):
            a = math.pi * 2 * i / (n * 2)
            rr = r * (1.0 if i % 2 else 1.0 + 0.22 * frazzle + 0.04 * math.sin(t * 40 + i))
            pts.append((cx + math.cos(a) * rr * 1.08, cy + math.sin(a) * rr * 0.95))
        poly(d, pts, M)
    ell(d, cx, cy, r * 1.08, r * 0.95, M)
    if kind == "penguin":
        ell(d, cx, cy + r * 0.12, r * 0.85, r * 0.72, MZ, outline=None)
    if k.get("stripes"):
        for j in (-1, 0, 1):
            line(d, [(cx + j * r * 0.25, cy - r * 0.93), (cx + j * r * 0.2, cy - r * 0.65)], D, 10 * sc)
    if k.get("snout") or k.get("pig"):
        ell(d, cx, cy + r * 0.38, r * 0.45, r * 0.33, MZ)
    elif not k.get("beak"):
        ell(d, cx, cy + r * 0.35, r * 0.55, r * 0.4, MZ, outline=None)
    if k["ears"] == "floppy":
        for sgn in (-1, 1):
            flop = 0.05 * math.sin(t * 6 + sgn)
            poly(d, [(cx + sgn * r * 0.55, cy - r * 0.8), (cx + sgn * r * 1.25, cy - r * (0.5 + flop)), (cx + sgn * r * 1.2, cy + r * (0.3 + flop)), (cx + sgn * r * 0.85, cy + r * 0.1)], D)
    if k.get("patches"):
        for sgn in (-1, 1):
            ell(d, cx + sgn * r * 0.42, cy - r * 0.08, r * 0.3, r * 0.24, k["dark"], outline=None)
    ey = cy - r * (0.72 if k.get("frog") else 0.1); exo = r * (0.48 if k.get("frog") else 0.42)
    lidc = M
    for sgn in (-1, 1):
        ex = cx + sgn * exo
        if eyes == "closed":
            arc(d, ex, ey, r * .2, r * .13, 10, 170, INK, 8 * sc)
        elif eyes == "happy":
            arc(d, ex, ey + r * .08, r * .18, r * .16, 200, 340, INK, 9 * sc)
        elif eyes == "annoyed":
            ell(d, ex, ey, r * .2, r * .2, "white")
            ell(d, ex + look * r * .06, ey + r * .05, r * .09, r * .11, INK, outline=None)
            d.rectangle([(ex - r * .24) * S, (ey - r * .24) * S, (ex + r * .24) * S, (ey - r * .02) * S], fill=lidc)
            line(d, [(ex - r * .22, ey - r * .02), (ex + r * .22, ey - r * .02)], INK, 7 * sc)
        elif eyes == "huge":
            ell(d, ex, ey, r * .3, r * .34, "white")
            pr = r * (.06 + .015 * math.sin(t * 50))
            ell(d, ex, ey, pr, pr, INK, outline=None)
        elif eyes == "sparkle":
            ell(d, ex, ey, r * .26, r * .28, "white")
            ell(d, ex, ey + r * .03, r * .18, r * .2, INK, outline=None)
            ell(d, ex - r * .06, ey - r * .06, r * .06, r * .06, "white", outline=None)
            ell(d, ex + r * .06, ey + r * .08, r * .03, r * .03, "white", outline=None)
        elif eyes == "sad":
            ell(d, ex, ey, r * .2, r * .22, "white")
            ell(d, ex, ey + r * .05, r * .11, r * .13, INK, outline=None)
            ell(d, ex - r * .03, ey + r * .0, r * .035, r * .035, "white", outline=None)
            line(d, [(ex - sgn * r * .25, ey - r * .34), (ex + sgn * r * .15, ey - r * .24)], INK, 7 * sc)
        elif eyes == "tired":
            twitch = (sgn == 1) and (int(t * 8) % 3 == 0)
            ell(d, ex, ey, r * .2, r * .2, "white")
            ell(d, ex, ey + r * .04, r * .08, r * .08, INK, outline=None)
            lid = r * (.06 if not twitch else .14)
            d.rectangle([(ex - r * .24) * S, (ey - r * .24) * S, (ex + r * .24) * S, (ey - r * .1 + lid) * S], fill=lidc)
            line(d, [(ex - r * .2, ey - r * .1 + lid), (ex + r * .2, ey - r * .1 + lid)], INK, 6 * sc)
            arc(d, ex, ey + r * .22, r * .2, r * .1, 20, 160, (150, 90, 120), 5 * sc)
        else:  # open
            ell(d, ex, ey, r * .2, r * .22, "white")
            ell(d, ex + look * r * .08, ey, r * .1, r * .12, INK, outline=None)
    if blush:
        for sgn in (-1, 1): ell(d, cx + sgn * r * .62, cy + r * .25, r * .14, r * .08, (250, 120, 130), outline=None)
    # nose / snout / beak
    if k.get("duckbill"):
        ell(d, cx, cy + r * .3, r * .42, r * .17, (250, 150, 40), w=5)
        line(d, [(cx - r * .3, cy + r * .3), (cx + r * .3, cy + r * .3)], (200, 110, 30), 4 * sc)
    elif k.get("beak"):
        poly(d, [(cx - r * .16, cy + r * .12), (cx + r * .16, cy + r * .12), (cx, cy + r * .34)], (250, 170, 40), w=5)
    elif k.get("pig"):
        ell(d, cx, cy + r * .28, r * .22, r * .15, k["dark"], w=5)
        for sgn in (-1, 1): ell(d, cx + sgn * r * .08, cy + r * .28, r * .04, r * .06, INK, outline=None)
    elif k.get("frog"):
        pass
    elif k.get("snout"):
        ell(d, cx, cy + r * .22, r * .13, r * .09, INK, outline=None)
    else:
        poly(d, [(cx - r * .09, cy + r * .17), (cx + r * .09, cy + r * .17), (cx, cy + r * .27)], PINK, w=4)
    my = cy + r * (.42 if (k.get("pig") or k.get("beak")) else (.5 if k.get("duckbill") else .32))
    if k.get("frog"): my = cy + r * .05
    if mouth == "scream":
        ell(d, cx, my + r * .22, r * .2, r * .26, (120, 20, 40))
        ell(d, cx, my + r * .36, r * .1, r * .08, PINK, outline=None)
    elif mouth == "sleep":
        ell(d, cx, my + r * .05, r * .05, r * .05, (120, 20, 40), w=4)
    elif mouth == "smirk":
        arc(d, cx - r * .1, my - r * .04, r * .2, r * .16, 20, 150, INK, 6 * sc)
    elif mouth == "grin":
        d.chord([(cx - r * .3) * S, (my - r * .15) * S, (cx + r * .3) * S, (my + r * .3) * S], 0, 180, fill=(120, 20, 40), outline=INK, width=int(6 * sc) * S)
        ell(d, cx, my + r * .18, r * .12, r * .06, PINK, outline=None)
    elif mouth == "frown":
        arc(d, cx, my + r * .16, r * .18, r * .12, 200, 340, INK, 7 * sc)
    elif mouth == "wobble":
        pts = [(cx - r * .25 + i * r * .05, my + r * .08 + r * .04 * math.sin(i * 1.6 + t * 20)) for i in range(11)]
        line(d, pts, INK, 6 * sc)
    elif mouth == "chew":
        h = .06 + .06 * abs(math.sin(t * 12))
        ell(d, cx, my + r * .08, r * .14, r * h, (120, 20, 40))
    else:
        if k.get("frog"):
            arc(d, cx, my, r * .5, r * .2, 10, 170, INK, 7 * sc)
        else:
            arc(d, cx - r * .085, my - r * .02, r * .085, r * .08, 0, 180, INK, 6 * sc)
            arc(d, cx + r * .085, my - r * .02, r * .085, r * .08, 0, 180, INK, 6 * sc)
    if kind in ("cat", "graycat"):
        for sgn in (-1, 1):
            for j in (-1, 0, 1):
                line(d, [(cx + sgn * r * .45, cy + r * .3 + j * r * .07), (cx + sgn * r * 1.15, cy + r * .25 + j * r * .16)], INK, max(2, 4 * sc))

def body(d, cx, cy, sc=1.0, kind="cat"):
    k = KINDS[kind]
    ell(d, cx, cy, 230 * sc, 200 * sc, k["main"])
    ell(d, cx, cy + 40 * sc, 130 * sc, 140 * sc, k["muz"], outline=None)

def char(d, cx, cy, sc=1.0, kind="cat", **kw):
    """Head + body sitting; cy is head center."""
    body(d, cx, cy + 310 * sc, sc, kind)
    head(d, cx, cy, sc, kind, **kw)

def paw(d, x, y, kind, sc=1.0):
    ell(d, x, y, 60 * sc, 45 * sc, KINDS[kind]["main"])

# ---------- text ----------
def text_c(d, txt, cx, cy, sz, fill=WHITE, stroke=INK, sw=10, scale=1.0):
    f = F(max(8, int(sz * scale)))
    lines = txt.split("\n"); lh = f.size * 1.12
    y0 = cy * S - lh * len(lines) / 2
    for i, l in enumerate(lines):
        d.text((cx * S, y0 + i * lh + lh / 2), l, font=f, fill=fill, anchor="mm",
               stroke_width=int(sw * S * scale) if stroke else 0, stroke_fill=stroke)

def pop(t, t0, dur=0.25):
    if t < t0: return 0
    x = min(1, (t - t0) / dur)
    return 1 + 0.25 * math.sin(x * math.pi) * (1 - x) if x < 1 else 1.0

def caption(d, t, txt, t0, y=330, sz=86, fill=WHITE):
    s = pop(t, t0)
    if s: text_c(d, txt, W / 2, y, sz, fill=fill, scale=s)

def bubble(d, txt, cx, cy, tail, sz=70, fill="white"):
    f = F(sz)
    bw = max(d.textlength(l, font=f) for l in txt.split("\n")) / S + 80
    bh = sz * 1.3 * len(txt.split("\n")) + 50
    rect(d, cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2, fill, w=7, r=50)
    if tail:
        poly(d, [(cx - 30, cy + bh / 2 - 5), (cx + 30, cy + bh / 2 - 5), tail], fill, w=7)
        d.rectangle([(cx - 26) * S, (cy + bh / 2 - 14) * S, (cx + 26) * S, (cy + bh / 2) * S], fill=fill)
    text_c(d, txt, cx, cy, sz, fill=INK, stroke=None)

def end_card(d, t, txt, t0):
    if t >= t0:
        d.rectangle([0, 1700 * S, W * S, 1860 * S], fill=(20, 20, 20))
        text_c(d, txt, 540, 1780, 60, fill=YEL, stroke=None, scale=pop(t, t0))

# ---------- backgrounds & props ----------
def fill_bg(d, c): d.rectangle([0, 0, W * S, H * S], fill=c)
def floor(d, y, c): d.rectangle([0, y * S, W * S, H * S], fill=c)
def rays(d, t, c1, c2, cx=540, cy=1000):
    fill_bg(d, c1)
    for i in range(24):
        a = i * math.pi / 12 + t * 0.5
        poly(d, [(cx, cy), (cx + math.cos(a) * 1800, cy + math.sin(a) * 1800), (cx + math.cos(a + 0.13) * 1800, cy + math.sin(a + 0.13) * 1800)], c2, outline=None)
def stripes_bg(d, c1, c2):
    fill_bg(d, c1)
    for i in range(14): line(d, [(0, 300 + i * 110), (W, 300 + i * 110)], c2, 10)
def speed(d, x, y, n=6):
    for i in range(n): line(d, [(x - i * 40, y + (i - n / 2) * 60), (x - 350 - i * 60, y + (i - n / 2) * 60)], INK, 10)

def window(d, x, y, night=True):
    rect(d, x, y, x + 360, y + 360, (40, 50, 100) if night else (150, 210, 250), r=20)
    if night:
        for (a, b) in [(60, 80), (180, 140), (300, 60), (110, 260), (270, 280)]: ell(d, x + a, y + b, 6, 6, (255, 250, 200), outline=None)
        ell(d, x + 260, y + 110, 40, 40, (255, 245, 180), outline=None)
    else:
        ell(d, x + 260, y + 100, 50, 50, (255, 230, 90), outline=None)
        ell(d, x + 120, y + 220, 70, 30, "white", outline=None)
    line(d, [(x + 180, y), (x + 180, y + 360)], INK, 8); line(d, [(x, y + 180), (x + 360, y + 180)], INK, 8)

def bedroom(d, night=True):
    fill_bg(d, (110, 130, 200) if night else (170, 200, 240)); floor(d, 1350, (90, 70, 110))
    window(d, 120, 620, night)

def bed(d):
    rect(d, 60, 1150, 860, 1500, (150, 90, 60), r=40)
    rect(d, 90, 1110, 830, 1330, (240, 240, 250), w=6, r=60)

def blanket(d, breathe, col=(90, 170, 140)):
    rect(d, 250, 1180 - breathe, 840, 1420, col, r=90)
    for i in range(4): line(d, [(330 + i * 130, 1200 - breathe), (300 + i * 130, 1410)], tuple(max(0, c - 25) for c in col), 8)

def nightstand(d):
    rect(d, 800, 1180, 1060, 1500, (120, 80, 50)); line(d, [(800, 1330), (1060, 1330)], INK, 6)

def office(d, sign="MONDAY"):
    fill_bg(d, (235, 220, 170))
    for x in range(0, W, 140): line(d, [(x, 0), (x, 1300)], (225, 205, 150), 4)
    floor(d, 1300, (150, 150, 165))
    rect(d, 640, 560, 960, 860, (90, 160, 90), r=10)
    text_c(d, sign, 800, 710, 52, sw=5)

def desk(d):
    rect(d, 0, 1330, W, 1420, (170, 110, 70))
    rect(d, 60, 1420, 120, 1920, (140, 90, 55)); rect(d, 960, 1420, 1020, 1920, (140, 90, 55))

def kitchen(d):
    fill_bg(d, (250, 235, 200))
    for x in range(0, W, 90):
        for y in range(0, 1300, 90): rect(d, x, y, x + 90, y + 90, None, outline=(235, 215, 175), w=3)
    floor(d, 1300, (190, 140, 100))
    rect(d, 650, 450, 1000, 1300, (230, 235, 240), r=20); line(d, [(650, 800), (1000, 800)], INK, 6)
    rect(d, 690, 620, 710, 760, (150, 150, 160), w=4); rect(d, 690, 860, 710, 1000, (150, 150, 160), w=4)

def classroom(d):
    fill_bg(d, (200, 225, 210)); floor(d, 1350, (170, 130, 90))
    rect(d, 90, 420, 990, 900, (40, 80, 60), w=14, r=10)

def party(d, t):
    fill_bg(d, (60, 30, 90))
    cols = [(255, 80, 160), (80, 200, 255), (255, 220, 60), (120, 255, 120)]
    for i in range(8):
        a = t * 2 + i * 0.8
        poly(d, [(540, -50), (540 + math.cos(a) * 1400, 1900), (540 + math.cos(a + 0.12) * 1400, 1900)], cols[i % 4] + (), outline=None)
    for i in range(40):
        x = (i * 137 + t * 200 * (1 + i % 3)) % W; y = (i * 251 + t * 300) % H
        rect(d, x, y, x + 18, y + 30, cols[i % 4], outline=None)
    floor(d, 1500, (40, 20, 60))

def shop(d):
    fill_bg(d, (255, 200, 120)); floor(d, 1350, (200, 160, 120))
    rect(d, 80, 420, 1000, 760, (220, 60, 60), r=20)
    text_c(d, "BURGERS", 540, 590, 120, fill=YEL)

def phone(d, cx, cy, sc=1.0, glow=True, screen=(120, 200, 255), txt=None, tsz=34):
    if glow: ell(d, cx, cy, 260 * sc, 260 * sc, (255, 255, 230), outline=None)
    rect(d, cx - 90 * sc, cy - 160 * sc, cx + 90 * sc, cy + 160 * sc, (30, 30, 40), r=24 * sc)
    rect(d, cx - 75 * sc, cy - 140 * sc, cx + 75 * sc, cy + 140 * sc, screen, outline=None, r=12 * sc)
    if txt: text_c(d, txt, cx, cy, tsz, fill=INK, stroke=None)

def wall_clock(d, cx, cy, minutes, r=150):
    ell(d, cx, cy, r, r, "white", w=10)
    for k in range(12):
        a = k * math.pi / 6
        line(d, [(cx + math.cos(a) * r * .8, cy + math.sin(a) * r * .8), (cx + math.cos(a) * r * .92, cy + math.sin(a) * r * .92)], INK, 6)
    ha = (minutes / 720) * 2 * math.pi - math.pi / 2; ma = (minutes % 60) / 60 * 2 * math.pi - math.pi / 2
    line(d, [(cx, cy), (cx + math.cos(ha) * r * .47, cy + math.sin(ha) * r * .47)], INK, 14)
    line(d, [(cx, cy), (cx + math.cos(ma) * r * .77, cy + math.sin(ma) * r * .77)], (220, 50, 50), 8)
    ell(d, cx, cy, 12, 12, INK, outline=None)

def clock_txt(minutes, ampm=True):
    m = int(minutes) % 1440; hh = m // 60; mm = m % 60
    suf = "AM" if hh < 12 else "PM"; h12 = hh % 12 or 12
    return f"{h12}:{mm:02d} {suf}"

def zzz(d, t, x, y):
    for i in range(3):
        ph = (t * 0.6 + i / 3) % 1
        text_c(d, "Z", x + ph * 120 + i * 10, y - ph * 260, int(50 + 40 * ph), sw=6)

def stars(d, cx, cy, t):
    for i in range(5):
        a = t * 4 + i * 2 * math.pi / 5
        x, y = cx + math.cos(a) * 170, cy + math.sin(a) * 50
        pts = [(x + math.cos(k * math.pi / 5 - math.pi / 2) * (34 if k % 2 == 0 else 14), y + math.sin(k * math.pi / 5 - math.pi / 2) * (34 if k % 2 == 0 else 14)) for k in range(10)]
        poly(d, pts, (255, 220, 50), w=4)

def hearts(d, cx, cy, t):
    for i in range(4):
        ph = (t * 0.7 + i / 4) % 1
        x = cx + (i - 1.5) * 90 + 20 * math.sin(t * 3 + i); y = cy - ph * 300
        s = 30
        ell(d, x - s * .5, y, s * .6, s * .6, (240, 60, 90), outline=None); ell(d, x + s * .5, y, s * .6, s * .6, (240, 60, 90), outline=None)
        poly(d, [(x - s * 1.08, y + 8), (x + s * 1.08, y + 8), (x, y + s * 1.4)], (240, 60, 90), outline=None)

def pizza(d, cx, cy, sc=1.0, bitten=0):
    poly(d, [(cx - 120 * sc, cy - 90 * sc), (cx + 120 * sc, cy - 90 * sc), (cx, cy + 150 * sc)], (250, 200, 80))
    rect(d, cx - 130 * sc, cy - 120 * sc, cx + 130 * sc, cy - 80 * sc, (200, 130, 60), w=6, r=20 * sc)
    for (a, b) in [(-50, -40), (40, -30), (0, 40)]: ell(d, cx + a * sc, cy + b * sc, 22 * sc, 22 * sc, (210, 60, 50), w=4)
    if bitten: ell(d, cx, cy + 150 * sc, 70 * sc * bitten, 70 * sc * bitten, None, outline=None)

def salad(d, cx, cy, sc=1.0):
    for (a, b, c) in [(-60, -40, (90, 190, 80)), (20, -60, (120, 210, 90)), (60, -30, (230, 70, 60)), (-20, -70, (90, 170, 70))]:
        ell(d, cx + a * sc, cy + b * sc, 55 * sc, 40 * sc, c, w=5)
    d.chord([(cx - 150 * sc) * S, (cy - 110 * sc) * S, (cx + 150 * sc) * S, (cy + 110 * sc) * S], 0, 180, fill=(250, 250, 250), outline=INK, width=int(7 * sc) * S)
    line(d, [(cx - 150 * sc, cy), (cx + 150 * sc, cy)], INK, 7 * sc)

def burger(d, cx, cy, sc=1.0):
    d.chord([(cx - 130 * sc) * S, (cy - 120 * sc) * S, (cx + 130 * sc) * S, (cy + 20 * sc) * S], 180, 360, fill=(230, 160, 70), outline=INK, width=int(7 * sc) * S)
    rect(d, cx - 140 * sc, cy - 50 * sc, cx + 140 * sc, cy - 20 * sc, (110, 200, 80), w=5, r=10)
    rect(d, cx - 130 * sc, cy - 25 * sc, cx + 130 * sc, cy + 20 * sc, (120, 60, 40), w=6, r=16)
    rect(d, cx - 130 * sc, cy + 20 * sc, cx + 130 * sc, cy + 60 * sc, (230, 160, 70), w=6, r=18)

def cracker(d, cx, cy, sc=1.0):
    rect(d, cx - 70 * sc, cy - 70 * sc, cx + 70 * sc, cy + 70 * sc, (235, 190, 110), w=6, r=10)
    for i in range(3):
        for j in range(3): ell(d, cx + (i - 1) * 40 * sc, cy + (j - 1) * 40 * sc, 6 * sc, 6 * sc, (180, 130, 70), outline=None)

def plate(d, cx, cy, sc=1.0):
    ell(d, cx, cy, 260 * sc, 70 * sc, "white"); ell(d, cx, cy, 190 * sc, 48 * sc, (240, 240, 245), w=3)

def mic_wave(d, cx, cy, t, n=9, col=(255, 255, 255)):
    for i in range(n):
        h = 30 + 60 * abs(math.sin(t * 9 + i * 1.3))
        rect(d, cx - n * 22 + i * 44, cy - h, cx - n * 22 + i * 44 + 24, cy + h, col, w=4, r=10)

def shaken(img, shake):
    return Image.fromarray(np.roll(np.array(img), int(shake), axis=1)) if shake else img

# ---------- audio ----------
class Mix:
    def __init__(self, dur, seed=1):
        self.N = int(SR * dur); self.A = np.zeros(self.N); self.rng = np.random.default_rng(seed)
    def add(self, sig, t0, gain=1.0):
        i = int(t0 * SR); j = min(self.N, i + len(sig))
        if j > i: self.A[i:j] += sig[: j - i] * gain
    def save(self, path):
        A = self.A / (np.max(np.abs(self.A)) + 1e-9) * 0.89
        with wave.open(path, "wb") as wf:
            wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
            wf.writeframes((A * 32767).astype(np.int16).tobytes())

def tt(dur): return np.arange(int(dur * SR)) / SR
def env(n, a=0.005, r=0.1):
    e = np.ones(n); ai = int(a * SR); ri = int(r * SR)
    if ai: e[:ai] = np.linspace(0, 1, ai)
    if ri: e[-ri:] *= np.linspace(1, 0, ri)
    return e
_rng = np.random.default_rng(7)
def noise(n): return _rng.standard_normal(n)
def lp(x, ms): k = max(1, int(SR * ms / 1000)); return np.convolve(x, np.ones(k) / k, mode="same")

def sfx(name, dur=None):
    if name == "alarm":
        x = tt(dur or 2.5); gate = ((x * 8) % 1 < 0.5).astype(float)
        return np.sign(np.sin(2 * np.pi * 2100 * x)) * gate * 0.25
    if name == "boing":
        x = tt(dur or 0.6); f = 300 * (1 + 0.6 * np.exp(-x * 6) * np.sin(2 * np.pi * 14 * x)) * (1 + x)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 4)
    if name == "whoosh":
        dd = dur or 0.5; x = tt(dd); return lp(noise(len(x)), 2) * np.sin(np.pi * x / dd) ** 2 * 3
    if name == "bonk":
        x = tt(0.35); f = 180 * np.exp(-x * 5)
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * noise(len(x)) * np.exp(-x * 60)) * np.exp(-x * 9)
    if name in ("slide_down", "slide_up"):
        dd = dur or 1.0; x = tt(dd)
        f0, f1 = (1400, 300) if name == "slide_down" else (300, 1800)
        f = np.geomspace(f0, f1, len(x)) * (1 + 0.02 * np.sin(2 * np.pi * 6 * x))
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(x), 0.05, 0.1) * 0.6
    if name == "scream":
        dd = dur or 1.6; x = tt(dd); f = 500 + 500 * np.minimum(1, x * 3) + 60 * np.sin(2 * np.pi * 9 * x)
        s = 2 * ((np.cumsum(f) / SR) % 1) - 1
        return lp(s, 0.14) * env(len(x), 0.03, 0.4) * 0.5
    if name == "snore":
        dd = dur or 1.6; x = tt(dd)
        return lp(noise(len(x)), 4) * (0.5 + 0.5 * np.sin(2 * np.pi * 35 * x)) * np.sin(np.pi * x / dd) * 2
    if name == "rimshot":
        x = tt(0.5)
        tom = np.sin(2 * np.pi * np.cumsum(220 * np.exp(-x * 3)) / SR) * np.exp(-x * 12)
        sn = noise(len(x)) * np.exp(-x * 18) * 0.5
        cr = np.diff(noise(int(1.2 * SR)), prepend=0) * np.exp(-tt(1.2) * 3) * 0.25
        out = np.zeros(int(1.8 * SR)); out[: len(x)] += tom * 0.7
        o2 = int(0.25 * SR); out[o2:o2 + len(x)] += tom * 0.7 + sn
        o3 = int(0.55 * SR); out[o3:o3 + len(cr)] += cr + np.pad(sn, (0, len(cr) - len(sn)))
        return out
    if name == "pop":
        x = tt(0.12); return np.sin(2 * np.pi * np.cumsum(np.linspace(400, 1400, len(x))) / SR) * np.exp(-x * 30)
    if name == "ding":
        x = tt(1.0); return (np.sin(2 * np.pi * 1320 * x) + 0.5 * np.sin(2 * np.pi * 2640 * x)) * np.exp(-x * 4) * 0.5
    if name == "notify":
        out = np.zeros(int(0.5 * SR)); x = tt(0.18)
        for k, f in enumerate([880, 1320]):
            s = np.sin(2 * np.pi * f * x) * np.exp(-x * 18); i = int(k * 0.12 * SR); out[i:i + len(s)] += s
        return out * 0.6
    if name == "crickets":
        dd = dur or 3.0; x = tt(dd)
        chirp = ((x * 3) % 1 < 0.25) * (np.sin(2 * np.pi * 60 * x) > 0)
        return np.sin(2 * np.pi * 4300 * x) * chirp * 0.18
    if name == "sadtrombone":
        out = np.zeros(int(2.4 * SR))
        for k, f in enumerate([392, 370, 349, 330]):
            dd = 0.45 if k < 3 else 1.2; x = tt(dd)
            ff = f * (1 + (0.03 * np.sin(2 * np.pi * 6 * x) if k == 3 else 0))
            s = 2 * ((np.cumsum(np.full(len(x), 1.0) * ff) / SR) % 1) - 1
            s = lp(s, 0.4) * env(len(x), 0.02, 0.1)
            i = int(k * 0.45 * SR); out[i:i + len(s)] += s[: len(out) - i]
        return out * 0.6
    if name == "gasp":
        dd = 0.5; x = tt(dd); return lp(noise(len(x)), 0.3) * np.sin(np.pi * x / dd) ** 0.5 * np.linspace(0.4, 1, len(x)) * 0.6
    if name == "crunch":
        out = np.zeros(int(0.6 * SR))
        for k in range(4):
            x = tt(0.08); s = noise(len(x)) * np.exp(-x * 50); i = int(k * 0.13 * SR); out[i:i + len(s)] += s
        return out * 0.7
    if name == "tick":
        out = np.zeros(int((dur or 2.0) * SR))
        for k in range(int((dur or 2.0) * 4)):
            x = tt(0.03); s = np.sin(2 * np.pi * 3000 * x) * np.exp(-x * 200); i = int(k * 0.25 * SR); out[i:i + len(s)] += s
        return out * 0.5
    if name == "drumroll":
        dd = dur or 1.5; x = tt(dd); return noise(len(x)) * (0.5 + 0.5 * np.sin(2 * np.pi * 28 * x)) * np.linspace(0.3, 1, len(x)) * 0.4
    if name == "bark":
        x = tt(0.22); f = 500 * np.exp(-x * 4)
        s = 2 * ((np.cumsum(f) / SR) % 1) - 1
        return (lp(s, 0.3) + 0.3 * lp(noise(len(x)), 0.2)) * env(len(x), 0.005, 0.1)
    if name == "squeak":
        x = tt(0.25); f = 1800 + 800 * np.sin(np.pi * x / 0.25); return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(x), 0.01, 0.08) * 0.5
    raise ValueError(name)

NOTES = {"C": 261.6, "D": 293.7, "E": 329.6, "F": 349.2, "G": 392.0, "A": 440.0, "B": 493.9}
def pluck(f, dur=0.3):
    x = tt(dur)
    return (np.sin(2 * np.pi * f * x) + 0.4 * np.sin(4 * np.pi * f * x) + 0.2 * np.sin(6 * np.pi * f * x)) * np.exp(-x * 9)
def music(m, t0, t1, gain, bpm=132, style=0):
    beat = 60 / bpm
    progs = [[("C", "E", "G"), ("A", "C", "E"), ("F", "A", "C"), ("G", "B", "D")],
             [("F", "A", "C"), ("G", "B", "D"), ("E", "G", "B"), ("A", "C", "E")],
             [("C", "E", "G"), ("G", "B", "D"), ("A", "C", "E"), ("F", "A", "C")]]
    mels = [["E", "G", "A", "G", "E", "D", "C", "D"], ["C", "D", "E", "G", "A", "G", "E", "D"], ["G", "E", "C", "E", "G", "A", "G", "E"]]
    chords = progs[style % 3]; mel = mels[style % 3]
    b = 0; t = t0
    while t < t1:
        ch = chords[(b // 4) % 4]
        m.add(pluck(NOTES[ch[0]] / 4, 0.35) * 0.9, t, gain)
        if b % 2 == 1:
            for n in ch: m.add(pluck(NOTES[n], 0.18) * 0.35, t, gain)
        m.add(pluck(NOTES[mel[b % 8]] * 2, 0.2) * 0.25, t + beat / 2, gain)
        b += 1; t += beat

# ---------- render ----------
def render(frame_fn, mix, out, dur=30.0, cover_t=None, preview=None):
    mix.save(out + ".wav")
    def fr(t):
        img = Image.new("RGB", (W * S, H * S)); d = ImageDraw.Draw(img)
        shake = frame_fn(d, img, t) or 0
        return shaken(img.resize((W, H), Image.LANCZOS), shake)
    if preview:
        ims = [fr(ts).resize((270, 480)) for ts in preview]
        sheet = Image.new("RGB", (270 * 6, 480 * ((len(ims) + 5) // 6)), "white")
        for i, im in enumerate(ims): sheet.paste(im, ((i % 6) * 270, (i // 6) * 480))
        sheet.save(out + "_sheet.png"); return
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", out + ".wav", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out + ".mp4"], stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)): p.stdin.write(fr(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    if cover_t is not None: fr(cover_t).save(out + "_cover.jpg", quality=92)
