# Zoran platform services: functions, part 3 of 4

[Home](../README.md) · [Zoran platform services](README.md) · [previous](funzioni-02.md) · [next](funzioni-04.md)

## Zcam/Api/ApiGeneral.c

24 functions, `80182400` to `80182bc4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80182400` | `I43_WriteI2CBurst` | 140 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppWriteI2cBurst`, `OsSysHaltEx` | — |
| `8018248c` | `I43_ReadI2CBurst` | 140 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppReadI2cBurst`, `OsSysHaltEx` | — |
| `80182518` | `I43_UpdateUSP` | 44 | Short; only call is to `AppCsUpdateUsp` | `AppCsUpdateUsp` | — |
| `80182544` | `I43_UpdateFSP` | 44 | Short; only call is to `AppCsUpdateFsp` | `AppCsUpdateFsp` | — |
| `80182570` | `I43_RevertFSP` | 40 | Short; only call is to `AppCsRestore` | `AppCsRestore` | — |
| `80182598` | `I43_RestoreUSP` | 40 | Short; only call is to `AppCsRestore` | `AppCsRestore` | `TestForte_Init` |
| `801825c0` | `I43_GetFreeParams` | 140 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppCsGetParam`, `OsSysHaltEx` | — |
| `8018264c` | `I43_SetFreeParams` | 140 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppCsSetParam`, `OsSysHaltEx` | `TestForte_Init` |
| `801826d8` | `I43_SetParamArray` | 228 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppSetParamArray`, `OsSysHaltEx` | `Image_SetByName`, `HCE_ThumbnailsConstructor`, `SetImage_FileName` |
| `801827bc` | `I43_GetParamArray` | 156 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppGetParamArray`, `OsSysHaltEx` | `Thumb_DrawIcon` |
| `80182858` | `I43_SetTimer` | 40 | Short; only call is to `AppCreateHCETimer` | `AppCreateHCETimer` | `AfLensDrv_MF_Interface`, `HceViewYUVManipulation`, `HCE_PCDestructor`, `ProcessFor_UFI_COMMAND_Check`, `ConnectComputer` +66 |
| `80182880` | `I43_UartLibWrite` | 124 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppUartLibWrite`, `OsSysHaltEx` | — |
| `801828fc` | `I43_UartLibRead` | 140 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppUartLibRead`, `OsSysHaltEx` | — |
| `80182988` | `I43_UartLibConfigEx` | 76 |  | `AppUartLibClose`, `AppUartLibOpen` | — |
| `801829d4` | `I43_UartLibConfig` | 76 |  | `AppUartLibClose`, `AppUartLibOpen` | — |
| `80182a20` | `I43_EditImage` | 40 | Short; only call is to `AppEditImage` | `AppEditImage` | `ImageEdit_Command` |
| `80182a48` | `I43_SetCurrentImage` | 40 | Short; only call is to `AppSetCurrentObject` | `AppSetCurrentObject` | `FileOp`, `MonitorSetCurrentImage`, `DCM_InsertFile`, `ViewImage_DrawScreen`, `ViewImage_Getinfo` +39 |
| `80182a70` | `I43_SetCurrentImageEx` | 40 | Short; only call is to `AppSetCurrentObject` | `AppSetCurrentObject` | — |
| `80182a98` | `I43_GetCurrentImage` | 44 | Short; only call is to `AppGetCurrentObject` | `AppGetCurrentObject` | `MonitorGetCurrentImage`, `ctrl_speedy_shift`, `HCE_ThumbnailsConstructor`, `restore_thumbnail`, `DCMSync::getMakerNoteMetadata(MCPhoto*,…` +4 |
| `80182ac4` | `I43_GetCurrentImageEx` | 44 | Short; only call is to `AppGetCurrentObject` | `AppGetCurrentObject` | — |
| `80182af0` | `I43_GetCurrentImageIndices` | 148 |  | `AppMediaGetCurrentIdFunc`, `AppDcfGetCurrDirIndex`, `AppDcfGetCurrFileIndex` | `MonitorGetCurrentImageIndices` |
| `80182b84` | `I43_SetFileType` | 32 | Short; only call is to `AppSetCurrFileType` | `AppSetCurrFileType` | `ViewImage_DrawScreen`, `PB_CopyFile`, `DPOF_ValidImage`, `find_dpof_image`, `protect_one` +12 |
| `80182ba4` | `I43_SetFileName` | 32 | Short; only call is to `AppSetCurrentFileName` | `AppSetCurrentFileName` | — |
| `80182bc4` | `I43_SetCurrentPath` | 108 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppSetCurrentPath`, `OsSysHaltEx` | — |

## Between Zcam/Api/ApiGeneral.c and Zcam/Commands/AppDcf.c

8 functions, `80182c30` to `80182d44`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80182c30` | `I43_SendHCEMessage` | 32 | Short; only call is to `HostPostMessage` | `HostPostMessage` | `HcePreBootProc`, `ZoomIF_SendHceMessage`, `AfZoomDrv_WaitZoomRelease_STS`, `AfZoomDrv_SMacroZoomMoveWide`, `ZoomClose_STS` +80 |
| `80182c50` | `I43_MonitorCmd` | 32 | Short; only call is to `MonitorParse` | `MonitorParse` | — |
| `80182c70` | `I43_HostPostMessage` | 32 | Short; only call is to `AppHostPostMessage` | `AppHostPostMessage` | — |
| `80182c90` | `I43_WaitBootComplete` | 8 | Short; only call is to `AppWaitBootComplete` | `AppWaitBootComplete` | `HceMain` |
| `80182c98` | `I43_SelectOperateImageBuffer` | 32 | Short; only call is to `AppSelectCurrentOperateImage` | `AppSelectCurrentOperateImage` | — |
| `80182cb8` | `I43_RegisterHceCallback` | 84 |  | `AppConfigMovie` | — |
| `80182d0c` | `AppDcfInit` | 56 | Texts: `AppDcfCreateFile`. Data: `txAppDcfCreateFile`, `uiAppDcfNumberingMode` | `_tx_mutex_create`, `ApsDcfInit` | `AppPreInit` |
| `80182d44` | `AppDcfGetHandle` | 24 | Data: `hAppDcf` | — | `AppGetParamLong`, `AppGetParamArray`, `IndexDrawObject`, `DirectDcfGetDirInfo`, `DirectAviFileCreate` +43 |

## Zcam/Commands/AppDcf.c

32 functions, `80182d5c` to `8018593c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80182d5c` | `AppDcfGetHandleByPath` | 792 |  | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `ApsDcfGetCurrPath`, `DcfGetRootHandle`, `DcfGetInfo` +5 | `PtpDbAddObjectByName`, `PtpDbAddObject`, `AppPtpGetDcfIndexByHandle` |
| `80183074` | `AppDcfFindObjectByDcfNumber` | 240 |  | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfGetRootHandle`, `DcfGetFirst`, `ApsDcfGetPosition` | `DirectDcfFindObjectNumber` |
| `80183164` | `AppDcfGetFileType` | 512 | Texts: `AVI`, `MOV`, `JPG` +4. Data: `guwMjpegFormat`, `AppReadI2cBurst` | `strchr`, `strcasecmp`, `HceIsMpegSupported`, `ApsDcfGetAvInfo` | `DirectImageOpen2`, `AppDcfGetObjectInfo`, `GetObjectPath`, `AppGetImageAttributes`, `AppSetMode` +7 |
| `80183364` | `AppDcfGetObjectInfo` | 552 |  | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `ApsDcfGetCurrPath`, `ApsDcfSeek`, `DcfGetInfo` +5 | `IndexGetLockedObjectsNumber`, `IndexGetDcfIndexByIndex`, `IndexGetIndexByDcfIndex`, `IndexDrawObject`, `BrowseOnEditImageMode` +15 |
| `8018358c` | `AppDcfSetSearchChars` | 108 | Texts: `AppDcfSetSearchChars chAppDirSearchFreeChars=%s`. Data: `chAppDirSearchFreeChars` | `strncpy`, `DcfDebugPrint` | `I43_SetDCFSearchChars` |
| `801835f8` | `AppDcfSetFreeChars` | 536 | Texts: `AppDcfSetFreeChars chAppDirSearchFreeChars=%s`. Data: `chAppDirFreeChars`, `szInterdriveDstDirFreeChars`, `chAppDirSearchFreeChars` +6 | `strncpy`, `DcfDebugPrint`, `AppMediaGetCurrentIdFunc`, `strncmp`, `PoolFreeEx` +3 | `I43_SetDCFFreeChars`, `OnSetDcfFreeChars` |
| `80183810` | `AppDcfSetNextKey` | 408 | Texts: `AppDcfSetNextKey called`, `AppDcfSetNextKey end`. Data: `uwAppMaxFileNum`, `uwAppMaxDirNum`, `bAppMaxDirNumForced` +2 | `AppMediaGetCurrentIdFunc`, `DcfDebugPrint`, `AppDcfGetHandle`, `DcfGetRootHandle`, `DcfGetLast` +1 | `I43_SetNextDCFKey`, `StillSaveDataBlockOpen`, `OnSetNextDcfKey` |
| `801839a8` | `AppDcfGetCurrentHandle` | 76 | Data: `hAppDcf` | `AppMediaGetCurrentIdFunc` | `AppGetParamLong`, `EditImageSave`, `EditImageSaveThm`, `IndexGetLockedObjectsNumber`, `IndexGetDcfIndexByIndex` +23 |
| `801839f4` | `AppDcfSetHandle` | 24 | Data: `hAppDcf` | — | `ApsDcfDestroy`, `ApsDcfCreate`, `AppMediaDcfDismount` |
| `80183a0c` | `AppDcfGetRootName` | 12 | Data: `szDcfRootName` | — | `AppDcfCheckNewObject`, `AppDcfCreateFile`, `AppFoFileCopy`, `FileOperation`, `FileListOperation` +4 |
| `80183a18` | `AppDcfCreateNewDir` | 324 |  | `ApsDcfGetCurrDir`, `DcfAdd`, `PoolAllocEx`, `DcfMakePath`, `_fx_directory_create` +3 | `AppDcfCreateFile`, `AppDcfCreateNewDirNumber` |
| `80183b5c` | `AppDcfGetNewFileDirNum` | 2236 | Texts: `AppDcfGetNewFileDirNum started DrChars:%s FileCh…`, `AppDcfGetNewFileDirNum: result Dir:%d File%d`, `AppDcfGetNewFileDirNum:puwMaxDirNum-%d Chars-%s` +16. Data: `chAppDirSearchFreeChars`, `chAppFileFreeChars`, `uiMaxNumberFilesInFolder` +3 | `AppMediaGetHandle`, `AppDcfGetHandle`, `DcfGetRootHandle`, `strncpy`, `DcfDebugPrint` +7 | `AppDcfCheckNewObject`, `AppDcfCreateFile` |
| `80184418` | `AppDcfCheckNewObject` | 596 | Texts: `AppDcfCheckNewObject AppDcfGetNewFileDirNum = FA…`, `AppDcfCheckNewObject ApsDcfGetCurrFile = FALSE`, `AppDcfCheckNewObject ApsDcfGetCurrDir = FALSE`. Data: `uwAppMaxDirNum`, `uwAppMaxFileNum`, `bDcfAllowFreeDirChar` +3 | `AppMediaGetHandle`, `AppDcfGetHandle`, `DcfGetRootHandle`, `memset`, `AppDcfGetRootName` +7 | `AppGetParamLong`, `AppDcfCreateFile`, `FileOperation`, `MediaMount` |
| `8018466c` | `AppDcfCreateFile` | 1840 | Texts: `AppDcfCreateNewFile begin`, `AppDcfCreateNewFile  after ApsDcfGetCurrFile`, `AppDcfCreateFile uwNewFileNum=%d` +12. Data: `uwAppMaxFileNum`, `uwAppMaxDirNum`, `bDcfAllowFreeDirChar` +5 | `AppMediaGetCurrentIdFunc`, `AppMediaGetCurrentHandleEx`, `AppDcfGetHandle`, `DcfGetRootHandle`, `AppDcfGetRootName` +28 | `EditImageSave`, `EditImageSaveThm`, `DirectAviFileCreate`, `BrowseAudioRecordMain`, `StillSaveDataBlockOpen` +12 |
| `80184d9c` | `AppDcfCheckSequence` | 860 | Texts: `AppDcfCheckSequence: called Dir:%d File%d Seq%d`, `AppDcfCheckSequence: Finish Dir:%d File%d`, `AppDcfCheckSequence: mode TOP` +5. Data: `uwAppMaxDirNum`, `uwAppMaxFileNum`, `uiAppDcfNumberingMode` +5 | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfGetRootHandle`, `DcfDebugPrint`, `DcfGetLast` +2 | `StillCaptureSequenceMain` |
| `801850f8` | `AppDcfMount` | 28 | Short; only call is to `ApsDcfMount` | `ApsDcfMount` | `MediaMount` |
| `80185114` | `AppDcfCreate` | 40 | Short; only call is to `ApsDcfCreate` | `ApsDcfCreate` | `MediaMount` |
| `8018513c` | `AppDcfDestroy` | 28 | Short; only call is to `ApsDcfDestroy` | `ApsDcfDestroy` | — |
| `80185158` | `AppDcfGetCurrPath` | 40 | Short; only call is to `ApsDcfGetCurrPath` | `ApsDcfGetCurrPath` | `AppGetParamLong`, `AppGetParamArray`, `FileOperation`, `AppDpofGetFilePath`, `PtpDbAddObject` +1 |
| `80185180` | `AppDcfGetCurrDirIndex` | 284 |  | `AppDcfGetHandle`, `ApsDcfGetCurrPath`, `DcfGetInfo`, `DcfGetRootHandle`, `DcfGetFirst` +1 | `I43_GetCurrentImageIndices` |
| `8018529c` | `AppDcfGetCurrFileIndex` | 408 |  | `AppDcfGetHandle`, `ApsDcfGetCurrPath`, `DcfGetInfo`, `DcfGetFirst`, `strcmp` | `I43_GetCurrentImageIndices` |
| `80185434` | `AppDcfGetDirAttr` | 616 | Texts: `No directory found with free chars - %s`, `Dir %u%s has no files.`. Data: `_o_init` | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfGetRootHandle`, `DcfGetFirst`, `DcfGetNext` +3 | `I43_GetDcfDirAttr` |
| `8018569c` | `AppDcfGetExtension` | 28 | Short; only call is to `ApsDcfGetExtension` | `ApsDcfGetExtension` | — |
| `801856b8` | `AppDcfGetFilePath` | 32 | Short; only call is to `ApsDcfGetFilePath` | `ApsDcfGetFilePath` | `IndexDrawObject`, `DirectImageOpen`, `FileOperation`, `GetObjectPath`, `AppMediaGetFilePath` +18 |
| `801856d8` | `AppDcfUpdateLastObject` | 8 | Short; only call is to `ApsDcfUpdateLastObject` | `ApsDcfUpdateLastObject` | `FileOperation`, `MediaMount`, `ClipWriterPreCapture`, `ApsMultiSaveDeleteFile` |
| `801856e0` | `AppDcfGetPosition` | 8 | Short; only call is to `ApsDcfGetPosition` | `ApsDcfGetPosition` | — |
| `801856e8` | `AppDcfRemoveDirectory` | 8 | Short; only call is to `ApsDcfRemoveDirectory` | `ApsDcfRemoveDirectory` | — |
| `801856f0` | `AppDcfSeek` | 28 | Short; only call is to `ApsDcfSeek` | `ApsDcfSeek` | `AppFoSetLockStatusAll`, `FileOperation`, `AppSetCurrentObject`, `AppDpofGetFilePath`, `PtpDbSetProtected` +3 |
| `8018570c` | `AppDcfWaitWindowCreated` | 28 | Short; only call is to `ApsDcfWaitForWindowCreation` | `ApsDcfWaitForWindowCreation` | `MediaMount` |
| `80185728` | `AppDcfCreateNewDirNumber` | 304 | Texts: `\DCIM`, `Folder creation failed`, `The folder is already present!` +1. Data: `chAppDirFreeChars` | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfGetRootHandle`, `AppMediaGetCurrentHandle`, `_fx_directory_create` +4 | `DirectDcfDirectoryCreate` |
| `80185858` | `AppDcfSetLockStatusAllinDirNumber` | 228 |  | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfGetRootHandle`, `DcfGetFirst`, `DcfLockAll` +1 | `DirectDcfSetLockStatusAllinDirNumber` |
| `8018593c` | `AppDcfDeleteAllinDirNumber` | 256 | Texts: `AppDcfDeleteAllinDirNumber DcfDeleteAll failed`, `AppDcfDeleteAllinDirNumber hNewDir == NULL` | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfGetRootHandle`, `DcfGetFirst`, `DcfDeleteAll` +4 | `DirectDcfDeleteAllinDirNumber` |

