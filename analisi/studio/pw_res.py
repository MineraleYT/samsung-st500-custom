#!/usr/bin/env python3
"""Estrattore di PW_RES.BIN (interfaccia Planetweb della Samsung ST500, firmware 1008241).

Uso, senza librerie esterne:
  python3 pw_res.py info
  python3 pw_res.py testi  [lingua]          tabella id<TAB>testo (0=inglese, 5=italiano; "tutte" = CSV)
  python3 pw_res.py cerca  PAROLA [lingua]   testi che contengono la parola
  python3 pw_res.py widget [id]              struttura delle schermate
  python3 pw_res.py nomi                     chiavi hash -> numero
  python3 pw_res.py foglio FILE.png [primo ultimo]   foglio di anteprima delle immagini
  python3 pw_res.py immagine N FILE.png      una sola immagine
  python3 pw_res.py font FILE.ttf            carattere incorporato
Opzione: --file PERCORSO per usare un altro PW_RES.BIN.

Formato (tutto little-endian), ricavato da ResMgr_LoadResources e dalle funzioni *_LoadChunk:
  0x00 intestazione: dim, versione (0x11), poi 6 posizioni: immagini, testi, caratteri,
       elementi grafici (widget), cornici (skin), tabella hash.
"""
import struct,sys,os,zlib,csv
QUI=os.path.dirname(os.path.abspath(__file__))
LINGUE=('Inglese,Coreano,Francese,Tedesco,Spagnolo,Italiano,Cinese semplificato,Cinese tradizionale,'
 'Giapponese,Russo,Portoghese,Olandese,Danese,Svedese,Finlandese,Thai,Indonesiano,Arabo,Ceco,'
 'Polacco,Ungherese,Turco,Estone,Lituano,Lettone,Persiano').split(',')
TIPI={0:'Layout',1:'Bitmap',2:'Button',3:'CheckBox',4:'ComboBox',5:'EditBox',6:'ListBox',7:'ProgressBar',
 8:'Slider',9:'StaticText',10:'Toggle'}
