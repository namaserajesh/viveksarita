"""Cut one clip per verse from a parayana recording, using the spans align.py wrote.

Usage: python3 -I tools/recitation/cut.py <spans.tsv> <recording.ogg> <out-dir> [--format he-aac|aac|opus] [--kbps N]

Each clip runs from a verse's start to its end with PAD seconds either side (whisper's segment edges are tight) and a
short fade, so a clip never starts or stops on a click. Clips are mono: the recording is a voice chat, with nothing in
stereo worth keeping. Each clip is leveled to play back at about -16 LUFS (EBU R128, two-pass loudnorm), so every verse plays at the same volume however the
call it came from was recorded. Default format is HE-AAC at 32 kbps in an .m4a file, which every current browser plays,
Safari included (Rajesh Namase, 2026-12-10: "In the repo, 32 kbps. Prefer to use higher quality audio output.").
The source is the Internet Archive's original Ogg upload; its MP3s are derived from it, so they hold nothing more.
"""
import argparse, json, os, subprocess

PAD = 0.25
FADE = 0.08
# -19 before encoding plays back at about -16 LUFS: HE-AAC decoders rebuild mono as stereo about 3 LU louder
# (measured 2026-12-10 on 1.1: -16.6 in the leveled WAV, -13.7 decoded from 32 kbps HE-AAC, -16.6 from plain AAC).
TARGET = 'I=-19:TP=-2:LRA=11'


def measured(recording, s, e):
    """loudnorm's first pass over the clip's stretch: its loudness, for an exact (linear) second pass."""
    run = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-ss', f'{s:.3f}', '-to', f'{e:.3f}', '-i', recording,
                          '-ac', '1', '-af', f'loudnorm={TARGET}:print_format=json', '-f', 'null', '-'],
                         check=True, capture_output=True, text=True)
    err = run.stderr
    m = json.loads(err[err.rindex('{'): err.rindex('}') + 1])   # the JSON block, then ffmpeg's closing lines
    return (f"loudnorm={TARGET}:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}"
            f":measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}")
FORMATS = {   # name: (encoder args, file extension)
    'he-aac': (['-c:a', 'aac_at', '-profile:a', '4'], 'm4a'),   # 4 = HE-AAC (this ffmpeg takes no name for it)
    'aac': (['-c:a', 'aac_at'], 'm4a'),
    'opus': (['-c:a', 'libopus', '-application', 'voip'], 'opus'),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('spans')
    ap.add_argument('recording')
    ap.add_argument('out')
    ap.add_argument('--format', default='he-aac', choices=FORMATS)
    ap.add_argument('--kbps', type=int, default=32)
    a = ap.parse_args()
    enc, ext = FORMATS[a.format]
    os.makedirs(a.out, exist_ok=True)
    rows = [l.rstrip('\n').split('\t') for l in open(a.spans, encoding='utf-8') if l.strip()]
    for ref, start, end, *_ in rows:
        if not start or not end:
            for e in FORMATS.values():   # never leave an older clip of this verse behind: it would play the wrong audio
                old = os.path.join(a.out, f'{ref}.{e[1]}')
                if os.path.exists(old):
                    os.remove(old)
            print(f'skip {ref}: no span')
            continue
        s, e = max(0.0, float(start) - PAD), float(end) + PAD
        dur = e - s
        fade = f'{measured(a.recording, s, e)},afade=t=in:d={FADE},afade=t=out:st={max(0.0, dur - FADE):.3f}:d={FADE}'
        out = os.path.join(a.out, f'{ref}.{ext}')
        subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-ss', f'{s:.3f}', '-to', f'{e:.3f}',
                        '-i', a.recording, '-ac', '1', '-af', fade, '-ar', '44100', *enc, '-b:a', f'{a.kbps}k',
                        *(['-movflags', '+faststart'] if ext == 'm4a' else []), out], check=True)


if __name__ == '__main__':
    main()
