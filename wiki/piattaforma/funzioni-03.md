# Servizi della piattaforma Zoran: funzioni, parte 3 di 4

[Inizio](../README.md) · [Servizi della piattaforma Zoran](README.md) · [precedente](funzioni-02.md) · [successiva](funzioni-04.md)

## Zcam/Api/ApiGeneral.c

24 funzioni, da `80182400` a `80182bc4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80182400` | `I43_WriteI2CBurst` | 140 | Dati: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppWriteI2cBurst`, `OsSysHaltEx` | — |
| `8018248c` | `I43_ReadI2CBurst` | 140 | Dati: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppReadI2cBurst`, `OsSysHaltEx` | — |
| `80182518` | `I43_UpdateUSP` | 44 | Breve; unica chiamata a `AppCsUpdateUsp` | `AppCsUpdateUsp` | — |
| `80182544` | `I43_UpdateFSP` | 44 | Breve; unica chiamata a `AppCsUpdateFsp` | `AppCsUpdateFsp` | — |
| `80182570` | `I43_RevertFSP` | 40 | Breve; unica chiamata a `AppCsRestore` | `AppCsRestore` | — |
| `80182598` | `I43_RestoreUSP` | 40 | Breve; unica chiamata a `AppCsRestore` | `AppCsRestore` | `TestForte_Init` |
| `801825c0` | `I43_GetFreeParams` | 140 | Dati: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppCsGetParam`, `OsSysHaltEx` | — |
| `8018264c` | `I43_SetFreeParams` | 140 | Dati: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppCsSetParam`, `OsSysHaltEx` | `TestForte_Init` |
| `801826d8` | `I43_SetParamArray` | 228 | Dati: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppSetParamArray`, `OsSysHaltEx` | `Image_SetByName`, `HCE_ThumbnailsConstructor`, `SetImage_FileName` |
| `801827bc` | `I43_GetParamArray` | 156 | Dati: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppGetParamArray`, `OsSysHaltEx` | `Thumb_DrawIcon` |
| `80182858` | `I43_SetTimer` | 40 | Breve; unica chiamata a `AppCreateHCETimer` | `AppCreateHCETimer` | `AfLensDrv_MF_Interface`, `HceViewYUVManipulation`, `HCE_PCDestructor`, `ProcessFor_UFI_COMMAND_Check`, `ConnectComputer` +66 |
| `80182880` | `I43_UartLibWrite` | 124 | Dati: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppUartLibWrite`, `OsSysHaltEx` | — |
| `801828fc` | `I43_UartLibRead` | 140 | Dati: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppUartLibRead`, `OsSysHaltEx` | — |
| `80182988` | `I43_UartLibConfigEx` | 76 |  | `AppUartLibClose`, `AppUartLibOpen` | — |
| `801829d4` | `I43_UartLibConfig` | 76 |  | `AppUartLibClose`, `AppUartLibOpen` | — |
| `80182a20` | `I43_EditImage` | 40 | Breve; unica chiamata a `AppEditImage` | `AppEditImage` | `ImageEdit_Command` |
| `80182a48` | `I43_SetCurrentImage` | 40 | Breve; unica chiamata a `AppSetCurrentObject` | `AppSetCurrentObject` | `FileOp`, `MonitorSetCurrentImage`, `DCM_InsertFile`, `ViewImage_DrawScreen`, `ViewImage_Getinfo` +39 |
| `80182a70` | `I43_SetCurrentImageEx` | 40 | Breve; unica chiamata a `AppSetCurrentObject` | `AppSetCurrentObject` | — |
| `80182a98` | `I43_GetCurrentImage` | 44 | Breve; unica chiamata a `AppGetCurrentObject` | `AppGetCurrentObject` | `MonitorGetCurrentImage`, `ctrl_speedy_shift`, `HCE_ThumbnailsConstructor`, `restore_thumbnail`, `DCMSync::getMakerNoteMetadata(MCPhoto*,…` +4 |
| `80182ac4` | `I43_GetCurrentImageEx` | 44 | Breve; unica chiamata a `AppGetCurrentObject` | `AppGetCurrentObject` | — |
| `80182af0` | `I43_GetCurrentImageIndices` | 148 |  | `AppMediaGetCurrentIdFunc`, `AppDcfGetCurrDirIndex`, `AppDcfGetCurrFileIndex` | `MonitorGetCurrentImageIndices` |
| `80182b84` | `I43_SetFileType` | 32 | Breve; unica chiamata a `AppSetCurrFileType` | `AppSetCurrFileType` | `ViewImage_DrawScreen`, `PB_CopyFile`, `DPOF_ValidImage`, `find_dpof_image`, `protect_one` +12 |
| `80182ba4` | `I43_SetFileName` | 32 | Breve; unica chiamata a `AppSetCurrentFileName` | `AppSetCurrentFileName` | — |
| `80182bc4` | `I43_SetCurrentPath` | 108 | Dati: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppSetCurrentPath`, `OsSysHaltEx` | — |

## Tra Zcam/Api/ApiGeneral.c e Zcam/Commands/AppDcf.c

8 funzioni, da `80182c30` a `80182d44`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80182c30` | `I43_SendHCEMessage` | 32 | Breve; unica chiamata a `HostPostMessage` | `HostPostMessage` | `HcePreBootProc`, `ZoomIF_SendHceMessage`, `AfZoomDrv_WaitZoomRelease_STS`, `AfZoomDrv_SMacroZoomMoveWide`, `ZoomClose_STS` +80 |
| `80182c50` | `I43_MonitorCmd` | 32 | Breve; unica chiamata a `MonitorParse` | `MonitorParse` | — |
| `80182c70` | `I43_HostPostMessage` | 32 | Breve; unica chiamata a `AppHostPostMessage` | `AppHostPostMessage` | — |
| `80182c90` | `I43_WaitBootComplete` | 8 | Breve; unica chiamata a `AppWaitBootComplete` | `AppWaitBootComplete` | `HceMain` |
| `80182c98` | `I43_SelectOperateImageBuffer` | 32 | Breve; unica chiamata a `AppSelectCurrentOperateImage` | `AppSelectCurrentOperateImage` | — |
| `80182cb8` | `I43_RegisterHceCallback` | 84 |  | `AppConfigMovie` | — |
| `80182d0c` | `AppDcfInit` | 56 | Testi: `AppDcfCreateFile`. Dati: `txAppDcfCreateFile`, `uiAppDcfNumberingMode` | `_tx_mutex_create`, `ApsDcfInit` | `AppPreInit` |
| `80182d44` | `AppDcfGetHandle` | 24 | Dati: `hAppDcf` | — | `AppGetParamLong`, `AppGetParamArray`, `IndexDrawObject`, `DirectDcfGetDirInfo`, `DirectAviFileCreate` +43 |

## Zcam/Commands/AppDcf.c

32 funzioni, da `80182d5c` a `8018593c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80182d5c` | `AppDcfGetHandleByPath` | 792 |  | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `ApsDcfGetCurrPath`, `DcfGetRootHandle`, `DcfGetInfo` +5 | `PtpDbAddObjectByName`, `PtpDbAddObject`, `AppPtpGetDcfIndexByHandle` |
| `80183074` | `AppDcfFindObjectByDcfNumber` | 240 |  | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfGetRootHandle`, `DcfGetFirst`, `ApsDcfGetPosition` | `DirectDcfFindObjectNumber` |
| `80183164` | `AppDcfGetFileType` | 512 | Testi: `AVI`, `MOV`, `JPG` +4. Dati: `guwMjpegFormat`, `AppReadI2cBurst` | `strchr`, `strcasecmp`, `HceIsMpegSupported`, `ApsDcfGetAvInfo` | `DirectImageOpen2`, `AppDcfGetObjectInfo`, `GetObjectPath`, `AppGetImageAttributes`, `AppSetMode` +7 |
| `80183364` | `AppDcfGetObjectInfo` | 552 |  | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `ApsDcfGetCurrPath`, `ApsDcfSeek`, `DcfGetInfo` +5 | `IndexGetLockedObjectsNumber`, `IndexGetDcfIndexByIndex`, `IndexGetIndexByDcfIndex`, `IndexDrawObject`, `BrowseOnEditImageMode` +15 |
| `8018358c` | `AppDcfSetSearchChars` | 108 | Testi: `AppDcfSetSearchChars chAppDirSearchFreeChars=%s`. Dati: `chAppDirSearchFreeChars` | `strncpy`, `DcfDebugPrint` | `I43_SetDCFSearchChars` |
| `801835f8` | `AppDcfSetFreeChars` | 536 | Testi: `AppDcfSetFreeChars chAppDirSearchFreeChars=%s`. Dati: `chAppDirFreeChars`, `szInterdriveDstDirFreeChars`, `chAppDirSearchFreeChars` +6 | `strncpy`, `DcfDebugPrint`, `AppMediaGetCurrentIdFunc`, `strncmp`, `PoolFreeEx` +3 | `I43_SetDCFFreeChars`, `OnSetDcfFreeChars` |
| `80183810` | `AppDcfSetNextKey` | 408 | Testi: `AppDcfSetNextKey called`, `AppDcfSetNextKey end`. Dati: `uwAppMaxFileNum`, `uwAppMaxDirNum`, `bAppMaxDirNumForced` +2 | `AppMediaGetCurrentIdFunc`, `DcfDebugPrint`, `AppDcfGetHandle`, `DcfGetRootHandle`, `DcfGetLast` +1 | `I43_SetNextDCFKey`, `StillSaveDataBlockOpen`, `OnSetNextDcfKey` |
| `801839a8` | `AppDcfGetCurrentHandle` | 76 | Dati: `hAppDcf` | `AppMediaGetCurrentIdFunc` | `AppGetParamLong`, `EditImageSave`, `EditImageSaveThm`, `IndexGetLockedObjectsNumber`, `IndexGetDcfIndexByIndex` +23 |
| `801839f4` | `AppDcfSetHandle` | 24 | Dati: `hAppDcf` | — | `ApsDcfDestroy`, `ApsDcfCreate`, `AppMediaDcfDismount` |
| `80183a0c` | `AppDcfGetRootName` | 12 | Dati: `szDcfRootName` | — | `AppDcfCheckNewObject`, `AppDcfCreateFile`, `AppFoFileCopy`, `FileOperation`, `FileListOperation` +4 |
| `80183a18` | `AppDcfCreateNewDir` | 324 |  | `ApsDcfGetCurrDir`, `DcfAdd`, `PoolAllocEx`, `DcfMakePath`, `_fx_directory_create` +3 | `AppDcfCreateFile`, `AppDcfCreateNewDirNumber` |
| `80183b5c` | `AppDcfGetNewFileDirNum` | 2236 | Testi: `AppDcfGetNewFileDirNum started DrChars:%s FileCh…`, `AppDcfGetNewFileDirNum: result Dir:%d File%d`, `AppDcfGetNewFileDirNum:puwMaxDirNum-%d Chars-%s` +16. Dati: `chAppDirSearchFreeChars`, `chAppFileFreeChars`, `uiMaxNumberFilesInFolder` +3 | `AppMediaGetHandle`, `AppDcfGetHandle`, `DcfGetRootHandle`, `strncpy`, `DcfDebugPrint` +7 | `AppDcfCheckNewObject`, `AppDcfCreateFile` |
| `80184418` | `AppDcfCheckNewObject` | 596 | Testi: `AppDcfCheckNewObject AppDcfGetNewFileDirNum = FA…`, `AppDcfCheckNewObject ApsDcfGetCurrFile = FALSE`, `AppDcfCheckNewObject ApsDcfGetCurrDir = FALSE`. Dati: `uwAppMaxDirNum`, `uwAppMaxFileNum`, `bDcfAllowFreeDirChar` +3 | `AppMediaGetHandle`, `AppDcfGetHandle`, `DcfGetRootHandle`, `memset`, `AppDcfGetRootName` +7 | `AppGetParamLong`, `AppDcfCreateFile`, `FileOperation`, `MediaMount` |
| `8018466c` | `AppDcfCreateFile` | 1840 | Testi: `AppDcfCreateNewFile begin`, `AppDcfCreateNewFile  after ApsDcfGetCurrFile`, `AppDcfCreateFile uwNewFileNum=%d` +12. Dati: `uwAppMaxFileNum`, `uwAppMaxDirNum`, `bDcfAllowFreeDirChar` +5 | `AppMediaGetCurrentIdFunc`, `AppMediaGetCurrentHandleEx`, `AppDcfGetHandle`, `DcfGetRootHandle`, `AppDcfGetRootName` +28 | `EditImageSave`, `EditImageSaveThm`, `DirectAviFileCreate`, `BrowseAudioRecordMain`, `StillSaveDataBlockOpen` +12 |
| `80184d9c` | `AppDcfCheckSequence` | 860 | Testi: `AppDcfCheckSequence: called Dir:%d File%d Seq%d`, `AppDcfCheckSequence: Finish Dir:%d File%d`, `AppDcfCheckSequence: mode TOP` +5. Dati: `uwAppMaxDirNum`, `uwAppMaxFileNum`, `uiAppDcfNumberingMode` +5 | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfGetRootHandle`, `DcfDebugPrint`, `DcfGetLast` +2 | `StillCaptureSequenceMain` |
| `801850f8` | `AppDcfMount` | 28 | Breve; unica chiamata a `ApsDcfMount` | `ApsDcfMount` | `MediaMount` |
| `80185114` | `AppDcfCreate` | 40 | Breve; unica chiamata a `ApsDcfCreate` | `ApsDcfCreate` | `MediaMount` |
| `8018513c` | `AppDcfDestroy` | 28 | Breve; unica chiamata a `ApsDcfDestroy` | `ApsDcfDestroy` | — |
| `80185158` | `AppDcfGetCurrPath` | 40 | Breve; unica chiamata a `ApsDcfGetCurrPath` | `ApsDcfGetCurrPath` | `AppGetParamLong`, `AppGetParamArray`, `FileOperation`, `AppDpofGetFilePath`, `PtpDbAddObject` +1 |
| `80185180` | `AppDcfGetCurrDirIndex` | 284 |  | `AppDcfGetHandle`, `ApsDcfGetCurrPath`, `DcfGetInfo`, `DcfGetRootHandle`, `DcfGetFirst` +1 | `I43_GetCurrentImageIndices` |
| `8018529c` | `AppDcfGetCurrFileIndex` | 408 |  | `AppDcfGetHandle`, `ApsDcfGetCurrPath`, `DcfGetInfo`, `DcfGetFirst`, `strcmp` | `I43_GetCurrentImageIndices` |
| `80185434` | `AppDcfGetDirAttr` | 616 | Testi: `No directory found with free chars - %s`, `Dir %u%s has no files.`. Dati: `_o_init` | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfGetRootHandle`, `DcfGetFirst`, `DcfGetNext` +3 | `I43_GetDcfDirAttr` |
| `8018569c` | `AppDcfGetExtension` | 28 | Breve; unica chiamata a `ApsDcfGetExtension` | `ApsDcfGetExtension` | — |
| `801856b8` | `AppDcfGetFilePath` | 32 | Breve; unica chiamata a `ApsDcfGetFilePath` | `ApsDcfGetFilePath` | `IndexDrawObject`, `DirectImageOpen`, `FileOperation`, `GetObjectPath`, `AppMediaGetFilePath` +18 |
| `801856d8` | `AppDcfUpdateLastObject` | 8 | Breve; unica chiamata a `ApsDcfUpdateLastObject` | `ApsDcfUpdateLastObject` | `FileOperation`, `MediaMount`, `ClipWriterPreCapture`, `ApsMultiSaveDeleteFile` |
| `801856e0` | `AppDcfGetPosition` | 8 | Breve; unica chiamata a `ApsDcfGetPosition` | `ApsDcfGetPosition` | — |
| `801856e8` | `AppDcfRemoveDirectory` | 8 | Breve; unica chiamata a `ApsDcfRemoveDirectory` | `ApsDcfRemoveDirectory` | — |
| `801856f0` | `AppDcfSeek` | 28 | Breve; unica chiamata a `ApsDcfSeek` | `ApsDcfSeek` | `AppFoSetLockStatusAll`, `FileOperation`, `AppSetCurrentObject`, `AppDpofGetFilePath`, `PtpDbSetProtected` +3 |
| `8018570c` | `AppDcfWaitWindowCreated` | 28 | Breve; unica chiamata a `ApsDcfWaitForWindowCreation` | `ApsDcfWaitForWindowCreation` | `MediaMount` |
| `80185728` | `AppDcfCreateNewDirNumber` | 304 | Testi: `\DCIM`, `Folder creation failed`, `The folder is already present!` +1. Dati: `chAppDirFreeChars` | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfGetRootHandle`, `AppMediaGetCurrentHandle`, `_fx_directory_create` +4 | `DirectDcfDirectoryCreate` |
| `80185858` | `AppDcfSetLockStatusAllinDirNumber` | 228 |  | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfGetRootHandle`, `DcfGetFirst`, `DcfLockAll` +1 | `DirectDcfSetLockStatusAllinDirNumber` |
| `8018593c` | `AppDcfDeleteAllinDirNumber` | 256 | Testi: `AppDcfDeleteAllinDirNumber DcfDeleteAll failed`, `AppDcfDeleteAllinDirNumber hNewDir == NULL` | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfGetRootHandle`, `DcfGetFirst`, `DcfDeleteAll` +4 | `DirectDcfDeleteAllinDirNumber` |

