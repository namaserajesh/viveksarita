# coll.py BASEDIR WITDIR slug : base passages against the running witness, letter differences by base passage (sandhi and spelling set aside)
import sys,re,difflib
sys.path.insert(0,'/tmp/claude-0/s/733039221461/scratchpad/j2')
def load(d):
    o=[]
    for l in open(d+'/out/read.tsv',encoding='utf-8'):
        v=l.rstrip('\n').split('\t')
        if len(v)>=4: o.append((v[0],v[1],v[2],v[3]))
    return o
def clean(t):
    t=re.sub(r'\[[०-९]+\]|[¹²³⁴⁵⁶⁷⁸⁹]','',t).replace('(?)',''); t=re.sub(r'-\s*/\s*','',t)
    t=re.sub(r'॥\s*[०-९]+\s*॥','',t); t=re.sub(r"[।॥,;\"“”‘’—–-]",' ',t).replace('/',' ')
    return re.sub(r'\s+',' ',t).strip()
V={'क':'ङ','ख':'ङ','ग':'ङ','घ':'ङ','च':'ञ','छ':'ञ','ज':'ञ','झ':'ञ','ट':'ण','ठ':'ण','ड':'ण','ढ':'ण','त':'न','थ':'न','द':'न','ध':'न','प':'म','फ':'म','ब':'म','भ':'म'}
def soft(t):
    t=t.replace(' ','').replace('ऽ','').replace('ꣳ','ं').replace('ँ','ं')
    t=re.sub(r'([ङञणनम])्(?=([क-ह]))',lambda m:'ं' if V.get(m[2])==m[1] else m[0],t)
    return t
def go(bd,wd,slug,show=True):
    B=[(p,l,clean(t)) for s,p,l,t in load(bd) if s==slug and re.fullmatch(r'[\d.]+|(after|heading-before)-[\d.]+',p)]
    W=[(p,l,clean(t)) for s,p,l,t in load(wd) if s==slug and re.fullmatch(r'[\d.]+|(after|heading-before)-[\d.]+',p)]
    bs='';own=[]
    for p,l,t in B:
        x=soft(t); bs+=x; own+=[p]*len(x)
    ws='';wo=[]
    for p,l,t in W:
        x=soft(t); ws+=x; wo+=[(p,l)]*len(x)
    R={}
    for g,i,j,m,n in difflib.SequenceMatcher(None,bs,ws,autojunk=False).get_opcodes():
        if g=='equal': continue
        p=own[min(i,len(own)-1)]; q=wo[min(m,len(wo)-1)]
        R.setdefault(p,[]).append((bs[max(0,i-12):i]+'['+bs[i:j]+']'+bs[j:j+10], ws[max(0,m-6):m]+'['+ws[m:n]+']'+ws[n:n+6],q))
    print(f'## {slug}: base {len(B)} passages, {len(bs)} letters; witness {len(W)} pieces, {len(ws)} letters; passages with a letter difference {len(R)}')
    for p,_,_ in B:
        for a,b,q in R.get(p,[]): print(f'  {p}\t{a}\t|\t{b}\t{q[0]} {q[1]}')
if __name__=='__main__':
    for s in sys.argv[3:]: go(sys.argv[1],sys.argv[2],s)
