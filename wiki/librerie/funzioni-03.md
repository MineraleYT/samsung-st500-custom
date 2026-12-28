# Librerie generiche: funzioni, parte 3 di 6

[Inizio](../README.md) · [Librerie generiche](README.md) · [precedente](funzioni-02.md) · [successiva](funzioni-04.md)

## Libreria C

69 funzioni, da `80808358` a `8080efe4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80808358` | `atexit` | 184 | Dati: `exfun_mx`, `_libc_data` | `pthread_mutex_lock`, `malloc`, `pthread_mutex_unlock` | — |
| `80808410` | `exit` | 148 | Dati: `exfun_mx`, `_libc_data` | `pthread_mutex_lock`, `pthread_mutex_unlock`, `_exit` | `build_table`, `z_error`, `yy_fatal_error`, `QCMain` |
| `808084a4` | `tolower` | 32 | Dati: `_ctype` | — | `StringConvert` |
| `808084c4` | `toupper` | 32 | Dati: `_ctype` | — | `DirectFsDirectoryChange`, `stristart`, `h264z_common_init`, `mpeg4z_common_init`, `mpeg1z_common_init` +3 |
| `808084e4` | `isalnum` | 24 | Dati: `_ctype` | — | — |
| `808084fc` | `isalpha` | 24 | Dati: `_ctype` | — | — |
| `80808514` | `isascii` | 8 |  | — | — |
| `8080851c` | `iscntrl` | 24 | Dati: `_ctype` | — | — |
| `80808534` | `isdigit` | 24 | Dati: `_ctype` | — | — |
| `8080854c` | `isgraph` | 24 | Dati: `_ctype` | — | — |
| `80808564` | `islower` | 24 | Dati: `_ctype` | — | — |
| `8080857c` | `isprint` | 24 | Dati: `_ctype` | — | — |
| `80808594` | `ispunct` | 24 | Dati: `_ctype` | — | — |
| `808085ac` | `isspace` | 24 | Dati: `_ctype` | — | — |
| `808085c4` | `isupper` | 24 | Dati: `_ctype` | — | — |
| `808085dc` | `isxdigit` | 24 | Dati: `_ctype` | — | — |
| `808085f4` | `toascii` | 8 |  | — | — |
| `808085fc` | `_tolower` | 8 |  | — | — |
| `80808604` | `_toupper` | 8 |  | — | — |
| `8080860c` | `insertion_sort` | 248 | Chiama tramite puntatore | — | `quick_sort`, `qsort` |
| `80808704` | `quick_sort` | 1068 | Chiama tramite puntatore | `insertion_sort` | `qsort` |
| `80808b30` | `qsort` | 64 |  | `quick_sort`, `insertion_sort` | `DateSort`, `CaptureDphcCreate` |
| `80808b70` | `strtol` | 496 | Dati: `_ctype`, `errno` | — | `OIS_Download`, `Adj_Af_Zoom`, `Adj_Af_Etc`, `Adj_Af_Af`, `Adj_Af_Focus` +47 |
| `80808d60` | `strtoul` | 476 | Dati: `_ctype`, `errno` | — | `url_split`, `MonitorCacheTest` |
| `80808f3c` | `__assfail` | 48 | Dati: `_libc_data` | `vfprintf`, `abort` | `Create`, `Realloc`, `DcuClientSet`, `DcuClientGetStatus`, `DcuClientWaitComplete` +114 |
| `80808f70` | `_fflush` | 208 |  | `_flspbuf`, `lseek` | `fflush`, `_flsobuf`, `_flslbuf` |
| `80809040` | `fflush` | 148 | Dati: `errno` | `_fwalk`, `flockfile`, `funlockfile`, `_fflush` | `vfprintf`, `fclose`, `PowerInitCfg`, `_M_FiTxnPrintA`, `TautologyThread` +6 |
| `808090d4` | `_flsobuf` | 96 |  | `ftrylockfile`, `_fflush`, `funlockfile` | via puntatore: `fflush` |
| `80809134` | `_flslbuf` | 80 |  | `ftrylockfile`, `_fflush`, `funlockfile` | via puntatore: `fread` |
| `80809184` | `fgets` | 304 | Dati: `errno` | `flockfile`, `fflush`, `funlockfile` | `MonitorCommandGet`, `TautologyThread` |
| `808092b4` | `putc_unlocked` | 216 | Dati: `errno` | `fflush`, `_flsbuf` | `fputc` |
| `8080938c` | `fputc` | 80 |  | `flockfile`, `putc_unlocked`, `funlockfile` | `Dump`, `PoolHook`, `CguPrintStatistics`, `CpuCacheLockDump`, `OsDumpTimerTable` +21 |
| `808093dc` | `putc` | 28 | Breve; unica chiamata a `fputc` | `fputc` | — |
| `808093f8` | `putchar` | 32 | Breve; unica chiamata a `fputc`. Dati: `_libc_data` | `fputc` | — |
| `80809418` | `fputs` | 80 |  | `strlen`, `fwrite` | `TimingDumpToOutput`, `Tautology_UART_SendData`, `puts` |
| `80809468` | `puts` | 72 | Dati: `_libc_data` | `fputs`, `fputc` | — |
| `808094b0` | `fseek` | 188 | Dati: `errno` | `flockfile`, `funlockfile`, `fflush`, `lseek` | `rewind` |
| `8080956c` | `fsetpos` | 172 | Dati: `errno` | `flockfile`, `funlockfile`, `fflush`, `lseek` | — |
| `80809618` | `rewind` | 68 |  | `flockfile`, `fseek`, `clearerr`, `funlockfile` | `OsSysBoostPriority`, `MonitorCommandGet` |
| `8080965c` | `to_io` | 232 |  | `memcpy`, `_flspbuf`, `memchr` | `fwrite` |
| `80809744` | `to_fs` | 140 | Dati: `errno` | `write` | `fwrite` |
| `808097d0` | `fwrite` | 772 | Dati: `errno` | `flockfile`, `fflush`, `funlockfile`, `_o_init`, `_flsbuf` +3 | `LCD_Backlight_Duty_Set`, `SensorSetEvent`, `PoolInfoStore`, `PoolInfoDump`, `PoolInfoCheckOverflow` +70 |
| `80809ad4` | `fscanf` | 36 |  | — | — |
| `80809af8` | `scanf` | 56 | Dati: `_libc_data` | — | `PowerStateParse`, `MonitorFlashFlush2`, `MonitorMsFlushPhysical`, `MonitorExtraFlush`, `MonitorTgDsPhasefine` +10 |
| `80809b30` | `vscanf` | 44 | Dati: `_libc_data` | — | — |
| `80809b5c` | `clearerr` | 64 |  | `flockfile`, `funlockfile` | `OsSysBoostPriority`, `MonitorCommandGet`, `rewind` |
| `80809b9c` | `feof` | 16 |  | — | — |
| `80809bac` | `ferror` | 16 |  | — | — |
| `80809bbc` | `fileno` | 8 |  | — | — |
| `80809bc4` | `getzname` | 96 | Dati: `_ctype` | — | — |
| `80809c24` | `getnum` | 144 | Dati: `_ctype` | — | `getsecs`, `getrule` |
| `80809cb4` | `getsecs` | 220 |  | `getnum` | `getoffset`, `getrule` |
| `80809d90` | `getoffset` | 156 | Dati: `_ctype` | `getsecs` | — |
| `80809e2c` | `getrule` | 308 |  | `getnum`, `getsecs` | — |
| `8080a490` | `localtime` | 92 | Dati: `tm.0`, `_libc_storage_key_localtime.1` | `_libc_private_storage` | `strptime_internal`, `parse_date`, `M_GetTime(MSTDateTime*)`, `GetDateStampFormat`, `mktime` |
| `8080a4ec` | `mktime` | 768 | Dati: `mon_lengths`, `year_lengths`, `_tz_stdoffset` +1 | `localtime`, `memcpy` | `parse_date` |
| `8080a7ec` | `time` | 72 |  | `gettimeofday` | `parse_date`, `FR_Device_Time`, `M_GetTime(MSTDateTime*)` |
| `8080bf68` | `strtod` | 28 |  | — | `png_handle_sCAL`, `calculate_zoom` |
| `8080bf84` | `log10` | 52 |  | `log`, `__muldf3` | `SensorGetMotionVttOffset`, `PCMath::Log10(double)` |
| `8080c858` | `pow` | 968 |  | `__eqdf2`, `__gtdf2`, `__divdf3`, `__muldf3`, `__ltdf2` | `CreatePiecewiseLscLut`, `AeAutoLinearityShutterCapt`, `AeAutoLinearityGainCapt`, `MPA_encode_init`, `decode_init` +7 |
| `8080cc20` | `floor` | 312 |  | `__gedf2`, `__ltdf2`, `__adddf3`, `__subdf3` | `SensorGetMotionVttOffset`, `CA_analyze_distortion_threadfunc(unsign…`, `CA_create_imagetune_block(unsigned char…`, `CA_circular_model_opt(double (*) [2], d…`, `CA_fit_model(CA_ANALYSIS*, int, int, in…` +2 |
| `8080ce84` | `rint` | 264 |  | `__gedf2`, `__adddf3`, `__subdf3` | — |
| `8080cf8c` | `sin` | 1208 |  | `__subdf3`, `__gedf2`, `__ltdf2`, `__muldf3`, `__adddf3` | `CA_elliptic_model_opt(double (*) [2], d…`, `decode_init`, `sdic_Rotate`, `sdic_InvRotate`, `sdic_Rotate_Rect` +4 |
| `8080d444` | `cos` | 1208 |  | `__subdf3`, `__gedf2`, `__ltdf2`, `__muldf3`, `__adddf3` | `CA_elliptic_model_opt(double (*) [2], d…`, `sdic_Rotate`, `sdic_InvRotate`, `sdic_Rotate_Rect`, `sdic_Position_Org2Angle` +3 |
| `8080d8fc` | `tan` | 1336 | Dati: `fmaxx` | `__subdf3`, `__gedf2`, `__muldf3`, `__adddf3`, `__divdf3` +2 | `decode_init`, `PCMath::Tan(double)` |
| `8080e38c` | `sqrt` | 8 | Breve; unica chiamata a `__sqrtdf2` | `__sqrtdf2` | `DrawThickLine`, `StabilizerAnalyzeMotion`, `STW_AE_Scene_SceneDetect`, `CA_elliptic_coeff_err(double (*) [2], d…`, `CA_calc_coeff(double (*) [2], double (*…` +11 |
| `8080e6a4` | `log` | 828 | Dati: `_ucGestureModel` | `__gtdf2`, `__fixdfsi`, `ldexp`, `__gedf2`, `__muldf3` +6 | `AeAutoLinearityShutterCapt`, `AeAutoLinearityGainCapt`, `PCMath::Log(double)`, `log10`, `AacEncOpen` +3 |
| `8080eb24` | `__divdf3` | 1216 |  | — | `DrawThickLine`, `LscCalibSolve`, `LscCalibFindShape`, `LscCalib`, `StabilizerAnalyzeMotion` +58 |
| `8080efe4` | `__muldf3` | 1220 |  | — | `DrawThickLine`, `LscSetParameters`, `LscCalibFindMaxP`, `LSC_function`, `LscCalibSolve` +89 |

