# Fabbrica, taratura e registro: funzioni, parte 1 di 2

[Inizio](../README.md) · [Fabbrica, taratura e registro](README.md) · [successiva](funzioni-02.md)

## Registro eventi su NAND (LogFile)

47 funzioni, da `8005dcb0` a `80060238`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8005dcb0` | `GetPageAddressInLogBlock` | 8 |  | — | `WriteLogData`, `ReadPageBuff` |
| `8005dcb8` | `NAND_IF_ReadPage` | 228 |  | `DirectCreateMediaHandle`, `DirectGetMediaParam`, `DirectMediaAccess`, `NAND_MarkBadBlock`, `DirectDestroyMediaHandle` | `ReadLogHeader`, `ReadPageBuff`, `ReadNandTest` |
| `8005dd9c` | `NAND_IF_WritePage` | 292 |  | `DirectCreateMediaHandle`, `DirectGetMediaParam`, `NAND_EraseBlock`, `NAND_MarkBadBlock`, `DirectDestroyMediaHandle` +2 | `WriteLogHeader`, `WriteLogData`, `WriteNandTest` |
| `8005dec0` | `WriteLogHeader` | 48 | Breve; unica chiamata a `NAND_IF_WritePage` | `NAND_IF_WritePage` | `InitLogHeader`, `WriteLogData` |
| `8005def0` | `InitLogHeader` | 152 | Dati: `gLogHeader` | `WriteLogHeader` | `ReadLogHeader`, `InitLogHeaderTest` |
| `8005df88` | `ReadLogHeader` | 160 |  | `NAND_IF_ReadPage`, `InitLogHeader` | `InitLogFile`, `ReadLogHeaderTest`, `LogReadTest`, `LogReadTest2` |
| `8005e028` | `WriteLogData` | 432 | Testi: `[LOGFILE] WriteLogData() called...`, `pUpdatePageBuff[%d] y:%d, mode:%02d`. Dati: `gbIsLogFileInitialized`, `gLogHeader`, `gUpdateBuff` | `Printf_B`, `GetPageAddressInLogBlock`, `NAND_IF_WritePage`, `WriteLogHeader` | `LogWriteTest`, `LogData_WriteRecord`, `PowerOffCoach` |
| `8005e1d8` | `GetNumOfLogData` | 28 | Dati: `gLogHeader` | — | `LogReadTest`, `LogFile_CheckScript` |
| `8005e1f4` | `ReadLogData` | 172 | Dati: `gLogHeader`, `gUpdateBuff` | — | `LogData_Test`, `LogFile_CheckScript` |
| `8005e2a0` | `ReadPageBuff` | 52 |  | `GetPageAddressInLogBlock`, `NAND_IF_ReadPage` | `InitLogFile`, `LogReadTest`, `LogReadTest2` |
| `8005e2d4` | `InitLogFile` | 64 | Dati: `gLogHeader`, `gbIsLogFileInitialized`, `gUpdateBuff` | `ReadLogHeader`, `ReadPageBuff` | `CompleteBootup`, `LogFile_CheckScript` |
| `8005e314` | `InitLogHeaderTest` | 36 | Breve; unica chiamata a `InitLogHeader`. Dati: `gLogHeader` | `InitLogHeader` | — |
| `8005e338` | `ReadLogHeaderTest` | 12 | Breve; unica chiamata a `ReadLogHeader`. Dati: `gLogHeader` | `ReadLogHeader` | — |
| `8005e344` | `ReadNandTest` | 204 | Testi: `[%03d] %04d/%02d/%02d,%02d:%02d:%02d, type:%02d …`. Dati: `gDebugType` | `memset`, `NAND_IF_ReadPage`, `Printf_B` | — |
| `8005e410` | `WriteNandTest` | 180 | Testi: `buff:(%03d) y:%d, mode:%02d`. Dati: `gDebugType` | `memset`, `NAND_IF_WritePage`, `Printf_B` | — |
| `8005e4c4` | `LogReadTest` | 224 | Testi: `*** DSC LOG ***`, `[%03d] y:%d, mode:%02d`. Dati: `gLogHeader`, `gDebugType` | `ReadLogHeader`, `GetNumOfLogData`, `Printf_B`, `ReadPageBuff` | `LogWriteTest` |
| `8005e5a4` | `LogWriteTest` | 220 | Dati: `gDebugType`, `gLogHeader` | `WriteLogData`, `LogReadTest` | `LogTest` |
| `8005e680` | `LogReadTest2` | 200 | Testi: `[%03d] y:%d, mode:%02d`. Dati: `gLogHeader`, `gDebugType` | `ReadLogHeader`, `ReadPageBuff`, `Printf_B` | — |
| `8005e748` | `LogTest` | 76 | Testi: `sizeof(SLogData):%d, sizeof(LogDataBody):%d`. Dati: `gDebugType`, `gUpdateBuff` | `Printf_B`, `memset`, `LogWriteTest` | — |
| `8005e794` | `Get_LogData_NandWrite_Enable` | 12 | Restituisce `gLogDataNandWrite` | — | `LogData_WriteRecord` |
| `8005e7a0` | `LogData_WriteRecord` | 1004 | Dati: `sLogData`, `overflow_count.6`, `LogVirtualData.4` +1 | `GetSysVoiceMemo`, `Get_LogData_NandWrite_Enable`, `WriteLogData`, `memset` | `LogFile_Type_Config`, `LogFile_Type_PowerOff`, `LogFile_Type_Booting`, `LogFile_Type_Mode`, `LogFile_Type_Record_Start` +11 |
| `8005eb8c` | `Get_LogFile_Write_Flag` | 12 | Restituisce `gLogFileWrite` | — | `LogFile_Type_Config`, `LogFile_Type_PowerOff`, `LogFile_Type_Booting`, `LogFile_Type_Mode`, `LogFile_Type_Record_Start` +12 |
| `8005eb98` | `LogFile_Type_Config` | 412 | Dati: `gSYSTEM`, `sGetClock`, `sLogData` | `Get_LogFile_Write_Flag`, `I43_GetClock`, `ConfigGet`, `LogData_WriteRecord` | `ConfigSet` |
| `8005ed34` | `LogFile_Type_PowerOff` | 304 | Dati: `sGetClock`, `sLogData` | `Get_LogFile_Write_Flag`, `I43_GetClock`, `LogData_WriteRecord` | `Btn_PlayButtonProcessKey`, `Btn_PowerButtonProcessKey`, `ExceptionErrorInCard`, `HCE_OnUsbModeChange`, `HCE_FlashCardDetect` +1 |
| `8005ee64` | `LogFile_Type_ForBootingParam` | 144 | Dati: `gSYSTEM` | `DirectUsbIsConnected`, `ConfigGet` | `HCE_ChangeHCEMode4Bootup` |
| `8005eef4` | `LogFile_Type_Booting` | 320 | Dati: `sGetClock`, `sLogData` | `Get_LogFile_Write_Flag`, `I43_GetClock`, `LogData_WriteRecord` | `HCE_ChangeHCEMode4Bootup` |
| `8005f034` | `Set_LogData_NandWrite_Enable` | 12 | Imposta `gLogDataNandWrite` | — | `LogFile_Type_Mode`, `LogFile_Type_Record_Start`, `HceMain`, `HCE_WaitForMsg` |
| `8005f040` | `LogFile_Type_Mode` | 448 | Dati: `sGetClock`, `sLogData` | `Get_LogFile_Write_Flag`, `I43_GetClock`, `Set_LogData_NandWrite_Enable`, `LogData_WriteRecord`, `GetSysHDMIOutStatus` | `HCE_ChangeHCEMode` |
| `8005f200` | `LogFile_Type_Record_Start` | 356 | Dati: `sGetClock`, `sLogData` | `Get_LogFile_Write_Flag`, `I43_GetClock`, `LogData_WriteRecord`, `Set_LogData_NandWrite_Enable` | `CaptureVideoClip`, `HCE_OnVoiceRECProcessKeys` |
| `8005f364` | `LogFile_Type_Record_Stop` | 320 | Dati: `sGetClock`, `sLogData` | `Get_LogFile_Write_Flag`, `I43_GetClock`, `LogData_WriteRecord` | `CaptureVideoClip`, `HCE_VoiceRECDestructor`, `HCE_OnVoiceRECProcessKeys` |
| `8005f4a4` | `LogFile_Type_Factory_Reset` | 304 | Dati: `sGetClock`, `sLogData` | `Get_LogFile_Write_Flag`, `I43_GetClock`, `LogData_WriteRecord` | `HCE_SetupTestConstructor`, `HCE_SetupTestDestructor` |
| `8005f5d4` | `LogFile_Type_Set_TimeZone` | 328 | Dati: `sGetClock`, `sLogData` | `Get_LogFile_Write_Flag`, `I43_GetClock`, `LogData_WriteRecord` | `SetWorldTime` |
| `8005f71c` | `LogFile_Type_Set_DateTime` | 364 | Dati: `sGetClock`, `sLogData`, `prev_year_temp.1` +2 | `Get_LogFile_Write_Flag`, `I43_GetClock`, `LogData_WriteRecord` | `OSD_Set_Data_Rtc_Time` |
| `8005f888` | `LogFile_Type_Format` | 448 | Dati: `sGetClock`, `sLogData`, `sSMediaStatus` | `Get_LogFile_Write_Flag`, `I43_GetClock`, `I43_GetStorageMediaStatusEx`, `LogData_WriteRecord` | `FormatMedia` |
| `8005fa48` | `LogFile_Type_Production_Result` | 320 | Dati: `sGetClock`, `sLogData` | `Get_LogFile_Write_Flag`, `I43_GetClock`, `LogData_WriteRecord` | `PM_ControlInspectionMark`, `Cmd_Start`, `TM_AdjFailure` |
| `8005fb88` | `LogFile_Type_OIS_Status` | 304 | Dati: `sGetClock`, `sLogData` | `Get_LogFile_Write_Flag`, `I43_GetClock`, `LogData_WriteRecord` | `SetOISStatus` |
| `8005fcb8` | `LogFile_Type_Zoom_Operation` | 380 | Dati: `bzoom_close.0`, `sGetClock`, `sLogData` | `Get_LogFile_Write_Flag`, `I43_GetClock`, `LogData_WriteRecord` | `Af_SetLogFileLensOperation` |
| `8005fe34` | `LogFile_Type_IRIS_Operation` | 304 | Dati: `sGetClock`, `sLogData` | `Get_LogFile_Write_Flag`, `I43_GetClock`, `LogData_WriteRecord` | `ConvAvtoState` |
| `8005ff64` | `LogFile_Type_Shutter_Operation` | 304 | Dati: `sGetClock`, `sLogData` | `Get_LogFile_Write_Flag`, `I43_GetClock`, `LogData_WriteRecord` | `AeSetMShutterOpen`, `AeSetCaptureMShutterClose`, `AeSetMShutterClose` |
| `80060094` | `LogFile_Type_ForHeader_Board_Ver` | 8 | Restituisce sempre 6 | — | — |
| `8006009c` | `LogFile_Type_ForHeader_ModelName` | 8 | Restituisce sempre 2 | — | `LogFile_WriteLogFileHeader` |
| `800600a4` | `LogFile_GetOISVersion` | 28 | Breve; unica chiamata a `OIS_GetVersion` | `OIS_GetVersion` | `LogFile_WriteLogFileHeader` |
| `800600c0` | `GetFWVersion_FOR_LogFileHeader` | 12 | Restituisce `sSysSet+0x4c` | — | `LogFile_WriteLogFileHeader` |
| `800600cc` | `LogFile_Type_Header` | 344 | Dati: `sGetClock`, `sLogData` | `Get_LogFile_Write_Flag`, `I43_GetClock`, `LogData_WriteRecord` | — |
| `80060224` | `Get_All_Size` | 8 | Restituisce sempre 32 | — | — |
| `8006022c` | `Set_LogFile_Write_Flag` | 12 | Imposta `gLogFileWrite` | — | `LogFile_CheckScript`, `LogFile_CheckButtons` |
| `80060238` | `LogData_Test` | 176 | Testi: `SIZE : %d`, `LOG TEST`, `--LogType:%d,YY:%d,MM:%d,DD:%d,HH:%d,MM:%d,…`. Dati: `gLogDataArray_Check` | `Printf_B`, `ReadLogData` | — |

## Hce/3A/AE/AeInterface/AeProductionMode.c

3 funzioni, da `801c6df4` a `801c6ed4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801c6df4` | `AeAdjustIrisAjustRangeFree` | 152 | Dati: `aepIrisRangeMax`, `aepIrisRangeMin` | `DirectPoolFreeEx` | `AeAdjustGetIrisAdjustRange`, `AeAdjustIRIS` |
| `801c6e8c` | `Aeitoa` | 72 |  | `sprintf` | `AeAdjustGetIrisAdjustRange` |
| `801c6ed4` | `AeAdjustGetIrisAdjustRange` | 408 | Dati: `aeIrisRangeCount`, `aepIrisRangeMax`, `aepIrisRangeMin` | `sscanf`, `AeAdjustIrisAjustRangeFree`, `DirectPoolAllocEx`, `strtol`, `Aeitoa` +2 | `Adj_Sh_Close` |

## Regolazioni di produzione

52 funzioni, da `80353524` a `80358224`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80353524` | `PM_ControlInspectionMark` | 492 | Testi: `SKIP ID CHECK`, `ID CHECK`, `CHECK` +4. Dati: `gUseOneCard`, `gTestInfo`, `gAdjControl` | `memset`, `TM_AdjFailure`, `ConfigGet`, `OSDTextMsg`, `LogFile_Type_Production_Result` +3 | `Adj_IRCheck_Capture`, `IPC_AdjError`, `Adj_VertLine`, `Adj_Control`, `TM_CheckE2P` +14 |
| `80353710` | `SaveBurninInfo` | 64 | Dati: `gTestInfo` | `ConfigSet` | `Adj_BurnIn`, `PM_Load` |
| `80353750` | `PM_Play` | 176 |  | `StringCmp_ParamValue`, `Cmd_Play` | in tabella: `CallBack` |
| `80353800` | `ParsingMediaTypeOnDataCopy` | 172 | Testi: `internal`, `external`, `partition_a` +2 | `strcmp` | `PM_DataCopy` |
| `803538ac` | `PM_DataCopy` | 236 | Testi: `%s %s`, `data copy`, `Parsing MediaType NG` | `strcpy`, `sscanf`, `TM_DrawMessagePos`, `ParsingMediaTypeOnDataCopy`, `Cmd_DataCopy` | in tabella: `CallBack` |
| `80353998` | `Adj_MainFct` | 332 | Testi: `lay`, `PM ADJ FCT STOP`, `PM ADJ FCT START`. Dati: `gTestInfo`, `gPM_CaptureInfo` | `StringCmp_ParamValue`, `strtol`, `TM_DrawMessage`, `ClearAllError`, `DCF_RecalculateDCFKey` | in tabella: `CallBack` |
| `80353ae4` | `Adj_Control` | 500 | Testi: `eck_process_id`, `process_id`, `ess_id`. Dati: `gTestInfo`, `gAdjControl` | `StringCmp_ParamValue`, `strtol`, `PM_ControlInspectionMark`, `Cmd_SignalNextAdj`, `DCF_RecalculateDCFKey` | in tabella: `CallBack` |
| `80353cd8` | `PM_BarrelExceptionHandler` | 8 | Vuota: non fa nulla | — | — |
| `80353ce0` | `Adj_OB` | 956 | Testi: `eview_skip`, `w_skip`, `# OB PREVIEW PARAMETER : %d %d %d %d %d %d` +4. Dati: `OB_info.8`, `gTestInfo` | `StringCmp_ParamValue`, `Printf_B`, `TM_ParamSettingOBCheck`, `sscanf` | in tabella: `CallBack` |
| `8035409c` | `Adj_Lens_Shading` | 496 | Testi: `ram`, `%d %d`. Dati: `gTestInfo`, `LSC_info.7` | `StringCmp_ParamValue`, `TM_ParamSettingLensShading`, `sscanf` | in tabella: `CallBack` |
| `8035428c` | `Adj_Defect` | 932 | Testi: `f_level_short`, `vel_short`, `short`. Dati: `on_Defect_test`, `gTestInfo` | `StringCmp_ParamValue`, `sscanf`, `TM_ParamSettingDefectivePixel` | in tabella: `CallBack` |
| `80354630` | `Adj_Sh_Close` | 1048 | Testi: `ram`, `%d %d %d %d %d %d`, `%d %d %d` +1. Dati: `shutter_info.6`, `gTestInfo` | `StringCmp_ParamValue`, `sscanf`, `AeAdjustGetIrisAdjustRange`, `DCF_RecalculateDCFKey`, `TM_ParamSettingShutterClose` | in tabella: `CallBack` |
| `80354a48` | `Adj_Strobe_Intensity` | 792 | Testi: `ram`, `%d %d %d %d`, `%d,%d` +3. Dati: `gTestInfo`, `flashinfo.5` | `StringCmp_ParamValue`, `TM_ParamSettingSTROBOadj`, `sscanf` | in tabella: `CallBack` |
| `80354d60` | `Adj_BatteryLevel` | 792 | Testi: `%d %d`. Dati: `gTestInfo`, `param_battery_level.4` | `StringCmp_ParamValue`, `I43_SetTimer`, `sscanf`, `TM_ParamSettingBatteryLevel` | in tabella: `CallBack` |
| `80355078` | `Adj_Check` | 552 | Testi: `p_write`, `ite`, `%ld %ld %ld` +2 | `StringCmp_ParamValue`, `TM_CheckSupportChinese`, `sscanf`, `AdjCheck_LockLevel`, `TM_CheckStrobe` +4 | in tabella: `CallBack` |
| `803552a0` | `Adj_HAPTIC` | 420 | Testi: `Haptic PWM Check : %s`, `HAPTIC_STRENTH_STOP`, `HAPTIC_STRENTH_LOW` +2 | `memset`, `snprintf`, `TM_DrawMessagePos`, `StringCmp_ParamValue`, `TM_DrawMessage` +1 | in tabella: `CallBack` |
| `80355444` | `Adj_Current_Consumption` | 164 | Testi: `ram` | `StringCmp_ParamValue` | in tabella: `CallBack` |
| `803554e8` | `Adj_TouchScreen` | 404 | Testi: `art`, `TOUCH TEST START`, `%d %d` +1. Dati: `touch_test_index_check.3` | `StringCmp_ParamValue`, `TM_DrawMessage`, `ui_osd_touch_area_test_state`, `sscanf`, `Sub_Wait_Touch` | in tabella: `CallBack` |
| `8035567c` | `Adj_CopyDemoClip` | 460 | Testi: `%s %d`, `COPY MP3`, `COPY PMP` +2. Dati: `gTestInfo` | `memset`, `StringCmp_ParamValue`, `sscanf`, `TM_AdjFailure`, `Cmd_Delay_4_UserOSDCheck` +1 | in tabella: `CallBack` |
| `80355848` | `Adj_SaveDefocus` | 524 | Testi: `focus_wide`, `s_wide`, `%d %d %d %d %d %d`. Dati: `param_defocus.2` | `StringCmp_ParamValue`, `sscanf`, `I43_SetClock`, `ConfigSet`, `Af_DefocusWrite2E2PRom` +1 | in tabella: `CallBack` |
| `80355a54` | `Adj_AdjDataHandle` | 400 | Testi: `fect_1`, `TRUE`, `All Adj Data`. Dati: `gTestInfo` | `StringCmp_ParamValue`, `sscanf`, `TM_DrawMessagePos`, `Cmd_CompareString`, `Cmd_AdjDataHandle` +4 | in tabella: `CallBack` |
| `80355be4` | `Adj_CheckTourInfoFile` | 20 |  | — | in tabella: `CallBack` |
| `80355bf8` | `Adj_BurnIn` | 336 | Testi: `rminate`, `ate`. Dati: `once.0`, `gTestInfo`, `first_count.1` | `StringCmp_ParamValue`, `SaveBurninInfo`, `sscanf` | in tabella: `CallBack` |
| `80355d48` | `Adj_FlashCheck` | 400 | Testi: `arge`, `PM_FLASH_CHARGE`, `PM_FLASH_CHECK` +2. Dati: `bFlashChargingDone`, `gTestInfo` | `StringCmp_ParamValue`, `TM_DrawMessage`, `Flash_StartCharging`, `strtol`, `I43_SendHCEMessage` +3 | in tabella: `CallBack` |
| `80355ed8` | `Adj_UserArea` | 332 |  | `StringCmp_ParamValue`, `strtol`, `Cmd_UserArea_CompareFile`, `Cmd_UserArea_Save`, `Cmd_UserArea_Load` +1 | in tabella: `CallBack` |
| `80356024` | `PM_CheckMCPError` | 1512 | Testi: `i:\nand_test.jpg`, `COPY ERROR`, `MCP OK` +6. Dati: `sSMediaStatus`, `gTestInfo` | `Sub_OSDClearScreen`, `SetSystemTimer`, `I43_SetParam`, `I43_MountStorageMedia`, `GetDirectFileSize` +14 | in tabella: `CallBack` |
| `8035660c` | `AeSet_gTestInfo_result` | 12 | Imposta `gTestInfo+0x8a` | — | `TM_CheckLensShading`, `TM_ParamSettingOBCheck`, `TM_ParamSettingDefectivePixel`, `TM_ParamSettingShutterClose`, `TM_ParamSettingLensShading` +1 |
| `80356618` | `AeGet_gTestInfo_result` | 12 | Restituisce `gTestInfo+0x8a` | — | `TM_ParamSettingLensShading` |
| `80356624` | `AeOBadjustWriteE2prom` | 80 |  | `AeHWSetConfig` | `AeAdjustBlackLiveview` |
| `80356674` | `PM_IsFileSave` | 20 | Dati: `gAdjControl` | — | `TM_CheckDefectPixel`, `TM_CheckShutterGainAdj`, `AeAdjustLSCRatio`, `AeAdjustMShutter`, `AeAdjustIRIS` +1 |
| `80356688` | `PM_IsE2promSave` | 20 | Dati: `gAdjControl` | — | `AeIsPME2PromSave` |
| `8035669c` | `PM_Check_Signal` | 288 | Testi: `p_163`, `Check Signal : %s`, `%d %d` | `memset`, `snprintf`, `TM_DrawMessagePos`, `StringCmp_ParamValue`, `sscanf` | in tabella: `CallBack` |
| `803567bc` | `PM_AECONVERGE` | 40 | Testi: `ce+w` | `I43_SetStatisticsPattern`, `DEBUG_SLEEP` | `Cmd_AE` |
| `803567e4` | `Cmd_Delay_4_UserOSDCheck` | 32 | Dati: `gAdjControl` | `TM_UserDelay` | `Adj_Af_Punt`, `Adj_Af_Zoom`, `Adj_Af_Etc`, `Adj_Af_Af`, `Adj_Af_Lens` +19 |
| `80356804` | `Cmd_Movie` | 532 | Testi: `MOVIE NULL`, `WAIT..`, `MOVIE PLAY` +4 | `TM_DrawMessage`, `HCE_WaitForMsg`, `I43_SendHCEMessage`, `I43_SetMode`, `HCE_WaitForCoachMode` +1 | `PM_Movie` |
| `80356a18` | `Cmd_Start` | 744 | Testi: `START NULL`, `PM_MOVIE_CAPTURE`, `PM_MACRO_CAPTURE` +23. Dati: `gTestInfo` | `TM_DrawMessage`, `LogFile_Type_Production_Result`, `AeSetOutInfoAE_OUTINFO_ADJMODE`, `AeDefectPixelSetting_PreviewInitial` | `PM_AdjTitle` |
| `80356d00` | `Cmd_ModeChange` | 108 | Testi: `MODE CHANGE` | `TM_DrawMessage`, `SetIsChangeMode`, `SetNextModeStatus`, `I43_SetStatisticsPattern`, `I43_SendHCEMessage` +3 | `PM_Mode` |
| `80356d6c` | `Cmd_PowerOFF` | 180 | Testi: `POWER OFF` | `TM_DrawMessage`, `FuncAf_Drv_MoveZoomStep`, `ConfigSaveAll`, `OsThreadSleepMS`, `I43_PowerOff` +2 | — |
| `80356e20` | `Cmd_Key` | 100 | Testi: `KEY DISABLED`, `KEY ENABLED` | `Hce_ButtonEnable`, `TM_DrawMessage` | `PM_Key` |
| `80356e84` | `Cmd_Format` | 172 | Testi: `FORMAT NULL`, `FORMAL ALL`, `FORMAT - KEEP` | `TM_DrawMessage`, `Cmd_Delay_4_UserOSDCheck`, `TM_MainFCTFormatResidentMem`, `TM_FormatExtMedia` | `PM_Format` |
| `80356f30` | `Cmd_Mount` | 144 | Testi: `MOUNT INTERNAL`, `MOUNT EXTERNAL`, `MOUNT NULL`. Dati: `gTestInfo` | `TM_DrawMessage`, `TM_AdjFailure`, `Cmd_Delay_4_UserOSDCheck`, `Sub_MountMemory` | `PM_Mount` |
| `80356fc0` | `Cmd_Set` | 988 | Testi: `SET NULL`, `PM SET FACTORY RESET`, `PM SET FOCUS ZONE` +23. Dati: `sSysSet`, `gPM_CaptureInfo`, `gSYSTEM` +1 | `TM_DrawMessage`, `Cmd_Delay_4_UserOSDCheck`, `I43_SetNextDCFKey`, `DCF_SaveDCFKey`, `DCF_SetScheme` +29 | `PM_Set`, `Adj_Af_ResolCaptureDefaultSetting` |
| `8035739c` | `Cmd_AE` | 736 | Testi: `AE NULL`, `AE PM LSC`, `%x %x %x` +14 | `TM_DrawMessage`, `Cmd_Delay_4_UserOSDCheck`, `sscanf`, `PM_LSC_ON_OFF`, `AeAdjSaveCaptureFixVar` +14 | `PM_AE` |
| `8035767c` | `Cmd_AF` | 252 | Testi: `AF S1`, `AF NULL`, `AF MODE` +4. Dati: `gTestInfo` | `TM_DrawMessage`, `Cmd_Delay_4_UserOSDCheck`, `Af_Adj_DisplayAfStep`, `strtol` | `PM_AF` |
| `80357778` | `Cmd_BackupConfigData` | 256 | Testi: `i:\config.txt`, `%d %d`. Dati: `gwE2PRomMap` | `DirectFsFileOpen`, `ConfigGet`, `snprintf`, `Printf_B`, `DirectFsFileWrite` +1 | — |
| `80357878` | `Sub_Set_USBMode` | 52 |  | `I43_UsbConnect`, `I43_SetUsbMode` | `Cmd_Usb` |
| `803578ac` | `Cmd_Usb` | 552 | Testi: `USB NULL`, `USB MASS`, `USB PIC.BRIDGE` +2. Dati: `gUseOneCard`, `gTestInfo`, `gStepOneCard` +2 | `TM_DrawMessage`, `Cmd_Delay_4_UserOSDCheck`, `SetDriveType`, `ConfigSet`, `I43_SendHCEMessage` +10 | `PM_Usb` |
| `80357ad4` | `Sub_Wait_Touch` | 1472 | Testi: `INVALID TOUCH`, `ESCAPE TOUCH TEST LOOP`, `TOUCH NG INDEX No.%d`. Dati: `sPM_TOUCH_TEST`, `gAdjControl`, `gTouchInfo` | `memset`, `TSP_ThreadGetState`, `HostGetMessage`, `ui_osd_touch_push`, `IsPowerButtonPressed` +22 | `Adj_TouchScreen` |
| `80358094` | `Cmd_SetVideoOut` | 120 | Testi: `PM V OUT TV`, `PM V OUT LCD`. Dati: `TestModeTvFlag` | `TM_DrawMessage`, `TM_MainFCTSelectTV` | `PM_SetVideoOut` |
| `8035810c` | `Cmd_Play` | 272 | Testi: `PM_PLAY`, `i:\test.wav`, `wav` +1. Dati: `gszStartupSound` | `memset`, `strtol`, `AudioComm_SoundOff`, `AudioComm_PlayClip`, `AudioComm_SoundOn` +5 | `PM_Play` |
| `8035821c` | `Cmd_SignalNextAdj` | 8 | Breve; unica chiamata a `TM_AUX_ONOFF` | `TM_AUX_ONOFF` | `Adj_Control` |
| `80358224` | `Sub_MakeFullPathName` | 380 | Testi: `c:\`, `%s%s`, `i:\` +3 | `snprintf` | `Cmd_AdjDataHandle` |

## Hce/System/Columbus/Production/PM\_Command.c

25 funzioni, da `803583a0` a `8035add0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `803583a0` | `Cmd_AdjDataHandle` | 420 | Testi: `BackUp OK!!`, `FILE OPEN FAIL!!`, `Restore OK!!`. Dati: `gTestInfo` | `DirectPoolAllocEx`, `Sub_MakeFullPathName`, `DirectFsFileOpen`, `DirectFsFileRead`, `DirectFsFileClose` +4 | `Adj_AdjDataHandle` |
| `80358544` | `Sub_Change_To_Minute` | 288 |  | — | `Cmd_RTCCheckByManual`, `Cmd_RtcCheck`, `Cmd_RTCCheck` |
| `80358664` | `Cmd_RTCCheckByManual` | 892 | Testi: `RTC MIN %ld SEC %d`, `BK MIN %ld SEC 0`, `TIME GAP(SEC) %ld` +4. Dati: `gTestInfo` | `I43_GetClock`, `ConfigGet`, `Sub_Change_To_Minute`, `snprintf`, `TM_DrawMessagePos` +8 | `PM_RTCCheckByManual` |
| `803589e0` | `Cmd_RtcCheck` | 1208 | Testi: `%d %d %d %d %d %d %d %d`, `RTC MIN %ld`, `BK MIN %ld` +7. Dati: `gTestInfo` | `memset`, `DirectFsFileRead`, `sscanf`, `I43_GetClock`, `Sub_Change_To_Minute` +15 | `PM_Load` |
| `80358e98` | `Cmd_RTCCheck` | 1252 | Testi: `%d %d %d %d %d %d %d`, `RTC MIN %ld`, `BK MIN %ld` +7. Dati: `gTestInfo`, `gAdjControl`, `gAdjFileHandle` +1 | `memset`, `HCE_SetDisplayMode`, `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `ButtonInit` +20 | `PM_RTCCheck` |
| `8035937c` | `Sub_Cmd_Delete_AllImage_ForBurnIn` | 924 | Testi: `Before IDLE Mode`, `Before Delete`, `Before DirectFsDirectoryChange DCIM` +12. Dati: `gCurrentError`, `sSMediaStatus` | `TM_DrawMessage`, `I43_SetStatisticsPattern`, `OsThreadSleepMS`, `DirectFsDirectoryChange`, `DirectFsDirectoryEntryGetEx2` +9 | `Cmd_Delete` |
| `80359718` | `Cmd_Delete` | 348 | Testi: `DEL SCRIPT`, `COLUMBUS_IEL_ADJ.TXT`, `DEL ONE` +3. Dati: `gAdjFileHandle`, `gAdjDeleted` | `I43_SetStatisticsPattern`, `I43_SendHCEMessage`, `OsThreadSleepMS`, `HCE_WaitForMsg`, `TM_DrawMessage` +7 | `PM_Delete` |
| `80359874` | `Sub_CaptureImage` | 76 | Dati: `gPM_CaptureInfo` | `TM_CaptureImage`, `HCE_SetDisplayMode` | `Cmd_Capture` |
| `803598c0` | `Cmd_Effect` | 368 | Testi: `EF NULL`, `Set EffectPhotoFrame`, `EF PHOTO.FRAME` +5. Dati: `sSysSet` | `TM_DrawMessage`, `Cmd_Delay_4_UserOSDCheck`, `SetCurrentModeStatus`, `ConfigSet`, `SetPreviousModeStatus` +3 | `PM_Effect` |
| `80359a30` | `Cmd_Capture` | 448 | Testi: `SH1`, `CAPTURE IMAGE`, `SH2` +2. Dati: `gPM_CaptureInfo` | `I43_SetStatisticsPattern`, `I43_SendHCEMessage`, `OsThreadSleepMS`, `HCE_WaitForMsg`, `TM_DrawMessage` +9 | `PM_Capture` |
| `80359bf0` | `Sub_Wait_Key` | 360 |  | `HostGetMessage`, `IsSh1ButtonPressed`, `IsSh2ButtonPressed`, `OsThreadSleepMS`, `HCE_PowerOff` | `Cmd_Wait`, `HCE_TestConstructor` |
| `80359d58` | `Cmd_Wait` | 1392 | Testi: `ce+w`, `WAIT NULL`, `3::::: wait time = %d hold_time = %d :::::  )` +14. Dati: `Param_Wait`, `gAdjControl`, `gTestInfo` | `I43_SetStatisticsPattern`, `TM_DrawMessage`, `Sub_Wait_Key`, `Cmd_Delay_4_UserOSDCheck`, `Printf_B` +12 | `OIS_ReturntoCenter_2`, `OIS_Download`, `Adj_AdjDataHandle`, `Cmd_Coach`, `PM_Wait` +6 |
| `8035a2c8` | `Cmd_Coach` | 452 | Testi: `COACH PLAY IMG`, `COACH IDLE`, `COACH VIEW` +4 | `Cmd_Delay_4_UserOSDCheck`, `TM_DrawMessage`, `I43_SetParam`, `GetTotalPicNum`, `I43_SetCurrentImage` +9 | `PM_Coach` |
| `8035a48c` | `Sub_OSDClearScreen` | 8 | Breve; unica chiamata a `osd_destruct` | `osd_destruct` | `PM_CheckMCPError`, `Cmd_Osd`, `Cmd_Upgrade_FirmWare`, `PM_SerialCheck`, `TM_CheckFW` +11 |
| `8035a494` | `Cmd_Osd` | 28 |  | `Sub_OSDClearScreen` | `PM_Osd` |
| `8035a4b0` | `Cmd_Upgrade_FirmWare` | 700 | Testi: `i:\COLUMBUS_IEL.ELF`, `i:\COLUMBUS_IELF.ELF`, `This is not Full F/W!` +5. Dati: `gAdjControl` | `GetDriveType`, `DirectFsFileOpen`, `Sub_MountMemory`, `I43_SetStatisticsPattern`, `I43_SendHCEMessage` +12 | `PM_Upgrade_FW` |
| `8035a76c` | `Cmd_DataCopy` | 404 | Testi: `i:\%s`. Dati: `sSMediaStatus` | `I43_MountStorageMedia`, `sprintf`, `DirectFsFileOpen`, `DirectPoolAllocEx`, `DirectFsFileRead` +3 | `PM_DataCopy` |
| `8035a900` | `Cmd_UserArea_Save` | 8 | Breve; unica chiamata a `ConfigSaveAll` | `ConfigSaveAll` | `Adj_UserArea` |
| `8035a908` | `Cmd_UserArea_Load` | 8 | Breve; unica chiamata a `ConfigLoadAll` | `ConfigLoadAll` | `Adj_UserArea` |
| `8035a910` | `mount_4_userarea_backup` | 64 |  | `I43_MountStorageMedia` | `Cmd_UserArea_CompareFile`, `Cmd_UserArea_DumpFile` |
| `8035a950` | `Cmd_UserArea_CompareFile` | 396 | Testi: `i:\userarea_dump.txt`. Dati: `gwE2PRomMap` | `DirectPoolAllocEx`, `NAND_ReadBlock`, `mount_4_userarea_backup`, `memset`, `DirectFsFileOpen` +6 | `Adj_UserArea` |
| `8035aadc` | `NAND_DumpMirroredBlock` | 300 | Testi: `i:\userarea_dump.csv`, `%d,`. Dati: `gwE2PRomMap`, `ZoomCtrlCheck` | `DirectFsFileOpen`, `NAND_ReadBlock_Test`, `sprintf`, `DirectFsFileWrite`, `DirectFsFileClose` | `Cmd_UserArea_DumpFile` |
| `8035ac08` | `Cmd_UserArea_DumpFile` | 28 |  | `mount_4_userarea_backup`, `NAND_DumpMirroredBlock` | `Adj_UserArea` |
| `8035ac24` | `Cmd_ConfigData_Read` | 428 | Testi: `i:\COLUMBUS_IEL_Configdata.txt`, `%d%s`. Dati: `gwE2PRomMap`, `gTestInfo` | `DirectFsFileOpen`, `sprintf`, `DirectFsFileWrite`, `OSDTextMsg`, `DirectFsFileClose` +4 | `PM_ConfigData_Backup` |
| `8035add0` | `Cmd_ConfigData_Write` | 988 | Testi: `i:\COLUMBUS_IEL_Configdata.txt`, `ConfigData_Val[ %d ] : %d`, `nData[ %d ] : %d`. Dati: `gwE2PRomMap` | `DirectPoolAllocEx`, `DirectFsFileOpen`, `DirectFsFileRead`, `strncpy`, `DirectFsFileClose` +4 | `PM_ConfigData_Backup` |

## Tra Hce/System/Columbus/Production/PM\_Command.c e Hce/System/Columbus/Production/PM\_System.c

62 funzioni, da `8035b1ac` a `8035ef04`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8035b1ac` | `PM_WavInteractiveTest` | 728 | Testi: `i:\`, `mondrian_83em_adj.txt`. Dati: `test_wav_ID.0`, `ulFontDefault` | `DirectFsDirectoryEntryGetEx2`, `strcmp`, `OSDClearScreen`, `IsLeftButtonPressed`, `strcat` +13 | in tabella: `CallBack` |
| `8035b484` | `Cmd_CompareString` | 176 |  | `toupper`, `strlen` | `Adj_AdjDataHandle` |
| `8035b534` | `Sub_ChangeDirectory` | 176 | Testi: `%s\%s` | `DirectFsDirectoryChange`, `sprintf` | — |
| `8035b5e4` | `TM_AUX_ONOFF` | 116 |  | `OsThreadSleepMS`, `I43_SetGPIOEx` | `Sub_Wait_Touch`, `Cmd_SignalNextAdj`, `Cmd_Wait`, `TM_AdjFailure`, `TM_CheckSupportChinese` +1 |
| `8035b658` | `TM_AUX_MENUAL_ONOFF` | 128 |  | `OsThreadSleepMS`, `I43_SetGPIOEx` | — |
| `8035b6d8` | `TM_OSDClearPart` | 132 |  | `I43_SetOSDDisplayAttr`, `I43_OSDDrawShape` | `AeHWScreenTextOut`, `TM_DrawMessagePos`, `TM_DrawMessage` |
| `8035b75c` | `TM_DrawMessagePos` | 132 |  | `TM_OSDClearPart`, `TextDraw` | `OIS_Download`, `IPC_AdjError`, `IPC_VertLineComp`, `Adj_VertLine`, `PM_DataCopy` +59 |
| `8035b7e0` | `TM_AdjFailure` | 180 | Testi: `PROCESS FAIL`. Dati: `gTestInfo`, `gAdjControl` | `LogFile_Type_Production_Result`, `AudioComm_GetSystemVol`, `AudioComm_CtrlSound`, `TM_AUX_ONOFF`, `I43_SetGPIOEx` +4 | `PM_ControlInspectionMark`, `Adj_CopyDemoClip`, `Adj_FlashCheck`, `PM_CheckMCPError`, `Cmd_Mount` +22 |
| `8035b894` | `TM_DrawMessage` | 108 |  | `TM_OSDClearPart`, `TextDraw` | `Adj_Af_Zoom`, `Adj_Af_Etc`, `Adj_Af_Af`, `Adj_Af_Lens`, `Adj_Af_Focus` +60 |
| `8035b900` | `Sub_MountMemory` | 236 | Testi: `MOUNT INTERNAL NG`, `MOUNT INTERNAL OK` | `I43_MountStorageMedia`, `TM_DrawMessage`, `OsThreadSleepMS`, `SetDriveType` | `Cmd_Mount`, `Cmd_Upgrade_FirmWare`, `TM_MainFCTFormatResidentMem`, `TM_ResetToFactory` |
| `8035b9ec` | `PM_InitializeGPIO` | 108 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `I43_SetGPIOEx` | `Cmd_Wait` |
| `8035ba58` | `PM_ActionCommand` | 432 | Testi: `step`, `%d STEP: SKIP`, `one_card`. Dati: `gCommandInOneCard`, `show_skip_osd.0`, `gStepOneCard` +1 | `memset`, `strcmp`, `sprintf`, `TM_DrawMessagePos`, `Cmd_Delay_4_UserOSDCheck` | `PM_Load` |
| `8035bc08` | `PM_OneCardAdjInit` | 20 | Dati: `gCommandInOneCard`, `gStepCompleted` | — | `HCE_TestConstructor` |
| `8035bc1c` | `Sub_GetStoredStepValue` | 64 |  | `Sub_OIS_GetUseOneCard`, `OIS_ReadFromE2P`, `ConfigGet` | `Adj_OneCard`, `PM_OneCard_Save_BackUpStep` |
| `8035bc5c` | `SaveOneCardStep` | 44 |  | `ConfigSet`, `ConfigSaveAll`, `OsThreadSleepMS` | `PM_OneCard_SaveStep`, `PM_OneCard_Save_BackUpStep` |
| `8035bc88` | `PM_OneCard_SaveStep` | 252 | Testi: `Curr step %d Next step %d`, `SAVE NEW ID`. Dati: `gUseOneCard`, `gSkipInspectionStep`, `gTestInfo` +3 | `memset`, `sprintf`, `TM_DrawMessagePos`, `I43_SendHCEMessage`, `OsThreadSleepMS` +3 | `Adj_OneCard` |
| `8035bd84` | `Adj_OneCard` | 1092 | Testi: `TEP %d: ERROR - EEPROM STEP: %d`, `STEP %d SUCCESS, STOP PM`, `i:\RESET_ONECARD.TXT` +5. Dati: `gStepOneCard`, `gCommandInOneCard`, `gUseOneCard` +5 | `StringCmp_ParamValue`, `strtol`, `ConfigGet`, `sprintf`, `TM_DrawMessagePos` +12 | in tabella: `CallBack` |
| `8035c1c8` | `PM_OneCard_Save_BackUpStep` | 272 | Testi: `SAVE NEW ID`, `NEW ID`. Dati: `gTestInfo`, `gStepCompleted`, `gAdjControl` | `memset`, `ConfigGet`, `Sub_GetStoredStepValue`, `TM_DrawMessagePos`, `SaveOneCardStep` +2 | `Adj_SaveDefocus`, `Cmd_RtcCheck`, `Cmd_RTCCheck`, `PM_SerialCheck`, `Hce_OnMSMediaEjected` |
| `8035c2d8` | `PM_GetToken` | 496 | Testi: `BUFF OVERFLOW` | `TM_DrawMessage`, `TM_UserDelay`, `strncpy` | `PM_Load` |
| `8035c4c8` | `PM_Param_Err` | 112 | Testi: `PARAM Err : %s, %s` | `sprintf`, `TM_DrawMessage`, `TM_UserDelay`, `HCE_WaitForMsg`, `GetIsPowerOff` +1 | `StringCmp_SubParamValue`, `StringCmp_ParamValue` |
| `8035c538` | `StringCmp_SubParamValue` | 228 |  | `strcmp`, `PM_Param_Err` | — |
| `8035c61c` | `StringCmp_ParamValue` | 256 |  | `strcmp`, `PM_Param_Err` | `Adj_Af_Punt`, `Adj_Af_Zoom`, `Adj_Af_Etc`, `Adj_Af_Af`, `Adj_Af_Lens` +59 |
| `8035c71c` | `PM_Load` | 1892 | Testi: `i:\COLUMBUS_IEL_DAT2.TXT`, `i:\COLUMBUS_IEL_ADJ.TXT`, `i:\COLUMBUS_IEL_RTC.TXT` +3. Dati: `gAdjFileHandle`, `gAdjDeleted`, `gAdjControl` +3 | `DirectFsFileOpen`, `DirectPoolAllocEx`, `DirectPoolFreeEx`, `HCE_PowerOff`, `DirectFsFileClose` +20 | `HCE_TestConstructor` |
| `8035ce80` | `PM_Init` | 324 | Dati: `gTestInfo`, `gAdjControl`, `gPmUsbEjected` +1 | `SetIsSoundFinished`, `IsUsbConnected`, `ConfigGet`, `TM_MainFCTSelectTV`, `ConfigSet` | `HCE_TestConstructor` |
| `8035cfc4` | `PM_Key` | 172 |  | `StringCmp_ParamValue`, `Cmd_Key` | in tabella: `CallBack` |
| `8035d070` | `PM_AdjTitle` | 172 |  | `StringCmp_ParamValue`, `Cmd_Start` | in tabella: `CallBack` |
| `8035d11c` | `PM_Mode` | 172 |  | `StringCmp_ParamValue`, `Cmd_ModeChange` | in tabella: `CallBack` |
| `8035d1c8` | `PM_SetDZoom` | 124 | Testi: `Invalid D.Zoom Level : %ld` | `strtol`, `SensorConfigView`, `SensorConfigCapture`, `Printf_B` | in tabella: `CallBack` |
| `8035d244` | `PM_ConfigSaveAll` | 20 | Breve; unica chiamata a `ConfigSaveAll` | `ConfigSaveAll` | in tabella: `CallBack` |
| `8035d258` | `PM_PowerOff` | 172 | Testi: `om_close`, `lose` | `StringCmp_ParamValue`, `TM_Optional_PowerOFF` | in tabella: `CallBack` |
| `8035d304` | `PM_Capture` | 204 | Testi: `ice` | `StringCmp_ParamValue`, `strtol`, `Cmd_Capture` | in tabella: `CallBack` |
| `8035d3d0` | `PM_Movie` | 172 |  | `StringCmp_ParamValue`, `Cmd_Movie` | in tabella: `CallBack` |
| `8035d47c` | `PM_Delete` | 172 |  | `StringCmp_ParamValue`, `Cmd_Delete` | in tabella: `CallBack` |
| `8035d528` | `PM_Format` | 172 |  | `StringCmp_ParamValue`, `Cmd_Format` | in tabella: `CallBack` |
| `8035d5d4` | `PM_Mount` | 172 | Testi: `ternal` | `StringCmp_ParamValue`, `Cmd_Mount` | in tabella: `CallBack` |
| `8035d680` | `PM_Effect` | 180 | Testi: `lor` | `StringCmp_ParamValue`, `Cmd_Effect` | in tabella: `CallBack` |
| `8035d734` | `PM_Set` | 180 | Testi: `g_size` | `StringCmp_ParamValue`, `Cmd_Set` | in tabella: `CallBack` |
| `8035d7e8` | `PM_AE` | 176 |  | `StringCmp_ParamValue`, `Cmd_AE` | in tabella: `CallBack` |
| `8035d898` | `PM_AF` | 180 |  | `StringCmp_ParamValue`, `Cmd_AF` | in tabella: `CallBack` |
| `8035d94c` | `PM_Focus` | 236 | Testi: `AF fixed POS` | `StringCmp_ParamValue`, `strtol`, `TM_DrawMessage` | — |
| `8035da38` | `PM_Delay` | 60 |  | `strtol`, `TM_UserDelay` | in tabella: `CallBack` |
| `8035da74` | `PM_Upgrade_FW` | 172 |  | `StringCmp_ParamValue`, `Cmd_Upgrade_FirmWare` | in tabella: `CallBack` |
| `8035db20` | `PM_Usb` | 172 | Testi: `ss_storage`, `torage` | `StringCmp_ParamValue`, `Cmd_Usb` | in tabella: `CallBack` |
| `8035dbcc` | `PM_Osd` | 336 | Testi: `ear`. Dati: `gAdjControl` | `StringCmp_ParamValue`, `Cmd_Osd`, `sscanf`, `TM_DrawMessagePos` | in tabella: `CallBack` |
| `8035dd1c` | `PM_Lcd` | 244 | Dati: `sCurrButtons` | `StringCmp_ParamValue`, `SetDisplayOn` | in tabella: `CallBack` |
| `8035de10` | `PM_Coach` | 172 |  | `StringCmp_ParamValue`, `Cmd_Coach` | in tabella: `CallBack` |
| `8035debc` | `PM_Wait` | 360 | Testi: `_btn`, `::::: wait time & hold_time = null :::::  )`, `1::::: wait time = %d hold_time = %d :::::  )` +2. Dati: `Param_Wait` | `StringCmp_ParamValue`, `strtol`, `Printf_B`, `Cmd_Wait`, `sscanf` | in tabella: `CallBack` |
| `8035e024` | `PM_SetVideoOut` | 172 |  | `StringCmp_ParamValue`, `Cmd_SetVideoOut` | in tabella: `CallBack` |
| `8035e0d0` | `PM_Dummy` | 108 | Testi: `DUMMY : %s, %s`. Dati: `sCurrButtons` | `sprintf`, `TM_DrawMessage`, `TM_UserDelay`, `HCE_WaitForMsg` | in tabella: `CallBack` |
| `8035e13c` | `PM_SerialCheck` | 864 | Testi: `adjust6.txt`, `S/N LENGTH ERROR`, `S_IEL_DAT2.TXT` +1. Dati: `gTestInfo`, `gAdjControl`, `gAdjFileHandle` +1 | `StringCmp_ParamValue`, `HCE_SetDisplayMode`, `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `ButtonInit` +19 | in tabella: `CallBack` |
| `8035e49c` | `PM_RTCCheck` | 152 | Testi: `use`. Dati: `gUseOneCard`, `gStepOneCard`, `gIgnoreSaveStep` | `strcmp`, `ConfigSet`, `Cmd_RTCCheck` | in tabella: `CallBack` |
| `8035e534` | `PM_RTCCheckByManual` | 460 | Testi: `%d %d %d %d %d`, `%d %d`. Dati: `rtc_min_time.0`, `rtc_max_time.1` | `StringCmp_ParamValue`, `Cmd_RTCCheckByManual`, `sscanf`, `I43_SetClock`, `ConfigSet` | in tabella: `CallBack` |
| `8035e700` | `PM_Debug` | 164 | Testi: `b_disconnect`, `sconnect`, `nect` | `StringCmp_ParamValue` | — |
| `8035e7a4` | `PM_ConfigData_Backup` | 216 |  | `StringCmp_ParamValue`, `Cmd_ConfigData_Read`, `Cmd_ConfigData_Write` | in tabella: `CallBack` |
| `8035e87c` | `PM_AFStep_EVChecker` | 264 | Testi: `splay`, `%d %d`. Dati: `gTestInfo`, `gEvAFStep` | `StringCmp_ParamValue`, `sscanf` | in tabella: `CallBack` |
| `8035e984` | `Fpga_BMP_Write` | 264 | Testi: `i:\ani_upgrade.txt`. Dati: `gSWInstance` | `SW_ChunkLoad_LoadAllBlocks`, `ZoomClose`, `CCD_PowerOff`, `PwmTimerLedEnable`, `FpgaBmpWrite` +6 | `PM_Fpga`, `MountMedia` |
| `8035ea8c` | `Fpga_get_version` | 324 | Testi: `%d.%d`, `FPGA Ver OK : %s`, `FPGA Ver NG : %s`. Dati: `gSerialFalshRegisters`, `gTestInfo` | `FpgaSetPower`, `FpgaCheckVersion`, `snprintf`, `strcmp`, `sprintf` +1 | `PM_Fpga` |
| `8035ebd0` | `Fpga_get_id` | 184 | Testi: `Serail Flash Err %x%x%x`, `Serial Flash OK 0x%x%x%x`. Dati: `gSerialFalshRegisters` | `FpgaSetPower`, `OsThreadSleepMS`, `Fpga2RomRDID`, `sprintf`, `TM_DrawMessagePos` | `PM_Fpga` |
| `8035ec88` | `Fpga_display_test` | 148 | Testi: `FRONT LCD test -> Sample color bar` | `FpgaSetPower`, `OsThreadSleepMS`, `FrontLCDPower`, `FrontLCDInit`, `FpgaSetIconview` +4 | `PM_Fpga` |
| `8035ed1c` | `Fpga_display_FrontLCD` | 140 |  | `FpgaSetPower`, `FrontLCDPower`, `OsThreadSleepMS`, `FrontLCDInit`, `FrontLCDBacklight` +1 | `PM_Fpga` |
| `8035eda8` | `PM_Fpga` | 348 | Testi: `p_write`, `ite` | `StringCmp_ParamValue`, `dp_get_device_info`, `dp_main`, `strtol`, `Fpga_display_FrontLCD` +4 | in tabella: `CallBack` |
| `8035ef04` | `PM_ConfigCheck_Area` | 112 | Testi: `FW Version NG` | `ConfigGet`, `TM_DrawMessagePos`, `Cmd_Wait` | in tabella: `CallBack` |

