# Photo playback and editing: functions, part 1 of 3

[Home](../README.md) · [Photo playback and editing](README.md) · [next](funzioni-02.md)

## Red-eye correction

2 functions, `8032c814` to `8032c848`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8032c814` | `RedEye_Fix_Init` | 52 | Data: `gOriginalImgInfo` | `ImageDisplay_GetData`, `For_UI_FD_NumFace_InImage` | `FunnyFace_GetFaceExistence` |
| `8032c848` | `RedEye_Fix_MenuHandler` | 252 | Data: `gFileInfo`, `gOriginalImgInfo`, `gPhotoEditing` | `PB_LED_ON`, `ImageDisplay_Show`, `Image_SetSize`, `ImageEdit_Resize`, `ImageDisplay_GetData` +4 | `Edit_FunnyFace_Preview`, `Edit_FunnyFace_Save` |

## File and EXIF reading

71 functions, `8032e2fc` to `8032fb28`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8032e2fc` | `Image_SetByName` | 84 |  | `strlen`, `I43_SetMemLocationPtr`, `I43_SetParamArray`, `I43_SetParam` | `ImageDisplay_ByName` |
| `8032e350` | `Image_SetByDCF` | 12 | Short; only call is to `I43_SetParam` | `I43_SetParam` | `HCE_PlaybackConstructor`, `SlideShow_Finish`, `ImageDisplay_ByName`, `VoiceMemo`, `Get_ImagePath` |
| `8032e35c` | `Image_GetFileType` | 212 | Texts: `JPG`, `TIF`, `WAV` +2 | `strchr`, `strcasecmp` | `Recycle_Update_List` |
| `8032e430` | `Image_GetRatio` | 212 |  | `Gcd` | `ViewImage_DrawSingleImage`, `modify_coordinate_by_ratio`, `ViewImage_GetCoordinate`, `Resize_Handler_Enter`, `draw_image` +5 |
| `8032e504` | `Image_FilterFileType` | 64 |  | — | `ViewImage_DrawScreen`, `PB_CopyFile`, `DPOF_ValidImage`, `protect_one`, `Restoration` +4 |
| `8032e544` | `ImageOrientationSet` | 60 | Data: `gOrientation_Tag` | `I43_SetParam` | `ViewImage_DrawSingleImage`, `draw_image`, `WavFile_Prepare`, `LoadImageBlockbuffer`, `display_image` +1 |
| `8032e580` | `Get_UVdegree` | 684 | Data: `degree_table` | — | `ColorFilter_Process` |
| `8032e82c` | `Get_MiddlePoint` | 300 |  | — | `ColorFilter_Process` |
| `8032e958` | `Exif_GetType` | 12 | Returns `exif_type` | — | `get_image_exif`, `Image_Vertical_Display` |
| `8032e964` | `Exif_SetType` | 12 | Sets `exif_type` | — | `draw_image`, `set_start_image_info` |
| `8032e970` | `Exif_GetInfo` | 28 | Data: `exif_func_handler` | — | — |
| `8032e98c` | `get_image_exif` | 124 | Data: `file_path`, `gCurrentImage` | `Exif_GetType`, `I43_GetImageEXIF`, `I43_UpdateImageEXIFByName` | `get_width`, `get_length`, `get_bitspersample`, `get_compression`, `get_photometric_interpretation` +46 |
| `8032ea08` | `get_width` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032ea50` | `get_length` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032ea98` | `get_bitspersample` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032eae0` | `get_compression` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032eb28` | `get_photometric_interpretation` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032eb70` | `get_image_description` | 76 | Data: `exif_func_handler` | `memset`, `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032ebbc` | `get_make` | 76 | Data: `exif_func_handler` | `memset`, `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032ec08` | `get_model` | 76 | Data: `exif_func_handler` | `memset`, `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032ec54` | `get_strip_offsets` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032ec9c` | `get_orientation` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032ece4` | `get_samples_per_pixel` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032ed2c` | `get_rows_per_strip` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032ed74` | `get_strip_byte_counts` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032edbc` | `get_x_resolution` | 120 | Texts: `%ld/%ld`. Data: `exif_func_handler` | `I43_SetMemLocationPtr`, `get_image_exif`, `sprintf` | in a table: `exif_func_handler` |
| `8032ee34` | `get_y_resolution` | 120 | Texts: `%ld/%ld`. Data: `exif_func_handler` | `I43_SetMemLocationPtr`, `get_image_exif`, `sprintf` | in a table: `exif_func_handler` |
| `8032eeac` | `get_resolution_unit` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032eef4` | `get_software` | 76 | Data: `exif_func_handler` | `memset`, `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032ef40` | `get_date_time` | 44 |  | `I43_SetMemLocationPtr`, `I43_GetImageDateTime` | in a table: `exif_func_handler` |
| `8032ef6c` | `get_YCbCr_positioning` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032efb4` | `get_copyright` | 48 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032efe4` | `get_exposure_time` | 172 | Texts: `%ds`, `%d/%d`. Data: `exif_func_handler` | `I43_SetMemLocationPtr`, `get_image_exif`, `sprintf` | in a table: `exif_func_handler` |
| `8032f090` | `get_fnumber` | 160 | Texts: `%d.%d`. Data: `exif_func_handler` | `I43_SetMemLocationPtr`, `get_image_exif`, `sprintf` | in a table: `exif_func_handler` |
| `8032f130` | `get_exposure_program` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f178` | `get_iso` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f1c0` | `get_exif_version` | 96 | Data: `exif_func_handler` | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f220` | `get_date_time_original` | 96 | Data: `exif_func_handler` | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f280` | `get_date_time_digitized` | 96 | Data: `exif_func_handler` | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f2e0` | `get_components_configuration` | 120 | Data: `exif_func_handler` | `I43_SetMemLocationPtr`, `get_image_exif`, `sprintf` | in a table: `exif_func_handler` |
| `8032f358` | `get_compressed_bits_per_pixel` | 100 | Texts: `%ld/%ld`. Data: `exif_func_handler` | `memset`, `I43_SetMemLocationPtr`, `get_image_exif`, `sprintf` | in a table: `exif_func_handler` |
| `8032f3bc` | `get_shutter_speed_value` | 76 | Data: `exif_func_handler` | `memset`, `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f408` | `get_aperture_value` | 76 | Data: `exif_func_handler` | `memset`, `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f454` | `get_exposure_bias_value` | 76 | Data: `exif_func_handler` | `memset`, `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f4a0` | `get_max_aperture_value` | 76 | Data: `exif_func_handler` | `memset`, `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f4ec` | `get_metering_mode` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f534` | `get_light_source` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f57c` | `get_flash` | 76 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f5c8` | `get_maker_note` | 8 | Empty: does nothing | — | in a table: `exif_func_handler` |
| `8032f5d0` | `get_flash_pix_version` | 8 | Empty: does nothing | — | in a table: `exif_func_handler` |
| `8032f5d8` | `get_color_space` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f620` | `get_pixel_x_dimention` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f668` | `get_pixel_y_dimention` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f6b0` | `get_related_sound_file` | 48 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f6e0` | `get_exposure_index` | 48 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f710` | `get_sensing_method` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f758` | `get_file_source` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f7a0` | `get_scene_type` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f7e8` | `get_contrast` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f830` | `get_saturation` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f878` | `get_sharpness` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f8c0` | `get_exposure_mode` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f908` | `get_white_balance` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032f950` | `get_digital_zoom_ratio` | 120 | Texts: `%ld/%ld`. Data: `exif_func_handler` | `I43_SetMemLocationPtr`, `get_image_exif`, `sprintf` | in a table: `exif_func_handler` |
| `8032f9c8` | `get_focal_length_35mm` | 72 |  | `I43_SetMemLocationPtr`, `get_image_exif` | in a table: `exif_func_handler` |
| `8032fa10` | `get_focal_length` | 120 | Texts: `%ld.%ld`. Data: `exif_func_handler` | `I43_SetMemLocationPtr`, `get_image_exif`, `sprintf` | in a table: `exif_func_handler` |
| `8032fa88` | `Category_GetStatus` | 12 | Returns `category` | — | `Category_Process`, `Category_OSDMenu`, `DCM_InsertFile`, `osd_dcm_processkey_thread`, `osd_show_DCM` +20 |
| `8032fa94` | `Category_GetOSDStatus` | 12 | Returns `category_osd` | — | `osd_dcm_processkey_thread`, `HCE_OnViewImageProcessKeys` |
| `8032faa0` | `Category_SetStatus` | 12 | Sets `category` | — | `Category_Process`, `ImageDelete_Single_Yes`, `ImageDelete_Multiple_Yes`, `Thumb_Delete_ThumbOn` |
| `8032faac` | `Category_GetListInfo` | 124 | Data: `gCluster_list` | `dcm_cluster_count`, `dcm_current_record`, `dcm_cluster_index`, `dcm_cluster_get` | `Category_GetTotalListInfo` |
| `8032fb28` | `Category_GetTotalListInfo` | 60 |  | `dcm_select_list`, `Category_GetListInfo` | — |

## Hce/Playback/Touch/Dcm/Category.c