## Tra Zcam/Commands/AppDcf.c e Zcam/Services/DirectMovie/ApsAvAudio.c

4 funzioni, da `80185a3c` a `80185b74`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80185a3c` | `IsAvAudioPlaying` | 12 | Restituisce `bAvAudioPlaying` | — | `AvAudioDecodeBuffer`, `ThreadAvAudioPlayDecoder`, `ThreadAvAudioPlayDecoderToDram`, `AvAudioPlayReader` |
| `80185a48` | `AvAudioPlaying` | 12 | Imposta `bAvAudioPlaying` | — | `AvAudioPlayOnError`, `ThreadAvAudioPlayDecoder`, `ThreadAvAudioPlayDecoderToDram`, `AvAudioPlayReader` |
| `80185a54` | `AvAudioDecodeBuffer` | 288 | Chiama tramite puntatore | `IsAvAudioPlaying`, `AvGetCodecDecodeAudioFn` | `ThreadAvAudioPlayDecoder`, `ThreadAvAudioPlayDecoderToDram` |
| `80185b74` | `AvAudioPlayOnError` | 128 | Testi: `AV AUDIO ERROR: %s`. Dati: `_libc_data` | `fprintf`, `AvAudioPlaying`, `_tx_queue_send`, `_tx_event_flags_set` | `ThreadAvAudioPlayDecoder` |

## Audio in riproduzione

1 funzioni, da `80186afc` a `80186afc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80186afc` | `BrowseAudioInit` | 8 | Vuota: non fa nulla | — | `BrowseOnActive` |

## Zcam/Servers/Browse/Audio/Audio.c

4 funzioni, da `80186b04` a `80186f90`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80186b04` | `BrowseAudioPlayMain` | 360 |  | `PoolCallocEx`, `AppMediaGetCurrentHandle`, `AppMediaGetCurrentIdFunc`, `AppGetCurrentObject`, `ApsDcfGetFilePath` +5 | via puntatore: `BrowseAudioStart` |
| `80186c6c` | `BrowseAudioRecordMain` | 620 | Dati: `uiAppDcfNumberingMode` | `AppMediaGetCurrentHandle`, `PoolFreeEx`, `AppMediaGetCurrentIdFunc`, `AppGetCurrentObject`, `ApsDcfGetFilePath` +9 | via puntatore: `BrowseAudioStart` |
| `80186ed8` | `BrowseAudioPlayAvAudio` | 184 | Dati: `pfApsAvAudioPlay` | `PoolFreeEx`, `HostPostMessage`, `AppResourceGetPath` | via puntatore: `BrowseAudioStart` |
| `80186f90` | `BrowseAudioStart` | 412 | Testi: `BrowseAudioStart`, `Browse Audio` | `Printf_B`, `PoolAllocEx`, `OsThreadCreateEx`, `strlen`, `memcpy` +1 | `BrowseOnAudio`, `BrowseAudioDumpMain`, `PlayRecord` |

## Tra Zcam/Servers/Browse/Audio/Audio.c e Zcam/Algorithms/Ae/Ae.c

17 funzioni, da `8018712c` a `801879c8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8018712c` | `BrowseAudioEnd` | 8 | Vuota: non fa nulla | — | `BrowseOnActive` |
| `80187134` | `BrowseAudioSeek` | 8 | Breve; unica chiamata a `ApsWavSetSeekOffset` | `ApsWavSetSeekOffset` | `BrowseOnAudio` |
| `8018713c` | `BrowseAudioDumpMain` | 12 | Breve; unica chiamata a `BrowseAudioStart` | `BrowseAudioStart` | via puntatore: `BrowseAudioDumpInit` |
| `80187148` | `BrowseAudioDumpInit` | 52 |  | `AudioSetAttribute` | `AppSetParamLong` |
| `8018717c` | `StillAwb1Main` | 196 | Testi: `Awb1 process terminating !!!`. Dati: `bAaaAbort`, `txAaaEvents` | `Awb1PreviewOpen`, `StatisticsGetNextType`, `Awb1PreviewProcess`, `Awb1PreviewClose`, `_tx_event_flags_set` +1 | via puntatore: `StillAaaStart` |
| `80187240` | `StillAfMain` | 188 | Testi: `Af process terminating !!!`. Dati: `bAaaAbort`, `txAaaEvents` | `AfStatPreviewOpen`, `StatisticsGetNextType`, `AfStatPreviewProcess`, `AfStatPreviewClose`, `_tx_event_flags_set` +1 | via puntatore: `StillAaaStart` |
| `801872fc` | `StillHistMain` | 188 | Testi: `Histogram process terminating !!!`. Dati: `bAaaAbort`, `txAaaEvents` | `HistStatPreviewOpen`, `StatisticsGetNextType`, `HistStatProcessFrame`, `HistStatPreviewClose`, `_tx_event_flags_set` +1 | via puntatore: `StillAaaStart` |
| `801873b8` | `StillAaaStart` | 392 | Testi: `AaaEvents`, `Aaa`, `AaaAwb` +3. Dati: `txAaaEvents`, `uiStillAaaState`, `bAaaActive` +2 | `SensorGetCaps`, `_tx_event_flags_create`, `OsThreadCreateEx` | `StillOnActive` |
| `80187540` | `StillAaaStop` | 20 | Dati: `bAaaAbort` | — | `StillOnModeEnd` |
| `80187554` | `StillAaaWaitForTermination` | 164 | Dati: `bAaaActive`, `txAaaEvents` | `SensorGetCaps`, `_tx_event_flags_get`, `_tx_event_flags_delete`, `ApsPipePost` | `StillOnModeEnd` |
| `801875f8` | `HandleAwbStatisticsFrame` | 240 | Testi: `Point calibrated to: R%d Gr%d B%d Gb%d`. Dati: `bAwbCalibration` | `AwbPreviewProcess`, `AwbIsEnabled`, `AppCheckBootEvent`, `StillOnSetWbScalers`, `Printf_B` +1 | `StillAwbMain`, `StillAaaMain` |
| `801876e8` | `StillAwbMain` | 176 | Testi: `Awb process terminating !!!`. Dati: `bAaaAbort`, `txAaaEvents` | `AwbPreviewOpen`, `StatisticsGetNextType`, `HandleAwbStatisticsFrame`, `AwbPreviewClose`, `_tx_event_flags_set` +1 | via puntatore: `StillAaaStart` |
| `80187798` | `StillAaaMain` | 340 | Testi: `AAA process terminating !!!`. Dati: `bAaaAbort`, `txAaaEvents` | `AePreviewOpen`, `StatisticsGetNextType`, `AfStatPreviewProcess`, `AePreviewClose`, `_tx_event_flags_set` +6 | via puntatore: `StillAaaStart` |
| `801878ec` | `Init` | 188 | Dati: `sInputDevicePwrState`, `sInputDeviceCtrlPwrState`, `uiInputDeviceCount` +1 | — | in tabella: `sInputDeviceCtrlPwrState` |
| `801879a8` | `Read` | 20 |  | — | in tabella: `sInputDeviceCtrlPwrState` |
| `801879bc` | `SendMessage` | 12 | Breve; unica chiamata a `HostPostMessage` | `HostPostMessage` | in tabella: `sInputDeviceCtrlPwrState` |
| `801879c8` | `StartRepeat` | 8 | Restituisce sempre 0 | — | in tabella: `sInputDeviceCtrlPwrState` |

## Zcam/Algorithms/Ae/Ae.c

