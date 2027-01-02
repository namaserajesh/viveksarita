# small corrections to the built verse files after the page was looked at again (run once per text)
import re
S='/tmp/claude-0/s/733039221461/scratchpad/new/'
AG='the two reads agreeing on every letter.'
def ed(slug,n,pairs):
    p=f'{S}{slug}-upanishad/{slug}.md'; s=open(p,encoding='utf-8').read(); i=s.index(f'\n## {n}\n'); j=s.find('\n## ',i+5); j=j if j>0 else len(s); b=s[i:j]
    for a,c in pairs: assert b.count(a)==1,(slug,n,a,b.count(a)); b=b.replace(a,c)
    open(p,'w',encoding='utf-8').write(s[:i]+b+s[j:])
DOT='the two reads differing in one mark: a dot stands over {w} in this scan, whose pages have dots of the same size in the margins and over other letters that can carry none; it is taken as a mark of the scan, and {st} is stored.'
ed('paramahamsa',3,[(AG,DOT.format(w='the last letter of एकदण्डी',st='एकदण्डी'))])
ed('paramahamsa',4,[(AG,DOT.format(w='the न before नमस्कारो',st='न'))])
ed('paramahamsaparivrajaka',1,[(AG,DOT.format(w='the first letter of भगवन्',st='भगवन्'))])
ed('paramahamsaparivrajaka',2,[(AG,'the two reads differing in two marks: one reader keyed योनिरृत्वियो for योनिर्ऋत्वियो, two ways to write one sign, and one saw a dot over वाचा, which is taken as a mark of the scan like the dots in its margins.')])
ed('paramahamsaparivrajaka',3,[('printed pp. 163 and 165','printed pp. 163 to 165'),('leaves n187 and n189','leaves n187 to n189')])
ed('paramahamsaparivrajaka',5,[('सच्चिदानन्दाद्वयचिद्घनः संपूर्णानन्दैकबोधो','सच्चिदानन्दाद्वयचिद्धनः संपूर्णानन्दैकबोधो'),(' The print has सच्चिदानन्दाद्वयचिद्धनः, a slip of type; सच्चिदानन्दाद्वयचिद्घनः is stored, with the witness.',''),('it adds स before सच्चिदानन्दाद्वयचिद्घनः','it reads सच्चिदानन्दाद्वयचिद्घनः, with स before it, for सच्चिदानन्दाद्वयचिद्धनः')])
ed('kshurika',15,[(AG,AG+' The print sets both a dot and ञ् in नाडिसंञ्चये, stored as printed.')])
ed('hamsa',3,[('भुक्तिमुक्तिफलप्रदम् is stored, with the witness.','भुक्तिमुक्तिफलप्रदम् is stored, with the witness and with the commentary under it, which explains भुक्ति and then मुक्ति.')])
