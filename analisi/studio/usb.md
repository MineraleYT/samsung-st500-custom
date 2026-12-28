# Studio: controllo remoto USB

Studio iniziale, dalla sola lettura del codice. Attivazione, scatto, scaricamento e scrittura in RAM sono stati provati dopo: vedi [prove-usb.md](prove-usb.md).

Come leggere le affermazioni:

- **Visto**: si legge nel codice. I passaggi delicati sono stati controllati anche nelle istruzioni macchina.
- **Dedotto**: è una conclusione ragionevole, ma non scritta nel codice.
- **Non so**: resta aperto.

Client di sola lettura: [`st500_usb.py`](st500_usb.py). Provato solo con un dispositivo finto.

## In breve

1. Il canale c'è davvero. In modalità 0 le richieste vendor arrivano ai comandi. **Visto.**
2. I numeri 2, 3 e 5 della wiki non sono indirizzi USB. Quelli veri sono `0x01` (verso la macchina) e `0x81` (verso il computer). **Visto.**
3. **Le foto non usano le curve 8, 9 e 10.** Allo scatto la curva viene ricaricata: 0, 3 o 4 secondo lo stile. Le 8, 9 e 10 servono ad anteprima e video. **Visto.** Conta anche per i firmware modificati.
4. Curva, matrice e spostamento vengono riletti a ogni foto. Per le foto basta quindi cambiarli in RAM, senza farli riapplicare (stili 7 e 8 esclusi per la matrice). **Visto** nel codice, **dedotto** l'effetto.
5. `0x9005` differisce da `0x100C` solo perché rifiuta un nome vuoto o già presente. `0x9006` è uguale a `0x100D`. **Visto.**
6. Tra un comando e l'altro serve una pausa: la macchina può cancellare la lunghezza del comando successivo. **Visto.**

## 1. Attivazione

### Percorso confermato

| Passo | Funzione | Cosa succede |
|--:|---|---|
| 1 | `S_CheckMode` `80002f4c` | Se `IsUsbConnected` non è 0, sceglie il modo `0x23` |
| 2 | `MountMedia` `80740a68` | Se la scheda esterna è montata e il modo è `0x23`, cerca `WDM.txt` o `TestForte.txt` e mette a 1 `TryConnectWDM` e `bWDMPCmode` |
| 3 | `HCE_ChangeHCEMode4Bootup` `80738d40` | Scollega l'USB, torna al modo salvato, imposta la modalità 0 e ricollega |
| 4 | stessa funzione | Avvia bianco ed esposizione, **apre l'obiettivo** e passa all'anteprima `0x40` |

**Visto.** Basta che il file esista: il contenuto non viene usato.

### Condizioni che la wiki non dice

- La scheda deve essere **esterna** (`sSMediaStatus+0x52` = 1). La memoria interna non basta.
- Se è attivo il modo demo (`ConfigGet(0xd1)` = 1), oppure `S_info+0x25` non è 0, il modo diventa 2 e il file non viene cercato.
- Prima di `WDM.txt` la macchina cerca `FWUP.TXT`, `up.grade` e uno script di regolazione. **La scheda deve contenere solo `WDM.txt`** e, se servono, le foto.
- Nello stesso tratto, zoom su tele e scatto a metà possono avviare `RestoreADJData`. Non toccare i tasti durante l'accensione.
- L'obiettivo si apre: lasciare libero lo spazio davanti.
- `TestForte.txt` ha qui lo stesso effetto di `WDM.txt`. Le funzioni `TestForte_*` non hanno chiamanti.
- Esiste una seconda strada: la voce di fabbrica "USB WDM" (`Cmd_Usb` caso 3, `Sub_Set_USBMode(0)`).

### Le richieste arrivano davvero?

Sì. **Visto**, in quest'ordine:

1. `UsbAgent` `80802630` (modalità 0) registra le richieste con `UsbRegisterReadSetupTransfers(phy, 4)`: solo il tipo vendor.
2. `UsbDeviceOnSetup` `802bce0c` guarda il tipo in `bmRequestType`. Per il tipo vendor segnala l'evento `0x200`.
3. `UsbDeviceReadSetup` `802bd258` aspetta quell'evento e copia gli 8 byte in `sSetup` `80a2a3e8`.
4. `UsbClientCommand` `80802c60` li divide in comando e parametro.
5. `CmdDispatcher` e `CommandDispatch` `807fb748` cercano il comando nella tabella `sAppCmd` `809abd88`.

Il thread che ascolta nasce solo **dopo `SET_CONFIGURATION`**. Di solito la invia il computer da solo. Non va ripetuta senza motivo.

Nel codice ci sono due funzioni `UsbAgent`. Quella a `807fa5b0` è la modalità 6 (disco e controllo) e registra anche le richieste di classe. In modalità 0 le richieste di classe non arrivano.

### Descrittori

| Campo | Valore in modalità 0 |
|---|---|
| VID, PID | `1fab`, `4343` |
| Configurazione | 1 |
| Interfaccia | 0, classe 0/0/0 |
| Endpoint | `0x01` bulk OUT, `0x81` bulk IN |
| Pacchetto | 512 byte in alta velocità, 64 in velocità piena |

`UsbCreateEndpointDesc` `802c01b8` trasforma il numero interno così: `indirizzo = (n & 1) << 7 | n >> 1`. Quindi 2 → `0x01`, 3 → `0x81`, 5 → `0x82`.

`0x82` viene aperto, ma **non compare nel descrittore**: dipende da `HceUsbWdmConfigEP2WRITE` `806ff89c`, che restituisce 0. **Visto.**

Dedotto: con classe 0/0/0 nessun sistema dovrebbe agganciare un proprio driver. Su Windows servirebbe WinUSB; su macOS e Linux dovrebbe bastare libusb.

## 2. Formato delle richieste

| Campo | Valore |
|---|---|
| `bmRequestType` | `0x40` verso la macchina, `0xC0` verso il computer |
| `bRequest` | ignorato; usare 0 |
| `wValue` | byte alto = comando, byte basso = parametro |
| `wIndex` | dato d'ingresso di 2 byte, solo con `0xC0` |
| `wLength` | lunghezza dei dati nella richiesta; 0 = dati via bulk |

I numeri sono little-endian, cioè con il byte basso per primo.

### I tre casi

| Caso | Ingresso | Risposta |
|---|---|---|
| `0xC0`, `wLength` ≠ 0 | i 2 byte di `wIndex` | sull'endpoint 0 |
| `0x40`, `wLength` ≠ 0 | i `wLength` byte inviati | se il comando risponde, arriva sul **bulk `0x81`** |
| `wLength` = 0 | bulk `0x01`, al massimo 64 byte per il primo blocco | bulk `0x81` |

Letto in `UsbClientRead` `80802e68` e `UsbClientWrite` `80802d70`.

