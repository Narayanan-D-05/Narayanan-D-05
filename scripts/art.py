"""Draws the static artwork: banner, dossier panel, project cards, footer.
Run: python scripts/art.py"""
import random
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
INK, NIGHT, SLATE, FOG = "#0b0f1c", "#141b31", "#26314f", "#9fb3c4"
AMBER, TEAL, PAPER = "#f5b14c", "#49c5b1", "#f3ead7"
SERIF = "Georgia,'Times New Roman',serif"
MONO = "ui-monospace,Consolas,Menlo,monospace"

DEFS = f'''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{INK}"/><stop offset=".6" stop-color="#1d2950"/><stop offset="1" stop-color="#35507a"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="{AMBER}" stop-opacity=".85"/><stop offset=".35" stop-color="{AMBER}" stop-opacity=".25"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient>
<radialGradient id="halo"><stop offset=".5" stop-color="#d8ecee" stop-opacity=".35"/><stop offset="1" stop-color="#d8ecee" stop-opacity="0"/></radialGradient>
<linearGradient id="mist" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{FOG}" stop-opacity="0"/><stop offset="1" stop-color="{FOG}" stop-opacity=".42"/></linearGradient>
</defs>
<style>
.flick{{animation:f 3.4s ease-in-out infinite}}@keyframes f{{0%,100%{{opacity:.95}}45%{{opacity:.7}}55%{{opacity:1}}70%{{opacity:.8}}}}
.drift{{animation:d 26s ease-in-out infinite alternate}}@keyframes d{{to{{transform:translateX(-140px)}}}}
.float{{animation:u 6s ease-in-out infinite alternate}}@keyframes u{{to{{transform:translateY(-14px)}}}}
.wave{{animation:w 4s ease-in-out infinite alternate}}@keyframes w{{to{{transform:skewY(4deg)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>'''


def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{escape(label, quote=True)}"><title>{escape(label)}</title>{DEFS}{body}</svg>\n')


def roofs(seed, base, lo, hi, fill, lit, w=1200, bottom=420):
    r, x, out, win = random.Random(seed), -20, [], []
    while x < w:
        bw, bh = r.randint(48, 96), r.randint(lo, hi)
        top, peak = base - bh, r.randint(14, 40)
        out.append(f"M{x} {bottom}V{top}L{x+bw/2} {top-peak}L{x+bw} {top}V{bottom}Z")
        cx = x + bw * .7
        out.append(f"M{cx} {top}v-{peak+6}h9v{peak+6}z")
        for wy in range(top + 14, base, 26):
            for wx in range(x + 11, x + bw - 14, 20):
                if r.random() < lit:
                    win.append(f'<path d="M{wx} {wy+12}v-8a4 4 0 0 1 8 0v8z"/>')
        x += bw - 3
    return f'<path fill="{fill}" d="{"".join(out)}"/><g fill="{AMBER}" opacity=".75">{"".join(win)}</g>'


def fog(y, h, w=1200):
    p = f"M-160 {y+30}"
    for i in range(9):
        p += f"q90 {-34 if i % 2 else 26} 180 0"
    return f'<path class="drift" d="{p}V{y+h}H-160Z" fill="url(#mist)"/>'


def lantern(x, y, s=1):
    return f'''<g transform="translate({x} {y}) scale({s})"><circle class="flick" r="120" cy="36" fill="url(#glow)"/>
<path d="M-12 4Q0 -20 12 4" fill="none" stroke="#c9964a" stroke-width="3"/><path d="M-20 14L-10 3H10L20 14Z" fill="#6d4a2a"/>
<path d="M-17 14H17L21 56H-21Z" fill="#ffdf9a"/><path class="flick" d="M0 24Q12 40 0 52Q-12 40 0 24Z" fill="#fff8e2"/>
<path d="M-17 14L-21 56M0 14V22M17 14L21 56" stroke="#6d4a2a" stroke-width="3"/><path d="M-24 56H24V63H-24Z" fill="#6d4a2a"/></g>'''


