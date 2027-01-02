# reg.py STAGE slug...: build the folder of a new text and register it, in the worktree named by the current directory
import re,sys,os,json,textwrap
S='/tmp/claude-0/s/733039221461/scratchpad/new/'; sys.path.insert(0,S)
from meta import M
D='2027-01-02'
REPL=[]
def W(t,ind='',sub=None):
    for r in REPL:
        if r[0] in t: t=t.replace(r[0],r[1]); r[2]+=1
    return '\n'.join(textwrap.wrap(t,118,initial_indent=ind,subsequent_indent=('  ' if ind=='- ' else ind) if sub is None else sub,break_long_words=False,break_on_hyphens=False))
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
def J(a): return a[0] if len(a)==1 else ', '.join(a[:-1])+' and '+a[-1]
def rngs(a):
    a=sorted(set(a)); o=[]
    for x in a:
        if o and x==o[-1][1]+1: o[-1][1]=x
        else: o.append([x,x])
    return o
def sayr(a,pre=''):
    o=[]
    for x,y in rngs(a): o+=[f'{pre}{x}'] if x==y else ([f'{pre}{x} to {pre}{y}'] if y>x+1 else [f'{pre}{x}',f'{pre}{y}'])
    return J(o)
def agr(nd,na,d,g):
    d=[str(x) for x in d]; g=[str(x) for x in g]; q=lambda a: '' if len(a)>4 else (', passage ' if len(a)==1 else ', passages ')+J(a)+','
    t='the witness differs in words in '+str(nd)+(q(d) or ',')+' with the base kept and the reading on the Check line'
    return t+('; in '+str(na)+(q(g) or '')+' the two prints agree in words' if na else '')
def num(s): 
    o=[]
    for a,b in re.findall(r'(\d+)(?: to n?(\d+))?',s): o+=range(int(a),int(b or a)+1)
    return o
