# Messaggi interni e parametri della piattaforma

Firmware ST500 globale 1008241. Solo lettura del codice: niente è stato provato sulla macchina. Tutti i numeri sono esadecimali, salvo dove scritto.

**Certezza.** *Visto*: si legge nel codice. *Dedotto*: nasce da nomi e contesto. *Non so*: il punto d'uso c'è, ma il significato non è chiaro.

## Come funzionano i messaggi

- Un messaggio è un numero più un valore. `HostPostMessage` e `I43_SendHCEMessage` lo mettono in coda.
- `HceMain` @800869e8 legge la coda e chiama il gestore giusto.
- Mentre l'interfaccia aspetta un evento preciso, `HCE_WaitForMsg` @80736678 smista gli altri messaggi. Tocchi, tasti, USB, fuoco e accelerometro finiscono in cinque code separate.
- `DequeueingHMQ` @8072efec le svuota in questo ordine: tocco (4), USB (0), tasti e TV (2), accelerometro (5), fuoco (1). Poi viene la coda normale.
- Un messaggio si può bloccare. `HostSetMsgBlocked` @801a4808 guarda solo la parte alta del numero (`valore >> 8`). Il parametro `165` blocca, `164` sblocca.
- "Chi reagisce" indica i gestori trovati. Un trattino vuol dire che non ne ho trovati: il messaggio può essere solo un avviso per chi usa la piattaforma.

## I 111 messaggi della wiki