def keeper():
    """The Lampkeeper: an original character, fox half-mask, long scarf, silver-teal hair."""
    return f'''<g stroke-linejoin="round">
<g class="wave" style="transform-origin:0px 150px"><path d="M30 142Q130 96 215 134Q262 150 318 112Q292 176 226 172Q130 160 40 188Z" fill="{TEAL}"/><path d="M52 164Q140 136 224 158Q262 160 318 112Q292 176 226 172Q130 160 40 188Z" fill="#2c8f86"/></g>
<path d="M-128 330Q-122 214 -58 176L0 164L58 176Q122 214 128 330Z" fill="#2a2140"/>
<path d="M58 176Q122 214 128 330H74Q82 232 34 180Z" fill="#1b1530"/>
<path d="M-58 176L-14 252L0 330H-34L-84 214Z" fill="#43345f"/><path d="M58 176L14 252L0 330H34L84 214Z" fill="#382b52"/>
<path d="M-16 176L0 262L16 176Z" fill="{PAPER}"/><path d="M-17 128H17V180L0 194L-17 180Z" fill="#d9ab92"/>
<path d="M-60 150Q0 196 60 150L66 184Q0 226 -66 184Z" fill="{TEAL}"/><path d="M-66 184Q0 226 66 184L64 172Q0 212 -64 172Z" fill="#2c8f86"/>
<path d="M-64 30Q-88 80 -72 142L-50 118L-46 152L-28 116H34L50 152L54 116L76 140Q88 78 62 28Z" fill="#6f93a6"/>
<path d="M-50 40Q-54 98 -30 124L0 146L30 124Q54 98 50 40Q0 6 -50 40Z" fill="#f6d3bd"/><path d="M-34 118Q0 128 34 118L0 146Z" fill="#dda98f"/>
<path d="M-11 124Q3 131 14 121" fill="none" stroke="#6b3b3b" stroke-width="2.6" stroke-linecap="round"/>
<path d="M14 80Q32 66 47 78Q45 96 30 97Q18 95 14 80Z" fill="#fff"/><ellipse cx="31" cy="84" rx="9" ry="12" fill="{AMBER}"/><ellipse cx="31" cy="85" rx="4" ry="8" fill="#4a2410"/><circle cx="35" cy="79" r="3" fill="#fff"/>
<path d="M11 81Q30 61 50 76" fill="none" stroke="#1d1830" stroke-width="4.5" stroke-linecap="round"/>
<path d="M-62 26L-44 46Q-16 44 5 60L3 98L-8 108Q-46 106 -57 78Z" fill="{PAPER}"/><path d="M-62 26L-44 46L-52 60Z" fill="#c8553d"/>
<path d="M-42 82Q-26 66 -9 84Q-26 90 -42 82Z" fill="#1d1830"/><circle class="flick" cx="-25" cy="80" r="3.6" fill="{AMBER}"/>
<path d="M-50 92L-26 98M-48 100L-28 103" stroke="#c8553d" stroke-width="3" stroke-linecap="round"/><path d="M-10 58L-4 76" stroke="#c8553d" stroke-width="5" stroke-linecap="round"/>
<path d="M-72 62Q-86 -2 -34 -26L-46 -46L-8 -32L6 -54L22 -30L56 -36L48 -16Q86 10 72 70L56 40L48 66L32 34L20 62L4 30L-14 52L-26 30L-46 44L-54 28Z" fill="#b9d6dc"/>
<path d="M48 -16Q86 10 72 70L56 40L48 66L32 34Q52 14 48 -16Z" fill="#8bb0bf"/><path d="M-50 2Q-34 -18 -6 -16M8 -12Q24 -14 34 -4" fill="none" stroke="#eefafa" stroke-width="5" stroke-linecap="round"/>
<path d="M-84 214Q-150 226 -176 176L-150 158Q-134 190 -76 186Z" fill="#43345f"/><path d="M-180 180L-150 154L-142 164L-170 192Z" fill="{AMBER}"/><path d="M-184 168Q-180 148 -160 146Q-148 150 -152 162L-170 182Z" fill="#f6d3bd"/></g>'''


