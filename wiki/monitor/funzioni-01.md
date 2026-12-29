# Debug monitor: functions, part 1 of 1

[Home](../README.md) · [Debug monitor](README.md)

## Monitor commands

16 functions, `802edad8` to `802ee1f0`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802edad8` | `MonitorSetCompressionRatio` | 416 | Texts: `%d.%d`, `Changing CR to %d.%d (value = 0x%x)`. Data: `StillCaptureAllocEmulationBuffer` | `sscanf`, `Printf_B`, `AppSetCompressionRatio` | in a table: `sMonitorAlgorithmsList` |
| `802edc78` | `MonitorGetExposure` | 256 | Texts: `Gain`, `%s value for %s is: %d.`, `Capture` +2 | `sscanf`, `AppGetExposure`, `Printf_B` | in a table: `sMonitorAlgorithmsList` |
| `802edd78` | `MonitorSetExposure` | 200 | Texts: `View and Capture exposure set to %d.` | `strtol`, `Printf_B` | `PowerInitCfg` |
| `802ede40` | `MonitorSetWbScalers` | 156 | Texts: `%d%d%d`, `WB scalers set successfully.`, `FAILED to WB scalers.` | `sscanf`, `AppWbSetValues`, `Printf_B` | in a table: `sMonitorAlgorithmsList` |
| `802ededc` | `MonitorGetWbScalers` | 84 | Texts: `WB scalers: %d %d %d` | `AppGetWhiteBalance`, `Printf_B` | in a table: `sMonitorAlgorithmsList` |
| `802edf30` | `MonitorSetAwbMode` | 92 | Texts: `WB mode set to 0x%x.` | `sscanf`, `AppWbSetMode`, `Printf_B` | in a table: `sMonitorAlgorithmsList` |
| `802edf8c` | `MonitorSetAeMode` | 104 | Texts: `AE mode set to 0x%x.` | `sscanf`, `AppSetAeMode`, `AppSetAgcMode`, `Printf_B` | `PowerInitCfg` |
| `802edff4` | `MonitorSetAfGetWindowValues` | 76 | Texts: `AF Window values: %d %d %d` | `AppAfWinGetValues`, `Printf_B` | in a table: `sMonitorAlgorithmsList` |
| `802ee040` | `MonitorSetAfSetWindowDimensions` | 92 | Texts: `%d%d%d%d` | `sscanf`, `AppAfWinSetDimensions` | in a table: `sMonitorAlgorithmsList` |
| `802ee09c` | `MonitorWbCalibrate` | 16 | Data: `bAwbCalibration` | — | in a table: `sMonitorAlgorithmsList` |
| `802ee0ac` | `MonitorSetStatisticsPattern` | 88 | Texts: `Pattern set to [%s]` | `sscanf`, `AppSetStatisticsPattern`, `Printf_B` | in a table: `sMonitorAlgorithmsList` |
| `802ee104` | `MonitorStatisticsDebug` | 48 | Short; only call is to `strtol`. Data: `bStatDebug` | `strtol` | in a table: `sMonitorAlgorithmsList` |
| `802ee134` | `MonitorEditImage` | 100 | Texts: `%d %hd %hd %hd %hd` | `sscanf`, `AppEditImage` | in a table: `sMonitorAlgorithmsList` |
| `802ee198` | `MonitorAlgTime` | 8 | Empty: does nothing | — | in a table: `sMonitorAlgorithmsList` |
| `802ee1a0` | `MonitorAeConfig` | 80 | Texts: `%d%d%d` | `sscanf`, `I43_ConfigAEParams` | in a table: `sMonitorAlgorithmsList` |
| `802ee1f0` | `GStabilizerProc` | 184 |  | `DirectMovieGetGraphDefaultProc`, `AppSetStatusEvent` | via pointer: `MonitorGStabilizerCapture` |

## Zcam/Zmisc/Monitor/GStabilizer.c

1 function, `802ee2a8` to `802ee2a8`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802ee2a8` | `MonitorGStabilizerCapture` | 1916 | Texts: `%d %s %d %d`, `In Stabilizer Graph Monitor`, `Failed to run GStabilizer graph` +11. Data: `szGStabilizerExtension`, `hGStabilizerGraph`, `uiAppDcfNumberingMode` +25 | `AppMediaGetCurrentHandle`, `sscanf`, `Printf_B`, `AppDcfCreateFile`, `DirectMovieGetGraphStop` +29 | in a table: `sMonitorGStabilizer` |

## Between Zcam/Zmisc/Monitor/GStabilizer.c and Zcam/Zmisc/Monitor/Custom.c

18 functions, `802eea24` to `802ef240`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802eea24` | `MonitorGStabilizerKill` | 108 | Data: `hGStabilizerGraph` | `DirectMovieGetGraphStop`, `DirectMovieGetGraphDestroy` | in a table: `sMonitorGStabilizer` |
| `802eea90` | `MonitorGStabilizerSetPSA` | 164 | Texts: `%d %d`, `GStabilizer P search area set to %d X %d`. Data: `uiPVopMeRangeX`, `uiPVopMeRangeY` | `sscanf`, `Printf_B` | in a table: `sMonitorGStabilizer` |
| `802eeb34` | `MonitorGStabilizerSetBSA` | 164 | Texts: `%d %d`, `GStabilizer B search area set to %d X %d`. Data: `uiBVopMeRangeX`, `uiBVopMeRangeY` | `sscanf`, `Printf_B` | in a table: `sMonitorGStabilizer` |
| `802eebd8` | `MonitorGStabilizerSetGop` | 80 | Texts: `GStabilizer gop set to %d`. Data: `uiGStabilizerGop` | `sscanf`, `Printf_B` | in a table: `sMonitorGStabilizer` |
| `802eec28` | `MonitorGStabilizerSetMaxBFrame` | 76 | Texts: `GStabilizer max b frames set to %d`. Data: `uiMaxBFrames` | `sscanf`, `Printf_B` | in a table: `sMonitorGStabilizer` |
| `802eec74` | `MonitorGStabilizerSetExt` | 76 | Texts: `Extension set to %s`. Data: `szGStabilizerExtension` | `strcpy`, `Printf_B` | in a table: `sMonitorGStabilizer` |
| `802eecc0` | `MonitorGStabilizerSetVbr` | 184 | Texts: `%d %d %d`, `Unsupported scale value`, `Constant quality: %2d %2d %2d`. Data: `uiB`, `uiI`, `uiP` +1 | `sscanf`, `Printf_B` | in a table: `sMonitorGStabilizer` |
| `802eed78` | `MonitorGStabilizerSetQuant` | 184 | Texts: `%d %d %d`, `Unsupported scale value`, `Constant quant: %2d %2d %2d`. Data: `uiB`, `uiI`, `uiP` +1 | `sscanf`, `Printf_B` | in a table: `sMonitorGStabilizer` |
| `802eee30` | `MonitorGStabilizerSetCbr` | 88 | Texts: `Constant bit rate %d`. Data: `uiGStabilizerCompressionRatio`, `uiBrcMode` | `sscanf`, `Printf_B` | in a table: `sMonitorGStabilizer` |
| `802eee88` | `MonitorGStabilizerSetBrcWindow` | 76 | Texts: `Brc window size: %d`. Data: `uiBrcWindow` | `sscanf`, `Printf_B` | in a table: `sMonitorGStabilizer` |
| `802eeed4` | `MonitorGStabilizerSetConstType` | 148 | Texts: `Turn on const type`, `Turn off const type`. Data: `bConstType` | `sscanf`, `strcmp`, `Printf_B` | in a table: `sMonitorGStabilizer` |
| `802eef68` | `MonitorGStabilizerSetConversionRate` | 76 | Texts: `Conversion rate set to %d`. Data: `uiConversionRate` | `sscanf`, `Printf_B` | in a table: `sMonitorGStabilizer` |
| `802eefb4` | `MonitorGStabilizerStabilizerEnable` | 144 | Texts: `Stabilization %s`, `Off`. Data: `bStabilization` | `sscanf`, `strcmp`, `Printf_B` | — |
| `802ef044` | `MonitorGStabilizerMode` | 136 | Texts: `stab`, `Normal`, `GStabilizer mode %s` +1. Data: `uiGStabilizerMode` | `sscanf`, `strcmp`, `Printf_B` | — |
| `802ef0cc` | `MonitorGStabilizerSetBrcLevel` | 68 | Texts: `GStabilizer brc level control: %d`. Data: `uiBrcLevel` | `strtol`, `Printf_B` | in a table: `sMonitorGStabilizer` |
| `802ef110` | `MonitorGStabilizerSetCodec` | 224 | Texts: `mpeg4`, `mpeg2`, `Codec id set to %d` +3. Data: `uiCodec` | `sscanf`, `strcmp`, `Printf_B` | in a table: `sMonitorGStabilizer` |
| `802ef1f0` | `MonitorGStabilizerSetVlcTables` | 80 | Texts: `%d %d %d %d`. Data: `uiWmvMvdTable`, `uiWmvCbpTable`, `uiWmvAcTable` +1 | `sscanf` | in a table: `sMonitorGStabilizer` |
| `802ef240` | `MonitorGStabilizerSetInputSize` | 36 | Short; only call is to `sscanf`. Texts: `%d %d`. Data: `uiFrameWidth`, `uiFrameHeight` | `sscanf` | in a table: `sMonitorGStabilizer` |

## Zcam/Zmisc/Monitor/Custom.c

1 function, `802ef264` to `802ef264`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802ef264` | `MonitorCustom` | 276 | Texts: `MonitorCustom`, `%d %d`, `First var is %d and the second %d` +4 | `Printf_B`, `sscanf` | in a table: `sMonitorCustom` |

## Between Zcam/Zmisc/Monitor/Custom.c and Zcam/Zmisc/Monitor/Power.c

