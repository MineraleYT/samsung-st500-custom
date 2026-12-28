# Sensore: funzioni, parte 1 di 1

[Inizio](../README.md) · [Sensore](README.md)

## Os/Sensor/Driver/ConfigSensorC10.c

9 funzioni, da `8013bea8` a `8013f5b4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8013bea8` | `BuildSensorGeometryCalculate` | 6428 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `Sensor: FRM_SX is too small`, `error: using 3H sensor with with illegal number …`. Dati: `sSensorMode`, `byIRPipeDelay`, `byIRCurrentOutputOrder` +2 | `__assfail`, `SensorSetDefaultMbnSideWindow`, `SensorSetDefaultMbnTopWindow`, `OsSysHaltEx`, `PoolFreeEx` +1 | `BuildSensorGeometryByVersion`, `BuildSensorGeometry` |
| `8013d7c4` | `BuildSensorGeometryByVersion` | 100 |  | `BuildSensorGeometryCalculate` | `SdiModeVideo`, `SensorExecBleCfg` |
| `8013d828` | `BuildSensorGeometry` | 40 | Breve; unica chiamata a `BuildSensorGeometryCalculate` | `BuildSensorGeometryCalculate` | `SdiModeStill`, `SdiConfigVideo`, `SdiModeStill` |
| `8013d850` | `BuildZoomGeometryCalculate` | 7160 | Testi: `Altering ItgImg?? regs`, `Not handled uiStatFirstPixelColor value`. Dati: `sSensorMode`, `hRawClient` | `memset`, `SensorGetNightModeFixAdjustment`, `TimingMark`, `PoolAllocEx`, `OsSysHaltEx` +10 | `BuildZoomGeometryByVersion`, `BuildZoomGeometry` |
| `8013f448` | `BuildZoomGeometryByVersion` | 224 | Testi: `[ERR]: %s(%d): Assert Failed`. Dati: `sSensorMode` | `BuildZoomGeometryCalculate`, `Printf_B` | `SdiSetWindow` |
| `8013f528` | `InitZoomGeometry` | 36 | Breve; unica chiamata a `memset` | `memset` | — |
| `8013f54c` | `BuildZoomGeometry` | 28 | Breve; unica chiamata a `BuildZoomGeometryCalculate` | `BuildZoomGeometryCalculate` | `SdiSetWindow` |
| `8013f568` | `BuildSimpleAfmsGeometry` | 76 | Dati: `sSensorMode` | — | — |
| `8013f5b4` | `BayernPixelColor` | 152 | Testi: `[ERR]: %s(%d): Invalid firstColor %d`. Dati: `patterns.0` | `Printf_B` | `ApsDefPixFix` |

## Tra Os/Sensor/Driver/ConfigSensorC10.c e Os/Sensor/Driver/CustomSensor/CustomSensor.c

33 funzioni, da `8013f64c` a `80140de4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8013f64c` | `SensorGetPattern` | 180 |  | `memcpy` | `SensorSetExposure`, `SensorSetGain` |
| `8013f700` | `SensorSetDataLut` | 168 | Dati: `sSensorMode` | — | — |
| `8013f7a8` | `SensorStrobeUpdateStatus` | 28 | Dati: `bStrobeRequested`, `bStrobeTriggered` | — | `IsrStartOfFrame` |
| `8013f7c4` | `SensorWasStrobeTriggered` | 12 | Restituisce `bStrobeTriggered` | — | — |
| `8013f7d0` | `SensorStrobeRequest` | 100 | Dati: `uiStrobeDuration`, `uiStrobeDelay`, `bStrobeRequested` | `_tx_thread_interrupt_control` | `SensorStrobeTrigger`, `StatisticsActivate` |
| `8013f834` | `SensorRerRequest` | 8 | Restituisce sempre 1 | — | — |
| `8013f83c` | `SensorRerConfig` | 52 | Dati: `uiRerCount`, `bRerPulse`, `uiRerDuration` +2 | — | `StillOnCfgRer` |
| `8013f870` | `SensorStrobeConfig` | 80 | Dati: `uiStrobeDuration`, `uiStrobeDelay` | `_tx_thread_interrupt_control` | `StillOnCfgStrobe` |
| `8013f8c0` | `SensorStrobeEnable` | 40 | Dati: `bStrobeEnable`, `bRerEnable` | — | `AeVerdict`, `StillOnSetRerMode`, `StillOnSetStrobeMode`, `StillCaptureFrame` |
| `8013f8e8` | `SensorStrobeIsActive` | 28 | Dati: `bStrobeEnable`, `bRerEnable` | — | `SensorStrobeTrigger`, `StillCaptureFrame` |
| `8013f904` | `SensorSetStrobePins` | 348 | Dati: `bRerUsePin`, `byExtPinPolarity` | `GpioGroupSelect` | `StillOnSetStrobePins` |
| `8013fa60` | `SensorStrobeTrigger` | 80 |  | `SensorStrobeIsActive`, `SensorStrobeRequest` | `SensorStrobeActivate`, `StillPrepareCaptureRawFromSensor` |
| `8013fab0` | `SensorGetExposureLock` | 64 | Dati: `sSensorMode`, `sSensorStatus` | — | `SensorSetExposure` |
| `8013faf0` | `SensorWriteExposureBuffer` | 160 | Dati: `sSensorStatus`, `sSensorMode`, `sSensorFunctions` +3 | — | `SensorSetExposure` |
| `8013fb90` | `SensorSetExposure` | 220 | Dati: `sSensorMode`, `sSensorStatus`, `pbyExposureBuffer` | `SensorGetExposureLock`, `IsNextFrameValid`, `SensorGetPattern`, `SensorWriteExposureBuffer` | `SensorSetCustomExposureEntry`, `StillOnSetExposure`, `Statistics`, `StillCaptureFrame` |
| `8013fc6c` | `SensorGetExposure` | 52 | Dati: `sSensorMode`, `sSensorStatus` | — | `SensorGetVsyncCount`, `SensorGetMotionVttOffset`, `StatisticsActivateCapture`, `StatisticsActivate`, `SensorReadEx` +8 |
| `8013fca0` | `SensorGetVsyncCountEntry` | 116 | Dati: `sSensorMode`, `sSensorStatus` | — | `SensorGetVsyncCount` |
| `8013fd14` | `SensorGetVsyncCount` | 44 |  | `SensorGetExposure`, `SensorGetVsyncCountEntry` | `SensorGetExposureTimeByMotionGrade`, `SensorGetExposureTimeAccuracy`, `MonitorExposureManual` |
| `8013fd40` | `SensorSetCustomExposureEntry` | 352 | Dati: `sSensorMode`, `sSensorStatus` | `memcpy`, `SensorSetExposure` | `AppSetCustomExposure` |
| `8013fea0` | `SensorExposureLock` | 80 | Dati: `sSensorMode`, `sSensorStatus` | — | — |
| `8013fef0` | `SensorExposureUnlock` | 72 | Dati: `sSensorMode`, `sSensorStatus` | — | — |
| `8013ff38` | `SensorSetMotionGrade` | 12 | Imposta `uiMotionGrade` | — | `StabilizerGetMotion`, `StillPreviewDistServMain`, `StillPreviewMain` |
| `8013ff44` | `SensorGetMotionGrade` | 12 | Restituisce `uiMotionGrade` | — | `SensorGetExposureTimeByMotionGrade` |
| `8013ff50` | `SensorSetMotionFrameDistance` | 12 | Imposta `uiMotionFrameDistance` | — | `StabilizerGetMotion` |
| `8013ff5c` | `SensorGetMotionFrameDistance` | 12 | Restituisce `uiMotionFrameDistance` | — | `SensorGetExposureTimeAccuracy` |
| `8013ff68` | `SensorGetExposureTimeByMotionGrade` | 648 |  | `SensorGetMotionGrade`, `__floatsidf`, `__muldf3`, `__eqdf2`, `__ltdf2` +3 | `SensorGetMotionVttOffset` |
| `801401f0` | `SensorGetExposureTimeAccuracy` | 312 |  | `SensorGetMotionFrameDistance`, `__floatsidf`, `__muldf3`, `SensorGetVsyncCount`, `__adddf3` | — |
| `80140328` | `SensorGetMotionVttOffset` | 328 |  | `SensorGetExposure`, `SensorGetExposureTimeByMotionGrade`, `__eqdf2`, `__divdf3`, `log10` +4 | — |
| `80140470` | `SdiSetPowerMode` | 8 | Restituisce sempre 1 | — | via puntatore: `SensorOpenCustom` |
| `80140478` | `SdiSetWindow` | 756 | Dati: `sSensorMode`, `sSensorStatus`, `uwFieldSizes.1` +2 | `BuildZoomGeometryByVersion`, `DcuClientSet`, `DcuClientSubmit` | `SdiModeStill`, `SdiModeVideo` |
| `8014076c` | `SdiModeStill` | 748 | Dati: `sSensorMode`, `sCustomParams`, `pbyRawBuffer` +2 | `SensorGetFreeBuffer`, `SensorSetEvent`, `SensorWaitForEvent`, `DcuClientSet`, `BuildSensorGeometry` +3 | via puntatore: `SdiInit` |
| `80140a58` | `SdiModeVideo` | 908 | Dati: `sSensorMode`, `bFirstExecution.0`, `sSensorStatus` +1 | `SensorExecBleCfg`, `SensorBleUpdateRequest`, `BuildSensorGeometryByVersion`, `SdiSetWindow`, `SensorSetLscFieldParameters` +6 | via puntatore: `SdiInit` |
| `80140de4` | `SdiInit` | 424 | Dati: `sSensorMode`, `sCustomParams` | `SensorGetHShift`, `SensorGetBitsPerPixel` | `SensorOpenCustom` |

