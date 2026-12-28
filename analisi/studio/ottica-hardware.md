# Fuoco, zoom, stabilizzatore, volti e hardware

Studio del firmware globale 1008241 della Samsung ST500. Solo lettura del codice: nessuna prova sulla macchina.

**Come leggere i gradi di certezza**

- **Visto**: si legge nel codice o nei dati.
- **Dedotto**: è la spiegazione più probabile di ciò che si vede.
- **Non so**: non risulta dal codice letto.

Se una frase non porta indicazioni, è *visto*. I piedini sono scritti `gruppo.numero` (per esempio 6.13).

## In breve

- L'obiettivo ha 11 posizioni di zoom, da 27 a 125 mm equivalenti.
- L'autofocus normale fa **una sola passata fine**. La passata doppia (grossa e poi fine) esiste ma non viene mai scelta.
- In video lo zoom non torna mai al grandangolo massimo: parte da 31 mm in HD e da 47 mm nei formati piccoli.
- Lo stabilizzatore è un processore separato, con un firmware suo, collegato con due fili (I2C).
- Il piedino 0.2 è un **punto di prova interno** (`TEST_TP1`). Se è alto all'accensione, la macchina cambia comportamento.
- La porta seriale di debug è già aperta all'avvio: 115200 baud, piedini 7.0 e 7.1. La console si chiude però quando parte il programma principale.
- Nei gruppi studiati non ho trovato un microcontrollore separato per tasti e alimentazione.

---

## 1. Messa a fuoco

### Chi fa cosa

| Funzione | Indirizzo | Compito |
|---|---|---|
| `Af_Control_Main` | `80068a58` | Riceve tutti i comandi (numeri sotto `0x27`) |
| `Af_Saf_MainSequence` | `80709220` | Fuoco singolo, a mezzo scatto |
| `Af_Thread` | — | Thread del fuoco: evento bit 0 = passo del fuoco continuo, bit 3 = ferma |
| `Af_Caf_Vd_Isr` | — | A ogni quadro sveglia il fuoco continuo |
| `Af_Get_AreaInfo` | `800693fc` | Sceglie le finestre di misura |
| `Af_Calc_TargetData` | `80813d18` | Sceglie la finestra vincente |
| `Af_Calc_LowCon_Dis` | `80816430` | Distanza di ripiego se il contrasto è basso |

Comandi riconosciuti di `Af_Control_Main`: 8 apre lo zoom, 9 lo chiude, `0x1f`/`0x20` rilevano il movimento, `0x21` guida sonora dell'autoscatto con volti, `0x23` zoom minimo per il video, `0x25` preparazione all'avvio. Altri comandi coprono taratura, fuoco continuo, macro e una misura di 52 campioni a fuoco fermo per lo sfarfallio delle lampade.

### Fuoco singolo, passo per passo

1. Prepara i dati e ferma il fuoco continuo.
2. Se la scena è buia e la lampada AF è attiva (impostazione `0x13`), accende la lampada.
3. Sceglie il tipo di scansione. `Af_Get_MinTime_ScanMode` (`80813fe8`) **restituisce sempre 1**: una sola scansione fine.
4. Muove il fuoco e misura il contrasto in 9 finestre con 2 filtri, fino a 59 campioni.
5. Se non trova un picco, fa una seconda scansione.
6. Calcola il punto esatto con una parabola su 3 campioni (`Af_Calc_InterPos_3P_Quad`).
7. Va nel punto scelto e recupera il gioco meccanico (10 passi).

**Quale finestra vince.** Il codice scarta le finestre con un valore sotto il 10% della migliore. Fra quelle rimaste prende la **posizione più alta, cioè il soggetto più vicino**. Le altre finestre valide abbastanza vicine a quella posizione vengono anch'esse segnate come a fuoco.

**Se nessuna finestra è valida**, usa una distanza di ripiego:

| Caso | Distanza |
|---|---|
| Normale | 2,0–2,5 m secondo lo zoom |
| Macro | 50 cm |
| Super macro | 5 cm |
| Smart Auto macro | 2 m |
| Scene interne 9, `0xc`, `0x10`, `0x11`, `0x13`, `0x14` (dedotto: notte, fuochi, paesaggio e simili) | infinito |
| Scene `0x15`–`0x17` | 2 m |
| Scena `0xf` | 50 cm |