### Trappole

- **La lunghezza deve essere esatta.** Con `0xC0` la macchina manda tutto quello che ha, senza guardare `wLength`.
- **Serve una pausa.** Con `0x40` la macchina conferma e *poi* azzera `wLength` nell'unica copia globale. Un comando inviato subito dopo può perdere la sua lunghezza. Il client aspetta 20 ms: è una scelta prudente, non un valore del firmware.
- **Mai due richieste insieme.** La copia della richiesta è una sola.
- **Un errore è muto.** Un comando sconosciuto o senza risposta, chiesto con `0xC0`, non dà STALL: scade il tempo. Lo stesso accade con `0x40` se il comando non legge dati.
- **Dopo un errore bisogna fermarsi.** Se il comando resta in attesa, blocca anche tutti i successivi. Il client non riprova.
- **La coda ha 100 posti.** Se si riempie, la macchina va in blocco (`OsSysHaltEx`).
- **Il buffer non viene azzerato.** I testi devono finire con un byte zero.
- Il bit 0 di `bmRequestType` (destinatario "interfaccia") fa trattare la richiesta come comando del disco. Usare sempre `0x40` e `0xC0`.

### Quando usare il bulk

I file, le miniature e le immagini (`93`, `99`, `98`) e i settori di memoria (`f3` tipi 2–8) mandano più blocchi. Vanno chiesti con `wLength` = 0.

Con `wLength` = 0 la macchina manda prima un pacchetto vuoto di conferma, poi i dati sul bulk.

## 3. I 209 comandi

Contati dalla tabella nel firmware: **209**. La colonna "legge ingresso" della wiki è giusta, ma non dice tutto. Dieci comandi leggono anche un secondo blocco ("poi…"). Altri leggono i dati per conto loro, pur avendo "no" ("legge da sé").

- **Ingresso**: byte letti. "par" = usa il byte basso di `wValue`.
- **Risposta**: byte rimandati. "testo+0" = testo con zero finale. "—" = nessuna.
- **Rischio**: **B** basso, **M** medio (cambia lo stato, di solito fino allo spegnimento), **A** alto (memoria permanente, componenti, file, blocchi). È un giudizio mio.
- Le lunghezze vengono dai gestori. Dove c'è scritto "struttura" non ho ricostruito i campi.
- Per tutti: indirizzi, puntatori o numeri sbagliati possono bloccare la macchina.

