"""Record every verse's English meaning with a local voice, one clip per meaning, named by the meaning's text.

Usage (run with a Python that has kokoro-onnx, numpy and soundfile, e.g. Video Studio's tools/tts/.venv):
    <python> -I tools/recitation/meanings.py <out-dir> [--text Gita ...] [--limit N] [--ref-prefix 1.]

Voice: Kokoro-82M (Apache-2.0) `af_aoede` with British phonemes at speed 0.92 (Rajesh Namase, 2026-12-10: "af_aoede,
calmer is good"). Kokoro's model files are Video Studio's (tools/tts/model/); set KOKORO_MODEL_DIR to use others.

Each clip is <out-dir>/<key>.m4a, where key is the first 16 hex digits of the SHA-256 of the meaning exactly as the
site shows it (docs/graph.json `en`, NFC). web/js/listen.js computes the same key from the line it is reading, so it
needs no list of clips; a meaning edited later gets a new key, finds no clip, and is read by the browser's voice until
it is recorded again. Running this again records only meanings that have no clip yet.

Few processes on purpose (this Mac freezes when a job starts thousands of short ones): every meaning of one text is
voiced in this process, laid end to end with silence into one WAV, and a single ffmpeg run cuts and encodes the whole
text (segment muxer, 32 kbps HE-AAC, the recitation's format). Each clip is leveled in this process to the same
loudness (gated RMS), so clips play back evenly at about -16 LUFS like the recitation.
"""
import argparse, hashlib, json, os, re, subprocess, sys, tempfile, unicodedata

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro, EspeakConfig

VOICE, SPEED, LANG = 'af_aoede', 0.92, 'en-gb'
GAP = 0.6            # seconds of silence between meanings in the long WAV; each cut falls in its middle
TARGET_DB = -18.2    # gated RMS each clip is leveled to: plays back at about -16 LUFS (measured on 10 Gita clips, 2026-12-10)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODEL = os.environ.get('KOKORO_MODEL_DIR', '/Users/Rajesh/Downloads/Development/Video Studio/tools/tts/model')


def key(en):
    return hashlib.sha256(unicodedata.normalize('NFC', en).encode('utf-8')).hexdigest()[:16]


def spoken(en):
    """The meaning as it should be said: an editor's opening dots and square brackets are for the eye (as listen.js)."""
    t = re.sub(r'^\s*(?:\.\.\.|…)\s*', '', en)
    return re.sub(r'[\[\]]', '', t).strip()


def level(x, sr):
    """Scale to TARGET_DB gated RMS: loudness of the speech, ignoring the quiet between words."""
    win = int(sr * 0.4)
    blocks = [x[i:i + win] for i in range(0, max(1, len(x) - win), win // 4)] or [x]
    rms = np.array([np.sqrt(np.mean(b ** 2)) + 1e-9 for b in blocks])
    db = 20 * np.log10(rms)
    loud = rms[db > db.max() - 20]
    cur = 20 * np.log10(np.sqrt(np.mean(loud ** 2)))
    y = x * 10 ** ((TARGET_DB - cur) / 20)
    peak = np.max(np.abs(y)) or 1
    return y * min(1.0, 0.79 / peak)   # peaks at most about -2 dBFS


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out')
    ap.add_argument('--text', nargs='*', help='only these texts (graph text ids, e.g. Gita Vidura)')
    ap.add_argument('--limit', type=int, default=0, help='at most this many meanings per text (a pilot)')
    ap.add_argument('--ref-prefix', default='', help='only verses whose number starts so, e.g. "1." for a chapter')
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    g = json.load(open(os.path.join(ROOT, 'docs', 'graph.json'), encoding='utf-8'))
    by = {}
    for n in g['nodes']:
        if (n.get('type') == 'verse' and n.get('en') and (not a.text or n['text'] in a.text)
                and str(n.get('ref', '')).startswith(a.ref_prefix)):
            by.setdefault(n['text'], {}).setdefault(key(n['en']), n['en'])   # one clip per distinct meaning
    k = Kokoro(os.path.join(MODEL, 'kokoro-v1.0.onnx'), os.path.join(MODEL, 'voices-v1.0.bin'), espeak_config=EspeakConfig(
        lib_path=os.environ.get('ESPEAK_LIB', '/opt/homebrew/opt/espeak-ng/lib/libespeak-ng.dylib'),
        data_path=os.environ.get('ESPEAK_DATA', '/opt/homebrew/opt/espeak-ng/share/espeak-ng-data')))
    total = 0
    for text, items in by.items():
        todo = [(kk, en) for kk, en in items.items() if not os.path.exists(os.path.join(a.out, kk + '.m4a'))]
        if a.limit:
            todo = todo[: a.limit]
        if not todo:
            continue
        with tempfile.TemporaryDirectory() as tmp:
            parts, cuts, sr, t = [], [], 24000, 0.0
            for kk, en in todo:
                s, sr = k.create(spoken(en), voice=VOICE, speed=SPEED, lang=LANG)
                pad = np.zeros(int(sr * GAP / 2), dtype=np.float32)
                clip = np.concatenate([pad, level(np.asarray(s, dtype=np.float32), sr), pad])
                parts.append(clip)
                t += len(clip) / sr
                cuts.append(t)
            wav = os.path.join(tmp, 'all.wav')
            sf.write(wav, np.concatenate(parts), sr)
            subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', wav, '-ac', '1', '-ar', '44100',
                            '-c:a', 'aac_at', '-profile:a', '4', '-b:a', '32k', '-f', 'segment',
                            '-segment_times', ','.join(f'{c:.3f}' for c in cuts[:-1]), '-reset_timestamps', '1',
                            '-segment_format', 'mp4', '-segment_format_options', 'movflags=+faststart',
                            os.path.join(tmp, 'c%05d.m4a')], check=True)
            made = sorted(f for f in os.listdir(tmp) if f.startswith('c') and f.endswith('.m4a'))
            if len(made) != len(todo):
                sys.exit(f'{text}: {len(made)} clips cut for {len(todo)} meanings; nothing kept')
            for f, (kk, _) in zip(made, todo):
                os.replace(os.path.join(tmp, f), os.path.join(a.out, kk + '.m4a'))
        total += len(todo)
        print(f'{text}: {len(todo)} clips ({t / 60:.1f} min)', flush=True)
    print(f'done: {total} clips')


if __name__ == '__main__':
    main()
