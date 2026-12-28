# Schermi e disegno: funzioni, parte 1 di 2

[Inizio](../README.md) · [Schermi e disegno](README.md) · [successiva](funzioni-02.md)

## Os/Display/VopuDisplay.c

42 funzioni, da `80096bb8` a `8009970c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80096bb8` | `VOPU_ServerHold` | 300 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `(ulActualFlags & EVENT_DISPLAY_VOPU_SERVER_IDLE)…`. Dati: `uiVopuServerHoldCounter`, `ptxVopuServerThread`, `txVopuIsr` +1 | `_tx_thread_interrupt_control`, `_tx_thread_identify`, `_tx_isr_suspend`, `_tx_event_flags_get`, `__assfail` | `SetFrameBuffer`, `Move`, `Hold`, `SetBlending`, `HoldOsd` +2 |
| `80096ce4` | `VOPU_ServerRelease` | 124 | Dati: `uiVopuServerHoldCounter`, `txVopuIsr`, `evDisplay` | `_tx_thread_interrupt_control`, `_tx_isr_resume`, `_tx_event_flags_set` | `SetFrameBuffer`, `Move`, `Release`, `SetBlending`, `ReleaseOsd` +2 |
| `80096d60` | `IsrVopuLine` | 160 | Dati: `evDisplay`, `uiTimeBefore` | `_tx_counter_get`, `_tx_event_flags_get`, `_tx_event_flags_set` | via puntatore: `VOPU_RegisterIsr` |
| `80096e00` | `InitLayer` | 148 |  | `memset`, `PoolAllocEx` | `VOPU_InitDisplay` |
| `80096e94` | `ConfigImageData` | 252 |  | `_tx_thread_interrupt_control`, `memcmp` | `ConfigImageLayer` |
| `80096f90` | `VOPU_InitDisplay` | 164 | Dati: `gsProcFirstImage`, `gsProcOsd`, `gsProcSecondImage` | `InitLayer`, `VOPU_RegisterIsr` | `DisplayInit` |
| `80097034` | `ConfigImageLayer` | 864 | Testi: `%s`, `Display - skip frame`. Dati: `gpsCurrDisplay`, `_libc_data`, `gsLayers` +2 | `_tx_queue_receive`, `fprintf`, `_tx_queue_send`, `DisplayGetCurrentField`, `ConfigImageData` +2 | `FnVopuNonRtLine`, `FnVopuLine` |
| `80097394` | `FnVopuNonRtLine` | 2056 | Dati: `sLocalInput`, `gsProcHlRect3`, `sDramWriteback` | `VOPU_GetMode`, `_VOPU_LoadAll`, `_VOPU_SetByIndex`, `ConfigImageLayer`, `_VOPU_CommitAll` +9 | `FnVopuLine`, `VOPU_RunNonRtChainOnce` |
| `80097b9c` | `FnVopuLine` | 1948 | Dati: `sLocalInput`, `sDramWriteback` | `FnVopuNonRtLine`, `_VOPU_LoadAll`, `_VOPU_SetByIndex`, `ConfigImageLayer`, `_VOPU_CommitAll` +11 | `VopuServerMain` |
| `80098338` | `VopuServerMain` | 340 | Dati: `evDisplay`, `gulChipFreq`, `uiTimeBefore` +1 | `_tx_event_flags_set`, `_tx_event_flags_get`, `FnVopuLine`, `_tx_thread_interrupt_control`, `_tx_counter_get` +3 | via puntatore: `VOPU_RegisterIsr` |
| `8009848c` | `IsrShowFirst` | 268 | Dati: `gpsCurrDisplay`, `gsLayers`, `guiImageLayers` +1 | `_tx_isr_suspend`, `DisplayGetCurrentField` | via puntatore: `VOPU_RegisterIsr` |
| `80098598` | `IsrShowSecond` | 248 | Dati: `gpsCurrDisplay`, `gsLayers`, `guiImageLayers` +1 | `_tx_isr_suspend`, `DisplayGetCurrentField` | via puntatore: `VOPU_RegisterIsr` |
| `80098690` | `SetLayerData` | 108 |  | — | `SetFrameBuffer`, `Move`, `Release`, `SetBlending` |
| `800986fc` | `SetFrameBuffer` | 312 | Dati: `evDisplay` | `VOPU_ServerHold`, `_tx_event_flags_set`, `SetLayerData`, `VOPU_ServerRelease` | in tabella: `gsProcFirstImage`, `gsProcSecondImage` |
| `80098834` | `Move` | 140 | Dati: `evDisplay` | `VOPU_ServerHold`, `_tx_event_flags_set`, `SetLayerData`, `VOPU_ServerRelease` | in tabella: `gsProcFirstImage`, `gsProcSecondImage` |
| `800988c0` | `Show` | 216 | Dati: `gsLayers`, `evDisplay` | `_tx_isr_suspend`, `_tx_event_flags_set`, `_tx_isr_resume`, `DisplayGetCurrentField`, `VOPU_SetFirstBuffer` | in tabella: `gsProcFirstImage`, `gsProcSecondImage` |
| `80098998` | `Hold` | 84 | Dati: `evDisplay` | `VOPU_ServerHold`, `_tx_isr_suspend`, `_tx_event_flags_set` | in tabella: `gsProcFirstImage`, `gsProcSecondImage` |
| `800989ec` | `Release` | 60 |  | `SetLayerData`, `VOPU_ServerRelease`, `_tx_isr_resume` | in tabella: `gsProcFirstImage`, `gsProcSecondImage` |
| `80098a28` | `SetPalette` | 8 | Restituisce sempre 0 | — | in tabella: `gsProcFirstImage`, `gsProcSecondImage` |
| `80098a30` | `GetScaleRatio` | 128 |  | `DcuGetScaleRatio` | in tabella: `gsProcFirstImage`, `gsProcSecondImage` |
| `80098ab0` | `SetBlending` | 196 | Dati: `evDisplay` | `VOPU_ServerHold`, `VOPU_ServerRelease`, `_tx_event_flags_set`, `SetLayerData` | in tabella: `gsProcOsd`, `gsProcSecondImage` |
| `80098b74` | `IsrHandleFirstLayerBuffer` | 232 | Dati: `gpsCurrDisplay`, `gsLayers` | `DisplayGetCurrentField`, `_tx_queue_send` | via puntatore: `FirstLayerQueueCreate` |
| `80098c5c` | `IsrHandleSecondLayerBuffer` | 232 | Dati: `gpsCurrDisplay`, `gsLayers` | `DisplayGetCurrentField`, `_tx_queue_send` | via puntatore: `SecondLayerQueueCreate` |
| `80098d44` | `FirstLayerQueueCreate` | 132 |  | `PoolAllocEx`, `_tx_isr_register` | in tabella: `gsProcFirstImage` |
| `80098dc8` | `SecondLayerQueueCreate` | 132 |  | `PoolAllocEx`, `_tx_isr_register` | in tabella: `gsProcSecondImage` |
| `80098e4c` | `InitFirstImage` | 8 | Restituisce sempre 1 | — | in tabella: `gsProcFirstImage` |
| `80098e54` | `InitSecondImage` | 8 | Restituisce sempre 1 | — | in tabella: `gsProcSecondImage` |
| `80098e5c` | `DeinitOppClients` | 156 | Dati: `gsLayers` | `DcuClientClose` | `VOPU_Init` |
| `80098ef8` | `DeinitOmuClients` | 92 | Dati: `gsLayers` | `DcuClientClose` | `VOPU_Init` |
| `80098f54` | `IsrOsd` | 504 | Testi: `%s`, `Osd - skip frame`. Dati: `gpsCurrDisplay`, `gsLayers`, `_libc_data` +2 | `_tx_queue_receive`, `fprintf`, `_tx_queue_send`, `DisplayGetCurrentField`, `_tx_isr_suspend` +2 | via puntatore: `InitOsd` |
| `8009914c` | `IsrOsdShow` | 188 | Dati: `gpsCurrDisplay`, `gsLayers`, `guiLayers` | `_tx_isr_suspend`, `DisplayGetCurrentField` | via puntatore: `VOPU_RegisterIsr`, `InitOsd` |
| `80099208` | `IsrOsdBufferDisplay` | 232 | Dati: `gpsCurrDisplay`, `gsLayers` | `DisplayGetCurrentField`, `_tx_queue_send` | via puntatore: `OsdQueueCreate` |
| `800992f0` | `InitOsd` | 224 | Dati: `gsLayers`, `gsProcOsd` | `memset`, `PoolAllocEx`, `DcuClientOpen`, `_tx_isr_register` | in tabella: `gsProcOsd` |
| `800993d0` | `SetOsdLayerData` | 36 |  | — | `SetOsdFrameBuffer`, `MoveOsd`, `ReleaseOsd` |
| `800993f4` | `SetOsdFrameBuffer` | 268 | Dati: `evDisplay` | `_tx_isr_suspend`, `_tx_event_flags_set`, `SetOsdLayerData`, `_tx_isr_resume` | in tabella: `gsProcOsd` |
| `80099500` | `MoveOsd` | 140 | Dati: `evDisplay` | `_tx_isr_suspend`, `_tx_event_flags_set`, `SetOsdLayerData`, `_tx_isr_resume` | in tabella: `gsProcOsd` |
| `8009958c` | `ShowOsd` | 128 | Dati: `evDisplay` | `_tx_isr_suspend`, `_tx_event_flags_set`, `_tx_isr_resume` | in tabella: `gsProcOsd` |
| `8009960c` | `HoldOsd` | 88 | Dati: `evDisplay` | `VOPU_ServerHold`, `_tx_isr_suspend`, `_tx_event_flags_set` | in tabella: `gsProcOsd` |
| `80099664` | `ReleaseOsd` | 68 |  | `SetOsdLayerData`, `VOPU_ServerRelease`, `_tx_isr_resume` | in tabella: `gsProcOsd` |
| `800996a8` | `SetOsdPalette` | 92 | Dati: `ulOsdLutYuv` | — | in tabella: `gsProcOsd` |
| `80099704` | `GetOsdScaleRatio` | 8 | Restituisce sempre 0 | — | in tabella: `gsProcOsd` |
| `8009970c` | `OsdQueueCreate` | 152 |  | `PoolAllocEx`, `memset`, `_tx_isr_register` | in tabella: `gsProcOsd` |

## Tra Os/Display/VopuDisplay.c e Os/Display/Driver/Hd/CecSm.c