### Distanze esplorate

Le 11 colonne sono i livelli di zoom, dal grandangolo al tele. Valori in mm.

| Modo | Limite vicino | Limite lontano |
|---|---|---|
| Normale | 800 per tutti | infinito |
| Macro | 50 80 200 300 300 300 350 350 400 450 500 | 800 |
| Super macro | 30 | 80 |
| Smart Auto macro | 30 80 200 300 300 300 350 350 400 450 500 | 300 400 400 900 900 1000 … |

La scansione supera un po' questi limiti: 17–84 passi verso vicino, 33–81 verso lontano. Il limite meccanico va da −160 a 723 passi e non cambia con il modo.

### Soglie

| Soglia | Valore |
|---|---|
| Valore minimo di contrasto (`T_AF_VAL_THRES`) | 501 |
| Calo che conferma il picco: normale / macro / super macro / auto / Smart Auto macro | 15 / 30 / 35 / 30 / 23 % |
| Campioni in calo richiesti, stesso ordine | 2 / 3 / 5 / 2 / 2 |
| Luce sotto cui si accende la lampada | da 64 (grandangolo) a 80 (tele); dedotto in sedicesimi, quindi LV 4–5 |
| Movimento rilevato | 110% |
| Movimento assente | 105–110% |

Esiti di `Af_Judgement`: 1 limite raggiunto, 3 e 6 riuscito, 4 e 5 misura instabile, 7 nessun picco, 99 contrasto basso. I codici `0xb` e `0x22` esistono, ma non so nominarli con sicurezza.

### Fuoco continuo

Parte solo se fuoco, zoom e diaframma sono fermi, l'obiettivo è aperto e non c'è un menu aperto.

| Stato | Cosa fa |
|---|---|
| 0 | Attende 3 quadri |
| 1 | Attende una scena stabile: 6 quadri entro il 12%, al massimo 45 |
| 2 | Prova la direzione |
| 3 | Sale verso il contrasto migliore |
| 4 | Torna al picco |
| 5 | Controlla il picco |
| 6 | Osserva la scena |
| 7 | Fuoco fisso |

In osservazione riparte dopo circa 16 quadri se la scena cambia. Le soglie sono 10%, 20% e 90%, secondo il caso. Usa finestre piccole o grandi e due filtri, scelti con soglie 2000 e 4000.

### Aree, volti, tocco e inseguimento

- **Multipunto o centro**: griglia di 9 finestre. Il centro misura 48×36 su un'immagine di 320×240, da (136,102).
- **Volti** (`sSysSet+0xda` = 2): finestra costruita sul volto principale.
- **Inseguimento** (valore 3): finestra sull'oggetto seguito, con soglia del 10%.
- **Scatto con un tocco** (valore 6): finestra larga 173 punti su uno schermo di 960×240.
- **Fuoco manuale**: 100 distanze fino a 50 mm (`T_MFDist_100`, `8007fdc0`). Il limite vicino segue la tabella macro dello zoom.

### Movimento del motore del fuoco

Motore passo-passo. Velocità normale 714, apertura 900, richiusura 200, ricerca della posizione iniziale 153 (dedotto: passi al secondo). Se la ricerca dell'origine supera 800 passi, segnala errore.

---

## 2. Zoom

### Tabelle (da `80623488` a `80623a68`)

| Livello | Equivalente mm | Focale mm | `T_FNO` | Diaframma dedotto | Impulsi del motore |
|--:|--:|--:|--:|--:|--:|
| 0 | 27 | 5,0 | 116 | f/3,5 | 25904 |
| 1 | 31 | 5,5 | 121 | f/3,7 | 71444 |
| 2 | 37 | 6,7 | 135 | f/4,1 | 107022 |
| 3 | 47 | 8,6 | 156 | f/4,7 | 144024 |
| 4 | 60 | 10,8 | 182 | f/5,5 | 179602 |
| 5 | 74 | 13,3 | 135 | f/4,1 | 216603 |
| 6 | 88 | 15,9 | 152 | f/4,6 | 253604 |
| 7 | 100 | 18,1 | 167 | f/5,1 | 289182 |
| 8 | 111 | 20,1 | 181 | f/5,5 | 326184 |
| 9 | 118 | 21,3 | 190 | f/5,8 | 361762 |
| 10 | 125 | 21,8 | 194 | f/5,9 | 401609 |

