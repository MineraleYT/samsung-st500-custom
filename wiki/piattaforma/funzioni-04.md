# Servizi della piattaforma Zoran: funzioni, parte 4 di 4

[Inizio](../README.md) · [Servizi della piattaforma Zoran](README.md) · [precedente](funzioni-03.md)

## Zcam/Servers/Still/StillServer.c

99 funzioni, da `8019d264` a `801a1e20`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8019d264` | `StillImageProcessingInit` | 1724 | Dati: `pvImageProcessing`, `pvIpuHqImageProcessing`, `pvIpsImageProcessing` +13 | `memset`, `ApsStatisticsStructureLock`, `ApsStatisticsStructureUnlock`, `PathImageProcessingCreate`, `_tx_mutex_get` +2 | `StillOnInit` |
| `8019d920` | `StillOnInit` | 396 | Testi: `StillImage`, `GetImage`. Dati: `txStillImgMutex`, `uiStillState`, `uiIpsImageProcessingEnable` +21 | `_tx_mutex_create`, `_tx_event_flags_create`, `AeInit`, `AwbInit`, `AfInit` +2 | `StillServer` |
| `8019daac` | `StillOnIsActive` | 16 | Dati: `uiStillState` | — | `StillServer` |
| `8019dabc` | `StillOnInitSensor` | 180 | Dati: `bStillServerInitDone` | `OsThreadSleepMS`, `SensorGetCaps`, `SensorSetDramWindow`, `SensorSetActiveWindow`, `StillPreviewInit` +4 | `AppSensorInit` |
| `8019db70` | `StillOnReleaseSensor` | 28 |  | `StillPreviewRelease`, `StillCaptureRelease` | `AppSensorRelease` |
| `8019db8c` | `StillOnTaskExit` | 80 | Dati: `uiStillStoreState`, `uiStillFileCreatorState`, `uiStillFileCompressorState` +3 | — | `StillOnActive`, `StillOnStoreExit`, `StillOnFileCreateExit`, `StillOnFileCompressExit`, `StillOnAaaExit` |
| `8019dbdc` | `StillOnActive` | 588 | Testi: `StillOnActive %d`. Dati: `uiStillStoreState`, `uiStillFileCreatorState`, `uiStillFileCompressorState` +5 | `Printf_B`, `StillStoreStart`, `StillFileCreatorStart`, `StillFileCompressorStart`, `StillAaaStart` +10 | `StillStartMode`, `StillServer` |
| `8019de28` | `StillSaveDataBlockOpen` | 372 | Testi: `Opening data file`, `Saving data header`, `Using same file number`. Dati: `uiAppDcfNumberingMode` | `Printf_B`, `AppDcfCreateFile`, `AppDcfGetCurrentHandle`, `DcfMakePath`, `PoolAllocEx` +6 | `StillSaveDataBlock` |
| `8019df9c` | `StillSaveDataBlockWrite` | 212 |  | `_fx_file_write` | `StillSaveDataBlock` |
| `8019e070` | `StillSaveDataBlockClose` | 136 | Testi: `End of data saving` | `_fx_file_close`, `PoolFreeEx`, `AppMediaGetCurrentHandle`, `_fx_media_flush`, `Printf_B` | `StillSaveDataBlock` |
| `8019e0f8` | `StillSaveDataBlock` | 112 |  | `StillSaveDataBlockOpen`, `StillSaveDataBlockWrite`, `StillSaveDataBlockClose` | `StillCalibrationMain`, `StillPreviewLDCMain`, `StillPreviewMain`, `CaptureOnImageCompress`, `StillCaptureFrame` |
| `8019e168` | `StillStartMode` | 384 | Dati: `uiStillNextMode`, `bStillPreviewAbort`, `uiStillMode` +2 | `AppImageProcessingLoadLscForAnrTableToS…`, `StillMpeg4Start`, `StillPreviewStart`, `StillCaptureStart`, `StillVideoStart` +4 | `StillOnModeStart`, `StillOnModeEnd` |
| `8019e2e8` | `StillOnModeStart` | 636 | Dati: `uiStillNextMode`, `ulStillNextData`, `bStillDisplayBufferKeep` +3 | `AppImageProcessingSetIppGammaContext`, `AppImageProcessingSetLscForAnrContext`, `AppImageProcessingSetDigitalAmplificati…`, `StillDraftFrameEnable`, `StillMpeg4Abort` +8 | `StillServer` |
| `8019e564` | `StillOnModeEnd` | 880 | Testi: `StillAbort`. Dati: `uiStillState`, `uiStillMode`, `uiStillNextMode` +3 | `StillMpeg4End`, `Printf_B`, `SensorStop`, `SensorSetPowerMode`, `ApsPipePost` +15 | `StillServer` |
| `8019e8d4` | `StillOnExit` | 36 | Breve; unica chiamata a `Printf_B`. Testi: `StillOnExit` | `Printf_B` | `StillServer` |
| `8019e8f8` | `StillOnLayerShow` | 68 | Dati: `bStillDisplayImage` | `LayerGetHandle`, `LayerShow` | `StillServer` |
| `8019e93c` | `StillOnLayerFreeze` | 40 | Dati: `byViewDisplayNum` | — | `StillServer` |
| `8019e964` | `StillOnSetCaptureSequence` | 116 | Testi: `StillOnSetCaptureSequence` | `Printf_B`, `CaptureSetCaps` | `StillServer` |
| `8019e9d8` | `StillOnGetCaptureSequence` | 8 | Breve; unica chiamata a `CaptureGetCaps` | `CaptureGetCaps` | `StillServer` |
| `8019e9e0` | `StillOnStoreEnd` | 128 | Testi: `Store Done`, `Failed to store file - 0x%x` | `Printf_B`, `AppSetStatusEvent`, `HostPostMessage` | `StillServer` |
| `8019ea60` | `StillOnStoreExit` | 88 | Testi: `StillOnStoreExit`. Dati: `uiStillStoreState` | `Printf_B`, `StillStoreStop`, `StillOnTaskExit` | `StillServer` |
| `8019eab8` | `StillOnFileCreateExit` | 88 | Testi: `StillOnFileCreateExit`. Dati: `uiStillFileCreatorState` | `Printf_B`, `StillFileCreatorStop`, `StillOnTaskExit` | `StillServer` |
| `8019eb10` | `StillOnFileCompressExit` | 88 | Testi: `StillOnFileCompressExit`. Dati: `uiStillFileCompressorState` | `Printf_B`, `StillFileCompressorStop`, `StillOnTaskExit` | `StillServer` |
| `8019eb68` | `StillOnAaaExit` | 84 | Testi: `StillOnAaaExit`. Dati: `uiStillAaaState` | `Printf_B`, `StillOnTaskExit` | `StillServer` |
| `8019ebbc` | `StillOnRawReady` | 44 | Breve; unica chiamata a `ApsPipePost` | `ApsPipePost` | `StillServer` |
| `8019ebe8` | `StillOnYuvReady` | 44 | Breve; unica chiamata a `ApsPipePost` | `ApsPipePost` | `StillServer` |
| `8019ec14` | `StillOnFileReady` | 48 | Breve; unica chiamata a `ApsPipePost` | `ApsPipePost` | `StillServer` |
| `8019ec44` | `StillOnSetCompressionRatio` | 64 | Testi: `StillOnSetCompressionRatio` | `Printf_B`, `AppConfigCapture` | `StillServer` |
| `8019ec84` | `StillOnGetExposure` | 48 |  | `SensorGetGain`, `SensorGetExposure` | `StillServer` |
| `8019ecb4` | `StillOnSetExposure` | 160 |  | `AeGetAgcMode`, `SensorSetGain`, `SensorSetExposure` | `StillAaaMain`, `StillServer` |
| `8019ed54` | `StillOnSetAeParams` | 44 | Breve; unica chiamata a `AeConfigAeParams` | `AeConfigAeParams` | `StillServer` |
| `8019ed80` | `StillOnSetAeMode` | 60 | Testi: `AeSetAeMode %d` | `AeSetAeMode`, `Printf_B` | `StillServer` |
| `8019edbc` | `StillOnSetAgcMode` | 60 | Testi: `AeSetAgcMode %d` | `AeSetAgcMode`, `Printf_B` | `StillServer` |
| `8019edf8` | `StillOnSetExposureLimits` | 192 | Testi: `AeSetPreviewExpLimit %d %d`, `AeSetCaptureExpLimit %d %d %d %d` | `AeSetPreviewExpLimit`, `Printf_B`, `AeSetCaptureExpLimit` | `StillServer` |
| `8019eeb8` | `StillOnGetEvStep` | 28 | Breve; unica chiamata a `AeGetEvStep` | `AeGetEvStep` | `StillServer` |
| `8019eed4` | `StillOnGetHistogram` | 28 | Breve; unica chiamata a `AeGetLumaHistogram` | `AeGetLumaHistogram` | `StillServer` |
| `8019eef0` | `StillOnGetWall` | 8 | Breve; unica chiamata a `AeGetWall` | `AeGetWall` | `StillServer` |
| `8019eef8` | `StillOnSetExposureDeviation` | 64 | Testi: `AeSetExpDeviation %d` | `AeSetExpDeviation`, `Printf_B` | `StillServer` |
| `8019ef38` | `StillOnSetCtcPoints` | 32 | Breve; unica chiamata a `AwbSetCtcPoints` | `AwbSetCtcPoints` | `StillServer` |
| `8019ef58` | `StillOnSetCtLut` | 44 | Testi: `AwbLoadCtcTable` | `AwbLoadCtcTable`, `Printf_B` | `StillServer` |
| `8019ef84` | `StillOnSetWbMode` | 212 | Testi: `AwbSetMode %d` | `StillCaptureAwbEnable`, `StillCaptureCalibrateWb`, `AwbSetMode`, `Printf_B`, `StillPreviewSetColorGain` +1 | `HandleAwbStatisticsFrame`, `StillOnSetWbScalers`, `StillServer` |
| `8019f058` | `StillOnSetWbScalers` | 216 | Testi: `AwbSetForcedValues %d %d %d` | `SensorSetColorGain`, `StillCaptureSetColorGain`, `AwbSetForcedValues`, `AwbGetMode`, `Printf_B` +1 | `HandleAwbStatisticsFrame`, `StillOnSetImageProcessing`, `StillServer` |
| `8019f130` | `StillOnGetWbScalers` | 32 | Breve; unica chiamata a `AwbGetValues` | `AwbGetValues` | `StillServer` |
| `8019f150` | `StillOnSetSensorWindow` | 204 |  | `PoolFreeEx`, `StillPreviewSetSensorWindow`, `StillCaptureSetSensorWindow` | `StillServer` |
| `8019f21c` | `StillOnSetImageProcessingInputWindow` | 156 | Testi: `Setting Image Processing for this mode is not su…` | `OsSysHaltEx`, `PoolFreeEx`, `StillCaptureSetImageProcessingWindow` | `StillServer` |
| `8019f2b8` | `StillOnGetSensorWindow` | 88 |  | `SensorGetActiveWindow`, `SensorGetCaps` | `StillServer` |
| `8019f310` | `StillOnSetImageSize` | 260 |  | `StillMpeg4SetParam`, `StillDraftSetImageSize`, `StillCaptureSetImageSize`, `StillPreviewSetImageSize`, `MovieSetCaps` +1 | `StillServer` |
| `8019f414` | `StillOnSetImageFormat` | 32 | Breve; unica chiamata a `StillCaptureSetImageFormat` | `StillCaptureSetImageFormat` | `StillServer` |
| `8019f434` | `StillOnSetStillCompressionFormat` | 52 |  | `StillCaptureSetCompressionFormat`, `MovieSetCaps` | `StillServer` |
| `8019f468` | `StillOnSetCaptureSensorMode` | 32 | Breve; unica chiamata a `StillCaptureSetSensorMode` | `StillCaptureSetSensorMode` | `StillServer` |
| `8019f488` | `StillOnSetCaptureDelay` | 36 | Breve; unica chiamata a `CaptureSetCaps` | `CaptureSetCaps` | `StillServer` |
| `8019f4ac` | `StillOnSetCaptureHoldTime` | 72 |  | `CaptureSetCaps` | `StillServer` |
| `8019f4f4` | `StillOnSetShowQuickPreview` | 76 |  | `CaptureGetCaps`, `CaptureSetCaps` | `StillServer` |
| `8019f540` | `StillOnForceCreateQuickPreviewBuffer` | 76 |  | `CaptureGetCaps`, `CaptureSetCaps` | `StillServer` |
| `8019f58c` | `StillOnSetKeepYuvBuffer` | 76 |  | `CaptureGetCaps`, `CaptureSetCaps` | `StillServer` |
| `8019f5d8` | `StillOnSetCustomYuvBuffer` | 76 |  | `CaptureGetCaps`, `CaptureSetCaps` | `StillServer` |
| `8019f624` | `StillOnSetBufferAllocation` | 80 |  | `CaptureGetCaps`, `CaptureSetCaps` | `StillServer` |
| `8019f674` | `StillOnSetMemoryVideoMode` | 76 |  | `MovieGetCaps`, `MovieSetCaps` | `StillServer` |
| `8019f6c0` | `StillOnConfirmStore` | 44 | Breve; unica chiamata a `StillCaptureSetEvent` | `StillCaptureSetEvent` | `StillServer` |
| `8019f6ec` | `StillOnSetVideoRate` | 88 |  | `MovieSetCaps`, `StillMpeg4SetParam` | `StillServer` |
| `8019f744` | `StillOnSetRecordingTime` | 76 | Testi: `StillOnSetRecordingTime %d` | `Printf_B`, `MovieSetCaps`, `StillMpeg4SetParam` | `StillServer` |
| `8019f790` | `StillOnSetRecordingFrames` | 64 | Testi: `StillOnSetRecordingFrames %d` | `Printf_B`, `MovieSetCaps` | `StillServer` |
| `8019f7d0` | `StillOnSetTruncateTime` | 64 | Testi: `StillOnSetTruncateTime %d` | `Printf_B`, `StillMpeg4SetParam` | `StillServer` |
| `8019f810` | `StillOnSetDateStampEnable` | 36 | Breve; unica chiamata a `StillMpeg4SetParam` | `StillMpeg4SetParam` | `StillServer` |
| `8019f834` | `StillOnCaptureDisplayReady` | 8 | Restituisce sempre 0 | — | `StillServer` |
| `8019f83c` | `StillOnSetDateStamping` | 208 | Testi: `Date stamping applies on main image only!`, `Main image date stamping is not enabled!` | `CaptureGetCaps`, `Printf_B` | `StillServer` |
| `8019f90c` | `StillOnLdcBasicTransparency1Config` | 56 |  | `CaptureGetCaps` | `StillServer` |
| `8019f944` | `StillOnLdcBasicTransparency2Config` | 56 |  | `CaptureGetCaps` | `StillServer` |
| `8019f97c` | `StillOnSetLDCStrength` | 444 |  | — | `StillOnSetImageProcessing` |
| `8019fb38` | `StillOnGetCaptureFileSize` | 76 | Dati: `uiStillImageCrIndex` | `CaptureGetCaps`, `StillCaptureGetFileSize` | `StillServer` |
| `8019fb84` | `StillOnSetCsprFilter` | 200 | Dati: `txStillImgMutex`, `uiStillImgProcessUpdate`, `psStillCsprFilter` +1 | `_tx_mutex_get`, `PoolFreeEx`, `_tx_mutex_put`, `StillMpeg4ImgProcessUpdate` | `StillServer` |
| `8019fc4c` | `StillOnLoadLscLut` | 64 |  | `SensorLoadLsc`, `PoolFreeEx` | `StillServer` |
| `8019fc8c` | `StillOnSetMbnAuto` | 88 | Testi: `StillOnSetMbnAuto %d` | `Printf_B`, `SensorSetBlcMode` | `StillServer` |
| `8019fce4` | `StillOnSetMbnManual` | 92 | Testi: `StillOnSetMbnManual %d` | `Printf_B`, `SensorSetBlcNoise` | `StillServer` |
| `8019fd40` | `StillOnSetStrobePins` | 40 | Breve; unica chiamata a `SensorSetStrobePins` | `SensorSetStrobePins` | `StillServer` |
| `8019fd68` | `StillOnCfgStrobe` | 32 | Breve; unica chiamata a `SensorStrobeConfig` | `SensorStrobeConfig` | `StillServer` |
| `8019fd88` | `StillOnCfgRer` | 88 |  | `SensorRerConfig`, `PoolFreeEx` | `StillServer` |
| `8019fde0` | `StillOnSetRerMode` | 40 | Breve; unica chiamata a `SensorStrobeEnable` | `SensorStrobeEnable` | `StillServer` |
| `8019fe08` | `StillOnDisplayWindow` | 332 | Dati: `uwDisplayWindowFlags`, `uiDisplaySizeY`, `bDisplaySizeChanged` +3 | `PoolFreeEx`, `StillMpeg4SetDisplayWindow`, `CaptureSetCaps`, `StillVideoSetDisplayWindow` | `StillServer` |
| `8019ff54` | `StillOnFlipLr` | 268 | Testi: `StillOnFlipLr %d`. Dati: `txStillImgMutex`, `uiStillImgProcessUpdate`, `uiStillFlip` +1 | `Printf_B`, `_tx_mutex_get`, `SensorSetFlip`, `_tx_mutex_put`, `StillMpeg4ImgProcessUpdate` | `StillServer` |
| `801a0060` | `StillOnFlipUd` | 312 | Testi: `StillOnFlipUd %d`. Dati: `txStillImgMutex`, `uiStillImgProcessUpdate`, `uiStillImageProcessingEnable` +1 | `Printf_B`, `_tx_mutex_get`, `_tx_mutex_put`, `StillMpeg4ImgProcessUpdate` | `StillServer` |
| `801a0198` | `StillOnSetStrobeMode` | 100 |  | `AeSetStrobeMode`, `SensorStrobeEnable` | `StillServer` |
| `801a01fc` | `StillOnSetBle` | 556 | Dati: `uiStillMode` | `PoolFreeEx`, `SensorLockBle`, `SensorSetBleTopWindow`, `SensorSetBleSideWindow`, `SensorSetBleConfig` +8 | `StillOnSetImageProcessing`, `StillServer` |
| `801a0428` | `StillOnSetQvga` | 136 | Dati: `byBigThumbCreate`, `uwBigThumbHSize`, `uwBigThumbVSize` | — | `StillServer` |
| `801a04b0` | `StillOnConfigDramCapture` | 8 | Breve; unica chiamata a `StillCaptureAllocEmulationBuffer` | `StillCaptureAllocEmulationBuffer` | `StillServer` |
| `801a04b8` | `StillOnSetCcd` | 164 |  | `SpWrite`, `SpInit`, `SpSendImmediate` | `StillServer` |
| `801a055c` | `StillOnSetMpegParam` | 28 | Breve; unica chiamata a `StillMpeg4SetParam` | `StillMpeg4SetParam` | `StillServer` |
| `801a0578` | `StillOnSetMJPEGParam` | 28 | Breve; unica chiamata a `StillVideoSetParam` | `StillVideoSetParam` | `StillServer` |
| `801a0594` | `StillOnSetAudioSampleRate` | 36 | Breve; unica chiamata a `StillMpeg4SetParam` | `StillMpeg4SetParam` | `StillServer` |
| `801a05b8` | `StillOnSetAudioRecordChannels` | 36 | Breve; unica chiamata a `StillMpeg4SetParam` | `StillMpeg4SetParam` | `StillServer` |
| `801a05dc` | `StillOnSetSecondsBeforeCapture` | 12 | Imposta `uwSecsBeforeCapture` | — | `StillServer` |
| `801a05e8` | `StillOnSetSecondsAfterCapture` | 12 | Imposta `uwSecsAfterCapture` | — | `StillServer` |
| `801a05f4` | `SpawnAudioAnnotationThread` | 104 | Testi: `AAThread` | `AAIsActive`, `AAPreInit`, `OsThreadCreateEx` | `StillOnSetAudioAnnotationEnabled` |
| `801a065c` | `StillOnSetAudioAnnotationEnabled` | 28 |  | `SpawnAudioAnnotationThread`, `AATerminate` | `StillServer` |
| `801a0678` | `StillOnSetLSCFilter` | 392 | Dati: `ulLscLutRScalePercentage`, `ulLscLutGScalePercentage`, `ulLscLutBScalePercentage` +1 | `LscScaleLut`, `LscConvertLut` | `StillOnSetImageProcessing` |
| `801a0800` | `StillOnGetImageProcessing` | 548 | Testi: `Still mode not supported`. Dati: `pvAppImageProcessing`, `uiLdcFilterIndex`, `pvImageProcessing` +3 | `AppGetImageProcessingFilterType`, `AppGetImageProcessingFilterIndex`, `Printf_B` | `StillPreviewLDCCalc`, `StillServer`, `StillStreamSetSensorWindow`, `StillStreamMain`, `StillHandleQuickPreview` +6 |
| `801a0a24` | `ConvertApiFilter2StillFilter` | 124 | Chiama tramite puntatore | — | `StillOnSetImageProcessing` |
| `801a0aa0` | `StillOnSetImageProcessing` | 4992 | Testi: `IPP Gamma filter is not the right version`, `Out of Memory for LDC with Preview`, `Unable to create LDC filter` +1. Dati: `txStillImgMutex`, `uiStillImgProcessUpdate`, `pvAppImageProcessing` +18 | `AppGetImageProcessingFilterType`, `AppGetImageProcessingFilterIndex`, `PoolFreeEx`, `_tx_mutex_get`, `ConvertApiFilter2StillFilter` +29 | `AppSetImageProcessing`, `StillServer` |
| `801a1e20` | `StillOnSetImageProcessingEnable` | 1976 | Dati: `uiStillMode`, `pvIppImageProcessing`, `AppReadI2cBurst` +9 | `AppGetImageProcessingFilterType`, `AppGetImageProcessingFilterIndex`, `PoolFreeEx`, `SensorSetAmplification`, `StatisticsImageProcessingEnable` +8 | `AppSetImageProcessingEnable` |

## Tra Zcam/Servers/Still/StillServer.c e Zcam/Algorithms/Awb/Awb.c

20 funzioni, da `801a25d8` a `801a3afc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801a25d8` | `StillOnSetScreennail` | 40 | Dati: `byScreennailCreate` | — | `StillServer` |
| `801a2600` | `StillOnSetScreennailSize` | 20 | Dati: `uwStillScreennailHSize`, `uwStillScreennailVSize` | — | — |
| `801a2614` | `StillSetVideoInterleavingRule` | 156 |  | `MovieGetCaps` | `StillServer` |
| `801a26b0` | `StillSetProcessingEmulatation` | 340 | Chiama tramite puntatore | `READ_HW_VER_C10` | `AppSetParamLong` |
| `801a2804` | `StillGetProcessingEmulatation` | 184 |  | `READ_HW_VER_C10` | `AppGetParamLong` |
| `801a28bc` | `StillCustomSensorEnable` | 168 | Dati: `uiStillEmulationInputWidth`, `uiStillEmulationInputHeight`, `uiStillEmulationImageStartX` +3 | `SensorCloseCustom`, `SensorOpenCustom` | `AppSetParamLong`, `StillCaptureImageTuneIpp` |
| `801a2964` | `StillOnSetDisplayBufferKeep` | 52 | Dati: `bStillDisplayBufferKeep`, `bStillDisplayInCaptureIgnore` | — | `StillServer` |
| `801a2998` | `StillOnCfgSubCntl` | 40 | Breve; unica chiamata a `SensorPinCntlConfig` | `SensorPinCntlConfig` | `StillServer` |
| `801a29c0` | `StillOnCfgExpCntl` | 40 | Breve; unica chiamata a `SensorPinCntlConfig` | `SensorPinCntlConfig` | `StillServer` |
| `801a29e8` | `StillOnSetPreviewParam` | 28 | Breve; unica chiamata a `StillPreviewSetParam` | `StillPreviewSetParam` | `StillServer` |
| `801a2a04` | `StillOnDisableSensorVsync` | 28 | Breve; unica chiamata a `SensorDisableVsyncOnDemand` | `SensorDisableVsyncOnDemand` | `StillServer` |
| `801a2a20` | `StillOnSetMPJpegKeepFormat` | 16 | Dati: `byMPJpegKeepFormat` | — | `StillServer` |
| `801a2a30` | `StillServer` | 3292 | Testi: `Unknown message %d %d` | `ApsPipeReceive`, `StillOnGetCaptureSequence`, `ApsPipePost`, `StillOnSetRecordingFrames`, `StillOnConfirmStore` +93 | via puntatore: `StillServerInit` |
| `801a370c` | `StillServerInit` | 112 | Testi: `StillServer` | `ApsPipeOpen`, `ApsPipePost`, `OsThreadCreateStatic` | `AppPreInit` |
| `801a377c` | `AwbPreviewOpen` | 80 | Dati: `sAwb`, `hAwbStat` | `StatisticsOpen` | `StillAwbMain`, `StatisticsAwb` |
| `801a37cc` | `AwbIsEnabled` | 68 | Dati: `sAwb` | — | `AwbProcessFrame`, `HandleAwbStatisticsFrame`, `AwbPreviewProcess`, `Statistics`, `StatisticsAwb` |
| `801a3810` | `AwbPreviewProcess` | 444 | Testi: `w - %d (%d)`. Dati: `bStatDebug`, `uiAwbLinesTotal`, `uiAwbLinesReady` +2 | `AwbProcessFrame`, `SensorGetCurrentFrame`, `AwbOpenProcessFrame`, `StatisticsRelease`, `AwbIsEnabled` +3 | `HandleAwbStatisticsFrame`, `Statistics`, `StatisticsAwb` |
| `801a39cc` | `AwbPreviewClose` | 12 | Breve; unica chiamata a `StatisticsClose`. Dati: `hAwbStat` | `StatisticsClose` | `StillAwbMain`, `StatisticsAwb` |
| `801a39d8` | `AwbPreviewGetSampleLine` | 292 | Testi: `Out of sync`, `AWB aborted`. Dati: `uiAwbLinesReady`, `hAwbStat` | `StatisticsRead`, `StatisticsGetCaps`, `SensorClearEvent`, `Printf_B` | `AwbProcessFrame`, `AwbOpenProcessFrameCapture` |
| `801a3afc` | `AwbCaptureGetSampleLine` | 8 | Restituisce sempre 1 | — | `AwbProcessFrame` |

## Zcam/Algorithms/Awb/Awb.c

1 funzioni, da `801a3b04` a `801a3b04`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801a3b04` | `AwbLoadCtcTable` | 576 | Testi: `A:\CTLUT`, `TLUT`, `.BIN` +1. Dati: `ulAwbMinGr`, `ulAwbMaxGr`, `ulAwbLutSizeGb` +4 | `HceGetResourceTable`, `PoolFreeEx`, `itoa`, `strcat`, `AppResourceRead` +2 | `StillOnSetCtLut`, `AwbInit` |