8 funzioni, da `800997a4` a `8009a0a8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800997a4` | `DisplaySetFilter` | 284 | Testi: `No such filter!`. Dati: `sLocalInput` | `VOPU_ServerHold`, `_VOPU_LoadAll`, `Printf_B`, `VOPU_ServerRelease`, `_VOPU_SetByIndex` +1 | `DriverSetCaps` |
| `800998c0` | `CecGenericPwmTimerIsr` | 60 | Dati: `hCec` | `CecSfwPostEventAtPos` | via puntatore: `CecCommonExit`, `CecIdleEnter`, `CecReceiveOnTimer` +3 |
| `800998fc` | `CecGenericGpioIsr` | 24 | Breve; unica chiamata a `CecSfwPostEventAtPos`. Dati: `hCec` | `CecSfwPostEventAtPos` | via puntatore: `CecInitEnter` |
| `80099914` | `CecPwmCfgSendSeq` | 992 | Testi: `CecPwmCfgSendSeq`, `_Enter`, `: %u [%u]` +2. Dati: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `PwmTimerAdd`, `PwmTimerExecuteSeq` | `CecSendEnter`, `CecSendOnTimer` |
| `80099cf4` | `CecRspQueueAdd` | 472 | Testi: `CecRspQueueAdd`, `_Enter`, `[%u]` +2. Dati: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get` | `CecHandleFrameReceived` |
| `80099ecc` | `CecRspQueueGet` | 452 | Testi: `CecRspQueueGet`, `_Enter`, `[%u]` +2. Dati: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `memmove` | `CecHandleFrameSent`, `CecHandleFrameRejected`, `CecSendEnter` |
| `8009a090` | `CecLogAddrTableGetCurrAddr` | 24 |  | — | `CecHandleFrameRejected`, `CecInitHandleHdmiOn` |
| `8009a0a8` | `CecLogAddrTableMarkCurrBusy` | 24 |  | — | `CecHandleFrameSent`, `CecHandleFrameRejected` |

## Os/Display/Driver/Hd/CecSm.c

5 funzioni, da `8009a0c0` a `8009a7c4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8009a0c0` | `CecRegCmdListAdd` | 440 | Testi: `CecRegCmdListAdd`, `_Enter`, `[%u]` +2. Dati: `hCecDbgFuncs`, `ulParamZLightLTable`, `hRegCmdList` +1 | `_tx_counter_get`, `PoolAllocEx`, `ListAddTail` | `CecRegisterCmd` |
| `8009a278` | `CecRegCmdListGet` | 384 | Testi: `CecRegCmdListGet`, `_Enter`, `[%u]` +1. Dati: `hRegCmdList`, `hCecDbgFuncs`, `ulParamZLightLTable` +1 | `ListGetHead`, `_tx_counter_get`, `ListGetNext` | `CecHandleFrameReceived` |
| `8009a3f8` | `CecHandleFrameReceived` | 564 | Testi: `CecHandleFrameReceived`, `_Enter`, `: %u [%u]` +2. Dati: `hCecDbgFuncs`, `gulChipFreq`, `pbyInternalError` | `_tx_counter_get`, `CecSfwChangeState`, `CecRegCmdListGet`, `CecRspQueueAdd`, `_tx_event_flags_set` | `CecReceiveOnTimer`, `CecReceiveOnGpioInterrupt` |
| `8009a62c` | `CecRegCmdListDelete` | 408 | Testi: `CecRegCmdListGet`, `_Enter`, `[%u]` +1. Dati: `hRegCmdList`, `hCecDbgFuncs`, `ulParamZLightLTable` +1 | `ListGetHead`, `_tx_counter_get`, `ListGetNext`, `ListRemove` | `CecUnregisterCmd` |
| `8009a7c4` | `CecRegCmdListClean` | 400 | Testi: `CecRegCmdListClean`, `_Enter`, `[%u]` +1. Dati: `hRegCmdList`, `hCecDbgFuncs`, `gulChipFreq` +1 | `ListGetHead`, `_tx_counter_get`, `ListGetNext`, `PoolFreeEx`, `ListReset` | — |

## Tra Os/Display/Driver/Hd/CecSm.c e Os/Display/Driver/Hd/Cec.c

81 funzioni, da `8009a954` a `8009f99c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8009a954` | `CecLogAddrTableGetNextFree` | 436 | Testi: `CecLogAddrTableGetNextFree`, `_Enter`, `[%u]` +2. Dati: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get` | `CecLogAddrTableGetFree` |
| `8009ab08` | `CecLogAddrTableGetFree` | 484 | Testi: `CecLogAddrTableGetFree`, `: %u, %u [%u]`, `_Enter` +2. Dati: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `CecLogAddrTableGetNextFree` | `CecHandleFrameSent`, `CecHandleFrameRejected`, `CecInitHandleHdmiOn`, `CecSendEnter` |
| `8009acec` | `CecHandleFrameSent` | 620 | Testi: `CecHandleFrameSent`, `_Enter`, `[%u]` +2. Dati: `hCecDbgFuncs`, `pbyInternalError`, `gulChipFreq` | `_tx_counter_get`, `_tx_event_flags_set`, `CecRspQueueGet`, `CecSfwChangeState`, `CecLogAddrTableMarkCurrBusy` +1 | `CecSendOnTimer` |
| `8009af58` | `CecHandleFrameRejected` | 836 | Testi: `CecHandleFrameRejected`, `_Exit (t: %d)`, `: %u` +4. Dati: `hCecDbgFuncs`, `gulChipFreq`, `pbyInternalError` | `_tx_counter_get`, `CecLogAddrTableGetCurrAddr`, `CecSfwChangeState`, `_tx_event_flags_set`, `CecLogAddrTableMarkCurrBusy` +2 | `CecSendOnTimer` |
| `8009b29c` | `CecLogAddrTableInit` | 52 |  | — | `CecInitHandleHdmiOn` |
| `8009b2d0` | `CecLogAddrTableSetStartAddr` | 108 |  | — | `CecInitHandleHdmiOn`, `CecSetParam` |
| `8009b33c` | `CecCommonHandleHdmiOff` | 340 | Testi: `CecCommonHandleHdmiOff`, `[%u]`, `_Enter` +2. Dati: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `CecSfwChangeState` | in tabella: `cec_common_event_table` |
| `8009b490` | `CecCommonExit` | 492 | Testi: `CecCommonExit`, `[%u]`, `_Enter` +2. Dati: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `PwmTimerStop`, `PwmTimerConfig`, `GpioGroupHandlerEnable`, `GpioGroupSelect` +1 | in tabella: `cec_state_table` |
| `8009b67c` | `CecInitHandleHdmiOn` | 636 | Testi: `CecInitHandleHdmiOn`, `_Enter`, `[%u]` +2. Dati: `hCecDbgFuncs`, `gulChipFreq`, `pbyInternalError` | `_tx_counter_get`, `CecLogAddrTableInit`, `CecLogAddrTableGetCurrAddr`, `_tx_event_flags_set`, `CecSfwChangeState` +2 | `CecInitEnter` |
| `8009b8f8` | `CecInitEnter` | 436 | Testi: `CecInitEnter`, `_Enter`, `: %u [%u]` +2. Dati: `hCecDbgFuncs`, `gulChipFreq`, `CecGenericGpioIsr` | `_tx_counter_get`, `GpioGroupHandlerSetWithPriority`, `CecInitHandleHdmiOn` | in tabella: `cec_state_table` |
| `8009baac` | `CecIdleEnter` | 680 | Testi: `CecIdleEnter`, `PrmOp: 0x%X; SecOp: 0x%X`, `_Exit (t: %d)` +3. Dati: `hCecDbgFuncs`, `gulChipFreq`, `ulParamZLightLTable` | `_tx_counter_get`, `GpioGroupSelect`, `GpioGroupConfig`, `PwmTimerStop`, `PwmTimerConfig` +4 | in tabella: `cec_state_table` |
| `8009bd54` | `CecIdleExit` | 384 | Testi: `CecIdleExit`, `[%u]`, `_Enter` +2. Dati: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `CecSfwCheckNextState`, `PwmTimerStop`, `GpioGroupHandlerEnable` | in tabella: `cec_state_table` |
| `8009bed4` | `CecIdleOnTimer` | 392 | Testi: `CecIdleOnTimer`, `_Enter`, `: %u [%u]` +2. Dati: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `CecSfwChangeState` | in tabella: `cec_idle_event_table` |
| `8009c05c` | `CecIdleOnGpioInterrupt` | 928 | Testi: `CecIdleOnGpioInterrupt`, `Not SB: uiLastRiseTime %u, uiLastFallTime %u`, `_Exit (t: %d)` +7. Dati: `hCecDbgFuncs`, `gulChipFreq`, `ulTtlDuration.5` +2 | `_tx_counter_get`, `GpioGroupGet`, `PwmTimerStop`, `PwmTimerExecuteSeq`, `CecSfwChangeState` +1 | in tabella: `cec_idle_event_table` |
| `8009c3fc` | `CecIdleOnSendRequest` | 484 | Testi: `CecIdleOnSendRequest`, `_Enter`, `[%u]` +3. Dati: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `CecSfwChangeState` | in tabella: `cec_idle_event_table` |
| `8009c5e0` | `CecReceiveEnter` | 384 | Testi: `CecReceiveEnter`, `_Enter`, `[%u]` +2. Dati: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `memset` | in tabella: `cec_state_table` |
| `8009c760` | `CecReceiveOnTimer` | 836 | Testi: `CecReceiveOnTimer`, `_Enter`, `[%u]` +3. Dati: `hCecDbgFuncs`, `cec_init_event_table`, `gulChipFreq` | `_tx_counter_get`, `GpioGroupSelect`, `GpioGroupConfig`, `CecHandleFrameReceived`, `GpioGroupHandlerEnable` +5 | in tabella: `cec_receive_event_table` |
| `8009caa4` | `CecReceiveOnGpioInterrupt` | 1908 | Testi: `uiNum (  %d  ); ulPeriod %u;`, `bTimingValid  (%d)  ; uiGpioValue  …`, `_Enter` +8. Dati: `hCec`, `hCecDbgFuncs`, `gulChipFreq` +5 | `_tx_counter_get`, `GpioGroupGet`, `GpioGroupHandlerEnable`, `PwmTimerStop`, `PwmTimerConfig` +6 | in tabella: `cec_receive_event_table` |
| `8009d218` | `CecSendEnter` | 1124 | Testi: `_Exit (t: %d)`, `: %u`, `_Enter` +2. Dati: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `GpioGroupSelect`, `GpioGroupConfig`, `GpioGroupSet`, `PwmTimerStop` +5 | in tabella: `cec_state_table` |
| `8009d67c` | `CecSendOnTimer` | 1564 | Testi: `CecSendOnTimer`, `_Enter`, `: %u, %u [%u]` +10. Dati: `hCecDbgFuncs`, `gulChipFreq`, `Init` | `_tx_counter_get`, `GpioGroupGet`, `CecHandleFrameRejected`, `GpioGroupSelect`, `GpioGroupConfig` +4 | in tabella: `cec_send_event_table` |
| `8009dc98` | `CecInitTablePointers` | 40 | Dati: `cec_log_addr_table`, `cec_state_table`, `cec_common_event_table` | — | `CecInit` |
| `8009dcc0` | `IsrHlRect` | 644 |  | `DisplayGetCaps`, `DriverWriteWindow`, `_tx_isr_suspend` | via puntatore: `Init` |
| `8009df44` | `Init` | 84 |  | `_tx_isr_register` | `Init0`, `Init1`, `Init2`, `Init3` |
| `8009df98` | `Init0` | 52 | Dati: `gsLayers`, `gsProcHlRect0` | `Init` | in tabella: `gsProcHlRect0` |
| `8009dfcc` | `Init1` | 52 | Dati: `gsLayers`, `gsProcHlRect1` | `Init` | in tabella: `gsProcHlRect1` |
| `8009e000` | `Init2` | 52 | Dati: `gsLayers`, `gsProcHlRect2` | `Init` | in tabella: `gsProcHlRect2` |
| `8009e034` | `Init3` | 52 | Dati: `gsLayers`, `gsProcHlRect3` | `Init` | in tabella: `gsProcHlRect3` |
| `8009e068` | `SetLayerData` | 8 | Vuota: non fa nulla | — | in tabella: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e070` | `SetFrameBuffer` | 144 | Dati: `evDisplay` | `_tx_isr_suspend`, `_tx_event_flags_set`, `_tx_isr_resume` | in tabella: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e100` | `Move` | 132 | Dati: `evDisplay` | `_tx_isr_suspend`, `_tx_event_flags_set`, `_tx_isr_resume` | in tabella: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e184` | `Show` | 132 | Dati: `evDisplay` | `_tx_isr_suspend`, `_tx_event_flags_set`, `_tx_isr_resume` | in tabella: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e208` | `Hold` | 80 | Dati: `evDisplay` | `_tx_isr_suspend`, `_tx_event_flags_set` | in tabella: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e258` | `Release` | 36 | Breve; unica chiamata a `_tx_isr_resume` | `_tx_isr_resume` | in tabella: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e27c` | `SetPalette` | 8 | Restituisce sempre 1 | — | in tabella: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e284` | `GetScaleRatio` | 8 | Restituisce sempre 0 | — | in tabella: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e28c` | `QueueCreate` | 8 | Restituisce sempre 0 | — | in tabella: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e294` | `SetBlending` | 108 |  | `_tx_isr_resume` | in tabella: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e300` | `SetBgColor` | 36 | Breve; unica chiamata a `_tx_isr_resume` | `_tx_isr_resume` | in tabella: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e324` | `LayerGetHandle` | 184 | Dati: `gsLayers`, `bOddVsync`, `uiDisplayContext` | — | `DirectFastBootLogoDrawEx`, `DirectFastBootLogoDrawEx2`, `DirectFastBootLogoRelease`, `AppSetParamLong`, `GdiSetHlRect` +48 |
| `8009e3dc` | `LayerShow` | 36 | Chiama tramite puntatore | — | `DirectFastBootLogoDrawEx`, `DirectFastBootLogoDrawEx2`, `DirectFastBootLogoRelease`, `LayerModeEnd`, `GdiShowHlRect` +20 |
| `8009e400` | `LayerSetFrameBuffer` | 36 | Chiama tramite puntatore | — | `DirectFastBootLogoDrawEx`, `DirectFastBootLogoDrawEx2`, `LayerSetFrameSize`, `LayerSetFramePos`, `GdiSetHlRect` +15 |
| `8009e424` | `LayerSetFrameSize` | 88 |  | `LayerSetFrameBuffer` | — |
| `8009e47c` | `LayerSetFramePos` | 88 |  | `LayerSetFrameBuffer` | — |
| `8009e4d4` | `LayerMove` | 36 | Chiama tramite puntatore | — | `DirectFastBootLogoDrawEx2`, `GdiSetHlRect`, `PipUniLayerRenderer`, `AppOsdSelectDisplayContext`, `BrowseIndexDisplayScreen` +11 |
| `8009e4f8` | `LayerSetPalette` | 36 | Chiama tramite puntatore | — | `AppOsdSetClut` |
| `8009e51c` | `LayerGetScaleRatio` | 44 | Chiama tramite puntatore | — | `BrowseMenuShowBuffer`, `StillAdjustDisplayRatio`, `Filter`, `StillVideoUpdateDisplayWindow` |
| `8009e548` | `LayerWaitEvent` | 152 | Dati: `evDisplay` | `_tx_event_flags_get` | `DirectFastBootLogoDrawEx`, `DirectFastBootLogoDrawEx2`, `DirectFastBootLogoRelease`, `PipLayerDestroy`, `BrowseIndexDisplayScreen` +12 |
| `8009e5e0` | `LayerSetBufferFreeCounter` | 12 |  | — | `LayerModeFinalize` |
| `8009e5ec` | `LayerModeEnd` | 80 | Dati: `gbSeamlessTransitions` | `LayerShow` | `BrowseImageEnd`, `StillPreviewStop`, `Filter`, `StillVideoStop`, `BrowseScaleDisplayClose` +1 |
| `8009e63c` | `LayerModeFinalize` | 104 | Dati: `gbSeamlessTransitions` | `LayerSetBufferFreeCounter` | `BrowseImageEnd`, `StillPreviewStop`, `Filter`, `StillVideoStop`, `BrowseScaleDisplayClose` +1 |
| `8009e6a4` | `LayerHold` | 76 | Chiama tramite puntatore | — | `DirectFastBootLogoDrawEx`, `DirectFastBootLogoDrawEx2`, `DirectFastBootLogoRelease`, `GdiSetHlRect`, `Go` +11 |
| `8009e6f0` | `LayerRelease` | 76 | Chiama tramite puntatore | — | `DirectFastBootLogoDrawEx`, `DirectFastBootLogoDrawEx2`, `DirectFastBootLogoRelease`, `GdiSetHlRect`, `PipUniLayerRenderer` +10 |
| `8009e73c` | `LayerPixToByte` | 16 |  | — | — |
| `8009e74c` | `LayerGetSource` | 8 |  | — | `AppGetDramBlockBuffer` |
| `8009e754` | `LayerGetOrigSource` | 16 |  | — | `BrowseOnEditImageSave` |
| `8009e764` | `LayerSetOrigSource` | 60 |  | — | `Filter` |
| `8009e7a0` | `LayerGetGeometry` | 168 |  | — | `StillShowQuickPreview` |
| `8009e848` | `LayerSetBlending` | 60 | Chiama tramite puntatore | — | `GdiConfigHlRect`, `PipUniLayerRenderer`, `PipLayerDestroy` |
| `8009e884` | `LayerGetBlending` | 80 |  | — | `GdiConfigHlRect` |
| `8009e8d4` | `LayerSetBgColor` | 60 | Chiama tramite puntatore | — | `GdiConfigHlRect` |
| `8009e910` | `LayerGetTimeStamp` | 48 |  | — | `IfGetDisplayTimestamp`, `IfGetCurrentFrameTimestamp` |
| `8009e940` | `LayerSetCaps` | 92 | Chiama tramite puntatore | — | `AppSetParamLong` |
| `8009e99c` | `LayerGetCaps` | 56 |  | — | `StillPreviewMain` |
| `8009e9d4` | `LayerSetNotify` | 24 |  | — | `Filter` |
| `8009e9ec` | `LayerCheckVopuInt` | 56 | Dati: `evDisplay` | `_tx_event_flags_get` | `AppSelectDisplayEx` |
| `8009ea24` | `Init` | 8 | Restituisce sempre 1 | — | in tabella: `sDisplay` |
| `8009ea2c` | `On` | 440 | Dati: `pulNtscCveRegisters`, `ulBgColorYuv1`, `uiFormatConvertMode` +1 | `CguClkConfig`, `DriverClocksOn`, `DriverLineTiming`, `DriverWriteCveRegs`, `DisplayGetCaps` +3 | in tabella: `sDisplay` |
| `8009ebe4` | `Off` | 32 | Breve; unica chiamata a `DisplayCveShutDown` | `DisplayCveShutDown` | in tabella: `sDisplay` |
| `8009ec04` | `Connect` | 8 | Restituisce sempre 1 | — | in tabella: `sDisplay` |
| `8009ec0c` | `GetCaps` | 8 | Breve; unica chiamata a `DriverGetCaps` | `DriverGetCaps` | in tabella: `sDisplay` |
| `8009ec14` | `SetCaps` | 28 | Breve; unica chiamata a `DriverSetCaps` | `DriverSetCaps` | in tabella: `sDisplay` |
| `8009ec30` | `DisplayRegisterNtsc` | 72 | Dati: `guiDisplayDriverCount`, `gpsDisplays`, `sDisplay` | — | `HceRegisterTvs` |
| `8009ec78` | `DriverSetNtscCveReg` | 24 | Dati: `pulNtscCveRegisters` | — | — |
| `8009ec90` | `CecCommonDo` | 980 | Testi: `CecCommonDo`, `_Exit (t: %d)`, `: %u` +4. Dati: `hCecDbgFuncs`, `hCec`, `pbyLastError` +1 | `_tx_counter_get`, `_tx_event_flags_set`, `_tx_event_flags_get`, `_tx_event_flags_create`, `PwmTimerSetType` +3 | `CecDo` |
| `8009f064` | `CecDo` | 424 | Testi: `CecDo`, `[%u]`, `_Enter` +2. Dati: `hCecDbgFuncs`, `txDoMutex`, `hCec` +1 | `_tx_counter_get`, `_tx_mutex_get`, `RunThreadOnCop`, `_tx_mutex_put`, `CecCommonDo` | `CecSend`, `CecSetParam` |
| `8009f20c` | `CecInit` | 504 | Testi: `CecInit`, `_Enter`, `[%u]` +2. Dati: `hCecDbgFuncs`, `sCec`, `sRegCmdList` +9 | `_tx_counter_get`, `memset`, `CecInitTablePointers`, `_tx_mutex_create` | in tabella: `sCecFuncs` |
| `8009f404` | `CecSend` | 624 | Testi: `CecSend`, `_Enter`, `: %u, %u, %u [%u]` +2. Dati: `hCecDbgFuncs`, `hCec`, `gulChipFreq` | `_tx_counter_get`, `memset`, `CecDo`, `memcpy` | in tabella: `sCecFuncs` |
| `8009f674` | `CecRegisterCmd` | 432 | Testi: `CecRegisterCmd`, `[%u]`, `_Enter` +3. Dati: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `CecRegCmdListAdd` | in tabella: `sCecFuncs` |
| `8009f824` | `CecUnregisterCmd` | 340 | Testi: `CecRegCmd`, `: %u [%u]`, `_Enter` +2. Dati: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `CecRegCmdListDelete` | in tabella: `sCecFuncs` |
| `8009f978` | `CecRunCallback` | 36 | Dati: `hCec` | `RunThreadOnCpu` | `CecSrvThread` |
| `8009f99c` | `CecSrvThread` | 1096 | Dati: `hCec`, `pbyLastError`, `pbyInternalError` | `_tx_event_flags_get`, `CecSfwPostEvent`, `_tx_event_flags_set`, `CecSfwCheckState`, `_tx_thread_identify` +7 | via puntatore: `CecCommonDo` |

## Os/Display/Driver/Hd/Cec.c

2 funzioni, da `8009fde4` a `800a0180`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8009fde4` | `CecSetParam` | 924 | Testi: `CecSetParam`, `CEC: an attempt to modify unknown param has been…`, `: %u` +13. Dati: `hCecDbgFuncs`, `hCec`, `gulChipFreq` | `_tx_counter_get`, `OsSysHaltEx`, `CecDo`, `CecLogAddrTableSetStartAddr` | in tabella: `sCecFuncs` |
| `800a0180` | `CecGetParam` | 516 | Testi: `CecGetParam`, `CEC: an attempt to get unknown param has been ma…`, `: %u` +4. Dati: `hCecDbgFuncs`, `hCec`, `gulChipFreq` | `_tx_counter_get`, `OsSysHaltEx` | in tabella: `sCecFuncs` |

