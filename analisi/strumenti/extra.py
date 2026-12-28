# pagine aggiuntive: eseguito da write.py prima del README
import pickle
from show import D as PC
nm={n:a for a in seen for t,n in seen[a]}
def s16(b): return struct.unpack('<%dh'%(len(b)//2),b)
L=lambda n: link(inv[n]) if n in inv else code(n)
# ---------- USB remoto
t=nm['sAppCmd']; cmds=[(i,rd(t+i*8),rd(t+i*8+4)) for i in range(256)]; cmds=[c for c in cmds if c[1]]
DANGER={0xf9:'aggiorna il firmware dalla scheda',0xf2:'scrive in memoria o sulla flash interna',0xfa:'scrive a un indirizzo qualsiasi',0xb7:'formatta la memoria',0xba:'elimina o protegge foto e cartelle',0x95:'sostituisce un file',0xef:'esegue un comando del monitor',0x11:'configurazione di sistema',0x18:'scrive sui componenti interni',0x1b:'scrive sui componenti interni',0x1a:'configura il bus interno',0x38:'piedini del processore',0x3a:'piedini del processore',0x37:'piedini del processore',0x70:'otturatore',0x71:'flash',0x74:'flash',0x75:'flash',0xcb:'frequenza del processore',0x07:'impostazioni permanenti',0x08:'impostazioni permanenti',0x09:'impostazioni permanenti',0x06:'impostazioni permanenti',0xfb:'simula eventi interni',0x0e:'simula eventi interni',0x16:'porta seriale',0x14:'porta seriale',0xbf:'rimonta la memoria',0x23:'riavvia il sensore',0x63:'sensore',0x40:'sensore'}
def cls(i,n):
    if i in DANGER: return f'**Rischio:** {DANGER[i]}'
    if re.match(r'On(Get|Query|Xmt)',n): return 'Lettura'
    return 'Modifica'
rows=[]
for i,h,f in cmds:
    n=G[h]['names'][0]; rows.append(f"| `{i:02x}` | {link(h)} | {'sì' if f&1 else 'no'} | {cls(i,n)} |")
put('controllo-remoto-usb.md',f'''# Controllo remoto USB

[Inizio](README.md)

Il firmware contiene già il protocollo di controllo della piattaforma Zoran: {len(cmds)} comandi per leggere e cambiare esposizione, colore, modo di lavoro, file e memoria. **Non serve un firmware modificato.** Attivazione, versione, stato, lettura della memoria, scatto, scaricamento e scrittura in RAM sono **provati sulla macchina** ([prove](../analisi/studio/prove-usb.md)); il resto è ricavato dal codice. Dettagli di ogni comando: [studio USB](../analisi/studio/usb.md).

## Come si attiva

1. Sulla scheda, nella cartella principale, c'è un file `WDM.txt` (basta che esista; vale anche `TestForte.txt`). Con il custom dalla 0.6 in poi non serve: basta USB su **Computer**.
2. Nelle impostazioni il collegamento USB è su **Auto** (voce `0x18` = 0). Con **Printer** la macchina lascia il controllo dopo pochi secondi e passa a PTP (visto).
3. La macchina viene accesa **con il cavo USB già collegato**; nelle prove riuscite con il tasto ▶ (`S_CheckMode` sceglie il modo `0x23`).
4. {L('MountMedia')} trova il file e imposta `bWDMPCmode`.
5. {L('HCE_ChangeHCEMode4Bootup')} torna all'ultimo modo usato, imposta la modalità USB 0 e si collega. Dal codice dovrebbe partire l'anteprima e aprirsi l'obiettivo; nelle prove con ▶ la macchina finisce invece nel modo `23` (computer), con piattaforma a `0` e senza anteprima. Dal codice succede anche accendendo con Power, finché il cavo è collegato, e i tasti normali non riportano allo scatto.

La scheda deve essere esterna e non contenere file di aggiornamento o di taratura.

## Prove sulla macchina

Le prime prove. Quelle successive sono in [Prove via USB](../analisi/studio/prove-usb.md).

| Prova | Risultato |
|---|---|
| Accensione con `WDM.txt` | Compare `1fab:4343` |
| `f8` | `b1 10 00 00 01 11 f1 a1 79 04`, come previsto |
| `d0` | `00 30 00 00` |
| `f1` + `f3`, memoria di lavoro | Tre copie complete da 16 MB. Curve, matrici e spostamenti identici al firmware |
| USB su Printer | Controllo perso dopo pochi secondi, poi PTP `1026` |
| USB su Auto | Risposte regolari fino a 40 s; scollegata a circa 46 s, **causa non nota**. In un'accensione successiva attiva per oltre un minuto |
| `fa`, 4 byte a `801fea4c` | Tinta Retrò da −9/+14 a +40/−20, riletta corretta anche dopo 15 s; valori vicini invariati. Effetto sulle foto verificato dopo |

Il computer vede il dispositivo **VID `1fab`, PID `4343`** (8107 e 17219 in decimale), diverso da quello normale:

| Modalità USB | PID | Uso |
|--:|---|---|
| 0 | `4343` | Controllo remoto |
| 4 | `1026` | PTP, visto davvero sulla macchina |
| 5 | `1025` | Disco USB, visto davvero sulla macchina |
| 6 | `2016` | Disco e controllo insieme; nessun percorso trovato che la attivi, a parte i comandi interni |
| 7 | `3011` | Agente PTP |
| 8 | `1027` | Multipla: disco e PTP |
| 9 | `1337` | Personalizzata |

La tabella viene da `USBMODEDESC.BIN`. La corrispondenza dei PID 4 e 5 con quelli osservati conferma la lettura. Nel collegamento normale (modalità 4, 5 e 8) il canale di controllo non è attivo.

## Formato dei comandi

Richiesta di controllo USB sull'endpoint 0, letta da {L('UsbClientCommand')}:

| Campo | Valore |
|---|---|
| `bmRequestType` | `0x40` verso la macchina, `0xC0` verso il computer. Il bit 0 deve essere 0: altrimenti viene trattata come richiesta del disco USB |
| `bRequest` | ignorato |
| `wValue` | comando nel byte alto, parametro nel byte basso |
| `wIndex` | dato d'ingresso a 16 bit quando la richiesta è `0xC0` |
| `wLength` | 0: i dati passano dagli endpoint bulk. Diverso da 0: i dati passano nella richiesta stessa |

Gli endpoint bulk sono `0x01` verso la macchina e `0x81` verso il computer (nel codice hanno i numeri interni 2 e 3).

- Se un comando `0x40` riceve dati e deve anche rispondere, la risposta esce sempre dal bulk.
- `wLength` deve essere **esattamente** la lunghezza dei dati.
- Dopo un `0x40` con dati serve una pausa di circa 10–20 ms.
- Dopo una risposta mancata conviene fermarsi e riaccendere.

{L('CommandDispatch')} legge il dato d'ingresso se la colonna *Dati* dice "sì", esegue la funzione e rimanda tanti byte quanti ne indica il valore restituito. Il codice prevede gli stessi comandi sulla porta seriale interna, ma in questa versione è spento.

## Primo comando

`f8` ({L('OnGetCoachVersion')}) legge soltanto. Richiesta: `bmRequestType=C0`, `wValue=F800`, `wLength=10`.

## Comandi utili

| Comando | Dati | Effetto dal codice |
|---|---|---|
| `f8` | risposta di 10 byte | Versione della piattaforma |
| `d0` | risposta di 4 byte | Stato: due valori a 16 bit. La lettura azzera alcuni avvisi |
| `ee` | risposta di 4 byte | Stato dello scatto |
| `1f` | parametro = modo | Cambia modo: `40` anteprima, `50` scatto, `30` riposo, `90` riproduzione, `10` riavvio |
| `0d` | numero a 16 bit → valore a 16 bit | Legge un [parametro](parametri.md) |
| `0c` | numero e valore, 16+16 bit | Imposta un parametro |
| `fe` poi `ff` | indirizzo a 32 bit → valore a 32 bit | Legge un punto della memoria |
| `fa` | indirizzo e valore, 32+32 bit | Scrive un punto della memoria |
| `f1` | parametro = tipo; indirizzo e lunghezza, 32+32 bit | Prepara un trasferimento di memoria |
| `f3` / `f2` | lunghezza scelta con `f1` | Legge / scrive il blocco |
| `c1` | blocco di elaborazione immagine | Carica direttamente curve e matrici |
| `ef` | testo | Esegue un [comando del monitor](comandi-monitor.md) |

Tipi di `f1`: `1` memoria di lavoro, `2`–`5` e `7` memorie di massa interne o scheda a settori, `10` risorse, `11` comando del monitor (solo in scrittura). **Le scritture `2`–`5` e `7` agiscono sui settori: possono rendere inutilizzabile la macchina.**

`fe`/`ff` e `f1`/`f3` permettono di copiare la memoria della macchina accesa. `fa` permette di cambiare matrici e curve del [Photo Styler](stili-colore.md) **solo fino allo spegnimento**, senza toccare il firmware. Le foto rileggono le tabelle a ogni scatto; l'anteprima no, va riscelto lo stile. Scrittura ed effetto sulle foto sono provati.

## Tutti i comandi

La colonna *Effetto* è una classificazione mia, basata sul nome e, per quelli studiati, sul codice. "Modifica" non vuol dire innocuo. I comandi `63`, `bb`, `c1`, `c7` e `c8` leggono dati per conto loro anche se la colonna dice "no".

| Comando | Funzione | Dati in ingresso | Effetto |
|---|---|---|---|
'''+'\n'.join(rows))
# ---------- colore
g0=nm['ulCapGamma']
SEG=[(0,16,1,0),(132,28,4,16),(16,48,8,128),(160,96,16,512),(64,64,32,2048)]
def curve(i):
    w=struct.unpack('<256I',raw(g0+i*0x400,0x400)); o=[]
    for st,n,step,x0 in SEG: o+=[(x0+k*step,w[st+k]>>13,w[st+k]&0x1fff,step) for k in range(n)]
    return o
def at(c,x):
    p=[k for k in c if k[0]<=x][-1]; return p[1]+(x-p[0])*p[2]/256
XS=(32,64,128,256,512,1024,2048,3072,4095)
cv=[curve(i) for i in range(14)]
for c in cv: assert all(b[1]-a[1]>=-8 for a,b in zip(c,c[1:])),'curva non monotona'
M=nm['awbsColorConversion']; MN=['Normale','Bianco e nero','Negativo','Foto con flash','Video','Anteprima','Uso non trovato','Foto, ISO 400 circa','Foto, ISO 800 circa','Foto, ISO 1600 e oltre','Foto, cartella colori ("Fnac")']
mats=[s16(raw(rd(M+i*8),18)) for i in range(11)]
off=s16(raw(nm['awbCbCrOffset'],24)); assert off[:4]==(0,0,-23,20)
ST=[(0,'Normale','—'),(1,'Morbido','−1'),(2,'Vivace','+2'),(3,'Foresta','+1'),(4,'Retrò','−2'),(5,'Freddo','0'),(6,'Calmo','−1'),(7,'Classico (bianco e nero)','0'),(8,'Negativo','—'),(9,'RGB personalizzato','—')]
def gm(s): return '3 | 9' if s in(1,3,4) else '4 | 10' if s==7 else '0 | 8'
put('stili-colore.md',f'''# Stili e colore

[Inizio](README.md) · [Bianco e colore](bianco/README.md) · [Resa immagine](resa/README.md)

Come il Photo Styler costruisce i suoi stili. Valori letti dalle tabelle del firmware; contrasto −2, saturazione −2 e tinta RGB concordano con le misure già fatte sulle foto. Approfondimento e proposta anni '70: [studio colore](../analisi/studio/colore.md).

## Cosa cambia ogni stile

{L('SetPhotoStylePicker')} salva lo stile nella voce di configurazione `0x8a`. Per ogni stile tranne il 9 riporta RGB al centro (8/8/8), la saturazione al livello 2 e l'effetto a 0. Poi {L('AwbPhotoStyler')} applica curva, matrice, spostamento e rinforzo.

| N. | Stile (nome dedotto) | Curva foto | Curva anteprima e video | Matrice | Spostamento Cb / Cr | Saturazione | Altro |
|--:|---|--:|--:|---|---|--:|---|
'''+'\n'.join(f"| {n} | {t_} | {gm(n)} | {'Bianco e nero' if n==7 else 'Negativo' if n==8 else 'Normale'} | {('%d / %d'%(off[n*2],off[n*2+1])) if n in(3,4,5) else '0 / 0'} | {s} | {dict([(3,'Rinforzo dei colori "Forest"'),(6,'Rinforzo dei colori "Calm"'),(8,'Contrasto forzato a 5')]).get(n,'')} |" for n,t_,s in ST)+f'''

I nomi sono abbinati in base all'ordine dei testi interni e al comportamento. Retrò si chiama "Sepia", Classico "Black & White". Lo stile Morbido dimezza la nitidezza; `IPC_forPhotoStyler_Soft` è vuota. I rinforzi dei colori, compreso quello dello stile Normale, si spengono da ISO 400 circa.

{L('AeSetPhotoStylerGamma')} carica le curve 8, 9 e 10, che servono ad anteprima e video. A ogni scatto {L('AeSetGammaCapture')} carica invece **0, 3 o 4**, e in Beauty Shot 5, 6 o 7. Cambiare solo 8, 9 e 10 non cambia le foto.

Il contrasto scelto prima dello stile resta attivo, tranne con Negativo. Con il flash, i preset del bianco e il Custom Set vengono ignorati; tinta e stile funzionano.

## I cursori RGB

I tre cursori non cambiano la luminosità: diventano soltanto uno spostamento di tinta uguale in tutta la foto. Con R, G e B misurati come distanza dal centro:

- ΔCb = −((44·R + 85·G − 128·B + 32) / 64)
- ΔCr = (128·R − 108·G − 21·B + 32) / 64

Uno scatto di R vale quindi circa −0,7 Cb e +2 Cr. Uno stile predefinito può arrivare dove i cursori non arrivano perché cambia anche curva e rinforzo dei colori.

## Matrici da RGB a YCbCr

Tabella `awbsColorConversion`, valori divisi per 512.

| N. | Uso | Y | Cb | Cr | Indirizzo |
|--:|---|---|---|---|---|
'''+'\n'.join(f"| {i} | {MN[i]} | {m[0]}, {m[1]}, {m[2]} | {m[3]}, {m[4]}, {m[5]} | {m[6]}, {m[7]}, {m[8]} | `{rd(M+i*8):08x}` |" for i,m in enumerate(mats))+f'''

Le matrici a colori sono uguali. Per cambiare tutte le foto servono la 0, 3, 7, 8, 9 e 10.

## Curve di tono

`ulCapGamma`, indirizzo `{g0:08x}`, contiene 14 curve da 256 parole (1024 byte ciascuna). Ingresso e uscita vanno da 0 a 4095.

Ogni parola contiene il valore di uscita (bit 13 e superiori) e la pendenza (13 bit bassi, divisa per 256, per ogni unità d'ingresso). L'ordine in memoria non è quello della curva:

| Ingresso | Passo | Posizioni nella tabella |
|---|--:|---|
| 0–15 | 1 | 0–15 |
| 16–127 | 4 | 132–159 |
| 128–511 | 8 | 16–63 |
| 512–2047 | 16 | 160–255 |
| 2048–4095 | 32 | 64–127 |

Le posizioni 128–131 non sono usate. Lo schema viene da {L('AppConvertGammaLut')}. Le curve lette così risultano continue nei punti di giunzione.

Uscita per alcuni valori d'ingresso:

| Curva | '''+' | '.join(map(str,XS))+''' | Usata da |
|--:|'''+'--:|'*len(XS)+'---|\n'+'\n'.join(f"| {i} | "+' | '.join(f'{at(c,x):.0f}' for x in XS)+f" | {dict([(0,'Foto: Normale, Vivace, Freddo, Calmo, Negativo, RGB'),(3,'Foto: Morbido, Foresta, Retrò'),(4,'Foto: Classico'),(5,'Foto: Beauty Shot'),(6,'Foto: Beauty Shot'),(7,'Foto: Beauty Shot'),(8,'Anteprima e video, come 0'),(9,'Anteprima e video, come 3'),(10,'Anteprima e video, come 4')]).get(i,'')} |" for i,c in enumerate(cv))+f'''

## Vie per un look personalizzato

| Via | Cosa cambia | Rischio | Stato |
|---|---|---|---|
| Menu della macchina | Tinta, saturazione, contrasto, nitidezza | Nessuno | Disponibile ora |
| [Controllo USB](controllo-remoto-usb.md), scrittura in memoria | Curva, matrice, spostamento; sparisce allo spegnimento | Medio | Provato |
| Firmware modificato | Tutto, in modo permanente | Alto: può rendere inutilizzabile la macchina | Installato su una sola macchina |

Per un look anni '70 basta partire dai menu: contrasto −2, poi Retrò. Per valori su misura le tabelle sono la curva 3 (foto, `{g0+0xc00:08x}`), la curva 9 (anteprima e video) e la voce 4 di `awbCbCrOffset` (`{nm['awbCbCrOffset']+16:08x}`: due valori a 16 bit, Cb e Cr). La saturazione di Retrò è già −2. Le curve 3 e 9 valgono anche per Morbido e Foresta.
''')
# ---------- modi
H=nm['asHCEModes']; MD={1:'Spegnimento',0x23:'Collegamento al computer',0x24:'Impostazioni',0x25:'Prova di produzione',0x26:'Prova',0x1f:'Riproduzione',0x20:'Vista immagine',0x21:'Zoom in riproduzione',0x22:'Riproduzione video',0x13:'Autoritratto, nascosto',0x17:'Guida, nascosto',0x19:'Registratore vocale'}
o=['# Modi della macchina\n','[Inizio](README.md)\n',"Tabella `asHCEModes`: ogni modo ha una funzione di avvio, una di ingresso e una di uscita. L'ultimo modo usato è salvato nella voce di configurazione `0x3c`. Ogni riga della tabella contiene anche due tabelle dei tasti, descritte nello [studio dell'interfaccia](../analisi/studio/interfaccia.md) insieme ai menu.\n",'| Modo | Avvio | Ingresso | Uscita | Nota |\n|---|---|---|---|---|']
for i in range(40):
    v=[rd(H+i*20+j*4) for j in range(3)]
    if any(v): o.append(f"| `{i:02x}` | "+' | '.join(link(x) if x in fn else '—' for x in v)+f" | {MD.get(i,'')} |")
o.append(f'''
## Cosa decide il modo all'accensione

{L('S_CheckMode')}:

- cavo USB collegato → `23` ({L('HCE_ChangeHCEMode4Bootup')} passa prima da `26`);
- voci di configurazione `0x5b` = `51` e `0x5c` = `ae` → `25`, prova di produzione;
- altrimenti l'ultimo modo di scatto (`02`–`18` o `1b`–`1d`), oppure `02` se non valido.

## Combinazioni di tasti da evitare

| Quando | Tasti | Effetto nel codice |
|---|---|---|
| Accensione con scheda | Zoom tele + mezzo scatto | {L('RestoreADJData')}: tenta di sostituire la taratura con i file della scheda, poi **cancella quei file dalla scheda** |
| Accensione | Mezzo scatto + zoom grandangolo | Menu di servizio: può aggiornare subito o cambiare la taratura. Vedi [configurazione](../analisi/studio/configurazione.md) |
| Accensione con Play, senza scheda | Zoom grandangolo + mezzo scatto | **Formatta la memoria interna** |
| Spegnimento | Zoom grandangolo + mezzo scatto | {L('HCE_PowerOff')}: attiva la prova di produzione, **azzera le impostazioni e cancella le foto dalla memoria interna** |
| Spegnimento | Zoom tele + mezzo scatto | {L('HCE_PowerOff')}: disattiva la dimostrazione dello schermo frontale |

Le combinazioni allo spegnimento non valgono quando la macchina è stata accesa direttamente in riproduzione (`gSYSTEM+0x14` = 4, interpretazione mia).
''')
put('modi.md','\n'.join(o))
# ---------- parametri e messaggi
def idpage(p,title,intro,fns):
    tb=collections.defaultdict(lambda:[set() for _ in fns]); vals=collections.defaultdict(set); un=0
    for k,n in enumerate(fns):
        for c,_,r,_ in callsites(n):
            if r[0] is None: un+=1; continue
            tb[r[0]&0xffff][k].add(c)
            if r[1] is not None and r[1]<0x10000 and 'Get' not in n and 'Wait' not in n: vals[r[0]&0xffff].add(r[1])
    o=[f'# {title}\n','[Inizio](README.md)\n',intro+f' In {un} punti il numero è calcolato durante l\'esecuzione e non compare.\n','| Numero | Valori fissi usati | '+' | '.join(code(n) for n in fns)+' |\n|---|---|'+'---|'*len(fns)]
    for k in sorted(tb): 
        vs=sorted(vals[k]); o.append(f"| `{k:x}` | {', '.join(f'`{v:x}`' for v in vs[:8])}{' +%d'%(len(vs)-8) if len(vs)>8 else ''} | "+' | '.join(lst(sorted(s),4) or '—' for s in tb[k])+' |')
    put(p,'\n'.join(o)); print(p,len(tb),un)
idpage('parametri.md','Parametri della piattaforma','Parametri numerati che il codice Samsung imposta o legge nella piattaforma Zoran. Il numero è quello usato dai comandi USB `0c` e `0d`. Tutti i numeri sono esadecimali; il significato va dedotto da chi li usa; molti sono spiegati nello [studio](../analisi/studio/messaggi-parametri.md). I numeri `0`, `32`, `7a`, `c8` e `cb` non fanno nulla in questa versione.',['I43_SetParam','I43_GetParam'])
idpage('messaggi.md','Messaggi interni','Eventi numerati con cui le parti del firmware si parlano: tasti, fine scatto, scheda, USB. Numeri esadecimali. Per esempio `800` segnala il cambio di modo, `1e00` il cavo USB, `5400` tasti e accensione, `5b00` la configurazione USB. Altri significati e i numeri che qui mancano sono nello [studio](../analisi/studio/messaggi-parametri.md). `0`, `4734` e `ffff` non sono messaggi, ma valori letti male.',['HostPostMessage','I43_SendHCEMessage','HCE_WaitForMsg'])
# ---------- risorse
R=pickle.load(open('res.pkl','rb'))
RD=[(r'^MAIN\.SORT','Elenco dei simboli del firmware: è da qui che vengono i nomi della wiki'),(r'^PW_RES','Grafica dei menu Planetweb: 1388 immagini e 895 testi in 26 lingue, [decodificati](../analisi/studio/interfaccia.md)'),(r'^COP','Programma del coprocessore per l\'audio AAC (vedi [Codice ausiliario](codice-ausiliario.md))'),(r'^(H264|MPG|MPG4)','Microcodice del codificatore video'),(r'^GPP','Microcodice del processore ausiliario'),(r'^LCLUT','Tabella di correzione, dal nome per lo schermo'),(r'^(CTLUT|AWB)','Bilanciamento del bianco'),(r'^AEB?\.','Esposizione'),(r'^AF\.','Messa a fuoco'),(r'^AGC','Amplificazione del segnale'),(r'^ADC','Convertitore del sensore'),(r'^TG','Temporizzazione del sensore'),(r'^USBDEV','VID e classe USB'),(r'^USBMODE','PID per ogni modalità USB'),(r'^USB','Testi USB'),(r'^MEDIAF','Nomi scritti formattando una memoria'),(r'^WAV','Testi inseriti nei file audio'),(r'^AVI','Testi inseriti nei video'),(r'^(GAMMA|DLUT|YLUT)','Curva o tabella per lo schermo o la luminanza (dal nome)'),(r'^VIDSIZE','Dimensione video, vuota'),(r'^EPS','Tabella di ridimensionamento (dal nome)'),(r'^[IPB]\.BIN','Microcodice video (dal nome)')]
put('risorse.md','''# Disco delle risorse

[Inizio](README.md)

Dentro il firmware, alla posizione `0xa44840`, c'è un piccolo disco FAT16 chiamato `RESOURCE_A`, che la macchina vede come `a:`. Contiene '''+f'{len(R)} file'+'''. Le descrizioni vengono dal nome e, dove indicato nella wiki, dal contenuto.

Copia dei file: `analisi/risorse/`, non inclusa nella copia pubblica (file Samsung).

| File | Byte | Contenuto |
|---|--:|---|
'''+'\n'.join(f"| `{k}` | {it(len(v))} | {next((d for p,d in RD if re.search(p,k)),'Non identificato')} |" for k,v in sorted(R.items()))+f'''

## Unità

{L('AppResourceGetPath')} riconosce queste lettere: `A:` risorse, `B:` `C:` `S:` partizioni interne, `I:` memoria in uso, `R:` `E:` `D:` altre unità. La taratura della singola macchina sta in `C:` e **non è contenuta nel firmware**.
''')
# ---------- codice ausiliario
MM=pickle.load(open('match.pkl','rb'))[(0x200,0x80010000)]; fd,rec=MM
cp=pickle.load(open('cop.pkl','rb'))
def cand(s):
    s=sorted(s,key=lambda x:(len(x),x)); 
    return ' o '.join(code(dem.get(x,x)[:80]) for x in s[:3])+(f' (+{len(s)-3})' if len(s)>3 else '')
u1=sum(len(v)==1 for v in rec.values())
o=[f'''# Codice ausiliario

[Inizio](README.md)

## Caricatore

Il primo programma del file (posizione `0x200`, avvio a `80010040`) serve agli avvii dall'esterno (scheda, USB, seriale), non all'aggiornamento da menu. Ha una propria tabella di 1441 simboli, scoperta dopo aver costruito questo elenco, che nasce da un confronto: confrontando le istruzioni con il firmware principale ho riconosciuto **{len(rec)} funzioni su {len(fd)}**, di cui {u1} senza ambiguità. Dove più funzioni hanno istruzioni identiche sono elencate le candidate.

Una corrispondenza dice che il codice è uguale a meno degli indirizzi: per funzioni molto corte il nome può essere sbagliato.

| Indirizzo | Byte | Corrisponde a |
|---|--:|---|''']+[f"| `{a:08x}` | {fd[a]*4} | {cand(rec[a]) if a in rec else 'non riconosciuta'} |" for a in sorted(fd)]
o+=['''
## Blocco a `81000400`

Circa 3 KB alla posizione `0x100640`, in istruzioni compatte MIPS16. È il **secondo avvio**: legge dalla memoria interna il codice residente e lo avvia. Le sue 12 funzioni sono descritte nello [studio sull'aggiornamento](../analisi/studio/aggiornamento.md).

## Coprocessore audio

I quattro blocchi che si alternano a `bfc08000` sono programmi del codificatore AAC. Ognuno porta con sé i propri nomi.
''']
nc=0
for f,s in cp.items():
    fs=[x for x in s if x[2]==2 and x[4]]; nc+=len(fs)
    o+=[f'### {f}\n','| Indirizzo | Byte | Funzione |\n|---|--:|---|']+[f"| `{a:08x}` | {z or '—'} | {code(n)} |" for a,z,_,_,n in sorted(fs)]+['']
put('codice-ausiliario.md','\n'.join(o)); print('caricatore',len(fd),len(rec),'cop',nc)
# ---------- aggiornamento
put('aggiornamento.md',f'''# Aggiornamento del firmware

[Inizio](README.md)

## Percorso

1. {L('MountMedia')} cerca `i:\\FWUP.TXT`. Prima riga `upgrade dsp`, `ois`, `tsp` o `fpga`; seconda riga `keep` per non cancellare `FWUP.TXT` dopo l'uso. Le impostazioni vengono comunque azzerate.
2. {L('FirmwareUpgradeStandard')} prende il primo `.elf` nella cartella principale e ne legge il nome: modello, tipo, versione, variante.
3. {L('FirmwareUpgrade')} controlla la batteria. Con le varianti complete copia prima la taratura sulla scheda ({L('DefectBin_Get')}).
4. {L('I43_UpgradeFlashFromCard')} → {L('AppUpgradeFlashFromCard')} → {L('BurnUfcMain')} → {L('DownloadCard')} → {L('BurnNand')} scrive la memoria e rilegge per confronto.

## Controlli

| Controllo | Presente |
|---|---|
| Nome del modello | Sì |
| Dimensioni delle partizioni | Sì |
| Spazio disponibile | Sì |
| Rilettura dopo la scrittura | Sì |
| Integrità dei dati prima di cancellare | **No** |
| Somma di controllo o firma del file | **No**, percorso letto per intero |

La macchina **cancella prima di leggere tutti i dati**: un file troncato o una scheda guasta la possono lasciare senza firmware. L'aggiornamento normale cancella anche le **foto nella memoria interna**; la taratura resta.

Un firmware modificato verrebbe accettato, ma sulle macchine originali il recupero dopo una scrittura sbagliata **non è dimostrato**. Dopo la modifica del blocco 0 è riuscito su una macchina. Esistono indizi di una via USB o scheda nella memoria di avvio del processore: vedi lo [studio](../analisi/studio/aggiornamento.md).

## Taratura

I file `DEFECTIVEPIXEL0.BIN`, `DEFECTIVEPIXEL1.BIN`, `DEFECTIVEPIXVD0.BIN`, `DEFECTIVEPIXVD2.BIN` e `LSCLUT….BIN` sono specifici della singola macchina: pixel difettosi e correzione dell'obiettivo. Se compaiono sulla scheda vanno copiati al sicuro prima di formattarla. Come salvarli: [studio su configurazione e taratura](../analisi/studio/configurazione.md).
''')
EXTRA=dict(cmd=len(cmds),lo=len(fd),lr=len(rec),cop=nc)
