# Autofocus: funzioni, parte 2 di 2

[Inizio](../README.md) · [Autofocus](README.md) · [precedente](funzioni-01.md)

## Algoritmi autofocus (contrasto e AF continuo)

159 funzioni, da `80811504` a `8081ba14`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80811504` | `Af_Get_ScanDis` | 692 | Dati: `f5pow`, `T_FAR_DIS_NORMAL`, `T_ZOOM_FL` +7 | — | `AF_FocusPosCutRange`, `Af_Calc_ScanLimit` |
| `808117b8` | `Af_Get_ScanMargin` | 696 | Dati: `f5pow`, `T_FCS_NORMAL_FAR_MARGIN_PULS`, `T_ZOOM_FL` +7 | — | `Af_Calc_ScanLimit` |
| `80811a70` | `Af_Get_Time2Puls` | 88 |  | — | `Af_Calc_MaxStep_Per_Frame`, `Af_Calc_Pos_ExpCorrect` |
| `80811ac8` | `Af_Calc_MaxStep_Per_Frame` | 28 | Breve; unica chiamata a `Af_Get_Time2Puls` | `Af_Get_Time2Puls` | `Af_Calc_ScanPuls` |
| `80811ae4` | `Af_Calc_ScanPuls` | 164 |  | `Af_Calc_MaxStep_Per_Frame` | `Af_Preparation` |
| `80811b88` | `Af_Get_Val` | 252 | Dati: `af_para` | `DspDrv_Get_AfVal`, `Af_Get_MinMax_Min_Thr` | `Af_Saf_Scan`, `Af_SafFlickTest` |
| `80811c84` | `Af_Update_MaxPoint` | 44 |  | — | `Af_Update_Crv_EvalData`, `Af_Caf_Climb_Update_MaxData_RefData`, `Af_Caf_PeakChk_Update_MaxData` |
| `80811cb0` | `Af_Update_MinPoint` | 44 |  | — | `Af_Update_Crv_EvalData` |
| `80811cdc` | `Af_Check_Val_Inc` | 28 |  | — | `Af_Update_Crv_EvalData` |
| `80811cf8` | `Af_Check_Val_Dec_MaxMinThr` | 80 |  | — | `Af_Update_Crv_EvalData` |
| `80811d48` | `Af_Calc_ScanMove_MaxVdCnt` | 100 |  | — | `Af_Saf_Scan` |
| `80811dac` | `Af_Check_Peak` | 436 | Dati: `af_para`, `af_ae_info` | — | `Af_Saf_Scan` |
| `80811f60` | `Af_Calc_Value_Diff_Flag` | 96 |  | — | `Af_Check_Val_Long_Dec`, `Af_Check_Val_Conti_Dec`, `Af_Caf_PeakChk_Inc_Expect_Proc`, `Af_Caf_PeakChk_Dec_Expect_Proc` |
| `80811fc0` | `Af_Check_Val_Long_Dec` | 60 |  | `Af_Calc_Value_Diff_Flag` | `Af_Check_Val_Dec`, `Af_Update_Crv_EvalData`, `Af_Caf_Climb` |
| `80811ffc` | `Af_Check_Val_Conti_Dec` | 188 |  | `Af_Calc_Value_Diff_Flag` | `Af_Check_Val_Dec`, `Af_Caf_Climb` |
| `808120b8` | `Af_Check_Val_Dec` | 156 |  | `Af_Check_Val_Conti_Dec`, `Af_Check_Val_Long_Dec` | `Af_Update_Crv_EvalData` |
| `80812154` | `Af_Get_Val_Trend` | 68 |  | — | `Af_Update_Giveup_Dec_Cnt`, `Af_Update_Giveup_Cnt` |
| `80812198` | `Af_Update_Giveup_Dec_Cnt` | 184 |  | `Af_Get_Val_Trend` | `Af_Update_Crv_EvalData` |
| `80812250` | `Af_Update_Giveup_Cnt` | 152 |  | `Af_Get_Val_Trend` | `Af_Update_Crv_EvalData` |
| `808122e8` | `Af_Update_Crv_EvalData` | 1092 | Dati: `af_para`, `af_sys_info` | `Af_Update_MaxPoint`, `Af_Update_MinPoint`, `Af_Check_Val_Inc`, `Af_Update_Giveup_Dec_Cnt`, `Af_Check_Val_Long_Dec` +3 | `Af_Saf_Scan`, `Af_SafFlickTest` |
| `8081272c` | `Af_Fcs_Get_Dir` | 8 |  | — | `Focus_Tracking`, `Af_Saf_Scan`, `Af_Saf_MainSequence`, `Af_AfAfterZoom_MainSequence`, `Adj_Focus_Cmd_PosMove` +4 |
| `80812734` | `Af_Fcs_Get_ChgDir` | 12 |  | — | `Af_AfAfterZoom_MainSequence`, `Adj_Af_ResolCapture`, `Af_Calc_Scan_StartEndPos`, `Af_Move`, `Af_Caf_Climb_Dec_Proc` +5 |
| `80812740` | `Af_Calc_Scan_StartEndPos` | 620 | Dati: `af_sys_info`, `af_lens_info`, `T_AF_START_DIFF_COUNT` +2 | `Af_GetSafParam`, `Af_CheckSmartAutoMode`, `Af_Get_OutInfo`, `Af_Fcs_Get_Dir`, `Af_Fcs_Get_ChgDir` | `Af_Saf_MainSequence` |
| `808129ac` | `Af_Calc_After_RoughScan_StartEndPos` | 332 |  | — | `Af_Saf_MainSequence` |
| `80812af8` | `Af_Get_Puls2Time` | 8 |  | — | `Af_Calc_Pos_ExpCorrect` |
| `80812b00` | `Af_Calc_Pos_ExpCorrect` | 304 |  | `Af_Get_Puls2Time`, `Af_Get_Time2Puls` | `Af_Saf_Scan` |
| `80812c30` | `Af_Calc_Fluct_Count` | 344 |  | — | `Af_Judgement` |
| `80812d88` | `Af_Judgement_ScanLimOver` | 36 |  | — | `Af_Judgement` |
| `80812dac` | `Af_Judgement_LowContrast` | 92 |  | — | `Af_Judgement` |
| `80812e08` | `Af_Judgement_LowAfVal` | 40 |  | — | `Af_Judgement` |
| `80812e30` | `Af_Judgement_LowAfRate` | 28 |  | — | `Af_Judgement` |
| `80812e4c` | `Af_ydatacheck` | 188 | Dati: `ydata.1`, `YIDX_TO_AEIDX.2` | `AeGetPreviewYpatchAddress` | — |
| `80812f08` | `Af_Judgement_Peak_Det` | 12 |  | — | — |
| `80812f14` | `Af_Judgement_Giveup` | 12 |  | — | — |
| `80812f20` | `Af_Judgement_MaxMinSlp` | 12 |  | — | — |
| `80812f2c` | `Af_Calc_Bubble_Sort` | 92 |  | — | `Af_Judgement_LocalMax` |
| `80812f88` | `Af_Judgement_LocalMax` | 928 | Dati: `IncDec_val.0`, `af_ae_info`, `af_para` +1 | `memset`, `Af_Calc_Bubble_Sort` | `Af_Judgement` |
| `80813328` | `Af_Judgement` | 1336 | Dati: `af_lens_info`, `T_AF_FLUCT_CNT_ALL_THRES`, `T_AF_FLUCT_CNT_ALL_REF_RNG` +7 | `Af_GetSafParam`, `Af_Calc_Fluct_Count`, `Af_Judgement_ScanLimOver`, `Af_Judgement_LocalMax`, `Af_Judgement_LowContrast` +2 | `Af_Saf_Scan`, `Af_SafFlickTest` |
| `80813860` | `Af_Calc_Giveup_Cnt_Thr` | 292 |  | — | — |
| `80813984` | `Af_Calc_InterPos_3P_Quad` | 532 |  | — | `Af_Calc_CompenPeakPos` |
| `80813b98` | `Af_Calc_CompenPeakPos` | 384 |  | `Af_Calc_InterPos_3P_Quad` | `Af_Saf_Scan`, `Af_SafFlickTest` |
| `80813d18` | `Af_Calc_TargetData` | 720 | Dati: `af_para`, `af_crv_data`, `af_ae_info` +1 | — | `Af_Adj_Saf_MainSequence`, `Af_Saf_MainSequence`, `Af_AfAfterZoom_MainSequence` |
| `80813fe8` | `Af_Get_MinTime_ScanMode` | 16 |  | — | `Af_Saf_MainSequence` |
| `80813ff8` | `Af_Get_AfVd_Time` | 48 |  | — | `Af_Get_AeInfo` |
| `80814028` | `Af_Get_AfElecShutter_Time` | 52 | Dati: `T_AF_TV2SS` | — | `Af_Get_AeInfo` |
| `8081405c` | `Af_Get_Us2Ms` | 60 |  | — | `Af_Saf_Scan`, `Af_Delay_For_FirstExp` |
| `80814098` | `Af_Fcs_Get_TarPos` | 16 |  | — | `Af_Saf_Scan`, `Af_Caf_Climb_Set_LensDrvPara`, `Af_Caf_PeakChk_Set_LensDrvPara` |
| `808140a8` | `Af_Calc_LongLim_ScanDir` | 56 |  | — | `Af_Caf_Observation`, `Af_Caf_Wait_Stable`, `Af_Caf_Dir` |
| `808140e0` | `Af_Calc_ReCalc_DrvPuls4NoOver` | 48 |  | — | `Af_Caf_Climb_Calc_ScanPuls_Main`, `Af_Caf_PeakChk_Calc_ScanPuls_ScanDir` |
| `80814110` | `Af_Calc_Zoom_Step` | 8 | Restituisce sempre 0 | — | — |
| `80814118` | `Af_Calc_Zoom_High_Step` | 100 | Dati: `T_ZOOM_FL` | — | `Af_Get_LensInfo` |
| `8081417c` | `Af_Calc_FocalLength` | 644 | Dati: `T_ZOOM_PULS_ALL`, `T_ZOOM_FL_ALL` | — | — |
| `80814400` | `Af_Calc_FocalLength_35mm` | 16 |  | — | `AfCmd_GetAfInfo` |
| `80814410` | `Af_Calc_Dis2Reci` | 40 |  | — | `Af_Calc_Dis2FcsPos`, `Af_Calc_Adj_InfPos` |
| `80814438` | `Af_Calc_Dis2FcsPos` | 1668 | Dati: `T_DIS_RECI`, `T_ZOOM_FL`, `T_FCS_KURI` | `Af_Calc_Dis2Reci` | `AF_FocusPosCutRange`, `Focus_Tracking`, `Af_Calc_ScanLimit`, `Af_Calc_LowCon_FcsPos`, `Af_Caf_Start` +1 |
| `80814abc` | `Af_Calc_ScanLimit` | 140 |  | `Af_Get_ScanDis`, `Af_Get_ScanMargin`, `Af_Calc_Dis2FcsPos` | `Af_Preparation` |
| `80814b48` | `Af_Calc_Reci2Dis` | 40 |  | — | `Af_Calc_FcsPos2Dis` |
| `80814b70` | `Af_Calc_Adj_InfPos` | 2404 | Dati: `T_DIS_RECI`, `T_ZOOM_PULS_ALL`, `T_ZOOM_FL_ALL` +2 | `Af_Calc_Dis2Reci` | `Af_Get_AdjInfo` |
| `808154d4` | `Af_Calc_InfPos` | 548 |  | — | `Af_Get_LensInfo` |
| `808156f8` | `Af_Calc_FcsPos2Dis` | 2176 | Dati: `T_ZOOM_FL`, `T_FCS_KURI`, `T_DIS_RECI` +1 | `Af_Calc_Reci2Dis` | `DspDrv_Set_AfResrc_Reback`, `Focus_Tracking`, `AfCmd_GetAfInfo`, `Af_Get_DefocusApply_Flag`, `Af_Caf_Fix_Pos` +3 |
| `80815f78` | `Af_Calc_K_Value` | 540 | Dati: `T_ZOOM_FL`, `T_FCS_K_VAL` | — | `Af_Get_LensInfo` |
| `80816194` | `Af_Calc_LensCoverZone` | 48 |  | — | `Af_Get_LensInfo` |
| `808161c4` | `Af_Calc_K_Fno_Correction` | 52 | Dati: `T_FCS_K_VAL`, `T_FNO` | — | `Af_Set_Para` |
| `808161f8` | `Af_Calc_MechaLim_FcsPos` | 568 | Dati: `T_FAR_DIS_NORMAL`, `T_NEAR_DIS_NORMAL`, `T_ZOOM_FL` | — | — |
| `80816430` | `Af_Calc_LowCon_Dis` | 324 | Dati: `T_LOWCONT_DIS_SMACRO`, `T_LOWCONT_DIS_NORMAL`, `T_LOWCONT_DIS_MACRO` | `AF_check_SCEAN_NIGHT` | `Af_Calc_LowCon_FcsPos` |
| `80816574` | `Af_Calc_LowCon_FcsPos` | 88 |  | `Af_Calc_LowCon_Dis`, `Af_Calc_Dis2FcsPos` | `Af_Set_Para` |
| `808165cc` | `Af_Calc_Iris_Shift_Puls` | 68 | Dati: `T_FCS_SHIFT_DESIGN_PULS_WITH_IRIS` | — | `Af_Get_LensInfo` |
| `80816610` | `Af_Calc_Motion_Detect` | 136 |  | — | `Af_Motion_Detect` |
| `80816698` | `Af_Motion_Detect` | 276 | Dati: `af_lens_info`, `T_AF_MD_NO_MD_THR_PERCNT`, `T_AF_MD_MD_THR_PERCNT` | `DspDrv_Get_AfVal`, `Af_Calc_Motion_Detect` | `Af_Motion_Detect_Main` |
| `808167ac` | `Af_Calc_Average` | 56 |  | — | — |
| `808167e4` | `Af_Calc_Max_Min` | 80 |  | — | `Af_Caf_Wait_Stable` |
| `80816834` | `Af_Calc_SelfGuideSound_Info` | 1088 | Dati: `T_FD_SELFGUIDE_RNG_V_HIGH_PERCNT`, `T_FD_SELFGUIDE_HZ` | `__floatsidf`, `sqrt`, `__fixunsdfsi` | `Af_Get_SelfGuideSound_Info` |
| `80816c74` | `Af_Dbg_ScanDataGraph_Draw` | 76 |  | — | `Af_Caf_Climb_Dbg_Final_Prt` |
| `80816cc0` | `Af_Dbg_ScanDataGraph_DrawWithIDG` | 76 |  | — | `Af_Dbg_DataPrt` |
| `80816d0c` | `Af_Printf_Binary` | 28 |  | — | — |
| `80816d28` | `Af_Calc_AfVal_Lpf` | 244 | Dati: `af_para` | — | `Af_Saf_Scan` |
| `80816e1c` | `Af_Calc_Fd_Dis` | 88 |  | — | — |
| `80816e74` | `Af_Calc_Cent4Resol_ResPoint` | 420 | Dati: `YIDX_TO_AEIDX.2` | `Af_Set_OutInfo` | `Af_Control_Main` |
| `80817018` | `Af_Calc_ScanMargin2` | 204 |  | — | — |
| `808170e4` | `Af_Calc_Wnd_Pct2Pix` | 540 |  | — | `DspDrv_Zoran_Set_AfWnd` |
| `80817300` | `Af_Calc_Wnd_AreaInfo2Pix` | 244 |  | — | `DspDrv_Zoran_Set_AfWnd` |
| `808173f4` | `Af_Calc_Wnd_XYCoord2Index` | 236 | Testi: `Af_Calc_Wnd_XYCoord2Index Ftn Is Error Call…` | `Printf_FB` | `DspDrv_Zoran_Get_AfStat` |
| `808174e0` | `Af_Calc_Val_Related_Gain` | 1416 |  | `__floatsidf`, `__muldf3`, `pow`, `__adddf3`, `__fixdfsi` | `Af_Get_MinMax_Min_Thr`, `Af_Get_Filter_Coring` |
| `80817a68` | `Af_Calc_AfRate` | 260 | Dati: `af_sys_info` | `Af_Get_MinMax_Min_Thr` | `DspDrv_Zoran_Get_AfStat`, `Af_Caf_Get_Val` |
| `80817b6c` | `Af_Caf_Make_Val` | 272 | Dati: `T_CAF_SML_WND_IDX` | — | `Af_Caf_Get_Val` |
| `80817c7c` | `Af_Caf_Dir_Calc_Det_Cnt` | 84 |  | — | `Af_Caf_Dir` |
| `80817cd0` | `Af_Caf_Dir_Calc_FarNear_Pos` | 132 |  | — | `Af_Caf_Dir_Init` |
| `80817d54` | `Af_Caf_Climb_Calc_ScanPuls` | 340 |  | — | `Af_Caf_Climb_Calc_ScanPuls_Main` |
| `80817ea8` | `Af_Caf_Climb_Calc_LimReachFlag` | 104 |  | — | `Af_Caf_Climb` |
| `80817f10` | `Af_Caf_Sel_Wnd_Type` | 8 |  | — | — |
| `80817f18` | `Af_Caf_Sel_Ftr_Type` | 28 |  | — | — |
| `80817f34` | `Af_Caf_IsStable` | 104 |  | — | `Af_Caf_Observation_Calc_Area`, `Af_Caf_Observation`, `Af_Caf_Wait_Stable`, `Af_Caf_PeakChk_Chk_Stable` |
| `80817f9c` | `Af_Caf_Observation_Calc_Area` | 120 |  | `Af_Caf_IsStable` | — |
| `80818014` | `Af_Calc_LowLum_Condition` | 312 | Dati: `sAePatchLiveview`, `af_ae_info` | — | `Af_Set_Para` |
| `8081814c` | `Af_Move` | 492 | Dati: `af_sys_info`, `af_lens_info` | `FcsDrv_Get_CurPos`, `Af_Fcs_Get_Dir`, `Af_LensDrv_Set_MoveFlg`, `FcsDrv_Stop`, `Af_LensDrv_Set_LensStopFlag` +2 | `Af_Saf_Scan`, `Af_Adj_Saf_MainSequence`, `Af_Saf_MainSequence`, `Af_AfAfterZoom_MainSequence` |
| `80818338` | `Af_Caf_Get_CurPos` | 8 | Breve; unica chiamata a `FcsDrv_Get_CurPos` | `FcsDrv_Get_CurPos` | `CAf_Move`, `Af_Caf_PeakChk_Init`, `Af_Caf_Observation`, `Af_Caf_Dir_Init`, `Af_Caf_Wait_Stable` +7 |
| `80818340` | `CAf_Move` | 236 |  | `Af_Caf_Get_CurPos`, `Af_Fcs_Get_Dir`, `Af_LensDrv_Set_MoveFlg`, `Af_LensDrv_Set_LensStopFlag`, `FcsDrv_Move` | `Af_Caf_Main` |
| `8081842c` | `Af_Delay_For_FirstExp` | 96 | Dati: `af_ae_info` | `Af_Get_Us2Ms`, `DspDrv_Delay_Ms`, `DspDrv_Wait_VSub` | `Af_Saf_Scan` |
| `8081848c` | `Af_Var_Init` | 160 | Dati: `af_eval_val`, `af_crv_data`, `af_scan_data` +2 | `memset` | `Af_Saf_Scan` |
| `8081852c` | `Af_Motion_Detect_Main` | 96 | Dati: `af_motion_detect_data` | `Af_Set_OutInfo`, `Af_Motion_Detect` | `Af_Control_Main` |
| `8081858c` | `Af_Get_SelfGuideSound_Info` | 144 | Dati: `af_sys_info`, `af_area_info` | `Af_Get_SysInfo`, `memset`, `Af_Get_AreaInfo`, `Af_Calc_SelfGuideSound_Info`, `Af_Set_OutInfo` | `Af_Control_Main` |
| `8081861c` | `Af_Get_DefocusApply_Flag` | 184 | Dati: `af_lens_info`, `af_tar_data`, `af_sys_info` +3 | `Af_Calc_FcsPos2Dis`, `Af_Get_OutInfo` | `Af_Get_ShiftPuls` |
| `808186d4` | `Af_Get_ShiftPuls` | 156 | Dati: `af_scan_data`, `af_lens_info`, `af_ae_info` +1 | `Af_Get_DefocusApply_Flag` | `Af_Saf_MainSequence` |
| `80818770` | `Af_Set_OutInfo_All` | 92 | Dati: `af_tar_data`, `af_jdg_res` | `Af_Set_OutInfo` | `Af_Adj_Saf_MainSequence`, `Af_Saf_MainSequence`, `Af_SafFlickTest`, `Af_AfAfterZoom_MainSequence` |
| `808187cc` | `Af_Set_Cent4Resol_Info` | 92 | Dati: `af_tar_data`, `af_cent4resol_info` | — | `Af_Adj_Saf_MainSequence` |
| `80818828` | `Af_Get_MinMax_Min_Thr` | 300 | Dati: `af_sys_info`, `af_ae_info` | `AeReadPLInfo`, `Af_Calc_Val_Related_Gain` | `Af_Get_Val`, `Af_Calc_AfRate`, `Af_Set_Para` |
| `80818954` | `Af_Set_Para` | 2004 | Dati: `af_sys_info`, `T_AF_FINE_GIVEUP_CNT_THRES`, `T_AF_ROUGH_GIVEUP_CNT_THRES` +8 | `Af_Calc_K_Fno_Correction`, `Af_Calc_LowCon_FcsPos`, `Af_Calc_LowLum_Condition`, `Af_Get_MinMax_Min_Thr`, `Af_Set_OutInfo` | `Af_Preparation` |
| `80819128` | `Af_Preparation` | 796 | Dati: `af_sys_info`, `af_ae_info`, `af_lens_info` +9 | `memset`, `Af_Get_SysInfo`, `Af_Get_AeInfo`, `Af_Get_LensInfo`, `Af_Get_AreaInfo` +9 | `Af_Adj_Saf_MainSequence`, `Af_Saf_MainSequence`, `Af_SafFlickTest`, `Af_AfAfterZoom_MainSequence`, `Af_Motion_Detect_Init` +1 |
| `80819444` | `Af_Motion_Detect_Init` | 152 | Dati: `af_motion_detect_data`, `af_ae_info`, `af_para` | `Af_Preparation`, `DspDrv_Zoran_VDSync_OnOff`, `I43_SetParam`, `memset`, `Af_Set_OutInfo` | `Af_Control_Main` |
| `808194dc` | `Af_Get_Filter_Coring` | 284 | Dati: `af_sys_info`, `af_ae_info` | `AeReadPLInfo`, `Af_Calc_Val_Related_Gain` | `DspDrv_Zoran_Set_AfFilter` |
| `808195f8` | `Af_Value_Disp2Osd_Test` | 340 | Testi: `L%ld H%ld P%ld S%x C%d`. Dati: `af_sys_info`, `caf_info`, `af_ae_info` +2 | `DspDrv_Get_AfVal`, `OSDTextCLUTColor`, `sprintf`, `I43_SetOSDDisplayAttr`, `I43_OSDDrawShape` +1 | `Af_Saf_Value_Disp_Test` |
| `8081974c` | `Af_Saf_Value_Disp_Test` | 84 |  | `DspDrv_Wait_VSub`, `Af_Value_Disp2Osd_Test`, `DspDrv_Delay_Ms` | — |
| `808197a0` | `Af_Get_CurDis` | 12 | Restituisce `caf_info+0xa0` | — | `STW_AF_GetDistance`, `Af_Caf_Get_Macro_Flag`, `Af_Caf_Get_MacroPortrait_Flag` |
| `808197ac` | `Af_Caf_Get_Macro_Flag` | 88 | Dati: `af_lens_info`, `T_FAR_DIS_ADS_MACRO` | `Af_Get_CurDis` | `STW_AF_GetMacroDetect` |
| `80819804` | `Af_Caf_Get_MacroPortrait_Flag` | 88 | Dati: `af_lens_info`, `T_FAR_DIS_ADS_MACROPORTRAIT` | `Af_Get_CurDis` | `STW_AF_GetMacroPortraitDetect` |
| `8081985c` | `Af_Caf_Start_Delay_Init` | 12 | Azzera `caf_info` | — | `Af_Caf_Start`, `Af_Caf_Main` |
| `80819868` | `Af_Caf_Start` | 188 | Dati: `caf_info`, `af_scan_data`, `af_lens_info` | `Af_Preparation`, `Af_Calc_Dis2FcsPos`, `Af_Caf_Start_Delay_Init` | `Af_Control_Main` |
| `80819924` | `Af_Caf_Stop` | 96 | Dati: `caf_info` | `DspDrv_Zoran_VDSync_OnOff`, `FcsDrv_Wait_FocusStop`, `DspDrv_Delay_Ms`, `FcsDrv_Stop`, `DspDrv_Set_AfResrc_Reback` | `Af_Control_Main` |
| `80819984` | `Af_Caf_Vd_Isr` | 124 | Dati: `caf_info`, `AF_bOpenFinish`, `gZoomStopFlag` +1 | `FcsDrv_Get_MoveFlag`, `AeCkIrisDriving`, `Af_Thread_Control` | via puntatore: `DspDrv_Set_AfResrc` |
| `80819a00` | `Af_Caf_Fix_Pos_Init` | 8 | Vuota: non fa nulla | — | — |
| `80819a08` | `Af_Caf_Fix_Pos` | 112 | Dati: `af_lens_info`, `caf_info` | `Af_Calc_Dis2FcsPos`, `Af_Calc_FcsPos2Dis` | `Af_Caf_Main` |
| `80819a78` | `Af_Caf_Get_Val` | 204 | Dati: `caf_val_buf`, `caf_info` | `Af_Caf_Make_Val`, `Af_Calc_AfRate` | `Af_Caf_Main` |
| `80819b44` | `Af_Caf_Sel_Area_Ftr` | 24 | Dati: `caf_info` | — | `Af_Caf_Wait_Stable`, `Af_Caf_Dir` |
| `80819b5c` | `Af_Caf_Update_Ref_Val` | 172 | Dati: `caf_info` | — | `Af_Caf_Wait_Stable`, `Af_Caf_Dir`, `Af_Caf_Comeback`, `Af_Caf_Climb_Update_MaxData_RefData`, `Af_Caf_PeakChk_Chk_Stable` +3 |
| `80819c08` | `Af_Caf_Set_SeqCnt_PhaseCnt` | 52 |  | — | `Af_Caf_Dir`, `Af_Caf_PeakChk` |
| `80819c3c` | `Af_Caf_Wait_Stable_Init` | 40 | Dati: `caf_info` | — | `Af_Caf_Start_Delay`, `Af_Caf_Observation`, `Af_Caf_PeakChk_Chk_Stable` |
| `80819c64` | `Af_Caf_Start_Delay` | 88 | Testi: `ce+f+he+f+he+w+f+h`. Dati: `caf_info` | `Af_Caf_Wait_Stable_Init`, `I43_SetStatisticsPattern` | `Af_Caf_Main` |
| `80819cbc` | `Af_Caf_PeakChk_Init` | 140 | Dati: `af_scan_data`, `caf_info` | `Af_Caf_Get_CurPos` | `Af_Caf_Observation`, `Af_Caf_Wait_Stable`, `Af_Caf_Dir`, `Af_Caf_Climb_Dec_Proc`, `Af_Caf_Comeback` +1 |
| `80819d48` | `Af_Caf_Observation` | 580 | Dati: `caf_info`, `af_lens_info`, `af_scan_data` | `Af_Caf_Get_CurPos`, `Af_Calc_FcsPos2Dis`, `Af_Caf_IsStable`, `Af_Caf_Wait_Stable_Init`, `Af_Calc_LongLim_ScanDir` +3 | `Af_Caf_Main` |
| `80819f8c` | `Af_Caf_Dir_Init` | 340 | Dati: `af_scan_data`, `caf_info` | `Af_Caf_Get_CurPos`, `Af_Caf_Dir_Calc_FarNear_Pos` | `Af_Caf_Wait_Stable` |
| `8081a0e0` | `Af_Caf_Wait_Stable` | 504 | Dati: `caf_info`, `af_scan_data` | `Af_Calc_Max_Min`, `Af_Caf_IsStable`, `Af_Caf_Dir_Init`, `FcsDrv_Hold`, `Af_Caf_Update_Ref_Val` +5 | `Af_Caf_Main` |
| `8081a2d8` | `Af_Caf_Climb_Init` | 212 | Dati: `caf_info`, `af_scan_data` | `memset` | `Af_Caf_Dir`, `Af_Caf_Climb_Not_Dec_Proc`, `Af_Caf_PeakChk_Dec_Expect_Proc` |
| `8081a3ac` | `Af_Caf_Dir` | 504 | Dati: `caf_info`, `af_scan_data` | `Af_Caf_Set_SeqCnt_PhaseCnt`, `Af_Caf_Sel_Area_Ftr`, `Af_Caf_Dir_Calc_Det_Cnt`, `Af_Caf_Update_Ref_Val`, `Af_Caf_Climb_Init` +3 | `Af_Caf_Main` |
| `8081a5a4` | `Af_Caf_Dir_Dbg_Final_Prt` | 8 | Vuota: non fa nulla | — | — |
| `8081a5ac` | `Af_Caf_Dir_Dbg_VD_Prt` | 8 | Vuota: non fa nulla | — | — |
| `8081a5b4` | `Af_Caf_Comeback_Init` | 24 | Dati: `caf_info` | — | `Af_Caf_Climb_Dec_Proc`, `Af_Caf_Climb` |
| `8081a5cc` | `Af_Caf_Climb_Copy_ScanVal` | 148 | Dati: `caf_info` | — | `Af_Caf_Climb` |
| `8081a660` | `Af_Caf_Climb_Dec_Proc` | 488 | Dati: `caf_info`, `af_scan_data`, `af_lens_info` +1 | `Af_Caf_Comeback_Init`, `Af_Calc_FcsPos2Dis`, `Af_Fcs_Get_ChgDir`, `Af_Caf_PeakChk_Init` | `Af_Caf_Climb` |
| `8081a848` | `Af_Caf_Observation_Init` | 28 | Dati: `caf_info` | — | `Af_Caf_Comeback`, `Af_Caf_Climb_Not_Dec_Proc`, `Af_Caf_PeakChk_Set_LensDrvPara`, `Af_Caf_PeakChk_Dec_Expect_Proc` |
| `8081a864` | `Af_Caf_Comeback` | 216 | Dati: `caf_info` | `Af_Caf_Update_Ref_Val`, `Af_Caf_Observation_Init`, `Af_Fcs_Get_ChgDir`, `Af_Caf_PeakChk_Init` | `Af_Caf_Main` |
| `8081a93c` | `Af_Caf_Climb_Update_MaxData_RefData` | 292 | Dati: `caf_info` | `Af_Update_MaxPoint`, `Af_Caf_Update_Ref_Val` | `Af_Caf_Climb_Not_Dec_Proc`, `Af_Caf_Climb` |
| `8081aa60` | `Af_Caf_Climb_Not_Dec_Proc` | 476 | Dati: `caf_info`, `af_scan_data`, `af_lens_info` +1 | `Af_Caf_Climb_Update_MaxData_RefData`, `Af_Calc_FcsPos2Dis`, `Af_Fcs_Get_ChgDir`, `Af_Caf_Climb_Init`, `Af_Caf_Observation_Init` | `Af_Caf_Climb` |
| `8081ac3c` | `Af_Caf_Climb_Calc_ScanPuls_Main` | 116 | Dati: `caf_info`, `af_scan_data` | `Af_Caf_Get_CurPos`, `Af_Caf_Climb_Calc_ScanPuls`, `Af_Calc_ReCalc_DrvPuls4NoOver` | `Af_Caf_Climb_Set_LensDrvPara` |
| `8081acb0` | `Af_Caf_Climb_Set_LensDrvPara` | 260 | Dati: `caf_info`, `af_scan_data` | `Af_Caf_Get_CurPos`, `Af_Caf_Climb_Calc_ScanPuls_Main`, `Af_Fcs_Get_TarPos` | `Af_Caf_Climb` |
| `8081adb4` | `Af_Caf_Climb` | 720 | Dati: `caf_info`, `af_scan_data` | `Af_Caf_Get_CurPos`, `Af_Caf_Climb_Calc_LimReachFlag`, `Af_Caf_Climb_Copy_ScanVal`, `Af_Check_Val_Long_Dec`, `Af_Caf_Climb_Dec_Proc` +5 | `Af_Caf_Main` |
| `8081b084` | `Af_Caf_Climb_Dbg_VD_Prt` | 8 | Vuota: non fa nulla | — | — |
| `8081b08c` | `Af_Caf_Climb_Dbg_Final_Prt` | 88 | Dati: `caf_info` | `Af_Dbg_ScanDataGraph_Draw` | — |
| `8081b0e4` | `Af_Caf_PeakChk_Update_MaxData` | 88 | Dati: `caf_info` | `Af_Caf_Get_CurPos`, `Af_Update_MaxPoint` | `Af_Caf_PeakChk` |
| `8081b13c` | `Af_Caf_PeakChk_Chk_Stable` | 164 | Dati: `caf_info` | `Af_Caf_Update_Ref_Val`, `Af_Caf_Wait_Stable_Init`, `Af_Caf_IsStable` | `Af_Caf_PeakChk` |
| `8081b1e0` | `Af_Caf_PeakChk_Inc_Expect_Proc` | 204 | Dati: `caf_info` | `Af_Calc_Value_Diff_Flag`, `Af_Caf_Update_Ref_Val`, `Af_Fcs_Get_ChgDir`, `Af_Caf_PeakChk_Init` | `Af_Caf_PeakChk` |
| `8081b2ac` | `Af_Caf_PeakChk_Calc_ScanPuls_ScanDir` | 496 | Dati: `caf_info`, `af_scan_data`, `_udInkC` | `Af_Caf_Get_CurPos`, `Af_Calc_ReCalc_DrvPuls4NoOver`, `Af_Fcs_Get_ChgDir`, `Af_Fcs_Get_Dir` | `Af_Caf_PeakChk_Set_LensDrvPara` |
| `8081b49c` | `Af_Caf_PeakChk_Set_LensDrvPara` | 168 | Dati: `caf_info` | `Af_Caf_PeakChk_Calc_ScanPuls_ScanDir`, `Af_Caf_Get_CurPos`, `Af_Fcs_Get_TarPos`, `Af_Caf_Observation_Init` | `Af_Caf_PeakChk_Dec_Expect_Proc`, `Af_Caf_PeakChk` |
| `8081b544` | `Af_Caf_PeakChk_Dec_Expect_Proc` | 500 | Dati: `caf_info` | `Af_Calc_Value_Diff_Flag`, `Af_Caf_Update_Ref_Val`, `Af_Caf_Climb_Init`, `Af_Caf_PeakChk_Set_LensDrvPara`, `Af_Fcs_Get_ChgDir` +1 | `Af_Caf_PeakChk` |
| `8081b738` | `Af_Caf_PeakChk` | 352 | Dati: `caf_info` | `Af_Caf_Set_SeqCnt_PhaseCnt`, `Af_Caf_PeakChk_Update_MaxData`, `Af_Caf_PeakChk_Chk_Stable`, `Af_Caf_Update_Ref_Val`, `Af_Caf_PeakChk_Set_LensDrvPara` +2 | `Af_Caf_Main` |
| `8081b898` | `Af_Caf_Main` | 356 | Dati: `caf_info`, `af_ae_info` | `FcsDrv_Get_MoveFlag`, `Af_Get_AeInfo`, `DspDrv_Zoran_Set_AfFilter`, `Af_Caf_Get_Val`, `Af_Caf_Start_Delay_Init` +9 | `Af_Thread` |
| `8081b9fc` | `Af_Caf_PeakChk_Dbg_Final_Prt` | 8 | Vuota: non fa nulla | — | — |
| `8081ba04` | `Af_Caf_PeakChk_Dbg_VD_Prt` | 8 | Vuota: non fa nulla | — | — |
| `8081ba0c` | `Af_Caf_Observation_Dbg_Final_Prt` | 8 | Vuota: non fa nulla | — | — |
| `8081ba14` | `Af_Caf_Observation_Dbg_VD_Prt` | 8 | Vuota: non fa nulla | — | — |