1 function, `8032fb64` to `8032fb64`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8032fb64` | `Category_Process` | 440 | Texts: `Category_Process`. Data: `temp_category`, `gCurrentImage`, `g_pCatLikelihood0` | `Category_GetStatus`, `Category_SetStatus`, `PB_SetDisplayMode`, `dcm_select_list`, `dcm_move_to_index` +10 | `Category_ReClustering`, `Category_Processkey` |

## Between Hce/Playback/Touch/Dcm/Category.c and Hce/Playback/Touch/Dcm/ViewImage.c

59 functions, `8032fd1c` to `80331308`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8032fd1c` | `Category_ReClustering` | 12 | Short; only call is to `Category_Process`. Data: `temp_category` | `Category_Process` | in a table: `PBProcessHandlerFunction` |
| `8032fd28` | `Category_OSDFocus` | 52 | Data: `temp_category` | `OSDUpdate` | `Category_OSDMenu`, `Category_Processkey` |
| `8032fd5c` | `Category_OSDMenu` | 72 | Data: `category_osd`, `temp_category` | `Category_GetStatus`, `Category_OSDFocus` | `Category_Processkey`, `osd_dcm_processkey_thread` |
| `8032fda4` | `Category_Processkey` | 80 | Calls through a pointer | `Category_Process`, `Category_OSDFocus`, `Category_OSDMenu` | `osd_dcm_processkey_thread` |
| `8032fdf4` | `DCM_ProcessKey` | 8 | Short; only call is to `osd_dcm_processkey_thread` | `osd_dcm_processkey_thread` | `DCM_Create`, `DCM_Init`, `shift_image`, `HCE_OnViewImageProcessKeys`, `HCE_ViewImageConstructor` +1 |
| `8032fdfc` | `DCM_DrawOSD` | 88 | Data: `gDCM`, `is_dcm_osd_on` | `osd_show_DCM`, `dcm_osd_off` | `Category_Process`, `HCE_ViewImageDestructor`, `ViewImage_TouchGroup`, `ViewImage_ShiftImage`, `shift_image` +3 |
| `8032fe54` | `DCM_GetIndex` | 124 |  | `dcm_current_index`, `dcm_cluster_current_info`, `get_prev_index`, `get_next_index` | `ViewImage_DrawScreen`, `ViewImage_Modify`, `ViewImage_UpdateModify`, `ViewImage_CheckOSDView`, `ViewImage_Get_CurImageInfo` |
| `8032fed0` | `Get_DCMImage` | 96 | Data: `gDCM`, `gCurrentImage` | `dcm_current_index` | `AVI_Control_LR`, `control_LR_image` |
| `8032ff30` | `DCM_Update_Record` | 124 | Data: `update_ready` | `dcm_insert_record`, `dcm_update_record`, `dcm_delete_record` | `DCM_InsertFile`, `ImageEdit_Save`, `delete_single`, `Delete_AllImage`, `FAVORITE_UpdateExifInfo` |
| `8032ffac` | `DCM_Update_Ready` | 144 | Data: `gDCM`, `update_ready` | `dcm_end_db_update`, `dcm_start_db_update` | `DCM_InsertFile`, `ImageEdit_Save`, `Delete_Finish`, `Delete_AllImage`, `Delete_OneImage` +4 |
| `8033003c` | `DCM_GetOsdStatus` | 12 | Returns `is_dcm_osd_on` | — | — |
| `80330048` | `DCM_InsertFile` | 260 | Data: `gDCM` | `DCM_Update_Ready`, `I43_SetCurrentImage`, `I43_GetDCFInfo`, `Category_GetStatus`, `DCM_Update_Record` | `CopyToCard`, `Restoration` |
| `8033014c` | `DCM_Color_Extract` | 84 | Data: `color_score`, `color_id` | `I43_GetDramImgParams`, `dcm_extract_color` | `ImageEdit_Save` |
| `803301a0` | `DCM_DeleteFolder` | 64 | Texts: `i:\DATABASE\ACE.LOG`, `i:\DATABASE\ACE.DAT`, `i:\DATABASE`. Data: `gDCM` | `DirectFsDelete` | `FromWhereToPB` |
| `803301e0` | `DCM_Destroy` | 116 | Data: `gDCM`, `is_dcm_osd_on` | `dcm_off` | `DCM_Release`, `Menu_Copy`, `start_delete`, `SetRecycleBin`, `Menu_Restoration` +4 |
| `80330254` | `DCM_Create` | 160 | Data: `gDCM`, `gCurrentImage` | `GetTotalPicNum`, `PB_LED_ON`, `dcm_move_to_index`, `dcm_on`, `DCM_ProcessKey` +1 | `ImageDelete_Multiple_Yes`, `Thumb_Delete_ThumbOn` |
| `803302f4` | `DCM_Control_Error` | 268 | Data: `gDCM`, `uwFromWhereToPB`, `tv_msg_param_flag` +1 | `SetIsModeChangeDone`, `SetIsGoThroughIdle`, `OsThreadSleepMS`, `HCE_SetVirtualHCEMode`, `HMQ_PutMessage` +1 | `HCE_ViewImageConstructor` |
| `80330400` | `DCM_Release` | 8 | Short; only call is to `DCM_Destroy` | `DCM_Destroy` | — |
| `80330408` | `DCM_GetNthMoveStep` | 148 |  | `dcm_current_record`, `dcm_cluster_index`, `dcm_jump_record_next` | `ViewImage_TouchGroup` |
| `8033049c` | `DCM_CheckDB` | 120 |  | `DirectFsFileOpen`, `DirectFsFileClose` | `IsCardAvailable` |
| `80330514` | `dcm_check_thread` | 260 | Data: `dcm_error_type`, `tv_msg_param_flag` | `HostGetMessage`, `SetIsSoundFinished`, `dcm_set_sync_state` | via pointer: `DCM_Init` |
| `80330618` | `DCM_Init` | 396 | Texts: `DCM Check Thread`. Data: `gCurrentImage`, `gDCM`, `is_dcm_osd_on` +2 | `DCM_ProcessKey`, `dcm_move_to_index`, `OsThreadCreateEx`, `dcm_on`, `_tx_thread_terminate` +1 | `HCE_ViewImageConstructor` |
| `803307a4` | `dcm_osd_on` | 8 | Short; only call is to `osd_show_DCM` | `osd_show_DCM` | `DCM_View` |
| `803307ac` | `dcm_osd_off` | 8 | Empty: does nothing | — | `DCM_DrawOSD` |
| `803307b4` | `DCM_View` | 76 | Data: `is_dcm_osd_on` | `dcm_osd_on` | `osd_dcm_processkey_thread` |
| `80330800` | `get_next_index` | 36 |  | `dcm_set_next_record`, `dcm_current_index` | `DCM_GetIndex` |
| `80330824` | `get_prev_index` | 36 |  | `dcm_set_prev_record`, `dcm_current_index` | `DCM_GetIndex` |
| `80330848` | `osd_dcm_processkey_thread` | 1020 | Data: `is_dcm_osd_on`, `Edit_FunnyFace_Save`, `selected_dcm_group` | `ViewImage_GetStatus`, `Hce_ButtonEnable`, `Category_GetOSDStatus`, `ViewImage_SetMode`, `UI_Draw_DCM_Bar` +22 | `DCM_ProcessKey` |
| `80330c44` | `osd_hide_DCM` | 8 | Empty: does nothing | — | — |
| `80330c4c` | `osd_show_DCM` | 84 | Data: `is_dcm_osd_on` | `UI_Show_DCM_Bar`, `Category_GetStatus`, `dcm_select_list` | `DCM_DrawOSD`, `dcm_osd_on`, `osd_dcm_processkey_thread`, `ViewImage_OSD_OnOff` |
| `80330ca0` | `ViewImage_SetStatus` | 12 | Sets `view_image` | — | `ViewImage_InitMode`, `ViewImage_SetMode`, `HCE_ViewImageDestructor`, `HCE_PlaybackConstructor`, `Menu_ViewImage` |
| `80330cac` | `get_normalindex` | 12 |  | — | `ViewImage_InitMode`, `ViewImage_SetMode` |
| `80330cb8` | `ViewImage_PerPage` | 12 | Returns `images_per_page` | — | `get_highlight`, `calc_position`, `ViewImage_InitMode`, `ViewImage_DrawScreen`, `ViewImage_SetMode` +3 |
| `80330cc4` | `ViewImage_GetStatus` | 12 | Returns `view_image` | — | `Category_Process`, `osd_dcm_processkey_thread`, `get_highlight`, `FR_DCM_draw_bar`, `ViewImage_DrawSingleImage` +15 |
| `80330cd0` | `get_highlight` | 80 | Data: `cur_index` | `ViewImage_GetStatus`, `ViewImage_PerPage` | `calc_position`, `ViewImage_InitMode`, `ViewImage_SetMode`, `ViewImage_ShiftImage` |
| `80330d20` | `ViewImage_FirstIndex` | 12 | Returns `first_index_page` | — | `move_image` |
| `80330d2c` | `ViewImage_PerLine` | 12 | Returns `thumb_layout` | — | `osd_dcm_processkey_thread`, `calc_position` |
| `80330d38` | `ViewImage_GetCurPosition` | 12 | Returns `cur_position` | — | `ViewImage_MenuStatusHandler`, `ViewImage_Modify`, `ViewImage_UpdateModify` |
| `80330d44` | `ViewImage_GetCurIndex` | 12 | Returns `cur_index` | — | `osd_dcm_processkey_thread`, `ViewImage_Get_CurImageInfo`, `ViewImage_ShiftImage` |
| `80330d50` | `ViewImage_GetFirstIndexPage` | 12 | Returns `first_index_page` | — | — |
| `80330d5c` | `ViewImage_GetTotalPicNum` | 12 | Returns `total_num` | — | `ViewImage_EraseCheckPage`, `ViewImage_DrawCheckPage` |
| `80330d68` | `ViewImage_GetTotalPage` | 12 | Returns `total_page` | — | `calc_position`, `ViewImage_EraseCheckPage`, `ViewImage_DrawCheckPage`, `ViewImage_NextPage`, `ViewImage_PrevPage` +1 |
| `80330d74` | `ViewImage_GetCurPage` | 12 | Returns `cur_page` | — | `ViewImage_EraseCheckPage`, `ViewImage_DrawCheckPage`, `Get_Thumb_CurPage` |
| `80330d80` | `ViewImage_GetMaxImage` | 12 | Returns `max_image_per_page` | — | `ViewImage_Get_Next_Page_Index`, `FR_DCM_draw_bar`, `ViewImage_DrawScreen`, `ViewImage_SetThumbnailData_with_DCFindex`, `ViewImage_GetThumbnail_index` +5 |
| `80330d8c` | `ViewImage_Get_Next_Page_Index` | 44 | Short; only call is to `ViewImage_GetMaxImage`. Data: `cur_position` | `ViewImage_GetMaxImage` | `osd_dcm_processkey_thread` |
| `80330db8` | `ViewImage_Get_Prev_Page_Index` | 20 | Data: `cur_position` | — | `osd_dcm_processkey_thread` |
| `80330dcc` | `ViewImage_Set_Page_Index` | 16 | Data: `cur_index` | — | `ViewImage_ShiftImage`, `ViewImage_NextPage`, `ViewImage_PrevPage` |
| `80330ddc` | `ViewImage_Set_CurPosition` | 12 | Sets `cur_position` | — | `ViewImage_ShiftImage` |
| `80330de8` | `ViewImage_Get_TotalNum` | 72 |  | `Category_GetStatus`, `GetTotalPicNum`, `FR_DCM_GetTotolFRImageNum` | `ViewImage_InitMode`, `ViewImage_SetMode` |
| `80330e30` | `ViewImage_Get_CurImage` | 100 | Data: `gCurrentImage` | `Category_GetStatus`, `dcm_current_record`, `FR_DCM_GetFRImageNum` | `ViewImage_InitMode`, `ViewImage_SetMode` |
| `80330e94` | `get_dcmindex` | 12 |  | — | `osd_dcm_processkey_thread`, `ViewImage_MoveIndex`, `ViewImage_DrawScreen`, `move_image`, `ViewImage_Get_CurImageInfo` +1 |
| `80330ea0` | `calc_position` | 512 | Data: `total_num`, `cur_index`, `thumb_layout` +5 | `ViewImage_PerPage`, `GetSysHDMIOutStatus`, `get_highlight`, `ViewImage_GetTotalPage`, `ViewImage_PerLine` | `ViewImage_MoveIndex`, `ViewImage_InitMode`, `move_image`, `ViewImage_SetMode` |
| `803310a0` | `ViewImage_MoveIndex` | 44 | Data: `cur_index` | `calc_position`, `get_dcmindex`, `dcm_move_to_record` | — |
| `803310cc` | `ViewImage_InitMode` | 184 | Data: `total_num`, `cur_index`, `cur_position` +2 | `ViewImage_SetStatus`, `ViewImage_SetLayout`, `ViewImage_Get_TotalNum`, `ViewImage_Get_CurImage`, `get_normalindex` +3 | — |
| `80331184` | `draw_black_image` | 116 |  | `I43_SetGDA`, `I43_DrawShape` | `DCM_draw_bar_black`, `ViewImage_DrawScreen` |
| `803311f8` | `FR_DCM_get_face_layout` | 68 | Data: `gFRDCMLayout` | — | `DCM_draw_bar_black`, `FR_DCM_draw_bar` |
| `8033123c` | `DCM_draw_bar_black` | 156 | Data: `gFRDCMLayout` | `FR_DCM_get_face_layout`, `draw_black_image` | — |
| `803312d8` | `FR_DCM_GetBarConf` | 48 | Data: `DCM_bar_conf` | — | `OSD_Get_Data_DCM_FR` |
| `80331308` | `FR_DCM_ShowConf` | 24 | Data: `gFRDCMLayout` | — | — |