def letters():
    pts = [(560, 96, -12), (632, 210, 14), (1110, 86, 18), (500, 60, 8), (1140, 300, -16)]
    return "".join(f'<g class="float" style="animation-delay:-{i*1.3}s"><g transform="translate({x} {y}) rotate({a})"><path d="M0 0H34V22H0Z" fill="{PAPER}"/>'
                   f'<path d="M0 0L17 13L34 0" fill="none" stroke="#b79f74" stroke-width="2"/><circle cx="17" cy="13" r="4" fill="#c8553d"/></g></g>' for i, (x, y, a) in enumerate(pts))


def banner():
    r = random.Random(4)
    stars = "".join(f'<circle cx="{r.randint(0,1200)}" cy="{r.randint(0,200)}" r="{r.choice([1,1.4,2])}" opacity="{r.uniform(.3,.9):.2f}"/>' for _ in range(80))
    return svg(1200, 420, f'''<path fill="url(#sky)" d="M0 0H1200V420H0Z"/><g fill="#e8f3f4">{stars}</g>
<circle cx="850" cy="165" r="230" fill="url(#halo)"/><circle cx="850" cy="165" r="138" fill="#dcebe8"/><path d="M790 90a24 24 0 1 0 1 0M900 210a34 34 0 1 0 1 0M880 78a13 13 0 1 0 1 0" fill="#bfd6d6"/>
{roofs(7,330,40,120,"#24345c",.12)}{fog(230,190)}{roofs(21,400,40,120,"#131b33",.3)}{letters()}
<g transform="translate(870 108)">{keeper()}</g>{lantern(700,262,1.05)}{fog(340,90)}
<text x="64" y="104" font-family="{MONO}" font-size="17" letter-spacing="5" fill="{TEAL}">THE LAMPLIT BUREAU</text>
<text x="60" y="174" font-family="{SERIF}" font-weight="700" font-size="66" fill="{PAPER}">Narayanan D</text>
<path d="M64 196H404" stroke="{AMBER}" stroke-width="3"/><text x="64" y="232" font-family="{SERIF}" font-style="italic" font-size="25" fill="#c9d8e2">I build the locks that money has to pass.</text>''',
               "Narayanan D: a fox-masked lampkeeper stands over a foggy gaslit city at night")


def dossier():
    rows = [("OFFICE", "Smart contracts and the apps around them"), ("SPECIALTY", "Spending limits for AI agents"),
            ("ALSO ON FILE", "Fair-price markets, held payments, private games"), ("TOOLS", "TypeScript, Solidity, Rust, Move, Aiken"),
            ("STATUS", "Lamp lit. Currently building.")]
    t = "".join(f'<g>'
                f'<text x="300" y="{112+i*48}" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{TEAL}">{a}</text>'
                f'<text x="300" y="{133+i*48}" font-family="{SERIF}" font-size="20" fill="{PAPER}">{b}</text></g>' for i, (a, b) in enumerate(rows))
    return svg(820, 370, f'''<rect x="1.5" y="1.5" width="817" height="367" rx="10" fill="{NIGHT}" stroke="{SLATE}" stroke-width="3"/>
<clipPath id="c"><rect x="28" y="56" width="236" height="286" rx="6"/></clipPath><g clip-path="url(#c)"><path fill="url(#sky)" d="M0 0H300V370H0Z"/><circle cx="146" cy="150" r="96" fill="#dcebe8" opacity=".9"/><g transform="translate(146 152) scale(.95)">{keeper()}</g></g>
<text x="28" y="38" font-family="{MONO}" font-size="14" letter-spacing="3" fill="{AMBER}">CLERK FILE 05</text><circle class="flick" cx="786" cy="33" r="7" fill="{AMBER}"/><path d="M300 74H792" stroke="{SLATE}" stroke-width="2"/>
<text x="300" y="60" font-family="{SERIF}" font-size="26" font-weight="700" fill="{PAPER}">The Lampkeeper on duty</text>{t}''',
               "Clerk file: smart contracts and the apps around them, with a focus on spending limits for AI agents")


