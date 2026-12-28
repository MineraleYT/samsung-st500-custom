# Sistema operativo e hardware: funzioni, parte 2 di 3

[Inizio](../README.md) · [Sistema operativo e hardware](README.md) · [precedente](funzioni-01.md) · [successiva](funzioni-03.md)

## Tra Os/Misc/List.c e Os/Misc/PowerState.c

5 funzioni, da `8002e6ac` a `8002e80c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8002e6ac` | `PowerStateOn` | 16 | Dati: `gbPowerStateOn` | — | `PowerStateStart` |
| `8002e6bc` | `PowerStateOff` | 12 | Azzera `gbPowerStateOn` | — | `PowerStateStop` |
| `8002e6c8` | `PowerSendData` | 148 | Dati: `gbPowerStateOn`, `szUnitName` | `strcpy`, `strlen`, `vsprintf`, `TimingMark` | `CguUnitSetEnabled`, `CguClkSetEnabled`, `DcuSlotMachineGetDummy`, `DcuClientSubmit`, `PowerStateStart` +5 |
| `8002e75c` | `PowerPrepareData` | 176 | Dati: `szPreparedMsg`, `gbPowerStateOn`, `szUnitName` | `strcpy`, `strlen`, `vsprintf` | `PowerStateStart` |
| `8002e80c` | `PowerCommitData` | 48 | Dati: `gbPowerStateOn`, `szPreparedMsg` | `TimingMark` | `FnVopuLine`, `IsrEndOfFrame` |

## Os/Misc/PowerState.c

7 funzioni, da `8002e83c` a `8002f950`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8002e83c` | `PowerCacheMissStart` | 160 | Testi: `Uknown cache type.` | `OsSysHaltEx` | `PowerStateTime` |
| `8002e8dc` | `PowerCacheMissStop` | 56 |  | — | `PowerStateTime` |
| `8002e914` | `PowerStatePrintf` | 116 | Dati: `_libc_data` | `vsprintf`, `strlen`, `_fx_file_write`, `vfprintf` | `PowerStateParse` |
| `8002e988` | `PowerStateParse` | 3688 | Testi: `Power Report ------------`, `Stop`, `CGU` +59. Dati: `szUnitName`, `pfxPowerFile`, `szUnitId` +3 | `memset`, `PowerStatePrintf`, `TimingGetNextString`, `strstr`, `sscanf` +8 | `PowerStateStop` |
| `8002f7f0` | `PowerStateStart` | 244 | Testi: `PowerState - Start`, `Off`, `%d*%d`. Dati: `gbDacEnable` | `PowerStateOn`, `TimingAllocate`, `TimingStart`, `TimingMark`, `CopGetClockState` +6 | `PowerStateTime` |
| `8002f8e4` | `PowerStateStop` | 108 | Testi: `<CGU>0x%08x - 0x00000000`, `PowerState - Stop` | `TimingMarkF`, `TimingMark`, `TimingStop`, `TimingFindNextLabel`, `PowerStateParse` +2 | `PowerStateTime` |
| `8002f950` | `PowerStateTime` | 552 | Testi: `%d %s`, `Maximum duration is 5s, setting default to 100ms…`. Dati: `guiCacheMiss`, `_libc_data` | `sscanf`, `PowerStateStart`, `PowerCacheMissStart`, `OsThreadSleepMS`, `PowerCacheMissStop` +9 | `MonitorPowerStateTime` |

## Os/Misc/Math.c

1 funzioni, da `8002fb78` a `8002fb78`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8002fb78` | `Log2` | 188 | Testi: `Log2: What logarithm of zero would be ?` | `OsSysHaltEx` | `ApsCmpGetBrcSf`, `CreateLscRes`, `LscCalib`, `AeCalculateEvStep`, `BrcV1Feedback` +1 |

## Tra Os/Misc/Math.c e Os/Motor/MotorC10.c

30 funzioni, da `8002fc34` a `800303f0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8002fc34` | `Pow2` | 164 |  | — | `ApsCmpGetBrcSf` |
| `8002fcd8` | `Gcd` | 40 |  | — | `Lcm`, `Image_GetRatio` |
| `8002fd00` | `Lcm` | 48 | Breve; unica chiamata a `Gcd` | `Gcd` | `PathGetOverlapGeometric` |
| `8002fd30` | `SignedMedian` | 140 |  | — | — |
| `8002fdbc` | `SetMepCurrentCode` | 12 | Imposta `uiMepCurrentCode` | — | `LdcPathInit`, `Go`, `MepLoadCode`, `MepCommonInit` |
| `8002fdc8` | `GetMepCurrentCode` | 12 | Restituisce `uiMepCurrentCode` | — | `Go`, `MepLoadCode` |
| `8002fdd4` | `FlushDCacheRegionByAddr` | 28 |  | — | `CPU_FlushDCacheRegion` |
| `8002fdf0` | `_clean_loop` | 20 |  | — | — |
| `8002fe04` | `CPU_FlushDCache` | 36 |  | — | `CPU_FlushDCacheRegion`, `Reboot`, `set_async_breakpoint`, `handle_exception`, `CopEnd` +17 |
| `8002fe38` | `_flush_loop` | 20 |  | — | — |
| `8002fe4c` | `InvalidateDCacheRegionByAddr` | 28 |  | — | `CPU_InvalidateDCacheRegion` |
| `8002fe68` | `_nowrite_loop` | 20 |  | — | — |
| `8002fe7c` | `CPU_InvalidateICache` | 36 |  | — | `mips_jump_rom_c6`, `mips_jump_rom_c7`, `mips_jump_rom_c8`, `mips_jump_rom_c9`, `mips_jump_rom_c10` +4 |
| `8002feb0` | `_iflush_loop` | 20 |  | — | — |
| `8002fec4` | `mips_jump_rom_c6` | 36 | Chiama tramite puntatore | `CPU_InvalidateICache` | — |
| `8002fee8` | `mips_jump_rom_c7` | 36 | Chiama tramite puntatore | `CPU_InvalidateICache` | — |
| `8002ff0c` | `mips_jump_rom_c8` | 56 | Chiama tramite puntatore | `CPU_InvalidateICache` | — |
| `8002ff44` | `mips_jump_rom_c9` | 56 | Chiama tramite puntatore | `CPU_InvalidateICache` | — |
| `8002ff7c` | `mips_jump_rom_c10` | 56 | Chiama tramite puntatore | `CPU_InvalidateICache` | `Reboot` |
| `8002ffb4` | `mips_jump_rom_c11` | 72 | Chiama tramite puntatore | `CPU_InvalidateICache` | — |
| `800301b8` | `IsrMmuLmcCommon` | 148 | Dati: `psMotorsControl` | — | `IsrMmuLmc0`, `IsrMmuLmc1`, `IsrMmuLmc2`, `IsrMmuLmc3` |
| `8003024c` | `IsrMmuLmc0` | 32 |  | `_tx_isr_clear`, `IsrMmuLmcCommon` | via puntatore: `MotorInit` |
| `8003026c` | `IsrMmuLmc1` | 32 |  | `_tx_isr_clear`, `IsrMmuLmcCommon` | via puntatore: `MotorInit` |
| `8003028c` | `IsrMmuLmc2` | 32 |  | `_tx_isr_clear`, `IsrMmuLmcCommon` | via puntatore: `MotorInit` |
| `800302ac` | `IsrMmuLmc3` | 32 |  | `_tx_isr_clear`, `IsrMmuLmcCommon` | via puntatore: `MotorInit` |
| `800302cc` | `IsrEosLmcCommon` | 160 | Dati: `psMotorsControl` | `_tx_isr_suspend`, `DcuClientStop`, `DcuClientClose`, `CguUnitSetEnabled` | `IsrEosLmc0`, `IsrEosLmc1`, `IsrEosLmc2`, `IsrEosLmc3` |
| `8003036c` | `IsrEosLmc0` | 44 | Dati: `evMotor` | `IsrEosLmcCommon`, `_tx_event_flags_set` | via puntatore: `MotorInit` |
| `80030398` | `IsrEosLmc1` | 44 | Dati: `evMotor` | `IsrEosLmcCommon`, `_tx_event_flags_set` | via puntatore: `MotorInit` |
| `800303c4` | `IsrEosLmc2` | 44 | Dati: `evMotor` | `IsrEosLmcCommon`, `_tx_event_flags_set` | via puntatore: `MotorInit` |
| `800303f0` | `IsrEosLmc3` | 44 | Dati: `evMotor` | `IsrEosLmcCommon`, `_tx_event_flags_set` | via puntatore: `MotorInit` |

## Os/Motor/MotorC10.c

