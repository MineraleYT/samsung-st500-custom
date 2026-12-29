# Debug monitor commands

[Home](README.md)

The firmware contains a command line for developers. The descriptions are the original ones written in the firmware.

Commands reach the code from three places: the `MonitorMain` thread, the function `I43_MonitorCmd` and the internal USB command `OnMonitorCmd`. The easiest way seems to be [USB remote control](controllo-remoto-usb.md), command `ef`; it has **not been tested**, and the printed text does not come back to the computer. The serial console is not available in normal use: `MonitorMain` exits when `HceMain` starts. Some commands write straight to memory or move the motors: do not use them blindly. Which commands only read and which to avoid: [monitor study](../analisi/studio/monitor.md).

## AlgorithmsList

| Command | Parameters | Original description | Function |
|---|---|---|---|
| `cr` | `<compression ratio>` | Set compression ratio | [`MonitorSetCompressionRatio`](monitor/funzioni-01.md) |
| `ei` | `<op> <p1> <p2> <p3> <p4>` | Edit Image | [`MonitorEditImage`](monitor/funzioni-01.md) |
| `getexp` | `ode 0-3]` | Get exposure/gain | [`MonitorGetExposure`](monitor/funzioni-01.md) |
| `setexp` | `<New exposure>` | Set current exposure | [`MonitorSetExposure`](monitor/funzioni-01.md) |
| `wbs` | `<R> <G> <B>` | Set WB scalers | [`MonitorSetWbScalers`](monitor/funzioni-01.md) |
| `wbg` |  | Get WB scalers | [`MonitorGetWbScalers`](monitor/funzioni-01.md) |
| `wbm` | `<Mode>` | Set AWB mode | [`MonitorSetAwbMode`](monitor/funzioni-01.md) |
| `aem` | `<Mode>` | Set AE mode | [`MonitorSetAeMode`](monitor/funzioni-01.md) |
| `afwinget` |  | Get window AF values | [`MonitorSetAfGetWindowValues`](monitor/funzioni-01.md) |
| `afwinset` |  | Set window AF dimensions | [`MonitorSetAfSetWindowDimensions`](monitor/funzioni-01.md) |
| `wbcalib` |  |  | [`MonitorWbCalibrate`](monitor/funzioni-01.md) |
| `stat` | `<pattern>` | Set statistics pattern | [`MonitorSetStatisticsPattern`](monitor/funzioni-01.md) |
| `statdebug` | `<on/off>` | Print statistics on/off | [`MonitorStatisticsDebug`](monitor/funzioni-01.md) |
| `algtime` |  | Print algorithms time statistics | [`MonitorAlgTime`](monitor/funzioni-01.md) |
| `aecfg` | `<TargetWall> <MaxPl> <PlPercentage>` | Set AE configuration | [`MonitorAeConfig`](monitor/funzioni-01.md) |

## GStabilizer

| Command | Parameters | Original description | Function |
|---|---|---|---|
| `gstab` | `<input_obj> <ext> <start_time> <end_time>` |  | [`MonitorGStabilizerCapture`](monitor/funzioni-01.md) |
| `gskill` | `<>` | Exit GStabilizer | [`MonitorGStabilizerKill`](monitor/funzioni-01.md) |
| `gsgop` | `<gop size>` | Set GStabilizer gop size | [`MonitorGStabilizerSetGop`](monitor/funzioni-01.md) |
| `gssaP` | `<PSA X> <PSA Y>` | Set GStabilizer P frame search area | [`MonitorGStabilizerSetPSA`](monitor/funzioni-01.md) |
| `gssaB` | `<BSA X> <BSA Y>` | Set GStabilizer B frame search area | [`MonitorGStabilizerSetBSA`](monitor/funzioni-01.md) |
| `gsext` | `<extension>` | Set GStabilizer file extension | [`MonitorGStabilizerSetExt`](monitor/funzioni-01.md) |
| `gsrb` | `<max b frames>` | Set max b frames | [`MonitorGStabilizerSetMaxBFrame`](monitor/funzioni-01.md) |
| `gsvbr` | `<Si> <Sp> <Sb>` | Set constant quality scalers | [`MonitorGStabilizerSetVbr`](monitor/funzioni-01.md) |
| `gscbr` | `<Bit rate>` | Set constant bitrate value | [`MonitorGStabilizerSetCbr`](monitor/funzioni-01.md) |
| `gswin` | `<Window size>` | Set brc window size | [`MonitorGStabilizerSetBrcWindow`](monitor/funzioni-01.md) |
| `gscnst` | `<on/off>` | Set const frame type | [`MonitorGStabilizerSetConstType`](monitor/funzioni-01.md) |
| `gsrate` | `<Rate>` | Set conversion rate | [`MonitorGStabilizerSetConversionRate`](monitor/funzioni-01.md) |
| `gsbrc` | `<level>` | Set bitrate level control | [`MonitorGStabilizerSetBrcLevel`](monitor/funzioni-01.md) |
| `gscodec` | `<codec>` | Set codec (mpeg4/mpeg2/wmva/wmvm) | [`MonitorGStabilizerSetCodec`](monitor/funzioni-01.md) |
| `gsvlc` | `<vlc tables>` | Set vlc table (ac/dc/mvd/cbp) | [`MonitorGStabilizerSetVlcTables`](monitor/funzioni-01.md) |
| `gscq` | `<Bit rate>` | Set constant bitrate value | [`MonitorGStabilizerSetQuant`](monitor/funzioni-01.md) |
| `gsinsize` | `<Bit rate>` | Set constant bitrate value | [`MonitorGStabilizerSetInputSize`](monitor/funzioni-01.md) |

## Custom

| Command | Parameters | Original description | Function |
|---|---|---|---|
| `custom` | `<var 1> <var 2>` | Print the input numbers | [`MonitorCustom`](monitor/funzioni-01.md) |

