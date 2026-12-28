# Esposizione, flash, scatto e scene

Studio del firmware globale 1008241. Studio iniziale, dalla sola lettura del codice. Le prove successive, ISO 6400 compreso, sono in [prove-usb.md](prove-usb.md) e [firmware-custom](../../firmware-custom/README.md).

Come leggere i segni:

- **[C]** visto nel codice o nei dati grezzi.
- **[D]** dedotto: spiegazione probabile, non dimostrata.
- **[?]** non lo so.

Gli indirizzi sono esadecimali. Le funzioni si leggono con `analisi/strumenti/show.py`.

## In breve

1. Il diaframma ha **solo due posizioni**: aperto e chiuso. Tutto il resto lo fanno tempo e ISO.
2. **ISO 6400 è previsto dal codice ma manca dal menu**, che si ferma a 3200.
3. Dentro l'AE ci sono i modi **priorità diaframma, priorità tempi e Manuale**, completi. Nessun modo della macchina li richiama.
4. Il Manuale vero esiste anche come comando di fabbrica (`set_capture_var` + `fixvar_capture_on`).
5. Il modo Notte ha già una voce di menu per i tempi lunghi ("Long Time Shutter"): da 1 a 16 secondi, con scelta del diaframma.
6. La modalità antimosso usa **una sola foto**, filtrata. Non unisce due scatti.
7. Quasi tutti i file `ae….txt` servono alla fabbrica. Uno è utile e poco invasivo: `aeprogramline.txt` scrive sulla scheda le curve di esposizione del modo attivo.

---

## 1. Esposizione automatica

### 1.1 Unità di misura [C]

Il codice usa sedicesimi di stop.

| Grandezza | Formula | Esempi |
|---|---|---|
| Tempo (Tv) | secondi = 2^(−Tv/16) | 48 = 1/8, 64 = 1/16, 88 = 1/45, 176 = 1/2000, −64 = 16 s |
| ISO (Sv) | ISO = 100 × 2^((Sv−80)/16) | 75 = 80, 80 = 100, 96 = 200, 112 = 400, 128 = 800, 175 = 6100 circa, chiamato 6400 |
| Diaframma (Av) | Av = 32 × log2(f) | 59 = f/3,6; 102 = f/9,1 |
| Esposizione | EV = Av + Tv − Sv + 80 | |

### 1.2 Diaframma e zoom

`AeAvInfo` (80007220) contiene due valori, 59 e 102 [C]. La tabella `AeZoomInfo` (801dbaa0) ha 11 passi di zoom con 11 numeri ciascuno [C]. Il significato delle colonne è [D].

| Passo | Focale mm | Equivalente | f aperto | f chiuso | Tempo minimo a mano libera (Tv) |
|--:|--:|--:|--:|--:|---|
| 0 | 4,9 | 27 | 3,5 | 9,1 | 88 = 1/45 |
| 1 | 5,3 | 30 | 3,7 | 9,5 | 89 |
| 2 | 6,5 | 36 | 4,1 | 10,6 | 90 |
| 3 | 8,3 | 46 | 4,7 | 12,3 | 92 |
| 4 | 10,4 | 58 | 5,5 | 14,3 | 94 |
| 5 | 13,7 | 76 | 4,4 | 10,7 | 96 = 1/64 |
| 6 | 16,3 | 91 | 4,9 | 12,0 | 97 |
| 7 | 18,7 | 103 | 5,4 | 13,2 | 98 |
| 8 | 20,7 | 115 | 5,7 | 14,3 | 99 |
| 9 | 22,0 | 122 | 5,8 | 15,0 | 99 |
| 10 | 22,5 | 125 | 5,9 | 15,3 | 99 = 1/73 |

Al passo 5 il numero f torna più basso: da lì in poi l'apertura "aperta" è fisicamente diversa [D, dalla prima colonna della tabella, che passa da 1 a 0].

### 1.3 Misurazione

- L'immagine è divisa in **17 × 13 = 221 zone** [C].
- La scelta è la voce di configurazione `0x2c`: 0 multi, 1 spot, 2 centro [C].
- La funzione principale è `AeGetDeltaEVMain` (801eae6c).

