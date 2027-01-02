# cmp4.py PART... : stored text of the job 4 folders against the blind reading
import sys,json,re,difflib
sys.path.insert(0,'/tmp/claude-0/s/733039221461/scratchpad/j1'); from cmp import norm,clusters,viramas
S='/tmp/claude-0/s/733039221461/scratchpad/j5/'; R='/tmp/claude-0/s/733039221461/scratchpad/w_n5/'; P=json.load(open(S+'parts.json'))
def stored(files):
    d={}
    for fn in files:
        for b in re.split(r'(?m)^## ',open(R+fn,encoding='utf-8').read())[1:]:
            d[(fn,b.split('\n')[0].strip())]=b.split('\n',1)[1].split('\nEN')[0].split('\nStatus:')[0].strip()
    return d
for p in sys.argv[1:]:
    Q=[(x[0],x[1],f'{x[2]} {x[1]}') for x in P[p]]; L=[(f,r) for f,_,r in Q]; z=stored({f for f,_,_ in Q}); st={(f,r):z[(f,n)] for f,n,r in Q}; rd={}
    for l in open(f'{S}w/{p}/out/read.tsv',encoding='utf-8'):
        f=l.rstrip('\n').split('\t')
        if len(f)<3: print('BAD',l[:80]); continue
        if f[0] in rd: print('DOUBLE',f[0])
        rd[f[0]]=(f[1],f[2])
    refs=[r for _,r in L]; miss=[r for r in refs if r not in rd]; extra=[r for r in rd if r not in refs]; dif=[]; nn=[]; same=0; v=[0,0]; ll=[0,0]
    for k in L:
        r=k[1]
        if r not in rd: continue
        a,b=norm(st[k]).replace(';',''),norm(rd[r][1]).replace(';',''); na,nb=(re.search(r'[०-९]*$',x)[0] for x in (a,b))
        if na!=nb: nn.append((r,na,nb))
        a,b=a[:len(a)-len(na)],b[:len(b)-len(nb)]; x,y=viramas(st[k]),viramas(rd[r][1]); v[0]+=x; v[1]+=y; ll[0]+=a.count('ळ'); ll[1]+=b.count('ळ')
        if x!=y: print('  virama',r,x,y)
        if a==b: same+=1; continue
        A,B=clusters(a),clusters(b)
        for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
            if t!='equal': dif.append((r,rd[r][0],''.join(A[max(0,i1-4):i1])+'['+''.join(A[i1:i2])+']'+''.join(A[i2:i2+4]),''.join(B[max(0,j1-4):j1])+'['+''.join(B[j1:j2])+']'+''.join(B[j2:j2+4])))
    print(f'{p}: {len(L)} wanted, {len(rd)} read, missing {miss}, extra {extra}; same {same}; differing passages {len({d[0] for d in dif})}, places {len(dif)}; viramas {v}; ळ {ll}; number {nn}; (?) {[(r,rd[r][1].count("(?)")) for r in rd if "(?)" in rd[r][1]]}')
    for d in dif: print('  ',*d,sep='\t')
