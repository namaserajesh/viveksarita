"""Cut one clip per verse from a parayana recording, using the spans align.py wrote.

Usage: python3 -I tools/recitation/cut.py <spans.tsv> <recording.ogg> <out-dir> [--format he-aac|aac|opus] [--kbps N]

Each clip runs from a verse's start to its end with PAD seconds either side (whisper's segment edges are tight) and a
short fade, so a clip never starts or stops on a click. Clips are mono: the recording is a voice chat, with nothing in
stereo worth keeping. Default format is HE-AAC in an .m4a file, which every current browser plays, Safari included.
"""
import argparse, os, subprocess

PAD = 0.25
FADE = 0.08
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
            print(f'skip {ref}: no span')
            continue
        s, e = max(0.0, float(start) - PAD), float(end) + PAD
        dur = e - s
        fade = f'afade=t=in:d={FADE},afade=t=out:st={max(0.0, dur - FADE):.3f}:d={FADE}'
        out = os.path.join(a.out, f'{ref}.{ext}')
        subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-ss', f'{s:.3f}', '-to', f'{e:.3f}',
                        '-i', a.recording, '-ac', '1', '-af', fade, *enc, '-b:a', f'{a.kbps}k',
                        *(['-movflags', '+faststart'] if ext == 'm4a' else []), out], check=True)


if __name__ == '__main__':
    main()