| Comando | Funzione | Ingresso | Risposta | Effetto | Rischio |
|---|---|---|---|---|:-:|
| `01` | `OnTransactionCompleted` `80802fd4` | — | — | Nulla: funzione vuota | B |
| `02` | `OnTransactionAborted` `80802fdc` | — | — | Annulla il trasferimento bulk in corso (`bUsbTxAbort`=1). È l'unico eseguito subito, senza coda | B |
| `03` | `OnGetParamLong` `8080369c` | 2: numero | 4 | Legge un parametro a 32 bit | B |
| `04` | `OnSetParamArray` `808031d4` | 6: numero, indice, quanti; poi blocco ≤1000 | — | Scrive un parametro a più valori | M |
| `05` | `OnGetParamArray` `8080324c` | 6: numero, indice, byte | quanti richiesti | Legge un parametro a più valori | B |
| `06` | `OnRestoreUsp` `8080325c` | — | — | `AppCsRestore(1)`: ripristina le impostazioni utente | A |
| `07` | `OnUpdateUsp` `8080327c` | — | 2 | Salva in modo permanente le impostazioni utente | A |
| `08` | `OnUpdateFsp` `808032a8` | — | 2 | Salva in modo permanente le impostazioni di fabbrica | A |
| `09` | `OnRevertFsp` `808032d4` | — | — | `AppCsRestore(0)`: ripristina le impostazioni di fabbrica | A |
| `0a` | `OnGetFreeParams` `80803488` | 2: primo; par = n | 2n | Legge n parametri liberi | B |
| `0b` | `OnSetFreeParams` `8080353c` | 2: primo; par = n; poi 2n | — | Scrive n parametri liberi | M |
| `0c` | `OnSetParam` `808035f0` | 4: numero, valore | — | Imposta un parametro a 16 bit | M |
| `0d` | `OnGetParam` `80803618` | 2: numero | 2 | Legge un parametro a 16 bit | B |
| `0e` | `OnSendHceMsg` `8080304c` | 2: messaggio; par = dato | — | Mette un messaggio nella coda HCE (tasti compresi) | A |
| `0f` | `OnSetTimer` `80803124` | 2: tempo; par = timer e tipo | — | Crea un timer HCE | M |
| `10` | `OnPowerOff` `80807b10` | — | — | Spegne | M |
| `11` | `OnConfigSys` `808036cc` | 1; par = 0/1/2 | — | Strato visibile (0), schermo (1), standard dello schermo (2) | M |
| `12` | `OnSetParamLong` `80803648` | 6: numero, valore a 32 bit | — | Imposta un parametro a 32 bit | M |
| `14` | `OnUartLibConfig` `808032f4` | 6: velocità e formato; par 0 = chiudi | — | Apre o chiude la seriale | A |
| `15` | `OnUartLibRead` `80803348` | 2: n | n | Legge dalla seriale; può restare in attesa | M |
| `16` | `OnUartLibWrite` `808033f0` | 2: n; poi n byte | — | Scrive sulla seriale | A |
| `17` | `OnLoadAwbCtLut` `808038dc` | par | — | Carica una tabella di temperatura colore | M |
| `18` | `OnI2cSend` `808053b4` | 4: registro, valore | — | Scrive su I2C | A |
| `19` | `OnI2cGet` `808053dc` | 2: registro | 2 | Legge un registro I2C | A |
| `1a` | `OnI2cConfig` `80805400` | 2; par = campi di bit | — | Configura l'accesso I2C | A |
| `1b` | `OnI2cWriteBurst` `80805430` | 4+n: indirizzo, n, dati | — | Scrive più byte su I2C | A |
| `1c` | `OnI2cReadBurst` `80805458` | 4: indirizzo, n | n × larghezza | Legge più byte da I2C | A |
| `1e` | `OnSetWbValues` `808038fc` | 6: tre guadagni | — | Imposta il bilanciamento del bianco | M |
| `1f` | `OnSetMode` `8080378c` | par = modo | — | Cambia modo (v. §4); alcuni valori riavviano | M |
| `20` | `OnSetAeMode` `808037c8` | par | — | Modo esposizione; con bit 7, guadagno automatico | M |
| `21` | `OnSetMeanBlackNoise` `80803810` | 2; par | — | Rumore medio del nero | M |
| `22` | `OnEnableIsspuBlock` `80803834` | 4: blocco, sì/no | — | Accende o spegne un blocco di elaborazione | M |
| `23` | `OnInitSensor` `8080385c` | par | — | Riavvia il sensore | A |
| `24` | `OnSetBle` `8080740c` | struttura | — | Compensazione del nero | M |
| `25` | `OnEdgeEnhancement` `80803894` | 2; par ff = filtro | — | Contorni | M |
| `26` | `OnSetWbMode` `8080392c` | par | — | Modo del bilanciamento del bianco | M |
| `27` | `OnGetWhiteBalance` `8080394c` | — | 6 | Legge i tre guadagni del bianco | B |
| `28` | `OnConfigAf` `80803974` | 8, oppure 4; par | — | Finestra (par 0) o soglie AF | M |
| `29` | `OnSetActiveTable` `80803b1c` | 4: tipo, tabella; par | — | Tabella attiva: 0 gamma, 1 contorni, 3 lente, 4 colore lente | M |
| `2a` | `OnGetAfValue` `80803ac8` | — | 8 | Due valori AF, parola alta prima | B |
| `2b` | `OnConfigBlackLevel` `80807430` | 48, struttura | — | Livello del nero, anteprima o foto | M |
| `2c` | `OnGetLumaHistogram` `80803bcc` | par | 2n+2 | Istogramma | B |
| `2d` | `OnGetWeightedLuma` `80803bf0` | — | 2 | Luminosità pesata | B |
| `2e` | `OnGetExposureValueStep` `80803c1c` | — | 2 | Passo di esposizione | B |
| `2f` | `OnSetExposureDeviation` `80803c48` | par | — | Correzione dell'esposizione | M |
| `30` | `OnPlaybackZoom` `80803d2c` | 8: rettangolo | — | Zoom in riproduzione | M |
| `31` | `OnLoadFontFile` `80807178` | nome | — | Carica un carattere | M |
| `32` | `OnTuneDisplay` `80807b30` | 5 | — | Regola lo schermo | M |
| `33` | `OnDisplayWindow` `808073cc` | 10; par | — | Finestra dello schermo | M |
| `35` | `OnConfigCounter` `80807198` | 8; par = canale, tipo | — | Configura un contatore PWM | A |
| `36` | `OnSetCounter` `80807214` | par = canale, sì/no | — | Avvia o ferma un contatore PWM | A |
| `37` | `OnGpioSelect` `80805308` | 1: piedino; par = porta | — | Sceglie la funzione di un piedino | A |
| `38` | `OnGpioConfig` `80805334` | 1; par | — | Direzione di un piedino | A |
| `39` | `OnGpioGet` `80805360` | 1; par | 2 | Legge un piedino | M |
| `3a` | `OnGpioSet` `80805388` | 1; par bit 7 = valore | — | Cambia un piedino | A |
| `3b` | `OnDrawText` `80803dcc` | 4: x, y; par = n; poi n byte | — | Scrive testo | M |
| `3c` | `OnDrawFile` `80803e78` | 48: nome[40], rettangolo; par | — | Disegna un file | M |
| `3d` | `OnSetGda` `80803d94` | 8; par | — | Attributi grafici (non piedini) | M |
| `3e` | `OnDrawShape` `80803d5c` | 8: rettangolo; par = forma | — | Disegna una forma | M |
| `3f` | `OnDrawTextId` `80803efc` | 6: testo, x, y; par | — | Scrive un testo numerato | M |
| `40` | `OnSetSensorWindow` `8080560c` | 10: finestra | — | Cambia la finestra del sensore | A |
| `41` | `OnConfigThumbnail` `80803f78` | struttura | — | Configura le miniature a schermo | M |
| `42` | `OnThumbnailShiftUp` `80803f34` | par = n | — | Scorre le miniature | M |
| `43` | `OnThumbnailShiftDown` `80803f54` | par = n | — | Scorre le miniature all'indietro | M |
| `44` | `OnGetFirstThumbnail` `80803fa4` | 2 (ignorati) | 2 | Prima miniatura mostrata | B |
| `45` | `OnSetOsdCLut` `808044f4` | 4: colore; par = voce | — | Tavolozza OSD | M |
| `46` | `OnSetImageSize` `80805644` | 4: larghezza, altezza; par | — | Dimensione dell'immagine | M |
| `47` | `OnSetFormatConvert` `80805694` | 24: variante, 9 coefficienti, spostamenti | — | **Matrice colore e spostamento**, applicati subito (v. §5) | M |
| `48` | `OnConfigSubWindowsAf` `808039c8` | 14; par | — | Zone AF | M |
| `49` | `OnGetSubWindowsAf` `80803a18` | par | 4+4·a·b | Contorni per zona AF | B |
| `4a` | `OnConfigHlRect` `8080557c` | 10; par | — | Configura un riquadro OSD | M |
| `4b` | `OnSetHlRect` `808055c8` | 8; par | — | Sposta un riquadro OSD | M |
| `4c` | `OnShowHlRect` `8080554c` | par | — | Mostra o nasconde un riquadro | M |
| `4d` | `OnLoadStringFile` `80804b3c` | nome | — | Carica un file di testi | M |
| `4e` | `OnSetChromaCorrection` `80805908` | 4 | — | Correzione cromatica in anteprima; spegne il rinforzo | M |
| `4f` | `OnSetChromaEnhancement` `80805984` | 10 | — | Rinforzo cromatico in anteprima; spegne la correzione | M |
| `50` | `OnCaptureAudioMessage` `80803fd0` | — | — | Registra un messaggio vocale (crea dati) | M |
| `51` | `OnStopRecording` `80803ff0` | 4 (ignorati) | 4: durata | **Ferma** la registrazione e ne dice la durata | M |
| `52` | `OnAudioConfig` `80804024` | 6; par | — | Configura l'audio | M |
| `53` | `OnPlayAudioMessage` `80804054` | — | — | Riproduce il messaggio vocale | M |
| `54` | `OnRecordPlayAudio` `80804074` | par | — | Registra o riproduce audio | M |
| `55` | `OnBeep` `80807c24` | 4: tono, durata | — | Emette un suono | B |
| `57` | `OnDpofAddJobRead` `80807550` | 4+testo | — | DPOF: aggiunge una stampa; risultato con `58` | M |
| `58` | `OnDpofAddJobWrite` `80807584` | — | 4 | DPOF: risultato di `57` | B |
| `59` | `OnDpofReadWriteFile` `808075d4` | 2; par = leggi/scrivi | — | DPOF: legge o scrive il file di stampa | A |
| `5a` | `OnDpofRelease` `808075f8` | par | — | DPOF: chiude | M |
| `5b` | `OnDpofRemoveJob` `80807618` | 4: lavoro | — | DPOF: toglie una stampa | M |
| `5c` | `OnDpofGetFirstJobInFile` `8080763c` | par | 4 | DPOF: primo lavoro | B |
| `5d` | `OnDpofGetNextJobRead` `8080766c` | 4: lavoro | — | DPOF: cerca il successivo; risultato con `5e` | B |
| `5e` | `OnDpofGetNextJobWrite` `80807698` | — | 4 | DPOF: risultato di `5d` | B |
| `5f` | `OnDpofInit` `80807598` | 12 | — | DPOF: prepara | M |
| `60` | `OnSetPreviewExposure` `808040a4` | par | — | Esposizione anteprima; bit 7 = passo diverso | M |
| `61` | `OnSetCaptureExposure` `808040e0` | par | — | Esposizione foto; come `60` | M |
| `62` | `OnConfigAeParams` `8080411c` | 6 | — | Parametri dell'esposizione automatica | M |
| `63` | `OnSetCcd` `80807b78` | par; legge da sé ≤1000 | — | Dati di temporizzazione del sensore | A |
| `64` | `OnGetPreviewExposure` `80804184` | par bit 7 | 2 | Esposizione anteprima | B |
| `65` | `OnGetCaptureExposure` `808041c4` | par bit 7 | 2 | Esposizione foto | B |
| `66` | `OnSetPreviewExpLimit` `80804204` | 2: minimo, massimo | — | Limiti dell'esposizione in anteprima | M |
| `67` | `OnSetCaptureExpLimit` `80804278` | 4: due coppie | — | Limiti dell'esposizione nella foto | M |
| `68` | `OnPipModeActivate` `80804978` | 2; par | — | Immagine nell'immagine | M |
| `69` | `OnGetDramImgParams` `80807ae0` | par | 16 | Indirizzo e misure di un'immagine in RAM | B |
| `6a` | `OnSetAwbCtc` `80804304` | struttura | — | Matrici di temperatura colore del bianco automatico | M |
| `6b` | `OnSetAwbWeightLuts` `80804330` | 64, poi un secondo blocco di 64 | — | Pesi del bianco automatico | M |
| `6c` | `OnPipLayerCreate` `808047f4` | 16; par | — | Crea uno strato | M |
| `6d` | `OnPipLayerDestroy` `80804868` | par (ignorato) | — | Elimina uno strato | M |
| `6e` | `OnPipLayerShow` `808048a4` | 2; par | — | Mostra uno strato | M |
| `6f` | `OnPipSetAttrib` `808048f4` | 20; par | — | Attributi di uno strato | M |
| `70` | `OnSensorShutterConfig` `80803020` | 4; par | — | Temporizzazione dell'otturatore | A |
| `71` | `OnConfigStrobePin` `80804388` | 12 | — | Piedini del flash | A |
| `72` | `OnConfigRER` `8080441c` | 8; par | — | Riduzione occhi rossi | A |
| `73` | `OnEnableRER` `80804494` | par | — | Occhi rossi sì/no | M |
| `74` | `OnConfigFlashTrigger` `808043d4` | 4 | — | Tempi del flash | A |
| `75` | `OnSetFlashTrigger` `808043fc` | par | — | Modo del flash | A |
| `76` | `OnSetCustomExposure` `80803c68` | 3; par; poi ≤100 | — | Esposizione personalizzata | M |
| `77` | `OnSetOsdDisplayAttr` `808044bc` | 10 | — | Attributi OSD | M |
| `78` | `OnOsdDrawFile` `80804564` | 50: finestra, nome[40], rettangolo | — | Disegna un file sull'OSD | M |
| `79` | `OnOsdDrawShape` `8080452c` | 10 | — | Disegna una forma sull'OSD | M |
| `7a` | `OnOsdTextOutId` `808046a0` | 8 | — | Testo numerato sull'OSD | M |
| `7b` | `OnOsdTextOut` `808045f0` | 6: x, y, n; poi n | — | Testo sull'OSD | M |
| `7c` | `OnOsdDrawTextId` `808047a0` | 16 | — | Testo numerato con colori | M |
| `7d` | `OnOsdDrawText` `808046d0` | 14 (n in quinta posizione); poi n | — | Testo con colori | M |
| `7e` | `OnDPOFSetHeaderParam` `808076ac` | 4+testo | — | DPOF: scrive l'intestazione | M |
| `7f` | `OnDPOFGetHeaderParam` `808076dc` | 2; par | testo+0 | DPOF: legge l'intestazione | B |
| `80` | `OnDpofGetPrevJobRead` `8080771c` | 4: lavoro | — | DPOF: cerca il precedente; risultato con `81` | B |
| `81` | `OnDpofGetPrevJobWrite` `80807748` | — | 4 | DPOF: risultato di `80` | B |
| `82` | `OnDpofSetJobParamInt` `8080775c` | 10: lavoro, campo, valore | — | DPOF: cambia un numero | M |
| `83` | `OnDpofGetJobParamIntRead` `8080779c` | 6: lavoro, campo | — | DPOF: cerca un numero; risultato con `84` | B |
| `84` | `OnDpofGetJobParamIntWrite` `808077d4` | — | 4 | DPOF: risultato di `83` | B |
| `85` | `OnDpofSetJobParamStr` `808077e8` | 6+testo | — | DPOF: cambia un testo | M |
| `86` | `OnDpofAddSrcToJobRead` `80807820` | 6+testo | — | DPOF: aggiunge un'immagine; risultato con `87` | M |
| `87` | `OnDpofAddSrcToJobWrite` `80807860` | — | 4 | DPOF: risultato di `86` | B |
| `88` | `OnDpofRemoveSrc` `80807874` | 8: lavoro, immagine | — | DPOF: toglie un'immagine | M |
| `89` | `OnDpofRemoveImage` `8080789c` | 6: lavoro, numero | — | DPOF: toglie un'immagine per numero | M |
| `8a` | `OnDpofGetImageData` `808078cc` | 2; par | 8 | DPOF: dati di un'immagine | B |
| `8b` | `OnDpofSetSrcParam` `80807910` | 6+testo | — | DPOF: cambia un dato dell'immagine | M |
| `8c` | `OnDpofGetFirstSrcRead` `80807948` | 4: lavoro | — | DPOF: prima immagine; risultato con `8d` | B |
| `8d` | `OnDpofGetFirstSrcWrite` `80807974` | — | 4 | DPOF: risultato di `8c` | B |
| `8e` | `OnDpofGetNextSrcRead` `80807988` | 4 | — | DPOF: immagine successiva; risultato con `8f` | B |
| `8f` | `OnDpofGetNextSrcWrite` `808079b4` | — | 4 | DPOF: risultato di `8e` | B |
| `90` | `OnDpofGetPrevSrcRead` `808079c8` | 4 | — | DPOF: immagine precedente; risultato con `91` | B |
| `91` | `OnDpofGetPrevSrcWrite` `808079f4` | — | 4 | DPOF: risultato di `90` | B |
| `92` | `OnGetCaptureImageSize` `80805504` | 2; par 1/2/3 | 4, 2, 4n | Misure: 1 foto, 2 numero di misure video, 3 elenco | B |
| `93` | `OnXmtFile` `80806a04` | par bit 0 (v. §4) | file intero, solo bulk | **Manda un file** in blocchi da 4096 | B |
| `95` | `OnRcvFile` `80806c60` | 4: dimensione, parola alta prima; poi il file | — | **Cancella e riscrive** il file scelto con `b1` | A |
| `96` | `OnDpofGetJobParamStr` `80807a08` | 4; par | testo+0 | DPOF: testo di un lavoro | B |
| `97` | `OnDpofGetSrcParam` `80807a44` | 4; par | testo+0 | DPOF: testo di un'immagine | B |
| `98` | `OnGetImage` `80806e7c` | — | immagine, solo bulk | Aspetta **senza limite** un'immagine in RAM: può bloccare il canale | M |
| `99` | `OnXmtThumbnail` `80806754` | par bit 0 | miniatura, solo bulk | Manda la miniatura EXIF | B |
| `9a` | `OnGetVideo` `8080723c` | qualsiasi | — | Nulla: stampa soltanto un messaggio | B |
| `9b` | `OnDpofIsContImageRead` `80807a80` | 8: lavoro, ?, immagine a +4 | — | DPOF: cerca un'immagine; risultato con `9c` | B |
| `9c` | `OnDpofIsContImageWrite` `80807acc` | — | 2 | DPOF: risultato di `9b` | B |
| `9d` | `OnGetAudioOverUsbCaps` `80807c4c` | — | 10 | Capacità audio via USB | B |
| `ab` | `OnSetDcfFreeChars` `808049c8` | testo; par = quale | — | Cambia le lettere libere dei nomi DCF; può far passare a una nuova cartella | M |
| `ac` | `OnSetNextDcfKey` `80804a04` | 4: cartella, file | — | Cambia la prossima numerazione | M |
| `ad` | `OnGetDcfInfo` `80804a48` | 2: oggetto | 8 | Cartella, file e tipo di un oggetto | B |
| `ae` | `OnSetFileType` `80804b18` | 2 | — | Tipo di file corrente | M |
| `b0` | `OnSetStatisticsPattern` `808072e4` | 2+dati | — | Schema delle statistiche | M |
| `b1` | `OnSetFileName` `80804b78` | testo | — | Nome del file corrente; copia senza limite | M |
| `b2` | `OnSetCurrentImage` `80804bb4` | 2: numero | — | Sceglie l'oggetto corrente | M |
| `b3` | `OnGetCurrentImage` `80804bd8` | — | 2 | Oggetto corrente | B |
| `b4` | `OnStatisticsEnable` `80807d10` | 12; par | — | Accende o spegne le statistiche | M |
| `b5` | `OnRegisterMedia` `80804c04` | 6 | — | Registra un tipo di memoria | A |
| `b6` | `OnGetStorageMediaStatus` `80804c30` | par 0/1 | 10 | 0: foto, scatti rimasti, spazio; 1: geometria. Altri valori: nessuna risposta | B |
| `b7` | `OnFormatStorageMedia` `80804d1c` | par | 2 | **Formatta la memoria corrente** | A |
| `b8` | `OnSetPath` `80804d8c` | testo | — | Percorso corrente; **può creare cartelle** | M |
| `b9` | `OnGetFileAttributes` `80804dac` | par bit 0 | 28 | Nome, attributi, dimensione e data di un file | B |
| `ba` | `OnFileOperation` `80804e40` | 2: operazione | 2 | Protegge, cancella, copia o rinomina; un'operazione cancella tutto | A |
| `bb` | `OnSetStatistics` `80807d3c` | legge da sé ≤4096 | — | Impostazioni delle statistiche | M |
| `bc` | `OnGetFirstFileAttributes` `80804ea0` | — | 28 | Primo file della cartella | B |
| `bd` | `OnGetNextFileAttributes` `80804f1c` | — | 28 | File successivo | B |
| `be` | `OnSetStatisticsGeometry` `80807d84` | 12+dati | — | Geometria delle statistiche | M |
| `bf` | `OnMountStorageMedia` `80804f98` | par = memoria | 2 | Monta una memoria e la rende corrente | A |
| `c1` | `OnSetImageProcessing` `80807c9c` | legge da sé ≤8192 | — | **Carica curva, matrice o filtro** (v. §5) | M |
| `c2` | `OnSetImageProcessingEnable` `80807ce4` | 12: filtro, modo, indice; par | — | Accende o spegne un filtro | M |
| `c7` | `OnSetCustomQTs` `808051b8` | legge da sé ≤129; par | — | Tabelle di compressione JPEG | M |
| `c8` | `OnSetEmulationParams` `80807c54` | legge da sé ≤8192 | — | Parametri di emulazione | M |
| `cb` | `OnSetClock` `8080730c` | 12: sei frequenze | — | Cambia le frequenze | A |
| `cc` | `OnGetClock` `80807384` | — | 14 | Legge le frequenze | B |
| `cf` | `OnButtonConfig` `80805464` | 6; par | — | Configura i pulsanti | M |
| `d0` | `OnQueryStatus` `80805028` | — | 4 | Stato e avvisi; **leggendo azzera** alcuni bit degli avvisi | B |
| `d2` | `OnUsbConnect` `8080552c` | par | — | Collega o scollega l'USB (taglia il canale) | M |
| `d3` | `OnSetUsbMode` `8080550c` | par = modalità | — | Cambia la modalità USB (taglia il canale) | M |
| `e0` | `OnPlaybackClipCmd` `8080315c` | 2; par | — | Comandi di riproduzione video | M |
| `e1` | `OnSetCompressionRatio` `80805064` | par | — | Compressione JPEG | M |
| `e2` | `OnSetSequenceLength` `80805084` | 2; par | — | Numero di scatti in sequenza | M |
| `e3` | `OnGetSequenceLength` `808050a8` | — | 2 | Numero di scatti in sequenza | B |
| `e4` | `OnSetImageExif` `808050d4` | 10; poi ≤1000 | — | Imposta un campo EXIF | M |
| `e5` | `OnGetImageExif` `808070ac` | 6: tre campi | n | Legge un campo EXIF | B |
| `e6` | `OnGetImageAttributes` `80805198` | — | 14 | Attributi dell'immagine corrente | B |
| `e7` | `OnConfigMovie` `80805258` | 4; par | — | Configura il video | M |
| `e8` | `OnGetImageExifReadCount` `80807164` | — | 4 | Lunghezza dell'ultima lettura `e5` | B |
| `e9` | `OnGetImageDateTime` `80805210` | — | 20 | Data EXIF | B |
| `ea` | `OnConfigDramCapture` `8080527c` | par | 4 | Configura la cattura in RAM e rimanda l'esito | M |
| `eb` | `OnConfigCapture` `80805230` | 2; par = voce | — | Configura lo scatto | M |
| `ec` | `OnConfigNin1Mode` `8080566c` | 8; par | — | Più immagini in una | M |
| `ed` | `OnConfirmStore` `8080529c` | par | — | Conferma o rifiuta il salvataggio | M |
| `ee` | `OnGetCaptureStatus` `808052bc` | par | 4 | Stato dello scatto; prova a riservare memoria | B |
| `ef` | `OnMonitorCmd` `80803104` | testo ≤64 con zero finale | — | Esegue un comando del monitor | A |
| `f0` | `OnSetPcVideoStreamCfg` `80807260` | par | — | Flusso video per il computer | M |
| `f1` | `OnConfigMemAccess` `808054a0` | 8: indirizzo, lunghezza; par = tipo | — | Prepara `f2`/`f3`; da solo non trasferisce | B |
| `f2` | `OnSetMem` `80805f08` | lunghezza di `f1` | — | Scrive in RAM o **sui settori**; tipo 11 = monitor | A |
| `f3` | `OnGetMem` `80806590` | — | lunghezza di `f1` | Legge RAM (tipo 1), settori (2–8) o risorse (10) | B |
| `f8` | `OnGetCoachVersion` `808052e4` | — | 10 | Versione | B |
| `f9` | `OnUpgradeFlashFromCard` `80807b58` | par | — | **Aggiorna il firmware** dalla scheda | A |
| `fa` | `OnSetLong` `80803074` | 8: indirizzo, valore | — | Scrive una parola a qualsiasi indirizzo | A |
| `fb` | `OnHostPostMessage` `80803088` | 8: messaggio, dato | — | Come `0e`, con numeri a 32 bit | A |
| `fd` | `OnEditImage` `80807280` | 8; par | — | Modifica l'immagine corrente | M |
| `fe` | `OnGetLongRead` `808030d8` | 4: indirizzo | — | Legge una parola; il valore si prende con `ff`. Indirizzo sbagliato = blocco | B |
| `ff` | `OnGetLongWrite` `808030f0` | — | 4 | Valore letto con `fe` | B |