| Tipo | Come funziona [C] | Obiettivo (scala log, 100 = 1 stop) |
|---|---|--:|
| Multi | 23 gruppi di zone. Cerca il soggetto fra 13 posizioni e sceglie fra 4 livelli di peso centrale, secondo luce e contrasto | 780 |
| Centro | 4 fasce con pesi 16, 9, 4 e 1 | 780 |
| Spot | 6 campioni a croce al centro; il centro vale doppio | 785 |
| Volto | Corregge fino a circa +1,7 / −0,7 stop, con una zona morta | 750 |

Alcuni modi ignorano la scelta dell'utente:

| Modo | Misurazione | Correzione fissa |
|---|---|---|
| Notte, Portrait, Children, CloseUp, Dawn, Fireworks, Sunset | Multi | nessuna |
| Backlight, Beach & Snow | Multi | circa 0,3 stop più chiara |
| Landscape | Multi | circa 0,3 stop più scura |
| Text | Centro | circa 0,3 stop più chiara |
| Smart Auto | Multi | secondo la scena |

Il verso "più chiara / più scura" è [D].

### 1.4 Linee di programma

Ogni linea dice quali valori usare passando dal buio alla luce. Fra un punto e l'altro la macchina interpola. I valori sono letti dai dati grezzi [C].

**Auto** (`PL_Capt_Auto` 801db9bc) e **Smart Auto** (801db978):

| Diaframma | Tempo | ISO |
|---|---|--:|
| aperto | 1/8 | 800 |
| aperto | 1/8 | 400 |
| aperto | 1/16 | 400 |
| aperto | 1/16 | 200 |
| aperto | 1/45 (limite a mano libera) | 200 |
| aperto | 1/45 | 80 |
| aperto | 1/790 | 80 |
| chiuso | 1/2000 | 80 |

Le altre linee differiscono soprattutto al buio:

| Linea | Indirizzo | Estremo al buio | ISO automatico massimo |
|---|---|---|--:|
| Program | 801dba34 | 1 s | 400 |
| Portrait | 801db8f4 | 1 s | 400 |
| Beauty | 801dba00 | 1 s | 200 |
| Antimosso (ASR) | 801db8c8 | 1/8; tiene ISO 800 fino a 1/45 | 800 |
| Notte | 801db954 | 8 s | 80 |
| Fuochi | 801db8bc | sempre 2 s, diaframma chiuso | 100 |

Conseguenza pratica: **in Program l'ISO automatico non supera 400**, ma il tempo può arrivare a 1 secondo. In Auto succede il contrario.

### 1.5 Quale linea usa ogni modo [C]

`AeCalcCaptureMain` (801f11d0) sceglie dal numero di modo AE. `AeAeGetSceneMode` (801c54f4) traduce la scena in quel numero.

| Modo macchina | Modo AE | Linea |
|---|--:|---|
| Easy, Angle, Selfshot | 0 | Auto |
| Program, Guide | 1 | Program |
| *Priorità diaframma* | 2 | Program — **irraggiungibile** |
| *Priorità tempi* | 3 | Program — **irraggiungibile** |
| *Manuale* | 4 | Manuale — **irraggiungibile** |
| Shake Free | 5 | ASR |
| Notte | 6 | Notte |
| Notte con diaframma scelto | 7 | LT |
| Notte con tempo scelto | 8 | LT |
| Notte con tutti e due | 9 | LT manuale |
| Portrait, Children, CloseUp | 10, 13, 14 | Portrait |
| Backlight, Beach & Snow, Dawn, Landscape, Sunset, Text | 11, 12, 15, 17, 18, 19 | Program |
| Fireworks | 16 | Fuochi |
| Video | 20 | Movie |
| Beauty | 21 | Beauty |
| Smart Auto | 22 | Smart Auto, con regole per scena |

Ho controllato tutte le 26 chiamate a `AeSetSystemSceneMode` (80087de8): nessuna passa 16, 17 o 18, cioè le scene che portano ai modi 2, 3 e 4.

### 1.6 Regole che si aggiungono alla linea

- **Buio** [C]: Auto e Smart Auto scuriscono la foto fino a 1 stop; Notte fino a 1,5 stop. È voluto: la scena notturna resta notturna [D].
- **Avviso mosso** [C]: compare se il tempo è più lungo del limite a mano libera.
- **Raffica e bracketing** [C]: tempo mai più lungo di 1/4 s.
- **Soggetto in movimento** (`AeReCalcTvSvByMotion` 801c069c) [C]: solo in Smart Auto e senza flash. Alza insieme tempo e ISO, entro 1/2000 e l'ISO massimo della linea. Non agisce nelle scene notturne.
- **Recupero digitale** (`AePostProcess`) [C]: dopo lo scatto misura la foto e, se è scura, la schiarisce al massimo di 0,37 stop (guadagno da 128 a 165 su 128). Con il flash il guadagno resta neutro.
- **Limite di guadagno del sensore** (`AeSetCaptureGain`) [C]: 127. ISO 6400 arriva a circa 112, quindi ci sta.