| Numero | Significato | Chi lo manda | Chi reagisce | Certezza |
|---|---|---|---|---|
| `0` | Non è un messaggio: è un valore letto male (`0x80640000`) | `DpsInitiateStartJob` @807ef710 | — | visto |
| `3` | Inviato una volta aprendo le miniature. Nessun gestore trovato | `HCE_ThumbnailsConstructor` @80346cfc | — | non so |
| `bc` | Inviato una volta durante la creazione dell'interfaccia. Nessun gestore trovato | `Init_HmCreate` @807224c0 | — | non so |
| `100` | Avviso per l'utente. Il valore è il numero dell'avviso (3 = errore dello zoom) | `CHK_Zoom_Error` @80067240 | `HCE_OnUserMsg` @80736354 | visto |
| `400` | Esposizione automatica stabile (1) o no (0) | `AeVerdict` @8016d4b0 | — | visto |
| `500` | Interfaccia pronta a partire | `HostInit` @801a4ad8 | `Init_HmCreate` @807224c0 | visto |
| `600` | Nuovi dati dell'esposizione dall'anteprima | `AePreviewProcess` @80187ddc | `NFS_Handler` @8072b640 | visto |
| `700` | Scheda inserita (1) o tolta (0) | `AppInit` @80049784, `SendMessage` @8018205c | `HCE_FlashCardDetect` @80735a78 | visto |
| `800` | La piattaforma Coach ha cambiato modo. Il valore è il nuovo modo | `IndexDrawScreen` @8016faa0 | `HCE_OnNewMode` @807353e4, `HCE_WaitForCoachMode` @80737bd0 | visto |
| `a00` | Operazione su immagine finita (miniature, ingrandimento, modifica) | `EditImageRunPath` @8016c168, `EditImageProcess` @8016c898 | `ImageDZoom_Out` @8033d780, `ImageEdit_Command` @80334890 | visto |
| `b00` | Nuovi dati del bilanciamento del bianco | `AwbPreviewProcess` @801a3810 | — | visto |
| `c00` | Animazione di passaggio finita. In anteprima: guida di inquadratura pronta | `BrowseIndexDoPip` @80170788, `BrowseMenuDoPip` @801787d4 | `Animation_Show` @80335f98, `Slideshow_NextImage` @8034e964 | visto |
| `f00` | Serve il flash (1) o no (0) | `AeVerdict` @8016d4b0 | — | visto |
| `1000` | USB scollegato o sospeso | `PtpUsbAgent` @807ea560, `UsbAgent` (due funzioni: @807fa5b0 e @80802630) | `HCE_PCConstructor` @8032d95c | visto |
| `1400` | Comincia il salvataggio | `StillStoreMain` @807e28f4 | — | visto |
| `1500` | Spazio finito sulla memoria | `ApsWavRecCheckMedia` @801634b8, `ApsAviOpenFileWrite` @803139b8 | `HCE_OnHmNotEnoughFlashMemory` @8072b9f4 | visto |
| `1600` | Nessuna immagine ancora in attesa di salvataggio | — | `HCE_OnBkgStoreComplete` @80735e90, `CaptureImageSingle` @80728f70 | visto |
| `1800` | Comincia la riproduzione di un suono | `ApsWavPlay` @801627cc | — | visto |
| `1900` | È il momento di stampare la data sulla foto | `StillCaptureStampDateEx` @807ca420, `GetDateStampRectLdc` @807cc538 | `LoadImagePrint` @8075f1b0 | visto |
| `1a00` | Immagine aperta: valida o non valida | `BrowseImageMain` @801925b8, `BrowseReaderMain` @80328328 | `HCE_OnValidImage` @80735b04 | visto |
| `1b00` | L'audio c'è (1) o non c'è (0) | `ApsWavPlay` @801627cc, `ApsWavPlayPreloadedEx` @80164914 | `HCE_OnValidAudio` @80735b0c | visto |
| `1c00` | Esito dell'apertura della memoria: 0 bene, 2 e 90 errori | `MediaMount` @801aa84c | — | visto |
| `1d00` | Memoria aperta e cartelle delle foto pronte | `MediaMount` @801aa84c | — | visto |
| `1e00` | Cavo USB collegato (1) o tolto (0) | `CheckDirectUsbConnected` @80350ddc | `HCE_OnUsbModeChange` @807352a8 | visto |
| `2200` | Prima immagine pronta per lo schermo | `StillPreviewMain` @80197630, `BrowseScalerMain` @80321a88 | `HceMain` @800869e8 | visto |
| `2300` | Operazione su file: 0 bene, 4 e f2 errori | `FileOperation` @8018a228 | — | visto |
| `2800` | Comando da un computer che usa la macchina come disco | `UfiCmdHandler` @807f5f8c | `MassStorageMsg` @8032ccd0 | visto |
| `2900` | Finestre dell'autofocus aggiornate | `AfWinPreviewProcess` @8016e1c4 | — | visto |
| `2a00` | Misura della nitidezza pronta | `AfStatPreviewProcess` @8016dbc8 | `DspDrv_Wait_AfVal` @80062a64 | visto |
| `2c00` | Timer scaduto. Il valore è il numero del timer (tabella sotto) | — | `HCE_PrimOnTimer` @8072b5d0, `HCE_WaitForTimerMsg` @80737a60 | visto |
| `4200` | Lavoro periodico: batteria e carica del flash | `TimerHandler` @807424e8 | `BatteryCheckLevel` @80721910 | visto |
| `4300` | Leva dello zoom: 1 = tele, 5 = grandangolo, altro = rilasciata | `SendButtonMsg` @80721004, `TautologyThread` @807202cc | `HandleButtonMessage` @8072432c | visto |
| `4400` | Apre l'ingrandimento in riproduzione | `HCE_PZoomConstructor` @8033e7bc | — | visto |
| `4600` | Comando di prova da `Tautology.txt` (valori b e ff). Nessun effetto trovato in `HceMain` | `TautologyThread` @807202cc | — | dedotto |
| `4734` | Non è un messaggio: valore letto male | `FragmenterProc` @8031ef0c | — | visto |
| `5100` | Tasti simulati dalla prova dei volti (141 e 101 imitano lo scatto) | `FR_test_main` @80714d68 | — | visto |
| `5400` | Tasti di accensione e riproduzione (bit sotto) | `SendButtonMsg` @80721004 | `HandleButtonMessage` @8072432c | visto |
| `5700` | Tasto di scatto: mezza corsa e corsa intera (bit sotto) | `SendButtonMsg` @80721004, `HandleButtonMessage` @8072432c | `HandleButtonMessage` @8072432c | visto |
| `5b00` | USB configurato: 1 come disco, 2 come stampante, 0 non pronto | `PtpUsbAgent` @807ea560, `MassStorageAgent` @807f29f4, `CustomUsbAgent` @807f3d04 | `HCE_PCConstructor` @8032d95c | visto |
| `5c00` | Finestra di visualizzazione pronta | `BrowseOnDisplayWindow` @80173c54, `StillPreviewLDCMain` @80195254 | — | visto |
| `5d00` | Esposizione del sensore finita | `StillCaptureFrame` @807e01d8, `StillCalibrationMain` @8018b020 | `AeOpenShutter` @80005d54 | visto |
| `6000` | Riproduzione del filmato finita | — | `Avi_Complete` @80341c04, `Cmd_Movie` @80356804 | visto |
| `6100` | Suono o registrazione audio finiti | `ApsWavPlay` @801627cc, `ApsWavPlayPreloadedEx` @80164914 | `HCE_OnWavOperationComplete` @80735c40 | visto |
| `6400` | Richiesta SCSI del computer, da eseguire nell'interfaccia | `UfiCmdHandler` @807f5f8c | `HCE_OnUFICommand` @80735e2c | visto |
| `6500` | Anteprima rapida della foto comparsa | `StillShowQuickPreview` @807bdd68, `StillCaptureSequenceMain` @807e1908 | `SetQuickViewStatus` @807259e0 | visto |
| `6a00` | Il computer ha chiesto di espellere il disco | `UfiCmdHandler` @807f5f8c | `Hce_OnMSMediaEjected` @8072b8b8 | visto |
| `6c00` | Foto salvata (0 = bene) | `StillOnStoreEnd` @8019e9e0 | `HCE_OnStoreComplete` @80735afc | visto |
| `6d00` | Comando audio o video eseguito | `BrowseServer` @80175514, `PlayerProc` @8032b0d8 | `AudioComm_PowerCtrl` @8071c438, `SlideMusic_Control` @8034e6ac | visto |
| `6e00` | Punto raggiunto nel filmato | `BrowseScalerMain` @80321a88, `PlayerProc` @8032b0d8 | `Avi_CurrentChunk` @80341344 | visto |
| `6f00` | Il decodificatore del filmato è pronto | `BrowseDecoderMain` @8032734c | — | dedotto |
| `7000` | Stampante PictBridge: stato del servizio | `DpsRespondNotifyDeviceStatus` @807ee84c | `SetServiceStatus` @80345ef0 | visto |
| `7100` | Stampante PictBridge: errore | `DpsRespondNotifyDeviceStatus` @807ee84c | `SetErrorStatus` @80345efc | visto |
| `7200` | Stampante PictBridge: motivo dell'errore | `DpsRespondNotifyDeviceStatus` @807ee84c | `SetErrorReason` @80345f14 | visto |
| `7300` | Stampante PictBridge: motivo della fine del lavoro | `DpsRespondNotifyDeviceStatus` @807ee84c | `SetJobEndReason` @80345f08 | visto |
| `7400` | Stampante PictBridge: esito di uno scambio di dati | `DpsInitiatorTransaction` @807edb44 | — | visto |
| `7500` | Non si può creare un nuovo file: numerazione finita o errore | `AppDcfCreateFile` @8018466c, `FileOperation` @8018a228 | — | visto |
| `7600` | Registrazione del filmato finita | `RecorderProc` @80318454 | `OnMpegCatpureComplete` @80735dfc | visto |
| `7700` | Audio del filmato finito | `BrowseAudioPlayAvAudio` @80186ed8 | `Avi_Complete` @80341c04 | visto |
| `7800` | Comincia l'esposizione della foto | `StillCaptureFrame` @807e01d8 | — | visto |
| `7a00` | Scheda troppo lenta | `ApsWavDoRecording` @801650e4, `DefaultWriterMain` @8031c138 | — | visto |
| `8200` | Stampante PictBridge: altro campo di stato, non identificato | `DpsRespondNotifyDeviceStatus` @807ee84c | — | non so |
| `8300` | Stampante PictBridge: altro campo di stato, non identificato | `DpsRespondNotifyDeviceStatus` @807ee84c | — | non so |
| `8400` | Stampante PictBridge: altro campo di stato, non identificato | `DpsRespondNotifyDeviceStatus` @807ee84c | — | non so |
| `8500` | Modifica del filmato finita (taglio, miniatura, fotogramma) | `ApsEditMovieCreateThm` @80320068, `ApsEditMovieAddFrame` @80320438 | `AVI_Trimming` @803414c8 | visto |
| `8600` | Comunicazione USB bloccata: collegamento sbagliato | `ProcessBOStall` @807f1da0 | `WrongConnect` @8032cd38 | visto |
| `8700` | Evento `0x90000` del registratore. Significato non trovato | `RecorderProc` @80318454 | — | non so |
| `8800` | Comando PTP da passare all'interfaccia | `PtpResponder` @807eacdc | — | visto |
| `8900` | Esito della fase dati PTP | `PtpHceMultiDataPhaseHandle` @807ea9e8, `PtpResponder` @807eacdc | — | visto |
| `8a00` | Oggetto ricevuto via PTP | `PtpSendObjectHandler` @807fd1f0 | — | visto |
| `8b00` | Evento dello scrittore di file. Dettaglio non trovato | `DefaultWriterMain` @8031c138 | — | non so |
| `8d00` | Errore di scrittura durante il filmato | `RecorderProc` @80318454 | `HCE_FlashIOError` @80735a70 | visto |
| `8f00` | Computer scollegato | `AgentUsbHostDisconnect` @807f05a4, `AgentOnUsbDetect` @807f07f0 | — | visto |
| `9000` | Riproduzione del filmato finita (altro percorso) | `PlayerProc` @8032b0d8 | `Avi_Complete` @80341c04 | visto |
| `9100` | Filmato messo in pausa o ripreso | `StillMpeg4Main` @80319abc | `CapturePauseAVI` @80727f00 | visto |
| `9300` | File del filmato chiuso | `ApsCloseAVIFileAndHandle` @8031f03c | — | visto |
| `9400` | Evento `0xf0000` del registratore, con un valore. Significato non trovato | `RecorderProc` @80318454 | — | non so |
| `9500` | Foto della sequenza rapida compressa e messa in coda | `StillEncoderMain` @80324f1c | `Hce_OnMotionCapJpegQueued` @8072b648 | visto |
| `9600` | Foto della sequenza rapida non salvata | `JpgWriterMain` @8031d980 | — | visto |
| `9900` | Il filmato si avvicina al limite di dimensione. Oltre `0x180000` l'interfaccia ferma la ripresa | `RecorderProc` @80318454 | `CaptureVideoClip` @80727a6c | dedotto |
| `9a00` | Una parte dell'avvio è finita | `AppSetBootEventBySection` @80048440, `AppLoadFinish` @800484b0 | — | visto |
| `9b00` | Primo avvio completo | `AppBootPrimary` @800492d4 | — | visto |
| `9c00` | Cartelle DCF aperte | `ApsDcfMount` @801a58b0 | — | visto |
| `9d00` | Lettura dei file: 1 cominciata, 0 finita | `ApsDcfStartScan` @801a5088, `DcfEventManager` @801a56c0 | — | visto |
| `9e00` | Finestra di file DCF: 1 in preparazione, 0 pronta | `ApsDcfMakeWindow` @801a52e4, `DcfEventManager` @801a56c0 | — | visto |
| `9f00` | Apertura della memoria terminata o abbandonata | `MediaMount` @801aa84c | — | dedotto |
| `a000` | Filmato arrivato alla dimensione massima | `ApsAviCheckReachedMaxFileSize` @803130b0, `RecorderProc` @80318454 | — | visto |
| `a200` | Il codificatore ha chiuso la ripresa | `StillEncoderMain` @80324f1c | — | visto |
| `a300` | Memoria dell'anteprima riordinata | `StillPreviewDefragmentRawBuffer` @80193a0c | — | visto |
| `a500` | Una stampante PictBridge si è presentata (`HDISCVRY.DPS`) | `PtpSendObjectInfoHandler` @807fce38 | — | visto |
| `a600` | Pacchetto PTP ricevuto | `PtpEPBulkListener` @807eb848 | — | visto |
| `a800` | Cavo TV inserito o tolto (bit 4) | `HandleButtonMessage` @8072432c, `SendButtonMsg` @80721004 | `HandleButtonMessage` @8072432c | visto |
| `a900` | Maschera delle schede presenti. Parte insieme a `700` | `SendMessage` @8018205c | — | visto |
| `ad00` | Manca memoria per il dato grezzo della foto | `StillCaptureFrame` @807e01d8 | — | visto |
| `ae00` | Evento `0x120000` del lettore, con un valore. Significato non trovato | `PlayerProc` @8032b0d8 | — | non so |
| `af00` | Memoria extra dello scatto liberata: sequenza finita | `StillCaptureSequenceMain` @807e1908 | — | visto |
| `b000` | Un fotogramma del filmato è stato convertito | `ApsEditMovieConvertMovieFrame` @80320870 | — | visto |
| `b100` | Evento del registratore, simile a `8700`. Significato non trovato | `RecorderProc` @80318454 | — | non so |
| `b500` | Errore nel filmato: 1 interrotto, 2 errore del decodificatore | `BrowseMpeg4ErrorHandler` @8032c324 | `HceMain` @800869e8 | visto |
| `b900` | L'anteprima rapida è sullo schermo | `StillShowQuickPreview` @807bdd68 | `CaptureImageSingle` @80728f70 | visto |
| `ba00` | L'anteprima rapida è finita | `StillPreviewLDCMain` @80195254 | `CaptureImageSingle` @80728f70, `HCE_OnBkgStoreComplete` @80735e90 | visto |
| `bb00` | Evento `0x210000` del lettore, con un valore. Significato non trovato | `PlayerProc` @8032b0d8 | — | non so |
| `c100` | Scatto chiesto durante l'accensione | `CheckBootupCapture` @80721dcc | `HceMain` @800869e8 | visto |
| `e100` | Messaggio vuoto. Serve a smaltire la coda e aspettare | `HCE_PowerOff` @807386c0, `Prepare_Mode_Change` @80342608 | `HCE_WaitForMsg` @80736678 | visto |
| `e700` | Sincronismo verticale del sensore | `DspDrv_Zoran_VdMsg_Send` @800637d0 | `DspDrv_Wait_VSub` @80062a38 | visto |
| `e900` | Zoom digitale: un passo avanti | `PreviewDZoomIn` @8005a22c | `PreviewDZoomIn` @8005a22c | visto |
| `ea00` | Zoom digitale: un passo indietro | `PreviewDZoomOut` @8005a0a4 | `PreviewDZoomOut` @8005a0a4 | visto |
| `f600` | Evento del tocco: posizione, tipo e gesto | `TSP_PostMessage` @80743320, `TautologyThread` @807202cc | `UI_Input_TouchScreen` @807a4100 | visto |
| `fa00` | Messaggi vuoti all'accensione in riproduzione, per svegliare la coda | `HostGetMsgAccelerator` @80721bf4 | — | dedotto |
| `fc00` | Prima parte dell'avvio pronta | `HcePreBootProc` @80003b64 | `S_SetBootEvent` @80721a7c | visto |
| `ff00` | Evento dell'accelerometro: inclinazione o colpetto | `Accel_PostMessage` @8074688c | `Accel_MessageHandler` @807469a4 | visto |
| `ffff` | Non è un messaggio: è `0xffffffff` | `StillStoreMain` @807e28f4 | — | visto |