## Between Zcam/Commands/AppDcf.c and Zcam/Services/DirectMovie/ApsAvAudio.c

4 functions, `80185a3c` to `80185b74`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80185a3c` | `IsAvAudioPlaying` | 12 | Returns `bAvAudioPlaying` | — | `AvAudioDecodeBuffer`, `ThreadAvAudioPlayDecoder`, `ThreadAvAudioPlayDecoderToDram`, `AvAudioPlayReader` |
| `80185a48` | `AvAudioPlaying` | 12 | Sets `bAvAudioPlaying` | — | `AvAudioPlayOnError`, `ThreadAvAudioPlayDecoder`, `ThreadAvAudioPlayDecoderToDram`, `AvAudioPlayReader` |
| `80185a54` | `AvAudioDecodeBuffer` | 288 | Calls through a pointer | `IsAvAudioPlaying`, `AvGetCodecDecodeAudioFn` | `ThreadAvAudioPlayDecoder`, `ThreadAvAudioPlayDecoderToDram` |
| `80185b74` | `AvAudioPlayOnError` | 128 | Texts: `AV AUDIO ERROR: %s`. Data: `_libc_data` | `fprintf`, `AvAudioPlaying`, `_tx_queue_send`, `_tx_event_flags_set` | `ThreadAvAudioPlayDecoder` |

## Playback audio

1 function, `80186afc` to `80186afc`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80186afc` | `BrowseAudioInit` | 8 | Empty: does nothing | — | `BrowseOnActive` |

## Zcam/Servers/Browse/Audio/Audio.c

4 functions, `80186b04` to `80186f90`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80186b04` | `BrowseAudioPlayMain` | 360 |  | `PoolCallocEx`, `AppMediaGetCurrentHandle`, `AppMediaGetCurrentIdFunc`, `AppGetCurrentObject`, `ApsDcfGetFilePath` +5 | via pointer: `BrowseAudioStart` |
| `80186c6c` | `BrowseAudioRecordMain` | 620 | Data: `uiAppDcfNumberingMode` | `AppMediaGetCurrentHandle`, `PoolFreeEx`, `AppMediaGetCurrentIdFunc`, `AppGetCurrentObject`, `ApsDcfGetFilePath` +9 | via pointer: `BrowseAudioStart` |
| `80186ed8` | `BrowseAudioPlayAvAudio` | 184 | Data: `pfApsAvAudioPlay` | `PoolFreeEx`, `HostPostMessage`, `AppResourceGetPath` | via pointer: `BrowseAudioStart` |
| `80186f90` | `BrowseAudioStart` | 412 | Texts: `BrowseAudioStart`, `Browse Audio` | `Printf_B`, `PoolAllocEx`, `OsThreadCreateEx`, `strlen`, `memcpy` +1 | `BrowseOnAudio`, `BrowseAudioDumpMain`, `PlayRecord` |

## Between Zcam/Servers/Browse/Audio/Audio.c and Zcam/Algorithms/Ae/Ae.c

17 functions, `8018712c` to `801879c8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8018712c` | `BrowseAudioEnd` | 8 | Empty: does nothing | — | `BrowseOnActive` |
| `80187134` | `BrowseAudioSeek` | 8 | Short; only call is to `ApsWavSetSeekOffset` | `ApsWavSetSeekOffset` | `BrowseOnAudio` |
| `8018713c` | `BrowseAudioDumpMain` | 12 | Short; only call is to `BrowseAudioStart` | `BrowseAudioStart` | via pointer: `BrowseAudioDumpInit` |
| `80187148` | `BrowseAudioDumpInit` | 52 |  | `AudioSetAttribute` | `AppSetParamLong` |
| `8018717c` | `StillAwb1Main` | 196 | Texts: `Awb1 process terminating !!!`. Data: `bAaaAbort`, `txAaaEvents` | `Awb1PreviewOpen`, `StatisticsGetNextType`, `Awb1PreviewProcess`, `Awb1PreviewClose`, `_tx_event_flags_set` +1 | via pointer: `StillAaaStart` |
| `80187240` | `StillAfMain` | 188 | Texts: `Af process terminating !!!`. Data: `bAaaAbort`, `txAaaEvents` | `AfStatPreviewOpen`, `StatisticsGetNextType`, `AfStatPreviewProcess`, `AfStatPreviewClose`, `_tx_event_flags_set` +1 | via pointer: `StillAaaStart` |
| `801872fc` | `StillHistMain` | 188 | Texts: `Histogram process terminating !!!`. Data: `bAaaAbort`, `txAaaEvents` | `HistStatPreviewOpen`, `StatisticsGetNextType`, `HistStatProcessFrame`, `HistStatPreviewClose`, `_tx_event_flags_set` +1 | via pointer: `StillAaaStart` |
| `801873b8` | `StillAaaStart` | 392 | Texts: `AaaEvents`, `Aaa`, `AaaAwb` +3. Data: `txAaaEvents`, `uiStillAaaState`, `bAaaActive` +2 | `SensorGetCaps`, `_tx_event_flags_create`, `OsThreadCreateEx` | `StillOnActive` |
| `80187540` | `StillAaaStop` | 20 | Data: `bAaaAbort` | — | `StillOnModeEnd` |
| `80187554` | `StillAaaWaitForTermination` | 164 | Data: `bAaaActive`, `txAaaEvents` | `SensorGetCaps`, `_tx_event_flags_get`, `_tx_event_flags_delete`, `ApsPipePost` | `StillOnModeEnd` |
| `801875f8` | `HandleAwbStatisticsFrame` | 240 | Texts: `Point calibrated to: R%d Gr%d B%d Gb%d`. Data: `bAwbCalibration` | `AwbPreviewProcess`, `AwbIsEnabled`, `AppCheckBootEvent`, `StillOnSetWbScalers`, `Printf_B` +1 | `StillAwbMain`, `StillAaaMain` |
| `801876e8` | `StillAwbMain` | 176 | Texts: `Awb process terminating !!!`. Data: `bAaaAbort`, `txAaaEvents` | `AwbPreviewOpen`, `StatisticsGetNextType`, `HandleAwbStatisticsFrame`, `AwbPreviewClose`, `_tx_event_flags_set` +1 | via pointer: `StillAaaStart` |
| `80187798` | `StillAaaMain` | 340 | Texts: `AAA process terminating !!!`. Data: `bAaaAbort`, `txAaaEvents` | `AePreviewOpen`, `StatisticsGetNextType`, `AfStatPreviewProcess`, `AePreviewClose`, `_tx_event_flags_set` +6 | via pointer: `StillAaaStart` |
| `801878ec` | `Init` | 188 | Data: `sInputDevicePwrState`, `sInputDeviceCtrlPwrState`, `uiInputDeviceCount` +1 | — | in a table: `sInputDeviceCtrlPwrState` |
| `801879a8` | `Read` | 20 |  | — | in a table: `sInputDeviceCtrlPwrState` |
| `801879bc` | `SendMessage` | 12 | Short; only call is to `HostPostMessage` | `HostPostMessage` | in a table: `sInputDeviceCtrlPwrState` |
| `801879c8` | `StartRepeat` | 8 | Always returns 0 | — | in a table: `sInputDeviceCtrlPwrState` |

## Zcam/Algorithms/Ae/Ae.c

6 functions, `801879d0` to `80188138`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801879d0` | `AeInit` | 684 | Texts: `A:\AE.BIN`. Data: `sAe`, `sAeTables` | `HceGetResourceTable`, `AppResourceRead`, `StatisticsRegisterProcessFuncCapture`, `memcpy`, `PoolAllocEx` | `StillOnInit` |
| `80187c7c` | `AePreviewOpen` | 320 | Data: `sAe`, `bAeCollectRgb`, `bFirstAeFrame` +7 | `PoolAllocEx`, `StatisticsOpen` | `StillAaaMain`, `Statistics` |
| `80187dbc` | `AeGetAeMode` | 12 | Returns `sAe` | — | `StillAaaMain`, `AePreviewProcess`, `Statistics` |
| `80187dc8` | `AeInitGetSampleLines` | 20 | Data: `uiAeLinesTotal`, `uiAeLinesReady` | — | `AePreviewProcess`, `AeCaptureProcessFrame` |
| `80187ddc` | `AePreviewProcess` | 860 | Texts: `skip exp: %d %d %d %d`, `AE aborted`, `e - %d (%d) (%d%c)`. Data: `bStatDebug`, `sAe`, `bFirstAeFrame` +8 | `SensorGetAeMode`, `SensorGetCurrentFrame`, `Printf_B`, `AeProcessFrame`, `AeGetAeMode` +5 | `StillAaaMain`, `Statistics` |
| `80188138` | `AePreviewClose` | 104 | Data: `hAeStat`, `puiAeSumGrid`, `puwAeCountGrid` | `GetAeStatisticsMutex`, `StatisticsClose`, `PutAeStatisticsMutex`, `PoolFreeEx` | `StillAaaMain`, `Statistics` |

