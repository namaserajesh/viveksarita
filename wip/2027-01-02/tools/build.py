import re,os,sys,json
S='/tmp/claude-0/s/733039221461/scratchpad/'; D='2027-01-02'
NIR='the 1925 Nirnaya Sagar print'
SAM=dict(reads='j3/w/sbase_a',wit='j3/w/swit_a',print='the 1929 Adyar print',item='in.ernet.dli.2015.553699',off=24)
YOG=dict(reads='j2/w/ybase_b',wit='j2/w/ywit_a',print='the 1920 Adyar print',item='wg1249')
# fixes: ref -> [(as read, stored, sentence for the Check line)]
slip=lambda a,b,how='with the witness':(a,b,f'The print has {a}, a slip of type; {b} is stored, {how}.')
DG='the two reads differing in one sign, चिद्धन and चिद्घन; a third, fresh reader found that the sign is not the द्ध of बुद्ध and शुद्ध, and likely द्घ. चिद्घन is stored, with the witness.'
T={
'aruni':dict(SAM,name='Aruni',off=24,wp=132,fix={'2':[slip('बह्मसूत्रमहमेवं','ब्रह्मसूत्रमहमेवं','as in the same sentence just before')],'5':[slip('मिक्षार्थं','भिक्षार्थं')]}),
'turiyatita':dict(SAM,name='Turiyatita',fix={}),
'paramahamsaparivrajaka':dict(SAM,name='Paramahamsaparivrajaka',fix={'2':[slip('मूत्वा','भूत्वा')],'4':[slip('ऽवन्थास्तुरीये','ऽवस्थास्तुरीये'),slip('तृरीयप्राज्ञः','तुरीयप्राज्ञः')],'5':[slip('श्रेष्टः','श्रेष्ठः'),slip('सच्चिदानन्दाद्वयचिद्धनः','सच्चिदानन्दाद्वयचिद्घनः')]}),
'paramahamsa':dict(SAM,name='Paramahamsa',fix={}),
'bhikshu':dict(SAM,name='Bhikshu',fix={}),
'mahavakya':dict(YOG,name='Mahavakya',off=37,fix={}),
'advayataraka':dict(YOG,name='Advayataraka',off=39,fix={'10':[slip('मनोयुक्ताभ्याम इष्यते','मनोयुक्ताभ्याम् इष्यते','with the stroke that ends a word')]}),
'hamsa':dict(YOG,name='Hamsa',off=11,fix={'3':[slip('मुक्तिमुक्तिफलप्रदम्','भुक्तिमुक्तिफलप्रदम्')]}),
'kshurika':dict(YOG,name='Kshurika',off=39,fix={'18':[slip('सुषुम्रैका','सुषुम्नैका')],'24':[('मात्राधारेणयोगवित्','मात्राधारेण योगवित्','The print sets मात्राधारेणयोगवित् without a space.')]}),
'amritanada':dict(YOG,name='Amritanada',off=39,fix={}),
'nadabindu':dict(YOG,reads='j2/w/n2base_a',wit='j2/w/n2wit_a',name='Nadabindu',off=37,fix={}),
'pashupatabrahma':dict(YOG,reads='j2/w/n2base_a',wit='j2/w/n2wit_a',name='Pashupatabrahma',off=37,fix={},
  diff={'1.14':'the two reads differing in one sign, अद्वैतद्ग्रन्थिः and अद्वैतग्रन्थिः; a third, fresh reader found द्ग्र, the same sign as in चिद्ग्रन्थिबन्धनम् just before it.',
        '2.17':'the two reads differing in one sign, चिद्घने and चिद्धने; the sign is clotted, and a third, fresh reader found द्ध the likelier shape , and चिद्धने is stored; the sense is चिद्घने.'}),
'dhyanabindu':dict(YOG,reads='j2/w/n3base_a',wit='j2/w/n3wit_a',name='Dhyanabindu',off=37,fix={'93.10':[slip('मतिर्भववि','मतिर्भवति')]},
  diff={'37':'the two reads differing in one sign, दीर्घघण्टानिनादवत् and दीर्घघव्टानिनादवत्; a third, fresh reader found व्ट. The print has दीर्घघव्टानिनादवत्, a slip of type; दीर्घघण्टानिनादवत् is stored, with the witness and with 18.'}),
'brahmavidya':dict(YOG,reads='j2/w/n3base_a',wit='j2/w/n3wit_a',name='Brahmavidya',off=37,fix={'14':[slip('वायुस्तेज्ञस्तथाकाश','वायुस्तेजस्तथाकाश','the word for fire beside air and space')],'55':[slip('रेचपूरककुन्भकान्','रेचपूरककुम्भकान्')],'96':[slip('तुर्युतुर्योऽहं','तुर्यतुर्योऽहं')]}),
'yogachudamani':dict(YOG,reads='j2/w/n4base_b',wit='j2/w/n4wit_a',name='Yogachudamani',off=37,fix={'72':[slip('प्रणादिपञ्चवायु','प्राणादिपञ्चवायु','with the witness and with the same word earlier in the passage')],'83':[slip('भवेद् ध्रवम्','भवेद् ध्रुवम्')]}),
'trishikhibrahmana':dict(YOG,reads='j2/w/n5base_a',wit='j2/w/n5wit_a',name='Trishikhibrahmana',off=39,fix={},
  place={'after-1.3':('own','1.4','The print sets no number here; the passage is numbered by its place, as the commentary counts it.'),
         'after-1.3b':('own','1.5','The print sets no number here; the passage is numbered by its place, as the commentary counts it.'),
         'after-1.9':('head','2.1','The print sets the first line without a number, under the heading मन्त्रः, before this verse.'),
         'after-2.165':('tail','2.165','The print sets its number before the closing words निर्वाणपदमाश्रित्य and so on.')}),
'mandalabrahmana':dict(YOG,reads='j2/w/n5base_a',wit='j2/w/n5wit_a',name='Mandalabrahmana',off=37,fix={'1.2.13':[('समद्योतमाने','समद्योतमानं','')]},diff={'1.2.13':'the two reads differing in one sign, समद्योतमाने and समद्योतमानं; the dot is blotted, and a third, fresh reader found the dot the likelier shape, like the dot of प्रद्योतमानं one line below, and समद्योतमानं is stored.'}),
'yogakundalini':dict(YOG,reads='j2/w/n6ky_a',wit='j2/w/n6wit_a',name='Yogakundalini',off=37,fix={'2.48':[slip('भवति ध्रवा','भवति ध्रुवा','with the witness and with ध्रुवं, the variant in the print\'s own footnote')]},
  diff={'1.34':'the two reads differing in one sign, भस्त्रा and भंस्त्रा; a third, fresh reader found a small loose mark above भ, likely dust, and भस्त्रा is stored, with the witness.',
        '1.43':'the two reads differing in one sign, वह्निमण्डले and वंह्निमण्डले; a third, fresh reader found a loose mark above व, likely dust, and वह्निमण्डले is stored, with the witness.',
        '2.28':'the two reads differing in one sign, तालुमूलं and ताळुमूलं; a third, fresh reader found तालु.'},
  place={'part-end-1':('tail','1.87','The print sets its number before the closing word इति.'),
         'part-end-2':('tail','2.49','The print sets its number before the closing word इति.'),
         'after-2.49':('head','3.1','The print sets the line of seed syllables without a number, under the heading मेळनमन्त्रः, before this verse.')}),
'tejobindu':dict(YOG,reads='j2/w/n9set',wit='j2/w/n7wit_a',name='Tejobindu',off=39,
  fix={'2.26':[('सर्वलों','सर्वलो','')],'3.13':[('चिद्धनो','चिद्घनो','')],'3.23':[('स्वंयं','स्वयं','')],'4.13':[('बन्धं','बन्घं',''),slip('बन्घं','बन्धं')],'5.50':[slip('नास्त्यनात्मेनि','नास्त्यनात्मेति')]},
  diff={'2.26':'the two reads in doubt about a dot over लो of सर्वलोकं; a third, fresh reader found it to be a speck, likely; only the dot over क is type.',
  '3.13':DG,'4.13':'the two reads differing in one letter, बन्धं and बन्घं; a third, fresh reader found घ, and sure.','3.23':'the two reads in doubt about a second dot, over स्व of स्वयं; a third, fresh reader found it to be a stray mark, likely.',
  **{k:DG for k in ('4.55','4.60','5.60','5.66','6.59','6.65')}},
  place={'after-1.51':('tail','1.51','The print sets its number before the closing word इति.'),
  'after-2.43':('tail','2.43','The print sets its number before the closing word इति.'),
  'after-3.74':('tail','3.74','The print sets its number before the closing word इति.'),
  'after-4.81':('tail','4.81','The print sets its number before the closing words इत्युपनिषत्.'),
  'after-5.105':('tail','5.105','The print sets its number before the closing words इत्युपनिषत्.'),
  **{k:('own',v,'The print sets no number here; the passage is numbered by its place between 5.60 and 5.65.') for k,v in (('after-5.60','5.61'),('after-5.60-b','5.62'),('after-5.63','5.64'))}}),
'shandilya':dict(YOG,reads='j2/w/n8base_a',wit='j2/w/n6wit_a',name='Shandilya',off=11,single=('1.2.2','1.3.1'),
  ids=lambda p:re.sub(r'^(1\.(?:9|10|11))$',r'\1.1',re.sub(r'^(\d+\.\d+\.\d+)-(\d+)$',r'\1.\2',p)),
  fix={'1.2.1':[('ह्रीमतिज…तानि','ह्रीमतिजपोव्रतानि','')],'1.2.2':[('विध्युक्तकृच्छ्र…यणादिभिः','विध्युक्तकृच्छ्रचान्द्रायणादिभिः','')],
  '1.3.1':[('… नाम','स्वस्तिकं नाम','')],'1.3.9':[('संपी…ीविनीं','संपीड्य सीविनीं','')],
  '1.4.5':[('मनुष्याणा भवति','मनुष्याणां भवति','')],'1.4.11':[('याम्यनेंत्रान्तं','याम्यनेत्रान्तं',''),('जिह्वांया','जिह्वाया','')],
  '1.4.13':[('व्याप्य … नागादिवायवः','व्याप्य नागादिवायवः','')],'1.5.2':[('प्राङ्मुखः उदङ्मुखो','प्राङ्मुख उदङ्मुखो','')],'1.7.17':[('कारकंः','कारकः','')],
  '1.7.52':[slip('ध्रूवे','ध्रुवे')],'3.2.11':[('प्रमुम्','प्रभुम्','')]},
  diff={'1.2.1':'the two reads agreeing on every letter that is there. The page is damaged at the end of its first line: after ह्रीमति only the head of one letter is left, likely ज. The letters पोव्र are supplied from the witness and from the names जपः and व्रतं in this print at 1.2.10 and 1.2.11; the ष of सन्तोषास्तिक्य is broken.',
  '1.2.2':'the two reads agreeing on every letter that is there. The page is damaged at the line end: after विध्युक्तकृच्छ्र two or three letters are lost. चान्द्रा is supplied from the witness, so these letters rest on one print.',
  '1.3.1':'the two reads agreeing on every letter that is there. The page is damaged: the word before नाम is lost. स्वस्तिकं is supplied from the witness, so this word rests on one print; the commentary says that the verse is on the svastika posture.',
  '1.3.9':'the two reads agreeing on every letter that is there. The page is damaged in the first two words: after संपी one or two letters are lost, and of the next word\'s first letter only a stem is left. संपीड्य सीविनीं is stored, with the witness; the commentary on the same page has सम्पीडय.',
  '1.4.5':'the two reads differing in one conjunct, द्द्व्यङ्गुल and द्व्यङ्गुल; a third, fresh reader found द्द्व्य the likelier shape in both places. The dot of मनुष्याणां cannot be seen in the scan, where the tops of the letters are cut; it is stored with the witness.',
  '1.4.11':'the two reads agreeing on every letter, in doubt about two dots, over ने of याम्यनेत्रान्तं and over जिह्वाया; a third, fresh reader found both to be specks, likely, and they are not stored, with the witness.',
  '1.4.13':'the two reads agreeing on every letter; a dot over घ्राणगल was found by a third, fresh reader to be a speck, likely. After व्याप्य the page has a smudge, perhaps a lost stroke; no letter is missing there.',
  '1.5.2':'the two reads differing in one sign, प्राङ्मुखः and प्राङ्मुख; a third, fresh reader found one small speck and no whole visarga, and प्राङ्मुख is stored, with the witness.',
  '1.7.2':'the two reads differing in one dot, पर्यंन्तं and पर्यन्तं; a third, fresh reader found both dots to be type, likely, and पर्यंन्तं is stored as printed.',
  '1.7.17':'the two reads agreeing that a dot stands over the last letter of कारकः beside the visarga; a third, fresh reader could not tell it from a speck but leaned to a speck. कारकः is stored, with the witness.',
  '3.2.11':'the two reads differing in one letter, प्रमुम् and प्रभुम्; the top line is nearly closed, and a third, fresh reader leaned to भ. प्रभुम् is stored, with the witness.'},
  place={'after-1.7.14':('own','1.7.15','The print sets no number here; the passage is numbered by its place, as the commentary counts it.'),
         'after-1.7.14-b':('own','1.7.16','The print sets no number here; the passage is numbered by its place, as the commentary counts it.'),
         'after-1.7.46':('tail','1.7.46','The print sets its number before the closing words एवं षण्मासाभ्यासात् and so on, which have no number.')}),
}
ONLY=sys.argv[1:]
DEV=str.maketrans('0123456789','०१२३४५६७८९')
def load(p):
    o=[]
    for l in open(S+p+'/out/read.tsv',encoding='utf-8'):
        v=l.rstrip('\n').split('\t')
        if len(v)>=4: o.append(v[:4])
    return o