## Hce/System/Columbus/Production/PM\_System.c

16 funzioni, da `8035ef74` a `803609c0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8035ef74` | `TM_CheckE2PREAD` | 640 | Testi: `Addr,%d,Data,%d%s`, `i:\COLUMBUS_IEL_E2PR.CSV`. Dati: `gAdjControl`, `gTestInfo` | `ConfigGet`, `sprintf`, `TM_DrawMessagePos`, `DirectFsFileOpen`, `DirectFsFileWrite` +6 | `Adj_Check` |
| `8035f1f4` | `TM_CheckE2PWRITE` | 76 | Testi: `Address: %d  Value: %d` | `ConfigSet`, `sprintf`, `TM_DrawMessagePos` | `Adj_Check` |
| `8035f240` | `TM_CheckE2P` | 564 | Testi: `i:\COLUMBUS_IEL_E2PC.CSV`, `,%d,%ld,%s%s`, `, Offset Address, Read Data, Read Result%s`. Dati: `gAdjControl`, `gTestInfo` | `PM_ControlInspectionMark`, `ConfigGet`, `DirectFsFileOpen`, `sprintf`, `DirectFsFileWrite` +7 | `Adj_Check` |
| `8035f474` | `TM_CheckFW` | 236 | Testi: `FW VERSION %d`, `FW VERSION OK`, `FW VERSION NG`. Dati: `sSysSet`, `gTestInfo` | `Sub_OSDClearScreen`, `sprintf`, `TM_DrawMessagePos`, `TM_AdjFailure` | `Adj_Check` |
| `8035f560` | `TM_CheckStrobe` | 228 | Testi: `count: %d` | `PM_ControlInspectionMark`, `AeGetOutInfoAE_OUTINFO_FLON`, `I43_ConfirmStore`, `I43_SetMode`, `HCE_CheckCoachMode` +4 | `Adj_Check` |
| `8035f644` | `TM_CheckSupportChinese` | 164 |  | `AudioComm_GetSystemVol`, `AudioComm_CtrlSound`, `I43_SetGPIOEx`, `ConfigGet`, `TM_AUX_ONOFF` +3 | `Adj_Check` |
| `8035f6e8` | `TM_MainFCTSelectTV` | 236 | Dati: `gAdjControl`, `sCurrButtons`, `bTV_Prodmode` | `PWTouchClearScreen`, `MenuOsdAttrib`, `SetCoachMode`, `SetIsChangeMode`, `SetNextModeStatus` +1 | `Cmd_SetVideoOut`, `PM_Init` |
| `8035f7d4` | `TM_MainFCTUpgradeFirmware` | 420 | Testi: `i:\COLUMBUS_IEL.ELF`, `i:\COLUMBUS_IELF.ELF`, `FULL VERSION .....` +3. Dati: `gCoachMode` | `DirectFsFileOpen`, `I43_SetMode`, `HCE_WaitForCoachMode`, `HCE_SetDisplayMode`, `Sub_OSDClearScreen` +12 | `Cmd_Upgrade_FirmWare` |
| `8035f978` | `TM_MainFCTCaptureVideoClip` | 388 | Testi: `ce+w`. Dati: `gOnVideoCapturePM` | `GetNextModeStatus`, `SetIsChangeMode`, `SetNextModeStatus`, `HCE_ChangeHCEMode`, `OSDButtonEvent` +16 | `Cmd_Capture` |
| `8035fafc` | `TM_MainFCTFormatResidentMem` | 752 | Testi: `Format Resident Mem`, `I:\DCIM\100SSCAM\SI850001.JPG`, `I:\DCIM\100SSCAM\SI850002.JPG` +6. Dati: `gTestInfo` | `SetCoachMode`, `Sub_OSDClearScreen`, `TM_DrawMessage`, `Sub_MountMemory`, `TM_AdjFailure` +10 | `Cmd_Format` |
| `8035fdec` | `TM_FormatExtMedia` | 748 | Testi: `i:\COLUMBUS_IEL_ADJ.TXT`, `i:\test.WAV` | `I43_MountStorageMedia`, `DirectPoolAllocEx`, `DirectFsFileOpen`, `I43_FormatStorageMedia`, `DirectPoolFreeEx` +3 | `Cmd_Format` |
| `803600d8` | `FileWritingforBurninCount` | 720 | Testi: `i:\COLUMBUS_IEL_BURN.CSV`, `,Repeat Count, Op Count, %s`, `%d, %d, %s` +1. Dati: `is_first_call.3`, `before_burn_data.5`, `gTestInfo` +2 | `memset`, `DirectPoolAllocEx`, `DirectFsFileOpen`, `sprintf`, `DirectFsFileRead` +4 | `PM_Load` |
| `803603a8` | `TM_SetBatLevel_Check` | 984 | Testi: `STARTING...`, `ADC ERROR! VAL : %d`, `i:\COLUMBUS_IEL_BAT.CSV` +13 | `TM_DrawMessagePos`, `BatteryGetLevel`, `OsThreadSleepMS`, `sprintf`, `ConfigSet` +8 | `TM_ParamSettingBatteryLevel` |
| `80360780` | `TM_ParamSettingBatteryLevel` | 292 | Dati: `gTestInfo`, `gAdjControl` | `HCE_SetDisplayMode`, `PM_ControlInspectionMark`, `FlashCharge`, `I43_SendHCEMessage`, `OsThreadSleepMS` +5 | `Adj_BatteryLevel` |
| `803608a4` | `AdjCheck_LockLevel` | 284 | Testi: `LOCK NG    ADC : %d`, `OK    ADC : %d`. Dati: `gTestInfo`, `sSysSet` | `OsThreadSleepMS`, `BatteryConfigGet`, `BatteryGetLevel`, `TM_UserDelay`, `sprintf` +5 | `Adj_Check` |
| `803609c0` | `TM_CheckTouchTest` | 540 | Testi: `i:\COLUMBUS_IEL_TOUCH.CSV`, `,Count, Area, (X:Y), Result`, `nt, Area, (X:Y), Result` +6. Dati: `gTouchInfo` | `DirectFsFileOpen`, `DirectFsFileClose`, `DirectPoolAllocEx`, `DirectFsFileRead`, `DirectPoolFreeEx` +3 | `Sub_Wait_Touch` |

