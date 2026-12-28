# Monitor di debug: funzioni, parte 1 di 1

[Inizio](../README.md) · [Monitor di debug](README.md)

## Comandi monitor

16 funzioni, da `802edad8` a `802ee1f0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802edad8` | `MonitorSetCompressionRatio` | 416 | Testi: `%d.%d`, `Changing CR to %d.%d (value = 0x%x)`. Dati: `StillCaptureAllocEmulationBuffer` | `sscanf`, `Printf_B`, `AppSetCompressionRatio` | in tabella: `sMonitorAlgorithmsList` |
| `802edc78` | `MonitorGetExposure` | 256 | Testi: `Gain`, `%s value for %s is: %d.`, `Capture` +2 | `sscanf`, `AppGetExposure`, `Printf_B` | in tabella: `sMonitorAlgorithmsList` |
| `802edd78` | `MonitorSetExposure` | 200 | Testi: `View and Capture exposure set to %d.` | `strtol`, `Printf_B` | `PowerInitCfg` |
| `802ede40` | `MonitorSetWbScalers` | 156 | Testi: `%d%d%d`, `WB scalers set successfully.`, `FAILED to WB scalers.` | `sscanf`, `AppWbSetValues`, `Printf_B` | in tabella: `sMonitorAlgorithmsList` |
| `802ededc` | `MonitorGetWbScalers` | 84 | Testi: `WB scalers: %d %d %d` | `AppGetWhiteBalance`, `Printf_B` | in tabella: `sMonitorAlgorithmsList` |
| `802edf30` | `MonitorSetAwbMode` | 92 | Testi: `WB mode set to 0x%x.` | `sscanf`, `AppWbSetMode`, `Printf_B` | in tabella: `sMonitorAlgorithmsList` |
| `802edf8c` | `MonitorSetAeMode` | 104 | Testi: `AE mode set to 0x%x.` | `sscanf`, `AppSetAeMode`, `AppSetAgcMode`, `Printf_B` | `PowerInitCfg` |
| `802edff4` | `MonitorSetAfGetWindowValues` | 76 | Testi: `AF Window values: %d %d %d` | `AppAfWinGetValues`, `Printf_B` | in tabella: `sMonitorAlgorithmsList` |
| `802ee040` | `MonitorSetAfSetWindowDimensions` | 92 | Testi: `%d%d%d%d` | `sscanf`, `AppAfWinSetDimensions` | in tabella: `sMonitorAlgorithmsList` |
| `802ee09c` | `MonitorWbCalibrate` | 16 | Dati: `bAwbCalibration` | — | in tabella: `sMonitorAlgorithmsList` |
| `802ee0ac` | `MonitorSetStatisticsPattern` | 88 | Testi: `Pattern set to [%s]` | `sscanf`, `AppSetStatisticsPattern`, `Printf_B` | in tabella: `sMonitorAlgorithmsList` |
| `802ee104` | `MonitorStatisticsDebug` | 48 | Breve; unica chiamata a `strtol`. Dati: `bStatDebug` | `strtol` | in tabella: `sMonitorAlgorithmsList` |
| `802ee134` | `MonitorEditImage` | 100 | Testi: `%d %hd %hd %hd %hd` | `sscanf`, `AppEditImage` | in tabella: `sMonitorAlgorithmsList` |
| `802ee198` | `MonitorAlgTime` | 8 | Vuota: non fa nulla | — | in tabella: `sMonitorAlgorithmsList` |
| `802ee1a0` | `MonitorAeConfig` | 80 | Testi: `%d%d%d` | `sscanf`, `I43_ConfigAEParams` | in tabella: `sMonitorAlgorithmsList` |
| `802ee1f0` | `GStabilizerProc` | 184 |  | `DirectMovieGetGraphDefaultProc`, `AppSetStatusEvent` | via puntatore: `MonitorGStabilizerCapture` |

## Zcam/Zmisc/Monitor/GStabilizer.c

1 funzioni, da `802ee2a8` a `802ee2a8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802ee2a8` | `MonitorGStabilizerCapture` | 1916 | Testi: `%d %s %d %d`, `In Stabilizer Graph Monitor`, `Failed to run GStabilizer graph` +11. Dati: `szGStabilizerExtension`, `hGStabilizerGraph`, `uiAppDcfNumberingMode` +25 | `AppMediaGetCurrentHandle`, `sscanf`, `Printf_B`, `AppDcfCreateFile`, `DirectMovieGetGraphStop` +29 | in tabella: `sMonitorGStabilizer` |

## Tra Zcam/Zmisc/Monitor/GStabilizer.c e Zcam/Zmisc/Monitor/Custom.c

18 funzioni, da `802eea24` a `802ef240`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802eea24` | `MonitorGStabilizerKill` | 108 | Dati: `hGStabilizerGraph` | `DirectMovieGetGraphStop`, `DirectMovieGetGraphDestroy` | in tabella: `sMonitorGStabilizer` |
| `802eea90` | `MonitorGStabilizerSetPSA` | 164 | Testi: `%d %d`, `GStabilizer P search area set to %d X %d`. Dati: `uiPVopMeRangeX`, `uiPVopMeRangeY` | `sscanf`, `Printf_B` | in tabella: `sMonitorGStabilizer` |
| `802eeb34` | `MonitorGStabilizerSetBSA` | 164 | Testi: `%d %d`, `GStabilizer B search area set to %d X %d`. Dati: `uiBVopMeRangeX`, `uiBVopMeRangeY` | `sscanf`, `Printf_B` | in tabella: `sMonitorGStabilizer` |
| `802eebd8` | `MonitorGStabilizerSetGop` | 80 | Testi: `GStabilizer gop set to %d`. Dati: `uiGStabilizerGop` | `sscanf`, `Printf_B` | in tabella: `sMonitorGStabilizer` |
| `802eec28` | `MonitorGStabilizerSetMaxBFrame` | 76 | Testi: `GStabilizer max b frames set to %d`. Dati: `uiMaxBFrames` | `sscanf`, `Printf_B` | in tabella: `sMonitorGStabilizer` |
| `802eec74` | `MonitorGStabilizerSetExt` | 76 | Testi: `Extension set to %s`. Dati: `szGStabilizerExtension` | `strcpy`, `Printf_B` | in tabella: `sMonitorGStabilizer` |
| `802eecc0` | `MonitorGStabilizerSetVbr` | 184 | Testi: `%d %d %d`, `Unsupported scale value`, `Constant quality: %2d %2d %2d`. Dati: `uiB`, `uiI`, `uiP` +1 | `sscanf`, `Printf_B` | in tabella: `sMonitorGStabilizer` |
| `802eed78` | `MonitorGStabilizerSetQuant` | 184 | Testi: `%d %d %d`, `Unsupported scale value`, `Constant quant: %2d %2d %2d`. Dati: `uiB`, `uiI`, `uiP` +1 | `sscanf`, `Printf_B` | in tabella: `sMonitorGStabilizer` |
| `802eee30` | `MonitorGStabilizerSetCbr` | 88 | Testi: `Constant bit rate %d`. Dati: `uiGStabilizerCompressionRatio`, `uiBrcMode` | `sscanf`, `Printf_B` | in tabella: `sMonitorGStabilizer` |
| `802eee88` | `MonitorGStabilizerSetBrcWindow` | 76 | Testi: `Brc window size: %d`. Dati: `uiBrcWindow` | `sscanf`, `Printf_B` | in tabella: `sMonitorGStabilizer` |
| `802eeed4` | `MonitorGStabilizerSetConstType` | 148 | Testi: `Turn on const type`, `Turn off const type`. Dati: `bConstType` | `sscanf`, `strcmp`, `Printf_B` | in tabella: `sMonitorGStabilizer` |
| `802eef68` | `MonitorGStabilizerSetConversionRate` | 76 | Testi: `Conversion rate set to %d`. Dati: `uiConversionRate` | `sscanf`, `Printf_B` | in tabella: `sMonitorGStabilizer` |
| `802eefb4` | `MonitorGStabilizerStabilizerEnable` | 144 | Testi: `Stabilization %s`, `Off`. Dati: `bStabilization` | `sscanf`, `strcmp`, `Printf_B` | — |
| `802ef044` | `MonitorGStabilizerMode` | 136 | Testi: `stab`, `Normal`, `GStabilizer mode %s` +1. Dati: `uiGStabilizerMode` | `sscanf`, `strcmp`, `Printf_B` | — |
| `802ef0cc` | `MonitorGStabilizerSetBrcLevel` | 68 | Testi: `GStabilizer brc level control: %d`. Dati: `uiBrcLevel` | `strtol`, `Printf_B` | in tabella: `sMonitorGStabilizer` |
| `802ef110` | `MonitorGStabilizerSetCodec` | 224 | Testi: `mpeg4`, `mpeg2`, `Codec id set to %d` +3. Dati: `uiCodec` | `sscanf`, `strcmp`, `Printf_B` | in tabella: `sMonitorGStabilizer` |
| `802ef1f0` | `MonitorGStabilizerSetVlcTables` | 80 | Testi: `%d %d %d %d`. Dati: `uiWmvMvdTable`, `uiWmvCbpTable`, `uiWmvAcTable` +1 | `sscanf` | in tabella: `sMonitorGStabilizer` |
| `802ef240` | `MonitorGStabilizerSetInputSize` | 36 | Breve; unica chiamata a `sscanf`. Testi: `%d %d`. Dati: `uiFrameWidth`, `uiFrameHeight` | `sscanf` | in tabella: `sMonitorGStabilizer` |

## Zcam/Zmisc/Monitor/Custom.c

1 funzioni, da `802ef264` a `802ef264`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802ef264` | `MonitorCustom` | 276 | Testi: `MonitorCustom`, `%d %d`, `First var is %d and the second %d` +4 | `Printf_B`, `sscanf` | in tabella: `sMonitorCustom` |

## Tra Zcam/Zmisc/Monitor/Custom.c e Zcam/Zmisc/Monitor/Power.c