- Il diaframma è **dedotto** dividendo `T_FNO` per 33: i due estremi diventano 3,5 e 5,9. La scala non è scritta nel codice.
- Il salto fra i livelli 4 e 5 è reale nei dati. Il motivo non lo so. Potrebbe essere un cambio di apertura del diaframma.
- L'unità degli "impulsi" non è chiara: i controlli sul motore usano numeri molto più piccoli (centinaia).

### Motore

Motore in corrente continua con due uscite a impulsi (156.250 Hz): 4.4 per il tele e 4.5 per il grandangolo. `Uniform_Driving` (`800678d0`) corregge la potenza fra 15 e 63 per tenere costante la velocità. Un sensore sul piedino 0.0 indica la posizione di riposo; uno su 0.1 conta gli impulsi. Il gioco meccanico viene compensato a ogni cambio di verso: viene dalla taratura (`0x2f9`) se `0x198` vale `0xaa`, altrimenti vale −50.

### Apertura, chiusura ed errori

`CHK_Zoom_Error` (`80067240`) controlla il motore ogni 5 ms.

| Situazione | Reazione |
|---|---|
| Fermo per 10 controlli all'apertura | Richiude il fuoco e riprova |
| Fermo per 100 controlli (0,5 s) all'apertura | Chiude lo zoom e dà errore |
| Fermo durante l'uso | A 10 inverte, a 20 riprova, a 120 dà errore |
| Fermo per 100 controlli in chiusura | Errore |
| 826 impulsi senza vedere il sensore di riposo | Errore |

In caso di errore il codice simula la pressione del tasto di spegnimento.

L'obiettivo si apre molto presto, in un thread avviato da `InitPreBootProc1` (`80003430`). Si apre solo se la macchina parte in un modo di scatto, con il tasto di accensione, senza richiesta di aggiornamento e con `TEST_TP1` basso.

### Video

`Af_GetMinZoomLevel` (`80064d6c`) limita il grandangolo quando il modo è `0x18` (video):

| Impostazione 9 | Livello minimo | Focale |
|---|--:|--:|
| 0 o 1 (dedotto: HD 1280×720) | 1 | 31 mm |
| 2 o 3 (dedotto: formati piccoli 4:3) | 3 | 47 mm |

Per i valori 2 e 3 il motivo è nel nome della funzione che restituisce il livello, `…EscapingLDC`: serve a evitare la correzione della distorsione.

Il collegamento con l'HD è dedotto da `InitDZoomStep` (`8005651c`), che per i valori 0 e 1 prepara una finestra di 1280×720.

### Zoom digitale

- 40 passi in foto, 20 in video.
- Lavora ritagliando il sensore: da 4000×3000 a 816×612, cioè **fino a 4,9×** (`DZoomStep_12M_NormalSize`, `80055268`).
- La finestra dello schermo viene ritagliata in parallelo, da 1332×250 a 276×52. Al massimo ingrandimento l'anteprima ha quindi pochi dati reali.
- Tabelle diverse per i formati larghi e per il formato 3:2 (impostazione `0x2a`).
- È bloccato in alcuni modi, con area volti o inseguimento, e durante il riconoscimento delle persone (`GetDZoomDisableFlag`).

---

## 3. Stabilizzatore ottico

### Collegamento

Due fili I2C comandati dal programma: 9.0 dati, 9.1 clock. Indirizzo **`0x24` a 7 bit** (`0x48` scrittura, `0x49` lettura). Sullo stesso bus c'è una memoria EEPROM a `0x50`. Il piedino 6.13 dà corrente, 6.14 sceglie fra uso normale (1) e scrittura del firmware (0), 6.15 è il reset.

Ogni comando ha 16 bit, con il byte alto prima, più un byte di controllo. Tutto passa da `OIS_Run_Cmd` (`8005b1c0`).

