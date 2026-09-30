import math
import random
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps

W, H = 1200, 400
OUT = "assets/header.png"

BG_TOP = (26, 16, 11)
BG_BOT = (59, 36, 21)
CARAMEL = (217, 160, 102)
CREAM = (232, 220, 211)
ESPRESSO = (28, 19, 16)

random.seed(27)


def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def diagonal_gradient(size, top, bottom):
    w, h = size
    grad = Image.new("RGB", (w, h))
    px = grad.load()
    for y in range(h):
        for x in range(w):
            px[x, y] = lerp(top, bottom, x / w * 0.35 + y / h * 0.65)
    return grad


def radial_mask(size, center, radius, peak):
    layer = Image.new("L", size, 0)
    ImageDraw.Draw(layer).ellipse(
        [center[0] - radius, center[1] - radius, center[0] + radius, center[1] + radius],
        fill=255,
    )
    return layer.filter(ImageFilter.GaussianBlur(radius * 0.5)).point(lambda v: int(v * peak))


def screen_glow(base, color, mask):
    tint = Image.new("RGB", base.size, color)
    return ImageChops.screen(base, Image.composite(tint, base, mask))


def hexagon(draw, cx, cy, r, color, width=2, alpha=255, rot=0.0):
    pts = []
    for i in range(6):
        a = rot + math.pi / 3 * i
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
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
    draw.arc(
        [cx + bw / 2 - hr * 0.4, top + bh * 0.15, cx + bw / 2 + hr * 1.5, top + bh * 0.75],
        300, 60, fill=color, width=width,
    )
    draw.line(
        [(cx - bw * 0.78, cy + 24 * s), (cx + bw * 0.78, cy + 24 * s)], fill=color, width=width
    )
    for i, off in enumerate((-30, 0, 30)):
        pts = []
        for t in range(101):
            p = t / 100
            pts.append(
                (cx + off * s + 13 * s * math.sin(p * math.pi * 2 + i), top - 16 * s - p * 62 * s)
            )
        draw.line(pts, fill=color, width=max(1, width - 1), joint="curve")


def main():
    base = diagonal_gradient((W, H), BG_TOP, BG_BOT)
    base = screen_glow(base, (74, 40, 20), radial_mask((W, H), (930, 205), 460, 0.95))
    base = screen_glow(base, (58, 30, 14), radial_mask((W, H), (150, 60), 380, 0.7))
    base = base.convert("RGBA")

    base.alpha_composite(hex_lattice((W, H), CARAMEL))

    mol = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    md = ImageDraw.Draw(mol)
    nodes = [(838, 118, 15), (966, 96, 11), (1044, 176, 13), (900, 300, 12), (1010, 292, 16), (1108, 262, 10)]
    for a, b in [(0, 1), (0, 2), (1, 2), (0, 4), (3, 4), (2, 4), (4, 5), (0, 3)]:
        md.line([nodes[a][:2], nodes[b][:2]], fill=CARAMEL + (90,), width=2)
    for x, y, r in nodes:
        md.ellipse([x - r, y - r, x + r, y + r], fill=ESPRESSO + (255,))
        md.ellipse([x - r, y - r, x + r, y + r], outline=CARAMEL + (215,), width=2)
    base.alpha_composite(mol)

    ring = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rd = ImageDraw.Draw(ring)
    for k, r in enumerate((118, 150)):
        hexagon(rd, 930, 205, r, CARAMEL, width=2, alpha=45 - k * 15, rot=math.pi / 6)
    base.alpha_composite(ring)

    cup = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    coffee_cup(ImageDraw.Draw(cup), 930, 205, 1.0, CARAMEL + (235,), 4)
    base.alpha_composite(cup)

    d = ImageDraw.Draw(base)
    f_title = ImageFont.truetype(r"C:\Windows\Fonts\msyhbd.ttc", 78)
    f_sub = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 25)
    f_mono = ImageFont.truetype(r"C:\Windows\Fonts\consola.ttf", 30)
    f_tag = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 18)

    safe_right = 748
    x0 = 74
    d.text((x0, 96), "INORACLE", font=f_title, fill=CREAM)
    title_w = d.textlength("INORACLE", font=f_title)
    d.rectangle([x0, 190, x0 + title_w, 194], fill=CARAMEL)
    d.text((x0, 216), "Co + 2Fe = coffee", font=f_mono, fill=CARAMEL)
    sub = "Java · Kotlin 开发者 / Minecraft 模组与服务端优化"
    d.text((x0, 272), sub, font=f_sub, fill=(214, 199, 188))

    cx = x0
    for c in ["Minecraft 模组", "服务端性能优化", "QQ 机器人桥接", "Windows 工具"]:
        w = d.textlength(c, font=f_tag) + 28
        d.rounded_rectangle([cx, 318, cx + w, 352], radius=17, outline=(120, 82, 58), width=2)
        d.text((cx + 14, 325), c, font=f_tag, fill=(206, 186, 172))
        cx += w + 8

    sub_w = d.textlength(sub, font=f_sub)
    print("title=%.0f sub=%.0f chips_right=%.0f limit=%d" % (title_w, sub_w, cx, safe_right))
    assert title_w < safe_right - x0 and sub_w < safe_right - x0 and cx < safe_right, "overlap"

    mask = ImageOps.invert(Image.new("L", (W, H), 0))
    ImageDraw.Draw(mask).ellipse([-W * 0.35, -H * 0.9, W * 1.35, H * 1.9], fill=0)
    mask = mask.filter(ImageFilter.GaussianBlur(160)).point(lambda v: int(v * 0.85))
    dark = Image.new("RGBA", (W, H), (10, 6, 4, 255))
    dark.putalpha(mask)
    base.alpha_composite(dark)

    base.convert("RGB").save(OUT, "PNG", optimize=True)
    print("saved", OUT, base.size)


if __name__ == "__main__":
    main()
