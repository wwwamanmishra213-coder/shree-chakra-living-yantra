# -*- coding: utf-8 -*-
"""
Generate Master Animated GIFs for all three editions:
1. Master Vedic Chakra (sri_yantra_master.png) -> sri_yantra_momentum.gif
2. AI Sacred Chakra (shree_chakra_ai_master.jpg) -> shree_chakra_ai_rotation.gif
3. Spiral Flower of Life (flower_of_life.png) -> spiral_flower_of_life_rotation.gif

All adhere strictly to the 4-part mandala rule:
- Outer border: Fixed
- Triangles: Fixed
- Lotus: Fixed
- Circle (mantra ring): Rotating cleanly with seamless 360 loop
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

FPS = 18
FRAMES_COUNT = 36 # 10 deg per frame = 360 deg seamless loop

def render_mandala_ring_gif(src_path: Path, out_path: Path, cx: int, cy: int, r_inner: int, r_outer: int, direction=1, target_w=576, target_h=1024):
    print(f"Rendering pure circle rotation for {src_path.name}...")
    src = Image.open(src_path).convert("RGBA")

    # Scale to standard viewport if needed
    if src.size != (target_w, target_h):
        scale_x = target_w / float(src.width)
        scale_y = target_h / float(src.height)
        src = src.resize((target_w, target_h), Image.LANCZOS)
        cx = int(cx * scale_x)
        cy = int(cy * scale_y)
        r_inner = int(r_inner * scale_x)
        r_outer = int(r_outer * scale_x)

    w, h = src.size

    # 1. Annular mask for circle ring
    mask_ring = Image.new("L", (w, h), 0)
    d_ring = ImageDraw.Draw(mask_ring)
    d_ring.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], fill=255)
    d_ring.ellipse([cx - r_inner, cy - r_inner, cx + r_inner, cy + r_inner], fill=0)
    mask_ring_f = mask_ring.filter(ImageFilter.GaussianBlur(1.2))

    # 2. Extract rotating ring
    ring_layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ring_layer.paste(src, mask=mask_ring_f)

    # 3. Base plate:
    base = src.copy()
    base_d = ImageDraw.Draw(base)
    # Fill annular groove with dark space tone
    base_d.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], fill=(10, 4, 16, 255))

    # Mask and paste stationary core (Lotus + Triangles)
    mask_core = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask_core).ellipse([cx - r_inner, cy - r_inner, cx + r_inner, cy + r_inner], fill=255)
    mask_core_f = mask_core.filter(ImageFilter.GaussianBlur(1.2))
    base.paste(src, mask=mask_core_f)

    # Subtle ambient rim glow
    rim_mask = Image.new("L", (w, h), 0)
    d_rim = ImageDraw.Draw(rim_mask)
    d_rim.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], outline=140, width=4)
    d_rim.ellipse([cx - r_inner, cy - r_inner, cx + r_inner, cy + r_inner], outline=120, width=3)
    rim_mask = rim_mask.filter(ImageFilter.GaussianBlur(3.0))
    rim_glow = Image.new("RGBA", (w, h), (255, 190, 40, 0))
    base.paste(rim_glow, mask=rim_mask)

    frames = []
    angle_step = 360.0 / FRAMES_COUNT

    for f in range(FRAMES_COUNT):
        ang = f * angle_step * direction
        # Rotate ONLY the ring
        rot_ring = ring_layer.rotate(ang, resample=Image.BICUBIC, center=(cx, cy))

        # Composite onto base plate
        frame = base.copy()
        frame.paste(rot_ring, mask=rot_ring.split()[3])
        # Re-paste core on top to ensure crisp petal boundaries
        frame.paste(src, mask=mask_core_f)

        frames.append(frame.convert("RGB"))

    # Quantize with adaptive palette and Floyd-Steinberg dithering
    palette_ref = frames[0].convert("P", palette=Image.ADAPTIVE, colors=256)
    pal_frames = [f.quantize(palette=palette_ref, dither=Image.Dither.FLOYDSTEINBERG) for f in frames]

    pal_frames[0].save(
        out_path,
        save_all=True,
        append_images=pal_frames[1:],
        optimize=True,
        duration=int(1000 / FPS),
        loop=0,
        disposal=2
    )
    size_mb = out_path.stat().st_size / (1024 * 1024)
    print(f"Generated {out_path.name} ({size_mb:.2f} MB, {len(frames)} frames)")

if __name__ == "__main__":
    REPO = Path(r"C:\Users\wwwam\shree-chakra-living-yantra")

    # 1. Master Vedic Chakra (continuous 360° mantras, CX=284, CY=513, R_INNER=132, R_OUTER=214)
    render_mandala_ring_gif(
        REPO / "sri_yantra_master.png",
        REPO / "sri_yantra_momentum.gif",
        cx=284, cy=513, r_inner=132, r_outer=214, direction=1
    )

    # 2. AI Sacred Chakra (CX=382, CY=681, R_INNER=258, R_OUTER=330 in 768x1376)
    render_mandala_ring_gif(
        REPO / "shree_chakra_ai_master.jpg",
        REPO / "shree_chakra_ai_rotation.gif",
        cx=382, cy=681, r_inner=258, r_outer=330, direction=1
    )

    # 3. Spiral Flower of Life
    render_mandala_ring_gif(
        REPO / "flower_of_life.png",
        REPO / "spiral_flower_of_life_rotation.gif",
        cx=284, cy=513, r_inner=132, r_outer=214, direction=-1
    )

    print("All 3 master circle rotation GIFs rendered successfully!")
