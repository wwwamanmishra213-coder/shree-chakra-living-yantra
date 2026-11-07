# -*- coding: utf-8 -*-
"""
Generate a razor-sharp, hyper-radiant 9:16 Cosmic Spiral Flower of Life artwork:
  - Preserves outer cosmic temple, Bhupura, lotuses and corner galaxies
  - Inside circle: Razor-sharp golden & electric cyan Flower of Life (19 interlocking circles)
  - 6-arm golden Fibonacci logarithmic spirals
  - Glowing inscribed Sanskrit mantras (Sri Suktam)
  - Central solar singularity (Bindu)
"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 576, 1024
CX, CY = 284, 513
R_CIRCLE = 212

# 1. Base image outside circle
base = Image.open(r"C:\Users\wwwam\shree-chakra-living-yantra\sri-yantra.png").convert("RGBA")
mask_outside = Image.new("L", (W, H), 255)
ImageDraw.Draw(mask_outside).ellipse([CX - R_CIRCLE, CY - R_CIRCLE, CX + R_CIRCLE, CY + R_CIRCLE], fill=0)
mask_outside = mask_outside.filter(ImageFilter.GaussianBlur(1.0))

bg = Image.new("RGBA", (W, H), (6, 2, 12, 255))
bg.paste(base, mask=mask_outside)

# 2. Cosmic backdrop inside circle
inner_bg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d_bg = ImageDraw.Draw(inner_bg)
for r in range(R_CIRCLE, 0, -4):
    factor = r / float(R_CIRCLE)
    rc = int(14 + 35 * (1.0 - factor))
    gc = int(6 + 25 * (1.0 - factor))
    bc = int(24 + 65 * (1.0 - factor))
    d_bg.ellipse([CX - r, CY - r, CX + r, CY + r], fill=(rc, gc, bc, 255))

# Subtle blue/gold nebula inside
nebula = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d_neb = ImageDraw.Draw(nebula)
d_neb.ellipse([CX - 150, CY - 150, CX + 150, CY + 150], fill=(56, 189, 248, 60))
d_neb.ellipse([CX - 90, CY - 90, CX + 90, CY + 90], fill=(255, 180, 40, 75))
nebula = nebula.filter(ImageFilter.GaussianBlur(35.0))
inner_bg = Image.alpha_composite(inner_bg, nebula)

# 3. Geometric Lines Layer (Sharp)
lines = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d_lines = ImageDraw.Draw(lines)

# Concentric boundary rings
d_lines.ellipse([CX - R_CIRCLE, CY - R_CIRCLE, CX + R_CIRCLE, CY + R_CIRCLE], outline=(255, 215, 60, 255), width=3)
d_lines.ellipse([CX - (R_CIRCLE - 6), CY - (R_CIRCLE - 6), CX + (R_CIRCLE - 6), CY + (R_CIRCLE - 6)], outline=(255, 170, 30, 220), width=2)
d_lines.ellipse([CX - (R_CIRCLE - 28), CY - (R_CIRCLE - 28), CX + (R_CIRCLE - 28), CY + (R_CIRCLE - 28)], outline=(56, 189, 248, 220), width=2)

# Sanskrit Mantras along outer ring
def try_font(size):
    for path in ["C:/Windows/Fonts/NirmalaB.ttf", "C:/Windows/Fonts/Nirmala.ttf", "C:/Windows/Fonts/mangal.ttf"]:
        try:
            return ImageFont.truetype(path, size)
        except:
            pass
    return ImageFont.load_default()

font_mantra = try_font(12)
font_beeja = try_font(10)

MANTRA_SUKTAM = "ॐ हिरण्यवर्णां हरिणीं सुवर्णरजतस्रजाम् चन्द्रां हिरण्मयीं लक्ष्मीं जातवेदो म आवह ॥"
chars = list(MANTRA_SUKTAM)
n_c = len(chars)
r_m = R_CIRCLE - 17
for idx, ch in enumerate(chars):
    ang = math.radians((idx / float(n_c)) * 360.0 - 90.0)
    tx = CX + r_m * math.cos(ang)
    ty = CY + r_m * math.sin(ang)
    d_lines.text((tx - 5, ty - 6), ch, fill=(255, 235, 120, 255), font=font_mantra)

# 19 Interlocking Circles of the Flower of Life
UNIT_R = 54

# Center circle
d_lines.ellipse([CX - UNIT_R, CY - UNIT_R, CX + UNIT_R, CY + UNIT_R], outline=(255, 240, 140, 240), width=2)

# Ring 1: 6 Circles
for i in range(6):
    ang = i * (math.pi / 3.0)
    ox = CX + UNIT_R * math.cos(ang)
    oy = CY + UNIT_R * math.sin(ang)
    d_lines.ellipse([ox - UNIT_R, oy - UNIT_R, ox + UNIT_R, oy + UNIT_R], outline=(56, 215, 255, 230), width=2)

# Ring 2: 12 Circles
for i in range(6):
    ang1 = i * (math.pi / 3.0)
    ox1 = CX + 2.0 * UNIT_R * math.cos(ang1)
    oy1 = CY + 2.0 * UNIT_R * math.sin(ang1)
    if math.hypot(ox1 - CX, oy1 - CY) <= R_CIRCLE - 25:
        d_lines.ellipse([ox1 - UNIT_R, oy1 - UNIT_R, ox1 + UNIT_R, oy1 + UNIT_R], outline=(255, 215, 60, 220), width=2)

    ang2 = (i + 0.5) * (math.pi / 3.0)
    ox2 = CX + (math.sqrt(3.0) * UNIT_R) * math.cos(ang2)
    oy2 = CY + (math.sqrt(3.0) * UNIT_R) * math.sin(ang2)
    if math.hypot(ox2 - CX, oy2 - CY) <= R_CIRCLE - 25:
        d_lines.ellipse([ox2 - UNIT_R, oy2 - UNIT_R, ox2 + UNIT_R, oy2 + UNIT_R], outline=(244, 63, 94, 220), width=2)

# 6-arm Golden Fibonacci Spirals
for arm in range(6):
    arm_angle = arm * (math.pi / 3.0)
    pts = []
    for deg in range(0, 680, 3):
        rad = math.radians(deg)
        r_sp = 6.0 * math.exp(0.0044 * deg)
        if r_sp > R_CIRCLE - 32:
            break
        px = CX + r_sp * math.cos(rad + arm_angle)
        py = CY + r_sp * math.sin(rad + arm_angle)
        pts.append((px, py))
    if len(pts) > 2:
        col = (255, 240, 140, 240) if arm % 2 == 0 else (56, 230, 255, 240)
        d_lines.line(pts, fill=col, width=2)

# Central Sun Singularity (Bindu)
for gr in range(40, 0, -2):
    alpha = int(255 * (1.0 - gr / 40.0) * 0.45)
    d_lines.ellipse([CX - gr, CY - gr, CX + gr, CY + gr], fill=(255, 215, 60, alpha))
for gr in range(12, 0, -2):
    alpha = int(255 * (1.0 - gr / 12.0))
    d_lines.ellipse([CX - gr, CY - gr, CX + gr, CY + gr], fill=(255, 255, 255, alpha))

# 4. Soft Optical Glow behind sharp lines
glow = lines.filter(ImageFilter.GaussianBlur(3.5))

# 5. Composite everything: bg -> inner_bg -> glow -> sharp lines
final_fol = Image.alpha_composite(bg, inner_bg)
final_fol = Image.alpha_composite(final_fol, glow)
final_fol = Image.alpha_composite(final_fol, lines)

final_fol.save(r"C:\Users\wwwam\shree-chakra-living-yantra\flower_of_life.png")
print("Razor-sharp flower_of_life.png generated successfully!")
