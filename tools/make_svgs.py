"""Builds the animated SVGs for the profile README. Run: python3 tools/make_svgs.py"""
import os, html, sys, zlib
sys.path.insert(0, os.path.dirname(__file__))
from stars import sky, sky_defs
OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "live")
os.makedirs(OUT, exist_ok=True)

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
BG1, BG2, IND, CYA, ORA, TXT, MUT = "#060504", "#120D0A", "#A8774C", "#6FA3B5", "#D9733A", "#F3ECE2", "#9C9187"
GRN, PNK = "#A9B48A", "#C98B7A"
esc = html.escape


def frame(w, h, body, extra_defs="", rx=18):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{SANS}">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG1}"/><stop offset="1" stop-color="{BG2}"/></linearGradient>
<linearGradient id="ac" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{IND}"/><stop offset="1" stop-color="{CYA}"/></linearGradient>
{sky_defs()}
<clipPath id="card"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath>
{extra_defs}
</defs>
<g clip-path="url(#card)">
{sky(w, h, seed=zlib.crc32(body[:200].encode()) if isinstance(body, str) else w*h)}
{body}
</g>
<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="{rx}" fill="none" stroke="#fff" stroke-opacity="0.08"/>
</svg>
'''


def win(a, b, total, freeze=False):
    """opacity 1 between a and b seconds of a total-second loop, else 0"""
    if freeze:
        return f'<animate attributeName="opacity" values="0;1" keyTimes="0;1" dur="0.01s" begin="{a}s" fill="freeze"/>'
    kt = [0, a / total, b / total, 1]
    vals = ["0", "1", "0", "0"]
    if a == 0:
        kt, vals = [0, b / total, 1], ["1", "0", "0"]
    if b >= total:
        kt, vals = [0, a / total, 1], ["0", "1", "1"]
    return (f'<animate attributeName="opacity" values="{";".join(vals)}" keyTimes="{";".join(f"{k:.4f}" for k in kt)}" '
            f'calcMode="discrete" dur="{total}s" repeatCount="indefinite"/>')


def typed(x, y, text, start, total, end, cw, size, fill, cps=26, family=MONO, weight=400, uid="t"):
    """text typed char by char starting at `start`, shown until `end`, in a `total`-second loop"""
    n = len(text)
    dur_type = n / cps
    w = n * cw + 4
    # clip rect width grows in discrete steps
    vals, kts = ["0"], ["0"]
    for i in range(1, n + 1):
        t = start + i / cps
        kts.append(f"{t/total:.4f}")
        vals.append(f"{i*cw+2:.1f}")
    kts.append(f"{end/total:.4f}"); vals.append("0")
    if end < total:
        kts.append("1"); vals.append("0")
    else:
        kts[-1] = "1"; vals[-1] = f"{w}"
    if kts[0] == kts[1]:
        pass
    anim = (f'<animate attributeName="width" values="{";".join(vals)}" keyTimes="{";".join(kts)}" calcMode="discrete" '
            f'dur="{total}s" repeatCount="indefinite"/>')
    cid = f"c_{uid}"
    caret_x_vals = ";".join(f"{x+float(v):.1f}" for v in vals)
    caret = (f'<rect y="{y-size*0.82:.1f}" width="{cw*0.9:.1f}" height="{size*1.05:.1f}" fill="{ORA}" opacity="0">'
             f'<animate attributeName="x" values="{caret_x_vals}" keyTimes="{";".join(kts)}" calcMode="discrete" dur="{total}s" repeatCount="indefinite"/>'
             f'{win(start, end, total)}'
             f'<animate attributeName="fill-opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="0.9s" repeatCount="indefinite"/></rect>')
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y-size*1.1:.1f}" height="{size*1.6:.1f}" width="0">{anim}</rect></clipPath>'
            f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{fill}" clip-path="url(#{cid})" xml:space="preserve">{esc(text)}</text>'
            + caret)


def save(name, svg):
    p = os.path.join(OUT, name)
    open(p, "w").write(svg)
    print(f"{name}: {len(svg)/1024:.1f} KB")


# 1. typing tagline ---------------------------------------------------------
lines = [
    ("$ whoami", "GTM engineer. growth as code."),
    ("$ now", "building GTM agents at Runable (2M+ users)"),
    ("$ last-job", "Bulba: $6.3K to $250K MRR as the only growth hire"),
    ("$ ships", "32 open-source skills for GTM, AEO, SEO, ads and CRO"),
    ("$ stack", "python, agents, Claude skills, Google + Meta APIs"),
]
T = 5.0 * len(lines)
body = ['<circle cx="30" cy="36" r="6" fill="#FF5F57"/><circle cx="50" cy="36" r="6" fill="#FEBC2E"/><circle cx="70" cy="36" r="6" fill="#28C840"/>']
for i, (cmd, out) in enumerate(lines):
    s = i * 5.0
    body.append(typed(100, 42, cmd, s, T, s + 4.8, 11.4, 19, CYA, cps=22, uid=f"a{i}"))
    body.append(f'<text x="{100 + len(cmd)*11.4 + 14:.0f}" y="42" font-family="{MONO}" font-size="19" fill="{TXT}" opacity="0">{esc(out)}{win(s + len(cmd)/22 + 0.35, s + 4.8, T)}</text>')
save("terminal-tagline.svg", frame(900, 72, "\n".join(body)))

# 2. stat counters (count up once, then glow) --------------------------------
stats = [
    ("2M+", [0.2, 0.5, 0.9, 1.3, 1.7, 2], "M+", "people use Runable", IND),
    ("$250K", [12, 40, 80, 130, 190, 250], "K", "MRR at Bulba, from $6.3K", CYA),
    ("$3.7M", [0.4, 1.1, 1.9, 2.6, 3.2, 3.7], "M", "yearly ad spend run", ORA),
    ("3M+", [0.3, 0.8, 1.4, 2.1, 2.6, 3], "M+", "organic reach, $0 paid", PNK),
]
W, H = 900, 150
tw = (W - 50) / 4
body = []
for i, (final, steps, suf, label, col) in enumerate(stats):
    x0 = 20 + i * (tw + 3.3)
    cx = x0 + tw / 2
    pre = "$" if final.startswith("$") else ""
    body.append(f'<rect x="{x0:.1f}" y="18" width="{tw-6:.1f}" height="{H-36}" rx="14" fill="#fff" fill-opacity="0.03" stroke="{col}" stroke-opacity="0.35"/>')
    body.append(f'<rect x="{x0+18:.1f}" y="18" width="{tw-42:.1f}" height="3" rx="1.5" fill="{col}"><animate attributeName="opacity" values="0.35;1;0.35" dur="3s" begin="{i*0.4}s" repeatCount="indefinite"/></rect>')
    n = len(steps)
    for k, v in enumerate(steps):
        txt = final if k == n - 1 else f"{pre}{v:g}{suf.rstrip('+') if suf.endswith('+') else suf}"
        a = 0.15 * k + i * 0.15
        b = a + 0.15
        anim = (f'<animate attributeName="opacity" values="0;1" dur="0.01s" begin="{a:.2f}s" fill="freeze"/>' +
                (f'<animate attributeName="opacity" values="1;0" dur="0.01s" begin="{b:.2f}s" fill="freeze"/>' if k < n - 1 else ""))
        body.append(f'<text x="{cx:.1f}" y="78" text-anchor="middle" font-size="38" font-weight="800" fill="{TXT if k<n-1 else col}" opacity="0">{esc(txt)}{anim}</text>')
    body.append(f'<text x="{cx:.1f}" y="108" text-anchor="middle" font-size="14.5" fill="{MUT}">{esc(label)}</text>')
save("stats.svg", frame(W, H, "\n".join(body)))

# 3. MRR growth chart --------------------------------------------------------
W, H = 900, 300
pts = [(6.3, "Start"), (14, ""), (31, ""), (58, ""), (96, ""), (150, ""), (205, ""), (250, "Now")]
L, R, Tp, B = 70, 840, 70, 250
xs = [L + i * (R - L) / (len(pts) - 1) for i in range(len(pts))]
ys = [B - (v / 260) * (B - Tp) for v, _ in pts]
path = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))
area = path + f" L{xs[-1]:.1f},{B} L{xs[0]:.1f},{B} Z"
plen = sum(((xs[i+1]-xs[i])**2 + (ys[i+1]-ys[i])**2) ** 0.5 for i in range(len(xs)-1)) + 5
defs = (f'<linearGradient id="fillg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CYA}" stop-opacity="0.35"/><stop offset="1" stop-color="{CYA}" stop-opacity="0"/></linearGradient>'
        f'<clipPath id="reveal"><rect x="0" y="0" height="{H}" width="0"><animate attributeName="width" from="{L}" to="{R+20}" dur="2.4s" begin="0.3s" fill="freeze" calcMode="spline" keySplines="0.4 0 0.2 1" keyTimes="0;1"/></rect></clipPath>')
body = [f'<text x="{L}" y="40" font-size="20" font-weight="800" fill="{TXT}">Bulba MRR, as the only growth hire</text>',
        f'<text x="{L}" y="60" font-size="13.5" fill="{MUT}">then leading a 4-person growth team</text>']
for v in (0, 100, 200):
    y = B - (v / 260) * (B - Tp)
    body.append(f'<line x1="{L}" x2="{R}" y1="{y:.1f}" y2="{y:.1f}" stroke="#fff" stroke-opacity="0.07"/><text x="{L-12}" y="{y+4:.1f}" text-anchor="end" font-size="12" fill="{MUT}">${v}K</text>')
body.append(f'<path d="{area}" fill="url(#fillg)" clip-path="url(#reveal)"/>')
body.append(f'<path d="{path}" fill="none" stroke="url(#ac)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{plen:.0f}" stroke-dashoffset="{plen:.0f}">'
            f'<animate attributeName="stroke-dashoffset" from="{plen:.0f}" to="0" dur="2.4s" begin="0.3s" fill="freeze" calcMode="spline" keySplines="0.4 0 0.2 1" keyTimes="0;1"/></path>')
for i, (x, y) in enumerate(zip(xs, ys)):
    t = 0.3 + 2.4 * i / (len(xs) - 1)
    body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="0" fill="{BG1}" stroke="{CYA}" stroke-width="3"><animate attributeName="r" values="0;7;5" dur="0.35s" begin="{t:.2f}s" fill="freeze"/></circle>')
body.append(f'<text x="{xs[0]:.1f}" y="{ys[0]-16:.1f}" text-anchor="middle" font-size="15" font-weight="700" fill="{TXT}" opacity="0">$6.3K{win(0.4,99,99,True)}</text>')
bx, by = xs[-1], ys[-1]
body.append(f'<g opacity="0">{win(2.75,99,99,True)}'
            f'<text x="{bx-14:.1f}" y="{by+4:.1f}" text-anchor="end" font-size="22" font-weight="800" fill="{TXT}">$250K</text>'
            f'<g transform="translate({bx-130:.1f},{by+24:.1f})"><rect width="64" height="30" rx="15" fill="{ORA}"/>'
            f'<text x="32" y="21" text-anchor="middle" font-size="16" font-weight="800" fill="#fff">40x</text>'
            f'<animateTransform attributeName="transform" type="translate" additive="sum" values="0 0;0 -3;0 0" dur="1.6s" begin="3s" repeatCount="indefinite"/></g></g>')
body.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="5" fill="none" stroke="{CYA}" stroke-width="2" opacity="0"><animate attributeName="r" values="6;20" dur="1.6s" begin="2.8s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.9;0" dur="1.6s" begin="2.8s" repeatCount="indefinite"/></circle>')
body.append(f'<text x="{L}" y="{B+28}" font-size="12.5" fill="{MUT}">Joined</text><text x="{R}" y="{B+28}" text-anchor="end" font-size="12.5" fill="{MUT}">Left for Runable</text>'
            f'<text x="{(L+R)/2:.0f}" y="{B+28}" text-anchor="middle" font-size="11.5" fill="{MUT}" fill-opacity="0.7">start and end are real, the curve between them is drawn for show</text>')
save("mrr.svg", frame(W, H, "\n".join(body), defs))

# 4. "right now" board --------------------------------------------------------
rows = [
    (GRN, "BUILDING", "GTM agents at Runable"),
    (ORA, "COMING SOON", "something cool. stay tuned"),
    (CYA, "SHIPPING", "open-source growth skills, one a week"),
    (PNK, "OBSESSED WITH", "getting brands cited by ChatGPT and AI Overviews"),
]
W, H = 900, 64 + 46 * len(rows)
body = [f'<text x="28" y="40" font-size="13" font-weight="700" letter-spacing="2.5" fill="{MUT}">RIGHT NOW</text>',
        f'<circle cx="136" cy="35.5" r="4" fill="#FF5F57"><animate attributeName="opacity" values="1;0.2;1" dur="1.4s" repeatCount="indefinite"/></circle>',
        f'<text x="146" y="40" font-size="13" font-weight="700" fill="#FF5F57">LIVE</text>']
for i, (col, tag, txt) in enumerate(rows):
    y = 80 + i * 46
    d = i * 0.35
    body.append(f'<g opacity="0"><animate attributeName="opacity" values="0;1" dur="0.4s" begin="{0.2+d:.2f}s" fill="freeze"/>'
                f'<circle cx="38" cy="{y-5}" r="6" fill="{col}"/>'
                f'<circle cx="38" cy="{y-5}" r="6" fill="none" stroke="{col}" stroke-width="2"><animate attributeName="r" values="6;15" dur="2s" begin="{d}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.8;0" dur="2s" begin="{d}s" repeatCount="indefinite"/></circle>'
                f'<text x="62" y="{y}" font-family="{MONO}" font-size="13.5" font-weight="700" letter-spacing="1" fill="{col}">{tag}</text>'
                f'<text x="230" y="{y}" font-size="17" fill="{TXT}">{esc(txt)}</text></g>')
# blinking cursor after the coming soon row
cs_y = 80 + 46
body.append(f'<rect x="{230 + len(rows[1][2])*7.7+8:.0f}" y="{cs_y-15}" width="9" height="19" rx="1" fill="{ORA}"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1s" repeatCount="indefinite"/></rect>')
save("now.svg", frame(W, H, "\n".join(body)))

# 5. install terminal demo -----------------------------------------------------
W, H = 900, 300
T = 16
body = ['<rect width="900" height="40" fill="#fff" fill-opacity="0.04"/>',
        '<circle cx="24" cy="20" r="6" fill="#FF5F57"/><circle cx="44" cy="20" r="6" fill="#FEBC2E"/><circle cx="64" cy="20" r="6" fill="#28C840"/>',
        f'<text x="450" y="25" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{MUT}">~/your-company</text>']
cw, fs = 10.2, 17
body.append(f'<text x="28" y="80" font-family="{MONO}" font-size="{fs}" fill="{GRN}">$</text>')
body.append(typed(48, 80, "npx skills add pengirlchetna/growth-skills", 0.4, T, T - 0.4, cw, fs, TXT, cps=24, uid="i1"))
outs = [
    (2.6, 112, MUT, "fetching 32 skills, 10 scripts ..."),
    (3.4, 140, GRN, "✓ installed: aeo · seo · google-ads · meta-ads · cro"),
]
for t, y, col, s in outs:
    body.append(f'<text x="28" y="{y}" font-family="{MONO}" font-size="{fs-1}" fill="{col}" opacity="0">{esc(s)}{win(t, T-0.4, T)}</text>')
body.append(f'<text x="28" y="184" font-family="{MONO}" font-size="{fs}" fill="{CYA}" opacity="0">you ›{win(4.4, T-0.4, T)}</text>')
body.append(typed(98, 184, "why did our CPA jump last week?", 4.6, T, T - 0.4, cw, fs, TXT, cps=20, uid="i2"))
res = [
    (7.0, 218, ORA, "read", "CPA +38%: 71% from CVR on mobile, 22% CPM, 7% CTR"),
    (8.0, 250, GRN, "move", "roll back Tuesday's checkout change, keep budgets"),
]
for t, y, col, tag, s in res:
    body.append(f'<g opacity="0">{win(t, T-0.4, T)}<rect x="28" y="{y-17}" width="58" height="24" rx="6" fill="{col}" fill-opacity="0.18"/>'
                f'<text x="57" y="{y}" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="700" fill="{col}">{tag}</text>'
                f'<text x="100" y="{y}" font-family="{MONO}" font-size="{fs-1}" fill="{TXT}">{esc(s)}</text></g>')
body.append(f'<text x="872" y="282" text-anchor="end" font-family="{MONO}" font-size="12" fill="{MUT}" opacity="0">example run · every skill ends with one read and one move{win(8.8, T-0.4, T)}</text>')
save("install.svg", frame(W, H, "\n".join(body)))

# 6. pack cards (each its own clickable image) --------------------------------
packs = [
    ("growth-skills", 32, "every skill in one pack. start here", "🧰", ORA),
    ("aeo-skills", 6, "get cited by ChatGPT, Perplexity, Gemini, Claude", "🤖", PNK),
    ("seo-skills", 6, "keyword plans, briefs, programmatic + tech audit", "🗺️", CYA),
    ("google-ads-skills", 7, "audits, search terms, CPA diagnosis", "🔎", "#C9A227"),
    ("meta-ads-skills", 9, "pixel + CAPI, test grids, fatigue, recon", "🚀", IND),
    ("cro-skills", 6, "angles, page audits, honest A/B maths", "⚖️", GRN),
    ("gtm-engineering-skills", 10, "signals, cold email, DMs, tracking, attribution", "🧲", "#D6B26E"),
]
for i, (name, n, tag, icon, col) in enumerate(packs):
    W, H = 440, 132
    defs = (f'<linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
            f'<stop offset="0.5" stop-color="#fff" stop-opacity="0.10"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>')
    d = i * 0.6
    body = [f'<rect x="0" y="0" width="5" height="{H}" fill="{col}"/>',
            f'<text x="28" y="52" font-size="30">{icon}</text>',
            f'<text x="76" y="50" font-size="22" font-weight="800" fill="{TXT}">{name}</text>',
            f'<text x="28" y="88" font-size="14.5" fill="{MUT}">{esc(tag)}</text>',
            f'<g transform="translate({W-108},24)"><rect width="84" height="28" rx="14" fill="{col}" fill-opacity="0.16" stroke="{col}" stroke-opacity="0.5"/>'
            f'<text x="42" y="19" text-anchor="middle" font-family="{MONO}" font-size="13.5" font-weight="700" fill="{col}">{n} {"skill" if n==1 else "skills"[:6]}</text></g>',
            f'<text x="28" y="116" font-family="{MONO}" font-size="11.5" fill="{col}" fill-opacity="0.85">npx skills add pengirlchetna/{name}</text>',
            f'<text x="{W-28}" y="96" text-anchor="end" font-size="26" font-weight="800" fill="{col}">→<animateTransform attributeName="transform" type="translate" values="0 0;6 0;0 0" dur="1.6s" begin="{d}s" repeatCount="indefinite"/></text>',
            f'<rect x="-200" y="0" width="160" height="{H}" fill="url(#shine)" transform="skewX(-20)"><animate attributeName="x" values="-220;-220;{W+120}" keyTimes="0;0.55;1" dur="4.5s" begin="{d}s" repeatCount="indefinite"/></rect>']
    save(f"pack-{name}.svg", frame(W, H, "\n".join(body), defs, rx=16))

# 7. animated divider ---------------------------------------------------------
defs = (f'<linearGradient id="mv" x1="0" y1="0" x2="1" y2="0" gradientUnits="objectBoundingBox">'
        f'<stop offset="0" stop-color="{IND}" stop-opacity="0"/><stop offset="0.5" stop-color="{CYA}"/><stop offset="1" stop-color="{ORA}" stop-opacity="0"/>'
        f'<animate attributeName="x1" values="-1;1" dur="3.5s" repeatCount="indefinite"/><animate attributeName="x2" values="0;2" dur="3.5s" repeatCount="indefinite"/></linearGradient>')
div = (f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="14" viewBox="0 0 900 14"><defs>{defs}</defs>'
       f'<rect x="0" y="6" width="900" height="2" rx="1" fill="#9C9187" fill-opacity="0.18"/><rect x="0" y="6" width="900" height="2" rx="1" fill="url(#mv)"/></svg>')
save("divider.svg", div)

# 8. footer --------------------------------------------------------------------
W, H = 900, 110
body = [f'<text x="450" y="50" text-anchor="middle" font-size="24" font-weight="800" fill="{TXT}">thanks for scrolling this far</text>',
        f'<text x="450" y="80" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{MUT}">steal a skill, star a repo, or say hi. i reply to every message</text>']
for i in range(26):
    x = 40 + i * 32.8
    body.append(f'<circle cx="{x:.0f}" cy="100" r="2.5" fill="url(#ac)"><animate attributeName="cy" values="100;92;100" dur="1.6s" begin="{i*0.08:.2f}s" repeatCount="indefinite"/></circle>')
save("footer.svg", frame(W, H, "\n".join(body)))

# 9. statue finale (original artwork, assets/footer/statue.jpg) -----------------
import base64, random as _r
W, H = 1280, 725
b64 = base64.b64encode(open(os.path.join(os.path.dirname(OUT), "footer", "statue.jpg"), "rb").read()).decode()
rnd = _r.Random(42)
tw = []
for _ in range(70):  # extra twinkles over the painted sky
    x, y = rnd.uniform(0, W), rnd.uniform(0, 330)
    if 330 < x < 960 and y > 40: continue  # keep off the statue
    d = rnd.uniform(1.8, 4.5); r = rnd.uniform(0.7, 1.6)
    tw.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#FFF3DD" opacity="0"><animate attributeName="opacity" values="0;0.95;0" dur="{d:.1f}s" begin="{rnd.uniform(0,d):.1f}s" repeatCount="indefinite"/></circle>')
drift = "".join(f'<circle cx="{rnd.uniform(0,W):.0f}" cy="{rnd.uniform(0,300):.0f}" r="{rnd.uniform(0.5,1.1):.1f}" fill="#CFE0E8" opacity="{rnd.uniform(0.3,0.7):.2f}"/>' for _ in range(90))
SANS_ = SANS
fin = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{SANS_}">
<style>
.up{{opacity:0;animation:up 1.2s ease-out forwards}} .u2{{animation-delay:.5s}} .u3{{animation-delay:1s}}
@keyframes up{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
</style>
<defs>
<clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath>
<radialGradient id="orb"><stop offset="0" stop-color="#E6F6FF"/><stop offset="0.25" stop-color="#7CC4E8" stop-opacity="0.9"/><stop offset="1" stop-color="#2E6478" stop-opacity="0"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0.7" stop-color="#030202" stop-opacity="0"/><stop offset="1" stop-color="#030202" stop-opacity="0.92"/></linearGradient>
<linearGradient id="tg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E3B98A"/><stop offset="1" stop-color="#7CC4E8"/></linearGradient>
<linearGradient id="shoot2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity="0.95"/></linearGradient>
</defs>
<g clip-path="url(#c)">
<g><image href="data:image/jpeg;base64,{b64}" xlink:href="data:image/jpeg;base64,{b64}" width="{W}" height="{H}" preserveAspectRatio="xMidYMid slice"/>
<animateTransform attributeName="transform" type="scale" values="1;1.035;1" dur="24s" repeatCount="indefinite" additive="sum"/>
<animateTransform attributeName="transform" type="translate" values="0 0;-22 -10;0 0" dur="24s" repeatCount="indefinite" additive="sum"/></g>
<g><g>{drift}</g><g transform="translate({W} 0)">{drift}</g><animateTransform attributeName="transform" type="translate" from="0 0" to="-{W} 0" dur="140s" repeatCount="indefinite"/></g>
{"".join(tw)}
<circle cx="467" cy="190" r="34" fill="url(#orb)"><animate attributeName="r" values="26;40;26" dur="3s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.7;1;0.7" dur="3s" repeatCount="indefinite"/></circle>
<circle cx="467" cy="190" r="3.2" fill="#FFFFFF"/>
<g opacity="0"><line x1="0" y1="0" x2="130" y2="0" stroke="url(#shoot2)" stroke-width="2" stroke-linecap="round" transform="rotate(158)"/>
<animateTransform attributeName="transform" type="translate" values="1180 40;860 170" dur="1.1s" begin="2s;sh.end+6s" id="sh"/>
<animate attributeName="opacity" values="0;1;0" dur="1.1s" begin="2s;sh.end+6s"/></g>
<rect width="{W}" height="{H}" fill="url(#fade)"/>
<text class="up" x="1220" y="78" text-anchor="end" font-size="34" font-weight="800" fill="url(#tg)">you made it to the end ✦</text>
<text class="up u2" x="1220" y="110" text-anchor="end" font-size="17" fill="#EDE4D6">now go build GTM that survives the CFO meeting</text>
<text class="up u3" x="640" y="700" text-anchor="middle" font-family="{MONO}" font-size="14" fill="#CFC5B8" letter-spacing="1">steal a skill · star a repo · say hi, i reply to every message</text>
</g>
</svg>'''
save("finale.svg", fin)
