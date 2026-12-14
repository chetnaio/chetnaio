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
<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="22"/></clipPath></defs>
<g clip-path="url(#c)">
<image href="{hero}" width="{W}" height="{H}" preserveAspectRatio="xMidYMid slice"/>
{dust(70, 0, 760, 380, 640, -60)}
<text x="58" y="140" font-family="{SERIF}" font-size="62" fill="{INK}">One marketer and a few agents</text>
<text x="58" y="214" font-family="{SERIF}" font-size="62" fill="{INK}">can <tspan fill="{RUST}" font-style="italic">outrun a whole team.</tspan></text>
</g>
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
 ("pipeline-on-autopilot", "Pipeline on autopilot", "Signal-based lead lists, cold email, DMs,", "tracking, attribution and stack audits.", "10 skills", "◎"),
 ("gtm-stack-for-80-bucks", "GTM stack for 80 bucks", "Scrape, research, check hiring, score, write", "and send on tools you own. Free stack.", "11 skills", "⚙"),
 ("ugc-ad-factory", "UGC ad factory", "UGC briefs, hooks from Reddit and ad libraries,", "creator outreach, avatar video and reel QA.", "10 skills", "▶"),
 ("get-cited-by-chatgpt", "Get cited by ChatGPT", "Get named and cited by ChatGPT,", "Perplexity, Gemini and AI Overviews.", "6 skills", "✦"),
 ("outrank-anyone", "Outrank anyone", "Keyword plans, content briefs,", "programmatic SEO and technical checks.", "6 skills", "⌕"),
 ("google-ads-autopilot", "Google Ads autopilot", "Audits, search terms, CPA diagnosis", "and campaign builds.", "7 skills", "G"),
 ("meta-ads-autopilot", "Meta Ads autopilot", "Audits, campaign builds, creative", "testing and fatigue checks.", "9 skills", "∞"),
 ("fix-my-landing-page", "Fix my landing page", "Positioning, landing pages, A/B test", "maths and social post scoring.", "6 skills", "↗"),
 ("one-person-marketing-team", "One-person marketing team", "AEO, SEO, Google, Meta and CRO", "in a single install.", "one install", "★"),
]
for repo, title, l1, l2, chip, glyph in packs:
    save(f"pack-{repo}", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 190" width="620" height="190">
<rect x=".5" y=".5" width="619" height="189" rx="16" fill="#FFFFFF" stroke="{LINE}"/>
<text x="32" y="58" font-family="{SERIF}" font-size="28" fill="{INK}">{esc(title)}</text>
<text x="588" y="56" text-anchor="end" font-family="{SANS}" font-size="15" fill="{MUTED}">{chip}</text>
<text x="32" y="98" font-family="{SANS}" font-size="17" fill="#4A453F">{esc(l1)}</text>
<text x="32" y="122" font-family="{SANS}" font-size="17" fill="#4A453F">{esc(l2)}</text>
<text x="32" y="160" font-family="{MONO}" font-size="13.5" fill="{MUTED}">npx skills add chetnaio/<tspan fill="{RUST}">{repo}</tspan></text>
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
