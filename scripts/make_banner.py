"""Generate the INORACLE profile artwork (banner, section headers, focus panels).

Coffee palette, editorial/pixel hybrid. Everything is drawn locally with Pillow so the
profile stays self-contained and reproducible.

Run from the repository root:
    python scripts/make_banner.py [header|sections|focus|all]
"""
from __future__ import annotations

import math
import os
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "assets")
FONT_DIR = os.path.join(ROOT, "scripts", "fonts")
FONT_SANS_REG = os.path.join(FONT_DIR, "Barlow-Medium.ttf")
FONT_SANS_BOLD = os.path.join(FONT_DIR, "Barlow-Bold.ttf")
FONT_SANS_XB = os.path.join(FONT_DIR, "Barlow-ExtraBold.ttf")
FONT_MONO_BOLD = os.path.join(FONT_DIR, "JetBrainsMono-Bold.ttf")
FONT_CN = r"C:\Windows\Fonts\msyh.ttc"
FONT_CN_BOLD = r"C:\Windows\Fonts\msyhbd.ttc"

# Coffee palette
ESPRESSO = (20, 13, 9)
CARAMEL = (217, 160, 102)
CARAMEL_SOFT = (232, 186, 138)
CREAM = (244, 236, 226)
MUTED = (155, 134, 116)
GREEN = (123, 192, 67)
YELLOW = (241, 224, 90)
BODY = (222, 208, 196)


def font(path, size):
    return ImageFont.truetype(path, size)


def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def gradient(size, top, bottom, horizontal=0.35, vertical=0.65):
    w, h = size
    g = Image.new("RGB", (w, h))
    px = g.load()
    for y in range(h):
        for x in range(w):
            px[x, y] = lerp(top, bottom, x / max(1, w - 1) * horizontal + y / max(1, h - 1) * vertical)
    return g


diagonal_gradient = gradient


def radial_mask(size, center, radius, peak):
    layer = Image.new("L", size, 0)
    ImageDraw.Draw(layer).ellipse(
        [center[0] - radius, center[1] - radius, center[0] + radius, center[1] + radius], fill=255
    )
    return layer.filter(ImageFilter.GaussianBlur(radius * 0.5)).point(lambda v: int(v * peak))


def screen_glow(base, color, mask):
    tint = Image.new("RGB", base.size, color)
    return ImageChops.screen(base, Image.composite(tint, base, mask))


def hexagon(draw, cx, cy, r, color, width=2, alpha=255, rot=0.0):
    pts = [(cx + r * math.cos(rot + math.pi / 3 * i), cy + r * math.sin(rot + math.pi / 3 * i)) for i in range(6)]
    draw.line(pts + [pts[0]], fill=color + (alpha,), width=width, joint="curve")


