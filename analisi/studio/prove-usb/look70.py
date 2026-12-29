from scatto import *; from scarica import scarica
import re,os
def leggi(a,n): return b''.join(rd(a+i,min(64,n-i)) for i in range(0,n,64))
C=0x801d6b04; T=0x801fea3c; N=0x190
# curva "Foto '70" dallo studio
s=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../colore.md')).read(); s=s[s.index('Photo: from `801d7704`'):s.index('Preview and video: from `801d8f04`')]
w=[int(x,16) for l in re.findall(r'^[0-9a-f]{3}: (.*)$',s,re.M) for x in l.split()]; assert len(w)==256
c0=leggi(C,1024); t0=leggi(T,N); assert t0[:4]==b'\0'*4
os.makedirs('originali',exist_ok=True); open('originali/curva0.bin','wb').write(c0); open('originali/tabelle.bin','wb').write(t0)
t=bytearray(t0); struct.pack_into('<2h',t,0,-11,9)
for a,k in ((0x801feb08,22),(0x801feacc,24),(0x801feaa4,24),(0x801fea90,24),(0x801fea7c,24),(0x801fea54,24)):
    o=a-T; m=struct.unpack_from('<9h',t,o); assert m==(154,300,58,-111,-210,321,340,-280,-60),m
    r=[]
    for q in (m[3:6],m[6:9]):
        x=[round(v*k/32) for v in q]; x[1]-=sum(x); assert sum(x)==0; r+=x
    struct.pack_into('<9h',t,o,*m[:3],*r)
print('foto normale'); time.sleep(3); scatta(); f1=scarica()
def scrivi(base,old,new):
    k=0
    for i in range(0,len(new),4):
        if old[i:i+4]!=new[i:i+4]: wr(base+i,struct.unpack_from('<I',new,i)[0]); k+=1
    assert leggi(base,len(new))==bytes(new),'rilettura diversa'; print(hex(base),k,'parole, rilettura identica',flush=True)
scrivi(C,c0,struct.pack('<256I',*w)); scrivi(T,t0,bytes(t))
print("foto anni '70"); time.sleep(3); scatta(); f2=scarica(); print(f1,f2,stato())