## Messaggi che mancano nella wiki

| Numero | Significato | Chi lo manda | Chi reagisce | Certezza |
|---|---|---|---|---|
| `1300` | La piattaforma accetta un nuovo modo | `AppSetMode` @801b04f4 | — | visto |
| `5000` | Altro numero ammesso per i tasti. Nessun mittente trovato | — | `HandleButtonMessage` @8072432c | visto |
| `5a00` | Messaggio atteso nelle code. Nessun mittente trovato | — | `HCE_WaitForMsg` @80736678 | non so |
| `5f00` | Spegnimento: porta l'interfaccia nel modo 1 | — | `HceMain` @800869e8 | visto |
| `6600` | Dati dalla porta seriale | — | — | dedotto |
| `6b00` | Evento PictBridge | — | `HCE_MsgBridge` @8034043c | visto |
| `8e00` | Risposta della stampante troppo grande | — | — | visto |
| `a400` | Numero del fotogramma durante la ripresa | `StillVideoFrameCounterHandler` @80324e7c | — | visto |
| `e300` | Attesa usata dalle prove dell'esposizione | `AeHWWait` @801bf69c | — | visto |
| `eb00` | Zoom: aggiorna la posizione | — | `HceMain` @800869e8 | dedotto |
| `ed00` | Zoom: inseguimento del fuoco | — | `HceMain` @800869e8 | dedotto |
| `ee00` | Zoom: posizione di frenata raggiunta | `AfZoomDrv_SetZoomBrakePos` @80065a48, `Zoom_Tracking_DRV` @80067a9c, `ZPI_Counter` @80068274 | `HceMain` @800869e8 | visto |
| `ef00` | Zoom: inseguimento del fuoco | — | `HceMain` @800869e8 | dedotto |
| `f400` | Zoom fermo: nasconde l'indicatore | `AfZoomDrv_WaitZoomRelease_STS` @80065b6c | `HceMain` @800869e8 | visto |
| `f700` | Comando delle prove automatiche | `TautologyThread` @807202cc | `Tautology_MsgHandle` @80720ec8 | visto |
| `f800` | Scatto automatico da sorriso o occhi chiusi | — | `SD_CaptureHandling` @80719300 | visto |
| `fb00` | Ridisegna l'interfaccia: volti o scena riconosciuta | `HCE_SendUIMsg` @807353d0, `SmartAuto_SetScene_OnPreview` @8073ddc4 | `HCE_UIMsgHandler` @80735384 | visto |

