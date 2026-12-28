import pickle,struct,bisect,collections,re,subprocess
from map2q import rd,raw,segs,segw,seen,S as SY,ptr
F0,_,_=pickle.load(open('F.pkl','rb')); fd=pickle.load(open('fde.pkl','rb'))
isLC=lambda n:n.startswith(('.LC','_LC','$LC'))
fn={a:n//4 for a,n in fd.items()}
rng=[(0x80000180,0x80000800),(0x8002fdf0,0x800404ff),(0x80052584,0x80052c80),(0x80083e68,0x80084030),(0x80096540,0x80096700),(0x801bb044,0x801bb900),(0x802c9ce4,0x802cc300),(0x80808358,0x80809f00),(0x8080ce80,0x8080ce90),(0x80810ce0,0x80810cf0),(0x808332d4,0x8083de90),(0x808b7cc0,0x808b8aa0),(0xbfc08000,0xbfc09300)]
S0=sorted(fn)
def inside(a):
    i=bisect.bisect_right(S0,a)-1; return i>=0 and S0[i]+fn[S0[i]]*4>a and S0[i]!=a
W={}
for va,ws in segw: W[va]=ws
def words(a,n): return struct.unpack('<%dI'%(len(raw(a,n*4))//4),raw(a,n*4))
real=collections.Counter()
for a,n in fn.items():
    for w in words(a,n):
        if w>>26 in(2,3): real[(a&0xf0000000)|((w&0x3ffffff)<<2)]+=1
extra={f[0]:f[1] for f in F0 if f[0] not in fn and not inside(f[0]) and (real[f[0]] or any(l<=f[0]<h for l,h in rng))}
src={a:'fde' for a in fn}; 
for a,n in extra.items(): fn[a]=n; src[a]='euristica'
FA=sorted(fn); (lambda *a:None)('functions',len(FA),'extra',len(extra))
miss=[t for t in real if t not in fn and not inside(t)]; (lambda *a:None)('call targets unresolved',len(miss),[(hex(t),seen.get(t)) for t in miss][:30])
names={a:[n for t,n in seen[a] if not isLC(n)] or [n for t,n in seen[a]] for a in FA}
bind={a:('statica' if all(t=='t' for t,n in seen[a]) else 'debole' if any(t in 'WV' for t,n in seen[a]) else 'globale') for a in FA}
GP=0x8008c020
SAll=sorted(a for a in seen if a>=0x80000180)
def sym(a):
    i=bisect.bisect_right(SAll,a)-1
    if i<0: return None
    b=SAll[i]
    ns=[n for t,n in seen[b]]; n=[x for x in ns if not isLC(x)]
    if not n or a-b>0x10000: return None
    return n[0],a-b
def cstr(a):
    b=raw(a,400); 
    if not b: return None
    e=b.find(b'\0'); 
    if e<2: return None
    s=b[:e]
    if all(32<=c<127 or c in(9,10,13,27) for c in s): return s.decode()

G=pickle.load(open('G.pkl','rb'))
inv={}
for _a in FA:
    for _n in G[_a]['names']: inv.setdefault(_n,_a)