6 funzioni, da `801879d0` a `80188138`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801879d0` | `AeInit` | 684 | Testi: `A:\AE.BIN`. Dati: `sAe`, `sAeTables` | `HceGetResourceTable`, `AppResourceRead`, `StatisticsRegisterProcessFuncCapture`, `memcpy`, `PoolAllocEx` | `StillOnInit` |
| `80187c7c` | `AePreviewOpen` | 320 | Dati: `sAe`, `bAeCollectRgb`, `bFirstAeFrame` +7 | `PoolAllocEx`, `StatisticsOpen` | `StillAaaMain`, `Statistics` |
| `80187dbc` | `AeGetAeMode` | 12 | Restituisce `sAe` | — | `StillAaaMain`, `AePreviewProcess`, `Statistics` |
| `80187dc8` | `AeInitGetSampleLines` | 20 | Dati: `uiAeLinesTotal`, `uiAeLinesReady` | — | `AePreviewProcess`, `AeCaptureProcessFrame` |
| `80187ddc` | `AePreviewProcess` | 860 | Testi: `skip exp: %d %d %d %d`, `AE aborted`, `e - %d (%d) (%d%c)`. Dati: `bStatDebug`, `sAe`, `bFirstAeFrame` +8 | `SensorGetAeMode`, `SensorGetCurrentFrame`, `Printf_B`, `AeProcessFrame`, `AeGetAeMode` +5 | `StillAaaMain`, `Statistics` |
| `80188138` | `AePreviewClose` | 104 | Dati: `hAeStat`, `puiAeSumGrid`, `puwAeCountGrid` | `GetAeStatisticsMutex`, `StatisticsClose`, `PutAeStatisticsMutex`, `PoolFreeEx` | `StillAaaMain`, `Statistics` |

## Tra Zcam/Algorithms/Ae/Ae.c e Zcam/Commands/AppIndex.c

16 funzioni, da `801881a0` a `80188494`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801881a0` | `AeConfigAeParams` | 24 | Dati: `sAe` | — | `StillOnSetAeParams` |
| `801881b8` | `AeSetPreviewExpLimit` | 44 | Dati: `sAe` | — | `StillOnSetExposureLimits` |
| `801881e4` | `AeSetCaptureExpLimit` | 76 | Dati: `sAe` | — | `StillOnSetExposureLimits` |
| `80188230` | `AeGetWall` | 12 | Restituisce `uiAeWall` | — | `StillOnGetWall` |
| `8018823c` | `AeGetEvStep` | 12 | Restituisce `wAeEvStep` | — | `StillOnGetEvStep` |
| `80188248` | `AeSetExpDeviation` | 12 | Imposta `sAe+0x18` | — | `StillOnSetExposureDeviation` |
| `80188254` | `AeSetAeMode` | 12 | Imposta `sAe` | — | `StillOnSetAeMode` |
| `80188260` | `AeSetAgcMode` | 12 | Imposta `sAe+0xa` | — | `StillOnSetAgcMode` |
| `8018826c` | `AeGetAgcMode` | 12 | Restituisce `sAe+0xa` | — | `StillAaaMain`, `StillOnSetExposure`, `Statistics` |
| `80188278` | `AeGetLumaHistogram` | 116 | Dati: `uwAeHistogram` | — | `StillOnGetHistogram` |
| `801882ec` | `AeSetStrobeMode` | 12 | Imposta `sAe+0x2e` | — | `StillOnSetStrobeMode` |
| `801882f8` | `AeSetCollectRgb` | 12 | Imposta `bAeCollectRgb` | — | `AppSetParamLong` |
| `80188304` | `AeGetSampleLine` | 292 | Testi: `AE aborted`. Dati: `uiAeLinesReady`, `hAeStat`, `uiAeLinesTotal` | `StatisticsRead`, `StatisticsGetCaps`, `SensorClearEvent`, `Printf_B` | — |
| `80188428` | `AeCaptureProcessFrame` | 60 |  | `AeInitGetSampleLines`, `AeOpenProcessFrameCapture` | via puntatore: `AeInit` |
| `80188464` | `AppIndexShift` | 48 | Breve; unica chiamata a `ApsPipePost` | `ApsPipePost` | `I43_ThumbnailShiftUp`, `I43_ThumbnailShiftDown`, `OnThumbnailShiftUp`, `OnThumbnailShiftDown` |
| `80188494` | `AppIndexGetFirst` | 24 | Breve; unica chiamata a `ApsPipeSend` | `ApsPipeSend` | `I43_GetFirstThumbnail`, `OnGetFirstThumbnail` |

## Zcam/Commands/AppIndex.c

1 funzioni, da `801884ac` a `801884ac`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801884ac` | `AppIndexConfig` | 140 |  | `PoolAllocEx`, `ApsPipeSend` | `I43_ConfigThumbnail`, `OnConfigThumbnail` |

## Tra Zcam/Commands/AppIndex.c e Zcam/Api/ApiMedia.c

26 funzioni, da `80188538` a `80188c08`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80188538` | `I43_SetDisplayMode` | 32 | Breve; unica chiamata a `AppLayerShow` | `AppLayerShow` | `HCE_SetDisplayMode`, `S_ControlLcdon`, `InitPreBootProc2`, `HCE_ChangeHCEMode`, `UI_PB_Draft_Select` |
| `80188558` | `I43_SetVideoFormat` | 36 | Breve; unica chiamata a `AppSelectDisplay` | `AppSelectDisplay` | `InitPreBootProc2`, `MonitorPowerKillall`, `MonitorDlcd`, `MonitorNtsc`, `MonitorPal` +5 |
| `8018857c` | `I43_SetDisplayOsd` | 36 | Breve; unica chiamata a `AppSelectDisplayOsd` | `AppSelectDisplayOsd` | — |
| `801885a0` | `I43_SetVideoStd` | 108 |  | `AppSelectDisplay` | `InitPreBootProc2`, `MonitorNtsc`, `MonitorPal`, `Init_HmCreate`, `Display_SetVideoFormat` +1 |
| `8018860c` | `I43_DisplayConnect` | 28 | Breve; unica chiamata a `AppDisplayConnect` | `AppDisplayConnect` | — |
| `80188628` | `I43_PlaybackZoom` | 44 | Breve; unica chiamata a `AppPlaybackZoom` | `AppPlaybackZoom` | `ImageDZoom_Out`, `refresh_zoom` |
| `80188654` | `I43_DisplayWindow` | 56 |  | `AppDisplayWindow` | `SetDisplayWindow`, `ChangeSizeAtDriveMode`, `ViewImage_DrawScreen`, `Animation_Move`, `PB_set_display_window` +1 |
| `8018868c` | `I43_TuneDisplay` | 40 | Breve; unica chiamata a `AppTuneDisplay` | `AppTuneDisplay` | `InitPreBootProc2`, `Init_HmCreate`, `Display_SetVideoFormat`, `SetVideoOut` |
| `801886b4` | `I43_GetDramImgParams` | 48 | Breve; unica chiamata a `AppGetDramImgParams` | `AppGetDramImgParams` | `DCM_Color_Extract`, `Set_SlideshowMode`, `ImageDisplay_GetData`, `SetIMG_ToUSP`, `Image_GetYData` +1 |
| `801886e4` | `I43_DisplayAction` | 164 | Chiama tramite puntatore | `AppOsdEstimateDisplayWindow`, `AppOsdCommit`, `DisplayResourceLock`, `DisplayResourceUnlock`, `AppOsdCleanup` | — |
| `80188788` | `I43_ConfigVideoOutput` | 32 | Breve; unica chiamata a `AppConfigVideoOuput` | `AppConfigVideoOuput` | — |
| `801887a8` | `I43_DisplaySetAttr` | 40 | Breve; unica chiamata a `AppDisplaySetAttr` | `AppDisplaySetAttr` | — |
| `801887d0` | `I43_DisplayGetAttr` | 40 | Breve; unica chiamata a `AppDisplayGetAttr` | `AppDisplayGetAttr` | — |
| `801887f8` | `I43_ConfigThumbnail` | 96 |  | `AppIndexConfig` | `HCE_ThumbnailsConstructor` |
| `80188858` | `I43_ThumbnailShiftUp` | 32 | Breve; unica chiamata a `AppIndexShift` | `AppIndexShift` | `ctrl_speedy_shift` |
| `80188878` | `I43_ThumbnailShiftDown` | 36 | Breve; unica chiamata a `AppIndexShift` | `AppIndexShift` | `ctrl_speedy_shift` |
| `8018889c` | `I43_GetFirstThumbnail` | 44 | Breve; unica chiamata a `AppIndexGetFirst` | `AppIndexGetFirst` | `ctrl_speedy_shift`, `HCE_ThumbnailsConstructor`, `restore_thumbnail` |
| `801888c8` | `I43_SetDCFFreeChars` | 40 | Breve; unica chiamata a `AppDcfSetFreeChars` | `AppDcfSetFreeChars` | `DCF_Init` |
| `801888f0` | `I43_SetDCFSearchChars` | 40 | Breve; unica chiamata a `AppDcfSetSearchChars` | `AppDcfSetSearchChars` | — |
| `80188918` | `I43_SetNextDCFKey` | 68 | Testi: `I43_SetNextDCFKey` | `AppDcfSetNextKey`, `Printf_B` | `Cmd_Set`, `DCF_RecalculateDCFKey` |
| `8018895c` | `I43_GetDCFInfo` | 72 | Testi: `I43_GetDCFInfo` | `AppDcfGetObjectInfo`, `Printf_B` | `AudioPlayerThr`, `DCM_InsertFile`, `ViewImage_DrawScreen`, `ImageEdit_Save`, `PB_CopyFile` +31 |
| `801889a4` | `I43_GetStorageMediaStatus` | 184 | Testi: `I43_GetStorageMediaStatus - %d` | `AppMediaGetStatus`, `Printf_B` | — |
| `80188a5c` | `I43_GetStorageMediaStatusEx` | 172 | Testi: `I43_GetStorageMediaStatusEx - %d` | `AppMediaGetStatus`, `Printf_B` | `LogFile_Type_Format`, `PM_CheckMCPError`, `DCMSync::selectCluster(DCM_LIST)`, `GetMediaStatus_forCapture`, `GetMediaStatus` |
| `80188b08` | `I43_GetStorageOtherMediaStatus` | 124 | Testi: `I43_GetStorageOtherMediaStatus - %d` | `AppOtherMediaGetStatus`, `Printf_B` | `Recycle_DeleteFile` |
| `80188b84` | `I43_GetStorageMediaGeometry` | 132 |  | `AppMediaGetGeometry` | — |
| `80188c08` | `I43_GetStorageMediaGeometryEx` | 64 |  | `AppMediaGetGeometry` | `InitDeviceStores`, `GetStorageInfo`, `GetAvailableShot` |

## Zcam/Api/ApiMedia.c

