import sys,re
D='/tmp/claude-0/s/733039221461/scratchpad/new/tejobindu-upanishad/'; K=sys.argv[1]; C={'1':'123','2':'45','3':'6'}[K]; bad=0
def say(*a):
    global bad; bad+=1; print(*a)
v=open(D+'tejobindu.md',encoding='utf-8').read(); B={b.split('\n')[0].strip():b.split('\nEN (ours)')[0] for b in re.split(r'(?m)^## ',v)[1:]}
want=[k for k in B if k[0] in C]; n=lambda s: re.sub(r'[\s/\-]|\(\?\)|।|॥','',s); w=n(open(D+'witness.tsv',encoding='utf-8').read()); got={}
for i,l in enumerate(open(D+f'part{K}.tsv',encoding='utf-8'),1):
    f=l.rstrip('\n').split('\t')
    if len(f)!=4: say('line',i,'has',len(f),'fields'); continue
    if f[0] in got: say('double',f[0])
    got[f[0]]=f
    if not re.fullmatch(r'printed pp?\. \d+( and \d+)?',f[1]): say(f[0],'page:',f[1])
    if f[2]!='agrees in words.' and not f[2].startswith('differs in words, '): say(f[0],'witness line:',f[2][:60])
    if not f[2].endswith('.'): say(f[0],'witness line without a full stop')
    for x in re.findall(r'[\u0900-\u097f]+(?: [\u0900-\u097f]+)*',f[2]):
        if n(x) not in w and n(x) not in n(B.get(f[0],'')): say(f[0],'word found in neither print:',x)
    if re.search(r'[\u2013\u2014!]|--',f[2]+f[3]) or re.search(r'[^\x20-\x7e]',f[3]): say(f[0],'dash, exclamation mark or a letter that is not plain')
    if not f[3].strip().endswith(('.','?','"')): say(f[0],'English does not end with a full stop')
print('missing',[k for k in want if k not in got],'extra',[k for k in got if k not in want]); print(len(got),'of',len(want),'passages,',bad,'problem(s)')
