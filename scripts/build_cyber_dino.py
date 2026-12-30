#!/usr/bin/env python3
"""Generate a large, lively, animated cyberpunk Dino Runner SVG arcade banner."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "cyber-dino.svg")

W, H = 1100, 280
GROUND_Y = 224
PERIM = 2 * (W - 2) + 2 * (H - 2)

# Build one seamless 1100px parallax skyline chunk (repeated twice for smooth infinite loop)
def skyline_chunk(color_fill, stroke_col, windows_col, buildings, base_y=GROUND_Y):
    parts = []
    for bx, bw, bh, win_rows in buildings:
        by = base_y - bh
        parts.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="{color_fill}" stroke="{stroke_col}" stroke-width="0.8"/>')
        if win_rows > 0:
            cols = max(1, (bw - 12) // 10)
            for r in range(win_rows):
                wy = by + 10 + r * 12
                if wy + 5 >= base_y - 4:
                    break
                for c in range(cols):
                    if (r * 7 + c * 13 + bx) % 3 != 0:
                        wx = bx + 7 + c * 10
                        parts.append(f'<rect x="{wx}" y="{wy}" width="4.5" height="5.5" rx="0.8" fill="{windows_col}" opacity="0.55"/>')
    return "\n      ".join(parts)

far_buildings = [
    (0, 62, 68, 0), (66, 48, 92, 0), (118, 76, 54, 0), (198, 52, 106, 0),
    (254, 84, 72, 0), (344, 58, 96, 0), (408, 70, 60, 0), (484, 62, 114, 0),
    (550, 92, 74, 0), (648, 48, 86, 0), (702, 74, 56, 0), (782, 62, 104, 0),
    (850, 86, 68, 0), (942, 54, 92, 0), (1002, 98, 62, 0),
]
near_buildings = [
    (12, 46, 58, 4), (72, 38, 76, 5), (132, 54, 46, 3), (218, 42, 82, 6),
    (284, 60, 52, 3), (366, 40, 68, 5), (434, 52, 44, 3), (508, 48, 86, 6),
    (576, 56, 56, 4), (666, 44, 72, 5), (734, 58, 48, 3), (812, 42, 80, 6),
    (884, 52, 58, 4), (962, 46, 70, 5), (1030, 54, 50, 3),
]

far_svg = skyline_chunk("#0d1630", "#1e2a4f", "#38bdf8", far_buildings)
near_svg = skyline_chunk("#0a1226", "#22d3ee", "#22d3ee", near_buildings)

# Twinkling stars
stars = [
    (72, 46, 1.5, 2.2, 0.0), (154, 78, 1.2, 3.0, 0.6), (238, 42, 1.8, 2.5, 1.2),
    (326, 66, 1.3, 3.4, 0.3), (412, 48, 1.6, 2.8, 1.8), (504, 74, 1.2, 2.6, 0.9),
    (592, 40, 1.7, 3.2, 1.5), (684, 64, 1.3, 2.4, 0.4), (776, 46, 1.5, 3.0, 2.0),
    (862, 72, 1.2, 2.7, 1.1), (952, 44, 1.8, 2.9, 0.2), (1026, 68, 1.4, 3.3, 1.6),
    (284, 96, 1.1, 2.3, 0.7), (642, 92, 1.1, 2.8, 1.3), (814, 98, 1.1, 2.5, 0.5),
]
stars_svg = "".join(
    f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="#e0f2fe">'
    f'<animate attributeName="opacity" values="0.2;1;0.2" dur="{sd}s" begin="{sb}s" repeatCount="indefinite"/>'
    f'</circle>'
    for sx, sy, sr, sd, sb in stars
)

# Scrolling perspective floor vertical lines & horizontal ticks
vlines = []
for i in range(17):
    vx = i * 70
    vlines.append(f'<line x1="{vx}" y1="{GROUND_Y}" x2="{vx - 54}" y2="{H}" stroke="#22d3ee" stroke-width="0.9" stroke-opacity="0.28"/>')

# Ground horizontal speed dashes (animated loop)
dashes = "".join(
    f'<rect x="{i * 92}" y="{GROUND_Y + 9}" width="38" height="2.4" rx="1.2" fill="#34d399" opacity="0.5"/>'
    f'<rect x="{i * 92 + 48}" y="{GROUND_Y + 21}" width="22" height="1.8" rx="0.9" fill="#818cf8" opacity="0.4"/>'
    for i in range(25)
)

# Pixel-art Cyber-Dino (base origin at foot left ~ 0,0; width ~ 44, height ~ 46)
# Wearing bright violet-pink neon cyber visor & emerald-cyan scales!
dino_svg = """
      <!-- Tail + Body -->
      <rect x="0" y="18" width="6" height="10" rx="1" fill="#22d3ee"/>
      <rect x="4" y="22" width="6" height="10" rx="1" fill="#34d399"/>
      <rect x="8" y="18" width="22" height="16" rx="2" fill="#34d399"/>
      <rect x="12" y="22" width="14" height="10" rx="1.5" fill="#10b981"/>
      <!-- Belly glow highlight -->
      <rect x="22" y="22" width="6" height="8" rx="1" fill="#a7f3d0" opacity="0.7"/>
      <!-- Tiny cyber arm -->
      <rect x="30" y="22" width="7" height="4" rx="1" fill="#22d3ee"/>
      <rect x="34" y="25" width="3" height="4" rx="0.8" fill="#22d3ee"/>
      <!-- Neck & Head -->
      <rect x="20" y="12" width="14" height="10" rx="1.5" fill="#34d399"/>
      <rect x="20" y="0" width="24" height="16" rx="2.5" fill="#34d399"/>
      <rect x="24" y="2" width="18" height="4" rx="1" fill="#6ee7b7" opacity="0.65"/>
      <!-- Mouth notch -->
      <rect x="34" y="11" width="10" height="3" fill="#081020"/>
      <!-- Back neon spine spikes -->
      <rect x="16" y="12" width="4" height="4" rx="0.8" fill="#a78bfa"/>
      <rect x="10" y="16" width="4" height="4" rx="0.8" fill="#a78bfa"/>
      <rect x="18" y="3" width="3" height="4" rx="0.8" fill="#a78bfa"/>
      <!-- Cyberpunk glowing visor sunglasses -->
      <rect x="25" y="4" width="19" height="6" rx="1.5" fill="#0f172a" stroke="#f472b6" stroke-width="1.2"/>
      <rect x="27" y="5.5" width="7" height="3" rx="0.8" fill="#22d3ee"/>
      <rect x="36" y="5.5" width="6" height="3" rx="0.8" fill="#f472b6"/>
      <!-- Alternating running legs -->
      <g class="leg-a">
        <rect x="11" y="34" width="6" height="10" rx="1" fill="#22d3ee"/>
        <rect x="11" y="42" width="9" height="4" rx="1" fill="#a7f3d0"/>
      </g>
      <g class="leg-b">
        <rect x="21" y="34" width="6" height="10" rx="1" fill="#34d399"/>
        <rect x="21" y="42" width="9" height="4" rx="1" fill="#6ee7b7"/>
      </g>