## Between Zcam/Algorithms/Ae/Ae.c and Zcam/Commands/AppIndex.c

16 functions, `801881a0` to `80188494`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801881a0` | `AeConfigAeParams` | 24 | Data: `sAe` | — | `StillOnSetAeParams` |
| `801881b8` | `AeSetPreviewExpLimit` | 44 | Data: `sAe` | — | `StillOnSetExposureLimits` |
| `801881e4` | `AeSetCaptureExpLimit` | 76 | Data: `sAe` | — | `StillOnSetExposureLimits` |
| `80188230` | `AeGetWall` | 12 | Returns `uiAeWall` | — | `StillOnGetWall` |
| `8018823c` | `AeGetEvStep` | 12 | Returns `wAeEvStep` | — | `StillOnGetEvStep` |
| `80188248` | `AeSetExpDeviation` | 12 | Sets `sAe+0x18` | — | `StillOnSetExposureDeviation` |
| `80188254` | `AeSetAeMode` | 12 | Sets `sAe` | — | `StillOnSetAeMode` |
| `80188260` | `AeSetAgcMode` | 12 | Sets `sAe+0xa` | — | `StillOnSetAgcMode` |
| `8018826c` | `AeGetAgcMode` | 12 | Returns `sAe+0xa` | — | `StillAaaMain`, `StillOnSetExposure`, `Statistics` |
| `80188278` | `AeGetLumaHistogram` | 116 | Data: `uwAeHistogram` | — | `StillOnGetHistogram` |
| `801882ec` | `AeSetStrobeMode` | 12 | Sets `sAe+0x2e` | — | `StillOnSetStrobeMode` |
| `801882f8` | `AeSetCollectRgb` | 12 | Sets `bAeCollectRgb` | — | `AppSetParamLong` |
| `80188304` | `AeGetSampleLine` | 292 | Texts: `AE aborted`. Data: `uiAeLinesReady`, `hAeStat`, `uiAeLinesTotal` | `StatisticsRead`, `StatisticsGetCaps`, `SensorClearEvent`, `Printf_B` | — |
| `80188428` | `AeCaptureProcessFrame` | 60 |  | `AeInitGetSampleLines`, `AeOpenProcessFrameCapture` | via pointer: `AeInit` |
| `80188464` | `AppIndexShift` | 48 | Short; only call is to `ApsPipePost` | `ApsPipePost` | `I43_ThumbnailShiftUp`, `I43_ThumbnailShiftDown`, `OnThumbnailShiftUp`, `OnThumbnailShiftDown` |
| `80188494` | `AppIndexGetFirst` | 24 | Short; only call is to `ApsPipeSend` | `ApsPipeSend` | `I43_GetFirstThumbnail`, `OnGetFirstThumbnail` |

## Zcam/Commands/AppIndex.c

1 function, `801884ac` to `801884ac`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801884ac` | `AppIndexConfig` | 140 |  | `PoolAllocEx`, `ApsPipeSend` | `I43_ConfigThumbnail`, `OnConfigThumbnail` |

## Between Zcam/Commands/AppIndex.c and Zcam/Api/ApiMedia.c

26 functions, `80188538` to `80188c08`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80188538` | `I43_SetDisplayMode` | 32 | Short; only call is to `AppLayerShow` | `AppLayerShow` | `HCE_SetDisplayMode`, `S_ControlLcdon`, `InitPreBootProc2`, `HCE_ChangeHCEMode`, `UI_PB_Draft_Select` |
| `80188558` | `I43_SetVideoFormat` | 36 | Short; only call is to `AppSelectDisplay` | `AppSelectDisplay` | `InitPreBootProc2`, `MonitorPowerKillall`, `MonitorDlcd`, `MonitorNtsc`, `MonitorPal` +5 |
| `8018857c` | `I43_SetDisplayOsd` | 36 | Short; only call is to `AppSelectDisplayOsd` | `AppSelectDisplayOsd` | — |
| `801885a0` | `I43_SetVideoStd` | 108 |  | `AppSelectDisplay` | `InitPreBootProc2`, `MonitorNtsc`, `MonitorPal`, `Init_HmCreate`, `Display_SetVideoFormat` +1 |
| `8018860c` | `I43_DisplayConnect` | 28 | Short; only call is to `AppDisplayConnect` | `AppDisplayConnect` | — |
| `80188628` | `I43_PlaybackZoom` | 44 | Short; only call is to `AppPlaybackZoom` | `AppPlaybackZoom` | `ImageDZoom_Out`, `refresh_zoom` |
| `80188654` | `I43_DisplayWindow` | 56 |  | `AppDisplayWindow` | `SetDisplayWindow`, `ChangeSizeAtDriveMode`, `ViewImage_DrawScreen`, `Animation_Move`, `PB_set_display_window` +1 |
| `8018868c` | `I43_TuneDisplay` | 40 | Short; only call is to `AppTuneDisplay` | `AppTuneDisplay` | `InitPreBootProc2`, `Init_HmCreate`, `Display_SetVideoFormat`, `SetVideoOut` |
| `801886b4` | `I43_GetDramImgParams` | 48 | Short; only call is to `AppGetDramImgParams` | `AppGetDramImgParams` | `DCM_Color_Extract`, `Set_SlideshowMode`, `ImageDisplay_GetData`, `SetIMG_ToUSP`, `Image_GetYData` +1 |
| `801886e4` | `I43_DisplayAction` | 164 | Calls through a pointer | `AppOsdEstimateDisplayWindow`, `AppOsdCommit`, `DisplayResourceLock`, `DisplayResourceUnlock`, `AppOsdCleanup` | — |
| `80188788` | `I43_ConfigVideoOutput` | 32 | Short; only call is to `AppConfigVideoOuput` | `AppConfigVideoOuput` | — |
| `801887a8` | `I43_DisplaySetAttr` | 40 | Short; only call is to `AppDisplaySetAttr` | `AppDisplaySetAttr` | — |
| `801887d0` | `I43_DisplayGetAttr` | 40 | Short; only call is to `AppDisplayGetAttr` | `AppDisplayGetAttr` | — |
| `801887f8` | `I43_ConfigThumbnail` | 96 |  | `AppIndexConfig` | `HCE_ThumbnailsConstructor` |
| `80188858` | `I43_ThumbnailShiftUp` | 32 | Short; only call is to `AppIndexShift` | `AppIndexShift` | `ctrl_speedy_shift` |
| `80188878` | `I43_ThumbnailShiftDown` | 36 | Short; only call is to `AppIndexShift` | `AppIndexShift` | `ctrl_speedy_shift` |
| `8018889c` | `I43_GetFirstThumbnail` | 44 | Short; only call is to `AppIndexGetFirst` | `AppIndexGetFirst` | `ctrl_speedy_shift`, `HCE_ThumbnailsConstructor`, `restore_thumbnail` |
| `801888c8` | `I43_SetDCFFreeChars` | 40 | Short; only call is to `AppDcfSetFreeChars` | `AppDcfSetFreeChars` | `DCF_Init` |
| `801888f0` | `I43_SetDCFSearchChars` | 40 | Short; only call is to `AppDcfSetSearchChars` | `AppDcfSetSearchChars` | — |
| `80188918` | `I43_SetNextDCFKey` | 68 | Texts: `I43_SetNextDCFKey` | `AppDcfSetNextKey`, `Printf_B` | `Cmd_Set`, `DCF_RecalculateDCFKey` |
| `8018895c` | `I43_GetDCFInfo` | 72 | Texts: `I43_GetDCFInfo` | `AppDcfGetObjectInfo`, `Printf_B` | `AudioPlayerThr`, `DCM_InsertFile`, `ViewImage_DrawScreen`, `ImageEdit_Save`, `PB_CopyFile` +31 |
| `801889a4` | `I43_GetStorageMediaStatus` | 184 | Texts: `I43_GetStorageMediaStatus - %d` | `AppMediaGetStatus`, `Printf_B` | — |
| `80188a5c` | `I43_GetStorageMediaStatusEx` | 172 | Texts: `I43_GetStorageMediaStatusEx - %d` | `AppMediaGetStatus`, `Printf_B` | `LogFile_Type_Format`, `PM_CheckMCPError`, `DCMSync::selectCluster(DCM_LIST)`, `GetMediaStatus_forCapture`, `GetMediaStatus` |
| `80188b08` | `I43_GetStorageOtherMediaStatus` | 124 | Texts: `I43_GetStorageOtherMediaStatus - %d` | `AppOtherMediaGetStatus`, `Printf_B` | `Recycle_DeleteFile` |
| `80188b84` | `I43_GetStorageMediaGeometry` | 132 |  | `AppMediaGetGeometry` | — |
| `80188c08` | `I43_GetStorageMediaGeometryEx` | 64 |  | `AppMediaGetGeometry` | `InitDeviceStores`, `GetStorageInfo`, `GetAvailableShot` |

## Zcam/Api/ApiMedia.c

15 functions, `80188c48` to `80189210`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80188c48` | `I43_GetFileAttributes` | 228 | Texts: `I43_GetFileAttributes - OK`. Data: `bUseOptimizedFileAttributesAccess` | `AppMediaGetFilePath`, `AppMediaGetCurrentIdFunc`, `AppFileGetAttributes`, `Printf_B` | `PB_CopyFile`, `Restoration`, `Recycle_DeleteFile`, `control_avi`, `IsCardAvailable` |
| `80188d2c` | `I43_GetFileAttributesEx` | 244 | Texts: `I43_GetFileAttributes - OK`. Data: `bUseOptimizedFileAttributesAccess` | `AppMediaGetFilePath`, `AppMediaGetCurrentIdFunc`, `AppFileGetAttributes`, `strcpy`, `Printf_B` | `DateSort_GetFileDate`, `Get_ImagePath`, `Get_ImageDate` |
| `80188e20` | `I43_FileOperation` | 120 | Texts: `I43_FileOperation FAIL - 0x%x` | `AppFileOperation`, `Printf_B` | `FileOp`, `MonitorFoDeleteAll`, `PB_CopyFile`, `delete_single`, `Delete_AllImage` +5 |
| `80188e98` | `I43_FileListOperation` | 220 | Texts: `I43_FileListOperation  %d %d`, `I43_FileListOperation FAIL - 0x%x` | `Printf_B`, `AppFileListOperation` | — |
| `80188f74` | `I43_GetFirstFileAttribute` | 140 | Texts: `I43_GetFirstFileAttribute - OK` | `AppMediaGetCurrentIdFunc`, `AppFileGetAttributes`, `Printf_B` | — |
| `80189000` | `I43_GetNextFileAttribute` | 140 | Texts: `I43_GetNextFileAttribute - OK` | `AppMediaGetCurrentIdFunc`, `AppFileGetAttributes`, `Printf_B` | — |
| `8018908c` | `I43_MountStorageMedia` | 56 |  | `AppMediaMount` | `OIS_DownloadFW`, `Mount_P2`, `PM_CheckMCPError`, `Sub_Cmd_Delete_AllImage_ForBurnIn`, `Cmd_DataCopy` +15 |
| `801890c4` | `I43_MountStorageMediaEx` | 56 |  | `AppMediaMount` | `MonitorMountX`, `Card_Mount` |
| `801890fc` | `I43_DisMountStorageMedia` | 48 | Texts: `I43_DisMountStorageMedia` | `AppMediaDismount`, `Printf_B` | `HcePtpMediaRemountRequest` |
| `8018912c` | `I43_FormatStorageMedia` | 64 | Texts: `I43_FormatStorageMedia %d` | `AppMediaFormat`, `Printf_B` | `MonitorFormat`, `IsAbleToCopy`, `PM_CheckMCPError`, `TM_MainFCTFormatResidentMem`, `TM_FormatExtMedia` +3 |
| `8018916c` | `I43_MediaRefresh` | 40 | Short; only call is to `AppMediaRefresh` | `AppMediaRefresh` | — |
| `80189194` | `I43_RegisterMedia` | 40 | Short; only call is to `AppMediaRegister` | `AppMediaRegister` | — |
| `801891bc` | `I43_RegisterResourceMedia` | 44 | Texts: `I43_RegisterResourceMedia` | `AppResourceMediaRegister`, `Printf_B` | — |
| `801891e8` | `I43_UpgradeFlashFromCard` | 40 | Short; only call is to `AppUpgradeFlashFromCard` | `AppUpgradeFlashFromCard` | `TM_MainFCTUpgradeFirmware`, `FirmwareUpgrade`, `FirmwareUpgradeStandard` |
| `80189210` | `I43_GetDcfDatabaseInfo` | 216 | Texts: `I43_GetDcfDatabaseInfo - %d` | `AppGetDcfDatabaseInfo`, `Printf_B`, `PoolAllocEx`, `memcpy`, `PoolFreeEx` | `DCMSync::SyncFolder()` |

