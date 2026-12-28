# Studio: taratura, configurazione, file speciali e fabbrica

Firmware ST500 globale 1008241. Studio iniziale, dalla sola lettura del codice. La copia della taratura via USB (strada B1) è stata provata dopo: [salva_taratura.py](prove-usb/salva_taratura.py).

- **Visto**: si legge nel codice.
- **Dedotto**: conclusione ragionevole, non scritta nel codice.
- **Non so**: resta aperto.

## In breve

1. **C'è un modo semplice per copiare i file di taratura sulla scheda**: tre file di testo vuoti, senza combinazioni di tasti (§1). **Visto** nel codice, da provare.
2. La taratura è in due posti: cinque file nella partizione interna `C:` e le voci di configurazione da 300 in su. Vanno salvati entrambi.
3. La configurazione è salvata in tre copie, **senza somma di controllo**.
4. L'azzeramento delle impostazioni tocca solo le voci 0–174. La taratura resta.
5. Esiste già una funzione che carica un look da un file di testo sulla scheda, ma nessuno la chiama (§6).
6. `aesetlscbin.txt`, `ANI_UPGRADE.TXT`, `C_IELOIS.HEX` e gli script di fabbrica scrivono davvero nella macchina: da non usare.

## 1. Salvare la taratura

### Passo A: i cinque file (consigliato per primo)

`AeDebugInit` `801cec08` gira una volta, al centesimo fotogramma dell'anteprima (`AeSdicViewYUVManipulation` `800063ac`). Se trova `aedebug.txt`, cerca altri nomi. Due di questi copiano la taratura **da `C:` alla scheda**:

| File sulla scheda | Funzione | Cosa copia |
|---|---|---|
| `aegetlscbin.txt` | `AeDebugGetLscBin` | `LSCLUT0.BIN`–`LSCLUT9.BIN`, quelli che esistono |
| `aegetdefectbin.txt` | `AeDebugGetDefectBin` | `DEFECTIVEPIXEL0`–`9.BIN` e `DEFECTIVEPIXVD0`–`9.BIN`, quelli che esistono |

Procedura:

1. Scheda formattata nella macchina e **senza altri file**.
2. Nella cartella principale: `aedebug.txt`, `aegetlscbin.txt`, `aegetdefectbin.txt`. Il contenuto non conta. **Mai `aesetlscbin.txt`**: fa l'opposto e scrive in `C:`.
3. Batteria carica. Accendi normalmente, in un modo di scatto, senza altri tasti e senza USB.
4. Aspetta una decina di secondi. Possono comparire "Get LSC Bin Finish!" e "Get Defect Bin Finish!".
5. Spegni, leggi la scheda dal computer e copia i `.BIN` in due posti.
6. **Togli subito i `.BIN` e i tre `.txt` dalla scheda.** Con i `.BIN` presenti, accendere con zoom Tele + mezzo scatto avvia un ripristino e poi li cancella.

Perché la considero di sola lettura: `AeDebugCopyDirectFsFile` apre l'origine in lettura, poi cancella e riscrive solo la destinazione sulla scheda. **Visto.** Resta la normale scrittura delle impostazioni allo spegnimento.

Controllo: LSC di almeno 812 byte; pixel difettosi = 4 + 8 × numero di pixel (§2). La copia non segnala gli errori, quindi le dimensioni vanno guardate.

### Passo B: le voci di configurazione

I file non bastano: nero, bianco del flash, fuoco, zoom, stabilizzatore, accelerometro e numero di serie sono nelle voci 300–821. Due strade:

**B1, via USB in sola lettura.** Se il client di [usb.md](usb.md) funziona, basta leggere la RAM: `gwE2PRomMap` è a `0x80006B98`, 1000 byte (`0x3E8`), un byte per numero di voce. È la strada che preferisco: nessun menu di servizio.

La stessa via può copiare **l'intera partizione della taratura**. `AppConfigMemAccess` e `AppGetMemMedia` (comandi `f1` + `f3`) leggono i settori logici, con questi tipi (**visto**): 2 = foto interne, 3 = A, 4 = B, **5 = C**, 7 = scheda. L'indirizzo è in byte dall'inizio della partizione. È una lettura: `f2` è il comando che scrive e non va mai usato. Il client attuale legge solo la RAM (tipo 1).

**B2, menu nascosto di servizio.** È la copia prevista dal costruttore, ma ha tasti pericolosi vicini. Funzioni `S_UpgradeFW` `80731a48` e `CheckAdjData` `80731620`.

1. Scheda vuota. Nessun `.ELF`, `FWUP.TXT` o `.BIN`: **con un `COLUMBUS_IEL*.ELF` il menu aggiorna subito, senza conferma.** USB scollegato, batteria sopra metà.
2. Accendi con **Power + mezzo scatto + zoom Wide**. Con la scheda vuota appare "File Name ERR". Rilascia tutto.
3. Tieni **Tele** circa 3 secondi, fino a "Please release the Tele button". Rilascia.
4. Appare "Tele : Back up / Wide : Restore / Pb : Exit". Premi **Tele**. **Mai Wide.**
5. Aspetta "PRESS POWER BUTTON" e spegni con Power.

Sulla scheda restano `config_data.txt` (1000 numeri decimali, uno per riga) e i cinque file. Scritture nella macchina: voce 0x2EF = 1 ("copiata ma non ripristinata", solo un promemoria) e 0x16 = 0 (uscita video). **Visto.** Se il file 0 o 1 risulta "NOT ADJUSTED", i file seguenti vengono saltati.

Nel menu non premere mezzo scatto (ripristino, poi cancellazione dei file dalla scheda) né Play (pagina "One Card", che modifica la voce 0x2E6).

**Non pubblicare queste copie**: contengono il numero di serie.

## 2. Formato dei file di taratura

### Pixel difettosi