W10={0:'none',1:'one',2:'two',3:'three',4:'four',5:'five',6:'six',7:'seven',8:'eight',9:'nine',10:'ten',11:'eleven',12:'twelve'}
for slug in sys.argv[1:]:
    m=M[slug]; src=f'{S}{slug}-upanishad/'; dst=f'scriptures/upanishads/{slug}-upanishad/'; os.makedirs(dst,exist_ok=True)
    v=rd(src+slug+'.md'); notes=rd(src+'notes.md'); st=rd(src+'stage4.md'); front=json.loads(rd(src+'front.json')) if os.path.exists(src+'front.json') else {}
    REPL[:]=[[a,b,0] for a,b in front.get('repl',[])]; nomap='None is proposed' in ' '.join(st.split())
    caut=dict(l.split('\t') for l in rd(src+'cautions.tsv').strip().split('\n') if l)
    head,*bl=re.split(r'(?m)^(?=## [\d.]+$)',v); ids=[]; diff=[]; agree=[]; slips=[]; bp=[]; bl_=[]; wp=[]; marks=[]; out=[]
    for b in bl:
        n=re.match(r'## ([\d.]+)',b)[1]; ids.append(n); assert '@' not in b,(slug,n)
        ck=re.search(r'(?m)^Check: (.*)$',b)[1]; base,wit=ck.split(' Witness: ')
        bp+=num(re.search(r'printed pp?\. ([^(]*?), page image',base)[1]); bl_+=num(re.search(r'\(lea(?:f|ves) (.*?); see',base)[1])
        wp+=num(re.search(r'printed pp?\. ([^(]*?), page image',wit)[1])
        (agree if re.search(r': agrees in words\.$',wit) else diff).append(n)
        if 'slip of type' in base: slips+= [(n,a,c) for a,c in re.findall(r'The print has (\S+), a slip of type; (\S+(?: \S+)?) is stored',base)]
        if 'differing in' in base: marks.append(n)
        b=b.rstrip('\n')
        if n in caut: b+='\n\n**Do not use in groups:** '+caut[n]
        out.append(b+'\n')
    N=len(ids); nd,na=len(diff),len(agree)
    if marks: head=head.replace('and the two reads agree on every letter.',f"and the two reads agree on every letter but for {m.get('mk','a mark or two')} in {J(marks)}, named on the Check line{'s' if len(marks)>1 else ''} there.")
    wr(dst+slug+'.md',head.rstrip('\n')+'\n\n'+'\n'.join(out))
    P=lambda k: f"{k} passage"+('' if k==1 else 's'); nm=m['id']
    bpr=sayr(bp); blr=sayr(bl_,'n'); wpr=sayr(wp); wl=sayr([x+12 for x in wp],'n')
    pp=lambda a,r: ('p. ' if len(set(a))==1 else 'pp. ')+r; lf=lambda a,r:('leaf ' if len(set(a))==1 else 'leaves ')+r
    sec=lambda h,t: t.split(h,1)[1]
    R=[f'# {nm} Upanishad: the whole text\n']
    R.append(W(f"The *{nm} Upanishad*: {P(N)}, {m['kindof']}, in one file, [`{slug}.md`]({slug}.md).")+'\n')
    R.append(W(f"**Build status.** Stages 1 and 2 (ingest and check) done {D} from page images read that day, on the instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114) and the work list of {D} (Rajesh Namase; GitHub issue #235, part {'E2' if m['kind']=='Yoga' else 'E3'}). The base is the {m['print']}, as that list names it. Stage 3 (meanings) done {D}: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done {D}; {'no MAP row is added and none is proposed (see below)' if nomap else 'no MAP row is added, and MAP candidates are listed below'}. Stage 5 (a fresh-context review) done @REVDATE@. The introduction below is @INTRO@. The text is registered in `docs/texts.json` with `released: false`.")+'\n')
    t=f"**Name.** The base print heads the text {m['sa']}, and that is the registry's Devanagari title. The 1925 Nirnaya Sagar print "
    t+= (f"heads it {m['wsa']} too" if m['wsa']==m['sa'] else f"heads it {m['wsa']}")+f", adds ॥ {m['wn'][0]} ॥, its number in that book ({m['wn'][1]}), and closes the text {m['close']}."
    R.append(W(t+(' '+front['name'] if front.get('name') else ''))+'\n')
    R.append(W("**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the Guide with a `Guide: yes` line.")+'\n')
    intro=sec('## Introduction (DRAFT, not yet approved)',st).split('\n## ')[0].strip('\n')
    R.append('## Introduction (@INTROHEAD@)\n\n'+intro+'\n')
    R.append('## Numbering\n\n'+W(f"By passage number (`{nm} {ids[min(1,N-1)]}`). "+(front.get('numbering') or (f"The base print numbers its passages 1 to {N}. " if N>1 else "The base print sets the number 1 at the end of the one passage. ")+m['num']))+'\n')
    E=[f"**Base:** the text as printed in the {m['print']} (below), the Upanishad's text set in larger type above the commentary, printed {pp(bp,bpr)}. It is the base because it numbers its passages, {'has the commentary and names manuscript readings in its footnotes' if front.get('foot',True) else 'has the commentary; it sets no footnotes of variant readings in this text'}.",
       f"**The scan.** Read from archive.org `{m['item']}`, {lf(bl_,blr)} (leaf = printed page plus {m['off']}). "+("The title page carries the year 1929." if m['kind']=='Samnyasa' else "The year 1920 stands on the first leaf only (n0)."),
       f"**Two reads.** Every passage was read from the page images twice, independently ({D}), by two readers working separately, neither opening the other's transcription, the repository or an e-text, both told to copy misprints too. Compared by script, the two reads match on every letter of "+((f"all {P(N)}." if N>1 else 'the one passage.') if not marks else f"{'all but ' if N-len(marks) else ''}{J(marks)}"+f"{'' if N-len(marks) else ''}; there they differ in {'one sign' if 'mk' in m else 'a mark'}, which is named on the Check line.") ]
    if marks: E[-1]=E[-1].replace('match on every letter of all but '+J(marks)+';',f'match on every letter of {P(N)}, but for {m.get('mk','a mark or two')} in {J(marks)};')
    if slips: E.append(f"**Slips of type corrected with the help of the witness or of the words around them,** {W10.get(len(slips),len(slips))} in all, each named on its Check line: "+'; '.join(f"{n} {c}, printed {a}" for n,a,c in slips)+". A letter is corrected only where the print's letters cannot be read as they stand. Everything else is the base print's, odd forms included.")
    else: E.append("**No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.")
    E+=front.get('conv',[])
    E+=["**Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a Check line names every reading that differs in words.",
        "**Line breaks** follow the print. A hyphen at a line end is the print's.",
        "**Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a passage are kept.",
        f"**Not stored:** the peace chant, given by its first words only ({m['chant']}), the editor's topic headings above the passages{', his footnotes of variant readings,' if front.get('foot',True) else ''} and Upanishad Brahmayogin's commentary; and, from the 1925 Nirnaya Sagar print, the verse between its heading and its chant, the chant before and after the text, and its closing line."]
    only=re.split(r'(?m)^\**What only one print has:?\**:?\s*',notes); cl=re.split(r'(?m)^\**Caution leads:?\**:?\s*',only[0])
    R.append('## Edition and conventions\n\n'+'\n'.join(W(x,'- ') for x in E)+'\n')
    if len(only)>1: R[-1]+='\n**What only one print has, and other things worth telling.**\n\n'+only[1].strip('\n')+'\n'
    R.append(f"""## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | {m['vol']} (edition `{m['ed']}`), this text on printed {pp(bp,bpr)}, read from the page images of archive.org `{m['item']}` ({lf(bl_,blr)}) | Public domain (published {m['year']}); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed {pp(wp,wpr)} ({lf(wp,wl)}; leaf = printed page plus 12), page images read twice independently on {D} | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.
""")
    R.append(f"""## Verification

| Status | Count |
|---|---|
| print-checked | 0 (not given in this round: the highest status used is witness-checked) |
| witness-checked | {N} ({agr(nd,na,diff,[i for i in ids if i not in diff])}) |
| single-source | 0 |
| doubtful | 0 |

"""+W("A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness is not counted; a different letter in a word is, a likely misprint in either print included (the stricter reading of the rule, as in the Prashna), and so is a compound in one print against separate inflected words in the other. Both readers of the witness transcribed it separately. The page or pages named for the witness are those of its own passage that holds the words, so two neighboring passages here can name the same page turn.")+'\n\n'+W(f"**Passages where the witness differs in words, the base kept:** {', '.join(diff)}. Each reading is on that passage's Check line.")+'\n')
    ms=cl[0].strip('\n')
    R.append('## Meanings\n\n'+W(f"Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on {D} with the printed commentary open beside it; the commentary is named in the notes and not stored. No translation was opened while writing, and the lines have not yet been compared with a public-domain translation; that comparison is listed under Not yet done.")+'\n\n'+ms+'\n')
    R.append('## How to use a line'+sec('## How to use a line',st).rstrip('\n')+'\n')
    log=[f"**{D}, ingest.** Two readers transcribed the {P(N)} from the page images of the {m['print']}, each without seeing the other's work, and the two reads were compared by script"+(f" (they differ in {m.get('mk','a mark or two')} in {J(marks)})." if marks else ": no letter differs."),
         f"**{D}, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared by script: {P(nd)} differ{'s' if nd==1 else ''} in words (listed under Verification) and the rest only in spelling, sandhi, word division and dandas."]
    if na==0: log[-1]=log[-1].replace(' and the rest only in spelling, sandhi, word division and dandas','')
    log+=[f"**{D}, meanings.** English lines written from the Sanskrit, with the printed commentary open.",
          f"**{D}, stage 4.** Added by another writer: the introduction, How to use a line, the indexes, the do-not-use list and a caution line in the block of {P(len(caut))}, with the rows for `docs/caution-labels.tsv`.",
          f"**{D}, registration.** The text registered as unreleased in the `reading` layer.",'@REVIEW@']
    R.append('## Corrections log\n\n'+'\n'.join(W(x,'- ') for x in log)+'\n')
    R.append('## Not yet done\n\n'+('- **MAP rows:** none, and none is proposed; the reason is given above, under Do not use in groups.' if nomap else '- **MAP rows:** none yet; the candidates are listed above, under Do not use in groups.')+'\n- **Meanings against a public-domain translation**, as was done for the Prashna.\n'+''.join(W(x,'- ')+'\n' for x in front.get('todo',[])))
    wr(dst+'README.md','\n'.join(R))
    # registry
    p='docs/texts.json'; d=json.loads(rd(p))
    if not any(t['id']==nm for t in d['texts']):
        rec=dict(id=nm,name=f'{nm} Upanishad',short=nm,nav=None,in_sentence=f'the {nm} Upanishad',sa=m['sa'],attested=dst+'README.md',lang='sa',shelf='scriptures',folder=dst.rstrip('/'),url=f'scriptures/{slug}-upanishad',pigment=slug,icon=None,unit='parts',
          numbering=m['cite'] if 'cite' in m else (f"Cited by passage number: 2 is the second of the {N} passages of the {m['print']}. " if N>1 else f"Cited by passage number: the {m['print']} sets the whole text as passage 1. ")+m['num'],blurb=m['blurb'],aliases=m['al'],layer='reading',released=False,editions=[m['ed']],cover=None)
        k=max(i for i,t in enumerate(d['texts']) if t['id'] in ('Kalisantarana',*M)); d['texts'].insert(k+1,rec); wr(p,json.dumps(d,ensure_ascii=False,indent=1)+'\n')
    p='docs/editions.json'; d=json.loads(rd(p)); e=next((x for x in d['editions'] if x['id']==m['ed']),None)
    wline=f"{nm} printed {pp(wp,wpr)}"; cline=f"{nm} printed {pp(bp,bpr)}"
    if not e:
        ti=re.sub(r'\*','',m['vol']); e=dict(id=m['ed'],title=ti,host=f"a scan on the Internet Archive (item {m['item']}), read from the page images",url=f"https://archive.org/details/{m['item']}",permalink=None,revisions=[],retrieved=D,license='Public domain',license_url=None,
          attribution=f"The {m['kind']} Upanishads, ed. {'A. Mahadeva Sastri' if m['kind']=='Yoga' else 'T. R. Chintamani Dikshit'} (Adyar Library, Madras, {m['year']}); public domain, credited by choice.",
          witnesses=["Ishadyashtottarashatopanishadah, ed. Panshikar, Nirnaya Sagar Press, 1925 (archive.org Ishadi108Upanishads1925INirnaySagarPress), "+wline+", read twice"],
          changes=f"Since {D} the base of these whole Upanishads (scriptures/upanishads/), the Upanishad text only, read twice from the page images: {cline}. The commentary is not stored. See each text's corrections log.",log=dst+'README.md',note=f"Printed in {m['year']} ("+("its title page carries the year" if m['kind']=='Samnyasa' else "the year stands on the first leaf of the scan")+"); public domain as a work published before 1930.")
        k=next(i for i,x in enumerate(d['editions']) if x['id']=='adyar-vaishnava-upanishads-1923'); d['editions'].insert(k+1,e)
    elif wline not in e['witnesses'][0]:
        e['witnesses'][0]=e['witnesses'][0].replace(', read twice',', '+wline+', read twice'); e['changes']=e['changes'].replace('. The commentary is not stored','; '+cline+'. The commentary is not stored')
    wr(p,json.dumps(d,ensure_ascii=False,indent=1)+'\n')
    p='web/css/tokens.css'; s=rd(p)
    if f'[data-pig="{slug}"]' not in s: a='[data-pig="kalisantarana"]'; assert s.count(a)==1; s=s.replace(a,a+f', [data-pig="{slug}"]'); wr(p,s)
    p='scriptures/README.md'; s=rd(p)
    if f'{slug}-upanishad/README' not in s:
        L=s.split('\n'); k=max(i for i,l in enumerate(L) if l.startswith('| Upanishads |')); L.insert(k+1,f"| Upanishads | [{nm} Upanishad](upanishads/{slug}-upanishad/README.md) | {N} (the whole text; unreleased: Sanskrit and our English, indexes and caution lines done) | passage (`{nm} {ids[min(1,N-1)]}`) |")
        k=next(i for i,l in enumerate(L) if l.startswith('Every other text keeps the default rule')); L.insert(k,f"The whole {nm} Upanishad ({D}, unreleased) is in the `reading` layer, with no `Guide: yes` lines yet.")
        k=max(i for i,l in enumerate(L) if re.match(r'\| \w[\w ]* Upanishad \(whole text',l)); L.insert(k+1,f"| {nm} Upanishad (whole text, {D}; the {m['print']} read twice, the 1925 Nirnaya Sagar print twice, unreleased) | {N} ({nd} with a recorded witness variant and the base kept"+(f", {na} where the two prints agree in words" if na else '')+") | 0 | 0 | 0 (not given in this round) |")
        wr(p,'\n'.join(L))
    bad=[r[0] for r in REPL if r[2]!=1]; print('   REPL not used once:',bad) if bad else None
    print(slug,N,'passages',nd,'differ',na,'agree;',len(caut),'cautions; slips',len(slips),'marks',marks)