## Between Zcam/Api/ApiMedia.c and Zcam/Commands/AppFo.c

2 functions, `801892e8` to `80189314`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801892e8` | `I43_SetMediaAttr` | 44 | Short; only call is to `AppSetMediaAttr` | `AppSetMediaAttr` | — |
| `80189314` | `I43_GetMediaAttr` | 44 | Short; only call is to `AppGetMediaAttr` | `AppGetMediaAttr` | `MonitorMediaID`, `MonitorMediaType`, `MonitorMediaWP`, `MonitorMediaST` |

## Zcam/Commands/AppFo.c

10 functions, `80189340` to `8018ac1c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80189340` | `AppFoSetLockStatusAll` | 88 |  | `ApsDcfSetLockStatusAll`, `AppMediaGetCurrentIdFunc`, `AppDcfSeek` | `FileOperation` |
| `80189398` | `AppFoDirErase` | 244 | Texts: `Content removed successfully`, `Content removed error` | `AppMediaGetCurrentHandle`, `_fx_directory_default_get`, `ApsDcfGetPathByName`, `_fx_directory_delete`, `ApsDcfRemoveAllFromDirectory` +3 | `FileOperation` |
| `8018948c` | `AppFoFileErase` | 620 | Data: `bFoDcfDeleteEmptyDirectory` | `AppDcfGetCurrentHandle`, `AppMediaGetCurrentHandle`, `PoolAllocEx`, `DcfMakePath`, `DcfGetInfo` +7 | `FileOperation`, `ClipWriterPreCapture`, `ApsMultiSaveDeleteFile` |
| `801896f8` | `AppFoFileCopy` | 2864 | Data: `uwAppMaxFileNum`, `uwAppMaxDirNum`, `uiMaxNumberFilesInFolder` +6 | `AppMediaGetCurrentIdFunc`, `AppMediaGetCurrentHandle`, `AppDcfGetCurrentHandle`, `DcfGetRootHandle`, `PoolCallocEx` +27 | `FileOperation` |
| `8018a228` | `FileOperation` | 2088 | Texts: `%03d%.5s`. Data: `bAsyncFileOper`, `bAppMaxDirNumForced`, `uwAppMaxDirNum` +4 | `AppMediaGetCurrentIdFunc`, `AppMediaGetCurrentHandle`, `AppDcfGetCurrentHandle`, `AppDcfGetRootName`, `_fx_directory_create` +34 | `AsyncFileOperation`, `AppFileOperation` |
| `8018aa50` | `FileListOperation` | 276 | Texts: `List operations with directories is not supporte…` | `AppMediaGetCurrentHandle`, `AppDcfGetRootName`, `_fx_directory_create`, `_fx_media_flush`, `Printf_B` +2 | `AsyncFileListOperation`, `AppFileListOperation` |
| `8018ab64` | `AsyncFileOperation` | 8 | Short; only call is to `FileOperation` | `FileOperation` | via pointer: `AppFileOperation` |
| `8018ab6c` | `AppFileOperation` | 104 | Texts: `FileOperation`. Data: `bAsyncFileOper` | `FileOperation`, `OsThreadCreateEx` | `I43_FileOperation`, `OnFileOperation` |
| `8018abd4` | `AsyncFileListOperation` | 72 |  | `FileListOperation`, `PoolFreeEx` | via pointer: `AppFileListOperation` |
| `8018ac1c` | `AppFileListOperation` | 248 | Texts: `FileListOperation`. Data: `bAsyncFileOper` | `FileListOperation`, `PoolCallocEx`, `OsThreadCreateEx` | `I43_FileListOperation` |

## Between Zcam/Commands/AppFo.c and Zcam/Commands/AppGraphic.c

10 functions, `8018ad14` to `8018b5d4`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8018ad14` | `AppWbSetMode` | 48 | Short; only call is to `ApsPipeSend` | `ApsPipeSend` | `I43_SetWBMode`, `MonitorSetAwbMode`, `OnSetWbMode` |
| `8018ad44` | `AppWbSetValues` | 80 |  | `ApsPipeSend` | `I43_SetWBValues`, `I43_SetWBValuesEx`, `MonitorSetWbScalers`, `OnSetWbValues` |
| `8018ad94` | `AppSetAwbCtc` | 48 | Short; only call is to `ApsPipeSend` | `ApsPipeSend` | `I43_SetAWBCTC`, `OnSetAwbCtc` |
| `8018adc4` | `AppSetAwbCtLut` | 52 |  | `ApsPipeSend` | `I43_LoadAwbCtLut`, `OnLoadAwbCtLut` |
| `8018adf8` | `AppSetAwbWeightLuts` | 64 |  | `AwbSetDLut`, `AwbSetYLut` | `I43_SetAWBWeightLUTs`, `OnSetAwbWeightLuts` |
| `8018ae38` | `AppGetWhiteBalance` | 108 |  | `ApsPipeSend` | `I43_GetWBValues`, `MonitorGetWbScalers`, `StillMpeg4Main`, `OnGetWhiteBalance` |
| `8018aea4` | `StillCalibrationStart` | 76 | Texts: `Calibration` | `OsThreadCreateEx` | `StillStartMode` |
| `8018aef0` | `StillCalibrationHandler` | 304 |  | `LscCalib`, `DpcCalib`, `CaptureGetCaps`, `SensorGetExposure`, `SensorGetGain` +2 | `StillCalibrationMain` |
| `8018b020` | `StillCalibrationMain` | 1460 | Texts: `TEST_MASK_SENSOR_AVERAGE not support on C10`, `&sFrame: %d %d %d %d %d %d 0x%X`. Data: `sStillRawFrame`, `uiStillFlip`, `sGetImage` +6 | `CaptureGetCaps`, `SensorGetCaps`, `StatisticsSetRequest`, `HostPostMessage`, `AppSetStatusMode` +25 | via pointer: `StillCalibrationStart` |
| `8018b5d4` | `AppGrDecodeFileType` | 288 | Calls through a pointer | — | `AppGrLoadImageFile`, `AppGrDrawFileEx`, `AppGrQuasiLoadFile` |

## Zcam/Commands/AppGraphic.c

