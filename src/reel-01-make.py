import math, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
W, H, S, FPS, DUR = 1080, 1920, 2, 30, 30.0
SR = 44100
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
fonts = {}
def F(sz):
    if sz not in fonts: fonts[sz] = ImageFont.truetype(FB, sz * S)
    return fonts[sz]

ORANGE = (245, 150, 50); DARKO = (200, 100, 25); CREAM = (255, 228, 190)
INK = (30, 20, 20); PINK = (240, 120, 140)

def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def P(x, y): return (x * S, y * S)

def ell(d, cx, cy, rx, ry, fill, outline=INK, w=6):
    d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], fill=fill, outline=outline, width=w * S)

def poly(d, pts, fill, outline=INK, w=6):
    d.polygon([P(x, y) for x, y in pts], fill=fill, outline=outline, width=w * S)

def line(d, pts, fill=INK, w=6):
    d.line([P(x, y) for x, y in pts], fill=fill, width=w * S, joint="curve")

def cat_head(d, cx, cy, sc=1.0, eyes="open", mouth="flat", frazzle=0, t=0.0, look=0):
    r = 170 * sc
    # ears
    for sgn in (-1, 1):
        ex = cx + sgn * r * 0.62
        poly(d, [(ex - sgn * r * 0.38, cy - r * 0.55), (ex + sgn * r * 0.25, cy - r * 1.25), (ex + sgn * r * 0.38, cy - r * 0.35)], ORANGE)
        poly(d, [(ex - sgn * r * 0.18, cy - r * 0.6), (ex + sgn * r * 0.2, cy - r * 1.05), (ex + sgn * r * 0.25, cy - r * 0.5)], PINK, outline=None)
    # frazzled fur spikes
    if frazzle:
        n = 14
        pts = []
        for i in range(n * 2):
            a = math.pi * 2 * i / (n * 2)
            rr = r * (1.0 if i % 2 else 1.0 + 0.22 * frazzle + 0.04 * math.sin(t * 40 + i))
            pts.append((cx + math.cos(a) * rr * 1.08, cy + math.sin(a) * rr * 0.95))
        poly(d, pts, ORANGE)
    ell(d, cx, cy, r * 1.08, r * 0.95, ORANGE)
    # stripes
    for k in (-1, 0, 1):
        line(d, [(cx + k * r * 0.25, cy - r * 0.93), (cx + k * r * 0.2, cy - r * 0.65)], DARKO, 10)
    ell(d, cx, cy + r * 0.35, r * 0.55, r * 0.4, CREAM, outline=None)
    ey = cy - r * 0.1; exo = r * 0.42
    for sgn in (-1, 1):
        ex = cx + sgn * exo
        if eyes == "closed":
            d.arc([(ex - r * .2) * S, (ey - r * .12) * S, (ex + r * .2) * S, (ey + r * .14) * S], 10, 170, fill=INK, width=int(8 * sc) * S)
        elif eyes == "annoyed":
            ell(d, ex, ey, r * .2, r * .2, "white")
            ell(d, ex + look * r * .06, ey + r * .05, r * .09, r * .11, INK, outline=None)
            d.rectangle([(ex - r * .24) * S, (ey - r * .24) * S, (ex + r * .24) * S, (ey - r * .02) * S], fill=ORANGE)
            line(d, [(ex - r * .22, ey - r * .02), (ex + r * .22, ey - r * .02)], INK, int(7 * sc))
        elif eyes == "huge":
            ell(d, ex, ey, r * .3, r * .34, "white")
            pr = r * (.06 + .015 * math.sin(t * 50))
            ell(d, ex, ey, pr, pr, INK, outline=None)
        elif eyes == "tired":
            twitch = (sgn == 1) and (int(t * 8) % 3 == 0)
            ell(d, ex, ey, r * .2, r * .2, "white")
            ell(d, ex, ey + r * .04, r * .08, r * .08, INK, outline=None)
            lid = r * (.06 if not twitch else .14)
            d.rectangle([(ex - r * .24) * S, (ey - r * .24) * S, (ex + r * .24) * S, (ey - r * .2 + lid + r * .1) * S], fill=ORANGE)
            line(d, [(ex - r * .2, ey - r * .1 + lid), (ex + r * .2, ey - r * .1 + lid)], INK, int(6 * sc))
            d.arc([(ex - r * .2) * S, (ey + r * .12) * S, (ex + r * .2) * S, (ey + r * .32) * S], 20, 160, fill=(150, 90, 120), width=int(5 * sc) * S)
        else:
            ell(d, ex, ey, r * .2, r * .22, "white")
            ell(d, ex + look * r * .07, ey, r * .1, r * .12, INK, outline=None)
    # nose
    poly(d, [(cx - r * .09, cy + r * .17), (cx + r * .09, cy + r * .17), (cx, cy + r * .27)], PINK, w=4)
    my = cy + r * .32
    if mouth == "scream":
        ell(d, cx, my + r * .22, r * .2, r * .26, (120, 20, 40))
        ell(d, cx, my + r * .36, r * .1, r * .08, PINK, outline=None)
    elif mouth == "sleep":
        ell(d, cx, my + r * .05, r * .05, r * .05, (120, 20, 40), w=4)
    elif mouth == "smirk":
        d.arc([(cx - r * .3) * S, (my - r * .2) * S, (cx + r * .1) * S, (my + r * .12) * S], 20, 150, fill=INK, width=int(6 * sc) * S)
    else:
        d.arc([(cx - r * .17) * S, (my - r * .1) * S, (cx) * S, (my + r * .06) * S], 0, 180, fill=INK, width=int(6 * sc) * S)
        d.arc([(cx) * S, (my - r * .1) * S, (cx + r * .17) * S, (my + r * .06) * S], 0, 180, fill=INK, width=int(6 * sc) * S)
    for sgn in (-1, 1):
        for k in (-1, 0, 1):
            line(d, [(cx + sgn * r * .45, cy + r * .3 + k * r * .07), (cx + sgn * r * 1.15, cy + r * .25 + k * r * .16)], INK, max(2, int(4 * sc)))