`DEFECTIVEPIXEL0.BIN` e `DEFECTIVEPIXEL1.BIN` servono alle foto; `DEFECTIVEPIXVD0.BIN` e `DEFECTIVEPIXVD2.BIN` ad anteprima e video. Little endian. **Visto** in `RebuildDpcTable`, `CreateDefPixRes`, `AeModifyDefectBin`.

| Posizione | Tipo | Contenuto |
|---|---|---|
| 0 | u32 | Numero N di pixel |
| 4 + 8·i | u32 | X. Il bit 31 è un segnale: `CaptureDphcLoad` salta le voci iniziali che lo hanno |
| 8 + 8·i | u32 | Y |

- L'ordine è per riga, poi per colonna.
- 68 byte (`0x44`, cioè 8 pixel) = modello vuoto, "NOT ADJUSTED". Lo stato mostrato dipende anche dalla voce 0x2AE.
- Se manca o ha 0 pixel, `CaptureDphcLoad` **ferma la macchina** ("DPC file not found!", "DPC has 0 pixels!"). Prima prova `C:\DefectivePixel.BIN`. Dedotto: è un motivo in più per non toccare `C:`.
- I numeri 0/1 e 0/2 scelgono una tabella per modo del sensore. La corrispondenza esatta: non so.

### Ombreggiatura dell'obiettivo: `LSCLUT0.BIN`

| Posizione | Contenuto |
|---|---|
| 0–811 (`0x32C`) | Blocco di parametri del chip (`LscGetParamSize` = `0x32C`) |
| 8 e 10 | Due valori a 16 bit legati al centro o alla dimensione: `AeCheckLensShadingLut` ci somma il ritaglio X e Y. Dedotto |
| 300–555 | 64 parole da 32 bit; nei bit 8–18 un valore che non deve superare 2000 |
| 812 | 1 byte: percentuale di applicazione. Se manca si usa la voce 0x22D (80) |

- 788 byte (`0x314`) = modello vuoto. Sotto 812 byte `Init_LoadResource` **spegne la correzione**.
- `LscScaleLut` scala separatamente R, G e B. Dedotto: utile per un look con vignettatura o dominante ai bordi, agendo in RAM e non sul file.
- Il significato di ogni campo interno: non so.

### Altri file in `C:`

`FSP.BIN` è l'archivio delle impostazioni di piattaforma: parole a 16 bit, con `0xFAAC` all'inizio e alla fine come sola verifica (`AppCsRestore`). `cd.iso` è il programma per PC. `B:\USP.BIN` ha lo stesso formato.

## 3. Come è salvata la configurazione

**Tabella** `records` `800602F8`: 900 voci da 10 byte = valore, minimo, massimo, predefinito, dimensione (1 o 2 byte). **Mappa** `gwE2PRomMap` `80006B98`: gli stessi valori, un byte per numero; le voci da 2 byte occupano anche il numero seguente.

| Blocchi dell'area utente | Byte | Contenuto |
|---|---|---|
| 0, 1, 2 | 0–0xD2 | Impostazioni, tre copie uguali |
| 3, 4, 5 | 0x12C–0x335 | Taratura, tre copie |
| 6, 7, 8 | 0x2E4–0x335 | Dati di fabbrica, tre copie |

- **Lettura** (`NAND_ReadBlock`, `SubNandRead_Block`): prende la prima copia leggibile. Non le confronta.
- **Validità**: solo byte 0 = `0x51` e 1 = `0xAE`. Se sbagliati, `ConfigLoadAll` ripristina le voci 0–174 e rilegge comunque la taratura.
- **Valori fuori limite**: tornano al predefinito, voce per voce.
- **Scrittura**: `ConfigSet` cambia solo la RAM. `ConfigSaveAll` scrive se qualcosa è cambiato: allo spegnimento (`PowerOffCoach`), all'uscita dalle impostazioni, negli aggiornamenti.
- **Azzeramento** (`ConfigReset`): voci 0–174, tranne 2, 0x5B, 0x5C e 0x5F. `SetResetAll` conserva anche lingua, uscita video, fuso e ora legale.

Conseguenza utile (dedotto): togliere la batteria a macchina accesa evita il salvataggio delle modifiche fatte in RAM.

## 4. Significato delle voci

Ultima colonna: **V** visto, **D** dedotto, **?** incerto. Predefiniti e limiti sono letti dalla tabella e sono sempre certi.

### Impostazioni (0–174, azzerabili)