## Tra Hce/System/Columbus/Production/PM\_System.c e Hce/System/Columbus/Production/PM\_OIS.c

11 funzioni, da `80360bdc` a `803610a4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80360bdc` | `SaveDefocusValue` | 192 | Testi: `i:\COLUMBUS_IEL_DAT2.TXT`, `i:\COLUMBUS_IEL_RTC.TXT`. Dati: `sSysSet`, `sKeyBuff` | `I43_SetTimer`, `I43_MountStorageMedia`, `DirectFsFileOpen`, `DirectFsFileClose`, `SetNextModeStatus` +1 | — |
| `80360c9c` | `CheckDefocusFile` | 124 | Testi: `i:\COLUMBUS_IEL_DAT2.TXT`, `i:\COLUMBUS_IEL_RTC.TXT` | `DirectFsFileOpen`, `DirectFsFileClose` | — |
| `80360d18` | `TM_DrawOpCount` | 72 | Testi: `OP COUNT: %d` | `sprintf`, `TM_DrawMessagePos` | `PM_Load` |
| `80360d60` | `TM_DrawRepeatCount` | 224 | Testi: `COUNT( %d / %d )`. Dati: `once.1`, `first_count.2` | `sprintf`, `TM_DrawMessagePos` | `PM_Load` |
| `80360e40` | `PM_DisplayBatValue` | 112 | Testi: `ADC VAL : %d`. Dati: `gTestInfo` | `BatteryGetLevel`, `sprintf`, `TM_DrawMessagePos` | `TimerHandler` |
| `80360eb0` | `PM_Check_Destroy_USB` | 200 | Testi: `USB DESTROY`. Dati: `bbacklight_on.0`, `bOnLCD`, `sCurrButtons` | `Sub_OSDClearScreen`, `TM_DrawMessagePos`, `I43_SetGPIOEx`, `AudioComm_Beep`, `SetDisplayOn` | `CheckScriptOnDisconnedUSB` |
| `80360f78` | `CheckScriptOnDisconnedUSB` | 264 | Testi: `i:\COLUMBUS_IEL_DAT2.TXT`, `i:\adjust6.txt`. Dati: `sSysSet`, `gPmUsbEjected`, `sKeyBuff` | `I43_SetTimer`, `Card_GetExistence`, `I43_MountStorageMedia`, `IsPowerButtonPressed`, `Card_Reset_HW` +5 | `HceMain`, `HCE_OnPCProcessKeys`, `HCE_WaitForMsg` |
| `80361080` | `Sub_OIS_SetOtherInfo` | 12 | Imposta `GetOtherOISInfo` | — | `Adj_OIS` |
| `8036108c` | `Sub_OIS_SetUseOneCard` | 12 | Imposta `OisUseOneCard` | — | `Adj_OIS` |
| `80361098` | `Sub_OIS_SetSaveUserArea` | 12 | Imposta `OisSaveUserArea` | — | `Adj_OIS` |
| `803610a4` | `PM_OIS_Cent4Resol_E2PWrt` | 464 | Testi: `res_point %d move_amount %x` | `OIS_WriteToE2P`, `memset`, `sprintf`, `TM_DrawMessagePos` | `Adj_OIS` |