## Tra Zcam/Algorithms/Awb/Awb.c e Zcam/Host/Host.c

17 funzioni, da `801a3d44` a `801a48b4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801a3d44` | `AwbInit` | 872 | Testi: `A:\AWBSETTINGS.BIN`, `A:\DLUT.BIN`, `A:\YLUT.BIN` +1. Dati: `sAwb`, `uwAwbYLut`, `uwAwbDLut` +3 | `HceGetResourceTable`, `AwbLoadCtcTable`, `StatisticsRegisterProcessFuncCapture`, `AppResourceRead`, `AwbSetCtcPoints` | `StillOnInit` |
| `801a40ac` | `AwbGetValues` | 44 | Dati: `ulAwbScaleRgb` | — | `DirectGetWBValues`, `StillOnGetWbScalers` |
| `801a40d8` | `AwbSetDLut` | 156 | Testi: `DLUT`, `DL%02d:%03x,`. Dati: `uwAwbDLut` | `Printf_B` | `AppSetAwbWeightLuts` |
| `801a4174` | `AwbSetYLut` | 156 | Testi: `YLUT`, `YL%02d:%03x,`. Dati: `uwAwbYLut` | `Printf_B` | `AppSetAwbWeightLuts` |
| `801a4210` | `AwbGetMode` | 12 | Restituisce `sAwb+0x22` | — | `StillOnSetWbScalers` |
| `801a421c` | `AwbSetMode` | 552 | Dati: `uwAwbForcedScalers`, `uwAwbPresetScalers`, `sAwb` +2 | — | `StillOnSetWbMode` |
| `801a4444` | `AwbSetForcedValues` | 28 | Dati: `uwAwbForcedScalers` | — | `StillOnSetWbScalers` |
| `801a4460` | `AwbCaptureProcessFrame` | 112 | Dati: `uiAwbLinesTotal`, `uiAwbLinesReady` | `AwbOpenProcessFrameCapture` | via puntatore: `AwbInit` |
| `801a44d0` | `Awb1PreviewOpen` | 68 | Dati: `hAwb1Stat` | `StatisticsOpen` | `StillAwb1Main`, `StatisticsAwb1` |
| `801a4514` | `Awb1PreviewProcess` | 260 | Testi: `v - %d (%d)`. Dati: `bStatDebug`, `uiAwb1LinesTotal`, `uiAwb1LinesReady` +1 | `SensorGetCurrentFrame`, `Awb1OpenProcessFrame`, `StatisticsRelease`, `Printf_B` | `StillAwb1Main`, `StatisticsAwb1` |
| `801a4618` | `Awb1PreviewClose` | 12 | Breve; unica chiamata a `StatisticsClose`. Dati: `hAwb1Stat` | `StatisticsClose` | `StillAwb1Main`, `StatisticsAwb1` |
| `801a4624` | `Awb1PreviewGetSampleLine` | 292 | Testi: `AWB1 aborted`. Dati: `uiAwb1LinesReady`, `hAwb1Stat`, `uiAwb1LinesTotal` | `StatisticsRead`, `StatisticsGetCaps`, `SensorClearEvent`, `Printf_B` | `Awb1OpenProcessFrame`, `Awb1OpenProcessFrameCapture` |
| `801a4748` | `Awb1CaptureProcessFrame` | 140 | Dati: `uiAwb1LinesTotal`, `uiAwb1LinesReady` | `SensorGetCurrentFrame`, `Awb1OpenProcessFrameCapture` | via puntatore: `AwbInit` |
| `801a47d4` | `HostGetMsgBlocked` | 52 | Dati: `aulHostMsgBlockLut` | — | `HostPostMessage` |
| `801a4808` | `HostSetMsgBlocked` | 84 | Dati: `aulHostMsgBlockLut` | — | `AppSetParamLong`, `HostInitMsgBlockList` |
| `801a485c` | `HostInitMsgBlockList` | 88 | Dati: `aulHostMessageBlockList` | `HostSetMsgBlocked` | `HostInit` |
| `801a48b4` | `HostDumpQueue` | 280 | Testi: `Host queue is empty`, `Host queue contents:`, `[%d]=0x%04X 0x%04X`. Dati: `txHostQueue`, `_libc_data` | `_tx_thread_interrupt_control`, `fwrite`, `fprintf`, `HceGetHostQueueSize` | `HostPostMessage` |

