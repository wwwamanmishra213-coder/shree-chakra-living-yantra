# -*- coding: utf-8 -*-
"""
Anatomical 4-Part Mandala Rotation Engine:
1. Outer Border: Fixed / Stationary (Bhupura, 4 Om gates, top/bottom lotuses, galaxies)
2. Circle Ring: ROTATING with inscribed Sanskrit mantras (r_inner=132 to r_outer=214)
3. Lotus: Fixed / Stationary (8-petal cyan lotus + gold petals)
4. Triangles: Fixed / Stationary (9 Nava Yoni interlocking triangles + Mahabindu)
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

W, H = 576, 1024
CX, CY = 284, 513
R_INNER = 132 # Boundary between central lotus and rotating mantra circle
R_OUTER = 214 # Boundary between rotating mantra circle and outer Bhupura
FRAMES_COUNT = 36 # 36 frames = 10 deg/frame, perfectly smooth
FPS = 18

def generate_mandala_circle_gif(src_path: Path, out_path: Path, direction=1):
    print(f"Generating 4-part mandala circle rotation for {src_path.name}...")
    src = Image.open(src_path).convert("RGBA")

    # 1. Annular mask for ONLY the circle ring (R_INNER <= r <= R_OUTER)
    mask_ring = Image.new("L", (W, H), 0)
    d_ring = ImageDraw.Draw(mask_ring)
    d_ring.ellipse([CX - R_OUTER, CY - R_OUTER, CX + R_OUTER, CY + R_OUTER], fill=255)
    d_ring.ellipse([CX - R_INNER, CY - R_INNER, CX + R_INNER, CY + R_INNER], fill=0)
    mask_ring_f = mask_ring.filter(ImageFilter.GaussianBlur(1.2))

    # 2. Extract only the circular mantra ring
    ring_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ring_layer.paste(src, mask=mask_ring_f)

    # 3. Base plate:
    # Outer border (r > R_OUTER) is kept
    # Central lotus & triangles (r < R_INNER) are kept
    # Only the annular groove under the rotating ring is filled with clean cosmic dark
    base = src.copy()
    base_d = ImageDraw.Draw(base)
    base_d.ellipse([CX - R_OUTER, CY - R_OUTER, CX + R_OUTER, CY + R_OUTER], fill=(10, 4, 16, 255))

    # Re-paste the stationary central lotus & triangles core onto base
    mask_core = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask_core).ellipse([CX - R_INNER, CY - R_INNER, CX + R_INNER, CY + R_INNER], fill=255)
    mask_core_f = mask_core.filter(ImageFilter.GaussianBlur(1.2))
    base.paste(src, mask=mask_core_f)

    # Subtle ambient rim glows on the inner and outer boundaries
    rim_mask = Image.new("L", (W, H), 0)
    d_rim = ImageDraw.Draw(rim_mask)
    d_rim.ellipse([CX - R_OUTER, CY - R_OUTER, CX + R_OUTER, CY + R_OUTER], outline=140, width=4)
    d_rim.ellipse([CX - R_INNER, CY - R_INNER, CX + R_INNER, CY + R_INNER], outline=120, width=3)
    rim_mask = rim_mask.filter(ImageFilter.GaussianBlur(3.0))
    rim_glow = Image.new("RGBA", (W, H), (255, 190, 40, 0))
    base.paste(rim_glow, mask=rim_mask)

    frames = []
    angle_step = 360.0 / FRAMES_COUNT

    for f in range(FRAMES_COUNT):
        angle = f * angle_step * direction
        # Rotate ONLY the annular circle ring
        rotated_ring = ring_layer.rotate(angle, resample=Image.BICUBIC, center=(CX, CY))

        # Composite rotated circle ring over the base plate (outer border + stationary lotus & triangles)
        frame = base.copy()
        frame.paste(rotated_ring, mask=rotated_ring.split()[3])

        # Also re-paste core on top to ensure razor-sharp lotus petal tips
        frame.paste(src, mask=mask_core_f)

        frames.append(frame.convert("RGB"))

    # Adaptive palette quantization with Floyd-Steinberg dithering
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
    print(f"Saved {out_path.name} ({size_mb:.2f} MB, {len(frames)} frames)")

if __name__ == "__main__":
    DIR = Path(r"C:\Users\wwwam\shree-chakra-living-yantra")
    # 1. Shree Chakra (only the circle rotates, lotus & triangles stay still)
    generate_mandala_circle_gif(DIR / "sri-yantra.png", DIR / "sri_yantra_momentum.gif", direction=1)
    # 2. Spiral Flower of Life (only the circle rotates)
    generate_mandala_circle_gif(DIR / "flower_of_life.png", DIR / "spiral_flower_of_life_rotation.gif", direction=-1)
    print("Pure circle rotation completed successfully for both mandalas!")