def text_c(d, txt, cx, cy, sz, fill="white", stroke=INK, sw=10, scale=1.0):
    f = F(max(8, int(sz * scale)))
    lines = txt.split("\n")
    lh = f.size * 1.12
    y0 = cy * S - lh * len(lines) / 2
    for i, l in enumerate(lines):
        d.text((cx * S, y0 + i * lh + lh / 2), l, font=f, fill=fill, anchor="mm", stroke_width=int(sw * S * scale), stroke_fill=stroke)

def pop(t, t0, dur=0.25):
    if t < t0: return 0
    x = min(1, (t - t0) / dur)
    return 1 + 0.25 * math.sin(x * math.pi) * (1 - x) if x < 1 else 1.0

def caption(d, t, txt, t0, y=330, sz=86, fill="white"):
    s = pop(t, t0)
    if s: text_c(d, txt, W / 2, y, sz, fill=fill, scale=s)

def bubble(d, txt, cx, cy, tail, sz=70):
    f = F(sz)
    bw = d.textlength(max(txt.split("\n"), key=len), font=f) / S + 80
    bh = sz * 1.3 * len(txt.split("\n")) + 50
    d.rounded_rectangle([(cx - bw / 2) * S, (cy - bh / 2) * S, (cx + bw / 2) * S, (cy + bh / 2) * S], radius=50 * S, fill="white", outline=INK, width=7 * S)
    poly(d, [(cx - 30, cy + bh / 2 - 5), (cx + 30, cy + bh / 2 - 5), tail], "white", w=7)
    d.rectangle([(cx - 26) * S, (cy + bh / 2 - 14) * S, (cx + 26) * S, (cy + bh / 2) * S], fill="white")
    text_c(d, txt, cx, cy, sz, fill=INK, stroke=None, sw=0)

