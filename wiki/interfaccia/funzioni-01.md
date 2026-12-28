# Menu e schermate: funzioni, parte 1 di 5

[Inizio](../README.md) · [Menu e schermate](README.md) · [successiva](funzioni-02.md)

## Menu e schermate

400 funzioni, da `80756e64` a `80761c90`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80756e64` | `OSDInitTextDPI` | 200 | Dati: `InitTextDPI`, `gCurrent_Skin_Width` | `GetSysLanguage`, `osd_set_dpi_adjustment` | `Init_Layout` |
| `80756f2c` | `init_scale` | 276 | Dati: `gSYSTEM`, `gTvOffset_x`, `gScaleval_src_height` +7 | `GetSysVideoOut` | `Reinitialize`, `OSDInit` |
| `80757040` | `_osd_init_essential` | 260 | Testi: `A:\PW_Res.bin`, `W_Res.bin`, `s.bin` | `DirectFsFileOpen`, `DirectFsFileRelSeek`, `DirectFsFileTell`, `osd_init`, `SpectraCoreResetFrameBuffer` +1 | `Reinitialize`, `OSDInit` |
| `80757144` | `Init_Layout` | 88 | Dati: `curr_display` | `OSDInitTextDPI`, `osd_set_register_item`, `osd_set_register_string_id`, `osd_set_top_layout_visible` | `Reinitialize`, `OSDInit` |
| `8075719c` | `Reinitialize` | 56 |  | `_osd_init_essential`, `init_scale`, `Init_Layout`, `GetSysLanguage`, `osd_set_language` | `dispatch` |
| `807571d4` | `OSDInit` | 364 | Testi: `B:\Font\Default.bin`, `ACCESS Semahpore`. Dati: `ulFontDefault`, `access_sem_created`, `access_sem` +1 | `DirectPoolGetCurrent`, `DirectLoadFontEx`, `DirectSelectFont`, `I43_SetOSDDisplayAttr`, `_tx_semaphore_get` +9 | `Init_Osd`, `HceMain` |
| `80757340` | `OSDButtonEvent` | 12 | Breve; unica chiamata a `event_controller` | `event_controller` | `TM_MainFCTCaptureVideoClip`, `HceCaptureYUVManipulation`, `SecondaryButtonHandler`, `DirectionButtonPressedForCaptureMode`, `EffectButtonPressedForCaptureMode` +26 |
| `8075734c` | `DrawInfoAVTV` | 296 |  | `UI_Check_OTS_Enabled`, `AeGetParamInfo`, `ui_osd_f_number_state`, `ui_osd_shutter_speed_state`, `ui_osd_capture_info_draw` +4 | `Capture_Shutter2`, `viewfinder_action` |
| `80757474` | `ClearAvTv` | 60 | Dati: `bClearAVTV` | `ui_osd_capture_info_draw` | `SD_CaptureHandling`, `CaptureImageSingle`, `viewfinder_construct`, `viewfinder_action`, `UI_Clear_AF_Focus` +1 |
| `807574b0` | `OSDDrawPlayBarIndicator` | 8 | Vuota: non fa nulla | — | — |
| `807574b8` | `OSDDirectDestroyWavJpegFile` | 8 | Vuota: non fa nulla | — | `HCE_VoiceRECDestructor`, `OSDDrawModeInit` |
| `807574c0` | `OSDChangePlayBarStatus` | 8 | Vuota: non fa nulla | — | `DirectionButtonPressedForVoiceMode`, `StopVoiceRecording`, `Sh2ButtonPressedForVoiceMode`, `stop_voice_recording`, `HCE_OnVoiceRECProcessKeys` |
| `807574c8` | `OSDSlideMode` | 8 | Vuota: non fa nulla | — | — |
| `807574d0` | `OSDClearPlayBar` | 8 | Vuota: non fa nulla | — | `HCE_OnWavOperationComplete`, `HCE_VoiceRECDestructor` |
| `807574d8` | `OSDDrawVrecFilePlay` | 248 | Testi: `b:\jpeg\VPLAY.jpg`. Dati: `gCurrentDisplayWidth`, `voiceimage_x`, `voiceimage_y` +2 | `I43_SetParam`, `I43_DrawFile` | `HCE_VoiceRECConstructor` |
| `807575d0` | `OSDDrawAVIPlayBar` | 8 | Vuota: non fa nulla | — | — |
| `807575d8` | `OSDInfoPlayBarStatus` | 8 | Vuota: non fa nulla | — | `VoiceMemo_RecComplete` |
| `807575e0` | `OSDDrawRecordingBar` | 8 | Vuota: non fa nulla | — | `DirectionButtonPressedForVoiceMode`, `StopVoiceRecording`, `Sh2ButtonPressedForVoiceMode`, `stop_voice_recording`, `HCE_OnVoiceRECProcessKeys` |
| `807575e8` | `OSDProgressBarShow` | 8 | Vuota: non fa nulla | — | — |
| `807575f0` | `OSDDrawRecordProgressBar` | 8 | Vuota: non fa nulla | — | — |
| `807575f8` | `OSDDrawMovieRew` | 8 | Vuota: non fa nulla | — | — |
| `80757600` | `OSDDrawMovieFF` | 8 | Vuota: non fa nulla | — | — |
| `80757608` | `OSDDrawRecordTime` | 8 | Vuota: non fa nulla | — | — |
| `80757610` | `OSDDrawVoiceRecordingImage` | 8 | Vuota: non fa nulla | — | — |
| `80757618` | `Wav_Exit` | 8 | Vuota: non fa nulla | — | — |
| `80757620` | `OSDDisplayElapsedTime` | 8 | Vuota: non fa nulla | — | — |
| `80757628` | `PwStringConvert` | 76 |  | — | — |
| `80757674` | `PWDisplayWidget` | 16 | Breve; unica chiamata a `osd_set_item_visible` | `osd_set_item_visible` | — |
| `80757684` | `OSDUpdate` | 8 | Vuota: non fa nulla | — | `Category_OSDFocus`, `ViewImage_OSD_OnOff`, `Thumb_DrawStandSel`, `draw_protect_icon`, `Thumb_Delete_ThumbOn` +6 |
| `8075768c` | `SetScaleWidget` | 224 | Dati: `gCurrent_Skin_Width` | `osd_set_item_size`, `osd_move_item_direct` | — |
| `8075776c` | `PWTouchClearScreen` | 92 | Dati: `_osd_set_value` | `I43_SetOSDDisplayAttr`, `I43_OSDDrawShape` | `HCE_OnViewImageProcessKeys`, `Recycle_DrawConfirm`, `TM_MainFCTSelectTV`, `SystemInfoDisplay`, `FirmwareUpgrade` +9 |
| `807577c8` | `PWClearScreen` | 8 | Vuota: non fa nulla | — | `Color_Handler`, `SetVideoOut`, `OSDInit`, `HCE_ClearAllMenus`, `OSDClearScreen` |
| `807577d0` | `OSDPreviewShow` | 8 | Vuota: non fa nulla | — | — |
| `807577d8` | `OSDCalSaveRect` | 8 | Restituisce sempre 0 | — | — |
| `807577e0` | `OSDDrawConfirmBox` | 72 |  | `ui_osd_confirm_draw`, `HapticSound_Play` | `HCE_OnThumbnailsProcessKeys`, `OSDClearConfirmBox`, `UI_preview_main_handler`, `process_fr_sub_edit_delete_release_oper…`, `process_setup_set_value` +4 |
| `80757828` | `OSDClearConfirmBox` | 8 | Breve; unica chiamata a `OSDDrawConfirmBox` | `OSDDrawConfirmBox` | `ConnectPrinter`, `Recycle_OverFlow`, `DeviceStatus`, `HandleError`, `Pict_CancelPrint` +21 |
| `80757830` | `OSDDrawBlackConfirmBox` | 8 | Breve; unica chiamata a `ui_osd_confirm_black_draw` | `ui_osd_confirm_black_draw` | — |
| `80757838` | `OSDDrawCountConfirmBox` | 8 | Breve; unica chiamata a `ui_osd_confirm_count_draw` | `ui_osd_confirm_count_draw` | `draw_print_number` |
| `80757840` | `OSDDrawPBConfirmBox` | 344 | Chiama tramite puntatore | `HapticSound_Play`, `ui_osd_confirm_draw`, `UI_Set_PB_State`, `ui_osd_confirm_black_draw`, `UI_Set_PopUp_State` | `UI_PB_Confirm_Handler`, `draw_pb_recycle_popup` |
| `80757998` | `OSDDrawPictbridgeConfirmBox` | 148 | Chiama tramite puntatore | `ui_osd_confirm_draw`, `UI_Set_Pictbridge_State`, `UI_Set_Pict_PopUp_State` | `GoToTheUsbMenu`, `HandleError` |
| `80757a2c` | `OSDDrawConfirmYesNoBox` | 8 | Vuota: non fa nulla | — | `HCE_OnPCProcessKeys`, `Select_PopUp`, `HCE_OnThumbnailsProcessKeys` |
| `80757a34` | `M_DrawErrorMsg` | 164 | Dati: `error_msg_display_status.0` | `Front_LCD_Return_Condition_For_Quick_Vi…`, `Front_LCD_Error_Msg_Display`, `ui_osd_caution_draw` | `HceMain`, `PictCardCheck`, `ConnectComputer`, `ConnectPrinter`, `HCE_PCConstructor` +49 |
| `80757ad8` | `DrawCountErrorMsg` | 8 | Breve; unica chiamata a `ui_osd_caution_count_black_draw` | `ui_osd_caution_count_black_draw` | `PB_CopyFile`, `Restoration` |
| `80757ae0` | `OSDDrawOverlapErrmsg` | 8 | Breve; unica chiamata a `ui_osd_caution_black_draw` | `ui_osd_caution_black_draw` | `HCE_PowerOff`, `draw_error_msg` |
| `80757ae8` | `OSDPwSetText` | 116 | Dati: `sDefaultStrID` | `osd_set_text_id`, `osd_set_text`, `osd_set_unicode_text` | — |
| `80757b5c` | `Get_DateTime` | 480 | Dati: `sSysSet`, `sDate`, `sTime` | `I43_GetClock`, `UI_Set_System_Info`, `I43_SetClock`, `UI_Get_System_Info` | `UpdateDateTime`, `HCE_SetupTestConstructor`, `menu_construct` |
| `80757d3c` | `parsingNum` | 136 |  | — | — |
| `80757dc4` | `menu_action` | 164 | Dati: `gModeStatus`, `gMenuOnScreen`, `gSaveModeVrec` | `SetFromWhereToPB`, `SetIsGoThroughIdle`, `HCE_SetVirtualHCEMode` | in tabella: `gui_state` |
| `80757e68` | `menu_destruct` | 104 | Dati: `gModeStatus`, `gVoiceRecStatus`, `gMenuOnScreen` | `UI_Set_Capture_State`, `UI_Set_Preview_State` | in tabella: `gui_state` |
| `80757ed0` | `set_menu_mode` | 140 | Chiama tramite puntatore | — | — |
| `80757f5c` | `SpectraCoreHandleUserKey` | 132 | Dati: `gSWInstance` | `InputMgr_KeyCommand` | — |
| `80757fe0` | `PWMenuHandleKey` | 116 | Dati: `gSWInstance` | `InputMgr_KeyCommand` | — |
| `80758054` | `set_piplayer` | 72 | Dati: `gCoachMode` | — | `DestroyBG`, `DrawJPG`, `DrawChangeJpg` |
| `8075809c` | `SettingMenuMode` | 172 | Dati: `sCurrButtons`, `nViewActualSizeX`, `nViewActualSizeY` | `I43_SetMode`, `HCE_WaitForCoachMode`, `OsThreadSleepMS`, `I43_SetParam`, `I43_GetParam` | `SetFormat`, `menu_construct`, `UI_Setup_fh_handler` |
| `80758148` | `GetMenuBGLayerOnStatus` | 12 | Restituisce `pip_layer_On` | — | `DestroyBG`, `DrawJPG` |
| `80758154` | `SetMenuBGLayerOnStatus` | 12 | Imposta `pip_layer_On` | — | `DestroyBG`, `DrawJPG` |
| `80758160` | `DestroyBG` | 144 | Dati: `gCoachMode` | `GetMenuBGLayerOnStatus`, `set_piplayer`, `I43_PipLayerShow`, `I43_PipModeActivate`, `I43_PipLayerDestroy` +2 | `SetVideoOut`, `SetFormat`, `HCE_SetupDestructor`, `process_release_operation` |
| `807581f0` | `DrawJPG` | 284 | Testi: `B:\JPEG\%s` | `sprintf`, `I43_SetParam`, `set_piplayer`, `GetMenuBGLayerOnStatus`, `I43_PipModeActivate` +6 | `DrawMenuBG` |
| `8075830c` | `DrawMenuBG` | 80 | Testi: `MENUBG1.jpg`, `MENUBG0.jpg`, `MENUBG2.jpg` +1 | `DrawJPG` | `SetFormat`, `menu_construct`, `UI_Setup_fh_handler` |
| `8075835c` | `menu_construct` | 176 | Dati: `gModeStatus`, `gMenuOnScreen` | `Front_LCD_Make_Black_Status`, `Get_DateTime`, `SettingMenuMode`, `DrawMenuBG`, `ui_osd_set_setup_mode` +3 | in tabella: `gui_state` |
| `8075840c` | `set_start_image_info` | 652 | Testi: `B:\IMG01234.JPG`. Dati: `gStartImage_Height`, `gStartImage_Width`, `file_name` | `GetDrawSize`, `SetImage_FileName`, `I43_GetImageAttributes`, `Image_GetRatio`, `Exif_SetType` +6 | `DrawStartImage`, `DrawChangeJpg` |
| `80758698` | `DrawChangeJpg` | 380 | Testi: `B:\JPEG\NOUSER.JPG`, `B:\JPEG\MENUBG3.jpg`, `B:\IMG01234.JPG`. Dati: `check_one.0`, `sUserImage` | `set_piplayer`, `I43_PipModeActivate`, `I43_DrawFile`, `SetImage_FileName`, `I43_SetParam` +3 | `UI_Setup_fh_handler` |
| `80758814` | `HCE_EnterMenu` | 96 | Dati: `gModeStatus`, `menu_state`, `uwCurrMenu` +1 | `dispatch` | `HCE_SetupConstructor` |
| `80758874` | `HCE_ClearAllMenus` | 36 | Breve; unica chiamata a `PWClearScreen`. Dati: `uwCurrMenu` | `PWClearScreen` | `CaptureDestructor`, `AviCaptureDestructor` |
| `80758898` | `init_menu` | 8 | Vuota: non fa nulla | — | — |
| `807588a0` | `playback_construct` | 180 | Dati: `S_info`, `confirm_box_on.0` | `UI_Get_Value`, `Front_LCD_Make_Black_Status`, `ui_osd_init_after_mode_change`, `UI_Get_PB_State`, `UI_Draw_Playback` +3 | in tabella: `gui_state` |
| `80758954` | `playback_destruct` | 8 | Vuota: non fa nulla | — | in tabella: `gui_state` |
| `8075895c` | `playback_action` | 112 |  | `dispatch`, `SetIsGoThroughIdle`, `OsThreadSleepMS`, `HCE_SetVirtualHCEMode` | in tabella: `gui_state` |
| `807589cc` | `OSDDrawMultiAFTargetBox` | 352 | Dati: `AF_Position`, `bLCD_show`, `gTarget_Color` | `UI_Draw_Capture`, `GetSysOSDInfo` | `AFSoundnMark` |
| `80758b2c` | `MultiAfPositionValue` | 12 | Restituisce `AF_Position` | — | `GetMultiAFPosition` |
| `80758b38` | `UI_Display_Zoom_Indicator` | 288 | Dati: `bLCD_show` | `UI_Set_Button_Draw_Status`, `ui_osd_draw_capture_zoombar_show`, `GetHceStatus`, `UI_Get_Capture_State`, `UI_Draw_Capture` +3 | `PreviewDZoomOut`, `PreviewZoomOut`, `PreviewDZoomIn`, `PreviewZoomIn`, `AfZoomDrv_WaitZoomRelease_STS` +6 |
| `80758c58` | `IsBatteryIconUpdateCondition` | 660 | Dati: `gFullMode`, `gModeStatus`, `gSlideShow` | `GetCurrentModeStatus`, `UI_Check_Modechange_Mode`, `UI_Get_Function_State`, `UI_Get_Function_Item`, `UI_Get_Preview_State` +6 | `DrawBatterICon`, `OSDDrawCurrentBattery` |
| `80758eec` | `OSDDrawCurrentBattery` | 60 |  | `IsBatteryIconUpdateCondition`, `draw_battery_icon` | `Thumb_Delete_SingleOn`, `DrawBatterICon`, `TimerRecording_CheckBat` |
| `80758f28` | `OSDDrawCurrentVoiceMode` | 8 | Breve; unica chiamata a `UI_Draw_Capture` | `UI_Draw_Capture` | `HCE_OnWavOperationComplete` |
| `80758f30` | `OSDDrawBlinkMotionTimerIcon` | 136 | Dati: `bLCD_show`, `gModeStatus` | `ui_osd_timer_state`, `GetSysOSDInfo`, `UI_Draw_Capture` | — |
| `80758fb8` | `OSDDrawBlinkFlashIcon` | 208 | Dati: `bLCD_show`, `gModeStatus` | `ui_osd_flash_state`, `GetSysOSDInfo`, `UI_Get_Capture_State`, `UI_Get_Function_State`, `UI_Get_Preview_State` +2 | `CommonProcessForReleasedShutter1`, `CaptureImageSingle`, `FlashChargeError`, `FlashChargeTimerStart`, `FlashChargeTimerStop` +1 |
| `80759088` | `OSDDrawTargetBox` | 252 | Dati: `gModeStatus`, `bLCD_show`, `gTarget_Color` | `GetSysOSDInfo`, `UI_Get_Capture_State`, `UI_Get_Function_State`, `UI_Get_Preview_State`, `GetHceStatus` +1 | `HceCaptureYUVManipulation`, `CommonProcessForReleasedShutter1`, `CaptureImageContinuous`, `AFSoundnMark`, `CaptureImageSingle` +10 |
| `80759184` | `TargetColorValue` | 12 | Restituisce `gTarget_Color` | — | `GetAFTargetColor` |
| `80759190` | `OSDShowHandOn` | 152 | Dati: `gModeStatus` | `AeGetOutInfoAE_OUTINFO_HAND`, `UI_Get_Capture_State`, `ui_osd_handshake_draw`, `UI_Get_Function_State`, `UI_Get_Preview_State` | `AeSetASRBasicSet`, `AeSetNoSFMode`, `CaptureImageContinuous`, `SystemTimer` |
| `80759228` | `OSDShowHandOff` | 8 | Breve; unica chiamata a `ui_osd_handshake_draw` | `ui_osd_handshake_draw` | `Sh1ButtonReleasedForCaptureMode`, `Sh2ButtonReleasedForCaptureMode`, `Shutter1_Process`, `CaptureImageMultiple`, `Capture_Shutter2` +2 |
| `80759230` | `OSDShowVoiceMemoOff` | 136 | Dati: `bLCD_show` | `GetSysOSDInfo`, `UI_Get_Capture_State`, `UI_Get_Function_State`, `UI_Get_Preview_State`, `ui_osd_voicememo_draw` | `Sh1ButtonReleasedForCaptureMode` |
| `807592b8` | `Show_fr_registration_text` | 28 |  | `ui_osd_face_registration_text` | `SystemTimer` |
| `807592d4` | `OSDDrawModeInit` | 40 | Dati: `gMenuOnScreen` | `OSDSetInitialAttributes`, `OSDDirectDestroyWavJpegFile`, `SpectraCore_DisplayScreen` | `HCE_TestConstructor`, `CaptureConstructor`, `AviCaptureConstructor`, `HCE_VoiceRECConstructor` |
| `807592fc` | `get_picsleft_for_motion` | 44 | Dati: `sSMediaStatus` | `UI_Get_System_Info`, `GetAvailableShot` | `OSD_Get_System_Card_RemainCount_Motion` |
| `80759328` | `viewfinder_construct` | 460 | Dati: `S_info`, `gFunctionFromMenu`, `gSubMenuItem` +4 | `ui_osd_init_after_mode_change`, `GetCurrentModeStatus`, `BatteryStartLvlChk`, `Front_LCD_Make_Black_Status`, `UI_Draw_Capture` +14 | in tabella: `gui_state` |
| `807594f4` | `viewfinder_destruct` | 8 | Vuota: non fa nulla | — | in tabella: `gui_state` |
| `807594fc` | `ResourcePreLoadForChunkLoader` | 312 | Dati: `gModeStatus`, `gFileDef`, `gPb_state` +3 | `GetHceStatus`, `SW_ChunkLoad_LoadAllBlocks`, `GetSysVoiceMemo` | `HCE_OnPlaybackProcessKeys`, `viewfinder_action`, `UI_PB_Draft_Select` |
| `80759634` | `viewfinder_action` | 424 | Dati: `gModeStatus`, `Special_Register_Capture_Count`, `Special_Register_Txt` +1 | `UI_Set_Capture_State`, `SetIsGoThroughIdle`, `HCE_SetVirtualHCEMode`, `dispatch`, `OTS_UI_Draw_BG` +5 | in tabella: `gui_state` |
| `807597dc` | `osd_draw_date_time` | 8 | Breve; unica chiamata a `UI_Draw_Capture` | `UI_Draw_Capture` | `UpdateDateTime` |
| `807597e4` | `draw_battery_icon` | 8 | Breve; unica chiamata a `UI_Draw_Battery` | `UI_Draw_Battery` | `OSDDrawCurrentBattery` |
| `807597ec` | `draw_OIS_disable_icon` | 44 |  | `ui_osd_ois_state`, `UI_Draw_Capture_Changed_Menu` | `DrawBatterICon`, `TimerRecording_CheckBat` |
| `80759818` | `SW_ChunkLoad_Init` | 200 | Dati: `sgDataBlockSize`, `sgChunkLoader`, `sgCompleteResource` +4 | `DPM_MallocMemory`, `memset` | `SpectraCoreInit` |
| `807598e0` | `SW_ChunkLoad_GetLoadedBlock` | 204 | Dati: `sgDataBlockSize`, `sgValidDataMap`, `sgChunkLoader` | — | `SW_ChunkLoad_Event`, `SW_ChunkLoad_LoadAllBlocks` |
| `807599ac` | `SW_ChunkLoad_Event` | 1040 | Dati: `sgChunkLoadInitialized`, `sgFontChunk`, `sgFontChunkBaseOffset` +7 | `SW_ChunkLoad_GetLoadedBlock`, `memcpy` | `OSDPlatformUpdate` |
| `80759dbc` | `SW_ChunkLoad_LoadAllBlocks` | 112 | Dati: `sgDataBlockCount`, `sgCompleteResource` | `SW_ChunkLoad_GetLoadedBlock` | `Fpga_BMP_Write`, `FirmwareUpgrade`, `FirmwareUpgradeStandard`, `ResourcePreLoadForChunkLoader`, `osd_construct` |
| `80759e2c` | `set_widget` | 332 |  | `osd_set_item_visible`, `osd_clear_item` | — |
| `80759f78` | `event_controller` | 148 | Chiama tramite puntatore | `osd_action` | `OSDButtonEvent` |
| `8075a00c` | `SetTVChangeStatus` | 108 | Dati: `sCurrButtons`, `tv_change_status`, `bTV_Prodmode` | `UI_Get_System_Info` | `dispatch` |
| `8075a078` | `dispatch` | 316 | Dati: `is_first.0`, `sCurrButtons`, `curr_display` +5 | `osd_destruct`, `UI_Get_System_Info`, `SetTVChangeStatus`, `SpectraCoreExit`, `Reinitialize` +1 | `PictCardCheck`, `HCE_PCConstructor`, `Redraw_PlaybackIcon`, `Sh1ButtonPressedForFuncMode`, `HCE_EnterMenu` +3 |
| `8075a1b4` | `osd_set_register_item` | 12 | Imposta `curr_item` | — | `Init_Layout` |
| `8075a1c0` | `osd_set_register_string_id` | 12 | Imposta `curr_string_id` | — | `Init_Layout` |
| `8075a1cc` | `osd_get_register_item` | 12 | Restituisce `curr_item` | — | — |
| `8075a1d8` | `osd_get_register_string_id` | 12 | Restituisce `curr_string_id` | — | — |
| `8075a1e4` | `osd_get_id_list` | 32 | Breve; unica chiamata a `AppMgr_GetHashValue`. Dati: `curr_item`, `gSWInstance` | `AppMgr_GetHashValue` | `osd_set_background_color`, `osd_set_drawback`, `osd_get_drawback`, `osd_get_background_color`, `osd_get_local_pos_x` +59 |
| `8075a204` | `osd_get_string_list` | 32 | Breve; unica chiamata a `AppMgr_GetHashValue`. Dati: `curr_string_id`, `gSWInstance` | `AppMgr_GetHashValue` | `osd_set_text_id`, `osd_get_static_string` |
| `8075a224` | `osd_init` | 100 | Dati: `_osd_set_value` | `strcpy`, `SpectraCoreInit` | `_osd_init_essential` |
| `8075a288` | `osd_device_init` | 44 | Dati: `_osd_set_value` | — | `SpectraCoreResetFrameBuffer` |
| `8075a2b4` | `osd_set_language` | 16 | Breve; unica chiamata a `StringMgr_SetLanguage`. Dati: `gSWInstance` | `StringMgr_SetLanguage` | `HCE_SetupTestConstructor`, `Reinitialize`, `OSDInit` |
| `8075a2c4` | `osd_set_dpi_adjustment` | 24 | Breve; unica chiamata a `FontMgr_SetDPIAdjustment`. Dati: `gSWInstance` | `FontMgr_SetDPIAdjustment` | `OSDInitTextDPI` |
| `8075a2dc` | `get_widget_state` | 136 | Chiama tramite puntatore | — | `osd_set_state`, `osd_set_check_box`, `osd_set_font_outline_color`, `osd_set_font_color` |
| `8075a364` | `osd_set_background_color` | 92 | Dati: `gSWInstance` | `osd_get_id_list`, `PLayout_SetDrawBack`, `PLayout_SetBackColor` | — |
| `8075a3c0` | `osd_set_drawback` | 56 | Dati: `gSWInstance` | `osd_get_id_list`, `PLayout_SetDrawBack` | — |
| `8075a3f8` | `osd_get_drawback` | 48 | Dati: `gSWInstance` | `osd_get_id_list`, `PLayout_IsDrawBack` | — |
| `8075a428` | `osd_get_background_color` | 44 | Dati: `gSWInstance` | `osd_get_id_list`, `PLayout_GetBackColor` | — |
| `8075a454` | `osd_copy_clut_item` | 96 | Dati: `gSWInstance` | `OSDMgr_GetPalette`, `SpectraCoreSetPalette` | — |
| `8075a4b4` | `osd_get_local_pos_x` | 48 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetPosX` | `osd_move_item` |
| `8075a4e4` | `osd_get_local_pos_y` | 48 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetPosY` | `osd_move_item` |
| `8075a514` | `osd_get_width` | 48 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetWidth` | — |
| `8075a544` | `osd_get_height` | 48 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetHeight` | — |
| `8075a574` | `osd_move_item` | 176 |  | `osd_get_id_list`, `osd_get_local_pos_x`, `osd_get_local_pos_y`, `PWidget_SetPos`, `AppMgr_ShowWidget` | `osd_duplicate_item` |
| `8075a624` | `osd_move_item_direct` | 132 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_SetPos` | `SetScaleWidget`, `osd_duplicate_item_direct` |
| `8075a6a8` | `osd_copy_item_to_button` | 436 | Dati: `curr_item`, `gSWInstance` | `osd_get_id_list`, `PWidget_GetSkinIndex`, `PWidget_GetType`, `PWidget_SetSkinIndex`, `PButton_SetIcon` +1 | — |
| `8075a85c` | `osd_duplicate_item_direct` | 152 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetParent`, `AppMgr_HitTest`, `AppMgr_ShowWidget`, `osd_move_item_direct` | — |
| `8075a8f4` | `osd_set_item_size` | 152 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_SetHeight`, `PWidget_SetWidth` | `SetScaleWidget` |
| `8075a98c` | `osd_update` | 12 | Breve; unica chiamata a `AppMgr_Update`. Dati: `gSWInstance` | `AppMgr_Update` | `osd_start_animation`, `osd_stop_animation` |
| `8075a998` | `osd_set_push_layout` | 56 | Dati: `gSWInstance` | `osd_get_id_list`, `AppMgr_PushLayout` | — |
| `8075a9d0` | `osd_set_top_layout_visible` | 56 | Dati: `gSWInstance` | `osd_get_id_list`, `AppMgr_ShowLayout` | `Init_Layout` |
| `8075aa08` | `osd_get_item_visible` | 52 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetFlags` | `osd_check_item_position` |
| `8075aa3c` | `osd_set_frame` | 120 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetType`, `PBitmap_SetFrame` | — |
| `8075aab4` | `osd_set_state` | 108 | Dati: `gSWInstance` | `osd_get_id_list`, `get_widget_state`, `PWidget_SetState` | `osd_set_focus_layout` |
| `8075ab20` | `osd_get_state` | 180 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetState` | — |
| `8075abd4` | `osd_get_focus` | 32 | Breve; unica chiamata a `InputMgr_GetWidgetFocus`. Dati: `gSWInstance` | `InputMgr_GetWidgetFocus` | — |
| `8075abf4` | `osd_set_focus` | 44 | Dati: `gSWInstance` | `osd_get_id_list`, `InputMgr_SetWidgetFocus` | — |
| `8075ac20` | `osd_set_focus_layout` | 248 | Dati: `gSWInstance` | `osd_get_id_list`, `PLayout_GetNumChildren`, `PLayout_GetChild`, `PWidget_GetState`, `PWidget_SetState` +1 | — |
| `8075ad18` | `osd_get_num_children` | 44 | Dati: `gSWInstance` | `osd_get_id_list`, `PLayout_GetNumChildren` | — |
| `8075ad44` | `get_widget_orient` | 152 | Chiama tramite puntatore | — | `osd_set_text_property` |
| `8075addc` | `osd_set_text_property` | 212 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_SetFontSize`, `PWidget_SetIndent`, `get_widget_orient`, `PWidget_SetOrientation` | — |
| `8075aeb0` | `osd_get_text_Orientation` | 44 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetOrientation` | — |
| `8075aedc` | `osd_get_text_width` | 452 | Dati: `gSWInstance` | `memset`, `osd_get_id_list`, `strlen`, `StringMgr_MBStoWCS`, `PWidget_GetFontIndex` +5 | — |
| `8075b0a0` | `osd_set_text_id` | 96 | Dati: `gSWInstance` | `osd_get_id_list`, `osd_get_string_list`, `StringMgr_GetStaticString`, `PWidget_SetText` | `OSDPwSetText` |
| `8075b100` | `osd_set_text` | 96 | Dati: `gSWInstance` | `osd_get_id_list`, `strlen`, `StringMgr_MBStoWCS`, `PWidget_SetText` | `OSDPwSetText` |
| `8075b160` | `osd_set_unicode_text` | 56 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_SetText` | `OSDPwSetText` |
| `8075b198` | `osd_get_item_type` | 204 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetType` | `osd_set_statusbar_range`, `osd_set_statusbar_position` |
| `8075b264` | `osd_set_statusbar_range` | 276 | Dati: `gSWInstance` | `osd_get_id_list`, `osd_get_item_type`, `PProgressBar_SetMaxPos`, `PSlider_SetRange`, `PScrollBar_SetIncrement` +1 | — |
| `8075b378` | `osd_set_statusbar_position` | 244 | Dati: `gSWInstance` | `osd_get_id_list`, `osd_get_item_type`, `PProgressBar_SetPos`, `PSlider_SetPosition`, `PScrollBar_GetIncrement` +1 | — |
| `8075b46c` | `osd_set_check_box` | 88 | Dati: `gSWInstance` | `osd_get_id_list`, `get_widget_state`, `PWidget_SetState` | — |
| `8075b4c4` | `osd_clear_item` | 60 | Dati: `gSWInstance` | `osd_get_id_list`, `AppMgr_ShowWidget` | `set_widget` |
| `8075b500` | `osd_clear_screen` | 16 | Breve; unica chiamata a `OSDMgr_ClearScreen`. Dati: `gSWInstance` | `OSDMgr_ClearScreen` | — |
| `8075b510` | `osd_refresh` | 44 | Dati: `gSWInstance` | `osd_get_id_list`, `OSDMgr_AddDirtyRect` | — |
| `8075b53c` | `osd_refresh_screen` | 84 | Dati: `gSWInstance` | `OSDMgr_GetFrameDims`, `OSDMgr_AddDirtyArea` | — |
| `8075b590` | `osd_refresh_widget_for_tv` | 156 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetPosX`, `PWidget_GetPosY`, `PWidget_GetWidth`, `PWidget_GetHeight` +1 | — |
| `8075b62c` | `osd_set_alpha` | 56 | Dati: `gSWInstance` | `osd_get_id_list`, `PLayout_SetAlpha` | — |
| `8075b664` | `osd_textwidth_cal` | 360 | Dati: `gSWInstance` | `osd_get_id_list`, `strlen`, `StringMgr_MBStoWCS`, `PWidget_GetFontIndex`, `PWidget_GetFontSize` +4 | — |
| `8075b7cc` | `get_screen_position` | 76 | Dati: `gSWInstance` | `PWidget_CalcScreenPos` | `osd_duplicate_item`, `osd_get_screen_pos_y`, `osd_get_screen_pos_x`, `osd_check_item_position`, `osd_check_item_position_nonvisble` |
| `8075b818` | `osd_duplicate_item` | 160 | Dati: `gSWInstance` | `osd_get_id_list`, `get_screen_position`, `PWidget_GetParent`, `AppMgr_HitTest`, `AppMgr_ShowWidget` +1 | — |
| `8075b8b8` | `osd_get_screen_pos_y` | 36 | Breve; unica chiamata a `get_screen_position` | `get_screen_position` | — |
| `8075b8dc` | `osd_get_screen_pos_x` | 36 | Breve; unica chiamata a `get_screen_position` | `get_screen_position` | — |
| `8075b900` | `osd_move_item_touchDrag` | 284 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetParent`, `PWidget_CalcScreenPos`, `PWidget_GetWidth`, `PWidget_GetHeight` +1 | — |
| `8075ba1c` | `osd_check_item_position` | 216 |  | `osd_get_id_list`, `get_screen_position`, `PWidget_GetWidth`, `PWidget_GetHeight`, `osd_get_item_visible` | — |
| `8075baf4` | `osd_check_item_position_nonvisble` | 192 |  | `osd_get_id_list`, `get_screen_position`, `PWidget_GetWidth`, `PWidget_GetHeight` | — |
| `8075bbb4` | `osd_set_position_item_event` | 124 | Dati: `gSWInstance` | `osd_get_id_list`, `AppMgr_HitTest`, `AppMgr_SendEvent` | — |
| `8075bc30` | `osd_set_register_event` | 56 | Dati: `gSWInstance` | `osd_get_id_list`, `AppMgr_RegisterEvent` | — |
| `8075bc68` | `osd_init_animation` | 8 | Breve; unica chiamata a `ExtApp_Initialize` | `ExtApp_Initialize` | — |
| `8075bc70` | `osd_get_animation_service` | 28 | Breve; unica chiamata a `ExtApp_AnimationService` | `ExtApp_AnimationService` | — |
| `8075bc8c` | `osd_set_frame_ani_property` | 140 | Dati: `gSWInstance` | `osd_get_id_list`, `ExtApp_FA_SetStartFrame`, `ExtApp_FA_SetEndFrame`, `ExtApp_FA_SetFramesPerSecond`, `ExtApp_FA_SetNumberTrips` +1 | — |
| `8075bd18` | `osd_set_size_ani_property` | 164 | Dati: `gSWInstance` | `osd_get_id_list`, `ExtApp_SA_SetStartWH`, `ExtApp_SA_SetEndWH`, `ExtApp_SA_SetAnchorBase`, `ExtApp_SA_SetTravelTime` +2 | — |
| `8075bdbc` | `osd_set_path_ani_property` | 148 | Dati: `gSWInstance` | `osd_get_id_list`, `ExtApp_PA_SetStartXY`, `ExtApp_PA_SetEndXY`, `ExtApp_PA_SetTravelTime`, `ExtApp_PA_SetNumberTrips` +1 | — |
| `8075be50` | `osd_set_move_ani_property` | 216 | Dati: `gSWInstance` | `osd_get_id_list`, `ExtApp_MA_SetStartXY`, `ExtApp_MA_SetUpLeftXY`, `ExtApp_MA_SetLowRightXY`, `ExtApp_MA_SetAccX` +5 | — |
| `8075bf28` | `osd_set_register_animation_complete` | 8 | Breve; unica chiamata a `ExtApp_RegisterAniDoneCB` | `ExtApp_RegisterAniDoneCB` | — |
| `8075bf30` | `osd_start_animation` | 196 | Dati: `gSWInstance` | `osd_get_id_list`, `ExtApp_FA_StartAnimation`, `osd_update`, `ExtApp_MA_StartAnimation`, `ExtApp_PA_StartAnimation` +1 | — |
| `8075bff4` | `osd_stop_animation` | 196 | Dati: `gSWInstance` | `osd_get_id_list`, `ExtApp_FA_StopAnimation`, `osd_update`, `ExtApp_MA_StopAnimation`, `ExtApp_PA_StopAnimation` +1 | — |
| `8075c0b8` | `osd_get_bitmap_icon` | 68 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetWidget` | `osd_set_icon_to_button` |
| `8075c0fc` | `osd_set_icon_to_button` | 184 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetType`, `osd_get_bitmap_icon`, `PButton_SetIcon` | — |
| `8075c1b4` | `osd_get_widget_text` | 44 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetText` | — |
| `8075c1e0` | `osd_get_static_string` | 40 | Dati: `gSWInstance` | `osd_get_string_list`, `StringMgr_GetStaticString` | — |
| `8075c208` | `osd_set_text_Bold` | 84 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetFontFlags`, `PWidget_SetFontFlags` | — |
| `8075c25c` | `osd_remove_text_Bold` | 80 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetFontFlags`, `PWidget_SetFontFlags` | — |
| `8075c2ac` | `osd_set_text_OutLine` | 84 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetFontFlags`, `PWidget_SetFontFlags` | — |
| `8075c300` | `osd_remove_text_OutLine` | 80 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetFontFlags`, `PWidget_SetFontFlags` | — |
| `8075c350` | `osd_set_text_ellipses` | 84 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetFontFlags`, `PWidget_SetFontFlags` | — |
| `8075c3a4` | `osd_remove_text_ellipses` | 80 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetFontFlags`, `PWidget_SetFontFlags` | — |
| `8075c3f4` | `osd_get_skin_index` | 48 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetSkinIndex` | — |
| `8075c424` | `osd_set_skin_index` | 72 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_SetSkinIndex` | — |
| `8075c46c` | `osd_show_basic_widget` | 152 | Dati: `gSWInstance` | `AppMgr_GetHeadLayout`, `AppMgr_ShowWidget`, `PWidget_GetParent` | `osd_set_item_visible` |
| `8075c504` | `osd_set_item_visible` | 176 | Dati: `gSWInstance` | `osd_get_id_list`, `AppMgr_ShowWidget`, `osd_show_basic_widget` | `PWDisplayWidget`, `set_widget` |
| `8075c5b4` | `get_state2index` | 208 |  | `__floatsidf`, `pow`, `__eqdf2`, `__adddf3` | `osd_get_font_color`, `osd_set_font_outline_color`, `osd_set_font_color` |
| `8075c684` | `osd_get_font_color` | 88 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_GetState`, `get_state2index`, `PWidget_GetFontColor` | — |
| `8075c6dc` | `osd_set_font_outline_color` | 128 | Dati: `gSWInstance` | `osd_get_id_list`, `PWidget_SetFontFlags`, `get_widget_state`, `get_state2index`, `PWidget_SetOutlineColor` | — |
| `8075c75c` | `osd_set_font_color` | 104 | Dati: `gSWInstance` | `osd_get_id_list`, `get_widget_state`, `get_state2index`, `PWidget_SetFontColor` | — |
| `8075c7c4` | `osd_construct` | 128 | Dati: `gModeStatus`, `curr_display`, `gui_state` +1 | `OSDUpdate`, `SW_ChunkLoad_LoadAllBlocks` | `dispatch` |
| `8075c844` | `osd_destruct` | 64 | Dati: `curr_display`, `gui_state` | `PWTouchClearScreen` | `Sub_OSDClearScreen`, `HCE_ChangeHCEMode`, `dispatch` |
| `8075c884` | `osd_action` | 64 | Dati: `curr_display`, `gui_state` | `OSDUpdate` | `event_controller` |
| `8075c8c4` | `SpectraCore_DisplayScreen` | 104 | Dati: `gModeStatus` | `GetCurrentModeStatus`, `dispatch` | `Init_Osd`, `CaptureConstructor`, `OSDDrawModeInit` |
| `8075c92c` | `internal_MEM_Malloc` | 240 |  | — | `DPM_MallocMemory`, `DPM_ReallocMemory` |
| `8075ca1c` | `internal_MEM_Free` | 344 | Testi: `internal_MEM_Free() BAD 0x%08lx`, `TWORK_MENU_USB_COMPUTER`, `WORK_MENU_USB_COMPUTER`. Dati: `gSWInstance` | `sprintf`, `AppMgr_Printf` | `DPM_FreeMemory`, `DPM_ReallocMemory` |
| `8075cb74` | `DPM_InitMemory` | 136 | Dati: `g_DPM_MemSize`, `g_DPM_MemTop`, `g_DPM_MemBase` +2 | `GetSpectraCoreMemoryBlockSize` | `set_heap_memory` |
| `8075cbfc` | `DPM_MallocMemory` | 248 | Dati: `g_DPM_MemSemaphore`, `g_DPM_MemRegions`, `g_DPM_MemTop` +2 | `OsThreadSleepMS`, `internal_MEM_Malloc` | `SW_ChunkLoad_Init`, `PW_Decomp_AllocateMemory`, `SpectraCoreInit`, `AppMgr_CreateInstance`, `FontMgr_LoadChunk` +25 |
| `8075ccf4` | `DPM_FreeMemory` | 232 | Dati: `g_DPM_MemSemaphore`, `g_DPM_MemRegions`, `g_DPM_MemSize` +3 | `OsThreadSleepMS`, `internal_MEM_Free` | `PW_Decomp_FreeMemory`, `AppMgr_Shutdown`, `FontMgr_Shutdown`, `OSDMgr_Shutdown`, `OSDMgr_DecompressBMPByIndex` +23 |
| `8075cddc` | `DPM_ReallocMemory` | 576 | Dati: `g_DPM_MemSemaphore`, `g_DPM_MemRegions`, `g_DPM_MemSize` +3 | `OsThreadSleepMS`, `internal_MEM_Malloc`, `memcpy`, `internal_MEM_Free` | `StringMgr_AllocateStringBuffer`, `StringMgr_StringTable_SetString`, `ft_realloc`, `_hb_realloc`, `HB_OpenTypeShape` |
| `8075d01c` | `DPM_ExitMemory` | 56 | Dati: `g_DPM_MemBase`, `g_DPM_MemSize` | `memset` | — |
| `8075d054` | `DPM_ShowMemoryUsed` | 60 | Testi: `%d: %ld`. Dati: `gSWInstance`, `g_DPM_MemUsed` | `AppMgr_Printf` | — |
| `8075d090` | `PW_Decomp_AllocateMemory` | 8 | Breve; unica chiamata a `DPM_MallocMemory` | `DPM_MallocMemory` | — |
| `8075d098` | `PW_Decomp_FreeMemory` | 8 | Breve; unica chiamata a `DPM_FreeMemory` | `DPM_FreeMemory` | — |
| `8075d0a0` | `SpectraCoreSetPalette` | 296 |  | `I43_SetOSDCLUTEx` | `osd_copy_clut_item`, `SpectraCoreInit` |
| `8075d1c8` | `SpectraCoreResetFrameBuffer` | 100 |  | `I43_GetDramImgParams`, `osd_device_init` | `_osd_init_essential` |
| `8075d2f4` | `SpectraCoreExit` | 100 | Dati: `gSWInstance`, `core_ready`, `resouce_file` | `AppMgr_Shutdown`, `set_heap_memory`, `DirectFsFileClose` | `dispatch` |
| `8075d358` | `read_chunk_load` | 184 | Dati: `resouce_file`, `_osd_set_value` | `DirectFsFileRelSeek`, `DirectFsFileRead`, `DirectFsFileOpen` | via puntatore: `SpectraCoreInit` |
| `8075d410` | `PW_ASSERT` | 8 | Vuota: non fa nulla | — | `AppMgr_LoadHashChunk`, `AppMgr_GetHashValue`, `AppMgr_ReportError`, `FontMgr_LoadChunk`, `FontMgr_CalcStartPos` +56 |
| `8075d418` | `SpectraCoreInit` | 332 | Dati: `_osd_set_value`, `core_buffer`, `gSWInstance` +2 | `set_heap_memory`, `DPM_MallocMemory`, `SW_ChunkLoad_Init`, `AppMgr_CreateInstance`, `memset` +9 | `osd_init` |
| `8075d564` | `OSDPlatformUpdate` | 792 | Dati: `gSYSTEM`, `_osd_set_value`, `core_buffer` +3 | `SW_ChunkLoad_Event`, `CPU_FlushDCacheRegion`, `Refresh_TV_Coordinate`, `tv_stretch_buffer` | via puntatore: `SpectraCoreInit` |
| `8075d87c` | `OSDClearCorebuffer` | 24 | Breve; unica chiamata a `memset`. Dati: `core_buffer` | `memset` | — |
| `8075d894` | `OSDSaveBuffer` | 148 | Dati: `core_buffer` | — | — |
| `8075d928` | `SpectraCore_WaitForSemaphore` | 32 | Dati: `gSpectraCoreSemaphore` | — | — |
| `8075d948` | `SpectraCore_GetSemaphore` | 36 | Dati: `gSpectraCoreSemaphore` | — | — |
| `8075d96c` | `SpectraCore_ReleaseSemaphore` | 12 | Azzera `gSpectraCoreSemaphore` | — | — |
| `8075d978` | `OSDTextCLUTColor` | 412 |  | `I43_SetOSDDisplayAttr` | `AwbOSDTextCLUTColor`, `PM_WavInteractiveTest`, `DefectBin_Get`, `FirmwareUpgrade`, `DefectBin_Set` +7 |
| `8075db14` | `HCE_OSDDefaultFontSizeSet` | 48 | Breve; unica chiamata a `I43_SetOSDDisplayAttr` | `I43_SetOSDDisplayAttr` | `HCE_TestConstructor`, `FirmwareUpgrade`, `FirmwareUpgradeStandard`, `TextDraw`, `OSDTextOut` +3 |
| `8075db44` | `OSDTextOut` | 272 |  | `HCE_OSDDefaultFontSizeSet`, `strlen`, `I43_SetMemLocationPtr`, `I43_OSDTextOut`, `I43_SetOSDDisplayAttr` | `PM_WavInteractiveTest`, `fwup_show_diaglogue`, `DefectBin_Get`, `FirmwareUpgrade`, `DefectBin_Set` +9 |
| `8075dc54` | `OSDTextMsg` | 188 | Dati: `ulFontDefault` | `I43_SetOSDDisplayAttr`, `OSDTextCLUTColor`, `OSDTextOut` | `OIS_Centering`, `OIS_ReturntoCenter_2`, `OIS_Download`, `Zoom_Backlash_STS`, `PM_ControlInspectionMark` +9 |
| `8075dd10` | `OSDTextOutID` | 316 | Dati: `sDefaultStrID`, `ulFontDefault` | `HCE_OSDDefaultFontSizeSet`, `I43_OSDTextOutID`, `OSDTextOut`, `I43_SetOSDDisplayAttr` | — |
| `8075de4c` | `OSDDrawText` | 336 |  | `HCE_OSDDefaultFontSizeSet`, `strlen`, `I43_SetMemLocationPtr`, `I43_OSDDrawText`, `I43_SetOSDDisplayAttr` | `OSDDrawTextID` |
| `8075df9c` | `OSDDrawTextID` | 428 | Dati: `sDefaultStrID`, `ulFontDefault` | `HCE_OSDDefaultFontSizeSet`, `I43_OSDDrawTextID`, `OSDDrawText`, `I43_SetOSDDisplayAttr` | — |
| `8075e148` | `OSDMultiTextOut` | 68 | Dati: `ulFontDefault` | `OSDTextOut` | `AeDebugDisplayYRGB`, `AwbOSDMultiTextOut`, `PuntOSDDisplay`, `AF_OSD`, `AF_OSD_Color` |
| `8075e18c` | `UpdateCLUT` | 56 |  | `I43_SetOSDCLUTEx` | `CopyCLUTItem`, `OSDShadowPallete` |
| `8075e1c4` | `CopyCLUTItem` | 64 | Dati: `gOSDPalette` | `UpdateCLUT` | — |
| `8075e204` | `OSDClearScreen` | 8 | Breve; unica chiamata a `PWClearScreen` | `PWClearScreen` | `OIS_Centering`, `SeqforFlashTableFindFullDistance`, `SeqforFlashTable`, `AwbClearOsd`, `HCE_PCDestructor` +15 |
| `8075e20c` | `OSDHLRect` | 284 |  | `I43_SetOSDDisplayAttr`, `I43_OSDDrawShape` | — |
| `8075e328` | `OSDHLRoundRect` | 416 |  | `I43_SetOSDDisplayAttr`, `I43_OSDDrawShape` | — |
| `8075e4c8` | `OSDDraw3DRect` | 604 |  | `I43_SetOSDDisplayAttr`, `I43_OSDDrawShape` | — |
| `8075e724` | `OSDDrawGradientBox` | 292 |  | `I43_SetOSDDisplayAttr`, `I43_OSDDrawShape` | — |
| `8075e848` | `OSDClearPart` | 172 | Dati: `sSysSet` | `I43_SetOSDDisplayAttr`, `I43_OSDDrawShape` | `OIS_Download`, `Zoom_Backlash_STS`, `AeHWScreenTextOut`, `AwbOSDClearPart`, `Thumb_Delete_SingleOn` +2 |
| `8075e8f4` | `OSDClearGraphicLayer` | 124 | Dati: `gCoachMode` | `I43_GetParam`, `I43_SetGDA`, `I43_DrawShape` | — |
| `8075e970` | `OSDShadowPallete` | 332 | Dati: `gOSDPalette` | `UpdateCLUT` | `OSDShadowErrorMsgPallete` |
| `8075eabc` | `OSDShadowErrorMsgPallete` | 120 | Dati: `fcolor.1`, `nColorSave.2` | `OSDShadowPallete` | — |
| `8075eb34` | `OSDSetBitmapColor` | 56 |  | `I43_SetOSDDisplayAttr` | — |
| `8075eb6c` | `UpdatePenColor` | 52 |  | `I43_SetOSDDisplayAttr` | — |
| `8075eba0` | `UpdateFrameThickness` | 52 |  | `I43_SetOSDDisplayAttr` | — |
| `8075ebd4` | `MenuOsdAttrib` | 704 | Dati: `gAdjControl`, `TestModeTvFlag`, `sCurrButtons` +6 | `I43_SetOSDDisplayAttr`, `I43_SetGDA`, `UI_Get_System_Info`, `PWTouchClearScreen` | `HCE_PCConstructor`, `HCE_PlaybackConstructor`, `TM_MainFCTSelectTV`, `HCE_TestConstructor`, `FirmwareUpgradeStandard` +6 |
| `8075ee94` | `OSDSetInitialAttributes` | 668 | Dati: `sCurrButtons`, `gSYSTEM`, `gCurrentDisplayWidth` +4 | `I43_SetOSDDisplayAttr`, `I43_SetGDA`, `ConfigGet` | `Init_Osd`, `CaptureConstructor`, `OSDDrawModeInit` |
| `8075f130` | `ConfigImagePrint` | 128 | Dati: `sSysSet`, `gModeStatus` | `I43_ConfigCapture` | `HceMain`, `Cmd_Set`, `SetSize`, `SetImprint`, `HCE_WaitForMsg` +3 |
| `8075f1b0` | `LoadImagePrint` | 812 | Testi: `%04d/%02d/%02d`, `%s %02d:%02d`, `%02d/%02d/%04d`. Dati: `gFrontLcdFlag`, `sSysSet`, `sCapResolutions` | `GetSysFrame`, `I43_ConfigCapture`, `GetSysCartoon`, `UI_Get_Value`, `IsTVConnected` +9 | `HceMain`, `HCE_WaitForMsg` |
| `8075f4dc` | `CalcY` | 76 |  | — | `SetImagePrint` |
| `8075f528` | `CalcU` | 68 |  | — | `SetImagePrint` |
| `8075f56c` | `CalcV` | 72 |  | — | `SetImagePrint` |
| `8075f5b4` | `OSDCtrlRoundValueChange` | 104 |  | — | — |
| `8075f61c` | `stretch_buffer` | 328 |  | — | — |
| `8075f764` | `tv_stretch_buffer` | 432 | Dati: `gScaleval_dst_height`, `gScaleval_src_height`, `gOSDFrameW` +2 | — | `OSDPlatformUpdate` |
| `8075f914` | `Refresh_TV_Coordinate` | 268 |  | `GetSysVideoOut` | `OSDPlatformUpdate` |
| `8075fa20` | `CheckLongButtonPressed` | 216 |  | `OsThreadSleepMS`, `I43_GetParam` | `CheckLongUpDownBtn`, `CheckLongLeftRightBtn` |
| `8075faf8` | `CheckLongUpDownBtn` | 36 | Breve; unica chiamata a `CheckLongButtonPressed` | `CheckLongButtonPressed` | — |
| `8075fb1c` | `CheckLongLeftRightBtn` | 36 | Breve; unica chiamata a `CheckLongButtonPressed` | `CheckLongButtonPressed` | — |
| `8075fb40` | `Check_Id_In` | 1408 | Dati: `sTouch_Info`, `gModeStatus`, `utemp_touch` +2 | `UI_Get_PB_State`, `Exception_PB_Sound`, `HapticSound_Play`, `GetHceStatus`, `Air_UI_Btn_Get_Pressed_Status` +2 | `ui_osd_touch_long`, `ui_osd_touch_push` |
| `807600c0` | `Check_Id_Out` | 840 | Dati: `gModeStatus` | `UI_Get_Function_Item`, `UI_Get_Setup_Item`, `UI_Get_Pictbridge_State`, `UI_Get_PB_State`, `UI_Get_Setup_State` +3 | `ui_osd_touch_push` |
| `80760408` | `OsdState` | 144 | Dati: `gOsdState` | — | `ui_osd_get_layout_id`, `OSD_Get_Data_Multi_Language_Test_Mode`, `ui_make_menu_data_level2`, `ui_osd_multi_language_test_state`, `ui_osd_touch_area_test_state` +62 |
| `80760498` | `ui_osd_widget_visible` | 68 | Dati: `gSWInstance` | `AppMgr_GetHashValue`, `PWidget_GetFlags` | `ui_osd_battery_draw`, `ui_osd_check_widget_press`, `ui_osd_check_widget_press_exception`, `ui_osd_touch_push_still_l1`, `ui_osd_touch_push_still_l2` +10 |
| `807604dc` | `OsdSwGetWidgetRect` | 124 | Dati: `gSWInstance` | `PWidget_GetPosX`, `PWidget_GetPosY`, `PWidget_GetWidth`, `PWidget_GetHeight` | — |
| `80760558` | `ui_osd_get_layout_id` | 136 |  | `OSD_Get_System_MainMode`, `OsdState` | `osd_debug`, `ui_osd_battery_draw`, `ui_osd_page_animation_init`, `ui_osd_touch_lock_key_hover`, `ui_osd_touch_lock_key_move` +76 |
| `807605e0` | `GetWidgetState` | 96 | Dati: `gOSDPalette` | — | `ui_osd_dcm_indicator_draw` |
| `80760640` | `ui_osd_widget_state` | 120 | Dati: `gSWInstance` | `AppMgr_GetHashValue`, `PWidget_GetState` | — |
| `807606b8` | `ui_get_osd_if_data_sysmode` | 224 | Dati: `gOsdMenuInfo`, `gOSDPalette` | `OSD_Get_System_MainMode` | `ui_osd_draw_mode_icon` |
| `80760798` | `ui_osd_find_menuId` | 188 | Dati: `gOsdMenuInfo` | — | `ui_osd_setup_draw_level1_pressed` |
| `80760854` | `ui_osd_find_iconid` | 188 | Dati: `gOsdMenuInfo` | — | `ui_osd_level2_slidebar_draw_preset`, `ui_osd_level2_slidebar_draw` |
| `80760910` | `ui_osd_f_number_state_get` | 12 | Restituisce `gOsdIfFNumberState` | — | `ui_osd_fnum_indicator_draw` |
| `8076091c` | `ui_osd_f_number_state_set` | 12 | Imposta `gOsdIfFNumberState` | — | `ui_osd_f_number_state` |
| `80760928` | `ui_osd_shutter_speed_state_get` | 12 | Restituisce `gOsdIfShutterSpeedState` | — | `ui_osd_shutterspeed_indicator_draw` |
| `80760934` | `ui_osd_shutter_speed_state_set` | 12 | Imposta `gOsdIfShutterSpeedState` | — | `ui_osd_shutter_speed_state` |
| `80760940` | `ui_osd_flash_state_get` | 12 | Restituisce `gOsdIfFlashState` | — | `ui_osd_menu_icon_data` |
| `8076094c` | `ui_osd_flash_state_set` | 12 | Imposta `gOsdIfFlashState` | — | `ui_osd_flash_state` |
| `80760958` | `ui_osd_timer_state_get` | 12 | Restituisce `gOsdIfTimerState` | — | `ui_osd_menu_icon_data` |
| `80760964` | `ui_osd_timer_state_set` | 12 | Imposta `gOsdIfTimerState` | — | `ui_osd_timer_state` |
| `80760970` | `ui_osd_ois_state_get` | 12 | Restituisce `gOsdIfOpsState` | — | `IsInfoMenu`, `ui_osd_ois_indicator_draw`, `ui_osd_menu_icon_data` |
| `8076097c` | `ui_osd_ois_state_set` | 12 | Imposta `gOsdIfOpsState` | — | `ui_osd_ois_state` |
| `80760988` | `ui_osd_resizable_get` | 72 |  | `OSD_Get_Data_SizeX_PB`, `OSD_Get_Data_SizeY_PB` | `ui_make_menu_data_level2` |
| `807609d0` | `ui_osd_size_ratio` | 140 |  | — | `ui_make_menu_data_level2` |
| `80760a5c` | `IsMediaPlayable` | 8 | Restituisce sempre 0 | — | — |
| `80760a64` | `ui_osd_thumbnail_type_enum` | 84 |  | `OSD_Get_Data_Thumbnail_Type` | `ui_osd_thumbnail_cusor_draw`, `ui_osd_thumbnail_mark_draw_bg`, `ui_osd_thumbnail_indicator_draw_bg`, `ui_osd_thumbnail_mark_draw`, `ui_osd_thumbnail_indicator_draw` +6 |
| `80760ab8` | `Position2VolumeLevel` | 40 |  | — | `ui_osd_touch_push_pb_l2` |
| `80760ae0` | `ui_osd_get_connect_tv` | 16 | Dati: `DualOsdCheck` | — | `IsInfoMenu`, `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `ui_osd_init_after_mode_change`, `ui_osd_draw_mode_change` +8 |
| `80760af0` | `ui_osd_set_connect_tv` | 36 | Dati: `DualOsdCheck` | — | `ui_osd_dual_osd_state` |
| `80760b14` | `ui_osd_draw_base_layout` | 176 | Dati: `gOsdBaseLayout`, `gSWInstance` | `AppMgr_GetHashValue`, `AppMgr_ShowWidget`, `AppMgr_ShowLayout` | `ui_osd_caution_draw`, `ui_osd_caution_black_draw`, `ui_osd_caution_count_black_draw`, `ui_osd_confirm_draw`, `ui_osd_confirm_black_draw` +12 |
| `80760bc4` | `TextToBmp` | 244 | Dati: `gOSDPalette`, `gSWInstance` | `AppMgr_GetHashValue`, `AppMgr_ShowWidget`, `PBitmap_SetFrame` | `ui_osd_draw_remain_count`, `ui_osd_draw_remain_time`, `ui_osd_draw_datetime`, `ui_osd_zoombar_magnify_draw`, `ui_osd_dir_file_draw` +3 |
| `80760cb8` | `ui_osd_text_draw` | 164 | Dati: `gSWInstance`, `gOsdWText` | `AppMgr_GetHashValue`, `AppMgr_ShowWidget`, `strlen`, `StringMgr_MBStoWCS`, `PWidget_SetText` | `osd_debug`, `ui_osd_fnum_indicator_draw`, `ui_osd_shutterspeed_indicator_draw`, `ui_osd_playback_zoom_magnify_text_draw`, `ui_osd_confirm_draw_sw` +20 |
| `80760d5c` | `osd_debug` | 180 | Dati: `gOsdDebugMsgText`, `gSWInstance` | `ui_osd_get_layout_id`, `OSD_Get_Data_Multi_Language_Test_Mode`, `ui_osd_text_draw`, `AppMgr_GetHashValue`, `PWidget_SetOrientation` +2 | — |
| `80760e10` | `roundup` | 152 |  | `__gesf2`, `__extendsfdf2`, `__adddf3`, `__fixdfsi`, `__subdf3` | `ui_osd_slidebar_step_value` |
| `80760ea8` | `ui_osd_error_value_print` | 8 | Vuota: non fa nulla | — | — |
| `80760eb0` | `OSD_Get_System_PowerOff` | 20 | Dati: `gModeStatus` | — | `ui_osd_gps_city_draw` |
| `80760ec4` | `OSD_Get_System_MainMode` | 28 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_osd_get_layout_id`, `ui_get_osd_if_data_sysmode`, `IsInfoMenu`, `ui_make_menu_data_level1`, `ui_make_menu_data_level2` +39 |
| `80760ee0` | `OSD_Get_System_MainMode_Prev` | 28 | Breve; unica chiamata a `UI_Get_System_Info_Prev_Mode` | `UI_Get_System_Info_Prev_Mode` | `ui_make_menu_data_level2`, `ui_make_menu_data_setup1`, `IsOsdLevel2Draw`, `IsOsdLevel2EtcDraw`, `ui_osd_setup_draw_category` +1 |
| `80760efc` | `OSD_Get_System_SceneState` | 28 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `IsInfoMenu`, `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `ui_osd_draw_mode_icon`, `ui_osd_mode_init_clear` +1 |
| `80760f18` | `OSD_Get_System_Smart_Auto_State` | 8 | Breve; unica chiamata a `SmartAuto_GetSmartMode` | `SmartAuto_GetSmartMode` | `ui_osd_draw_mode_icon` |
| `80760f20` | `OSD_Get_System_Smart_Auto_Sub_State` | 8 | Breve; unica chiamata a `SmartAuto_GetSubSmartMode` | `SmartAuto_GetSubSmartMode` | `ui_osd_smartauto_action_icon_draw`, `OsdSwSystemStateDraw` |
| `80760f28` | `OSD_Get_System_SceneState_Prev` | 28 | Breve; unica chiamata a `UI_Get_System_Info_Prev_Mode` | `UI_Get_System_Info_Prev_Mode` | `ui_make_menu_data_level2`, `ui_make_menu_data_setup1` |
| `80760f44` | `OSD_Get_System_CardState` | 28 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `IsInfoMenu`, `ui_make_menu_data_level2`, `OsdSwSystemStateDraw` |
| `80760f60` | `OSD_Get_System_BatteryLevel` | 28 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_osd_gps_city_draw`, `ui_osd_battery_draw`, `OsdSwSystemStateDraw` |
| `80760f7c` | `OSD_Get_System_Card_RemainCount` | 28 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `IsInfoMenu`, `ui_make_menu_data_level2`, `OsdSwSystemStateDraw` |
| `80760f98` | `OSD_Get_System_Card_RemainCount_Motion` | 8 | Breve; unica chiamata a `get_picsleft_for_motion` | `get_picsleft_for_motion` | `ui_make_menu_data_level2` |
| `80760fa0` | `OSD_Get_System_Card_RemainTime` | 8 | Breve; unica chiamata a `UI_Get_System_Info_TIME` | `UI_Get_System_Info_TIME` | `OsdSwSystemStateDraw` |
| `80760fa8` | `OSD_Get_System_HandShake` | 28 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | — |
| `80760fc4` | `OSD_Get_System_VoiceMemo` | 28 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `ui_make_menu_data_setup1`, `OsdSwSystemStateDraw` |
| `80760fe0` | `OSD_Get_System_OpticalZoom_TotalStep` | 28 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_osd_zoombar_draw_position` |
| `80760ffc` | `OSD_Get_System_OpticalZoom_CurrentStep` | 28 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_make_menu_data_level2`, `ui_make_menu_data_level3`, `ui_osd_longtime_draw`, `OsdSwSystemStateDraw` |
| `80761018` | `OSD_Get_System_DigitalZoom_TotalStep` | 28 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_osd_zoombar_draw_position` |
| `80761034` | `OSD_Get_System_DigitalZoom_CurrentStep` | 28 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `IsInfoMenu`, `ui_make_menu_data_level2`, `OsdSwSystemStateDraw` |
| `80761050` | `OSD_Get_System_DigitalZoom_DisableFlag` | 28 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `OsdSwSystemStateDraw` |
| `8076106c` | `OSD_Get_System_Frame_Guide_State` | 28 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `OsdSwSystemStateDraw` |
| `80761088` | `OSD_Get_System_OIS_state` | 36 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `IsInfoMenu`, `ui_osd_ois_indicator_draw` |
| `807610ac` | `OSD_Get_Data_AFState` | 28 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_osd_onetouch_shooting_af`, `OsdSwSystemStateDraw` |
| `807610c8` | `OSD_Get_Data_AFPosition` | 132 | Dati: `gOTS_Touch_Info` | `UI_Get_System_Info` | `OsdSwSystemStateDraw` |
| `8076114c` | `OSD_Get_Data_FRPersonNum` | 8 | Breve; unica chiamata a `For_UI_FD_FRGetPersonNum` | `For_UI_FD_FRGetPersonNum` | `OsdSwSystemStateDraw` |
| `80761154` | `OSD_Get_Data_LT_Aperture` | 28 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_make_menu_data_level3`, `ui_osd_longtime_draw_preset`, `ui_osd_longtime_draw` |
| `80761170` | `OSD_Get_Data_LT_Shutter` | 28 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_osd_slidebar_value`, `ui_osd_longtime_draw` |
| `8076118c` | `OSD_Get_Data_Flash` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_make_menu_data_level1`, `ui_make_menu_data_level2` |
| `807611bc` | `OSD_Get_Data_FocusMode` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `IsInfoMenu`, `ui_make_menu_data_level1`, `ui_make_menu_data_level2` |
| `807611ec` | `OSD_Get_Data_Selftimer` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `IsInfoMenu`, `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `ui_osd_ois_indicator_draw` |
| `8076121c` | `OSD_Get_Data_DisplaySet` | 28 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_make_menu_data_level2`, `ui_make_menu_data_level3`, `IsOsdHidable`, `ui_osd_refresh_condition_for_tv`, `ui_osd_draw_grid` +1 |
| `80761238` | `OSD_Get_Data_Display_Front_LCD` | 28 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_make_menu_data_level2`, `ui_make_menu_data_level3` |
| `80761254` | `OSD_Get_Data_Front_LCD_Live_View_Status` | 8 | Breve; unica chiamata a `Front_LCD_Get_Live_View_Display_Status` | `Front_LCD_Get_Live_View_Display_Status` | `OSD_Get_Data_Touchlock_State`, `ui_osd_refresh_condition_for_tv`, `ui_osd_draw_grid`, `ui_osd_focus_window_draw_sw`, `ui_osd_voicememo_indicator_draw` +2 |
| `8076125c` | `OSD_Get_Data_Face_Mode` | 232 | Dati: `gModeStatus`, `gFrontLcdFlag` | — | `IsInfoMenu`, `ui_osd_fd_indicator_draw`, `OsdSwSystemStateDraw`, `UI_Check_Drive` |
| `80761344` | `OSD_Get_Data_FaceTone` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `ui_make_menu_data_setup1` |
| `80761374` | `OSD_Get_Data_FaceRetouch` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `ui_make_menu_data_setup1` |
| `807613a4` | `OSD_Get_Data_EVC` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_osd_slidebar_value`, `OsdSwSystemStateDraw` |
| `807613d4` | `OSD_Get_Data_WB` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `ui_make_menu_data_setup1`, `OsdSwSystemStateDraw` |
| `80761404` | `OSD_Get_Data_ISO` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `ui_make_menu_data_setup1`, `OsdSwSystemStateDraw` |
| `80761434` | `OSD_Get_Data_FocusArea` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `IsInfoMenu`, `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `ui_make_menu_data_setup1`, `ui_osd_refresh_condition_for_tv` +1 |
| `80761464` | `OSD_Get_Data_FDType` | 172 | Dati: `gModeStatus` | `UI_Get_System_Info` | `IsInfoMenu`, `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `ui_make_menu_data_setup1`, `OsdSwSystemStateDraw` +1 |
| `80761510` | `OSD_Get_Data_Facenum` | 8 | Breve; unica chiamata a `For_UI_Get_FaceNum_WithoutEngine` | `For_UI_Get_FaceNum_WithoutEngine` | `ui_make_menu_data_level2` |
| `80761518` | `OSD_Get_Data_SizeStill` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `ui_make_menu_data_setup1`, `ui_osd_multi_focus_type`, `OsdSwSystemStateDraw` +1 |
| `80761548` | `OSD_Get_Data_Quality` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `ui_make_menu_data_setup1` |
| `80761578` | `OSD_Get_Data_ACB` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `IsInfoMenu`, `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `ui_make_menu_data_setup1` |
| `807615a8` | `OSD_Get_Data_Metering` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `ui_make_menu_data_setup1`, `OsdSwSystemStateDraw` |
| `807615d8` | `OSD_Get_Data_Drive` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `IsInfoMenu`, `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `ui_make_menu_data_setup1`, `ui_osd_gps_city_draw` +2 |
| `80761608` | `OSD_Get_Data_ColorStyle` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `IsInfoMenu`, `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `ui_make_menu_data_setup1`, `OsdSwSystemStateDraw` |
| `80761638` | `OSD_Get_Data_Sharpness` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_osd_slidebar_value`, `OsdSwSystemStateDraw` |
| `80761668` | `OSD_Get_Data_Contrast` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_make_menu_data_level2`, `ui_osd_slidebar_value`, `OsdSwSystemStateDraw` |
| `80761698` | `OSD_Get_Data_Saturation` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `IsInfoMenu`, `ui_make_menu_data_level2`, `ui_osd_slidebar_value`, `OsdSwSystemStateDraw` |
| `807616c8` | `OSD_Get_Data_SizeMovie` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `IsInfoMenu`, `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `ui_make_menu_data_setup1`, `OsdSwSystemStateDraw` |
| `807616f8` | `OSD_Get_Data_FrameRate` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `ui_make_menu_data_setup1`, `OsdSwSystemStateDraw` |
| `80761728` | `OSD_Get_Data_Stabilizer` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_make_menu_data_level2` |
| `80761758` | `OSD_Get_Data_MovieVoice` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `ui_make_menu_data_setup1` |
| `80761788` | `OSD_Get_Data_OIS` | 48 | Breve; unica chiamata a `UI_Get_System_Info` | `UI_Get_System_Info` | `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `ui_make_menu_data_setup1`, `OsdSwSystemStateDraw` |
| `807617b8` | `OSD_Get_Data_CustomColor_R` | 128 | Dati: `gModeStatus` | `Get_CustomColor_R`, `UI_Get_System_Info` | `ui_osd_slidebar_value` |
| `80761838` | `OSD_Get_Data_CustomColor_G` | 128 | Dati: `gModeStatus` | `Get_CustomColor_G`, `UI_Get_System_Info` | `ui_osd_slidebar_value` |
| `807618b8` | `OSD_Get_Data_CustomColor_B` | 128 | Dati: `gModeStatus` | `Get_CustomColor_B`, `UI_Get_System_Info` | `ui_osd_slidebar_value` |
| `80761938` | `OSD_Get_Data_FileType_PB` | 8 | Breve; unica chiamata a `Get_ImageType` | `Get_ImageType` | `IsInfoMenu`, `ui_make_menu_data_level1`, `ui_osd_text_hide`, `ui_osd_text_show`, `ui_osd_show_hide_animation_hide_widget` +1 |
| `80761940` | `OSD_Get_Data_DirNumber` | 8 | Breve; unica chiamata a `Get_ImageDirectoryNum` | `Get_ImageDirectoryNum` | `OsdSwSystemStateDraw` |
| `80761948` | `OSD_Get_Data_FileNumber` | 8 | Breve; unica chiamata a `Get_ImageFileNum` | `Get_ImageFileNum` | `OsdSwSystemStateDraw` |
| `80761950` | `OSD_Get_Data_SizeX_PB` | 8 | Breve; unica chiamata a `Get_ImageWidth` | `Get_ImageWidth` | `ui_osd_resizable_get`, `ui_make_menu_data_level2`, `OsdSwSystemStateDraw` |
| `80761958` | `OSD_Get_Data_SizeY_PB` | 8 | Breve; unica chiamata a `Get_ImageHeight` | `Get_ImageHeight` | `ui_osd_resizable_get`, `ui_make_menu_data_level2`, `OsdSwSystemStateDraw` |
| `80761960` | `OSD_Get_Data_ISO_PB` | 8 | Breve; unica chiamata a `Get_ImageISO` | `Get_ImageISO` | `OsdSwSystemStateDraw` |
| `80761968` | `OSD_Get_Data_Flash_PB` | 8 | Breve; unica chiamata a `Get_ImageFlash` | `Get_ImageFlash` | `OsdSwSystemStateDraw` |
| `80761970` | `OSD_Get_Data_FNumber_PB` | 8 | Breve; unica chiamata a `Get_ImageAV` | `Get_ImageAV` | `OsdSwSystemStateDraw` |
| `80761978` | `OSD_Get_Data_ShtterSpeed_PB` | 8 | Breve; unica chiamata a `Get_ImageTV` | `Get_ImageTV` | `OsdSwSystemStateDraw` |
| `80761980` | `OSD_Get_Data_DateTime_PB` | 8 | Breve; unica chiamata a `Get_ImageDateTime` | `Get_ImageDateTime` | `OsdSwSystemStateDraw` |
| `80761988` | `OSD_Get_Data_DPOF_PB` | 8 | Breve; unica chiamata a `Get_ImageDPOF` | `Get_ImageDPOF` | `OsdSwSystemStateDraw` |
| `80761990` | `OSD_Get_Data_Protect_PB` | 8 | Breve; unica chiamata a `Get_ImageProtect` | `Get_ImageProtect` | `OsdSwSystemStateDraw` |
| `80761998` | `OSD_Get_Data_VoiceMemo_PB` | 8 | Breve; unica chiamata a `Get_VoiceMemoType` | `Get_VoiceMemoType` | `ui_osd_text_hide`, `ui_osd_text_show`, `ui_osd_show_hide_animation_hide_widget`, `OsdSwSystemStateDraw` |
| `807619a0` | `OSD_Get_Data_FaceRecognition_PB` | 8 | Breve; unica chiamata a `Get_ImageFaceRecognation` | `Get_ImageFaceRecognation` | `OsdSwSystemStateDraw` |
| `807619a8` | `OSD_Get_Data_Favorite_PB` | 8 | Breve; unica chiamata a `Get_Favorite_Setting_Info` | `Get_Favorite_Setting_Info` | `OsdSwSystemStateDraw` |
| `807619b0` | `OSD_Get_Data_GPS_PB` | 8 | Breve; unica chiamata a `Get_Location_Setting_Info` | `Get_Location_Setting_Info` | `OsdSwSystemStateDraw` |
| `807619b8` | `OSD_Get_Data_CurrentFileIndex` | 8 | Restituisce sempre 1 | — | — |
| `807619c0` | `OSD_Get_Data_TotalFileCount` | 8 | Breve; unica chiamata a `GetTotalPicNum` | `GetTotalPicNum` | `IsInfoMenu`, `ui_make_menu_data_level1` |
| `807619c8` | `OSD_Get_Data_Media_CurrentTime` | 92 | Dati: `gModeStatus` | `UI_Get_System_Info_TIME`, `GetSysVoiceMemo`, `Get_PBVoiceMemo`, `Get_Media_NowTime` | `ui_osd_level1_push_left`, `ui_osd_media_progressbar_draw` |
| `80761a24` | `OSD_Get_Data_Media_TotalTime` | 124 | Dati: `gModeStatus` | `Get_PBVoiceMemo`, `Get_Media_TotalTime`, `GetSysVoiceMemo`, `GetSysRecAvailableTime` | `ui_make_menu_data_level1`, `ui_osd_media_progressbar_draw`, `OsdSwSystemStateDraw` |
| `80761aa0` | `OSD_Get_Data_MediaState` | 64 | Dati: `gModeStatus` | `Get_Media_Status`, `GetCaptureMediaState` | `ui_make_menu_data_level1`, `ui_osd_draw_playback`, `ui_osd_media_progressbar_draw_changed`, `ui_osd_media_progressbar_draw`, `OsdSwSystemStateDraw` |
| `80761ae0` | `OSD_Get_Data_TrimmingState` | 8 | Breve; unica chiamata a `Get_Avi_Trim_Status` | `Get_Avi_Trim_Status` | `ui_make_menu_data_level1`, `ui_osd_media_progressbar_draw_changed` |
| `80761ae8` | `OSD_Get_Data_Thumbnail_CurPage` | 8 | Breve; unica chiamata a `Get_Thumb_CurPage` | `Get_Thumb_CurPage` | `OsdSwSystemStateDraw` |
| `80761af0` | `OSD_Get_Data_Thumbnail_TotalPage` | 8 | Breve; unica chiamata a `Get_Thumb_TotalPage` | `Get_Thumb_TotalPage` | `OsdSwSystemStateDraw` |
| `80761af8` | `OSD_Get_Data_Thumbnail_PageFileCount` | 8 | Breve; unica chiamata a `Get_Thumb_PageFileCount` | `Get_Thumb_PageFileCount` | `ui_osd_thumbnail_mark_draw_state`, `ui_osd_thumbnail_indicator_draw_state`, `OsdSwSystemStateDraw` |
| `80761b00` | `OSD_Get_Data_Thumbnail_Type` | 48 |  | `Get_Thumb_Num` | `ui_osd_thumbnail_type_enum`, `ui_osd_thumbnail_indicator_draw_bg` |
| `80761b30` | `OSD_Get_Data_Thumbnail_State` | 8 | Breve; unica chiamata a `Get_Thumb_State` | `Get_Thumb_State` | `ui_osd_thumbnail_mark_draw_bg`, `OsdSwSystemStateDraw` |
| `80761b38` | `OSD_Get_Data_Zoom_PosX` | 8 | Breve; unica chiamata a `Get_ZoomOutRect_StartX` | `Get_ZoomOutRect_StartX` | `OsdSwSystemStateDraw` |
| `80761b40` | `OSD_Get_Data_Zoom_PosY` | 8 | Breve; unica chiamata a `Get_ZoomOutRect_StartY` | `Get_ZoomOutRect_StartY` | `OsdSwSystemStateDraw` |
| `80761b48` | `OSD_Get_Data_Zoom_Width` | 8 | Breve; unica chiamata a `Get_ZoomOutRect_Width` | `Get_ZoomOutRect_Width` | `OsdSwSystemStateDraw` |
| `80761b50` | `OSD_Get_Data_Zoom_Height` | 8 | Breve; unica chiamata a `Get_ZoomOutRect_Height` | `Get_ZoomOutRect_Height` | `OsdSwSystemStateDraw` |
| `80761b58` | `OSD_Get_Data_ZoomIndicator_PosX` | 8 | Breve; unica chiamata a `Get_ZoomInRect_StartX` | `Get_ZoomInRect_StartX` | `OsdSwSystemStateDraw` |
| `80761b60` | `OSD_Get_Data_ZoomIndicator_PosY` | 8 | Breve; unica chiamata a `Get_ZoomInRect_StartY` | `Get_ZoomInRect_StartY` | `OsdSwSystemStateDraw` |
| `80761b68` | `OSD_Get_Data_ZoomIndicator_Width` | 8 | Breve; unica chiamata a `Get_ZoomInRect_Width` | `Get_ZoomInRect_Width` | `OsdSwSystemStateDraw` |
| `80761b70` | `OSD_Get_Data_ZoomIndicator_Height` | 8 | Breve; unica chiamata a `Get_ZoomInRect_Height` | `Get_ZoomInRect_Height` | `OsdSwSystemStateDraw` |
| `80761b78` | `OSD_Get_Data_Zoom_Magnify` | 8 | Breve; unica chiamata a `Get_Zoom_Ratio` | `Get_Zoom_Ratio` | `OsdSwSystemStateDraw` |
| `80761b80` | `OSD_Get_Data_DisplaySet_PB` | 8 | Breve; unica chiamata a `Get_DisplaySet` | `Get_DisplaySet` | `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `IsOsdMenuTextDraw`, `IsOsdHidable`, `ui_osd_draw_playback` |
| `80761b88` | `OSD_Get_Data_SlidePlayMode` | 8 | Breve; unica chiamata a `Get_Slideshow_PlayMode` | `Get_Slideshow_PlayMode` | `ui_make_menu_data_level1`, `ui_make_menu_data_level2` |
| `80761b90` | `OSD_Get_Data_SlideInterval` | 48 |  | `Get_Slideshow_Effect`, `Get_Slideshow_Interval` | `ui_make_menu_data_level1`, `ui_make_menu_data_level2` |
| `80761bc0` | `OSD_Get_Data_SlideMusic` | 8 | Breve; unica chiamata a `Get_Slideshow_Music` | `Get_Slideshow_Music` | `ui_make_menu_data_level1`, `ui_make_menu_data_level2` |
| `80761bc8` | `OSD_Get_Data_SlideEffect` | 8 | Breve; unica chiamata a `Get_Slideshow_Effect` | `Get_Slideshow_Effect` | `IsInfoMenu`, `ui_make_menu_data_level1`, `ui_make_menu_data_level2` |
| `80761bd0` | `OSD_Get_Data_DCMType` | 8 | Breve; unica chiamata a `Get_CatetoryType` | `Get_CatetoryType` | `ui_make_menu_data_level1`, `ui_make_menu_data_level2`, `ui_osd_dcm_indicator_draw` |
| `80761bd8` | `OSD_Get_Data_DPOF_ImgCount` | 8 | Breve; unica chiamata a `Get_DPOF_PrintNum` | `Get_DPOF_PrintNum` | `OsdSwSystemStateDraw` |
| `80761be0` | `OSD_Get_Data_DPOF_Index` | 32 | Breve; unica chiamata a `Get_DPOF_Index` | `Get_DPOF_Index` | `ui_make_menu_data_level1` |
| `80761c00` | `OSD_Get_Data_DPOF_Size` | 8 | Breve; unica chiamata a `Get_DPOF_Size` | `Get_DPOF_Size` | `ui_make_menu_data_level1` |
| `80761c08` | `OSD_Get_Data_MediaVolume` | 8 | Breve; unica chiamata a `Get_PB_Volume` | `Get_PB_Volume` | `ui_osd_level2_slide_push`, `ui_osd_level2_menu_long_slide`, `ui_osd_level1_menu_push_slide` |
| `80761c10` | `OSD_Get_Data_MediaVolume_Mute` | 8 | Breve; unica chiamata a `Get_PB_Mute_State` | `Get_PB_Mute_State` | `ui_make_menu_data_level1`, `ui_osd_level2_slide_push`, `ui_osd_level2_menu_hover_volume`, `ui_osd_level2_menu_long_slide`, `ui_osd_level1_menu_push_slide` |
| `80761c18` | `OSD_Get_Data_FR_Enable` | 28 | Breve; unica chiamata a `FR_IsRegisterButtonEnable` | `FR_IsRegisterButtonEnable` | — |
| `80761c34` | `OSD_Get_Data_FR_State` | 8 | Breve; unica chiamata a `FR_DCM_GetFRImageExistence` | `FR_DCM_GetFRImageExistence` | `ui_make_menu_data_level2` |
| `80761c3c` | `OSD_Get_Data_FR_List_Enable` | 8 | Breve; unica chiamata a `frList_GetListExistence` | `frList_GetListExistence` | `IsInfoMenu` |
| `80761c44` | `OSD_Get_Data_FR_List_State` | 12 | Dati: `ListInfo2OSD` | — | `OsdSwSystemStateDraw` |
| `80761c50` | `OSD_Get_Data_FR_List_Text_Type` | 12 | Restituisce `AutoClustering` | — | `ui_osd_menu_text_data`, `ui_osd_auto_test_menu_text_data` |
| `80761c5c` | `OSD_Get_Data_FR_List_CurPage` | 8 | Breve; unica chiamata a `frList_GetCurrPage` | `frList_GetCurrPage` | `ui_osd_fr_list_indicator_draw`, `ui_osd_fr_list_bottom_draw` |
| `80761c64` | `OSD_Get_Data_FR_List_TotalPage` | 8 | Breve; unica chiamata a `frList_GetTotalPage` | `frList_GetTotalPage` | `ui_osd_fr_list_bottom_draw` |
| `80761c6c` | `OSD_Get_Data_FR_List_Autoclust` | 28 | Breve; unica chiamata a `frList_GetAutoClusteringState` | `frList_GetAutoClusteringState` | `ui_osd_menu_icon_data` |
| `80761c88` | `OSD_Get_Data_FR_List_SpecialList` | 8 | Breve; unica chiamata a `For_UI_Get_SpecialList` | `For_UI_Get_SpecialList` | `IsInfoMenu` |
| `80761c90` | `OSD_Get_Data_FR_Regist_Count` | 12 | Restituisce `Special_Register_Capture_Count` | — | `OsdSwSystemStateDraw` |