1 funzioni, da `802ef378` a `802ef378`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802ef378` | `PowerMeasureCopThread` | 200 | Dati: `bCopThrdDoWait` | `_tx_thread_interrupt_control` | — |

## Zcam/Zmisc/Monitor/Power.c

35 funzioni, da `802ef440` a `802f0d84`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802ef440` | `PowerEnterSpMode` | 420 | Testi: `Stack from scratchpad segment was not defined pr…`, `Entering ScratchPad mode...`, `Original frequency is %d Hz` +2. Dati: `gulChipFreq`, `txScratchpadThread.0`, `byScratchpadModeStackPointer` | `HceGetScratchpadModeStackPointer`, `Printf_B`, `HceGetScratchpadModeStackSize`, `OsThreadSleepMS`, `_tx_thread_create` +3 | `MonitorPowerConfig_SpCpuWorkingKernel`, `MonitorPowerConfig_SpCpuStuckKernel`, `MonitorPowerConfig_SpCpuWorkingKernelMmu`, `MonitorPowerConfig_SpCpuStuckKernelMmu` |
| `802ef5e4` | `MonitorPowerCguUnitOn` | 64 |  | `sscanf`, `CguUnitSetEnabled` | in tabella: `sMonitorPowerMeasure` |
| `802ef624` | `MonitorPowerCguUnitOff` | 108 |  | `sscanf`, `CguUnitSetEnabled`, `CguUnitGetEnabled` | `MonitorPowerConfig_IdleCpuMmuKernel` |
| `802ef690` | `MonitorPowerCguAllUnitsOff` | 192 |  | `CguUnitSetEnabled`, `CguUnitGetEnabled` | `MonitorPowerKillall`, `MonitorPowerConfig_IdleCpuMmuKernelUart`, `MonitorPowerConfig_IdleCpuMmuKernel` |
| `802ef750` | `MonitorPowerChangeExposure` | 28 | Breve; unica chiamata a `sscanf`. Dati: `iExpVal` | `sscanf` | in tabella: `sMonitorPowerMeasure` |
| `802ef76c` | `MonitorPowerSetOsdUsage` | 28 | Breve; unica chiamata a `sscanf`. Dati: `iUseOsd` | `sscanf` | in tabella: `sMonitorPowerMeasure` |
| `802ef788` | `MonitorPowerSetLowPowerDemosaic` | 28 | Breve; unica chiamata a `sscanf`. Dati: `iUseLowPowerDemosaic` | `sscanf` | in tabella: `sMonitorPowerMeasure` |
| `802ef7a4` | `MonitorPowerSetLowPowerCylpf` | 28 | Breve; unica chiamata a `sscanf`. Dati: `iUseLowPowerCylpf` | `sscanf` | in tabella: `sMonitorPowerMeasure` |
| `802ef7c0` | `MonitorPowerKillall` | 424 |  | `HceIsCamonG`, `I43_GetParam`, `I43_SetGPIOEx`, `HceGetLcdType`, `I43_SetVideoFormat` +4 | `MonitorPowerConfig_CguSleepMode`, `MonitorPowerConfig_CguDeepSleepMode`, `MonitorPowerConfig_SpCpuWorkingKernel`, `MonitorPowerConfig_SpCpuStuckKernel`, `MonitorPowerConfig_SpCpuWorkingKernelMmu` +1 |
| `802ef968` | `MonitorPowerCguSleep` | 68 |  | `sscanf`, `CguSleep` | `MonitorPowerConfig_CguSleepMode`, `MonitorPowerConfig_CguDeepSleepMode` |
| `802ef9ac` | `MonitorPowerCguEnabledUnits` | 492 | Testi: `CGU_UNITID_IPP`, `_UNITID_IPP`, `TID_IPP` +9 | `CguUnitGetEnabled`, `Printf_B` | in tabella: `sMonitorPowerMeasure` |
| `802efb98` | `PowerSetVB` | 592 | Testi: `VB is on!`, `VB is off`, `Kernel type: %d` +4 | `Printf_B`, `I43_SetImageProcessing`, `I43_SetImageProcessingEnable` | — |
| `802efde8` | `PowerInitCfg` | 1072 | Testi: `Make sure:`, `1)You are running with Sensor J at 30 FPS`, `2)Selected audio codec is ZAC` +4. Dati: `iUseOsd`, `iUseLowPowerDemosaic`, `iUseLowPowerCylpf` +3 | `Printf_B`, `I43_SetImageProcessing`, `MonitorSetAeMode`, `sprintf`, `MonitorSetExposure` +4 | `MonitorPowerConfig_Leakage`, `MonitorPowerConfig_CguSleepMode`, `MonitorPowerConfig_CguDeepSleepMode`, `MonitorPowerConfig_DefaultIdleMode`, `MonitorPowerConfig_IdleModeNoDac` +16 |
| `802f0218` | `MonitorPowerConfig_Leakage` | 68 | Testi: `Leakage: pwridle01`, `Press reset button and hold it during the measur…` | `PowerInitCfg`, `Printf_B` | in tabella: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f025c` | `MonitorPowerConfig_CguSleepMode` | 84 | Testi: `CguSleepMode: pwridle02` | `PowerInitCfg`, `MonitorPowerKillall`, `MonitorPowerCguSleep` | in tabella: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f02b0` | `MonitorPowerConfig_CguDeepSleepMode` | 84 | Testi: `CguDeepSleepMode: pwridle03` | `PowerInitCfg`, `MonitorPowerKillall`, `MonitorPowerCguSleep` | in tabella: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0304` | `MonitorPowerConfig_DefaultIdleMode` | 68 | Testi: `DefaultIdleMode: pwridle04`, `Default Idle Mode cfg done` | `PowerInitCfg`, `Printf_B` | in tabella: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0348` | `MonitorPowerConfig_IdleModeNoDac` | 64 | Testi: `IdleModeNoDac: pwridle05` | `PowerInitCfg`, `MonitorDlcd` | in tabella: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0388` | `MonitorPowerConfig_IdleCpuMmuKernelUart` | 80 | Testi: `IdleCpuMmuKernelUart: pwridle06` | `PowerInitCfg`, `MonitorDlcd`, `MonitorPowerCguAllUnitsOff` | in tabella: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f03d8` | `MonitorPowerConfig_IdleCpuMmuKernel` | 100 | Testi: `IdleCpuMmuKernel: pwridle07`, `100` | `PowerInitCfg`, `MonitorDlcd`, `MonitorPowerCguAllUnitsOff`, `MonitorPowerCguUnitOff` | in tabella: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f043c` | `MonitorPowerConfig_SpCpuWorkingKernel` | 112 | Testi: `SpCpuWorkingKernel: pwridle08`. Dati: `bCpuThrdDoWait`, `bCpuThrdDoSelfRefresh`, `bCpuThrdKillMmu` | `PowerInitCfg`, `MonitorPowerKillall`, `PowerEnterSpMode` | in tabella: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f04ac` | `MonitorPowerConfig_SpCpuStuckKernel` | 112 | Testi: `SpCpuStuckKernel: pwridle09`. Dati: `bCpuThrdDoWait`, `bCpuThrdDoSelfRefresh`, `bCpuThrdKillMmu` | `PowerInitCfg`, `MonitorPowerKillall`, `PowerEnterSpMode` | in tabella: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f051c` | `MonitorPowerConfig_SpCpuWorkingKernelMmu` | 112 | Testi: `SpCpuWorkingKernelMmu: pwridle10`. Dati: `bCpuThrdDoWait`, `bCpuThrdDoSelfRefresh`, `bCpuThrdKillMmu` | `PowerInitCfg`, `MonitorPowerKillall`, `PowerEnterSpMode` | in tabella: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f058c` | `MonitorPowerConfig_SpCpuStuckKernelMmu` | 112 | Testi: `SpCpuStuckKernelMmu: pwridle11`. Dati: `bCpuThrdDoWait`, `bCpuThrdDoSelfRefresh`, `bCpuThrdKillMmu` | `PowerInitCfg`, `MonitorPowerKillall`, `PowerEnterSpMode` | in tabella: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f05fc` | `MonitorPowerConfig_ViewNoDac` | 296 | Testi: `%d %d %d`, `ViewNoDac: pwrview`, `40 640 480` +2 | `sscanf`, `PowerInitCfg`, `MonitorDlcd`, `MonitorImageSize`, `MonitorSetMode` +1 | in tabella: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0724` | `MonitorPowerConfig_ViewDist` | 216 | Testi: `%d %d %d`, `ViewNoDac: pwrview`, `1f4 1` +2 | `sscanf`, `PowerInitCfg`, `MonitorDlcd`, `MonitorSetParam`, `MonitorImageSize` +1 | in tabella: `pwrTestFunctions` |
| `802f07fc` | `MonitorPowerConfig_Mpeg4RecNoAudNoDvs` | 104 | Testi: `Mpeg4RecNoAudNoDvs: pwrmpeg1`, `b1 640 480` | `PowerInitCfg`, `MonitorDlcd`, `MonitorImageSize`, `MonitorSetMode` | in tabella: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0864` | `MonitorPowerConfig_Mpeg4RecNoAudDvs` | 160 | Testi: `Mpeg4RecNoAudDvs: pwrmpeg4`, `12 1`, `40 640 480` +1 | `PowerInitCfg`, `MonitorDlcd`, `MonitorConfigCapture`, `MonitorImageSize`, `MonitorSetMode` | in tabella: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0904` | `MonitorPowerConfig_Mpeg4RecAudNoDvs` | 104 | Testi: `Mpeg4RecAudNoDvs: pwrmpeg2`, `b0 640 480` | `PowerInitCfg`, `MonitorDlcd`, `MonitorImageSize`, `MonitorSetMode` | in tabella: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f096c` | `MonitorPowerConfig_Mpeg4RecAudDvs` | 160 | Testi: `Mpeg4RecAudDvs: pwrmpeg3`, `12 1`, `40 640 480` +1 | `PowerInitCfg`, `MonitorDlcd`, `MonitorConfigCapture`, `MonitorImageSize`, `MonitorSetMode` | in tabella: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0a0c` | `MonitorPowerConfig_MjpegRecNoAudNoDvs` | 144 | Testi: `MjpegRecNoAudNoDvs: pwrmjpeg1`, `a1 640 480` | `PowerInitCfg`, `MonitorDlcd`, `MonitorImageSize`, `MonitorSetMode`, `OsThreadSleepMS` | in tabella: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0a9c` | `MonitorPowerConfig_MjpegRecAudNoDvs` | 160 | Testi: `MjpegRecAudNoDvs: pwrmjpeg2`, `a0 640 480` | `PowerInitCfg`, `MonitorDlcd`, `OsThreadSleepMS`, `MonitorImageSize`, `MonitorSetMode` | in tabella: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0b3c` | `MonitorPowerConfig_PlayMovie` | 328 | Testi: `%d %d %d %d`, `PlayMovie: pwrplaymov`, `2 0` | `sscanf`, `PowerInitCfg`, `MonitorDlcd`, `OsThreadSleepMS`, `MonitorSetMode` +3 | in tabella: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0c84` | `MonitorPowerConfig_CaptureAndPlayStill` | 256 | Testi: `%d %d %d`, `CaptureAndPlayMovie: pwrstill, wait for DONE mes…`, `DONE...` | `sscanf`, `PowerInitCfg`, `MonitorDlcd`, `OsThreadSleepMS`, `MonitorSetMode` +1 | in tabella: `pwrTestFunctions`, `sMonitorPowerMeasure` |
| `802f0d84` | `MonitorPowerConfig_TestSequence` | 1148 | Testi: `Using file %s`, `File not found !!!`, `%d %d %d` +3. Dati: `szSequenceFile`, `iExpVal`, `iUseLowPowerDemosaic` +5 | `memset`, `sscanf`, `strcpy`, `Printf_B`, `AppMediaGetCurrentHandle` +12 | in tabella: `sMonitorPowerMeasure` |

## Tra Zcam/Zmisc/Monitor/Power.c e Zcam/Zmisc/Monitor/Fs.c

14 funzioni, da `802f1200` a `802f1d20`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802f1200` | `MonitorSetMedia` | 616 | Testi: `Set jumpers properly to work with %s...`, `MON`, `cf16` +8 | `sscanf`, `strcasecmp`, `AppMediaIsMounted`, `Printf_B`, `MonitorPrompt` +2 | in tabella: `sMonitorFsList` |
| `802f1468` | `MonitorMountDram` | 136 | Testi: `setp 11e %d`, `format 5`, `setp 102 5` | `sscanf`, `sprintf`, `MonitorParse` | in tabella: `sMonitorFsList` |
| `802f14f0` | `MonitorMount` | 276 | Testi: `Resident`, `External`, `%s media mount fail.` +1 | `AppMediaMount`, `Printf_B`, `AppMediaSetCurrentId`, `AppMediaGetCurrentHandle`, `_fx_directory_default_get` +2 | `MonitorFormat` |
| `802f1604` | `MonitorMountX` | 272 | Testi: `Resident`, `External`, `%s media mount fail.` +1 | `I43_MountStorageMediaEx`, `Printf_B`, `AppMediaSetCurrentId`, `AppMediaGetCurrentHandle`, `_fx_directory_default_get` +2 | in tabella: `sMonitorFsList` |
| `802f1714` | `MonitorFormat` | 364 | Testi: `Resident`, `External`, `%s media formatted successfully (%d mSec).` +2. Dati: `uiCounter`, `gulChipFreq` | `_tx_counter_get`, `I43_FormatStorageMedia`, `Printf_B`, `MonitorMount` | in tabella: `sMonitorFsList` |
| `802f1880` | `MonitorFlush` | 296 | Testi: `Resident`, `%s media flushed successfully (%d mSec).`, `External` +1. Dati: `uiCounter`, `gulChipFreq` | `strtol`, `_tx_counter_get`, `AppMediaGetHandle`, `_fx_media_flush`, `Printf_B` | in tabella: `sMonitorFsList` |
| `802f19a8` | `MonitorGetMediaStatus` | 168 | Testi: `Media status:`, `Gms failed - 0x%x.`, `Objects found: %d` +2 | `AppMediaGetStatus`, `Printf_B` | in tabella: `sMonitorFsList` |
| `802f1a50` | `MonitorGetOtherMediaStatus` | 220 | Testi: `Other Media status %d:`, `Goms failed - 0x%x.`, `Free space:    %d bytes` | `sscanf`, `AppOtherMediaGetStatus`, `Printf_B` | in tabella: `sMonitorFsList` |
| `802f1b2c` | `FileOp` | 388 | Testi: `%s successful (%d mSec).`, `%s fail - 0x%x.`, `Not supported!`. Dati: `uiCounter`, `gulChipFreq` | `sscanf`, `strtol`, `I43_SetCurrentImage`, `_tx_counter_get`, `I43_FileOperation` +1 | `MonitorFoLock`, `MonitorFoUnlock`, `MonitorFoDelete`, `MonitorFoCopy`, `MonitorFoMove` +1 |
| `802f1cb0` | `MonitorFoLock` | 28 | Breve; unica chiamata a `FileOp`. Testi: `Object lock` | `FileOp` | in tabella: `sMonitorFsList` |
| `802f1ccc` | `MonitorFoUnlock` | 28 | Breve; unica chiamata a `FileOp`. Testi: `Object unlock` | `FileOp` | in tabella: `sMonitorFsList` |
| `802f1ce8` | `MonitorFoDelete` | 28 | Breve; unica chiamata a `FileOp`. Testi: `Object delete` | `FileOp` | in tabella: `sMonitorFsList` |
| `802f1d04` | `MonitorFoCopy` | 28 | Breve; unica chiamata a `FileOp`. Testi: `Object copy` | `FileOp` | `MonitorFoCopyInterdrive` |
| `802f1d20` | `MonitorFoMove` | 28 | Breve; unica chiamata a `FileOp`. Testi: `Object move` | `FileOp` | in tabella: `sMonitorFsList` |

## Zcam/Zmisc/Monitor/Fs.c