def bedroom(d):
    d.rectangle([0, 0, W * S, H * S], fill=(110, 130, 200))
    d.rectangle([0, 1350 * S, W * S, H * S], fill=(90, 70, 110))
    d.rounded_rectangle([120 * S, 620 * S, 480 * S, 980 * S], radius=20 * S, fill=(40, 50, 100), outline=INK, width=8 * S)
    for (x, y) in [(180, 700), (300, 760), (420, 680), (230, 880), (390, 900)]:
        ell(d, x, y, 6, 6, (255, 250, 200), outline=None)
    ell(d, 380, 730, 40, 40, (255, 245, 180), outline=None)
    line(d, [(300, 620), (300, 980)], INK, 8); line(d, [(120, 800), (480, 800)], INK, 8)

def bed(d):
    d.rounded_rectangle([60 * S, 1150 * S, 860 * S, 1500 * S], radius=40 * S, fill=(150, 90, 60), outline=INK, width=8 * S)
    d.rounded_rectangle([90 * S, 1110 * S, 830 * S, 1330 * S], radius=60 * S, fill=(240, 240, 250), outline=INK, width=6 * S)

def blanket(d, breathe):
    d.rounded_rectangle([250 * S, (1180 - breathe) * S, 840 * S, 1420 * S], radius=90 * S, fill=(90, 170, 140), outline=INK, width=8 * S)
    for i in range(4):
        line(d, [(330 + i * 130, 1200 - breathe), (300 + i * 130, 1410)], (70, 140, 115), 8)

def clock(d, cx, cy, txt, shake=0, rot=0):
    img = Image.new("RGBA", (360 * S, 300 * S), (0, 0, 0, 0)); g = ImageDraw.Draw(img)
    g.rounded_rectangle([30 * S, 60 * S, 330 * S, 260 * S], radius=40 * S, fill=(230, 60, 60), outline=INK, width=8 * S)
    for sx in (85, 275):
        g.ellipse([(sx - 40) * S, 10 * S, (sx + 40) * S, 90 * S], fill=(250, 210, 60), outline=INK, width=7 * S)
    g.rounded_rectangle([65 * S, 100 * S, 295 * S, 220 * S], radius=20 * S, fill=(25, 25, 35))
    g.text((180 * S, 160 * S), txt, font=F(80), fill=(120, 255, 140), anchor="mm")
    if rot: img = img.rotate(rot, resample=Image.BICUBIC, expand=False)
    return img, (int((cx - 180 + shake) * S), int((cy - 150) * S))

def nightstand(d):
    d.rectangle([800 * S, 1180 * S, 1060 * S, 1500 * S], fill=(120, 80, 50), outline=INK, width=8 * S)
    line(d, [(800, 1330), (1060, 1330)], INK, 6)
    ell(d, 930, 1260, 20, 12, (250, 210, 60), w=4)

def zzz(d, t, x, y):
    for i in range(3):
        ph = (t * 0.6 + i / 3) % 1
        text_c(d, "Z", x + ph * 120 + i * 10, y - ph * 260, 50 + 40 * ph, fill=(255, 255, 255), sw=6)

def stars(d, cx, cy, t):
    for i in range(5):
        a = t * 4 + i * 2 * math.pi / 5
        x, y = cx + math.cos(a) * 170, cy + math.sin(a) * 50
        pts = []
        for k in range(10):
            rr = 34 if k % 2 == 0 else 14
            b = k * math.pi / 5 - math.pi / 2
            pts.append((x + math.cos(b) * rr, y + math.sin(b) * rr))
        poly(d, pts, (255, 220, 50), w=4)

