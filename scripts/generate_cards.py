#!/usr/bin/env python3
"""Generate animated cyberpunk GitHub profile SVG cards from real GitHub GraphQL JSON."""
import datetime
import html
import json
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "assets")
os.makedirs(OUT_DIR, exist_ok=True)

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

updated_utc = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

FONT_SANS = "'DejaVu Sans', 'Segoe UI', system-ui, -apple-system, Roboto, sans-serif"
FONT_MONO = "'DejaVu Sans Mono', 'JetBrains Mono', ui-monospace, Menlo, monospace"
BORDER = "#24304a"
TEXT_MAIN = "#f1f5f9"
TEXT_MUTED = "#94a3b8"
TEXT_DIM = "#64748b"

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
    @keyframes sweep {
      0% { transform: translateX(-260px); }
      100% { transform: translateX(1160px); }
    }
  ]]></style>
  <line x1="20" y1="9" x2="1080" y2="9" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="60" y1="9" x2="1040" y2="9" stroke="url(#divGrad)" stroke-width="1.8" opacity="0.7"/>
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
    <clipPath id="wrapClip">
      <rect width="1100" height="118" rx="16"/>
    </clipPath>
  </defs>
  <style><![CDATA[
    .stat-in {{ animation: fadeUp 0.65s ease-out both; }}
    .halo {{ animation: haloPulse 2.8s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
    .card-laser {{
      stroke-dasharray: 95 620;
      animation: laserCard 4.6s linear infinite;
      opacity: 0.85;
    }}
    .sweep-x {{ animation: sweepX 6s linear infinite; }}
    @keyframes fadeUp {{
      from {{ opacity: 0; }}
      to {{ opacity: 1; }}
    }}
    @keyframes haloPulse {{
      0%, 100% {{ opacity: 0.45; transform: scale(1); }}
      50% {{ opacity: 0.95; transform: scale(1.1); }}
    }}
    @keyframes laserCard {{
      from {{ stroke-dashoffset: 715; }}
      to {{ stroke-dashoffset: 0; }}
    }}
    @keyframes sweepX {{
      0% {{ transform: translateX(-220px); }}
      100% {{ transform: translateX(1180px); }}
    }}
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
    ("Py", "Python", pct_of("Python"), "#38bdf8", "#0c4a6e"),
    ("C", "C", pct_of("C"), "#818cf8", "#312e81"),
    ("JS", "JavaScript", pct_of("JavaScript"), "#fbbf24", "#78350f"),
    ("<>", "Web", pct_of("HTML", "CSS"), "#fb923c", "#7c2d12"),
    ("++", "C++ / ASM", pct_of("C++", "Assembly"), "#34d399", "#064e3b"),
]

tech_tiles_svg = []
tw = 90
tgap = 10.5
tx0 = 28
for i, (code, name, pct_val, accent, glow) in enumerate(tech_items):
    x = tx0 + i * (tw + tgap)
    bar_w = max(8, min(68, int(round(68 * (pct_val / 55.0)))))
    dly = i * 0.14
    tech_tiles_svg.append(f"""
  <g transform="translate({x:.1f}, 64)">
    <rect width="{tw}" height="126" rx="11" fill="#121b31" stroke="#26334f" stroke-width="1"/>
    <rect class="tech-edge" style="animation-delay:{i*0.6:.2f}s" width="{tw}" height="126" rx="11" fill="none" stroke="{accent}" stroke-width="1.3"/>
    <rect x="23" y="16" width="44" height="40" rx="10" fill="{glow}" opacity="0.6" stroke="{accent}" stroke-width="1.2" stroke-opacity="0.75"/>
    <text x="45" y="42" text-anchor="middle" font-family="{FONT_MONO}" font-size="16" font-weight="800" fill="{accent}">{html.escape(code)}</text>
    <text x="45" y="79" text-anchor="middle" font-family="{FONT_SANS}" font-size="11" font-weight="700" fill="{TEXT_MAIN}">{html.escape(name)}</text>
    <text x="45" y="96" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="600" fill="{TEXT_MUTED}">{pct_val:.1f}%</text>
    <rect x="11" y="108" width="68" height="4.5" rx="2.25" fill="#1e293b"/>
    <rect x="11" y="108" width="{bar_w}" height="4.5" rx="2.25" fill="{accent}">
      <animate attributeName="width" from="0" to="{bar_w}" dur="1.2s" begin="{dly:.2f}s" fill="freeze"/>
      <animate attributeName="opacity" values="0.72;1;0.72" dur="2.8s" begin="{dly+1.2:.2f}s" repeatCount="indefinite"/>
    </rect>
  </g>""")

# Real 52-week contribution heatmap with wave glow animation
use_weeks = weeks[-52:]
cell = 7.4
cgap = 2.2
gx0 = 571
gy0 = 96

def level_color(count):
    if count <= 0:
        return "#161f33"
    if count <= 2:
        return "#0e4429"
    if count <= 5:
        return "#006d32"
    if count <= 10:
        return "#26a641"
    return "#39d353"

cells_svg = []
for wi, w in enumerate(use_weeks):
    days = w["contributionDays"]
    for di, d in enumerate(days):
        cnt = int(d["contributionCount"])
        col = level_color(cnt)
        cx = gx0 + wi * (cell + cgap)
        cy = gy0 + di * (cell + cgap)
        if cnt > 0:
            # Real wave shimmer on active contribution squares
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
    <clipPath id="heatClip">
      <rect x="568" y="92" width="504" height="74" rx="4"/>
    </clipPath>
  </defs>
  <style><![CDATA[
    .tech-edge {{
      stroke-dasharray: 55 370;
      animation: techLaser 4.8s linear infinite;
      opacity: 0.72;
    }}
    .wave-bar {{ animation: heatSweep 5.2s linear infinite; }}
    .radar-sync {{ animation: radarSync 2.2s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
    @keyframes techLaser {{
      from {{ stroke-dashoffset: 425; }}
      to {{ stroke-dashoffset: 0; }}
    }}
    @keyframes heatSweep {{
      0% {{ transform: translateX(-120px); }}
      100% {{ transform: translateX(560px); }}
    }}
    @keyframes radarSync {{
      0% {{ transform: scale(1); opacity: 0.9; }}
      100% {{ transform: scale(2.8); opacity: 0; }}
    }}
  ]]></style>
  <rect width="1100" height="222" rx="16" fill="#060a14"/>

  <!-- Tech Stack Panel -->
  <rect x="12" y="12" width="524" height="198" rx="14" fill="url(#panelGrad)" stroke="{BORDER}" stroke-width="1.2"/>
  <rect x="28" y="30" width="4" height="16" rx="2" fill="#22d3ee"/>
  <text x="40" y="43" font-family="{FONT_SANS}" font-size="13.5" font-weight="800" fill="{TEXT_MAIN}" letter-spacing="0.9">TECH STACK</text>
  <text x="520" y="43" text-anchor="end" font-family="{FONT_MONO}" font-size="10.2" fill="{TEXT_DIM}">real bytes · public repos</text>
  {''.join(tech_tiles_svg)}

  <!-- Contribution Activity Panel -->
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
  <g clip-path="url(#heatClip)">
    <rect class="wave-bar" x="568" y="92" width="90" height="74" fill="url(#heatWave)"/>
  </g>
  {''.join(legend_svg)}
</svg>
"""
with open(os.path.join(OUT_DIR, "bento-middle.svg"), "w", encoding="utf-8") as fh:
    fh.write(bento_svg)

# ---------------------------------------------------------------------------
# 4. ANIMATED NEON FEATURED PROJECTS (1100 x 214)
# ---------------------------------------------------------------------------
def repo_metrics(repo_name, fallback_lang, fallback_pct):
    r = pick_repo(repo_name)
    if not r:
        return 0, "", fallback_lang, fallback_pct
    stars = int(r["stargazerCount"])
    pushed = fmt_date(r.get("pushedAt", ""))
    edges = r["languages"]["edges"]
    tot = sum(int(e["size"]) for e in edges)
    if edges and tot > 0:
        lang = edges[0]["node"]["name"]
        pct = int(round(int(edges[0]["size"]) * 100.0 / tot))
    else:
        lang, pct = fallback_lang, fallback_pct
    return stars, pushed, lang, pct

v_stars, v_date, v_lang, v_pct = repo_metrics("vroot", "Python", 53)
f_stars, f_date, f_lang, f_pct = repo_metrics("fata-termux-toolkit", "Python", 100)
m_stars, m_date, m_lang, m_pct = repo_metrics("android-browser-mcp", "JavaScript", 94)

projects = [
    {
        "name": "vroot",
        "tag": "v4.4.0",
        "desc1": "Rootless ARM64 OCI container engine",
        "desc2": "Zero-SIGSYS · Mini-CRIU v7 · Vulkan ICD",
        "meta": f"★ {v_stars} · MPL-2.0 · {v_date or 'Active'}",
        "pct": v_pct,
        "lang": "Py" if v_lang == "Python" else v_lang[:4],
        "accent": "#22d3ee",
        "track": "#13293f",
    },
    {
        "name": "fata-termux-toolkit",
        "tag": "v3.0",
        "desc1": "Zero-dep AppSec audit & recon CLI",
        "desc2": "Headers · CORS · Passive OSINT · Action",
        "meta": f"★ {f_stars} · MIT · {f_date or 'CI Pass'}",
        "pct": f_pct,
        "lang": "Py" if f_lang == "Python" else f_lang[:4],
        "accent": "#34d399",
        "track": "#102826",
    },
    {
        "name": "android-browser-mcp",
        "tag": "MCP",
        "desc1": "Sandboxed ADB & Chromium bridge",
        "desc2": "JSON-RPC 2.0 · 44 tools · execFile",
        "meta": f"★ {m_stars} · MIT · {m_date or 'Node 20+'}",
        "pct": m_pct,
        "lang": "JS" if m_lang == "JavaScript" else m_lang[:4],
        "accent": "#a78bfa",
        "track": "#211b3b",
    },
]

pw = 342
pgap = 16
px0 = 20
r_ring = 29
circ = 2 * math.pi * r_ring

proj_cards = []
for i, p in enumerate(projects):
    x = px0 + i * (pw + pgap)
    dash = circ * (p["pct"] / 100.0)
    tag_w = len(p["tag"]) * 7.2 + 16
    dly = i * 0.25
    proj_cards.append(f"""
  <g transform="translate({x}, 58)">
    <rect width="{pw}" height="136" rx="12" fill="#111a30" stroke="#26334f" stroke-width="1.1"/>
    <rect class="proj-laser" style="animation-delay:{i*1.2:.2f}s" width="{pw}" height="136" rx="12" fill="none" stroke="{p['accent']}" stroke-width="2"/>

    <!-- Angled neon HUD corners -->
    <path d="M 8 22 L 8 10 Q 8 8 10 8 L 22 8" fill="none" stroke="{p['accent']}" stroke-width="1.6" stroke-opacity="0.8"/>
    <path d="M {pw-22} 128 L {pw-10} 128 Q {pw-8} 128 {pw-8} 126 L {pw-8} 114" fill="none" stroke="{p['accent']}" stroke-width="1.6" stroke-opacity="0.8"/>

    <!-- Pulsing status bar on left edge -->
    <rect x="0" y="26" width="3" height="84" rx="1.5" fill="{p['accent']}">
      <animate attributeName="opacity" values="0.45;1;0.45" dur="2.6s" begin="{dly:.2f}s" repeatCount="indefinite"/>
    </rect>

    <text x="18" y="36" font-family="{FONT_SANS}" font-size="15.5" font-weight="800" fill="{TEXT_MAIN}">{html.escape(p['name'])}</text>
    <rect x="18" y="45" width="{tag_w:.1f}" height="18" rx="9" fill="{p['track']}" stroke="{p['accent']}" stroke-width="1" stroke-opacity="0.75"/>
    <text x="{18 + tag_w/2:.1f}" y="57.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="{p['accent']}">{html.escape(p['tag'])}</text>

    <text x="18" y="84" font-family="{FONT_SANS}" font-size="11.5" fill="{TEXT_MUTED}">{html.escape(p['desc1'])}</text>
    <text x="18" y="101" font-family="{FONT_SANS}" font-size="10.5" fill="{TEXT_DIM}">{html.escape(p['desc2'])}</text>
    <circle cx="22" cy="117" r="3" fill="{p['accent']}">
      <animate attributeName="opacity" values="0.4;1;0.4" dur="1.8s" begin="{dly:.2f}s" repeatCount="indefinite"/>
    </circle>
    <text x="31" y="121" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{p['accent']}">{html.escape(p['meta'])}</text>

    <!-- Animated Neon Donut Ring -->
    <g transform="translate({pw - 50}, 62)">
      <circle r="{r_ring}" fill="none" stroke="{p['track']}" stroke-width="6.5"/>
      <circle r="{r_ring}" fill="none" stroke="{p['accent']}" stroke-width="6.5" stroke-linecap="round"
        stroke-dasharray="{dash:.1f} {circ:.1f}" transform="rotate(-90)">
        <animate attributeName="stroke-dasharray" from="0 {circ:.1f}" to="{dash:.1f} {circ:.1f}" dur="1.4s" begin="{dly:.2f}s" fill="freeze"/>
      </circle>
      <circle r="{r_ring + 7}" fill="none" stroke="{p['accent']}" stroke-width="0.9" stroke-dasharray="6 10" opacity="0.45">
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="18s" repeatCount="indefinite"/>
      </circle>
      <text y="3" text-anchor="middle" font-family="{FONT_MONO}" font-size="12" font-weight="800" fill="{TEXT_MAIN}">{p['pct']}%</text>
      <text y="16" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.8" font-weight="700" fill="{TEXT_DIM}">{html.escape(p['lang'])}</text>
    </g>
  </g>""")

proj_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="214" viewBox="0 0 1100 214">
  <defs>
    <linearGradient id="wrapGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#11192e"/>
      <stop offset="100%" stop-color="#0b1020"/>
    </linearGradient>
    <linearGradient id="headerBar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#22d3ee"/>
      <stop offset="50%" stop-color="#818cf8"/>
      <stop offset="100%" stop-color="#34d399"/>
    </linearGradient>
  </defs>
  <style><![CDATA[
    .proj-laser {{
      stroke-dasharray: 120 820;
      animation: projLaser 5.6s linear infinite;
      opacity: 0.9;
    }}
    @keyframes projLaser {{
      from {{ stroke-dashoffset: 940; }}
      to {{ stroke-dashoffset: 0; }}
    }}
  ]]></style>
  <rect width="1100" height="214" rx="16" fill="#060a14"/>
  <rect x="12" y="12" width="1076" height="190" rx="14" fill="url(#wrapGrad)" stroke="{BORDER}" stroke-width="1.2"/>
  <rect x="28" y="29" width="4" height="16" rx="2" fill="url(#headerBar)"/>
  <text x="40" y="42" font-family="{FONT_SANS}" font-size="13.5" font-weight="800" fill="{TEXT_MAIN}" letter-spacing="0.9">FEATURED REPOSITORIES</text>
  <text x="1072" y="42" text-anchor="end" font-family="{FONT_MONO}" font-size="10.2" fill="#22d3ee">// neon showcase · click links below</text>
  {''.join(proj_cards)}
</svg>
"""
with open(os.path.join(OUT_DIR, "featured-projects.svg"), "w", encoding="utf-8") as fh:
    fh.write(proj_svg)

print(f"Generated animated SVGs from {DATA_PATH} -> {OUT_DIR}")
