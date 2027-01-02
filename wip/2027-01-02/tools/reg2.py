# reg2.py slug...: caution label rows, meter rows and the changelog entry, in the worktree of the current directory (run once)
import sys,re,subprocess,os
S='/tmp/claude-0/s/733039221461/scratchpad/new/'; sys.path[:0]=[S,'tools']
from meta import M
from sitegen import caution as C
OV={k:tuple(v) for k,v in eval(open(S+'labels.txt',encoding='utf-8').read()).items()}
p='docs/caution-labels.tsv'; s=open(p,encoding='utf-8').read(); have={l.split('\t',1)[1]:l for l in s.split('\n') if '\t' in l and not l.startswith('#')}
add=[]
for g in sys.argv[1:]:
    f=f'{S}{g}-upanishad/labels.tsv'
    if os.path.exists(f):
        for l in open(f,encoding='utf-8'):
            if l.strip(): n,x=l.rstrip('\n').split('\t'); OV[f'{g} {n}']=tuple(y.strip() for y in x.split(';') if y.strip())
for g in sys.argv[1:]:
    for l in open(f'{S}{g}-upanishad/cautions.tsv',encoding='utf-8'):
        if not l.strip(): continue
        n,w=l.rstrip('\n').split('\t'); lab=list(OV.get(f'{g} {n}',C.propose(w)))
        assert all(x in C.KNOWN for x in lab)
        if w not in have: have[w]=1; add.append(('; '.join(lab) or C.OWN_ONLY)+'\t'+w)
open(p,'w',encoding='utf-8').write(s.rstrip('\n')+'\n'+'\n'.join(add)+'\n')
p='tools/known.py'; 
out=subprocess.run(['python3','-I','-B','tools/check_meter.py'],capture_output=True,text=True).stdout
K={}
for g,n,k in re.findall(r'upanishads/([a-z]+)-upanishad/[a-z-]+\.md\s+(\S+)\s+(\d+) syllables',out):
    if g in sys.argv: K.setdefault(g,[]).append((n,int(k)))
s=open(p,encoding='utf-8').read(); i=s.index("    # Kalisantarana\n"); t=''
for g in sys.argv[1:]:
    if g in K:
        t+=f"    # {M[g]['id']}\n"+''.join(f"    ('{M[g]['id']}', '{n}', {k}): _PROSE,\n" for n,k in dict.fromkeys(K[g]))
open(p,'w',encoding='utf-8').write(s[:i]+t+s[i:])
print(len(add),'label rows;',{g:len(set(K.get(g,[]))) for g in sys.argv[1:]},'meter rows')