def hex_lattice(size, color, spacing=92, r=28, alpha=22, width=2):
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    dx = spacing * math.sqrt(3)
    dy = spacing * 1.5
    for row in range(-1, size[1] // int(dy) + 3):
        for col in range(-1, size[0] // int(dx) + 3):
            cx = col * dx + (dx / 2 if row % 2 else 0)
            hexagon(d, cx, row * dy, r, color, width=width, alpha=alpha)
    return layer


def coffee_cup(draw, cx, cy, s, color, width):
    bw, bh = 150 * s, 108 * s
    top = cy - bh / 2
    draw.arc([cx - bw / 2, top, cx + bw / 2, top + bh], 0, 180, fill=color, width=width)
    draw.line([(cx - bw / 2, top + bh / 2), (cx - bw / 2, cy + 6 * s)], fill=color, width=width)
    draw.line([(cx + bw / 2, top + bh / 2), (cx + bw / 2, cy + 6 * s)], fill=color, width=width)
    draw.line([(cx - bw / 2, cy + 6 * s), (cx + bw / 2, cy + 6 * s)], fill=color, width=width)
    draw.arc([cx - bw / 2, top - 10 * s, cx + bw / 2, top + 10 * s], 0, 180, fill=color, width=width)
    hr = 30 * s
    draw.arc([cx + bw / 2 - hr * 0.4, top + bh * 0.15, cx + bw / 2 + hr * 1.5, top + bh * 0.75], 300, 60, fill=color, width=width)
    draw.line([(cx - bw * 0.78, cy + 24 * s), (cx + bw * 0.78, cy + 24 * s)], fill=color, width=width)
    for i, off in enumerate((-30, 0, 30)):
        pts = []
        for t in range(101):
            p = t / 100
            pts.append((cx + off * s + 13 * s * math.sin(p * math.pi * 2 + i), top - 16 * s - p * 62 * s))
        draw.line(pts, fill=color, width=max(1, width - 1), joint="curve")


def text_w(draw, text, fnt, tracking=0.0):
    if tracking == 0:
        return draw.textlength(text, font=fnt)
    return sum(draw.textlength(ch, font=fnt) + tracking for ch in text) - tracking


def draw_tracked(draw, xy, text, fnt, fill, tracking=0.0):
    x, y = xy
    if tracking == 0:
        draw.text((x, y), text, font=fnt, fill=fill)
        return x + draw.textlength(text, font=fnt)
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking
    return x


def save(img, name):
    path = os.path.join(OUT_DIR, name)
    img.save(path, "PNG", optimize=True)
    print("saved", name, img.size)
    return path


# --------------------------------------------------------------------------- banner
def make_header():
    W, H = 1280, 460
    base = diagonal_gradient((W, H), (22, 14, 9), (62, 38, 22))
    base = screen_glow(base, (90, 48, 24), radial_mask((W, H), (1010, 230), 520, 0.9))
    base = screen_glow(base, (52, 28, 14), radial_mask((W, H), (120, 30), 380, 0.55))
    base = base.convert("RGBA")

    lat = hex_lattice((W, H), CARAMEL, spacing=94, r=27, alpha=30, width=2)
    fade = Image.new("L", (W, H), 0)
    fd = ImageDraw.Draw(fade)
    for x in range(0, W, 4):
        t = max(0.0, min(1.0, (x - 420) / 340.0))
        fd.line([(x, 0), (x, H)], fill=int(255 * t))
    fade = fade.filter(ImageFilter.GaussianBlur(8))
    lat.putalpha(ImageChops.multiply(lat.getchannel("A"), fade))
    base.alpha_composite(lat)

    # node cluster, upper right
    mol = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    md = ImageDraw.Draw(mol)
    nodes = [(900, 118, 12), (1010, 84, 9), (1106, 150, 11), (962, 232, 10), (1052, 318, 12), (1156, 288, 9), (1200, 190, 8)]
    for a, b in [(0, 1), (1, 2), (0, 3), (3, 4), (2, 5), (4, 5), (2, 5), (0, 2)]:
        md.line([nodes[a][:2], nodes[b][:2]], fill=CARAMEL + (70,), width=2)
    for x, y, r in nodes:
        md.ellipse([x - r, y - r, x + r, y + r], fill=ESPRESSO + (255,))
        md.ellipse([x - r, y - r, x + r, y + r], outline=CARAMEL + (190,), width=2)
    base.alpha_composite(mol)

    ring = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rd = ImageDraw.Draw(ring)
    for k, r in enumerate((132, 168, 204)):
        hexagon(rd, 1016, 226, r, CARAMEL, width=2, alpha=58 - k * 16, rot=math.pi / 6 if k % 2 else 0)
    for i in range(6):
        a = math.pi / 6 + i * math.pi / 3
        rd.line([(1016 + 205 * math.cos(a), 226 + 205 * math.sin(a)), (1016 + 216 * math.cos(a), 226 + 216 * math.sin(a))], fill=CARAMEL + (110,), width=3)
    base.alpha_composite(ring)

    cup = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    coffee_cup(ImageDraw.Draw(cup), 1016, 226, 1.0, CARAMEL + (238,), 4)
    base.alpha_composite(cup)

    d = ImageDraw.Draw(base)
    f_eyebrow = font(FONT_MONO_BOLD, 17)
    f_title = font(FONT_SANS_XB, 96)
    f_mono = font(FONT_MONO_BOLD, 30)
    f_sub = font(FONT_SANS_REG, 25)
    f_tag = font(FONT_SANS_BOLD, 17)

    x0 = 72
    draw_tracked(d, (x0, 58), "HELLO, WORLD  ·  CO + 2FE = COFFEE", f_eyebrow, CARAMEL, 3.0)

    d.text((x0, 80), "INORACLE", font=f_title, fill=CREAM)
    title_w = d.textlength("INORACLE", font=f_title)
    d.rounded_rectangle([x0, 192, x0 + title_w, 196], radius=2, fill=CARAMEL)

    d.text((x0, 212), "Co + 2Fe = coffee", font=f_mono, fill=CARAMEL)
    sub = "Minecraft mod developer  ·  Java  ·  server tools"
    d.text((x0, 266), sub, font=f_sub, fill=BODY)

    chips = [("FABRIC", "mods"), ("NEOFORGE", "mods"), ("FORGE", "mods"), ("YUNZAI", "plugins")]
    cx = x0
    for big, small in chips:
        wt = d.textlength(big, font=f_tag) + 7 + d.textlength(small, font=f_tag)
        w = wt + 30
        d.rounded_rectangle([cx, 320, cx + w, 358], radius=19, outline=(128, 90, 62), width=2)
        d.text((cx + 15, 329), big, font=f_tag, fill=CREAM)
        d.text((cx + 15 + d.textlength(big, font=f_tag) + 7, 329), small, font=f_tag, fill=CARAMEL_SOFT)
        cx += w + 10

    print("banner layout: title=%.0f chips_right=%.0f (limit 800)" % (title_w, cx))
    assert title_w < 700 and cx < 800, "overlap"

    radius = 26
    rounded = Image.new("L", (W, H), 0)
    ImageDraw.Draw(rounded).rounded_rectangle([0, 0, W - 1, H - 1], radius=radius, fill=255)
    base.putalpha(rounded)
    save(base, "header.png")


# --------------------------------------------------------------------------- section headers
def make_section(filename, index, title, subtitle, accent=CARAMEL):
    W, H = 1280, 104
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    grad = diagonal_gradient((W, H), (24, 15, 10), (52, 32, 19)).convert("RGBA")
    lat = hex_lattice((W, H), accent, spacing=40, r=11, alpha=24, width=1)
    fade = Image.new("L", (W, H), 0)
    fd = ImageDraw.Draw(fade)
    for x in range(0, W, 4):
        t = max(0.0, min(1.0, (x - 700) / 500.0))
        if (x // 4) % 2 == 0:
            t = min(1.0, t * 1.4)
        else:
            t = 0
        fd.line([(x, 0), (x, H)], fill=int(255 * t))
    lat.putalpha(ImageChops.multiply(lat.getchannel("A"), fade))
    grad.alpha_composite(lat)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, W - 1, H - 1], radius=18, fill=255)
    grad.putalpha(mask)
    img.alpha_composite(grad)

    d = ImageDraw.Draw(img)
    f_idx = font(FONT_MONO_BOLD, 26)
    f_title = font(FONT_CN_BOLD, 30)
    f_sub = font(FONT_MONO_BOLD, 15)

    d.rounded_rectangle([34, 30, 40, 74], radius=3, fill=accent)
    d.text((58, 36), f"/{index:02d}", font=f_idx, fill=accent)
    d.text((136, 30), title, font=f_title, fill=CREAM)
    sw = text_w(d, subtitle, f_sub, 1.6)
    draw_tracked(d, (W - 40 - sw, 44), subtitle, f_sub, accent if index == 2 else MUTED, 1.6)
    save(img, filename)


# --------------------------------------------------------------------------- focus panels
def rounded_panel(w, h, radius=22, top=(24, 15, 10), bottom=(40, 25, 16), accent=CARAMEL):
    panel = diagonal_gradient((w, h), top, bottom).convert("RGBA")
    panel.alpha_composite(hex_lattice((w, h), accent, spacing=40, r=11, alpha=16, width=1))
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1], radius=radius, fill=255)
    panel.putalpha(mask)
    return panel