## PowerMeasure

| Command | Parameters | Original description | Function |
|---|---|---|---|
| `pwridle01` | `<Raw W> <VB H> <Vopu scale factor>` | leakage measurements | [`MonitorPowerConfig_Leakage`](monitor/funzioni-01.md) |
| `pwridle02` | `<Raw W> <VB H> <Vopu scale factor>` | cgu sleep mode | [`MonitorPowerConfig_CguSleepMode`](monitor/funzioni-01.md) |
| `pwridle03` | `<Raw W> <VB H> <Vopu scale factor>` | cgu deep sleep mode | [`MonitorPowerConfig_CguDeepSleepMode`](monitor/funzioni-01.md) |
| `pwridle04` | `<Raw W> <VB H> <Vopu scale factor>` | default idle mode | [`MonitorPowerConfig_DefaultIdleMode`](monitor/funzioni-01.md) |
| `pwridle05` | `<Raw W> <VB H> <Vopu scale factor>` | idle mode no dac | [`MonitorPowerConfig_IdleModeNoDac`](monitor/funzioni-01.md) |
| `pwridle06` | `<Raw W> <VB H> <Vopu scale factor>` | idle:cpu,mmu,ker,uart | [`MonitorPowerConfig_IdleCpuMmuKernelUart`](monitor/funzioni-01.md) |
| `pwridle07` | `<Raw W> <VB H> <Vopu scale factor>` | idle:cpu,mmu,ker | [`MonitorPowerConfig_IdleCpuMmuKernel`](monitor/funzioni-01.md) |
| `pwridle08` | `<Raw W> <VB H> <Vopu scale factor>` | sp:cpu wrk, ker | [`MonitorPowerConfig_SpCpuWorkingKernel`](monitor/funzioni-01.md) |
| `pwridle09` | `<Raw W> <VB H> <Vopu scale factor>` | sp:cpu stk, ker | [`MonitorPowerConfig_SpCpuStuckKernel`](monitor/funzioni-01.md) |
| `pwridle10` | `<Raw W> <VB H> <Vopu scale factor>` | sp:cpu wrk, ker, mmu | [`MonitorPowerConfig_SpCpuWorkingKernelMmu`](monitor/funzioni-01.md) |
| `pwridle11` | `<Raw W> <VB H> <Vopu scale factor>` | sp:cpu stk, ker, mmu | [`MonitorPowerConfig_SpCpuStuckKernelMmu`](monitor/funzioni-01.md) |
| `pwrview` | `<Raw W> <VB H> <Vopu scale factor>` | view mode no dac | [`MonitorPowerConfig_ViewNoDac`](monitor/funzioni-01.md) |
| `pwrmpeg1` | `<Raw W> <VB H> <Vopu scale factor>` | mpeg4 rec: no aud, no Dvs | [`MonitorPowerConfig_Mpeg4RecNoAudNoDvs`](monitor/funzioni-01.md) |
| `pwrmpeg2` | `<Raw W> <VB H> <Vopu scale factor>` | mpeg4 rec: w/ aud, no Dvs | [`MonitorPowerConfig_Mpeg4RecAudNoDvs`](monitor/funzioni-01.md) |
| `pwrmpeg3` | `<Raw W> <VB H> <Vopu scale factor>` | mpeg4 rec: w/ aud, no Dvs | [`MonitorPowerConfig_Mpeg4RecAudDvs`](monitor/funzioni-01.md) |
| `pwrmpeg4` | `<Raw W> <VB H> <Vopu scale factor>` | mpeg4 rec: w/ aud, no Dvs | [`MonitorPowerConfig_Mpeg4RecNoAudDvs`](monitor/funzioni-01.md) |
| `pwrmjpeg1` | `<Raw W> <VB H> <Vopu scale factor>` | mjpeg rec: no aud, no Dvs | [`MonitorPowerConfig_MjpegRecNoAudNoDvs`](monitor/funzioni-01.md) |
| `pwrmjpeg2` | `<Raw W> <VB H> <Vopu scale factor>` | mjpeg rec: w/ aud, no Dvs | [`MonitorPowerConfig_MjpegRecAudNoDvs`](monitor/funzioni-01.md) |
| `pwrstill` | `<Raw W> <VB H> <Vopu scale factor>` | capture and playback still | [`MonitorPowerConfig_CaptureAndPlayStill`](monitor/funzioni-01.md) |
| `pwrplaymov` | `<Raw W> <VB H> <Vopu scale factor> <sci index>` | play cur movie from sd | [`MonitorPowerConfig_PlayMovie`](monitor/funzioni-01.md) |
| `pwrruntest` | `<Raw W> <VB H> <Vopu scale factor> <Use OSD> <Exp val>` | run all tests | [`MonitorPowerConfig_TestSequence`](monitor/funzioni-01.md) |
| `pwrkillall` |  | kills all unnecessary units | [`MonitorPowerKillall`](monitor/funzioni-01.md) |
| `pwrcgusleep` | `<Type of sleep>` | Puts the CGU to sleep | [`MonitorPowerCguSleep`](monitor/funzioni-01.md) |
| `pwrcguon` | `<UnitId>` | CguUnitOn | [`MonitorPowerCguUnitOn`](monitor/funzioni-01.md) |
| `pwrcguoff` | `<UnitId>` | CguUnitOff | [`MonitorPowerCguUnitOff`](monitor/funzioni-01.md) |
| `pwrcguoffall` |  | CguAllUnitsOff | [`MonitorPowerCguAllUnitsOff`](monitor/funzioni-01.md) |
| `pwrtest` |  | Test Power | [`MonitorPowerCguEnabledUnits`](monitor/funzioni-01.md) |
| `pwrsetexp` | `<exposure>` | Sets exposure | [`MonitorPowerChangeExposure`](monitor/funzioni-01.md) |
| `pwruseosd` | `<1/0>` | Determins if OSD is used | [`MonitorPowerSetOsdUsage`](monitor/funzioni-01.md) |
| `pwruselpd` | `<1/0>` | Determins if low pwr demosaic is used | [`MonitorPowerSetLowPowerDemosaic`](monitor/funzioni-01.md) |
| `pwruselpc` | `<1/0>` | Determins if low pwr cylpf is used | [`MonitorPowerSetLowPowerCylpf`](monitor/funzioni-01.md) |

