# Tasti, tocco, movimento e vibrazione: funzioni, parte 2 di 3

[Inizio](../README.md) · [Tasti, tocco, movimento e vibrazione](README.md) · [precedente](funzioni-01.md) · [successiva](funzioni-03.md)

## Riconoscimento gesti (dio)

322 funzioni, da `8081ba1c` a `80832fb8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8081ba1c` | `RotatePoint` | 212 | Dati: `_nCos`, `_nSin` | — | `dioHwrAddPoint` |
| `8081baf0` | `dioHwrSetRotateCoordSystem` | 116 | Dati: `_nCoordHeight`, `_nCoordWidth`, `_nRotAng` | — | — |
| `8081bb64` | `dioHwrInkClear` | 28 | Breve; unica chiamata a `memset`. Dati: `_pInkBuff`, `s_nPoints` | `memset` | `TSP_GestureJudge`, `dioHwrCloseHWR` |
| `8081bb80` | `dioHwrDeleteStroke` | 132 | Dati: `s_nPoints`, `_pInkBuff` | — | — |
| `8081bc04` | `dioHwrAddPoint` | 188 | Dati: `s_nPoints`, `_nRotAng`, `_pInkBuff` +2 | `RotatePoint` | `TSP_GestureJudge` |
| `8081bcc0` | `dioHwrEndStroke` | 60 | Dati: `s_nPoints`, `_pInkBuff` | — | `TSP_GestureJudge` |
| `8081bcfc` | `swap` | 36 |  | — | `quicksort` |
| `8081bd20` | `quicksort` | 276 |  | `swap` | `median` |
| `8081be34` | `median` | 80 |  | `quicksort` | `median_filter` |
| `8081be84` | `dioHwrInkToDioInk` | 220 |  | — | `median_filter`, `dioHwrRecognizeByDioPen` |
| `8081bf60` | `median_filter` | 512 |  | `malloc`, `dioHwrInkToDioInk`, `median`, `free` | `dioHwrRecognize` |
| `8081c160` | `dioHwrGetRecogMode` | 312 | Dati: `_bUseDioPen` | — | `dioHwrRecognize` |
| `8081c298` | `dioTestCb` | 8 | Vuota: non fa nulla | — | — |
| `8081c2a0` | `dioHwrSetRamBuff` | 28 | Dati: `_pRamBuff`, `_nRamSize`, `_pRomBuff` | — | `dioHwrSetMemory` |
| `8081c2bc` | `dioHwrSetMemory` | 44 | Breve; unica chiamata a `dioHwrSetRamBuff`. Dati: `_pRomBuff` | `dioHwrSetRamBuff` | — |
| `8081c2e8` | `dioHwrGetInkBuff` | 12 | Restituisce `_pInkBuff` | — | — |
| `8081c2f4` | `dioHwrGetInkPoint` | 36 | Dati: `_pInkBuff` | — | `GetGestureMinMax` |
| `8081c318` | `dioHwrGetInkCount` | 12 | Restituisce `s_nPoints` | — | `GetGestureMinMax` |
| `8081c324` | `dioHwrSetUserCharSet` | 332 | Dati: `_latin1Symbol`, `_pwUserCharSet`, `_nUserCharSet` | `memset`, `memcpy`, `IsUserCharSet` | `TSP_GestureJudge` |
| `8081c470` | `dioHwrFreeUserCharSet` | 48 | Breve; unica chiamata a `memset`. Dati: `_pwUserCharSet`, `_nUserCharSet` | `memset` | — |
| `8081c4a0` | `dioHwrGetInkMaxBuffSize` | 8 | Restituisce sempre 524 | — | — |
| `8081c4a8` | `dioHwrSetInkBuff` | 96 | Dati: `_pInkBuff`, `s_nPoints` | `memset`, `memcpy` | — |
| `8081c508` | `dioHwrSetWritingArea` | 56 | Dati: `_rtWritingArea`, `_sizeRate` | — | — |
| `8081c540` | `IsArrowGesture` | 48 |  | — | `SetGestureState4MultiStroke` |
| `8081c570` | `IsCrossState` | 312 |  | — | `SetGestureState4MultiStroke` |
| `8081c6a8` | `IsSameDiagonalShape` | 124 | Dati: `_nCos` | — | `SetGestureState4MultiStroke` |
| `8081c724` | `SetGestureState4MultiStroke` | 284 | Dati: `_bMultiStrokeGesture`, `_wPreRecog` | `IsArrowGesture`, `IsSameDiagonalShape`, `IsCrossState` | `dioHwrRecognizeByDioPen` |
| `8081c840` | `dioHwrGetState4MultiStroke` | 12 | Restituisce `_bMultiStrokeGesture` | — | — |
| `8081c84c` | `dioHwrFreeState4MultiStroke` | 24 | Dati: `_wPreRecog`, `_bMultiStrokeGesture` | — | `TSP_GestureJudge` |
| `8081c864` | `dioHwrRecognizeByDioPen` | 520 | Dati: `dioInk`, `dioRC`, `_pInkBuff` +2 | `memset`, `dioHwrInkToDioInk`, `dioRecognizeOneChar`, `SetGestureState4MultiStroke` | `dioHwrRecognize` |
| `8081ca6c` | `IsLargeInk` | 196 | Dati: `_rtWritingArea`, `s_nPoints`, `_pInkBuff` +1 | — | — |
| `8081cb30` | `dioHwrRecognize` | 272 | Dati: `s_nPoints`, `_bUseDioPen`, `dioInk` | `dioHwrGetRecogMode`, `memset`, `median_filter`, `dioHwrRecognizeByDioPen` | `TSP_GestureJudge` |
| `8081cc40` | `dioHwrRecognizeSentence` | 8 | Restituisce sempre 0 | — | — |
| `8081cc48` | `dioHwrSetEuroLang` | 8 | Vuota: non fa nulla | — | — |
| `8081cc50` | `dioHwrCloseHWR` | 8 | Breve; unica chiamata a `dioHwrInkClear` | `dioHwrInkClear` | — |
| `8081cc58` | `dioHwrTestfunction` | 8 | Restituisce sempre 0 | — | — |
| `8081cc60` | `dioSetDBFile` | 8 | Restituisce sempre 1 | — | — |
| `8081cc68` | `MakeFirstCand` | 324 |  | — | `ConfirmSymbolByLocation`, `ConfirmCharBySize`, `PairWiseRecognizer` |
| `8081cdac` | `RemoveOneCand` | 112 |  | — | `RemoveDupCands` |
| `8081ce1c` | `RemoveDupCands` | 240 |  | `RemoveOneCand` | `ConfirmUpperLowerCode` |
| `8081cf0c` | `dioGetDotSizeCode` | 8 | Restituisce sempre 46 | — | `CHAR_EngPostProcessing`, `dioRecognizeOneChar` |
| `8081cf14` | `GetNthInkData` | 136 |  | — | `GetIndexOfDotStrokes`, `GetIndexOfAdjStrokes` |
| `8081cf9c` | `IsDotSize` | 352 |  | — | `GetIndexOfDotStrokes`, `dioRecognizeOneChar` |
| `8081d0fc` | `GetIndexOfDotStrokes` | 216 |  | `malloc`, `memset`, `GetNthInkData`, `IsDotSize`, `free` | — |
| `8081d1d4` | `RemoveNthStrokeFromInk` | 348 |  | `memcpy` | — |
| `8081d330` | `GetIndexOfAdjStrokes` | 336 |  | `malloc`, `memset`, `GetNthInkData`, `newGetPointDist`, `free` | — |
| `8081d480` | `ConnectNthStrokeToPreStroke` | 148 |  | — | — |
| `8081d514` | `CHAR_InitVar` | 308 | Dati: `_nOrgRecMode`, `_cvtData`, `_pcvtData` | `Ink2InkC` | `dioRecognizeOneChar` |
| `8081d648` | `IsTooShort` | 332 |  | — | `dioRecognizeOneChar` |
| `8081d794` | `CHAR_GesPostProcessing` | 148 |  | — | `dioRecognizeOneChar` |
| `8081d828` | `IsDotPostConfirm` | 356 |  | — | `CHAR_EngPostProcessing` |
| `8081d98c` | `CHAR_HanPostProcessing` | 8 | Restituisce sempre 0 | — | — |
| `8081d994` | `PREP_GetBoundingRectangle` | 224 |  | — | `ConfirmSymbolByLocation`, `ConfirmCharBySize` |
| `8081da74` | `dioSymbolOfLocation` | 540 | Dati: `_nCos` | — | `ConfirmSymbolByLocation` |
| `8081dc90` | `ConfirmSymbolByLocation` | 184 | Dati: `_rtWritingArea` | `PREP_GetBoundingRectangle`, `dioSymbolOfLocation`, `MakeFirstCand` | `CHAR_EngPostProcessing` |
| `8081dd48` | `HasSameShapeUpper` | 84 |  | — | `ConfirmCharBySize` |
| `8081dd9c` | `dioIsUpperSize` | 168 |  | — | `ConfirmCharBySize` |
| `8081de44` | `ConfirmCharBySize` | 384 | Dati: `_rtWritingArea`, `_sizeRate`, `_nOrgRecMode` | `HasSameShapeUpper`, `PREP_GetBoundingRectangle`, `dioIsUpperSize`, `MakeFirstCand` | `ConfirmUpperLowerCode` |
| `8081dfc4` | `ChangeCodeByRecogMode` | 180 |  | — | `ConfirmUpperLowerCode` |
| `8081e078` | `ConfirmUpperLowerCode` | 452 | Dati: `_nOrgRecMode` | `ConfirmCharBySize`, `RemoveDupCands`, `ChangeCodeByRecogMode` | `CHAR_EngPostProcessing` |
| `8081e23c` | `CHAR_EngPostProcessing` | 276 | Dati: `_rtWritingArea`, `_nUserCharSet`, `_nOrgRecMode` | `ConfirmUpperLowerCode`, `IsDotPostConfirm`, `dioGetDotSizeCode`, `ConfirmSymbolByLocation` | `dioRecognizeOneChar` |
| `8081e350` | `dioRecognizeOneChar` | 868 | Dati: `_udHanResult`, `_udInkC`, `gbyProgram` +2 | `CHAR_InitVar`, `IsTooShort`, `dioRecognizeAlnum`, `CHAR_EngPostProcessing`, `dioRecognizeGesture` +6 | `dioHwrRecognizeByDioPen` |
| `8081e6b4` | `dioGetConfidenceLevel` | 192 |  | — | `MergeRecogResults` |
| `8081e774` | `MergeRecogResults` | 884 |  | `dioGetConfidenceLevel` | — |
| `8081eae8` | `dioSetRamBuff` | 8 | Restituisce sempre 1 | — | — |
| `8081eaf0` | `NumDownStroke` | 140 |  | — | `GetNumDown` |
| `8081eb7c` | `GetDirS2E` | 92 |  | `newGetTwoPtAngle` | `GetFeature` |
| `8081ebd8` | `GetPositionCode` | 64 |  | — | `GetPosSpt`, `GetPosEpt`, `CalcPositionPreclass` |
| `8081ec18` | `GetPosSpt` | 32 | Breve; unica chiamata a `GetPositionCode` | `GetPositionCode` | `GetFeature` |
| `8081ec38` | `GetPosEpt` | 52 |  | `GetPositionCode` | `GetFeature` |
| `8081ec6c` | `CalcPositionPreclass` | 136 | Dati: `_unBitOp` | `GetPositionCode` | — |
| `8081ecf4` | `GetNumDown` | 72 |  | `NumDownStroke` | `GetFeature` |
| `8081ed3c` | `SizeNormalize` | 132 |  | — | `GetFeature`, `ResampleInk` |
| `8081edc0` | `IsShortStroke` | 124 |  | — | `GetFeature` |
| `8081ee3c` | `newGetPrimitiveDist` | 244 |  | — | `newEvalMatching`, `newEvalMatchingG` |
| `8081ef30` | `GetSharedModel` | 600 | Dati: `_bUnistroke`, `_nUserCharSet`, `_nRecogMode` | — | `newTestLetter` |
| `8081f188` | `IsHonyongSymbol` | 60 | Dati: `_unGestureModels` | — | — |
| `8081f1c4` | `IsUpperAlpha` | 16 |  | — | — |
| `8081f1d4` | `IsLowerAlpha` | 16 |  | — | — |
| `8081f1e4` | `IsUpperMode` | 16 |  | — | `ToLower`, `IsSameModeChar` |
| `8081f1f4` | `IsLowerMode` | 16 |  | — | `ToUpper`, `IsSameModeChar` |
| `8081f204` | `ToLower` | 76 |  | `IsUpperMode` | — |
| `8081f250` | `ToUpper` | 76 |  | `IsLowerMode` | — |
| `8081f29c` | `IsAlphaMode` | 36 |  | — | `IsSameModeChar` |
| `8081f2c0` | `IsNumericMode` | 16 |  | — | `IsSameModeChar` |
| `8081f2d0` | `IsUserCharSet` | 80 | Dati: `_nUserCharSet`, `_pwUserCharSet` | — | `dioHwrSetUserCharSet`, `IsSameMode`, `newTestGesture`, `PairRec4FigureGesture` |
| `8081f320` | `IsGestureMode` | 72 |  | — | `IsSameModeChar` |
| `8081f368` | `IsGestureExMode` | 260 |  | — | `IsSameModeChar` |
| `8081f46c` | `IsGestureFigMode` | 112 |  | — | `IsSameModeChar` |
| `8081f4dc` | `IsFlickMode` | 36 |  | — | `IsSameModeChar` |
| `8081f500` | `IsSymbolMode` | 84 |  | — | `IsSameModeChar` |
| `8081f554` | `IsSameModeChar` | 396 | Dati: `_bUnistroke`, `_nRecogMode` | `IsAlphaMode`, `IsNumericMode`, `IsGestureExMode`, `IsUpperMode`, `IsLowerMode` +4 | `IsSameMode` |
| `8081f6e0` | `IsSameMode` | 100 | Dati: `_nUserCharSet` | `IsSameModeChar`, `IsUserCharSet` | `newTestLetter`, `newTestGesture`, `dioRecognizeAlnum` |
| `8081f744` | `Ink2engData` | 1160 | Dati: `_nRecogMode` | — | `dioRecognizeAlnum`, `dioRecognizeGesture`, `ResampleInk` |
| `8081fbcc` | `GetFeature` | 504 | Dati: `_unBitOp` | `newPreprocessing`, `SizeNormalize`, `GetDirS2E`, `GetPosSpt`, `GetPosEpt` +2 | `dioRecognizeAlnum`, `dioRecognizeGesture` |
| `8081fdc4` | `TestPreClass` | 100 |  | — | `newTestLetter`, `newTestGesture` |
| `8081fe28` | `newEvalMatching` | 224 |  | `newGetPrimitiveDist` | `newTestLetter` |
| `8081ff08` | `PairWiseRecognizer` | 436 | Dati: `_ucMinModels`, `dioRC`, `_unMinDist` | `MakeFirstCand`, `GesExPairWiseRecognition`, `AlnumPairWiseRecognition` | `dioRecognizeAlnum`, `dioRecognizeGesture` |
| `808200bc` | `GetYTurnCount` | 348 |  | — | `newTestLetter` |
| `80820218` | `newTestLetter` | 1588 | Dati: `_unMinDist`, `_nRecogMode`, `_cModelInfo` +2 | `IsSameMode`, `GetSharedModel`, `TestPreClass`, `newEvalMatching`, `GetYTurnCount` | `dioRecognizeAlnum` |
| `8082084c` | `newEvalMatchingG` | 224 |  | `newGetPrimitiveDist` | `newTestGesture` |
| `8082092c` | `isGestureDelete` | 232 |  | — | `newTestGesture` |
| `80820a14` | `isGestureUser1` | 144 |  | `GetMinMaxValue` | `newTestGesture` |
| `80820aa4` | `newTestGesture` | 1088 | Dati: `_nRecogMode`, `_ucMinModels`, `_cModelInfo` +3 | `IsSameMode`, `TestPreClass`, `newEvalMatchingG`, `isGestureDelete`, `isGestureUser1` +1 | `dioRecognizeGesture` |
| `80820ee4` | `ChangeOrderDevPriority` | 136 |  | — | `dioRecognizeAlnum` |
| `80820f6c` | `dioSortCandidate` | 148 |  | — | `mergeDioResult` |
| `80821000` | `mergeDioResult` | 480 | Dati: `_cModelInfo`, `_unMinDist`, `_ucMinModels` | `memset`, `dioSortCandidate` | `dioRecognizeOneChar`, `dioRecognizeAlnum` |
| `808211e0` | `IsStraightLineX` | 156 |  | — | `GestureConfirm`, `confirm_symbol_slash`, `PairRec4GeneralSpec`, `PairRec4FigureGesture`, `AlnumPairWiseRecognition` |
| `8082127c` | `IsStraightLineY` | 184 |  | — | `GestureConfirm`, `pair_1_from_6_2`, `confirm_symbol_slash`, `pair_semicolon_from_colon`, `pair_semicolor_from_a1` +3 |
| `80821334` | `IsRightAng` | 228 |  | `newGetThreePtAngleB` | `GestureConfirm` |
| `80821418` | `pair_halfcircle_from_circle` | 400 |  | `GetMinMaxValue4OneStroke` | `GestureConfirm` |
| `808215a8` | `GestureConfirm` | 764 | Dati: `_pcvtData` | `IsStraightLineX`, `IsStraightLineY`, `pair_circle_from_smallB_1`, `pair_halfcircle_from_circle`, `IsRightAng` | `dioRecognizeGesture` |
| `808218a4` | `dioRecognizeAlnum` | 560 | Dati: `_pcvtData`, `_nRecogMode`, `_pFet` +7 | `Ink2engData`, `GetFeature`, `PairWiseRecognizer`, `ChangeOrderDevPriority`, `IsSameMode` +2 | `dioRecognizeOneChar` |
| `80821ad4` | `dioRecognizeGesture` | 664 | Dati: `_pcvtData`, `_pFet`, `_ucMinModels` +10 | `memset`, `Ink2engData`, `GetFeature`, `GestureConfirm`, `PairWiseRecognizer` +1 | `dioRecognizeOneChar` |
| `80821d6c` | `ResampleInk` | 240 |  | `Ink2engData`, `CustomSimplyLine`, `SizeNormalize` | `pair_g_from_s_1_resampled`, `pair_q_from_y_1`, `confirm_resampledBrackets`, `pair_B_from_D_1`, `pair_J_from_y_1` +1 |
| `80821e5c` | `GetMinMaxValue` | 224 |  | — | `isGestureUser1`, `GetTopTwoStrokeIdx`, `pair_g_from_s_1_resampled`, `pair_D_from_P_1`, `pair_colon_from_emark` +3 |
| `80821f3c` | `GetMinMaxValue4OneStroke` | 200 |  | — | `pair_halfcircle_from_circle`, `pair_y_from_s_4`, `pair_q_from_g_1`, `pair_r_from_v_1`, `confirm_resampledBrackets` +20 |
| `80822004` | `GetMinMaxValue4OneStroke2` | 248 |  | — | `pair_1_from_9_1`, `pair_a_from_q` |
| `808220fc` | `InCands` | 72 | Dati: `_ucMinModels` | — | `PairRec4GeneralEngLowUpper`, `PairRec4GeneralEngUpper`, `PairRec4FigureGesture`, `PairRec4SymFigureGesture`, `PairRec4NumFigureGesture` +2 |
| `80822144` | `dioGetXDist` | 88 |  | — | `pair_L_from_C_1`, `pair_1_from_RoundBracket` |
| `8082219c` | `dioGetXDist16` | 88 |  | — | `dioGetVariance`, `pair_g_from_s_1_resampled`, `confirm_resampledBrackets`, `pair_J_from_y_1` |
| `808221f4` | `dioGetYDist` | 88 |  | — | `pair_L_from_C_1`, `GetPtLineDist`, `GetPeakIdxSlope` |
| `8082224c` | `dioGetYDist16` | 88 |  | — | `pair_g_from_s_1_resampled`, `pair_J_from_y_1` |
| `808222a4` | `dioGetFilteredPoint` | 324 |  | — | — |
| `808223e8` | `dioGetMaxCurvePointB` | 568 |  | `newGetPointDistB` | — |
| `80822620` | `dioGetMaxCurvePoint` | 560 |  | `newGetPointDist` | — |
| `80822850` | `dioGetXDistSlope` | 76 |  | — | `dioGetVariance`, `confirm_resampledBrackets`, `confirm_symbol_slash`, `pair_colon_from_semicolon` |
| `8082289c` | `dioGetYDistSlope` | 76 |  | — | — |
| `808228e8` | `dioRecClockwise` | 96 |  | — | `pair_g_from_s_1_resampled`, `pair_1_from_6_2`, `IsCircularTrack`, `confirm_number_2`, `pair_0_from_8_2` |
| `80822948` | `dioRecClockwiseB` | 96 |  | — | `dioIsCrossing`, `pair_c_from_a_1`, `pair_3_from_1`, `IsCircularTrackB`, `pair_invquestion_from_semicolon` |
| `808229a8` | `dioIsInSection` | 124 |  | — | `dioIsCrossing` |
| `80822a24` | `dioIsCrossing` | 444 |  | `dioRecClockwiseB`, `dioIsInSection` | — |
| `80822be0` | `GetTopStrokeIdx2` | 160 |  | — | `GetTopStrokeIdx` |
| `80822c80` | `GetTopStrokeIdx` | 36 | Breve; unica chiamata a `GetTopStrokeIdx2`. Dati: `_pcvtData` | `GetTopStrokeIdx2` | — |
| `80822ca4` | `GetBotStrokeIdx` | 168 | Dati: `_pcvtData` | — | — |
| `80822d4c` | `GetTopTwoStrokeIdx` | 396 | Dati: `_pcvtData` | `GetMinMaxValue` | — |
| `80822ed8` | `GetLongStrokeIdx` | 236 | Dati: `_pcvtData` | `newGetPointDistB` | — |
| `80822fc4` | `GetShortStrokeIdx` | 236 | Dati: `_pcvtData` | `newGetPointDistB` | — |
| `808230b0` | `dioGetIntersectPt` | 284 |  | — | `pair_a_from_z_1`, `pair_1_from_9_1`, `pair_a_from_n_1`, `pair_heart_from_circle_2` |
| `808231cc` | `dioRectInRect` | 264 |  | — | `pair_x_from_y_2` |
| `808232d4` | `dioPtInRect` | 84 |  | — | — |
| `80823328` | `dioGetVariance` | 324 |  | `dioGetXDistSlope`, `dioGetXDist16` | — |
| `8082346c` | `pair_i_from_j_1` | 200 |  | — | `PairRec4GeneralEngLower` |
| `80823534` | `pair_x_from_y_2` | 528 | Dati: `_pcvtData` | `newGetTwoPtAngleB`, `dioRectInRect` | `PairRec4GeneralEngLower` |
| `80823744` | `pair_y_from_s_4` | 348 |  | `newGetThreePtAngleB`, `GetMinMaxValue4OneStroke` | `PairRec4GeneralEngLowUpper` |
| `808238a0` | `pair_g_from_s_1_resampled` | 1444 | Dati: `_pcvtData`, `_ucMinModels` | `GetMinMaxValue`, `dioRecClockwise`, `ResampleInk`, `dioGetYDist16`, `newGetPointDist` +2 | `pair_g_from_q_1`, `PairRec4GeneralEngLowUpper`, `PairRec4GeneralEngLower` |
| `80823e44` | `pair_g_from_s_1` | 476 |  | — | — |
| `80824020` | `pair_q_from_g_1` | 128 |  | `GetMinMaxValue4OneStroke`, `newGetThreePtAngleB` | `PairRec4GeneralEngLower` |
| `808240a0` | `confirm_y_resampled` | 228 | Dati: `_ucMinModels`, `dioInk` | — | `pair_q_from_y_1`, `PairRec4GeneralEngLower` |
| `80824184` | `confirm_y` | 148 |  | — | — |
| `80824218` | `pair_q_from_y_1` | 508 | Dati: `_pcvtData`, `_ucMinModels` | `confirm_y_resampled`, `ResampleInk` | `PairRec4GeneralEngLower` |
| `80824414` | `pair_a_from_u_1` | 360 |  | `GetMaxDistSlope`, `GetPeakIdxSlope` | `pair_u_from_a_1`, `PairRec4GeneralEngLower` |
| `8082457c` | `pair_u_from_a_1` | 28 | Breve; unica chiamata a `pair_a_from_u_1` | `pair_a_from_u_1` | `PairRec4GeneralEngLower` |
| `80824598` | `pair_u_from_o_1` | 420 |  | `GetMaxDistSlope`, `newGetTwoPtAngleB`, `newGetPointDistB` | — |
| `8082473c` | `pair_r_from_v_1` | 120 |  | `GetMinMaxValue4OneStroke` | — |
| `808247b4` | `pair_c_from_a_1` | 412 |  | `GetMaxDistSlope`, `GetPeakIdxSlope`, `GetTwoPtAnglePreciseB`, `GetPtLineDist`, `dioRecClockwiseB` | `PairRec4GeneralEngLower` |
| `80824950` | `pair_h_from_a_5` | 128 |  | `newGetThreePtAngleB` | `PairRec4GeneralEngLower` |
| `808249d0` | `confirm_resampledBrackets` | 1856 |  | `GetMinMaxValue4OneStroke`, `ResampleInk`, `dioGetXDistSlope`, `dioGetXDist16`, `newGetThreePtAngleB` | `PairRec4GeneralSpec` |
| `80825110` | `pair_a_from_d_1` | 184 |  | — | `PairRec4GeneralEngLower` |
| `808251c8` | `pair_e_from_l` | 112 |  | — | `PairRec4GeneralEngLower` |
| `80825238` | `confirm_q` | 88 | Dati: `_ucMinModels` | — | `PairRec4GeneralEngLower` |
| `80825290` | `pair_v_from_r_1` | 524 |  | `GetMinMaxValue4OneStroke`, `newGetTwoPtAngleB` | `PairRec4GeneralEngLower` |
| `8082549c` | `pair_p_from_r_1` | 40 |  | — | `PairRec4GeneralEngLower` |
| `808254c4` | `pair_p_from_n_1` | 40 |  | — | `PairRec4GeneralEngLower` |
| `808254ec` | `pair_f_from_t_1` | 176 |  | — | `PairRec4GeneralEngLower` |
| `8082559c` | `pair_5_from_t` | 128 |  | — | `AlnumPairWiseRecognition` |
| `8082561c` | `pair_t_from_z_1` | 188 |  | — | `PairRec4GeneralEngLower` |
| `808256d8` | `pair_f_from_z_1` | 104 |  | — | `PairRec4GeneralEngLower` |
| `80825740` | `pair_a_from_z_1` | 632 |  | `FindStartHookByAng`, `GetMaxDistSlope`, `GetPeakIdxSlope`, `GetTwoPtAnglePreciseB`, `dioGetIntersectPt` +1 | `PairRec4GeneralEngLower` |
| `808259b8` | `pair_h_from_k_1` | 176 |  | — | `PairRec4GeneralEngLower` |
| `80825a68` | `pair_k_from_n_5` | 372 | Dati: `_ucMinModels` | `__floatsidf`, `__gtdf2` | `PairRec4GeneralEngLower` |
| `80825bdc` | `pair_k_from_h_6` | 160 | Dati: `_ucMinModels` | — | `PairRec4GeneralEngLower` |
| `80825c7c` | `pair_m_from_n_6` | 84 |  | — | `PairRec4GeneralEngLower` |
| `80825cd0` | `pair_n_from_h_2` | 80 |  | — | `PairRec4GeneralEngLower` |
| `80825d20` | `pair_b_from_h_1` | 188 |  | `GetMinMaxValue4OneStroke` | `PairRec4GeneralEngLower` |
| `80825ddc` | `pair_K_from_R_1` | 364 |  | — | `PairRec4GeneralEngUpper` |
| `80825f48` | `pair_r_from_h_1` | 148 |  | — | `pair_r_from_n_1`, `PairRec4GeneralEngLower` |
| `80825fdc` | `pair_r_from_n_1` | 44 | Breve; unica chiamata a `pair_r_from_h_1` | `pair_r_from_h_1` | `PairRec4GeneralEngLower` |
| `80826008` | `pair_R_from_n_1` | 516 |  | `GetMaxDistSlope`, `GetTwoPtAnglePreciseB`, `GetPeakIdxSlope` | `pair_u_from_n_1` |
| `8082620c` | `pair_R_from_n_2` | 364 |  | `GetMinMaxValue4OneStroke`, `GetMaxDistSlope`, `GetTwoPtAnglePreciseB`, `GetPeakIdxSlope` | — |
| `80826378` | `pair_0_from_6_1` | 80 |  | — | `PairRec4GeneralNum` |
| `808263c8` | `pair_1_from_6_2` | 412 |  | `IsStraightLineY`, `dioRecClockwise` | `PairRec4GeneralNum` |
| `80826564` | `pair_37_from_5_1` | 64 |  | — | `PairRec4GeneralNum` |
| `808265a4` | `pair_37_from_5_2` | 84 |  | — | `PairRec4GeneralNum` |
| `808265f8` | `pair_9_from_5_2` | 232 |  | `GetMinMaxValue4OneStroke` | `PairRec4GeneralNum` |
| `808266e0` | `pair__from_1_1` | 128 | Dati: `_ucMinModels` | — | — |
| `80826760` | `GetMinX4ManyPtsB` | 140 |  | — | `pair_3_from_1`, `pair_1_from_7_4` |
| `808267ec` | `GetMaxX4ManyPts` | 132 |  | — | `pair_3_from_1` |
| `80826870` | `pair_3_from_1` | 824 |  | `GetMinMaxValue4OneStroke`, `GetMinX4ManyPtsB`, `GetMaxX4ManyPts`, `newGetThreePtAngleB`, `dioRecClockwiseB` | `PairRec4GeneralNum` |
| `80826ba8` | `pair_9_from_7_1` | 584 |  | `newGetThreePtAngleB` | `PairRec4GeneralNum` |
| `80826df0` | `GetMinAngle4ManyPtsB` | 312 |  | `newGetThreePtAngleB` | `pair_3_from_7_2`, `pair_1_from_7_4`, `pair_RP_ANGQUOT_CW_from_QUESTION_1` |
| `80826f28` | `pair_3_from_7_2` | 504 |  | `GetMinMaxValue4OneStroke`, `GetMinAngle4ManyPtsB`, `newGetTwoPtAngleB` | `PairRec4GeneralNum` |
| `80827120` | `GetMinAngle4ManyPts` | 312 |  | `newGetThreePtAngle` | — |
| `80827258` | `GetMinX4ManyPts` | 140 |  | — | — |
| `808272e4` | `GetMinY4ManyPts` | 140 |  | — | — |
| `80827370` | `GetMaxY4ManyPts` | 132 |  | — | — |
| `808273f4` | `pair_1_from_7_4` | 652 |  | `GetMinAngle4ManyPtsB`, `GetMinX4ManyPtsB`, `newGetTwoPtAngleB` | `pair_1_from_7_10`, `PairRec4GeneralNum` |
| `80827680` | `pair_1_from_7_10` | 252 |  | `newGetTwoPtAngleB`, `pair_1_from_7_4` | `PairRec4GeneralNum` |
| `8082777c` | `pair_1_from_7_8` | 676 |  | `newGetTwoPtAngleB`, `newGetThreePtAngleB` | `PairRec4GeneralNum` |
| `80827a20` | `GetQuadrantInfo` | 52 |  | — | `IsCircularTrackB`, `IsCircularTrack` |
| `80827a54` | `IsCircularTrackB` | 1024 |  | `newGetTwoPtAngleB`, `GetQuadrantInfo`, `dioRecClockwiseB`, `newGetThreePtAngleB` | `pair_1_from_9_1` |
| `80827e54` | `pair_1_from_9_1` | 540 |  | `GetMinMaxValue4OneStroke2`, `dioGetIntersectPt`, `IsCircularTrackB` | `PairRec4GeneralNum` |
| `80828070` | `IsCircularTrack` | 1024 |  | `newGetTwoPtAngle`, `GetQuadrantInfo`, `dioRecClockwise`, `newGetThreePtAngle` | — |
| `80828470` | `confirm_numeric_8` | 196 |  | — | `PairRec4GeneralNum`, `PairRec4FigureGesture` |
| `80828534` | `confirm_number_2` | 96 |  | `dioRecClockwise` | `PairRec4GeneralNum` |
| `80828594` | `pair_0_from_8_2` | 512 |  | `GetMinMaxValue4OneStroke`, `dioRecClockwise` | `PairRec4GeneralNum`, `PairRec4FigureGesture` |
| `80828794` | `pair_0_from_8_4` | 220 |  | `GetMinMaxValue4OneStroke` | `PairRec4GeneralNum` |
| `80828870` | `pair_a_from_n_1` | 708 |  | `GetMaxDistSlope`, `dioGetIntersectPt` | `pair_u_from_n_1`, `PairRec4GeneralEngLower` |
| `80828b34` | `pair_u_from_n_1` | 108 | Dati: `_nRecogMode` | `pair_a_from_n_1`, `pair_R_from_n_1` | `PairRec4GeneralEngLower` |
| `80828ba0` | `pair_h_from_n_2` | 80 |  | — | `PairRec4GeneralEngLower` |
| `80828bf0` | `pair_g_from_f_1` | 240 |  | `GetMinMaxValue4OneStroke`, `newGetTwoPtAngleB` | `PairRec4GeneralEngLower` |
| `80828ce0` | `pair_g_from_q_1` | 472 |  | `GetMinMaxValue4OneStroke`, `newGetTwoPtAngleB`, `pair_g_from_s_1_resampled` | `PairRec4GeneralEngLower` |
| `80828eb8` | `pair_D_from_P_1` | 208 |  | `GetMinMaxValue` | `PairRec4GeneralEngUpper` |
| `80828f88` | `pair_b_from_D_1` | 268 |  | — | `pair_B_from_D_1` |
| `80829094` | `pair_p_from_D_1` | 176 |  | — | `PairRec4GeneralEngUpper` |
| `80829144` | `confirm_circle_D` | 844 |  | `GetMinMaxValue4OneStroke`, `GetTwoPtAnglePreciseB`, `GetPtLineDist`, `newGetThreePtAngleB` | `PairRec4GeneralEngUpper` |
| `80829490` | `confirmBbDp` | 484 | Dati: `_ucMinModels` | — | — |
| `80829674` | `pair_a_from_q` | 440 |  | `GetMinMaxValue4OneStroke2` | `PairRec4GeneralEngLower` |
| `8082982c` | `pair_h_from_k` | 384 | Dati: `_ucMinModels` | — | `PairRec4GeneralEngLowUpper`, `PairRec4GeneralEngLower` |
| `808299ac` | `pair_k_from_h` | 464 | Dati: `_ucMinModels` | — | `AlnumPairWiseRecognition` |
| `80829b7c` | `pairU_s_from_E_1` | 48 |  | — | `pairU_C_from_E_1` |
| `80829bac` | `pairU_q_from_E_1` | 320 |  | — | `PairRec4GeneralEngUpper` |
| `80829cec` | `pairU_C_from_E_1` | 208 |  | `pairU_s_from_E_1` | `PairRec4GeneralEngUpper` |
| `80829dbc` | `pair_B_from_D_1` | 1204 | Dati: `_pcvtData`, `_nRecogMode` | `ResampleInk`, `pair_b_from_D_1`, `newGetTwoPtAngleB` | `PairRec4GeneralEngUpper` |
| `8082a270` | `pair_E_from_F_1` | 172 |  | — | `PairRec4GeneralEngUpper` |
| `8082a31c` | `pair_A_from_H_1` | 124 |  | — | `PairRec4GeneralEngUpper` |
| `8082a398` | `pair_H_from_M_1` | 68 |  | `GetMinMaxValue4OneStroke` | `PairRec4GeneralEngUpper` |
| `8082a3dc` | `pair_B_from_R_2` | 208 |  | `GetTwoPtAnglePreciseB` | `PairRec4GeneralEngUpper` |
| `8082a4ac` | `pair_H_from_R_3` | 24 |  | — | `PairRec4GeneralEngUpper` |
| `8082a4c4` | `pair_T_from_J_1` | 300 |  | `newGetThreePtAngleB` | `PairRec4GeneralEngUpper` |
| `8082a5f0` | `pair_Y_from_J_2` | 168 |  | `newGetTwoPtAngleB` | `PairRec4GeneralEngUpper` |
| `8082a698` | `pair_T_from_J_2` | 176 |  | `newGetThreePtAngleB` | `PairRec4GeneralEngUpper` |
| `8082a748` | `pair_J_from_S_1` | 88 |  | — | `PairRec4GeneralEngUpper` |
| `8082a7a0` | `pair_L_from_C_1` | 736 |  | `GetMinMaxValue4OneStroke`, `FindStartHookByAng`, `dioGetXDist`, `FindEndHookByAng`, `dioGetYDist` | `PairRec4GeneralEngLowUpper`, `PairRec4GeneralEngUpper` |
| `8082aa80` | `pair_N_from_A_1` | 404 | Dati: `_ucMinModels` | — | `PairRec4GeneralEngUpper` |
| `8082ac14` | `pair_R_from_K_1` | 32 |  | — | `PairRec4GeneralEngUpper` |
| `8082ac34` | `pair_W_from_N_1` | 364 |  | — | `PairRec4GeneralEngUpper` |
| `8082ada0` | `pair_U_from_V_1` | 356 |  | `GetMinMaxValue4OneStroke` | `PairRec4GeneralEngLowUpper`, `PairRec4GeneralEngUpper` |
| `8082af04` | `pair_v_from_u` | 384 | Dati: `_ucMinModels` | `GetMinMaxValue4OneStroke` | — |
| `8082b084` | `pair_U_from_W_1` | 168 |  | — | `PairRec4GeneralEngUpper` |
| `8082b12c` | `pair_J_from_y_1` | 540 | Dati: `_pcvtData`, `_ucMinModels` | `dioGetXDist16`, `dioGetYDist16`, `ResampleInk` | `PairRec4GeneralEngLowUpper` |
| `8082b348` | `confirmVX` | 64 | Dati: `_ucMinModels` | — | `AlnumPairWiseRecognition` |
| `8082b388` | `confirm_symbol_slash` | 184 | Dati: `_ucMinModels` | `IsStraightLineY`, `IsStraightLineX`, `dioGetXDistSlope` | `PairRec4GeneralSpec` |
| `8082b440` | `confirm_symbol_sharp` | 952 |  | — | `PairRec4GeneralSpec` |
| `8082b7f8` | `confirm_symbol_emark` | 544 | Dati: `_ucMinModels` | — | — |
| `8082ba18` | `confirm_symbol_question` | 504 |  | — | `PairRec4GeneralSpec` |
| `8082bc10` | `pair_colon_from_emark` | 156 | Dati: `_ucMinModels` | `GetMinMaxValue` | `PairRec4GeneralSpec` |
| `8082bcac` | `pair_semicolon_from_colon` | 276 | Dati: `_ucMinModels` | `GetMinMaxValue`, `IsStraightLineY` | `PairRec4GeneralSpec` |
| `8082bdc0` | `pair_semicolor_from_a1` | 52 | Dati: `_ucMinModels` | `IsStraightLineY` | — |
| `8082bdf4` | `pair_colon_from_semicolon` | 296 |  | `GetMinMaxValue`, `dioGetXDistSlope`, `IsStraightLineY` | `PairRec4GeneralSpec` |
| `8082bf1c` | `pair_invquestion_from_semicolon` | 56 |  | `dioRecClockwiseB` | — |
| `8082bf54` | `confirm_symbol_star` | 480 |  | `__floatsidf`, `__muldf3`, `__gedf2` | — |
| `8082c134` | `pair_comma_from_confused_char` | 228 | Dati: `_ucMinModels` | `__floatsidf`, `__ledf2` | `PairRec4GeneralSpec` |
| `8082c218` | `pair_1_from_RoundBracket` | 368 | Dati: `_nRecogMode`, `_ucMinModels` | `dioGetXDist` | `PairRec4GeneralNumSym` |
| `8082c388` | `pair_SquareLB_from_LoundLB` | 660 |  | `GetMinMaxValue4OneStroke`, `newGetTwoPtAngleB`, `newGetThreePtAngleB` | — |
| `8082c61c` | `pair_SquareLB_from_c` | 684 | Dati: `_ucMinModels` | `GetMinMaxValue4OneStroke`, `newGetTwoPtAngleB`, `newGetThreePtAngleB` | `AlnumPairWiseRecognition` |
| `8082c8c8` | `LoundRB_from_CenterRB` | 296 | Dati: `_ucMinModels` | — | — |
| `8082c9f0` | `LoundLB_from_CenterLB` | 296 | Dati: `_ucMinModels` | — | — |
| `8082cb18` | `pair_c_C_LoundLB` | 176 | Dati: `_ucMinModels` | — | — |
| `8082cbc8` | `EPAIR_GetMiddlePoint` | 276 |  | — | `pair_smallB_from_LoundLB` |
| `8082ccdc` | `pair_smallB_from_LoundLB` | 324 |  | `newGetThreePtAngleB`, `EPAIR_GetMiddlePoint` | — |
| `8082ce20` | `pair_c_C_smallLB` | 464 | Dati: `_ucMinModels` | — | `AlnumPairWiseRecognition` |
| `8082cff0` | `pair_D_from_n_1` | 104 |  | — | `PairRec4GeneralEngLowUpper` |
| `8082d058` | `pair_n_from_D` | 112 |  | — | `PairRec4GeneralEngLowUpper` |
| `8082d0c8` | `pair_p_from_B_1` | 92 |  | — | — |
| `8082d124` | `pair_M_from_n_1` | 172 |  | — | `PairRec4GeneralEngLowUpper` |
| `8082d1d0` | `pair_L_from_h_1` | 228 |  | — | `PairRec4GeneralEngLowUpper` |
| `8082d2b4` | `pair_e_from_L` | 632 |  | — | `PairRec4GeneralEngLowUpper` |
| `8082d52c` | `pair_w_from_u_1` | 276 |  | — | `PairRec4GeneralEngLowUpper` |
| `8082d640` | `confirm_MW4` | 148 |  | `GetMinMaxValue`, `IsStraightLineY` | `PairRec4GeneralEngLowUpper` |
| `8082d6d4` | `PairRec4GeneralEngLowUpper` | 976 | Dati: `_ucMinModels`, `_unMinDist`, `_cModelInfo` +1 | `confirm_MW4`, `InCands`, `pair_y_from_s_4`, `pair_n_from_D`, `pair_J_from_y_1` +9 | `AlnumPairWiseRecognition` |
| `8082daa4` | `PairRec4GeneralEngUpper` | 1388 | Dati: `_ucMinModels`, `_nRecogMode`, `_bUnistroke` +1 | `pair_A_from_H_1`, `pair_E_from_F_1`, `pairU_q_from_E_1`, `InCands`, `confirm_circle_D` +18 | `AlnumPairWiseRecognition` |
| `8082e010` | `PairRec4GeneralEngLower` | 2072 | Dati: `_ucMinModels`, `_unMinDist`, `_pcvtData` +1 | `pair_g_from_s_1_resampled`, `confirm_q`, `pair_p_from_r_1`, `pair_a_from_q`, `pair_g_from_f_1` +31 | `AlnumPairWiseRecognition` |
| `8082e828` | `PairRec4GeneralNum` | 1020 | Dati: `_ucMinModels`, `_unMinDist` | `pair_0_from_8_2`, `pair_1_from_9_1`, `confirm_number_2`, `pair_3_from_1`, `pair_9_from_5_2` +11 | `AlnumPairWiseRecognition` |
| `8082ec24` | `PairRec4GeneralNumSym` | 156 | Dati: `_ucMinModels` | `pair_1_from_RoundBracket` | `AlnumPairWiseRecognition` |
| `8082ecc0` | `PairRec4GeneralSpec` | 1112 | Dati: `_ucMinModels`, `_unMinDist`, `_pcvtData` +2 | `pair_comma_from_confused_char`, `confirm_resampledBrackets`, `IsStraightLineX`, `pair_colon_from_emark`, `pair_semicolon_from_colon` +4 | `AlnumPairWiseRecognition` |
| `8082f118` | `GetTangentCnt` | 232 |  | `newGetThreePtAngleB` | `pair_circle_from_triangle_1`, `pair_Rect_from_Circle_3` |
| `8082f200` | `GetLinkedTangentCnt` | 288 |  | `newGetThreePtAngleB` | `pair_Rect_from_Circle_3`, `pair_RP_ANGQUOT_CW_from_QUESTION_1` |
| `8082f320` | `GetMinAngle` | 236 |  | `newGetThreePtAngleB` | `pair_Rect_from_Circle_3` |
| `8082f40c` | `pair_circle_from_triangle_1` | 480 |  | `newGetThreePtAngleB`, `GetTangentCnt` | `PairRec4FigureGesture` |
| `8082f5ec` | `pair_Rect_from_Circle_3` | 136 |  | `GetTangentCnt`, `GetLinkedTangentCnt`, `GetMinAngle` | `PairRec4FigureGesture`, `PairRec4NumFigureGesture` |
| `8082f674` | `pair_heart_confirm` | 152 |  | `GetMinMaxValue4OneStroke` | `PairRec4FigureGesture` |
| `8082f70c` | `pair_heart_from_circle_2` | 396 |  | `GetMinMaxValue4OneStroke`, `dioGetIntersectPt` | `PairRec4FigureGesture` |
| `8082f898` | `IsCircleRate` | 100 |  | `GetMinMaxValue4OneStroke` | `PairRec4FigureGesture` |
| `8082f8fc` | `GetMinMaxXYIndex` | 184 |  | — | `GetMaxCurvature` |
| `8082f9b4` | `GetMaxCurvature` | 332 |  | `GetMinMaxXYIndex` | `pair_circle_from_smallB_1` |
| `8082fb00` | `pair_circle_from_smallB_1` | 384 |  | `GetMaxCurvature`, `newGetThreePtAngleB` | `GestureConfirm`, `PairRec4FigureGesture`, `PairRec4SymFigureGesture`, `PairRec4EngFigureGesture` |
| `8082fc80` | `PairRec4FigureGesture` | 1616 | Dati: `_ucMinModels`, `_unMinDist` | `pair_Rect_from_Circle_3`, `pair_heart_from_circle_2`, `InCands`, `IsCircleRate`, `IsStraightLineX` +7 | `AlnumPairWiseRecognition` |
| `808302d0` | `PairRec4SymFigureGesture` | 204 | Dati: `_ucMinModels` | `pair_circle_from_smallB_1`, `InCands` | `AlnumPairWiseRecognition` |
| `8083039c` | `PairRec4NumFigureGesture` | 312 | Dati: `_ucMinModels` | `pair_Rect_from_Circle_3`, `InCands` | `AlnumPairWiseRecognition` |
| `808304d4` | `PairRec4EngFigureGesture` | 148 | Dati: `_ucMinModels` | `pair_circle_from_smallB_1`, `InCands` | `AlnumPairWiseRecognition` |
| `80830568` | `AlnumPairWiseRecognition` | 1284 | Dati: `_pcvtData`, `_nRecogMode`, `_ucMinModels` +3 | `PairRec4GeneralEngLowUpper`, `pair_c_C_smallLB`, `IsStraightLineX`, `pair_5_from_t`, `confirmVX` +11 | `PairWiseRecognizer` |
| `80830a6c` | `DegToTblIdx` | 164 |  | — | `DegToSlope`, `GetPtLineDist`, `GetMaxDistSlope`, `GetPeakIdxSlope` |
| `80830b10` | `DegToSlope` | 140 | Dati: `_nTanValue` | `DegToTblIdx` | `GetPtLineDist`, `GetMaxDistSlope`, `GetPeakIdxSlope` |
| `80830b9c` | `GetTanAngPrecise` | 68 | Dati: `_nTanValue` | — | `GetTwoPtAnglePreciseB` |
| `80830be0` | `GetTwoPtAnglePreciseB` | 436 |  | `GetTanAngPrecise` | `pair_c_from_a_1`, `pair_a_from_z_1`, `pair_R_from_n_1`, `pair_R_from_n_2`, `confirm_circle_D` +1 |
| `80830d94` | `GetPtLineDist` | 280 | Dati: `_nCosValue` | `DegToSlope`, `dioGetYDist`, `DegToTblIdx` | `pair_c_from_a_1`, `confirm_circle_D` |
| `80830eac` | `GetMaxDistSlope` | 556 | Dati: `_nCosValue` | `DegToSlope`, `DegToTblIdx` | `pair_a_from_u_1`, `pair_u_from_o_1`, `pair_c_from_a_1`, `pair_a_from_z_1`, `pair_R_from_n_1` +2 |
| `808310d8` | `GetPeakIdxSlope` | 668 | Dati: `_nCosValue` | `DegToSlope`, `dioGetYDist`, `DegToTblIdx` | `pair_a_from_u_1`, `pair_c_from_a_1`, `pair_a_from_z_1`, `pair_R_from_n_1`, `pair_R_from_n_2` |
| `80831374` | `newGetTanAng` | 80 | Dati: `_nTan` | — | `newGetTwoPtAngleB`, `newGetPointDistB`, `newGetTwoPtAngle`, `newGetPointDist` |
| `808313c4` | `newCopyPoint` | 20 |  | — | `newSimplyLine`, `CustomSimplyLine` |
| `808313d8` | `newGetTwoPtAngleB` | 248 |  | `newGetTanAng` | `pair_x_from_y_2`, `pair_u_from_o_1`, `pair_v_from_r_1`, `pair_3_from_7_2`, `pair_1_from_7_4` +13 |
| `808314d0` | `newGetThreePtAngleB` | 256 |  | `newGetTwoPtAngleB` | `IsRightAng`, `pair_y_from_s_4`, `pair_q_from_g_1`, `pair_h_from_a_5`, `confirm_resampledBrackets` +18 |
| `808315d0` | `FindEndHookByAng` | 240 |  | `newGetThreePtAngleB` | `pair_L_from_C_1` |
| `808316c0` | `FindStartHookByAng` | 244 |  | `newGetThreePtAngleB` | `pair_a_from_z_1`, `pair_L_from_C_1` |
| `808317b4` | `newGetPointDistB` | 308 | Dati: `_cCos` | `newGetTanAng` | `dioGetMaxCurvePointB`, `GetLongStrokeIdx`, `GetShortStrokeIdx`, `pair_u_from_o_1`, `pair_a_from_z_1` |
| `808318e8` | `newGetTwoPtAngle` | 248 |  | `newGetTanAng` | `GetDirS2E`, `IsCircularTrack`, `newGetThreePtAngle` |
| `808319e0` | `newGetThreePtAngle` | 256 |  | `newGetTwoPtAngle` | `pair_g_from_s_1_resampled`, `GetMinAngle4ManyPts`, `IsCircularTrack`, `newGetMaxAngle` |
| `80831ae0` | `newGetPointDist` | 336 | Dati: `_cCos` | `newGetTanAng` | `GetIndexOfAdjStrokes`, `dioGetMaxCurvePoint`, `pair_g_from_s_1_resampled`, `newGetMaxAngle`, `newFindInnerPoint` +2 |
| `80831c30` | `newGetMaxAngle` | 304 |  | `newGetPointDist`, `newGetThreePtAngle` | `newSimplyLine`, `CustomSimplyLine` |
| `80831d60` | `newFindInnerPoint` | 220 |  | `newGetPointDist` | `newSimplyLine`, `CustomSimplyLine` |
| `80831e3c` | `newSimplyLine` | 1404 | Dati: `_unSumDist`, `_ptNew`, `delete_image` +2 | `newGetPointDist`, `newCopyPoint`, `newFindInnerPoint`, `newGetMaxAngle` | `newPreprocessing` |
| `808323b8` | `newSetDataBound` | 636 |  | — | — |
| `80832634` | `newPreprocessing` | 32 | Breve; unica chiamata a `newSimplyLine` | `newSimplyLine` | `GetFeature` |
| `80832654` | `Ink2InkC` | 168 |  | `memcpy` | `CHAR_InitVar` |
| `808326fc` | `CustomSimplyLine` | 1360 | Dati: `_unSumDist`, `delete_image`, `_unPtDist` | `newGetPointDist`, `newCopyPoint`, `newFindInnerPoint`, `newGetMaxAngle` | `ResampleInk` |
| `80832c4c` | `pair_RP_ANGQUOT_CW_from_QUESTION_1` | 208 |  | `newGetTwoPtAngleB`, `GetMinAngle4ManyPtsB`, `GetLinkedTangentCnt` | `GesExPairWiseRecognition` |
| `80832d1c` | `GetDirCnt4ManyPts` | 432 |  | `newGetTwoPtAngleB` | `pair_ALPHA_S_from_LP_ANGQUOT_CCW_1`, `pair_ALPHA_Z_from_LP_ANGQUOT_CCW_2` |
| `80832ecc` | `pair_ALPHA_S_from_LP_ANGQUOT_CCW_1` | 88 |  | `GetDirCnt4ManyPts` | `GesExPairWiseRecognition` |
| `80832f24` | `pair_ALPHA_Z_from_LP_ANGQUOT_CCW_2` | 88 |  | `GetDirCnt4ManyPts` | `GesExPairWiseRecognition` |
| `80832f7c` | `pair_ALPHA_Z_from_QUESTION_2` | 60 |  | `newGetTwoPtAngleB` | `GesExPairWiseRecognition` |
| `80832fb8` | `GesExPairWiseRecognition` | 564 | Dati: `_cModelInfo`, `_ucMinModels`, `_unMinDist` | `pair_ALPHA_Z_from_LP_ANGQUOT_CCW_2`, `pair_ALPHA_S_from_LP_ANGQUOT_CCW_1`, `pair_ALPHA_Z_from_QUESTION_2`, `pair_RP_ANGQUOT_CW_from_QUESTION_1`, `InCands` | `PairWiseRecognizer` |
