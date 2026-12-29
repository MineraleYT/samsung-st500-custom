# Autofocus: functions, part 1 of 2

[Home](../README.md) · [Autofocus](README.md) · [next](funzioni-02.md)

## Autofocus and motors

218 functions, `80062a38` to `8006c630`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80062a38` | `DspDrv_Wait_VSub` | 44 |  | `Af_Set_VdMsgReq_Flag`, `HCE_WaitForMsg` | `Af_Saf_Scan`, `Af_SafFlickTest`, `Af_Delay_For_FirstExp`, `Af_Saf_Value_Disp_Test` |
| `80062a64` | `DspDrv_Wait_AfVal` | 52 |  | `I43_SetParam`, `HCE_WaitForMsg` | `Af_Saf_Scan` |
| `80062a98` | `DspDrv_Get_AfVal` | 244 | Data: `af_val_buf`, `gAfHFrameSize`, `gAfVFrameSize` +1 | — | `Af_Get_Val`, `Af_Motion_Detect`, `Af_Value_Disp2Osd_Test` |
| `80062b8c` | `DspDrv_Set_AuxLight_OnOff` | 12 | Short; only call is to `DspDrv_Zoran_AuxLight_OnOff` | `DspDrv_Zoran_AuxLight_OnOff` | `Af_Saf_MainSequence` |
| `80062b98` | `DspDrv_Delay_Ms` | 8 | Short; only call is to `OsThreadSleepMS` | `OsThreadSleepMS` | `Af_SafFlickTest`, `Af_Delay_For_FirstExp`, `Af_Saf_Value_Disp_Test`, `Af_Caf_Stop` |
| `80062ba0` | `DspDrv_Get_Time` | 40 | Short; only call is to `_tx_time_get` | `_tx_time_get` | `Af_Saf_Scan`, `Af_Saf_MainSequence`, `Af_AfAfterZoom_MainSequence` |
| `80062bc8` | `DspDrv_Af_CSC2_Off` | 20 | Short; only call is to `I43_SetImageProcessingEnable` | `I43_SetImageProcessingEnable` | `DspDrv_Set_AfResrc_Reback` |
| `80062bdc` | `DspDrv_Af_CSC2_On` | 164 |  | `I43_SetImageProcessing`, `I43_SetImageProcessingEnable` | `DspDrv_Set_AfResrc` |
| `80062c80` | `DspDrv_Af_GC_Off` | 20 | Short; only call is to `I43_SetImageProcessingEnable` | `I43_SetImageProcessingEnable` | `DspDrv_Set_AfResrc_Reback` |
| `80062c94` | `DspDrv_Af_GC_On` | 156 | Data: `ulGamma.0`, `af_val_calc_comp_flag` | `I43_SetImageProcessing`, `I43_SetImageProcessingEnable` | `DspDrv_Set_AfResrc` |
| `80062d30` | `DspDrv_Af_CSC1_Off` | 20 | Short; only call is to `I43_SetImageProcessingEnable` | `I43_SetImageProcessingEnable` | `DspDrv_Set_AfResrc_Reback` |
| `80062d44` | `DspDrv_Af_CSC1_On` | 160 |  | `I43_SetImageProcessing`, `I43_SetImageProcessingEnable` | `DspDrv_Set_AfResrc` |
| `80062de4` | `DspDrv_Af_WBC_Off` | 20 | Short; only call is to `I43_SetImageProcessingEnable` | `I43_SetImageProcessingEnable` | `DspDrv_Set_AfResrc_Reback` |
| `80062df8` | `DspDrv_Af_WBC_On` | 108 |  | `I43_SetImageProcessing`, `I43_SetImageProcessingEnable` | `DspDrv_Set_AfResrc` |
| `80062e64` | `DspDrv_AfLow_Pass_Filter_Off` | 20 | Short; only call is to `I43_SetImageProcessingEnable` | `I43_SetImageProcessingEnable` | `DspDrv_Set_AfResrc_Reback` |
| `80062e78` | `DspDrv_Set_AfResrc_Reback` | 364 | Texts: `ce+w`. Data: `af_sys_info`, `af_tar_data`, `af_lens_info` +4 | `Af_Calc_FcsPos2Dis`, `Af_Set_CurAfDistance`, `Af_Set_TarAfDistance`, `Af_Set_VdMsgReq_Flag`, `Af_Thread_Control` +9 | `Af_Adj_Saf_MainSequence`, `Af_Saf_MainSequence`, `Af_SafFlickTest`, `Af_AfAfterZoom_MainSequence`, `Af_Caf_Stop` |
| `80062fe4` | `DspDrv_AfLow_Pass_Filter_On` | 100 |  | `I43_SetImageProcessing`, `I43_SetImageProcessingEnable` | `DspDrv_Set_AfResrc` |
| `80063048` | `DspDrv_Set_AfResrc` | 516 | Texts: `cf+e`, `ce+f+he+f+he+w+f+h`, `ce+w+f`. Data: `af_sys_info`, `sFilterSettingStopped`, `gLPFTest` +1 | `AF_Set_Saf_Run_Flag`, `DspDrv_Zoran_Set_AfFilter`, `DspDrv_Zoran_Set_AfWnd`, `Af_ADS_Caf_GetDoCAF`, `Af_CheckSmartAutoMode` +9 | `Af_Preparation` |
| `8006324c` | `DspDrv_Set_PeakDetect_Info` | 8 | Empty: does nothing | — | `Af_Saf_MainSequence`, `Af_SafFlickTest`, `Af_AfAfterZoom_MainSequence` |
| `80063254` | `DspDrv_Zoran_VDSync_OnOff` | 60 | Data: `onoff_status.0` | `DirectStartVsyncInt`, `DirectStopVsyncInt` | `DspDrv_Set_AfResrc_Reback`, `DspDrv_Set_AfResrc`, `Af_Motion_Detect_Init`, `Af_Caf_Stop` |
| `80063290` | `DspDrv_Zoran_Set_AfFilter` | 660 | Data: `gCoringTest`, `af_sys_info`, `af_statistics` +7 | `I43_StatisticsEnable`, `I43_SetStatistics`, `I43_SetParam`, `Af_Get_Filter_Coring` | `DspDrv_Set_AfResrc`, `Af_Caf_Main` |
| `80063524` | `DspDrv_Zoran_Get_AfStat` | 564 | Data: `gAfHFrameSize`, `gAfVFrameSize`, `af_val_calc_comp_flag` +1 | `AfStatGetSampleLine`, `Af_Calc_Wnd_XYCoord2Index`, `Af_Calc_AfRate` | `AfStatOpenProcessFrame` |
| `80063758` | `DspDrv_Zoran_AuxLight_OnOff` | 108 |  | `I43_SetGPIOEx`, `I43_SelectGPIOEx`, `I43_ConfigGPIOEx` | `DspDrv_Set_AuxLight_OnOff` |
| `800637c4` | `Af_Get_VdMsgReq_Flag` | 12 | Returns `af_vd_msg_req_flag` | — | `DspDrv_Zoran_VdMsg_Send` |
| `800637d0` | `DspDrv_Zoran_VdMsg_Send` | 56 |  | `Af_Get_VdMsgReq_Flag`, `ZoomIF_SendHceMessage` | via pointer: `DspDrv_Set_AfResrc` |
| `80063808` | `Af_Set_VdMsgReq_Flag` | 12 | Sets `af_vd_msg_req_flag` | — | `DspDrv_Wait_VSub`, `DspDrv_Set_AfResrc_Reback` |
| `80063814` | `Af_Get_Filter_Coring_By_Lv` | 184 |  | `AeGetOutInfoAE_OUTINFO_AF1LV` | — |
| `800638cc` | `DspDrv_Zoran_Set_AfWnd` | 732 | Data: `af_sys_info`, `af_ae_info`, `TiltLensAssyCapture` +4 | `Af_Calc_Wnd_AreaInfo2Pix`, `I43_SetStatisticsGeometry`, `Af_GetPhotoSize`, `Af_Calc_Wnd_Pct2Pix` | `DspDrv_Set_AfResrc` |
| `80063ba8` | `FcsDrv_Move` | 60 |  | `Af_FcsDrv_Move_Direct` | `Focus_Tracking`, `Adj_Focus_Cmd_StepMove`, `Adj_Focus_Cmd_PosMove`, `AF_Test_FcsDrv_Move`, `AfCmd_FocusMove` +5 |
| `80063be4` | `FcsDrv_Stop` | 8 | Short; only call is to `AF_ClearMotorPort` | `AF_ClearMotorPort` | `afCmd_FocusTest3`, `afCmd_FocusTest2`, `afCmd_FocusTest1`, `Af_Move`, `Af_Caf_Stop` +2 |
| `80063bec` | `FcsDrv_Hold` | 8 | Short; only call is to `AF_HoldMotorPort` | `AF_HoldMotorPort` | `Af_Caf_Observation`, `Af_Caf_Wait_Stable` |
| `80063bf4` | `FcsDrv_Get_CurPos` | 36 | Short; only call is to `Af_Get_CurFocusPos`. Data: `fcs_info` | `Af_Get_CurFocusPos` | `DspDrv_Set_AfResrc_Reback`, `Focus_Tracking`, `Adj_Af_Af`, `TM_DisplayAE_LV`, `Af_Saf_Scan` +20 |
| `80063c18` | `FcsDrv_Wait_FocusStop` | 8 | Short; only call is to `AF_SetWaitMotorStopFlag` | `AF_SetWaitMotorStopFlag` | `Af_Saf_MainSequence`, `Af_AfAfterZoom_MainSequence`, `Af_Caf_Stop` |
| `80063c20` | `FcsDrv_Get_MoveFlag` | 12 | Returns `AF_Driving` | — | `Af_Caf_Vd_Isr`, `Af_Caf_Main` |
| `80063c2c` | `AF_FocusPosCutRange` | 228 | Data: `af_sys_info`, `af_lens_info` | `Af_Get_ScanDis`, `Af_Calc_Dis2FcsPos` | `Focus_Tracking` |
| `80063d10` | `AF_GetMode` | 12 | Returns `gModeStatus+0x6` | — | `Capture_Shutter1NoCard` |
| `80063d1c` | `AF_GetDefocusStep` | 208 |  | `ConfigGet` | `AF_GetAdjData` |
| `80063dec` | `AF_GetPuntData` | 124 |  | `ConfigGet` | `AF_GetAdjData` |
| `80063e68` | `AF_GetAdjData` | 40 | Data: `AF_PuntStep`, `AF_DefocusStep` | `AF_GetPuntData`, `AF_GetDefocusStep` | `Af_Initial` |
| `80063e90` | `AfGet_MF_DefaultIndex` | 252 | Data: `T_MFDist_100`, `delete_image`, `gMF_IdxIndicator` +1 | `Af_Get_CurAfDistance` | — |
| `80063f8c` | `AfGet_MF_NearLimitIndex` | 156 | Data: `T_NEAR_DIS_MACRO`, `T_MFDist_100` | `AF_GetZoomLevel` | `AfGet_MF_IndexbyZoom`, `Af_LensDrv_MF_Move` |
| `80064028` | `AfGet_MF_IndexbyZoom` | 156 | Data: `gMF_IdxIndicator`, `gMF_preIdxIndicator`, `T_NEAR_DIS_MACRO` +1 | `AF_GetZoomLevel`, `AfGet_MF_NearLimitIndex` | — |
| `800640c4` | `AfGet_MF_Index` | 12 | Returns `gMF_IdxIndicator` | — | `AfLensDrv_MF_Interface` |
| `800640d0` | `Af_LensDrv_MF_Move` | 760 | Data: `gMF_LensMoveFlg`, `gMF_LensMoveDirection`, `gMF_IdxIndicator` +2 | `AfGet_MF_NearLimitIndex`, `Focus_Tracking`, `Af_Set_TarAfDistance` | `AfLensDrv_MF_Interface` |
| `800643c8` | `AfLensDrv_MF_Interface` | 420 | Texts: `Af_LensDrv_MF_Move`. Data: `gMF_LensMoveDirection`, `sCurrButtons` | `Af_LensDrv_Set_MoveFlg`, `OsThreadCreateEx`, `AfGet_MF_Index`, `I43_SetTimer`, `HCE_WaitForTimerMsg` +2 | — |
| `8006456c` | `IS_Curr_MF_Macro` | 8 | Always returns 0 | — | — |
| `80064574` | `AfLensDrv_SetTestPort` | 112 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx` | — |
| `800645e4` | `AfLensDrv_CtrlTestPort_1` | 48 |  | `GpioGroupGet`, `GpioGroupSet` | — |
| `80064614` | `AfLensDrv_CtrlTestPort_2` | 48 |  | `GpioGroupGet`, `GpioGroupSet` | — |
| `80064644` | `AfLensDrv_CtrlTestPort_3` | 48 |  | `GpioGroupGet`, `GpioGroupSet` | — |
| `80064674` | `Af_Initial` | 80 | Data: `AF_PuntStep` | `AF_GetAdjData`, `AF_SetOSCL`, `Af_Calc_StartFocusPosition`, `MDIC_GPIO_Init`, `MDIC_SPI_GPIO_Init` +3 | `Af_Control_Main` |
| `800646c4` | `AF_SetZoomOpenClose_Run_Flag` | 12 | Sets `_gAF_bZmOpenClose_Run_Flag` | — | `Lens_Open`, `Lens_Close`, `Focus_ISR`, `CHK_Zoom_Error`, `Zoom_Open_DRV` |
| `800646d0` | `Lens_Open` | 76 | Data: `gZoomStatus`, `AF_bOpenFinish` | `AF_SetZoomOpenClose_Run_Flag`, `AfLensDrv_LensOpen_STS` | `Zoom_Backlash_STS`, `Af_Control_Main`, `AfCmd_LensOpen` |
| `8006471c` | `Lens_Close` | 56 | Data: `AF_bOpenFinish`, `gZoomStatus` | `AF_SetZoomOpenClose_Run_Flag`, `AfLensDrv_LensClose_STS` | `FuncAf_Drv_MoveZoomStep`, `Af_Control_Main`, `AfCmd_LensClose` |
| `80064754` | `AF_SetZoomStatus` | 12 | Sets `_gAF_bZmTrackOn` | — | `Zoom_Optic_Wide`, `Zoom_Optic_Tele`, `Lens_Init_Pos`, `FuncAf_Drv_MoveZoomStep`, `FuncAf_Drv_MoveZoomStep_STS` +2 |
| `80064760` | `Zoom_Optic_Wide` | 40 |  | `AF_SetZoomStatus`, `AfLensDrv_ZoomTrack_STS` | `Af_Control_Main` |
| `80064788` | `Zoom_Optic_Tele` | 40 |  | `AF_SetZoomStatus`, `AfLensDrv_ZoomTrack_STS` | `Af_Control_Main` |
| `800647b0` | `Zoom_SMacro_MoveToWide` | 8 | Short; only call is to `AfLensDrv_SMacroZoomMoveWide` | `AfLensDrv_SMacroZoomMoveWide` | `Af_Control_Main` |
| `800647b8` | `AF_GetZoomStatus` | 12 | Returns `_gAF_bZmTrackOn` | — | `S_CheckBattLevel`, `FuncAf_Drv_MoveZoomStep`, `Af_Get_ZooomDirectionFlag`, `AeIsLensDriving`, `AeIsLensDrivingZoom` +13 |
| `800647c4` | `AF_GetZoomOpenClose_Run_Flag` | 12 | Returns `_gAF_bZmOpenClose_Run_Flag` | — | `S_CheckBattLevel`, `AfZoomDrv_ZoomOpenWithFocus_STS`, `BatteryStartLvlChk`, `S_ControlLcdon`, `AeIsLensDriving` +3 |
| `800647d0` | `AF_Set_Saf_Run_Flag` | 12 | Sets `_gAF_bSaf_Run_Flag` | — | `DspDrv_Set_AfResrc_Reback`, `DspDrv_Set_AfResrc` |
| `800647dc` | `AF_Get_Saf_Run_Flag` | 24 | Data: `AF_Driving`, `_gAF_bSaf_Run_Flag` | — | `S_CheckBattLevel`, `AeIsLensDriving`, `AeIsLensDrivingAF`, `Btn_PowerButtonProcessKey`, `HCE_WaitForMsg` |
| `800647f4` | `AF_GetZoomLevel` | 12 | Returns `gZoomStatus+0xa` | — | `OIS_Enable`, `OIS_Enable_Movie`, `AfGet_MF_NearLimitIndex`, `AfGet_MF_IndexbyZoom`, `Is_CurZoomLevel_Minimum` +20 |
| `80064800` | `AF_GetZoomPulse` | 12 | Returns `gZoomStatus+0x8` | — | `Af_Get_LensInfo`, `Adj_Af_Zoom`, `IPC_GetZoomPulse`, `Adj_Punt_Display_ErrorInfo` |
| `8006480c` | `AF_GetZoomTime` | 8 | Always returns 0 | — | — |
| `80064814` | `AF_SetBtnEvent` | 8 | Always returns 0 | — | `Shutter1_Process` |
| `8006481c` | `AF_SetPreviewCafState` | 8 | Always returns 0 | — | — |
| `80064824` | `AF_SetZoomReleaseForADS` | 8 | Always returns 0 | — | — |
| `8006482c` | `Af_CheckSmartAutoMode` | 20 | Data: `gModeStatus` | — | `DspDrv_Set_AfResrc`, `AF_check_SCEAN_NIGHT`, `IS_CurrSceneBLPortrait`, `Af_Get_SysInfo`, `HCE_WaitForMsg` +4 |
| `80064840` | `AF_check_SCEAN_NIGHT` | 68 |  | `Af_CheckSmartAutoMode`, `ADS_GetPreviewNightState` | `Af_Calc_LowCon_Dis` |
| `80064884` | `Af_GetCCDStatus` | 8 | Always returns 1 | — | `Af_Get_AreaInfo` |
| `8006488c` | `Af_ADS_Caf_SetDoCAF` | 36 | Data: `sCAFOn` | — | `SmartAuto_MacroDetection_Create`, `SmartAuto_MacroDetection_Destroy`, `SmartAuto_MacroDetection_Botton_Proc` |
| `800648b0` | `Af_ADS_Caf_GetDoCAF` | 12 | Returns `sCAFOn` | — | `DspDrv_Set_AfResrc`, `Af_LensDrv_Wait_IrisStop`, `Capture_Shutter1_APart`, `Capture_Shutter1NoCard`, `HCE_WaitForMsg` |
| `800648bc` | `IS_CurrSceneBLPortrait` | 84 |  | `Af_CheckSmartAutoMode`, `ADS_GetCurrentScene` | `Af_Get_AreaInfo` |
| `80064910` | `FocusOpen` | 8 | Short; only call is to `Focus_Open` | `Focus_Open` | `Af_Control_Main`, `AfCmd_FocusOpen`, `afCmd_FocusTest3`, `afCmd_FocusTest2`, `afCmd_FocusTest1` |
| `80064918` | `FocusClose` | 8 | Short; only call is to `Focus_Close` | `Focus_Close` | `Af_Control_Main`, `AfCmd_FocusClose`, `afCmd_FocusTest3`, `afCmd_FocusTest2`, `afCmd_FocusTest1` |
| `80064920` | `Af_Set_CurAfDistance` | 12 | Sets `AF_CurDistance` | — | `DspDrv_Set_AfResrc_Reback`, `Focus_Tracking`, `Focus_ISR` |
| `8006492c` | `Focus_Tracking` | 356 | Data: `af_sys_info`, `af_lens_info`, `af_ae_info` +1 | `Af_Get_SysInfo`, `Af_Get_LensInfo`, `Af_Calc_Dis2FcsPos`, `AF_FocusPosCutRange`, `FcsDrv_Get_CurPos` +4 | `Af_LensDrv_MF_Move`, `Lens_Init_Pos`, `AfLensDrv_FocusTrackWhenZooming`, `AfLensDrv_ZoomingForMovie_STS`, `Adj_Focus_Cmd_DistMove` +2 |
| `80064a90` | `Lens_Init_Pos` | 80 | Data: `AF_bOpenFinish` | `AF_SetZoomStatus`, `AF_GetAfZoneDistance`, `Focus_Tracking` | `Af_Control_Main` |
| `80064ae0` | `AfLensIf_Wait_LensMoveDone` | 48 |  | `OsThreadSleepMS`, `Af_Get_OutInfo` | `Af_LensDrv_Set_MoveFlg` |
| `80064b10` | `Af_LensDrv_Wait_AnalogMovement` | 8 | Empty: does nothing | — | — |
| `80064b18` | `Af_LensDrv_Set_LensStopFlag` | 20 | Short; only call is to `Af_Set_OutInfo`. Data: `gLens_Info` | `Af_Set_OutInfo` | `AfLensDrv_MF_Interface`, `FuncAf_Drv_MoveZoomStep`, `Af_Control_Main`, `Af_Move`, `CAf_Move` |
| `80064b2c` | `Af_LensDrv_Wait_IrisStop` | 76 |  | `AeCkIrisDriving`, `Af_ADS_Caf_GetDoCAF`, `OsThreadSleepMS` | `Af_LensDrv_Set_MoveFlg` |
| `80064b78` | `Af_LensDrv_Set_MoveFlg` | 200 | Data: `gLens_Info` | `Af_Set_OutInfo`, `AfLensIf_Wait_LensMoveDone`, `Af_LensDrv_Wait_IrisStop` | `AfLensDrv_MF_Interface`, `FuncAf_Drv_MoveZoomStep`, `Af_Control_Main`, `Af_Move`, `CAf_Move` |
| `80064c40` | `FuncAf_Drv_MoveZoomStep` | 168 |  | `Af_LensDrv_Set_MoveFlg`, `AF_SetZoomStatus`, `FuncAf_Drv_MoveZoomStep_STS`, `OsThreadSleepMS`, `AF_GetZoomStatus` +2 | `Zoom_Backlash_STS`, `Adj_Af_Zoom`, `TM_CheckShutterGainAdj`, `Cmd_PowerOFF`, `TM_Optional_PowerOFF` +3 |
| `80064ce8` | `Af_Get_CurAfDistance` | 12 | Returns `AF_CurDistance` | — | `AfGet_MF_DefaultIndex`, `AfCmd_GetAfInfo` |
| `80064cf4` | `Af_Set_TarAfDistance` | 12 | Sets `AF_TarDistance` | — | `DspDrv_Set_AfResrc_Reback`, `Af_LensDrv_MF_Move`, `AF_GetAfZoneDistance`, `Focus_ISR` |
| `80064d00` | `Af_Get_TarAfDistance` | 12 | Returns `AF_TarDistance` | — | `AfLensDrv_FocusTrackWhenZooming`, `AfLensDrv_ZoomingForMovie_STS`, `AfCmd_GetAfInfo` |
| `80064d0c` | `Af_Get_ZooomDirectionFlag` | 60 | Data: `gZoomStatus` | `AF_GetZoomStatus` | `IPC_GetInfoZoom` |
| `80064d48` | `Af_Get_ZoomStopAddr` | 12 | Data: `gZoomStatus` | — | `IPC_GetInfoZoom` |
| `80064d54` | `Af_Get_ZoomMaxLevel` | 8 | Always returns 11 | — | `IPC_GetInfoZoom` |
| `80064d5c` | `Af_LensDrv_ZoomingForMovie` | 8 | Short; only call is to `AfLensDrv_ZoomingForMovie_STS` | `AfLensDrv_ZoomingForMovie_STS` | `Af_Control_Main` |
| `80064d64` | `Af_Get_MovieModeMinZoomLevelEscapingLDC` | 8 | Always returns 3 | — | `IPC_GetInfoMinZoomForMovie` |
| `80064d6c` | `Af_GetMinZoomLevel` | 88 | Data: `gModeStatus` | `ConfigGet` | `Is_CurZoomLevel_Minimum` |
| `80064dc4` | `Is_CurZoomLevel_Minimum` | 48 |  | `AF_GetZoomLevel`, `Af_GetMinZoomLevel` | — |
| `80064df4` | `Af_Calc_StartFocusPosition` | 64 | Data: `sFocusInfo` | — | `Af_Initial` |
| `80064e34` | `AF_InitGpioForPI` | 48 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx` | `AF_CreateDriver` |
| `80064e64` | `AF_CreateDriver` | 36 | Short; only call is to `AF_InitGpioForPI`. Data: `sFocusInfo` | `AF_InitGpioForPI` | `ZoomInit` |
| `80064e88` | `AF_ClearMotorPort` | 132 | Data: `sFocusInfo` | `MDIC_Focus_Drive` | `FcsDrv_Stop` |
| `80064f0c` | `AF_HoldMotorPort` | 132 | Data: `sFocusInfo` | `MDIC_Focus_Drive` | `FcsDrv_Hold` |
| `80064f90` | `AF_GetPIStatus` | 40 | Short; only call is to `GpioGroupGet` | `GpioGroupGet` | `Focus_Open`, `Focus_CloseStart`, `Focus_Reclose_ISR`, `Focus_ISR`, `CHK_Zoom_Error` +2 |
| `80064fb8` | `Focus_Open` | 268 | Data: `sFocusInfo`, `AFPI_State`, `AF_Driving` +3 | `PISensorOn`, `AF_GetPIStatus`, `I43_ConfigGPIOFunc`, `I43_SetGPIOFunc`, `MDIC_Focus_Drive` | `FocusOpen`, `CHK_Zoom_Error`, `Zoom_Open_DRV` |
| `800650c4` | `Focus_CloseStart` | 392 | Data: `sFocusInfo`, `AFPI_State`, `gAfTestCount` +2 | `PISensorOn`, `AF_GetPIStatus`, `I43_ConfigGPIOFunc`, `I43_SetGPIOFunc`, `MDIC_Focus_Drive` +1 | `Focus_Close`, `AfZoomDrv_ZoomOpenWithFocus_STS`, `CHK_Zoom_Error`, `AfLensDrv_LensOpen_STS` |
| `8006524c` | `Af_Get_CurFocusPos` | 12 | Returns `sFocusInfo+0x4` | — | `FcsDrv_Get_CurPos`, `Af_FcsDrv_Move_Direct` |
| `80065258` | `Af_Set_CurFocusPos` | 52 | Data: `sFocusInfo` | `Af_Set_OutInfo` | `Af_FcsDrv_Move_Direct`, `Focus_ISR` |
| `8006528c` | `AF_GetAfZoneDistance` | 84 | Data: `af_sys_info` | `Af_Get_SysInfo`, `Af_Set_TarAfDistance` | `Lens_Init_Pos` |
| `800652e0` | `AF_SetWaitMotorStopFlag` | 64 | Data: `AF_Driving` | `OsThreadSleepMS` | `FcsDrv_Wait_FocusStop`, `Af_FcsDrv_Move_Direct`, `Focus_Close`, `AfZoomDrv_ZoomOpenWithFocus_STS` |
| `80065320` | `Af_FcsDrv_Move_Direct` | 400 | Data: `AF_Driving`, `sFocusInfo` | `I43_ConfigGPIOFunc`, `I43_SetGPIOFunc`, `MDIC_Focus_Drive`, `AF_SetWaitMotorStopFlag`, `Af_Get_CurFocusPos` +1 | `FcsDrv_Move` |
| `800654b0` | `Focus_Close` | 92 | Data: `Focus_Reclose` | `Focus_CloseStart`, `AF_SetWaitMotorStopFlag` | `FocusClose`, `AfZoomDrv_ZoomOpenWithFocus_STS`, `AfLensDrv_LensClose_STS` |
| `8006550c` | `AF_SetOSCL` | 128 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `I43_SetCounter`, `I43_ConfigCounter` | `Af_Initial` |
| `8006558c` | `Focus_Drv_ISR` | 24 | Short; only call is to `I43_SetGPIOFunc`. Data: `AF_Driving` | `I43_SetGPIOFunc` | via pointer: `Af_FcsDrv_Move_Direct` |
| `800655a4` | `Focus_ISR_STOP` | 8 | Short; only call is to `MDIC_Serial_Write` | `MDIC_Serial_Write` | `Focus_Reclose_ISR`, `Focus_ISR` |
| `800655ac` | `Focus_Reclose_ISR` | 408 | Data: `AFPI_State`, `sFocusInfo`, `AF_Driving` +1 | `Focus_ISR_STOP`, `I43_SetGPIOFunc`, `AF_GetPIStatus`, `Af_SetLogFileLensOperation_STS` | via pointer: `Focus_CloseStart` |
| `80065744` | `Focus_ISR` | 692 | Data: `AFPI_State`, `sFocusInfo`, `AFPI_Chk_Count` +5 | `Focus_ISR_STOP`, `AF_SetZoomOpenClose_Run_Flag`, `Af_Set_CurFocusPos`, `I43_SetGPIOFunc`, `Af_Set_TarAfDistance` +3 | via pointer: `Focus_Open`, `Focus_CloseStart` |
| `800659f8` | `ZoomInit` | 72 | Data: `gZoomStatus`, `Zoom_Error_count` | `ZoomGpioInit`, `AF_CreateDriver` | `Af_Initial` |
| `80065a40` | `AfZoomDrv_EnableZPIA_ISR` | 8 | Empty: does nothing | — | `CHK_Zoom_Error`, `Zoom_Open_DRV` |
| `80065a48` | `AfZoomDrv_SetZoomBrakePos` | 292 | Data: `gZoomBrakeFlag`, `gZoomStatus`, `ZoomDrvState` | `I43_SendMessage` | `AfZoomDrv_WaitZoomRelease_STS`, `Zoom_Tracking_DRV` |
| `80065b6c` | `AfZoomDrv_WaitZoomRelease_STS` | 440 | Data: `gZoomStatus`, `gZoomDrivingForExitSec`, `sCurrButtons` +6 | `HCE_WaitForMsg`, `AfZoomDrv_SetZoomBrakePos`, `Hce_ButtonEnable`, `I43_SendHCEMessage`, `OsThreadSleepMS` +2 | `AfLensDrv_ZoomTrack_STS` |
| `80065d24` | `Zoom_Get_ZPIA` | 48 | Short; only call is to `GpioGroupGet`. Data: `gZoomStatus` | `GpioGroupGet` | `Focus_CloseStart`, `ZoomClose_STS`, `Zoom_Backlash_STS`, `CHK_Zoom_Error`, `ZPIA_Check_State` +4 |
| `80065d54` | `Af_GetZoomPICount` | 12 | Returns `gZoomStatus+0x8` | — | `Af_SetLogFileLensOperation_STS` |
| `80065d60` | `FuncAf_SetBacklashValue` | 80 | Data: `sZoomBacklashValue` | `ConfigGet` | `Af_Initial` |
| `80065db0` | `FuncAf_GetBacklashValue` | 12 | Returns `sZoomBacklashValue` | — | `Af_CompensateBacklash`, `Zoom_Close_DRV` |
| `80065dbc` | `Af_CompensateBacklash` | 120 |  | `FuncAf_GetBacklashValue` | `FuncAf_Drv_MoveZoomStep_STS`, `AfZoomDrv_SMacroZoomMoveWide`, `Zoom_Shifting`, `AfZoomDrv_StartZoomTrack_STS`, `CHK_Zoom_Error` |
| `80065e34` | `AfZoomDrv_EnableZPIBC_ISR` | 64 |  | `I43_ConfigGPIOFunc`, `I43_SetGPIOFunc` | `FuncAf_Drv_MoveZoomStep_STS`, `AfZoomDrv_SMacroZoomMoveWide`, `Zoom_Shifting`, `AfZoomDrv_StartZoomTrack_STS`, `ZoomClose_STS` +2 |
| `80065e74` | `AfZoomDrv_DisableZPIBC_ISR` | 56 |  | `I43_ConfigGPIOFunc`, `I43_SetGPIOFunc` | `CHK_Zoom_Error`, `Zoom_Open_DRV` |
| `80065eac` | `AfZoomDrv_EnableZoomErrChk_ISR` | 64 |  | `DirectPwmTimerConfig`, `DirectPwmTimerAddEx` | `FuncAf_Drv_MoveZoomStep_STS`, `AfZoomDrv_SMacroZoomMoveWide`, `Zoom_Shifting`, `AfZoomDrv_StartZoomTrack_STS`, `ZoomClose_STS` +4 |
| `80065eec` | `FuncAf_Drv_MoveZoomStep_STS` | 700 | Data: `gZoomStatus`, `ZoomMode`, `gZoomBrakeFlag` +1 | `ZoomClose`, `PISensorOn_part`, `Af_CompensateBacklash`, `AfZoomDrv_EnableZPIBC_ISR`, `AfZoomDrv_EnableZoomErrChk_ISR` +5 | `FuncAf_Drv_MoveZoomStep` |
| `800661a8` | `AfZoomDrv_SMacroZoomMoveWide` | 344 | Data: `gZoomStatus`, `MIN_ZOOM_LEVEL`, `ZoomMode` +3 | `PISensorOn_part`, `Af_CompensateBacklash`, `AfZoomDrv_EnableZPIBC_ISR`, `AfZoomDrv_EnableZoomErrChk_ISR`, `PWM_ZoomDrive` +4 | `AfLensDrv_SMacroZoomMoveWide` |
| `80066300` | `Zoom_Shifting` | 324 | Data: `gZoomStatus`, `MIN_ZOOM_LEVEL`, `ZoomMode` +2 | `PISensorOn_part`, `Af_CompensateBacklash`, `AfZoomDrv_EnableZPIBC_ISR`, `AfZoomDrv_EnableZoomErrChk_ISR`, `PWM_ZoomDrive` +2 | `AfLensDrv_ZoomingForMovie_STS` |
| `80066444` | `AfZoomDrv_StartZoomTrack_STS` | 488 | Data: `ZoomMode`, `Zoom_Error_count`, `gZoomStatus` +5 | `Af_CompensateBacklash`, `UI_Display_Zoom_Indicator`, `PISensorOn_part`, `AfZoomDrv_EnableZPIBC_ISR`, `AfZoomDrv_EnableZoomErrChk_ISR` +4 | `AfLensDrv_ZoomTrack_STS` |
| `8006662c` | `ZoomClose_STS` | 268 | Data: `ZoomMode`, `Zoom_Error_count`, `gLensOpenCloseInitCount` +6 | `PISensorOn`, `Zoom_Get_ZPIA`, `AfZoomDrv_EnableZPIBC_ISR`, `AfZoomDrv_EnableZoomErrChk_ISR`, `PWM_ZoomDrive` +1 | `Zoom_Backlash_STS`, `CHK_Zoom_Error`, `AfLensDrv_LensClose_STS`, `AfCmd_ZoomClose` |
| `80066738` | `Zoom_Backlash_STS` | 1064 | Texts: `BACKLASH TEST`, `LASH TEST`, `TEST` +1. Data: `ZoomDrvState`, `ZPIA_Detected`, `Backlash_stop_pnt` | `OSDClearPart`, `OSDTextMsg`, `OsThreadSleepMS`, `PISensorOn`, `Zoom_Get_ZPIA` +10 | `Adj_Backlash_Execute` |
| `80066b60` | `AfZoomDrv_ZoomOpenWithFocus_STS` | 464 | Data: `Focus_Reclose`, `AF_Close_Err`, `gZoomStatus` +8 | `AF_SetWaitMotorStopFlag`, `Af_SetLogFileLensOperation_STS`, `AfZoomDrv_EnableZPIBC_ISR`, `AfZoomDrv_EnableZoomErrChk_ISR`, `PWM_ZoomDrive` +6 | `AfLensDrv_LensOpen_STS` |
| `80066d30` | `AfZoomDrv_DisableZoomErrChk_ISR` | 8 | Short; only call is to `DirectPwmTimerStop` | `DirectPwmTimerStop` | `CHK_Zoom_Error`, `Zoom_Tracking_DRV`, `Zoom_Open_DRV` |
| `80066d38` | `ZoomGpioInit` | 144 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx` | `ZoomInit` |
| `80066dc8` | `PWM_GPIO_Dir_Set` | 244 | Texts: `PWM_GPIO_Dir_Set ERRRRRRRROR!`. Data: `preDir` | `Printf_FB`, `MDIC_Zoom_Drive`, `I43_SelectGPIOEx`, `I43_ConfigGPIOEx` | `PWM_ZoomDrive`, `ZoomStop` |
| `80066ebc` | `PWM_ZoomDrive` | 200 |  | `PWM_GPIO_Dir_Set`, `I43_SetCounter`, `I43_ConfigCounter`, `I43_SetGPIOEx` | `FuncAf_Drv_MoveZoomStep_STS`, `AfZoomDrv_SMacroZoomMoveWide`, `Zoom_Shifting`, `AfZoomDrv_StartZoomTrack_STS`, `ZoomClose_STS` +7 |
| `80066f84` | `ZoomStop` | 144 |  | `I43_SetCounter`, `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `GpioGroupSet`, `PWM_GPIO_Dir_Set` | `AfZoomDrv_ZoomOpenWithFocus_STS`, `CHK_Zoom_Error`, `Zoom_Tracking_DRV`, `Zoom_Backlash`, `Zoom_Close_DRV` +2 |
| `80067014` | `AfZoomDrv_ZoomOff` | 136 |  | `I43_SetCounter`, `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `GpioGroupSet` | `CHK_Zoom_Error` |
| `8006709c` | `PISensorOff` | 8 | Short; only call is to `MDIC_Sensor_Control` | `MDIC_Sensor_Control` | `AfZoomDrv_ZoomOpenWithFocus_STS`, `CHK_Zoom_Error`, `AfLensDrv_LensClose_STS` |
| `800670a4` | `PISensorOn` | 56 | Data: `Sensor_set_Time` | `MDIC_Sensor_Control`, `OsThreadSleepMS` | `Focus_Open`, `Focus_CloseStart`, `ZoomClose_STS`, `Zoom_Backlash_STS`, `CHK_Zoom_Error` |
| `800670dc` | `PISensorOn_part` | 56 | Data: `Sensor_set_Time` | `MDIC_Sensor_Control`, `OsThreadSleepMS` | `FuncAf_Drv_MoveZoomStep_STS`, `AfZoomDrv_SMacroZoomMoveWide`, `Zoom_Shifting`, `AfZoomDrv_StartZoomTrack_STS` |
| `80067114` | `ZPI_UpDown_Counter` | 60 | Data: `gZoomStatus` | — | `ZPI_Counter` |
| `80067150` | `ZPIA_Detector` | 240 | Data: `ZoomMode`, `ZoomDrvState`, `ZPIA_State` +2 | `I43_SetGPIOFunc` | `ZPIA_Check_State` |
| `80067240` | `CHK_Zoom_Error` | 1680 | Data: `ZoomMode`, `gZoomStatus`, `Zoom_Error_count` +12 | `AfZoomDrv_DisableZoomErrChk_ISR`, `ZoomStop`, `AfZoomDrv_DisableZPIBC_ISR`, `AF_SetZoomOpenClose_Run_Flag`, `PWM_ZoomDrive` +14 | via pointer: `AfZoomDrv_EnableZoomErrChk_ISR` |
| `800678d0` | `Uniform_Driving` | 460 | Data: `uniform_driving_cnt`, `gulChipFreq`, `pre_time` +5 | `_tx_counter_get`, `PWM_ZoomDrive` | `Zoom_Tracking_DRV` |
| `80067a9c` | `Zoom_Tracking_DRV` | 520 | Texts: `ZOOM TRACKING DRV INVALID`. Data: `ZoomDrvState`, `gZoomStatus`, `MIN_ZOOM_LEVEL` +2 | `Printf_FB`, `Uniform_Driving`, `I43_SendMessage`, `ZoomStop`, `AfZoomDrv_DisableZoomErrChk_ISR` +2 | `ZPI_Counter` |
| `80067ca4` | `ZPIA_Check_State` | 144 | Data: `gtmpzpia`, `ZPIA_Detected`, `ZoomMode` | `Zoom_Get_ZPIA`, `ZPIA_Detector`, `Af_SetLogFileLensOperation_STS` | `Zoom_Backlash`, `Zoom_Close_DRV`, `Zoom_Open_DRV` |
| `80067d34` | `Zoom_Backlash` | 296 | Data: `ZoomDrvState`, `gZoomStatus`, `Backlash_stop_pnt` +1 | `ZPIA_Check_State`, `ZoomStop` | `ZPI_Counter` |
| `80067e5c` | `Zoom_Close_DRV` | 404 | Data: `ZoomDrvState`, `ZoomCloseStartPos`, `gZoomStatus` +1 | `ZPIA_Check_State`, `ZoomStop`, `PWM_ZoomDrive`, `FuncAf_GetBacklashValue` | `ZPI_Counter` |
| `80067ff0` | `Zoom_Open_DRV` | 644 | Data: `ZoomDrvState`, `gZoomStatus`, `ZPIA_State` +4 | `ZPIA_Check_State`, `ZoomStop`, `AfZoomDrv_DisableZoomErrChk_ISR`, `AfZoomDrv_EnableZPIA_ISR`, `AfZoomDrv_EnableZoomErrChk_ISR` +4 | `ZPI_Counter` |
| `80068274` | `ZPI_Counter` | 120 | Data: `ZoomMode` | `ZPI_UpDown_Counter`, `Zoom_Tracking_DRV`, `Zoom_Backlash`, `Zoom_Open_DRV`, `Zoom_Close_DRV` | via pointer: `AfZoomDrv_EnableZPIBC_ISR` |
| `800682ec` | `AfLensDrv_LensOpen_STS` | 40 |  | `Focus_CloseStart`, `Zoom_Get_ZPIA`, `AfZoomDrv_ZoomOpenWithFocus_STS` | `Lens_Open` |
| `80068314` | `AfLensDrv_LensClose_STS` | 100 |  | `Focus_Close`, `Zoom_Get_ZPIA`, `ZoomClose_STS`, `OsThreadSleepMS`, `HCE_WaitForUserMsg` +2 | `Lens_Close`, `Zoom_Backlash_STS` |
| `80068378` | `AfLensDrv_FocusTrackWhenZooming` | 156 | Data: `FocusTrackWhenZoomEnterFlag.0`, `gModeStatus`, `sSysSet` | `Af_Get_TarAfDistance`, `Focus_Tracking`, `GetHceStatus`, `AF_GetZoomLevel` | `AfLensDrv_ZoomTrack_STS`, `HceMain`, `HCE_OnUserMsg`, `HCE_WaitForMsg` |
| `80068414` | `AfLensDrv_ZoomingForMovie_STS` | 200 | Data: `Zoom_Chk_Time_ref`, `MIN_ZOOM_LEVEL`, `gZoomStatus` | `ConfigGet`, `AF_SetZoomStatus`, `Zoom_Shifting`, `Af_Get_TarAfDistance`, `Focus_Tracking` | `Af_LensDrv_ZoomingForMovie` |
| `800684dc` | `Af_SetLogFileLensOperation_STS` | 104 |  | `AF_GetPIStatus`, `Zoom_Get_ZPIA`, `Af_GetZoomPICount`, `Af_SetLogFileLensOperation` | `Focus_Reclose_ISR`, `Focus_ISR`, `AfZoomDrv_StartZoomTrack_STS`, `AfZoomDrv_ZoomOpenWithFocus_STS`, `ZPIA_Check_State` +1 |
| `80068544` | `AfLensDrv_ZoomTrack_STS` | 148 | Data: `gZoomStatus` | `AfZoomDrv_StartZoomTrack_STS`, `AfZoomDrv_WaitZoomRelease_STS`, `AfLensDrv_FocusTrackWhenZooming`, `OsThreadSleepMS`, `Hce_ButtonEnable` +1 | `Zoom_Optic_Wide`, `Zoom_Optic_Tele` |
| `800685d8` | `AfLensDrv_SMacroZoomMoveWide` | 8 | Short; only call is to `AfZoomDrv_SMacroZoomMoveWide` | `AfZoomDrv_SMacroZoomMoveWide` | `Zoom_SMacro_MoveToWide` |
| `800685e0` | `MDIC_GPIO_Init` | 64 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `I43_SetGPIOEx` | `Af_Initial` |
| `80068620` | `MDIC_SPI_GPIO_Init` | 160 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `I43_SetGPIOEx` | `Af_Initial` |
| `800686c0` | `MDIC_Shutter_Initial` | 8 | Empty: does nothing | — | — |
| `800686c8` | `MDIC_ZoomVotage_Control` | 8 | Empty: does nothing | — | — |
| `800686d0` | `MDIC_Sensor_Control` | 48 |  | `MDIC_Serial_Write` | `PISensorOff`, `PISensorOn`, `PISensorOn_part`, `AfCmd_SensorCtrl` |
| `80068700` | `MDIC_Common_Initial` | 48 | Short; only call is to `MDIC_Serial_Write` | `MDIC_Serial_Write` | `MDIC_Initial` |
| `80068730` | `MDIC_Zoom_Initial` | 40 | Short; only call is to `MDIC_Serial_Write` | `MDIC_Serial_Write` | `MDIC_Initial` |
| `80068758` | `MDIC_Focus_Initial` | 104 |  | `MDIC_Serial_Write` | `MDIC_Initial` |
| `800687c0` | `MDIC_Initial` | 44 |  | `MDIC_Common_Initial`, `MDIC_Focus_Initial`, `MDIC_Zoom_Initial`, `MDIC_Iris_Initial` | `Af_Initial` |
| `800687ec` | `MDIC_Shutter_Drive` | 60 |  | `MDIC_Serial_Write` | `AeSetMotorDriverOpenState`, `AeSetMotorDriverCloseState` |
| `80068828` | `MDIC_Zoom_Drive` | 52 |  | `MDIC_Serial_Write` | `PWM_GPIO_Dir_Set` |
| `8006885c` | `MDIC_Focus_Drive` | 424 |  | `MDIC_Serial_Write` | `AF_ClearMotorPort`, `AF_HoldMotorPort`, `Focus_Open`, `Focus_CloseStart`, `Af_FcsDrv_Move_Direct` |
| `80068a04` | `MDIC_All_Off` | 8 | Empty: does nothing | — | — |
| `80068a0c` | `MDIC_SPICLOSE` | 64 |  | `I43_SetGPIOEx` | — |
| `80068a4c` | `AfSetCurReqID` | 12 | Sets `gAfReqID` | — | `Af_Control_Main` |
| `80068a58` | `Af_Control_Main` | 680 | Data: `sSysSet`, `gModeStatus`, `caf_info` +1 | `AfSetCurReqID`, `Af_LensDrv_Set_MoveFlg`, `Lens_Init_Pos`, `Af_LensDrv_Set_LensStopFlag`, `Zoom_SMacro_MoveToWide` +18 | `InitPreBootProc1`, `ZoomOpen`, `ZoomClose`, `CheckZoomLensOpen`, `PreviewZoomOut` +29 |
| `80068d00` | `AfGetCurReqID` | 12 | Returns `gAfReqID` | — | `Af_Get_AreaInfo`, `Af_Set_MultiIrisLevelInfo` |
| `80068d0c` | `Af_Get_SysInfo` | 956 | Data: `gModeStatus`, `sSysSet`, `caf_info` +1 | `Af_CheckSmartAutoMode`, `FD_FRStatus`, `For_3A_Get_Face_Enable`, `ConfigGet`, `AeGetParamInfo` +5 | `Focus_Tracking`, `AF_GetAfZoneDistance`, `Af_Set_sys_info`, `Af_Set_Default_Info`, `Af_Get_SelfGuideSound_Info` +1 |
| `800690c8` | `Af_Get_LensInfo` | 260 | Data: `T_FNO`, `T_ZOOM_FL`, `T_FCS_MTF_SHIFT_PULS` +1 | `AF_GetZoomLevel`, `AF_GetZoomPulse`, `Af_Calc_Iris_Shift_Puls`, `Af_Calc_Zoom_High_Step`, `Af_Calc_K_Value` +2 | `Focus_Tracking`, `Af_Set_lens_info`, `Af_Set_Default_Info`, `Af_Preparation` |
| `800691cc` | `Af_Get_AdjInfo` | 228 | Data: `T_ZOOM_INF_ADJ_DESIGN_PULS`, `T_FCS_INF_ADJ_DESIGN_PULS`, `AF_PuntStep` +1 | `Af_Calc_Adj_InfPos` | `Af_Ram_Init` |
| `800692b0` | `Af_Get_ScriptInfo` | 332 | Data: `AF_ProductionSt`, `AF_ProductionEd`, `af_lens_info` +4 | `AF_GetZoomLevel` | `Af_Preparation` |
| `800693fc` | `Af_Get_AreaInfo` | 4080 | Data: `af_ae_info`, `af_para`, `af_lens_info` +5 | `For_3A_Get_Face_Info`, `AfGetCurReqID`, `OBJTracking_IsObjectExist`, `OBJTracking_GetObjCoordInfo`, `AppMgr_GetHashValue` +7 | `Af_Get_SelfGuideSound_Info`, `Af_Preparation` |
| `8006a3ec` | `Af_Ram_Init` | 100 | Data: `af_adj_info`, `caf_info` | `memset`, `Af_Get_AdjInfo`, `I43_SetParam`, `Af_Saf_InitParams` | `Af_Control_Main` |
| `8006a450` | `Af_Get_sys_info` | 96 | Data: `af_sys_info` | — | `AfCmd_GetAfInfo` |
| `8006a4b0` | `Af_Set_sys_info` | 12 | Short; only call is to `Af_Get_SysInfo`. Data: `af_sys_info` | `Af_Get_SysInfo` | — |
| `8006a4bc` | `Af_Get_ae_info` | 88 | Data: `af_ae_info` | — | — |
| `8006a514` | `Af_Get_lens_info` | 80 | Data: `af_lens_info` | — | `AfCmd_GetAfInfo` |
| `8006a564` | `Af_Set_lens_info` | 28 | Short; only call is to `Af_Get_LensInfo`. Data: `af_lens_info`, `af_ae_info`, `af_adj_info` | `Af_Get_LensInfo` | — |
| `8006a580` | `Af_Set_MultiIrisLevelInfo` | 176 | Data: `T_MULTI_IRIS_LIMIT` | `AF_GetZoomLevel`, `AfGetCurReqID`, `AeConvAV2IDX` | `Af_Get_AeInfo` |
| `8006a630` | `Af_Get_AeInfo` | 292 |  | `AeGetParamInfo`, `Af_Set_MultiIrisLevelInfo`, `GetNumberOfVD`, `AeGetOutInfoAE_OUTINFO_AF2LV`, `AeGetOutInfoAE_OUTINFO_AF1LV` +2 | `Af_Set_Default_Info`, `Af_Preparation`, `Af_Caf_Main` |
| `8006a754` | `Af_Set_Default_Info` | 76 | Data: `af_sys_info`, `af_ae_info`, `af_lens_info` +1 | `Af_Get_SysInfo`, `Af_Get_AeInfo`, `Af_Get_LensInfo` | `AfCmd_GetAfInfo` |
| `8006a7a0` | `Af_Get_OutInfo` | 600 | Data: `af_out_info` | — | `AfLensIf_Wait_LensMoveDone`, `Af_Get_SelfSoundInfoResult`, `Af_GetS1AFResult`, `HceViewYUVManipulation`, `Adj_OIS` +19 |
| `8006a9f8` | `Af_Set_OutInfo` | 460 | Data: `af_out_info` | — | `Af_LensDrv_Set_LensStopFlag`, `Af_LensDrv_Set_MoveFlg`, `Af_Set_CurFocusPos`, `Af_Calc_SelfSoundInfo`, `Adj_Af_Af` +10 |
| `8006abc4` | `Af_Get_SelfSoundInfoResult` | 76 | Data: `ret.0` | `Af_Get_OutInfo` | `Af_Calc_SelfSoundInfo` |
| `8006ac10` | `Af_Calc_SelfSoundInfo` | 48 |  | `Af_Control_Main`, `Af_Get_SelfSoundInfoResult`, `Af_Set_OutInfo` | — |
| `8006ac40` | `Adj_Af_Punt` | 648 | Texts: `nge`, `end of punt func!!`, `%d %d` +1. Data: `gAdj_Af_Punt`, `AF_ProductionSt`, `AF_ProductionEd` | `StringCmp_ParamValue`, `Printf_B`, `Cmd_Delay_4_UserOSDCheck`, `sscanf`, `Adj_Punt_Cmd_LVCheck` +9 | in a table: `CallBack` |
| `8006aec8` | `Adj_Af_Zoom` | 676 | Texts: `ZOOM NULL`, `end func!!`, `%d %d` +4. Data: `gAdj_Af_Punt` | `StringCmp_ParamValue`, `TM_DrawMessage`, `Printf_B`, `Cmd_Delay_4_UserOSDCheck`, `AfCmd_ZoomClose` +8 | in a table: `CallBack` |
| `8006b16c` | `Adj_Af_Etc` | 660 | Texts: `est`, `ZOOM NULL`, `end of ETC func!!` +1. Data: `gFilterCoefTest`, `gLPFTest`, `af_statistics` +1 | `StringCmp_ParamValue`, `TM_DrawMessage`, `Printf_B`, `Cmd_Delay_4_UserOSDCheck`, `strtol` +6 | in a table: `CallBack` |
| `8006b400` | `Adj_Af_Af` | 896 | Texts: `fps`, `AF NULL`, `end of AF func!!` +4. Data: `AF_ProductionSt`, `AF_ProductionEd`, `AF_usPuntUnitstep` +1 | `StringCmp_ParamValue`, `strtol`, `TM_DrawMessage`, `Printf_B`, `Cmd_Delay_4_UserOSDCheck` +12 | in a table: `CallBack` |
| `8006b780` | `Adj_Af_Lens` | 296 | Texts: `LENS NULL`, `end func!!`, `LENS OPEN` +1 | `StringCmp_ParamValue`, `TM_DrawMessage`, `Printf_B`, `Cmd_Delay_4_UserOSDCheck`, `Af_Control_Main` | in a table: `CallBack` |
| `8006b8a8` | `Adj_Af_Focus` | 528 | Texts: `ep_move_far`, `ove_far`, `far` +2 | `StringCmp_ParamValue`, `strtol`, `TM_DrawMessage`, `Printf_B`, `Cmd_Delay_4_UserOSDCheck` +5 | in a table: `CallBack` |
| `8006bab8` | `Adj_Af_Tilt` | 692 | Texts: `eld`, `TILT NULL`, `end of tilt func!!` +2. Data: `gAdj_Af_Tilt` | `StringCmp_ParamValue`, `strtol`, `TM_DrawMessage`, `Printf_B`, `Cmd_Delay_4_UserOSDCheck` +4 | in a table: `CallBack` |
| `8006bd6c` | `Adj_Af_Led` | 696 | Texts: `nge`, `LED NULL`, `end func!!` +4. Data: `gAdj_Af_Led`, `alw_cnt.0` | `StringCmp_ParamValue`, `TM_DrawMessage`, `Printf_B`, `Cmd_Delay_4_UserOSDCheck`, `Adj_Led_Cmd_LogFile` +2 | in a table: `CallBack` |
| `8006c024` | `Adj_Af_Backlash` | 352 | Texts: `end of punt func!!`, `j_count`, `unt` +2. Data: `gAdj_Af_Backlash` | `StringCmp_ParamValue`, `TM_DrawMessage`, `Printf_B`, `Cmd_Delay_4_UserOSDCheck`, `Adj_Backlash_Execute` +1 | in a table: `CallBack` |
| `8006c184` | `Af_Thread` | 264 | Data: `af_event_fg` | `_tx_event_flags_get`, `Af_Caf_Main`, `_tx_event_flags_set` | via pointer: `Af_Thread_Start` |
| `8006c28c` | `Af_Thread_Start` | 148 | Texts: `AF_EVENT_FG`, `Af_Thread`. Data: `gCafRunFlag`, `af_event_fg` | `_tx_event_flags_create`, `OsThreadCreateEx` | `DspDrv_Set_AfResrc` |
| `8006c320` | `Af_Thread_Control` | 48 | Data: `af_event_fg`, `gCafRunFlag` | `_tx_event_flags_set` | `DspDrv_Set_AfResrc_Reback`, `Af_Caf_Vd_Isr` |
| `8006c350` | `Af_SetLogFileLensOperation` | 68 |  | `LogFile_Type_Zoom_Operation` | `Af_SetLogFileLensOperation_STS` |
| `8006c394` | `Af_GetS1AFResult` | 120 |  | `Af_Get_OutInfo` | `STW_AF_GetS1AFResult` |
| `8006c40c` | `Af_GetSelfTimerOnOffInfo` | 28 | Short; only call is to `GetSysSelfTimer` | `GetSysSelfTimer` | `Af_Dbg_Save_MakerNoteInfo` |
| `8006c428` | `Af_GetSmartAutoSceneMode` | 8 | Short; only call is to `ADS_GetPreviewScene_3A` | `ADS_GetPreviewScene_3A` | `Af_Dbg_Save_MakerNoteInfo` |
| `8006c430` | `Af_GetOisOnOffFlag` | 28 | Short; only call is to `GetSysIsOISEnable` | `GetSysIsOISEnable` | `Af_Dbg_Save_MakerNoteInfo` |
| `8006c44c` | `Af_GetAeParam` | 152 |  | `AeGetParamInfo`, `AeConvAV2IDX` | — |
| `8006c4e4` | `Af_GetFastAFMode` | 36 | Short; only call is to `AeGetParamInfo` | `AeGetParamInfo` | — |
| `8006c508` | `Af_GetFastAfSensorMode` | 36 | Short; only call is to `GetSensorMode` | `GetSensorMode` | — |
| `8006c52c` | `Af_GetCurrModeVideoClip` | 20 | Data: `gModeStatus` | — | — |
| `8006c540` | `Af_GetSAF_NoAF_Flag` | 84 | Data: `af_sys_info`, `af_para` | — | `Af_Saf_MainSequence` |
| `8006c594` | `Af_GetFocusMechaLimit` | 156 | Data: `af_sys_info`, `af_lens_info`, `T_FCS_FAR_MECHA_LIM_PULS` +3 | — | `Af_Saf_MainSequence`, `Af_AfAfterZoom_MainSequence` |
| `8006c630` | `Af_GetPhotoSize` | 28 | Short; only call is to `ConfigGet` | `ConfigGet` | `DspDrv_Zoran_Set_AfWnd` |

