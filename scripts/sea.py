"""Draws assets/sea.svg from the public contribution calendar. No token needed.
Run: python scripts/sea.py [github-username]"""
import re
import sys
import urllib.request
from datetime import date

from art import CRIMSON, GOLD, MONO, OUT, PAPER, SERIF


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


def swell(y, amp, fill, cls):
    d = f"M-200 {y}" + "".join(f"q50 {-amp if i % 2 else amp} 100 0" for i in range(16))
    return f'<path class="{cls}" d="{d}V400H-200Z" fill="{fill}"/>'


SHIP = f'''<g class="bob"><path d="M-46 -20Q0 -8 50 -26L38 0Q0 8 -34 0Z" fill="#4a2314"/><path d="M-44 -15Q0 -3 47 -20" fill="none" stroke="{GOLD}" stroke-width="2.5"/>
<path d="M-18 -16V-88M16 -16V-104M48 -25L72 -40" stroke="#2c140c" stroke-width="3.5"/><path d="M18 -98Q48 -72 20 -30Q34 -66 18 -98ZM-1 -92H33Q42 -62 33 -36H-1Q9 -64 -1 -92Z" fill="{CRIMSON}"/>
<path d="M-36 -78H-4Q4 -54 -4 -32H-36Q-27 -54 -36 -78Z" fill="{PAPER}"/><path d="M19 -78L23 -66L35 -63L23 -60L19 -48L15 -60L5 -63L15 -66Z" fill="{GOLD}"/><path d="M16 -104L-6 -110L16 -116Z" fill="{GOLD}"/></g>'''


def draw(days):
    weeks = {}
    for d, n in days:
        weeks.setdefault(d.toordinal() // 7, []).append((d, n))
    weeks = [weeks[k] for k in sorted(weeks)]
    totals = [sum(n for _, n in w) for w in weeks]
    top, step = max(totals) or 1, 1120 / (len(weeks) - 1)
    pts = [(40 + i * step, 322 - 150 * (t / top) ** .5) for i, t in enumerate(totals)]
    line = f"M0 322L{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        m = (x0 + x1) / 2
        line += f"C{m:.1f} {y0:.1f} {m:.1f} {y1:.1f} {x1:.1f} {y1:.1f}"
    line += "L1200 322"
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{2.5+min(3, len([1 for _, n in w if n])*.6):.1f}" fill="{GOLD}"/>' for (x, y), w, t in zip(pts, weeks, totals) if t)
    months, seen = "", None
    for i, w in enumerate(weeks):
        m = w[0][0].month
        if m != seen and i < len(weeks) - 1 and (seen is not None or w[0][0].day < 20):
            months += f'<text x="{40+i*step:.1f}" y="392" font-family="{MONO}" font-size="14" fill="{PAPER}">{w[0][0]:%b}</text>'
        seen = m
    px, py = pts[totals.index(max(totals))]
    px = min(max(px, 60), 1120)
    total, active, longest, best = stats(days)
    cells = [(f"{total:,}", "contributions this year"), (active, "days at sea"), (longest, "longest streak, days"), (best[1], f"best day, {best[0]:%b} {best[0].day}")]
    nums = "".join(f'<text x="{180+i*280}" y="446" text-anchor="middle" font-family="{SERIF}" font-weight="700" font-size="36" fill="{GOLD}">{a}</text>'
                   f'<text x="{180+i*280}" y="472" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{PAPER}">{b}</text>' for i, (a, b) in enumerate(cells))
    label = f"The past year as a sea: {total} contributions, longest streak {longest} days"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 490" width="1200" height="490" role="img" aria-label="{label}"><title>{label}</title>
<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a0c18"/><stop offset=".55" stop-color="#a3232d"/><stop offset="1" stop-color="#f0a848"/></linearGradient><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b6f8a"/><stop offset="1" stop-color="#0d2338"/></linearGradient></defs>
<style>.a{{animation:a 9s ease-in-out infinite alternate}}.b{{animation:a 13s ease-in-out infinite alternate-reverse}}@keyframes a{{to{{transform:translateX(100px)}}}}.bob{{animation:b 4s ease-in-out infinite alternate}}@keyframes b{{from{{transform:rotate(-3deg)}}to{{transform:rotate(4deg) translateY(-4px)}}}}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<path d="M0 0H1200V400H0Z" fill="url(#s)"/><circle cx="820" cy="236" r="78" fill="#ffd98a"/>
<path d="M150 92q14 -14 26 0q12 -14 26 0M226 124q10 -10 19 0q9 -10 19 0M1010 84q12 -12 23 0q11 -12 23 0" fill="none" stroke="#2a0c18" stroke-width="3" stroke-linecap="round"/>
{swell(262, 26, "#6b2433", "a")}{swell(290, 22, "#3c2540", "b")}<g transform="translate({px:.1f} {py+5:.1f})">{SHIP}</g>
<path d="{line}V490H0Z" fill="url(#w)"/><path d="{line}" fill="none" stroke="{PAPER}" stroke-width="3"/>{dots}
<path d="M0 372H1200V490H0Z" fill="#0d1a2b"/>{months}{nums}</svg>
'''


if __name__ == "__main__":
    user = sys.argv[1] if len(sys.argv) > 1 else "Narayanan-D-05"
    req = urllib.request.Request(f"https://github.com/users/{user}/contributions", headers={"User-Agent": "profile-sea"})
    html = urllib.request.urlopen(req, timeout=30).read().decode()
    (OUT / "sea.svg").write_text(draw(parse(html)), encoding="utf-8")
