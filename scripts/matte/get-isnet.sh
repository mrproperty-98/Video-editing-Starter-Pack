#!/usr/bin/env bash
# Download the ISNet (general use) ONNX model used by style "Break Phone" (rembg release asset, Apache-2.0).
set -euo pipefail
DIR="${HOME}/.cache/isnet"; F="$DIR/isnet-general-use.onnx"
mkdir -p "$DIR"
[ -s "$F" ] || curl -sL --fail -o "$F" https://github.com/danielgatis/rembg/releases/download/v0.0.0/isnet-general-use.onnx
python3 -I -c "import onnxruntime" 2>/dev/null || pip install -q --break-system-packages onnxruntime scipy
ls -la "$F"
