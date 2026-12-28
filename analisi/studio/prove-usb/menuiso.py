# aspetta un riavvio, passa a Program, poi "ISO 3200" -> "ISO 6400" (solo dati in RAM) e verifica con due foto
import time,sys,usb.core,usb.backend.libusb1 as b
be=b.get_backend(find_library=lambda x:'/opt/homebrew/lib/libusb-1.0.dylib'); t0=time.time()
def c_e():
    if time.time()-t0>6000: sys.exit('tempo scaduto')
    return usb.core.find(idVendor=0x1fab,idProduct=0x4343,backend=be)
print('attendo lo spegnimento' if c_e() else 'attendo l\'accensione',flush=True)
while c_e(): time.sleep(.3)
while not c_e(): time.sleep(.3)
print('collegata',flush=True); time.sleep(10)
from modi import *
W=lambda a:struct.unpack('<I',rd(a,4))[0]
if stato()['modo']!='0x3': assert vai(3)
g=W(0x80084230); assert 0x81000000<g<0x88000000; n=W(g+0x2534); TAB=W(g+0x2538); assert n==895,n
t=lambda p:rd(p&~3,160)[p&3:].decode('utf-16-le','replace').split('\0')[0]
p={i:W(TAB+4*i) for i in (86,637,719,891)}; s={i:t(q) for i,q in p.items()}; print(s,flush=True)
J=0x800815e0; j=struct.unpack('<9I',rd(J,36)); print([hex(x) for x in j]); assert all(0x801c5730<=x<0x801c5830 for x in j) and j[7]!=j[8]
assert '3200' in s[86] and '6400' in s[637] and '6400' in s[891],s
wr(TAB+4*86,p[637]); wr(TAB+4*719,p[891]); wr(J+28,j[8])
assert W(TAB+4*86)==p[637] and W(TAB+4*719)==p[891] and W(J+28)==j[8]; print('voce di menu ora:',t(W(TAB+4*86)),flush=True)
o=[struct.unpack_from('<H',rd(a&~3,4),a&2)[0] for a in (F,I)]
try:
    meta(F,0); meta(I,7); time.sleep(2); foto(); foto()
finally: meta(F,o[0]); meta(I,o[1])
print('fatto, flash e ISO in uso ripristinati',stato())