| Voce | Hex | Significato | Predef. | Limiti | Byte | |
|--:|---|---|--:|---|--:|:-:|
| 0 | `0x0` | Primo byte di validità (0x51). La lettura attribuita dalla wiki è un falso positivo: l'argomento era calcolato | 81 | 0–255 | 1 | V |
| 2 | `0x2` | Anno impostato | 2009 | 0–2050 | 2 | V |
| 4 | `0x4` | Numero di cartella DCF (100–999) | 100 | 0–999 | 2 | V |
| 6 | `0x6` | Ultimo numero di file (0–9999) | 0 | 0–9999 | 2 | V |
| 8 | `0x8` | Scena scelta (`SetSceneMode`) | 0 | 0–13 | 1 | V |
| 9 | `0x9` | Dimensione video (0–3; valori oltre 3 tornano a 0) | 0 | 0–5 | 1 | V |
| 10 | `0xA` | Fotogrammi al secondo del video (indice 0–2) | 1 | 0–3 | 1 | V |
| 11 | `0xB` | Stabilizzatore video (`GetSysStabilizer`) | 0 | 0–1 | 1 | V |
| 12 | `0xC` | Audio del video muto (`GetSysVoiceMute`) | 0 | 0–1 | 1 | V |
| 13 | `0xD` | Numerazione file: serie o azzeramento (`SetFileName`). Quale valore sia quale, non so | 1 | 0–1 | 1 | V |
| 14 | `0xE` | Spegnimento automatico: 0 mai, 1 = 60 s, 2 = 180 s, 3 = 300 s, 4 = 600 s (`gulAutoPowerOffTimeSec`) | 2 | 0–4 | 1 | V |
| 15 | `0xF` | Lingua (0–25) | 0 | 0–25 | 1 | V |
| 16 | `0x10` | Formato data | 3 | 0–3 | 1 | V |
| 17 | `0x11` | Data stampata sulla foto (0–2) | 0 | 0–2 | 1 | V |
| 19 | `0x13` | Luce ausiliaria AF | 1 | 0–1 | 1 | V |
| 20 | `0x14` | Volume (0–3) | 2 | 0–3 | 1 | V |
| 21 | `0x15` | Luminosità schermo | 0 | 0–3 | 1 | V |
| 22 | `0x16` | Standard video in uscita (NTSC/PAL) | 0 | 0–1 | 1 | V |
| 23 | `0x17` | Anteprima dopo lo scatto (`SetQuickView`); 0 accelera gli scatti in serie | 1 | 0–3 | 1 | V |
| 24 | `0x18` | Tipo di collegamento USB | 0 | 0–2 | 1 | V |
| 25 | `0x19` | Immagine d'avvio; 2 = immagine utente `B:\IMG01234.JPG` | 0 | 0–3 | 1 | V |
| 26 | `0x1A` | Suono d'avvio | 0 | 0–3 | 1 | V |
| 27 | `0x1B` | Suono dell'otturatore | 1 | 0–3 | 1 | V |
| 28 | `0x1C` | Risparmio schermo | 0 | 0–1 | 1 | V |
| 29 | `0x1D` | Suono dei tasti | 3 | 0–3 | 1 | V |
| 30 | `0x1E` | Suono AF | 1 | 0–1 | 1 | V |
| 31 | `0x1F` | Area AF (0–4); 3 = inseguimento | 0 | 0–4 | 1 | V |
| 35 | `0x23` | Suono autoscatto | 1 | 0–1 | 1 | V |
| 36 | `0x24` | Rosso personalizzato; 8 = neutro | 8 | 0–16 | 1 | V |
| 37 | `0x25` | Verde personalizzato; 8 = neutro | 8 | 0–16 | 1 | V |
| 38 | `0x26` | Blu personalizzato; 8 = neutro | 8 | 0–16 | 1 | V |
| 39 | `0x27` | ISO (indice; 0 = automatico) | 0 | 0–8 | 1 | D |
| 40 | `0x28` | Bilanciamento: 0 auto, 1 sole, 2 nuvolo, 3 e 4 fluorescenza, 5 tungsteno, 6 personalizzato (il 6 è dedotto) | 0 | 0–6 | 1 | V |
| 41 | `0x29` | Compensazione esposizione; 6 = 0 EV | 6 | 0–12 | 1 | V |
| 42 | `0x2A` | Dimensione foto | 2 | 0–9 | 1 | V |
| 43 | `0x2B` | Qualità JPEG | 1 | 0–2 | 1 | V |
| 44 | `0x2C` | Misurazione | 0 | 0–2 | 1 | V |
| 45 | `0x2D` | Effetto colore (0–7) | 0 | 0–7 | 1 | V |
| 46 | `0x2E` | Nitidezza (0–4); 2 = centro | 2 | 0–4 | 1 | V |
| 47 | `0x2F` | Effetto cornice (`Cmd_Effect` 3). Azzerato all'avvio | 0 | 0–9 | 1 | V |
| 48 | `0x30` | Effetto fuori fuoco (`Cmd_Effect` 1). Azzerato all'avvio | 0 | 0–4 | 1 | V |
| 49 | `0x31` | Effetto composito (`Cmd_Effect` 2). Azzerato all'avvio | 0 | 0–4 | 1 | V |
| 52 | `0x34` | Flash nel modo Programma | 1 | 0–6 | 1 | V |
| 53 | `0x35` | Flash nel modo Notte (`08`) | 0 | 0–6 | 1 | V |
| 58 | `0x3A` | Modo di scatto meno 2 (`SetCaptureMode`) | 0 | 0–24 | 1 | V |
| 60 | `0x3C` | Ultimo modo usato, ripreso all'accensione | 2 | 0–30 | 1 | V |
| 61 | `0x3D` | Volume in riproduzione (0–30) | 20 | 0–30 | 1 | V |
| 62 | `0x3E` | Usato all'uscita dal modo `04` per l'avviso sulla riproduzione. Significato non chiaro | 0 | 0–1 | 1 | ? |
| 78 | `0x4E` | Letta solo da `AudioComm_CtrlSound`; se 0, livello diverso. Probabile residuo di altri modelli | 15 | 0–30 | 1 | D |
| 80 | `0x50` | Letta solo da `AudioComm_CtrlSound`; se 0, livello diverso. Probabile residuo di altri modelli | 0 | 0–1 | 1 | D |
| 87 | `0x57` | Letta solo da `AudioComm_CtrlSound`; se 0, livello diverso. Probabile residuo di altri modelli | 0 | 0–1 | 1 | D |
| 88 | `0x58` | Tempo manuale (indice 0–9) | 0 | 0–9 | 1 | V |
| 89 | `0x59` | Diaframma (indice 0–2) | 0 | 0–2 | 1 | V |
| 91 | `0x5B` | Prova di produzione, chiave 1 (0x51) | 0 | 0–255 | 1 | V |
| 92 | `0x5C` | Prova di produzione, chiave 2 (0xAE) | 0 | 0–255 | 1 | V |
| 95 | `0x5F` | Gruppo di soglie batteria: 0 = voci 0x2FB–0x2FF, altro = 0x300–0x304. `InitPreBootProc1` la porta sempre a 2 | 2 | 0–2 | 1 | V |
| 100 | `0x64` | Effetto scena, campo `sSysSet+0x1e`. Azzerato all'avvio | 0 | 0–9 | 1 | ? |
| 104 | `0x68` | Effetto scena, campo `sSysSet+0x20`; se diverso da 0 spegne i volti. Azzerato all'avvio | 0 | 0–1 | 1 | ? |
| 105 | `0x69` | Interruttore di saturazione (0/1, `SetSaturation`) | 0 | 0–1 | 1 | V |
| 106 | `0x6A` | Contrasto (0–4); 2 = centro | 2 | 0–4 | 1 | V |
| 107 | `0x6B` | Livello di saturazione (0–4); 2 = centro | 2 | 0–4 | 1 | V |
| 110 | `0x6E` | Informazioni sullo schermo (0–4) | 0 | 0–4 | 1 | V |
| 112 | `0x70` | Zona di messa a fuoco nel modo antimosso `04` | 0 | 0–1 | 1 | V |
| 121 | `0x79` | Flash nel modo Smart Auto (`05`) | 1 | 0–6 | 1 | V |
| 122 | `0x7A` | Zona di messa a fuoco nel modo Video (`18`) | 0 | 0–2 | 1 | V |
| 123 | `0x7B` | Zona di messa a fuoco nel modo Programma (`03`) | 0 | 0–3 | 1 | V |
| 124 | `0x7C` | Flash nel modo Ritratto (`09`) | 2 | 0–6 | 1 | V |
| 125 | `0x7D` | Flash nel modo Facile (`02`) | 1 | 0–6 | 1 | V |
| 126 | `0x7E` | Zona di messa a fuoco nel modo Facile (`02`) | 0 | 0–1 | 1 | V |
| 127 | `0x7F` | Flash nel modo Bambini (`0a`) | 0 | 0–6 | 1 | V |
| 128 | `0x80` | Flash nel modo modo `16` | 1 | 0–6 | 1 | V |
| 129 | `0x81` | Zona di messa a fuoco nel modo modo `16` | 0 | 0–3 | 1 | V |
| 131 | `0x83` | Tipo di scatto (0–5); 2 = raffica veloce (dimensione forzata a 8, ISO auto). `PowerOffCoach` lo riporta a 0 | 0 | 0–5 | 1 | D |
| 132 | `0x84` | Posizione nel menu, modi `02`, `04`, `18` | 0 | 0–5 | 1 | V |
| 133 | `0x85` | Posizione nel menu, modo `03` | 0 | 0–5 | 1 | V |
| 134 | `0x86` | Posizione nel menu, modi `05`–`15` | 0 | 0–5 | 1 | V |
| 137 | `0x89` | Scena salvata (`HceModeInit`) | 0 | 0–23 | 1 | D |
| 138 | `0x8A` | Stile Photo Styler (0–9); 9 = RGB personalizzato | 0 | 0–9 | 1 | V |
| 140 | `0x8C` | ACB, contrasto automatico | 0 | 0–1 | 1 | V |
| 141 | `0x8D` | Flash nel modo Beauty Shot (`06`) | 0 | 0–6 | 1 | V |
| 143 | `0x8F` | Stabilizzatore ottico (0–2) | 1 | 0–2 | 1 | V |
| 144 | `0x90` | Riconoscimento volti | 0 | 0–7 | 1 | V |
| 146 | `0x92` | Descrizione dei tasti funzione | 0 | 0–1 | 1 | V |
| 147 | `0x93` | Forza della vibrazione (0–2) | 1 | 0–2 | 1 | V |
| 148 | `0x94` | Tipo di scatto nel modo Bambini | 0 | 0–1 | 1 | V |
| 149 | `0x95` | Flash nel modo Angle Shot (`07`) | 1 | 0–6 | 1 | V |
| 152 | `0x98` | Griglia (0–3) | 0 | 0–3 | 1 | V |
| 153 | `0x99` | Rotazione automatica | 1 | 0–1 | 1 | V |
| 157 | `0x9D` | Programma per PC incorporato (`cd.iso`) | 1 | 0–1 | 1 | V |
| 159 | `0x9F` | Copia della voce 0x90, ripresa all'avvio | 0 | 0–5 | 1 | V |
| 161 | `0xA1` | Vista a gesti | 1 | 0–1 | 1 | V |

