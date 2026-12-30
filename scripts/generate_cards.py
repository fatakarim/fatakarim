#!/usr/bin/env python3
"""Generate unified animated cyberpunk GitHub profile SVGs from real GitHub GraphQL JSON."""
import datetime
import html
import json
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "assets")
ICON_DIR = os.path.join(ROOT, "scripts", "icons")
os.makedirs(OUT_DIR, exist_ok=True)

def load_icon_inner(filename, fill_color=None, stroke_color=None):
    """Extract inner SVG markup from a 24x24 icon file, preserving gradients/masks."""
    import re
    path = os.path.join(ICON_DIR, filename)
    raw = open(path, "r", encoding="utf-8").read()
    # Remove XML decl / title / outer <svg ...> wrapper
    raw = re.sub(r"<\?xml[^>]*\?>", "", raw)
    raw = re.sub(r"<title>.*?</title>", "", raw, flags=re.S)
    m = re.search(r"<svg[^>]*>(.*)</svg>", raw, flags=re.S)
    inner = m.group(1) if m else ""
    if stroke_color:
        inner = inner.replace("currentColor", stroke_color)
        inner = f'<g fill="none" stroke="{stroke_color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{inner}</g>'
    elif fill_color:
        # Inject fill directly onto simple path icons (keeps multi-color icons intact when None)
        inner = re.sub(r"<path(?![^>]*fill=)", f'<path fill="{fill_color}"', inner)
    return inner.strip()

DATA_PATH = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "gh_stats.json")
with open(DATA_PATH, "r", encoding="utf-8") as fh:
    user = json.load(fh)["data"]["user"]

followers = int(user["followers"]["totalCount"])
repos = user["repositories"]["nodes"]
public_count = int(user["repositories"]["totalCount"])
total_stars = sum(int(r["stargazerCount"]) for r in repos)
cal = user["contributionsCollection"]["contributionCalendar"]
total_contribs = int(cal["totalContributions"])
weeks = cal["weeks"]

# Compute exact real language bytes across public non-fork owner repos
lang_bytes = {}
for r in repos:
    for edge in r["languages"]["edges"]:
        name = edge["node"]["name"]
        lang_bytes[name] = lang_bytes.get(name, 0) + int(edge["size"])
total_bytes = sum(lang_bytes.values()) or 1

def pct_of(*names):
    return sum(lang_bytes.get(n, 0) for n in names) * 100.0 / total_bytes

def fmt_date(iso_str):
    if not iso_str:
        return ""
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    parts = iso_str[:10].split("-")
    return f"{months[int(parts[1]) - 1]} {int(parts[2])}"

def pick_repo(name):
    for r in repos:
        if r["name"] == name:
            return r
    return None

LANG_COLORS = {
    "Python": "#38bdf8",
    "C": "#818cf8",
    "C++": "#f472b6",
    "Assembly": "#f59e0b",
    "Makefile": "#84cc16",
    "JavaScript": "#fbbf24",
    "TypeScript": "#60a5fa",
    "HTML": "#fb923c",
    "CSS": "#c084fc",
    "Shell": "#34d399",
}

def lang_color(name, fallback="#22d3ee", gh_color=None):
    if name in LANG_COLORS:
        return LANG_COLORS[name]
    if gh_color and gh_color.lower() not in ("#555555", "#000000", "#111111"):
        return gh_color
    return fallback

def repo_metrics(repo_name, fallback_lang, fallback_pct):
    r = pick_repo(repo_name)
    if not r:
        return 0, "", fallback_lang, fallback_pct, [(fallback_lang, float(fallback_pct), lang_color(fallback_lang))]
    stars = int(r["stargazerCount"])
    pushed = fmt_date(r.get("pushedAt", ""))
    edges = r["languages"]["edges"]
    tot = sum(int(e["size"]) for e in edges)
    if edges and tot > 0:
        lang = edges[0]["node"]["name"]
        pct = int(round(int(edges[0]["size"]) * 100.0 / tot))
        breakdown = [
            (e["node"]["name"], int(e["size"]) * 100.0 / tot, lang_color(e["node"]["name"], gh_color=e["node"].get("color")))
            for e in edges
        ]
    else:
        lang, pct = fallback_lang, fallback_pct
        breakdown = [(fallback_lang, float(fallback_pct), lang_color(fallback_lang))]
    return stars, pushed, lang, pct, breakdown

updated_utc = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

FONT_SANS = "'DejaVu Sans', 'Segoe UI', system-ui, -apple-system, Roboto, sans-serif"
FONT_MONO = "'DejaVu Sans Mono', 'JetBrains Mono', ui-monospace, Menlo, monospace"
BORDER = "#24304a"
TEXT_MAIN = "#f1f5f9"
TEXT_MUTED = "#94a3b8"
TEXT_DIM = "#64748b"

def short_lang(name):
    return {
        "Python": "Py",
        "JavaScript": "JS",
        "TypeScript": "TS",
        "HTML": "HTML",
        "CSS": "CSS",
        "Assembly": "ASM",
        "Makefile": "Make",
        "Shell": "Sh",
    }.get(name, name[:4])

# ---------------------------------------------------------------------------
# 1. ANIMATED CYBER DIVIDER (1100 x 18)
# ---------------------------------------------------------------------------
divider_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="18" viewBox="0 0 1100 18">
  <defs>
    <linearGradient id="divGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0"/>
      <stop offset="25%" stop-color="#22d3ee" stop-opacity="0.9"/>
      <stop offset="50%" stop-color="#818cf8" stop-opacity="1"/>
      <stop offset="75%" stop-color="#34d399" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#34d399" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="pulseBeam" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#818cf8" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <style><![CDATA[
    .beam { animation: sweep 3.6s ease-in-out infinite; }
    @keyframes sweep { 0% { transform: translateX(-260px); } 100% { transform: translateX(1160px); } }
  ]]></style>
  <line x1="20" y1="9" x2="1080" y2="9" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="60" y1="9" x2="1040" y2="9" stroke="url(#divGrad)" stroke-width="1.8" opacity="0.72"/>
  <rect class="beam" x="0" y="7.5" width="220" height="3" rx="1.5" fill="url(#pulseBeam)"/>
  <circle cx="550" cy="9" r="3" fill="#22d3ee">
    <animate attributeName="opacity" values="0.35;1;0.35" dur="2.2s" repeatCount="indefinite"/>
  </circle>
</svg>
"""
with open(os.path.join(OUT_DIR, "cyber-divider.svg"), "w", encoding="utf-8") as fh:
    fh.write(divider_svg)

# ---------------------------------------------------------------------------
# 2. ANIMATED STATS RIBBON (1100 x 118)
# ---------------------------------------------------------------------------
stats_items = [
    (str(total_stars), "Total Stars", "#818cf8", "#312e81", "★", min(100, max(22, total_stars * 10))),
    (f"{total_contribs:,}", "Contributions", "#22d3ee", "#0c4a6e", "◆", min(100, max(30, total_contribs // 8))),
    (str(public_count), "Public Repos", "#34d399", "#064e3b", "⬡", min(100, max(28, public_count * 10))),
    (str(followers), "Followers", "#c084fc", "#4c1d95", "●", min(100, max(25, followers * 8))),
]

card_w = 257
gap = 16
start_x = 12
tiles_svg = []
for i, (val, label, accent, glow_bg, glyph, bar_pct) in enumerate(stats_items):
    x = start_x + i * (card_w + gap)
    bar_w = int(round(156 * (bar_pct / 100.0)))
    delay = i * 0.16
    laser_delay = i * 0.9
    tiles_svg.append(f"""
  <g class="stat-in" style="animation-delay:{delay:.2f}s" transform="translate({x}, 10)">
    <rect width="{card_w}" height="96" rx="14" fill="url(#tileGrad)" stroke="{BORDER}" stroke-width="1.2"/>
    <rect class="card-laser" style="animation-delay:{laser_delay:.2f}s" width="{card_w}" height="96" rx="14" fill="none" stroke="{accent}" stroke-width="1.8"/>
    <rect x="20" y="0" width="{card_w - 40}" height="2.8" rx="1.4" fill="{accent}" opacity="0.9"/>
    <circle cx="42" cy="48" r="22" fill="{glow_bg}" opacity="0.55"/>
    <circle class="halo" style="animation-delay:{i*0.5:.2f}s" cx="42" cy="48" r="22" fill="none" stroke="{accent}" stroke-width="1.4"/>
    <text x="42" y="55" text-anchor="middle" font-family="{FONT_SANS}" font-size="18" fill="{accent}">{glyph}</text>
    <text x="80" y="46" font-family="{FONT_SANS}" font-size="30" font-weight="800" fill="{TEXT_MAIN}" letter-spacing="-0.5">{html.escape(val)}</text>
    <text x="80" y="66" font-family="{FONT_SANS}" font-size="12.5" font-weight="600" fill="{TEXT_MUTED}">{html.escape(label)}</text>
    <rect x="80" y="76" width="156" height="4" rx="2" fill="#1b2640"/>
    <rect x="80" y="76" width="{bar_w}" height="4" rx="2" fill="{accent}">
      <animate attributeName="width" from="0" to="{bar_w}" dur="1.1s" begin="{delay:.2f}s" fill="freeze"/>
      <animate attributeName="opacity" values="0.7;1;0.7" dur="2.6s" begin="{delay+1.1:.2f}s" repeatCount="indefinite"/>
    </rect>
  </g>""")

stats_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="118" viewBox="0 0 1100 118">
  <defs>
    <linearGradient id="tileGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#141e36"/>
      <stop offset="100%" stop-color="#0b101f"/>
    </linearGradient>
    <linearGradient id="scanR" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0"/>
      <stop offset="50%" stop-color="#22d3ee" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#22d3ee" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="wrapClip"><rect width="1100" height="118" rx="16"/></clipPath>
  </defs>
  <style><![CDATA[
    .stat-in {{ animation: fadeUp 0.65s ease-out both; }}
    .halo {{ animation: haloPulse 2.8s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
    .card-laser {{ stroke-dasharray: 95 620; animation: laserCard 4.6s linear infinite; opacity: 0.85; }}
    .sweep-x {{ animation: sweepX 6s linear infinite; }}
    @keyframes fadeUp {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
    @keyframes haloPulse {{ 0%, 100% {{ opacity: 0.45; transform: scale(1); }} 50% {{ opacity: 0.95; transform: scale(1.1); }} }}
    @keyframes laserCard {{ from {{ stroke-dashoffset: 715; }} to {{ stroke-dashoffset: 0; }} }}
    @keyframes sweepX {{ 0% {{ transform: translateX(-220px); }} 100% {{ transform: translateX(1180px); }} }}
  ]]></style>
  <g clip-path="url(#wrapClip)">
    <rect width="1100" height="118" rx="16" fill="#060a14"/>
    <rect class="sweep-x" x="0" y="0" width="180" height="118" fill="url(#scanR)"/>
    {''.join(tiles_svg)}
  </g>
</svg>
"""
with open(os.path.join(OUT_DIR, "stats-row.svg"), "w", encoding="utf-8") as fh:
    fh.write(stats_svg)

