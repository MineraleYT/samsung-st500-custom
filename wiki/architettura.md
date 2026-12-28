# Architettura

[Inizio](README.md)

Processore MIPS a 32 bit little-endian, piattaforma Zoran COACH 10, sistema operativo ThreadX. Nome in codice della macchina: COLUMBUS_IEL.

## Strati

| Strato | Prefissi tipici | Chi l'ha scritto |
|---|---|---|
| Interfaccia e logica della camera | `HCE_`, `UI_`, `ui_osd_`, `Af_`, `Ae`, `Awb`, `IPC_` | Samsung |
| Interfaccia tra i due | `Hce…` (la piattaforma chiama Samsung), `I43_…` (Samsung chiama la piattaforma) | entrambi |
| Servizi | `App…`, `Still…`, `Browse…`, `DirectMovie…` | Zoran |
| Sistema e driver | `Os…`, `Path…`, `Sensor…`, `Vopu…`, `_tx_…`, `_fx_…` | Zoran, Express Logic |
| Componenti esterni | `FT_`, `HB_`, `png_`, `ImmVibe…`, `MC…`, `dio…` | terzi |

L'attribuzione degli strati è una mia lettura di nomi e percorsi.

## Accensione

`_start` → `main` → ThreadX → `tx_application_define` → thread `AppBootPrimary` → `AppBootSectionInit`, che carica le parti successive e avvia schermo e sensore → `HceProc` crea il thread di `HceMain` → `HCE_ChangeHCEMode4Bootup` entra nel primo modo.

## Uno scatto, lato resa

`CaptureOnFileCreate` usa il puntatore a `HceCaptureDramManipulation`, che lavora sui dati in memoria in quest'ordine: fine stabilizzazione ottica, righe verticali, bianco (`AwbDramManipulationCapture`), riduzione del mosso, esposizione (`AeDramManipulationCapture`), infine `IPC_Setting`. È qui che passa anche il RAW. Un look personalizzato nel firmware andrebbe inserito in questi punti.

## Parti del file di aggiornamento

| Posizione nel file | Contenuto | Mappato |
|---|---|---|
| `0x000200` | Caricatore per avvii dall'esterno, avvio a `80010040` | [Quasi tutto](codice-ausiliario.md), per confronto |
| `0x100640` | Secondo avvio a `81000400`, circa 3 KB | [Sì](../analisi/studio/aggiornamento.md) |
| `0x102640` | Codice residente, da `80000180` | Sì |
| `0x1a0240` | Piattaforma, 3A e resa, da `80084b20` | Sì |
| `0x33fc48` | Video, USB, riproduzione, volti e database, da `802244e8` | Sì |
| `0x735ce4` | Logica camera, menu e scatto, da `8061a540`, e dati da `809a1130` | Sì |
| `0xa44840` | Disco delle risorse | [Sì](risorse.md) |
| `0xa4f240` – `0xa54a40` | Quattro programmi audio del coprocessore, a `bfc08000`, contenuti nel disco | [Sì](codice-ausiliario.md) |

## Thread

141 thread di cui il codice mostra chiaramente la funzione. Altri vengono creati con parametri calcolati e non compaiono. `UartAgent` in questa versione non serve comandi.

