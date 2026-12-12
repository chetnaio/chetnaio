#!/usr/bin/env python3
"""Light 'desert noon' theme SVGs for the profile README.
Animations are additive only: drift, pulse, shine, blink. Nothing fades in.
Run from repo root: python3 tools/make_light.py
"""
import base64, io, os, random
from PIL import Image

OUT = "assets/light"
os.makedirs(OUT, exist_ok=True)
INK, MUTED, LINE, RUST, PAPER, SKY, SAND = "#1D1B18", "#6E675E", "#DCD5C9", "#A03A22", "#FBFAF7", "#E8ECEF", "#EFE7DA"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
SERIF = "Georgia, 'Times New Roman', serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
random.seed(7)

def b64(path, width, q=74):
    im = Image.open(path).convert("RGB")
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=q, optimize=True, progressive=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()

def save(name, svg):
    with open(f"{OUT}/{name}.svg", "w") as f: f.write(svg)
    print(name, round(len(svg) / 1024), "KB")

def esc(t): return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def dust(n, x0, x1, y0, y1, dx, color="#C9B48F"):
    out = []
    for i in range(n):
        x, y, r = random.uniform(x0, x1), random.uniform(y0, y1), random.uniform(1.2, 3.4)
        d, b = random.uniform(5, 11), random.uniform(0, 6)
        o = random.uniform(.25, .6)
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{color}" opacity="{o:.2f}">'
                   f'<animateTransform attributeName="transform" type="translate" values="0 0;{dx} {random.uniform(-14,6):.0f};0 0" dur="{d:.1f}s" begin="-{b:.1f}s" repeatCount="indefinite"/>'
                   f'<animate attributeName="r" values="{r:.1f};{r*1.6:.1f};{r:.1f}" dur="{d/2:.1f}s" begin="-{b:.1f}s" repeatCount="indefinite"/></circle>')
    return "".join(out)

# 1. hero -------------------------------------------------------------------------
W, H = 1280, 726
hero = b64("assets/light/src/hero.png", 1600, 72)
save("hero", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="22"/></clipPath>
<linearGradient id="veil" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#EEF1F3" stop-opacity=".92"/><stop offset=".55" stop-color="#EEF1F3" stop-opacity=".35"/><stop offset="1" stop-color="#EEF1F3" stop-opacity="0"/></linearGradient>
<linearGradient id="vf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".6" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
<mask id="vm"><rect width="{W}" height="420" fill="url(#vf)"/></mask>
<linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>
<g clip-path="url(#c)">
<image href="{hero}" width="{W}" height="{H}" preserveAspectRatio="xMidYMid slice"/>
<rect width="{W}" height="420" fill="url(#veil)" mask="url(#vm)"/>
{dust(70, 0, 760, 380, 640, -60)}
<g font-family="{SANS}">
<circle cx="64" cy="70" r="6" fill="{RUST}"><animate attributeName="r" values="6;8.5;6" dur="2.4s" repeatCount="indefinite"/></circle>
<text x="82" y="76" font-size="17" letter-spacing="3" fill="{INK}" font-weight="600">CHETNA SHARMA  ·  GTM ENGINEER</text>
<text x="58" y="160" font-family="{SERIF}" font-size="58" fill="{INK}">Sue me if my GTM won't</text>
<text x="58" y="228" font-family="{SERIF}" font-size="58" fill="{INK}">survive a CFO meeting <tspan fill="{RUST}">;)</tspan></text>
<rect x="-300" y="110" width="240" height="140" fill="url(#sh)" transform="skewX(-18)"><animate attributeName="x" values="-300;-300;1100" keyTimes="0;.7;1" dur="7s" repeatCount="indefinite"/></rect>
<text x="60" y="280" font-size="21" fill="#3C3833">GTM Lead at Runable · ex Head of Growth at Bulba ($6.5K → $250K MRR)</text>
<text x="60" y="310" font-size="21" fill="#3C3833">I turn what works on real accounts into open-source agent skills.</text>
</g></g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="22" fill="none" stroke="{LINE}"/>
</svg>''')

# 2. proof cards -----------------------------------------------------------------
cards = [("$6.5K → $250K", "MRR at Bulba, as the only growth hire", "40x"),
         ("2M+", "people use Runable, where I lead GTM", "now"),
         ("$3.7M", "a year in ad spend I ran at KIT Global", "CPL $57 → $2")]
cw, gap = 404, 34
g = []
for i, (big, small, chip) in enumerate(cards):
    x = i * (cw + gap)
    g.append(f'''<g transform="translate({x},0)"><rect x=".5" y=".5" width="{cw-1}" height="199" rx="18" fill="{PAPER}" stroke="{LINE}"/>
<text x="28" y="46" font-family="{SANS}" font-size="14" letter-spacing="2" fill="{MUTED}">{["BULBA","RUNABLE","KIT GLOBAL"][i]}</text>
<rect x="{cw-28-len(chip)*9-22}" y="26" width="{len(chip)*9+22}" height="28" rx="14" fill="#F4E3DC"/>
<text x="{cw-28-(len(chip)*9+22)/2}" y="45" text-anchor="middle" font-family="{SANS}" font-size="14" font-weight="600" fill="{RUST}">{esc(chip)}</text>
<text x="28" y="118" font-family="{SERIF}" font-size="{50 if len(big)<10 else 44}" fill="{INK}">{esc(big)}</text>
<text x="28" y="164" font-family="{SANS}" font-size="17" fill="{MUTED}">{esc(small)}</text></g>''')
save("proof", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 200" width="1280" height="200">
<defs><linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".8"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="cc">{"".join(f'<rect x="{i*(cw+gap)}" width="{cw}" height="200" rx="18"/>' for i in range(3))}</clipPath></defs>
{"".join(g)}
<g clip-path="url(#cc)"><rect x="-400" y="0" width="180" height="200" fill="url(#sh)" transform="skewX(-20)"><animate attributeName="x" values="-400;-400;1500" keyTimes="0;.6;1" dur="8s" repeatCount="indefinite"/></rect></g>
</svg>''')

