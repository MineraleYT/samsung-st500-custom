# Menu e schermate: funzioni, parte 4 di 5

[Inizio](../README.md) · [Menu e schermate](README.md) · [precedente](funzioni-03.md) · [successiva](funzioni-05.md)

## Menu e schermate (continua)

257 funzioni, da `807ac5ac` a `807b3e04`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807ac5ac` | `UI_PB_Favorite_Setting_Handler` | 16 | Breve; unica chiamata a `UI_PB_Event_Handler` | `UI_PB_Event_Handler` | `Air_UI_Up_Button_Event` |
| `807ac5bc` | `UI_PB_Get_Favorite_Exif_Handler` | 16 | Breve; unica chiamata a `UI_PB_Event_Handler` | `UI_PB_Event_Handler` | `Air_UI_Up_Button_Event` |
| `807ac5cc` | `ui_pb_draft_delete` | 80 |  | `Get_ImageProtect`, `UI_PB_Msg_Handler`, `GetSDLock`, `UI_PB_Confirm_Handler` | `UI_PB_Draft_Gesture`, `UI_PB_Draft_Select` |
| `807ac61c` | `UI_PB_Draft_Gesture` | 276 | Chiama tramite puntatore | `GetTotalPicNum`, `UI_Set_Gesture_State`, `ui_osd_gesture_push`, `UI_PB_Event_Handler`, `HapticSound_Play` +1 | `UI_PB_Draft` |
| `807ac730` | `UI_PB_Draft_Select` | 740 | Dati: `gModeChange_Menu`, `gFileDef` | `UI_Get_Gesture_State`, `UI_Get_Long_State`, `UI_Get_Incline_State`, `UI_Set_PB_State`, `UI_Set_Long_State` +19 | `Air_UI_Input_Event`, `UI_PB_Draft` |
| `807aca14` | `Exception_PB_Sound` | 248 | Dati: `sTouch_Info` | `UI_Get_PB_State`, `Category_GetStatus`, `dcm_cluster_count`, `GetTotalPicNum`, `FR_DCM_GetTotolFRRecordNum` | `ViewImage_ShiftPrev`, `ViewImage_ShiftNext`, `Animation_Ready`, `Check_Id_In` |
| `807acb0c` | `Check_PB_OneImage` | 128 |  | `UI_Get_PB_State`, `Category_GetStatus`, `GetTotalPicNum`, `FR_DCM_GetTotolFRImageNum` | `ViewImage_ShiftPrev`, `ViewImage_ShiftNext` |
| `807acb8c` | `UI_PB_PopUp_Select` | 96 | Dati: `PBPopupSelectFunction` | `UI_Get_Gesture_State`, `UI_Get_PopUp_State`, `UI_Set_Gesture_State` | `UI_PB_Popup` |
| `807acbec` | `ui_pb_popup_delete` | 296 | Dati: `gRecycle_Confirm_On` | `OSDClearConfirmBox`, `UI_PB_Event_Handler`, `ViewImage_SetDCMTimer`, `HCE_SetDisplayMode`, `OsThreadSleepMS` +3 | in tabella: `PBPopupSelectFunction` |
| `807acd14` | `ui_pb_popup_delete_select` | 92 | Dati: `gRecycle_Confirm_On` | `OSDClearConfirmBox`, `UI_PB_Event_Handler`, `UI_Set_PB_State` | in tabella: `PBPopupSelectFunction` |
| `807acd70` | `ui_pb_popup_delete_all` | 60 |  | `PB_SetDisplayMode`, `OSDClearConfirmBox`, `UI_PB_Event_Handler` | in tabella: `PBPopupSelectFunction` |
| `807acdac` | `ui_pb_popup_delete_file` | 56 |  | `OSDClearConfirmBox`, `UI_Set_PB_State`, `UI_PB_Event_Handler` | in tabella: `PBPopupSelectFunction` |
| `807acde4` | `ui_pb_popup_protect_select` | 16 | Breve; unica chiamata a `UI_PB_Event_Handler` | `UI_PB_Event_Handler` | in tabella: `PBPopupSelectFunction` |
| `807acdf4` | `ui_pb_popup_protect_all` | 88 |  | `OSDClearConfirmBox`, `UI_Set_PB_State`, `UI_PB_Event_Handler` | in tabella: `PBPopupSelectFunction` |
| `807ace4c` | `ui_pb_popup_recycle` | 16 | Breve; unica chiamata a `UI_PB_Event_Handler` | `UI_PB_Event_Handler` | in tabella: `PBPopupSelectFunction` |
| `807ace5c` | `ui_pb_popup_trimming` | 112 |  | `OSDClearConfirmBox`, `UI_PB_Event_Handler`, `UI_Set_PB_State` | in tabella: `PBPopupSelectFunction` |
| `807acecc` | `ui_pb_popup_frame_capture` | 112 |  | `OSDClearConfirmBox`, `UI_PB_Event_Handler`, `UI_Set_PB_State` | in tabella: `PBPopupSelectFunction` |
| `807acf3c` | `ui_pb_popup_category` | 152 |  | `ViewImage_SetDCMTimer`, `UI_PB_Event_Handler`, `ViewImage_GetStatus`, `UI_Set_PB_State`, `UI_Draw_Playback_Changed_Menu` +2 | in tabella: `PBPopupSelectFunction` |
| `807acfd4` | `ui_pb_popup_FR_registration` | 48 |  | `OSDClearConfirmBox`, `UI_PB_Event_Handler` | in tabella: `PBPopupSelectFunction` |
| `807ad004` | `ui_pb_popup_delete_selected_face` | 100 |  | `OSDClearConfirmBox`, `UI_Set_PB_State`, `FRLIST_PB_event_handler`, `clear_ListCHECKInfo`, `rearrange_ListInfo2OSD` +1 | in tabella: `PBPopupSelectFunction` |
| `807ad068` | `ui_pb_popup_invalid` | 8 | Vuota: non fa nulla | — | in tabella: `PBPopupSelectFunction` |
| `807ad070` | `ui_pb_slideshow_volume_button` | 16 | Breve; unica chiamata a `UI_PB_Event_Handler` | `UI_PB_Event_Handler` | `UI_PB_Slideshow_Play`, `UI_PB_Slideshow_Select_Long` |
| `807ad080` | `UI_PB_Slideshow_Play` | 348 |  | `ui_pb_slideshow_volume_button`, `UI_PB_Event_Handler`, `UI_Set_PB_State`, `UI_Get_PB_State`, `UI_Draw_Playback` +5 | `UI_PB_Slideshowing` |
| `807ad1dc` | `UI_PB_Slideshow_Thumbnail` | 8 | Vuota: non fa nulla | — | — |
| `807ad1e4` | `UI_PB_Slideshow_Volume` | 80 |  | `UI_Get_Volume_State`, `UI_PB_Event_Handler` | `UI_PB_Slideshow_Pause` |
| `807ad234` | `UI_PB_Slideshow_Pause` | 104 |  | `Get_Slideshow_State`, `UI_PB_Event_Handler`, `UI_PB_Slideshow_Volume` | `UI_PB_Slideshowing` |
| `807ad29c` | `UI_PB_Slideshow_Select_Long` | 36 |  | `ui_pb_slideshow_volume_button` | — |
| `807ad2c0` | `ui_get_slideshow_item` | 12 | Restituisce `slideshow_item` | — | `UI_PB_SlideShow_Main_Handler` |
| `807ad2cc` | `ui_pb_slideshow_image` | 16 | Breve; unica chiamata a `UI_PB_Event_Handler` | `UI_PB_Event_Handler` | `UI_PB_SlideShow_Main_Handler` |
| `807ad2dc` | `UI_PB_SlideShow_Main_Handler` | 364 | Dati: `slideshow_item`, `PBSlideShowSelectFunction` | `UI_Get_SlideShow_State`, `ui_get_slideshow_item`, `UI_Set_SlideShow_State`, `UI_Set_SlideShow_Caller_State`, `UI_Set_PB_State` +6 | `Air_UI_Left_Button_Event`, `UI_PB_Slideshow` |
| `807ad448` | `ui_pb_slideshow_playmode` | 16 | Breve; unica chiamata a `UI_PB_Event_Handler` | `UI_PB_Event_Handler` | in tabella: `PBSlideShowSelectFunction` |
| `807ad458` | `ui_pb_slideshow_interval` | 16 | Breve; unica chiamata a `UI_PB_Event_Handler` | `UI_PB_Event_Handler` | in tabella: `PBSlideShowSelectFunction` |
| `807ad468` | `ui_pb_slideshow_music` | 16 | Breve; unica chiamata a `UI_PB_Event_Handler` | `UI_PB_Event_Handler` | in tabella: `PBSlideShowSelectFunction` |
| `807ad478` | `ui_pb_slideshow_effect` | 16 | Breve; unica chiamata a `UI_PB_Event_Handler` | `UI_PB_Event_Handler` | in tabella: `PBSlideShowSelectFunction` |
| `807ad488` | `UI_PB_Invalid` | 20 |  | — | in tabella: `UI_PB_Substate_Screen` |
| `807ad49c` | `valid_touch` | 100 |  | `UI_Check_TV`, `UI_Set_Gesture_State`, `UI_Set_Long_State` | `UI_PB_Funny_Face_Snow`, `UI_PB_Funny_Face_Select_Face`, `UI_PB_FR_LIST_EDIT_DELETE`, `UI_PB_FR_LIST_EDIT_RANK`, `UI_PB_FR_LIST_EDIT` +29 |
| `807ad500` | `UI_PB_Funny_Face_Snow` | 192 | Dati: `FR_X`, `FR_Y` | `ui_osd_touch_release`, `valid_touch`, `UI_PB_Funny_Face_Snow_Handler`, `ui_osd_touch_push` | in tabella: `UI_PB_Substate_Screen` |
| `807ad5c0` | `UI_PB_Funny_Face_Select_Face` | 192 | Dati: `FR_X`, `FR_Y` | `ui_osd_touch_release`, `valid_touch`, `UI_PB_Funny_Face_Select_Face_Handler`, `ui_osd_touch_push` | in tabella: `UI_PB_Substate_Screen` |
| `807ad680` | `UI_PB_FR_LIST_EDIT_DELETE` | 192 | Dati: `FR_X`, `FR_Y` | `ui_osd_touch_release`, `valid_touch`, `UI_PB_FR_LIST_EDIT_DELETE_Handler`, `ui_osd_touch_push` | in tabella: `UI_PB_Substate_Screen` |
| `807ad740` | `UI_PB_FR_LIST_EDIT_RANK` | 192 | Dati: `FR_X`, `FR_Y` | `ui_osd_touch_release`, `valid_touch`, `UI_PB_FR_LIST_EDIT_RANK_Handler`, `ui_osd_touch_push` | in tabella: `UI_PB_Substate_Screen` |
| `807ad800` | `UI_PB_FR_LIST_EDIT` | 192 | Dati: `FR_X`, `FR_Y` | `ui_osd_touch_release`, `valid_touch`, `UI_PB_FR_LIST_EDIT_Handler`, `ui_osd_touch_push` | in tabella: `UI_PB_Substate_Screen` |
| `807ad8c0` | `UI_PB_FR` | 192 | Dati: `FR_X`, `FR_Y` | `ui_osd_touch_release`, `valid_touch`, `UI_PB_FR_Handler`, `ui_osd_touch_push` | in tabella: `UI_PB_Substate_Screen` |
| `807ad980` | `UI_PB_Display_Set` | 136 |  | `ui_osd_touch_release`, `valid_touch`, `UI_PB_DisplaySet_Setting`, `ui_osd_touch_push` | in tabella: `UI_PB_Substate_Screen` |
| `807ada08` | `UI_PB_Setup` | 104 |  | `ui_osd_touch_release`, `valid_touch`, `ui_osd_touch_push` | in tabella: `UI_PB_Substate_Screen` |
| `807ada70` | `UI_PB_Popup` | 164 |  | `UI_Get_Gesture_State`, `UI_Set_Gesture_State`, `ui_osd_touch_release`, `valid_touch`, `UI_PB_PopUp_Select` +1 | in tabella: `UI_PB_Substate_Screen` |
| `807adb14` | `UI_PB_Mediaplay` | 208 |  | `ui_osd_touch_push`, `UI_PB_MediaPlay_Volume`, `ui_osd_touch_long`, `valid_touch`, `UI_PB_MediaPlay_Select_Long` +2 | in tabella: `UI_PB_Substate_Screen` |
| `807adbe4` | `UI_PB_Thumbnail_Dpof` | 212 |  | `UI_PB_Thumbnail_Gesture`, `ui_osd_touch_release`, `valid_touch`, `UI_PB_Thumbnail_Main_Handler`, `ui_osd_touch_long` +2 | in tabella: `UI_PB_Substate_Screen` |
| `807adcb8` | `UI_PB_Dpof` | 104 |  | `ui_osd_touch_release`, `valid_touch`, `ui_osd_touch_push` | in tabella: `UI_PB_Substate_Screen` |
| `807add20` | `UI_PB_Delete` | 104 |  | `ui_osd_touch_release`, `valid_touch`, `ui_osd_touch_push` | in tabella: `UI_PB_Substate_Screen` |
| `807add88` | `UI_PB_Image_Edit` | 104 |  | `ui_osd_touch_release`, `valid_touch`, `ui_osd_touch_push` | in tabella: `UI_PB_Substate_Screen` |
| `807addf0` | `UI_PB_File_Error` | 104 |  | `ui_osd_touch_release`, `valid_touch`, `ui_osd_touch_push` | in tabella: `UI_PB_Substate_Screen` |
| `807ade58` | `UI_PB_Dpof_Size_All` | 104 |  | `ui_osd_touch_release`, `valid_touch`, `ui_osd_touch_push` | in tabella: `UI_PB_Substate_Screen` |
| `807adec0` | `UI_PB_Dpof_Size_One` | 104 |  | `ui_osd_touch_release`, `valid_touch`, `ui_osd_touch_push` | in tabella: `UI_PB_Substate_Screen` |
| `807adf28` | `UI_PB_Dpof_Images_All` | 136 |  | `ui_osd_touch_release`, `valid_touch`, `UI_PB_DPOF_All_Main_Handler`, `ui_osd_touch_push` | in tabella: `UI_PB_Substate_Screen` |
| `807adfb0` | `UI_PB_Dpof_Images_One` | 136 |  | `ui_osd_touch_release`, `valid_touch`, `UI_PB_DPOF_Select_Main_Handler`, `ui_osd_touch_push` | in tabella: `UI_PB_Substate_Screen` |
| `807ae038` | `UI_PB_DCM_Tab` | 248 |  | `UI_PB_DCM_Gesture`, `UI_Get_Gesture_State`, `ui_osd_touch_release`, `valid_touch`, `UI_PB_DCM_Main_Handler` +5 | in tabella: `UI_PB_Substate_Screen` |
| `807ae130` | `UI_PB_Thumbnail_Slide` | 212 |  | `UI_PB_Thumbnail_Gesture`, `ui_osd_touch_release`, `valid_touch`, `UI_PB_Thumbnail_Main_Handler`, `ui_osd_touch_long` +2 | in tabella: `UI_PB_Substate_Screen` |
| `807ae204` | `UI_PB_Thumbnail_Protect` | 212 |  | `UI_PB_Thumbnail_Gesture`, `ui_osd_touch_release`, `valid_touch`, `UI_PB_Thumbnail_Main_Handler`, `ui_osd_touch_long` +2 | in tabella: `UI_PB_Substate_Screen` |
| `807ae2d8` | `UI_PB_Protect` | 104 |  | `ui_osd_touch_release`, `valid_touch`, `ui_osd_touch_push` | in tabella: `UI_PB_Substate_Screen` |
| `807ae340` | `UI_PB_Thumbnail_Delete` | 212 |  | `UI_PB_Thumbnail_Gesture`, `ui_osd_touch_release`, `valid_touch`, `UI_PB_Thumbnail_Main_Handler`, `ui_osd_touch_long` +2 | in tabella: `UI_PB_Substate_Screen` |
| `807ae414` | `UI_PB_Thumbnail` | 204 |  | `ui_osd_touch_long`, `valid_touch`, `UI_PB_Thumbnail_Long`, `ui_osd_touch_release`, `UI_PB_Thumbnail_Main_Handler` +1 | in tabella: `UI_PB_Substate_Screen` |
| `807ae4e0` | `UI_PB_Zoom_Trim` | 240 |  | `UI_PB_Zoom_Gesture`, `ui_osd_touch_release`, `valid_touch`, `UI_PB_Zoom_Main_Handler`, `ui_osd_touch_long` +3 | in tabella: `UI_PB_Substate_Screen` |
| `807ae5d0` | `UI_PB_Slideshowing` | 184 |  | `ui_osd_touch_release`, `valid_touch`, `UI_PB_Slideshow_Play`, `ui_osd_touch_push`, `UI_PB_Slideshow_Pause` +1 | in tabella: `UI_PB_Substate_Screen` |
| `807ae688` | `UI_PB_Slideshow` | 136 |  | `ui_osd_touch_release`, `valid_touch`, `UI_PB_SlideShow_Main_Handler`, `ui_osd_touch_push` | in tabella: `UI_PB_Substate_Screen` |
| `807ae710` | `UI_PB_Movie` | 264 |  | `UI_PB_MediaPlay_Gesture`, `ui_osd_touch_release`, `Movie_OSD_GetState`, `UI_Movie_Osd_Control`, `ui_osd_touch_long` +6 | in tabella: `UI_PB_Substate_Screen` |
| `807ae818` | `UI_PB_Voice_Rec` | 216 |  | `UI_PB_MediaPlay_Gesture`, `ui_osd_touch_release`, `valid_touch`, `UI_PB_MediaPlay_Select`, `ui_osd_touch_long` +3 | in tabella: `UI_PB_Substate_Screen` |
| `807ae8f0` | `UI_PB_Voice_Memo` | 216 |  | `UI_PB_MediaPlay_Gesture`, `ui_osd_touch_release`, `valid_touch`, `UI_PB_MediaPlay_Select`, `ui_osd_touch_long` +3 | in tabella: `UI_PB_Substate_Screen` |
| `807ae9c8` | `UI_PB_Edit` | 268 | Dati: `backup.1`, `backup_slide_last_pressed_value.0` | `ui_osd_touch_release`, `valid_touch`, `UI_PB_Edit_Main_Handler`, `ui_osd_touch_push`, `UI_Get_Edit_State` | in tabella: `UI_PB_Substate_Screen` |
| `807aead4` | `UI_PB_Draft` | 384 |  | `UI_PB_Draft_Gesture`, `Air_UI_Set_Gesture_Operation`, `UI_Get_Gesture_State`, `ui_osd_touch_release`, `OSDInfo_GetState` +13 | in tabella: `UI_PB_Substate_Screen` |
| `807aec54` | `UI_PB_Voice_Memo_Rec` | 164 |  | `ui_osd_touch_release`, `valid_touch`, `UI_PB_Event_Handler`, `UI_Set_PB_State`, `ui_osd_touch_push` | in tabella: `UI_PB_Substate_Screen` |
| `807aecf8` | `UI_Set_PB_State` | 16 | Dati: `UIPBState` | — | `ImageDelete_No`, `capture_frame`, `AVI_Trimming`, `HCE_OnPlaybackProcessKeys`, `Animation_NextShift` +44 |
| `807aed08` | `UI_Set_SlideShow_State` | 16 | Dati: `UIPBState` | — | `Load_PB_State`, `Air_UI_Left_Button_Event`, `UI_PB_Draft_Select`, `UI_PB_Slideshow_Play`, `UI_PB_SlideShow_Main_Handler` +1 |
| `807aed18` | `UI_Set_SlideShow_Caller_State` | 16 | Dati: `UIPBState` | — | `Air_UI_Left_Button_Event`, `UI_PB_Draft_Select`, `UI_PB_Slideshow_Play`, `UI_PB_SlideShow_Main_Handler`, `UI_PB_State_Reset` |
| `807aed28` | `UI_Set_Edit_State` | 16 | Dati: `UIPBState` | — | `UI_PB_Funny_Face_Select_Face_Handler`, `UI_PB_Funny_Face_Snow_Handler`, `UI_PB_Draft_Select`, `UI_PB_State_Reset`, `ui_pb_edit_color_style` +9 |
| `807aed38` | `UI_Set_Zoom_State` | 16 | Dati: `UIPBState` | — | `Load_Zoom_State`, `UI_PB_State_Reset`, `UI_PB_Zoom_Main_Handler` |
| `807aed48` | `UI_Set_PopUp_State` | 16 | Dati: `UIPBState` | — | `OSDDrawPBConfirmBox`, `UI_PB_State_Reset`, `UI_PB_Thumbnail_Main_Handler`, `UI_PB_DCM_Main_Handler` |
| `807aed58` | `UI_Set_DPOF_Select_State` | 16 | Dati: `UIPBState` | — | `UI_PB_State_Reset`, `UI_PB_Thumbnail_Main_Handler`, `UI_PB_DPOF_Select_Main_Handler`, `UI_Setup_fh_handler` |
| `807aed68` | `UI_Set_Gesture_State` | 12 | Imposta `gesture_state` | — | `UI_PB_Draft_Gesture`, `UI_PB_Draft_Select`, `UI_PB_PopUp_Select`, `valid_touch`, `UI_PB_Popup` +13 |
| `807aed74` | `UI_Set_Volume_State` | 12 | Imposta `volume_state` | — | `TimerHandler`, `UI_PB_Slideshow_Play`, `UI_PB_State_Reset`, `UI_PB_MediaPlay_Select` |
| `807aed80` | `UI_Set_FunnyFace_State` | 16 | Dati: `UIPBState` | — | `UI_PB_Funny_Face_Select_Face_Handler`, `UI_PB_Funny_Face_Snow_Handler`, `UI_PB_State_Reset`, `ui_pb_edit_state_third`, `ui_pb_edit_state_second` +1 |
| `807aed90` | `UI_Set_Snow_State` | 16 | Dati: `UIPBState` | — | `Edit_FunnyFace_Preview`, `Edit_FunnyFace_Snow_Pause`, `UI_PB_Funny_Face_Snow_Handler`, `UI_PB_State_Reset`, `ui_pb_edit_funny_face` |
| `807aeda0` | `UI_PB_State_Reset` | 112 |  | `UI_Set_PB_State`, `UI_Set_SlideShow_State`, `UI_Set_SlideShow_Caller_State`, `UI_Set_Edit_State`, `UI_Set_Zoom_State` +7 | `Prepare_Mode_Change` |
| `807aee10` | `UI_Set_PB_Info` | 28 | Dati: `PBSetHandlerFunction` | — | — |
| `807aee2c` | `UI_Get_PB_Info` | 28 | Dati: `PBGetHandlerFunction` | — | — |
| `807aee48` | `UI_Get_PB_Char_Info` | 28 | Dati: `PBGetCharHandlerFunction` | — | — |
| `807aee64` | `UI_Get_PB_State` | 12 | Restituisce `UIPBState` | — | `ViewImage_ShiftPrev`, `ViewImage_ShiftNext`, `FAVORITE_UpdateExifInfo`, `HCE_OnPlaybackProcessKeys`, `Animation_NextShift` +34 |
| `807aee70` | `UI_Get_SlideShow_State` | 12 | Restituisce `UIPBState+0x4` | — | `IsBatteryIconUpdateCondition`, `UI_PB_SlideShow_Main_Handler` |
| `807aee7c` | `UI_Get_SlideShow_Caller_State` | 12 | Restituisce `UIPBState+0x8` | — | `UI_PB_Slideshow_Play` |
| `807aee88` | `UI_Get_Edit_State` | 12 | Restituisce `UIPBState+0xc` | — | `IsBatteryIconUpdateCondition`, `UI_PB_Edit`, `UI_PB_Edit_Push_Handler`, `UI_PB_Edit_Main_Handler` |
| `807aee94` | `UI_Get_Zoom_State` | 12 | Restituisce `UIPBState+0x10` | — | `ImageDZoom__OnProcessKeys`, `UI_PB_Zoom_Push_Handler`, `UI_PB_Zoom_Long_Handler`, `UI_PB_Zoom_Gesture`, `UI_PB_Zoom_Main_Handler` |
| `807aeea0` | `UI_Get_PopUp_State` | 12 | Restituisce `UIPBState+0x14` | — | `UI_PB_PopUp_Select` |
| `807aeeac` | `UI_Get_DPOF_Select_State` | 12 | Restituisce `UIPBState+0x18` | — | `UI_PB_DPOF_Select_Main_Handler` |
| `807aeeb8` | `UI_Get_FunnyFace_State` | 12 | Restituisce `UIPBState+0x1c` | — | `OSD_Get_Data_Face_Edit_Save`, `UI_PB_Funny_Face_Select_Face_Handler` |
| `807aeec4` | `UI_Get_Snow_State` | 12 | Restituisce `UIPBState+0x20` | — | `Edit_FunnyFace_Snow_Pause`, `Get_Media_Status`, `TimerHandler`, `ui_pb_edit_funny_face` |
| `807aeed0` | `UI_Get_Gesture_State` | 12 | Restituisce `gesture_state` | — | `UI_PB_Draft_Select`, `UI_PB_PopUp_Select`, `UI_PB_Popup`, `UI_PB_DCM_Tab`, `UI_PB_Draft` +4 |
| `807aeedc` | `UI_Get_Volume_State` | 12 | Restituisce `volume_state` | — | `Check_Id_Out`, `UI_PB_Slideshow_Volume`, `UI_PB_MediaPlay_Volume` |
| `807aeee8` | `UI_Set_Long_State` | 12 | Imposta `long_state` | — | `UI_PB_Draft_Select_Long`, `UI_PB_Draft_Select`, `valid_touch`, `UI_PB_Draft` |
| `807aeef4` | `UI_Get_Long_State` | 12 | Restituisce `long_state` | — | `IsOsdLevel2Draw`, `UI_PB_Draft_Select` |
| `807aef00` | `UI_Set_Incline_State` | 12 | Imposta `incline_state` | — | `Air_UI_Input_Event`, `UI_PB_Draft_Select_Long`, `UI_PB_Draft_Select` |
| `807aef0c` | `UI_Get_Incline_State` | 12 | Restituisce `incline_state` | — | `check_accel_state`, `Animation_NextShift_Long`, `Animation_PrevShift_Long`, `UI_PB_Draft_Select` |
| `807aef18` | `ui_get_edit_item` | 12 | Restituisce `edit_item` | — | `ui_pb_edit_state_third`, `ui_pb_edit_state_second`, `UI_PB_Edit_Push_Handler`, `UI_PB_Edit_Main_Handler` |
| `807aef24` | `ui_get_edit_sub_item` | 12 | Restituisce `sub_edit_item` | — | `UI_PB_Funny_Face_Select_Face_Handler`, `UI_PB_Funny_Face_Snow_Handler`, `ui_pb_edit_color_style`, `ui_pb_edit_image_adjust`, `ui_pb_edit_state_third` +4 |
| `807aef30` | `ui_set_edit_sub_item` | 12 | Imposta `sub_edit_item` | — | `ui_pb_edit_state_third_Image_Adjust`, `ui_pb_edit_state_third`, `ui_pb_edit_state_second` |
| `807aef3c` | `ui_pb_edit_color_style` | 172 |  | `UI_PB_Event_Handler`, `IsCardCheckStatus`, `UI_Set_Edit_State`, `UI_Draw_Playback_Changed_Menu`, `ui_get_edit_sub_item` +1 | `ui_pb_edit_state_third` |
| `807aefe8` | `ui_pb_edit_image_adjust` | 144 |  | `UI_PB_Event_Handler`, `IsCardCheckStatus`, `UI_Set_Edit_State`, `UI_Draw_Playback_Changed_Menu`, `ui_get_edit_sub_item` | `ui_pb_edit_state_third_Image_Adjust` |
| `807af078` | `ui_pb_edit_state_third_Image_Adjust` | 284 |  | `ui_set_edit_sub_item`, `UI_PB_Event_Handler`, `UI_Set_Edit_State`, `UI_Draw_Playback_Changed_Menu`, `ui_pb_edit_image_adjust` | `ui_pb_edit_state_third`, `ui_pb_edit_state_second` |
| `807af194` | `ui_pb_edit_state_third` | 696 | Dati: `PBEditSelectFunction` | `ui_get_edit_item`, `ui_get_edit_sub_item`, `Set_FR_Level`, `UI_PB_Event_Handler`, `ui_pb_edit_state_third_Image_Adjust` +15 | `UI_PB_Edit_Push_Handler`, `UI_PB_Edit_Main_Handler` |
| `807af44c` | `ui_pb_edit_rotate` | 140 |  | `UI_PB_Event_Handler`, `IsCardCheckStatus`, `UI_Set_Edit_State`, `UI_Draw_Playback_Changed_Menu`, `ui_get_edit_sub_item` +1 | in tabella: `PBEditSelectFunction` |
| `807af4d8` | `ui_pb_edit_resize` | 132 |  | `IsCardCheckStatus`, `UI_Set_Edit_State`, `UI_PB_Event_Handler`, `ui_get_edit_sub_item`, `UI_Set_PB_State` | in tabella: `PBEditSelectFunction` |
| `807af55c` | `ui_pb_edit_effect` | 152 |  | `UI_PB_Event_Handler`, `IsCardCheckStatus`, `UI_Set_Edit_State`, `UI_Draw_Playback_Changed_Menu`, `ui_get_edit_sub_item` +1 | in tabella: `PBEditSelectFunction` |
| `807af5f4` | `ui_pb_edit_state_second` | 584 | Dati: `PBEditSelectFunction` | `ui_get_edit_item`, `ui_set_edit_sub_item`, `UI_Set_Edit_State`, `UI_Set_FunnyFace_State`, `UI_PB_Event_Handler` +11 | `UI_PB_Edit_Push_Handler`, `UI_PB_Edit_Main_Handler` |
| `807af83c` | `UI_PB_Edit_Push_Handler` | 128 |  | `UI_Get_Edit_State`, `ui_pb_edit_state_third`, `ui_get_edit_item`, `ui_pb_edit_state_second` | — |
| `807af8bc` | `UI_PB_Edit_Main_Handler` | 204 | Dati: `edit_item` | `UI_Get_Edit_State`, `ui_pb_edit_state_second`, `ui_get_edit_item`, `UI_Set_Edit_State`, `UI_Set_PB_State` +3 | `UI_PB_Edit` |
| `807af988` | `ui_pb_edit_funny_face` | 680 | Dati: `gCurrentImage`, `FunnyFace_SelectedNum`, `FunnyFace_SelectedArray` | `IsCardCheckStatus`, `UI_Set_Edit_State`, `UI_PB_Event_Handler`, `UI_Draw_Playback_Changed_Menu`, `UI_Set_FunnyFace_State` +12 | in tabella: `PBEditSelectFunction` |
| `807afc30` | `UI_PB_Zoom_Push_Handler` | 112 |  | `UI_Get_Zoom_State`, `ImageDzoom_CheckUI`, `DZoom_SetOSDTimer` | `UI_PB_Zoom_Trim` |
| `807afca0` | `UI_PB_Zoom_Long_Handler` | 160 |  | `UI_Get_Zoom_State`, `UI_Set_Gesture_State`, `UI_PB_Event_Handler` | `UI_PB_Zoom_Trim` |
| `807afd40` | `UI_PB_Zoom_Gesture` | 336 | Chiama tramite puntatore | `UI_Get_Zoom_State`, `UI_Set_Gesture_State`, `ui_osd_gesture_push`, `DZoom_SetOSDTimer`, `UI_PB_Event_Handler` | `UI_PB_Zoom_Trim` |
| `807afe90` | `ui_get_zoom_item` | 12 | Restituisce `zoom_item` | — | `UI_PB_Zoom_Main_Handler` |
| `807afe9c` | `UI_PB_Zoom_Main_Handler` | 548 | Dati: `zoom_item` | `UI_Get_Gesture_State`, `DZoom_SetOSDTimer`, `UI_Get_Zoom_State`, `ui_get_zoom_item`, `Get_ImageProtect` +8 | `UI_PB_Zoom_Trim` |
| `807b00c0` | `UI_PB_Thumbnail_Gesture` | 148 |  | `UI_Set_Gesture_State`, `ui_osd_gesture_push`, `UI_PB_Event_Handler` | `UI_PB_Thumbnail_Dpof`, `UI_PB_Thumbnail_Slide`, `UI_PB_Thumbnail_Protect`, `UI_PB_Thumbnail_Delete` |
| `807b0154` | `UI_PB_Thumbnail_Long` | 136 |  | `UI_Set_Gesture_State`, `UI_PB_Event_Handler` | `UI_PB_Thumbnail_Dpof`, `UI_PB_Thumbnail_Slide`, `UI_PB_Thumbnail_Protect`, `UI_PB_Thumbnail_Delete`, `UI_PB_Thumbnail` |
| `807b01dc` | `is_thumbnail_image` | 12 |  | — | `UI_PB_Thumbnail_Main_Handler` |
| `807b01e8` | `get_thumbnail_pos` | 12 |  | — | `UI_PB_Thumbnail_Main_Handler` |
| `807b01f4` | `UI_PB_Thumbnail_Main_Handler` | 1080 | Dati: `gPBMenuStatus` | `UI_Get_Gesture_State`, `UI_Get_PB_State`, `UI_Set_Gesture_State`, `ui_osd_thumb_cursor_draw`, `is_thumbnail_image` +8 | `UI_PB_Thumbnail_Dpof`, `UI_PB_Thumbnail_Slide`, `UI_PB_Thumbnail_Protect`, `UI_PB_Thumbnail_Delete`, `UI_PB_Thumbnail` |
| `807b062c` | `UI_PB_MediaPlay_Gesture` | 24 |  | — | `UI_PB_Movie`, `UI_PB_Voice_Rec`, `UI_PB_Voice_Memo` |
| `807b0644` | `ui_pb_media_volume_button` | 16 | Breve; unica chiamata a `UI_PB_Event_Handler` | `UI_PB_Event_Handler` | `UI_PB_MediaPlay_Select_Long`, `UI_PB_MediaPlay_Select` |
| `807b0654` | `UI_PB_MediaPlay_Select_Long` | 36 |  | `ui_pb_media_volume_button` | `UI_PB_Mediaplay`, `UI_PB_Movie`, `UI_PB_Voice_Rec`, `UI_PB_Voice_Memo` |
| `807b0678` | `UI_PB_MediaPlay_Volume` | 100 |  | `Get_Media_Status`, `UI_Get_Volume_State`, `UI_PB_Event_Handler` | `UI_PB_Mediaplay`, `UI_PB_Movie`, `UI_PB_Voice_Rec`, `UI_PB_Voice_Memo` |
| `807b06dc` | `UI_PB_MediaPlay_Select` | 1036 | Dati: `gFileDef`, `now_is_PBplay_state` | `UI_Get_Gesture_State`, `ui_pb_media_volume_button`, `UI_Set_Gesture_State`, `UI_PB_Event_Handler`, `Get_Avi_Now_Frame` +13 | `UI_PB_Mediaplay`, `UI_PB_Movie`, `UI_PB_Voice_Rec`, `UI_PB_Voice_Memo` |
| `807b0ae8` | `ui_set_dpof_sub_item` | 12 | Imposta `sub_dpof_item` | — | `UI_PB_DPOF_Select_Main_Handler` |
| `807b0af4` | `ui_get_dpof_sub_item` | 12 | Restituisce `sub_dpof_item` | — | `UI_PB_DPOF_Select_Main_Handler` |
| `807b0b00` | `UI_PB_DPOF_Select_Main_Handler` | 584 |  | `UI_Get_DPOF_Select_State`, `ui_set_dpof_sub_item`, `UI_Get_PB_State`, `UI_PB_Event_Handler`, `UI_Set_PB_State` +4 | `UI_PB_Dpof_Images_One`, `UI_PB_DPOF_All_Main_Handler` |
| `807b0d48` | `UI_PB_DPOF_All_Main_Handler` | 8 | Breve; unica chiamata a `UI_PB_DPOF_Select_Main_Handler` | `UI_PB_DPOF_Select_Main_Handler` | `UI_PB_Dpof_Images_All` |
| `807b0d50` | `UI_PB_DCM_Gesture` | 172 |  | `ViewImage_SetDCMTimer`, `UI_Set_Gesture_State`, `ui_osd_gesture_push`, `UI_PB_Event_Handler` | `UI_PB_DCM_Tab` |
| `807b0dfc` | `UI_PB_DCM_Main_Long` | 88 |  | `UI_Set_Gesture_State`, `UI_PB_Event_Handler` | `UI_PB_DCM_Tab` |
| `807b0e54` | `UI_PB_DCM_Main_Handler` | 328 | Chiama tramite puntatore | `UI_Get_Gesture_State`, `ViewImage_SetDCMTimer`, `UI_Set_Gesture_State`, `UI_PB_Event_Handler`, `UI_Set_PB_State` +4 | `UI_PB_DCM_Tab` |
| `807b0f9c` | `check_setup_push_process_condition` | 60 |  | — | `process_push_operation`, `UI_Setup_Exception_fn_handler`, `UI_Setup_fh_handler` |
| `807b0fd8` | `process_push_operation` | 8 | Breve; unica chiamata a `check_setup_push_process_condition` | `check_setup_push_process_condition` | — |
| `807b0fe0` | `UI_set_menu_handler` | 32 | Dati: `MenuSetupHandlerFunction` | — | `UI_Setup_popup_handler`, `process_setup_image_adjust`, `process_setup_set_value`, `UI_Setup_fh_handler` |
| `807b1000` | `UI_pb_menu_handler` | 16 | Breve; unica chiamata a `UI_PB_Event_Handler` | `UI_PB_Event_Handler` | `UI_Setup_fh_handler` |
| `807b1010` | `ui_set_menu_default` | 8 | Vuota: non fa nulla | — | in tabella: `MenuSetupHandlerFunction` |
| `807b1018` | `ui_set_menu_fn_face_tone` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1028` | `ui_set_menu_fn_face_retouch` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1038` | `ui_set_menu_fn_ev` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1048` | `ui_set_menu_fn_wb` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1058` | `ui_set_menu_fn_iso` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1068` | `ui_set_menu_fn_focus_area` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1078` | `ui_set_menu_fn_face_detection` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1088` | `ui_set_menu_fn_photosize` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1098` | `ui_set_menu_fn_quality` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b10a8` | `ui_set_menu_fn_acb` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b10b8` | `ui_set_menu_fn_metering` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b10c8` | `ui_set_menu_fn_drive` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b10d8` | `ui_set_menu_fn_color_style` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | `UI_Setup_fh_handler` |
| `807b10e8` | `ui_set_menu_fn_image_adjust` | 8 | Vuota: non fa nulla | — | in tabella: `MenuSetupHandlerFunction` |
| `807b10f0` | `ui_set_menu_fn_sharpness` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1100` | `ui_set_menu_fn_contrast` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1110` | `ui_set_menu_fn_saturation` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1120` | `ui_set_menu_fn_voice` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1130` | `ui_set_menu_fn_movie_size` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1140` | `ui_set_menu_fn_frame_rate` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1150` | `ui_set_menu_fn_stabilizer` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1160` | `ui_set_menu_fn_voice_mute` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1170` | `ui_set_menu_fn_ois` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1180` | `ui_set_menu_sound_volume` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1190` | `ui_set_menu_haptic_strength` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b11a0` | `ui_set_menu_beep_sound` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b11b0` | `ui_set_menu_shutter_sound` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b11c0` | `ui_set_menu_start_sound` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b11d0` | `ui_set_menu_af_sound` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b11e0` | `ui_set_menu_self_portrait` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b11f0` | `ui_set_menu_language` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1200` | `ui_set_menu_fn_description` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1210` | `ui_set_menu_start_image` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1220` | `ui_set_menu_grid` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1230` | `ui_set_menu_display_bright` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1240` | `ui_set_menu_quick_view` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1250` | `ui_set_menu_display_save` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1260` | `ui_set_menu_format` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1270` | `ui_set_menu_reset` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1280` | `ui_set_menu_date_year` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1290` | `ui_set_menu_world_time` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b12a0` | `ui_set_menu_file` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b12b0` | `ui_set_menu_imprint` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b12c0` | `ui_set_menu_power_off` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b12d0` | `ui_set_menu_af_lamp` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b12e0` | `ui_set_menu_video_out` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b12f0` | `ui_set_menu_usb` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1300` | `ui_set_menu_auto_rotate` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1310` | `ui_set_menu_built_in_pc` | 16 | Breve; unica chiamata a `UI_Set_System_Info` | `UI_Set_System_Info` | in tabella: `MenuSetupHandlerFunction` |
| `807b1320` | `UI_Setup_popup_handler` | 388 |  | `ui_osd_touch_release`, `UI_Check_TV`, `UI_Get_Setup_Popup_State`, `OSDClearConfirmBox`, `UI_Draw_Setup_Changed_Menu` +5 | `UI_Capture_Setup` |
| `807b14a4` | `FdSpecialEngineInit` | 80 | Dati: `Special_Register_Txt`, `FR_list_current_page`, `Special_Register_Capture_Count` | `UI_Get_System_Info`, `UI_Set_System_Info` | `process_setup_fr_special` |
| `807b14f4` | `process_setup_fr_special` | 92 |  | `FdSpecialEngineInit`, `SetSystemTimer`, `UI_Set_Capture_State`, `UI_Set_Fr_List_State`, `UI_Draw_Capture` +2 | `viewfinder_construct`, `UI_preview_sub_fn_handler` |
| `807b1550` | `FdListEngineInit` | 364 | Dati: `tv_offset_v`, `FR_list_current_page` | `UI_Get_System_Info`, `UI_Set_System_Info`, `S_SetBootEvent`, `FD_Initial`, `IsTVConnected` +7 | `process_setup_fr_list` |
| `807b16bc` | `process_setup_fr_list` | 64 |  | `FdListEngineInit`, `UI_Set_Capture_State`, `UI_Set_Fr_List_State`, `clear_ListCHECKInfo`, `rearrange_ListInfo2OSD` +1 | `viewfinder_construct`, `UI_preview_sub_fn_handler`, `Special_Capture_Process` |
| `807b16fc` | `Set_soundnhaptic_use_tmp_setting` | 12 | Imposta `soundnhaptic_use_tmp_setting` | — | `UI_Setup_fh_handler` |
| `807b1708` | `Get_soundnhaptic_use_tmp_setting` | 12 | Restituisce `soundnhaptic_use_tmp_setting` | — | `AudioComm_GetSystemVol`, `HapticSound_Play` |
| `807b1714` | `check_setup_release_process_condition` | 200 |  | `UI_Setup_State_Reset`, `UI_Get_Value`, `GetPreviousModeStatus`, `HCE_SetVirtualHCEMode` | `process_setup_image_adjust`, `process_setup_color_style`, `process_setup_set_value`, `process_release_operation` |
| `807b17dc` | `process_setup_image_adjust` | 344 |  | `check_setup_release_process_condition`, `UI_Set_Setup_Item`, `UI_Get_Setup_Item`, `UI_set_menu_handler`, `HapticSound_Play` +2 | `UI_Setup_Exception_fn_handler`, `UI_Setup_fh_handler` |
| `807b1934` | `process_setup_color_style` | 336 |  | `check_setup_release_process_condition`, `UI_Set_System_Info`, `HapticSound_Play`, `UI_Get_Setup_State`, `UI_Set_Setup_State` | `UI_Setup_Exception_fn_handler`, `UI_Setup_fh_handler` |
| `807b1a84` | `UI_Setup_Exception_fn_handler` | 276 | Dati: `gSubMenuItem` | `ui_osd_touch_release`, `UI_Check_TV`, `process_setup_color_style`, `ui_osd_touch_push`, `check_setup_push_process_condition` +1 | `UI_Capture_Setup` |
| `807b1b98` | `process_setup_set_value` | 436 | Dati: `gModeStatus` | `UI_Get_Setup_Item`, `UI_Set_Setup_State`, `OSDDrawConfirmBox`, `check_setup_release_process_condition`, `UI_set_menu_handler` +4 | `UI_Setup_fh_handler` |
| `807b1d4c` | `process_release_operation` | 600 | Testi: `ce+w`. Dati: `date_time_item`, `gCoachMode`, `temp_worldtime` +2 | `UI_Set_Setup_Item`, `check_setup_release_process_condition`, `UI_Get_Setup_Item`, `UI_Get_Setup_State`, `UI_Set_Setup_State` +8 | `UI_Setup_sub_handler`, `UI_Setup_main_handler` |
| `807b1fa4` | `UI_Setup_sub_handler` | 208 |  | `UI_Get_Setup_State`, `ui_osd_touch_release`, `UI_Check_TV`, `process_release_operation`, `ui_osd_touch_push` | `UI_Capture_Setup` |
| `807b2074` | `UI_Setup_main_handler` | 224 | Dati: `bCheck_OSD_Language` | `UI_Get_Setup_State`, `ui_osd_touch_release`, `UI_Check_TV`, `process_release_operation`, `ui_osd_touch_push` | `UI_Capture_Setup` |
| `807b2154` | `check_setup_process_condition` | 184 |  | `UI_Get_Capture_State`, `UI_Get_Setup_State`, `UI_Set_Setup_State` | `UI_Setup_fh_handler` |
| `807b220c` | `UI_Setup_fh_handler` | 3436 | Dati: `gTouchIDTimeZone`, `time_zone_item`, `date_time_item` +12 | `UI_Get_Setup_State`, `ui_osd_touch_release`, `UI_Check_TV`, `UI_Get_Setup_Item`, `UI_Get_Calibration_pointer` +40 | `UI_Capture_Setup` |
| `807b2f78` | `UI_Pictbridge_Event_Handler` | 32 | Dati: `PictbridgeProcessHandlerFunction` | — | `ui_pictbridge_draft_right_image`, `ui_pictbridge_draft_left_image`, `ui_pictbridge_popup_reset`, `ui_pictbridge_popup_now_printing`, `ui_pictbridge_popup_error` +9 |
| `807b2f98` | `UI_Pictbridge_Push_Handler` | 60 |  | `UI_Draw_Pictbridge`, `UI_Print_State` | `PictCardCheck`, `RestorePictbridgeImage`, `DeviceStatus`, `Pict_SetImgCopy_Add_Reduce`, `Pict_StartPrint` +1 |
| `807b2fd4` | `ui_pictbridge_draft_right_image` | 12 | Breve; unica chiamata a `UI_Pictbridge_Event_Handler` | `UI_Pictbridge_Event_Handler` | `UI_Pictbridge_Draft_Select` |
| `807b2fe0` | `ui_pictbridge_draft_left_image` | 12 | Breve; unica chiamata a `UI_Pictbridge_Event_Handler` | `UI_Pictbridge_Event_Handler` | `UI_Pictbridge_Draft_Select` |
| `807b2fec` | `ui_pictbridge_draft_setting` | 48 |  | `UI_Set_Pictbridge_State`, `UI_Set_Setting_State`, `UI_Get_Pictbridge_State`, `UI_Draw_Pictbridge` | `UI_Pictbridge_Draft_Select` |
| `807b301c` | `ui_pictbridge_draft_print` | 40 |  | `UI_Set_Pictbridge_State`, `UI_Set_Print_State`, `OSDDrawConfirmBox` | `UI_Pictbridge_Draft_Select` |
| `807b3044` | `UI_Pictbridge_Draft_Select` | 100 |  | `ui_pictbridge_draft_print`, `ui_pictbridge_draft_left_image`, `ui_pictbridge_draft_setting`, `ui_pictbridge_draft_right_image` | `UI_Pictbridge_Draft` |
| `807b30a8` | `UI_Pictbridge_PopUp_Select` | 84 | Dati: `PictbridgePopupSelectFunction` | `UI_Get_Pict_PopUp_State` | `UI_Pictbridge_Popup` |
| `807b30fc` | `ui_pictbridge_popup_invalid` | 8 | Vuota: non fa nulla | — | in tabella: `PictbridgePopupSelectFunction` |
| `807b3104` | `ui_pictbridge_popup_reset` | 124 |  | `OSDClearConfirmBox`, `UI_Set_Pictbridge_State`, `UI_Set_Setting_State`, `UI_Set_Pict_PopUp_State`, `UI_Draw_Pictbridge_Changed_Menu` +1 | in tabella: `PictbridgePopupSelectFunction` |
| `807b3180` | `ui_pictbridge_popup_now_printing` | 88 |  | `OSDClearConfirmBox`, `UI_Pictbridge_Event_Handler`, `UI_Set_Pictbridge_State`, `UI_Set_Pict_PopUp_State` | in tabella: `PictbridgePopupSelectFunction` |
| `807b31d8` | `ui_pictbridge_popup_error` | 88 |  | `OSDClearConfirmBox`, `UI_Pictbridge_Event_Handler`, `UI_Set_Pictbridge_State`, `UI_Set_Pict_PopUp_State` | in tabella: `PictbridgePopupSelectFunction` |
| `807b3230` | `ui_pictbridge_popup_warning` | 132 |  | `OSDClearConfirmBox`, `UI_Set_Pict_PopUp_State`, `UI_Pictbridge_Event_Handler`, `UI_Set_Pictbridge_State` | in tabella: `PictbridgePopupSelectFunction` |
| `807b32b4` | `ui_pictbridge_popup_connecting_usb` | 160 |  | `UI_Set_Pictbridge_State`, `UI_Set_Pict_PopUp_State`, `ConnectPrinter`, `ConfigGet`, `ConnectComputer` +3 | in tabella: `PictbridgePopupSelectFunction` |
| `807b3354` | `pictbridge_print_handle` | 132 |  | `OSDClearConfirmBox`, `ui_osd_clear_screen`, `UI_Set_Pict_PopUp_State`, `UI_Pictbridge_Event_Handler`, `UI_Set_Pictbridge_State` +1 | `ui_pictbridge_popup_all_print`, `ui_pictbridge_popup_select_print`, `ui_pictbridge_popup_one_print` |
| `807b33d8` | `ui_pictbridge_popup_all_print` | 8 | Breve; unica chiamata a `pictbridge_print_handle` | `pictbridge_print_handle` | in tabella: `PictbridgePopupSelectFunction` |
| `807b33e0` | `ui_pictbridge_popup_select_print` | 8 | Breve; unica chiamata a `pictbridge_print_handle` | `pictbridge_print_handle` | in tabella: `PictbridgePopupSelectFunction` |
| `807b33e8` | `ui_pictbridge_popup_one_print` | 8 | Breve; unica chiamata a `pictbridge_print_handle` | `pictbridge_print_handle` | in tabella: `PictbridgePopupSelectFunction` |
| `807b33f0` | `ui_get_print_item` | 12 | Restituisce `print_item` | — | `UI_Print_State`, `UI_Pictbridge_Print_Main_Handler` |
| `807b33fc` | `UI_Print_State` | 28 | Breve; unica chiamata a `ui_get_print_item` | `ui_get_print_item` | `UI_Pictbridge_Push_Handler` |
| `807b3418` | `UI_Pictbridge_Print_Main_Handler` | 664 | Dati: `print_item`, `PictbridgeProcessHandlerFunction` | `UI_Get_Print_State`, `ui_get_print_item`, `UI_Set_Pictbridge_State`, `UI_Pictbridge_Push_Handler`, `UI_Set_Print_State` +7 | `UI_Pictbridge_Print` |
| `807b36b0` | `UI_Pictbridge_Setting_Push_Handler` | 8 | Vuota: non fa nulla | — | `UI_Pictbridge_Setting` |
| `807b36b8` | `ui_get_setting_item` | 12 | Restituisce `set_setting_item` | — | `UI_Pictbridge_Setting_Main_Handler` |
| `807b36c4` | `UI_Pictbridge_Setting_Main_Handler` | 312 | Dati: `sub_setting_item`, `PictbridgeSettingSelectFunction`, `set_setting_item` | `UI_Get_Setting_State`, `ui_get_setting_item`, `UI_Set_Setting_State`, `UI_Set_Pictbridge_State`, `UI_Get_Pictbridge_State` +2 | `UI_Pictbridge_Setting` |
| `807b37fc` | `ui_get_setting_sub_item` | 12 | Restituisce `sub_setting_item` | — | `ui_pictbridge_setting_papersize`, `ui_pictbridge_setting_layout`, `ui_pictbridge_setting_type`, `ui_pictbridge_setting_printquality`, `ui_pictbridge_setting_dateprint` +1 |
| `807b3808` | `ui_pictbridge_setting_papersize` | 100 |  | `ui_get_setting_sub_item`, `UI_Pictbridge_Event_Handler`, `UI_Set_Setting_State`, `UI_Draw_Pictbridge_Changed_Menu`, `UI_Set_Pictbridge_State` | in tabella: `PictbridgeSettingSelectFunction` |
| `807b386c` | `ui_pictbridge_setting_layout` | 100 |  | `ui_get_setting_sub_item`, `UI_Pictbridge_Event_Handler`, `UI_Set_Setting_State`, `UI_Draw_Pictbridge_Changed_Menu`, `UI_Set_Pictbridge_State` | in tabella: `PictbridgeSettingSelectFunction` |
| `807b38d0` | `ui_pictbridge_setting_type` | 100 |  | `ui_get_setting_sub_item`, `UI_Pictbridge_Event_Handler`, `UI_Set_Setting_State`, `UI_Draw_Pictbridge_Changed_Menu`, `UI_Set_Pictbridge_State` | in tabella: `PictbridgeSettingSelectFunction` |
| `807b3934` | `ui_pictbridge_setting_printquality` | 100 |  | `ui_get_setting_sub_item`, `UI_Pictbridge_Event_Handler`, `UI_Set_Setting_State`, `UI_Draw_Pictbridge_Changed_Menu`, `UI_Set_Pictbridge_State` | in tabella: `PictbridgeSettingSelectFunction` |
| `807b3998` | `ui_pictbridge_setting_dateprint` | 100 |  | `ui_get_setting_sub_item`, `UI_Pictbridge_Event_Handler`, `UI_Set_Setting_State`, `UI_Draw_Pictbridge_Changed_Menu`, `UI_Set_Pictbridge_State` | in tabella: `PictbridgeSettingSelectFunction` |
| `807b39fc` | `ui_pictbridge_setting_filename` | 100 |  | `ui_get_setting_sub_item`, `UI_Pictbridge_Event_Handler`, `UI_Set_Setting_State`, `UI_Draw_Pictbridge_Changed_Menu`, `UI_Set_Pictbridge_State` | in tabella: `PictbridgeSettingSelectFunction` |
| `807b3a60` | `ui_pictbridge_setting_reset` | 40 |  | `UI_Set_Pictbridge_State`, `UI_Set_Pict_PopUp_State`, `OSDDrawConfirmBox` | in tabella: `PictbridgeSettingSelectFunction` |
| `807b3a88` | `UI_Pictbridge_Invalid` | 20 |  | — | in tabella: `UI_Pictbridge_Substate_Screen` |
| `807b3a9c` | `UI_Pictbridge_Draft` | 104 |  | `ui_osd_touch_release`, `UI_Pictbridge_Draft_Select`, `ui_osd_touch_push` | in tabella: `UI_Pictbridge_Substate_Screen` |
| `807b3b04` | `UI_Pictbridge_Setting` | 108 |  | `ui_osd_touch_release`, `UI_Pictbridge_Setting_Main_Handler`, `ui_osd_touch_push`, `UI_Pictbridge_Setting_Push_Handler` | in tabella: `UI_Pictbridge_Substate_Screen` |
| `807b3b70` | `UI_Pictbridge_Print_One` | 100 |  | `ui_osd_touch_release`, `ui_osd_touch_push` | — |
| `807b3bd4` | `UI_Pictbridge_Print_Selected` | 100 |  | `ui_osd_touch_release`, `ui_osd_touch_push` | — |
| `807b3c38` | `UI_Pictbridge_Print_All` | 100 |  | `ui_osd_touch_release`, `ui_osd_touch_push` | — |
| `807b3c9c` | `UI_Pictbridge_Print` | 104 |  | `ui_osd_touch_release`, `UI_Pictbridge_Print_Main_Handler`, `ui_osd_touch_push` | in tabella: `UI_Pictbridge_Substate_Screen` |
| `807b3d04` | `UI_Pictbridge_Popup` | 104 |  | `ui_osd_touch_release`, `UI_Pictbridge_PopUp_Select`, `ui_osd_touch_push` | in tabella: `UI_Pictbridge_Substate_Screen` |
| `807b3d6c` | `UI_Set_Pictbridge_State` | 16 | Dati: `UIPictbridgeState` | — | `DeviceStatus`, `Pict_StartPrint`, `OSDDrawPictbridgeConfirmBox`, `ui_pictbridge_draft_setting`, `ui_pictbridge_draft_print` +16 |
| `807b3d7c` | `UI_Set_Setting_State` | 16 | Dati: `UIPictbridgeState` | — | `ui_pictbridge_draft_setting`, `ui_pictbridge_popup_reset`, `UI_Pictbridge_Setting_Main_Handler`, `ui_pictbridge_setting_papersize`, `ui_pictbridge_setting_layout` +5 |
| `807b3d8c` | `UI_Set_Print_State` | 16 | Dati: `UIPictbridgeState` | — | `ui_pictbridge_draft_print`, `pictbridge_print_handle`, `UI_Pictbridge_Print_Main_Handler`, `UI_Pictbridge_State_Reset` |
| `807b3d9c` | `UI_Pictbridge_State_Reset` | 40 |  | `UI_Set_Pictbridge_State`, `UI_Set_Setting_State`, `UI_Set_Print_State` | — |
| `807b3dc4` | `UI_Get_Pictbridge_State` | 12 | Restituisce `UIPictbridgeState` | — | `Pict_StartPrint`, `playback_construct`, `Check_Id_Out`, `UI_Input_TouchScreen`, `ui_pictbridge_draft_setting` +2 |
| `807b3dd0` | `UI_Get_Setting_State` | 12 | Restituisce `UIPictbridgeState+0x4` | — | `UI_Pictbridge_Setting_Main_Handler` |
| `807b3ddc` | `UI_Get_Print_State` | 12 | Restituisce `UIPictbridgeState+0x8` | — | `UI_Pictbridge_Print_Main_Handler` |
| `807b3de8` | `UI_Set_Pict_PopUp_State` | 16 | Dati: `UIPictbridgeState` | — | `HCE_MsgBridge`, `OSDDrawPictbridgeConfirmBox`, `ui_pictbridge_popup_reset`, `ui_pictbridge_popup_now_printing`, `ui_pictbridge_popup_error` +5 |
| `807b3df8` | `UI_Get_Pict_PopUp_State` | 12 | Restituisce `UIPictbridgeState+0xc` | — | `Check_Id_Out`, `UI_Pictbridge_PopUp_Select` |
| `807b3e04` | `SetAttribute` | 1200 | Dati: `psCodec`, `gulChipFreq`, `sAscCodec` | `CguUnitSetEnabled`, `__divdi3` | `Enable` |

## Hce/UI/Touch/Old\_UI/PwCommon/SpectraCorePort.c

1 funzioni, da `8075d22c` a `8075d22c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8075d22c` | `set_heap_memory` | 200 | Dati: `heap_memory.0`, `gSysPoolID` | `DPM_InitMemory`, `GetSpectraCoreMemoryBlockSize`, `DirectPoolAllocEx`, `DirectPoolFreeEx` | `SpectraCoreExit`, `SpectraCoreInit` |

## Hce/UI/Touch/Common/UI\_Common\_Interface.c

1 funzioni, da `807a4100` a `807a4100`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807a4100` | `UI_Input_TouchScreen` | 800 | Dati: `sTouch_Info`, `utemp_touch`, `stemp_touch` +7 | `TSP_GetCoordinateToUI`, `UI_Get_Button_Status`, `TSP_ThreadResume`, `UI_Get_Tapping_Event_Status`, `UI_Set_Touch_Status` +12 | `HceMain`, `HCE_WaitForMsg` |

## Hce/UI/Touch/Playback/UI\_PB\_Control.c

1 funzioni, da `807abca0` a `807abca0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807abca0` | `draw_fade_error_msg` | 64 | Testi: `draw_fade_error_msg` | `draw_error_msg`, `_os_thread_sleep`, `M_DrawErrorMsg` | in tabella: `PBMsgHandlerFunction` |