### 1.7 ISO

La voce `0x27` accetta valori da 0 a 8 [C].

| Valore | Sv | ISO | Nel menu |
|--:|--:|--:|---|
| 0 | — | Auto | sì |
| 1 | 75 | 80 | sì |
| 2 | 80 | 100 | sì |
| 3 | 96 | 200 | sì |
| 4 | 112 | 400 | sì |
| 5 | 128 | 800 | sì |
| 6 | 143 | 1600 | sì |
| 7 | 159 | 3200 | sì |
| 8 | 175 | 6400 | **no** |

- L'ISO scelto vale **solo in Program**: `LoadSystemSet` (8073acec) mette Auto in tutti gli altri modi.
- Con Motion Capture torna Auto. Con ACB attivo sono ammessi solo Auto, 80 e 100 (`UI_Check_ISO`).

### 1.8 Compensazione

13 passi, da −2 a +2 stop, a terzi di stop [C].

---

## 2. Flash

### 2.1 Modalità [C]

| Valore utente | Nome | Comportamento |
|--:|---|---|
| 0 | Spento | mai |
| 1 | Auto | parte se la luce è sotto il limite a mano libera |
| 2 | Occhi rossi | come Auto |
| 3 | Fill-in | sempre |
| 4 | Slow sync | come Auto, ma lascia il tempo lungo |
| 5 | Correzione occhi rossi | come Auto, più correzione software [D] |

La voce accetta anche 6 [C]; non ho trovato un significato [?].

La condizione di accensione è: EV < tempo a mano libera + Av − Sv + 80 (`AeCalcCaptureCommon` 801ef590).

Con il flash acceso:

- tempo mai più veloce di circa 1/724 (`TV_MAX_FL` = 152);
- ISO fra 80 e 200, prima dell'eventuale aumento finale;
- in macro: ISO 100 e diaframma chiuso sotto il passo di zoom 7;
- con raffica, bracketing o Motion Capture il flash è forzato spento.

### 2.2 Prelampo e potenza

1. `AeStoroboPreSet` (801c07d8) prepara ISO 400 e un tempo di almeno 1/45.
2. `AeSeqControlPreFlash` (801cf838) legge le statistiche **senza** lampo.
3. Parte un prelampo piccolo, codice 27, e la macchina rilegge le statistiche. La griglia è 31 × 25 = 775 zone.
4. `AeLimGorithm` (801ec280) scarta riflessi e zone anomale e sceglie la zona da usare.
5. `AeGetMainDuration` (801eddfc) calcola la potenza.

La formula [C]:

```
luce ambiente nello scatto = luce letta senza lampo × 2^((Tv prelampo − Tv scatto)/16)
codice = 35 × (obiettivo − ambiente) / aumento dovuto al prelampo
codice finale = codice − 45%   (13% × 35/10)
```

- Il codice va da 1 a **512**.
- Se 512 non basta, la macchina **alza l'ISO** fino a circa 640 (Sv 123). Con ISO fissato dall'utente non lo fa. In Notte lo fa solo con la modalità 5.

`AeFlashTable` (801dbc38) traduce il codice in durata. L'unità è probabilmente il microsecondo [D].

| Codice | 0 | 10 | 50 | 100 | 200 | 300 | 400 | 450 | 500 | 512 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Durata | 300 | 520 | 1050 | 1600 | 2760 | 4400 | 7500 | 10550 | 18680 | 36000 |

### 2.3 Sincronizzazione [C]

- Il prelampo ha un ritardo fisso: 350 o 685, secondo il modo del sensore.
- Il lampo principale usa un ritardo calcolato insieme alla chiusura dell'otturatore meccanico (`AeSetCaptureMShutterClose` → `AeGetCaptFixSubNum`).
- I due lampi passano da `AppSensorStrobeConfig` (messaggio `0x102c`). Il prelampo imposta anche il modo 2 con `AppSetStrobeMode`.
- Non c'è una voce per la sincronizzazione sulla seconda tendina.