50 funzioni, da `802f1d3c` a `802f4f54`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802f1d3c` | `MonitorFoCopyInterdrive` | 232 | Testi: `Object inter-drive copy` | `sscanf`, `strtol`, `strlen`, `AppMediaGetCurrentIdFunc`, `I43_SetParam` +2 | in tabella: `sMonitorFsList` |
| `802f1e24` | `MonitorFoDeleteAll` | 216 | Testi: `Delete all successful (%d mSec).`, `Delete all fail - 0x%x.`. Dati: `uiCounter`, `gulChipFreq` | `_tx_counter_get`, `I43_FileOperation`, `Printf_B` | in tabella: `sMonitorFsList` |
| `802f1efc` | `MonitorDcfDump` | 256 | Testi: `No media is currently mounted.`, `Dumping DCF database for media #%d.....`, `DCF database is not built for media #%d.` | `sscanf`, `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `Printf_B`, `DcfDump` | in tabella: `sMonitorFsList` |
| `802f1ffc` | `MonitorFlashRead` | 1112 | Testi: `%i %i`, `FLASH`, `FAILURE !!!` +2. Dati: `bBurstMode` | `AppMediaGetDriverFunction`, `sscanf`, `PoolCallocEx`, `PoolAllocEx`, `_fx_media_open` +6 | `MonitorCfRead`, `MonitorIdeRead`, `MonitorAtaRead`, `MonitorSdRead`, `MonitorMsRead` +5 |
| `802f2454` | `MonitorCfRead` | 20 | Breve; unica chiamata a `MonitorFlashRead` | `MonitorFlashRead` | in tabella: `sMonitorFsList` |
| `802f2468` | `MonitorIdeRead` | 20 | Breve; unica chiamata a `MonitorFlashRead` | `MonitorFlashRead` | in tabella: `sMonitorFsList` |
| `802f247c` | `MonitorAtaRead` | 20 | Breve; unica chiamata a `MonitorFlashRead` | `MonitorFlashRead` | in tabella: `sMonitorFsList` |
| `802f2490` | `MonitorSdRead` | 132 | Testi: `%i %i %i` | `sscanf`, `MonitorFlashRead` | in tabella: `sMonitorFsList` |
| `802f2514` | `MonitorMsRead` | 20 | Breve; unica chiamata a `MonitorFlashRead` | `MonitorFlashRead` | in tabella: `sMonitorFsList` |
| `802f2528` | `MonitorNandSeqRead` | 20 | Breve; unica chiamata a `MonitorFlashRead` | `MonitorFlashRead` | in tabella: `sMonitorFsList` |
| `802f253c` | `MonitorNandNonSeqRead` | 20 | Breve; unica chiamata a `MonitorFlashRead` | `MonitorFlashRead` | in tabella: `sMonitorFsList` |
| `802f2550` | `MonitorNorAmdRead` | 20 | Breve; unica chiamata a `MonitorFlashRead` | `MonitorFlashRead` | in tabella: `sMonitorFsList` |
| `802f2564` | `MonitorNorIntelRead` | 20 | Breve; unica chiamata a `MonitorFlashRead` | `MonitorFlashRead` | in tabella: `sMonitorFsList` |
| `802f2578` | `MonitorSsfdcRead` | 20 | Breve; unica chiamata a `MonitorFlashRead` | `MonitorFlashRead` | in tabella: `sMonitorFsList` |
| `802f258c` | `MonitorFlashFlush2` | 1164 | Testi: `%i %i %s`, `Failed to open media for direct access.`, `FsMediaRead failed %x` +3. Dati: `DebugPrintOff` | `AppMediaGetDriverFunction`, `sscanf`, `PoolCallocEx`, `PoolAllocEx`, `_fx_media_open` +10 | `MonitorCfFlush`, `MonitorMsFlush`, `MonitorNandSeqReadFlush`, `MonitorNandNonSeqReadFlush` |
| `802f2a18` | `MonitorCfFlush` | 24 | Breve; unica chiamata a `MonitorFlashFlush2` | `MonitorFlashFlush2` | in tabella: `sMonitorFsList` |
| `802f2a30` | `MonitorMsFlush` | 24 | Breve; unica chiamata a `MonitorFlashFlush2` | `MonitorFlashFlush2` | in tabella: `sMonitorFsList` |
| `802f2a48` | `MonitorMsFlushPhysical` | 1020 | Testi: `%i %i %i %s`, `FcuOperation failed %x`, `Ready to write the file. Set jumpers and press a…` +1. Dati: `VideoTimeout` | `sscanf`, `PoolCallocEx`, `PoolAllocEx`, `AppMediaGetDriverFunction`, `_fx_media_open` +10 | in tabella: `sMonitorFsList` |
| `802f2e44` | `MonitorNandSeqReadFlush` | 24 | Breve; unica chiamata a `MonitorFlashFlush2` | `MonitorFlashFlush2` | in tabella: `sMonitorFsList` |
| `802f2e5c` | `MonitorNandNonSeqReadFlush` | 24 | Breve; unica chiamata a `MonitorFlashFlush2` | `MonitorFlashFlush2` | in tabella: `sMonitorFsList` |
| `802f2e74` | `MonitorSsfdcErase` | 564 | Testi: `Block 0x%X ( %d ) is BAD`, `Reading ID failed ( %d )`, `Unknown media`. Dati: `fxAppMedia` | `FcuSsfdcOperation`, `TlNandParseId`, `Printf_B` | in tabella: `sMonitorFsList` |
| `802f30a8` | `MonitorNandErase` | 396 | Testi: `Erasing blocks 0x%x - 0x%x...`, `Done`, `Unknown media` +1. Dati: `fxAppMedia` | `FcuNandOperation`, `TlNandParseId`, `Printf_B` | in tabella: `sMonitorFsList` |
| `802f3234` | `MonitorNorErase` | 264 | Testi: `FLASH`, `Failed to open direct (%d)`, `AMD` +2. Dati: `fxAppMedia` | `PoolCallocEx`, `_fx_media_open`, `Printf_B`, `NorTlEraseSectors` | in tabella: `sMonitorFsList` |
| `802f333c` | `MonitorCfErase` | 496 | Testi: `%i %i`, `Failed to open media for direct access.`. Dati: `AppMediaGetDriverFunction` | `AppMediaGetDriverFunction`, `sscanf`, `PoolCallocEx`, `PoolAllocEx`, `_fx_media_open` +4 | in tabella: `sMonitorFsList` |
| `802f352c` | `MonitorCd` | 184 | Testi: `Can't change to %s` | `sscanf`, `DirectFsDirectoryChange`, `Printf_B`, `MonitorPrompt` | `MonitorCdDcim`, `MonitorDir` |
| `802f35e4` | `MonitorCdDcim` | 196 |  | `AppMediaGetCurrentIdFunc`, `AppDcfGetCurrentHandle`, `DcfGetRootHandle`, `DcfGetFirst`, `DcfMakePath` +1 | in tabella: `sMonitorFsList` |
| `802f36a8` | `MonitorDir` | 812 | Testi: `No media is mounted yet.`, `%-20s   %-5s %+20s`, `<DIR>` +8 | `AppMediaGetCurrentHandle`, `Printf_B`, `_fx_directory_default_get`, `MonitorCd`, `DirectFsDirectoryEntryGet` +3 | in tabella: `sMonitorFsList` |
| `802f39d4` | `MonitorRename` | 200 | Testi: `%s %s`, `%s successfully renamed to %s.`, `Unable to rename %s.` | `sscanf`, `DirectFsRename`, `Printf_B` | in tabella: `sMonitorFsList` |
| `802f3a9c` | `MonitorMkDir` | 156 | Testi: `%s successfully created.`, `Unable to create %s.` | `sscanf`, `DirectFsDirectoryCreate`, `Printf_B` | in tabella: `sMonitorFsList` |
| `802f3b38` | `MonitorDelete` | 236 | Testi: `Failed to delete %s.`, `%s deleted (%d mSec).`. Dati: `uiCounter`, `gulChipFreq` | `sscanf`, `_tx_counter_get`, `DirectFsDelete`, `Printf_B` | in tabella: `sMonitorFsList` |
| `802f3c24` | `MonitorBurstMode` | 120 | Testi: `Setting burst mode %s`, `OFF`. Dati: `bBurstMode` | `sscanf`, `Printf_B` | in tabella: `sMonitorFsList` |
| `802f3c9c` | `MonitorExtraFlush` | 1228 | Testi: `%i %s`, `Failed to open media for direct access.`, `!!! Error in block %d` +1 | `AppMediaGetDriverFunction`, `sscanf`, `PoolCallocEx`, `PoolAllocEx`, `_fx_media_open` +14 | `MonitorMsExtraFlush`, `MonitorNandExtraFlush`, `MonitorSsfdcExtraFlush` |
| `802f4168` | `MonitorMsExtraFlush` | 24 | Breve; unica chiamata a `MonitorExtraFlush` | `MonitorExtraFlush` | in tabella: `sMonitorFsList` |
| `802f4180` | `MonitorNandExtraFlush` | 24 | Breve; unica chiamata a `MonitorExtraFlush` | `MonitorExtraFlush` | in tabella: `sMonitorFsList` |
| `802f4198` | `MonitorSsfdcExtraFlush` | 24 | Breve; unica chiamata a `MonitorExtraFlush` | `MonitorExtraFlush` | in tabella: `sMonitorFsList` |
| `802f41b0` | `MonitorNandSsfdcReadPhysical` | 940 | Testi: `%i %i`, `Reading 0x%X ( 0x%X )`, `[%x] %2.2X` +2. Dati: `fxAppMedia` | `FcuNandOperation`, `TlNandParseId`, `sscanf`, `Printf_B`, `PoolAllocEx` +4 | `MonitorSsfdcReadPhysical`, `MonitorNandReadPhysical`, `MonitorNandNsrReadPhysical` |
| `802f455c` | `MonitorSsfdcReadPhysical` | 20 | Breve; unica chiamata a `MonitorNandSsfdcReadPhysical` | `MonitorNandSsfdcReadPhysical` | in tabella: `sMonitorFsList` |
| `802f4570` | `MonitorNandReadPhysical` | 20 | Breve; unica chiamata a `MonitorNandSsfdcReadPhysical` | `MonitorNandSsfdcReadPhysical` | in tabella: `sMonitorFsList` |
| `802f4584` | `MonitorNandNsrReadPhysical` | 20 | Breve; unica chiamata a `MonitorNandSsfdcReadPhysical` | `MonitorNandSsfdcReadPhysical` | in tabella: `sMonitorFsList` |
| `802f4598` | `MonitorNandSsfdcWritePhysical` | 760 | Testi: `Unknown media`, `Reading ID failed ( %d )`, `%i %i %i %i` +3. Dati: `fxAppMedia` | `FcuNandOperation`, `TlNandParseId`, `Printf_B`, `FcuSsfdcOperation`, `sscanf` +3 | `MonitorSsfdcWritePhysical`, `MonitorNandWritePhysical` |
| `802f4890` | `MonitorSsfdcWritePhysical` | 20 | Breve; unica chiamata a `MonitorNandSsfdcWritePhysical` | `MonitorNandSsfdcWritePhysical` | in tabella: `sMonitorFsList` |
| `802f48a4` | `MonitorNandWritePhysical` | 20 | Breve; unica chiamata a `MonitorNandSsfdcWritePhysical` | `MonitorNandSsfdcWritePhysical` | in tabella: `sMonitorFsList` |
| `802f48b8` | `MonitorCfAllWrite` | 432 | Testi: `%i %i %i`, `Writing 0x%X ( 0x%X ) Data=0x%X`, `Done!` +1. Dati: `fxAppMedia` | `sscanf`, `Printf_B`, `PoolAllocEx`, `memset`, `FcuCfOperation` +1 | `MonitorCfWrite`, `MonitorAtaWrite` |
| `802f4a68` | `MonitorCfWrite` | 20 | Breve; unica chiamata a `MonitorCfAllWrite` | `MonitorCfAllWrite` | in tabella: `sMonitorFsList` |
| `802f4a7c` | `MonitorAtaWrite` | 20 | Breve; unica chiamata a `MonitorCfAllWrite` | `MonitorCfAllWrite` | in tabella: `sMonitorFsList` |
| `802f4a90` | `MonitorSsfdcReset` | 108 | Testi: `Reset failed ( %d )`, `Reset succeeded` | `FcuSsfdcOperation`, `Printf_B` | in tabella: `sMonitorFsList` |
| `802f4afc` | `MonitorMsReadPhysical` | 532 | Testi: `%i %i`, `Reading 0x%X ( 0x%X )`, `Failed! 0x%X ( %d )` +1. Dati: `fxAppMedia` | `sscanf`, `Printf_B`, `PoolAllocEx`, `FcuLock`, `FcuUnlock` +3 | in tabella: `sMonitorFsList` |
| `802f4d10` | `MonitorNorReadPhysical` | 476 | Testi: `%i %i`, `Error in Init driver 0x%x`, `AMD` +4. Dati: `fxAppMedia` | `sscanf`, `_fx_nor_driver`, `Printf_B`, `PoolAllocEx`, `FcuNorOperation` +2 | in tabella: `sMonitorFsList` |
| `802f4eec` | `MonitorAtaDma` | 104 | Testi: `bAtaUseUltraDma turned %s`, `OFF`. Dati: `bAtaUseUltraDma` | `strcmp`, `Printf_B` | in tabella: `sMonitorFsList` |
| `802f4f54` | `MonitorNandBurnImage` | 720 | Testi: `Reading ID failed ( %d )`, `Unknown media`, `Filed to open "%s"` +2. Dati: `fxAppMedia`, `MonitorTranscoderSetConstType` | `sscanf`, `FcuNandOperation`, `Printf_B`, `TlNandParseId`, `PoolAllocEx` +5 | in tabella: `sMonitorFsList` |