## Os/Sensor/Driver/CustomSensor/CustomSensor.c

2 funzioni, da `80140f8c` a `80141250`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80140f8c` | `SensorOpenCustom` | 708 | Dati: `sSensorMode`, `sCustomParams`, `sSensorFunctions` +2 | `PoolAllocEx`, `SensorSetCurrentFrame`, `SdiInit` | `StillCustomSensorEnable`, `StillCaptureRawFromRawIn` |
| `80141250` | `SensorCloseCustom` | 304 | Dati: `hRawClient`, `psRealSensorFunctions`, `sSensorFunctions` +2 | `DcuSetClientControls`, `DcuClientStop`, `PoolFreeEx`, `SensorSetFunctionalPins`, `SensorSetData` | `StillCustomSensorEnable`, `StillCaptureRawFromRawIn` |

## Tra Os/Sensor/Driver/CustomSensor/CustomSensor.c e Os/Sensor/Statistics/StatisticsC10.c

2 funzioni, da `80141380` a `801413b4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80141380` | `IsrVbs` | 52 | Testi: `<VBS>`. Dati: `bWaitForVbs` | `TimingMark`, `SensorSetEvent` | via puntatore: `StatisticsInit` |
| `801413b4` | `StatisticsSetAeDataSelect` | 12 | Imposta `uiAeDataSelect` | — | `AppSetParamLong`, `StatisticsInit` |

## Os/Sensor/Statistics/StatisticsC10.c

67 funzioni, da `801413c0` a `80147f44`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801413c0` | `StatisticsGetIpsData` | 96 | Testi: `Invalid mode number.`. Dati: `sIpsDataStatArr` | `OsSysHaltEx` | `StatisticsInit`, `StatisticsSetImageProcessing`, `StatisticsSetGeometry`, `StatisticsGetDcBuffSize`, `StatisticsImageProcessingEnable` +4 |
| `80141420` | `StatisticsUninit` | 240 | Dati: `txStatIPMutex`, `txAeReadyCapture`, `txAwb1ReadyCapture` +14 | `_tx_mutex_delete`, `_tx_queue_delete`, `_tx_semaphore_delete`, `PathDestroy`, `_tx_isr_unregister` +1 | `SensorRelease` |
| `80141510` | `StatisticsSetEvent` | 48 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `txStatEvent` | `_tx_event_flags_set` | `IsrPathGo`, `StatisticsSetStillDCBuffer`, `StatPathGoMain`, `StillCaptureFrame` |
| `80141540` | `IsrPathGo` | 332 | Testi: `<INT 3>`, `Cannot do field stat + Optimized ANR`, `Sensor PathGo collision`. Dati: `byGoPath`, `bPendingPathGo`, `sSensorMode` +2 | `TimingMark`, `_tx_event_flags_info_get`, `SensorSetEvent`, `OsSysHaltEx`, `StatisticsSetEvent` | via puntatore: `StatisticsInit` |
| `8014168c` | `StatisticsReset` | 72 |  | — | `SdiModeStill` |
| `801416d4` | `StatisticsSetInputBufferDci` | 12 | Imposta `pbyCurrentBufferDci` | — | `StatisticsStop`, `SensorReadEx` |
| `801416e0` | `StatisticsQueueLocalClear` | 268 | Dati: `txHistReady` | `_tx_queue_info_get`, `_tx_queue_receive`, `PoolFreeEx` | `StatisticsQueueFlush` |
| `801417ec` | `StatisticsQueueFlush` | 312 | Dati: `txAeReady`, `txAfmsReady`, `txAwb1Ready` +7 | `StatisticsQueueLocalClear`, `_tx_queue_flush` | `StatisticsStop`, `StatisticsStart`, `StatisticsSetRequest`, `StatisticsCheckQueue`, `StatisticsActivatePlayback` +3 |
| `80141924` | `StatisticsStop` | 768 | Testi: `---- StatisticsStop ----`, `-- paths aborted --`, `-- queue sent --`. Dati: `bShortShutterLag`, `txIsrPathGo`, `txIsrVbs` +13 | `TimingMark`, `StatisticsSetInputBufferDci`, `_tx_isr_suspend`, `PathAbort`, `PathStatisticsIppIpsSyncEnable` +7 | `StatisticsCloseCapture`, `SdiModeVideo` |
| `80141c24` | `StatisticsStart` | 424 | Testi: `---- StatisticsStart ----`, `StatAe`. Dati: `txSensorEvent`, `byGoPath`, `byNonActivePath` +7 | `StatisticsQueueFlush`, `TimingMark`, `_tx_event_flags_set`, `PathStatisticsSetAcquireState`, `PathStatisticsSetInterruptState` +7 | `StatisticsOpenCapture`, `SdiModeVideo` |
| `80141dcc` | `StatGeometryConvertCoordinatesVirtualToAbsolute` | 284 |  | `SensorGetActiveWindow`, `SensorGetCaps` | `StatisticsActivate` |
| `80141ee8` | `StatisticsSetRequest` | 580 | Testi: `stat: %s`. Dati: `txPatternProtect`, `uwStatPattern`, `byStatModulo` +2 | `_tx_semaphore_get`, `TimingMarkF`, `_tx_semaphore_put`, `StatisticsQueueFlush` | `StatisticsInit`, `AppSetStatisticsPattern`, `AppSetStatisticsPatternBeforeMpeg4`, `AppRestoreStatisticsPattern`, `StillCalibrationMain` |
| `8014212c` | `StatisticsInit` | 1632 | Testi: `StatEnable`, `AeReady`, `StatPattern Sem` +11. Dati: `bFirst.3`, `sStatTypes`, `txStatEnable` +43 | `_tx_semaphore_create`, `memset`, `_tx_queue_create`, `StatisticsSetRequest`, `StatisticsSetAeDataSelect` +9 | `SensorInit` |
| `8014278c` | `IsStatisticsAfmEnabled` | 72 | Dati: `sSensorMode` | — | `StatisticsActivateCapture`, `StatisticsActivate` |
| `801427d4` | `StatisticsCheckQueue` | 168 | Testi: `** Skip stat %d. No Q space. **`, `** SKIP STAT %d **` | `_tx_queue_info_get`, `Printf_B`, `TimingMarkF`, `StatisticsQueueFlush` | `StatisticsActivatePlayback`, `StatisticsActivate` |
| `8014287c` | `StatisticsSetImageProcessing` | 1240 | Testi: `StatImg %d`. Dati: `txStatIPMutex` | `StatisticsGetIpsData`, `TimingMarkF`, `_tx_mutex_get`, `_tx_mutex_put` | `StatisticsActivate`, `SensorSetLscForAnrWithId`, `StillPreviewConfigDC`, `StillOnSetImageProcessing`, `ApsStatisticsSet` +2 |
| `80142d54` | `StatisticsGetAlignedDcSize` | 52 |  | — | `StatisticsGetDcBuffSize`, `StatisticsActivateCapture`, `StatisticsFillDcInfo`, `StatisticsActivate` |
| `80142d88` | `StatisticsInt3DelayCalc` | 640 | Dati: `gulChipFreq`, `sSensorMode` | `SensorGetCaps`, `__udivdi3` | `StatisticsActivateInt3`, `StatisticsActivate` |
| `80143008` | `StatisticsGetStatType` | 96 | Testi: `Invalid statistic type!!`. Dati: `sStatTypes` | `OsSysHaltEx` | `StatisticsOpen`, `StatisticsGetWindowSize` |
| `80143068` | `StatisticsOpen` | 200 |  | `StatisticsGetStatType`, `PoolAllocEx`, `memcpy` | `StatisticsOpenDebug`, `AfStatPreviewOpen`, `AfWinOpen`, `HistStatPreviewOpen`, `HistStatPlaybackOpen` +3 |
| `80143130` | `StatisticsRelease` | 20 |  | — | `AfStatPreviewProcess`, `AfWinPreviewProcess`, `AePreviewProcess`, `AwbPreviewProcess`, `Awb1PreviewProcess` |
| `80143144` | `StatisticsGetNextType` | 644 | Testi: `Invalid statistics queue requested.`, `Failed assertion '%s' at line %d of '%s'.`. Dati: `txAwb1ReadyCapture`, `txHistReadyCapture`, `txAeReady` +7 | `OsSysHaltEx`, `_tx_queue_receive`, `memset`, `PoolFreeEx`, `__assfail` | `StatisticsAfCapture`, `StatisticsHistCapture`, `StatisticsAeCapture`, `StatisticsAwbCapture`, `StatisticsAwb1Capture` +10 |
| `801433c8` | `StatisticsRead` | 428 | Dati: `byGoPath`, `hVideoStatPath` | `_tx_thread_identify`, `_tx_thread_priority_change`, `PathStatisticsWait`, `SensorWaitForEvent`, `SensorGetAeMode` +1 | `StatisticsReadDebug`, `AfStatGetSampleLine`, `AfStatGetSampleLineCapture`, `AfWinPreviewProcess`, `HistStatProcessFrame` +6 |
| `80143574` | `StatisticsClose` | 140 |  | `PoolFreeEx` | `StatisticsCloseDebug`, `AfStatPreviewClose`, `AfWinClose`, `HistStatPreviewClose`, `HistStatPlaybackClose` +3 |
| `80143600` | `StatisticsGetWindowSize` | 204 |  | `StatisticsGetStatType` | `SensorAeCalcWindowSize`, `AfStatOpenProcessFrameCapture` |
| `801436cc` | `StatisticsAfSetMode` | 8 | Vuota: non fa nulla | — | `AfStatPreviewOpen`, `AfSetMode`, `AfWinOpen` |
| `801436d4` | `StatisticsAfSetThresholds` | 8 | Vuota: non fa nulla | — | `AfStatPreviewOpen`, `AfSetThresholds`, `AfWinOpen` |
| `801436dc` | `StatisticsUseAfs` | 8 | Vuota: non fa nulla | — | `AfInit` |
| `801436e4` | `StatisticsGetAeNumBits` | 36 | Dati: `uiAeDataSelect` | — | `SensorAe` |
| `80143708` | `StatisticsGetCaps` | 20 |  | — | `AfStatGetSampleLine`, `AfStatGetSampleLineCapture`, `AfWinPreviewProcess`, `AeGetSampleLine`, `AwbPreviewGetSampleLine` +1 |
| `8014371c` | `StatisticsRegisterProcessFuncCapture` | 100 | Dati: `pfHistOpenProcessFrameCapture`, `pfAeOpenProcessFrameCapture`, `pfAwbOpenProcessFrameCapture` +2 | — | `AfInit`, `HistInit`, `AeInit`, `AwbInit` |
| `80143780` | `StatisticsOpenCapture` | 400 | Testi: `StatisticsAwb1Capture`, `StatisticsAwbCapture`, `StatisticsAeCapture` +2. Dati: `pbyStatFullImgBuffer`, `ulStatAeMode`, `ptxStatAe` +1 | `SensorGetAeMode`, `SensorSetAeMode`, `StatisticsStart`, `OsThreadCreateEx`, `memset` +1 | `SdiModeStill` |
| `80143910` | `StatisticsStillWaitDone` | 64 | Testi: `StillWaitDone wait`, `StillWaitDone End` | `TimingMark`, `PathLock`, `PathUnlock` | `StatisticsCloseCapture`, `SensorSetMode` |
| `80143950` | `StatisticsCloseCapture` | 404 | Dati: `psInfoForClose.2`, `txAwb1ReadyCapture`, `sInfoForClose.1` +8 | `StatisticsStillWaitDone`, `_tx_queue_send`, `PoolFreeEx`, `StatisticsStop`, `SensorSetAeMode` +2 | `SdiModeStill` |
| `80143ae4` | `StatisticsFreeBufferForCapture` | 260 | Dati: `sStatInfoCaptureAe`, `sStatInfoCaptureAwb1`, `sStatInfoCaptureHist` +3 | `_tx_thread_interrupt_control`, `PoolFreeEx`, `memset` | `StatisticsAfCapture`, `StatisticsHistCapture`, `StatisticsAeCapture`, `StatisticsAwbCapture`, `StatisticsAwb1Capture` |
| `80143be8` | `StatisticsAfCapture` | 156 | Testi: `AF stopped abnormally`. Dati: `pfAfmsOpenProcessFrameCapture` | `StatisticsGetNextType`, `Printf_B`, `StatisticsFreeBufferForCapture` | via puntatore: `StatisticsOpenCapture` |
| `80143c84` | `StatisticsHistCapture` | 184 | Testi: `HistCapt %d`, `HIST stopped abnormally`, `HIST stopped abnormally`. Dati: `pfHistOpenProcessFrameCapture` | `StatisticsGetNextType`, `TimingMarkF`, `Printf_B`, `StatisticsFreeBufferForCapture` | via puntatore: `StatisticsOpenCapture` |
| `80143d3c` | `StatisticsAeCapture` | 112 | Testi: `AE stopped abnormally`. Dati: `pfAeOpenProcessFrameCapture` | `StatisticsGetNextType`, `Printf_B`, `StatisticsFreeBufferForCapture` | via puntatore: `StatisticsOpenCapture` |
| `80143dac` | `StatisticsAwbCapture` | 112 | Testi: `AWB stopped abnormally`. Dati: `pfAwbOpenProcessFrameCapture` | `StatisticsGetNextType`, `Printf_B`, `StatisticsFreeBufferForCapture` | via puntatore: `StatisticsOpenCapture` |
| `80143e1c` | `StatisticsAwb1Capture` | 112 | Testi: `AWB1 stopped abnormally`. Dati: `pfAwb1OpenProcessFrameCapture` | `StatisticsGetNextType`, `Printf_B`, `StatisticsFreeBufferForCapture` | via puntatore: `StatisticsOpenCapture` |
| `80143e8c` | `StatisticsGetStatInfo` | 180 | Dati: `sStatInfoCaptureHist`, `sStatInfoCaptureAe`, `sStatInfoCaptureAwb` +2 | — | `StatisticsActivateCapture` |
| `80143f40` | `StatisticsSetStatInfo` | 440 | Dati: `sStatInfoCaptureHist`, `sStatInfoCaptureAe`, `sStatInfoCaptureAwb` +2 | — | `StatisticsActivateCapture` |
| `801440f8` | `StatisticsSetInputBuffer` | 536 | Testi: `SetBuffer:%08X`. Dati: `sSensorStatus`, `pbyCurrentBuffer`, `sSensorMode` +1 | `TimingMarkF`, `SensorGetFields` | `SensorReadEx`, `SdiModeStill` |
| `80144310` | `StatisticsSetGeometry` | 512 | Dati: `txStatIPMutex` | `StatisticsGetIpsData`, `_tx_mutex_get`, `_tx_mutex_put`, `memset` | `StillPreviewConfigDC`, `ApsStatisticsSetGeometry`, `Filter`, `StillCaptureFrame` |
| `80144510` | `StatisticsGetDcBuffSize` | 216 | Dati: `sSensorMode` | `StatisticsGetIpsData`, `StatisticsGetAlignedDcSize` | `SensorGetCaps` |
| `801445e8` | `StatisticsImageProcessingEnable` | 264 | Dati: `TableConvIdToBitmap`, `txStatIPMutex` | `StatisticsGetIpsData`, `_tx_mutex_get`, `_tx_mutex_put` | `StatisticsActivate`, `SensorSetLscForAnrWithId`, `SensorSetLscForAnrWithIdEnable`, `StillOnSetImageProcessingEnable` |
| `801446f0` | `StatisticsImageProcessUpdate` | 804 | Dati: `txStatIPMutex` | `_tx_mutex_get`, `PathImageProcessingEnable`, `_tx_mutex_put`, `PathSetImageProcessing`, `PathStatisticsSetParams` | `StatisticsActivatePlayback`, `StatisticsActivateCapture`, `StatisticsActivate` |
| `80144a14` | `StatisticsActivatePlayback` | 1808 | Testi: `-- StatisticsActivatePlayback --`, `-- StatisticsActivatePlayback 0x%X --`, `path %d configurate:` +8. Dati: `byGoPath`, `hVideoStatPath`, `byNonActivePath` +5 | `memset`, `StatisticsGetIpsData`, `TimingMark`, `Printf_B`, `PathStatisticsAbortEventClear` +16 | `BrowseImageMain` |
| `80145124` | `StatisticsIsSensorFieldValid` | 84 | Testi: `Invalid filed number.` | `OsSysHaltEx` | `StatisticsGetLogInfo`, `StatisticsGetFieldSensorMode`, `StatisticsGetFieldSensorStatus`, `StatisticsActivateCapture`, `StatisticsLogFieldInfo` |
| `80145178` | `StatisticsCheckStatReqCapture` | 56 | Dati: `apsStatReqCaptureArr` | — | `StatisticsActivateCapture` |
| `801451b0` | `StatisticsGetLogInfo` | 56 | Dati: `apsStatLogInfoArr` | `StatisticsIsSensorFieldValid` | `StatisticsActivateCapture` |
| `801451e8` | `StatisticsGetFieldSensorMode` | 68 | Dati: `apsStatLogInfoArr` | `StatisticsIsSensorFieldValid` | `StatisticsActivateCapture` |
| `8014522c` | `StatisticsGetFieldSensorStatus` | 68 | Dati: `apsStatLogInfoArr` | `StatisticsIsSensorFieldValid` | `StatisticsActivateCapture` |
| `80145270` | `StatisticsActivateCapture` | 9528 | Testi: `Legacy stat configuration`, `Legacy capture stat configuration is no longer s…`, `%s` +56. Dati: `byNonActivePath`, `sStatTypes`, `sSensorMode` +21 | `StatisticsGetIpsData`, `StatisticsIsSensorFieldValid`, `SensorGetCaps`, `StatisticsCheckStatReqCapture`, `StatisticsGetLogInfo` +32 | `SdiModeStill` |
| `801477a8` | `StatisticsFillDcInfo` | 280 | Dati: `byGoPath`, `hVideoStatPath`, `txStatIPMutex` | `PathStatisticsGetGeometry`, `StatisticsGetAlignedDcSize`, `_tx_mutex_get`, `StatisticsGetIpsData`, `_tx_mutex_put` | `SensorQueueGet` |
| `801478c0` | `StatisticsSetDciEnable` | 12 | Imposta `bDciPathEnable` | — | `StillPreviewMain`, `StillMpeg4Main`, `StillStreamMain` |
| `801478cc` | `StatisticsStillDcPathGo` | 376 | Dati: `sSensorMode` | `PathCreateDcImage`, `memset` | `StillCaptureRawFromSensorEx` |
| `80147a44` | `StatisticsWaitForEvent` | 68 | Dati: `txStatEvent` | `_tx_event_flags_get` | `StatPathGoMain`, `StillCaptureRawFromSensorEx` |
| `80147a88` | `StatisticsActivateInt3` | 84 | Testi: `INT3 config: %d`. Dati: `txIsrPathGo` | `StatisticsInt3DelayCalc`, `TimingMarkF`, `_tx_isr_resume` | `BuildZoomGeometryCalculate` |
| `80147adc` | `StatisticsSetStillDCBuffer` | 20 | Breve; unica chiamata a `StatisticsSetEvent`. Dati: `pbyStatDcBuffer` | `StatisticsSetEvent` | `StillCaptureRawFromSensorEx` |
| `80147af0` | `StatisticsCreateStatReqCapture` | 180 | Testi: `StatReq C. %d`, `No more room for StatReq structures`. Dati: `iStatReqCaptureStructCnt`, `apsStatReqCaptureArr` | `TimingMarkF`, `PoolCallocEx`, `OsSysHaltEx` | `SdiModeStill` |
| `80147ba4` | `StatisticsDestroyStatReqCapture` | 276 | Testi: `StatReq D. %d`. Dati: `iStatReqCaptureStructCnt`, `apsStatReqCaptureArr`, `apsStatLogInfoArr` | `TimingMarkF`, `PoolFreeEx` | `SdiModeStill` |
| `80147cb8` | `StatisticsLogFieldInfo` | 492 | Testi: `Log Field %d`, `No StatReq structure was initialized yet`. Dati: `iStatReqCaptureStructCnt`, `apsStatLogInfoArr` | `TimingMarkF`, `StatisticsIsSensorFieldValid`, `PoolCallocEx`, `OsSysHaltEx` | `SdiModeStill` |
| `80147ea4` | `SensorStatisticsDisable` | 40 | Breve; unica chiamata a `_tx_semaphore_get`. Dati: `txStatEnable` | `_tx_semaphore_get` | `StillCaptureFrame` |
| `80147ecc` | `SensorStatisticsReenable` | 36 | Breve; unica chiamata a `_tx_semaphore_put`. Dati: `txStatEnable` | `_tx_semaphore_put` | `StillCaptureImageProcess` |
| `80147ef0` | `SensorStatisticsCheckDisabled` | 84 | Dati: `txStatEnable` | `_tx_semaphore_info_get` | `StatisticsActivate`, `StatPathGoMain` |
| `80147f44` | `StatisticsActivate` | 8824 | Testi: `-- StatisticsActivate --`, `path %d configurate:`, `submit path no. %d` +30. Dati: `sSensorMode`, `sStatTypes`, `bWaitForVbs` +26 | `memset`, `StatisticsGetIpsData`, `SensorStatisticsCheckDisabled`, `TimingMark`, `PathStatisticsAbortEventClear` +43 | `SdiModeVideo` |