| Nome | Funzione | Creato da |
|---|---|---|
| — | [`OsThreadDynamicWaitAndTerminate`](sistema/funzioni-02.md) | [`OsThreadCreateDynamic`](sistema/funzioni-02.md) |
| — | [`AppInitSensorProc`](avvio/funzioni-01.md) | [`AppInitSensorSupportFB`](avvio/funzioni-01.md) |
| — | [`AppInitSensorProc`](avvio/funzioni-01.md) | [`AppInitSensorNoSupportFB`](avvio/funzioni-01.md) |
| — | [`AppLoadPartition`](avvio/funzioni-01.md) | [`AppBootSectionInit`](avvio/funzioni-01.md) |
| — | [`CopUtilityThreadEntry`](sistema/funzioni-02.md) | [`CopPrimaryBoot`](sistema/funzioni-02.md) |
| — | [`StatPathGoMain`](sensore/funzioni-01.md) | [`StatisticsInit`](sensore/funzioni-01.md) |
| — | [`SensorIppUpdateSubmit`](sensore/funzioni-01.md) | [`SensorIppUpdateRequest`](sensore/funzioni-01.md) |
| — | [`GraphManager`](video/funzioni-01.md) | [`GraphCreate`](video/funzioni-01.md) |
| — | [`CustomUsbProtocolThread`](usb/funzioni-02.md) | [`CustomUsbAgent`](usb/funzioni-02.md) |
| — | [`CustomControlThread`](usb/funzioni-02.md) | [`CustomUsbAgent`](usb/funzioni-02.md) |
| — | [`HceProc`](resa/funzioni-01.md) | [`HostInit`](piattaforma/funzioni-04.md) |
| `` | [`HostGetMsgAccelerator`](comandi/funzioni-01.md) | [`HceMain`](camera/funzioni-01.md) |
| `Aaa` | [`StillAaaMain`](piattaforma/funzioni-03.md) | [`StillAaaStart`](piattaforma/funzioni-03.md) |
| `AaaAf` | [`StillAfMain`](piattaforma/funzioni-03.md) | [`StillAaaStart`](piattaforma/funzioni-03.md) |
| `AaaAwb` | [`StillAwbMain`](piattaforma/funzioni-03.md) | [`StillAaaStart`](piattaforma/funzioni-03.md) |
| `AaaAwb1` | [`StillAwb1Main`](piattaforma/funzioni-03.md) | [`StillAaaStart`](piattaforma/funzioni-03.md) |
| `AaaHist` | [`StillHistMain`](piattaforma/funzioni-03.md) | [`StillAaaStart`](piattaforma/funzioni-03.md) |
| `AaaHistBrowse` | [`BrowseHistMain`](piattaforma/funzioni-02.md) | [`BrowseAaaStart`](piattaforma/funzioni-02.md) |
| `AAThread` | [`AAThreadProc`](scatto/funzioni-01.md) | [`SpawnAudioAnnotationThread`](piattaforma/funzioni-04.md) |
| `Accel_GetAxisData` | [`Accel_GetAxisData`](comandi/funzioni-01.md) | [`Accel_CreateThread`](comandi/funzioni-01.md) |
| `Af_LensDrv_MF_Move` | [`Af_LensDrv_MF_Move`](fuoco/funzioni-01.md) | [`AfLensDrv_MF_Interface`](fuoco/funzioni-01.md) |
| `Af_Thread` | [`Af_Thread`](fuoco/funzioni-01.md) | [`Af_Thread_Start`](fuoco/funzioni-01.md) |
| `AgentServer` | [`AgentServer`](usb/funzioni-02.md) | [`AgentServerInit`](usb/funzioni-02.md) |
| `AppBootPrimary` | [`AppBootPrimary`](avvio/funzioni-01.md) | [`tx_application_define`](avvio/funzioni-01.md) |
| `AppSensorWaitEvent` | [`AppSensorWaitEvent`](piattaforma/funzioni-02.md) | [`AppSensorFaf`](piattaforma/funzioni-02.md) |
| `ApsEditMovieFragmenterMain` | [`ApsEditMovieFragmenterMain`](video/funzioni-05.md) | [`ApsEditMovieCmdFragment`](video/funzioni-05.md) |
| `Audio Convertor` | [`ThreadRecord`](audio/funzioni-01.md) | [`AudioRecord`](audio/funzioni-01.md) |
| `AudioCodecPlay` | [`ThreadPlay`](audio/funzioni-01.md) | [`ThrAudioProcessing`](audio/funzioni-01.md) |
| `AudioProc` | [`ThrAudioProcessing`](audio/funzioni-01.md) | [`AudioPlay`](audio/funzioni-01.md) |
| `AudioProc2nd` | [`ThrAudioProcessingSecondary`](audio/funzioni-01.md) | [`AudioPlay`](audio/funzioni-01.md) |
| `AudioStreamWriter` | [`VideoWriterMain`](video/funzioni-05.md) | [`VideoWriterMain`](video/funzioni-05.md) |
| `AvAudio Decoder` | [`ThreadAvAudioPlayDecoder`](video/funzioni-01.md) | [`AvAudioPlayReader`](video/funzioni-01.md) |
| `Browse Audio` | [`BrowseAudioRecordMain`](piattaforma/funzioni-03.md) | [`BrowseAudioStart`](piattaforma/funzioni-03.md) |
| `BrowseMovieAutoStarter` | [`BrowseMovieAutoStarter`](video/funzioni-06.md) | [`BrowseMovieStart`](video/funzioni-06.md) |
| `BrowseMpeg4Main` | [`BrowseMpeg4Main`](video/funzioni-06.md) | [`BrowseMpeg4Start`](video/funzioni-06.md) |
| `BrowseServer` | [`BrowseServer`](piattaforma/funzioni-02.md) | [`BrowseServerInit`](piattaforma/funzioni-02.md) |
| `Bulk listener` | [`PtpEPBulkListener`](usb/funzioni-02.md) | [`PtpUsbAgent`](usb/funzioni-02.md) |
| `Bulk listener` | [`PtpEPBulkListener`](usb/funzioni-02.md) | [`PtpMultiConfig`](usb/funzioni-02.md) |
| `bulk thread` | [`MassStorageBulkEpThread`](usb/funzioni-02.md) | [`MassStorageMultiConfig`](usb/funzioni-02.md) |
| `Calibration` | [`StillCalibrationMain`](piattaforma/funzioni-03.md) | [`StillCalibrationStart`](piattaforma/funzioni-03.md) |
| `CaptAlloc` | [`StillAsynchAllocator`](scatto/funzioni-01.md) | [`StillCreateAsynchAllocator`](scatto/funzioni-01.md) |
| `CaptureCount` | [`StillCaptureSequenceSync`](scatto/funzioni-01.md) | [`StillCaptureSequenceMain`](scatto/funzioni-01.md) |
| `CardCheck` | [`check_copy_card`](riproduzione/funzioni-01.md) | [`PB_CopyToCard`](riproduzione/funzioni-01.md) |
| `CardCheck` | [`card_check_move`](riproduzione/funzioni-01.md) | [`Restoration`](riproduzione/funzioni-01.md) |
| `Cec Main` | [`CecSrvThread`](display/funzioni-01.md) | [`CecCommonDo`](display/funzioni-01.md) |
| `CmdDispatcher` | [`UsbCmdDispatcher`](usb/funzioni-03.md) | [`UsbCameraCommandDispatcherInit`](usb/funzioni-03.md) |
| `cntl thread` | [`ControlEpThread`](usb/funzioni-02.md) | [`MassStorageAgent`](usb/funzioni-02.md) |
| `cntl thread` | [`ControlEpThread`](usb/funzioni-02.md) | [`MassStorageMultiConfig`](usb/funzioni-02.md) |
| `Control listener` | [`PtpEPControlListener`](usb/funzioni-03.md) | [`PtpUsbAgent`](usb/funzioni-02.md) |
| `Control listener` | [`PtpEPControlListener`](usb/funzioni-03.md) | [`PtpMultiConfig`](usb/funzioni-02.md) |
| `CpuLoad` | [`CpuLoadThread`](sistema/funzioni-02.md) | [`OsSysCheckRunCpuTest`](sistema/funzioni-02.md) |
| `CpuThread` | [`CpuThreadEntry`](sistema/funzioni-02.md) | [`CopInit`](sistema/funzioni-02.md) |
| `CustomUsb` | [`CustomUsbAgent`](usb/funzioni-02.md) | [`CustomUsbInit`](usb/funzioni-02.md) |
| `DcCbThread` | [`DcCbThread`](piattaforma/funzioni-02.md) | [`DirectDcConversion`](piattaforma/funzioni-02.md) |
| `DcfEventManager` | [`DcfEventManager`](piattaforma/funzioni-04.md) | [`ApsDcfInit`](piattaforma/funzioni-04.md) |
| `DCM Check Thread` | [`dcm_check_thread`](riproduzione/funzioni-01.md) | [`DCM_Init`](riproduzione/funzioni-01.md) |
| `DelayOff` | [`IpuUnitOffDelay`](sensore/funzioni-01.md) | [`SensorSetMode`](sensore/funzioni-01.md) |
| `DirectPlayWav` | [`DirectPlayWavAsync`](piattaforma/funzioni-02.md) | [`DirectPlayWav`](piattaforma/funzioni-02.md) |
| `DirectPlayWavEx` | [`DirectPlayWavAsyncEx`](piattaforma/funzioni-02.md) | [`DirectPlayWavEx`](piattaforma/funzioni-02.md) |
| `DirectPlayWavRepeat` | [`DirectPlayWavRepeatThread`](piattaforma/funzioni-02.md) | [`DirectPlayWavRepeat`](piattaforma/funzioni-02.md) |
| `Display_FaceRegistrationFailedDelayThread` | [`Display_FaceRegistrationFailedDelayThread`](interfaccia/funzioni-03.md) | [`CaptureImageSingle`](modi/funzioni-01.md) |
| `DPOF_CertifyThread` | [`DPOF_CertifyThread`](riproduzione/funzioni-01.md) | [`DPOF_Start`](riproduzione/funzioni-01.md) |
| `DpsConfigurePrinter` | [`DpsConfigurePrinter`](usb/funzioni-02.md) | [`DpsManager`](usb/funzioni-02.md) |
| `DpsManager` | [`DpsManager`](usb/funzioni-02.md) | [`DpsInit`](usb/funzioni-02.md) |
| `DpsResponderTransaction` | [`DpsResponderTransaction`](usb/funzioni-02.md) | [`DpsInit`](usb/funzioni-02.md) |
| `DrawDateStamp` | [`StillCaptureDrawDateStamp`](scatto/funzioni-01.md) | [`StillCaptureImageProcess`](scatto/funzioni-01.md) |
| `FD_TASK` | [`FD_Task`](volti/funzioni-03.md) | [`For_UI_FD_Task_start`](volti/funzioni-03.md) |
| `FileCompressor` | [`StillFileCompressorMain`](scatto/funzioni-01.md) | [`StillFileCompressorStart`](scatto/funzioni-01.md) |
| `FileCreator` | [`StillFileCreatorMain`](scatto/funzioni-01.md) | [`StillFileCreatorStart`](scatto/funzioni-01.md) |
| `FileListOperation` | [`AsyncFileListOperation`](piattaforma/funzioni-03.md) | [`AppFileListOperation`](piattaforma/funzioni-03.md) |
| `FQP Field` | [`StillHandleQuickPreviewFirstField`](scatto/funzioni-01.md) | [`StillCaptureFrame`](scatto/funzioni-01.md) |
| `FR_TASK` | [`FR_Task`](volti/funzioni-03.md) | [`For_UI_FR_Task_start`](volti/funzioni-03.md) |
| `Get_PrinterCapa_Fail` | [`get_printercapa_fail`](riproduzione/funzioni-02.md) | [`Pictbridge_GetCapability`](riproduzione/funzioni-02.md) |
| `HceMain` | [`HceMain`](camera/funzioni-01.md) | [`HceProc`](resa/funzioni-01.md) |
| `HcePreBoot` | [`HcePreBootProc`](camera/funzioni-01.md) | [`AppStartHcePreBootProc`](avvio/funzioni-01.md) |
| `Image` | [`BrowseImageMain`](piattaforma/funzioni-03.md) | [`BrowseImageStart`](piattaforma/funzioni-03.md) |
| `ImageStrip` | [`StillImageCompressStripStart`](scatto/funzioni-01.md) | [`StillCreateFile`](scatto/funzioni-01.md) |
| `Init_CheckRTC` | [`Init_CheckRTC`](comandi/funzioni-01.md) | [`Init_HmCreate`](comandi/funzioni-01.md) |
| `Init_Osd` | [`Init_Osd`](camera/funzioni-01.md) | [`InitPreBootProc2`](camera/funzioni-01.md) |
| `LDC QP YUV` | [`StillHandleQuickPreviewYUV`](scatto/funzioni-01.md) | [`StillCreateFile`](scatto/funzioni-01.md) |
| `Led blink` | [`LedBlink`](aggiornamento/funzioni-01.md) | [`LedStart`](aggiornamento/funzioni-01.md) |
| `MassStorage` | [`MassStorageAgent`](usb/funzioni-02.md) | [`MassStorageInit`](usb/funzioni-02.md) |
| `MemoryWriterToFile` | [`MemoryWriterToFile`](video/funzioni-05.md) | [`MemoryWriterAudioToDram`](video/funzioni-05.md) |
| `Mjpeg Trim` | [`BrowseMjpegTrim`](video/funzioni-06.md) | [`ApsEditMovie`](video/funzioni-05.md) |
| `Mount` | [`AsyncMediaMount`](piattaforma/funzioni-04.md) | [`AppMediaMount`](piattaforma/funzioni-04.md) |
| `Movie Decoder` | [`BrowseDecoderMain`](video/funzioni-05.md) | [`BrowseMovieStart`](video/funzioni-06.md) |
| `Movie Reader` | [`BrowseReaderMain`](video/funzioni-05.md) | [`BrowseMovieStart`](video/funzioni-06.md) |
| `Movie Scaler` | [`BrowseScalerMain`](video/funzioni-05.md) | [`BrowseMovieStart`](video/funzioni-06.md) |
| `Mpeg4AbortRoutine` | [`BrowseMpeg4AbortThread`](video/funzioni-06.md) | [`BrowseMpeg4ErrorHandler`](video/funzioni-06.md) |
| `MSMultiTerm` | [`MassStorageMultiTerminator`](usb/funzioni-02.md) | [`MassStorageMultiClose`](usb/funzioni-02.md) |
| `MultiUsbAgent` | [`MultiUsbAgent`](usb/funzioni-03.md) | [`MultiAgentInit`](usb/funzioni-03.md) |
| `no name` | [`_Process(unsigned long)`](album/funzioni-06.md) | [`PCThread::Create(unsigned long)`](album/funzioni-06.md) |
| `NotBlockingPrints` | [`NotBlockingMain`](sistema/funzioni-01.md) | [`DebugInit`](sistema/funzioni-01.md) |
| `OIS_HPS_for_Seq` | [`OIS_HPS_for_Seq`](ottica/funzioni-01.md) | [`OIS_Shutter1Press_Preprocess`](ottica/funzioni-01.md) |
| `OTS_ControlThread` | [`OTS_ControlThread`](modi/funzioni-01.md) | [`OTS_MainHandler`](modi/funzioni-01.md) |
| `PackAudio` | [`StillPackAudioChunk`](video/funzioni-05.md) | [`StillAudioStart`](video/funzioni-05.md) |
| `PathStatisticsDcSwProcess` | [`PathStatisticsDcSwProcess`](immagine/funzioni-01.md) | [`Go`](immagine/funzioni-01.md) |
| `PreviewLDC` | [`StillPreviewLDCMain`](piattaforma/funzioni-03.md) | [`StillPreviewLDCStart`](piattaforma/funzioni-03.md) |
| `PreviewMode` | [`StillPreviewMain`](piattaforma/funzioni-03.md) | [`StillPreviewStart`](piattaforma/funzioni-03.md) |
| `PtpEventManager` | [`PtpEventManager`](usb/funzioni-03.md) | [`PtpEventManagerInit`](usb/funzioni-03.md) |
| `PtpEventSender` | [`PtpEventSender`](usb/funzioni-03.md) | [`PtpEventManagerInit`](usb/funzioni-03.md) |
| `PtpStreamSendData` | [`PtpStreamSendData`](usb/funzioni-02.md) | [`PtpStartStreamer`](usb/funzioni-02.md) |
| `PtpUsbAgent` | [`PtpUsbAgent`](usb/funzioni-02.md) | [`PtpInit`](usb/funzioni-02.md) |
| `SectionInit` | [`AppBootSectionInit`](avvio/funzioni-01.md) | [`AppBootStartSectionProc`](avvio/funzioni-01.md) |
| `SetIMG_ToUSP` | [`SetIMG_ToUSP`](fabbrica/funzioni-01.md) | [`TestForte_UpdateUSP`](fabbrica/funzioni-01.md) |
| `StatAe` | [`SensorAe`](sensore/funzioni-01.md) | [`StatisticsStart`](sensore/funzioni-01.md) |
| `Statistics` | [`Statistics`](video/funzioni-02.md) | [`Filter`](video/funzioni-02.md) |
| `StatisticsAeCapture` | [`StatisticsAeCapture`](sensore/funzioni-01.md) | [`StatisticsOpenCapture`](sensore/funzioni-01.md) |
| `StatisticsAf` | [`StatisticsAf`](video/funzioni-02.md) | [`Filter`](video/funzioni-02.md) |
| `StatisticsAfCapture` | [`StatisticsAfCapture`](sensore/funzioni-01.md) | [`StatisticsOpenCapture`](sensore/funzioni-01.md) |
| `StatisticsAwb` | [`StatisticsAwb`](video/funzioni-02.md) | [`Filter`](video/funzioni-02.md) |
| `StatisticsAwb1` | [`StatisticsAwb1`](video/funzioni-02.md) | [`Filter`](video/funzioni-02.md) |
| `StatisticsAwb1Capture` | [`StatisticsAwb1Capture`](sensore/funzioni-01.md) | [`StatisticsOpenCapture`](sensore/funzioni-01.md) |
| `StatisticsAwbCapture` | [`StatisticsAwbCapture`](sensore/funzioni-01.md) | [`StatisticsOpenCapture`](sensore/funzioni-01.md) |
| `StatisticsHistCapture` | [`StatisticsHistCapture`](sensore/funzioni-01.md) | [`StatisticsOpenCapture`](sensore/funzioni-01.md) |
| `StillCaptMain` | [`StillCaptureMain`](scatto/funzioni-01.md) | [`StillCaptureStart`](scatto/funzioni-01.md) |
| `StillMpeg4Main` | [`StillMpeg4Main`](video/funzioni-05.md) | [`StillMpeg4Start`](video/funzioni-05.md) |
| `StillPreviewDistServMain` | [`StillPreviewDistServMain`](piattaforma/funzioni-03.md) | [`StillPreviewMain`](piattaforma/funzioni-03.md) |
| `StillServer` | [`StillServer`](piattaforma/funzioni-04.md) | [`StillServerInit`](piattaforma/funzioni-04.md) |
| `Store` | [`StillStoreMain`](scatto/funzioni-01.md) | [`StillStoreStart`](scatto/funzioni-01.md) |
| `Stream` | [`StillStreamMain`](video/funzioni-05.md) | [`StillStreamStart`](video/funzioni-05.md) |
| `StreamAudio` | [`StillAudioMain`](video/funzioni-05.md) | [`StillAudioStart`](video/funzioni-05.md) |
| `StreamEncoder` | [`StillEncoderMain`](video/funzioni-05.md) | [`StillEncoderStart`](video/funzioni-05.md) |
| `StreamLDC` | [`StillLDCMain`](video/funzioni-05.md) | [`StillLDCStart`](video/funzioni-05.md) |
| `StreamRaw` | [`StillRawVideo`](video/funzioni-05.md) | [`StillRawVideoStart`](video/funzioni-05.md) |
| `SysCheck` | [`OsSysCheck`](sistema/funzioni-02.md) | [`OsSysCheckCreate`](sistema/funzioni-02.md) |
| `TautologyThread` | [`TautologyThread`](fabbrica/funzioni-01.md) | [`Tautology_StartThread`](fabbrica/funzioni-01.md) |
| `TestProc` | [`TestProc`](fabbrica/funzioni-01.md) | [`HCE_ChangeHCEMode4Bootup`](modi/funzioni-01.md) |
| `ThrDivisionHandler` | [`ThrDivisionHandler`](immagine/funzioni-01.md) | [`Go`](immagine/funzioni-01.md) |
| `ThrInternalGo` | [`ThrInternalGo`](immagine/funzioni-02.md) | [`Go`](immagine/funzioni-02.md) |
| `ThrVopuServer` | [`VopuServerMain`](display/funzioni-01.md) | [`VOPU_RegisterIsr`](sistema/funzioni-03.md) |
| `TSP_ControlThread` | [`TSP_ControlThread`](comandi/funzioni-01.md) | [`TSP_ThreadCreate`](comandi/funzioni-01.md) |
| `UartAgent` | [`UartAgent`](usb/funzioni-02.md) | [`UartAgentInit`](usb/funzioni-02.md) |
| `UfiFlushThread` | [`FlushThread`](usb/funzioni-02.md) | [`MassStorageMediaFlush`](usb/funzioni-02.md) |
| `Usb Hub` | [`UsbHostHubMain`](usb/funzioni-01.md) | [`UsbHostOpen`](usb/funzioni-01.md) |
| `UsbAgent` | [`UsbAgent`](usb/funzioni-03.md) | [`WdmMassStorageInit`](usb/funzioni-03.md) |
| `UsbAgent` | [`UsbAgent`](usb/funzioni-03.md) | [`UsbAgentInit`](usb/funzioni-03.md) |
| `Vendor listener` | [`PtpVendorEPControlListener`](usb/funzioni-02.md) | [`PtpUsbAgent`](usb/funzioni-02.md) |
| `Yuv AsynchAlloc` | [`StillYuvAllocator`](scatto/funzioni-01.md) | [`StillCapturePrepareDataBuffers`](scatto/funzioni-01.md) |
| `Z2c Writer` | [`thrZ2cWriteByte`](librerie/funzioni-01.md) | [`Z2cInit`](librerie/funzioni-01.md) |
| `ZoomOpen` | [`ZoomOpen`](ottica/funzioni-01.md) | [`InitPreBootProc1`](avvio/funzioni-01.md) |
