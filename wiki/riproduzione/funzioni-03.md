# Photo playback and editing: functions, part 3 of 3

[Home](../README.md) · [Photo playback and editing](README.md) · [previous](funzioni-02.md)

## Between Hce/Playback/Touch/UI/PlaybackControl.c and Hce/System/Columbus/Production/PM\_Command.c

134 functions, `803506f0` to `80352008`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `803506f0` | `Make_BlackBlock` | 252 |  | `memcpy`, `OsThreadSleepMS` | `Slideshow_Timer`, `Slideshow_Start`, `Draw_BlindEffect`, `SlideEffect_DrawFrameZoom`, `SlideEffect_DrawZoom` +1 |
| `803507ec` | `MemoryCopy_Block` | 196 |  | `memcpy` | `Show_ViewBuffer` |
| `803508b0` | `MemoryCopy_Threshold` | 160 |  | — | — |
| `80350950` | `Direct_MemoryCopy` | 76 |  | `DirectDmaBlockCopy` | `copy_to_animation_buffer`, `slide_effect`, `Animation_Draw_Fast`, `zoom_effect`, `Show_ViewBuffer` +5 |
| `8035099c` | `Copy_Memory` | 8 | Short; only call is to `memcpy` | `memcpy` | — |
| `803509a4` | `Copy_BlockMemory` | 144 |  | `memcpy` | `ImageScaleYUV` |
| `80350a34` | `SetIDLEMode` | 60 | Data: `gCoachMode` | `I43_SetMode`, `HCE_WaitForCoachMode` | `ViewImage_SetScreen`, `Rotate_Handler_Enter`, `AVI_Trimming`, `control_avi`, `HCE_PAviDestructor` +1 |
| `80350a70` | `SetMenuMode` | 88 |  | `I43_SetParam`, `I43_SetMode`, `HCE_WaitForCoachMode`, `I43_GetParam` | `HCE_VoiceRECConstructor` |
| `80350ac8` | `Check_LongKey` | 232 |  | `OsThreadSleepMS`, `CheckADCPressedButton` | `speed_search` |
| `80350bb0` | `PB_SetDisplayMode` | 8 | Short; only call is to `HCE_SetDisplayMode` | `HCE_SetDisplayMode` | `Category_Process`, `HCE_ViewImageDestructor`, `HCE_OnViewImageProcessKeys`, `HCE_ViewImageConstructor`, `Resize_Handler_Enter` +45 |
| `80350bb8` | `PB_LED_ON` | 108 |  | `SetHceStatus`, `PwmTimerLedEnable`, `SetSystemTimer`, `UI_ErrorMsg` | `RedEye_Fix_MenuHandler`, `Category_Process`, `DCM_Create`, `ViewImage_Menu_Handler`, `ViewImage_NextPage` +24 |
| `80350c24` | `PB_LED_OFF` | 88 | Data: `wPictbridge` | `SetHceStatus`, `PwmTimerLedDisable`, `UI_ErrorMsg`, `SetSystemTimer` | `RedEye_Fix_MenuHandler`, `Category_Process`, `DCM_Create`, `ViewImage_Menu_Handler`, `ViewImage_NextPage` +25 |
| `80350c7c` | `IsCardAvailable` | 352 | Data: `card_space`, `movie_edit`, `sSMediaStatus` +1 | `GetMediaStatus`, `I43_GetFileAttributes`, `GetSpaceLeft`, `Resize_SaveFileSize`, `GetSpaceLeft4DPOF` +2 | `DPOF_Save`, `IsCardCheckStatus`, `Card_Full_Lock_Check` |
| `80350ddc` | `CheckDirectUsbConnected` | 100 | Data: `bWDMPCmode` | `IsUsbConnected`, `SetIsModeChangeDone`, `SetIsGoThroughIdle`, `I43_SendHCEMessage` | `DCM_Control_Error`, `CopyToCard`, `Restoration`, `AVI_Trimming` |
| `80350e40` | `card_err_msg` | 12 | Short; only call is to `UI_FadeErrorMsg` | `UI_FadeErrorMsg` | `IsCardCheckStatus`, `Card_Full_Lock_Check` |
| `80350e4c` | `IsCardCheckStatus` | 220 | Data: `gFileInfo` | `IsCardAvailable`, `card_err_msg` | `HCE_OnViewImageProcessKeys`, `Resize_Handler_Enter`, `Delete_OneImage`, `Delete_SelectImage`, `Protect_CtrlAll` +21 |
| `80350f28` | `Card_Full_Lock_Check` | 104 |  | `IsCardAvailable`, `card_err_msg` | `ImageDelete_Single`, `HCE_OnPAviProcessKeys`, `HCE_OnPlaybackProcessKeys`, `GoTo_SelectImage_Thumb`, `Menu_Protect` +4 |
| `80350f90` | `Load_PB_State` | 276 | Data: `gPBMenuStatus`, `gPb_state`, `uwFromWhereToPB` +1 | `UI_Set_PB_State`, `UI_Set_SlideShow_State`, `DPOF_Init_Info` | `ImageDelete_Single`, `ImageDelete_All`, `HCE_PlaybackConstructor`, `WavFile_Complete`, `WavFile_Timer` |
| `803510a4` | `Load_Thumb_State` | 92 | Data: `gPBMenuStatus` | `UI_Set_PB_State` | `HCE_OnViewImageProcessKeys`, `HCE_ViewImageConstructor`, `Delete_More`, `ImageDelete_Multiple_Yes`, `ThumbDelete_PushBack` +1 |
| `80351100` | `Load_Zoom_State` | 32 |  | `UI_Set_Zoom_State`, `UI_Set_PB_State` | `HCE_PZoomConstructor` |
| `80351120` | `Load_Media_State` | 8 | Short; only call is to `UI_Set_PB_State` | `UI_Set_PB_State` | `reload_avi` |
| `80351128` | `UI_DrawConfirmBox` | 8 | Short; only call is to `UI_PB_Confirm_Handler` | `UI_PB_Confirm_Handler` | `editmovie_status`, `HCE_PlaybackConstructor` |
| `80351130` | `UI_ClearConfirmBox` | 8 | Short; only call is to `UI_PB_Confirm_Handler` | `UI_PB_Confirm_Handler` | `Thumb_Delete_ThumbOn`, `Thumb_Delete_SingleOn` |
| `80351138` | `UI_ErrorMsg` | 16 | Short; only call is to `UI_PB_Msg_Handler` | `UI_PB_Msg_Handler` | `HCE_OnViewImageProcessKeys`, `start_delete`, `DPOF_Handler_SetIndex`, `Recycle_OverFlow`, `Restoration` +9 |
| `80351148` | `UI_DelayErrorMsg` | 32 |  | `UI_ErrorMsg`, `OsThreadSleepMS` | `PB_CopyFile`, `DPOF_Reset_Ok` |
| `80351168` | `UI_FadeErrorMsg` | 68 |  | `UI_ErrorMsg`, `I43_SendHCEMessage`, `OsThreadSleepMS`, `HCE_WaitForMsg` | `HCE_ViewImageConstructor`, `copy_fail`, `Delete_OSD_View`, `DPOF_Select_Image`, `DPOF_Control` +13 |
| `803511ac` | `UI_DrawProgressBar` | 8 | Short; only call is to `UI_PB_Push_Handler` | `UI_PB_Push_Handler` | `avi_pause`, `Avi_CurrentChunk`, `avi_play`, `Avi_Complete`, `WavFile_Complete` +2 |
| `803511b4` | `UI_DrawFileError` | 40 | Data: `invalid_avi` | `UI_ErrorMsg` | `UI_DrawProtectMsg` |
| `803511dc` | `UI_Show_DCM_Bar` | 48 | Data: `gPBMenuStatus` | `UI_Draw_DCM_Bar` | `osd_show_DCM`, `ThumbDelete_PushBack` |
| `8035120c` | `UI_DrawProtectMsg` | 100 | Data: `gModeStatus`, `gFileDef` | `SetSystemTimer`, `UI_FadeErrorMsg`, `UI_DrawFileError` | `HCE_OnViewImageProcessKeys`, `HCE_OnThumbnailsProcessKeys`, `Menu_PB_VoiceMemo` |
| `80351270` | `UI_Draw_Volume_Bar` | 8 | Short; only call is to `UI_Draw_Volume_Guide` | `UI_Draw_Volume_Guide` | `Volume_DrawTimer` |
| `80351278` | `OSDInfo_GetState` | 12 | Returns `osdinfo_state` | — | `OSDInfo_SetTimer`, `UI_PB_Draft` |
| `80351284` | `Movie_OSD_GetState` | 12 | Returns `movieosd_state` | — | `Avi_CurrentChunk`, `UI_PB_Movie` |
| `80351290` | `Movie_SetOSDTimer` | 132 | Data: `movieosd_timer` | `GetOsdState`, `I43_SetTimer` | `HCE_PAviDestructor`, `UI_Movie_Osd_Control`, `UI_PB_Movie` |
| `80351314` | `UI_Movie_Osd_Control` | 104 | Data: `movieosd_state` | `Movie_SetOSDTimer`, `UI_Draw_Osd_Hide`, `UI_Draw_Osd_Show` | `HCE_PAviConstructor`, `TimerHandler`, `UI_PB_Movie` |
| `8035137c` | `OSDInfo_SetTimer` | 240 | Data: `osdinfo_timer`, `gModeStatus` | `OSDInfo_GetState`, `I43_SetTimer`, `GetOsdState`, `UI_Get_PB_State`, `GetTotalPicNum` | `Prepare_Mode_Change`, `Display_Set`, `UI_Osd_Control`, `UI_Input_TouchScreen` |
| `8035146c` | `UI_Osd_Control` | 124 | Data: `osdinfo_state` | `GetOsdState`, `OSDInfo_SetTimer`, `UI_Draw_Osd_Show`, `UI_Draw_Osd_Hide` | `HCE_OnPlaybackProcessKeys`, `HCE_PlaybackConstructor`, `WavFile_Complete`, `Slideshow_Complete`, `Display_Set` +4 |
| `803514e8` | `OSDInfo_DrawTimer` | 8 | Short; only call is to `UI_Osd_Control` | `UI_Osd_Control` | `TimerHandler` |
| `803514f0` | `Get_CustomColor_R` | 12 | Returns `gColor_R` | — | `OSD_Get_Data_CustomColor_R` |
| `803514fc` | `Get_CustomColor_G` | 12 | Returns `gColor_G` | — | `OSD_Get_Data_CustomColor_G` |
| `80351508` | `Get_CustomColor_B` | 12 | Returns `gColor_B` | — | `OSD_Get_Data_CustomColor_B` |
| `80351514` | `Get_VoiceMemoType` | 20 | Data: `gFileInfo` | — | `OSD_Get_Data_VoiceMemo_PB` |
| `80351528` | `Get_ImageType` | 76 | Data: `gFileInfo` | — | `OSD_Get_Data_FileType_PB` |
| `80351574` | `Get_ImageDirectoryNum` | 12 | Returns `gCurrDCFInfo` | — | `OSD_Get_Data_DirNumber` |
| `80351580` | `Get_ImageFileNum` | 12 | Returns `gCurrDCFInfo+0x2` | — | `OSD_Get_Data_FileNumber` |
| `8035158c` | `Get_ImageProtect` | 12 | Returns `gFileInfo+0xa` | — | `OSD_Get_Data_Protect_PB`, `ui_pb_draft_delete`, `UI_PB_Zoom_Main_Handler`, `UI_PB_MediaPlay_Select`, `UI_PB_DCM_Main_Handler` |
| `80351598` | `Get_ImageDPOF` | 12 | Returns `gFileInfo` | — | `OSD_Get_Data_DPOF_PB` |
| `803515a4` | `Get_ImageWidth` | 12 | Returns `gFileInfo+0xc` | — | `OSD_Get_Data_SizeX_PB` |
| `803515b0` | `Get_ImageHeight` | 12 | Returns `gFileInfo+0xe` | — | `OSD_Get_Data_SizeY_PB` |
| `803515bc` | `Get_ImageISO` | 12 | Returns `gExifInfo` | — | `OSD_Get_Data_ISO_PB` |
| `803515c8` | `Get_ImageAV` | 12 | Data: `gExifInfo` | — | `OSD_Get_Data_FNumber_PB` |
| `803515d4` | `Get_ImageTV` | 12 | Data: `gExifInfo` | — | `OSD_Get_Data_ShtterSpeed_PB` |
| `803515e0` | `Get_ImageDateTime` | 12 | Data: `gExifInfo` | — | `OSD_Get_Data_DateTime_PB` |
| `803515ec` | `Get_ImageFlash` | 12 | Returns `gExifInfo+0x2` | — | `OSD_Get_Data_Flash_PB` |
| `803515f8` | `Get_DisplaySet` | 12 | Returns `gPlayOsdInfo` | — | `OSD_Get_Data_DisplaySet_PB` |
| `80351604` | `Get_Media_TotalTime` | 140 | Data: `gFileDef`, `gWavState` | `Avi_Get_TotalTime` | `OSD_Get_Data_Media_TotalTime` |
| `80351690` | `Get_Media_NowTime` | 140 | Data: `gFileDef`, `gWavState` | `Avi_Get_NowTime` | `OSD_Get_Data_Media_CurrentTime` |
| `8035171c` | `Get_Avi_Now_Frame` | 8 | Short; only call is to `Avi_Get_NowFrame` | `Avi_Get_NowFrame` | `UI_PB_MediaPlay_Select` |
| `80351724` | `Get_Avi_Edit_StartFrame` | 8 | Short; only call is to `Avi_Get_Edit_StartFrame` | `Avi_Get_Edit_StartFrame` | `UI_PB_MediaPlay_Select` |
| `8035172c` | `Get_Avi_Edit_EndFrame` | 8 | Short; only call is to `Avi_Get_Edit_EndFrame` | `Avi_Get_Edit_EndFrame` | `UI_PB_MediaPlay_Select` |
| `80351734` | `Get_Thumb_Num` | 28 | Short; only call is to `ViewImage_PerPage` | `ViewImage_PerPage` | `OSD_Get_Data_Thumbnail_Type` |
| `80351750` | `Get_PB_Mute_State` | 28 | Short; only call is to `Volume_GetStatus` | `Volume_GetStatus` | `OSD_Get_Data_MediaVolume_Mute` |
| `8035176c` | `Get_Media_Status` | 336 | Data: `gPb_state`, `gSlideShow`, `gFileDef` | `UI_Get_Snow_State`, `Wav_Get_Status`, `Avi_Get_Status`, `GetHceStatus` | `ImageDelete_No`, `OSD_Get_Data_MediaState`, `UI_PB_MediaPlay_Volume` |
| `803518bc` | `Get_Wav_TotalTime` | 12 | Returns `gWavState+0x1c` | — | in a table: `PBGetHandlerFunction` |
| `803518c8` | `Get_Wav_NowTime` | 12 | Returns `gWavState+0x18` | — | in a table: `PBGetHandlerFunction` |
| `803518d4` | `Get_Wav_Status` | 12 | Returns `gWavState+0x20` | — | — |
| `803518e0` | `Get_Avi_TotalTime` | 8 | Short; only call is to `Avi_Get_TotalTime` | `Avi_Get_TotalTime` | in a table: `PBGetHandlerFunction` |
| `803518e8` | `Get_Avi_NowTime` | 8 | Short; only call is to `Avi_Get_NowTime` | `Avi_Get_NowTime` | in a table: `PBGetHandlerFunction` |
| `803518f0` | `Get_Avi_Status` | 8 | Short; only call is to `Avi_Get_Status` | `Avi_Get_Status` | — |
| `803518f8` | `Get_Avi_Trim_Status` | 8 | Short; only call is to `AVI_GetTrimStatus` | `AVI_GetTrimStatus` | `OSD_Get_Data_TrimmingState`, `UI_PB_MediaPlay_Select` |
| `80351900` | `Get_PB_Volume` | 28 | Short; only call is to `Get_PB_Volume_State` | `Get_PB_Volume_State` | `OSD_Get_Data_MediaVolume` |
| `8035191c` | `Get_CatetoryType` | 32 | Short; only call is to `Category_GetStatus` | `Category_GetStatus` | `OSD_Get_Data_DCMType` |
| `8035193c` | `Get_Slideshow_Interval` | 16 | Data: `gSlideShow` | — | `OSD_Get_Data_SlideInterval` |
| `8035194c` | `Get_Slideshow_Effect` | 16 | Data: `gSlideShow` | — | `OSD_Get_Data_SlideInterval`, `OSD_Get_Data_SlideEffect` |
| `8035195c` | `Get_Slideshow_Music` | 16 | Data: `gSlideShow` | — | `OSD_Get_Data_SlideMusic` |
| `8035196c` | `Get_Slideshow_PlayMode` | 16 | Data: `gSlideShow` | — | `OSD_Get_Data_SlidePlayMode` |
| `8035197c` | `Get_Slideshow_State` | 12 | Returns `gSlideShow+0x1a` | — | `UI_PB_Slideshow_Pause`, `UI_PB_Slideshowing` |
| `80351988` | `Get_DPOF_Index` | 12 | Returns `gDpof_Info+0x6` | — | `DPOF_GetUserSetting`, `DPOF_Control`, `OSD_Get_Data_DPOF_Index` |
| `80351994` | `Get_DPOF_PrintNum` | 12 | Returns `gDpof_Info+0x2` | — | `DPOF_GetUserSetting`, `DPOF_Control`, `change_print_num`, `OSD_Get_Data_DPOF_ImgCount` |
| `803519a0` | `Get_DPOF_Size` | 36 | Data: `gDpof_Info` | — | `DPOF_GetUserSetting`, `DPOF_Control`, `OSD_Get_Data_DPOF_Size` |
| `803519c4` | `Get_Zoom_Ratio` | 8 | Short; only call is to `ImageDzoom_GetRatio` | `ImageDzoom_GetRatio` | `OSD_Get_Data_Zoom_Magnify` |
| `803519cc` | `Get_Thumb_TotalPage` | 28 | Short; only call is to `ViewImage_GetTotalPage` | `ViewImage_GetTotalPage` | `OSD_Get_Data_Thumbnail_TotalPage` |
| `803519e8` | `Get_Thumb_CurPage` | 28 | Short; only call is to `ViewImage_GetCurPage` | `ViewImage_GetCurPage` | `OSD_Get_Data_Thumbnail_CurPage` |
| `80351a04` | `Get_Thumb_PageFileCount` | 28 | Short; only call is to `ViewImage_GetMaxImage` | `ViewImage_GetMaxImage` | `Get_Thumb_State`, `OSD_Get_Data_Thumbnail_PageFileCount` |
| `80351a20` | `Get_Thumb_State` | 144 | Data: `thumb_info`, `gThumbnail` | `Get_Thumb_PageFileCount` | `OSD_Get_Data_Thumbnail_State` |
| `80351ab0` | `Get_Recycle_State` | 32 | Short; only call is to `ConfigGet` | `ConfigGet` | `OSD_Get_Data_Recyclebin` |
| `80351ad0` | `Get_ValidTime` | 132 | Data: `gFileDef` | `WavFile_ValidTime`, `AVI_ValidTime` | `UI_PB_MediaPlay_Select` |
| `80351b54` | `Get_FR_Level` | 28 | Short; only call is to `FR_GetLevel` | `FR_GetLevel` | — |
| `80351b70` | `Get_Gesture_View` | 32 | Short; only call is to `GetGestureView` | `GetGestureView` | `OSD_Get_Data_Gesture_View` |
| `80351b90` | `Get_Zoom_Rect_Value` | 192 |  | `ImageDZoom_Get_OutRect`, `ImageDZoom_Get_InRect` | `Get_ZoomInRect_Height`, `Get_ZoomInRect_Width`, `Get_ZoomInRect_StartY`, `Get_ZoomInRect_StartX`, `Get_ZoomOutRect_Height` +3 |
| `80351c50` | `Get_ZoomInRect_Height` | 32 | Short; only call is to `Get_Zoom_Rect_Value` | `Get_Zoom_Rect_Value` | `OSD_Get_Data_ZoomIndicator_Height` |
| `80351c70` | `Get_ZoomInRect_Width` | 32 | Short; only call is to `Get_Zoom_Rect_Value` | `Get_Zoom_Rect_Value` | `OSD_Get_Data_ZoomIndicator_Width` |
| `80351c90` | `Get_ZoomInRect_StartY` | 32 | Short; only call is to `Get_Zoom_Rect_Value` | `Get_Zoom_Rect_Value` | `OSD_Get_Data_ZoomIndicator_PosY` |
| `80351cb0` | `Get_ZoomInRect_StartX` | 32 | Short; only call is to `Get_Zoom_Rect_Value` | `Get_Zoom_Rect_Value` | `OSD_Get_Data_ZoomIndicator_PosX` |
| `80351cd0` | `Get_ZoomOutRect_Height` | 32 | Short; only call is to `Get_Zoom_Rect_Value` | `Get_Zoom_Rect_Value` | `OSD_Get_Data_Zoom_Height` |
| `80351cf0` | `Get_ZoomOutRect_Width` | 32 | Short; only call is to `Get_Zoom_Rect_Value` | `Get_Zoom_Rect_Value` | `OSD_Get_Data_Zoom_Width` |
| `80351d10` | `Get_ZoomOutRect_StartY` | 32 | Short; only call is to `Get_Zoom_Rect_Value` | `Get_Zoom_Rect_Value` | `OSD_Get_Data_Zoom_PosY` |
| `80351d30` | `Get_ZoomOutRect_StartX` | 32 | Short; only call is to `Get_Zoom_Rect_Value` | `Get_Zoom_Rect_Value` | `OSD_Get_Data_Zoom_PosX` |
| `80351d50` | `Get_ImageFaceRecognation` | 12 | Returns `gFileInfo+0x20` | — | `OSD_Get_Data_FaceRecognition_PB` |
| `80351d5c` | `Get_PBVoiceMemo` | 12 | Returns `pb_voice_state` | — | `OSD_Get_Data_Media_CurrentTime`, `OSD_Get_Data_Media_TotalTime` |
| `80351d68` | `Get_Favorite_Setting_Info` | 12 | Returns `gFileInfo+0x22` | — | `OSD_Get_Data_Favorite_PB` |
| `80351d74` | `Get_Location_Setting_Info` | 12 | Returns `gFileInfo+0x24` | — | `OSD_Get_Data_GPS_PB` |
| `80351d80` | `Set_FR_Level` | 12 | Short; only call is to `FR_SetLevel` | `FR_SetLevel` | `ui_pb_edit_state_third`, `ui_pb_edit_state_second` |
| `80351d8c` | `Set_CustomColor_R` | 12 | Sets `gColor_R` | — | `Edit_Effect_Return`, `ui_pb_edit_state_third`, `ui_pb_edit_state_second` |
| `80351d98` | `Set_CustomColor_G` | 12 | Sets `gColor_G` | — | `Edit_Effect_Return`, `ui_pb_edit_state_third`, `ui_pb_edit_state_second` |
| `80351da4` | `Set_CustomColor_B` | 12 | Sets `gColor_B` | — | `Edit_Effect_Return`, `ui_pb_edit_state_third`, `ui_pb_edit_state_second` |
| `80351db0` | `Set_DPOF_PrintNum` | 12 | Sets `gDpof_Info+0x2` | — | `change_print_num` |
| `80351dbc` | `Set_DPOF_Size` | 12 | Sets `gDpof_Info+0x4` | — | `DPOF_Set_Size` |
| `80351dc8` | `Set_DPOF_Index` | 12 | Sets `gDpof_Info+0x6` | — | `DPOF_Set_Index` |
| `80351dd4` | `Set_FR_Value` | 12 | Sets `gFileInfo+0x20` | — | — |
| `80351de0` | `Set_Favorite_Value` | 12 | Sets `gFileInfo+0x22` | — | `FAVORITE_UpdateExifInfo` |
| `80351dec` | `Pict_Get_TotalPrintNum` | 12 | Returns `nPict_Total` | — | — |
| `80351df8` | `Pict_Get_CurrentPrintNum` | 12 | Returns `nPrintingNum` | — | — |
| `80351e04` | `Pict_Get_PrintCount` | 28 | Short; only call is to `Pict_GetPictTemp` | `Pict_GetPictTemp` | `OSD_Get_Data_Pict_ImgCount` |
| `80351e20` | `Pict_Get_CurrentImageNum` | 12 | Returns `gCurrentImage` | — | — |
| `80351e2c` | `Pict_Get_PaperSize` | 20 | Data: `sSysSet` | — | `OSD_Get_Data_Pict_PaperSize` |
| `80351e40` | `Pict_Get_Layout` | 20 | Data: `sSysSet` | — | `OSD_Get_Data_Pict_Layout` |
| `80351e54` | `Pict_Get_Data_PaperType` | 20 | Data: `sSysSet` | — | `OSD_Get_Data_PaperType` |
| `80351e68` | `Pict_Get_PrintQuality` | 20 | Data: `sSysSet` | — | `OSD_Get_Data_Pict_PrintQuality` |
| `80351e7c` | `Pict_Get_DatePrint` | 20 | Data: `sSysSet` | — | `OSD_Get_Data_Pict_DatePrint` |
| `80351e90` | `Pict_Get_FileName` | 20 | Data: `sSysSet` | — | `OSD_Get_Data_Pict_FileName` |
| `80351ea4` | `Pict_Get_PaperSize_Total_Num` | 12 | Returns `capa_count` | — | `OSD_Get_Data_Pict_Capa_PaperSize_Size` |
| `80351eb0` | `find_support_value` | 64 |  | — | `Pict_Get_Print_Support_PaperSize`, `Pict_Get_Print_Support_Layout`, `Pict_Get_Print_Support_PaperType`, `Pict_Get_Print_Support_Quality`, `Pict_Get_Print_Support_DataPrint` +1 |
| `80351ef0` | `Pict_Get_Print_Support_PaperSize` | 44 | Short; only call is to `find_support_value`. Data: `nStoreSize`, `nSizeBuffer` | `find_support_value` | `OSD_Get_Data_Pict_Capa_PaperSize` |
| `80351f1c` | `Pict_Get_Layout_Total_Num` | 12 | Returns `capa_count+0x1` | — | `OSD_Get_Data_Pict_Capa_Layout_Size` |
| `80351f28` | `Pict_Get_Print_Support_Layout` | 44 | Short; only call is to `find_support_value`. Data: `nStoreLayout`, `nLayoutBuffer` | `find_support_value` | `OSD_Get_Data_Pict_Capa_Layout` |
| `80351f54` | `Pict_Get_PaperType_Total_Num` | 12 | Returns `capa_count+0x2` | — | `OSD_Get_Data_Pict_Capa_PaperType_Size` |
| `80351f60` | `Pict_Get_Print_Support_PaperType` | 44 | Short; only call is to `find_support_value`. Data: `nStoreType`, `nTypeBuffer` | `find_support_value` | `OSD_Get_Data_Pict_Capa_PaperType` |
| `80351f8c` | `Pict_Get_Quality_Total_Num` | 12 | Returns `capa_count+0x3` | — | `OSD_Get_Data_Pict_Capa_Quality_Size` |
| `80351f98` | `Pict_Get_Print_Support_Quality` | 44 | Short; only call is to `find_support_value`. Data: `nStoreQuality`, `nQualityBuffer` | `find_support_value` | `OSD_Get_Data_Pict_Capa_Quality` |
| `80351fc4` | `Pict_Get_DatePrint_Total_Num` | 12 | Returns `capa_count+0x4` | — | `OSD_Get_Data_Pict_Capa_DatePrint_Size` |
| `80351fd0` | `Pict_Get_Print_Support_DataPrint` | 44 | Short; only call is to `find_support_value`. Data: `nStoreDate`, `nDateBuffer` | `find_support_value` | `OSD_Get_Data_Pict_Capa_DataPrint` |
| `80351ffc` | `Pict_Get_FileName_Total_Num` | 12 | Returns `capa_count+0x5` | — | `OSD_Get_Data_Pict_Capa_FileName_Size` |
| `80352008` | `Pict_Get_Print_Support_FileName` | 44 | Short; only call is to `find_support_value`. Data: `nStoreFilename`, `nFilenameBuffer` | `find_support_value` | `OSD_Get_Data_Pict_Capa_FileName` |

