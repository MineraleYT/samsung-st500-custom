# valori costanti di a0-a3 alle chiamate verso un bersaglio
from build2 import *
def callsites(tname):
    t=inv[tname]; out=[]
    for c in G[t]['callers']:
        ws=words(c,G[c]['n']); reg={}
        for i,w in enumerate(ws):
            op=w>>26
            if op==3 and ((c&0xf0000000)|((w&0x3ffffff)<<2))==t:
                r=dict(reg); 
                if i+1<len(ws): step(ws[i+1],r)
                out.append((c,c+i*4,[r.get(k) for k in(4,5,6,7)],r)); 
                for k in list(range(1,16))+[24,25]: reg.pop(k,None)
            elif op in(2,3): 
                for k in list(range(1,16))+[24,25]: reg.pop(k,None)
            else: step(w,reg)
    return out
def step(w,reg):
    op=w>>26; rs=w>>21&31; rt=w>>16&31; rd_=w>>11&31; im=w&0xffff; si=im-0x10000 if im&0x8000 else im
    g=lambda r:0 if r==0 else reg.get(r)
    if op==15: reg[rt]=im<<16
    elif op==9: 
        v=GP if rs==28 else g(rs)
        if v is None: reg.pop(rt,None)
        else: reg[rt]=(v+si)&0xffffffff
    elif op==13:
        v=g(rs)
        if v is None: reg.pop(rt,None)
        else: reg[rt]=v|im
    elif op==0:
        f=w&63
        if f in(33,37,45):
            a,b=g(rs),g(rt)
            if a is None or b is None: reg.pop(rd_,None)
            else: reg[rd_]=(a+b if f!=37 else a|b)&0xffffffff
        elif f not in(8,9,24,25,26,27): reg.pop(rd_,None)
    elif 32<=op<40 or op in(8,10,11,12,14): reg.pop(rt,None)
    elif op==28: reg.pop(rd_,None)
