# Interfaccia, modi, menu, riproduzione, video, audio e album

Firmware ST500 globale 1008241. Studio iniziale, dalla sola lettura del codice. ISO 6400 e modi nascosti sono stati provati dopo: vedi [prove-usb.md](prove-usb.md). I numeri di modi, voci di configurazione e messaggi sono esadecimali.

**Come leggere.** Senza indicazioni, il fatto si vede nel codice. *(dedotto)* segna una mia interpretazione. *(non so)* segna un punto aperto.

Messaggi e parametri hanno un file a parte: [messaggi-parametri.md](messaggi-parametri.md).

Metodo: oltre a leggere il codice, ho eseguito in un piccolo emulatore le funzioni che costruiscono i menu, quelle che salvano i valori e quelle del video. Le liste dei menu qui sotto vengono da lì.

## In breve

- Il menu nasconde **ISO 6400**: il codice dell'esposizione accetta il valore, il menu si ferma a 3200.
- Esistono due modi di scatto completi ma non raggiungibili dal menu: **Autoritratto** (`13`) e **Guida** (`17`).
- Il menu dei filmati offre 60 fps solo a 320 × 240. I filmati hanno un limite di 20 minuti e 4 GB.
- `PW_RES.BIN` è decodificato: 1388 immagini, 895 testi in 26 lingue, un carattere TrueType. L'estrattore è [pw_res.py](pw_res.py).
- L'album usa un piccolo database sulla scheda. I volti ne usano un altro.

## 1. Flusso principale

### Avvio

1. `HceProc` @800879a8 crea il filo di esecuzione `HceMain`.
2. `HceMain` @800869e8 aspetta le prime parti dell'avvio, carica le risorse e chiama il cambio modo iniziale.
3. `S_CheckMode` @80002f4c sceglie il primo modo.
4. `HCE_ChangeHCEMode4Bootup` @80738d40 entra nel modo e controlla scheda, memoria piena e cavo USB.

`S_CheckMode` decide così:

| Condizione | Modo iniziale |
|---|---|
| Cavo USB collegato | `23` |
| Configurazione `5b` = `51` e `5c` = `ae` | `25`, prova di produzione |
| Accesa con il tasto riproduzione | `1f` |
| Altrimenti | l'ultimo modo salvato nella voce `3c`, se è tra `2` e `18` o tra `1b` e `1d` |
| Valore salvato non valido | `2`, Auto |
| Configurazione `d1` = 1 | `2`, con la dimostrazione dello schermo frontale |

### Ciclo continuo

`HceMain` ripete sempre gli stessi passi:

1. Se è stato chiesto un nuovo modo, chiama `HCE_ChangeHCEMode` @807380f4.
2. Passa i tasti al gestore del modo, con `HCE_PrimOnButtonNotification` @80735934.
3. Legge i messaggi, con `DequeueingHMQ` @8072efec, e chiama il gestore giusto.

Lo stato sta in `gModeStatus`: `+4` modo precedente, `+6` modo attuale, `+8` prossimo modo, `+b` cambio richiesto, `+d` spegnimento.

### Cambio di modo

`HCE_ChangeHCEMode` ferma la carica del flash, chiama la funzione di uscita del vecchio modo, carica la riga nuova da `asHCEModes` e chiama la funzione di ingresso. `HCE_Call` @8072d9fc salta gli indirizzi vuoti.

Ogni riga di `asHCEModes` ha **cinque** indirizzi: avvio, ingresso, uscita, tabella principale dei tasti e tabella secondaria dei tasti.

### Tasti, tocco e movimento

| Ingresso | Percorso |
|---|---|
| Tasti | messaggi `4300`, `5400`, `5700` → `HandleButtonMessage` @8072432c → bit in `sCurrButtons` → gestore del modo |
| Tocco | `TSP_PostMessage` @80743320 → messaggio `f600` → `UI_Input_TouchScreen` |
| Accelerometro | `Accel_PostMessage` @8074688c → messaggio `ff00` → `Accel_MessageHandler` @807469a4 |

### Gesti sullo schermo

In riproduzione `TSP_GestureJudge` @80745de8 riconosce 11 segni disegnati con il dito. Il riconoscimento non lavora nei modi di scatto né con la TV collegata.