1 function, `802ef378` to `802ef378`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802ef378` | `PowerMeasureCopThread` | 200 | Data: `bCopThrdDoWait` | `_tx_thread_interrupt_control` | — |

## Zcam/Zmisc/Monitor/Power.c

35 functions, `802ef440` to `802f0d84`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802ef440` | `PowerEnterSpMode` | 420 | Texts: `Stack from scratchpad segment was not defined pr…`, `Entering ScratchPad mode...`, `Original frequency is %d Hz` +2. Data: `gulChipFreq`, `txScratchpadThread.0`, `byScratchpadModeStackPointer` | `HceGetScratchpadModeStackPointer`, `Printf_B`, `HceGetScratchpadModeStackSize`, `OsThreadSleepMS`, `_tx_thread_create` +3 | `MonitorPowerConfig_SpCpuWorkingKernel`, `MonitorPowerConfig_SpCpuStuckKernel`, `MonitorPowerConfig_SpCpuWorkingKernelMmu`, `MonitorPowerConfig_SpCpuStuckKernelMmu` |
| `802ef5e4` | `MonitorPowerCguUnitOn` | 64 |  | `sscanf`, `CguUnitSetEnabled` | in a table: `sMonitorPowerMeasure` |
| `802ef624` | `MonitorPowerCguUnitOff` | 108 |  | `sscanf`, `CguUnitSetEnabled`, `CguUnitGetEnabled` | `MonitorPowerConfig_IdleCpuMmuKernel` |
| `802ef690` | `MonitorPowerCguAllUnitsOff` | 192 |  | `CguUnitSetEnabled`, `CguUnitGetEnabled` | `MonitorPowerKillall`, `MonitorPowerConfig_IdleCpuMmuKernelUart`, `MonitorPowerConfig_IdleCpuMmuKernel` |
| `802ef750` | `MonitorPowerChangeExposure` | 28 | Short; only call is to `sscanf`. Data: `iExpVal` | `sscanf` | in a table: `sMonitorPowerMeasure` |
| `802ef76c` | `MonitorPowerSetOsdUsage` | 28 | Short; only call is to `sscanf`. Data: `iUseOsd` | `sscanf` | in a table: `sMonitorPowerMeasure` |
| `802ef788` | `MonitorPowerSetLowPowerDemosaic` | 28 | Short; only call is to `sscanf`. Data: `iUseLowPowerDemosaic` | `sscanf` | in a table: `sMonitorPowerMeasure` |
| `802ef7a4` | `MonitorPowerSetLowPowerCylpf` | 28 | Short; only call is to `sscanf`. Data: `iUseLowPowerCylpf` | `sscanf` | in a table: `sMonitorPowerMeasure` |
| `802ef7c0` | `MonitorPowerKillall` | 424 |  | `HceIsCamonG`, `I43_GetParam`, `I43_SetGPIOEx`, `HceGetLcdType`, `I43_SetVideoFormat` +4 | `MonitorPowerConfig_CguSleepMode`, `MonitorPowerConfig_CguDeepSleepMode`, `MonitorPowerConfig_SpCpuWorkingKernel`, `MonitorPowerConfig_SpCpuStuckKernel`, `MonitorPowerConfig_SpCpuWorkingKernelMmu` +1 |
| `802ef968` | `MonitorPowerCguSleep` | 68 |  | `sscanf`, `CguSleep` | `MonitorPowerConfig_CguSleepMode`, `MonitorPowerConfig_CguDeepSleepMode` |
| `802ef9ac` | `MonitorPowerCguEnabledUnits` | 492 | Texts: `CGU_UNITID_IPP`, `_UNITID_IPP`, `TID_IPP` +9 | `CguUnitGetEnabled`, `Printf_B` | in a table: `sMonitorPowerMeasure` |
| `802efb98` | `PowerSetVB` | 592 | Texts: `VB is on!`, `VB is off`, `Kernel type: %d` +4 | `Printf_B`, `I43_SetImageProcessing`, `I43_SetImageProcessingEnable` | — |
| `802efde8` | `PowerInitCfg` | 1072 | Texts: `Make sure:`, `1)You are running with Sensor J at 30 FPS`, `2)Selected audio codec is ZAC` +4. Data: `iUseOsd`, `iUseLowPowerDemosaic`, `iUseLowPowerCylpf` +3 | `Printf_B`, `I43_SetImageProcessing`, `MonitorSetAeMode`, `sprintf`, `MonitorSetExposure` +4 | `MonitorPowerConfig_Leakage`, `MonitorPowerConfig_CguSleepMode`, `MonitorPowerConfig_CguDeepSleepMode`, `MonitorPowerConfig_DefaultIdleMode`, `MonitorPowerConfig_IdleModeNoDac` +16 |
| `802f0218` | `MonitorPowerConfig_Leakage` | 68 | Texts: `Leakage: pwridle01`, `Press reset button and hold it during the measur…` | `PowerInitCfg`, `Printf_B` | in a table: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f025c` | `MonitorPowerConfig_CguSleepMode` | 84 | Texts: `CguSleepMode: pwridle02` | `PowerInitCfg`, `MonitorPowerKillall`, `MonitorPowerCguSleep` | in a table: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f02b0` | `MonitorPowerConfig_CguDeepSleepMode` | 84 | Texts: `CguDeepSleepMode: pwridle03` | `PowerInitCfg`, `MonitorPowerKillall`, `MonitorPowerCguSleep` | in a table: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0304` | `MonitorPowerConfig_DefaultIdleMode` | 68 | Texts: `DefaultIdleMode: pwridle04`, `Default Idle Mode cfg done` | `PowerInitCfg`, `Printf_B` | in a table: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0348` | `MonitorPowerConfig_IdleModeNoDac` | 64 | Texts: `IdleModeNoDac: pwridle05` | `PowerInitCfg`, `MonitorDlcd` | in a table: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0388` | `MonitorPowerConfig_IdleCpuMmuKernelUart` | 80 | Texts: `IdleCpuMmuKernelUart: pwridle06` | `PowerInitCfg`, `MonitorDlcd`, `MonitorPowerCguAllUnitsOff` | in a table: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f03d8` | `MonitorPowerConfig_IdleCpuMmuKernel` | 100 | Texts: `IdleCpuMmuKernel: pwridle07`, `100` | `PowerInitCfg`, `MonitorDlcd`, `MonitorPowerCguAllUnitsOff`, `MonitorPowerCguUnitOff` | in a table: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f043c` | `MonitorPowerConfig_SpCpuWorkingKernel` | 112 | Texts: `SpCpuWorkingKernel: pwridle08`. Data: `bCpuThrdDoWait`, `bCpuThrdDoSelfRefresh`, `bCpuThrdKillMmu` | `PowerInitCfg`, `MonitorPowerKillall`, `PowerEnterSpMode` | in a table: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f04ac` | `MonitorPowerConfig_SpCpuStuckKernel` | 112 | Texts: `SpCpuStuckKernel: pwridle09`. Data: `bCpuThrdDoWait`, `bCpuThrdDoSelfRefresh`, `bCpuThrdKillMmu` | `PowerInitCfg`, `MonitorPowerKillall`, `PowerEnterSpMode` | in a table: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f051c` | `MonitorPowerConfig_SpCpuWorkingKernelMmu` | 112 | Texts: `SpCpuWorkingKernelMmu: pwridle10`. Data: `bCpuThrdDoWait`, `bCpuThrdDoSelfRefresh`, `bCpuThrdKillMmu` | `PowerInitCfg`, `MonitorPowerKillall`, `PowerEnterSpMode` | in a table: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f058c` | `MonitorPowerConfig_SpCpuStuckKernelMmu` | 112 | Texts: `SpCpuStuckKernelMmu: pwridle11`. Data: `bCpuThrdDoWait`, `bCpuThrdDoSelfRefresh`, `bCpuThrdKillMmu` | `PowerInitCfg`, `MonitorPowerKillall`, `PowerEnterSpMode` | in a table: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f05fc` | `MonitorPowerConfig_ViewNoDac` | 296 | Texts: `%d %d %d`, `ViewNoDac: pwrview`, `40 640 480` +2 | `sscanf`, `PowerInitCfg`, `MonitorDlcd`, `MonitorImageSize`, `MonitorSetMode` +1 | in a table: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0724` | `MonitorPowerConfig_ViewDist` | 216 | Texts: `%d %d %d`, `ViewNoDac: pwrview`, `1f4 1` +2 | `sscanf`, `PowerInitCfg`, `MonitorDlcd`, `MonitorSetParam`, `MonitorImageSize` +1 | in a table: `pwrTestFunctions` |
| `802f07fc` | `MonitorPowerConfig_Mpeg4RecNoAudNoDvs` | 104 | Texts: `Mpeg4RecNoAudNoDvs: pwrmpeg1`, `b1 640 480` | `PowerInitCfg`, `MonitorDlcd`, `MonitorImageSize`, `MonitorSetMode` | in a table: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0864` | `MonitorPowerConfig_Mpeg4RecNoAudDvs` | 160 | Texts: `Mpeg4RecNoAudDvs: pwrmpeg4`, `12 1`, `40 640 480` +1 | `PowerInitCfg`, `MonitorDlcd`, `MonitorConfigCapture`, `MonitorImageSize`, `MonitorSetMode` | in a table: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0904` | `MonitorPowerConfig_Mpeg4RecAudNoDvs` | 104 | Texts: `Mpeg4RecAudNoDvs: pwrmpeg2`, `b0 640 480` | `PowerInitCfg`, `MonitorDlcd`, `MonitorImageSize`, `MonitorSetMode` | in a table: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f096c` | `MonitorPowerConfig_Mpeg4RecAudDvs` | 160 | Texts: `Mpeg4RecAudDvs: pwrmpeg3`, `12 1`, `40 640 480` +1 | `PowerInitCfg`, `MonitorDlcd`, `MonitorConfigCapture`, `MonitorImageSize`, `MonitorSetMode` | in a table: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0a0c` | `MonitorPowerConfig_MjpegRecNoAudNoDvs` | 144 | Texts: `MjpegRecNoAudNoDvs: pwrmjpeg1`, `a1 640 480` | `PowerInitCfg`, `MonitorDlcd`, `MonitorImageSize`, `MonitorSetMode`, `OsThreadSleepMS` | in a table: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0a9c` | `MonitorPowerConfig_MjpegRecAudNoDvs` | 160 | Texts: `MjpegRecAudNoDvs: pwrmjpeg2`, `a0 640 480` | `PowerInitCfg`, `MonitorDlcd`, `OsThreadSleepMS`, `MonitorImageSize`, `MonitorSetMode` | in a table: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0b3c` | `MonitorPowerConfig_PlayMovie` | 328 | Texts: `%d %d %d %d`, `PlayMovie: pwrplaymov`, `2 0` | `sscanf`, `PowerInitCfg`, `MonitorDlcd`, `OsThreadSleepMS`, `MonitorSetMode` +3 | in a table: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0c84` | `MonitorPowerConfig_CaptureAndPlayStill` | 256 | Texts: `%d %d %d`, `CaptureAndPlayMovie: pwrstill, wait for DONE mes…`, `DONE...` | `sscanf`, `PowerInitCfg`, `MonitorDlcd`, `OsThreadSleepMS`, `MonitorSetMode` +1 | in a table: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0d84` | `MonitorPowerConfig_TestSequence` | 1148 | Texts: `Using file %s`, `File not found !!!`, `%d %d %d` +3. Data: `szSequenceFile`, `iExpVal`, `iUseLowPowerDemosaic` +5 | `memset`, `sscanf`, `strcpy`, `Printf_B`, `AppMediaGetCurrentHandle` +12 | in a table: `sMonitorPowerMeasure` |

## Between Zcam/Zmisc/Monitor/Power.c and Zcam/Zmisc/Monitor/Fs.c

