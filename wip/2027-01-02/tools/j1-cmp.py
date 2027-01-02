# cmp.py PART... : stored text against the blind reading, letter by letter. Spaces, dandas, line ends, and the print's hook for anusvara are set aside (and counted); nothing else is.
import sys,re,json,difflib,glob,os
S='/tmp/claude-0/s/733039221461/scratchpad/j1/'; R='/home/user/viveksarita/scriptures/upanishads/'
def stored(t,c):
    d={}
    for b in re.split(r'(?m)^## ',open(f'{R}{t}-upanishad/{t}-{c}.md',encoding='utf-8').read())[1:]:
        ref=b.split('\n')[0].strip(); d[ref]=b.split('\n',1)[1].split('\nEN (ours)')[0].split('\nEN')[0].strip()
    return d
def norm(s):
    s=s.replace('\u200c','').replace('\u200d','').replace('\ufeff','')
    s=re.sub(r'-\s*(?:/|\n)\s*','',s); s=s.replace('(?)','').replace('ꣳ','ं').replace('ꣴ','ं')
    s=re.sub(r'ॐ|ओ३म्','ॐ',s)
    return re.sub(r'[\s/।॥|]+','',s)
def clusters(s): return re.findall(r'[\u0904-\u0939\u0958-\u0961\u0950\u093d](?:\u094d[\u0915-\u0939])*[\u093a-\u093c\u093e-\u094f\u0900-\u0903]*|.',s)
def viramas(s):
    s=re.sub(r'-\s*(?:/|\n)\s*','',s); return len(re.findall(r'\u094d(?=[\s।॥/]|$)',s))
if __name__=='__main__':
    allr=[]; out=[]
    for p in sys.argv[1:]:
        t={'bu':'brihadaranyaka','cu':'chandogya'}[p[:2]]; c=int(p[2]); st=stored(t,c)
        want=[l.split('\t')[0] for l in open(f'{S}w/{p}/passages.tsv',encoding='utf-8')]; rd={}
        for l in open(f'{S}w/{p}/out/read.tsv',encoding='utf-8'):
            f=l.rstrip('\n').split('\t')
            if len(f)<3: print('BAD LINE',p,l[:80]); continue
            if f[0] in rd: print('DOUBLE',p,f[0])
            rd[f[0]]=(f[1],f[2])
        miss=[r for r in want if r not in rd]; extra=[r for r in rd if r not in want]; same=0; dif=[]; nn=[]
        v=[0,0]; L=[0,0]
        for r in want:
            if r not in rd: continue
            a,b=norm(st[r]).replace(';',''),norm(rd[r][1]).replace(';',''); na,nb=(re.search(r'[०-९]*$',x)[0] for x in (a,b)); nn+=[(r,na,nb)] if na!=nb else []; a,b=a[:len(a)-len(na)],b[:len(b)-len(nb)]; v[0]+=viramas(st[r]); v[1]+=viramas(rd[r][1]); L[0]+=a.count('ळ'); L[1]+=b.count('ळ')
            if a==b: same+=1; continue
            A,B=clusters(a),clusters(b); sm=difflib.SequenceMatcher(None,A,B,autojunk=False)
            for tag,i1,i2,j1,j2 in sm.get_opcodes():
                if tag!='equal': dif.append((r,rd[r][0],''.join(A[max(0,i1-4):i1])+'['+''.join(A[i1:i2])+']'+''.join(A[i2:i2+4]),''.join(B[max(0,j1-4):j1])+'['+''.join(B[j1:j2])+']'+''.join(B[j2:j2+4])))
        q=[(r,rd[r][1].count('(?)')) for r in want if r in rd and '(?)' in rd[r][1]]
        print(f'{p}: {len(want)} wanted, {len(rd)} read, missing {miss}, extra {extra}; same {same}; differing passages {len({d[0] for d in dif})}, places {len(dif)}; word-final viramas stored/read {v}; ळ {L}; number not as stored {nn}; (?) {q}')
        for d in dif: print('  ',*d,sep='\t')
        allr+=[(p,)+d for d in dif]
    json.dump(allr,open(S+'dif.json','w'),ensure_ascii=False,indent=0)
