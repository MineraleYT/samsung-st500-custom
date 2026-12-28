import struct,pickle,bisect,re,collections,subprocess
d=open('fw.bin','rb').read()
allseg=pickle.load(open('segs.pkl','rb'))
segs=sorted([s for s in allseg if s[3]>=1058368 and s[0]>>28==8 or s[3]==1058368],key=lambda s:s[0])
def rd(a):
    for va,o,n,_ in segs:
        if va<=a<va+n-3: return struct.unpack_from('<I',d,o+a-va)[0]
def raw(a,n):
    for va,o,m,_ in segs:
        if va<=a<va+m: return d[o+a-va:o+min(m,a-va+n)]
    return b''
seen={}
for l in open('syms2.txt'):
    p=l.rstrip('\n').split(' ',2)
    if len(p)==3: seen.setdefault(int(p[0],16),[]).append((p[1],p[2]))
OK=set([2,3,4,5,6,7,8,9,10,11,12,13,14,15,20,21,22,23,28,31,32,33,34,35,36,37,38,40,41,42,43,46,47,48,56,51,17,16,18])
SP=set([0,2,3,4,6,7,8,9,10,11,12,13,15,16,17,18,19,24,25,26,27,32,33,34,35,36,37,38,39,42,43,48,49,50,51,52,54])
def valid(w):
    op=w>>26
    if op==0: return (w&63) in SP
    if op==1: return (w>>16&31) in (0,1,2,3,16,17,18,19,31)
    return op in OK
# drop .LC and __FUNCTION__ type rodata from candidates
isLC=lambda n:n.startswith(('.LC','_LC','$LC'))
A=sorted(a for a in seen if any(t in 'TtAWV' or t=='a' for t,n in seen[a]) and a>=0x80000180)
F=[]
jt=collections.Counter()
segw=[]
for va,o,n,_ in segs:
    ws=struct.unpack_from('<%dI'%(n//4),d,o); segw.append((va,ws))
    for i,w in enumerate(ws):
        if w>>26==3: jt[(((va+i*4)&0xf0000000)|((w&0x3ffffff)<<2))]+=1
ptr=collections.defaultdict(list)
S=set(seen)
for va,ws in segw:
    for i,w in enumerate(ws):
        if w in S and w&3==0: ptr[w].append(va+i*4)
bounds=[(va,va+n) for va,_,n,_ in segs]
rej=collections.Counter(); lab=[]
for i,a in enumerate(A):
    ns=[n for t,n in seen[a] if t in 'TtWV']
    if a&3 or not ns or all(isLC(n) for n in ns): continue
    e=A[i+1] if i+1<len(A) else a+4096
    for lo,hi in bounds:
        if lo<=a<hi: e=min(e,hi)
    b=raw(a,e-a); ws=list(struct.unpack('<%dI'%(len(b)//4),b[:len(b)//4*4]))
    if not ws: continue
    # length of valid run
    k=0
    while k<len(ws) and valid(ws[k]): k+=1
    # last return/tail within run
    last=max([j for j in range(k) if ws[j]==0x03e00008 or ws[j]>>26==2 or ws[j]==0x42000018 or (ws[j]>>26==0 and ws[j]&63==8)],default=-1)
    nz=sum(1 for w in ws[:k] if w)
    code = nz>=1 and (last>=0 or k==len(ws))
    if last<0 and jt[a]==0 and not (ws[0]>>16==0x27bd and ws[0]&0x8000): code=False
    pr=sum(32<=c<127 for c in b[:64])/max(1,len(b[:64]))
    if pr>0.85 and jt[a]==0: code=False
    if not code: rej['no']+=1; continue
    size=(min(last+2,len(ws)) if (k<len(ws) and last>=0) else len(ws))
    while size>1 and ws[size-1]==0 and size>last+2: size-=1
    F.append((a,size,ws[:size],ns))
(lambda *a:None)(len(F),rej)
FA=[f[0] for f in F]; FS=set(FA)
(lambda *a:None)('jal to nonfunc symbol',[(hex(t),seen[t][0],c) for t,c in jt.items() if t in seen and t not in FS][:40])
for n in ('_gp','_gp_disp'):
    for a in seen:
        if any(x[1]==n for x in seen[a]): (lambda *a:None)(n,hex(a))
# suspicious: not called, not ptr
un=[(hex(a),n[0],s) for a,s,w,n in F if not jt[a] and a not in ptr]
(lambda *a:None)('no direct ref',len(un)); (lambda *a:None)(un[::60])