| Segno | Foto singola | Foto ingrandita |
|---|---|---|
| → e ← | cambia foto | sposta la vista |
| ↑ e ↓ | nessun effetto | sposta la vista |
| Quattro diagonali | solo il suono | sposta la vista in diagonale |
| X | chiede di cancellare | nessun effetto |
| Cerchio, in due versioni | ruota la foto, un senso per versione *(dedotto)* | nessun effetto |

Nelle miniature funzionano solo → e ←, che cambiano pagina. I gestori sono `UI_PB_Draft_Gesture` @807ac61c, `UI_PB_Zoom_Gesture` @807afd40 e `UI_PB_Thumbnail_Gesture` @807b00c0.

### Scorciatoie con l'inclinazione ("Air UI")

Si tiene premuto un pulsante sullo schermo e si inclina la macchina. `Air_UI_Set_Push_Operation` @807a4694 attiva la funzione, `Air_UI_Input_Event` @807a4bb8 esegue la scelta. Le azioni sono fisse nel codice:

| Valore dell'accelerometro | In scatto | In riproduzione |
|---|---|---|
| 8 | Filmato (`18`) | Preferita sì/no |
| 1 | Smart Auto (`5`) | Presentazione |
| 4 | Program (`3`) | Protezione sì/no |

Non so quale direzione reale corrisponda a ogni valore.

In riproduzione, se "Gesture View" è attivo, i valori 2-5 fanno scorrere le foto.

### Schermo frontale