CARDS = [
    ("crucible", "Crucible", "AI agents earn their spending limits", "by forecasting real prices on-chain.", "TypeScript / Hedera", "M0 -26L22 -8L14 24H-14L-22 -8Z"),
    ("bonded", "Bonded", "Checks every fact behind an invoice", "before an AI agent can pay it.", "TypeScript, Move / Sui", "M-18 -4V-12a18 18 0 0 1 36 0V-4h6V26H-24V-4ZM-10 -4H10V-12a10 10 0 0 0 -20 0ZM0 5a5 5 0 0 0 -3 9V20H3V14a5 5 0 0 0 -3 -9Z"),
    ("reins", "Reins", "A kill switch for spending agents:", "one passkey tap revokes access.", "TypeScript, Solidity / Monad", "M-5 -26H5V2H-5ZM-20 -14A26 26 0 1 0 20 -14L13 -7A16 16 0 1 1 -13 -7Z"),
    ("companion", "Companion", "Family is the second key when a", "student pays someone new.", "JavaScript / CKB Fiber", "M-14 -24a14 14 0 1 1 9 26V8H4V16H-5V26H-15V0A14 14 0 0 1 -14 -24Z"),
    ("corvex", "Corvex", "One fair opening price for tokenized", "stocks, as a Uniswap v4 hook.", "Solidity, TypeScript", "M-26 -16H26V-9H4V16H16V24H-16V16H-4V-9H-26Z"),
    ("solvane", "Solvane", "Fixed-payout downside cover on SOL,", "resolved by Pyth. Live on devnet.", "Rust, TypeScript / Solana", "M0 -28A28 28 0 0 1 28 0H3V18a9 9 0 0 1 -18 0h6a3 3 0 0 0 6 0V0H-28A28 28 0 0 1 0 -28Z"),
    ("undo-send", "Undo Send", "Cardano payments you can cancel, and", "that come back if never claimed.", "Aiken, TypeScript / Cardano", "M-28 0L-6 -22V-8H10a17 17 0 0 1 0 34H-6V15H10a6 6 0 0 0 0 -12H-6V20Z"),
    ("hide-and-seek", "Hide & Seek", "A game where even the blockchain", "cannot see which box you picked.", "TypeScript, Solidity / Zama FHE", "M-30 0Q0 -32 30 0Q0 32 -30 0ZM0 -11a11 11 0 1 0 .1 0Z"),
]


def card(name, a, b, tech, icon):
    e = escape
    return svg(420, 170, f'''<rect x="1.5" y="1.5" width="417" height="167" rx="8" fill="{NIGHT}" stroke="{SLATE}" stroke-width="3"/>
<path d="M3 9a6 6 0 0 1 6-6H92V167H9a6 6 0 0 1-6-6Z" fill="{INK}"/><circle class="flick" cx="48" cy="85" r="62" fill="url(#glow)" clip-path="inset(0)"/><path transform="translate(48 85)" d="{icon}" fill="{PAPER}" fill-rule="evenodd"/>
<text x="112" y="48" font-family="{SERIF}" font-size="25" font-weight="700" fill="{PAPER}">{e(name)}</text>
<text font-family="{SERIF}" font-size="16.5" fill="#c5d1dc"><tspan x="112" y="80">{e(a)}</tspan><tspan x="112" y="102">{e(b)}</tspan></text>
<text x="112" y="142" font-family="{MONO}" font-size="13" fill="{TEAL}">{e(tech)}</text>''', f"{name}: {a} {b} {tech}")


def footer():
    return svg(1200, 200, f'''<path fill="url(#sky)" d="M0 0H1200V200H0Z"/>{roofs(33,190,30,80,"#131b33",.22,bottom=200)}{fog(110,90)}{lantern(600,96,.9)}
<text x="600" y="62" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="28" fill="{PAPER}">The lamp stays on. Knock any time.</text>''', "The lamp stays on. Knock any time.")


if __name__ == "__main__":
    (OUT / "cards").mkdir(parents=True, exist_ok=True)
    for n, f in (("banner", banner), ("dossier", dossier), ("footer", footer)):
        (OUT / f"{n}.svg").write_text(f(), encoding="utf-8")
    for slug, *rest in CARDS:
        (OUT / "cards" / f"{slug}.svg").write_text(card(*rest), encoding="utf-8")
