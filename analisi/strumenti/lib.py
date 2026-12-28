import struct,pickle,bisect,array,re
d=open('fw.bin','rb').read(); segs=[s for s in pickle.load(open('segs.pkl','rb')) if s[3]>=0x102640 and s[3]<0xa00000 and s[0]>>28==8]
BASE=0x80000000; END=max(s[0]+s[2] for s in segs); im=bytearray(END-BASE)
for va,o,n,_ in segs: im[va-BASE:va-BASE+n]=d[o:o+n]
seen={}
for l in open('syms2.txt'):
    p=l.rstrip('\n').split(' ',2)
    if len(p)==3: seen.setdefault(int(p[0],16),[]).append((p[1],p[2]))
A=sorted(seen)
def nm(a):
    i=bisect.bisect_right(A,a)-1
    if i<0:return hex(a)
    b=A[i]; return seen[b][-1][1]+('' if b==a else '+0x%x'%(a-b))
name={n:a for a,v in seen.items() for t,n in v}
W=array.array('I'); W.frombytes(bytes(im[:len(im)//4*4]))
def callers(t):
    r=[]
    for op in (2,3):
        w=(op<<26)|((t>>2)&0x3ffffff)
        i=-1
        try:
            while 1: i=W.index(w,i+1); r.append(BASE+i*4)
        except ValueError: pass
    return r
def datarefs(t):
    r=[];i=-1
    try:
        while 1: i=W.index(t,i+1); r.append(BASE+i*4)
    except ValueError: pass
    return r
def immrefs(t):
    hi=((t+0x8000)>>16)&0xffff; lo=t&0xffff; r=[]
    for i,w in enumerate(W):
        if w>>26==15 and w&0xffff==hi:
            rt=(w>>16)&31
            for k in range(1,24):
                if i+k>=len(W):break
                x=W[i+k]
                if x&0xffff==lo and (x>>21)&31==rt and x>>26 in(9,13,32,33,35,36,37,40,41,43): r.append(BASE+(i+k)*4);break
    return r
def finds(s):
    r=[];i=-1
    while (i:=im.find(s,i+1))>=0: r.append(BASE+i)
    return r
def cstr(a): return bytes(im[a-BASE:im.index(0,a-BASE)]).decode('latin1')