## Tra Os/Display/Driver/Hd/Cec.c e Os/Display/Driver/Hd/CecDbg.c

2 funzioni, da `800a0384` a `800a0398`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800a0384` | `CecRegisterFuncs` | 20 | Dati: `sCecFuncs`, `hCecFuncs` | — | — |
| `800a0398` | `CecDumpDbgBuf` | 32 | Dati: `hCecDbgFuncs` | — | in tabella: `sCecFuncs` |

## Os/Display/Driver/Hd/CecDbg.c

7 funzioni, da `800a03b8` a `800a0674`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800a03b8` | `CecDbgBufAdd` | 440 | Dati: `bDumping`, `txAddMutex`, `psDbgBufs` +1 | `_tx_mutex_get`, `strcpy`, `strcat`, `_tx_mutex_put`, `memset` +2 | `CecDbgBufAdd0`, `CecDbgBufAdd1`, `CecDbgBufAdd2`, `CecDbgBufAdd3`, `CecDbgBufAdd4` |
| `800a0570` | `CecDbgBufAdd0` | 36 | Breve; unica chiamata a `CecDbgBufAdd` | `CecDbgBufAdd` | in tabella: `sCecDbgFuncs` |
| `800a0594` | `CecDbgBufAdd1` | 44 | Breve; unica chiamata a `CecDbgBufAdd` | `CecDbgBufAdd` | in tabella: `sCecDbgFuncs` |
| `800a05c0` | `CecDbgBufAdd2` | 52 |  | `CecDbgBufAdd` | in tabella: `sCecDbgFuncs` |
| `800a05f4` | `CecDbgBufAdd3` | 60 |  | `CecDbgBufAdd` | in tabella: `sCecDbgFuncs` |
| `800a0630` | `CecDbgBufAdd4` | 68 |  | `CecDbgBufAdd` | in tabella: `sCecDbgFuncs` |
| `800a0674` | `CecDbgBufClean` | 128 | Dati: `sBufList` | `ListGetHead`, `ListGetNext`, `PoolFreeEx`, `ListReset` | — |