9 funzioni, da `8003041c` a `80031040`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8003041c` | `MotorInit` | 632 | Testi: `Motor`. Dati: `psMotorsControl`, `txIsrMmuLmc0`, `txIsrMmuLmc1` +7 | `PoolCallocEx`, `_tx_isr_mask`, `_tx_isr_register`, `_tx_event_flags_create` | in tabella: `sSectionInit` |
| `80030694` | `MotorSet` | 660 | Testi: `LMC: Configuring command timing error`, `LMC: Setting command to non active motor`, `LMC: using illegal sequence id 0xFFFFFFFF` +2. Dati: `psMotorsControl` | `_tx_thread_interrupt_control`, `OsSysHaltEx`, `CPU_FlushDCacheRegion`, `DcuClientSet`, `DcuClientSubmit` +1 | `DirectMotorSet` |
| `80030928` | `MotorConfig` | 712 | Testi: `LMC: Illegal motor ID`, `LMC: Configuring active motor`, `LMC: MMU client opening failure`. Dati: `psMotorsControl`, `evMotor` | `_tx_thread_interrupt_control`, `GpioGroupSelect`, `DcuClientOpen`, `CguUnitSetEnabled`, `_tx_isr_clear` +4 | `DirectMotorConfig` |
| `80030bf0` | `MotorNotifyHce` | 92 | Dati: `psMotorsControl` | — | `DirectMotorGo` |
| `80030c4c` | `MotorGo` | 436 | Testi: `LMC: Illegal motor ID`, `LMC: Go to non activated motor`. Dati: `psMotorsControl` | `_tx_thread_interrupt_control`, `CguUnitSetEnabled`, `OsSysHaltEx` | `DirectMotorGo` |
| `80030e00` | `MotorWaitEvent` | 60 | Dati: `evMotor` | `_tx_event_flags_get` | `DirectMotorWait` |
| `80030e3c` | `MotorStop` | 376 | Testi: `LMC: Illegal motor ID`. Dati: `psMotorsControl`, `evMotor` | `_tx_thread_interrupt_control`, `CguUnitSetEnabled`, `OsSysHaltEx`, `_tx_event_flags_set`, `DcuClientStop` +1 | `DirectMotorStop` |
| `80030fb4` | `MotorGetStatus` | 140 | Testi: `LMC: Illegal motor ID`. Dati: `psMotorsControl` | `OsSysHaltEx` | `AeSetGpioMShutterOpen`, `DirectMotorSet`, `DirectMotorGo`, `AeSetGpioMShutterClose`, `ChargingStroboSet` |
| `80031040` | `MotorGetTransactionCounter` | 116 | Testi: `LMC: Illegal motor ID` | `OsSysHaltEx` | `DirectMotorGetAttributes` |

## Os/Pwm/PwmTimer.c

22 funzioni, da `800310b8` a `80031af0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800310b8` | `PwmTimerPreallocate` | 248 | Testi: `All PWM objects are taken`. Dati: `sPwmTimers`, `hPwmTimerObjectPool` | `PoolAllocEx`, `ListAddTail`, `ListGetHead`, `OsSysHaltEx` | `PwmTimerSetType` |
| `800311b0` | `PwmTimerGetAllocObj` | 208 | Testi: `All pleallocated PWM objects are taken`, `All PWM objects are taken`. Dati: `sPwmTimers`, `hPwmTimerObjectPool` | `PoolAllocEx`, `OsSysHaltEx` | `PwmTimerAdd` |
| `80031280` | `PwmTimerAddObj` | 100 | Dati: `sPwmTimers` | `ListAddTail`, `ListGetNext` | `PwmTimerAdd` |
| `800312e4` | `PwmTimerIsLastSeq` | 56 | Dati: `sPwmTimers` | — | `PwmTimerSet`, `PwmTimerInterrupt` |
| `8003131c` | `PwmTimerSet` | 344 | Dati: `sPwmTimers` | `_tx_isr_mask`, `PwmTimerIsLastSeq`, `_tx_isr_unmask`, `ListGetNext`, `ListGetHead` | `PwmTimerInterrupt`, `PwmTimerExecuteSeq` |
| `80031474` | `PwmTimerInterrupt` | 200 | Dati: `sPwmTimers` | `PwmTimerSet`, `PwmTimerIsLastSeq`, `PwmSetPower` | `PwmTimerInterrupt7`, `PwmTimerInterrupt6`, `PwmTimerInterrupt5`, `PwmTimerInterrupt4`, `PwmTimerInterrupt3` +3 |
| `8003153c` | `PwmTimerInterrupt7` | 8 | Breve; unica chiamata a `PwmTimerInterrupt` | `PwmTimerInterrupt` | via puntatore: `PwmTimerInit` |
| `80031544` | `PwmTimerInterrupt6` | 8 | Breve; unica chiamata a `PwmTimerInterrupt` | `PwmTimerInterrupt` | via puntatore: `PwmTimerInit` |
| `8003154c` | `PwmTimerInterrupt5` | 8 | Breve; unica chiamata a `PwmTimerInterrupt` | `PwmTimerInterrupt` | via puntatore: `PwmTimerInit` |
| `80031554` | `PwmTimerInterrupt4` | 8 | Breve; unica chiamata a `PwmTimerInterrupt` | `PwmTimerInterrupt` | via puntatore: `PwmTimerInit` |
| `8003155c` | `PwmTimerInterrupt3` | 8 | Breve; unica chiamata a `PwmTimerInterrupt` | `PwmTimerInterrupt` | via puntatore: `PwmTimerInit` |
| `80031564` | `PwmTimerInterrupt2` | 8 | Breve; unica chiamata a `PwmTimerInterrupt` | `PwmTimerInterrupt` | via puntatore: `PwmTimerInit` |
| `8003156c` | `PwmTimerInterrupt1` | 8 | Breve; unica chiamata a `PwmTimerInterrupt` | `PwmTimerInterrupt` | via puntatore: `PwmTimerInit` |
| `80031574` | `PwmTimerInterrupt0` | 8 | Breve; unica chiamata a `PwmTimerInterrupt` | `PwmTimerInterrupt` | via puntatore: `PwmTimerInit` |
| `8003157c` | `PwmTimerStop` | 104 | Dati: `sPwmTimers` | `_tx_isr_mask`, `PwmSetPower` | `PwmTimerSetType`, `DirectPwmTimerStop`, `CecCommonExit`, `CecIdleEnter`, `CecIdleExit` +4 |
| `800315e4` | `PwmTimerExecuteSeq` | 128 | Dati: `sPwmTimers` | `PwmSetPower`, `_tx_thread_interrupt_control`, `ListGetHead`, `PwmTimerSet` | `PwmTimerAdd`, `DirectPwmTimerExecuteSeq`, `CecPwmCfgSendSeq`, `CecIdleEnter`, `CecIdleOnGpioInterrupt` +3 |
| `80031664` | `PwmTimerAdd` | 516 | Dati: `sPwmTimers`, `gulChipFreq` | `PwmGetParam`, `PwmCalcHighLowEx`, `PwmTimerGetAllocObj`, `PwmTimerAddObj`, `PwmTimerExecuteSeq` | `DirectPwmTimerAdd`, `DirectPwmTimerAddEx`, `CecPwmCfgSendSeq`, `CecIdleEnter`, `CecReceiveOnTimer` +2 |
| `80031868` | `PwmTimerCleanList` | 132 | Dati: `hPwmTimerObjectPool` | `ListGetHead`, `ListGetNext`, `PoolFreeEx`, `ListReset` | `PwmTimerConfig`, `PwmTimerSetMaxObjects`, `PwmTimerSetType` |
| `800318ec` | `PwmTimerConfig` | 108 | Dati: `sPwmTimers` | `PwmTimerCleanList`, `ListGetHead` | `DirectPwmTimerConfig`, `CecCommonExit`, `CecIdleEnter`, `CecReceiveOnTimer`, `CecReceiveOnGpioInterrupt` +2 |
| `80031958` | `PwmTimerSetMaxObjects` | 164 | Dati: `sPwmTimers`, `byPwmStatus`, `hPwmTimerObjectPool` | `PwmTimerCleanList`, `PoolDestroy`, `PoolCreateEx` | `PwmTimerInit`, `AppSetParamLong` |
| `800319fc` | `PwmTimerInit` | 244 | Dati: `sPwmTimers`, `hPwmTimerObjectPool` | `ListReset`, `_tx_isr_mask`, `_tx_isr_register`, `PwmTimerSetMaxObjects` | `PwmInit` |
| `80031af0` | `PwmTimerSetType` | 200 | Testi: `An attempt to set unsupported PWM timer type has…`. Dati: `sPwmTimers` | `PwmTimerStop`, `PwmTimerCleanList`, `OsSysHaltEx`, `PwmTimerPreallocate` | `CecCommonDo` |

## Tra Os/Pwm/PwmTimer.c e Os/Rtos/OsTimer.c

53 funzioni, da `80031bb8` a `800343b0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80031bb8` | `PwmSetParam` | 48 | Dati: `ulParamHighTimeResolution`, `bParamPwmDisableWhileSetting` | — | `AppSetParamLong` |
| `80031be8` | `PwmGetParam` | 60 | Dati: `ulParamHighTimeResolution`, `bParamPwmDisableWhileSetting` | — | `PwmTimerAdd` |
| `80031c24` | `PwmInit` | 56 | Dati: `uiFixedPoint` | `CguUnitSetEnabled`, `PwmTimerInit` | in tabella: `sSectionInit` |
| `80031c5c` | `PwmCalcHighLowEx` | 372 | Dati: `ulParamHighTimeResolution`, `uiFixedPoint` | `__udivdi3` | `PwmTimerAdd`, `PwmConfig` |
| `80031dd0` | `PwmConfig` | 292 | Dati: `gulChipFreq`, `bParamPwmDisableWhileSetting`, `uiFixedPoint` | `CguUnitSetEnabled`, `PwmCalcHighLowEx`, `_tx_thread_interrupt_control` | `AppPwmConfigCounter` |
| `80031ef4` | `PwmEnable` | 52 |  | `GpioGroupSelect` | — |
| `80031f28` | `PwmStart` | 140 | Dati: `byPwmStatus` | `_tx_thread_interrupt_control`, `CguUnitSetEnabled` | `AppPwmSetCounter` |
| `80031fb4` | `PwmStop` | 144 | Dati: `byPwmStatus` | `_tx_thread_interrupt_control`, `CguUnitSetEnabled` | `AppPwmSetCounter` |
| `80032044` | `PwmSetPower` | 216 | Dati: `byPwmStatus` | `_tx_thread_interrupt_control`, `CguUnitSetEnabled` | `PwmTimerInterrupt`, `PwmTimerStop`, `PwmTimerExecuteSeq` |
| `800323ec` | `RtcTimeRead` | 88 | Dati: `gulRtcTime` | — | `IsrRtc`, `IsrFastRtc` |
| `80032444` | `RtcStatus` | 24 |  | — | `IsrFastRtc` |
| `8003245c` | `IsrRtc` | 100 | Dati: `gbRtcUse`, `evRtc` | `RtcTimeRead`, `_tx_event_flags_set` | via puntatore: `RtcInit` |
| `800324c0` | `IsrFastRtc` | 500 | Dati: `gbRtcUse`, `guiRtcStatus`, `gulRtcTime` +3 | `RtcStatus`, `_tx_event_flags_set`, `_tx_isr_mask`, `RtcTimeRead` | via puntatore: `RtcInit` |
| `800326b4` | `RtcFastAccessEnable` | 8 | Breve; unica chiamata a `_tx_isr_unmask` | `_tx_isr_unmask` | `RtcInit`, `RtcSetTime`, `RtcSetUserInfo` |
| `800326bc` | `RtcInit` | 328 | Testi: `Rtc`. Dati: `evRtc`, `gulRtcBaseYear`, `gulRtcInfo` +10 | `_tx_event_flags_create`, `_tx_isr_register`, `_tx_isr_clear`, `RtcFastAccessEnable`, `_tx_isr_unmask` | in tabella: `sSectionInit` |
| `80032804` | `RtcGetMaxTime` | 12 | Restituisce `ulRtcMaxValue` | — | `RtcGetTime` |
| `80032810` | `RtcSetMaxTime` | 12 | Imposta `ulRtcMaxValue` | — | `AppSetRtcMaxClock` |
| `8003281c` | `RtcGetTime` | 204 | Dati: `gbRtcUse`, `evRtc`, `gfnRtcGetTimeCb` +1 | `RtcGetMaxTime`, `_tx_event_flags_get` | `RtcGetUserTime`, `RtcSetUserTime`, `BurnSetUniqueId`, `BurnGetSectionsMap`, `BurnGetDualMBRSectionsMap` +1 |
| `800328e8` | `RtcGetDelta` | 12 | Restituisce `glRtcDelta` | — | `RtcGetUserTime`, `AppGetClockDelta` |
| `800328f4` | `RtcGetUserTime` | 92 | Dati: `gbRtcUseDelta` | `RtcGetTime`, `RtcGetDelta` | `AppGetClock`, `_fx_utility_get_time`, `AppMediaFormat`, `mov_write_packet`, `PCTime::EpochTime()` +1 |
| `80032950` | `RtcSetTime` | 156 | Dati: `gulRtcTime`, `glRtcDelta`, `gbRtcUse` +1 | `_tx_thread_interrupt_control`, `RtcFastAccessEnable` | `RtcSetUserTime` |
| `800329ec` | `RtcSetDelta` | 16 | Dati: `glRtcDelta` | — | `RtcSetUserTime`, `AppSetClockDelta` |
| `800329fc` | `RtcSetUserTime` | 88 | Dati: `gbRtcUseDelta` | `RtcSetTime`, `RtcGetTime`, `RtcSetDelta` | `AppSetClock`, `PCTime::SetEpochTime(unsigned long)` |
| `80032a54` | `RtcTimer` | 132 | Dati: `evRtc` | `_tx_event_flags_get` | `RtcWakeUp`, `BurnSetUniqueId`, `BurnGetSectionsMap`, `BurnGetDualMBRSectionsMap` |
| `80032ad8` | `RtcWakeUp` | 72 | Dati: `gulRtcTime` | `RtcTimer` | — |
| `80032b20` | `RtcSetTimeOut` | 188 | Dati: `gbRtcUse` | — | `RtcSetWakeUp`, `AppSetRtcWakeUpTime`, `DoReboot` |
| `80032bdc` | `RtcGetTimeOut` | 112 |  | — | `AppGetRtcWakeUpTime` |
| `80032c4c` | `RtcSetWakeUp` | 132 |  | `RtcSetTimeOut` | `AppSetRtcWakeUpFlag`, `DoReboot` |
| `80032cd0` | `RtcUse` | 16 | Dati: `gbRtcUse` | — | `AppSetParamLong`, `DoReboot` |
| `80032ce0` | `RtcGetBaseYear` | 12 | Restituisce `gulRtcBaseYear` | — | `AppConvertClockValue`, `AppGetClock`, `AppGetRtcWakeUpTime`, `AppGetParamLong`, `_fx_utility_get_time` +3 |
| `80032cec` | `RtcSetBaseYear` | 12 | Imposta `gulRtcBaseYear` | — | `AppSetParamLong` |
| `80032cf8` | `RtcPowerOff` | 80 | Dati: `gbRtcUse` | — | `ApsPowerOff`, `DoReboot` |
| `80032d48` | `RtcInstallGetTimeCallback` | 12 | Imposta `gfnRtcGetTimeCb` | — | `AppSetParamLong` |
| `80032d54` | `RtcUseDelta` | 16 | Dati: `gbRtcUseDelta` | — | `AppSetParamLong` |
| `80032d64` | `RtcGetUserInfo` | 140 | Dati: `gbRtcUse`, `evRtc`, `gulRtcInfoValue` | `_tx_event_flags_get` | — |
| `80032df0` | `RtcSetUserInfo` | 76 | Dati: `gbRtcUse`, `gulRtcInfoValue`, `gulRtcInfo` | `RtcFastAccessEnable` | — |
| `80032e3c` | `RtcPending` | 160 | Dati: `gbRtcUse`, `guiRtcStatus`, `evRtc` +1 | `_tx_event_flags_get` | — |
| `80032edc` | `_tx_event_flags_get` | 516 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_current_ptr` +1 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_timer_activate`, `_tx_thread_suspend` | `S_GetFastBootEvent`, `AdcRead`, `PoolHandleFlags`, `PoolCallocPagesEx`, `PoolAllocPagesEx` +137 |
| `800330e0` | `_tx_isr_suspend` | 16 |  | — | `IsrEosLmcCommon`, `IsrTgSend`, `IsrAgcSend`, `IsrLcdSend`, `IsrMotorSend` +43 |
| `800330f0` | `_tx_timer_activate` | 344 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_timer_current_ptr` +2 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control` | `_tx_event_flags_get`, `_tx_timer_thread_entry`, `_tx_mutex_get`, `_tx_timer_activate_api`, `_tx_queue_front_send` +5 |
| `80033248` | `_tx_timer_thread_entry` | 576 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_thread_suspend`, `_tx_timer_activate` | via puntatore: `_tx_timer_initialize` |
| `80033488` | `_tx_timer_initialize` | 276 | Testi: `System Timer Thread`. Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_timer_list` +13 | `READ_HW_VER_C10`, `memset`, `_tx_thread_create` | `_tx_initialize_high_level` |
| `8003359c` | `_tx_queue_create` | 492 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_queue_created_ptr` +1 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control` | `DebugInit`, `LayerQueueCreate`, `VOPU_Init`, `StatisticsInit`, `SensorQueueInit` +23 |
| `80033788` | `_tx_mutex_get` | 556 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_current_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_mutex_priority_change`, `_tx_timer_activate`, `_tx_thread_suspend` | `ScratchPadGetMap`, `ScratchPadGetBankMutex`, `ScratchPadConfigRamControl`, `FcuLock`, `FcuMediaInfoInit` +176 |
| `800339b4` | `_tx_mutex_info_get` | 220 |  | `_tx_thread_interrupt_control` | `IsScratchpadBankLocked`, `FcuIsLocked`, `PathLock` |
| `80033a90` | `_tx_event_flags_create` | 320 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_event_flags_created_ptr` +1 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control` | `S_GetFastBootEvent`, `S_SetFastBootEvent`, `SensorPreInit`, `AdcInit`, `CopAdcInit` +62 |
| `80033bd0` | `_tx_thread_relinquish` | 276 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_current_ptr` +3 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_thread_system_return` | `Z2cCtxSwitch`, `ThreadAvAudioPlayDecoder`, `PlayAudioStream` |
| `80033ce4` | `_tx_isr_clear` | 100 |  | `_tx_thread_interrupt_control` | `SdioWait`, `GpioGroupHandlerSetWithPriority`, `CustomIsrStart`, `CpuWdiDisable`, `CpuWdiConfigure` +13 |
| `80033d48` | `_tx_mutex_put` | 780 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_current_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_mutex_priority_change`, `_tx_thread_resume`, `_tx_thread_system_return` +2 | `ScratchPadGetMap`, `ScratchPadConfigRamControl`, `ScratchPadPutBankMutex`, `FcuUnlock`, `FcuMediaInfoInit` +175 |
| `80034054` | `_tx_mutex_prioritize` | 228 |  | `_tx_thread_interrupt_control` | `_tx_mutex_put` |
| `80034138` | `_tx_thread_resume_api` | 300 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_thread_resume`, `_tx_thread_system_return` | `Go`, `StatisticsCloseCapture`, `PipModeThreadControl`, `FilterRun`, `FilterPause` +6 |
| `80034264` | `_tx_mutex_create` | 332 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_mutex_created_ptr` +1 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control` | `ScratchPadInit`, `DmaInit`, `FcuInit`, `FcuMediaInfoInit`, `DebugPrint` +53 |
| `800343b0` | `_tx_thread_time_slice` | 276 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_current_ptr` +1 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control` | `_tx_timer_dont_activate` |

