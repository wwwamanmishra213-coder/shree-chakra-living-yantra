#!/usr/bin/env python3
"""
generate_cinematic_mp4.py
Renders a 180-frame (6-second @ 30fps) cinematic push-in video
of the Shree Chakra Infinite Dimension into a lossless MP4 file
using OpenCV VideoWriter.
"""

import os
import math
import cv2
import numpy as np
from PIL import Image

REPO_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_MP4 = os.path.join(REPO_DIR, "shree_chakra_cinematic_flight.mp4")
BASE_IMAGE_PATH = os.path.join(REPO_DIR, "shree_chakra_infinite_dimension_cinematic.jpg")

if not os.path.exists(BASE_IMAGE_PATH):
    BASE_IMAGE_PATH = os.path.join(REPO_DIR, "shree_chakra_cosmic_masterpiece.jpg")

def render_cinematic_mp4():
    print(f"Loading master source image: {BASE_IMAGE_PATH}")
    src_img = Image.open(BASE_IMAGE_PATH).convert("RGB")
    src_w, src_h = src_img.size

    # Video dimensions: 1080x1080 (Square format optimal for presentations, social, and mobile)
    out_w, out_h = 1080, 1080
    fps = 30
    total_frames = 180  # 6 seconds

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    writer = cv2.VideoWriter(OUTPUT_MP4, fourcc, fps, (out_w, out_h))

    # Pre-generate random stardust particles
    num_particles = 90
    np.random.seed(42)
    p_x = np.random.uniform(0, out_w, num_particles)
    p_y = np.random.uniform(0, out_h, num_particles)
    p_speed = np.random.uniform(1.2, 3.8, num_particles)
    p_size = np.random.uniform(1.5, 4.0, num_particles)
    p_alpha = np.random.uniform(0.3, 0.9, num_particles)

    print(f"Rendering {total_frames} frames to {OUTPUT_MP4} ({out_w}x{out_h} @ {fps}fps)...")

    # Center coords of source
    cx, cy = src_w / 2.0, src_h / 2.0

    for f in range(total_frames):
        t = f / float(total_frames)
        # Smooth cyclical zoom curve: push-in from scale 1.0 to 1.85, then return seamlessly
        # Using cosine bell curve: 1.0 + 0.85 * (1 - cos(2*pi*t)) / 2
        zoom_factor = 1.0 + 0.80 * (0.5 * (1.0 - math.cos(2.0 * math.pi * t)))

        # Opposing slow rotational twist
        rot_angle = math.sin(2.0 * math.pi * t) * 7.5  # +/- 7.5 degrees

        # Crop window based on zoom
        crop_w = src_w / zoom_factor
        crop_h = src_h / zoom_factor

        left = cx - crop_w / 2.0
        top = cy - crop_h / 2.0
        right = cx + crop_w / 2.0
        bottom = cy + crop_h / 2.0

        cropped = src_img.crop((int(left), int(top), int(right), int(bottom)))
        # Rotate cropped region slightly
        if rot_angle != 0:
            rotated = cropped.rotate(rot_angle, resample=Image.BICUBIC, expand=False)
        else:
            rotated = cropped

        # Resize to output resolution
        resized = rotated.resize((out_w, out_h), Image.LANCZOS)
        frame_rgb = np.array(resized)

        # Convert RGB to BGR for OpenCV
        frame_bgr = cv2.cvtColor(frame_rgb, cv2.COLOR_RGB2BGR)

        # Sound-reactive / breathing illumination pulse on central Bindu
        bindu_pulse = 0.5 * (1.0 + math.sin(2.0 * math.pi * t * 3.0))
        glow_radius = int(80 + 35 * bindu_pulse)
        overlay = frame_bgr.copy()
        cv2.circle(overlay, (out_w // 2, out_h // 2), glow_radius, (120, 240, 255), -1)
        cv2.addWeighted(overlay, 0.22 + 0.12 * bindu_pulse, frame_bgr, 0.88, 0, frame_bgr)

        # Core diamond point
        cv2.circle(frame_bgr, (out_w // 2, out_h // 2), int(7 + 3 * bindu_pulse), (255, 255, 255), -1)

        # Draw floating stardust particles
        for i in range(num_particles):
            # Move particle outward radially from center to enhance push-in sensation
            dx = p_x[i] - out_w / 2.0
            dy = p_y[i] - out_h / 2.0
            dist = math.hypot(dx, dy) + 0.001
            p_x[i] += (dx / dist) * p_speed[i]
            p_y[i] += (dy / dist) * p_speed[i]

            # Wrap around boundaries
            if p_x[i] < 0 or p_x[i] >= out_w or p_y[i] < 0 or p_y[i] >= out_h:
                angle = np.random.uniform(0, 2 * math.pi)
                r = np.random.uniform(20, 150)
                p_x[i] = out_w / 2.0 + math.cos(angle) * r
                p_y[i] = out_h / 2.0 + math.sin(angle) * r

            col = (int(100 * p_alpha[i]), int(215 * p_alpha[i]), int(255 * p_alpha[i]))
            cv2.circle(frame_bgr, (int(p_x[i]), int(p_y[i])), int(p_size[i]), col, -1)

        writer.write(frame_bgr)
        if (f + 1) % 45 == 0:
            print(f"Rendered {f + 1}/{total_frames} frames ({(f + 1)/total_frames*100:.0f}%)...")

    writer.release()
    print(f"Successfully generated cinematic MP4 video: {OUTPUT_MP4}")
    print(f"File size: {os.path.getsize(OUTPUT_MP4)} bytes")

if __name__ == "__main__":
    render_cinematic_mp4()
