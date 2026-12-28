# Modi di scatto: funzioni, parte 1 di 1

[Inizio](../README.md) · [Modi di scatto](README.md)

## Autoscatto, collage, volti e scatto a tocco

109 funzioni, da `80728410` a `8072da94`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80728410` | `SetMotionTimerIconTimer` | 16 | Breve; unica chiamata a `I43_SetTimer` | `I43_SetTimer` | `CaptureImage_MotionTimer` |
| `80728420` | `Capture_FlashSetting` | 48 |  | `HCE_SetDisplayMode`, `GetSysFlashMode`, `AeSystemFlashToAeFlashMode`, `AeStoroboPreSet` | `TM_CaptureImage` |
| `80728450` | `Capture_FlashCharge` | 152 | Dati: `bStartChargingStrobo` | `FlashChargeTimerStart`, `FlashCharge`, `GetSysChargingStrobo`, `IsFlashCharged`, `SetSysChargingStrobo` +3 | `AeHWWaitStroboCharge`, `TM_CheckStrobe`, `CaptureImageSingle` |
| `8072852c` | `SetAdvancedShotToShot` | 300 | Dati: `sSysSet`, `gModeStatus`, `sSensorConfig` | `GetCurrentModeStatus`, `GetSysShootMode`, `FD_FRStatus`, `I43_ConfigCapture`, `I43_SetParam` +1 | `PreviewDZoomOut`, `PreviewDZoomIn`, `TeleButtonPressedForCaptureMode`, `WideButtonPressedForCaptureMode`, `SetSysShootMode` +7 |
| `80728658` | `AFSoundnMark` | 1036 | Dati: `sKeyBuff`, `HceAuoLcdInit_SMD`, `gModeStatus` | `UI_Check_OTS_Enabled`, `OTS_GetStatus`, `FD_FRStatus`, `For_UI_FD_FRGetPersonNum`, `FD_Set_AFCompleted` +17 | `Adj_IRCheck_Capture`, `TM_MainFCTCaptureVideoClip`, `TM_CaptureImage`, `Adj_Af_Cmd_S2`, `Adj_Af_Cmd_FlickerTest` +4 |
| `80728a64` | `Sh1Press_Fun_Handling` | 8 | Vuota: non fa nulla | — | — |
| `80728a6c` | `HCE_StopRecordingVoiceMemo` | 68 | Testi: `ce+w` | `AudioComm_CtrlMicMute`, `StopVoiceMemo`, `I43_SetStatisticsPattern`, `I43_SetParam`, `AudioComm_CtrlMicPower` | `Capture_Shutter1` |
| `80728ab0` | `Capture_Shutter1_APart` | 564 | Testi: `[AE] Start`, `[AE] End`, `[Sh1_After] 1` +8. Dati: `gModeStatus` | `OTS_SetSh1Action`, `OIS_Shutter1Press_Preprocess`, `AwbSetPreviewLock`, `TimingMark`, `AeS1P1` +13 | `Capture_Shutter1`, `OTS_DoAction` |
| `80728ce4` | `Shutter1_Process` | 452 | Dati: `sKeyBuff`, `gModeStatus`, `bFlashChargingDone` +1 | `AeGetOutInfoAE_OUTINFO_FLON`, `Sh1ButtonReleasedForCaptureMode`, `AF_SetBtnEvent`, `SmartAuto_MacroDetection_Botton_Proc`, `GetSysFlashMode` +14 | `Capture_Shutter1NoCard`, `Capture_Shutter1` |
| `80728ea8` | `Capture_Shutter1NoCard` | 200 |  | `AF_GetMode`, `GetSysShootMode`, `GetHceStatus`, `AeGetOutInfoAE_OUTINFO_NIGHTF`, `I43_GetCaptureStatus` +7 | — |
| `80728f70` | `CaptureImageSingle` | 3036 | Testi: `<capture_sh2>17`, `<capture_sh2>18`, `<capture_sh2>19` +22. Dati: `gModeStatus`, `gSYSTEM`, `gbLoadDefect` +12 | `TimingMark`, `GetSysAutoRotate`, `AeGetOutInfoAE_OUTINFO_FLON`, `I43_SetParam`, `AeGetOutInfoAE_OUTINFO_NIGHTF` +53 | `CaptureImageMultiple`, `CaptureImage_Interface` |
| `80729b4c` | `CaptureImageMultiple` | 516 | Dati: `sSysSet`, `gSYSTEM` | `GetPicsLeft`, `M_DrawErrorMsg`, `GetTotalPicNum`, `HCE_SetDisplayMode`, `AeStoroboPreSet` +13 | `CaptureImage_Interface` |
| `80729d50` | `CaptureVideoClip_ZoomMute` | 140 | Dati: `gModeStatus` | `GetHceStatus`, `ConfigGet`, `AudioComm_CtrlMicMute`, `I43_SetParam` | `PreviewZoomOut`, `PreviewZoomIn` |
| `80729ddc` | `DrawMotionTimerIcon` | 96 | Dati: `bLCD_show` | `ui_osd_timer_state`, `UI_Draw_Capture`, `GetSysOSDInfo` | `MotionTimerIconHandler`, `CancelMotionCapture`, `CaptureImage_MotionTimer` |
| `80729e3c` | `MotionTimerIconHandler` | 24 | Breve; unica chiamata a `DrawMotionTimerIcon`. Dati: `icon_on.0` | `DrawMotionTimerIcon` | `TimerHandler` |
| `80729e54` | `CancelMotionCapture` | 112 | Testi: `ce+w`. Dati: `gMotionTimerCnt`, `gMotionDetectionActivated` | `I43_SetTimer`, `I43_SendHCEMessage`, `I43_SetStatisticsPattern`, `AeS1Rel`, `DrawMotionTimerIcon` +1 | `Btn_PowerButtonProcessKey`, `HCE_WaitForMsg`, `TimerHandler` |
| `80729ec4` | `CaptureImage_MotionTimer` | 1016 | Testi: `ce+w`. Dati: `gMotionDetectionActivated`, `gbMotionDetectWaitStat`, `motionTimerOnFlag` +1 | `Af_Control_Main`, `SetHceStatus`, `SetSystemTimer`, `I43_SetTimer`, `I43_SendHCEMessage` +16 | `Check_Sh1Press_Return_Condition` |
| `8072a2bc` | `StopVoiceMemo` | 96 |  | `I43_SetTimer`, `AuidoComm_RecordStop`, `SetHceStatus`, `HCE_WaitForMsg`, `HCE_WaitForCoachMode` | `HCE_StopRecordingVoiceMemo` |
| `8072a31c` | `WaitBKGStoreComplete` | 84 |  | `I43_GetCaptureStatus`, `HCE_WaitForMsg` | `TM_CaptureImage`, `CaptureImageContinuous`, `VoiceMemo`, `HCE_PowerOff`, `CaptureDestructor` |
| `8072a370` | `VoiceMemo` | 552 | Dati: `gCoachMode`, `sSysSet`, `gExError` +1 | `I43_SetStatisticsPattern`, `DEBUG_SLEEP`, `OSDDrawTargetBox`, `FrontLCD_SetFrontLCD_VideoOut_VoiceMemo…`, `SetHceStatus` +20 | `Capture_Shutter2` |
| `8072a598` | `Check_DramStatus` | 52 |  | `I43_GetCaptureStatus` | — |
| `8072a5cc` | `Check_FullError` | 188 | Dati: `gModeStatus`, `sSysSet`, `gCurrentError` | `GetCurrentModeStatus`, `GetPicsLeft`, `ClearAllError` | `Capture_CheckError` |
| `8072a688` | `Capture_CheckError` | 320 | Dati: `sSMediaStatus`, `sSysSet`, `gCurrentError` +1 | `Card_CheckLock`, `ClearAllError`, `GetCurrentModeStatus`, `GetSysVoiceMemo`, `Check_FullError` +1 | `Check_Sh1Press_Return_Condition`, `Sh1ButtonPressedForVoiceMode`, `Capture_Shutter1`, `HCE_OnVoiceRECProcessKeys` |
| `8072a7c8` | `Capture_Shutter1` | 224 | Testi: `[Sh1_After] 8` | `GetIsMounted`, `FD_FRStatus`, `GetHceStatus`, `Capture_CheckError`, `Capture_Shutter1_APart` +7 | `HceMain`, `SD_CaptureHandling`, `CommonProcessForPressedShutter1`, `CaptureImage_MotionTimer` |
| `8072a8a8` | `ImageSettingForMotionCapture` | 236 | Dati: `motioncap.0`, `sSysSet` | `SetNail`, `Set_MakeNote_Size`, `I43_ConfigCapture`, `I43_SetParam` | `CaptureImage_Interface` |
| `8072a994` | `CaptureImage_Interface` | 732 | Testi: `<capture_sh2>14`, `<capture_sh2>15`, `<capture_sh2>16` +1 | `TimingMark`, `AeS1_NO_CHANGE_IRISDEFINED`, `FD_FRStatus`, `GetSysShootMode`, `BD_Get_Blink_Result` +35 | `CaptureImage` |
| `8072ac70` | `SelfTimer_Common_Process` | 308 | Dati: `sSysSet` | `SetSysIsSelfTimerOutOK`, `I43_SetTimer`, `GetSysIsSelfTimerOutOK`, `GetHceStatus`, `GetIsChangeMode` +8 | `SelfTimer_Process` |
| `8072ada4` | `SelfTimer_Process` | 488 | Testi: `<capture_sh2>6.2 error`. Dati: `bLCD_show`, `gModeStatus` | `GetSysShootMode`, `GetSysSelfTimer`, `SetSysSelfTimer`, `TimingMark`, `SetHceStatus` +13 | `CaptureVideoClip`, `Capture_Shutter2` |
| `8072af8c` | `Capture_Shutter2` | 1604 | Testi: `<capture_sh2>1`, `<capture_sh2>2`, `<capture_sh2>3` +14. Dati: `gExError`, `gModeStatus`, `gMotionTimerCnt` +6 | `TimingMark`, `FD_SelfShotTimer`, `SetSystemTimer`, `PlaySound_ShutterOnCapture`, `OSDShowHandOff` +40 | `HceMain`, `SD_CaptureHandling`, `Sh2ButtonPressedForCaptureMode`, `CaptureImage_MotionTimer` |
| `8072b5d0` | `HCE_PrimOnTimer` | 56 | Dati: `gModeStatus` | `TimerHandler`, `HCE_Call` | `HceMain` |
| `8072b608` | `HCE_SecOnTimer` | 56 | Dati: `gModeStatus` | `TimerHandler`, `HCE_Call` | `HCE_WaitForMsg` |
| `8072b640` | `NFS_Handler` | 8 | Vuota: non fa nulla | — | `HceMain` |
| `8072b648` | `Hce_OnMotionCapJpegQueued` | 624 | Dati: `sActionButtons`, `motion_count.0`, `first.2` +1 | `Get_TestProc_Capture_Enable`, `HCE_SetDisplayMode`, `I43_SetStatisticsPattern`, `I43_SendHCEMessage`, `OsThreadSleepMS` +4 | `HceMain`, `HCE_WaitForMsg` |
| `8072b8b8` | `Hce_OnMSMediaEjected` | 220 | Testi: `TRANSFER COMPLETES`. Dati: `sSysSet`, `gTestInfo`, `gUseOneCard` | `Display_LCDOn`, `OsThreadSleepMS`, `HCE_SetDisplayMode`, `PwmTimerLedEnable`, `TM_DrawMessage` +5 | `HceMain`, `HCE_WaitForMsg` |
| `8072b994` | `stop_wav_recording` | 96 |  | `GetHceStatus`, `I43_SetTimer`, `AudioComm_CtrlMicMute`, `AuidoComm_RecordStop`, `AudioComm_CtrlMicPower` +1 | `HCE_OnHmNotEnoughFlashMemory` |
| `8072b9f4` | `HCE_OnHmNotEnoughFlashMemory` | 268 | Dati: `gModeStatus`, `gExError` | `stop_wav_recording`, `GetHceStatus`, `SetHceStatus`, `I43_SetTimer`, `I43_SetStatisticsPattern` +5 | `HceMain`, `HCE_WaitForMsg` |
| `8072bb00` | `FR_Playback_Start` | 84 |  | `Card_GetExistence`, `GetTotalPicNum`, `FR_GetStatus`, `For_UI_FR_init_uninit_Control` | `HCE_PlaybackConstructor` |
| `8072bb54` | `FR_Playback_End` | 48 |  | `FR_GetStatus`, `For_UI_FR_init_uninit_Control` | `Prepare_Mode_Change` |
| `8072bb84` | `FR_DB_Refresh` | 40 | Breve; unica chiamata a `For_UI_FR_Get_Person_List`. Dati: `IsFRDB_refreshed` | `For_UI_FR_Get_Person_List` | `FR_DBRefreshThread`, `Prepare_Mode_Change` |
| `8072bbac` | `FR_DCM_DeletePhoto` | 12 | Breve; unica chiamata a `For_UI_FR_DCM_DeletePhoto` | `For_UI_FR_DCM_DeletePhoto` | `delete_single`, `Delete_AllImage` |
| `8072bbb8` | `FR_DCM_GetRecordNum` | 104 | Dati: `frFaceInfo` | `I43_GetDCFInfo`, `For_UI_Get_PersonIndex_OfPhoto` | `OSD_Get_Data_DCM_Current_Record` |
| `8072bc20` | `FR_DCM_GetRecordNum_withImageIndex` | 36 | Breve; unica chiamata a `For_UI_Get_PersonIndex_OfBrowsingIndex` | `For_UI_Get_PersonIndex_OfBrowsingIndex` | `osd_dcm_processkey_thread`, `FR_DCM_draw_bar` |
| `8072bc44` | `FR_DCM_GetFRImageNum` | 104 | Dati: `frFaceInfo` | `I43_GetDCFInfo`, `For_UI_Get_BrowsingIndex_OfPhoto` | `ViewImage_Get_CurImage` |
| `8072bcac` | `FR_DCM_GetFirstFRImageNum` | 44 | Breve; unica chiamata a `For_UI_Get_StartBrowsingIndex_OfPerson` | `For_UI_Get_StartBrowsingIndex_OfPerson` | `osd_dcm_processkey_thread` |
| `8072bcd8` | `FR_DCM_GetTotolFRRecordNum` | 36 | Breve; unica chiamata a `For_UI_FR_Get_Person_List`. Dati: `frFaceInfo` | `For_UI_FR_Get_Person_List` | `osd_dcm_processkey_thread`, `FR_DCM_draw_bar`, `ViewImage_SelectGroup`, `Exception_PB_Sound` |
| `8072bcfc` | `FR_DCM_GetTotolFRImageNum` | 44 | Breve; unica chiamata a `For_UI_Get_TotalPhotos` | `For_UI_Get_TotalPhotos` | `Category_Process`, `ViewImage_Get_TotalNum`, `ImageDelete_Single_Yes`, `ImageDelete_Multiple_Yes`, `init_memory` +4 |
| `8072bd28` | `FR_DCM_GetFileID` | 60 |  | `For_UI_Get_PhotoIndex_OfBrowsing`, `dcm_get_index` | `ViewImage_DrawScreen`, `ViewImage_Get_CurImageInfo`, `init_memory`, `set_all` |
| `8072bd64` | `FR_ReadExifInfo` | 240 | Dati: `gMakerNoteEntry` | `I43_SetMemLocationPtr`, `I43_GetImageEXIF`, `MakerNote_Read` | `FR_DCM_IsOnTheFR` |
| `8072be54` | `FR_DCM_IsOnTheFR` | 152 | Dati: `IsFRDB_refreshed` | `FR_GetStatus`, `FR_ReadExifInfo`, `I43_GetDCFInfo`, `For_UI_Get_BrowsingIndex_OfPhoto` | `delete_single`, `Delete_AllImage`, `Delete_All_Select`, `FR_IsRegisterButtonEnable`, `MakerNote_Get_EXIF` |
| `8072beec` | `FR_UpdateExifInfo` | 224 |  | `I43_SetMemLocationPtr`, `I43_GetImageEXIF`, `MakerNote_Update`, `I43_UpdateImageEXIF` | `FR_UpdateExifInfo_DCFBlock` |
| `8072bfcc` | `FR_UpdateExifInfo_DCFBlock` | 176 |  | `I43_SetCurrentImage`, `I43_GetDCFInfo`, `FR_UpdateExifInfo` | `Restoration` |
| `8072c07c` | `FR_DCM_GetFRImageExistence` | 68 |  | `FR_GetStatus`, `FR_DCM_GetTotolFRImageNum` | `OSD_Get_Data_FR_State` |
| `8072c0c0` | `Edit_FunnyFace_Select_Face` | 724 | Dati: `gFileInfo`, `FR_X`, `FR_Y` +2 | `Image_Vertical_Display`, `For_UI_FE_FaceInfo`, `For_UI_Set_SelectFace`, `For_UI_FE_DrawWindow`, `ImageEdit_Show` | in tabella: `PBProcessHandlerFunction` |
| `8072c394` | `Edit_FunnyFace_Find_Face` | 80 | Dati: `FunnyFace_SelectedNum`, `FunnyFace_SelectedArray`, `FunnyFace_SelectedState` | `FR_FUN_Init` | in tabella: `PBProcessHandlerFunction` |
| `8072c3e4` | `FunnyFace_GetFaceCount` | 32 | Breve; unica chiamata a `For_UI_FE_FaceInfo` | `For_UI_FE_FaceInfo` | `FunnyFace_GetFaceExistence`, `ui_pb_edit_funny_face` |
| `8072c404` | `FunnyFace_GetFaceExistence` | 192 | Dati: `gCurrentImage` | `FunnyFace_GetFaceCount`, `FaceRetouch_Init`, `I43_SetMemLocationPtr`, `I43_GetImageEXIF`, `RedEye_Fix_Init` | `ui_pb_edit_state_second`, `ui_pb_edit_funny_face` |
| `8072c4c4` | `frList_GetListExistence` | 44 |  | `FR_GetStatus`, `For_UI_Get_FaceNum_WithoutEngine` | `OSD_Get_Data_FR_List_Enable` |
| `8072c4f0` | `frList_GetAutoClusteringState` | 12 | Restituisce `AutoClustering` | — | `OSD_Get_Data_FR_List_Autoclust` |
| `8072c4fc` | `frList_GetListNum` | 12 | Restituisce `FR_list_total_image` | — | `rearrange_ListInfo2OSD`, `Get_ListInfo`, `rankChange_ListInfo`, `UI_Get_ListInfo` |
| `8072c508` | `frList_GetTotalPage` | 12 | Restituisce `FR_list_total_page` | — | `OSD_Get_Data_FR_List_TotalPage`, `UI_PB_FR_LIST_EDIT_Handler` |
| `8072c514` | `frList_GetCurrPage` | 12 | Restituisce `FR_list_current_page` | — | `rearrange_ListInfo2OSD`, `OSD_Get_Data_FR_List_CurPage`, `process_fr_sub_edit_rank_release_operat…`, `process_fr_sub_edit_delete_release_oper…`, `UI_PB_FR_LIST_EDIT_RANK_Handler` +1 |
| `8072c520` | `clear_ListCHECKInfo` | 40 | Dati: `ListCHECKInfo`, `IsFRDB_refreshed` | — | `rankChange_ListInfo`, `process_frlist_popup_operation`, `process_fr_sub_edit_rank_release_operat…`, `process_fr_main_edit_release_operation`, `UI_PB_FR_LIST_EDIT_Handler` +4 |
| `8072c548` | `clear_ListInfo2OSD` | 36 | Dati: `ListInfo2OSD` | — | `rearrange_ListInfo2OSD` |
| `8072c56c` | `rearrange_ListInfo2OSD` | 244 | Dati: `ListCHECKInfo`, `ListInfo2OSD` | `clear_ListInfo2OSD`, `frList_GetCurrPage`, `frList_GetListNum`, `For_UI_Get_SpecialList` | `process_frlist_popup_operation`, `process_fr_sub_edit_rank_release_operat…`, `process_fr_sub_edit_delete_release_oper…`, `process_fr_main_edit_release_operation`, `UI_PB_FR_LIST_EDIT_Handler` +5 |
| `8072c660` | `Get_ListInfo` | 96 | Dati: `ListInfo2OSD` | `frList_GetListNum` | `process_fr_sub_edit_delete_release_oper…`, `UI_PB_FR_LIST_EDIT_DELETE_Handler` |
| `8072c6c0` | `rankChange_ListInfo` | 200 | Dati: `ListCHECKInfo` | `frList_GetListNum`, `clear_ListCHECKInfo` | `process_fr_sub_edit_rank_release_operat…`, `UI_PB_FR_LIST_EDIT_RANK_Handler` |
| `8072c788` | `UI_Get_ListInfo` | 48 |  | `frList_GetListNum` | — |
| `8072c7b8` | `FR_List_draw` | 540 | Dati: `AutoClustering`, `islistmodify`, `FR_list_current_page` +4 | `For_UI_Get_SpecialList`, `IsTVConnected`, `DirectDrawYuvBuffer`, `I43_DisplayWindow`, `ConfigGet` | `FR_List_start`, `FR_List_autoclustering_on_off`, `FR_List_rank`, `FR_List_delete`, `FR_List_page_up_down` +2 |
| `8072c9d4` | `FR_List_start` | 176 | Dati: `tv_offset_v`, `AutoClustering`, `FR_list_current_page` | `I43_SetMode`, `HCE_WaitForCoachMode`, `IsTVConnected`, `I43_SetParam`, `For_UI_FR_Get_Person_List` +1 | in tabella: `PBProcessHandlerFunction` |
| `8072ca84` | `FR_List_back_to_pb` | 16 | Breve; unica chiamata a `FromWhereToPB`. Dati: `uwFromWhereToPB` | `FromWhereToPB` | in tabella: `FrEDITProcessHandlerFunction` |
| `8072ca94` | `fr_draw_black_image` | 132 | Dati: `tv_offset_v` | `I43_SetGDA`, `I43_DrawShape` | `FR_List_autoclustering_on_off`, `FR_List_rank`, `FR_List_delete`, `FR_List_page_up_down`, `FR_List_modify` |
| `8072cb18` | `FR_List_autoclustering_on_off` | 112 | Dati: `AutoClustering`, `FR_list_current_page` | `fr_draw_black_image`, `FR_List_draw` | in tabella: `FrEDITProcessHandlerFunction` |
| `8072cb88` | `FR_List_rank` | 208 | Dati: `FR_list_total_image`, `ListCHECKInfo`, `FR_list_current_page` | `FR_List_draw`, `For_UI_Modify_Priority`, `fr_draw_black_image` | in tabella: `FrEDITProcessHandlerFunction` |
| `8072cc58` | `FR_List_delete` | 156 | Dati: `FR_list_total_image`, `ListCHECKInfo`, `FR_list_current_page` | `For_UI_Delete_SpecialFace`, `For_UI_FR_Get_Person_List`, `fr_draw_black_image`, `FR_List_draw` | in tabella: `FrEDITProcessHandlerFunction` |
| `8072ccf4` | `FR_List_page_up_down` | 180 | Dati: `FR_list_current_page`, `FR_list_total_page` | `fr_draw_black_image`, `FR_List_draw` | in tabella: `FrEDITProcessHandlerFunction` |
| `8072cda8` | `FR_List_modify` | 228 | Dati: `islistmodify`, `FR_list_current_page`, `AutoClustering` | `fr_draw_black_image`, `FR_List_draw`, `For_UI_Modify_Prioirty_Ok`, `For_UI_FR_Get_Person_List`, `For_UI_Get_SpecialList` +1 | in tabella: `FrEDITProcessHandlerFunction` |
| `8072ce8c` | `OTS_GetStatus` | 12 | Restituisce `gOTS+0x2` | — | `Check_Sh1Press_Return_Condition`, `AFSoundnMark`, `is_not_s1_exception`, `is_not_s2_exception`, `OTS_ControlThread` +4 |
| `8072ce98` | `OTS_GetSh1Action` | 12 | Restituisce `gSh1Action` | — | `is_not_s1_exception`, `OTS_ControlThread` |
| `8072cea4` | `is_not_s1_exception` | 184 | Dati: `gCoachMode` | `OTS_GetStatus`, `GetHceStatus`, `AF_GetZoomStatus`, `UI_Get_Button_Draw_Status`, `OTS_GetSh1Action` +3 | — |
| `8072cf5c` | `is_not_s2_exception` | 36 | Breve; unica chiamata a `OTS_GetStatus` | `OTS_GetStatus` | — |
| `8072cf80` | `OTS_GetThrStat` | 12 | Restituisce `gOTS+0x6` | — | `OTS_DoAction`, `OTS_MainHandler` |
| `8072cf8c` | `OTS_SetStatus` | 12 | Imposta `gOTS+0x2` | — | `Init_HceProc`, `CaptureImageSingle`, `OTS_DoAction`, `OTS_ControlThread`, `OTS_MainHandler` +1 |
| `8072cf98` | `OTS_GetReactThrStat` | 12 | Restituisce `gOTS+0x8` | — | — |
| `8072cfa4` | `OTS_SetThrStat` | 12 | Imposta `gOTS+0x6` | — | `OTS_ControlThread` |
| `8072cfb0` | `OTS_SetReactThrStat` | 12 | Imposta `gOTS+0x8` | — | — |
| `8072cfbc` | `OTS_GetOtsUnintEnabled` | 12 | Restituisce `gOTS+0xc` | — | `OTS_MainHandler` |
| `8072cfc8` | `OTS_SetOtsUnintEnabled` | 12 | Imposta `gOTS+0xc` | — | `Init_HceProc` |
| `8072cfd4` | `OTS_GetOtsLockEnabled` | 12 | Restituisce `gOTS+0xd` | — | `Af_Get_SysInfo`, `OTS_ControlThread`, `OTS_UI_Draw` |
| `8072cfe0` | `OTS_SetOtsLockEnabled` | 12 | Imposta `gOTS+0xd` | — | `CaptureImageSingle`, `OTS_ControlThread`, `OTS_MainHandler`, `HCE_ChangeHCEMode` |
| `8072cfec` | `OTS_SetSh1Action` | 12 | Imposta `gSh1Action` | — | `CommonProcessForReleasedShutter1`, `Capture_Shutter1_APart` |
| `8072cff8` | `OTS_DoAction` | 288 | Dati: `gOtsActionBlocked` | `SetHceStatus`, `AeS1Rel`, `M_DrawErrorMsg`, `OSDShowHandOff`, `I43_SendHCEMessage` +6 | `HCE_OnUserMsg` |
| `8072d118` | `OTS_GetInitPostion` | 44 | Dati: `gOTS_Touch_Info` | — | `OTS_MainHandler`, `ui_osd_focus_window_draw_sw`, `OTS_UI_Draw_BG`, `ui_osd_one_touch_shooting`, `OTS_UI_Draw` |
| `8072d144` | `OTS_SetInitPostion` | 20 | Dati: `gOTS_Touch_Info` | — | `Init_HceProc`, `CaptureImageSingle`, `OTS_ControlThread`, `OTS_MainHandler`, `HCE_ChangeHCEMode` |
| `8072d158` | `OTS_SetCountMode` | 12 | Imposta `gOTS+0xa` | — | `Init_HceProc`, `OTS_MainHandler` |
| `8072d164` | `OTS_GetCountMode` | 12 | Restituisce `gOTS+0xa` | — | `OTS_ReachTriggerCount`, `OTS_ControlThread` |
| `8072d170` | `OTS_ReachTriggerCount` | 156 | Dati: `gOTS_TicCount` | `OTS_GetCountMode`, `OTS_IsTouchPrevPostion`, `OTS_IsTouchInsideFDBox` | `OTS_ControlThread` |
| `8072d20c` | `OTS_Get_AFState` | 84 |  | `AeGetOutInfoAE_OUTINFO_SH1FLAG`, `Af_Get_OutInfo` | `OTS_PlayAFSound`, `ui_osd_one_touch_shooting` |
| `8072d260` | `OTS_AFSound` | 120 | Dati: `bAfSoundStarted` | `ConfigGet`, `AudioComm_SoundOn`, `AudioComm_DirectPlayWav`, `HCE_WaitForMsg` | `OTS_PlayAFSound` |
| `8072d2d8` | `OTS_PlayAFSound` | 136 | Dati: `sKeyBuff` | `ConfigGet`, `GetIsSoundFinished`, `OTS_Get_AFState`, `OTS_AFSound` | `AFSoundnMark` |
| `8072d360` | `OTS_GetTouchType` | 76 |  | `TSP_GetToUI` | `is_first_click`, `OTS_ControlThread`, `OTS_MainHandler` |
| `8072d3ac` | `is_first_click` | 36 | Breve; unica chiamata a `OTS_GetTouchType` | `OTS_GetTouchType` | — |
| `8072d3d0` | `OTS_ControlThread` | 796 | Dati: `gOTS_Touch_Info`, `gSYSTEM`, `gCoachMode` +1 | `TSP_ThreadPause`, `OTS_SetThrStat`, `OTS_SetStatus`, `UI_Check_OTS_Enabled`, `OTS_IsTouchInsideOTSArea` +21 | via puntatore: `OTS_MainHandler` |
| `8072d6ec` | `OTS_MainHandler` | 784 | Testi: `OTS_ControlThread`. Dati: `gModeStatus`, `ots_fd_reactivate.0`, `gOTS_TicCount` | `OTS_GetOtsUnintEnabled`, `OTS_GetThrStat`, `OTS_IsTouchInsideOTSArea`, `OTS_GetStatus`, `I43_SendHCEMessage` +15 | `HceViewYUVManipulation` |
| `8072d9fc` | `HCE_Call` | 24 | Chiama tramite puntatore | — | `HCE_PrimOnTimer`, `HCE_SecOnTimer`, `HCE_PrimOnButtonNotification`, `HCE_SecOnButtonNotification`, `HCE_ChangeHCEMode` +3 |
| `8072da14` | `HCE_Call1` | 28 | Chiama tramite puntatore | — | — |
| `8072da30` | `HCE_Call2` | 36 | Chiama tramite puntatore | — | — |
| `8072da54` | `I43_WaitForHceMsg` | 48 | Breve; unica chiamata a `HostGetMessage` | `HostGetMessage` | `FuncAf_Drv_MoveZoomStep_STS`, `Adj_OIS` |
| `8072da84` | `I43_SendMessage` | 16 | Breve; unica chiamata a `I43_SendHCEMessage` | `I43_SendHCEMessage` | `AfZoomDrv_SetZoomBrakePos`, `AfZoomDrv_WaitZoomRelease_STS`, `CHK_Zoom_Error`, `Zoom_Tracking_DRV` |
| `8072da94` | `SetDisplayOn` | 248 | Dati: `bOnLCD`, `sSysSet`, `bTestCheckNoise_GeneralPowerOff` | `HCE_SetDisplayMode`, `GetHceStatus`, `Display_LCDOn`, `OsThreadSleepMS`, `Display_LCDOff` | `HCE_PCDestructor`, `ConnectComputer`, `HCE_PCConstructor`, `HCE_PlaybackConstructor`, `PM_Lcd` +5 |

## Modi di scatto

259 funzioni, da `807379f4` a `8073f260`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807379f4` | `WaitMsgDelay` | 108 |  | `I43_SendHCEMessage`, `OsThreadSleepMS`, `HCE_WaitForMsg` | `AeHWWait`, `TM_CaptureImage`, `TM_UserDelay` |
| `80737a60` | `HCE_WaitForTimerMsg` | 72 | Dati: `uwCurrTimerId` | `HCE_WaitForMsg` | `AfLensDrv_MF_Interface`, `TM_CaptureImage`, `CaptureVideoClip`, `Capture_FlashCharge`, `Shutter1_Process` |
| `80737aa8` | `HCE_WaitForUserMsg` | 120 | Dati: `gSYSTEM` | `HCE_WaitForMsg`, `I43_SendHCEMessage` | `Zoom_Backlash_STS`, `AfLensDrv_LensClose_STS`, `CaptureImage_MotionTimer` |
| `80737b20` | `HCE_WaitForCustomMsg` | 176 | Dati: `gSYSTEM` | `HCE_WaitForMsg`, `I43_SendHCEMessage` | — |
| `80737bd0` | `HCE_WaitForCoachMode` | 72 | Dati: `gCoachMode` | `HCE_WaitForMsg` | `HceMain`, `AeHWWaitForCameraMode`, `AwbReturnViewMode`, `AwbCwbCapturemode`, `PictCardCheck` +48 |
| `80737c18` | `HCE_CheckCoachMode` | 44 | Dati: `gCoachMode` | `HCE_WaitForCoachMode` | `TM_CheckStrobe`, `CaptureImageContinuous`, `CaptureImage1ofAEB`, `CaptureImageSingle`, `HCE_OnUserMsg` |
| `80737c44` | `HceModeInit` | 96 | Dati: `sSysSet`, `asHCEModes`, `gModeStatus` | `SetIsChangeMode`, `SetIsPowerOff`, `ConfigGet`, `ConfigRuntimeChange` | `Init_HmCreate` |
| `80737ca4` | `InitBootupMode` | 80 | Dati: `asHCEModes`, `sSysSet` | — | `HCE_ChangeHCEMode4Bootup` |
| `80737cf4` | `HCE_SetVirtualHCEMode` | 268 | Testi: `mode index error!!- %d`. Dati: `gModeStatus`, `sSysSet`, `wPictbridge` +1 | `ResetButtonBuff`, `fprintf` | `HceMain`, `ConnectComputer`, `HCE_PCConstructor`, `DCM_Control_Error`, `ViewImage_Touch` +88 |
| `80737e00` | `SetBootupMode` | 48 | Dati: `gModeStatus` | `ConfigSet` | `HCE_ChangeHCEMode`, `CompleteBootup` |
| `80737e30` | `PowerOffCoach` | 584 | Testi: `>>power off1`. Dati: `gTestInfo`, `gModeStatus`, `sKeyBuff` +5 | `SetCurrentModeStatus`, `DebugCheckPwrOff`, `Printf_FB`, `Get_LogFile_Write_Flag`, `FunctionLEDOn` +18 | `OIS_DownloadFW`, `ConnectComputer`, `HCE_PCConstructor`, `TM_Optional_PowerOFF`, `Init_HceProc` +12 |
| `80738078` | `HCE_CtrlModeChangeInMenu` | 52 | Dati: `sSysSet` | `HCE_CtrlOsdInfo` | — |
| `807380ac` | `GetNextMode` | 36 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | — |
| `807380d0` | `GetNextCaptureMode` | 36 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | `Btn_PlayButtonProcessKey`, `Btn_Sh1OnPlaybackMode`, `Sh1ProcessChangeMode` |
| `807380f4` | `HCE_ChangeHCEMode` | 1268 | Cambia modo della macchina. Testi: `wait osd loading`. Dati: `sCurrButtons`, `gModeStatus`, `gSYSTEM` +4 | `GetPreviousModeStatus`, `GetCurrentModeStatus`, `GetNextModeStatus`, `LogFile_Type_Mode`, `Flash_StopCharging` +24 | `HceMain`, `Cmd_ModeChange`, `TM_MainFCTSelectTV`, `TM_MainFCTCaptureVideoClip` |
| `807385e8` | `CompleteBootup` | 216 | Dati: `S_info`, `gSYSTEM`, `gLogHeader` +2 | `ConfigGet`, `IsTVConnected`, `HCE_SetDisplayMode`, `SetHceStatus`, `GetCurrentModeStatus` +3 | `HCE_ChangeHCEMode4Bootup` |
| `807386c0` | `HCE_PowerOff` | 1664 | Spegne; con grandangolo e mezzo scatto premuti **azzera impostazioni e memoria interna**. Dati: `gTestInfo`, `gModeStatus`, `sSysSet` +12 | `FunctionLEDOn`, `SetCurrentModeStatus`, `GetCurrentModeStatus`, `IsSh1ButtonPressed`, `IsWideButtonPressed` +43 | `OIS_ReturntoCenter_2`, `HceMain`, `SeqforFlashTable`, `ProcessPowerBtnForUsbMode`, `CheckPowerOff` +30 |
| `80738d40` | `HCE_ChangeHCEMode4Bootup` | 2872 | Testi: `Front Display is currently`, `in demonstration mode.`, `' To exit : Shutter button` +1. Dati: `sSysSet`, `S_info`, `gModeStatus` +16 | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `S_SetBootEvent`, `InitBootupMode`, `HCE_Call` +77 | `HceMain` |
| `80739878` | `HCE_BeautyShotInit` | 88 | Dati: `first_check_pb_booted.0` | `GetCurrentModeStatus`, `LoadSystemSet`, `I43_GetParam` | in tabella: `asHCEModes` |
| `807398d0` | `HCE_BeautyShotConstructor` | 64 | Dati: `sSensorConfig`, `sSysSet` | `AeSetSystemSceneMode`, `ConfigGet`, `CaptureConstructor` | in tabella: `asHCEModes` |
| `80739910` | `HCE_BeautyShotDestructor` | 8 | Breve; unica chiamata a `CaptureDestructor` | `CaptureDestructor` | in tabella: `asHCEModes` |
| `80739918` | `HCE_OnBeautyShotProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psBeautyShotPrimLoop` |
| `80739920` | `HCE_OnBeautyShotSecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psBeautyShotSecLoop` |
| `80739928` | `HCE_PrimOnBeautyShotTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psBeautyShotPrimLoop` |
| `80739930` | `HCE_SecOnBeautyShotTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psBeautyShotSecLoop` |
| `80739938` | `CheckZoomStep4SuperMacro` | 252 | Dati: `sSysSet`, `gModeStatus`, `gZoomStatus` +1 | `Af_Control_Main`, `SensorConfigView`, `SensorConfigCapture` | `CaptureConstructor`, `AviCaptureConstructor` |
| `80739a34` | `CaptureConstructor` | 1352 | Dati: `gMenuOnScreen`, `gFuncOnScreen`, `gSYSTEM` +13 | `I43_SetParam`, `GetCurrentModeStatus`, `SetCaptureMode`, `ConfigButtonRepeatDelay`, `Init_CheckBattLv` +43 | `HCE_TestConstructor`, `HCE_BeautyShotConstructor`, `HCE_EasyConstructor`, `HCE_GuideConstructor`, `HCE_ProgramConstructor` +18 |
| `80739f7c` | `CaptureDestructor` | 884 | Testi: `[CaptureDestructor] start`, `<CaptureDestructor> 1`, `<CaptureDestructor> 2` +6. Dati: `gModeStatus`, `ubShakeExpVar`, `voiceOnFlag` +6 | `TimingMark`, `OBJTracking_GetStatus`, `Sh1ButtonReleasedForCaptureMode`, `GetHceStatus`, `WaitBKGStoreComplete` +17 | `HCE_BeautyShotDestructor`, `HCE_EasyDestructor`, `HCE_GuideDestructor`, `HCE_ProgramDestructor`, `HCE_ManualDestructor` +17 |
| `8073a2f0` | `AviCaptureDestructor` | 348 | Dati: `gMenuOnScreen`, `gModeStatus`, `gFullMode` +1 | `GetHceStatus`, `HCE_ClearAllMenus`, `CaptureVideoClip`, `SetSysVoiceMemo`, `I43_ConfigCapture` +4 | `HCE_VideoClipDestructor` |
| `8073a44c` | `ConfigMJPEGCapture` | 264 | Dati: `sSysSet` | `I43_SetImageSize`, `I43_SetCompressionRatio`, `I43_ConfigCapture`, `I43_SetParamLong`, `ReCalcVideoTime` | — |
| `8073a554` | `ConfigMPEGCapture` | 620 | Testi: `ZORAN`, `udta`, `vndrZORAN`. Dati: `uiCalibrationVideo`, `uiCalibrationAudio` | `I43_ConfigCapture`, `I43_ConfigMovie`, `DirectEnableMic`, `I43_SetParam`, `I43_ConfigCaptureEx` +4 | `SetVideoSize`, `SetFrameRate`, `SetStabilizer`, `AviCaptureConstructor` |
| `8073a7c0` | `AviCaptureConstructor` | 1144 | Dati: `gSYSTEM`, `gMenuOnScreen`, `gFuncOnScreen` +10 | `GetCurrentModeStatus`, `SetCaptureMode`, `ConfigButtonRepeatDelay`, `Init_CheckBattLv`, `SetCoachMode` +29 | `HCE_VideoClipConstructor` |
| `8073ac38` | `GetOISStatus` | 180 | Dati: `sSysSet`, `gModeStatus` | `GetSysIsOISEnable`, `GetSysSelfTimer`, `ConfigGet` | `LoadSystemSet` |
| `8073acec` | `LoadSystemSet` | 5792 | Dati: `gSYSTEM`, `gModeStatus`, `sSysSet` +3 | `GetPreviousModeStatus`, `SetSysVoiceMemo`, `Set_Define_Cap_Resolution`, `FD_SetMode`, `FD_FRStatus` +20 | `HCE_ChangeHCEMode4Bootup`, `HCE_BeautyShotInit`, `HCE_EasyInit`, `HCE_GuideInit`, `HCE_ProgramInit` +19 |
| `8073c38c` | `HCE_EasyInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in tabella: `asHCEModes` |
| `8073c3ac` | `HCE_EasyConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | in tabella: `asHCEModes` |
| `8073c3c8` | `HCE_EasyDestructor` | 8 | Breve; unica chiamata a `CaptureDestructor` | `CaptureDestructor` | in tabella: `asHCEModes` |
| `8073c3d0` | `Escape_1cut_ModeChange` | 8 | Vuota: non fa nulla | — | — |
| `8073c3d8` | `HCE_OnEasyProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psEasyPrimLoop` |
| `8073c3e0` | `HCE_OnEasySecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psEasySecLoop` |
| `8073c3e8` | `HCE_PrimOnEasyTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psEasyPrimLoop` |
| `8073c3f0` | `HCE_SecOnEasyTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psEasySecLoop` |
| `8073c3f8` | `HCE_FunInit` | 8 | Vuota: non fa nulla | — | — |
| `8073c400` | `HCE_FunConstructor` | 8 | Vuota: non fa nulla | — | — |
| `8073c408` | `HCE_FunDestructor` | 8 | Vuota: non fa nulla | — | — |
| `8073c410` | `HCE_OnFunProcessKeys` | 8 | Vuota: non fa nulla | — | in tabella: `psFunPrimLoop` |
| `8073c418` | `HCE_OnFunSecondaryKeys` | 8 | Vuota: non fa nulla | — | in tabella: `psFunSecLoop` |
| `8073c420` | `HCE_PrimOnFunTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psFunPrimLoop` |
| `8073c428` | `HCE_SecOnFunTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psFunSecLoop` |
| `8073c430` | `HCE_GuideInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in tabella: `asHCEModes` |
| `8073c450` | `HCE_GuideConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | in tabella: `asHCEModes` |
| `8073c46c` | `HCE_GuideDestructor` | 8 | Breve; unica chiamata a `CaptureDestructor` | `CaptureDestructor` | in tabella: `asHCEModes` |
| `8073c474` | `HCE_OnGuideProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psGuidePrimLoop` |
| `8073c47c` | `HCE_OnGuideSecondaryKeys` | 8 | Vuota: non fa nulla | — | in tabella: `psGuideSecLoop` |
| `8073c484` | `HCE_PrimOnGuideTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psGuidePrimLoop` |
| `8073c48c` | `HCE_SecOnGuideTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psGuideSecLoop` |
| `8073c494` | `HCE_ProgramInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in tabella: `asHCEModes` |
| `8073c4b4` | `HCE_ProgramConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | in tabella: `asHCEModes` |
| `8073c4d0` | `HCE_ProgramDestructor` | 36 | Breve; unica chiamata a `CaptureDestructor`. Dati: `bMDdelayNeeded` | `CaptureDestructor` | in tabella: `asHCEModes` |
| `8073c4f4` | `HCE_OnProgramSecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psProgramSecLoop` |
| `8073c4fc` | `HCE_PrimOnProgramTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psProgramPrimLoop` |
| `8073c504` | `HCE_SecOnProgramTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psProgramSecLoop` |
| `8073c50c` | `HCE_OnProgramProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psProgramPrimLoop` |
| `8073c514` | `HCE_ManualInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | — |
| `8073c534` | `HCE_ManualConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | — |
| `8073c550` | `HCE_ManualDestructor` | 36 | Breve; unica chiamata a `CaptureDestructor`. Dati: `bMDdelayNeeded` | `CaptureDestructor` | — |
| `8073c574` | `HCE_OnManualSecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psManualSecLoop` |
| `8073c57c` | `HCE_PrimOnManualTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psManualPrimLoop` |
| `8073c584` | `HCE_SecOnManualTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psManualSecLoop` |
| `8073c58c` | `HCE_OnManualProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psManualPrimLoop` |
| `8073c594` | `HCE_BacklightInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in tabella: `asHCEModes` |
| `8073c5b4` | `HCE_BacklightConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | in tabella: `asHCEModes` |
| `8073c5d0` | `HCE_BacklightDestructor` | 8 | Breve; unica chiamata a `CaptureDestructor` | `CaptureDestructor` | in tabella: `asHCEModes` |
| `8073c5d8` | `HCE_OnBacklightProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psBacklightPrimLoop` |
| `8073c5e0` | `HCE_OnBacklightSecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psBacklightSecLoop` |
| `8073c5e8` | `HCE_PrimOnBacklightTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psBacklightPrimLoop` |
| `8073c5f0` | `HCE_SecOnBacklightTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psBacklightSecLoop` |
| `8073c5f8` | `HCE_BeachSnowInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in tabella: `asHCEModes` |
| `8073c618` | `HCE_BeachSnowConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | in tabella: `asHCEModes` |
| `8073c634` | `HCE_BeachSnowDestructor` | 8 | Breve; unica chiamata a `CaptureDestructor` | `CaptureDestructor` | in tabella: `asHCEModes` |
| `8073c63c` | `HCE_OnBeachSnowProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psBeachSnowPrimLoop` |
| `8073c644` | `HCE_OnBeachSnowSecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psBeachSnowSecLoop` |
| `8073c64c` | `HCE_PrimOnBeachSnowTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psBeachSnowPrimLoop` |
| `8073c654` | `HCE_SecOnBeachSnowTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psBeachSnowSecLoop` |
| `8073c65c` | `HCE_ChildrenInit` | 88 | Dati: `first_check_pb_booted.0` | `GetCurrentModeStatus`, `LoadSystemSet`, `I43_GetParam` | in tabella: `asHCEModes` |
| `8073c6b4` | `HCE_ChildrenConstructor` | 48 | Dati: `sSysSet` | `AeSetSystemSceneMode`, `ConfigGet`, `CaptureConstructor` | in tabella: `asHCEModes` |
| `8073c6e4` | `HCE_ChildrenDestructor` | 8 | Breve; unica chiamata a `CaptureDestructor` | `CaptureDestructor` | in tabella: `asHCEModes` |
| `8073c6ec` | `HCE_OnChildrenProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psChildrenPrimLoop` |
| `8073c6f4` | `HCE_OnChildrenSecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psChildrenSecLoop` |
| `8073c6fc` | `HCE_PrimOnChildrenTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psChildrenPrimLoop` |
| `8073c704` | `HCE_SecOnChildrenTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psChildrenSecLoop` |
| `8073c70c` | `HCE_Close_upInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in tabella: `asHCEModes` |
| `8073c72c` | `HCE_Close_upConstructor` | 48 | Dati: `sSysSet` | `AeSetSystemSceneMode`, `ConfigGet`, `CaptureConstructor` | in tabella: `asHCEModes` |
| `8073c75c` | `HCE_Close_upDestructor` | 8 | Breve; unica chiamata a `CaptureDestructor` | `CaptureDestructor` | in tabella: `asHCEModes` |
| `8073c764` | `HCE_OnClose_upProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psClose_upPrimLoop` |
| `8073c76c` | `HCE_OnClose_upSecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psClose_upSecLoop` |
| `8073c774` | `HCE_PrimOnClose_upTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psClose_upPrimLoop` |
| `8073c77c` | `HCE_SecOnClose_upTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psClose_upSecLoop` |
| `8073c784` | `HCE_DawnInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in tabella: `asHCEModes` |
| `8073c7a4` | `HCE_DawnConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | in tabella: `asHCEModes` |
| `8073c7c0` | `HCE_DawnDestructor` | 8 | Breve; unica chiamata a `CaptureDestructor` | `CaptureDestructor` | in tabella: `asHCEModes` |
| `8073c7c8` | `HCE_OnDawnProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psDawnPrimLoop` |
| `8073c7d0` | `HCE_OnDawnSecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psDawnSecLoop` |
| `8073c7d8` | `HCE_PrimOnDawnTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psDawnPrimLoop` |
| `8073c7e0` | `HCE_SecOnDawnTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psDawnSecLoop` |
| `8073c7e8` | `HCE_FireworksInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in tabella: `asHCEModes` |
| `8073c808` | `HCE_FireworksConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | in tabella: `asHCEModes` |
| `8073c824` | `HCE_FireworksDestructor` | 8 | Breve; unica chiamata a `CaptureDestructor` | `CaptureDestructor` | in tabella: `asHCEModes` |
| `8073c82c` | `HCE_OnFireworksProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psFireworksPrimLoop` |
| `8073c834` | `HCE_OnFireworksSecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psFireworksSecLoop` |
| `8073c83c` | `HCE_PrimOnFireworksTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psFireworksPrimLoop` |
| `8073c844` | `HCE_SecOnFireworksTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psFireworksSecLoop` |
| `8073c84c` | `HCE_FoodInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | — |
| `8073c86c` | `HCE_FoodConstructor` | 48 | Dati: `sSysSet` | `AeSetSystemSceneMode`, `ConfigGet`, `CaptureConstructor` | — |
| `8073c89c` | `HCE_FoodDestructor` | 8 | Breve; unica chiamata a `CaptureDestructor` | `CaptureDestructor` | — |
| `8073c8a4` | `HCE_OnFoodProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psFoodPrimLoop` |
| `8073c8ac` | `HCE_OnFoodSecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psFoodSecLoop` |
| `8073c8b4` | `HCE_PrimOnFoodTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psFoodPrimLoop` |
| `8073c8bc` | `HCE_SecOnFoodTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psFoodSecLoop` |
| `8073c8c4` | `HCE_LandscapeInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in tabella: `asHCEModes` |
| `8073c8e4` | `HCE_LandscapeConstructor` | 48 | Dati: `sSysSet` | `AeSetSystemSceneMode`, `ConfigGet`, `CaptureConstructor` | in tabella: `asHCEModes` |
| `8073c914` | `HCE_LandscapeDestructor` | 8 | Breve; unica chiamata a `CaptureDestructor` | `CaptureDestructor` | in tabella: `asHCEModes` |
| `8073c91c` | `HCE_OnLandscapeProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psLandscapePrimLoop` |
| `8073c924` | `HCE_OnLandscapeSecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psLandscapeSecLoop` |
| `8073c92c` | `HCE_PrimOnLandscapeTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psLandscapePrimLoop` |
| `8073c934` | `HCE_SecOnLandscapeTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psLandscapeSecLoop` |
| `8073c93c` | `HCE_NightSceneInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in tabella: `asHCEModes` |
| `8073c95c` | `HCE_NightSceneConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | in tabella: `asHCEModes` |
| `8073c978` | `HCE_NightSceneDestructor` | 8 | Breve; unica chiamata a `CaptureDestructor` | `CaptureDestructor` | in tabella: `asHCEModes` |
| `8073c980` | `HCE_OnNightSceneProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psNightScenePrimLoop` |
| `8073c988` | `HCE_OnNightSceneSecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psNightSceneSecLoop` |
| `8073c990` | `HCE_PrimOnNightSceneTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psNightScenePrimLoop` |
| `8073c998` | `HCE_SecOnNightSceneTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psNightSceneSecLoop` |
| `8073c9a0` | `HCE_PortSceneInit` | 88 | Dati: `first_check_pb_booted.0` | `GetCurrentModeStatus`, `LoadSystemSet`, `I43_GetParam` | in tabella: `asHCEModes` |
| `8073c9f8` | `HCE_PortSceneConstructor` | 48 | Dati: `sSysSet` | `AeSetSystemSceneMode`, `ConfigGet`, `CaptureConstructor` | in tabella: `asHCEModes` |
| `8073ca28` | `HCE_PortSceneDestructor` | 8 | Breve; unica chiamata a `CaptureDestructor` | `CaptureDestructor` | in tabella: `asHCEModes` |
| `8073ca30` | `HCE_OnPortSceneProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psPortScenePrimLoop` |
| `8073ca38` | `HCE_OnPortSceneSecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psPortSceneSecLoop` |
| `8073ca40` | `HCE_PrimOnPortSceneTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psPortScenePrimLoop` |
| `8073ca48` | `HCE_SecOnPortSceneTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psPortSceneSecLoop` |
| `8073ca50` | `HCE_RestaurantInit` | 88 | Dati: `first_check_pb_booted.0` | `GetCurrentModeStatus`, `LoadSystemSet`, `I43_GetParam` | — |
| `8073caa8` | `HCE_RestaurantConstructor` | 48 | Dati: `sSysSet` | `AeSetSystemSceneMode`, `ConfigGet`, `CaptureConstructor` | — |
| `8073cad8` | `HCE_RestaurantDestructor` | 52 | Dati: `sSysSet`, `sSceneSpecialSet` | `CaptureDestructor` | — |
| `8073cb0c` | `HCE_OnRestaurantProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psRestaurantPrimLoop` |
| `8073cb14` | `HCE_OnRestaurantSecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psRestaurantSecLoop` |
| `8073cb1c` | `HCE_PrimOnRestaurantTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psRestaurantPrimLoop` |
| `8073cb24` | `HCE_SecOnRestaurantTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psRestaurantSecLoop` |
| `8073cb2c` | `HCE_AngleShotInit` | 88 | Dati: `first_check_pb_booted.0` | `GetCurrentModeStatus`, `LoadSystemSet`, `I43_GetParam` | in tabella: `asHCEModes` |
| `8073cb84` | `GetAngleShotStatus` | 12 | Restituisce `gAngleDisplayed` | — | `HceMain`, `HceCaptureYUVManipulation`, `Btn_PowerButtonProcessKey`, `CaptureImageSingle`, `GetAngleGuideState` +5 |
| `8073cb90` | `SetAngleShotStatus` | 12 | Imposta `gAngleDisplayed` | — | `HceMain`, `HCE_WaitForMsg`, `ViewAngleshotSec`, `ViewAngleshot`, `DestroyAngleshot` +3 |
| `8073cb9c` | `HCE_OnAngleShotProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psAngleShotPrimLoop` |
| `8073cba4` | `HCE_OnAngleShotSecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psAngleShotSecLoop` |
| `8073cbac` | `HCE_PrimOnAngleShotTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psAngleShotPrimLoop` |
| `8073cbb4` | `HCE_SecOnAngleShotTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psAngleShotSecLoop` |
| `8073cbbc` | `ViewAngleshotSec` | 96 |  | `I43_PipLayerShow`, `I43_PipModeActivate`, `SetAngleShotStatus` | `HceMain`, `Btn_PowerButtonProcessKey`, `CaptureImageSingle`, `SetSize`, `HCE_WaitForMsg` +2 |
| `8073cc1c` | `ViewAngleshot` | 96 |  | `I43_PipLayerShow`, `I43_PipModeActivate`, `SetAngleShotStatus` | `Btn_PowerButtonProcessKey`, `CaptureImageSingle`, `SetSize`, `HCE_AngleShotDestructor`, `HCE_AngleShotConstructor` +1 |
| `8073cc7c` | `DestroyAngleshot` | 76 |  | `I43_PipLayerShow`, `I43_PipModeActivate`, `I43_PipLayerDestroy`, `SetAngleShotStatus` | `Btn_PowerButtonProcessKey`, `HCE_AngleShotDestructor`, `CreateAngleShot`, `UI_preview_main_handler` |
| `8073ccc8` | `HCE_AngleShotDestructor` | 192 | Dati: `sSysSet`, `sSceneSpecialSet`, `gModeStatus` | `CaptureDestructor`, `GetAngleShotStatus`, `DestroyAngleshot`, `ViewAngleshot`, `ViewAngleshotSec` +1 | in tabella: `asHCEModes` |
| `8073cd88` | `GetAngleShotWidth` | 36 | Dati: `sCurrButtons`, `gAngleShotWidth` | — | `HceMain`, `HCE_WaitForMsg`, `CreateAngleShot` |
| `8073cdac` | `GetAngleShotHeight` | 36 | Dati: `sCurrButtons`, `gAngleShotHeight` | — | `HceMain`, `HCE_WaitForMsg`, `CreateAngleShot` |
| `8073cdd0` | `SetCaptureEffectAngleShot` | 116 |  | `I43_PipSetAttrib` | `HceMain`, `HCE_WaitForMsg`, `CreateAngleShot` |
| `8073ce44` | `CreateAngleShot` | 504 |  | `DestroyAngleshot`, `OsThreadSleepMS`, `GetAngleShotWidth`, `GetAngleShotHeight`, `I43_PipLayerCreate` +6 | `SetSize`, `HCE_AngleShotConstructor`, `UI_preview_main_handler` |
| `8073d03c` | `HCE_AngleShotConstructor` | 136 | Dati: `sSysSet`, `gModeStatus` | `AeSetSystemSceneMode`, `ConfigGet`, `CaptureConstructor`, `GetAngleShotStatus`, `CreateAngleShot` +2 | in tabella: `asHCEModes` |
| `8073d0c4` | `HCE_SelfshotInit` | 88 | Dati: `first_check_pb_booted.0` | `GetCurrentModeStatus`, `LoadSystemSet`, `I43_GetParam` | in tabella: `asHCEModes` |
| `8073d11c` | `HCE_SelfshotConstructor` | 48 | Dati: `sSysSet` | `AeSetSystemSceneMode`, `ConfigGet`, `CaptureConstructor` | in tabella: `asHCEModes` |
| `8073d14c` | `HCE_SelfshotDestructor` | 52 | Dati: `sSysSet`, `sSceneSpecialSet` | `CaptureDestructor` | in tabella: `asHCEModes` |
| `8073d180` | `HCE_OnSelfshotProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psSelfshotPrimLoop` |
| `8073d188` | `HCE_OnSelfshotSecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psSelfshotSecLoop` |
| `8073d190` | `HCE_PrimOnSelfshotTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psSelfshotPrimLoop` |
| `8073d198` | `HCE_SecOnSelfshotTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psSelfshotSecLoop` |
| `8073d1a0` | `HCE_SunsetInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in tabella: `asHCEModes` |
| `8073d1c0` | `HCE_SunsetConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | in tabella: `asHCEModes` |
| `8073d1dc` | `HCE_SunsetDestructor` | 8 | Breve; unica chiamata a `CaptureDestructor` | `CaptureDestructor` | in tabella: `asHCEModes` |
| `8073d1e4` | `HCE_OnSunsetProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psSunsetPrimLoop` |
| `8073d1ec` | `HCE_OnSunsetSecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psSunsetSecLoop` |
| `8073d1f4` | `HCE_PrimOnSunsetTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psSunsetPrimLoop` |
| `8073d1fc` | `HCE_SecOnSunsetTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psSunsetSecLoop` |
| `8073d204` | `HCE_TextInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in tabella: `asHCEModes` |
| `8073d224` | `HCE_TextConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | in tabella: `asHCEModes` |
| `8073d240` | `HCE_TextDestructor` | 8 | Breve; unica chiamata a `CaptureDestructor` | `CaptureDestructor` | in tabella: `asHCEModes` |
| `8073d248` | `HCE_OnTextProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psTextPrimLoop` |
| `8073d250` | `HCE_OnTextSecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psTextSecLoop` |
| `8073d258` | `HCE_PrimOnTextTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psTextPrimLoop` |
| `8073d260` | `HCE_SecOnTextTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psTextSecLoop` |
| `8073d268` | `HCE_SetupInit` | 8 | Vuota: non fa nulla | — | in tabella: `asHCEModes` |
| `8073d270` | `Set_Reset_Status` | 40 | Dati: `gModeStatus`, `bResetDone` | — | `SetResetAll`, `HCE_SetupDestructor` |
| `8073d298` | `HCE_SetupDestructor` | 976 | Dati: `gModeStatus`, `isMenuButtonPass`, `gSYSTEM` +4 | `GetNextModeStatus`, `DestroyBG`, `PWTouchClearScreen`, `GetSysVoiceMemo`, `SetSysVoiceMemo` +12 | in tabella: `asHCEModes` |
| `8073d668` | `HCE_OnSetupProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psSetupPrimLoop` |
| `8073d670` | `HCE_OnSetupSecondaryKeys` | 8 | Vuota: non fa nulla | — | in tabella: `psSetupSecLoop` |
| `8073d678` | `HCE_GetPreModeOfSetup` | 12 | Restituisce `gPreModeOfMenuMode` | — | `LoadSystemSet` |
| `8073d684` | `Button_Enable_Status` | 8 | Breve; unica chiamata a `Hce_ButtonEnable` | `Hce_ButtonEnable` | `HCE_SetupConstructor` |
| `8073d68c` | `HCE_SetupConstructor` | 536 | Testi: `[HCE_SetupConstructor] start`, `<HCE_SetupConstructor> 1`, `<HCE_SetupConstructor> 2` +6. Dati: `gModeStatus`, `gPreModeOfMenuMode`, `bCheck_OSD_Language` +4 | `TimingMark`, `UI_Set_Capture_State`, `UI_Set_Setup_State`, `UI_Check_OSD_Language`, `Button_Enable_Status` +7 | in tabella: `asHCEModes` |
| `8073d8a4` | `HCE_SetupTestInit` | 8 | Vuota: non fa nulla | — | in tabella: `asHCEModes` |
| `8073d8ac` | `HCE_SetupTestConstructor` | 292 | Testi: `B:\JPEG\BLACK.JPG`. Dati: `gModeStatus`, `sCurrButtons`, `sSysSet` | `LogFile_Type_Factory_Reset`, `PwmTimerLedEnable`, `ConfigGet`, `ConfigSet`, `GetSysLanguage` +14 | in tabella: `asHCEModes` |
| `8073d9d0` | `HCE_SetupTestDestructor` | 132 | Dati: `gModeStatus`, `sSysSet` | `LogFile_Type_Factory_Reset`, `ConfigGet`, `SetIsGoThroughIdle` | in tabella: `asHCEModes` |
| `8073da54` | `HCE_OnSetupTestProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psSetupTestPrimLoop` |
| `8073da5c` | `HCE_OnSetupTestSecondaryKeys` | 8 | Vuota: non fa nulla | — | in tabella: `psSetupTestSecLoop` |
| `8073da64` | `HCE_ShakeFreeInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in tabella: `asHCEModes` |
| `8073da84` | `Set_ShakeFree_Status` | 12 | Imposta `bShakeFree_Status` | — | `HCE_ShakeFreeConstructor`, `HCE_ShakeFreeDestructor` |
| `8073da90` | `HCE_ShakeFreeConstructor` | 88 | Dati: `ubASRShakeCk`, `ubHandShakeWarning`, `ubShakeExpVar` | `AeSetSystemSceneMode`, `CaptureConstructor`, `Set_ShakeFree_Status` | in tabella: `asHCEModes` |
| `8073dae8` | `Power_Dial_Playback_OnWiseShot` | 160 | Dati: `gModeStatus`, `WiseShotCount` | `HCE_SetDisplayMode`, `OSDClearScreen`, `OsThreadSleepMS`, `ConfigGet` | `BatteryExceptionHandler`, `HCE_ShakeFreeDestructor`, `PowerOffBatteryLock`, `SystemTimer` |
| `8073db88` | `HCE_ShakeFreeDestructor` | 212 | Dati: `gModeStatus`, `bVoiceMemoOnWiseShot`, `bMDdelayNeeded` +2 | `ConfigGet`, `Set_ShakeFree_Status`, `CaptureDestructor`, `SetSysVoiceMemo`, `Power_Dial_Playback_OnWiseShot` | in tabella: `asHCEModes` |
| `8073dcd4` | `HCE_OnShakeFreeProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psShakeFreePrimLoop` |
| `8073dcdc` | `HCE_OnShakeFreeSecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psShakeFreeSecLoop` |
| `8073dce4` | `HCE_PrimOnShakeFreeTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psShakeFreePrimLoop` |
| `8073dcec` | `HCE_SecOnShakeFreeTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psShakeFreeSecLoop` |
| `8073dcf4` | `Get_ShakeFree_Status` | 12 | Restituisce `bShakeFree_Status` | — | `GetShakeFreeStatus`, `SystemTimer` |
| `8073dd00` | `HCE_SmartAutoInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in tabella: `asHCEModes` |
| `8073dd20` | `SmartAuto_SetStatus` | 12 | Imposta `gSmartAutoStatus` | — | `AeSetSmartAutoS1`, `AeSetSmartAutoS1Rel`, `Capture_Shutter2`, `HCE_SmartAutoDestructor`, `SmartAuto_ExceptionForUI` |
| `8073dd2c` | `HCE_OnSmartAutoProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psSmartAutoPrimLoop` |
| `8073dd34` | `HCE_OnSmartAutoSecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psSmartAutoSecLoop` |
| `8073dd3c` | `HCE_PrimOnSmartAutoTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psSmartAutoPrimLoop` |
| `8073dd44` | `HCE_SecOnSmartAutoTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psSmartAutoSecLoop` |
| `8073dd4c` | `SmartAuto_GetStatus` | 12 | Restituisce `gSmartAutoStatus` | — | `HceViewYUVManipulation`, `AeIsSmartAutoPreview`, `UI_Draw_SmartAuto_Return_Condition`, `SmartAuto_SetScene_OnPreview`, `SmartAuto_SetScene_ForActionByMsg` +4 |
| `8073dd58` | `UI_Draw_SmartAuto_Return_Condition` | 108 | Dati: `gModeStatus` | `SmartAuto_GetStatus`, `AF_GetZoomStatus`, `Air_UI_Get_Action_State` | — |
| `8073ddc4` | `SmartAuto_SetScene_OnPreview` | 232 | Testi: `current_mode :: %d`. Dati: `gModeStatus`, `gSmartAutoMode`, `current_cnt.4` | `SmartAuto_GetStatus`, `ADS_GetPreviewScene_GUI`, `AF_GetZoomStatus`, `Air_UI_Get_Action_State`, `Printf_B` +1 | `HceViewYUVManipulation` |
| `8073deac` | `SmartAuto_SetScene_OnSh1` | 128 | Testi: `SmartAuto_SetScene_OnSh1`, `%s smartauto_mode: %d`. Dati: `bLCD_show`, `gSmartAutoMode` | `ADS_GetS1Scene_GUI`, `Printf_B`, `UI_Draw_Capture`, `GetSysOSDInfo` | `Capture_Shutter1_APart` |
| `8073df2c` | `SmartAuto_SetSubSmartModeByMsg` | 36 | Dati: `gSmartAutoTripodActionState` | `HCE_SendUIMsg` | `SmartAuto_SetScene_ForActionByMsg`, `SmartAuto_SetScene_ForTripodByMsg` |
| `8073df50` | `SmartAuto_SetScene_ForActionByMsg` | 232 | Dati: `gModeStatus` | `SmartAuto_GetStatus`, `SmartAuto_SetSubSmartModeByMsg`, `ADS_GetPreviewAddScene_GUI`, `AF_GetZoomStatus`, `Air_UI_Get_Action_State` +1 | `SmartAuto_SetScene_ForTripodByMsg` |
| `8073e038` | `SmartAuto_SetScene_ForTripodByMsg` | 348 | Dati: `gModeStatus`, `gSmartAutoMode`, `current_cnt.0` +1 | `SmartAuto_GetStatus`, `SmartAuto_SetSubSmartModeByMsg`, `SmartAuto_SetScene_ForActionByMsg`, `GetSysSelfTimer`, `AF_GetZoomStatus` +3 | — |
| `8073e194` | `SmartAuto_GetSmartMode` | 12 | Restituisce `gSmartAutoMode` | — | `OSD_Get_System_Smart_Auto_State`, `OSD_Get_Data_Smart_Auto_Portrait_Mode` |
| `8073e1a0` | `SmartAuto_GetSubSmartMode` | 12 | Restituisce `gSmartAutoTripodActionState` | — | `OSD_Get_System_Smart_Auto_Sub_State` |
| `8073e1ac` | `SmartAuto_SetSubSmartMode` | 32 | Dati: `gSmartAutoTripodActionState` | `UI_Draw_Smartauto_Action_Icon` | `SmartAuto_InitScene_ForTripodAction`, `SmartAuto_SetScene_ForAction`, `SmartAuto_SetScene_ForTripod` |
| `8073e1cc` | `SmartAuto_InitScene_ForTripodAction` | 8 | Breve; unica chiamata a `SmartAuto_SetSubSmartMode` | `SmartAuto_SetSubSmartMode` | `AeSetSmartAutoS1Rel` |
| `8073e1d4` | `SmartAuto_SetScene_ForAction` | 156 | Dati: `gSmartAutoMode` | `SmartAuto_GetStatus`, `SmartAuto_SetSubSmartMode`, `ADS_GetPreviewAddScene_GUI`, `ADS_GetS1AddScene_GUI`, `ADS_GetS2Scene_GUI` | `Capture_Shutter2`, `SmartAuto_SetScene_ForTripod` |
| `8073e270` | `SmartAuto_SetScene_ForTripod` | 464 | Dati: `gModeStatus`, `gSmartAutoMode`, `gSYSTEM` +2 | `SmartAuto_GetStatus`, `GetSysSelfTimer`, `AF_GetZoomStatus`, `Air_UI_Get_Action_State`, `SmartAuto_SetSubSmartMode` +7 | `HceViewYUVManipulation`, `AeSetSmartAutoS1` |
| `8073e440` | `SmartAuto_Init` | 72 | Dati: `gIsInitForSmartAuto` | `ADS_StartSceneDetection` | `HCE_SmartAutoConstructor` |
| `8073e488` | `HCE_SmartAutoConstructor` | 72 | Dati: `sSensorConfig`, `sSysSet` | `AeSetSystemSceneMode`, `ConfigGet`, `CaptureConstructor`, `SmartAuto_Init` | in tabella: `asHCEModes` |
| `8073e4d0` | `SmartAuto_Uninit` | 72 | Dati: `gIsInitForSmartAuto` | `IsSmartAutoRunning`, `ADS_EndSceneDetection` | `HCE_SmartAutoDestructor` |
| `8073e518` | `HCE_SmartAutoDestructor` | 112 | Dati: `sSysSet`, `sSceneSpecialSet`, `gIsInitForSmartAuto` +3 | `SmartAuto_SetStatus`, `CaptureDestructor`, `SmartAuto_Uninit` | in tabella: `asHCEModes` |
| `8073e588` | `SmartAuto_SceneDetectOnPreview` | 8 | Breve; unica chiamata a `ADS_DetectPreviewMain` | `ADS_DetectPreviewMain` | `AeSmartAuto_SceneDetectOnPreview` |
| `8073e590` | `SmartAuto_SceneDetectOnSh1` | 8 | Breve; unica chiamata a `ADS_DetectS1Main` | `ADS_DetectS1Main` | `AeSetSmartAutoS1` |
| `8073e598` | `SmartAuto_ActionTripodOnSh1Press` | 8 | Breve; unica chiamata a `ADS_ActionTripod_S1_Press` | `ADS_ActionTripod_S1_Press` | `AeSmartAuto_ActionTripodOnSh1Press` |
| `8073e5a0` | `SmartAuto_ActionTripodOnSh1Release` | 8 | Breve; unica chiamata a `ADS_ActionTripod_S1_Release` | `ADS_ActionTripod_S1_Release` | `Sh1ButtonReleasedForCaptureMode` |
| `8073e5a8` | `SmartAuto_ActionTripod_ProcessOnPreview` | 8 | Breve; unica chiamata a `ADS_ActionTripod_Preview_Process` | `ADS_ActionTripod_Preview_Process` | `HceViewYUVManipulation` |
| `8073e5b0` | `SmartAuto_ActionTripod_ProcessOnSh2` | 8 | Breve; unica chiamata a `ADS_ActionTripod_S2_Process` | `ADS_ActionTripod_S2_Process` | `Capture_Shutter2` |
| `8073e5b8` | `SmartAuto_MacroDetection_RetunFD` | 8 | Vuota: non fa nulla | — | — |
| `8073e5c0` | `SmartAuto_MacroDetection_Create` | 64 |  | `Af_CheckSmartAutoMode`, `Af_ADS_Caf_SetDoCAF`, `Af_Control_Main` | `HCE_ChangeHCEMode4Bootup`, `CaptureConstructor` |
| `8073e600` | `SmartAuto_MacroDetection_Destroy` | 36 |  | `Af_Control_Main`, `Af_ADS_Caf_SetDoCAF` | `CaptureDestructor` |
| `8073e624` | `SmartAuto_MacroDetection_SetAFWnd` | 8 | Vuota: non fa nulla | — | `CaptureConstructor` |
| `8073e62c` | `SmartAuto_MacroDetection_Botton_Proc` | 116 | Dati: `AF_bOpenFinish` | `Af_CheckSmartAutoMode`, `Af_ADS_Caf_SetDoCAF`, `Af_Control_Main` | `TeleButtonPressedForCaptureMode`, `TeleButtonReleasedForCaptureMode`, `WideButtonPressedForCaptureMode`, `WideButtonReleasedForCaptureMode`, `Sh1ButtonReleasedForCaptureMode` +3 |
| `8073e6a0` | `SmartAuto_MacroDetection_CAF_Run` | 8 | Vuota: non fa nulla | — | `HceMain` |
| `8073e6a8` | `SmartAuto_ExceptionForUI` | 404 | Dati: `gModeStatus`, `sTouch_Info`, `pause_step` | `UI_Get_Function_State`, `SmartAuto_GetStatus`, `SmartAuto_SetStatus`, `UI_Get_Function_Item` | `HceMain`, `PrimaryButtonHandler` |
| `8073e83c` | `HCE_VideoClipInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in tabella: `asHCEModes` |
| `8073e85c` | `HCE_VideoClipConstructor` | 140 | Dati: `uVideoFrameRateValue` | `AeSetSystemSceneMode`, `ConfigGet`, `I43_SetParam`, `AviCaptureConstructor` | in tabella: `asHCEModes` |
| `8073e8e8` | `HCE_VideoClipDestructor` | 32 |  | `I43_SetParam`, `AviCaptureDestructor` | in tabella: `asHCEModes` |
| `8073e908` | `HCE_OnVideoClipProcessKeys` | 8 | Breve; unica chiamata a `PrimaryButtonHandler` | `PrimaryButtonHandler` | in tabella: `psVideoClipPrimLoop` |
| `8073e910` | `HCE_OnVideoClipSecondaryKeys` | 8 | Breve; unica chiamata a `SecondaryButtonHandler` | `SecondaryButtonHandler` | in tabella: `psVideoClipSecLoop` |
| `8073e918` | `HCE_PrimOnVideoClipTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psVideoClipPrimLoop` |
| `8073e920` | `HCE_SecOnVideoClipTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psVideoClipSecLoop` |
| `8073e928` | `HCE_VoiceRECInit` | 8 | Vuota: non fa nulla | — | in tabella: `asHCEModes` |
| `8073e930` | `HCE_VoiceRECConstructor` | 264 | Dati: `gCoachMode`, `gCurrentError`, `sSysSet` | `OSDClearScreen`, `ConfigButtonRepeatDelay`, `SetHceStatus`, `OIS_VoiceRecStart`, `RemainWaveTimeCalc` +7 | in tabella: `asHCEModes` |
| `8073ea38` | `HCE_VoiceRECDestructor` | 304 |  | `OIS_VoiceRecEnd`, `GetHceStatus`, `HCE_SetDisplayMode`, `OsThreadSleepMS`, `OSDClearPlayBar` +12 | in tabella: `asHCEModes` |
| `8073ec0c` | `HCE_OnVoiceRECProcessKeys` | 852 | Dati: `sActionButtons`, `sCurrButtons`, `stop_complete.0` +3 | `GetHceStatus`, `stop_voice_recording`, `AudioComm_CtrlMicMute`, `GetCurrentModeStatus`, `LogFile_Type_Record_Stop` +17 | in tabella: `psVoiceRECPrimLoop` |
| `8073ef60` | `VoiceSh1Pressed` | 452 | Dati: `gExError`, `sSMediaStatus`, `sSysSet` +1 | `GetHceStatus`, `GetIsSoundFinished`, `SetHceStatus`, `I43_SetTimer`, `AuidoComm_RecordStop` +7 | — |
| `8073f124` | `VoiceSh2Pressed` | 300 | Dati: `sKeyBuff`, `bWDMPCmode`, `gExError` +1 | `GetHceStatus`, `AudioComm_CtrlMicMute`, `AudioComm_CtrlMicPower`, `OsThreadSleepMS`, `IsSh2ButtonPressed` +9 | — |
| `8073f250` | `HCE_OnVoiceRECSecondaryKeys` | 8 | Vuota: non fa nulla | — | in tabella: `psVoiceRECSecLoop` |
| `8073f258` | `HCE_PrimOnVoiceRECTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psVoiceRECPrimLoop` |
| `8073f260` | `HCE_SecOnVoiceRECTimer` | 8 | Vuota: non fa nulla | — | in tabella: `psVoiceRECSecLoop` |