15 funzioni, da `80188c48` a `80189210`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80188c48` | `I43_GetFileAttributes` | 228 | Testi: `I43_GetFileAttributes - OK`. Dati: `bUseOptimizedFileAttributesAccess` | `AppMediaGetFilePath`, `AppMediaGetCurrentIdFunc`, `AppFileGetAttributes`, `Printf_B` | `PB_CopyFile`, `Restoration`, `Recycle_DeleteFile`, `control_avi`, `IsCardAvailable` |
| `80188d2c` | `I43_GetFileAttributesEx` | 244 | Testi: `I43_GetFileAttributes - OK`. Dati: `bUseOptimizedFileAttributesAccess` | `AppMediaGetFilePath`, `AppMediaGetCurrentIdFunc`, `AppFileGetAttributes`, `strcpy`, `Printf_B` | `DateSort_GetFileDate`, `Get_ImagePath`, `Get_ImageDate` |
| `80188e20` | `I43_FileOperation` | 120 | Testi: `I43_FileOperation FAIL - 0x%x` | `AppFileOperation`, `Printf_B` | `FileOp`, `MonitorFoDeleteAll`, `PB_CopyFile`, `delete_single`, `Delete_AllImage` +5 |
| `80188e98` | `I43_FileListOperation` | 220 | Testi: `I43_FileListOperation  %d %d`, `I43_FileListOperation FAIL - 0x%x` | `Printf_B`, `AppFileListOperation` | — |
| `80188f74` | `I43_GetFirstFileAttribute` | 140 | Testi: `I43_GetFirstFileAttribute - OK` | `AppMediaGetCurrentIdFunc`, `AppFileGetAttributes`, `Printf_B` | — |
| `80189000` | `I43_GetNextFileAttribute` | 140 | Testi: `I43_GetNextFileAttribute - OK` | `AppMediaGetCurrentIdFunc`, `AppFileGetAttributes`, `Printf_B` | — |
| `8018908c` | `I43_MountStorageMedia` | 56 |  | `AppMediaMount` | `OIS_DownloadFW`, `Mount_P2`, `PM_CheckMCPError`, `Sub_Cmd_Delete_AllImage_ForBurnIn`, `Cmd_DataCopy` +15 |
| `801890c4` | `I43_MountStorageMediaEx` | 56 |  | `AppMediaMount` | `MonitorMountX`, `Card_Mount` |
| `801890fc` | `I43_DisMountStorageMedia` | 48 | Testi: `I43_DisMountStorageMedia` | `AppMediaDismount`, `Printf_B` | `HcePtpMediaRemountRequest` |
| `8018912c` | `I43_FormatStorageMedia` | 64 | Testi: `I43_FormatStorageMedia %d` | `AppMediaFormat`, `Printf_B` | `MonitorFormat`, `IsAbleToCopy`, `PM_CheckMCPError`, `TM_MainFCTFormatResidentMem`, `TM_FormatExtMedia` +3 |
| `8018916c` | `I43_MediaRefresh` | 40 | Breve; unica chiamata a `AppMediaRefresh` | `AppMediaRefresh` | — |
| `80189194` | `I43_RegisterMedia` | 40 | Breve; unica chiamata a `AppMediaRegister` | `AppMediaRegister` | — |
| `801891bc` | `I43_RegisterResourceMedia` | 44 | Testi: `I43_RegisterResourceMedia` | `AppResourceMediaRegister`, `Printf_B` | — |
| `801891e8` | `I43_UpgradeFlashFromCard` | 40 | Breve; unica chiamata a `AppUpgradeFlashFromCard` | `AppUpgradeFlashFromCard` | `TM_MainFCTUpgradeFirmware`, `FirmwareUpgrade`, `FirmwareUpgradeStandard` |
| `80189210` | `I43_GetDcfDatabaseInfo` | 216 | Testi: `I43_GetDcfDatabaseInfo - %d` | `AppGetDcfDatabaseInfo`, `Printf_B`, `PoolAllocEx`, `memcpy`, `PoolFreeEx` | `DCMSync::SyncFolder()` |

## Tra Zcam/Api/ApiMedia.c e Zcam/Commands/AppFo.c

2 funzioni, da `801892e8` a `80189314`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801892e8` | `I43_SetMediaAttr` | 44 | Breve; unica chiamata a `AppSetMediaAttr` | `AppSetMediaAttr` | — |
| `80189314` | `I43_GetMediaAttr` | 44 | Breve; unica chiamata a `AppGetMediaAttr` | `AppGetMediaAttr` | `MonitorMediaID`, `MonitorMediaType`, `MonitorMediaWP`, `MonitorMediaST` |

## Zcam/Commands/AppFo.c

10 funzioni, da `80189340` a `8018ac1c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80189340` | `AppFoSetLockStatusAll` | 88 |  | `ApsDcfSetLockStatusAll`, `AppMediaGetCurrentIdFunc`, `AppDcfSeek` | `FileOperation` |
| `80189398` | `AppFoDirErase` | 244 | Testi: `Content removed successfully`, `Content removed error` | `AppMediaGetCurrentHandle`, `_fx_directory_default_get`, `ApsDcfGetPathByName`, `_fx_directory_delete`, `ApsDcfRemoveAllFromDirectory` +3 | `FileOperation` |
| `8018948c` | `AppFoFileErase` | 620 | Dati: `bFoDcfDeleteEmptyDirectory` | `AppDcfGetCurrentHandle`, `AppMediaGetCurrentHandle`, `PoolAllocEx`, `DcfMakePath`, `DcfGetInfo` +7 | `FileOperation`, `ClipWriterPreCapture`, `ApsMultiSaveDeleteFile` |
| `801896f8` | `AppFoFileCopy` | 2864 | Dati: `uwAppMaxFileNum`, `uwAppMaxDirNum`, `uiMaxNumberFilesInFolder` +6 | `AppMediaGetCurrentIdFunc`, `AppMediaGetCurrentHandle`, `AppDcfGetCurrentHandle`, `DcfGetRootHandle`, `PoolCallocEx` +27 | `FileOperation` |
| `8018a228` | `FileOperation` | 2088 | Testi: `%03d%.5s`. Dati: `bAsyncFileOper`, `bAppMaxDirNumForced`, `uwAppMaxDirNum` +4 | `AppMediaGetCurrentIdFunc`, `AppMediaGetCurrentHandle`, `AppDcfGetCurrentHandle`, `AppDcfGetRootName`, `_fx_directory_create` +34 | `AsyncFileOperation`, `AppFileOperation` |
| `8018aa50` | `FileListOperation` | 276 | Testi: `List operations with directories is not supporte…` | `AppMediaGetCurrentHandle`, `AppDcfGetRootName`, `_fx_directory_create`, `_fx_media_flush`, `Printf_B` +2 | `AsyncFileListOperation`, `AppFileListOperation` |
| `8018ab64` | `AsyncFileOperation` | 8 | Breve; unica chiamata a `FileOperation` | `FileOperation` | via puntatore: `AppFileOperation` |
| `8018ab6c` | `AppFileOperation` | 104 | Testi: `FileOperation`. Dati: `bAsyncFileOper` | `FileOperation`, `OsThreadCreateEx` | `I43_FileOperation`, `OnFileOperation` |
| `8018abd4` | `AsyncFileListOperation` | 72 |  | `FileListOperation`, `PoolFreeEx` | via puntatore: `AppFileListOperation` |
| `8018ac1c` | `AppFileListOperation` | 248 | Testi: `FileListOperation`. Dati: `bAsyncFileOper` | `FileListOperation`, `PoolCallocEx`, `OsThreadCreateEx` | `I43_FileListOperation` |

## Tra Zcam/Commands/AppFo.c e Zcam/Commands/AppGraphic.c

10 funzioni, da `8018ad14` a `8018b5d4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8018ad14` | `AppWbSetMode` | 48 | Breve; unica chiamata a `ApsPipeSend` | `ApsPipeSend` | `I43_SetWBMode`, `MonitorSetAwbMode`, `OnSetWbMode` |
| `8018ad44` | `AppWbSetValues` | 80 |  | `ApsPipeSend` | `I43_SetWBValues`, `I43_SetWBValuesEx`, `MonitorSetWbScalers`, `OnSetWbValues` |
| `8018ad94` | `AppSetAwbCtc` | 48 | Breve; unica chiamata a `ApsPipeSend` | `ApsPipeSend` | `I43_SetAWBCTC`, `OnSetAwbCtc` |
| `8018adc4` | `AppSetAwbCtLut` | 52 |  | `ApsPipeSend` | `I43_LoadAwbCtLut`, `OnLoadAwbCtLut` |
| `8018adf8` | `AppSetAwbWeightLuts` | 64 |  | `AwbSetDLut`, `AwbSetYLut` | `I43_SetAWBWeightLUTs`, `OnSetAwbWeightLuts` |
| `8018ae38` | `AppGetWhiteBalance` | 108 |  | `ApsPipeSend` | `I43_GetWBValues`, `MonitorGetWbScalers`, `StillMpeg4Main`, `OnGetWhiteBalance` |
| `8018aea4` | `StillCalibrationStart` | 76 | Testi: `Calibration` | `OsThreadCreateEx` | `StillStartMode` |
| `8018aef0` | `StillCalibrationHandler` | 304 |  | `LscCalib`, `DpcCalib`, `CaptureGetCaps`, `SensorGetExposure`, `SensorGetGain` +2 | `StillCalibrationMain` |
| `8018b020` | `StillCalibrationMain` | 1460 | Testi: `TEST_MASK_SENSOR_AVERAGE not support on C10`, `&sFrame: %d %d %d %d %d %d 0x%X`. Dati: `sStillRawFrame`, `uiStillFlip`, `sGetImage` +6 | `CaptureGetCaps`, `SensorGetCaps`, `StatisticsSetRequest`, `HostPostMessage`, `AppSetStatusMode` +25 | via puntatore: `StillCalibrationStart` |
| `8018b5d4` | `AppGrDecodeFileType` | 288 | Chiama tramite puntatore | — | `AppGrLoadImageFile`, `AppGrDrawFileEx`, `AppGrQuasiLoadFile` |

## Zcam/Commands/AppGraphic.c

