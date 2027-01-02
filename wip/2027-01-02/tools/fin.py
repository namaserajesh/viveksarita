# fin.py "<findings sentence>" slug... : full build of the texts in the current worktree, from a clean tree
import sys,subprocess,re,textwrap
S='/tmp/claude-0/s/733039221461/scratchpad/new/'; sys.path.insert(0,S)
from meta import M
D='2027-01-02'; rev=sys.argv[1]; sl=sys.argv[2:]
subprocess.run('git checkout -q . && git clean -fdq scriptures',shell=True,check=True)
print(subprocess.run(['python3',S+'reg.py',*sl],capture_output=True,text=True,check=True).stdout)
def W(t,i='- ',s='  '): return '\n'.join(textwrap.wrap(t,118,initial_indent=i,subsequent_indent=s,break_long_words=False,break_on_hyphens=False))
n=[]; cau=0
for g in sl:
    p=f'scriptures/upanishads/{g}-upanishad/README.md'; s=open(p,encoding='utf-8').read()
    i=s.index('**Build status.**'); j=s.index('\n\n',i); b=' '.join(s[i:j].split()).replace('@REVDATE@',D).replace('@INTRO@','approved after cross review (see the Corrections log)'); s=s[:i]+W(b,'','')+s[j:]
    s=s.replace('@INTROHEAD@','approved after cross review; Rajesh Namase, 2026-12-29')
    s=s.replace('- @REVIEW@',W(f"**{D}, review.** A fresh reviewer who had written none of the text compared every passage with the page, every English line with the Sanskrit, and the introduction, the indexes, the cautions and this file with the passages. {rev} With that the introduction is approved after cross review, by the rule of 2026-12-29 (Rajesh Namase)."))
    assert '@' not in s,(g,re.findall(r'.{20}@.{20}',s)); open(p,'w',encoding='utf-8').write(s)
    v=open(f'scriptures/upanishads/{g}-upanishad/{g}.md',encoding='utf-8').read(); k=len(re.findall(r'(?m)^## [\d.]+$',v)); c=v.count('**Do not use in groups:**'); n.append((M[g]['id'],k)); cau+=c
print(subprocess.run(['python3','-B',S+'reg2.py',*sl],capture_output=True,text=True,check=True).stdout)
m=M[sl[0]]; names=' and '.join(x for x,_ in n); tot=sum(k for _,k in n)
e=W(f"{names} Upanishad{'s' if len(n)>1 else ''}, unreleased, {' and '.join(str(k) for _,k in n)} passage{'s' if tot>1 else ''} (GitHub issue #235, part {'E2' if m['kind']=='Yoga' else 'E3'}): the Sanskrit of the {m['print']} read twice, blind, from the page images, the 1925 Nirnaya Sagar print read twice as the witness, our English, the introduction{'s' if len(n)>1 else ''}, indexes and {cau} caution line{'s' if cau>1 else ''}. A fresh reviewer read all of it. {'It teaches the cutting of the tongue and a further injury, never to be done by anyone, and the introduction opens with that. None of its breath practices is safe to try from a book.' if sl==['yogakundalini'] else 'None of the practices in '+('them' if len(n)>1 else 'it')+' is safe to try from a book, and the introduction'+('s say' if len(n)>1 else ' says')+' so.' if m['kind']=='Yoga' else 'Leaving a family, caste rules and giving up the body are named and answered, and are never offered as advice.'}")
p='CHANGELOG.md'; s=open(p,encoding='utf-8').read(); h='## [Unreleased]\n\n### Added\n'; assert s.count(h)==1; open(p,'w',encoding='utf-8').write(s.replace(h,h+e+'\n'))
print(e)
