#!/usr/bin/env python3
"""Compose hero + stats + tech/heatmap + radar/activity + AI agents into ONE seamless
animated cyberpunk dashboard SVG with a continuous nebula & cyber-grid backdrop."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")

# (filename, prefix, y_offset, height, remove_outer_bg)
SECTIONS = [
    ("hero.svg", "hr_", 10, 590, False),
    ("stats-row.svg", "st_", 608, 118, True),
    ("bento-middle.svg", "bm_", 732, 222, True),
    ("activity-analytics.svg", "aa_", 960, 268, True),
    ("radar-activity.svg", "ra_", 1234, 264, True),
    ("ai-agents.svg", "ag_", 1504, 156, True),
]
CANVAS_W = 1100
CANVAS_H = 1676

def namespace_svg(raw: str, prefix: str, strip_bg: bool):
    # Extract width/height/viewBox inner content
    raw = re.sub(r"<\?xml[^>]*\?>", "", raw).strip()
    m = re.search(r"<svg[^>]*>(.*)</svg>\s*$", raw, flags=re.S)
    if not m:
        raise ValueError(f"Invalid SVG for prefix {prefix}")
    inner = m.group(1)

    # Strip the opaque outer #060a14 background rect so cards float on the unified canvas
    if strip_bg:
        inner = re.sub(
            r'<rect\s+width="1100"\s+height="\d+"\s+rx="16"\s+fill="#060a14"\s*/>',
            "",
            inner,
            count=1,
        )

    # Collect all id="..." values and prefix them safely
    ids = set(re.findall(r'\bid="([^"]+)"', inner))
    for old in sorted(ids, key=len, reverse=True):
        new = f"{prefix}{old}"
        inner = inner.replace(f'id="{old}"', f'id="{new}"')
        inner = inner.replace(f"url(#{old})", f"url(#{new})")
        inner = inner.replace(f'href="#{old}"', f'href="#{new}"')

    # Namespace CSS classes and @keyframes inside <style><![CDATA[...]]></style>
    styles = []
    class_map = {}
    keyframe_map = {}

    def extract_style(sm):
        css = sm.group(1)
        for kf in set(re.findall(r"@keyframes\s+([A-Za-z0-9_-]+)", css)):
            keyframe_map[kf] = f"{prefix}{kf}"
        for cl in set(re.findall(r"(?<![A-Za-z0-9_-])\.([A-Za-z][A-Za-z0-9_-]*)", css)):
            class_map[cl] = f"{prefix}{cl}"
        for old, new in sorted(keyframe_map.items(), key=lambda kv: -len(kv[0])):
            css = re.sub(rf"\b{re.escape(old)}\b", new, css)
        for old, new in sorted(class_map.items(), key=lambda kv: -len(kv[0])):
            css = re.sub(rf"\.{re.escape(old)}\b", f".{new}", css)
        styles.append(css.strip())
        return ""

    inner = re.sub(r"<style>\s*<!\[CDATA\[(.*?)\]\]>\s*</style>", extract_style, inner, flags=re.S)

    # Update class="..." references in markup
    if class_map:
        def repl_class(cm):
            names = cm.group(1).split()
            mapped = [class_map.get(n, n) for n in names]
            return f'class="{" ".join(mapped)}"'
        inner = re.sub(r'class="([^"]+)"', repl_class, inner)

    # Pull <defs> out to top-level <defs> for maximum SVG renderer compatibility
    defs_blocks = []
    def extract_defs(dm):
        defs_blocks.append(dm.group(1))
        return ""
    inner = re.sub(r"<defs>(.*?)</defs>", extract_defs, inner, flags=re.S)

    return inner, "\n".join(defs_blocks), "\n".join(styles)

all_defs = []
all_styles = []
section_groups = []

for fn, prefix, yoff, h, strip_bg in SECTIONS:
    path = os.path.join(ASSETS, fn)
    raw = open(path, "r", encoding="utf-8").read()
    body, defs, css = namespace_svg(raw, prefix, strip_bg)
    if defs.strip():
        all_defs.append(f"    <!-- {fn} -->\n{defs}")
    if css.strip():
        all_styles.append(f"/* {fn} */\n{css}")
    if prefix == "hr_":
        # Slightly inset hero horizontally (1076px centered) to align flush with inner cards (x=12..1088)
        scale = 1076.0 / 1100.0
        section_groups.append(
            f'  <!-- {fn} -->\n  <g transform="translate(12, {yoff}) scale({scale:.5f})">\n{body}\n  </g>'
        )
    else:
        section_groups.append(
            f'  <!-- {fn} -->\n  <g transform="translate(0, {yoff})">\n{body}\n  </g>'
        )

# Ambient drifting particles across the unified canvas backdrop
bg_particles = [
    (60, 760, 1.8, "#22d3ee", 13.0, 0.0),
    (210, 920, 1.4, "#818cf8", 14.5, 2.1),
    (380, 1140, 1.9, "#34d399", 12.2, 1.3),
    (560, 810, 1.5, "#22d3ee", 15.0, 3.4),
    (740, 1080, 1.7, "#a78bfa", 13.5, 0.8),
    (910, 960, 1.6, "#34d399", 14.0, 2.7),
    (1040, 1260, 1.9, "#22d3ee", 12.8, 1.9),
    (140, 1280, 1.4, "#818cf8", 13.2, 4.1),
    (640, 1340, 1.6, "#34d399", 11.8, 0.5),
    (990, 710, 1.5, "#a78bfa", 14.2, 3.0),
]
bp_svg = "".join(
    f'<circle cx="{px}" cy="{py}" r="{pr}" fill="{col}" opacity="0">'
    f'<animate attributeName="cy" values="{py};{py-190}" dur="{dur}s" begin="{dly}s" repeatCount="indefinite"/>'
    f'<animate attributeName="opacity" values="0;0.55;0.35;0" keyTimes="0;0.2;0.75;1" dur="{dur}s" begin="{dly}s" repeatCount="indefinite"/>'
    f'</circle>'
    for px, py, pr, col, dur, dly in bg_particles
)

perim = 2 * (CANVAS_W - 2) + 2 * (CANVAS_H - 2)

dashboard = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{CANVAS_W}" height="{CANVAS_H}" viewBox="0 0 {CANVAS_W} {CANVAS_H}">
  <defs>
    <clipPath id="dashClip"><rect x="1" y="1" width="{CANVAS_W-2}" height="{CANVAS_H-2}" rx="20"/></clipPath>
    <linearGradient id="dashBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#040710"/>
      <stop offset="35%" stop-color="#070c1b"/>
      <stop offset="70%" stop-color="#060b18"/>
      <stop offset="100%" stop-color="#040914"/>
    </linearGradient>
    <linearGradient id="dashBorder" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#22d3ee"/>
      <stop offset="50%" stop-color="#818cf8"/>
      <stop offset="100%" stop-color="#34d399"/>
    </linearGradient>
    <radialGradient id="neb1" cx="18%" cy="48%" r="36%">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#22d3ee" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="neb2" cx="84%" cy="62%" r="38%">
      <stop offset="0%" stop-color="#818cf8" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#818cf8" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="neb3" cx="50%" cy="88%" r="40%">
      <stop offset="0%" stop-color="#34d399" stop-opacity="0.13"/>
      <stop offset="100%" stop-color="#34d399" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dashGrid" width="44" height="44" patternUnits="userSpaceOnUse">
      <path d="M 44 0 L 0 0 0 44" fill="none" stroke="#22d3ee" stroke-width="0.65" stroke-opacity="0.065"/>
    </pattern>
{chr(10).join(all_defs)}
  </defs>
  <style><![CDATA[
    .dash-neb {{ animation: dashNeb 7s ease-in-out infinite; }}
    .dash-neb2 {{ animation: dashNeb 9s ease-in-out 2s infinite; }}
    .dash-laser {{ stroke-dasharray: 480 {perim - 480}; animation: dashLaser 11s linear infinite; }}
    @keyframes dashNeb {{ 0%, 100% {{ opacity: 0.65; }} 50% {{ opacity: 1; }} }}
    @keyframes dashLaser {{ from {{ stroke-dashoffset: {perim}; }} to {{ stroke-dashoffset: 0; }} }}
{chr(10).join(all_styles)}
  ]]></style>

  <g clip-path="url(#dashClip)">
    <!-- Continuous Unified Cyberpunk Nebula & Grid Backdrop -->
    <rect width="{CANVAS_W}" height="{CANVAS_H}" fill="url(#dashBg)"/>
    <rect class="dash-neb" width="{CANVAS_W}" height="{CANVAS_H}" fill="url(#neb1)"/>
    <rect class="dash-neb2" width="{CANVAS_W}" height="{CANVAS_H}" fill="url(#neb2)"/>
    <rect class="dash-neb" width="{CANVAS_W}" height="{CANVAS_H}" fill="url(#neb3)"/>
    <rect width="{CANVAS_W}" height="{CANVAS_H}" fill="url(#dashGrid)"/>
    {bp_svg}

    <!-- Stacked Unified Dashboard Panels -->
{chr(10).join(section_groups)}
  </g>

  <!-- Unified Outer Frame + Traveling Laser Border -->
  <rect x="1" y="1" width="{CANVAS_W-2}" height="{CANVAS_H-2}" rx="20" fill="none" stroke="#1e2a45" stroke-width="1.6"/>
  <rect class="dash-laser" x="1" y="1" width="{CANVAS_W-2}" height="{CANVAS_H-2}" rx="20" fill="none" stroke="url(#dashBorder)" stroke-width="2.4" stroke-linecap="round"/>
</svg>
"""

out_path = os.path.join(ASSETS, "dashboard.svg")
with open(out_path, "w", encoding="utf-8") as fh:
    fh.write(dashboard)
print(f"Wrote unified {out_path} ({len(dashboard)} bytes)")