## Autofocus: scanning and calibration

94 functions, `80708b34` to `80711fb0`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80708b34` | `Af_GetSafParam` | 12 | Data: `sSafAllParam` | — | `Af_Saf_InitParams`, `Af_Adj_Saf_MainSequence`, `Af_Saf_MainSequence`, `Af_SafFlickTest`, `Af_AfAfterZoom_MainSequence` +3 |
| `80708b40` | `Af_Saf_InitParams` | 204 | Data: `af_tar_data`, `af_sys_info`, `af_ae_info` +10 | `Af_GetSafParam` | `Af_Ram_Init` |
| `80708c0c` | `Af_Saf_Scan` | 1188 | Data: `af_val_calc_comp_flag` | `Af_Fcs_Get_Dir`, `FcsDrv_Get_CurPos`, `Af_Calc_ScanMove_MaxVdCnt`, `Af_Var_Init`, `Af_Calc_Pos_ExpCorrect` +14 | `Af_Adj_Saf_MainSequence`, `Af_Saf_MainSequence`, `Af_AfAfterZoom_MainSequence` |
| `807090b0` | `Af_Adj_Saf_MainSequence` | 368 |  | `Af_GetSafParam`, `Af_Preparation`, `Af_Saf_Scan`, `Af_Calc_TargetData`, `Af_Set_Cent4Resol_Info` +7 | `Af_Control_Main` |
| `80709220` | `Af_Saf_MainSequence` | 1440 |  | `Af_GetSafParam`, `DspDrv_Get_Time`, `Af_Preparation`, `Af_GetSAF_NoAF_Flag`, `FcsDrv_Get_CurPos` +18 | `Af_Control_Main` |
| `807097c0` | `Af_SafFlickTest` | 352 |  | `Af_GetSafParam`, `DspDrv_Delay_Ms`, `Af_Preparation`, `DspDrv_Wait_VSub`, `FcsDrv_Get_CurPos` +8 | `Af_Control_Main` |
| `80709920` | `Af_AfAfterZoom_MainSequence` | 1260 |  | `Af_GetSafParam`, `DspDrv_Get_Time`, `Af_Preparation`, `DspDrv_Set_AfResrc_Reback`, `FcsDrv_Get_CurPos` +10 | — |
| `80709e0c` | `Adj_Af_Get_PuntNgType` | 12 | Returns `gAdj_Af_Punt+0x4` | — | `Adj_Punt_Cmd_E2PRomWrite`, `Adj_Punt_LogFile`, `Adj_Punt_Cmd_LongScan`, `Adj_Punt_Cmd_ShortScan` |
| `80709e18` | `Adj_Af_Set_PuntNgType` | 12 | Sets `gAdj_Af_Punt+0x4` | — | `Adj_Punt_GetSlope`, `Adj_Zoom_Cmd_RangeCheck`, `Adj_Punt_Cmd_LongScan`, `Adj_Punt_Cmd_ShortScan` |
| `80709e24` | `Adj_Punt_Set_ScanTypeFlg` | 12 | Sets `gAdj_Af_Punt+0xb0` | — | `Adj_Punt_Cmd_ShortScan` |
| `80709e30` | `IS_PuntPeakStep_InRange` | 176 | Data: `gAdj_Af_Punt` | `AF_GetZoomLevel` | `Adj_Punt_Cmd_LongScan`, `Adj_Punt_Cmd_ShortScan` |
| `80709ee0` | `IS_PuntSlope_InRange` | 284 | Data: `gAdj_Af_Punt` | `AF_GetZoomLevel` | `Adj_Punt_Cmd_LongScan`, `Adj_Punt_Cmd_ShortScan` |
| `80709ffc` | `Adj_Punt_Get_ScanTypeFlg` | 12 | Returns `gAdj_Af_Punt+0xb0` | — | `Adj_Punt_Cmd_LongScan` |
| `8070a008` | `Adj_Punt_Cmd_E2PRomWrite` | 156 | Data: `gAdjControl`, `gAdj_Af_Punt` | `Adj_Af_Get_PuntNgType`, `ConfigSet` | `Adj_Af_Punt` |
| `8070a0a4` | `Adj_Af_SelectSaf` | 196 |  | `Af_Get_OutInfo`, `OsThreadSleepMS`, `Af_Dbg_DataSet_SafFinal`, `Af_Control_Main` | `Adj_IRCheck_Capture`, `Adj_Af_Cmd_S2`, `Adj_Af_Cmd_S1` |
| `8070a168` | `Adj_Af_Cmd_S2` | 284 | Texts: `ce+w` | `DCF_SetScheme`, `I43_SetStatisticsPattern`, `DEBUG_SLEEP`, `FunctionLEDOn`, `TM_UserDelay` +10 | `Adj_Af_Af`, `Adj_Af_ResolCapture` |
| `8070a284` | `Adj_Af_ResolCaptureDefaultSetting` | 144 | Data: `gAdj_Af_Af` | `SetMeter`, `SetISO`, `SetExposure`, `AeSetOutInfoAE_OUTINFO_ADJIRISFIX`, `Cmd_Set` +1 | `Adj_Af_Af` |
| `8070a314` | `Adj_Af_SaveFocusLog` | 80 | Data: `log_index.0`, `gAdj_Af_Af` | `FcsDrv_Get_CurPos` | `Adj_Af_Af`, `Adj_Af_ResolCapture` |
| `8070a364` | `Adj_Af_Cmd_FlickerTest` | 288 | Texts: `ce+w` | `DCF_SetScheme`, `I43_SetStatisticsPattern`, `DEBUG_SLEEP`, `FunctionLEDOn`, `TM_UserDelay` +10 | `Adj_Af_Af` |
| `8070a484` | `Adj_Focus_Cmd_StepMove` | 140 | Texts: `MoveStep:%d, B:%d, A:%d` | `FcsDrv_Get_CurPos`, `FcsDrv_Move`, `sprintf`, `TM_DrawMessage` | `Adj_Af_Focus`, `Adj_Af_ResolCapture` |
| `8070a510` | `Adj_Focus_Cmd_DistMove` | 112 | Texts: `TarDist:%d, B:%d, A:%d` | `FcsDrv_Get_CurPos`, `Focus_Tracking`, `sprintf`, `TM_DrawMessage` | `Adj_Af_Focus` |
| `8070a580` | `Adj_Focus_Cmd_PosMove` | 328 | Texts: `TarPos:%d, B:%d, A:%d` | `FcsDrv_Get_CurPos`, `Af_Fcs_Get_Dir`, `FcsDrv_Move`, `sprintf`, `TM_DrawMessage` | `Adj_Af_Focus` |
| `8070a6c8` | `Adj_Focus_Cmd_InfMove` | 92 | Texts: `TarDist:inf, B:%d, A:%d` | `FcsDrv_Get_CurPos`, `Focus_Tracking`, `sprintf`, `TM_DrawMessage` | `Adj_Af_Focus` |
| `8070a724` | `Adj_Tilt_Cmd_PC_Run` | 8 | Empty: does nothing | — | `Adj_Af_Tilt` |
| `8070a72c` | `Adj_Tilt_Cmd_Run` | 120 | Texts: `cw+e`. Data: `TiltLensAssyCapture` | `I43_SetStatisticsPattern`, `DEBUG_SLEEP`, `AeS1P1`, `Af_Control_Main`, `AeS1P2` +1 | `Adj_Af_Tilt`, `OIS_Calc_TiltStep`, `Adj_Tilt_Cmd_Script_Run` |
| `8070a7a4` | `Adj_Led_Cmd_Test` | 256 | Texts: `LED_TEST`. Data: `gAdj_Af_Led` | `TM_DrawMessage`, `AuxLEDOn`, `OsThreadSleepMS`, `Get_ALamp_Lum_Check`, `AeGetOutInfoAE_OUTINFO_CURLV` +1 | `Adj_Af_Led` |
| `8070a8a4` | `Adj_Tilt_DiffStepDisplay` | 768 | Texts: `CENTER NG`, `ER NG`, `SIDE NG: %d`. Data: `af_tar_data`, `gAdj_Af_Tilt` | `TM_DrawMessagePos`, `AF_OSD_Color`, `sprintf` | `Adj_Tilt_Cmd_Script_Run` |
| `8070aba4` | `Adj_Punt_Execute` | 48 |  | `AeS1P1`, `Af_Control_Main`, `AeS1P2`, `AeS1Rel` | `Adj_Punt_GetSlope` |
| `8070abd4` | `Adj_Punt_GetSlope` | 488 | Data: `gAdj_Af_Punt`, `emergency_buffer`, `AF_ProductionSt` +2 | `Adj_Punt_Execute`, `Af_Get_OutInfo`, `AF_GetZoomLevel`, `Adj_Af_Set_PuntNgType` | `Adj_Punt_Cmd_LongScan`, `Adj_Punt_Cmd_ShortScan` |
| `8070adbc` | `Adj_Punt_Display_ErrorInfo` | 712 | Texts: `Z:%d(%d) P.Step: %ld Slope: %ld`, `NO ERROR`, `VIB NG` +10. Data: `gAdj_Af_Punt`, `gAdj_Af_Zoom` | `OSDClearScreen`, `AF_GetZoomLevel`, `AF_GetZoomPulse`, `sprintf`, `OSDTextMsg` | `Adj_Zoom_Cmd_RangeCheck`, `Adj_Punt_Cmd_LongScan`, `Adj_Punt_Cmd_ShortScan` |
| `8070b084` | `Adj_Tilt_ScriptDisplay` | 1136 | Texts: `+%d`, `AF STEP NG`, `TILT NG` +2. Data: `gAdj_Af_Tilt`, `af_tar_data`, `_gAF_strMsgBuf` +1 | `OSDClearPart`, `I43_SetOSDDisplayAttr`, `I43_OSDDrawShape`, `sprintf`, `AF_OSD_Color` +2 | `OIS_Calc_TiltStep`, `Adj_Tilt_Cmd_Script_Run` |
| `8070b610` | `Adj_Tilt_StepDiffLogFile` | 408 | Texts: `i:\TILTDIFF.CSV`, `,%d`, `,%s` +1. Data: `gAdj_Af_Tilt` | `Adj_Af_LogFileCreate`, `sprintf`, `DirectFsFileWrite`, `DirectFsFileClose` | `Adj_Tilt_Cmd_Script_Run` |
| `8070b7a8` | `Adj_Tilt_ScriptLogFile` | 356 | Texts: `NG,AF STEP`, `NG,DIFF`, `OK,` +5. Data: `af_tar_data` | `Adj_Af_LogFileCreate`, `DirectFsFileWrite`, `sprintf`, `DirectFsFileClose` | `OIS_Calc_TiltStep`, `Adj_Tilt_Cmd_Script_Run` |
| `8070b90c` | `Adj_Tilt_Cmd_Script_Run` | 344 | Texts: `WAIT SH1`, `PRESS SH1` | `TM_DrawMessagePos`, `I43_SendHCEMessage`, `OsThreadSleepMS`, `HCE_WaitForMsg`, `HostGetMessage` +8 | `Adj_Af_Tilt` |
| `8070ba64` | `Adj_Led_Cmd_LogFile` | 724 | Texts: `AUX LED FAIL: INVALID`, `INVALID TYPE`, `LV: %d, MaxPatchNum: %d` +9. Data: `gAdj_Af_Led`, `gTestInfo`, `_gAF_strMsgBuf` | `TM_DrawMessage`, `sprintf`, `AF_OSD_Color`, `PM_ControlInspectionMark`, `DirectFsFileWrite` +2 | `Adj_Af_Led` |
| `8070bd38` | `Adj_Af_Cmd_LogFile` | 288 | Texts: `AF_LOG_CREATE`, `i:\COLUMBUS_IEL_AFSTEP.CSV`, `,%d` +2. Data: `gAdj_Af_Af` | `TM_DrawMessage`, `Adj_Af_LogFileCreate`, `sprintf`, `DirectFsFileWrite`, `DirectFsFileClose` | `Adj_Af_Af` |
| `8070be58` | `Adj_Af_Error_Handling` | 44 | Data: `gTestInfo` | `TM_DrawMessagePos`, `TM_AdjFailure` | `Adj_Backlash_LogFile`, `Adj_Af_Cmd_BarrelRangeChk`, `Adj_Af_ResolCapture`, `Adj_Af_Cmd_S1`, `Adj_Punt_Cmd_LVCheck` +3 |
| `8070be84` | `Adj_Backlash_LogFile` | 632 | Texts: `i:\COLUMBUS_IEL_BACKLASH.CSV`, `BACKLASH PASS`, `backlash_kept[ %d ] : %d` +4. Data: `gAdjControl`, `gAdj_Af_Backlash`, `_ZTV8MCQPJoin` | `Adj_Af_LogFileCreate`, `TM_DrawMessage`, `Printf_B`, `sprintf`, `DirectFsFileWrite` +3 | `Adj_Backlash_Execute` |
| `8070c0fc` | `Adj_Backlash_Execute` | 32 | Data: `gAdj_Af_Backlash` | `Zoom_Backlash_STS`, `Adj_Backlash_LogFile` | `Adj_Af_Backlash` |
| `8070c11c` | `Adj_Af_Cmd_BarrelRangeChk` | 516 | Texts: `Zoom Level :%d`, `peakStep :%ld`, `L_Bound :%d U_Bound :%d` +7 | `Af_Get_OutInfo`, `AF_GetZoomLevel`, `sprintf`, `OSDTextMsg`, `OSDClearScreen` +2 | `Adj_Af_Af` |
| `8070c320` | `Adj_Af_ResolCapture` | 652 | Texts: `RESOL PARAM ERROR!!`, `Adj_Af_ResolCapture NG!!!`, `Adj_Af_ResolCapture -2 NG!!!` | `Adj_Af_Cmd_S2`, `Adj_Af_SaveFocusLog`, `Adj_Af_Error_Handling`, `OsThreadSleepMS`, `Cmd_Wait` +3 | `Adj_Af_Af` |
| `8070c5ac` | `Adj_Af_Cmd_S1` | 224 | Texts: `cw+e`, `AF Fail!!`. Data: `gAdj_Af_Af` | `I43_SetStatisticsPattern`, `DEBUG_SLEEP`, `AeS1P1`, `Adj_Af_SelectSaf`, `AFSoundnMark` +7 | `Adj_Af_Af` |
| `8070c68c` | `Adj_Punt_Cmd_LVCheck` | 236 | Texts: `LV Error!!`, `LV : %d`. Data: `_gAF_strMsgBuf` | `AeGetOutInfoAE_OUTINFO_CURLV`, `OSDClearScreen`, `Adj_Af_Error_Handling`, `sprintf`, `AF_OSD` +2 | `Adj_Af_Punt` |
| `8070c778` | `PuntOSDDisplay` | 428 | Texts: `ZOOM %d : %d` | `HCE_SetDisplayMode`, `I43_OSDDrawShape`, `OSDTextCLUTColor`, `I43_SetOSDDisplayAttr`, `ConfigGet` +2 | `Adj_Af_Punt`, `Adj_Punt_LogFile` |
| `8070c924` | `Adj_Punt_LogFile` | 796 | Texts: `i:\COLUMBUS_IEL_PUNT.CSV`, `,,ZPI`, `,%d` +11. Data: `gAdjControl`, `gAdj_Af_Punt`, `_ZTV8MCQPSort` | `Adj_Af_LogFileCreate`, `Adj_Af_Get_PuntNgType`, `sprintf`, `DirectFsFileWrite`, `DirectFsFileClose` +2 | `Adj_Af_Punt`, `Adj_Zoom_Cmd_RangeCheck`, `Adj_Punt_Cmd_LongScan`, `Adj_Punt_Cmd_ShortScan` |
| `8070cc40` | `Adj_Zoom_Cmd_RangeCheck` | 220 | Texts: `PUNT ZOOM ERROR`. Data: `gAdj_Af_Zoom`, `gAdj_Af_Punt` | `AF_GetZoomLevel`, `Adj_Af_Set_PuntNgType`, `Adj_Punt_Display_ErrorInfo`, `Adj_Punt_LogFile`, `Adj_Af_Error_Handling` | `Adj_Af_Zoom` |
| `8070cd1c` | `Adj_Punt_Cmd_LongScan` | 672 | Texts: `PUNT PEAKSTEP ERROR`, `ROR`, `PEAKSTEP ERROR` +10. Data: `AF_usPuntUnitstep`, `gAdj_Af_Punt` | `AF_GetZoomLevel`, `Adj_Punt_Get_ScanTypeFlg`, `Adj_Punt_GetSlope`, `Af_Get_OutInfo`, `Adj_Af_Get_PuntNgType` +6 | `Adj_Af_Punt` |
| `8070cfbc` | `Adj_Punt_Cmd_ShortScan` | 412 | Texts: `PUNT SLOPE ERROR`. Data: `AF_usPuntUnitstep`, `gAdj_Af_Punt` | `AF_GetZoomLevel`, `Adj_Punt_GetSlope`, `Af_Get_OutInfo`, `IS_PuntPeakStep_InRange`, `Adj_Punt_Set_ScanTypeFlg` +6 | `Adj_Af_Punt` |
| `8070d158` | `Af_Adj_DisplayAfStep` | 64 | Texts: `POS: %d` | `FcsDrv_Get_CurPos`, `sprintf`, `TM_DrawMessagePos` | `Cmd_AF` |
| `8070d198` | `Adj_Af_BackLashDisplay` | 116 | Texts: `B %s: %d` | `ConfigGet`, `sprintf`, `OSDTextMsg` | `Adj_Af_Punt` |
| `8070d20c` | `Adj_Af_DefocusStepDisplay` | 392 | Texts: `D -%d: -%d`, `D  %d: -%d`, `D  %d:  %d` +1 | `ConfigGet`, `sprintf`, `OSDTextMsg` | `Adj_Af_Punt` |
| `8070d394` | `Adj_Af_LogSaveCurrentPuntInfo` | 320 | Texts: `i:\PUNT_INFO.CSV`, `,,,`, `%d,` +1 | `Adj_Af_LogFileCreate`, `DirectFsFileWrite`, `ConfigGet`, `sprintf`, `DirectFsFileClose` | `Adj_Af_Punt` |
| `8070d4d4` | `Af_DefocusWrite2E2PRom` | 524 | Texts: `defocus save done`, `COLUMBUS_IEL_DAT2.TXT`. Data: `gAdjControl`, `gAdjDeleted` | `ConfigSet`, `TM_DrawMessage`, `AudioComm_CtrlSound`, `I43_Beep`, `OsThreadSleepMS` +5 | `Adj_SaveDefocus` |
| `8070d6e0` | `AfMakerNoteSerialize` | 144 | Data: `afSerialMode` | `memcpy` | `AfMakerNoteDebugSerialize`, `AfInitMakerNoteBuffer` |
| `8070d770` | `AfMakerNoteDebugSerialize` | 3996 | Data: `afCodeVersion`, `af_dbg_makernote_info` | `AfMakerNoteSerialize` | `AfMakerNoteRead`, `AfMakerNoteWrite` |
| `8070e70c` | `AfInitMakerNoteBuffer` | 220 | Data: `afSerialMode`, `AStarMakerNoteBaseBuffer`, `pbyMakerMakerNoteAfBuffer` | `strstr`, `strlen`, `memset`, `AfMakerNoteSerialize` | `AfMakerNoteRead`, `AfMakerNoteWrite` |
| `8070e7e8` | `AfMakerNoteRead` | 48 | Data: `strAfMakerNoteIndex`, `afSerialMode` | `AfInitMakerNoteBuffer`, `AfMakerNoteDebugSerialize` | — |
| `8070e818` | `AfMakerNoteWrite` | 52 | Data: `strAfMakerNoteIndex`, `afSerialMode` | `AfInitMakerNoteBuffer`, `AfMakerNoteDebugSerialize` | — |
| `8070e84c` | `AF_OSD` | 136 |  | `I43_SetOSDDisplayAttr`, `OSDMultiTextOut` | `Adj_Tilt_ScriptDisplay`, `Adj_Punt_Cmd_LVCheck`, `Af_Dbg_DataPrtOSD`, `Af_Value_Disp2Osd_Test` |
| `8070e8d4` | `AF_OSD_Color` | 140 |  | `I43_SetOSDDisplayAttr`, `OSDMultiTextOut` | `Adj_Tilt_DiffStepDisplay`, `Adj_Tilt_ScriptDisplay`, `Adj_Led_Cmd_LogFile` |
| `8070e960` | `AF_Test_FcsDrv_Move` | 64 | Data: `dbg_fcs_drv_para` | `FcsDrv_Move` | — |
| `8070e9a0` | `Af_Dbg_Save_MakerNoteInfo` | 1740 | Data: `af_dbg_makernote_info`, `af_scan_data`, `af_para` +11 | `memset`, `Af_Get_OutInfo`, `FcsDrv_Get_CurPos`, `Af_GetSelfTimerOnOffInfo`, `Af_GetSmartAutoSceneMode` +1 | `Af_Dbg_DataSet_SafFinal` |
| `8070f06c` | `Af_Dbg_DataSet_SafFinal` | 172 | Data: `af_dbg_makernote_info` | `Af_Dbg_Save_MakerNoteInfo`, `GetAfMakerNoteBuffer`, `Af_Set_OutInfo` | `Af_Adj_Saf_MainSequence`, `Af_Saf_MainSequence`, `Af_SafFlickTest`, `Af_AfAfterZoom_MainSequence`, `Adj_Af_SelectSaf` |
| `8070f118` | `Af_Dbg_DataPrt` | 348 | Data: `af_dbg_info`, `af_tar_data`, `af_crv_data` +1 | `Af_Dbg_ScanDataGraph_DrawWithIDG` | `Af_Adj_Saf_MainSequence`, `Af_Saf_MainSequence`, `AfCmd_GetAfInfo` |
| `8070f274` | `Af_Dbg_DataPrtTXT` | 2820 | Texts: `i:\AF%d.CSV`, `Far limit      =, %ld,      Near limit   =, %ld …`, `Start position =, %ld,      End position =, %ld …` +39. Data: `af_scan_data`, `af_para`, `af_sys_info` +7 | `ConfigGet`, `ConfigSet`, `sprintf`, `DirectFsFileOpen`, `strlen` +2 | — |
| `8070fd78` | `Af_Dbg_DataPrtTXT_FJ` | 8 | Always returns 0 | — | — |
| `8070fd80` | `Af_Dbg_DataPrtOSD` | 1444 | Texts: `ISO:0x%2lx CX:%d`, `Yval:%ld`, `S1:%d S2:%d` +4. Data: `af_ae_info`, `AF_m_chDbgTmp`, `af_statistics` +4 | `FcsDrv_Get_CurPos`, `Af_GetSafParam`, `OSDTextCLUTColor`, `sprintf`, `I43_SetOSDDisplayAttr` +2 | `Adj_Af_Zoom` |
| `80710324` | `Af_Dbg_DataPrtND` | 148 | Texts: `i:\ND%d.CSV`, `%d, %d, %ld`. Data: `af_tar_data`, `kd_togle.0`, `af_ae_info` | `ConfigGet`, `sprintf`, `DirectFsFileOpen`, `strlen`, `DirectFsFileWrite` +1 | — |
| `807103b8` | `Af_Dbg_RoughScanData_Backup` | 8 | Empty: does nothing | — | `Af_Adj_Saf_MainSequence`, `Af_Saf_MainSequence` |
| `807103c0` | `Af_GetAfCurveDisplayFlg` | 12 | Returns `af_curve_display` | — | — |
| `807103cc` | `Af_SetAfCurveDisplayFlg` | 12 | Sets `af_curve_display` | — | — |
| `807103d8` | `Af_Dbg_Set_Val_By_MusicEffect` | 132 | Data: `gSlideShow` | — | — |
| `8071045c` | `AfCmd_HelpInfo` | 376 | Texts: `************************************************…`, `afhelp : Help Message For AF`, `afinfo : AF Information` +24 | `Printf_B` | — |
| `807105d4` | `AfCmd_GetAfInfo` | 1652 | Texts: `<<<<<<< System Info >>>>>>>`, `eAF_SCAN_RNG_NORMAL`, `eAF_SCAN_RNG_MACRO` +74. Data: `T_ZOOM_FL`, `T_ZOOM_FL_DISP`, `T_ZOOM_FL35MM_DISP` +3 | `Af_Set_Default_Info`, `Af_Get_lens_info`, `Af_Get_sys_info`, `Printf_B`, `__floatsisf` +10 | — |
| `80710c48` | `AfCmd_LensOpen` | 32 |  | `Lens_Open`, `OsThreadSleepMS` | — |
| `80710c68` | `AfCmd_LensClose` | 32 |  | `Lens_Close`, `OsThreadSleepMS` | — |
| `80710c88` | `AfCmd_ZoomClose` | 32 |  | `ZoomClose_STS`, `OsThreadSleepMS` | `Adj_Af_Zoom` |
| `80710ca8` | `AfCmd_FocusOpen` | 32 |  | `FocusOpen`, `OsThreadSleepMS` | — |
| `80710cc8` | `AfCmd_FocusClose` | 32 |  | `FocusClose`, `OsThreadSleepMS` | — |
| `80710ce8` | `AfCmd_SensorCtrl` | 240 | Texts: `AfCmd_SensorCtrl :`, `ZPIA :`, `AFPI :` | `sscanf`, `Printf_FB`, `OsThreadSleepMS`, `Zoom_Get_ZPIA`, `AF_GetPIStatus` +1 | — |
| `80710dd8` | `AfCmd_FocusMove` | 216 | Texts: `%d %d %d %d`, `DIRECTION : FAR`, `DIRECTION : NEAR` +2 | `FcsDrv_Get_CurPos`, `sscanf`, `Printf_B`, `Printf_FB`, `FcsDrv_Move` | — |
| `80710eb0` | `AfCmd_FocusTracking` | 112 | Texts: `Before Pos:%d`, `After Pos:%d` | `FcsDrv_Get_CurPos`, `sscanf`, `Printf_B`, `Focus_Tracking` | — |
| `80710f20` | `AfCmd_MoveZoomStep` | 60 | Data: `gZoomStep` | `sscanf`, `I43_SendHCEMessage` | `AeMoveZoomStep` |
| `80710f5c` | `AfCmd_DoS1` | 184 | Texts: `%d over %d *************************************…`, `************************************************…` | `sscanf`, `Printf_B`, `HostPostMessage`, `OsThreadSleepMS` | — |
| `80711014` | `afCmd_FocusTest3` | 1008 | Texts: `FcsCurPos=%d[step]`, `Diff step=%d[step]`, `BEFORE POS: %d` +1. Data: `gAfTestFLAG`, `gAfTestStartPos`, `gAfTestCount` | `FocusClose`, `OsThreadSleepMS`, `FocusOpen`, `FcsDrv_Move`, `Printf_B` +4 | `Adj_Af_Etc`, `AfCmd_FocusTest` |
| `80711404` | `afCmd_FocusTest2` | 464 | Texts: `FcsCurPos=%d[step]`, `Diff step=%d[step]`, `BEFORE POS: %d` +1. Data: `gAfTestFLAG`, `gAfTestStartPos`, `T_FCS_NEAR_MECHA_LIM_PULS` +1 | `FocusClose`, `OsThreadSleepMS`, `FocusOpen`, `FcsDrv_Move`, `Printf_B` +4 | `Adj_Af_Etc`, `AfCmd_FocusTest` |
| `807115d4` | `afCmd_FocusTest1` | 596 | Texts: `FcsCurPos=%d[step]`, `Diff step=%d[step]`, `BEFORE POS: %d` +1. Data: `gAfTestFLAG`, `gAfTestStartPos`, `gAfTestCount` | `FocusClose`, `OsThreadSleepMS`, `FocusOpen`, `FcsDrv_Move`, `Printf_B` +4 | `Adj_Af_Etc`, `AfCmd_FocusTest` |
| `80711828` | `AfCmd_FocusTest` | 188 | Texts: `%d %d`, `AfCmd_FocusTest!! data1:%d, data2:%d`, `AfCmd_FocusTest!! PARAM ERROR! data1:%d, da…` | `sscanf`, `Printf_B`, `afCmd_FocusTest3`, `afCmd_FocusTest1`, `afCmd_FocusTest2` | — |
| `807118e4` | `AfCmd_TimeMark` | 8 | Empty: does nothing | — | — |
| `807118ec` | `AfCmd_SetFilterSetting` | 104 | Texts: `%d %d %d`, `testMode: %d, coring: %d, filterScale: %d`. Data: `testAfStatistics` | `sscanf`, `Printf_B` | — |
| `80711954` | `AfCmd_SerialWrite` | 164 | Texts: `%lx %d %d` | `sscanf`, `MDIC_Serial_Write`, `PWM_ZoomDrive`, `OsThreadSleepMS`, `ZoomStop` +1 | — |
| `807119f8` | `Face_test_main` | 1040 | Texts: `%s %s %s %s %s`, `task`, `start` +11. Data: `gAF_status`, `gSnow_control2`, `gOriginalImgInfo` | `sscanf`, `strcmp`, `From_UI_Set_face_mode`, `For_UI_FE_init_uninit_Control`, `For_UI_FD_Task_start` +8 | — |
| `80711e08` | `HCE_FD_cmd_msg_handler` | 424 | Data: `gOriginalImgInfo`, `gFileInfo` | `ImageDisplay_Show`, `ImageDisplay_GetData`, `For_UI_Facebeauty_Postprocessing`, `ImageEdit_Save`, `For_UI_FE_init_uninit_Control` +4 | — |
| `80711fb0` | `HCE_FD_snow_msg_handler` | 112 | Data: `gOriginalImgInfo`, `flag`, `gSnow_control2` | `I43_SetTimer`, `For_UI_Faceeffect_Postprocessing`, `ImageEdit_Show` | — |

## Hce/3A/AF/Driver/Adjust/Af\_Adjust.c

1 function, `8070b4f4` to `8070b4f4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8070b4f4` | `Adj_Af_LogFileCreate` | 284 |  | `DirectFsFileOpen`, `DirectPoolAllocEx`, `DirectFsFileRead`, `DirectPoolFreeEx`, `DirectFsFileClose` +1 | `Adj_Tilt_StepDiffLogFile`, `Adj_Tilt_ScriptLogFile`, `Adj_Led_Cmd_LogFile`, `Adj_Af_Cmd_LogFile`, `Adj_Backlash_LogFile` +2 |

## Scattered functions

1 function, `807284e8` to `807284e8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807284e8` | `AF_SetAFSoundBeep` | 68 | Data: `sActionButtons`, `bAfSoundStarted`, `sCurrButtons` | `PlaySound_AF` | `AFSoundnMark` |