## Hce/Playback/Touch/Dcm/ViewImage.c

1 function, `80331320` to `80331320`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80331320` | `FR_DCM_draw_bar` | 1116 | Data: `gPBMenuStatus`, `FRDCM_default_layout`, `gFRDCMLayout` +5 | `I43_SetParam`, `DirectPoolAllocEx`, `FR_DCM_GetRecordNum_withImageIndex`, `ViewImage_GetMaxImage`, `FR_DCM_GetTotolFRRecordNum` +9 | `ViewImage_DrawScreen` |

## Between Hce/Playback/Touch/Dcm/ViewImage.c and Hce/Playback/Touch/Dcm/ViewImage\_Thumb.c

35 functions, `8033177c` to `8033342c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8033177c` | `ViewImage_DrawSingleImage` | 808 | Texts: `B:\Jpeg\ERROR.JPG`. Data: `gOrientation_Tag` | `I43_GetImageAttributes`, `I43_SetParam`, `GetImageOrientation`, `ImageOrientationSet`, `ViewImage_GetStatus` +3 | `ViewImage_DrawScreen` |
| `80331aa4` | `ViewImage_DrawScreen` | 1032 | Texts: `B:\Jpeg\VRECTHUM.JPG`, `B:\jpeg\VPLAY.JPG`. Data: `thumb_layout`, `first_index_page`, `thumb_image` +2 | `draw_black_image`, `ViewImage_GetMaxImage`, `get_dcmindex`, `dcm_move_to_record`, `dcm_current_index` +21 | `move_image`, `ViewImage_SetMode`, `ThumbDelete_PushBack` |
| `80331eac` | `move_image` | 172 | Data: `cur_index` | `ViewImage_FirstIndex`, `calc_position`, `get_dcmindex`, `dcm_move_to_record`, `ViewImage_DrawScreen` +3 | `ViewImage_ShiftPrev`, `ViewImage_ShiftNext` |
| `80331f58` | `ViewImage_ShiftPrev` | 328 |  | `Exception_PB_Sound`, `move_image`, `UI_Get_PB_State`, `Check_PB_OneImage`, `HapticSound_Play` | `osd_dcm_processkey_thread`, `ViewImage_TouchGroup` |
| `803320a0` | `ViewImage_ShiftNext` | 328 |  | `Exception_PB_Sound`, `move_image`, `UI_Get_PB_State`, `Check_PB_OneImage`, `HapticSound_Play` | `osd_dcm_processkey_thread`, `ViewImage_TouchGroup` |
| `803321e8` | `ViewImage_SetMode` | 236 | Data: `total_num`, `cur_index`, `cur_position` +2 | `ViewImage_SetStatus`, `ViewImage_SetLayout`, `ViewImage_Get_TotalNum`, `ViewImage_Get_CurImage`, `get_normalindex` +6 | `Category_Process`, `osd_dcm_processkey_thread`, `ViewImage_ChangeMode`, `HCE_ViewImageConstructor`, `ImageDelete_Multiple_Yes` +1 |
| `803322d4` | `ViewImage_InitThumbnailData_Zero` | 40 | Data: `gThumbnail` | — | `ViewImage_DrawScreen` |
| `803322fc` | `ViewImage_InitThumbnailData` | 308 | Data: `gThumbnail` | `MakerNote_Get_EXIF` | `ViewImage_DrawScreen` |
| `80332430` | `ViewImage_SetThumbnailData_Check` | 76 | Data: `gThumbnail` | — | `ViewImage_EraseCheckPage`, `ViewImage_DrawCheckPage`, `Delete_All_Clear`, `ThumbDelete_PushBack`, `SlideSelect_Direct_Check_Set` |
| `8033247c` | `ViewImage_SetThumbnailData_Protect` | 76 | Data: `gThumbnail` | — | `ViewImage_DrawCheckPage` |
| `803324c8` | `ViewImage_SetThumbnailData_DPOF` | 76 | Data: `gThumbnail` | — | `ViewImage_DrawCheckPage`, `set_all_dpof_icon` |
| `80332514` | `ViewImage_SetThumbnailData_with_DCFindex` | 472 | Data: `gThumbnail` | `ViewImage_GetMaxImage` | `Delete_OSD_View`, `Delete_All_Select`, `set_value`, `Protect_SetValue`, `SlideSelect_CheckValidImg` |
| `803326ec` | `ViewImage_GetThumbnail_index` | 136 | Data: `gThumbnail` | `ViewImage_GetMaxImage` | `ViewImage_MenuStatusHandler` |
| `80332774` | `ViewImage_ShowThumbnailData` | 52 |  | `ViewImage_GetMaxImage` | `ViewImage_DrawScreen` |
| `803327a8` | `ViewImage_EraseCheckPage` | 216 |  | `ViewImage_PerPage`, `ViewImage_GetTotalPage`, `ViewImage_GetCurPage`, `ViewImage_SetThumbnailData_Check`, `ViewImage_GetTotalPicNum` | `ViewImage_Menu_Handler`, `ViewImage_MenuStatusHandler`, `SlideSelect_Check_AllClear` |
| `80332880` | `ViewImage_DrawCheckPage` | 668 | Data: `gViewImageOrgData`, `gPBMenuStatus` | `ViewImage_PerPage`, `ViewImage_GetTotalPage`, `ViewImage_GetCurPage`, `ViewImage_SetThumbnailData_Check`, `Delete_QueryArray` +6 | `move_image`, `ViewImage_MenuStatusHandler`, `SlideSelect_Check_All` |
| `80332b1c` | `ViewImage_MenuStatus` | 60 | Data: `gPBMenuStatus` | — | `move_image`, `ViewImage_MenuStatusHandler`, `HCE_OnViewImageProcessKeys`, `HCE_ViewImageConstructor` |
| `80332b58` | `ViewImage_ExtractDpofInfo` | 56 | Data: `gFileDef` | `DPOF_GetInfo` | `ViewImage_DrawScreen` |
| `80332b90` | `ViewImage_CopyInfo` | 104 | Data: `thumb_image`, `gViewImageOrgData` | — | `ViewImage_DrawScreen` |
| `80332bf8` | `ViewImage_OSD_OnOff` | 160 | Data: `is_dcm_osd_on` | `osd_show_DCM`, `OSDUpdate` | — |
| `80332c98` | `ViewImage_Getinfo` | 116 | Data: `gCurrentImage`, `gFileDef`, `gFileInfo` +1 | `I43_SetCurrentImage`, `PB_SetFileAttr`, `DPOF_GetInfo` | `Category_Process`, `ViewImage_Get_CurImageInfo` |
| `80332d0c` | `ViewImage_Menu_Handler` | 128 | Data: `gPBMenuStatus` | `ViewImage_EraseCheckPage`, `I43_SetMode`, `HCE_WaitForCoachMode`, `PB_LED_ON`, `PB_LED_OFF` +2 | `HCE_OnViewImageProcessKeys` |
| `80332d8c` | `ViewImage_MenuStatusHandler` | 384 | Data: `gPBMenuStatus`, `gSelectPopUp`, `gPb_state` +3 | `ViewImage_GetCurPosition`, `ViewImage_MenuStatus`, `DPOF_Create`, `ViewImage_DrawCheckPage`, `DPOF_GetStatus` +7 | `HCE_ViewImageConstructor` |
| `80332f0c` | `ViewImage_Modify` | 588 | Data: `gPBMenuStatus`, `gFileDef`, `gViewImageData` +2 | `ViewImage_GetCurPosition`, `DCM_GetIndex` | — |
| `80333158` | `ViewImage_CtrlDPOFSelect` | 100 | Data: `gPb_temp` | `Get_DPOF_Max`, `CtrlMenuOptionTemp` | — |
| `803331bc` | `ViewImage_UpdateModify` | 140 | Data: `gPBMenuStatus`, `gPb_temp` | `ViewImage_GetCurPosition`, `DCM_GetIndex`, `DPOF_GetStatus`, `Protect_GetStatus` | — |
| `80333248` | `ViewImage_CheckOSDView` | 144 | Data: `gPBMenuStatus`, `gPb_temp` | `DCM_GetIndex`, `Protect_SetValue` | — |
| `803332d8` | `get_org_data` | 92 | Data: `gPBMenuStatus`, `gViewImageOrgData` | — | `DPOF_GetStatus`, `Protect_GetStatus` |
| `80333334` | `HCE_ViewImageInit` | 8 | Empty: does nothing | — | in a table: `asHCEModes` |
| `8033333c` | `ViewImage_SetDCMTimer` | 8 | Empty: does nothing | — | `ui_pb_popup_delete`, `ui_pb_popup_category`, `UI_PB_DCM_Gesture`, `UI_PB_DCM_Main_Handler` |
| `80333344` | `HCE_ViewImageDestructor` | 72 | Data: `gDCM`, `group_long_key` | `PB_SetDisplayMode`, `I43_SetParam`, `DCM_DrawOSD`, `ViewImage_SetStatus`, `Prepare_Mode_Change` | in a table: `asHCEModes` |
| `8033338c` | `HCE_OnViewImageSecondaryKeys` | 8 | Empty: does nothing | — | in a table: `psViewImageSecLoop` |
| `80333394` | `ViewImage_Touch` | 52 | Data: `gThumbnail`, `gCurrentImage`, `uwFromWhereToPB` | `HCE_SetVirtualHCEMode` | in a table: `PBProcessHandlerFunction` |
| `803333c8` | `ViewImage_Get_CurImageInfo` | 100 | Data: `gCurrentImage` | `Category_GetStatus`, `DCM_GetIndex`, `ViewImage_Getinfo`, `ViewImage_GetCurIndex`, `get_dcmindex` +1 | `ViewImage_TouchGroup`, `ViewImage_ShiftImage`, `shift_image`, `HCE_ViewImageConstructor` |
| `8033342c` | `ViewImage_TouchGroup` | 116 |  | `DCM_GetNthMoveStep`, `ViewImage_ShiftNext`, `ViewImage_Get_CurImageInfo`, `DCM_DrawOSD`, `UI_PB_Push_Handler` +1 | in a table: `PBProcessHandlerFunction` |

## Hce/Playback/Touch/Dcm/ViewImage\_Thumb.c

13 functions, `803334a0` to `8033389c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `803334a0` | `ViewImage_ShiftImage` | 128 | Texts: `ViewImage_ShiftImage` | `ViewImage_Set_Page_Index`, `get_highlight`, `ViewImage_Set_CurPosition`, `Category_GetStatus`, `ViewImage_GetCurIndex` +5 | — |
| `80333520` | `ViewImage_ChangeMode` | 112 |  | `ViewImage_GetStatus`, `ViewImage_SetMode`, `UI_Draw_DCM_Bar` | `Dcm_9_Handler`, `Dcm_16_Handler` |
| `80333590` | `shift_image` | 104 | Data: `group_long_key` | `TSP_ThreadPause`, `TSP_ThreadResume`, `DCM_ProcessKey`, `ViewImage_Get_CurImageInfo`, `DCM_DrawOSD` +1 | `ViewImage_SelectGroup`, `ViewImage_NextGroup`, `ViewImage_PrevGroup`, `ViewImage_NextImage`, `ViewImage_PrevImage` +4 |
| `803335f8` | `ViewImage_SelectGroup` | 120 | Data: `DCM_bar_FR_record`, `selected_dcm_group` | `Category_GetStatus`, `FR_DCM_GetTotolFRRecordNum`, `shift_image` | in a table: `PBProcessHandlerFunction` |
| `80333670` | `ViewImage_NextGroup` | 52 | Texts: `ViewImage_NextGroup` | `shift_image`, `_os_thread_sleep` | in a table: `PBProcessHandlerFunction` |
| `803336a4` | `ViewImage_PrevGroup` | 52 | Texts: `ViewImage_PrevGroup` | `shift_image`, `_os_thread_sleep` | in a table: `PBProcessHandlerFunction` |
| `803336d8` | `ViewImage_NextImage` | 8 | Short; only call is to `shift_image` | `shift_image` | in a table: `PBProcessHandlerFunction` |
| `803336e0` | `ViewImage_PrevImage` | 8 | Short; only call is to `shift_image` | `shift_image` | in a table: `PBProcessHandlerFunction` |
| `803336e8` | `ViewImage_NextPage` | 148 |  | `ViewImage_GetTotalPage`, `GetSysHDMIOutStatus`, `PB_LED_ON`, `shift_image`, `PB_LED_OFF` +1 | in a table: `PBProcessHandlerFunction` |
| `8033377c` | `ViewImage_PrevPage` | 148 |  | `ViewImage_GetTotalPage`, `GetSysHDMIOutStatus`, `PB_LED_ON`, `shift_image`, `PB_LED_OFF` +1 | in a table: `PBProcessHandlerFunction` |
| `80333810` | `viewbutton_return` | 8 | Empty: does nothing | — | — |
| `80333818` | `speed_search` | 132 |  | `ViewImage_GetStatus`, `shift_image`, `Check_LongKey` | `HCE_OnViewImageProcessKeys` |
| `8033389c` | `HCE_OnViewImageProcessKeys` | 1340 | Texts: `viewbutton_tele`. Data: `sActionButtons`, `sCurrButtons`, `gPBMenuStatus` +5 | `Category_GetOSDStatus`, `shift_image`, `ViewImage_GetStatus`, `PB_SetDisplayMode`, `PB_LED_ON` +19 | in a table: `psViewImagePrimLoop` |