- In scatto, un colpetto alla macchina (evento `100` dell'accelerometro) chiama `Front_LCD_Self_Shot_Action` @807a5f48.
- In "Children" lo schermo frontale può mostrare un'animazione: `Front_LCD_Children_Mode_Action` @807a5bb8.
- Il menu lo gestisce dentro "Display Set". Le scritte previste sono Off, On, Function Info e Shutter Info.
- La voce `d1` = 1 accende la dimostrazione. Mezzo scatto la ferma. L'uscita definitiva riporta la voce a 0.

## 2. Modi

| Modo | Nome | Si raggiunge da |
|---|---|---|
| `1` | Spegnimento | tasto di accensione |
| `2` | Auto | menu dei modi |
| `3` | Program | menu dei modi |
| `4` | DUAL IS | menu dei modi |
| `5` | Smart Auto | menu dei modi |
| `6`-`12` | Beauty, Frame Guide, Night, Portrait, Children, Landscape, Close Up, Text, Sunset, Dawn, Backlight, Fireworks, Beach & Snow | menu delle scene |
| `13` | Autoritratto | **nessun menu** |
| `14`-`16` | vuoti | — |
| `17` | Guida | **nessun menu** |
| `18` | Filmato | menu dei modi |
| `19` | Registratore vocale | voce "Voice" → Record *(dedotto)* |
| `1a`-`1e` | vuoti | — |
| `1f` | Riproduzione | tasto riproduzione |
| `20` | Miniature e scelta di più foto | dalla riproduzione |
| `21` | Foto ingrandita | leva dello zoom in riproduzione |
| `22` | Riproduzione di un filmato | dalla riproduzione |
| `23` | Collegamento USB | cavo |
| `24` | Impostazioni | menu |
| `25` | Preparazione alla prova di produzione | voci `5b` e `5c` |
| `26` | Prove di fabbrica | da codice di fabbrica |
| `27` | vuoto, ma il codice lo controlla ancora | — |

### Modi da `20` a `26`

- **`20`**, `HCE_ViewImageConstructor` @80333dd8. Mostra griglie da 9 o 16 foto e le scelte multiple per cancellare, proteggere e stampare.
- **`21`**, `HCE_PZoomConstructor` @8033e7bc. Ingrandisce la foto. `ImageDzoom_Trimming` @8033ed80 salva il ritaglio.
- **`22`**, `HCE_PAviConstructor` @80341ba4. Riproduce il filmato. `AVI_Trimming` @803414c8 taglia un pezzo.
- **`23`**, `HCE_PCConstructor` @8032d95c. Spegne il sensore, chiude l'obiettivo e guarda la voce `18`: 0 automatico, 1 computer, 2 stampante. In automatico aspetta 10 secondi e poi mostra la scelta. Se `9d` = 1 presenta anche il disco con il programma per PC, `C:\cd.iso`.
- **`24`**, `HCE_SetupConstructor` @8073d68c. Apre le impostazioni. Prima controlla se sulla scheda c'è `i:\qa.txt`, che accende una prova delle lingue.
- **`25`**, `HCE_SetupTestConstructor` @8073d8ac. Azzera la lingua e la TV, poi passa a `24`. Le voci `5b`/`5c` lo richiamano a ogni accensione.
- **`26`**, `HCE_TestConstructor` @80367140. Muove l'obiettivo, prova lo stabilizzatore e cerca gli script di fabbrica sulla scheda. **Da non aprire.**

### Modi nascosti

- **Autoritratto** (`13`): `HCE_SelfshotConstructor` @8073d11c è completo e uguale agli altri modi di scatto.
- **Guida** (`17`): `HCE_GuideConstructor` @8073c450 è completo e usa la stessa scena di base di Program.
- Esistono anche `HCE_ManualConstructor` @8073c534, `HCE_FoodConstructor` @8073c86c e `HCE_RestaurantConstructor` @8073caa8. Nessuno li chiama e non sono nella tabella. `HCE_FunConstructor` @8073c400 è vuoto.
- "Manual" qui non dà tempi e diaframmi manuali. La funzione è una copia del modo di base; i testi e le icone relativi vengono da altri modelli.
- La voce `3c` accetta `13` e `17` all'accensione. In teoria basta quella per aprirli *(dedotto, non provato)*.
- La voce `3c` accetta anche `14`-`16` e `1b`-`1d`, che sono righe vuote. **Non usarli:** la macchina potrebbe accendersi senza interfaccia.

## 3. Mappa dei menu

`ui_make_menu_data_level1` @80762eb0 decide le voci, `ui_make_menu_data_level2` @80765d58 i valori. `ui_make_menu_data_setup1` @8076902c e `ui_make_menu_data_setup2` @8076a180 fanno lo stesso per le impostazioni. Le tabelle `PreviewSetHandlerFunction` @80634c6c e `MenuSetupHandlerFunction` @806355ac collegano ogni voce alla funzione che la applica.

**Attenzione ai numeri:** nel menu i valori partono da 1, nella configurazione da 0.

### Voci per modo

Tutti i modi hanno Focus, Timer e Display Set, salvo dove scritto.

| Modo | Altre voci |
|---|---|
| Smart Auto | Flash, Photo Size. Niente Focus |
| Auto | Flash, Focus Area, Face Detection, Photo Size, Quality, Photo Style, OIS, Voice |
| Program | come Auto, più EV, White Balance, ISO, ACB, Metering, Drive, Image Adjust |
| DUAL IS | Flash, EV, White Balance, Focus Area, Face Detection, Photo Size, Quality, Metering, Photo Style, Voice |
| Filmato | EV, White Balance, Movie Size, Frame Rate, Metering, Photo Style, OIS, Voice |
| Beauty | Flash, Face Tone, Face Retouch, Focus Area, Face Detection, Photo Size, Quality, OIS, Voice |
| Frame Guide | Flash, Photo Size, Voice |
| Night | Flash, Focus Area, Photo Size, Quality, Long Time Shutter, OIS, Voice |
| Portrait | Flash, Focus Area, Face Detection, Photo Size, Quality, Photo Style, OIS, Voice |
| Children | come Portrait, più Drive (Single, Continuous) |
| Landscape, Close Up | Flash, Focus Area, Photo Size, Quality, Photo Style, OIS, Voice |
| Text, Sunset, Dawn, Backlight | Flash, Focus Area, Photo Size, Quality, OIS, Voice |
| Fireworks | Flash, Focus Area, Photo Size, Quality, Voice |
| Beach & Snow | Flash, Focus Area, Face Detection, Photo Size, Quality, OIS, Voice |

### Voci di scatto

"Voce" è il numero nella configurazione.

| Menu | Valori, nell'ordine del menu | Voce | Funzione che applica |
|---|---|---|---|
| Scena | le 13 scene | `8` | `SetSceneMode` @80732fc8 |
| Flash | Off, Auto, Red-eye, Fill in, Slow Sync, Red-eye Fix | `34` | `SetFlashMode` @807329ac |
| Focus | Normal, Auto Macro, Macro, Super Macro | `7b` | `SetFocusZone` @807327c8 |
| Timer | Off, 10 s, 2 s, Double, Motion | in memoria | `SetSelfTimer` @80732a8c |
| Display Set | informazioni e schermo frontale | `6e`; la parte frontale solo in memoria | `SetOSDMode` @807333bc, `SetFrontDisplayInfo` @80732e08 |
| Face Tone | 3 livelli | in memoria | `Set_FD_Tone_Level` @8073397c |
| Face Retouch | 3 livelli | in memoria | `Set_FD_Retouch_Level` @8073396c |
| EV | da −2 a +2 *(dedotto)* | `29` | `SetExposure` @80732904 |
| White Balance | Auto, Daylight, Cloudy, Fluorescent H, Fluorescent L, Tungsten, Custom | `28` | `SetWhiteBalance` @807328ec |
| ISO | Auto, 80, 100, 200, 400, 800, 1600, 3200 | `27` | `SetISO` @807328b8 |
| Focus Area | Center, Multi, One Touch, Smart Touch | `1f` | `SetAutoFocus` @80732f00 |
| Face Detection | Off, Normal, Smile Shot, Blink Detection, Smart Face Recognition, Face List, My Star | `90`, copia in `9f` | `Set_FDMode` @8073379c |
| Photo Size | 4000×3000, 3984×2656, 3840×2160, 3264×2448, 2560×1920, 2048×1536, 1920×1080, 1024×768 | `2a` | `SetSize` @80732400 |
| Quality | Super Fine, Fine, Normal | `2b` | `SetQuality` @807326bc |
| ACB | Off, On | `8c` | `SetACB` @807339c4 |
| Metering | Multi, Spot, Center-weighted | `2c` | `SetMeter` @8073277c |
| Drive | Single, Continuous, Motion Capture, AEB | `83`; in Children `94` | `SetShootMode` @807334c0 |
| Photo Style | Normal, Soft, Vivid, Forest, Retro, Cool, Calm, Classic, Negative, Custom RGB | `8a`; R, G, B in `24`, `25`, `26` | `SetPhotoStylePicker` @807339f0, `SetRGB_Red` @807331e8, `SetRGB_Green` @80733220, `SetRGB_Blue` @80733258 |
| Image Adjust | nitidezza, contrasto, saturazione | `2e`, `6a`, `6b` | `SetSharpness` @80732884, `Set_Contrast` @807331ac, `SetSaturation_Level` @8073452c |
| OIS | Off, On | `8f` | `SetOISStatus` @80732b9c |
| Voice (foto) | Off, Memo, Record | in memoria | `SetVoiceMemo` @80732ad8 |
| Movie Size | 1280×720 HQ, 1280×720, 640×480, 320×240 | `9` | `SetVideoSize` @80732fd8 |
| Frame Rate | 60, 30, 15 | `a` | `SetFrameRate` @807330dc |
| Voice (filmato) | Off, On | `c` | `SetVoiceMute` @80733b38 |
| Long Time Shutter | diaframma e tempo, fino a 16 s | `59` e `58` | `SetIrisIndex` @80733290, `SetShSpeedIndex` @80733b8c |

Alcuni valori compaiono solo a certe condizioni:

- **Face Detection.** Smart Face Recognition e My Star chiedono la scheda inserita. My Star vuole anche spazio per almeno 5 foto. Face List vuole almeno un volto registrato. Con "One Touch" restano solo Off e Normal.
- **Smart Touch.** Serve inquadratura senza zoom digitale, stile Normal, scatto singolo e nessun riconoscimento avanzato dei volti.
- **Drive.** Motion Capture vuole spazio per 30 foto, AEB per 3.
- **Photo Style.** Soft e Vivid vogliono la saturazione al centro. Negative vuole il contrasto al centro.
- **Stile diverso da Custom.** Applicarlo riporta R, G e B a 8.
- **Drive allo spegnimento.** Il codice riporta la voce `83` a 0, quindi la raffica non resta salvata.

### Impostazioni

| Gruppo | Menu | Valori | Voce | Funzione che applica |
|---|---|---|---|---|
| Suono | Volume | Off, Low, Medium, High | `14` | `SetSound` @80732d30 |
| | Haptic Strength | Low, Medium, High | `93` | `SetHapticStrength` @80732d18 |
| | Haptic & Sound | Off, Haptic, Sound, All | `1d` | `SetBeepSound` @80732ee0 |
| | Shutter Sound | Off, 1, 2, 3 | `1b` | `SetShutterSound` @80732e90 |
| | Start Sound | Off, 1, 2, 3 | `1a` | `SetStartUpSound` @80732e34 |
| | AF Sound | Off, On | `1e` | `SetAFSound` @80732d94 |
| Schermo | Language | 25 lingue | `f` | `SetLanguage` @80732c58 |
| | Function Description | Off, On | `92` | `SetFnDescription` @8073398c |
| | Start Image | Off, Logo, User Image | `19` | `SetStartUpImage` @80732e24 |
| | Grid Line | 2×2, 3×3, +, X | `98` | `SetgGrideLine` @80732e14 |
| | Display Brightness | Auto, Dark, Normal, Bright | `15` | `SetLCDBrightness` @80732d54 |
| | Quick View | Off, 0,5 s, 1 s, 3 s | `17` | `SetQuickView` @80732da4 |
| | Power Save | Off, On | `1c` | `SetLCDSave` @807333d4 |
| Macchina | Format, Reset | No, Yes | — | `SetFormat` @80734280, `SetResetAll` @80733e2c |
| | Date & Time | data e formato | `2`, `10` | `SetSysDateYear` @8073005c, `SetDateType` @80732c68 |
| | Time Zone | fuso e ora legale | `b7`, `b8` | `SetWorldTime` @80733ae0, `SetSummerTime` @80732d84 |
| | File No. | Reset, Series | `d` | `SetFileName` @80732c08 |
| | Auto Rotate | Off, On | `99` | `SetAutoRotate` @807332f8 |
| | Imprint | Off, Date, Date & Time | `11` | `SetImprint` @80732c78 |
| | Auto Power Off | Off, 1, 3, 5, 10 min | `e` | `SetAutoPowerOff` @80732c48 |
| | AF Lamp | Off, On | `13` | `SetAFAux` @807332d8 |
| | Video Out | NTSC, PAL | `16` | `SetVideoOut` @80733cc4 |
| | USB | Auto, Computer, Printer | `18` | `SetUSB` @807332e8 |
| | PC Software | Off, On | `9d` | `SetBuiltinPC` @80733308 |
| | Calibration | tocco | — | — |
| Riproduzione | Smart Album | Single, 9, 16 | — | — |
| | Delete, Protect | Select, All | — | — |
| | Recycle Bin | acceso, spento, svuota | `b9` | `SetRecycleBin` @8033c404 |
| | Voice memo, DPOF, Copy to Card | — | — | — |
| | Gesture View | Off, On | `a1` | `SetGestureView` @807344e4 |

Al primo avvio compaiono solo Language, Date & Time, Time Zone e Calibration.

### Voci presenti nel codice ma non mostrate

| Voce | Che cosa si vede | Uso possibile |
|---|---|---|
| **ISO 6400** | `AeGetSystemISO` @801c5730 accetta 8 nella voce `27`. `ui_make_menu_data_level2` si ferma a 3200 | Il candidato più interessante: ha anche un testo pronto, "Imposta la sensibilità a ISO 6400 (più rumore)". La voce conta in Program *(dedotto: negli altri modi il codice azzera l'ISO)* |
| Self-Portrait | `SetSelfShotSound` @80732ef0 scrive la voce `23`. Il testo c'è, il menu no | Suono guida per l'autoritratto |
| Filmato "For Sharing" | il testo c'è, ma `ConfigMPEGCapture` @8073a554 riporta a 0 ogni dimensione sopra 3 | nessuno |
| 60 fps oltre 320×240 | la stima dello spazio vale zero | sconsigliato |
| Cinese semplificato | compare solo con la voce `30f` attiva | lingua in più |
| Anynet+, HDMI Size | voci `b8` e `b9` del menu, senza valori | nessuno sulla ST500 |
| GPS, Wireless | solo testi e icone | nessuno: manca l'elettronica *(dedotto)* |
| ISO 4800, scene Food e Café | solo testi | nessuno |

Il numero del menu e quello della configurazione sono serie diverse: `b8` e `b9` qui sopra **non** sono le voci di configurazione `b8` (ora legale) e `b9` (cestino).

## 4. `PW_RES.BIN`

`_osd_init_essential` @80757040 apre `A:\PW_Res.bin`. `ResMgr_LoadResources` @80845d9c ne legge le tabelle. Tutti i numeri sono little-endian.

| Posizione | Blocco | Contenuto |
|---|---|---|
| `0` | intestazione | dimensione, versione `11`, posizioni dei blocchi |
| `20` | immagini | area di 960×240, tavolozza di 256 colori, 1388 immagini |
| `13c1dc` | testi | 26 lingue × 895 testi, UTF-16 |
| `22664c` | carattere | TrueType "Arial Unicode MS-subset", 949.480 byte, 3025 segni |
| `30e34c` | elementi grafici | 2806: 317 pagine, 1051 immagini, 1120 pulsanti, 318 testi |
| `35a66c` | cornici | 63 |
| `35ae54` | nomi | 5361 chiavi. Ci sono solo i codici, non i nomi in chiaro |

**Immagini.** Ogni immagine ha larghezza, altezza, lunghezza e opzioni. Ogni punto è un numero nella tavolozza, in ordine blu, verde, rosso. Quasi tutte sono compresse riga per riga: un byte sotto `80` ripete il punto seguente, uno da `80` in su copia i punti che seguono. I punti sono più larghi che alti *(dedotto dalle icone)*, perciò l'estrattore raddoppia le righe.

Il foglio di anteprima non è incluso (icone Samsung): lo ricrea `pw_res.py`.

**Lingue.** Inglese, coreano, francese, tedesco, spagnolo, italiano, cinese semplificato e tradizionale, giapponese, russo, portoghese, olandese, danese, svedese, finlandese, thai, indonesiano, arabo, ceco, polacco, ungherese, turco, estone, lituano, lettone, persiano. Hindi e tamil hanno solo il nome.

**Uso dell'estrattore**, dalla cartella `analisi/studio`:

```
python3 pw_res.py info
python3 pw_res.py testi 5        # 5 = italiano, la numerazione parte da 0
python3 pw_res.py cerca ISO
python3 pw_res.py widget 100
python3 pw_res.py foglio foglio.png
python3 pw_res.py immagine 1037 icona.png
python3 pw_res.py font carattere.ttf
```

Testi, icone e colori sono dati semplici, quindi in teoria modificabili. Serve però un firmware modificato: è un tema per il thread sull'aggiornamento.

## 5. Riproduzione

### Tipi di file

| Tipo interno | Contenuto |
|---|---|
| 1, 2 | registrazioni di sola voce, in due varianti *(dedotto)* |
| 3 | foto |
| 4 | TIFF |
| 5, 6 | filmati |
| 7 | WAV |

La conversione è in `Change_DCFType` @807564c0. `ApsDcfGetExtension` @801a6d1c conosce JPG, TIF, WAV, AVI, MOV, MP4, ASF, WMV, WMA, AAC e MPG. Conoscere il nome **non** vuol dire saper aprire il file: l'elenco è della piattaforma Zoran.

### Modifica delle foto

| Menu | Scelte |
|---|---|
| Resize | 2560×1920, 2048×1536, 1024×768, 2592×1728, 1776×1184, 2560×1440, 1920×1080, Start Image |
| Rotate | destra, sinistra, 180° |
| Photo Style | gli stessi stili dello scatto |
| Special Effect | Colour Filter, Elegant, Add Noise |
| Face Effect | Face Retouch, Red-eye Fix, Snow, Mosaic, Highlight |
| Image Adjust | contrasto, nitidezza, saturazione |

Le funzioni sono `ImageEdit_Resize` @80334a84, `ImageEdit_Rotate` @80334a54, `Edit_ImageEffect` @8034fd18, `Edit_ColorSave` @8034fd10 e `Edit_ImageAdjust` @8034fe38.

### Presentazione

- Effetti: Off, Calm, Shine, Relax, Lively, Sweet. Ogni nome è un elenco di passaggi in `effectList`; Shine ne ha 17, Lively 9, Sweet 14.
- Intervallo: 1, 3, 5 o 10 secondi. Con Relax il timer è fisso a mezzo secondo.
- Musica: Mist, Drops, Muse, Trip, Fall, da `B:\WAVE\Slideshow_*.wav`. Ogni effetto ha una musica di base.

### Cestino

`Recycle_DeleteFile` @8033d130 copia la foto in `C:\DCIM\100SSCAM`, nella memoria interna, prima di cancellarla. I limiti sono **meno di 50 file già presenti** e circa **10,1 milioni di byte** in totale. Copia solo foto non protette, e solo con la scheda in uso *(dedotto)*. I filmati si cancellano subito. Se il cestino è pieno, la macchina chiede che cosa fare.

## 6. Video

`ConfigMPEGCapture` imposta tutto. Le dimensioni sopra 3 e le frequenze sopra 2 tornano a 0.

| Voce `9` | Dimensione | 60 fps | 30 fps | 15 fps |
|---|---|---|---|---|
| 0 | 1280×720 HQ | — | 1.250.000 | 715.000 |
| 1 | 1280×720 | — | 1.100.000 | 518.400 |
| 2 | 640×480 | — | 445.935 | 250.000 |
| 3 | 320×240 | 213.000 | 122.000 | 71.000 |

I numeri sono **byte al secondo stimati** per calcolare il tempo restante. Non sono il bitrate reale. A 720p HQ e 30 fps valgono circa 10 Mbit/s.

- **Formato:** contenitore MP4 e video H.264 *(dedotto: il codice sceglie il formato 3 della lista "422, 264, AVI, MP4", contando da zero, e i microcodici H.264 sono nelle risorse)*.
- **Audio:** mono, 44.100 Hz, 128.000 bit/s. AAC *(dedotto dai programmi del coprocessore)*.
- **Durata massima:** `CaptureVideoClip` @80727a6c si ferma a 1200 secondi, cioè 20 minuti.
- **Dimensione massima:** `ReCalc_4_Max4GB_Limited` @8072f76c calcola il tempo entro 4 GB. Il messaggio `a000` segnala il limite raggiunto.
- **Pausa:** prevista, con `CapturePauseAVI` @80727f00.
- **Taglio:** `AVI_Trimming` crea un nuovo file. Serve almeno un secondo tra inizio e fine.
- Il valore passato alla capacità 9 è 35, 40, 31 e 34 per le quattro dimensioni. Sembra un livello di compressione *(non so)*.

## 7. Audio

| Funzione | Dettagli |
|---|---|
| Memo vocale sulla foto | 10 secondi: `VoiceMemo_StartRec` @80347f94 |
| Registratore (`19`) | WAV, stima di 22.050 byte al secondo, massimo 10 ore: `RemainWaveTimeCalc` @8072f9d0 |
| Suoni di avvio | `B:\wave\start1.wav`, `start2.wav`, `start3.wav` |
| Suoni di spegnimento | `st_end1.wav`, `st_end2.wav`, `st_end3.wav` |
| Vibrazione | file `Haptic_*.wav`: la vibrazione è un suono mandato al motorino *(dedotto)* |
| Avvisi | `Warning.wav` (obiettivo), `batwarn.wav` (batteria) |

I suoni stanno nel disco `B:`, che non è tra i file estratti in `analisi/risorse`.

## 8. Album e volti

### Smart Album

- `_ZN7DCMSync8createDBEv` @805d15e4 copia un database vuoto da `B:/ace.dat` e `B:/ACE.LOG` in `I:/DATABASE`.
- Se il database è rovinato, `dcm_on` @805cf058 lo cancella e lo ricrea.
- È un motore con comandi simili a SQL (`CREATE TABLE`, `SELECT`). Non è SQLite *(dedotto dai nomi `MCDBMgr`, `MCBufferMgr`, `MRID`)*.
- I campi trovati sono `uPathNum`, `uFileNum`, `uFileType`, `uCreationDate`, `uColorId`, `uColorScore`, `uWeekly`, `uFavorite`, `uLocation`, `uLastExtDate` e `uValidPeriod`.

`_ZN7DCMSync13selectClusterE8DCM_LIST` @805d18b8 ordina le foto per:

| Numero | Ordine | Campo |
|---|---|---|
| 0 | Tipo | `uFileType` |
| 1 | Data | `uCreationDate` |
| 2 | Colore | `uColorId`, poi `uColorScore` |
| 3 | Settimana | `uWeekly` |
| 4 | Preferite | `uFavorite` |
| 5 | Luogo | `uLocation` |

Il luogo non serve sulla ST500: manca il GPS e il campo vale "UnKnown".

La preferita è scritta **dentro la foto**, nel blocco MakerNote. `Favorite_Register` @8034f3f8 la cambia e rifiuta le foto protette. L'album la rilegge da lì, quindi resta anche se si cancella `DATABASE`.

### Riconoscimento dei volti

- Il database principale è `I:\DCIM\frdb.db`. Ci sono anche `indexdb.db` e `previewdb.db`.
- `OSD_Get_Data_FR_List_Enable` @80761c3c legge il numero di volti nei 4 byte alla posizione 12 di `frdb.db`.
- "My Star" registra una persona con un massimo di **5 foto**, come dice il testo del menu.
- Il motore riconosce al massimo **5 volti** nella stessa immagine: `Ola_DscRecogApp_SetMaxRecognizableFaces` @804648a4.
- `FR_Modify_Priority` @80716498 cambia la classifica solo quando le persone speciali sono poche: la lista gestita ha 6 posti.
- La formattazione cancella anche la Face List.

## Correzioni alla wiki

1. `modi.md`: ogni riga di `asHCEModes` ha cinque indirizzi, non tre. Mancano le due tabelle dei tasti.
2. `modi.md`: con il cavo USB, `HCE_ChangeHCEMode4Bootup` passa da `26` prima di `23`.
3. `modi.md`: l'ultimo modo salvato vale solo tra `2` e `18` o tra `1b` e `1d`. Il registratore (`19`) non è accettato.
4. `configurazione.md`: mancano molte scritture, perché la funzione salta a `ConfigSet` invece di chiamarla. Le voci sono nelle tabelle di questo file. Per esempio: `e`, `10`, `13`, `15`, `18`, `19`, `1c`, `1e`, `23`, `8`, `34`, `28`, `29`.
5. `file-su-scheda.md`: `i:\qa.txt` è letto entrando nelle impostazioni e accende una prova delle lingue.
6. `risorse.md`: `PW_RES.BIN` ora è decodificato.

## Domande aperte

- Quanto rumore c'è a ISO 6400? Il calcolo dell'esposizione lo prevede (vedi [esposizione.md](esposizione.md)), ma la resa si vede solo con una foto.
- La macchina si accende bene con `3c` = `13` o `17`? L'interfaccia di quei modi potrebbe avere icone mancanti.
- Face Tone e Face Retouch si perdono davvero allo spegnimento? Le loro funzioni scrivono solo in memoria.
- Che cosa significano 35, 40, 31 e 34 nel video?
- Quali filmati creati al computer sa riprodurre?
- Quale inclinazione reale corrisponde ai valori 1, 4 e 8?
- Come si calcola il codice dei nomi in `PW_RES.BIN`?

## Prove innocue da proporre

Si fanno con i soli menu della macchina:

1. Portare la saturazione fuori dal centro in Program: Soft e Vivid devono sparire dagli stili.
2. Scegliere 320×240 nei filmati: deve comparire 60 fps.
3. In riproduzione, disegnare una X e un cerchio sulla foto. La X apre la richiesta di cancellazione: rispondere **No**.
4. Tenere premuta la scorciatoia e inclinare la macchina nelle tre direzioni. Serve a completare la tabella "Air UI".
5. Registrare un filmato breve per ogni qualità e guardarne i dati al computer. Conferma formato, audio e bitrate reale.
6. Copiare sul computer la cartella `DATABASE` e `DCIM\frdb.db`, senza modificare la scheda. Permette di studiare i due database.

ISO 6400 e modi nascosti sono poi stati provati in RAM, senza scrivere nella configurazione.
