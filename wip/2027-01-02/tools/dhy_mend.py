R={'2':(' This can make silence and being gone sound like the goal. It is no reason to die.',' That is said of the sound of Om, not of dying. It is no reason to die, and help is there.'),
'15':(', and this can sound like giving up.','. That is said of one who meditates. Strength can come back, with help.'),
'25':(' This can make being gone sound like the goal. We do not promise',' We do not promise'),
'39':(', to whom "dissolution" can sound like rest.',': rest can be found alive, with help.'),
'60':(' It can sound as if there were no rest in life. There can be, with help.',' Rest can be found alive, with help.'),
'93.13':(' This can make not waking sound like the goal. We do not promise this.',' We do not promise this, and it is no reason to die.'),
'93.14':(', and this can sound like a wish to be gone.','. Thoughts that hurt can be eased, and help is there.'),
'93.15':(' This can make a death sound like a gain. We do not promise',' We do not promise'),
'105':(' This can make being gone sound like the goal. We do not promise',' We do not promise'),
'106':(' To a lonely person the word can wound, and to one in despair it can sound like death. We do not promise this, and no one has to be alone with such thoughts.',' We do not promise this. It is no call to be alone and no reason to die; help and company can be found.')}
S='/tmp/claude-0/s/733039221461/scratchpad/'
p=S+'new/dhyanabindu-upanishad/cautions.tsv'; L=open(p,encoding='utf-8').read().split('\n'); E=[]
for i,l in enumerate(L):
    k=l.split('\t')[0]
    if k in R:
        a,b=R[k]; assert l.count(a)==1,(k,l); n=l.replace(a,b); E.append((l.split('\t')[1],n.split('\t')[1])); L[i]=n; print(n)
assert len(E)==len(R)
open(p,'w',encoding='utf-8').write('\n'.join(L))
W=S+'w_n3/'
for f in ('docs/caution-labels.tsv','scriptures/upanishads/dhyanabindu-upanishad/dhyanabindu.md'):
    s=open(W+f,encoding='utf-8').read()
    for a,b in E: assert s.count(a)==1,(f,a); s=s.replace(a,b)
    open(W+f,'w',encoding='utf-8').write(s)
