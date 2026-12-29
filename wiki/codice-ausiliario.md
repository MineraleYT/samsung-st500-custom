# Auxiliary code

[Home](README.md)

## Loader

The first program in the file (position `0x200`, starts at `80010040`) is for booting from outside (card, USB, serial port), not for the update from the menu. It has its own table of 1,441 symbols, found after this list was made. The list comes from comparing its instructions with the main firmware: **952 functions out of 975** were recognized, 769 of them without ambiguity. Where several functions have identical instructions, the candidates are listed.

A match means the code is the same apart from the addresses: for very short functions the name can be wrong.

| Address | Bytes | Matches |
|---|--:|---|
| `80010000` | 64 | not recognized |
| `80010060` | 100 | `strupr` |
| `800100c4` | 84 | `Random` |
| `80010118` | 8 | `Dump` or `Init` or `free` (+383) |
| `80010120` | 8 | `Dump` or `Init` or `free` (+383) |
| `80010128` | 8 | `Dump` or `Init` or `free` (+383) |
| `80010130` | 104 | `itoa` |
| `80010198` | 8 | `Get` or `Copy` or `Init` (+253) |
| `800101a0` | 180 | `SetFilePath` |
| `80010254` | 192 | `CloseAndFree` |
| `80010314` | 1160 | not recognized |
| `8001079c` | 584 | `Read` |
| `800109e4` | 8 | `Get` or `Copy` or `Init` (+253) |
| `800109ec` | 244 | `BlockGetRedundant` |
| `80010ae0` | 132 | `BlockIsBad` |
| `80010b64` | 140 | `BlockAddrToRedundant` |
| `80010bf0` | 340 | `LbaNandGetBootHeader` |
| `80010d44` | 120 | `BlockUserArea` or `LbaBlockUserArea` or `OneNandBlockUserArea` |
| `80010dbc` | 640 | `BlockIsProtected` |
| `8001103c` | 396 | `BlockMarkBad` |
| `800111c8` | 420 | `BlockBurn` |
| `8001136c` | 1220 | `LbaNandUserAreaBackup` |
| `80011830` | 720 | `LbaNandUserAreaRestore` |
| `80011b00` | 184 | `LbaNandInit` |
| `80011bb8` | 5924 | `BurnLbaNand` |
| `800132dc` | 380 | `LbaNandReadSectors` |
| `80013458` | 532 | `NandReadElfCode` or `LbaNandReadElfCode` or `OneNandReadElfCode` |
| `8001366c` | 804 | `BurnIde` |
| `80013990` | 224 | `BurnSetUniqueId` |
| `80013a70` | 2528 | `BurnGetSectionsMap` |
| `80014450` | 2032 | `BurnGetDualMBRSectionsMap` |
| `80014c40` | 192 | `BurnUpdateResourcesMBR` |
| `80014d00` | 600 | `BurnGetHandle` |
| `80014f58` | 516 | `Burn` |
| `8001515c` | 68 | not recognized |
| `800151a0` | 208 | not recognized |
| `80015270` | 300 | not recognized |
| `8001539c` | 136 | not recognized |
| `80015424` | 28 | `IfAudioPause` or `IfAudioResume` or `IfAudioQueueFlush` (+3) |
| `80015440` | 376 | not recognized |
| `800155b8` | 176 | not recognized |
| `80015668` | 56 | `BlockGetRedundant` |
| `800156a0` | 336 | `BlockIsBad` |
| `800157f0` | 300 | `NandGetBootHeader` or `OneNandGetBootHeader` |
| `8001591c` | 120 | `BlockUserArea` or `LbaBlockUserArea` or `OneNandBlockUserArea` |
| `80015994` | 480 | `BlockIsProtected` |
| `80015b74` | 240 | `BlockMarkBad` |
| `80015c64` | 344 | `BlockBurn` |
| `80015dbc` | 1268 | `OneNandUserAreaBackup` |
| `800162b0` | 840 | `OneNandUserAreaRestore` |
| `800165f8` | 6084 | `BurnOneNand` |
| `80017dbc` | 464 | `OneNandReadSectors` |
| `80017f8c` | 532 | `NandReadElfCode` or `LbaNandReadElfCode` or `OneNandReadElfCode` |
| `800181a0` | 1660 | `BurnSdMmc` |
| `8001881c` | 496 | `DoReboot` |
| `80018a0c` | 8 | `Get` or `Copy` or `Init` (+253) |
| `80018a14` | 8 | `Get` or `Copy` or `Init` (+253) |
| `80018a1c` | 8 | `Dump` or `Init` or `free` (+383) |
| `80018a24` | 8 | `Dump` or `Init` or `free` (+383) |
| `80018a2c` | 8 | `Get` or `error` or `fstat` (+256) |
| `80018a34` | 8 | `Get` or `error` or `fstat` (+256) |
| `80018a3c` | 8 | `Get` or `error` or `fstat` (+256) |
| `80018a44` | 200 | not recognized |
| `80018b0c` | 336 | not recognized |
| `80018c5c` | 332 | not recognized |
| `80018da8` | 56 | `BlockGetRedundant` |
| `80018de0` | 336 | `BlockIsBad` |
| `80018f30` | 300 | `NandGetBootHeader` or `OneNandGetBootHeader` |
| `8001905c` | 120 | `BlockUserArea` or `LbaBlockUserArea` or `OneNandBlockUserArea` |
| `800190d4` | 616 | `BlockIsProtected` |
| `8001933c` | 256 | `BlockMarkBad` |
| `8001943c` | 344 | `BlockBurn` |
| `80019594` | 224 | `NandUserAreaVerifyHeader` |
| `80019674` | 1156 | `NandUserAreaBackup` |
| `80019af8` | 736 | `NandUserAreaRestore` |
| `80019dd8` | 6192 | `BurnNand` |
| `8001b608` | 472 | `NandReadSectors` |
| `8001b7e0` | 532 | `NandReadElfCode` or `LbaNandReadElfCode` or `OneNandReadElfCode` |
| `8001b9f4` | 196 | `LedBlink` |
| `8001bab8` | 160 | `LedStart` |
| `8001bb58` | 140 | `LedStop` |
| `8001bbe4` | 180 | not recognized |
| `8001bc98` | 184 | not recognized |
| `8001bd50` | 768 | not recognized |
| `8001c050` | 80 | not recognized |
| `8001c0a0` | 28 | `IfAudioPause` or `IfAudioResume` or `IfAudioQueueFlush` (+3) |
| `8001c0bc` | 988 | `BurnNor` |
| `8001c498` | 236 | not recognized |
| `8001c584` | 160 | not recognized |
| `8001c624` | 216 | not recognized |
| `8001c6fc` | 276 | `GpioInit` |
| `8001c810` | 296 | `GpioGroupSelect` |
| `8001c938` | 96 | `GpioGroupGetFunctionals` |
| `8001c998` | 392 | `GpioGroupConfig` |
| `8001cb20` | 124 | `GpioGroupSet` or `ScrpGpioGroupSet` |
| `8001cb9c` | 116 | `GpioGroupGet` or `ScrpGpioGroupGet` |
| `8001cc10` | 44 | `GpioInterruptIndex` |
| `8001cc3c` | 184 | `GpioSetIntPolarity` |
| `8001ccf4` | 512 | `GpioGroupHandlerSetWithPriority` |
| `8001cef4` | 48 | `GpioGroupHandlerSet` |
| `8001cf24` | 420 | `GpioGroupHandlerEnable` |
| `8001d0c8` | 332 | `GpioPowerOnEnable` |
| `8001d214` | 128 | `GpioThresholdConfig` |
| `8001d294` | 36 | `GpioWritePuPdPins` or `GpioWritePuPdGroups` |
| `8001d2b8` | 36 | `GpioWritePuPdPins` or `GpioWritePuPdGroups` |
| `8001d2dc` | 24 | `GpioReadPuPdPins` or `GpioReadPuPdGroups` |
| `8001d2f4` | 24 | `GpioReadPuPdPins` or `GpioReadPuPdGroups` |
| `8001d30c` | 172 | `GpioStoreScrpInfo` |
| `8001d3b8` | 100 | `_tx_isr_clear` |
| `8001d41c` | 404 | `TimerCreateMicro` |
| `8001d5b0` | 16 | `TimerCreate` |
| `8001d5c0` | 252 | `TimerChangeMicro` |
| `8001d6bc` | 16 | `TimerChange` |
| `8001d6cc` | 240 | `TimerActivate` or `TimerDeactivate` |
| `8001d7bc` | 240 | `TimerActivate` or `TimerDeactivate` |
| `8001d8ac` | 260 | `TimerDestroy` |
| `8001d9b0` | 148 | `TimerInit` |
| `8001da44` | 368 | `OsDumpTimerTable` |
| `8001dbb4` | 76 | `_tx_timer_activate_api` |
| `8001dc00` | 324 | `_tx_isr_unregister` |
| `8001dd44` | 96 | `_tx_timer_change` |
| `8001dda4` | 392 | `_tx_timer_deactivate_api` |
| `8001df2c` | 236 | `_tx_isr_mask` |
| `8001e018` | 52 | `OsWaitConditionGet` |
| `8001e04c` | 20 | `ApsWavSetEvent` or `OsWaitConditionSet` or `StillCaptureSetEvent` |
| `8001e060` | 656 | `OsThreadInit` |
| `8001e2f0` | 144 | `OsThreadLock` |
| `8001e380` | 140 | `OsThreadUnlock` |
| `8001e40c` | 628 | `OsThreadCreateEx` |
| `8001e680` | 560 | `OsThreadCreateExSilent` |
| `8001e8b0` | 452 | `OsThreadCreateStatic` |
| `8001ea74` | 60 | `OsThreadDynamicLauncher` |
| `8001eab0` | 668 | `OsThreadCreateDynamic` |
| `8001ed4c` | 100 | `OsThreadGetPc` |
| `8001edb0` | 352 | `OsThreadDumpThreadCallStack` |
| `8001ef10` | 60 | `OsThreadStackUsage` |
| `8001ef4c` | 552 | `OsThreadDecodeState` |
| `8001f174` | 1516 | `OsDumpThreadTable` |
| `8001f760` | 8 | `TlUnlock` or `TiffDbUnlock` or `FR_Device_Sleep` (+24) |
| `8001f768` | 228 | `OsThreadDynamicWaitAndTerminate` |
| `8001f84c` | 272 | `OsFindThreadId` |
| `8001f95c` | 104 | `OsGetCopThreadSp` or `OsGetCpuThreadSp` |
| `8001f9c4` | 104 | `OsGetCopThreadSp` or `OsGetCpuThreadSp` |
| `8001fa2c` | 352 | `OsThreadResetCounters` |
| `8001fb8c` | 28 | `OsVersionSet` |
| `8001fba8` | 88 | `OsVersionPrint` |
| `8001fc00` | 72 | `OsSysCheckNullHandlerInstall` |
| `8001fc48` | 104 | `OsSysCheckCreate` |
| `8001fcb0` | 32 | `OsSysCheckAccuracy` |
| `8001fcd0` | 36 | `CpuLoadThread` |
| `8001fcf4` | 684 | `CpuLoadTimer` |
| `8001ffa0` | 232 | `OsSysCheckRunCpuTest` |
| `80020088` | 1060 | `OsSysDumpCpuLoad` |
| `800204ac` | 196 | `OsSysBoostPriority` |
| `80020570` | 236 | `OsSysRestorePriority` |
| `8002065c` | 496 | `OsSysHaltEx` |
| `8002084c` | 364 | `OsSysDumpThreadsList` |
| `800209b8` | 720 | `OsSysDumpQueueTable` |
| `80020c88` | 568 | `OsSysDumpEventTable` or `OsSysDumpSemaphoreTable` |
| `80020ec0` | 624 | `OsSysDumpMutexTable` |
| `80021130` | 568 | `OsSysDumpEventTable` or `OsSysDumpSemaphoreTable` |
| `80021368` | 896 | `OsSysDumpIsrTable` |
| `800216e8` | 544 | `OsSysDump` |
| `80021908` | 212 | `OsSysCheckMemoryOverflow` |
| `800219dc` | 436 | `OsSysCheckThreadStack` |
| `80021b90` | 96 | `OsSysCheck` |
| `80021bf0` | 260 | `OsSysCheckNullHandler` |
| `80021cf4` | 1080 | `_tx_event_flags_set` |
| `8002212c` | 184 | `_tx_initialize_kernel_enter` |
| `800221e4` | 172 | `_tx_initialize_kernel_setup` |
| `80022290` | 232 | `_tx_isr_unmask` |
| `80022378` | 384 | `_tx_timer_create` |
| `800224f8` | 452 | `_tx_isr_register` |
| `800226bc` | 184 | `_tx_isr_get_status` |
| `80022774` | 16 | `_tx_isr_dummy_register` |
| `80022784` | 256 | `_tx_thread_initialize` |
| `80022884` | 464 | `_tx_thread_resume` |
| `80022a54` | 344 | `_tx_timer_delete` |
| `80022bac` | 140 | `_tx_thread_identify` |
| `80022c38` | 740 | `_tx_initialize_high_level` |
| `800232f0` | 516 | `_tx_event_flags_get` |
| `800234f4` | 344 | `_tx_timer_activate` |
| `8002364c` | 276 | `_tx_timer_initialize` |
| `80023760` | 556 | `_tx_mutex_get` |
| `8002398c` | 320 | `_tx_event_flags_create` |
| `80023acc` | 780 | `_tx_mutex_put` |
| `80023dd8` | 228 | `_tx_mutex_prioritize` |
| `80023ebc` | 332 | `_tx_mutex_create` |
| `80024008` | 692 | `_tx_thread_priority_change` |
| `800242bc` | 316 | `_tx_thread_sleep` |
| `800243f8` | 332 | `_tx_thread_terminate` |
| `80024544` | 408 | `_tx_queue_delete` or `_tx_event_flags_delete` |
| `800246dc` | 392 | `_tx_thread_preemption_change` |
| `80024864` | 424 | `_tx_event_flags_cleanup` |
| `80024a0c` | 664 | `_tx_thread_create` |
| `80024ca4` | 428 | `_tx_mutex_cleanup` or `_tx_semaphore_cleanup` |
| `80024e50` | 632 | `_tx_mutex_priority_change` |
| `800250c8` | 200 | `_tx_thread_shell_entry` |
| `80025190` | 732 | `_tx_thread_suspend` |
| `8002546c` | 44 | `OsSetChipFrequency` |
| `80025498` | 328 | `_tx_thread_delete` |
| `800255e0` | 148 | `_tx_timer_deactivate` |
| `80025674` | 208 | `_tx_isr_initialize` |
| `80025744` | 140 | `_tx_is_in_isr_handling` |
| `800257d0` | 300 | `_tx_isr_handle_list` |
| `800258fc` | 332 | `_tx_isr_trigger` |
| `80025a48` | 588 | `_tx_isr_dummy_trigger` |
| `80025c94` | 1512 | `_tx_isr_handle_interrupt` |
| `8002627c` | 168 | `_tx_isr_handle_exception_dump_fb` |
| `80026324` | 624 | `_tx_isr_handle_exception_dump` |
| `80026594` | 212 | `_tx_isr_handle_exception` |
| `80026d10` | 576 | `_tx_timer_thread_entry` |
| `80026f50` | 276 | `_tx_thread_time_slice` |
| `80027064` | 268 | `_tx_thread_timeout` |
| `80027170` | 36 | `FcuSetSectors` |
| `80027194` | 124 | `FcuLock` |
| `80027210` | 100 | `FcuUnlock` |
| `80027274` | 128 | `FcuIsLocked` |
| `800272f4` | 32 | `FcuGetSectorCount` or `FsGetExternalCardStatus` |
| `80027314` | 40 | `FcuWriteReg` |
| `8002733c` | 64 | `FcuGetProgramCode` |
| `8002737c` | 76 | `FcuLoadCodeToRAM` |
| `800273c8` | 720 | `FcuOperationFailHandle` |
| `80027698` | 276 | `FcuOperationFail` |
| `800277ac` | 3344 | `FcuOperation` |
| `800284bc` | 20 | `IsrFcuEot` or `IsrFcuErr` or `IsrSfcuEot` (+9) |
| `800284d0` | 20 | `IsrFcuEot` or `IsrFcuErr` or `IsrSfcuEot` (+9) |
| `800284e4` | 20 | `IsrFcuEot` or `IsrFcuErr` or `IsrSfcuEot` (+9) |
| `800284f8` | 20 | `IsrFcuEot` or `IsrFcuErr` or `IsrSfcuEot` (+9) |
| `8002850c` | 20 | `IsrFcuEot` or `IsrFcuErr` or `IsrSfcuEot` (+9) |
| `80028520` | 20 | `IsrFcuEot` or `IsrFcuErr` or `IsrSfcuEot` (+9) |
| `80028534` | 20 | `IsrFcuEot` or `IsrFcuErr` or `IsrSfcuEot` (+9) |
| `80028548` | 20 | `IsrFcuEot` or `IsrFcuErr` or `IsrSfcuEot` (+9) |
| `8002855c` | 20 | `IsrFcuEot` or `IsrFcuErr` or `IsrSfcuEot` (+9) |
| `80028570` | 20 | `IsrFcuEot` or `IsrFcuErr` or `IsrSfcuEot` (+9) |
| `80028584` | 664 | `FcuInit` |
| `8002881c` | 240 | `FsDetectCardStatus` |
| `8002890c` | 124 | `FsSetExternalCardStatus` |
| `80028988` | 32 | `FcuGetSectorCount` or `FsGetExternalCardStatus` |
| `800289a8` | 32 | `FcuSetTimeout` |
| `800289c8` | 32 | `FcuGetMediaId` |
| `800289e8` | 92 | `FcuReadDataRAMExtraBytes` |
| `80028a44` | 88 | `FcuWriteDataRAMExtraBytes` |
| `80028a9c` | 92 | `FcuNandPostOperation` or `FcuLbaNandPostOperation` |
| `80028af8` | 1356 | `FcuLbaNandOperationEx` |
| `80029044` | 96 | `FcuLbaNandOperation` |
| `800290a4` | 160 | `FcuLbaNandParseId2` |
| `80029144` | 160 | `FcuLbaNandSwitchToLbaMode` |
| `800291e4` | 48 | `FcuLbaNandFlush` |
| `80029214` | 156 | `FcuLbaNandReboot` |
| `800292b0` | 180 | `FcuLbaNandSwitchToCmMode` |
| `80029364` | 88 | `FcuLbaNandRwTerminate` |
| `800293bc` | 40 | `FcuMediaInfoSetVirBlocksPerZone` |
| `800293e4` | 12 | `AeGetWall` or `GetSizeLS` or `GetSizeMS` (+209) |
| `800293f0` | 180 | `FcuMediaInfoCalTotalSize` |
| `800294a4` | 84 | `FcuMediaInfoGetTotalPhyBlocks` |
| `800294f8` | 928 | `FcuNandParseId` |
| `80029898` | 104 | `FcuOneNandParseId` |
| `80029900` | 1496 | `FcuMediaInfoInit` |
| `80029ed8` | 272 | `FcuMediaInfoRelease` |
| `80029fe8` | 172 | `FcuMediaInfoGet` |
| `8002a094` | 32 | `FcuNandSupportEcc` |
| `8002a0b4` | 92 | `FcuNandPostOperation` or `FcuLbaNandPostOperation` |
| `8002a110` | 3312 | `FcuNandOperationEx` |
| `8002ae00` | 168 | `FcuNandOperation` |
| `8002aea8` | 104 | `FcuSetNandEccMode` |
| `8002af10` | 28 | `FcuSetNandWpMode` |
| `8002af2c` | 1056 | `FcuCfOperation` |
| `8002b34c` | 100 | `FcuClockSetClockMode` |
| `8002b3b0` | 28 | `FcuClockGetFrequency` |
| `8002b3cc` | 96 | `FcuClockSetSerialClock` |
| `8002b42c` | 88 | `FcuClockSetFrequency` |
| `8002b484` | 900 | `FcuOneNandOperation` |
| `8002b808` | 620 | `FcuNorSingleOperation` |
| `8002ba74` | 168 | `FcuNorOperation` |
| `8002bb1c` | 3068 | `FcuSdOperation` |
| `8002c718` | 12 | `SpLogging` or `Exif_SetType` or `SD_SetStatus` (+128) |
| `8002c724` | 12 | `SpLogging` or `Exif_SetType` or `SD_SetStatus` (+128) |
| `8002c730` | 12 | `SpLogging` or `Exif_SetType` or `SD_SetStatus` (+128) |
| `8002c73c` | 12 | `DebugPrintOff` or `ADS_Action_S1_Release` or `AeDebugBlackShutterOff` (+3) |
| `8002c748` | 12 | `SetSizeLS` or `SetSizeMS` or `SetPicLeft` (+99) |
| `8002c754` | 1588 | `FcuMsProOperation` |
| `8002cd88` | 1192 | `FcuSsfdcOperationEx` |
| `8002d230` | 180 | `FcuSsfdcOperation` |
| `8002d2e4` | 548 | `EccCalc` |
| `8002d508` | 644 | `EccFix` |
| `8002d78c` | 68 | `EccCheckAndFix` |
| `8002d7d0` | 508 | `_fx_nand_get_geometry` or `_fx_ssfdc_get_geometry` |
| `8002d9cc` | 480 | `_fx_ssfdc_driver` |
| `8002dbac` | 1716 | `_fx_media_open_ex` |
| `8002e260` | 52 | `_fx_media_open` |
| `8002e294` | 56 | `_fx_media_open_direct` |
| `8002e2cc` | 56 | `_fx_media_invalidate` |
| `8002e304` | 412 | `_fx_file_close_ex` |
| `8002e4a0` | 108 | `_fx_file_close` |
| `8002e50c` | 1844 | `_fx_all_ata_driver` |
| `8002ec40` | 8 | `_fx_cf_driver` or `_fx_ms_driver` or `_fx_sd_driver` (+6) |
| `8002ec48` | 8 | `t1_hints_open` or `t2_hints_open` or `_fx_ata_driver` (+8) |
| `8002ec50` | 8 | `t1_hints_open` or `t2_hints_open` or `_fx_ata_driver` (+8) |
| `8002ec58` | 8 | `t1_hints_open` or `t2_hints_open` or `_fx_ata_driver` (+8) |
| `8002ec60` | 52 | `_fx_cf_go_idle` |
| `8002ec94` | 1216 | `_fx_sd_get_geometry` |
| `8002f154` | 964 | `_fx_sd_get_csd_info` |
| `8002f518` | 3240 | `_fx_sd_driver_ex` |
| `800301c0` | 44 | `_fx_sd_go_idle` |
| `800301ec` | 12 | `AeGetWall` or `GetSizeLS` or `GetSizeMS` (+209) |
| `800301f8` | 164 | `_fx_resident_sd_mmc_driver_ex` |
| `8003029c` | 8 | `_fx_cf_driver` or `_fx_ms_driver` or `_fx_sd_driver` (+6) |
| `800302a4` | 8 | `_fx_cf_driver` or `_fx_ms_driver` or `_fx_sd_driver` (+6) |
| `800302ac` | 8 | `t1_hints_open` or `t2_hints_open` or `_fx_ata_driver` (+8) |
| `800302b4` | 8 | `t1_hints_open` or `t2_hints_open` or `_fx_ata_driver` (+8) |
| `800302bc` | 904 | `_fx_directory_next_full_entry_find` |
| `80030644` | 344 | `_fx_utility_FAT_map_flush` |
| `8003079c` | 500 | `_fx_utility_FAT_rewrite` |
| `80030990` | 348 | `_fx_utility_FAT_map_compare` |
| `80030aec` | 1936 | `_fx_directory_entry_read_ex` |
| `8003127c` | 8 | `_fx_directory_entry_read` |
| `80031284` | 672 | `_fx_utility_log_sector_read` |
| `80031524` | 820 | `_fx_media_close` |
| `80031858` | 148 | `_fx_onenand_get_geometry` |
| `800318ec` | 444 | `_fx_onenand_driver` |
| `80031aa8` | 104 | `NorTlInit` |
| `80031b10` | 444 | `NorTlReadSectors` |
| `80031ccc` | 376 | `NorTlEraseSectors` |
| `80031e44` | 452 | `NorTlWriteSectors` |
| `80032008` | 172 | `NorTlFlush` |
| `800320b4` | 1308 | `_fx_file_read` |
| `800325d0` | 276 | `_fx_file_get_line` |
| `800326e4` | 2568 | `_fx_directory_entry_write` |
| `800330ec` | 520 | `_fx_utility_log_sector_write` |
| `800332f4` | 416 | `_fx_media_boot_info_extract` |
| `80033494` | 40 | `_fx_system_initialize` |
| `800334bc` | 16 | `_fx_utility_memory_copy` |
| `800334cc` | 8 | `PCString::Char(char const*, char)` or `_fx_utility_memory_set` or `AppPtpSetObjectProtection` (+2) |
| `800334d4` | 272 | `_fx_directory_first_full_entry_find` |
| `800335e4` | 172 | `_fx_utility_get_time` |
| `80033690` | 68 | `_fx_file_relative_seek` |
| `800336d4` | 508 | `_fx_nand_get_geometry` or `_fx_ssfdc_get_geometry` |
| `800338d0` | 496 | `_fx_nand_driver` |
| `80033ac0` | 8 | `_fx_cf_driver` or `_fx_ms_driver` or `_fx_sd_driver` (+6) |
| `80033ac8` | 8 | `t1_hints_open` or `t2_hints_open` or `_fx_ata_driver` (+8) |
| `80033ad0` | 152 | `_fx_utility_log_sector_flush` |
| `80033b68` | 96 | `NorGetExtMediaInfo` |
| `80033bc8` | 1168 | `_fx_nor_driver` |
| `80034058` | 220 | `_fx_utility_partition_get` |
| `80034134` | 444 | `_fx_partition_offset_calculate` |
| `800342f0` | 248 | `TlReadWriteRedundantData` |
| `800343e8` | 20 | `TlSectorToUnit` |
| `800343fc` | 132 | `TlVirtualUnitToPhysicalUnit` |
| `80034480` | 24 | `TlSectorToOffsetSector` |
| `80034498` | 40 | `TlMsUnitInZoneCorrection` |
| `800344c0` | 56 | `TlVirtualUnitToZone` |
| `800344f8` | 52 | `TlVirtualUnitToOffsetUnit` |
| `8003452c` | 24 | `TlPhysicalUnitToZone` |
| `80034544` | 12 | `TlUnitToStartSector` |
| `80034550` | 72 | `TlMsUpdateBadBlockCounter` |
| `80034598` | 40 | `TlGetNumberOfSetBits` |
| `800345c0` | 36 | `Is_InvalidImage` or `TlGetSsfdcAddressParity` |
| `800345e4` | 84 | `TlSsfdcAddressToBytes` |
| `80034638` | 44 | `TlCreateSsfdcAddress` |
| `80034664` | 256 | `TlPrepareRedundantForWrite` |
| `80034764` | 300 | `TlSetLastErrorStatus` |
| `80034890` | 20 | `TlSetWpStatus` or `DirectMovieApiPlayerSetAutoSeek` |
| `800348a4` | 340 | `TlIsUnitGood` |
| `800349f8` | 228 | `TlInitCache` |
| `80034adc` | 556 | `TlParseRedundant` |
| `80034d08` | 264 | `TlRemapUnit` |
| `80034e10` | 284 | `TlFreeMemory` |
| `80034f2c` | 292 | `TlBadUnitsInZones` |
| `80035050` | 88 | `TlMsReservedSectors` |
| `800350a8` | 820 | `TlFcuOperation` |
| `800353dc` | 1476 | `TlMediaOperation` |
| `800359a0` | 1124 | `TlMarkSector` |
| `80035e04` | 116 | `TlMarkUnit` |
| `80035e78` | 484 | `TlMarkUnitBad` |
| `8003605c` | 668 | `TlGetUnitRedundant` |
| `800362f8` | 384 | `TlErasePhysicalUnit` |
| `80036478` | 212 | `TlIsPhysicalUnitValid` |
| `8003654c` | 364 | `TlReadSectorsInUnit` |
| `800366b8` | 12 | `TlLock` or `TiffDbLock` |
| `800366c4` | 8 | `TlUnlock` or `TiffDbUnlock` or `FR_Device_Sleep` (+24) |
| `800366cc` | 96 | `TlNandParseId` |
| `8003672c` | 72 | `TlOneNandParseId` |
| `80036774` | 364 | `TlMsReadBootSector` |
| `800368e0` | 324 | `TlAbort` |
| `80036a24` | 1800 | `TlMediaInit` |
| `8003712c` | 12 | `SpLogging` or `Exif_SetType` or `SD_SetStatus` (+128) |
| `80037138` | 12 | `GetAEBIndex` or `Exif_GetType` or `GetIsMounted` (+166) |
| `80037144` | 12 | `SpLogging` or `Exif_SetType` or `SD_SetStatus` (+128) |
| `80037150` | 28 | `TlGetLastErrorStatus` |
| `8003716c` | 12 | `SpLogging` or `Exif_SetType` or `SD_SetStatus` (+128) |
| `80037178` | 12 | `SpLogging` or `Exif_SetType` or `SD_SetStatus` (+128) |
| `80037184` | 84 | `TlInstallCallback` |
| `800371d8` | 320 | `TlInitUserPartitionBlocks` |
| `80037318` | 20 | `TlZoneToPhysicalBlocks` |
| `8003732c` | 160 | `TlBurnedSectionToZone` |
| `800373cc` | 52 | `TlMarkZoneAsMounted` |
| `80037400` | 244 | `TlBootInitRedundant` |
| `800374f4` | 328 | `TlBootInitZones` |
| `8003763c` | 188 | `TlBootInitAllZones` |
| `800376f8` | 3668 | `TlMountUnits` |
| `8003854c` | 40 | `TlMountAllUnits` |
| `80038574` | 60 | `TlBootInitUnits` |
| `800385b0` | 584 | `TlFindFreeUnit` |
| `800387f8` | 1392 | `TlWriteBackCachedEntry` |
| `80038d68` | 116 | `TlFlushCache` |
| `80038ddc` | 104 | `TlFlush` |
| `80038e44` | 1760 | `TlFormatMedia` |
| `80039524` | 724 | `TlFormatPartition` |
| `800397f8` | 1784 | `TlDriverInit` |
| `80039ef0` | 36 | `TlMountVirtualUnit` |
| `80039f14` | 924 | `TlGetCachedUnitBuffer` |
| `8003a2b0` | 1132 | `TlReadWriteSectors` |
| `8003a71c` | 200 | `TlWriteSectors` |
| `8003a7e4` | 140 | `TlVirtualSectorToPhysicalSector` |
| `8003a870` | 788 | `TlReadSectors` |
| `8003ab84` | 1048 | `TlBootRead` |
| `8003af9c` | 448 | `TlBootMountPartition` |
| `8003b15c` | 716 | `_fx_file_seek` |
| `8003b428` | 20 | `read_2u` or `_fx_utility_16_unsigned_read` |
| `8003b43c` | 292 | `_fx_ms_get_geometry` |
| `8003b560` | 2672 | `_fx_ms_driver_ex` |
| `8003bfd0` | 8 | `_fx_cf_driver` or `_fx_ms_driver` or `_fx_sd_driver` (+6) |
| `8003bfd8` | 8 | `t1_hints_open` or `t2_hints_open` or `_fx_ata_driver` (+8) |
| `8003bfe0` | 248 | `_fx_lbanand_get_geometry` |
| `8003c0d8` | 1132 | `_fx_lbanand_driver_ex` |
| `8003c544` | 12 | `AeGetWall` or `GetSizeLS` or `GetSizeMS` (+209) |
| `8003c550` | 8 | `Read` or `sqrt` or `operator new[](unsigned long)` (+531) |
| `8003c558` | 1544 | `_fx_file_open_ex` |
| `8003cb60` | 8 | `Read` or `sqrt` or `operator new[](unsigned long)` (+531) |
| `8003cb68` | 16 | `_fx_utility_16_unsigned_write` |
| `8003cb78` | 292 | `_fx_media_information_get` |
| `8003cc9c` | 616 | `_fx_media_partition_bso_get` |
| `8003cf04` | 344 | `_fx_media_abort` |
| `8003d05c` | 1252 | `_fx_utility_FAT_flush` |
| `8003d540` | 676 | `_fx_utility_FAT_entry_log_read` |
| `8003d7e4` | 324 | `_fx_utility_FAT_entry_read_ex` |
| `8003d928` | 8 | `CreateHceYuvManipFilter` or `_fx_utility_FAT_entry_read` |
| `8003d930` | 8 | `CreateHceRawManipFilter` or `_fx_utility_FAT_entry_read_nocache` |
| `8003d938` | 212 | `_fx_utility_FAT_get_free_index` |
| `8003da0c` | 404 | `_fx_media_additional_info_update` |
| `8003dba0` | 784 | `_fx_media_flush` |
| `8003deb0` | 240 | `_fx_file_open_burst` |
| `8003dfa0` | 2248 | `_fx_file_write_burst` |
| `8003e868` | 912 | `_fx_file_close_burst` |
| `8003ebf8` | 424 | `_fx_utility_FAT_entry_write` |
| `8003eda0` | 44 | `mov_dec_get32` or `mov_enc_get32` or `_fx_utility_32_unsigned_read` |
| `8003edcc` | 68 | `_fx_media_get_burst_size` |
| `8003ee10` | 268 | `_fx_media_open_burst` |
| `8003ef1c` | 608 | `_fx_media_write_burst` |
| `8003f17c` | 276 | `_fx_media_close_burst` |
| `8003f290` | 32 | `_fx_utility_32_unsigned_write` |
| `8003f2b0` | 1444 | `_fx_directory_search` |
| `8003f854` | 216 | `_fx_directory_name_extract` |
| `8003f92c` | 88 | `RtcTimeRead` |
| `8003f984` | 24 | `RtcStatus` or `ScrpRtcStatus` |
| `8003f99c` | 100 | `IsrRtc` |
| `8003fa00` | 500 | `IsrFastRtc` |
| `8003fbf4` | 8 | `Play` or `IsrAe` or `IsrAf` (+66) |
| `8003fbfc` | 328 | `RtcInit` |
| `8003fd44` | 12 | `AeGetWall` or `GetSizeLS` or `GetSizeMS` (+209) |
| `8003fd50` | 12 | `SetSizeLS` or `SetSizeMS` or `SetPicLeft` (+99) |
| `8003fd5c` | 204 | `RtcGetTime` |
| `8003fe28` | 12 | `AeGetWall` or `GetSizeLS` or `GetSizeMS` (+209) |
| `8003fe34` | 92 | `RtcGetUserTime` |
| `8003fe90` | 156 | `RtcSetTime` |
| `8003ff2c` | 16 | `RtcSetDelta` or `LastErrorSet` or `SensorPoolSet` (+11) |
| `8003ff3c` | 88 | `RtcSetUserTime` |
| `8003ff94` | 132 | `RtcTimer` |
| `80040018` | 72 | `RtcWakeUp` |
| `80040060` | 188 | `RtcSetTimeOut` |
| `8004011c` | 112 | `RtcGetTimeOut` |
| `8004018c` | 132 | `RtcSetWakeUp` or `ScrpRtcSetWakeUp` |
| `80040210` | 16 | `RtcUse` or `RtcUseDelta` or `AppSetLsc4Corners` (+8) |
| `80040220` | 12 | `AeGetWall` or `GetSizeLS` or `GetSizeMS` (+209) |
| `8004022c` | 12 | `SetSizeLS` or `SetSizeMS` or `SetPicLeft` (+99) |
| `80040238` | 80 | `RtcPowerOff` |
| `80040288` | 12 | `SetSizeLS` or `SetSizeMS` or `SetPicLeft` (+99) |
| `80040294` | 16 | `RtcUse` or `RtcUseDelta` or `AppSetLsc4Corners` (+8) |
| `800402a4` | 140 | `RtcGetUserInfo` |
| `80040330` | 76 | `RtcSetUserInfo` |
| `8004037c` | 160 | `RtcPending` |
| `8004041c` | 12 | `SpLogging` or `Exif_SetType` or `SD_SetStatus` (+128) |
| `80040428` | 40 | `IsUartOpened` |
| `80040450` | 40 | `UartGetUserId` |
| `80040478` | 288 | `UartSetUserId` |
| `80040598` | 136 | `UartUpdateSystemFrequency` |
| `80040620` | 136 | `UartGetPortIdByUserId` |
| `800406a8` | 32 | `UartGetActivePort` |
| `800406c8` | 116 | `UartInitFifo` |
| `8004073c` | 800 | `UartOpenFifo` |
| `80040a5c` | 228 | `UartCloseFifo` |
| `80040b40` | 732 | not recognized |
| `80040e1c` | 208 | `UartWriteBlockFifo` |
| `80040eec` | 476 | `UartWriteFifo` |
| `800410c8` | 8 | `Get` or `Copy` or `Init` (+253) |
| `800410d0` | 228 | `UartReadPollingFifo` |
| `800411b4` | 228 | `UartWritePollingFifo` |
| `80041298` | 384 | `IsrUartFifo` |
| `80041418` | 8 | `IsrDci` or `Record` or `dcm_osd_on` (+21) |
| `80041420` | 8 | `Play` or `IsrAe` or `IsrAf` (+66) |
| `80041428` | 72 | `UartIsWriteFifoEmptyFifo` |
| `80041470` | 168 | `UartGetByteTransferTimeFifo` |
| `80041518` | 96 | `PoolInfoInit` |
| `80041578` | 8 | `Dump` or `Init` or `free` (+383) |
| `80041580` | 8 | `Dump` or `Init` or `free` (+383) |
| `80041588` | 48 | `PoolGetPoolId` |
| `800415b8` | 32 | `PoolGetPoolStatOffset` |
| `800415d8` | 536 | `PoolInfoStore` |
| `800417f0` | 272 | `PoolInfoPrintEntry` |
| `80041900` | 556 | `PoolInfoFree` |
| `80041b2c` | 1040 | `PoolInfoDump` |
| `80041f3c` | 988 | `PoolInfoCheckOverflow` |
| `80042318` | 156 | `PoolPseudoAllocSortTable` |
| `800423b4` | 368 | `PoolPseudoAllocStartEx` |
| `80042524` | 36 | `PoolPseudoAllocStart` |
| `80042548` | 360 | `PoolPseudoAlloc` |
| `800426b0` | 108 | `PoolPseudoAllocEndEx` |
| `8004271c` | 48 | `PoolPseudoAllocEnd` |
| `8004274c` | 168 | `PoolGetMaxFreeBufferSize` |
| `800427f4` | 36 | `PoolGetPoolBySize` |
| `80042818` | 204 | `PoolGetPoolByPointer` |
| `800428e4` | 684 | `PoolHandleFlags` |
| `80042b90` | 40 | `PoolInit` or `AF_GetAdjData` or `StillCaptureRelease` (+1) |
| `80042bb8` | 196 | `PoolCreateDirect` |
| `80042c7c` | 260 | `PoolCreateEx` |
| `80042d80` | 84 | `PoolDestroy` |
| `80042dd4` | 224 | `PoolFreePagesEx` |
| `80042eb4` | 692 | `PoolCallocPagesEx` |
| `80043168` | 488 | `PoolAllocPagesEx` |
| `80043350` | 376 | `PoolFreeEx` |
| `800434c8` | 464 | `PoolAllocEx` |
| `80043698` | 496 | `PoolCallocEx` |
| `80043888` | 944 | `PoolReallocEx` |
| `80043c38` | 92 | `PoolCreateSubPools` |
| `80043c94` | 208 | `PoolGetPagesEx` |
| `80043d64` | 272 | `PoolGetEx` |
| `80043e74` | 84 | `PoolCommit` |
| `80043ec8` | 36 | `PoolCommitPages` |
| `80043eec` | 40 | `PoolGetPagesList` |
| `80043f14` | 120 | `PoolDump` |
| `80043f8c` | 120 | `PoolLeakDetectReset` |
| `80044004` | 76 | `PoolLeakDetectResetAll` |
| `80044050` | 168 | `PoolDumpAll` |
| `800440f8` | 40 | `PoolIsAllocFromSmallPool` |
| `80044120` | 16 | `IndexToBin` |
| `80044130` | 84 | `BinGet` |
| `80044184` | 12 | `ChunkGetPredecessor` |
| `80044190` | 20 | `ChunkGetSuccessor` |
| `800441a4` | 36 | `ChunkIsInuse` |
| `800441c8` | 56 | `ChunkToMemory` |
| `80044200` | 316 | `CheckChunk` |
| `8004433c` | 180 | `ChunkInsert` |
| `800443f0` | 216 | `ChunkFind` |
| `800444c8` | 20 | `ChunkRemove` |
| `800444dc` | 184 | `ChunkSplit` |
| `80044594` | 16 | `GetAllocSize` |
| `800445a4` | 220 | `PutMarker` |
| `80044680` | 32 | `ChunkDebugSetInfo` |
| `800446a0` | 152 | `CheckChunkInUse` |
| `80044738` | 388 | `ChunkRemoveAndSplit` |
| `800448bc` | 104 | `BinSearchChunkAddress` |
| `80044924` | 912 | `Alloc` |
| `80044cb4` | 620 | `Free` |
| `80044f20` | 96 | `Calloc` |
| `80044f80` | 1380 | `Realloc` |
| `800454e4` | 144 | `Get` |
| `80045574` | 300 | `Init` |
| `800456a0` | 44 | `CreateDirect` |
| `800456cc` | 180 | `Create` |
| `80045780` | 60 | `Destroy` |
| `800457bc` | 2124 | `Dump` |
| `80046008` | 308 | `LeakDetectReset` |
| `8004613c` | 760 | `PoolHook` |
| `80046434` | 92 | `Alloc` |
| `80046490` | 236 | `Free` |
| `8004657c` | 8 | `Get` or `Copy` or `Init` (+253) |
| `80046584` | 92 | `Calloc` |
| `800465e0` | 120 | `Realloc` |
| `80046658` | 204 | `Init` |
| `80046724` | 68 | `CreateDirect` |
| `80046768` | 216 | `Create` |
| `80046840` | 60 | `Destroy` |
| `8004687c` | 8 | `Dump` or `Init` or `free` (+383) |
| `80046884` | 8 | `Dump` or `Init` or `free` (+383) |
| `8004688c` | 168 | `Alloc` |
| `80046934` | 196 | `Free` |
| `800469f8` | 8 | `Get` or `error` or `fstat` (+256) |
| `80046a00` | 8 | `Get` or `error` or `fstat` (+256) |
| `80046a08` | 8 | `Get` or `error` or `fstat` (+256) |
| `80046a10` | 160 | `CreateDirect` |
| `80046ab0` | 8 | `Get` or `error` or `fstat` (+256) |
| `80046ab8` | 68 | `Destroy` |
| `80046afc` | 292 | `Dump` |
| `80046c20` | 8 | `Dump` or `Init` or `free` (+383) |
| `80046c28` | 168 | `Commit` |
| `80046cd0` | 140 | `Alloc` |
| `80046d5c` | 408 | `Free` |
| `80046ef4` | 304 | `Get` |
| `80047024` | 84 | `Calloc` |
| `80047078` | 124 | `Realloc` |
| `800470f4` | 204 | `Init` |
| `800471c0` | 100 | `CreateDirect` |
| `80047224` | 252 | `Create` |
| `80047320` | 60 | `Destroy` |
| `8004735c` | 60 | `Dump` |
| `80047398` | 8 | `Dump` or `Init` or `free` (+383) |
| `800473a0` | 108 | `DcuClientStart` |
| `8004740c` | 148 | `DcuClientStop` |
| `800474a0` | 228 | `DcuClientWaitComplete` |
| `80047584` | 100 | `DcuClientOpen` |
| `800475e8` | 12 | `DcuClientClose` |
| `800475f4` | 36 | `DcuClientCloseById` |
| `80047618` | 12 | `AeGetWall` or `GetSizeLS` or `GetSizeMS` (+209) |
| `80047624` | 96 | `READ_HW_VER_C10` |
| `80047684` | 268 | `DcuVirtualSpaceInit` |
| `80047790` | 76 | `DcuConfigVirtualBase` |
| `800477dc` | 672 | `DcuVirtualSpaceOpenDirect` |
| `80047a7c` | 8 | `Get` or `error` or `fstat` (+256) |
| `80047a84` | 304 | `DcuVirtualSpaceClose` |
| `80047bb4` | 52 | `DcuConfigVirtualMap` |
| `80047be8` | 140 | `DcuVirtualGetAddress` |
| `80047c74` | 392 | `DcuVirtualSpaceMap` |
| `80047dfc` | 24 | `DcuVirtualGetPage` |
| `80047e14` | 124 | `DcuVirtualSpaceUnmap` |
| `80047e90` | 240 | `DcuVirtualSpaceDump` |
| `80047f80` | 364 | `DcuVirtualDump` |
| `800480ec` | 12 | `DcuVirtualGetNumOfPages` |
| `800480f8` | 3932 | `DcuClientSubmit` |
| `80049054` | 228 | `DcuClientResubmit` |
| `80049138` | 404 | `DcuConfig` |
| `800492cc` | 68 | `DcuConfig0` |
| `80049310` | 12 | `Get_ImageAV` or `Get_ImageTV` or `zlibVersion` (+95) |
| `8004931c` | 12 | `Get_ImageAV` or `Get_ImageTV` or `zlibVersion` (+95) |
| `80049328` | 12 | `Get_ImageAV` or `Get_ImageTV` or `zlibVersion` (+95) |
| `80049334` | 12 | `AeGetWall` or `GetSizeLS` or `GetSizeMS` (+209) |
| `80049340` | 12 | `SetSizeLS` or `SetSizeMS` or `SetPicLeft` (+99) |
| `8004934c` | 224 | `DcuCoreFreqQuery` |
| `8004942c` | 204 | `DcuCoreFreqConfig` |
| `800494f8` | 1192 | `DcuInit` |
| `800499a0` | 632 | `DcuMemoryProtectionConfig` |
| `80049c18` | 20 | `DcuMemoryProtectionIsEnabled` |
| `80049c2c` | 16 | `AwbSetGatheringMode` or `AeSetSystemSceneMode` or `std::set_terminate(void (*)())` (+2) |
| `80049c3c` | 340 | `HandleMemoryProtectionInterrupt` |
| `80049d90` | 256 | `DcuMemoryProtectionEnable` |
| `80049e90` | 268 | `DcuSetClientControls` |
| `80049f9c` | 36 | `DcuSetClientDataConfig` |
| `80049fc0` | 172 | `DcuGetDramAttributes` |
| `8004a06c` | 116 | `DcuSetDramParams` |
| `8004a0e0` | 212 | `DcuGetOptimizedHgap` |
| `8004a1b4` | 80 | `DcuGetOptimizedWidth` |
| `8004a204` | 100 | `DcuSetAttr` |
| `8004a268` | 240 | `DebugPrint` |
| `8004a358` | 424 | `BlockingPrint` |
| `8004a500` | 444 | `Printf_B` |
| `8004a6bc` | 708 | `Printf_FB` |
| `8004a980` | 476 | `Printf_NB` |
| `8004ab5c` | 136 | `PrintFlush` |
| `8004abe4` | 108 | `NotBlockingMain` |
| `8004ac50` | 488 | `DebugInit` |
| `8004ae38` | 12 | `SpLogging` or `Exif_SetType` or `SD_SetStatus` (+128) |
| `8004ae44` | 16 | `ApsPipeIgnoreErrors` or `DebugEnableAllPrints` or `AwbSetFirstShotOnContinuous` |
| `8004ae54` | 12 | `GetAEBIndex` or `Exif_GetType` or `GetIsMounted` (+166) |
| `8004ae60` | 12 | `AeGetWall` or `GetSizeLS` or `GetSizeMS` (+209) |
| `8004ae6c` | 12 | `AeGetWall` or `GetSizeLS` or `GetSizeMS` (+209) |
| `8004ae78` | 12 | `DebugPrintOff` or `ADS_Action_S1_Release` or `AeDebugBlackShutterOff` (+3) |
| `8004ae84` | 16 | `acedberror` or `SetCNTSound` or `DebugPrintOn` (+6) |
| `8004ae94` | 168 | `TimingAllocate` |
| `8004af3c` | 256 | `TimingStart` |
| `8004b03c` | 396 | `TimingMark` |
| `8004b1c8` | 128 | `TimingMarkF` |
| `8004b248` | 164 | `TimingMarkEx` |
| `8004b2ec` | 64 | `TimingMarkFEx` |
| `8004b32c` | 12 | `ClearFlag` or `TimingStop` or `TSP_Disable` (+5) |
| `8004b338` | 12 | `ClearFlag` or `TimingStop` or `TSP_Disable` (+5) |
| `8004b344` | 16 | `TSP_Enable` or `TimingPause` or `PowerStateOn` (+4) |
| `8004b354` | 76 | `TimingFprintf` |
| `8004b3a0` | 1240 | `TimingDumpToOutput` |
| `8004b878` | 36 | `TimingDump` |
| `8004b89c` | 244 | `TimingDumpFile` |
| `8004b990` | 972 | `TimingDumpStatLastEntries` |
| `8004bd5c` | 16 | `TimingDumpStat` |
| `8004bd6c` | 1720 | `TimingCreateTimeScript` |
| `8004c424` | 312 | `TimingFree` |
| `8004c55c` | 344 | `TimingFindNextLabel` |
| `8004c6b4` | 376 | `TimingFindPrevLabel` |
| `8004c82c` | 288 | `TimingGetNextString` |
| `8004c94c` | 164 | `LightLogInit` |
| `8004c9f0` | 272 | `LightLogReInit` |
| `8004cb00` | 684 | not recognized |
| `8004cdac` | 220 | `LightLogItem` |
| `8004ce88` | 100 | `LightLogUnint` |
| `8004ceec` | 340 | `CpuCacheInfoGet` |
| `8004d040` | 172 | `DcacheGetSize` |
| `8004d0ec` | 496 | `InvalidateDcacheRegionByIndex` |
| `8004d2dc` | 296 | `CPU_InvalidateDCacheRegion` |
| `8004d404` | 312 | `CPU_FlushDCacheRegion` |
| `8004d53c` | 44 | `RomSetControl` |
| `8004d568` | 304 | `CpuPreFetchInit` |
| `8004d698` | 708 | `CpuPreFetchStart` |
| `8004d95c` | 412 | `CpuPreFetchStop` |
| `8004daf8` | 336 | `CpuPreFetchFlush` |
| `8004dc48` | 112 | `CpuEnableInstructionPreFetch` |
| `8004dcb8` | 196 | `CustomIsrGetID` |
| `8004dd7c` | 104 | `CustomIsrStop` |
| `8004dde4` | 216 | `CustomIsrStart` |
| `8004debc` | 44 | `CustomIsrClear` |
| `8004dee8` | 84 | `CpuWdiDisable` |
| `8004df3c` | 76 | `CpuWdiEnable` |
| `8004df88` | 200 | `CpuWdiConfigure` |
| `8004e050` | 524 | `CpuCacheUnlock` |
| `8004e25c` | 652 | `CpuCacheFetchLock` |
| `8004e4e8` | 560 | `CpuCacheLockDump` |
| `8004e718` | 684 | `CpuInit` |
| `8004e9c4` | 636 | `Reboot` |
| `8004ec40` | 12 | `AeGetWall` or `GetSizeLS` or `GetSizeMS` (+209) |
| `8004ec4c` | 16 | `RtcSetDelta` or `LastErrorSet` or `SensorPoolSet` (+11) |
| `8004ec5c` | 52 | `MemLeakCounterSet` |
| `8004ec90` | 12 | `AeGetWall` or `GetSizeLS` or `GetSizeMS` (+209) |
| `8004ec9c` | 180 | `ListInsert` |
| `8004ed50` | 136 | `ListAddHead` |
| `8004edd8` | 12 | `ListAddTail` |
| `8004ede4` | 164 | `ListRemove` |
| `8004ee88` | 20 | `DpofGetPool` or `ListGetHead` or `ListGetNext` (+27) |
| `8004ee9c` | 20 | `DpofGetPool` or `ListGetHead` or `ListGetNext` (+27) |
| `8004eeb0` | 20 | `DpofGetPool` or `ListGetHead` or `ListGetNext` (+27) |
| `8004eec4` | 20 | `DpofGetPool` or `ListGetHead` or `ListGetNext` (+27) |
| `8004eed8` | 80 | `ListReset` |
| `8004ef28` | 128 | `ListFind` |
| `8004efa8` | 116 | `ListIterate` |
| `8004f01c` | 168 | `ListIterateAndDelete` |
| `8004f0c4` | 132 | `ListDeleteAndIterate` |
| `8004f148` | 8 | `url_feof` or `_sw_ft_pos` or `url_fileno` (+80) |
| `8004f150` | 32 | `ListMove` |
| `8004f170` | 300 | `ListSwapObjects` |
| `8004f29c` | 244 | `ListLimit` |
| `8004f390` | 16 | `TSP_Enable` or `TimingPause` or `PowerStateOn` (+4) |
| `8004f3a0` | 12 | `ClearFlag` or `TimingStop` or `TSP_Disable` (+5) |
| `8004f3ac` | 148 | `PowerSendData` |
| `8004f440` | 176 | `PowerPrepareData` |
| `8004f4f0` | 48 | `PowerCommitData` |
| `8004f520` | 160 | `PowerCacheMissStart` |
| `8004f5c0` | 56 | `PowerCacheMissStop` |
| `8004f5f8` | 116 | `PowerStatePrintf` |
| `8004f66c` | 3688 | `PowerStateParse` |
| `800504d4` | 244 | `PowerStateStart` |
| `800505c8` | 108 | `PowerStateStop` |
| `80050634` | 552 | `PowerStateTime` |
| `80050a84` | 148 | `UsbSetReadSetupEvent` |
| `80050b18` | 140 | `UsbRegisterReadSetupTransfers` |
| `80050ba4` | 300 | `UsbDeviceOnSetup` |
| `80050cd0` | 180 | `UsbDeviceOnTransfer` |
| `80050d84` | 104 | `UsbDeviceEpOpen` |
| `80050dec` | 44 | `UsbDeviceEpClose` |
| `80050e18` | 472 | `UsbDeviceRead` |
| `80050ff0` | 248 | `UsbDeviceReadSetup` |
| `800510e8` | 32 | `TimerUsbWriteTimeout` |
| `80051108` | 376 | `UsbDeviceWrite` |
| `80051280` | 84 | `UsbDeviceCancelTransfer` |
| `800512d4` | 216 | `UsbDeviceGetTransferStatus` |
| `800513ac` | 116 | `UsbDeviceWaitEvent` |
| `80051420` | 112 | `UsbDeviceWaitEventNoClear` |
| `80051490` | 88 | `UsbDeviceStall` |
| `800514e8` | 100 | `UsbDeviceCancelReadSetup` |
| `8005154c` | 168 | `WusbDeviceDnCountSet` |
| `800515f4` | 28 | `WusbDeviceDnTimeGet` or `WusbDeviceDnCountGet` |
| `80051610` | 28 | `WusbDeviceDnTimeSet` |
| `8005162c` | 28 | `WusbDeviceDnTimeGet` or `WusbDeviceDnCountGet` |
| `80051648` | 40 | `WusbDeviceDnObjectGet` |
| `80051670` | 80 | `WusbDeviceDnSizeGet` |
| `800516c0` | 148 | `WusbDeviceDnsAlloc` |
| `80051754` | 380 | `WusbDeviceDnSchedule` |
| `800518d0` | 148 | `UsbDeviceOnStdTransferComplete` |
| `80051964` | 292 | `OnStdStatus` |
| `80051a88` | 236 | `OnSetAddressStatus` |
| `80051b74` | 144 | `OnSetConfigurationStatus` |
| `80051c04` | 68 | `OnSetWusbDataTxPowerStatus` |
| `80051c48` | 168 | `OnSetConnectionContextStatus` |
| `80051cf0` | 84 | `OnSetKeyReadComplete` |
| `80051d44` | 56 | `TimerUsbSetAddressTimeout` |
| `80051d7c` | 464 | `OnSetDescriptorSetup` |
| `80051f4c` | 544 | `OnSetConfigurationSetup` |
| `8005216c` | 168 | `OnGetConfigurationSetup` |
| `80052214` | 3872 | `UsbDeviceOnStdSetup` |
| `80053134` | 204 | `OnStdWusbDnTransferComplete` |
| `80053200` | 1524 | `WusbDeviceOnStdMmcReceive` |
| `800537f4` | 168 | `TimerWusbTrustTimeoutCheck` |
| `8005389c` | 252 | `WusbDeviceEventsListner` |
| `80053998` | 84 | `UsbDeviceSetConfigSendStatus` |
| `800539ec` | 556 | `UsbCreateDeviceDesc` |
| `80053c18` | 296 | `UsbCreateConfigDesc` |
| `80053d40` | 252 | `UsbCreateInterfaceAssociationDesc` |
| `80053e3c` | 276 | `UsbCreateInterfaceDesc` |
| `80053f50` | 352 | `UsbCreateEndpointDesc` |
| `800540b0` | 152 | `UsbCreateStringDesc` |
| `80054148` | 404 | `UsbAddDesc` |
| `800542dc` | 236 | `UsbAddStringDesc` |
| `800543c8` | 212 | `UsbProduceDeviceQualifiers` |
| `8005449c` | 252 | `WusbCreateDevCapUwbDesc` |
| `80054598` | 156 | `WusbCreateBosDesc` or `WusbCreateSecurityDesc` |
| `80054634` | 240 | `WusbCreateEpCompanionDesc` |
| `80054724` | 136 | `WusbCreateEncTypeDesc` |
| `800547ac` | 156 | `WusbCreateBosDesc` or `WusbCreateSecurityDesc` |
| `80054848` | 632 | `UsbInit` |
| `80054ac0` | 24 | `UsbDeviceGetPhy` |
| `80054ad8` | 28 | `UsbDeviceGetPhyType` |
| `80054af4` | 216 | `UsbDeviceOpen` |
| `80054bcc` | 164 | `UsbDeviceClose` |
| `80054c70` | 116 | `UsbForceVbus` |
| `80054ce4` | 400 | `UsbDeviceConnect` |
| `80054e74` | 116 | `UsbDeviceGetStatus` |
| `80054ee8` | 88 | `UsbDeviceSetSpeed` |
| `80054f40` | 52 | `UsbDeviceGetSpeed` |
| `80054f74` | 72 | `UsbDeviceGetEpStatus` |
| `80054fbc` | 52 | `UsbDeviceGetEpPacketSize` |
| `80054ff0` | 352 | `UsbDeviceControlStateInit` |
| `80055150` | 364 | `UsbDeviceOnResetComplete` |
| `800552bc` | 36 | `UsbDeviceOnSuspend` |
| `800552e0` | 208 | `UsbDeviceOnReset` |
| `800553b0` | 36 | `UsbDeviceGetSetupPacket` |
| `800553d4` | 116 | `UsbDeviceInstallDcCallback` |
| `80055448` | 244 | `UsbDeviceOpenWired` |
| `8005553c` | 44 | `UsbDeviceCloseWired` |
| `80055568` | 160 | `UsbDeviceConnectWired` |
| `80055608` | 464 | `UsbDcSubmitTransaction` |
| `800557d8` | 152 | `UsbDcTransferComplete` |
| `80055870` | 36 | `UsbDcMmuIsr` or `UsbHcMmuIsr` |
| `80055894` | 304 | `UsbDcEpCancelTransfer` |
| `800559c4` | 144 | `UsbDcTrapIsr` |
| `80055a54` | 644 | `UsbDcInit` |
| `80055cd8` | 1372 | not recognized |
| `80056234` | 176 | `UsbDcEpDeinit` |
| `800562e4` | 256 | `UsbDcDeinit` |
| `800563e4` | 428 | `UsbDcEpInit` |
| `80056590` | 252 | `UsbDcEpTransfer` |
| `8005668c` | 24 | `UsbDcSetAddress` |
| `800566a4` | 336 | `UsbDcEpStall` |
| `800567f4` | 44 | `UsbDcSetTestMode` |
| `80056820` | 52 | `UsbDcSetSpeed` |
| `80056854` | 12 | `AeGetWall` or `GetSizeLS` or `GetSizeMS` (+209) |
| `80056860` | 140 | `UsbDcIsrsRegister` |
| `800568ec` | 68 | `UsbDcIsrsUnregister` |
| `80056930` | 56 | `UsbSearchLanguage` |
| `80056968` | 620 | `UsbDeleteDescCb` |
| `80056bd4` | 628 | `UsbSubmitDescCb` |
| `80056e48` | 1020 | `UsbScanDescTree` |
| `80057244` | 480 | `UsbGetDesc` |
| `80057424` | 28 | `UsbSubmitDesc` |
| `80057440` | 16 | `UsbDeleteDesc` |
| `80057450` | 40 | `CguGetFrequency` |
| `80057478` | 76 | `CguUpdateShadow` |
| `800574c4` | 528 | `CguUnitSetEnabled` |
| `800576d4` | 1196 | `CguClkSetEnabled` |
| `80057b80` | 124 | `CguUnitGetEnabled` |
| `80057bfc` | 24 | `CguClkGetEnabled` |
| `80057c14` | 384 | `CguPrintStatistics` |
| `80057d94` | 308 | `CguQueryGeneral` |
| `80057ec8` | 1336 | `CguFreqQuery` |
| `80058400` | 2748 | `CguClkConfig` |
| `80058ebc` | 428 | `CguInit` |
| `80059068` | 12 | `HceGetSmallPoolSize` or `FE_Engine_GetVersion` or `CguGetMainOscFrequency` |
| `80059074` | 100 | `PowerInit` |
| `800590d8` | 204 | `PowerOff` |
| `800591a4` | 60 | `PwrcResetFf` |
| `800591e0` | 164 | `PwrcPowerOnEnable` |
| `80059284` | 40 | `PwrcGetPowerOnSource` |
| `800592ac` | 280 | `DmaAllocateTransactionBuffer` |
| `800593c4` | 120 | `DmaFreeTransactionBuffer` |
| `8005943c` | 8 | `Get` or `Copy` or `Init` (+253) |
| `80059444` | 360 | `DmaAddTransaction` |
| `800595ac` | 128 | `DmaSetBankControl` |
| `8005962c` | 368 | `ScratchPadInit` |
| `8005979c` | 100 | `ScratchPadGetMap` |
| `80059800` | 84 | `IsScratchpadBankLocked` |
| `80059854` | 144 | `DmaIsLocked` |
| `800598e4` | 160 | `ScratchPadGetBankMutex` |
| `80059984` | 220 | `ScratchPadConfigRamControl` |
| `80059a60` | 204 | `ScratchPadLock` |
| `80059b2c` | 8 | `Read` or `sqrt` or `operator new[](unsigned long)` (+531) |
| `80059b34` | 52 | `ScratchPadPutBankMutex` |
| `80059b68` | 176 | `ScratchPadUnlock` |
| `80059c18` | 8 | `Read` or `sqrt` or `operator new[](unsigned long)` (+531) |
| `80059c20` | 276 | `BackupScratchpad` |
| `80059d34` | 240 | `RestoreScratchpad` |
| `80059e24` | 204 | `IsrFastDmaCopySequence` |
| `80059ef0` | 288 | `DmaFastCopySequence` |
| `8005a010` | 280 | `DmaExecutePendingTransactions` |
| `8005a128` | 692 | `DmaMemCopy` |
| `8005a3dc` | 692 | `DmaBlockCopyBottomUp` |
| `8005a690` | 716 | `DmaBlockCopy` |
| `8005a95c` | 36 | `DmaAdjustFillConst` |
| `8005a980` | 12 | `FlushUnLock` or `PtpDbUnlock` or `AvzTablesInit` (+18) |
| `8005a98c` | 12 | `FlushUnLock` or `PtpDbUnlock` or `AvzTablesInit` (+18) |
| `8005a998` | 76 | `DmaRestoreDmaLineClients` or `DmaRestoreDmaBlockClients` |
| `8005a9e4` | 76 | `DmaRestoreDmaLineClients` or `DmaRestoreDmaBlockClients` |
| `8005aa30` | 48 | `DmaCreateBankOffsets` |
| `8005aa60` | 108 | `DmaCfgShadowRead` |
| `8005aacc` | 724 | `DmaInit` |
| `8005ada0` | 480 | `IsrDmaLineEnd` |
| `8005af80` | 472 | `IsrDmaBlockEnd` |
| `8005b158` | 144 | `ModeType2Str` |
| `8005b1e8` | 492 | `SmdbSelectModeConfig` |
| `8005b3d4` | 456 | `SmdbModePhaseToId` |
| `8005b59c` | 128 | `SmdbGetActiveSlotMacId` |
| `8005b61c` | 8 | `Read` or `sqrt` or `operator new[](unsigned long)` (+531) |
| `8005b624` | 140 | `SmdbLoadToSlotMacPage` |
| `8005b6b0` | 8 | `Read` or `sqrt` or `operator new[](unsigned long)` (+531) |
| `8005b6b8` | 340 | `SmdbSwitchToBootSlotMac` |
| `8005b80c` | 296 | `SmdbDumpDb` |
| `8005b934` | 596 | `SmdbDumpSlotMac` |
| `8005bb88` | 848 | `SmdbInit` |
| `8005bed8` | 408 | `SmdbSwitchToSlotMac` |
| `8005c070` | 492 | `_tx_queue_create` |
| `8005c25c` | 220 | `_tx_mutex_info_get` or `_tx_queue_info_get` |
| `8005c338` | 404 | `_tx_mutex_delete` or `_tx_semaphore_delete` |
| `8005c4cc` | 404 | `_tx_mutex_delete` or `_tx_semaphore_delete` |
| `8005c660` | 1228 | `_tx_queue_receive` |
| `8005cb2c` | 1148 | `_tx_queue_send` |
| `8005cfa8` | 408 | `_tx_semaphore_get` |
| `8005d140` | 220 | `_tx_mutex_info_get` or `_tx_queue_info_get` |
| `8005d21c` | 376 | `_tx_semaphore_put` |
| `8005d394` | 64 | `hex` |
| `8005d3d4` | 44 | `putDebugChar` |
| `8005d400` | 40 | `getDebugChar` |
| `8005d428` | 196 | `putpacket` |
| `8005d4ec` | 92 | `mem2hex` |
| `8005d548` | 200 | `set_debug_traps` |
| `8005d610` | 148 | `hexToInt` |
| `8005d6a4` | 56 | `set_async_breakpoint` |
| `8005d6dc` | 2088 | `handle_exception` |
| `8005df04` | 88 | `breakpoint` |
| `8005df5c` | 16 | `adel` |
| `8005df6c` | 176 | `GdbPrint` |
| `8005e01c` | 64 | `printf_gdb` |
| `8005e05c` | 324 | `_tx_semaphore_create` |
| `8005e1a0` | 440 | `_tx_queue_cleanup` |
| `8005e358` | 428 | `_tx_mutex_cleanup` or `_tx_semaphore_cleanup` |
| `8005e504` | 1168 | `FcuMsOperation` |
| `8005e994` | 684 | `_fx_file_delete` |
| `8005ec40` | 656 | `_fx_current_file_delete` |
| `8005eed0` | 1912 | `_fx_file_write` |
| `8005f648` | 440 | `_fx_file_create` |
| `8005f800` | 1664 | `_fx_directory_free_search` |
| `8005fe80` | 424 | `DcuClientSet` |
| `80060028` | 100 | `DcuClientGet` |
| `8006008c` | 148 | `DcuClientGetStatus` |
| `80060120` | 784 | `DcuSlotMachineLoadEx` |
| `80060430` | 36 | `DcuSlotMachineLoad` |
| `80060454` | 40 | `DcuSlotMachineDiffLoad` |
| `8006047c` | 148 | `DcuSlotMachineMerge` |
| `80060510` | 8 | `Get` or `Copy` or `Init` (+253) |
| `80060518` | 144 | `DcuSlotMachineActivePage` |
| `800605a8` | 76 | `DcuSlotMachineGetDummy` |
| `800605f4` | 508 | `DcuSlotMachineLoadToPage` |
| `800607f0` | 208 | `DcuSlotMachineSwitchToPage` |
| `800608c0` | 172 | `DcuCacheAllowGet` |
| `8006096c` | 256 | `DcuCacheAllowSet` |
| `80071f28` | 16 | `__fb_section_1_start` or `Af_Get_MinTime_ScanMode` |
| `80071f38` | 8 | `Get` or `Copy` or `Init` (+253) |
| `80071f40` | 316 | not recognized |
| `8007207c` | 268 | not recognized |
| `80072188` | 12 | `lseek` or `MCAceDBHandler::GetFloatField(int, int, void*)` |
| `80072194` | 8 | `Get` or `error` or `fstat` (+256) |
| `8007219c` | 16 | `ioctl` or `M_WSPrint` or `CCFile::Control(char const*, ...)` (+1) |
| `800721ac` | 8 | `Dump` or `Init` or `free` (+383) |
| `800721b4` | 8 | `Dump` or `Init` or `free` (+383) |
| `800721bc` | 8 | `Get` or `error` or `fstat` (+256) |
| `800721c4` | 8 | `_exit` |
| `800721cc` | 8 | `Get` or `error` or `fstat` (+256) |
| `800721d4` | 8 | `Dump` or `Init` or `free` (+383) |
| `800721dc` | 8 | `Get` or `error` or `fstat` (+256) |
| `800721e4` | 8 | `Get` or `error` or `fstat` (+256) |
| `800721ec` | 8 | `Get` or `error` or `fstat` (+256) |
| `800721f4` | 8 | `Get` or `error` or `fstat` (+256) |
| `800721fc` | 8 | `Project_x` or `_libc_private_storage` |