## Os/Rtos/OsTimer.c

1 funzioni, da `800344c4` a `800344c4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800344c4` | `TimerCreateMicro` | 404 | Testi: `No more timers!!!`. Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `sSysTimer` +1 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_timer_create`, `OsSysHaltEx` | `TimerCreate`, `AppCreateHCETimer` |

## Tra Os/Rtos/OsTimer.c e Os/Rtos/OsThread.c

42 funzioni, da `80034658` a `80037ee4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80034658` | `TimerCreate` | 16 | Breve; unica chiamata a `TimerCreateMicro` | `TimerCreateMicro` | `FcuInit`, `OsSysCheckRunCpuTest`, `JpegPathInit`, `ApsButtonsInit`, `ApsWavDoRecording` +7 |
| `80034668` | `TimerChangeMicro` | 252 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_timer_change` | `TimerChange` |
| `80034764` | `TimerChange` | 16 | Breve; unica chiamata a `TimerChangeMicro` | `TimerChangeMicro` | `FcuOperation`, `Go`, `DirectMsSleepWakeup`, `UsbDeviceWrite`, `DpsManager` +1 |
| `80034774` | `TimerActivate` | 240 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_timer_activate_api` | `FcuOperation`, `OsSysCheckRunCpuTest`, `Go`, `DirectMsSleepWakeup`, `UsbDeviceWrite` +4 |
| `80034864` | `TimerDeactivate` | 240 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_timer_deactivate_api` | `FcuOperationFail`, `FcuOperation`, `Go`, `IsrJpegDone`, `IsrJpegFreeze` +10 |
| `80034954` | `TimerDestroy` | 260 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_timer_deactivate_api`, `_tx_timer_delete` | `ApsWavDoRecording`, `StopHCETimer`, `StillVideoStop`, `SoundTimerExpiration`, `SoundTimerCreate` +1 |
| `80034a58` | `TimerInit` | 148 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `sSysTimer` | `READ_HW_VER_C10`, `memset` | `tx_application_define` |
| `80034aec` | `OsDumpTimerTable` | 368 | Testi: `*******************************`, `**********  Timers  ***********`, `ID: %02d` +1. Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_libc_data` +2 | `READ_HW_VER_C10`, `fwrite`, `fprintf`, `fputc` | `OsSysDump`, `MonitorDumpTimerTable` |
| `80034c5c` | `_tx_timer_activate_api` | 76 |  | `_tx_timer_activate` | `DcuConfig`, `TimerActivate`, `UsbHostControlTransfer`, `VibeOSStartTimer`, `GsiuSpecial2WD` |
| `80034ca8` | `_tx_semaphore_delete` | 404 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_semaphore_created_count` +4 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_timer_deactivate`, `_tx_thread_resume`, `_tx_thread_system_return` | `_fx_media_abort`, `_fx_media_invalidate`, `_fx_media_close`, `_fx_partition_format`, `TlFreeMemory` +3 |
| `80034e3c` | `_tx_time_get` | 160 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_timer_system_clock` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control` | `perf_eval_figure_head`, `perf_eval_figure_tail`, `OIS_Booting_PWMHandler`, `DspDrv_Get_Time`, `Ola_Time_Clock` +4 |
| `80034edc` | `_tx_queue_front_send` | 1404 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_current_ptr` +1 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_timer_activate`, `_tx_thread_suspend`, `_tx_thread_resume` +2 | `VOPU_Submit`, `AudioDataProcessing`, `AudioSetBuffer1`, `AudioFlushCodecBuffers`, `_os_zoran_queue_front_send` |
| `80035458` | `_tx_thread_priority_change` | 692 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_execute_ptr` +4 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_thread_resume`, `_tx_thread_system_return` | `OsSysBoostPriority`, `OsSysRestorePriority`, `CopPrimaryBoot`, `CecSrvThread`, `StatisticsRead` +5 |
| `8003570c` | `_tx_thread_sleep` | 316 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_current_ptr` +2 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_timer_activate`, `_tx_thread_suspend` | `OsThreadSleepMS`, `thrZ2cWriteByte`, `SensorIppUpdateSubmit`, `SensorUpdateIppGamma`, `BrowseImageMain` +14 |
| `80035848` | `_tx_event_flags_info_get` | 192 |  | `_tx_thread_interrupt_control` | `IsrPathGo`, `AudioPlayPriority`, `CaptureUpdateState`, `StillAsynchAllocator` |
| `80035908` | `_tx_queue_cleanup` | 440 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_thread_resume`, `_tx_thread_system_return`, `_tx_timer_deactivate` | via puntatore: `_tx_queue_front_send`, `_tx_queue_receive`, `_tx_queue_send` |
| `80035ac0` | `_tx_queue_delete` | 408 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_queue_created_count` +4 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_timer_deactivate`, `_tx_thread_resume`, `_tx_thread_system_return` | `LayerQueueDestroy`, `StatisticsUninit`, `SensorQueueRelease`, `ApsPipeOpen`, `ApsPipeClose` +18 |
| `80035c58` | `_tx_thread_timeout` | 268 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_thread_resume` | via puntatore: `_tx_thread_create` |
| `80035d64` | `_tx_thread_terminate` | 332 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_timer_deactivate`, `_tx_thread_interrupt_control`, `_tx_thread_suspend` | `OsThreadDynamicWaitAndTerminate`, `CopTerminateThread`, `Wait`, `GraphDestroy`, `DCM_Init` +5 |
| `80035eb0` | `_tx_thread_info_get` | 276 |  | `_tx_thread_interrupt_control` | `Wait`, `BrowseMovieSetState` |
| `80035fc4` | `_tx_event_flags_delete` | 408 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_event_flags_created_count` +4 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_timer_deactivate`, `_tx_thread_resume`, `_tx_thread_system_return` | `PoolDestroy`, `OsThreadCreateDynamic`, `OsThreadDynamicWaitAndTerminate`, `UartCloseFifo`, `CecCommonDo` +28 |
| `8003615c` | `_tx_thread_preemption_change` | 392 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_execute_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_thread_system_return` | `OsSysBoostPriority`, `OsSysRestorePriority`, `CecSrvThread`, `FpgaBmpWrite` |
| `800362e4` | `_tx_mutex_delete` | 404 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_mutex_created_count` +4 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_timer_deactivate`, `_tx_thread_resume`, `_tx_thread_system_return` | `LightLogUnint`, `UartCloseFifo`, `TlAbort`, `PathDestroy`, `StatisticsUninit` +20 |
| `80036478` | `_tx_event_flags_cleanup` | 424 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_timer_deactivate`, `_tx_thread_resume`, `_tx_thread_system_return` | via puntatore: `_tx_event_flags_get` |
| `80036620` | `_tx_queue_receive` | 1228 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_timer_activate`, `_tx_thread_suspend`, `_tx_thread_resume` +2 | `NotBlockingMain`, `ConfigImageLayer`, `IsrOsd`, `LayerQueuePop`, `LayerQueueRelease` +67 |
| `80036aec` | `_tx_isr_unregister` | 324 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control` | `DmaFastCopySequence`, `DmaUnregisterDmaLineClients`, `DmaUnregisterDmaBlockClients`, `DmaRestoreDmaLineClients`, `DmaRestoreDmaBlockClients` +21 |
| `80036c30` | `_tx_thread_create` | 664 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_created_ptr` +2 | `READ_HW_VER_C10`, `memset`, `_tx_thread_stack_build`, `_tx_thread_interrupt_control`, `_tx_thread_resume` +1 | `_tx_timer_initialize`, `OsThreadCreateEx`, `OsThreadCreateExSilent`, `OsThreadCreateStatic`, `OsThreadCreateDynamic` +4 |
| `80036ec8` | `_tx_mutex_cleanup` | 428 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_timer_deactivate`, `_tx_thread_resume`, `_tx_thread_system_return` | via puntatore: `_tx_mutex_get` |
| `80037074` | `_tx_mutex_priority_change` | 632 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_execute_ptr` +2 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_thread_resume` | `_tx_mutex_get`, `_tx_mutex_put` |
| `800372ec` | `_tx_thread_wait_abort` | 384 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_preempt_disable` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_thread_resume`, `_tx_thread_system_return`, `_tx_timer_deactivate` | `FilterDisconnect`, `FilterDestroy`, `DecompressorPrivateFilterDestroy` |
| `8003746c` | `_tx_timer_change` | 96 |  | `_tx_thread_interrupt_control` | `DcuConfig`, `TimerChangeMicro`, `UsbHostControlTransfer`, `GsiuSpecial2WD` |
| `800374cc` | `_tx_thread_shell_entry` | 200 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_current_ptr` +1 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_thread_suspend` | via puntatore: `_tx_thread_create` |
| `80037594` | `_tx_isr_resume` | 12 |  | — | `MotorConfig`, `SpWrite`, `SpRead`, `Z2cTransfer`, `VOPU_ServerRelease` +24 |
| `800375a0` | `_tx_thread_time_slice_change` | 264 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_current_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control` | `CopPrimaryBoot`, `FpgaBmpWrite` |
| `800376a8` | `_tx_timer_deactivate_api` | 392 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_timer_list_start` +2 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control` | `DcuConfig`, `TimerDeactivate`, `TimerDestroy`, `UsbHostOnControlTransferComplete`, `VibeOSStopTimer` +1 |
| `80037830` | `_tx_thread_suspend` | 732 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_preempt_disable` +3 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_thread_system_return` | `_tx_event_flags_get`, `_tx_timer_thread_entry`, `_tx_mutex_get`, `_tx_queue_front_send`, `_tx_thread_sleep` +6 |
| `80037b0c` | `_tx_thread_suspend_api` | 324 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_thread_suspend` | `LdcDfTranslatorCaller`, `LdcScaleDfCreator`, `StatisticsOpenCapture`, `BrowseIndexDoPip`, `BrowseMenuDoPip` +5 |
| `80037c50` | `OsSetChipFrequency` | 44 | Dati: `gulTimerQuantum`, `gulChipFreq` | — | `CguInit`, `MonitorCguConfigEnable` |
| `80037c7c` | `_tx_thread_delete` | 328 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control` | `OsThreadCreateEx`, `OsThreadCreateExSilent`, `OsThreadDynamicWaitAndTerminate`, `CopTerminateThread`, `Wait` +4 |
| `80037dc4` | `_tx_isr_mask` | 236 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control` | `AdcRead`, `SdioIsrFcu`, `SdioIsrSfcu`, `SdioExit`, `GpioGroupHandlerEnable` +32 |
| `80037eb0` | `OsWaitConditionGet` | 52 | Dati: `txWaitConditionEvent` | `_tx_event_flags_get` | — |
| `80037ee4` | `OsWaitConditionSet` | 20 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `txWaitConditionEvent` | `_tx_event_flags_set` | — |

## Os/Rtos/OsThread.c

15 funzioni, da `80037ef8` a `80039600`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80037ef8` | `OsThreadInit` | 656 | Testi: `Wait for Condition event`, `Threads Mutex`. Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `txWaitConditionEvent` +5 | `READ_HW_VER_C10`, `_tx_event_flags_create`, `_tx_mutex_create`, `PoolAllocEx`, `memset` | `tx_application_define` |
| `80038188` | `OsThreadLock` | 144 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `txGetThreadMutex` | `READ_HW_VER_C10`, `_tx_mutex_get` | `OsThreadCreateEx`, `OsThreadCreateExSilent`, `OsSysBoostPriority` |
| `80038218` | `OsThreadUnlock` | 140 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `txGetThreadMutex` | `READ_HW_VER_C10`, `_tx_mutex_put` | `OsThreadCreateEx`, `OsThreadCreateExSilent`, `OsSysRestorePriority` |
| `800382a4` | `OsThreadCreateEx` | 628 | Testi: `THR %s`, `No more threads available!!!`. Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `ulMaxThreadsNumber` +1 | `READ_HW_VER_C10`, `OsThreadLock`, `_tx_thread_create`, `OsThreadUnlock`, `Printf_B` +3 | `InitPreBootProc1`, `OsThreadCreateDynamic`, `AppBootStartSectionProc`, `AppStartHcePreBootProc`, `AppInitSensorSupportFB` +116 |
| `80038518` | `OsThreadCreateExSilent` | 560 | Testi: `Cannot create thread!!!`, `No more threads available!!!`. Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `ulMaxThreadsNumber` +1 | `READ_HW_VER_C10`, `OsThreadLock`, `_tx_thread_create`, `OsThreadUnlock`, `_tx_thread_delete` +2 | `Go`, `Go` |
| `80038748` | `OsThreadCreateStatic` | 452 | Testi: `THR2 - %s`, `Cannot create thread!!!` | `PoolCallocEx`, `PoolAllocEx`, `_tx_thread_create`, `Printf_B`, `PoolFreeEx` +1 | `DebugInit`, `OsSysCheckCreate`, `OsSysCheckRunCpuTest`, `InitPreBootProc2`, `HceProc` +6 |
| `8003890c` | `OsThreadDynamicLauncher` | 60 | Chiama tramite puntatore | `_tx_event_flags_set` | via puntatore: `OsThreadCreateDynamic` |
| `80038948` | `OsThreadCreateDynamic` | 668 | Testi: `Thread wait event`, `Cannot create thread!!!` | `PoolCallocEx`, `PoolAllocEx`, `_tx_event_flags_create`, `OsThreadCreateEx`, `_tx_thread_create` +4 | `StillMpeg4Start`, `BrowseMpeg4Start`, `PCThread::Create(unsigned long)`, `PtpUsbAgent`, `PtpMultiConfig` |
| `80038be4` | `OsThreadGetPc` | 100 |  | `_tx_thread_interrupt_control` | `OsDumpThreadTable` |
| `80038c48` | `OsThreadDumpThreadCallStack` | 352 | Testi: `%03d: 0x%X`. Dati: `__fb_section_3_end`, `_libc_data` | `_tx_thread_interrupt_control`, `fprintf`, `fwrite`, `fputc` | `OsDumpThreadTable` |
| `80038da8` | `OsThreadStackUsage` | 60 |  | — | `OsDumpThreadTable`, `MonitorDumpThreadXTable` |
| `80038de4` | `OsThreadDecodeState` | 552 | Testi: `Unknown state`, `own state`, `state` +24 | — | `OsDumpThreadTable`, `MonitorDumpThreadXTable` |
| `8003900c` | `OsDumpThreadTable` | 1516 | Testi: `*******************************`, `**********  Threads  **********`, `Current number of threads - %d` +15. Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_created_ptr` +4 | `READ_HW_VER_C10`, `fwrite`, `fprintf`, `OsThreadStackUsage`, `fputc` +7 | `OsSysDump`, `MonitorDumpThreadTable` |
| `800395f8` | `OsThreadSleepMS` | 8 | Breve; unica chiamata a `_tx_thread_sleep` | `_tx_thread_sleep` | `HceCitizenEvfSerial`, `HceDlcdInit`, `S_CheckBattLevel`, `InitPreBootProc1`, `HceAuoLcdInit_AUO` +477 |
| `80039600` | `OsThreadDynamicWaitAndTerminate` | 228 |  | `_tx_event_flags_get`, `OsThreadSleepMS`, `_tx_thread_terminate`, `PoolFreeEx`, `_tx_thread_delete` +1 | via puntatore: `OsThreadCreateDynamic` |

## Tra Os/Rtos/OsThread.c e Os/Rtos/OsSysCheck.c

11 funzioni, da `800396e4` a `80039b8c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800396e4` | `OsFindThreadId` | 272 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `txGetThreadMutex` +2 | `READ_HW_VER_C10`, `_tx_mutex_get`, `_tx_mutex_put` | `CopInit`, `CopPrimaryBoot` |
| `800397f4` | `OsGetCopThreadSp` | 104 | Dati: `_tx_thread_system_stack_ptr_Cop`, `txGetThreadMutex_Cop`, `sOsThreadTable_Cop` | `_tx_mutex_get`, `_tx_mutex_put` | `CopPrimaryBoot` |
| `8003985c` | `OsGetCpuThreadSp` | 104 | Dati: `_tx_thread_system_stack_ptr`, `txGetThreadMutex`, `sOsThreadTable` | `_tx_mutex_get`, `_tx_mutex_put` | `CopInit` |
| `800398c4` | `OsThreadResetCounters` | 352 | Testi: `Resetting counters for run_count and runtime...`, `Threads table is corrupted - aborting counter re…`. Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_libc_data` +3 | `READ_HW_VER_C10`, `fwrite`, `_tx_thread_interrupt_control` | `MonitorThreadResetCounters` |
| `80039a24` | `OsVersionSet` | 28 | Dati: `ulFwMajorVersion`, `ulFwMinorVersion`, `ulFwSplitVersion` | — | `AppInitVersion` |
| `80039a40` | `OsVersionPrint` | 88 | Testi: `Version: HW=0x%04X, FW=0x%04X.%04X.%04X`. Dati: `_libc_data`, `ulFwMinorVersion`, `ulFwSplitVersion` +1 | `READ_HW_VER_C10`, `fprintf` | `OsSysHaltEx`, `OsSysDump` |
| `80039a98` | `OsSysCheckNullHandlerInstall` | 72 |  | `CPU_FlushDCacheRegion` | `OsSysCheckCreate` |
| `80039ae0` | `OsSysCheckCreate` | 104 | Testi: `SysCheck`. Dati: `pfnCustomSysHaltHandler` | `OsSysCheckNullHandlerInstall`, `OsThreadCreateStatic` | `AppInitSysCheck` |
| `80039b48` | `OsSysCheckAccuracy` | 32 | Dati: `iSysCheckAccuracy` | — | `ApsAvAudioPlay`, `ApsAvAudioDecompress` |
| `80039b68` | `CpuLoadThread` | 36 | Dati: `ulCpuCounter` | — | via puntatore: `OsSysCheckRunCpuTest` |
| `80039b8c` | `CpuLoadTimer` | 684 | Testi: `!!! LOW CPU - %d.%02d (%d/%d) !!!`. Dati: `ulCpuHistoryIndex`, `ulCpuCounter`, `pulCpuHistory` +2 | `__udivdi3`, `fprintf` | via puntatore: `OsSysCheckRunCpuTest` |