### Dettagli dei comandi più utili

**`f8` versione.** 10 byte: `?? ?? 00 00 01 11 f1 a1 79 04`. I primi due sono la versione del processore. La previsione della wiki è confermata (`AppGetCoachVersion` `80050c04`).

**`d0` stato.** Due numeri da 16 bit. Codici nel byte basso del primo:

| Codice | Significato |
|---|---|
| `01` / `02` | trasferimento di memoria riuscito / fallito |
| `0a` | invio in corso |
| `0b` / `0c` | invio finito / fallito |
| `19` / `1a` | I2C riuscito / fallito |
| `1b` / `1c` | percorso valido / non valido |

La lettura azzera alcuni bit del secondo numero (maschera `0xaf00`). È quindi una lettura con un piccolo effetto.

**`fe` e `ff`.** `fe` riceve l'indirizzo e conserva il valore; `ff` lo rimanda. L'indirizzo deve essere multiplo di 4 e valido.

**`f1` e `f3`.** `f1` riceve indirizzo e lunghezza, con il tipo nel parametro. Con tipo 1, `f3` manda il blocco direttamente dalla RAM. Se si usa `0xC0`, `wLength` deve essere uguale alla lunghezza data a `f1`.

**`b9`, `bc`, `bd`: 28 byte.**