## Between Hce/Playback/Touch/Dcm/ViewImage\_Thumb.c and Hce/Playback/Touch/ImageAdjust/Addnoise.c

67 functions, `80333dd8` to `80337918`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80333dd8` | `HCE_ViewImageConstructor` | 352 | Data: `gCurrentImage`, `dcm_err_msg`, `gPBMenuStatus` | `ViewImage_MenuStatus`, `PB_LED_ON`, `DCM_Init`, `PB_SetDisplayMode`, `UI_FadeErrorMsg` +9 | in a table: `asHCEModes` |
| `80333f38` | `ViewImage_SetScreen` | 104 | Data: `thumb_layout` | `SetIDLEMode`, `OsThreadSleepMS`, `I43_SetParam`, `I43_SetMode`, `HCE_WaitForCoachMode` | `ViewImage_SetMode` |
| `80333fa0` | `config_layout` | 668 | Data: `thumb_layout`, `gViewImage_Width`, `gViewImage_Height` +1 | `IsTVConnected`, `GetDrawSize`, `ViewImage_GetStatus`, `ConfigGet` | `ViewImage_SetLayout` |
| `8033423c` | `ViewImage_SetLayout` | 232 | Data: `config_10image`, `config_16image_tv`, `config_5image` +4 | `config_layout`, `IsTVConnected` | `ViewImage_InitMode`, `ViewImage_SetMode` |
| `80334324` | `modify_coordinate_by_ratio` | 580 | Data: `gCurrentImage`, `thumb_layout` | `I43_SetCurrentImage`, `I43_GetImageAttributes`, `Image_GetRatio`, `Image_CheckRatio`, `IsTVConnected` +4 | `ViewImage_GetCoordinate` |
| `80334568` | `ViewImage_GetCoordinate` | 808 |  | `ViewImage_GetStatus`, `I43_GetImageAttributes`, `Image_GetRatio`, `IsTVConnected`, `modify_coordinate_by_ratio` +5 | `ViewImage_DrawScreen` |
| `80334890` | `ImageEdit_Command` | 136 |  | `I43_EditImage`, `HCE_WaitForMsg` | `ImageEdit_ACB`, `ImageEdit_Close`, `ImageEdit_Open`, `ImageEdit_Process`, `ImageEdit_Show` +7 |
| `80334918` | `ImageEdit_ACB` | 44 | Short; only call is to `ImageEdit_Command` | `ImageEdit_Command` | — |
| `80334944` | `ImageEdit_Close` | 44 | Short; only call is to `ImageEdit_Command` | `ImageEdit_Command` | — |
| `80334970` | `ImageEdit_Open` | 44 | Short; only call is to `ImageEdit_Command` | `ImageEdit_Command` | — |
| `8033499c` | `ImageEdit_Process` | 44 | Short; only call is to `ImageEdit_Command` | `ImageEdit_Command` | `ACB_MenuHandler`, `ImageAdjust_Contrast_Playback`, `ImageAdjust_Color`, `ImageAdjust_Saturation_Playback`, `ImageAdjust_Brightness` +2 |
| `803349c8` | `ImageEdit_Show` | 44 | Short; only call is to `ImageEdit_Command` | `ImageEdit_Command` | `RedEye_Fix_MenuHandler`, `ColorFilter_Handler`, `FR_FUN_Init`, `FR_FUN_SNOW_TIMER`, `FR_FUN_MenuHandler` +15 |
| `803349f4` | `ImageEdit_PhotoFrame` | 44 | Short; only call is to `ImageEdit_Command` | `ImageEdit_Command` | — |
| `80334a20` | `ImageEdit_Flip` | 52 |  | `ImageEdit_Command` | `Image_Rotate` |
| `80334a54` | `ImageEdit_Rotate` | 48 | Short; only call is to `ImageEdit_Command` | `ImageEdit_Command` | `Image_Rotate`, `ImageDzoom_Trimming` |
| `80334a84` | `ImageEdit_Resize` | 92 |  | `Image_Vertical_Display`, `ImageEdit_Command` | `RedEye_Fix_MenuHandler`, `Resize_ChangeForTransfer`, `Resize_Handler_Enter`, `FR_FUN_preview`, `FR_FUN_SNOW_preview` +5 |
| `80334ae0` | `ImageEdit_Crop` | 60 |  | `ImageEdit_Command` | `ImageDzoom_Trimming` |
| `80334b1c` | `set_screennail` | 172 | Data: `gFileInfo`, `screennail_size` | `CheckSmallImage`, `SetNail` | `ImageEdit_Resource`, `ImageEdit_Save` |
| `80334bc8` | `ImageEdit_Resource` | 84 |  | `set_screennail`, `ImageEdit_Command` | `Resize_Handler_Enter` |
| `80334c1c` | `ImageEdit_Save` | 1084 | Texts: `%04d:%02d:%02d %02d:%02d:%02d`. Data: `gDCM`, `date_time`, `gCurrentImage` | `DCM_Color_Extract`, `set_screennail`, `I43_SetMemLocationPtr`, `I43_SetImageEXIF`, `I43_SetCompressionRatio` +14 | `Resize_ChangeForTransfer`, `Resize_Handler_Enter`, `ImageDzoom_Trimming`, `capture_frame`, `Change_Image` +4 |
| `80335058` | `Resize_Menu_Disable` | 148 | Data: `gFileInfo`, `resize_menu_num`, `resize_image` +1 | — | `PB_SetFileAttr` |
| `803350ec` | `Resize_GetEnableValue` | 12 | Returns `resize_enable` | — | — |
| `803350f8` | `Resize_SaveFileSize` | 12 | Returns `prev_resize_file` | — | `IsCardAvailable` |
| `80335104` | `Resize_ChangeForTransfer` | 312 | Data: `gFileInfo` | `ImageEdit_Resize`, `ImageEdit_Save` | — |
| `8033523c` | `Resize_Handler_Enter` | 832 | Texts: `B:\IMG01234.JPG`. Data: `gFileInfo`, `uwFromWhereToPB`, `resize_image` +7 | `PB_SetDisplayMode`, `PB_LED_ON`, `ImageDisplay_Show`, `ImageDisplay_GetType`, `PB_LED_OFF` +11 | in a table: `PBProcessHandlerFunction` |
| `8033557c` | `Rotate_Set_Direction` | 12 | Sets `rotate_direction` | — | `Rotate_Handler_Menu`, `Rotate_Handler_Enter`, `draw_image`, `ImageDzoom_Trimming`, `Prepare_Mode_Change` +2 |
| `80335588` | `Rotate_Get_Direction` | 12 | Returns `rotate_direction` | — | `RotateGestureCheck`, `Rotate_Handler_Enter` |
| `80335594` | `RotateGestureCheck` | 76 |  | `Rotate_Get_Direction` | `ImageEdit_Save`, `original_rotate`, `Image_Vertical_Display`, `ImageDzoom_Trimming`, `Prepare_Mode_Change` |
| `803355e0` | `Gesture_Rotate_Orientation_Set` | 128 | Data: `gOrientation_Tag` | — | `original_rotate` |
| `80335660` | `original_rotate` | 312 | Data: `gOrientation_Tag` | `RotateGestureCheck`, `GetImageOrientation`, `Gesture_Rotate_Orientation_Set` | `Rotate_Handler_Menu`, `Rotate_Handler_Enter` |
| `80335798` | `Rotate_Handler_Menu` | 136 | Data: `gFileDef` | `Rotate_Set_Direction`, `original_rotate`, `ImageDisplay_Show` | `Rotate_Preview` |
| `80335820` | `Rotate_Preview` | 28 | Short; only call is to `Rotate_Handler_Menu` | `Rotate_Handler_Menu` | in a table: `PBProcessHandlerFunction` |
| `8033583c` | `Rotate_Handler_Enter` | 424 | Data: `gCurrentImage`, `gOrientation_Tag`, `uwFromWhereToPB` | `GetSysHDMIOutStatus`, `PB_SetDisplayMode`, `PB_LED_ON`, `SetIDLEMode`, `OsThreadSleepMS` +14 | in a table: `PBProcessHandlerFunction` |
| `803359e4` | `Image_Vertical_Display` | 156 | Data: `gCurrentImage`, `gOrientation_Tag` | `Exif_GetType`, `RotateGestureCheck`, `GetImageOrientation`, `GetImageOrientationByName` | `modify_coordinate_by_ratio`, `ImageEdit_Resize`, `draw_image`, `AddNoise_Process`, `ImageDZoom_Out` +8 |
| `80335a80` | `GetOrientationTag` | 12 | Returns `gOrientation_Tag` | — | `ImageEdit_Save`, `Image_Rotate`, `ImageDzoom_Trimming`, `PB_set_display_window` |
| `80335a8c` | `Image_Rotate` | 104 |  | `GetOrientationTag`, `ImageEdit_Rotate`, `ImageEdit_Flip` | — |
| `80335af4` | `Rotate_InitSetParam` | 12 | Short; only call is to `I43_SetParam` | `I43_SetParam` | `Prepare_Mode_Change` |
| `80335b00` | `Animation_GetStatus` | 12 | Returns `animation_timer` | — | — |
| `80335b0c` | `Animation_Init` | 144 | Data: `animation_effect`, `move_step`, `temp_buffer` +1 | `Create_Buffer` | `HcePipEffectCustomHwInit` |
| `80335b9c` | `get_animation_speed` | 12 | Returns `animation_speed_use` | — | `Animation_Draw`, `draw_image`, `Animation_Ready`, `Animation_Move` |
| `80335ba8` | `copy_to_animation_buffer` | 96 | Data: `animation_buffer` | `Direct_MemoryCopy` | `Animation_Draw_Fast`, `Animation_Draw_Normal` |
| `80335c08` | `slide_effect` | 304 | Data: `slide_stepX`, `move_step`, `ani_directon` +2 | `Direct_MemoryCopy` | `Animation_Draw_Fast`, `Animation_Draw_Normal` |
| `80335d38` | `Animation_Draw_Fast` | 272 | Data: `animation_effect`, `slide_stepX`, `move_step` +4 | `slide_effect`, `Direct_MemoryCopy`, `copy_to_animation_buffer` | `Animation_Draw` |
| `80335e48` | `Animation_Draw_Normal` | 252 | Data: `animation_effect`, `slide_stepX`, `move_step` +2 | `slide_effect`, `Destroy_Buffer`, `copy_to_animation_buffer` | `Animation_Draw` |
| `80335f44` | `Animation_Draw` | 84 |  | `get_animation_speed`, `Animation_Draw_Normal`, `Animation_Draw_Fast` | `HcePipEffectCustomHwDraw` |
| `80335f98` | `Animation_Show` | 76 | Data: `animation_effect` | `I43_PipLayerShow`, `I43_PipModeActivate`, `HCE_WaitForMsg` | `Animation_Move` |
| `80335fe4` | `Animation_Pause` | 12 | Short; only call is to `I43_PipModeActivate` | `I43_PipModeActivate` | — |
| `80335ff0` | `Animation_Create` | 368 | Data: `animation_effect` | `I43_PipSetAttrib`, `I43_SetGDA`, `I43_DrawShape`, `I43_PipLayerCreate`, `I43_PipLayerShow` | `Animation_Ready` |
| `80336160` | `temp_code` | 248 | Texts: `B:\Jpeg\ERROR.JPG` | `I43_PipLayerCreate`, `I43_PipSetAttrib`, `I43_DrawFile`, `I43_PipLayerShow`, `I43_PipModeActivate` +2 | `Animation_Destory_Normal`, `Animation_Destory_Fast` |
| `80336258` | `Animation_Destory_Normal` | 156 | Data: `animation_layer_normal`, `animation_layer_effect` | `I43_PipLayerShow`, `I43_PipModeActivate`, `HCE_WaitForMsg`, `I43_PipLayerDestroy`, `temp_code` | `Animation_NextShift`, `Animation_PrevShift` |
| `803362f4` | `draw_image` | 1436 | Texts: `B:\Jpeg\NOUSER.JPG`, `B:\jpeg\VPLAY.JPG`. Data: `gFileInfo`, `gCurrentImage`, `gFileDef` +6 | `I43_SetCurrentImage`, `PB_SetFileAttr`, `DPOF_GetInfo`, `I43_GetImageAttributes`, `Image_GetRatio` +15 | `Animation_Ready` |
| `80336890` | `Animation_Ready` | 384 | Data: `gCurrentImage`, `ani_directon`, `animation_fast_count` +1 | `get_animation_speed`, `Animation_Create`, `draw_image`, `GetTotalPicNum`, `Exception_PB_Sound` +1 | `Animation_Move` |
| `80336a10` | `Animation_Move` | 352 | Data: `ani_directon`, `zoom_step_count`, `animation_speed_use` +3 | `IsTVConnected`, `IsHDMI_HPDConnected`, `I43_DisplayWindow`, `OsThreadSleepMS`, `Animation_Ready` +4 | `control_LR_image` |
| `80336b70` | `zoom_effect` | 864 | Data: `resize_w`, `resize_h`, `animation_buffer` +1 | `Create_Buffer`, `DirectScaleYUV`, `Direct_MemoryCopy`, `Destroy_Buffer` | `Animation_Destory_Fast` |
| `80336ed0` | `Animation_Destory_Fast` | 204 | Data: `animation_fast_count`, `animation_buffer`, `temp_buffer` +2 | `HCE_RestoreCurrentImage`, `I43_PipLayerShow`, `I43_PipModeActivate`, `HCE_WaitForMsg`, `I43_PipLayerDestroy` +4 | `Animation_NextShift_Long`, `Animation_PrevShift_Long` |
| `80336f9c` | `ColorFilter_Process` | 620 | Data: `color_range` | `Get_UVdegree`, `Get_MiddlePoint` | `ColorFilter_Handler`, `PhotoEdit_Save` |
| `80337208` | `ColorFilter_Handler` | 116 | Data: `image_yuv`, `gPhotoEditing` | `ImageDisplay_DrawFile`, `ImageDisplay_GetData`, `ColorFilter_Process`, `ImageEdit_Show`, `PhotoEdit_Save` | `Edit_ImageEffectPreview` |
| `8033727c` | `FR_FUN_Init` | 172 | Data: `gOriginalImgInfo`, `gFe_init` | `ImageDisplay_GetData`, `For_UI_FE_init_uninit_Control`, `ImageEdit_Show`, `For_UI_Faceeffect_Preprocessing` | `Edit_FunnyFace_Find_Face` |
| `80337328` | `FR_FUN_TimerHandler` | 136 | Data: `gSnow_control` | `I43_SetTimer`, `ZoomClose` | `PB_DestroyEdit`, `Edit_FunnyFace_Preview`, `Edit_FunnyFace_Snow_Pause`, `UI_PB_Funny_Face_Snow_Handler`, `UI_PB_State_Reset` +1 |
| `803373b0` | `FR_FUN_SNOW_TIMER` | 176 | Data: `gFe_init`, `gOriginalImgInfo`, `FunnyFace_SelectedNum` +2 | `I43_SetTimer`, `ImageDisplay_DrawFile`, `ImageDisplay_GetData`, `For_UI_Faceeffect_Postprocessing`, `ImageEdit_Show` | `TimerHandler` |
| `80337460` | `FR_FUN_process` | 68 | Data: `gOriginalImgInfo`, `FunnyFace_SelectedNum`, `FunnyFace_SelectedArray` | `ImageDisplay_GetData`, `For_UI_Faceeffect_Postprocessing` | `FR_FUN_preview`, `FR_FUN_SNOW_preview` |
| `803374a4` | `FR_FUN_preview` | 156 | Data: `gFileInfo` | `PB_LED_ON`, `ImageDisplay_Show`, `Image_SetSize`, `ImageEdit_Resize`, `FR_FUN_process` +1 | `FR_FUN_MenuHandler` |
| `80337540` | `FR_FUN_SNOW_preview` | 156 | Data: `gFileInfo` | `PB_SetDisplayMode`, `PB_LED_ON`, `ImageDisplay_Show`, `Image_SetSize`, `ImageEdit_Resize` +1 | `Edit_FunnyFace_Save` |
| `803375dc` | `FR_FUN_MenuHandler` | 96 | Data: `gPhotoEditing`, `gFe_init` | `FR_FUN_preview`, `ImageEdit_Show`, `PhotoEdit_Save`, `For_UI_FE_init_uninit_Control` | `Edit_FunnyFace_Preview`, `Edit_FunnyFace_Save` |
| `8033763c` | `ACB_MenuHandler` | 704 | Data: `gFileInfo`, `pb_Z_Light`, `pb_ZLightLGainLUT` +2 | `PB_LED_ON`, `ImageDisplay_Show`, `PB_LED_OFF`, `Image_SetSize`, `ImageEdit_Resize` +6 | `Edit_ImageAdjust`, `Edit_ImageAdjustPreview` |
| `803378fc` | `AddNoise_Handler_Menu` | 28 | Short; only call is to `PhotoEdit_Save`. Data: `uwFromWhereToPB`, `gPhotoEditing` | `PhotoEdit_Save` | — |
| `80337918` | `AddNoise_Composite` | 152 |  | — | `AddNoise_View`, `AddNoise_Process` |

## Hce/Playback/Touch/ImageAdjust/Addnoise.c

2 functions, `803379b0` to `80337ab0`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `803379b0` | `AddNoise_View` | 256 | Data: `gOriginalImgInfo`, `noise_image` | `ImageDisplay_GetData`, `I43_DrawFile`, `DirectPoolAllocEx`, `DirectScaleYUV`, `ImageDisplay_DrawFile` +3 | `Edit_ImageEffectPreview` |
| `80337ab0` | `AddNoise_Process` | 268 | Data: `gFileInfo`, `noise_image`, `gEditImgInfo` +2 | `Image_SetSize`, `Image_Vertical_Display`, `SetImage_FileName`, `DirectPoolAllocEx`, `DirectScaleYUV` +3 | `PhotoEdit_Save` |

## Between Hce/Playback/Touch/ImageAdjust/Addnoise.c and Hce/Playback/Touch/Menu/Delete.c

25 functions, `80337bbc` to `80338e2c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80337bbc` | `FaceRetouch_Init` | 52 | Data: `gOriginalImgInfo` | `ImageDisplay_GetData`, `For_UI_FD_NumFace_InImage` | `FunnyFace_GetFaceExistence` |
| `80337bf0` | `FR_GetLevel` | 12 | Returns `retouch_level` | — | `Get_FR_Level`, `PhotoEdit_Save` |
| `80337bfc` | `FR_SetLevel` | 12 | Sets `retouch_level` | — | `Set_FR_Level` |
| `80337c08` | `FR_Process` | 72 | Data: `gOriginalImgInfo` | `ImageDisplay_GetData`, `For_PB_Facebeauty_processing` | `FR_MenuHandler`, `PhotoEdit_Save` |
| `80337c50` | `FR_MenuHandler` | 84 | Data: `retouch_level`, `gPhotoEditing` | `ImageDisplay_DrawFile`, `FR_Process`, `ImageEdit_Show`, `PhotoEdit_Save` | `Edit_FunnyFace_Preview`, `Edit_FunnyFace_Save` |
| `80337ca4` | `copy_fail` | 64 |  | `PB_SetDisplayMode`, `UI_FadeErrorMsg` | `IsAbleToCopy` |
| `80337ce4` | `IsAbleToCopy` | 428 | Data: `sSMediaStatus`, `sSysSet`, `ulCardSpace` +1 | `GetDriveType`, `copy_fail`, `GetIsMounted`, `DPOF_Save`, `GetMediaStatus` +4 | `Menu_Copy` |
| `80337e90` | `Menu_Copy` | 148 | Data: `prev_pict_num`, `gPBMenuStatus`, `uwFromWhereToPB` | `GetTotalPicNum`, `DCM_Destroy`, `IsAbleToCopy`, `PB_SetDisplayMode`, `SetIsGoThroughIdle` +1 | `Menu_CopyToCard` |
| `80337f24` | `PB_CopyFile` | 572 | Data: `ulCardSpace` | `I43_SetCurrentImage`, `I43_GetDCFInfo`, `Image_FilterFileType`, `DrawCountErrorMsg`, `PB_SetDisplayMode` +8 | `PB_CopyToCard` |
| `80338160` | `PB_CopyToCard` | 564 | Texts: `CardCheck`. Data: `pTXCardCheckModule`, `gRecIndex`, `awSelectThumb` +1 | `SetSystemTimer`, `I43_SetMode`, `HCE_WaitForCoachMode`, `PB_LED_ON`, `OsThreadCreateEx` +8 | `CopyToCard` |
| `80338394` | `CopyToCard` | 132 | Data: `gPBMenuStatus`, `prev_pict_num`, `uwFromWhereToPB` | `PB_CopyToCard`, `CheckDirectUsbConnected`, `DCF_SetDCFKeyToSys`, `GetTotalPicNum`, `DCM_InsertFile` +2 | `HCE_PlaybackConstructor` |
| `80338418` | `check_copy_card` | 220 | Data: `gSYSTEM` | `HostGetMessage`, `Card_GetExistence`, `SetIsSoundFinished`, `HCE_SetVirtualHCEMode` | via pointer: `PB_CopyToCard` |
| `803384f4` | `Delete_Get_Total_Select` | 12 | Returns `total_delete_num` | — | `HCE_OnViewImageProcessKeys`, `ImageDelete_Multiple`, `HCE_OnThumbnailsProcessKeys`, `UI_PB_Thumbnail_Main_Handler` |
| `80338500` | `Delete_InitArray` | 52 | Data: `delete_image`, `delete_index`, `total_delete_num` | — | `ViewImage_MenuStatusHandler`, `Delete_All_Clear`, `Delete_SelectImage`, `ImageDelete_Multiple_Yes`, `ThumbDelete_PushBack` +4 |
| `80338534` | `Delete_QueryArray` | 92 | Data: `delete_index`, `delete_image` | — | `ViewImage_DrawCheckPage`, `Delete_OSD_View`, `Delete_All_Select`, `HCE_ThumbnailsConstructor` |
| `80338590` | `Delete_Finish` | 52 |  | `PB_SetDisplayMode`, `DPOF_CleanUp`, `DCM_Update_Ready`, `DCF_RecalculateDCFKey`, `GetMediaStatus` | `Delete_AllImage`, `Delete_OneImage`, `Delete_SelectImage` |
| `803385c4` | `Delete_More` | 216 | Data: `gPb_state`, `gSelectPopUp`, `gPBMenuStatus` | `HCE_SetVirtualHCEMode`, `Load_Thumb_State`, `UI_PB_Push_Handler` | `ImageDelete_Single`, `Thumb_PushDelete` |
| `8033869c` | `delete_single` | 368 | Data: `gDPOFState`, `save_dcf`, `save_dcf_memory` +2 | `GetTotalPicNum`, `I43_SetCurrentImage`, `I43_GetDCFInfo`, `FR_DCM_IsOnTheFR`, `I43_FileOperation` +6 | `Delete_OneImage`, `Delete_SelectImage` |
| `8033880c` | `Delete_OSD_View` | 468 | Data: `gPBMenuStatus`, `gCurrentImage`, `total_delete_num` +2 | `Delete_QueryArray`, `ViewImage_SetThumbnailData_with_DCFindex`, `UI_PB_Push_Handler`, `UI_FadeErrorMsg` | `ViewImage_MenuStatusHandler`, `ThumbDelete_SelectImage`, `control_LR_image`, `FromWhereToPB`, `HCE_OnThumbnailsProcessKeys` |
| `803389e0` | `start_delete` | 168 | Data: `sSysSet`, `gRecycle_Bin` | `I43_SetMode`, `HCE_WaitForCoachMode`, `DPOF_CleanUp`, `UI_ErrorMsg`, `PB_SetDisplayMode` +1 | `Delete_AllImage`, `Delete_OneImage`, `Delete_SelectImage` |
| `80338a88` | `Delete_AllImage` | 348 | Data: `save_dcf`, `gDPOFState` | `GetTotalPicNum`, `start_delete`, `DCM_Update_Ready`, `I43_SetCurrentImage`, `I43_GetDCFInfo` +7 | `ImageDelete_All`, `Cmd_Delete`, `TM_ResetToFactory`, `TestForte_Btn_Handle`, `HCE_PowerOff` |
| `80338be4` | `Delete_OneImage` | 200 | Data: `save_dcf`, `gRecycle_Bin`, `gCurrentImage` | `GetRecycleBin`, `GetMediaStatus`, `IsCardCheckStatus`, `start_delete`, `Recycle_DrawConfirm` +5 | `ImageDelete_Single_Yes`, `AVI_Delete_SingleOn`, `Thumb_Delete_SingleOn`, `Cmd_Delete` |
| `80338cac` | `Test_Delete` | 40 | Data: `delete_index` | — | — |
| `80338cd4` | `Delete_All_Select` | 344 | Data: `gThumbnail`, `delete_image`, `delete_index` +1 | `ViewImage_GetMaxImage`, `Delete_QueryArray`, `I43_SetCurrentImage`, `I43_GetDCFInfo`, `Category_GetStatus` +3 | in a table: `PBProcessHandlerFunction` |
| `80338e2c` | `Delete_All_Clear` | 136 |  | `ViewImage_GetMaxImage`, `Delete_InitArray`, `UI_PB_Push_Handler`, `ViewImage_SetThumbnailData_Check` | in a table: `PBProcessHandlerFunction` |

## Hce/Playback/Touch/Menu/Delete.c

1 function, `80338eb4` to `80338eb4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80338eb4` | `Save_Dcf_Destroy` | 296 | Data: `save_dcf_memory`, `save_image`, `save_image_index` | `GetMediaStatus`, `GetTotalPicNum`, `DirectPoolFreeEx`, `DCM_Update_Ready`, `dcm_delete_record` | `Delete_SelectImage`, `Prepare_Mode_Change` |

## Between Hce/Playback/Touch/Menu/Delete.c and Hce/Playback/Touch/Menu/DPOF\_Interface.c

35 functions, `80338fdc` to `8033ad80`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80338fdc` | `Delete_SelectImage` | 668 | Data: `delete_index`, `delete_image`, `gRecycle_Bin` +5 | `GetRecycleBin`, `IsCardCheckStatus`, `start_delete`, `Recycle_DrawConfirm`, `Delete_InitArray` +8 | `ImageDelete_Multiple_Yes`, `AVI_Delete_SingleOn`, `Thumb_Delete_ThumbOn` |
| `80339278` | `save_dcf_print` | 24 | Data: `save_image_index` | — | — |
| `80339290` | `ImageDelete_Single_Yes` | 384 | Data: `gFileDef`, `gRecycle_Confirm_On`, `gSelectPopUp` +3 | `Delete_OneImage`, `Category_GetStatus`, `GetHceStatus`, `WavFile_Stop`, `WavFile_Init` +7 | `ImageDelete_Single`, `Recycle_OverFlow` |
| `80339410` | `ImageDelete_Multiple_Yes` | 496 | Data: `gFileDef`, `gRecycle_Confirm_On`, `gSelectPopUp` +6 | `Delete_SelectImage`, `Delete_InitArray`, `Category_GetStatus`, `HCE_SetVirtualHCEMode`, `GetHceStatus` +11 | `ImageDelete_Multiple`, `Recycle_OverFlow` |
| `80339600` | `ImageDelete_No` | 172 | Data: `gPBMenuStatus`, `gSelectPopUp`, `uwFromWhereToPB` +2 | `Get_Media_Status`, `UI_Set_PB_State` | `ImageDelete_Single`, `ImageDelete_Multiple` |
| `803396ac` | `ImageDelete_Single` | 308 | Data: `gModeStatus`, `gSelectPopUp`, `gPb_state` +2 | `ImageDelete_No`, `Card_Full_Lock_Check`, `Load_PB_State`, `ImageDelete_Single_Yes`, `ViewImage_GetStatus` +1 | `ImageDzoom_Delete` |
| `803397e0` | `Thumb_PushDelete` | 16 | Short; only call is to `Delete_More`. Data: `gPb_state` | `Delete_More` | in a table: `PBProcessHandlerFunction` |
| `803397f0` | `ThumbDelete_SelectImage` | 68 | Data: `gThumbnail`, `gCurrentImage` | `Delete_OSD_View` | in a table: `PBProcessHandlerFunction` |
| `80339834` | `ThumbDelete_PushBack` | 384 | Data: `gPBMenuStatus`, `gSelectPopUp`, `gPb_state` +4 | `ViewImage_GetMaxImage`, `Delete_InitArray`, `ViewImage_SetThumbnailData_Check`, `HCE_SetVirtualHCEMode`, `Category_GetStatus` +5 | `ImageDelete_Multiple` |
| `803399b4` | `ImageDelete_Multiple` | 108 | Data: `gSelectPopUp` | `Delete_Get_Total_Select`, `ImageDelete_Multiple_Yes`, `ThumbDelete_PushBack`, `ImageDelete_No` | in a table: `PBProcessHandlerFunction` |
| `80339a20` | `ImageDelete_All` | 216 | Data: `gSelectPopUp`, `gPBMenuStatus`, `pb_voice_state` +1 | `Delete_AllImage`, `FromWhereToPB`, `Load_PB_State`, `GetTotalPicNum`, `UI_PB_Msg_Handler` +4 | in a table: `PBProcessHandlerFunction` |
| `80339af8` | `DPOF_Init_Var` | 24 | Data: `gDPOFState` | — | `HCE_PlaybackInit` |
| `80339b10` | `DPOF_Init` | 208 | Texts: `i:\MISC\Autprint.mrk`, `"SAMSUNG DSC" -01.10`. Data: `gDPOFState` | `DirectFsFileOpen`, `I43_DPOFInit`, `I43_DPOFRelease`, `I43_DPOFReadWriteFile`, `I43_DPOFSetHeaderParam` +1 | `DPOF_GetInfo`, `DPOF_GetFullInfo`, `DPOF_End`, `DPOF_Start` |
| `80339be0` | `DPOF_GetInfo` | 160 | Data: `gFileDef`, `gDPOFState` | `DPOF_Init`, `I43_DPOFGetFirstJobInFile`, `I43_DPOFGetFirstSrc`, `I43_DPOFGetImageData` | `ViewImage_ExtractDpofInfo`, `ViewImage_Getinfo`, `draw_image`, `find_dpof_image`, `HCE_RestoreCurrentImage` +1 |
| `80339c80` | `DPOF_Release` | 36 | Data: `gDPOFState` | `I43_DPOFRelease` | `DPOF_Save` |
| `80339ca4` | `DPOF_Save` | 56 |  | `IsCardAvailable`, `DPOF_Release` | `IsAbleToCopy`, `DPOF_End`, `DPOF_Start`, `Menu_Restoration`, `Prepare_Mode_Change` +1 |
| `80339cdc` | `DPOF_FindJobSrc` | 544 |  | `I43_DPOFGetJobParamInt`, `I43_DPOFGetNextJob`, `I43_DPOFGetFirstSrc`, `I43_DPOFIsContImage`, `I43_DPOFGetNextSrc` | `DPOF_DeleteJobOne`, `DPOF_GetFullInfo`, `DPOF_Handler_SizeSelect`, `DPOF_Handler_StandardSelect` |
| `80339efc` | `DPOF_DeleteJobOne` | 72 |  | `DPOF_FindJobSrc`, `I43_DPOFRemoveSrc` | `DPOF_Handler_SizeSelect`, `DPOF_Handler_IndexSelect`, `DPOF_Handler_StandardSelect` |
| `80339f44` | `DPOF_GetFullInfo` | 400 | Data: `gFileDef`, `gDPOFState` | `DPOF_Init`, `I43_DPOFGetFirstJobInFile`, `I43_DPOFGetFirstSrc`, `I43_DPOFGetNextJob`, `DPOF_FindJobSrc` +1 | `DPOF_GetUserSetting`, `Thumb_ExtractImageInfo` |
| `8033a0d4` | `DPOF_ValidImage` | 100 |  | `I43_SetCurrentImage`, `I43_GetDCFInfo`, `Image_FilterFileType`, `I43_SetFileType`, `Change_DCFType` +1 | `DPOF_Handler_SizeAll`, `DPOF_Handler_SizeSelect`, `DPOF_Handler_SetIndex`, `DPOF_Handler_IndexSelect`, `DPOF_Handler_StandardAll` +1 |
| `8033a138` | `DPOF_CertifyThread` | 56 |  | `HostGetMessage`, `SetIsSoundFinished` | via pointer: `DPOF_Start` |
| `8033a170` | `DPOF_DeleteJobAll` | 152 | Data: `gDPOFState` | `I43_DPOFGetFirstJobInFile`, `I43_DPOFGetFirstSrc`, `I43_DPOFRemoveJob`, `I43_DPOFGetNextJob`, `I43_DPOFGetJobParamInt` | `DPOF_Handler_SizeAll`, `DPOF_Handler_SetIndex`, `DPOF_Handler_StandardAll` |
| `8033a208` | `DPOF_DeleteSrc` | 332 |  | `I43_DPOFGetJobParamInt`, `I43_DPOFIsContImage`, `GetTotalPicNum`, `I43_DPOFRemoveSrc`, `I43_DPOFGetNextSrc` | `DPOF_Start` |
| `8033a354` | `DPOF_End` | 44 |  | `DPOF_Save`, `DPOF_Init`, `PB_LED_OFF`, `GetMediaStatus` | `DPOF_Handler_SizeAll`, `DPOF_Handler_SizeSelect`, `DPOF_Handler_SetIndex`, `DPOF_Handler_IndexSelect`, `DPOF_Handler_StandardAll` +2 |
| `8033a380` | `DPOF_Start` | 364 | Texts: `DPOF_CertifyThread`. Data: `gDPOFState`, `TXDPOFModule.0` | `PB_LED_ON`, `DPOF_Init`, `OsThreadCreateEx`, `_tx_thread_terminate`, `DPOF_Save` +4 | `DPOF_Handler_SizeAll`, `DPOF_Handler_SizeSelect`, `DPOF_Handler_SetIndex`, `DPOF_Handler_IndexSelect`, `DPOF_Handler_StandardAll` +2 |
| `8033a4ec` | `DPOF_Handler_SizeAll` | 204 | Data: `paper_size` | `DPOF_Start`, `DPOF_DeleteJobAll`, `GetTotalPicNum`, `DPOF_ValidImage`, `DPOF_End` +2 | `DPOF_Handler_SizeCancel`, `DPOF_Control` |
| `8033a5b8` | `DPOF_Handler_SizeCancel` | 8 | Short; only call is to `DPOF_Handler_SizeAll` | `DPOF_Handler_SizeAll` | — |
| `8033a5c0` | `DPOF_Handler_SizeSelect` | 424 | Data: `paper_size`, `gDPOFState` | `DPOF_Start`, `I43_DPOFGetFirstJobInFile`, `I43_DPOFGetFirstSrc`, `GetTotalPicNum`, `DPOF_GetValue` +6 | `DPOF_Control`, `Thumb_DPOF_Size` |
| `8033a768` | `DPOF_Handler_SetIndex` | 360 |  | `DPOF_Start`, `DPOF_DeleteJobAll`, `DPOF_ValidImage`, `GetTotalPicNum`, `I43_DPOFAddJob` +3 | `DPOF_Control` |
| `8033a8d0` | `DPOF_Handler_IndexSelect` | 584 | Data: `gDPOFState` | `DPOF_Start`, `I43_DPOFGetFirstJobInFile`, `I43_DPOFGetFirstSrc`, `GetTotalPicNum`, `DPOF_GetValue` +7 | `DPOF_Control` |
| `8033ab18` | `DPOF_Handler_StandardAll` | 184 |  | `DPOF_Start`, `DPOF_DeleteJobAll`, `GetTotalPicNum`, `DPOF_ValidImage`, `DPOF_End` +2 | `DPOF_Handler_StandardCancel`, `DPOF_Control` |
| `8033abd0` | `DPOF_Handler_StandardCancel` | 8 | Short; only call is to `DPOF_Handler_StandardAll` | `DPOF_Handler_StandardAll` | — |
| `8033abd8` | `DPOF_Handler_StandardSelect` | 380 | Data: `gDPOFState` | `DPOF_Start`, `I43_DPOFGetFirstJobInFile`, `I43_DPOFGetFirstSrc`, `GetTotalPicNum`, `DPOF_GetValue` +6 | `DPOF_Control`, `Thumb_DPOF_Standard` |
| `8033ad54` | `DPOF_CleanUp` | 44 |  | `DPOF_End`, `DPOF_Start` | `Delete_Finish`, `start_delete` |
| `8033ad80` | `init_all_memory` | 100 | Data: `dpof_image`, `dpof_size` | `memset` | `DPOF_Create`, `DPOF_Control` |