## FsList

| Command | Parameters | Original description | Function |
|---|---|---|---|
| `set_media` | `<media_name>` | Choose media types | [`MonitorSetMedia`](monitor/funzioni-01.md) |
| `smed` | `<media_name>` | Choose media types | [`MonitorSetMedia`](monitor/funzioni-01.md) |
| `format` | `<media>` | Format a media | [`MonitorFormat`](monitor/funzioni-01.md) |
| `mount` | `<media>` | Mount a media | [`MonitorMount`](monitor/funzioni-01.md) |
| `mountx` | `<media>` | Mount a media | [`MonitorMountX`](monitor/funzioni-01.md) |
| `mountdram` |  | Create and Mount Dram media | [`MonitorMountDram`](monitor/funzioni-01.md) |
| `flush` |  | Flush the media | [`MonitorFlush`](monitor/funzioni-01.md) |
| `gms` |  | Get media status | [`MonitorGetMediaStatus`](monitor/funzioni-01.md) |
| `goms` |  | Get Other media status | [`MonitorGetOtherMediaStatus`](monitor/funzioni-01.md) |
| `delall` |  | Delete all DCF objects | [`MonitorFoDeleteAll`](monitor/funzioni-01.md) |
| `delete` | `<object number>` | Delete an object | [`MonitorFoDelete`](monitor/funzioni-01.md) |
| `lock` | `<object number>` | Lock an object | [`MonitorFoLock`](monitor/funzioni-01.md) |
| `unlock` | `<object number>` | Unlock an object | [`MonitorFoUnlock`](monitor/funzioni-01.md) |
| `copy` | `<object number>` | Copy an object | [`MonitorFoCopy`](monitor/funzioni-01.md) |
| `move` | `<object number>` | Move an object | [`MonitorFoMove`](monitor/funzioni-01.md) |
| `copyto` | `<media> <object number>` | Copy an object to another drive | [`MonitorFoCopyInterdrive`](monitor/funzioni-01.md) |
| `dcfdump` | `edia]` | DCF dump | [`MonitorDcfDump`](monitor/funzioni-01.md) |
| `cfread` | `<sector number> [num of sectors]` |  | [`MonitorCfRead`](monitor/funzioni-01.md) |
| `ideread` | `<sector number> [num of sectors]` |  | [`MonitorIdeRead`](monitor/funzioni-01.md) |
| `ataread` | `<sector number> [num of sectors]` |  | [`MonitorAtaRead`](monitor/funzioni-01.md) |
| `sdread` | `<sector number> [num of sectors]` |  | [`MonitorSdRead`](monitor/funzioni-01.md) |
| `msread` | `<sector number> [num of sectors]` |  | [`MonitorMsRead`](monitor/funzioni-01.md) |
| `ssfdcread` | `<sector number> [num of sectors]` |  | [`MonitorSsfdcRead`](monitor/funzioni-01.md) |
| `nandread` | `<sector number> [num of sectors]` |  | [`MonitorNandSeqRead`](monitor/funzioni-01.md) |
| `nandreadp` | `<sector number> [num of sectors]` |  | [`MonitorNandReadPhysical`](monitor/funzioni-01.md) |
| `nandnsread` | `<sector number> [num of sectors]` |  | [`MonitorNandNonSeqRead`](monitor/funzioni-01.md) |
| `nandnsreadp` | `<sector number> [num of sectors]` |  | [`MonitorNandNsrReadPhysical`](monitor/funzioni-01.md) |
| `noraread` | `<sector number> [num of sectors]` |  | [`MonitorNorAmdRead`](monitor/funzioni-01.md) |
| `noriread` | `<sector number> [num of sectors]` |  | [`MonitorNorIntelRead`](monitor/funzioni-01.md) |
| `cd` | `<Path>` | Change directory | [`MonitorCd`](monitor/funzioni-01.md) |
| `cdc` |  | Change dir to first DCF folder | [`MonitorCdDcim`](monitor/funzioni-01.md) |
| `dir` | `<Path>` | List directory's contents | [`MonitorDir`](monitor/funzioni-01.md) |
| `ren` | `<Source Path> <Dest Path>` | Renames a file/directory | [`MonitorRename`](monitor/funzioni-01.md) |
| `mkdir` | `<Path>` | Create a directory | [`MonitorMkDir`](monitor/funzioni-01.md) |
| `del` | `<Path>` | Delete a file/directory | [`MonitorDelete`](monitor/funzioni-01.md) |
| `cfflush` | `<sector number> [num of sectors]` | Flushes contents into file | [`MonitorCfFlush`](monitor/funzioni-01.md) |
| `msflush` | `<sector number> [num of sectors]` | Flushes contents into file | [`MonitorMsFlush`](monitor/funzioni-01.md) |
| `msflushp` | `<sector number> [num of sectors]` | Flushes physical contents into file | [`MonitorMsFlushPhysical`](monitor/funzioni-01.md) |
| `nandflush` | `<sector number> [num of sectors]` | Flushes contents into file | [`MonitorNandSeqReadFlush`](monitor/funzioni-01.md) |
| `nandnsrflush` | `<sector number> [num of sectors]` | Flushes contents into file | [`MonitorNandNonSeqReadFlush`](monitor/funzioni-01.md) |
| `burstmode` | `1(On) or 0(Off)` | Switches read operations mode | [`MonitorBurstMode`](monitor/funzioni-01.md) |
| `msextra` | `<number of blocks> <FileName>` | Flushes extra bytes into file | [`MonitorMsExtraFlush`](monitor/funzioni-01.md) |
| `nandextra` | `<number of blocks> <FileName>` | Flushes extra bytes into file | [`MonitorNandExtraFlush`](monitor/funzioni-01.md) |
| `ssfdcextra` | `<number of blocks> <FileName>` | Flushes extra bytes into file | [`MonitorSsfdcExtraFlush`](monitor/funzioni-01.md) |
| `cferase` | `<sector number> [num of sectors]` | Erase CF sectors | [`MonitorCfErase`](monitor/funzioni-01.md) |
| `nanderase` |  | Erase the whole Nand media | [`MonitorNandErase`](monitor/funzioni-01.md) |
| `ssfdcerase` |  | Erase the whole SSFDC media | [`MonitorSsfdcErase`](monitor/funzioni-01.md) |
| `norerase` |  | Erase the whole Nor media | [`MonitorNorErase`](monitor/funzioni-01.md) |
| `ssfdcreadp` | `<sector number> [num of sectors]` | Read physical sectors | [`MonitorSsfdcReadPhysical`](monitor/funzioni-01.md) |
| `ssfdcwritep` | `<sector number> [num of sectors] [data value] [extra value]` | Write physical sectors | [`MonitorSsfdcWritePhysical`](monitor/funzioni-01.md) |
| `nandwritep` | `<sector number> [num of sectors] [data value] [extra value]` | Write physical sectors | [`MonitorNandWritePhysical`](monitor/funzioni-01.md) |
| `ssfdcreset` |  | Reset SSFDC | [`MonitorSsfdcReset`](monitor/funzioni-01.md) |
| `msreadp` | `<sector number> [num of sectors]` | Read physical sectors | [`MonitorMsReadPhysical`](monitor/funzioni-01.md) |
| `norreadp` | `<sector number> [num of sectors]` | Read physical sectors | [`MonitorNorReadPhysical`](monitor/funzioni-01.md) |
| `cfwrite` | `<sector number> [num of sectors] [data value]` | Write sectors | [`MonitorCfWrite`](monitor/funzioni-01.md) |
| `atawrite` | `<sector number> [num of sectors] [data value]` | Write sectors | [`MonitorAtaWrite`](monitor/funzioni-01.md) |
| `atadma` | `[on/off]` | Enable/Disable uDma mode | [`MonitorAtaDma`](monitor/funzioni-01.md) |
| `nandimg` | `file name` | Burn image file as-is to nand | [`MonitorNandBurnImage`](monitor/funzioni-01.md) |

