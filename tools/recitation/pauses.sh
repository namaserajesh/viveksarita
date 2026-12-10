#!/usr/bin/env bash
# The pauses in a recording, as "end duration" lines for align.py --silences.
# Usage: tools/recitation/pauses.sh <recording.ogg> > pauses.txt
set -euo pipefail
ffmpeg -hide_banner -nostats -i "${1:?recording}" -af silencedetect=noise=-35dB:d=0.35 -f null - 2>&1 \
  | grep -o "silence_end: [0-9.]* | silence_duration: [0-9.]*" | awk '{print $2, $5}'