## Hce/Playback/Touch/Menu/DPOF\_Interface.c

2 functions, `8033ade4` to `8033aebc`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8033ade4` | `DPOF_Create` | 216 | Data: `dpof_memory_alloc`, `dpof_size`, `dpof_image` | `GetTotalPicNum`, `DirectPoolAllocEx`, `init_all_memory` | `ViewImage_MenuStatusHandler` |
| `8033aebc` | `DPOF_Destroy` | 116 | Data: `dpof_memory_alloc`, `dpof_image` | `DirectPoolFreeEx` | `DPOF_Control`, `Prepare_Mode_Change` |

## Between Hce/Playback/Touch/Menu/DPOF\_Interface.c and Hce/Playback/Touch/Menu/Protect.c

30 functions, `8033af30` to `8033bb44`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8033af30` | `is_dpof_file_type` | 64 | Data: `gThumbnail` | — | `DPOF_GetStatus`, `DPOF_Select_Image`, `set_all_dpof_icon` |
| `8033af70` | `DPOF_GetValue` | 36 | Data: `dpof_image` | — | `DPOF_Handler_SizeSelect`, `DPOF_Handler_IndexSelect`, `DPOF_Handler_StandardSelect`, `DPOF_GetStatus`, `DPOF_GetUserSetting` +2 |
| `8033af94` | `DPOF_Init_Info` | 36 | Data: `gDpof_Info` | — | `DPOF_GetUserSetting`, `Load_PB_State` |
| `8033afb8` | `find_user_dpof` | 28 | Data: `dpof_image` | — | `DPOF_GetStatus`, `DPOF_GetUserSetting` |
| `8033afd4` | `DPOF_GetStatus` | 148 |  | `is_dpof_file_type`, `find_user_dpof`, `DPOF_GetValue`, `get_org_data` | `ViewImage_DrawCheckPage`, `ViewImage_MenuStatusHandler`, `ViewImage_UpdateModify` |
| `8033b068` | `init_memory` | 168 | Data: `dpof_size` | `Category_GetStatus`, `memset`, `GetTotalPicNum`, `FR_DCM_GetTotolFRImageNum`, `FR_DCM_GetFileID` | `DPOF_Control` |
| `8033b110` | `change_value_index` | 36 |  | — | `DPOF_GetUserSetting` |
| `8033b134` | `change_value_size` | 36 |  | — | `DPOF_GetUserSetting` |
| `8033b158` | `DPOF_GetUserSetting` | 484 | Data: `gDpof_Info`, `dpof_image` | `find_user_dpof`, `DPOF_Init_Info`, `DPOF_GetValue`, `change_value_index`, `change_value_size` +4 | `DPOF_Control`, `control_LR_image` |
| `8033b33c` | `set_value` | 76 | Data: `dpof_memory_alloc`, `dpof_image` | `ViewImage_SetThumbnailData_with_DCFindex` | `DPOF_Set_Size`, `DPOF_Set_Index`, `DPOF_Select_Image`, `DPOF_Control`, `change_print_num` |
| `8033b388` | `DPOF_Set_Size` | 56 | Data: `gCurrentImage` | `Set_DPOF_Size`, `set_value` | in a table: `PBProcessHandlerFunction` |
| `8033b3c0` | `DPOF_Set_Index` | 64 | Data: `gCurrentImage` | `Set_DPOF_Index`, `set_value` | in a table: `PBProcessHandlerFunction` |
| `8033b400` | `DPOF_Select_Image` | 232 | Data: `gThumbnail` | `is_dpof_file_type`, `UI_FadeErrorMsg`, `set_value`, `UI_PB_Push_Handler` | in a table: `PBProcessHandlerFunction` |
| `8033b4e8` | `find_dpof_image` | 316 | Data: `gDPOFState`, `gFileDef` | `GetTotalPicNum`, `DPOF_GetValue`, `I43_SetCurrentImage`, `I43_GetDCFInfo`, `I43_SetFileType` +2 | `DPOF_NextImage`, `DPOF_Control` |
| `8033b624` | `DPOF_NextImage` | 184 | Data: `gCurrentImage` | `GetTotalPicNum`, `find_dpof_image` | `control_LR_image` |
| `8033b6dc` | `set_all_dpof_icon` | 104 |  | `is_dpof_file_type`, `ViewImage_SetThumbnailData_DPOF` | `DPOF_Control` |
| `8033b744` | `DPOF_Control` | 672 | Data: `uwFromWhereToPB`, `gPBMenuStatus`, `dpof_image` +3 | `DPOF_Handler_StandardAll`, `DPOF_Handler_SetIndex`, `DPOF_Handler_SizeAll`, `HCE_SetVirtualHCEMode`, `init_memory` +18 | `ViewImage_Menu_Handler`, `DPOF_Reset_Ok`, `DPOF_Back_Menu`, `DPOF_All_Back`, `DPOF_All_Ok` +5 |
| `8033b9e4` | `DPOF_Reset_Ok` | 36 |  | `UI_DelayErrorMsg`, `DPOF_Control` | in a table: `PBProcessHandlerFunction` |
| `8033ba08` | `DPOF_Back_Menu` | 8 | Short; only call is to `DPOF_Control` | `DPOF_Control` | in a table: `PBProcessHandlerFunction` |
| `8033ba10` | `DPOF_All_Back` | 8 | Short; only call is to `DPOF_Control` | `DPOF_Control` | in a table: `PBProcessHandlerFunction` |
| `8033ba18` | `DPOF_All_Ok` | 8 | Short; only call is to `DPOF_Control` | `DPOF_Control` | in a table: `PBProcessHandlerFunction` |
| `8033ba20` | `DPOF_Back_Select` | 8 | Short; only call is to `DPOF_Control` | `DPOF_Control` | in a table: `PBProcessHandlerFunction` |
| `8033ba28` | `DPOF_Select_Ok` | 8 | Short; only call is to `DPOF_Control` | `DPOF_Control` | in a table: `PBProcessHandlerFunction` |
| `8033ba30` | `DPOF_Set_Value` | 8 | Short; only call is to `DPOF_Control` | `DPOF_Control` | in a table: `PBProcessHandlerFunction` |
| `8033ba38` | `DPOF_Select_Clear` | 32 |  | `DPOF_Control`, `UI_PB_Push_Handler` | in a table: `PBProcessHandlerFunction` |
| `8033ba58` | `DPOF_Select_All` | 32 |  | `DPOF_Control`, `UI_PB_Push_Handler` | in a table: `PBProcessHandlerFunction` |
| `8033ba78` | `change_print_num` | 140 | Data: `gCurrentImage` | `Get_DPOF_PrintNum`, `Set_DPOF_PrintNum`, `set_value` | `DPOF_Print_Num_Down`, `DPOF_Print_Num_Up` |
| `8033bb04` | `DPOF_Print_Num_Down` | 32 |  | `change_print_num`, `UI_PB_Push_Handler` | in a table: `PBProcessHandlerFunction` |
| `8033bb24` | `DPOF_Print_Num_Up` | 32 |  | `change_print_num`, `UI_PB_Push_Handler` | in a table: `PBProcessHandlerFunction` |
| `8033bb44` | `DPOF_View` | 52 |  | `GetTotalPicNum` | — |

