import sys,os
S='/tmp/claude-0/s/733039221461/scratchpad/new/'; sys.path.insert(0,'tools')
from sitegen import caution as C
import re
for s in sys.argv[1:]:
    for l in open(f'{S}{s}-upanishad/cautions.tsv',encoding='utf-8'):
        n,w=l.rstrip('\n').split('\t'); print(s[:6],n,C.propose(w),'|',w)
