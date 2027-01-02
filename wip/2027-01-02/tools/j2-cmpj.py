# whole-text comparison base / witness, joined: shows each difference with the base passage
import sys,difflib; from cmp3 import rd,n
A,B,g=sys.argv[1:4]; a=rd(A,g); b=rd(B,g); SK={'chant-open','chant-close','title','END','verse0'}
x='';m=[]
for k,t in a.items():
    if k in SK: continue
    t=n(t); x+=t; m+=[k]*len(t)
y=''.join(n(t) for k,t in b.items() if k not in SK); print(len(x),len(y))
for t,i,j,p,q in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
    if t!='equal': print(m[min(i,len(m)-1)],x[max(0,i-7):i]+'['+x[i:j]+']'+x[j:j+5],'| ['+y[p:q]+']')
