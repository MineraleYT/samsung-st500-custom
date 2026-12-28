from cam import *
import os
def scarica(d='foto'):
    os.makedirs(d,exist_ok=True); a=get(0xb9,28); n=a[4:16].split(b'\0')[0].decode(); z=struct.unpack_from('<I',a,20)[0]
    print(n,z,flush=True); assert n.startswith('SAM_') and '/' not in n and 0<z<12_000_000
    usb.util.claim_interface(c,0); c.ctrl_transfer(0x40,0,0x9300,0,None,timeout=2500); r=b''
    while len(r)<z: r+=bytes(c.read(0x81,min(65536,z-len(r)),timeout=4000))
    time.sleep(.2); print('stato',get(0xd0,4).hex(),'inizio/fine',r[:2].hex(),r[-2:].hex())
    open(f'{d}/{n}','wb').write(r); return f'{d}/{n}'
if __name__=='__main__': scarica()