16 functions, `8018b6f4` to `8018c834`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8018b6f4` | `AppGrLoadImageFile` | 280 | Data: `byTotalLoadImageID` | `AppGrDecodeFileType`, `ApsLoadObject`, `PoolFreeEx` | `I43_PreLoadFile`, `DirectPreLoadFile`, `DirectPreLoadFileEx` |
| `8018b80c` | `AppGrDrawImageID` | 188 | Data: `psLoadImageBuff`, `byTotalLoadImageID`, `hdcAppGr` | `GdiDrawJpeg` | `I43_PreLoadDraw`, `I43_PreLoadDrawEx` |
| `8018b8c8` | `AppGrDrawAlpha` | 976 |  | `GdiGetJpegDrawOffset`, `GdiMapAllPoints`, `GdiMapVirtualCoord`, `GdiScaleByInvisibleFrame`, `GdiGetDrawFileKeepAspectRatio` +4 | `AppGrDrawFileEx` |
| `8018bc98` | `AppGrIDConfig` | 368 | Data: `byTotalLoadImageID`, `psLoadImageBuff` | `PoolFreeEx`, `PoolCallocEx` | `I43_PreLoadConfig`, `DirectPreLoadConfig`, `DirectPreLoadConfigEx` |
| `8018be08` | `AppGrDrawFileEx` | 624 | Data: `uwGrFlipUd`, `hdcAppGr` | `AppGrDecodeFileType`, `ApsLoadObject`, `GdiDrawJpeg`, `PoolFreeEx`, `ApsFlipFrameBuffer` +3 | `I43_DrawFileEx`, `AppGrDrawFile` |
| `8018c078` | `AppGrDrawFile` | 60 |  | `AppGrDrawFileEx` | `I43_DrawFile`, `OnDrawFile` |
| `8018c0b4` | `AppGrDrawShape` | 368 | Data: `hdcAppGr` | `GdiDrawFilledRoundFrame`, `GdiGetBrushColor`, `GdiFillRect`, `GdiGetPenColor`, `GdiDrawFrame` +4 | `I43_DrawShape`, `OnDrawShape` |
| `8018c224` | `AppGrDrawGraphics` | 320 | Data: `hdcAppGr`, `hdcAppOsd` | `GdiDrawLine`, `GdiGetBrushColor`, `GdiDrawPoly`, `GdiGetPenColor`, `GdiSetPixel` | `I43_DrawGraphics`, `I43_OsdDrawGraphics` |
| `8018c364` | `AppGrSetGdaEx` | 368 | Calls through a pointer | `GdiSetJpegDrawOffset`, `GdiSetTextColor`, `GdiSetBrushColor`, `GdiSetTextSize`, `GdiSetBorder` +6 | `AppGrSetGda` |
| `8018c4d4` | `AppGrSetGda` | 212 | Data: `hdcAppGr`, `sDcYuv`, `sDcYuv4` | `AppGrSetGdaEx` | `I43_SetGDA`, `OnSetGda` |
| `8018c5a8` | `AppGrDrawText` | 64 | Data: `hdcAppGr` | `GdiTextOut` | `I43_DrawText`, `OnDrawText` |
| `8018c5e8` | `AppGrDrawTextId` | 72 | Data: `hAppZst`, `hdcAppGr` | `GdiTextOutId` | `I43_DrawTextID`, `OnDrawTextId` |
| `8018c630` | `AppGrDrawYuvBuffer` | 72 | Data: `hdcAppGr` | `GdiDrawJpeg` | `DirectDrawYuvBuffer` |
| `8018c678` | `AppGrQuasiLoadFile` | 140 |  | `AppGrDecodeFileType`, `ApsQuasiLoadObject` | `I43_QuasiLoadFile` |
| `8018c704` | `AppGrStringPreLoadConfig` | 304 | Data: `byTotalStringPreloadId`, `phAppZst` | `GdiFreeZst`, `PoolFreeEx`, `PoolCallocEx` | `I43_StringPreLoadConfig` |
| `8018c834` | `AppGrPreLoadStringFile` | 332 | Data: `byTotalStringPreloadId` | `PoolAllocEx`, `AppResourceGetPath`, `GdiLoadZstFile`, `PoolFreeEx`, `GdiSetPreloadStatus` +1 | `I43_StringPreLoadFile` |

## Between Zcam/Commands/AppGraphic.c and Zcam/Services/File/ApsLoadObject.c

27 functions, `8018c980` to `8018dac0`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8018c980` | `AppGrUsePreLoadedString` | 160 | Data: `phAppZst`, `byTotalStringPreloadId` | `GdiGetPreloadStatus`, `GdiFreeZst` | `I43_UsePreLoadedString` |
| `8018ca20` | `I43_CaptureAudioMessage` | 32 | Short; only call is to `AppAudioRecordMessage` | `AppAudioRecordMessage` | `AudioComm_RecordAudioMessage` |
| `8018ca40` | `I43_StopRecording` | 64 |  | `AppAudioStop` | `AuidoComm_RecordStop` |
| `8018ca80` | `I43_AudioConfig` | 44 | Short; only call is to `AppAudioConfig` | `AppAudioConfig` | — |
| `8018caac` | `I43_PlayAudioMessage` | 32 | Short; only call is to `AppAudioPlayMessage` | `AppAudioPlayMessage` | `AudioComm_PlayAudioMessage` |
| `8018cacc` | `I43_RecordPlayAudio` | 36 | Short; only call is to `AppRecordPlayAudio` | `AppRecordPlayAudio` | `AudioComm_RecordPlay` |
| `8018caf0` | `I43_Beep` | 36 | Short; only call is to `AppBeep` | `AppBeep` | `Af_DefocusWrite2E2PRom`, `AudioComm_Beep` |
| `8018cb14` | `I43_RecordPlayAudioByName` | 32 | Short; only call is to `AppRecordPlayAudio` | `AppRecordPlayAudio` | `AudioComm_PlayClip` |
| `8018cb34` | `I43_ConfigAudioAnnotation` | 40 | Short; only call is to `AppConfigureAudioAnnotation` | `AppConfigureAudioAnnotation` | — |
| `8018cb5c` | `I43_AudioAnnotationStop` | 32 | Short; only call is to `AppAudioAnnotationStop` | `AppAudioAnnotationStop` | — |
| `8018cb7c` | `I43_SelectAudioUnit` | 32 | Short; only call is to `AppSelectAudioUnit` | `AppSelectAudioUnit` | — |
| `8018cb9c` | `I43_GetCurrentAudioUnit` | 32 | Short; only call is to `AppGetCurrentAudioUnit` | `AppGetCurrentAudioUnit` | — |
| `8018cbbc` | `I43_ConfigAlc` | 32 | Short; only call is to `AppConfigAlc` | `AppConfigAlc` | — |
| `8018cbdc` | `I43_SetMemLocationPtr` | 112 | Texts: `I43_SetMemLocationPtr: wrong index %d`. Data: `pbyApiMemPtrs`, `uiApiMemSizes` | `Printf_B` | `AeSetExifInfo`, `Image_SetByName`, `get_width`, `get_length`, `get_bitspersample` +81 |
| `8018cc4c` | `StillImageProcessSet` | 176 | Data: `txStillImgMutex` | `_tx_mutex_get`, `_tx_mutex_put` | `StillPreviewStart`, `StillPreviewMain`, `StillOnActive`, `StillStreamMain` |
| `8018ccfc` | `StillSetImageProcessing` | 140 | Data: `pvImageProcessing` | `PathSetImageProcessing` | `StillImgProcessUpdate` |
| `8018cd88` | `StillSetImageProcessingHq` | 156 | Data: `pvIpuHqImageProcessing` | `PathSetImageProcessing` | `StillImgProcessUpdateHq` |
| `8018ce24` | `StillImgProcessUpdate` | 2096 | Data: `txStillImgMutex`, `byStillLscMode`, `ulDisplayFlipConf` | `_tx_mutex_get`, `PathSetImageProcConf`, `SensorGetLsConf`, `SensorSetLsMode`, `_tx_mutex_put` +1 | `DirectConvertRawToYuv`, `StillPreviewMain`, `StillMpeg4ImgProcessUpdate`, `StillMpeg4Main`, `StillStreamMain` +2 |
| `8018d654` | `StillImgProcessUpdateHq` | 444 | Data: `txStillImgMutex` | `_tx_mutex_get`, `PathImageProcessingEnable`, `_tx_mutex_put`, `StillSetImageProcessingHq` | `StillPreviewMain`, `StillMpeg4ImgProcessUpdate`, `StillMpeg4Main`, `StillStreamMain`, `StillCaptureImageProcessCreatePath` |
| `8018d810` | `StillImgProcessHqNrConvertFilterSize2Depth` | 112 | Data: `uiIpuHqImageProcessingEnable` | — | `StillImgProcessHqNrMode`, `StillCaptureCreateExtraPools`, `StillCaptureCreateIQBuffers` |
| `8018d880` | `StillImgProcessHqNrMode` | 148 | Data: `pvIpuHqImageProcessing`, `uiIpuHqImageProcessingEnable` | `StillImgProcessHqNrConvertFilterSize2De…` | `StillStreamMain`, `ApsMpegImgProcessHqNrMode`, `StillCaptureCreateIQBuffers`, `StillCaptureRawFromSensorEx`, `StillCaptureFrame` |
| `8018d914` | `StillImgProcessVBUpdate` | 8 | Always returns 1 | — | `StillPreviewMain`, `StillImageTuneIpuC10`, `StillCaptureImageProcessCreatePath` |
| `8018d91c` | `StillGetImgProcessHqEnable` | 268 | Data: `uiIpuHqImageProcessingEnable` | — | `ApsMpegImgProcessHqEnable` |
| `8018da28` | `AppGpioXlGrabInitial` | 112 | Data: `ulXlGpioInitial` | `GpioGroupGet` | in a table: `sSectionInit` |
| `8018da98` | `AppGpioXlGetInitial` | 12 | Returns `ulXlGpioInitial` | — | `AppGetParamLong` |
| `8018daa4` | `AppGpioWakeupEnable` | 28 | Short; only call is to `GpioPowerOnEnable` | `GpioPowerOnEnable` | — |
| `8018dac0` | `AppGpioThresholdConfig` | 28 | Short; only call is to `GpioThresholdConfig` | `GpioThresholdConfig` | `I43_ConfigGpioThreshold` |

## Zcam/Services/File/ApsLoadObject.c

5 functions, `8018dadc` to `8018e4ec`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8018dadc` | `GetObjectPath` | 316 | Texts: `specified file type doesn't match file extension…` | `AppMediaGetCurrentHandle`, `AppMediaGetCurrentIdFunc`, `AppDcfGetFilePath`, `AppDcfGetFileType`, `Printf_B` +1 | `ApsLoadObject`, `ApsQuasiLoadObject` |
| `8018dc18` | `LoadAvi` | 312 |  | `ApsAviLoad`, `BrowseGetMjpegDecodeFlags`, `ApsJpegDecode`, `PoolFreeEx` | `ApsLoadObject`, `ApsQuasiLoadObject` |
| `8018dd50` | `ApsProcessJpeg` | 1104 | Data: `uwImagePrescaleThresh`, `bCheckExifOrientation`, `byImageOrientation` | `ApsJpegDecode`, `PoolFreeEx`, `PathCreate`, `PathScaleBest`, `PathDestroy` +3 | `LoadJpeg`, `ApsLoadObject` |
| `8018e1a0` | `LoadJpeg` | 844 | Calls through a pointer | `ApsJpegLoad`, `ApsSwJpegDecodeFnGet`, `ApsProcessJpeg`, `memset`, `PoolAllocEx` +6 | `ApsLoadObject`, `ApsQuasiLoadObject` |
| `8018e4ec` | `ApsLoadObject` | 672 | Texts: `Image format unknown`, `Loading PNG failed`. Data: `sDcYuv` | `GetObjectPath`, `Printf_B`, `GdiLoadPngEx`, `GdiBitmapToImage`, `PoolFreeEx` +5 | `DrcProcessImageOld`, `ApsPastePhotoFrameOnImage`, `IndexDrawObject`, `DirectImageOpen2`, `AppGrLoadImageFile` +3 |

## Between Zcam/Services/File/ApsLoadObject.c and Zcam/Services/Ip/ApsDefPix.c

5 functions, `8018e78c` to `8018e994`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8018e78c` | `ApsQuasiLoadObject` | 300 |  | `GetObjectPath`, `ApsAvGetFirstFrame`, `LoadAvi`, `LoadJpeg` | `AppGrQuasiLoadFile` |
| `8018e8b8` | `DpcInit` | 56 | Texts: `DpcMutex`. Data: `txDpcMutex`, `bDpcInitialized` | `_tx_mutex_create` | `ApsDefPixFix`, `ApsDefPixPreloadTables` |
| `8018e8f0` | `DpcSetResourceIndexChar` | 44 | Short; only call is to `sprintf`. Texts: `%s%u.BIN` | `sprintf` | `CaptureDphcLoad` |
| `8018e91c` | `DpcWriteRes` | 120 | Texts: `%s%u.BIN`. Data: `byDefPixResWriteIndex` | `sprintf`, `AppResourceWrite` | `DpcCalib` |
| `8018e994` | `CreateDefPixRes` | 836 | Texts: `before defective pixels: 0x%x`, `x = 0x%x, y = 0x%x, val = 0x%04x`, `After defective pixels: 0x%x`. Data: `uiMaxRecheckThresh` | `PoolAllocEx`, `Printf_B`, `PoolFreeEx` | `DpcCalib` |

## Zcam/Services/Ip/ApsDefPix.c

10 functions, `8018ecd8` to `80190cd4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8018ecd8` | `DpcCalib` | 820 | Texts: `C:\DefectivePixVd`, `tivePixVd`, `PixVd` +6. Data: `psVideoDefPixTable`, `byVideoDefPixResIndex`, `uiVideoDefPixNum` +6 | `SensorGetCaps`, `sprintf`, `AppResourceRead`, `PoolAllocEx`, `CreateDefPixRes` +2 | `StillCalibrationHandler` |
| `8018f00c` | `SetRightOffsets` | 68 |  | — | `RebuildDpcTable` |
| `8018f050` | `CheckVerticalFix` | 380 |  | — | `RebuildDpcTable` |
| `8018f1cc` | `ApsPreLoadDpcResFile` | 440 | Texts: `C:\DefectivePixVd`, `C:\DefectivePixel`, `%s%u.BIN` +5. Data: `sDpcPreloadFileVideo`, `sDpcPreloadFileStill` | `sprintf`, `Printf_B`, `AppResourceRead`, `PoolAllocEx` | `AppSetParamLong` |
| `8018f384` | `ApsReleaseDpcResFile` | 304 | Texts: `C:\DefectivePixVd`, `C:\DefectivePixel`, `%s%u.BIN` +3. Data: `sDpcPreloadFileVideo`, `sDpcPreloadFileStill` | `sprintf`, `PoolFreeEx` | `AppSetParamLong` |
| `8018f4b4` | `ApsGetDpcResData` | 288 | Texts: `Invalid DPC resource file !!`. Data: `sDpcPreloadFileVideo`, `sDpcPreloadFileStill` | `Printf_B`, `PoolAllocEx`, `memcpy` | `CaptureDphcLoad` |
| `8018f5d4` | `RebuildDpcTable` | 2212 | Texts: `C:\DefectivePixVd`, `PixVd`, `efectivePixVd` +8. Data: `uiDefNameType`, `uiVideoDefPixNum`, `byCurrVideoDefPixResIndex` +8 | `memset`, `sprintf`, `strncmp`, `Printf_B`, `AppResourceRead` +6 | `ApsDefPixFix`, `ApsDefPixPreloadTables` |
| `8018fe78` | `ApsDefPixFix` | 3372 | Texts: `ApsDefPixFix`, `psDcFrame isn't NULL`, `Invalid first color in DPC` +6. Data: `bDpcInitialized`, `uiVideoDefPixNum`, `psVideoDefPixTable` +2 | `TimingMark`, `_tx_mutex_get`, `RebuildDpcTable`, `SensorGetCaps`, `_tx_mutex_put` +4 | `StillPreviewMain`, `RecorderProc`, `StillStreamMain`, `CaptureOnFileCreate` |
| `80190ba4` | `DumpDefPixels` | 304 | Texts: `%03d. X=%d Y=%d L=%d, R=%d V=%d`, `%03d. X=%d Y=%d L=%d, R=%d, C=%d V=%d`. Data: `uiVideoDefPixNum`, `psVideoDefPixTable`, `uiStillDefPixNum` +1 | `Printf_B` | — |
| `80190cd4` | `DpcUnloadTable` | 80 |  | `PoolFreeEx` | `ApsDefPixPreloadTables`, `ApsDefPixReleaseTables` |

## Between Zcam/Services/Ip/ApsDefPix.c and Zcam/Servers/Browse/Image/Image.c