## Tra Zcam/Zmisc/Monitor/Fs.c e Zcam/Zmisc/Monitor/Player.c

1 funzioni, da `802f5224` a `802f5224`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802f5224` | `AudioPlayerProc` | 252 | Dati: `txAudioPlayerEvents` | `DirectMovieGetGraphDefaultProc`, `AppSetStatusEvent`, `_tx_event_flags_set`, `AppSetStatusMode`, `HostPostMessage` | via puntatore: `AudioPlayerThr` |

## Zcam/Zmisc/Monitor/Player.c

1 funzioni, da `802f5320` a `802f5320`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802f5320` | `AudioPlayerThr` | 648 | Testi: `AppDcfGetFilePath %d`, `Audio Playing %s`, `AudioPlayer` +3. Dati: `txAudioPlayerEvents`, `hAudioPlayerGraph`, `CpuCacheUnlock` | `AppMediaGetCurrentHandle`, `AppGetCurrentObject`, `I43_GetDCFInfo`, `AppMediaGetCurrentIdFunc`, `AppDcfGetFilePath` +11 | via puntatore: `MonitorAudioPlay` |

## Tra Zcam/Zmisc/Monitor/Player.c e Zcam/Zmisc/Monitor/Sensor.c

21 funzioni, da `802f55a8` a `802f6a84`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802f55a8` | `MonitorAudioPlay` | 76 | Testi: `AudioPlayer` | `OsThreadCreateEx` | in tabella: `sMonitorPlayer` |
| `802f55f4` | `MonitorAudioStop` | 72 | Dati: `hAudioPlayerGraph`, `txAudioPlayerEvents` | `DirectMovieGetAudioPlayerStop`, `_tx_event_flags_set` | in tabella: `sMonitorPlayer` |
| `802f563c` | `MonitorTgDsPhasefine` | 320 | Testi: `Set Ds1 phase - 0x%02x%02x`, `Set Ds2 phase - 0x%02x%02x` | `Printf_B`, `SpWrite`, `scanf` | in tabella: `sMonitorSensorList` |
| `802f577c` | `MonitorTgDsPhase` | 316 | Testi: `Set Ds2 phase - 0x%02x%02x` | `Printf_B`, `SpWrite`, `scanf` | in tabella: `sMonitorSensorList` |
| `802f58b8` | `WriteSharpTg` | 224 | Testi: `%x %x %x %x %x %x`, `Tg sent - %x %x %x %x %x %x` | `sscanf`, `Printf_B`, `SpWrite`, `SpSendImmediate` | in tabella: `sMonitorSensorList` |
| `802f5998` | `GetSharpTg` | 8 | Vuota: non fa nulla | — | in tabella: `sMonitorSensorList` |
| `802f59a0` | `SearchSharpPhase` | 8 | Vuota: non fa nulla | — | — |
| `802f59a8` | `SearchSharpADCLKPhase` | 8 | Vuota: non fa nulla | — | in tabella: `sMonitorSensorList` |
| `802f59b0` | `SearchSharpDCLKPhase` | 8 | Vuota: non fa nulla | — | in tabella: `sMonitorSensorList` |
| `802f59b8` | `MonitorSpSend` | 188 | Testi: `%d%i`, `Port %d doesn't exist!!`, `Sending AGC burst - 0x%4x` +1 | `sscanf`, `Printf_B`, `SpWrite` | in tabella: `sMonitorSensorList` |
| `802f5a74` | `MonitorAGCSpSend` | 124 | Testi: `Sending AGC burst - 0x%4x` | `sscanf`, `Printf_B`, `SpWrite`, `SpSendImmediate` | in tabella: `sMonitorSensorList` |
| `802f5af0` | `MonitorMotorShutter` | 60 |  | `sscanf`, `HceCaptureInterrupt` | in tabella: `sMonitorSensorList` |
| `802f5b2c` | `MonitorMotorIris` | 316 | Chiama tramite puntatore | `sscanf`, `GpioGroupSet`, `_tx_thread_sleep` | in tabella: `sMonitorSensorList` |
| `802f5c68` | `InitIrisMotor` | 796 |  | `GpioGroupSet`, `OsThreadSleepMS` | `MonitorMoveIris` |
| `802f5f84` | `OpenIris1Step` | 496 | Chiama tramite puntatore | `GpioGroupSet`, `OsThreadSleepMS` | `MonitorMoveIris` |
| `802f6174` | `CloseIris1Step` | 496 | Chiama tramite puntatore | `GpioGroupSet`, `OsThreadSleepMS` | `MonitorMoveIris` |
| `802f6364` | `MonitorMoveIris` | 304 | Testi: `This board can not control iris with this fuctio…`, `Iris pos = %d`. Dati: `iIrisPos` | `HceGetUtgBoardType`, `Printf_B`, `InitIrisMotor`, `scanf`, `OpenIris1Step` +1 | in tabella: `sMonitorSensorList` |
| `802f6494` | `ClearFlag` | 12 | Azzera `bFocusPosKnown` | — | — |
| `802f64a0` | `MoveFocusMotor` | 992 | Testi: `F-pos = %d`. Dati: `bFocusPosKnown`, `uiFocusDir1Cycle.1`, `iFocusPos` +2 | `GpioGroupSet`, `Printf_B` | `MonitorFocusHome`, `MonitorFocusMove`, `MonitorFocusSearchProc`, `MonitorFocusManual` |
| `802f6880` | `MonitorFocusHome` | 516 | Testi: `wHomePos: %d`, `PI LOW!`, `*** FOCUS HP reached by moving backward %d !!!` +3. Dati: `bFocusPosKnown`, `iFocusPos` | `HceGetUtgBoardType`, `Printf_B`, `MoveFocusMotor`, `AppGpioGet`, `sprintf` | `MonitorFocusMove`, `MonitorFocusSearchProc`, `MonitorFocusManual`, `MonitorOpenLensProc` |
| `802f6a84` | `MonitorFocusMove` | 220 | Dati: `bFocusPosKnown` | `sscanf`, `MoveFocusMotor`, `MonitorFocusHome`, `strtol` | `MonitorFocusSearchProc`, `MonitorOpenLensProc` |

## Zcam/Zmisc/Monitor/Sensor.c

1 funzioni, da `802f6b60` a `802f6b60`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802f6b60` | `MonitorFocusSearchProc` | 800 | Testi: `-30` | `PoolCallocEx`, `MonitorFocusHome`, `MonitorFocusMove`, `Printf_B`, `AppAfWinGetValues` +2 | via puntatore: `MonitorFocusSearch` |

## Tra Zcam/Zmisc/Monitor/Sensor.c e Zcam/Zmisc/Monitor/SymbolUtils.c

34 funzioni, da `802f6e80` a `802f9668`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802f6e80` | `MonitorFocusSearch` | 80 | Testi: `FocusSearch` | `OsThreadCreateEx` | in tabella: `sMonitorSensorList` |
| `802f6ed0` | `MonitorFocusManual` | 512 | Testi: `FocusPos %d :EdgeX - %d;  EdgeY - %d`. Dati: `bFocusPosKnown`, `iFocusPos` | `GpioGroupSet`, `AppAfWinGetValues`, `Printf_B`, `scanf`, `MoveFocusMotor` +3 | in tabella: `sMonitorSensorList` |
| `802f70d0` | `pfZoomStop` | 208 | Dati: `iZoomPos`, `iZoomDir`, `iZoomTar` +1 | `GpioGroupHandlerEnable`, `GpioGroupSet`, `AppGpioGet` | via puntatore: `MoveZoomMotorProc` |
| `802f71a0` | `MoveZoomMotorProc` | 828 | Testi: `John : bZoomPosKnown %d, ulSteps %d`, `John : iZoomPos %d, iZoomTar %d`, `Z start` +3. Dati: `bZoomPosKnown`, `iZoomPos`, `iZoomDir` +6 | `Printf_B`, `AppGpioFunctionConfig`, `GpioGroupHandlerEnable`, `GpioGroupSet`, `TimingMark` +2 | via puntatore: `MoveZoomMotor` |
| `802f74dc` | `MoveZoomMotor` | 412 | Testi: `ZoomMotor`, `Z-pos = %d`, `Zoom Events` +1. Dati: `bLensFirst`, `txZoomProtect`, `iZoomProcessWorking` +4 | `_tx_semaphore_get`, `OsThreadCreateEx`, `_tx_semaphore_put`, `Printf_B`, `_tx_event_flags_create` +1 | `MonitorZoomHome`, `MonitorZoomMove`, `MonitorZoomManual`, `MonitorSingleZoom` |
| `802f7678` | `MonitorZoomHome` | 132 | Dati: `bZoomPosKnown`, `iZoomPos` | `MoveZoomMotor`, `sprintf` | `MonitorZoomMove`, `MonitorOpenLensProc` |
| `802f76fc` | `MonitorZoomMove` | 292 | Testi: `%d%d`. Dati: `bZoomPosKnown` | `sscanf`, `MoveZoomMotor`, `sprintf`, `MonitorZoomHome`, `strtol` | `MonitorOpenLensProc` |
| `802f7820` | `MonitorZoomManual` | 308 | Chiama tramite puntatore | `GpioGroupSet`, `scanf`, `MoveZoomMotor`, `_tx_thread_sleep` | in tabella: `sMonitorSensorList` |
| `802f7954` | `MonitorExposureManual` | 344 | Testi: `Exposure set to %d (%d)` | `I43_SetAEMode`, `scanf`, `I43_GetPreviewExposure`, `I43_SetPreviewExposure`, `SensorGetVsyncCount` +1 | in tabella: `sMonitorSensorList` |
| `802f7aac` | `MonitorOpenLensProc` | 204 | Testi: `closing lens`, `-32`, `900` | `Printf_B`, `MonitorFocusHome`, `MonitorFocusMove`, `MonitorZoomHome`, `MonitorZoomMove` | via puntatore: `MonitorOpenLens` |
| `802f7b78` | `GpioSet` | 80 | Testi: `%d%d%d` | `sscanf`, `GpioGroupSet` | in tabella: `sMonitorSensorList` |
| `802f7bc8` | `MonitorOpenLens` | 100 | Testi: `OpenLens` | `strtol`, `OsThreadCreateEx` | in tabella: `sMonitorSensorList` |
| `802f7c2c` | `MonitorStrobeMode` | 52 |  | `strtol`, `I43_SetFlashTrigger` | in tabella: `sMonitorSensorList` |
| `802f7c60` | `MonitorZoomTemp` | 444 | Testi: `Zoom CW`, `Zoom CCW` | `GpioGroupSet`, `_tx_thread_sleep`, `scanf`, `Printf_B` | in tabella: `sMonitorSensorList` |
| `802f7e1c` | `MonitorFocusTemp` | 436 | Testi: `EdgeX - %d;  EdgeY - %d`, `Focus HP : %d` | `_tx_thread_sleep`, `AppAfWinGetValues`, `Printf_B`, `AppGpioGet`, `scanf` +1 | in tabella: `sMonitorSensorList` |
| `802f7fd0` | `MonitorSonySpSend` | 172 | Testi: `%i%i%i`, `Sending TG burst - 0x%4x 0x%4x 0x%4x` | `sscanf`, `Printf_B`, `SpWrite` | in tabella: `sMonitorSensorList` |
| `802f807c` | `MonitorJTest` | 192 | Testi: `EdgeX - %d;  EdgeY - %d` | `AppAfWinGetValues`, `_tx_thread_sleep`, `Printf_B`, `scanf` | in tabella: `sMonitorSensorList` |
| `802f813c` | `MonitorJFaf` | 84 |  | `sscanf`, `I43_SetParam` | in tabella: `sMonitorSensorList` |
| `802f8190` | `SonyTgNormalDllPhase` | 1276 |  | `SpWrite`, `SpSendImmediate` | `MonitorSonyPhase` |
| `802f868c` | `MonitorSonyPhase` | 1584 | Testi: `Change TAP from %d %d to`, `%d %d`, `Current Phases:` +3. Dati: `uwSignalTap.0`, `IPC_GetUpdateState` | `Printf_B`, `scanf`, `SonyTgNormalDllPhase`, `SpWrite`, `SpSendImmediate` | in tabella: `sMonitorSensorList` |
| `802f8cbc` | `MonitorSingleZoom` | 204 | Testi: `start`, `Z %d`, `stop` | `sscanf`, `MonitorTimeCheck`, `MoveZoomMotor`, `GpioGroupGet`, `TimingMarkF` | in tabella: `sMonitorSensorList` |
| `802f8d88` | `EndianChangeForSP` | 76 |  | — | `MDSendCommand` |
| `802f8dd4` | `UShortTo2ByteForSP` | 20 |  | — | `MDSendCommand` |
| `802f8de8` | `MDSendCommand` | 112 |  | `EndianChangeForSP`, `UShortTo2ByteForSP`, `SpWrite`, `SpSendImmediate`, `TopplyDlcdCSReset` | `LensInit`, `MonitorZoom`, `MonitorIris`, `MonitorFocus` |
| `802f8e58` | `LensInit` | 440 | Testi: `LensEvent`. Dati: `txLensEvent` | `I43_SelectGPIOEx`, `_tx_event_flags_create`, `SpOpen`, `OsThreadSleepMS`, `I43_SetGPIOEx` +1 | `MonitorZoom`, `MonitorIris`, `MonitorFocus` |
| `802f9010` | `MonitorZoom` | 216 | Testi: `%d %d`. Dati: `bLensFirst` | `sscanf`, `MDSendCommand`, `OsThreadSleepMS`, `LensInit` | in tabella: `sMonitorSensorList` |
| `802f90e8` | `MonitorShutter` | 336 | Testi: `%d %d`. Dati: `bLensFirst` | `sscanf`, `I43_SetGPIOEx`, `OsThreadSleepMS` | in tabella: `sMonitorSensorList` |
| `802f9238` | `MonitorIris` | 168 | Testi: `%d %d`. Dati: `bLensFirst` | `sscanf`, `MDSendCommand`, `OsThreadSleepMS`, `LensInit` | in tabella: `sMonitorSensorList` |
| `802f92e0` | `MonitorFocus` | 344 | Testi: `%d %d`, `Somehow, the number below 2 doesn't work ...`. Dati: `bLensFirst` | `sscanf`, `MDSendCommand`, `OsThreadSleepMS`, `I43_GetGPIOEx`, `Printf_B` +1 | in tabella: `sMonitorSensorList` |
| `802f9438` | `MonitorSensorSetTestPixel` | 136 | Testi: `%x%x%x%x%x` | `sscanf`, `SensorSetTestPixel` | in tabella: `sMonitorSensorList` |
| `802f94c0` | `MonitorSetSensorWindow` | 160 | Testi: `%x%d%d%d%d` | `sscanf`, `I43_SetSensorWindow` | `PowerInitCfg` |
| `802f9560` | `MonitorSetImageSize` | 132 | Testi: `%x%d%d`, `I43_SetImageSize( 0x%x, %d, %d )` | `sscanf`, `Printf_B`, `I43_SetImageSize` | in tabella: `sMonitorSensorList` |
| `802f95e4` | `MonitorSetYuvExtension` | 132 | Testi: `%x%d%d`, `I43_SetYuvExtension( 0x%x, %d, %d )` | `sscanf`, `Printf_B`, `I43_SetYuvExtension` | in tabella: `sMonitorSensorList` |
| `802f9668` | `MonitorGetSymbol` | 1148 | Testi: `%c %s`, `.LC`, `%2d. %s` +1. Dati: `AppSetParamArray` | `memset`, `strcpy`, `strupr`, `sscanf`, `strncmp` +3 | `MonitorGetSymbolAddress` |

