from scatto import *; from scarica import scarica
def meta(a,v):
    w=bytearray(rd(a&~3,4)); struct.pack_into('<H',w,a&2,v); wr(a&~3,struct.unpack('<I',w)[0]); assert struct.unpack_from('<H',rd(a&~3,4),a&2)[0]==v
F=0x80006a90+0x14; I=0x80006a90+0x8a
def vai(n):
    m=rd(0x80006fec,16); s=rd(0x80006a34,64); y=rd(0x80006b30,16)
    assert m[8:12]==bytes.fromhex('00000100') and s[0x20]==4 and y[2] and y[10]==0,m.hex()
    wr(0x80006ff4,0x01000000|n); c.ctrl_transfer(0x40,0,0x0e0c,0,struct.pack('<H',0x5700),timeout=2500)
    for _ in range(15):
        time.sleep(1); q=stato()
        if q['modo']==hex(n) and q['piatt']=='0x40' and q['stato'][12:14]=='01': print('modo',hex(n),q,flush=True); time.sleep(2); return True
    print('NON raggiunto',hex(n),q); return False
def foto():
    s=stato(); assert s['piatt']=='0x40' and get(0xee,4)[0]==1,s
    tasto(8); time.sleep(1.8); tasto(0); time.sleep(.4); tasto(12); t=time.time(); time.sleep(1)
    while time.time()-t<20:
        time.sleep(.7)
        if rd(0x80006b94,4)[0]==0x40 and time.time()-t>3: break
    print(scarica(),stato()['modo'],flush=True)
if __name__=='__main__':
    print(stato()); meta(F,0)
    for v in (7,8): meta(I,v); time.sleep(2); print('ISO',v); foto()
    meta(I,0); meta(F,1)
    for n in (0x13,0x17):
        if not vai(n): break
        foto()
    else: vai(3)