### 2.4 Ricarica [C]

- `Flash_StartCharging` avvia un segnale a impulsi: 3 normalmente, 4 se la batteria è sotto il livello 4.
- Quando il condensatore è pieno arriva l'interrupt `FlashChargeDone`, che manda il messaggio `0x4200`.
- C'è un limite di attesa di 10.000, cioè 10 secondi [D]. Se la carica fallisce, il flash viene segnato come guasto (`sSysSet+0xd9`).
- Dopo una foto con flash `CaptureImageSingle` **aspetta la ricarica** prima di finire. È uno dei motivi della lentezza fra due foto [D].

---

## 3. Dal mezzo scatto al file

### 3.1 Mezzo scatto — thread `HceMain` [C]

`Capture_Shutter1` (controlli) → `Capture_Shutter1_APart`:

1. stabilizzatore pronto e bianco bloccato (`AwbSetPreviewLock`);
2. `AeS1P1` (801bfda0): aspetta che la luce sia stabile, congela la misura, muove il diaframma;
3. `Af_Control_Main`: messa a fuoco, saltata se l'AF continuo è già valido;
4. `AeS1P2` (801c00e0): calcolo finale di tempo, ISO e flash, poi guadagno, otturatore elettronico, gamma e correzione dei bordi;
5. in Smart Auto: scena definitiva (`SmartAuto_SetScene_OnSh1`).

`AeS1P2` è il punto in cui l'esposizione dello scatto diventa definitiva.

### 3.2 Scatto completo — thread `HceMain` [C]

`Capture_Shutter2`:

1. suono, autoscatto (8 + 2 secondi, oppure 2), scritte sullo schermo;
2. in Smart Auto: controllo di treppiede e movimento, con eventuale tempo più veloce;
3. `CaptureImage` → `CaptureImage_Interface`, che sceglie il percorso:

| ShootMode | Funzione |
|--:|---|
| 0 | `CaptureImageSingle` |
| 1 | `CaptureImageContinuous` |
| 2 | Motion Capture |
| 3 | `CaptureImageMultiple(0)`, bracketing |
| altro | non scatta nulla |

`CaptureImageSingle` fa il prelampo, poi `I43_SetMode(0x50)`. Se serve la sottrazione del nero usa `0x53`.

### 3.3 I modi che si vedono durante lo scatto [C]

| Messaggio `0x800` | Significato |
|---|---|
| `0x50` | esposizione e lettura del sensore |
| `0x60` | lettura in raffica |
| `0x80` | sensore finito, elaborazione in corso |
| `0x40` | di nuovo in anteprima |

### 3.4 Lavoro in parallelo [C]

```
HceMain        I43_SetMode(0x50)
StillCaptMain  StillCaptureMain → StillCaptureFrame
                 legge i dati grezzi del sensore
                 se serve, scatta la foto nera e la sottrae
                 → messaggio 0x1006 "dati grezzi pronti"
StillServer    StillOnRawReady → 0x1014
FileCreator    CaptureOnFileCreate
                 → HceCaptureDramManipulation (dati grezzi)
                 → StillCaptureImageProcess (colore)
                 → messaggio 0x1044
StillServer    StillOnYuvReady → 0x1042
FileCompressor CaptureOnImageCompress
                 → HceCaptureYUVManipulation (immagine a colori)
                 → StillCreateFile: JPEG, miniature, EXIF
Store          StillStoreMain → StoreOnSave: scrive sulla scheda
```

`HceCaptureDramManipulation` (806ffc5c) lavora in quest'ordine: fine stabilizzazione, righe verticali, bianco, antimosso, esposizione, regolazioni immagine.

### 3.5 Tempi

- I tempi reali **non si ricavano** dal codice, tranne le attese fisse.
- Attese fisse [C]: 400 ms dopo ogni foto in Shake Free o quando resta meno di 2 foto; 300 ms a fine raffica; 1 secondo a fine Motion Capture.
- Revisione dell'immagine (voce `0x17`) [C]: 0, 500, 1000 o 3000 ms.
- Il codice segna decine di punti con `TimingMark`, gruppo `0x10000`. Il comando `timing` del monitor può mostrarli.

---

## 4. Smart Auto e scene

### 4.1 Elenco delle scene