## Tra Os/Sensor/Statistics/StatisticsC10.c e Os/Sensor/Sensor.c

19 funzioni, da `8014a1bc` a `8014ad3c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8014a1bc` | `StatPathGoMain` | 608 | Testi: `wait vbs`, `Path no. %d go!!`, `Path no. %d ended!!`. Dati: `hVideoStatPath`, `bPendingPathGo`, `bWaitForVbs` +3 | `SensorWaitForEvent`, `SensorStatisticsCheckDisabled`, `PathLock`, `TimingMarkF`, `PathGo` +8 | via puntatore: `StatisticsInit` |
| `8014a41c` | `SensorShutterConfig` | 52 | Dati: `bMsEnable`, `uiMsSubLineDelay`, `uiMsLinesDelay` +1 | — | `I43_SensorShutterConfig`, `StopHCETimer`, `AppCreateHCETimer`, `OnSensorShutterConfig` |
| `8014a450` | `SensorShutterMode` | 196 | Dati: `pfMsHandler`, `isrMsHandler`, `byPwmTimerOnCap` +2 | `_tx_isr_register`, `_tx_isr_clear`, `_tx_isr_unmask` | `SensorShutterClose` |
| `8014a514` | `SensorShutterIsEnabled` | 44 | Dati: `bMsEnable`, `byPwmTimerOnCap` | — | `SensorShutterClose` |
| `8014a540` | `SensorShutterSetPwmTimerCapInt` | 104 | Dati: `byPwmTimerOnCap`, `uiMsLinesDelay` | — | `DirectPwmTimerExecuteSeq` |
| `8014a5a8` | `IsrSensorShutterHandler` | 164 | Dati: `byPwmTimerOnCap`, `isrMsHandler`, `pfMsHandler` | `_tx_isr_mask`, `PwmTimerExecuteSeq`, `_tx_isr_unregister` | via puntatore: `SensorShutterMode` |
| `8014a64c` | `SensorWaitForEvent` | 68 | Dati: `txSensorEvent` | `_tx_event_flags_get` | `SdiModeStill`, `SdiModeVideo`, `StatisticsStop`, `StatisticsRead`, `StatisticsActivate` +18 |
| `8014a690` | `SensorClearEvent` | 20 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `txSensorEvent` | `_tx_event_flags_set` | `SdiModeVideo`, `SensortWaitForIppUpdate`, `IsrStartOfFrame`, `SensorSetMode`, `AfStatGetSampleLine` +6 |
| `8014a6a4` | `SensortWaitForIppUpdate` | 140 | Dati: `sIppUpdate` | `_tx_mutex_get`, `_tx_mutex_put`, `SensorWaitForEvent`, `SensorClearEvent` | `SensorStop` |
| `8014a730` | `SensorStrobeActivate` | 32 | Breve; unica chiamata a `SensorStrobeTrigger` | `SensorStrobeTrigger` | `SensorPrepareForExposureEnd`, `SdiModeStill` |
| `8014a750` | `SensorShutterClose` | 84 |  | `SensorShutterIsEnabled`, `SensorShutterMode` | `SensorPrepareForExposureEnd`, `SdiModeStill` |
| `8014a7a4` | `SensorPrepareForExposureEnd` | 40 |  | `SensorStrobeActivate`, `SensorShutterClose` | — |
| `8014a7cc` | `SensorPostGrab` | 8 | Restituisce sempre 1 | — | `SdiModeStill` |
| `8014a7d4` | `SensorSetPowerMode` | 92 | Dati: `uiSensorPowerMode`, `sSensorFunctions` | — | `StillOnActive`, `StillOnModeEnd`, `Filter`, `StillCaptureRawFromRawIn` |
| `8014a830` | `SensorActivateSynchronizedCapture` | 56 | Dati: `sSensorMode`, `txSensorEvent` | `_tx_event_flags_set` | — |
| `8014a868` | `SensorConfigSynchronizedCapture` | 64 | Dati: `sSensorMode`, `txSensorEvent` | `_tx_event_flags_set` | — |
| `8014a8a8` | `SensorSetHalfRes` | 708 | Dati: `sSensorMode`, `sSensorStatus` | `SensorWaitForEvent` | `AppSetParamLong`, `SensorSetCaps` |
| `8014ab6c` | `SensorSetCaps` | 464 | Dati: `sSensorMode`, `sSensorStatus`, `bShortShutterLag` +7 | `SensorSetHalfRes` | `AppSetParamLong`, `AppSetParamArray`, `SdiModeStill`, `StillPreviewConfigSubimages`, `StillPreviewMain` +5 |
| `8014ad3c` | `SensorGetCaps` | 900 | Dati: `sSensorMode`, `sSensorStatus`, `bSensorTablesLoaded` +5 | `StatisticsGetDcBuffSize`, `SensorGetNightModeFixAdjustment` | `PowerStateStart`, `AppSetParamLong`, `AppGetParamLong`, `CreateLscRes`, `LscCalib` +74 |