# ---------------------------------------------------------------------------
# 3. ANIMATED BENTO MIDDLE: TECH STACK + REAL HEATMAP (1100 x 222)
# ---------------------------------------------------------------------------
tech_items = [
    ("python.svg", "Python", pct_of("Python"), "#38bdf8", "#0c4a6e"),
    ("c.svg", "C", pct_of("C"), "#818cf8", "#312e81"),
    ("javascript.svg", "JavaScript", pct_of("JavaScript"), "#fbbf24", "#78350f"),
    ("html5.svg", "Web", pct_of("HTML", "CSS"), "#fb923c", "#7c2d12"),
    ("cplusplus.svg", "C++ / ASM", pct_of("C++", "Assembly"), "#34d399", "#064e3b"),
]

tech_tiles_svg = []
tw = 90
tgap = 10.5
tx0 = 28
for i, (icon_file, name, pct_val, accent, glow) in enumerate(tech_items):
    x = tx0 + i * (tw + tgap)
    bar_w = max(8, min(68, int(round(68 * (pct_val / 55.0)))))
    dly = i * 0.14
    icon_inner = load_icon_inner(icon_file, fill_color=accent)
    tech_tiles_svg.append(f"""
  <g transform="translate({x:.1f}, 64)">
    <rect width="{tw}" height="126" rx="11" fill="#121b31" stroke="#26334f" stroke-width="1"/>
    <rect class="tech-edge" style="animation-delay:{i*0.6:.2f}s" width="{tw}" height="126" rx="11" fill="none" stroke="{accent}" stroke-width="1.3"/>
    <rect x="23" y="14" width="44" height="44" rx="11" fill="{glow}" opacity="0.58" stroke="{accent}" stroke-width="1.2" stroke-opacity="0.78"/>
    <svg x="33" y="24" width="24" height="24" viewBox="0 0 24 24">{icon_inner}</svg>
    <text x="45" y="79" text-anchor="middle" font-family="{FONT_SANS}" font-size="11" font-weight="700" fill="{TEXT_MAIN}">{html.escape(name)}</text>
    <text x="45" y="96" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="600" fill="{TEXT_MUTED}">{pct_val:.1f}%</text>
    <rect x="11" y="108" width="68" height="4.5" rx="2.25" fill="#1e293b"/>
    <rect x="11" y="108" width="{bar_w}" height="4.5" rx="2.25" fill="{accent}">
      <animate attributeName="width" from="0" to="{bar_w}" dur="1.2s" begin="{dly:.2f}s" fill="freeze"/>
      <animate attributeName="opacity" values="0.72;1;0.72" dur="2.8s" begin="{dly+1.2:.2f}s" repeatCount="indefinite"/>
    </rect>
  </g>""")

use_weeks = weeks[-52:]
cell = 7.4
cgap = 2.2
gx0 = 571
gy0 = 96

def level_color(count):
    if count <= 0: return "#161f33"
    if count <= 2: return "#0e4429"
    if count <= 5: return "#006d32"
    if count <= 10: return "#26a641"
    return "#39d353"