I nomi vengono dalle funzioni che impostano il numero [C]. Il passaggio alla numerazione AE è in `AeGetADSSceneMode` (801c60b8).

| N. | Scena | Condizioni principali [C] | Numero AE |
|--:|---|---|--:|
| 0 | nessuna | — | 0 |
| 1 | ritratto | volto, probabilità ≥ 70 | 1 |
| 2 | notte | ≥ 95, senza volto, flash spento | 2 |
| 3 | ritratto notturno | ≥ 70 | 3 |
| 4 | controluce | ≥ 70 | 5 |
| 5 | ritratto in controluce | ≥ 70 | 6 |
| 6 | macro | lo dice l'autofocus | 7 |
| 7 | bianco | almeno 40% di zone quasi senza colore (saturazione ≤ 7) | 8 |
| 8 | paesaggio | molta luce: Lv oltre circa 11 | 9 |
| 9 | testo | macro, probabilità > 50 | 10 |
| 10 | tramonto | tinta 1–59, luce e contrasto, probabilità ≥ 50 | 11 |
| 11 | cielo azzurro | tinta 191–249 su oltre il 20%, Lv oltre circa 13,5 | 12 |
| 12 | ritratto ravvicinato | macro con volto, o volto grande fra 160 e 288 | 13 |
| 13 | verde naturale | tinta 60–140 su almeno il 40% | 14 |
| 14 | macro a colori | macro con almeno il 60% di zone colorate | 15 |
| 15 | non trovata | mai assegnata nelle parti lette | 0 |
| 16 | treppiede | aggiunta alle scene 2 e 3 | 16 |
| 17 | movimento | aggiunta alle altre scene | 17 |

Le soglie delle scene da 1 a 5 sono in `STW_AE_Scene_Get_TuningParam` (801d17f4). Quelle delle altre sono in `ADS_GetDetectTuningParam` (801d1e50), ma alcune funzioni usano numeri fissi. Per uscire da una scena servono valori più bassi (30–40), così l'icona non lampeggia.

### 4.2 Ordine delle decisioni [C]

`ADS_DetectPreviewMain` (808a159c):

1. parte dalla scena vista dall'esposizione (volto, notte, controluce);
2. se nessuna: bianco → tramonto → paesaggio → cielo azzurro → verde;
3. cielo azzurro e verde si cercano **solo dopo** aver riconosciuto un paesaggio;
4. se macro: testo, poi colore;
5. se controluce: può diventare tramonto;
6. se ritratto: può diventare ritratto ravvicinato;
7. infine treppiede (scene notturne) o movimento (le altre).

L'icona cambia solo dopo circa 8 controlli uguali. Per il treppiede ne servono circa 5.

- **Treppiede** (`ADS_TripodDetect2` 808a467c) [C]: confronta blocchi di due immagini. Se la maggioranza non si è spostata, conferma dopo 20 fotogrammi.
- **Movimento** [C]: confronta due immagini piccole. In anteprima servono almeno 8 conferme su 10; allo scatto rifà il conto con soglia più bassa e propone un tempo.

### 4.3 Cosa cambia per ogni scena in Smart Auto [C]

| Scena | Effetto sull'esposizione |
|---|---|
| notte | si riconosce solo se l'utente ha spento il flash; con treppiede fino a 8 s e circa ISO 160 richiesti, poi guadagno ridotto di 1 stop con limite a ISO 80 |
| ritratto notturno | flash slow, tempo minimo 1/16; con treppiede fino a 1 s |
| ritratto in controluce | flash fill-in |
| macro, macro a colori | accetta tempi 1,5 stop più lenti |
| testo | mezzo stop più chiara, flash spento |
| ritratto ravvicinato | flash spento, almeno 1/16, ISO massimo 400 |
| altre | flash auto |

Il flash spento dall'utente vince sempre. Macro, testo, ritratto ravvicinato e macro a colori usano il fuoco macro.

### 4.4 Cosa cambia ogni modo scena manuale [C]

Da `LoadSystemSet` (8073acec) e dalla linea di programma.