16 funzioni, da `8018b6f4` a `8018c834`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8018b6f4` | `AppGrLoadImageFile` | 280 | Dati: `byTotalLoadImageID` | `AppGrDecodeFileType`, `ApsLoadObject`, `PoolFreeEx` | `I43_PreLoadFile`, `DirectPreLoadFile`, `DirectPreLoadFileEx` |
| `8018b80c` | `AppGrDrawImageID` | 188 | Dati: `psLoadImageBuff`, `byTotalLoadImageID`, `hdcAppGr` | `GdiDrawJpeg` | `I43_PreLoadDraw`, `I43_PreLoadDrawEx` |
| `8018b8c8` | `AppGrDrawAlpha` | 976 |  | `GdiGetJpegDrawOffset`, `GdiMapAllPoints`, `GdiMapVirtualCoord`, `GdiScaleByInvisibleFrame`, `GdiGetDrawFileKeepAspectRatio` +4 | `AppGrDrawFileEx` |
| `8018bc98` | `AppGrIDConfig` | 368 | Dati: `byTotalLoadImageID`, `psLoadImageBuff` | `PoolFreeEx`, `PoolCallocEx` | `I43_PreLoadConfig`, `DirectPreLoadConfig`, `DirectPreLoadConfigEx` |
| `8018be08` | `AppGrDrawFileEx` | 624 | Dati: `uwGrFlipUd`, `hdcAppGr` | `AppGrDecodeFileType`, `ApsLoadObject`, `GdiDrawJpeg`, `PoolFreeEx`, `ApsFlipFrameBuffer` +3 | `I43_DrawFileEx`, `AppGrDrawFile` |
| `8018c078` | `AppGrDrawFile` | 60 |  | `AppGrDrawFileEx` | `I43_DrawFile`, `OnDrawFile` |
| `8018c0b4` | `AppGrDrawShape` | 368 | Dati: `hdcAppGr` | `GdiDrawFilledRoundFrame`, `GdiGetBrushColor`, `GdiFillRect`, `GdiGetPenColor`, `GdiDrawFrame` +4 | `I43_DrawShape`, `OnDrawShape` |
| `8018c224` | `AppGrDrawGraphics` | 320 | Dati: `hdcAppGr`, `hdcAppOsd` | `GdiDrawLine`, `GdiGetBrushColor`, `GdiDrawPoly`, `GdiGetPenColor`, `GdiSetPixel` | `I43_DrawGraphics`, `I43_OsdDrawGraphics` |
| `8018c364` | `AppGrSetGdaEx` | 368 | Chiama tramite puntatore | `GdiSetJpegDrawOffset`, `GdiSetTextColor`, `GdiSetBrushColor`, `GdiSetTextSize`, `GdiSetBorder` +6 | `AppGrSetGda` |
| `8018c4d4` | `AppGrSetGda` | 212 | Dati: `hdcAppGr`, `sDcYuv`, `sDcYuv4` | `AppGrSetGdaEx` | `I43_SetGDA`, `OnSetGda` |
| `8018c5a8` | `AppGrDrawText` | 64 | Dati: `hdcAppGr` | `GdiTextOut` | `I43_DrawText`, `OnDrawText` |
| `8018c5e8` | `AppGrDrawTextId` | 72 | Dati: `hAppZst`, `hdcAppGr` | `GdiTextOutId` | `I43_DrawTextID`, `OnDrawTextId` |
| `8018c630` | `AppGrDrawYuvBuffer` | 72 | Dati: `hdcAppGr` | `GdiDrawJpeg` | `DirectDrawYuvBuffer` |
| `8018c678` | `AppGrQuasiLoadFile` | 140 |  | `AppGrDecodeFileType`, `ApsQuasiLoadObject` | `I43_QuasiLoadFile` |
| `8018c704` | `AppGrStringPreLoadConfig` | 304 | Dati: `byTotalStringPreloadId`, `phAppZst` | `GdiFreeZst`, `PoolFreeEx`, `PoolCallocEx` | `I43_StringPreLoadConfig` |
| `8018c834` | `AppGrPreLoadStringFile` | 332 | Dati: `byTotalStringPreloadId` | `PoolAllocEx`, `AppResourceGetPath`, `GdiLoadZstFile`, `PoolFreeEx`, `GdiSetPreloadStatus` +1 | `I43_StringPreLoadFile` |

## Tra Zcam/Commands/AppGraphic.c e Zcam/Services/File/ApsLoadObject.c

27 funzioni, da `8018c980` a `8018dac0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8018c980` | `AppGrUsePreLoadedString` | 160 | Dati: `phAppZst`, `byTotalStringPreloadId` | `GdiGetPreloadStatus`, `GdiFreeZst` | `I43_UsePreLoadedString` |
| `8018ca20` | `I43_CaptureAudioMessage` | 32 | Breve; unica chiamata a `AppAudioRecordMessage` | `AppAudioRecordMessage` | `AudioComm_RecordAudioMessage` |
| `8018ca40` | `I43_StopRecording` | 64 |  | `AppAudioStop` | `AuidoComm_RecordStop` |
| `8018ca80` | `I43_AudioConfig` | 44 | Breve; unica chiamata a `AppAudioConfig` | `AppAudioConfig` | — |
| `8018caac` | `I43_PlayAudioMessage` | 32 | Breve; unica chiamata a `AppAudioPlayMessage` | `AppAudioPlayMessage` | `AudioComm_PlayAudioMessage` |
| `8018cacc` | `I43_RecordPlayAudio` | 36 | Breve; unica chiamata a `AppRecordPlayAudio` | `AppRecordPlayAudio` | `AudioComm_RecordPlay` |
| `8018caf0` | `I43_Beep` | 36 | Breve; unica chiamata a `AppBeep` | `AppBeep` | `Af_DefocusWrite2E2PRom`, `AudioComm_Beep` |
| `8018cb14` | `I43_RecordPlayAudioByName` | 32 | Breve; unica chiamata a `AppRecordPlayAudio` | `AppRecordPlayAudio` | `AudioComm_PlayClip` |
| `8018cb34` | `I43_ConfigAudioAnnotation` | 40 | Breve; unica chiamata a `AppConfigureAudioAnnotation` | `AppConfigureAudioAnnotation` | — |
| `8018cb5c` | `I43_AudioAnnotationStop` | 32 | Breve; unica chiamata a `AppAudioAnnotationStop` | `AppAudioAnnotationStop` | — |
| `8018cb7c` | `I43_SelectAudioUnit` | 32 | Breve; unica chiamata a `AppSelectAudioUnit` | `AppSelectAudioUnit` | — |
| `8018cb9c` | `I43_GetCurrentAudioUnit` | 32 | Breve; unica chiamata a `AppGetCurrentAudioUnit` | `AppGetCurrentAudioUnit` | — |
| `8018cbbc` | `I43_ConfigAlc` | 32 | Breve; unica chiamata a `AppConfigAlc` | `AppConfigAlc` | — |
| `8018cbdc` | `I43_SetMemLocationPtr` | 112 | Testi: `I43_SetMemLocationPtr: wrong index %d`. Dati: `pbyApiMemPtrs`, `uiApiMemSizes` | `Printf_B` | `AeSetExifInfo`, `Image_SetByName`, `get_width`, `get_length`, `get_bitspersample` +81 |
| `8018cc4c` | `StillImageProcessSet` | 176 | Dati: `txStillImgMutex` | `_tx_mutex_get`, `_tx_mutex_put` | `StillPreviewStart`, `StillPreviewMain`, `StillOnActive`, `StillStreamMain` |
| `8018ccfc` | `StillSetImageProcessing` | 140 | Dati: `pvImageProcessing` | `PathSetImageProcessing` | `StillImgProcessUpdate` |
| `8018cd88` | `StillSetImageProcessingHq` | 156 | Dati: `pvIpuHqImageProcessing` | `PathSetImageProcessing` | `StillImgProcessUpdateHq` |
| `8018ce24` | `StillImgProcessUpdate` | 2096 | Dati: `txStillImgMutex`, `byStillLscMode`, `ulDisplayFlipConf` | `_tx_mutex_get`, `PathSetImageProcConf`, `SensorGetLsConf`, `SensorSetLsMode`, `_tx_mutex_put` +1 | `DirectConvertRawToYuv`, `StillPreviewMain`, `StillMpeg4ImgProcessUpdate`, `StillMpeg4Main`, `StillStreamMain` +2 |
| `8018d654` | `StillImgProcessUpdateHq` | 444 | Dati: `txStillImgMutex` | `_tx_mutex_get`, `PathImageProcessingEnable`, `_tx_mutex_put`, `StillSetImageProcessingHq` | `StillPreviewMain`, `StillMpeg4ImgProcessUpdate`, `StillMpeg4Main`, `StillStreamMain`, `StillCaptureImageProcessCreatePath` |
| `8018d810` | `StillImgProcessHqNrConvertFilterSize2Depth` | 112 | Dati: `uiIpuHqImageProcessingEnable` | — | `StillImgProcessHqNrMode`, `StillCaptureCreateExtraPools`, `StillCaptureCreateIQBuffers` |
| `8018d880` | `StillImgProcessHqNrMode` | 148 | Dati: `pvIpuHqImageProcessing`, `uiIpuHqImageProcessingEnable` | `StillImgProcessHqNrConvertFilterSize2De…` | `StillStreamMain`, `ApsMpegImgProcessHqNrMode`, `StillCaptureCreateIQBuffers`, `StillCaptureRawFromSensorEx`, `StillCaptureFrame` |
| `8018d914` | `StillImgProcessVBUpdate` | 8 | Restituisce sempre 1 | — | `StillPreviewMain`, `StillImageTuneIpuC10`, `StillCaptureImageProcessCreatePath` |
| `8018d91c` | `StillGetImgProcessHqEnable` | 268 | Dati: `uiIpuHqImageProcessingEnable` | — | `ApsMpegImgProcessHqEnable` |
| `8018da28` | `AppGpioXlGrabInitial` | 112 | Dati: `ulXlGpioInitial` | `GpioGroupGet` | in tabella: `sSectionInit` |
| `8018da98` | `AppGpioXlGetInitial` | 12 | Restituisce `ulXlGpioInitial` | — | `AppGetParamLong` |
| `8018daa4` | `AppGpioWakeupEnable` | 28 | Breve; unica chiamata a `GpioPowerOnEnable` | `GpioPowerOnEnable` | — |
| `8018dac0` | `AppGpioThresholdConfig` | 28 | Breve; unica chiamata a `GpioThresholdConfig` | `GpioThresholdConfig` | `I43_ConfigGpioThreshold` |

## Zcam/Services/File/ApsLoadObject.c

5 funzioni, da `8018dadc` a `8018e4ec`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8018dadc` | `GetObjectPath` | 316 | Testi: `specified file type doesn't match file extension…` | `AppMediaGetCurrentHandle`, `AppMediaGetCurrentIdFunc`, `AppDcfGetFilePath`, `AppDcfGetFileType`, `Printf_B` +1 | `ApsLoadObject`, `ApsQuasiLoadObject` |
| `8018dc18` | `LoadAvi` | 312 |  | `ApsAviLoad`, `BrowseGetMjpegDecodeFlags`, `ApsJpegDecode`, `PoolFreeEx` | `ApsLoadObject`, `ApsQuasiLoadObject` |
| `8018dd50` | `ApsProcessJpeg` | 1104 | Dati: `uwImagePrescaleThresh`, `bCheckExifOrientation`, `byImageOrientation` | `ApsJpegDecode`, `PoolFreeEx`, `PathCreate`, `PathScaleBest`, `PathDestroy` +3 | `LoadJpeg`, `ApsLoadObject` |
| `8018e1a0` | `LoadJpeg` | 844 | Chiama tramite puntatore | `ApsJpegLoad`, `ApsSwJpegDecodeFnGet`, `ApsProcessJpeg`, `memset`, `PoolAllocEx` +6 | `ApsLoadObject`, `ApsQuasiLoadObject` |
| `8018e4ec` | `ApsLoadObject` | 672 | Testi: `Image format unknown`, `Loading PNG failed`. Dati: `sDcYuv` | `GetObjectPath`, `Printf_B`, `GdiLoadPngEx`, `GdiBitmapToImage`, `PoolFreeEx` +5 | `DrcProcessImageOld`, `ApsPastePhotoFrameOnImage`, `IndexDrawObject`, `DirectImageOpen2`, `AppGrLoadImageFile` +3 |

## Tra Zcam/Services/File/ApsLoadObject.c e Zcam/Services/Ip/ApsDefPix.c

5 funzioni, da `8018e78c` a `8018e994`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8018e78c` | `ApsQuasiLoadObject` | 300 |  | `GetObjectPath`, `ApsAvGetFirstFrame`, `LoadAvi`, `LoadJpeg` | `AppGrQuasiLoadFile` |
| `8018e8b8` | `DpcInit` | 56 | Testi: `DpcMutex`. Dati: `txDpcMutex`, `bDpcInitialized` | `_tx_mutex_create` | `ApsDefPixFix`, `ApsDefPixPreloadTables` |
| `8018e8f0` | `DpcSetResourceIndexChar` | 44 | Breve; unica chiamata a `sprintf`. Testi: `%s%u.BIN` | `sprintf` | `CaptureDphcLoad` |
| `8018e91c` | `DpcWriteRes` | 120 | Testi: `%s%u.BIN`. Dati: `byDefPixResWriteIndex` | `sprintf`, `AppResourceWrite` | `DpcCalib` |
| `8018e994` | `CreateDefPixRes` | 836 | Testi: `before defective pixels: 0x%x`, `x = 0x%x, y = 0x%x, val = 0x%04x`, `After defective pixels: 0x%x`. Dati: `uiMaxRecheckThresh` | `PoolAllocEx`, `Printf_B`, `PoolFreeEx` | `DpcCalib` |

## Zcam/Services/Ip/ApsDefPix.c

10 funzioni, da `8018ecd8` a `80190cd4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8018ecd8` | `DpcCalib` | 820 | Testi: `C:\DefectivePixVd`, `tivePixVd`, `PixVd` +6. Dati: `psVideoDefPixTable`, `byVideoDefPixResIndex`, `uiVideoDefPixNum` +6 | `SensorGetCaps`, `sprintf`, `AppResourceRead`, `PoolAllocEx`, `CreateDefPixRes` +2 | `StillCalibrationHandler` |
| `8018f00c` | `SetRightOffsets` | 68 |  | — | `RebuildDpcTable` |
| `8018f050` | `CheckVerticalFix` | 380 |  | — | `RebuildDpcTable` |
| `8018f1cc` | `ApsPreLoadDpcResFile` | 440 | Testi: `C:\DefectivePixVd`, `C:\DefectivePixel`, `%s%u.BIN` +5. Dati: `sDpcPreloadFileVideo`, `sDpcPreloadFileStill` | `sprintf`, `Printf_B`, `AppResourceRead`, `PoolAllocEx` | `AppSetParamLong` |
| `8018f384` | `ApsReleaseDpcResFile` | 304 | Testi: `C:\DefectivePixVd`, `C:\DefectivePixel`, `%s%u.BIN` +3. Dati: `sDpcPreloadFileVideo`, `sDpcPreloadFileStill` | `sprintf`, `PoolFreeEx` | `AppSetParamLong` |
| `8018f4b4` | `ApsGetDpcResData` | 288 | Testi: `Invalid DPC resource file !!`. Dati: `sDpcPreloadFileVideo`, `sDpcPreloadFileStill` | `Printf_B`, `PoolAllocEx`, `memcpy` | `CaptureDphcLoad` |
| `8018f5d4` | `RebuildDpcTable` | 2212 | Testi: `C:\DefectivePixVd`, `PixVd`, `efectivePixVd` +8. Dati: `uiDefNameType`, `uiVideoDefPixNum`, `byCurrVideoDefPixResIndex` +8 | `memset`, `sprintf`, `strncmp`, `Printf_B`, `AppResourceRead` +6 | `ApsDefPixFix`, `ApsDefPixPreloadTables` |
| `8018fe78` | `ApsDefPixFix` | 3372 | Testi: `ApsDefPixFix`, `psDcFrame isn't NULL`, `Invalid first color in DPC` +6. Dati: `bDpcInitialized`, `uiVideoDefPixNum`, `psVideoDefPixTable` +2 | `TimingMark`, `_tx_mutex_get`, `RebuildDpcTable`, `SensorGetCaps`, `_tx_mutex_put` +4 | `StillPreviewMain`, `RecorderProc`, `StillStreamMain`, `CaptureOnFileCreate` |
| `80190ba4` | `DumpDefPixels` | 304 | Testi: `%03d. X=%d Y=%d L=%d, R=%d V=%d`, `%03d. X=%d Y=%d L=%d, R=%d, C=%d V=%d`. Dati: `uiVideoDefPixNum`, `psVideoDefPixTable`, `uiStillDefPixNum` +1 | `Printf_B` | — |
| `80190cd4` | `DpcUnloadTable` | 80 |  | `PoolFreeEx` | `ApsDefPixPreloadTables`, `ApsDefPixReleaseTables` |

## Tra Zcam/Services/Ip/ApsDefPix.c e Zcam/Servers/Browse/Image/Image.c

