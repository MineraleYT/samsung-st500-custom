from gen import *
assert not os.path.exists(W_) or os.path.exists(W_+'/funzioni.csv')
if os.path.exists(W_): shutil.rmtree(W_)
os.makedirs(W_+'/indice')
def put(p,t):
    os.makedirs(os.path.dirname(W_+'/'+p),exist_ok=True); open(W_+'/'+p,'w').write(t.rstrip()+'\n')
corti=lambda l:[x if len(x)<=48 else x[:47]+'…' for x in (re.sub(r'(AceDB Created By).*',r'\1…',s,flags=re.S) for s in l[:3])]
it=lambda n:f'{n:,}'.replace(',','.')
clean=lambda s:re.sub(r'^(\.\./)+','',s)
page={}; stats={}
for k,d_,t,txt in AREE:
    fs=[a for a in FA if info[a][0]==k]
    sec=collections.OrderedDict()
    for a in fs: sec.setdefault((clean(info[a][1]),info[a][2]),[]).append(a)
    pages=[[]];cnt=0
    for key,l in sec.items():
        for i in range(0,len(l),400):
            ch=l[i:i+400]
            if cnt and cnt+len(ch)>400: pages.append([]);cnt=0
            pages[-1].append((key,ch,i>0));cnt+=len(ch)
    loc=[]
    for pi,p in enumerate(pages,1):
        pn=f'funzioni-{pi:02d}.md'
        o=[f'# {t}: funzioni, parte {pi} di {len(pages)}\n',f'[Inizio](../README.md) · [{t}](README.md)'+(f' · [precedente](funzioni-{pi-1:02d}.md)' if pi>1 else '')+(f' · [successiva](funzioni-{pi+1:02d}.md)' if pi<len(pages) else '')+'\n']
        for (title,conf),l,cont in p:
            o.append(f"## {esc(title)}{' (continua)' if cont else ''}\n")
            o.append(f"{len(l)} funzioni, da `{l[0]:08x}` a `{l[-1]:08x}`. "+('File sorgente certo.' if conf=='certo' else 'Raggruppamento dedotto.')+'\n')
            o.append('| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |\n|---|---|--:|---|---|---|')
            for a in l:
                g=G[a]; nn=' = '.join(code(dem.get(x,x)[:110]) for x in g['names'][:3])
                o.append(f"| `{a:08x}` | {nn} | {g['n']*4} | {seen_(a)} | {lst([c for c in g['calls'] if c in fn]) or '—'} | {callers_(a)} |"); page[a]=(d_,pn)
            o.append('')
        put(f'{d_}/{pn}','\n'.join(o))
        for (title,conf),l,cont in p: loc.append((title,conf,l,pn,cont))
    by=sum(G[a]['n'] for a in fs)*4; stats[k]=(len(fs),by,len(pages))
    kn=[(n,inv[n]) for n in NOTE if n in inv and info[inv[n]][0]==k]
    top=sorted(fs,key=lambda a:-len(G[a]['callers']))[:12]; big=sorted(fs,key=lambda a:-G[a]['n'])[:12]
    o=[f'# {t}\n','[Inizio](../README.md)\n',txt+'\n',f'**{it(len(fs))} funzioni**, {it(by//1024)} KB di codice.\n']
    if kn: o+=['## Funzioni studiate a mano\n','| Funzione | Cosa fa | Pagina |\n|---|---|---|']+[f"| `{n}` | {NOTE[n]} | [{page[a][1][:-3]}]({page[a][1]}) |" for n,a in kn]+['']
    o+=['## Funzioni più richiamate\n',', '.join(f"{code(short(a,50))} ({len(G[a]['callers'])})" for a in top if G[a]['callers'])+'\n','## Funzioni più grandi\n',', '.join(f"{code(short(a,50))} ({it(G[a]['n']*4)} byte)" for a in big)+'\n']
    o+=['## Contenuto\n','| Gruppo | Origine | Funzioni | Indirizzi | Pagina |\n|---|---|--:|---|---|']
    for title,conf,l,pn,cont in loc: o.append(f"| {esc(title)}{' (continua)' if cont else ''} | {'file certo' if conf=='certo' else 'dedotto'} | {len(l)} | `{l[0]:08x}`–`{l[-1]:08x}` | [{pn[:-3]}]({pn}) |")
    put(f'{d_}/README.md','\n'.join(o))
