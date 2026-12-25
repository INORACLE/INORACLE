"""Render the GitHub statistics artwork for the INORACLE profile.

Fetches live numbers from the GitHub GraphQL API (the token's own view: commits,
contribution calendar and public repositories), then draws three self-contained PNGs
with Pillow: stats-overview.png, stats-languages.png and stats-calendar.png.

Run from the repository root:
    GITHUB_TOKEN=... python scripts/make_stats.py
"""
from __future__ import annotations

import json
import math
import os
import sys
import urllib.request
from datetime import date

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "assets")
FONT_DIR = os.path.join(ROOT, "scripts", "fonts")
FONT_REG = os.path.join(FONT_DIR, "Barlow-Medium.ttf")
FONT_SEMI = os.path.join(FONT_DIR, "Barlow-SemiBold.ttf")
FONT_BOLD = os.path.join(FONT_DIR, "Barlow-Bold.ttf")
FONT_XB = os.path.join(FONT_DIR, "Barlow-ExtraBold.ttf")
FONT_MONO = os.path.join(FONT_DIR, "JetBrainsMono-Regular.ttf")
FONT_MONO_BOLD = os.path.join(FONT_DIR, "JetBrainsMono-Bold.ttf")

CARAMEL = (217, 160, 102)
CREAM = (244, 236, 226)
MUTED = (155, 134, 116)
BODY = (222, 208, 196)

LANG_COLORS = {
    "Java": "#d9a066",
    "mcfunction": "#e8705f",
    "JavaScript": "#f1e05a",
    "HTML": "#e0714f",
    "Python": "#5b9bd5",
}

QUERY = """query {
  viewer {
    login
    contributionsCollection {
      totalCommitContributions
      totalIssueContributions
      totalPullRequestContributions
      totalRepositoryContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks { contributionDays { contributionCount date } }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false, orderBy: {field: UPDATED_AT, direction: DESC}) {
      totalCount
      nodes {
        name
        stargazerCount
        forkCount
        languages(first: 20, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name color } } }
      }
    }
  }
}"""


def font(path, size):
    return ImageFont.truetype(path, size)


def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def hex_color(value):
    value = value.lstrip("#")
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))


def gradient(size, top, bottom, horizontal=0.35, vertical=0.65):
    w, h = size
    g = Image.new("RGB", (w, h))
    px = g.load()
    for y in range(h):
        for x in range(w):
            px[x, y] = lerp(top, bottom, x / max(1, w - 1) * horizontal + y / max(1, h - 1) * vertical)
    return g


def radial_mask(size, center, radius, peak):
    layer = Image.new("L", size, 0)
    ImageDraw.Draw(layer).ellipse(
        [center[0] - radius, center[1] - radius, center[0] + radius, center[1] + radius], fill=255
    )
    return layer.filter(ImageFilter.GaussianBlur(radius * 0.5)).point(lambda v: int(v * peak))


def hexagon_poly(cx, cy, r, rot=0.0):
    return [(cx + r * math.cos(rot + math.pi / 3 * i), cy + r * math.sin(rot + math.pi / 3 * i)) for i in range(6)]


def hex_lattice(size, color, spacing=80, r=24, alpha=20, width=1):
    w, h = size
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    dx = spacing * math.sqrt(3)
    dy = spacing * 1.5
    for row in range(-1, int(h / dy) + 3):
        for col in range(-1, int(w / dx) + 3):
            cx = col * dx + (dx / 2 if row % 2 else 0)
            pts = hexagon_poly(cx, row * dy, r)
            d.line(pts + [pts[0]], fill=color + (alpha,), width=width)
    return layer


def tracked(draw, xy, text, fnt, fill, tracking=0.0):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking
    return x


def base_panel(w, h, radius=24, accent=CARAMEL, glow_x=1050, fade_start=360, fade_len=360):
    img = gradient((w, h), (22, 14, 9), (62, 38, 22)).convert("RGBA")
    glow = Image.new("RGB", (w, h), (88, 46, 24))
    mask = radial_mask((w, h), (glow_x, int(h * 0.55)), 520, 0.85)
    rgb = img.convert("RGB")
    img = ImageChops.screen(rgb, Image.composite(glow, rgb, mask)).convert("RGBA")

    lat = hex_lattice((w, h), accent, spacing=88, r=25, alpha=32, width=2)
    fade = Image.new("L", (w, h), 0)
    fd = ImageDraw.Draw(fade)
    for x in range(0, w, 2):
        t = max(0.0, min(1.0, (x - fade_start) / float(fade_len)))
        fd.line([(x, 0), (x, h)], fill=int(255 * t))
    fade = fade.filter(ImageFilter.GaussianBlur(8))
    lat.putalpha(ImageChops.multiply(lat.getchannel("A"), fade))
    img.alpha_composite(lat)

    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1], radius=radius, fill=255)
    img.putalpha(mask)
    return img