## Hce/System/Columbus/Production/PM\_OIS.c

21 funzioni, da `80361274` a `803632e4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80361274` | `PM_OIS_EEPROMRead` | 608 | Testi: `ADDR %x DATA %x`, `i:\COLUMBUS_IEL_OIS_EEP.CSV`, `Addr,0x%x,Data,0x%x%s`. Dati: `gAdjControl`, `gTestInfo` | `memset`, `OIS_ReadFromE2PForPm`, `sprintf`, `TM_DrawMessagePos`, `OsThreadSleepMS` +7 | `Adj_OIS` |
| `803614d4` | `PM_OIS_Download` | 96 | Testi: `OIS FW Download`, `OIS FW Download OK` | `TM_DrawMessagePos`, `OIS_Mode_Download`, `OsThreadSleepMS`, `OIS_ZReset`, `OIS_Download` | `Adj_OIS` |
| `80361534` | `PM_OIS_System_Check` | 392 | Testi: `OIS System Check`, `System Check`, `em Check` +6. Dati: `gTestInfo` | `PM_ControlInspectionMark`, `TM_DrawMessagePos`, `OsThreadSleepMS`, `OIS_Run_Cmd`, `OIS_Run_Status` | `Adj_OIS` |
| `803616bc` | `Sub_OIS_ReadStatus` | 44 |  | `OIS_Read_Cmd`, `OsThreadSleepMS`, `OIS_Read_Status` | `PM_OIS_ReadCenteringValue`, `PM_OIS_CheckFW`, `PM_OIS_Check_HallData`, `PM_OIS_Check`, `Sub_OIS_WriteDataFromLSItoE2P` +1 |
| `803616e8` | `Sub_OIS_GetOtherInfo` | 12 | Restituisce `GetOtherOISInfo` | — | `PM_OIS_Centering` |
| `803616f4` | `PM_OIS_ReadCenteringValue` | 996 | Testi: `OIS CHECK CENTERING VALUE`, `HALL X MAX NG : %4d`, `HALL X MIN NG : %4d` +7. Dati: `gTestInfo` | `memset`, `TM_DrawMessagePos`, `Sub_OIS_ReadStatus`, `sprintf`, `OsThreadSleepMS` +1 | `Adj_OIS` |
| `80361ad8` | `Sub_OIS_GetSaveUserArea` | 12 | Restituisce `OisSaveUserArea` | — | `PM_OIS_Centering` |
| `80361ae4` | `PM_OIS_CheckE2PAdjust` | 1196 | Testi: `ADDRESS 0x0000 0x%x`, `OIS_ADJUST_NOT_DONE`, `ADJUST Y VALUE 0x%x` +20 | `OsThreadSleepMS`, `Sub_OSDClearScreen`, `OIS_ReadFromE2P`, `sprintf`, `TM_DrawMessagePos` +2 | `Adj_OIS` |
| `80361f90` | `PM_OIS_CheckFW` | 508 | Testi: `%s %s`, `%d.%d`, `OIS FW CHECK OK : %s` +1. Dati: `gTestInfo` | `PM_ControlInspectionMark`, `sscanf`, `I43_SetGPIOEx`, `OsThreadSleepMS`, `OIS_Run_Status` +4 | `Adj_OIS` |
| `8036218c` | `PM_OIS_Check_HallData` | 804 | Testi: `OIS Check Hall Data`, `ata`, `Check Hall Data` +11. Dati: `gTestInfo` | `PM_ControlInspectionMark`, `TM_DrawMessagePos`, `OsThreadSleepMS`, `ConfigGet`, `snprintf` +2 | `Adj_OIS` |
| `803624b0` | `PM_OIS_Check` | 1272 | Testi: `OIS Check`, `HALL DIFF X NG : %4d`, `HALL DIFF Y OK : %4d` +7. Dati: `gAdjControl`, `gTestInfo`, `core_buffer` +1 | `PM_ControlInspectionMark`, `TM_DrawMessagePos`, `Sub_OIS_ReadStatus`, `sprintf`, `OIS_Stop_Centering` +8 | `Adj_OIS` |
| `803629a8` | `Sub_OIS_WriteDataFromLSItoE2P` | 244 | Chiama tramite puntatore | `Sub_OIS_ReadStatus`, `OsThreadSleepMS`, `OIS_WriteToE2P` | `PM_OIS_WriteDataFromLSItoE2P` |
| `80362a9c` | `PM_OIS_WriteDataFromLSItoE2P` | 576 | Testi: `CENTER        X %x Y %x`, `MAX BEFORE    X %x Y %x`, `MAX AFTER     X %x Y %x` +5 | `OsThreadSleepMS`, `Sub_OSDClearScreen`, `Sub_OIS_WriteDataFromLSItoE2P`, `sprintf`, `TM_DrawMessagePos` | `Adj_OIS` |
| `80362cdc` | `PM_OIS_write_hallcenter` | 520 | Testi: `hall_x_value`, `hall_y_value`, `i:\COLUMBUS_IEL_OIS_READ_HALLCENTER.CSV` +2. Dati: `gTestInfo` | `OIS_Read_Cmd`, `OsThreadSleepMS`, `OIS_Read_Status`, `Printf_FB`, `DirectFsFileOpen` +7 | `Adj_OIS` |
| `80362ee4` | `Sub_OIS_WriteDataFromE2PtoLSI` | 116 |  | `OIS_ReadFromE2P`, `OIS_WriteToLSI`, `OsThreadSleepMS`, `OIS_Run_Status` | `PM_OIS_WriteDataFromE2PtoLSI` |
| `80362f58` | `PM_OIS_WriteDataFromE2PtoLSI` | 584 | Testi: `CENTER        X %x Y %x`, `MAX BEFORE    X %x Y %x`, `MAX AFTER     X %x Y %x` +5 | `OsThreadSleepMS`, `Sub_OSDClearScreen`, `Sub_OIS_WriteDataFromE2PtoLSI`, `sprintf`, `TM_DrawMessagePos` +1 | `Adj_OIS` |
| `803631a0` | `Sub_OIS_GetUseOneCard` | 12 | Restituisce `OisUseOneCard` | — | `Sub_GetStoredStepValue` |
| `803631ac` | `Sub_OIS_Powerbtn_check` | 40 |  | `IsPowerButtonPressed`, `HCE_PowerOff` | `PM_OIS_Check_3`, `PM_OIS_Enable_for_check`, `PM_OIS_Centering` |
| `803631d4` | `PM_OIS_Check_3` | 136 |  | `OIS_Run_Cmd`, `OIS_Run_Status`, `OsThreadSleepMS`, `Sub_OIS_Powerbtn_check` | `Adj_OIS` |
| `8036325c` | `PM_OIS_Enable_for_check` | 136 |  | `OIS_Run_Cmd`, `OIS_Run_Status`, `OsThreadSleepMS`, `Sub_OIS_Powerbtn_check` | `Adj_OIS` |
| `803632e4` | `PM_OIS_Centering` | 3172 | Testi: `OIS Centering`, `i:\COLUMBUS_IEL_OIS_CENTERING.CSV`, `, , %d, -%d, %d, -%d, %d, %d, %s, %s` +35. Dati: `gTestInfo`, `gAdjControl`, `guiGsiuProgramStart` +1 | `memset`, `PM_ControlInspectionMark`, `TM_DrawMessagePos`, `OIS_Run_Cmd`, `OsThreadSleepMS` +20 | `Adj_OIS` |