## Hce/Playback/Touch/Menu/Protect.c

12 functions, `8033bb78` to `8033c178`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8033bb78` | `Protect_Create` | 124 | Data: `protect_image`, `memory_size` | `GetTotalPicNum`, `DirectPoolAllocEx`, `memset` | `ViewImage_MenuStatusHandler` |
| `8033bbf4` | `Protect_Destroy` | 84 | Data: `protect_image` | `DirectPoolFreeEx` | `Protect_Control`, `Prepare_Mode_Change` |
| `8033bc48` | `set_all_protect_icon` | 56 | Data: `gThumbnail` | — | `Protect_Control` |
| `8033bc80` | `Protect_SetValue` | 44 | Short; only call is to `ViewImage_SetThumbnailData_with_DCFindex`. Data: `protect_image` | `ViewImage_SetThumbnailData_with_DCFindex` | `ViewImage_CheckOSDView`, `Protect_Select_Image` |
| `8033bcac` | `Protect_Select_Image` | 68 | Data: `gThumbnail` | `Protect_SetValue`, `UI_PB_Push_Handler` | in a table: `PBProcessHandlerFunction` |
| `8033bcf0` | `Protect_GetStatus` | 120 | Data: `protect_image` | `get_org_data` | `ViewImage_DrawCheckPage`, `ViewImage_UpdateModify` |
| `8033bd68` | `set_all` | 168 | Data: `protect_image`, `memory_size` | `Category_GetStatus`, `memset`, `FR_DCM_GetTotolFRImageNum`, `FR_DCM_GetFileID` | `Protect_Control` |
| `8033be10` | `Protect_CtrlAll` | 184 |  | `IsCardCheckStatus`, `GetMediaStatus`, `GetTotalPicNum`, `PB_LED_ON`, `I43_FileOperation` +2 | `Protect_Control` |
| `8033bec8` | `protect_one` | 348 |  | `I43_SetCurrentImage`, `I43_GetDCFInfo`, `I43_SetFileType`, `Change_DCFType`, `I43_FileOperation` +1 | `Protect_Register`, `Protect_CtrlOne`, `Protect_Control` |
| `8033c024` | `Protect_Register` | 224 | Data: `gCurrentImage`, `gFileInfo` | `I43_GetDCFInfo`, `protect_one` | `Air_UI_Down_Button_Event` |
| `8033c104` | `Protect_CtrlOne` | 116 | Data: `gFileInfo`, `gCurrentImage` | `IsCardCheckStatus`, `PB_LED_ON`, `protect_one`, `PB_LED_OFF` | `HCE_OnThumbnailsProcessKeys` |
| `8033c178` | `Protect_Control` | 532 | Texts: `protect_process`. Data: `protect_image`, `back_image`, `gCurrentImage` +3 | `SetIsGoThroughIdle`, `HCE_SetVirtualHCEMode`, `set_all`, `set_all_protect_icon`, `PB_SetDisplayMode` +9 | `ViewImage_Menu_Handler`, `Protect_All`, `Protect_All_Back`, `Protect_Back_Menu`, `Protect_Select_Ok` +2 |

## Between Hce/Playback/Touch/Menu/Protect.c and Hce/Playback/Touch/Menu/Recycle.c

16 functions, `8033c38c` to `8033c9d8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8033c38c` | `Protect_All` | 12 | Short; only call is to `Protect_Control` | `Protect_Control` | in a table: `PBProcessHandlerFunction` |
| `8033c398` | `Protect_All_Back` | 8 | Short; only call is to `Protect_Control` | `Protect_Control` | in a table: `PBProcessHandlerFunction` |
| `8033c3a0` | `Protect_Back_Menu` | 8 | Short; only call is to `Protect_Control` | `Protect_Control` | in a table: `PBProcessHandlerFunction` |
| `8033c3a8` | `Protect_Select_Ok` | 8 | Short; only call is to `Protect_Control` | `Protect_Control` | in a table: `PBProcessHandlerFunction` |
| `8033c3b0` | `Protect_Select_Clear` | 32 |  | `Protect_Control`, `UI_PB_Push_Handler` | in a table: `PBProcessHandlerFunction` |
| `8033c3d0` | `Protect_Select_All` | 32 |  | `Protect_Control`, `UI_PB_Push_Handler` | in a table: `PBProcessHandlerFunction` |
| `8033c3f0` | `init_recycle_list` | 20 | Data: `total_file_num`, `total_memory` | — | `Recycle_EraseAll`, `Recycle_Update_List` |
| `8033c404` | `SetRecycleBin` | 108 | Data: `gRecycle_Bin` | `ConfigSet`, `DCM_Destroy` | `Recycle_OverFlow`, `Menu_RecycleBin`, `SetResetAll` |
| `8033c470` | `GetRecycleBin` | 36 | Short; only call is to `ConfigGet`. Data: `gRecycle_Bin` | `ConfigGet` | `Delete_OneImage`, `Delete_SelectImage`, `Recycle_CreateFolder` |
| `8033c494` | `Recycle_CreateFolder` | 324 | Texts: `\DCIM\100SSCAM`, `\DCIM`, `DCIM` +1. Data: `gRecycle_Bin` | `GetRecycleBin`, `Card_Mount`, `DirectFsDirectoryChange`, `GetDriveType`, `GetMediaStatus` +2 | `Recycle_GetFileNum` |
| `8033c5d8` | `Recycle_DrawConfirm` | 148 | Data: `gRecycle_Confirm_On`, `gSelectPopUp` | `PB_LED_OFF`, `PB_SetDisplayMode`, `UI_Draw_Thumb_Indicator_Hide`, `PWTouchClearScreen`, `M_DrawErrorMsg` +2 | `Delete_OneImage`, `Delete_SelectImage` |
| `8033c66c` | `Recycle_EraseAll` | 100 | Texts: `100SSCAM` | `Card_Mount`, `SetCoachMode`, `I43_FileOperation`, `DirectFsDirectoryCreate`, `GetDriveType` +1 | `Recycle_OverFlow`, `SetFormat`, `HCE_PowerOff` |
| `8033c6d0` | `Recycle_OverFlow` | 332 | Data: `gRecycle_Confirm_On`, `gRecycle_Bin`, `gSelectPopUp` +2 | `PB_SetDisplayMode`, `OSDClearConfirmBox`, `PB_LED_ON`, `UI_ErrorMsg`, `OsThreadSleepMS` +4 | `Recycle_Confirm` |
| `8033c81c` | `Recycle_Update_List` | 268 | Texts: `\DCIM\100SSCAM`. Data: `total_file_num`, `total_memory` | `init_recycle_list`, `Card_Mount`, `DirectFsDirectoryChange`, `DirectFsDirectoryEntryGetEx2`, `Image_GetFileType` +3 | `Recycle_GetFileNum`, `Menu_Restoration` |
| `8033c928` | `Recycle_GetFileNum` | 176 | Data: `total_file_num` | `Recycle_CreateFolder`, `Recycle_Update_List`, `Card_Mount`, `GetDriveType`, `I43_SetCurrentImage` +1 | `Delete_OneImage`, `Delete_SelectImage` |
| `8033c9d8` | `fail_restoration` | 64 |  | `PB_SetDisplayMode`, `UI_FadeErrorMsg` | `Menu_Restoration` |

## Hce/Playback/Touch/Menu/Recycle.c

4 functions, `8033ca18` to `8033d130`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8033ca18` | `Restoration` | 1068 | Texts: `CardCheck`, `move_file`, `recycle_restoration`. Data: `pTXRestorationModule`, `cancel_restoration`, `total_file_num` +5 | `Card_Mount`, `GetMediaStatus`, `SetHceStatus`, `SetSystemTimer`, `I43_SetMode` +29 | `Menu_Restoration` |
| `8033ce44` | `Menu_Restoration` | 368 | Data: `prev_pic_num`, `sSMediaStatus`, `sSysSet` +1 | `GetTotalPicNum`, `DCM_Destroy`, `Recycle_Update_List`, `GetIsMounted`, `DPOF_Save` +9 | `Menu_RecycleBin` |
| `8033cfb4` | `card_check_move` | 380 | Data: `gSYSTEM`, `sActionButtons`, `sOldButtons` +2 | `HostGetMessage`, `Card_GetExistence`, `GetDriveType`, `SetIsSoundFinished`, `M_DrawErrorMsg` +1 | via pointer: `Restoration` |
| `8033d130` | `Recycle_DeleteFile` | 800 | Texts: `C:\%s\%s\%s%04d.JPG`. Data: `recycle_space_left`, `recycle_file_chars`, `recycle_1st_dir` +4 | `memset`, `Get_ImagePath`, `strcpy`, `I43_SetCurrentImage`, `I43_GetDCFInfo` +15 | `Delete_OneImage`, `Delete_SelectImage` |