## Os/Sensor/Sensor.c

20 funzioni, da `8014b0c0` a `8014c00c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8014b0c0` | `SensorLoadTables` | 480 | Dati: `txSensorMutex`, `bSensorTablesLoaded`, `bItgStoppable` +4 | `_tx_mutex_get`, `PoolAllocEx`, `_tx_mutex_put` | `StillOnActive`, `Filter`, `StillCaptureRawFromRawIn` |
| `8014b2a0` | `SensorFreeTables` | 692 | Dati: `txSensorMutex`, `bSensorTablesStatic`, `pbyExposureBuffer` +4 | `_tx_mutex_get`, `PoolFreeEx`, `_tx_mutex_put` | `SensorRelease` |
| `8014b554` | `SensorSetBleConfig` | 116 | Dati: `sSensorMode`, `sSensorStatus` | — | `StillOnSetBle` |
| `8014b5c8` | `SensorSetDiffGrayConfig` | 112 | Dati: `sSensorMode`, `sSensorStatus` | — | `AppSetParamArray` |
| `8014b638` | `SensorSetBleThresholds` | 116 | Dati: `sSensorMode`, `sSensorStatus` | — | `StillOnSetBle` |
| `8014b6ac` | `SensorSetBlcMode` | 80 | Dati: `sSensorMode`, `sSensorStatus` | — | `StillOnSetMbnAuto`, `StillOnSetBle` |
| `8014b6fc` | `SensorSetBlcEnable` | 80 | Dati: `sSensorMode`, `sSensorStatus` | — | `StillOnSetImageProcessingEnable`, `StillServer` |
| `8014b74c` | `SensorSetBlcMixMode` | 128 | Dati: `sSensorMode`, `sSensorStatus` | — | `StillOnSetBle` |
| `8014b7cc` | `SensorSetBlcMixNoise` | 92 | Dati: `sSensorMode`, `sSensorStatus` | — | `StillOnSetBle` |
| `8014b828` | `SensorSetBlcNoise` | 92 | Dati: `sSensorMode`, `sSensorStatus` | — | `StillOnSetMbnManual`, `StillOnSetBle` |
| `8014b884` | `SensorWriteBlcCfg` | 408 | Dati: `sSensorStatus`, `sSensorMode` | `FrameSetCurrentBlcCfg` | `BuildZoomGeometryCalculate`, `IsrEndOfFrame`, `SensorSetMode` |
| `8014ba1c` | `SensorSetCurrentBlcCfg` | 48 | Dati: `sSensorStatus`, `sSensorMode` | — | — |
| `8014ba4c` | `SensorGetCurrentBlcCfg` | 60 | Dati: `sSensorStatus`, `sSensorMode` | — | — |
| `8014ba88` | `SensorGrabBle` | 160 | Testi: `Failed to Grab BLE`. Dati: `sSensorStatus`, `sSensorMode` | `Printf_B` | `SdiModeStill`, `SdiModeVideo` |
| `8014bb28` | `SensorFaf` | 44 | Dati: `sSensorStatus` | — | `AppSensorFaf` |
| `8014bb54` | `SensorSetLscParam` | 64 | Dati: `sSensorMode` | — | — |
| `8014bb94` | `SensorSetLscForAnrWithId` | 300 | Dati: `bLscForAnrEnableFlag`, `ulIpsLscId`, `ulLscForAnrCurrentTableId` | `PathImageProcessingCreate`, `StatisticsSetImageProcessing`, `PathImageProcessingDestroy`, `StatisticsImageProcessingEnable` | `AppImageProcessingLoadLscForAnrTableToS…`, `AppImageProcessingSetLscForAnrContext`, `StillOnSetImageProcessing` |
| `8014bcc0` | `SensorSetLscForAnrWithIdEnable` | 172 | Dati: `ulLscForAnrCurrentTableId`, `bLscForAnrEnableFlag`, `ulIpsLscId` | `StatisticsImageProcessingEnable` | `AppImageProcessingLoadLscForAnrTableToS…`, `StillOnSetImageProcessingEnable` |
| `8014bd6c` | `SensorIppUpdateSubmit` | 672 | Dati: `uiIppDataOutStart`, `sIppUpdate`, `sVsyncIsr` | `SensorWaitForEvent`, `SensorQueueSuspend`, `_tx_mutex_get`, `SensorLsConf`, `_tx_isr_register` +11 | via puntatore: `SensorIppUpdateRequest` |
| `8014c00c` | `SensorIppUpdateRequest` | 480 | Testi: `IPP Update`. Dati: `sIppUpdate` | `_tx_mutex_get`, `_tx_mutex_put`, `PoolAllocEx`, `memcpy`, `OsThreadCreateEx` +2 | `SensorSetGamma`, `SensorSetGammaWithId`, `SensorSetLsMode`, `SensorLoadLsc` |