def wall_clock(d, cx, cy, minutes):
    ell(d, cx, cy, 150, 150, "white", w=10)
    for k in range(12):
        a = k * math.pi / 6
        line(d, [(cx + math.cos(a) * 120, cy + math.sin(a) * 120), (cx + math.cos(a) * 138, cy + math.sin(a) * 138)], INK, 6)
    ha = (minutes / 720) * 2 * math.pi - math.pi / 2
    ma = (minutes % 60) / 60 * 2 * math.pi - math.pi / 2
    line(d, [(cx, cy), (cx + math.cos(ha) * 70, cy + math.sin(ha) * 70)], INK, 14)
    line(d, [(cx, cy), (cx + math.cos(ma) * 115, cy + math.sin(ma) * 115)], (220, 50, 50), 8)
    ell(d, cx, cy, 12, 12, INK, outline=None)

def office(d):
    d.rectangle([0, 0, W * S, H * S], fill=(235, 220, 170))
    for x in range(0, W, 140):
        line(d, [(x, 0), (x, 1300)], (225, 205, 150), 4)
    d.rectangle([0, 1300 * S, W * S, H * S], fill=(150, 150, 165))
    d.rounded_rectangle([640 * S, 560 * S, 960 * S, 860 * S], radius=10 * S, fill=(90, 160, 90), outline=INK, width=8 * S)
    text_c(d, "MONDAY", 800, 710, 52, fill=(255, 255, 255), sw=5)

def desk_scene(d, t, lt):
    office(d)
    # body
    ell(d, 470, 1270, 230, 200, ORANGE)
    ell(d, 470, 1310, 130, 140, CREAM, outline=None)
    d.rectangle([0, 1330 * S, W * S, 1420 * S], fill=(170, 110, 70), outline=INK, width=8 * S)
    d.rectangle([60 * S, 1420 * S, 120 * S, 1920 * S], fill=(140, 90, 55), outline=INK, width=8 * S)
    d.rectangle([960 * S, 1420 * S, 1020 * S, 1920 * S], fill=(140, 90, 55), outline=INK, width=8 * S)
    # laptop
    poly(d, [(80, 1330), (360, 1330), (330, 1130), (110, 1130)], (180, 185, 200))
    # mug
    bob = math.sin(lt * 6) * 4
    d.rounded_rectangle([720 * S, (1180 + bob) * S, 860 * S, (1330) * S], radius=16 * S, fill="white", outline=INK, width=8 * S)
    d.arc([830 * S, (1210 + bob) * S, 910 * S, (1290 + bob) * S], -90, 90, fill=INK, width=8 * S)
    text_c(d, "#1", 790, 1255 + bob, 46, fill=(220, 50, 50), stroke=None, sw=0)
    for i in range(3):
        ph = (lt * 0.8 + i / 3) % 1
        line(d, [(750 + i * 30, 1160 - ph * 120), (760 + i * 30, 1130 - ph * 120)], (200, 200, 200), 8)
    ell(d, 680, 1250 + bob, 55, 40, ORANGE)  # paw on mug
    cat_head(d, 470, 960, 1.0, eyes="tired", mouth="smirk", frazzle=1, t=t)