## Player

| Command | Parameters | Original description | Function |
|---|---|---|---|
| `aplay` | `<index>` | AudioPlay | [`MonitorAudioPlay`](monitor/funzioni-01.md) |
| `astop` |  | AudioStop | [`MonitorAudioStop`](monitor/funzioni-01.md) |

## SensorList

| Command | Parameters | Original description | Function |
|---|---|---|---|
| `ssw` | `I43_SetSensorWindow` | mode left top width height | [`MonitorSetSensorWindow`](monitor/funzioni-01.md) |
| `setpixel` | `SensorSetTestPixel` | on R Gr B Gb | [`MonitorSensorSetTestPixel`](monitor/funzioni-01.md) |
| `sis` | `I43_SetImageSiz` | mode width height | [`MonitorSetImageSize`](monitor/funzioni-01.md) |
| `sye` | `I43_SetImageSiz` | mode width height | [`MonitorSetYuvExtension`](monitor/funzioni-01.md) |
| `motor_shutter` | `open/close` | 0 - open;   1 - close | [`MonitorMotorShutter`](monitor/funzioni-01.md) |
| `motor_iris` | `big/small` | 0 - big;   1 - small | [`MonitorMotorIris`](monitor/funzioni-01.md) |
| `sony_iris` |  | move iris motor (o - open, c - close) | [`MonitorMoveIris`](monitor/funzioni-01.md) |
| `fh` |  | Move focus to home position | [`MonitorFocusHome`](monitor/funzioni-01.md) |
| `fmove` |  | Move focus | [`MonitorFocusMove`](monitor/funzioni-01.md) |
| `fs` | `<SearchRange>` | Search for correct focus position | [`MonitorFocusSearch`](monitor/funzioni-01.md) |
| `fm` | `Enter manual foucus` |  | [`MonitorFocusManual`](monitor/funzioni-01.md) |
| `zhome` |  | Move zoom to home position | [`MonitorZoomHome`](monitor/funzioni-01.md) |
| `zmove` |  | Move zoom | [`MonitorZoomMove`](monitor/funzioni-01.md) |
| `zmanual` | `Enter manual zoom` |  | [`MonitorZoomManual`](monitor/funzioni-01.md) |
| `emanual` | `Enter manual exposure` |  | [`MonitorExposureManual`](monitor/funzioni-01.md) |
| `lens_open` | `1 - open, 0 - close` |  | [`MonitorOpenLens`](monitor/funzioni-01.md) |
| `strobe` | `Set strobe mode` |  | [`MonitorStrobeMode`](monitor/funzioni-01.md) |
| `sp` | `<PortID> <Data>` | send TG(0)/AGC(1) sp data | [`MonitorSpSend`](monitor/funzioni-01.md) |
| `spsharp` | `<Data>` | send TG(0) sp data | [`WriteSharpTg`](monitor/funzioni-01.md) |
| `getsharptg` | `<Part>` | Get TG sp data | [`GetSharpTg`](monitor/funzioni-01.md) |
| `sdadsharp` |  | Search adclk sharp phase | [`SearchSharpADCLKPhase`](monitor/funzioni-01.md) |
| `sddksharp` |  | Search dclk sharp phase | [`SearchSharpDCLKPhase`](monitor/funzioni-01.md) |
| `agcsp` |  |  | [`MonitorAGCSpSend`](monitor/funzioni-01.md) |
| `sdsp` |  |  | [`MonitorTgDsPhase`](monitor/funzioni-01.md) |
| `sdspfine` |  |  | [`MonitorTgDsPhasefine`](monitor/funzioni-01.md) |
| `zm` |  |  | [`MonitorZoomTemp`](monitor/funzioni-01.md) |
| `focus_temp` |  |  | [`MonitorFocusTemp`](monitor/funzioni-01.md) |
| `sonysp` |  |  | [`MonitorSonySpSend`](monitor/funzioni-01.md) |
| `j_test` |  | get edge info | [`MonitorJTest`](monitor/funzioni-01.md) |
| `faf_mode` |  | set faf mode | [`MonitorJFaf`](monitor/funzioni-01.md) |
| `gpioset` |  |  | [`GpioSet`](monitor/funzioni-01.md) |
| `sonyphase` |  |  | [`MonitorSonyPhase`](monitor/funzioni-01.md) |
| `sz` |  |  | [`MonitorSingleZoom`](monitor/funzioni-01.md) |
| `zoo` | `<var 1> <var 2>` | Print the input numbers | [`MonitorZoom`](monitor/funzioni-01.md) |
| `shutter` | `<var 1> <var 2>` | Print the input numbers | [`MonitorShutter`](monitor/funzioni-01.md) |
| `iris` | `<var 1> <var 2>` | Print the input numbers | [`MonitorIris`](monitor/funzioni-01.md) |
| `focus` | `<var 1> <var 2>` | Print the input numbers | [`MonitorFocus`](monitor/funzioni-01.md) |

