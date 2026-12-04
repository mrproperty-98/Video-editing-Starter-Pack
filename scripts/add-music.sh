#!/usr/bin/env bash
# Lay one background-music bed under a video. The bed loops to the video's length, fades in and out,
# and ducks automatically while anyone speaks (sidechain on the video's own audio). The mix is then
# normalised to -14 LUFS / -1.5 dBTP.
#
# Usage: scripts/add-music.sh input.mp4 music.(mp3|wav) output.mp4 [bed_db]
#   bed_db  music level under the voice in dB (default -18; silent videos default to -6)
# Example: scripts/add-music.sh out/voice.mp4 music/track.mp3 out/with-music.mp4
#
# Order in a pipeline: voice/footage -> add-music.sh -> add-sfx.sh -> check (ffmpeg-skill check.py --platform tiktok).
set -euo pipefail

if [ $# -lt 3 ]; then
  echo "Usage: $0 input.mp4 music.mp3 output.mp4 [bed_db]" >&2
  exit 1
fi

in="$1"; music="$2"; out="$3"
[ -f "$in" ] || { echo "No such video: $in" >&2; exit 1; }
[ -f "$music" ] || { echo "No such music file: $music" >&2; exit 1; }

dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
has_audio=$(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$in" | head -n1)
fade_out_at=$(awk "BEGIN{d=$dur-1.5; if (d<0) d=0; printf \"%.3f\", d}")

if [ -n "$has_audio" ]; then
  bed_db="${4:--18}"
  # [v] = original voice/footage audio, [sc] = copy used only as the ducking key.
  filters="[0:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[v][sc];\
[1:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:$dur,volume=${bed_db}dB,\
afade=t=in:st=0:d=0.5,afade=t=out:st=$fade_out_at:d=1.5[m];\
[m][sc]sidechaincompress=threshold=0.02:ratio=6:attack=20:release=450[md];\
[v][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[aout]"
else
  bed_db="${4:--6}"
  filters="[1:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:$dur,volume=${bed_db}dB,\
afade=t=in:st=0:d=0.5,afade=t=out:st=$fade_out_at:d=1.5,loudnorm=I=-14:TP=-1.5:LRA=11[aout]"
fi

ffmpeg -hide_banner -loglevel error -y -i "$in" -stream_loop -1 -i "$music" -filter_complex "$filters" \
  -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 192k -ar 48000 -t "$dur" -movflags +faststart "$out"
echo "wrote $out (music bed ${bed_db} dB, ducked under the voice: $([ -n "$has_audio" ] && echo yes || echo 'no voice'))"