### Impostazioni che sopravvivono all'azzeramento (175–210)

| Voce | Hex | Significato | Predef. | Limiti | Byte | |
|--:|---|---|--:|---|--:|:-:|
| 175 | `0xAF` | Bianco personalizzato: guadagno rosso, anteprima. Oltre 4000 si usa 480 | 65535 | 0–65535 | 2 | V |
| 177 | `0xB1` | Bianco personalizzato: guadagno blu, anteprima. Oltre 4000 si usa 380 | 65535 | 0–65535 | 2 | V |
| 179 | `0xB3` | Bianco personalizzato: guadagno rosso, **foto**. Oltre 4000 si usa 480 | 65535 | 0–65535 | 2 | V |
| 181 | `0xB5` | Bianco personalizzato: guadagno blu, **foto**. Oltre 4000 si usa 380 | 65535 | 0–65535 | 2 | V |
| 183 | `0xB7` | Fuso orario | 0 | 0–30 | 1 | V |
| 184 | `0xB8` | Ora legale | 0 | 0–1 | 1 | V |
| 185 | `0xB9` | Cestino | 0 | 0–1 | 1 | V |
| 186 | `0xBA` | Posizione nel menu, riproduzione | 0 | 0–6 | 1 | V |
| 188 | `0xBC` | Anno mostrato in diagnosi come data firmware | 2009 | 0–2050 | 2 | V |
| 190 | `0xBE` | Mese, come sopra | 1 | 1–12 | 1 | V |
| 191 | `0xBF` | Giorno, come sopra | 1 | 1–31 | 1 | V |
| 193 | `0xC1` | Taratura del tocco: `alpha_x` | 1 | 0–19 | 1 | V |
| 194 | `0xC2` | Taratura del tocco: `alpha_x` | 2 | 0–99 | 1 | V |
| 195 | `0xC3` | Taratura del tocco: `alpha_x` | 61 | 0–99 | 1 | V |
| 196 | `0xC4` | Taratura del tocco: `beta_x` | 10 | 0–19 | 1 | V |
| 197 | `0xC5` | Taratura del tocco: `beta_x` | 2 | 0–99 | 1 | V |
| 198 | `0xC6` | Taratura del tocco: `beta_x` | 82 | 0–99 | 1 | V |
| 199 | `0xC7` | Taratura del tocco: `delta_x, segno` | 1 | 0–10 | 1 | V |
| 200 | `0xC8` | Taratura del tocco: `delta_x, valore` | 26 | 0–99 | 1 | V |
| 201 | `0xC9` | Taratura del tocco: `alpha_y` | 10 | 0–19 | 1 | V |
| 202 | `0xCA` | Taratura del tocco: `alpha_y` | 0 | 0–99 | 1 | V |
| 203 | `0xCB` | Taratura del tocco: `alpha_y` | 15 | 0–99 | 1 | V |
| 204 | `0xCC` | Taratura del tocco: `beta_y` | 0 | 0–19 | 1 | V |
| 205 | `0xCD` | Taratura del tocco: `beta_y` | 28 | 0–99 | 1 | V |
| 206 | `0xCE` | Taratura del tocco: `beta_y` | 5 | 0–99 | 1 | V |
| 207 | `0xCF` | Taratura del tocco: `delta_y, segno` | 1 | 0–10 | 1 | V |
| 208 | `0xD0` | Taratura del tocco: `delta_y, valore` | 24 | 0–99 | 1 | V |
| 209 | `0xD1` | Dimostrazione schermo frontale (1 = attiva) | 0 | 0–1 | 1 | V |
| 210 | `0xD2` | Scrittura animazioni frontali in corso: se resta 1, avviso all'avvio | 0 | 0–1 | 1 | V |

