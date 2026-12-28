# Studio: avvio, aggiornamento, memoria interna, recupero

Firmware ST500 globale 1008241, file di 16.121.920 byte. **Diario cronologico: le prime sezioni sono superate dalle ultime.**

**Stato al 29 dicembre 2026**, su una sola macchina:

- tasto di emergenza nel blocco 0 installato e provato da spenta; con quello la macchina è stata recuperata dopo il blocco della 0.1;
- installate una dopo l'altra 0.3–0.8. La 0.8 è diventata la **1.0**, stessi byte. **0.1 e 0.2 non vanno installate**;
- senza la modifica al blocco 0, il recupero da un firmware guasto resta **non dimostrato**.

I numeri di versione di Manuale e controllo USB sono cambiati durante il lavoro: vale la tabella di [firmware-custom](../../firmware-custom/README.md). Le sezioni iniziali vengono dalla sola lettura del codice.

- **Visto**: si legge nel codice o nel file.
- **Dedotto**: conclusione ragionevole, non scritta nel codice.
- **Non so**: resta aperto.

## In breve (prima delle prove)

1. **Recupero: possibile, non dimostrato.** Il processore ha una memoria di avvio propria (ROM) e il file contiene un programma di scrittura completo, avviabile da scheda, USB o seriale. Ma non so se la ROM lo usi da sola quando la memoria interna è rovinata, né come forzarla. C'è un modo per scoprirlo leggendo la ROM via USB (vedi in fondo).
2. **Nessuna firma e nessuna somma di controllo** sul firmware. Confermato leggendo tutto il percorso.
3. La macchina **cancella prima e controlla i dati dopo**. Un file troncato o una scheda guasta la lasciano senza firmware.
4. L'aggiornamento "up" **cancella le foto interne**. La taratura non viene toccata.
5. Consiglio: **niente firmware modificati finché il recupero non è verificato.** I look si possono provare in RAM, senza rischio di questo tipo.

## 1. Il file di aggiornamento

| Posizione | Contenuto |
|---|---|
| `0x0` | Intestazione per la ROM: posizione del programma `0x200`, dimensione `0xFFE00`, 128 MB di RAM, sequenza di accensione di orologi e RAM |
| `0x200` | **Caricatore**: ELF a `80010000`, ingresso `80010040`. Ha una tabella di 1441 simboli |
| `0x100000` | 64 byte di parametri di scrittura |
| `0x100040` | Intestazione della memoria interna: diventa il settore 0 |
| `0x100440` | Tabella delle partizioni, con `55AA` alla fine |
| `0x100640` | **Secondo avvio**: ELF MIPS16 a `81000400` (§5) |
| `0x102640` | ELF residente, 7 segmenti, `0x85200` byte |
| `0x1A0240`, `0x33FC48`, `0x735CE4` | Altri tre ELF, caricati a pezzi da `AppAfbLoader` / `AfbLoadElf` |
| `0xA44640` | Tabella delle partizioni del disco risorse |
| `0xA44840` | Disco risorse FAT, `a:`. Contiene anche quattro piccoli ELF audio (`0xA4F240`–`0xA54A40`) |

### Parametri a `0x100000`

| Spost. | Valore | Significato |
|---|---|---|
| +0 | `0xE60000` | Byte da scrivere: 115 blocchi |
| +4 | `0x20000` | Dimensione del pezzo, uguale a un blocco |
| +8 | 3 | Tipo di memoria: NAND → **`BurnNand`** |
| +0xC | 1 | Alla fine spegne |
| +0x10, +0x14, +0x18 | 10, 4, 1 | LED da far lampeggiare e polarità |
| +0x1C | 0 | Nessuna cancellazione totale |
| +0x24 | 0 | **Partizione delle foto non protetta** |
| +0x28 | 0 | Nessuna prova dei blocchi difettosi |
| +0x2C | 0 | Nessuna copia dell'area utente |
| +0x30 | 1000 | Blocchi virtuali per zona |

### Intestazione a `0x100040`

| Spost. | Valore | Significato |
|---|---|---|
| +0, +8 | `0x600`, `0x1400` | Posizione e dimensione del secondo avvio |
| +0xC, +0x10 | `0x85200`, `0x2600` | Dimensione e posizione dell'ELF residente |
| +0x204 | `0x6D26` | Settori da scrivere in A. Per B, C e area utente è 0 |
| +0x214–0x220 | `0x80A7`, `0x8000`, `0x11170`, `0x1800` | Dimensioni di A, B, C e area utente, in settori |
| +0x224 | `0x439` | Settori di codice |
| +0x234 | 1 | 1 = "UPGRADE", 0 = "FULLBURN" |
| +0x310, +0x314 | — | Posizione dell'area utente, copiata dalla vecchia intestazione |
| +0x318 | 128 byte | Identificativo unico, copiato dalla vecchia |
| +0x398 | 1 | Avvio a sezioni attivo |
| +0x3A0 | `0x4523` | Inizio del disco risorse dentro A |

### Confronto con la TL220 USA (1008244)

Il primo MB, caricatore compreso, è **identico byte per byte**. Uguali anche le dimensioni delle partizioni. Dedotto: è un componente comune, non specifico della ST500.

## 2. La memoria interna