## Zcam/Host/Host.c

3 funzioni, da `801a49cc` a `801a4ad8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801a49cc` | `HostPostMessage` | 224 | Testi: `HM: 0x%04X 0x%04X`, `Host queue overflowed`. Dati: `bHostInitialized`, `bIgnoreHceMsgs`, `txHostQueue` +1 | `HostGetMsgBlocked`, `_tx_queue_send`, `HceIsHostMessageDebugEnabled`, `fprintf`, `OsSysDump` +2 | `AppSetBootEventBySection`, `AppBootPrimary`, `AppInit`, `LowBatteryHandler`, `SendMessage` +138 |
| `801a4aac` | `HostStart` | 44 |  | `HostPostMessage`, `AppSetStatusMode` | `AppPreInit` |
| `801a4ad8` | `HostInit` | 376 | Testi: `HCE`, `Requested host process stack size is not allowed…`, `ested host process stack size is not allowed` +3. Dati: `txHostQueue`, `bHostInitialized`, `bIgnoreHceMsgs` | `HceGetHostQueueSize`, `PoolAllocEx`, `HostInitMsgBlockList`, `_tx_queue_create`, `HostPostMessage` +3 | `AppPreInit` |

## Tra Zcam/Host/Host.c e Zcam/Services/Dcf/ApsDcf.c

2 funzioni, da `801a4c50` a `801a4cf4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801a4c50` | `HostGetMessage` | 164 | Dati: `txHostQueue`, `pfQameleonPostMessage`, `bQameleonQueueExists` | `_tx_queue_receive` | `ProcessFor_UFI_COMMAND_Check`, `ConnectComputer`, `USBCommunication_PRINTER`, `HCE_PCConstructor`, `dcm_check_thread` +12 |
| `801a4cf4` | `ApsDcfWaitOperationComplete` | 88 | Testi: `ApsDcfWaitOperationComplete`. Dati: `evDcf` | `DcfDebugPrint`, `_tx_event_flags_get` | `ApsDcfWaitFolderScan`, `ApsDcfWaitForWindowCreation` |