## Os/Rtos/OsSysCheck.c

16 funzioni, da `80039e38` a `8003ba88`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80039e38` | `OsSysCheckRunCpuTest` | 232 | Testi: `CpuLoad`. Dati: `pulCpuHistory`, `ulCpuCounter`, `ulCpuHistoryIndex` | `PoolCallocEx`, `TimerCreate`, `OsThreadCreateStatic`, `TimerActivate` | `MonitorCpuLoad` |
| `80039f20` | `OsSysDumpCpuLoad` | 1060 | Testi: `CPU load statistics not available.`, `Start CPU load checker with 'cpu' monitor comman…`, `CPU load statistics (over last %d ms):` +2. Dati: `pulCpuHistory`, `_libc_data`, `ulCpuHistoryIndex` | `memset`, `fwrite`, `_tx_thread_interrupt_control`, `fprintf`, `__udivdi3` +1 | `OsSysDump`, `MonitorCpuLoad` |
| `8003a344` | `OsSysBoostPriority` | 196 | Dati: `uiSysPriority`, `uiSysPreempt`, `_libc_data` | `_tx_thread_identify`, `OsThreadLock`, `PoolInfoLock`, `_tx_thread_priority_change`, `_tx_thread_preemption_change` +4 | `PoolInfoFree`, `PoolInfoCheckOverflow`, `PoolHandleFlags`, `OsSysHaltEx`, `OsSysDump` +1 |
| `8003a408` | `OsSysRestorePriority` | 236 | Dati: `uiSysPriority`, `_libc_data`, `uiSysPreempt` | `fwrite`, `_tx_thread_identify`, `UartGetActivePort`, `UartSetUserId`, `_tx_thread_priority_change` +3 | `OsSysHaltEx`, `_tx_isr_handle_exception_dump` |
| `8003a4f4` | `OsSysHaltEx` | 496 | Testi: `!!!SYSTEM HALT!!!`, `File name -`, `Line num -` +1. Dati: `bSysHaltPrinted.1`, `pfnCustomSysHaltHandler`, `_libc_data` | `OsSysRestorePriority`, `OsSysBoostPriority`, `_tx_thread_interrupt_control`, `fwrite`, `fprintf` +5 | `HceGetResourceLocation`, `AdcCreateInterProcessorMutex`, `Free`, `Get`, `PoolInfoFree` +602 |
| `8003a6e4` | `OsSysDumpThreadsList` | 364 | Testi: `%-15s`, `(0x%08X)`, `Invalid entry %p, bailing out.`. Dati: `_libc_data` | `fprintf`, `fputc` | `OsSysDumpQueueTable`, `OsSysDumpEventTable`, `OsSysDumpMutexTable`, `OsSysDumpSemaphoreTable` |
| `8003a850` | `OsSysDumpQueueTable` | 720 | Testi: `Queue Name         Current   Total   Suspende…`, `Capacity Capacity  Threads…`, `-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=…` +7. Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_queue_created_ptr` +1 | `READ_HW_VER_C10`, `fwrite`, `fprintf`, `fputc`, `OsSysDumpThreadsList` | `OsSysDump`, `MonitorDumpQueueTable` |
| `8003ab20` | `OsSysDumpEventTable` | 568 | Testi: `Event Name              Current   Suspended Thre…`, `-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=…`, `%-20.20s` +3. Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_event_flags_created_ptr` +1 | `READ_HW_VER_C10`, `fwrite`, `fprintf`, `fputc`, `OsSysDumpThreadsList` | `OsSysDump`, `MonitorDumpEventTable` |
| `8003ad58` | `OsSysDumpMutexTable` | 624 | Testi: `Mutex Name          Own Count   Owner Thread`, `-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=`, `%-20.20s` +3. Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_mutex_created_ptr` +1 | `READ_HW_VER_C10`, `fwrite`, `fprintf`, `fputc`, `OsSysDumpThreadsList` | `OsSysDump`, `MonitorDumpSemaphoreMutexTable` |
| `8003afc8` | `OsSysDumpSemaphoreTable` | 568 | Testi: `Semaphore Name        Count Suspended`, `-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-`, `%-20.20s` +3. Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_semaphore_created_ptr` +1 | `READ_HW_VER_C10`, `fwrite`, `fprintf`, `fputc`, `OsSysDumpThreadsList` | `OsSysDump`, `MonitorDumpSemaphoreMutexTable` |
| `8003b200` | `OsSysDumpIsrTable` | 896 | Testi: `INT-ID Grp Msk  ISR Func  State Prio  Num.Run In…`, `-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=…`. Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_libc_data` +1 | `READ_HW_VER_C10`, `fwrite`, `fputc`, `fprintf` | `OsSysDump`, `MonitorDumpIsrTable` |
| `8003b580` | `OsSysDump` | 544 | Dati: `ulAttemptedDumps` | `OsSysBoostPriority`, `OsVersionPrint`, `OsSysDumpIsrTable`, `OsSysDumpSemaphoreTable`, `OsSysDumpMutexTable` +10 | `PoolInfoFree`, `PoolHandleFlags`, `PoolHook`, `OsThreadCreateEx`, `OsThreadCreateExSilent` +6 |
| `8003b7a0` | `OsSysCheckMemoryOverflow` | 212 | Testi: `Memory overflow check start: %d`, `Allocated memory was overflowed`, `Memory overflow check end: %d`. Dati: `_libc_data`, `bSysCheckPrinted` | `fprintf`, `PoolInfoCheckOverflow`, `OsSysHaltEx`, `OsSysDump` | `OsSysCheck` |
| `8003b874` | `OsSysCheckThreadStack` | 436 | Testi: `Stack overflow check start: %d`, `Stack overflow check end: %d`, `Stack overflow for thread %s`. Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_libc_data` +2 | `READ_HW_VER_C10`, `fprintf`, `_tx_thread_interrupt_control`, `sprintf`, `OsSysHaltEx` +1 | `OsSysCheck` |
| `8003ba28` | `OsSysCheck` | 96 | Dati: `iSysCheckAccuracy` | `OsThreadSleepMS`, `OsSysCheckThreadStack`, `OsSysCheckMemoryOverflow` | via puntatore: `OsSysCheckCreate` |
| `8003ba88` | `OsSysCheckNullHandler` | 260 | Testi: `Access to NULL address - data read/write or code…`, `NULL!!!!!!!`, `ss to NULL address - data read/write or code exe…` +7 | `_tx_thread_interrupt_control`, `Printf_FB`, `DebugGetPrintCapability`, `OsSysDump`, `OsSysHaltEx` | via puntatore: `OsSysCheckNullHandlerInstall` |

## Tra Os/Rtos/OsSysCheck.c e Os/Rtos/Tx/tx\_isrhi.c

13 funzioni, da `8003bb8c` a `8003ce18`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8003bb8c` | `_tx_queue_send` | 1148 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `cpu_addr_irq` +1 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_timer_activate`, `_tx_thread_suspend`, `_tx_thread_resume` +2 | `Printf_NB`, `ConfigImageLayer`, `IsrHandleFirstLayerBuffer`, `IsrHandleSecondLayerBuffer`, `IsrOsd` +73 |
| `8003c008` | `_tx_semaphore_cleanup` | 428 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_timer_deactivate`, `_tx_thread_resume`, `_tx_thread_system_return` | via puntatore: `_tx_semaphore_get` |
| `8003c1b4` | `_tx_timer_deactivate` | 148 |  | `_tx_thread_interrupt_control` | `_tx_mutex_put`, `_tx_semaphore_delete`, `_tx_queue_front_send`, `_tx_queue_cleanup`, `_tx_queue_delete` +13 |
| `8003c248` | `_tx_event_flags_set` | 1080 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_thread_resume`, `_tx_thread_system_return`, `_tx_timer_deactivate` | `S_SetFastBootEvent`, `SensorSetEvent`, `IsrAdc`, `PoolFreePagesEx`, `PoolFreeEx` +255 |
| `8003c680` | `_tx_queue_flush` | 376 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_preempt_disable` +2 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_timer_deactivate`, `_tx_thread_resume`, `_tx_thread_system_return` | `LayerQueueFlush`, `StatisticsQueueFlush` |
| `8003c7f8` | `_tx_initialize_kernel_enter` | 184 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_system_state` +1 | `READ_HW_VER_C10`, `_tx_initialize_low_level`, `_tx_initialize_high_level`, `tx_application_define`, `_tx_thread_schedule` | `main` |
| `8003c8b0` | `_tx_initialize_kernel_setup` | 172 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_system_state` | `READ_HW_VER_C10`, `_tx_initialize_low_level`, `_tx_initialize_high_level` | — |
| `8003c95c` | `_tx_isr_initialize` | 208 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10` | `_tx_initialize_high_level` |
| `8003ca2c` | `_tx_isr_unmask` | 232 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control` | `AdcInit`, `AdcRead`, `DcuMemoryProtectionEnable`, `DmaInit`, `FcuInit` +46 |
| `8003cb14` | `_tx_is_in_isr_handling` | 140 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `ulInIsrHandling` | `READ_HW_VER_C10` | `Printf_B`, `Printf_NB` |
| `8003cba0` | `_tx_isr_handle_list` | 300 | Dati: `ulIsrIdFindStartCpu`, `ulIsrIdFindStartCop` | `_tx_counter_get`, `READ_HW_VER_C10` | `_tx_isr_trigger`, `_tx_isr_handle_interrupt` |
| `8003cccc` | `_tx_isr_trigger` | 332 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `ulIsrIdFindStartCpu` +1 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_counter_get`, `_tx_isr_handle_list` | — |
| `8003ce18` | `_tx_isr_dummy_trigger` | 588 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `ulIsrIdFindStartCpu` +2 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_counter_get` | — |

## Os/Rtos/Tx/tx\_isrhi.c

4 funzioni, da `8003d064` a `8003d964`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8003d064` | `_tx_isr_handle_interrupt` | 1512 | Testi: `tx_isr_handle_interrupt: cause_reg = 0x%08X , gr…`, `Invalid interrupt group number!`. Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `ulIsrIdFindStartCpu` +5 | `READ_HW_VER_C10`, `_tx_counter_get`, `_tx_isr_handle_list`, `fprintf`, `OsSysHaltEx` | `_tx_not_interrupt_5` |
| `8003d64c` | `_tx_isr_handle_exception_dump_fb` | 168 | Testi: `FB:Exception detected at address`, `Bad virtual address`, `Cause Register:` +2 | `Printf_FB` | `_tx_isr_handle_exception` |
| `8003d6f4` | `_tx_isr_handle_exception_dump` | 624 | Testi: `COP`, `CPU`, `Exception detected at address 0x%08X on %s (0x…` +8. Dati: `_libc_data` | `OsSysBoostPriority`, `READ_HW_VER_C10`, `fprintf`, `OsSysDump`, `OsSysRestorePriority` +3 | `_tx_isr_handle_exception` |
| `8003d964` | `_tx_isr_handle_exception` | 212 | Testi: `Exception detected!!!`. Dati: `bExceptionPrinted.0`, `g_exception_code`, `g_cause_reg` +3 | `DebugGetPrintCapability`, `_tx_isr_handle_exception_dump_fb`, `_tx_isr_handle_exception_dump` | `_tx_error_exceptions` |