## DefaultList

| Command | Parameters | Original description | Function |
|---|---|---|---|
| `help` | `<name>` | Prints function help | [`MonitorHelp`](monitor/funzioni-01.md) |
| `ls` | `[prefix]` | Prints all avaliable functions help | [`MonitorList`](monitor/funzioni-01.md) |
| `quit` |  | Quits the monitor | [`MonitorQuit`](monitor/funzioni-01.md) |
| `prompt` | `<string>` | Set new prompt | [`MonitorPrompt`](monitor/funzioni-01.md) |
| `repeat` | `<num> [delay] <cmd>` | Repeate a cmd command num times with a delay between (ms) | [`MonitorRepeat`](monitor/funzioni-01.md) |

## Basic

| Command | Parameters | Original description | Function |
|---|---|---|---|
| `vscale` | `<height>` | Test Bayern VScaler | [`MonitorVScalerTest`](monitor/funzioni-01.md) |
| `rg` | `<addr> [dec/bin/hex]` | Read 16bit GPP RAM address | [`MonitorReadGppRam`](monitor/funzioni-01.md) |
| `fc` | `<addr> [param]+` | Call a function | [`MonitorFuncCall`](monitor/funzioni-01.md) |
| `sum` | `<mode>` | I43\_SetUsbMode | [`MonitorSum`](monitor/funzioni-01.md) |
| `hqd` |  | Host queue dump | [`HostDumpQueue`](piattaforma/funzioni-04.md) |
| `casio` |  | Switch to Casio LCD | [`MonitorDlcd`](monitor/funzioni-01.md) |
| `dlcd` | `<id>` | Switch to DLCD | [`MonitorDlcd`](monitor/funzioni-01.md) |
| `ntsc` |  | Switch to TV Ntsc | [`MonitorNtsc`](monitor/funzioni-01.md) |
| `pal` |  | Switch to TV Pal | [`MonitorPal`](monitor/funzioni-01.md) |
| `hd` |  | Switch to HD | [`MonitorHd`](monitor/funzioni-01.md) |
| `hdf` |  | Switch HD format | [`MonitorHdFormat`](monitor/funzioni-01.md) |
| `viewc` |  | View on LCD | [`MonitorViewDlcd`](monitor/funzioni-01.md) |
| `setp` | `<prmid (hex)> <value (dec)>` | Set parameter | [`MonitorSetParam`](monitor/funzioni-01.md) |
| `getp` | `<prmid>` | Get parameter | [`MonitorGetParam`](monitor/funzioni-01.md) |
| `mode` | `<mode id>` | Set functional mode | [`MonitorSetMode`](monitor/funzioni-01.md) |
| `modeconf` | `<mode type> <mode conf>` | Select mode configuration | [`MonitorSelectModeConfig`](monitor/funzioni-01.md) |
| `cc` | `<id (dec)> <value (dec)>` | I43\_ConfigCapture | [`MonitorConfigCapture`](monitor/funzioni-01.md) |
| `cm` | `<id> <value>` | I43\_ConfigMovie | [`MonitorConfigMovie`](monitor/funzioni-01.md) |
| `cp` | `<id> <value>` | I43\_ConfigPreview | [`MonitorConfigPreview`](monitor/funzioni-01.md) |
| `ttcop` | `[fullinfo]` | Dump thread table | [`MonitorDumpThreadTableCop`](monitor/funzioni-01.md) |
| `tcresetcop` |  | Reset thread counters | [`MonitorThreadResetCountersCop`](monitor/funzioni-01.md) |
| `txtcop` |  | Dump threadX table | [`MonitorDumpThreadXTableCop`](monitor/funzioni-01.md) |
| `tmrtcop` |  | Dump timer table | [`MonitorDumpTimerTableCop`](monitor/funzioni-01.md) |
| `qtcop` |  | Dump queue table | [`MonitorDumpQueueTableCop`](monitor/funzioni-01.md) |
| `qicop` | `<queue id>` | Dump queue info | [`MonitorDumpQueueInfoCop`](monitor/funzioni-01.md) |
| `etcop` |  | Dump events table | [`MonitorDumpEventTableCop`](monitor/funzioni-01.md) |
| `smtcop` |  | Dump mutex and semaphore table | [`MonitorDumpSemaphoreMutexTableCop`](monitor/funzioni-01.md) |
| `tt` | `[fullinfo]` | Dump thread table | [`MonitorDumpThreadTable`](monitor/funzioni-01.md) |
| `tcreset` |  | Reset thread counters | [`MonitorThreadResetCounters`](monitor/funzioni-01.md) |
| `txt` |  | Dump threadX table | [`MonitorDumpThreadXTable`](monitor/funzioni-01.md) |
| `tmrt` |  | Dump timer table | [`MonitorDumpTimerTable`](monitor/funzioni-01.md) |
| `qt` |  | Dump queue table | [`MonitorDumpQueueTable`](monitor/funzioni-01.md) |
| `qi` | `<queue id>` | Dump queue info | [`MonitorDumpQueueInfo`](monitor/funzioni-01.md) |
| `et` |  | Dump events table | [`MonitorDumpEventTable`](monitor/funzioni-01.md) |
| `smt` |  | Dump mutex and semaphore table | [`MonitorDumpSemaphoreMutexTable`](monitor/funzioni-01.md) |
| `isrt` |  | Dump ISRs table | [`MonitorDumpIsrTable`](monitor/funzioni-01.md) |
| `playerdump` |  | Dump player info | [`MonitorPlayerDump`](monitor/funzioni-01.md) |
| `getsr` |  | Dump status registers Sr1 & Sr2 | [`MonitorGetStatusRegister`](monitor/funzioni-01.md) |
| `cgut` |  | Dump CGU table | [`MonitorCguStat`](monitor/funzioni-01.md) |
| `smdbdump` | `[<Mode Type> <Mode Config.> <Phase>]` | Dump SMDB database | [`MonitorSmdbDump`](monitor/funzioni-01.md) |
| `mips` | `[MillOps]` | Get available MIPS | [`MonitorRunMipsTest`](monitor/funzioni-01.md) |
| `mipscop` | `[MillOps]` | Get available MIPS | [`MonitorRunMipsTestCop`](monitor/funzioni-01.md) |
| `cpu` | `[0/1=short/full]` | Print CPU load statistics | [`MonitorCpuLoad`](monitor/funzioni-01.md) |
| `ver` |  | Get version number | [`MonitorVersion`](monitor/funzioni-01.md) |
| `prof` | `<0/1 StartAdd EndAdd>` | Profiling tool | [`MonitorProfiler`](monitor/funzioni-01.md) |
| `cmdcr` | `<file name>` | Command file create | [`MonitorCommandFileCreate`](monitor/funzioni-01.md) |
| `cmdex` | `<file name>` | Command file execute | [`MonitorCommandFileExecute`](monitor/funzioni-01.md) |
| `delay` | `<ms>` | Delay in ms (in a command file) | [`MonitorDelay`](monitor/funzioni-01.md) |
| `sci` | `<cur img>` | I43\_SetCurrentImage | [`MonitorSetCurrentImage`](monitor/funzioni-01.md) |
| `gci` | `<cur img>` | I43\_GetCurrentImage | [`MonitorGetCurrentImage`](monitor/funzioni-01.md) |
| `gcii` |  | I43\_GetCurrentDirImage | [`MonitorGetCurrentImageIndices`](monitor/funzioni-01.md) |
| `wav` | `<file name>` | Play Wav file | [`MonitorWavPlay`](monitor/funzioni-01.md) |
| `mp3` | `<file name>` | Play MP3 file | [`MonitorMp3Play`](monitor/funzioni-01.md) |
| `pcc` |  | I43\_PlaybackClipCommand | [`MonitorPlaybackClipCmd`](monitor/funzioni-01.md) |
| `mpeg4` |  | Switch to MPEG4 video | [`MonitorMpeg4Video`](monitor/funzioni-01.md) |
| `wmv` |  | Switch to WMV video | [`MonitorWmvVideo`](monitor/funzioni-01.md) |
| `mp4` |  | Switch to MPEG4 video with AAC audio | [`MonitorMp4Video`](monitor/funzioni-01.md) |
| `h264` |  | Switch to H264 video | [`MonitorH264Video`](monitor/funzioni-01.md) |
| `visbus` | `<ch_block> <param>` | Set Visbus Mode | [`MonitorVisbus`](monitor/funzioni-01.md) |
| `tape` |  | TapeRecorder | [`MonitorTapeRecorder`](monitor/funzioni-01.md) |
| `wmvm` |  | Switch to WMV main profile | [`MonitorWmvmVideo`](monitor/funzioni-01.md) |
| `le` |  | Print the last error number | [`MonitorGetLastError`](monitor/funzioni-01.md) |
| `photoframe` |  | Add photo-frame to captured images | [`MonitorPhotoFrame`](monitor/funzioni-01.md) |
| `rrs` | `<Address>` | Read Register Shadow | [`MonitorReadRegisterShadow`](monitor/funzioni-01.md) |
| `wrs` | `<Address> <Value>` | Write Register Shadow | [`MonitorWriteRegisterShadow`](monitor/funzioni-01.md) |
| `c2ccalib` |  | C2C calibration | [`MonitorC2CCalibrate`](monitor/funzioni-01.md) |
| `imagesize` | `<mode><width><height>` | Set image size | [`MonitorImageSize`](monitor/funzioni-01.md) |
| `timing` | `[start/stop] <flags>      start : -max -gcapture -gsp -gall -gstat -g0x... -nogtemp       stop  : -log -logname -nodump -script -scriptname -us` |  | [`MonitorTimeCheck`](monitor/funzioni-01.md) |
| `rfstest` | `<file name>` | Test read File | [`MonitorReadFs`](monitor/funzioni-01.md) |
| `wfstest` | `<file name>` | Test write File | [`MonitorWriteFs`](monitor/funzioni-01.md) |
| `g` |  | Start PWR consumption prints | [`MonitorEnStat`](monitor/funzioni-01.md) |
| `cgucfgen` | `<clk id><frequency><mode>` | Configure and Enable Clock | [`MonitorCguConfigEnable`](monitor/funzioni-01.md) |
| `cgudis` | `<clk id>` | Disable Clock | [`MonitorCguDisable`](monitor/funzioni-01.md) |
| `rosc` | `<wait ms>` | Get CGU ring oscillator counters | [`MonitorReadRingOsc`](monitor/funzioni-01.md) |
| `tlb` | `<on/off>` |  | [`MonitorTlb`](monitor/funzioni-01.md) |
| `rsgop` | `<gop size>` | Set gop size of recorded clips | [`MonitorRecorderSetGop`](monitor/funzioni-01.md) |
| `rsmaxb` | `<max b frames>` | Set max b frames of recorded clips | [`MonitorRecorderSetMaxBFrames`](monitor/funzioni-01.md) |
| `mtmstart` |  | Initialize timing mark of movie group | [`MonitorMovieTimeMarkStart`](monitor/funzioni-01.md) |
| `mtmstop` |  | Dumps timing mark of movie group | [`MonitorMovieTimeMarkStop`](monitor/funzioni-01.md) |
| `pwrtime` | `<ms> <fileName>` | Time power state for &lt;ms>,dump results to &lt;fileName> | [`MonitorPowerStateTime`](monitor/funzioni-01.md) |
| `addmulticonfig` | `<Usb mode>` | Add configuration for Usb multi mode | [`MonitorAddMultiConfig`](monitor/funzioni-01.md) |

