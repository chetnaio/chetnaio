"""Moving starfield shared by every profile SVG. Same drift speed per layer everywhere,
so the cards on the page read as one night sky."""
import random
SKY1, SKY2 = "#030202", "#0E0A07"
LAYERS = [  # (px per star area, radius range, opacity range, drift px/s, colour)
    (2400, (0.35, 0.75), (0.3, 0.65), 3, "#E8E2D8"),
    (6500, (0.6, 1.05), (0.45, 0.8), 7, "#FFFFFF"),
    (26000, (0.9, 1.5), (0.7, 1.0), 13, "#FFE6C2"),
]

def sky_defs():
    return (f'<linearGradient id="sky" x1="0" y1="0" x2="0.4" y2="1"><stop offset="0" stop-color="{SKY1}"/><stop offset="1" stop-color="{SKY2}"/></linearGradient>'
            '<radialGradient id="neb1" cx="0.18" cy="0.25" r="0.55"><stop offset="0" stop-color="#7A5232" stop-opacity="0.28"/><stop offset="1" stop-color="#7A5232" stop-opacity="0"/></radialGradient>'
            '<radialGradient id="neb2" cx="0.85" cy="0.8" r="0.5"><stop offset="0" stop-color="#5A3A26" stop-opacity="0.22"/><stop offset="1" stop-color="#5A3A26" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="shoot" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity="0.9"/></linearGradient>')

def sky(w, h, seed=7, shooting=True):
    rnd = random.Random(seed)
    out = [f'<rect width="{w}" height="{h}" fill="url(#sky)"/><rect width="{w}" height="{h}" fill="url(#neb1)"/><rect width="{w}" height="{h}" fill="url(#neb2)"/>']
    for li, (area, rr, oo, speed, col) in enumerate(LAYERS):
        n = max(6, int(w * h / area))
        dots = []
        for _ in range(n):
            x, y = rnd.uniform(0, w), rnd.uniform(0, h)
            r, o = rnd.uniform(*rr), rnd.uniform(*oo)
            tw = ""
            if rnd.random() < 0.12:
                d = rnd.uniform(2.2, 5.5)
                tw = f'<animate attributeName="opacity" values="{o:.2f};0.05;{o:.2f}" dur="{d:.1f}s" begin="{rnd.uniform(0, d):.1f}s" repeatCount="indefinite"/>'
            dots.append((x, y, r, o, tw))
        def draw(dx):
            return "".join(f'<circle cx="{x+dx:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{col}" opacity="{o:.2f}">{tw}</circle>' if tw
                           else f'<circle cx="{x+dx:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{col}" opacity="{o:.2f}"/>' for x, y, r, o, tw in dots)
        dur = w / speed
        out.append(f'<g>{draw(0)}{draw(w)}<animateTransform attributeName="transform" type="translate" from="0 0" to="-{w} 0" dur="{dur:.0f}s" repeatCount="indefinite"/></g>')
    if shooting and w >= 500:
        for k in range(2 if w >= 1000 else 1):
            x0, y0 = rnd.uniform(w * 0.3, w * 0.95), rnd.uniform(-20, h * 0.35)
            period = rnd.uniform(9, 15); begin = rnd.uniform(1, period)
            out.append(f'<g opacity="0"><line x1="0" y1="0" x2="90" y2="0" stroke="url(#shoot)" stroke-width="1.6" stroke-linecap="round" transform="rotate(155)"/>'
                       f'<animateTransform attributeName="transform" type="translate" values="{x0:.0f} {y0:.0f};{x0-260:.0f} {y0+120:.0f};{x0-260:.0f} {y0+120:.0f}" keyTimes="0;0.07;1" dur="{period:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"/>'
                       f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;0.02;0.07;1" dur="{period:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"/></g>')
    return "".join(out)
