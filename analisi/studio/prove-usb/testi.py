from cam import *
def L(a,n=1):
    b=b''.join(rd(a+i,min(64,4*n-i)) for i in range(0,4*n,64)); return struct.unpack(f'<{n}I',b)
g=L(0x80084230)[0]; v=L(g+0x2528,12); print('istanza',hex(g),[hex(x) for x in v])
n=v[3]; tab=v[4]; print('testi',n,'tabella',hex(tab)); assert n==895 and 0x80000000<tab<0x88000000
P=L(tab,n); assert all(0x80000000<p<0x88000000 for p in P)
print('area testi',hex(min(P)),hex(max(P)),'KB',(max(P)-min(P))//1024)
import json; json.dump(P,open('ptesti.json','w'))
def t(i,k=64): return rd(P[i],k).decode('utf-16-le','replace').split('\0')[0]
for i in (0,1,6,7,8,9,10): print(i,repr(t(i)))