## Block at `81000400`

About 3 KB at position `0x100640`, in compact MIPS16 instructions. It is the **second boot**: it reads the resident code from internal memory and starts it. Its 12 functions are described in the [update study](../analisi/studio/aggiornamento.md).

## Audio coprocessor

The four blocks that take turns at `bfc08000` are programs of the AAC encoder. Each one carries its own names.

### COPMASKING.BIN

| Address | Bytes | Function |
|---|--:|---|
| `bfc08000` | — | `CopBoot` |
| `bfc08000` | — | `_start` |
| `bfc08030` | — | `CopRestart` |
| `bfc08078` | 212 | `prvJustGetMaskingMono` |
| `bfc0814c` | 644 | `prvComputeExcitationPatternSubBark_fix` |
| `bfc083d0` | 528 | `prvComputeMaskFromSubBarkExcitation` |
| `bfc085e0` | 232 | `mul_u64_u32` |
| `bfc086c8` | 480 | `square_root` |
| `bfc088a8` | 228 | `div_1616u_302u_428u` |
| `bfc0898c` | 32 | `mult_131i_131i` |
| `bfc089ac` | 40 | `usignbits` |
| `bfc089d4` | 28 | `CopEnd` |
| `bfc089f0` | 672 | `__udivmoddi4` |
| `bfc08c90` | 32 | `__udivdi3` |
| `bfc08cb0` | 44 | `__umoddi3` |
| `bfc08cdc` | 192 | `__divdi3` |
| `bfc08d9c` | 192 | `__moddi3` |

