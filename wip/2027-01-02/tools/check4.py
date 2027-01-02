import re,sys
key=lambda x:[int(y) for y in x.split('.')]
def span(a,b):
    h=a.rpartition('.')[0]; h=h+'.' if h else ''; return {h+str(x) for x in range(int(a.split('.')[-1]),int(b.split('.')[-1])+1)}
S='/tmp/claude-0/s/733039221461/scratchpad/new/'
for slug in sys.argv[1:]:
    d=f'{S}{slug}-upanishad/'; v=open(d+slug+'.md',encoding='utf-8').read(); s=open(d+'stage4.md',encoding='utf-8').read(); bad=[]
    P={}
    for b in v.split('\n## ')[1:]:
        n,_,r=b.partition('\n'); sk=r.split('\nEN (ours): ')[0]; en=re.search(r'(?m)^EN \(ours\): (.*)$',r)[1]
        sk=re.sub(r'-\s*\n\s*','',sk); P[n.strip()]=(re.sub(r'\s+',' ',sk),en)
    H=['## Introduction (DRAFT, not yet approved)','## How to use a line','## Index A: for groups (each passage witness-checked or better; meanings are ours)',"## Index B: personal counsel (for one's own decisions; not for quoting at a person)",'## Do not use in groups']
    got=re.findall(r'(?m)^## .*$',s)
    if got!=H: bad.append(f'headings {got}')
    for k in ('**Leads tested.**','**MAP candidates.**','**Guide lines.**'):
        if k not in s: bad.append('missing '+k)
    intro=s.split(H[0])[1].split('\n## ')[0]; body=' '.join(l[2:] for l in intro.strip().split('\n'))
    if any(l and not l.startswith('> ') for l in intro.strip().split('\n')): bad.append('introduction line without "> "')
    print(slug,'introduction words',len(body.split()))
    ref=set(); 
    for g in re.findall(r'\(([\d., to]+)\)',body):
        for a in re.findall(r'([\d.]+) to ([\d.]+)',g): ref|=span(*a)
        ref|=set(re.findall(r'\d+(?:\.\d+)*',g))
    bad+= [f'introduction names passage {r}, which does not exist' for r in ref if r not in P]
    print('  passages not named in the introduction:',[p for p in P if p not in ref])
    rows=0; B={}
    for tab,sec in (('A',s.split(H[2])[1].split(H[3])[0]),('B',s.split(H[3])[1].split(H[4])[0])):
        for l in sec.split('\n'):
            m=re.match(r'\| (.*) \| \*\*([\d.]+)\*\* \| (.*) \| (.*) \|$',l)
            if l.startswith('|') and not m and not re.match(r'\|(---|\s*Situation)',l): bad.append(f'index {tab}: row not in form: {l[:80]}')
            if not m: continue
            rows+=1; p=m[2]; B.setdefault(p,set()).add(tab)
            if p not in P: bad.append(f'index {tab}: no passage {p}'); continue
            q=m[3].strip()
            for part in re.split(r'\s*\.\.\.\s*',q):
                if part and part not in P[p][0]: bad.append(f'index {tab} {p}: quoted Sanskrit not in the passage: {part[:60]}')
            first=re.split(r'(?<=[.?])\s',m[4])[0].rstrip('.?')
            if first.lower() not in P[p][1].lower(): bad.append(f'index {tab} {p}: meaning not our own line: {first[:80]}')
    C={}
    for i,l in enumerate(open(d+'cautions.tsv',encoding='utf-8').read().strip().split('\n') if open(d+'cautions.tsv').read().strip() else []):
        c=l.split('\t')
        if len(c)!=2 or c[0] not in P: bad.append(f'cautions.tsv line {i+1} not passage<TAB>text'); continue
        if c[0] in C: bad.append('caution twice '+c[0])
        C[c[0]]=c[1]
        if not re.match(r'(never guidance|private counsel only)',c[1]): bad.append(f'caution {c[0]} does not start as asked')
        if not c[1].endswith('.'): bad.append(f'caution {c[0]} has no full stop')
    for p in B:
        if 'A' in B[p] and p in C and 'only the words' not in C[p]: print(f'  note: {p} is in Index A and has a caution: say which words may be used')
        if 'B' in B[p] and p in C and not C[p].startswith('private counsel'): bad.append(f'{p} is in Index B but its caution says never guidance')
    dn=s.split(H[4])[1]; t=set()
    for l in dn.split('\n'):
        m=re.match(r'\| ([\d., to]+) \| .* \|$',l)
        if m:
            for a in re.findall(r'([\d.]+) to ([\d.]+)',m[1]): t|=span(*a)
            t|=set(re.findall(r'\d+(?:\.\d+)*',m[1]))
    if t!=set(C): bad.append(f'do-not-use table and cautions.tsv differ: only table {sorted(t-set(C),key=key)} only tsv {sorted(set(C)-t,key=key)}')
    allt=s+'\n'+'\n'.join(C.values())
    for l in s.split('\n'):
        if len(l)>118 and not l.startswith('|'): bad.append(f'line over 118: {l[:60]}')
    for m in re.finditer(r'[\u2013\u2014!]| -- |[\u0100-\u017f\u1e00-\u1eff]',allt): bad.append(f'character {m[0]!r} at ..{allt[max(0,m.start()-30):m.end()+10]!r}')
    print(f'  {len(P)} passages, {len(C)} cautions, {rows} index rows; without caution: {[p for p in P if p not in C]}')
    print('  PROBLEMS' if bad else '  0 problems'); [print('   -',b) for b in bad]
