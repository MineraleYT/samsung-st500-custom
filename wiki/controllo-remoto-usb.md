# Controllo remoto USB

[Inizio](README.md)

Il firmware contiene già il protocollo di controllo della piattaforma Zoran: 209 comandi per leggere e cambiare esposizione, colore, modo di lavoro, file e memoria. **Non serve un firmware modificato.** Attivazione, versione, stato, lettura della memoria, scatto, scaricamento e scrittura in RAM sono **provati sulla macchina** ([prove](../analisi/studio/prove-usb.md)); il resto è ricavato dal codice. Dettagli di ogni comando: [studio USB](../analisi/studio/usb.md).

## Come si attiva

1. Sulla scheda, nella cartella principale, c'è un file `WDM.txt` (basta che esista; vale anche `TestForte.txt`). Con il custom dalla 0.6 in poi non serve: basta USB su **Computer**.
2. Nelle impostazioni il collegamento USB è su **Auto** (voce `0x18` = 0). Con **Printer** la macchina lascia il controllo dopo pochi secondi e passa a PTP (visto).
3. La macchina viene accesa **con il cavo USB già collegato**; nelle prove riuscite con il tasto ▶ (`S_CheckMode` sceglie il modo `0x23`).
4. [`MountMedia`](camera/funzioni-03.md) trova il file e imposta `bWDMPCmode`.
5. [`HCE_ChangeHCEMode4Bootup`](modi/funzioni-01.md) torna all'ultimo modo usato, imposta la modalità USB 0 e si collega. Dal codice dovrebbe partire l'anteprima e aprirsi l'obiettivo; nelle prove con ▶ la macchina finisce invece nel modo `23` (computer), con piattaforma a `0` e senza anteprima. Dal codice succede anche accendendo con Power, finché il cavo è collegato, e i tasti normali non riportano allo scatto.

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

Richiesta di controllo USB sull'endpoint 0, letta da [`UsbClientCommand`](usb/funzioni-03.md):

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

[`CommandDispatch`](usb/funzioni-03.md) legge il dato d'ingresso se la colonna *Dati* dice "sì", esegue la funzione e rimanda tanti byte quanti ne indica il valore restituito. Il codice prevede gli stessi comandi sulla porta seriale interna, ma in questa versione è spento.

## Primo comando