## Valori importanti

### Tasti

`HandleButtonMessage` @8072432c traduce i messaggi nei bit di `sCurrButtons`. Nei messaggi `5400`, `5700` e `a800` un bit a **zero** vuol dire "premuto".

| Bit di `sCurrButtons` | Tasto | Messaggio |
|---|---|---|
| `20` | zoom grandangolo | `4300`, valore 5 |
| `40` | zoom tele | `4300`, valore 1 |
| `400` | riproduzione | `5400`, bit 8 a zero |
| `800` | scatto a mezza corsa | `5700`, bit 4 a zero |
| `1000` | scatto a fondo | `5700`, bit 8 a zero |
| `2000` | cavo TV presente | `a800`, bit 4 a zero |
| `4000` | accensione | `5400`, bit 4 a zero |

I bit `1`-`10`, `80` e `100` sono direzioni, OK, Fn e simili. Il codice li gestisce ancora, ma la ST500 usa il tocco (dedotto: sono tasti di altri modelli). `IsOisButtonPressed`, `IsFdButtonPressed` e `IsSlideButtonPressed` rispondono sempre "no".

### Timer (`2c00`, funzione `TimerHandler`)

| Timer | Uso |
|---|---|
| 0 | volume in riproduzione, effetti della presentazione, attesa della cattura in movimento, suono dell'autoritratto |
| 1 | controllo della batteria |
| 2 | autoscatto con movimento |
| 3 | avanzamento di audio, ingrandimento, presentazione e taglio |
| 4 | comandi sullo schermo di filmati e presentazioni; attesa USB di 10 secondi |
| 5 | secondi di registrazione di video e voce |
| 6 | musica della presentazione e taglio del video |
| 7 | PictBridge (dedotto) |