## Tra Os/Rtos/Tx/tx\_isrhi.c e Os/Rtos/Tx/gdb-stub.c

22 funzioni, da `8003da38` a `8003ee3c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8003da38` | `_tx_timer_create` | 384 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_timer_created_ptr` +1 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_timer_activate` | `DcuInit`, `TimerCreateMicro`, `UsbHostPipeOpen`, `VibeOSStartTimer`, `GsiuSpecial2WD` |
| `8003dbb8` | `_tx_isr_register` | 452 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_isr_unregister` | `AdcInit`, `CopAdcInit`, `DcuMemoryProtectionEnable`, `DmaFastCopySequence`, `DmaRestoreDmaLineClients` +49 |
| `8003dd7c` | `_tx_isr_get_status` | 184 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control` | `CustomIsrStop`, `SensorIppUpdateSubmit` |
| `8003de34` | `_tx_isr_dummy_register` | 16 | Breve; unica chiamata a `_tx_isr_register` | `_tx_isr_register` | — |
| `8003de44` | `_tx_thread_initialize` | 256 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_highest_priority` +9 | `READ_HW_VER_C10`, `memset` | `_tx_initialize_high_level` |
| `8003df44` | `_tx_thread_resume` | 464 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_preempt_disable` +3 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control` | `_tx_mutex_put`, `_tx_thread_resume_api`, `_tx_semaphore_delete`, `_tx_queue_front_send`, `_tx_thread_priority_change` +16 |
| `8003e114` | `_tx_semaphore_info_get` | 192 |  | `_tx_thread_interrupt_control` | `DisplaySwitchLockPending`, `SensorStatisticsCheckDisabled` |
| `8003e1d4` | `_tx_timer_delete` | 344 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_timer_created_count` +1 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_timer_deactivate` | `TimerDestroy`, `UsbHostPipeClose`, `GsiuSpecial2WD` |
| `8003e32c` | `_tx_semaphore_get` | 408 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_timer_activate`, `_tx_thread_suspend` | `MDIC_Serial_Write`, `PrepareCopRequest`, `PrepareCopRequestParam`, `DisplaySwitchLock`, `_fx_media_abort` +59 |
| `8003e4c4` | `_tx_thread_identify` | 140 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_current_ptr` | `READ_HW_VER_C10` | `PoolInfoFree`, `PoolHandleFlags`, `PoolCallocPagesEx`, `PoolAllocPagesEx`, `PoolHook` +45 |
| `8003e550` | `_tx_initialize_high_level` | 740 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_semaphore_created_count` +11 | `_tx_thread_initialize`, `_tx_timer_initialize`, `READ_HW_VER_C10`, `_tx_isr_initialize` | `_tx_initialize_kernel_enter`, `_tx_initialize_kernel_setup` |
| `8003e834` | `_tx_queue_info_get` | 220 |  | `_tx_thread_interrupt_control` | `PrintFlush`, `StatisticsQueueLocalClear`, `StatisticsCheckQueue`, `SensorGetQFullnes`, `SensorGetOutQFullness` +10 |
| `8003e910` | `_tx_semaphore_put` | 376 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_thread_preempt_disable` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_thread_resume`, `_tx_timer_deactivate`, `_tx_thread_system_return` | `LCD_Backlight_Duty_Set`, `MDIC_Serial_Write`, `CopEnd`, `DisplaySwitchLock`, `_fx_media_abort` +61 |
| `8003ea88` | `_tx_time_set` | 164 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_timer_system_clock` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control` | `OIS_CaptureEnd`, `OIS_Booting_PWMHandler`, `HCE_TestConstructor`, `CaptureConstructor`, `AviCaptureConstructor` |
| `8003eb2c` | `hex` | 64 |  | — | `hexToInt`, `handle_exception` |
| `8003eb6c` | `putDebugChar` | 44 | Breve; unica chiamata a `UartWritePollingFifo` | `UartWritePollingFifo` | `putpacket`, `set_debug_traps`, `handle_exception` |
| `8003eb98` | `getDebugChar` | 40 | Breve; unica chiamata a `UartReadPollingFifo` | `UartReadPollingFifo` | `putpacket`, `set_debug_traps`, `handle_exception` |
| `8003ebc0` | `putpacket` | 196 | Dati: `hexchars` | `putDebugChar`, `getDebugChar` | `set_debug_traps`, `handle_exception`, `GdbPrint` |
| `8003ec84` | `mem2hex` | 92 | Dati: `hexchars` | — | `handle_exception`, `GdbPrint` |
| `8003ece0` | `set_debug_traps` | 200 |  | `putDebugChar`, `getDebugChar`, `putpacket` | — |
| `8003eda8` | `hexToInt` | 148 |  | `hex` | `handle_exception` |
| `8003ee3c` | `set_async_breakpoint` | 56 | Dati: `async_bp` | `CPU_InvalidateICache`, `CPU_FlushDCache` | — |