14 functions, `802f1200` to `802f1d20`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802f1200` | `MonitorSetMedia` | 616 | Texts: `Set jumpers properly to work with %s...`, `MON`, `cf16` +8 | `sscanf`, `strcasecmp`, `AppMediaIsMounted`, `Printf_B`, `MonitorPrompt` +2 | in a table: `sMonitorFsList` |
| `802f1468` | `MonitorMountDram` | 136 | Texts: `setp 11e %d`, `format 5`, `setp 102 5` | `sscanf`, `sprintf`, `MonitorParse` | in a table: `sMonitorFsList` |
| `802f14f0` | `MonitorMount` | 276 | Texts: `Resident`, `External`, `%s media mount fail.` +1 | `AppMediaMount`, `Printf_B`, `AppMediaSetCurrentId`, `AppMediaGetCurrentHandle`, `_fx_directory_default_get` +2 | `MonitorFormat` |
| `802f1604` | `MonitorMountX` | 272 | Texts: `Resident`, `External`, `%s media mount fail.` +1 | `I43_MountStorageMediaEx`, `Printf_B`, `AppMediaSetCurrentId`, `AppMediaGetCurrentHandle`, `_fx_directory_default_get` +2 | in a table: `sMonitorFsList` |
| `802f1714` | `MonitorFormat` | 364 | Texts: `Resident`, `External`, `%s media formatted successfully (%d mSec).` +2. Data: `uiCounter`, `gulChipFreq` | `_tx_counter_get`, `I43_FormatStorageMedia`, `Printf_B`, `MonitorMount` | in a table: `sMonitorFsList` |
| `802f1880` | `MonitorFlush` | 296 | Texts: `Resident`, `%s media flushed successfully (%d mSec).`, `External` +1. Data: `uiCounter`, `gulChipFreq` | `strtol`, `_tx_counter_get`, `AppMediaGetHandle`, `_fx_media_flush`, `Printf_B` | in a table: `sMonitorFsList` |
| `802f19a8` | `MonitorGetMediaStatus` | 168 | Texts: `Media status:`, `Gms failed - 0x%x.`, `Objects found: %d` +2 | `AppMediaGetStatus`, `Printf_B` | in a table: `sMonitorFsList` |
| `802f1a50` | `MonitorGetOtherMediaStatus` | 220 | Texts: `Other Media status %d:`, `Goms failed - 0x%x.`, `Free space:    %d bytes` | `sscanf`, `AppOtherMediaGetStatus`, `Printf_B` | in a table: `sMonitorFsList` |
| `802f1b2c` | `FileOp` | 388 | Texts: `%s successful (%d mSec).`, `%s fail - 0x%x.`, `Not supported!`. Data: `uiCounter`, `gulChipFreq` | `sscanf`, `strtol`, `I43_SetCurrentImage`, `_tx_counter_get`, `I43_FileOperation` +1 | `MonitorFoLock`, `MonitorFoUnlock`, `MonitorFoDelete`, `MonitorFoCopy`, `MonitorFoMove` +1 |
| `802f1cb0` | `MonitorFoLock` | 28 | Short; only call is to `FileOp`. Texts: `Object lock` | `FileOp` | in a table: `sMonitorFsList` |
| `802f1ccc` | `MonitorFoUnlock` | 28 | Short; only call is to `FileOp`. Texts: `Object unlock` | `FileOp` | in a table: `sMonitorFsList` |
| `802f1ce8` | `MonitorFoDelete` | 28 | Short; only call is to `FileOp`. Texts: `Object delete` | `FileOp` | in a table: `sMonitorFsList` |
| `802f1d04` | `MonitorFoCopy` | 28 | Short; only call is to `FileOp`. Texts: `Object copy` | `FileOp` | `MonitorFoCopyInterdrive` |
| `802f1d20` | `MonitorFoMove` | 28 | Short; only call is to `FileOp`. Texts: `Object move` | `FileOp` | in a table: `sMonitorFsList` |

## Zcam/Zmisc/Monitor/Fs.c

50 functions, `802f1d3c` to `802f4f54`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802f1d3c` | `MonitorFoCopyInterdrive` | 232 | Texts: `Object inter-drive copy` | `sscanf`, `strtol`, `strlen`, `AppMediaGetCurrentIdFunc`, `I43_SetParam` +2 | in a table: `sMonitorFsList` |
| `802f1e24` | `MonitorFoDeleteAll` | 216 | Texts: `Delete all successful (%d mSec).`, `Delete all fail - 0x%x.`. Data: `uiCounter`, `gulChipFreq` | `_tx_counter_get`, `I43_FileOperation`, `Printf_B` | in a table: `sMonitorFsList` |
| `802f1efc` | `MonitorDcfDump` | 256 | Texts: `No media is currently mounted.`, `Dumping DCF database for media #%d.....`, `DCF database is not built for media #%d.` | `sscanf`, `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `Printf_B`, `DcfDump` | in a table: `sMonitorFsList` |
| `802f1ffc` | `MonitorFlashRead` | 1112 | Texts: `%i %i`, `FLASH`, `FAILURE !!!` +2. Data: `bBurstMode` | `AppMediaGetDriverFunction`, `sscanf`, `PoolCallocEx`, `PoolAllocEx`, `_fx_media_open` +6 | `MonitorCfRead`, `MonitorIdeRead`, `MonitorAtaRead`, `MonitorSdRead`, `MonitorMsRead` +5 |
| `802f2454` | `MonitorCfRead` | 20 | Short; only call is to `MonitorFlashRead` | `MonitorFlashRead` | in a table: `sMonitorFsList` |
| `802f2468` | `MonitorIdeRead` | 20 | Short; only call is to `MonitorFlashRead` | `MonitorFlashRead` | in a table: `sMonitorFsList` |
| `802f247c` | `MonitorAtaRead` | 20 | Short; only call is to `MonitorFlashRead` | `MonitorFlashRead` | in a table: `sMonitorFsList` |
| `802f2490` | `MonitorSdRead` | 132 | Texts: `%i %i %i` | `sscanf`, `MonitorFlashRead` | in a table: `sMonitorFsList` |
| `802f2514` | `MonitorMsRead` | 20 | Short; only call is to `MonitorFlashRead` | `MonitorFlashRead` | in a table: `sMonitorFsList` |
| `802f2528` | `MonitorNandSeqRead` | 20 | Short; only call is to `MonitorFlashRead` | `MonitorFlashRead` | in a table: `sMonitorFsList` |
| `802f253c` | `MonitorNandNonSeqRead` | 20 | Short; only call is to `MonitorFlashRead` | `MonitorFlashRead` | in a table: `sMonitorFsList` |
| `802f2550` | `MonitorNorAmdRead` | 20 | Short; only call is to `MonitorFlashRead` | `MonitorFlashRead` | in a table: `sMonitorFsList` |
| `802f2564` | `MonitorNorIntelRead` | 20 | Short; only call is to `MonitorFlashRead` | `MonitorFlashRead` | in a table: `sMonitorFsList` |
| `802f2578` | `MonitorSsfdcRead` | 20 | Short; only call is to `MonitorFlashRead` | `MonitorFlashRead` | in a table: `sMonitorFsList` |
| `802f258c` | `MonitorFlashFlush2` | 1164 | Texts: `%i %i %s`, `Failed to open media for direct access.`, `FsMediaRead failed %x` +3. Data: `DebugPrintOff` | `AppMediaGetDriverFunction`, `sscanf`, `PoolCallocEx`, `PoolAllocEx`, `_fx_media_open` +10 | `MonitorCfFlush`, `MonitorMsFlush`, `MonitorNandSeqReadFlush`, `MonitorNandNonSeqReadFlush` |
| `802f2a18` | `MonitorCfFlush` | 24 | Short; only call is to `MonitorFlashFlush2` | `MonitorFlashFlush2` | in a table: `sMonitorFsList` |
| `802f2a30` | `MonitorMsFlush` | 24 | Short; only call is to `MonitorFlashFlush2` | `MonitorFlashFlush2` | in a table: `sMonitorFsList` |
| `802f2a48` | `MonitorMsFlushPhysical` | 1020 | Texts: `%i %i %i %s`, `FcuOperation failed %x`, `Ready to write the file. Set jumpers and press a…` +1. Data: `VideoTimeout` | `sscanf`, `PoolCallocEx`, `PoolAllocEx`, `AppMediaGetDriverFunction`, `_fx_media_open` +10 | in a table: `sMonitorFsList` |
| `802f2e44` | `MonitorNandSeqReadFlush` | 24 | Short; only call is to `MonitorFlashFlush2` | `MonitorFlashFlush2` | in a table: `sMonitorFsList` |
| `802f2e5c` | `MonitorNandNonSeqReadFlush` | 24 | Short; only call is to `MonitorFlashFlush2` | `MonitorFlashFlush2` | in a table: `sMonitorFsList` |
| `802f2e74` | `MonitorSsfdcErase` | 564 | Texts: `Block 0x%X ( %d ) is BAD`, `Reading ID failed ( %d )`, `Unknown media`. Data: `fxAppMedia` | `FcuSsfdcOperation`, `TlNandParseId`, `Printf_B` | in a table: `sMonitorFsList` |
| `802f30a8` | `MonitorNandErase` | 396 | Texts: `Erasing blocks 0x%x - 0x%x...`, `Done`, `Unknown media` +1. Data: `fxAppMedia` | `FcuNandOperation`, `TlNandParseId`, `Printf_B` | in a table: `sMonitorFsList` |
| `802f3234` | `MonitorNorErase` | 264 | Texts: `FLASH`, `Failed to open direct (%d)`, `AMD` +2. Data: `fxAppMedia` | `PoolCallocEx`, `_fx_media_open`, `Printf_B`, `NorTlEraseSectors` | in a table: `sMonitorFsList` |
| `802f333c` | `MonitorCfErase` | 496 | Texts: `%i %i`, `Failed to open media for direct access.`. Data: `AppMediaGetDriverFunction` | `AppMediaGetDriverFunction`, `sscanf`, `PoolCallocEx`, `PoolAllocEx`, `_fx_media_open` +4 | in a table: `sMonitorFsList` |
| `802f352c` | `MonitorCd` | 184 | Texts: `Can't change to %s` | `sscanf`, `DirectFsDirectoryChange`, `Printf_B`, `MonitorPrompt` | `MonitorCdDcim`, `MonitorDir` |
| `802f35e4` | `MonitorCdDcim` | 196 |  | `AppMediaGetCurrentIdFunc`, `AppDcfGetCurrentHandle`, `DcfGetRootHandle`, `DcfGetFirst`, `DcfMakePath` +1 | in a table: `sMonitorFsList` |
| `802f36a8` | `MonitorDir` | 812 | Texts: `No media is mounted yet.`, `%-20s   %-5s %+20s`, `<DIR>` +8 | `AppMediaGetCurrentHandle`, `Printf_B`, `_fx_directory_default_get`, `MonitorCd`, `DirectFsDirectoryEntryGet` +3 | in a table: `sMonitorFsList` |
| `802f39d4` | `MonitorRename` | 200 | Texts: `%s %s`, `%s successfully renamed to %s.`, `Unable to rename %s.` | `sscanf`, `DirectFsRename`, `Printf_B` | in a table: `sMonitorFsList` |
| `802f3a9c` | `MonitorMkDir` | 156 | Texts: `%s successfully created.`, `Unable to create %s.` | `sscanf`, `DirectFsDirectoryCreate`, `Printf_B` | in a table: `sMonitorFsList` |
| `802f3b38` | `MonitorDelete` | 236 | Texts: `Failed to delete %s.`, `%s deleted (%d mSec).`. Data: `uiCounter`, `gulChipFreq` | `sscanf`, `_tx_counter_get`, `DirectFsDelete`, `Printf_B` | in a table: `sMonitorFsList` |
| `802f3c24` | `MonitorBurstMode` | 120 | Texts: `Setting burst mode %s`, `OFF`. Data: `bBurstMode` | `sscanf`, `Printf_B` | in a table: `sMonitorFsList` |
| `802f3c9c` | `MonitorExtraFlush` | 1228 | Texts: `%i %s`, `Failed to open media for direct access.`, `!!! Error in block %d` +1 | `AppMediaGetDriverFunction`, `sscanf`, `PoolCallocEx`, `PoolAllocEx`, `_fx_media_open` +14 | `MonitorMsExtraFlush`, `MonitorNandExtraFlush`, `MonitorSsfdcExtraFlush` |
| `802f4168` | `MonitorMsExtraFlush` | 24 | Short; only call is to `MonitorExtraFlush` | `MonitorExtraFlush` | in a table: `sMonitorFsList` |
| `802f4180` | `MonitorNandExtraFlush` | 24 | Short; only call is to `MonitorExtraFlush` | `MonitorExtraFlush` | in a table: `sMonitorFsList` |
| `802f4198` | `MonitorSsfdcExtraFlush` | 24 | Short; only call is to `MonitorExtraFlush` | `MonitorExtraFlush` | in a table: `sMonitorFsList` |
| `802f41b0` | `MonitorNandSsfdcReadPhysical` | 940 | Texts: `%i %i`, `Reading 0x%X ( 0x%X )`, `[%x] %2.2X` +2. Data: `fxAppMedia` | `FcuNandOperation`, `TlNandParseId`, `sscanf`, `Printf_B`, `PoolAllocEx` +4 | `MonitorSsfdcReadPhysical`, `MonitorNandReadPhysical`, `MonitorNandNsrReadPhysical` |
| `802f455c` | `MonitorSsfdcReadPhysical` | 20 | Short; only call is to `MonitorNandSsfdcReadPhysical` | `MonitorNandSsfdcReadPhysical` | in a table: `sMonitorFsList` |
| `802f4570` | `MonitorNandReadPhysical` | 20 | Short; only call is to `MonitorNandSsfdcReadPhysical` | `MonitorNandSsfdcReadPhysical` | in a table: `sMonitorFsList` |
| `802f4584` | `MonitorNandNsrReadPhysical` | 20 | Short; only call is to `MonitorNandSsfdcReadPhysical` | `MonitorNandSsfdcReadPhysical` | in a table: `sMonitorFsList` |
| `802f4598` | `MonitorNandSsfdcWritePhysical` | 760 | Texts: `Unknown media`, `Reading ID failed ( %d )`, `%i %i %i %i` +3. Data: `fxAppMedia` | `FcuNandOperation`, `TlNandParseId`, `Printf_B`, `FcuSsfdcOperation`, `sscanf` +3 | `MonitorSsfdcWritePhysical`, `MonitorNandWritePhysical` |
| `802f4890` | `MonitorSsfdcWritePhysical` | 20 | Short; only call is to `MonitorNandSsfdcWritePhysical` | `MonitorNandSsfdcWritePhysical` | in a table: `sMonitorFsList` |
| `802f48a4` | `MonitorNandWritePhysical` | 20 | Short; only call is to `MonitorNandSsfdcWritePhysical` | `MonitorNandSsfdcWritePhysical` | in a table: `sMonitorFsList` |
| `802f48b8` | `MonitorCfAllWrite` | 432 | Texts: `%i %i %i`, `Writing 0x%X ( 0x%X ) Data=0x%X`, `Done!` +1. Data: `fxAppMedia` | `sscanf`, `Printf_B`, `PoolAllocEx`, `memset`, `FcuCfOperation` +1 | `MonitorCfWrite`, `MonitorAtaWrite` |
| `802f4a68` | `MonitorCfWrite` | 20 | Short; only call is to `MonitorCfAllWrite` | `MonitorCfAllWrite` | in a table: `sMonitorFsList` |
| `802f4a7c` | `MonitorAtaWrite` | 20 | Short; only call is to `MonitorCfAllWrite` | `MonitorCfAllWrite` | in a table: `sMonitorFsList` |
| `802f4a90` | `MonitorSsfdcReset` | 108 | Texts: `Reset failed ( %d )`, `Reset succeeded` | `FcuSsfdcOperation`, `Printf_B` | in a table: `sMonitorFsList` |
| `802f4afc` | `MonitorMsReadPhysical` | 532 | Texts: `%i %i`, `Reading 0x%X ( 0x%X )`, `Failed! 0x%X ( %d )` +1. Data: `fxAppMedia` | `sscanf`, `Printf_B`, `PoolAllocEx`, `FcuLock`, `FcuUnlock` +3 | in a table: `sMonitorFsList` |
| `802f4d10` | `MonitorNorReadPhysical` | 476 | Texts: `%i %i`, `Error in Init driver 0x%x`, `AMD` +4. Data: `fxAppMedia` | `sscanf`, `_fx_nor_driver`, `Printf_B`, `PoolAllocEx`, `FcuNorOperation` +2 | in a table: `sMonitorFsList` |
| `802f4eec` | `MonitorAtaDma` | 104 | Texts: `bAtaUseUltraDma turned %s`, `OFF`. Data: `bAtaUseUltraDma` | `strcmp`, `Printf_B` | in a table: `sMonitorFsList` |
| `802f4f54` | `MonitorNandBurnImage` | 720 | Texts: `Reading ID failed ( %d )`, `Unknown media`, `Filed to open "%s"` +2. Data: `fxAppMedia`, `MonitorTranscoderSetConstType` | `sscanf`, `FcuNandOperation`, `Printf_B`, `TlNandParseId`, `PoolAllocEx` +5 | in a table: `sMonitorFsList` |

