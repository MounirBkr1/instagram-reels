"""Make eye-catching 1080x1920 thumbnails for reels 21-30 (same style as thumbs.py).
Layout keeps everything important inside the centre 1080x1080 square (y 420-1500),
so the Instagram grid crop still shows the hook, the character and the punchline."""
import math, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H = 1080, 1920
SAFE_T, SAFE_B = 420, 1500
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
FRAMES = sys.argv[1]   # dir with 01.png..20.png (full frames)
OUT = sys.argv[2]

PAL = {
    "A": ("#FFD400", "#FFB300"), "B": ("#35C8FF", "#1695E6"), "C": ("#FF5AA8", "#E8338A"),
    "D": ("#8A4DF0", "#6630CC"), "E": ("#FF5040", "#DD2A1E"), "F": ("#44DE8A", "#1FB463"),
}
# n: (slug, palette, crop centre in 200x355 preview coords, label, big text, emoji)
R = {
    21: ("penguin-1-percent-battery", "E", (100, 210), "MY PHONE AT 1%", "WHERE IS MY CHARGER?!", "🔋"),
    22: ("dog-who-ate-the-cake", "C", (100, 210), "MOM: \"WHO ATE THE CAKE?\"", "WASN'T ME.", "🎂"),
    23: ("frog-fridge-visits", "F", (100, 208), "FRIDGE VISIT #9", "MAYBE NEW FOOD SPAWNED?", "👀"),
    24: ("bear-camera-off", "E", (100, 218), "CAMERA OFF, EATING CHIPS", "BOSS: \"YOUR THOUGHTS?\"", "💻"),
    25: ("pig-group-photo", "C", (100, 212), "FRIEND POSTED THE GROUP PHOTO", "DELETE IT. NOW.", "🤧"),
    26: ("fox-quiet-snack", "D", (100, 205), "OPENING A SNACK QUIETLY AT 2 AM", "*CRINKLE CRINKLE*", "🤫"),
    27: ("bunny-cancelled-plans", "D", (100, 190), "THEY CANCELLED THE PLANS", "SECRETLY THRILLED", "🥳"),
    28: ("panda-love-you-boss", "B", (100, 212), "TEXTED MY BOSS \"LOVE YOU\"", "NO NO NO NO", "📱"),
    29: ("cat-elevator-stranger", "B", (100, 160), "ELEVATOR WITH A STRANGER", "WHY DID I SAY THAT", "😬"),
    30: ("duck-self-checkout", "A", (100, 215), "ME AT SELF-CHECKOUT", "UNEXPECTED ITEM?!", "🛒"),
}
def sunburst(c1, c2, cx=540, cy=1000, rays=28):
    im = Image.new("RGB", (W, H), c1)
    d = ImageDraw.Draw(im)
    R_ = 2600
    for i in range(rays):
        if i % 2:
            continue
        a0 = 2 * math.pi * i / rays
        a1 = 2 * math.pi * (i + 1) / rays
        d.polygon([(cx, cy), (cx + R_ * math.cos(a0), cy + R_ * math.sin(a0)),
                   (cx + R_ * math.cos(a1), cy + R_ * math.sin(a1))], fill=c2)
    # soft vignette for depth
    v = Image.new("L", (W, H), 0)
    ImageDraw.Draw(v).ellipse((-500, -300, W + 500, H + 300), fill=255)
    v = v.filter(ImageFilter.GaussianBlur(220))
    dark = Image.new("RGB", (W, H), "#000000")
    return Image.composite(im, Image.blend(im, dark, 0.45), v)


def wrap(text, font, maxw, d):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines


def fit_big(text, d, maxw=980, maxlines=2, start=170, minsize=90):
    s = start
    while s >= minsize:
        f = ImageFont.truetype(FB, s)
        lines = wrap(text, f, maxw, d)
        if len(lines) <= maxlines and all(d.textlength(l, font=f) <= maxw for l in lines):
            return f, lines
        s -= 6
    f = ImageFont.truetype(FB, minsize)
    return f, wrap(text, f, maxw, d)


