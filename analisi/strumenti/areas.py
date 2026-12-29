import re
from tu import *
P=[ # percorso sorgente -> area
(r'Zboot|/Boot/|fastboot','avvio'),
(r'Zburn|Common/Upgrade','aggiornamento'),
(r'Zmisc/Monitor','monitor'),
(r'Production/|AeProductionMode|Jtag','fabbrica'),
(r'^Os/(Fs|Dcf)/|UserArea','file'),
(r'^Os/(Display|Gdi)/|Ip/Vopu|FrontLCD','display'),
(r'^Os/Sensor/','sensore'),
(r'^Os/(Audio)/|Independent/Aac','audio'),
(r'^Os/(Usb|Dpof)/|Zagents|HceMtp|HcePtp|HceUfi','usb'),
(r'^Os/(Avf|Avz?)/|DirectMovie/|Zmovie|^Os/Riff','video'),
(r'^Os/(Path|Effect)/|^Ip/','immagine'),
(r'^Os/(Jpeg|Tiff)/|Zcapture|MakerNote','scatto'),
(r'Hce/3A/AE','esposizione'),(r'Hce/3A/AF','fuoco'),(r'ADScene','scene'),
(r'ExModule/Face','volti'),(r'ExModule','scene'),
(r'/OIS/','ottica'),
(r'Hce/Playback','riproduzione'),
(r'Hce/UI','interfaccia'),
(r'dcm_','album'),
(r'Independent/(Xml|Cpp)|HarfBuzz','librerie'),
(r'FPilot','sistema'),
(r'Hce/System|OpenFW','camera'),
(r'^Zcam/','zcam'),
(r'^Os/','sistema'),
]
def parea(s):
    for r,a in P:
        if re.search(r,s): return a
