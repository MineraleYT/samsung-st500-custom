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
(0x80054d00,0x80054ebc,'sistema','Bus seriale Z2C'),
(0x800537f0,0x80054d00,'sistema','Bus seriale Z2C'),
(0x801bb850,0x801bbf80,'esposizione','Esposizione automatica (AE)'),
(0x801d1ab0,0x801d1dc0,'scene','Riconoscimento scena (ADScene)'),
(0x802c4c00,0x802c55e0,'usb','USB host: richieste standard'),
(0x802cc2f4,0x802e2400,'librerie','libpng e zlib'),
(0x80707f98,0x80708040,'camera','Interruzioni e monitor'),
(0x80712000,0x80712da0,'volti','Ritocco e rilevamento volti'),
(0x80712da0,0x80713000,'volti','Ritocco e rilevamento volti'),
(0x8071c00c,0x8071c300,'audio','Audio di sistema e suoni'),
(0x807202cc,0x80721740,'fabbrica','Test automatici (TestForte, Tautology)'),
(0x8073ec0c,0x8073f268,'modi','Modi di scatto'),
(0x807400cc,0x80740200,'camera','Scheda, flash e temporizzatori'),
(0x807464e4,0x80748484,'comandi','Accelerometro'),
(0x8074a244,0x80752490,'fabbrica','Programmazione FPGA (JTAG)'),
(0x8032c814,0x8032c944,'riproduzione','Correzione occhi rossi'),
(0x8032c944,0x8032e2fc,'usb','Collegamento a PC e stampante'),
(0x8032e2fc,0x8032fb64,'riproduzione','Lettura file ed EXIF'),
(0x80353524,0x8035a000,'fabbrica','Regolazioni di produzione'),
(0x8036a000,0x80370414,'aggiornamento','Aggiornamento e dati di taratura'),
(0x80370414,0x80371d00,'volti','Ritocco pelle (SDIC)'),
(0x80756e64,0x80757040,'interfaccia','Menu e schermate'),
(0x8081ba1c,0x8081bc00,'comandi','Riconoscimento gesti (dio)'),
(0x808a1ba0,0x808a2000,'scene','Riconoscimento scena (ADScene)'),
(0x808a6320,0x808a9714,'scene','Inseguimento soggetto'),
(0x808a9714,0x808ade00,'sistema','FPilot: adattamento ThreadX'),
(0x808adf00,0x808ae288,'album','Estrazione colori'),
(0x808afcf4,0x808afe38,'audio','Audio di sistema e suoni'),
(0x808afe38,0x808b0100,'sistema','Porta seriale GSIU'),
(0x80259c9c,0x8025a4ac,'video','Lettore AVI'),
(0x800da888,0x800db84c,'display','GDI: primitive grafiche'),
(0x802ed700,0x802ee2a8,'monitor','Comandi monitor'),
(0x808b5260,0x808b5e0c,'scatto','File TIFF'),
(0x8015fa00,0x8015ff78,'zcam','Comandi fuoco (AppAf)'),
(0x80186a00,0x80186b04,'zcam','Audio in riproduzione'),
(0x807b4000,0x807b4a18,'audio','Codec ASC'),
 # intervalli senza file: (inizio, fine, area, modulo)