### COPNMRLOOP1.BIN

| Address | Bytes | Function |
|---|--:|---|
| `bfc08000` | — | `CopBoot` |
| `bfc08000` | — | `_start` |
| `bfc08030` | — | `CopRestart` |
| `bfc08078` | 116 | `NmrIteration` |
| `bfc080ec` | 100 | `prvQuantizeAndEntropy0` |
| `bfc08150` | 752 | `prvQuantizeRLCSpectrumInvQ` |
| `bfc08440` | 768 | `prvQuantizeRLCSpectrumDIFFInvQ` |
| `bfc08740` | 108 | `div_U32_by_U32` |
| `bfc087ac` | 104 | `prvDecodeAndComputeNmr` |
| `bfc08814` | 36 | `prvMeasureCodingError` |
| `bfc08838` | 1276 | `ComputeExcAndNmr` |
| `bfc08d34` | 100 | `div_032u_032u` |
| `bfc08d98` | 24 | `mult_266i_032u_266i` |
| `bfc08db0` | 16 | `mult_266u_160u_266u` |
| `bfc08dc0` | 36 | `signbits` |
| `bfc08de4` | 92 | `round16` |
| `bfc08e40` | 108 | `div_1319u_527u_824u` |
| `bfc08eac` | 180 | `div_266u_302u_923u` |
| `bfc08f60` | 40 | `usignbits` |
| `bfc08f88` | 28 | `CopEnd` |
| `bfc08fa4` | — | `mult_032u_032u_032u` |