## Zcam/Services/Dcf/ApsDcf.c

37 funzioni, da `801a4d4c` a `801a797c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801a4d4c` | `ApsDcfInit` | 232 | Testi: `DcfEventManagerQueue`, `DcfEvent`, `DcfEventManager`. Dati: `uiMaxNumberFilesInFolder`, `uiMaxNumberFolders`, `txDcfEventManagerQueue` +2 | `PoolCallocEx`, `_tx_queue_create`, `_tx_event_flags_create`, `OsThreadCreateStatic`, `DcfDisableDebugPrint` +1 | `AppDcfInit` |
| `801a4e34` | `ApsDcfDestroy` | 104 | Dati: `evDcf`, `hDcfCurrDir` | `AppDcfGetHandle`, `DcfDestroy`, `AppDcfSetHandle`, `_tx_event_flags_set` | `AppDcfDestroy`, `ApsDcfCreate` |
| `801a4e9c` | `ApsDcfCreate` | 188 | Dati: `bDcfRecognizeHidden`, `eDcfCurrentStatus` | `ApsDcfDestroy`, `AppMediaGetHandle`, `DcfCreate`, `AppDcfSetHandle` | `AppDcfCreate` |
| `801a4f58` | `AppDcfSendMessage` | 84 | Testi: `AppDcfSendMessage: OsQueueSend failed`. Dati: `txDcfEventManagerQueue` | `_tx_queue_send`, `Printf_B` | `ApsDcfSendMakeWindowMessage`, `ApsDcfAbort`, `ApsDcfStartScan`, `ApsDcfMakeWindow`, `ApsDcfMount` |
| `801a4fac` | `ApsDcfSendMakeWindowMessage` | 60 |  | `AppMediaGetCurrentIdFunc`, `AppDcfSendMessage` | via puntatore: `ApsDcfInit` |
| `801a4fe8` | `ApsDcfAbort` | 160 | Testi: `ApsDcfAbort`. Dati: `evDcf`, `hDcfCurrDir` | `DcfDebugPrint`, `DcfSetAbortActivation`, `_tx_event_flags_set`, `AppDcfSendMessage`, `_tx_event_flags_get` | `ApsDcfMount`, `AppMediaDcfDismount` |
| `801a5088` | `ApsDcfStartScan` | 604 | Testi: `ApsDcfStartScan: started`, `ApsDcfStartScan: return FALSE1`, `ApsDcfStartScan: return FALSE3` +3. Dati: `hDcfCurrDir`, `ulDcfTotalMountedFiles`, `evDcf` +3 | `AppDcfGetHandle`, `AppMediaGetHandle`, `DcfDebugPrint`, `DcfGetRootHandle`, `DcfGetNumberOfFiles` +10 | `DcfEventManager` |
| `801a52e4` | `ApsDcfMakeWindow` | 980 | Testi: `ApsDcfMakeWindow start`, `ApsDcfMakeWindow get file numbers for curr dir`, `ApsDcfMakeWindow After get file numbers for curr…` +3. Dati: `evDcf` | `DcfGetWindowSize`, `DcfDebugPrint`, `AppDcfGetHandle`, `DcfGetRootHandle`, `DcfGetCurrentDirHandle` +12 | `DcfEventManager` |
| `801a56b8` | `ApsDcfStop` | 8 | Restituisce sempre 1 | — | — |
| `801a56c0` | `DcfEventManager` | 496 | Testi: `DcfEventManager start`, `DcfEventManager COMMAND STOP`, `DcfEventManager MAKE WINDOW Param1=%d`. Dati: `txDcfEventManagerQueue`, `evDcf`, `eDcfCurrentStatus` | `DcfDebugPrint`, `_tx_queue_receive`, `ApsDcfStartScan`, `ApsDcfMakeWindow`, `_tx_event_flags_set` +4 | via puntatore: `ApsDcfInit` |
| `801a58b0` | `ApsDcfMount` | 532 | Testi: `ApsDCFMount`, `ROOT mounted`, `ApsDCFMount: uiMedia = %d`. Dati: `eDcfCurrentStatus` | `AppDcfGetHandle`, `DcfDebugPrint`, `DcfGetRootHandle`, `ApsDcfAbort`, `DcfDismount` +11 | `AppDcfMount`, `AppDcfSetLockStatusAllinDirNumber`, `AppDcfDeleteAllinDirNumber`, `FileOperation` |
| `801a5ac4` | `ApsDcfWaitFolderScan` | 80 |  | `OsThreadSleepMS`, `ApsDcfWaitOperationComplete`, `DcfIsDirectoryScanned` | `ApsDcfSeek` |
| `801a5b14` | `ApsDcfSetAbortFlag` | 20 | Dati: `bAbort` | — | `FileOperation`, `ApsDcfDeleteAll`, `ApsDcfSetLockStatusAll` |
| `801a5b28` | `ApsDcfRemoveDirectory` | 8 | Breve; unica chiamata a `DcfRemoveDirectory` | `DcfRemoveDirectory` | `AppDcfRemoveDirectory`, `AppFoDirErase`, `ApsRemoveDuplicated` |
| `801a5b30` | `ApsRemoveDuplicated` | 780 |  | `AppDcfGetHandle`, `DcfGetRootHandle`, `DcfGetInfo`, `DcfGetFirst`, `DcfGetNext` +4 | `AppDcfDeleteAllinDirNumber`, `FileOperation` |
| `801a5e3c` | `ApsDcfUpdateLastObject` | 412 | Testi: `ApsDcfUpdateLastObject called`, `ApsDcfUpdateLastObject: uiAppDcfNumberingMode ==…`, `*puwFileNumber = %d`. Dati: `uwAppMaxFileNum`, `uwAppMaxDirNum`, `uiAppDcfNumberingMode` +2 | `AppDcfGetHandle`, `DcfGetRootHandle`, `DcfDebugPrint`, `DcfGetLast`, `DcfGetInfo` | `AppDcfCreateFile`, `AppDcfUpdateLastObject`, `ApsDcfDeleteAll` |
| `801a5fd8` | `ApsDcfDeleteAll` | 696 | Testi: `ApsDcfDeleteAll: called`, `AppFoDeleteAll removing dir %s`, `AppFoDeleteAll success with removing dir %s` +2. Dati: `bFoDcfDeleteEmptyDirectory`, `bAbort` | `AppDcfGetCurrentHandle`, `AppMediaGetCurrentHandle`, `AppMediaGetCurrentIdFunc`, `DcfDebugPrint`, `ApsDcfSetAbortFlag` +11 | `FileOperation` |
| `801a6290` | `ApsDcfSetLockStatusAll` | 232 | Dati: `bAbort` | `AppDcfGetCurrentHandle`, `AppMediaGetCurrentIdFunc`, `AppMediaGetHandle`, `ApsDcfSetAbortFlag`, `DcfGetRootHandle` +3 | `AppFoSetLockStatusAll` |
| `801a6378` | `ApsDcfLock` | 28 | Breve; unica chiamata a `DcfLock` | `DcfLock` | `FileOperation` |
| `801a6394` | `ApsDcfGetDirByName` | 44 |  | `AppDcfGetCurrentHandle`, `DcfGetDirByName` | `ApsDcfRenameDir` |
| `801a63c0` | `ApsDcfGetPathByName` | 484 | Testi: `ApsDcfGetPathByName search dir name %s`, `ApsDcfGetPathByName curr dir name %s`, `ApsDcfGetPathByName found` +1 | `AppDcfGetCurrentHandle`, `DcfGetRootHandle`, `DcfGetFirst`, `DcfDebugPrint`, `DcfMakePath` +6 | `AppFoDirErase`, `AppFoFileErase`, `FileOperation`, `ClipWriterPreCapture` |
| `801a65a4` | `ApsDcfRenameDir` | 80 |  | `ApsDcfGetDirByName`, `AppDcfGetCurrentHandle`, `DcfRenameDir` | `FileOperation` |
| `801a65f4` | `ApsDcfSeek` | 1776 | Testi: `SCAN_COMPLETE received`, `ApsDcfSeek uiCurrIndex= %d iSeekTo=%d`, `ApsDcfSeek 3` +13. Dati: `AeS1P1` | `AppDcfGetHandle`, `DcfDebugPrint`, `DcfGetRootHandle`, `ApsDcfWaitFolderScan`, `DcfGetPrev` +7 | `IndexDrawObject`, `BrowseIndexShift`, `DirectDcfSetCurrentObject`, `DirectDcfSetNextObject`, `AppDcfGetHandleByPath` +11 |
| `801a6ce4` | `ApsDcfGetCurrPath` | 56 | Dati: `sAppDcfPath` | — | `IndexDrawObject`, `AppDcfGetHandleByPath`, `AppDcfGetObjectInfo`, `AppDcfGetNewFileDirNum`, `AppDcfGetCurrPath` +6 |
| `801a6d1c` | `ApsDcfGetExtension` | 480 | Testi: `PNG`, `MOV`, `WAV` +17. Dati: `guwMjpegFormat` | `strncpy` | `AppDcfCheckNewObject`, `AppDcfCreateFile`, `AppDcfGetExtension`, `ApsDcfGetFilePath` |
| `801a6efc` | `ApsDcfGetFilePath` | 348 |  | `AppDcfGetHandle`, `memset`, `ApsDcfGetCurrPath`, `ApsDcfSeek`, `ApsDcfGetExtension` +2 | `EditImageSave`, `DirectDCFInvalidateCurrentObjectAttribu…`, `AppDcfGetFilePath`, `BrowseAudioPlayMain`, `BrowseAudioRecordMain` +3 |
| `801a7058` | `ApsDcfGetPosition` | 356 |  | `AppDcfGetHandle`, `DcfGetRootHandle`, `DcfGetFirst`, `DcfGetInfo`, `DcfGetNext` | `AppDcfFindObjectByDcfNumber`, `AppDcfCreateFile`, `AppDcfGetPosition` |
| `801a71bc` | `ApsDcfGetCurrDir` | 204 | Testi: `ApsDcfGetCurrDir DcfNumberExistsTest called`, `ApsDcfGetCurrDir DcfNumberExistsTest return FALS…`, `puwDirNum Reached maximum DCF number.` +1 | `DcfDebugPrint`, `DcfNumberExistsTest` | `AppDcfCreateNewDir`, `AppDcfCheckNewObject`, `ApsDcfGetCurrFile` |
| `801a7288` | `ApsDcfGetCurrFile` | 504 | Testi: `DcfNumberExistsTest called`, `DcfNumberExistsTest return FALSE`, `DcfNumberExistsTest returns Dir=%d, File=%d` +5. Dati: `bAppSkipDisallowedDcfFiles`, `AeS1P1` | `DcfDebugPrint`, `DcfNumberExistsTest`, `ApsDcfGetCurrDir` | `AppDcfCheckNewObject`, `AppDcfCreateFile` |
| `801a7480` | `ApsDcfGetFileAttributes` | 520 |  | `AppDcfGetObjectInfo`, `ApsDcfGetFilePath`, `DcfGetAttributes`, `memset`, `AppMediaGetHandle` +2 | `AppFileGetAttributes`, `DCMSync::getPhotoMetadata(MCPhoto*, uns…` |
| `801a7688` | `ApsDcfWaitForWindowCreation` | 28 | Breve; unica chiamata a `ApsDcfWaitOperationComplete` | `ApsDcfWaitOperationComplete` | `AppDcfWaitWindowCreated` |
| `801a76a4` | `ApsDcfRemove` | 208 | Dati: `uiAppDcfNumberingMode`, `uiRemovedFileNumber` | `DcfRemove`, `DcfIsDir`, `DcfGetInfo` | `AppFoFileErase`, `AppFoFileCopy`, `ApsDcfRemoveFilesList` |
| `801a7774` | `ApsDcfAdd` | 16 | Breve; unica chiamata a `DcfAdd` | `DcfAdd` | `AppFoFileCopy` |
| `801a7784` | `ApsDcfRemoveAllFromDirectory` | 80 | Testi: `ApsDcfRemoveAllFromDirectory called` | `AppDcfGetCurrentHandle`, `DcfDebugPrint`, `DcfDeleteAll` | `AppFoDirErase` |
| `801a77d4` | `ApsDcfCreateListForRemove` | 292 | Testi: `szPath = %s` | `PoolAllocEx`, `DcfMakePath`, `DcfDebugPrint`, `strcpy`, `ListAddHead` | `ApsDcfRemoveFilesList` |
| `801a78f8` | `ApsDcfListDelete` | 132 |  | `ListGetHead`, `ListGetNext`, `ListRemove`, `PoolFreeEx`, `ListReset` | `ApsDcfRemoveFilesList` |
| `801a797c` | `ApsDcfRemoveFilesList` | 692 | Dati: `uiAppFileType` | `AppDcfGetCurrentHandle`, `ListReset`, `ApsDcfGetFilePath`, `ApsDcfSeek`, `ApsDcfCreateListForRemove` +8 | `FileListOperation` |