def chip(d, x, y, text, fnt, fg=CREAM, border=(120, 84, 58), pad=14, h=32):
    w = d.textlength(text, font=fnt) + pad * 2
    d.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, outline=border, width=2)
    bbox = d.textbbox((0, 0), text, font=fnt)
    d.text((x + pad, y + (h - (bbox[3] - bbox[1])) // 2 - bbox[1]), text, font=fnt, fill=fg)
    return x + w


def make_focus():
    f_kicker = font(FONT_MONO_BOLD, 13)
    f_h = font(FONT_SANS_XB, 38)
    f_p = font(FONT_SANS_REG, 19)
    f_chip = font(FONT_SANS_REG, 15)
    f_code = font(FONT_MONO_BOLD, 13)

    # ---- P1: JustMemoryCleaner ------------------------------------------------
    W, H = 620, 400
    panel = rounded_panel(W, H, accent=CARAMEL)
    d = ImageDraw.Draw(panel)
    x = 36
    draw_tracked(d, (x, 32), "01  /  MINECRAFT MOD", f_kicker, CARAMEL, 1.8)
    d.text((x, 56), "JustMemoryCleaner", font=f_h, fill=CREAM)
    d.rounded_rectangle([x, 108, x + 84, 112], radius=2, fill=CARAMEL)
    for i, ln in enumerate([
        "Tracks and unloads idle chunks, clears stale player",
        "references and trims memory in progressive batches,",
        "so the server keeps running without long stalls.",
    ]):
        d.text((x, 132 + i * 27), ln, font=f_p, fill=BODY)
    cx = x
    for t in ["Fabric 1.20.1", "Fabric 1.21.1", "NeoForge 1.21.1", "MIT"]:
        cx = chip(d, cx, 232, t, f_chip) + 8
    for i, t in enumerate([
        "/mc clean   /mc status   /mc setting ...",
        "config/memorycleaner-server.json",
        "threshold 80%  ·  cooldown 60 s  ·  batch 50 chunks",
    ]):
        d.text((x, 288 + i * 25), t, font=f_code, fill=CARAMEL_SOFT if i == 0 else MUTED)
    save(panel, "focus-justmemorycleaner.png")

    # ---- P2: RaLP -------------------------------------------------------------
    W, H = 620, 400
    panel = rounded_panel(W, H, accent=GREEN)
    d = ImageDraw.Draw(panel)
    x = 36
    draw_tracked(d, (x, 32), "02  /  LOGIN AUTHENTICATION MOD", f_kicker, GREEN, 1.8)
    d.text((x, 56), "RaLP", font=f_h, fill=CREAM)
    d.rounded_rectangle([x, 108, x + 52, 112], radius=2, fill=GREEN)
    for i, ln in enumerate([
        "Players join in spectator mode and stay locked until",
        "/register or /login succeeds. One codebase spans",
        "Fabric 1.21.1, NeoForge 1.21.1 and NeoForge 26.1.2.",
    ]):
        d.text((x, 132 + i * 27), ln, font=f_p, fill=BODY)
    cx = x
    for t in ["Fabric 1.21.1", "NeoForge 1.21.1", "NeoForge 26.1.2", "GPL-3.0"]:
        cx = chip(d, cx, 232, t, f_chip, border=(86, 120, 70)) + 8
    for i, t in enumerate([
        "/register <password> <repeat>   /login <password>",
        "SHA-256 password hashes  ·  12 languages",
        "maxLoginAttempts  ·  blockTimeSeconds  ·  minPasswordLength",
    ]):
        d.text((x, 288 + i * 25), t, font=f_code, fill=(166, 214, 140) if i == 0 else MUTED)
    save(panel, "focus-ralp.png")

    # ---- P3: woyiba-plugin ----------------------------------------------------
    W, H = 1280, 316
    panel = rounded_panel(W, H, accent=YELLOW)
    d = ImageDraw.Draw(panel)
    x = 48
    draw_tracked(d, (x, 34), "03  /  QQ BOT GAME PLUGIN", f_kicker, YELLOW, 1.8)
    d.text((x, 56), "woyiba-plugin", font=font(FONT_SANS_XB, 46), fill=CREAM)
    f_cn = font(FONT_CN, 19)
    d.text((x, 124), "窝一把 · 战舰世界猜船，搬进 QQ 群。", font=f_cn, fill=BODY)
    for i, ln in enumerate([
        "854 ships and 26 attributes ship offline; every guess compares 12 attributes and renders a picture card.",
        "Daily challenge · endless random · practice by tier · multiplayer rooms (BO1/BO3/BO5) · stats & leaderboards.",
    ]):
        d.text((x, 158 + i * 27), ln, font=f_p, fill=BODY)
    cx = x
    for t in ["854 ships", "daily challenge", "multiplayer rooms", "picture cards", "MIT"]:
        cx = chip(d, cx, 222, t, f_chip, border=(120, 104, 52)) + 8
    for i, t in enumerate([
        "#窝一把每日   #窝一把开始   #窝一把猜 <舰船名>   #窝一把战绩",
        "#窝一把创建房间 BO3   #窝一把加入 <房间码>   #窝一把排行",
        "Node.js >= 18   ·   no extra npm dependencies   ·   text fallback",
    ]):
        d.text((x, 258 + i * 19), t, font=font(FONT_MONO_BOLD, 12), fill=(214, 200, 150) if i == 0 else MUTED)

    save(panel, "focus-woyiba.png")


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "header"):
        make_header()
    if which in ("all", "sections"):
        make_section("section-about.png", 1, "关于我", "ABOUT THE PERSON BEHIND THE HANDLE")
        make_section("section-focus.png", 2, "精选项目", "THREE THINGS I AM MOST PROUD OF")
        make_section("section-stack.png", 3, "技术栈", "WHAT I BUILD WITH")
        make_section("section-projects.png", 4, "全部公开项目", "EVERYTHING ELSE, BY CATEGORY")
        make_section("section-stats.png", 5, "GitHub 数据", "CONTRIBUTIONS & LANGUAGES")
        make_section("section-contact.png", 6, "联系我", "SAY HI")
    if which in ("all", "focus"):
        make_focus()