### Comandi

| Comando | Significato |
|---|---|
| `0x0010` | Ferma il centraggio |
| `0x0011` | Torna al centro (attesa fino a 600 ms) |
| `0x0311`, `0x0411` | Altri ritorni al centro (50 e 40 ms) |
| `(zoom<<8) \| 0x0012` | Attiva per foto |
| `(zoom<<8) \| 0x1012` | Attiva per video |
| `0x009c` | Limita il giroscopio, allo scatto pieno |
| `0x1498` | "HPS", 80 ms, prima dello scatto |
| `0x3022` | Controllo del sistema; risposta corretta `0x3f` |
| `0x3090` | Centraggio di fabbrica, 30 s |
| `0x3091` | Usato all'avvio |
| `0x1153`, `0x1154`, `0x1158`, `0x1159` | Letture dei sensori di posizione |
| `0x0070` | Versione del firmware |
| `0x20a3` | Scrive un registro interno |
| `0x2050` | Segna la produzione |

Risposte: `0xa1` e `0xa2` centraggio riuscito, 0 nessuna risposta.

### Avvio

`OIS_Init` (`8005c090`) dà corrente, attende 70 ms, poi 5 ms, poi 100 ms di reset. Se il chip non risponde riavvia una volta e poi rinuncia. Lo stato finisce in `sSysSet+0xbc`: 1 a posto, 2 errore. In certi casi di errore lo stabilizzatore viene spento.

### Quando lavora

`IsOISEnbledShutterSpeed` (`8005c2e4`) lo attiva in foto solo per una fascia di tempi. Con la conversione dedotta (sedicesimi APEX) la fascia va da circa 0,8 s a:

- circa 1/54 s in grandangolo;
- circa 1/215 s in tele.

Non lavora con autoscatto, con batteria sotto il livello 2 o con impostazione `0x83` diversa da 0 (dedotto: raffica e simili).

**In pratica (dedotto):** nelle pose oltre un secondo è spento, quindi serve il treppiede.

### Firmware separato

`OIS_Download` (`8005c7d8`) legge `i:\C_IELOIS.HEX` e manda 32.768 byte al chip. Le strade che ci arrivano sono:

1. `Init_HmCreate` e `HCE_OnCreate`: solo se `TEST_TP1` è alto **e** il file è sulla scheda.
2. Il menu di fabbrica (`PM_OIS_Download`).
3. L'aggiornamento con `FWUP.TXT` e riga `upgrade ois`.

**Pericoloso:** un file sbagliato può rendere inutilizzabile lo stabilizzatore. Nessuna di queste strade va provata.

### Taratura

Procedure di fabbrica con file `COLUMBUS_IEL_OIS_CENTERING.CSV`, `_EEP.CSV`, `_READ_HALLCENTER.CSV` e `_SYS_CHECK.CSV`. I valori di centro finiscono nella EEPROM.

---

## 4. Volti, sorriso e occhi chiusi

Ci sono **due librerie diverse**.

### SDIC: anteprima, sorriso, occhi

| Voce | Valore |
|---|---|
| Volti gestiti | 9 posti azzerati in `sdic_fd_where_FD`; **massimo 9, dedotto** |
| Immagine di lavoro | larga 360 punti |
| Rotazioni cercate | 0°, ±30°, ±60°, ±90°, a turno, se non trova volti |
| Inseguimento | 15 quadri, poi nuova ricerca |
| Volto minimo per sorriso e occhi | più di 24 punti |
| Volto principale | punteggio che combina dimensione e vicinanza al centro (`SelectMainFace`) |

**Sorriso** (`SDIC_SmileDetection`, `803849bc`): una rete neurale dà sì o no a ogni quadro. Il codice conta i sì negli ultimi 5 quadri e ne ricava un punteggio. Lo scatto parte sopra 50, quindi con **almeno 3 quadri su 5** (dedotto).

**Occhi chiusi** (`SDIC_BlinkDetection`, `80383864`): una rete neurale guarda un ritaglio di 13×9 punti. Il secondo occhio viene specchiato e passa dalla stessa rete. Il volto prende 100 **solo se la rete risponde sì per entrambi gli occhi**. Quindi un occhio solo chiuso non dovrebbe far scattare l'avviso (dedotto, se "sì" vuol dire "chiuso").