## Between Zcam/Zmisc/Monitor/Fs.c and Zcam/Zmisc/Monitor/Player.c

1 function, `802f5224` to `802f5224`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802f5224` | `AudioPlayerProc` | 252 | Data: `txAudioPlayerEvents` | `DirectMovieGetGraphDefaultProc`, `AppSetStatusEvent`, `_tx_event_flags_set`, `AppSetStatusMode`, `HostPostMessage` | via pointer: `AudioPlayerThr` |

## Zcam/Zmisc/Monitor/Player.c

1 function, `802f5320` to `802f5320`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802f5320` | `AudioPlayerThr` | 648 | Texts: `AppDcfGetFilePath %d`, `Audio Playing %s`, `AudioPlayer` +3. Data: `txAudioPlayerEvents`, `hAudioPlayerGraph`, `CpuCacheUnlock` | `AppMediaGetCurrentHandle`, `AppGetCurrentObject`, `I43_GetDCFInfo`, `AppMediaGetCurrentIdFunc`, `AppDcfGetFilePath` +11 | via pointer: `MonitorAudioPlay` |

## Between Zcam/Zmisc/Monitor/Player.c and Zcam/Zmisc/Monitor/Sensor.c

21 functions, `802f55a8` to `802f6a84`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802f55a8` | `MonitorAudioPlay` | 76 | Texts: `AudioPlayer` | `OsThreadCreateEx` | in a table: `sMonitorPlayer` |
| `802f55f4` | `MonitorAudioStop` | 72 | Data: `hAudioPlayerGraph`, `txAudioPlayerEvents` | `DirectMovieGetAudioPlayerStop`, `_tx_event_flags_set` | in a table: `sMonitorPlayer` |
| `802f563c` | `MonitorTgDsPhasefine` | 320 | Texts: `Set Ds1 phase - 0x%02x%02x`, `Set Ds2 phase - 0x%02x%02x` | `Printf_B`, `SpWrite`, `scanf` | in a table: `sMonitorSensorList` |
| `802f577c` | `MonitorTgDsPhase` | 316 | Texts: `Set Ds2 phase - 0x%02x%02x` | `Printf_B`, `SpWrite`, `scanf` | in a table: `sMonitorSensorList` |
| `802f58b8` | `WriteSharpTg` | 224 | Texts: `%x %x %x %x %x %x`, `Tg sent - %x %x %x %x %x %x` | `sscanf`, `Printf_B`, `SpWrite`, `SpSendImmediate` | in a table: `sMonitorSensorList` |
| `802f5998` | `GetSharpTg` | 8 | Empty: does nothing | — | in a table: `sMonitorSensorList` |
| `802f59a0` | `SearchSharpPhase` | 8 | Empty: does nothing | — | — |
| `802f59a8` | `SearchSharpADCLKPhase` | 8 | Empty: does nothing | — | in a table: `sMonitorSensorList` |
| `802f59b0` | `SearchSharpDCLKPhase` | 8 | Empty: does nothing | — | in a table: `sMonitorSensorList` |
| `802f59b8` | `MonitorSpSend` | 188 | Texts: `%d%i`, `Port %d doesn't exist!!`, `Sending AGC burst - 0x%4x` +1 | `sscanf`, `Printf_B`, `SpWrite` | in a table: `sMonitorSensorList` |
| `802f5a74` | `MonitorAGCSpSend` | 124 | Texts: `Sending AGC burst - 0x%4x` | `sscanf`, `Printf_B`, `SpWrite`, `SpSendImmediate` | in a table: `sMonitorSensorList` |
| `802f5af0` | `MonitorMotorShutter` | 60 |  | `sscanf`, `HceCaptureInterrupt` | in a table: `sMonitorSensorList` |
| `802f5b2c` | `MonitorMotorIris` | 316 | Calls through a pointer | `sscanf`, `GpioGroupSet`, `_tx_thread_sleep` | in a table: `sMonitorSensorList` |
| `802f5c68` | `InitIrisMotor` | 796 |  | `GpioGroupSet`, `OsThreadSleepMS` | `MonitorMoveIris` |
| `802f5f84` | `OpenIris1Step` | 496 | Calls through a pointer | `GpioGroupSet`, `OsThreadSleepMS` | `MonitorMoveIris` |
| `802f6174` | `CloseIris1Step` | 496 | Calls through a pointer | `GpioGroupSet`, `OsThreadSleepMS` | `MonitorMoveIris` |
| `802f6364` | `MonitorMoveIris` | 304 | Texts: `This board can not control iris with this fuctio…`, `Iris pos = %d`. Data: `iIrisPos` | `HceGetUtgBoardType`, `Printf_B`, `InitIrisMotor`, `scanf`, `OpenIris1Step` +1 | in a table: `sMonitorSensorList` |
| `802f6494` | `ClearFlag` | 12 | Clears `bFocusPosKnown` | — | — |
| `802f64a0` | `MoveFocusMotor` | 992 | Texts: `F-pos = %d`. Data: `bFocusPosKnown`, `uiFocusDir1Cycle.1`, `iFocusPos` +2 | `GpioGroupSet`, `Printf_B` | `MonitorFocusHome`, `MonitorFocusMove`, `MonitorFocusSearchProc`, `MonitorFocusManual` |
| `802f6880` | `MonitorFocusHome` | 516 | Texts: `wHomePos: %d`, `PI LOW!`, `*** FOCUS HP reached by moving backward %d !!!` +3. Data: `bFocusPosKnown`, `iFocusPos` | `HceGetUtgBoardType`, `Printf_B`, `MoveFocusMotor`, `AppGpioGet`, `sprintf` | `MonitorFocusMove`, `MonitorFocusSearchProc`, `MonitorFocusManual`, `MonitorOpenLensProc` |
| `802f6a84` | `MonitorFocusMove` | 220 | Data: `bFocusPosKnown` | `sscanf`, `MoveFocusMotor`, `MonitorFocusHome`, `strtol` | `MonitorFocusSearchProc`, `MonitorOpenLensProc` |

## Zcam/Zmisc/Monitor/Sensor.c

1 function, `802f6b60` to `802f6b60`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802f6b60` | `MonitorFocusSearchProc` | 800 | Texts: `-30` | `PoolCallocEx`, `MonitorFocusHome`, `MonitorFocusMove`, `Printf_B`, `AppAfWinGetValues` +2 | via pointer: `MonitorFocusSearch` |

## Between Zcam/Zmisc/Monitor/Sensor.c and Zcam/Zmisc/Monitor/SymbolUtils.c

34 functions, `802f6e80` to `802f9668`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802f6e80` | `MonitorFocusSearch` | 80 | Texts: `FocusSearch` | `OsThreadCreateEx` | in a table: `sMonitorSensorList` |
| `802f6ed0` | `MonitorFocusManual` | 512 | Texts: `FocusPos %d :EdgeX - %d;  EdgeY - %d`. Data: `bFocusPosKnown`, `iFocusPos` | `GpioGroupSet`, `AppAfWinGetValues`, `Printf_B`, `scanf`, `MoveFocusMotor` +3 | in a table: `sMonitorSensorList` |
| `802f70d0` | `pfZoomStop` | 208 | Data: `iZoomPos`, `iZoomDir`, `iZoomTar` +1 | `GpioGroupHandlerEnable`, `GpioGroupSet`, `AppGpioGet` | via pointer: `MoveZoomMotorProc` |
| `802f71a0` | `MoveZoomMotorProc` | 828 | Texts: `John : bZoomPosKnown %d, ulSteps %d`, `John : iZoomPos %d, iZoomTar %d`, `Z start` +3. Data: `bZoomPosKnown`, `iZoomPos`, `iZoomDir` +6 | `Printf_B`, `AppGpioFunctionConfig`, `GpioGroupHandlerEnable`, `GpioGroupSet`, `TimingMark` +2 | via pointer: `MoveZoomMotor` |
| `802f74dc` | `MoveZoomMotor` | 412 | Texts: `ZoomMotor`, `Z-pos = %d`, `Zoom Events` +1. Data: `bLensFirst`, `txZoomProtect`, `iZoomProcessWorking` +4 | `_tx_semaphore_get`, `OsThreadCreateEx`, `_tx_semaphore_put`, `Printf_B`, `_tx_event_flags_create` +1 | `MonitorZoomHome`, `MonitorZoomMove`, `MonitorZoomManual`, `MonitorSingleZoom` |
| `802f7678` | `MonitorZoomHome` | 132 | Data: `bZoomPosKnown`, `iZoomPos` | `MoveZoomMotor`, `sprintf` | `MonitorZoomMove`, `MonitorOpenLensProc` |
| `802f76fc` | `MonitorZoomMove` | 292 | Texts: `%d%d`. Data: `bZoomPosKnown` | `sscanf`, `MoveZoomMotor`, `sprintf`, `MonitorZoomHome`, `strtol` | `MonitorOpenLensProc` |
| `802f7820` | `MonitorZoomManual` | 308 | Calls through a pointer | `GpioGroupSet`, `scanf`, `MoveZoomMotor`, `_tx_thread_sleep` | in a table: `sMonitorSensorList` |
| `802f7954` | `MonitorExposureManual` | 344 | Texts: `Exposure set to %d (%d)` | `I43_SetAEMode`, `scanf`, `I43_GetPreviewExposure`, `I43_SetPreviewExposure`, `SensorGetVsyncCount` +1 | in a table: `sMonitorSensorList` |
| `802f7aac` | `MonitorOpenLensProc` | 204 | Texts: `closing lens`, `-32`, `900` | `Printf_B`, `MonitorFocusHome`, `MonitorFocusMove`, `MonitorZoomHome`, `MonitorZoomMove` | via pointer: `MonitorOpenLens` |
| `802f7b78` | `GpioSet` | 80 | Texts: `%d%d%d` | `sscanf`, `GpioGroupSet` | in a table: `sMonitorSensorList` |
| `802f7bc8` | `MonitorOpenLens` | 100 | Texts: `OpenLens` | `strtol`, `OsThreadCreateEx` | in a table: `sMonitorSensorList` |
| `802f7c2c` | `MonitorStrobeMode` | 52 |  | `strtol`, `I43_SetFlashTrigger` | in a table: `sMonitorSensorList` |
| `802f7c60` | `MonitorZoomTemp` | 444 | Texts: `Zoom CW`, `Zoom CCW` | `GpioGroupSet`, `_tx_thread_sleep`, `scanf`, `Printf_B` | in a table: `sMonitorSensorList` |
| `802f7e1c` | `MonitorFocusTemp` | 436 | Texts: `EdgeX - %d;  EdgeY - %d`, `Focus HP : %d` | `_tx_thread_sleep`, `AppAfWinGetValues`, `Printf_B`, `AppGpioGet`, `scanf` +1 | in a table: `sMonitorSensorList` |
| `802f7fd0` | `MonitorSonySpSend` | 172 | Texts: `%i%i%i`, `Sending TG burst - 0x%4x 0x%4x 0x%4x` | `sscanf`, `Printf_B`, `SpWrite` | in a table: `sMonitorSensorList` |
| `802f807c` | `MonitorJTest` | 192 | Texts: `EdgeX - %d;  EdgeY - %d` | `AppAfWinGetValues`, `_tx_thread_sleep`, `Printf_B`, `scanf` | in a table: `sMonitorSensorList` |
| `802f813c` | `MonitorJFaf` | 84 |  | `sscanf`, `I43_SetParam` | in a table: `sMonitorSensorList` |
| `802f8190` | `SonyTgNormalDllPhase` | 1276 |  | `SpWrite`, `SpSendImmediate` | `MonitorSonyPhase` |
| `802f868c` | `MonitorSonyPhase` | 1584 | Texts: `Change TAP from %d %d to`, `%d %d`, `Current Phases:` +3. Data: `uwSignalTap.0`, `IPC_GetUpdateState` | `Printf_B`, `scanf`, `SonyTgNormalDllPhase`, `SpWrite`, `SpSendImmediate` | in a table: `sMonitorSensorList` |
| `802f8cbc` | `MonitorSingleZoom` | 204 | Texts: `start`, `Z %d`, `stop` | `sscanf`, `MonitorTimeCheck`, `MoveZoomMotor`, `GpioGroupGet`, `TimingMarkF` | in a table: `sMonitorSensorList` |
| `802f8d88` | `EndianChangeForSP` | 76 |  | — | `MDSendCommand` |
| `802f8dd4` | `UShortTo2ByteForSP` | 20 |  | — | `MDSendCommand` |
| `802f8de8` | `MDSendCommand` | 112 |  | `EndianChangeForSP`, `UShortTo2ByteForSP`, `SpWrite`, `SpSendImmediate`, `TopplyDlcdCSReset` | `LensInit`, `MonitorZoom`, `MonitorIris`, `MonitorFocus` |
| `802f8e58` | `LensInit` | 440 | Texts: `LensEvent`. Data: `txLensEvent` | `I43_SelectGPIOEx`, `_tx_event_flags_create`, `SpOpen`, `OsThreadSleepMS`, `I43_SetGPIOEx` +1 | `MonitorZoom`, `MonitorIris`, `MonitorFocus` |
| `802f9010` | `MonitorZoom` | 216 | Texts: `%d %d`. Data: `bLensFirst` | `sscanf`, `MDSendCommand`, `OsThreadSleepMS`, `LensInit` | in a table: `sMonitorSensorList` |
| `802f90e8` | `MonitorShutter` | 336 | Texts: `%d %d`. Data: `bLensFirst` | `sscanf`, `I43_SetGPIOEx`, `OsThreadSleepMS` | in a table: `sMonitorSensorList` |
| `802f9238` | `MonitorIris` | 168 | Texts: `%d %d`. Data: `bLensFirst` | `sscanf`, `MDSendCommand`, `OsThreadSleepMS`, `LensInit` | in a table: `sMonitorSensorList` |
| `802f92e0` | `MonitorFocus` | 344 | Texts: `%d %d`, `Somehow, the number below 2 doesn't work ...`. Data: `bLensFirst` | `sscanf`, `MDSendCommand`, `OsThreadSleepMS`, `I43_GetGPIOEx`, `Printf_B` +1 | in a table: `sMonitorSensorList` |
| `802f9438` | `MonitorSensorSetTestPixel` | 136 | Texts: `%x%x%x%x%x` | `sscanf`, `SensorSetTestPixel` | in a table: `sMonitorSensorList` |
| `802f94c0` | `MonitorSetSensorWindow` | 160 | Texts: `%x%d%d%d%d` | `sscanf`, `I43_SetSensorWindow` | `PowerInitCfg` |
| `802f9560` | `MonitorSetImageSize` | 132 | Texts: `%x%d%d`, `I43_SetImageSize( 0x%x, %d, %d )` | `sscanf`, `Printf_B`, `I43_SetImageSize` | in a table: `sMonitorSensorList` |
| `802f95e4` | `MonitorSetYuvExtension` | 132 | Texts: `%x%d%d`, `I43_SetYuvExtension( 0x%x, %d, %d )` | `sscanf`, `Printf_B`, `I43_SetYuvExtension` | in a table: `sMonitorSensorList` |
| `802f9668` | `MonitorGetSymbol` | 1148 | Texts: `%c %s`, `.LC`, `%2d. %s` +1. Data: `AppSetParamArray` | `memset`, `strcpy`, `strupr`, `sscanf`, `strncmp` +3 | `MonitorGetSymbolAddress` |