## Tra Os/Display/Driver/Hd/CecDbg.c e Os/Display/Driver/Driver.c

39 funzioni, da `800a06f4` a `800a1e24`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800a06f4` | `CecDbgBldTabString` | 108 |  | `strcat` | `CecDbgBufDump` |
| `800a0760` | `CecDbgBufDump` | 696 | Dati: `psDbgBufs`, `bDumping`, `uiDbgNum` | `_tx_mutex_get`, `PoolAllocEx`, `memset`, `strstr`, `CecDbgBldTabString` +5 | in tabella: `sCecDbgFuncs` |
| `800a0a18` | `CecDbgRegisterFuncs` | 20 | Dati: `sCecDbgFuncs`, `hCecDbgFuncs` | — | — |
| `800a0a2c` | `VOPU_GetMutex` | 16 | Breve; unica chiamata a `_tx_mutex_get`. Dati: `txVopuMutex` | `_tx_mutex_get` | — |
| `800a0a3c` | `VOPU_PutMutex` | 12 | Breve; unica chiamata a `_tx_mutex_put`. Dati: `txVopuMutex` | `_tx_mutex_put` | — |
| `800a0a48` | `_VOPU_LoadAll` | 32 | Breve; unica chiamata a `VOPU_GetInputParams` | `VOPU_GetInputParams` | `FnVopuNonRtLine`, `FnVopuLine`, `DisplaySetFilter`, `DriverWriteWindow`, `Go` |
| `800a0a68` | `_VOPU_SetByIndex` | 20 |  | — | `FnVopuNonRtLine`, `FnVopuLine`, `DisplaySetFilter`, `DriverWriteWindow`, `Go` |
| `800a0a7c` | `_VOPU_GetByIndex` | 16 |  | — | — |
| `800a0a8c` | `_VOPU_SetGroupByIndex` | 44 | Breve; unica chiamata a `memcpy` | `memcpy` | `FnVopuNonRtLine`, `FnVopuLine` |
| `800a0ab8` | `_VOPU_GetGroupByIndex` | 44 | Breve; unica chiamata a `memcpy` | `memcpy` | — |
| `800a0ae4` | `_VOPU_CommitAll` | 76 |  | `VOPU_SetInputParams`, `VOPU_CalcVars` | `FnVopuNonRtLine`, `FnVopuLine`, `DisplaySetFilter`, `DriverWriteWindow`, `Go` |
| `800a0b30` | `VOPU_InitAll` | 112 | Testi: `VopuMutex`. Dati: `txVopuMutex` | `_tx_mutex_create`, `VOPU_SetInputParamsToDefaults`, `VOPU_Init` | `DisplayInit` |
| `800a0ba0` | `VOPU_RunRtChain` | 276 |  | `VOPU_CalcVars`, `_tx_thread_interrupt_control`, `VOPU_GetMode`, `VOPU_Enable`, `VOPU_WriteOppRegs` +4 | `DisplayVopuOn`, `Go` |
| `800a0cb4` | `VOPU_RunNonRtChain` | 200 |  | `VOPU_CalcVars`, `_tx_thread_interrupt_control`, `VOPU_GetMode`, `VOPU_Enable`, `VOPU_WriteOppRegs` +2 | `DisplayVopuOn` |
| `800a0d7c` | `VOPU_StopRtChain` | 188 |  | `_tx_thread_interrupt_control`, `VOPU_GetMode`, `VOPU_Disable`, `VOPU_CleanupWritebackBuffers` | `DisplayVopuOff`, `Go` |
| `800a0e38` | `VOPU_StopNonRtChain` | 136 |  | `_tx_thread_interrupt_control`, `VOPU_GetMode`, `VOPU_Disable` | `DisplayVopuOff` |
| `800a0ec0` | `VOPU_RunNonRtChainOnce` | 156 |  | `FnVopuNonRtLine`, `VOPU_GetMode`, `VOPU_Go`, `VOPU_Cleanup` | — |
| `800a0f5c` | `VOPU_SetBackgroundColor` | 72 | Dati: `ulBackgroundColor` | `_tx_thread_interrupt_control`, `_VOPU_SetBackGroundColor` | `DriverSetCaps` |
| `800a0fa4` | `VOPU_GetBackgroundColor` | 12 | Restituisce `ulBackgroundColor` | — | `DisplayInit`, `VOPU_SetInputParamsToDefaults`, `GdiCreateCompatibleBitmapEx`, `PipLayerCreate`, `BrowseMenuStart` |
| `800a0fb0` | `Init` | 8 | Restituisce sempre 1 | — | in tabella: `sDisplay` |
| `800a0fb8` | `On` | 444 | Dati: `pulPalCveRegisters`, `ulBgColorYuv1`, `uiFormatConvertMode` +1 | `CguClkConfig`, `DriverClocksOn`, `DriverLineTiming`, `DriverWriteCveRegs`, `DisplayGetCaps` +3 | in tabella: `sDisplay` |
| `800a1174` | `Off` | 32 | Breve; unica chiamata a `DisplayCveShutDown` | `DisplayCveShutDown` | in tabella: `sDisplay` |
| `800a1194` | `Connect` | 8 | Restituisce sempre 1 | — | in tabella: `sDisplay` |
| `800a119c` | `GetCaps` | 8 | Breve; unica chiamata a `DriverGetCaps` | `DriverGetCaps` | in tabella: `sDisplay` |
| `800a11a4` | `SetCaps` | 28 | Breve; unica chiamata a `DriverSetCaps` | `DriverSetCaps` | in tabella: `sDisplay` |
| `800a11c0` | `DisplayRegisterPal` | 72 | Dati: `guiDisplayDriverCount`, `gpsDisplays`, `sDisplay` | — | `HceRegisterTvs` |
| `800a1208` | `DriverSetPalCveReg` | 24 | Dati: `pulPalCveRegisters` | — | — |
| `800a1220` | `DriverClocksOn` | 196 |  | `CguUnitSetEnabled`, `CguClkSetEnabled` | `On`, `On`, `DisplayInit`, `Init`, `On` |
| `800a12e4` | `DriverClocksOff` | 84 |  | `DisplayCheckCgc`, `CguUnitSetEnabled`, `CguClkSetEnabled` | `IsrDisplay`, `DisplayInit`, `DisplayOtgShutDown`, `Init` |
| `800a1338` | `DriverLayersOff` | 48 | Dati: `gsLayers` | — | `IsrDisplayLine`, `DisplayOtgShutDown` |
| `800a1368` | `DriverWriteWindow` | 264 | Dati: `sLocalInput` | `_VOPU_LoadAll`, `_VOPU_SetByIndex`, `_VOPU_CommitAll` | `IsrHlRect`, `On`, `On`, `On` |
| `800a1470` | `DriverWriteReg` | 108 |  | `_tx_thread_interrupt_control`, `CguUnitSetEnabled` | `DriverSetCaps`, `LCDMtxWrite` |
| `800a14dc` | `DriverFormatConvert` | 736 | Dati: `uiTimeout.0`, `uwFormatConvertMatrix` | — | `DriverSetCaps`, `On` |
| `800a17bc` | `DriverSetCaps` | 1248 | Dati: `uiTimeout.0`, `uiEdPerform`, `ulBgColorYuv2` +2 | `CguUnitSetEnabled`, `DisplaySetFilter`, `DriverWriteReg`, `DriverFormatConvert`, `VOPU_SetBackgroundColor` | `FnVopuNonRtLine`, `FnVopuLine`, `SetCaps`, `SetCaps`, `DisplaySetCaps` +1 |
| `800a1c9c` | `DriverGetCaps` | 116 | Dati: `uiTimeout.0`, `uiEdPerform` | — | `GetCaps`, `GetCaps`, `DisplayGetCaps`, `GetCaps` |
| `800a1d10` | `DriverCalculateFrameRate` | 148 |  | `__udivdi3` | — |
| `800a1da4` | `DriverCalculateLcdMult` | 88 |  | — | `On` |
| `800a1dfc` | `DriverWriteCveRegs` | 40 |  | — | `On`, `On` |
| `800a1e24` | `DriverLineTiming` | 32 |  | — | `On`, `On`, `On` |

## Os/Display/Driver/Driver.c

1 funzioni, da `800a1e44` a `800a1e44`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800a1e44` | `DriverRegisterInfo` | 128 | Testi: `Error registering new LCD driver.`. Dati: `guiDisplayDriverCount`, `gpsDisplays` | `OsSysHaltEx` | — |