## Tra Hce/System/Columbus/Production/PM\_OIS.c e Hce/System/Columbus/Production/PM\_AccelerMeter.c

4 funzioni, da `80363f48` a `80364d70`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80363f48` | `OIS_Centering_Init` | 128 | Testi: `ce+w`. Dati: `gTestInfo`, `TiltLensAssyCapture` | `AeMotorInit`, `I43_SetMode`, `HCE_WaitForCoachMode`, `AeConstructor`, `AeStart` +2 | `OIS_Calc_TiltStep` |
| `80363fc8` | `OIS_Calc_TiltStep` | 148 | Dati: `flag.0` | `I43_SendHCEMessage`, `OsThreadSleepMS`, `HCE_WaitForMsg`, `Sub_OSDClearScreen`, `Adj_Tilt_Cmd_Run` +3 | `Adj_OIS` |
| `8036405c` | `Adj_OIS` | 3348 | Testi: `scan_para`, `scan`, `judge` +35. Dati: `Cent4Resol_Move_Amount.2`, `param_OIS.1`, `gTestInfo` +4 | `StringCmp_ParamValue`, `sscanf`, `strcmp`, `Af_Get_OutInfo`, `PM_OIS_Cent4Resol_E2PWrt` +41 | in tabella: `CallBack` |
| `80364d70` | `Sub_Accel_SensitivityGet` | 744 | Testi: `GET AXIS DATA`, `%s %d %d %d`, `Sub_Accel_SensitivityGet`. Dati: `gSensitivity_x_get1`, `gSensitivity_y_get1`, `gSensitivity_z_get1` +3 | `Accel_SPIInit`, `Accel_SingleByteRead`, `OsThreadSleepMS`, `Accel_SingleByteWrite`, `ConfigSet` +3 | `Adj_AccelCalibSensitivity` |

## Hce/System/Columbus/Production/PM\_AccelerMeter.c

8 funzioni, da `80365058` a `80366bd8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80365058` | `Adj_AccelSelfTest` | 2056 | Testi: `range`, `%d %d`, `self test on    x : %d  y : %d  z : %d` +9. Dati: `gAccelSelfTest`, `gAdjControl`, `gTestInfo` | `StringCmp_ParamValue`, `sscanf`, `Accel_SPIInit`, `OsThreadSleepMS`, `Accel_SingleByteWrite` +13 | in tabella: `CallBack` |
| `80365860` | `FileWriteForCheck` | 732 | Testi: `NO %s`, `, , %s, %d, %d, %s, %s`, `, , axis, origin_value, value, Result %s` +4. Dati: `yy_chk` | `sprintf`, `DirectFsFileOpen`, `snprintf`, `DirectFsFileWrite`, `DirectFsFileClose` +4 | `Sub_Accel_Check` |
| `80365b3c` | `Sub_Accel_Check` | 1392 | Testi: `Sub_Accel_Check`, `%s axis %d min %d val %d max %d`, `RANGE OK!!` +1. Dati: `gTestInfo`, `gAdjControl` | `Accel_SPIInit`, `Accel_SingleByteRead`, `OsThreadSleepMS`, `Accel_SingleByteWrite`, `Accel_MultiByteRead` +5 | `Adj_AccelCheck` |
| `803660ac` | `Adj_AccelCheck` | 376 | Testi: `axis`, `%d %d`. Dati: `gAccelDataShow` | `StringCmp_ParamValue`, `sscanf`, `Sub_Accel_Check` | in tabella: `CallBack` |
| `80366224` | `FileWriteForOffset` | 648 | Testi: `i:\COLUMBUS_IEL_ACCEL_OFFSET.CSV`, `, , %s, %d, %s`, `, , axis, value %s` | `DirectFsFileOpen`, `snprintf`, `DirectFsFileWrite`, `DirectFsFileClose`, `DirectPoolAllocEx` +3 | `Sub_Accel_CalibrationOffset` |
| `803664ac` | `Sub_Accel_CalibrationOffset` | 1288 | Testi: `1 cal val  x : %d  y : %d  z : %d`, `2 cal val  x : %d  y : %d  z : %d`, `RANGE OUT!!`. Dati: `gAdjControl`, `gAccelOffsetSaveAll`, `gTestInfo` | `Accel_SPIInit`, `Accel_SingleByteRead`, `OsThreadSleepMS`, `Accel_SingleByteWrite`, `Accel_MultiByteRead` +6 | `Adj_AccelCalibOffset` |
| `803669b4` | `Adj_AccelCalibOffset` | 548 | Testi: `pos`, `%d %d`. Dati: `gAccelOffsetSaveAll` | `StringCmp_ParamValue`, `sscanf`, `Sub_Accel_CalibrationOffset`, `ConfigSet` | in tabella: `CallBack` |
| `80366bd8` | `Sub_Accel_CalibrationSensitivity` | 936 | Testi: `i:\COLUMBUS_IEL_ACCEL_SENSITIVITY.CSV`, `, , %s, %d, %s, %s`, `%s %d` +3. Dati: `gAdjControl`, `gTestInfo`, `gSensitivity_y_get1` +5 | `DirectFsFileOpen`, `snprintf`, `DirectFsFileWrite`, `DirectFsFileClose`, `Printf_B` +7 | `Adj_AccelCalibSensitivity` |

## Tra Hce/System/Columbus/Production/PM\_AccelerMeter.c e Hce/System/Columbus/Production/TestCommon.c

12 funzioni, da `80366f80` a `803678a8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80366f80` | `Adj_AccelCalibSensitivity` | 432 | Testi: `t_1`, `%d %d` | `StringCmp_ParamValue`, `ConfigSet`, `sscanf`, `Sub_Accel_CalibrationSensitivity`, `Sub_Accel_SensitivityGet` | in tabella: `CallBack` |
| `80367130` | `HCE_OnTestProcessKeys` | 8 | Vuota: non fa nulla | — | in tabella: `psTestPrimLoop` |
| `80367138` | `HCE_OnTestSecondaryKeys` | 8 | Vuota: non fa nulla | — | in tabella: `psTestSecLoop` |
| `80367140` | `HCE_TestConstructor` | 1004 | Testi: `OIS FAIL!!`. Dati: `gModeStatus`, `bPCMode`, `sSysSet` +9 | `FD_SetMode`, `Card_VerifyMount`, `S_SetBootEvent`, `IsUsbConnected`, `AeSetSystemSceneMode` +41 | in tabella: `asHCEModes` |
| `8036752c` | `TM_ParamSettingOBCheck` | 168 |  | `PM_ControlInspectionMark`, `TM_OBCheck`, `AeSet_gTestInfo_result` | `Adj_OB` |
| `803675d4` | `TM_ParamSettingDefectivePixel` | 168 |  | `PM_ControlInspectionMark`, `TM_CheckDefectPixel`, `AeSet_gTestInfo_result` | `Adj_Defect` |
| `8036767c` | `TM_ParamSettingShutterClose` | 152 |  | `PM_ControlInspectionMark`, `TM_CheckShutterGainAdj`, `AeSet_gTestInfo_result` | `Adj_Sh_Close` |
| `80367714` | `TM_ParamSettingLensShading` | 104 |  | `PM_ControlInspectionMark`, `TM_CheckLensShading`, `AeSet_gTestInfo_result`, `AeGet_gTestInfo_result`, `ConfigSet` | `Adj_Lens_Shading` |
| `8036777c` | `TM_ParamSettingSTROBOadj` | 128 | Testi: `Flash AWB Adj` | `AwbSetGatheringMode`, `TM_DrawMessage`, `PM_ControlInspectionMark`, `TM_CheckSTROBOadj`, `AeSet_gTestInfo_result` | `Adj_Strobe_Intensity` |
| `803677fc` | `TM_ResetToFactory` | 164 | Dati: `sSysSet` | `SetResetAll`, `SetLanguage`, `SetVideoOut`, `I43_SetClock`, `SetDCFInfo` +4 | `Cmd_Set` |
| `803678a0` | `TM_SetZoomStep` | 8 | Vuota: non fa nulla | — | — |
| `803678a8` | `TM_CaptureImage` | 1428 | Testi: `CAPTURE OK`, `ce+w`, `CAPTURE SH1` +5. Dati: `gTestInfo`, `sSysSet`, `gAdjControl` +3 | `SetSysFlashMode`, `I43_SendHCEMessage`, `I43_SetImageProcessingEnable`, `I43_GetCaptureStatus`, `OsThreadSleepMS` +40 | `Sub_CaptureImage` |

## Hce/System/Columbus/Production/TestCommon.c

1 funzioni, da `80367e3c` a `80367e3c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80367e3c` | `TM_FileWritingforDefectPixel` | 1632 | Testi: `i:\COLUMBUS_IEL_DEFECT.CSV`, `DEFECT.CSV`, `CT.CSV` +22 | `DirectFsFileOpen`, `DirectPoolAllocEx`, `__extendsfdf2`, `sprintf`, `DirectFsFileWrite` +3 | `TM_CheckDefectPixel` |

## Tra Hce/System/Columbus/Production/TestCommon.c e Hce/System/Columbus/Common/Upgrade.c

13 funzioni, da `8036849c` a `803687a8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8036849c` | `TM_AuxLED_OKSignal` | 8 | Breve; unica chiamata a `TM_AUX_ONOFF` | `TM_AUX_ONOFF` | `PM_OneCard_Save_BackUpStep` |
| `803684a4` | `TM_AdjProcMarkError` | 60 | Testi: `PROCESS ERROR %d` | `sprintf`, `TM_DrawMessagePos` | `PM_ControlInspectionMark` |
| `803684e0` | `TM_Optional_PowerOFF` | 132 | Testi: `END COMMAND ERROR` | `TM_DrawMessage`, `FuncAf_Drv_MoveZoomStep`, `PowerOffCoach`, `HCE_PowerOff` | `Cmd_Upgrade_FirmWare`, `PM_PowerOff` |
| `80368564` | `TM_UserDelay` | 20 | Breve; unica chiamata a `WaitMsgDelay` | `WaitMsgDelay` | `Adj_IRCheck_Capture`, `Adj_VertLineDetectCapture`, `Cmd_Delay_4_UserOSDCheck`, `Cmd_Capture`, `Cmd_Upgrade_FirmWare` +9 |
| `80368578` | `TM_DisplayAE_LV` | 308 | Testi: `LV: %d`, `LV: %d OK`, `LV: %d NG` +1. Dati: `gEvAFStep` | `memset`, `PM_AESH1LV`, `sprintf`, `TM_DrawMessagePos`, `TM_AdjFailure` +6 | `Sh1Press_OSD_Handling` |
| `803686ac` | `FWUpProgressBarHandler` | 76 | Dati: `progress_count.2` | `ui_osd_ani_resource_up_progress_bar` | via puntatore: `fwup_show_diaglogue`, `FirmwareUpgrade`, `FpgaBmpWrite` |
| `803686f8` | `FwUp_SetFwType` | 12 | Imposta `sFwUp+0x4` | — | `FirmwareUpgradeStandard` |
| `80368704` | `FwUp_GetFwType` | 12 | Restituisce `sFwUp+0x4` | — | `FirmwareUpgradeStandard` |
| `80368710` | `SetFwUpInfo` | 44 | Dati: `sFwUp` | — | `MountMedia` |
| `8036873c` | `GetFwUpInfo` | 56 | Dati: `sFwUp` | — | `FirmwareUpgradeStandard` |
| `80368774` | `GetElfParsedName` | 24 | Dati: `gElfFileName` | — | `fwup_show_diaglogue`, `FirmwareUpgradeStandard` |
| `8036878c` | `SetElfParsedName` | 28 | Breve; unica chiamata a `StringConvert`. Dati: `gElfFileName` | `StringConvert` | `FirmwareUpgradeStandard` |
| `803687a8` | `fwup_wait_pwr_key` | 48 |  | `OsThreadSleepMS`, `IsPowerButtonPressed`, `HCE_PowerOff` | `FirmwareUpgradeStandard` |

## Test automatici (TestForte, Tautology)

24 funzioni, da `8071f450` a `8072118c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8071f450` | `SetIMG_ToUSP` | 204 | Dati: `bSetUSP_ThreadGoing`, `_img_info`, `KeyMsg` +2 | `I43_GetDramImgParams` | via puntatore: `TestForte_UpdateUSP` |
| `8071f51c` | `IsTestForteEnable` | 12 | Restituisce `TestForte_Flag` | — | `TestForte_Btn_Handle`, `TestForte_SetKeyMsg`, `TestForte_UpdateUSP` |
| `8071f528` | `TestForte_Btn_Handle` | 356 | Dati: `gModeStatus`, `sKeyBuff` | `ConfigGet`, `IsTestForteEnable`, `Delete_AllImage`, `SetResetAll`, `M_DrawErrorMsg` +2 | — |
| `8071f68c` | `TestForte_SetKeyMsg` | 536 | Dati: `bMsgFromApp`, `KeyMsg`, `_img_info` | `IsTestForteEnable` | — |
| `8071f8a4` | `TestForte_Init` | 116 | Dati: `_img_info`, `TestForte_Flag` | `I43_RestoreUSP`, `I43_SetMemLocationPtr`, `I43_SetFreeParams` | — |
| `8071f918` | `TestForte_UpdateUSP` | 184 | Testi: `SetIMG_ToUSP`, `d requested_bytes:%d`. Dati: `bMsgFromApp`, `bSetUSP_ThreadGoing`, `bChangedFor4ByteProcess` +2 | `IsTestForteEnable`, `OsThreadCreateEx` | — |
| `8071f9d0` | `TestForte_ChangeTo4ByteMsg` | 100 | Dati: `bChangedFor4ByteProcess` | — | — |
| `8071fa34` | `Tautology_UART_SendData` | 40 | Breve; unica chiamata a `fputs`. Dati: `_libc_data` | `fputs` | `Tautology_Sendstring_forADC3_ADC5`, `Tautology_ReceiveMsg_ForRecording`, `TautologyThread`, `Tautology_UART_Ack` |
| `8071fa5c` | `IsTautology_UartCheck` | 8 |  | — | `TautologyThread` |
| `8071fa64` | `Tautology_JudgeShutterBtn_Msgparam` | 60 | Dati: `tv_compare.1`, `sShutter_Tautology` | — | `Tautology_ReceiveMsg_ForRecording`, `TautologyThread` |
| `8071faa0` | `Tautology_Sendstring_forADC3_ADC5` | 372 | Testi: `REC:`, `<command>%s %s %d %d %d</command>`. Dati: `sShutter_Tautology`, `command_name` | `memset`, `strcpy`, `sprintf`, `strlen`, `Tautology_UART_SendData` | `Tautology_ReceiveMsg_ForRecording` |
| `8071fc14` | `Tautology_ReceiveMsg_ForRecording` | 1720 | Testi: `REC:`, `<command>%s %s %d %d %d</command>`, `_vk_touch_cmd_` +3. Dati: `sShutter_Tautology`, `command_name`, `uprev_msg.4` +8 | `Tautology_JudgeShutterBtn_Msgparam`, `memset`, `strcpy`, `sprintf`, `strlen` +3 | `DequeueingHMQ`, `HCE_WaitForMsg` |
| `807202cc` | `TautologyThread` | 2652 | Dati: `is_first_call.0`, `_libc_data`, `bRec_Flag` +4 | `memset`, `Tautology_JudgeShutterBtn_Msgparam`, `fgets`, `sscanf`, `strcmp` +10 | via puntatore: `Tautology_StartThread` |
| `80720d28` | `Tautology_StartThread` | 192 | Testi: `i:\Tautology.txt`, `TautologyThread`. Dati: `sSMediaStatus`, `monitor_thread_ptr_exit`, `bAutoTest` | `DirectFsFileOpen`, `S_SetBootEvent`, `I43_SetParam`, `OsThreadCreateEx`, `DirectFsFileClose` | `HCE_ChangeHCEMode4Bootup` |
| `80720de8` | `Is_Tautology_Rec_Enable` | 12 | Restituisce `bRec_Flag` | — | `DequeueingHMQ`, `HCE_WaitForMsg` |
| `80720df4` | `IsTautology_Enable` | 12 | Restituisce `bAutoTest` | — | `HceMain`, `Prepare_Mode_Change`, `DequeueingHMQ`, `SetResetAll`, `HCE_WaitForMsg` +2 |
| `80720e00` | `Tautology_UART_Ack` | 200 | Testi: `Good_Job!`, `_Job!`, `<command>%s</command>`. Dati: `Uart_Status`, `TT_Ack_Count` | `sprintf`, `strlen`, `Tautology_UART_SendData` | `HceMain`, `UI_Input_TouchScreen` |
| `80720ec8` | `Tautology_MsgHandle` | 40 |  | `SetResetAll`, `SetFormat` | `HceMain`, `HCE_WaitForMsg` |
| `80720ef0` | `Set_TestProc_Capture_Enable` | 12 | Imposta `gCapture_Enable` | — | `HCE_ChangeHCEMode4Bootup` |
| `80720efc` | `Get_TestProc_Capture_Enable` | 12 | Restituisce `gCapture_Enable` | — | `IsTeleButtonPressed`, `IsWideButtonPressed`, `CaptureVideoClip`, `Hce_OnMotionCapJpegQueued`, `SystemTimer` |
| `80720f08` | `SendTSPMsg` | 252 |  | `TSP_PostMessage` | `SendButtonMsg`, `TestProc` |
| `80721004` | `SendButtonMsg` | 288 | Testi: `LGPIO btn error`. Dati: `_libc_data` | `I43_SendHCEMessage`, `fwrite`, `SendTSPMsg` | `TestProcCaptureImage`, `TestProc` |
| `80721124` | `TestProcCaptureImage` | 104 | Dati: `gModeStatus` | `SendButtonMsg`, `OsThreadSleepMS` | `TestProc` |
| `8072118c` | `TestProc` | 1460 |  | `OsThreadSleepMS`, `IsPlayButtonPressed`, `SendButtonMsg`, `GetTotalPicNum`, `SendTSPMsg` +4 | via puntatore: `HCE_ChangeHCEMode4Bootup` |