(0x80000180,0x80000800,'avvio','Vettori ed entry point'),
(0x80000800,0x80000bb0,'librerie','Libreria C: primitive'),
(0x80000bb0,0x80002c80,'avvio','Configurazione scheda e LCD all\'accensione'),
(0x80002c80,0x80003960,'avvio','Avvio rapido e batteria'),
(0x80003960,0x80004f00,'camera','Hardware camera: LCD, FPGA, pin'),
(0x80004f00,0x800069b0,'esposizione','Diaframma, otturatore e stato AE'),
(0x800069b0,0x80007800,'sistema','Inizializzazione periferiche'),
(0x80052000,0x80053600,'librerie','Libreria C: stringhe e memoria'),
(0x80054d00,0x8005a57c,'ottica','CCD, generatore di tempi e zoom'),
(0x8005a57c,0x8005ae00,'camera','Configurazione, flash e I2C'),
(0x8005ae00,0x8005c7d8,'ottica','Stabilizzatore ottico (OIS)'),
(0x8005dcb0,0x80062a00,'fabbrica','Registro eventi su NAND (LogFile)'),
(0x80062a00,0x80083d00,'fuoco','Autofocus e motori'),
(0x80083d00,0x80084a00,'sistema','Coprocessore'),
(0x80084a00,0x80087000,'camera','Ganci della piattaforma (Hce)'),
(0x80087000,0x80093b00,'resa','IPC: resa immagine (parte 1)'),
(0x80093b00,0x80093be0,'sistema','Coprocessore'),
(0x801b1b68,0x801b2800,'zcam','Statistiche AE/AF/AWB'),
(0x801b2800,0x801bba00,'librerie','Libreria C: printf e stdio'),
(0x801bba00,0x801d1c48,'esposizione','Esposizione automatica (AE)'),
(0x801d1d34,0x801d3000,'scene','Riconoscimento scena (ADScene)'),
(0x801d3000,0x801d3380,'esposizione','Maker note AE'),
(0x801d3380,0x801e7f00,'bianco','Bilanciamento del bianco (AWB)'),
(0x801e7f00,0x801e8d00,'esposizione','Anti-sfarfallio (gate rate)'),
(0x801e8d00,0x801f3000,'esposizione','Esposizione per scena (STW_AE)'),
(0x801f3000,0x801fff00,'bianco','Bilanciamento del bianco: calcolo'),
(0x801fff00,0x80224000,'resa','IPC: resa immagine (parte 2)'),
(0x802c5000,0x802c9e00,'librerie','Runtime C++: eccezioni'),
(0x802c9ce0,0x802cd000,'librerie','Runtime C++'),
(0x802cd000,0x802e2400,'librerie','libpng e zlib'),
(0x803849bc,0x8052d800,'volti','Motore di riconoscimento volti (Ola, FR_Engine)'),
(0x8052d800,0x805d1fff,'album','Database album (MintDB / Acebed)'),
(0x805d1fe0,0x806f0000,'album','Database: interfaccia SQL e sistema'),
(0x806f0000,0x80700c80,'camera','Ganci della piattaforma (Hce)'),
(0x80707c00,0x80708000,'usb','Archivio di massa'),
(0x80708000,0x80708b00,'camera','Interruzioni e monitor'),
(0x80708b00,0x80712da0,'fuoco','Autofocus: scansione e taratura'),
(0x80713000,0x80718c00,'volti','Rilevamento volti: collegamento con la camera'),
(0x8071b091,0x8071c300,'scene','Stabilizzazione digitale e inseguimento'),
(0x8071c300,0x8071f400,'audio','Audio di sistema e suoni'),
(0x8071f400,0x80720000,'fabbrica','Test automatici (TestForte, Tautology)'),
(0x80720000,0x80728300,'comandi','Pulsanti'),
(0x80728300,0x8072db00,'modi','Autoscatto, collage, volti e scatto a tocco'),
(0x8072db00,0x80730600,'camera','Stato del sistema (GetSys/SetSys)'),
(0x80730600,0x80737000,'camera','Impostazioni e configurazione'),
(0x80737000,0x8073ec0c,'modi','Modi di scatto'),
(0x8073ec0c,0x8073ec80,'modi','Modi di scatto'),
(0x8073ec80,0x80740200,'comandi','Vibrazione (VibeTonz) e prove tasti'),
(0x80740200,0x80742e00,'camera','Scheda, flash e temporizzatori'),
(0x80742e00,0x80746600,'comandi','Touch screen'),
(0x80746600,0x80748300,'comandi','Accelerometro'),
(0x80748300,0x8074a400,'display','LCD frontale (FPGA)'),
(0x8074a400,0x80752000,'fabbrica','Programmazione FPGA (JTAG)'),
(0x80752000,0x80753100,'scatto','Maker note'),
(0x80753100,0x80757000,'riproduzione','Modifica immagini'),
(0x80757000,0x807b4000,'interfaccia','Menu e schermate'),
(0x80808300,0x8080f000,'librerie','Libreria C'),
(0x8080f000,0x80811500,'librerie','Virgola mobile'),
(0x80811500,0x8081bc00,'fuoco','Algoritmi autofocus (contrasto e AF continuo)'),
(0x8081bc00,0x80833000,'comandi','Riconoscimento gesti (dio)'),
(0x80833000,0x8083e000,'comandi','Vibrazione (Immersion VibeTonz)'),
(0x8083e000,0x80854000,'interfaccia','Motore grafico Planetweb'),
(0x80854000,0x80883700,'librerie','FreeType e gestione font'),
(0x80883700,0x808a2000,'librerie','HarfBuzz (scritture complesse)'),
(0x808a2000,0x808a6600,'scene','Riconoscimento scena (ADScene)'),
(0x808a6600,0x808a9a80,'scene','Inseguimento soggetto'),
(0x808a9a80,0x808ae200,'sistema','FPilot: adattamento ThreadX'),
(0x808ae200,0x808b0100,'album','Estrazione colori'),
(0x808b0100,0x808b3500,'sistema','Porta seriale GSIU'),
(0x808b7c00,0x808b9c00,'librerie','Libreria C: matematica'),
(0x808b9c00,0x808e4000,'audio','AAC e SBR'),
(0xbfc00000,0xbfcfffff,'avvio','Codice in scratchpad (basso consumo)'),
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
    if a in file: info[a]=(parea(file[a]),file[a],'certo'); continue
    r=rng(a)
    n=G[a]['names'][0]
    i=bisect.bisect_left(anchors,a); p=file[anchors[i-1]] if i else None; q=file[anchors[i]] if i<len(anchors) else None
    ov=next((x for x in N if re.search(x[0],n)),None)
    if r and ov and ov[1]!=r[0]: r=(ov[1],'Funzioni sparse')
    if not r:
        ap=parea(p); aq=parea(q)
        short=lambda s:re.sub(r'^(\.\./)+','',s)
        if ov and ov[1] in(ap,aq): ar=ov[1]
        elif ap==aq: ar=ap
        else: ar=ov[1] if ov else ap
        r=(ar,f'Tra {short(p)} e {short(q)}')
    info[a]=(r[0],r[1],'dedotto')
if __name__=='__main__':
    c=collections.Counter(v[0] for v in info.values()); print(c.most_common(),len(info))
    print(collections.Counter(v[2] for v in info.values()))
    # gap senza regola con area dubbia
    for a in FA:
        if info[a][1].startswith('Tra'):
            i=bisect.bisect_left(anchors,a)
            if parea(file[anchors[i-1]])!=parea(file[anchors[i]]): print(hex(a)[2:],info[a][0],G[a]['names'][0],end=' | ')