## Zcam/Zmisc/Monitor/SymbolUtils.c

1 function, `802f9ae4` to `802f9ae4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802f9ae4` | `MonitorGetSymbolAddress` | 1124 | Texts: `Please resolve ambiguity (0=exit):`, `A:\Main.sort.txt`, `Error opening A:\Main.sort.txt` +1. Data: `spbyMapBuffer`, `sulMapBufferSize` | `strrchr`, `sscanf`, `MonitorGetSymbol`, `Printf_B`, `scanf` +9 | `MonitorFuncCall`, `MonitorReadVarEx`, `MonitorWriteVar`, `ParseMemoryProtectionParams` |

## Between Zcam/Zmisc/Monitor/SymbolUtils.c and Zcam/Zmisc/Monitor/Basic.c

36 functions, `802f9f48` to `802fc14c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802f9f48` | `MonitorList` | 336 | Texts: `%s -- %s`. Data: `sMonitorFunctionList` | `memset`, `sscanf`, `Printf_B` | `MonitorHelp` |
| `802fa098` | `MonitorHelp` | 480 | Texts: `"%s" is not recognized as an internal command. U…`, `Usage: %s %s`. Data: `uiMonitorListCount`, `sMonitorFunctionList` | `strlen`, `Printf_B`, `MonitorList` | `MonitorSelectModeConfig` |
| `802fa278` | `MonitorQuit` | 8 | Empty: does nothing | — | in a table: `sMonitorDefaultList` |
| `802fa280` | `MonitorPrompt` | 28 | Short; only call is to `strncpy`. Data: `szPrompt` | `strncpy` | `MonitorSetMedia`, `MonitorMount`, `MonitorMountX`, `MonitorCd` |
| `802fa29c` | `MonitorPreParse` | 516 | Texts: `rep`. Data: `strcpy`, `szLastCommand.0` | `strlen`, `strcpy`, `strcmp` | `MonitorMain`, `MonitorCommandFileCreate` |
| `802fa4a0` | `MonitorCommandGet` | 260 | Texts: `UART Monitor will be closed`, `Failed to get command string (%d)`. Data: `_libc_data` | `fgets`, `DebugGetMonitorType`, `UartGetUserId`, `clearerr`, `rewind` +1 | `MonitorMain`, `MonitorCommandFileCreate` |
| `802fa5a4` | `MonitorParseAndExec` | 712 | Texts: `MonitorExecCmd`. Data: `sMonitorFunctionList` | `sscanf`, `OsThreadCreateEx` | `MonitorParse` |
| `802fa86c` | `MonitorParse` | 348 | Texts: `%s>`, `%s is not recognized as an internal command`. Data: `szPrompt`, `txScratchpadThread.0` | `Printf_B`, `MonitorParseAndExec`, `sscanf` | `I43_MonitorCmd`, `MonitorMountDram`, `MonitorMain`, `MonitorRepeat`, `MonitorCommandFileExecute` +2 |
| `802fa9c8` | `MonitorMain` | 132 | Data: `monitor_thread_ptr_exit`, `monitor_thread_flag` | `MonitorCommandGet`, `MonitorPreParse`, `MonitorParse` | via pointer: `MonitorInit` |
| `802faa4c` | `MonitorRepeat` | 420 | Calls through a pointer | `sscanf`, `MonitorParse`, `OsThreadSleepMS`, `strlen` | in a table: `sMonitorDefaultList` |
| `802fabf0` | `MonitorRegisterFunctions` | 60 | Data: `uiMonitorListCount`, `sMonitorFunctionList` | — | `MonitorInit`, `AppMonitorRegisterFunctions` |
| `802fac2c` | `MonitorInit` | 216 | Texts: `MON`, `%s>`, `Monitor`. Data: `sMonitorDefaultList`, `szPrompt`, `uiMonitorListCount` +1 | `MonitorRegisterFunctions`, `Printf_B`, `DebugGetMonitorType`, `OsThreadCreateStatic` | `AppInitMisc` |
| `802fad04` | `MonitorSum` | 60 |  | `sscanf`, `I43_SetUsbMode` | in a table: `sMonitorBasic` |
| `802fad40` | `MonitorDlcd` | 432 | Calls through a pointer | `sscanf`, `HceIsCamonG`, `I43_GetParam`, `I43_SetGPIOEx`, `HceGetLcdType` +4 | `MonitorPowerConfig_IdleModeNoDac`, `MonitorPowerConfig_IdleCpuMmuKernelUart`, `MonitorPowerConfig_IdleCpuMmuKernel`, `MonitorPowerConfig_ViewNoDac`, `MonitorPowerConfig_ViewDist` +9 |
| `802faef0` | `MonitorNtsc` | 444 |  | `HceIsCamonG`, `I43_GetParam`, `I43_SetGPIOEx`, `HceGetLcdType`, `HceDlcdUninit` +4 | in a table: `sMonitorBasic` |
| `802fb0ac` | `MonitorPal` | 444 |  | `HceIsCamonG`, `I43_GetParam`, `I43_SetGPIOEx`, `HceGetLcdType`, `HceDlcdUninit` +4 | in a table: `sMonitorBasic` |
| `802fb268` | `MonitorHd` | 68 |  | `HceGetLcdType`, `HceDlcdUninit`, `I43_SetVideoFormat` | in a table: `sMonitorBasic` |
| `802fb2ac` | `MonitorHdFormat` | 84 |  | `sscanf`, `DisplayGetHandle`, `DisplaySetCaps` | in a table: `sMonitorBasic` |
| `802fb300` | `MonitorSetParam` | 124 | Texts: `%x %d`, `I43_SetParamLong(0x%x, %d)` | `sscanf`, `Printf_B`, `I43_SetParamLong` | `PowerInitCfg`, `MonitorPowerConfig_ViewDist` |
| `802fb37c` | `MonitorGetParam` | 92 | Texts: `0x%X = 0x%X` | `sscanf`, `I43_GetParamLong`, `Printf_B` | in a table: `sMonitorBasic` |
| `802fb3d8` | `MonitorSetMode` | 380 | Texts: `current mode is 0x%02X`, `cedwedd`, `cewf`. Data: `bFirst.9`, `ulDefaultAwbHorGridSize.10`, `ulDefaultAwbVerGridSize.11` +2 | `sscanf`, `I43_SetMode`, `AppGetStatus`, `Printf_B`, `I43_SetParamLong` +2 | `MonitorPowerConfig_ViewNoDac`, `MonitorPowerConfig_ViewDist`, `MonitorPowerConfig_Mpeg4RecNoAudNoDvs`, `MonitorPowerConfig_Mpeg4RecNoAudDvs`, `MonitorPowerConfig_Mpeg4RecAudNoDvs` +6 |
| `802fb554` | `MonitorSelectModeConfig` | 500 | Texts: `%s %s`, `Selected for mode type %s configuration "%s".`, `NOP` +11. Data: `_libc_data` | `sscanf`, `Printf_B`, `strcmp`, `I43_SelectModeConfig`, `fwrite` +2 | in a table: `sMonitorBasic` |
| `802fb748` | `MonitorSmdbDump` | 396 | Texts: `%s %s %s`, `NOP`, `VIEW` +7. Data: `_libc_data` | `sscanf`, `SmdbDumpDb`, `strcmp`, `fprintf`, `SmdbDumpSlotMac` | in a table: `sMonitorBasic` |
| `802fb8d4` | `MonitorViewDlcd` | 108 |  | `MonitorSetMode`, `OsThreadSleepMS`, `MonitorDlcd` | in a table: `sMonitorBasic` |
| `802fb940` | `MonitorConfigCapture` | 128 | Texts: `%d %d`, `ulConfig(0x%x), ulOperand(0x%x)` | `sscanf`, `Printf_B`, `AppConfigCapture` | `MonitorPowerConfig_Mpeg4RecNoAudDvs`, `MonitorPowerConfig_Mpeg4RecAudDvs` |
| `802fb9c0` | `MonitorConfigMovie` | 68 | Texts: `%d %d` | `sscanf`, `AppConfigMovie` | in a table: `sMonitorBasic` |
| `802fba04` | `MonitorConfigPreview` | 68 | Texts: `%d %d` | `sscanf`, `AppConfigPreview` | in a table: `sMonitorBasic` |
| `802fba48` | `MonitorDumpThreadTable` | 64 |  | `sscanf`, `OsDumpThreadTable` | via pointer: `MonitorDumpThreadTableCop` |
| `802fba88` | `MonitorThreadResetCounters` | 16 | Short; only call is to `OsThreadResetCounters` | `OsThreadResetCounters` | in a table: `sMonitorBasic` |
| `802fba98` | `MonitorDumpThreadXTable` | 540 | Texts: `Thread Name             Pri Status          Run …`, `-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=…`, `%-16s` +3. Data: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_libc_data` +1 | `READ_HW_VER_C10`, `fwrite`, `OsThreadStackUsage`, `fprintf`, `OsThreadDecodeState` +1 | via pointer: `MonitorDumpThreadXTableCop` |
| `802fbcb4` | `MonitorDumpTimerTable` | 16 | Short; only call is to `OsDumpTimerTable` | `OsDumpTimerTable` | via pointer: `MonitorDumpTimerTableCop` |
| `802fbcc4` | `MonitorDumpQueueTable` | 16 | Short; only call is to `OsSysDumpQueueTable` | `OsSysDumpQueueTable` | via pointer: `MonitorDumpQueueTableCop` |
| `802fbcd4` | `MonitorDumpQueueInfo` | 1084 | Texts: `Queue Information: %s`, `-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=…`, `Suspended Threads: (%d Thread%c)` +5. Data: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_queue_created_ptr` +1 | `READ_HW_VER_C10`, `sscanf`, `fprintf`, `fwrite`, `fputc` | via pointer: `MonitorDumpQueueInfoCop` |
| `802fc110` | `MonitorDumpEventTable` | 16 | Short; only call is to `OsSysDumpEventTable` | `OsSysDumpEventTable` | via pointer: `MonitorDumpEventTableCop` |
| `802fc120` | `MonitorDumpSemaphoreMutexTable` | 44 |  | `OsSysDumpMutexTable`, `OsSysDumpSemaphoreTable` | via pointer: `MonitorDumpSemaphoreMutexTableCop` |
| `802fc14c` | `MonitorDumpIsrTable` | 16 | Short; only call is to `OsSysDumpIsrTable` | `OsSysDumpIsrTable` | in a table: `sMonitorBasic` |