## Tra Os/Sensor/Sensor.c e Os/Sensor/Queue.c

40 funzioni, da `8014c1ec` a `8014d94c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8014c1ec` | `SensorStart` | 508 | Testi: `ViewBleLock`. Dati: `bInitialized.1`, `sSensorViewBleLock`, `txSensorMutex` +7 | `memset`, `_tx_mutex_get`, `_tx_isr_clear`, `_tx_isr_register`, `_tx_isr_unmask` +4 | `Go`, `StillOnActive`, `Filter`, `StillCaptureRawFromRawIn` |
| `8014c3e8` | `SensorIppUpdateInit` | 56 | Testi: `IPP Update`. Dati: `sIppUpdate` | `_tx_mutex_create` | `SensorInit` |
| `8014c420` | `SensorIppUpdateRelease` | 12 | Breve; unica chiamata a `_tx_mutex_delete`. Dati: `sIppUpdate` | `_tx_mutex_delete` | `SensorRelease` |
| `8014c42c` | `IppUpdateExecute` | 40 | Dati: `sVsyncIsr` | `SensorSetEvent`, `_tx_isr_unregister` | via puntatore: `SensorIppUpdateSubmit` |
| `8014c454` | `SensorGetHShift` | 8 | Restituisce sempre 0 | — | `SdiInit`, `SdiInit` |
| `8014c45c` | `SensorRequestVideoStillFrame` | 28 | Dati: `sSensorStatus` | — | `StillDraftFrameEnable` |
| `8014c478` | `SensorStopTransaction` | 132 |  | `SensorGetQFullnes`, `DcuClientStop`, `DcuClientWaitComplete`, `DcuClientStart`, `DcuClientSet` | `SensorStop`, `SensorSetMode`, `StillPreviewAbort` |
| `8014c4fc` | `SensorStop` | 504 | Dati: `txSensorMutex`, `bSensorStarted`, `sSensorStatus` +8 | `_tx_mutex_get`, `_tx_isr_mask`, `_tx_isr_unregister`, `DcuClientClose`, `_tx_mutex_put` +6 | `Reboot`, `Go`, `StillOnModeEnd`, `Filter`, `StillCaptureRawFromRawIn` |
| `8014c6f4` | `SensorLscStillFirstFrameSet` | 12 | Imposta `bLscStillFirstFrameClear` | — | `SensorSetMode`, `SensorSetLscFieldParameters`, `SensorInit` |
| `8014c700` | `SensorLscStillFirstFrameGet` | 12 | Restituisce `bLscStillFirstFrameClear` | — | `SensorSetLscFieldParameters` |
| `8014c70c` | `SensorGetCustomIsrIndex` | 8 |  | — | `SensorCustomIsrDelayConfigure` |
| `8014c714` | `SensorGetFields` | 392 | Dati: `sSensorMode` | — | `CaptureInsertProgressiveField`, `CaptureSwapBufferEx`, `CaptureInsertField`, `StatisticsSetInputBuffer`, `SensorWaitForField` +6 |
| `8014c89c` | `SensorGetFieldAdvanced` | 440 | Testi: `SensorGetFieldAdvanced`, `warning: %s is only intended for advanced geomet…`. Dati: `sSensorMode` | `Printf_B` | `CaptureInsertProgressiveField` |
| `8014ca54` | `SensorWaitForField` | 156 |  | `SensorWaitForEvent`, `SensorGetFields` | `StillHandleQuickPreviewFirstField`, `StillCaptureRawFromSensorEx` |
| `8014caf0` | `SensorCustomIsrDelayConfigure` | 72 |  | `SensorGetCustomIsrIndex` | `DirectSensorCustomIsrDelayConfigure` |
| `8014cb38` | `SensorGetAeMode` | 12 | Restituisce `ulSensorAeMode` | — | `AppSetParamLong`, `StatisticsStart`, `StatisticsRead`, `StatisticsOpenCapture`, `StatisticsActivate` +1 |
| `8014cb44` | `SensorSetAeMode` | 20 | Dati: `ulSensorAeMode` | — | `AppSetParamLong`, `StatisticsOpenCapture`, `StatisticsCloseCapture` |
| `8014cb58` | `SensorSetTestPixel` | 48 | Dati: `sSensorMode` | — | `MonitorSensorSetTestPixel`, `StillCaptureRawFromRawIn` |
| `8014cb88` | `SensorLockBle` | 16 | Breve; unica chiamata a `_tx_mutex_get`. Dati: `sSensorViewBleLock` | `_tx_mutex_get` | `SensorGetUserBleCfg`, `SensorExecBleCfg`, `StillOnSetBle` |
| `8014cb98` | `SensorUnlockBle` | 12 | Breve; unica chiamata a `_tx_mutex_put`. Dati: `sSensorViewBleLock` | `_tx_mutex_put` | `SensorGetUserBleCfg`, `SensorExecBleCfg`, `StillOnSetBle` |
| `8014cba4` | `SensorBleUpdateRequest` | 52 | Dati: `sSensorStatus` | `_tx_thread_interrupt_control` | `SdiModeVideo`, `StillOnSetBle` |
| `8014cbd8` | `SensorGetUserBleCfg` | 152 | Dati: `sSensorMode` | `SensorLockBle`, `SensorUnlockBle` | `SensorExecBleCfg` |
| `8014cc70` | `SensorExecBleCfg` | 484 | Dati: `sSensorMode`, `sSensorStatus` | `SensorLockBle`, `SensorGetUserBleCfg`, `BuildSensorGeometryByVersion`, `_tx_thread_interrupt_control`, `SensorSetBlackLevelMode` +2 | `SdiModeVideo`, `SensorUpdateBleCfg` |
| `8014ce54` | `SensorUpdateBleCfg` | 112 | Dati: `sSensorStatus` | `SensorExecBleCfg`, `SensorWaitForEvent` | — |
| `8014cec4` | `SensorSetDefaultMbnTopWindow` | 44 |  | — | `BuildSensorGeometryCalculate` |
| `8014cef0` | `SensorSetDefaultMbnSideWindow` | 104 |  | `SensorGetCaps` | `BuildSensorGeometryCalculate` |
| `8014cf58` | `SensorSetEventPoll` | 68 | Dati: `uiEventPollVar` | — | `SensorWaitForFieldPoll` |
| `8014cf9c` | `SensorWaitForEventPoll` | 192 | Dati: `uiEventPollVar` | `OsThreadSleepMS` | `SensorWaitForFieldPoll` |
| `8014d05c` | `SensorWaitForFieldPoll` | 148 |  | `SensorSetEventPoll`, `SensorGetCaps`, `SensorWaitForEventPoll`, `SensorGetFields` | — |
| `8014d0f0` | `SensorPinCntlConfig` | 152 | Dati: `sSensorCntlParams` | `_tx_thread_interrupt_control` | `StillOnCfgSubCntl`, `StillOnCfgExpCntl` |
| `8014d188` | `SensorRequestCntlPin` | 244 | Dati: `sSensorCntlParams`, `byExtPinPolarity` | `_tx_thread_interrupt_control` | — |
| `8014d27c` | `SensorSetDataDelay` | 24 |  | — | — |
| `8014d294` | `SensorSetSyncDelay` | 24 |  | — | — |
| `8014d2ac` | `SensorDisableVsyncOnDemand` | 76 | Dati: `txSensorMutex`, `bItgStoppable` | `_tx_mutex_get`, `_tx_mutex_put` | `StillOnDisableSensorVsync` |
| `8014d2f8` | `SensorWriteGainBuffer` | 96 | Dati: `sSensorStatus`, `sSensorMode`, `sSensorFunctions` | — | `SensorSetGain` |
| `8014d358` | `SensorSetGain` | 136 | Dati: `sSensorMode`, `sSensorStatus`, `pbyGainBuffer` | `SensorGetPattern`, `SensorWriteGainBuffer` | `SensorSetGainDebug`, `StillOnSetExposure`, `Statistics` |
| `8014d3e0` | `SensorGetGain` | 52 | Dati: `sSensorMode`, `sSensorStatus` | — | `StatisticsActivateCapture`, `StatisticsActivate`, `SensorReadEx`, `SensorGetGainDebug`, `StillCalibrationHandler` +5 |
| `8014d414` | `SensorGetOffsetGain` | 260 | Dati: `sSensorMode` | `memcpy` | — |
| `8014d518` | `SensorReadEx` | 1076 | Dati: `uwEffectiveNextFrameRgbScalers`, `ulIppGammaId`, `ulIpsLscId` +5 | `memset`, `DcuClientSet`, `DcuClientSubmit`, `_tx_thread_interrupt_control`, `StatisticsSetInputBuffer` +6 | `SensorRead` |
| `8014d94c` | `SensorRead` | 32 | Breve; unica chiamata a `SensorReadEx` | `SensorReadEx` | `SdiModeVideo`, `SdiModeVideo` |