## Tra Zcam/Services/Dcf/ApsDcf.c e Zcam/Commands/AppPip.c

6 funzioni, da `801a7c30` a `801a8044`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801a7c30` | `AppPipLayerCreate` | 508 | Dati: `ulIndexRect`, `sPreviewYuvFrame`, `uiBrowseImageDisplaySizeX` +6 | `PipLayerGetMode`, `PipLayerCreate`, `DisplayGetCaps`, `MovieGetCaps` | `I43_PipLayerCreate`, `OnPipLayerCreate` |
| `801a7e2c` | `AppPipLayerCustomCreate` | 28 | Breve; unica chiamata a `PipLayerCustomCreate` | `PipLayerCustomCreate` | `I43_PipLayerCustomCreate` |
| `801a7e48` | `AppPipLayerDestroy` | 28 | Breve; unica chiamata a `PipLayerDestroy` | `PipLayerDestroy` | `I43_PipLayerDestroy`, `I43_PipUtilityEffectDestroy`, `OnPipLayerDestroy` |
| `801a7e64` | `AppPipLayerShow` | 28 | Breve; unica chiamata a `PipLayerShow` | `PipLayerShow` | `I43_PipLayerShow`, `OnPipLayerShow` |
| `801a7e80` | `AppPipSetAttrib` | 452 | Chiama tramite puntatore | `PipLayerSetTransparent`, `PipLayerEnableAlphaChannel`, `PipSetSwCopyMode`, `PipLayerSetMixFrameTime`, `PipLayerSetHwMixing` +10 | `I43_PipSetAttrib`, `OnPipSetAttrib` |
| `801a8044` | `AppPipModeActivate` | 200 | Chiama tramite puntatore | `PipModeActivate`, `ApsPipeSend` | `I43_PipModeActivate`, `OnPipModeActivate` |

## Zcam/Commands/AppPip.c

1 funzioni, da `801a810c` a `801a810c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801a810c` | `AppPipAddPhotoFrame` | 368 | Dati: `gpsPhotoFrameSetting` | `PoolFreeEx`, `PoolCallocEx`, `strlen`, `PoolAllocEx`, `strcpy` | `I43_PipAddPhotoFrame` |

## Tra Zcam/Commands/AppPip.c e Zcam/Commands/AppPreview.c

5 funzioni, da `801a827c` a `801a83a0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801a827c` | `AppPipSetPhotoFrameGeometry` | 44 | Dati: `gpsPhotoFrameSetting` | — | `I43_PipSetPhotoFrameGeometry` |
| `801a82a8` | `AppPipUtilityLayerRender` | 88 |  | `PipUtilityLayerRender` | `I43_PipUtilityLayerRender` |
| `801a8300` | `AppPipUtilityEffectCreateAndRender` | 80 |  | `PipUtilityEffectCreateAndRender` | `I43_PipUtilityEffectCreateAndRender` |
| `801a8350` | `AppPipUtilityEffectStepAndRender` | 80 |  | `PipUtilityEffectStepAndRender` | `I43_PipUtilityEffectStepAndRender` |
| `801a83a0` | `AppButtonConfig` | 384 | Chiama tramite puntatore | `ApsButtonsSetCaps` | `I43_ConfigButtonDrvEx`, `I43_ButtonEnable`, `OnButtonConfig` |

## Zcam/Commands/AppPreview.c

18 funzioni, da `801a8520` a `801aa0e0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801a8520` | `AppSetFormatConvert` | 248 |  | `PoolAllocEx`, `DisplaySetCaps`, `PoolFreeEx` | `I43_SetFormatConvert`, `OnSetFormatConvert` |
| `801a8618` | `AppGetGammaResourceVersion` | 172 |  | — | `AppConvertGammaLut` |
| `801a86c4` | `AppConvertGammaLut` | 2088 | Converte una curva di tono nel formato del processore. Testi: `Unsupported Gamma resource version` | `AppGetGammaResourceVersion`, `Printf_B`, `PoolAllocEx`, `PoolFreeEx` | `AppSetParamLong`, `AppLoadAndConvertGamma` |
| `801a8eec` | `AppConvertIppGc2IpsGc` | 524 |  | `PoolAllocEx`, `PoolFreeEx` | `AppImageProcessingSetIppGammaContext`, `StillOnSetImageProcessing` |
| `801a90f8` | `AppInitPreloadedGammaLut` | 60 | Dati: `bFirst.0`, `sPreloadedGammaLuts` | — | `StillPreviewInit` |
| `801a9134` | `AppLoadAndConvertGamma` | 468 | Testi: `A:\GAMMALUT`, `LUT`, `AMMALUT` +3. Dati: `sPreloadedGammaLuts` | `AppConvertGammaLut`, `HceGetResourceTable`, `itoa`, `strcat`, `PoolAllocEx` +4 | `StillOnSetImageProcessing`, `AppLoadGammaLutResource`, `AppLoadGcDeGcThruImgProc` |
| `801a9308` | `AppLoadGammaLutResource` | 220 |  | `AppLoadAndConvertGamma`, `GetGcLutSize`, `PoolAllocEx`, `memcpy`, `PoolFreeEx` | `AppCreateImgProcGcLut` |
| `801a93e4` | `AppLoadGcDeGcThruImgProc` | 540 |  | `PoolCallocEx`, `AppLoadAndConvertGamma`, `ApsPipeSend`, `PoolFreeEx` | `StillOnInitSensor` |
| `801a9600` | `AppAdjustLscLut` | 92 | Dati: `ulLscLutRScalePercentage`, `ulLscLutGScalePercentage`, `ulLscLutBScalePercentage` | `LscScaleLut` | `AppLoadLscLut` |
| `801a965c` | `AppConvertLscLut` | 28 | Breve; unica chiamata a `LscConvertLut` | `LscConvertLut` | `AppLoadLscLut` |
| `801a9678` | `AppLoadLscLut` | 228 | Testi: `C:\LSCLUT`, `SCLUT`, `.BIN` | `itoa`, `strcat`, `AppResourceGetSize`, `LscGetParamSize`, `PoolAllocEx` +4 | `OnSetActiveTable` |
| `801a975c` | `AppSetEeLutIndex` | 20 | Dati: `uiAppEeLutInd` | — | `OnSetActiveTable` |
| `801a9770` | `AppGetEeLutIndex` | 12 | Restituisce `uiAppEeLutInd` | — | `AppSetEdgeEnhancement` |
| `801a977c` | `AppGetLcResVersion` | 84 |  | — | `AppLoadLcLutResource` |
| `801a97d0` | `AppLoadLcLutResource` | 1436 | Testi: `A:\LCLUT`, `CLUT`, `.BIN` | `HceGetResourceTable`, `itoa`, `strcat`, `PoolAllocEx`, `AppResourceRead` +4 | `AppLoadLcLutThruImgProc`, `PrepareLcLutForImgProc` |
| `801a9d6c` | `AppSetEdgeEnhancement` | 420 |  | `ServerGetActive`, `AppGetImageProcessing`, `AppImageProcessingCreate`, `AppGetEeLutIndex`, `AppSetImageProcessing` | `StillOnInitSensor`, `OnEdgeEnhancement` |
| `801a9f10` | `AppSetEdgeEnhancementLpf` | 464 |  | `ServerGetActive`, `AppImageProcessingCreate`, `AppGetImageProcessing`, `AppSetImageProcessing` | `StillPreviewInit`, `OnEdgeEnhancement` |
| `801aa0e0` | `AppSetEdgeEnhancementFilter` | 448 |  | `ServerGetActive`, `AppImageProcessingCreate`, `AppGetImageProcessing`, `AppSetImageProcessing`, `PoolFreeEx` | `AppSetParamLong` |

## Tra Zcam/Commands/AppPreview.c e Zcam/Commands/AppMedia.c

9 funzioni, da `801aa2a0` a `801aa520`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801aa2a0` | `AppSetChromaSuppression` | 56 |  | `ServerGetActive`, `ApsPipeSend` | — |
| `801aa2d8` | `AppConfigPreview` | 196 | Chiama tramite puntatore | `ApsPipeSend` | `MonitorConfigPreview` |
| `801aa39c` | `AppSetStabilizerParams` | 72 |  | `StillPreviewSetStabilizerParams` | `I43_SetStabilizerParams` |
| `801aa3e4` | `Init` | 172 | Dati: `sInputDeviceUsb`, `sInputDeviceCtrlUsb`, `uiInputDeviceCount` +1 | — | in tabella: `sInputDeviceCtrlUsb` |
| `801aa490` | `Read` | 52 |  | — | in tabella: `sInputDeviceCtrlUsb` |
| `801aa4c4` | `SendMessage` | 60 |  | `HostPostMessage`, `ApsPipePost` | in tabella: `sInputDeviceCtrlUsb` |
| `801aa500` | `StartRepeat` | 8 | Restituisce sempre 0 | — | in tabella: `sInputDeviceCtrlUsb` |
| `801aa508` | `AppMediaGetHandle` | 24 | Dati: `fxAppMedia` | — | `DirectFsMediaCheck`, `DirectMsSleep`, `DirectMsSleepWakeup`, `AppDcfGetNewFileDirNum`, `AppDcfCheckNewObject` +18 |
| `801aa520` | `AppMediaIsMounted` | 36 | Dati: `bAppMediaMounted` | — | `AppFoFileCopy`, `AppMediaSetCurrentId`, `MediaMount`, `AppMediaDcfDismount`, `AppMediaDismount` +3 |

