#!/usr/bin/env python3
"""
export_slides_pdf.py
Compiles all 10 master 1920x1080 slide PNGs into a single,
print-ready, ultra-high-resolution 16:9 presentation PDF.
"""

import os
import glob
from PIL import Image

REPO_DIR = os.path.dirname(os.path.abspath(__file__))
SLIDES_DIR = os.path.join(REPO_DIR, "slides_export")
OUTPUT_PDF = os.path.join(REPO_DIR, "shree_chakra_sacred_presentation_1080p.pdf")

def build_pdf():
    pngs = sorted(glob.glob(os.path.join(SLIDES_DIR, "*.png")))
    if not pngs:
        print("Error: No slide PNGs found in slides_export/")
        return

    print(f"Loading {len(pngs)} slide images from {SLIDES_DIR}...")
    imgs = [Image.open(p).convert("RGB") for p in pngs]

    print(f"Compiling into master presentation PDF: {OUTPUT_PDF}...")
    imgs[0].save(OUTPUT_PDF, save_all=True, append_images=imgs[1:], resolution=150.0)
    print(f"Successfully generated PDF: {OUTPUT_PDF}")
    print(f"File size: {os.path.getsize(OUTPUT_PDF)} bytes")

if __name__ == "__main__":
    build_pdf()