4 functions, `80190d24` to `80190ebc`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80190d24` | `ApsDefPixPreloadTables` | 284 | Data: `bDpcInitialized`, `txDpcMutex`, `uiStillDefPixNum` +3 | `_tx_mutex_get`, `RebuildDpcTable`, `_tx_mutex_put`, `DpcUnloadTable`, `DpcInit` | `AppSetParamLong` |
| `80190e40` | `ApsDefPixReleaseTables` | 56 | Data: `psStillDefPixTable`, `uiStillDefPixNum`, `psVideoDefPixTable` +1 | `DpcUnloadTable` | `CaptureOnFileCreate` |
| `80190e78` | `ApsChangeDefResourceName` | 68 | Data: `uiDefNameType`, `byCurrStillDefPixResIndex`, `byCurrVideoDefPixResIndex` | — | `AppSetParamLong` |
| `80190ebc` | `Gcd` | 40 |  | — | `BrowseImageRedraw` |

## Zcam/Servers/Browse/Image/Image.c

16 functions, `80190ee4` to `801925b8`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80190ee4` | `BrowseReleaseImageBuffer` | 132 | Data: `hImageDc` | `PoolFreeEx`, `GdiSetBitmapBits`, `GdiDeleteDisplayContext` | `BrowseImageStart`, `BrowseImageEnd` |
| `80190f68` | `BrowseImageExitOnError` | 164 | Texts: `Image: Exit on error %d`. Data: `psCurrentOperateBuffer`, `bEditImageMode` | `Printf_B`, `PoolFreeEx`, `HostPostMessage`, `AppSetStatusInfo`, `ApsPipePost` | `BrowseImageMain` |
| `8019100c` | `BrowseImageAllocateDisplayBuffer` | 164 | Data: `pbyImageFb`, `uiImageFbCurrent` | `DisplayGetCaps`, `PoolAllocEx` | `BrowseImageStart` |
| `801910b0` | `BrowseImageReleaseDisplayBuffer` | 344 | Data: `pbyImageFb`, `uiImageFbCurrent`, `sOrgCurrentDisplayBuffer` | `PoolFreeEx` | `BrowseImageEnd` |
| `80191208` | `BrowseImageInit` | 212 | Texts: `Image`. Data: `sImageBuffers`, `bBrowseImageCentered`, `psCurrentOperateBuffer` +17 | `_tx_mutex_create` | `BrowseOnInit` |
| `801912dc` | `BrowseImageStart` | 400 | Texts: `BrowseImageStart`, `Main`, `Image` +1. Data: `sImageBuffers`, `bEditImageMode`, `psCurrentOperateBuffer` +1 | `Printf_B`, `SmdbModePhaseToId`, `SmdbSwitchToSlotMac`, `BrowseImageAllocateDisplayBuffer`, `OsThreadCreateEx` +3 | `BrowseStartMode`, `BrowseOnEditImageMode` |
| `8019146c` | `BrowseImageEnd` | 304 | Texts: `BrowseImageEnd`. Data: `psCurrentOperateBuffer`, `ptxPlaybackPip`, `bEditImageMode` +3 | `Printf_B`, `LayerGetHandle`, `LayerModeEnd`, `BrowseImageReleaseDisplayBuffer`, `BrowseReleaseImageBuffer` +4 | `BrowseEndMode`, `BrowseOnEditImageMode` |
| `8019159c` | `BrowseImageRedraw` | 1812 | Texts: `ctImageProcessint(): Image dimension must be eve…`. Data: `psCurrentOperateBuffer`, `uiImageFbCurrent`, `pbyImageFb` +9 | `DisplayGetCaps`, `LayerGetHandle`, `PipSetScaleRatio`, `StretchBltImage`, `PipModeGetActiveState` +14 | `BrowseImageShow`, `BrowseImageDoPip` |
| `80191cb0` | `BrowseImageSetDisplayWindow` | 200 | Data: `uiBrowseImageDisplaySizeX`, `uiBrowseImageDisplaySizeY`, `bBrowseImageKeepAr` +6 | — | `BrowseOnDisplayWindow` |
| `80191d78` | `BrowseImageShow` | 164 | Data: `txImageMutex` | `_tx_mutex_get`, `BrowseImageRedraw`, `_tx_mutex_put` | `BrowseOnImageZoom`, `BrowseOnDisplayWindow`, `BrowseOnEditImageRotateDisplay`, `BrowseOnEditImageShow`, `BrowseImageDoPip` +1 |
| `80191e1c` | `BrowseImageUpdate` | 324 | Data: `uiBrowseImageFormat`, `hImageDc`, `sDcYuv` | `PoolFreeEx`, `ApsCompressYuvImageBuffer`, `GdiGetDeviceCaps`, `GdiUpdateBitmap`, `GdiSelectBitmap` | `EditImageRotate`, `EditImageScale`, `EditImageCrop`, `BrowseOnImageZoom` |
| `80191f60` | `BrowseImageDoPip` | 1116 | Texts: `&sDisplayFrame: %d %d %d %d %d %d 0x%X`. Data: `_libc_data`, `bPipImageRedraw`, `pbyImageFbSavePip` +4 | `DisplayGetCaps`, `PoolAllocEx`, `fprintf`, `PipModeGetActiveState`, `_tx_mutex_get` +12 | via pointer: `BrowseImageActivatePip` |
| `801923bc` | `BrowseImageActivatePip` | 56 | Data: `ptxPlaybackPip` | `PipModeThreadControl` | `BrowseOnActivatePip` |
| `801923f4` | `BrowseSelectOperateBuffer` | 120 | Texts: `Select default image buffer`, `Select hidden image buffer`. Data: `sImageBuffers`, `psCurrentOperateBuffer` | `Printf_B` | `BrowseServer` |
| `8019246c` | `BrowseImageScale` | 332 |  | `PoolAllocEx`, `PathCreate`, `PathScaleBest`, `PathDestroy`, `PoolFreeEx` | `BrowseImageMain` |
| `801925b8` | `BrowseImageMain` | 1320 | Texts: `Image: Exit on abort`, `Fail to create the scaled backup buffer !`, `DirectImageSave(): File format is not supported!…` +1. Data: `sBrowseZoomPreScale`, `psCurrentOperateBuffer`, `bEditImageMode` +16 | `AppSetStatusMode`, `BrowseImageExitOnError`, `HostPostMessage`, `AppGetCurrentObject`, `ApsLoadObject` +18 | via pointer: `BrowseImageStart` |

## Between Zcam/Servers/Browse/Image/Image.c and Zcam/Commands/AppRsrc.c

9 functions, `80192ae0` to `80192bcc`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80192ae0` | `I43_CECConfig` | 40 | Short; only call is to `AppCecConfig` | `AppCecConfig` | — |
| `80192b08` | `I43_CECEnable` | 28 | Short; only call is to `AppCecEnable` | `AppCecEnable` | — |
| `80192b24` | `I43_CECEnableHdmi` | 40 | Short; only call is to `AppCecSetHdmi` | `AppCecSetHdmi` | — |
| `80192b4c` | `I43_CECSendCmd` | 28 | Short; only call is to `AppCecSendCmd` | `AppCecSendCmd` | — |
| `80192b68` | `I43_CECRegisterCmd` | 36 | Short; only call is to `AppCecRegisterCmd` | `AppCecRegisterCmd` | — |
| `80192b8c` | `I43_CECUnregisterCmd` | 28 | Short; only call is to `AppCecUnregisterCmd` | `AppCecUnregisterCmd` | — |
| `80192ba8` | `I43_CECDumpDebugBuf` | 8 | Short; only call is to `AppCecDumpDbgBuf` | `AppCecDumpDbgBuf` | `HceSysHaltHandler` |
| `80192bb0` | `I43_CECSetAttr` | 28 | Short; only call is to `AppCecSetAttr` | `AppCecSetAttr` | — |
| `80192bcc` | `I43_CECGetAttr` | 28 | Short; only call is to `AppCecGetAttr` | `AppCecGetAttr` | — |

## Zcam/Commands/AppRsrc.c

6 functions, `80192be8` to `801935ac`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80192be8` | `AppResourceMediaRegister` | 900 | Texts: `Failed to open Resource B. Resource formated - 0…`, `RES CS - OK`. Data: `sAppMediaParams`, `fxAppMedia`, `hAppResMedia` | `PoolCallocEx`, `_fx_media_open`, `Printf_B`, `AppMediaFormat` | `AppPreInit`, `I43_RegisterResourceMedia` |
| `80192f6c` | `AppResourceGetPathEx` | 416 | Texts: `RESOURCE\` | `strncasecmp`, `strcat`, `AppMediaGetCurrentIdFunc` | — |
| `8019310c` | `AppResourceGetPath` | 472 | Texts: `RESOURCE\`. Data: `fxAppMedia` | `strncasecmp`, `AppMediaGetResourceHandle`, `strcat`, `AppMediaGetCurrentHandle`, `AppMediaGetHandle` | `AppOsdDrawFile`, `AppLoadFont`, `AppLoadStringFile`, `EditImageSave`, `DirectImageOpen2` +32 |
| `801932e4` | `AppResourceGetSize` | 176 |  | `memset`, `PoolAllocEx`, `AppResourceGetPath`, `_fx_directory_information_get`, `PoolFreeEx` | `AppCsRestore`, `DirectLoadDatabaseConvertEx`, `AppLoadAndConvertGamma`, `AppLoadLscLut`, `AppLoadLcLutResource` |
| `80193394` | `AppResourceRead` | 536 |  | `PoolAllocEx`, `AppResourceGetPath`, `_fx_file_open`, `PoolFreeEx`, `_fx_file_read` +5 | `Init`, `ApsWavReadResourceWavExif`, `AfInit`, `AppCsRestore`, `AppSensorLoadTables` +24 |
| `801935ac` | `AppResourceWrite` | 488 | Texts: `AppResourceWrite failed creating %s - %d` | `PoolAllocEx`, `AppResourceGetPath`, `_fx_file_delete`, `_fx_file_create`, `_fx_file_open` +5 | `WriteLscRes`, `AppCsUpdateFsp`, `AppCsUpdateUsp`, `DpcWriteRes`, `OnSetMem` |

## Between Zcam/Commands/AppRsrc.c and Zcam/Servers/Still/Preview/StillPreview.c

2 functions, `80193794` to `801937a0`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80193794` | `StillPreviewSetTerminateQpFlag` | 12 | Sets `bTerminateQp` | — | `StillPreviewMain`, `StillPreviewTerminateQP` |
| `801937a0` | `StillAdjustDisplayRatio` | 620 | Data: `uwDisplayHSizeToScaleThresh`, `uwDisplayVSizeToScaleThresh` | `LayerGetHandle`, `LayerGetScaleRatio`, `DisplayGetCaps` | `StillPreviewLDCMain`, `StillPreviewActive` |

## Zcam/Servers/Still/Preview/StillPreview.c

