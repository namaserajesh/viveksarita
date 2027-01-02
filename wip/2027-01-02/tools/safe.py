# safe.py slug... : in cautions that name a reader who thinks of dying or hurts themselves, take out what a held breath or a lock does to the body
import sys,re
S='/tmp/claude-0/s/733039221461/scratchpad/new/'
D=re.compile(r'think(s|ing) of (dying|ending|hurting)|hurts? themsel',re.I)
for g in sys.argv[1:]:
    p=f'{S}{g}-upanishad/cautions.tsv'; L=open(p,encoding='utf-8').read().split('\n'); k=[]
    for i,l in enumerate(L):
        if D.search(l):
            m=re.sub(r'[:;] (and )?a person can faint and be (badly )?hurt(, and panic can come)?(?=[.])','',l)
            if m!=l: L[i]=m; k.append(l.split('\t')[0])
            if re.search(r'faint and be|makes? a person faint|suffocat|strangl|pass out|stops? the heart',L[i]): print('  LOOK',g,L[i])
    open(p,'w',encoding='utf-8').write('\n'.join(L)); print(g,'mended',k)