## Image editing

43 functions, `80754fb0` to `80756e5c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80754fb0` | `Color_Preview` | 44 |  | `ImageDisplay_DrawFile`, `ImageAdjust_Color`, `ImageEdit_Show` | `Menu_Color` |
| `80754fdc` | `Color_Save` | 284 | Data: `gFileInfo`, `uwFromWhereToPB` | `IsCardCheckStatus`, `PB_LED_ON`, `PB_SetDisplayMode`, `ImageDisplay_Show`, `PB_LED_OFF` +6 | `Edit_ColorSave` |
| `807550f8` | `PhotoEdit_Save` | 668 | Data: `gFileInfo`, `uwFromWhereToPB`, `gPhotoEditing` +4 | `IsCardCheckStatus`, `SetIsGoThroughIdle`, `HCE_SetVirtualHCEMode`, `PB_SetDisplayMode`, `PB_LED_ON` +14 | `RedEye_Fix_MenuHandler`, `ColorFilter_Handler`, `FR_FUN_MenuHandler`, `ACB_MenuHandler`, `AddNoise_Handler_Menu` +3 |
| `80755394` | `ImageAdjust_Saturation_Preview` | 36 | Data: `sSysSet` | `SetSaturation_Level`, `AwbSceneEffect` | `SetEffect` |
| `807553b8` | `PB_EdgeEnable` | 20 | Short; only call is to `I43_SetImageProcessingEnable` | `I43_SetImageProcessingEnable` | `ImageAdjust_Edge` |
| `807553cc` | `ImageAdjust_Contrast_Preview` | 100 | Data: `gContrastLevel` | `AEConvertI43_IMAGE_PROCESSING_MODE2Ae`, `AeSetLumaCorrection` | `Set_Contrast` |
| `80755430` | `PB_SetFormatConvert` | 268 |  | `AEConvertI43_IMAGE_PROCESSING_MODE2Ae`, `AeSetLumaCorrection`, `I43_SetImageProcessingEnable`, `I43_SetImageProcessing` | `ImageAdjust_ColorTable`, `ImageAdjust_Saturation_Playback`, `ImageAdjust_Brightness`, `ImageAdjust_Elegant` |
| `8075553c` | `ImageAdjust_ColorTable` | 564 | Data: `gColor_G`, `gColor_R`, `gColor_B` | `PB_SetFormatConvert` | `ACB_MenuHandler`, `ImageAdjust_Contrast_Playback`, `ImageAdjust_Color`, `ImageAdjust_Edge` |
| `80755770` | `ImageAdjust_Contrast_Playback` | 116 | Data: `gPhotoEditing` | `ImageAdjust_ColorTable`, `AEConvertI43_IMAGE_PROCESSING_MODE2Ae`, `AeSetLumaCorrection`, `ImageEdit_Process`, `ImageEdit_Show` +1 | `Image_Adjust_Contrast`, `PhotoEdit_Save`, `ImageAdjust_Color` |
| `807557e4` | `ImageAdjust_Color` | 196 | Data: `gPhotoEditing` | `ImageAdjust_ColorTable`, `ImageEdit_Process`, `I43_SetImageProcessingEnable`, `ImageAdjust_Contrast_Playback` | `Resize_Handler_Enter`, `Color_Handler`, `Color_Preview`, `Color_Save` |
| `807558a8` | `ImageAdjust_Saturation_Playback` | 316 | Data: `gSaturationLevel` | `PB_SetFormatConvert`, `ImageEdit_Process`, `ImageEdit_Show`, `Screennail_Load` | `Image_Adjust_Saturation`, `PhotoEdit_Save` |
| `807559e4` | `ImageAdjust_Brightness` | 176 | Data: `bright` | `PB_SetFormatConvert`, `ImageEdit_Process`, `Screennail_Load` | `Image_Adjust_Brightness`, `PhotoEdit_Save` |
| `80755a94` | `ImageAdjust_Elegant` | 132 |  | `PB_SetFormatConvert`, `ImageEdit_Process`, `ImageEdit_Show` | `Edit_ImageEffectPreview`, `PhotoEdit_Save` |
| `80755b18` | `ImageAdjust_Edge` | 360 |  | `ImageAdjust_ColorTable`, `I43_SetImageProcessing`, `PB_EdgeEnable`, `ImageEdit_Process`, `ImageEdit_Show` | `HCE_RestoreCurrentImage` |
| `80755c80` | `Is_InvalidImage` | 36 | Short; only call is to `GetValidImage` | `GetValidImage` | — |
| `80755ca4` | `Set_MakeNote_Size` | 40 | Data: `maker_note_size` | `I43_SetParam` | `ImageSettingForMotionCapture`, `SetNail` |
| `80755ccc` | `SetNail` | 156 | Data: `gnailSizeX`, `gnailSizeY` | `I43_ConfigCapture`, `Set_MakeNote_Size`, `I43_SetParam` | `ChangeSizeAtDriveMode`, `S_SetSize`, `set_screennail`, `HCE_PlaybackConstructor`, `ImageSettingForMotionCapture` +4 |
| `80755d68` | `CheckSmallImage` | 128 |  | — | `set_screennail`, `draw_image`, `display_image` |
| `80755de8` | `SetImage_FileName` | 156 | Data: `gOriginalImgInfo` | `strlen`, `I43_SetMemLocationPtr`, `I43_SetParamArray`, `I43_SetParam`, `ImageDisplay_Show` +1 | `AddNoise_Process`, `set_start_image_info`, `DrawChangeJpg` |
| `80755e84` | `SetImage_DCF` | 228 | Data: `gOriginalImgInfo` | `I43_SetParam`, `I43_SetCurrentImage`, `ImageDisplay_Show`, `ImageDisplay_GetData`, `ImageEdit_Resize` | `AddNoise_Process` |
| `80755f68` | `Get_ImagePath` | 316 | Data: `curr_image_path` | `memset`, `I43_GetFileAttributesEx`, `strcat`, `strcpy`, `Image_SetByDCF` +4 | `Rotate_Handler_Enter`, `Recycle_DeleteFile`, `CheckPhotoShopFile` |
| `807560a4` | `Get_ImageName` | 100 | Data: `curr_image_name` | `memset`, `strcat`, `strncpy` | `Rotate_Handler_Enter` |
| `80756108` | `DirectoryChange` | 184 |  | `memset`, `strcat`, `strncpy`, `DirectFsDirectoryChange` | `Rotate_Handler_Enter` |
| `807561c0` | `Get_ImageDate` | 464 | Texts: `%04d/%02d/%02d %02d:%02d:%02d`. Data: `curr_image_date` | `memset`, `I43_GetFileAttributesEx`, `strcat`, `strncpy`, `DirectFsDirectoryChange` +3 | — |
| `80756390` | `ImageScaleYUV` | 124 |  | `ImageEdit_Resize`, `Copy_BlockMemory` | — |
| `8075640c` | `Screennail_Load` | 12 | Short; only call is to `ImageDisplay_Show` | `ImageDisplay_Show` | `ImageAdjust_Contrast_Playback`, `ImageAdjust_Saturation_Playback`, `ImageAdjust_Brightness` |
| `80756418` | `Image_SetSize` | 168 | Data: `gFileInfo`, `check_image`, `image_size` | — | `RedEye_Fix_MenuHandler`, `FR_FUN_preview`, `FR_FUN_SNOW_preview`, `ACB_MenuHandler`, `AddNoise_Process` +2 |
| `807564c0` | `Change_DCFType` | 100 | Calls through a pointer | — | `ViewImage_DrawScreen`, `draw_image`, `DPOF_ValidImage`, `find_dpof_image`, `protect_one` +11 |
| `80756524` | `Get_GRType` | 60 |  | — | — |
| `80756560` | `SetFromWhereToPB` | 188 | Data: `uwFromWhereToPB`, `gModeStatus`, `gFileDef` | `GetTotalPicNum` | `Menu_PB_VoiceMemo`, `Menu_OSDInfo`, `menu_action` |
| `8075661c` | `FilterImage` | 24 |  | — | `DPOF_ValidImage`, `Recycle_DeleteFile`, `FindValidImage`, `Pict_StartPrint` |
| `80756634` | `Set_PrintSizeValue` | 132 | Texts: `Set_PrintSizeValue` | `Printf_B` | `Thumb_DrawPrintSizeSel`, `modify_dpof` |
| `807566b8` | `SetOsdState` | 12 | Sets `gPlayOsdInfo` | — | `InitPBOSDInfo`, `Menu_OSDInfo`, `Display_Set` |
| `807566c4` | `GetOsdState` | 12 | Returns `gPlayOsdInfo` | — | `M_DrawImageInfoOSD`, `Movie_SetOSDTimer`, `OSDInfo_SetTimer`, `UI_Osd_Control` |
| `807566d0` | `Image_GetYData` | 640 | Data: `gFileDef`, `image_YData` | `I43_GetDramImgParams` | — |
| `80756950` | `Image_CheckRatio` | 120 |  | — | `modify_coordinate_by_ratio`, `PB_SetFileAttr`, `PB_set_display_window`, `Thumb_CheckValidImage` |
| `807569c8` | `GetImageOrientation` | 124 | Data: `gOrientation_Tag` | `I43_SetMemLocationPtr`, `I43_GetImageEXIF` | `ViewImage_DrawSingleImage`, `ViewImage_DrawScreen`, `original_rotate`, `Image_Vertical_Display`, `HCE_RestoreCurrentImage` +3 |
| `80756a44` | `GetImageOrientationByName` | 124 | Data: `gOrientation_Tag` | `I43_SetMemLocationPtr`, `I43_GetImageEXIFByName` | `Image_Vertical_Display`, `WavFile_Prepare` |
| `80756ac0` | `GetDrawSize` | 160 |  | `IsHDMI_HPDConnected`, `IsTVConnected`, `ConfigGet` | `config_layout`, `draw_image`, `Set_SlideshowMode`, `set_start_image_info` |
| `80756b60` | `WidthBaseType` | 240 |  | `GetIsOnTVOut`, `Image_Vertical_Display`, `GetSysHDMIOutStatus` | `Draw_ImageFile`, `SlideEffect_DrawFrameZoom`, `SlideEffect_DrawZoom`, `GetImageSize` |
| `80756c50` | `GetImageSize` | 204 |  | `WidthBaseType` | `modify_coordinate_by_ratio`, `draw_image`, `Draw_ImageFile`, `set_start_image_info` |
| `80756d1c` | `GetImageSize_240LCD` | 52 |  | — | `modify_coordinate_by_ratio`, `draw_image`, `set_start_image_info` |
| `80756e5c` | `GetSpectraCoreMemoryBlockSize` | 8 |  | — | `DPM_InitMemory`, `set_heap_memory` |

## Hce/Playback/Touch/Mode/Image.c

1 function, `80756d50` to `80756d50`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80756d50` | `CheckPhotoShopFile` | 268 | Texts: `NETWORK_MENU_USB_COMPUTER`, `ETWORK_MENU_USB_COMPUTER` | `DirectFsFileOpen`, `DirectPoolAllocEx`, `DirectFsFileRead`, `DirectFsFileClose`, `DirectPoolFreeEx` +1 | — |