## Virgola mobile

23 funzioni, da `8080f4a8` a `80810ce0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8080f4a8` | `__adddf3` | 1284 |  | — | `DrawThickLine`, `LscCalibFindMaxP`, `LSC_function`, `LscCalibSolve`, `LscCalibFindFuncAttrib` +83 |
| `8080f9ac` | `__subdf3` | 12 | Breve; unica chiamata a `__adddf3` | `__adddf3` | `DrawThickLine`, `LscCalibSolve`, `LscCalibFindShape`, `StabilizerAnalyzeMotion`, `StretchBltImage` +46 |
| `8080f9b8` | `__fixdfsi` | 228 |  | — | `DrawThickLine`, `LscSetParameters`, `LscCalibFindShape`, `StabilizerAnalyzeMotion`, `PathLscIpsCalculateParameters` +51 |
| `8080fa9c` | `__fixsfsi` | 148 |  | — | `LscSetParameters`, `LscCalibError`, `PathLscIpsCalculateParameters`, `MPA_encode_init`, `psycho_acoustic_model` +16 |
| `8080fb30` | `__fixunsdfsi` | 124 |  | `__subdf3`, `__fixdfsi` | `LscCalibFindMaxP`, `LSC_function`, `StabilizerAnalyzeMotion`, `SensorGetMotionVttOffset`, `StretchBltImage` +11 |
| `8080fbac` | `__fixunssfsi` | 92 |  | `__subsf3`, `__fixsfsi` | `minOverArrayFloat`, `maxOverArrayFloat`, `sumOverArrayFloat`, `CreatePiecewiseLscLut`, `ui_osd_zoombar_draw_position` +4 |
| `8080fc08` | `__floatsidf` | 172 |  | — | `DrawThickLine`, `LscSetParameters`, `LscCalibFindMaxP`, `LSC_function`, `LscCalibSolve` +76 |
| `8080fcb4` | `__floatsisf` | 392 |  | — | `LscSetParameters`, `LcsCalibComp`, `LscCalibFindFuncAttrib`, `CreatePiecewiseLscLut`, `CreateLscRes` +45 |
| `8080fe3c` | `__fixsfdi` | 276 |  | — | `LscSetParameters`, `LensShadingCalculation` |
| `8080ff50` | `__truncdfsf2` | 320 |  | — | `LscCalibFindFuncAttrib`, `LscCalibFindShape`, `CreatePiecewiseLscLut`, `LscCalib`, `AeClacLSCRatio` +18 |
| `80810090` | `__extendsfdf2` | 208 |  | — | `LscSetParameters`, `LscCalibFindMaxP`, `LscCalibSolve`, `LscCalib`, `PathLscIpsCalculateParameters` +35 |
| `80810160` | `__addsf3` | 736 |  | — | `sumOverArrayFloat`, `LscSetParameters`, `LcsCalibComp`, `LscCalibFindFuncAttrib`, `CreatePiecewiseLscLut` +30 |
| `80810440` | `__subsf3` | 12 | Breve; unica chiamata a `__addsf3` | `__addsf3` | `CreatePiecewiseLscLut`, `IntToFloat`, `AE_ConvLin2Log`, `AE_Log2x100`, `MCFunc_SUB::calculate(MSTValue**, long*)` +14 |
| `8081044c` | `__mulsf3` | 636 |  | — | `LscSetParameters`, `LscCalibFindFuncAttrib`, `LscCalibError`, `CreatePiecewiseLscLut`, `CreateLscRes` +29 |
| `808106c8` | `__divsf3` | 668 |  | — | `LcsCalibComp`, `CreatePiecewiseLscLut`, `CreateLscRes`, `AeAutoLinearityShutterCapt`, `AeAutoLinearityGainCapt` +27 |
| `808109fc` | `__eqdf2` | 104 |  | — | `SensorGetExposureTimeByMotionGrade`, `SensorGetMotionVttOffset`, `vfprintf`, `CA_analyze_distortion_threadfunc(unsign…`, `CA_lin_eq_sol_poly(double (*) [4], doub…` +14 |
| `80810acc` | `__gtdf2` | 104 |  | — | `DrawThickLine`, `StabilizerAnalyzeMotion`, `CA_findpeak(double**, int, int, int, in…`, `CA_circular_model_opt(double (*) [2], d…`, `CA_point_normxcorr2_fixed(unsigned long…` +20 |
| `80810b34` | `__gedf2` | 104 |  | — | `CA_lin_eq_sol_poly(double (*) [4], doub…`, `CA_lin_eq_sol_6(double (*) [6], double*)`, `floor`, `rint`, `sin` +9 |
| `80810b9c` | `__ltdf2` | 104 |  | — | `LscCalibFindMaxP`, `LscCalibSolve`, `LscCalibFindShape`, `SensorGetExposureTimeByMotionGrade`, `vfprintf` +16 |
| `80810c50` | `__gtsf2` | 48 |  | — | `maxOverArrayFloat`, `CreatePiecewiseLscLut`, `AeAdjustLSCRatio`, `FloatToInt`, `AE_ConvLin2Log` +9 |
| `80810c80` | `__gesf2` | 48 |  | — | `LscCalibFindFuncAttrib`, `roundup`, `MCColorExtractor::postProcessingWithGiv…`, `TnsSync`, `InitPsyConfiguration` +1 |
| `80810cb0` | `__ltsf2` | 48 |  | — | `minOverArrayFloat`, `LcsCalibComp`, `CreatePiecewiseLscLut`, `AeAdjustLSCRatio`, `ui_osd_slidebar_step_value` +5 |
| `80810ce0` | `__sqrtdf2` | 588 |  | — | `sqrt` |
