# Menu e schermate: funzioni, parte 5 di 5

[Inizio](../README.md) · [Menu e schermate](README.md) · [precedente](funzioni-04.md)

## Motore grafico Planetweb

388 funzioni, da `8083e508` a `80852ed8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8083e508` | `AppMgr_GetFormatVersion` | 8 | Restituisce sempre 17 | — | — |
| `8083e510` | `AppMgr_GetLastError` | 20 |  | — | — |
| `8083e524` | `AppMgr_Printf` | 76 |  | `vsnprintf` | `internal_MEM_Free`, `DPM_ShowMemoryUsed`, `AppMgr_CreateInstance`, `AppMgr_Shutdown`, `AppMgr_PushLayout` +15 |
| `8083e570` | `AppMgr_SetLastError` | 16 |  | — | `InputMgr_GetNavTarget`, `PWidget_GetWidget`, `PBitmap_GetFrame`, `PBitmap_GetNumFrames`, `PBitmap_GetBMPIndex` +43 |
| `8083e580` | `AppMgr_CreateInstance` | 236 | Testi: `SW Engine version: %d.%d.%d`, `SpectraWORKS Core initialized!` | `DPM_MallocMemory`, `memset`, `AppMgr_Printf`, `FontMgr_Initialize`, `OSDMgr_Initialize` +1 | `SpectraCoreInit` |
| `8083e66c` | `AppMgr_Shutdown` | 144 | Testi: `SpectraWORKS Core shutdown!` | `StringMgr_Shutdown`, `OSDMgr_Shutdown`, `FontMgr_Shutdown`, `SkinMgr_Shutdown`, `PWidget_FreeWidgetList` +3 | `SpectraCoreExit` |
| `8083e6fc` | `AppMgr_PopLayout` | 104 |  | `OSDMgr_AddDirtyRect` | `AppMgr_ShowLayout` |
| `8083e764` | `AppMgr_RemoveLayout` | 164 |  | `OSDMgr_AddDirtyRect` | — |
| `8083e808` | `AppMgr_PeekLayout` | 60 |  | — | — |
| `8083e844` | `AppMgr_PokeLayout` | 152 |  | `OSDMgr_AddDirtyRect` | — |
| `8083e8dc` | `AppMgr_GetNumLayouts` | 8 |  | — | — |
| `8083e8e4` | `AppMgr_GetMaxLayouts` | 8 | Restituisce sempre 256 | — | — |
| `8083e8ec` | `AppMgr_ShowWidget` | 284 |  | `PWidget_GetWidget`, `OSDMgr_AddDirtyRect` | `osd_move_item`, `osd_duplicate_item_direct`, `osd_clear_item`, `osd_duplicate_item`, `osd_show_basic_widget` +161 |
| `8083ea08` | `AppMgr_InsertLayout` | 416 |  | `AppMgr_ShowWidget`, `OSDMgr_AddDirtyRect`, `InputMgr_SetLayoutFocus` | — |
| `8083eba8` | `AppMgr_PushLayout` | 280 | Testi: `AppMgr_PushLayout Failed!` | `AppMgr_ShowWidget`, `OSDMgr_AddDirtyRect`, `InputMgr_SetLayoutFocus`, `AppMgr_Printf` | `osd_set_push_layout`, `AppMgr_ShowLayout` |
| `8083ecc0` | `AppMgr_ShowLayout` | 204 |  | `InputMgr_SetWidgetFocus`, `AppMgr_PushLayout`, `AppMgr_PopLayout` | `osd_set_top_layout_visible`, `ui_osd_draw_base_layout`, `ui_osd_fw_upgrade_draw_bg`, `ui_osd_ani_resource_up_draw_sw`, `ui_osd_adjust_touch_area_test_draw_bg` |
| `8083ed8c` | `AppMgr_Update` | 588 | Chiama tramite puntatore | `OSDMgr_GetBackColor`, `OSDMgr_GetFrameDims`, `OSDMgr_GetCompleteRedraw`, `OSDMgr_ClearScreen`, `OSDMgr_SetCompleteRedraw` +6 | `osd_update`, `osd_debug`, `ui_osd_air_ui_draw`, `ui_osd_gps_city_draw`, `ui_osd_ani_resource_up` +91 |
| `8083efd8` | `AppMgr_MoveRect` | 1024 | Chiama tramite puntatore | `OSDMgr_GetBitDepth`, `OSDMgr_GetFramePitch`, `OSDMgr_GetFrameBufferBits`, `OSDMgr_GetFrameDims`, `AppMgr_Update` | `AppMgr_MoveRectClipped`, `AppMgr_MoveLayout` |
| `8083f3d8` | `AppMgr_MoveRectClipped` | 1048 |  | `OSDMgr_GetFrameDims`, `AppMgr_MoveRect`, `OSDMgr_AddDirtyArea`, `AppMgr_Update` | `AppMgr_MoveLayout` |
| `8083f7f0` | `AppMgr_MoveLayout` | 2184 | Chiama tramite puntatore | `PWidget_GetDynamicWidget`, `OSDMgr_GetFrameDims`, `PWidget_CalcScreenPos`, `PWidget_GetWidth`, `PWidget_GetHeight` +4 | `ui_osd_show_hide_animation_move` |
| `80840078` | `AppMgr_LoadHashChunk` | 140 |  | `PW_ASSERT` | `AppMgr_GetHashValue`, `ResMgr_LoadResources` |
| `80840104` | `AppMgr_GetHashValue` | 220 |  | `PW_ASSERT`, `ResMgr_LoadChunk`, `AppMgr_LoadHashChunk` | `Af_Get_AreaInfo`, `osd_get_id_list`, `osd_get_string_list`, `ui_osd_widget_visible`, `ui_osd_widget_state` +232 |
| `808401e0` | `AppMgr_RegisterMainEvent` | 36 |  | — | `SpectraCoreInit` |
| `80840204` | `AppMgr_RegisterEvent` | 88 |  | `PWidget_GetDynamicWidget` | `osd_set_register_event` |
| `8084025c` | `AppMgr_ClearEvent` | 52 |  | `PWidget_GetDynamicWidget` | — |
| `80840290` | `AppMgr_SendEvent` | 136 | Chiama tramite puntatore | `PWidget_GetWidget` | `osd_set_position_item_event`, `InputMgr_KeyCommand`, `InputMgr_SetWidgetFocus`, `PWidget_DrawWidget`, `PEditBox_HandleInput` +6 |
| `80840318` | `AppMgr_EnableWidget` | 144 |  | `PWidget_GetWidget`, `InputMgr_GetWidgetFocus`, `PWidget_SetState` | — |
| `808403a8` | `AppMgr_GetHeadLayout` | 172 |  | `PWidget_GetNumWidgets`, `PWidget_GetWidget` | `osd_show_basic_widget` |
| `80840454` | `AppMgr_GetNextLayout` | 180 |  | `PWidget_GetNumWidgets`, `PWidget_GetWidget` | — |
| `80840508` | `AppMgr_HitTest` | 56 |  | `PWidget_HitTest` | `osd_duplicate_item_direct`, `osd_duplicate_item`, `osd_set_position_item_event` |
| `80840540` | `AppMgr_ReportError` | 132 | Testi: `SW_ERROR: %d (%s %d)` | `PW_ASSERT`, `AppMgr_Printf` | — |
| `808405c4` | `AppMgr_SetVerboseLevel` | 24 |  | — | — |
| `808405dc` | `AppMgr_GetVerboseLevel` | 20 |  | — | — |
| `808405f0` | `FontMgr_Shutdown` | 72 |  | `FTMgr_Shutdown`, `DPM_FreeMemory`, `ResMgr_FreeChunk` | `AppMgr_Shutdown`, `FontMgr_Initialize` |
| `80840638` | `FontMgr_Initialize` | 100 | Testi: `Initializing Font Manager...` | `FontMgr_Shutdown`, `AppMgr_Printf`, `FTMgr_Initialize` | `AppMgr_CreateInstance` |
| `8084069c` | `FontMgr_LoadChunk` | 280 | Testi: `Num of fonts loaded: %d.` | `PW_ASSERT`, `AppMgr_Printf`, `DPM_MallocMemory`, `memset` | `FontMgr_GetLineHeight`, `FontMgr_CalcStringRect`, `FontMgr_GetStringIndicies`, `FontMgr_DrawString` |
| `808407b4` | `FontMgr_GetLineHeight` | 220 |  | `FTMgr_GetLineHeight`, `ResMgr_LoadChunk`, `FontMgr_LoadChunk` | `PListBox_DrawStrings`, `PComboBox_DrawStrings`, `PListBox_SelectItem` |
| `80840890` | `FontMgr_CalcStringRect` | 252 |  | `FTMgr_CalcStringRect`, `ResMgr_LoadChunk`, `FontMgr_LoadChunk` | `osd_get_text_width`, `osd_textwidth_cal`, `PStaticText_TrimToEllipses`, `PStaticText_ShrinkHeightToFit` |
| `8084098c` | `FontMgr_GetStringIndicies` | 252 |  | `FTMgr_GetStringIndicies`, `ResMgr_LoadChunk`, `FontMgr_LoadChunk` | — |
| `80840a88` | `FontMgr_CalcStartPos` | 640 | Chiama tramite puntatore | `PW_ASSERT`, `FTMgr_GetOutlineSize` | `FTMgr_DrawString` |
| `80840d08` | `FontMgr_DrawString` | 228 |  | `FTMgr_DrawString`, `ResMgr_LoadChunk`, `FontMgr_LoadChunk` | `PButton_Draw`, `PEditBox_Draw`, `PListBox_DrawStrings`, `PComboBox_DrawStrings`, `PStaticText_Draw` +2 |
| `80840dec` | `FontMgr_GetDPIAdjustment` | 20 |  | — | — |
| `80840e00` | `FontMgr_SetDPIAdjustment` | 44 |  | — | `osd_set_dpi_adjustment` |
| `80840e2c` | `InputMgr_GetLayoutFocus` | 72 |  | — | `InputMgr_GetWidgetFocus` |
| `80840e74` | `InputMgr_GetWidgetFocus` | 72 |  | `InputMgr_GetLayoutFocus` | `osd_get_focus`, `ui_osd_touch_lock_key_hover`, `ui_osd_hover_off`, `ui_osd_confirm_hover`, `AppMgr_EnableWidget` +2 |
| `80840ebc` | `InputMgr_KeyCommand` | 196 |  | `InputMgr_GetWidgetFocus`, `PWidget_GetWidget`, `AppMgr_SendEvent`, `PWidget_HandleInput` | `SpectraCoreHandleUserKey`, `PWMenuHandleKey` |
| `80840f80` | `InputMgr_SetWidgetPressed` | 148 |  | `PWidget_GetState`, `PWidget_SetState`, `OSDMgr_AddDirtyRect` | `ui_osd_level2_menu_draw`, `ui_osd_level2_slidebar_draw_text`, `ui_osd_level2_slidebar_draw_preset`, `ui_osd_level2_slidebar_draw`, `ui_osd_longtime_draw_preset` +1 |
| `80841014` | `InputMgr_SetWidgetFocus` | 696 |  | `PWidget_GetWidget`, `InputMgr_GetWidgetFocus`, `PWidget_GetState`, `PWidget_SetState`, `AppMgr_SendEvent` +1 | `osd_set_focus`, `ui_osd_touch_lock_key_hover`, `ui_osd_multi_language_test_touch_push`, `ui_osd_world_time_touch_push`, `ui_osd_world_time_touch_long` +36 |
| `808412cc` | `InputMgr_FindFirstInteractive` | 288 | Testi: `No Interactive Widget Found!` | `PWidget_GetWidget`, `AppMgr_Printf` | `InputMgr_SetLayoutFocus` |
| `808413ec` | `InputMgr_SetLayoutFocus` | 140 |  | `PWidget_GetWidget`, `InputMgr_FindFirstInteractive`, `InputMgr_SetWidgetFocus` | `AppMgr_InsertLayout`, `AppMgr_PushLayout` |
| `80841478` | `InputMgr_GetNavTarget` | 96 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `PComboBox_HandleInput` |
| `808414d8` | `InputMgr_SetNavTarget` | 88 |  | `PWidget_GetWidget` | — |
| `80841530` | `InputMgr_SwapTargets` | 180 |  | `PWidget_GetWidget` | — |
| `808415e4` | `OSDMgr_DecompressRLE8` | 260 |  | `memset` | `OSDMgr_ScaleBlt8` |
| `808416e8` | `OSDMgr_CalcStartYPtr` | 160 |  | — | `OSDMgr_BitBlt8`, `OSDMgr_BitBlt32` |
| `80841788` | `OSDMgr_BitBlt8` | 1632 |  | `OSDMgr_CalcStartYPtr` | via puntatore: `OSDMgr_SetBitDepth` |
| `80841de8` | `OSDMgr_ScaleBlt8` | 988 |  | `OSDMgr_DecompressRLE8` | via puntatore: `OSDMgr_SetBitDepth` |
| `808421c4` | `OSDMgr_SetPixel` | 36 | Chiama tramite puntatore | — | `OSDMgr_AlphaBlt8`, `OSDMgr_DrawLine` |
| `808421e8` | `OSDMgr_AlphaBlt8` | 420 |  | `OSDMgr_SetPixel` | via puntatore: `OSDMgr_SetBitDepth` |
| `8084238c` | `OSDMgr_DrawHLine8` | 100 |  | — | via puntatore: `OSDMgr_SetBitDepth` |
| `808423f0` | `OSDMgr_DrawVLine8` | 76 |  | — | via puntatore: `OSDMgr_SetBitDepth` |
| `8084243c` | `OSDMgr_ColorChannels8` | 80 |  | — | via puntatore: `OSDMgr_SetBitDepth` |
| `8084248c` | `OSDMgr_ColorMasks8` | 56 |  | — | via puntatore: `OSDMgr_SetBitDepth` |
| `808424c4` | `OSDMgr_DecompressRLE32` | 348 |  | — | `OSDMgr_ScaleBlt32` |
| `80842620` | `OSDMgr_BitBlt32` | 2108 |  | `OSDMgr_CalcStartYPtr`, `memcpy` | via puntatore: `OSDMgr_SetBitDepth` |
| `80842e5c` | `OSDMgr_ScaleBlt32` | 1052 |  | `OSDMgr_DecompressRLE32` | via puntatore: `OSDMgr_SetBitDepth` |
| `80843278` | `OSDMgr_SetPixel32` | 340 | Dati: `lastPlatformColor.9` | — | via puntatore: `OSDMgr_SetBitDepth` |
| `808433cc` | `OSDMgr_AlphaBlt32` | 624 |  | — | via puntatore: `OSDMgr_SetBitDepth` |
| `8084363c` | `OSDMgr_DrawHLine32` | 128 |  | — | via puntatore: `OSDMgr_SetBitDepth` |
| `808436bc` | `OSDMgr_DrawVLine32` | 76 |  | — | via puntatore: `OSDMgr_SetBitDepth` |
| `80843708` | `OSDMgr_DarkenColor32` | 76 |  | — | via puntatore: `OSDMgr_SetBitDepth` |
| `80843754` | `OSDMgr_LightenColor32` | 80 |  | — | via puntatore: `OSDMgr_SetBitDepth` |
| `808437a4` | `OSDMgr_ColorChannels32` | 60 |  | — | via puntatore: `OSDMgr_SetBitDepth` |
| `808437e0` | `OSDMgr_ColorMasks32` | 56 |  | — | via puntatore: `OSDMgr_SetBitDepth` |
| `80843818` | `OSDMgr_ColorMake32` | 40 |  | — | via puntatore: `OSDMgr_SetBitDepth` |
| `80843840` | `OSDMgr_StepXLine` | 168 |  | — | `OSDMgr_DrawLine` |
| `808438e8` | `OSDMgr_StepYLine` | 168 |  | — | `OSDMgr_DrawLine` |
| `80843990` | `OSDMgr_DrawLine` | 748 |  | `OSDMgr_SetPixel`, `OSDMgr_StepXLine`, `OSDMgr_StepYLine` | — |
| `80843c7c` | `OSDMgr_DrawHLine` | 48 | Chiama tramite puntatore | — | `OSDMgr_DrawFilledRect`, `FTMgr_DrawChar` |
| `80843cac` | `OSDMgr_DrawVLine` | 48 | Chiama tramite puntatore | — | — |
| `80843cdc` | `OSDMgr_DrawFilledRect` | 436 |  | `OSDMgr_DrawHLine` | `AppMgr_Update`, `OSDMgr_DrawRect`, `OSDMgr_ClearScreen`, `PEditBox_Draw`, `PLayout_Draw` +1 |
| `80843e90` | `OSDMgr_DrawRect` | 292 |  | `OSDMgr_DrawFilledRect` | — |
| `80843fb4` | `OSDMgr_Initialize` | 104 | Testi: `Initializing OSD Manager...` | `AppMgr_Printf`, `memset` | `AppMgr_CreateInstance` |
| `8084401c` | `OSDMgr_Shutdown` | 104 |  | `ResMgr_FreeChunk`, `DPM_FreeMemory` | `AppMgr_Shutdown` |
| `80844084` | `OSDMgr_SetFrameBuffer` | 8 |  | — | `SpectraCoreInit` |
| `8084408c` | `OSDMgr_GetFrameBuffer` | 8 |  | — | — |
| `80844094` | `OSDMgr_GetFrameBufferBits` | 8 |  | — | `AppMgr_MoveRect` |
| `8084409c` | `OSDMgr_SetAlphaBlendBuffer` | 40 |  | — | — |
| `808440c4` | `OSDMgr_GetAlphaBlendBuffer` | 8 |  | — | — |
| `808440cc` | `OSDMgr_GetAlphaBlendBufferBits` | 8 |  | — | — |
| `808440d4` | `OSDMgr_LoadImageTable` | 228 | Testi: `Num of images loaded: %d` | `ResMgr_LoadChunk`, `ResMgr_FreeChunk`, `AppMgr_Printf` | `OSDMgr_LoadChunk` |
| `808441b8` | `OSDMgr_SetBitDepth` | 388 |  | — | `SpectraCoreInit`, `OSDMgr_LoadChunk` |
| `8084433c` | `OSDMgr_LoadChunk` | 484 | Testi: `Color Format: %d`, `Frame BPP: %d`, `Frame Width: %d` +4 | `ResMgr_LoadChunk`, `PW_ASSERT`, `OSDMgr_SetBitDepth`, `AppMgr_Printf`, `OSDMgr_LoadImageTable` | `ResMgr_LoadResources` |
| `80844520` | `OSDMgr_FreeImageList` | 8 |  | — | — |
| `80844528` | `OSDMgr_GetBMP` | 180 | Chiama tramite puntatore | — | `OSDMgr_SetBackground`, `OSDMgr_DecompressBMPByIndex`, `PBitmap_Draw`, `PButton_Draw`, `PBitmap_SetFrame` +1 |
| `808445dc` | `OSDMgr_WaitForOSDMgr` | 24 |  | — | `OSDMgr_AddDirtyArea`, `OSDMgr_SetCompleteRedraw`, `OSDMgr_GetCompleteRedraw`, `OSDMgr_ClearRedrawRects`, `OSDMgr_GetRedrawRect` |
| `808445f4` | `OSDMgr_ReleaseOSDMgr` | 8 |  | — | `OSDMgr_AddDirtyArea`, `OSDMgr_SetCompleteRedraw`, `OSDMgr_GetCompleteRedraw`, `OSDMgr_ClearRedrawRects`, `OSDMgr_GetRedrawRect` |
| `808445fc` | `OSDMgr_AddDirtyArea` | 1112 |  | `OSDMgr_WaitForOSDMgr`, `OSDMgr_ReleaseOSDMgr`, `memcpy` | `osd_refresh_screen`, `osd_refresh_widget_for_tv`, `AppMgr_MoveRectClipped`, `AppMgr_MoveLayout`, `OSDMgr_AddDirtyRect` +1 |
| `80844a54` | `OSDMgr_AddDirtyRect` | 452 |  | `PWidget_GetFlags`, `PWidget_GetWidget`, `PWidget_CalcScreenPosWithClip`, `OSDMgr_AddDirtyArea`, `SkinMgr_GetComponent` | `osd_refresh`, `ui_osd_refresh_condition_for_tv`, `ui_osd_zoombar_draw_bg`, `AppMgr_PopLayout`, `AppMgr_RemoveLayout` +46 |
| `80844c18` | `OSDMgr_SetCompleteRedraw` | 56 |  | `OSDMgr_WaitForOSDMgr`, `OSDMgr_ReleaseOSDMgr` | `AppMgr_Update`, `OSDMgr_SetBackground`, `StringMgr_SetLanguage` |
| `80844c50` | `OSDMgr_GetCompleteRedraw` | 60 |  | `OSDMgr_WaitForOSDMgr`, `OSDMgr_ReleaseOSDMgr` | `AppMgr_Update` |
| `80844c8c` | `OSDMgr_ClearRedrawRects` | 56 |  | `OSDMgr_WaitForOSDMgr`, `memset`, `OSDMgr_ReleaseOSDMgr` | `AppMgr_Update` |
| `80844cc4` | `OSDMgr_GetRedrawRect` | 220 |  | `OSDMgr_WaitForOSDMgr`, `OSDMgr_ReleaseOSDMgr` | `AppMgr_Update` |
| `80844da0` | `OSDMgr_GetNumBMPs` | 8 |  | — | — |
| `80844da8` | `OSDMgr_SetFrameSize` | 12 |  | — | `SpectraCoreInit` |
| `80844db4` | `OSDMgr_SetColorFormat` | 8 |  | — | — |
| `80844dbc` | `OSDMgr_GetFrameDims` | 32 |  | — | `osd_refresh_screen`, `AppMgr_Update`, `AppMgr_MoveRect`, `AppMgr_MoveRectClipped`, `AppMgr_MoveLayout` +4 |
| `80844ddc` | `OSDMgr_GetBitDepth` | 8 |  | — | `AppMgr_MoveRect` |
| `80844de4` | `OSDMgr_GetFramePitch` | 24 |  | — | `AppMgr_MoveRect` |
| `80844dfc` | `OSDMgr_GetColorFormat` | 8 |  | — | — |
| `80844e04` | `OSDMgr_GetTransColor` | 8 |  | — | `OSDMgr_BitBlt`, `OSDMgr_DrawBMP`, `OSDMgr_TileBlt`, `PLayout_AlphaDrawEnd`, `PLayout_Draw` +1 |
| `80844e0c` | `OSDMgr_SetTransColor` | 8 |  | — | — |
| `80844e14` | `OSDMgr_SetBackColor` | 8 |  | — | `SpectraCoreInit` |
| `80844e1c` | `OSDMgr_GetPalette` | 8 |  | — | `osd_copy_clut_item`, `SpectraCoreInit` |
| `80844e24` | `OSDMgr_SetPalette` | 8 |  | — | — |
| `80844e2c` | `OSDMgr_GetColorTable` | 8 |  | — | `SpectraCoreInit` |
| `80844e34` | `OSDMgr_GetPaletteSize` | 8 |  | — | `OSD_FindNearestColor` |
| `80844e3c` | `OSD_FindNearestColor` | 436 | Dati: `nNumBits.0`, `nAlphaShift.5`, `nRedShift.6` +5 | `OSDMgr_GetPaletteSize` | `OSDMgr_LightenColor8`, `OSDMgr_DarkenColor8`, `OSDMgr_SetPixel8`, `OSDMgr_ColorMake8` |
| `80844ff0` | `OSDMgr_LightenColor8` | 124 |  | `OSD_FindNearestColor` | via puntatore: `OSDMgr_SetBitDepth` |
| `8084506c` | `OSDMgr_DarkenColor8` | 120 |  | `OSD_FindNearestColor` | via puntatore: `OSDMgr_SetBitDepth` |
| `808450e4` | `OSDMgr_SetPixel8` | 296 |  | `OSD_FindNearestColor` | via puntatore: `OSDMgr_SetBitDepth` |
| `8084520c` | `OSDMgr_ColorMake8` | 60 |  | `OSD_FindNearestColor` | via puntatore: `OSDMgr_SetBitDepth` |
| `80845248` | `OSDMgr_GetColorTableDepth` | 8 |  | — | — |
| `80845250` | `OSDMgr_GetBackground` | 8 |  | — | — |
| `80845258` | `OSDMgr_SetBackground` | 140 | Chiama tramite puntatore | `OSDMgr_GetBMP`, `OSDMgr_SetCompleteRedraw` | — |
| `808452e4` | `OSDMgr_BitBlt` | 232 | Chiama tramite puntatore | `OSDMgr_GetTransColor` | `OSDMgr_DrawBackground`, `OSDMgr_DrawBMP`, `OSDMgr_DrawSprite`, `SkinMgr_DrawSkin` |
| `808453cc` | `OSDMgr_DrawBackground` | 172 |  | `OSDMgr_BitBlt` | `AppMgr_Update` |
| `80845478` | `OSDMgr_GetBackColor` | 8 |  | — | `AppMgr_Update` |
| `80845480` | `OSDMgr_ClearScreen` | 48 | Breve; unica chiamata a `OSDMgr_DrawFilledRect` | `OSDMgr_DrawFilledRect` | `osd_clear_screen`, `AppMgr_Update` |
| `808454b0` | `OSDMgr_DrawBMP` | 552 | Chiama tramite puntatore | `PW_ASSERT`, `OSDMgr_GetTransColor`, `OSDMgr_BitBlt` | `PBitmap_Draw`, `PButton_Draw` |
| `808456d8` | `OSDMgr_DrawSprite` | 420 |  | `PW_ASSERT`, `OSDMgr_BitBlt` | — |
| `8084587c` | `OSDMgr_DecompressBMP` | 332 | Testi: `OSDMgr_DecompressBMP Out of memory failure!` | `PW_ASSERT`, `DPM_MallocMemory`, `AppMgr_Printf` | `OSDMgr_DecompressBMPByIndex` |
| `808459c8` | `OSDMgr_DecompressBMPByIndex` | 192 | Chiama tramite puntatore | `OSDMgr_GetBMP`, `OSDMgr_DecompressBMP`, `DPM_FreeMemory` | `SkinMgr_DrawSkin` |
| `80845a88` | `OSDMgr_TileBlt` | 424 | Chiama tramite puntatore | `OSDMgr_GetTransColor` | `SkinMgr_DrawSkin` |
| `80845c30` | `OSDMgr_GetDrawingFuncs` | 92 |  | — | — |
| `80845c8c` | `OSDMgr_SetDrawingFuncs` | 92 |  | — | — |
| `80845ce8` | `ResMgr_LoadChunk` | 148 | Chiama tramite puntatore | — | `AppMgr_GetHashValue`, `FontMgr_GetLineHeight`, `FontMgr_CalcStringRect`, `FontMgr_GetStringIndicies`, `FontMgr_DrawString` +4 |
| `80845d7c` | `ResMgr_FreeChunk` | 32 | Chiama tramite puntatore | — | `AppMgr_Shutdown`, `FontMgr_Shutdown`, `OSDMgr_Shutdown`, `OSDMgr_LoadImageTable`, `StringMgr_Shutdown` +2 |
| `80845d9c` | `ResMgr_LoadResources` | 328 | Testi: `================================================…`, `Resource version: %d` | `ResMgr_LoadChunk`, `AppMgr_Printf`, `OSDMgr_LoadChunk`, `StringMgr_LoadChunk`, `PWidget_LoadChunk` +2 | `SpectraCoreInit`, `AppMgr_CreateInstance` |
| `80845ee4` | `SkinMgr_Shutdown` | 80 |  | `DPM_FreeMemory` | `AppMgr_Shutdown` |
| `80845f34` | `SkinMgr_LoadChunk` | 192 | Testi: `Num of skins loaded: %d` | `PW_ASSERT`, `AppMgr_Printf`, `DPM_MallocMemory` | `ResMgr_LoadResources` |
| `80845ff4` | `SkinMgr_GetComponent` | 124 |  | — | `OSDMgr_AddDirtyRect`, `SkinMgr_DrawSkin`, `PCheckBox_Draw`, `PButton_Draw`, `PEditBox_Draw` +9 |
| `80846070` | `SkinMgr_DrawSkin` | 3900 |  | `SkinMgr_GetComponent`, `PW_ASSERT`, `OSDMgr_DecompressBMPByIndex`, `OSDMgr_BitBlt`, `OSDMgr_TileBlt` | `PCheckBox_Draw`, `PCustom_Draw`, `PButton_Draw`, `PEditBox_Draw`, `PLayout_Draw` +7 |
| `80846fac` | `SW_strlen` | 44 |  | — | `ui_osd_autotest_text_wcs`, `ui_osd_autotest_text_mbs`, `StringMgr_ModifyChar`, `StringMgr_DeleteChar`, `StringMgr_InsertChar` +9 |
| `80846fd8` | `SW_strcpy` | 56 |  | — | `ui_osd_autotest_text_wcs`, `ui_osd_autotest_text_mbs`, `StringMgr_DeleteChar`, `StringMgr_SetStringFromResource`, `StringMgr_SetString` +2 |
| `80847010` | `SW_strcmp` | 128 |  | — | `StringMgr_SetString`, `StringMgr_StringTable_SetString` |
| `80847090` | `SW_strncmp` | 140 |  | — | — |
| `8084711c` | `StringMgr_GetLanguage` | 8 |  | — | `ui_osd_language_get` |
| `80847124` | `StringMgr_GetNumLanguages` | 8 |  | — | — |
| `8084712c` | `StringMgr_MBStoWCS` | 64 |  | — | `osd_get_text_width`, `osd_set_text`, `osd_textwidth_cal`, `ui_osd_text_draw`, `ui_osd_autotest_text_wcs` |
| `8084716c` | `StringMgr_WCStoMBS` | 60 |  | — | `ui_osd_autotest_text_mbs` |
| `808471a8` | `StringMgr_GetStaticCount` | 8 |  | — | — |
| `808471b0` | `StringMgr_GetStaticString` | 52 |  | — | `osd_set_text_id`, `osd_get_static_string`, `ui_osd_autotest_text_wcs`, `ui_osd_autotest_text_mbs`, `ui_osd_level1_draw_text` +41 |
| `808471e4` | `StringMgr_GetStaticStringFromKey` | 68 |  | `AppMgr_GetHashValue`, `StringMgr_GetStaticString` | — |
| `80847228` | `StringMgr_IsMultiItem` | 80 |  | `PWidget_GetWidget` | `StringMgr_InitializeTable`, `StringMgr_GetString`, `StringMgr_GetSubString`, `StringMgr_GetSubStringCount`, `StringMgr_DeleteSubString` +5 |
| `80847278` | `StringMgr_DestroyTable` | 196 |  | `DPM_FreeMemory` | `StringMgr_InitializeTable`, `StringMgr_FreeStaticTable`, `PWidget_FreeWidgetList` |
| `8084733c` | `StringMgr_InitializeTable` | 168 |  | `PWidget_GetDynamicWidget`, `StringMgr_IsMultiItem`, `StringMgr_DestroyTable`, `DPM_FreeMemory`, `DPM_MallocMemory` | `PListBox_LoadStrings` |
| `808473e4` | `StringMgr_FreeStaticTable` | 92 |  | `StringMgr_DestroyTable` | — |
| `80847440` | `StringMgr_Shutdown` | 60 |  | `PW_ASSERT`, `ResMgr_FreeChunk` | `AppMgr_Shutdown` |
| `8084747c` | `StringMgr_StringTable_GetString` | 44 |  | — | `StringMgr_GetSubString`, `StringMgr_SetStringFromResource` |
| `808474a8` | `StringMgr_GetString` | 96 |  | `PWidget_GetWidget`, `StringMgr_IsMultiItem` | `PWidget_GetText`, `PEditBox_Draw`, `PEditBox_HandleInput`, `PStaticText_TrimToEllipses`, `PStaticText_ShrinkHeightToFit` +1 |
| `80847508` | `StringMgr_ModifyChar` | 128 |  | `PWidget_GetDynamicWidget`, `SW_strlen` | `PEditBox_HandleInput` |
| `80847588` | `StringMgr_GetSubString` | 120 |  | `StringMgr_IsMultiItem`, `PWidget_GetWidget`, `StringMgr_StringTable_GetString` | `PListBox_DrawStrings`, `PComboBox_DrawStrings`, `PListBox_InsertString`, `PListBox_GetString` |
| `80847600` | `StringMgr_GetSubStringCount` | 116 |  | `StringMgr_IsMultiItem`, `PWidget_GetWidget` | `StringMgr_DeleteSubString`, `PComboBox_HandleInput`, `PListBox_Draw`, `PListBox_DrawStrings`, `PComboBox_DrawStrings` +7 |
| `80847674` | `StringMgr_DeleteSubString` | 248 |  | `StringMgr_GetSubStringCount`, `StringMgr_IsMultiItem`, `PWidget_GetDynamicWidget`, `DPM_FreeMemory` | `PListBox_DeleteString` |
| `8084776c` | `StringMgr_AllocateStringBuffer` | 152 |  | `DPM_MallocMemory`, `DPM_FreeMemory`, `DPM_ReallocMemory` | `StringMgr_DeleteChar`, `StringMgr_InsertChar`, `StringMgr_AppendChar`, `StringMgr_SetStringFromResource`, `StringMgr_SetString` +1 |
| `80847804` | `StringMgr_DeleteChar` | 180 |  | `PWidget_GetDynamicWidget`, `SW_strlen`, `SW_strcpy`, `StringMgr_AllocateStringBuffer` | `PEditBox_HandleInput` |
| `808478b8` | `StringMgr_InsertChar` | 192 |  | `PWidget_GetDynamicWidget`, `StringMgr_AllocateStringBuffer`, `SW_strlen` | `PEditBox_HandleInput` |
| `80847978` | `StringMgr_AppendChar` | 144 |  | `PWidget_GetDynamicWidget`, `StringMgr_AllocateStringBuffer`, `SW_strlen` | `PEditBox_HandleInput` |
| `80847a08` | `StringMgr_SetStringFromResource` | 220 |  | `StringMgr_IsMultiItem`, `StringMgr_StringTable_GetString`, `SW_strlen`, `StringMgr_AllocateStringBuffer`, `SW_strcpy` | `StringMgr_SetLanguage`, `PEditBox_Load` |
| `80847ae4` | `StringMgr_SetString` | 576 |  | `PWidget_GetWidget`, `StringMgr_IsMultiItem`, `SW_strlen`, `PWidget_GetDynamicWidget`, `SW_strcpy` +6 | `PWidget_SetText`, `PEditBox_HandleInput` |
| `80847d24` | `StringMgr_StringTable_SetString` | 660 |  | `PW_ASSERT`, `SW_strlen`, `DPM_ReallocMemory`, `StringMgr_AllocateStringBuffer`, `SW_strcpy` +3 | `StringMgr_SetSubStringFromResource`, `StringMgr_SetSubString` |
| `80847fb8` | `StringMgr_SetSubStringFromResource` | 184 |  | `StringMgr_IsMultiItem`, `PWidget_GetDynamicWidget`, `StringMgr_StringTable_SetString` | — |
| `80848070` | `StringMgr_SetSubString` | 180 |  | `StringMgr_IsMultiItem`, `PWidget_GetDynamicWidget`, `StringMgr_StringTable_SetString` | `PListBox_LoadStrings`, `PListBox_AddString`, `PListBox_InsertString`, `PListBox_RemoveAll` |
| `80848124` | `StringMgr_LoadStringTable` | 368 | Testi: `Num of strings in language %d loaded: %d` | `ResMgr_LoadChunk`, `ResMgr_FreeChunk`, `DPM_MallocMemory`, `AppMgr_Printf`, `memset` | `StringMgr_SetLanguage`, `StringMgr_LoadChunk` |
| `80848294` | `StringMgr_SetLanguage` | 280 |  | `StringMgr_LoadStringTable`, `PWidget_GetNumWidgets`, `PWidget_GetWidget`, `OSDMgr_SetCompleteRedraw`, `PListBox_LoadStrings` +2 | `osd_set_language`, `ui_osd_language_set` |
| `808483ac` | `StringMgr_LoadChunk` | 128 | Testi: `Num of languages loaded: %d` | `PW_ASSERT`, `AppMgr_Printf`, `ResMgr_FreeChunk`, `StringMgr_LoadStringTable` | `ResMgr_LoadResources` |
| `8084842c` | `PBitmap_Load` | 56 |  | `PW_ASSERT` | in tabella: `load_Table.2` |
| `80848464` | `PWidget_GetWidget` | 148 |  | `AppMgr_SetLastError` | `osd_get_bitmap_icon`, `AppMgr_ShowWidget`, `AppMgr_Update`, `AppMgr_SendEvent`, `AppMgr_EnableWidget` +105 |
| `808484f8` | `PWidget_CalcScreenPos` | 168 |  | `PWidget_GetWidget`, `PW_ASSERT` | `get_screen_position`, `osd_move_item_touchDrag`, `ui_osd_check_widget_press`, `ui_osd_check_widget_press_exception`, `AppMgr_MoveLayout` +20 |
| `808485a0` | `PBitmap_Draw` | 428 | Chiama tramite puntatore | `PW_ASSERT`, `PWidget_CalcScreenPos`, `OSDMgr_GetBMP`, `OSDMgr_DrawBMP` | in tabella: `draw_Table.1` |
| `8084874c` | `PBitmap_GetFrame` | 108 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `ExtApp_AnimationService` |
| `808487b8` | `PBitmap_GetNumFrames` | 108 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `ExtApp_AnimationService` |
| `80848824` | `PBitmap_GetBMPIndex` | 136 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | — |
| `808488ac` | `PWidget_GetState` | 104 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `osd_get_state`, `osd_set_focus_layout`, `osd_get_font_color`, `ui_osd_widget_state`, `ui_osd_hover_off` +25 |
| `80848914` | `PWidget_GetFrameNum` | 208 |  | `PWidget_GetWidget`, `PWidget_GetState`, `AppMgr_SetLastError` | `PCheckBox_Draw`, `PCustom_Draw`, `PButton_Draw`, `PEditBox_Draw`, `PLayout_Draw` +10 |
| `808489e4` | `PButton_GetIcon` | 88 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `osd_copy_item_to_button` |
| `80848a3c` | `PCheckBox_Load` | 56 |  | `PW_ASSERT` | in tabella: `load_Table.2` |
| `80848a74` | `PCheckBox_Draw` | 248 |  | `SkinMgr_GetComponent`, `PW_ASSERT`, `PWidget_CalcScreenPos`, `PWidget_GetFrameNum`, `SkinMgr_DrawSkin` | in tabella: `draw_Table.1` |
| `80848b6c` | `PCheckBox_IsChecked` | 100 |  | `PWidget_GetWidget`, `PW_ASSERT`, `PWidget_GetState` | — |
| `80848bd0` | `PCustom_Load` | 56 |  | `PW_ASSERT` | in tabella: `load_Table.2` |
| `80848c08` | `PWidget_GetNumWidgets` | 52 |  | `PW_ASSERT` | `AppMgr_GetHeadLayout`, `AppMgr_GetNextLayout`, `StringMgr_SetLanguage`, `PCustom_Draw`, `PLayout_Draw` +1 |
| `80848c3c` | `PWidget_DrawWidget` | 432 | Dati: `draw_Table.1` | `PW_ASSERT`, `PWidget_CalcScreenPos`, `AppMgr_SendEvent` | `AppMgr_Update`, `PCustom_Draw`, `PLayout_Draw` |
| `80848dec` | `PCustom_Draw` | 448 |  | `PW_ASSERT`, `PWidget_CalcScreenPos`, `PWidget_GetFrameNum`, `SkinMgr_DrawSkin`, `PWidget_GetNumWidgets` +2 | in tabella: `draw_Table.1` |
| `80848fac` | `PCustom_GetNumChildren` | 116 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | — |
| `80849020` | `PCustom_GetClassName` | 132 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | — |
| `808490a4` | `PCustom_GetChild` | 152 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | — |
| `8084913c` | `PWidget_GetText` | 208 |  | `PWidget_GetWidget`, `AppMgr_SetLastError`, `StringMgr_GetString`, `StringMgr_GetStaticString` | `osd_get_widget_text`, `PButton_Draw`, `PStaticText_Draw`, `PGradientText_Draw` |
| `8084920c` | `PButton_Draw` | 1024 | Chiama tramite puntatore | `PW_ASSERT`, `PWidget_GetFrameNum`, `PWidget_CalcScreenPos`, `OSDMgr_GetBMP`, `SkinMgr_DrawSkin` +4 | in tabella: `draw_Table.1` |
| `8084960c` | `PEditBox_Draw` | 588 |  | `PW_ASSERT`, `PWidget_CalcScreenPos`, `PWidget_GetFrameNum`, `SkinMgr_DrawSkin`, `SkinMgr_GetComponent` +4 | in tabella: `draw_Table.1` |
| `80849858` | `PEditBox_GetCharPos` | 124 |  | `SW_strlen` | `PEditBox_HandleInput` |
| `808498d4` | `PLayout_Load` | 52 |  | `PW_ASSERT` | in tabella: `load_Table.2` |
| `80849908` | `PLayout_AlphaDrawEnd` | 344 | Chiama tramite puntatore | `OSDMgr_GetTransColor` | `PLayout_Draw` |
| `80849a60` | `PLayout_Draw` | 1192 |  | `PW_ASSERT`, `PWidget_CalcScreenPos`, `OSDMgr_GetTransColor`, `OSDMgr_DrawFilledRect`, `PWidget_GetFrameNum` +5 | in tabella: `draw_Table.1` |
| `80849f08` | `PWidget_GetFlags` | 104 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `osd_get_item_visible`, `ui_osd_widget_visible`, `ui_osd_show_hide_animation_init_visibil…`, `OSDMgr_AddDirtyRect`, `StringMgr_SetString` +20 |
| `80849f70` | `PLayout_HandleInput` | 356 | Testi: `PLayout_HandleInput: possible infinite loop dete…` | `PW_ASSERT`, `PWidget_GetWidget`, `PWidget_GetFlags`, `PWidget_GetState`, `InputMgr_SetWidgetFocus` +1 | `PWidget_HandleInput` |
| `8084a0d4` | `PLayout_GetFocusWidget` | 128 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | — |
| `8084a154` | `PLayout_GetBackColor` | 100 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `osd_get_background_color` |
| `8084a1b8` | `PLayout_GetAlpha` | 100 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | — |
| `8084a21c` | `PLayout_IsDrawBack` | 128 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `osd_get_drawback` |
| `8084a29c` | `PLayout_GetNumChildren` | 112 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `osd_set_focus_layout`, `osd_get_num_children` |
| `8084a30c` | `PLayout_GetChild` | 148 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `osd_set_focus_layout` |
| `8084a3a0` | `PWidget_GetDynamicWidget` | 224 |  | `DPM_MallocMemory`, `memcpy`, `AppMgr_SetLastError` | `AppMgr_MoveLayout`, `AppMgr_RegisterEvent`, `AppMgr_ClearEvent`, `InputMgr_SetWidgetFocus`, `StringMgr_InitializeTable` +54 |
| `8084a480` | `PWidget_SetText` | 204 |  | `PWidget_GetWidget`, `StringMgr_SetString`, `PWidget_GetDynamicWidget` | `osd_set_text_id`, `osd_set_text`, `osd_set_unicode_text`, `ui_osd_text_draw`, `ui_osd_level1_draw_text` +40 |
| `8084a54c` | `PButton_Load` | 124 |  | `PW_ASSERT`, `StringMgr_GetStaticString`, `PWidget_SetText` | in tabella: `load_Table.2` |
| `8084a5c8` | `PLayout_SetDrawBack` | 184 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `PWidget_GetFlags`, `OSDMgr_AddDirtyRect` | `osd_set_background_color`, `osd_set_drawback` |
| `8084a680` | `PLayout_SetAlpha` | 184 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `PWidget_GetFlags`, `OSDMgr_AddDirtyRect` | `osd_set_alpha` |
| `8084a738` | `PLayout_SetBackColor` | 184 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `PWidget_GetFlags`, `OSDMgr_AddDirtyRect` | `osd_set_background_color` |
| `8084a7f0` | `PEditBox_SetCursorPos` | 108 |  | `PWidget_GetDynamicWidget`, `OSDMgr_AddDirtyRect` | — |
| `8084a85c` | `PEditBox_GetCursorPos` | 108 |  | `PWidget_GetDynamicWidget`, `AppMgr_SetLastError` | — |
| `8084a8c8` | `PEditBox_Load` | 128 |  | `PW_ASSERT`, `PWidget_GetDynamicWidget`, `StringMgr_SetStringFromResource` | in tabella: `load_Table.2` |
| `8084a948` | `PButton_SetIcon` | 156 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `OSDMgr_AddDirtyRect` | `osd_copy_item_to_button`, `osd_set_icon_to_button`, `ui_osd_touch_lock_key_hover`, `ui_osd_touch_lock_key_move`, `ui_osd_draw_mode_icon` +20 |
| `8084a9e4` | `PBitmap_SetBMPIndex` | 260 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `OSDMgr_AddDirtyRect`, `AppMgr_SetLastError` | — |
| `8084aae8` | `PBitmap_SetFrame` | 328 | Chiama tramite puntatore | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `OSDMgr_GetBMP`, `OSDMgr_AddDirtyRect` | `osd_set_frame`, `TextToBmp`, `ui_osd_draw_page_info`, `ui_osd_draw_battery_icon`, `ui_osd_draw_card_icon` +30 |
| `8084ac30` | `PWidget_SetState` | 540 |  | `PWidget_GetWidget`, `OSDMgr_AddDirtyRect`, `PBitmap_SetFrame`, `PCustom_SetState` | `osd_set_state`, `osd_set_focus_layout`, `osd_set_check_box`, `ui_osd_touch_lock_key_hover`, `ui_osd_multi_language_test_touch_release` +64 |
| `8084ae4c` | `PLayout_SetFocusWidget` | 296 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `PWidget_GetState`, `PWidget_SetState` | — |
| `8084af74` | `PEditBox_HandleInput` | 1784 | Dati: `draw_Table.1` | `PWidget_GetDynamicWidget`, `StringMgr_GetString`, `PW_ASSERT`, `SW_strlen`, `PWidget_GetState` +9 | in tabella: `input_Table.0` |
| `8084b66c` | `PCustom_SetState` | 176 |  | `PWidget_GetWidget`, `PWidget_GetNumWidgets`, `PWidget_SetState` | `PWidget_SetState` |
| `8084b71c` | `PComboBox_HandleInput` | 924 | Dati: `draw_Table.1` | `PW_ASSERT`, `InputMgr_GetNavTarget`, `AppMgr_SendEvent`, `OSDMgr_AddDirtyRect`, `PWidget_GetState` +3 | in tabella: `input_Table.0` |
| `8084bab8` | `PCheckBox_SetCheck` | 168 |  | `PWidget_GetWidget`, `PWidget_GetState`, `PWidget_SetState` | — |
| `8084bb60` | `PCheckBox_HandleInput` | 328 |  | `PWidget_GetState`, `PW_ASSERT`, `PWidget_SetState`, `AppMgr_SendEvent`, `OSDMgr_AddDirtyRect` | in tabella: `input_Table.0` |
| `8084bca8` | `PButton_HandleInput` | 420 | Dati: `draw_Table.1` | `PW_ASSERT`, `PWidget_GetState`, `PWidget_SetState`, `AppMgr_SendEvent` | in tabella: `input_Table.0` |
| `8084be4c` | `PLayout_Realloc` | 104 |  | `DPM_MallocMemory`, `memcpy` | `PLayout_AddChild`, `PLayout_RemoveChild` |
| `8084beb4` | `PLayout_AddChild` | 224 |  | `PWidget_GetDynamicWidget`, `PLayout_Realloc` | — |
| `8084bf94` | `PLayout_RemoveChild` | 292 |  | `PWidget_GetDynamicWidget`, `PLayout_Realloc` | — |
| `8084c0b8` | `PListBox_LoadStrings` | 224 |  | `PW_ASSERT`, `PWidget_GetDynamicWidget`, `StringMgr_InitializeTable`, `StringMgr_GetStaticString`, `StringMgr_SetSubString` | `StringMgr_SetLanguage`, `PComboBox_Load`, `PListBox_Load` |
| `8084c198` | `PComboBox_Load` | 96 |  | `PW_ASSERT`, `PListBox_LoadStrings` | in tabella: `load_Table.2` |
| `8084c1f8` | `PListBox_Load` | 96 |  | `PW_ASSERT`, `PListBox_LoadStrings` | in tabella: `load_Table.2` |
| `8084c258` | `PListBox_DrawButtons` | 536 |  | `PWidget_GetState`, `SkinMgr_GetComponent`, `SkinMgr_DrawSkin` | `PListBox_Draw` |
| `8084c470` | `PListBox_Draw` | 332 |  | `PW_ASSERT`, `PWidget_CalcScreenPos`, `PWidget_GetFrameNum`, `SkinMgr_DrawSkin`, `StringMgr_GetSubStringCount` +2 | `PListBox_DrawStrings` |
| `8084c5bc` | `PListBox_DrawStrings` | 872 |  | `StringMgr_GetSubStringCount`, `SkinMgr_GetComponent`, `PWidget_GetFrameNum`, `FontMgr_GetLineHeight`, `FontMgr_DrawString` +4 | `PListBox_Draw`, `PComboBox_DrawStrings` |
| `8084c924` | `PComboBox_DrawStrings` | 808 |  | `PWidget_GetFrameNum`, `PWidget_GetState`, `SkinMgr_GetComponent`, `FontMgr_GetLineHeight`, `StringMgr_GetSubStringCount` +4 | `PComboBox_Draw` |
| `8084cc4c` | `PComboBox_Draw` | 696 |  | `PW_ASSERT`, `SkinMgr_GetComponent`, `PWidget_CalcScreenPos`, `OSDMgr_GetFrameDims`, `PWidget_GetFrameNum` +4 | `PListBox_DrawStrings` |
| `8084cf04` | `PListBox_HandleInput` | 652 | Dati: `draw_Table.1` | `PW_ASSERT`, `AppMgr_SendEvent`, `OSDMgr_AddDirtyRect`, `PWidget_GetState`, `PWidget_GetDynamicWidget` +2 | in tabella: `input_Table.0` |
| `8084d190` | `PListBox_AddString` | 168 |  | `PWidget_GetWidget`, `StringMgr_GetSubStringCount`, `StringMgr_SetSubString`, `OSDMgr_AddDirtyRect` | `PListBox_InsertString` |
| `8084d238` | `PListBox_DeleteString` | 152 |  | `PWidget_GetWidget`, `StringMgr_DeleteSubString`, `OSDMgr_AddDirtyRect` | — |
| `8084d2d0` | `PListBox_InsertString` | 364 |  | `PWidget_GetWidget`, `StringMgr_GetSubStringCount`, `PListBox_AddString`, `StringMgr_SetSubString`, `OSDMgr_AddDirtyRect` +1 | — |
| `8084d43c` | `PListBox_RemoveAll` | 164 |  | `PWidget_GetWidget`, `StringMgr_GetSubStringCount`, `StringMgr_SetSubString`, `OSDMgr_AddDirtyRect` | — |
| `8084d4e0` | `PListBox_GetString` | 156 |  | `PWidget_GetWidget`, `StringMgr_GetSubString`, `AppMgr_SetLastError` | — |
| `8084d57c` | `PListBox_SelectItem` | 300 |  | `PWidget_GetWidget`, `StringMgr_GetSubStringCount`, `PWidget_GetDynamicWidget`, `FontMgr_GetLineHeight`, `OSDMgr_AddDirtyRect` | — |
| `8084d6a8` | `PListBox_GetSelect` | 124 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | — |
| `8084d724` | `PListBox_GetNumStrings` | 136 |  | `PWidget_GetWidget`, `StringMgr_GetSubStringCount`, `AppMgr_SetLastError` | — |
| `8084d7ac` | `PProgressBar_Load` | 56 |  | `PW_ASSERT` | in tabella: `load_Table.2` |
| `8084d7e4` | `PProgressBar_Draw` | 484 |  | `PW_ASSERT`, `PWidget_GetFrameNum`, `PWidget_CalcScreenPos`, `SkinMgr_DrawSkin`, `PWidget_GetDynamicWidget` | in tabella: `draw_Table.1` |
| `8084d9c8` | `PProgressBar_GetPos` | 116 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | — |
| `8084da3c` | `PProgressBar_GetPixelPos` | 328 |  | `PWidget_GetWidget`, `AppMgr_SetLastError`, `PWidget_GetDynamicWidget` | — |
| `8084db84` | `PProgressBar_SetPos` | 172 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `OSDMgr_AddDirtyRect` | `osd_set_statusbar_position` |
| `8084dc30` | `PProgressBar_GetMaxPos` | 108 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | — |
| `8084dc9c` | `PProgressBar_SetMaxPos` | 176 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `OSDMgr_AddDirtyRect` | `osd_set_statusbar_range` |
| `8084dd4c` | `PProgressBar_GetMinPos` | 108 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | — |
| `8084ddb8` | `PProgressBar_SetMinPos` | 176 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `OSDMgr_AddDirtyRect` | — |
| `8084de68` | `PScrollBar_Load` | 56 |  | `PW_ASSERT` | in tabella: `load_Table.2` |
| `8084dea0` | `PScrollBar_Draw` | 904 |  | `PW_ASSERT`, `SkinMgr_GetComponent`, `PWidget_GetFrameNum`, `PWidget_CalcScreenPos`, `SkinMgr_DrawSkin` | in tabella: `draw_Table.1` |
| `8084e228` | `PScrollBar_HandleInput` | 896 | Dati: `draw_Table.1` | `SkinMgr_GetComponent`, `PW_ASSERT`, `PWidget_CalcScreenPos`, `PWidget_GetState`, `PWidget_GetDynamicWidget` +3 | in tabella: `input_Table.0` |
| `8084e5a8` | `PScrollBar_GetPosition` | 108 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | — |
| `8084e614` | `PScrollBar_GetRange` | 116 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | — |
| `8084e688` | `PScrollBar_GetIncrement` | 108 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `osd_set_statusbar_position` |
| `8084e6f4` | `PScrollBar_SetPosition` | 188 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `PWidget_GetFlags`, `OSDMgr_AddDirtyRect` | `osd_set_statusbar_position` |
| `8084e7b0` | `PScrollBar_SetRange` | 188 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `PWidget_GetFlags`, `OSDMgr_AddDirtyRect` | `osd_set_statusbar_range` |
| `8084e86c` | `PScrollBar_SetIncrement` | 188 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `PWidget_GetFlags`, `OSDMgr_AddDirtyRect` | `osd_set_statusbar_range` |
| `8084e928` | `PSlider_Load` | 56 |  | `PW_ASSERT` | in tabella: `load_Table.2` |
| `8084e960` | `PSlider_CalcPuckSize` | 668 |  | `SkinMgr_GetComponent`, `PWidget_CalcScreenPos` | `PSlider_Draw`, `PSlider_SetPosition` |
| `8084ebfc` | `PSlider_Draw` | 452 |  | `PWidget_GetDynamicWidget`, `PW_ASSERT`, `SkinMgr_GetComponent`, `OSDMgr_GetFrameDims`, `PWidget_CalcScreenPos` +3 | in tabella: `draw_Table.1` |
| `8084edc0` | `PSlider_SetPosition` | 316 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `PSlider_CalcPuckSize`, `OSDMgr_AddDirtyArea` | `osd_set_statusbar_position`, `PSlider_HandleInput` |
| `8084eefc` | `PSlider_HandleInput` | 604 | Dati: `draw_Table.1` | `PW_ASSERT`, `PWidget_GetState`, `AppMgr_SendEvent`, `PWidget_SetState`, `OSDMgr_AddDirtyRect` +1 | in tabella: `input_Table.0` |
| `8084f158` | `PSlider_GetPosition` | 108 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | — |
| `8084f1c4` | `PSlider_GetRange` | 108 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | — |
| `8084f230` | `PSlider_SetRange` | 188 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `PWidget_GetFlags`, `OSDMgr_AddDirtyRect` | `osd_set_statusbar_range` |
| `8084f2ec` | `PStaticText_Load` | 124 |  | `PW_ASSERT`, `StringMgr_GetStaticString`, `PWidget_SetText` | in tabella: `load_Table.2` |
| `8084f368` | `PStaticText_Draw` | 468 |  | `PW_ASSERT`, `PWidget_GetFrameNum`, `PWidget_CalcScreenPos`, `PWidget_GetText`, `FontMgr_DrawString` | in tabella: `draw_Table.1` |
| `8084f53c` | `PWidget_GetFontSize` | 124 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `osd_get_text_width`, `osd_textwidth_cal`, `PStaticText_TrimToEllipses` |
| `8084f5b8` | `PWidget_GetFontFlags` | 124 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `osd_get_text_width`, `osd_textwidth_cal`, `osd_set_text_Bold`, `osd_remove_text_Bold`, `osd_set_text_OutLine` +4 |
| `8084f634` | `PWidget_GetOrientation` | 124 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `osd_get_text_Orientation`, `osd_get_text_width`, `osd_textwidth_cal`, `PStaticText_TrimToEllipses` |
| `8084f6b0` | `PStaticText_TrimToEllipses` | 964 | Dati: `ellipses.4` | `PWidget_CalcScreenPos`, `StringMgr_GetString`, `OSDMgr_GetFrameDims`, `PWidget_GetFontSize`, `PWidget_GetFontFlags` +10 | `StringMgr_SetString` |
| `8084fa74` | `PStaticText_ShrinkHeightToFit` | 392 |  | `PWidget_CalcScreenPos`, `StringMgr_GetString`, `OSDMgr_GetFrameDims`, `FontMgr_CalcStringRect`, `PWidget_GetFlags` +2 | `StringMgr_SetString` |
| `8084fbfc` | `PToggle_Load` | 128 |  | `PW_ASSERT`, `StringMgr_GetStaticString`, `PWidget_SetText` | in tabella: `load_Table.2` |
| `8084fc7c` | `PToggle_Draw` | 784 |  | `SkinMgr_GetComponent`, `PW_ASSERT`, `PWidget_CalcScreenPos`, `PWidget_GetFrameNum`, `SkinMgr_DrawSkin` +3 | in tabella: `draw_Table.1` |
| `8084ff8c` | `PToggle_HandleInput` | 488 |  | `PWidget_GetWidget`, `PW_ASSERT`, `PWidget_GetState`, `PWidget_SetState` | in tabella: `input_Table.0` |
| `80850174` | `PToggle_IsSelected` | 40 | Breve; unica chiamata a `PWidget_GetState` | `PWidget_GetState` | — |
| `8085019c` | `PWidget_GetType` | 88 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `osd_copy_item_to_button`, `osd_set_frame`, `osd_get_item_type`, `osd_set_icon_to_button`, `PToggle_SetSelected` +3 |
| `808501f4` | `PToggle_SetSelected` | 156 |  | `PWidget_GetType`, `PWidget_GetState`, `PWidget_SetState` | — |
| `80850290` | `PGradientText_Load` | 124 |  | `PW_ASSERT`, `StringMgr_GetStaticString`, `PWidget_SetText` | in tabella: `load_Table.2` |
| `8085030c` | `PGradientText_Draw` | 352 |  | `PW_ASSERT`, `PWidget_GetFrameNum`, `PWidget_CalcScreenPos`, `PWidget_GetText`, `FontMgr_DrawString` | in tabella: `draw_Table.1` |
| `8085046c` | `PWidget_FreeWidgetList` | 332 |  | `DPM_FreeMemory`, `StringMgr_IsMultiItem`, `StringMgr_DestroyTable` | `AppMgr_Shutdown` |
| `808505b8` | `PWidget_GetSize` | 24 | Dati: `WIDGET_TYPE_SIZE.3` | — | — |
| `808505d0` | `PWidget_Load` | 240 | Dati: `load_Table.2` | `PW_ASSERT` | `PWidget_LoadChunk` |
| `808506c0` | `PWidget_HandleInput` | 248 | Dati: `input_Table.0` | `PW_ASSERT`, `PWidget_GetWidget`, `PLayout_HandleInput` | `InputMgr_KeyCommand` |
| `808507b8` | `PWidget_CalcScreenPosWithClip` | 484 |  | `PWidget_GetWidget`, `PW_ASSERT` | `OSDMgr_AddDirtyRect` |
| `8085099c` | `PWidget_LoadChunk` | 272 | Testi: `Num of widgets loaded: %d` | `PW_ASSERT`, `AppMgr_Printf`, `DPM_MallocMemory`, `memset`, `PWidget_GetWidget` +1 | `ResMgr_LoadResources` |
| `80850aac` | `PWidget_GetParent` | 88 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `osd_duplicate_item_direct`, `osd_duplicate_item`, `osd_move_item_touchDrag`, `osd_show_basic_widget`, `ExtApp_AnimationService` |
| `80850b04` | `PWidget_GetSkinIndex` | 88 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `osd_copy_item_to_button`, `osd_get_skin_index`, `ui_osd_set_skin` |
| `80850b5c` | `PWidget_SetSkinIndex` | 136 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `OSDMgr_AddDirtyRect` | `osd_copy_item_to_button`, `osd_set_skin_index`, `ui_osd_set_skin` |
| `80850be4` | `PWidget_GetPosX` | 88 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `Af_Get_AreaInfo`, `osd_get_local_pos_x`, `osd_refresh_widget_for_tv`, `OsdSwGetWidgetRect`, `ui_osd_get_calibration_button_position` +25 |
| `80850c3c` | `PWidget_GetPosY` | 88 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `Af_Get_AreaInfo`, `osd_get_local_pos_y`, `osd_refresh_widget_for_tv`, `OsdSwGetWidgetRect`, `ui_osd_get_calibration_button_position` +17 |
| `80850c94` | `PWidget_SetPos` | 220 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `OSDMgr_AddDirtyRect` | `osd_move_item`, `osd_move_item_direct`, `osd_move_item_touchDrag`, `ui_osd_show_hide_animation_setpos`, `ui_osd_page_animation_1st` +36 |
| `80850d70` | `PWidget_GetWidth` | 88 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `Af_Get_AreaInfo`, `osd_get_width`, `osd_refresh_widget_for_tv`, `osd_move_item_touchDrag`, `osd_check_item_position` +17 |
| `80850dc8` | `PWidget_SetWidth` | 236 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `PWidget_GetFlags`, `OSDMgr_AddDirtyRect` | `osd_set_item_size`, `ui_osd_level2_volume_draw`, `ui_osd_bottom_slidebar_draw_puck`, `ui_osd_playback_zoom_draw_outline`, `ui_osd_playback_zoom_draw` +7 |
| `80850eb4` | `PWidget_GetHeight` | 88 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `osd_get_height`, `osd_refresh_widget_for_tv`, `osd_move_item_touchDrag`, `osd_check_item_position`, `osd_check_item_position_nonvisble` +14 |
| `80850f0c` | `PWidget_SetHeight` | 236 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `PWidget_GetFlags`, `OSDMgr_AddDirtyRect` | `osd_set_item_size`, `ui_osd_playback_zoom_draw_outline`, `ui_osd_playback_zoom_draw`, `ExtApp_AnimationService` |
| `80850ff8` | `PWidget_SetFlags` | 160 |  | `PWidget_GetWidget`, `PWidget_GetFlags`, `OSDMgr_AddDirtyRect` | — |
| `80851098` | `PWidget_GetIndent` | 124 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `osd_get_text_width`, `osd_textwidth_cal` |
| `80851114` | `PWidget_SetIndent` | 240 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `PWidget_GetFlags`, `OSDMgr_AddDirtyRect` | `osd_set_text_property`, `ui_osd_level2_dcm_draw` |
| `80851204` | `PWidget_GetFontColor` | 160 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `osd_get_font_color` |
| `808512a4` | `PWidget_SetFontColor` | 268 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `PWidget_GetFlags`, `OSDMgr_AddDirtyRect` | `osd_set_font_color` |
| `808513b0` | `PWidget_SetFontSize` | 228 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `PWidget_GetFlags`, `OSDMgr_AddDirtyRect` | `osd_set_text_property`, `osd_debug`, `ui_osd_level2_menu_draw_preset`, `ui_osd_level2_menu_hover`, `ui_osd_draw_modechange_text` +5 |
| `80851494` | `PWidget_GetOutlineColor` | 160 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | — |
| `80851534` | `PWidget_SetOutlineColor` | 268 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `PWidget_GetFlags`, `OSDMgr_AddDirtyRect` | `osd_set_font_outline_color` |
| `80851640` | `PWidget_SetOrientation` | 236 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `PWidget_GetFlags`, `OSDMgr_AddDirtyRect` | `osd_set_text_property`, `osd_debug`, `ui_osd_level1_draw_text`, `ui_osd_level1_draw_func_desc`, `ui_osd_level2_menu_draw_preset` +7 |
| `8085172c` | `PWidget_GetFontIndex` | 124 |  | `PWidget_GetWidget`, `AppMgr_SetLastError` | `osd_get_text_width`, `osd_textwidth_cal` |
| `808517a8` | `PWidget_SetFontIndex` | 244 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `PWidget_GetFlags`, `OSDMgr_AddDirtyRect` | — |
| `8085189c` | `PWidget_SetFontFlags` | 236 |  | `PWidget_GetWidget`, `PWidget_GetDynamicWidget`, `PWidget_GetFlags`, `OSDMgr_AddDirtyRect` | `osd_set_text_Bold`, `osd_remove_text_Bold`, `osd_set_text_OutLine`, `osd_remove_text_OutLine`, `osd_set_text_ellipses` +2 |
| `80851988` | `PWidget_HitTest` | 336 |  | `PWidget_GetWidget`, `PWidget_CalcScreenPos` | `AppMgr_HitTest` |
| `80851ad8` | `sendMessage` | 128 | Dati: `mTail`, `amPool` | — | `ExtApp_ChangeUpdateInterval`, `ExtApp_FA_SetStartFrame`, `ExtApp_FA_SetEndFrame`, `ExtApp_FA_SetFramesPerSecond`, `setNumberTrips` +18 |
| `80851b58` | `ExtApp_ChangeUpdateInterval` | 64 |  | `sendMessage` | — |
| `80851b98` | `ExtApp_GetUpdateInterval` | 12 | Restituisce `nuTime` | — | — |
| `80851ba4` | `ExtApp_RegisterAniDoneCB` | 12 | Imposta `completeCB` | — | `osd_set_register_animation_complete` |
| `80851bb0` | `findInstance` | 116 | Dati: `aiInfo` | — | `ExtApp_RemoveAnimationWidget`, `ExtApp_AnimationService` |
| `80851c24` | `findWidget` | 112 |  | — | `ExtApp_RemoveAnimationWidget`, `ExtApp_AnimationService` |
| `80851c94` | `ExtApp_FA_SetStartFrame` | 148 |  | `PWidget_GetType`, `sendMessage` | `osd_set_frame_ani_property` |
| `80851d28` | `ExtApp_FA_SetEndFrame` | 148 |  | `PWidget_GetType`, `sendMessage` | `osd_set_frame_ani_property` |
| `80851dbc` | `ExtApp_FA_SetFramesPerSecond` | 156 |  | `PWidget_GetType`, `sendMessage` | `osd_set_frame_ani_property` |
| `80851e58` | `setNumberTrips` | 96 |  | `sendMessage` | `ExtApp_FA_SetNumberTrips`, `ExtApp_PA_SetNumberTrips`, `ExtApp_SA_SetNumberTrips` |
| `80851eb8` | `ExtApp_FA_SetNumberTrips` | 44 | Breve; unica chiamata a `setNumberTrips` | `setNumberTrips` | `osd_set_frame_ani_property` |
| `80851ee4` | `setTripType` | 96 |  | `sendMessage` | `ExtApp_FA_SetTripType`, `ExtApp_PA_SetTripType`, `ExtApp_SA_SetTripType` |
| `80851f44` | `ExtApp_FA_SetTripType` | 48 | Breve; unica chiamata a `setTripType` | `setTripType` | `osd_set_frame_ani_property` |
| `80851f74` | `ExtApp_PA_SetStartXY` | 56 |  | `sendMessage` | `osd_set_path_ani_property` |
| `80851fac` | `ExtApp_PA_SetEndXY` | 60 |  | `sendMessage` | `osd_set_path_ani_property` |
| `80851fe8` | `ExtApp_PA_SetNumberTrips` | 44 | Breve; unica chiamata a `setNumberTrips` | `setNumberTrips` | `osd_set_path_ani_property` |
| `80852014` | `ExtApp_PA_SetTripType` | 48 | Breve; unica chiamata a `setTripType` | `setTripType` | `osd_set_path_ani_property` |
| `80852044` | `setAnimationState` | 148 | Dati: `completeCB` | — | `ExtApp_AnimationService` |
| `808520d8` | `getAnimationState` | 84 |  | — | `ExtApp_AnimationService` |
| `8085212c` | `setTravelTime` | 128 |  | `sendMessage` | `ExtApp_PA_SetTravelTime`, `ExtApp_SA_SetTravelTime` |
| `808521ac` | `ExtApp_PA_SetTravelTime` | 44 | Breve; unica chiamata a `setTravelTime` | `setTravelTime` | `osd_set_path_ani_property` |
| `808521d8` | `startAnimation` | 116 |  | `sendMessage` | `ExtApp_PA_StartAnimation`, `ExtApp_SA_StartAnimation`, `ExtApp_MA_StartAnimation`, `ExtApp_FA_StartAnimation` |
| `8085224c` | `ExtApp_PA_StartAnimation` | 48 | Breve; unica chiamata a `startAnimation` | `startAnimation` | `osd_start_animation` |
| `8085227c` | `stopAnimation` | 116 |  | `sendMessage` | `ExtApp_PA_StopAnimation`, `ExtApp_SA_StopAnimation`, `ExtApp_MA_StopAnimation`, `ExtApp_FA_StopAnimation` |
| `808522f0` | `ExtApp_PA_StopAnimation` | 44 | Breve; unica chiamata a `stopAnimation` | `stopAnimation` | `osd_stop_animation` |
| `8085231c` | `ExtApp_SA_SetStartWH` | 56 |  | `sendMessage` | `osd_set_size_ani_property` |
| `80852354` | `ExtApp_SA_SetEndWH` | 60 |  | `sendMessage` | `osd_set_size_ani_property` |
| `80852390` | `ExtApp_SA_SetAnchorBase` | 56 |  | `sendMessage` | `osd_set_size_ani_property` |
| `808523c8` | `ExtApp_SA_SetNumberTrips` | 44 | Breve; unica chiamata a `setNumberTrips` | `setNumberTrips` | `osd_set_size_ani_property` |
| `808523f4` | `ExtApp_SA_SetTripType` | 48 | Breve; unica chiamata a `setTripType` | `setTripType` | `osd_set_size_ani_property` |
| `80852424` | `ExtApp_SA_SetTravelTime` | 44 | Breve; unica chiamata a `setTravelTime` | `setTravelTime` | `osd_set_size_ani_property` |
| `80852450` | `ExtApp_SA_StartAnimation` | 48 | Breve; unica chiamata a `startAnimation` | `startAnimation` | `osd_start_animation` |
| `80852480` | `ExtApp_SA_StopAnimation` | 44 | Breve; unica chiamata a `stopAnimation` | `stopAnimation` | `osd_stop_animation` |
| `808524ac` | `ExtApp_MA_SetStartXY` | 56 |  | `sendMessage` | `osd_set_move_ani_property` |
| `808524e4` | `ExtApp_MA_SetUpLeftXY` | 60 |  | `sendMessage` | `osd_set_move_ani_property` |
| `80852520` | `ExtApp_MA_SetLowRightXY` | 60 |  | `sendMessage` | `osd_set_move_ani_property` |
| `8085255c` | `ExtApp_MA_SetAccX` | 64 |  | `sendMessage` | `osd_set_move_ani_property` |
| `8085259c` | `ExtApp_MA_SetAccY` | 60 |  | `sendMessage` | `osd_set_move_ani_property` |
| `808525d8` | `ExtApp_MA_SetSpeedX` | 64 |  | `sendMessage` | `osd_set_move_ani_property` |
| `80852618` | `ExtApp_MA_SetSpeedY` | 64 |  | `sendMessage` | `osd_set_move_ani_property` |
| `80852658` | `ExtApp_MA_SetStopOnReverseSpeedX` | 60 |  | `sendMessage` | `osd_set_move_ani_property` |
| `80852694` | `ExtApp_MA_SetStopOnReverseSpeedY` | 60 |  | `sendMessage` | `osd_set_move_ani_property` |
| `808526d0` | `ExtApp_MA_StartAnimation` | 48 | Breve; unica chiamata a `startAnimation` | `startAnimation` | `osd_start_animation` |
| `80852700` | `ExtApp_MA_StopAnimation` | 44 | Breve; unica chiamata a `stopAnimation` | `stopAnimation` | `osd_stop_animation` |
| `8085272c` | `setStartPos` | 8 |  | — | `ExtApp_AnimationService` |
| `80852734` | `setEndPos` | 8 |  | — | `ExtApp_AnimationService` |
| `8085273c` | `setCurrentPos` | 8 |  | — | `ExtApp_AnimationService` |
| `80852744` | `adjustUpdateSpeedByIntervals` | 44 | Dati: `nuTime`, `cuTime` | — | `ExtApp_AnimationService` |
| `80852770` | `resetAnimationWidgetEntry` | 52 |  | `memset` | `ExtApp_RemoveAnimationWidget`, `ExtApp_Initialize` |
| `808527a4` | `ExtApp_RemoveAnimationWidget` | 172 |  | `findInstance`, `findWidget`, `PBitmap_SetFrame`, `resetAnimationWidgetEntry` | — |
| `80852850` | `ExtApp_Initialize` | 204 | Dati: `nuTime`, `amPool`, `aiInfo` +2 | `resetAnimationWidgetEntry` | `osd_init_animation` |
| `8085291c` | `convertSpeedOrAcc` | 120 | Dati: `nuTime` | — | `convertUserAccToUpdateAcc`, `convertUserSpeedToUpdateSpeed` |
| `80852994` | `convertUserAccToUpdateAcc` | 40 | Breve; unica chiamata a `convertSpeedOrAcc` | `convertSpeedOrAcc` | `convertPASI`, `convertSASI`, `convertFASI`, `ExtApp_AnimationService` |
| `808529bc` | `convertUserSpeedToUpdateSpeed` | 40 | Breve; unica chiamata a `convertSpeedOrAcc` | `convertSpeedOrAcc` | `convertPASI`, `convertSASI`, `convertFASI`, `ExtApp_AnimationService` |
| `808529e4` | `convertPASI` | 152 |  | `convertUserSpeedToUpdateSpeed`, `convertUserAccToUpdateAcc` | `ExtApp_AnimationService` |
| `80852a7c` | `convertSASI` | 268 |  | `convertUserSpeedToUpdateSpeed`, `convertUserAccToUpdateAcc` | `ExtApp_AnimationService` |
| `80852b88` | `calculateTraveledDistance` | 72 |  | — | `ExtApp_AnimationService` |
| `80852bd0` | `getCurrentPos` | 8 |  | — | `ExtApp_AnimationService` |
| `80852bd8` | `convertFASI` | 152 |  | `convertUserAccToUpdateAcc`, `convertUserSpeedToUpdateSpeed` | `ExtApp_AnimationService` |
| `80852c70` | `ExtApp_FA_StartAnimation` | 48 | Breve; unica chiamata a `startAnimation` | `startAnimation` | `osd_start_animation` |
| `80852ca0` | `ExtApp_FA_StopAnimation` | 44 | Breve; unica chiamata a `stopAnimation` | `stopAnimation` | `osd_stop_animation` |
| `80852ccc` | `advanceAnimation` | 116 |  | — | `ExtApp_AnimationService` |
| `80852d40` | `updateTripInfo` | 304 |  | — | `ExtApp_AnimationService` |
| `80852e70` | `adjustSpeedByAcc` | 28 |  | — | `ExtApp_AnimationService` |
| `80852e8c` | `getTraveledDistance` | 76 |  | — | `ExtApp_AnimationService` |
| `80852ed8` | `ExtApp_AnimationService` | 6264 | Dati: `re_entry.0`, `aiInfo`, `mHead` +4 | `calculateTraveledDistance`, `getAnimationState`, `adjustSpeedByAcc`, `getTraveledDistance`, `findInstance` +25 | `osd_get_animation_service` |
