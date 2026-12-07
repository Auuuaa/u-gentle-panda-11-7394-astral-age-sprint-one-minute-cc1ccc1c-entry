#!/usr/bin/env python3
"""Render frames for 'Astral Age Sprint: One Minute of Star Magic'.

Original vector-style animation drawn with Python PIL only.
One hooded traveller (robe + hood + staff with glowing orb) is drawn by a
single shared function in every shot, so the character is consistent by
construction. 4 shots x 11.25 s at 24 fps = 45 s, 720x1280 vertical.
No borrowed footage, music, characters, real people, logos or brands.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

W, H = 720, 1280
BW, BH = 800, 1400          # overscan canvas so each shot can slow-pan
FPS = 24
DUR = 45
N_FRAMES = FPS * DUR
SHOT_LEN = DUR / 4.0
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "frames")
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- gradients
def vgrad(w, h, stops):
    """Vertical gradient; stops = [(pos0..1, (r,g,b)), ...]."""
    small = Image.new("RGB", (1, 256))
    px = small.load()
    for y in range(256):
        t = y / 255.0
        for k in range(len(stops) - 1):
            p0, c0 = stops[k]
            p1, c1 = stops[k + 1]
            if p0 <= t <= p1:
                f = 0.0 if p1 == p0 else (t - p0) / (p1 - p0)
                px[0, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * f) for i in range(3))
                break
        else:
            px[0, y] = stops[-1][1]
    return small.resize((w, h))

# ---------------------------------------------------------------- nebula
def nebula(w, h, seed, blobs):
    """Soft coloured clouds on a transparent layer, then blurred."""
    rng = random.Random(seed)
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for _ in range(blobs):
        cx = rng.uniform(0, w)
        cy = rng.uniform(0, h * 0.62)
        rx = rng.uniform(90, 260)
        ry = rng.uniform(40, 130)
        col = rng.choice([
            (155, 60, 200, 70), (255, 110, 60, 55), (255, 170, 90, 45),
            (90, 40, 180, 70), (230, 90, 160, 45), (70, 160, 220, 40),
        ])
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col)
    return layer.filter(ImageFilter.GaussianBlur(38))

def stars_layer(w, h, seed, n=240):
    rng = random.Random(seed)
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    pts = []
    for _ in range(n):
        x = rng.uniform(0, w)
        y = rng.uniform(0, h * 0.75)
        r = rng.choice([1, 1, 1, 2, 2, 3])
        c = rng.choice([(255, 255, 255), (255, 240, 200), (200, 220, 255),
                        (255, 210, 160)])
        a = rng.randint(120, 255)
        pts.append((x, y, r, c, a))
        d.ellipse([x - r, y - r, x + r, y + r], fill=c + (a,))
    return layer, pts

def glow_sprite(color, size=260):
    """Radial glow sprite (transparent edges)."""
    s = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(s)
    c = size // 2
    for r in range(c, 0, -2):
        a = int(150 * (1 - r / c) ** 2)
        d.ellipse([c - r, c - r, c + r, c + r], fill=color + (a,))
    return s

def hill_points(w, h, seed, base_y, amp=70):
    rng = random.Random(seed)
    pts = [(0, h)]
    x = 0
    y = base_y
    while x < w:
        pts.append((x, y))
        x += rng.uniform(90, 180)
        y = base_y + rng.uniform(-amp, amp)
    pts.append((w, base_y + rng.uniform(-amp, amp)))
    pts.append((w, h))
    return pts

# ------------------------------------------------------------------- bases
SKY_DUSK = [(0.0, (18, 6, 46)), (0.45, (74, 22, 110)), (0.75, (178, 62, 110)),
            (0.92, (255, 122, 61)), (1.0, (255, 176, 92))]
SKY_DAWN = [(0.0, (26, 10, 64)), (0.40, (96, 34, 128)), (0.70, (226, 92, 120)),
            (0.88, (255, 170, 90)), (1.0, (255, 214, 130))]
SKY_MIST = [(0.0, (30, 10, 62)), (0.50, (92, 36, 130)), (0.80, (190, 80, 120)),
            (1.0, (255, 140, 90))]

def make_base(shot):
    if shot == 3:
        sky = vgrad(BW, BH, SKY_DAWN)
        base = sky.convert("RGBA")
        base.alpha_composite(nebula(BW, BH, 31, 26))
        sl, _ = stars_layer(BW, BH, 32, 260)
        base.alpha_composite(sl)
        d = ImageDraw.Draw(base)
        d.polygon(hill_points(BW, BH, 7, 1080, 60), fill=(16, 8, 30, 255))
        d.polygon(hill_points(BW, BH, 8, 1180, 50), fill=(10, 5, 22, 255))
        return base
    if shot == 0:
        sky = vgrad(BW, BH, SKY_DUSK)
        base = sky.convert("RGBA")
        base.alpha_composite(nebula(BW, BH, 11, 24))
        sl, _ = stars_layer(BW, BH, 12, 260)
        base.alpha_composite(sl)
        d = ImageDraw.Draw(base)
        d.polygon(hill_points(BW, BH, 7, 1080, 60), fill=(16, 8, 30, 255))
        d.polygon(hill_points(BW, BH, 8, 1180, 50), fill=(10, 5, 22, 255))
        return base
    if shot == 1:
        sky = vgrad(BW, BH, SKY_MIST)
        base = sky.convert("RGBA")
        base.alpha_composite(nebula(BW, BH, 21, 18))
        sl, _ = stars_layer(BW, BH, 22, 130)
        base.alpha_composite(sl)
        return base
    # shot 2: portal on the horizon
    sky = vgrad(BW, BH, SKY_DUSK)
    base = sky.convert("RGBA")
    base.alpha_composite(nebula(BW, BH, 41, 22))
    sl, _ = stars_layer(BW, BH, 42, 240)
    base.alpha_composite(sl)
    d = ImageDraw.Draw(base)
    # portal: concentric glowing rings on the horizon
    px, py = 560, 880
    for r, col, wd in [(190, (255, 190, 110, 90), 26), (150, (255, 220, 160, 140), 18),
                       (115, (255, 246, 220, 200), 10)]:
        d.ellipse([px - r, py - r, px + r, py + r], outline=col, width=wd)
    d.ellipse([px - 70, py - 70, px + 70, py + 70], fill=(255, 240, 200, 170))
    d.polygon(hill_points(BW, BH, 7, 1080, 60), fill=(16, 8, 30, 255))
    d.polygon(hill_points(BW, BH, 8, 1180, 50), fill=(10, 5, 22, 255))
    return base

BASES = [make_base(s) for s in range(4)]
GLOW_GOLD = glow_sprite((255, 200, 110))
GLOW_VIOLET = glow_sprite((190, 130, 255))
MIST = glow_sprite((200, 170, 230), 420)

# twinkling foreground stars (screen space, deterministic)
TW = []
_rng = random.Random(99)
for _ in range(46):
    TW.append((_rng.uniform(0, W), _rng.uniform(0, H * 0.7),
               _rng.uniform(0.6, 2.2), _rng.uniform(0, 6.28),
               _rng.uniform(0.7, 2.0)))

# ------------------------------------------------------------- the traveller
def draw_traveller(d, cx, base_y, s, t, walk=0.0, robe_sway=0.0):
    """One hooded traveller: robe + hood + staff with glowing orb.
    Same function, same proportions in every shot -> consistent character.
    cx, base_y: feet position. s: scale. walk: 0..1 gait phase."""
    bob = math.sin(walk * math.pi * 2) * 4 * s if walk else 0.0
    top = base_y - 300 * s + bob
    # robe: flowing cloak, wider at the hem, swaying with the walk
    hem = 26 * s + robe_sway
    robe = [
        (cx - 34 * s, top + 58 * s),
        (cx - 30 * s, top + 150 * s),
        (cx - 62 * s - hem, base_y),
        (cx - 20 * s, base_y),
        (cx, base_y - 6 * s),
        (cx + 20 * s, base_y),
        (cx + 62 * s + hem, base_y),
        (cx + 30 * s, top + 150 * s),
        (cx + 34 * s, top + 58 * s),
        (cx, top + 40 * s),
    ]
    d.polygon(robe, fill=(38, 22, 68))
    # robe shading fold
    d.polygon([(cx - 8 * s, top + 70 * s), (cx + 6 * s, top + 70 * s),
               (cx + 14 * s, base_y - 4 * s), (cx - 12 * s, base_y - 4 * s)],
              fill=(58, 34, 96))
    # belt cord
    d.line([(cx - 32 * s, top + 165 * s), (cx + 32 * s, top + 165 * s)],
           fill=(212, 164, 84), width=max(2, int(3 * s)))
    # hood: pointed cowl over a shadowed face
    hood = [
        (cx - 44 * s, top + 66 * s),
        (cx - 40 * s, top + 6 * s),
        (cx - 12 * s, top - 22 * s),
        (cx + 6 * s, top - 30 * s),
        (cx + 30 * s, top - 8 * s),
        (cx + 44 * s, top + 66 * s),
        (cx + 22 * s, top + 78 * s),
        (cx, top + 84 * s),
        (cx - 22 * s, top + 78 * s),
    ]
    d.polygon(hood, fill=(46, 26, 80))
    d.ellipse([cx - 26 * s, top + 8 * s, cx + 26 * s, top + 62 * s],
              fill=(12, 6, 24))
    # two faint starlit eyes in the shadow
    for ex in (-10, 10):
        d.ellipse([cx + ex * s - 2.5 * s, top + 34 * s,
                   cx + ex * s + 2.5 * s, top + 40 * s],
                  fill=(255, 224, 160))
    # staff (held at the right side) + glowing orb on top
    sx = cx + 58 * s
    d.line([(sx, top + 10 * s), (sx, base_y - 4 * s)], fill=(96, 64, 40),
           width=max(3, int(6 * s)))
    return (sx, top - 6 * s)  # orb centre

# ------------------------------------------------------------------- render
def render_frame(i):
    t = i / FPS
    shot = min(3, int(t // SHOT_LEN))
    sp = (t - shot * SHOT_LEN) / SHOT_LEN  # 0..1 inside the shot
    # slow pan across the overscan canvas
    px = int(40 * sp) if shot in (0, 3) else int(40 * (1 - sp)) if shot == 2 else 20
    py = int(30 * sp) if shot == 1 else int(20 * sp)
    frame = BASES[shot].crop((px, py, px + W, py + H)).convert("RGBA")

    if shot == 0:
        cx, base_y, s = 400, 1090, 1.05
        orb_bright = 1.0
    elif shot == 1:
        cx, base_y, s = 360, 1180, 2.05
        orb_bright = 1.5
    elif shot == 2:
        cx = 210 + 170 * sp           # walks toward the portal
        base_y, s = 1100, 0.95
        orb_bright = 1.2
    else:
        cx, base_y, s = 400, 1090, 1.05
        orb_bright = 1.9              # dawn: orb at its brightest

    pulse = 1.0 + 0.16 * math.sin(2 * math.pi * 0.45 * t)
    walk = sp * 4.0 if shot == 2 else 0.0
    sway = math.sin(2 * math.pi * 0.8 * t) * 6 * s if shot == 2 else 0.0

    d = ImageDraw.Draw(frame)
    # orb glow behind the traveller
    ox, oy = cx + 58 * s, base_y - 300 * s - 6 * s
    if shot == 2:
        oy += math.sin(walk * math.pi * 2) * 4 * s
    gs = int(300 * s * pulse * (0.8 + 0.35 * orb_bright))
    glow = GLOW_GOLD.resize((gs, gs))
    frame.alpha_composite(glow, (int(ox - gs / 2), int(oy - gs / 2)))
    # violet halo echo
    gs2 = int(gs * 0.55)
    glow2 = GLOW_VIOLET.resize((gs2, gs2))
    frame.alpha_composite(glow2, (int(ox - gs2 / 2), int(oy - gs2 / 2)))

    d = ImageDraw.Draw(frame)
    orb_xy = draw_traveller(d, cx, base_y, s, t, walk=walk, robe_sway=sway)
    # orb core (bright, pulsing)
    r = 15 * s * pulse
    d.ellipse([orb_xy[0] - r, orb_xy[1] - r, orb_xy[0] + r, orb_xy[1] + r],
              fill=(255, 244, 214))
    d.ellipse([orb_xy[0] - r * 0.55, orb_xy[1] - r * 0.55,
               orb_xy[0] + r * 0.55, orb_xy[1] + r * 0.55], fill=(255, 255, 255))

    # drifting mist in the close-up / dawn shots
    if shot in (1, 3):
        for k, (mx, my, ma) in enumerate([(120, 980, 60), (560, 1080, 48),
                                          (330, 1150, 55)]):
            drift = int(30 * math.sin(2 * math.pi * 0.11 * t + k * 2.1))
            m = MIST.copy()
            m.putalpha(m.split()[3].point(lambda a: int(a * ma / 255)))
            frame.alpha_composite(m, (mx + drift - 210, my - 210))

    # twinkling stars
    tw = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    td = ImageDraw.Draw(tw)
    for (x, y, r, ph, f) in TW:
        a = int(90 + 165 * (0.5 + 0.5 * math.sin(2 * math.pi * f * t + ph)))
        td.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, a))
    frame.alpha_composite(tw)

    frame.convert("RGB").save(os.path.join(OUT, "frame_%04d.png" % i))
    return i

if __name__ == "__main__":
    import time
    t0 = time.time()
    for i in range(N_FRAMES):
        render_frame(i)
        if i % 120 == 0:
            print("frame %d/%d  %.1fs" % (i, N_FRAMES, time.time() - t0), flush=True)
    print("done %d frames in %.1fs" % (N_FRAMES, time.time() - t0))