## Zcam/Zmisc/Monitor/SymbolUtils.c

1 funzioni, da `802f9ae4` a `802f9ae4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802f9ae4` | `MonitorGetSymbolAddress` | 1124 | Testi: `Please resolve ambiguity (0=exit):`, `A:\Main.sort.txt`, `Error opening A:\Main.sort.txt` +1. Dati: `spbyMapBuffer`, `sulMapBufferSize` | `strrchr`, `sscanf`, `MonitorGetSymbol`, `Printf_B`, `scanf` +9 | `MonitorFuncCall`, `MonitorReadVarEx`, `MonitorWriteVar`, `ParseMemoryProtectionParams` |

## Tra Zcam/Zmisc/Monitor/SymbolUtils.c e Zcam/Zmisc/Monitor/Basic.c

36 funzioni, da `802f9f48` a `802fc14c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802f9f48` | `MonitorList` | 336 | Testi: `%s -- %s`. Dati: `sMonitorFunctionList` | `memset`, `sscanf`, `Printf_B` | `MonitorHelp` |
| `802fa098` | `MonitorHelp` | 480 | Testi: `"%s" is not recognized as an internal command. U…`, `Usage: %s %s`. Dati: `uiMonitorListCount`, `sMonitorFunctionList` | `strlen`, `Printf_B`, `MonitorList` | `MonitorSelectModeConfig` |
| `802fa278` | `MonitorQuit` | 8 | Vuota: non fa nulla | — | in tabella: `sMonitorDefaultList` |
| `802fa280` | `MonitorPrompt` | 28 | Breve; unica chiamata a `strncpy`. Dati: `szPrompt` | `strncpy` | `MonitorSetMedia`, `MonitorMount`, `MonitorMountX`, `MonitorCd` |
| `802fa29c` | `MonitorPreParse` | 516 | Testi: `rep`. Dati: `strcpy`, `szLastCommand.0` | `strlen`, `strcpy`, `strcmp` | `MonitorMain`, `MonitorCommandFileCreate` |
| `802fa4a0` | `MonitorCommandGet` | 260 | Testi: `UART Monitor will be closed`, `Failed to get command string (%d)`. Dati: `_libc_data` | `fgets`, `DebugGetMonitorType`, `UartGetUserId`, `clearerr`, `rewind` +1 | `MonitorMain`, `MonitorCommandFileCreate` |
| `802fa5a4` | `MonitorParseAndExec` | 712 | Testi: `MonitorExecCmd`. Dati: `sMonitorFunctionList` | `sscanf`, `OsThreadCreateEx` | `MonitorParse` |
| `802fa86c` | `MonitorParse` | 348 | Testi: `%s>`, `%s is not recognized as an internal command`. Dati: `szPrompt`, `txScratchpadThread.0` | `Printf_B`, `MonitorParseAndExec`, `sscanf` | `I43_MonitorCmd`, `MonitorMountDram`, `MonitorMain`, `MonitorRepeat`, `MonitorCommandFileExecute` +2 |
| `802fa9c8` | `MonitorMain` | 132 | Dati: `monitor_thread_ptr_exit`, `monitor_thread_flag` | `MonitorCommandGet`, `MonitorPreParse`, `MonitorParse` | via puntatore: `MonitorInit` |
| `802faa4c` | `MonitorRepeat` | 420 | Chiama tramite puntatore | `sscanf`, `MonitorParse`, `OsThreadSleepMS`, `strlen` | in tabella: `sMonitorDefaultList` |
| `802fabf0` | `MonitorRegisterFunctions` | 60 | Dati: `uiMonitorListCount`, `sMonitorFunctionList` | — | `MonitorInit`, `AppMonitorRegisterFunctions` |
| `802fac2c` | `MonitorInit` | 216 | Testi: `MON`, `%s>`, `Monitor`. Dati: `sMonitorDefaultList`, `szPrompt`, `uiMonitorListCount` +1 | `MonitorRegisterFunctions`, `Printf_B`, `DebugGetMonitorType`, `OsThreadCreateStatic` | `AppInitMisc` |
| `802fad04` | `MonitorSum` | 60 |  | `sscanf`, `I43_SetUsbMode` | in tabella: `sMonitorBasic` |
| `802fad40` | `MonitorDlcd` | 432 | Chiama tramite puntatore | `sscanf`, `HceIsCamonG`, `I43_GetParam`, `I43_SetGPIOEx`, `HceGetLcdType` +4 | `MonitorPowerConfig_IdleModeNoDac`, `MonitorPowerConfig_IdleCpuMmuKernelUart`, `MonitorPowerConfig_IdleCpuMmuKernel`, `MonitorPowerConfig_ViewNoDac`, `MonitorPowerConfig_ViewDist` +9 |
| `802faef0` | `MonitorNtsc` | 444 |  | `HceIsCamonG`, `I43_GetParam`, `I43_SetGPIOEx`, `HceGetLcdType`, `HceDlcdUninit` +4 | in tabella: `sMonitorBasic` |
| `802fb0ac` | `MonitorPal` | 444 |  | `HceIsCamonG`, `I43_GetParam`, `I43_SetGPIOEx`, `HceGetLcdType`, `HceDlcdUninit` +4 | in tabella: `sMonitorBasic` |
| `802fb268` | `MonitorHd` | 68 |  | `HceGetLcdType`, `HceDlcdUninit`, `I43_SetVideoFormat` | in tabella: `sMonitorBasic` |
| `802fb2ac` | `MonitorHdFormat` | 84 |  | `sscanf`, `DisplayGetHandle`, `DisplaySetCaps` | in tabella: `sMonitorBasic` |
| `802fb300` | `MonitorSetParam` | 124 | Testi: `%x %d`, `I43_SetParamLong(0x%x, %d)` | `sscanf`, `Printf_B`, `I43_SetParamLong` | `PowerInitCfg`, `MonitorPowerConfig_ViewDist` |
| `802fb37c` | `MonitorGetParam` | 92 | Testi: `0x%X = 0x%X` | `sscanf`, `I43_GetParamLong`, `Printf_B` | in tabella: `sMonitorBasic` |
| `802fb3d8` | `MonitorSetMode` | 380 | Testi: `current mode is 0x%02X`, `cedwedd`, `cewf`. Dati: `bFirst.9`, `ulDefaultAwbHorGridSize.10`, `ulDefaultAwbVerGridSize.11` +2 | `sscanf`, `I43_SetMode`, `AppGetStatus`, `Printf_B`, `I43_SetParamLong` +2 | `MonitorPowerConfig_ViewNoDac`, `MonitorPowerConfig_ViewDist`, `MonitorPowerConfig_Mpeg4RecNoAudNoDvs`, `MonitorPowerConfig_Mpeg4RecNoAudDvs`, `MonitorPowerConfig_Mpeg4RecAudNoDvs` +6 |
| `802fb554` | `MonitorSelectModeConfig` | 500 | Testi: `%s %s`, `Selected for mode type %s configuration "%s".`, `NOP` +11. Dati: `_libc_data` | `sscanf`, `Printf_B`, `strcmp`, `I43_SelectModeConfig`, `fwrite` +2 | in tabella: `sMonitorBasic` |
| `802fb748` | `MonitorSmdbDump` | 396 | Testi: `%s %s %s`, `NOP`, `VIEW` +7. Dati: `_libc_data` | `sscanf`, `SmdbDumpDb`, `strcmp`, `fprintf`, `SmdbDumpSlotMac` | in tabella: `sMonitorBasic` |
| `802fb8d4` | `MonitorViewDlcd` | 108 |  | `MonitorSetMode`, `OsThreadSleepMS`, `MonitorDlcd` | in tabella: `sMonitorBasic` |
| `802fb940` | `MonitorConfigCapture` | 128 | Testi: `%d %d`, `ulConfig(0x%x), ulOperand(0x%x)` | `sscanf`, `Printf_B`, `AppConfigCapture` | `MonitorPowerConfig_Mpeg4RecNoAudDvs`, `MonitorPowerConfig_Mpeg4RecAudDvs` |
| `802fb9c0` | `MonitorConfigMovie` | 68 | Testi: `%d %d` | `sscanf`, `AppConfigMovie` | in tabella: `sMonitorBasic` |
| `802fba04` | `MonitorConfigPreview` | 68 | Testi: `%d %d` | `sscanf`, `AppConfigPreview` | in tabella: `sMonitorBasic` |
| `802fba48` | `MonitorDumpThreadTable` | 64 |  | `sscanf`, `OsDumpThreadTable` | via puntatore: `MonitorDumpThreadTableCop` |
| `802fba88` | `MonitorThreadResetCounters` | 16 | Breve; unica chiamata a `OsThreadResetCounters` | `OsThreadResetCounters` | in tabella: `sMonitorBasic` |
| `802fba98` | `MonitorDumpThreadXTable` | 540 | Testi: `Thread Name             Pri Status          Run …`, `-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=…`, `%-16s` +3. Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_libc_data` +1 | `READ_HW_VER_C10`, `fwrite`, `OsThreadStackUsage`, `fprintf`, `OsThreadDecodeState` +1 | via puntatore: `MonitorDumpThreadXTableCop` |
| `802fbcb4` | `MonitorDumpTimerTable` | 16 | Breve; unica chiamata a `OsDumpTimerTable` | `OsDumpTimerTable` | via puntatore: `MonitorDumpTimerTableCop` |
| `802fbcc4` | `MonitorDumpQueueTable` | 16 | Breve; unica chiamata a `OsSysDumpQueueTable` | `OsSysDumpQueueTable` | via puntatore: `MonitorDumpQueueTableCop` |
| `802fbcd4` | `MonitorDumpQueueInfo` | 1084 | Testi: `Queue Information: %s`, `-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=…`, `Suspended Threads: (%d Thread%c)` +5. Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_queue_created_ptr` +1 | `READ_HW_VER_C10`, `sscanf`, `fprintf`, `fwrite`, `fputc` | via puntatore: `MonitorDumpQueueInfoCop` |
| `802fc110` | `MonitorDumpEventTable` | 16 | Breve; unica chiamata a `OsSysDumpEventTable` | `OsSysDumpEventTable` | via puntatore: `MonitorDumpEventTableCop` |
| `802fc120` | `MonitorDumpSemaphoreMutexTable` | 44 |  | `OsSysDumpMutexTable`, `OsSysDumpSemaphoreTable` | via puntatore: `MonitorDumpSemaphoreMutexTableCop` |
| `802fc14c` | `MonitorDumpIsrTable` | 16 | Breve; unica chiamata a `OsSysDumpIsrTable` | `OsSysDumpIsrTable` | in tabella: `sMonitorBasic` |