## Tra Os/Display/Driver/Driver.c e Os/Display/Display.c

5 funzioni, da `800a1ec4` a `800a1f20`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800a1ec4` | `DriverSetYUVFormat` | 20 |  | — | — |
| `800a1ed8` | `DisplayGetCurrentField` | 16 | Dati: `bOddVsync` | — | `ConfigImageLayer`, `IsrShowFirst`, `IsrShowSecond`, `Show`, `IsrHandleFirstLayerBuffer` +7 |
| `800a1ee8` | `DisplayGetInterlaced` | 36 | Dati: `gpsCurrDisplay` | — | `VopuServerMain`, `IsrDisplay`, `IsrDisplayLine`, `VOPU_Submit`, `VOPU_CalcVars` +1 |
| `800a1f0c` | `DisplayToggleVsyncCount` | 20 | Dati: `bOddVsync` | — | `IsrDisplay` |
| `800a1f20` | `IsrDisplay` | 672 | Dati: `gpsCurrDisplay`, `evDisplay`, `gsLayers` +2 | `DisplayToggleVsyncCount`, `DisplayGetInterlaced`, `DisplayGetCurrentField`, `VOPU_SetTopField`, `_tx_event_flags_get` +2 | via puntatore: `DisplayInit` |

## Os/Display/Display.c

22 funzioni, da `800a21c0` a `800a2be4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800a21c0` | `IsrDisplayHandleSeamlessBuffer` | 348 | Dati: `gsLayers`, `isrDisplayHandleSeamlessBuffer` | `VOPU_GetBuffer`, `PoolFreeEx`, `_tx_isr_suspend` | via puntatore: `DisplayInit` |
| `800a231c` | `DisplayGetHandle` | 80 | Dati: `guiDisplayDriverCount`, `gpsDisplays` | — | `DirectFastBootDisplayInit`, `AppSetParamLong`, `AppOsdGetEffectiveWindow`, `AppDisplayConnect`, `AppLoadEpsonGcpXscl` +8 |
| `800a236c` | `DlcdGetHandle` | 104 | Dati: `guiDisplayDriverCount`, `gpsDisplays` | — | `AppOsdGetEffectiveWindow`, `BrowseMovieSetDisplayWindow` |
| `800a23d4` | `DisplayRestartVsyncCount` | 12 | Azzera `bOddVsync` | — | `DisplayOn` |
| `800a23e0` | `DisplayOn` | 172 | Dati: `gpsCurrDisplay`, `uiVsyncCount` | `DisplayRestartVsyncCount`, `_tx_thread_interrupt_control` | `DirectFastBootDisplayInit`, `AppDisplayOn`, `AppSelectDisplayEx`, `MonitorCguConfigEnable` |
| `800a248c` | `DisplayOff` | 104 | Dati: `gpsCurrDisplay` | — | `Reboot`, `DirectFastBootDisplayInit`, `AppDisplayOff`, `AppSelectDisplayEx`, `MonitorCguConfigEnable` |
| `800a24f4` | `DisplaySetCaps` | 108 | Dati: `gpsCurrDisplay` | `DriverSetCaps` | `DirectDDEGammaLoad`, `AppSetParamLong`, `DisplayDacEnable`, `AppLoadDdeGamma`, `AppTuneDisplay` +6 |
| `800a2560` | `DisplayDacEnable` | 24 | Breve; unica chiamata a `DisplaySetCaps`. Dati: `gbDacEnable` | `DisplaySetCaps` | `On`, `On`, `DisplayInit`, `AppUnitsSetEnabled` |
| `800a2578` | `DisplayGetCaps` | 68 | Dati: `gpsCurrDisplay` | `DriverGetCaps` | `PowerStateStart`, `DirectFastBootLogoDrawEx`, `AppGetParamLong`, `VopuServerMain`, `IsrHlRect` +57 |
| `800a25bc` | `DisplayConnect` | 168 | Dati: `gpsCurrDisplay` | `DisplayGetCaps` | `AppDisplayConnect` |
| `800a2664` | `DisplaySwitchLockPending` | 68 | Dati: `txDisplayLock` | `_tx_semaphore_info_get` | `DisplaySwitchLock`, `BrowseMenuDoPip`, `StillPreviewMain`, `StillEncoderMain` |
| `800a26a8` | `DisplayMarkDisplaySwitching` | 112 | Dati: `uiDisplayContext` | `_tx_thread_interrupt_control` | `BrowseMenuDoPip`, `StillPreviewMain`, `AppSelectDisplayEx`, `StillEncoderMain` |
| `800a2718` | `DisplayIsOnSwitching` | 60 | Dati: `uiDisplayContext` | `_tx_thread_interrupt_control` | `BrowseMenuDoPip`, `StillPreviewMain`, `StillEncoderMain` |
| `800a2754` | `DisplayResourceLock` | 44 | Dati: `uiDisplayContext`, `txDisplayResourceMutex` | `_tx_mutex_get` | `DisplayInit`, `DisplaySwitchLock`, `AppOsdCreateBufferEx`, `AppOsdDestroyBufferEx`, `AppOsdSetDrawBuffer` +20 |
| `800a2780` | `DisplayInit` | 520 | Testi: `Display`, `ulBgColorYuv1 0x%08X`, `ulBgColorYuv2 0x%08X` +2. Dati: `evDisplay`, `guiImageLayers`, `guiLayers` +14 | `_tx_event_flags_create`, `_tx_thread_interrupt_control`, `DriverClocksOn`, `DisplayDacEnable`, `DriverClocksOff` +9 | in tabella: `sSectionInit` |
| `800a2988` | `DisplayResourceUnlock` | 40 | Dati: `uiDisplayContext`, `txDisplayResourceMutex` | `_tx_mutex_put` | `DisplaySwitchLock`, `AppOsdCreateBufferEx`, `AppOsdDestroyBufferEx`, `AppOsdSetDrawBuffer`, `AppOsdGetShowBuffer` +19 |
| `800a29b0` | `DisplaySwitchLock` | 324 | Dati: `bLockEnabled.0`, `txDisplayLock` | `DisplayResourceUnlock`, `_tx_semaphore_get`, `_tx_semaphore_put`, `DisplaySwitchLockPending`, `DisplayResourceLock` | `BrowseMenuDoPip`, `StillPreviewLDCMain`, `StillPreviewMain`, `AppSelectDisplayEx`, `BrowseScalerMain` +1 |
| `800a2af4` | `DisplayGetCurrentDisplayId` | 28 | Dati: `gpsCurrDisplay` | — | `AppOsdGetEffectiveWindow`, `AppDisplayGetCurrentType`, `AppSelectDisplayEx` |
| `800a2b10` | `DisplayIsPal` | 36 | Dati: `gpsCurrDisplay` | — | — |
| `800a2b34` | `DisplayVopuOn` | 140 | Dati: `bCgcOn` | `VOPU_SetMode`, `VOPU_RunRtChain`, `VOPU_RunNonRtChain` | `On`, `On`, `On` |
| `800a2bc0` | `DisplayVopuOff` | 36 |  | `VOPU_SetInputParamsToDefaults`, `VOPU_StopNonRtChain`, `VOPU_StopRtChain` | `IsrDisplayLine` |
| `800a2be4` | `IsrDisplayLine` | 796 | Testi: `Display Event Flag Failure`. Dati: `evDisplay` | `DisplayGetCurrentField`, `DisplayGetInterlaced`, `_tx_event_flags_get`, `DisplayVopuOff`, `_tx_event_flags_set` +2 | via puntatore: `DisplayOtgShutDown`, `DisplayCveShutDown`, `DisplayHdeShutDown` |

## Tra Os/Display/Display.c e Os/Display/Buffer.c

21 funzioni, da `800a2f00` a `800a3a0c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800a2f00` | `DisplayStartCgc` | 56 | Dati: `gpsCurrDisplay`, `bCgcOn` | — | — |
| `800a2f38` | `DisplayReadCgc` | 56 | Dati: `gpsCurrDisplay`, `ulCgc` | — | — |
| `800a2f70` | `DisplayStopCgc` | 52 | Dati: `gpsCurrDisplay`, `bCgcOn` | — | — |
| `800a2fa4` | `DisplayCheckCgc` | 64 | Dati: `bCgcOn`, `ulCgc` | — | `DriverClocksOff` |
| `800a2fe4` | `DisplayEnableSeamlessTransitions` | 16 | Dati: `gbSeamlessTransitions` | — | `AppSetParamLong` |
| `800a2ff4` | `DisplayOtgShutDown` | 284 | Dati: `evDisplay`, `isrDisplayLine` | `_tx_event_flags_get`, `_tx_event_flags_set`, `_tx_thread_interrupt_control`, `_tx_isr_register`, `_tx_isr_unregister` +2 | `Off` |
| `800a3110` | `DisplayCveShutDown` | 212 | Dati: `evDisplay`, `isrDisplayLine` | `_tx_event_flags_get`, `_tx_event_flags_set`, `_tx_thread_interrupt_control`, `_tx_isr_register`, `_tx_isr_unregister` | `Off`, `Off` |
| `800a31e4` | `DisplayHdeShutDown` | 220 | Dati: `evDisplay`, `isrDisplayLine` | `_tx_event_flags_get`, `_tx_event_flags_set`, `_tx_thread_interrupt_control`, `_tx_isr_register`, `_tx_isr_unregister` | — |
| `800a32c0` | `DisplayVopuServerHold` | 28 | Breve; unica chiamata a `VOPU_ServerHold` | `VOPU_ServerHold` | `LayerQueueDisable`, `LayerQueueRelease`, `LayerQueueFlush`, `StillVideoStart` |
| `800a32dc` | `DisplayVopuServerRelease` | 8 | Breve; unica chiamata a `VOPU_ServerRelease` | `VOPU_ServerRelease` | `LayerQueueDisable`, `LayerQueueRelease`, `LayerQueueFlush`, `StillVideoStart` |
| `800a32e4` | `DisplayResumeSeamlessIsr` | 12 | Breve; unica chiamata a `_tx_isr_resume`. Dati: `isrDisplayHandleSeamlessBuffer` | `_tx_isr_resume` | `DisplayHandleSeamless` |
| `800a32f0` | `DisplayHandleSeamless` | 116 |  | `_tx_thread_interrupt_control`, `DisplayResumeSeamlessIsr` | `FnVopuLine` |
| `800a3364` | `DisplayIsTopField` | 76 |  | `DisplayGetCurrentField` | — |
| `800a33b0` | `Init` | 632 | Dati: `uwOtgProg`, `uiDvdatRate`, `LCD_SEL_ID` +2 | `GpioGroupSelect`, `GpioGroupConfig`, `DriverClocksOn`, `DisplayGetCaps`, `DriverClocksOff` | in tabella: `sDisplay` |
| `800a3628` | `On` | 848 | Dati: `LCD_SEL_ID`, `uiFormatConvertMode`, `uwFormatConvertMatrix` +2 | `CguClkConfig`, `DriverClocksOn`, `DriverLineTiming`, `DriverCalculateLcdMult`, `DisplayGetCaps` +3 | in tabella: `sDisplay` |
| `800a3978` | `Off` | 32 | Breve; unica chiamata a `DisplayOtgShutDown` | `DisplayOtgShutDown` | in tabella: `sDisplay` |
| `800a3998` | `Connect` | 8 | Restituisce sempre 1 | — | in tabella: `sDisplay` |
| `800a39a0` | `GetCaps` | 8 | Breve; unica chiamata a `DriverGetCaps` | `DriverGetCaps` | in tabella: `sDisplay` |
| `800a39a8` | `SetCaps` | 28 | Breve; unica chiamata a `DriverSetCaps` | `DriverSetCaps` | in tabella: `sDisplay` |
| `800a39c4` | `DisplayRegisterUnipacUps051b25i` | 72 | Dati: `guiDisplayDriverCount`, `gpsDisplays`, `sDisplay` | — | `HceRegisterLcd` |
| `800a3a0c` | `LCDMtxWrite` | 56 | Dati: `uwFormatConvertMatrix` | `DriverWriteReg` | — |

## Os/Display/Buffer.c

5 funzioni, da `800a3a44` a `800a3e14`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800a3a44` | `LayerQueueCreate` | 348 | Testi: `Frame buffers for display queue`, `Free frame buffers queue` | `PoolAllocEx`, `_tx_queue_create` | `StillPreviewActive`, `Filter`, `StillVideoStart`, `BrowseScaleStart`, `StillEncoderMain` +1 |
| `800a3ba0` | `LayerQueueDestroy` | 228 |  | `_tx_queue_delete`, `PoolFreeEx`, `_tx_isr_unregister` | `StillPreviewStop`, `Filter`, `StillVideoStop`, `BrowseScaleDisplayClose`, `StillEncoderMain` +1 |
| `800a3c84` | `LayerQueuePop` | 88 |  | `_tx_queue_receive` | `StillPreviewLDCMain`, `StillPreviewFreeYUVBuffers`, `StillPreviewStop`, `Filter`, `StillVideoStop` +7 |
| `800a3cdc` | `LayerQueuePush` | 312 | Dati: `evDisplay` | `_tx_queue_send`, `_tx_event_flags_set` | `DirectBufferUnlock`, `StillPreviewAbortSequence`, `StillPreviewLDCMain`, `StillPreviewCreateYUVBuffers`, `StillPreviewActive` +7 |
| `800a3e14` | `LayerQueueEnable` | 188 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `ulFrameRate != 0` | `_tx_isr_resume`, `DisplayGetCaps`, `__udivdi3`, `__assfail` | `StillPreviewCreateYUVBuffers`, `StillPreviewActive`, `Filter`, `StillVideoStart`, `BrowseScaleStart` +3 |

