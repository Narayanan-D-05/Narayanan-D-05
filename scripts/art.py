"""Draws the wanted-poster project cards. Run: python scripts/art.py"""
import base64
import random
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
INK, CRIMSON, GOLD, PAPER = "#1a0d0d", "#b3172b", "#e9b949", "#f0dfb8"
SERIF = "Rockwell,Georgia,'Times New Roman',serif"
MONO = "ui-monospace,Consolas,Menlo,monospace"

# reward = bytes of code in the repo (GitHub languages API, December 2026)
CARDS = [
    ("crucible", "Crucible", ['AI agents earn their', 'spending limits by', 'forecasting real prices.'], "TypeScript / Hedera", 299545),
    ("bonded", "Bonded", ['Checks every fact behind', 'an invoice before an', 'AI agent can pay it.'], "Move / Sui", 905833),
    ("reins", "Reins", ['A kill switch for AI', 'agents that spend. One', 'passkey tap stops them.'], "Solidity / Monad", 300357),
    ("companion", "Companion", ['Family is the second key', 'when a student pays', 'someone new.'], "JavaScript / CKB Fiber", 161184),
    ("corvex", "Corvex", ['One fair opening price', 'for tokenized stocks, as', 'a Uniswap v4 hook.'], "Solidity / Uniswap v4", 446572),
    ("solvane", "Solvane", ['Fixed-payout downside', 'cover on SOL, resolved', 'by Pyth. On devnet.'], "Rust / Solana", 465208),
    ("undo-send", "Undo Send", ['Cardano payments you can', 'cancel, and that return', 'if never claimed.'], "Aiken / Cardano", 213942),
    ("hide-and-seek", "Hide & Seek", ['A game where even the', 'blockchain cannot see', 'which box you picked.'], "Solidity / Zama FHE", 230438),
]


def poster(slug, name, lines, tech, reward):
    r, e = random.Random(slug), escape
    j = lambda: r.uniform(0, 6)
    pts = [(x, 6 + j()) for x in range(8, 294, 12)] + [(293 - j(), y) for y in range(16, 446, 13)] + \
          [(x, 450 - j()) for x in range(292, 6, -12)] + [(7 + j(), y) for y in range(442, 14, -13)]
    edge = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
    spots = "".join(f'<circle cx="{r.randint(15,285)}" cy="{r.randint(20,440)}" r="{r.uniform(1,7):.1f}" opacity="{r.uniform(.05,.16):.2f}"/>' for _ in range(26))
    still = base64.b64encode((OUT / "stills" / f"{slug}.jpg").read_bytes()).decode()
    label = e(f"Wanted: {name}. {' '.join(lines)} {tech}. Reward: {reward:,} bytes of code", quote=True)
    text = "".join(f'<tspan x="150" y="{322+i*20}">{e(t)}</tspan>' for i, t in enumerate(lines))
    star = "M0 -11L3 -3L11 0L3 3L0 11L-3 3L-11 0L-3 -3Z"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 456" width="300" height="456" role="img" aria-label="{label}"><title>{label}</title>
<defs><radialGradient id="p" cy=".45" r=".78"><stop offset=".45" stop-color="{PAPER}"/><stop offset="1" stop-color="#bd9150"/></radialGradient></defs>
<g transform="rotate({r.uniform(-1.2, 1.2):.2f} 150 228)"><path d="{edge}" fill="url(#p)" stroke="#7a5428" stroke-width="1.5"/><g fill="#7a4a1c">{spots}</g>
<text x="150" y="58" text-anchor="middle" font-family="{SERIF}" font-size="47" font-weight="700" textLength="204" lengthAdjust="spacingAndGlyphs" fill="{INK}">WANTED</text>
<path transform="translate(31 42)" d="{star}" fill="{CRIMSON}"/><path transform="translate(269 42)" d="{star}" fill="{CRIMSON}"/>
<image x="24" y="72" width="252" height="200" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{still}"/><path d="M24 72H276V272H24Z" fill="none" stroke="{INK}" stroke-width="4"/>
<path d="M12 250H288L280 271L288 292H12L20 271Z" fill="{CRIMSON}"/><text x="150" y="281" text-anchor="middle" font-family="{SERIF}" font-size="30" font-weight="700" fill="#fff4d8">{e(name)}</text>
<text text-anchor="middle" font-family="{SERIF}" font-size="17.5" fill="#33190f">{text}</text>
<path d="M28 374H272" stroke="{INK}" stroke-width="2"/><text x="150" y="405" text-anchor="middle" font-family="{SERIF}" font-size="29" font-weight="700" fill="{INK}">{reward:,}</text>
<text x="150" y="420" text-anchor="middle" font-family="{MONO}" font-size="12" fill="#33190f">bytes of code</text>
<text x="150" y="438" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="700" fill="#8f1022">{e(tech)}</text></g></svg>
'''


if __name__ == "__main__":
    (OUT / "cards").mkdir(parents=True, exist_ok=True)
    for c in CARDS:
        (OUT / "cards" / f"{c[0]}.svg").write_text(poster(*c), encoding="utf-8")