## Zcam/Zmisc/Monitor/Basic.c

55 functions, `802fc15c` to `802ff79c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802fc15c` | `HoldBlockBuffer` | 480 | Texts: `Holding block to index %d:`, `psBlock: %d %d %d %d %d %d 0x%X`, `To 0x%x`. Data: `_libc_data`, `asDebugBlockBuffers`, `abyDebugBitsPerSample` | `Printf_B`, `fprintf`, `PoolAllocEx`, `memcpy` | — |
| `802fc33c` | `ReleaseBlockBuffer` | 108 | Texts: `Releasing block index %d:`. Data: `asDebugBlockBuffers` | `Printf_B`, `PoolFreeEx` | — |
| `802fc3a8` | `DumpBlockToFile` | 684 | Texts: `Dumping block:`, `psBlock: %d %d %d %d %d %d 0x%X`, `To %s`. Data: `_libc_data` | `AppMediaGetCurrentHandle`, `Printf_B`, `fprintf`, `PoolAllocEx`, `_fx_file_open` +5 | `DumpBlockIndexToFile` |
| `802fc654` | `ReadBlockFromFile` | 632 | Texts: `Try open %s`, `Reading into block:`, `psBlock: %d %d %d %d %d %d 0x%X` +1. Data: `_libc_data` | `AppMediaGetCurrentHandle`, `PoolAllocEx`, `Printf_B`, `_fx_file_open`, `fprintf` +3 | — |
| `802fc8cc` | `DumpBlockIndexToFile` | 64 | Data: `abyDebugBitsPerSample`, `asDebugBlockBuffers` | `DumpBlockToFile` | — |
| `802fc90c` | `BufferDump` | 200 | Texts: `c 0x%x %d` | `sprintf`, `MonitorDump`, `fprintf`, `fputc` | — |
| `802fc9d4` | `MonitorPlayerDump` | 16 | Short; only call is to `BrowseMpeg4Debug` | `BrowseMpeg4Debug` | in a table: `sMonitorBasic` |
| `802fc9e4` | `MonitorFuncCall` | 1668 | Calls a function at a chosen address. Texts: `No parameters were specified`, `Wrong number of arguments.`, `Function matching '%s' was not found.` +1. Data: `DcuSlotMachineSwitchToPage` | `memset`, `Printf_B`, `sscanf`, `strncmp`, `MonitorGetSymbolAddress` +3 | in a table: `sMonitorBasic` |
| `802fd068` | `MonitorReadGppRam` | 116 | Texts: `0x%X = 0x%X` | `sscanf`, `Printf_B` | in a table: `sMonitorBasic` |
| `802fd0dc` | `MonitorGetStatusRegister` | 88 | Texts: `SR1: %04X`, `SR2: %04X` | `I43_QueryStatus`, `Printf_B` | in a table: `sMonitorBasic` |
| `802fd134` | `MonitorCguStat` | 64 |  | `CguPrintStatistics` | in a table: `sMonitorBasic` |
| `802fd174` | `MipsSingleTest` | 132 | Data: `gulChipFreq` | `_tx_counter_get` | `MipsTest` |
| `802fd1f8` | `MipsTest` | 188 | Texts: `Number of MIPS is %d.%02d`. Data: `_libc_data` | `MipsSingleTest`, `fprintf` | via pointer: `MonitorRunMipsTest` |
| `802fd2b4` | `MonitorRunMipsTest` | 196 | Texts: `MIPS test will run on %d million operations...`, `MipsTest`. Data: `_libc_data` | `sscanf`, `fprintf`, `OsThreadCreateEx` | via pointer: `MonitorRunMipsTestCop` |
| `802fd378` | `MonitorRunMipsTestCop` | 24 | Short; only call is to `RunUtilityThreadOnCop` | `RunUtilityThreadOnCop` | in a table: `sMonitorBasic` |
| `802fd390` | `MonitorCpuLoad` | 160 | Texts: `CPU load checker started. Type 'cpu' again to ge…`. Data: `bFirst.8` | `sscanf`, `Printf_B`, `OsSysDumpCpuLoad`, `OsSysCheckRunCpuTest` | in a table: `sMonitorBasic` |
| `802fd430` | `MonitorVersion` | 16 | Short; only call is to `AppPrintVersion` | `AppPrintVersion` | in a table: `sMonitorBasic` |
| `802fd440` | `MonitorSetCurrentImage` | 60 |  | `sscanf`, `I43_SetCurrentImage` | `MonitorPowerConfig_PlayMovie` |
| `802fd47c` | `MonitorProfiler` | 20 | Short; only call is to `Printf_B`. Texts: `Please define PROFILER in order to profile` | `Printf_B` | in a table: `sMonitorBasic` |
| `802fd490` | `MonitorCommandFileCreate` | 852 | Texts: `Command file name was not specified.`, `B:\`, `Command file %s could not be created.` +11 | `Printf_B`, `strcat`, `AppResourceGetPath`, `_fx_file_delete`, `_fx_file_create` +8 | in a table: `sMonitorBasic` |
| `802fd7e4` | `MonitorCommandFileExecute` | 652 | Texts: `Command file name was not specified.`, `B:\`, `Command file %s could not be opened.` +3 | `Printf_B`, `strcat`, `AppResourceGetPath`, `_fx_directory_information_get`, `_fx_file_open` +5 | in a table: `sMonitorBasic` |
| `802fda70` | `MonitorDelay` | 68 |  | `sscanf`, `OsThreadSleepMS` | in a table: `sMonitorBasic` |
| `802fdab4` | `MonitorWavPlay` | 84 |  | `sscanf`, `AppMediaGetCurrentHandle`, `ApsWavPlay` | in a table: `sMonitorBasic` |
| `802fdb08` | `MonitorMp3Play` | 20 | Short; only call is to `AppRecordPlayAudio` | `AppRecordPlayAudio` | in a table: `sMonitorBasic` |
| `802fdb1c` | `MonitorPlaybackClipCmd` | 68 | Texts: `%d %d` | `sscanf`, `AppPlaybackClipCmd` | `MonitorPowerConfig_PlayMovie` |
| `802fdb60` | `MonitorMpeg4Video` | 72 |  | `I43_ConfigCapture` | in a table: `sMonitorBasic` |
| `802fdba8` | `MonitorWmvVideo` | 72 |  | `I43_ConfigCapture` | in a table: `sMonitorBasic` |
| `802fdbf0` | `MonitorWmvmVideo` | 72 |  | `I43_ConfigCapture` | in a table: `sMonitorBasic` |
| `802fdc38` | `MonitorMp4Video` | 72 |  | `I43_ConfigCapture` | in a table: `sMonitorBasic` |
| `802fdc80` | `MonitorH264Video` | 72 |  | `I43_ConfigCapture` | in a table: `sMonitorBasic` |
| `802fdcc8` | `MonitorVisbus` | 984 | Texts: `%c %d`, `This VISBUS mode is currently unsupported...`, `0x%08X <- 0x%08X (%d)` +5. Data: `_libc_data` | `sscanf`, `Printf_B`, `fprintf` | in a table: `sMonitorBasic` |
| `802fe0a0` | `TapeProc` | 140 | Data: `txTapeEvents` | `DirectMovieGetGraphDefaultProc`, `_tx_event_flags_set` | via pointer: `MonitorTapeRecorder` |
| `802fe12c` | `MonitorTapeRecorder` | 1016 | Texts: `%s %d`, `wav`, `wma` +7. Data: `uiAppDcfNumberingMode`, `txTapeEvents`, `szPreparedMsg` +1 | `AppMediaGetCurrentHandle`, `sscanf`, `strcmp`, `ApsAvLoadCopCodeBuf`, `HceSetAudioCode` +16 | in a table: `sMonitorBasic` |
| `802fe524` | `MonitorGetLastError` | 56 | Texts: `LastError %d` | `LastErrorGet`, `Printf_B` | in a table: `sMonitorBasic` |
| `802fe55c` | `MonitorPhotoFrame` | 132 | Texts: `%d %s %d` | `sscanf`, `I43_PipAddPhotoFrame` | in a table: `sMonitorBasic` |
| `802fe5e0` | `MonitorTestPtpDb` | 148 | Texts: `Righty then!`, `Setting profile to %d`, `OK, Initializing` | `Printf_B`, `sscanf`, `PtpDbSetProfile`, `PtpDbInit` | — |
| `802fe674` | `MonitorPtpDbSetProfile` | 60 |  | `sscanf`, `PtpDbSetProfile` | — |
| `802fe6b0` | `MonitorDumpPtpDb` | 16 | Short; only call is to `PtpDbDump` | `PtpDbDump` | — |
| `802fe6c0` | `MonitorReadRegisterShadow` | 88 | Texts: `0x%x - %d` | `sscanf`, `IpDebugGetRegister`, `Printf_B` | in a table: `sMonitorBasic` |
| `802fe718` | `MonitorWriteRegisterShadow` | 68 | Texts: `%x %x` | `sscanf`, `IpDebugSetRegister` | in a table: `sMonitorBasic` |
| `802fe75c` | `MonitorC2CCalibrate` | 1616 | Texts: `-delay`, `-vsync`, `RAW READY` +6. Data: `VideoTimeout`, `AppSetParamLong` | `strtok`, `SensorGetFields`, `strcmp`, `strtol`, `I43_SetParam` +11 | in a table: `sMonitorBasic` |
| `802fedac` | `MonitorImageSize` | 112 | Texts: `%X %d %d`, `image size %X %d %d` | `sscanf`, `AppSetImageSize`, `Printf_B` | `MonitorPowerConfig_ViewNoDac`, `MonitorPowerConfig_ViewDist`, `MonitorPowerConfig_Mpeg4RecNoAudNoDvs`, `MonitorPowerConfig_Mpeg4RecNoAudDvs`, `MonitorPowerConfig_Mpeg4RecAudNoDvs` +3 |
| `802fee1c` | `MonitorDumpThreadTableCop` | 24 | Short; only call is to `RunUtilityThreadOnCop` | `RunUtilityThreadOnCop` | in a table: `sMonitorBasic` |
| `802fee34` | `MonitorThreadResetCountersCop` | 24 | Short; only call is to `RunUtilityThreadOnCop` | `RunUtilityThreadOnCop` | in a table: `sMonitorBasic` |
| `802fee4c` | `MonitorDumpThreadXTableCop` | 24 | Short; only call is to `RunUtilityThreadOnCop` | `RunUtilityThreadOnCop` | in a table: `sMonitorBasic` |
| `802fee64` | `MonitorDumpTimerTableCop` | 24 | Short; only call is to `RunUtilityThreadOnCop` | `RunUtilityThreadOnCop` | in a table: `sMonitorBasic` |
| `802fee7c` | `MonitorDumpQueueTableCop` | 24 | Short; only call is to `RunUtilityThreadOnCop` | `RunUtilityThreadOnCop` | in a table: `sMonitorBasic` |
| `802fee94` | `MonitorDumpQueueInfoCop` | 24 | Short; only call is to `RunUtilityThreadOnCop` | `RunUtilityThreadOnCop` | in a table: `sMonitorBasic` |
| `802feeac` | `MonitorDumpEventTableCop` | 24 | Short; only call is to `RunUtilityThreadOnCop` | `RunUtilityThreadOnCop` | in a table: `sMonitorBasic` |
| `802feec4` | `MonitorDumpSemaphoreMutexTableCop` | 24 | Short; only call is to `RunUtilityThreadOnCop` | `RunUtilityThreadOnCop` | in a table: `sMonitorBasic` |
| `802feedc` | `MonitorTimingVisIsr` | 24 | Short; only call is to `TimingMark`. Texts: `---VIS---` | `TimingMark` | via pointer: `MonitorTimeCheck` |
| `802feef4` | `MonitorTimeCheck` | 1676 | Texts: `\Timing.srp`, `\Timing.log`, `srp` +21. Data: `uiOnStatus.7`, `AppGetParamLong`, `TimingCreateTimeScript` +1 | `strlen`, `PoolAllocEx`, `strcpy`, `strtok`, `strcmp` +15 | `MonitorSingleZoom`, `MonitorPowerConsumptionGo` |
| `802ff580` | `MonitorReadFs` | 384 | Texts: `MonitorReadFs Alloc : Error`, `I:\rfstest.bin`, `MonitorReadFs : Done` +2 | `PoolAllocEx`, `DirectFsFileOpen`, `DirectFsFileRead`, `OsThreadSleepMS`, `PoolFreeEx` +2 | in a table: `sMonitorBasic` |
| `802ff700` | `MonitorEnStat` | 156 | Texts: `MASK:`, `0x%08X 0x%08X 0x%08X`, `0x%08X`. Data: `ulCguUnitMask` | `Printf_B`, `CguUnitGetEnabled`, `OsThreadSleepMS` | in a table: `sMonitorBasic` |
| `802ff79c` | `MonitorWriteFs` | 476 | Texts: `I:\wfstest1.bin`, `MonitorWriteFs Write :  Error`, `MonitorWriteFs : Done` +2 | `PoolAllocEx`, `DirectFsFileOpen`, `OsThreadSleepMS`, `DirectFsFileWrite`, `Printf_B` +2 | in a table: `sMonitorBasic` |

## Between Zcam/Zmisc/Monitor/Basic.c and Zcam/Zmisc/Monitor/Memory.c

26 functions, `802ff978` to `80300fa0`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802ff978` | `MonitorCguConfigEnable` | 756 | Texts: `%x %d %d`, `Not a valid clock id: 0x%X`, `Achieved frequency in Hz: %d` +3 | `sscanf`, `Printf_B`, `CguClkConfig`, `CguClkSetEnabled`, `GpioGroupSelect` +6 | in a table: `sMonitorBasic` |
| `802ffc6c` | `MonitorCguDisable` | 68 |  | `sscanf`, `CguClkSetEnabled` | in a table: `sMonitorBasic` |
| `802ffcb0` | `MonitorReadRingOsc` | 356 | Texts: `RO %u counter = %u`. Data: `gulChipFreq`, `ulOscCounts.5`, `ulOscPrevCounts.6` | `sscanf`, `_tx_thread_interrupt_control`, `Printf_B` | in a table: `sMonitorBasic` |
| `802ffe14` | `MonitorTlb` | 48 |  | `strtol`, `tlb_map_zero` | in a table: `sMonitorBasic` |
| `802ffe44` | `MonitorRecorderSetGop` | 92 | Texts: `MonitorRecorderSetGop %d` | `sscanf`, `StillMpeg4SetParam`, `Printf_B` | in a table: `sMonitorBasic` |
| `802ffea0` | `MonitorRecorderSetMaxBFrames` | 92 | Texts: `MonitorRecorderSetMaxBFrames %d` | `sscanf`, `StillMpeg4SetParam`, `Printf_B` | in a table: `sMonitorBasic` |
| `802ffefc` | `MonitorMovieTimeMarkStart` | 48 |  | `TimingAllocate`, `TimingStart` | in a table: `sMonitorBasic` |
| `802fff2c` | `MonitorMovieTimeMarkStop` | 176 | Texts: `[PP] - Start`, `[PP] - Stop`, `[VC] - Start` +7 | `TimingStop`, `TimingDumpStat`, `TimingFree` | in a table: `sMonitorBasic` |
| `802fffdc` | `MonitorPowerConsumptionGo` | 580 | Texts: `Configured to XLGPIO %d!`, `PWRC end`, `stop -nodump -logname pwrc%03d.log` +10. Data: `uiXlGpio.4`, `uiLogNumber.3`, `MonitorFuncCall` | `sscanf`, `Printf_B`, `GpioGroupConfig`, `GpioGroupSelect`, `GpioGroupSet` +4 | — |
| `80300220` | `MonitorPowerStateTime` | 64 |  | `AppMediaGetHandle`, `PowerStateTime` | in a table: `sMonitorBasic` |
| `80300260` | `MonitorGetCurrentImageIndices` | 328 | Texts: `Current Image Indices %d %d`, `Time: %d counts %.3f ms` | `_tx_counter_get`, `I43_GetCurrentImageIndices`, `Printf_B`, `__floatsidf`, `__divdf3` +1 | in a table: `sMonitorBasic` |
| `803003a8` | `MonitorGetCurrentImage` | 84 | Texts: `Current Image Index %d` | `sscanf`, `I43_GetCurrentImage`, `Printf_B` | in a table: `sMonitorBasic` |
| `803003fc` | `MonitorAddMultiConfig` | 136 | Texts: `Error: can not add UsbMode %d`, `Config value = %d.` | `sscanf`, `AppUsbMultiAddConfiguration`, `Printf_B` | in a table: `sMonitorBasic` |
| `80300484` | `MonitorVScalerTest` | 328 | Texts: `height : %d`. Data: `tempStruct.1`, `tempStruct.0`, `tempArray.2` | `I43_SetImageProcessingEnable`, `sscanf`, `Printf_B`, `I43_SetImageProcessing` | in a table: `sMonitorBasic` |
| `803005cc` | `GetAddrWidth` | 136 |  | — | `MonitorWriteLongEx`, `MonitorReadLongEx` |
| `80300654` | `MonitorWriteLongEx` | 416 | Texts: `%X %s`. Data: `VideoTimeout` | `sscanf`, `strncmp`, `strlen`, `GetAddrWidth`, `strtol` | `MonitorWriteLong`, `MonitorWriteVar` |
| `803007f4` | `MonitorWriteLong` | 16 | Short; only call is to `MonitorWriteLongEx` | `MonitorWriteLongEx` | in a table: `sMonitorMemory` |
| `80300804` | `MonitorReadLongEx` | 520 | Texts: `%X %s`, `0x%X = 0x%X`, `dec` +3 | `sscanf`, `GetAddrWidth`, `Printf_B`, `strcmp` | `MonitorReadLong`, `MonitorReadVarEx`, `MonitorWriteVar` |
| `80300a0c` | `MonitorReadLong` | 16 | Short; only call is to `MonitorReadLongEx` | `MonitorReadLongEx` | in a table: `sMonitorMemory` |
| `80300a1c` | `MonitorFill` | 100 | Texts: `%x %d %d` | `sscanf` | in a table: `sMonitorMemory` |
| `80300a80` | `MonitorReadVarEx` | 476 | Texts: `Wrong number of arguments.`, `%s %d %d`, `%s %s %d %d` +2 | `memset`, `Printf_B`, `sscanf`, `MonitorGetSymbolAddress`, `sprintf` +1 | `MonitorReadVar` |
| `80300c5c` | `MonitorReadVar` | 16 | Short; only call is to `MonitorReadVarEx` | `MonitorReadVarEx` | in a table: `sMonitorMemory` |
| `80300c6c` | `MonitorWriteVar` | 468 | Texts: `Wrong number of arguments.`, `%s %s %d %d`, `Variable matching '%s' was not found!!!` +1 | `memset`, `Printf_B`, `sscanf`, `MonitorGetSymbolAddress`, `sprintf` +2 | in a table: `sMonitorMemory` |
| `80300e40` | `MemoryDump` | 284 | Texts: `%02X`. Data: `_libc_data` | `fprintf`, `fputc` | `MonitorFlashRead`, `MonitorNandSsfdcReadPhysical`, `MonitorMsReadPhysical`, `MonitorNorReadPhysical`, `MonitorDumpX` +2 |
| `80300f5c` | `MonitorDumpX` | 68 | Texts: `%x %x` | `sscanf`, `MemoryDump` | in a table: `sMonitorMemory` |
| `80300fa0` | `MonitorDump` | 148 | Texts: `%c %i %i` | `sscanf`, `MemoryDump` | `BufferDump` |