Le voci 0xC1–0xC6 e 0xC9–0xCE si combinano a tre a tre: (a × 10000 + b × 100 + c), diviso una costante; se la prima è ≥ 10 il numero è negativo.

### Taratura e fabbrica (da 300)

| Voce | Hex | Significato | Predef. | Limiti | Byte | |
|--:|---|---|--:|---|--:|:-:|
| 300 | `0x12C` | PUNT (fuoco per passo di zoom): 0xAA = tarato | 255 | 0–255 | 1 | V |
| 301 | `0x12D` | PUNT: 11 valori con segno da 2 byte, 0x12D–0x142 | 65535 | 0–65535 | 2 | V |
| 391 | `0x187` | Defocus: segno dei primi 5 valori | 255 | 0–18 | 1 | V |
| 392 | `0x188` | Defocus: segno dei valori seguenti | 255 | 0–24 | 1 | V |
| 393 | `0x189` | Defocus: 11 valori da 1 byte, 0x189–0x193 | 255 | 0–255 | 1 | V |
| 398 | `0x18E` | Uno degli 11 valori di defocus (0x18E) | 255 | 0–255 | 1 | V |
| 400 | `0x190` | Uno degli 11 valori di defocus (0x190). La lettura da `PM_SerialCheck` nella wiki sembra un falso positivo: lì 400 è una pausa | 255 | 0–255 | 1 | D |
| 403 | `0x193` | Ultimo valore di defocus | 255 | 0–255 | 1 | V |
| 408 | `0x198` | Gioco dello zoom: 0xAA = tarato | 255 | 0–255 | 1 | V |
| 410 | `0x19A` | Righe verticali: metà alta della firma 0x09071401 | 0 | 0–65535 | 2 | V |
| 412 | `0x19C` | Righe verticali: metà bassa della firma | 0 | 0–65535 | 2 | V |
| 414 | `0x19E` | Righe verticali: quante (0–8). Posizioni da 0x1A2, valori da 0x1B2 | 0 | 0–8 | 2 | V |
| 683 | `0x2AB` | Nero (OB): 0x88 riuscito, 0x44 solo anteprima, 0xFF fallito | 0 | 0–255 | 1 | V |
| 684 | `0x2AC` | Ombreggiatura LSC: 0x88 tarata, 0xFF no | 0 | 0–255 | 1 | V |
| 686 | `0x2AE` | Pixel difettosi: 0x88 tarati, 0xFF no | 0 | 0–255 | 1 | V |
| 720 | `0x2D0` | Bianco del flash: 0x77 = valido | 255 | 0–255 | 1 | V |
| 721 | `0x2D1` | Bianco del flash: verde (valido 200–1500, se no 550) | 65535 | 0–65535 | 2 | V |
| 723 | `0x2D3` | Bianco del flash: rosso (se no 415) | 65535 | 0–65535 | 2 | V |
| 725 | `0x2D5` | Bianco del flash: blu (se no 481) | 65535 | 0–65535 | 2 | V |
| 740 | `0x2E4` | Marchio dell'ispezione di fabbrica | 0 | 0–65535 | 2 | V |
| 742 | `0x2E6` | Passo "One Card" della catena di prova; 0xFF = nessuno | 255 | 0–255 | 1 | V |
| 743 | `0x2E7` | Copia del passo "One Card" | 255 | 0–255 | 1 | V |
| 748 | `0x2EC` | Stato usato da `adj_data_store` | 1 | 0–1 | 1 | D |
| 750 | `0x2EE` | Parametro di taratura LSC, scritto e mai letto con numero fisso | 1 | 0–1 | 1 | D |
| 751 | `0x2EF` | 1 = taratura copiata sulla scheda e non ancora ripristinata | 0 | 0–1 | 1 | V |
| 752 | `0x2F0` | Prova dell'orologio: anno di partenza | 2007 | 0–65535 | 2 | V |
| 754 | `0x2F2` | Prova dell'orologio: mese di partenza | 1 | 1–12 | 1 | V |
| 755 | `0x2F3` | Prova dell'orologio: giorno di partenza | 1 | 1–31 | 1 | V |
| 756 | `0x2F4` | Prova dell'orologio: minuti dalla mezzanotte di partenza | 0 | 0–1440 | 2 | V |
| 761 | `0x2F9` | Gioco dello zoom, valore con segno (predefinito −50) | −50 (65486) | 0–65535 | 2 | V |
| 768 | `0x300` | Soglia batteria: metà carica. È la soglia minima per aggiornare | 216 | 206–226 | 1 | V |
| 769 | `0x301` | Soglia batteria: carica bassa | 212 | 202–222 | 1 | V |
| 770 | `0x302` | Soglia batteria: quasi scarica | 208 | 198–218 | 1 | V |
| 771 | `0x303` | Soglia batteria: blocco (spegnimento) | 192 | 182–202 | 1 | V |
| 772 | `0x304` | Soglia batteria: minimo per accendersi | 195 | 185–205 | 1 | V |
| 773 | `0x305` | Stabilizzatore: dato 1 dei sensori di posizione | 0 | 0–65535 | 2 | V |
| 775 | `0x307` | Stabilizzatore: dato 2 dei sensori di posizione | 0 | 0–65535 | 2 | V |
| 777 | `0x309` | Stabilizzatore: dato 3 dei sensori di posizione | 0 | 0–65535 | 2 | V |
| 779 | `0x30B` | Stabilizzatore: dato 4 dei sensori di posizione | 0 | 0–65535 | 2 | V |
| 781 | `0x30D` | Stabilizzatore centrato: 0x88 | 0 | 0–255 | 1 | V |
| 783 | `0x30F` | Lingua cinese abilitata | 0 | 0–255 | 1 | V |
| 784 | `0x310` | Paese di fabbrica: 0 → lingua 0 e uscita 0; altro → lingua 6 e uscita 1 | 0 | 0–255 | 1 | V |
| 785 | `0x311` | Canali Wi-Fi ammessi (11–13) | 13 | 11–13 | 1 | V |
| 793 | `0x319` | Paese del firmware (1–2) | 1 | 1–2 | 1 | V |
| 795 | `0x31B` | Numero di serie: 15 caratteri, 0x31B–0x329. **Dato personale** | 0 | 0–255 | 1 | V |
| 810 | `0x32A` | Lunghezza del numero di serie | 15 | 0–15 | 1 | V |
| 811 | `0x32B` | Prodotto campione: avviso a ogni accensione | 0 | 0–1 | 1 | V |
| 812 | `0x32C` | Accelerometro: scostamento X | 0 | 0–255 | 1 | V |
| 813 | `0x32D` | Accelerometro: scostamento Y | 0 | 0–255 | 1 | V |
| 814 | `0x32E` | Accelerometro: scostamento Z | 0 | 0–255 | 1 | V |
| 815 | `0x32F` | Accelerometro: sensibilità X; 0xFF = non tarata | 255 | 0–255 | 1 | V |
| 816 | `0x330` | Accelerometro: sensibilità Y; 0xFF = non tarata | 255 | 0–255 | 1 | V |
| 817 | `0x331` | Accelerometro: sensibilità Z; 0xFF = non tarata | 255 | 0–255 | 1 | V |
| 820 | `0x334` | Versione dell'area di configurazione attesa | 2 | 2–2 | 1 | D |
| 821 | `0x335` | Versione dell'area di configurazione salvata: se diversa, "FW Version NG" | 0 | 0–2 | 1 | D |

