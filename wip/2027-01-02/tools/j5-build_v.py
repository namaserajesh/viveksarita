import json,os,shutil,subprocess,sys,concurrent.futures as cf
S='/tmp/claude-0/s/733039221461/scratchpad/'; sys.path.insert(0,S+'j1')
from sheets import make
P=json.load(open(S+'j5/parts.json')); A=P['va']+P['vb']
G={'v1':lambda f:'gopala-tapini-1' in f or 'kalisantarana' in f,'v2':lambda f:'gopala-tapini-2' in f or 'narayana' in f,
'v3':lambda f:any(x in f for x in('avyakta','dattatreya','garuda','krishna')),'v4':lambda f:any(x in f for x in('hayagriva','tarasara','vasudeva'))}
def get(a):
    l,o=a
    for u in ('ia801000','ia601000','ia801000'):
        r=subprocess.run(['curl','-s','-m','120','-A','viveksarita-reports','-o',o,'-w','%{http_code} %{content_type}',f'https://{u}.us.archive.org/BookReader/BookReaderImages.php?id=dli.ernet.326035&itemPath=%2F15%2Fitems%2Fdli.ernet.326035&server={u}.us.archive.org&page=n{l}_w1400.jpg'],capture_output=True,text=True).stdout
        if r.startswith('200 image') and os.path.getsize(o)>20000: return
    return (l,r)
N={}
for p,t in G.items():
    L=[[f,n,(f.split('/')[-1][:-3] if 'gopala' in f else x),[v+7 for v in vs]] for f,n,x,vs in A if t(f)]; N[p]=L
    d=S+f'j5/w/{p}'; os.makedirs(d+'/img',exist_ok=True); os.makedirs(d+'/out',exist_ok=True)
    need=sorted({v for l in L for v in l[3]}|{l[3][-1] for l in L})
    with cf.ThreadPoolExecutor(3) as ex: bad=[x for x in ex.map(get,[(v,f'{d}/img/n{v}.jpg') for v in need if not os.path.exists(f'{d}/img/n{v}.jpg')]) if x]
    print(p,len(L),'passages',len(need),'leaves',need[0],need[-1],'bad',bad,make(d,[f'n{v}' for v in need]),'sheets')
    open(d+'/passages.tsv','w').write('\n'.join(f"{x} {n}\t{' '.join(f'n{v}' for v in vs)}" for _,n,x,vs in L)+'\n')
    shutil.copy(S+'j5/w/sb/RULES.md',d); shutil.copy(S+'j4/zoom.py',d)
P.update(N); json.dump(P,open(S+'j5/parts.json','w'),ensure_ascii=False)
print(sum(len(N[p]) for p in N))