class Res:
    def __init__(s,f):
        s.d=d=open(f,'rb').read(); s.H=s.u(0,8)
        assert s.H[0]==0x20 and s.H[1]==0x11,'versione inattesa'
        s.IMG,s.STR,s.FNT,s.WID,s.SKN,s.HSH=s.H[2:]
        i=s.IMG; (s.fmt,s.bpp,s.lw,s.lh,s.trasp,s.sfondo,p,s.ntab,t)=s.u(i+4,9)
        s.npal=s.u(i+p+4)[0]; s.pal=[struct.unpack_from('4B',d,i+p+12+4*k) for k in range(s.npal)]
        s.it=i+t; s.nimg=s.u(s.it+4)[0]
        s.nw=s.u(s.WID+4)[0]; s.nl=s.u(s.STR+16)[0]
    def u(s,o,n=1): return struct.unpack_from('<%dI'%n,s.d,o)
    def i(s,o,n=1): return struct.unpack_from('<%di'%n,s.d,o)
    def h(s,o,n=1): return struct.unpack_from('<%dh'%n,s.d,o)
    # --- immagini: larghezza, altezza, byte, opzioni (bit0 = compressa RLE), dati 8 bit con tavolozza
    def imm(s,n):
        o=s.it+8; o+=s.u(o+4*n)[0]; w,h,sz,fl=s.u(o,4); q=o+16; d=s.d
        if not fl&1: return w,h,fl,d[q:q+w*h]
        out=bytearray()
        for _ in range(h):
            if d[q]!=0xff: raise ValueError('riga RLE non valida, immagine %d'%n)
            fine=q+struct.unpack_from('<H',d,q+1)[0]; q+=3; r=bytearray()
            while q<fine:
                c=d[q]; q+=1
                if c&0x80: c&=0x7f; r+=d[q:q+c]; q+=c
                else: r+=d[q:q+1]*c; q+=1
            out+=r[:w].ljust(w,b'\0')
        return w,h,fl,bytes(out)
    # --- testi: per ogni lingua dim, numero, poi (byte, UTF-16LE terminato da zero)
    def testi(s,l):
        o=s.STR+s.u(s.STR+0x14+4*l)[0]; n=s.u(o+4)[0]; p=o+8; L=[]
        for _ in range(n):
            k=s.u(p)[0]; L.append(s.d[p+4:p+4+k].decode('utf-16le','replace').split('\0')[0]); p+=4+(k&~3)
        return L
    def widget(s,n):
        o=s.WID+8; o+=s.u(o+4*n)[0]; x=dict(off=o,id=s.h(o+2)[0],tipo=s.u(o+4)[0])
        x['x'],x['y'],x['w'],x['h']=s.h(o+8,4); x['flag']=s.u(o+16)[0]; x['padre'],x['skin']=s.h(o+0x1c,2)
        t=x['tipo']
        if t==1: k=s.u(o+0x2c)[0]; x['img']=list(s.i(o+0x34,k)) if k<200 else []
        if t in(2,5,9,10): x['testo']=s.i(o+0x80)[0]; x['font'],x['corpo']=s.h(o+0x78)[0],s.h(o+0x6c)[0]
        if t==2: x['img']=[s.i(o+0x84)[0]]
        return x
    def skin(s):
        n=s.u(s.SKN+4)[0]; o=s.SKN+8; L=[]
        for _ in range(n):
            idx,k=s.u(o,2); L.append([(s.h(o+8+24*j,4),)+s.i(o+16+24*j,4) for j in range(k)]); o+=8+24*max(k,0)
        return L
    def hash(s):
        o=s.HSH; passo,slot,usati=s.u(o+12,3); L=[]
        for k in range(slot):
            p,h,v=s.u(o+32+k*passo,3)
            if p or h: L.append((h,v))
        return sorted(L)
def png(f,w,h,rgb):
    c=lambda t,b:struct.pack('>I',len(b))+t+b+struct.pack('>I',zlib.crc32(t+b))
    raw=b''.join(b'\0'+rgb[y*w*3:(y+1)*w*3] for y in range(h))
    open(f,'wb').write(b'\x89PNG\r\n\x1a\n'+c(b'IHDR',struct.pack('>2I5B',w,h,8,2,0,0,0))+c(b'IDAT',zlib.compress(raw,9))+c(b'IEND',b''))
def cifre():

    return ['111101101101111','010110010010111','111001111100111','111001111001111','101101111001001',
            '111100111001111','111100111101111','111001001001001','111101111101111','111101111001111']