### Voci usate ma assenti dalla wiki

La wiki segue solo `ConfigGet`/`ConfigSet`. L'esposizione passa da `AeHWGetConfig`/`AeHWSetConfig`, che chiamano le stesse voci.

| Voce | Hex | Significato | Predef. | Limiti | Byte | |
|--:|---|---|--:|---|--:|:-:|
| 192 | `0xC0` | Taratura copiata sulla scheda da un aggiornamento "full" | 0 | 0–1 | 1 | V |
| 500 | `0x1F4` | Nero: R, G, B (2 byte ciascuno) per 6 livelli di sensibilità, 0x1F4–0x217 | 0 | 0–65535 | 2 | V |
| 556 | `0x22C` | Esito dell'ultima taratura LSC | 0 | 0–255 | 1 | V |
| 557 | `0x22D` | Percentuale o numero di tabelle LSC: il codice usa la voce in entrambi i modi | 80 | 0–255 | 1 | D |
| 561 | `0x231` | Otturatore: tempi per diaframma, da 0x231 | 0 | 0–65535 | 2 | D |
| 660 | `0x294` | Diaframma: 2 valori, 0x294–0x295 | 0 | 0–255 | 1 | V |
| 681 | `0x2A9` | Guadagno 1 + 0x80 | 0 | 0–255 | 1 | V |
| 682 | `0x2AA` | Guadagno 2 + 0x80 | 0 | 0–255 | 1 | V |
| 685 | `0x2AD` | Otturatore: 0x88 = tarato | 0 | 0–255 | 1 | V |
| 687 | `0x2AF` | Flash: 0x88 = tarato | 0 | 0–255 | 1 | V |
| 688 | `0x2B0` | Diaframma: 0x88 = tarato | 0 | 0–255 | 1 | V |
| 689 | `0x2B1` | Guadagno: 0x88 completo, 0x44 solo il primo | 0 | 0–255 | 1 | V |
| 744 | `0x2E8` | Conteggio della prova di durata | 0 | 0–65535 | 2 | V |
| 746 | `0x2EA` | Conteggio della prova di durata, seconda parte | 0 | 0–65535 | 2 | V |
| 763 | `0x2FB` | Soglie batteria del gruppo 0 (0x2FB–0x2FF), non usate di norma | 142 | 100–200 | 1 | V |

## 5. Voci utili per i look

