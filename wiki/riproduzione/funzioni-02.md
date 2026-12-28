# Riproduzione e modifica foto: funzioni, parte 2 di 3

[Inizio](../README.md) · [Riproduzione e modifica foto](README.md) · [precedente](funzioni-01.md) · [successiva](funzioni-03.md)

## Tra Hce/Playback/Touch/Menu/Recycle.c e Hce/Playback/Touch/Mode/ImageDZoom.c

30 funzioni, da `8033d450` a `8033e484`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8033d450` | `FAVORITE_ReadExifInfo` | 240 | Dati: `gMakerNoteEntry` | `I43_SetMemLocationPtr`, `I43_GetImageEXIF`, `MakerNote_Read` | `MakerNote_Get_EXIF` |
| `8033d540` | `FAVORITE_UpdateExifInfo` | 424 | Dati: `gDCM` | `I43_SetMemLocationPtr`, `I43_GetImageEXIF`, `MakerNote_Update`, `I43_UpdateImageEXIF`, `Set_Favorite_Value` +7 | `Favorite_Register` |
| `8033d6e8` | `ImageDZoom_Get_State` | 12 | Restituisce `gZoomState` | — | `calculate_zoom`, `ImageDZoom__OnProcessKeys`, `HCE_PZoomConstructor` |
| `8033d6f4` | `ImageDZoom_Set_State` | 12 | Imposta `gZoomState` | — | `HCE_PZoomDestructor`, `ImageDZoom__OnProcessKeys`, `HCE_OnPlaybackProcessKeys`, `Menu_ImageDZoom` |
| `8033d700` | `ImageDZoom__OnSecondaryKeys` | 8 | Vuota: non fa nulla | — | in tabella: `psPZoomSecLoop` |
| `8033d708` | `ImageDZoom_CheckMin` | 72 | Dati: `gFileInfo`, `zoom_size_y` | — | `HCE_OnPlaybackProcessKeys` |
| `8033d750` | `ImageDzoom_GetOSDStatus` | 12 | Restituisce `show_d_zoom_osd` | — | — |
| `8033d75c` | `ImageDZoom_Get_OutRect` | 12 | Dati: `out_rect` | — | `Get_Zoom_Rect_Value` |
| `8033d768` | `ImageDZoom_Get_InRect` | 12 | Dati: `in_rect` | — | `Get_Zoom_Rect_Value` |
| `8033d774` | `ImageDzoom_GetRatio` | 12 | Dati: `zoom_ratio` | — | `Get_Zoom_Ratio` |
| `8033d780` | `ImageDZoom_Out` | 148 | Dati: `zoom_state`, `uwFromWhereToPB`, `gPBMenuStatus` | `Image_Vertical_Display`, `I43_PlaybackZoom`, `HCE_WaitForMsg`, `PB_SetDisplayMode`, `SetIsGoThroughIdle` +1 | in tabella: `PBProcessHandlerFunction` |
| `8033d814` | `ImageDzoom_Next_Image` | 176 | Dati: `gCurrentImage`, `uwFromWhereToPB` | `GetTotalPicNum`, `SetIsGoThroughIdle`, `HCE_SetVirtualHCEMode` | in tabella: `PBProcessHandlerFunction` |
| `8033d8c4` | `ImageDzoom_Prev_Image` | 176 | Dati: `gCurrentImage`, `uwFromWhereToPB` | `GetTotalPicNum`, `SetIsGoThroughIdle`, `HCE_SetVirtualHCEMode` | in tabella: `PBProcessHandlerFunction` |
| `8033d974` | `DZoom_SetOSDTimer` | 140 | Dati: `show_d_zoom_osd`, `d_zoom_osd_time_sec` | `I43_SetTimer` | `HCE_PZoomDestructor`, `draw_osd_zoomscreen`, `ImageDzoom_CheckUI`, `erase_osd_zoomscreen`, `ImageDZoom__OnProcessKeys` +3 |
| `8033da00` | `HCE_PZoomDestructor` | 132 | Dati: `prev_ratiio`, `bZoomMax`, `gZoomMaxXSize` +4 | `ImageDZoom_Set_State`, `DZoom_SetOSDTimer`, `Prepare_Mode_Change`, `PB_SetDisplayMode` | in tabella: `asHCEModes` |
| `8033da84` | `calculate_zoom` | 1224 | Testi: `%02.1f`, `X %.1f`. Dati: `zoom_state`, `cur_ratio`, `bIsLongWidth` +7 | `__floatsisf`, `__divsf3`, `__extendsfdf2`, `sprintf`, `strtod` +3 | `ImageDZoom__OnProcessKeys`, `HCE_PZoomConstructor`, `ImageDZoom_In` |
| `8033df4c` | `draw_osd_zoomscreen` | 372 | Dati: `out_rect`, `zoom_state`, `in_rect` +1 | `Image_Vertical_Display`, `UI_PB_Push_Handler`, `DZoom_SetOSDTimer` | `ImageDzoom_CheckUI`, `refresh_zoom`, `ImageDZoom__OnProcessKeys` |
| `8033e0c0` | `ImageDzoom_CheckUI` | 48 | Dati: `show_d_zoom_osd` | `DZoom_SetOSDTimer`, `draw_osd_zoomscreen` | `UI_PB_Zoom_Push_Handler`, `UI_PB_Zoom_Main_Handler` |
| `8033e0f0` | `erase_osd_zoomscreen` | 44 | Dati: `show_d_zoom_osd` | `UI_Draw_PB_Zoom_Info`, `DZoom_SetOSDTimer` | `DZoom_OSDTimer`, `refresh_zoom`, `ImageDzoom_Delete`, `ImageDzoom_Trimming` |
| `8033e11c` | `DZoom_OSDTimer` | 44 | Dati: `d_zoom_osd_time_sec` | `erase_osd_zoomscreen` | `TimerHandler` |
| `8033e148` | `refresh_zoom` | 392 | Dati: `zoom_state` | `Image_Vertical_Display`, `I43_PlaybackZoom`, `HCE_WaitForMsg`, `draw_osd_zoomscreen`, `erase_osd_zoomscreen` | `control_speedzoom`, `ImageDZoom__OnProcessKeys`, `HCE_PZoomConstructor`, `ImageDZoom_In` |
| `8033e2d0` | `control_speedzoom` | 324 | Dati: `zoom_state` | `Image_Vertical_Display`, `refresh_zoom` | `ImageDzoom_Right_Up`, `ImageDzoom_Left_Up`, `ImageDzoom_Left_Down`, `ImageDzoom_Right_Down`, `ImageDzoom_Down` +3 |
| `8033e414` | `ImageDzoom_Right_Up` | 16 | Breve; unica chiamata a `control_speedzoom` | `control_speedzoom` | in tabella: `PBProcessHandlerFunction` |
| `8033e424` | `ImageDzoom_Left_Up` | 16 | Breve; unica chiamata a `control_speedzoom` | `control_speedzoom` | in tabella: `PBProcessHandlerFunction` |
| `8033e434` | `ImageDzoom_Left_Down` | 16 | Breve; unica chiamata a `control_speedzoom` | `control_speedzoom` | in tabella: `PBProcessHandlerFunction` |
| `8033e444` | `ImageDzoom_Right_Down` | 16 | Breve; unica chiamata a `control_speedzoom` | `control_speedzoom` | in tabella: `PBProcessHandlerFunction` |
| `8033e454` | `ImageDzoom_Down` | 16 | Breve; unica chiamata a `control_speedzoom` | `control_speedzoom` | in tabella: `PBProcessHandlerFunction` |
| `8033e464` | `ImageDzoom_Up` | 16 | Breve; unica chiamata a `control_speedzoom` | `control_speedzoom` | in tabella: `PBProcessHandlerFunction` |
| `8033e474` | `ImageDzoom_Right` | 16 | Breve; unica chiamata a `control_speedzoom` | `control_speedzoom` | in tabella: `PBProcessHandlerFunction` |
| `8033e484` | `ImageDzoom_Left` | 16 | Breve; unica chiamata a `control_speedzoom` | `control_speedzoom` | in tabella: `PBProcessHandlerFunction` |

## Hce/Playback/Touch/Mode/ImageDZoom.c

1 funzioni, da `8033e494` a `8033e494`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8033e494` | `ImageDZoom__OnProcessKeys` | 808 | Testi: `press_zoom_button_wide`, `%x %x %x`, `press_zoom_button_tele` +1. Dati: `gModeStatus`, `bZoomMax`, `sCurrButtons` +5 | `DZoom_SetOSDTimer`, `UI_Get_Zoom_State`, `ImageDZoom_Get_State`, `GetSysHDMIOutStatus`, `draw_osd_zoomscreen` +9 | in tabella: `psPZoomPrimLoop` |

## Tra Hce/Playback/Touch/Mode/ImageDZoom.c e Hce/Playback/Touch/Mode/PB\_Avi.c