| Posizione | Contenuto |
|--:|---|
| 0 | esito, 16 bit |
| 4 | nome |
| 18 | attributi |
| 20 | dimensione, 32 bit |
| 24 | ora DOS |
| 26 | data DOS |

**`ee` stato dello scatto.** Due numeri da 16 bit: se si può scattare e `CaptureGetCaps(0x2d)`.

## 4. Scattare e scaricare

Sequenza ricavata dal codice; scatto e scaricamento sono stati provati dopo ([prove-usb.md](prove-usb.md)). Contiene comandi che cambiano lo stato, quindi non è nel client.

### Scatto

Il messaggio `0x5700` simula i pulsanti. I bit sono attivi quando valgono 0 (`HandleButtonMessage` `8072432c`):

| Parametro | Significato |
|--:|---|
| `0c` | rilasciato |
| `08` | premuto a metà |
| `00` | premuto a fondo |

Tutte le richieste sono `bmRequestType` = `40`, `wLength` = 2, dati `00 57`:

1. Controllare che la macchina sia in anteprima e che `ee` dica che si può scattare.
2. `wValue` = `0E08`: mezza corsa. Aspettare circa 1,5 s la messa a fuoco.
3. `wValue` = `0E00`: scatto.
4. Dopo circa 0,3 s, `wValue` = `0E0C`: rilascio.
5. Aspettare il salvataggio. Interrogare `d0` con calma, non più di due volte al secondo.