## Os/Rtos/Tx/gdb-stub.c

1 funzioni, da `8003ee74` a `8003ee74`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8003ee74` | `handle_exception` | 2088 | Testi: `E03`, `E02`. Dati: `input_buffer`, `output_buffer`, `step_bp` +4 | `mem2hex`, `putpacket`, `getDebugChar`, `PoolAllocEx`, `hexToInt` +5 | — |

## Tra Os/Rtos/Tx/gdb-stub.c e Os/Sp/Sp.c

50 funzioni, da `8003f69c` a `80045948`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8003f69c` | `breakpoint` | 88 | Dati: `breakpoint_was_set` | `UartGetActivePort`, `UartGetUserId`, `UartSetUserId` | — |
| `8003f6f4` | `adel` | 16 |  | — | — |
| `8003f704` | `GdbPrint` | 176 |  | `mem2hex`, `putpacket` | `BlockingPrint`, `printf_gdb` |
| `8003f7b4` | `printf_gdb` | 64 |  | `vsprintf`, `GdbPrint` | — |
| `8003f7f4` | `_tx_semaphore_create` | 324 | Dati: `_tx_thread_system_stack_ptr_Cop`, `_tx_thread_system_stack_ptr`, `_tx_semaphore_created_ptr` +1 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control` | `LCD_Backlight_Duty_Set`, `MDIC_Serial_Write`, `CopPrimaryBoot`, `DisplayInit`, `_fx_media_driver_init` +12 |
| `8003f938` | `_tx_thread_stack_build` | 68 |  | — | `_tx_thread_create` |
| `8003f9f4` | `DoNotResetRegValuesOnStack` | 8 |  | — | — |
| `8003f9fc` | `_tx_thread_context_restore` | 56 | Dati: `_tx_thread_system_stack_ptr_Cop` | `Done1` | `_tx_increment_compare`, `_tx_not_interrupt_5`, `_tx_error_exceptions` |
| `8003fa3c` | `Done1` | 144 |  | — | `_tx_thread_context_restore` |
| `8003facc` | `_tx_thread_not_nested_restore` | 36 | Dati: `_tx_thread_system_stack_ptr_Cop` | — | — |
| `8003fb24` | `_tx_thread_no_preempt_restore` | 128 |  | — | — |
| `8003fba4` | `_tx_thread_preempt_restore` | 80 | Dati: `_tx_thread_system_stack_ptr_Cop` | — | — |
| `8003fc18` | `_tx_thread_dont_save_ts` | 16 | Breve; unica chiamata a `_tx_thread_schedule` | `_tx_thread_schedule` | — |
| `8003fc28` | `_tx_thread_idle_system_restore` | 16 | Breve; unica chiamata a `_tx_thread_schedule` | `_tx_thread_schedule` | — |
| `8003fc38` | `_tx_counter_get` | 16 |  | — | `DcuConfig`, `DcuInit`, `Random`, `TimingStart`, `TimingMark` +98 |
| `8003fc48` | `tx_counter_reset_comparator` | 36 | Dati: `gulTimerQuantum` | — | `ScratchpadModeThread` |
| `8003fc6c` | `_tx_compare_get` | 16 |  | — | — |
| `8003fc7c` | `_tx_thread_context_save` | 48 | Dati: `_tx_thread_system_stack_ptr_Cop` | `Done1` | — |
| `8003fcb4` | `Done1` | 124 | Chiama tramite puntatore | — | `_tx_thread_context_save` |
| `8003fd30` | `_tx_thread_not_nested_save` | 160 | Chiama tramite puntatore | — | — |
| `8003fdd0` | `_tx_thread_idle_system_save` | 8 | Chiama tramite puntatore | — | — |
| `8003fdd8` | `_tx_thread_interrupt_control` | 40 |  | — | `SensorSetCclkout`, `AdcInit`, `CopAdcInit`, `AdcUnitEnable`, `AdcSetDelay` +244 |
| `8003fe00` | `_tx_thread_system_return` | 124 | Dati: `_tx_thread_system_stack_ptr_Cop` | `Done1` | `_tx_thread_relinquish`, `_tx_mutex_put`, `_tx_thread_resume_api`, `_tx_semaphore_delete`, `_tx_queue_front_send` +17 |
| `8003fe84` | `Done1` | 76 | Dati: `_tx_thread_system_stack_ptr_Cop` | — | `_tx_thread_system_return` |
| `8003fee4` | `_tx_thread_dont_reset_ts` | 8 | Chiama tramite puntatore | — | — |
| `8003feec` | `_tx_timer_interrupt` | 36 | Dati: `_tx_thread_system_stack_ptr_Cop` | `Done1` | — |
| `8003ff18` | `Done1` | 84 | Dati: `_tx_thread_system_stack_ptr_Cop` | — | `_tx_timer_interrupt` |
| `8003ff80` | `_tx_timer_no_time_slice` | 36 | Dati: `_tx_thread_system_stack_ptr_Cop` | — | — |
| `8003ffd4` | `_tx_timer_no_timer` | 36 | Dati: `_tx_thread_system_stack_ptr_Cop` | `Done4` | — |
| `80040000` | `Done4` | 56 | Dati: `_tx_thread_system_stack_ptr_Cop` | — | `_tx_timer_no_timer` |
| `80040050` | `_tx_timer_done` = `_tx_timer_skip_wrap` | 64 | Dati: `_tx_thread_system_stack_ptr_Cop` | — | — |
| `800400c0` | `_tx_timer_dont_activate` | 72 | Dati: `_tx_thread_system_stack_ptr_Cop` | `_tx_thread_time_slice` | — |
| `80040130` | `_tx_timer_nothing_expired` | 8 | Vuota: non fa nulla | — | — |
| `80040138` | `_tx_initialize_low_level` | 44 | Dati: `_tx_thread_system_stack_ptr_Cop`, `__ghsbegin_free_mem_Cop` | `Done1` | `_tx_initialize_kernel_enter`, `_tx_initialize_kernel_setup` |
| `80040174` | `Done1` | 68 | Dati: `gulTimerQuantum` | — | `_tx_initialize_low_level` |
| `800401b8` | `_tx_thread_schedule` | 60 | Dati: `_tx_thread_system_stack_ptr_Cop` | — | `_tx_initialize_kernel_enter`, `_tx_thread_dont_save_ts`, `_tx_thread_idle_system_restore` |
| `80040218` | `_tx_thread_ready` | 40 | Dati: `_tx_thread_system_stack_ptr_Cop` | `Done2` | — |
| `80040248` | `Done2` | 72 | Dati: `_tx_thread_system_stack_ptr_Cop` | `Done3` | `_tx_thread_ready` |
| `80040298` | `Done3` | 180 |  | — | `Done2` |
| `8004034c` | `_tx_thread_synch_return` | 104 |  | — | — |
| `800452a0` | `SpSend` | 592 | Testi: `0x%04x`. Dati: `sSerialPorts`, `pcPorts` | `CguUnitSetEnabled`, `_tx_thread_interrupt_control`, `TimingMarkF` | `IsrTgSend`, `IsrAgcSend`, `IsrLcdSend`, `IsrMotorSend`, `SpSendImmediate` |
| `800454f0` | `IsrTgSend` | 88 | Dati: `sSerialPorts` | `SpSend`, `_tx_isr_suspend`, `_tx_event_flags_set` | via puntatore: `SpInit` |
| `80045548` | `IsrAgcSend` | 92 | Dati: `sSerialPorts` | `SpSend`, `_tx_isr_suspend`, `_tx_event_flags_set` | via puntatore: `SpInit` |
| `800455a4` | `IsrLcdSend` | 92 | Dati: `sSerialPorts` | `SpSend`, `_tx_isr_suspend`, `_tx_event_flags_set` | via puntatore: `SpInit` |
| `80045600` | `IsrMotorSend` | 92 | Dati: `sSerialPorts` | `SpSend`, `_tx_isr_suspend`, `_tx_event_flags_set` | via puntatore: `SpInit` |
| `8004565c` | `SpReceive` | 476 | Dati: `sSerialPorts`, `pcPorts` | `CguUnitSetEnabled`, `_tx_thread_interrupt_control`, `sprintf`, `strlen`, `TimingMarkF` | `IsrAgcReceive`, `IsrTgReceive`, `IsrLcdReceive`, `IsrMotorReceive`, `SpReceiveImmediate` |
| `80045838` | `IsrAgcReceive` | 92 | Dati: `sSerialPorts` | `SpReceive`, `_tx_isr_suspend`, `_tx_event_flags_set` | via puntatore: `SpInit` |
| `80045894` | `IsrTgReceive` | 88 | Dati: `sSerialPorts` | `SpReceive`, `_tx_isr_suspend`, `_tx_event_flags_set` | via puntatore: `SpInit` |
| `800458ec` | `IsrLcdReceive` | 92 | Dati: `sSerialPorts` | `SpReceive`, `_tx_isr_suspend`, `_tx_event_flags_set` | via puntatore: `SpInit` |
| `80045948` | `IsrMotorReceive` | 92 | Dati: `sSerialPorts` | `SpReceive`, `_tx_isr_suspend`, `_tx_event_flags_set` | via puntatore: `SpInit` |

## Os/Sp/Sp.c

2 funzioni, da `800459a4` a `80045b28`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800459a4` | `SpInit` | 388 | Dati: `sSerialPorts`, `PoolAllocEx` | `PoolAllocEx` | `SdiPreInit`, `StillOnSetCcd` |
| `80045b28` | `SpOpen` | 1120 | Testi: `SPs`, `SP Frequency not supported`. Dati: `sSerialPorts`, `gulChipFreq` | `GpioGroupSelect`, `PoolAllocEx`, `_tx_mutex_create`, `_tx_isr_register`, `_tx_isr_unmask` +2 | `SdiPreInit`, `LensInit` |

## Tra Os/Sp/Sp.c e Os/Uart/UartFifo.c