67 funzioni, da `8033e7bc` a `80341804`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8033e7bc` | `HCE_PZoomConstructor` | 1436 | Dati: `gFileInfo`, `gSelectPopUp`, `gPb_state` +15 | `ConfigButtonRepeatDelay`, `Image_Vertical_Display`, `I43_SetParam`, `ImageDZoom_Get_State`, `calculate_zoom` +5 | in tabella: `asHCEModes` |
| `8033ed58` | `ImageDzoom_Delete` | 40 |  | `erase_osd_zoomscreen`, `ImageDelete_Single` | in tabella: `PBProcessHandlerFunction` |
| `8033ed80` | `ImageDzoom_Trimming` | 680 | Dati: `gPb_state`, `uwFromWhereToPB`, `gSYSTEM` +3 | `GetIsChangeMode`, `IsTVConnected`, `SetIsGoThroughIdle`, `HCE_SetVirtualHCEMode`, `GetTotalPicNum` +17 | in tabella: `PBProcessHandlerFunction` |
| `8033f028` | `HCE_OnPictBridgeProcessKeys` | 8 | Vuota: non fa nulla | — | in tabella: `psPictBridgePrimLoop` |
| `8033f030` | `HCE_OnPictBridgeSecondaryKeys` | 8 | Vuota: non fa nulla | — | in tabella: `psPictBridgeSecLoop` |
| `8033f038` | `print_status` | 8 | Vuota: non fa nulla | — | — |
| `8033f040` | `FindPrintImage` | 148 | Dati: `nSelectNum`, `wPrintImage`, `sSelectImage` | — | `RestorePictbridgeImage`, `save_image_info`, `out_of_number`, `MenuPict_Images` |
| `8033f0d4` | `FindValidImage` | 420 | Dati: `gCurrentImage`, `gCurrDCFInfo`, `wPictbridgeStatus` | `I43_SetCurrentImage`, `I43_GetDCFInfo`, `Change_DCFType`, `FilterImage`, `GetTotalPicNum` | `PictCardCheck`, `RestorePictbridgeImage`, `Menu_DPOF` |
| `8033f278` | `RestorePictbridgeImage` | 196 | Dati: `wPictbridgeMenuStatus`, `wPictbridgeStatus`, `bFirstEnterPic` +2 | `FindValidImage`, `PwmTimerLedEnable`, `HCE_RestoreCurrentImage`, `PwmTimerLedDisable`, `UI_Pictbridge_Push_Handler` +4 | `pict_shift_image` |
| `8033f33c` | `init_selectimage` | 256 | Dati: `sSelectImage`, `nSelectNum`, `nPrev_SelectNum` +3 | — | `InitDPSVariable`, `Pict_SetImg_Back`, `out_of_number` |
| `8033f43c` | `InitDPSVariable` | 92 | Dati: `bNewJobOK`, `errorFatal`, `errorRecoverable` +7 | `init_selectimage` | `PictCardCheck`, `ConnectPrinter`, `DeviceStatus`, `Pict_StartPrint`, `HCE_MsgBridge` +1 |
| `8033f498` | `ReverseInitDPSVariable` | 60 | Dati: `bNewJobOK`, `errorFatal`, `errorRecoverable` +4 | — | `HCE_PCDestructor`, `ConnectPrinter`, `HCE_PCConstructor` |
| `8033f4d4` | `pict_shift_image` | 164 | Dati: `gCurrentImage` | `GetTotalPicNum`, `RestorePictbridgeImage` | `JumpFileError`, `Pict_Shift_Select_Image` |
| `8033f578` | `DeviceStatus` | 412 | Dati: `uiNoErrormsgStatus`, `Service_Status`, `Error_Status` +8 | `GetTotalPicNum`, `InitDPSVariable`, `M_DrawErrorMsg`, `PwmTimerLedDisable`, `OSDClearConfirmBox` +3 | `PictCardCheck`, `HCE_MsgBridge`, `SetJobEndReason` |
| `8033f714` | `DrawNoImageDisplay` | 76 | Dati: `wPictbridgeStatus` | `I43_SetMode`, `HCE_WaitForCoachMode`, `M_DrawErrorMsg`, `HCE_SetDisplayMode`, `PwmTimerLedDisable` | `PictCardCheck`, `JumpFileError` |
| `8033f760` | `JumpFileError` | 284 | Dati: `bFirstEnterPic`, `wDirection`, `nErrorCount` +1 | `OsThreadSleepMS`, `GetTotalPicNum`, `pict_shift_image`, `DrawNoImageDisplay` | `handle_error_file` |
| `8033f87c` | `Print_HotKey` | 8 | Vuota: non fa nulla | — | `Btn_PlayButtonProcessKey` |
| `8033f884` | `Pict_GetPictTemp` | 48 | Dati: `wPict_Temp` | — | `pict_add_reduce_image_value`, `Pict_StartPrint`, `Pict_Get_PrintCount` |
| `8033f8b4` | `Pict_SetPictTemp` | 12 | Imposta `wPict_Temp` | — | `pict_add_reduce_image_value` |
| `8033f8c0` | `Pict_GetImgCopy` | 12 | Restituisce `wImageCopy` | — | — |
| `8033f8cc` | `Pict_SetImgCopy` | 12 | Imposta `wImageCopy` | — | — |
| `8033f8d8` | `pict_add_reduce_image_value` | 120 |  | `Pict_GetPictTemp`, `Pict_SetPictTemp` | `Pict_SetImgCopy_Add_Reduce` |
| `8033f950` | `Pict_SetImgCopy_Add_Reduce` | 72 |  | `UI_Pictbridge_Push_Handler`, `pict_add_reduce_image_value` | in tabella: `PictbridgeProcessHandlerFunction` |
| `8033f998` | `save_image_info` | 316 | Dati: `gCurrentImage`, `sSelectImage`, `wPrintImage` +3 | `FindPrintImage` | `Pict_Shift_Select_Image`, `Pict_ImageOK` |
| `8033fad4` | `Pict_SetImg_Back` | 44 | Breve; unica chiamata a `init_selectimage`. Dati: `wPict_Temp`, `wPictbridgeMenuStatus` | `init_selectimage` | in tabella: `PictbridgeProcessHandlerFunction` |
| `8033fb00` | `check_imprint` | 64 | Dati: `sSysSet` | — | `Pict_StartPrint` |
| `8033fb40` | `change_printstatus` | 48 | Dati: `bNewJobOK`, `uiPrinter_Status`, `bPrev_NewJobOK` +1 | — | `Pict_StartPrint`, `continue_print` |
| `8033fb70` | `HandleError` | 228 | Dati: `uiPrinter_Status`, `uiPrev_Printer_Status`, `errorRecoverable` +5 | `OSDClearConfirmBox`, `Pictbridge_GetDeviceStatus`, `PwmTimerLedDisable`, `OSDDrawPictbridgeConfirmBox`, `M_DrawErrorMsg` | `HandlePausedPrinter`, `HCE_MsgBridge` |
| `8033fc54` | `HandlePausedPrinter` | 104 | Dati: `Error_Status`, `Error_Reason`, `Service_Status` | `Pictbridge_GetDeviceStatus`, `HandleError` | `Pict_CancelPrint`, `continue_print` |
| `8033fcbc` | `Pict_CancelPrint` | 96 | Dati: `wPictbridgeMenuStatus`, `uiPrinter_Status`, `uiPrev_Printer_Status` | `OSDClearConfirmBox`, `M_DrawErrorMsg`, `PwmTimerLedEnable`, `I43_DpsAction`, `HandlePausedPrinter` | in tabella: `PictbridgeProcessHandlerFunction` |
| `8033fd1c` | `out_of_number` | 256 | Dati: `gCurrentImage`, `nPict_Total`, `wPict_Temp` +1 | `FindPrintImage`, `UI_FadeErrorMsg`, `init_selectimage`, `CountImage`, `OsThreadSleepMS` | `Pict_Shift_Select_Image`, `Pict_Valid_ImageNum`, `Pict_ImageOK` |
| `8033fe1c` | `Pict_Shift_Select_Image` | 120 | Dati: `wPictbridgeMenuStatus`, `wDirection`, `bMoveDirection` | `pict_shift_image`, `out_of_number`, `save_image_info` | in tabella: `PictbridgeProcessHandlerFunction` |
| `8033fe94` | `Pict_Valid_ImageNum` | 36 | Breve; unica chiamata a `out_of_number`. Dati: `wPictbridgeMenuStatus` | `out_of_number` | `UI_Pictbridge_Print_Main_Handler` |
| `8033feb8` | `Pict_StartPrint` | 804 | Dati: `wPictbridgeMenuStatus`, `nPict_Total`, `nSelectNum` +5 | `Pict_GetPictTemp`, `M_DrawErrorMsg`, `OsThreadSleepMS`, `UI_Set_Pictbridge_State`, `UI_Get_Pictbridge_State` +14 | in tabella: `PictbridgeProcessHandlerFunction` |
| `803401dc` | `draw_print_number` | 24 | Breve; unica chiamata a `OSDDrawCountConfirmBox`. Dati: `nPrintingNum`, `nPict_Total` | `OSDDrawCountConfirmBox` | `continue_print`, `HCE_MsgBridge` |
| `803401f4` | `continue_print` | 124 | Dati: `uiPrinter_Status`, `wPictbridgeMenuStatus`, `errorRecoverable` | `change_printstatus`, `draw_print_number`, `I43_DpsAction`, `HandlePausedPrinter`, `PwmTimerLedEnable` | `Pict_ImageOK`, `Pict_ContinuePrint` |
| `80340270` | `Pict_ImageOK` | 452 | Dati: `bNewJobOK`, `errorRecoverable`, `wPictbridgeMenuStatus` +6 | `out_of_number`, `save_image_info`, `continue_print` | in tabella: `PictbridgeProcessHandlerFunction` |
| `80340434` | `Pict_ContinuePrint` | 8 | Breve; unica chiamata a `continue_print` | `continue_print` | in tabella: `PictbridgeProcessHandlerFunction` |
| `8034043c` | `HCE_MsgBridge` | 608 | Dati: `bConnetAutoToMenu`, `uiNoErrormsgStatus`, `bDpsMsg` +9 | `GetIsPowerOff`, `M_DrawErrorMsg`, `Pictbridge_InitAllBuffer`, `Pictbridge_InitCapacity`, `Pictbridge_GetCapability` +7 | `HceMain`, `USBCommunication_PRINTER`, `HCE_WaitForMsg` |
| `8034069c` | `Avi_InitState` | 132 | Dati: `movie_info`, `movie_edit`, `gSelectPopUp` +3 | `SetHceStatus` | `reload_avi`, `Avi_CurrentChunk`, `HCE_PAviConstructor`, `HCE_RestoreCurrentImage` |
| `80340720` | `HCE_OnPAviSecondaryKeys` | 8 | Vuota: non fa nulla | — | in tabella: `psPAviSecLoop` |
| `80340728` | `Avi_CheckStatus` | 152 | Dati: `gModeStatus`, `movie_info` | `GetHceStatus` | `Btn_PlayButtonProcessKey`, `Btn_Sh1OnPlaybackMode` |
| `803407c0` | `Avi_CancelEditMovie` | 76 | Dati: `movie_edit` | `I43_EditMovie`, `GetMediaStatus`, `DCF_SetDCFKeyToSys` | `HCE_PowerOff`, `TimerHandler` |
| `8034080c` | `Avi_SetEditMovie` | 12 | Imposta `movie_edit+0x12` | — | `HceMain`, `AVI_Trimming`, `HCE_WaitForMsg` |
| `80340818` | `Avi_Get_TotalTime` | 12 | Restituisce `movie_info+0xc` | — | `Get_Media_TotalTime`, `Get_Avi_TotalTime` |
| `80340824` | `Avi_Get_NowTime` | 12 | Restituisce `movie_info+0x10` | — | `Get_Media_NowTime`, `Get_Avi_NowTime` |
| `80340830` | `Avi_Get_Edit_StartFrame` | 12 | Restituisce `movie_edit` | — | `Get_Avi_Edit_StartFrame` |
| `8034083c` | `Avi_Get_NowFrame` | 12 | Restituisce `movie_info+0x1c` | — | `Get_Avi_Now_Frame` |
| `80340848` | `Avi_Get_Edit_EndFrame` | 12 | Restituisce `movie_edit+0x4` | — | `Get_Avi_Edit_EndFrame` |
| `80340854` | `Avi_Get_Status` | 92 | Dati: `movie_info` | — | `Get_Media_Status`, `Get_Avi_Status` |
| `803408b0` | `Change_Display_Window` | 8 | Vuota: non fa nulla | — | — |
| `803408b8` | `AVI_Delete_SingleOn` | 152 | Dati: `gSelectPopUp`, `gPb_state`, `uwFromWhereToPB` | `SetIsGoThroughIdle`, `HCE_SetVirtualHCEMode`, `Delete_OneImage`, `Delete_SelectImage` | — |
| `80340950` | `AVI_GetTrimStatus` | 12 | Restituisce `movie_edit+0x10` | — | `Get_Avi_Trim_Status` |
| `8034095c` | `AVI_ValidTime` | 44 | Dati: `movie_info` | — | `Get_ValidTime` |
| `80340988` | `capture_frame` | 252 | Dati: `movie_info`, `bProcessingComplete`, `gFileInfo` +1 | `IsCardCheckStatus`, `UI_Set_PB_State`, `PB_LED_ON`, `I43_SendHCEMessage`, `OsThreadSleepMS` +5 | `AVI_Frame_Capture` |
| `80340a84` | `avi_pause` | 372 | Dati: `movie_info`, `gFileDef`, `movie_edit` +1 | `AudioComm_SoundOff`, `I43_PlaybackClipCmd`, `HCE_WaitForMsg`, `SetSystemTimer`, `SetHceStatus` +1 | `Avi_CurrentChunk`, `control_avi`, `AVI_Stop` |
| `80340bf8` | `avi_ffrew` | 448 | Dati: `movie_info`, `gFileDef`, `processing_avi_cmd` +1 | `I43_PlaybackClipCmd`, `HCE_WaitForMsg`, `I43_SendHCEMessage`, `OsThreadSleepMS` | `AVI_Control_LR`, `AVI_FastForward`, `AVI_Rewind` |
| `80340db8` | `editmovie_status` | 336 | Dati: `gFileDef`, `movie_edit`, `movie_info` +3 | `GetIsMounted`, `BatteryCheck_PB`, `UI_DrawConfirmBox`, `I43_GetImageAttributes` | `AVI_TrimmingSet`, `HCE_OnPAviProcessKeys`, `Avi_Complete` |
| `80340f08` | `AVI_TrimmingSet` | 8 | Breve; unica chiamata a `editmovie_status` | `editmovie_status` | in tabella: `PBProcessHandlerFunction` |
| `80340f10` | `HCE_OnPAviProcessKeys` | 852 | Dati: `processing_avi_cmd`, `movie_edit`, `sPBFlag` +7 | `GetIsModeChangeDone`, `editmovie_status`, `Card_Full_Lock_Check`, `GetIsMounted`, `GetTotalPicNum` +4 | in tabella: `psPAviPrimLoop` |
| `80341264` | `load_avi` | 108 | Dati: `uwFromWhereToPB`, `gPb_state` | `ImageDisplay_Show`, `ImageDisplay_GetType`, `CaseOfErrorFile` | `reload_avi`, `AVI_Trimming`, `HCE_PAviDestructor` |
| `803412d0` | `reload_avi` | 116 | Dati: `uwFromWhereToPB` | `I43_SetMode`, `HCE_WaitForCoachMode`, `I43_ConfigMovie`, `PB_SetDisplayMode`, `load_avi` +4 | `Avi_CurrentChunk`, `AVI_Trimming`, `AVI_Control_LR`, `Avi_Complete`, `AVI_Stop` |
| `80341344` | `Avi_CurrentChunk` | 388 | Dati: `image_loading`, `movie_info`, `movie_edit` +1 | `GetHceStatus`, `HCE_WaitForMsg`, `UI_FadeErrorMsg`, `Avi_InitState`, `reload_avi` +4 | `HceMain`, `HCE_WaitForMsg` |
| `803414c8` | `AVI_Trimming` | 532 | Dati: `gPb_state`, `sSysSet`, `movie_edit` +4 | `UI_PB_Msg_Handler`, `UI_Set_PB_State`, `SetSystemTimer`, `BatteryCheck_PB`, `IsCardCheckStatus` +19 | in tabella: `PBProcessHandlerFunction` |
| `803416dc` | `AVI_Control_LR` | 288 | Dati: `movie_info`, `uwFromWhereToPB`, `bImageDirection` +1 | `GetTotalPicNum`, `Get_DCMImage`, `SetIsGoThroughIdle`, `HCE_SetVirtualHCEMode`, `avi_ffrew` +1 | — |
| `803417fc` | `audio_ctrlpower` | 8 | Breve; unica chiamata a `AudioComm_OnOffCtrl` | `AudioComm_OnOffCtrl` | `avi_play`, `Avi_Complete` |
| `80341804` | `avi_play` | 328 | Dati: `bProcessingComplete`, `processing_avi_cmd`, `bPrevNormalSpeedAVI` +2 | `ZoomClose`, `OsThreadSleepMS`, `SetHceStatus`, `SetSystemTimer`, `AudioComm_SoundOff` +6 | `control_avi` |

## Hce/Playback/Touch/Mode/PB\_Avi.c

1 funzioni, da `8034194c` a `8034194c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8034194c` | `control_avi` | 600 | Testi: `af_lens`. Dati: `movie_info`, `gFileDef`, `image_loading` +1 | `GetIsSoundFinished`, `PB_LED_ON`, `I43_SetFileType`, `PB_SetDisplayMode`, `SetIDLEMode` +11 | `HCE_PAviConstructor`, `AVI_Play_Pause` |

## Tra Hce/Playback/Touch/Mode/PB\_Avi.c e Hce/Playback/Touch/Mode/PB\_Image.c

25 funzioni, da `80341ba4` a `80342ef0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80341ba4` | `HCE_PAviConstructor` | 96 | Dati: `gPb_state`, `processing_avi_cmd`, `movie_edit` +1 | `ConfigButtonRepeatDelay`, `Avi_InitState`, `PwmTimerLedDisable`, `SetHceStatus`, `UI_Movie_Osd_Control` +2 | in tabella: `asHCEModes` |
| `80341c04` | `Avi_Complete` | 420 | Dati: `movie_info`, `movie_edit`, `bProcessingComplete` +2 | `Volume_SetTimer`, `SetIsSoundFinished`, `audio_ctrlpower`, `reload_avi`, `UI_DrawProgressBar` +5 | `HceMain`, `HCE_WaitForMsg` |
| `80341da8` | `HCE_PAviDestructor` | 984 | Dati: `movie_info`, `gModeStatus`, `movie_edit` +5 | `Movie_SetOSDTimer`, `SetHceStatus`, `SetIsSoundFinished`, `PwmTimerLedDisable`, `Prepare_Mode_Change` +8 | in tabella: `asHCEModes` |
| `80342180` | `InitFileInfo` | 56 | Dati: `gFileInfo` | — | `HCE_PlaybackInit`, `PB_SetFileAttr`, `Thumb_ExtractImageInfo` |
| `803421b8` | `init_pbflag` | 48 | Dati: `gPb_state`, `gSlideShow`, `sPBFlag` | — | `HCE_PlaybackInit`, `HCE_PlaybackConstructor` |
| `803421e8` | `check_menustatus` | 68 | Dati: `gPBMenuStatus`, `uwFromWhereToPB` | — | `HCE_PlaybackConstructor` |
| `8034222c` | `HCE_OnPlaybackSecondaryKeys` | 104 | Dati: `sPBFlag`, `gSlideShow` | `Slideshow_SetOSDTimer` | in tabella: `psPlaySecLoop` |
| `80342294` | `CaseOfErrorFile` | 296 | Testi: `B:\JPEG\BLACK.JPG`, `B:\Jpeg\ERROR.JPG`, `B:\Jpeg\VRECTHUM.JPG`. Dati: `gFileDef`, `invalid_avi`, `gFileInfo` +1 | `I43_SetParam`, `ImageDisplay_ByName`, `HCE_SetDisplayMode`, `I43_DrawFile`, `ImageEdit_Show` +1 | `load_avi`, `control_avi`, `handle_error_file` |
| `803423bc` | `Select_PopUp` | 148 | Dati: `gPBMenuStatus`, `gPb_state`, `gSelectPopUp` | `OSDDrawConfirmYesNoBox` | `HCE_OnPCProcessKeys`, `HCE_OnViewImageProcessKeys`, `HCE_OnThumbnailsProcessKeys` |
| `80342450` | `InitPBOSDInfo` | 8 | Breve; unica chiamata a `SetOsdState` | `SetOsdState` | `HCE_PlaybackInit`, `SetResetAll` |
| `80342458` | `HCE_PlaybackInit` | 204 | Dati: `pb_voice_state`, `gSelectPopUp`, `bImageDirection` +7 | `DPOF_Init_Var`, `InitPBOSDInfo`, `InitFileInfo`, `WavFile_Init`, `Slideshow_Init` +3 | `S_SetBootEvent`, `Init_HceVariables` |
| `80342524` | `PB_DestroyEdit` | 84 | Dati: `gFe_init` | `FR_FUN_TimerHandler`, `For_UI_FE_init_uninit_Control` | `HCE_PlaybackDestructor`, `HCE_ThumbnailsDestructor` |
| `80342578` | `PB_IsPopUp` | 80 | Dati: `gPb_state`, `gPBMenuStatus`, `gRecycle_Confirm_On` | — | `HCE_OnViewImageProcessKeys` |
| `803425c8` | `Redraw_PlaybackIcon` | 8 | Breve; unica chiamata a `dispatch` | `dispatch` | `FromWhereToPB`, `HCE_PlaybackConstructor`, `restore_thumbnail` |
| `803425d0` | `FR_DBRefreshThread` | 56 | Dati: `IsFRDB_refreshed` | `FR_GetStatus`, `FR_DB_Refresh` | `HCE_RestoreCurrentImage` |
| `80342608` | `Prepare_Mode_Change` | 1064 | Dati: `gModeStatus`, `uwFromWhereToPB`, `gFullMode` +5 | `Rotate_Set_Direction`, `OSDInfo_SetTimer`, `Volume_SetTimer`, `Volume_SaveValue`, `UI_PB_State_Reset` +23 | `HCE_ViewImageDestructor`, `HCE_PZoomDestructor`, `HCE_PAviDestructor`, `HCE_PlaybackDestructor`, `HCE_ThumbnailsDestructor` |
| `80342a30` | `HCE_PlaybackDestructor` | 384 | Dati: `gPBMenuStatus`, `sPBFlag`, `pb_voice_state` +2 | `Slideshow_Terminate`, `WavFile_Close`, `PB_DestroyEdit`, `PwmTimerLedDisable`, `Prepare_Mode_Change` +1 | in tabella: `asHCEModes` |
| `80342bb0` | `CountImage` | 384 | Dati: `gCurrDCFInfo`, `gCurrentImage`, `gFileDef` | `GetTotalPicNum`, `I43_SetCurrentImage`, `I43_GetDCFInfo`, `Change_DCFType` | `out_of_number`, `SlideShow_Prepare` |
| `80342d30` | `CtrlMenuOptionTemp` | 104 | Dati: `gPb_temp` | — | `ViewImage_CtrlDPOFSelect`, `Ctrl_DPOF_Select`, `ctrl_DPOF_select` |
| `80342d98` | `Get_DPOF_Max` | 76 | Dati: `gPBMenuStatus` | — | `ViewImage_CtrlDPOFSelect`, `Ctrl_DPOF_Select`, `ctrl_DPOF_select` |
| `80342de4` | `Ctrl_DPOF_Select` | 100 | Dati: `gPb_temp` | `Get_DPOF_Max`, `CtrlMenuOptionTemp` | — |
| `80342e48` | `check_accel_state` | 48 |  | `UI_Get_Incline_State`, `Accel_GetLongKeyStatus` | `Animation_NextShift_Long`, `Animation_PrevShift_Long` |
| `80342e78` | `FR_IsRegisterButtonEnable` | 100 | Dati: `gFileDef`, `gCurrentImage` | `FR_GetStatus`, `FR_DCM_IsOnTheFR` | `OSD_Get_Data_FR_Enable` |
| `80342edc` | `Set_BackImage` | 20 | Dati: `gCurrentImage`, `back_image` | — | `UI_PB_Draft_Select` |
| `80342ef0` | `check_mpeg_id` | 568 | Dati: `invalid_avi`, `gFileDef`, `gFileInfo` | `DirectFsFileOpen`, `DirectFsFileRead`, `DirectFsFileSeek`, `DirectFsFileClose` | `ViewImage_DrawSingleImage`, `draw_image`, `PB_SetFileAttr` |

## Hce/Playback/Touch/Mode/PB\_Image.c

18 funzioni, da `80343128` a `80345554`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80343128` | `PB_SetFileAttr` | 812 | Dati: `gCurrDCFInfo`, `gCurrentImage`, `gFileDef` +4 | `I43_GetDCFInfo`, `Change_DCFType`, `InitFileInfo`, `Image_FilterFileType`, `I43_SetFileType` +7 | `ViewImage_Getinfo`, `draw_image`, `HCE_OnPlaybackProcessKeys`, `HCE_RestoreCurrentImage` |
| `80343454` | `HCE_OnPlaybackProcessKeys` | 1840 | Dati: `gSlideShow`, `sPBFlag`, `sActionButtons` +9 | `SetIsGoThroughIdle`, `HCE_SetVirtualHCEMode`, `GetHceStatus`, `GetIsModeChangeDone`, `GetTotalPicNum` +20 | in tabella: `psPlayPrimLoop` |
| `80343b84` | `Mount_P2` | 80 |  | `I43_UsbConnect`, `I43_MountStorageMedia`, `I43_SetParam`, `I43_SetUsbMode` | — |
| `80343bd4` | `M_DrawImageInfoOSD` | 628 | Testi: `%ds`, `%d.%d`, `%d/%d`. Dati: `gModeStatus`, `gCurrentImage`, `gCurrDCFInfo` +1 | `GetOsdState`, `GetTotalPicNum`, `I43_SetCurrentImage`, `I43_GetDCFInfo`, `Change_DCFType` +7 | `HCE_RestoreCurrentImage`, `Animation_NextShift_Long`, `Animation_PrevShift_Long`, `Display_Set` |
| `80343e48` | `handle_error_file` | 36 | Dati: `wPictbridge` | `CaseOfErrorFile`, `JumpFileError` | `HCE_RestoreCurrentImage` |
| `80343e6c` | `HCE_RestoreCurrentImage` | 848 | Dati: `invalid_avi`, `invalid_image`, `gCurrentImage` +4 | `SetSystemTimer`, `GetHceStatus`, `SetHceStatus`, `I43_SetCurrentImage`, `PB_SetFileAttr` +18 | `PictCardCheck`, `Animation_Destory_Fast`, `RestorePictbridgeImage`, `control_LR_image`, `FromWhereToPB` +2 |
| `803441bc` | `control_LR_image` | 860 | Dati: `bImageDirection`, `gSlideShow`, `gFileDef` +6 | `GetHceStatus`, `GetTotalPicNum`, `GetIsMounted`, `Slideshow_Timer`, `WavFile_Change_Direction` +13 | `Animation_NextShift`, `Animation_PrevShift`, `Animation_NextShift_Long`, `Animation_PrevShift_Long`, `Image_NextShift` +1 |
| `80344518` | `Animation_NextShift` | 216 | Dati: `movie_info`, `gPBMenuStatus`, `gModeStatus` +1 | `TSP_ThreadPause`, `UI_Set_PB_State`, `UI_Get_PB_State`, `UI_Draw_Playback`, `control_LR_image` +4 | `FromWhereToPB` |
| `803445f0` | `Animation_PrevShift` | 196 | Dati: `movie_info`, `gModeStatus`, `gPBMenuStatus` +1 | `TSP_ThreadPause`, `UI_Set_PB_State`, `UI_Get_PB_State`, `UI_Draw_Playback`, `control_LR_image` +4 | `FromWhereToPB` |
| `803446b4` | `Animation_NextShift_Long` | 484 | Dati: `movie_info`, `gModeStatus`, `uwFromWhereToPB` | `TSP_ThreadPause`, `SetSystemTimer`, `UI_Get_Incline_State`, `ui_osd_touch_push`, `control_LR_image` +10 | `FromWhereToPB` |
| `80344898` | `Animation_PrevShift_Long` | 484 | Dati: `movie_info`, `gModeStatus`, `uwFromWhereToPB` | `TSP_ThreadPause`, `SetSystemTimer`, `UI_Get_Incline_State`, `ui_osd_touch_push`, `control_LR_image` +10 | `FromWhereToPB` |
| `80344a7c` | `Image_NextShift` | 36 |  | `control_LR_image`, `OsThreadSleepMS` | in tabella: `PBProcessHandlerFunction` |
| `80344aa0` | `Image_PrevShift` | 36 |  | `control_LR_image`, `OsThreadSleepMS` | in tabella: `PBProcessHandlerFunction` |
| `80344ac4` | `FromWhereToPB` | 952 | Testi: `B:\JPEG\BLACK.JPG`. Dati: `gCurrentImage`, `uwFromWhereToPB`, `backup_image` +7 | `I43_SetCurrentImage`, `SetIsModeChangeDone`, `SetIsGoThroughIdle`, `HCE_SetVirtualHCEMode`, `ZoomClose` +26 | `ImageDelete_All`, `DPOF_Control`, `Protect_Control`, `HCE_PlaybackConstructor`, `Slideshow_Complete` +2 |
| `80344e7c` | `HCE_PlaybackConstructor` | 1468 | Dati: `gModeStatus`, `gSYSTEM`, `S_info` +13 | `AeIRISWaitOff`, `SetSysVoiceMemo`, `OIS_SetOISStatus`, `ConfigGet`, `GetIsMounted` +32 | in tabella: `asHCEModes` |
| `80345438` | `Change_Image` | 128 |  | `GetTotalPicNum`, `I43_SetCurrentImage`, `I43_SetFileType`, `I43_GetImageAttributes`, `ImageDisplay_Show` +1 | — |
| `803454b8` | `Test_Init` | 156 |  | `I43_PipLayerCreate`, `I43_PipSetAttrib`, `I43_DrawFile`, `I43_PipModeActivate`, `I43_PipLayerShow` | — |
| `80345554` | `PB_set_display_window` | 920 | Dati: `gCoachMode`, `gFileDef`, `gPlayViewchange` | `I43_GetImageAttributes`, `Image_GetRatio`, `Image_CheckRatio`, `GetIsOnTVOut`, `I43_DisplayWindow` +6 | `display_image`, `VoiceMemo` |