NAND da 128 MB, blocchi da 128 KB, 1000 blocchi usabili (`BurnGetSectionsMap` `802e5e14`). Le dimensioni di I sono dedotte per differenza e coincidono con i circa 55 MB del [manuale](https://www.manualsdir.com/manuals/140758/samsung-st500.html?page=11).

| Sezione | Dimensione | Contenuto | Aggiornamento "up" |
|---|--:|---|---|
| Codice | 0,6 MB | Intestazione, secondo avvio, ELF residente | **Riscritto** |
| A | 16 MB | Resto del codice e disco `a:` | **Riscritta** |
| I | ~55 MB | Foto interne | **Cancellata** |
| B | 16 MB | `b:`: immagini, suoni, immagine d'avvio dell'utente | Conservata |
| C | 34 MB | `c:`: taratura, `cd.iso`, `FSP.BIN` | Conservata |
| Area utente | 3 MB | Configurazione e taratura, vedi [configurazione.md](configurazione.md) | Conservata |

- Le impostazioni normali vengono comunque **azzerate prima** (`ConfigReset`), taratura esclusa.
- Le varianti `full` e `smt` copiano prima i cinque file di taratura sulla scheda (`smt` solo dal percorso `FirmwareUpgrade`), poi segnano la taratura come mancante. Dedotto: riscrivono anche C con modelli vuoti. **Non usarle.**

## 3. Il percorso dell'aggiornamento

1. `MountMedia` `80740a68` legge `FWUP.TXT`. Prima riga: `upgrade dsp`, `ois`, `tsp` o `fpga`. Seconda riga `keep`: **non cancellare `FWUP.TXT` dopo l'uso**. Non riguarda le impostazioni.
2. `FirmwareUpgradeStandard` prende il primo `.elf` della cartella principale e ne divide il nome.
3. Mezzo scatto conferma, Power annulla.
4. Azzera e salva le impostazioni.
5. `I43_UpgradeFlashFromCard` `801891e8` → `BurnUfcMain` `802e5d0c` → `DownloadCard` `802e2658` → `Burn` `802e72fc` → `BurnNand` `802eb8d4`. Se fallisce, riprova una volta.

**Attenzione:** `DownloadCard` cerca per conto suo il primo `.ELF`. Il file controllato al punto 2 e quello scritto sono lo stesso solo se sulla scheda ce n'è uno solo.

### Tutti i controlli trovati

| Controllo | Se fallisce | Quando |
|---|---|---|
| Batteria ≥ metà (voce 0x300) | Messaggio e spegnimento | Prima |
| Modello `columbus_iel`, estensione `elf` | Messaggio, firmware non scritto | Prima |
| Variante | Un nome sconosciuto vale come `full`: copia la taratura sulla scheda e la segna come mancante, **ancora prima del controllo del modello** | Prima |
| `DEFECTIVEPIXEL0.BIN` sulla scheda | Invece di aggiornare ripristina la taratura | Prima |
| File aperto, 64 byte letti | Errore, nessuna scrittura | Prima |
| Pezzo multiplo del blocco | Errore 2 | Prima |
| Dimensioni di B, C e area utente uguali alle vecchie | Errore 3 | Prima |
| Spazio totale sufficiente | Errore 4 | Prima |
| — | **Cancellazione di tutti i blocchi non protetti** | — |
| Ogni pezzo letto due volte dalla scheda e confrontato (`Read` `802e2b18`) | Un nuovo tentativo, poi errore | **Dopo** |
| Rilettura di ogni blocco scritto | Blocco segnato come difettoso, si passa al seguente | **Dopo** |
| Fine della memoria | Errore | **Dopo** |

Cosa **non** viene controllato (**visto**):

- la firma ELF del file: vengono letti 64 byte a `0x100000`, senza verificarli;
- la dimensione totale. `Read` confronta le due letture tra loro, non con la quantità richiesta: **l'ultimo pezzo incompleto di un file troncato passa come buono**. L'errore arriva solo al pezzo seguente;
- qualunque somma di controllo o firma. Le funzioni `crc`, `md5` e simili presenti servono a PNG, album, audio e FPGA. Non le usano nemmeno il secondo avvio e `AfbLoadElf`. L'unica difesa è la correzione d'errore della NAND.

### Cosa succede se va male

L'intestazione di avvio viene scritta **per ultima**. Dopo un errore la macchina è ancora accesa e gira dalla RAM: **non spegnere e non togliere la batteria**. Dal codice c'è un solo nuovo tentativo automatico, poi resta il messaggio in attesa di Power. Se manca corrente in quel momento, la memoria non ha un'intestazione valida.

## 4. Recupero: cosa fa la macchina se il firmware non parte

### Cosa si vede

1. **C'è una ROM nel processore** a `BFC00000`. Il caricatore ci salta con `mips_jump_rom_c10` (`BFC003D4`) e `mips_jump_rom_c11` (`BFC003E0`). Il secondo avvio usa due sue funzioni per leggere la NAND.
2. **La sorgente di avvio è scelta dall'hardware**: bit 6–10 del registro `B0802020`. I codici sono in `HceGetResourceLocation` `80000c68`:

| Codice | Sorgente |
|---|---|
| `0` | Seriale (UART) |
| `1`, `4` | Scheda SD, MMC |
| `5`, `6`, `0x1D`, `0x1E` | Altri tipi di scheda |
| `0x10`–`0x17` | NAND, vari tipi |
| `0x18`, `0x19`, `0x1A` | OneNAND, NOR |
| `0x1C` | **USB** |

   Il caricatore (`BurnMain` `80015440`) ne accetta meno: `1`, `5`, `6`, `0x1D`, `0x1E` = scheda; `0` = seriale; `0x1C` = USB. Tutti gli altri, compresi `4` e `0x18`, danno "Illegal download source" e si ferma. **Con sorgente scheda scrive subito, senza conferma**: non è una prova innocua.

3. **Il caricatore a `0x200` è un programma di recupero autonomo.** `BurnMain` guarda da dove è partito e prende il firmware da lì:
   - `DownloadCard`: primo `.ELF` nella cartella principale;
   - `DownloadUart`: 115200 baud, avvio con il comando `0xF0`;
   - `DownloadUsb`: dispositivo Zoran `0595:6161`, canali `01` e `81` (gli stessi della ROM), stesso comando `0xF0`, poi i 64 byte di parametri.
4. Il primo MB ha già l'intestazione che la ROM si aspetta. **L'aggiornamento da menu non usa il caricatore** (parte da `0x100000`): serve quindi solo ad avvii dall'esterno.
5. **Il firmware sano può riavviare la ROM da un'altra sorgente**: `AppSetMode` `801b04f4` → `Reboot` `8002d794`.

| Modo | Riavvio da |
|---|---|
| `0x14` | NAND |
| `0x18` (modo, non sorgente: la sorgente scritta è `1`) | Scheda SD |
| `0x1B` | **USB** |
| altri `0x1x` | Seriale |

   Ci si arriva dal comando `mode` del monitor e da `OnSetMode` nel controllo remoto. In uso normale nessuno lo chiama.

6. Il firmware avviato dalla scheda si rifiuta di funzionare: "Booting Zcam from external media is forbidden". Riguarda il firmware, non il caricatore.

### Cosa ne deduco

| Danno | Cosa succede, probabilmente |
|---|---|
| Risorse o stili sbagliati, codice sano | Si riaccende: basta un nuovo aggiornamento da scheda |
| Codice A rovinato, residente sano | Blocco all'avvio. **Il residente non ha un modo di emergenza**: l'aggiornamento da scheda richiede quasi tutto il firmware |
| ELF residente illeggibile | Il secondo avvio entra in un **ciclo infinito** a `81000ABE`. Nessun ripiego (**visto**) |
| Intestazione valida, codice sbagliato | Come sopra: la ROM ha già passato il comando |
| Intestazione assente o cancellata | Decide la ROM. Molti processori ripiegano su USB o scheda, ma **di questo non ho prove** |

Il caso peggiore è quindi l'intestazione valida con codice sbagliato: proprio quello di un firmware modificato male.

### Cosa manca per dirlo con certezza

- Se la ROM ripiega da sola, e su cosa. La ROM non è nel file.
- Dove sono sulla scheda elettronica i piedini di scelta e la seriale. Servirebbe aprire la macchina.
- Il programma per computer. Il protocollo USB però si legge dal caricatore. Esiste un driver Windows chiamato "Zoran Coach Digital Camera ROM" ([DriverPack](https://driverpack.io/en/devices/webcamera/zoran/coach-digital-camera-rom?os=windows-10-x64)): indizio, non prova; non ho potuto leggere la pagina.
- Una [guida di servizio Samsung ST500](https://www.scribd.com/document/223445939/Firmware-Update-for-camera-samsung-ST-500) sembra trattare l'aggiornamento completo. Non l'ho potuta leggere: richiede l'accesso.

Il manuale ufficiale dice che un aggiornamento interrotto richiede la sostituzione della scheda madre.

## 5. Il blocco MIPS16 a `81000400`

È il **secondo avvio**, non un aiuto per stampare errori: senza, la macchina non parte. Dodici funzioni, tutte lette:

| Indirizzo | Compito |
|---|---|
| `81000400` | Ingresso: prepara lo stack e chiama la principale |
| `81000428` | Copia di memoria |
| `81000474` | **Principale**: legge l'intestazione lasciata dalla ROM a `90009200`, prepara il controllore della NAND, carica l'ELF residente e ci salta |
| `81000604` | Caricatore ELF: copia i segmenti e restituisce l'ingresso. Nessuna verifica |
| `81000798` | Il blocco è difettoso? Guarda le prime due pagine tramite la ROM (`BFC02014`) |
| `8100086C` | Lettura della NAND: salta i blocchi difettosi e corregge gli errori (`BFC02E68`). Se non può correggere si ferma a `81000ABE` |
| `81000B14` | Prepara la seriale |
| `81000BA0` | Scrive un testo sulla seriale |
| `81000C00` | Trasforma un numero in cifre esadecimali |
| `81000C78` | Scrive un valore; stampa disattivata |
| `81000D14` | Legge una parola e la stampa |
| `81000E10` | Copia una parola e stampa origine, destinazione e valore |

Le ultime quattro sono strumenti di diagnosi. Non ho trovato chiamate a `81000D14` e `81000E10`. A `81000F60` c'è il microprogramma del controllore della NAND.

## 6. Cosa significa per i look personalizzati

- **Prima scelta: RAM via USB** ([usb.md](usb.md)). Dedotto: togliendo la batteria sparisce tutto.
- **Firmware modificato**: tecnicamente verrebbe accettato, perché niente lo verifica. Un errore però può essere irreversibile.
- Se un giorno il recupero fosse dimostrato, la modifica meno rischiosa cambia **solo dati** in posizioni note, senza spostare nulla né cambiare la lunghezza del file. Le tabelle dei look però vivono negli ELF caricati all'avvio: non è una modifica a rischio zero.
- Prima di qualunque scrittura: [copia della taratura](configurazione.md#1-salvare-la-taratura).

## Correzioni alla wiki

| Pagina | Dice | Corretto |
|---|---|---|
| `aggiornamento.md` | `keep` conserva le impostazioni | Conserva solo il file `FWUP.TXT` |
| `aggiornamento.md` | La scrittura passa da `BurnLbaNand` | Il tipo nel file è 3: `BurnNand`. `BurnLbaNand` è il tipo 8 |
| `aggiornamento.md` | Firma o somma "non trovata nelle funzioni lette" | Assente: percorso letto per intero |
| `aggiornamento.md` | — | Aggiungere: cancella le foto interne; cancella prima di leggere i dati |
| `codice-ausiliario.md` | Il caricatore non ha nomi propri | Ha 1441 simboli |
| `codice-ausiliario.md` | `81000400` stampa errori | È il secondo avvio |
| Dove si parla del caricatore | Serve all'aggiornamento | Non quello da menu: è per avvii dall'esterno |

## Domande aperte

1. La ROM ripiega su USB, scheda o seriale quando la NAND non è valida? **È la domanda decisiva**, ancora senza risposta: nel codice disponibile non c'è traccia di un ripiego.
2. In quale forma la ROM vuole il file sulla scheda: nome, settore o file system?
3. Dopo `0x1B`, la ROM si presenta sull'USB con un suo identificativo, e quale protocollo usa?
4. `full` e `smt` riscrivono davvero C? I loro file non ci sono.

## Prove da proporre

1. **Riavvio in USB dalla ROM.** Secondo il codice non scrive nella memoria. Richiede che il controllo remoto funzioni già.
   - Dopo aver salvato la taratura, inviare `OnSetMode` con `0x1B`.
   - Guardare solo se il computer vede un **nuovo dispositivo USB**, e annotarne l'identificativo. Non inviare altro.
   - Uscire togliendo la batteria.
   - Se appare, il recupero via USB diventa concreto. Se non appare, non dimostra il contrario.
   - **Rischio basso, non nullo**: è un percorso mai usato in vita normale. Il client attuale non contiene questo comando, ed è giusto così: va deciso insieme.
2. **Lettura del registro di avvio.** Con i comandi `fe` + `ff` leggere la copia in RAM a `90009400`. Dice quale sorgente usa la macchina.
3. **Lettura della ROM**, da `BFC00000`, una parola alla volta con `fe` + `ff`. **Risponderebbe alle domande 1–3, senza scrivere nulla: per questo la farei prima della prova 1.**
   - `OnGetLongRead` `808030d8` legge qualunque indirizzo, senza controlli (**visto**).
   - Non so se la ROM resti leggibile a macchina avviata. Se non lo è, la macchina può bloccarsi: si toglie la batteria. Dedotto: nessun danno permanente.
   - Provare prima una sola parola. Dimensione sconosciuta; il secondo avvio tratta come riservati i 32 KB da `BFC00000` a `BFC07FFF`.

Il client attuale limita gli indirizzi alla RAM: per le prove 2 e 3 va ampliato, sempre in sola lettura.

## Prova sulla macchina: lettura della ROM (28 dicembre 2026)

Script: [leggi_rom.py](prove-usb/leggi_rom.py), sola lettura.

| Passo | Risultato |
|---|---|
| Mappa della configurazione, 1000 byte | Salvata; byte di validità `51 AE` corretti |
| Copia del registro di avvio `90009400` | `0x00000431`: codice sorgente `0x10`, NAND |
| Prima parola della ROM, `BFC00000` | **Errore USB**; la macchina è sparita dal bus. Zero byte letti |

Dedotto: a macchina avviata la ROM non è leggibile così. `Reboot` `8002d794` chiama `RomSetControl(0,0)` (registri `B0802008` e `B0802018`) prima di tornarci: forse la riattiva.

### Seconda prova, dalla RAM (28 dicembre 2026)

Script: [copia_rom.py](prove-usb/copia_rom.py), prima versione. Un programmino in RAM spegneva le interruzioni e metteva a 0 `B0802008` e `B0802018` prima di leggere.

- Lettura di prova dalla RAM: riuscita. Registri trovati: `B0802008` = 1, `B0802018` = 0.
- Prima parola della ROM: **la macchina è sparita di nuovo dal bus**. Quei due registri non bastano.

### Terza prova: errori recuperati, ROM comunque chiusa

La versione attuale di `copia_rom.py` installa un gestore provvisorio a `80000180` che recupera gli errori del processore. **Provato sulla macchina: funziona.** I blocchi di prima erano errori di bus non gestiti.

- Processore: MIPS 4KE (`PRId` 00019064), cache istruzioni 8 KB a 2 vie. Chip `C10B1` (`B0802024`).
- `BFC00000`: errore di bus sui dati. Falliscono così tutti gli indirizzi provati sotto `BFC02014`; `BFC04000` invece risponde.
- Anche il caricamento nella cache istruzioni fallisce. Lo stesso metodo sulla RAM dà 11 parole giuste su 11.
- 64 letture con combinazioni diverse di clock del coprocessore, `B0802018`, `B080203C`, `B0802000` (32 dal lato dati, 32 dal lato istruzioni): nessuna riuscita.
- `B0800130` si può solo scrivere. L'"unità 2" è il controllore della flash (FCU).

Conclusione: a firmware acceso non ho trovato modo di leggere la ROM. Il perché resta sconosciuto.

## Prova sulla macchina: invio di un programma alla ROM (28 dicembre 2026)

Script: [carica_emergenza.py](prove-usb/carica_emergenza.py).

- **Visto**: il dispositivo `0595:6161` si descrive come "Rom USB version 1.0.0".
- **Visto**: dopo `SET_CONFIGURATION` la ROM accetta sul canale `01` il primo MB del file ufficiale, senza altri comandi. 1.048.576 byte in 1,1 s, cioè `0x200` + `0xFFE00` dell'intestazione. Poi sparisce dal bus.
- **Visto**: il caricatore Samsung non è comparso sull'USB, né nei 5 secondi dopo l'invio né nei controlli successivi.
- **Non dimostrato**: che la ROM abbia eseguito il programma, e che entri in questa modalità da sola con il firmware rovinato.
- Dal codice: avviato da USB, il caricatore originale aspetta il comando `F0` prima di scrivere. Lo script non lo invia.

Seconda prova, `ritorno` senza scollegamento: **esito ambiguo**. Con 22 istruzioni diverse il dispositivo non è sparito (stesso indirizzo e stessa sessione), poi non accettava più dati. Può voler dire che il codice è stato eseguito ed è tornato alla ROM senza staccare l'USB, oppure che la ROM ha scartato il file modificato. Un reset USB fa tornare le risposte di controllo, ma i canali dati restano bloccati: serve togliere la batteria.

Prove successive, tutte in RAM:

- `ritorno` con scollegamento USB comandato: la macchina sparisce e torna in emergenza da sola. L'assenza dura 1,16–1,42 s **qualunque attesa** imposti. `avvia` (sorgente NAND) si comporta uguale. I tempi quindi non dimostrano l'esecuzione.
- [spedisci_rom.py](prove-usb/spedisci_rom.py) (il codice spedisce la ROM sul canale `81`): nessun dato. La ROM rispondeva ancora alle richieste standard, quindi il programma non era in esecuzione.
- `d.reset()` sull'USB blocca i canali dati della ROM: non usarlo.

Confronti a parità di invio (1 MB accettato ogni volta, ROM appena entrata dal firmware, salvo dove indicato):

| Contenuto | Cosa si vede |
|---|---|
| Originale Samsung | Sparisce dal bus, non torna |
| `7F 45 4C 46` sostituito con `XXXX` | Sparisce dal bus, non torna |
| Ingresso sostituito, con accesso a `B0100140` subito | Sparisce e torna dopo 1,2–1,4 s, pronta a ricevere; ripetuto più volte di fila |
| Ingresso sostituito, attesa e salto a `BFC003D4` (modo USB) | Resta sul bus, poi canali dati bloccati |
| Ingresso sostituito, attesa e poi accesso a `B0100140` | Resta sul bus, non risponde più |
| Ingresso sostituito, copia della ROM, diagnosi e salto con sorgente NAND | Resta sul bus, il firmware normale **non** riparte |

- **Visto**: l'effetto dipende dalle istruzioni messe all'ingresso `80010040`.
- `XXXX` si comporta come l'originale: **non** prova che la ROM scarti i file, prova al più che non controlla la firma ELF. Spiegazione nella sezione seguente.
- **Dedotto**: la ROM legge l'ELF ed esegue quel codice. Non dimostrato: nessun programma ha ancora prodotto un effetto scelto e misurato.
- **Non spiegato dalle prove** (ipotesi nella sezione seguente): perché il caricatore originale non compare sull'USB, e perché il salto con sorgente NAND non riavvia il firmware.
- **Conclusione**: recupero non dimostrato. Nessuna installazione permanente.

## Perché i programmi inviati non danno un effetto chiaro: analisi del codice (28 dicembre 2026)

Solo lettura del codice ed emulatore. Nessun uso della macchina.

### Cosa fa il caricatore, in ordine

| Passo | Cosa fa | Cosa dà per pronto |
|---|---|---|
| Caricamento ELF | 7 segmenti, tre dei quali nella memoria interna (`90009404`, `BFC08000`, `BFC09200`) | La ROM li copia e azzera il BSS: il caricatore non lo fa |
| `_start` `80010040` | Imposta solo `gp` e `sp` | RAM, cache, Status e Cause già a posto |
| `CguInit` | Clock a 270/162 MHz secondo i piedini; poi `B000800C = 0x04000103`, che **spegne il clock dell'USB** | Piedini coerenti, altrimenti si ferma per sempre |
| ThreadX | Accende le interruzioni; il timer usa Count/Compare | Errori diretti a `80000180` (BEV = 0) e **Count in funzione** (DC = 0) |
| `BurnMain` | Riaccende l'USB, stampa "Burn main", inizializza la flash, legge la sorgente | La stampa attende senza limite l'interruzione della seriale |
| `DownloadUsb` | Forza USB full speed, scollega, attende 20 ms, `UsbDcInit` | `UsbDcInit` attende **senza limite** la fine del reset USB |

- **Visto**: il caricatore non spegne mai BEV e non azzera Cause prima della prima interruzione. Nemmeno il firmware residente tocca BEV: il codice c'è (`80000740`), ma lo salta perché `[80084350]` vale 0. Dato che da NAND parte, lì la ROM passa BEV = 0 (**dedotto**); da USB non lo sappiamo.
- **Visto nell'emulatore**: con BEV = 0, Count attivo e registri che rispondono, il caricatore originale arriva fino ad attendere il computer. Con BEV = 1 si perde alla prima interruzione, prima dell'USB.
- Quindi il codice Samsung non ha un errore evidente: la causa va cercata nello stato lasciato dalla ROM o nell'hardware (**dedotto**).
- **Attenzione**: caricatore e ROM hanno lo stesso identificativo **e gli stessi canali**. Li distingue la versione USB: `0x110` la ROM, `0x200` il caricatore.

### Il modello più semplice

La ROM esegue davvero ciò che riceve, senza controllare la firma ELF. Prima di passare il comando smette di servire l'USB ma resta collegata. Due ipotesi: **(1)** toccare subito i registri USB fa ripartire la ROM; **(2)** il contatore Count è fermo. **La prova unica ha poi smentito la (2)**: le righe che la usano sono di nuovo senza spiegazione.

| Prova | Spiegazione |
|---|---|
| Originale | `CguInit` spegne l'USB: sparisce. Poi con Count fermo il timer non scatta e il caricatore dorme per sempre |
| `XXXX` | Identico: la firma non viene controllata |
| Accesso USB subito | Errore, la ROM riparte in 1,2–1,4 s. L'attesa scelta non conta perché **non viene mai raggiunta** |
| `spedisci_rom` | Tocca subito l'USB: la ROM riparte, e per questo dopo rispondeva ancora |
| Attesa su Count, poi salto o accesso USB | L'attesa non finisce mai: resta sul bus, muta |
| Copia e salto con sorgente NAND | Non usa Count: il codice si ferma altrove. **Riga spiegata solo in parte** |

È un modello **dedotto**. Alternative e cosa le distingue:

| Alternativa | Come si riconosce |
|---|---|
| BEV = 1 al passaggio | Si legge nel codice della prova proposta |
| La ROM non esegue i file modificati | Il ritardo scelto non compare |
| Interruzioni o USB lasciati sporchi dalla ROM | La prova li ripulisce: se il caricatore compare, erano plausibili |
| Sorgente diversa da `0x1C` | Bit `80` del codice della prova |
| Seriale bloccata su "Burn main" | La prova toglie le stampe |
| Cache non coerenti dopo il caricamento | Resta possibile se la prova non dà alcun effetto |

### Ripiego della ROM

- `Reboot` scrive la sorgente voluta in `90009400` e salta a `BFC003D4`. `DoReboot` sceglie la sorgente dal tipo di memoria. Nessuno dei due contiene un ripiego (**visto**).
- Il secondo avvio usa la ROM solo per leggere la NAND (`BFC02014`, `BFC02E68`); se non riesce si ferma in un ciclo infinito (**visto**).
- La sorgente iniziale viene dai piedini `B0802020`. Con un'intestazione valida e codice guasto la ROM ha già fatto il suo lavoro: **dal codice non c'è ritorno automatico all'emergenza**.
- Non è mai stato verificato se `Reboot` da NAND funziona dal firmware sano.

### Scheda SD

Non è più promettente. Per usarla con il firmware guasto servirebbe comunque un ripiego della ROM o i piedini. In più `DownloadCard` prende il primo `.ELF` e **scrive senza chiedere**: non si può provare senza rischio. Come la ROM legga la scheda resta sconosciuto.

### Fonti pubbliche

- Nessun documento trovato sulla ROM USB `0595:6161`.
- [coolpix-p600-re](https://github.com/aiaadikari-glitch/coolpix-p600-re): Nikon con chip Zoran COACH e **lo stesso caricatore** (`DownloadCard`, `DownloadUart`, `DownloadUsb`). Un firmware modificato l'ha bloccata: [resoconto](https://github.com/aiaadikari-glitch/coolpix-p600-re/blob/main/docs/POSTMORTEM_stage3e_brick.md). Secondo l'autore si entra nel recupero [solo con i piedini](https://github.com/aiaadikari-glitch/coolpix-p600-re/blob/main/docs/brick_recovery.md), aprendola; l'invio in assistenza era previsto, l'esito non è riportato. Non verificato da noi; il chip può essere di generazione diversa.

### La prova unica (eseguita, risultato sotto)

[prova_unica.py](prove-usb/prova_unica.py). Senza `--invia` costruisce solo il file e non usa l'USB. Con `--invia` va usata **solo se l'utente lo chiede**, con la macchina già in emergenza e appena entrata dal firmware.

Invia il caricatore Samsung con queste modifiche:

- **non può scrivere**: scrittori `Burn*`, lettura da scheda e seriale e avvio del controllore flash (`FcuInit`) sono sostituiti da un ritorno immediato. `F0` non viene mai inviato;
- legge lo stato lasciato dalla ROM, poi attende contando istruzioni, non Count;
- rimette in ordine BEV, Count, BSS e USB, poi avvia il caricatore;
- il caricatore si presenta come `0595:57xx`, dove `xx` descrive lo stato trovato.

| Cosa si vede | Cosa significa |
|---|---|
| Compare `0595:57xx` | **Codice eseguito e caricatore USB funzionante**, con la diagnosi in `xx` |
| Sparisce dopo circa 1–1,7 s, 3–5 s, 9–15 s o 27–45 s, e non torna | Codice eseguito. Il ritardo dice: tutto regolare, BEV = 1, Count fermo, entrambi. Il blocco è dopo, nel clock o nell'USB |
| Sparisce subito | A sparire non è il caricatore: il modello è sbagliato |
| Sparisce e torna `0595:6161`, USB `0x110` | Errore che fa ripartire la ROM; il momento dice se prima o dopo l'attesa |
| Resta sul bus per 90 s | Codice non eseguito, oppure fermo prima di `CguInit` |

I tempi sono calcolati (2 cicli per giro, cache attiva), non misurati. Con la cache spenta si allungano e le fasce possono confondersi; se compare `57xx` vale il codice.

**Verificato nell'emulatore**, partendo dal file costruito e con BSS sporco, BEV 0 e 1, ERL, DC, clock USB spento e sorgente sbagliata: arriva sempre in fondo, risponde a reset, descrittori, indirizzo e configurazione di un computer finto. Nessuna funzione di scrittura raggiunta. I quattro ritardi sono giusti per numero di giri. L'emulatore usa registri finti: **non dimostra** che clock, USB e ROM veri si comportino così. Serve `local-research/strumenti-analisi/emu_prova_unica.py`.

### Risultato sulla macchina (28 dicembre 2026, una sola esecuzione)

| Tempo dalla fine dell'invio | Evento |
|---|---|
| 1,08 s | Sparisce dal bus |
| Fino a 90 s | Non torna |

- Ritardo calcolato: 0,99 s a 270 MHz, più i circa 0,05 s con cui spariva `XXXX` senza attesa. Misurato: 1,08 s.
- **Prima prova di un effetto scelto e misurato: la ROM esegue il codice inviato.** È una sola misura; ripeterla con un ritardo diverso la renderebbe definitiva.
- Fascia più breve: BEV = 0 e Count in funzione (**dedotto dal ritardo**, non letto). Cadono "BEV = 1" e "Count fermo".
- Il caricatore si blocca **anche** partendo in ordine, senza stampe seriali e senza flash. Seriale e `FcuInit` quindi non bastano a spiegare il blocco.
- Resta da capire dove si ferma, tra `CguInit` e la risposta al computer. Candidati: clock e piedini, `PowerInit`/`RtcInit`, attesa senza limite in `UsbDcInit`, collegamento USB elettrico.

### Prova: leggere la ROM dall'emergenza (eseguita, non riuscita)

[leggi_rom_emergenza.py](prove-usb/leggi_rom_emergenza.py). Solo RAM; il programma non accede alla flash. Con il solo file ufficiale costruisce e basta; con una cartella nuova usa la macchina.

**Modello rivisto (dedotto)**: la ROM spegne il clock dell'USB prima di passare il comando. Chi tocca subito i registri USB ottiene un errore. Il salto a `BFC003D4` fa ripartire la ROM, ma senza staccare l'USB il Mac resta nella vecchia sessione e trova i canali bloccati. Questo spiega anche il vecchio `spedisci_rom.py`: non riaccendeva il clock e non toglieva il blocco dal canale `81`. Resta aperto perché il caricatore Samsung non compaia.

Cosa fa: riaccende il clock USB, copia in RAM la memoria interna e la ROM (se serve, riprova con i banchi impostati come `Reboot`), le spedisce sul canale `81` con somme di controllo, stacca l'USB e torna alla ROM. Se riesce, ripete per confronto.

| Cosa si vede | Cosa significa |
|---|---|
| Dati ricevuti, somme giuste | ROM letta: si può cercare il ripiego nel suo codice |
| Dati ricevuti, "NON riuscita" | Il canale USB funziona, ma la ROM è chiusa anche in emergenza |
| Nessun dato, sparisce tra 7 e 14 s | Invio non riuscito. Secondi meno 7 = codice: 1 clock USB già acceso, 2 ROM letta, 4 registri USB leggibili |
| Nessun dato, non sparisce | Senza registri USB il distacco non riesce: serve la batteria |

**Verificato nell'emulatore** in nove condizioni: clock acceso o spento, ROM leggibile subito, dopo i banchi o mai, RAM esterna non raggiungibile dall'USB, coda della ROM altrove, Mac che non legge, registri USB guasti. Quando la ROM è leggibile e il Mac riceve, la copia è identica; il programma torna sempre alla ROM. Registri e USB sono finti: l'esito vero non è garantito. Emulatore: `local-research/strumenti-analisi/emu_leggi_rom.py`.

**Risultato sulla macchina (28 dicembre 2026, una sola esecuzione)**

- **Visto**: programma accettato; la prima lettura sul canale `81`, dopo 1 s, è rifiutata subito (Pipe error). Zero byte ricevuti.
- **Visto**: la macchina non sparisce dal bus nei 25 s seguenti. Il programma avrebbe dovuto staccarsi entro 14 s.
- **Visto**: dopo, la prima richiesta del testo della ROM scade senza risposta (1,5 s); la seconda è rifiutata subito. Il descrittore di base invece arriva, ma potrebbe fornirlo il Mac dalla sua copia.
- **Dedotto**: il programma si è fermato prima dello sblocco del canale, oppure i suoi comandi all'USB non hanno effetto. La ROM non sembra in servizio.
- Il modello rivisto (basta riaccendere il clock e togliere il blocco) **non è confermato**. Tutte le attese del programma hanno un limite: se si è fermato, è su un accesso che blocca il processore senza dare errore, o nel gestore degli errori. L'emulatore non riproduce questi casi.
- Resta sconosciuto se la ROM sia leggibile dall'emergenza.
- Unico effetto finora scelto e visibile: il ritardo di `prova_unica.py`. Una prova futura dovrebbe partire da lì e aggiungere un passo alla volta.

### Conclusione

- **Dimostrato**: dal firmware sano si entra in emergenza; la ROM accetta 1 MB e, salvo coincidenze, lo esegue.
- **Non dimostrato**: che il caricatore di recupero funzioni sulla macchina (finora no); che l'emergenza parta da sola con il firmware guasto.
- **Senza aprire la macchina, o leggere la ROM, il recupero da un firmware guasto non è dimostrabile.** L'installazione permanente resta ferma.

## Ricerca di una procedura di recupero (28 dicembre 2026)

- **Visto, in rete**: nessuna procedura, combinazione di tasti o strumento pubblico trovato per ST500/TL220.
- **Visto, nel codice**: nessun ripiego automatico trovato se il firmware non parte.
- **Non dimostrato**: il recupero dalla modalità di emergenza USB. Il caricatore non è mai stato visto funzionare e la ROM non è stata letta.
- **Da leggere**: [guida di servizio su Scribd](https://www.scribd.com/document/223445939/Firmware-Update-for-camera-samsung-ST-500) (serve un accesso).
- **Altra strada**: provare copia e riscrittura della memoria su una seconda ST500, guasta o economica.
- **Decisione**: l'installazione permanente resta ferma finché un recupero non è dimostrato.

Alternativa senza toccare la macchina: [stili applicati sul Mac](../../stili-mac/stili.py).

## Prova sulla macchina: riavvio in USB (28 dicembre 2026)

Prima della prova: copia dei file di taratura da `C:` con [salva_taratura.py](prove-usb/salva_taratura.py) (`f1` tipo 5 + `f3`, 80 settori, ogni file letto due volte). La lettura della partizione funziona.

Script: [riavvio_usb.py](prove-usb/riavvio_usb.py), un solo comando `1f` con parametro `1b`.

| Tempo | Evento |
|---|---|
| Entro 0,5 s | Sparisce `1fab:4343`, compare **`0595:6161`** (classe 0, USB 1.1, pacchetto 64) |
| Fino a 40 s | Resta collegato, nessun altro evento |

- **Visto**: dal firmware sano si entra in una modalità USB Zoran.
- **Dedotto**: risponde la ROM. Il caricatore usa lo stesso identificativo, ma l'aggiornamento da menu non lo scrive nella memoria interna.
- **Non dimostrato**: che la ROM ci entri da sola quando il firmware non parte. Con intestazione valida e codice guasto, il comando `1f` non sarebbe disponibile.
- L'invio di un programma da questa modalità è stato provato dopo: vedi le sezioni precedenti.

## Prossima prova: il LED come uscita (preparata, non eseguita)

Un difetto sfruttabile nei lettori di file della scheda **non servirebbe al recupero**: gira solo se il firmware si avvia. La via utile è la modalità USB della ROM, che accetta programmi senza firma. Mancava un modo per vedere dove si fermano.

- **Visto**: il LED di funzione è 10.4, 1 = acceso (`LED_function_on` `AppGpioSet(10,4,1)`). I parametri di scrittura a `0x100000` indicano al caricatore lo stesso piedino.
- Registri, da `GpioInit`, `GpioGroupSelect`, `GpioGroupConfig` e `GpioGroupSet` del caricatore: selezione `B0022804`, direzione `B0022808`, livello `B0022820`.
- [prova_led.py](prove-usb/prova_led.py): il caricatore innocuo di `prova_unica.py` con un numero di lampi per ogni tappa. L'ultimo gruppo visto dice dove si ferma; LED fisso = aspetta il computer; sfarfallio = errore fatale.
- Prima dell'emergenza fa lampeggiare il LED dal firmware sano: se lì si vede e in emergenza no, il problema non è l'indirizzo.
- **Verificato nell'emulatore** (`emu_prova_led.py`), con BEV 0 e 1 e con clock USB spento: 12 tappe nell'ordine giusto, poi LED fisso. Scrittori e `FcuInit` ancora tolti. L'emulatore non dimostra che il LED vero risponda in emergenza.
- **Dedotto**: l'unità di clock 12 (`0x2000`) serve ai GPIO, perché `BurnMain` la accende subito prima di `GpioInit`.

Se il caricatore arriva a rispondere, resta il secondo problema: entrare in emergenza con un firmware guasto. Idea da studiare: nel firmware modificato, un controllo all'inizio dell'ELF residente che con un tasto premuto salti alla ROM in modo USB, come fa `Reboot`. Non proteggerebbe da un errore nel residente stesso.

### Risultato della prova con il LED (28 dicembre 2026, una sola esecuzione)

Registro: `local-research/prova-led-1/registro.txt`.

- **Visto**: programma accettato; la macchina sparisce dal bus a **9,76 s** e non torna entro 90 s. L'utente riferisce "crasshata".
- **Calcolato** a 270 MHz: `CguInit` 3,48 s, ThreadX 5,19 s, `GpioInit` 7,21 s, **`PowerInit` 9,54 s**, `RtcInit` 12,18 s. Il tempo misurato cade subito dopo l'inizio di `PowerInit`.
- **Dedotto**: il caricatore gira oltre il clock e ThreadX, e si perde in `PowerInit` (registri dell'alimentazione `B0005xxx`). Da confermare con i lampi visti: a 9,76 s dovevano essere usciti i gruppi da 1 a 5.
- La vecchia spiegazione (sparisce perché `CguInit` spegne il clock USB) non si accorda con questo tempo.
- **Contro**: anche il firmware normale ha `PowerInit` in una tabella di puntatori, quindi da sola non spegne sempre la macchina. Da capire cosa cambia.
- Variante pronta, provata solo nell'emulatore: `prova_led.py ... --tutto --senza-power`.

### Seconda prova: senza `PowerInit`, il caricatore RISPONDE (28 dicembre 2026, una sola esecuzione)

Comando: `prova_led.py ... --tutto --senza-power`. Registro: `local-research/prova-led-2/registro.txt`. Unica differenza dalla prova precedente: `PowerInit` ritorna subito.

| Tempo dalla fine dell'invio | Evento |
|---|---|
| 9,8 s | Nessuna sparizione |
| 26,13 s | Sparisce `0595:6161` |
| 34,99 s | Compare **`0595:5780`, USB `0x200`** |

- **Visto**: il caricatore Samsung parte dalla ROM e il Mac lo riconosce. L'identificativo `57xx` esiste solo nel nostro programma: **la ROM esegue il codice inviato, dimostrato**.
- Codice `80`: sorgente USB corretta, BEV = 0, contatore Count attivo, clock USB spento dalla ROM.
- **Dedotto**: `PowerInit` è la causa del blocco. Con una prova per variante, la differenza è netta ma non ripetuta. Perché succeda solo dall'emergenza resta sconosciuto.
- I lampi del LED non sono stati confermati dall'utente.
- **Non dimostrato**: scambio dei dati sui canali `01` e `81`, avvio della flash (`FcuInit`, qui tolta), scrittura e riavvio. In questa prova tutto ciò che scrive è disattivato.
- **Non dimostrato**: ingresso in emergenza con un firmware guasto.

### Prossima prova: backup della NAND in sola lettura (preparata, non eseguita)

[leggi_nand.py](prove-usb/leggi_nand.py): parte dal caricatore che ha risposto e sostituisce la gestione di `F0` con un servizio di lettura.

- Comandi: 1 presenza, 2 `FcuInit`, 3 `FcuMediaInfoInit` (identifica), 4 legge un blocco (64 pagine, esito e 16 byte extra per pagina), 5 legge la memoria del processore.
- **Protezione**: davanti a `FcuNandOperationEx` passano solo le operazioni 2, 4 e 6. Le altre memorie e gli scrittori `Burn*` tornano subito. `_fx_media_open` non viene usata.
- **Verificato nell'emulatore** (`emu_leggi_nand.py`) con una NAND finta: dati, esiti e area extra identici; 38 operazioni su 41 rifiutate, comprese scrittura (5, 7) e cancellazione (8). Il controllore vero della flash non è emulato.
- Il lato Mac legge tutto due volte e confronta. Alla fine prova la ROM a `BFC00000`: se è chiusa il programma si ferma, a backup già salvato.
- Il backup contiene seriale, taratura e foto interne: `local-research/backup-nand*/` è escluso da git.

### Backup della NAND: RIUSCITO (28 dicembre 2026)

Registro: `local-research/registro-backup-1.txt`. Dati: `local-research/backup-nand-1/` (privati, fuori da git, resi di sola lettura).

- **Visto**: dalla modalità di emergenza il controllore della flash funziona. ID `EC F1 00 95` (Samsung, 128 MB), 1024 blocchi da 128 KB.
- **Visto**: 65.536 pagine lette, nessun errore segnalato; seconda lettura completa identica. Circa 1 MB/s.
- **Visto**: dei 115 blocchi del firmware ufficiale 1008241, 113 sono nel backup **identici**. Differiscono lo 0 (intestazione, con dati propri della macchina) e il 5.
- Blocco 45 segnato difettoso (byte 5 dell'area extra). 523 blocchi vuoti.
- SHA-256 di `nand.bin`: `39f30c384cee23c4cd8c3929b48832887d3088f3c48f5bed85e1994ae7aa3a3a`.
- **ROM non letta**: richiesta scaduta. Il ripiego automatico della ROM resta sconosciuto.
- **Non dimostrato**: scrittura dall'emergenza, ingresso in emergenza con firmware guasto.
- Per un ripristino non basta riscrivere `nand.bin` alla cieca: vanno rispettati area extra, blocchi difettosi e correzione d'errore.

### Ingresso in emergenza con un tasto: studio (28 dicembre 2026)

- **Visto**: Accensione è 4.2 (`B0021018`), Riproduzione 4.3 (`B002101C`); basso = premuto. `InitPreBootProc1` li legge appena parte.
- **Visto**: il secondo avvio (`81000400`, nel blocco 0) è il primo codice letto dalla NAND. È identico tra backup e firmware ufficiale.
- **Idea**: controllo dei due tasti insieme all'inizio del secondo avvio; se premuti, sorgente `0x1C` in `90009400` e salto a `BFC003D4`, come `Reboot`. Proteggerebbe da guasti in tutto ciò che segue: ELF residente, parte A, risorse. **Non** da un blocco 0 rovinato.
- **Visto**: il secondo avvio chiama funzioni della ROM, quindi lì la ROM è accessibile. **Dedotto**: può esserlo anche all'inizio di un programma inviato in emergenza; le prove precedenti leggevano dopo altri accessi ai registri.
- Preparato, non eseguito: [leggi_avvio.py](prove-usb/leggi_avvio.py). Copia la ROM in RAM come prima cosa, poi avvia il servizio di lettura e mostra i livelli dei tasti per 60 secondi. Stesse protezioni di `leggi_nand.py`. Emulato con ROM leggibile (`emu_leggi_avvio.py`); il caso con errori di bus usa il gestore già provato sulla macchina ma non è stato riemulato.
- Con la ROM si può emulare tutto l'avvio e sapere se esiste un ripiego automatico.

## Lettura all'avvio: ROM protetta, tasti da ripetere

`leggi_avvio.py`, una sola prova sulla macchina. La ROM (BFC00000–BFC03FFF) dà errore di bus su ogni lettura, anche
cambiando i banchi: è protetta e non insisto. Registri: B0802020=0x431, B0802024=0xC10B1, B080203C=9.
Tasti: 4.2=1, 4.3=1, 4.4=0, 4.5=0, 7.2=1, 7.3=1, nessun cambiamento in 60 s. Non si sa se siano stati premuti, o se
mancasse l'impostazione dei piedini come ingressi (la prova seguente la fa).

## Andata e ritorno dall'emergenza (preparata, solo emulata)

`prova_salto.py`: tasti con i piedini impostati, poi `Reboot` Samsung (8004E9C4) con sorgente 0x1C (USB) e, dopo un
secondo invio, 0x10 (NAND). Emulato (`emu_prova_salto.py`, SALTO=1c e 10): si arriva a BFC003D4 con 90009400 = 0x701 e
0x401 e l'USB staccato; la sorgente 1 (scheda SD, che scriverebbe) è rifiutata. Cosa fa poi la ROM vera non è
emulabile: lo dirà la macchina.
Nota: in Unicorn un osservatore di memoria che scatta nel delay slot fa fallire il salto successivo (falso errore).

### Risultato sulla macchina (una prova, registro in local-research/prova-salto-1)

- Tasti leggibili senza firmware, con i piedini impostati come ingressi: Power 4.2, Play 4.3, mezzo scatto 7.2,
  scatto 7.3 vanno a 0 quando premuti. Zoom 4.4/4.5: nessun cambiamento visto.
- Salto con sorgente 0x1C: la ROM torna in emergenza (0595:6161, USB 0x110) dopo 0,39 s e accetta un secondo invio;
  il caricatore riparte dopo 35,1 s. Quindi un programma nostro può rientrare da solo in emergenza.
- Salto con sorgente 0x10: il caricatore lascia l'USB a 0,17 s; in 60 s non compare 1fab:4343. Avvio normale NON
  dimostrato: da chiedere all'utente che cosa mostrava lo schermo.

## Prima prova di scrittura (preparata, solo emulata)

`prova_scrittura.py`: scrive un motivo nel solo blocco 600 (vuoto nel backup, dentro la fila vuota 440–757), lo rilegge
due volte, lo cancella e confronta due letture complete della memoria, prima e dopo. Nella macchina il blocco di
sicurezza accetta solo 5 (scrivi) a pagine intere nel blocco 600 e 8 (cancella) sul 600 dopo una scrittura.

Emulato con `emu_prova_scrittura.py`, contenuto = backup vero, FcuNandOperationEx di Samsung eseguita davvero e
controllore finto: 64 righe scritte 38400–38463, una cancellazione alla 38400, stesse righe della lettura, resto
intatto. Blocco già occupato: rifiuta senza scrivere. Errore alla decima pagina: si ferma, poi cancella. Su 81.300
richieste di prova al blocco di sicurezza passano solo le 129 previste. Non emulabili: controllore e chip veri.

Se si interrompe tra scrittura e cancellazione, nel blocco 600 resta il motivo, con l'area extra senza numero logico.

### Risultato sulla macchina (una prova, registro in local-research/registro-scrittura-1.txt)

Riuscita: 64 pagine scritte nel blocco 600 senza errori, rilette due volte identiche, blocco cancellato e di nuovo vuoto.
Letture complete prima e dopo identiche, area extra compresa. Prima della scrittura i blocchi 382, 383, 384, 391 e 394
erano già diversi da `backup-nand-1` (la macchina era stata usata nel frattempo; causa non verificata).
Dimostrato: dall'emergenza si scrive e si cancella la NAND. Non dimostrato: riscrivere un blocco del firmware, con dati
mandati dal Mac e area extra corretta; entrare in emergenza con il firmware rotto.
Il cavo va collegato PRIMA di accendere (con ▶), altrimenti compare 1fab:1027 e non 1fab:4343.

## Prova di ripristino (preparata, solo emulata)

`ripristino.py`: i blocchi 20 e 46 del firmware (uguali nel backup e in tutte le letture successive) vengono mandati dal
Mac sul canale 01, uno alla volta, con area extra e doppia somma di controllo; scritti nel 600, riletti due volte e
cancellati. Stesso blocco di sicurezza di `prova_scrittura.py`. Le pagine mai scritte si saltano.
Il backup ha 16 dei 64 byte extra di ogni pagina: il comando 5/3 li legge tutti e la prova confronta anche quelli tra
originale e copia. Se differiscono, il backup da solo non basta per un ripristino identico.

Emulato (`emu_ripristino.py`): copia identica; dati rovinati per strada → non scrive; blocco occupato → non scrive;
errore alla decima pagina → si ferma e cancella. Nota: in Unicorn anche una LETTURA osservata nel delay slot falsa il
risultato (scambiava i byte extra); osservatori tolti da quella zona.
Se si interrompe tra scrittura e cancellazione, nel 600 resta un doppione del blocco 20 o 46 con lo stesso numero logico.

### Risultato sulla macchina (una prova, registro in local-research/registro-ripristino-1.txt)

Riuscita. Blocchi 20 e 46 mandati dal Mac, scritti nel 600 e riletti: dati e tutti i 64 byte extra per pagina identici
all'originale, poi cancellati. Memoria identica prima e dopo. I codici di correzione dei settori 1-3 non erano stati
mandati (il backup ha solo il settore 0) e sono risultati giusti: li calcola la macchina, quindi per questi blocchi il
backup basta. Non provato: scrivere su un blocco diverso dal 600, cioè sopra un blocco del firmware in uso.
Resta da dimostrare l'ingresso in emergenza con il firmware rotto.

## Tasto di emergenza nel secondo avvio (preparato, solo emulato; niente scritto)

`avvio_emergenza.py`. Il valore a `81000424` (indirizzo della principale) porta a un controllo di 102 parole messo al
posto delle due funzioni di diagnosi senza riferimenti (`81000D14`-`81000F54`). Play (4.3) e scatto (7.3) entrambi a 0 per
16 letture: come `Reboot`, 0x1C in `90009400` e salto a `BFC003D4`. Altrimenti registri rimessi e principale normale.
Fuori da quello spazio cambiano 2 byte; struttura ELF e dimensioni uguali.

Emulato con il codice MIPS16 vero (`emu_avvio.py`): emergenza solo con entrambi i tasti; nelle altre combinazioni arriva
alla principale con lo stesso stack e i registri di clock e piedini di prima. Prova in RAM completa: `emu_avvio_ram.py`.

La prova sulla macchina (solo RAM): foto di clock e tasti alle prime istruzioni; controllo senza tasti, che deve tornare;
controllo con i tasti, che deve riportare la ROM in emergenza. Differenza dal codice da scrivere: 4 byte, la principale torna.

Anche se riesce, NON dimostra: che da spenta la macchina resti accesa in emergenza (chi tiene l'alimentazione prima di
`PowerInit` non è noto); che clock e piedini siano uguali a un avvio a freddo da NAND; che la ROM accetti il blocco 0 riscritto.

### Due esecuzioni bloccate e causa trovata (registri in local-research/registro-avvio-1.txt e -2.txt)

| Prova | Cosa è successo |
|---|---|
| 1 | Programma accettato, caricatore mai comparso in 90 s: fermo nelle prime istruzioni |
| 2 | Caricatore comparso a 35,0 s; il registro dei clock si legge 0; fermo alla prima esecuzione del controllo, senza tasti |

- **Visto sulla macchina**: `B000800C` letto dà 0 anche a caricatore attivo.
- **Visto nel codice**: `CguUnitSetEnabled` e `CguInit` non lo leggono mai. Il conto delle unità è in RAM (`80082B50`), il valore viene scritto intero.
- **Dedotto**: "leggi, aggiungi 0x2000, scrivi" lasciava acceso solo 0x2000 e spegneva tutto il resto. Spiega entrambi i blocchi.
  Nella prova 1 anche la maschera era sbagliata (tabella `80082AB4` letta spostata di una parola).
- **Scritto nel blocco 0, questo errore avrebbe bloccato la macchina a ogni accensione.**
- **Visto**: nel secondo avvio Samsung la funzione `81000B14` (mai chiamata) scrive `0x1400014F` in `B000800C`. Il caricatore usa `0x0400214F`.
- **Visto**: anche selezione e direzione dei piedini hanno una copia in RAM (`8008E860`, 12 byte a gruppo). Se non sono rileggibili, modificarle così altererebbe gli altri piedini del gruppo 4.

Terza versione (71 parole): scrive solo il clock, intero (`0x1400214F`), e legge i due tasti; non tocca selezione e direzione.
Il clock resta così fino a `CguInit` del firmware, che lo riscrive. **Non dimostrato** che vada bene alla lettura della NAND in quel tratto.
Dopo la prova con i tasti, due letture dei piedini alle prime istruzioni (clock acceso da noi, poi clock lasciato dalla ROM):
dicono se i tasti si leggono senza configurazione e se serve toccare il clock. La seconda può bloccarsi: è l'ultima apposta.
I simulatori ora trattano il registro come sulla macchina: letto dà 0, scritto sostituisce tutto.

### Terza esecuzione: riuscita, solo RAM (registro in local-research/registro-avvio-3.txt)

| Passo | Esito sulla macchina |
|---|---|
| Controllo senza tasti, clock del caricatore | Torna, il caricatore risponde ancora |
| Controllo senza tasti, clock dei piedini spento prima | Torna, il caricatore risponde ancora |
| Play + scatto a fondo | ROM ricomparsa in emergenza (`0595:6161`, `0x110`) in 0,83 s |
| Nuovo invio alla ROM dopo il salto | Accettato due volte, caricatore a 35,0 e 34,9 s |
| Piedini alle prime istruzioni, clock scritto da noi | Nessun blocco; Power, Play, mezzo scatto e scatto = 1 (rilasciati) |
| Piedini alle prime istruzioni, clock non toccato | Uguale, nessun blocco |

- **Visto**: selezione e direzione dei piedini si leggono 0 mentre le copie Samsung valgono `FFFFFFFF`/`FFFFFFFC`: non sono rileggibili.
- **Limite**: le due letture finali partono da una ROM raggiunta con un salto. Clock e piedini possono essere ereditati dal caricatore:
  non è lo stato di un avvio a freddo. E lì i tasti erano rilasciati: non è provato che premuti si leggano 0.
- **Non dimostrato**: avvio a freddo dalla NAND, NAND letta con clock `0x1400214F`, alimentazione che resta accesa, blocco 0 riscritto accettato dalla ROM.

### Quarta versione: il controllo non scrive nulla (emulata, da provare in RAM)

- **Visto nel blocco 0**: da `0x30` c'è una lista di registri che la ROM scrive a ogni accensione (oscillatore, RAM). A `0x5C`:
  `B0021404 = 3`, `B0021408 = 2`, `B0021410 = 0`, cioè piedini del gruppo 5. `B000800C` non compare tra le scritture riconosciute.
- **Dedotto**: a freddo i piedini sono già accessibili quando parte il secondo avvio. Il controllo quindi non tocca il clock.
- Controllo (67 parole): 16 letture; emergenza solo se Play = 0, scatto = 0 **e Power = 1**. Piedini muti, tutti 0 o tutti 1: avvio normale.
- **Visto**: la principale del secondo avvio usa solo tre parole dell'intestazione (`+0xC`, `+0x10`, `+0x20`) e la ROM (`BFC02014`, `BFC02E68`).
- Prova in RAM: controllo; poi secondo avvio modificato **vero**, che legge i 0x85200 byte del firmware dalla NAND in `A1900000` e torna
  (il puntatore al caricatore ELF, `81000600`, porta al ritorno); confronto con l'ufficiale; infine i tasti.
- Emulatori: `emu_avvio.py` (tutti i casi dei tasti) e `emu_avvio_ram.py` (funzioni ROM finte sul backup vero): superati. Decodificatore MIPS16: `dis16.py`.
- **Non dimostrato**: che le funzioni della ROM lavorino dopo il caricatore, e tutto ciò che riguarda l'avvio a freddo.
- L'avvio completo del firmware dalla RAM è rinviato: il firmware vero può scrivere nella NAND, quindi va deciso a parte.

### Quarta esecuzione: esito sulla macchina, solo RAM (registro in local-research/registro-avvio-4.txt)

- Controllo senza tasti: torna. NAND identificata, blocco 0 (da 0x600) uguale all'ufficiale.
- **Visto**: il secondo avvio modificato, con le vere funzioni della ROM, ha letto 545280 byte di firmware dalla NAND: identici all'ufficiale.
- Play + scatto con il controllo che non scrive registri: ROM ricomparsa in emergenza (`0595:6161`). Prova riuscita.
- **Resta non dimostrato**: avvio a freddo (piedini, alimentazione), blocco 0 riscritto accettato dalla ROM, scrittura del blocco 0 senza interruzioni.

## Installazione del tasto di emergenza (preparata ed emulata; niente scritto)

[installa_avvio.py](prove-usb/installa_avvio.py), due programmi separati: `--prova` può scrivere solo il blocco 600, `--scrivi` solo il blocco 0.

- **Visto**: il blocco 0 della macchina ha 380 byte diversi dall'ufficiale (`0x214`–`0x5F8`). La base è quindi il blocco letto dalla macchina.
- Cambiano 260 byte, nelle pagine 0, 1 e 2; il blocco va però cancellato e riscritto intero.
- **Visto**: i codici d'errore sono quelli SmartMedia. Ricalcolati sul Mac, sono uguali a quelli salvati (primo settore di ogni pagina del blocco 0).
- Ordine: dati tutti in RAM con somma doppia, cancellazione, scrittura, rilettura e confronto dentro la macchina, fino a 3 tentativi.
  Se il Mac trova differenze rimanda l'originale prima dello spegnimento.
- Emulato (`emu_installa.py`): caso normale, errore di scrittura singolo e continuo, dato riletto diverso, dati rovinati nel cavo. Guardia: 129 operazioni ammesse su 80700.
  Lato Mac con macchina finta: prova generale, installazione, ritorno all'originale, rifiuto se il blocco 0 non è quello del backup.
- **Rischio che resta**: tra cancellazione e fine scrittura il blocco 0 manca; dopo, il comportamento a freddo non è mai stato provato.

Ordine previsto: prova generale sul 600; ultimo consenso; blocco 0; accensione normale; accensione con Play + scatto; solo poi il firmware custom,
che cambia 20 blocchi (0.2) o 17 (0.1), nelle posizioni del file. La 0.2 non è mai stata provata sulla macchina.

### Prova generale sul blocco 600: riuscita (registro in local-research/registro-installa-prova-1.txt)

Blocco 0 modificato scritto nel 600: dati, due letture e tutti i codici d'errore uguali a quelli preparati. Cancellato; memoria intera
identica prima e dopo, area extra compresa. Il programma `--scrivi` (guardia sul blocco 0) è solo emulato: usa le stesse operazioni.
**Il blocco 0 non è stato scritto: serve l'ultimo consenso.**

### BLOCCO 0 SCRITTO sulla macchina (28 dicembre 2026, 21:08; registro in local-research/registro-installa-1.txt)

Con consenso esplicito dell'utente. Riuscito al primo tentativo: dati, due letture e tutti i codici d'errore uguali al preparato.
In tutta la memoria cambia solo il blocco 0: 260 byte tra `0x698` e `0x1093`. Originale in `local-research/backup-nand-installa-1/prima.bin`.
Finché il programma resta acceso, l'originale si rimette con `soccorso_blocco0.py`. **Accensione a freddo: ancora da provare.**

- **Visto**: con il blocco 0 modificato la macchina si accende normalmente a freddo (riferito dall'utente). La ROM accetta quindi il blocco riscritto.

### Tasti a freddo, prima prova (registro in local-research/registro-tasti-freddo-1.txt)

- **Visto**: da spenta, scatto + Play porta alla ROM (`0595:6161`, `0x110`). Resta accesa almeno 20 s senza il firmware.
- **Non riuscito**: l'invio del programma, partito dopo 20 s di attesa, si ferma con `Pipe error`. Causa ignota; differenze dagli invii riusciti:
  l'attesa (di solito 1,5 s) e la partenza da spenta invece che dal firmware.

### Tasti a freddo, seconda prova: RECUPERO RIUSCITO (registro in local-research/registro-tasti-freddo-2.txt)

Da spenta, scatto + Play: ROM in emergenza, programma inviato dopo 1,5 s e accettato, caricatore a 35,1 s, NAND identificata, blocco 0 letto
uguale a quello installato, programma ancora attivo dopo un altro minuto. Il firmware residente non è mai partito.

- **Dimostrato**: la via d'ingresso non dipende da ciò che viene dopo il secondo avvio. Da lì si può leggere la NAND.
- **Dimostrato a parte** (emergenza raggiunta dal firmware): scrittura e cancellazione con questo stesso caricatore.
- **Dedotto**: dopo circa 20 s di attesa la ROM non accetta più l'invio. Una sola prova per caso: inviare subito.
- **Non protetti**: il secondo avvio stesso e la lista registri del blocco 0. Il blocco 0 contiene anche l'inizio del firmware residente: non riscriverlo più senza necessità.
- **Non dimostrato**: ripristino di un firmware davvero rotto.
- L'aggiornamento ufficiale Samsung riscrive il blocco 0: toglierebbe il tasto di emergenza.

## Installazione del firmware custom 0.1 (preparata ed emulata)

[installa_custom.py](prove-usb/installa_custom.py): `--installa` e `--togli`. Scrive solo i blocchi NAND 3, 14, 15, 26, 59–62, 73, 97–104; il blocco 0 è escluso.

- **Visto**: ogni blocco del file si ritrova in un solo posto; dal 45 (difettoso) in poi la posizione nella NAND è +1.
- Ogni blocco: ricezione con somma, cancellazione, scrittura, rilettura nella macchina (fino a 3 tentativi), poi due letture e tutti i codici dal Mac.
  Se uno fallisce si rimettono gli originali prima di spegnere.
- `--togli` funziona anche dall'emergenza con i tasti, senza il firmware.
- Emulato (`emu_installa_custom.py`) con gli stessi guasti del blocco 0; lato Mac provati installazione, guasto a metà, rimozione, blocchi vuoti.

### Custom 0.1 SCRITTA sulla macchina (28 dicembre 2026, 21:22; registro in local-research/registro-custom-0.1.txt)

Con consenso esplicito. 17 blocchi su 17 al primo tentativo, riletti due volte con tutti i codici uguali. Accensione da provare.
Rimozione: `installa_custom.py UFFICIALE CUSTOM local-research/backup-nand-installa-1 CARTELLA --togli`.

### La custom 0.1 non si avvia; RECUPERO DIMOSTRATO (registro in local-research/registro-ritorno-1.txt)

- **Riferito dall'utente**: con la 0.1 installata esce l'obiettivo, schermo e tasto restano spenti. In memoria i 17 blocchi erano quelli giusti: la scrittura non c'entra.
- **Visto**: da spenta, scatto + Play, emergenza; `--togli` ha rimesso 17 blocchi su 17 in 10 s. Rilettura completa: memoria identica a prima della custom, area extra compresa.
- Causa da trovare. La prova in RAM applicava le modifiche a firmware già avviato: non copriva l'avvio. I 19 collaudi in emulatore nemmeno.
- **Non reinstallare la 0.1, e nemmeno la 0.2 che la contiene, finché la causa non è nota.**

### Perché la 0.1 non si avvia

Il firmware si carica in 4 sezioni (`AppAfbLoader`): 1 residente, 2 da `80084B20` (sensore, esposizione, bianco), 3 da `802244E8`, 4 da `8061A540` (menu).

- **Visto**: finita la sezione 2, `AppBootSectionInit` crea il thread `HcePreBoot` e il caricamento di 3 e 4 prosegue intanto.
- **Visto**: quel thread esegue `InitPreBootProc2` → `AwbStart` → `AwbPhotoStyler` e `AeConstructor` → `AeSetPhotoStylerGamma`, senza condizioni sullo stile.
- **Visto**: la 0.1 aggancia proprio queste funzioni (`801E3F78`, `801BD000`; anche `801BCF64`) a codice messo in `80792304`–`80793E9C`, cioè nella sezione 4.
- **Visto**: la memoria delle sezioni non ancora caricate è protetta (`DcuMemoryProtectionConfig`). Chi la tocca finisce in `BootMemoryViolationHandler`, che stampa sulla seriale ed entra in un ciclo infinito (`80048168`).
- **Dedotto, quasi certo**: è questo il blocco visto (obiettivo fuori, schermo spento). Manca la conferma diretta: servirebbe la seriale o una versione corretta che si avvia.
- La prova in RAM non poteva accorgersene: tutte le sezioni erano già caricate. La 0.2 ha gli stessi agganci e si bloccherebbe allo stesso modo.
- La zona usata è `MultiLangaugaeSetEng`, prova di fabbrica delle lingue: non risulta la causa.
- Ancora mai provati all'avvio: testi riscritti in `PW_RES.BIN` e controllo USB da menu.

Regola: il codice agganciato da una sezione deve stare nella stessa o in una precedente, oppure controllare prima che la sezione 4 sia pronta.

### Versioni corrette 0.3–0.6 (28 dicembre 2026, solo sul Mac)

Precisazioni sulla causa:

- **Visto**: la parte dei menu (`8061A540`) si carica per terza, `802244E8` per quarta.
- **Visto**: `InitPreBootProc2` chiama `AwbStart` senza aspettare le ultime due parti. Se siano già arrivate dipende solo dalla velocità.
- **Corretto**: la protezione della memoria può essere già spenta in quel momento. L'ufficiale legge infatti `gbLoadDefect` (`809A216E`, ultime parti) e si avvia. La 0.1 quindi non urta per forza il divieto: salta in memoria ancora vuota.
- **Visto**: `AppAfbLoader` e `AfbLoadElf` non controllano somme. La 0.1 non è stata rifiutata per questo.
- **Dedotto, non dimostrato**: che sia questa la causa del blocco. Lo dirà la 0.4, che ha gli stessi look con il codice al posto giusto.

Correzione: curve in `800EE704`, `800EEB04`, `800EEF04`, `800E9704`; codice da `800E9B04`. Le due funzioni occupate compaiono solo nell'elenco dei nomi per la diagnosi: nessun salto e nessun puntatore. Regola nel costruttore: ogni salto porta alle parti 1–2 o alla propria. Eccezione dichiarata: `HCE_PCConstructor`, che usa già la parte dei menu prima dell'aggancio.

Prova ([collauda_avvio.py](../../firmware-custom/collauda_avvio.py)): sei funzioni vere, 13 stili, parti 3 e 4 vuote, hardware finto.

| Firmware | Guasti su 78 |
|---|--:|
| Ufficiale | 0 |
| 0.1 | 65 |
| 0.2 | 78 |
| 0.3, 0.4, 0.5, 0.6 | 0 |

- Con i dieci stili originali l'hardware riceve gli stessi dati dell'ufficiale; con i tre nuovi, gli stessi della 0.1 provata in RAM.
- **Visto**: ISO 6400 salvato è un valore già previsto da Samsung. Uno stile nuovo rimasto salvato dopo il ritorno all'ufficiale supera il massimo (9) e torna al predefinito.

### Installazione della 0.3 (28 dicembre 2026)

- **Visto**: blocchi 60, 61 e 62 scritti al primo tentativo (21:45). Rilettura completa: cambiati solo quelli, blocco 0 con il tasto intatto.
- **Riferito dall'utente**: "funziona". È il primo firmware modificato che si avvia dalla memoria della macchina. Non ha precisato se ha provato anche la foto a 6400 e la riaccensione con 6400 salvato.
- **Dimostrato**: l'avvio non rifiuta un firmware modificato nella parte dei menu.
- La causa del blocco della 0.1 resta da confermare con la 0.4.
- Copie in `local-research/backup-nand-custom-0.3/`, registro in `local-research/registro-custom-0.3.txt`.

### Installatore: da custom a custom e spegnimento da solo (preparato, solo emulato)

- `installa_custom.py` accetta come BASE il firmware presente ora, quindi la 0.4 si scrive sopra la 0.3 (16 blocchi). `--togli` rimette BASE; per l'ufficiale si usa BASE = ufficiale.
- A lavoro riuscito manda lo spegnimento: stesse scritture di `RtcPowerOff` e `PowerOff` Samsung, nello stesso ordine (`emu_spegni.py`, non pubblicato). Non tocca la NAND e vuole un codice di conferma.
- **Non dimostrato**: che dall'emergenza la macchina si spenga davvero. Se resta nera si toglie la batteria, come prima.
- **Indizio**: nella prima prova del LED la macchina spariva all'inizio di `PowerInit`, che usa gli stessi registri.
- Emulati i blocchi 3 e 62 della 0.4: scrittura giusta, operazioni vietate rifiutate, blocco 0 intatto.

### Installazione della 0.4 (28 dicembre 2026)

- **Visto**: 16 blocchi scritti al primo tentativo (22:01) sopra la 0.3. Rilettura completa: cambiati solo quelli, blocco 0 con il tasto intatto.
- **Visto**: dopo il comando di spegnimento la macchina ha lasciato l'USB.
- **Riferito dall'utente**: "funziona". Non ha precisato se ha tolto la batteria, né se ha provato la riaccensione con un look nuovo salvato.
- La 0.4 ha gli stessi look della 0.1 con il codice nella parte 2, e si avvia: conferma la causa del blocco della 0.1. Anche i testi riscritti in `PW_RES.BIN` non impediscono l'avvio.
- Copie in `local-research/backup-nand-custom-0.4/`, registro in `local-research/registro-custom-0.4.txt`.

### Preparazione della 0.5: voce RAW (28 dicembre 2026, solo Mac)

- Numerazione cambiata: 0.5 è ora il RAW, 0.6 il controllo USB, 0.7 il Manuale. Le immagini 0.3 e 0.4 si ricostruiscono identiche a quelle installate.
- **Visto nel codice**: `IPC_DebugProc` (`80204500`) chiede il modo a `IPC_GetDebugMode`; con 1 chiama `IPC_RawSave`. L'aggancio a `80204514` risponde 1 se l'impostazione `0x9E` è 1 e ci sono almeno 40 MB liberi (`809A3EF8`, byte, riletti a ogni scatto); altrimenti passa alla funzione originale.
- **Visto nel codice**: la voce di menu 2 esiste nelle tabelle ma nessun menu la usa; `0x9E` non ha utenti e ammette 0–1, predefinito 0.
- **Emulato**: menu, tocco su On e Off, altri 24 modi identici all'originale, accensione senza le parti 3 e 4, installazione dei blocchi 8 e 73 senza guasti e del 62 con guasto e dati rovinati.
- Dalla 0.4 cambiano 9 blocchi: 8, 16, 51, 60, 61, 62, 67, 68, 73.
- **Non dimostrato**: scelta conservata dopo lo spegnimento e scatto vero con la voce su On.

### Installazione della 0.5 (28 dicembre 2026)

- **Visto**: 9 blocchi scritti al primo tentativo (22:19) sopra la 0.4. Rilettura completa: cambiati solo quelli, blocco 0 con il tasto intatto.
- **Visto**: dopo il comando di spegnimento la macchina ha lasciato l'USB.
- **Riferito dall'utente**: "funziona". Non ha precisato riaccensione con RAW su On, tempi, né spegnimento senza batteria.
- Copie in `local-research/backup-nand-custom-0.5/`, registro in `local-research/registro-custom-0.5.txt`.

### Preparazione della 0.6: RAW in MENU > Fn (28 dicembre 2026, solo Mac)

- Richiesta dell'utente. Numeri spostati: 0.7 controllo USB, 0.8 Manuale. 0.3, 0.4 e 0.5 si ricostruiscono identiche a quelle installate.
- **Visto nel codice**: la scheda Fn è la categoria 5 di `ui_make_menu_data_setup1` e il gestore accetta solo le voci da 9 a 0x21. Si usa 0x21, libera; la 2 della 0.5 non andrebbe.
- L'aggancio lascia costruire la lista a Samsung, poi inserisce RAW dopo Qualità o, dove manca, dopo Dimensione.
- **Emulato**: 22 modi foto con RAW, filmati e altre schede invariati, barra in basso identica all'originale, tocchi su On e Off, accensione, installazione dei blocchi 60 e 61 (il secondo con guasto).
- Dalla 0.5 cambiano 6 blocchi: 51, 60, 61, 62, 67, 68. L'impostazione è la stessa (`0x9E`), quindi la scelta salvata dovrebbe restare.

### La 0.6 include anche il controllo USB (28 dicembre 2026, solo Mac)

- Richiesta dell'utente: RAW in Fn e controllo USB senza `WDM.txt` in una sola installazione. Il Manuale diventa la 0.7.
- Dalla 0.5 cambiano 8 blocchi: 26, 51, 59, 60, 61, 62, 67, 68. Emulati il 61 con guasto e il 62.
- **Non dimostrato**: il controllo USB dal menu non è mai stato provato sulla macchina.

### Installazione della 0.6 (28 dicembre 2026)

- **Visto**: 8 blocchi scritti al primo tentativo (22:36) sopra la 0.5. Rilettura completa: cambiati solo quelli.
- Avvio, RAW in Fn e controllo USB: in attesa della prova dell'utente.
- Copie in `local-research/backup-nand-custom-0.6/`, registro in `local-research/registro-custom-0.6.txt`.

### Prova della 0.6 sulla macchina (28 dicembre 2026)

- **Visto**: con USB su Computer la macchina si collega in controllo (`1fab:4343`). In sola lettura: 2188 parole su 2188 della 0.6 in memoria, controllo attivo (`bWDMPCmode` = 1), stile salvato 10 (Flashback), RAW Off.
- La 0.6 quindi si avvia anche con un look nuovo salvato.
- **Riferito dall'utente**: `WDM.txt` non era sulla scheda, e il RAW da Fn funziona. **Quindi il controllo USB senza file è dimostrato.**
- Non precisato: RAW ancora su On dopo la riaccensione; riaccensione senza togliere la batteria dopo l'installazione.

### 0.7 installata, 0.8 pronta (28–29 dicembre 2026)

- **0.7 (velocità) installata** il 28 dicembre: blocchi 8, 14, 16 riletti due volte, resto invariato. L'utente conferma che funziona. Copie in `local-research/backup-nand-custom-0.7/`, registro in `local-research/registro-custom-0.7.txt`.
- **0.8 (menu svelti) installata il 29 dicembre** (registro in `local-research/registro-custom-0.8.txt`, copie in `local-research/backup-nand-custom-0.8/`): 8 pause fisse più corte e bip del fuoco senza attesa. Provata in RAM; 34 prove su 34 sul Mac; installazione simulata sui blocchi 27, 59, 60, 63. Misure e dettagli in `firmware-custom/README.md`.
- Il Manuale, messo da parte, non ha più un numero: `ST500-custom-manuale`.

### Versione 1.0 e due controlli nell'installatore (29 dicembre 2026, solo Mac)

- La **1.0** è la 0.8 con un numero nuovo: stesso SHA-256, quindi sulla macchina non c'è niente da reinstallare.
- Prima di scrivere, `installa_custom.py --installa` vuole ora immagini conosciute e il tasto di emergenza intero nel blocco 0, codici compresi. Altrimenti si ferma. `--togli` avvisa e prosegue.
- **Provato sul computer**: 17 prove su una macchina finta (`collauda_installa.py`). Il blocco 0 vero, preso dalle copie private, è riconosciuto; quello di prima della modifica è rifiutato.
- **Emulato**: il programma vero legge il blocco 0 e i suoi codici senza scritture in più.
- **Non provato** sulla macchina vera con i controlli nuovi.