## Os/Sensor/Queue.c

22 funzioni, da `8014d96c` a `8014eacc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8014d96c` | `SensorQueueInit` | 396 | Testi: `Ready buffers`, `Processing buffers`, `Free buffers` +2. Dati: `txRawQueue`, `pbyRawQueue`, `txSensorQueueMutex` | `PoolAllocEx`, `_tx_queue_create`, `_tx_mutex_create` | `SensorInit` |
| `8014daf8` | `SensorQueueRelease` | 172 | Dati: `pbyRawQueue`, `txRawQueue`, `txSensorQueueMutex` | `PoolFreeEx`, `_tx_queue_delete`, `_tx_mutex_delete` | `SensorRelease` |
| `8014dba4` | `SensorQueueGet` | 80 | Dati: `txRawQueue` | `_tx_queue_receive`, `StatisticsFillDcInfo` | `Go`, `StillPreviewMain`, `Filter`, `StillRawVideo`, `StillStreamMain` +3 |
| `8014dbf4` | `SensorQueueSetEx` | 180 | Dati: `hRawDataPool`, `txRawQueue` | `PoolFreeEx`, `memset`, `_tx_queue_send` | `SensorQueueSet`, `StillPreviewMain`, `StillCaptureFrame` |
| `8014dca8` | `SensorQueueSet` | 36 | Breve; unica chiamata a `SensorQueueSetEx`. Dati: `sSensorStatus` | `SensorQueueSetEx` | `Go`, `DirectBufferUnlock`, `StillRawVideo`, `StillStreamMain`, `StillCaptureRawFromRawIn` |
| `8014dccc` | `SensorQueueSetStruct` | 208 | Dati: `hRawDataPool`, `txRawQueue` | `PoolFreeEx`, `memset`, `_tx_queue_send` | `StillCaptureRawFromSensorEx`, `StillCaptureFrame` |
| `8014dd9c` | `SensorPoolSet` | 16 | Dati: `hRawDataPool` | — | `Filter` |
| `8014ddac` | `SensorQueueSendDummy` | 148 | Testi: `Failed assertion '%s' at line %d of '%s'.`. Dati: `txRawQueue`, `hRawDataPool` | `memset`, `_tx_queue_send`, `__assfail` | `StillOnModeStart`, `StillOnModeEnd` |
| `8014de40` | `SensorAcquireFreeBuffer` | 304 | Dati: `hRawDataPool`, `txRawQueue`, `sSensorStatus` | `SensorGetCaps`, `PoolAllocEx`, `_tx_queue_receive`, `LastErrorSet` | `SensorGetFreeBuffer` |
| `8014df70` | `SensorSubmitForProcessing` | 44 | Breve; unica chiamata a `_tx_queue_send`. Dati: `txRawQueue` | `_tx_queue_send` | `SensorGetFreeBuffer` |
| `8014df9c` | `SensorAcquireDcFreeBuffer` | 236 | Dati: `hDcDataPool`, `sSensorStatus`, `txRawQueue` +1 | `SensorGetCaps`, `PoolAllocEx`, `_tx_queue_receive`, `LastErrorSet` | `SensorGetFreeBuffer` |
| `8014e088` | `SensorGetFreeBuffer` | 240 | Dati: `sSensorMode`, `txSensorQueueMutex` | `_tx_mutex_get`, `SensorAcquireFreeBuffer`, `SensorAcquireDcFreeBuffer`, `SensorSubmitForProcessing`, `_tx_mutex_put` | `SdiModeStill`, `SensorReadEx`, `SdiModeStill` |
| `8014e178` | `SensorSetReadyBuffer` | 148 | Dati: `txSensorQueueMutex`, `txRawQueue` | `_tx_mutex_get`, `_tx_queue_receive`, `_tx_mutex_put`, `_tx_queue_send` | `SdiModeStill`, `SdiModeVideo`, `SdiModeStill`, `SdiModeVideo` |
| `8014e20c` | `SensorQueueSuspend` | 28 | Dati: `sSensorStatus` | — | `SensorIppUpdateSubmit`, `StillPreviewAbort`, `StillOnModeStart`, `Filter`, `StillRawVideo` +2 |
| `8014e228` | `SensorQueueResume` | 32 | Dati: `sSensorStatus` | — | `SensorIppUpdateSubmit`, `StillPreviewMain`, `Filter`, `StillRawVideo`, `StillStreamMain` +1 |
| `8014e248` | `SensorQueueFlush` | 480 | Dati: `txSensorQueueMutex`, `hRawDataPool`, `txRawQueue` +2 | `memset`, `_tx_mutex_get`, `_tx_queue_receive`, `_tx_queue_send`, `_tx_mutex_put` +2 | `Filter`, `StillRawVideo`, `StillStreamMain` |
| `8014e428` | `SensorEmptyQueues` | 692 | Dati: `txSensorQueueMutex`, `txRawQueue`, `hRawDataPool` +2 | `memset`, `_tx_mutex_get`, `_tx_queue_receive`, `_tx_queue_send`, `_tx_mutex_put` +3 | — |
| `8014e6dc` | `SensorCleanQueues` | 720 | Dati: `txSensorQueueMutex`, `txRawQueue`, `hRawDataPool` +1 | `memset`, `_tx_mutex_get`, `_tx_queue_receive`, `PoolFreeEx`, `_tx_mutex_put` +1 | `SensorStop`, `SensorSetMode`, `StillCaptureRawFromSensorEx` |
| `8014e9ac` | `SensorGetQFullnes` | 128 | Dati: `hRawDataPool`, `hDcDataPool`, `txRawQueue` | `_tx_queue_info_get` | `SensorStopTransaction` |
| `8014ea2c` | `SensorGetOutQFullness` | 144 | Dati: `hRawDataPool`, `hDcDataPool`, `txRawQueue` | `_tx_queue_info_get` | — |
| `8014eabc` | `SensorPoolDcSet` | 16 | Dati: `hDcDataPool` | — | `Filter` |
| `8014eacc` | `SensorQueueDcSet` | 108 | Dati: `hRawDataPool`, `txRawQueue` | `PoolFreeEx`, `_tx_queue_send` | `StillPreviewMain`, `StillStreamMain` |

## Tra Os/Sensor/Queue.c e Os/Sensor/Statistics/Ae.c

13 funzioni, da `8014eb38` a `8014ec24`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8014eb38` | `SensorQueueDcGet` | 68 | Dati: `txRawQueue` | `_tx_queue_receive` | — |
| `8014eb7c` | `SensorInitDebug` | 8 | Restituisce sempre 1 | — | — |
| `8014eb84` | `SensorStopDebug` | 8 | Restituisce sempre 1 | — | — |
| `8014eb8c` | `SensorSetPowerModeDebug` | 8 | Restituisce sempre 1 | — | — |
| `8014eb94` | `SensorSetModeDebug` | 28 |  | — | — |
| `8014ebb0` | `SensorSetExposureDebug` | 28 |  | — | — |
| `8014ebcc` | `SensorGetExposureDebug` | 8 | Breve; unica chiamata a `SensorGetExposure` | `SensorGetExposure` | — |
| `8014ebd4` | `SensorSetGainDebug` | 28 | Breve; unica chiamata a `SensorSetGain` | `SensorSetGain` | — |
| `8014ebf0` | `SensorGetGainDebug` | 8 | Breve; unica chiamata a `SensorGetGain` | `SensorGetGain` | — |
| `8014ebf8` | `SensorWaitForEventDebug` | 8 | Breve; unica chiamata a `SensorWaitForEvent` | `SensorWaitForEvent` | — |
| `8014ec00` | `StatisticsOpenDebug` | 8 | Breve; unica chiamata a `StatisticsOpen` | `StatisticsOpen` | — |
| `8014ec08` | `StatisticsCloseDebug` | 28 | Breve; unica chiamata a `StatisticsClose` | `StatisticsClose` | — |
| `8014ec24` | `StatisticsReadDebug` | 28 | Breve; unica chiamata a `StatisticsRead` | `StatisticsRead` | — |

## Os/Sensor/Statistics/Ae.c

5 funzioni, da `8014ec40` a `8014f550`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8014ec40` | `SensorAeCalcWindowSize` | 656 | Dati: `sStatTypes`, `puiPixelsPerWindowInLine`, `uwHWindows.4` +4 | `_tx_thread_interrupt_control`, `PoolReallocEx`, `StatisticsGetWindowSize`, `memcmp` | `SensorAe` |
| `8014eed0` | `SensorAeProcessLine` | 1636 | Testi: `*** AE: uiLine = %d`, `*** AE: uiWinCropHeight = %d`, `*** AE: uiCurrYRect = %d` +6. Dati: `puiPixelsPerWindowInLine`, `puiSumGridLineRGB.2`, `puwSensorAeHGridScaled` +8 | `CPU_InvalidateDCacheRegion`, `Printf_B`, `OsThreadSleepMS`, `OsSysHaltEx`, `memset` | `SensorAe` |
| `8014f534` | `GetAeStatisticsMutex` | 16 | Breve; unica chiamata a `_tx_mutex_get`. Dati: `txAeStatisticsMutex` | `_tx_mutex_get` | `SensorAe`, `AePreviewClose` |
| `8014f544` | `PutAeStatisticsMutex` | 12 | Breve; unica chiamata a `_tx_mutex_put`. Dati: `txAeStatisticsMutex` | `_tx_mutex_put` | `SensorAe`, `AePreviewClose` |
| `8014f550` | `SensorAe` | 1612 | Testi: `AE lines ready: %d`, `AE Done: %d`, `Free Statistics` +1. Dati: `puwSensorAeHGridScaled`, `puwSensorAeVGridScaled`, `uiAeDataSelect` +7 | `SensorWaitForEvent`, `StatisticsGetAeNumBits`, `PathStatisticsWait`, `_tx_thread_interrupt_control`, `TimingMarkF` +12 | via puntatore: `StatisticsStart` |

