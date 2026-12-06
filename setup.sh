#!/bin/bash
# One-time setup in a fresh workspace: Python packages, Twemoji icons, Kokoro and Piper voices (fallbacks).
set -e; cd "$(dirname "$0")"
pip install --break-system-packages -q pycairo cairosvg piper-tts kokoro-onnx soundfile openai-whisper "numpy>=2.0.2" scipy
[ -d assets/twemoji ] || (mkdir -p assets && cd assets && git clone --depth 1 --filter=blob:none --sparse https://github.com/jdecked/twemoji.git && cd twemoji && git sparse-checkout set assets/svg)
mkdir -p models && for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -s models/$f ] || curl -fsSL -o models/$f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done
[ -f assets/brand/music_loop.wav ] || python3 brand.py
echo "ready. Keys: put the Google TTS key in ~/.config/kreslene/google_tts_key and the Upload-Post key in ~/.config/kreslene/uploadpost_key"

# 3D inserts for the What-if Shorts (blender3d.py): Blender as a Python module (~300 MB), CPU Cycles
python3 -c 'import bpy' 2>/dev/null || pip install --break-system-packages -q bpy || echo 'bpy install failed: 3D inserts unavailable'