"""

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <clipPath id="dinoClip"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18"/></clipPath>
    <clipPath id="sunClip"><circle r="48"/></clipPath>
    <linearGradient id="skyGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#050814"/>
      <stop offset="52%" stop-color="#0d1430"/>
      <stop offset="86%" stop-color="#171940"/>
      <stop offset="100%" stop-color="#0b1d2e"/>
    </linearGradient>
    <linearGradient id="horizonGlow" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#22d3ee"/>
      <stop offset="50%" stop-color="#a78bfa"/>
      <stop offset="100%" stop-color="#34d399"/>
    </linearGradient>
    <linearGradient id="floorGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0a1628"/>
      <stop offset="100%" stop-color="#050812"/>
    </linearGradient>
    <radialGradient id="moonGlow" cx="79%" cy="30%" r="22%">
      <stop offset="0%" stop-color="#f472b6" stop-opacity="0.32"/>
      <stop offset="48%" stop-color="#818cf8" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#0d1430" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="sunDisc" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#fbbf24"/>
      <stop offset="52%" stop-color="#f472b6"/>
      <stop offset="100%" stop-color="#818cf8"/>
    </linearGradient>
    <linearGradient id="borderRun" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#22d3ee"/>
      <stop offset="50%" stop-color="#f472b6"/>
      <stop offset="100%" stop-color="#34d399"/>
    </linearGradient>
  </defs>
  <style><![CDATA[
    .far-scroll {{ animation: scrollFar 24s linear infinite; }}
    .near-scroll {{ animation: scrollNear 11s linear infinite; }}
    .dash-scroll {{ animation: scrollDash 2.6s linear infinite; }}
    .dino-jump {{ animation: jumpCycle 4.8s ease-in-out infinite; }}
    .dino-bob {{ animation: bobRun 0.36s steps(2, end) infinite; }}
    .leg-a {{ animation: legFlipA 0.24s steps(2, end) infinite; }}
    .leg-b {{ animation: legFlipB 0.24s steps(2, end) infinite; }}
    .obs-1 {{}}
    .obs-2 {{}}
    .coin-1 {{}}
    .bird-fly {{}}
    .wing-flap {{ animation: flap 0.45s steps(2, end) infinite; transform-box: fill-box; transform-origin: center; }}
    .blink-txt {{ animation: blinkTxt 1.2s steps(2, start) infinite; }}
    .laser-arc {{ stroke-dasharray: 320 {PERIM - 320}; animation: runArc 7.2s linear infinite; }}
    .radar-arc {{ animation: radArc 2.2s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
    .cloud-drift {{ animation: cloudMove 32s linear infinite; }}

    @keyframes scrollFar {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-1100px); }} }}
    @keyframes scrollNear {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-1100px); }} }}
    @keyframes scrollDash {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-368px); }} }}
    @keyframes cloudMove {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-1100px); }} }}

    /* Synchronized jump arcs timed directly over obs-1 (hits x=158 at 33%) and obs-2 (at 78%) */
    @keyframes jumpCycle {{
      0%, 22% {{ transform: translateY(0px); }}
      33% {{ transform: translateY(-70px); }}
      45%, 67% {{ transform: translateY(0px); }}
      78% {{ transform: translateY(-62px); }}
      90%, 100% {{ transform: translateY(0px); }}
    }}
    @keyframes bobRun {{ 0% {{ transform: translateY(0); }} 50% {{ transform: translateY(-2px); }} 100% {{ transform: translateY(0); }} }}
    @keyframes legFlipA {{ 0% {{ opacity: 1; transform: translateY(0); }} 50% {{ opacity: 0.72; transform: translateY(-3px); }} 100% {{ opacity: 1; transform: translateY(0); }} }}
    @keyframes legFlipB {{ 0% {{ opacity: 0.72; transform: translateY(-3px); }} 50% {{ opacity: 1; transform: translateY(0); }} 100% {{ opacity: 0.72; transform: translateY(-3px); }} }}

    /* Obstacles cross smoothly from right edge past Dino (x=140) */
    @keyframes obsMove1 {{
      0% {{ transform: translateX(620px); }}
      33% {{ transform: translateX(158px); }}
      100% {{ transform: translateX(-780px); }}
    }}
    @keyframes obsMove2 {{
      0% {{ transform: translateX(1240px); }}
      78% {{ transform: translateX(158px); }}
      100% {{ transform: translateX(-220px); }}
    }}
    @keyframes coinMove1 {{
      0% {{ transform: translateX(620px); opacity: 1; }}
      32% {{ transform: translateX(166px); opacity: 1; }}
      37% {{ transform: translateX(110px); opacity: 0; }}
      100% {{ transform: translateX(-780px); opacity: 0; }}
    }}
    @keyframes birdMove {{
      0% {{ transform: translateX(920px) translateY(0px); }}
      50% {{ transform: translateX(480px) translateY(-10px); }}
      100% {{ transform: translateX(-160px) translateY(4px); }}
    }}
    @keyframes flap {{ 0% {{ transform: scaleY(1); }} 50% {{ transform: scaleY(-0.5); }} 100% {{ transform: scaleY(1); }} }}
    @keyframes blinkTxt {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0.25; }} }}
    @keyframes runArc {{ from {{ stroke-dashoffset: {PERIM}; }} to {{ stroke-dashoffset: 0; }} }}
    @keyframes radArc {{ 0% {{ transform: scale(1); opacity: 0.9; }} 100% {{ transform: scale(2.8); opacity: 0; }} }}
  ]]></style>

  <g clip-path="url(#dinoClip)">
    <!-- Sky & Retro Synthwave Sunset Glow -->
    <rect width="{W}" height="{H}" fill="url(#skyGrad)"/>
    <rect width="{W}" height="{H}" fill="url(#moonGlow)"/>

    <!-- Synthwave Sun Disc cleanly clipped with retro horizontal slices -->
    <g transform="translate(806, 114)">
      <g clip-path="url(#sunClip)">
        <circle r="48" fill="url(#sunDisc)" opacity="0.88"/>
        <rect x="-50" y="9" width="100" height="3.8" fill="#111535"/>
        <rect x="-50" y="19" width="100" height="4.8" fill="#111535"/>
        <rect x="-50" y="30" width="100" height="6" fill="#111535"/>
        <rect x="-50" y="40" width="100" height="8" fill="#111535"/>
      </g>
    </g>

    <!-- Twinkling Stars -->
    {stars_svg}

    <!-- Drifting Neon Clouds -->
    <g class="cloud-drift" opacity="0.32">
      <rect x="190" y="64" width="68" height="10" rx="5" fill="#a5b4fc"/>
      <rect x="208" y="56" width="34" height="10" rx="5" fill="#c4b5fd"/>
      <rect x="610" y="80" width="84" height="10" rx="5" fill="#67e8f9"/>
      <rect x="632" y="71" width="42" height="10" rx="5" fill="#a5f3fc"/>
      <rect x="1290" y="64" width="68" height="10" rx="5" fill="#a5b4fc"/>
      <rect x="1308" y="56" width="34" height="10" rx="5" fill="#c4b5fd"/>
      <rect x="1710" y="80" width="84" height="10" rx="5" fill="#67e8f9"/>
    </g>

    <!-- Far Parallax City Skyline -->
    <g class="far-scroll" opacity="0.72">
      <g>{far_svg}</g>
      <g transform="translate(1100, 0)">{far_svg}</g>
    </g>

    <!-- Near Parallax Neon City Skyline -->
    <g class="near-scroll" opacity="0.92">
      <g>{near_svg}</g>
      <g transform="translate(1100, 0)">{near_svg}</g>
    </g>

    <!-- Flying Cyber-Drone / Glitch Pterodactyl -->
    <g transform="translate(0, 108)">
      <g transform="translate(610, 0)">
        <animateTransform attributeName="transform" type="translate"
          values="610,0; -140,8; -140,8; 1180,-6; 610,0"
          keyTimes="0; 0.42; 0.43; 0.44; 1" dur="9.6s" repeatCount="indefinite"/>
        <rect x="12" y="8" width="22" height="8" rx="3" fill="#a78bfa"/>
        <rect x="4" y="10" width="10" height="4" rx="1" fill="#f472b6"/>
        <rect x="30" y="9" width="6" height="3" rx="1" fill="#22d3ee"/>
        <g class="wing-flap">
          <path d="M 16 8 L 24 -8 L 32 8 Z" fill="#c084fc"/>
        </g>
      </g>
    </g>

    <!-- Synthwave Grid Floor -->
    <rect x="0" y="{GROUND_Y}" width="{W}" height="{H - GROUND_Y}" fill="url(#floorGrad)"/>
    {''.join(vlines)}
    <g class="dash-scroll">{dashes}</g>
    <!-- Glowing Horizon Track Line -->
    <rect x="0" y="{GROUND_Y - 1.5}" width="{W}" height="3" fill="url(#horizonGlow)" opacity="0.95"/>

    <!-- Obstacle 1: Neon Firewall Cactus Cluster -->
    <g transform="translate(0, {GROUND_Y - 38})">
      <g transform="translate(460, 0)">
        <animateTransform attributeName="transform" type="translate"
          values="460,0; 158,0; -80,0; 1140,0; 460,0"
          keyTimes="0; 0.33; 0.52; 0.53; 1" dur="4.8s" repeatCount="indefinite"/>
        <rect x="10" y="0" width="10" height="38" rx="2.5" fill="#fb7185"/>
        <rect x="12" y="3" width="3" height="30" rx="1" fill="#fda4af" opacity="0.7"/>
        <rect x="0" y="14" width="10" height="6" rx="2" fill="#fb7185"/>
        <rect x="0" y="6" width="6" height="12" rx="2" fill="#fb7185"/>
        <rect x="20" y="18" width="10" height="6" rx="2" fill="#fb7185"/>
        <rect x="24" y="9" width="6" height="13" rx="2" fill="#fb7185"/>
      </g>
    </g>

    <!-- Floating Cyber Coin above Obstacle 1 jump arc -->
    <g transform="translate(0, {GROUND_Y - 94})">
      <g transform="translate(468, 0)">
        <animateTransform attributeName="transform" type="translate"
          values="468,0; 166,0; 130,-10; 1148,0; 468,0"
          keyTimes="0; 0.33; 0.37; 0.53; 1" dur="4.8s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;0.33;0.38;0.52;0.54" dur="4.8s" repeatCount="indefinite"/>
        <circle cx="8" cy="8" r="8" fill="#fbbf24" stroke="#fef08a" stroke-width="1.4"/>
        <text x="8" y="11.5" text-anchor="middle" font-family="'DejaVu Sans Mono', monospace" font-size="9.5" font-weight="800" fill="#78350f">★</text>
      </g>
    </g>

    <!-- Obstacle 2: Double Glitch Server Spike -->
    <g transform="translate(0, {GROUND_Y - 32})">
      <g transform="translate(860, 0)">
        <animateTransform attributeName="transform" type="translate"
          values="860,0; 158,0; -80,0; 1140,0; 860,0"
          keyTimes="0; 0.78; 0.96; 0.97; 1" dur="4.8s" repeatCount="indefinite"/>
        <rect x="0" y="4" width="10" height="28" rx="2" fill="#a78bfa"/>
        <rect x="2" y="7" width="3" height="20" rx="1" fill="#ddd6fe" opacity="0.65"/>
        <rect x="15" y="0" width="11" height="32" rx="2" fill="#22d3ee"/>
        <rect x="17" y="4" width="3" height="24" rx="1" fill="#cffafe" opacity="0.7"/>
        <rect x="26" y="12" width="8" height="20" rx="2" fill="#a78bfa"/>
      </g>
    </g>

    <!-- Ground shadow under Dino -->
    <ellipse cx="164" cy="{GROUND_Y + 3}" rx="20" ry="3.5" fill="#000000" opacity="0.5"/>

    <!-- Hero Pixel-Art Cyber-Dino (runs & jumps in sync!) -->
    <g transform="translate(140, {GROUND_Y - 46})">
      <g class="dino-jump">
        <g class="dino-bob">
          {dino_svg}
        </g>
      </g>
    </g>

    <!-- Top-Left Arcade HUD Header -->
    <g transform="translate(24, 20)">
      <rect width="268" height="28" rx="14" fill="#050814" fill-opacity="0.78" stroke="#22d3ee" stroke-width="1" stroke-opacity="0.65"/>
      <circle cx="16" cy="14" r="4" fill="#34d399"/>
      <circle class="radar-arc" cx="16" cy="14" r="4" fill="none" stroke="#34d399" stroke-width="1.2"/>
      <text x="28" y="18" font-family="'DejaVu Sans Mono', monospace" font-size="11" font-weight="800" fill="#f8fafc" letter-spacing="0.8">CYBER-DINO // ARCADE</text>
    </g>
    <text x="306" y="38" font-family="'DejaVu Sans Mono', monospace" font-size="10.2" fill="#94a3b8">NO INTERNET? <tspan fill="#f472b6" font-weight="700">NO PROBLEM.</tspan></text>

    <!-- Top-Right Retro Score & Play Pill -->
    <!-- Top-Right Retro Score & Play Pill -->
    <g transform="translate(838, 20)">
      <rect width="238" height="28" rx="14" fill="#050814" fill-opacity="0.82" stroke="#f472b6" stroke-width="1.1" stroke-opacity="0.8"/>
      <text x="16" y="18" font-family="'DejaVu Sans Mono', monospace" font-size="10.5" font-weight="700" fill="#fbbf24">HI 00999</text>
      <line x1="94" y1="7" x2="94" y2="21" stroke="#334155" stroke-width="1"/>
      <text class="blink-txt" x="165" y="18" text-anchor="middle" font-family="'DejaVu Sans Mono', monospace" font-size="10.5" font-weight="800" fill="#22d3ee">PLAY ▶</text>
    </g>

    <!-- Translucent Centered Play Triangle Button (animation keeps running behind it!) -->
    <g transform="translate(550, 140)">
      <circle r="44" fill="none" stroke="#22d3ee" stroke-width="1.5" opacity="0.32">
        <animate attributeName="r" values="36;54" dur="2.2s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0.5;0" dur="2.2s" repeatCount="indefinite"/>
      </circle>
      <circle r="35" fill="#050814" fill-opacity="0.46" stroke="#22d3ee" stroke-width="2" stroke-opacity="0.72"/>
      <path d="M -8 -14 L -8 14 L 16 0 Z" fill="#e0f2fe" fill-opacity="0.82" stroke="#22d3ee" stroke-width="1.2" stroke-linejoin="round"/>
    </g>

    <!-- Bottom Arcade Status Bar -->
    <g transform="translate(24, 246)">
      <text x="0" y="17" font-family="'DejaVu Sans Mono', monospace" font-size="10.2" fill="#94a3b8">
        <tspan fill="#34d399" font-weight="700">[SPACE / TAP]</tspan> JUMP   ·   <tspan fill="#22d3ee" font-weight="700">[↓]</tspan> DUCK   ·   <tspan fill="#f472b6" font-weight="700">[P]</tspan> PAUSE
      </text>
      <text class="blink-txt" x="1052" y="17" text-anchor="end" font-family="'DejaVu Sans Mono', monospace" font-size="10.2" font-weight="700" fill="#34d399">CLICK ▶ TO PLAY FULL GAME ↗</text>
    </g>

    <!-- Angled Cyber HUD Corners -->
    <path d="M 14 38 L 14 16 Q 14 12 18 12 L 40 12" fill="none" stroke="#22d3ee" stroke-width="2" stroke-opacity="0.8"/>
    <path d="M 1060 12 L 1082 12 Q 1086 12 1086 16 L 1086 38" fill="none" stroke="#f472b6" stroke-width="2" stroke-opacity="0.8"/>
    <path d="M 14 242 L 14 264 Q 14 268 18 268 L 40 268" fill="none" stroke="#34d399" stroke-width="2" stroke-opacity="0.8"/>
    <path d="M 1060 268 L 1082 268 Q 1086 268 1086 242" fill="none" stroke="#22d3ee" stroke-width="2" stroke-opacity="0.8"/>
  </g>

  <!-- Outer Frame + Traveling Laser Border -->
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="none" stroke="#24304a" stroke-width="1.6"/>
  <rect class="laser-arc" x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="none" stroke="url(#borderRun)" stroke-width="2.4" stroke-linecap="round"/>
</svg>
"""

with open(OUT, "w", encoding="utf-8") as fh:
    fh.write(svg)
print(f"Wrote {OUT} ({len(svg)} bytes)")