## Tra Os/Display/Buffer.c e Ip/Vopu/Vopu.c

8 funzioni, da `800a3ed0` a `800a424c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800a3ed0` | `LayerQueueDisable` | 88 | Chiama tramite puntatore | `DisplayVopuServerHold`, `_tx_isr_suspend`, `DisplayVopuServerRelease` | `ConfigImageLayer`, `IsrOsd`, `StillPreviewFreeYUVBuffers`, `StillPreviewStop`, `Filter` +5 |
| `800a3f28` | `LayerQueueContinue` | 36 |  | — | `StillPreviewFreeYUVBuffers`, `StillPreviewStop`, `StillPreviewMain`, `Filter`, `StillVideoStop` +6 |
| `800a3f4c` | `LayerQueueResume` | 36 |  | — | `IfUnfreezeDisplayLayer` |
| `800a3f70` | `LayerQueueFreeze` | 20 |  | — | `IfGetDisplayTimestamp` |
| `800a3f84` | `LayerQueueRequestFreeze` | 16 |  | — | `IfFreezeDisplayLayer` |
| `800a3f94` | `LayerQueueRelease` | 312 |  | `_tx_isr_suspend`, `_tx_queue_send`, `_tx_queue_receive`, `DisplayVopuServerRelease`, `_tx_isr_resume` +1 | — |
| `800a40cc` | `LayerQueueFlush` | 384 | Dati: `evDisplay`, `txVopuIsr` | `_tx_isr_suspend`, `_tx_queue_flush`, `_tx_queue_send`, `_tx_queue_receive`, `_tx_event_flags_set` +3 | `StillPreviewFreeYUVBuffers`, `StillPreviewStop`, `Filter`, `IfGetDisplayTimestamp`, `IfFlushDisplayLayer` +5 |
| `800a424c` | `LayerResetFrameDuration` | 12 |  | — | `IfGetDisplayTimestamp` |

## Ip/Vopu/Vopu.c

28 funzioni, da `800a5aa0` a `800a96d0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800a5aa0` | `VOPU_Init` | 664 | Testi: `No such module - %d!`, `Vopu`, `txRtQueue`. Dati: `uiFirstTime.0`, `byInUse`, `byDirty` +14 | `Printf_B`, `_tx_isr_register`, `_tx_isr_unmask`, `DeinitOppClients`, `DcuClientOpen` +4 | `VOPU_InitAll` |
| `800a5d38` | `VOPU_GetInputParams` | 68 | Dati: `sTerminals`, `byCurrMode` | — | `_VOPU_LoadAll` |
| `800a5d7c` | `VOPU_SetInputParams` | 140 | Dati: `sTerminals`, `byRecalcNeeded` | `memcmp` | `_VOPU_CommitAll`, `VOPU_SetInputParamsToDefaults` |
| `800a5e08` | `VOPU_Enable` | 120 | Testi: `No such module - %d!` | `Printf_B` | `VOPU_RunRtChain`, `VOPU_RunNonRtChain` |
| `800a5e80` | `VOPU_Go` | 196 | Testi: `No such module - %d!`. Dati: `byInProgress`, `uiOppIsrCnt`, `uiOmuIsrCnt` +1 | `Printf_B` | `VOPU_RunRtChain`, `VOPU_RunNonRtChain`, `VOPU_RunNonRtChainOnce`, `Go` |
| `800a5f44` | `VOPU_GetMode` | 12 | Restituisce `byCurrMode` | — | `FnVopuNonRtLine`, `FnVopuLine`, `VOPU_RunRtChain`, `VOPU_RunNonRtChain`, `VOPU_StopRtChain` +4 |
| `800a5f50` | `VOPU_Cleanup` | 612 | Testi: `No such module - %d!`. Dati: `txVopuEvent`, `ulOppFlags`, `byActiveLayers` +12 | `Printf_B`, `_tx_event_flags_get`, `VOPU_GetMode`, `DcuClientStop` | `VOPU_RunNonRtChainOnce`, `Wait` |
| `800a61b4` | `VOPU_Disable` | 116 | Testi: `No such module - %d!` | `Printf_B` | `VOPU_StopRtChain`, `VOPU_StopNonRtChain` |
| `800a6228` | `VOPU_Destroy` | 236 | Testi: `No such module - %d!`. Dati: `hImage1Client`, `hImage1BlockClient`, `hImage2Client` +6 | `Printf_B`, `DcuClientClose` | — |
| `800a6314` | `VOPU_SetBuffer` | 388 | Testi: `No such buffer!`. Dati: `sLatchedHwBuffer2`, `sImage1`, `sImage2` +6 | `Printf_B` | `FnVopuNonRtLine`, `FnVopuLine`, `Go` |
| `800a6498` | `VOPU_GetBuffer` | 316 | Testi: `No such buffer!`. Dati: `sLatchedHwBuffer2`, `_fx_directory_free_search`, `sImage1` +7 | `Printf_B` | `FnVopuLine`, `IsrDisplayHandleSeamlessBuffer` |
| `800a65d4` | `VOPU_SetMode` | 184 | Dati: `sTerminals`, `byCurrMode`, `byOutputClientOwner` +1 | — | `DisplayVopuOn`, `Go` |
| `800a668c` | `IsrOppVsync` | 416 | Testi: `VOPU Catastrophe - can't send to message queue!`. Dati: `uiOppIsrCnt`, `byCurrMode`, `txVopuEvent` +4 | `_tx_event_flags_set`, `memset`, `_tx_queue_send`, `PoolAllocEx`, `_tx_queue_receive` +2 | via puntatore: `VOPU_Init` |
| `800a682c` | `IsrOmuVsync` | 420 | Testi: `VOPU Catastrophe - can't send to message queue!`. Dati: `uiOmuIsrCnt`, `byCurrMode`, `txVopuEvent` +4 | `_tx_event_flags_set`, `memset`, `_tx_queue_send`, `PoolAllocEx`, `_tx_queue_receive` +2 | via puntatore: `VOPU_Init` |
| `800a69d0` | `IsrOfpVsync` | 56 | Dati: `uiOfpIsrCnt`, `txVopuEvent` | `_tx_event_flags_set` | via puntatore: `VOPU_Init` |
| `800a6a08` | `OPP_IM1_PIXEL_SIZE` | 24 | Dati: `sTerminals` | — | `FnVopuNonRtLine`, `FnVopuLine`, `VOPU_HandleLine` |
| `800a6a20` | `OPP_IM2_PIXEL_SIZE` | 24 | Dati: `sTerminals` | — | `FnVopuNonRtLine`, `FnVopuLine`, `VOPU_HandleLine` |
| `800a6a38` | `VOPU_WriteOppRegs` | 3224 | Dati: `sVariables` | — | `VOPU_RunRtChain`, `VOPU_RunNonRtChain`, `VOPU_Submit` |
| `800a76d0` | `VOPU_WriteOmuRegs` | 2584 | Dati: `sVariables` | — | `VOPU_RunRtChain`, `VOPU_RunNonRtChain`, `VOPU_Submit` |
| `800a80e8` | `VOPU_WriteOfpRegs` | 160 | Dati: `sVariables` | — | `VOPU_RunRtChain`, `VOPU_Submit` |
| `800a8188` | `VOPU_Submit` | 3592 | Testi: `No such module - %d!`, `VOPU Catastrophe - can't find first message!`. Dati: `byCurrMode`, `sImage1`, `sImage2` +29 | `Printf_B`, `VOPU_WriteOppRegs`, `VOPU_WriteOmuRegs`, `VOPU_GetMode`, `memset` +10 | `VOPU_NonRtLine`, `VOPU_HandleLine` |
| `800a8f90` | `VOPU_NonRtLine` | 164 | Dati: `byCurrMode`, `txVopuEvent` | `VOPU_Submit`, `_tx_event_flags_set` | `FnVopuNonRtLine`, `Go` |
| `800a9034` | `VOPU_HandleLine` | 756 | Testi: `VOPU Catastrophe - can't send to message queue!`. Dati: `byCurrMode`, `sNewMessage`, `sVariables` +6 | `memset`, `OPP_IM1_PIXEL_SIZE`, `OPP_IM2_PIXEL_SIZE`, `_tx_queue_send`, `VOPU_Submit` +5 | `VopuServerMain`, `Go` |
| `800a9328` | `VOPU_CalcVars` | 472 | Dati: `byRecalcNeeded`, `sVariables`, `sTerminals` +1 | `doTheExcel`, `DisplayGetInterlaced` | `_VOPU_CommitAll`, `VOPU_RunRtChain`, `VOPU_RunNonRtChain` |
| `800a9500` | `VOPU_SetInputParamsToDefaults` | 152 | Testi: `VOPU: Over precision!!!` | `VOPU_GetBackgroundColor`, `VOPU_SetInputParams` | `VOPU_InitAll`, `DisplayVopuOff` |
| `800a9598` | `_VOPU_SetActiveLayers` | 152 | Dati: `byActiveLayers` | — | `FnVopuNonRtLine`, `FnVopuLine`, `Go` |
| `800a9630` | `VOPU_CleanupWritebackBuffers` | 160 | Dati: `ppbyLastBuffer`, `uiLastBufferIndex` | `PoolFreeEx` | `VOPU_StopRtChain` |
| `800a96d0` | `VOPU_CreateDummyFrame` | 304 | Dati: `sNewMessage`, `sTerminals`, `uiLastBufferIndex` +3 | `memset`, `PoolAllocEx`, `_tx_queue_send` | `VOPU_RunRtChain` |