- **Stile, RGB, contrasto, saturazione, nitidezza**: 0x8A, 0x24–0x26, 0x6A, 0x6B, 0x2E. Scegliere uno stile diverso dal 9 riporta RGB a 8/8/8 e saturazione a 2 (`SetPhotoStylePicker`).
- **Bianco personalizzato**: 0xB3 e 0xB5 sono i guadagni usati nelle foto, 0xAF e 0xB1 quelli dell'anteprima. È una dominante continua, molto più fine degli RGB a 17 passi. Sopravvive all'azzeramento. La macchina la scrive già da sola con la misura del bianco: **un foglio colorato fotografato come "bianco" è già un look, senza toccare nulla**. Il dato è visto, la resa va provata.
- **Vignettatura**: percentuale LSC, §2.

## 6. File speciali sulla scheda

`MountMedia` `80740a68` controlla l'ordine: `FWUP.TXT`, `up.grade`, script di fabbrica, `WDM.txt`/`TestForte.txt`, tasti Tele + mezzo scatto, `DSC_Log.txt`, prodotto campione, `ANI_UPGRADE.TXT`.

### Scrivono nella macchina: mai

| File | Effetto |
|---|---|
| `FWUP.TXT` + `.elf` | Aggiornamento, con conferma. Vedi [aggiornamento.md](aggiornamento.md) |
| `up.grade` + `COLUMBUS_IEL*.ELF` | Accendendo con Play: aggiornamento **senza conferma** |
| `COLUMBUS_IEL.ELF`, `COLUMBUS_IELF.ELF`, `COLUMBUS_IELSMT.ELF` | Aggiornamento senza conferma dal menu nascosto |
| `C_IELOIS.HEX` | Riscrive il programma dello stabilizzatore: con `FWUP.TXT` di tipo `ois`, negli script, oppure all'avvio se un punto di prova della scheda elettronica (GPIO 0,2) è attivo |
| `ANI_UPGRADE.TXT` | **Cancella tutta la memoria dello schermo frontale**, poi cerca 85 immagini `.b18`. Se ne manca una si ferma, con la memoria già vuota (`FpgaBmpWrite`) |
| `aedebug.txt` + `aesetlscbin.txt` | Copia `LSCLUT0`–`9.BIN` dalla scheda a `C:` |
| `COLUMBUS_IEL_ADJ.TXT`, `COLUMBUS_IEL_DAT2.TXT`, `adjust6.txt`, `COLUMBUS_IEL_RTC.TXT` | Script di fabbrica (§7) |
| `CHECK_AFSTEP.TXT` | Attiva una prova di messa a fuoco |
| `RESET_ONECARD.TXT` | Solo dentro uno script: azzera i passi di prova, poi viene cancellato |
| `SampleProductOn.txt` / `SampleProductOff.txt` | Imposta la voce 0x32B e spegne. "On" fa apparire un avviso a ogni accensione; "Off" lo toglie |
| `DEFECTIVEPIX*.BIN`, `LSCLUT0.BIN` | Innocui da soli. Con Tele + mezzo scatto all'accensione vengono ripristinati e **cancellati dalla scheda** |
| `config_data.txt`, `COLUMBUS_IEL_Configdata.txt` | Letti solo da "Restore" e dagli script: sovrascrivono tutta la configurazione in RAM |
| `Tautology.txt` | Prova automatica continua: scatta e naviga da sola. Rischio di usura e di foto cancellate |

### Solo diagnosi o collegamento

| File | Effetto |
|---|---|
| `WDM.txt`, `TestForte.txt` | Con USB collegato: controllo remoto. Vedi [usb.md](usb.md) |
| `aedebug.txt` | Da solo abilita soltanto la ricerca degli altri `ae*.txt` |
| `aegetlscbin.txt`, `aegetdefectbin.txt` | Copia della taratura sulla scheda (§1) |
| `aeshowyrgb.txt`, `aelogwrite.txt`, `aegetflashtime.txt` | Valori sullo schermo, registro `aedebuglog.txt`, tempi del flash |
| `aeiso100.txt`, `aeiso100confirm.txt`, `aeprogramline.txt`, `aeprogramline1.txt`, `aelinearity_*.txt`, `aefindlscratio*.txt`, `aelsctest.txt`, `aedefecttest.txt`, `aeflashtable.txt`, `aeconfirmtable.txt` | Misure di laboratorio, che cambiano cosa fa lo scatto. `aeflashtable` e `aeconfirmtable` disattivano anche lo spegnimento automatico |
| `aelscoff.txt`, `aesuboff.txt`, `aeblackshutter.txt` | Spengono la correzione dell'ombreggiatura, la sottrazione del rumore, o provano l'otturatore |
| `DSC_Log.txt` | Aggiunge il registro eventi a `SAMSUNG_DSC_LOG_FILE.TXT`: accensioni, modi, **modifiche alla configurazione**, azzeramenti |
| `qa.txt` | Prova delle lingue quando si aprono le impostazioni |
| `ipc_d` | `save raw mode` o `load raw mode`. Legge solo se la funzione viene raggiunta: non ho verificato quando (`IPC_LoadDebugScript` `802045a4`) |

`aelscoff.txt` è interessante per i look (porta a 0 la percentuale LSC in RAM): senza correzione l'angolo resta scuro come una vecchia compatta. Tutti gli effetti `ae*` spariscono togliendo i file e riaccendendo, tranne `aesetlscbin.txt`. Dedotto: agiscono su variabili in RAM.

### Un caricatore di look già scritto, ma scollegato

`AwbGetRGB2YUV_CCGaimMatrixFromSDCard` `801e51e0` legge dalla scheda `AWBRGB2YUV.txt` (massimo 500 byte) e applica subito quattro gruppi di numeri. **Visto:**