14 funzioni, da `80045f88` a `80046838`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80045f88` | `SpWrite` | 456 | Dati: `sSerialPorts`, `iWriteRegPrint` | `_tx_mutex_get`, `_tx_isr_suspend`, `_tx_event_flags_set`, `_tx_isr_resume`, `_tx_mutex_put` | `TG_ProgrammableAreaData_12M_15`, `TG_ProgrammableAreaData_12M_14`, `TG_ProgrammableAreaData_12M_13`, `TG_ProgrammableAreaData_12M_12`, `TG_ProgrammableAreaData_12M_11` +36 |
| `80046150` | `SpSendImmediate` | 148 | Dati: `sSerialPorts` | `_tx_mutex_get`, `_tx_isr_suspend`, `SpSend`, `_tx_mutex_put` | `TG_ProgrammableAreaData_12M_15`, `TG_ProgrammableAreaData_12M_14`, `TG_ProgrammableAreaData_12M_13`, `TG_ProgrammableAreaData_12M_12`, `TG_ProgrammableAreaData_12M_11` +31 |
| `800461e4` | `SpRead` | 192 | Dati: `sSerialPorts` | `_tx_mutex_get`, `_tx_isr_suspend`, `_tx_isr_resume`, `_tx_mutex_put` | — |
| `800462a4` | `SpReceiveImmediate` | 160 | Dati: `sSerialPorts` | `_tx_mutex_get`, `_tx_isr_suspend`, `SpReceive`, `_tx_mutex_put` | — |
| `80046344` | `SpLogging` | 12 | Imposta `bSpLog` | — | `MonitorTimeCheck` |
| `80046350` | `SpSetAttribute` | 548 | Dati: `sSerialPorts`, `gulChipFreq` | — | — |
| `8004658c` | `UartSetDebugOn` | 12 | Imposta `blDebugOn` | — | `AppSetParamLong` |
| `80046598` | `IsUartOpened` | 40 | Dati: `sUartPorts` | — | `DebugInit`, `UartGetPortIdByUserId`, `AppUartLibOpen`, `UartAgent` |
| `800465c0` | `UartGetUserId` | 40 | Dati: `sUartPorts` | — | `read`, `write`, `BlockingPrint`, `breakpoint`, `MonitorCommandGet` +3 |
| `800465e8` | `UartSetUserId` | 288 | Dati: `sUartPorts`, `uiUartInterrupt`, `evUart` +1 | `_tx_isr_mask`, `_tx_event_flags_set`, `_tx_isr_unmask` | `OsSysBoostPriority`, `OsSysRestorePriority`, `breakpoint`, `AppUartLibOpen` |
| `80046708` | `UartUpdateSystemFrequency` | 136 | Dati: `sUartPorts`, `ulUartOffset` | — | `MonitorCguConfigEnable` |
| `80046790` | `UartGetPortIdByUserId` | 136 | Dati: `sUartPorts` | `IsUartOpened` | `UartReadFifo`, `UartWriteFifo`, `UartReadPollingFifo`, `UartWritePollingFifo`, `UartIsWriteFifoEmptyFifo` +1 |
| `80046818` | `UartGetActivePort` | 32 | Breve; unica chiamata a `HceGetMonitorType` | `HceGetMonitorType` | `OsSysBoostPriority`, `OsSysRestorePriority`, `breakpoint`, `OpenUartPort`, `MonitorCguConfigEnable` +3 |
| `80046838` | `UartInitFifo` | 116 | Dati: `sUartPorts` | `memset`, `GpioGroupSelect` | `AppInitUart` |

## Os/Uart/UartFifo.c

2 funzioni, da `800468ac` a `80046bcc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800468ac` | `UartOpenFifo` | 800 | Testi: `UartWriteInfo`, `UartReadInfo`. Dati: `sUartPorts`, `ulUartOffset`, `gulChipFreq` +7 | `PoolAllocEx`, `_tx_event_flags_create`, `_tx_isr_register`, `_tx_isr_unmask`, `_tx_mutex_create` | `DebugInit`, `OpenUartPort`, `AppUartLibOpen`, `UartAgent` |
| `80046bcc` | `UartCloseFifo` | 228 | Dati: `sUartPorts`, `evUart`, `isrUart` +3 | `PoolFreeEx`, `_tx_event_flags_delete`, `_tx_isr_unregister`, `_tx_isr_mask`, `_tx_mutex_delete` | `AppUartLibOpen`, `AppUartLibClose`, `UartAgent` |

## Tra Os/Uart/UartFifo.c e Zcam/Zboot/Boot.c

12 funzioni, da `80046cb0` a `800476c4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80046cb0` | `UartReadFifo` | 780 | Dati: `sUartPorts`, `txUartReadInfoMutex`, `uiUartInterrupt` +2 | `UartGetPortIdByUserId`, `_tx_mutex_get`, `_tx_mutex_put`, `_tx_isr_mask`, `memcpy` +3 | `read`, `AppUartReadBkGnd`, `UartClientCommand`, `UartClientWrite`, `UartClientRead` |
| `80046fbc` | `UartWriteBlockFifo` | 208 | Dati: `sUartPorts`, `ulUartOffset`, `evUart` | `_tx_event_flags_set` | `UartWriteFifo`, `IsrUartFifo` |
| `8004708c` | `UartWriteFifo` | 476 | Dati: `txUartWriteInfoMutex`, `sUartPorts`, `uiUartInterrupt` +1 | `UartGetPortIdByUserId`, `_tx_mutex_get`, `_tx_mutex_put`, `_tx_isr_mask`, `UartWriteBlockFifo` +3 | `BlockingPrint`, `AppUartWriteBkGnd`, `UartClientCommand`, `UartClientWrite`, `UartClientRead` |
| `80047268` | `UartCancelTransferFifo` | 8 | Restituisce sempre 1 | — | — |
| `80047270` | `UartReadPollingFifo` | 228 | Dati: `sUartPorts`, `ulUartOffset` | `UartGetPortIdByUserId`, `_tx_thread_interrupt_control` | `getDebugChar` |
| `80047354` | `UartWritePollingFifo` | 228 | Dati: `sUartPorts`, `ulUartOffset` | `UartGetPortIdByUserId`, `_tx_thread_interrupt_control` | `write`, `Printf_FB`, `putDebugChar` |
| `80047438` | `IsrUartFifo` | 384 | Dati: `ulUartOffset`, `sUartPorts`, `evUart` | `UartWriteBlockFifo`, `_tx_event_flags_set` | `IsrUartFifoPort1`, `IsrUartFifoPort2` |
| `800475b8` | `IsrUartFifoPort1` | 8 | Breve; unica chiamata a `IsrUartFifo` | `IsrUartFifo` | in tabella: `uiIsrUart` |
| `800475c0` | `IsrUartFifoPort2` | 8 | Breve; unica chiamata a `IsrUartFifo` | `IsrUartFifo` | in tabella: `uiIsrUart` |
| `800475c8` | `UartIsWriteFifoEmptyFifo` | 72 | Dati: `ulUartOffset` | `UartGetPortIdByUserId` | via puntatore: `AppUartWriteBkGnd` |
| `80047610` | `UartGetByteTransferTimeFifo` | 168 | Dati: `sUartPorts` | `UartGetPortIdByUserId` | `AppUartWriteBkGnd` |
| `800476c4` | `AppFastBootWaitEventRequest` | 32 |  | — | `AppMediaSynch` |

## Os/Z2c/Z2cHW.c

2 funzioni, da `80053704` a `800537b0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80053704` | `Z2cOpen` | 172 | Dati: `gulChipFreq`, `uiZ2cHalfPulseWidth` | `PoolAllocEx` | `AppConfigI2CAccess` |
| `800537b0` | `Z2cClose` | 72 | Dati: `hZ2cActive` | `PoolFreeEx` | — |

## Bus seriale Z2C

22 funzioni, da `800537f8` a `80054dc4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800537f8` | `Z2cTransfer` | 512 | Dati: `txZ2cMutex`, `hZ2cActive`, `evZ2c` | `_tx_mutex_get`, `CguUnitSetEnabled`, `_tx_isr_resume`, `_tx_event_flags_get`, `_tx_mutex_put` | `Z2cRead`, `Z2cWrite`, `Z2cReadByte`, `Z2cWriteByte` |
| `800539f8` | `Z2cRead` | 72 | Dati: `isrZ2cRead` | `Z2cTransfer` | `AppGetI2c`, `AppReadI2cBurst` |
| `80053a40` | `Z2cWrite` | 76 | Dati: `isrZ2cWrite` | `Z2cTransfer` | `AppSendI2c`, `AppWriteI2cBurst` |
| `80053a8c` | `Z2cReadByte` | 92 | Dati: `isrZ2cRead` | `Z2cTransfer` | — |
| `80053ae8` | `Z2cWriteByte` | 96 | Dati: `isrZ2cWrite` | `Z2cTransfer` | — |
| `80053b48` | `Z2cWaitCommEvent` | 68 | Dati: `evZ2c`, `txZ2cMutex` | `_tx_event_flags_get`, `_tx_mutex_put` | — |
| `80053b8c` | `Z2cConfig` | 140 | Dati: `hZ2cActive`, `gulChipFreq`, `uiZ2cHalfPulseWidth` | — | `AppConfigI2CAccess` |
| `80053c18` | `Z2cNop` | 60 |  | — | `Z2cSwWait`, `Z2cSwStart`, `Z2cSwStop`, `GiveAck`, `GiveNack` +2 |
| `80053c54` | `Z2cCtxSwitch` | 8 | Breve; unica chiamata a `_tx_thread_relinquish` | `_tx_thread_relinquish` | `GetByte`, `PutByte` |
| `80053c5c` | `Z2cSwWait` | 156 | Dati: `ulZ2cWaitCyclesTimeOut`, `uiZ2cSwPullupCircuitDelay`, `uiZ2cHalfPulseWidth` +1 | `Z2cNop`, `GpioGroupGet` | `GetDataBits`, `PutByte` |
| `80053cf8` | `Z2cSwStart` | 444 | Dati: `uiZ2cHalfPulseWidth`, `uiZ2cSwClkAdjustment`, `gulChipFreq` +1 | `GpioGroupConfig`, `Z2cNop`, `GpioGroupGet`, `GpioGroupSet` | `PutByte` |
| `80053eb4` | `Z2cSwStop` | 424 | Dati: `gulChipFreq`, `uiZ2cSwPullupCircuitDelay` | `GpioGroupSet`, `GpioGroupConfig`, `Z2cNop`, `GpioGroupGet` | `PutByte`, `Z2cWriteSW`, `Z2cReadSW` |
| `8005405c` | `GiveAck` | 380 | Dati: `gulChipFreq`, `uiZ2cHalfPulseWidth`, `uiZ2cSwClkAdjustment` | `GpioGroupSet`, `GpioGroupConfig`, `Z2cNop`, `GpioGroupGet` | `GetByte` |
| `800541d8` | `GiveNack` | 348 | Dati: `gulChipFreq`, `uiZ2cHalfPulseWidth`, `uiZ2cSwClkAdjustment` | `GpioGroupConfig`, `Z2cNop`, `GpioGroupGet`, `GpioGroupSet` | `GetByte` |
| `80054334` | `GetDataBits` | 468 | Dati: `ulZ2cWaitCyclesTimeOut`, `uiZ2cSwClkAdjustment`, `uiZ2cHalfPulseWidth` +2 | `Z2cNop`, `GpioGroupConfig`, `GpioGroupGet`, `Z2cSwWait`, `GpioGroupSet` | `GetByte` |
| `80054508` | `GetByte` | 192 |  | `_tx_thread_interrupt_control`, `GetDataBits`, `GiveAck`, `Z2cCtxSwitch`, `GiveNack` | `Z2cSwReadData` |
| `800545c8` | `PutByte` | 1176 | Dati: `ulZ2cWaitCyclesTimeOut`, `uiZ2cHalfPulseWidth`, `uiZ2cSwClkAdjustment` +3 | `_tx_thread_interrupt_control`, `GpioGroupConfig`, `Z2cNop`, `GpioGroupGet`, `Z2cSwWait` +4 | `SendDeviceId`, `SendAddress`, `Z2cWriteSW` |
| `80054a60` | `SendDeviceId` | 248 |  | `PutByte` | `Z2cWriteSW`, `Z2cReadSW` |
| `80054b58` | `SendAddress` | 164 |  | `PutByte` | `Z2cWriteSW`, `Z2cReadSW` |
| `80054bfc` | `Z2cWriteSW` | 376 |  | `SendDeviceId`, `PutByte`, `Z2cSwStop`, `SendAddress` | `AppSendI2c`, `AppWriteI2cBurst` |
| `80054d74` | `Z2cSwReadData` | 80 |  | `GetByte` | `Z2cReadSW` |
| `80054dc4` | `Z2cReadSW` | 236 |  | `SendDeviceId`, `Z2cSwStop`, `SendAddress`, `Z2cSwReadData` | `AppGetI2c`, `AppReadI2cBurst` |

## Coprocessore

1 funzioni, da `80083e68` a `80083e68`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80083e68` | `CopBoot` | 456 | Dati: `pbyCopSp`, `cop_crt0_start` | — | via puntatore: `CopInit` |

