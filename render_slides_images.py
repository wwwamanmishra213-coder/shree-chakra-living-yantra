#!/usr/bin/env python3
"""
render_slides_images.py
Generates 10 Master High-Resolution (1920x1080) 16:9 Widescreen Slides
for the Shree Chakra Nava-Avarana Sacred Geometry Presentation.
Ready for direct drag-and-drop into Google Slides, Keynote, and PowerPoint.
"""

import os
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "slides_export")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Fonts
FONT_DEV_PATH = r"C:\Windows\Fonts\mangal.ttf"
FONT_SANS_PATH = r"C:\Windows\Fonts\segoeui.ttf"
FONT_BOLD_PATH = r"C:\Windows\Fonts\segoeuib.ttf"

def get_fonts():
    try:
        font_dev_large = ImageFont.truetype(FONT_DEV_PATH, 54)
        font_dev_med = ImageFont.truetype(FONT_DEV_PATH, 30)
        font_dev_quote = ImageFont.truetype(FONT_DEV_PATH, 24)
        font_sans_title = ImageFont.truetype(FONT_BOLD_PATH, 32)
        font_sans_meta = ImageFont.truetype(FONT_BOLD_PATH, 19)
        font_sans_body = ImageFont.truetype(FONT_SANS_PATH, 20)
        font_sans_small = ImageFont.truetype(FONT_SANS_PATH, 16)
        return {
            "dev_lg": font_dev_large,
            "dev_md": font_dev_med,
            "dev_quote": font_dev_quote,
            "sans_title": font_sans_title,
            "sans_meta": font_sans_meta,
            "sans_body": font_sans_body,
            "sans_small": font_sans_small,
        }
    except Exception as e:
        print(f"Font loading fallback: {e}")
        f = ImageFont.load_default()
        return {k: f for k in ["dev_lg", "dev_md", "dev_quote", "sans_title", "sans_meta", "sans_body", "sans_small"]}

