import sys,os,csv,shutil,re,subprocess,string
from args import *
import areas
from areas import info,G as _G
W_=__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'../../wiki'))
G=areas.G
raws=[n for a in FA for n in G[a]['names'] if n.startswith('_Z')]
dem=dict(zip(raws,subprocess.run(['c++filt'],input='\n'.join(raws),capture_output=True,text=True).stdout.split('\n')))
def disp(a): return dem.get(G[a]['names'][0],G[a]['names'][0])
def esc(s): return s.replace('\\','\\\\').replace('|','\\|').replace('<','&lt;').replace('*','\\*').replace('_','\\_').replace('[','\\[').replace('`',"'")
def code(s): 
    s=re.sub(r'\x1b?\[[0-9;]*m','',s); s=re.sub(r'[\r\n\t\x1b]+',' ',s).replace('`',"'").replace('|','¦').strip(); return f'`{s}`' if s else ''
def short(a,n=60):
    d=disp(a); return d if len(d)<=n else d[:n-1]+'…'
AREE=[ # chiave, cartella, titolo, testo
('avvio','avvio','Avvio e accensione',"Il percorso dall'accensione al sistema pronto: vettori della CPU, caricatore, avvio rapido, inizializzazione dello schermo e del sensore, codice a basso consumo. `_start` passa a `main`, che avvia ThreadX; da lì `tx_application_define` crea il thread `AppBootPrimary`."),
('sistema','sistema','Sistema operativo e hardware',"ThreadX, memoria, orologi, DMA, interruzioni, coprocessore, porte seriali, motori e timer. È lo strato `Os/` di Zoran, più l'adattatore FPilot di Samsung."),
('camera','camera','Logica della fotocamera',"Il programma Samsung che sta sopra la piattaforma: ciclo principale `HceMain`, stato (`GetSys…`/`SetSys…`), impostazioni (`Config…`), scheda, flash, e i ganci `Hce…` con cui la piattaforma chiama il codice Samsung."),
('modi','modi','Modi di scatto',"Ogni modo ha di solito un gruppo `HCE_<modo>Init/Constructor/Destructor` e gestori per tasti e timer. Qui ci sono anche Smart Auto, autoscatto, scatto a tocco e registrazione vocale."),
('comandi','comandi','Tasti, tocco, movimento e vibrazione',"Pulsanti, touch screen, accelerometro, riconoscimento dei gesti disegnati (`dio…`, `pair_…`) e vibrazione Immersion VibeTonz."),
('interfaccia','interfaccia','Menu e schermate',"Le schermate (`ui_osd_…`, `UI_…`, `OSD_Get_Data_…`) e il motore grafico Planetweb che le disegna (`OSDMgr_…`, `PLayout_…`)."),
('display','display','Schermi e disegno',"Uscita video, LCD, HDMI (CEC), disegno di base (GDI) e schermo frontale comandato da FPGA."),
('sensore','sensore','Sensore',"Configurazione e lettura del CCD, code dei fotogrammi e raccolta delle statistiche usate da esposizione, fuoco e bianco."),
('ottica','ottica','Stabilizzatore ottico e zoom',"Stabilizzatore ottico (`OIS_…`), generatore di tempi del CCD e passi dello zoom."),
('fuoco','fuoco','Autofocus',"Motori dell'obiettivo, scansione del contrasto (`Af_Saf…`), fuoco continuo (`Af_Caf…`) e procedure di taratura (`Adj_Af…`, `Adj_Tilt…`). **Le funzioni `Adj_` sono di fabbrica.**"),
('esposizione','esposizione','Esposizione automatica',"Misura della luce, linea di programma, diaframma, otturatore, ISO, gamma e correzione della caduta di luce (LSC). `AeSetPhotoStylerGamma` sceglie la curva di tono del Photo Styler. `AeDebugInit` legge i file di debug dalla scheda."),
('bianco','bianco','Bilanciamento del bianco e colore',"Calcolo dei guadagni e della matrice colore. `AwbSetColorConvert` applica saturazione e spostamento RGB, cioè i controlli usati dal preset Anni '70. È chiamata anche da `AwbPhotoStyler`."),
('scene','scene','Scene, inseguimento e stabilizzazione digitale',"Riconoscimento automatico della scena (`ADS_…`), inseguimento del soggetto (`OBJTracking_…`) e stabilizzazione digitale."),
('volti','volti','Volti',"Rilevamento e riconoscimento dei volti, sorriso, occhi chiusi, ritocco della pelle e occhi rossi."),
('resa','resa','Resa immagine (IPC)',"Il modulo `IPC_…` di Samsung: sceglie riduzione del rumore, nitidezza, soppressione cromatica e correzione della distorsione in base a ISO e scena. Contiene l'interruttore **RAW** (`IPC_LoadDebugScript`)."),
('immagine','immagine','Pipeline immagine',"I blocchi hardware che trasformano i dati del sensore in immagine: gamma, colore, rumore, scala, rotazione, distorsione, JPEG."),
('scatto','scatto','Scatto e salvataggio',"La sequenza di scatto: memoria, lettura del sensore, elaborazione, compressione, EXIF, maker note e scrittura del file."),
('video','video','Video',"Registrazione, riproduzione e montaggio dei filmati; formati contenitore (`Avf`), codec (`Av`) e codec hardware (`Avz`)."),
('audio','audio','Audio',"Riproduzione, registrazione, suoni di sistema, AAC."),
('riproduzione','riproduzione','Riproduzione e modifica foto',"Visualizzazione, album, presentazioni, ritaglio, filtri, cestino, protezione e ordini di stampa."),
('album','album','Database degli album',"Un database SQL completo in C++ (classi `MC…`, `MI…`, `CC…`) usato per ordinare le foto per data, colore, tema e persona. È grande ma non influisce sulla resa delle foto."),
('file','file','File e memorie',"File system, scheda SD, memoria interna NAND, traduzione dei settori, cartelle DCIM e area utente."),
('usb','usb','USB, PTP e stampa',"Collegamento al computer (PTP e archivio di massa), PictBridge e ordini di stampa DPOF. Vedi anche [USB e PTP](../usb-ptp.md)."),
('zcam','piattaforma','Servizi della piattaforma Zoran',"Lo strato `Zcam/`: funzioni `I43_…` (interfaccia pubblica), `App…` (comandi) e server di anteprima, scatto e riproduzione."),
('monitor','monitor','Monitor di debug',"Una riga di comando interna per sviluppatori. L'elenco completo dei comandi è in [Comandi monitor](../comandi-monitor.md)."),
('fabbrica','fabbrica','Fabbrica, taratura e registro',"Prove di produzione, regolazioni, registro eventi e programmazione dell'FPGA. **Sono funzioni da non attivare:** possono cambiare la taratura."),
('aggiornamento','aggiornamento','Aggiornamento del firmware',"Lettura del file `.elf` dalla scheda, scrittura della memoria flash, copia e ripristino dei dati di taratura."),
('librerie','librerie','Librerie generiche',"Codice non specifico della fotocamera: libreria C, C++, libpng, zlib, XML, FreeType e HarfBuzz."),
]
AD={k:d for k,d,_,_ in AREE}; AT={k:t for k,_,t,_ in AREE}
NOTE={
'IPC_LoadDebugScript':"Legge `i:\\ipc_d`: `save raw mode` attiva il RAW, `load raw mode` carica `i:\\test.raw`",
'IPC_GetInfoDebug':"Punto da cui parte il controllo della modalità RAW",
'IPC_RawSave':"Scrive `RAW_nnnn.srw` con dati a 16 bit",
'IPC_Setting':"Impostazioni di resa a ogni scatto; passa anche dalla modalità RAW",
'HceCaptureDramManipulation':"Gancio eseguito a ogni scatto sui dati in memoria: bianco, esposizione, resa",
'AwbGetRGB2YUV_CCGaimMatrixFromSDCard':"Legge la matrice colore da `i:\\AWBRGB2YUV.txt`; **nessun chiamante trovato**",
'AeDebugInit':"Attiva il debug dell'esposizione secondo i file `i:\\ae….txt`",
'MountMedia':"Monta la scheda e controlla i file speciali (vedi [File sulla scheda](../file-su-scheda.md))",
'FirmwareUpgradeStandard':"Riconosce il file di aggiornamento dal nome",
'RestoreADJData':"**Ripristina la taratura dalla scheda**",
'PtpSendObjectInfoHandler':"Gestisce i comandi 0x100C e 0x9005",
'PtpSendObjectHandler':"Gestisce i comandi 0x100D e 0x9006",
'AeSetPhotoStylerGamma':"Sceglie la curva di tono del Photo Styler",
'AwbSetColorConvert':"Applica matrice colore, saturazione e spostamento RGB",
'AwbPhotoStyler':"Applica allo stile scelto curva, contrasto, matrice, spostamento e rinforzo (vedi [Stili e colore](../stili-colore.md))",
'SetPhotoStylePicker':"Salva lo stile scelto e riporta al centro RGB, saturazione ed effetto",
'AeGetAE_SMEAR_CHANGE':"Restituisce sempre 1: per questo il Photo Styler usa le curve 8, 9 e 10",
'AppConvertGammaLut':"Converte una curva di tono nel formato del processore",
'S_CheckMode':"Sceglie il modo all'accensione (vedi [Modi](../modi.md))",
'HCE_PowerOff':"Spegne; con grandangolo e mezzo scatto premuti **azzera impostazioni e memoria interna**",
'UsbClientCommand':"Legge una richiesta USB: comando e parametro in `wValue`",
'UsbVendorCommandThread':"Riceve i comandi del [controllo remoto](../controllo-remoto-usb.md)",
'CommandDispatch':"Esegue un comando del [controllo remoto](../controllo-remoto-usb.md)",
'OnMonitorCmd':"Passa un testo al monitor di debug",
'OnUpgradeFlashFromCard':"**Avvia la scrittura del firmware dalla scheda**",
'DefectBin_Get':"Copia sulla scheda la taratura della macchina",
'HceMain':"Ciclo principale: riceve i messaggi e li smista",
'HCE_ChangeHCEMode':"Cambia modo della macchina",
'MonitorFuncCall':"Chiama una funzione a un indirizzo scelto",
}
def behav(a):
    g=G[a]; ws=[w for w in words(a,g['n']) if w]; n=len(ws)
    if not ws: return None
    if ws==[0x03e00008]: return 'Vuota: non fa nulla'
    if n<=5 and 0x03e00008 in ws and not g['calls']:
        o=[w for w in ws if w!=0x03e00008]
        if len(o)==1:
            w=o[0]
            if w>>16==0x2402: v=w&0xffff; return f"Restituisce sempre {v-65536 if v&32768 else v}"
            if w==0x00001021: return 'Restituisce sempre 0'
        r={}; tgt=None;st=[];ok=True
        for w in ws:
            op=w>>26; rs=w>>21&31; rt=w>>16&31; im=w&0xffff; si=im-65536 if im&32768 else im
            if op==15: r[rt]=im<<16
            elif w==0x03e00008: pass
            elif op in(32,33,35,36,37) and (rs in r or rs==28): 
                st.append(('L',(r.get(rs,GP)+si)&0xffffffff,rt))
            elif op in(40,41,43) and (rs in r or rs==28): st.append(('S',(r.get(rs,GP)+si)&0xffffffff,rt))
            else: ok=False
        if ok and len(st)==1:
            q=sym(st[0][1])
            if q:
                nme=q[0]+(f'+0x{q[1]:x}' if q[1] else '')
                if st[0][0]=='L' and st[0][2]==2: return f'Restituisce `{nme}`'
                if st[0][0]=='S' and st[0][2]==4: return f'Imposta `{nme}`'
                if st[0][0]=='S' and st[0][2]==0: return f'Azzera `{nme}`'
    if n<=12 and len(g['calls'])==1 and g['calls'][0] in fn and not g['br'] and not g['ind']: return f"Breve; unica chiamata a {code(short(g['calls'][0]))}"
    return None
