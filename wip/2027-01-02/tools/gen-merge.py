# merge.py PR LABEL WORKTREE id... : merges only if the eight checks are clean on the head, CI is green on it, no conflict, no comments waiting, texts hidden
import sys,json,re,subprocess as sp
pr,lab,wt,*ids=sys.argv[1:]; S='/tmp/claude-0/s/733039221461/scratchpad/'; R='repos/namaserajesh/viveksarita/'
def gh(*a): return json.loads(sp.run(['gh','api',*a],capture_output=True,text=True,check=True).stdout)
def git(*a): return sp.run(['git','-C',S+wt,*a],capture_output=True,text=True,check=True).stdout.strip()
def stop(m): print('NOT MERGED:',m); sys.exit(1)
c=open(S+f'gen/{lab}.chk').read(); print(c)
for r in (r'check_index:\s+0 problem\(s\)',r'check_meter:.*(?<!\d)0 line\(s\) flagged',r'build_graph:\s+graph up to date',r'build_layout:.*up to date',r'build_site:\s+\d+ page\(s\) written',r'check_site:\s+0 problem\(s\)',r'check_ask:.*; 0 problem\(s\)',r'pass 425 # fail 0'):
    if not re.search(r,c): stop('check '+r)
p=gh(R+'pulls/'+pr); h=p['head']['sha']
if git('rev-parse','HEAD')!=h or git('status','--porcelain'): stop('the tested tree is not the head of the pull request')
k=gh(R+f'commits/{h}/check-runs')['check_runs']
if not k or any(x['conclusion']!='success' for x in k): stop('CI '+str([(x['name'],x['status'],x['conclusion']) for x in k]))
if p['comments'] or p['review_comments']: stop('comments to read')
if not p['mergeable'] or p['mergeable_state']!='clean': stop('state '+str(p['mergeable_state']))
d=json.loads(git('show',h+':docs/texts.json')); t=d.get('texts',d) if isinstance(d,dict) else d; t=t.values() if isinstance(t,dict) else t
r={x['id']:x.get('released') for x in t if isinstance(x,dict) and x.get('id') in ids}; print(r)
if len(r)!=len(ids) or any(v is not False for v in r.values()): stop('released')
git('fetch','-q','origin','main')
if git('merge-tree','--write-tree','origin/main',h).split('\n')[0]!=git('rev-parse',h+'^{tree}'): stop('the merged result would differ from the tested tree: merge main first')
m=gh('-X','PUT',R+f'pulls/{pr}/merge','-f','merge_method=merge','-f','sha='+h); git('fetch','-q','origin','main')
print('MERGED',pr,m['sha'],'| difference from the tested tree:',git('diff','--stat','origin/main',h) or 'none')
