# Mappa dei comandi USB ST500 1008241

Estratta staticamente da `sAppCmd` all'indirizzo `0x809abd88` nel firmware globale `1008241`.

## Come è organizzata

- La tabella ha voci da 8 byte: puntatore a 32 bit alla funzione e una seconda parola di flag.
- Ci sono **209 voci non nulle** su 256 possibili ID; gli ID vuoti non sono comandi nascosti.
- Il flag `1` indica che `CommandDispatch` chiama `HostClientRead` prima della funzione. Il flag `0` indica che non viene letto un blocco d'ingresso prima dell'handler: **non** garantisce che l'handler non legga dati per conto suo.
- Il flag **non** indica se il comando è sicuro o se modifica la macchina: va letto il corpo della funzione. In particolare `63`, `bb`, `c1`, `c7` e `c8` possono leggere dati direttamente, anche con flag `0`.
- La tabella conferma i 209 comandi già censiti in `wiki/controllo-remoto-usb.md`; non ho trovato ID aggiuntivi.

## Tabella completa

| ID | Funzione | Indirizzo | Flag `HostClientRead` |
|---:|---|---:|---:|
| `01` | `OnTransactionCompleted` | `0x80802fd4` | 0 |
| `02` | `OnTransactionAborted` | `0x80802fdc` | 0 |
| `03` | `OnGetParamLong` | `0x8080369c` | 1 |
| `04` | `OnSetParamArray` | `0x808031d4` | 1 |
| `05` | `OnGetParamArray` | `0x8080324c` | 1 |
| `06` | `OnRestoreUsp` | `0x8080325c` | 0 |
| `07` | `OnUpdateUsp` | `0x8080327c` | 0 |
| `08` | `OnUpdateFsp` | `0x808032a8` | 0 |
| `09` | `OnRevertFsp` | `0x808032d4` | 0 |
| `0a` | `OnGetFreeParams` | `0x80803488` | 1 |
| `0b` | `OnSetFreeParams` | `0x8080353c` | 1 |
| `0c` | `OnSetParam` | `0x808035f0` | 1 |
| `0d` | `OnGetParam` | `0x80803618` | 1 |
| `0e` | `OnSendHceMsg` | `0x8080304c` | 1 |
| `0f` | `OnSetTimer` | `0x80803124` | 1 |
| `10` | `OnPowerOff` | `0x80807b10` | 0 |
| `11` | `OnConfigSys` | `0x808036cc` | 1 |
| `12` | `OnSetParamLong` | `0x80803648` | 1 |
| `14` | `OnUartLibConfig` | `0x808032f4` | 1 |
| `15` | `OnUartLibRead` | `0x80803348` | 1 |
| `16` | `OnUartLibWrite` | `0x808033f0` | 1 |
| `17` | `OnLoadAwbCtLut` | `0x808038dc` | 0 |
| `18` | `OnI2cSend` | `0x808053b4` | 1 |
| `19` | `OnI2cGet` | `0x808053dc` | 1 |
| `1a` | `OnI2cConfig` | `0x80805400` | 1 |
| `1b` | `OnI2cWriteBurst` | `0x80805430` | 1 |
| `1c` | `OnI2cReadBurst` | `0x80805458` | 1 |
| `1e` | `OnSetWbValues` | `0x808038fc` | 1 |
| `1f` | `OnSetMode` | `0x8080378c` | 0 |
| `20` | `OnSetAeMode` | `0x808037c8` | 0 |
| `21` | `OnSetMeanBlackNoise` | `0x80803810` | 1 |
| `22` | `OnEnableIsspuBlock` | `0x80803834` | 1 |
| `23` | `OnInitSensor` | `0x8080385c` | 0 |
| `24` | `OnSetBle` | `0x8080740c` | 1 |
| `25` | `OnEdgeEnhancement` | `0x80803894` | 1 |
| `26` | `OnSetWbMode` | `0x8080392c` | 0 |
| `27` | `OnGetWhiteBalance` | `0x8080394c` | 0 |
| `28` | `OnConfigAf` | `0x80803974` | 1 |
| `29` | `OnSetActiveTable` | `0x80803b1c` | 1 |
| `2a` | `OnGetAfValue` | `0x80803ac8` | 0 |
| `2b` | `OnConfigBlackLevel` | `0x80807430` | 1 |
| `2c` | `OnGetLumaHistogram` | `0x80803bcc` | 0 |
| `2d` | `OnGetWeightedLuma` | `0x80803bf0` | 0 |
| `2e` | `OnGetExposureValueStep` | `0x80803c1c` | 0 |
| `2f` | `OnSetExposureDeviation` | `0x80803c48` | 0 |
| `30` | `OnPlaybackZoom` | `0x80803d2c` | 1 |
| `31` | `OnLoadFontFile` | `0x80807178` | 1 |
| `32` | `OnTuneDisplay` | `0x80807b30` | 1 |
| `33` | `OnDisplayWindow` | `0x808073cc` | 1 |
| `35` | `OnConfigCounter` | `0x80807198` | 1 |
| `36` | `OnSetCounter` | `0x80807214` | 0 |
| `37` | `OnGpioSelect` | `0x80805308` | 1 |
| `38` | `OnGpioConfig` | `0x80805334` | 1 |
| `39` | `OnGpioGet` | `0x80805360` | 1 |
| `3a` | `OnGpioSet` | `0x80805388` | 1 |
| `3b` | `OnDrawText` | `0x80803dcc` | 1 |
| `3c` | `OnDrawFile` | `0x80803e78` | 1 |
| `3d` | `OnSetGda` | `0x80803d94` | 1 |
| `3e` | `OnDrawShape` | `0x80803d5c` | 1 |
| `3f` | `OnDrawTextId` | `0x80803efc` | 1 |
| `40` | `OnSetSensorWindow` | `0x8080560c` | 1 |
| `41` | `OnConfigThumbnail` | `0x80803f78` | 1 |
| `42` | `OnThumbnailShiftUp` | `0x80803f34` | 0 |
| `43` | `OnThumbnailShiftDown` | `0x80803f54` | 0 |
| `44` | `OnGetFirstThumbnail` | `0x80803fa4` | 1 |
| `45` | `OnSetOsdCLut` | `0x808044f4` | 1 |
| `46` | `OnSetImageSize` | `0x80805644` | 1 |
| `47` | `OnSetFormatConvert` | `0x80805694` | 1 |
| `48` | `OnConfigSubWindowsAf` | `0x808039c8` | 1 |
| `49` | `OnGetSubWindowsAf` | `0x80803a18` | 0 |
| `4a` | `OnConfigHlRect` | `0x8080557c` | 1 |
| `4b` | `OnSetHlRect` | `0x808055c8` | 1 |
| `4c` | `OnShowHlRect` | `0x8080554c` | 0 |
| `4d` | `OnLoadStringFile` | `0x80804b3c` | 1 |
| `4e` | `OnSetChromaCorrection` | `0x80805908` | 1 |
| `4f` | `OnSetChromaEnhancement` | `0x80805984` | 1 |
| `50` | `OnCaptureAudioMessage` | `0x80803fd0` | 0 |
| `51` | `OnStopRecording` | `0x80803ff0` | 1 |
| `52` | `OnAudioConfig` | `0x80804024` | 1 |
| `53` | `OnPlayAudioMessage` | `0x80804054` | 0 |
| `54` | `OnRecordPlayAudio` | `0x80804074` | 0 |
| `55` | `OnBeep` | `0x80807c24` | 1 |
| `57` | `OnDpofAddJobRead` | `0x80807550` | 1 |
| `58` | `OnDpofAddJobWrite` | `0x80807584` | 0 |
| `59` | `OnDpofReadWriteFile` | `0x808075d4` | 1 |
| `5a` | `OnDpofRelease` | `0x808075f8` | 0 |
| `5b` | `OnDpofRemoveJob` | `0x80807618` | 1 |
| `5c` | `OnDpofGetFirstJobInFile` | `0x8080763c` | 0 |
| `5d` | `OnDpofGetNextJobRead` | `0x8080766c` | 1 |
| `5e` | `OnDpofGetNextJobWrite` | `0x80807698` | 0 |
| `5f` | `OnDpofInit` | `0x80807598` | 1 |
| `60` | `OnSetPreviewExposure` | `0x808040a4` | 0 |
| `61` | `OnSetCaptureExposure` | `0x808040e0` | 0 |
| `62` | `OnConfigAeParams` | `0x8080411c` | 1 |
| `63` | `OnSetCcd` | `0x80807b78` | 0 |
| `64` | `OnGetPreviewExposure` | `0x80804184` | 0 |
| `65` | `OnGetCaptureExposure` | `0x808041c4` | 0 |
| `66` | `OnSetPreviewExpLimit` | `0x80804204` | 1 |
| `67` | `OnSetCaptureExpLimit` | `0x80804278` | 1 |
| `68` | `OnPipModeActivate` | `0x80804978` | 1 |
| `69` | `OnGetDramImgParams` | `0x80807ae0` | 0 |
| `6a` | `OnSetAwbCtc` | `0x80804304` | 1 |
| `6b` | `OnSetAwbWeightLuts` | `0x80804330` | 1 |
| `6c` | `OnPipLayerCreate` | `0x808047f4` | 1 |
| `6d` | `OnPipLayerDestroy` | `0x80804868` | 0 |
| `6e` | `OnPipLayerShow` | `0x808048a4` | 1 |
| `6f` | `OnPipSetAttrib` | `0x808048f4` | 1 |
| `70` | `OnSensorShutterConfig` | `0x80803020` | 1 |
| `71` | `OnConfigStrobePin` | `0x80804388` | 1 |
| `72` | `OnConfigRER` | `0x8080441c` | 1 |
| `73` | `OnEnableRER` | `0x80804494` | 0 |
| `74` | `OnConfigFlashTrigger` | `0x808043d4` | 1 |
| `75` | `OnSetFlashTrigger` | `0x808043fc` | 0 |
| `76` | `OnSetCustomExposure` | `0x80803c68` | 1 |
| `77` | `OnSetOsdDisplayAttr` | `0x808044bc` | 1 |
| `78` | `OnOsdDrawFile` | `0x80804564` | 1 |
| `79` | `OnOsdDrawShape` | `0x8080452c` | 1 |
| `7a` | `OnOsdTextOutId` | `0x808046a0` | 1 |
| `7b` | `OnOsdTextOut` | `0x808045f0` | 1 |
| `7c` | `OnOsdDrawTextId` | `0x808047a0` | 1 |
| `7d` | `OnOsdDrawText` | `0x808046d0` | 1 |
| `7e` | `OnDPOFSetHeaderParam` | `0x808076ac` | 1 |
| `7f` | `OnDPOFGetHeaderParam` | `0x808076dc` | 1 |
| `80` | `OnDpofGetPrevJobRead` | `0x8080771c` | 1 |
| `81` | `OnDpofGetPrevJobWrite` | `0x80807748` | 0 |
| `82` | `OnDpofSetJobParamInt` | `0x8080775c` | 1 |
| `83` | `OnDpofGetJobParamIntRead` | `0x8080779c` | 1 |
| `84` | `OnDpofGetJobParamIntWrite` | `0x808077d4` | 0 |
| `85` | `OnDpofSetJobParamStr` | `0x808077e8` | 1 |
| `86` | `OnDpofAddSrcToJobRead` | `0x80807820` | 1 |
| `87` | `OnDpofAddSrcToJobWrite` | `0x80807860` | 0 |
| `88` | `OnDpofRemoveSrc` | `0x80807874` | 1 |
| `89` | `OnDpofRemoveImage` | `0x8080789c` | 1 |
| `8a` | `OnDpofGetImageData` | `0x808078cc` | 1 |
| `8b` | `OnDpofSetSrcParam` | `0x80807910` | 1 |
| `8c` | `OnDpofGetFirstSrcRead` | `0x80807948` | 1 |
| `8d` | `OnDpofGetFirstSrcWrite` | `0x80807974` | 0 |
| `8e` | `OnDpofGetNextSrcRead` | `0x80807988` | 1 |
| `8f` | `OnDpofGetNextSrcWrite` | `0x808079b4` | 0 |
| `90` | `OnDpofGetPrevSrcRead` | `0x808079c8` | 1 |
| `91` | `OnDpofGetPrevSrcWrite` | `0x808079f4` | 0 |
| `92` | `OnGetCaptureImageSize` | `0x80805504` | 1 |
| `93` | `OnXmtFile` | `0x80806a04` | 0 |
| `95` | `OnRcvFile` | `0x80806c60` | 1 |
| `96` | `OnDpofGetJobParamStr` | `0x80807a08` | 1 |
| `97` | `OnDpofGetSrcParam` | `0x80807a44` | 1 |
| `98` | `OnGetImage` | `0x80806e7c` | 0 |
| `99` | `OnXmtThumbnail` | `0x80806754` | 0 |
| `9a` | `OnGetVideo` | `0x8080723c` | 1 |
| `9b` | `OnDpofIsContImageRead` | `0x80807a80` | 1 |
| `9c` | `OnDpofIsContImageWrite` | `0x80807acc` | 0 |
| `9d` | `OnGetAudioOverUsbCaps` | `0x80807c4c` | 0 |
| `ab` | `OnSetDcfFreeChars` | `0x808049c8` | 1 |
| `ac` | `OnSetNextDcfKey` | `0x80804a04` | 1 |
| `ad` | `OnGetDcfInfo` | `0x80804a48` | 1 |
| `ae` | `OnSetFileType` | `0x80804b18` | 1 |
| `b0` | `OnSetStatisticsPattern` | `0x808072e4` | 1 |
| `b1` | `OnSetFileName` | `0x80804b78` | 1 |
| `b2` | `OnSetCurrentImage` | `0x80804bb4` | 1 |
| `b3` | `OnGetCurrentImage` | `0x80804bd8` | 0 |
| `b4` | `OnStatisticsEnable` | `0x80807d10` | 1 |
| `b5` | `OnRegisterMedia` | `0x80804c04` | 1 |
| `b6` | `OnGetStorageMediaStatus` | `0x80804c30` | 0 |
| `b7` | `OnFormatStorageMedia` | `0x80804d1c` | 0 |
| `b8` | `OnSetPath` | `0x80804d8c` | 1 |
| `b9` | `OnGetFileAttributes` | `0x80804dac` | 0 |
| `ba` | `OnFileOperation` | `0x80804e40` | 1 |
| `bb` | `OnSetStatistics` | `0x80807d3c` | 0 |
| `bc` | `OnGetFirstFileAttributes` | `0x80804ea0` | 0 |
| `bd` | `OnGetNextFileAttributes` | `0x80804f1c` | 0 |
| `be` | `OnSetStatisticsGeometry` | `0x80807d84` | 1 |
| `bf` | `OnMountStorageMedia` | `0x80804f98` | 0 |
| `c1` | `OnSetImageProcessing` | `0x80807c9c` | 0 |
| `c2` | `OnSetImageProcessingEnable` | `0x80807ce4` | 1 |
| `c7` | `OnSetCustomQTs` | `0x808051b8` | 0 |
| `c8` | `OnSetEmulationParams` | `0x80807c54` | 0 |
| `cb` | `OnSetClock` | `0x8080730c` | 1 |
| `cc` | `OnGetClock` | `0x80807384` | 0 |
| `cf` | `OnButtonConfig` | `0x80805464` | 1 |
| `d0` | `OnQueryStatus` | `0x80805028` | 0 |
| `d2` | `OnUsbConnect` | `0x8080552c` | 0 |
| `d3` | `OnSetUsbMode` | `0x8080550c` | 0 |
| `e0` | `OnPlaybackClipCmd` | `0x8080315c` | 1 |
| `e1` | `OnSetCompressionRatio` | `0x80805064` | 0 |
| `e2` | `OnSetSequenceLength` | `0x80805084` | 1 |
| `e3` | `OnGetSequenceLength` | `0x808050a8` | 0 |
| `e4` | `OnSetImageExif` | `0x808050d4` | 1 |
| `e5` | `OnGetImageExif` | `0x808070ac` | 1 |
| `e6` | `OnGetImageAttributes` | `0x80805198` | 0 |
| `e7` | `OnConfigMovie` | `0x80805258` | 1 |
| `e8` | `OnGetImageExifReadCount` | `0x80807164` | 0 |
| `e9` | `OnGetImageDateTime` | `0x80805210` | 0 |
| `ea` | `OnConfigDramCapture` | `0x8080527c` | 0 |
| `eb` | `OnConfigCapture` | `0x80805230` | 1 |
| `ec` | `OnConfigNin1Mode` | `0x8080566c` | 1 |
| `ed` | `OnConfirmStore` | `0x8080529c` | 0 |
| `ee` | `OnGetCaptureStatus` | `0x808052bc` | 0 |
| `ef` | `OnMonitorCmd` | `0x80803104` | 1 |
| `f0` | `OnSetPcVideoStreamCfg` | `0x80807260` | 0 |
| `f1` | `OnConfigMemAccess` | `0x808054a0` | 1 |
| `f2` | `OnSetMem` | `0x80805f08` | 0 |
| `f3` | `OnGetMem` | `0x80806590` | 0 |
| `f8` | `OnGetCoachVersion` | `0x808052e4` | 0 |
| `f9` | `OnUpgradeFlashFromCard` | `0x80807b58` | 0 |
| `fa` | `OnSetLong` | `0x80803074` | 1 |
| `fb` | `OnHostPostMessage` | `0x80803088` | 1 |
| `fd` | `OnEditImage` | `0x80807280` | 1 |
| `fe` | `OnGetLongRead` | `0x808030d8` | 1 |
| `ff` | `OnGetLongWrite` | `0x808030f0` | 0 |

