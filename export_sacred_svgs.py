#!/usr/bin/env python3
"""
export_sacred_svgs.py
Exports 10 Master Scalable Vector Graphics (SVG) files for each Avarana of the Shree Chakra.
Enables infinite lossless scaling in Google Slides, Figma, Adobe Illustrator, and Keynote.
"""

import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "svg_export")
os.makedirs(OUTPUT_DIR, exist_ok=True)

AVARANAS_SVG = [
    {
        "filename": "avarana_01_prologue_full.svg",
        "title": "श्री यन्त्र महाचक्रम् • Full Sacred Architecture",
        "active": "all",
        "accent": "#ffd700"
    },
    {
        "filename": "avarana_02_bhupura.svg",
        "title": "त्रैलोक्यमोहन चक्रम् • 3-Tier Earth Citadel",
        "active": "bhupura",
        "accent": "#ff2a6d"
    },
    {
        "filename": "avarana_03_16petals.svg",
        "title": "सर्वाशापरिपूरक चक्रम् • Sixteen-Petal Lotus",
        "active": "16petals",
        "accent": "#00f0ff"
    },
    {
        "filename": "avarana_04_8petals.svg",
        "title": "सर्वसंक्षोभण चक्रम् • Eight-Petal Lotus",
        "active": "8petals",
        "accent": "#05ffa1"
    },
    {
        "filename": "avarana_05_14triangles.svg",
        "title": "सर्वसौभाग्यदायक चक्रम् • Fourteen Triangles",
        "active": "14triangles",
        "accent": "#ffd700"
    },
    {
        "filename": "avarana_06_10outer.svg",
        "title": "सर्वार्थसाधक चक्रम् • Outer Ten Triangles",
        "active": "10outer",
        "accent": "#b026ff"
    },
    {
        "filename": "avarana_07_10inner.svg",
        "title": "सर्वरक्षाकर चक्रम् • Inner Ten Triangles",
        "active": "10inner",
        "accent": "#ff2a6d"
    },
    {
        "filename": "avarana_08_8triangles.svg",
        "title": "सर्वरोगहर चक्रम् • Eight Triangles",
        "active": "8triangles",
        "accent": "#00f0ff"
    },
    {
        "filename": "avarana_09_trikona.svg",
        "title": "सर्वसिद्धिप्रद चक्रम् • Supreme Inverted Trikona",
        "active": "trikona",
        "accent": "#ff2a6d"
    },
    {
        "filename": "avarana_10_bindu.svg",
        "title": "सर्वानन्दमय चक्रम् • Maha Bindu Singularity",
        "active": "bindu",
        "accent": "#ffffff"
    }
]