class Tela:
    def __init__(s,w,h,c=(70,74,82)): s.w,s.h=w,h; s.b=bytearray(bytes(c)*(w*h))
    def px(s,x,y,c):
        if 0<=x<s.w and 0<=y<s.h: s.b[(y*s.w+x)*3:(y*s.w+x)*3+3]=bytes(c)
    def num(s,x,y,n,c=(255,230,120)):
        for q in str(n):
            for i,b in enumerate(cifre()[int(q)]):
                if b=='1': s.px(x+i%3,y+i//3,c)
            x+=4
def colori(r):  # ogni voce e' B,G,R,0; il magenta (255,0,255) e simili fa da trasparente
    T=[None if (R>=254 and G<=1 and B>=254) else (R,G,B) for B,G,R,_ in r.pal]
    return T+[(0,0,0)]*(256-len(T))
# i punti dello schermo 960x240 sono alti circa il doppio della larghezza: ogni riga e' ripetuta due volte
def disegna(r,n,t,x0,y0,maxw=None,maxh=None):
    w,h,fl,d=r.imm(n); T=colori(r); k=max(1,-(-w//(maxw or w)),-(-h//(maxh or h)))
    for y in range(0,h,k):
        for x in range(0,w,k):
            c=T[d[y*w+x]]
            if c: t.px(x0+x//k,y0+2*(y//k),c); t.px(x0+x//k,y0+2*(y//k)+1,c)
    return w//k,2*h//k
def foglio(r,f,a,b,W=2000,cella=96):
    # scaffali: immagini ridotte a stare in una cella, con il numero sopra
    x=y=riga=0; pos=[]
    for n in range(a,b+1):
        w,h,_,_=r.imm(n); k=max(1,-(-w//cella),-(-h//(cella//2))); w=max(w//k,18)+4; h=2*(h//k)+12
        if x+w>W: x=0; y+=riga; riga=0
        pos.append((n,x,y)); x+=w; riga=max(riga,h)
    t=Tela(W,y+riga)
    for n,x,y in pos: t.num(x+1,y+1,n); disegna(r,n,t,x+1,y+8,cella,cella//2)
    png(f,t.w,t.h,bytes(t.b)); print(f,t.w,t.h)
def main():
    a=sys.argv[1:]; f=os.path.join(QUI,'../risorse/PW_RES.BIN')
    if '--file' in a: i=a.index('--file'); f=a[i+1]; del a[i:i+2]
    if not a: print(__doc__); return
    r=Res(f); c=a[0]
    if c=='info':
        print('versione',r.H[1],'| parti:',', '.join(hex(x) for x in r.H[2:]))
        print('schermo %dx%d %d bit, tavolozza %d colori'%(r.lw,r.lh,r.bpp,r.npal)); print('immagini',r.nimg)
        print('lingue',r.nl,[(LINGUE[l],len(r.testi(l))) for l in range(r.nl)])
        k={}
        for n in range(r.nw): t=r.widget(n)['tipo']; k[TIPI.get(t,t)]=k.get(TIPI.get(t,t),0)+1
        print('elementi',r.nw,k); print('cornici',len(r.skin())); print('chiavi hash',len(r.hash()))
    elif c=='testi':
        if len(a)>1 and a[1]=='tutte':
            w=csv.writer(sys.stdout); w.writerow(['id']+LINGUE)
            for n,x in enumerate(zip(*[r.testi(l) for l in range(r.nl)])): w.writerow([n]+list(x))
        else:
            for n,x in enumerate(r.testi(int(a[1]) if len(a)>1 else 0)): print(n,x.replace('\n','\\n'),sep='\t')
    elif c=='cerca':
        for l in ([int(a[2])] if len(a)>2 else [0,5]):
            for n,x in enumerate(r.testi(l)):
                if a[1].lower() in x.lower(): print(LINGUE[l],n,x.replace('\n','\\n'),sep='\t')
    elif c=='widget':
        T=r.testi(0)
        for n in ([int(a[1])] if len(a)>1 else range(r.nw)):
            x=r.widget(n); s=x.get('testo',-1)
            print(n,TIPI.get(x['tipo'],x['tipo']),'padre',x['padre'],'pos',(x['x'],x['y'],x['w'],x['h']),'skin',x['skin'],'img',x.get('img',''),repr(T[s]) if 0<=s<len(T) else '')
    elif c=='nomi':
        for h,v in r.hash(): print('%08x %d'%(h,v))
    elif c=='foglio': foglio(r,a[1],int(a[2]) if len(a)>2 else 0,int(a[3]) if len(a)>3 else r.nimg-1)
    elif c=='immagine':
        w,h,_,_=r.imm(int(a[1])); t=Tela(w,2*h); disegna(r,int(a[1]),t,0,0); png(a[2],w,2*h,bytes(t.b)); print(w,h)
    elif c=='font':
        o=r.FNT+r.u(r.FNT+8)[0]; n=r.u(o)[0]; open(a[1],'wb').write(r.d[o+8:o+8+n]); print(n,'byte')
    else: print(__doc__)
if __name__=='__main__': main()