SLIDES_DATA = [
    {
        "slide_num": 1,
        "sub_header": "PROLOGUE • SACRED COSMOLOGY & SINGULARITY",
        "title_sanskrit": "श्री यन्त्रम् : द इन्फिनिट डायमेन्शन",
        "title_english": "SHREE CHAKRA: MULTI-DIMENSIONAL VORTEX",
        "specs": [
            ("Architectural Form", "Nava-Yoni Meru Prasthana"),
            ("Total Geometry", "43 Triangles • 2 Lotus Rings • 1 Bindu"),
            ("Presiding Goddess", "महात्रिपुरसुन्दरी (Tripura Sundari)"),
            ("Golden Mean", "Φ = 1.6180339887 (Sacred Ratio)")
        ],
        "desc": (
            "The Sri Yantra is an authentic topological projection of cosmic consciousness. "
            "It embodies nine interlocking primary triangles (4 Shiva ascending, 5 Shakti descending) "
            "intersecting to formulate forty-three sub-triangles, forty-four corners, and nine sacred enclosures (Avaranas)."
        ),
        "mantra": "चतुर्भिः शिवचक्रैश्च शक्तिचक्रैश्च पञ्चभिः । नवचक्रैश्च संसिद्धं श्रीचक्रं शिवयोर्वपुः ॥",
        "theme_color": (255, 215, 0),
        "active_layer": "all"
    },
    {
        "slide_num": 2,
        "sub_header": "AVARANA 1 • EARTH ELEMENT (पृथिवी तत्त्वम्)",
        "title_sanskrit": "त्रैलोक्यमोहन चक्रम्",
        "title_english": "THE THREE-TIERED EARTH CITADEL (BHUPURA)",
        "specs": [
            ("Presiding Yogini", "प्रकट योगिनी (Prakata Yogini)"),
            ("Presiding Deity", "त्रिपुरा (Tripura Devi)"),
            ("Cosmic Body Seat", "Muladhara Chakra (Root Lotus)"),
            ("Governing Deities", "10 Siddhis • 8 Matrikas • 10 Mudras")
        ],
        "desc": (
            "The monumental outer square citadel (Bhupura) consists of three stepped concentric perimeter lines "
            "with four cardinal portals. It anchors metaphysical geometry into material space, warding off discord "
            "and establishing an unshakeable ground for transcendent realization."
        ),
        "mantra": "अणिमादि सिद्धिसमेतायै प्रकटयोगिनी परिवारितायै श्रीत्रिपुरामहादेव्यै नमः ।",
        "theme_color": (255, 42, 109),
        "active_layer": "bhupura"
    },
    {
        "slide_num": 3,
        "sub_header": "AVARANA 2 • WATER ELEMENT (जल तत्त्वम्)",
        "title_sanskrit": "सर्वाशापरिपूरक चक्रम्",
        "title_english": "THE SIXTEEN-PETALED LOTUS (SHODASHA DALA)",
        "specs": [
            ("Presiding Yogini", "गुप्त योगिनी (Gupta Yogini)"),
            ("Presiding Deity", "त्रिपुरेशी (Tripureshi Devi)"),
            ("Cosmic Body Seat", "Svadhisthana Chakra (Sacral Center)"),
            ("Esoteric Principle", "Purification & Sublimation of Desires")
        ],
        "desc": (
            "The sixteen lotus petals symbolize the sixteen Kalas of the waxing Moon and the sensory faculties "
            "(five senses, five action organs, five elements, and the inner mind). Lower worldly cravings are "
            "cleansed and sublimated into one-pointed spiritual aspiration."
        ),
        "mantra": "कामाकर्षिण्यादि षोडश शक्तिसहितायै गुप्तयोगिनी परिवारितायै त्रिपुरेश्यै नमः ।",
        "theme_color": (0, 240, 255),
        "active_layer": "16petals"
    },
    {
        "slide_num": 4,
        "sub_header": "AVARANA 3 • FIRE ELEMENT (अग्नि तत्त्वम्)",
        "title_sanskrit": "सर्वसंक्षोभण चक्रम्",
        "title_english": "THE EIGHT-PETALED LOTUS (ASHTA DALA PADMA)",
        "specs": [
            ("Presiding Yogini", "गुप्ततर योगिनी (Guptatara Yogini)"),
            ("Presiding Deity", "त्रिपुरसुन्दरी (Tripura Sundari)"),
            ("Cosmic Body Seat", "Manipura Chakra (Solar Plexus)"),
            ("Inner Alchemy", "Ignition of Kundalini Fire")
        ],
        "desc": (
            "The inner eight petals awaken the primordial spiritual fire (Jatharagni and Kundalini). Governed by "
            "the eight Ananga Shaktis, this enclosure incinerates psychological lethargy (Tamas) and opens the gateway "
            "to luminous spiritual discernment (Buddhi)."
        ),
        "mantra": "अनङ्गकुसुमादि अष्टशक्तिसहितायै गुप्ततरयोगिनी परिवारितायै त्रिपुरसुन्दर्यै नमः ।",
        "theme_color": (5, 255, 161),
        "active_layer": "8petals"
    },
    {
        "slide_num": 5,
        "sub_header": "AVARANA 4 • AIR ELEMENT (वायु तत्त्वम्)",
        "title_sanskrit": "सर्वसौभाग्यदायक चक्रम्",
        "title_english": "THE FOURTEEN TRIANGLES (CHATURDASHA KONA)",
        "specs": [
            ("Presiding Yogini", "सम्प्रदाय योगिनी (Sampradaya Yogini)"),
            ("Presiding Deity", "त्रिपुरवासिनी (Tripura Vasini)"),
            ("Cosmic Body Seat", "Anahata Chakra (Spiritual Heart)"),
            ("Anatomical Flow", "14 Principal Energy Nadis")
        ],
        "desc": (
            "Crossing into the crystalline triangular core! The fourteen outer triangles correspond to the fourteen "
            "major energetic channels (Nadis) coursing through the subtle human spine. It confers all spiritual "
            "auspiciousness, balancing vital life forces in the spiritual heart."
        ),
        "mantra": "सर्वसंक्षोभिण्यादि चतुर्दश शक्तिसहितायै सम्प्रदाययोगिनी परिवारितायै त्रिपुरवासिन्यै नमः ।",
        "theme_color": (255, 215, 0),
        "active_layer": "14triangles"
    },
    {
        "slide_num": 6,
        "sub_header": "AVARANA 5 • ETHER ELEMENT (आकाश तत्त्वम्)",
        "title_sanskrit": "सर्वार्थसाधक चक्रम्",
        "title_english": "THE OUTER TEN TRIANGLES (BAHIR DASHA KONA)",
        "specs": [
            ("Presiding Yogini", "कुलोत्तीर्ण योगिनी (Kulottirna Yogini)"),
            ("Presiding Deity", "त्रिपुराश्री (Tripura Shri)"),
            ("Cosmic Body Seat", "Vishuddha Chakra (Throat Center)"),
            ("Energetic Governance", "10 Pranas (5 Major + 5 Minor Breaths)")
        ],
        "desc": (
            "The outer ten triangles govern the ten life-breaths (Prana, Apana, Vyana, Samana, Udana, etc.). "
            "Known as the Grantor of All Attainments, here spiritual intentionality crystallizes into concrete "
            "manifestation and effortless mastery over life."
        ),
        "mantra": "सर्वसिद्धिप्रदादि दशशक्तिसहितायै कुलोत्तीर्णयोगिनी परिवारितायै त्रिपुराश्रियै नमः ।",
        "theme_color": (176, 38, 255),
        "active_layer": "10outer"
    },
    {
        "slide_num": 7,
        "sub_header": "AVARANA 6 • MIND ELEMENT (मनस् तत्त्वम्)",
        "title_sanskrit": "सर्वरक्षाकर चक्रम्",
        "title_english": "THE INNER TEN TRIANGLES (ANTAR DASHA KONA)",
        "specs": [
            ("Presiding Yogini", "निगर्भ योगिनी (Nigarbha Yogini)"),
            ("Presiding Deity", "त्रिपुरमालिनी (Tripura Malini)"),
            ("Cosmic Body Seat", "Ajna Chakra (Third Eye)"),
            ("Spiritual Shield", "Absolute Psychic Armor")
        ],
        "desc": (
            "The ten inner triangles represent the ten fires of cognitive clarity and sensory digestion. Known as "
            "the Supreme Protective Enclosure, it dissolves existential anxiety, dispels illusion, and wraps the "
            "awakened practitioner in an impenetrable field of spiritual grace."
        ),
        "mantra": "सर्वज्ञादि दशशक्तिसहितायै निगर्भयोगिनी परिवारितायै त्रिपुरमालिन्यै नमः ।",
        "theme_color": (255, 42, 109),
        "active_layer": "10inner"
    },
    {
        "slide_num": 8,
        "sub_header": "AVARANA 7 • INTELLECT (बुद्धि तत्त्वम्)",
        "title_sanskrit": "सर्वरोगहर चक्रम्",
        "title_english": "THE EIGHT TRIANGLES (ASHTA KONA)",
        "specs": [
            ("Presiding Yogini", "रहस्य योगिनी (Rahasya Yogini)"),
            ("Presiding Deity", "त्रिपुरासिद्धा (Tripura Siddha)"),
            ("Celestial Council", "8 Vagdevatas (Goddesses of Speech)"),
            ("Healing Scope", "Eradication of Dualistic Affliction")
        ],
        "desc": (
            "The eight innermost triangles eradicate all cosmic and psychological disease (Roga), primarily the delusion "
            "of separation. Governed by the eight Vagdevatas who first uttered the holy Lalita Sahasranama, it transmutes "
            "sound into non-dual illumination."
        ),
        "mantra": "वशिन्यादि अष्टवाग्देवतासहितायै रहस्ययोगिनी परिवारितायै त्रिपुरासिद्धायै नमः ।",
        "theme_color": (0, 240, 255),
        "active_layer": "8triangles"
    },
    {
        "slide_num": 9,
        "sub_header": "AVARANA 8 • EGO SUBLIMATION (अहङ्कार तत्त्वम्)",
        "title_sanskrit": "सर्वसिद्धिप्रद चक्रम्",
        "title_english": "THE SUPREME SHAKTI TRIANGLE (TRIKONA)",
        "specs": [
            ("Presiding Yogini", "अतिरहस्य योगिनी (Ati-Rahasya Yogini)"),
            ("Presiding Deity", "त्रिपुराम्बा (Tripuramba)"),
            ("Triad Goddesses", "Kameshvari • Vajreshvari • Bhagamalini"),
            ("Triune Powers", "Iccha (Will) • Jnana (Knowledge) • Kriya (Action)")
        ],
        "desc": (
            "The primary inverted equilateral triangle cradles the cosmic Bindu. Its three points embody the three sacred "
            "fires, the three states of consciousness, and the cosmic powers of Will, Knowledge, and Action. All duality "
            "merges into primordial Shakti."
        ),
        "mantra": "कामेश्वरी वज्रेश्वरी भगमालिनी सहितायै अतिरहस्ययोगिनी परिवारितायै त्रिपुरामहाम्बायै नमः ।",
        "theme_color": (255, 42, 109),
        "active_layer": "trikona"
    },
    {
        "slide_num": 10,
        "sub_header": "AVARANA 9 • APEX SINGULARITY (परम सामरस्यम्)",
        "title_sanskrit": "सर्वानन्दमय चक्रम्",
        "title_english": "THE COSMIC SINGULARITY (MAHA BINDU)",
        "specs": [
            ("Presiding Yogini", "परावररहस्य योगिनी (Parapara Rahasya)"),
            ("Supreme Sovereign", "श्री ललिता महात्रिपुरसुन्दरी"),
            ("Cosmic Body Seat", "Sahasrara (Thousand-Petaled Crown)"),
            ("Transcendental State", "Pure Ananda (Unconditional Bliss)")
        ],
        "desc": (
            "The central Bindu is the dimensionless zero-point singularity from which the entire cosmic structure "
            "emanates and into which all creation returns. Here, Shiva and Shakti exist in eternal, indivisible, "
            "non-dual union — the Infinite Dimension."
        ),
        "mantra": "श्री ललिता महात्रिपुरसुन्दरी पराभट्टारिका सहितायै सर्वानन्दमय चक्रेश्वर्यै नमः ।",
        "theme_color": (255, 255, 255),
        "active_layer": "bindu"
    }
]