| Modo | Flash iniziale | Fuoco | Nitidezza | Altro |
|---|---|---|--:|---|
| Notte (`08`) | voce `0x35` | normale | 2 | fino a 8 s, menu tempi lunghi |
| Portrait (`09`) | voce `0x7c` | normale | 2 | rilevamento volti |
| Children (`0a`) | voce `0x7f` | normale | 2 | volti, raffica consentita |
| Landscape (`0b`) | spento | normale | 3 | 0,3 stop più scura |
| Close-up (`0c`) | spento | valore 2 | 2 | |
| Text (`0d`) | spento | valore 1 | 2 | misurazione centrale |
| Sunset (`0e`) | spento | normale | 3 | |
| Dawn (`0f`) | spento | normale | 3 | |
| Backlight (`10`) | fill-in | normale | 2 | 0,3 stop più chiara |
| Fireworks (`11`) | spento | normale | 3 | 2 s, diaframma chiuso |
| Beach & Snow (`12`) | auto | normale | 2 | 0,3 stop più chiara |

I modi `0b`–`15` con flash "spento" lo impostano nel codice, senza leggere una voce salvata. Il Photo Styler funziona solo in Easy, Program, Shake Free, Smart Auto, Portrait, Landscape, Close-up e Video.

---

## 5. Raffica, bracketing, posa lunga, antimosso

### Raffica [C]

- Lunghezza: tutte le foto che restano sulla scheda. Ritardo impostato a 200 (`gCaptureDelay`), in millisecondi [D].
- La prima foto fissa il bianco (`AwbSetFirstShotOnContinuous`). Niente flash.
- Se la macchina rileva occhi chiusi fa da sola una raffica di 2 foto (`CaptureImageMultiple(1)`).

### Motion Capture [C]

Immagini 640 × 480, modo `0xa3`. Servono almeno 6 foto libere.

### Bracketing [C]

Tre foto separate: normale, **mezzo stop più scura**, **mezzo stop più chiara**. L'ampiezza è fissa: `AeGetAEB_WIDTH` (801f08f8) restituisce sempre 8, cioè 0,5 stop. Per allargarla **non basta cambiare quella funzione**: la usa solo la correzione finale (`AePostProcess`). Lo spostamento vero è scritto a parte, +8 e −8, in `AeCalcCaptureCommon` (801ef590): vanno cambiati tutti e tre i numeri. Fra una foto e l'altra ricalcola tutto con `AeS1P2`.

### Posa lunga [C]

- La scelta sta nel menu del modo **Notte** (voce `0x1f` del menu, `process_night_lt` 807a8904).
- Tempo, voce `0x58`: Auto, 1 – 1,4 – 2 – 2,8 – 4 – 5,7 – 8 – 11 – 16 secondi.
- Diaframma, voce `0x59`: Auto, aperto, chiuso.
- Con tempi oltre 1/4 s la macchina scatta una seconda foto nera e la sottrae. L'attesa quindi raddoppia circa [D].
- La foto nera scatta anche a sensore caldo con ISO oltre 800 circa.

### Antimosso (Shake Free) [C]

- **Una sola esposizione.** Non ho trovato una seconda foto da unire.
- La linea ASR tiene ISO 800 per usare tempi più brevi.
- Con ISO oltre 400 `AD_SWDIS_Main` (8071b5d4) passa un filtro sui dati grezzi: una media locale dove il contrasto è basso, lasciando intatti i bordi.
- Sotto o uguale a ISO 400 il filtro non parte.

---

## 6. File di debug `ae….txt`

`AeDebugInit` (801cec08) controlla i file **una volta sola**, al centesimo fotogramma di anteprima dopo l'accensione. Conta solo che il file esista; fa eccezione `aelsctest.txt`, di cui legge il contenuto. **Senza `aedebug.txt` tutti gli altri sono ignorati.** Da solo `aedebug.txt` accende soltanto un interruttore.

### Mostrano o scrivono informazioni

| File | Cosa fa |
|---|---|
| `aeshowyrgb.txt` | scrive valori di luce e colore sullo schermo |
| `aeprogramline.txt` | a mezzo scatto salva le curve di esposizione in un file `.prl` |
| `aeprogramline1.txt` | come sopra, e disegna le curve sullo schermo |
| `aegetflashtime.txt` | registra i tempi della sequenza flash |
| `aelogwrite.txt` | scrive una riga in `aedebuglog.txt`. Nient'altro usa quel registro |
| `aegetlscbin.txt` | copia `LSCLUT0–9.BIN` dalla memoria interna alla scheda |
| `aegetdefectbin.txt` | copia sulla scheda le mappe dei pixel difettosi |

Le due copie non cambiano la memoria interna, ma **sovrascrivono** i file con lo stesso nome sulla scheda. E lasciano sulla scheda nomi che non vanno mai lasciati lì.

