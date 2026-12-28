from cam import *
def tasto(p): c.ctrl_transfer(0x40,0,0x0e00|p,0,struct.pack('<H',0x5700),timeout=2500)
def wr(a,v): c.ctrl_transfer(0x40,0,0xfa00,0,struct.pack('<II',a,v),timeout=2500); time.sleep(.05)
def scatta():
    s=stato(); assert s['modo']=='0x3' and s['piatt']=='0x40' and get(0xee,4)[0]==1,s
    prima=get(0xb3,2)
    tasto(8); time.sleep(1.8); tasto(0); time.sleep(.4); tasto(12)
    t=time.time(); v=None
    while time.time()-t<15:
        time.sleep(.6); p=hex(rd(0x80006b94,4)[0])
        if p!=v: print(f'  {time.time()-t:.1f}s piattaforma {p}',flush=True); v=p
        if time.time()-t>5 and p=='0x40': break
    print('  oggetto',prima.hex(),'->',get(0xb3,2).hex(),'attributi',get(0xb9,28).hex(),'b6',get(0xb6,10).hex(),flush=True)
if __name__=='__main__':
    print('foto 1, valori originali'); scatta()