# 3. pack cards ------------------------------------------------------------------
packs = [
 ("gtm-engineering-skills", "GTM engineering", "Signal-based lead lists, cold email, DMs,", "tracking, attribution and stack audits.", "10 skills", "◎"),
 ("creative-ugc-engineering-skills", "Creative & UGC engineering", "UGC briefs, hooks from Reddit and ad libraries,", "creator outreach, avatar video and reel QA.", "10 skills", "▶"),
 ("aeo-skills", "AEO", "Get named and cited by ChatGPT,", "Perplexity, Gemini and AI Overviews.", "6 skills", "✦"),
 ("seo-skills", "SEO", "Keyword plans, content briefs,", "programmatic SEO and technical checks.", "6 skills", "⌕"),
 ("google-ads-skills", "Google Ads", "Audits, search terms, CPA diagnosis", "and campaign builds.", "7 skills", "G"),
 ("meta-ads-skills", "Meta Ads", "Audits, campaign builds, creative", "testing and fatigue checks.", "9 skills", "∞"),
 ("cro-skills", "CRO", "Positioning, landing pages, A/B test", "maths and social post scoring.", "6 skills", "↗"),
 ("growth-skills", "Growth (all-in-one)", "AEO, SEO, Google, Meta and CRO", "in a single install.", "one install", "★"),
]
for repo, title, l1, l2, chip, glyph in packs:
    cwid = len(chip) * 8.6 + 24
    save(f"pack-{repo}", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 210" width="620" height="210">
<rect x=".5" y=".5" width="619" height="209" rx="18" fill="{PAPER}" stroke="{LINE}"/>
<circle cx="52" cy="56" r="24" fill="#F4E3DC"/><text x="52" y="64" text-anchor="middle" font-family="{SANS}" font-size="22" font-weight="700" fill="{RUST}">{glyph}</text>
<text x="90" y="50" font-family="{SANS}" font-size="13" letter-spacing="2" fill="{MUTED}">SKILL PACK</text>
<text x="90" y="76" font-family="{SERIF}" font-size="27" fill="{INK}">{esc(title)}</text>
<rect x="{592-cwid}" y="30" width="{cwid}" height="28" rx="14" fill="none" stroke="{LINE}"/>
<text x="{592-cwid/2}" y="49" text-anchor="middle" font-family="{SANS}" font-size="14" fill="{INK}">{chip}</text>
<text x="28" y="122" font-family="{SANS}" font-size="17" fill="#45403A">{esc(l1)}</text>
<text x="28" y="146" font-family="{SANS}" font-size="17" fill="#45403A">{esc(l2)}</text>
<line x1="28" y1="168" x2="592" y2="168" stroke="{LINE}"/>
<text x="28" y="192" font-family="{MONO}" font-size="13.5" fill="{MUTED}">npx skills add pengirlchetna/<tspan fill="{RUST}">{repo}</tspan></text>
<circle cx="584" cy="188" r="4" fill="{RUST}"><animate attributeName="opacity" values="1;.25;1" dur="2s" repeatCount="indefinite"/></circle>
</svg>''')

# 4. divider ---------------------------------------------------------------------
save("divider", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 24" width="1280" height="24">
<line x1="0" y1="12" x2="1280" y2="12" stroke="{LINE}"/>
<circle cy="12" r="3.5" fill="{RUST}"><animate attributeName="cx" values="0;1280" dur="9s" repeatCount="indefinite"/></circle>
</svg>''')

# 5. footer (the statue, in daylight) ------------------------------------------------
foot = b64("assets/light/src/statue.png", 1500, 70)
save("footer", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 726" width="1280" height="726">
<defs><clipPath id="c"><rect width="1280" height="726" rx="22"/></clipPath>
<radialGradient id="glow"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".4" stop-color="#BFD8F0" stop-opacity=".6"/><stop offset="1" stop-color="#BFD8F0" stop-opacity="0"/></radialGradient></defs>
<g clip-path="url(#c)"><image href="{foot}" width="1280" height="726" preserveAspectRatio="xMidYMid slice"/>
{dust(40, 0, 1280, 420, 700, -50)}
<circle cx="465" cy="191" r="26" fill="url(#glow)"><animate attributeName="r" values="22;34;22" dur="3s" repeatCount="indefinite"/></circle>
<g font-family="{SANS}">
<text x="56" y="92" font-family="{SERIF}" font-size="38" fill="{INK}">You made it</text>
<text x="56" y="136" font-family="{SERIF}" font-size="38" fill="{INK}">to the end.</text>
<text x="58" y="176" font-size="18" fill="#3C3833">Most people stop at the hero.</text>
<text x="58" y="202" font-size="18" fill="#3C3833">Come say hi, I reply.</text></g></g>
<rect x=".5" y=".5" width="1279" height="725" rx="22" fill="none" stroke="{LINE}"/>
</svg>''')
