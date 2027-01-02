# pr.py BRANCH YN must should slug... : opens the pull request of new texts from the files of the current worktree
import sys,re,subprocess,json
S='/tmp/claude-0/s/733039221461/scratchpad/new/'; sys.path.insert(0,S)
from meta import M
br,yn,mu,sh,*sl=[x for x in sys.argv[1:] if x!='--dry']; R=[]; names=[]
yoga=M[sl[0]]['kind']=='Yoga'
for g in sl:
    v=open(f'scriptures/upanishads/{g}-upanishad/{g}.md',encoding='utf-8').read(); n=len(re.findall(r'(?m)^## [\d.]+$',v)); a=v.count('agrees in words.'); c=v.count('**Do not use in groups:**'); names.append(M[g]['id']); R.append(f"| {M[g]['id']} | {n} | {n-a} | {a} | {c} | {v.count('a slip of type;')} |")
t=' and '.join(names)+f" Upanishad{'s' if len(names)>1 else ''}, unreleased ({'E2' if yoga else 'E3'})"
b=f"""Part of #235, {('job 5' if yn[1:].isdigit() and int(yn[1:])>6 else 'job 2') if yoga else 'job 3'} of the work list of 2 January. Base: {M[sl[0]]['print']} (`{M[sl[0]].get('item') or ('wg1249' if yoga else 'in.ernet.dli.2015.553699')}`). Witness: the 1925 Nirnaya Sagar print.

Counts from the files:

| Text | Passages | Witness differs in words | Agrees in words | Cautions | Slips of type corrected and named |
|---|---|---|---|---|---|
"""+'\n'.join(R)+f"""

**How it was made**
- Stages 1 and 2: two blind readers for the base and two for the witness, each from enlarged page images, compared by script. Every status is `witness-checked`; nothing is `print-checked`.
- Stage 3: our English from the Sanskrit, with the printed commentary open beside it. The commentary is named in the notes and not stored.
- Stage 4: introduction, indexes and cautions. {'Every passage on breath, posture or the gaze has a caution, and the introduction says that it is not safe to try from a book.' if yoga else 'Caste rules, leaving a family, going without food and giving up the body each have a caution, with the way to help where a reader may be in danger.'}
- A fresh reviewer, who had written none of it, read every passage against the page and every English line against the Sanskrit: {mu} points that had to change, {sh} that could be better{', no wrong letter' if yn!='y10' else ''}. All are answered in this branch.

**Hidden:** `released: false`, layer `reading`, unit `parts`. No MAP row, no `Guide: yes`, no cover.
"""+({'y2':"""
**For your decision later, before these two are ever released:** the site shows a reader only the short label of a caution, not its words. The reviewer asks for two new labels, one for a person who thinks of hurting themselves or of dying, and one for breath and body practices. I added none. Both READMEs say so under "Not yet done".
""",'y7':"""
**Two small changes to texts already here (both hidden):**
- Bhikshu 2, 3 and 4 name a person who wants to starve or fast to death. They now show the label "Not for a time when you think of dying or of hurting yourself" in place of "A hard verse".
- Amritanada 14 names a person who harms or starves their body, and now shows that label too. The caution of Amritanada 13, which also speaks to such a reader, no longer says how holding the breath can kill.

**Letters worth knowing:** in Pashupatabrahma 1.14 and 2.17 the two readers differed in one sign each. The Check lines say how each was settled; 2.17 keeps चिद्धने as printed, like Maha 4.25 and Annapurna 2.11.
""",'y10':"""
**What the reviewer found in the Sanskrit:** the zero of a footnote mark left inside ह्योतं (2.4), and the number of 2.148 set twice. Both came from our script, not from the print, and both are mended. After that the stored letters were compared by script with both blind readings: no difference.

**For your decision, before this text is ever released:** 2.121 to 2.128 list signs by which, the text says, a person knows when they will die. Each caution now begins by saying that this is not true, but the site shows a reader only the short label. The reviewer proposes a new label: "Said to tell the time of death: not true, and no one can know it from this". I added none.
""",'y8':"""
**Letters worth knowing:** in Dhyanabindu 37 the two readers differed in one sign; the Check line says how it was settled. Brahmavidya has no number at 104 in the print; the passage is numbered by its place.

**For your decision later:** the reviewer asks for two new caution labels, "Asks for obedience to a teacher: you may ask, refuse, leave and tell" and "Says 'I am' of the self in all beings, not of one person". I added none.
"""}.get(yn,''))+"""
**Checks:** the eight are run on this branch and must end at 0 problems before it is merged. The result of this branch is in its own commit on top of `main`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_016nnJ3H36PJJgndjjdzJk4D
"""
open(S+'out/pr.md','w',encoding='utf-8').write(b)
if '--dry' in sys.argv: print(t,b); sys.exit()
print(subprocess.run(['gh','api','-X','POST','repos/namaserajesh/viveksarita/pulls','-f','title='+t,'-f','head='+br,'-f','base=main','-F','body=@'+S+'out/pr.md','--jq','[.number,.html_url,.head.sha]|@tsv'],capture_output=True,text=True))