def generate_svg(item):
    active = item["active"]
    accent = item["accent"]

    # Dim styles
    dim_stroke = "#334155"
    dim_width = "1"
    dim_opacity = "0.22"

    def get_style(layer_name, default_color, default_width, active_width="3.5"):
        if active == "all":
            return f'stroke="{default_color}" stroke-width="{default_width}" opacity="0.85"'
        elif active == layer_name:
            return f'stroke="{accent}" stroke-width="{active_width}" opacity="1.0" filter="url(#glow)"'
        else:
            return f'stroke="{dim_stroke}" stroke-width="{dim_width}" opacity="{dim_opacity}"'

    s_bhu = get_style("bhupura", "#ffd700", "2", "4")
    s_16 = get_style("16petals", "#00f0ff", "1.5", "3.5")
    s_8 = get_style("8petals", "#05ffa1", "1.5", "3.5")
    s_14 = get_style("14triangles", "#ffd700", "2", "4")
    s_10o = get_style("10outer", "#b026ff", "2", "4")
    s_10i = get_style("10inner", "#ff2a6d", "2", "4")
    s_8t = get_style("8triangles", "#00f0ff", "2", "4")
    s_tri = get_style("trikona", "#ff2a6d", "2.5", "4.5")
    
    bindu_fill = "#ffffff" if active in ["all", "bindu"] else "#475569"
    bindu_r = "7" if active == "bindu" else "4.5"
    bindu_filter = 'filter="url(#glow)"' if active == "bindu" else ''

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500" width="100%" height="100%" style="background-color: #030008;">
  <defs>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="4" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
  </defs>

  <!-- Title Metadata -->
  <text x="250" y="32" fill="{accent}" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="bold" text-anchor="middle" letter-spacing="1">{item['title'].upper()}</text>

  <!-- 1. Outer Bhupura Earth Citadel (3 Concentric Squares with 4 Portals) -->
  <g fill="none" {s_bhu}>
    <rect x="40" y="45" width="420" height="420" />
    <rect x="55" y="60" width="390" height="390" />
    <rect x="70" y="75" width="360" height="360" />
    <!-- Gate Openings -->
    <line x1="220" y1="45" x2="280" y2="45" stroke="#030008" stroke-width="6" />
    <line x1="220" y1="465" x2="280" y2="465" stroke="#030008" stroke-width="6" />
    <line x1="40" y1="225" x2="40" y2="285" stroke="#030008" stroke-width="6" />
    <line x1="460" y1="225" x2="460" y2="285" stroke="#030008" stroke-width="6" />
  </g>

  <!-- 2. Concentric Mekhala Rings & 16-Petal Lotus -->
  <circle cx="250" cy="255" r="160" fill="none" {s_16} />
  <circle cx="250" cy="255" r="140" fill="none" {s_16} />
  <g fill="none" {s_16}>
    <!-- 16 Radial Lotus Petals -->
    <circle cx="250" cy="115" r="15" />
    <circle cx="304" cy="126" r="15" />
    <circle cx="349" cy="156" r="15" />
    <circle cx="379" cy="201" r="15" />
    <circle cx="390" cy="255" r="15" />
    <circle cx="379" cy="309" r="15" />
    <circle cx="349" cy="354" r="15" />
    <circle cx="304" cy="384" r="15" />
    <circle cx="250" cy="395" r="15" />
    <circle cx="196" cy="384" r="15" />
    <circle cx="151" cy="354" r="15" />
    <circle cx="121" cy="309" r="15" />
    <circle cx="110" cy="255" r="15" />
    <circle cx="121" cy="201" r="15" />
    <circle cx="151" cy="156" r="15" />
    <circle cx="196" cy="126" r="15" />
  </g>

  <!-- 3. 8-Petal Lotus -->
  <circle cx="250" cy="255" r="115" fill="none" {s_8} />
  <g fill="none" {s_8}>
    <circle cx="250" cy="145" r="18" />
    <circle cx="328" cy="177" r="18" />
    <circle cx="360" cy="255" r="18" />
    <circle cx="328" cy="333" r="18" />
    <circle cx="250" cy="365" r="18" />
    <circle cx="172" cy="333" r="18" />
    <circle cx="140" cy="255" r="18" />
    <circle cx="172" cy="177" r="18" />
  </g>

  <!-- 4. 14 Outer Triangles -->
  <g fill="none" {s_14}>
    <polygon points="250,150 155,325 345,325" />
    <polygon points="250,360 155,185 345,185" />
  </g>

  <!-- 5. 10 Outer Triangles -->
  <g fill="none" {s_10o}>
    <polygon points="250,175 175,305 325,305" />
    <polygon points="250,335 175,205 325,205" />
  </g>

  <!-- 6. 10 Inner Triangles -->
  <g fill="none" {s_10i}>
    <polygon points="250,195 190,290 310,290" />
    <polygon points="250,315 190,220 310,220" />
  </g>

  <!-- 7. 8 Innermost Triangles -->
  <g fill="none" {s_8t}>
    <polygon points="250,210 205,280 295,280" />
    <polygon points="250,300 205,230 295,230" />
  </g>

  <!-- 8. Primary Inverted Shakti Triangle (Trikona) -->
  <polygon points="250,292 212,228 288,228" fill="rgba(255, 42, 109, 0.18)" {s_tri} />

  <!-- 9. Maha Bindu Singularity -->
  <circle cx="250" cy="255" r="{bindu_r}" fill="{bindu_fill}" {bindu_filter} />
  {f'''<circle cx="250" cy="255" r="28" fill="none" stroke="{accent}" stroke-width="1.8" opacity="0.8" stroke-dasharray="3,3" />
  <circle cx="250" cy="255" r="14" fill="none" stroke="#ffd700" stroke-width="1.5" opacity="0.9" />''' if active == "bindu" else ''}

</svg>
"""
    return svg

def main():
    print("Beginning SVG Vector Generation for all 10 Avaranas...")
    for item in AVARANAS_SVG:
        svg_content = generate_svg(item)
        file_path = os.path.join(OUTPUT_DIR, item["filename"])
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(svg_content)
        print(f"Generated Vector SVG: {item['filename']}")
    print(f"All 10 SVGs successfully generated in: {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