### COPQTTABLE.BIN

| Address | Bytes | Function |
|---|--:|---|
| `bfc08000` | — | `CopBoot` |
| `bfc08000` | — | `_start` |
| `bfc08030` | — | `CopRestart` |
| `bfc08078` | 148 | `prvProcess0C` |
| `bfc0810c` | 192 | `auResampleWeightFactorBark` |
| `bfc081cc` | 760 | `prvGetMaskingThresholdMono` |
| `bfc084c4` | 316 | `prvWeightSpectrumNORM` |
| `bfc08600` | 108 | `div_1418u_1418u_032u` |
| `bfc0866c` | 32 | `mult_131i_131i` |
| `bfc0868c` | 28 | `CopEnd` |
| `bfc086a8` | 672 | `__udivmoddi4` |
| `bfc08948` | 32 | `__udivdi3` |
| `bfc08968` | 44 | `__umoddi3` |
| `bfc08994` | 192 | `__divdi3` |
| `bfc08a54` | 192 | `__moddi3` |

### COPTRANSFORM.BIN

| Address | Bytes | Function |
|---|--:|---|
| `bfc08000` | — | `CopBoot` |
| `bfc08000` | — | `_start` |
| `bfc08030` | — | `CopRestart` |
| `bfc08078` | 212 | `prvTransformMono` |
| `bfc0814c` | 684 | `newauDct` |
| `bfc083f8` | 1060 | `FFT_fixed` |
| `bfc0881c` | 36 | `signbits` |
| `bfc08840` | 28 | `CopEnd` |