I tempi sono miei. Alcune funzioni leggono il tasto **fisico** (`IsSh1ButtonPressed`, `IsSh2ButtonPressed`): raffica e revisione rapida possono comportarsi in modo diverso.

L'alternativa `1f` con parametro `50` passa subito allo scatto, ma salta messa a fuoco ed esposizione della macchina. È meno adatta.

### Scaricamento

1. `b3`, risposta di 2 byte: numero dell'oggetto corrente. **Dedotto**: dopo lo scatto dovrebbe essere la foto nuova; va confrontato con il valore di prima.
2. `b9` con parametro 0, risposta di 28 byte: controllare nome e dimensione.
3. `93` con parametro 0 e `wLength` = 0.
4. Leggere dal bulk `0x81` **esattamente** la dimensione data da `b9`. La macchina manda blocchi da 4096 byte e **non segnala la fine** con un pacchetto vuoto.
5. `d0`: `0b` = finito, `0c` = errore.

`02` interrompe l'invio. Il bit 0 del parametro cambia la scelta: 0 = oggetto corrente, 1 = nome impostato con `b1`.

Attenzioni:

- Senza memoria montata, alcuni comandi sui file mandano la macchina in blocco ("NO MEDIA WAS SELECTED").
- `98` aspetta un'immagine senza limite di tempo. Se non arriva, il canale resta fermo.
- `b8` può creare cartelle.
- `95` cancella il file prima di riceverlo.

Più semplice e sicuro: scattare a mano, spegnere e leggere la scheda dal computer.

## 5. Cambiare il colore in RAM

### Scoperta: la curva della foto è un'altra

`AeSetPhotoStylerGamma` `801bcff4` carica 8, 9 o 10 quando si sceglie lo stile. Lo scatto però sostituisce la curva della foto:

