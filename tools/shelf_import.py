#!/usr/bin/env python3
"""Copies one book from Sanskrit Wikisource into shelf/ (the "not yet checked" reading shelf, issue #234).

    python3 -I -B tools/shelf_import.py garuda-purana            fetch the pages and write shelf/<book>/
    python3 -I -B tools/shelf_import.py garuda-purana --from F   the same from a saved copy of the pages (F, JSON)

The shelf holds the source's own words, slips included: this script takes wiki markup away and changes no letter. What it
leaves out (page headers, categories, pictures, outside links, footnotes) it counts and prints, for the book's README. A
page that still holds markup or Latin letters afterwards stops the run, so nothing odd is stored unseen.

One request every two seconds: the wiki answers "too many requests" to a quicker reader. Standard library only.
"""
import argparse
import collections
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = 'https://sa.wikisource.org/w/api.php'
AGENT = 'viveksarita-reports'


def ask(**params):
    data = urllib.parse.urlencode({**params, 'format': 'json', 'formatversion': 2}).encode()
    for wait in (0, 5, 15, 45):
        time.sleep(2 + wait)
        try:
            with urllib.request.urlopen(urllib.request.Request(API, data, {'User-Agent': AGENT}), timeout=60) as r:
                return json.load(r)
        except OSError as e:
            print(f'shelf_import: {e}, trying again', file=sys.stderr)
    sys.exit('shelf_import: the wiki did not answer')


def fetch(titles):
    """{title: {rev, ts, text}} for every title, 40 to a request."""
    out = {}
    for i in range(0, len(titles), 40):
        r = ask(action='query', prop='revisions', rvprop='ids|timestamp|content', rvslots='main', titles='|'.join(titles[i:i + 40]))
        if 'continue' in r:
            sys.exit('shelf_import: the wiki cut an answer short')
        for p in r['query']['pages']:
            if 'revisions' not in p:
                sys.exit(f'shelf_import: no such page: {p["title"]}')
            v = p['revisions'][0]
            out[p['title']] = {'rev': v['revid'], 'ts': v['timestamp'], 'text': v['slots']['main']['content']}
    return out


def clean(text, left_out):
    """The verse lines of one page. `left_out` counts what was taken away."""
    def drop(pattern, name, s, keep=''):
        s, n = re.subn(pattern, keep, s, flags=re.S)
        left_out[name] += n
        return s
    text = drop(r'\{\{header.*?\n\}\}', 'page header', text)
    text = drop(r'<ref[^>]*>.*?</ref>', 'footnote', text)
    text = drop(r'\[\[(?:File|चित्रम्|सञ्चिका):(?:[^\[\]]|\[\[[^\]]*\]\])*\]\]', 'picture or sound', text)
    text = drop(r'\{\{टिप्पणी\|.*?\n\}\}', "editor's note", text)
    text = drop(r'\[\[वर्गः:[^\]]*\]\]', 'category', text)
    text = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r'\1', text)            # a link to a page keeps its words
    text = re.sub(r'\[https?://\S+\s+([^\]]*)\]', lambda m: '\u0000' + m[1] + '\u0000', text)
    text = re.sub(r'<br\s*/?>', '\n', text)
    text = re.sub(r"</?(?:poem|span|font|big|center)[^>]*>|'{2,}|/font>|\$", '', text, flags=re.I)   # $: an editor's mark for a note below
    lines = []
    for line in text.split('\n'):
        if re.fullmatch(r'[$\s]*\u0000[^\u0000]*\u0000[\s।]*', line):    # a line that is only an outside link
            left_out['outside link'] += 1
            continue
        if '\u0000' in line:                                             # a word of the text that carries an outside link keeps the word
            left_out['outside link'] += line.count('\u0000') // 2
            line = line.replace('\u0000', '')
        line = re.sub(r'[ \t\u00a0]+', ' ', line).strip()
        if line in ('== ==', '====', '|'):
            continue
        if re.fullmatch(r'श्रीगरुडम[ाह]*पुराणम् ?[०-९]+', line):            # the page's own running title
            left_out['running title'] += 1
            continue
        if line:
            lines.append(line)
    return lines


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('book')
    ap.add_argument('--from', dest='saved', help='a saved copy of the pages, {title: {rev, ts, text}}')
    args = ap.parse_args()
    with open(os.path.join(ROOT, 'shelf', 'books.json'), encoding='utf-8') as f:
        book = {b['id']: b for b in json.load(f)['books']}[args.book]
    digits = str.maketrans('0123456789', '०१२३४५६७८९')
    want = [(part, n, f'{part["source"]}{str(n).translate(digits)}') for part in book['parts'] for n in range(1, part['chapters'] + 1)]
    if args.saved:
        with open(args.saved, encoding='utf-8') as f:
            pages = json.load(f)
    else:
        pages = fetch([t for _, _, t in want])
    left_out, odd, total = collections.Counter(), [], 0
    folder = os.path.join(ROOT, 'shelf', book['id'])
    os.makedirs(folder, exist_ok=True)
    for part, n, title in want:
        page = pages[title]
        lines = clean(page['text'], left_out)
        odd += [f'{title}: {line[:90]}' for line in lines if re.search(r'[A-Za-z\[\]{}<>=|$]', line.replace('दीक्षानिo', ''))]   # 1.9 ends on a Latin o for ०, the source's own slip: kept
        total += len(lines)
        with open(os.path.join(folder, f'{part["id"]}-{n:03d}.md'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(f'# {book["name"]}, {part["name"]}, chapter {n}\n\n'
                    f'Status: single-source (not yet checked: copied from the e-text as it stands)\n'
                    f'Source: Sanskrit Wikisource, "{title}", revision {page["rev"]} of {page["ts"][:10]}\n\n' + '\n'.join(lines) + '\n')
    print(f'{len(want)} chapters, {total:,} lines; left out: ' + ', '.join(f'{k} {v}' for k, v in sorted(left_out.items())))
    for o in odd:
        print('markup or Latin letters left:', o)
    sys.exit(1 if odd else 0)


if __name__ == '__main__':
    main()
