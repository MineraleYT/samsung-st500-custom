# Colore, bianco, resa e RAW

Studio statico del firmware ST500 globale 1008241. Le prove successive sono indicate nel testo e in [prove-usb.md](prove-usb.md).

Ogni affermazione è marcata così:
- **[V]** visto nel codice o nei dati;
- **[D]** dedotto;
- **[?]** non so.

Per i punti decisivi (saturazione, scelta della curva, scrittura del RAW) ho controllato anche le istruzioni, non solo il codice ricostruito.

## In breve

1. Le foto usano le curve di tono **0, 3 e 4**. Le 8, 9 e 10 servono solo ad anteprima e video. La wiki va corretta.
2. La saturazione moltiplica solo Cb e Cr. A −2 vale 0,69, oppure 0,75 con flash o ISO alti. È coerente con il −27% misurato.
3. Il contrasto è una tabella sulla luminosità. A −2 dà 22→38, 47→73, 200→173: le misure erano 38, 73 e 174.
4. Con il flash acceso i preset di bianco e il Custom Set vengono **ignorati** nello scatto.
5. Il RAW è un file senza intestazione: probabilmente 4032×3024, 12 bit in 16, **big-endian**. [`raw_st500.py`](raw_st500.py) lo converte in DNG o TIFF; è provato solo su dati sintetici.
6. Lo stile **Retrò con contrasto −2** è già vicino al look anni '70, senza toccare il firmware. Dal codice, il contrasto si può impostare prima e poi scegliere lo stile.

## 1. Dal sensore alla JPEG

### Prima parte: dati grezzi, in memoria [V]

| Passo | Funzione | Cosa fa |
|--:|---|---|
| 1 | `SdiModeStill` | Legge il sensore in 6 campi da 504 righe |
| 2 | `CaptureSwapBufferEx` | Rimette le righe in ordine |
| 3 | `HcePreDpcManipulation`, `ApsDefPixFix` (8018fe78) | Corregge i pixel difettosi |
| 4 | `IPC_VertLineComp` | Corregge le righe verticali |
| 5 | `AwbDramManipulationCapture` | Calcola il bianco; sceglie matrici, saturazione e rinforzo |
| 6 | `ASRCaptureDramManipulation` | Antimosso |
| 7 | `AeDramManipulationCapture` (801cf700) | Carica la **curva di tono** dello scatto |
| 8 | `IPC_Setting` | Sceglie nitidezza e riduzione rumore; **salva il RAW**, se attivo |
| 9 | `StillCaptureImageProcess` | Sviluppa l'immagine |

I passi da 2 a 9 sono in `CaptureOnFileCreate`. Quelli da 4 a 8 stanno in `HceCaptureDramManipulation` (806ffc5c).

### Seconda parte: sviluppo

Il codice accende i filtri uno per uno. L'ordine dentro il circuito **non** si legge nel codice: quello qui sotto è dedotto.

| Ordine [D] | Filtro | Numero |
|--:|---|---|
| 1 | Livello del nero | `0x12` |
| 2 | Pixel, rumore e picchi sui dati grezzi | 1, 2, 3 |
| 3 | Guadagni del bianco | `0xb` |
| 4 | Ricostruzione dei colori (demosaico) | 0 |
| 5 | Matrice del sensore RGB→RGB | `0xe` |
| 6 | Curva di tono | `0xa` |
| 7 | Matrice RGB→YCbCr: stile, saturazione, tinta | `0xf` |
| 8 | Contrasto, sulla sola Y | 9 |
| 9 | Correzione **oppure** rinforzo dei colori | `0xc` / `0xd` |
| 10 | Nitidezza | `0x10` |
| 11 | Picchi, rumore YCbCr, soppressione colore | `0x15`, 200, 202 |
| 12 | Schiarita delle ombre (ZLight, ACB) | 203 |
| 13 | Distorsione dell'obiettivo (LDC), passaggio separato | 1001 |
| 14 | Compressione JPEG | — |

- Il contrasto agisce dopo la curva: le misure sulle foto concordano.
- La correzione dei bordi scuri (`0x13`) è spenta nello sviluppo della foto (`AwbInitial`) **[V]**. Durante la lettura del sensore si impostano però i parametri della lente (`SensorSetLscFieldParameters`). Probabilmente la correzione avviene lì, quindi anche nel RAW **[D]**.
- La LDC si usa solo nelle prime tre posizioni di zoom **[V]**.

Codici del modo: `0x40` anteprima, `0x50` foto, `0x90` riproduzione, `0xb0` video, `0xff` anteprima + foto + video.

## 2. Stili

### Nomi

I testi inglesi in `MultiLangaugaeSetEng` (80791f80), numeri `0x60`–`0x69`, elencano gli stili in quest'ordine **[V]**. L'abbinamento con i numeri 0–9 è dedotto dall'ordine e dal comportamento, che concordano in tutti i casi.

