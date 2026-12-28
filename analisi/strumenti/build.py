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
FA=sorted(fn); print('functions',len(FA),'extra',len(extra))
miss=[t for t in real if t not in fn and not inside(t)]; print('call targets unresolved',len(miss),[(hex(t),seen.get(t)) for t in miss][:30])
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
G={}; callers=collections.defaultdict(set)
for a in FA:
    ws=words(a,fn[a]); reg={}; calls=[];refs=[];ind=0;br=0
    def ev(v): refs.append(v&0xffffffff)
    for i,w in enumerate(ws):
        op=w>>26; rs=w>>21&31; rt=w>>16&31; im=w&0xffff; si=im-0x10000 if im&0x8000 else im
        if op in(2,3):
            t=(a&0xf0000000)|((w&0x3ffffff)<<2)
            if not a<=t<a+fn[a]*4: calls.append(t)
            else: br+=1
            if op==3:
                pass
        elif op==15: reg[rt]=im<<16
        elif op==9 or op==13:
            if rs==28 and op==9: v=GP+si; ev(v); reg.pop(rt,None)
            elif rs in reg:
                v=(reg[rs]+si) if op==9 else (reg[rs]|im); ev(v)
                if rt!=rs or True: reg[rt]=v
            else: reg.pop(rt,None)
        elif op in range(32,49):
            if rs==28: ev(GP+si)
            elif rs in reg: ev(reg[rs]+si)
            if op<40: reg.pop(rt,None)
        elif op==0:
            f=w&63; rd_=w>>11&31
            if f==9:
                if reg.get(rs) in fn: calls.append(reg[rs])
                else: ind+=1
            elif f==8 and rs!=31:
                if reg.get(rs) in fn: calls.append(reg[rs])
                else: ind+=1
            if f not in(8,9): 
                if f==33 and rs==0 and rt in reg or f in(33,37) and rt==0 and rs in reg: reg[rd_]=reg.get(rs if rt==0 else rt)
                else: reg.pop(rd_,None)
        elif op in(1,4,5,6,7,20,21,22,23): br+=1
        elif op in(8,10,11,12,14,28): reg.pop(w>>11&31 if op==28 else rt,None)
    st=[];gl=[];fp=[]
    for v in dict.fromkeys(refs):
        if v in fn:
            if v!=a and v not in calls: fp.append(v)
            continue
        q=sym(v); s=cstr(v)
        isstr = s and (q is None or q[0].startswith(('__FUNC','__func','__PRETTY')) )
        if isstr: st.append(s)
        elif q and 0x80000180<=v and q[1]<0x10000: gl.append(q[0])
    calls=[c for c in dict.fromkeys(calls)]
    G[a]=dict(a=a,n=fn[a],names=names[a],bind=bind[a],src=src[a],calls=calls,ind=ind,br=br,st=st,gl=list(dict.fromkeys(gl)),fp=fp)
for a,g in G.items():
    for c in g['calls']:
        if c in fn: callers[c].add(a)
taken=collections.defaultdict(set)
for a,g in G.items():
    for c in g['fp']: taken[c].add(a)
lo,hi=0x80352b38,0x80353334
# data pointers: inside data symbols (not frame tables)
dp=collections.defaultdict(set)
for a in FA:
    for loc in ptr.get(a,[]):
        q=sym(loc)
        if q and loc not in fn and 'frame' not in q[0] and 'eh_' not in q[0] and not inside(loc):
            nx=rd(loc+4); 
            if nx==fn[a]*4 and (rd(loc-4) or 1<<31)<0x400000: continue
            dp[a].add(q[0])
for a in FA: G[a]['callers']=sorted(callers[a]); G[a]['taken']=sorted(taken[a]); G[a]['tab']=sorted(dp[a])
pickle.dump(G,open('G.pkl','wb'))
print('no known ref',sum(not(g['callers'] or g['taken'] or g['tab']) for g in G.values()))
