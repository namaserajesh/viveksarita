import sys,re,os
H=os.path.dirname(os.path.abspath(__file__))
def n(t):
    t=re.sub(r'[¹²³⁴⁵⁶⁷⁸⁹]|\[[०-९]+\]|\(\?\)','',t); t=re.sub(r'-\s*(?:/|\n)\s*','',t); return re.sub(r'[\s/।॥|,;:“”‘’—–-]','',t).replace('ꣳ','ं')
for g in sys.argv[1:]:
    s=open(f'{H}/{g}-upanishad/{g}.md',encoding='utf-8').read(); W=n(''.join(l.split('\t')[3] for l in open(f'{H}/{g}-upanishad/witness.tsv',encoding='utf-8'))); bad=0; dw=0
    for b in re.split(r'(?m)^## ',s)[1:]:
        r=b.split('\n')[0]; sk=n(b.split('\n',1)[1].split('\nEN')[0]); en=re.search(r'(?m)^EN \(ours\): (.*)$',b)[1]; ck=re.search(r'(?m)^Check: (.*)$',b)[1]
        for k in ('@EN@','@WPAGE@','@WIT@'):
            if k in b: print(g,r,'left open',k); bad+=1
        m=re.search(r'[—–!]|--|[^\x00-\x7f]',en)
        if m: print(g,r,'character in the English:',repr(m[0]),en[max(0,m.start()-20):m.end()+20]); bad+=1
        w=ck.split(' Witness: ')[1].split(': ',1)[1]; dw+='differs in words' in w
        if not w.endswith('.') : print(g,r,'no full stop'); bad+=1
        for c in re.split(r';|, (?=\S*[\u0900-\u097f])',w.replace('differs in words, reading ','').rstrip('.')):
            m=re.match(r'\s*([\u0900-\u097f ]+?) for ([\u0900-\u097f ]+?)(?:$| (?=[a-z(]))',c)
            if m:
                if n(m[1]) not in W: print(g,r,'not in the witness:',m[1]); bad+=1
                if n(m[2]) not in sk: print(g,r,'not in our text:',m[2]); bad+=1
            else:
                for x in re.findall(r'[\u0900-\u097f]+(?: [\u0900-\u097f]+)*',c):
                    if n(x) not in W and n(x) not in sk: print(g,r,'in neither:',x); bad+=1
    nt=f'{H}/{g}-upanishad/notes.md'
    if not os.path.exists(nt): print(g,'no notes.md'); bad+=1
    else:
        for i,l in enumerate(open(nt,encoding='utf-8'),1):
            if len(l)>119 or re.search(r'[—–]|--|!',l): print(g,'notes line',i,'too long or a dash or an exclamation mark'); bad+=1
    print(g,'passages differing in words:',dw,'; problems:',bad)
