from cam import *
def leggi(a,n): return b''.join(rd(a+i,min(64,n-i)) for i in range(0,n,64))
if __name__=='__main__':
    print('versione',get(0xf8,10).hex(),stato())
    a=leggi(0x801d6b04,1024); o=open('originali/curva0.bin','rb').read(); t=leggi(0x801fea3c,0x190); q=open('originali/tabelle.bin','rb').read()
    print('curva 0: byte diversi',sum(x!=y for x,y in zip(a,o)),'| tabelle: byte diversi',sum(x!=y for x,y in zip(t,q)))