## Zcam/Zmisc/Monitor/Basic.c

55 funzioni, da `802fc15c` a `802ff79c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802fc15c` | `HoldBlockBuffer` | 480 | Testi: `Holding block to index %d:`, `psBlock: %d %d %d %d %d %d 0x%X`, `To 0x%x`. Dati: `_libc_data`, `asDebugBlockBuffers`, `abyDebugBitsPerSample` | `Printf_B`, `fprintf`, `PoolAllocEx`, `memcpy` | — |
| `802fc33c` | `ReleaseBlockBuffer` | 108 | Testi: `Releasing block index %d:`. Dati: `asDebugBlockBuffers` | `Printf_B`, `PoolFreeEx` | — |
| `802fc3a8` | `DumpBlockToFile` | 684 | Testi: `Dumping block:`, `psBlock: %d %d %d %d %d %d 0x%X`, `To %s`. Dati: `_libc_data` | `AppMediaGetCurrentHandle`, `Printf_B`, `fprintf`, `PoolAllocEx`, `_fx_file_open` +5 | `DumpBlockIndexToFile` |
| `802fc654` | `ReadBlockFromFile` | 632 | Testi: `Try open %s`, `Reading into block:`, `psBlock: %d %d %d %d %d %d 0x%X` +1. Dati: `_libc_data` | `AppMediaGetCurrentHandle`, `PoolAllocEx`, `Printf_B`, `_fx_file_open`, `fprintf` +3 | — |
| `802fc8cc` | `DumpBlockIndexToFile` | 64 | Dati: `abyDebugBitsPerSample`, `asDebugBlockBuffers` | `DumpBlockToFile` | — |
| `802fc90c` | `BufferDump` | 200 | Testi: `c 0x%x %d` | `sprintf`, `MonitorDump`, `fprintf`, `fputc` | — |
| `802fc9d4` | `MonitorPlayerDump` | 16 | Breve; unica chiamata a `BrowseMpeg4Debug` | `BrowseMpeg4Debug` | in tabella: `sMonitorBasic` |
| `802fc9e4` | `MonitorFuncCall` | 1668 | Chiama una funzione a un indirizzo scelto. Testi: `No parameters were specified`, `Wrong number of arguments.`, `Function matching '%s' was not found.` +1. Dati: `DcuSlotMachineSwitchToPage` | `memset`, `Printf_B`, `sscanf`, `strncmp`, `MonitorGetSymbolAddress` +3 | in tabella: `sMonitorBasic` |
| `802fd068` | `MonitorReadGppRam` | 116 | Testi: `0x%X = 0x%X` | `sscanf`, `Printf_B` | in tabella: `sMonitorBasic` |
| `802fd0dc` | `MonitorGetStatusRegister` | 88 | Testi: `SR1: %04X`, `SR2: %04X` | `I43_QueryStatus`, `Printf_B` | in tabella: `sMonitorBasic` |
| `802fd134` | `MonitorCguStat` | 64 |  | `CguPrintStatistics` | in tabella: `sMonitorBasic` |
| `802fd174` | `MipsSingleTest` | 132 | Dati: `gulChipFreq` | `_tx_counter_get` | `MipsTest` |
| `802fd1f8` | `MipsTest` | 188 | Testi: `Number of MIPS is %d.%02d`. Dati: `_libc_data` | `MipsSingleTest`, `fprintf` | via puntatore: `MonitorRunMipsTest` |
| `802fd2b4` | `MonitorRunMipsTest` | 196 | Testi: `MIPS test will run on %d million operations...`, `MipsTest`. Dati: `_libc_data` | `sscanf`, `fprintf`, `OsThreadCreateEx` | via puntatore: `MonitorRunMipsTestCop` |
| `802fd378` | `MonitorRunMipsTestCop` | 24 | Breve; unica chiamata a `RunUtilityThreadOnCop` | `RunUtilityThreadOnCop` | in tabella: `sMonitorBasic` |
| `802fd390` | `MonitorCpuLoad` | 160 | Testi: `CPU load checker started. Type 'cpu' again to ge…`. Dati: `bFirst.8` | `sscanf`, `Printf_B`, `OsSysDumpCpuLoad`, `OsSysCheckRunCpuTest` | in tabella: `sMonitorBasic` |
| `802fd430` | `MonitorVersion` | 16 | Breve; unica chiamata a `AppPrintVersion` | `AppPrintVersion` | in tabella: `sMonitorBasic` |
| `802fd440` | `MonitorSetCurrentImage` | 60 |  | `sscanf`, `I43_SetCurrentImage` | `MonitorPowerConfig_PlayMovie` |
| `802fd47c` | `MonitorProfiler` | 20 | Breve; unica chiamata a `Printf_B`. Testi: `Please define PROFILER in order to profile` | `Printf_B` | in tabella: `sMonitorBasic` |
| `802fd490` | `MonitorCommandFileCreate` | 852 | Testi: `Command file name was not specified.`, `B:\`, `Command file %s could not be created.` +11 | `Printf_B`, `strcat`, `AppResourceGetPath`, `_fx_file_delete`, `_fx_file_create` +8 | in tabella: `sMonitorBasic` |
| `802fd7e4` | `MonitorCommandFileExecute` | 652 | Testi: `Command file name was not specified.`, `B:\`, `Command file %s could not be opened.` +3 | `Printf_B`, `strcat`, `AppResourceGetPath`, `_fx_directory_information_get`, `_fx_file_open` +5 | in tabella: `sMonitorBasic` |
| `802fda70` | `MonitorDelay` | 68 |  | `sscanf`, `OsThreadSleepMS` | in tabella: `sMonitorBasic` |
| `802fdab4` | `MonitorWavPlay` | 84 |  | `sscanf`, `AppMediaGetCurrentHandle`, `ApsWavPlay` | in tabella: `sMonitorBasic` |
| `802fdb08` | `MonitorMp3Play` | 20 | Breve; unica chiamata a `AppRecordPlayAudio` | `AppRecordPlayAudio` | in tabella: `sMonitorBasic` |
| `802fdb1c` | `MonitorPlaybackClipCmd` | 68 | Testi: `%d %d` | `sscanf`, `AppPlaybackClipCmd` | `MonitorPowerConfig_PlayMovie` |
| `802fdb60` | `MonitorMpeg4Video` | 72 |  | `I43_ConfigCapture` | in tabella: `sMonitorBasic` |
| `802fdba8` | `MonitorWmvVideo` | 72 |  | `I43_ConfigCapture` | in tabella: `sMonitorBasic` |
| `802fdbf0` | `MonitorWmvmVideo` | 72 |  | `I43_ConfigCapture` | in tabella: `sMonitorBasic` |
| `802fdc38` | `MonitorMp4Video` | 72 |  | `I43_ConfigCapture` | in tabella: `sMonitorBasic` |
| `802fdc80` | `MonitorH264Video` | 72 |  | `I43_ConfigCapture` | in tabella: `sMonitorBasic` |
| `802fdcc8` | `MonitorVisbus` | 984 | Testi: `%c %d`, `This VISBUS mode is currently unsupported...`, `0x%08X <- 0x%08X (%d)` +5. Dati: `_libc_data` | `sscanf`, `Printf_B`, `fprintf` | in tabella: `sMonitorBasic` |
| `802fe0a0` | `TapeProc` | 140 | Dati: `txTapeEvents` | `DirectMovieGetGraphDefaultProc`, `_tx_event_flags_set` | via puntatore: `MonitorTapeRecorder` |
| `802fe12c` | `MonitorTapeRecorder` | 1016 | Testi: `%s %d`, `wav`, `wma` +7. Dati: `uiAppDcfNumberingMode`, `txTapeEvents`, `szPreparedMsg` +1 | `AppMediaGetCurrentHandle`, `sscanf`, `strcmp`, `ApsAvLoadCopCodeBuf`, `HceSetAudioCode` +16 | in tabella: `sMonitorBasic` |
| `802fe524` | `MonitorGetLastError` | 56 | Testi: `LastError %d` | `LastErrorGet`, `Printf_B` | in tabella: `sMonitorBasic` |
| `802fe55c` | `MonitorPhotoFrame` | 132 | Testi: `%d %s %d` | `sscanf`, `I43_PipAddPhotoFrame` | in tabella: `sMonitorBasic` |
| `802fe5e0` | `MonitorTestPtpDb` | 148 | Testi: `Righty then!`, `Setting profile to %d`, `OK, Initializing` | `Printf_B`, `sscanf`, `PtpDbSetProfile`, `PtpDbInit` | — |
| `802fe674` | `MonitorPtpDbSetProfile` | 60 |  | `sscanf`, `PtpDbSetProfile` | — |
| `802fe6b0` | `MonitorDumpPtpDb` | 16 | Breve; unica chiamata a `PtpDbDump` | `PtpDbDump` | — |
| `802fe6c0` | `MonitorReadRegisterShadow` | 88 | Testi: `0x%x - %d` | `sscanf`, `IpDebugGetRegister`, `Printf_B` | in tabella: `sMonitorBasic` |
| `802fe718` | `MonitorWriteRegisterShadow` | 68 | Testi: `%x %x` | `sscanf`, `IpDebugSetRegister` | in tabella: `sMonitorBasic` |
| `802fe75c` | `MonitorC2CCalibrate` | 1616 | Testi: `-delay`, `-vsync`, `RAW READY` +6. Dati: `VideoTimeout`, `AppSetParamLong` | `strtok`, `SensorGetFields`, `strcmp`, `strtol`, `I43_SetParam` +11 | in tabella: `sMonitorBasic` |
| `802fedac` | `MonitorImageSize` | 112 | Testi: `%X %d %d`, `image size %X %d %d` | `sscanf`, `AppSetImageSize`, `Printf_B` | `MonitorPowerConfig_ViewNoDac`, `MonitorPowerConfig_ViewDist`, `MonitorPowerConfig_Mpeg4RecNoAudNoDvs`, `MonitorPowerConfig_Mpeg4RecNoAudDvs`, `MonitorPowerConfig_Mpeg4RecAudNoDvs` +3 |
| `802fee1c` | `MonitorDumpThreadTableCop` | 24 | Breve; unica chiamata a `RunUtilityThreadOnCop` | `RunUtilityThreadOnCop` | in tabella: `sMonitorBasic` |
| `802fee34` | `MonitorThreadResetCountersCop` | 24 | Breve; unica chiamata a `RunUtilityThreadOnCop` | `RunUtilityThreadOnCop` | in tabella: `sMonitorBasic` |
| `802fee4c` | `MonitorDumpThreadXTableCop` | 24 | Breve; unica chiamata a `RunUtilityThreadOnCop` | `RunUtilityThreadOnCop` | in tabella: `sMonitorBasic` |
| `802fee64` | `MonitorDumpTimerTableCop` | 24 | Breve; unica chiamata a `RunUtilityThreadOnCop` | `RunUtilityThreadOnCop` | in tabella: `sMonitorBasic` |
| `802fee7c` | `MonitorDumpQueueTableCop` | 24 | Breve; unica chiamata a `RunUtilityThreadOnCop` | `RunUtilityThreadOnCop` | in tabella: `sMonitorBasic` |
| `802fee94` | `MonitorDumpQueueInfoCop` | 24 | Breve; unica chiamata a `RunUtilityThreadOnCop` | `RunUtilityThreadOnCop` | in tabella: `sMonitorBasic` |
| `802feeac` | `MonitorDumpEventTableCop` | 24 | Breve; unica chiamata a `RunUtilityThreadOnCop` | `RunUtilityThreadOnCop` | in tabella: `sMonitorBasic` |
| `802feec4` | `MonitorDumpSemaphoreMutexTableCop` | 24 | Breve; unica chiamata a `RunUtilityThreadOnCop` | `RunUtilityThreadOnCop` | in tabella: `sMonitorBasic` |
| `802feedc` | `MonitorTimingVisIsr` | 24 | Breve; unica chiamata a `TimingMark`. Testi: `---VIS---` | `TimingMark` | via puntatore: `MonitorTimeCheck` |
| `802feef4` | `MonitorTimeCheck` | 1676 | Testi: `\Timing.srp`, `\Timing.log`, `srp` +21. Dati: `uiOnStatus.7`, `AppGetParamLong`, `TimingCreateTimeScript` +1 | `strlen`, `PoolAllocEx`, `strcpy`, `strtok`, `strcmp` +15 | `MonitorSingleZoom`, `MonitorPowerConsumptionGo` |
| `802ff580` | `MonitorReadFs` | 384 | Testi: `MonitorReadFs Alloc : Error`, `I:\rfstest.bin`, `MonitorReadFs : Done` +2 | `PoolAllocEx`, `DirectFsFileOpen`, `DirectFsFileRead`, `OsThreadSleepMS`, `PoolFreeEx` +2 | in tabella: `sMonitorBasic` |
| `802ff700` | `MonitorEnStat` | 156 | Testi: `MASK:`, `0x%08X 0x%08X 0x%08X`, `0x%08X`. Dati: `ulCguUnitMask` | `Printf_B`, `CguUnitGetEnabled`, `OsThreadSleepMS` | in tabella: `sMonitorBasic` |
| `802ff79c` | `MonitorWriteFs` | 476 | Testi: `I:\wfstest1.bin`, `MonitorWriteFs Write :  Error`, `MonitorWriteFs : Done` +2 | `PoolAllocEx`, `DirectFsFileOpen`, `OsThreadSleepMS`, `DirectFsFileWrite`, `Printf_B` +2 | in tabella: `sMonitorBasic` |

## Tra Zcam/Zmisc/Monitor/Basic.c e Zcam/Zmisc/Monitor/Memory.c

26 funzioni, da `802ff978` a `80300fa0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802ff978` | `MonitorCguConfigEnable` | 756 | Testi: `%x %d %d`, `Not a valid clock id: 0x%X`, `Achieved frequency in Hz: %d` +3 | `sscanf`, `Printf_B`, `CguClkConfig`, `CguClkSetEnabled`, `GpioGroupSelect` +6 | in tabella: `sMonitorBasic` |
| `802ffc6c` | `MonitorCguDisable` | 68 |  | `sscanf`, `CguClkSetEnabled` | in tabella: `sMonitorBasic` |
| `802ffcb0` | `MonitorReadRingOsc` | 356 | Testi: `RO %u counter = %u`. Dati: `gulChipFreq`, `ulOscCounts.5`, `ulOscPrevCounts.6` | `sscanf`, `_tx_thread_interrupt_control`, `Printf_B` | in tabella: `sMonitorBasic` |
| `802ffe14` | `MonitorTlb` | 48 |  | `strtol`, `tlb_map_zero` | in tabella: `sMonitorBasic` |
| `802ffe44` | `MonitorRecorderSetGop` | 92 | Testi: `MonitorRecorderSetGop %d` | `sscanf`, `StillMpeg4SetParam`, `Printf_B` | in tabella: `sMonitorBasic` |
| `802ffea0` | `MonitorRecorderSetMaxBFrames` | 92 | Testi: `MonitorRecorderSetMaxBFrames %d` | `sscanf`, `StillMpeg4SetParam`, `Printf_B` | in tabella: `sMonitorBasic` |
| `802ffefc` | `MonitorMovieTimeMarkStart` | 48 |  | `TimingAllocate`, `TimingStart` | in tabella: `sMonitorBasic` |
| `802fff2c` | `MonitorMovieTimeMarkStop` | 176 | Testi: `[PP] - Start`, `[PP] - Stop`, `[VC] - Start` +7 | `TimingStop`, `TimingDumpStat`, `TimingFree` | in tabella: `sMonitorBasic` |
| `802fffdc` | `MonitorPowerConsumptionGo` | 580 | Testi: `Configured to XLGPIO %d!`, `PWRC end`, `stop -nodump -logname pwrc%03d.log` +10. Dati: `uiXlGpio.4`, `uiLogNumber.3`, `MonitorFuncCall` | `sscanf`, `Printf_B`, `GpioGroupConfig`, `GpioGroupSelect`, `GpioGroupSet` +4 | — |
| `80300220` | `MonitorPowerStateTime` | 64 |  | `AppMediaGetHandle`, `PowerStateTime` | in tabella: `sMonitorBasic` |
| `80300260` | `MonitorGetCurrentImageIndices` | 328 | Testi: `Current Image Indices %d %d`, `Time: %d counts %.3f ms` | `_tx_counter_get`, `I43_GetCurrentImageIndices`, `Printf_B`, `__floatsidf`, `__divdf3` +1 | in tabella: `sMonitorBasic` |
| `803003a8` | `MonitorGetCurrentImage` | 84 | Testi: `Current Image Index %d` | `sscanf`, `I43_GetCurrentImage`, `Printf_B` | in tabella: `sMonitorBasic` |
| `803003fc` | `MonitorAddMultiConfig` | 136 | Testi: `Error: can not add UsbMode %d`, `Config value = %d.` | `sscanf`, `AppUsbMultiAddConfiguration`, `Printf_B` | in tabella: `sMonitorBasic` |
| `80300484` | `MonitorVScalerTest` | 328 | Testi: `height : %d`. Dati: `tempStruct.1`, `tempStruct.0`, `tempArray.2` | `I43_SetImageProcessingEnable`, `sscanf`, `Printf_B`, `I43_SetImageProcessing` | in tabella: `sMonitorBasic` |
| `803005cc` | `GetAddrWidth` | 136 |  | — | `MonitorWriteLongEx`, `MonitorReadLongEx` |
| `80300654` | `MonitorWriteLongEx` | 416 | Testi: `%X %s`. Dati: `VideoTimeout` | `sscanf`, `strncmp`, `strlen`, `GetAddrWidth`, `strtol` | `MonitorWriteLong`, `MonitorWriteVar` |
| `803007f4` | `MonitorWriteLong` | 16 | Breve; unica chiamata a `MonitorWriteLongEx` | `MonitorWriteLongEx` | in tabella: `sMonitorMemory` |
| `80300804` | `MonitorReadLongEx` | 520 | Testi: `%X %s`, `0x%X = 0x%X`, `dec` +3 | `sscanf`, `GetAddrWidth`, `Printf_B`, `strcmp` | `MonitorReadLong`, `MonitorReadVarEx`, `MonitorWriteVar` |
| `80300a0c` | `MonitorReadLong` | 16 | Breve; unica chiamata a `MonitorReadLongEx` | `MonitorReadLongEx` | in tabella: `sMonitorMemory` |
| `80300a1c` | `MonitorFill` | 100 | Testi: `%x %d %d` | `sscanf` | in tabella: `sMonitorMemory` |
| `80300a80` | `MonitorReadVarEx` | 476 | Testi: `Wrong number of arguments.`, `%s %d %d`, `%s %s %d %d` +2 | `memset`, `Printf_B`, `sscanf`, `MonitorGetSymbolAddress`, `sprintf` +1 | `MonitorReadVar` |
| `80300c5c` | `MonitorReadVar` | 16 | Breve; unica chiamata a `MonitorReadVarEx` | `MonitorReadVarEx` | in tabella: `sMonitorMemory` |
| `80300c6c` | `MonitorWriteVar` | 468 | Testi: `Wrong number of arguments.`, `%s %s %d %d`, `Variable matching '%s' was not found!!!` +1 | `memset`, `Printf_B`, `sscanf`, `MonitorGetSymbolAddress`, `sprintf` +2 | in tabella: `sMonitorMemory` |
| `80300e40` | `MemoryDump` | 284 | Testi: `%02X`. Dati: `_libc_data` | `fprintf`, `fputc` | `MonitorFlashRead`, `MonitorNandSsfdcReadPhysical`, `MonitorMsReadPhysical`, `MonitorNorReadPhysical`, `MonitorDumpX` +2 |
| `80300f5c` | `MonitorDumpX` | 68 | Testi: `%x %x` | `sscanf`, `MemoryDump` | in tabella: `sMonitorMemory` |
| `80300fa0` | `MonitorDump` | 148 | Testi: `%c %i %i` | `sscanf`, `MemoryDump` | `BufferDump` |

## Zcam/Zmisc/Monitor/Memory.c

4 funzioni, da `80301034` a `80301308`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80301034` | `MonitorMaxAlloc` | 404 | Testi: `Managed to allocate - %d bytes`, `Global Counter = %d`, `Small Global Counter = %d`. Dati: `hGlobalPool`, `hSmallGlobalPool` | `sscanf`, `PoolFreeEx`, `PoolAllocEx`, `Printf_B` | in tabella: `sMonitorMemory` |
| `803011c8` | `MonitorPoolDump` | 188 | Dati: `hGlobalPool`, `hSmallGlobalPool` | `sscanf`, `PoolDumpAll`, `PoolDump` | in tabella: `sMonitorMemory` |
| `80301284` | `MonitorPoolInfoDump` | 132 | Testi: `%d %d` | `PoolInfoDump`, `sscanf` | in tabella: `sMonitorMemory` |
| `80301308` | `MonitorFileDump` | 352 | Testi: `%d%d%s`, `Creating %s from 0x%x for %d bytes` | `AppMediaGetCurrentHandle`, `sscanf`, `Printf_B`, `_fx_file_delete`, `_fx_file_create` +6 | in tabella: `sMonitorMemory` |