### Stato dell'interfaccia (`GetHceStatus`)

| Valore | Stato |
|---|---|
| 0 | libera |
| 2 | registra un video |
| 3 | video in pausa |
| 4 | registra la voce |
| 8 | riproduce un suono |
| c | suono in pausa |
| 2a | chiude il video |
| 2b | collegamento USB o stampante |

## I 107 parametri della wiki

Metodo: ho eseguito `AppSetParamLong` @8004c3ac e `AppGetParamLong` @8004eab0 in un piccolo emulatore, con chiamate finte. Le colonne mostrano la funzione chiamata oppure la variabile scritta. "Quando si scrive —" vuol dire che scrivere quel numero **non fa nulla**.

| Numero | Significato | Quando si scrive | Quando si legge | Certezza |
|---|---|---|---|---|
| `0` | Nessun effetto: il numero è sotto `46` | — | — | visto |
| `32` | Nessun effetto. Quindi `AudioComm_CtrlMicMute` non chiude il microfono con questo parametro | — | — | visto |
| `4a` | Lettura del convertitore, canale 1: tensione della batteria | — | `AdcReadDirect` | visto |
| `4b` | Lettura del convertitore, canale 2: usata all'avvio, grandezza non trovata | — | `AdcReadDirect` | visto |
| `4d` | Lettura del convertitore, canale 4: temperatura del sensore | — | `AdcReadDirect` | visto |
| `50` | Lettura analogica tenuta in memoria, canale 0 | — | — | dedotto |
| `51` | Lettura analogica tenuta in memoria, canale 1 | — | — | dedotto |
| `52` | Lettura analogica tenuta in memoria, canale 2 | — | — | dedotto |
| `53` | Lettura analogica tenuta in memoria, canale 3 (tasti a pressione lunga) | — | — | dedotto |
| `54` | Lettura analogica tenuta in memoria, canale 4 | — | — | dedotto |
| `55` | Lettura analogica tenuta in memoria, canale 5 | — | — | dedotto |
| `56` | Lettura analogica tenuta in memoria, canale 6 | — | — | dedotto |
| `5c` | Un campo dell'autofocus (`sAf+1e`). Significato non trovato | `sAf+1e` | — | non so |
| `5e` | Un campo del bilanciamento del bianco (`sAwb+2c`). Significato non trovato | `sAwb+2c` | — | non so |
| `78` | Volume dell'audio (`AudioSetVolume`) | `AudioSetVolume` | `AudioGetVolume` | visto |
| `7a` | Nessun effetto in questo firmware | — | — | visto |
| `89` | Sola lettura: larghezza dello schermo | — | `DisplayGetCaps` | visto |
| `8a` | Sola lettura: altezza dello schermo | — | `DisplayGetCaps` | visto |
| `8f` | Miniature: larghezza della casella | `sIndexCfg+18` | — | dedotto |
| `90` | Miniature: altezza della casella | `sIndexCfg+18` | — | dedotto |
| `91` | Miniature: numero di colonne | `sIndexCfg+1e` | — | dedotto |
| `92` | Miniature: numero di righe | `sIndexCfg+1c` | — | dedotto |
| `95` | Miniature: distanza orizzontale | `sIndexCfg+24` | — | dedotto |
| `96` | Miniature: distanza verticale | `sIndexCfg+24` | — | dedotto |
| `97` | Miniature: margini orizzontali (due campi insieme) | `sIndexCfg+2c`, `sIndexCfg+28` | — | dedotto |
| `98` | Miniature: margini verticali (due campi insieme) | `sIndexCfg+2c`, `sIndexCfg+28` | — | dedotto |
| `99` | Miniature: posizione orizzontale | `sIndexCfg+30` | — | dedotto |
| `9a` | Miniature: posizione verticale | `sIndexCfg+30` | — | dedotto |
| `9b` | Miniature: interruttore (`sIndexCfg+3d`), uso non trovato | `sIndexCfg+3d` | — | non so |
| `9c` | Miniature: interruttore (`sIndexCfg+3e`), uso non trovato | `sIndexCfg+3e` | — | non so |
| `9d` | Avvia da solo il filmato quando lo si apre | `BrowseOnAviSetAutoPlay` | — | visto |
| `9e` | Data stampata sulla foto: posizione, primo valore | `CaptureGetCaps`, `0x2` | `CaptureGetCaps` | visto |
| `9f` | Data stampata sulla foto: posizione, secondo valore | `CaptureGetCaps`, `0x4` | `CaptureGetCaps` | visto |
| `a2` | Memoria di destinazione della copia | `uiFoDstDrive` | — | visto |
| `a3` | Miniature: interruttore (`sIndexCfg+3f`), uso non trovato | `sIndexCfg+3f` | — | non so |
| `a5` | Usa l'orologio interno | `RtcUse` | — | visto |
| `a9` | Miniature: interruttore (`sIndexCfg+3c`), uso non trovato | `sIndexCfg+3c` | — | non so |
| `aa` | Apre la memoria senza fermare il resto | `bAsyncMount` | — | visto |
| `ad` | Capacità di scatto `31`. Significato non trovato | `CaptureSetCaps` | `CaptureGetCaps` | non so |
| `ae` | Numero massimo di pixel difettosi | `uiMaxNumOfDefPix` | — | visto |
| `bb` | Larghezza dell'area del menu e della presentazione | `BrowseOnMenuSetWidth` | — | visto |
| `bc` | Altezza dell'area del menu e della presentazione | `BrowseOnMenuSetHeight` | — | visto |
| `c8` | Nessun effetto in questo firmware | — | — | visto |
| `c9` | Attiva la taratura della vignettatura (`uiLscCalib`) | `uiLscCalib` | — | dedotto |
| `cb` | Nessun effetto in questo firmware | — | — | visto |
| `ec` | Capacità dello schermo `1f`. Significato non trovato | `DisplaySetCaps` | — | non so |
| `102` | USB: quale memoria mostrare al computer | `ApsPipeSend` | — | dedotto |
| `109` | Sola lettura: una dimensione dell'area di disegno | — | `GdiGetDeviceCaps` | visto |
| `10a` | Sola lettura: l'altra dimensione dell'area di disegno | — | `GdiGetDeviceCaps` | visto |
| `110` | Sostituisce il blocco MakerNote nei dati Exif | `AppTiffGetDbHandle`, `AppTiffReplaceMakerNote` | — | visto |
| `115` | Capacità di scatto `2e`. Significato non trovato | `CaptureSetCaps` | — | non so |
| `11f` | Modo in cui il menu si ridisegna | `bMenuRedrawMode` | — | visto |
| `122` | Spazio riservato al file di stampa DPOF, in KB | `ulDpofFileSizeInK` | — | visto |
| `125` | Tiene acceso lo schermo durante lo scatto | `bStillDisplayInCapture` | — | visto |
| `126` | Primo anno dell'orologio | `RtcSetBaseYear` | `RtcGetBaseYear` | visto |
| `128` | Compressione dell'immagine piccola (QVGA) | `AppConfigCapture` | — | dedotto |
| `12a` | Compressione della miniatura | `AppConfigCapture` | — | dedotto |
| `12e` | Scrive il nome del disco quando formatta | `bSetVolumeLabel` | — | visto |
| `136` | Capacità dello schermo `36`. Significato non trovato | `DisplaySetCaps` | — | non so |
| `139` | Formattazione veloce | `TlTurnQuickFormat` | — | visto |
| `151` | Controlla l'orientamento scritto nella foto | `bCheckExifOrientation` | — | visto |
| `152` | Orientamento da usare per disegnare la foto | `byImageOrientation` | — | visto |
| `153` | Formato lungo dei messaggi interni | `bLongHostMsgs` | — | visto |
| `154` | Capacità di scatto `32`. Significato non trovato | `CaptureSetCaps` | — | non so |
| `158` | Regola di formattazione della scheda (`TlTurnMsFormatLogicSet`) | `TlTurnMsFormatLogicSet` | — | dedotto |
| `159` | Ignora i messaggi interni | `bIgnoreHceMsgs` | — | visto |
| `163` | Correzione dei pixel difettosi e caricamento delle loro tabelle | `ApsDefPixPreloadTables`, `uiStillFixDefPixel` | — | visto |
| `164` | **Sblocca** il messaggio interno indicato | `HostSetMsgBlocked` | — | visto |
| `165` | **Blocca** il messaggio interno indicato: non arriva più in coda | `HostSetMsgBlocked` | — | visto |
| `17c` | Comandi speciali quando la macchina è un disco USB | `gbUfiCustomInterfaceSupport` | — | visto |
| `17d` | Audio, attributo 3 | `AudioSetAttribute` | — | visto |
| `17e` | Audio, attributo 4 (il video usa `600`) | `AudioSetAttribute` | — | visto |
| `17f` | Audio, attributo 5 | `AudioSetAttribute` | — | visto |
| `180` | Audio, attributo 6 | `AudioSetAttribute` | — | visto |
| `181` | Audio, attributo 7 | `AudioSetAttribute` | — | visto |
| `182` | Audio, attributo 8 | `AudioSetAttribute` | — | visto |
| `183` | Audio, attributo 9 | `AudioSetAttribute` | — | visto |
| `184` | Audio, attributo a | `AudioSetAttribute` | — | visto |
| `187` | Dice al sistema se la scheda esterna è presente | `FsSetExternalCardStatus` | — | visto |
| `188` | Attributo 5 del profilo della macchina. Lo scatto usa 2 | `CProfileSetAttrib` | `CProfileGetAttrib` | visto |
| `1a2` | Accende o spegne tutte le stampe di prova | `DebugEnableAllPrints` | — | visto |
| `1a6` | Amplificazione del sensore | `SensorSetAmplification` | — | visto |
| `1a9` | Apre i file per nome | `gbAccessByName` | — | visto |
| `1aa` | Attributo 1b del profilo. Significato non trovato | `CProfileSetAttrib` | — | non so |
| `1ab` | Capacità di scatto `33`. Significato non trovato | `CaptureSetCaps` | — | non so |
| `1ac` | Capacità di scatto `2a`, legata al sensore | `CaptureSetCaps`, `CaptureGetCaps`, `SensorSetCaps` | — | dedotto |
| `1ad` | Audio, attributo c | `AudioSetAttribute` | — | visto |
| `1ae` | Capacità di scatto `2b`, legata al sensore | `CaptureSetCaps`, `CaptureGetCaps`, `SensorSetCaps` | — | dedotto |
| `1ba` | Modo del convertitore analogico | `AdcMode` | — | visto |
| `1bf` | Audio, attributo d | `AudioSetAttribute` | — | visto |
| `1c0` | Soglia per ridurre l'immagine in riproduzione | `ulBrowseDownscaleThreshold` | — | visto |
| `1e1` | Profilo PTP | `PtpDbSetProfile` | — | visto |
| `1e6` | Larghezza dello schermo oltre la quale scalare (480 di base) | `uwDisplayHSizeToScaleThresh` | — | visto |
| `1e8` | Riserva di memoria stretta per l'immagine | `ApsSetImageTightAlloc` | — | visto |
| `207` | Miniature: altra misura orizzontale (`sIndexCfg+34`) | `sIndexCfg+34` | — | dedotto |
| `208` | Miniature: altra misura verticale (`sIndexCfg+34`) | `sIndexCfg+34` | — | dedotto |
| `215` | Bordo extra intorno alla foto | `SensorSetCaps`, `SensorSetCaps`, `bStillPaddingEnable` | — | visto |
| `21f` | Compressione dell'immagine per lo schermo | `AppConfigCapture` | — | dedotto |
| `221` | Larghezza dell'immagine per lo schermo | `uwStillScreennailHSize` | — | visto |
| `235` | Come mostrare più dischi al computer | `MassStorageSwitchLunMode` | — | visto |
| `270` | Sola lettura: che cosa ha acceso la macchina | — | `PwrcGetPowerOnSource` | visto |
| `271` | Riusa la stessa memoria per più immagini | `ApsSetImageOverlappedBufferEnable` | — | visto |
| `273` | Passaggi dello schermo senza interruzioni | `DisplayEnableSeamlessTransitions` | — | visto |
| `28d` | Riduzione del rumore nell'anteprima | `uiPreviewNrEnabled` | — | visto |
| `290` | Capacità di scatto `5b`. Significato non trovato | `CaptureSetCaps` | — | non so |
| `2ad` | Metodo di calcolo della curva di vignettatura | `AppSetLscCurveFitMethod` | — | visto |
| `508` | Uguale a `188`: attributo 5 del profilo | `CProfileSetAttrib` | `CProfileGetAttrib` | visto |