# ---------- scenes ----------
def frame(t):
    img = Image.new("RGB", (W * S, H * S)); d = ImageDraw.Draw(img)
    shake = 0
    if t < 9.0:
        bedroom(d); bed(d); nightstand(d)
        br = 10 * math.sin(t * 2.5)
        blanket(d, br)
        if t < 4.0:
            cat_head(d, 300, 1040 - br * 0.3, 0.95, eyes="closed", mouth="sleep", t=t)
            zzz(d, t, 420, 860)
            ring = t >= 1.2
            sh = 10 * math.sin(t * 90) if ring else 0
            c, pos = clock(d, 930, 1100, "6:00", shake=sh)
            img.paste(c, pos, c)
            if ring:
                text_c(d, "RING RING!", 820 + sh, 880, 70, fill=(255, 230, 60), scale=pop(t, 1.2))
            caption(d, t, "POV: your alarm on\na MONDAY morning", 0.15)
        else:
            lt = t - 4.0
            look = 1 if lt > 0.5 else 0
            cat_head(d, 300, 1040, 0.95, eyes="annoyed", mouth="flat", t=t, look=look)
            if lt < 2.6:
                sh = 10 * math.sin(t * 90)
                c, pos = clock(d, 930, 1100, "6:00", shake=sh)
                img.paste(c, pos, c)
            if lt >= 0.9 and lt < 2.6:
                bubble(d, "No.", 300, 690, (330, 860), sz=90)
            if lt >= 2.4 and lt < 3.0:  # paw swipe
                k = ease((lt - 2.4) / 0.25)
                ell(d, 520 + k * 380, 1150 - k * 60, 70, 50, ORANGE)
                for i in range(3):
                    line(d, [(470 + k * 300, 1080 + i * 50), (300 + k * 300, 1080 + i * 50)], (255, 255, 255), 8)
            if lt >= 2.6:
                k = (lt - 2.6) / 0.8
                if k < 1:
                    c, pos = clock(d, 930 + k * 500, 1100 - 700 * k + 500 * k * k, "6:00", rot=-k * 720)
                    img.paste(c, pos, c)
                if lt >= 3.5:
                    text_c(d, "BONK", 860, 520, 120, fill=(255, 90, 60), scale=pop(t, 7.5))
            caption(d, t, "Absolutely not.", 4.9, y=330)
    elif t < 15.0:
        lt = t - 9.0
        bedroom(d); bed(d); nightstand(d)
        br = 10 * math.sin(t * 2.5)
        blanket(d, br)
        cat_head(d, 300, 1040 - br * 0.3, 0.95, eyes="closed", mouth="sleep", t=t)
        zzz(d, t, 420, 860)
        if lt < 2.5:
            bubble(d, "just 5 more\nminutes...", 340, 640, (330, 860), sz=62)
        spin = ease((lt - 2.5) / 3.0)
        mins = 360 + spin * 167
        wall_clock(d, 760, 480, mins)
        hh, mm = int(mins // 60), int(mins % 60)
        text_c(d, f"{hh}:{mm:02d} AM", 760, 700, 64, fill=(255, 255, 255))
        caption(d, t, "*5 minutes later*", 11.5, y=260, sz=80, fill=(255, 230, 60))
    elif t < 21.0:
        lt = t - 15.0
        if lt < 3.2:
            shake = 18 * math.sin(lt * 70) * (1 - lt / 3.2)
            d.rectangle([0, 0, W * S, H * S], fill=(230, 60, 60))
            for i in range(24):  # burst rays
                a = i * math.pi / 12 + lt * 0.5
                poly(d, [(540, 1000), (540 + math.cos(a) * 1600, 1000 + math.sin(a) * 1600), (540 + math.cos(a + 0.13) * 1600, 1000 + math.sin(a + 0.13) * 1600)], (250, 110, 60), outline=None)
            cat_head(d, 540, 1050, 1.6 + 0.1 * ease(lt / 0.4), eyes="huge", mouth="scream", frazzle=1.4, t=t)
            caption(d, t, "8:47?!?!", 15.05, y=380, sz=170, fill=(255, 240, 60))
        else:
            k = (lt - 3.2) / 2.8
            d.rectangle([0, 0, W * S, H * S], fill=(250, 220, 90))
            for i in range(14):
                y = 300 + i * 110
                line(d, [(0, y), (W, y)], (240, 190, 60), 10)
            x = -300 + ease(min(1, k * 1.6)) * 1700
            for i in range(6):
                line(d, [(x - 250 - i * 40, 1000 + (i - 3) * 60), (x - 600 - i * 60, 1000 + (i - 3) * 60)], INK, 10)
            ell(d, x - 100, 1080, 200, 110, ORANGE)
            cat_head(d, x + 60, 960, 0.9, eyes="huge", mouth="scream", frazzle=1, t=t)
            caption(d, t, "ZOOOOOM", 18.3, y=520, sz=150, fill=(255, 255, 255))
    else:
        lt = t - 21.0
        desk_scene(d, t, lt)
        caption(d, t, "Me at 9:00 acting like\nI've been up for hours", 21.15, y=330, sz=78)
        if lt > 5.3:
            text_c(d, "Totally fine.", 540, 1620, 80, fill=(255, 255, 255), scale=pop(t, 26.3))
        if lt > 6.8:
            d.rectangle([0, 1700 * S, W * S, 1860 * S], fill=(20, 20, 20))
            text_c(d, "Tag someone who does this", 540, 1780, 60, fill=(255, 230, 60), sw=0, stroke=None, scale=pop(t, 27.8))
    out = img.resize((W, H), Image.LANCZOS) if S != 1 else img
    if shake:
        out = Image.fromarray(np.roll(np.array(out), int(shake), axis=1))
    return out

# ---------- audio ----------
N = int(SR * DUR)
A = np.zeros(N)
def add(sig, t0, gain=1.0):
    i = int(t0 * SR); j = min(N, i + len(sig)); A[i:j] += sig[: j - i] * gain
def tt(dur): return np.arange(int(dur * SR)) / SR
def env(n, a=0.005, r=0.1):
    e = np.ones(n); ai = int(a * SR); ri = int(r * SR)
    if ai: e[:ai] = np.linspace(0, 1, ai)
    if ri: e[-ri:] *= np.linspace(1, 0, ri)
    return e
rng = np.random.default_rng(1)

def alarm(dur):
    x = tt(dur); gate = ((x * 8) % 1 < 0.5).astype(float)
    return np.sign(np.sin(2 * np.pi * 2100 * x)) * gate * 0.25
def boing(dur=0.6, f0=300):
    x = tt(dur); f = f0 * (1 + 0.6 * np.exp(-x * 6) * np.sin(2 * np.pi * 14 * x)) * (1 + x)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 4)