## Tra Zcam/Zmisc/Monitor/Memory.c e Zcam/Zmisc/Monitor/Sdio.c

13 funzioni, da `80301468` a `8030214c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80301468` | `MonitorDramSize` | 156 | Testi: `Dram Size:`, `Cannot get dram attributes`, `%3d (0x%3.3X) MByte` +1 | `DcuGetDramAttributes`, `Printf_B` | in tabella: `sMonitorMemory` |
| `80301504` | `MonitorPoolStartLeakDetection` | 48 | Testi: `Resetting leak detection` | `Printf_B`, `PoolLeakDetectResetAll` | in tabella: `sMonitorMemory` |
| `80301534` | `MonitorPoolStopLeakDetection` | 16 | Breve; unica chiamata a `PoolDumpAll` | `PoolDumpAll` | in tabella: `sMonitorMemory` |
| `80301544` | `ParseMemoryProtectionParams` | 1088 | Testi: `error: missing mandatory switch -buf <start_addr…`, `-cb`, `-type` +6. Dati: `VideoTimeout` | `strtok`, `strcmp`, `sscanf`, `Printf_B`, `strncmp` +1 | `MonitorSetMemoryProtectionPA`, `MonitorSetMemoryProtectionVA` |
| `80301984` | `MonitorSetMemoryProtectionPA` | 248 | Testi: `Setting hardware memory protection for physical …` | `ParseMemoryProtectionParams`, `Printf_B`, `DcuMemoryProtectionSetHandler`, `DcuMemoryProtectionConfig`, `DcuMemoryProtectionEnable` | in tabella: `sMonitorMemory` |
| `80301a7c` | `MonitorSetMemoryProtectionVA` | 248 | Testi: `Setting hardware memory protection for virtual a…` | `ParseMemoryProtectionParams`, `Printf_B`, `DcuMemoryProtectionSetHandler`, `DcuMemoryProtectionConfig`, `DcuMemoryProtectionEnable` | in tabella: `sMonitorMemory` |
| `80301b74` | `MonitorDisableMemoryProtection` | 52 | Testi: `Disabling hardware memory protection` | `Printf_B`, `DcuMemoryProtectionEnable` | in tabella: `sMonitorMemory` |
| `80301ba8` | `PrintData` | 408 | Dati: `_libc_data` | `fprintf`, `fputc` | `MonitorSdioReadCIS`, `MonitorSdioReadMultiBytes`, `MonitorSdioReadMultiBlocks` |
| `80301d40` | `GetBlockSizeAddress` | 200 | Chiama tramite puntatore | — | `SdioSetBlockSize`, `SdioGetBlockSize` |
| `80301e08` | `SdioSetBlockSize` | 244 | Testi: `Error!!`. Dati: `uiFcuUnit` | `GetBlockSizeAddress`, `SdioWriteRegister`, `Printf_B` | `MonitorSdioWriteMultiBlocks`, `MonitorSdioReadMultiBlocks`, `MonitorSdioSetBlockSize` |
| `80301efc` | `SdioGetBlockSize` | 252 | Testi: `Error!!`. Dati: `uiFcuUnit` | `GetBlockSizeAddress`, `SdioReadRegister`, `Printf_B` | `MonitorSdioGetBlockSize` |
| `80301ff8` | `MonitorSdioInit` | 340 | Testi: `%d %d`, `No memory exit`, `Memroy exit` +2. Dati: `uiFcuUnit` | `sscanf`, `SdioInit`, `Printf_B`, `SdioWriteRegister` | in tabella: `sMonitorSdio` |
| `8030214c` | `MonitorSdioReadInfo` | 920 | Testi: `Bus width:: SD 4BIT`, `Bus width:: SD 1BIT`, `Card Supports Direct Commands during data transf…` +13. Dati: `uiFcuUnit`, `Reboot`, `ApsAviOpenFileRead` | `SdioReadRegister`, `Printf_B` | in tabella: `sMonitorSdio` |