## Tra Os/Sensor/Statistics/Ae.c e Os/Sensor/Init.c

53 funzioni, da `8014fb9c` a `8015251c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8014fb9c` | `IsrStartOfFrame` | 592 | Testi: `<NFS>`. Dati: `sSensorMode`, `ulLastNfsTimeStamp`, `uiSyncCount` +8 | `_tx_counter_get`, `TimingMark`, `SensorStrobeUpdateStatus`, `SensorSetData`, `SensorSetEvent` +1 | via puntatore: `SensorStart` |
| `8014fdec` | `IsrEndOfFrame` | 568 | Testi: `<EOI>`, `Disable INT3`. Dati: `sSensorMode`, `sSensorStatus`, `sLscOnEoi` +1 | `TimingMark`, `PowerCommitData`, `SensorGetCaps`, `SensorWriteBlcCfg`, `SensorSetEvent` +6 | via puntatore: `SensorStart` |
| `80150024` | `IsrExposureChange` | 20 | Dati: `uiTempExposureCount`, `uiExposureCount` | — | via puntatore: `SensorStart` |
| `80150038` | `IsNextFrameValid` | 12 | Restituisce `bNextFrameValid` | — | `SensorSetExposure` |
| `80150044` | `SetNextFrameInvalid` | 32 | Dati: `uiExposureCount`, `bNextFrameValid`, `uiSyncCount` | — | `SdiModeStill`, `SdiModeVideo` |
| `80150064` | `SensorGetCurrentFrame` | 12 | Restituisce `uiFrameCount` | — | `SdiModeVideo`, `StatisticsActivateCapture`, `StatisticsActivate`, `SensorReadEx`, `AfStatPreviewProcess` +5 |
| `80150070` | `SensorSetCurrentFrame` | 12 | Imposta `uiFrameCount` | — | `SensorOpenCustom`, `SdiModeStill` |
| `8015007c` | `SensorGetTimeStamp` | 208 | Dati: `bResetTimeStamp`, `ulLastNfsTimeStamp`, `ulOldTimeStampCount.0` +2 | — | `SensorReadEx`, `SensorGetTime` |
| `8015014c` | `SensorGetTime` | 228 | Dati: `ulLastNfsTimeStamp`, `gulChipFreq` | `_tx_thread_interrupt_control`, `_tx_counter_get`, `SensorGetTimeStamp` | — |
| `80150230` | `SensorResetTimeStamp` | 16 | Dati: `bResetTimeStamp` | — | — |
| `80150240` | `FrameAfWindowIsrSetEnabled` | 12 | Imposta `bAfWindowIsrIsActive` | — | `StatisticsCloseCapture` |
| `8015024c` | `FrameSetCurrentBlcCfg` | 100 | Dati: `sBlcCfg` | `_tx_thread_interrupt_control` | `SensorWriteBlcCfg`, `SensorExecBleCfg` |
| `801502b0` | `IsrVsyncInt` | 12 | Breve; unica chiamata a `SensorSetEvent` | `SensorSetEvent` | via puntatore: `SensorSetMode` |
| `801502bc` | `IpuUnitOffDelay` | 40 |  | `SensorWaitForEvent`, `CguUnitSetEnabled` | via puntatore: `SensorSetMode` |
| `801502e4` | `SensorSetMode` | 1164 | Testi: `Sensor`, `DelayOff`, `[Shutter Lag] - End` +1. Dati: `txSensorMutex`, `sSensorStatus`, `sSensorMode` +3 | `_tx_mutex_get`, `SensorGetCaps`, `SensorSetBlackLevelMode`, `SensorWriteBlcCfg`, `SensorClearEvent` +14 | `Go`, `StillCalibrationMain`, `StillPreviewMain`, `Filter`, `StillRawVideo` +4 |
| `80150770` | `SensorCalcWindowPadding` | 792 | Testi: `%s`, `Illegal sensor win-size!!!`, `Must be multiple of %d - Changed to %d` | `Printf_B` | `SensorSetActiveWindow`, `SensorQueryWindowPadding` |
| `80150a88` | `SensorSetActiveWindow` | 1420 | Testi: `%s`, `The new Sensor Width is larger than the maximum …`. Dati: `sSensorMode`, `sSensorStatus` | `_tx_thread_interrupt_control`, `SensorGetCaps`, `SensorCalcWindowPadding`, `Printf_B` | `SensorSetActiveWindowEx`, `StillOnInitSensor`, `StillMpeg4AddStabMargins`, `StillMpeg4RemoveStabMargins`, `StillCaptureRawFromRawIn` +1 |
| `80151014` | `SensorSetActiveWindowEx` | 200 | Dati: `sSensorMode`, `sSensorStatus` | `_tx_thread_interrupt_control`, `SensorSetActiveWindow` | `StillPreviewSetSensorWindow`, `StillStreamSetSensorWindow` |
| `801510dc` | `SensorQueryWindowPadding` | 244 | Dati: `sSensorMode`, `sSensorStatus` | `SensorCalcWindowPadding` | `StillCaptureSetSensorWindow` |
| `801511d0` | `SensorSetRawExtensions` | 256 | Dati: `sSensorMode`, `sSensorStatus` | `_tx_thread_interrupt_control` | — |
| `801512d0` | `SensorSetDramWindow` | 92 | Dati: `sSensorMode`, `sSensorStatus` | — | `Go`, `StillPreviewMain`, `StillOnInitSensor`, `Filter`, `StillCaptureRawFromRawIn` +2 |
| `8015132c` | `SensorSetFafWindow` | 32 | Dati: `sFafSettings` | — | `StillPreviewSetSensorWindow` |
| `8015134c` | `SensorSetSyncs` | 172 | Dati: `sSensorMode`, `sSensorStatus` | `_tx_thread_interrupt_control` | `StillCaptureImageTuneIpp` |
| `801513f8` | `SensorSetValidWindow` | 252 | Dati: `sSensorMode`, `sSensorStatus` | `_tx_thread_interrupt_control` | `StillCaptureImageTuneIpp` |
| `801514f4` | `SensorSetScan` | 304 | Dati: `sSensorMode`, `sSensorStatus` | `_tx_thread_interrupt_control` | `AppSetParamArray` |
| `80151624` | `SensorSetDiffGrayWin` | 216 | Dati: `sSensorMode` | `_tx_thread_interrupt_control` | `AppSetParamArray` |
| `801516fc` | `SensorSetConseqPixels` | 212 | Dati: `sSensorMode`, `sSensorStatus` | `_tx_thread_interrupt_control` | `AppSetParamArray` |
| `801517d0` | `SensorSetMixingMode` | 260 | Dati: `sSensorMode`, `sSensorStatus` | `_tx_thread_interrupt_control` | `StillCalibrationMain`, `StillCaptureRawFromRawIn`, `StillCaptureFrame` |
| `801518d4` | `SensorSetFlip` | 100 | Dati: `sSensorMode`, `sSensorStatus` | — | `StillOnFlipLr`, `StillCaptureFrame` |
| `80151938` | `SensorGetActiveWindow` | 72 | Dati: `sSensorStatus` | — | `StatGeometryConvertCoordinatesVirtualTo…`, `StatisticsActivate`, `StillOnGetSensorWindow` |
| `80151980` | `SensorGetActiveWindowWithoutPadding` | 220 | Dati: `sSensorMode`, `sSensorStatus` | — | — |
| `80151a5c` | `SensorSetBleTopWindow` | 144 | Dati: `sSensorMode`, `sSensorStatus` | — | `StillOnSetBle` |
| `80151aec` | `SensorSetBleSideWindow` | 168 | Dati: `sSensorMode`, `sSensorStatus` | `SensorGetCaps` | `StillOnSetBle` |
| `80151b94` | `SensorSetAfsWindow` | 148 | Dati: `sSensorMode`, `sSensorStatus` | `_tx_thread_interrupt_control` | `AfWinSetDimensions`, `AfWinOpen` |
| `80151c28` | `SensorSetAfmWindow` | 164 | Dati: `sSensorMode`, `sSensorStatus` | `_tx_thread_interrupt_control` | `AfStatPreviewOpen`, `AfStatSetRequestedDimensions` |
| `80151ccc` | `SensorGetAfsWindow` | 76 | Dati: `sSensorMode` | — | — |
| `80151d18` | `SensorGetAfmWindow` | 116 | Dati: `sSensorMode` | — | — |
| `80151d8c` | `SensorSetColorGain` | 44 | Dati: `uwLastProgrammedRgbScalers` | — | `StillPreviewSetColorGain`, `StillOnSetWbScalers`, `Statistics`, `StatisticsAwb` |
| `80151db8` | `SensorUpdateIppGamma` | 208 | Dati: `ulIppGammaId` | `CguUnitSetEnabled`, `PathStatisticIsAborted`, `_tx_thread_sleep`, `PathStatisticsWriteIpsGcLut` | `SensorIppUpdateSubmit`, `SensorSetGamma`, `SensorSetGammaWithId` |
| `80151e88` | `SensorSetGamma` | 84 | Dati: `sSensorStatus` | `SensorUpdateIppGamma`, `SensorIppUpdateRequest` | — |
| `80151edc` | `SensorSetGammaWithId` | 80 | Dati: `sSensorStatus` | `SensorUpdateIppGamma`, `SensorIppUpdateRequest` | `AppImageProcessingSetIppGammaContext`, `StillOnSetImageProcessing` |
| `80151f2c` | `SensorSetMbnManual` | 128 |  | — | — |
| `80151fac` | `SensorSetMbnAuto` | 20 |  | — | — |
| `80151fc0` | `SensorSetBlackLevelMode` | 652 |  | — | `SensorExecBleCfg`, `SensorSetMode`, `SensorInit` |
| `8015224c` | `SensorSetBlackLevelNoise` | 40 |  | — | — |
| `80152274` | `SensorSetBlackLevelThresholds` | 32 |  | — | — |
| `80152294` | `SensorSetLsMode` | 116 | Dati: `byLscMode`, `sSensorStatus` | `SensorLsConf`, `SensorIppUpdateRequest` | `StillImgProcessUpdate`, `StillCaptureFrame` |
| `80152308` | `SensorGetLsMode` | 12 | Restituisce `byLscMode` | — | — |
| `80152314` | `SensorLoadLsc` | 88 | Dati: `sSensorStatus` | `SensorSetLscParameters`, `SensorIppUpdateRequest` | `StillOnLoadLscLut`, `StillOnSetImageProcessing` |
| `8015236c` | `SensorGetBitsPerPixel` | 148 |  | `SensorGetCaps` | `SdiInit`, `SdiInit` |
| `80152400` | `SensorSetAmplification` | 24 |  | — | `AppSetParamLong`, `AppImageProcessingSetDigitalAmplificati…`, `StillOnSetImageProcessing`, `StillOnSetImageProcessingEnable` |
| `80152418` | `SensorSetLscFieldParameters` | 260 | Dati: `sSensorStatus`, `bOpenCustom`, `sLscOnEoi` | `LscSetFieldParameters`, `SensorLscStillFirstFrameGet`, `_tx_thread_interrupt_control`, `SensorLscStillFirstFrameSet` | `SdiModeStill`, `SdiModeVideo`, `SdiConfigVideo`, `SdiModeStill` |
| `8015251c` | `SensorLscIsEnabled` | 16 | Dati: `byLscMode` | — | — |