cells_svg = []
for wi, w in enumerate(use_weeks):
    for di, d in enumerate(w["contributionDays"]):
        cnt = int(d["contributionCount"])
        col = level_color(cnt)
        cx = gx0 + wi * (cell + cgap)
        cy = gy0 + di * (cell + cgap)
        if cnt > 0:
            delay = ((wi + di) % 18) * 0.14
            cells_svg.append(
                f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{cell}" height="{cell}" rx="2" fill="{col}">'
                f'<animate attributeName="opacity" values="0.65;1;0.65" dur="2.4s" begin="{delay:.2f}s" repeatCount="indefinite"/>'
                f'</rect>'
            )
        else:
            cells_svg.append(f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{cell}" height="{cell}" rx="2" fill="{col}"/>')

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
month_labels = []
last_m = None
for wi, w in enumerate(use_weeks):
    if not w["contributionDays"]:
        continue
    m = int(w["contributionDays"][0]["date"].split("-")[1])
    if m != last_m and wi < len(use_weeks) - 2:
        mx = gx0 + wi * (cell + cgap)
        month_labels.append(f'<text x="{mx:.1f}" y="86" font-family="{FONT_SANS}" font-size="9.5" fill="{TEXT_DIM}">{MONTHS[m - 1]}</text>')
        last_m = m

legend_cols = ["#161f33", "#0e4429", "#006d32", "#26a641", "#39d353"]
legend_svg = [f'<text x="975" y="186" font-family="{FONT_SANS}" font-size="9.5" fill="{TEXT_DIM}">Less</text>']
for i, lc in enumerate(legend_cols):
    legend_svg.append(f'<rect x="{1001 + i * 10}" y="178" width="7.5" height="7.5" rx="2" fill="{lc}"/>')
legend_svg.append(f'<text x="1053" y="186" font-family="{FONT_SANS}" font-size="9.5" fill="{TEXT_DIM}">More</text>')

bento_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="222" viewBox="0 0 1100 222">
  <defs>
    <linearGradient id="panelGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#11192e"/>
      <stop offset="100%" stop-color="#0b1020"/>
    </linearGradient>
    <linearGradient id="heatWave" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0"/>
      <stop offset="50%" stop-color="#34d399" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#22d3ee" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="heatClip"><rect x="568" y="92" width="504" height="74" rx="4"/></clipPath>
  </defs>
  <style><![CDATA[
    .tech-edge {{ stroke-dasharray: 55 370; animation: techLaser 4.8s linear infinite; opacity: 0.72; }}
    .wave-bar {{ animation: heatSweep 5.2s linear infinite; }}
    .radar-sync {{ animation: radarSync 2.2s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
    @keyframes techLaser {{ from {{ stroke-dashoffset: 425; }} to {{ stroke-dashoffset: 0; }} }}
    @keyframes heatSweep {{ 0% {{ transform: translateX(-120px); }} 100% {{ transform: translateX(560px); }} }}
    @keyframes radarSync {{ 0% {{ transform: scale(1); opacity: 0.9; }} 100% {{ transform: scale(2.8); opacity: 0; }} }}
  ]]></style>
  <rect width="1100" height="222" rx="16" fill="#060a14"/>

  <rect x="12" y="12" width="524" height="198" rx="14" fill="url(#panelGrad)" stroke="{BORDER}" stroke-width="1.2"/>
  <rect x="28" y="30" width="4" height="16" rx="2" fill="#22d3ee"/>
  <text x="40" y="43" font-family="{FONT_SANS}" font-size="13.5" font-weight="800" fill="{TEXT_MAIN}" letter-spacing="0.9">TECH STACK</text>
  <text x="520" y="43" text-anchor="end" font-family="{FONT_MONO}" font-size="10.2" fill="{TEXT_DIM}">real bytes · public repos</text>
  {''.join(tech_tiles_svg)}

  <rect x="552" y="12" width="536" height="198" rx="14" fill="url(#panelGrad)" stroke="{BORDER}" stroke-width="1.2"/>
  <rect x="570" y="30" width="4" height="16" rx="2" fill="#34d399"/>
  <text x="582" y="43" font-family="{FONT_SANS}" font-size="13.5" font-weight="800" fill="{TEXT_MAIN}" letter-spacing="0.9">CONTRIBUTION ACTIVITY</text>
  <text x="570" y="62" font-family="{FONT_SANS}" font-size="11.5" fill="{TEXT_MUTED}">{total_contribs:,} contributions in the last year</text>
  <text x="570" y="186" font-family="{FONT_MONO}" font-size="9" fill="{TEXT_DIM}">synced: {html.escape(updated_utc)}</text>

  <g transform="translate(998, 30)">
    <circle cx="8" cy="8" r="3.6" fill="#34d399"/>
    <circle class="radar-sync" cx="8" cy="8" r="3.6" fill="none" stroke="#34d399" stroke-width="1.2"/>
    <text x="18" y="12" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="#34d399">AUTO-SYNC</text>
  </g>
  {''.join(month_labels)}
  {''.join(cells_svg)}
  <g clip-path="url(#heatClip)"><rect class="wave-bar" x="568" y="92" width="90" height="74" fill="url(#heatWave)"/></g>
  {''.join(legend_svg)}
</svg>
"""
with open(os.path.join(OUT_DIR, "bento-middle.svg"), "w", encoding="utf-8") as fh:
    fh.write(bento_svg)

# ---------------------------------------------------------------------------
# 4. REPOSITORY SECTION HEADER (1100 x 54)
# ---------------------------------------------------------------------------
repo_header_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="54" viewBox="0 0 1100 54">
  <defs>
    <linearGradient id="hGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#22d3ee"/>
      <stop offset="50%" stop-color="#818cf8"/>
      <stop offset="100%" stop-color="#34d399"/>
    </linearGradient>
    <linearGradient id="hBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#11192e"/>
      <stop offset="100%" stop-color="#0b1020"/>
    </linearGradient>
  </defs>
  <style><![CDATA[
    .h-radar {{ animation: hr 2.4s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
    .h-beam {{ animation: hb 4.2s linear infinite; }}
    @keyframes hr {{ 0% {{ transform: scale(1); opacity: 0.9; }} 100% {{ transform: scale(2.8); opacity: 0; }} }}
    @keyframes hb {{ 0% {{ transform: translateX(-200px); }} 100% {{ transform: translateX(1180px); }} }}
  ]]></style>
  <clipPath id="hc"><rect x="12" y="6" width="1076" height="42" rx="12"/></clipPath>
  <g clip-path="url(#hc)">
    <rect x="12" y="6" width="1076" height="42" rx="12" fill="url(#hBg)" stroke="{BORDER}" stroke-width="1.2"/>
    <rect class="h-beam" x="0" y="6" width="160" height="42" fill="url(#hGrad)" opacity="0.09"/>
  </g>
  <rect x="12" y="6" width="1076" height="42" rx="12" fill="none" stroke="{BORDER}" stroke-width="1.2"/>
  <rect x="28" y="19" width="4" height="16" rx="2" fill="url(#hGrad)"/>
  <text x="42" y="32" font-family="{FONT_SANS}" font-size="13.5" font-weight="800" fill="{TEXT_MAIN}" letter-spacing="0.9">PUBLIC REPOSITORIES</text>
  <text x="234" y="32" font-family="{FONT_MONO}" font-size="10.5" fill="#64748b">·  5 active projects  ·  click any card</text>
  <g transform="translate(990, 19)">
    <circle cx="8" cy="8" r="3.6" fill="#22d3ee"/>
    <circle class="h-radar" cx="8" cy="8" r="3.6" fill="none" stroke="#22d3ee" stroke-width="1.2"/>
    <text x="19" y="12" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="#22d3ee">REAL DATA</text>
  </g>
</svg>
"""
with open(os.path.join(OUT_DIR, "repos-header.svg"), "w", encoding="utf-8") as fh:
    fh.write(repo_header_svg)

# ---------------------------------------------------------------------------
# 5. INDIVIDUAL CLICKABLE ANIMATED NEON REPO CARDS (ALL 5 PUBLIC REPOS!)
# ---------------------------------------------------------------------------
def build_repo_card(filename, width, height, name, tag, desc1, desc2, meta, pct, lang_label, breakdown, accent, track, delay=0.0):
    r_ring = 30
    circ = 2 * math.pi * r_ring
    tag_w = len(tag) * 7.2 + 18
    perim = 2 * (width - 2) + 2 * (height - 2)

    # Multi-segment animated donut ring (shows ALL languages proportionally!)
    ring_segs = []
    offset = 0.0
    for idx, (lname, lpct, lcol) in enumerate(breakdown):
        seg_len = circ * (lpct / 100.0)
        if seg_len < 0.8:
            continue
        vis_len = max(1.6, seg_len - (1.8 if len(breakdown) > 1 and seg_len > 3.5 else 0.0))
        seg_delay = delay + idx * 0.12
        ring_segs.append(
            f'<circle r="{r_ring}" fill="none" stroke="{lcol}" stroke-width="6.8" stroke-linecap="butt" '
            f'stroke-dasharray="{vis_len:.2f} {circ:.2f}" stroke-dashoffset="{-offset:.2f}" transform="rotate(-90)">'
            f'<animate attributeName="stroke-dasharray" from="0 {circ:.2f}" to="{vis_len:.2f} {circ:.2f}" dur="1.15s" begin="{seg_delay:.2f}s" fill="freeze"/>'
            f'</circle>'
        )
        offset += seg_len

    # Proportional stacked horizontal language bar (real bytes from GitHub API)
    bar_x = 20
    bar_y = 120
    bar_w = width - 40
    bar_h = 5.5
    bar_segs = []
    bx = 0.0
    for idx, (lname, lpct, lcol) in enumerate(breakdown):
        sw = bar_w * (lpct / 100.0)
        if idx == len(breakdown) - 1:
            sw = max(0.0, bar_w - bx)
        else:
            sw = max(2.2 if lpct > 0 else 0.0, sw)
        if sw <= 0:
            continue
        bar_segs.append(
            f'<rect x="{bar_x + bx:.2f}" y="{bar_y}" width="{sw:.2f}" height="{bar_h}" fill="{lcol}">'
            f'<animate attributeName="width" from="0" to="{sw:.2f}" dur="1.1s" begin="{delay + idx*0.1:.2f}s" fill="freeze"/>'
            f'</rect>'
        )
        bx += sw

    # Compact real language percentage legend (auto-fits card width with zero overflow)
    leg_y = 139
    leg_x = 20.0
    leg_svg = []
    max_x = width - 18
    for idx, (lname, lpct, lcol) in enumerate(breakdown):
        # Format cleanly: e.g. "52.8%" or "100%" or "0.1%"
        pct_txt = "100%" if lpct >= 99.95 else (f"{lpct:.1f}%" if lpct >= 0.1 else "<0.1%")
        txt = f"{short_lang(lname)} {pct_txt}"
        est_w = 10 + len(txt) * 5.6 + 9
        if idx > 0 and leg_x + est_w > max_x:
            # Show "+N" indicator if narrow card cannot fit the tiniest tail item
            rem = len(breakdown) - idx
            leg_svg.append(f'<text x="{leg_x:.1f}" y="{leg_y}" font-family="{FONT_MONO}" font-size="8.8" fill="{TEXT_DIM}">+{rem}</text>')
            break
        leg_svg.append(f'<circle cx="{leg_x + 3.2:.1f}" cy="{leg_y - 3.1}" r="2.8" fill="{lcol}"/>')
        leg_svg.append(
            f'<text x="{leg_x + 9.2:.1f}" y="{leg_y}" font-family="{FONT_MONO}" font-size="8.9" font-weight="600" fill="{TEXT_MUTED}">'
            f'<tspan fill="{TEXT_MAIN}">{html.escape(short_lang(lname))}</tspan> {pct_txt}</text>'
        )
        leg_x += est_w

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <defs>
    <linearGradient id="cBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#131e38"/>
      <stop offset="100%" stop-color="#0a1020"/>
    </linearGradient>
    <linearGradient id="sheen" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{accent}" stop-opacity="0.11"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="rc"><rect x="1" y="1" width="{width-2}" height="{height-2}" rx="14"/></clipPath>
    <clipPath id="lbarClip"><rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="2.75"/></clipPath>
  </defs>
  <style><![CDATA[
    .edge-run {{
      stroke-dasharray: 120 {perim - 120};
      animation: runEdge 5.4s linear {delay:.2f}s infinite;
    }}
    .sheen-move {{
      animation: sheenMove 6.4s ease-in-out {delay:.2f}s infinite;
    }}
    @keyframes runEdge {{ from {{ stroke-dashoffset: {perim}; }} to {{ stroke-dashoffset: 0; }} }}
    @keyframes sheenMove {{
      0%, 100% {{ transform: translateX(-140px); }}
      50% {{ transform: translateX({width + 60}px); }}
    }}
  ]]></style>
  <g clip-path="url(#rc)">
    <rect x="1" y="1" width="{width-2}" height="{height-2}" rx="14" fill="url(#cBg)"/>
    <rect class="sheen-move" x="0" y="0" width="120" height="{height}" fill="url(#sheen)"/>
  </g>
  <rect x="1" y="1" width="{width-2}" height="{height-2}" rx="14" fill="none" stroke="#26334f" stroke-width="1.3"/>
  <rect class="edge-run" x="1" y="1" width="{width-2}" height="{height-2}" rx="14" fill="none" stroke="{accent}" stroke-width="2.2" stroke-linecap="round"/>

  <!-- Angled HUD Corners -->
  <path d="M 10 24 L 10 12 Q 10 10 12 10 L 24 10" fill="none" stroke="{accent}" stroke-width="1.6" stroke-opacity="0.85"/>
  <path d="M {width-24} {height-10} L {width-12} {height-10} Q {width-10} {height-10} {width-10} {height-12} L {width-10} {height-24}" fill="none" stroke="{accent}" stroke-width="1.6" stroke-opacity="0.85"/>

  <!-- Pulsing Left Strip -->
  <rect x="1" y="26" width="3.2" height="{height-52}" rx="1.6" fill="{accent}">
    <animate attributeName="opacity" values="0.45;1;0.45" dur="2.5s" begin="{delay:.2f}s" repeatCount="indefinite"/>
  </rect>

  <!-- Content -->
  <text x="20" y="36" font-family="{FONT_SANS}" font-size="16" font-weight="800" fill="{TEXT_MAIN}">{html.escape(name)}</text>
  <rect x="20" y="45" width="{tag_w:.1f}" height="18" rx="9" fill="{track}" stroke="{accent}" stroke-width="1" stroke-opacity="0.78"/>
  <text x="{20 + tag_w/2:.1f}" y="57.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="{accent}">{html.escape(tag)}</text>

  <text x="20" y="86" font-family="{FONT_SANS}" font-size="11.8" fill="{TEXT_MUTED}">{html.escape(desc1)}</text>
  <text x="20" y="103" font-family="{FONT_SANS}" font-size="10.6" fill="{TEXT_DIM}">{html.escape(desc2)}</text>

  <!-- Real Stacked Language Bar + Percentage Legend -->
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="2.75" fill="#1a243d"/>
  <g clip-path="url(#lbarClip)">
    {''.join(bar_segs)}
  </g>
  {''.join(leg_svg)}

  <circle cx="24" cy="{height-19}" r="3.1" fill="{accent}">
    <animate attributeName="opacity" values="0.4;1;0.4" dur="1.9s" begin="{delay:.2f}s" repeatCount="indefinite"/>
  </circle>
  <text x="34" y="{height-15}" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{accent}">{html.escape(meta)}</text>
  <text x="{width - 20}" y="{height-15}" text-anchor="end" font-family="{FONT_MONO}" font-size="9.8" fill="#64748b">OPEN ↗</text>

  <!-- Animated Multi-Segment Orbital Donut Ring -->
  <g transform="translate({width - 54}, 60)">
    <circle r="{r_ring}" fill="none" stroke="{track}" stroke-width="6.8"/>
    {''.join(ring_segs)}
    <circle r="{r_ring + 7.5}" fill="none" stroke="{accent}" stroke-width="1" stroke-dasharray="6 10" opacity="0.5">
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="16s" repeatCount="indefinite"/>
    </circle>
    <text y="3" text-anchor="middle" font-family="{FONT_MONO}" font-size="12.5" font-weight="800" fill="{TEXT_MAIN}">{pct}%</text>
    <text y="16" text-anchor="middle" font-family="{FONT_SANS}" font-size="9" font-weight="700" fill="{TEXT_DIM}">{html.escape(lang_label)}</text>
  </g>
</svg>
"""
    with open(os.path.join(OUT_DIR, filename), "w", encoding="utf-8") as fh:
        fh.write(svg)

# Row 1: 3 cards (354 x 176 each)
r1 = [
    ("repo-vroot.svg", "vroot", "v4.4.0", "Rootless ARM64 OCI container engine", "Zero-SIGSYS · Mini-CRIU v7 · Vulkan ICD", "MPL-2.0", "#22d3ee", "#13293f", "Python", 53, 0.0),
    ("repo-toolkit.svg", "fata-termux-toolkit", "v3.0", "Zero-dep AppSec audit & recon CLI", "Headers · CORS · Passive OSINT · Action", "MIT", "#34d399", "#102826", "Python", 100, 0.6),
    ("repo-mcp.svg", "android-browser-mcp", "MCP", "Sandboxed ADB & Chromium bridge", "JSON-RPC 2.0 · 44 tools · execFile", "MIT", "#a78bfa", "#211b3b", "JavaScript", 94, 1.2),
]
for fn, rname, tag, d1, d2, lic, acc, trk, fl, fp, dly in r1:
    st, dt, lg, pc, brk = repo_metrics(rname, fl, fp)
    build_repo_card(fn, 354, 176, rname, tag, d1, d2, f"★ {st} · {lic} · {dt or 'Active'}", pc, short_lang(lg), brk, acc, trk, dly)

# Row 2: 2 wider cards (539 x 176 each) — all remaining public repos!
r2 = [
    ("repo-jarvis.svg", "jarvis-whatsapp-ai", "AI BOT", "WhatsApp 1:1 triage assistant (Gemini 2.5 Flash)", "Baileys multi-device · 0 LLM calls on groups · .env isolated", "MIT", "#f472b6", "#31162c", "JavaScript", 100, 0.9),
    ("repo-portfolio.svg", "fatakarim.github.io", "WEB", "Engineering portfolio, RCA writeups & DNS analyzer", "Client-side Cloudflare DoH (SPF / DMARC / CAA) · RFC 9116", "LIVE", "#fb923c", "#301d12", "HTML", 66, 1.5),
]
for fn, rname, tag, d1, d2, lic, acc, trk, fl, fp, dly in r2:
    st, dt, lg, pc, brk = repo_metrics(rname, fl, fp)
    build_repo_card(fn, 539, 176, rname, tag, d1, d2, f"★ {st} · {lic} · {dt or 'Active'}", pc, short_lang(lg), brk, acc, trk, dly)

# ---------------------------------------------------------------------------
# 6. UNIFIED ANIMATED CONNECT HUB (Header + 5 Seamless Neon Tiles + Footer)
# ---------------------------------------------------------------------------
connect_header_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="82" viewBox="0 0 1100 82">
  <defs>
    <linearGradient id="chBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#111932"/>
      <stop offset="50%" stop-color="#0b1224"/>
      <stop offset="100%" stop-color="#0d1b2a"/>
    </linearGradient>
    <linearGradient id="chGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#22d3ee">
        <animate attributeName="stop-color" values="#22d3ee;#818cf8;#34d399;#22d3ee" dur="6s" repeatCount="indefinite"/>
      </stop>
      <stop offset="50%" stop-color="#818cf8">
        <animate attributeName="stop-color" values="#818cf8;#34d399;#22d3ee;#818cf8" dur="6s" repeatCount="indefinite"/>
      </stop>
      <stop offset="100%" stop-color="#34d399">
        <animate attributeName="stop-color" values="#34d399;#22d3ee;#818cf8;#34d399" dur="6s" repeatCount="indefinite"/>
      </stop>
    </linearGradient>
  </defs>
  <style><![CDATA[
    .cw1 {{ animation: eqw 1.5s ease-in-out 0.0s infinite; transform-box: fill-box; transform-origin: center; }}
    .cw2 {{ animation: eqw 1.5s ease-in-out 0.25s infinite; transform-box: fill-box; transform-origin: center; }}
    .cw3 {{ animation: eqw 1.5s ease-in-out 0.5s infinite; transform-box: fill-box; transform-origin: center; }}
    .cw4 {{ animation: eqw 1.5s ease-in-out 0.75s infinite; transform-box: fill-box; transform-origin: center; }}
    .c-rad {{ animation: crad 2.3s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
    @keyframes eqw {{ 0%, 100% {{ transform: scaleY(0.35); }} 50% {{ transform: scaleY(1); }} }}
    @keyframes crad {{ 0% {{ transform: scale(1); opacity: 0.9; }} 100% {{ transform: scale(2.8); opacity: 0; }} }}
  ]]></style>
  <path d="M 12 82 L 12 22 Q 12 8 26 8 L 1074 8 Q 1088 8 1088 22 L 1088 82 Z" fill="url(#chBg)" stroke="{BORDER}" stroke-width="1.2"/>
  <rect x="40" y="8" width="1020" height="2.8" rx="1.4" fill="url(#chGrad)"/>
  <circle cx="44" cy="40" r="4" fill="#34d399"/>
  <circle class="c-rad" cx="44" cy="40" r="4" fill="none" stroke="#34d399" stroke-width="1.3"/>
  <text x="60" y="45" font-family="{FONT_SANS}" font-size="16" font-weight="800" fill="url(#chGrad)" letter-spacing="1.2">ESTABLISH LINK  //  TERHUBUNG</text>
  <text x="60" y="65" font-family="{FONT_SANS}" font-size="12" fill="{TEXT_MUTED}">Terbuka untuk diskusi systems engineering, keamanan aplikasi, &amp; kolaborasi open-source.</text>
  <g transform="translate(1018, 28)">
    <rect class="cw1" x="0" y="0" width="4" height="28" rx="2" fill="#22d3ee"/>
    <rect class="cw2" x="10" y="0" width="4" height="28" rx="2" fill="#818cf8"/>
    <rect class="cw3" x="20" y="0" width="4" height="28" rx="2" fill="#34d399"/>
    <rect class="cw4" x="30" y="0" width="4" height="28" rx="2" fill="#a78bfa"/>
  </g>
</svg>
"""
with open(os.path.join(OUT_DIR, "connect-header.svg"), "w", encoding="utf-8") as fh:
    fh.write(connect_header_svg)

def build_link_tile(filename, icon_file, mode, title, sub, accent, bg_glow, delay):
    w, h = 212, 74
    perim = 2 * (w - 2) + 2 * (h - 2)
    if mode == "stroke":
        icon_inner = load_icon_inner(icon_file, stroke_color=accent)
    else:
        icon_inner = load_icon_inner(icon_file, fill_color=accent)
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="lb" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#131f3a"/>
      <stop offset="100%" stop-color="#0b1122"/>
    </linearGradient>
  </defs>
  <style><![CDATA[
    .trun {{ stroke-dasharray: 70 {perim - 70}; animation: trun 4.4s linear {delay:.2f}s infinite; }}
    @keyframes trun {{ from {{ stroke-dashoffset: {perim}; }} to {{ stroke-dashoffset: 0; }} }}
  ]]></style>
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12" fill="url(#lb)" stroke="#26334f" stroke-width="1.2"/>
  <rect class="trun" x="1" y="1" width="{w-2}" height="{h-2}" rx="12" fill="none" stroke="{accent}" stroke-width="2" stroke-linecap="round"/>
  <circle cx="34" cy="37" r="19" fill="{bg_glow}" opacity="0.68" stroke="{accent}" stroke-width="1.2" stroke-opacity="0.8"/>
  <svg x="23" y="26" width="22" height="22" viewBox="0 0 24 24">{icon_inner}</svg>
  <text x="64" y="34" font-family="{FONT_SANS}" font-size="13.5" font-weight="800" fill="{TEXT_MAIN}">{html.escape(title)}</text>
  <text x="64" y="51" font-family="{FONT_MONO}" font-size="9.5" fill="{accent}">{html.escape(sub)}</text>
  <text x="{w-14}" y="22" text-anchor="end" font-family="{FONT_MONO}" font-size="11" fill="{TEXT_DIM}">↗</text>
</svg>
"""
    with open(os.path.join(OUT_DIR, filename), "w", encoding="utf-8") as fh:
        fh.write(svg)

link_tiles = [
    ("link-portfolio.svg", "globe.svg", "stroke", "Portfolio", "fatakarim.github.io", "#818cf8", "#231e4d", 0.0),
    ("link-resume.svg", "file-text.svg", "stroke", "Resume", "Direct ATS PDF", "#34d399", "#0a332a", 0.5),
    ("link-linkedin.svg", "linkedin.svg", "fill", "LinkedIn", "Fata Karim", "#22d3ee", "#0b3048", 1.0),
    ("link-hackerone.svg", "hackerone.svg", "fill", "HackerOne", "@zeonmaltius", "#c084fc", "#2e164a", 1.5),
    ("link-email.svg", "gmail.svg", "fill", "Email", "Say Hello", "#fb7185", "#3b1322", 2.0),
]
for args in link_tiles:
    build_link_tile(*args)

connect_footer_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="52" viewBox="0 0 1100 52">
  <defs>
    <linearGradient id="cfBg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0b1224"/>
      <stop offset="50%" stop-color="#0f1830"/>
      <stop offset="100%" stop-color="#0b1224"/>
    </linearGradient>
    <linearGradient id="cfWave" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0"/>
      <stop offset="25%" stop-color="#22d3ee" stop-opacity="0.85"/>
      <stop offset="50%" stop-color="#818cf8" stop-opacity="1"/>
      <stop offset="75%" stop-color="#34d399" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="#34d399" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <style><![CDATA[
    .fbeam {{ animation: fb 4.2s ease-in-out infinite; }}
    @keyframes fb {{ 0% {{ transform: translateX(-240px); }} 100% {{ transform: translateX(1160px); }} }}
  ]]></style>
  <clipPath id="cfc"><path d="M 12 0 L 1088 0 L 1088 36 Q 1088 50 1074 50 L 26 50 Q 12 50 12 36 Z"/></clipPath>
  <g clip-path="url(#cfc)">
    <path d="M 12 0 L 1088 0 L 1088 36 Q 1088 50 1074 50 L 26 50 Q 12 50 12 36 Z" fill="url(#cfBg)" stroke="{BORDER}" stroke-width="1.2"/>
    <rect class="fbeam" x="0" y="45" width="220" height="5" fill="url(#cfWave)"/>
  </g>
  <path d="M 12 0 L 1088 0 L 1088 36 Q 1088 50 1074 50 L 26 50 Q 12 50 12 36 Z" fill="none" stroke="{BORDER}" stroke-width="1.2"/>
  <rect x="40" y="47" width="1020" height="2.4" rx="1.2" fill="url(#cfWave)" opacity="0.85"/>
  <text x="550" y="30" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" fill="{TEXT_DIM}">PURBALINGGA, ID  ·  UNSOED  ·  <tspan fill="#22d3ee">github.com/fatakarim</tspan>  ·  AUTO-SYNCED {html.escape(updated_utc)}</text>
</svg>
"""
with open(os.path.join(OUT_DIR, "connect-footer.svg"), "w", encoding="utf-8") as fh:
    fh.write(connect_footer_svg)

# ---------------------------------------------------------------------------
# 7. FOCUS RADAR HUD (100% DATA-DRIVEN) + REAL RECENT ACTIVITY TERMINAL
# ---------------------------------------------------------------------------
def compute_focus_scores():
    """Derive 6 normalized scores (0.45..0.96) directly from real public GitHub data."""
    code_repos = [r for r in repos if r.get("name") != "fatakarim"]
    n_repos = max(1, len(code_repos))
    now_dt = datetime.datetime.now(datetime.timezone.utc)

    # Combine repo names, descriptions, and latest commit headlines
    corpus = []
    recent_active = 0
    for r in code_repos:
        nodes = (((r.get("defaultBranchRef") or {}).get("target") or {}).get("history") or {}).get("nodes") or []
        headline = nodes[0].get("messageHeadline", "") if nodes else ""
        committed = nodes[0].get("committedDate", "") if nodes else r.get("pushedAt", "")
        if committed:
            try:
                dt = datetime.datetime.fromisoformat(committed.replace("Z", "+00:00"))
                if (now_dt - dt).days <= 60:
                    recent_active += 1
            except ValueError:
                pass
        corpus.append(f"{r.get('name','')} {r.get('description') or ''} {headline}".lower())

    def hit_ratio(keywords):
        hits = sum(1 for text in corpus if any(k in text for k in keywords))
        return hits / n_repos

    def clamp_score(raw):
        return round(max(0.45, min(0.96, raw)), 2)

    sys_lang = pct_of("C", "C++", "Assembly", "Shell") / 100.0
    app_lang = pct_of("Python", "JavaScript", "HTML", "CSS") / 100.0
    contrib_norm = min(1.0, total_contribs / 600.0)
    active_norm = recent_active / n_repos

    systems = clamp_score(0.45 + 0.34 * min(1.0, sys_lang / 0.45) + 0.17 * hit_ratio(["linux", "arm64", "container", "oci", "kernel", "vulkan", "seccomp"]))
    appsec = clamp_score(0.45 + 0.33 * hit_ratio(["security", "appsec", "owasp", "audit", "cors", "cookie", "recon", "sandbox", "dns", "header"]) + 0.18 * contrib_norm)
    ai_sec = clamp_score(0.42 + 0.34 * hit_ratio(["ai", "gemini", "llm", "mcp", "sandbox", "guardrail", "filter", "agent"]) + 0.16 * app_lang)
    backend = clamp_score(0.45 + 0.25 * min(1.0, app_lang / 0.55) + 0.26 * hit_ratio(["api", "server", "daemon", "node", "python", "json-rpc", "portfolio", "bridge"]))
    automation = clamp_score(0.45 + 0.34 * hit_ratio(["cli", "mcp", "adb", "cdp", "browser", "whatsapp", "bot", "action", "automation", "triage"]) + 0.17 * active_norm)
    tooling = clamp_score(0.45 + 0.22 * min(1.0, len(code_repos) / 5.0) + 0.17 * contrib_norm + 0.12 * active_norm)

    return [
        ("Systems", systems, "#22d3ee"),
        ("AppSec", appsec, "#34d399"),
        ("AI Sec", ai_sec, "#a78bfa"),
        ("Backend", backend, "#818cf8"),
        ("Automation", automation, "#22d3ee"),
        ("Tooling", tooling, "#34d399"),
    ]

rcx, rcy, rmax = 202, 140, 74
axes = compute_focus_scores()
print("Data-driven radar scores:", [(a[0], int(round(a[1] * 100))) for a in axes])

def hex_pt(angle_deg, radius):
    rad = math.radians(angle_deg - 90)
    return rcx + radius * math.cos(rad), rcy + radius * math.sin(rad)

rings_svg = []
for frac in (0.33, 0.66, 1.0):
    pts = " ".join(f"{hex_pt(i * 60, rmax * frac)[0]:.1f},{hex_pt(i * 60, rmax * frac)[1]:.1f}" for i in range(6))
    rings_svg.append(f'<polygon points="{pts}" fill="none" stroke="#23314f" stroke-width="1"/>')

spokes_svg = []
labels_svg = []
poly_pts = []
dots_svg = []
for i, (lbl, val, col) in enumerate(axes):
    ang = i * 60
    ox, oy = hex_pt(ang, rmax)
    spokes_svg.append(f'<line x1="{rcx}" y1="{rcy}" x2="{ox:.1f}" y2="{oy:.1f}" stroke="#23314f" stroke-width="1"/>')
    vx, vy = hex_pt(ang, rmax * val)
    poly_pts.append(f"{vx:.1f},{vy:.1f}")
    dots_svg.append(
        f'<circle cx="{vx:.1f}" cy="{vy:.1f}" r="4" fill="{col}"/>'
        f'<circle class="v-pulse" style="animation-delay:{i*0.35:.2f}s" cx="{vx:.1f}" cy="{vy:.1f}" r="4" fill="none" stroke="{col}" stroke-width="1.3"/>'
    )
    lx, ly = hex_pt(ang, rmax + 20)
    anchor = "middle"
    if ang in (60, 120):
        anchor = "start"
        lx -= 4
    elif ang in (240, 300):
        anchor = "end"
        lx += 4
    if ang == 0:
        ly -= 1
    elif ang == 180:
        ly += 4
    labels_svg.append(
        f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anchor}" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="{col}">'
        f'{html.escape(lbl)} <tspan fill="#94a3b8" font-size="9">{int(round(val*100))}%</tspan></text>'
    )

# Rotating radar sweep wedge path (45 deg slice)
sx1, sy1 = hex_pt(0, rmax)
sx2, sy2 = hex_pt(42, rmax)
sweep_path = f"M {rcx} {rcy} L {sx1:.1f} {sy1:.1f} A {rmax} {rmax} 0 0 1 {sx2:.1f} {sy2:.1f} Z"

# Real latest commit per distinct public non-fork repo (skip profile repo itself)
repo_colors = {
    "vroot": "#22d3ee",
    "fata-termux-toolkit": "#34d399",
    "android-browser-mcp": "#a78bfa",
    "jarvis-whatsapp-ai": "#f472b6",
    "fatakarim.github.io": "#fb923c",
}
commit_rows = []
for r in repos:
    rn = r.get("name", "")
    if rn == "fatakarim":
        continue
    nodes = (((r.get("defaultBranchRef") or {}).get("target") or {}).get("history") or {}).get("nodes") or []
    if nodes:
        n = nodes[0]
        commit_rows.append((n.get("committedDate", ""), rn, n.get("abbreviatedOid", "")[:7], n.get("messageHeadline", "")))
commit_rows.sort(reverse=True)
commit_rows = commit_rows[:4]

def trunc(s, n):
    s = " ".join(str(s).split())
    return s if len(s) <= n else s[: n - 1] + "…"

act_rows_svg = []
for i, (dt_iso, rname, oid, msg) in enumerate(commit_rows):
    ry = 62 + i * 40
    col = repo_colors.get(rname, "#22d3ee")
    short_r = trunc(rname, 19)
    rw = max(58, len(short_r) * 6.5 + 16)
    max_msg = max(24, int((390 - rw) / 6.1) + 14)
    clean_msg = trunc(msg, max_msg)
    date_lbl = fmt_date(dt_iso)
    row_bg = "#0f1830" if i % 2 == 0 else "#0c1427"
    act_rows_svg.append(f"""
  <g transform="translate(426, {ry})">
    <rect width="644" height="33" rx="8" fill="{row_bg}" stroke="#1f2d4a" stroke-width="1"/>
    <rect x="0" y="7" width="3" height="19" rx="1.5" fill="{col}">
      <animate attributeName="opacity" values="0.45;1;0.45" dur="2.4s" begin="{i*0.4:.2f}s" repeatCount="indefinite"/>
    </rect>
    <rect x="12" y="7.5" width="{rw:.1f}" height="18" rx="9" fill="#091020" stroke="{col}" stroke-width="0.9" stroke-opacity="0.75"/>
    <text x="{12 + rw/2:.1f}" y="20" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="{col}">{html.escape(short_r)}</text>
    <text x="{22 + rw:.1f}" y="20.5" font-family="{FONT_MONO}" font-size="9.5" fill="#64748b">{html.escape(oid)}</text>
    <text x="{78 + rw:.1f}" y="20.5" font-family="{FONT_SANS}" font-size="11" fill="#e2e8f0">{html.escape(clean_msg)}</text>
    <text x="630" y="20.5" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" fill="#94a3b8">{html.escape(date_lbl)}</text>
  </g>""")

radar_activity_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="264" viewBox="0 0 1100 264">
  <defs>
    <linearGradient id="raBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#11192e"/>
      <stop offset="100%" stop-color="#0b1020"/>
    </linearGradient>
    <linearGradient id="polyFill" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0.34"/>
      <stop offset="50%" stop-color="#818cf8" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#34d399" stop-opacity="0.32"/>
    </linearGradient>
    <linearGradient id="polyStroke" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#22d3ee"/>
      <stop offset="50%" stop-color="#818cf8"/>
      <stop offset="100%" stop-color="#34d399"/>
    </linearGradient>
    <linearGradient id="sweepGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0.36"/>
      <stop offset="100%" stop-color="#22d3ee" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="termScan" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0"/>
      <stop offset="50%" stop-color="#22d3ee" stop-opacity="0.11"/>
      <stop offset="100%" stop-color="#22d3ee" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="termClip"><rect x="408" y="46" width="680" height="176"/></clipPath>
  </defs>
  <style><![CDATA[
    .v-pulse {{ animation: vPulse 2.4s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
    .r-radar {{ animation: rRadar 2.4s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
    .r-blink {{ animation: rBlink 1.05s steps(2, start) infinite; }}
    .t-scan {{ animation: tScan 5.2s linear infinite; }}
    @keyframes vPulse {{ 0% {{ transform: scale(1); opacity: 0.9; }} 100% {{ transform: scale(2.6); opacity: 0; }} }}
    @keyframes rRadar {{ 0% {{ transform: scale(1); opacity: 0.9; }} 100% {{ transform: scale(2.8); opacity: 0; }} }}
    @keyframes rBlink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
    @keyframes tScan {{ 0% {{ transform: translateY(-40px); }} 100% {{ transform: translateY(200px); }} }}
  ]]></style>
  <rect width="1100" height="264" rx="16" fill="#060a14"/>

  <!-- Left Panel: FOCUS RADAR HUD -->
  <rect x="12" y="12" width="380" height="240" rx="14" fill="url(#raBg)" stroke="{BORDER}" stroke-width="1.2"/>
  <rect x="28" y="29" width="4" height="16" rx="2" fill="url(#polyStroke)"/>
  <text x="40" y="42" font-family="{FONT_SANS}" font-size="13.5" font-weight="800" fill="{TEXT_MAIN}" letter-spacing="0.9">FOCUS RADAR</text>
  <text x="376" y="42" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="#34d399">● data-driven</text>

  {''.join(rings_svg)}
  {''.join(spokes_svg)}

  <!-- Rotating radar sweep wedge -->
  <g>
    <path d="{sweep_path}" fill="url(#sweepGrad)"/>
    <animateTransform attributeName="transform" type="rotate" from="0 {rcx} {rcy}" to="360 {rcx} {rcy}" dur="6.5s" repeatCount="indefinite"/>
  </g>

  <!-- Breathing focus polygon -->
  <polygon points="{' '.join(poly_pts)}" fill="url(#polyFill)" stroke="url(#polyStroke)" stroke-width="2">
    <animate attributeName="opacity" values="0.78;1;0.78" dur="3.4s" repeatCount="indefinite"/>
  </polygon>
  <circle cx="{rcx}" cy="{rcy}" r="2.8" fill="#22d3ee"/>
  {''.join(dots_svg)}
  {''.join(labels_svg)}

  <!-- Right Panel: RECENT ACTIVITY TERMINAL -->
  <rect x="408" y="12" width="680" height="240" rx="14" fill="url(#raBg)" stroke="{BORDER}" stroke-width="1.2"/>
  <rect x="408" y="12" width="680" height="36" rx="14" fill="#080e1c" fill-opacity="0.9"/>
  <rect x="408" y="34" width="680" height="14" fill="#080e1c" fill-opacity="0.9"/>
  <line x1="408" y1="48" x2="1088" y2="48" stroke="#1e293b" stroke-width="1"/>

  <circle cx="428" cy="30" r="4.5" fill="#fb7185" opacity="0.9"/>
  <circle cx="443" cy="30" r="4.5" fill="#fbbf24" opacity="0.9"/>
  <circle cx="458" cy="30" r="4.5" fill="#34d399" opacity="0.9"/>
  <text x="476" y="34" font-family="{FONT_MONO}" font-size="11.2" font-weight="700" fill="{TEXT_MAIN}">git log</text>
  <text x="530" y="34" font-family="{FONT_MONO}" font-size="11.2" fill="#22d3ee">--public --latest</text>

  <g transform="translate(1002, 22)">
    <circle cx="8" cy="8" r="3.6" fill="#34d399"/>
    <circle class="r-radar" cx="8" cy="8" r="3.6" fill="none" stroke="#34d399" stroke-width="1.2"/>
    <text x="18" y="12" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="#34d399">LIVE FEED</text>
  </g>

  <g clip-path="url(#termClip)">
    <rect class="t-scan" x="408" y="48" width="680" height="36" fill="url(#termScan)"/>
  </g>

  {''.join(act_rows_svg)}

  <!-- Bottom terminal prompt -->
  <text x="428" y="238" font-family="{FONT_MONO}" font-size="10.2" fill="#64748b"><tspan fill="#34d399">fatakarim@github</tspan>:<tspan fill="#22d3ee">~</tspan>$ auto-sync active · public repos only · {html.escape(updated_utc)}</text>
  <rect class="r-blink" x="922" y="227" width="6.5" height="12.5" rx="1" fill="#22d3ee"/>
</svg>
"""
with open(os.path.join(OUT_DIR, "radar-activity.svg"), "w", encoding="utf-8") as fh:
    fh.write(radar_activity_svg)

# ---------------------------------------------------------------------------
# 8. BUILT WITH // AI AGENTS PANEL (1100 x 156) — OFFICIAL REAL LOGOS
# ---------------------------------------------------------------------------
agents = [
    ("antigravity.svg", "Antigravity", "Google · Agentic IDE & Orchestration", "PRIMARY AGENT", "#38bdf8", "#0c2d4a", None, 0.0),
    ("opencode.svg", "OpenCode", "Open-Source · Terminal Coding Agent", "CLI HARNESS", "#34d399", "#0a332a", "#e2e8f0", 0.8),
    ("zcode.svg", "ZCode", "Z.ai · Desktop AI Coding Harness", "DESKTOP AGENT", "#a78bfa", "#241942", "#e2e8f0", 1.6),
]

aw = 340
agap = 16
ax0 = 24
agent_cards_svg = []
for i, (icon_file, name, desc, badge, accent, glow, tint, dly) in enumerate(agents):
    ax = ax0 + i * (aw + agap)
    perim = 2 * (aw - 2) + 2 * 76
    inner = load_icon_inner(icon_file, fill_color=tint)
    bw = len(badge) * 6.2 + 14
    agent_cards_svg.append(f"""
  <g transform="translate({ax}, 54)">
    <rect width="{aw}" height="76" rx="12" fill="#101a30" stroke="#24314e" stroke-width="1.1"/>
    <rect class="ag-laser" style="animation-delay:{dly:.2f}s" width="{aw}" height="76" rx="12" fill="none" stroke="{accent}" stroke-width="1.8" stroke-linecap="round"/>
    <rect x="0" y="18" width="3" height="40" rx="1.5" fill="{accent}">
      <animate attributeName="opacity" values="0.45;1;0.45" dur="2.5s" begin="{dly:.2f}s" repeatCount="indefinite"/>
    </rect>
    <rect x="16" y="14" width="48" height="48" rx="12" fill="{glow}" opacity="0.72" stroke="{accent}" stroke-width="1.2" stroke-opacity="0.7"/>
    <svg x="26" y="24" width="28" height="28" viewBox="0 0 24 24">{inner}</svg>
    <text x="78" y="34" font-family="{FONT_SANS}" font-size="16" font-weight="800" fill="{TEXT_MAIN}">{html.escape(name)}</text>
    <rect x="{aw - bw - 14:.1f}" y="20" width="{bw:.1f}" height="17" rx="8.5" fill="#091020" stroke="{accent}" stroke-width="0.9" stroke-opacity="0.75"/>
    <text x="{aw - bw/2 - 14:.1f}" y="31.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="700" fill="{accent}">{html.escape(badge)}</text>
    <text x="78" y="54" font-family="{FONT_SANS}" font-size="10.8" fill="{TEXT_MUTED}">{html.escape(desc)}</text>
  </g>""")

ai_agents_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="156" viewBox="0 0 1100 156">
  <defs>
    <linearGradient id="agBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#11192e"/>
      <stop offset="100%" stop-color="#0b1020"/>
    </linearGradient>
    <linearGradient id="agBar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="50%" stop-color="#34d399"/>
      <stop offset="100%" stop-color="#a78bfa"/>
    </linearGradient>
  </defs>
  <style><![CDATA[
    .ag-laser {{ stroke-dasharray: 90 740; animation: agRun 5.2s linear infinite; }}
    .ag-rad {{ animation: agRad 2.4s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
    @keyframes agRun {{ from {{ stroke-dashoffset: 830; }} to {{ stroke-dashoffset: 0; }} }}
    @keyframes agRad {{ 0% {{ transform: scale(1); opacity: 0.9; }} 100% {{ transform: scale(2.8); opacity: 0; }} }}
  ]]></style>
  <rect width="1100" height="156" rx="16" fill="#060a14"/>
  <rect x="12" y="10" width="1076" height="136" rx="14" fill="url(#agBg)" stroke="{BORDER}" stroke-width="1.2"/>
  <rect x="28" y="25" width="4" height="16" rx="2" fill="url(#agBar)"/>
  <text x="42" y="38" font-family="{FONT_SANS}" font-size="13.5" font-weight="800" fill="{TEXT_MAIN}" letter-spacing="0.9">BUILT WITH  //  AI AGENTS</text>
  <text x="266" y="38" font-family="{FONT_MONO}" font-size="10.2" fill="#64748b">·  daily coding workflow</text>
  <g transform="translate(996, 25)">
    <circle cx="8" cy="8" r="3.6" fill="#a78bfa"/>
    <circle class="ag-rad" cx="8" cy="8" r="3.6" fill="none" stroke="#a78bfa" stroke-width="1.2"/>
    <text x="19" y="12" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="#a78bfa">3 ACTIVE</text>
  </g>
  {''.join(agent_cards_svg)}
</svg>
"""
with open(os.path.join(OUT_DIR, "ai-agents.svg"), "w", encoding="utf-8") as fh:
    fh.write(ai_agents_svg)

# ---------------------------------------------------------------------------
# 9. ACTIVITY PULSE (30-DAY LINE GRAPH) + GITHUB ACTIVITY BREAKDOWN (1100 x 268)
# ---------------------------------------------------------------------------
def build_activity_analytics():
    cc = user.get("contributionsCollection", {})
    commits_n = int(cc.get("totalCommitContributions", 0))
    prs_opened = int(cc.get("totalPullRequestContributions", 0))
    prs_merged = int((user.get("pullRequests") or {}).get("totalCount", 0))
    reviews_n = int(cc.get("totalPullRequestReviewContributions", 0))
    issues_n = int(cc.get("totalIssueContributions", 0))
    repos_new = int(cc.get("totalRepositoryContributions", 0))
    private_n = int(cc.get("restrictedContributionsCount", 0))

    # Flatten calendar days and compute real streaks + last 30 days curve
    all_days = [d for w in weeks for d in w.get("contributionDays", [])]
    all_days.sort(key=lambda d: d.get("date", ""))

    longest_streak = 0
    run_s = 0
    for d in all_days:
        if int(d.get("contributionCount", 0)) > 0:
            run_s += 1
            if run_s > longest_streak:
                longest_streak = run_s
        else:
            run_s = 0

    # Current streak (allow today to be 0 if day just started)
    cur_streak = 0
    check_days = list(reversed(all_days))
    if check_days and int(check_days[0].get("contributionCount", 0)) == 0:
        check_days = check_days[1:]
    for d in check_days:
        if int(d.get("contributionCount", 0)) > 0:
            cur_streak += 1
        else:
            break

    last30 = all_days[-30:] if len(all_days) >= 30 else all_days
    counts = [int(d.get("contributionCount", 0)) for d in last30]
    n_pts = max(1, len(counts))
    max_c = max(counts) if counts else 1
    y_ceil = max(10, int(math.ceil(max_c / 10.0) * 10))
    active30 = sum(1 for c in counts if c > 0)
    avg30 = (sum(counts) / active30) if active30 else 0.0

    # Chart geometry inside left panel (x=12..640, w=628, h=244)
    gx0, gy0, gw, gh = 54, 70, 562, 118
    pts = []
    for i, c in enumerate(counts):
        px = gx0 + (i / max(1, n_pts - 1)) * gw
        py = gy0 + gh - (c / y_ceil) * gh
        pts.append((px, py, c, last30[i].get("date", "")))

    # Smooth horizontal cubic Bezier spline clamped inside [gy0, gy0+gh]
    def smooth_path(p_list):
        if not p_list:
            return ""
        d_parts = [f"M {p_list[0][0]:.1f} {p_list[0][1]:.1f}"]
        for i in range(len(p_list) - 1):
            x1, y1 = p_list[i][0], p_list[i][1]
            x2, y2 = p_list[i + 1][0], p_list[i + 1][1]
            cx = (x1 + x2) / 2.0
            d_parts.append(f"C {cx:.1f} {y1:.1f}, {cx:.1f} {y2:.1f}, {x2:.1f} {y2:.1f}")
        return " ".join(d_parts)

    line_d = smooth_path(pts)
    area_d = f"{line_d} L {pts[-1][0]:.1f} {gy0 + gh:.1f} L {pts[0][0]:.1f} {gy0 + gh:.1f} Z" if pts else ""

    # Estimate path length for stroke-draw animation
    est_len = sum(math.hypot(pts[i+1][0] - pts[i][0], pts[i+1][1] - pts[i][1]) for i in range(len(pts)-1)) + 80

    # Horizontal grid lines & Y ticks
    grid_svg = []
    for frac in (0.0, 0.5, 1.0):
        gy = gy0 + gh - frac * gh
        val = int(round(frac * y_ceil))
        grid_svg.append(f'<line x1="{gx0}" y1="{gy:.1f}" x2="{gx0 + gw}" y2="{gy:.1f}" stroke="#1f2c47" stroke-width="1" stroke-dasharray="{"none" if frac==0 else "4 5"}"/>')
        grid_svg.append(f'<text x="{gx0 - 8}" y="{gy + 3.5:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="9" fill="{TEXT_DIM}">{val}</text>')

    # X-axis date ticks (start, mid1, mid2, end)
    tick_idxs = sorted({0, n_pts // 3, (2 * n_pts) // 3, n_pts - 1})
    xticks_svg = []
    for ti in tick_idxs:
        if ti < len(pts):
            xticks_svg.append(
                f'<text x="{pts[ti][0]:.1f}" y="{gy0 + gh + 16}" text-anchor="{"start" if ti==0 else ("end" if ti==n_pts-1 else "middle")}" '
                f'font-family="{FONT_MONO}" font-size="8.8" fill="{TEXT_DIM}">{html.escape(fmt_date(pts[ti][3]))}</text>'
            )

    # Average dashed line
    avg_y = gy0 + gh - (avg30 / y_ceil) * gh
    avg_svg = (
        f'<line x1="{gx0}" y1="{avg_y:.1f}" x2="{gx0 + gw}" y2="{avg_y:.1f}" stroke="#34d399" stroke-width="1" stroke-dasharray="3 4" opacity="0.55"/>'
        f'<text x="{gx0 + 4}" y="{avg_y - 5:.1f}" text-anchor="start" font-family="{FONT_MONO}" font-size="8.4" fill="#34d399" opacity="0.9">avg {avg30:.1f}</text>'
    )

    # Highlight peak point with pulsing radar & pill label
    peak = max(pts, key=lambda p: p[2]) if pts else (gx0, gy0 + gh, 0, "")
    peak_lbl = f"PEAK {peak[2]} · {fmt_date(peak[3])}"
    peak_x = max(gx0 + 52, min(gx0 + gw - 52, peak[0]))
    peak_y = max(gy0 - 2, peak[1])
    peak_svg = ""
    if peak[2] > 0:
        peak_svg = f"""
    <circle cx="{peak[0]:.1f}" cy="{peak[1]:.1f}" r="4.5" fill="#22d3ee"/>
    <circle class="aa-radar" cx="{peak[0]:.1f}" cy="{peak[1]:.1f}" r="4.5" fill="none" stroke="#22d3ee" stroke-width="1.4"/>
    <g transform="translate({peak_x - 48:.1f}, {peak_y - 25:.1f})">
      <rect width="96" height="17" rx="8.5" fill="#081426" stroke="#22d3ee" stroke-width="0.9" stroke-opacity="0.8"/>
      <text x="48" y="11.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.4" font-weight="700" fill="#e0f2fe">{html.escape(peak_lbl)}</text>
    </g>"""

    # Subtle glowing dots on active days >= 40% of peak
    dots_svg = []
    thresh = max(1, peak[2] * 0.4)
    for px, py, c, _ in pts:
        if c >= thresh and (px, py) != (peak[0], peak[1]):
            dots_svg.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.8" fill="#818cf8" stroke="#0b1020" stroke-width="1"/>')

    # Bottom summary chips inside left panel
    chips = [
        ("Current Streak", f"{cur_streak}d", "#34d399"),
        ("Longest Streak", f"{longest_streak}d", "#22d3ee"),
        ("Active Days", f"{active30}/30", "#a78bfa"),
        ("30d Total", f"{sum(counts):,}", "#818cf8"),
    ]
    chip_w = 141
    chip_gap = 10
    chips_svg = []
    for i, (cl, cv, ccol) in enumerate(chips):
        cx = 28 + i * (chip_w + chip_gap)
        chips_svg.append(f"""
  <g transform="translate({cx}, 214)">
    <rect width="{chip_w}" height="28" rx="8" fill="#0d162a" stroke="#1e2d4a" stroke-width="1"/>
    <circle cx="11" cy="14" r="2.8" fill="{ccol}"/>
    <text x="19" y="17.5" font-family="{FONT_SANS}" font-size="9.2" fill="{TEXT_MUTED}">{html.escape(cl)}</text>
    <text x="{chip_w - 9}" y="17.5" text-anchor="end" font-family="{FONT_MONO}" font-size="9.8" font-weight="700" fill="{ccol}">{html.escape(cv)}</text>
  </g>""")

    # Right panel: ALL GitHub Activity Breakdown bars (x=656..1088, w=432)
    act_items = [
        ("Commits", commits_n, "#22d3ee"),
        ("PRs Merged", prs_merged, "#34d399"),
        ("PRs Opened", prs_opened, "#a78bfa"),
        ("Repos Created", repos_new, "#818cf8"),
        ("Issues", issues_n, "#fbbf24"),
    ]
    if private_n > 0:
        act_items.append(("Private Contrib", private_n, "#f472b6"))
    else:
        act_items.append(("PR Reviews", reviews_n, "#f472b6"))

    bar_ref = max([v for _, v, _ in act_items] + [1])
    total_act_sum = sum(v for _, v, _ in act_items) or 1
    mix_x, mix_y, mix_w, mix_h = 674, 62, 396, 6.5
    mix_segs = []
    mx = 0.0
    for i, (_, val, col) in enumerate(act_items):
        if val <= 0:
            continue
        mw = mix_w * (val / total_act_sum)
        mw = max(3.0, mw)
        if mx + mw > mix_w:
            mw = max(0.0, mix_w - mx)
        mix_segs.append(f'<rect x="{mix_x + mx:.2f}" y="{mix_y}" width="{mw:.2f}" height="{mix_h}" fill="{col}"/>')
        mx += mw

    bars_svg = []
    for i, (lbl, val, col) in enumerate(act_items):
        by = 82 + i * 26.5
        bw_track = 228
        bw_fill = int(round(bw_track * (val / bar_ref))) if val > 0 else 0
        if val > 0:
            bw_fill = max(6, bw_fill)
        dly = i * 0.12
        bars_svg.append(f"""
  <g transform="translate(674, {by:.1f})">
    <circle cx="5" cy="9" r="3" fill="{col}"/>
    <text x="15" y="12.5" font-family="{FONT_SANS}" font-size="11" font-weight="600" fill="#e2e8f0">{html.escape(lbl)}</text>
    <rect x="120" y="5" width="{bw_track}" height="8" rx="4" fill="#18233c"/>
    <rect x="120" y="5" width="{bw_fill}" height="8" rx="4" fill="{col}">
      <animate attributeName="width" from="0" to="{bw_fill}" dur="1.15s" begin="{dly:.2f}s" fill="freeze"/>
      <animate attributeName="opacity" values="0.78;1;0.78" dur="2.8s" begin="{dly+1.15:.2f}s" repeatCount="indefinite"/>
    </rect>
    <text x="396" y="12.5" text-anchor="end" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="{col}">{val:,}</text>
  </g>""")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="268" viewBox="0 0 1100 268">
  <defs>
    <linearGradient id="aaBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#11192e"/>
      <stop offset="100%" stop-color="#0b1020"/>
    </linearGradient>
    <linearGradient id="aaLine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#818cf8"/>
      <stop offset="48%" stop-color="#22d3ee"/>
      <stop offset="100%" stop-color="#34d399"/>
    </linearGradient>
    <linearGradient id="aaArea" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0.34"/>
      <stop offset="65%" stop-color="#818cf8" stop-opacity="0.11"/>
      <stop offset="100%" stop-color="#0b1020" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="mixClip"><rect x="{mix_x}" y="{mix_y}" width="{mix_w}" height="{mix_h}" rx="3.25"/></clipPath>
  </defs>
  <style><![CDATA[
    .aa-line {{
      stroke-dasharray: {est_len:.0f};
      stroke-dashoffset: 0;
      animation: aaDraw 1.8s ease-out 0s 1;
    }}
    .aa-radar {{ animation: aaRad 2.4s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
    .aa-area {{ animation: aaBreathe 4.5s ease-in-out infinite; }}
    @keyframes aaDraw {{ from {{ stroke-dashoffset: {est_len:.0f}; }} to {{ stroke-dashoffset: 0; }} }}
    @keyframes aaRad {{ 0% {{ transform: scale(1); opacity: 0.9; }} 100% {{ transform: scale(2.8); opacity: 0; }} }}
    @keyframes aaBreathe {{ 0%, 100% {{ opacity: 0.72; }} 50% {{ opacity: 1; }} }}
  ]]></style>
  <rect width="1100" height="268" rx="16" fill="#060a14"/>

  <!-- Left Panel: 30-Day Activity Pulse Graph -->
  <rect x="12" y="12" width="628" height="244" rx="14" fill="url(#aaBg)" stroke="{BORDER}" stroke-width="1.2"/>
  <rect x="28" y="28" width="4" height="16" rx="2" fill="url(#aaLine)"/>
  <text x="40" y="41" font-family="{FONT_SANS}" font-size="13.5" font-weight="800" fill="{TEXT_MAIN}" letter-spacing="0.9">ACTIVITY PULSE</text>
  <text x="176" y="41" font-family="{FONT_MONO}" font-size="10.2" fill="#64748b">·  last 30 days</text>
  <g transform="translate(546, 29)">
    <circle cx="8" cy="8" r="3.4" fill="#22d3ee"/>
    <circle class="aa-radar" cx="8" cy="8" r="3.4" fill="none" stroke="#22d3ee" stroke-width="1.2"/>
    <text x="18" y="11.5" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="#22d3ee">REALTIME</text>
  </g>

  {''.join(grid_svg)}
  {avg_svg}
  <path class="aa-area" d="{area_d}" fill="url(#aaArea)"/>
  <path class="aa-line" d="{line_d}" fill="none" stroke="url(#aaLine)" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
  {''.join(dots_svg)}
  {peak_svg}
  {''.join(xticks_svg)}
  {''.join(chips_svg)}

  <!-- Right Panel: All GitHub Activity Breakdown -->
  <rect x="656" y="12" width="432" height="244" rx="14" fill="url(#aaBg)" stroke="{BORDER}" stroke-width="1.2"/>
  <rect x="674" y="28" width="4" height="16" rx="2" fill="#a78bfa"/>
  <text x="686" y="41" font-family="{FONT_SANS}" font-size="13.5" font-weight="800" fill="{TEXT_MAIN}" letter-spacing="0.9">ACTIVITY MIX</text>
  <text x="1070" y="41" text-anchor="end" font-family="{FONT_MONO}" font-size="9.8" fill="#a78bfa">{total_contribs:,} yearly</text>

  <!-- Stacked proportional summary bar -->
  <rect x="{mix_x}" y="{mix_y}" width="{mix_w}" height="{mix_h}" rx="3.25" fill="#18233c"/>
  <g clip-path="url(#mixClip)">{''.join(mix_segs)}</g>

  {''.join(bars_svg)}
</svg>
"""
    with open(os.path.join(OUT_DIR, "activity-analytics.svg"), "w", encoding="utf-8") as fh:
        fh.write(svg)

build_activity_analytics()

print(f"Generated unified animated cyberpunk SVGs from {DATA_PATH} -> {OUT_DIR}")