## Zcam/Zmisc/Monitor/Sdio.c

8 funzioni, da `803024e4` a `80302d70`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `803024e4` | `MonitorSdioReadCIS` | 388 | Dati: `uiFcuUnit` | `SdioGetBufferSize`, `PoolAllocEx`, `SdioReadRegister`, `SdioReadMultiRegisters`, `PoolFreeEx` +1 | in tabella: `sMonitorSdio` |
| `80302668` | `MonitorSdioSwitchBus` | 320 | Testi: `Change SDIO card bus width to 1BIT`, `Change SDIO card bus width to 4BIT`, `error!!` +1. Dati: `uiFcuUnit` | `sscanf`, `Printf_B`, `SdioWriteRegister`, `SdioSetProtocol` | in tabella: `sMonitorSdio` |
| `803027a8` | `MonitorSdioWriteRegister` | 176 | Testi: `%d %x %d`, `Write Register>>`, `Function::%d  Address::0x%x  Value::0x%x`. Dati: `uiFcuUnit` | `sscanf`, `SdioWriteRegister` | in tabella: `sMonitorSdio` |
| `80302858` | `MonitorSdioReadRegister` | 168 | Testi: `%d %x`, `Read Register>>`, `Function::%d  Address::0x%x  Value::0x%x`. Dati: `uiFcuUnit` | `sscanf`, `SdioReadRegister` | in tabella: `sMonitorSdio` |
| `80302900` | `MonitorSdioWriteMultiBytes` | 332 | Testi: `%d %x %d %d`, `Function::%d  Address::0x%x  Size::%d  Value::%d…`, `Success to write multi bytes`. Dati: `uiFcuUnit` | `sscanf`, `Printf_B`, `SdioGetBufferSize`, `PoolAllocEx`, `memset` +1 | in tabella: `sMonitorSdio` |
| `80302a4c` | `MonitorSdioReadMultiBytes` | 336 | Testi: `%d %x %d`, `Function::%d  Address::0x%x  Size::%d`. Dati: `uiFcuUnit` | `sscanf`, `Printf_B`, `SdioGetBufferSize`, `PoolAllocEx`, `SdioReadMultiRegisters` +2 | in tabella: `sMonitorSdio` |
| `80302b9c` | `MonitorSdioWriteMultiBlocks` | 468 | Testi: `%d %x %d %d %d`, `Function::%d  Address::0x%x  Blocksize::%d  Coun…`, `fail to set block size` +1. Dati: `uiFcuUnit` | `sscanf`, `Printf_B`, `SdioGetBufferSize`, `PoolAllocEx`, `memset` +2 | in tabella: `sMonitorSdio` |
| `80302d70` | `MonitorSdioReadMultiBlocks` | 488 | Testi: `%d %x %d %d`, `Function::%d  Addr::0x%x  Blocksize::%d  Count::…`, `fail to set block size`. Dati: `uiFcuUnit` | `sscanf`, `Printf_B`, `SdioGetBufferSize`, `PoolAllocEx`, `SdioSetBlockSize` +3 | in tabella: `sMonitorSdio` |

## Tra Zcam/Zmisc/Monitor/Sdio.c e Zcam/Zmisc/Monitor/Transcoder.c

4 funzioni, da `80302f58` a `80303210`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80302f58` | `MonitorSdioSetBlockSize` | 148 | Testi: `%d %d`, `< Set Block Size >`, `Function::%d   Blocksize::%d` | `sscanf`, `SdioSetBlockSize` | in tabella: `sMonitorSdio` |
| `80302fec` | `MonitorSdioGetBlockSize` | 144 | Testi: `< Get Block Size >`, `Function::%d   Blocksize::%d` | `sscanf`, `SdioGetBlockSize` | in tabella: `sMonitorSdio` |
| `8030307c` | `MonitorSdioWait` | 404 | Testi: `interrupt 0x%X`, `>> Interrupt from function :: 1`, `>> Interrupt from function :: 2` +5. Dati: `uiFcuUnit` | `SdioWait`, `SdioReadRegister`, `Printf_B` | in tabella: `sMonitorSdio` |
| `80303210` | `TranscoderProc` | 184 |  | `DirectMovieGetGraphDefaultProc`, `AppSetStatusEvent` | via puntatore: `MonitorTranscoderCapture` |

## Zcam/Zmisc/Monitor/Transcoder.c

18 funzioni, da `803032c8` a `803041e0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `803032c8` | `MonitorTranscoderCapture` | 1880 | Testi: `%d %s %d %d`, `Failed to run transcoder graph`, `TranscoderSetFileName has FAILED` +10. Dati: `szTranscoderExtension`, `hTranscoderGraph`, `uiAppDcfNumberingMode` +23 | `AppMediaGetCurrentHandle`, `sscanf`, `AppDcfCreateFile`, `DirectMovieGetGraphStop`, `DirectMovieGetGraphDestroy` +28 | in tabella: `sMonitorTranscoder` |
| `80303a20` | `MonitorTranscoderKill` | 108 | Dati: `hTranscoderGraph` | `DirectMovieGetGraphStop`, `DirectMovieGetGraphDestroy` | in tabella: `sMonitorTranscoder` |
| `80303a8c` | `MonitorTranscoderSetPSA` | 164 | Testi: `%d %d`, `Transcoder P search area set to %d X %d`. Dati: `uiPVopMeRangeX`, `uiPVopMeRangeY` | `sscanf`, `Printf_B` | in tabella: `sMonitorTranscoder` |
| `80303b30` | `MonitorTranscoderSetBSA` | 164 | Testi: `%d %d`, `Transcoder B search area set to %d X %d`. Dati: `uiBVopMeRangeX`, `uiBVopMeRangeY` | `sscanf`, `Printf_B` | in tabella: `sMonitorTranscoder` |
| `80303bd4` | `MonitorTranscoderSetGop` | 80 | Testi: `Transcoder gop set to %d`. Dati: `uiTranscoderGop` | `sscanf`, `Printf_B` | in tabella: `sMonitorTranscoder` |
| `80303c24` | `MonitorTranscoderSetMaxBFrame` | 76 | Testi: `Transcoder max b frames set to %d`. Dati: `uiMaxBFrames` | `sscanf`, `Printf_B` | in tabella: `sMonitorTranscoder` |
| `80303c70` | `MonitorTranscoderSetExt` | 76 | Testi: `Extension set to %s`. Dati: `szTranscoderExtension` | `strcpy`, `Printf_B` | in tabella: `sMonitorTranscoder` |
| `80303cbc` | `MonitorTranscoderSetVbr` | 184 | Testi: `%d %d %d`, `Unsupported scale value`, `Constant quality: %2d %2d %2d`. Dati: `uiB`, `uiI`, `uiP` +1 | `sscanf`, `Printf_B` | in tabella: `sMonitorTranscoder` |
| `80303d74` | `MonitorTranscoderSetQuant` | 184 | Testi: `%d %d %d`, `Unsupported scale value`, `Constant quant: %2d %2d %2d`. Dati: `uiB`, `uiI`, `uiP` +1 | `sscanf`, `Printf_B` | in tabella: `sMonitorTranscoder` |
| `80303e2c` | `MonitorTranscoderSetCbr` | 88 | Testi: `Constant bit rate %d`. Dati: `uiTranscoderCompressionRatio`, `uiBrcMode` | `sscanf`, `Printf_B` | in tabella: `sMonitorTranscoder` |
| `80303e84` | `MonitorTranscoderSetBrcWindow` | 76 | Testi: `Brc window size: %d`. Dati: `uiBrcWindow` | `sscanf`, `Printf_B` | in tabella: `sMonitorTranscoder` |
| `80303ed0` | `MonitorTranscoderSetConstType` | 148 | Testi: `Turn on const type`, `Turn off const type`. Dati: `bConstType` | `sscanf`, `strcmp`, `Printf_B` | in tabella: `sMonitorTranscoder` |
| `80303f64` | `MonitorTranscoderSetConversionRate` | 76 | Testi: `Conversion rate set to %d`. Dati: `uiConversionRate` | `sscanf`, `Printf_B` | in tabella: `sMonitorTranscoder` |
| `80303fb0` | `MonitorTranscoderStabilizerEnable` | 144 | Testi: `Stabilization %s`, `Off`. Dati: `bStabilization` | `sscanf`, `strcmp`, `Printf_B` | in tabella: `sMonitorTranscoder` |
| `80304040` | `MonitorTranscoderMode` | 136 | Testi: `stab`, `Normal`, `Transcoder mode %s` +1. Dati: `uiTranscoderMode` | `sscanf`, `strcmp`, `Printf_B` | in tabella: `sMonitorTranscoder` |
| `803040c8` | `MonitorTranscoderSetBrcLevel` | 68 | Testi: `Transcoder brc level control: %d`. Dati: `uiBrcLevel` | `strtol`, `Printf_B` | in tabella: `sMonitorTranscoder` |
| `8030410c` | `AudioTranscoderProc` | 212 | Dati: `txAudioTransEvents` | `DirectMovieGetGraphDefaultProc`, `AppSetStatusEvent`, `_tx_event_flags_set` | via puntatore: `MonitorAudioTranscoderCapture` |
| `803041e0` | `MonitorAudioTranscoderCapture` | 1268 | Testi: `%d %s %s %d %d`, `wma`, `wav` +15. Dati: `szOutAudioTranscoderExtension`, `szInAudioTranscoderExtension`, `uiAppDcfNumberingMode` +4 | `AppMediaGetCurrentHandle`, `sscanf`, `strcmp`, `AppDcfCreateFile`, `Printf_B` +16 | in tabella: `sMonitorTranscoder` |

## Tra Zcam/Zmisc/Monitor/Transcoder.c e Zcam/Zmisc/Monitor/MonitorCache.c

5 funzioni, da `803046d4` a `803048e8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `803046d4` | `MonitorTranscoderSetCodec` | 224 | Testi: `mpeg4`, `mpeg2`, `Codec id set to %d` +3. Dati: `uiCodec` | `sscanf`, `strcmp`, `Printf_B` | in tabella: `sMonitorTranscoder` |
| `803047b4` | `MonitorTranscoderSetVlcTables` | 80 | Testi: `%d %d %d %d`. Dati: `uiWmvMvdTable`, `uiWmvCbpTable`, `uiWmvAcTable` +1 | `sscanf` | in tabella: `sMonitorTranscoder` |
| `80304804` | `MonitorTranscoderSetInputSize` | 36 | Breve; unica chiamata a `sscanf`. Testi: `%d %d`. Dati: `uiFrameWidth`, `uiFrameHeight` | `sscanf` | in tabella: `sMonitorTranscoder` |
| `80304828` | `AppMonitorRegisterFunctions` | 192 | Dati: `sMonitorFsList`, `sMonitorAlgorithmsList`, `sMonitorSensorList` +10 | `MonitorRegisterFunctions` | in tabella: `sSectionInit` |
| `803048e8` | `CacheInfoPrint` | 136 | Testi: `[No Cache found!]`, `%d ways X %d sets X %d bytes per line = %d bytes…`. Dati: `_libc_data` | `fwrite`, `fprintf` | `MonitorCacheTest` |

## Zcam/Zmisc/Monitor/MonitorCache.c

1 funzioni, da `80304970` a `80304970`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80304970` | `MonitorCacheTest` | 2756 | Testi: `penalty`, `miss`, `gallow` +31. Dati: `_libc_data`, `gulChipFreq`, `ApsAviOpenFileWrite` +1 | `strtok`, `strtoul`, `strcmp`, `DcuCacheAllowGet`, `fprintf` +14 | via puntatore: `MonitorCacheTestCop` |

## Tra Zcam/Zmisc/Monitor/MonitorCache.c e Zcam/Zmovie/Services/ApsAv.c

4 funzioni, da `80305434` a `803055bc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80305434` | `MonitorCacheTestCop` | 24 | Breve; unica chiamata a `RunUtilityThreadOnCop` | `RunUtilityThreadOnCop` | in tabella: `sMonitorCache` |
| `8030544c` | `MonitorLockedTestFunction` | 360 | Testi: `1000000-nop loop duration %d [gclk] = %d[nsec]`. Dati: `gulChipFreq` | `_tx_thread_interrupt_control`, `CguUnitGetEnabled`, `DcuSelfRefreshMode`, `Printf_B` | via puntatore: `MonitorRunLocked` |
| `803055b4` | `_MonitorLockedTestFunction_END` | 8 | Vuota: non fa nulla | — | via puntatore: `MonitorRunLocked` |
| `803055bc` | `MonitorRunLocked` | 580 | Testi: `%x %x %x`, `runlocked %x %x %x`, `Failed locking stack of %d bytes starting at 0x%…` +5. Dati: `_libc_data` | `sscanf`, `fprintf`, `CpuCacheFetchLock`, `CpuCacheUnlock`, `fwrite` | in tabella: `sMonitorCache` |