## Os/Cop/Init.c

1 funzioni, da `80093be0` a `80093be0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80093be0` | `CopInit` | 1388 | Testi: `CopUsage`, `NextCopThread`, `CpuCopEvents` +4. Dati: `CopBootEnd`, `bCopInitialized`, `bCopMultiThreaded` +25 | `READ_HW_VER_C10`, `_tx_mutex_create`, `_tx_event_flags_create`, `PoolCallocEx`, `PoolAllocEx` +13 | `AppInitCop` |

## Tra Os/Cop/Init.c e Os/Cop/Cop.c

4 funzioni, da `8009414c` a `80094310`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8009414c` | `CopEnd` | 200 | Dati: `puiCopUseCpuThread`, `bCopMultiThreaded`, `psCopThreads` +3 | `CPU_FlushDCache`, `_tx_event_flags_get`, `_tx_semaphore_put` | `main`, `CopUtilityThreadEntry`, `CopThreadEntry`, `CopThreadEntryParam`, `CopPrimaryBoot` +2 |
| `80094214` | `CopUtilityThreadEntry` | 148 | Dati: `psCopThreads`, `txCopCpuThreadsEvents` | `_tx_event_flags_get`, `CopRestoreRegisters`, `CopEnd` | via puntatore: `CopPrimaryBoot` |
| `800942a8` | `CopThreadEntry` | 104 | Dati: `psCopThreads` | `CopRestoreRegisters`, `CopEnd` | via puntatore: `IsrCop` |
| `80094310` | `CopThreadEntryParam` | 84 | Dati: `psCopThreads` | `CopEnd` | via puntatore: `IsrCop` |

## Os/Cop/Cop.c

19 funzioni, da `80094364` a `80095688`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80094364` | `PrepareCopStackPointer` | 616 | Testi: `%4d y: %4d  g: %4d`. Dati: `bCopMultiThreaded`, `txCopUsage`, `pbyCopSp` +2 | `READ_HW_VER_C10`, `_tx_mutex_get`, `_tx_thread_interrupt_control`, `CopParamSet`, `CopSetFunc` +4 | — |
| `800945cc` | `CopPrimaryBoot` | 804 | Testi: `CopCpuEvents`, `CopRequestEvents`, `CpuUsage` +5. Dati: `txCopCpuThreadsEvents`, `txCopCpuUsage`, `txCpuUsage` +5 | `_tx_event_flags_create`, `_tx_semaphore_create`, `_tx_isr_register`, `HceGetCopAdcSupport`, `_tx_isr_unmask` +8 | `AppBootPrimary` |
| `800948f0` | `PrepareCopRequest` | 452 | Testi: `Cannot use RUN_ON_CPU when already running on CP…`, `Could not find COP thread (PrepareCopRequest)`. Dati: `bCopMultiThreaded`, `puiCopUseCpuThread`, `psCopRequest` +3 | `READ_HW_VER_C10`, `OsSysHaltEx`, `_tx_thread_interrupt_control`, `_tx_semaphore_get`, `_tx_thread_identify` | — |
| `80094ab4` | `PrepareCopRequestParam` | 564 | Testi: `Cannot use RUN_ON_CPU when already running on CP…`, `Could not find COP thread (PrepareCopRequest)`. Dati: `bCopMultiThreaded`, `puiCopUseCpuThread`, `psCopRequest` +2 | `READ_HW_VER_C10`, `OsSysHaltEx`, `_tx_thread_interrupt_control`, `CopEnd`, `_tx_semaphore_get` +1 | `RunThreadOnCpu` |
| `80094ce8` | `CopRestoreCode` | 180 | Testi: `CopRestoreCode cannot restore code from NULL`. Dati: `psCpuRequest`, `psCopRequest` | `CPU_InvalidateICache`, `OsSysHaltEx` | `CpuThreadEntry`, `CopWait`, `CopGoAndWait` |
| `80094d9c` | `CpuThreadEntry` | 348 | Dati: `txCpuRequestEvents`, `psCopRequest`, `puiCopUseCpuThread` +1 | `_tx_event_flags_get`, `CopRestoreCpuRegisters`, `CopRestoreCode`, `CPU_FlushDCache`, `CopSetFunc` +1 | via puntatore: `CopInit` |
| `80094ef8` | `PrepareCopRun` | 400 | Dati: `bCopMultiThreaded`, `psCopThreads`, `txCopUsage` +1 | `CopGetFreeThread`, `PoolAllocEx`, `memset`, `_tx_mutex_get`, `_tx_thread_interrupt_control` +2 | `RunThreadOnCop`, `RunThreadOnCopEx`, `RunThreadOnCopNB`, `RunThreadOnCopNBEx` |
| `80095088` | `PrepareCopUtilityRun` | 316 | Dati: `uiCopThreadsNum`, `bCopMultiThreaded`, `txCopUsage` +2 | `_tx_mutex_get`, `_tx_thread_interrupt_control`, `CPU_FlushDCache`, `CopGoAndWait` | `RunUtilityThreadOnCop` |
| `800951c4` | `CopTerminateThread` | 88 | Dati: `psCopThreads` | `_tx_thread_terminate`, `_tx_thread_delete` | via puntatore: `CopWait` |
| `8009521c` | `RunThreadOnCop` | 44 | Breve; unica chiamata a `PrepareCopRun` | `PrepareCopRun` | `CecDo`, `aac_encode_frame`, `aac_decode_frame` |
| `80095248` | `RunThreadOnCopEx` | 44 | Breve; unica chiamata a `PrepareCopRun` | `PrepareCopRun` | — |
| `80095274` | `RunThreadOnCopNB` | 44 | Breve; unica chiamata a `PrepareCopRun` | `PrepareCopRun` | `CecCommonDo`, `DrcProcessImage`, `AD_SWDIS_Main_Cop`, `Object_Tracking_LK_Cop` |
| `800952a0` | `RunThreadOnCopNBEx` | 44 | Breve; unica chiamata a `PrepareCopRun` | `PrepareCopRun` | — |
| `800952cc` | `RunUtilityThreadOnCop` | 8 | Breve; unica chiamata a `PrepareCopUtilityRun` | `PrepareCopUtilityRun` | `CopWait`, `MonitorRunMipsTestCop`, `MonitorDumpThreadTableCop`, `MonitorThreadResetCountersCop`, `MonitorDumpThreadXTableCop` +6 |
| `800952d4` | `RunThreadOnCpu` | 8 | Breve; unica chiamata a `PrepareCopRequestParam` | `PrepareCopRequestParam` | `CecRunCallback` |
| `800952dc` | `IsrCpuCopMutex` | 328 | Dati: `txCpuMutexEvent`, `txCopMutexEvent`, `pulCpuCopMutexActive` | `READ_HW_VER_C10`, `_tx_event_flags_set` | via puntatore: `CopInit`, `CopPrimaryBoot` |
| `80095424` | `InterProcessorMutexCreate` | 348 | Testi: `Can't create inter-processor mutex from COP`. Dati: `pulCpuCopMutexActive` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `CPU_FlushDCacheRegion`, `OsSysHaltEx` | `AdcRead`, `AdcCreateInterProcessorMutex`, `CopInit` |
| `80095580` | `InterProcessorMutexDestroy` | 264 | Dati: `pulCpuCopMutexActive` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control` | — |
| `80095688` | `InterProcessorMutexGetEx` | 1304 | Testi: `COP failed to lock inter-processor mutex`. Dati: `bCopInitialized`, `pulCpuCopMutexActive`, `pulCopRequestMutex` +3 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control`, `_tx_event_flags_get`, `OsSysHaltEx` | `AdcRead`, `InterProcessorMutexGet` |

## Tra Os/Cop/Cop.c e Os/Cop/Go.c

5 funzioni, da `80095ba0` a `80095e44`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80095ba0` | `InterProcessorMutexPutEx` | 584 | Dati: `bCopInitialized`, `pulCpuCopMutexActive`, `pulCpuRequestMutex` +1 | `READ_HW_VER_C10`, `_tx_thread_interrupt_control` | `AdcRead`, `InterProcessorMutexPut` |
| `80095de8` | `InterProcessorMutexGet` | 32 | Breve; unica chiamata a `InterProcessorMutexGetEx` | `InterProcessorMutexGetEx` | — |
| `80095e08` | `InterProcessorMutexPut` | 28 | Breve; unica chiamata a `InterProcessorMutexPutEx` | `InterProcessorMutexPutEx` | — |
| `80095e24` | `CopClockEnable` | 32 | Dati: `bCopClockState` | — | `CopGo`, `CopGoAndWait` |
| `80095e44` | `CopClockDisable` | 28 | Dati: `bCopClockState` | — | `Reboot`, `CopGo`, `CopGoAndWait` |

## Os/Cop/Go.c

11 funzioni, da `80095e60` a `80096354`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80095e60` | `CopWait` | 256 | Dati: `txCpuCopThreadsEvents`, `bCopMultiThreaded`, `psCopThreads` +1 | `_tx_event_flags_get`, `RunUtilityThreadOnCop`, `PoolFreeEx`, `CopRestoreCode` | `CopGo`, `CopGoAndWait`, `CopWaitHandle` |
| `80095f60` | `CopGo` | 208 | Dati: `bFirst.0`, `bCopMultiThreaded` | `_tx_thread_interrupt_control`, `CopClockEnable`, `CPU_FlushDCache`, `CopWait`, `CopClockDisable` | `CopInit` |
| `80096030` | `CopParamGet` | 20 |  | — | `CopGoAndWait` |
| `80096044` | `CopGoAndWait` | 316 | Dati: `puiCopFreeThread`, `bCopMultiThreaded`, `txCopUsage` +1 | `_tx_thread_interrupt_control`, `CopSaveRegisters`, `CopClockEnable`, `CopWait`, `CopRestoreCode` +3 | `PrepareCopRun`, `PrepareCopUtilityRun` |
| `80096180` | `CopWaitHandle` | 264 | Testi: `Cannot use RUN_ON_COP when already running on CO…`, `ERROR! Got COP handle = NULL`. Dati: `psCopThreads`, `_libc_data` | `READ_HW_VER_C10`, `CopWait`, `OsSysHaltEx`, `fwrite` | `DrcProcessImage`, `AD_SWDIS_Main_Cop`, `Object_Tracking_LK_Cop` |
| `80096288` | `CopWaitForDma` | 96 | Dati: `hCopDma` | `DmaWaitComplete` | — |
| `800962e8` | `CopParamSet` | 20 |  | — | `PrepareCopStackPointer`, `CpuThreadEntry` |
| `800962fc` | `CopConfigRomData` | 32 |  | — | — |
| `8009631c` | `CopConfigRomCode` | 32 |  | — | — |
| `8009633c` | `CopSetFunc` | 24 |  | — | `CopInit`, `PrepareCopStackPointer`, `CpuThreadEntry` |
| `80096354` | `CopGetFreeThread` | 324 | Testi: `CopGetFreeThread: Cannot find a free COP thread …`. Dati: `txNextCopThreadMutex`, `puiNextFreeThreadId`, `uiCopThreadsNum` +1 | `_tx_mutex_get`, `_tx_mutex_put`, `OsSysHaltEx` | `PrepareCopStackPointer`, `PrepareCopRun` |
