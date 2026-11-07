# Shree Chakra (Sri Yantra) • Living Sacred Geometry & 9:16 Celestial Studio

An interactive WebGL and high-definition animated GIF engine breathing kinetic momentum into authentic 9:16 portrait Vedic sacred geometry.

![Living Sri Yantra](sri_yantra_momentum.gif)

## Overview
- **Aspect Ratio**: 9:16 vertical poster orientation (`576×1024` master art).
- **Sacred Mantras**: Inscribed concentric Devanagari rings:
  1. Inner: `ॐ श्रीं ह्रीं क्लीं ऐं सौः` (Crimson Beejakshara)
  2. Middle: `ॐ भूर्भुवः स्वः तत्सवितुर्वरेण्यं भर्गो देवस्य धीमहि धियो यो नः प्रचोदयात् ॥` (Cyan Gayatri Mantra)
  3. Outer: `ॐ हिरण्यवर्णां हरिणीं सुवर्णरजतस्रजाम् चन्द्रां हिरण्मयीं लक्ष्मीं जातवेदो म आवह ॥` (Golden Sri Suktam)
- **Kinetic WebGL Shaders**:
  - Seamless 3.6-second prana breathing cycle.
  - Multi-harmonic vortex torque (differential rotation of 9 inner triangles and cyan lotus).
  - Shimmering Sanskrit mantra highlights & dynamic 24K gold caustics.
  - 3D elliptical celestial stardust particle cloud.
- **Client-Side Studio**: In-browser GIF generation via localized `gif.js` (zero-CORS dependency).
- **Sound**: Real-time 432 Hz Solfeggio pure sine tone with 4 Hz theta binaural beat.

## Quick Start
To launch the live studio with full hardware acceleration:
```bash
python -m http.server 8000
```
Then navigate to `http://localhost:8000` in your browser.
- Press **F** to enter Fullscreen mode.
- Use the live sliders to adjust Vortex Torque, Prana Breathing Cadence, and Stardust density in real-time.

## Standalone GIF Regeneration
To re-render `sri_yantra_momentum.gif` via Python:
```bash
python render_momentum_gif.py
```
*(Requires `Pillow` and `numpy`)*