## Tra Ip/Vopu/Vopu.c e Ip/Vopu/AutoExcel.c

19 funzioni, da `800a9800` a `800a9b78`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800a9800` | `OFP_PIXEL_SIZE` | 8 | Restituisce sempre 3 | — | — |
| `800a9808` | `OMU_PIXEL_SIZE` | 24 | Dati: `sTerminals` | — | — |
| `800a9820` | `OSD_PIXEL_SIZE` | 40 | Dati: `sTerminals` | — | — |
| `800a9848` | `VOPU_SetTopField` | 12 | Imposta `bTopField` | — | `IsrDisplay` |
| `800a9854` | `VOPU_GetTopField` | 12 | Restituisce `bTopField` | — | — |
| `800a9860` | `VOPU_SetVerScale` | 20 | Dati: `uiMif2Numerator`, `uiMif2Denominator` | — | `FnVopuNonRtLine`, `FnVopuLine` |
| `800a9874` | `VOPU_SetFirstBuffer` | 12 | Imposta `bFirstBuffer` | — | `Show` |
| `800a9880` | `_VOPU_SetBackGroundColor` | 36 | Dati: `sTerminals`, `sVariables` | — | `VOPU_SetBackgroundColor` |
| `800a98a4` | `VOPU_SetNormalMode` | 20 | Dati: `bNormalMode` | — | `AppSetVopuMode` |
| `800a98b8` | `power` | 68 |  | — | `doTheExcel` |
| `800a98fc` | `minOverArray` | 84 |  | — | `doTheExcel` |
| `800a9950` | `maxOverArray` | 84 |  | — | `doTheExcel` |
| `800a99a4` | `sumOverArray` | 80 |  | — | `doTheExcel` |
| `800a99f4` | `andOverArgs` | 76 |  | — | — |
| `800a9a40` | `orOverArgs` | 80 |  | — | — |
| `800a9a90` | `minOverArgsInt` | 84 |  | — | — |
| `800a9ae4` | `maxOverArgsInt` | 84 |  | — | — |
| `800a9b38` | `sumOverArgsInt` | 64 |  | — | — |
| `800a9b78` | `mulFixFix` | 28 |  | — | — |

## Ip/Vopu/AutoExcel.c

1 funzioni, da `800a9b94` a `800a9b94`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800a9b94` | `divFixFix` | 180 | Testi: `VOPU: Over precision!!!`. Dati: `bNormalMode` | `OsSysHaltEx`, `__divdi3` | `doTheExcel` |

## Tra Ip/Vopu/AutoExcel.c e Ip/Vopu/VOPUExcelFixPt.c

3 funzioni, da `800a9c48` a `800a9dac`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800a9c48` | `minOverArrayFloat` | 180 |  | `__fixunssfsi`, `__ltsf2` | — |
| `800a9cfc` | `maxOverArrayFloat` | 176 |  | `__fixunssfsi`, `__gtsf2` | — |
| `800a9dac` | `sumOverArrayFloat` | 144 |  | `__fixunssfsi`, `__addsf3` | — |

## Ip/Vopu/VOPUExcelFixPt.c

1 funzioni, da `800a9e3c` a `800a9e3c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800a9e3c` | `doTheExcelInit` | 92 | Dati: `psVopuData` | `PoolAllocEx` | `doTheExcel` |

## Tra Ip/Vopu/VOPUExcelFixPt.c e Os/Fs/Fx/fx\_fwb.c

1 funzioni, da `800a9e98` a `800a9e98`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800a9e98` | `doTheExcel` | 78728 | Dati: `psVopuData`, `StripID` | `doTheExcelInit`, `divFixFix`, `memset`, `minOverArray`, `power` +2 | `VOPU_CalcVars` |

## GDI: primitive grafiche

12 funzioni, da `800da888` a `800db75c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800da888` | `SetPixel` | 60 |  | — | in tabella: `sDcOsd8` |
| `800da8c4` | `GetPixel` | 68 |  | — | in tabella: `sDcOsd8` |
| `800da908` | `FillRect` | 248 |  | `memset` | in tabella: `sDcOsd8` |
| `800daa00` | `FloodFill` | 172 |  | — | in tabella: `sDcOsd8` |
| `800daaac` | `DrawLine` | 576 |  | `memset` | in tabella: `sDcOsd8` |
| `800dacec` | `BlitFont` | 552 |  | — | in tabella: `sDcOsd8` |
| `800daf14` | `StretchBlitFont` | 752 |  | — | in tabella: `sDcOsd8` |
| `800db204` | `SelectPalette` | 8 | Vuota: non fa nulla | — | in tabella: `sDcOsd8` |
| `800db20c` | `Blit` | 588 |  | `memmove` | in tabella: `sDcOsd8` |
| `800db458` | `StretchBlit` | 572 |  | — | in tabella: `sDcOsd8` |
| `800db694` | `Flip` | 200 |  | — | in tabella: `sDcOsd8` |
| `800db75c` | `DrawPoly` | 240 |  | — | in tabella: `sDcOsd8` |

## Os/Gdi/FileFormat/Zbm.c

4 funzioni, da `800db84c` a `800dbfe8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800db84c` | `GdiLoadZbmEx` | 1232 |  | `memset`, `_fx_directory_information_get`, `PoolAllocEx`, `_fx_file_open`, `_fx_file_read` +4 | `GdiDrawZbm`, `DirectLoadBitmapEx` |
| `800dbd1c` | `GdiDrawZbmEx` | 576 | Chiama tramite puntatore | `GdiMapAllPoints`, `GdiMapOriginPoints`, `GdiMapVirtualCoord`, `GdiMapInvisibleFrame`, `GdiFlipRect` +3 | `GdiDrawZbm`, `GdiDrawZbmBuffer`, `DirectDrawBitmap`, `DirectDrawBitmapEx` |
| `800dbf5c` | `GdiDrawZbm` | 140 |  | `GdiLoadZbmEx`, `GdiDrawZbmEx`, `GdiDeleteBitmap` | `AppOsdDrawFile` |
| `800dbfe8` | `GdiParseZbmBuffer` | 876 |  | `memset`, `memcpy`, `PoolAllocEx`, `GdiCreateBitmapEx`, `CPU_FlushDCacheRegion` | `GdiDrawZbmBuffer` |

## Tra Os/Gdi/FileFormat/Zbm.c e Os/Gdi/Gdi.c