`f8` ([`OnGetCoachVersion`](usb/funzioni-03.md)) legge soltanto. Richiesta: `bmRequestType=C0`, `wValue=F800`, `wLength=10`.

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
| `01` | [`OnTransactionCompleted`](usb/funzioni-03.md) | no | Modifica |
| `02` | [`OnTransactionAborted`](usb/funzioni-03.md) | no | Modifica |
| `03` | [`OnGetParamLong`](usb/funzioni-03.md) | sì | Lettura |
| `04` | [`OnSetParamArray`](usb/funzioni-03.md) | sì | Modifica |
| `05` | [`OnGetParamArray`](usb/funzioni-03.md) | sì | Lettura |
| `06` | [`OnRestoreUsp`](usb/funzioni-03.md) | no | **Rischio:** impostazioni permanenti |
| `07` | [`OnUpdateUsp`](usb/funzioni-03.md) | no | **Rischio:** impostazioni permanenti |
| `08` | [`OnUpdateFsp`](usb/funzioni-03.md) | no | **Rischio:** impostazioni permanenti |
| `09` | [`OnRevertFsp`](usb/funzioni-03.md) | no | **Rischio:** impostazioni permanenti |
| `0a` | [`OnGetFreeParams`](usb/funzioni-03.md) | sì | Lettura |
| `0b` | [`OnSetFreeParams`](usb/funzioni-03.md) | sì | Modifica |
| `0c` | [`OnSetParam`](usb/funzioni-03.md) | sì | Modifica |
| `0d` | [`OnGetParam`](usb/funzioni-03.md) | sì | Lettura |
| `0e` | [`OnSendHceMsg`](usb/funzioni-03.md) | sì | **Rischio:** simula eventi interni |
| `0f` | [`OnSetTimer`](usb/funzioni-03.md) | sì | Modifica |
| `10` | [`OnPowerOff`](usb/funzioni-03.md) | no | Modifica |
| `11` | [`OnConfigSys`](usb/funzioni-03.md) | sì | **Rischio:** configurazione di sistema |
| `12` | [`OnSetParamLong`](usb/funzioni-03.md) | sì | Modifica |
| `14` | [`OnUartLibConfig`](usb/funzioni-03.md) | sì | **Rischio:** porta seriale |
| `15` | [`OnUartLibRead`](usb/funzioni-03.md) | sì | Modifica |
| `16` | [`OnUartLibWrite`](usb/funzioni-03.md) | sì | **Rischio:** porta seriale |
| `17` | [`OnLoadAwbCtLut`](usb/funzioni-03.md) | no | Modifica |
| `18` | [`OnI2cSend`](usb/funzioni-03.md) | sì | **Rischio:** scrive sui componenti interni |
| `19` | [`OnI2cGet`](usb/funzioni-03.md) | sì | Modifica |
| `1a` | [`OnI2cConfig`](usb/funzioni-03.md) | sì | **Rischio:** configura il bus interno |
| `1b` | [`OnI2cWriteBurst`](usb/funzioni-03.md) | sì | **Rischio:** scrive sui componenti interni |
| `1c` | [`OnI2cReadBurst`](usb/funzioni-03.md) | sì | Modifica |
| `1e` | [`OnSetWbValues`](usb/funzioni-03.md) | sì | Modifica |
| `1f` | [`OnSetMode`](usb/funzioni-03.md) | no | Modifica |
| `20` | [`OnSetAeMode`](usb/funzioni-03.md) | no | Modifica |
| `21` | [`OnSetMeanBlackNoise`](usb/funzioni-03.md) | sì | Modifica |
| `22` | [`OnEnableIsspuBlock`](usb/funzioni-03.md) | sì | Modifica |
| `23` | [`OnInitSensor`](usb/funzioni-03.md) | no | **Rischio:** riavvia il sensore |
| `24` | [`OnSetBle`](usb/funzioni-03.md) | sì | Modifica |
| `25` | [`OnEdgeEnhancement`](usb/funzioni-03.md) | sì | Modifica |
| `26` | [`OnSetWbMode`](usb/funzioni-03.md) | no | Modifica |
| `27` | [`OnGetWhiteBalance`](usb/funzioni-03.md) | no | Lettura |
| `28` | [`OnConfigAf`](usb/funzioni-03.md) | sì | Modifica |
| `29` | [`OnSetActiveTable`](usb/funzioni-03.md) | sì | Modifica |
| `2a` | [`OnGetAfValue`](usb/funzioni-03.md) | no | Lettura |
| `2b` | [`OnConfigBlackLevel`](usb/funzioni-03.md) | sì | Modifica |
| `2c` | [`OnGetLumaHistogram`](usb/funzioni-03.md) | no | Lettura |
| `2d` | [`OnGetWeightedLuma`](usb/funzioni-03.md) | no | Lettura |
| `2e` | [`OnGetExposureValueStep`](usb/funzioni-03.md) | no | Lettura |
| `2f` | [`OnSetExposureDeviation`](usb/funzioni-03.md) | no | Modifica |
| `30` | [`OnPlaybackZoom`](usb/funzioni-03.md) | sì | Modifica |
| `31` | [`OnLoadFontFile`](usb/funzioni-03.md) | sì | Modifica |
| `32` | [`OnTuneDisplay`](usb/funzioni-03.md) | sì | Modifica |
| `33` | [`OnDisplayWindow`](usb/funzioni-03.md) | sì | Modifica |
| `35` | [`OnConfigCounter`](usb/funzioni-03.md) | sì | Modifica |
| `36` | [`OnSetCounter`](usb/funzioni-03.md) | no | Modifica |
| `37` | [`OnGpioSelect`](usb/funzioni-03.md) | sì | **Rischio:** piedini del processore |
| `38` | [`OnGpioConfig`](usb/funzioni-03.md) | sì | **Rischio:** piedini del processore |
| `39` | [`OnGpioGet`](usb/funzioni-03.md) | sì | Modifica |
| `3a` | [`OnGpioSet`](usb/funzioni-03.md) | sì | **Rischio:** piedini del processore |
| `3b` | [`OnDrawText`](usb/funzioni-03.md) | sì | Modifica |
| `3c` | [`OnDrawFile`](usb/funzioni-03.md) | sì | Modifica |
| `3d` | [`OnSetGda`](usb/funzioni-03.md) | sì | Modifica |
| `3e` | [`OnDrawShape`](usb/funzioni-03.md) | sì | Modifica |
| `3f` | [`OnDrawTextId`](usb/funzioni-03.md) | sì | Modifica |
| `40` | [`OnSetSensorWindow`](usb/funzioni-03.md) | sì | **Rischio:** sensore |
| `41` | [`OnConfigThumbnail`](usb/funzioni-03.md) | sì | Modifica |
| `42` | [`OnThumbnailShiftUp`](usb/funzioni-03.md) | no | Modifica |
| `43` | [`OnThumbnailShiftDown`](usb/funzioni-03.md) | no | Modifica |
| `44` | [`OnGetFirstThumbnail`](usb/funzioni-03.md) | sì | Lettura |
| `45` | [`OnSetOsdCLut`](usb/funzioni-03.md) | sì | Modifica |
| `46` | [`OnSetImageSize`](usb/funzioni-03.md) | sì | Modifica |
| `47` | [`OnSetFormatConvert`](usb/funzioni-03.md) | sì | Modifica |
| `48` | [`OnConfigSubWindowsAf`](usb/funzioni-03.md) | sì | Modifica |
| `49` | [`OnGetSubWindowsAf`](usb/funzioni-03.md) | no | Lettura |
| `4a` | [`OnConfigHlRect`](usb/funzioni-03.md) | sì | Modifica |
| `4b` | [`OnSetHlRect`](usb/funzioni-03.md) | sì | Modifica |
| `4c` | [`OnShowHlRect`](usb/funzioni-03.md) | no | Modifica |
| `4d` | [`OnLoadStringFile`](usb/funzioni-03.md) | sì | Modifica |
| `4e` | [`OnSetChromaCorrection`](usb/funzioni-03.md) | sì | Modifica |
| `4f` | [`OnSetChromaEnhancement`](usb/funzioni-03.md) | sì | Modifica |
| `50` | [`OnCaptureAudioMessage`](usb/funzioni-03.md) | no | Modifica |
| `51` | [`OnStopRecording`](usb/funzioni-03.md) | sì | Modifica |
| `52` | [`OnAudioConfig`](usb/funzioni-03.md) | sì | Modifica |
| `53` | [`OnPlayAudioMessage`](usb/funzioni-03.md) | no | Modifica |
| `54` | [`OnRecordPlayAudio`](usb/funzioni-03.md) | no | Modifica |
| `55` | [`OnBeep`](usb/funzioni-03.md) | sì | Modifica |
| `57` | [`OnDpofAddJobRead`](usb/funzioni-03.md) | sì | Modifica |
| `58` | [`OnDpofAddJobWrite`](usb/funzioni-03.md) | no | Modifica |
| `59` | [`OnDpofReadWriteFile`](usb/funzioni-03.md) | sì | Modifica |
| `5a` | [`OnDpofRelease`](usb/funzioni-03.md) | no | Modifica |
| `5b` | [`OnDpofRemoveJob`](usb/funzioni-03.md) | sì | Modifica |
| `5c` | [`OnDpofGetFirstJobInFile`](usb/funzioni-03.md) | no | Modifica |
| `5d` | [`OnDpofGetNextJobRead`](usb/funzioni-03.md) | sì | Modifica |
| `5e` | [`OnDpofGetNextJobWrite`](usb/funzioni-03.md) | no | Modifica |
| `5f` | [`OnDpofInit`](usb/funzioni-03.md) | sì | Modifica |
| `60` | [`OnSetPreviewExposure`](usb/funzioni-03.md) | no | Modifica |
| `61` | [`OnSetCaptureExposure`](usb/funzioni-03.md) | no | Modifica |
| `62` | [`OnConfigAeParams`](usb/funzioni-03.md) | sì | Modifica |
| `63` | [`OnSetCcd`](usb/funzioni-03.md) | no | **Rischio:** sensore |
| `64` | [`OnGetPreviewExposure`](usb/funzioni-03.md) | no | Lettura |
| `65` | [`OnGetCaptureExposure`](usb/funzioni-03.md) | no | Lettura |
| `66` | [`OnSetPreviewExpLimit`](usb/funzioni-03.md) | sì | Modifica |
| `67` | [`OnSetCaptureExpLimit`](usb/funzioni-03.md) | sì | Modifica |
| `68` | [`OnPipModeActivate`](usb/funzioni-03.md) | sì | Modifica |
| `69` | [`OnGetDramImgParams`](usb/funzioni-03.md) | no | Lettura |
| `6a` | [`OnSetAwbCtc`](usb/funzioni-03.md) | sì | Modifica |
| `6b` | [`OnSetAwbWeightLuts`](usb/funzioni-03.md) | sì | Modifica |
| `6c` | [`OnPipLayerCreate`](usb/funzioni-03.md) | sì | Modifica |
| `6d` | [`OnPipLayerDestroy`](usb/funzioni-03.md) | no | Modifica |
| `6e` | [`OnPipLayerShow`](usb/funzioni-03.md) | sì | Modifica |
| `6f` | [`OnPipSetAttrib`](usb/funzioni-03.md) | sì | Modifica |
| `70` | [`OnSensorShutterConfig`](usb/funzioni-03.md) | sì | **Rischio:** otturatore |
| `71` | [`OnConfigStrobePin`](usb/funzioni-03.md) | sì | **Rischio:** flash |
| `72` | [`OnConfigRER`](usb/funzioni-03.md) | sì | Modifica |
| `73` | [`OnEnableRER`](usb/funzioni-03.md) | no | Modifica |
| `74` | [`OnConfigFlashTrigger`](usb/funzioni-03.md) | sì | **Rischio:** flash |
| `75` | [`OnSetFlashTrigger`](usb/funzioni-03.md) | no | **Rischio:** flash |
| `76` | [`OnSetCustomExposure`](usb/funzioni-03.md) | sì | Modifica |
| `77` | [`OnSetOsdDisplayAttr`](usb/funzioni-03.md) | sì | Modifica |
| `78` | [`OnOsdDrawFile`](usb/funzioni-03.md) | sì | Modifica |
| `79` | [`OnOsdDrawShape`](usb/funzioni-03.md) | sì | Modifica |
| `7a` | [`OnOsdTextOutId`](usb/funzioni-03.md) | sì | Modifica |
| `7b` | [`OnOsdTextOut`](usb/funzioni-03.md) | sì | Modifica |
| `7c` | [`OnOsdDrawTextId`](usb/funzioni-03.md) | sì | Modifica |
| `7d` | [`OnOsdDrawText`](usb/funzioni-03.md) | sì | Modifica |
| `7e` | [`OnDPOFSetHeaderParam`](usb/funzioni-03.md) | sì | Modifica |
| `7f` | [`OnDPOFGetHeaderParam`](usb/funzioni-03.md) | sì | Modifica |
| `80` | [`OnDpofGetPrevJobRead`](usb/funzioni-03.md) | sì | Modifica |
| `81` | [`OnDpofGetPrevJobWrite`](usb/funzioni-03.md) | no | Modifica |
| `82` | [`OnDpofSetJobParamInt`](usb/funzioni-03.md) | sì | Modifica |
| `83` | [`OnDpofGetJobParamIntRead`](usb/funzioni-03.md) | sì | Modifica |
| `84` | [`OnDpofGetJobParamIntWrite`](usb/funzioni-03.md) | no | Modifica |
| `85` | [`OnDpofSetJobParamStr`](usb/funzioni-03.md) | sì | Modifica |
| `86` | [`OnDpofAddSrcToJobRead`](usb/funzioni-03.md) | sì | Modifica |
| `87` | [`OnDpofAddSrcToJobWrite`](usb/funzioni-03.md) | no | Modifica |
| `88` | [`OnDpofRemoveSrc`](usb/funzioni-03.md) | sì | Modifica |
| `89` | [`OnDpofRemoveImage`](usb/funzioni-03.md) | sì | Modifica |
| `8a` | [`OnDpofGetImageData`](usb/funzioni-03.md) | sì | Modifica |
| `8b` | [`OnDpofSetSrcParam`](usb/funzioni-03.md) | sì | Modifica |
| `8c` | [`OnDpofGetFirstSrcRead`](usb/funzioni-03.md) | sì | Modifica |
| `8d` | [`OnDpofGetFirstSrcWrite`](usb/funzioni-03.md) | no | Modifica |
| `8e` | [`OnDpofGetNextSrcRead`](usb/funzioni-03.md) | sì | Modifica |
| `8f` | [`OnDpofGetNextSrcWrite`](usb/funzioni-03.md) | no | Modifica |
| `90` | [`OnDpofGetPrevSrcRead`](usb/funzioni-03.md) | sì | Modifica |
| `91` | [`OnDpofGetPrevSrcWrite`](usb/funzioni-03.md) | no | Modifica |
| `92` | [`OnGetCaptureImageSize`](usb/funzioni-03.md) | sì | Lettura |
| `93` | [`OnXmtFile`](usb/funzioni-03.md) | no | Lettura |
| `95` | [`OnRcvFile`](usb/funzioni-03.md) | sì | **Rischio:** sostituisce un file |
| `96` | [`OnDpofGetJobParamStr`](usb/funzioni-03.md) | sì | Modifica |
| `97` | [`OnDpofGetSrcParam`](usb/funzioni-03.md) | sì | Modifica |
| `98` | [`OnGetImage`](usb/funzioni-03.md) | no | Lettura |
| `99` | [`OnXmtThumbnail`](usb/funzioni-03.md) | no | Lettura |
| `9a` | [`OnGetVideo`](usb/funzioni-03.md) | sì | Lettura |
| `9b` | [`OnDpofIsContImageRead`](usb/funzioni-03.md) | sì | Modifica |
| `9c` | [`OnDpofIsContImageWrite`](usb/funzioni-03.md) | no | Modifica |
| `9d` | [`OnGetAudioOverUsbCaps`](usb/funzioni-03.md) | no | Lettura |
| `ab` | [`OnSetDcfFreeChars`](usb/funzioni-03.md) | sì | Modifica |
| `ac` | [`OnSetNextDcfKey`](usb/funzioni-03.md) | sì | Modifica |
| `ad` | [`OnGetDcfInfo`](usb/funzioni-03.md) | sì | Lettura |
| `ae` | [`OnSetFileType`](usb/funzioni-03.md) | sì | Modifica |
| `b0` | [`OnSetStatisticsPattern`](usb/funzioni-03.md) | sì | Modifica |
| `b1` | [`OnSetFileName`](usb/funzioni-03.md) | sì | Modifica |
| `b2` | [`OnSetCurrentImage`](usb/funzioni-03.md) | sì | Modifica |
| `b3` | [`OnGetCurrentImage`](usb/funzioni-03.md) | no | Lettura |
| `b4` | [`OnStatisticsEnable`](usb/funzioni-03.md) | sì | Modifica |
| `b5` | [`OnRegisterMedia`](usb/funzioni-03.md) | sì | Modifica |
| `b6` | [`OnGetStorageMediaStatus`](usb/funzioni-03.md) | no | Lettura |
| `b7` | [`OnFormatStorageMedia`](usb/funzioni-03.md) | no | **Rischio:** formatta la memoria |
| `b8` | [`OnSetPath`](usb/funzioni-03.md) | sì | Modifica |
| `b9` | [`OnGetFileAttributes`](usb/funzioni-03.md) | no | Lettura |
| `ba` | [`OnFileOperation`](usb/funzioni-03.md) | sì | **Rischio:** elimina o protegge foto e cartelle |
| `bb` | [`OnSetStatistics`](usb/funzioni-03.md) | no | Modifica |
| `bc` | [`OnGetFirstFileAttributes`](usb/funzioni-03.md) | no | Lettura |
| `bd` | [`OnGetNextFileAttributes`](usb/funzioni-03.md) | no | Lettura |
| `be` | [`OnSetStatisticsGeometry`](usb/funzioni-03.md) | sì | Modifica |
| `bf` | [`OnMountStorageMedia`](usb/funzioni-03.md) | no | **Rischio:** rimonta la memoria |
| `c1` | [`OnSetImageProcessing`](usb/funzioni-03.md) | no | Modifica |
| `c2` | [`OnSetImageProcessingEnable`](usb/funzioni-03.md) | sì | Modifica |
| `c7` | [`OnSetCustomQTs`](usb/funzioni-03.md) | no | Modifica |
| `c8` | [`OnSetEmulationParams`](usb/funzioni-03.md) | no | Modifica |
| `cb` | [`OnSetClock`](usb/funzioni-03.md) | sì | **Rischio:** frequenza del processore |
| `cc` | [`OnGetClock`](usb/funzioni-03.md) | no | Lettura |
| `cf` | [`OnButtonConfig`](usb/funzioni-03.md) | sì | Modifica |
| `d0` | [`OnQueryStatus`](usb/funzioni-03.md) | no | Lettura |
| `d2` | [`OnUsbConnect`](usb/funzioni-03.md) | no | Modifica |
| `d3` | [`OnSetUsbMode`](usb/funzioni-03.md) | no | Modifica |
| `e0` | [`OnPlaybackClipCmd`](usb/funzioni-03.md) | sì | Modifica |
| `e1` | [`OnSetCompressionRatio`](usb/funzioni-03.md) | no | Modifica |
| `e2` | [`OnSetSequenceLength`](usb/funzioni-03.md) | sì | Modifica |
| `e3` | [`OnGetSequenceLength`](usb/funzioni-03.md) | no | Lettura |
| `e4` | [`OnSetImageExif`](usb/funzioni-03.md) | sì | Modifica |
| `e5` | [`OnGetImageExif`](usb/funzioni-03.md) | sì | Lettura |
| `e6` | [`OnGetImageAttributes`](usb/funzioni-03.md) | no | Lettura |
| `e7` | [`OnConfigMovie`](usb/funzioni-03.md) | sì | Modifica |
| `e8` | [`OnGetImageExifReadCount`](usb/funzioni-03.md) | no | Lettura |
| `e9` | [`OnGetImageDateTime`](usb/funzioni-03.md) | no | Lettura |
| `ea` | [`OnConfigDramCapture`](usb/funzioni-03.md) | no | Modifica |
| `eb` | [`OnConfigCapture`](usb/funzioni-03.md) | sì | Modifica |
| `ec` | [`OnConfigNin1Mode`](usb/funzioni-03.md) | sì | Modifica |
| `ed` | [`OnConfirmStore`](usb/funzioni-03.md) | no | Modifica |
| `ee` | [`OnGetCaptureStatus`](usb/funzioni-03.md) | no | Lettura |
| `ef` | [`OnMonitorCmd`](usb/funzioni-03.md) | sì | **Rischio:** esegue un comando del monitor |
| `f0` | [`OnSetPcVideoStreamCfg`](usb/funzioni-03.md) | no | Modifica |
| `f1` | [`OnConfigMemAccess`](usb/funzioni-03.md) | sì | Modifica |
| `f2` | [`OnSetMem`](usb/funzioni-03.md) | no | **Rischio:** scrive in memoria o sulla flash interna |
| `f3` | [`OnGetMem`](usb/funzioni-03.md) | no | Lettura |
| `f8` | [`OnGetCoachVersion`](usb/funzioni-03.md) | no | Lettura |
| `f9` | [`OnUpgradeFlashFromCard`](usb/funzioni-03.md) | no | **Rischio:** aggiorna il firmware dalla scheda |
| `fa` | [`OnSetLong`](usb/funzioni-03.md) | sì | **Rischio:** scrive a un indirizzo qualsiasi |
| `fb` | [`OnHostPostMessage`](usb/funzioni-03.md) | sì | **Rischio:** simula eventi interni |
| `fd` | [`OnEditImage`](usb/funzioni-03.md) | sì | Modifica |
| `fe` | [`OnGetLongRead`](usb/funzioni-03.md) | sì | Lettura |
| `ff` | [`OnGetLongWrite`](usb/funzioni-03.md) | no | Lettura |
