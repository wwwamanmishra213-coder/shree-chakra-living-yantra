# -*- coding: utf-8 -*-
"""
Render high-fidelity looping animated GIF from user's Sri Yantra artwork.
Applies:
  - Exact center-calibrated polar vortex distortion
  - Seamless 3.6s prana breathing pulsation
  - Dynamic gold/cyan caustic lighting surge
  - Floating celestial stardust sparkles
"""
import math
import random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

SRC_PATH = Path(r"C:\Users\wwwam\.gemini\antigravity\scratch\shree-chakra-living-yantra\sri-yantra.png")
OUT_GIF = Path(r"C:\Users\wwwam\.gemini\antigravity\scratch\shree-chakra-living-yantra\sri_yantra_momentum.gif")
OUT_BRAIN = Path(r"C:\Users\wwwam\.gemini\antigravity\brain\8e6d77ba-078a-472b-b750-1f3fcdefd998\sri_yantra_momentum.gif")

# Optimize dimensions for smooth web playback and fast rendering
BASE_IMG = Image.open(SRC_PATH).convert("RGBA")
# Scale to 432 x 768 (preserves 9:16 aspect ratio perfectly)
W, H = 432, 768
BASE_IMG = BASE_IMG.resize((W, H), Image.LANCZOS)
SRC_ARR = np.array(BASE_IMG, dtype=np.float32)

CX = 284 * (W / 576.0)
CY = 513 * (H / 1024.0)

FRAMES_COUNT = 30
FPS = 15

# Coordinate grid
Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
DX = X - CX
DY = Y - CY
R = np.sqrt(DX * DX + DY * DY)
THETA = np.arctan2(DY, DX)

# Normalized radial masks
CORE_MASK = np.exp(-R / 120.0)[:, :, np.newaxis]
LOTUS_MASK = (np.exp(-np.abs(R - 95.0) / 35.0))[:, :, np.newaxis]
MANTRA_MASK = (np.exp(-np.abs(R - 150.0) / 40.0))[:, :, np.newaxis]

print("Precomputed grids. Generating frames...")

frames = []
for i in range(FRAMES_COUNT):
    t = i / float(FRAMES_COUNT)
    two_pi_t = 2.0 * math.pi * t

    # 1. Prana Breathing
    breath = 0.022 * math.sin(two_pi_t) * np.exp(-R / 250.0)
    r_disp = R * (1.0 - breath)

    # 2. Multi-Harmonic Vortex Torque
    vortex_twist = (
        0.08 * np.sin(R / 22.0 - two_pi_t) * np.exp(-R / 200.0)
        + 0.04 * np.cos(R / 45.0 + two_pi_t * 0.5) * np.exp(-R / 240.0)
    )
    theta_disp = THETA - vortex_twist

    # Reconstruct source coordinates
    src_x = CX + r_disp * np.cos(theta_disp)
    src_y = CY + r_disp * np.sin(theta_disp)

    # Clamp coordinates for safety
    src_x = np.clip(src_x, 0, W - 1.001)
    src_y = np.clip(src_y, 0, H - 1.001)

    # Bilinear interpolation
    x0 = src_x.astype(np.int32)
    x1 = np.minimum(x0 + 1, W - 1)
    y0 = src_y.astype(np.int32)
    y1 = np.minimum(y0 + 1, H - 1)

    wa = ((x1 - src_x) * (y1 - src_y))[:, :, np.newaxis]
    wb = ((x1 - src_x) * (src_y - y0))[:, :, np.newaxis]
    wc = ((src_x - x0) * (y1 - src_y))[:, :, np.newaxis]
    wd = ((src_x - x0) * (src_y - y0))[:, :, np.newaxis]

    sampled = (
        wa * SRC_ARR[y0, x0]
        + wb * SRC_ARR[y1, x0]
        + wc * SRC_ARR[y0, x1]
        + wd * SRC_ARR[y1, x1]
    )

    # 3. Dynamic Chromatic Energy Surges
    pulse_core = (0.5 + 0.5 * math.sin(two_pi_t)) * 45.0
    pulse_cyan = (0.5 + 0.5 * math.cos(two_pi_t)) * 35.0

    # Boost golden core & cyan lotus highlights
    sampled[:, :, 0] += (CORE_MASK[:, :, 0] * pulse_core) # Red
    sampled[:, :, 1] += (CORE_MASK[:, :, 0] * (pulse_core * 0.85) + LOTUS_MASK[:, :, 0] * (pulse_cyan * 0.7)) # Green
    sampled[:, :, 2] += (LOTUS_MASK[:, :, 0] * pulse_cyan) # Blue

    # Mantra ring shimmer
    mantra_shimmer = (0.5 + 0.5 * math.sin(two_pi_t * 2.0)) * 25.0
    sampled[:, :, 0] += MANTRA_MASK[:, :, 0] * mantra_shimmer
    sampled[:, :, 1] += MANTRA_MASK[:, :, 0] * (mantra_shimmer * 0.8)

    sampled = np.clip(sampled, 0, 255).astype(np.uint8)
    frame_img = Image.fromarray(sampled, mode="RGBA")

    # 4. Overlay subtle floating stardust particles
    draw = ImageDraw.Draw(frame_img, "RGBA")
    random.seed(42 + i) # Deterministic stardust flow
    for p in range(50):
        phase = (p * 0.13 + t) % 1.0
        ang = p * 0.5 + phase * math.pi * 2.0
        dist = 30.0 + (p * 4.5) % 240.0
        px = int(CX + math.cos(ang) * dist)
        py = int(CY + math.sin(ang) * dist * (H / float(W)) * 0.6)
        if 0 <= px < W and 0 <= py < H:
            alpha = int(140 + 115 * math.sin(phase * math.pi))
            sz = 1 if p % 3 == 0 else 2
            draw.ellipse([px - sz, py - sz, px + sz, py + sz], fill=(255, 230, 140, alpha))

    frames.append(frame_img.convert("RGB"))

print(f"Generated {len(frames)} frames. Encoding adaptive palette GIF...")
# Use adaptive color quantization with Floyd-Steinberg dithering for silky fidelity
palette_ref = frames[0].convert("P", palette=Image.ADAPTIVE, colors=256)
pal_frames = [f.quantize(palette=palette_ref, dither=Image.Dither.FLOYDSTEINBERG) for f in frames]

pal_frames[0].save(
    OUT_GIF,
    save_all=True,
    append_images=pal_frames[1:],
    optimize=True,
    duration=int(1000 / FPS),
    loop=0,
    disposal=2
)
pal_frames[0].save(
    OUT_BRAIN,
    save_all=True,
    append_images=pal_frames[1:],
    optimize=True,
    duration=int(1000 / FPS),
    loop=0,
    disposal=2
)

size_mb = OUT_GIF.stat().st_size / (1024 * 1024)
print(f"Success! Saved GIF: {OUT_GIF} ({size_mb:.2f} MB)")