def draw_sacred_diagram(draw, cx, cy, size, active_layer, theme_color):
    """Draws layered sacred geometry vector on the left side of the slide."""
    r = size // 2
    gold = (255, 215, 0, 220)
    dim = (70, 60, 90, 80)
    active = (*theme_color, 255)

    # 1. Bhupura (Outer 3 squares)
    c_bhu = active if active_layer in ["all", "bhupura"] else dim
    w_bhu = 4 if active_layer == "bhupura" else 2
    for s in [r * 0.95, r * 0.88, r * 0.81]:
        draw.rectangle([cx - s, cy - s, cx + s, cy + s], outline=c_bhu, width=w_bhu)

    # 2. Concentric circles & 16-Petal Lotus
    c_16 = active if active_layer in ["all", "16petals"] else dim
    w_16 = 3 if active_layer == "16petals" else 1
    r_16 = r * 0.72
    draw.ellipse([cx - r_16, cy - r_16, cx + r_16, cy + r_16], outline=c_16, width=w_16)
    # Petal dots
    for i in range(16):
        ang = i * (2 * math.pi / 16)
        px = cx + (r_16 * 0.92) * math.cos(ang)
        py = cy + (r_16 * 0.92) * math.sin(ang)
        draw.ellipse([px - 8, py - 8, px + 8, py + 8], outline=c_16, width=2)

    # 3. 8-Petal Lotus
    c_8 = active if active_layer in ["all", "8petals"] else dim
    w_8 = 3 if active_layer == "8petals" else 1
    r_8 = r * 0.55
    draw.ellipse([cx - r_8, cy - r_8, cx + r_8, cy + r_8], outline=c_8, width=w_8)
    for i in range(8):
        ang = i * (2 * math.pi / 8)
        px = cx + (r_8 * 0.88) * math.cos(ang)
        py = cy + (r_8 * 0.88) * math.sin(ang)
        draw.ellipse([px - 10, py - 10, px + 10, py + 10], outline=c_8, width=2)

    # 4. 14 Outer Triangles
    c_14 = active if active_layer in ["all", "14triangles"] else dim
    w_14 = 3 if active_layer == "14triangles" else 1
    t14_pts = [
        [(cx, cy - r * 0.46), (cx - r * 0.42, cy + r * 0.28), (cx + r * 0.42, cy + r * 0.28)],
        [(cx, cy + r * 0.46), (cx - r * 0.42, cy - r * 0.28), (cx + r * 0.42, cy - r * 0.28)]
    ]
    for pts in t14_pts:
        draw.polygon(pts, outline=c_14, width=w_14)

    # 5. 10 Outer Triangles
    c_10o = active if active_layer in ["all", "10outer"] else dim
    w_10o = 3 if active_layer == "10outer" else 1
    draw.polygon([(cx, cy - r * 0.38), (cx - r * 0.34, cy + r * 0.22), (cx + r * 0.34, cy + r * 0.22)], outline=c_10o, width=w_10o)
    draw.polygon([(cx, cy + r * 0.38), (cx - r * 0.34, cy - r * 0.22), (cx + r * 0.34, cy - r * 0.22)], outline=c_10o, width=w_10o)

    # 6. 10 Inner Triangles
    c_10i = active if active_layer in ["all", "10inner"] else dim
    w_10i = 3 if active_layer == "10inner" else 1
    draw.polygon([(cx, cy - r * 0.30), (cx - r * 0.26, cy + r * 0.16), (cx + r * 0.26, cy + r * 0.16)], outline=c_10i, width=w_10i)
    draw.polygon([(cx, cy + r * 0.30), (cx - r * 0.26, cy - r * 0.16), (cx + r * 0.26, cy - r * 0.16)], outline=c_10i, width=w_10i)

    # 7. 8 Triangles
    c_8t = active if active_layer in ["all", "8triangles"] else dim
    w_8t = 3 if active_layer == "8triangles" else 1
    draw.polygon([(cx, cy - r * 0.22), (cx - r * 0.20, cy + r * 0.12), (cx + r * 0.20, cy + r * 0.12)], outline=c_8t, width=w_8t)
    draw.polygon([(cx, cy + r * 0.22), (cx - r * 0.20, cy - r * 0.12), (cx + r * 0.20, cy - r * 0.12)], outline=c_8t, width=w_8t)

    # 8. Primary Inverted Triangle (Trikona)
    c_tri = active if active_layer in ["all", "trikona"] else dim
    w_tri = 4 if active_layer == "trikona" else 2
    draw.polygon([(cx, cy + r * 0.16), (cx - r * 0.14, cy - r * 0.10), (cx + r * 0.14, cy - r * 0.10)], outline=c_tri, width=w_tri)

    # 9. Bindu Singularity
    c_bin = active if active_layer in ["all", "bindu"] else (255, 255, 255, 200)
    r_bin = 16 if active_layer == "bindu" else 6
    if active_layer == "bindu":
        # Draw luminous outer rings
        draw.ellipse([cx - 45, cy - 45, cx + 45, cy + 45], outline=(0, 240, 255, 180), width=2)
        draw.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], outline=(255, 215, 0, 220), width=3)
    draw.ellipse([cx - r_bin, cy - r_bin, cx + r_bin, cy + r_bin], fill=c_bin)

