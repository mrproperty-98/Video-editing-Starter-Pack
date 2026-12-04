#!/usr/bin/env bash
# Overlay sound effects from sfx/<category>/ onto a video at given timestamps.
# Usage: scripts/add-sfx.sh input.mp4 output.mp4 name@seconds[:volume] ...
# Example: scripts/add-sfx.sh in.mp4 out.mp4 vine-boom@2.5 kaching@7:0.8 anime-wow@10.2
set -euo pipefail

if [ $# -lt 3 ]; then
  echo "Usage: $0 input.mp4 output.mp4 name@seconds[:volume] ..." >&2
  echo "Available: $(find "$(dirname "$0")/../sfx" -name '*.mp3' -exec basename {} .mp3 \; | sort | tr '\n' ' ')" >&2
  exit 1
fi

SFX_DIR="$(cd "$(dirname "$0")/../sfx" && pwd)"
in="$1"; out="$2"; shift 2

inputs=(-i "$in")
filters=""
labels=""
i=1
has_audio=$(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$in" | head -n1)

for spec in "$@"; do
  name="${spec%@*}"
  rest="${spec#*@}"
  at="${rest%%:*}"
  vol="1.0"
  [[ "$rest" == *:* ]] && vol="${rest#*:}"
  file="$(find "$SFX_DIR" -name "$name.mp3" | head -n1)"
  [ -n "$file" ] || { echo "Unknown sound: $name" >&2; exit 1; }
  ms=$(awk "BEGIN{printf \"%d\", $at*1000}")
  inputs+=(-i "$file")
  filters+="[$i:a]volume=$vol,adelay=$ms|$ms[s$i];"
  labels+="[s$i]"
  i=$((i+1))
done

n=$((i-1))
if [ -n "$has_audio" ]; then
  filters+="[0:a]$labels amix=inputs=$((n+1)):duration=first:normalize=0[aout]"
else
  filters+="anullsrc=r=44100:cl=stereo[base];[base]$labels amix=inputs=$((n+1)):duration=longest:normalize=0[aout]"
fi

ffmpeg -y "${inputs[@]}" -filter_complex "$filters" \
  -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 192k -shortest "$out"
