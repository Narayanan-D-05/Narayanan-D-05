"""Draws assets/city.svg from the public contribution calendar. No token needed.
Run: python scripts/city.py [github-username]"""
import re
import sys
import urllib.request
from datetime import date

from art import AMBER, FOG, INK, MONO, OUT, PAPER, SERIF, TEAL, fog, svg


def parse(html):
    """Return [(date, count)] sorted by date."""
    ids = {}
    for td in re.findall(r"<td[^>]*data-date[^>]*>", html):
        ids[re.search(r'id="([^"]+)"', td)[1]] = date.fromisoformat(re.search(r'data-date="([^"]+)"', td)[1])
    days = []
    for target, text in re.findall(r'<tool-tip[^>]*\bfor="([^"]+)"[^>]*>([^<]*)', html):
        if target in ids:
            m = re.match(r"\s*([\d,]+) contribution", text)
            days.append((ids[target], int(m[1].replace(",", "")) if m else 0))
    if len(days) < 300 or len(days) != len(ids):
        raise SystemExit(f"Calendar format changed: {len(ids)} cells, {len(days)} counts. Keeping the old picture.")
    return sorted(days)


def stats(days):
    run = longest = 0
    for _, n in days:
        run = run + 1 if n else 0
        longest = max(longest, run)
    return sum(n for _, n in days), sum(1 for _, n in days if n), longest, max(days, key=lambda d: d[1])


def draw(days):
    weeks = {}
    for d, n in days:
        weeks.setdefault((d.toordinal()) // 7, []).append((d, n))
    weeks = [weeks[k] for k in sorted(weeks)]
    totals = [sum(n for _, n in w) for w in weeks]
    top, base, step = max(totals) or 1, 340, 1120 / len(weeks)
    peak, body, seen = totals.index(max(totals)), "", None
    for i, (w, t) in enumerate(zip(weeks, totals)):
        x, bw, h = 40 + i * step, step - 2, 16 + 170 * (t / top) ** .5
        y = base - h
        body += f'<path d="M{x:.1f} {base}V{y:.1f}l{bw/2:.1f} -{bw*.55:.1f}l{bw/2:.1f} {bw*.55:.1f}V{base}Z" fill="#0f1730" stroke="#2f4270"/>'
        lit = [n for _, n in w if n]
        for j, n in enumerate(lit):
            wy = y + 6 + j * max(8, (h - 14) / 7)
            if wy < base - 7:
                body += f'<rect x="{x+bw*.28:.1f}" y="{wy:.1f}" width="{bw*.44:.1f}" height="6" rx="1" fill="{AMBER}" opacity="{min(1, .45+n/12):.2f}"/>'
        if i == peak:
            body += f'<circle class="flick" cx="{x+bw/2:.1f}" cy="{y-12:.1f}" r="58" fill="url(#glow)"/>'
        m = w[0][0].month
        if m != seen and i < len(weeks) - 1 and (seen is not None or w[0][0].day < 20):
            body += f'<text x="{x:.1f}" y="362" font-family="{MONO}" font-size="13" fill="{FOG}">{w[0][0]:%b}</text>'
        seen = m
    total, active, longest, best = stats(days)
    cells = [(f"{total:,}", "contributions this year"), (active, "active days"), (longest, "longest streak, days"), (best[1], f"best day, {best[0]:%b} {best[0].day}")]
    nums = "".join(f'<text x="{180+i*280}" y="418" text-anchor="middle" font-family="{SERIF}" font-weight="700" font-size="34" fill="{PAPER}">{a}</text>'
                   f'<text x="{180+i*280}" y="442" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{TEAL}">{b}</text>' for i, (a, b) in enumerate(cells))
    return svg(1200, 464, f'<path fill="url(#sky)" d="M0 0H1200V340H0Z"/><circle cx="170" cy="86" r="42" fill="#dcebe8"/>{body}{fog(270,70)}'
               f'<path d="M0 340H1200V464H0Z" fill="{INK}"/>' + "".join(re.findall(r'<text[^>]*y="362".*?</text>', body)) + nums,
               f"The past year as a city: {total} contributions, longest streak {longest} days")


if __name__ == "__main__":
    user = sys.argv[1] if len(sys.argv) > 1 else "Narayanan-D-05"
    req = urllib.request.Request(f"https://github.com/users/{user}/contributions", headers={"User-Agent": "profile-city"})
    html = urllib.request.urlopen(req, timeout=30).read().decode()
    (OUT / "city.svg").write_text(draw(parse(html)), encoding="utf-8")