## Tra Hce/Playback/Touch/Mode/PB\_Image.c e Hce/Playback/Touch/Slideshow/DateSort.c

69 funzioni, da `803458ec` a `80348a2c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `803458ec` | `init_buffer` | 36 |  | — | `Pictbridge_InitAllBuffer`, `CompareBuffer`, `Pictbirdge_GetLayout`, `Pictbridge_GetType` |
| `80345910` | `Pictbridge_InitAllBuffer` | 144 | Dati: `nStoreSize`, `nStoreLayout`, `nStoreType` +5 | `init_buffer` | `ConnectPrinter`, `HCE_MsgBridge` |
| `803459a0` | `Pictbridge_InitCapacity` | 72 | Dati: `sSysSet`, `sPrinterSet` | — | `ConnectPrinter`, `HCE_MsgBridge`, `MenuPict_Reset` |
| `803459e8` | `get_custom_value` | 12 |  | — | `Pictbirdge_GetLayout`, `Pictbridge_GetType`, `SettingPrinter` |
| `803459f4` | `CompareBuffer` | 144 | Dati: `capa_count` | `init_buffer` | `Pictbirdge_GetLayout`, `Pictbridge_GetType`, `Pictbridge_GetCapability` |
| `80345a84` | `Pictbirdge_GetLayout` | 224 | Dati: `uiPrinter_Status`, `sSysSet`, `uiPrev_Printer_Status` +5 | `get_custom_value`, `init_buffer`, `I43_SetMemLocationPtr`, `I43_DpsGetPrinterCapability`, `CompareBuffer` | `MenuPict_PaperSize`, `MenuPict_Reset` |
| `80345b64` | `Pictbridge_GetType` | 224 | Dati: `uiPrinter_Status`, `sSysSet`, `uiPrev_Printer_Status` +5 | `get_custom_value`, `init_buffer`, `I43_SetMemLocationPtr`, `I43_DpsGetPrinterCapability`, `CompareBuffer` | `MenuPict_PaperSize`, `MenuPict_Reset` |
| `80345c44` | `Pictbridge_GetCapability` | 568 | Testi: `Get_PrinterCapa_Fail`. Dati: `uiPrinter_Status`, `wPictbridgeMenuStatus`, `uiPrev_Printer_Status` +15 | `OsThreadCreateEx`, `I43_SetMemLocationPtr`, `I43_DpsGetPrinterCapability`, `CompareBuffer` | `HCE_MsgBridge` |
| `80345e7c` | `Pictbridge_GetDeviceStatus` | 116 | Dati: `Service_Status`, `Job_End_Reason`, `Error_Status` +1 | `I43_SetMemLocationPtr`, `I43_DpsGetDeviceStatus` | `HandleError`, `HandlePausedPrinter`, `HCE_MsgBridge` |
| `80345ef0` | `SetServiceStatus` | 12 | Imposta `Service_Status` | — | `HceMain`, `HCE_WaitForMsg` |
| `80345efc` | `SetErrorStatus` | 12 | Imposta `Error_Status` | — | `HceMain`, `HCE_WaitForMsg` |
| `80345f08` | `SetJobEndReason` | 12 | Breve; unica chiamata a `DeviceStatus`. Dati: `Job_End_Reason` | `DeviceStatus` | `HceMain`, `HCE_WaitForMsg` |
| `80345f14` | `SetErrorReason` | 12 | Imposta `Error_Reason` | — | `HceMain`, `HCE_WaitForMsg` |
| `80345f20` | `GetJobEndReason` | 12 | Restituisce `Job_End_Reason` | — | — |
| `80345f2c` | `GetErrorReason` | 12 | Restituisce `Error_Reason` | — | — |
| `80345f38` | `SettingPrinter` | 264 | Dati: `sSysSet`, `nSizeBuffer`, `nLayoutBuffer` +5 | `get_custom_value`, `I43_DpsConfig` | `Pict_StartPrint` |
| `80346040` | `get_printercapa_fail` | 104 | Dati: `nCur_PrinterCapa` | `OsThreadSleepMS`, `HCE_SetVirtualHCEMode` | via puntatore: `Pictbridge_GetCapability` |
| `803460a8` | `HCE_ThumbnailsInit` | 8 | Vuota: non fa nulla | — | — |
| `803460b0` | `Thumb_InitDPOF` | 56 | Dati: `gThumbDpof` | — | `HCE_ThumbnailsConstructor` |
| `803460e8` | `draw_scrollbar` | 8 | Vuota: non fa nulla | — | — |
| `803460f0` | `get_curr_page` | 40 | Dati: `gFirstThumbIndex_Page`, `gMaxThumb_Display` | — | `ctrl_speedy_shift`, `HCE_ThumbnailsConstructor` |
| `80346118` | `HCE_ThumbnailsDestructor` | 48 | Dati: `bThumbSpeedySearch`, `press_button` | `PB_DestroyEdit`, `Prepare_Mode_Change` | — |
| `80346148` | `HCE_OnThumbnailsSecondaryKeys` | 8 | Vuota: non fa nulla | — | in tabella: `psThumbSecLoop` |
| `80346150` | `Thumb_ExtractImageInfo` | 220 | Dati: `gCurrDCFInfo`, `gCurrentImage`, `gFileInfo` +2 | `InitFileInfo`, `I43_GetDCFInfo`, `Change_DCFType`, `DPOF_GetFullInfo`, `DPOF_GetInfo` | `ctrl_speedy_shift`, `HCE_ThumbnailsConstructor`, `restore_thumbnail` |
| `8034622c` | `Thumb_QueryArray` | 84 | Dati: `gRecIndex`, `awSelectThumb` | — | `ViewImage_DrawCheckPage`, `HCE_ThumbnailsConstructor`, `SlideSelect_Direct_Check_Set`, `SlideSelect_CheckValidImg` |
| `80346280` | `Thumb_DrawIcon` | 128 | Dati: `gThumb_FileType`, `gMaxThumb_Display` | `I43_SetMemLocationPtr`, `I43_GetParamArray` | `Thumb_Delete_ThumbOn`, `ctrl_speedy_shift`, `restore_thumbnail`, `Thumb_Delete_SingleOn`, `HCE_OnThumbnailsProcessKeys` |
| `80346300` | `Thumb_DrawCheckIcon` | 8 | Vuota: non fa nulla | — | — |
| `80346308` | `query_data` | 136 | Dati: `gThumbDpof` | — | `Thumb_DrawStandSel`, `Thumb_DrawPrintSizeSel`, `modify_dpof` |
| `80346390` | `Thumb_DrawStandSel` | 132 | Dati: `gPBMenuStatus`, `thumb_CurrentImage`, `gThumbDpof` +2 | `OSDUpdate`, `query_data` | `ctrl_speedy_shift`, `HCE_ThumbnailsConstructor` |
| `80346414` | `draw_protect_icon` | 92 | Dati: `gCurrDCFInfo`, `gCurrentImage`, `gPb_temp` | `I43_GetDCFInfo`, `OSDUpdate` | `ctrl_speedy_shift`, `HCE_ThumbnailsConstructor` |
| `80346470` | `Thumb_DrawPrintSizeSel` | 132 | Dati: `gPBMenuStatus`, `thumb_CurrentImage`, `gThumbDpof` +2 | `query_data`, `Set_PrintSizeValue` | `ctrl_speedy_shift`, `HCE_ThumbnailsConstructor` |
| `803464f4` | `modify_dpof` | 372 | Dati: `gFileDef`, `thumb_CurrentImage`, `gPBMenuStatus` +3 | `query_data`, `Set_PrintSizeValue` | `Thumb_DPOF_Standard`, `Thumb_DPOF_Size`, `ctrl_speedy_shift` |
| `80346668` | `Thumb_DPOF_Standard` | 152 | Dati: `press_button`, `uwFromWhereToPB`, `gPBMenuStatus` | `I43_SetMode`, `HCE_WaitForCoachMode`, `HCE_SetVirtualHCEMode`, `PB_LED_OFF`, `PB_LED_ON` +2 | `HCE_OnThumbnailsProcessKeys` |
| `80346700` | `Thumb_DPOF_Size` | 152 | Dati: `press_button`, `uwFromWhereToPB`, `gPBMenuStatus` | `I43_SetMode`, `HCE_WaitForCoachMode`, `HCE_SetVirtualHCEMode`, `PB_LED_OFF`, `PB_LED_ON` +2 | `HCE_OnThumbnailsProcessKeys` |
| `80346798` | `check_DPOF_limit` | 60 | Dati: `gThumbDpof`, `gFileDef` | — | `HCE_OnThumbnailsProcessKeys` |
| `803467d4` | `draw_check` | 8 | Vuota: non fa nulla | — | — |
| `803467dc` | `erase_check_thumb3X3` | 48 | Dati: `gMaxThumb_Display` | — | `Thumb_Delete_ThumbOn`, `ctrl_speedy_shift` |
| `8034680c` | `Thumb_Delete_ThumbOn` | 436 | Dati: `gPb_state`, `gSelectPopUp`, `gRecycle_Confirm_On` +5 | `UI_ClearConfirmBox`, `erase_check_thumb3X3`, `Delete_SelectImage`, `Delete_InitArray`, `Category_GetStatus` +13 | `HCE_OnThumbnailsProcessKeys` |
| `803469c0` | `Thumb_CheckValidImage` | 208 | Dati: `gFileDef`, `gCurrDCFInfo`, `gFileInfo` | `I43_SetFileType`, `I43_GetImageAttributes`, `Image_GetRatio`, `Image_CheckRatio` | — |
| `80346a90` | `calculate_cursor` | 16 |  | — | `get_curr_cursor`, `restore_thumbnail` |
| `80346aa0` | `get_curr_cursor` | 52 | Breve; unica chiamata a `calculate_cursor`. Dati: `gFirstThumbIndex_Page`, `thumb_CurrentImage`, `gCurr_Cursor` | `calculate_cursor` | `ctrl_speedy_shift`, `HCE_ThumbnailsConstructor` |
| `80346ad4` | `ctrl_speedy_shift` | 552 | Dati: `bSpeedyThumb`, `gPBMenuStatus`, `gFirstThumbIndex_Page` +4 | `OsThreadSleepMS`, `HCE_WaitForMsg`, `I43_GetFirstThumbnail`, `I43_GetCurrentImage`, `Thumb_ExtractImageInfo` +11 | `HCE_OnThumbnailsProcessKeys` |
| `80346cfc` | `HCE_ThumbnailsConstructor` | 1332 | Testi: `B:\Jpeg\VRECTHUM.JPG`, `B:\Jpeg\NOUSER.JPG`. Dati: `bThumbSpeedySearch`, `thumb_btn_invalid`, `gCurr_Cursor` +14 | `PwmTimerLedEnable`, `HCE_SetDisplayMode`, `ConfigButtonRepeatDelay`, `Thumb_InitDPOF`, `I43_ConfigThumbnail` +22 | — |
| `80347230` | `restore_thumbnail` | 196 | Dati: `gFirstThumbIndex_Page`, `thumb_CurrentImage`, `gCurrentImage` +2 | `GetTotalPicNum`, `I43_SetMode`, `HCE_WaitForCoachMode`, `Thumb_DrawIcon`, `I43_GetFirstThumbnail` +4 | `Thumb_Delete_SingleOn` |
| `803472f4` | `Thumb_Delete_SingleOn` | 664 | Dati: `gSelectPopUp`, `sSysSet`, `thumbnail_LayOut` +5 | `UI_ClearConfirmBox`, `OSDDrawCurrentBattery`, `OSDClearPart`, `Delete_OneImage`, `GetTotalPicNum` +4 | `HCE_OnThumbnailsProcessKeys` |
| `8034758c` | `ctrl_DPOF_select` | 100 | Dati: `gPb_temp` | `Get_DPOF_Max`, `CtrlMenuOptionTemp` | `HCE_OnThumbnailsProcessKeys` |
| `803475f0` | `HCE_OnThumbnailsProcessKeys` | 1792 | Dati: `thumb_btn_invalid`, `sCurrButtons`, `gPhotoEditing` +13 | `GetTotalPicNum`, `ctrl_speedy_shift`, `Select_PopUp`, `OSDDrawConfirmYesNoBox`, `HCE_SetDisplayMode` +19 | in tabella: `psThumbPrimLoop` |
| `80347cf0` | `WavFile_Init` | 32 | Dati: `gWavState` | — | `ImageDelete_Single_Yes`, `ImageDelete_Multiple_Yes`, `HCE_PlaybackInit`, `HCE_OnPlaybackProcessKeys`, `control_LR_image` +6 |
| `80347d10` | `WavFile_UpdateAudioAttr` | 100 | Dati: `gWavState` | `I43_GetAudioFileAttr` | `Animation_Move`, `WavFile_Prepare`, `VoiceMemo_StopRec`, `WavFile_Control` |
| `80347d74` | `WavFile_Prepare` | 164 | Testi: `B:\Jpeg\VPLAY.JPG`. Dati: `gFileDef`, `gRecordStatus`, `gWavState` | `WavFile_Init`, `WavFile_UpdateAudioAttr`, `GetImageOrientationByName`, `ImageOrientationSet`, `ImageDisplay_ByName` | `HCE_OnPlaybackProcessKeys`, `HCE_RestoreCurrentImage` |
| `80347e18` | `WavFile_Complete` | 184 | Dati: `gWavState`, `gFileDef` | `I43_SetTimer`, `OsThreadSleepMS`, `Volume_SetTimer`, `SetHceStatus`, `WavFile_Init` +4 | `HCE_OnWavOperationComplete` |
| `80347ed0` | `VoiceMemo_RecComplete` | 196 | Dati: `gExError`, `gPb_state`, `gFileDef` +1 | `OSDInfoPlayBarStatus`, `GetMediaStatus`, `SetHceStatus`, `SetSystemTimer` | `HCE_OnWavOperationComplete` |
| `80347f94` | `VoiceMemo_StartRec` | 232 | Dati: `gCurrentImage`, `sSysSet`, `gExError` +1 | `WavFile_Init`, `I43_SetCurrentImage`, `SetHceStatus`, `SetSystemTimer`, `OsThreadSleepMS` +6 | `HCE_OnPlaybackProcessKeys` |
| `8034807c` | `VoiceMemo_StopRec` | 124 | Dati: `pb_voice_state` | `AudioComm_CtrlMicMute`, `SetHceStatus`, `I43_SetTimer`, `UI_ErrorMsg`, `AuidoComm_RecordStop` +4 | `HCE_OnPlaybackProcessKeys`, `TimerHandler` |
| `803480f8` | `Wav_Get_Status` | 152 | Dati: `gWavState`, `gRecordStatus` | — | `Get_Media_Status` |
| `80348190` | `WavFile_ValidTime` | 44 | Dati: `gWavState` | — | `Get_ValidTime` |
| `803481bc` | `WavFile_Change_Direction` | 172 | Dati: `gWavState` | `I43_SetTimer`, `I43_PlaybackClipCmd`, `HCE_WaitForMsg` | `control_LR_image`, `WAV_FastForward`, `WAV_Rewind` |
| `80348268` | `wav_stop` | 116 |  | `I43_SetTimer`, `I43_PlaybackClipCmd`, `GetIsSoundFinished`, `SetSystemTimer`, `SetHceStatus` +1 | `WavFile_Stop`, `WavFile_Close`, `WavFile_Timer` |
| `803482dc` | `WavFile_Stop` | 48 | Dati: `gRecordStatus`, `gWavState` | `AudioComm_SoundOff`, `OsThreadSleepMS`, `wav_stop` | `ImageDelete_Single_Yes`, `ImageDelete_Multiple_Yes`, `HCE_RestoreCurrentImage`, `control_LR_image`, `WavFile_Close` |
| `8034830c` | `wav_pause` | 72 |  | `SetHceStatus`, `I43_SetTimer`, `I43_PlaybackClipCmd`, `HCE_WaitForMsg`, `SetSystemTimer` | `WavFile_Close`, `WavFile_Control`, `WavFile_Timer` |
| `80348354` | `WavFile_Close` | 280 | Dati: `gWavState` | `GetHceStatus`, `WavFile_Stop`, `AudioComm_CtrlMicMute`, `SetHceStatus`, `I43_SetTimer` +6 | `HCE_PlaybackDestructor`, `HCE_OnPlaybackProcessKeys`, `WAV_Stop` |
| `8034846c` | `get_wav_cur_offset` | 12 | Breve; unica chiamata a `I43_GetParamLong` | `I43_GetParamLong` | `WavFile_Control`, `WavFile_Timer` |
| `80348478` | `WavFile_Control` | 724 | Dati: `gRecordStatus`, `gWavState`, `sPBFlag` | `GetHceStatus`, `GetIsSoundFinished`, `ZoomClose`, `OsThreadSleepMS`, `WavFile_Init` +15 | `WAV_Play_Pause` |
| `8034874c` | `WavFile_Timer` | 308 | Dati: `gWavState` | `get_wav_cur_offset`, `UI_DrawProgressBar`, `AudioComm_SoundOff`, `GetHceStatus`, `wav_pause` +5 | `TimerHandler` |
| `80348880` | `DateSort_SelectDay` | 136 | Dati: `gDateList_MemAlloc`, `gDate_pointedentry_tmp`, `gDate_sortedsize` | — | — |
| `80348908` | `DateSort_FindNextImage` | 148 | Dati: `datelist_creat`, `entryof_listoftheday`, `listoftheday` +3 | — | `Slideshow_FindNextImage` |
| `8034899c` | `DateSort_FindPrevImage` | 80 | Dati: `datelist_creat`, `entryof_listoftheday`, `listoftheday` +1 | — | `Slideshow_FindNextImage` |
| `803489ec` | `DateSort_ValidType` | 64 |  | `I43_GetDCFInfo`, `Change_DCFType` | `DateSort`, `DateSort_CreatDateList` |
| `80348a2c` | `DateSort_GetFileDate` | 484 |  | `memset`, `I43_SetCurrentImage`, `I43_GetDCFInfo`, `I43_SetFileType`, `I43_GetFileAttributesEx` +5 | `DateSort`, `DateSort_CreatDateList` |

## Hce/Playback/Touch/Slideshow/DateSort.c

2 funzioni, da `80348c10` a `80348ec0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80348c10` | `DateSort` | 688 | Testi: `af_af`, `af_focus`. Dati: `datelist_creat`, `gGetFileDate_Status`, `gDate_sortedsize` +3 | `GetTotalPicNum`, `DirectPoolAllocEx`, `memset`, `DateSort_ValidType`, `qsort` +2 | — |
| `80348ec0` | `DateSort_CreatDateList` | 564 | Dati: `gGetFileDate_Status`, `gDateList_Size`, `datelist_creat` +2 | `GetTotalPicNum`, `DirectPoolAllocEx`, `memset`, `DateSort_ValidType`, `DirectPoolFreeEx` +1 | `SlideShow_Prepare` |

## Tra Hce/Playback/Touch/Slideshow/DateSort.c e Hce/Playback/Touch/Slideshow/Slideshow.c

21 funzioni, da `803490f4` a `8034a178`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `803490f4` | `DateSort_Compare` | 36 |  | — | via puntatore: `DateSort` |
| `80349118` | `SlideSelect_Check_All` | 268 | Dati: `awSelectThumb`, `AStarMakerNoteBaseBuffer`, `gCheckTotalThumb` +1 | `GetTotalPicNum`, `I43_GetDCFInfo`, `Change_DCFType`, `ViewImage_DrawCheckPage`, `UI_FadeErrorMsg` | `Slideshow_All_Select` |
| `80349224` | `SlideSelect_Check_AllClear` | 68 | Dati: `gRecIndex`, `gCheckTotalThumb`, `awSelectThumb` | `ViewImage_EraseCheckPage` | `Slideshow_All_Clear` |
| `80349268` | `SlideSelect_LoadList` | 136 | Dati: `awSelectThumb`, `Saved_SlideSelectList`, `gRecIndex` +1 | `memset` | `ViewImage_MenuStatusHandler`, `delete_single`, `SlideSelect_Cancel` |
| `803492f0` | `SlideSelect_Cancel` | 80 | Dati: `uwFromWhereToPB`, `fromSlidethumb`, `gPBMenuStatus` | `HCE_SetDisplayMode`, `SlideSelect_LoadList`, `OsThreadSleepMS`, `HCE_SetVirtualHCEMode` | `Slideshow_Select_Cancel` |
| `80349340` | `SlideSelect_InitList_Zore` | 76 | Dati: `awSelectThumb`, `gRecIndex`, `gCheckTotalThumb` +1 | `memset` | `SetResetAll` |
| `8034938c` | `SlideSelect_RestoreAfterDelete` | 316 | Dati: `Saved_SlideSelectList` | `memset` | `delete_single` |
| `803494c8` | `SlideSelect_Direct_Check_Set` | 484 | Dati: `gThumbnail`, `gCheckTotalThumb`, `gRecIndex` +1 | `Thumb_QueryArray`, `ViewImage_SetThumbnailData_Check` | `ViewImage_MenuStatusHandler` |
| `803496ac` | `Restore_SlideSelectedImg_AfterDeletePic` | 324 | Dati: `Saved_SlideSelectList` | `memset`, `I43_SetCurrentImage` | — |
| `803497f0` | `SlideSelect_SaveList` | 364 | Dati: `sSMediaStatus`, `gRecIndex`, `awSelectThumb` +6 | `HCE_SetDisplayMode`, `memset`, `OsThreadSleepMS`, `HCE_SetVirtualHCEMode` | `HCE_OnViewImageProcessKeys`, `HCE_OnThumbnailsProcessKeys`, `Slideshow_Select_Save` |
| `8034995c` | `SlideSelect_CheckValidImg` | 600 | Dati: `gThumb_FileType`, `gCur_position`, `sSMediaStatus` +5 | `UI_FadeErrorMsg`, `Thumb_QueryArray`, `ViewImage_SetThumbnailData_with_DCFindex` | `Slideshow_Image_Check` |
| `80349bb4` | `Slideshow_Init` | 48 | Dati: `gSlideShow` | — | `HCE_PlaybackInit`, `SetResetAll` |
| `80349be4` | `Show_ViewBuffer` | 296 | Dati: `calc_buffer`, `mix_buffer`, `view_buffer` | `IsHDMI_HPDConnected`, `IsTVConnected`, `Direct_MemoryCopy`, `MemoryCopy_Block` | `SlideEffect_DrawSlideImage`, `SlideEffect_DrawRotate`, `SlideEffect_DrawFrameZoom`, `SlideEffect_DrawZoom`, `SlideShow_EffectDraw` |
| `80349d0c` | `Set_SlideEffect` | 188 | Dati: `gSlideShow`, `effectCount`, `effect.2` +1 | — | `Slideshow_Timer`, `Slideshow_Start` |
| `80349dc8` | `Slideshow_FindFirstImage` | 144 | Dati: `gSlideShow`, `gCurrentImage`, `listoftheday` +3 | — | `Slideshow_CheckImage`, `SlideShow_Prepare`, `Slideshow_Start` |
| `80349e58` | `Slideshow_SetOSDTimer` | 92 | Dati: `gSlideShow` | `I43_SetTimer` | `HCE_OnPlaybackSecondaryKeys`, `HCE_OnPlaybackProcessKeys`, `Slideshow_OSDTimer`, `Slideshow_SetTimer` |
| `80349eb4` | `Slideshow_OSDTimer` | 92 | Dati: `gSlideShow` | `UI_Draw_SlideShow_Guide`, `Slideshow_SetOSDTimer` | `TimerHandler` |
| `80349f10` | `Slideshow_SetTimer` | 136 | Dati: `gSlideShow` | `I43_SetTimer`, `Slideshow_SetOSDTimer` | `Slideshow_Control`, `SlideShow_Finish`, `Slideshow_Timer` |
| `80349f98` | `Slideshow_FindNextImage` | 288 | Dati: `gSlideShow`, `gCurrentImage`, `awSelectThumb` +2 | `DateSort_FindNextImage`, `DateSort_FindPrevImage` | `Slideshow_CheckImage`, `Draw_ImageFile`, `Slideshow_Timer`, `SlideEffect_CompositeDrawImage` |
| `8034a0b8` | `Slideshow_FindLastImage` | 192 | Dati: `gSlideShow`, `gCurrentImage`, `g_pCatLikelihood0` +1 | `GetTotalPicNum` | `Slideshow_CheckImage` |
| `8034a178` | `Slideshow_InitImageInfo` | 44 | Dati: `gSlideMode_Width`, `gSlideMode_Height` | — | `Slideshow_FinishEffect`, `SlideShow_EffectDraw` |

## Hce/Playback/Touch/Slideshow/Slideshow.c

13 funzioni, da `8034a1a4` a `8034acbc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8034a1a4` | `Slideshow_AllocMemory` | 152 |  | `DirectPoolAllocEx` | `LoadImageBlockbuffer`, `Slideshow_Start`, `Create_CalcBuffer`, `Draw_BlindEffect`, `SlideEffect_DrawFrameZoom` +2 |
| `8034a23c` | `Slideshow_FreeMemory` | 100 |  | `DirectPoolFreeEx` | `SlideShow_Finish`, `Destroy_CalcBuffer`, `SlideEffect_DrawSlideImage`, `Draw_BlindEffect`, `SlideEffect_DrawFrameZoom` +2 |
| `8034a2a0` | `Slideshow_GetWidth` | 44 | Dati: `gSlideImageInfo` | — | `Draw_ImageFile`, `SlideEffect_DrawFrameZoom` |
| `8034a2cc` | `Slideshow_GetHeight` | 44 | Dati: `gSlideImageInfo` | — | `Draw_ImageFile`, `SlideEffect_DrawFrameZoom` |
| `8034a2f8` | `Slideshow_CheckImage` | 676 | Dati: `gSlideShow`, `gCurrentImage`, `cnt_slidethumb` +4 | `I43_SetCurrentImage`, `I43_GetDCFInfo`, `Change_DCFType`, `Slideshow_FindLastImage`, `Slideshow_FindFirstImage` +2 | `SlideShow_Prepare`, `Slideshow_Timer`, `Slideshow_Start`, `SlideEffect_CompositeDrawImage` |
| `8034a59c` | `Slideshow_Control` | 252 | Dati: `gSlideShow`, `cnt_slidethumb` | `SlideMusic_Control`, `Slideshow_SetTimer` | `Slideshow_Timer`, `Slideshow_Start`, `Slideshow_Play`, `Slideshow_Pause` |
| `8034a698` | `Scale_Image` | 252 |  | `DirectPoolAllocEx`, `DirectScaleYUV`, `Direct_MemoryCopy`, `DirectPoolFreeEx` | `LoadImageBlockbuffer`, `Draw_ImageFile` |
| `8034a794` | `Set_SlideshowMode` | 336 | Dati: `gSlideMode_Width`, `gSlideMode_Height`, `gBlind_Max_Line` +1 | `I43_SetMode`, `HCE_WaitForCoachMode`, `OsThreadSleepMS`, `GetDrawSize`, `IsTVConnected` +3 | `FromWhereToPB` |
| `8034a8e4` | `Old_Film_Load` | 56 | Dati: `OldFilmImage` | — | `LoadImageBlockbuffer` |
| `8034a91c` | `LoadImageBlockbuffer` | 712 | Dati: `gSlideMode_Width`, `gSlideMode_Height`, `gCurrentImage` | `Old_Film_Load`, `I43_SetParam`, `Slideshow_AllocMemory`, `DirectImageOpen2`, `Scale_Image` +3 | `Draw_ImageFile` |
| `8034abe4` | `Slideshow_EffectTimer` | 112 | Dati: `gEffectTimer`, `gSlideShow` | `TSP_ThreadResume`, `I43_SetTimer` | `Slideshow_FinishEffect`, `Slideshow_Timer` |
| `8034ac54` | `Slideshow_FinishEffect` | 104 | Dati: `image_buffer`, `calc_buffer` | `Slideshow_InitImageInfo`, `SlideEffect_InitMoveInfo`, `Slideshow_EffectTimer`, `I43_SendHCEMessage` | `SlideEffect_DrawSlideImage`, `SlideEffect_DrawRotate`, `SlideEffect_DrawFrameZoom`, `SlideEffect_DrawZoom`, `SlideShow_EffectDraw` |
| `8034acbc` | `Draw_ImageFile` | 1060 | Testi: `B:\JPEG\BLACK.JPG`. Dati: `gSlideShow`, `gSlideImageInfo`, `gSlideMode_Width` +1 | `LoadImageBlockbuffer`, `Image_GetRatio`, `GetImageSize`, `WidthBaseType`, `Slideshow_GetHeight` +4 | `Slideshow_Timer`, `Slideshow_Start`, `SlideEffect_CompositeDrawImage` |

## Tra Hce/Playback/Touch/Slideshow/Slideshow.c e Hce/Playback/Touch/UI/PlaybackControl.c

119 funzioni, da `8034b0e0` a `80350600`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8034b0e0` | `SlideShow_Finish` | 260 | Dati: `gSlideShow`, `image_buffer`, `old_film` +5 | `Slideshow_SetTimer`, `Image_SetByDCF`, `SlideMusic_Control`, `Slideshow_FreeMemory`, `PB_LED_OFF` +4 | `Slideshow_Terminate`, `Slideshow_Complete` |
| `8034b1e4` | `Slideshow_Terminate` | 32 | Dati: `gSlideShow` | `SlideShow_Finish` | `HCE_PlaybackDestructor`, `HandleButtonMessage` |
| `8034b204` | `Slideshow_Complete` | 80 | Dati: `cnt_slidethumb`, `uwFromWhereToPB` | `PB_SetDisplayMode`, `SlideShow_Finish`, `FromWhereToPB`, `SetSystemTimer`, `UI_Osd_Control` | `Slideshow_Timer`, `Slideshow_Start`, `Slideshow_Stop` |
| `8034b254` | `SlideShow_Prepare` | 472 | Dati: `gCurrentImage`, `uwTempImageIndex`, `gSlideShow` +4 | `GetTotalPicNum`, `CountImage`, `SlideMusic_Set`, `SetHceStatus`, `SetSystemTimer` +6 | `Slideshow_Play`, `Menu_Slideshow` |
| `8034b42c` | `Slideshow_EffectImage` | 56 |  | `Slideshow_MakeBW` | `Slideshow_Timer`, `Slideshow_Start` |
| `8034b464` | `Slideshow_Timer` | 932 | Dati: `gSlideShow`, `temp_shift_direction.1`, `image_buffer` +1 | `Slideshow_SetTimer`, `Slideshow_FindNextImage`, `Slideshow_CheckImage`, `Draw_ImageFile`, `Slideshow_EffectImage` +10 | `control_LR_image`, `Slideshow_Start`, `Slideshow_PrevImage`, `Slideshow_NextImage`, `TimerHandler` |
| `8034b808` | `Slideshow_Start` | 620 | Dati: `image_buffer`, `gSlideMode_Width`, `gSlideMode_Height` +3 | `SlideEffect_InitMoveInfo`, `Slideshow_AllocMemory`, `Make_BlackBlock`, `Set_SlideEffect`, `SlideShow_EffectInit` +8 | `FromWhereToPB` |
| `8034ba74` | `Slideshow_MakeBW` | 76 |  | — | `Slideshow_EffectImage`, `SlideShow_EffectDraw` |
| `8034bac0` | `Slideshow_MakeSepia` | 76 |  | — | `Slideshow_Timer`, `Slideshow_Start`, `SlideShow_EffectDraw` |
| `8034bb0c` | `SlideEffect_InitRandomMask` | 64 | Dati: `mask`, `move` | — | `SlideShow_EffectInit`, `SlideShow_EffectDraw` |
| `8034bb4c` | `SlideEFfect_InitRotate` | 28 | Dati: `move` | — | `SlideShow_EffectInit` |
| `8034bb68` | `SlideShow_EffectInit` | 276 | Dati: `gSlideShow`, `move`, `radomblack_rect` | `SlideEFfect_InitRotate`, `SlideEffect_InitRandomMask` | `Slideshow_Timer`, `Slideshow_Start` |
| `8034bc7c` | `Destroy_CalcBuffer` | 40 | Breve; unica chiamata a `Slideshow_FreeMemory`. Dati: `calc_buffer`, `move` | `Slideshow_FreeMemory` | `SlideEffect_DrawFrameZoom`, `SlideEffect_DrawZoom`, `SlideShow_EffectDraw` |
| `8034bca4` | `SlideEffect_InitMoveInfo` | 36 | Dati: `move` | — | `Slideshow_FinishEffect`, `Slideshow_Start` |
| `8034bcc8` | `SlideEffect_ZoomResize` | 572 | Dati: `zoom_buffer`, `gSlideShow`, `calc_buffer` | `DirectScaleYUV`, `GetSysHDMIOutStatus`, `Direct_MemoryCopy`, `I43_PipUtilityLayerRender` | `Draw_BlindEffect`, `SlideEffect_DrawFrameZoom`, `SlideEffect_DrawZoom` |
| `8034bf04` | `Create_CalcBuffer` | 200 | Dati: `gSlideMode_Width`, `calc_buffer`, `gSlideMode_Height` +2 | `Slideshow_AllocMemory`, `Direct_MemoryCopy` | `SlideEffect_DrawSlideImage`, `SlideEffect_DrawFrameZoom`, `SlideEffect_DrawZoom`, `SlideShow_EffectDraw` |
| `8034bfcc` | `SlideEffect_DrawSlideImage` | 396 | Dati: `move`, `image_buffer`, `calc_buffer` | `Create_CalcBuffer`, `I43_PipUtilityLayerRender`, `Show_ViewBuffer`, `Slideshow_FinishEffect`, `Slideshow_FreeMemory` | `SlideShow_EffectDraw` |
| `8034c158` | `Save_CompositeImage` | 32 | Dati: `gCurrentImage`, `slide_composite_dcf` | — | `SlideEffect_CompositeDrawImage` |
| `8034c178` | `Change_CompositeImage` | 36 | Dati: `slide_composite_dcf` | — | `SlideEffect_CompositeDrawImage` |
| `8034c19c` | `SlideEffect_CompositeDrawImage` | 424 | Dati: `image_buffer`, `slide_composite_dcf`, `gSlideMode_Width` +2 | `Save_CompositeImage`, `Slideshow_FindNextImage`, `Slideshow_CheckImage`, `Change_CompositeImage`, `Draw_ImageFile` | `Slideshow_Timer` |
| `8034c344` | `SlideEffect_DrawRotate` | 460 | Dati: `move`, `gSlideMode_Height`, `gSlideMode_Width` +2 | `I43_PipUtilityLayerRender`, `Show_ViewBuffer`, `Slideshow_FinishEffect` | `SlideShow_EffectDraw` |
| `8034c510` | `Draw_BlindEffect` | 448 | Dati: `move`, `zoom_buffer`, `gSlideMode_Height` +2 | `Slideshow_AllocMemory`, `SlideEffect_ZoomResize`, `Make_BlackBlock`, `Slideshow_FreeMemory` | `SlideShow_EffectDraw` |
| `8034c6d0` | `SlideEffect_DrawFrameZoom` | 672 | Dati: `gSlideImageInfo`, `image_buffer`, `move` +2 | `WidthBaseType`, `Slideshow_GetHeight`, `Create_CalcBuffer`, `Slideshow_AllocMemory`, `Make_BlackBlock` +6 | `SlideShow_EffectDraw` |
| `8034c970` | `SlideEffect_DrawZoom` | 1420 | Dati: `gSlideImageInfo`, `image_buffer`, `move` +2 | `Create_CalcBuffer`, `Slideshow_AllocMemory`, `WidthBaseType`, `Make_BlackBlock`, `SlideEffect_ZoomResize` +5 | `SlideShow_EffectDraw` |
| `8034cefc` | `SlideShow_EffectDraw` | 5892 | Dati: `gSlideShow`, `move`, `zoom_buffer` +11 | `GetIsChangeMode`, `Slideshow_FreeMemory`, `Slideshow_FinishEffect`, `Show_ViewBuffer`, `Destroy_CalcBuffer` +17 | `TimerHandler` |
| `8034e600` | `SlideMusic_Set` | 68 | Dati: `gSlideMusic_Default`, `gSlideShow`, `music_effect` | — | `SlideShow_Prepare` |
| `8034e644` | `SlideMusic_MenuSet` | 52 | Dati: `gSlideMusic_Default`, `music_effect`, `gSlideShow` | — | `Menu_SlideshowEffect` |
| `8034e678` | `SlideMusic_On` | 52 | Dati: `gSlideShow` | `ConfigGet` | `FromWhereToPB`, `SlideMusic_Control` |
| `8034e6ac` | `SlideMusic_Control` | 424 | Dati: `gSlideShow`, `slide_music`, `wav_id` | `SlideMusic_On`, `I43_PlaybackClipCmd`, `HCE_WaitForMsg`, `SetSystemTimer`, `DirectLoadWavToPoolEx` +2 | `Slideshow_Control`, `SlideShow_Finish` |
| `8034e854` | `Slideshow_Play` | 128 | Dati: `gSlideShow`, `gSlideMP3BGM` | `SlideShow_Prepare`, `PwmTimerLedEnable`, `SetSystemTimer`, `Slideshow_Control` | in tabella: `PBProcessHandlerFunction` |
| `8034e8d4` | `Slideshow_Pause` | 88 | Dati: `gSlideShow` | `PwmTimerLedDisable`, `SetSystemTimer`, `Slideshow_Control` | in tabella: `PBProcessHandlerFunction` |
| `8034e92c` | `Slideshow_Stop` | 16 | Breve; unica chiamata a `Slideshow_Complete`. Dati: `from_slideshow_back_button` | `Slideshow_Complete` | in tabella: `PBProcessHandlerFunction` |
| `8034e93c` | `Slideshow_PrevImage` | 40 | Dati: `gSlideShow` | `Slideshow_Timer` | in tabella: `PBProcessHandlerFunction` |
| `8034e964` | `Slideshow_NextImage` | 40 | Dati: `gSlideShow` | `Slideshow_Timer` | in tabella: `PBProcessHandlerFunction` |
| `8034e98c` | `Slideshow_All_Select` | 32 |  | `SlideSelect_Check_All`, `UI_PB_Push_Handler` | in tabella: `PBProcessHandlerFunction` |
| `8034e9ac` | `Slideshow_All_Clear` | 32 |  | `SlideSelect_Check_AllClear`, `UI_PB_Push_Handler` | in tabella: `PBProcessHandlerFunction` |
| `8034e9cc` | `Slideshow_Select_Cancel` | 8 | Breve; unica chiamata a `SlideSelect_Cancel` | `SlideSelect_Cancel` | in tabella: `PBProcessHandlerFunction` |
| `8034e9d4` | `Slideshow_Select_Save` | 8 | Breve; unica chiamata a `SlideSelect_SaveList` | `SlideSelect_SaveList` | in tabella: `PBProcessHandlerFunction` |
| `8034e9dc` | `Slideshow_Image_Check` | 32 |  | `SlideSelect_CheckValidImg`, `UI_PB_Push_Handler` | in tabella: `PBProcessHandlerFunction` |
| `8034e9fc` | `get_timer_status` | 12 | Restituisce `volume_timer` | — | `Volume_SetTimer`, `Volume_DrawTimer` |
| `8034ea08` | `Volume_SetTimer` | 96 | Dati: `volume_timer` | `get_timer_status`, `I43_SetTimer` | `Avi_Complete`, `Prepare_Mode_Change`, `WavFile_Complete`, `WavFile_Timer`, `PB_Volume_Mute` +5 |
| `8034ea68` | `Volume_DrawTimer` | 48 |  | `get_timer_status`, `UI_Draw_Volume_Bar` | `TimerHandler` |
| `8034ea98` | `get_save_status` | 12 | Restituisce `sound_save` | — | `Volume_SaveValue`, `Get_PB_Volume_State`, `PB_Volume_Contol_Mute` |
| `8034eaa4` | `Volume_SaveValue` | 56 |  | `get_save_status`, `ConfigSet` | `Prepare_Mode_Change` |
| `8034eadc` | `Volume_GetStatus` | 12 | Restituisce `volume_sound` | — | `Volume_SetSound`, `PB_Volume_Mute`, `PB_Volume_Control`, `PB_Set_Volume`, `Get_PB_Mute_State` |
| `8034eae8` | `Volume_SetSound` | 56 |  | `Volume_GetStatus`, `ConfigSet` | `HCE_PlaybackConstructor` |
| `8034eb20` | `Volume_SetStatus` | 12 | Imposta `volume_sound` | — | `PB_Volume_Mute`, `PB_Volume_Control`, `PB_Set_Volume` |
| `8034eb2c` | `set_save_status` | 12 | Imposta `sound_save` | — | `PB_Volume_Contol_Mute` |
| `8034eb38` | `Get_PB_Volume_State` | 76 |  | `get_save_status`, `ConfigGet` | `Get_PB_Volume` |
| `8034eb84` | `volume_set` | 120 |  | `ConfigGet`, `AudioComm_CtrlSound`, `ConfigSet` | `PB_Volume_Contol_Mute`, `PB_Volume_Control`, `PB_Set_Volume` |
| `8034ebfc` | `PB_Volume_Contol_Mute` | 80 |  | `get_save_status`, `volume_set`, `set_save_status`, `ConfigGet` | `PB_Volume_Mute`, `PB_Volume_Control`, `PB_Set_Volume` |
| `8034ec4c` | `PB_Volume_Mute` | 64 |  | `Volume_SetTimer`, `Volume_GetStatus`, `Volume_SetStatus`, `PB_Volume_Contol_Mute` | in tabella: `PBProcessHandlerFunction` |
| `8034ec8c` | `PB_Volume_Control` | 180 |  | `Volume_SetTimer`, `Volume_GetStatus`, `ConfigGet`, `volume_set`, `Volume_SetStatus` +1 | in tabella: `PBProcessHandlerFunction` |
| `8034ed40` | `PB_Set_Volume` | 124 |  | `Volume_SetTimer`, `Volume_GetStatus`, `volume_set`, `Volume_SetStatus`, `PB_Volume_Contol_Mute` | in tabella: `PBProcessHandlerFunction` |
| `8034edbc` | `ImageDisplay_GetType` | 12 | Restituisce `image_type` | — | `Resize_Handler_Enter`, `load_avi`, `control_avi`, `HCE_OnPlaybackProcessKeys`, `HCE_RestoreCurrentImage` +5 |
| `8034edc8` | `ImageDisplay_SetType` | 12 | Imposta `image_type` | — | `display_image` |
| `8034edd4` | `ImageDisplay_GetData` | 100 |  | `I43_GetDramImgParams` | `RedEye_Fix_Init`, `RedEye_Fix_MenuHandler`, `ColorFilter_Handler`, `FR_FUN_Init`, `FR_FUN_SNOW_TIMER` +9 |
| `8034ee38` | `ImageDisplay_DrawFile` | 164 |  | `ImageDisplay_GetType`, `I43_DrawFile` | `ColorFilter_Handler`, `FR_FUN_SNOW_TIMER`, `AddNoise_View`, `FR_MenuHandler`, `Edit_ImageEffectPreview` +4 |
| `8034eedc` | `display_image` | 408 | Dati: `gFileInfo`, `gFileDef` | `SetValidImage`, `ImageDisplay_SetType`, `PB_set_display_window`, `I43_SetMode`, `HCE_WaitForCoachMode` +4 | `ImageDisplay_Show` |
| `8034f074` | `ImageDisplay_Show` | 116 |  | `display_image`, `ImageDisplay_GetType`, `UI_FadeErrorMsg` | `RedEye_Fix_MenuHandler`, `Resize_Handler_Enter`, `Rotate_Handler_Menu`, `FR_FUN_preview`, `FR_FUN_SNOW_preview` +18 |
| `8034f0e8` | `ImageDisplay_ByName` | 48 |  | `Image_SetByName`, `ImageDisplay_Show`, `Image_SetByDCF` | `CaseOfErrorFile`, `FromWhereToPB`, `WavFile_Prepare`, `SetFormat`, `HCE_SetupTestConstructor` |
| `8034f118` | `MenuPict_Images` | 176 | Dati: `uiPrint_Spec`, `wPictbridgeMenuStatus`, `gCurrentImage` +1 | `M_DrawErrorMsg`, `FindPrintImage` | in tabella: `PictbridgeProcessHandlerFunction` |
| `8034f1c8` | `MenuPict_PaperSize` | 84 | Dati: `sSysSet` | `Pictbirdge_GetLayout`, `Pictbridge_GetType` | in tabella: `PictbridgeProcessHandlerFunction` |
| `8034f21c` | `MenuPict_LayOut` | 12 | Imposta `sSysSet+0x98` | — | in tabella: `PictbridgeProcessHandlerFunction` |
| `8034f228` | `MenuPict_Paper` | 12 | Imposta `sSysSet+0x9a` | — | in tabella: `PictbridgeProcessHandlerFunction` |
| `8034f234` | `MenuPict_PrintQuality` | 12 | Imposta `sSysSet+0x9c` | — | in tabella: `PictbridgeProcessHandlerFunction` |
| `8034f240` | `MenuPict_Date` | 12 | Imposta `sSysSet+0x9e` | — | in tabella: `PictbridgeProcessHandlerFunction` |
| `8034f24c` | `MenuPict_FileName` | 12 | Imposta `sSysSet+0xa0` | — | in tabella: `PictbridgeProcessHandlerFunction` |
| `8034f258` | `MenuPict_Reset` | 124 | Dati: `wPictbridgeMenuStatus`, `gImage_Menu` | `M_DrawErrorMsg`, `InitDPSVariable`, `Pictbridge_InitCapacity`, `OsThreadSleepMS`, `Pictbirdge_GetLayout` +1 | in tabella: `PictbridgeProcessHandlerFunction` |
| `8034f2d4` | `Menu_Slideshow` | 76 | Dati: `gSlideShow`, `gSlideMP3BGM` | `SlideShow_Prepare` | — |
| `8034f320` | `Menu_SlideshowImage` | 12 | Imposta `gSlideShow+0x4` | — | — |
| `8034f32c` | `Menu_SlideshowPlayMode` | 16 | Dati: `gSlideShow` | — | in tabella: `PBProcessHandlerFunction` |
| `8034f33c` | `Menu_SlideshowInterval` | 28 | Dati: `gSlideShow` | — | in tabella: `PBProcessHandlerFunction` |
| `8034f358` | `Menu_SlideshowEffect` | 24 | Breve; unica chiamata a `SlideMusic_MenuSet`. Dati: `gSlideShow` | `SlideMusic_MenuSet` | in tabella: `PBProcessHandlerFunction` |
| `8034f370` | `Menu_SlideshowMusic` | 24 | Dati: `gSlideShow`, `gSlideMusic_Default` | — | in tabella: `PBProcessHandlerFunction` |
| `8034f388` | `GoTo_SelectImage_Thumb` | 72 | Dati: `gPBMenuStatus` | `Card_Full_Lock_Check`, `PB_SetDisplayMode`, `HCE_SetVirtualHCEMode` | in tabella: `PBProcessHandlerFunction` |
| `8034f3d0` | `VoiceMemo_Back` | 40 | Dati: `pb_voice_state` | `SetIsGoThroughIdle`, `HCE_SetVirtualHCEMode` | in tabella: `PBProcessHandlerFunction` |
| `8034f3f8` | `Favorite_Register` | 156 | Dati: `gCurrentImage`, `gFileInfo` | `I43_GetDCFInfo`, `FAVORITE_UpdateExifInfo`, `UI_Get_PB_State`, `UI_Draw_Playback`, `UI_PB_Msg_Handler` | in tabella: `PBProcessHandlerFunction` |
| `8034f494` | `FR_Favorite_GetExifInfo` | 72 | Dati: `gCurrentImage`, `gFileInfo` | `MakerNote_Get_EXIF` | `Category_Process` |
| `8034f4dc` | `Menu_PB_VoiceMemo` | 180 | Dati: `gFileInfo`, `gPb_state`, `sSysSet` +1 | `SetHceStatus`, `SetFromWhereToPB`, `SetIsGoThroughIdle`, `HCE_SetVirtualHCEMode`, `UI_DrawProtectMsg` +1 | in tabella: `PBProcessHandlerFunction` |
| `8034f590` | `Menu_Protect` | 184 | Dati: `gPBMenuStatus` | `IsCardCheckStatus`, `Card_Full_Lock_Check`, `UI_Set_Setup_State`, `PB_SetDisplayMode`, `SetIsGoThroughIdle` +1 | in tabella: `PBProcessHandlerFunction` |
| `8034f648` | `Menu_Delete` | 188 | Dati: `gPBMenuStatus` | `IsCardCheckStatus`, `Card_Full_Lock_Check`, `UI_Set_Setup_State`, `PB_SetDisplayMode`, `SetIsGoThroughIdle` +1 | in tabella: `PBProcessHandlerFunction` |
| `8034f704` | `Menu_DPOF` | 240 | Dati: `gPBMenuStatus`, `uwFromWhereToPB` | `IsCardCheckStatus`, `UI_Set_Setup_State`, `FindValidImage`, `UI_PB_Msg_Handler`, `PB_SetDisplayMode` +3 | in tabella: `PBProcessHandlerFunction` |
| `8034f7f4` | `Menu_ViewImage` | 236 | Dati: `gPBMenuStatus`, `uwFromWhereToPB` | `GetSysHDMIOutStatus`, `Card_Full_Lock_Check`, `ViewImage_SetStatus`, `HCE_SetVirtualHCEMode`, `UI_Set_Setup_State` +1 | in tabella: `PBProcessHandlerFunction` |
| `8034f8e0` | `Menu_ImageDZoom` | 256 | Dati: `gFileDef`, `gFileInfo`, `gCurrentImage` +1 | `GetHceStatus`, `PB_SetDisplayMode`, `I43_SetCurrentImage`, `GetImageOrientation`, `ImageDisplay_Show` +4 | — |
| `8034f9e0` | `Menu_CopyToCard` | 76 |  | `Menu_Copy`, `UI_Set_Setup_State`, `ui_osd_draw_setup` | in tabella: `PBProcessHandlerFunction` |
| `8034fa2c` | `Menu_Color` | 8 | Breve; unica chiamata a `Color_Preview` | `Color_Preview` | in tabella: `PBProcessHandlerFunction` |
| `8034fa34` | `Menu_RecycleBin` | 136 |  | `SetRecycleBin`, `UI_FadeErrorMsg`, `Menu_Restoration`, `UI_Set_Setup_State` | in tabella: `PBProcessHandlerFunction` |
| `8034fabc` | `Color_Handler` | 264 | Dati: `uwFromWhereToPB`, `gFileInfo`, `sActionButtons` | `IsCardCheckStatus`, `PWClearScreen`, `PB_LED_ON`, `PB_SetDisplayMode`, `ImageDisplay_Show` +6 | — |
| `8034fbc4` | `Menu_OSDInfo` | 48 |  | `SetOsdState`, `SetFromWhereToPB`, `SetIsGoThroughIdle`, `HCE_SetVirtualHCEMode` | — |
| `8034fbf4` | `Display_Set` | 108 |  | `SetOsdState`, `UI_Osd_Control`, `OSDInfo_SetTimer`, `M_DrawImageInfoOSD` | in tabella: `PBProcessHandlerFunction` |
| `8034fc60` | `Edit_Effect_Return` | 176 | Dati: `gCurrentImage`, `gFe_init`, `gPhotoEditing` | `Rotate_Set_Direction`, `GetImageOrientation`, `Set_CustomColor_R`, `Set_CustomColor_G`, `Set_CustomColor_B` +2 | in tabella: `PBProcessHandlerFunction` |
| `8034fd10` | `Edit_ColorSave` | 8 | Breve; unica chiamata a `Color_Save` | `Color_Save` | in tabella: `PBProcessHandlerFunction` |
| `8034fd18` | `Edit_ImageEffect` | 84 | Dati: `gPhotoEditing` | `PhotoEdit_Save` | in tabella: `PBProcessHandlerFunction` |
| `8034fd6c` | `Edit_ImageEffectPreview` | 204 | Dati: `gPhotoEditing` | `ImageDisplay_GetType`, `ImageDisplay_DrawFile`, `ImageAdjust_Elegant`, `AddNoise_View`, `ColorFilter_Handler` +1 | in tabella: `PBProcessHandlerFunction` |
| `8034fe38` | `Edit_ImageAdjust` | 116 | Dati: `gPhotoEditing` | `PhotoEdit_Save`, `ACB_MenuHandler` | in tabella: `PBProcessHandlerFunction` |
| `8034feac` | `Edit_ImageAdjustPreview` | 32 |  | `ACB_MenuHandler` | in tabella: `PBProcessHandlerFunction` |
| `8034fecc` | `Edit_FunnyFace_Preview` | 156 | Chiama tramite puntatore | `FR_FUN_MenuHandler`, `FR_MenuHandler`, `RedEye_Fix_MenuHandler`, `UI_Set_Snow_State`, `FR_FUN_TimerHandler` | in tabella: `PBProcessHandlerFunction` |
| `8034ff68` | `Edit_FunnyFace_Save` | 160 | Chiama tramite puntatore | `FR_FUN_MenuHandler`, `FR_MenuHandler`, `RedEye_Fix_MenuHandler`, `FR_FUN_SNOW_preview` | in tabella: `PBProcessHandlerFunction` |
| `80350008` | `Edit_FunnyFace_Snow_Pause` | 108 |  | `UI_Get_Snow_State`, `UI_Set_Snow_State`, `FR_FUN_TimerHandler` | via puntatore: `SlideShow_EffectDraw` |
| `80350074` | `WAV_Play_Pause` | 32 | Dati: `sPBFlag`, `gFileInfo` | `WavFile_Control` | in tabella: `PBProcessHandlerFunction` |
| `80350094` | `WAV_Stop` | 52 |  | `GetHceStatus`, `WavFile_Close`, `WavFile_Init` | in tabella: `PBProcessHandlerFunction` |
| `803500c8` | `WAV_FastForward` | 68 | Dati: `gFileDef` | `GetHceStatus`, `WavFile_Change_Direction` | in tabella: `PBProcessHandlerFunction` |
| `8035010c` | `WAV_Rewind` | 68 | Dati: `gFileDef` | `GetHceStatus`, `WavFile_Change_Direction` | in tabella: `PBProcessHandlerFunction` |
| `80350150` | `Dcm_Tab_Handler` | 216 | Dati: `uwFromWhereToPB`, `gPBMenuStatus`, `IsFRDB_refreshed` | `ViewImage_GetStatus`, `Card_Full_Lock_Check`, `UI_Set_PB_State`, `HCE_SetVirtualHCEMode`, `PB_SetDisplayMode` +4 | in tabella: `PBProcessHandlerFunction` |
| `80350228` | `Dcm_9_Handler` | 8 | Breve; unica chiamata a `ViewImage_ChangeMode` | `ViewImage_ChangeMode` | — |
| `80350230` | `Dcm_16_Handler` | 8 | Breve; unica chiamata a `ViewImage_ChangeMode` | `ViewImage_ChangeMode` | — |
| `80350238` | `AVI_Play_Pause` | 68 | Dati: `movie_info`, `sPBFlag` | `SetIsGoThroughIdle`, `HCE_SetVirtualHCEMode`, `control_avi` | in tabella: `PBProcessHandlerFunction` |
| `8035027c` | `AVI_FastForward` | 36 | Dati: `movie_info` | `avi_ffrew` | in tabella: `PBProcessHandlerFunction` |
| `803502a0` | `AVI_Rewind` | 36 | Dati: `movie_info` | `avi_ffrew` | in tabella: `PBProcessHandlerFunction` |
| `803502c4` | `AVI_Stop` | 56 | Dati: `movie_info` | `reload_avi`, `avi_pause` | in tabella: `PBProcessHandlerFunction` |
| `803502fc` | `AVI_Frame_Capture` | 28 |  | `capture_frame` | in tabella: `PBProcessHandlerFunction` |
| `80350318` | `Recycle_Confirm` | 12 | Breve; unica chiamata a `Recycle_OverFlow`. Dati: `gSelectPopUp` | `Recycle_OverFlow` | in tabella: `PBProcessHandlerFunction` |
| `80350324` | `Gesture_Position_Calculate` | 232 | Dati: `gFileInfo`, `gModeStatus`, `zoom_state` | — | `UI_PB_Zoom_Handler` |
| `8035040c` | `ImageDZoom_In` | 248 | Dati: `gModeStatus`, `gFileDef`, `gFileInfo` +1 | `GetHceStatus`, `ImageDisplay_Show`, `ImageDisplay_GetType`, `SetIsGoThroughIdle`, `HCE_SetVirtualHCEMode` +2 | `UI_PB_Zoom_Handler` |
| `80350504` | `Image_Adjust_Brightness` | 80 | Dati: `bright` | `ImageDisplay_DrawFile`, `ImageAdjust_Brightness`, `ImageEdit_Show` | in tabella: `PBProcessHandlerFunction` |
| `80350554` | `Image_Adjust_Contrast` | 88 | Dati: `gContrastLevel` | `ImageDisplay_DrawFile`, `ImageAdjust_Contrast_Playback`, `ImageEdit_Show` | in tabella: `PBProcessHandlerFunction` |
| `803505ac` | `Image_Adjust_Saturation` | 84 | Dati: `gSaturationLevel` | `ImageDisplay_DrawFile`, `ImageAdjust_Saturation_Playback` | in tabella: `PBProcessHandlerFunction` |
| `80350600` | `RestoreCurrentImage` | 8 | Breve; unica chiamata a `HCE_RestoreCurrentImage` | `HCE_RestoreCurrentImage` | in tabella: `PBProcessHandlerFunction` |

## Hce/Playback/Touch/UI/PlaybackControl.c

2 funzioni, da `80350608` a `80350660`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80350608` | `Destroy_Buffer` | 88 |  | `DirectPoolFreeEx` | `Animation_Draw_Normal`, `zoom_effect`, `Animation_Destory_Fast`, `Create_Buffer` |
| `80350660` | `Create_Buffer` | 144 |  | `Destroy_Buffer`, `DirectPoolAllocEx` | `Animation_Init`, `zoom_effect` |