1. `AeS1P2` `801c00e0` carica la curva 0 (`AeSetGammaCapture(0,0)`).
2. `CaptureOnFileCreate` `807e7170` chiama `HceCaptureDramManipulation` `806ffc5c`, prima dell'elaborazione dell'immagine.
3. Da lì `AeDramManipulationCapture` `801cf700` richiama `AeSetGammaCapture` `801bcf64` con lo stile.

| Stile | Anteprima e video | **Foto** |
|---|--:|--:|
| 0, 2, 5, 6, 8, 9 | 8 | **0** |
| 1, 3, 4 | 9 | **3** |
| 7 | 10 | **4** |
| Modo bellezza (stato 6), livelli 0/1/2 | — | **5 / 6 / 7** |

**Visto**, anche nelle istruzioni macchina. `AeSetGammaCapture` non guarda `AeGetAE_SMEAR_CHANGE`.

**Dedotto:** è questa la curva del JPEG. Dopo questo punto `HcePreIpuManipulation` è vuota e non ho trovato altre scritture della curva. Fa eccezione il ramo in cui il campo `+0x192` dello scatto non è 0: lì il punto 2 viene saltato. Resterebbe allora la curva 0. Non so quando accade.

Le curve della foto sono più chiare: con ingresso 512 la 0 dà 1955, la 8 dà 1574. Un firmware che cambia solo 8, 9 e 10 cambia quindi anteprima e video, **non le foto**.

### Matrice e spostamento

Anche questi vengono riletti a ogni foto: `AwbDramManipulationCapture` `801e7dc0` → `AwbISOColorReproduction` `801e4ecc` → `AwbSetColorConvert` `801e3748`. Quest'ultima legge `awbsColorConversion` e `awbCbCrOffset`. **Visto.**

`awbsColorConversion` `801fe97c` ha **11** voci, non 6. Ogni matrice occupa 18 byte (nove numeri a 16 bit).

| N. | Uso | Indirizzo |
|--:|---|---|
| 0 | Foto, sensibilità bassa (`SV` < `68`) | `801feb08` |
| 1 | Bianco e nero | `801febbc` |
| 2 | Negativo | `801fea68` |
| 3 | Foto con flash | `801feacc` |
| 4 | Video | `801feae0` |
| 5 | Anteprima | `801feaf4` |
| 6 | Uso non trovato | `801feab8` |
| 7 | Foto, `SV` `68`–`77` | `801feaa4` |
| 8 | Foto, `SV` `78`–`87` | `801fea90` |
| 9 | Foto, `SV` da `88` | `801fea7c` |
| 10 | Foto, luce "Fnac" | `801fea54` |

Tutte quelle a colori hanno oggi gli stessi valori. Per una resa uguale in ogni condizione bisogna cambiare **0, 3, 7, 8, 9 e 10** per le foto, **4** per il video e **5** per l'anteprima.

Con gli stili 7 e 8 `AwbISOColorReproduction` esce subito. La loro matrice viene applicata solo quando si sceglie lo stile.

`awbCbCrOffset` `801fea3c` ha sei coppie Cb, Cr a 16 bit: (0, 0), (−23, 20), (10, −5), (−3, −3), (−9, 14), (12, 0). Le coppie 1 e 2 sono usate dagli effetti. Le 3, 4 e 5 dagli stili con lo stesso numero. Gli altri stili usano la 0.

### Sequenza

Con la macchina ferma in anteprima:

1. Scegliere lo stile dal menu, per esempio Retrò (4).
2. Leggere e salvare i valori originali con `fe`/`ff` o `f1`/`f3`.
3. Scrivere i nuovi valori. Con `fa` si scrive una parola per volta: `40`, `wValue` = `FA00`, `wLength` = 8, poi indirizzo e valore.
4. Rileggere con `fe`/`ff`.
5. Scattare. Curva, matrice e spostamento nuovi dovrebbero valere **già per la foto successiva**.

Per il Retrò servono:

| Cosa | Dove | Dimensione |
|---|---|--:|
| Curva della foto (3) | `801d6b04 + 0xC00` = `801d7704` | 1024 byte |
| Curva di anteprima e video (9) | `801d6b04 + 0x2400` = `801d8f04` | 1024 byte |
| Spostamento (coppia 4) | `801fea4c` | 4 byte |
| Matrici | tabella sopra | 18 byte ciascuna |

Le matrici non sono tutte allineate a 4 byte. Con `fa` bisogna leggere la parola, cambiare solo la metà giusta e riscriverla.

Le curve sono condivise: cambiare la 3 cambia gli stili 1, 3 e 4. La forma in memoria è spiegata nella [wiki](../../wiki/stili-colore.md).

### Aggiornare anche l'anteprima

L'anteprima non rilegge le tabelle da sola. Tre modi:

| Modo | Come | Giudizio |
|---|---|---|
| Dal menu | Scegliere un altro stile e tornare | Il più sicuro. `SetPhotoStylePicker` riporta però al centro RGB, saturazione ed effetti, e salva le scelte |
| Rientrando nello scatto | Riproduzione, poi di nuovo scatto: `AwbStart` `801e70cc` richiama `AwbPhotoStyler` | Buono, non tocca le scelte salvate |
| Via USB | `ef` con testo `fc 0x801E3EC8 0x4` e zero finale: chiama `AwbPhotoStyler(4)` | Rischioso: gira in un thread diverso da quello normale |

In alternativa `c1` e `c2` caricano direttamente un filtro senza cambiare le tabelle:

| Filtro | Struttura per `c1`, numeri a 32 bit |
|---|---|
| Curva | `414`, `0a`, 2, modo, 0, poi 256 parole |
| Matrice | `2c`, `0f`, 6, modo, 0, poi 9 coefficienti e 2 spostamenti a 16 bit |

Poi `c2` con parametro 1 e dati {filtro, modo, 0}. Modi: `40` anteprima, `50` foto, `b0` video. **Per le foto non serve:** lo scatto ricarica curva e matrice dalle tabelle. Lo stesso limite vale per il comando `47`.

### Durata

Le tabelle fanno parte del programma caricato in RAM. All'accensione tornano originali. `ConfigSaveAll` salva le impostazioni, non le tabelle. **Visto** per il salvataggio, **dedotto** il resto.

Il firmware contiene una protezione della memoria (comandi `hmpp`, `hmpv`, `hmpoff`). Non so se copra queste tabelle.

## 6. PTP: `0x9005` e `0x9006`

Tutti e quattro passano per due sole funzioni: `PtpSendObjectInfoHandler` `807fce38` e `PtpSendObjectHandler` `807fd1f0`.

| Codice | Differenza |
|---|---|
| `0x100C` | Annuncia un file. Nessun controllo particolare sul nome |
| `0x9005` | Come sopra, ma chiama `PtpCheckValidEKSendFileObject` `80808128` |
| `0x100D` | Riceve il contenuto |
| `0x9006` | **Nessuna differenza** da `0x100D` |