def fetch_stats(token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY}).encode("utf-8"),
        headers={
            "Authorization": "Bearer " + token,
            "User-Agent": "inoracle-profile-stats",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=40) as r:
        payload = json.loads(r.read().decode("utf-8"))
    if "errors" in payload:
        raise RuntimeError("GraphQL errors: %s" % payload["errors"])
    return payload["data"]["viewer"]


def summarize(viewer):
    c = viewer["contributionsCollection"]
    cal = c["contributionCalendar"]
    days = [d for week in cal["weeks"] for d in week["contributionDays"]]

    active = [d for d in days if d["contributionCount"] > 0]
    longest = cur = 0
    for d in days:
        if d["contributionCount"] > 0:
            cur += 1
            longest = max(longest, cur)
        else:
            cur = 0
    busiest = max(days, key=lambda d: d["contributionCount"])

    repos = viewer["repositories"]["nodes"]
    original = [r for r in repos if r["name"].lower() != viewer["login"].lower()]
    stars = sum(r["stargazerCount"] for r in repos)
    languages = {}
    for r in original:
        for e in r["languages"]["edges"]:
            name = e["node"]["name"]
            entry = languages.setdefault(name, {"bytes": 0, "color": e["node"]["color"] or LANG_COLORS.get(name, "#999999")})
            entry["bytes"] += e["size"]
    total_bytes = sum(v["bytes"] for v in languages.values())

    return {
        "login": viewer["login"],
        "total_contributions": cal["totalContributions"],
        "commits": c["totalCommitContributions"],
        "issues": c["totalIssueContributions"],
        "prs": c["totalPullRequestContributions"],
        "repos_touched": c["totalRepositoryContributions"],
        "restricted": c["restrictedContributionsCount"],
        "active_days": len(active),
        "longest_streak": longest,
        "busiest": busiest,
        "public_repos": viewer["repositories"]["totalCount"],
        "original_repos": len(original),
        "stars": stars,
        "languages": languages,
        "total_bytes": total_bytes,
        "weeks": [[d["contributionCount"] for d in week["contributionDays"]] for week in cal["weeks"]],
        "weeks_dates": [[d["date"] for d in week["contributionDays"]] for week in cal["weeks"]],
        "first_day": days[0]["date"],
        "last_day": days[-1]["date"],
    }


def fmt_bytes(n):
    return "%.1f KB" % (n / 1024.0) if n < 1024 * 1024 else "%.2f MB" % (n / (1024.0 * 1024.0))


def save(img, name):
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, name)
    img.save(path, "PNG", optimize=True)
    print("saved", name, img.size)


# --------------------------------------------------------------------------- overview
def render_overview(s):
    W, H = 1280, 318
    img = base_panel(W, H)
    d = ImageDraw.Draw(img)
    f_kick = font(FONT_MONO_BOLD, 17)
    f_title = font(FONT_XB, 40)
    f_sub = font(FONT_REG, 21)
    f_num = font(FONT_XB, 66)
    f_label = font(FONT_MONO_BOLD, 15)

    tracked(d, (54, 34), "GITHUB IN NUMBERS  /  SNAPSHOT %s" % s["last_day"], f_kick, CARAMEL, 2.0)
    d.text((52, 62), "Building in the open, one commit at a time", font=f_title, fill=CREAM)

    tiles = [
        (s["total_contributions"], "CONTRIBUTIONS", CARAMEL),
        (s["commits"], "COMMITS", CARAMEL),
        (s["active_days"], "ACTIVE DAYS", CARAMEL),
        (s["prs"], "PULL REQUESTS", CREAM),
        (s["issues"], "ISSUES", CREAM),
        (s["stars"], "STARS EARNED", CREAM),
    ]
    x0, x1 = 54, W - 54
    top = 148
    step = (x1 - x0) / len(tiles)
    for i, (value, label, color) in enumerate(tiles):
        cx = x0 + step * i
        if i:
            d.line([(cx - 22, top + 14), (cx - 22, top + 110)], fill=(92, 66, 46), width=1)
        d.text((cx, top - 8), str(value), font=f_num, fill=color)
        d.text((cx + 2, top + 82), label, font=f_label, fill=MUTED)
    d.line([(54, 254), (W - 54, 254)], fill=(86, 60, 40), width=1)
    busiest = s["busiest"]
    d.text((54, 268), "Longest streak %d days   ·   Busiest day %s (%d contributions)   ·   %d public projects   ·   %d repositories touched" % (
        s["longest_streak"], busiest["date"], busiest["contributionCount"], s["original_repos"], s["repos_touched"]
    ), font=f_sub, fill=BODY)
    save(img, "stats-overview.png")


