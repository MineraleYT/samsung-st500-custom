from modi import *
SC=0x801dafe4; T=0x80006a90+0x28; D=0x80006a90+0xac
h=lambda a:struct.unpack_from('<H',rd(a&~3,4),a&2)[0]
sc=struct.unpack('<I',rd(SC,4))[0]; o={a:h(a) for a in (F,I,T,D)}; print('scena',sc,'flash/iso/tempo/diaframma',list(o.values()),stato()); assert sc==1
try:
    meta(F,0); wr(SC,18)
    for iso,t,d,n in ((5,14,0,'ISO 800, 1/16, aperto'),(5,8,0,'ISO 800, 1/128, aperto'),(5,20,0,'ISO 800, 1/2, aperto'),(5,20,1,'ISO 800, 1/2, chiuso')):
        meta(I,iso); meta(T,t); meta(D,d); time.sleep(1.5); print(n,flush=True); foto()
finally:
    wr(SC,sc); [meta(a,v) for a,v in o.items()]; print('ripristinato',rd(SC,4).hex(),[h(a) for a in o],stato())
