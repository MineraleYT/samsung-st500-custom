import pickle,struct,collections,re
d=open('fw.bin','rb').read(); G=pickle.load(open('G.pkl','rb'))
from map2q import raw as mraw
def load(o):
    h=struct.unpack('<HHIIIIIHHHHHH',d[o+16:o+52]); r=[]
    for i in range(h[9]):
        p=struct.unpack('<8I',d[o+h[4]+i*32:o+h[4]+i*32+32])
        if p[0]==1 and p[4]: r.append((p[2],d[o+p[1]:o+p[1]+p[4]]))
    return r
def norm(ws):
    o=[]
    for w in ws:
        op=w>>26
        if op in(2,3): w=op<<26
        elif op==15 or op in(9,13) or 32<=op<=43: w&=0xffff0000
        o.append(w)
    return tuple(o)
idx=collections.defaultdict(set); idn=collections.defaultdict(set)
for a,g in G.items():
    b=mraw(a,g['n']*4); ws=struct.unpack('<%dI'%(len(b)//4),b)
    ws=list(ws)
    while ws and ws[-1]==0: ws.pop()
    idx[norm(ws)].add(g['names'][0])
def funcs(seg):
    # FDE se presenti
    va,b=seg; W=struct.unpack('<%dI'%(len(b)//4),b[:len(b)//4*4]); fd={}
    for i in range(len(W)-3):
        if 12<=W[i]<4096 and W[i]&3==0 and va<=W[i+2]<va+len(b) and W[i+2]&3==0 and 4<=W[i+3]<0x40000 and W[i+3]&3==0 and 0<W[i+1]<0x400000 and W[i+1]&3==0:
            c=i-W[i+1]//4+1
            if c>=0 and W[c+1]==0 and 8<=W[c]<64 and (W[c+2]&0xff)==1: fd[W[i+2]]=W[i+3]//4
    return W,fd
if __name__=='__main__':
    res={}
    for o in (0x200,0x100640,0xa4f240,0xa50e40,0xa52e40,0xa54a40):
        for va,b in load(o):
            W,fd=funcs((va,b)); jt=collections.Counter(((w&0x3ffffff)<<2)|(va&0xf0000000) for w in W if w>>26==3)
            c=[t for t in jt if va<=t<va+len(b)]
            m={}
            for a,n in fd.items():
                ws=list(W[(a-va)//4:(a-va)//4+n])
                while ws and ws[-1]==0: ws.pop()
                k=idx.get(norm(ws)); 
                if k: m[a]=k
            uni=sum(len(v)==1 for v in m.values())
            print(hex(o),hex(va),len(b),'fde',len(fd),'bersagli jal',len(c),'riconosciute',len(m),'uniche',uni)
            res[o,va]=(fd,m)
    pickle.dump(res,open('match.pkl','wb'))
    b=dict(load(0x200))[0x80010000]
    s=[x.decode() for x in re.findall(rb'[ -~\n]{8,}',b)]; print(len(s)); print('\n'.join(x.replace('\n','\\n')[:110] for x in s[:140]))