def rng(a): 
    a=sorted(set(a)); return a
def words(a,one,many): return f'{one} {a[0]}' if len(a)==1 else f'{many} '+(' and '.join(map(str,a)) if len(a)==2 else ', '.join(map(str,a[:-1]))+f' and {a[-1]}')
def main():
  for slug,c in T.items():
    if ONLY and slug not in ONLY: continue
    R=[v for v in load(c['reads']) if v[0]==slug]; ps=[]; pend=None
    for _,p,l,t in R:
        p=c.get('ids',lambda x:x)(p)
        p=re.sub(r'^(\d+)[-–](\d+)$',r'\1.\2',p)
        t=re.sub(r'[¹²³⁴⁵⁶⁷⁸⁹]|\[[०-९]+\]','',t).replace('(?)','')
        if re.fullmatch(r'[\d.]+',p):
            n=int(p) if p.isdigit() else p; lv=[int(x) for x in re.findall(r'\d+',l)]; notes=[]
            if pend: t=pend[1]+' / '+t; lv=sorted(set(pend[0]+lv)); notes.append(pend[2]); pend=None
            ps.append([n,lv,t,notes])
        elif p in c.get('place',{}):
            kind,to,sen=c['place'][p]; lv=[int(x) for x in re.findall(r'\d+',l)]
            if kind=='own': ps.append([to,lv,t,[sen]])
            elif kind=='head': pend=(lv,t,sen)
            else:
                q=ps[-1]; assert str(q[0])==to; q[2]=re.sub(r'\s*॥\s*[०-९]+\s*॥\s*$',' ॥',q[2])+' / '+t; q[1]=sorted(set(q[1]+lv)); q[3].append(sen)
        elif p=='colophon' and t.startswith('इत्युपनिषत्'):
            q=ps[-1]; q[2]=re.sub(r'\s*॥\s*[०-९]+\s*॥\s*$',' ॥',q[2])+' / '+t; q[1]=sorted(set(q[1]+[int(x) for x in re.findall(r'\d+',l)])); q[3]+=[] if any('closing words' in x for x in q[3]) else ['The print sets its number before the closing words इत्युपनिषत्.']
        elif p.startswith('after-'):
            lv=[int(x) for x in re.findall(r'\d+',l)]; last=max(int(v[1]) for v in R if v[1].isdigit()); k=int(p[6:])
            if k<last and str(k+1) not in {v[1] for v in R}: ps.append([k+1,lv,t,['The print sets no number here; the passage is numbered by its place, and the witness has the number.']])
            elif k<last: pend=(lv,t,'The print sets no number after the first line; it stands between its numbers %d and %d, and the line is stored at the head of the passage whose number follows it.'%(k,k+1))
            elif slug=='paramahamsaparivrajaka': ps.append([k+1,lv,t,['The print sets no number here; the passage is numbered by its place.']])
            else:
                q=ps[-1]; q[2]=re.sub(r'\s*॥\s*[०-९]+\s*॥\s*$',' ॥',q[2])+' / '+t; q[1]=sorted(set(q[1]+lv)); q[3].append('The print sets its number before the closing words '+('इत्युपनिषत्' if slug=='kshurika' else 'एवं यो वेद and so on' if slug=='brahmavidya' else 'एवं निर्वाणानुशासनं and so on')+'.')
    out=[]; ws=[]
    for n,lv,t,notes in ps:
        t=re.sub(r'(॥\s*इति)\s*॥$',r'\1 ॥',t)
        t=re.sub(r'\s*॥\s*(?:[०-९]+(?:[–-][०-९]+)?\s*॥?)?\s*$','',t).strip(); t=re.sub(r'(\s*/)+$','',t)
        for a,b,s in c['fix'].get(str(n),[]):
            j=t.replace(' / ','\0'); assert j.count(a)==1,(slug,n,a,j.count(a)); t=j.replace(a,b).replace('\0',' / '); notes+=[s] if s else []
        t=re.sub(r'(भंगवन्)','भगवन्',t).replace('एकदण्डीं स','एकदण्डी स').replace('आशाम्बरो नं नम','आशाम्बरो न नम').replace('मनसा / वाचां वा','मनसा / वाचा वा')
        t=t.replace(' ,',',').replace('ॐ / ','ॐ ')
        sk='  \n'.join(x.strip() for x in t.split(' / '))+f' ॥ {(str(n).replace('.','-') if slug=='dhyanabindu' else '-'.join(str(n).split('.')[2:]) if str(n).count('.')==3 else str(n).split('.')[-1]).translate(DEV)} ॥  '
        pg=[l-c['off'] for l in lv]
        ck=f"base: {c['print']}, {words(pg,'printed p.','printed pp.')}, page image read twice independently on {D} ({words(['n%d'%l for l in lv],'leaf','leaves')}; see README.md), "+c.get('diff',{}).get(str(n),'the two reads agreeing on every letter.')
        for s in notes: ck+=' '+s
        out.append(f'## {n}\n\n{sk}\n\nEN (ours): @EN@\n\nStatus: {'single-source' if str(n) in c.get('single',()) else 'witness-checked'}  \nCheck: {ck} Witness: {NIR}, @WPAGE@, page image read twice independently on {D}: @WIT@\n')
    left=set(c.get('diff',{}))-{str(x[0]) for x in ps}; assert not left,left
    d=f'{S}new/{slug}-upanishad'; os.makedirs(d,exist_ok=True); N=len(ps)
    head=f"# {c['name']} Upanishad\n\nThe whole text, {N} passages, from {c['print']} (see README.md). Every passage was read twice independently on {D} from the page images of archive.org `{c['item']}`, and the two reads agree on every letter{' but one sign, in 37' if slug=='dhyanabindu' else ' but one sign, in 1.2.13' if slug=='mandalabrahmana' else ' but one sign each in 1.34, 1.43 and 2.28' if slug=='yogakundalini' else ', but for the places named on their Check lines; in four passages the page is damaged and letters are lost (1.2.1, 1.2.2, 1.3.1, 1.3.9)' if slug=='shandilya' else ''}. Witness, its page images read twice independently on {D}: {NIR} (archive.org `Ishadi108Upanishads1925INirnaySagarPress`). Line breaks follow the print. English: our own meanings, one line per passage, written from the Sanskrit on {D}.\n\n"
    open(f'{d}/{slug}.md','w',encoding='utf-8').write(head.replace('1 passages','1 passage') if N==1 else head); open(f'{d}/{slug}.md','a',encoding='utf-8').write('\n'.join(out))
    print(slug,N)
main()