4 funzioni, da `80190d24` a `80190ebc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80190d24` | `ApsDefPixPreloadTables` | 284 | Dati: `bDpcInitialized`, `txDpcMutex`, `uiStillDefPixNum` +3 | `_tx_mutex_get`, `RebuildDpcTable`, `_tx_mutex_put`, `DpcUnloadTable`, `DpcInit` | `AppSetParamLong` |
| `80190e40` | `ApsDefPixReleaseTables` | 56 | Dati: `psStillDefPixTable`, `uiStillDefPixNum`, `psVideoDefPixTable` +1 | `DpcUnloadTable` | `CaptureOnFileCreate` |
| `80190e78` | `ApsChangeDefResourceName` | 68 | Dati: `uiDefNameType`, `byCurrStillDefPixResIndex`, `byCurrVideoDefPixResIndex` | — | `AppSetParamLong` |
| `80190ebc` | `Gcd` | 40 |  | — | `BrowseImageRedraw` |

## Zcam/Servers/Browse/Image/Image.c

16 funzioni, da `80190ee4` a `801925b8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80190ee4` | `BrowseReleaseImageBuffer` | 132 | Dati: `hImageDc` | `PoolFreeEx`, `GdiSetBitmapBits`, `GdiDeleteDisplayContext` | `BrowseImageStart`, `BrowseImageEnd` |
| `80190f68` | `BrowseImageExitOnError` | 164 | Testi: `Image: Exit on error %d`. Dati: `psCurrentOperateBuffer`, `bEditImageMode` | `Printf_B`, `PoolFreeEx`, `HostPostMessage`, `AppSetStatusInfo`, `ApsPipePost` | `BrowseImageMain` |
| `8019100c` | `BrowseImageAllocateDisplayBuffer` | 164 | Dati: `pbyImageFb`, `uiImageFbCurrent` | `DisplayGetCaps`, `PoolAllocEx` | `BrowseImageStart` |
| `801910b0` | `BrowseImageReleaseDisplayBuffer` | 344 | Dati: `pbyImageFb`, `uiImageFbCurrent`, `sOrgCurrentDisplayBuffer` | `PoolFreeEx` | `BrowseImageEnd` |
| `80191208` | `BrowseImageInit` | 212 | Testi: `Image`. Dati: `sImageBuffers`, `bBrowseImageCentered`, `psCurrentOperateBuffer` +17 | `_tx_mutex_create` | `BrowseOnInit` |
| `801912dc` | `BrowseImageStart` | 400 | Testi: `BrowseImageStart`, `Main`, `Image` +1. Dati: `sImageBuffers`, `bEditImageMode`, `psCurrentOperateBuffer` +1 | `Printf_B`, `SmdbModePhaseToId`, `SmdbSwitchToSlotMac`, `BrowseImageAllocateDisplayBuffer`, `OsThreadCreateEx` +3 | `BrowseStartMode`, `BrowseOnEditImageMode` |
| `8019146c` | `BrowseImageEnd` | 304 | Testi: `BrowseImageEnd`. Dati: `psCurrentOperateBuffer`, `ptxPlaybackPip`, `bEditImageMode` +3 | `Printf_B`, `LayerGetHandle`, `LayerModeEnd`, `BrowseImageReleaseDisplayBuffer`, `BrowseReleaseImageBuffer` +4 | `BrowseEndMode`, `BrowseOnEditImageMode` |
| `8019159c` | `BrowseImageRedraw` | 1812 | Testi: `ctImageProcessint(): Image dimension must be eve…`. Dati: `psCurrentOperateBuffer`, `uiImageFbCurrent`, `pbyImageFb` +9 | `DisplayGetCaps`, `LayerGetHandle`, `PipSetScaleRatio`, `StretchBltImage`, `PipModeGetActiveState` +14 | `BrowseImageShow`, `BrowseImageDoPip` |
| `80191cb0` | `BrowseImageSetDisplayWindow` | 200 | Dati: `uiBrowseImageDisplaySizeX`, `uiBrowseImageDisplaySizeY`, `bBrowseImageKeepAr` +6 | — | `BrowseOnDisplayWindow` |
| `80191d78` | `BrowseImageShow` | 164 | Dati: `txImageMutex` | `_tx_mutex_get`, `BrowseImageRedraw`, `_tx_mutex_put` | `BrowseOnImageZoom`, `BrowseOnDisplayWindow`, `BrowseOnEditImageRotateDisplay`, `BrowseOnEditImageShow`, `BrowseImageDoPip` +1 |
| `80191e1c` | `BrowseImageUpdate` | 324 | Dati: `uiBrowseImageFormat`, `hImageDc`, `sDcYuv` | `PoolFreeEx`, `ApsCompressYuvImageBuffer`, `GdiGetDeviceCaps`, `GdiUpdateBitmap`, `GdiSelectBitmap` | `EditImageRotate`, `EditImageScale`, `EditImageCrop`, `BrowseOnImageZoom` |
| `80191f60` | `BrowseImageDoPip` | 1116 | Testi: `&sDisplayFrame: %d %d %d %d %d %d 0x%X`. Dati: `_libc_data`, `bPipImageRedraw`, `pbyImageFbSavePip` +4 | `DisplayGetCaps`, `PoolAllocEx`, `fprintf`, `PipModeGetActiveState`, `_tx_mutex_get` +12 | via puntatore: `BrowseImageActivatePip` |
| `801923bc` | `BrowseImageActivatePip` | 56 | Dati: `ptxPlaybackPip` | `PipModeThreadControl` | `BrowseOnActivatePip` |
| `801923f4` | `BrowseSelectOperateBuffer` | 120 | Testi: `Select default image buffer`, `Select hidden image buffer`. Dati: `sImageBuffers`, `psCurrentOperateBuffer` | `Printf_B` | `BrowseServer` |
| `8019246c` | `BrowseImageScale` | 332 |  | `PoolAllocEx`, `PathCreate`, `PathScaleBest`, `PathDestroy`, `PoolFreeEx` | `BrowseImageMain` |
| `801925b8` | `BrowseImageMain` | 1320 | Testi: `Image: Exit on abort`, `Fail to create the scaled backup buffer !`, `DirectImageSave(): File format is not supported!…` +1. Dati: `sBrowseZoomPreScale`, `psCurrentOperateBuffer`, `bEditImageMode` +16 | `AppSetStatusMode`, `BrowseImageExitOnError`, `HostPostMessage`, `AppGetCurrentObject`, `ApsLoadObject` +18 | via puntatore: `BrowseImageStart` |

## Tra Zcam/Servers/Browse/Image/Image.c e Zcam/Commands/AppRsrc.c

9 funzioni, da `80192ae0` a `80192bcc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80192ae0` | `I43_CECConfig` | 40 | Breve; unica chiamata a `AppCecConfig` | `AppCecConfig` | — |
| `80192b08` | `I43_CECEnable` | 28 | Breve; unica chiamata a `AppCecEnable` | `AppCecEnable` | — |
| `80192b24` | `I43_CECEnableHdmi` | 40 | Breve; unica chiamata a `AppCecSetHdmi` | `AppCecSetHdmi` | — |
| `80192b4c` | `I43_CECSendCmd` | 28 | Breve; unica chiamata a `AppCecSendCmd` | `AppCecSendCmd` | — |
| `80192b68` | `I43_CECRegisterCmd` | 36 | Breve; unica chiamata a `AppCecRegisterCmd` | `AppCecRegisterCmd` | — |
| `80192b8c` | `I43_CECUnregisterCmd` | 28 | Breve; unica chiamata a `AppCecUnregisterCmd` | `AppCecUnregisterCmd` | — |
| `80192ba8` | `I43_CECDumpDebugBuf` | 8 | Breve; unica chiamata a `AppCecDumpDbgBuf` | `AppCecDumpDbgBuf` | `HceSysHaltHandler` |
| `80192bb0` | `I43_CECSetAttr` | 28 | Breve; unica chiamata a `AppCecSetAttr` | `AppCecSetAttr` | — |
| `80192bcc` | `I43_CECGetAttr` | 28 | Breve; unica chiamata a `AppCecGetAttr` | `AppCecGetAttr` | — |

## Zcam/Commands/AppRsrc.c

