import sys;sys.path.insert(0,'.')
from args import *
name={n:a for a in seen for t,n in seen[a]}
for n in sys.argv[1:]:
    a=inv.get(n) or name.get(n); print(n,hex(a or 0),'callers',[G[c]['names'][0] for c in G[a]['callers']] if a in G else '', 'taken',[G[c]['names'][0] for c in G[a]['taken']] if a in G else '')