| N. | Testo interno | Menu | Curva foto | Curva anteprima e video | Tinta Cb / Cr | Saturazione | Altro |
|--:|---|---|--:|--:|---|---|---|
| 0 | Normal | Normale | 0 | 8 | 0 / 0 | menu | |
| 1 | Soft | Morbido | **3** | 9 | 0 / 0 | −1 | nitidezza dimezzata |
| 2 | Vivid | Vivace | 0 | 8 | 0 / 0 | +2 | |
| 3 | Forest | Foresta | **3** | 9 | −3 / −3 | +1 | rinforzo "Forest" |
| 4 | **Sepia** | Retrò | **3** | 9 | −9 / +14 | −2 | |
| 5 | Cool | Freddo | 0 | 8 | +12 / 0 | 0 | |
| 6 | Calm | Calmo | 0 | 8 | 0 / 0 | −1 | rinforzo "Calm" |
| 7 | Black & White | Classico | **4** | 10 | 0 / 0 | — | Cb = Cr = 0 |
| 8 | Negative | Negativo | 0 | 8 | 0 / 0 | menu | contrasto 5: Y invertita |
| 9 | Custom RGB | RGB | 0 | 8 | cursori | menu, riportata a 0 | |

- La curva viene ricaricata **a ogni scatto** da `AeSetGammaCapture` (801bcf64) **[V]**.
- In Beauty Shot la foto usa le curve 5, 6 o 7, secondo il livello del tono **[V]**.
- Il "trattamento proprio" di Morbido è la nitidezza dimezzata: `IPC_forPhotoStyler_Soft` (80087f88) è **vuota** **[V]**.

### Regole fra i menu [V]

- Scegliere uno stile diverso da 0 riporta la **saturazione** del menu al centro (`UI_Check_Saturation`).
- Il **contrasto** torna al centro solo con lo stile Negativo (`UI_Check_Contrast`). Con gli altri stili resta quello scelto.
- `UI_Check_ColorStyle` riporta lo stile a Normale se la saturazione non è al centro.