### Cambiano la foto fino allo spegnimento [D]

Agiscono su variabili in memoria; non ho visto salvataggi.

| File | Cosa fa |
|---|---|
| `aelscoff.txt` | spegne la correzione dei bordi scuri |
| `aesuboff.txt` | spegne la sottrazione del nero |
| `aeblackshutter.txt` | chiude l'otturatore, ISO 100, flash spento: foto nere |
| `aelsctest.txt` | usa la tabella (`file`) e la percentuale (`percent`) scritte nel file |
| `aedefecttest.txt` | cambia a ogni foto la correzione dei pixel difettosi |

### Avviano procedure di fabbrica

| File | Cosa fa |
|---|---|
| `aeiso100.txt` | blocca l'esposizione e cerca il guadagno giusto con fino a 150 scatti |
| `aeiso100confirm.txt` | scatta con valori fissi |
| `aelinearity_gain_capt.txt`, `aelinearity_shutter_capt.txt` | serie di scatti e tabella `aelinaerity_result.csv` |
| `aelinearity_gain_live.txt`, `aelinearity_shutter_live.txt` | solo una scritta: `AeDebugS1P2` gestisce i valori 1 e 3, questi sono 2 e 4 |
| `aefindlscratio.txt`, `aefindlscratioAuto.txt` | prova le percentuali di correzione dei bordi; la seconda muove lo zoom |
| `aeflashtable.txt`, `aeconfirmtable.txt` | **almeno 150 lampi di fila**, poi spegne. Tolgono anche lo spegnimento automatico: può darsi che la modifica resti salvata [D] |

### Modifica la taratura

| File | Cosa fa |
|---|---|
| `aesetlscbin.txt` | copia `LSCLUT0–9.BIN` dalla scheda alla memoria interna, cancellando quelli originali |

**Non usare** `aesetlscbin.txt`, `aeflashtable.txt` e `aeconfirmtable.txt`. I lampi continui possono surriscaldare il flash.

### Il file `.prl` [C]

Il nome contiene modo, flash, zoom e ISO. Con lo zoom al minimo contiene tre blocchi da 2.601 byte: anteprima dal buio alla luce, anteprima dalla luce al buio, scatto. Ogni blocco ha 289 valori, un EV/16 per volta, in quest'ordine: diaframma, tempo, ISO (2 byte ciascuno), flash (1 byte), EV (2 byte).

---

## 7. Possibilità nascoste

| Cosa | Stato nel codice | Come ci si arriverebbe |
|---|---|---|
| ISO 6400 | config, AE, testi e guadagno lo prevedono [C] | scrivere 8 nella voce `0x27`; il menu non lo offre |
| Manuale completo | modo AE 4, con 31 tempi da 1/2000 a 16 s a mezzi stop [C] | scena 18: nessuno la imposta |
| Priorità diaframma e tempi | modi AE 2 e 3 [C] | scene 16 e 17: nessuno le imposta |
| Valori di scatto fissi | `AeAdjSetCaptureFixVar` (801c546c), applicato in `AeS1P2` [C] | comandi di fabbrica, vedi sotto |
| `HCE_Manual…`, Food, Restaurant, Fun | funzioni presenti, senza chiamanti [C] | — |
| Drive 4 e 5 | accettati dalla configurazione, ma `CaptureImage_Interface` non scatta [C] | inutili |
| Bracketing più ampio | valore fisso [C] | solo cambiando il firmware |

### I comandi di fabbrica per l'esposizione

`Cmd_AE` (8035739c) è chiamata da `PM_AE`, l'interprete degli script di fabbrica [C]. I nomi trovati nel firmware sono:

`lock`, `unlock`, `metering`, `iso`, `evc`, `preview_gain`, `preview_fnum`, `preview_s_speed`, `capture_iris`, `s_open`, `s_close`, `aeconverge`, `fixvar_capture_on`, `set_capture_var`, `fixvar_capture_off`, `lsconoff`.

- `set_capture_var` prende tre numeri esadecimali: **diaframma, tempo, ISO**, nelle unità del punto 1.1.
- `fixvar_capture_on` li applica a ogni scatto.
- `iso` chiama `SetISO` senza controllare il menu, quindi accetta anche 8.