B={a:behav(a) for a in FA}
srcrx=re.compile(r'^[\w./\\: -]*\.(c|cpp|cc|C)$')
def seen_(a):
    g=G[a]; p=[]
    n=next((NOTE[x] for x in g['names'] if x in NOTE),None)
    if n: p.append(n)
    if B[a]: p.append(B[a])
    st=[re.sub(r'(AceDB Created By).*',r'\1…',s,flags=re.S) for s in g['st'] if not srcrx.match(s) and len(s.strip())>2]
    if st: p.append('Testi: '+', '.join(code(s[:48]+('…' if len(s)>48 else '')) for s in st[:3])+(f' +{len(st)-3}' if len(st)>3 else ''))
    gl=[x for x in g['gl'] if not x.startswith(('__FUNC','__func'))]
    if gl and (not B[a] or B[a].startswith('Breve')): p.append('Dati: '+', '.join(code(x) for x in gl[:3])+(f' +{len(gl)-3}' if len(gl)>3 else ''))
    if not p and g['ind'] : p.append('Chiama tramite puntatore')
    return '. '.join(p)
def lst(l,k=5): return ', '.join(code(short(x,40)) for x in l[:k])+(f' +{len(l)-k}' if len(l)>k else '')
def callers_(a):
    g=G[a]
    if g['callers']: return lst(g['callers'])
    if g['taken']: return 'via puntatore: '+lst(g['taken'],3)
    if g['tab']: return 'in tabella: '+', '.join(code(dem.get(x,x)[:40]) for x in g['tab'][:2])
    return '—'
