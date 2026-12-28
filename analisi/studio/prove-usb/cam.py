import time,struct,sys,usb.core,usb.util,usb.backend.libusb1 as b
be=b.get_backend(find_library=lambda x:'/opt/homebrew/lib/libusb-1.0.dylib')
c=usb.core.find(idVendor=0x1fab,idProduct=0x4343,backend=be)
if not c: sys.exit('controllo assente')
def rd(a,n):
    c.ctrl_transfer(0x40,0,0xf101,0,struct.pack('<II',a,n),timeout=2500); time.sleep(.02)
    r=bytes(c.ctrl_transfer(0xC0,0,0xf300,0,n,timeout=2500)); time.sleep(.02)
    if len(r)!=n: sys.exit(f'lettura corta {len(r)}/{n}: mi fermo')
    return r
def get(cmd,n,par=0): r=bytes(c.ctrl_transfer(0xC0,0,cmd<<8|par,0,n,timeout=2500)); time.sleep(.02); return r
def stato():
    m=rd(0x80006fec,16); return dict(modo=hex(m[6]),piatt=hex(rd(0x80006b94,4)[0]),stato=m[4:14].hex())