Il controllo di `0x9005`:

1. Nome vuoto → risposta `0xA001`.
2. Se manca la barra iniziale, la aggiunge.
3. Se il file esiste già nell'elenco → risposta `0xA002`.
4. Altrimenti `0x2001` e prosegue come `0x100C`.

**Visto.** Sono quindi "invia un file con questo nome, ma non sostituire". "EK" fa pensare a Eastman Kodak, che usa questi codici per la stessa operazione. **Dedotto**, a memoria. Non sono comandi Samsung o Zoran nascosti.

Quando aggiunge la barra, la funzione riserva un byte in meno del necessario (`strlen + 1` invece di `strlen + 2`). È un difetto reale, **da non provare**.

Altro sul PTP: le richieste vendor sull'endpoint 0 in modalità 4 finiscono in `HcePtpVendor` `80703a14`, che non fa nulla fuori dalla modalità 7. Il canale di controllo non è quindi nascosto nel PTP normale.

## 7. Il client

[`st500_usb.py`](st500_usb.py) può inviare soltanto `f8`, `d0`, `fe`, `ff`, `f1` con tipo 1 e `f3`. Non contiene comandi di scrittura.

```
python3 st500_usb.py --simula prova                        controlli, senza macchina
python3 st500_usb.py elenco                                dispositivi Samsung collegati
python3 st500_usb.py versione                              f8
python3 st500_usb.py stato                                 d0
python3 st500_usb.py leggi 0x801fea3c                      fe + ff
python3 st500_usb.py copia awbCbCrOffset -o offset.bin     f1 + f3
```

Protezioni:

- accetta solo `1fab:4343` e una sola macchina;
- invia `f8` prima di tutto e si ferma se la risposta non è quella attesa;
- legge solo RAM, nei primi 16 MB, a indirizzi multipli di 4;
- aspetta 20 ms dopo ogni comando;
- dopo il primo errore non invia altro;
- non sovrascrive i file sul computer.

Il limite di 16 MB è **dedotto**: il programma occupa più di 8 MB e il firmware prevede solo 8, 16, 32, 64 o 128 MB.

Provato con il simulatore interno e con un finto pyusb: letture corrette, comandi vietati respinti, risposte corte, sbagliate o assenti gestite. **La simulazione segue la mia lettura del codice: non dimostra che la macchina risponda così.**

## Correzioni alla wiki

### `controllo-remoto-usb.md`

- **Endpoint.** "2", "3" e "5" sono numeri interni. Gli indirizzi sono `0x01`, `0x81` e `0x82`. Il terzo non è dichiarato nel descrittore.
- **`wLength` ≠ 0.** Non basta sempre a evitare il bulk. Se il comando riceve dati con `0x40` e risponde, la risposta esce dal bulk. Restano senza bulk i comandi `0xC0` con al massimo 2 byte d'ingresso in `wIndex`, e quelli `0x40` senza risposta.
- **`wLength` esatto.** Va scritto che deve coincidere con la risposta e che serve una pausa.
- **Attivazione.** Aggiungere: scheda esterna, niente modo demo, nessun file di aggiornamento, obiettivo che si apre.
- **Colonna "Dati in ingresso".** `63`, `bb`, `c1`, `c7` e `c8` hanno "no" ma leggono dati per conto loro.
- **`3d` (`OnSetGda`)** non riguarda i piedini del processore: imposta attributi grafici (`AppGrSetGda`).
- **`95`** cancella il file *prima* di ricevere quello nuovo.
- **`9a`** non legge un video: stampa soltanto un messaggio.
- **`51`** ferma la registrazione, oltre a dirne la durata.
- **`d0`** è una lettura, ma azzera alcuni avvisi.
- **`98`** può bloccare il canale.
- **Tipi di `f1`.** Il codice accetta tutti i tipi da 2 a 8, non solo 2–5 e 7. Non so a cosa corrispondano 6 e 8.
- **`fa` e colore.** La nota va completata: per le foto le tabelle vengono rilette da sole, per l'anteprima no.

### `stili-colore.md`

- **Errore importante:** "in questa versione si usano solo le curve 8, 9 e 10" vale per anteprima e video. Le foto usano 0, 3 e 4, più 5, 6 e 7 nel modo bellezza.
- La colonna "Curva di tono" va divisa in due: anteprima/video e foto.
- La tabella delle matrici ha 11 voci, non 6.
- Per uno stile coerente nelle foto non basta cambiare la matrice 0.

### `usb-ptp.md`

- `0x9005` e `0x9006` non sono "codice Samsung/Zoran": il codice li chiama "EK".
- La differenza di `0x9005`, segnata come non studiata, è il controllo su nome vuoto e file già presente.

## Domande aperte

1. La macchina compare davvero come `1fab:4343`?
2. La risposta a `f8` è quella attesa?
3. La curva del JPEG è davvero la 0, 3 o 4? Quando viene saltato `HceCaptureDramManipulation`?
4. Quanta RAM c'è? Il codice lo chiede al processore.
5. La protezione della memoria copre le tabelle del colore?
6. Dopo lo scatto l'oggetto corrente è la foto nuova?
7. Quali memorie sono i tipi 6 e 8 di `f1`?
8. Il tipo `10` di `f1` ha bisogno di un nome che `f1` non imposta: da dove arriva?
9. Le foto fatte senza pulsante fisico si comportano come le altre?

## Prove innocue da proporre

In ordine. Fermarsi al primo risultato inatteso.

**Prova A, senza USB.** Controlla la scoperta sulle curve. Con treppiede, luce fissa, esposizione, bianco e sensibilità bloccati, fare due foto alla stessa scena: stile Normale e stile Morbido. Confrontare le differenze di luminosità con le curve 0 e 3, poi con 8 e 9. Il Morbido cambia anche saturazione e resa, quindi conviene misurare una scala di grigi.

**Prova B, solo collegamento.** Scheda di riserva, batteria carica, solo un file vuoto `WDM.txt`. Collegare il cavo, accendere, eseguire `elenco`. Atteso: `1fab:4343`. Non invia comandi della macchina.

**Prova C, una lettura.** Eseguire `versione`. È il primo comando vero: 10 byte in lettura.

**Prova D, confronto con il firmware.** Copiare `awbCbCrOffset`, `awbsColorConversion`, `matrici` e `ulCapGamma`, poi confrontarli con i valori noti. Se coincidono, indirizzi e RAM sono confermati.

**Per tornare indietro:** spegnere, scollegare il cavo e cancellare `WDM.txt`. Se la macchina non risponde, togliere la batteria.

Le prove che scrivono in RAM o simulano lo scatto vanno decise dopo, con un accordo esplicito.