## Correzioni alla wiki

1. `messaggi.md`: `0`, `4734` e `ffff` non sono messaggi. Sono indirizzi o valori letti male.
2. `messaggi.md`: mancano i numeri della tabella "Messaggi che mancano nella wiki".
3. `messaggi.md`: `SendMessage` nella riga `700` è la funzione @8018205c del lettore di schede. Non è un invio generico.
4. `parametri.md`: `0`, `32`, `7a`, `c8` e `cb` non fanno nulla in questo firmware.
5. `parametri.md`: `164` e `165` non sono impostazioni di scatto. Sbloccano e bloccano un messaggio interno.

## Domande aperte

- Che cosa significano gli eventi `8700`, `9400`, `ae00`, `b100` e `bb00` dei filmati?
- I messaggi `3` e `bc` hanno un effetto? Sembrano resti senza gestore.
- Che cosa cambiano le capacità di scatto `2e`, `31`, `32`, `33` e `5b`?
- Che cosa misura il canale 2 del convertitore (`4b`)?
- Chi manda `5000` e `5a00`? Forse nessuno, in questo modello.

## Prove innocue da proporre

Servono solo se l'utente sceglie di usare il controllo USB. Sono letture, non scritture.

1. Leggere `89` e `8a`: larghezza e altezza dello schermo.
2. Leggere `4a` con batteria carica e poi scarica: il numero deve scendere.
3. Leggere `270` dopo l'accensione con il tasto normale e con il tasto riproduzione: i due valori dovrebbero essere diversi.

Da **non** provare: `159` e `165`. Possono rendere la macchina sorda ai tasti fino al riavvio. Da evitare anche `1a6`, `163` e `187`, che toccano sensore, pixel difettosi e scheda.
