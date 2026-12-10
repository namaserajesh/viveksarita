"""Check cut clips by transcribing each one on its own, in place of listening to all 700.

Usage: python3 -I tools/recitation/verify.py <chapter-NN.md> <clip-dir> [ref ...] > report.tsv

For every verse with a clip, whisper transcribes the clip alone (no context from the long recording), and the text is
checked three ways: the verse's first half-line is heard near the start, its last half-line is heard, and the next
verse's first half-line is not heard. A clip that fails any check is listed for a check by ear.

Output: TSV of ref, first-half score, last-half score, next-verse score, verdict ("ok" or what failed).
"""
import json, os, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(__file__))
import align as A   # noqa: E402 -- the sibling module is importable only after the sys.path line above

MODEL = os.path.expanduser('~/.cache/whisper-cpp/ggml-large-v3-turbo-q5_0.bin')
OWN, LEAK = 0.65, 0.7


def heard(clip):
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, 'c.wav')
        subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', clip, '-ar', '16000', '-ac', '1', wav],
                       check=True)
        subprocess.run(['whisper-cli', '-m', MODEL, '-l', 'sa', '-mc', '0', '-f', wav, '-np', '-oj', '-of',
                        os.path.join(tmp, 'c')], check=True, capture_output=True)
        segs = json.load(open(os.path.join(tmp, 'c.json'), encoding='utf-8', errors='replace'))['transcription']
    return [A.skel(x['text']) for x in segs]


def last_half(verse):
    parts = [p for p in verse.replace('॥', '।').split('।') if A.skel(p)]
    return parts[-1] if parts else verse


def main():
    md, clips, only = sys.argv[1], sys.argv[2], set(sys.argv[3:])   # optional refs: check only these
    vs = A.verses(md)
    for k, (ref, v) in enumerate(vs):
        if only and ref not in only:
            continue
        path = next((os.path.join(clips, f'{ref}.{e}') for e in ('m4a', 'opus') if os.path.exists(os.path.join(clips, f'{ref}.{e}'))), None)
        if not path:
            print(f'{ref}\t\t\t\tno clip')
            continue
        segs = heard(path)
        text = ''.join(segs)
        head = ''.join(segs[:2])
        first = A.contains(A.skel(A.first_half(v)), head, penalize=False)
        last = A.contains(A.skel(last_half(v)), text, penalize=False)
        nxt = A.contains(A.skel(A.first_half(vs[k + 1][1])), ''.join(segs[-1:]), penalize=False) if k + 1 < len(vs) else 0.0
        problems = [w for w, bad in (('start', first < OWN), ('end', last < OWN), ('runs into next', nxt >= LEAK)) if bad]
        print(f'{ref}\t{first:.2f}\t{last:.2f}\t{nxt:.2f}\t{", ".join(problems) or "ok"}', flush=True)


if __name__ == '__main__':
    main()
