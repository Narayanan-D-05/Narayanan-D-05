"""Draws the bounty-poster project cards. Run: python scripts/art.py"""
import random
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
INK, CRIMSON, GOLD, PAPER = "#1a0d0d", "#b3172b", "#e9b949", "#f0dfb8"
SERIF = "Rockwell,Georgia,'Times New Roman',serif"
MONO = "ui-monospace,Consolas,Menlo,monospace"

CARDS = [
    ("crucible", "Crucible", "AI agents earn their spending limits", "by forecasting real prices on-chain.", "TypeScript / Hedera", "M0 -26L22 -8L14 24H-14L-22 -8Z"),
    ("bonded", "Bonded", "Checks every fact behind an invoice", "before an AI agent can pay it.", "TypeScript, Move / Sui", "M-18 -4V-12a18 18 0 0 1 36 0V-4h6V26H-24V-4ZM-10 -4H10V-12a10 10 0 0 0 -20 0ZM0 5a5 5 0 0 0 -3 9V20H3V14a5 5 0 0 0 -3 -9Z"),
    ("reins", "Reins", "A kill switch for spending agents:", "one passkey tap revokes access.", "TypeScript, Solidity / Monad", "M-5 -26H5V2H-5ZM-20 -14A26 26 0 1 0 20 -14L13 -7A16 16 0 1 1 -13 -7Z"),
    ("companion", "Companion", "Family is the second key when a", "student pays someone new.", "JavaScript / CKB Fiber", "M-14 -24a14 14 0 1 1 9 26V8H4V16H-5V26H-15V0A14 14 0 0 1 -14 -24Z"),
    ("corvex", "Corvex", "One fair opening price for tokenized", "stocks, as a Uniswap v4 hook.", "Solidity, TypeScript", "M-3 -26H3V-20H24L32 4H12L20 -14H3V18H14V25H-14V18H-3V-14H-20L-12 4H-32L-24 -20H-3Z"),
    ("solvane", "Solvane", "Fixed-payout downside cover on SOL,", "resolved by Pyth. Live on devnet.", "Rust, TypeScript / Solana", "M0 -28A28 28 0 0 1 28 0H3V18a9 9 0 0 1 -18 0h6a3 3 0 0 0 6 0V0H-28A28 28 0 0 1 0 -28Z"),
    ("undo-send", "Undo Send", "Cardano payments you can cancel, and", "that come back if never claimed.", "Aiken, TypeScript / Cardano", "M-28 0L-6 -22V-8H10a17 17 0 0 1 0 34H-6V15H10a6 6 0 0 0 0 -12H-6V20Z"),
    ("hide-and-seek", "Hide & Seek", "A game where even the blockchain", "cannot see which box you picked.", "TypeScript, Solidity / Zama FHE", "M-30 0Q0 -32 30 0Q0 32 -30 0ZM0 -11a11 11 0 1 0 .1 0Z"),
]


def poster(slug, name, a, b, tech, icon, no):
    r, e = random.Random(slug), escape
    j = lambda: r.uniform(0, 5)
    pts = [(x, 2 + j()) for x in range(3, 418, 14)] + [(417 - j(), y) for y in range(8, 165, 12)] + \
          [(x, 168 - j()) for x in range(417, 2, -14)] + [(3 + j(), y) for y in range(162, 6, -12)]
    edge = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
    label = e(f"{name}: {a} {b} {tech}", quote=True)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 170" width="420" height="170" role="img" aria-label="{label}"><title>{label}</title>
<defs><radialGradient id="p" cx=".55" cy=".45" r=".75"><stop offset=".5" stop-color="{PAPER}"/><stop offset="1" stop-color="#cfa968"/></radialGradient></defs>
<path d="{edge}" fill="url(#p)" stroke="#8a6231" stroke-width="1.5"/>
<rect x="16" y="18" width="88" height="134" fill="{CRIMSON}"/><rect x="21" y="23" width="78" height="124" fill="none" stroke="{GOLD}" stroke-width="1.5"/>
<path transform="translate(60 78)" d="{icon}" fill="{PAPER}" fill-rule="evenodd"/><text x="60" y="134" text-anchor="middle" font-family="{MONO}" font-size="12" font-weight="700" fill="{GOLD}">No. {no}</text>
<text x="120" y="50" font-family="{SERIF}" font-size="27" font-weight="700" fill="{INK}">{e(name)}</text><path d="M120 60H398" stroke="{CRIMSON}" stroke-width="2.5"/>
<text font-family="{SERIF}" font-size="16" fill="#3d2417"><tspan x="120" y="86">{e(a)}</tspan><tspan x="120" y="107">{e(b)}</tspan></text>
<text x="120" y="143" font-family="{MONO}" font-size="13" font-weight="700" fill="#8f1022">{e(tech)}</text></svg>
'''


if __name__ == "__main__":
    (OUT / "cards").mkdir(parents=True, exist_ok=True)
    for i, c in enumerate(CARDS, 1):
        (OUT / "cards" / f"{c[0]}.svg").write_text(poster(*c, i), encoding="utf-8")