# --------------------------------------------------------------------------- languages
def render_languages(s):
    W, H = 1280, 300
    img = base_panel(W, H)
    d = ImageDraw.Draw(img)
    f_kick = font(FONT_MONO_BOLD, 17)
    f_title = font(FONT_XB, 40)
    f_sub = font(FONT_REG, 21)
    f_name = font(FONT_BOLD, 24)
    f_meta = font(FONT_MONO, 17)

    tracked(d, (54, 34), "LANGUAGES  /  BY BYTES IN PUBLIC ORIGINAL REPOSITORIES", f_kick, CARAMEL, 2.0)
    d.text((52, 62), "Where the code lives", font=f_title, fill=CREAM)
    note = "%s of source across %d projects" % (fmt_bytes(s["total_bytes"]), s["original_repos"])
    d.text((W - 54 - d.textlength(note, font=f_sub), 78), note, font=f_sub, fill=BODY)

    langs = sorted(s["languages"].items(), key=lambda kv: -kv[1]["bytes"])
    bar_x0, bar_x1, bar_y, bar_h = 54, W - 54, 132, 30
    gap = 5
    total_w = bar_x1 - bar_x0 - gap * (len(langs) - 1)
    x = bar_x0
    for i, (name, info) in enumerate(langs):
        w = max(4, int(round(total_w * info["bytes"] / s["total_bytes"])))
        if i == len(langs) - 1:
            w = bar_x1 - x
        color = hex_color(LANG_COLORS.get(name, info["color"]))
        d.rounded_rectangle([x, bar_y, x + w, bar_y + bar_h], radius=8, fill=color)
        x += w + gap

    # legend: two columns, first column takes the three largest languages when there are five
    start_y = 188
    row_h = 32
    positions = [(54, start_y), (W // 2 + 22, start_y), (54, start_y + row_h), (W // 2 + 22, start_y + row_h), (54, start_y + 2 * row_h)]
    for (cx, cy), (name, info) in zip(positions, langs):
        pct = info["bytes"] * 100.0 / s["total_bytes"]
        color = hex_color(LANG_COLORS.get(name, info["color"]))
        d.rounded_rectangle([cx, cy + 5, cx + 16, cy + 21], radius=4, fill=color)
        d.text((cx + 28, cy - 3), name, font=f_name, fill=CREAM)
        meta = "%-10s %5.1f%%" % (fmt_bytes(info["bytes"]), pct)
        d.text((cx + 28 + 280, cy), meta, font=f_meta, fill=BODY)

    save(img, "stats-languages.png")


# --------------------------------------------------------------------------- calendar
def level(count):
    if count <= 0:
        return 0
    if count == 1:
        return 1
    if count <= 3:
        return 2
    if count <= 6:
        return 3
    return 4


HEAT = [(38, 26, 18), (92, 58, 34), (150, 97, 58), (201, 143, 90), (240, 196, 143)]


def render_calendar(s):
    W, H = 1280, 300
    img = base_panel(W, H, glow_x=1180, fade_start=520, fade_len=420)
    d = ImageDraw.Draw(img)
    f_kick = font(FONT_MONO_BOLD, 17)
    f_title = font(FONT_XB, 34)
    f_month = font(FONT_MONO_BOLD, 14)
    f_day = font(FONT_MONO, 13)
    f_meta = font(FONT_REG, 19)

    tracked(d, (54, 28), "CONTRIBUTION CALENDAR  /  %s → %s" % (s["first_day"], s["last_day"]), f_kick, CARAMEL, 2.0)
    d.text((52, 50), "A year of commits on GitHub", font=f_title, fill=CREAM)

    weeks = s["weeks"]
    cell, step = 16, 20
    grid_x, grid_y = 96, 116
    month_row = 96
    last_month = None
    for w_idx, week in enumerate(s["weeks_dates"]):
        for ds in week:
            if ds.endswith("-01"):
                label = date.fromisoformat(ds).strftime("%b")
                if label != last_month:
                    tracked(d, (grid_x + w_idx * step, month_row), label, f_month, MUTED, 0.8)
                    last_month = label
    for w_idx, week in enumerate(weeks):
        for day_idx, count in enumerate(week):
            if not s["weeks_dates"][w_idx][day_idx]:
                continue
            color = HEAT[level(count)]
            x = grid_x + w_idx * step
            y = grid_y + day_idx * step
            d.rounded_rectangle([x, y, x + cell - 1, y + cell - 1], radius=3, fill=color)

    for day_idx, label in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        d.text((54, grid_y + day_idx * step - 1), label, font=f_day, fill=MUTED)

    lx = W - 54 - 6 * 20
    ly = 268
    d.text((lx - 62, ly - 3), "Less", font=f_meta, fill=MUTED)
    for i, color in enumerate(HEAT):
        d.rounded_rectangle([lx + i * 20, ly, lx + i * 20 + 14, ly + 14], radius=3, fill=color)
    d.text((lx + 5 * 20 + 2, ly - 3), "More", font=f_meta, fill=MUTED)

    d.text((54, 268), "%d contributions   ·   %d active days   ·   longest streak %d days" % (
        s["total_contributions"], s["active_days"], s["longest_streak"]
    ), font=f_meta, fill=BODY)
    save(img, "stats-calendar.png")


if __name__ == "__main__":
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if not token:
        sys.exit("GITHUB_TOKEN is required")
    stats = summarize(fetch_stats(token))
    print(json.dumps({k: v for k, v in stats.items() if k not in ("weeks", "weeks_dates", "languages")}, ensure_ascii=False))
    render_overview(stats)
    render_languages(stats)
    render_calendar(stats)
