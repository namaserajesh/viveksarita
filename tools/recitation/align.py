"""Find each Gita verse's span in a whisper transcript of a Samskrita Samvadah parayana recording.

Usage: python3 -I tools/recitation/align.py <chapter-NN.md> <whisper.json> [--silences sil.txt] [--start-sec N]
                                             [--end-sec N] > spans.tsv

The recording is call and response: the leader says each half-verse and the group repeats it. Whisper often drops a
repeat from its transcript and its segment edges are loose, so a verse is not matched as a whole. Instead each verse's
START is found: the first place, after the previous verse's start, where its first half-line is spoken (the leader's
call). A verse then runs from its start to the next verse's start, so the group's repeats and anything whisper missed
stay inside it. The starts are chosen together, in order, to fit the whole chapter best (best_starts). A speaker line ("Sanjaya uvacha") spoken just before is pulled into the verse it introduces. The last
verse ends where the chapter's closing colophon ("om tat sat ... iti") begins.

Matching is fuzzy on consonant skeletons with whisper's usual confusions folded together. With --silences (the output
of ffmpeg silencedetect, "end duration" per line), each boundary snaps to the middle of the nearest pause, so no clip
starts or stops mid-word.

Output: TSV of ref, start seconds, end seconds, start-match score, flag ("" or "weak" when the score is low, for a
check by ear).
"""
import argparse, bisect, difflib, json, re, unicodedata

WEAK = 0.6                # a start found with a lower score is flagged for a check by ear
PLACE = 0.45              # below this a segment is never taken as a verse's start
MIN_GAP = 2               # segments from one verse's start to the next one's, at least
LEADER_GAP = 15.0         # seconds: the leader's call comes this close before the group's repeat
MAX_SPAN = 120.0          # seconds from one verse's start to the next one's, at most
COLOPHON = re.compile(r'इति|ओम|ॐ|पनिष|पनिश|उपनि|\bom\b', re.I)   # the chapter's closing "om tat sat ... upanishatsu"
SNAP = 2.5                # seconds a boundary may move to reach a pause
SPEAKER = re.compile(r'उवाच|वाच|वाचा|वाता')


def verses(md_path):
    text = open(md_path, encoding='utf-8').read()
    out = []
    for m in re.finditer(r'^## (\d+\.\d+)\n(.*?)(?=^EN \(ours\))', text, re.S | re.M):
        lines = [l.strip() for l in m.group(2).splitlines() if l.strip() and not l.strip().startswith('*')]
        out.append((m.group(1), ' '.join(lines)))
    return out


# Letters whisper confuses, folded together: sibilants, nasals, b and v, aspirated and plain stops, and the cerebrals.
FOLD = str.maketrans({'श': 'स', 'ष': 'स', 'ण': 'न', 'ञ': 'न', 'ङ': 'न', 'ब': 'व', 'भ': 'व', 'ळ': 'ल',
                      'ख': 'क', 'घ': 'ग', 'छ': 'च', 'झ': 'ज', 'ठ': 'त', 'ट': 'त', 'थ': 'त', 'ढ': 'द', 'ड': 'द',
                      'ध': 'द', 'फ': 'प'})
# Now and then whisper writes a stretch in Roman letters ("Drushtvātu"): its consonants, mapped to Devanagari.
ROMAN = {'k': 'क', 'g': 'ग', 'c': 'च', 'j': 'ज', 't': 'त', 'd': 'द', 'n': 'न', 'p': 'प', 'b': 'ब', 'm': 'म',
         'y': 'य', 'r': 'र', 'l': 'ल', 'v': 'व', 'w': 'व', 's': 'स', 'h': 'ह', 'f': 'प', 'z': 'ज', 'q': 'क', 'x': 'क'}


def roman(s):
    """Roman letters as Devanagari consonants; an h after a consonant only marks aspiration, and is dropped."""
    s = unicodedata.normalize('NFD', s.lower())
    out, prev = [], ''
    for ch in s:
        if ch not in ROMAN:
            prev = ch if ch.isalpha() else ''
            continue
        if ch == 'h' and prev in ROMAN and prev != 'h':
            prev = ch
            continue
        out.append(ROMAN[ch])
        prev = ch
    return ''.join(out)


