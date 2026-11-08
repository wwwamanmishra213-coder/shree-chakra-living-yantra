# -*- coding: utf-8 -*-
"""
Build Sacred Master Image (sri_yantra_master.png) with 4 mathematically separated parts:
1. Outer Border: Stationary (Bhupura, 4 Om gates, top & bottom lotuses, cosmic galaxies)
2. Circle Ring: Annular zone (132 <= r <= 214) with continuous 360-degree flowing mantras:
   - Outer Gold Ring: Rigveda Sri Suktam
   - Middle Cyan Ring: Rigveda Gayatri Mantra
   - Inner Crimson Ring: Sri Vidya Beejaksharas (Om Shreem Hreem Kleem Aim Sauh)
3. Lotus: Stationary (8-petal glowing electric cyan lotus + 16-petal gold lotus)
4. Triangles: Stationary (9 Nava Yoni interlocking gold triangles + central solar Bindu)
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 576, 1024
CX, CY = 284, 513
R_INNER = 132 # Boundary between lotus and circle ring
R_OUTER = 214 # Boundary between circle ring and outer Bhupura

SRC_ART = Path(r"C:\Users\wwwam\shree-chakra-living-yantra\sri-yantra.png")
OUT_IMG = Path(r"C:\Users\wwwam\shree-chakra-living-yantra\sri_yantra_master.png")

src = Image.open(SRC_ART).convert("RGBA")

# 1. Base Layer: Outer Border (r > R_OUTER) and Central Core (r < R_INNER)
base = src.copy()
base_d = ImageDraw.Draw(base)

# Clear the annular circular groove where the circle ring will sit
base_d.ellipse([CX - R_OUTER, CY - R_OUTER, CX + R_OUTER, CY + R_OUTER], fill=(10, 4, 16, 255))

# Extract central core (Lotus + Triangles) from original art
mask_core = Image.new("L", (W, H), 0)
ImageDraw.Draw(mask_core).ellipse([CX - R_INNER, CY - R_INNER, CX + R_INNER, CY + R_INNER], fill=255)
mask_core_f = mask_core.filter(ImageFilter.GaussianBlur(1.2))
base.paste(src, mask=mask_core_f)

# 2. Build Continuous 360-Degree Inscribed Circular Mantra Ring
ring_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d_ring = ImageDraw.Draw(ring_layer, "RGBA")

# Background deep cosmic gradient inside ring
for r in range(R_OUTER, R_INNER, -2):
    factor = (r - R_INNER) / float(R_OUTER - R_INNER)
    rc = int(12 + 35 * factor)
    gc = int(5 + 20 * factor)
    bc = int(22 + 45 * factor)
    d_ring.ellipse([CX - r, CY - r, CX + r, CY + r], outline=(rc, gc, bc, 255), width=2)

# Concentric Golden Orbit Lines
d_ring.ellipse([CX - R_OUTER, CY - R_OUTER, CX + R_OUTER, CY + R_OUTER], outline=(255, 215, 60, 255), width=3)
d_ring.ellipse([CX - (R_OUTER - 5), CY - (R_OUTER - 5), CX + (R_OUTER - 5), CY + (R_OUTER - 5)], outline=(255, 170, 30, 200), width=1)
d_ring.ellipse([CX - 188, CY - 188, CX + 188, CY + 188], outline=(56, 189, 248, 160), width=1)
d_ring.ellipse([CX - 162, CY - 162, CX + 162, CY + 162], outline=(244, 63, 94, 160), width=1)
d_ring.ellipse([CX - R_INNER, CY - R_INNER, CX + R_INNER, CY + R_INNER], outline=(255, 215, 60, 255), width=2)

def try_font(size):
    for path in ["C:/Windows/Fonts/NirmalaB.ttf", "C:/Windows/Fonts/Nirmala.ttf", "C:/Windows/Fonts/mangal.ttf"]:
        try:
            return ImageFont.truetype(path, size)
        except:
            pass
    return ImageFont.load_default()

font_outer = try_font(11)
font_mid = try_font(10)
font_inner = try_font(9)

def draw_circular_text(draw, text, cx, cy, radius, font, color, angle_offset_deg=0):
    chars = list(text)
    n = len(chars)
    if n == 0:
        return
    step = 360.0 / n
    for i, ch in enumerate(chars):
        ang_deg = i * step + angle_offset_deg
        ang_rad = math.radians(ang_deg)
        x = cx + radius * math.cos(ang_rad)
        y = cy + radius * math.sin(ang_rad)
        draw.text((x - 4, y - 5), ch, fill=color, font=font)

# Ring A: Outer 360° Sri Suktam (Gold) at r = 200
MANTRA_SUKTAM_FULL = "ॐ हिरण्यवर्णां हरिणीं सुवर्णरजतस्रजाम् चन्द्रां हिरण्मयीं लक्ष्मीं जातवेदो म आवह ॥ ॐ तां म आवह जातवेदो लक्ष्मीमनपगामिनीम् ॥ "
draw_circular_text(d_ring, MANTRA_SUKTAM_FULL, CX, CY, 198, font_outer, (255, 225, 90, 250), -90)

# Ring B: Middle 360° Gayatri Mantra (Cyan) at r = 174
MANTRA_GAYATRI_FULL = "ॐ भूर्भुवः स्वः तत्सवितुर्वरेण्यं भर्गो देवस्य धीमहि धियो यो नः प्रचोदयात् ॥ ॐ भूर्भुवः स्वः ॥ "
draw_circular_text(d_ring, MANTRA_GAYATRI_FULL, CX, CY, 174, font_mid, (56, 215, 255, 240), 90)

# Ring C: Inner 360° Beejaksharas (Crimson) at r = 146
MANTRA_BEEJA_FULL = "ॐ श्रीं ह्रीं क्लीं ऐं सौः ॐ श्रीं ह्रीं क्लीं ऐं सौः ॐ श्रीं ह्रीं क्लीं ऐं सौः ॐ श्रीं ह्रीं क्लीं ऐं सौः "
draw_circular_text(d_ring, MANTRA_BEEJA_FULL, CX, CY, 146, font_inner, (255, 75, 110, 240), -45)

# Glow pass for text and lines
glow_ring = ring_layer.filter(ImageFilter.GaussianBlur(2.0))
ring_composite = Image.alpha_composite(glow_ring, ring_layer)

# Mask the ring layer strictly to R_INNER <= r <= R_OUTER
mask_annular = Image.new("L", (W, H), 0)
d_ann = ImageDraw.Draw(mask_annular)
d_ann.ellipse([CX - R_OUTER, CY - R_OUTER, CX + R_OUTER, CY + R_OUTER], fill=255)
d_ann.ellipse([CX - R_INNER, CY - R_INNER, CX + R_INNER, CY + R_INNER], fill=0)
mask_annular_f = mask_annular.filter(ImageFilter.GaussianBlur(1.0))

# 3. Assemble Complete Master Artwork
master = base.copy()
master.paste(ring_composite, mask=mask_annular_f)
# Re-paste core on top for crisp lotus petal definition
master.paste(src, mask=mask_core_f)

master.save(OUT_IMG)
print(f"Master image generated successfully at: {OUT_IMG}")

# Save isolated circular ring layer for high-speed rotation rendering
ring_only = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ring_only.paste(ring_composite, mask=mask_annular_f)
ring_only.save(Path(r"C:\Users\wwwam\shree-chakra-living-yantra\sri_yantra_ring_layer.png"))
base.save(Path(r"C:\Users\wwwam\shree-chakra-living-yantra\sri_yantra_base_plate.png"))
print("Saved isolated ring layer and base plate!")