def whoosh(dur=0.5):
    n = rng.standard_normal(int(dur * SR)); x = tt(dur)
    k = int(SR * 0.002); out = np.convolve(n, np.ones(k) / k, mode="same")
    return out * np.sin(np.pi * x / dur) ** 2 * 3
def bonk():
    x = tt(0.35); f = 180 * np.exp(-x * 5)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * rng.standard_normal(len(x)) * np.exp(-x * 60)) * np.exp(-x * 9)
def slide(dur, f0, f1):
    x = tt(dur); f = np.geomspace(f0, f1, len(x)) * (1 + 0.02 * np.sin(2 * np.pi * 6 * x))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(x), 0.05, 0.1) * 0.6
def scream(dur=1.6):
    x = tt(dur); f = 500 + 500 * np.minimum(1, x * 3) + 60 * np.sin(2 * np.pi * 9 * x)
    ph = np.cumsum(f) / SR
    s = 2 * (ph % 1) - 1
    s = np.convolve(s, np.ones(6) / 6, mode="same")
    return s * env(len(x), 0.03, 0.4) * 0.5
def snore(dur=1.6):
    n = rng.standard_normal(int(dur * SR)); x = tt(dur)
    k = int(SR * 0.004); out = np.convolve(n, np.ones(k) / k, mode="same")
    return out * (0.5 + 0.5 * np.sin(2 * np.pi * 35 * x)) * np.sin(np.pi * x / dur) * 2