R=[
(0x80054d00,0x80054ebc,'sistema','Z2C serial bus'),
(0x800537f0,0x80054d00,'sistema','Z2C serial bus'),
(0x801bb850,0x801bbf80,'esposizione','Auto exposure (AE)'),
(0x801d1ab0,0x801d1dc0,'scene','Scene recognition (ADScene)'),
(0x802c4c00,0x802c55e0,'usb','USB host: standard requests'),
(0x802cc2f4,0x802e2400,'librerie','libpng and zlib'),
(0x80707f98,0x80708040,'camera','Interrupts and monitor'),
(0x80712000,0x80712da0,'volti','Face retouching and detection'),
(0x80712da0,0x80713000,'volti','Face retouching and detection'),
(0x8071c00c,0x8071c300,'audio','System audio and sounds'),
(0x807202cc,0x80721740,'fabbrica','Automated tests (TestForte, Tautology)'),
(0x8073ec0c,0x8073f268,'modi','Shooting modes'),
(0x807400cc,0x80740200,'camera','Card, flash and timers'),
(0x807464e4,0x80748484,'comandi','Accelerometer'),
(0x8074a244,0x80752490,'fabbrica','FPGA programming (JTAG)'),
(0x8032c814,0x8032c944,'riproduzione','Red-eye correction'),
(0x8032c944,0x8032e2fc,'usb','PC and printer connection'),
(0x8032e2fc,0x8032fb64,'riproduzione','File and EXIF reading'),
(0x80353524,0x8035a000,'fabbrica','Production adjustments'),
(0x8036a000,0x80370414,'aggiornamento','Update and calibration data'),
(0x80370414,0x80371d00,'volti','Skin retouching (SDIC)'),
(0x80756e64,0x80757040,'interfaccia','Menus and screens'),
(0x8081ba1c,0x8081bc00,'comandi','Gesture recognition (dio)'),
(0x808a1ba0,0x808a2000,'scene','Scene recognition (ADScene)'),
(0x808a6320,0x808a9714,'scene','Subject tracking'),
(0x808a9714,0x808ade00,'sistema','FPilot: ThreadX adapter'),
(0x808adf00,0x808ae288,'album','Color extraction'),
(0x808afcf4,0x808afe38,'audio','System audio and sounds'),
(0x808afe38,0x808b0100,'sistema','GSIU serial port'),
(0x80259c9c,0x8025a4ac,'video','AVI player'),
(0x800da888,0x800db84c,'display','GDI: graphics primitives'),
(0x802ed700,0x802ee2a8,'monitor','Monitor commands'),
(0x808b5260,0x808b5e0c,'scatto','TIFF files'),
(0x8015fa00,0x8015ff78,'zcam','Focus commands (AppAf)'),
(0x80186a00,0x80186b04,'zcam','Playback audio'),
(0x807b4000,0x807b4a18,'audio','ASC codec'),
 # intervalli senza file: (inizio, fine, area, modulo)
(0x80000180,0x80000800,'avvio','Vectors and entry point'),
(0x80000800,0x80000bb0,'librerie','C library: primitives'),
(0x80000bb0,0x80002c80,'avvio','Board and LCD setup at power-on'),
(0x80002c80,0x80003960,'avvio','Fast boot and battery'),
(0x80003960,0x80004f00,'camera','Camera hardware: LCD, FPGA, pins'),
(0x80004f00,0x800069b0,'esposizione','Aperture, shutter and AE state'),
(0x800069b0,0x80007800,'sistema','Peripheral initialization'),
(0x80052000,0x80053600,'librerie','C library: strings and memory'),
(0x80054d00,0x8005a57c,'ottica','CCD, timing generator and zoom'),
(0x8005a57c,0x8005ae00,'camera','Configuration, flash and I2C'),
(0x8005ae00,0x8005c7d8,'ottica','Optical image stabilizer (OIS)'),
(0x8005cac0,0x8005cdb8,'file','Internal NAND memory blocks'),
(0x8005dcb0,0x80062a00,'fabbrica','Event log on NAND (LogFile)'),
(0x80062a00,0x80083d00,'fuoco','Autofocus and motors'),
(0x80083d00,0x80084a00,'sistema','Coprocessor'),
(0x80084a00,0x80087000,'camera','Platform hooks (Hce)'),
(0x80087000,0x80093b00,'resa','IPC: image rendering (part 1)'),
(0x80093b00,0x80093be0,'sistema','Coprocessor'),
(0x801b1b68,0x801b2800,'zcam','AE/AF/AWB statistics'),
(0x801b2800,0x801bba00,'librerie','C library: printf and stdio'),
(0x801bba00,0x801d1c48,'esposizione','Auto exposure (AE)'),
(0x801d1d34,0x801d3000,'scene','Scene recognition (ADScene)'),
(0x801d3000,0x801d3380,'esposizione','AE maker note'),
(0x801d3380,0x801e7f00,'bianco','White balance (AWB)'),
(0x801e7f00,0x801e8d00,'esposizione','Anti-flicker (gate rate)'),
(0x801e8d00,0x801f3000,'esposizione','Per-scene exposure (STW_AE)'),
(0x801f3000,0x801fff00,'bianco','White balance: calculation'),
(0x801fff00,0x80224000,'resa','IPC: image rendering (part 2)'),
(0x802c5000,0x802c9e00,'librerie','C++ runtime: exceptions'),
(0x802c9ce0,0x802cd000,'librerie','C++ runtime'),
(0x802cd000,0x802e2400,'librerie','libpng and zlib'),
(0x803849bc,0x8052d800,'volti','Face recognition engine (Ola, FR_Engine)'),
(0x8052d800,0x805d1fff,'album','Album database (MintDB / Acebed)'),
(0x805d1fe0,0x806f0000,'album','Database: SQL interface and system'),
(0x806f0000,0x80700c80,'camera','Platform hooks (Hce)'),
(0x80707c00,0x80708000,'usb','Mass storage'),
(0x80708000,0x80708b00,'camera','Interrupts and monitor'),
(0x80708b00,0x80712da0,'fuoco','Autofocus: scanning and calibration'),
(0x80713000,0x80718c00,'volti','Face detection: camera integration'),
(0x8071b091,0x8071c300,'scene','Anti-shake noise filter and tracking'),
(0x8071c300,0x8071f400,'audio','System audio and sounds'),
(0x8071f400,0x80720000,'fabbrica','Automated tests (TestForte, Tautology)'),
(0x80720000,0x80728300,'comandi','Buttons'),
(0x80728300,0x8072db00,'modi','Self-timer, collage, faces and touch shutter'),
(0x8072db00,0x80730600,'camera','System state (GetSys/SetSys)'),
(0x80730600,0x80737000,'camera','Settings and configuration'),
(0x80737000,0x8073ec0c,'modi','Shooting modes'),
(0x8073ec0c,0x8073ec80,'modi','Shooting modes'),
(0x8073ec80,0x80740200,'comandi','Vibration (VibeTonz) and button tests'),
(0x80740200,0x80742e00,'camera','Card, flash and timers'),
(0x80742e00,0x80746600,'comandi','Touch screen'),
(0x80746600,0x80748300,'comandi','Accelerometer'),
(0x80748300,0x8074a400,'display','Front LCD (FPGA)'),
(0x8074a400,0x80752000,'fabbrica','FPGA programming (JTAG)'),
(0x80752000,0x80753100,'scatto','Maker note'),
(0x80753100,0x80757000,'riproduzione','Image editing'),
(0x80757000,0x807b4000,'interfaccia','Menus and screens'),
(0x80808300,0x8080f000,'librerie','C library'),
(0x8080f000,0x80811500,'librerie','Floating point'),
(0x80811500,0x8081bc00,'fuoco','Autofocus algorithms (contrast and continuous AF)'),
(0x8081bc00,0x80833000,'comandi','Gesture recognition (dio)'),
(0x80833000,0x8083e000,'comandi','Vibration (Immersion VibeTonz)'),
(0x8083e000,0x80854000,'interfaccia','Planetweb graphics engine'),
(0x80854000,0x80883700,'librerie','FreeType and font handling'),
(0x80883700,0x808a2000,'librerie','HarfBuzz (complex scripts)'),
(0x808a2000,0x808a6600,'scene','Scene recognition (ADScene)'),
(0x808a6600,0x808a9a80,'scene','Subject tracking'),
(0x808a9a80,0x808ae200,'sistema','FPilot: ThreadX adapter'),
(0x808ae200,0x808b0100,'album','Color extraction'),
(0x808b0100,0x808b3500,'sistema','GSIU serial port'),
(0x808b7c00,0x808b9c00,'librerie','C library: math'),
(0x808b9c00,0x808e4000,'audio','AAC and SBR'),
(0xbfc00000,0xbfcfffff,'avvio','Scratchpad code (low power)'),
]
N=[ # eccezioni per nome, solo nelle zone senza file
(r'^(_tx_|tx_|_nx|IsrMmu|IsrEos|mips_|CPU_|Cop[A-Z])','sistema',None),
(r'^Gpio|^itoa|^perf_eval|^Uart|^Dma|^Ecc|^IsrDma','sistema',None),
(r'^Dcf[A-Z]','file',None),
(r'^_fx_|^Tl[A-Z]|^NorTl|^Fcu','file',None),
(r'^I43_(Ptp|Usb|Ufi|Dps|Dpof)|^AppDps','usb',None),
(r'^Avf?Api_','video',None),
(r'^(Haptic|Vibe|VTM|ImmVibe)','comandi',None),
(r'^LogFile_','fabbrica',None),
(r'^IPC_|^Ipc','resa',None),
(r'^(Awb|AWB|awb)','bianco',None),
(r'^(Af|AF|Zoom|FcsDrv|AfZoom)_','fuoco',None),
(r'^OIS_','ottica',None),
(r'^ADS_','scene',None),
(r'^UsbHost','usb',None),
]
def rng(a):
    for lo,hi,ar,m in R:
        if lo<=a<hi: return ar,m