## Note per una futura client library

- Per i comandi con flag `1`, il formato dei dati d'ingresso va ricostruito dal singolo handler; non va dedotto dal solo nome.
- `03` e `0d` hanno flag `1` e sono stati verificati live con parametro a 16 bit in `wIndex`.
- `27`, `2a`, `2c`, `2d`, `2e`, `64`, `65`, `69`, `9d`, `b3`, `b6`, `b9`, `bc`, `bd`, `cc`, `e3`, `e6`, `e8`, `e9` hanno flag `0`: possono essere candidati a letture senza parametro d'ingresso, ma alcuni dipendono dallo stato corrente o possono bloccare. **`44` e `92` hanno flag `1`** e non vanno inseriti in questo elenco.
- `d0` ha flag `0`, ma la lettura azzera alcuni avvisi: non è da considerare completamente neutrale. Analogamente i parametri `0x103` e `0x213` azzerano il valore letto, `0x12f` interroga il driver della scheda e `0x601` azzera un contatore interno: non sono letture neutre.
- `ef` esegue il monitor e restituisce `0`: il testo di debug non è la risposta al PC. L'output può andare alla seriale o all'endpoint `0x82`, che non è nel descrittore; non usarlo per recuperare dati via USB.
- `fa`, `f2`, `f9`, `b7`, `ba`, `95`, `18`–`1c`, `37`–`3a`, `70`–`75` e altri comandi possono modificare stato, memoria o hardware: non inclusi nelle prove live.

Il file è un indice statico del firmware 1008241; gli indirizzi valgono solo per questa versione.