| Nome nel file | Valori | Dove finiscono |
|---|--:|---|
| `iRGB2RGB` | 9 | Matrice colore (`AwbSetColorMatching`, `awbRGB2RGB_Capture`) |
| `wRgb2YuvDefault` | 6 | Conversione in luminosità e colore |
| `UV_Offset` | 2 | Spostamento Cb e Cr, cioè la dominante |
| `ChromaEnhace` (scritto così) | 5 | Rinforzo del colore |

**Nessuno la chiama**: nel file intero l'indirizzo compare solo nella tabella dei simboli. Mettere il file sulla scheda quindi non fa nulla. Resta la funzione più adatta ai look: in un firmware modificato basterebbe una chiamata, e il look diventerebbe un file di testo. La sintassi esatta è in `GetValueString` `801e58c4`, da studiare.

## 7. Fabbrica

### Modi

| Modo | Come si entra | Cosa fa |
|---|---|---|
| `0x25` prova di produzione | Voci 0x5B = 0x51 e 0x5C = 0xAE. Le scrive lo spegnimento con Wide + mezzo scatto | Lingua, uscita e data predefinite, prove dei componenti. **Cancella le foto interne all'ingresso** |
| `0x26` script | `COLUMBUS_IEL_ADJ.TXT` sulla scheda; oppure staccando l'USB con `COLUMBUS_IEL_DAT2.TXT` o `adjust6.txt` | `PM_Load` esegue un comando per riga |

### Comandi degli script

La tabella a `803700D0` ha 72 comandi. Formato: comando, spazio, parametri; `//` per i commenti.

- **Generali**: `adj_title dummy mode poweroff capture delete mount format effect set ae af delay upgrade_fw usb wait osd lcd coach key play video_out movie set_dzoom config_save fpga`
- **Taratura**: `adj_fct adj_control adj_ob adj_lens_shading adj_defect adj_sh_close adj_strobe_intensity adj_burnin adj_current_consumption adj_defocus adj_check adj_battery check_flash adj_data_store touch adj_ois adj_haptic accel_selftest accel_sensitivity accel_offset accel_check vert_line ir_check`
- **Dati**: `user_area demo_clip tour one_card sys_serial rtc rtc_manually compare_file data_copy configdata_backup wav_test check_signal dsp_version_check`
- **Fuoco**: `ev_af_step af_punt af_zoom af_etc af_af af_focus af_lens af_tilt af_led af_backlash`

`delete`, `format`, `upgrade_fw`, `sys_serial`, `config_save` e tutti gli `adj_*` modificano la macchina. Un comando sconosciuto ferma lo script con "COMMAND Err" fino allo spegnimento. `configdata_backup read` e `user_area` salvano la configurazione, ma mettono la macchina in modo di prova: §1 è meglio.

### Tasti

| Quando | Tasti | Effetto |
|---|---|---|
| Accensione | Power + mezzo scatto + Wide | Menu di servizio `S_UpgradeFW`. Il codice accetta anche il valore grezzo 0 dello zoom, cioè Tele a fondo corsa |
| Accensione, con scheda | Tele + mezzo scatto | Ripristino della taratura dalla scheda |
| Accensione con Play, senza scheda | Wide + mezzo scatto | **Formatta la memoria interna** (`Card_MountInternalDrive`) |
| Spegnimento | Wide + mezzo scatto | **Azzera tutto, cancella le foto interne**, attiva la prova di produzione |
| Spegnimento | Tele + mezzo scatto | Toglie la dimostrazione dello schermo frontale |
| Accensione con Play | Tele, poi Power | Dimostrazione dello schermo frontale |

**Regola pratica: non toccare lo zoom insieme al mezzo scatto mentre si accende o si spegne.**

Nel menu di servizio, la sequenza Wide, Tele, SH2 e poi USB collegato espone una partizione interna come disco (Wide = A, Tele = B, mezzo scatto = C). Sarebbe la copia più completa, ma **il computer può scriverci**, e macOS scrive da solo quando monta un disco. Meglio la lettura dei settori di §1, B1.

## Correzioni alla wiki

| Pagina | Correzione |
|---|---|
| `configurazione.md` | Le voci 0 e 400 hanno letture attribuite per errore |
| `configurazione.md` | Mancano le voci usate tramite `AeHWGetConfig`/`AeHWSetConfig` (§4) |
| `configurazione.md` | `0x6B` è il livello di saturazione, `0x69` l'interruttore |
| `configurazione.md` | `0x2A`: anche `Cmd_Set` la scrive solo negli script di fabbrica, non nell'uso normale |
| `file-su-scheda.md` | `aegetlscbin.txt` e `aegetdefectbin.txt` copiano verso la scheda: non cambiano la taratura. L'avviso va tenuto su `aesetlscbin.txt` |
| `file-su-scheda.md` | `ANI_UPGRADE.TXT`: precisare che cancella prima di controllare le immagini |
| `file-su-scheda.md` | `AWBRGB2YUV.txt`: la funzione che lo legge non ha chiamanti |
| `modi.md` | Aggiungere il menu di servizio e la formattazione della memoria interna |

## Domande aperte

1. Campi interni di `LSCLUT0.BIN`, e sintassi esatta di `AWBRGB2YUV.txt`.
2. Quale tabella di pixel vale per quale modo del sensore.
3. Significato delle voci 0x3E, 0x64 e 0x68.
4. Se la voce 0x22D sia una percentuale o un conteggio: il codice la usa in due modi.
5. Se i valori grezzi dello zoom nel menu di servizio corrispondano davvero a Wide su questa macchina.

## Prove innocue da proporre

1. **Copia della taratura con i tre file di testo** (§1, passo A). È la prima da fare: serve comunque.
2. **Lettura della configurazione via USB** (§1, passo B1), dopo che il client USB ha risposto a `versione`.
3. **Look con il bianco**: misura del bianco su fogli azzurri, arancio e magenta chiari, stessa scena.
4. **Angoli scuri**: `aedebug.txt` + `aelscoff.txt`, una foto con e una senza.