file={}
for s,l in spans.items():
    if 'cygdrive/c' in s: continue
    l=sorted(l)
    for a in FA:
        if l[0]<=a<=l[-1]: file.setdefault(a,s)
info={}; prev=None; anchors=sorted(file)
import bisect
for a in FA:
    if a in file: info[a]=(parea(file[a]),file[a],'certain'); continue
    r=rng(a)
    n=G[a]['names'][0]
    i=bisect.bisect_left(anchors,a); p=file[anchors[i-1]] if i else None; q=file[anchors[i]] if i<len(anchors) else None
    ov=next((x for x in N if re.search(x[0],n)),None)
    if r and ov and ov[1]!=r[0]: r=(ov[1],'Scattered functions')
    if not r:
        ap=parea(p); aq=parea(q)
        short=lambda s:re.sub(r'^(\.\./)+','',s)
        if ov and ov[1] in(ap,aq): ar=ov[1]
        elif ap==aq: ar=ap
        else: ar=ov[1] if ov else ap
        r=(ar,f'Between {short(p)} and {short(q)}')
    info[a]=(r[0],r[1],'deduced')
if __name__=='__main__':
    c=collections.Counter(v[0] for v in info.values()); print(c.most_common(),len(info))
    print(collections.Counter(v[2] for v in info.values()))
    # gap senza regola con area dubbia
    for a in FA:
        if info[a][1].startswith('Between'):
            i=bisect.bisect_left(anchors,a)
            if parea(file[anchors[i-1]])!=parea(file[anchors[i]]): print(hex(a)[2:],info[a][0],G[a]['names'][0],end=' | ')