# indice alfabetico
let=collections.defaultdict(list)
for a in FA:
    for n in G[a]['names']:
        d=dem.get(n,n); c=d.lstrip('_~')[:1].upper(); let[c if c in string.ascii_uppercase and c else '0-9'].append((d,a))
for c,l in let.items():
    l.sort(key=lambda x:(x[0].lstrip('_').lower(),x[1])); parts=[l[i:i+1500] for i in range(0,len(l),1500)]
    for i,p in enumerate(parts,1):
        fnm=f"{c}{'' if len(parts)==1 else '-%d'%i}.md"
        nav=' · '.join(f"[{j}]({c}-{j}.md)" for j in range(1,len(parts)+1)) if len(parts)>1 else ''
        put(f'indice/{fnm}',f'# Indice: {c}\n\n[Inizio](../README.md) · [Indice](README.md) {nav}\n\n| Funzione | Indirizzo | Area |\n|---|---|---|\n'+'\n'.join(f"| {code(d[:140])} | `{a:08x}` | [{AT[info[a][0]]}](../{page[a][0]}/{page[a][1]}) |" for d,a in p))
    let[c]=(len(l),len(parts))
put('indice/README.md','# Indice alfabetico\n\n[Inizio](../README.md)\n\nIl trattino basso iniziale è ignorato nell\'ordinamento.\n\n| Lettera | Nomi | Pagine |\n|---|--:|---|\n'+'\n'.join(f"| {c} | {it(n)} | "+(' '.join(f'[{j}]({c}-{j}.md)' for j in range(1,p+1)) if p>1 else f'[{c}]({c}.md)')+' |' for c,(n,p) in sorted(let.items())))
# CSV
with open(W_+'/funzioni.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow('indirizzo,nome,nome_simbolo,byte,area,gruppo,origine_gruppo,visibilita,confini,comportamento,chiama,chiamata_da,puntatore_in,tabelle,chiamate_indirette,dati,testi,pagina'.split(','))
    J=lambda l:' '.join(G[c]['names'][0] for c in l if c in fn)
    for a in FA:
        g=G[a]; w.writerow([f'{a:08x}',disp(a),' = '.join(g['names']),g['n']*4,info[a][0],clean(info[a][1]),info[a][2],g['bind'],'esatti' if g['src']=='fde' else 'stimati',(B[a] or '').replace('`',''),J(g['calls']),J(g['callers']),J(g['taken']),' '.join(g['tab']),g['ind'],' '.join(g['gl']),' ¦ '.join(corti(g['st'])),'/'.join(page[a])])
def link(a,up=''): return f"[{code(short(a))}]({up}{page[a][0]}/{page[a][1]})"
# monitor
o=['# Comandi del monitor di debug\n','[Inizio](README.md)\n',"Il firmware contiene una riga di comando per sviluppatori. Le descrizioni in inglese sono quelle originali scritte nel firmware.\n","Nel codice i comandi arrivano da tre punti: il thread `MonitorMain`, la funzione `I43_MonitorCmd` e i comandi USB interni `OnMonitorCmd`. La via più semplice sembra il [controllo remoto USB](controllo-remoto-usb.md), comando `ef`; **non è stata provata**. La console seriale non è disponibile nell'uso normale: `MonitorMain` si chiude quando parte `HceMain`. Alcuni comandi scrivono direttamente in memoria o sui motori: non usarli alla cieca.\n"]
tot=0
for sa in sorted(seen):
    for t,n in seen[sa]:
        if n.startswith('sMonitor'):
            rows=[]
            j=0
            while True:
                v=[rd(sa+j*16+x*4) for x in range(4)]
                if None in v or not v[0] or v[3] not in fn: break
                rows.append((cstr(v[0]) or raw(v[0],1).decode('latin1'),*( (cstr(x) or '') if x else '' for x in v[1:3]),v[3])); j+=1
            if rows:
                tot+=len(rows); o+=[f'## {n[8:]}\n','| Comando | Parametri | Descrizione originale | Funzione |\n|---|---|---|---|']+[f'| {code(c)} | {code(p)} | {esc(x.strip())} | {link(f)} |' for c,p,x,f in rows]+['']
put('comandi-monitor.md','\n'.join(o)); print('monitor',tot)
# file scheda
card=collections.defaultdict(list)
for a in FA:
    for s in G[a]['st']:
        if re.match(r'(?i)^[iac]:[\\/]',s): card[s.strip()].append(a)
KN={r'i:\ipc_d':('RAW','Attiva la modalità RAW se contiene `save raw mode`'),r'i:\test.raw':('RAW','Immagine caricata da `load raw mode`')}
RISK=re.compile(r'(?i)up\.grade|\.elf|fwup|ani_upgrade|DEFECT|LSC|ADJ|RESET|SampleProduct|Tautology|TestForte|WDM|aesetlsc|OneCard|e2p|config|burnin|serial|mcu|flash|OIS|\.hex|CHECK|\.bin|aedebug\.txt|ACCEL|adjust|aeconfirm|aeiso100|aelinearity|aeflash|default_BG|qa\.txt|LENS|IRIS|SHUTTER|_OB|TILT|punt')
o=['# File letti o scritti sulle memorie\n','[Inizio](README.md)\n',"Tutti i percorsi scritti in chiaro nel codice. `i:` è la memoria in uso (di norma la scheda), `c:` è la memoria interna, `a:` contiene le risorse. `%d` e simili vengono sostituiti con un numero o un nome.\n","**Attenzione** segnala nomi collegati ad aggiornamento, taratura, configurazione o prove di fabbrica: non mettere quei file sulla scheda. L'assenza dell'avviso **non** garantisce che un file sia innocuo. `aeconfirmtable.txt` fa partire almeno 150 lampi, `default_BG.b18` cancella la memoria dello schermo frontale, `ANI_UPGRADE.TXT` cancella prima di controllare le immagini. `aegetlscbin.txt` e `aegetdefectbin.txt` copiano la taratura verso la scheda; `aesetlscbin.txt` fa il contrario.\n"]
for u,tt in(('i','Scheda o memoria in uso'),('c','Memoria interna'),('a','Risorse')):
    l=sorted((s for s in card if s[0].lower()==u),key=str.lower)
    if l: o+=[f'## {tt} (`{u}:`)\n','| Percorso | Avviso | Funzioni che lo usano |\n|---|---|---|']+[f"| {code(s)} | {'**Attenzione**' if RISK.search(s) else ''} | {', '.join(link(a) for a in card[s][:4])}{' +%d'%(len(card[s])-4) if len(card[s])>4 else ''} |" for s in l]+['']
put('file-su-scheda.md','\n'.join(o)); print('percorsi',len(card))
# config
cf=collections.defaultdict(lambda:(set(),set())); unk=0
for i,n in enumerate(('ConfigGet','ConfigSet')):
    for c,_,r,_ in callsites(n):
        if r[0] is None: unk+=1
        else: cf[r[0]][i].add(c)
CN={0x3c:'Ultimo modo usato',0x5b:'Prova di produzione, prima chiave',0x5c:'Prova di produzione, seconda chiave',0x8a:'Stile del Photo Styler',0x9d:'Software per PC integrato',0x18:'Collegamento USB: 0 Auto, 1 Computer, 2 Printer',0xd1:'Dimostrazione schermo frontale',6:'Numero progressivo usato anche per i file RAW',0x24:'Rosso personalizzato',0x6b:'Livello di saturazione',0x32b:'Modalità prodotto campione',9:'Formato video',0x13:'Lampada AF',0x17:'Durata della revisione: 0, 0,5, 1, 3 s',0x27:'ISO, 0–8',0x2a:'Dimensione della foto',0x2b:'Qualità della foto',0x2c:'Misurazione: multi, spot, centro',0x34:'Flash in Program',0x35:'Flash in Notte',0x58:'Tempo della posa lunga',0x59:'Diaframma della posa lunga',0x69:'Interruttore della saturazione',0x79:'Flash in Smart Auto',0x7c:'Flash in Portrait',0x7d:'Flash in Easy',0x7f:'Flash in Children',0x8d:'Flash in Beauty',0x95:'Flash in Angle',0x83:'Tipo di scatto',0x94:'Tipo di scatto in Children',0x2f9:'Gioco dello zoom',**{k:'Accelerometro' for k in range(0x32c,0x332)},**{k:'Tocco' for k in range(0xc1,0xd1)}}
o=['# Voci di configurazione\n','[Inizio](README.md)\n',f"Le impostazioni salvate sono numerate e passano da `ConfigGet` e `ConfigSet`. Qui c'è chi legge e chi scrive ogni numero: il significato si ricava dai nomi. In {unk} punti il numero è calcolato durante l'esecuzione e quindi non compare. L'elenco è incompleto: mancano alcune scritture indirette e gli accessi tramite `AeHWGetConfig`, e le letture attribuite alle voci 0 e 400 sono errate. Altre voci: [configurazione](../analisi/studio/configurazione.md), [interfaccia](../analisi/studio/interfaccia.md).\n",'| Voce | Esadecimale | Significato noto | Scritta da | Letta da |\n|--:|---|---|---|---|']
for k in sorted(cf): o.append(f"| {k} | `0x{k:x}` | {CN.get(k,'')} | {lst(sorted(cf[k][1]),4) or '—'} | {lst(sorted(cf[k][0]),4) or '—'} |")
put('configurazione.md','\n'.join(o)); print('config',len(cf),unk,[ (k,[G[x]['names'][0] for x in cf[k][1]][:3]) for k in CN])
# thread
th=[]
for n in('OsThreadCreateEx','OsThreadCreateStatic','OsThreadCreateDynamic','OsThreadCreateExSilent'):
    for c,_,r,_ in callsites(n):
        if r[1] in fn: th.append((cstr(r[0]) if r[0] and r[0]>=0x80000180 and cstr(r[0]) else (raw(r[0],8).split(b'\0')[0].decode('latin1') if r[0] and r[0]>=0x80000180 else ''),r[1],c))
th=list(dict.fromkeys(th)); print('thread',len(th))
import json; json.dump(dict(stats=stats,threads=th),open('stats.json','w'))
T='| Nome | Funzione | Creato da |\n|---|---|---|\n'+'\n'.join(f'| {code(n) or "—"} | {link(f)} | {link(c)} |' for n,f,c in sorted(th,key=lambda x:x[0].lower()))
code_b=sum(G[a]['n'] for a in FA)*4
put('architettura.md',f'''# Architettura

[Inizio](README.md)

Processore MIPS a 32 bit little-endian, piattaforma Zoran COACH 10, sistema operativo ThreadX. Nome in codice della macchina: COLUMBUS_IEL.

## Strati

| Strato | Prefissi tipici | Chi l'ha scritto |
|---|---|---|
| Interfaccia e logica della camera | `HCE_`, `UI_`, `ui_osd_`, `Af_`, `Ae`, `Awb`, `IPC_` | Samsung |
| Interfaccia tra i due | `Hce…` (la piattaforma chiama Samsung), `I43_…` (Samsung chiama la piattaforma) | entrambi |
| Servizi | `App…`, `Still…`, `Browse…`, `DirectMovie…` | Zoran |
| Sistema e driver | `Os…`, `Path…`, `Sensor…`, `Vopu…`, `_tx_…`, `_fx_…` | Zoran, Express Logic |
| Componenti esterni | `FT_`, `HB_`, `png_`, `ImmVibe…`, `MC…`, `dio…` | terzi |

L'attribuzione degli strati è una mia lettura di nomi e percorsi.

## Accensione

`_start` → `main` → ThreadX → `tx_application_define` → thread `AppBootPrimary` → `AppBootSectionInit`, che carica le parti successive e avvia schermo e sensore → `HceProc` crea il thread di `HceMain` → `HCE_ChangeHCEMode4Bootup` entra nel primo modo.

## Uno scatto, lato resa

`CaptureOnFileCreate` usa il puntatore a `HceCaptureDramManipulation`, che lavora sui dati in memoria in quest'ordine: fine stabilizzazione ottica, righe verticali, bianco (`AwbDramManipulationCapture`), riduzione del mosso, esposizione (`AeDramManipulationCapture`), infine `IPC_Setting`. È qui che passa anche il RAW. Un look personalizzato nel firmware andrebbe inserito in questi punti.

## Parti del file di aggiornamento

| Posizione nel file | Contenuto | Mappato |
|---|---|---|
| `0x000200` | Caricatore per avvii dall'esterno, avvio a `80010040` | [Quasi tutto](codice-ausiliario.md), per confronto |
| `0x100640` | Secondo avvio a `81000400`, circa 3 KB | [Sì](../analisi/studio/aggiornamento.md) |
| `0x102640` | Codice residente, da `80000180` | Sì |
| `0x1a0240` | Piattaforma, 3A e resa, da `80084b20` | Sì |
| `0x33fc48` | Video, USB, riproduzione, volti e database, da `802244e8` | Sì |
| `0x735ce4` | Logica camera, menu e scatto, da `8061a540`, e dati da `809a1130` | Sì |
| `0xa44840` | Disco delle risorse | [Sì](risorse.md) |
| `0xa4f240` – `0xa54a40` | Quattro programmi audio del coprocessore, a `bfc08000`, contenuti nel disco | [Sì](codice-ausiliario.md) |

## Thread

{len(th)} thread di cui il codice mostra chiaramente la funzione. Altri vengono creati con parametri calcolati e non compaiono. `UartAgent` in questa versione non serve comandi.

{T}
''')
put('usb-ptp.md',f'''# USB e PTP

[Inizio](README.md) · [Area USB](usb/README.md)

Tabella costruita da `PtpHandlersInit`. Sulla macchina, in modalità PTP, sono annunciati gli stessi codici.

| Codice | Operazione | Funzione |
|---|---|---|
'''+'\n'.join(f'| `{c}` | {n} | {link(inv[h])} |' for c,n,h in [
('0x1001','Informazioni sul dispositivo','PtpGetDeviceInfoHandler'),('0x1002','Apri sessione','PtpOpenSessionHandler'),('0x1003','Chiudi sessione','PtpCloseSessionHandler'),('0x1004','Elenco memorie','PtpGetStorageIDsHandler'),('0x1005','Informazioni memoria','PtpGetStorageInfoHandler'),('0x1006','Numero di oggetti','PtpGetNumObjectsHandler'),('0x1007','Elenco oggetti','PtpGetObjectHandlesHandler'),('0x1008','Informazioni oggetto','PtpGetObjectInfoHandler'),('0x1009','Scarica oggetto','PtpGetObjectHandler'),('0x100A','Scarica miniatura','PtpGetThumbHandler'),('0x100B','Elimina oggetto','PtpDeleteObjectHandler'),('0x100C','Annuncia invio file','PtpSendObjectInfoHandler'),('0x100D','Invia file','PtpSendObjectHandler'),('0x100F','Formatta memoria','PtpFormatStoreHandler'),('0x1012','Proteggi oggetto','PtpSetObjectProtectionHandler'),('0x101B','Scarica parte di oggetto','PtpGetObjectHandler'),('0x9005','Come 0x100C, variante "EK"','PtpSendObjectInfoHandler'),('0x9006','Come 0x100D, variante "EK"','PtpSendObjectHandler')])+'''

## Cosa significa

- **`0x9005` e `0x9006` non sono comandi segreti di controllo:** puntano alle stesse funzioni dell'invio di un file. `0x9005` controlla in più che il nome non sia vuoto e che il file non esista già.
- **Lo scatto da computer (`0x100E`) non è nella tabella** e non risulta annunciato dalla macchina.
- `HcePtpVendorDevicePropHandler`, che servirebbe a proprietà personalizzate, è vuota.
- `0x1014`–`0x1016` (proprietà) sono annunciati dalla macchina ma non registrati in questa funzione; la macchina dichiara zero proprietà.
''')
exec(open('extra.py').read())
nf=len(FA); cert=sum(info[a][2]=='certo' for a in FA); ex=sum(G[a]['src']=='fde' for a in FA); nor=sum(callers_(a)=='—' for a in FA); ele=sum(b is not None for b in B.values())
put('README.md',f'''# Wiki del firmware ST500 1008241

Mappa delle **{it(nf)} funzioni** con nome presenti nel firmware globale della Samsung ST500. È ricavata leggendo il codice: le prove sulla macchina sono negli [studi](../analisi/studio/prove-usb.md) e in [firmware-custom](../firmware-custom/README.md).

## Da dove partire

- [Architettura](architettura.md): strati, accensione, percorso di uno scatto, thread
- [File sulla scheda](file-su-scheda.md): i file che il firmware cerca, compreso quello del RAW
- [USB e PTP](usb-ptp.md): i comandi accettati dal computer
- [Controllo remoto USB](controllo-remoto-usb.md): il protocollo nascosto, provato anche per scatto e scrittura in RAM
- [Stili e colore](stili-colore.md): curve, matrici e valori del Photo Styler
- [Modi della macchina](modi.md): modi e combinazioni di tasti da evitare
- [Aggiornamento](aggiornamento.md): come viene scritto il firmware
- [Comandi monitor](comandi-monitor.md): la riga di comando interna
- [Parametri](parametri.md) e [messaggi interni](messaggi.md)
- [Risorse](risorse.md) e [codice ausiliario](codice-ausiliario.md)
- [Voci di configurazione](configurazione.md): chi legge e scrive ogni impostazione
- [Indice alfabetico](indice/README.md): per trovare una funzione dal nome
- [funzioni.csv](funzioni.csv): tutto in tabella, con gli elenchi completi delle chiamate

Per personalizzare la resa: [Resa immagine](resa/README.md), [Bianco e colore](bianco/README.md), [Esposizione](esposizione/README.md). Le conclusioni pratiche sono nelle [note](../firmware-note.md).

## Studi approfonditi

- [Prove via USB sulla macchina](../analisi/studio/prove-usb.md): cosa funziona davvero
- [Colore, bianco e RAW](../analisi/studio/colore.md)
- [Esposizione e flash](../analisi/studio/esposizione.md)
- [Ottica e hardware](../analisi/studio/ottica-hardware.md)
- [Interfaccia e menu](../analisi/studio/interfaccia.md)
- [Messaggi e parametri](../analisi/studio/messaggi-parametri.md)
- [USB, tutti i comandi](../analisi/studio/usb.md)
- [Avvio, aggiornamento e recupero](../analisi/studio/aggiornamento.md)
- [Taratura e configurazione](../analisi/studio/configurazione.md)

## Aree

| Area | Funzioni | Codice |
|---|--:|--:|
'''+'\n'.join(f'| [{t}]({d}/README.md) | {it(stats[k][0])} | {it(stats[k][1]//1024)} KB |' for k,d,t,_ in AREE)+f'''
| **Totale** | **{it(nf)}** | **{it(code_b//1024)} KB** |

## Come leggere le tabelle

- **Cosa si vede nel codice** contiene solo fatti: dati usati, testi citati, e il comportamento delle funzioni più semplici ({it(ele)}), ricavato dalle istruzioni. Le poche funzioni studiate a mano hanno una descrizione vera. Per le altre il nome è l'indizio principale, ma un nome può ingannare.
- **Chiama** e **Chiamata da** mostrano i primi cinque nomi; `+N` indica quanti ne mancano. Gli elenchi completi sono nel CSV. "Via puntatore" vuol dire che l'indirizzo viene preso, non necessariamente eseguito.
- **File certo**: il file sorgente è citato nel codice ({it(cert)} funzioni). **Dedotto**: area assegnata da posizione e nome ({it(nf-cert)} funzioni), quindi qualche assegnazione può essere sbagliata.

## Limiti

- **Funzioni senza riferimenti noti:** {it(nor)} hanno "—" in *Chiamata da*. Possono essere inutilizzate, oppure chiamate in un modo che l'analisi non vede.
- **Dimensioni:** {it(ex)} sono esatte, prese dalle tabelle del compilatore; {it(nf-ex)} sono stimate.
- **Codice fuori dal totale:** caricatore ({EXTRA['lr']} funzioni riconosciute su {EXTRA['lo']}) e coprocessore audio ({EXTRA['cop']}) sono in [Codice ausiliario](codice-ausiliario.md).
- **Contenuto delle funzioni:** tutte hanno nome, posizione e collegamenti, ma solo una piccola parte è stata letta e capita a fondo. Il [codice ricostruito](../analisi/README.md) non è incluso nella copia pubblica.
- Le funzioni inserite dal compilatore dentro altre non compaiono come voci separate.
- Gli indirizzi valgono **solo per la versione 1008241 globale**.
''')