6 funzioni, da `80192be8` a `801935ac`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80192be8` | `AppResourceMediaRegister` | 900 | Testi: `Failed to open Resource B. Resource formated - 0…`, `RES CS - OK`. Dati: `sAppMediaParams`, `fxAppMedia`, `hAppResMedia` | `PoolCallocEx`, `_fx_media_open`, `Printf_B`, `AppMediaFormat` | `AppPreInit`, `I43_RegisterResourceMedia` |
| `80192f6c` | `AppResourceGetPathEx` | 416 | Testi: `RESOURCE\` | `strncasecmp`, `strcat`, `AppMediaGetCurrentIdFunc` | — |
| `8019310c` | `AppResourceGetPath` | 472 | Testi: `RESOURCE\`. Dati: `fxAppMedia` | `strncasecmp`, `AppMediaGetResourceHandle`, `strcat`, `AppMediaGetCurrentHandle`, `AppMediaGetHandle` | `AppOsdDrawFile`, `AppLoadFont`, `AppLoadStringFile`, `EditImageSave`, `DirectImageOpen2` +32 |
| `801932e4` | `AppResourceGetSize` | 176 |  | `memset`, `PoolAllocEx`, `AppResourceGetPath`, `_fx_directory_information_get`, `PoolFreeEx` | `AppCsRestore`, `DirectLoadDatabaseConvertEx`, `AppLoadAndConvertGamma`, `AppLoadLscLut`, `AppLoadLcLutResource` |
| `80193394` | `AppResourceRead` | 536 |  | `PoolAllocEx`, `AppResourceGetPath`, `_fx_file_open`, `PoolFreeEx`, `_fx_file_read` +5 | `Init`, `ApsWavReadResourceWavExif`, `AfInit`, `AppCsRestore`, `AppSensorLoadTables` +24 |
| `801935ac` | `AppResourceWrite` | 488 | Testi: `AppResourceWrite failed creating %s - %d` | `PoolAllocEx`, `AppResourceGetPath`, `_fx_file_delete`, `_fx_file_create`, `_fx_file_open` +5 | `WriteLscRes`, `AppCsUpdateFsp`, `AppCsUpdateUsp`, `DpcWriteRes`, `OnSetMem` |

## Tra Zcam/Commands/AppRsrc.c e Zcam/Servers/Still/Preview/StillPreview.c

2 funzioni, da `80193794` a `801937a0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80193794` | `StillPreviewSetTerminateQpFlag` | 12 | Imposta `bTerminateQp` | — | `StillPreviewMain`, `StillPreviewTerminateQP` |
| `801937a0` | `StillAdjustDisplayRatio` | 620 | Dati: `uwDisplayHSizeToScaleThresh`, `uwDisplayVSizeToScaleThresh` | `LayerGetHandle`, `LayerGetScaleRatio`, `DisplayGetCaps` | `StillPreviewLDCMain`, `StillPreviewActive` |

## Zcam/Servers/Still/Preview/StillPreview.c

38 funzioni, da `80193a0c` a `80197630`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80193a0c` | `StillPreviewDefragmentRawBuffer` | 360 | Dati: `ulViewBuffersToDefragment` | `SensorGetCaps`, `PoolFreeEx`, `PoolAllocEx`, `HostPostMessage`, `PoolCallocEx` | `StillPreviewMain` |
| `80193b74` | `StillPreviewGetYuvGeometry` | 228 | Dati: `bCustomYuvSize`, `sPreviewYuvFrame`, `uwDisplayHSizeToScaleThresh` +2 | `DisplayGetCaps` | `StillPreviewDistServMain`, `StillPreviewLDCCalc` |
| `80193c58` | `StillPreviewGetDisplayStartCoord` | 500 | Dati: `uwDisplayHSizeToScaleThresh`, `uwDisplayScaleFactor`, `uwDisplayVSizeToScaleThresh` | `DisplayGetCaps`, `ApsFlipLeftTopCoord` | `StillPreviewLDCMain`, `StillPreviewActive` |
| `80193e4c` | `StillPreviewGetDisplayWindow` | 880 | Dati: `uwDisplayHSizeToScaleThresh`, `uwDisplayScaleFactor`, `uwDisplayVSizeToScaleThresh` | `DisplayGetCaps`, `SensorGetCaps` | `StillPreviewCreateYUVBuffers`, `StillPreviewActive`, `StillPreviewMain` |
| `801941bc` | `StillPreviewConfigSubimages` | 240 |  | `PathSetSubImageCfg`, `SensorSetCaps`, `SensorGetCaps` | `StillPreviewInit`, `StillPreviewMain` |
| `801942ac` | `StillPreviewScaleDc` | 508 | Testi: `[DC] - Start`, `[DC] - End` | `memset`, `PathSetFormat`, `PathSetBuffers`, `PathSetScale`, `PathSetImageProcConf` +6 | `StillPreviewDistServMain` |
| `801944a8` | `StillPreviewSetStabilizerParams` | 280 |  | `PoolFreeEx`, `PoolCallocEx`, `_tx_thread_interrupt_control`, `memcpy` | `AppSetStabilizerParams` |
| `801945c0` | `StillPreviewGetStabilizerParams` | 64 |  | — | `StillPreviewDistServMain` |
| `80194600` | `StillPreviewDistServMain` | 2064 | Testi: `[DIST] - Skip`, `%d: DIST Skip as it is too slow!(%d)`, `[DIST] - GetMotion Start` +3. Dati: `psStillStabParams`, `txDistEvent`, `byStillStabAlg` +1 | `memset`, `StabilizerContextCreate`, `PathCreate`, `_tx_queue_receive`, `_tx_queue_info_get` +21 | via puntatore: `StillPreviewMain` |
| `80194e10` | `StillMakeRawInfoStructure` | 180 |  | `SensorGetCaps` | `StillPreviewMain`, `StillStreamMain` |
| `80194ec4` | `StillPreviewConfigCustomYuvScale` | 552 | Dati: `bCustomYuvSize`, `bScaleCustomYuvToDisplay`, `uwDisplayHSizeToScaleThresh` +5 | `LayerGetHandle`, `DisplayGetCaps`, `memset`, `PathCreate`, `LayerSetFrameBuffer` +1 | `StillPreviewLDCMain`, `StillPreviewActive` |
| `801950ec` | `StillMakeYUVInfoStructure` | 104 |  | — | `StillPreviewLDCMain`, `StillStreamMain` |
| `80195154` | `StillPreviewAbort` | 100 | Testi: `<Preview> - SensorQueueSuspend`, `<Preview> - SensorStopTransaction`, `<Preview> - bStillPreviewAbort`. Dati: `bStillPreviewAbort` | `TimingMark`, `SensorQueueSuspend`, `SensorStopTransaction` | `StillOnActive`, `StillOnModeStart` |
| `801951b8` | `StillPreviewAbortSequence` | 156 | Testi: `[StillPreviewAbort] - Start`, `[StillPreviewAbort] - End`. Dati: `txEmptyLdcQueue` | `TimingMark`, `LayerGetHandle`, `LayerQueuePush`, `_tx_queue_send` | `StillPreviewLDCMain`, `StillPreviewMain` |
| `80195254` | `StillPreviewLDCMain` | 2192 | Testi: `<Ldc Thread> - Start`, `StillPreviewLDCMain`, `Out of StillPreviewLDCMain loop` +11. Dati: `bStillDisplayInCaptureIgnore`, `bStillDisplayBufferKeep`, `bStillDisplayInCapture` +15 | `LayerGetHandle`, `memset`, `TimingMark`, `Printf_B`, `_tx_event_flags_set` +36 | via puntatore: `StillPreviewLDCStart` |
| `80195ae4` | `StillPreviewLDCStart` | 88 | Testi: `StillPreviewLDCStart`, `PreviewLDC` | `Printf_B`, `OsThreadCreateEx` | `StillPreviewStart`, `StillPreviewMain` |
| `80195b3c` | `StillPreviewLDCStop` | 124 | Testi: `StillPreviewLDCStop`, `LDC Stop`, `LDC Stopped`. Dati: `txForLdcQueue` | `memset`, `Printf_B`, `TimingMark`, `_tx_queue_send` | `StillPreviewMain` |
| `80195bb8` | `StillPreviewLDCGetConvRatio` | 248 |  | `SensorGetCaps` | `StillPreviewLDCConvToCapture`, `StillPreviewLDCConvToPreview` |
| `80195cb0` | `StillPreviewLDCConvToCapture` | 272 |  | `StillPreviewLDCGetConvRatio` | `StillPreviewLDCCalc` |
| `80195dc0` | `StillPreviewLDCConvToPreview` | 780 |  | `StillPreviewLDCGetConvRatio`, `__udivdi3`, `__umoddi3` | `StillPreviewLDCCalc` |
| `801960cc` | `StillPreviewLDCCalc` | 912 | Testi: `%s`, `No valid LDC preview filter found`. Dati: `uiDisplaySizeX`, `uiDisplaySizeY`, `uwDisplayHSizeToScaleThresh` +2 | `SensorGetCaps`, `StillPreviewGetYuvGeometry`, `StillOnGetImageProcessing`, `StillPreviewLDCConvToCapture`, `PathGetLdcGeometry` +3 | `StillPreviewSetSensorWindow`, `StillPreviewMain` |
| `8019645c` | `StillPreviewCalcPreallocAnrZBufferSizebyId` | 112 |  | `PathHqGetBufferGeometrybyId` | `StillPreviewMain`, `StillStreamMain` |
| `801964cc` | `StillPreviewStart` | 320 | Testi: `Main`, `Preview Start`, `StillPreviewStart` +1. Dati: `uiStillMode`, `uiStillPreviewBpp`, `hStillPreviewPath` +2 | `SmdbModePhaseToId`, `TimingMark`, `Printf_B`, `SmdbSwitchToSlotMac`, `SensorGetCaps` +5 | `StillStartMode` |
| `8019660c` | `StillPreviewCreateYUVBuffers` | 348 | Dati: `bCustomYuvSize`, `uwDisplayWindowFlags`, `uiDisplaySizeX` +5 | `LayerGetHandle`, `StillPreviewGetDisplayWindow`, `PoolAllocEx`, `LayerQueuePush`, `LayerQueueEnable` +1 | `StillOnModeEnd` |
| `80196768` | `StillPreviewFreeYUVBuffers` | 204 | Dati: `txPreviewEvent`, `uwViewDisplayBuffersNum` | `LayerGetHandle`, `_tx_event_flags_get`, `LayerShow`, `LayerWaitEvent`, `LayerQueueContinue` +4 | `StillOnModeEnd` |
| `80196834` | `StillPreviewStop` | 444 | Testi: `StillPreviewStop`. Dati: `txPreviewEvent`, `txForLdcQueue`, `txEmptyLdcQueue` +2 | `LayerGetHandle`, `Printf_B`, `_tx_event_flags_get`, `_tx_event_flags_delete`, `PoolFreeEx` +11 | `StillPreviewMain`, `StillOnModeEnd` |
| `801969f0` | `StillPreviewFreeRawBuffers` | 112 | Testi: `[DBG]: %s(%d)(0x%08X): INFO - Should have freed …` | `SensorGetCaps`, `DebugIsPrint`, `Printf_B` | `StillOnModeEnd` |
| `80196a60` | `StillPreviewActive` | 1100 | Testi: `StillPreviewActive`, `PreviewEvent`, `Frame buffers to LDC Thread` +5. Dati: `txPreviewEvent`, `bDisplaySizeChanged`, `uwDisplayWindowFlags` +13 | `LayerGetHandle`, `Printf_B`, `_tx_event_flags_create`, `StillPreviewGetDisplayWindow`, `StillAdjustDisplayRatio` +13 | `StillPreviewMain`, `StillOnModeStart`, `StillOnModeEnd` |
| `80196eac` | `StillPreviewInit` | 432 | Testi: `Buffer Lock`. Dati: `uiDisplayStartX`, `uiDisplayStartY`, `uiDisplaySizeX` +12 | `SensorGetCaps`, `PathCreate`, `StillPreviewConfigSubimages`, `AppSetEdgeEnhancementLpf`, `AppSetImageProcessingEnableActiveServer` +3 | `StillOnInitSensor` |
| `8019705c` | `PreviewReleaseIQFilters` | 296 | Dati: `pvAppImageProcessing`, `pvImageProcessing`, `pvIpuHqImageProcessing` +1 | `AppGetImageProcessingFilterIndex`, `PoolFreeEx`, `PathImageProcessingDestroy` | `StillPreviewRelease` |
| `80197184` | `StillPreviewRelease` | 52 | Dati: `txBufferLock`, `hStillPreviewPath` | `PreviewReleaseIQFilters`, `_tx_event_flags_delete`, `PathDestroy` | `StillOnReleaseSensor` |
| `801971b8` | `StillPreviewSetSensorWindow` | 372 | Dati: `uiStillMode`, `uiAppImageProcessingEnable` | `memset`, `SensorSetActiveWindowEx`, `SensorSetFafWindow`, `StillMpeg4AddStabMargins`, `StillPreviewLDCCalc` | `StillPreviewSetCurrentWindow`, `StillOnSetSensorWindow` |
| `8019732c` | `StillPreviewSetCurrentWindow` | 196 |  | `SensorGetCaps`, `StillPreviewSetSensorWindow` | `StillPreviewMain`, `StillOnSetImageProcessing`, `StillOnSetImageProcessingEnable` |
| `801973f0` | `StillPreviewSetImageSize` | 116 | Dati: `sPreviewYuvFrame`, `bCustomYuvSize`, `bScaleCustomYuvToDisplay` +2 | — | `StillOnSetImageSize` |
| `80197464` | `StillPreviewSetColorGain` | 32 | Breve; unica chiamata a `SensorSetColorGain` | `SensorSetColorGain` | `PreviewInit`, `StillOnSetWbMode` |
| `80197484` | `StillPreviewSetParam` | 124 | Dati: `sPreviewParam` | — | `StillOnSetImageProcessingEnable`, `StillOnSetPreviewParam` |
| `80197500` | `StillPreviewConfigDC` | 304 |  | `StatisticsSetGeometry`, `StatisticsSetImageProcessing`, `SensorGetCaps` | `StillPreviewMain`, `StillStreamMain` |
| `80197630` | `StillPreviewMain` | 8568 | Testi: `StillPreviewMain`, `DistServerEvent`, `DistServerQueue` +22. Dati: `uwViewDisplayBuffersNum`, `uwViewRawBuffersNum`, `sPreviewParam` +32 | `LayerGetHandle`, `SensorGetCaps`, `memset`, `Printf_B`, `StillImgProcessUpdate` +91 | via puntatore: `StillPreviewStart` |

## Tra Zcam/Servers/Still/Preview/StillPreview.c e Zcam/Services/Ip/ApsImgProc.c

5 funzioni, da `801997a8` a `8019998c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801997a8` | `StillPreviewTerminateQP` | 8 | Breve; unica chiamata a `StillPreviewSetTerminateQpFlag` | `StillPreviewSetTerminateQpFlag` | `DirectTerminateQp`, `StillShowQuickPreview`, `CaptureInit` |
| `801997b0` | `GetLcLutFromImgProc` | 12 |  | — | `PrepareLcLutForImgProc` |
| `801997bc` | `GetLcLutSize` | 8 | Restituisce sempre 1024 | — | `AppCreateImgProcLcLut`, `TrimLcLut`, `PrepareLcLutForImgProc`, `ConvertImgProcStructToPathParam` |
| `801997c4` | `TrimLcLut` | 456 |  | `GetLcLutSize`, `memcpy` | `PrepareLcLutForImgProc` |
| `8019998c` | `GetGcLutSize` | 8 | Restituisce sempre 256 | — | `AppCreateImgProcGcLut`, `AppLoadGammaLutResource` |

## Zcam/Services/Ip/ApsImgProc.c