È la strada più diretta verso un'esposizione manuale. Però gli script passano da `adjust6.txt`, `COLUMBUS_IEL_DAT2.TXT` o `COLUMBUS_IEL_ADJ.TXT`, che portano nella **modalità di prova di fabbrica** (`26`). Lì altri comandi formattano, cancellano e cambiano la taratura. **Non va provato** finché non si conosce l'intero percorso.

### Idee per impostazioni personali

1. **Subito, senza modifiche:** Program con ISO fisso; Notte con tempo e diaframma scelti; compensazione negativa per i colori pieni.
2. **Con una modifica in memoria** (da studiare con chi segue l'USB): voce ISO a 8, oppure le linee di programma. Sono piccole: quella di Auto è 32 byte circa.
3. **Più ambizioso:** far passare la scena 18 al posto di un'altra per aprire il Manuale.

---

## Correzioni alla wiki

1. **`wiki/file-su-scheda.md`**, avvisi da rivedere:
   - `aeconfirmtable.txt` non ha l'avviso, ma fa partire almeno 150 lampi: **serve "Attenzione"**.
   - `aeiso100.txt`, `aeiso100confirm.txt` e `aelinearity_gain_capt.txt` non hanno l'avviso, ma avviano serie di scatti automatici.
   - `aelinearity_shutter_live.txt` ha l'avviso ma mostra solo una scritta.
   - `aedebug.txt` da solo non cambia l'esposizione.
2. **`wiki/configurazione.md`**, significati mancanti:

| Voce | Significato |
|---|---|
| `0x17` | durata della revisione: 0, 0,5, 1, 3 s |
| `0x27` | ISO, 0–8 |
| `0x2a` / `0x2b` | dimensione / qualità della foto |
| `0x2c` | misurazione: multi, spot, centro |
| `0x34` / `0x35` | flash in Program / Notte |
| `0x58` / `0x59` | tempo / diaframma della posa lunga |
| `0x79`, `0x7c`, `0x7d`, `0x7f`, `0x8d`, `0x95` | flash in Smart Auto, Portrait, Easy, Children, Beauty, Angle |
| `0x83` / `0x94` | tipo di scatto / tipo di scatto in Children |

3. **`AeSystemLTShutterIndexToAV` e `AeSystemShutterIndexToAV`**: il nome originale dice "AV", ma restituiscono tempi (Tv).
4. **`wiki/scene/README.md`**: "stabilizzazione digitale" (`AD_SWDIS_…`) è in realtà un filtro del rumore su una sola foto.
5. **`firmware-note.md`**: `aedebug.txt` è obbligatorio per tutti gli altri file. Da aggiungere ai file da evitare: `aeflashtable.txt`, `aeconfirmtable.txt`.

---

## Domande aperte

- Quanto è pulita una foto a ISO 6400? Il codice non lo dice.
- Cosa mostra davvero il menu Notte: gli stessi passi della tabella?
- A cosa serve il valore 6 del flash?
- La scena 15 esiste? C'è codice per il colore magenta, ma non l'ho visto assegnare quel numero.
- Unità esatte di ritardi e durate del flash.
- Quanti lampi fa il modo occhi rossi? Non ho trovato una serie distinta.
- I comandi del monitor `aem` e `aecfg` agiscono sull'AE Samsung o solo su quello originale Zoran? Non li ho seguiti.

## Prove innocue da proporre

Bastano i menu normali e i dati EXIF:

1. **Program, ISO Auto, stanza buia, flash spento, treppiede.** Atteso: ISO massimo 400, tempo fino a 1 s.
2. **Stessa scena in Auto.** Atteso: ISO fino a 800, tempo non oltre 1/8, foto un po' più scura.
3. **Bracketing.** Atteso: tre foto, a mezzo stop di distanza.
4. **Notte, menu tempi lunghi, 16 s.** Atteso: circa 32 s totali per la foto nera.
5. **Fuochi d'artificio.** Atteso: sempre 2 s e ISO 100.
6. **Diaframma negli EXIF**, con molta e poca luce e zoom fermo. Atteso: solo due valori.

Prova facoltativa, un gradino sopra: una scheda **vuota**, con soli `aedebug.txt` e `aeprogramline.txt`. A mezzo scatto dovrebbe nascere un `.prl` con le curve reali, utile per controllare le tabelle di questo studio. Il codice scrive solo sulla scheda, ma è comunque una funzione di fabbrica: decide l'utente. Alla fine togliere i due file.
