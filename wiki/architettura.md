# Architecture

[Home](README.md)

32-bit little-endian MIPS processor, Zoran COACH 10 platform, ThreadX operating system. Code name of the camera: COLUMBUS_IEL.

## Layers

| Layer | Typical prefixes | Written by |
|---|---|---|
| Interface and camera logic | `HCE_`, `UI_`, `ui_osd_`, `Af_`, `Ae`, `Awb`, `IPC_` | Samsung |
| Link between the two | `Hce…` (the platform calls Samsung), `I43_…` (Samsung calls the platform) | both |
| Services | `App…`, `Still…`, `Browse…`, `DirectMovie…` | Zoran |
| System and drivers | `Os…`, `Path…`, `Sensor…`, `Vopu…`, `_tx_…`, `_fx_…` | Zoran, Express Logic |
| External components | `FT_`, `HB_`, `png_`, `ImmVibe…`, `MC…`, `dio…` | third parties |

The layers are deduced from names and paths.

## Power on

`_start` → `main` → ThreadX → `tx_application_define` → thread `AppBootPrimary` → `AppBootSectionInit`, which loads the other parts and starts display and sensor → `HceProc` creates the `HceMain` thread → `HCE_ChangeHCEMode4Bootup` enters the first mode.

## One shot, image side

`CaptureOnFileCreate` uses the pointer to `HceCaptureDramManipulation`, which works on the data in memory in this order: end of optical stabilization, vertical lines, white balance (`AwbDramManipulationCapture`), anti-shake filter, exposure (`AeDramManipulationCapture`), and last `IPC_Setting`. RAW saving also happens here. A custom look in the firmware would go in these places. Full list: [color study](../analisi/studio/colore.md#1-from-sensor-to-jpeg).

## Parts of the update file

| Position in the file | Content | Mapped |
|---|---|---|
| `0x000200` | Loader for external boot, starts at `80010040` | [Almost all](codice-ausiliario.md), by comparison |
| `0x100640` | Second boot at `81000400`, about 3 KB | [Yes](../analisi/studio/aggiornamento.md) |
| `0x102640` | Resident code, from `80000180` | Yes |
| `0x1a0240` | Platform, 3A and image processing, from `80084b20` | Yes |
| `0x33fc48` | Video, USB, playback, faces and database, from `802244e8` | Yes |
| `0x735ce4` | Camera logic, menus and shooting, from `8061a540`, and data from `809a1130` | Yes |
| `0xa44840` | Resource disk | [Yes](risorse.md) |
| `0xa4f240` – `0xa54a40` | Four audio programs for the coprocessor, at `bfc08000`, stored in the disk | [Yes](codice-ausiliario.md) |

## Threads

141 threads whose function is clear in the code. Others are created with computed parameters and are not listed. `UartAgent` serves no commands in this version: bit 2 of the fixed setting `0x29` is 0 ([debug serial port](../analisi/studio/ottica-hardware.md#debug-serial-port)).

| Name | Function | Created by |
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