38 functions, `80193a0c` to `80197630`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80193a0c` | `StillPreviewDefragmentRawBuffer` | 360 | Data: `ulViewBuffersToDefragment` | `SensorGetCaps`, `PoolFreeEx`, `PoolAllocEx`, `HostPostMessage`, `PoolCallocEx` | `StillPreviewMain` |
| `80193b74` | `StillPreviewGetYuvGeometry` | 228 | Data: `bCustomYuvSize`, `sPreviewYuvFrame`, `uwDisplayHSizeToScaleThresh` +2 | `DisplayGetCaps` | `StillPreviewDistServMain`, `StillPreviewLDCCalc` |
| `80193c58` | `StillPreviewGetDisplayStartCoord` | 500 | Data: `uwDisplayHSizeToScaleThresh`, `uwDisplayScaleFactor`, `uwDisplayVSizeToScaleThresh` | `DisplayGetCaps`, `ApsFlipLeftTopCoord` | `StillPreviewLDCMain`, `StillPreviewActive` |
| `80193e4c` | `StillPreviewGetDisplayWindow` | 880 | Data: `uwDisplayHSizeToScaleThresh`, `uwDisplayScaleFactor`, `uwDisplayVSizeToScaleThresh` | `DisplayGetCaps`, `SensorGetCaps` | `StillPreviewCreateYUVBuffers`, `StillPreviewActive`, `StillPreviewMain` |
| `801941bc` | `StillPreviewConfigSubimages` | 240 |  | `PathSetSubImageCfg`, `SensorSetCaps`, `SensorGetCaps` | `StillPreviewInit`, `StillPreviewMain` |
| `801942ac` | `StillPreviewScaleDc` | 508 | Texts: `[DC] - Start`, `[DC] - End` | `memset`, `PathSetFormat`, `PathSetBuffers`, `PathSetScale`, `PathSetImageProcConf` +6 | `StillPreviewDistServMain` |
| `801944a8` | `StillPreviewSetStabilizerParams` | 280 |  | `PoolFreeEx`, `PoolCallocEx`, `_tx_thread_interrupt_control`, `memcpy` | `AppSetStabilizerParams` |
| `801945c0` | `StillPreviewGetStabilizerParams` | 64 |  | — | `StillPreviewDistServMain` |
| `80194600` | `StillPreviewDistServMain` | 2064 | Texts: `[DIST] - Skip`, `%d: DIST Skip as it is too slow!(%d)`, `[DIST] - GetMotion Start` +3. Data: `psStillStabParams`, `txDistEvent`, `byStillStabAlg` +1 | `memset`, `StabilizerContextCreate`, `PathCreate`, `_tx_queue_receive`, `_tx_queue_info_get` +21 | via pointer: `StillPreviewMain` |
| `80194e10` | `StillMakeRawInfoStructure` | 180 |  | `SensorGetCaps` | `StillPreviewMain`, `StillStreamMain` |
| `80194ec4` | `StillPreviewConfigCustomYuvScale` | 552 | Data: `bCustomYuvSize`, `bScaleCustomYuvToDisplay`, `uwDisplayHSizeToScaleThresh` +5 | `LayerGetHandle`, `DisplayGetCaps`, `memset`, `PathCreate`, `LayerSetFrameBuffer` +1 | `StillPreviewLDCMain`, `StillPreviewActive` |
| `801950ec` | `StillMakeYUVInfoStructure` | 104 |  | — | `StillPreviewLDCMain`, `StillStreamMain` |
| `80195154` | `StillPreviewAbort` | 100 | Texts: `<Preview> - SensorQueueSuspend`, `<Preview> - SensorStopTransaction`, `<Preview> - bStillPreviewAbort`. Data: `bStillPreviewAbort` | `TimingMark`, `SensorQueueSuspend`, `SensorStopTransaction` | `StillOnActive`, `StillOnModeStart` |
| `801951b8` | `StillPreviewAbortSequence` | 156 | Texts: `[StillPreviewAbort] - Start`, `[StillPreviewAbort] - End`. Data: `txEmptyLdcQueue` | `TimingMark`, `LayerGetHandle`, `LayerQueuePush`, `_tx_queue_send` | `StillPreviewLDCMain`, `StillPreviewMain` |
| `80195254` | `StillPreviewLDCMain` | 2192 | Texts: `<Ldc Thread> - Start`, `StillPreviewLDCMain`, `Out of StillPreviewLDCMain loop` +11. Data: `bStillDisplayInCaptureIgnore`, `bStillDisplayBufferKeep`, `bStillDisplayInCapture` +15 | `LayerGetHandle`, `memset`, `TimingMark`, `Printf_B`, `_tx_event_flags_set` +36 | via pointer: `StillPreviewLDCStart` |
| `80195ae4` | `StillPreviewLDCStart` | 88 | Texts: `StillPreviewLDCStart`, `PreviewLDC` | `Printf_B`, `OsThreadCreateEx` | `StillPreviewStart`, `StillPreviewMain` |
| `80195b3c` | `StillPreviewLDCStop` | 124 | Texts: `StillPreviewLDCStop`, `LDC Stop`, `LDC Stopped`. Data: `txForLdcQueue` | `memset`, `Printf_B`, `TimingMark`, `_tx_queue_send` | `StillPreviewMain` |
| `80195bb8` | `StillPreviewLDCGetConvRatio` | 248 |  | `SensorGetCaps` | `StillPreviewLDCConvToCapture`, `StillPreviewLDCConvToPreview` |
| `80195cb0` | `StillPreviewLDCConvToCapture` | 272 |  | `StillPreviewLDCGetConvRatio` | `StillPreviewLDCCalc` |
| `80195dc0` | `StillPreviewLDCConvToPreview` | 780 |  | `StillPreviewLDCGetConvRatio`, `__udivdi3`, `__umoddi3` | `StillPreviewLDCCalc` |
| `801960cc` | `StillPreviewLDCCalc` | 912 | Texts: `%s`, `No valid LDC preview filter found`. Data: `uiDisplaySizeX`, `uiDisplaySizeY`, `uwDisplayHSizeToScaleThresh` +2 | `SensorGetCaps`, `StillPreviewGetYuvGeometry`, `StillOnGetImageProcessing`, `StillPreviewLDCConvToCapture`, `PathGetLdcGeometry` +3 | `StillPreviewSetSensorWindow`, `StillPreviewMain` |
| `8019645c` | `StillPreviewCalcPreallocAnrZBufferSizebyId` | 112 |  | `PathHqGetBufferGeometrybyId` | `StillPreviewMain`, `StillStreamMain` |
| `801964cc` | `StillPreviewStart` | 320 | Texts: `Main`, `Preview Start`, `StillPreviewStart` +1. Data: `uiStillMode`, `uiStillPreviewBpp`, `hStillPreviewPath` +2 | `SmdbModePhaseToId`, `TimingMark`, `Printf_B`, `SmdbSwitchToSlotMac`, `SensorGetCaps` +5 | `StillStartMode` |
| `8019660c` | `StillPreviewCreateYUVBuffers` | 348 | Data: `bCustomYuvSize`, `uwDisplayWindowFlags`, `uiDisplaySizeX` +5 | `LayerGetHandle`, `StillPreviewGetDisplayWindow`, `PoolAllocEx`, `LayerQueuePush`, `LayerQueueEnable` +1 | `StillOnModeEnd` |
| `80196768` | `StillPreviewFreeYUVBuffers` | 204 | Data: `txPreviewEvent`, `uwViewDisplayBuffersNum` | `LayerGetHandle`, `_tx_event_flags_get`, `LayerShow`, `LayerWaitEvent`, `LayerQueueContinue` +4 | `StillOnModeEnd` |
| `80196834` | `StillPreviewStop` | 444 | Texts: `StillPreviewStop`. Data: `txPreviewEvent`, `txForLdcQueue`, `txEmptyLdcQueue` +2 | `LayerGetHandle`, `Printf_B`, `_tx_event_flags_get`, `_tx_event_flags_delete`, `PoolFreeEx` +11 | `StillPreviewMain`, `StillOnModeEnd` |
| `801969f0` | `StillPreviewFreeRawBuffers` | 112 | Texts: `[DBG]: %s(%d)(0x%08X): INFO - Should have freed …` | `SensorGetCaps`, `DebugIsPrint`, `Printf_B` | `StillOnModeEnd` |
| `80196a60` | `StillPreviewActive` | 1100 | Texts: `StillPreviewActive`, `PreviewEvent`, `Frame buffers to LDC Thread` +5. Data: `txPreviewEvent`, `bDisplaySizeChanged`, `uwDisplayWindowFlags` +13 | `LayerGetHandle`, `Printf_B`, `_tx_event_flags_create`, `StillPreviewGetDisplayWindow`, `StillAdjustDisplayRatio` +13 | `StillPreviewMain`, `StillOnModeStart`, `StillOnModeEnd` |
| `80196eac` | `StillPreviewInit` | 432 | Texts: `Buffer Lock`. Data: `uiDisplayStartX`, `uiDisplayStartY`, `uiDisplaySizeX` +12 | `SensorGetCaps`, `PathCreate`, `StillPreviewConfigSubimages`, `AppSetEdgeEnhancementLpf`, `AppSetImageProcessingEnableActiveServer` +3 | `StillOnInitSensor` |
| `8019705c` | `PreviewReleaseIQFilters` | 296 | Data: `pvAppImageProcessing`, `pvImageProcessing`, `pvIpuHqImageProcessing` +1 | `AppGetImageProcessingFilterIndex`, `PoolFreeEx`, `PathImageProcessingDestroy` | `StillPreviewRelease` |
| `80197184` | `StillPreviewRelease` | 52 | Data: `txBufferLock`, `hStillPreviewPath` | `PreviewReleaseIQFilters`, `_tx_event_flags_delete`, `PathDestroy` | `StillOnReleaseSensor` |
| `801971b8` | `StillPreviewSetSensorWindow` | 372 | Data: `uiStillMode`, `uiAppImageProcessingEnable` | `memset`, `SensorSetActiveWindowEx`, `SensorSetFafWindow`, `StillMpeg4AddStabMargins`, `StillPreviewLDCCalc` | `StillPreviewSetCurrentWindow`, `StillOnSetSensorWindow` |
| `8019732c` | `StillPreviewSetCurrentWindow` | 196 |  | `SensorGetCaps`, `StillPreviewSetSensorWindow` | `StillPreviewMain`, `StillOnSetImageProcessing`, `StillOnSetImageProcessingEnable` |
| `801973f0` | `StillPreviewSetImageSize` | 116 | Data: `sPreviewYuvFrame`, `bCustomYuvSize`, `bScaleCustomYuvToDisplay` +2 | — | `StillOnSetImageSize` |
| `80197464` | `StillPreviewSetColorGain` | 32 | Short; only call is to `SensorSetColorGain` | `SensorSetColorGain` | `PreviewInit`, `StillOnSetWbMode` |
| `80197484` | `StillPreviewSetParam` | 124 | Data: `sPreviewParam` | — | `StillOnSetImageProcessingEnable`, `StillOnSetPreviewParam` |
| `80197500` | `StillPreviewConfigDC` | 304 |  | `StatisticsSetGeometry`, `StatisticsSetImageProcessing`, `SensorGetCaps` | `StillPreviewMain`, `StillStreamMain` |
| `80197630` | `StillPreviewMain` | 8568 | Texts: `StillPreviewMain`, `DistServerEvent`, `DistServerQueue` +22. Data: `uwViewDisplayBuffersNum`, `uwViewRawBuffersNum`, `sPreviewParam` +32 | `LayerGetHandle`, `SensorGetCaps`, `memset`, `Printf_B`, `StillImgProcessUpdate` +91 | via pointer: `StillPreviewStart` |

## Between Zcam/Servers/Still/Preview/StillPreview.c and Zcam/Services/Ip/ApsImgProc.c

5 functions, `801997a8` to `8019998c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801997a8` | `StillPreviewTerminateQP` | 8 | Short; only call is to `StillPreviewSetTerminateQpFlag` | `StillPreviewSetTerminateQpFlag` | `DirectTerminateQp`, `StillShowQuickPreview`, `CaptureInit` |
| `801997b0` | `GetLcLutFromImgProc` | 12 |  | — | `PrepareLcLutForImgProc` |
| `801997bc` | `GetLcLutSize` | 8 | Always returns 1024 | — | `AppCreateImgProcLcLut`, `TrimLcLut`, `PrepareLcLutForImgProc`, `ConvertImgProcStructToPathParam` |
| `801997c4` | `TrimLcLut` | 456 |  | `GetLcLutSize`, `memcpy` | `PrepareLcLutForImgProc` |
| `8019998c` | `GetGcLutSize` | 8 | Always returns 256 | — | `AppCreateImgProcGcLut`, `AppLoadGammaLutResource` |

## Zcam/Services/Ip/ApsImgProc.c

6 functions, `80199994` to `8019a690`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80199994` | `PrepareLcLutForImgProc` | 236 | Data: `pvImageProcessing` | `GetLcLutSize`, `GetLcLutFromImgProc`, `memcpy`, `TrimLcLut`, `AppLoadLcLutResource` +1 | `EditImageSetImageProcessing`, `StillOnSetImageProcessing` |
| `80199a80` | `StillIpcode2PathIpCode` | 136 | Calls through a pointer | — | `ConvertImgProcStructToPathParam` |
| `80199b08` | `ConvertThreshComponent` | 116 |  | — | `CovertThresh` |
| `80199b7c` | `CovertThresh` | 68 |  | `ConvertThreshComponent` | `ConvertImgProcStructToPathParam` |
| `80199bc0` | `ConvertImgProcStructToPathParam` | 2768 | Texts: `[ERR]: %s(%d): Invalid filter(%d) versio…`, `Error in ConvertImgProcStructToPathParam(), Chro…`, `A:\BASENLGF` +3. Data: `AppReadI2cBurst`, `AppConfigMemAccess`, `AppUnitsSetEnabled` | `StillIpcode2PathIpCode`, `memcpy`, `PoolAllocEx`, `PathImageProcessingCreate`, `Printf_B` +10 | `EditImageSetImageProcessing`, `StillOnSetImageProcessing` |
| `8019a690` | `ConvertImgProcStructToAppParam` | 444 | Texts: `Error in convert fdta filter path()`, `Error in convert ldc filter path()` | `PoolAllocEx`, `memcpy`, `Printf_B` | `EditImageSetImageProcessing`, `StillOnSetImageProcessing` |