def rimshot():
    x = tt(0.5)
    tom = np.sin(2 * np.pi * np.cumsum(220 * np.exp(-x * 3)) / SR) * np.exp(-x * 12)
    snare = rng.standard_normal(len(x)) * np.exp(-x * 18) * 0.5
    crash = rng.standard_normal(int(1.2 * SR)); crash = np.diff(crash, prepend=0) * np.exp(-tt(1.2) * 3) * 0.25
    out = np.zeros(int(1.8 * SR)); out[: len(x)] += tom * 0.7
    o2 = int(0.25 * SR); out[o2:o2 + len(x)] += tom * 0.7 + snare
    o3 = int(0.55 * SR); out[o3:o3 + len(crash)] += crash + np.pad(snare, (0, len(crash) - len(snare)))
    return out
def pluck(f, dur=0.3):
    x = tt(dur)
    return (np.sin(2 * np.pi * f * x) + 0.4 * np.sin(4 * np.pi * f * x) + 0.2 * np.sin(6 * np.pi * f * x)) * np.exp(-x * 9)
def pop_sfx():
    x = tt(0.12); return np.sin(2 * np.pi * np.cumsum(np.linspace(400, 1400, len(x))) / SR) * np.exp(-x * 30)

# music bed: bouncy 2-bar loop, 132bpm
bpm = 132; beat = 60 / bpm
notes = {"C": 261.6, "D": 293.7, "E": 329.6, "F": 349.2, "G": 392.0, "A": 440.0, "B": 493.9}
chords = [("C", "E", "G"), ("A", "C", "E"), ("F", "A", "C"), ("G", "B", "D")]
mel = ["E", "G", "A", "G", "E", "D", "C", "D"]
def music(t0, t1, gain):
    b = 0; t = t0
    while t < t1:
        ch = chords[(b // 4) % 4]
        root = notes[ch[0]] / 2
        add(pluck(root / 2, 0.35) * 0.9, t, gain)
        if b % 2 == 1:
            for n in ch: add(pluck(notes[n], 0.18) * 0.35, t, gain)
        add(pluck(notes[mel[b % 8]] * 2, 0.2) * 0.25, t + beat / 2, gain)
        b += 1; t += beat

music(0.0, 1.2, 0.18); music(4.0, 9.0, 0.10); music(9.0, 15.0, 0.08); music(18.2, 21.0, 0.2); music(21.0, 30.0, 0.14)
add(snore(1.2), 0.0, 0.25)
add(alarm(2.8), 1.2, 0.5); add(alarm(2.6), 4.0, 0.25)
add(pop_sfx(), 0.15, 0.6); add(pop_sfx(), 4.9, 0.6); add(boing(0.5, 260), 4.9, 0.6)
add(whoosh(0.4), 6.4, 0.6); add(bonk(), 7.45, 0.9); add(boing(0.8, 500), 7.6, 0.4)
add(snore(1.6), 9.4, 0.3); add(snore(1.6), 11.0, 0.3)
add(slide(3.0, 1400, 300), 11.5, 0.6); add(pop_sfx(), 11.5, 0.5)
add(bonk(), 15.0, 0.7); add(scream(2.2), 15.05, 0.7)
add(whoosh(1.0), 18.3, 0.9); add(slide(0.9, 300, 1800), 18.4, 0.4)
add(pop_sfx(), 21.15, 0.6); add(rimshot(), 26.3, 0.7); add(pop_sfx(), 27.8, 0.5)
A = A / (np.max(np.abs(A)) + 1e-9) * 0.89
with wave.open(OUT + ".wav", "wb") as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((A * 32767).astype(np.int16).tobytes())

# ---------- render ----------
if "--preview" in sys.argv:
    for ts in [0.5, 2, 5.5, 6.7, 8, 10, 13, 16, 19.5, 24, 29]:
        frame(ts).save(f"{OUT}_p{ts}.png")
    sys.exit()
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-i", OUT + ".wav", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                      "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT + ".mp4"], stdin=subprocess.PIPE)
for i in range(int(DUR * FPS)):
    p.stdin.write(frame(i / FPS).tobytes())
p.stdin.close(); p.wait()
frame(15.6).save(OUT + "_cover.jpg", quality=92)