La macchina blocca la regolazione immagine quando RGB è attivo (osservato dall'utente). Dal codice sembra bastare impostare il contrasto **prima** dello stile **[D]**.

### Saturazione

`AwbSetColorConvert` (801e3748) moltiplica le righe Cb e Cr. Luminosità e tinta aggiunta non cambiano **[V]**.

| Livello | Foto normale, anteprima | Flash, ISO alti | Video (stile Normale) |
|--:|--:|--:|--:|
| −2 | 22/32 = 0,69 | 24/32 = 0,75 | 1 |
| −1 | 27/32 = 0,84 | 28/32 = 0,875 | 1 |
| 0 | 1 | 1 | 1 |
| +1 | 37/32 = 1,16 | 36/32 = 1,125 | 1 |
| +2 | 42/32 = 1,31 | 40/32 = 1,25 | 1 |

- Esiste un livello −3 (9/32 = 0,28), non raggiungibile da menu o stili.
- Il fattore fisso 1 vale per la matrice 4, che lo stile Normale usa nel video. Con altri stili il video sembra usare la matrice 0, e quindi la prima colonna **[D]**.
- Costanti nel codice, foto normale: −2 `801e3948`, −1 `801e3940`, +1 `801e393c`, +2 `801e3934`.
- Costanti per flash e ISO alti: −2 `801e38d0`, −1 `801e38cc`, +1 `801e38c8`, +2 `801e38c4`.

### Cosa cambia con ISO e flash

`AwbISOColorReproduction` (801e4ecc) sceglie di nuovo tutto a ogni scatto, tranne che per Classico e Negativo **[V]**.

| Sv interno | ISO, circa | Matrice | Rinforzo colori |
|---|---|--:|---|
| < `0x68` | fino a 280 | 0, o 3 con flash | Capture, Forest o Calm |
| `0x68`–`0x77` | 280–565 | 7 | **spento** |
| `0x78`–`0x87` | 565–1130 | 8 | **spento** |
| ≥ `0x88` | oltre 1130 | 9 | **spento** |

Correzione (`0xc`) e rinforzo (`0xd`) si escludono a vicenda (`AwbSetChromaCorrectionEnable`, `AwbSetChromaEnhancementEnable`). Quindi **da ISO 400 Foresta e Calmo perdono il loro rinforzo**. La tinta dello stile resta.

### Rinforzo dei colori

Ogni voce ha due pendenze, due lati e una forza. Il rinforzo agisce su un settore del piano Cb/Cr (`PathCalcChromaEnhancementValues`).

| Voce | Indirizzo | Pendenze | Lati | Forza |
|---|---|---|---|--:|
| BlueSky | `801fe9d4` | −10, −512 | 1, 0 | 34 |
| NaturalGreen | `801fe9dc` | −1, 3000 | 1, 0 | 39 |
| Calm | `801fe9e4` | −130, −512 | 1, 0 | 21 |
| Forest | `801fe9ec` | −1, 3000 | 1, 0 | 40 |
| Mpeg (video) | `801fe9f4` | 100, 1000 | 0, 1 | 25 |
| Preview | `801fe9fc` | 100, 1000 | 0, 1 | 25 |
| HighISO | `801fea04` | 1, 1000 | 0, 1 | 25 |
| **Capture** (foto) | `801fea0c` | −60, 3000 | 1, 0 | 35 |

Anche lo stile Normale ha quindi un rinforzo nelle foto a ISO bassi. BlueSky e NaturalGreen entrano in Smart Auto con cielo o verde, senza flash. Non so tradurre la forza in percentuale **[?]**.

### Matrici

Matrice del sensore RGB→RGB, divisa per 1024, uguale in tutti i casi **[V]**:

```
R' = ( 1350 R −  350 G +   24 B) / 1024
G' = ( −126 R + 1455 G −  305 B) / 1024
B' = (   83 R −  239 G + 1180 B) / 1024
```

| Caso | Indirizzo | Caso | Indirizzo |
|---|---|---|---|
| Foto | `801feba8` | ISO 400 | `801feb58` |
| Anteprima | `801feb94` | ISO 800 | `801feb44` |
| Video | `801feb80` | ISO 1600 | `801feb30` |

Le matrici RGB→YCbCr di tutti i casi a colori hanno gli stessi numeri, tranne il Negativo che inverte i segni. Quelle ISO sono a `801feaa4` (400), `801fea90` (800) e `801fea7c` (1600). Rispetto al JPEG standard i coefficienti di Cb e Cr sono circa 1,25–1,33 volte più alti: la foto "normale" è già più satura **[V]**.

Se la macchina crede di vedere una cartella colori da laboratorio, passa a matrice e correzione dedicate (`AwbChartDetectAction`, "Fnac"). Accade senza flash, a ISO bassi e con molta luce **[V]**.

### Effetti e scene [V]

| Caso | Effetto | Tinta Cb / Cr |
|---|---|---|
| Scena Tramonto | 9 | −23 / +20 |
| Scena Alba | 10 | +10 / −5 |
| Riproduzione: Foresta, Retrò, Freddo | — | come nello scatto |
| Riproduzione: Calmo | — | +1 / −1 |
| Riproduzione: "Elegant" | — | −12 / +20 |

Le scene sono in `AwbStart` → `AwbSceneEffect`; la riproduzione è in `ImageAdjust_ColorTable` (8075553c) e `ImageAdjust_Elegant`. In riproduzione la saturazione è più forte: 0,62, 0,81, 1, 1,25 e 1,5.

## 3. Curve, contrasto, nitidezza, rumore

### Curve

`ulCapGamma`, `801d6b04`, 14 curve da `0x400` byte. Ingresso e uscita 0–4095.

| Ingresso | Curva 0 | Curva 3 | Curva 4 | Curva 8 | Curva 9 | Curva 10 |
|--:|--:|--:|--:|--:|--:|--:|
| 16 | 14 | 27 | 16 | 3 | 0 | 0 |
| 32 | 94 | 100 | 61 | 41 | 38 | 23 |
| 64 | 296 | 304 | 192 | 184 | 179 | 110 |
| 128 | 648 | 640 | 448 | 460 | 439 | 292 |
| 256 | 1202 | 1216 | 944 | 903 | 913 | 661 |
| 512 | 1955 | 2112 | 1968 | 1574 | 1628 | 1396 |
| 1024 | 2770 | 3248 | 3440 | 2408 | 2757 | 2813 |
| 2048 | 3600 | 3840 | 3968 | 3412 | 3720 | 3896 |
| 3072 | 3939 | 4016 | 4048 | 3916 | 3999 | 4048 |
| 4095 | 4095 | 4082 | 4080 | 4095 | 4095 | 4095 |

- Indirizzi: curva 0 `801d6b04`, 3 `801d7704`, 4 `801d7b04`, 8 `801d8b04`, 9 `801d8f04`, 10 `801d9304`.
- La curva 3 schiarisce toni medi e luci: il grigio 18% passa, nel calcolo, da 148 a 172. **Retrò è quindi più chiaro e contrastato**, non sbiadito.
- Pendenza di ogni parola = arrotonda((y[x+passo−1] − y[x]) × 256 / (passo−1)). La regola è coerente con i valori originali controllati.
- Anteprima e video hanno anche una curva precedente (`ulPreGamma` `801d43dc`, `ulLinPreGamma` `801d38b4`). Probabilmente è per questo che le loro curve sono diverse **[D]**.

### Contrasto

`AeSetLumaCorrection` (801beb7c), tabella `ulLC` `801d4f04`, 7 livelli da `0x400` byte **[V]**. Valori a 8 bit:

| Y in ingresso | −2 | −1 | 0 | +1 | +2 |
|--:|--:|--:|--:|--:|--:|
| 8 | 14 | 11 | 8 | 5 | 3 |
| 22 | 38 | 30 | 22 | 13 | 9 |
| 47 | 73 | 61 | 47 | 32 | 25 |
| 80 | 105 | 94 | 80 | 65 | 55 |
| 128 | 128 | 128 | 128 | 128 | 128 |
| 176 | 153 | 163 | 176 | 190 | 199 |
| 200 | 173 | 185 | 200 | 214 | 225 |
| 224 | 201 | 210 | 224 | 234 | 242 |
| 255 | 255 | 255 | 255 | 255 | 255 |

Il livello 5 inverte la luminosità e serve al Negativo. Il livello 6 è intermedio e non ho trovato chi lo usi.

### Nitidezza

`ucIndexEdgeSharpness`, `8008c330` **[V]**:

| Menu | −2 | −1 | 0 | +1 | +2 |
|---|--:|--:|--:|--:|--:|
| Tutti gli stili tranne Morbido | 4 | 6 | 8 | 10 | 12 |
| Morbido | 2 | 3 | 4 | 5 | 6 |

L'intensità cambia anche se la foto viene salvata a dimensione ridotta.

### Riduzione rumore

Indice ISO = (Sv × 3 − 184) / 16: 3 = ISO 100, 6 = 200, 9 = 400, 12 = 800, 15 = 1600, 18 = 3200. I numeri scelgono un gruppo di parametri; più alto dovrebbe voler dire più forte **[D]**.

| Tabella | 100 | 200 | 400 | 800 | 1600 | 3200 |
|---|--:|--:|--:|--:|--:|--:|
| Rumore grezzo (`Bnf`) | 4 | 5 | 6 | 7 | 8 | 9 |
| Rumore di luminosità (`Ylpf`) | 3 | 4 | 5 | 6 | 7 | 8 |
| Rumore di colore (`Clpf`) | 3 | 4 | 4 | 5 | 6 | 8 |
| Picchi sui dati grezzi | 2 | 3 | 5 | 6 | 7 | 8 |
| Soppressione del colore | 0 | 0 | 0 | 2 | 2 | 5 |

La riduzione sembra attiva **anche a ISO 100**. Non ho trovato una voce di menu per spegnerla.

### Qualità JPEG

`SetCompression` usa la tabella `wCompRatio.1` (`809a2318`: 0, 8, 13), poi `sCmpFormat` (`800fa8b0`) **[V]**.

| Menu [D] | Indice | Compressione |
|---|--:|--:|
| Super Fine | 0 | 1:4 |
| Fine | 8 | 1:8 |
| Normal | 13 | 1:12 |

Il rapporto è calcolato sulla foto YCbCr non compressa. A 4000×3000 sono circa 6, 3 e 2 MB in formato 4:2:2, oppure 4,5, 2,25 e 1,5 MB in 4:2:0. Non so quale dei due sia attivo **[?]**. Per il ritocco conviene Super Fine.

## 4. Bilanciamento del bianco

Nelle tabelle qui sotto 256 vale 1,0. Il guadagno del verde è fisso a 1,0.

### Preset

`AwbManualWB` (801e6d00) moltiplica la base "sole" della singola macchina per due numeri fissi **[V]**.

| Menu | R | B | Indirizzi R / B |
|---|--:|--:|---|
| Luce diurna | 257 | 253 | `801e8610` / `801e860c` |
| Nuvoloso | 320 | 228 | `801e8608` / `801e8604` |
| Fluorescente H | 280 | 280 | `801e8600` / `801e85fc` |
| Fluorescente L | 213 | 381 | `801e85f8` / `801e85f4` |
| Tungsteno | 156 | 506 | `801e85f0` / `801e85ec` |

La base deriva dalla taratura del flash fatta in fabbrica **[V]**:

| | Misura del flash | Base "sole" per la foto |
|---|---|---|
| R | da 440 a 660 | da 350 a 521 |
| B | da 310 a 466 | da 375 a 571 |

- Fuori da questi limiti si usa il valore estremo.
- Senza taratura valida (voce `0x2d0` diversa da `0x77`) il firmware usa R 415 e B 481. La base diventa 350 e 571.
- In quel caso Nuvoloso vale R 1,71 e B 1,99, contro 1,37 e 2,20 della luce diurna. È la spinta calda più forte fra i preset.
- La macchina dell'utente ha quasi certamente valori propri **[D]**.

### Custom Set [V]

Voci di configurazione: `0xaf` e `0xb1` per l'anteprima (R, B), `0xb3` e `0xb5` per la foto. Limiti: da 100 a 1100, e 1120 per il B della foto. Predefiniti: R 480, B 380.

### Automatico [V]

`AwbMainCapture` (801e7cd8), passi principali:

1. divide il sensore in **17 × 13 zone** (`AwbMakePatchCapture`);
2. scarta le zone poco adatte e assegna le altre a 7 fasce di tipo di luce (`awbLightDegreeRangeCapture`);
3. calcola la media pesata e la limita (R 250–650, B 200–1350);
4. la mescola con la luce diurna secondo la quantità di luce;
5. applica casi speciali: fluorescente, scene marroni, luci miste, ISO alti;
6. limita il risultato finale: **R 150–600, B 256–1500** (`AwbGainLimitCapture`).

In raffica e in AEB resta il valore del primo scatto. L'anteprima si avvicina al nuovo valore in 3 passi.

### Con il flash [V]

Se il flash è acceso, `AwbMainCapture` usa sempre il calcolo automatico, poi `FlashGainMixingForCapture`. Questa mescola il risultato con la base "sole", secondo ISO, luce, zoom e fuoco. **Preset e Custom Set non vengono usati.** Spiega le prove dell'utente (scatti 3298 e 3299).

La tinta dello stile e i cursori RGB agiscono dopo, quindi funzionano anche con il flash.

## 5. RAW

### Prova sulla macchina (28 dicembre 2026)

Sette scatti con `ipc_d`: sette RAW e sette JPEG. File in `local-research/raw-2026-12-28/`. Questi risultati prevalgono sulle deduzioni che seguono.

| JPEG scelta | RAW | Byte |
|---|---|--:|
| 3840 × 2160 | 3664 × 2304 | 16.884.112 |
| 4000 × 3000 | 3680 × 2856 | 21.020.560 |

- **Dimensioni:** non sono i 4032 × 3024 dedotti da `SdiInit`. In queste prove entrambe le JPEG hanno più pixel in larghezza del RAW, quindi sono ingrandite. Motivo del ritaglio non noto; effetto di zoom e altri modi non provato.
- **Colori:** ordine RGGB (`01 04 10 40`) in tutti i file.
- **Bit:** i valori vanno quasi sempre di 4 in 4, circa 1.000 livelli: **circa 10 bit effettivi** in un contenitore da 12.
- **Nero:** con obiettivo coperto (RAW_0023, ISO 400, 1 s) mediana 0 e media 5 su 4095, uguale nei quattro canali; circa il 55% dei pixel è a 0. Il nero è quindi già sottratto e tagliato a zero: `--nero 0` è corretto.
- **Convertitore:** `info`, `dng` e `tiff` funzionano su file veri; `info` anche su una JPEG originale. Il DNG aperto da macOS ha colori meno fedeli del TIFF.

### Attivazione

- File `ipc_d` nella radice della scheda, contenuto esatto `save raw mode`: 13 byte, **senza a capo** **[V]**.
- Viene letto **una volta sola**, all'inizio dell'anteprima, da `IPC_SetDebugMode` (80200c0c). La scheda con il file va quindi inserita **prima** di accendere **[V]**.
- Oltre 32 byte, o con un testo sconosciuto, il RAW non si attiva. Il testo `load raw mode` avvia invece un'altra funzione: non usarlo.
- A ogni foto si salvano il RAW e la JPEG normale **[V]**.

### Il file

`IPC_RawSave` (802042c8) scrive `DCIM\<cartella>\RAW_nnnn.srw`, con lo stesso numero della JPEG in arrivo.

| Parte | Contenuto |
|---|---|
| Inizio | Pixel riga per riga, senza intestazione |
| Ogni pixel | 16 bit **big-endian**, 12 bit utili **in alto** [V] |
| Ultimi 400 byte | Blocco `IPCD` |

- Il valore 0–4095 si ottiene scambiando i due byte e dividendo per 16. Lo fanno `AwbGetJustOnePatchCaptureDefault` (801e7e44) e `IPC_VertLineComp` **[V]**.
- Il driver del sensore imposta **4032 × 3024** (`SdiInit`, 80153a58) **[V]**. Il file dovrebbe quindi essere di 24.385.936 byte **[D]**: **smentito dalla prova**, vedi sopra.
- Il RAW contiene già la correzione di pixel difettosi e righe. Non contiene bianco, matrici, curve, nitidezza, correzione della distorsione.
- Con ISO oltre 400 circa può contenere anche un filtro dell'antimosso (`AD_SWDIS_Main`), secondo [esposizione.md](esposizione.md).

### Ordine dei colori

Quattro byte nel blocco `IPCD` descrivono il quadrato 2×2. Codici: `01` rosso, `04` verde sulla riga del rosso, `10` verde sulla riga del blu, `40` blu. L'ho ricavato dalla misura del bianco, che parte sempre dal pixel `04`: a destra legge il rosso, sotto il blu.

| Fase | Byte | Ordine |
|--:|---|---|
| 0 | `01 04 10 40` | RGGB |
| 1 | `10 40 01 04` | GBRG |
| 4 | `04 01 40 10` | GRBG |
| 5 | `40 10 04 01` | BGGR |

Sulla ST500 è RGGB in tutti i file provati; il convertitore lo legge dal file.

### Blocco IPCD (little-endian) [V]

| Posizione | Contenuto |
|---|---|
| `0x00` | Testo `IPCD` |
| `0x04` | u32: 6, probabilmente la versione |
| `0x08` | u32: 400, lunghezza |
| `0x0c`, `0x0e` | u16: larghezza, altezza |
| `0x10` | 4 byte: ordine dei colori |
| `0x14`–`0x17` | 0, 12 bit utili, 16 bit occupati, 4 |
| `0x18` | Versioni del processore e del software |
| `0x4e` | Testo `COLUMBUSIE` |
| `0x60` | 4 × u16: guadagni del bianco R, G, B, G (4096 = 1,0) |
| `0x68` | Dati di scatto, `0x98` byte |
| `0x100` | 12 × u32: indici di nitidezza e rumore |
| `0x130`–`0x18f` | Non scritti da questa funzione |

Nei dati di scatto, a partire da `0x68`:

| Posizione | Contenuto |
|---|---|
| +`04`, +`08` | Modo, scena |
| +`0c`, +`10`, +`14` | Contrasto, saturazione, nitidezza |
| +`18`, +`1a`, +`1c`, +`1e` | s16: Sv, Tv, Av, Lv in sedicesimi di stop |
| +`20`, +`22`, +`24` | Riduzione, zoom, zoom digitale |
| +`29` | Flash |
| +`2c`, +`30` | Stile (numerazione interna diversa dal menu), effetto |
| +`3c`, +`3e` | Schiarita ombre, bassa e alta |

Lo stesso blocco viene copiato nel MakerNote EXIF delle **JPEG normali** (`Write_MakerNote`) **[V]**. Si dovrebbero quindi conoscere dimensioni, ordine dei colori e guadagni **senza attivare il RAW** **[D]**.

### Il convertitore

```
python3 raw_st500.py info  SAM_3300.JPG     legge il blocco IPCD, anche da una JPEG originale
python3 raw_st500.py dng   RAW_0001.srw     DNG, solo Python standard
python3 raw_st500.py tiff  RAW_0001.srw     TIFF 16 bit, serve numpy
python3 raw_st500.py tiff  RAW_0001.srw --tono anni70 -o prova.tif
python3 raw_st500.py prova                  controllo interno, serve numpy
```

Provato così:
- quattro ordini dei colori, bianco, matrice, copia esatta dei pixel nel DNG e rifiuto di un file troncato;
- un'immagine sintetica 4032×3024: DNG e TIFF passano il controllo di `exiftool`; macOS apre il DNG con colori plausibili.

**Provato su file veri il 28 dicembre 2026** (vedi inizio sezione). Limiti:
- `risultato-anni70.jpg` non contiene il blocco `IPCD`;
- i colori del DNG usano la matrice del firmware e la supposizione che la macchina lavori in sRGB;
- il TIFF non riduce il rumore e non corregge la distorsione;
- il tono `macchina` usa curva 0 e matrici del firmware, ma non rinforzo, nitidezza e ZLight.

## 6. Proposta: look anni '70

Solo una proposta: **nessun firmware è stato modificato**.

### Passo 0: senza modifiche

Dal codice, il contrasto resta quando si sceglie uno stile. Due combinazioni da provare, anche con il flash:

| Prova | Tinta Cb / Cr | Saturazione | Contrasto | Curva |
|---|---|---|---|--:|
| **A.** NOR → contrasto −2 → **Retrò** | −9 / +14 | 0,69 (flash 0,75) | −2 | 3, più chiara |
| **B.** NOR → contrasto −2 → **RGB** R +4, G 0, B −4 | −11 / +9 | 1 | −2 | 0 |

La A dovrebbe dare quasi tutto il look in un solo scatto, con una tinta più rossa. Se viene chiara, abbassare l'esposizione di 1/3–2/3 di stop.

### Passo 1: valori su misura per lo stile Retrò

Lo stile 4 ha già saturazione −2. Bastano la tinta e la curva.

| Cosa | Indirizzo | Ora | Proposta |
|---|---|---|---|
| Tinta (Cb, Cr) | `801fea4c`, 4 byte | −9, +14 = `000efff7` | **−11, +9 = `0009fff5`** |
| Curva foto 3 | `801d7704`–`801d7b03` | curva 3 | tabella "foto" sotto |
| Curva anteprima e video 9 | `801d8f04`–`801d9303` | curva 9 | tabella "anteprima" sotto |
| Saturazione | — | 0,69 / 0,75 | invariata |
| Contrasto | menu | — | **0**: è già nella curva |

Attenzione: le curve 3 e 9 servono anche a **Morbido** e **Foresta**, che cambierebbero.

### Come è fatta la curva

Parte dalla curva 0 e aggiunge il 35% della morbidezza del contrasto −2. Poi porta il nero a 10 e il bianco a 245, su 255. Quella dell'anteprima applica la stessa trasformazione alla curva 8.

| Ingresso | 0 | 32 | 64 | 128 | 256 | 512 | 1024 | 2048 | 3072 | 4095 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Curva 0 | 0 | 94 | 296 | 648 | 1202 | 1955 | 2770 | 3600 | 3939 | 4095 |
| **Foto '70** | 161 | 270 | 505 | 898 | 1412 | 1984 | 2590 | 3359 | 3750 | 3934 |
| **Anteprima '70** | 161 | 208 | 375 | 699 | 1144 | 1715 | 2308 | 3167 | 3722 | 3934 |

Risultato **simulato** al computer, senza rinforzo colori né ZLight (valori RGB):

| Soggetto | Foto normale | Preset dell'utente | Proposta |
|---|---|---|---|
| Nero | 0, 0, 0 | 13, 0, 0 | 23, 7, 0 |
| Grigio 18% | 148, 148, 148 | 149, 133, 117 | 155, 139, 123 |
| Bianco | 254, 254, 254 | 255, 251, 235 | 255, 241, 225 |
| Pelle | 239, 172, 139 | 209, 148, 109 | 221, 162, 128 |
| Verde | 15, 200, 8 | 64, 177, 27 | 76, 162, 38 |
| Cielo | 120, 178, 243 | 127, 151, 179 | 146, 160, 186 |

"Preset dell'utente" qui significa contrasto e saturazione −2, più tinta (−11, +9).

### Matrice facoltativa

Per avere verdi un po' più gialli e blu meno puri:

```
1287  −244   −19
 −88  1351  −239
  62   −70  1032
```

Ogni riga somma 1024, quindi i grigi non cambiano. **La sconsiglio come primo passo**: vale per tutti gli stili e andrebbe copiata in ogni caso ISO (`801feba8`, `801feb58`, `801feb44`, `801feb30`).

### Quando avrebbero effetto

- Le foto rileggono curva, matrice e tinta **a ogni scatto** **[V]**: basterebbe cambiarle in RAM.
- L'anteprima si aggiorna quando si sceglie di nuovo lo stile **[D]**.
- In RAM le modifiche spariscono allo spegnimento. Il canale USB è stato provato: vedi [prove-usb.md](prove-usb.md).

### Tabelle complete

Curve proposte, calcolate dall'autore. 256 parole da 32 bit per curva, nell'ordine del firmware. A sinistra la distanza in byte dall'inizio della curva. Le ho ricontrollate decodificandole: errore massimo 1 su 4095.

Foto: da `801d7704`

```
000: 00142000 00142000 00142000 00142000 00142000 00142000 00142000 00142000
020: 00142000 00142000 00144000 00148000 0014c000 00150000 00156000 0015c000
040: 007044db 007524b7 0079e4b7 007e8492 0083046e 00876449 008bc425 008fe400
060: 0093e3db 0097c3db 009ba3b7 009f43b7 00a2e392 00a6836e 00a9e36e 00ad4349
080: 00b08325 00b3a325 00b6c300 00b9c300 00bcc2db 00bfa2db 00c282db 00c542db
0a0: 00c802b7 00cac292 00cd4292 00cfe26e 00d2426e 00d4a26e 00d70225 00d94225
0c0: 00db6225 00dd8200 00df8200 00e18200 00e381db 00e561db 00e741db 00e901db
0e0: 00eae1b7 00eca1b7 00ee61b7 00f001b7 00f1a1b7 00f341b7 00f4e192 00f6816e
100: 01a3e084 01a5e084 01a7e07c 01a9e07c 01abc07c 01ada074 01af8074 01b14074
120: 01b30074 01b4c074 01b6806b 01b8206b 01b9e063 01bb606b 01bd0063 01bea05b
140: 01c0205b 01c1a05b 01c30063 01c4805b 01c5e05b 01c76053 01c8c053 01ca005b
160: 01cb6053 01cca053 01cde053 01cf204a 01d0604a 01d1804a 01d2a042 01d3c042
180: 01d4c042 01d5c042 01d6c03a 01d7c03a 01d8a03a 01d9803a 01da8032 01db403a
1a0: 01dc203a 01dd0032 01ddc032 01dea032 01df6032 01e02032 01e0e029 01e1a029
1c0: 01e24032 01e30029 01e3a029 01e44029 01e4e029 01e58029 01e62021 01e6c021
1e0: 01e74029 01e7e021 01e86029 01e90021 01e98029 01ea2021 01eaa029 01eb4021
200: 00000000 00000000 00000000 00000000 001623ab 00182555 001ac655 001e07ab
220: 0021c755 002587ab 002947ab 002d27ab 0030e755 00348755 00382700 003ba700
240: 003f2755 0042c700 00466700 0049e700 004d6700 0050e6ab 00544655 00578655
260: 005aa600 005da5ab 006065ab 00634555 0065e555 0068a500 006b2555 006dc500
280: 00f80177 00fb0177 00fde177 0100e166 0103a166 01068155 01092155 010bc155
2a0: 010e6144 0110e144 01136144 0115e133 01184133 011aa133 011d0122 011f6122
2c0: 0121a122 0123e122 01264122 01288111 012aa122 012ce122 012f2111 01314111
2e0: 01336111 01358111 0137a111 0139c100 013bc100 013dc100 013fc100 0141c100
300: 0143c0ef 0145a100 0147a0ef 01498100 014b6100 014d60ef 014f4100 015140ef
320: 015320ef 01550100 015700ef 0158e0ef 015ac0ef 015ca0ef 015e80ef 016060ef
340: 016240ef 016420de 0165e0ef 0167c0de 016980de 016b40de 016d00de 016ec0cd
360: 017060de 017220cd 0173c0cd 017560cd 017700bc 017880cd 017a00cd 017b80bc
380: 017d00bc 017e80ab 017fe0ab 018140bc 0182a0bc 018400bc 018560ab 0186c0ab
3a0: 018820ab 018960ab 018ac09a 018c00ab 018d40ab 018e80ab 018fc0ab 0191009a
3c0: 0192409a 0193809a 0194a09a 0195e089 01970089 0198209a 0199409a 019a6089
3e0: 019b8089 019ca089 019da09a 019ec089 019fe077 01a0e089 01a1e089 01a2e089
```

Anteprima e video: da `801d8f04`

```
000: 00142000 00142000 00142000 00142000 00142000 00142000 00142000 00142000
020: 00142000 00142000 00142000 00142000 00144000 00144000 00146000 00146000
040: 0057646e 005bc425 005fe3db 0063c3db 006783b7 006b4392 006ec392 0072436e
060: 0075c36e 00792349 007c8349 007fc325 00830325 00862300 00892300 008c22db
080: 008f02db 0091e2b7 0094a2b7 00976292 009a02b7 009ca2b7 009f4292 00a1e26e
0a0: 00a4626e 00a6e26e 00a96249 00abc249 00ae2249 00b0626e 00b2c249 00b50249
0c0: 00b74225 00b96249 00bba225 00bdc225 00bfe225 00c20200 00c40200 00c60200
0e0: 00c80200 00ca01db 00cbe1db 00cdc1b7 00cf81db 00d141db 00d301b7 00d4c192
100: 018be0b6 018ec0b6 0191a0b6 019480ad 019740ad 019a00ad 019cc0a5 019f60a5
120: 01a2009d 01a4809d 01a7009d 01a98095 01abe095 01ae4095 01b08095 01b2c08c
140: 01b4e08c 01b70084 01b92084 01bb2084 01bd207c 01bf207c 01c1007c 01c2e074
160: 01c4c06b 01c6806b 01c84063 01c9e063 01cb8063 01cd0063 01ce805b 01cfe05b
180: 01d1405b 01d2a053 01d3e053 01d52053 01d6604a 01d7a04a 01d8c04a 01d9e042
1a0: 01dae04a 01dc0042 01dd0042 01de003a 01dee03a 01dfc03a 01e0a03a 01e18032
1c0: 01e24032 01e30032 01e3c029 01e46029 01e50029 01e5a029 01e64029 01e6e021
1e0: 01e76021 01e80021 01e88021 01e90021 01e9a021 01ea2021 01eaa029 01eb4021
200: 00000000 00000000 00000000 00000000 00148155 001542ab 00168300 001823ab
220: 001a0455 001c2455 001e6500 0020c555 00236555 002625ab 00290600 002c05ab
240: 002ee555 00318555 00342500 0036a500 00392500 003ba500 003e2500 0040a500
260: 00434500 0045c555 00486555 004b0555 004da500 00502500 0052a500 005504ab
280: 00d66189 00d98189 00dc8177 00df8166 00e24166 00e50155 00e7c144 00ea6144
2a0: 00ece144 00ef6144 00f1e133 00f44133 00f6a133 00f90133 00fb6122 00fdc122
2c0: 01000122 01024122 01048122 0106c111 0108e122 010b2100 010d2111 010f4100
2e0: 01114111 011360ef 01154100 011740ef 01192100 011b00ef 011ce0ef 011ec0de
300: 012080ef 012240ef 012400de 0125c0de 012780de 012940cd 012ae0de 012c80de
320: 012e40cd 012fe0cd 013180cd 013320cd 0134c0cd 013660cd 013800bc 013980cd
340: 013b20cd 013ca0cd 013e40cd 013fe0bc 014160cd 014300bc 014480cd 014620cd
360: 0147a0cd 014940cd 014ae0cd 014c60cd 014e00cd 014fa0cd 015140de 0152e0de
380: 0154a0cd 015640de 015800de 0159c0de 015b60ef 015d20ef 015f00de 0160c0de
3a0: 016280de 016440ef 016620de 0167e0ef 0169c0de 016b80ef 016d60de 016f20ef
3c0: 017100de 0172c0ef 0174a0de 017660de 017820de 0179e0de 017ba0de 017d60de
3e0: 017f20cd 0180c0de 018280cd 018420cd 0185c0bc 018740cd 0188e0bc 018a60bc
```

## Correzioni alla wiki

In `wiki/stili-colore.md`:

1. **"Si usano solo le curve 8, 9 e 10" è sbagliato.** Valgono per anteprima e video. Le foto usano 0, 3 e 4; Beauty Shot 5, 6 e 7.
2. Per cambiare le foto Retrò va modificata la **curva 3** (`801d7704`). La curva 9 cambia solo anteprima e video.
3. `AwbSetPS_Saturation` non va toccata: per Retrò è già −2.
4. `IPC_forPhotoStyler_Soft` è vuota. L'effetto proprio di Morbido è la nitidezza dimezzata.
5. I nomi degli stili trovano conferma nei testi interni. Retrò si chiama "Sepia", Classico "Black & White".
6. Anche lo stile Normale ha un rinforzo dei colori ("Capture").
7. I rinforzi Foresta e Calmo si spengono da ISO 400 circa.
8. "Effetto non misurato": contrasto −2, saturazione −2 e tinta RGB (−11, +9) concordano ora con le misure sulle foto.
9. Mancano le matrici da 6 a 10 (ISO alti e "Fnac"), con numeri uguali alla normale.

In `firmware-note.md`:

10. Il RAW ha 12 bit utili in 16, **big-endian**. Il file `ipc_d` viene letto una sola volta, all'inizio dell'anteprima.

In `preset-st500.md`:

11. L'ipotesi sul flash trova conferma nel codice: nello scatto con flash preset e Custom Set non vengono usati.

## Domande aperte

- Dimensioni, ordine dei colori e livello del nero reali del RAW.
- Ordine esatto dei filtri dentro il circuito di sviluppo.
- La correzione dei bordi è già nel RAW?
- Effetto della curva `ulPreGamma` sull'anteprima.
- Quanto vale, in percentuale, la forza del rinforzo dei colori.
- Formato 4:2:2 o 4:2:0 delle JPEG.
- Una curva con il nero sollevato può influire su ZLight o sul riconoscimento dei volti?
- Taratura del bianco di questa macchina.

## Prove da proporre

Le prime quattro usano solo i menu o foto già scattate.

1. **Leggere una JPEG originale**, non modificata al computer: `python3 raw_st500.py info SAM_xxxx.JPG`. Dovrebbe dare dimensioni del sensore, ordine dei colori e guadagni del bianco. `exiftool` direbbe anche se è 4:2:2 o 4:2:0.
2. **Retrò con contrasto −2**: NOR → contrasto −2 → Retrò. Fotografare un foglio grigio e una persona, con e senza flash.
3. **RGB con contrasto −2**: NOR → contrasto −2 → RGB R +4, B −4. Se le ombre si aprono come nel preset, bastano i menu.
4. **ISO e Foresta**: stesso prato a ISO 200 e 400. A 400 il verde dovrebbe essere meno spinto.
5. **RAW**, solo se l'utente lo vuole, su una scheda vuota. File `ipc_d` creato al computer, scheda inserita a macchina spenta. Una foto normale e una con l'obiettivo coperto, che serve a misurare il nero. Poi cancellare `ipc_d`. Nel codice scrive solo sulla scheda, ed è stata provata con successo il 28 dicembre 2026.