Modi di `FD_SetMode` (`80719644`): 0 e 6 spento, 1 volti, 2 autoscatto con volti, 3 sorriso, 4 occhi, 5 e 7 riconoscimento delle persone.

### Ola (Olaworks): riconoscere le persone

| Voce | Valore |
|---|---|
| Volti analizzati | fino a 10 |
| Persone riconosciute insieme in anteprima | 5 |
| Archivio | 500 schede |
| Volto minimo | 22 punti |
| Memoria riservata | 6 MB, più 13 MB per gli effetti |
| Versione del modulo effetti | 8.10.1 |

Distanza sotto 9200: stessa persona. Tra 9200 e 10701 serve un secondo giudizio. L'archivio sta in `I:\DCIM\frdb.db`, con `indexdb.db` e `previewdb.db`. Contiene dati biometrici dei volti: conviene ricordarlo prima di prestare la scheda.

---

## 5. Sensori, vibrazione, schermi e LED

### Accelerometro

Collegato con 3 fili: 4.7 selezione, 1.23 clock, 1.22 dati. Interruzioni su 11.4 e 11.5. I registri corrispondono alla famiglia **ADXL345/346** (dedotto: il nome non c'è).

| Funzione | Impostazione (scala dedotta) |
|---|---|
| Colpetto | 8 g, durata 50 ms |
| Doppio colpetto | attesa 40 ms, finestra 300 ms |
| Attività | 3 g |

Serve per l'orientamento delle foto e per i comandi a colpetto e a gesto. La taratura sta nelle impostazioni `0x32c`–`0x331`.

### Vibrazione

Libreria Immersion TouchSense. Piedino 6.10 per l'amplificatore, 4.1 per il segnale a 22.080 Hz. Intensità bassa, media e alta: 3000, 6000, 10000. Gli effetti hanno nomi come pressione, rilascio, finestra e cambio immagine.

### Schermo frontale

Due percorsi:

- **Schermo**: seriale su 6.7 (selezione), 1.0 (clock), 1.7 (dati); alimentazione 1.24, luce 1.25.
- **FPGA**, dedotta Actel/Microsemi ProASIC3 o IGLOO: seriale su 6.6, 1.12, 1.9; reset 0.9, alimentazione 1.26.

Dietro la FPGA c'è una memoria che deve rispondere `C2 20 16` (dedotto: Macronix da 32 Mbit). Contiene 85 immagini di sfondo, animazioni e icone. `FpgaBmpWrite` (`80748b80`) la **cancella tutta** e poi la riscrive dai file della scheda. Parte con `ANI_UPGRADE.TXT` o dal menu di fabbrica.

`dp_main` (`80751e88`) riprogramma la FPGA stessa. Da non provare.

### Tocco

I2C su 1.27 (dati) e 1.28 (clock), indirizzo **`0x48` a 7 bit**, segnale di tocco 1.1 (basso), reset o alimentazione 10.0. Le coordinate a 10 bit diventano 960×240 con la taratura `0xc1`–`0xd0`. Il chip viene rimesso in ordine ogni 100 letture. Modello: non so.

### LED e altri segnali

| Elemento | Piedino |
|---|---|
| Lampada AF e autoscatto | 4.6 |
| LED di funzione | 10.4 |
| Uscita di prova | 14.0 |

### Microcontrollore

Non ho trovato un microcontrollore separato. Tasti, batteria e orologio sono letti direttamente dal processore principale. Fuori da esso ci sono altri componenti programmabili: il chip dello stabilizzatore e la FPGA; anche il controllore del tocco ha una voce di aggiornamento (`upgrade tsp`).

---

## 6. Mappa hardware

### Componenti

| Componente | Collegamento | Modello |
|---|---|---|
| Processore | — | Zoran COACH 10 |
| Stabilizzatore | I2C 9.0/9.1, `0x24` | non so |
| EEPROM dello stabilizzatore | stesso bus, `0x50` | non so |
| Tocco | I2C 1.27/1.28, `0x48` | non so |
| Driver dei motori ("MDIC") | seriale a 16 bit 6.3/6.4/6.5 | non so |
| Accelerometro | seriale 4.7/1.23/1.22 | famiglia ADXL345/346, dedotto |
| FPGA frontale | seriale 6.6/1.12/1.9 e JTAG | Actel ProASIC3/IGLOO, dedotto |
| Memoria frontale | dietro la FPGA | ID `C2 20 16`, dedotto Macronix 32 Mbit |
| Schermo principale | seriale 14.1/1.31/10.3 | AUO se 3.16 = 0, Samsung SMD se 1 |
| CCD e generatore di tempi | seriale hardware (GSIU, canale 0) | non so |

Il bus I2C hardware del processore esiste, ma nelle chiamate che ho trovato è usato solo dai comandi di debug.

### Piedini

| Piedino | Uso |
|---|---|
| 0.0 | Zoom: sensore di riposo |
| 0.1 | Zoom: conteggio impulsi |
| 0.2 | **`TEST_TP1`**, punto di prova letto all'avvio; poi uscita di prova del fuoco |
| 0.7 | Fuoco: sensore di posizione |
| 0.9 | Reset FPGA |
| 1.0, 1.7, 6.7 | Schermo frontale: clock, dati, selezione |
| 1.1, 1.27, 1.28, 10.0 | Tocco |
| 1.2–1.5, 1.30 | Bus della scheda SD |
| 1.6 | Alimentazione della scheda |
| 1.9, 1.12, 6.6 | FPGA: dati, clock, selezione |
| 1.10 | Scheda inserita (basso) |
| 1.22, 1.23, 4.7 | Accelerometro |
| 1.24, 1.25, 1.26 | Alimentazione e luce dello schermo frontale; alimentazione FPGA |
| 1.29, 1.12, 6.2, 6.6, 1.9 | JTAG della FPGA: TRST, TCK, TMS, TDI, TDO |
| 1.11, 2.6–2.9, 0.8 | CCD: alimentazioni e controllo |
| 2.2, 2.22, 2.23 | Generatore di tempi: modo |
| 3.9, 3.15, 3.16, 6.12, 8.0 | Schermo principale |
| 14.1, 1.31, 10.3 | Schermo principale: linee seriali |
| 4.0 | Clock del driver dei motori, circa 5 MHz |
| 4.1, 6.10 | Vibrazione |
| 4.2, 4.3 | Tasti accensione e riproduzione (basso = premuto) |
| 4.4, 4.5 | Zoom: tele, grandangolo |
| 4.6 | Lampada AF |
| 5.0, 5.1 | Flash: controllo, carica completata |
| 6.1, 6.3, 6.4, 6.5 | Driver dei motori: abilitazione, selezione, clock, dati |
| 6.11 | Spegnimento |
| 6.13, 6.14, 6.15 | Stabilizzatore: corrente, modo, reset |
| 7.0, 7.1 | Seriale di debug (non so quale trasmette) |
| 7.2, 7.3 | Mezzo scatto e scatto pieno |
| 9.0, 9.1 | Stabilizzatore: dati, clock |
| 10.1, 10.2, 10.4 | Altoparlante, alimentazione, LED |
| 11.0, 11.2 | Interruzioni del motore del fuoco |
| 11.4, 11.5 | Interruzioni dell'accelerometro |
| 14.0 | Uscita di prova |
| 14.2 | Cavo TV (basso = collegato) |

Ingressi analogici: `0x4a` batteria, `0x4b` tensione usata per riconoscere un collegamento speciale (`0x52` ± 6), `0x4d` temperatura del sensore. I due tasti zoom condividono l'ingresso 2.

Motori interni al processore: 0 carica del flash, 2 otturatore meccanico, 3 luce dello schermo.

### Punto di prova `TEST_TP1`

`InitPreBootProc1` legge il piedino 0.2 e salva il valore in `S_info+0x24`. Una stampa del firmware lo chiama `S_info.TEST_TP1_status`. Se è alto:

- l'obiettivo non si apre all'accensione;
- il file `C_IELOIS.HEX`, se presente, viene scritto nello stabilizzatore;
- cambiano i percorsi di USB, scheda, riproduzione, tasti e spegnimento.

Dedotto: serve in fabbrica, con un contatto sulla scheda elettronica. Nell'uso normale dovrebbe essere basso. **Non va toccato.**

### Porta seriale di debug

| Voce | Valore |
|---|---|
| Piedini | 7.0 e 7.1 |
| Velocità | 115200 baud, 8 bit, nessuna parità, 1 stop |
| Configurazione | fissa: `HceGetMonitorType` (`80000cfc`) restituisce `0x29` |
| Stampe generali | spente (`DebugEnableAllPrints(0)`) |
| Protocollo comandi su seriale | spento (bit 2 a 0) |
| Console `MON>` | thread avviato, ma vedi sotto |

`HceMain` (`800869e8`) come prima istruzione mette `monitor_thread_flag` a 1. `MonitorMain` (`802fa9c8`) controlla quel segnale a ogni giro ed esce. Dedotto: se il thread è già in attesa di una riga, potrebbe eseguire **ancora un solo comando** prima di uscire. Alcuni messaggi diretti passano anche a stampe spente.

Non so dove siano i contatti sulla scheda elettronica, né la loro tensione.

---

## Correzioni alla wiki

1. **`controllo-remoto-usb.md`**, "Gli stessi comandi sono serviti anche dalla porta seriale interna": il codice c'è, ma in questa versione è spento. La configurazione fissa `0x29` ha il bit 2 a zero e `UartAgent` non serve comandi.
2. **`architettura.md`**, riga `UartAgent`: aggiungere che dipende da quel bit.
3. **`comandi-monitor.md`**: aggiungere che `MonitorMain` si chiude quando parte `HceMain`. La console seriale non è quindi disponibile durante l'uso normale.
4. **`file-su-scheda.md`**, `default_BG.b18`: segnare **Attenzione**. `FpgaBmpWrite` cancella tutta la memoria dello schermo frontale.
5. **`file-su-scheda.md`**, `C_IELOIS.HEX`: è già segnato. Aggiungere `HCE_OnCreate` e la condizione `TEST_TP1` alto.
6. **`ottica/README.md`**: le funzioni `NAND_…` e `SubNand…` (da `8005cac0`) riguardano la memoria interna, non l'ottica. Vanno in un altro gruppo.
7. **`configurazione.md`**: si possono nominare 9 (formato video), `0x13` (lampada AF), `0x2f9` (gioco dello zoom), `0x32c`–`0x331` (accelerometro) e `0xc1`–`0xd0` (tocco).

## Domande aperte

- Perché `T_FNO` scende fra i livelli 4 e 5?
- Qual è l'unità degli impulsi in `T_ZOOM_PULS`?
- Quali sono i modelli di stabilizzatore, controllore del tocco e driver dei motori? Serve una foto della scheda elettronica o il manuale di servizio.
- Quale dei piedini 7.0 e 7.1 trasmette? Dove sono i contatti?
- La finestra di un comando sulla console seriale esiste davvero? Dipende dall'ordine di avvio dei thread.
- La rete degli occhi risponde "sì" per occhio chiuso? È dedotto dal nome.
- Quali scene corrispondono esattamente ai numeri interni del fuoco?

## Prove innocue da proporre

Bastano i comandi normali della macchina. Non serve alcun file sulla scheda.

1. **Diaframma**: in Programma, fare una foto a ogni passo di zoom con poca luce e leggere focale e diaframma nei dati EXIF. Conferma o smentisce la colonna dedotta.
2. **Grandangolo in video**: dallo stesso punto, confrontare l'inquadratura di una foto al grandangolo con un video HD e uno 640×480. Ci si aspettano circa 31 e 47 mm.
3. **Soggetto più vicino**: due oggetti con contrasto simile, a 1 e 3 m, fuoco multipunto. Dovrebbe vincere il più vicino.
4. **Zoom digitale**: a zoom digitale massimo il ritaglio dovrebbe essere 4,9×.
5. **Occhi chiusi**: una foto con un occhio chiuso e una con due. L'avviso è atteso solo nella seconda.
6. **Fuoco al buio**: con contrasto quasi nullo, controllare se il fuoco finisce a circa 2 m.