def make(n):
    slug, pal, (px, py), label, big, emo = R[n]
    c1, c2 = PAL[pal]
    frame = Image.open(f"{FRAMES}/{n:02d}.png").convert("RGB")
    frame = ImageEnhance.Color(frame).enhance(1.15)
    im = sunburst(c1, c2)

    # --- card: crop around the character, white border, slight tilt, drop shadow
    cx, cy = px * 5.4, py * 5.4
    cw, ch = 1000, 907
    box = (int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))
    crop = frame.crop(box).resize((900, 816), Image.LANCZOS)
    b = 16
    card = Image.new("RGBA", (crop.width + 2 * b + 8, crop.height + 2 * b + 8), (0, 0, 0, 0))
    cd = ImageDraw.Draw(card)
    cd.rounded_rectangle((0, 0, card.width - 1, card.height - 1), 40, fill="#111111")
    cd.rounded_rectangle((4, 4, card.width - 5, card.height - 5), 36, fill="#FFFFFF")
    m = Image.new("L", crop.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, crop.width - 1, crop.height - 1), 26, fill=255)
    card.paste(crop, (b + 4, b + 4), m)
    ang = -3 if n % 2 else 3
    card = card.rotate(ang, Image.BICUBIC, expand=True)
    sh = Image.new("RGBA", card.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 150), (0, 0), card.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    ox, oy = (W - card.width) // 2, 1020 - card.height // 2
    im.paste(sh, (ox + 14, oy + 22), sh)
    im.paste(card, (ox, oy), card)

    d = ImageDraw.Draw(im)
    # --- setup label: black pill near top of the safe square
    lf = ImageFont.truetype(FB, 54)
    while d.textlength(label, font=lf) > 900:
        lf = ImageFont.truetype(FB, lf.size - 2)
    tw = d.textlength(label, font=lf)
    lx0, ly0 = (W - tw) / 2 - 34, 470
    lb = (lx0, ly0, lx0 + tw + 68, ly0 + lf.size + 44)
    d.rounded_rectangle((lb[0] + 8, lb[1] + 10, lb[2] + 8, lb[3] + 10), 999, fill="#000000")
    d.rounded_rectangle(lb, 999, fill="#111111", outline="#FFFFFF", width=6)
    d.text((W / 2, (lb[1] + lb[3]) / 2), label, font=lf, fill="#FFFFFF", anchor="mm")

    # --- big punchline at the bottom of the safe square
    f, lines = fit_big(big, d)
    lh = int(f.size * 1.02)
    y0 = SAFE_B - 30 - lh * len(lines)
    fill = "#FFFFFF" if pal in "AF" else "#FFE600"
    for i, line in enumerate(lines):
        y = y0 + i * lh + lh / 2
        d.text((W / 2 + 10, y + 12), line, font=f, fill="#000000", anchor="mm",
               stroke_width=18, stroke_fill="#000000")
        d.text((W / 2, y), line, font=f, fill=fill, anchor="mm",
               stroke_width=18, stroke_fill="#000000")

    # --- emoji sticker at the card's top corner
    try:
        ef = ImageFont.truetype(EMOJI, 109)
        e = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
        ImageDraw.Draw(e).text((80, 80), emo, font=ef, embedded_color=True, anchor="mm")
        e = e.resize((210, 210), Image.LANCZOS).rotate(12 if n % 2 else -12, Image.BICUBIC)
        ex = 860 if n % 2 else 10
        im.paste(e, (ex, 590), e)
    except Exception as ex_:
        print("emoji fail", n, ex_)

    name = f"reel-{n:02d}-thumb.jpg"
    im.save(f"{OUT}/{name}", quality=92)
    return name


if __name__ == "__main__":
    for n in R:
        print(make(n))
