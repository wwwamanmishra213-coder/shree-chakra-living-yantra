# -*- coding: utf-8 -*-
"""
High-fidelity pure circle rotation GIF generator:
Generates two master GIFs where ONLY the central circle rotates,
while the outer Bhupura, 4 Om gates, top/bottom lotuses and cosmic background stay perfectly still.
  1. sri_yantra_momentum.gif (Authentic Sri Yantra with rotating inner circle + mantras)
  2. spiral_flower_of_life_rotation.gif (Spiral Flower of Life with rotating inner circle + mantras)
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

W, H = 576, 1024
CX, CY = 284, 513
R_CIRCLE = 212
FRAMES_COUNT = 36 # 36 frames = 10 degrees per frame, perfectly smooth
FPS = 18

def generate_circle_gif(src_path: Path, out_path: Path, direction=1):
    print(f"Generating rotating circle GIF for {src_path.name}...")
    src = Image.open(src_path).convert("RGBA")

    # 1. Prepare antialiased circular mask
    mask = Image.new("L", (W, H), 0)
    d_mask = ImageDraw.Draw(mask)
    d_mask.ellipse([CX - R_CIRCLE, CY - R_CIRCLE, CX + R_CIRCLE, CY + R_CIRCLE], fill=255)
    mask_feathered = mask.filter(ImageFilter.GaussianBlur(1.0))

    # 2. Extract circular disk
    circle_disk = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    circle_disk.paste(src, mask=mask_feathered)

    # 3. Clean background base (fill circular aperture with dark ambient background matching Bhupura)
    bg = src.copy()
    bg_d = ImageDraw.Draw(bg)
    bg_d.ellipse([CX - R_CIRCLE, CY - R_CIRCLE, CX + R_CIRCLE, CY + R_CIRCLE], fill=(10, 4, 16, 255))

    # Subtle ambient glow ring on background rim
    glow_mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow_mask).ellipse([CX - R_CIRCLE, CY - R_CIRCLE, CX + R_CIRCLE, CY + R_CIRCLE], outline=180, width=8)
    glow_mask = glow_mask.filter(ImageFilter.GaussianBlur(4.0))
    glow_layer = Image.new("RGBA", (W, H), (255, 180, 40, 0))
    bg.paste(glow_layer, mask=glow_mask)

    frames = []
    angle_step = 360.0 / FRAMES_COUNT

    for f in range(FRAMES_COUNT):
        angle = f * angle_step * direction
        # Rotate circle cleanly around exact center
        rotated_circle = circle_disk.rotate(angle, resample=Image.BICUBIC, center=(CX, CY))

        # Composite rotated circle onto stationary background
        frame = bg.copy()
        frame.paste(rotated_circle, mask=rotated_circle.split()[3])

        # Convert to RGB for GIF quantization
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
    print(f"Saved {out_path.name} ({size_mb:.2f} MB, {len(frames)} frames)")

if __name__ == "__main__":
    DIR = Path(r"C:\Users\wwwam\shree-chakra-living-yantra")
    # 1. Sri Yantra rotating circle GIF
    generate_circle_gif(DIR / "sri-yantra.png", DIR / "sri_yantra_momentum.gif", direction=1)
    # 2. Spiral Flower of Life rotating circle GIF
    generate_circle_gif(DIR / "flower_of_life.png", DIR / "spiral_flower_of_life_rotation.gif", direction=-1)
    print("Both pure circle rotation GIFs successfully created!")