## Memory

| Command | Parameters | Original description | Function |
|---|---|---|---|
| `rl` | `<addr> [dec/bin/hex]` | Read 32 bit address | [`MonitorReadLong`](monitor/funzioni-01.md) |
| `wl` | `<addr> <data>` | Write 32 bit address | [`MonitorWriteLong`](monitor/funzioni-01.md) |
| `mf` | `<addr> <size> <fill>` | Fill memory with a value | [`MonitorFill`](monitor/funzioni-01.md) |
| `rv` | `<name> [dec/bin/hex] [width=1/2/4] [index]` | Read a variable value or array index | [`MonitorReadVar`](monitor/funzioni-01.md) |
| `wv` | `<name> <data> [width=1/2/4] [index]` | Write a variable value or array index | [`MonitorWriteVar`](monitor/funzioni-01.md) |
| `dump` | `<c/u><addr><size>` | Dump memory to screen | [`MonitorDump`](monitor/funzioni-01.md) |
| `dumpx` | `<addr><size>` | Dump DRAM to screen. Hex Input | [`MonitorDumpX`](monitor/funzioni-01.md) |
| `dumpf` | `<addr> <size> <file>` | Dump memory to file | [`MonitorFileDump`](monitor/funzioni-01.md) |
| `dramsize` |  | Print dram size | [`MonitorDramSize`](monitor/funzioni-01.md) |
| `mi` | `[pool]` | Get Max Alloc Size | [`MonitorMaxAlloc`](monitor/funzioni-01.md) |
| `mt` | `[fullinfo] [pool]` | Dump Alloc table | [`MonitorPoolInfoDump`](monitor/funzioni-01.md) |
| `mxt` | `[pool]` | Dump pool structure | [`MonitorPoolDump`](monitor/funzioni-01.md) |
| `ldstart` |  | Start leak detection | [`MonitorPoolStartLeakDetection`](monitor/funzioni-01.md) |
| `ldstop` |  | Dump leaks | [`MonitorPoolStopLeakDetection`](monitor/funzioni-01.md) |
| `hmpp` | `-buf <start_addr> <size> [-allow <dcu_client_id>] [-cb <callback_func>] [-type <r¦w>] -invert (prefix 0x for hex address/size)` | Hardware memory protection (physical address) | [`MonitorSetMemoryProtectionPA`](monitor/funzioni-01.md) |
| `hmpv` | `-buf <start_addr> <size> [-allow <dcu_client_id>] [-cb <callback_func>] [-type <r¦w>] -invert (prefix 0x for hex address/size)` | Hardware memory protection (only virtual address accesses) | [`MonitorSetMemoryProtectionVA`](monitor/funzioni-01.md) |
| `hmpoff` |  | Turn off hardware memory protection | [`MonitorDisableMemoryProtection`](monitor/funzioni-01.md) |

