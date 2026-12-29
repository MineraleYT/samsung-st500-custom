# Shooting modes: functions, part 1 of 1

[Home](../README.md) · [Shooting modes](README.md)

## Self-timer, collage, faces and touch shutter

109 functions, `80728410` to `8072da94`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80728410` | `SetMotionTimerIconTimer` | 16 | Short; only call is to `I43_SetTimer` | `I43_SetTimer` | `CaptureImage_MotionTimer` |
| `80728420` | `Capture_FlashSetting` | 48 |  | `HCE_SetDisplayMode`, `GetSysFlashMode`, `AeSystemFlashToAeFlashMode`, `AeStoroboPreSet` | `TM_CaptureImage` |
| `80728450` | `Capture_FlashCharge` | 152 | Data: `bStartChargingStrobo` | `FlashChargeTimerStart`, `FlashCharge`, `GetSysChargingStrobo`, `IsFlashCharged`, `SetSysChargingStrobo` +3 | `AeHWWaitStroboCharge`, `TM_CheckStrobe`, `CaptureImageSingle` |
| `8072852c` | `SetAdvancedShotToShot` | 300 | Data: `sSysSet`, `gModeStatus`, `sSensorConfig` | `GetCurrentModeStatus`, `GetSysShootMode`, `FD_FRStatus`, `I43_ConfigCapture`, `I43_SetParam` +1 | `PreviewDZoomOut`, `PreviewDZoomIn`, `TeleButtonPressedForCaptureMode`, `WideButtonPressedForCaptureMode`, `SetSysShootMode` +7 |
| `80728658` | `AFSoundnMark` | 1036 | Data: `sKeyBuff`, `HceAuoLcdInit_SMD`, `gModeStatus` | `UI_Check_OTS_Enabled`, `OTS_GetStatus`, `FD_FRStatus`, `For_UI_FD_FRGetPersonNum`, `FD_Set_AFCompleted` +17 | `Adj_IRCheck_Capture`, `TM_MainFCTCaptureVideoClip`, `TM_CaptureImage`, `Adj_Af_Cmd_S2`, `Adj_Af_Cmd_FlickerTest` +4 |
| `80728a64` | `Sh1Press_Fun_Handling` | 8 | Empty: does nothing | — | — |
| `80728a6c` | `HCE_StopRecordingVoiceMemo` | 68 | Texts: `ce+w` | `AudioComm_CtrlMicMute`, `StopVoiceMemo`, `I43_SetStatisticsPattern`, `I43_SetParam`, `AudioComm_CtrlMicPower` | `Capture_Shutter1` |
| `80728ab0` | `Capture_Shutter1_APart` | 564 | Texts: `[AE] Start`, `[AE] End`, `[Sh1_After] 1` +8. Data: `gModeStatus` | `OTS_SetSh1Action`, `OIS_Shutter1Press_Preprocess`, `AwbSetPreviewLock`, `TimingMark`, `AeS1P1` +13 | `Capture_Shutter1`, `OTS_DoAction` |
| `80728ce4` | `Shutter1_Process` | 452 | Data: `sKeyBuff`, `gModeStatus`, `bFlashChargingDone` +1 | `AeGetOutInfoAE_OUTINFO_FLON`, `Sh1ButtonReleasedForCaptureMode`, `AF_SetBtnEvent`, `SmartAuto_MacroDetection_Botton_Proc`, `GetSysFlashMode` +14 | `Capture_Shutter1NoCard`, `Capture_Shutter1` |
| `80728ea8` | `Capture_Shutter1NoCard` | 200 |  | `AF_GetMode`, `GetSysShootMode`, `GetHceStatus`, `AeGetOutInfoAE_OUTINFO_NIGHTF`, `I43_GetCaptureStatus` +7 | — |
| `80728f70` | `CaptureImageSingle` | 3036 | Texts: `<capture_sh2>17`, `<capture_sh2>18`, `<capture_sh2>19` +22. Data: `gModeStatus`, `gSYSTEM`, `gbLoadDefect` +12 | `TimingMark`, `GetSysAutoRotate`, `AeGetOutInfoAE_OUTINFO_FLON`, `I43_SetParam`, `AeGetOutInfoAE_OUTINFO_NIGHTF` +53 | `CaptureImageMultiple`, `CaptureImage_Interface` |
| `80729b4c` | `CaptureImageMultiple` | 516 | Data: `sSysSet`, `gSYSTEM` | `GetPicsLeft`, `M_DrawErrorMsg`, `GetTotalPicNum`, `HCE_SetDisplayMode`, `AeStoroboPreSet` +13 | `CaptureImage_Interface` |
| `80729d50` | `CaptureVideoClip_ZoomMute` | 140 | Data: `gModeStatus` | `GetHceStatus`, `ConfigGet`, `AudioComm_CtrlMicMute`, `I43_SetParam` | `PreviewZoomOut`, `PreviewZoomIn` |
| `80729ddc` | `DrawMotionTimerIcon` | 96 | Data: `bLCD_show` | `ui_osd_timer_state`, `UI_Draw_Capture`, `GetSysOSDInfo` | `MotionTimerIconHandler`, `CancelMotionCapture`, `CaptureImage_MotionTimer` |
| `80729e3c` | `MotionTimerIconHandler` | 24 | Short; only call is to `DrawMotionTimerIcon`. Data: `icon_on.0` | `DrawMotionTimerIcon` | `TimerHandler` |
| `80729e54` | `CancelMotionCapture` | 112 | Texts: `ce+w`. Data: `gMotionTimerCnt`, `gMotionDetectionActivated` | `I43_SetTimer`, `I43_SendHCEMessage`, `I43_SetStatisticsPattern`, `AeS1Rel`, `DrawMotionTimerIcon` +1 | `Btn_PowerButtonProcessKey`, `HCE_WaitForMsg`, `TimerHandler` |
| `80729ec4` | `CaptureImage_MotionTimer` | 1016 | Texts: `ce+w`. Data: `gMotionDetectionActivated`, `gbMotionDetectWaitStat`, `motionTimerOnFlag` +1 | `Af_Control_Main`, `SetHceStatus`, `SetSystemTimer`, `I43_SetTimer`, `I43_SendHCEMessage` +16 | `Check_Sh1Press_Return_Condition` |
| `8072a2bc` | `StopVoiceMemo` | 96 |  | `I43_SetTimer`, `AuidoComm_RecordStop`, `SetHceStatus`, `HCE_WaitForMsg`, `HCE_WaitForCoachMode` | `HCE_StopRecordingVoiceMemo` |
| `8072a31c` | `WaitBKGStoreComplete` | 84 |  | `I43_GetCaptureStatus`, `HCE_WaitForMsg` | `TM_CaptureImage`, `CaptureImageContinuous`, `VoiceMemo`, `HCE_PowerOff`, `CaptureDestructor` |
| `8072a370` | `VoiceMemo` | 552 | Data: `gCoachMode`, `sSysSet`, `gExError` +1 | `I43_SetStatisticsPattern`, `DEBUG_SLEEP`, `OSDDrawTargetBox`, `FrontLCD_SetFrontLCD_VideoOut_VoiceMemo…`, `SetHceStatus` +20 | `Capture_Shutter2` |
| `8072a598` | `Check_DramStatus` | 52 |  | `I43_GetCaptureStatus` | — |
| `8072a5cc` | `Check_FullError` | 188 | Data: `gModeStatus`, `sSysSet`, `gCurrentError` | `GetCurrentModeStatus`, `GetPicsLeft`, `ClearAllError` | `Capture_CheckError` |
| `8072a688` | `Capture_CheckError` | 320 | Data: `sSMediaStatus`, `sSysSet`, `gCurrentError` +1 | `Card_CheckLock`, `ClearAllError`, `GetCurrentModeStatus`, `GetSysVoiceMemo`, `Check_FullError` +1 | `Check_Sh1Press_Return_Condition`, `Sh1ButtonPressedForVoiceMode`, `Capture_Shutter1`, `HCE_OnVoiceRECProcessKeys` |
| `8072a7c8` | `Capture_Shutter1` | 224 | Texts: `[Sh1_After] 8` | `GetIsMounted`, `FD_FRStatus`, `GetHceStatus`, `Capture_CheckError`, `Capture_Shutter1_APart` +7 | `HceMain`, `SD_CaptureHandling`, `CommonProcessForPressedShutter1`, `CaptureImage_MotionTimer` |
| `8072a8a8` | `ImageSettingForMotionCapture` | 236 | Data: `motioncap.0`, `sSysSet` | `SetNail`, `Set_MakeNote_Size`, `I43_ConfigCapture`, `I43_SetParam` | `CaptureImage_Interface` |
| `8072a994` | `CaptureImage_Interface` | 732 | Texts: `<capture_sh2>14`, `<capture_sh2>15`, `<capture_sh2>16` +1 | `TimingMark`, `AeS1_NO_CHANGE_IRISDEFINED`, `FD_FRStatus`, `GetSysShootMode`, `BD_Get_Blink_Result` +35 | `CaptureImage` |
| `8072ac70` | `SelfTimer_Common_Process` | 308 | Data: `sSysSet` | `SetSysIsSelfTimerOutOK`, `I43_SetTimer`, `GetSysIsSelfTimerOutOK`, `GetHceStatus`, `GetIsChangeMode` +8 | `SelfTimer_Process` |
| `8072ada4` | `SelfTimer_Process` | 488 | Texts: `<capture_sh2>6.2 error`. Data: `bLCD_show`, `gModeStatus` | `GetSysShootMode`, `GetSysSelfTimer`, `SetSysSelfTimer`, `TimingMark`, `SetHceStatus` +13 | `CaptureVideoClip`, `Capture_Shutter2` |
| `8072af8c` | `Capture_Shutter2` | 1604 | Texts: `<capture_sh2>1`, `<capture_sh2>2`, `<capture_sh2>3` +14. Data: `gExError`, `gModeStatus`, `gMotionTimerCnt` +6 | `TimingMark`, `FD_SelfShotTimer`, `SetSystemTimer`, `PlaySound_ShutterOnCapture`, `OSDShowHandOff` +40 | `HceMain`, `SD_CaptureHandling`, `Sh2ButtonPressedForCaptureMode`, `CaptureImage_MotionTimer` |
| `8072b5d0` | `HCE_PrimOnTimer` | 56 | Data: `gModeStatus` | `TimerHandler`, `HCE_Call` | `HceMain` |
| `8072b608` | `HCE_SecOnTimer` | 56 | Data: `gModeStatus` | `TimerHandler`, `HCE_Call` | `HCE_WaitForMsg` |
| `8072b640` | `NFS_Handler` | 8 | Empty: does nothing | — | `HceMain` |
| `8072b648` | `Hce_OnMotionCapJpegQueued` | 624 | Data: `sActionButtons`, `motion_count.0`, `first.2` +1 | `Get_TestProc_Capture_Enable`, `HCE_SetDisplayMode`, `I43_SetStatisticsPattern`, `I43_SendHCEMessage`, `OsThreadSleepMS` +4 | `HceMain`, `HCE_WaitForMsg` |
| `8072b8b8` | `Hce_OnMSMediaEjected` | 220 | Texts: `TRANSFER COMPLETES`. Data: `sSysSet`, `gTestInfo`, `gUseOneCard` | `Display_LCDOn`, `OsThreadSleepMS`, `HCE_SetDisplayMode`, `PwmTimerLedEnable`, `TM_DrawMessage` +5 | `HceMain`, `HCE_WaitForMsg` |
| `8072b994` | `stop_wav_recording` | 96 |  | `GetHceStatus`, `I43_SetTimer`, `AudioComm_CtrlMicMute`, `AuidoComm_RecordStop`, `AudioComm_CtrlMicPower` +1 | `HCE_OnHmNotEnoughFlashMemory` |
| `8072b9f4` | `HCE_OnHmNotEnoughFlashMemory` | 268 | Data: `gModeStatus`, `gExError` | `stop_wav_recording`, `GetHceStatus`, `SetHceStatus`, `I43_SetTimer`, `I43_SetStatisticsPattern` +5 | `HceMain`, `HCE_WaitForMsg` |
| `8072bb00` | `FR_Playback_Start` | 84 |  | `Card_GetExistence`, `GetTotalPicNum`, `FR_GetStatus`, `For_UI_FR_init_uninit_Control` | `HCE_PlaybackConstructor` |
| `8072bb54` | `FR_Playback_End` | 48 |  | `FR_GetStatus`, `For_UI_FR_init_uninit_Control` | `Prepare_Mode_Change` |
| `8072bb84` | `FR_DB_Refresh` | 40 | Short; only call is to `For_UI_FR_Get_Person_List`. Data: `IsFRDB_refreshed` | `For_UI_FR_Get_Person_List` | `FR_DBRefreshThread`, `Prepare_Mode_Change` |
| `8072bbac` | `FR_DCM_DeletePhoto` | 12 | Short; only call is to `For_UI_FR_DCM_DeletePhoto` | `For_UI_FR_DCM_DeletePhoto` | `delete_single`, `Delete_AllImage` |
| `8072bbb8` | `FR_DCM_GetRecordNum` | 104 | Data: `frFaceInfo` | `I43_GetDCFInfo`, `For_UI_Get_PersonIndex_OfPhoto` | `OSD_Get_Data_DCM_Current_Record` |
| `8072bc20` | `FR_DCM_GetRecordNum_withImageIndex` | 36 | Short; only call is to `For_UI_Get_PersonIndex_OfBrowsingIndex` | `For_UI_Get_PersonIndex_OfBrowsingIndex` | `osd_dcm_processkey_thread`, `FR_DCM_draw_bar` |
| `8072bc44` | `FR_DCM_GetFRImageNum` | 104 | Data: `frFaceInfo` | `I43_GetDCFInfo`, `For_UI_Get_BrowsingIndex_OfPhoto` | `ViewImage_Get_CurImage` |
| `8072bcac` | `FR_DCM_GetFirstFRImageNum` | 44 | Short; only call is to `For_UI_Get_StartBrowsingIndex_OfPerson` | `For_UI_Get_StartBrowsingIndex_OfPerson` | `osd_dcm_processkey_thread` |
| `8072bcd8` | `FR_DCM_GetTotolFRRecordNum` | 36 | Short; only call is to `For_UI_FR_Get_Person_List`. Data: `frFaceInfo` | `For_UI_FR_Get_Person_List` | `osd_dcm_processkey_thread`, `FR_DCM_draw_bar`, `ViewImage_SelectGroup`, `Exception_PB_Sound` |
| `8072bcfc` | `FR_DCM_GetTotolFRImageNum` | 44 | Short; only call is to `For_UI_Get_TotalPhotos` | `For_UI_Get_TotalPhotos` | `Category_Process`, `ViewImage_Get_TotalNum`, `ImageDelete_Single_Yes`, `ImageDelete_Multiple_Yes`, `init_memory` +4 |
| `8072bd28` | `FR_DCM_GetFileID` | 60 |  | `For_UI_Get_PhotoIndex_OfBrowsing`, `dcm_get_index` | `ViewImage_DrawScreen`, `ViewImage_Get_CurImageInfo`, `init_memory`, `set_all` |
| `8072bd64` | `FR_ReadExifInfo` | 240 | Data: `gMakerNoteEntry` | `I43_SetMemLocationPtr`, `I43_GetImageEXIF`, `MakerNote_Read` | `FR_DCM_IsOnTheFR` |
| `8072be54` | `FR_DCM_IsOnTheFR` | 152 | Data: `IsFRDB_refreshed` | `FR_GetStatus`, `FR_ReadExifInfo`, `I43_GetDCFInfo`, `For_UI_Get_BrowsingIndex_OfPhoto` | `delete_single`, `Delete_AllImage`, `Delete_All_Select`, `FR_IsRegisterButtonEnable`, `MakerNote_Get_EXIF` |
| `8072beec` | `FR_UpdateExifInfo` | 224 |  | `I43_SetMemLocationPtr`, `I43_GetImageEXIF`, `MakerNote_Update`, `I43_UpdateImageEXIF` | `FR_UpdateExifInfo_DCFBlock` |
| `8072bfcc` | `FR_UpdateExifInfo_DCFBlock` | 176 |  | `I43_SetCurrentImage`, `I43_GetDCFInfo`, `FR_UpdateExifInfo` | `Restoration` |
| `8072c07c` | `FR_DCM_GetFRImageExistence` | 68 |  | `FR_GetStatus`, `FR_DCM_GetTotolFRImageNum` | `OSD_Get_Data_FR_State` |
| `8072c0c0` | `Edit_FunnyFace_Select_Face` | 724 | Data: `gFileInfo`, `FR_X`, `FR_Y` +2 | `Image_Vertical_Display`, `For_UI_FE_FaceInfo`, `For_UI_Set_SelectFace`, `For_UI_FE_DrawWindow`, `ImageEdit_Show` | in a table: `PBProcessHandlerFunction` |
| `8072c394` | `Edit_FunnyFace_Find_Face` | 80 | Data: `FunnyFace_SelectedNum`, `FunnyFace_SelectedArray`, `FunnyFace_SelectedState` | `FR_FUN_Init` | in a table: `PBProcessHandlerFunction` |
| `8072c3e4` | `FunnyFace_GetFaceCount` | 32 | Short; only call is to `For_UI_FE_FaceInfo` | `For_UI_FE_FaceInfo` | `FunnyFace_GetFaceExistence`, `ui_pb_edit_funny_face` |
| `8072c404` | `FunnyFace_GetFaceExistence` | 192 | Data: `gCurrentImage` | `FunnyFace_GetFaceCount`, `FaceRetouch_Init`, `I43_SetMemLocationPtr`, `I43_GetImageEXIF`, `RedEye_Fix_Init` | `ui_pb_edit_state_second`, `ui_pb_edit_funny_face` |
| `8072c4c4` | `frList_GetListExistence` | 44 |  | `FR_GetStatus`, `For_UI_Get_FaceNum_WithoutEngine` | `OSD_Get_Data_FR_List_Enable` |
| `8072c4f0` | `frList_GetAutoClusteringState` | 12 | Returns `AutoClustering` | — | `OSD_Get_Data_FR_List_Autoclust` |
| `8072c4fc` | `frList_GetListNum` | 12 | Returns `FR_list_total_image` | — | `rearrange_ListInfo2OSD`, `Get_ListInfo`, `rankChange_ListInfo`, `UI_Get_ListInfo` |
| `8072c508` | `frList_GetTotalPage` | 12 | Returns `FR_list_total_page` | — | `OSD_Get_Data_FR_List_TotalPage`, `UI_PB_FR_LIST_EDIT_Handler` |
| `8072c514` | `frList_GetCurrPage` | 12 | Returns `FR_list_current_page` | — | `rearrange_ListInfo2OSD`, `OSD_Get_Data_FR_List_CurPage`, `process_fr_sub_edit_rank_release_operat…`, `process_fr_sub_edit_delete_release_oper…`, `UI_PB_FR_LIST_EDIT_RANK_Handler` +1 |
| `8072c520` | `clear_ListCHECKInfo` | 40 | Data: `ListCHECKInfo`, `IsFRDB_refreshed` | — | `rankChange_ListInfo`, `process_frlist_popup_operation`, `process_fr_sub_edit_rank_release_operat…`, `process_fr_main_edit_release_operation`, `UI_PB_FR_LIST_EDIT_Handler` +4 |
| `8072c548` | `clear_ListInfo2OSD` | 36 | Data: `ListInfo2OSD` | — | `rearrange_ListInfo2OSD` |
| `8072c56c` | `rearrange_ListInfo2OSD` | 244 | Data: `ListCHECKInfo`, `ListInfo2OSD` | `clear_ListInfo2OSD`, `frList_GetCurrPage`, `frList_GetListNum`, `For_UI_Get_SpecialList` | `process_frlist_popup_operation`, `process_fr_sub_edit_rank_release_operat…`, `process_fr_sub_edit_delete_release_oper…`, `process_fr_main_edit_release_operation`, `UI_PB_FR_LIST_EDIT_Handler` +5 |
| `8072c660` | `Get_ListInfo` | 96 | Data: `ListInfo2OSD` | `frList_GetListNum` | `process_fr_sub_edit_delete_release_oper…`, `UI_PB_FR_LIST_EDIT_DELETE_Handler` |
| `8072c6c0` | `rankChange_ListInfo` | 200 | Data: `ListCHECKInfo` | `frList_GetListNum`, `clear_ListCHECKInfo` | `process_fr_sub_edit_rank_release_operat…`, `UI_PB_FR_LIST_EDIT_RANK_Handler` |
| `8072c788` | `UI_Get_ListInfo` | 48 |  | `frList_GetListNum` | — |
| `8072c7b8` | `FR_List_draw` | 540 | Data: `AutoClustering`, `islistmodify`, `FR_list_current_page` +4 | `For_UI_Get_SpecialList`, `IsTVConnected`, `DirectDrawYuvBuffer`, `I43_DisplayWindow`, `ConfigGet` | `FR_List_start`, `FR_List_autoclustering_on_off`, `FR_List_rank`, `FR_List_delete`, `FR_List_page_up_down` +2 |
| `8072c9d4` | `FR_List_start` | 176 | Data: `tv_offset_v`, `AutoClustering`, `FR_list_current_page` | `I43_SetMode`, `HCE_WaitForCoachMode`, `IsTVConnected`, `I43_SetParam`, `For_UI_FR_Get_Person_List` +1 | in a table: `PBProcessHandlerFunction` |
| `8072ca84` | `FR_List_back_to_pb` | 16 | Short; only call is to `FromWhereToPB`. Data: `uwFromWhereToPB` | `FromWhereToPB` | in a table: `FrEDITProcessHandlerFunction` |
| `8072ca94` | `fr_draw_black_image` | 132 | Data: `tv_offset_v` | `I43_SetGDA`, `I43_DrawShape` | `FR_List_autoclustering_on_off`, `FR_List_rank`, `FR_List_delete`, `FR_List_page_up_down`, `FR_List_modify` |
| `8072cb18` | `FR_List_autoclustering_on_off` | 112 | Data: `AutoClustering`, `FR_list_current_page` | `fr_draw_black_image`, `FR_List_draw` | in a table: `FrEDITProcessHandlerFunction` |
| `8072cb88` | `FR_List_rank` | 208 | Data: `FR_list_total_image`, `ListCHECKInfo`, `FR_list_current_page` | `FR_List_draw`, `For_UI_Modify_Priority`, `fr_draw_black_image` | in a table: `FrEDITProcessHandlerFunction` |
| `8072cc58` | `FR_List_delete` | 156 | Data: `FR_list_total_image`, `ListCHECKInfo`, `FR_list_current_page` | `For_UI_Delete_SpecialFace`, `For_UI_FR_Get_Person_List`, `fr_draw_black_image`, `FR_List_draw` | in a table: `FrEDITProcessHandlerFunction` |
| `8072ccf4` | `FR_List_page_up_down` | 180 | Data: `FR_list_current_page`, `FR_list_total_page` | `fr_draw_black_image`, `FR_List_draw` | in a table: `FrEDITProcessHandlerFunction` |
| `8072cda8` | `FR_List_modify` | 228 | Data: `islistmodify`, `FR_list_current_page`, `AutoClustering` | `fr_draw_black_image`, `FR_List_draw`, `For_UI_Modify_Prioirty_Ok`, `For_UI_FR_Get_Person_List`, `For_UI_Get_SpecialList` +1 | in a table: `FrEDITProcessHandlerFunction` |
| `8072ce8c` | `OTS_GetStatus` | 12 | Returns `gOTS+0x2` | — | `Check_Sh1Press_Return_Condition`, `AFSoundnMark`, `is_not_s1_exception`, `is_not_s2_exception`, `OTS_ControlThread` +4 |
| `8072ce98` | `OTS_GetSh1Action` | 12 | Returns `gSh1Action` | — | `is_not_s1_exception`, `OTS_ControlThread` |
| `8072cea4` | `is_not_s1_exception` | 184 | Data: `gCoachMode` | `OTS_GetStatus`, `GetHceStatus`, `AF_GetZoomStatus`, `UI_Get_Button_Draw_Status`, `OTS_GetSh1Action` +3 | — |
| `8072cf5c` | `is_not_s2_exception` | 36 | Short; only call is to `OTS_GetStatus` | `OTS_GetStatus` | — |
| `8072cf80` | `OTS_GetThrStat` | 12 | Returns `gOTS+0x6` | — | `OTS_DoAction`, `OTS_MainHandler` |
| `8072cf8c` | `OTS_SetStatus` | 12 | Sets `gOTS+0x2` | — | `Init_HceProc`, `CaptureImageSingle`, `OTS_DoAction`, `OTS_ControlThread`, `OTS_MainHandler` +1 |
| `8072cf98` | `OTS_GetReactThrStat` | 12 | Returns `gOTS+0x8` | — | — |
| `8072cfa4` | `OTS_SetThrStat` | 12 | Sets `gOTS+0x6` | — | `OTS_ControlThread` |
| `8072cfb0` | `OTS_SetReactThrStat` | 12 | Sets `gOTS+0x8` | — | — |
| `8072cfbc` | `OTS_GetOtsUnintEnabled` | 12 | Returns `gOTS+0xc` | — | `OTS_MainHandler` |
| `8072cfc8` | `OTS_SetOtsUnintEnabled` | 12 | Sets `gOTS+0xc` | — | `Init_HceProc` |
| `8072cfd4` | `OTS_GetOtsLockEnabled` | 12 | Returns `gOTS+0xd` | — | `Af_Get_SysInfo`, `OTS_ControlThread`, `OTS_UI_Draw` |
| `8072cfe0` | `OTS_SetOtsLockEnabled` | 12 | Sets `gOTS+0xd` | — | `CaptureImageSingle`, `OTS_ControlThread`, `OTS_MainHandler`, `HCE_ChangeHCEMode` |
| `8072cfec` | `OTS_SetSh1Action` | 12 | Sets `gSh1Action` | — | `CommonProcessForReleasedShutter1`, `Capture_Shutter1_APart` |
| `8072cff8` | `OTS_DoAction` | 288 | Data: `gOtsActionBlocked` | `SetHceStatus`, `AeS1Rel`, `M_DrawErrorMsg`, `OSDShowHandOff`, `I43_SendHCEMessage` +6 | `HCE_OnUserMsg` |
| `8072d118` | `OTS_GetInitPostion` | 44 | Data: `gOTS_Touch_Info` | — | `OTS_MainHandler`, `ui_osd_focus_window_draw_sw`, `OTS_UI_Draw_BG`, `ui_osd_one_touch_shooting`, `OTS_UI_Draw` |
| `8072d144` | `OTS_SetInitPostion` | 20 | Data: `gOTS_Touch_Info` | — | `Init_HceProc`, `CaptureImageSingle`, `OTS_ControlThread`, `OTS_MainHandler`, `HCE_ChangeHCEMode` |
| `8072d158` | `OTS_SetCountMode` | 12 | Sets `gOTS+0xa` | — | `Init_HceProc`, `OTS_MainHandler` |
| `8072d164` | `OTS_GetCountMode` | 12 | Returns `gOTS+0xa` | — | `OTS_ReachTriggerCount`, `OTS_ControlThread` |
| `8072d170` | `OTS_ReachTriggerCount` | 156 | Data: `gOTS_TicCount` | `OTS_GetCountMode`, `OTS_IsTouchPrevPostion`, `OTS_IsTouchInsideFDBox` | `OTS_ControlThread` |
| `8072d20c` | `OTS_Get_AFState` | 84 |  | `AeGetOutInfoAE_OUTINFO_SH1FLAG`, `Af_Get_OutInfo` | `OTS_PlayAFSound`, `ui_osd_one_touch_shooting` |
| `8072d260` | `OTS_AFSound` | 120 | Data: `bAfSoundStarted` | `ConfigGet`, `AudioComm_SoundOn`, `AudioComm_DirectPlayWav`, `HCE_WaitForMsg` | `OTS_PlayAFSound` |
| `8072d2d8` | `OTS_PlayAFSound` | 136 | Data: `sKeyBuff` | `ConfigGet`, `GetIsSoundFinished`, `OTS_Get_AFState`, `OTS_AFSound` | `AFSoundnMark` |
| `8072d360` | `OTS_GetTouchType` | 76 |  | `TSP_GetToUI` | `is_first_click`, `OTS_ControlThread`, `OTS_MainHandler` |
| `8072d3ac` | `is_first_click` | 36 | Short; only call is to `OTS_GetTouchType` | `OTS_GetTouchType` | — |
| `8072d3d0` | `OTS_ControlThread` | 796 | Data: `gOTS_Touch_Info`, `gSYSTEM`, `gCoachMode` +1 | `TSP_ThreadPause`, `OTS_SetThrStat`, `OTS_SetStatus`, `UI_Check_OTS_Enabled`, `OTS_IsTouchInsideOTSArea` +21 | via pointer: `OTS_MainHandler` |
| `8072d6ec` | `OTS_MainHandler` | 784 | Texts: `OTS_ControlThread`. Data: `gModeStatus`, `ots_fd_reactivate.0`, `gOTS_TicCount` | `OTS_GetOtsUnintEnabled`, `OTS_GetThrStat`, `OTS_IsTouchInsideOTSArea`, `OTS_GetStatus`, `I43_SendHCEMessage` +15 | `HceViewYUVManipulation` |
| `8072d9fc` | `HCE_Call` | 24 | Calls through a pointer | — | `HCE_PrimOnTimer`, `HCE_SecOnTimer`, `HCE_PrimOnButtonNotification`, `HCE_SecOnButtonNotification`, `HCE_ChangeHCEMode` +3 |
| `8072da14` | `HCE_Call1` | 28 | Calls through a pointer | — | — |
| `8072da30` | `HCE_Call2` | 36 | Calls through a pointer | — | — |
| `8072da54` | `I43_WaitForHceMsg` | 48 | Short; only call is to `HostGetMessage` | `HostGetMessage` | `FuncAf_Drv_MoveZoomStep_STS`, `Adj_OIS` |
| `8072da84` | `I43_SendMessage` | 16 | Short; only call is to `I43_SendHCEMessage` | `I43_SendHCEMessage` | `AfZoomDrv_SetZoomBrakePos`, `AfZoomDrv_WaitZoomRelease_STS`, `CHK_Zoom_Error`, `Zoom_Tracking_DRV` |
| `8072da94` | `SetDisplayOn` | 248 | Data: `bOnLCD`, `sSysSet`, `bTestCheckNoise_GeneralPowerOff` | `HCE_SetDisplayMode`, `GetHceStatus`, `Display_LCDOn`, `OsThreadSleepMS`, `Display_LCDOff` | `HCE_PCDestructor`, `ConnectComputer`, `HCE_PCConstructor`, `HCE_PlaybackConstructor`, `PM_Lcd` +5 |

## Shooting modes

259 functions, `807379f4` to `8073f260`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807379f4` | `WaitMsgDelay` | 108 |  | `I43_SendHCEMessage`, `OsThreadSleepMS`, `HCE_WaitForMsg` | `AeHWWait`, `TM_CaptureImage`, `TM_UserDelay` |
| `80737a60` | `HCE_WaitForTimerMsg` | 72 | Data: `uwCurrTimerId` | `HCE_WaitForMsg` | `AfLensDrv_MF_Interface`, `TM_CaptureImage`, `CaptureVideoClip`, `Capture_FlashCharge`, `Shutter1_Process` |
| `80737aa8` | `HCE_WaitForUserMsg` | 120 | Data: `gSYSTEM` | `HCE_WaitForMsg`, `I43_SendHCEMessage` | `Zoom_Backlash_STS`, `AfLensDrv_LensClose_STS`, `CaptureImage_MotionTimer` |
| `80737b20` | `HCE_WaitForCustomMsg` | 176 | Data: `gSYSTEM` | `HCE_WaitForMsg`, `I43_SendHCEMessage` | — |
| `80737bd0` | `HCE_WaitForCoachMode` | 72 | Data: `gCoachMode` | `HCE_WaitForMsg` | `HceMain`, `AeHWWaitForCameraMode`, `AwbReturnViewMode`, `AwbCwbCapturemode`, `PictCardCheck` +48 |
| `80737c18` | `HCE_CheckCoachMode` | 44 | Data: `gCoachMode` | `HCE_WaitForCoachMode` | `TM_CheckStrobe`, `CaptureImageContinuous`, `CaptureImage1ofAEB`, `CaptureImageSingle`, `HCE_OnUserMsg` |
| `80737c44` | `HceModeInit` | 96 | Data: `sSysSet`, `asHCEModes`, `gModeStatus` | `SetIsChangeMode`, `SetIsPowerOff`, `ConfigGet`, `ConfigRuntimeChange` | `Init_HmCreate` |
| `80737ca4` | `InitBootupMode` | 80 | Data: `asHCEModes`, `sSysSet` | — | `HCE_ChangeHCEMode4Bootup` |
| `80737cf4` | `HCE_SetVirtualHCEMode` | 268 | Texts: `mode index error!!- %d`. Data: `gModeStatus`, `sSysSet`, `wPictbridge` +1 | `ResetButtonBuff`, `fprintf` | `HceMain`, `ConnectComputer`, `HCE_PCConstructor`, `DCM_Control_Error`, `ViewImage_Touch` +88 |
| `80737e00` | `SetBootupMode` | 48 | Data: `gModeStatus` | `ConfigSet` | `HCE_ChangeHCEMode`, `CompleteBootup` |
| `80737e30` | `PowerOffCoach` | 584 | Texts: `>>power off1`. Data: `gTestInfo`, `gModeStatus`, `sKeyBuff` +5 | `SetCurrentModeStatus`, `DebugCheckPwrOff`, `Printf_FB`, `Get_LogFile_Write_Flag`, `FunctionLEDOn` +18 | `OIS_DownloadFW`, `ConnectComputer`, `HCE_PCConstructor`, `TM_Optional_PowerOFF`, `Init_HceProc` +12 |
| `80738078` | `HCE_CtrlModeChangeInMenu` | 52 | Data: `sSysSet` | `HCE_CtrlOsdInfo` | — |
| `807380ac` | `GetNextMode` | 36 | Short; only call is to `ConfigGet` | `ConfigGet` | — |
| `807380d0` | `GetNextCaptureMode` | 36 | Short; only call is to `ConfigGet` | `ConfigGet` | `Btn_PlayButtonProcessKey`, `Btn_Sh1OnPlaybackMode`, `Sh1ProcessChangeMode` |
| `807380f4` | `HCE_ChangeHCEMode` | 1268 | Changes the camera mode. Texts: `wait osd loading`. Data: `sCurrButtons`, `gModeStatus`, `gSYSTEM` +4 | `GetPreviousModeStatus`, `GetCurrentModeStatus`, `GetNextModeStatus`, `LogFile_Type_Mode`, `Flash_StopCharging` +24 | `HceMain`, `Cmd_ModeChange`, `TM_MainFCTSelectTV`, `TM_MainFCTCaptureVideoClip` |
| `807385e8` | `CompleteBootup` | 216 | Data: `S_info`, `gSYSTEM`, `gLogHeader` +2 | `ConfigGet`, `IsTVConnected`, `HCE_SetDisplayMode`, `SetHceStatus`, `GetCurrentModeStatus` +3 | `HCE_ChangeHCEMode4Bootup` |
| `807386c0` | `HCE_PowerOff` | 1664 | Powers off; with wide zoom and half-shutter held, it **erases settings and internal memory**. Data: `gTestInfo`, `gModeStatus`, `sSysSet` +12 | `FunctionLEDOn`, `SetCurrentModeStatus`, `GetCurrentModeStatus`, `IsSh1ButtonPressed`, `IsWideButtonPressed` +43 | `OIS_ReturntoCenter_2`, `HceMain`, `SeqforFlashTable`, `ProcessPowerBtnForUsbMode`, `CheckPowerOff` +30 |
| `80738d40` | `HCE_ChangeHCEMode4Bootup` | 2872 | Texts: `Front Display is currently`, `in demonstration mode.`, `' To exit : Shutter button` +1. Data: `sSysSet`, `S_info`, `gModeStatus` +16 | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `S_SetBootEvent`, `InitBootupMode`, `HCE_Call` +77 | `HceMain` |
| `80739878` | `HCE_BeautyShotInit` | 88 | Data: `first_check_pb_booted.0` | `GetCurrentModeStatus`, `LoadSystemSet`, `I43_GetParam` | in a table: `asHCEModes` |
| `807398d0` | `HCE_BeautyShotConstructor` | 64 | Data: `sSensorConfig`, `sSysSet` | `AeSetSystemSceneMode`, `ConfigGet`, `CaptureConstructor` | in a table: `asHCEModes` |
| `80739910` | `HCE_BeautyShotDestructor` | 8 | Short; only call is to `CaptureDestructor` | `CaptureDestructor` | in a table: `asHCEModes` |
| `80739918` | `HCE_OnBeautyShotProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psBeautyShotPrimLoop` |
| `80739920` | `HCE_OnBeautyShotSecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psBeautyShotSecLoop` |
| `80739928` | `HCE_PrimOnBeautyShotTimer` | 8 | Empty: does nothing | — | in a table: `psBeautyShotPrimLoop` |
| `80739930` | `HCE_SecOnBeautyShotTimer` | 8 | Empty: does nothing | — | in a table: `psBeautyShotSecLoop` |
| `80739938` | `CheckZoomStep4SuperMacro` | 252 | Data: `sSysSet`, `gModeStatus`, `gZoomStatus` +1 | `Af_Control_Main`, `SensorConfigView`, `SensorConfigCapture` | `CaptureConstructor`, `AviCaptureConstructor` |
| `80739a34` | `CaptureConstructor` | 1352 | Data: `gMenuOnScreen`, `gFuncOnScreen`, `gSYSTEM` +13 | `I43_SetParam`, `GetCurrentModeStatus`, `SetCaptureMode`, `ConfigButtonRepeatDelay`, `Init_CheckBattLv` +43 | `HCE_TestConstructor`, `HCE_BeautyShotConstructor`, `HCE_EasyConstructor`, `HCE_GuideConstructor`, `HCE_ProgramConstructor` +18 |
| `80739f7c` | `CaptureDestructor` | 884 | Texts: `[CaptureDestructor] start`, `<CaptureDestructor> 1`, `<CaptureDestructor> 2` +6. Data: `gModeStatus`, `ubShakeExpVar`, `voiceOnFlag` +6 | `TimingMark`, `OBJTracking_GetStatus`, `Sh1ButtonReleasedForCaptureMode`, `GetHceStatus`, `WaitBKGStoreComplete` +17 | `HCE_BeautyShotDestructor`, `HCE_EasyDestructor`, `HCE_GuideDestructor`, `HCE_ProgramDestructor`, `HCE_ManualDestructor` +17 |
| `8073a2f0` | `AviCaptureDestructor` | 348 | Data: `gMenuOnScreen`, `gModeStatus`, `gFullMode` +1 | `GetHceStatus`, `HCE_ClearAllMenus`, `CaptureVideoClip`, `SetSysVoiceMemo`, `I43_ConfigCapture` +4 | `HCE_VideoClipDestructor` |
| `8073a44c` | `ConfigMJPEGCapture` | 264 | Data: `sSysSet` | `I43_SetImageSize`, `I43_SetCompressionRatio`, `I43_ConfigCapture`, `I43_SetParamLong`, `ReCalcVideoTime` | — |
| `8073a554` | `ConfigMPEGCapture` | 620 | Texts: `ZORAN`, `udta`, `vndrZORAN`. Data: `uiCalibrationVideo`, `uiCalibrationAudio` | `I43_ConfigCapture`, `I43_ConfigMovie`, `DirectEnableMic`, `I43_SetParam`, `I43_ConfigCaptureEx` +4 | `SetVideoSize`, `SetFrameRate`, `SetStabilizer`, `AviCaptureConstructor` |
| `8073a7c0` | `AviCaptureConstructor` | 1144 | Data: `gSYSTEM`, `gMenuOnScreen`, `gFuncOnScreen` +10 | `GetCurrentModeStatus`, `SetCaptureMode`, `ConfigButtonRepeatDelay`, `Init_CheckBattLv`, `SetCoachMode` +29 | `HCE_VideoClipConstructor` |
| `8073ac38` | `GetOISStatus` | 180 | Data: `sSysSet`, `gModeStatus` | `GetSysIsOISEnable`, `GetSysSelfTimer`, `ConfigGet` | `LoadSystemSet` |
| `8073acec` | `LoadSystemSet` | 5792 | Data: `gSYSTEM`, `gModeStatus`, `sSysSet` +3 | `GetPreviousModeStatus`, `SetSysVoiceMemo`, `Set_Define_Cap_Resolution`, `FD_SetMode`, `FD_FRStatus` +20 | `HCE_ChangeHCEMode4Bootup`, `HCE_BeautyShotInit`, `HCE_EasyInit`, `HCE_GuideInit`, `HCE_ProgramInit` +19 |
| `8073c38c` | `HCE_EasyInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in a table: `asHCEModes` |
| `8073c3ac` | `HCE_EasyConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | in a table: `asHCEModes` |
| `8073c3c8` | `HCE_EasyDestructor` | 8 | Short; only call is to `CaptureDestructor` | `CaptureDestructor` | in a table: `asHCEModes` |
| `8073c3d0` | `Escape_1cut_ModeChange` | 8 | Empty: does nothing | — | — |
| `8073c3d8` | `HCE_OnEasyProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psEasyPrimLoop` |
| `8073c3e0` | `HCE_OnEasySecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psEasySecLoop` |
| `8073c3e8` | `HCE_PrimOnEasyTimer` | 8 | Empty: does nothing | — | in a table: `psEasyPrimLoop` |
| `8073c3f0` | `HCE_SecOnEasyTimer` | 8 | Empty: does nothing | — | in a table: `psEasySecLoop` |
| `8073c3f8` | `HCE_FunInit` | 8 | Empty: does nothing | — | — |
| `8073c400` | `HCE_FunConstructor` | 8 | Empty: does nothing | — | — |
| `8073c408` | `HCE_FunDestructor` | 8 | Empty: does nothing | — | — |
| `8073c410` | `HCE_OnFunProcessKeys` | 8 | Empty: does nothing | — | in a table: `psFunPrimLoop` |
| `8073c418` | `HCE_OnFunSecondaryKeys` | 8 | Empty: does nothing | — | in a table: `psFunSecLoop` |
| `8073c420` | `HCE_PrimOnFunTimer` | 8 | Empty: does nothing | — | in a table: `psFunPrimLoop` |
| `8073c428` | `HCE_SecOnFunTimer` | 8 | Empty: does nothing | — | in a table: `psFunSecLoop` |
| `8073c430` | `HCE_GuideInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in a table: `asHCEModes` |
| `8073c450` | `HCE_GuideConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | in a table: `asHCEModes` |
| `8073c46c` | `HCE_GuideDestructor` | 8 | Short; only call is to `CaptureDestructor` | `CaptureDestructor` | in a table: `asHCEModes` |
| `8073c474` | `HCE_OnGuideProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psGuidePrimLoop` |
| `8073c47c` | `HCE_OnGuideSecondaryKeys` | 8 | Empty: does nothing | — | in a table: `psGuideSecLoop` |
| `8073c484` | `HCE_PrimOnGuideTimer` | 8 | Empty: does nothing | — | in a table: `psGuidePrimLoop` |
| `8073c48c` | `HCE_SecOnGuideTimer` | 8 | Empty: does nothing | — | in a table: `psGuideSecLoop` |
| `8073c494` | `HCE_ProgramInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in a table: `asHCEModes` |
| `8073c4b4` | `HCE_ProgramConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | in a table: `asHCEModes` |
| `8073c4d0` | `HCE_ProgramDestructor` | 36 | Short; only call is to `CaptureDestructor`. Data: `bMDdelayNeeded` | `CaptureDestructor` | in a table: `asHCEModes` |
| `8073c4f4` | `HCE_OnProgramSecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psProgramSecLoop` |
| `8073c4fc` | `HCE_PrimOnProgramTimer` | 8 | Empty: does nothing | — | in a table: `psProgramPrimLoop` |
| `8073c504` | `HCE_SecOnProgramTimer` | 8 | Empty: does nothing | — | in a table: `psProgramSecLoop` |
| `8073c50c` | `HCE_OnProgramProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psProgramPrimLoop` |
| `8073c514` | `HCE_ManualInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | — |
| `8073c534` | `HCE_ManualConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | — |
| `8073c550` | `HCE_ManualDestructor` | 36 | Short; only call is to `CaptureDestructor`. Data: `bMDdelayNeeded` | `CaptureDestructor` | — |
| `8073c574` | `HCE_OnManualSecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psManualSecLoop` |
| `8073c57c` | `HCE_PrimOnManualTimer` | 8 | Empty: does nothing | — | in a table: `psManualPrimLoop` |
| `8073c584` | `HCE_SecOnManualTimer` | 8 | Empty: does nothing | — | in a table: `psManualSecLoop` |
| `8073c58c` | `HCE_OnManualProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psManualPrimLoop` |
| `8073c594` | `HCE_BacklightInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in a table: `asHCEModes` |
| `8073c5b4` | `HCE_BacklightConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | in a table: `asHCEModes` |
| `8073c5d0` | `HCE_BacklightDestructor` | 8 | Short; only call is to `CaptureDestructor` | `CaptureDestructor` | in a table: `asHCEModes` |
| `8073c5d8` | `HCE_OnBacklightProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psBacklightPrimLoop` |
| `8073c5e0` | `HCE_OnBacklightSecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psBacklightSecLoop` |
| `8073c5e8` | `HCE_PrimOnBacklightTimer` | 8 | Empty: does nothing | — | in a table: `psBacklightPrimLoop` |
| `8073c5f0` | `HCE_SecOnBacklightTimer` | 8 | Empty: does nothing | — | in a table: `psBacklightSecLoop` |
| `8073c5f8` | `HCE_BeachSnowInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in a table: `asHCEModes` |
| `8073c618` | `HCE_BeachSnowConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | in a table: `asHCEModes` |
| `8073c634` | `HCE_BeachSnowDestructor` | 8 | Short; only call is to `CaptureDestructor` | `CaptureDestructor` | in a table: `asHCEModes` |
| `8073c63c` | `HCE_OnBeachSnowProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psBeachSnowPrimLoop` |
| `8073c644` | `HCE_OnBeachSnowSecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psBeachSnowSecLoop` |
| `8073c64c` | `HCE_PrimOnBeachSnowTimer` | 8 | Empty: does nothing | — | in a table: `psBeachSnowPrimLoop` |
| `8073c654` | `HCE_SecOnBeachSnowTimer` | 8 | Empty: does nothing | — | in a table: `psBeachSnowSecLoop` |
| `8073c65c` | `HCE_ChildrenInit` | 88 | Data: `first_check_pb_booted.0` | `GetCurrentModeStatus`, `LoadSystemSet`, `I43_GetParam` | in a table: `asHCEModes` |
| `8073c6b4` | `HCE_ChildrenConstructor` | 48 | Data: `sSysSet` | `AeSetSystemSceneMode`, `ConfigGet`, `CaptureConstructor` | in a table: `asHCEModes` |
| `8073c6e4` | `HCE_ChildrenDestructor` | 8 | Short; only call is to `CaptureDestructor` | `CaptureDestructor` | in a table: `asHCEModes` |
| `8073c6ec` | `HCE_OnChildrenProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psChildrenPrimLoop` |
| `8073c6f4` | `HCE_OnChildrenSecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psChildrenSecLoop` |
| `8073c6fc` | `HCE_PrimOnChildrenTimer` | 8 | Empty: does nothing | — | in a table: `psChildrenPrimLoop` |
| `8073c704` | `HCE_SecOnChildrenTimer` | 8 | Empty: does nothing | — | in a table: `psChildrenSecLoop` |
| `8073c70c` | `HCE_Close_upInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in a table: `asHCEModes` |
| `8073c72c` | `HCE_Close_upConstructor` | 48 | Data: `sSysSet` | `AeSetSystemSceneMode`, `ConfigGet`, `CaptureConstructor` | in a table: `asHCEModes` |
| `8073c75c` | `HCE_Close_upDestructor` | 8 | Short; only call is to `CaptureDestructor` | `CaptureDestructor` | in a table: `asHCEModes` |
| `8073c764` | `HCE_OnClose_upProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psClose_upPrimLoop` |
| `8073c76c` | `HCE_OnClose_upSecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psClose_upSecLoop` |
| `8073c774` | `HCE_PrimOnClose_upTimer` | 8 | Empty: does nothing | — | in a table: `psClose_upPrimLoop` |
| `8073c77c` | `HCE_SecOnClose_upTimer` | 8 | Empty: does nothing | — | in a table: `psClose_upSecLoop` |
| `8073c784` | `HCE_DawnInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in a table: `asHCEModes` |
| `8073c7a4` | `HCE_DawnConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | in a table: `asHCEModes` |
| `8073c7c0` | `HCE_DawnDestructor` | 8 | Short; only call is to `CaptureDestructor` | `CaptureDestructor` | in a table: `asHCEModes` |
| `8073c7c8` | `HCE_OnDawnProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psDawnPrimLoop` |
| `8073c7d0` | `HCE_OnDawnSecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psDawnSecLoop` |
| `8073c7d8` | `HCE_PrimOnDawnTimer` | 8 | Empty: does nothing | — | in a table: `psDawnPrimLoop` |
| `8073c7e0` | `HCE_SecOnDawnTimer` | 8 | Empty: does nothing | — | in a table: `psDawnSecLoop` |
| `8073c7e8` | `HCE_FireworksInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in a table: `asHCEModes` |
| `8073c808` | `HCE_FireworksConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | in a table: `asHCEModes` |
| `8073c824` | `HCE_FireworksDestructor` | 8 | Short; only call is to `CaptureDestructor` | `CaptureDestructor` | in a table: `asHCEModes` |
| `8073c82c` | `HCE_OnFireworksProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psFireworksPrimLoop` |
| `8073c834` | `HCE_OnFireworksSecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psFireworksSecLoop` |
| `8073c83c` | `HCE_PrimOnFireworksTimer` | 8 | Empty: does nothing | — | in a table: `psFireworksPrimLoop` |
| `8073c844` | `HCE_SecOnFireworksTimer` | 8 | Empty: does nothing | — | in a table: `psFireworksSecLoop` |
| `8073c84c` | `HCE_FoodInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | — |
| `8073c86c` | `HCE_FoodConstructor` | 48 | Data: `sSysSet` | `AeSetSystemSceneMode`, `ConfigGet`, `CaptureConstructor` | — |
| `8073c89c` | `HCE_FoodDestructor` | 8 | Short; only call is to `CaptureDestructor` | `CaptureDestructor` | — |
| `8073c8a4` | `HCE_OnFoodProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psFoodPrimLoop` |
| `8073c8ac` | `HCE_OnFoodSecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psFoodSecLoop` |
| `8073c8b4` | `HCE_PrimOnFoodTimer` | 8 | Empty: does nothing | — | in a table: `psFoodPrimLoop` |
| `8073c8bc` | `HCE_SecOnFoodTimer` | 8 | Empty: does nothing | — | in a table: `psFoodSecLoop` |
| `8073c8c4` | `HCE_LandscapeInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in a table: `asHCEModes` |
| `8073c8e4` | `HCE_LandscapeConstructor` | 48 | Data: `sSysSet` | `AeSetSystemSceneMode`, `ConfigGet`, `CaptureConstructor` | in a table: `asHCEModes` |
| `8073c914` | `HCE_LandscapeDestructor` | 8 | Short; only call is to `CaptureDestructor` | `CaptureDestructor` | in a table: `asHCEModes` |
| `8073c91c` | `HCE_OnLandscapeProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psLandscapePrimLoop` |
| `8073c924` | `HCE_OnLandscapeSecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psLandscapeSecLoop` |
| `8073c92c` | `HCE_PrimOnLandscapeTimer` | 8 | Empty: does nothing | — | in a table: `psLandscapePrimLoop` |
| `8073c934` | `HCE_SecOnLandscapeTimer` | 8 | Empty: does nothing | — | in a table: `psLandscapeSecLoop` |
| `8073c93c` | `HCE_NightSceneInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in a table: `asHCEModes` |
| `8073c95c` | `HCE_NightSceneConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | in a table: `asHCEModes` |
| `8073c978` | `HCE_NightSceneDestructor` | 8 | Short; only call is to `CaptureDestructor` | `CaptureDestructor` | in a table: `asHCEModes` |
| `8073c980` | `HCE_OnNightSceneProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psNightScenePrimLoop` |
| `8073c988` | `HCE_OnNightSceneSecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psNightSceneSecLoop` |
| `8073c990` | `HCE_PrimOnNightSceneTimer` | 8 | Empty: does nothing | — | in a table: `psNightScenePrimLoop` |
| `8073c998` | `HCE_SecOnNightSceneTimer` | 8 | Empty: does nothing | — | in a table: `psNightSceneSecLoop` |
| `8073c9a0` | `HCE_PortSceneInit` | 88 | Data: `first_check_pb_booted.0` | `GetCurrentModeStatus`, `LoadSystemSet`, `I43_GetParam` | in a table: `asHCEModes` |
| `8073c9f8` | `HCE_PortSceneConstructor` | 48 | Data: `sSysSet` | `AeSetSystemSceneMode`, `ConfigGet`, `CaptureConstructor` | in a table: `asHCEModes` |
| `8073ca28` | `HCE_PortSceneDestructor` | 8 | Short; only call is to `CaptureDestructor` | `CaptureDestructor` | in a table: `asHCEModes` |
| `8073ca30` | `HCE_OnPortSceneProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psPortScenePrimLoop` |
| `8073ca38` | `HCE_OnPortSceneSecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psPortSceneSecLoop` |
| `8073ca40` | `HCE_PrimOnPortSceneTimer` | 8 | Empty: does nothing | — | in a table: `psPortScenePrimLoop` |
| `8073ca48` | `HCE_SecOnPortSceneTimer` | 8 | Empty: does nothing | — | in a table: `psPortSceneSecLoop` |
| `8073ca50` | `HCE_RestaurantInit` | 88 | Data: `first_check_pb_booted.0` | `GetCurrentModeStatus`, `LoadSystemSet`, `I43_GetParam` | — |
| `8073caa8` | `HCE_RestaurantConstructor` | 48 | Data: `sSysSet` | `AeSetSystemSceneMode`, `ConfigGet`, `CaptureConstructor` | — |
| `8073cad8` | `HCE_RestaurantDestructor` | 52 | Data: `sSysSet`, `sSceneSpecialSet` | `CaptureDestructor` | — |
| `8073cb0c` | `HCE_OnRestaurantProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psRestaurantPrimLoop` |
| `8073cb14` | `HCE_OnRestaurantSecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psRestaurantSecLoop` |
| `8073cb1c` | `HCE_PrimOnRestaurantTimer` | 8 | Empty: does nothing | — | in a table: `psRestaurantPrimLoop` |
| `8073cb24` | `HCE_SecOnRestaurantTimer` | 8 | Empty: does nothing | — | in a table: `psRestaurantSecLoop` |
| `8073cb2c` | `HCE_AngleShotInit` | 88 | Data: `first_check_pb_booted.0` | `GetCurrentModeStatus`, `LoadSystemSet`, `I43_GetParam` | in a table: `asHCEModes` |
| `8073cb84` | `GetAngleShotStatus` | 12 | Returns `gAngleDisplayed` | — | `HceMain`, `HceCaptureYUVManipulation`, `Btn_PowerButtonProcessKey`, `CaptureImageSingle`, `GetAngleGuideState` +5 |
| `8073cb90` | `SetAngleShotStatus` | 12 | Sets `gAngleDisplayed` | — | `HceMain`, `HCE_WaitForMsg`, `ViewAngleshotSec`, `ViewAngleshot`, `DestroyAngleshot` +3 |
| `8073cb9c` | `HCE_OnAngleShotProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psAngleShotPrimLoop` |
| `8073cba4` | `HCE_OnAngleShotSecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psAngleShotSecLoop` |
| `8073cbac` | `HCE_PrimOnAngleShotTimer` | 8 | Empty: does nothing | — | in a table: `psAngleShotPrimLoop` |
| `8073cbb4` | `HCE_SecOnAngleShotTimer` | 8 | Empty: does nothing | — | in a table: `psAngleShotSecLoop` |
| `8073cbbc` | `ViewAngleshotSec` | 96 |  | `I43_PipLayerShow`, `I43_PipModeActivate`, `SetAngleShotStatus` | `HceMain`, `Btn_PowerButtonProcessKey`, `CaptureImageSingle`, `SetSize`, `HCE_WaitForMsg` +2 |
| `8073cc1c` | `ViewAngleshot` | 96 |  | `I43_PipLayerShow`, `I43_PipModeActivate`, `SetAngleShotStatus` | `Btn_PowerButtonProcessKey`, `CaptureImageSingle`, `SetSize`, `HCE_AngleShotDestructor`, `HCE_AngleShotConstructor` +1 |
| `8073cc7c` | `DestroyAngleshot` | 76 |  | `I43_PipLayerShow`, `I43_PipModeActivate`, `I43_PipLayerDestroy`, `SetAngleShotStatus` | `Btn_PowerButtonProcessKey`, `HCE_AngleShotDestructor`, `CreateAngleShot`, `UI_preview_main_handler` |
| `8073ccc8` | `HCE_AngleShotDestructor` | 192 | Data: `sSysSet`, `sSceneSpecialSet`, `gModeStatus` | `CaptureDestructor`, `GetAngleShotStatus`, `DestroyAngleshot`, `ViewAngleshot`, `ViewAngleshotSec` +1 | in a table: `asHCEModes` |
| `8073cd88` | `GetAngleShotWidth` | 36 | Data: `sCurrButtons`, `gAngleShotWidth` | — | `HceMain`, `HCE_WaitForMsg`, `CreateAngleShot` |
| `8073cdac` | `GetAngleShotHeight` | 36 | Data: `sCurrButtons`, `gAngleShotHeight` | — | `HceMain`, `HCE_WaitForMsg`, `CreateAngleShot` |
| `8073cdd0` | `SetCaptureEffectAngleShot` | 116 |  | `I43_PipSetAttrib` | `HceMain`, `HCE_WaitForMsg`, `CreateAngleShot` |
| `8073ce44` | `CreateAngleShot` | 504 |  | `DestroyAngleshot`, `OsThreadSleepMS`, `GetAngleShotWidth`, `GetAngleShotHeight`, `I43_PipLayerCreate` +6 | `SetSize`, `HCE_AngleShotConstructor`, `UI_preview_main_handler` |
| `8073d03c` | `HCE_AngleShotConstructor` | 136 | Data: `sSysSet`, `gModeStatus` | `AeSetSystemSceneMode`, `ConfigGet`, `CaptureConstructor`, `GetAngleShotStatus`, `CreateAngleShot` +2 | in a table: `asHCEModes` |
| `8073d0c4` | `HCE_SelfshotInit` | 88 | Data: `first_check_pb_booted.0` | `GetCurrentModeStatus`, `LoadSystemSet`, `I43_GetParam` | in a table: `asHCEModes` |
| `8073d11c` | `HCE_SelfshotConstructor` | 48 | Data: `sSysSet` | `AeSetSystemSceneMode`, `ConfigGet`, `CaptureConstructor` | in a table: `asHCEModes` |
| `8073d14c` | `HCE_SelfshotDestructor` | 52 | Data: `sSysSet`, `sSceneSpecialSet` | `CaptureDestructor` | in a table: `asHCEModes` |
| `8073d180` | `HCE_OnSelfshotProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psSelfshotPrimLoop` |
| `8073d188` | `HCE_OnSelfshotSecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psSelfshotSecLoop` |
| `8073d190` | `HCE_PrimOnSelfshotTimer` | 8 | Empty: does nothing | — | in a table: `psSelfshotPrimLoop` |
| `8073d198` | `HCE_SecOnSelfshotTimer` | 8 | Empty: does nothing | — | in a table: `psSelfshotSecLoop` |
| `8073d1a0` | `HCE_SunsetInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in a table: `asHCEModes` |
| `8073d1c0` | `HCE_SunsetConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | in a table: `asHCEModes` |
| `8073d1dc` | `HCE_SunsetDestructor` | 8 | Short; only call is to `CaptureDestructor` | `CaptureDestructor` | in a table: `asHCEModes` |
| `8073d1e4` | `HCE_OnSunsetProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psSunsetPrimLoop` |
| `8073d1ec` | `HCE_OnSunsetSecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psSunsetSecLoop` |
| `8073d1f4` | `HCE_PrimOnSunsetTimer` | 8 | Empty: does nothing | — | in a table: `psSunsetPrimLoop` |
| `8073d1fc` | `HCE_SecOnSunsetTimer` | 8 | Empty: does nothing | — | in a table: `psSunsetSecLoop` |
| `8073d204` | `HCE_TextInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in a table: `asHCEModes` |
| `8073d224` | `HCE_TextConstructor` | 28 |  | `AeSetSystemSceneMode`, `CaptureConstructor` | in a table: `asHCEModes` |
| `8073d240` | `HCE_TextDestructor` | 8 | Short; only call is to `CaptureDestructor` | `CaptureDestructor` | in a table: `asHCEModes` |
| `8073d248` | `HCE_OnTextProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psTextPrimLoop` |
| `8073d250` | `HCE_OnTextSecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psTextSecLoop` |
| `8073d258` | `HCE_PrimOnTextTimer` | 8 | Empty: does nothing | — | in a table: `psTextPrimLoop` |
| `8073d260` | `HCE_SecOnTextTimer` | 8 | Empty: does nothing | — | in a table: `psTextSecLoop` |
| `8073d268` | `HCE_SetupInit` | 8 | Empty: does nothing | — | in a table: `asHCEModes` |
| `8073d270` | `Set_Reset_Status` | 40 | Data: `gModeStatus`, `bResetDone` | — | `SetResetAll`, `HCE_SetupDestructor` |
| `8073d298` | `HCE_SetupDestructor` | 976 | Data: `gModeStatus`, `isMenuButtonPass`, `gSYSTEM` +4 | `GetNextModeStatus`, `DestroyBG`, `PWTouchClearScreen`, `GetSysVoiceMemo`, `SetSysVoiceMemo` +12 | in a table: `asHCEModes` |
| `8073d668` | `HCE_OnSetupProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psSetupPrimLoop` |
| `8073d670` | `HCE_OnSetupSecondaryKeys` | 8 | Empty: does nothing | — | in a table: `psSetupSecLoop` |
| `8073d678` | `HCE_GetPreModeOfSetup` | 12 | Returns `gPreModeOfMenuMode` | — | `LoadSystemSet` |
| `8073d684` | `Button_Enable_Status` | 8 | Short; only call is to `Hce_ButtonEnable` | `Hce_ButtonEnable` | `HCE_SetupConstructor` |
| `8073d68c` | `HCE_SetupConstructor` | 536 | Texts: `[HCE_SetupConstructor] start`, `<HCE_SetupConstructor> 1`, `<HCE_SetupConstructor> 2` +6. Data: `gModeStatus`, `gPreModeOfMenuMode`, `bCheck_OSD_Language` +4 | `TimingMark`, `UI_Set_Capture_State`, `UI_Set_Setup_State`, `UI_Check_OSD_Language`, `Button_Enable_Status` +7 | in a table: `asHCEModes` |
| `8073d8a4` | `HCE_SetupTestInit` | 8 | Empty: does nothing | — | in a table: `asHCEModes` |
| `8073d8ac` | `HCE_SetupTestConstructor` | 292 | Texts: `B:\JPEG\BLACK.JPG`. Data: `gModeStatus`, `sCurrButtons`, `sSysSet` | `LogFile_Type_Factory_Reset`, `PwmTimerLedEnable`, `ConfigGet`, `ConfigSet`, `GetSysLanguage` +14 | in a table: `asHCEModes` |
| `8073d9d0` | `HCE_SetupTestDestructor` | 132 | Data: `gModeStatus`, `sSysSet` | `LogFile_Type_Factory_Reset`, `ConfigGet`, `SetIsGoThroughIdle` | in a table: `asHCEModes` |
| `8073da54` | `HCE_OnSetupTestProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psSetupTestPrimLoop` |
| `8073da5c` | `HCE_OnSetupTestSecondaryKeys` | 8 | Empty: does nothing | — | in a table: `psSetupTestSecLoop` |
| `8073da64` | `HCE_ShakeFreeInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in a table: `asHCEModes` |
| `8073da84` | `Set_ShakeFree_Status` | 12 | Sets `bShakeFree_Status` | — | `HCE_ShakeFreeConstructor`, `HCE_ShakeFreeDestructor` |
| `8073da90` | `HCE_ShakeFreeConstructor` | 88 | Data: `ubASRShakeCk`, `ubHandShakeWarning`, `ubShakeExpVar` | `AeSetSystemSceneMode`, `CaptureConstructor`, `Set_ShakeFree_Status` | in a table: `asHCEModes` |
| `8073dae8` | `Power_Dial_Playback_OnWiseShot` | 160 | Data: `gModeStatus`, `WiseShotCount` | `HCE_SetDisplayMode`, `OSDClearScreen`, `OsThreadSleepMS`, `ConfigGet` | `BatteryExceptionHandler`, `HCE_ShakeFreeDestructor`, `PowerOffBatteryLock`, `SystemTimer` |
| `8073db88` | `HCE_ShakeFreeDestructor` | 212 | Data: `gModeStatus`, `bVoiceMemoOnWiseShot`, `bMDdelayNeeded` +2 | `ConfigGet`, `Set_ShakeFree_Status`, `CaptureDestructor`, `SetSysVoiceMemo`, `Power_Dial_Playback_OnWiseShot` | in a table: `asHCEModes` |
| `8073dcd4` | `HCE_OnShakeFreeProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psShakeFreePrimLoop` |
| `8073dcdc` | `HCE_OnShakeFreeSecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psShakeFreeSecLoop` |
| `8073dce4` | `HCE_PrimOnShakeFreeTimer` | 8 | Empty: does nothing | — | in a table: `psShakeFreePrimLoop` |
| `8073dcec` | `HCE_SecOnShakeFreeTimer` | 8 | Empty: does nothing | — | in a table: `psShakeFreeSecLoop` |
| `8073dcf4` | `Get_ShakeFree_Status` | 12 | Returns `bShakeFree_Status` | — | `GetShakeFreeStatus`, `SystemTimer` |
| `8073dd00` | `HCE_SmartAutoInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in a table: `asHCEModes` |
| `8073dd20` | `SmartAuto_SetStatus` | 12 | Sets `gSmartAutoStatus` | — | `AeSetSmartAutoS1`, `AeSetSmartAutoS1Rel`, `Capture_Shutter2`, `HCE_SmartAutoDestructor`, `SmartAuto_ExceptionForUI` |
| `8073dd2c` | `HCE_OnSmartAutoProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psSmartAutoPrimLoop` |
| `8073dd34` | `HCE_OnSmartAutoSecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psSmartAutoSecLoop` |
| `8073dd3c` | `HCE_PrimOnSmartAutoTimer` | 8 | Empty: does nothing | — | in a table: `psSmartAutoPrimLoop` |
| `8073dd44` | `HCE_SecOnSmartAutoTimer` | 8 | Empty: does nothing | — | in a table: `psSmartAutoSecLoop` |
| `8073dd4c` | `SmartAuto_GetStatus` | 12 | Returns `gSmartAutoStatus` | — | `HceViewYUVManipulation`, `AeIsSmartAutoPreview`, `UI_Draw_SmartAuto_Return_Condition`, `SmartAuto_SetScene_OnPreview`, `SmartAuto_SetScene_ForActionByMsg` +4 |
| `8073dd58` | `UI_Draw_SmartAuto_Return_Condition` | 108 | Data: `gModeStatus` | `SmartAuto_GetStatus`, `AF_GetZoomStatus`, `Air_UI_Get_Action_State` | — |
| `8073ddc4` | `SmartAuto_SetScene_OnPreview` | 232 | Texts: `current_mode :: %d`. Data: `gModeStatus`, `gSmartAutoMode`, `current_cnt.4` | `SmartAuto_GetStatus`, `ADS_GetPreviewScene_GUI`, `AF_GetZoomStatus`, `Air_UI_Get_Action_State`, `Printf_B` +1 | `HceViewYUVManipulation` |
| `8073deac` | `SmartAuto_SetScene_OnSh1` | 128 | Texts: `SmartAuto_SetScene_OnSh1`, `%s smartauto_mode: %d`. Data: `bLCD_show`, `gSmartAutoMode` | `ADS_GetS1Scene_GUI`, `Printf_B`, `UI_Draw_Capture`, `GetSysOSDInfo` | `Capture_Shutter1_APart` |
| `8073df2c` | `SmartAuto_SetSubSmartModeByMsg` | 36 | Data: `gSmartAutoTripodActionState` | `HCE_SendUIMsg` | `SmartAuto_SetScene_ForActionByMsg`, `SmartAuto_SetScene_ForTripodByMsg` |
| `8073df50` | `SmartAuto_SetScene_ForActionByMsg` | 232 | Data: `gModeStatus` | `SmartAuto_GetStatus`, `SmartAuto_SetSubSmartModeByMsg`, `ADS_GetPreviewAddScene_GUI`, `AF_GetZoomStatus`, `Air_UI_Get_Action_State` +1 | `SmartAuto_SetScene_ForTripodByMsg` |
| `8073e038` | `SmartAuto_SetScene_ForTripodByMsg` | 348 | Data: `gModeStatus`, `gSmartAutoMode`, `current_cnt.0` +1 | `SmartAuto_GetStatus`, `SmartAuto_SetSubSmartModeByMsg`, `SmartAuto_SetScene_ForActionByMsg`, `GetSysSelfTimer`, `AF_GetZoomStatus` +3 | — |
| `8073e194` | `SmartAuto_GetSmartMode` | 12 | Returns `gSmartAutoMode` | — | `OSD_Get_System_Smart_Auto_State`, `OSD_Get_Data_Smart_Auto_Portrait_Mode` |
| `8073e1a0` | `SmartAuto_GetSubSmartMode` | 12 | Returns `gSmartAutoTripodActionState` | — | `OSD_Get_System_Smart_Auto_Sub_State` |
| `8073e1ac` | `SmartAuto_SetSubSmartMode` | 32 | Data: `gSmartAutoTripodActionState` | `UI_Draw_Smartauto_Action_Icon` | `SmartAuto_InitScene_ForTripodAction`, `SmartAuto_SetScene_ForAction`, `SmartAuto_SetScene_ForTripod` |
| `8073e1cc` | `SmartAuto_InitScene_ForTripodAction` | 8 | Short; only call is to `SmartAuto_SetSubSmartMode` | `SmartAuto_SetSubSmartMode` | `AeSetSmartAutoS1Rel` |
| `8073e1d4` | `SmartAuto_SetScene_ForAction` | 156 | Data: `gSmartAutoMode` | `SmartAuto_GetStatus`, `SmartAuto_SetSubSmartMode`, `ADS_GetPreviewAddScene_GUI`, `ADS_GetS1AddScene_GUI`, `ADS_GetS2Scene_GUI` | `Capture_Shutter2`, `SmartAuto_SetScene_ForTripod` |
| `8073e270` | `SmartAuto_SetScene_ForTripod` | 464 | Data: `gModeStatus`, `gSmartAutoMode`, `gSYSTEM` +2 | `SmartAuto_GetStatus`, `GetSysSelfTimer`, `AF_GetZoomStatus`, `Air_UI_Get_Action_State`, `SmartAuto_SetSubSmartMode` +7 | `HceViewYUVManipulation`, `AeSetSmartAutoS1` |
| `8073e440` | `SmartAuto_Init` | 72 | Data: `gIsInitForSmartAuto` | `ADS_StartSceneDetection` | `HCE_SmartAutoConstructor` |
| `8073e488` | `HCE_SmartAutoConstructor` | 72 | Data: `sSensorConfig`, `sSysSet` | `AeSetSystemSceneMode`, `ConfigGet`, `CaptureConstructor`, `SmartAuto_Init` | in a table: `asHCEModes` |
| `8073e4d0` | `SmartAuto_Uninit` | 72 | Data: `gIsInitForSmartAuto` | `IsSmartAutoRunning`, `ADS_EndSceneDetection` | `HCE_SmartAutoDestructor` |
| `8073e518` | `HCE_SmartAutoDestructor` | 112 | Data: `sSysSet`, `sSceneSpecialSet`, `gIsInitForSmartAuto` +3 | `SmartAuto_SetStatus`, `CaptureDestructor`, `SmartAuto_Uninit` | in a table: `asHCEModes` |
| `8073e588` | `SmartAuto_SceneDetectOnPreview` | 8 | Short; only call is to `ADS_DetectPreviewMain` | `ADS_DetectPreviewMain` | `AeSmartAuto_SceneDetectOnPreview` |
| `8073e590` | `SmartAuto_SceneDetectOnSh1` | 8 | Short; only call is to `ADS_DetectS1Main` | `ADS_DetectS1Main` | `AeSetSmartAutoS1` |
| `8073e598` | `SmartAuto_ActionTripodOnSh1Press` | 8 | Short; only call is to `ADS_ActionTripod_S1_Press` | `ADS_ActionTripod_S1_Press` | `AeSmartAuto_ActionTripodOnSh1Press` |
| `8073e5a0` | `SmartAuto_ActionTripodOnSh1Release` | 8 | Short; only call is to `ADS_ActionTripod_S1_Release` | `ADS_ActionTripod_S1_Release` | `Sh1ButtonReleasedForCaptureMode` |
| `8073e5a8` | `SmartAuto_ActionTripod_ProcessOnPreview` | 8 | Short; only call is to `ADS_ActionTripod_Preview_Process` | `ADS_ActionTripod_Preview_Process` | `HceViewYUVManipulation` |
| `8073e5b0` | `SmartAuto_ActionTripod_ProcessOnSh2` | 8 | Short; only call is to `ADS_ActionTripod_S2_Process` | `ADS_ActionTripod_S2_Process` | `Capture_Shutter2` |
| `8073e5b8` | `SmartAuto_MacroDetection_RetunFD` | 8 | Empty: does nothing | — | — |
| `8073e5c0` | `SmartAuto_MacroDetection_Create` | 64 |  | `Af_CheckSmartAutoMode`, `Af_ADS_Caf_SetDoCAF`, `Af_Control_Main` | `HCE_ChangeHCEMode4Bootup`, `CaptureConstructor` |
| `8073e600` | `SmartAuto_MacroDetection_Destroy` | 36 |  | `Af_Control_Main`, `Af_ADS_Caf_SetDoCAF` | `CaptureDestructor` |
| `8073e624` | `SmartAuto_MacroDetection_SetAFWnd` | 8 | Empty: does nothing | — | `CaptureConstructor` |
| `8073e62c` | `SmartAuto_MacroDetection_Botton_Proc` | 116 | Data: `AF_bOpenFinish` | `Af_CheckSmartAutoMode`, `Af_ADS_Caf_SetDoCAF`, `Af_Control_Main` | `TeleButtonPressedForCaptureMode`, `TeleButtonReleasedForCaptureMode`, `WideButtonPressedForCaptureMode`, `WideButtonReleasedForCaptureMode`, `Sh1ButtonReleasedForCaptureMode` +3 |
| `8073e6a0` | `SmartAuto_MacroDetection_CAF_Run` | 8 | Empty: does nothing | — | `HceMain` |
| `8073e6a8` | `SmartAuto_ExceptionForUI` | 404 | Data: `gModeStatus`, `sTouch_Info`, `pause_step` | `UI_Get_Function_State`, `SmartAuto_GetStatus`, `SmartAuto_SetStatus`, `UI_Get_Function_Item` | `HceMain`, `PrimaryButtonHandler` |
| `8073e83c` | `HCE_VideoClipInit` | 32 |  | `GetCurrentModeStatus`, `LoadSystemSet` | in a table: `asHCEModes` |
| `8073e85c` | `HCE_VideoClipConstructor` | 140 | Data: `uVideoFrameRateValue` | `AeSetSystemSceneMode`, `ConfigGet`, `I43_SetParam`, `AviCaptureConstructor` | in a table: `asHCEModes` |
| `8073e8e8` | `HCE_VideoClipDestructor` | 32 |  | `I43_SetParam`, `AviCaptureDestructor` | in a table: `asHCEModes` |
| `8073e908` | `HCE_OnVideoClipProcessKeys` | 8 | Short; only call is to `PrimaryButtonHandler` | `PrimaryButtonHandler` | in a table: `psVideoClipPrimLoop` |
| `8073e910` | `HCE_OnVideoClipSecondaryKeys` | 8 | Short; only call is to `SecondaryButtonHandler` | `SecondaryButtonHandler` | in a table: `psVideoClipSecLoop` |
| `8073e918` | `HCE_PrimOnVideoClipTimer` | 8 | Empty: does nothing | — | in a table: `psVideoClipPrimLoop` |
| `8073e920` | `HCE_SecOnVideoClipTimer` | 8 | Empty: does nothing | — | in a table: `psVideoClipSecLoop` |
| `8073e928` | `HCE_VoiceRECInit` | 8 | Empty: does nothing | — | in a table: `asHCEModes` |
| `8073e930` | `HCE_VoiceRECConstructor` | 264 | Data: `gCoachMode`, `gCurrentError`, `sSysSet` | `OSDClearScreen`, `ConfigButtonRepeatDelay`, `SetHceStatus`, `OIS_VoiceRecStart`, `RemainWaveTimeCalc` +7 | in a table: `asHCEModes` |
| `8073ea38` | `HCE_VoiceRECDestructor` | 304 |  | `OIS_VoiceRecEnd`, `GetHceStatus`, `HCE_SetDisplayMode`, `OsThreadSleepMS`, `OSDClearPlayBar` +12 | in a table: `asHCEModes` |
| `8073ec0c` | `HCE_OnVoiceRECProcessKeys` | 852 | Data: `sActionButtons`, `sCurrButtons`, `stop_complete.0` +3 | `GetHceStatus`, `stop_voice_recording`, `AudioComm_CtrlMicMute`, `GetCurrentModeStatus`, `LogFile_Type_Record_Stop` +17 | in a table: `psVoiceRECPrimLoop` |
| `8073ef60` | `VoiceSh1Pressed` | 452 | Data: `gExError`, `sSMediaStatus`, `sSysSet` +1 | `GetHceStatus`, `GetIsSoundFinished`, `SetHceStatus`, `I43_SetTimer`, `AuidoComm_RecordStop` +7 | — |
| `8073f124` | `VoiceSh2Pressed` | 300 | Data: `sKeyBuff`, `bWDMPCmode`, `gExError` +1 | `GetHceStatus`, `AudioComm_CtrlMicMute`, `AudioComm_CtrlMicPower`, `OsThreadSleepMS`, `IsSh2ButtonPressed` +9 | — |
| `8073f250` | `HCE_OnVoiceRECSecondaryKeys` | 8 | Empty: does nothing | — | in a table: `psVoiceRECSecLoop` |
| `8073f258` | `HCE_PrimOnVoiceRECTimer` | 8 | Empty: does nothing | — | in a table: `psVoiceRECPrimLoop` |
| `8073f260` | `HCE_SecOnVoiceRECTimer` | 8 | Empty: does nothing | — | in a table: `psVoiceRECSecLoop` |