def render_slide(slide_info, fonts):
    w, h = 1920, 1080
    im = Image.new("RGBA", (w, h), (4, 2, 10, 255))
    draw = ImageDraw.Draw(im)

    # Cosmic gradient overlay
    for y in range(h):
        factor = y / float(h)
        r = int(5 + 15 * factor)
        g = int(2 + 6 * factor)
        b = int(12 + 25 * factor)
        draw.line([(0, y), (w, y)], fill=(r, g, b, 255))

    # Outer decorative frame
    draw.rectangle([25, 25, w - 25, h - 25], outline=(255, 215, 0, 70), width=1)
    draw.rectangle([35, 35, w - 35, h - 35], outline=(255, 215, 0, 160), width=2)
    draw.rectangle([42, 42, w - 42, h - 42], outline=(0, 240, 255, 80), width=1)

    # Left Column: Sacred Geometry Diagram Center
    left_cx = 440
    left_cy = 540
    left_size = 720
    # Subtle radial backing
    draw.ellipse([left_cx - 370, left_cy - 370, left_cx + 370, left_cy + 370], fill=(20, 10, 38, 140), outline=(255, 215, 0, 50), width=1)
    draw_sacred_diagram(draw, left_cx, left_cy, left_size, slide_info["active_layer"], slide_info["theme_color"])

    # Left Column bottom label
    label_text = f"AVARANA BLUEPRINT • {slide_info['active_layer'].upper()}"
    draw.text((left_cx, 940), label_text, font=fonts["sans_small"], fill=(200, 215, 240, 200), anchor="mm")

    # Divider Line between columns
    draw.line([(860, 60), (860, 1020)], fill=(255, 215, 0, 80), width=2)

    # Right Column: Content Architecture
    rx = 910
    
    # Sub-header meta tag
    draw.text((rx, 75), slide_info["sub_header"], font=fonts["sans_meta"], fill=slide_info["theme_color"])
    
    # Slide Number pill (top right)
    slide_pill = f"SLIDE {slide_info['slide_num']:02d} / 10"
    draw.rectangle([w - 240, 68, w - 60, 108], fill=(25, 12, 48, 220), outline=(255, 215, 0, 140), width=1)
    draw.text((w - 150, 88), slide_pill, font=fonts["sans_meta"], fill=(255, 215, 0, 255), anchor="mm")

    # Devanagari Title
    draw.text((rx, 125), slide_info["title_sanskrit"], font=fonts["dev_lg"], fill=(255, 255, 255, 255))

    # English Architectural Title
    draw.text((rx, 225), slide_info["title_english"], font=fonts["sans_title"], fill=(255, 240, 130, 255))

    # 4-Cell Spec Grid
    grid_y = 295
    col_w = 460
    row_h = 75
    for idx, (label, val) in enumerate(slide_info["specs"]):
        c_x = rx + (idx % 2) * (col_w + 20)
        c_y = grid_y + (idx // 2) * (row_h + 14)
        # Card background
        draw.rectangle([c_x, c_y, c_x + col_w, c_y + row_h], fill=(20, 10, 38, 200), outline=(255, 215, 0, 90), width=1)
        # Spec Label
        draw.text((c_x + 16, c_y + 12), label.upper(), font=fonts["sans_small"], fill=(160, 175, 200, 255))
        # Spec Value
        val_font = fonts["dev_md"] if any(ord(ch) > 127 for ch in val) else fonts["sans_meta"]
        draw.text((c_x + 16, c_y + 36), val, font=val_font, fill=(255, 255, 255, 255))

    # Esoteric Description (with auto word wrap)
    desc_y = 490
    words = slide_info["desc"].split()
    lines = []
    cur_line = []
    for word in words:
        cur_line.append(word)
        test_line = " ".join(cur_line)
        bbox = draw.textbbox((0, 0), test_line, font=fonts["sans_body"])
        if bbox[2] - bbox[0] > 910:
            cur_line.pop()
            lines.append(" ".join(cur_line))
            cur_line = [word]
    if cur_line:
        lines.append(" ".join(cur_line))

    for line in lines:
        draw.text((rx, desc_y), line, font=fonts["sans_body"], fill=(220, 228, 240, 255))
        desc_y += 32

    # Sacred Verse Box
    box_y = max(desc_y + 25, 710)
    draw.rectangle([rx, box_y, w - 75, box_y + 160], fill=(28, 14, 52, 230), outline=slide_info["theme_color"], width=2)
    # Left accent bar
    draw.rectangle([rx, box_y, rx + 8, box_y + 160], fill=slide_info["theme_color"])
    draw.text((rx + 25, box_y + 20), "मूलमन्त्रः एवं तान्त्रिक प्रमाणम् (SACRED SUTRA)", font=fonts["sans_small"], fill=slide_info["theme_color"])
    draw.text((rx + 25, box_y + 60), slide_info["mantra"], font=fonts["dev_quote"], fill=(255, 255, 255, 255))
    draw.text((rx + 25, box_y + 115), "— योगिनीहृदयतन्त्रम् एवं ललितासहस्रनामस्तोत्रम् (Yogini Hridaya & Lalita Sahasranama)", font=fonts["sans_small"], fill=(180, 190, 210, 230))

    # Bottom Footer Attribution
    footer_text = "SHREE CHAKRA: THE INFINITE DIMENSION • HIGH-PRECISION NAVA-AVARANA ARCHITECTURE • GOOGLE SLIDES READY (16:9)"
    draw.text((rx, 1000), footer_text, font=fonts["sans_small"], fill=(130, 145, 175, 200))

    return im

def main():
    fonts = get_fonts()
    print("Beginning generation of 10 Master 16:9 Widescreen Slides...")
    for item in SLIDES_DATA:
        s_num = item["slide_num"]
        out_name = f"slide_{s_num:02d}_{item['active_layer']}.png"
        out_path = os.path.join(OUTPUT_DIR, out_name)
        img = render_slide(item, fonts)
        # Convert to RGB and save PNG
        img.convert("RGB").save(out_path, quality=95)
        print(f"Generated Slide {s_num:02d} -> {out_name} ({img.size[0]}x{img.size[1]})")

    print(f"All 10 slides successfully generated in: {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