6 funzioni, da `80199994` a `8019a690`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80199994` | `PrepareLcLutForImgProc` | 236 | Dati: `pvImageProcessing` | `GetLcLutSize`, `GetLcLutFromImgProc`, `memcpy`, `TrimLcLut`, `AppLoadLcLutResource` +1 | `EditImageSetImageProcessing`, `StillOnSetImageProcessing` |
| `80199a80` | `StillIpcode2PathIpCode` | 136 | Chiama tramite puntatore | — | `ConvertImgProcStructToPathParam` |
| `80199b08` | `ConvertThreshComponent` | 116 |  | — | `CovertThresh` |
| `80199b7c` | `CovertThresh` | 68 |  | `ConvertThreshComponent` | `ConvertImgProcStructToPathParam` |
| `80199bc0` | `ConvertImgProcStructToPathParam` | 2768 | Testi: `[ERR]: %s(%d): Invalid filter(%d) versio…`, `Error in ConvertImgProcStructToPathParam(), Chro…`, `A:\BASENLGF` +3. Dati: `AppReadI2cBurst`, `AppConfigMemAccess`, `AppUnitsSetEnabled` | `StillIpcode2PathIpCode`, `memcpy`, `PoolAllocEx`, `PathImageProcessingCreate`, `Printf_B` +10 | `EditImageSetImageProcessing`, `StillOnSetImageProcessing` |
| `8019a690` | `ConvertImgProcStructToAppParam` | 444 | Testi: `Error in convert fdta filter path()`, `Error in convert ldc filter path()` | `PoolAllocEx`, `memcpy`, `Printf_B` | `EditImageSetImageProcessing`, `StillOnSetImageProcessing` |

## Zcam/Services/VideoStabilizer/ApsVideoStabilizer.c

3 funzioni, da `8019a84c` a `8019a980`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8019a84c` | `ApsVideoStabCreate` | 160 |  | `PoolCallocEx`, `StabilizerContextCreate`, `StabilizerDefault` | `StillPreviewMain`, `StillStreamMain` |
| `8019a8ec` | `ApsVideoStabDestroy` | 148 |  | `StabilizerContextFree`, `PoolFreeEx` | `StillPreviewMain`, `StillStreamMain` |
| `8019a980` | `ApsVideoStabilize` | 1344 |  | `PathCreate`, `PathSetFormat`, `PoolAllocEx`, `PathSetBuffers`, `PathSetScale` +12 | `StillPreviewMain`, `StillStreamMain` |

## Tra Zcam/Services/VideoStabilizer/ApsVideoStabilizer.c e Zcam/Commands/AppDisplay.c

4 funzioni, da `8019aec0` a `8019af14`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8019aec0` | `ApsVideoStabEnable` | 32 |  | — | `StillPreviewMain`, `StillStreamMain` |
| `8019aee0` | `ApsVideoStabIsEnable` | 24 |  | — | `StillPreviewMain`, `StillStreamMain` |
| `8019aef8` | `ApsVideoStabSetStrength` | 28 |  | — | `StillPreviewMain`, `StillStreamMain` |
| `8019af14` | `ApsVideoStabSetMargings` | 424 |  | `SensorGetCaps` | `StillPreviewMain`, `StillStreamMain` |

## Zcam/Commands/AppDisplay.c

44 funzioni, da `8019b0bc` a `8019d014`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8019b0bc` | `AppPlaybackZoom` | 144 |  | `PoolAllocEx`, `ApsPipePost` | `I43_PlaybackZoom`, `OnPlaybackZoom` |
| `8019b14c` | `AppDisplayWindow` | 408 |  | `PoolAllocEx`, `ApsPipePost`, `BrowseMenuFastDoubleBufferSwitch`, `PoolFreeEx` | `I43_DisplayWindow`, `OnDisplayWindow` |
| `8019b2e4` | `AppGetPlaybackBuffer` | 48 | Breve; unica chiamata a `ApsPipeSend` | `ApsPipeSend` | — |
| `8019b314` | `AppEditImageDrc` | 132 |  | `PoolAllocEx`, `ApsPipePost` | `AppEditImage` |
| `8019b398` | `AppEditImageRotate` | 52 |  | `ApsPipePost` | `AppEditImage` |
| `8019b3cc` | `AppEditImageScale` | 128 |  | `PoolAllocEx`, `ApsPipePost` | `AppEditImage` |
| `8019b44c` | `AppEditImageCrop` | 144 |  | `PoolAllocEx`, `ApsPipePost` | `AppEditImage` |
| `8019b4dc` | `AppEditImageFlip` | 112 |  | `PoolAllocEx`, `ApsPipePost` | `AppEditImage` |
| `8019b54c` | `AppEditImageLdc` | 124 |  | `PoolAllocEx`, `ApsPipePost` | `AppEditImage` |
| `8019b5c8` | `AppEditImageShow` | 48 | Breve; unica chiamata a `ApsPipePost` | `ApsPipePost` | `AppEditImage` |
| `8019b5f8` | `AppEditImageSaveFile` | 144 |  | `PoolAllocEx`, `ApsPipePost` | `AppEditImage` |
| `8019b688` | `AppEditImageSaveResource` | 160 |  | `PoolAllocEx`, `ApsPipePost` | `AppEditImage` |
| `8019b728` | `AppEditImage` | 460 | Chiama tramite puntatore | `ServerGetActive`, `StillCaptureImageTuneSetEditImageParams`, `ApsPipePost`, `AppEditImageLdc`, `AppEditImageCrop` +7 | `I43_EditImage`, `MonitorEditImage`, `OnEditImage` |
| `8019b8f4` | `AppDisplayOff` | 8 | Breve; unica chiamata a `DisplayOff` | `DisplayOff` | `AppLayerShow` |
| `8019b8fc` | `AppDisplayOn` | 8 | Breve; unica chiamata a `DisplayOn` | `DisplayOn` | `AppLayerShow` |
| `8019b904` | `AppLayerShow` | 252 | Chiama tramite puntatore | `AppDisplayOff`, `ServerGetActive`, `ApsPipeSend`, `AppDisplayOn` | `I43_SetDisplayMode`, `OnConfigSys` |
| `8019ba00` | `AppDisplayConnect` | 92 |  | `DisplayGetHandle`, `DisplayConnect` | `I43_DisplayConnect` |
| `8019ba5c` | `AppGetDramBlockBuffer` | 220 | Dati: `psCurrentOperateBuffer` | `BrowseMenuGetDisplayBuffer`, `LayerGetHandle`, `LayerGetSource`, `MovieGetCaps` | `EditImageProcess`, `BrowseOnEditImagePhotoFrame`, `AppGetDramImgParams` |
| `8019bb38` | `AppGetDramImgParams` | 232 |  | `AppGetDramBlockBuffer` | `I43_GetDramImgParams`, `OnGetDramImgParams` |
| `8019bc20` | `AppLoadDdeGamma` | 388 | Testi: `A:\GAMMADDE1.BIN`. Dati: `uwLastResourceIndex.0`, `vfprintf` | `PoolAllocEx`, `DisplaySetCaps`, `PoolFreeEx`, `AppResourceRead` | `AppSetParamLong` |
| `8019bda4` | `AppTuneDisplay` | 96 |  | `DisplaySetCaps` | `I43_TuneDisplay`, `OnTuneDisplay` |
| `8019be04` | `AppLoadEpsonGcpXscl` | 512 | Testi: `A:\Eps_GCPN.BIN`, `N.BIN`, `A:\Eps_XSCL.BIN` | `PoolCallocEx`, `PoolAllocEx`, `AppResourceRead`, `PoolFreeEx`, `DisplayGetHandle` +1 | `AppSetParamLong`, `AppSelectDisplayEx` |
| `8019c004` | `AppSelectDisplayOsdEx` | 728 | Dati: `uiCurrTvStd`, `uiCurrHdStd`, `hdcAppOsd` +2 | `memset`, `AppGetDisplayId`, `DisplayGetHandle`, `AppOsdDeleteBuffers`, `DisplayGetCaps` +9 | `AppSelectDisplayOsd` |
| `8019c2dc` | `AppDisplayGetCurrentType` | 68 |  | `DisplayGetCurrentDisplayId` | `StillVideoStart`, `BrowseScaleStart`, `BrowseScalerMain`, `BrowseScaleDisplayUpdate`, `StillStreamMain` +1 |
| `8019c320` | `AppSelectDisplayOsd` | 612 | Dati: `uiCurrTvStd`, `uiCurrHdStd`, `hdcAppOsdDisplay` +4 | `DisplayResourceLock`, `AppOsdAutoScaleModeIsOn`, `AppSelectDisplayOsdEx`, `DisplayResourceUnlock`, `memset` +15 | `DirectSetDisplayOsdEx`, `I43_SetDisplayOsd`, `AppSelectDisplayEx` |
| `8019c584` | `AppSelectDisplayEx` | 608 | Dati: `uiCurrTvStd`, `uiCurrHdStd` | `DisplayResourceLock`, `AppGetDisplayId`, `DisplayGetCurrentDisplayId`, `DisplayGetHandle`, `DisplaySwitchLock` +11 | `DirectSetVideoFormatEx`, `AppSelectDisplay` |
| `8019c7e4` | `AppSelectDisplay` | 84 |  | `AppGetCurrentOpeartionMode`, `AppSelectDisplayEx` | `AppInitSelectDisplay`, `I43_SetVideoFormat`, `I43_SetVideoStd`, `OnConfigSys` |
| `8019c838` | `AppDisplaySetAttr` | 364 |  | `DisplaySetCaps`, `DisplayGetHandle` | `I43_DisplaySetAttr` |
| `8019c9a4` | `AppDisplayGetAttr` | 524 | Chiama tramite puntatore | `DisplayGetHandle`, `DisplayGetCaps`, `memcpy` | `I43_DisplayGetAttr` |
| `8019cbb0` | `AppCecDiscoverCallback` | 12 | Breve; unica chiamata a `HostPostMessage` | `HostPostMessage` | via puntatore: `AppCecConfig` |
| `8019cbbc` | `AppCecSentCallback` | 12 | Breve; unica chiamata a `HostPostMessage` | `HostPostMessage` | via puntatore: `AppCecConfig` |
| `8019cbc8` | `AppCecReceiveCallback` | 120 |  | `PoolAllocEx`, `HostPostMessage` | via puntatore: `AppCecConfig` |
| `8019cc40` | `AppCecConfig` | 328 | Dati: `hCecFuncs` | — | `I43_CECConfig` |
| `8019cd88` | `AppCecEnable` | 76 | Dati: `hCecFuncs` | — | `I43_CECEnable` |
| `8019cdd4` | `AppCecSetHdmi` | 96 | Dati: `hCecFuncs` | — | `I43_CECEnableHdmi` |
| `8019ce34` | `AppCecSendCmd` | 68 | Dati: `hCecFuncs` | — | `I43_CECSendCmd` |
| `8019ce78` | `AppCecRegisterCmd` | 76 | Dati: `hCecFuncs` | — | `I43_CECRegisterCmd` |
| `8019cec4` | `AppCecUnregisterCmd` | 68 | Dati: `hCecFuncs` | — | `I43_CECUnregisterCmd` |
| `8019cf08` | `AppCecDumpDbgBuf` | 32 | Dati: `hCecFuncs` | — | `I43_CECDumpDebugBuf` |
| `8019cf28` | `AppCecInitFuncs` | 20 | Dati: `hCecFuncs`, `hCecDbgFuncs` | — | `HceCecInit` |
| `8019cf3c` | `AppCecInitInternalRoutine` | 32 | Dati: `hCecFuncs` | — | — |
| `8019cf5c` | `AppCecSetAttr` | 92 | Dati: `hCecFuncs` | — | `I43_CECSetAttr` |
| `8019cfb8` | `AppCecGetAttr` | 92 | Dati: `hCecFuncs` | — | `I43_CECGetAttr` |
| `8019d014` | `AppConfigVideoOuput` | 240 | Testi: `No such configuration for Video Output` | `OsSysHaltEx`, `DisplaySetCaps` | `I43_ConfigVideoOutput` |

## Tra Zcam/Commands/AppDisplay.c e Zcam/Servers/Still/StillServer.c

9 funzioni, da `8019d104` a `8019d25c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8019d104` | `ApsAvCopSetCodeBuf` | 8 | Restituisce sempre 1 | — | — |
| `8019d10c` | `ApsAvCodecRegisterWmaEnc82` | 8 | Vuota: non fa nulla | — | — |
| `8019d114` | `ApsAvCodecRegisterWmaDec82` | 8 | Vuota: non fa nulla | — | — |
| `8019d11c` | `ApsAvCodecRegisterAacEnc82` | 40 | Dati: `aacz_encoder` | `AvGetCodecRegisterFn` | `HceRegisterSupportedCodecs` |
| `8019d144` | `ApsAvCodecRegisterAacDec82` | 40 | Dati: `aacz_decoder` | `AvGetCodecRegisterFn` | `HceRegisterSupportedCodecs` |
| `8019d16c` | `Init` | 220 | Dati: `sInputDeviceCtrlPwrc`, `sInputDevicePwrc`, `uiInputDeviceCount` +1 | — | in tabella: `sInputDeviceCtrlPwrc` |
| `8019d248` | `Read` | 8 | Breve; unica chiamata a `PwrcResetFf` | `PwrcResetFf` | in tabella: `sInputDeviceCtrlPwrc` |
| `8019d250` | `SendMessage` | 12 | Breve; unica chiamata a `HostPostMessage` | `HostPostMessage` | in tabella: `sInputDeviceCtrlPwrc` |
| `8019d25c` | `StartRepeat` | 8 | Restituisce sempre 0 | — | in tabella: `sInputDeviceCtrlPwrc` |