## Zcam/Zmisc/Monitor/Memory.c

4 functions, `80301034` to `80301308`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80301034` | `MonitorMaxAlloc` | 404 | Texts: `Managed to allocate - %d bytes`, `Global Counter = %d`, `Small Global Counter = %d`. Data: `hGlobalPool`, `hSmallGlobalPool` | `sscanf`, `PoolFreeEx`, `PoolAllocEx`, `Printf_B` | in a table: `sMonitorMemory` |
| `803011c8` | `MonitorPoolDump` | 188 | Data: `hGlobalPool`, `hSmallGlobalPool` | `sscanf`, `PoolDumpAll`, `PoolDump` | in a table: `sMonitorMemory` |
| `80301284` | `MonitorPoolInfoDump` | 132 | Texts: `%d %d` | `PoolInfoDump`, `sscanf` | in a table: `sMonitorMemory` |
| `80301308` | `MonitorFileDump` | 352 | Texts: `%d%d%s`, `Creating %s from 0x%x for %d bytes` | `AppMediaGetCurrentHandle`, `sscanf`, `Printf_B`, `_fx_file_delete`, `_fx_file_create` +6 | in a table: `sMonitorMemory` |

## Between Zcam/Zmisc/Monitor/Memory.c and Zcam/Zmisc/Monitor/Sdio.c

13 functions, `80301468` to `8030214c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80301468` | `MonitorDramSize` | 156 | Texts: `Dram Size:`, `Cannot get dram attributes`, `%3d (0x%3.3X) MByte` +1 | `DcuGetDramAttributes`, `Printf_B` | in a table: `sMonitorMemory` |
| `80301504` | `MonitorPoolStartLeakDetection` | 48 | Texts: `Resetting leak detection` | `Printf_B`, `PoolLeakDetectResetAll` | in a table: `sMonitorMemory` |
| `80301534` | `MonitorPoolStopLeakDetection` | 16 | Short; only call is to `PoolDumpAll` | `PoolDumpAll` | in a table: `sMonitorMemory` |
| `80301544` | `ParseMemoryProtectionParams` | 1088 | Texts: `error: missing mandatory switch -buf <start_addr…`, `-cb`, `-type` +6. Data: `VideoTimeout` | `strtok`, `strcmp`, `sscanf`, `Printf_B`, `strncmp` +1 | `MonitorSetMemoryProtectionPA`, `MonitorSetMemoryProtectionVA` |
| `80301984` | `MonitorSetMemoryProtectionPA` | 248 | Texts: `Setting hardware memory protection for physical …` | `ParseMemoryProtectionParams`, `Printf_B`, `DcuMemoryProtectionSetHandler`, `DcuMemoryProtectionConfig`, `DcuMemoryProtectionEnable` | in a table: `sMonitorMemory` |
| `80301a7c` | `MonitorSetMemoryProtectionVA` | 248 | Texts: `Setting hardware memory protection for virtual a…` | `ParseMemoryProtectionParams`, `Printf_B`, `DcuMemoryProtectionSetHandler`, `DcuMemoryProtectionConfig`, `DcuMemoryProtectionEnable` | in a table: `sMonitorMemory` |
| `80301b74` | `MonitorDisableMemoryProtection` | 52 | Texts: `Disabling hardware memory protection` | `Printf_B`, `DcuMemoryProtectionEnable` | in a table: `sMonitorMemory` |
| `80301ba8` | `PrintData` | 408 | Data: `_libc_data` | `fprintf`, `fputc` | `MonitorSdioReadCIS`, `MonitorSdioReadMultiBytes`, `MonitorSdioReadMultiBlocks` |
| `80301d40` | `GetBlockSizeAddress` | 200 | Calls through a pointer | — | `SdioSetBlockSize`, `SdioGetBlockSize` |
| `80301e08` | `SdioSetBlockSize` | 244 | Texts: `Error!!`. Data: `uiFcuUnit` | `GetBlockSizeAddress`, `SdioWriteRegister`, `Printf_B` | `MonitorSdioWriteMultiBlocks`, `MonitorSdioReadMultiBlocks`, `MonitorSdioSetBlockSize` |
| `80301efc` | `SdioGetBlockSize` | 252 | Texts: `Error!!`. Data: `uiFcuUnit` | `GetBlockSizeAddress`, `SdioReadRegister`, `Printf_B` | `MonitorSdioGetBlockSize` |
| `80301ff8` | `MonitorSdioInit` | 340 | Texts: `%d %d`, `No memory exit`, `Memroy exit` +2. Data: `uiFcuUnit` | `sscanf`, `SdioInit`, `Printf_B`, `SdioWriteRegister` | in a table: `sMonitorSdio` |
| `8030214c` | `MonitorSdioReadInfo` | 920 | Texts: `Bus width:: SD 4BIT`, `Bus width:: SD 1BIT`, `Card Supports Direct Commands during data transf…` +13. Data: `uiFcuUnit`, `Reboot`, `ApsAviOpenFileRead` | `SdioReadRegister`, `Printf_B` | in a table: `sMonitorSdio` |

## Zcam/Zmisc/Monitor/Sdio.c

8 functions, `803024e4` to `80302d70`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `803024e4` | `MonitorSdioReadCIS` | 388 | Data: `uiFcuUnit` | `SdioGetBufferSize`, `PoolAllocEx`, `SdioReadRegister`, `SdioReadMultiRegisters`, `PoolFreeEx` +1 | in a table: `sMonitorSdio` |
| `80302668` | `MonitorSdioSwitchBus` | 320 | Texts: `Change SDIO card bus width to 1BIT`, `Change SDIO card bus width to 4BIT`, `error!!` +1. Data: `uiFcuUnit` | `sscanf`, `Printf_B`, `SdioWriteRegister`, `SdioSetProtocol` | in a table: `sMonitorSdio` |
| `803027a8` | `MonitorSdioWriteRegister` | 176 | Texts: `%d %x %d`, `Write Register>>`, `Function::%d  Address::0x%x  Value::0x%x`. Data: `uiFcuUnit` | `sscanf`, `SdioWriteRegister` | in a table: `sMonitorSdio` |
| `80302858` | `MonitorSdioReadRegister` | 168 | Texts: `%d %x`, `Read Register>>`, `Function::%d  Address::0x%x  Value::0x%x`. Data: `uiFcuUnit` | `sscanf`, `SdioReadRegister` | in a table: `sMonitorSdio` |
| `80302900` | `MonitorSdioWriteMultiBytes` | 332 | Texts: `%d %x %d %d`, `Function::%d  Address::0x%x  Size::%d  Value::%d…`, `Success to write multi bytes`. Data: `uiFcuUnit` | `sscanf`, `Printf_B`, `SdioGetBufferSize`, `PoolAllocEx`, `memset` +1 | in a table: `sMonitorSdio` |
| `80302a4c` | `MonitorSdioReadMultiBytes` | 336 | Texts: `%d %x %d`, `Function::%d  Address::0x%x  Size::%d`. Data: `uiFcuUnit` | `sscanf`, `Printf_B`, `SdioGetBufferSize`, `PoolAllocEx`, `SdioReadMultiRegisters` +2 | in a table: `sMonitorSdio` |
| `80302b9c` | `MonitorSdioWriteMultiBlocks` | 468 | Texts: `%d %x %d %d %d`, `Function::%d  Address::0x%x  Blocksize::%d  Coun…`, `fail to set block size` +1. Data: `uiFcuUnit` | `sscanf`, `Printf_B`, `SdioGetBufferSize`, `PoolAllocEx`, `memset` +2 | in a table: `sMonitorSdio` |
| `80302d70` | `MonitorSdioReadMultiBlocks` | 488 | Texts: `%d %x %d %d`, `Function::%d  Addr::0x%x  Blocksize::%d  Count::…`, `fail to set block size`. Data: `uiFcuUnit` | `sscanf`, `Printf_B`, `SdioGetBufferSize`, `PoolAllocEx`, `SdioSetBlockSize` +3 | in a table: `sMonitorSdio` |

## Between Zcam/Zmisc/Monitor/Sdio.c and Zcam/Zmisc/Monitor/Transcoder.c

4 functions, `80302f58` to `80303210`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80302f58` | `MonitorSdioSetBlockSize` | 148 | Texts: `%d %d`, `< Set Block Size >`, `Function::%d   Blocksize::%d` | `sscanf`, `SdioSetBlockSize` | in a table: `sMonitorSdio` |
| `80302fec` | `MonitorSdioGetBlockSize` | 144 | Texts: `< Get Block Size >`, `Function::%d   Blocksize::%d` | `sscanf`, `SdioGetBlockSize` | in a table: `sMonitorSdio` |
| `8030307c` | `MonitorSdioWait` | 404 | Texts: `interrupt 0x%X`, `>> Interrupt from function :: 1`, `>> Interrupt from function :: 2` +5. Data: `uiFcuUnit` | `SdioWait`, `SdioReadRegister`, `Printf_B` | in a table: `sMonitorSdio` |
| `80303210` | `TranscoderProc` | 184 |  | `DirectMovieGetGraphDefaultProc`, `AppSetStatusEvent` | via pointer: `MonitorTranscoderCapture` |