## Os/Sensor/Init.c

2 funzioni, da `8015252c` a `801529a8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8015252c` | `SensorInit` | 1148 | Testi: `Sensor Mutex`. Dati: `sSensorMode`, `txSensorMutex`, `sLscOnEoi` +24 | `_tx_mutex_create`, `SensorIppUpdateInit`, `SensorSetData`, `PoolCallocEx`, `PoolAllocEx` +9 | `AppSensorInit` |
| `801529a8` | `SensorRelease` | 172 | Dati: `sSensorMode`, `txSensorMutex` | `SensorFreeTables`, `StatisticsUninit`, `SensorQueueRelease`, `PoolFreeEx`, `PathDestroy` +2 | `AppSensorRelease` |

## Tra Os/Sensor/Init.c e Os/Effect/PipHwRender.c

21 funzioni, da `80152a54` a `80155a30`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80152a54` | `GetNumberOfVD` | 12 | Restituisce `gCurrentVD` | — | `Af_Get_AeInfo`, `SdiModeVideo`, `AeS1P1`, `Interrupt_TvSvSetting`, `STW_AE_GetNumOfVD` |
| `80152a60` | `CcdGetExposureParam` | 496 | Dati: `ccdExpTimeTableClk`, `aeHighLvSmearCorrection`, `ccdExpSpecParam` | — | `Write_Exposure` |
| `80152c50` | `Write_Exposure` | 440 | Dati: `uiCurrntExp`, `CCDModeFlag`, `pbyExposureBuffer` +4 | `CcdGetExposureParam`, `SpWrite`, `SpSendImmediate` | `SdiConfigVideo`, `SdiModeStill`, `SdiModeVideo`, `AeHWSetPreviewEShutterExposure` |
| `80152e08` | `Write_CaptureExposure` | 212 | Dati: `pbyExposureBuffer`, `sSensorStatus`, `sSensorMode` +1 | `SpWrite`, `SpSendImmediate` | `SdiModeStill` |
| `80152edc` | `Write_Gain` | 196 | Dati: `pbyGainBuffer`, `uiCurrntGain` | `SpWrite` | `SdiModeStill`, `AeHWSetPreviewAGCGain` |
| `80152fa0` | `SdiSetPowerMode` | 8 | Restituisce sempre 1 | — | via puntatore: `SensorRegisterSony677_5140GG` |
| `80152fa8` | `SubCntl_1` | 48 |  | `I43_SetGPIOEx` | `SdiModeStill` |
| `80152fd8` | `SubCntl_2` | 48 |  | `I43_SetGPIOEx` | `SdiModeStill` |
| `80153008` | `SdiWriteExposureBurst` | 8 | Restituisce sempre 1 | — | via puntatore: `SensorRegisterSony677_5140GG` |
| `80153010` | `SdiWriteGainBurst` | 8 | Restituisce sempre 1 | — | via puntatore: `SensorRegisterSony677_5140GG` |
| `80153018` | `SdiSetWindow` | 644 | Testi: `@ %d %d %d %d`. Dati: `sSensorMode`, `sSensorStatus`, `uiFirstFieldOffset.4` +3 | `BuildZoomGeometry`, `Printf_B`, `DcuClientSet`, `DcuClientSubmit` | `SdiConfigVideo`, `SdiModeStill`, `SdiModeVideo` |
| `8015329c` | `SdiConfigVideo` | 1896 | Testi: `CCD_SCAN_HVGA_60fps`, `CCD_SCAN_VGA`, `CCD_SCAN_HD`. Dati: `sSensorMode`, `S_info`, `uiCurrntExp` +7 | `SensorSetLscFieldParameters`, `Write_Exposure`, `TimingMark`, `TG_Mode_Setting`, `BuildSensorGeometry` +8 | `SdiModeStill`, `sdiconfigvideo_update` |
| `80153a04` | `SetModeVideoRunFlag` | 12 | Imposta `gModeVideoRunState` | — | `SdiModeVideo` |
| `80153a10` | `IsrSetLsc` | 72 | Testi: `<LS> - Set LSC`. Dati: `sSensorMode` | `TimingMark`, `LscSetFieldParameters`, `DirectSensorCustomIsrStop` | — |
| `80153a58` | `SdiInit` | 620 | Dati: `uiExposureChangeInterruptId`, `sSensorMode`, `sFafSettings` | `I43_SetParam`, `SensorGetHShift`, `SensorGetBitsPerPixel` | via puntatore: `SensorRegisterSony677_5140GG` |
| `80153cc4` | `SdiModeStill` | 4960 | Testi: `[SdiModeStill] - start`, `<still_in> 1`, `<still_in> 2` +75. Dati: `sSensorMode`, `pbyStillFieldStartAddr`, `pbyRawBuffer` +12 | `TimingMark`, `AeGetParamInfo`, `SensorSetEvent`, `AeSetPreFlashOB`, `SensorGetFreeBuffer` +60 | via puntatore: `SdiInit` |
| `80155024` | `sdiconfigvideo_update` | 364 | Dati: `bPreMode`, `currmode.1`, `gModeStatus` +1 | `GetSensorMode`, `SdiConfigVideo`, `SetSensorModeSyncFlag` | `SdiModeVideo` |
| `80155190` | `SdiModeVideo` | 868 | Testi: `EXP`, `SENSOR_EVENT_VIDEO_MODE_OVER`, `Exp[%d], %d` +3. Dati: `sSensorStatus`, `bFirstEnt.0`, `uiPreExp` +4 | `SetModeVideoRunFlag`, `sdiconfigvideo_update`, `StatisticsStart`, `SensorWaitForEvent`, `SetNextFrameInvalid` +14 | via puntatore: `SdiInit` |
| `801554f4` | `GetModeVideoRunFlag` | 12 | Restituisce `gModeVideoRunState` | — | `WaitSensorModeSyncFlag` |
| `801559e0` | `PipSetScaleRatio` | 80 | Dati: `sPipModeVerticalRatio`, `sPipModeHorizontalRatio` | — | `BrowseIndexDisplayScreen`, `BrowseMenuShowBuffer`, `BrowseImageRedraw`, `StillPreviewLDCMain`, `StillPreviewActive` +3 |
| `80155a30` | `PipHwLayerSetEffect` | 680 | Dati: `gsPipLocalCntx`, `gtxPipLayerRenderEvents` | `PipGetLayerById`, `_tx_event_flags_set` | `PipLayerSetEffect` |