## Sdio

| Command | Parameters | Original description | Function |
|---|---|---|---|
| `sdioi` | `<0-FCU 1-SFCU> <0-1BIT 1-4BIT>` | SDIO card init 1BIT/4BIT | [`MonitorSdioInit`](monitor/funzioni-01.md) |
| `sdiori` |  | SDIO card read info | [`MonitorSdioReadInfo`](monitor/funzioni-01.md) |
| `sdiorc` |  | SDIO card read common CIS | [`MonitorSdioReadCIS`](monitor/funzioni-01.md) |
| `sdiosb` | `<0-1BIT 1-4BIT>` | SDIO card switch bus width | [`MonitorSdioSwitchBus`](monitor/funzioni-01.md) |
| `sdiowr` | `<func><addr><data>` | SDIO card write register | [`MonitorSdioWriteRegister`](monitor/funzioni-01.md) |
| `sdiorr` | `<func><addr>` | SDIO card read register | [`MonitorSdioReadRegister`](monitor/funzioni-01.md) |
| `sdiowm` | `<func><addr><count><value>` | SDIO write multi bytes | [`MonitorSdioWriteMultiBytes`](monitor/funzioni-01.md) |
| `sdiorm` | `<func><addr><count>` | SDIO read multi bytes | [`MonitorSdioReadMultiBytes`](monitor/funzioni-01.md) |
| `sdiowmb` | `<func><addr><block size><count><data>` | SDIO write multi blocks | [`MonitorSdioWriteMultiBlocks`](monitor/funzioni-01.md) |
| `sdiormb` | `<func><addr><block size><count>` | SDIO read multi blocks | [`MonitorSdioReadMultiBlocks`](monitor/funzioni-01.md) |
| `sdioset` | `<func><size>` | SDIO read set block size | [`MonitorSdioSetBlockSize`](monitor/funzioni-01.md) |
| `sdioget` | `<func>` | SDIO read get block size | [`MonitorSdioGetBlockSize`](monitor/funzioni-01.md) |
| `sdiow` |  | SDIO wait interrupt | [`MonitorSdioWait`](monitor/funzioni-01.md) |