43 funzioni, da `800dc354` a `800df1e0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800dc354` | `GdiDrawZbmBuffer` | 120 |  | `GdiParseZbmBuffer`, `GdiDrawZbmEx`, `GdiDeleteBitmap` | `DirectDrawBitmapBuffer` |
| `800dc3cc` | `GdiStringLength` | 100 |  | `strlen` | `GdiTextOut`, `GdiDrawText`, `GdiGetTextExtentPoint`, `GdiGetTextRect` |
| `800dc430` | `GdiSetDoubleByte` | 24 |  | — | `GdiSetDoubleByteByZst`, `GdiGetTextExtentPointById`, `GdiTextOutId`, `GdiDrawTextId` |
| `800dc448` | `GdiSetDoubleByteByZst` | 44 |  | `GdiSetDoubleByte` | `GdiGetTextExtentPointById`, `GdiTextOutId`, `GdiDrawTextId` |
| `800dc474` | `ConvertDBTextEncodeFormat` | 2548 | Testi: `UNICODE`, `GBK`, `Hangual` | `strcmp`, `memset`, `strlen`, `strcpy` | `GdiTextOutDB` |
| `800dce68` | `GdiTextOutDB` | 916 | Testi: `Incorrect database font format`, `Unable to recognize the text decode format value…`, `UNICODE` +5. Dati: `ulParamZLightLTable` | `GdiMapAllPoints`, `Printf_B`, `ConvertDBTextEncodeFormat`, `strcmp`, `strcpy` +1 | `AppDBTextOut` |
| `800dd1fc` | `GdiTextOut` | 252 | Chiama tramite puntatore | `GdiMapAllPoints`, `CPU_FlushDCacheRegion`, `GdiStringLength` | `GdiTextOutId`, `AppOsdTextOut`, `AppGrDrawText`, `MonitorGStabilizerCapture`, `MonitorTranscoderCapture` |
| `800dd2f8` | `GdiDrawText` | 516 | Chiama tramite puntatore | `GdiMapAllPoints`, `CPU_FlushDCacheRegion`, `GdiStringLength` | `GdiDrawTextId`, `AppOsdDrawText`, `IndexSelect`, `IndexDrawScreen`, `StillCaptureStampDateEx` +3 |
| `800dd4fc` | `GdiGetTextExtentPoint` | 144 | Chiama tramite puntatore | `GdiStringLength` | `GdiGetTextExtentPointById`, `DirectGetTextExtent`, `StillCaptureStampDateQuickPreview` |
| `800dd58c` | `GdiGetTextExtentPointById` | 204 |  | `GdiSetDoubleByteByZst`, `GdiGetTextExtentPoint`, `GdiSetDoubleByte` | `DirectGetTextExtentById` |
| `800dd658` | `GdiTextOutId` | 224 |  | `GdiSetDoubleByteByZst`, `GdiTextOut`, `GdiSetDoubleByte` | `AppOsdTextOutId`, `AppGrDrawTextId` |
| `800dd738` | `GdiDrawTextId` | 228 |  | `GdiSetDoubleByteByZst`, `GdiDrawText`, `GdiSetDoubleByte` | `AppOsdDrawTextId` |
| `800dd81c` | `GdiGetTextRect` | 400 | Chiama tramite puntatore | `GdiStringLength` | `GetDateStampRect`, `GetDateStampRectLdc` |
| `800dd9ac` | `FillRect` | 64 | Chiama tramite puntatore | — | `DrawFrame`, `GdiDrawFilledRoundFrame`, `GdiDrawRoundFrame`, `GdiFillRect`, `GdiDrawRectFrame` |
| `800dd9ec` | `DrawFrame` | 280 |  | `GdiCopyRect`, `FillRect`, `GdiDeflateRect` | `GdiDrawFrame`, `GdiDrawRectFrame` |
| `800ddb04` | `GdiInvertRect` | 8 | Vuota: non fa nulla | — | — |
| `800ddb0c` | `GdiMoveTo` | 40 |  | — | — |
| `800ddb34` | `GdiMapVirtualCoord` | 124 |  | — | `GdiDrawZbmEx`, `GdiMapVirtualPoint`, `GdiDrawFilledCircle`, `GdiDrawCircle`, `GdiSelectFont` +10 |
| `800ddbb0` | `GdiScaleByInvisibleFrame` | 92 |  | — | `GdiDrawFilledCircle`, `GdiDrawCircle`, `GdiSelectFont`, `GdiSetTextCharacterExtra`, `GdiSetTextSize` +3 |
| `800ddc0c` | `DrawFilledCircle` | 352 | Chiama tramite puntatore | — | `GdiDrawFilledRoundFrame`, `GdiDrawFilledCircle` |
| `800ddd6c` | `GdiMapColor` | 108 |  | — | — |
| `800dddd8` | `GdiMapOriginPoints` | 84 |  | — | `GdiDrawZbmEx`, `GdiMapAllPoints`, `GdiDrawPngEx` |
| `800dde2c` | `GdiFlipRect` | 112 |  | — | `GdiDrawZbmEx`, `GdiMapAllPoints`, `FntDrawText`, `FntDrawTextEx`, `FntDrawText` +2 |
| `800dde9c` | `GdiMapInvisibleFrame` | 172 |  | — | `GdiDrawZbmEx`, `GdiMapAllPoints`, `GdiDrawPngEx` |
| `800ddf48` | `GdiMapVirtualCoordInv` | 76 |  | — | `GdiDrawZbmEx`, `GdiGetDeviceCaps`, `GdiDrawPngEx`, `GdiDrawJpeg`, `AppGrDrawAlpha` |
| `800ddf94` | `GdiMapVirtualPoint` | 80 |  | `GdiMapVirtualCoord` | `GdiMapVirtualPoints` |
| `800ddfe4` | `GdiMapVirtualPoints` | 124 |  | `GdiMapVirtualPoint` | `GdiMapAllPoints` |
| `800de060` | `GdiFlipCoord` | 72 |  | — | `GdiFlipPoints` |
| `800de0a8` | `GdiFlipPoints` | 128 |  | `GdiFlipCoord` | `GdiMapAllPoints` |
| `800de128` | `GdiMapAllPoints` | 256 |  | `GdiMapOriginPoints`, `GdiMapVirtualPoints`, `GdiMapInvisibleFrame`, `GdiFlipPoints`, `GdiFlipRect` | `GdiDrawZbmEx`, `GdiTextOutDB`, `GdiTextOut`, `GdiDrawText`, `GdiStretchBlt` +17 |
| `800de228` | `GdiStretchBlt` | 260 | Chiama tramite puntatore | `GdiMapAllPoints`, `CPU_FlushDCacheRegion` | — |
| `800de32c` | `GdiBitBlt` | 228 | Chiama tramite puntatore | `GdiMapAllPoints`, `CPU_FlushDCacheRegion` | — |
| `800de410` | `GdiDrawFilledRoundFrame` | 468 |  | `GdiSetRect`, `GdiMapAllPoints`, `DrawFilledCircle`, `FillRect`, `CPU_FlushDCacheRegion` | `AppOsdDrawShape`, `AppGrDrawShape` |
| `800de5e4` | `GdiDrawRoundFrame` | 1132 | Chiama tramite puntatore | `GdiSetRect`, `GdiMapAllPoints`, `FillRect`, `CPU_FlushDCacheRegion`, `GdiInflateRect` | `AppOsdDrawShape`, `AppGrDrawShape` |
| `800dea50` | `GdiDrawFilledCircle` | 176 |  | `GdiMapAllPoints`, `GdiMapVirtualCoord`, `GdiScaleByInvisibleFrame`, `DrawFilledCircle`, `CPU_FlushDCacheRegion` | `AppOsdDrawShape`, `AppGrDrawShape` |
| `800deb00` | `GdiDrawCircle` | 688 | Chiama tramite puntatore | `GdiMapAllPoints`, `GdiMapVirtualCoord`, `GdiScaleByInvisibleFrame`, `CPU_FlushDCacheRegion` | `AppOsdDrawShape`, `AppGrDrawShape` |
| `800dedb0` | `GdiFloodFill` | 296 | Chiama tramite puntatore | `GdiMapAllPoints`, `CPU_FlushDCacheRegion` | — |
| `800deed8` | `GdiFillRect` | 156 |  | `GdiMapAllPoints`, `FillRect`, `CPU_FlushDCacheRegion` | `AppOsdDrawShape`, `AppOsdCleanup`, `IndexDrawScreen`, `BrowseMenuStart`, `AppGrDrawShape` |
| `800def74` | `GdiDrawFrame` | 176 |  | `GdiCopyRect`, `GdiMapAllPoints`, `DrawFrame`, `CPU_FlushDCacheRegion` | `PipDrawRect`, `AppOsdDrawShape`, `IndexSelect`, `AppGrDrawShape` |
| `800df024` | `GdiDrawRectFrame` | 228 |  | `GdiSetRect`, `GdiMapAllPoints`, `DrawFrame`, `GdiDeflateRect`, `FillRect` +1 | `AppOsdDrawShape`, `AppGrDrawShape` |
| `800df108` | `GdiGetPixel` | 76 | Chiama tramite puntatore | `GdiMapAllPoints` | — |
| `800df154` | `GdiSetPixel` | 140 | Chiama tramite puntatore | `GdiMapAllPoints`, `CPU_FlushDCacheRegion` | `AppGrDrawGraphics` |
| `800df1e0` | `GdiScaleByInvisibleFrameInv` | 84 |  | — | `GdiDrawZbmEx`, `GdiDrawPngEx`, `GdiDrawJpeg`, `AppGrDrawAlpha` |

## Os/Gdi/Gdi.c

3 funzioni, da `800df234` a `800df918`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800df234` | `ResizeScanTable` | 472 |  | `PoolAllocEx`, `PoolFreeEx` | `ScanLinePoints`, `GdiDrawPoly` |
| `800df40c` | `ScanLinePoints` | 1292 |  | `ResizeScanTable` | `GdiDrawPoly` |
| `800df918` | `GdiDrawPoly` | 1448 | Dati: `sScanTable.0` | `GdiMapAllPoints`, `PoolFreeEx`, `PoolAllocEx`, `ScanLinePoints`, `CPU_FlushDCacheRegion` +1 | `DrawThickLine`, `AppGrDrawGraphics` |

## Tra Os/Gdi/Gdi.c e Os/Gdi/FileFormat/Zst.c

4 funzioni, da `800dfec0` a `800e037c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800dfec0` | `DrawThickLine` | 648 |  | `__floatsidf`, `sqrt`, `__gtdf2`, `__divdf3`, `__muldf3` +4 | `GdiDrawLine`, `GdiLineTo` |
| `800e0148` | `GdiDrawLine` | 256 | Chiama tramite puntatore | `DrawThickLine`, `CPU_FlushDCacheRegion`, `GdiMapAllPoints` | `AppGrDrawGraphics` |
| `800e0248` | `GdiLineTo` | 308 | Chiama tramite puntatore | `DrawThickLine`, `CPU_FlushDCacheRegion`, `GdiMapAllPoints` | — |
| `800e037c` | `GdiSetOsdTransparentOpaque` | 56 | Dati: `sDcOsd8` | — | `AppSetParamLong` |

## Os/Gdi/FileFormat/Zst.c

2 funzioni, da `800e03b4` a `800e043c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800e03b4` | `GdiFreeZst` | 136 |  | `PoolFreeEx` | `GdiLoadZstFile`, `AppLoadStringFile`, `AppGrStringPreLoadConfig`, `AppGrPreLoadStringFile`, `AppGrUsePreLoadedString` |
| `800e043c` | `GdiLoadZstFile` | 816 | Dati: `GraphGetEvent` | `memset`, `_fx_directory_information_get`, `PoolAllocEx`, `_fx_file_open`, `_fx_file_read` +4 | `AppLoadStringFile`, `AppGrPreLoadStringFile` |

## Tra Os/Gdi/FileFormat/Zst.c e Os/Gdi/Display.c

2 funzioni, da `800e076c` a `800e0774`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800e076c` | `GdiSetPreloadStatus` | 8 |  | — | `AppLoadStringFile`, `AppGrPreLoadStringFile` |
| `800e0774` | `GdiGetPreloadStatus` | 8 |  | — | `AppLoadStringFile`, `AppGrUsePreLoadedString` |

## Os/Gdi/Display.c

6 funzioni, da `800e077c` a `800e096c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800e077c` | `GdiCreateDisplayContextEx` | 140 |  | `PoolAllocEx` | `PipLayerCreate`, `PipLayerCustomCreate`, `PipDrawRect`, `AppOsdCreateBufferEx`, `AppOsdScaleSetMode` +13 |
| `800e0808` | `GdiCopyDisplayContext` | 76 |  | — | `AppOsdDuplicateBuffer`, `AppOsdDuplicateAttr`, `AppOsdStretchToDisplay`, `StillCaptureStampDateEx` |
| `800e0854` | `GdiDeleteDisplayContext` | 140 |  | `PipLayerClearSavedDisplayContext`, `PoolFreeEx`, `GdiDeleteBitmap` | `PipLayerDestroy`, `PipDrawRect`, `AppOsdDestroyBufferEx`, `AppOsdDeleteBuffers`, `BrowseIndexEnd` +10 |
| `800e08e0` | `GdiGetDisplayContext` | 132 |  | `PoolAllocEx` | `GdiBeginPaint` |
| `800e0964` | `GdiGetDisplayMemoryBuffer` | 8 |  | — | `AppOsdSelectDisplayContext`, `IndexSelect`, `BrowseIndexDisplayScreen`, `IndexDrawScreen`, `BrowseMenuShowBuffer` +2 |
| `800e096c` | `GdiReleaseDisplayContext` | 44 | Breve; unica chiamata a `PoolFreeEx` | `PoolFreeEx` | `GdiEndPaint` |