## Zcam/Services/VideoStabilizer/ApsVideoStabilizer.c

3 functions, `8019a84c` to `8019a980`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8019a84c` | `ApsVideoStabCreate` | 160 |  | `PoolCallocEx`, `StabilizerContextCreate`, `StabilizerDefault` | `StillPreviewMain`, `StillStreamMain` |
| `8019a8ec` | `ApsVideoStabDestroy` | 148 |  | `StabilizerContextFree`, `PoolFreeEx` | `StillPreviewMain`, `StillStreamMain` |
| `8019a980` | `ApsVideoStabilize` | 1344 |  | `PathCreate`, `PathSetFormat`, `PoolAllocEx`, `PathSetBuffers`, `PathSetScale` +12 | `StillPreviewMain`, `StillStreamMain` |

## Between Zcam/Services/VideoStabilizer/ApsVideoStabilizer.c and Zcam/Commands/AppDisplay.c

4 functions, `8019aec0` to `8019af14`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8019aec0` | `ApsVideoStabEnable` | 32 |  | — | `StillPreviewMain`, `StillStreamMain` |
| `8019aee0` | `ApsVideoStabIsEnable` | 24 |  | — | `StillPreviewMain`, `StillStreamMain` |
| `8019aef8` | `ApsVideoStabSetStrength` | 28 |  | — | `StillPreviewMain`, `StillStreamMain` |
| `8019af14` | `ApsVideoStabSetMargings` | 424 |  | `SensorGetCaps` | `StillPreviewMain`, `StillStreamMain` |

## Zcam/Commands/AppDisplay.c

44 functions, `8019b0bc` to `8019d014`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8019b0bc` | `AppPlaybackZoom` | 144 |  | `PoolAllocEx`, `ApsPipePost` | `I43_PlaybackZoom`, `OnPlaybackZoom` |
| `8019b14c` | `AppDisplayWindow` | 408 |  | `PoolAllocEx`, `ApsPipePost`, `BrowseMenuFastDoubleBufferSwitch`, `PoolFreeEx` | `I43_DisplayWindow`, `OnDisplayWindow` |
| `8019b2e4` | `AppGetPlaybackBuffer` | 48 | Short; only call is to `ApsPipeSend` | `ApsPipeSend` | — |
| `8019b314` | `AppEditImageDrc` | 132 |  | `PoolAllocEx`, `ApsPipePost` | `AppEditImage` |
| `8019b398` | `AppEditImageRotate` | 52 |  | `ApsPipePost` | `AppEditImage` |
| `8019b3cc` | `AppEditImageScale` | 128 |  | `PoolAllocEx`, `ApsPipePost` | `AppEditImage` |
| `8019b44c` | `AppEditImageCrop` | 144 |  | `PoolAllocEx`, `ApsPipePost` | `AppEditImage` |
| `8019b4dc` | `AppEditImageFlip` | 112 |  | `PoolAllocEx`, `ApsPipePost` | `AppEditImage` |
| `8019b54c` | `AppEditImageLdc` | 124 |  | `PoolAllocEx`, `ApsPipePost` | `AppEditImage` |
| `8019b5c8` | `AppEditImageShow` | 48 | Short; only call is to `ApsPipePost` | `ApsPipePost` | `AppEditImage` |
| `8019b5f8` | `AppEditImageSaveFile` | 144 |  | `PoolAllocEx`, `ApsPipePost` | `AppEditImage` |
| `8019b688` | `AppEditImageSaveResource` | 160 |  | `PoolAllocEx`, `ApsPipePost` | `AppEditImage` |
| `8019b728` | `AppEditImage` | 460 | Calls through a pointer | `ServerGetActive`, `StillCaptureImageTuneSetEditImageParams`, `ApsPipePost`, `AppEditImageLdc`, `AppEditImageCrop` +7 | `I43_EditImage`, `MonitorEditImage`, `OnEditImage` |
| `8019b8f4` | `AppDisplayOff` | 8 | Short; only call is to `DisplayOff` | `DisplayOff` | `AppLayerShow` |
| `8019b8fc` | `AppDisplayOn` | 8 | Short; only call is to `DisplayOn` | `DisplayOn` | `AppLayerShow` |
| `8019b904` | `AppLayerShow` | 252 | Calls through a pointer | `AppDisplayOff`, `ServerGetActive`, `ApsPipeSend`, `AppDisplayOn` | `I43_SetDisplayMode`, `OnConfigSys` |
| `8019ba00` | `AppDisplayConnect` | 92 |  | `DisplayGetHandle`, `DisplayConnect` | `I43_DisplayConnect` |
| `8019ba5c` | `AppGetDramBlockBuffer` | 220 | Data: `psCurrentOperateBuffer` | `BrowseMenuGetDisplayBuffer`, `LayerGetHandle`, `LayerGetSource`, `MovieGetCaps` | `EditImageProcess`, `BrowseOnEditImagePhotoFrame`, `AppGetDramImgParams` |
| `8019bb38` | `AppGetDramImgParams` | 232 |  | `AppGetDramBlockBuffer` | `I43_GetDramImgParams`, `OnGetDramImgParams` |
| `8019bc20` | `AppLoadDdeGamma` | 388 | Texts: `A:\GAMMADDE1.BIN`. Data: `uwLastResourceIndex.0`, `vfprintf` | `PoolAllocEx`, `DisplaySetCaps`, `PoolFreeEx`, `AppResourceRead` | `AppSetParamLong` |
| `8019bda4` | `AppTuneDisplay` | 96 |  | `DisplaySetCaps` | `I43_TuneDisplay`, `OnTuneDisplay` |
| `8019be04` | `AppLoadEpsonGcpXscl` | 512 | Texts: `A:\Eps_GCPN.BIN`, `N.BIN`, `A:\Eps_XSCL.BIN` | `PoolCallocEx`, `PoolAllocEx`, `AppResourceRead`, `PoolFreeEx`, `DisplayGetHandle` +1 | `AppSetParamLong`, `AppSelectDisplayEx` |
| `8019c004` | `AppSelectDisplayOsdEx` | 728 | Data: `uiCurrTvStd`, `uiCurrHdStd`, `hdcAppOsd` +2 | `memset`, `AppGetDisplayId`, `DisplayGetHandle`, `AppOsdDeleteBuffers`, `DisplayGetCaps` +9 | `AppSelectDisplayOsd` |
| `8019c2dc` | `AppDisplayGetCurrentType` | 68 |  | `DisplayGetCurrentDisplayId` | `StillVideoStart`, `BrowseScaleStart`, `BrowseScalerMain`, `BrowseScaleDisplayUpdate`, `StillStreamMain` +1 |
| `8019c320` | `AppSelectDisplayOsd` | 612 | Data: `uiCurrTvStd`, `uiCurrHdStd`, `hdcAppOsdDisplay` +4 | `DisplayResourceLock`, `AppOsdAutoScaleModeIsOn`, `AppSelectDisplayOsdEx`, `DisplayResourceUnlock`, `memset` +15 | `DirectSetDisplayOsdEx`, `I43_SetDisplayOsd`, `AppSelectDisplayEx` |
| `8019c584` | `AppSelectDisplayEx` | 608 | Data: `uiCurrTvStd`, `uiCurrHdStd` | `DisplayResourceLock`, `AppGetDisplayId`, `DisplayGetCurrentDisplayId`, `DisplayGetHandle`, `DisplaySwitchLock` +11 | `DirectSetVideoFormatEx`, `AppSelectDisplay` |
| `8019c7e4` | `AppSelectDisplay` | 84 |  | `AppGetCurrentOpeartionMode`, `AppSelectDisplayEx` | `AppInitSelectDisplay`, `I43_SetVideoFormat`, `I43_SetVideoStd`, `OnConfigSys` |
| `8019c838` | `AppDisplaySetAttr` | 364 |  | `DisplaySetCaps`, `DisplayGetHandle` | `I43_DisplaySetAttr` |
| `8019c9a4` | `AppDisplayGetAttr` | 524 | Calls through a pointer | `DisplayGetHandle`, `DisplayGetCaps`, `memcpy` | `I43_DisplayGetAttr` |
| `8019cbb0` | `AppCecDiscoverCallback` | 12 | Short; only call is to `HostPostMessage` | `HostPostMessage` | via pointer: `AppCecConfig` |
| `8019cbbc` | `AppCecSentCallback` | 12 | Short; only call is to `HostPostMessage` | `HostPostMessage` | via pointer: `AppCecConfig` |
| `8019cbc8` | `AppCecReceiveCallback` | 120 |  | `PoolAllocEx`, `HostPostMessage` | via pointer: `AppCecConfig` |
| `8019cc40` | `AppCecConfig` | 328 | Data: `hCecFuncs` | — | `I43_CECConfig` |
| `8019cd88` | `AppCecEnable` | 76 | Data: `hCecFuncs` | — | `I43_CECEnable` |
| `8019cdd4` | `AppCecSetHdmi` | 96 | Data: `hCecFuncs` | — | `I43_CECEnableHdmi` |
| `8019ce34` | `AppCecSendCmd` | 68 | Data: `hCecFuncs` | — | `I43_CECSendCmd` |
| `8019ce78` | `AppCecRegisterCmd` | 76 | Data: `hCecFuncs` | — | `I43_CECRegisterCmd` |
| `8019cec4` | `AppCecUnregisterCmd` | 68 | Data: `hCecFuncs` | — | `I43_CECUnregisterCmd` |
| `8019cf08` | `AppCecDumpDbgBuf` | 32 | Data: `hCecFuncs` | — | `I43_CECDumpDebugBuf` |
| `8019cf28` | `AppCecInitFuncs` | 20 | Data: `hCecFuncs`, `hCecDbgFuncs` | — | `HceCecInit` |
| `8019cf3c` | `AppCecInitInternalRoutine` | 32 | Data: `hCecFuncs` | — | — |
| `8019cf5c` | `AppCecSetAttr` | 92 | Data: `hCecFuncs` | — | `I43_CECSetAttr` |
| `8019cfb8` | `AppCecGetAttr` | 92 | Data: `hCecFuncs` | — | `I43_CECGetAttr` |
| `8019d014` | `AppConfigVideoOuput` | 240 | Texts: `No such configuration for Video Output` | `OsSysHaltEx`, `DisplaySetCaps` | `I43_ConfigVideoOutput` |

## Between Zcam/Commands/AppDisplay.c and Zcam/Servers/Still/StillServer.c

9 functions, `8019d104` to `8019d25c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8019d104` | `ApsAvCopSetCodeBuf` | 8 | Always returns 1 | — | — |
| `8019d10c` | `ApsAvCodecRegisterWmaEnc82` | 8 | Empty: does nothing | — | — |
| `8019d114` | `ApsAvCodecRegisterWmaDec82` | 8 | Empty: does nothing | — | — |
| `8019d11c` | `ApsAvCodecRegisterAacEnc82` | 40 | Data: `aacz_encoder` | `AvGetCodecRegisterFn` | `HceRegisterSupportedCodecs` |
| `8019d144` | `ApsAvCodecRegisterAacDec82` | 40 | Data: `aacz_decoder` | `AvGetCodecRegisterFn` | `HceRegisterSupportedCodecs` |
| `8019d16c` | `Init` | 220 | Data: `sInputDeviceCtrlPwrc`, `sInputDevicePwrc`, `uiInputDeviceCount` +1 | — | in a table: `sInputDeviceCtrlPwrc` |
| `8019d248` | `Read` | 8 | Short; only call is to `PwrcResetFf` | `PwrcResetFf` | in a table: `sInputDeviceCtrlPwrc` |
| `8019d250` | `SendMessage` | 12 | Short; only call is to `HostPostMessage` | `HostPostMessage` | in a table: `sInputDeviceCtrlPwrc` |
| `8019d25c` | `StartRepeat` | 8 | Always returns 0 | — | in a table: `sInputDeviceCtrlPwrc` |