## Zcam/Commands/AppMedia.c

29 funzioni, da `801aa544` a `801ac200`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801aa544` | `AppMediaPostFormat` | 416 | Testi: `MEMSTICK.IND`. Dati: `sAppMediaParams` | `AppMediaGetHandle`, `PoolCallocEx`, `_fx_media_open`, `PoolFreeEx`, `_fx_file_create` +2 | `AppMediaFormat` |
| `801aa6e4` | `AppMediaRegister` | 120 | Dati: `sAppMediaParams` | `AppMediaGetDriverFunction` | `AppPreInit`, `I43_RegisterMedia`, `MonitorSetMedia`, `OnRegisterMedia` |
| `801aa75c` | `AppMediaGetFlashType` | 52 | Dati: `uiAppCurrentMedia`, `sAppMediaParams` | — | `PtpGetStorageInfoHandler` |
| `801aa790` | `AppMediaGetResourceHandle` | 44 | Dati: `hAppResMedia` | — | `AppResourceGetPath`, `AppResourceRead` |
| `801aa7bc` | `AppMediaSetCurrentId` | 144 | Dati: `uiAppCurrentMedia` | `AppMediaIsMounted`, `AppGetLibLoaded`, `AppMediaGetCurrentHandle`, `AvGetMediaSetFn` | `AppInitAvfCodec`, `AppPreInit`, `MediaMount`, `AppMediaGetCurrentIdFunc`, `AppSetCurrentPath` +3 |
| `801aa84c` | `MediaMount` | 1492 | Testi: `COACH`, `PICT`, `Resident` +2. Dati: `sAppMediaParams`, `bMountIsOn.0`, `bAppMediaOpened` +8 | `AppMediaGetHandle`, `AppDcfGetRootName`, `_tx_counter_get`, `AppMediaIsMounted`, `PoolAllocEx` +17 | `AppMediaGetCurrentIdFunc`, `AppMediaMount`, `AsyncMediaMount` |
| `801aae20` | `AppMediaGetCurrentIdFunc` | 224 | Testi: `AppMediaGetCurrentId failed in File=%s Line=%d`, `NO MEDIA WAS SELECTED`. Dati: `uiAppCurrentMedia`, `_libc_data` | `fprintf`, `MediaMount`, `OsThreadSleepMS`, `OsSysHaltEx`, `AppMediaSetCurrentId` | `AppInitAvfCodec`, `AppSetParamLong`, `AppGetParamLong`, `AppGetParamArray`, `EditImageSave` +97 |
| `801aaf00` | `AppMediaGetCurrentHandleEx` | 76 | Dati: `fxAppMedia` | `AppMediaGetCurrentIdFunc` | `AppDcfCreateFile`, `IsMassStorageFsConsistent` |
| `801aaf4c` | `AppMediaGetCurrentHandle` | 108 | Dati: `fxAppMedia` | `AppMediaGetCurrentIdFunc` | `LightLogDump`, `AppSetParamLong`, `AppGetParamLong`, `EditImageSave`, `EditImageSaveThm` +109 |
| `801aafb8` | `AppMediaGetGeometry` | 144 |  | `AppMediaGetCurrentHandle`, `_fx_media_information_get` | `I43_GetStorageMediaGeometry`, `I43_GetStorageMediaGeometryEx`, `PtpGetStorageInfoHandler`, `OnGetStorageMediaStatus` |
| `801ab048` | `AppMediaGetStatus` | 448 | Dati: `ulDpofFileSizeInK` | `AppDcfGetCurrentHandle`, `DcfGetRootHandle`, `DcfGetInfo`, `AppMediaGetCurrentHandle`, `_fx_media_space_available` +3 | `I43_GetStorageMediaStatus`, `I43_GetStorageMediaStatusEx`, `MonitorGetMediaStatus`, `MonitorC2CCalibrate`, `MintUmsScanner::Create(char const*, cha…` +3 |
| `801ab208` | `AppFileGetAttributes` | 660 |  | `AppMediaGetHandle`, `memset`, `AppMediaGetCurrentIdFunc`, `AppGetCurrentObject`, `ApsDcfGetFileAttributes` +5 | `DirectImageOpen`, `I43_GetFileAttributes`, `I43_GetFileAttributesEx`, `I43_GetFirstFileAttribute`, `I43_GetNextFileAttribute` +3 |
| `801ab49c` | `AppMediaGetFilePath` | 152 | Dati: `szAppFileName`, `uiAppFileType` | `AppGetCurrentObject`, `AppMediaGetCurrentIdFunc`, `AppDcfGetFilePath`, `strcpy` | `DirectFsFileOpen`, `DirectFsGetCurrentFilePath`, `DirectFsDrmFileOpen`, `I43_GetFileAttributes`, `I43_GetFileAttributesEx` +7 |
| `801ab534` | `AppOtherMediaGetStatus` | 728 | Testi: `OtherMediaGetStatus Failed to open the media - %…`, `OtherMediaGetStatus NO MEDIA SELECTED`. Dati: `sAppMediaParams` | `PoolCallocEx`, `memset`, `_fx_media_open`, `_fx_media_space_available`, `_fx_media_close` +3 | `I43_GetStorageOtherMediaStatus`, `MonitorGetOtherMediaStatus` |
| `801ab80c` | `AppMediaDcfDismount` | 196 | Dati: `uwAppMaxDirNum`, `sAppDcfPath`, `uwAppMaxFileNum` +1 | `AppMediaIsMounted`, `ApsDcfAbort`, `AppDcfGetHandle`, `DcfDestroy`, `AppDcfSetHandle` +1 | `AppMediaDismount` |
| `801ab8d0` | `AppMediaDismount` | 228 | Dati: `fxAppMedia`, `bAppMediaMounted` | `AppMediaGetHandle`, `AppMediaIsMounted`, `AppMediaDcfDismount`, `_fx_media_abort`, `PoolFreeEx` +3 | `I43_DisMountStorageMedia`, `MediaMount`, `AppMediaFormat`, `AppMediaDramDriveDestroy`, `MonitorSetMedia` |
| `801ab9b4` | `AppMediaFormat` | 764 | Testi: `A:\MEDIAFORMAT.BIN`, `anLtd`, `_NAME` +3. Dati: `sAppMediaParams`, `bSetVolumeLabel` | `AppResourceRead`, `AppMediaIsMounted`, `_fx_partition_create`, `RtcGetUserTime`, `gmtime` +4 | `AppCsUpdateUsp`, `I43_FormatStorageMedia`, `AppResourceMediaRegister`, `OnFormatStorageMedia` |
| `801abcb0` | `AppMediaMount` | 120 | Testi: `Mount`. Dati: `bAsyncMount` | `MediaMount`, `OsThreadCreateEx` | `AppPreInit`, `I43_MountStorageMedia`, `I43_MountStorageMediaEx`, `AppFoFileCopy`, `AppSetCurrentPath` +2 |
| `801abd28` | `AsyncMediaMount` | 12 | Breve; unica chiamata a `MediaMount` | `MediaMount` | via puntatore: `AppMediaMount` |
| `801abd34` | `AppMediaDramDriveCreate` | 164 | Testi: `AppMediaDramDriveCreate %d`. Dati: `sAppMediaParams` | `Printf_B`, `PoolAllocEx` | `AppSetParamLong` |
| `801abdd8` | `AppMediaDramDriveDestroy` | 96 | Testi: `AppMediaDramDriveDestroy`. Dati: `sAppMediaParams` | `Printf_B`, `AppMediaDismount`, `PoolFreeEx` | `AppSetParamLong` |
| `801abe38` | `AppMediaDramDriveExists` | 44 | Dati: `sAppMediaParams` | — | `AppGetParamLong` |
| `801abe64` | `AppMediaMassStorageCreate` | 80 | Dati: `sAppMediaParams` | — | `HostMassStorageOpen` |
| `801abeb4` | `AppMediaMassStorageDestroy` | 20 | Dati: `sAppMediaParams` | — | `HostMassStorageClose` |
| `801abec8` | `AppUpgradeFlashFromCard` | 28 | Breve; unica chiamata a `BurnUfcMain` | `BurnUfcMain` | `I43_UpgradeFlashFromCard`, `OnUpgradeFlashFromCard` |
| `801abee4` | `AppSetUpgradeFlashFromCardPath` | 32 | Breve; unica chiamata a `SetUfcFilePath` | `SetUfcFilePath` | — |
| `801abf04` | `AppGetExtDriverInfo` | 24 | Dati: `sAppMediaParams` | — | `AppGetParamArray` |
| `801abf1c` | `AppGetMediaUniqueId` | 740 | Dati: `sAppMediaParams` | `AppMediaGetHandle`, `PoolAllocEx`, `AppMediaGetDriverFunction`, `FcuCfOperation`, `FcuNandOperation` +2 | — |
| `801ac200` | `AppGetDcfDatabaseInfo` | 384 | Testi: `No media is currently mounted.` | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfGetRootHandle`, `DcfGetInfo`, `DcfGetFirst` +3 | `I43_GetDcfDatabaseInfo` |

## Tra Zcam/Commands/AppMedia.c e Zcam/Services/Statistics/ApsStatistics.c

6 funzioni, da `801ac380` a `801ac8dc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801ac380` | `AppSetMediaAttr` | 188 |  | `AppMediaGetHandle`, `_fx_media_flush`, `Printf_B` | `I43_SetMediaAttr` |
| `801ac43c` | `AppGetMediaAttr` | 624 | Dati: `sAppMediaParams` | `AppMediaGetHandle`, `memset` | `I43_GetMediaAttr` |
| `801ac6ac` | `AppGetxDCisInfo` | 120 | Dati: `fxAppMedia` | — | `AppGetParamArray` |
| `801ac724` | `AppMediaRefresh` | 292 | Dati: `sAppMediaParams` | `AppMediaGetHandle`, `MassStorageGetMedia`, `_fx_media_invalidate`, `memset`, `_fx_media_open` +2 | `I43_MediaRefresh` |
| `801ac848` | `AppMediaDetectCardStatus` | 148 |  | `FsDetectCardStatus`, `HceGetCardDetectSetting`, `HceIsCamminiExt` | `AppInit`, `AppInitAgents`, `Read` |
| `801ac8dc` | `AppMassStorageSetFsStatus` | 88 |  | `AppGetLibLoaded`, `MassStorageSetFsStatus` | `DirectFsFileOpen`, `DirectFsFileClose`, `DirectFsDelete`, `DirectFsRename`, `DirectFsDirectoryCreate` |

## Zcam/Services/Statistics/ApsStatistics.c

10 funzioni, da `801ac934` a `801ad0ec`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801ac934` | `ApsStatisticsConvertAppModeToApsMode` | 192 | Testi: `Mode provided to %s is 0x%x`, `ApsStatisticsConvertAppModeToApsMode`, `************************************************…` +1. Dati: `_libc_data` | `fprintf`, `fwrite`, `OsSysHaltEx` | `AppStatisticsEnable`, `AppSetStatistics`, `AppSetStatisticsGeometry` |
| `801ac9f4` | `ApsStatisticsConvertApsModeToSensorMode` | 196 | Testi: `Mode provided to %s is 0x%x`, `ApsStatisticsConvertApsModeToSensorMode`, `************************************************…` +1. Dati: `_libc_data` | `fprintf`, `fwrite`, `OsSysHaltEx` | `ApsStatisticsSet`, `ApsStatisticsSetGeometry` |
| `801acab8` | `ApsStatisticsConvertParamsStructToPathParam` | 468 | Testi: `Invalid type given.`, `Error in ConvertStatisticsParamsStructToPathPara…` | `OsSysHaltEx`, `PathStatisticsParamsCreate`, `memcpy`, `Printf_B` | `ApsStatisticsSet` |
| `801acc8c` | `ApsStatisticsConvertApsTypeToSensorType` | 192 | Testi: `Invalid type given.` | `OsSysHaltEx` | `ApsStatisticsConvertApsTypeToSensorType…` |
| `801acd4c` | `ApsStatisticsConvertApsTypeToSensorTypeMap` | 132 |  | `ApsStatisticsConvertApsTypeToSensorType` | `BrowseImageMain` |
| `801acdd0` | `ApsStatisticsStructureLock` | 128 | Testi: `ApsStatistics`, `Aps Statistics Mutex corrupted or used before be…`. Dati: `txApsStatProtect` | `OsSysHaltEx`, `_tx_mutex_get`, `_tx_mutex_create` | `StillImageProcessingInit`, `ApsStatisticsSet`, `ApsStatisticsSetGeometry`, `ApsStatisticsEnable`, `StillImageTuneStatistics` |
| `801ace50` | `ApsStatisticsStructureUnlock` | 80 | Testi: `Aps Statistics Mutex corrupted or used before be…`. Dati: `txApsStatProtect` | `OsSysHaltEx`, `_tx_mutex_put` | `StillImageProcessingInit`, `ApsStatisticsSet`, `ApsStatisticsSetGeometry`, `ApsStatisticsEnable`, `StillImageTuneStatistics` |
| `801acea0` | `ApsStatisticsSet` | 280 | Dati: `pvStatisticsParams` | `ApsStatisticsStructureLock`, `ApsStatisticsConvertParamsStructToPathP…`, `ApsStatisticsConvertApsModeToSensorMode`, `StatisticsSetImageProcessing`, `PoolFreeEx` +1 | `AppSetStatistics` |
| `801acfb8` | `ApsStatisticsSetGeometry` | 308 | Dati: `pvStatisticsGeometry` | `ApsStatisticsStructureLock`, `ApsStatisticsConvertApsModeToSensorMode`, `StatisticsSetGeometry`, `ApsStatisticsStructureUnlock`, `PoolFreeEx` | `AppSetStatisticsGeometry` |
| `801ad0ec` | `ApsStatisticsEnable` | 300 | Testi: `Invalid type given.`. Dati: `sStatisticsEnable` | `OsSysHaltEx`, `ApsStatisticsStructureLock`, `ApsStatisticsStructureUnlock` | `AppStatisticsEnable` |

## Tra Zcam/Services/Statistics/ApsStatistics.c e Zcam/Commands/AppGeneral.c

13 funzioni, da `801ad218` a `801ad968`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801ad218` | `AppGeneralSetGetParam` | 220 | Dati: `uwZ2cBitRate.3`, `byUartWriteBlocking.2`, `uwZ2cMode.4` +1 | — | `AppSetParamLong`, `AppGetParamLong`, `AppSendI2c`, `AppGetI2c`, `AppWriteI2cBurst` +1 |
| `801ad2f4` | `AppUartWriteBkGnd` | 232 | Dati: `pbyUartLibWriteBuffer`, `wUartLibWriteSizeInBytes`, `byUartUserId` +1 | `UartWriteFifo`, `HostPostMessage`, `UartGetByteTransferTimeFifo`, `_tx_thread_sleep` | `AppUartLibWrite` |
| `801ad3dc` | `AppUartReadBkGnd` | 276 | Dati: `wUartLibReadSizeInBytes`, `pbyUartLibReadBuffer`, `byUartUserId` | `UartReadFifo`, `HostPostMessage` | `AppUartLibRead` |
| `801ad4f0` | `AppUartLibOpen` | 480 | Dati: `byUartUserId` | `IsUartOpened`, `UartOpenFifo`, `UartSetUserId`, `UartCloseFifo` | `I43_UartLibConfigEx`, `I43_UartLibConfig`, `OnUartLibConfig` |
| `801ad6d0` | `AppUartLibClose` | 40 | Breve; unica chiamata a `UartCloseFifo` | `UartCloseFifo` | `I43_UartLibConfigEx`, `I43_UartLibConfig`, `OnUartLibConfig` |
| `801ad6f8` | `AppUartLibWrite` | 168 | Testi: `HCE Uart Write`. Dati: `pbyUartLibWriteBuffer`, `wUartLibWriteSizeInBytes` | `AppGetParam`, `OsThreadCreateEx`, `AppUartWriteBkGnd` | `I43_UartLibWrite`, `OnUartLibWrite` |
| `801ad7a0` | `AppUartLibRead` | 184 | Testi: `HCE Uart Read`. Dati: `pbyUartLibReadBuffer`, `wUartLibReadSizeInBytes` | `AppGetParam`, `OsThreadCreateEx`, `AppUartReadBkGnd` | `I43_UartLibRead`, `OnUartLibRead` |
| `801ad858` | `AppUartUserSelect` | 12 | Imposta `byUartUserId` | — | `AppSetParamLong` |
| `801ad864` | `OnHCETimerExpiration` | 24 | Breve; unica chiamata a `HostPostMessage` | `HostPostMessage` | via puntatore: `AppCreateHCETimer` |
| `801ad87c` | `StopHCETimer` | 212 | Dati: `uiHCETimers`, `uiCaptureInterruptId`, `uiHceInterruptId` | `TimerDestroy`, `SensorShutterConfig` | `AppCreateHCETimer` |
| `801ad950` | `AppGetCaptureInterruptId` | 12 | Restituisce `uiCaptureInterruptId` | — | `DirectGetCaptureInterruptId` |
| `801ad95c` | `AppGetHceInterruptId` | 12 | Restituisce `uiHceInterruptId` | — | `DirectGetHceInterruptId` |
| `801ad968` | `AppCreateHCETimer` | 412 | Testi: `HCEInt`, `HCECapInt`, `HCE`. Dati: `uiHCETimers`, `uiCaptureInterruptId`, `uiHceInterruptId` | `StopHCETimer`, `TimerCreate`, `TimerCreateMicro`, `SensorShutterConfig` | `I43_SetTimer`, `OnSetTimer` |

## Zcam/Commands/AppGeneral.c

26 funzioni, da `801adb04` a `801b04f4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801adb04` | `AppSetCurrentObject` | 180 | Dati: `bUpdateIndexDispOnSetCurrImg` | `AppMediaGetCurrentIdFunc`, `AppDcfSeek`, `ApsPipeSend` | `I43_SetCurrentImage`, `I43_SetCurrentImageEx`, `DpsInitiateStartJob`, `OnSetCurrentImage` |
| `801adbb8` | `AppGetCurrentObject` | 68 | Dati: `sAppDcfPath` | `AppMediaGetCurrentIdFunc` | `DrcProcessImageOld`, `EditImageSave`, `IndexDrawScreen`, `BrowseIndexSelectCurrentObject`, `BrowseOnEditImageRotateDisplay` +32 |
| `801adbfc` | `AppSetCurrFileType` | 16 | Dati: `uiAppFileType` | — | `I43_SetFileType`, `OnSetFileType` |
| `801adc0c` | `AppSetCurrentFileName` | 48 | Breve; unica chiamata a `strcpy`. Dati: `szAppFileName` | `strcpy` | `I43_SetFileName`, `OnSetFileName` |
| `801adc3c` | `AppSetStatusInfo` | 32 | Dati: `uwAppSr` | — | `ApsWavPlay`, `ApsWavPlayPreloadedEx`, `ApsWavDoRecording`, `ApsWavPlayPriority`, `EditImageRunPath` +31 |
| `801adc5c` | `AppSetCurrentPath` | 600 | Dati: `AeSystemBasicSetting`, `_fx_directory_delete` | `AppMediaGetCurrentHandle`, `AppMediaGetCurrentIdFunc`, `strcmp`, `_fx_directory_default_set`, `AppSetStatusInfo` +6 | `I43_SetCurrentPath`, `OnSetPath` |
| `801adeb4` | `AppIsVideoFilePlaybackEnabled` | 932 | Dati: `bHceCustomVideoSyntaxCheck`, `gbAccessByName`, `szAccessFileName` | `AppMediaGetCurrentIdFunc`, `AppGetCurrentObject`, `AppDcfGetFilePath`, `memset`, `AppResourceGetPath` +3 | `AppSetMode` |
| `801ae258` | `AppGetStatus` | 60 | Dati: `uwAppSr` | — | `I43_GetStatusRegister`, `I43_QueryStatus`, `AppSetMode`, `MonitorSetMode`, `ApsEditMovie` +1 |
| `801ae294` | `AppSetDisplayBufferKeep` | 120 |  | `ApsPipePost` | `AppSetMode` |
| `801ae30c` | `AppSetStatusMode` | 36 | Dati: `uwAppSr` | — | `IndexDrawScreen`, `BrowseMenuStart`, `StillCalibrationMain`, `BrowseImageMain`, `StillPreviewMain` +17 |
| `801ae330` | `AppSetStatusEvent` | 72 | Dati: `uwAppSr` | — | `ApsWavPlay`, `ApsWavRecCheckMedia`, `ApsWavPlayPreloadedEx`, `ApsWavPlayPriority`, `EditImageRunPath` +37 |
| `801ae378` | `AppGetMode` | 16 | Dati: `uwAppSr` | — | `StillPreviewMain` |
| `801ae388` | `AppSelectModeConfig` | 16 | Breve; unica chiamata a `SmdbSelectModeConfig` | `SmdbSelectModeConfig` | `I43_SelectModeConfig` |
| `801ae398` | `AppGetImageFileAttributes` | 2260 | Dati: `gbAccessByName`, `ulCustomAppMarkersMaxOffset`, `GsiuGenericReadWrite` +2 | `PoolAllocEx`, `_fx_file_open`, `TiffOpenFile`, `TiffGetTag`, `TiffClose` +12 | `AppGetImageAttributes`, `PtpGetObjectInfoHandler` |
| `801aec6c` | `AppGetImageAttributes` | 1872 | Dati: `gbAccessByName`, `szAccessFileName`, `ApsAviClose` +3 | `memset`, `AppResourceGetPath`, `AppDcfGetFileType`, `AppGetLibLoaded`, `AvGetMediaSetFn` +19 | `I43_GetImageAttributes`, `PtpGetObjectInfoHandler`, `OnGetImageAttributes` |
| `801af3bc` | `AppGetAudioFileAttributes` | 1048 | Testi: `\WAVE\fmt`, `\WAVE\INFO\ICRD`, `Not Found.` +4. Dati: `_fx_file_close`, `RiffChunkInfo` | `AppMediaGetCurrentHandle`, `memset`, `AppGetCurrentObject`, `AppDcfGetObjectInfo`, `AppMediaGetCurrentIdFunc` +9 | `I43_GetAudioFileAttr` |
| `801af7d4` | `AppSetRtcMaxClock` | 88 |  | `AppConvertClockValue`, `RtcSetMaxTime` | — |
| `801af82c` | `AppConfigI2CAccess` | 268 | Dati: `uiAppZ2cNumOfAddrBytes`, `hAppZ2c`, `ulAppZ2cNumOfDataBytes` | `AppGetParam`, `Z2cOpen`, `Z2cConfig` | `I43_ConfigI2CAccess`, `OnI2cConfig` |
| `801af938` | `AppSendI2c` | 332 | Dati: `uiAppZ2cNumOfAddrBytes`, `ulAppZ2cNumOfDataBytes`, `hAppZ2c` | `AppGeneralSetGetParam`, `AppSetStatusInfo`, `Z2cWriteSW`, `Z2cWrite` | `I43_SendI2C`, `OnI2cSend` |
| `801afa84` | `AppGetI2c` | 396 | Dati: `uiAppZ2cNumOfAddrBytes`, `ulAppZ2cNumOfDataBytes`, `hAppZ2c` | `AppGeneralSetGetParam`, `AppSetStatusInfo`, `Z2cReadSW`, `Z2cRead` | `I43_GetI2C`, `OnI2cGet` |
| `801afc10` | `AppWriteI2cBurst` | 484 | Dati: `uiAppZ2cNumOfAddrBytes`, `ulAppZ2cNumOfDataBytes`, `hAppZ2c` | `PoolAllocEx`, `AppGeneralSetGetParam`, `AppSetStatusInfo`, `PoolFreeEx`, `Z2cWrite` +1 | `I43_WriteI2CBurst`, `OnI2cWriteBurst` |
| `801afdf4` | `AppReadI2cBurst` | 596 | Dati: `uiAppZ2cNumOfAddrBytes`, `ulAppZ2cNumOfDataBytes`, `hAppZ2c` | `PoolAllocEx`, `AppGeneralSetGetParam`, `AppSetStatusInfo`, `PoolFreeEx`, `Z2cReadSW` +1 | `I43_ReadI2CBurst`, `OnI2cReadBurst` |
| `801b0048` | `AppConfigMemAccess` | 156 | Dati: `sConfigMem` | — | `OnConfigMemAccess` |
| `801b00e4` | `AppUnitsSetEnabled` | 616 | Chiama tramite puntatore | `AudioQuery`, `CguUnitSetEnabled`, `AudioConfigCodec`, `DisplayDacEnable` | `AppSetParamLong` |
| `801b034c` | `AppScratchpadMode` | 424 | Testi: `Stack from scratchpad segment was not defined pr…`, `Entering ScratchPad mode...`, `Original frequency is %d Hz` +2. Dati: `gulChipFreq`, `txScratchpadThread.0` | `HceGetScratchpadModeStackPointer`, `Printf_B`, `RestoreScratchpad`, `OsThreadSleepMS`, `_tx_thread_create` +3 | `AppSetMode` |
| `801b04f4` | `AppSetMode` | 2784 | Testi: `AppSetMode 0x%X %d`, `<MODE> - 0x%02X`, `Playback of media file disabled in HceEnableVide…` +1. Dati: `gbAccessByName`, `szAccessFileName`, `uiAppFileType` +8 | `AppGetStatus`, `ServerGetActive`, `Printf_B`, `TimingMarkF`, `PoolAllocEx` +17 | `I43_SetMode`, `MonitorFocusTemp`, `OnSetMode` |

## Tra Zcam/Commands/AppGeneral.c e Zcam/Commands/AppAudio.c

6 funzioni, da `801b0fd4` a `801b117c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801b0fd4` | `AppHostPostMessage` | 40 | Breve; unica chiamata a `HostPostMessage` | `HostPostMessage` | `I43_HostPostMessage`, `OnHostPostMessage` |
| `801b0ffc` | `AppSelectCurrentOperateImage` | 56 |  | `ApsPipePost` | `I43_SelectOperateImageBuffer` |
| `801b1034` | `AppGetCurrentOpeartionMode` | 248 | Dati: `uiBrowseMode`, `TM_CheckDefectPixel` | — | `DirectSetVideoFormatEx`, `AppSelectDisplay` |
| `801b112c` | `AppWdiEnable` | 40 | Breve; unica chiamata a `CpuWdiEnable` | `CpuWdiEnable` | — |
| `801b1154` | `AppWdiDisable` | 40 | Breve; unica chiamata a `CpuWdiDisable` | `CpuWdiDisable` | — |
| `801b117c` | `AppWdiConfigure` | 40 | Breve; unica chiamata a `CpuWdiConfigure` | `CpuWdiConfigure` | — |

## Zcam/Commands/AppAudio.c

23 funzioni, da `801b11a4` a `801b1b68`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801b11a4` | `PlayRecord` | 224 |  | `ApsPipePost`, `BrowseAudioStart`, `strlen`, `PoolAllocEx`, `strcpy` | `AppAudioPlayMessage`, `AppAudioRecordMessage`, `AppRecordPlayAudio` |
| `801b1284` | `AppAudioPlayMessage` | 36 | Breve; unica chiamata a `PlayRecord` | `PlayRecord` | `I43_PlayAudioMessage`, `OnPlayAudioMessage` |
| `801b12a8` | `AppAudioRecordMessage` | 36 | Breve; unica chiamata a `PlayRecord` | `PlayRecord` | `I43_CaptureAudioMessage`, `OnCaptureAudioMessage` |
| `801b12cc` | `AppAudioStop` | 44 | Breve; unica chiamata a `ApsPipePost` | `ApsPipePost` | `I43_StopRecording`, `OnStopRecording` |
| `801b12f8` | `AppAudioConfig` | 40 | Breve; unica chiamata a `AudioConfigCodec` | `AudioConfigCodec` | `I43_AudioConfig`, `OnAudioConfig` |
| `801b1320` | `AppRecordPlayAudio` | 196 | Dati: `bAudioPauseRecording` | `PlayRecord` | `I43_RecordPlayAudio`, `I43_RecordPlayAudioByName`, `MonitorMp3Play`, `OnRecordPlayAudio` |
| `801b13e4` | `AppBeep` | 12 | Breve; unica chiamata a `ApsBeep` | `ApsBeep` | `I43_Beep`, `OnBeep` |
| `801b13f0` | `AppGetAudioOverUsbFlag` | 12 | Restituisce `bAudioOverUsb` | — | — |
| `801b13fc` | `AppSetAudioOverUsbFlag` | 12 | Imposta `bAudioOverUsb` | — | `AppSetParamLong` |
| `801b1408` | `AppGetAudioOverUsbCaps` | 368 | Dati: `bAudioOverUsb`, `uiAudioRecordCompression`, `uiAudioRecordChannels` | `AudioQuery` | `OnGetAudioOverUsbCaps` |
| `801b1578` | `AppConfigureAudioAnnotation` | 116 |  | `ApsPipeSend` | `I43_ConfigAudioAnnotation` |
| `801b15ec` | `AppAudioInstallCallbackPrefilter` | 12 | Breve; unica chiamata a `AudioInstallCallback` | `AudioInstallCallback` | `AppSetParamLong` |
| `801b15f8` | `AppAudioInstallCallbackPostfilter` | 12 | Breve; unica chiamata a `AudioInstallCallback` | `AudioInstallCallback` | `AppSetParamLong` |
| `801b1604` | `AppPreloadWavGetID` | 152 | Dati: `gpsPreloadWav` | `PoolCallocEx` | `AppPreloadWav`, `AppPlayPreloadedWav`, `AppPlayPreloadedWavEx`, `AppPlayPriorityWav`, `AppFreePreloadedWav` |
| `801b169c` | `AppPreloadWav` | 228 |  | `AppPreloadWavGetID`, `ApsWavPreloadFile` | `DirectLoadWavToPoolEx` |
| `801b1780` | `AppPlayPreloadedWav` | 124 |  | `AppPreloadWavGetID`, `ApsWavPlayPreloaded` | `DirectPlayWavAsync`, `DirectPlayWav`, `DirectPlayWavRepeatThread`, `DirectPlayWavRepeat` |
| `801b17fc` | `AppPlayPreloadedWavEx` | 132 |  | `AppPreloadWavGetID`, `ApsWavPlayPreloadedEx` | `DirectPlayWavAsyncEx`, `DirectPlayWavEx` |
| `801b1880` | `AppPlayPriorityWav` | 228 |  | `AppPreloadWavGetID`, `PoolAllocEx`, `memcpy`, `AudioAdjustVolume`, `ApsWavPlayPriority` +1 | `DirectPlayPriorityWav` |
| `801b1964` | `AppFreePreloadedWav` | 156 |  | `AppPreloadWavGetID`, `PoolFreeEx` | `DirectDestroyWav` |
| `801b1a00` | `AppSelectAudioUnit` | 164 | Testi: `FATAL ERROR: Audio codec wasn't registered` | `AudioSelectCodec`, `OsSysHaltEx` | `I43_SelectAudioUnit` |
| `801b1aa4` | `AppAudioSetMonoOutputForce` | 28 | Breve; unica chiamata a `AudioSetMonoOutputForce` | `AudioSetMonoOutputForce` | `AppSetParamLong` |
| `801b1ac0` | `AppGetCurrentAudioUnit` | 168 | Chiama tramite puntatore | `AudioGetCurrentCodecType` | `I43_GetCurrentAudioUnit` |
| `801b1b68` | `AppConfigAlc` | 48 | Breve; unica chiamata a `OsSysHaltEx`. Testi: `The configuration of ALC via this interface is s…` | `OsSysHaltEx` | `I43_ConfigAlc` |

## Statistiche AE/AF/AWB

7 funzioni, da `801b1b98` a `801b22c4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801b1b98` | `AeOpenProcessFrame` | 228 |  | `I43_GetParamLong`, `AeAeOpenProcessFrame` | `AePreviewProcess` |
| `801b1c7c` | `AeOpenProcessFrameCapture` | 36 | Breve; unica chiamata a `AeHWTimingMark_TIMING_GROUP_TEMP`. Testi: `AeOpen-start` | `AeHWTimingMark_TIMING_GROUP_TEMP` | `AeCaptureProcessFrame` |
| `801b2094` | `AfStatOpenProcessFrame` | 32 | Breve; unica chiamata a `DspDrv_Zoran_Get_AfStat` | `DspDrv_Zoran_Get_AfStat` | `AfStatPreviewProcess` |
| `801b20b4` | `AfStatOpenProcessFrameCapture` | 488 |  | `AfStatGetSampleLineCapture`, `StatisticsGetWindowSize` | `AfCaptureProcessFrame` |
| `801b229c` | `HistOpenProcessFrame` | 32 | Breve; unica chiamata a `AeHistOpenProcessFrame` | `AeHistOpenProcessFrame` | `HistStatProcessFrame` |
| `801b22bc` | `HistOpenProcessFrameCapture` | 8 | Restituisce sempre 1 | — | `HistCaptureProcessFrame` |
| `801b22c4` | `HistOpenProcessFramePlayback` | 8 | Restituisce sempre 1 | — | `HistStatProcessFramePlayback` |