def skel(s):
    """Consonants only, confusable letters folded. A word whisper repeats within one segment (a loop, or the group's
    repeat) is kept once, so the repeat does not make the segment look longer than the line it holds."""
    seen, words = set(), []
    for w in re.split(r'[\s,;:!?|॥।.]+', s):
        w = re.sub(r'[0-9०-९]', '', w)
        if not w or w in seen:
            continue
        seen.add(w)
        words.append(roman(w) if re.search('[A-Za-z]', w) else w)
    return ''.join(ch for ch in ''.join(words) if 'क' <= ch <= 'ह').translate(FOLD)


def first_half(verse):
    """The verse up to its first danda: what the leader calls first."""
    return verse.split('।')[0] if '।' in verse else verse[: len(verse) // 2]


def seconds(t):
    h, m, rest = t.split(':')
    s, f = rest.split(',')
    return int(h) * 3600 + int(m) * 60 + int(s) + int(f) / 1000


def contains(key, text, penalize=True):
    """How much of `key` appears, in order, in `text` (0 to 1). With `penalize`, text much longer than the key scores
    lower, so a stray match inside a long run of other words does not count as a verse's start."""
    if not key:
        return 0.0
    sm = difflib.SequenceMatcher(None, key, text, autojunk=False)
    cover = sum(b.size for b in sm.get_matching_blocks()) / len(key)
    if not penalize or len(text) <= 3 * len(key):
        return cover
    return cover * 3 * len(key) / len(text)


def offset_in(key, seg):
    """Where in segment text `seg` the key begins, as a fraction of the segment (0 when it begins at the start).
    In a fast recitation one segment can hold the end of one verse and the start of the next."""
    head = key[: max(4, len(key) // 3)]
    if not seg or len(seg) <= len(head):
        return 0.0
    sm = difflib.SequenceMatcher(None, seg, head, autojunk=False)
    blocks = [b for b in sm.get_matching_blocks() if b.size >= 2]
    return blocks[0].a / len(seg) if blocks else 0.0


def start_score(key, S, i, strict=False):
    """How well verse key `key` begins at segment i: its first half-line heard in segment i, alone or carried over into
    segment i + 1, and starting in segment i (not only in its neighbour)."""
    # The verse must begin in segment i: its opening clearly heard there (strict: a fast recitation, where the previous
    # verse's last words share letters with the next one's opening and would otherwise pass).
    if i + 1 < len(S) and contains(key[: max(4, len(key) // 3)], S[i][2], penalize=False) >= (0.85 if strict else 0.6):
        return max(contains(key, S[i][2]), contains(key, S[i][2] + S[i + 1][2]))
    return contains(key, S[i][2])


def best_starts(keys, S, lo, hi, strict=False):
    """One start segment per verse, in order, maximizing the summed start scores (a monotonic alignment, solved by
    dynamic programming). Consecutive starts are MIN_GAP segments to MAX_SPAN seconds apart: a verse is at least its
    two half-lines, each called and repeated, and no verse with its repeats runs two minutes. A verse may also be left
    unplaced (score 0), so one bad stretch of transcript does not drag its neighbours away."""
    n, m = len(keys), hi - lo
    sc = [[start_score(k, S, lo + i, strict) for i in range(m)] for k in keys]
    t = [S[lo + i][0] for i in range(m)]
    NEG = float('-inf')
    # best[v][i]: best total with verse v's start at i (i is the last placed start; v itself may be unplaced)
    best = [[NEG] * m for _ in range(n)]
    back = [[None] * m for _ in range(n)]   # (previous start index or None, placed?)
    for v in range(n):
        for i in range(m):
            if v and best[v - 1][i] > NEG:   # verse v unplaced: the last placed start stays i
                best[v][i], back[v][i] = best[v - 1][i], (i, False)
            if sc[v][i] < PLACE:
                continue
            if v == 0:
                cand, arg = sc[v][i], None
            else:
                cand, arg = NEG, None
                for j in range(i - MIN_GAP, -1, -1):
                    if t[i] - t[j] > MAX_SPAN:
                        break
                    if best[v - 1][j] + sc[v][i] > cand:
                        cand, arg = best[v - 1][j] + sc[v][i], j
                if arg is None and all(x == NEG for x in best[v - 1][:i]):
                    cand = sc[v][i]   # nothing placed yet before this verse
            if cand > best[v][i]:
                best[v][i], back[v][i] = cand, (arg, True)
    i = max(range(m), key=lambda k: best[n - 1][k])
    starts = [None] * n
    for v in range(n - 1, -1, -1):
        if i is None or back[v][i] is None:
            continue
        prev, placed = back[v][i]
        if placed:
            starts[v] = (lo + i, sc[v][i])
            i = prev
    return starts


def snap(t, pauses):
    """The middle of the nearest pause within SNAP seconds of t, else t."""
    if not pauses:
        return t
    k = bisect.bisect_left(pauses, t)
    near = [p for p in pauses[max(0, k - 1): k + 1] if abs(p - t) <= SNAP]
    return min(near, key=lambda p: abs(p - t)) if near else t


def align(vs, segs, pauses=(), start_sec=None, end_sec=None, split=False):
    S = [(seconds(x['timestamps']['from']), seconds(x['timestamps']['to']), skel(x['text']), x['text']) for x in segs]
    lo = next((k for k, s in enumerate(S) if s[0] >= start_sec), 0) if start_sec is not None else 0
    hi_all = next((k for k, s in enumerate(S) if s[0] >= end_sec), len(S)) if end_sec is not None else len(S)
    keys = [skel(first_half(v)) for _, v in vs]
    placed = best_starts(keys, S, lo, hi_all, strict=split)
    # The optimizer may pick the group's repeat of the first half-line; step back to the leader's call before it.
    floor = lo
    for k, got in enumerate(placed):
        if got is None:
            continue
        i, sc = got
        # (not in a fast recitation (split): it has no group repeat to step back over)
        while not split and i - 1 > floor and S[i][0] - S[i - 1][0] < LEADER_GAP and start_score(keys[k], S, i - 1) >= sc - 0.2:
            i -= 1
        placed[k] = (i, sc)
        floor = i + 1
    k_of = {ref: k for k, (ref, _) in enumerate(vs)}
    starts = []
    for (ref, _), got in zip(vs, placed):
        if got is None:
            starts.append([ref, None, 0.0, None])
            continue
        i, sc = got
        # A speaker line just before (its own segment, within a few seconds) belongs to this verse.
        if i > 0 and SPEAKER.search(S[i - 1][3]) and len(S[i - 1][2]) < 12 and S[i][0] - S[i - 1][0] < 8:
            starts.append([ref, i - 1, sc, S[i - 1][0]])
            continue
        # The verse may begin partway into its segment (the previous verse's end shares it): place the start inside.
        # Only in a fast recitation (split): in the call-and-response chapters a segment's text before the verse is its
        # speaker line, which belongs in the clip.
        frac = offset_in(keys[k_of[ref]], S[i][2]) if split else 0.0
        starts.append([ref, i, sc, S[i][0] + frac * (S[i][1] - S[i][0])])
    out = []
    for k, (ref, i, sc, t) in enumerate(starts):
        start = t
        nxt = next((starts[q][3] for q in range(k + 1, len(starts)) if starts[q][1] is not None), None)
        if nxt is not None:
            end = nxt
        else:   # the last verse: up to the colophon ("om tat sat ... iti"), else the last segment
            tail = range((i or 0) + 1, hi_all)
            end = next((S[q][0] for q in tail if COLOPHON.search(S[q][3])), S[hi_all - 1][1])
            end = min(end, (start or 0) + MAX_SPAN)
        if start is not None:
            start, end = snap(start, pauses), snap(end, pauses)
        out.append([ref, start, end, sc, '' if sc >= WEAK and start is not None else 'weak'])
    return out


def read_pauses(path):
    """ffmpeg silencedetect lines "end duration" as pause midpoints."""
    mids = []
    for line in open(path):
        end, dur = map(float, line.split()[:2])
        mids.append(end - dur / 2)
    return sorted(mids)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('md')
    ap.add_argument('transcript')
    ap.add_argument('--silences', help='pauses from ffmpeg silencedetect: "end duration" per line')
    ap.add_argument('--start-sec', type=float, default=None, help='skip to this time (a chapter inside a full run)')
    ap.add_argument('--end-sec', type=float, default=None, help='stop at this time (a chapter inside a full run)')
    ap.add_argument('--split', action='store_true', help='a verse may start partway into a segment (fast recitation)')
    a = ap.parse_args()
    # errors='replace': whisper can split a letter across two tokens, leaving bytes that are not UTF-8
    segs = json.load(open(a.transcript, encoding='utf-8', errors='replace'))['transcription']
    pauses = read_pauses(a.silences) if a.silences else []
    for ref, s, e, sc, flag in align(verses(a.md), segs, pauses, a.start_sec, a.end_sec, a.split):
        print(f'{ref}\t{"" if s is None else round(s, 2)}\t{"" if e is None else round(e, 2)}\t{sc:.2f}\t{flag}')


if __name__ == '__main__':
    main()