## Transcoder

| Command | Parameters | Original description | Function |
|---|---|---|---|
| `trans` | `<input_obj> <ext> <start_time> <end_time>` |  | [`MonitorTranscoderCapture`](monitor/funzioni-01.md) |
| `tkill` | `<>` | Exit transcoder | [`MonitorTranscoderKill`](monitor/funzioni-01.md) |
| `tgop` | `<gop size>` | Set transcoder gop size | [`MonitorTranscoderSetGop`](monitor/funzioni-01.md) |
| `tsaP` | `<PSA X> <PSA Y>` | Set transcoder P frame search area | [`MonitorTranscoderSetPSA`](monitor/funzioni-01.md) |
| `tsaB` | `<BSA X> <BSA Y>` | Set transcoder B frame search area | [`MonitorTranscoderSetBSA`](monitor/funzioni-01.md) |
| `text` | `<extension>` | Set transcoder file extension | [`MonitorTranscoderSetExt`](monitor/funzioni-01.md) |
| `trb` | `<max b frames>` | Set max b frames | [`MonitorTranscoderSetMaxBFrame`](monitor/funzioni-01.md) |
| `tvbr` | `<Si> <Sp> <Sb>` | Set constant quality scalers | [`MonitorTranscoderSetVbr`](monitor/funzioni-01.md) |
| `tcbr` | `<Bit rate>` | Set constant bitrate value | [`MonitorTranscoderSetCbr`](monitor/funzioni-01.md) |
| `twin` | `<Window size>` | Set brc window size | [`MonitorTranscoderSetBrcWindow`](monitor/funzioni-01.md) |
| `tcnst` | `<on/off>` | Set const frame type | [`MonitorTranscoderSetConstType`](monitor/funzioni-01.md) |
| `trate` | `<Rate>` | Set conversion rate | [`MonitorTranscoderSetConversionRate`](monitor/funzioni-01.md) |
| `tsb` | `<on/off>` | Enable/Disable stabilizer | [`MonitorTranscoderStabilizerEnable`](monitor/funzioni-01.md) |
| `tmode` | `<stab/norm>` | Set transcoder mode | [`MonitorTranscoderMode`](monitor/funzioni-01.md) |
| `tbrc` | `<level>` | Set bitrate level control | [`MonitorTranscoderSetBrcLevel`](monitor/funzioni-01.md) |
| `atrans` | `<input_obj> <ext> <start_time> <end_time>` |  | [`MonitorAudioTranscoderCapture`](monitor/funzioni-01.md) |
| `tscodec` | `<codec>` | Set codec (mpeg4/mpeg2/wmva/wmvm) | [`MonitorTranscoderSetCodec`](monitor/funzioni-01.md) |
| `tsvlc` | `<vlc tables>` | Set vlc table (ac/dc/mvd/cbp) | [`MonitorTranscoderSetVlcTables`](monitor/funzioni-01.md) |
| `tcq` | `<Bit rate>` | Set constant bitrate value | [`MonitorTranscoderSetQuant`](monitor/funzioni-01.md) |
| `tinsize` | `<Bit rate>` | Set constant bitrate value | [`MonitorTranscoderSetInputSize`](monitor/funzioni-01.md) |

## Cache

| Command | Parameters | Original description | Function |
|---|---|---|---|
| `cache` | `[penalty¦miss¦gallow]` | Cache debug | [`MonitorCacheTest`](monitor/funzioni-01.md) |
| `cachecop` | `[penalty¦miss¦gallow¦lock¦unlock]` | Cache debug on COP | [`MonitorCacheTestCop`](monitor/funzioni-01.md) |
| `runlocked` | `[<function addr.> <function end addr.> <stack size>]` | Run function locked in cache (Code+stack) | [`MonitorRunLocked`](monitor/funzioni-01.md) |

## HceMain

| Command | Parameters | Original description | Function |
|---|---|---|---|
| `dummy` | `<var 1> <var 2>` | Print the input numbers | [`MonitorDummy`](camera/funzioni-01.md) |
| `mid` |  |  | [`MonitorMediaID`](camera/funzioni-01.md) |
| `mtype` |  |  | [`MonitorMediaType`](camera/funzioni-01.md) |
| `mwp` |  |  | [`MonitorMediaWP`](camera/funzioni-01.md) |
| `mst` |  |  | [`MonitorMediaST`](camera/funzioni-01.md) |
| `jpgr` | `<%d, option>` | JPEG rotate config | [`MonitorJpegRotateConfig`](camera/funzioni-01.md) |
| `djpg` | `<%s, filename>` | Draw JPEG file | [`MonitorGdiDrawJpeg`](camera/funzioni-01.md) |
| `pfrm` | `<%d, en/dis> <%s filename>` | photo frame setting | [`MonitorPframe`](camera/funzioni-01.md) |
| `pfwd` | `<%d,top> <%d,left> <%d,width> <%d,height>` | photo frame window | [`MonitorPfWindow`](camera/funzioni-01.md) |
| `osdlut` | `< >` | Register hw color LUT | [`MonitorOsdRegHwClut`](camera/funzioni-01.md) |
| `osdtxt` | `<text>` | Draw OSD text string | [`MonitorOsdDrawText`](camera/funzioni-01.md) |
