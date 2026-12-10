"""Repair the verse starts verify.py flagged, by listening again word by word around each one.

Usage: python3 -I tools/recitation/repair.py <chapter-NN.md> <spans.tsv> <verify.tsv> <recording.ogg> [--silences p.txt]
       > spans-fixed.tsv

A clip that "runs into next" ends with the next verse's opening: that verse's start was placed a call too late. A clip
that fails "start" begins after its own opening. Either way the start of one verse (the next one, or this one) is
looked for again in the WINDOW seconds before where it was placed: whisper transcribes that stretch word by word
(-ml 1), the first word from which the verse's first half-line follows is the leader's call, and the start moves there
(and the previous verse's end with it). A start that cannot be found again is left as it was and reported on stderr.
"""
import argparse, json, os, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(__file__))
import align as A   # noqa: E402 -- the sibling module is importable only after the sys.path line above

WINDOW = 25.0
PAD = 0.15
MODEL = os.path.expanduser('~/.cache/whisper-cpp/ggml-large-v3-turbo-q5_0.bin')


def words(recording, a, b):
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, 'w.wav')
        subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-ss', f'{a:.3f}', '-to', f'{b:.3f}',
                        '-i', recording, '-ar', '16000', '-ac', '1', wav], check=True)
        subprocess.run(['whisper-cli', '-m', MODEL, '-l', 'sa', '-ml', '1', '-sow', '-f', wav, '-np', '-oj', '-of',
                        os.path.join(tmp, 'w')], check=True, capture_output=True)
        segs = json.load(open(os.path.join(tmp, 'w.json'), encoding='utf-8', errors='replace'))['transcription']
    return [(A.seconds(x['timestamps']['from']) + a, A.skel(x['text'])) for x in segs if A.skel(x['text'])]


def first_call(key, ws):
    """The time of the first word from which `key` follows (at least 70 % of it heard within the next few words)."""
    for k, (t, w) in enumerate(ws):
        if A.contains(key[: max(3, len(key) // 4)], w + (ws[k + 1][1] if k + 1 < len(ws) else ''), penalize=False) < 0.6:
            continue
        ahead = ''.join(x for _, x in ws[k: k + 8])
        if A.contains(key, ahead, penalize=False) >= 0.7:
            return t
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('md')
    ap.add_argument('spans')
    ap.add_argument('verify')
    ap.add_argument('recording')
    ap.add_argument('--silences')
    a = ap.parse_args()
    vs = A.verses(a.md)
    keys = {ref: A.skel(A.first_half(v)) for ref, v in vs}
    order = [ref for ref, _ in vs]
    rows = [l.rstrip('\n').split('\t') for l in open(a.spans, encoding='utf-8') if l.strip()]
    by = {r[0]: r for r in rows}
    pauses = A.read_pauses(a.silences) if a.silences else []
    todo = [r[0] for r in rows if not r[1]]   # verses the alignment could not place at all
    for line in open(a.verify, encoding='utf-8'):
        ref, *_, verdict = line.rstrip('\n').split('\t')
        k = order.index(ref)
        if 'runs into next' in verdict and k + 1 < len(order):
            todo.append(order[k + 1])
        if 'start' in verdict:
            todo.append(ref)
    for ref in dict.fromkeys(todo):
        row = by.get(ref)
        if not row:
            continue
        k = order.index(ref)
        prev_start = float(by[order[k - 1]][1]) if k and by[order[k - 1]][1] else None
        if not row[1]:   # unplaced: look between the previous verse's start and the next one's
            nxt = next((float(by[order[q]][1]) for q in range(k + 1, len(order)) if by[order[q]][1]), None)
            if prev_start is None or nxt is None:
                continue
            placed = nxt
            lo = prev_start + 3
        else:
            placed = float(row[1])
            lo = max((prev_start if prev_start is not None else placed - WINDOW) + 3, placed - WINDOW)
        t = first_call(keys[ref], words(a.recording, lo, placed + 6))
        if t is None or t >= placed - 0.5:
            print(f'{ref}: start not found again (kept {placed:.1f})', file=sys.stderr)
            continue
        new = A.snap(t - PAD, pauses) if pauses and abs(A.snap(t - PAD, pauses) - (t - PAD)) < 1.0 else t - PAD
        print(f'{ref}: start {placed:.1f} -> {new:.1f}', file=sys.stderr)
        row[1] = f'{new:.2f}'
        if not row[2]:
            row[2] = f'{placed:.2f}'
        row[4] = 'repaired'
        if k:
            by[order[k - 1]][2] = f'{new:.2f}'
    for r in rows:
        print('\t'.join(r))


if __name__ == '__main__':
    main()