## Zcam/Zmisc/Monitor/Transcoder.c

18 functions, `803032c8` to `803041e0`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `803032c8` | `MonitorTranscoderCapture` | 1880 | Texts: `%d %s %d %d`, `Failed to run transcoder graph`, `TranscoderSetFileName has FAILED` +10. Data: `szTranscoderExtension`, `hTranscoderGraph`, `uiAppDcfNumberingMode` +23 | `AppMediaGetCurrentHandle`, `sscanf`, `AppDcfCreateFile`, `DirectMovieGetGraphStop`, `DirectMovieGetGraphDestroy` +28 | in a table: `sMonitorTranscoder` |
| `80303a20` | `MonitorTranscoderKill` | 108 | Data: `hTranscoderGraph` | `DirectMovieGetGraphStop`, `DirectMovieGetGraphDestroy` | in a table: `sMonitorTranscoder` |
| `80303a8c` | `MonitorTranscoderSetPSA` | 164 | Texts: `%d %d`, `Transcoder P search area set to %d X %d`. Data: `uiPVopMeRangeX`, `uiPVopMeRangeY` | `sscanf`, `Printf_B` | in a table: `sMonitorTranscoder` |
| `80303b30` | `MonitorTranscoderSetBSA` | 164 | Texts: `%d %d`, `Transcoder B search area set to %d X %d`. Data: `uiBVopMeRangeX`, `uiBVopMeRangeY` | `sscanf`, `Printf_B` | in a table: `sMonitorTranscoder` |
| `80303bd4` | `MonitorTranscoderSetGop` | 80 | Texts: `Transcoder gop set to %d`. Data: `uiTranscoderGop` | `sscanf`, `Printf_B` | in a table: `sMonitorTranscoder` |
| `80303c24` | `MonitorTranscoderSetMaxBFrame` | 76 | Texts: `Transcoder max b frames set to %d`. Data: `uiMaxBFrames` | `sscanf`, `Printf_B` | in a table: `sMonitorTranscoder` |
| `80303c70` | `MonitorTranscoderSetExt` | 76 | Texts: `Extension set to %s`. Data: `szTranscoderExtension` | `strcpy`, `Printf_B` | in a table: `sMonitorTranscoder` |
| `80303cbc` | `MonitorTranscoderSetVbr` | 184 | Texts: `%d %d %d`, `Unsupported scale value`, `Constant quality: %2d %2d %2d`. Data: `uiB`, `uiI`, `uiP` +1 | `sscanf`, `Printf_B` | in a table: `sMonitorTranscoder` |
| `80303d74` | `MonitorTranscoderSetQuant` | 184 | Texts: `%d %d %d`, `Unsupported scale value`, `Constant quant: %2d %2d %2d`. Data: `uiB`, `uiI`, `uiP` +1 | `sscanf`, `Printf_B` | in a table: `sMonitorTranscoder` |
| `80303e2c` | `MonitorTranscoderSetCbr` | 88 | Texts: `Constant bit rate %d`. Data: `uiTranscoderCompressionRatio`, `uiBrcMode` | `sscanf`, `Printf_B` | in a table: `sMonitorTranscoder` |
| `80303e84` | `MonitorTranscoderSetBrcWindow` | 76 | Texts: `Brc window size: %d`. Data: `uiBrcWindow` | `sscanf`, `Printf_B` | in a table: `sMonitorTranscoder` |
| `80303ed0` | `MonitorTranscoderSetConstType` | 148 | Texts: `Turn on const type`, `Turn off const type`. Data: `bConstType` | `sscanf`, `strcmp`, `Printf_B` | in a table: `sMonitorTranscoder` |
| `80303f64` | `MonitorTranscoderSetConversionRate` | 76 | Texts: `Conversion rate set to %d`. Data: `uiConversionRate` | `sscanf`, `Printf_B` | in a table: `sMonitorTranscoder` |
| `80303fb0` | `MonitorTranscoderStabilizerEnable` | 144 | Texts: `Stabilization %s`, `Off`. Data: `bStabilization` | `sscanf`, `strcmp`, `Printf_B` | in a table: `sMonitorTranscoder` |
| `80304040` | `MonitorTranscoderMode` | 136 | Texts: `stab`, `Normal`, `Transcoder mode %s` +1. Data: `uiTranscoderMode` | `sscanf`, `strcmp`, `Printf_B` | in a table: `sMonitorTranscoder` |
| `803040c8` | `MonitorTranscoderSetBrcLevel` | 68 | Texts: `Transcoder brc level control: %d`. Data: `uiBrcLevel` | `strtol`, `Printf_B` | in a table: `sMonitorTranscoder` |
| `8030410c` | `AudioTranscoderProc` | 212 | Data: `txAudioTransEvents` | `DirectMovieGetGraphDefaultProc`, `AppSetStatusEvent`, `_tx_event_flags_set` | via pointer: `MonitorAudioTranscoderCapture` |
| `803041e0` | `MonitorAudioTranscoderCapture` | 1268 | Texts: `%d %s %s %d %d`, `wma`, `wav` +15. Data: `szOutAudioTranscoderExtension`, `szInAudioTranscoderExtension`, `uiAppDcfNumberingMode` +4 | `AppMediaGetCurrentHandle`, `sscanf`, `strcmp`, `AppDcfCreateFile`, `Printf_B` +16 | in a table: `sMonitorTranscoder` |

## Between Zcam/Zmisc/Monitor/Transcoder.c and Zcam/Zmisc/Monitor/MonitorCache.c

5 functions, `803046d4` to `803048e8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `803046d4` | `MonitorTranscoderSetCodec` | 224 | Texts: `mpeg4`, `mpeg2`, `Codec id set to %d` +3. Data: `uiCodec` | `sscanf`, `strcmp`, `Printf_B` | in a table: `sMonitorTranscoder` |
| `803047b4` | `MonitorTranscoderSetVlcTables` | 80 | Texts: `%d %d %d %d`. Data: `uiWmvMvdTable`, `uiWmvCbpTable`, `uiWmvAcTable` +1 | `sscanf` | in a table: `sMonitorTranscoder` |
| `80304804` | `MonitorTranscoderSetInputSize` | 36 | Short; only call is to `sscanf`. Texts: `%d %d`. Data: `uiFrameWidth`, `uiFrameHeight` | `sscanf` | in a table: `sMonitorTranscoder` |
| `80304828` | `AppMonitorRegisterFunctions` | 192 | Data: `sMonitorFsList`, `sMonitorAlgorithmsList`, `sMonitorSensorList` +10 | `MonitorRegisterFunctions` | in a table: `sSectionInit` |
| `803048e8` | `CacheInfoPrint` | 136 | Texts: `[No Cache found!]`, `%d ways X %d sets X %d bytes per line = %d bytes…`. Data: `_libc_data` | `fwrite`, `fprintf` | `MonitorCacheTest` |

## Zcam/Zmisc/Monitor/MonitorCache.c

1 function, `80304970` to `80304970`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80304970` | `MonitorCacheTest` | 2756 | Texts: `penalty`, `miss`, `gallow` +31. Data: `_libc_data`, `gulChipFreq`, `ApsAviOpenFileWrite` +1 | `strtok`, `strtoul`, `strcmp`, `DcuCacheAllowGet`, `fprintf` +14 | via pointer: `MonitorCacheTestCop` |

## Between Zcam/Zmisc/Monitor/MonitorCache.c and Zcam/Zmovie/Services/ApsAv.c

4 functions, `80305434` to `803055bc`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80305434` | `MonitorCacheTestCop` | 24 | Short; only call is to `RunUtilityThreadOnCop` | `RunUtilityThreadOnCop` | in a table: `sMonitorCache` |
| `8030544c` | `MonitorLockedTestFunction` | 360 | Texts: `1000000-nop loop duration %d [gclk] = %d[nsec]`. Data: `gulChipFreq` | `_tx_thread_interrupt_control`, `CguUnitGetEnabled`, `DcuSelfRefreshMode`, `Printf_B` | via pointer: `MonitorRunLocked` |
| `803055b4` | `_MonitorLockedTestFunction_END` | 8 | Empty: does nothing | — | via pointer: `MonitorRunLocked` |
| `803055bc` | `MonitorRunLocked` | 580 | Texts: `%x %x %x`, `runlocked %x %x %x`, `Failed locking stack of %d bytes starting at 0x%…` +5. Data: `_libc_data` | `sscanf`, `fprintf`, `CpuCacheFetchLock`, `CpuCacheUnlock`, `fwrite` | in a table: `sMonitorCache` |
