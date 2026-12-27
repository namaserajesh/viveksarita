"""Transcribe a parayana recording in short chunks cut at pauses, so whisper's timestamps hold (local, no cost).

Usage: python3 -I tools/recitation/transcribe.py <recording.ogg> <pauses.txt> <out.json>

Whisper reads audio in 30-second windows. Over a long file it drops the group's repeat of a half-verse and then misplaces
the following segments, by up to a half-verse (measured on chapter 1, 2026-12-10: 14 of 47 clips began a half-line
early). In 28-second chunks the times hold, but one segment then often spans several half-lines, so a verse starting
inside it cannot be placed. So the recording is cut at pauses into chunks of about one call each (MIN_CHUNK to CHUNK
seconds): a verse begins right after a pause (the leader's call), so it nearly always begins a chunk, and a chunk's
times only need its offset added. All chunks of a recording go to one whisper-cli call, so the model loads once, and
the encoder is told a chunk is at most 15 seconds (audio context 750 of 1500), which halves its work.

Writes JSON in whisper's own shape ({"transcription": [{"timestamps": {"from", "to"}, "text"}]}) with times measured
from the start of the recording, for align.py. Needs ffmpeg, whisper-cli and the large-v3-turbo model.
"""
import json, os, subprocess, sys, tempfile

CHUNK = 14.0
MIN_CHUNK = 5.0
AUDIO_CTX = '750'   # 15 seconds of the encoder's 30
MODEL = os.path.expanduser('~/.cache/whisper-cpp/ggml-large-v3-turbo-q5_0.bin')


def cut_points(pauses, total):
    """Chunk edges at pause midpoints, each chunk MIN_CHUNK to CHUNK seconds (a chunk with no pause inside is cut hard)."""
    edges, last = [0.0], 0.0
    while total - last > CHUNK:
        inside = [p for p in pauses if last + MIN_CHUNK <= p <= last + CHUNK]
        nxt = inside[0] if inside else last + CHUNK   # the first pause past MIN_CHUNK: about one call
        edges.append(nxt)
        last = nxt
    edges.append(total)
    return edges


def stamp(sec):
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'


def seconds(t):
    h, m, rest = t.split(':')
    s, f = rest.split(',')
    return int(h) * 3600 + int(m) * 60 + int(s) + int(f) / 1000


def main():
    rec, pauses_path, out = sys.argv[1:4]
    total = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', rec],
                                 check=True, capture_output=True, text=True).stdout)
    pauses = sorted(float(e) - float(d) / 2 for e, d in (l.split()[:2] for l in open(pauses_path) if l.strip()))
    edges = cut_points(pauses, total)
    with tempfile.TemporaryDirectory() as tmp:
        files = []
        for k, (a, b) in enumerate(zip(edges, edges[1:])):
            f = os.path.join(tmp, f'c{k:04d}.wav')
            subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-ss', f'{a:.3f}', '-to', f'{b:.3f}',
                            '-i', rec, '-ar', '16000', '-ac', '1', f], check=True)
            files.append((f, a))
        cmd = ['whisper-cli', '-m', MODEL, '-l', 'sa', '-ac', AUDIO_CTX, '-np', '-oj']
        for f, _ in files:
            cmd += ['-f', f]
        subprocess.run(cmd, check=True, capture_output=True)
        segs = []
        for f, off in files:
            # errors='replace': whisper can split a letter across two tokens, leaving bytes that are not UTF-8
            for x in json.load(open(f + '.json', encoding='utf-8', errors='replace'))['transcription']:
                a, b = seconds(x['timestamps']['from']) + off, seconds(x['timestamps']['to']) + off
                segs.append({'timestamps': {'from': stamp(a), 'to': stamp(b)}, 'text': x['text']})
    json.dump({'transcription': segs, 'chunks': len(files)}, open(out, 'w', encoding='utf-8'), ensure_ascii=False)
    print(f'{os.path.basename(rec)}: {len(files)} chunks, {len(segs)} segments')


if __name__ == '__main__':
    main()
