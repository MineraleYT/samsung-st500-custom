# Displays and drawing: functions, part 1 of 2

[Home](../README.md) · [Displays and drawing](README.md) · [next](funzioni-02.md)

## Os/Display/VopuDisplay.c

42 functions, `80096bb8` to `8009970c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80096bb8` | `VOPU_ServerHold` | 300 | Texts: `Failed assertion '%s' at line %d of '%s'.`, `(ulActualFlags & EVENT_DISPLAY_VOPU_SERVER_IDLE)…`. Data: `uiVopuServerHoldCounter`, `ptxVopuServerThread`, `txVopuIsr` +1 | `_tx_thread_interrupt_control`, `_tx_thread_identify`, `_tx_isr_suspend`, `_tx_event_flags_get`, `__assfail` | `SetFrameBuffer`, `Move`, `Hold`, `SetBlending`, `HoldOsd` +2 |
| `80096ce4` | `VOPU_ServerRelease` | 124 | Data: `uiVopuServerHoldCounter`, `txVopuIsr`, `evDisplay` | `_tx_thread_interrupt_control`, `_tx_isr_resume`, `_tx_event_flags_set` | `SetFrameBuffer`, `Move`, `Release`, `SetBlending`, `ReleaseOsd` +2 |
| `80096d60` | `IsrVopuLine` | 160 | Data: `evDisplay`, `uiTimeBefore` | `_tx_counter_get`, `_tx_event_flags_get`, `_tx_event_flags_set` | via pointer: `VOPU_RegisterIsr` |
| `80096e00` | `InitLayer` | 148 |  | `memset`, `PoolAllocEx` | `VOPU_InitDisplay` |
| `80096e94` | `ConfigImageData` | 252 |  | `_tx_thread_interrupt_control`, `memcmp` | `ConfigImageLayer` |
| `80096f90` | `VOPU_InitDisplay` | 164 | Data: `gsProcFirstImage`, `gsProcOsd`, `gsProcSecondImage` | `InitLayer`, `VOPU_RegisterIsr` | `DisplayInit` |
| `80097034` | `ConfigImageLayer` | 864 | Texts: `%s`, `Display - skip frame`. Data: `gpsCurrDisplay`, `_libc_data`, `gsLayers` +2 | `_tx_queue_receive`, `fprintf`, `_tx_queue_send`, `DisplayGetCurrentField`, `ConfigImageData` +2 | `FnVopuNonRtLine`, `FnVopuLine` |
| `80097394` | `FnVopuNonRtLine` | 2056 | Data: `sLocalInput`, `gsProcHlRect3`, `sDramWriteback` | `VOPU_GetMode`, `_VOPU_LoadAll`, `_VOPU_SetByIndex`, `ConfigImageLayer`, `_VOPU_CommitAll` +9 | `FnVopuLine`, `VOPU_RunNonRtChainOnce` |
| `80097b9c` | `FnVopuLine` | 1948 | Data: `sLocalInput`, `sDramWriteback` | `FnVopuNonRtLine`, `_VOPU_LoadAll`, `_VOPU_SetByIndex`, `ConfigImageLayer`, `_VOPU_CommitAll` +11 | `VopuServerMain` |
| `80098338` | `VopuServerMain` | 340 | Data: `evDisplay`, `gulChipFreq`, `uiTimeBefore` +1 | `_tx_event_flags_set`, `_tx_event_flags_get`, `FnVopuLine`, `_tx_thread_interrupt_control`, `_tx_counter_get` +3 | via pointer: `VOPU_RegisterIsr` |
| `8009848c` | `IsrShowFirst` | 268 | Data: `gpsCurrDisplay`, `gsLayers`, `guiImageLayers` +1 | `_tx_isr_suspend`, `DisplayGetCurrentField` | via pointer: `VOPU_RegisterIsr` |
| `80098598` | `IsrShowSecond` | 248 | Data: `gpsCurrDisplay`, `gsLayers`, `guiImageLayers` +1 | `_tx_isr_suspend`, `DisplayGetCurrentField` | via pointer: `VOPU_RegisterIsr` |
| `80098690` | `SetLayerData` | 108 |  | — | `SetFrameBuffer`, `Move`, `Release`, `SetBlending` |
| `800986fc` | `SetFrameBuffer` | 312 | Data: `evDisplay` | `VOPU_ServerHold`, `_tx_event_flags_set`, `SetLayerData`, `VOPU_ServerRelease` | in a table: `gsProcFirstImage`, `gsProcSecondImage` |
| `80098834` | `Move` | 140 | Data: `evDisplay` | `VOPU_ServerHold`, `_tx_event_flags_set`, `SetLayerData`, `VOPU_ServerRelease` | in a table: `gsProcFirstImage`, `gsProcSecondImage` |
| `800988c0` | `Show` | 216 | Data: `gsLayers`, `evDisplay` | `_tx_isr_suspend`, `_tx_event_flags_set`, `_tx_isr_resume`, `DisplayGetCurrentField`, `VOPU_SetFirstBuffer` | in a table: `gsProcFirstImage`, `gsProcSecondImage` |
| `80098998` | `Hold` | 84 | Data: `evDisplay` | `VOPU_ServerHold`, `_tx_isr_suspend`, `_tx_event_flags_set` | in a table: `gsProcFirstImage`, `gsProcSecondImage` |
| `800989ec` | `Release` | 60 |  | `SetLayerData`, `VOPU_ServerRelease`, `_tx_isr_resume` | in a table: `gsProcFirstImage`, `gsProcSecondImage` |
| `80098a28` | `SetPalette` | 8 | Always returns 0 | — | in a table: `gsProcFirstImage`, `gsProcSecondImage` |
| `80098a30` | `GetScaleRatio` | 128 |  | `DcuGetScaleRatio` | in a table: `gsProcFirstImage`, `gsProcSecondImage` |
| `80098ab0` | `SetBlending` | 196 | Data: `evDisplay` | `VOPU_ServerHold`, `VOPU_ServerRelease`, `_tx_event_flags_set`, `SetLayerData` | in a table: `gsProcOsd`, `gsProcSecondImage` |
| `80098b74` | `IsrHandleFirstLayerBuffer` | 232 | Data: `gpsCurrDisplay`, `gsLayers` | `DisplayGetCurrentField`, `_tx_queue_send` | via pointer: `FirstLayerQueueCreate` |
| `80098c5c` | `IsrHandleSecondLayerBuffer` | 232 | Data: `gpsCurrDisplay`, `gsLayers` | `DisplayGetCurrentField`, `_tx_queue_send` | via pointer: `SecondLayerQueueCreate` |
| `80098d44` | `FirstLayerQueueCreate` | 132 |  | `PoolAllocEx`, `_tx_isr_register` | in a table: `gsProcFirstImage` |
| `80098dc8` | `SecondLayerQueueCreate` | 132 |  | `PoolAllocEx`, `_tx_isr_register` | in a table: `gsProcSecondImage` |
| `80098e4c` | `InitFirstImage` | 8 | Always returns 1 | — | in a table: `gsProcFirstImage` |
| `80098e54` | `InitSecondImage` | 8 | Always returns 1 | — | in a table: `gsProcSecondImage` |
| `80098e5c` | `DeinitOppClients` | 156 | Data: `gsLayers` | `DcuClientClose` | `VOPU_Init` |
| `80098ef8` | `DeinitOmuClients` | 92 | Data: `gsLayers` | `DcuClientClose` | `VOPU_Init` |
| `80098f54` | `IsrOsd` | 504 | Texts: `%s`, `Osd - skip frame`. Data: `gpsCurrDisplay`, `gsLayers`, `_libc_data` +2 | `_tx_queue_receive`, `fprintf`, `_tx_queue_send`, `DisplayGetCurrentField`, `_tx_isr_suspend` +2 | via pointer: `InitOsd` |
| `8009914c` | `IsrOsdShow` | 188 | Data: `gpsCurrDisplay`, `gsLayers`, `guiLayers` | `_tx_isr_suspend`, `DisplayGetCurrentField` | via pointer: `VOPU_RegisterIsr`, `InitOsd` |
| `80099208` | `IsrOsdBufferDisplay` | 232 | Data: `gpsCurrDisplay`, `gsLayers` | `DisplayGetCurrentField`, `_tx_queue_send` | via pointer: `OsdQueueCreate` |
| `800992f0` | `InitOsd` | 224 | Data: `gsLayers`, `gsProcOsd` | `memset`, `PoolAllocEx`, `DcuClientOpen`, `_tx_isr_register` | in a table: `gsProcOsd` |
| `800993d0` | `SetOsdLayerData` | 36 |  | — | `SetOsdFrameBuffer`, `MoveOsd`, `ReleaseOsd` |
| `800993f4` | `SetOsdFrameBuffer` | 268 | Data: `evDisplay` | `_tx_isr_suspend`, `_tx_event_flags_set`, `SetOsdLayerData`, `_tx_isr_resume` | in a table: `gsProcOsd` |
| `80099500` | `MoveOsd` | 140 | Data: `evDisplay` | `_tx_isr_suspend`, `_tx_event_flags_set`, `SetOsdLayerData`, `_tx_isr_resume` | in a table: `gsProcOsd` |
| `8009958c` | `ShowOsd` | 128 | Data: `evDisplay` | `_tx_isr_suspend`, `_tx_event_flags_set`, `_tx_isr_resume` | in a table: `gsProcOsd` |
| `8009960c` | `HoldOsd` | 88 | Data: `evDisplay` | `VOPU_ServerHold`, `_tx_isr_suspend`, `_tx_event_flags_set` | in a table: `gsProcOsd` |
| `80099664` | `ReleaseOsd` | 68 |  | `SetOsdLayerData`, `VOPU_ServerRelease`, `_tx_isr_resume` | in a table: `gsProcOsd` |
| `800996a8` | `SetOsdPalette` | 92 | Data: `ulOsdLutYuv` | — | in a table: `gsProcOsd` |
| `80099704` | `GetOsdScaleRatio` | 8 | Always returns 0 | — | in a table: `gsProcOsd` |
| `8009970c` | `OsdQueueCreate` | 152 |  | `PoolAllocEx`, `memset`, `_tx_isr_register` | in a table: `gsProcOsd` |

## Between Os/Display/VopuDisplay.c and Os/Display/Driver/Hd/CecSm.c

8 functions, `800997a4` to `8009a0a8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800997a4` | `DisplaySetFilter` | 284 | Texts: `No such filter!`. Data: `sLocalInput` | `VOPU_ServerHold`, `_VOPU_LoadAll`, `Printf_B`, `VOPU_ServerRelease`, `_VOPU_SetByIndex` +1 | `DriverSetCaps` |
| `800998c0` | `CecGenericPwmTimerIsr` | 60 | Data: `hCec` | `CecSfwPostEventAtPos` | via pointer: `CecCommonExit`, `CecIdleEnter`, `CecReceiveOnTimer` +3 |
| `800998fc` | `CecGenericGpioIsr` | 24 | Short; only call is to `CecSfwPostEventAtPos`. Data: `hCec` | `CecSfwPostEventAtPos` | via pointer: `CecInitEnter` |
| `80099914` | `CecPwmCfgSendSeq` | 992 | Texts: `CecPwmCfgSendSeq`, `_Enter`, `: %u [%u]` +2. Data: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `PwmTimerAdd`, `PwmTimerExecuteSeq` | `CecSendEnter`, `CecSendOnTimer` |
| `80099cf4` | `CecRspQueueAdd` | 472 | Texts: `CecRspQueueAdd`, `_Enter`, `[%u]` +2. Data: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get` | `CecHandleFrameReceived` |
| `80099ecc` | `CecRspQueueGet` | 452 | Texts: `CecRspQueueGet`, `_Enter`, `[%u]` +2. Data: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `memmove` | `CecHandleFrameSent`, `CecHandleFrameRejected`, `CecSendEnter` |
| `8009a090` | `CecLogAddrTableGetCurrAddr` | 24 |  | — | `CecHandleFrameRejected`, `CecInitHandleHdmiOn` |
| `8009a0a8` | `CecLogAddrTableMarkCurrBusy` | 24 |  | — | `CecHandleFrameSent`, `CecHandleFrameRejected` |

## Os/Display/Driver/Hd/CecSm.c

5 functions, `8009a0c0` to `8009a7c4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8009a0c0` | `CecRegCmdListAdd` | 440 | Texts: `CecRegCmdListAdd`, `_Enter`, `[%u]` +2. Data: `hCecDbgFuncs`, `ulParamZLightLTable`, `hRegCmdList` +1 | `_tx_counter_get`, `PoolAllocEx`, `ListAddTail` | `CecRegisterCmd` |
| `8009a278` | `CecRegCmdListGet` | 384 | Texts: `CecRegCmdListGet`, `_Enter`, `[%u]` +1. Data: `hRegCmdList`, `hCecDbgFuncs`, `ulParamZLightLTable` +1 | `ListGetHead`, `_tx_counter_get`, `ListGetNext` | `CecHandleFrameReceived` |
| `8009a3f8` | `CecHandleFrameReceived` | 564 | Texts: `CecHandleFrameReceived`, `_Enter`, `: %u [%u]` +2. Data: `hCecDbgFuncs`, `gulChipFreq`, `pbyInternalError` | `_tx_counter_get`, `CecSfwChangeState`, `CecRegCmdListGet`, `CecRspQueueAdd`, `_tx_event_flags_set` | `CecReceiveOnTimer`, `CecReceiveOnGpioInterrupt` |
| `8009a62c` | `CecRegCmdListDelete` | 408 | Texts: `CecRegCmdListGet`, `_Enter`, `[%u]` +1. Data: `hRegCmdList`, `hCecDbgFuncs`, `ulParamZLightLTable` +1 | `ListGetHead`, `_tx_counter_get`, `ListGetNext`, `ListRemove` | `CecUnregisterCmd` |
| `8009a7c4` | `CecRegCmdListClean` | 400 | Texts: `CecRegCmdListClean`, `_Enter`, `[%u]` +1. Data: `hRegCmdList`, `hCecDbgFuncs`, `gulChipFreq` +1 | `ListGetHead`, `_tx_counter_get`, `ListGetNext`, `PoolFreeEx`, `ListReset` | — |

## Between Os/Display/Driver/Hd/CecSm.c and Os/Display/Driver/Hd/Cec.c

81 functions, `8009a954` to `8009f99c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8009a954` | `CecLogAddrTableGetNextFree` | 436 | Texts: `CecLogAddrTableGetNextFree`, `_Enter`, `[%u]` +2. Data: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get` | `CecLogAddrTableGetFree` |
| `8009ab08` | `CecLogAddrTableGetFree` | 484 | Texts: `CecLogAddrTableGetFree`, `: %u, %u [%u]`, `_Enter` +2. Data: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `CecLogAddrTableGetNextFree` | `CecHandleFrameSent`, `CecHandleFrameRejected`, `CecInitHandleHdmiOn`, `CecSendEnter` |
| `8009acec` | `CecHandleFrameSent` | 620 | Texts: `CecHandleFrameSent`, `_Enter`, `[%u]` +2. Data: `hCecDbgFuncs`, `pbyInternalError`, `gulChipFreq` | `_tx_counter_get`, `_tx_event_flags_set`, `CecRspQueueGet`, `CecSfwChangeState`, `CecLogAddrTableMarkCurrBusy` +1 | `CecSendOnTimer` |
| `8009af58` | `CecHandleFrameRejected` | 836 | Texts: `CecHandleFrameRejected`, `_Exit (t: %d)`, `: %u` +4. Data: `hCecDbgFuncs`, `gulChipFreq`, `pbyInternalError` | `_tx_counter_get`, `CecLogAddrTableGetCurrAddr`, `CecSfwChangeState`, `_tx_event_flags_set`, `CecLogAddrTableMarkCurrBusy` +2 | `CecSendOnTimer` |
| `8009b29c` | `CecLogAddrTableInit` | 52 |  | — | `CecInitHandleHdmiOn` |
| `8009b2d0` | `CecLogAddrTableSetStartAddr` | 108 |  | — | `CecInitHandleHdmiOn`, `CecSetParam` |
| `8009b33c` | `CecCommonHandleHdmiOff` | 340 | Texts: `CecCommonHandleHdmiOff`, `[%u]`, `_Enter` +2. Data: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `CecSfwChangeState` | in a table: `cec_common_event_table` |
| `8009b490` | `CecCommonExit` | 492 | Texts: `CecCommonExit`, `[%u]`, `_Enter` +2. Data: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `PwmTimerStop`, `PwmTimerConfig`, `GpioGroupHandlerEnable`, `GpioGroupSelect` +1 | in a table: `cec_state_table` |
| `8009b67c` | `CecInitHandleHdmiOn` | 636 | Texts: `CecInitHandleHdmiOn`, `_Enter`, `[%u]` +2. Data: `hCecDbgFuncs`, `gulChipFreq`, `pbyInternalError` | `_tx_counter_get`, `CecLogAddrTableInit`, `CecLogAddrTableGetCurrAddr`, `_tx_event_flags_set`, `CecSfwChangeState` +2 | `CecInitEnter` |
| `8009b8f8` | `CecInitEnter` | 436 | Texts: `CecInitEnter`, `_Enter`, `: %u [%u]` +2. Data: `hCecDbgFuncs`, `gulChipFreq`, `CecGenericGpioIsr` | `_tx_counter_get`, `GpioGroupHandlerSetWithPriority`, `CecInitHandleHdmiOn` | in a table: `cec_state_table` |
| `8009baac` | `CecIdleEnter` | 680 | Texts: `CecIdleEnter`, `PrmOp: 0x%X; SecOp: 0x%X`, `_Exit (t: %d)` +3. Data: `hCecDbgFuncs`, `gulChipFreq`, `ulParamZLightLTable` | `_tx_counter_get`, `GpioGroupSelect`, `GpioGroupConfig`, `PwmTimerStop`, `PwmTimerConfig` +4 | in a table: `cec_state_table` |
| `8009bd54` | `CecIdleExit` | 384 | Texts: `CecIdleExit`, `[%u]`, `_Enter` +2. Data: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `CecSfwCheckNextState`, `PwmTimerStop`, `GpioGroupHandlerEnable` | in a table: `cec_state_table` |
| `8009bed4` | `CecIdleOnTimer` | 392 | Texts: `CecIdleOnTimer`, `_Enter`, `: %u [%u]` +2. Data: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `CecSfwChangeState` | in a table: `cec_idle_event_table` |
| `8009c05c` | `CecIdleOnGpioInterrupt` | 928 | Texts: `CecIdleOnGpioInterrupt`, `Not SB: uiLastRiseTime %u, uiLastFallTime %u`, `_Exit (t: %d)` +7. Data: `hCecDbgFuncs`, `gulChipFreq`, `ulTtlDuration.5` +2 | `_tx_counter_get`, `GpioGroupGet`, `PwmTimerStop`, `PwmTimerExecuteSeq`, `CecSfwChangeState` +1 | in a table: `cec_idle_event_table` |
| `8009c3fc` | `CecIdleOnSendRequest` | 484 | Texts: `CecIdleOnSendRequest`, `_Enter`, `[%u]` +3. Data: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `CecSfwChangeState` | in a table: `cec_idle_event_table` |
| `8009c5e0` | `CecReceiveEnter` | 384 | Texts: `CecReceiveEnter`, `_Enter`, `[%u]` +2. Data: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `memset` | in a table: `cec_state_table` |
| `8009c760` | `CecReceiveOnTimer` | 836 | Texts: `CecReceiveOnTimer`, `_Enter`, `[%u]` +3. Data: `hCecDbgFuncs`, `cec_init_event_table`, `gulChipFreq` | `_tx_counter_get`, `GpioGroupSelect`, `GpioGroupConfig`, `CecHandleFrameReceived`, `GpioGroupHandlerEnable` +5 | in a table: `cec_receive_event_table` |
| `8009caa4` | `CecReceiveOnGpioInterrupt` | 1908 | Texts: `uiNum (  %d  ); ulPeriod %u;`, `bTimingValid  (%d)  ; uiGpioValue  …`, `_Enter` +8. Data: `hCec`, `hCecDbgFuncs`, `gulChipFreq` +5 | `_tx_counter_get`, `GpioGroupGet`, `GpioGroupHandlerEnable`, `PwmTimerStop`, `PwmTimerConfig` +6 | in a table: `cec_receive_event_table` |
| `8009d218` | `CecSendEnter` | 1124 | Texts: `_Exit (t: %d)`, `: %u`, `_Enter` +2. Data: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `GpioGroupSelect`, `GpioGroupConfig`, `GpioGroupSet`, `PwmTimerStop` +5 | in a table: `cec_state_table` |
| `8009d67c` | `CecSendOnTimer` | 1564 | Texts: `CecSendOnTimer`, `_Enter`, `: %u, %u [%u]` +10. Data: `hCecDbgFuncs`, `gulChipFreq`, `Init` | `_tx_counter_get`, `GpioGroupGet`, `CecHandleFrameRejected`, `GpioGroupSelect`, `GpioGroupConfig` +4 | in a table: `cec_send_event_table` |
| `8009dc98` | `CecInitTablePointers` | 40 | Data: `cec_log_addr_table`, `cec_state_table`, `cec_common_event_table` | — | `CecInit` |
| `8009dcc0` | `IsrHlRect` | 644 |  | `DisplayGetCaps`, `DriverWriteWindow`, `_tx_isr_suspend` | via pointer: `Init` |
| `8009df44` | `Init` | 84 |  | `_tx_isr_register` | `Init0`, `Init1`, `Init2`, `Init3` |
| `8009df98` | `Init0` | 52 | Data: `gsLayers`, `gsProcHlRect0` | `Init` | in a table: `gsProcHlRect0` |
| `8009dfcc` | `Init1` | 52 | Data: `gsLayers`, `gsProcHlRect1` | `Init` | in a table: `gsProcHlRect1` |
| `8009e000` | `Init2` | 52 | Data: `gsLayers`, `gsProcHlRect2` | `Init` | in a table: `gsProcHlRect2` |
| `8009e034` | `Init3` | 52 | Data: `gsLayers`, `gsProcHlRect3` | `Init` | in a table: `gsProcHlRect3` |
| `8009e068` | `SetLayerData` | 8 | Empty: does nothing | — | in a table: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e070` | `SetFrameBuffer` | 144 | Data: `evDisplay` | `_tx_isr_suspend`, `_tx_event_flags_set`, `_tx_isr_resume` | in a table: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e100` | `Move` | 132 | Data: `evDisplay` | `_tx_isr_suspend`, `_tx_event_flags_set`, `_tx_isr_resume` | in a table: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e184` | `Show` | 132 | Data: `evDisplay` | `_tx_isr_suspend`, `_tx_event_flags_set`, `_tx_isr_resume` | in a table: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e208` | `Hold` | 80 | Data: `evDisplay` | `_tx_isr_suspend`, `_tx_event_flags_set` | in a table: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e258` | `Release` | 36 | Short; only call is to `_tx_isr_resume` | `_tx_isr_resume` | in a table: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e27c` | `SetPalette` | 8 | Always returns 1 | — | in a table: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e284` | `GetScaleRatio` | 8 | Always returns 0 | — | in a table: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e28c` | `QueueCreate` | 8 | Always returns 0 | — | in a table: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e294` | `SetBlending` | 108 |  | `_tx_isr_resume` | in a table: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e300` | `SetBgColor` | 36 | Short; only call is to `_tx_isr_resume` | `_tx_isr_resume` | in a table: `gsProcHlRect0`, `gsProcHlRect1` |
| `8009e324` | `LayerGetHandle` | 184 | Data: `gsLayers`, `bOddVsync`, `uiDisplayContext` | — | `DirectFastBootLogoDrawEx`, `DirectFastBootLogoDrawEx2`, `DirectFastBootLogoRelease`, `AppSetParamLong`, `GdiSetHlRect` +48 |
| `8009e3dc` | `LayerShow` | 36 | Calls through a pointer | — | `DirectFastBootLogoDrawEx`, `DirectFastBootLogoDrawEx2`, `DirectFastBootLogoRelease`, `LayerModeEnd`, `GdiShowHlRect` +20 |
| `8009e400` | `LayerSetFrameBuffer` | 36 | Calls through a pointer | — | `DirectFastBootLogoDrawEx`, `DirectFastBootLogoDrawEx2`, `LayerSetFrameSize`, `LayerSetFramePos`, `GdiSetHlRect` +15 |
| `8009e424` | `LayerSetFrameSize` | 88 |  | `LayerSetFrameBuffer` | — |
| `8009e47c` | `LayerSetFramePos` | 88 |  | `LayerSetFrameBuffer` | — |
| `8009e4d4` | `LayerMove` | 36 | Calls through a pointer | — | `DirectFastBootLogoDrawEx2`, `GdiSetHlRect`, `PipUniLayerRenderer`, `AppOsdSelectDisplayContext`, `BrowseIndexDisplayScreen` +11 |
| `8009e4f8` | `LayerSetPalette` | 36 | Calls through a pointer | — | `AppOsdSetClut` |
| `8009e51c` | `LayerGetScaleRatio` | 44 | Calls through a pointer | — | `BrowseMenuShowBuffer`, `StillAdjustDisplayRatio`, `Filter`, `StillVideoUpdateDisplayWindow` |
| `8009e548` | `LayerWaitEvent` | 152 | Data: `evDisplay` | `_tx_event_flags_get` | `DirectFastBootLogoDrawEx`, `DirectFastBootLogoDrawEx2`, `DirectFastBootLogoRelease`, `PipLayerDestroy`, `BrowseIndexDisplayScreen` +12 |
| `8009e5e0` | `LayerSetBufferFreeCounter` | 12 |  | — | `LayerModeFinalize` |
| `8009e5ec` | `LayerModeEnd` | 80 | Data: `gbSeamlessTransitions` | `LayerShow` | `BrowseImageEnd`, `StillPreviewStop`, `Filter`, `StillVideoStop`, `BrowseScaleDisplayClose` +1 |
| `8009e63c` | `LayerModeFinalize` | 104 | Data: `gbSeamlessTransitions` | `LayerSetBufferFreeCounter` | `BrowseImageEnd`, `StillPreviewStop`, `Filter`, `StillVideoStop`, `BrowseScaleDisplayClose` +1 |
| `8009e6a4` | `LayerHold` | 76 | Calls through a pointer | — | `DirectFastBootLogoDrawEx`, `DirectFastBootLogoDrawEx2`, `DirectFastBootLogoRelease`, `GdiSetHlRect`, `Go` +11 |
| `8009e6f0` | `LayerRelease` | 76 | Calls through a pointer | — | `DirectFastBootLogoDrawEx`, `DirectFastBootLogoDrawEx2`, `DirectFastBootLogoRelease`, `GdiSetHlRect`, `PipUniLayerRenderer` +10 |
| `8009e73c` | `LayerPixToByte` | 16 |  | — | — |
| `8009e74c` | `LayerGetSource` | 8 |  | — | `AppGetDramBlockBuffer` |
| `8009e754` | `LayerGetOrigSource` | 16 |  | — | `BrowseOnEditImageSave` |
| `8009e764` | `LayerSetOrigSource` | 60 |  | — | `Filter` |
| `8009e7a0` | `LayerGetGeometry` | 168 |  | — | `StillShowQuickPreview` |
| `8009e848` | `LayerSetBlending` | 60 | Calls through a pointer | — | `GdiConfigHlRect`, `PipUniLayerRenderer`, `PipLayerDestroy` |
| `8009e884` | `LayerGetBlending` | 80 |  | — | `GdiConfigHlRect` |
| `8009e8d4` | `LayerSetBgColor` | 60 | Calls through a pointer | — | `GdiConfigHlRect` |
| `8009e910` | `LayerGetTimeStamp` | 48 |  | — | `IfGetDisplayTimestamp`, `IfGetCurrentFrameTimestamp` |
| `8009e940` | `LayerSetCaps` | 92 | Calls through a pointer | — | `AppSetParamLong` |
| `8009e99c` | `LayerGetCaps` | 56 |  | — | `StillPreviewMain` |
| `8009e9d4` | `LayerSetNotify` | 24 |  | — | `Filter` |
| `8009e9ec` | `LayerCheckVopuInt` | 56 | Data: `evDisplay` | `_tx_event_flags_get` | `AppSelectDisplayEx` |
| `8009ea24` | `Init` | 8 | Always returns 1 | — | in a table: `sDisplay` |
| `8009ea2c` | `On` | 440 | Data: `pulNtscCveRegisters`, `ulBgColorYuv1`, `uiFormatConvertMode` +1 | `CguClkConfig`, `DriverClocksOn`, `DriverLineTiming`, `DriverWriteCveRegs`, `DisplayGetCaps` +3 | in a table: `sDisplay` |
| `8009ebe4` | `Off` | 32 | Short; only call is to `DisplayCveShutDown` | `DisplayCveShutDown` | in a table: `sDisplay` |
| `8009ec04` | `Connect` | 8 | Always returns 1 | — | in a table: `sDisplay` |
| `8009ec0c` | `GetCaps` | 8 | Short; only call is to `DriverGetCaps` | `DriverGetCaps` | in a table: `sDisplay` |
| `8009ec14` | `SetCaps` | 28 | Short; only call is to `DriverSetCaps` | `DriverSetCaps` | in a table: `sDisplay` |
| `8009ec30` | `DisplayRegisterNtsc` | 72 | Data: `guiDisplayDriverCount`, `gpsDisplays`, `sDisplay` | — | `HceRegisterTvs` |
| `8009ec78` | `DriverSetNtscCveReg` | 24 | Data: `pulNtscCveRegisters` | — | — |
| `8009ec90` | `CecCommonDo` | 980 | Texts: `CecCommonDo`, `_Exit (t: %d)`, `: %u` +4. Data: `hCecDbgFuncs`, `hCec`, `pbyLastError` +1 | `_tx_counter_get`, `_tx_event_flags_set`, `_tx_event_flags_get`, `_tx_event_flags_create`, `PwmTimerSetType` +3 | `CecDo` |
| `8009f064` | `CecDo` | 424 | Texts: `CecDo`, `[%u]`, `_Enter` +2. Data: `hCecDbgFuncs`, `txDoMutex`, `hCec` +1 | `_tx_counter_get`, `_tx_mutex_get`, `RunThreadOnCop`, `_tx_mutex_put`, `CecCommonDo` | `CecSend`, `CecSetParam` |
| `8009f20c` | `CecInit` | 504 | Texts: `CecInit`, `_Enter`, `[%u]` +2. Data: `hCecDbgFuncs`, `sCec`, `sRegCmdList` +9 | `_tx_counter_get`, `memset`, `CecInitTablePointers`, `_tx_mutex_create` | in a table: `sCecFuncs` |
| `8009f404` | `CecSend` | 624 | Texts: `CecSend`, `_Enter`, `: %u, %u, %u [%u]` +2. Data: `hCecDbgFuncs`, `hCec`, `gulChipFreq` | `_tx_counter_get`, `memset`, `CecDo`, `memcpy` | in a table: `sCecFuncs` |
| `8009f674` | `CecRegisterCmd` | 432 | Texts: `CecRegisterCmd`, `[%u]`, `_Enter` +3. Data: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `CecRegCmdListAdd` | in a table: `sCecFuncs` |
| `8009f824` | `CecUnregisterCmd` | 340 | Texts: `CecRegCmd`, `: %u [%u]`, `_Enter` +2. Data: `hCecDbgFuncs`, `gulChipFreq` | `_tx_counter_get`, `CecRegCmdListDelete` | in a table: `sCecFuncs` |
| `8009f978` | `CecRunCallback` | 36 | Data: `hCec` | `RunThreadOnCpu` | `CecSrvThread` |
| `8009f99c` | `CecSrvThread` | 1096 | Data: `hCec`, `pbyLastError`, `pbyInternalError` | `_tx_event_flags_get`, `CecSfwPostEvent`, `_tx_event_flags_set`, `CecSfwCheckState`, `_tx_thread_identify` +7 | via pointer: `CecCommonDo` |

## Os/Display/Driver/Hd/Cec.c

2 functions, `8009fde4` to `800a0180`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8009fde4` | `CecSetParam` | 924 | Texts: `CecSetParam`, `CEC: an attempt to modify unknown param has been…`, `: %u` +13. Data: `hCecDbgFuncs`, `hCec`, `gulChipFreq` | `_tx_counter_get`, `OsSysHaltEx`, `CecDo`, `CecLogAddrTableSetStartAddr` | in a table: `sCecFuncs` |
| `800a0180` | `CecGetParam` | 516 | Texts: `CecGetParam`, `CEC: an attempt to get unknown param has been ma…`, `: %u` +4. Data: `hCecDbgFuncs`, `hCec`, `gulChipFreq` | `_tx_counter_get`, `OsSysHaltEx` | in a table: `sCecFuncs` |

## Between Os/Display/Driver/Hd/Cec.c and Os/Display/Driver/Hd/CecDbg.c

2 functions, `800a0384` to `800a0398`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800a0384` | `CecRegisterFuncs` | 20 | Data: `sCecFuncs`, `hCecFuncs` | — | — |
| `800a0398` | `CecDumpDbgBuf` | 32 | Data: `hCecDbgFuncs` | — | in a table: `sCecFuncs` |

## Os/Display/Driver/Hd/CecDbg.c

7 functions, `800a03b8` to `800a0674`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800a03b8` | `CecDbgBufAdd` | 440 | Data: `bDumping`, `txAddMutex`, `psDbgBufs` +1 | `_tx_mutex_get`, `strcpy`, `strcat`, `_tx_mutex_put`, `memset` +2 | `CecDbgBufAdd0`, `CecDbgBufAdd1`, `CecDbgBufAdd2`, `CecDbgBufAdd3`, `CecDbgBufAdd4` |
| `800a0570` | `CecDbgBufAdd0` | 36 | Short; only call is to `CecDbgBufAdd` | `CecDbgBufAdd` | in a table: `sCecDbgFuncs` |
| `800a0594` | `CecDbgBufAdd1` | 44 | Short; only call is to `CecDbgBufAdd` | `CecDbgBufAdd` | in a table: `sCecDbgFuncs` |
| `800a05c0` | `CecDbgBufAdd2` | 52 |  | `CecDbgBufAdd` | in a table: `sCecDbgFuncs` |
| `800a05f4` | `CecDbgBufAdd3` | 60 |  | `CecDbgBufAdd` | in a table: `sCecDbgFuncs` |
| `800a0630` | `CecDbgBufAdd4` | 68 |  | `CecDbgBufAdd` | in a table: `sCecDbgFuncs` |
| `800a0674` | `CecDbgBufClean` | 128 | Data: `sBufList` | `ListGetHead`, `ListGetNext`, `PoolFreeEx`, `ListReset` | — |

## Between Os/Display/Driver/Hd/CecDbg.c and Os/Display/Driver/Driver.c

39 functions, `800a06f4` to `800a1e24`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800a06f4` | `CecDbgBldTabString` | 108 |  | `strcat` | `CecDbgBufDump` |
| `800a0760` | `CecDbgBufDump` | 696 | Data: `psDbgBufs`, `bDumping`, `uiDbgNum` | `_tx_mutex_get`, `PoolAllocEx`, `memset`, `strstr`, `CecDbgBldTabString` +5 | in a table: `sCecDbgFuncs` |
| `800a0a18` | `CecDbgRegisterFuncs` | 20 | Data: `sCecDbgFuncs`, `hCecDbgFuncs` | — | — |
| `800a0a2c` | `VOPU_GetMutex` | 16 | Short; only call is to `_tx_mutex_get`. Data: `txVopuMutex` | `_tx_mutex_get` | — |
| `800a0a3c` | `VOPU_PutMutex` | 12 | Short; only call is to `_tx_mutex_put`. Data: `txVopuMutex` | `_tx_mutex_put` | — |
| `800a0a48` | `_VOPU_LoadAll` | 32 | Short; only call is to `VOPU_GetInputParams` | `VOPU_GetInputParams` | `FnVopuNonRtLine`, `FnVopuLine`, `DisplaySetFilter`, `DriverWriteWindow`, `Go` |
| `800a0a68` | `_VOPU_SetByIndex` | 20 |  | — | `FnVopuNonRtLine`, `FnVopuLine`, `DisplaySetFilter`, `DriverWriteWindow`, `Go` |
| `800a0a7c` | `_VOPU_GetByIndex` | 16 |  | — | — |
| `800a0a8c` | `_VOPU_SetGroupByIndex` | 44 | Short; only call is to `memcpy` | `memcpy` | `FnVopuNonRtLine`, `FnVopuLine` |
| `800a0ab8` | `_VOPU_GetGroupByIndex` | 44 | Short; only call is to `memcpy` | `memcpy` | — |
| `800a0ae4` | `_VOPU_CommitAll` | 76 |  | `VOPU_SetInputParams`, `VOPU_CalcVars` | `FnVopuNonRtLine`, `FnVopuLine`, `DisplaySetFilter`, `DriverWriteWindow`, `Go` |
| `800a0b30` | `VOPU_InitAll` | 112 | Texts: `VopuMutex`. Data: `txVopuMutex` | `_tx_mutex_create`, `VOPU_SetInputParamsToDefaults`, `VOPU_Init` | `DisplayInit` |
| `800a0ba0` | `VOPU_RunRtChain` | 276 |  | `VOPU_CalcVars`, `_tx_thread_interrupt_control`, `VOPU_GetMode`, `VOPU_Enable`, `VOPU_WriteOppRegs` +4 | `DisplayVopuOn`, `Go` |
| `800a0cb4` | `VOPU_RunNonRtChain` | 200 |  | `VOPU_CalcVars`, `_tx_thread_interrupt_control`, `VOPU_GetMode`, `VOPU_Enable`, `VOPU_WriteOppRegs` +2 | `DisplayVopuOn` |
| `800a0d7c` | `VOPU_StopRtChain` | 188 |  | `_tx_thread_interrupt_control`, `VOPU_GetMode`, `VOPU_Disable`, `VOPU_CleanupWritebackBuffers` | `DisplayVopuOff`, `Go` |
| `800a0e38` | `VOPU_StopNonRtChain` | 136 |  | `_tx_thread_interrupt_control`, `VOPU_GetMode`, `VOPU_Disable` | `DisplayVopuOff` |
| `800a0ec0` | `VOPU_RunNonRtChainOnce` | 156 |  | `FnVopuNonRtLine`, `VOPU_GetMode`, `VOPU_Go`, `VOPU_Cleanup` | — |
| `800a0f5c` | `VOPU_SetBackgroundColor` | 72 | Data: `ulBackgroundColor` | `_tx_thread_interrupt_control`, `_VOPU_SetBackGroundColor` | `DriverSetCaps` |
| `800a0fa4` | `VOPU_GetBackgroundColor` | 12 | Returns `ulBackgroundColor` | — | `DisplayInit`, `VOPU_SetInputParamsToDefaults`, `GdiCreateCompatibleBitmapEx`, `PipLayerCreate`, `BrowseMenuStart` |
| `800a0fb0` | `Init` | 8 | Always returns 1 | — | in a table: `sDisplay` |
| `800a0fb8` | `On` | 444 | Data: `pulPalCveRegisters`, `ulBgColorYuv1`, `uiFormatConvertMode` +1 | `CguClkConfig`, `DriverClocksOn`, `DriverLineTiming`, `DriverWriteCveRegs`, `DisplayGetCaps` +3 | in a table: `sDisplay` |
| `800a1174` | `Off` | 32 | Short; only call is to `DisplayCveShutDown` | `DisplayCveShutDown` | in a table: `sDisplay` |
| `800a1194` | `Connect` | 8 | Always returns 1 | — | in a table: `sDisplay` |
| `800a119c` | `GetCaps` | 8 | Short; only call is to `DriverGetCaps` | `DriverGetCaps` | in a table: `sDisplay` |
| `800a11a4` | `SetCaps` | 28 | Short; only call is to `DriverSetCaps` | `DriverSetCaps` | in a table: `sDisplay` |
| `800a11c0` | `DisplayRegisterPal` | 72 | Data: `guiDisplayDriverCount`, `gpsDisplays`, `sDisplay` | — | `HceRegisterTvs` |
| `800a1208` | `DriverSetPalCveReg` | 24 | Data: `pulPalCveRegisters` | — | — |
| `800a1220` | `DriverClocksOn` | 196 |  | `CguUnitSetEnabled`, `CguClkSetEnabled` | `On`, `On`, `DisplayInit`, `Init`, `On` |
| `800a12e4` | `DriverClocksOff` | 84 |  | `DisplayCheckCgc`, `CguUnitSetEnabled`, `CguClkSetEnabled` | `IsrDisplay`, `DisplayInit`, `DisplayOtgShutDown`, `Init` |
| `800a1338` | `DriverLayersOff` | 48 | Data: `gsLayers` | — | `IsrDisplayLine`, `DisplayOtgShutDown` |
| `800a1368` | `DriverWriteWindow` | 264 | Data: `sLocalInput` | `_VOPU_LoadAll`, `_VOPU_SetByIndex`, `_VOPU_CommitAll` | `IsrHlRect`, `On`, `On`, `On` |
| `800a1470` | `DriverWriteReg` | 108 |  | `_tx_thread_interrupt_control`, `CguUnitSetEnabled` | `DriverSetCaps`, `LCDMtxWrite` |
| `800a14dc` | `DriverFormatConvert` | 736 | Data: `uiTimeout.0`, `uwFormatConvertMatrix` | — | `DriverSetCaps`, `On` |
| `800a17bc` | `DriverSetCaps` | 1248 | Data: `uiTimeout.0`, `uiEdPerform`, `ulBgColorYuv2` +2 | `CguUnitSetEnabled`, `DisplaySetFilter`, `DriverWriteReg`, `DriverFormatConvert`, `VOPU_SetBackgroundColor` | `FnVopuNonRtLine`, `FnVopuLine`, `SetCaps`, `SetCaps`, `DisplaySetCaps` +1 |
| `800a1c9c` | `DriverGetCaps` | 116 | Data: `uiTimeout.0`, `uiEdPerform` | — | `GetCaps`, `GetCaps`, `DisplayGetCaps`, `GetCaps` |
| `800a1d10` | `DriverCalculateFrameRate` | 148 |  | `__udivdi3` | — |
| `800a1da4` | `DriverCalculateLcdMult` | 88 |  | — | `On` |
| `800a1dfc` | `DriverWriteCveRegs` | 40 |  | — | `On`, `On` |
| `800a1e24` | `DriverLineTiming` | 32 |  | — | `On`, `On`, `On` |

## Os/Display/Driver/Driver.c

1 function, `800a1e44` to `800a1e44`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800a1e44` | `DriverRegisterInfo` | 128 | Texts: `Error registering new LCD driver.`. Data: `guiDisplayDriverCount`, `gpsDisplays` | `OsSysHaltEx` | — |

## Between Os/Display/Driver/Driver.c and Os/Display/Display.c

5 functions, `800a1ec4` to `800a1f20`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800a1ec4` | `DriverSetYUVFormat` | 20 |  | — | — |
| `800a1ed8` | `DisplayGetCurrentField` | 16 | Data: `bOddVsync` | — | `ConfigImageLayer`, `IsrShowFirst`, `IsrShowSecond`, `Show`, `IsrHandleFirstLayerBuffer` +7 |
| `800a1ee8` | `DisplayGetInterlaced` | 36 | Data: `gpsCurrDisplay` | — | `VopuServerMain`, `IsrDisplay`, `IsrDisplayLine`, `VOPU_Submit`, `VOPU_CalcVars` +1 |
| `800a1f0c` | `DisplayToggleVsyncCount` | 20 | Data: `bOddVsync` | — | `IsrDisplay` |
| `800a1f20` | `IsrDisplay` | 672 | Data: `gpsCurrDisplay`, `evDisplay`, `gsLayers` +2 | `DisplayToggleVsyncCount`, `DisplayGetInterlaced`, `DisplayGetCurrentField`, `VOPU_SetTopField`, `_tx_event_flags_get` +2 | via pointer: `DisplayInit` |

## Os/Display/Display.c

22 functions, `800a21c0` to `800a2be4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800a21c0` | `IsrDisplayHandleSeamlessBuffer` | 348 | Data: `gsLayers`, `isrDisplayHandleSeamlessBuffer` | `VOPU_GetBuffer`, `PoolFreeEx`, `_tx_isr_suspend` | via pointer: `DisplayInit` |
| `800a231c` | `DisplayGetHandle` | 80 | Data: `guiDisplayDriverCount`, `gpsDisplays` | — | `DirectFastBootDisplayInit`, `AppSetParamLong`, `AppOsdGetEffectiveWindow`, `AppDisplayConnect`, `AppLoadEpsonGcpXscl` +8 |
| `800a236c` | `DlcdGetHandle` | 104 | Data: `guiDisplayDriverCount`, `gpsDisplays` | — | `AppOsdGetEffectiveWindow`, `BrowseMovieSetDisplayWindow` |
| `800a23d4` | `DisplayRestartVsyncCount` | 12 | Clears `bOddVsync` | — | `DisplayOn` |
| `800a23e0` | `DisplayOn` | 172 | Data: `gpsCurrDisplay`, `uiVsyncCount` | `DisplayRestartVsyncCount`, `_tx_thread_interrupt_control` | `DirectFastBootDisplayInit`, `AppDisplayOn`, `AppSelectDisplayEx`, `MonitorCguConfigEnable` |
| `800a248c` | `DisplayOff` | 104 | Data: `gpsCurrDisplay` | — | `Reboot`, `DirectFastBootDisplayInit`, `AppDisplayOff`, `AppSelectDisplayEx`, `MonitorCguConfigEnable` |
| `800a24f4` | `DisplaySetCaps` | 108 | Data: `gpsCurrDisplay` | `DriverSetCaps` | `DirectDDEGammaLoad`, `AppSetParamLong`, `DisplayDacEnable`, `AppLoadDdeGamma`, `AppTuneDisplay` +6 |
| `800a2560` | `DisplayDacEnable` | 24 | Short; only call is to `DisplaySetCaps`. Data: `gbDacEnable` | `DisplaySetCaps` | `On`, `On`, `DisplayInit`, `AppUnitsSetEnabled` |
| `800a2578` | `DisplayGetCaps` | 68 | Data: `gpsCurrDisplay` | `DriverGetCaps` | `PowerStateStart`, `DirectFastBootLogoDrawEx`, `AppGetParamLong`, `VopuServerMain`, `IsrHlRect` +57 |
| `800a25bc` | `DisplayConnect` | 168 | Data: `gpsCurrDisplay` | `DisplayGetCaps` | `AppDisplayConnect` |
| `800a2664` | `DisplaySwitchLockPending` | 68 | Data: `txDisplayLock` | `_tx_semaphore_info_get` | `DisplaySwitchLock`, `BrowseMenuDoPip`, `StillPreviewMain`, `StillEncoderMain` |
| `800a26a8` | `DisplayMarkDisplaySwitching` | 112 | Data: `uiDisplayContext` | `_tx_thread_interrupt_control` | `BrowseMenuDoPip`, `StillPreviewMain`, `AppSelectDisplayEx`, `StillEncoderMain` |
| `800a2718` | `DisplayIsOnSwitching` | 60 | Data: `uiDisplayContext` | `_tx_thread_interrupt_control` | `BrowseMenuDoPip`, `StillPreviewMain`, `StillEncoderMain` |
| `800a2754` | `DisplayResourceLock` | 44 | Data: `uiDisplayContext`, `txDisplayResourceMutex` | `_tx_mutex_get` | `DisplayInit`, `DisplaySwitchLock`, `AppOsdCreateBufferEx`, `AppOsdDestroyBufferEx`, `AppOsdSetDrawBuffer` +20 |
| `800a2780` | `DisplayInit` | 520 | Texts: `Display`, `ulBgColorYuv1 0x%08X`, `ulBgColorYuv2 0x%08X` +2. Data: `evDisplay`, `guiImageLayers`, `guiLayers` +14 | `_tx_event_flags_create`, `_tx_thread_interrupt_control`, `DriverClocksOn`, `DisplayDacEnable`, `DriverClocksOff` +9 | in a table: `sSectionInit` |
| `800a2988` | `DisplayResourceUnlock` | 40 | Data: `uiDisplayContext`, `txDisplayResourceMutex` | `_tx_mutex_put` | `DisplaySwitchLock`, `AppOsdCreateBufferEx`, `AppOsdDestroyBufferEx`, `AppOsdSetDrawBuffer`, `AppOsdGetShowBuffer` +19 |
| `800a29b0` | `DisplaySwitchLock` | 324 | Data: `bLockEnabled.0`, `txDisplayLock` | `DisplayResourceUnlock`, `_tx_semaphore_get`, `_tx_semaphore_put`, `DisplaySwitchLockPending`, `DisplayResourceLock` | `BrowseMenuDoPip`, `StillPreviewLDCMain`, `StillPreviewMain`, `AppSelectDisplayEx`, `BrowseScalerMain` +1 |
| `800a2af4` | `DisplayGetCurrentDisplayId` | 28 | Data: `gpsCurrDisplay` | — | `AppOsdGetEffectiveWindow`, `AppDisplayGetCurrentType`, `AppSelectDisplayEx` |
| `800a2b10` | `DisplayIsPal` | 36 | Data: `gpsCurrDisplay` | — | — |
| `800a2b34` | `DisplayVopuOn` | 140 | Data: `bCgcOn` | `VOPU_SetMode`, `VOPU_RunRtChain`, `VOPU_RunNonRtChain` | `On`, `On`, `On` |
| `800a2bc0` | `DisplayVopuOff` | 36 |  | `VOPU_SetInputParamsToDefaults`, `VOPU_StopNonRtChain`, `VOPU_StopRtChain` | `IsrDisplayLine` |
| `800a2be4` | `IsrDisplayLine` | 796 | Texts: `Display Event Flag Failure`. Data: `evDisplay` | `DisplayGetCurrentField`, `DisplayGetInterlaced`, `_tx_event_flags_get`, `DisplayVopuOff`, `_tx_event_flags_set` +2 | via pointer: `DisplayOtgShutDown`, `DisplayCveShutDown`, `DisplayHdeShutDown` |

## Between Os/Display/Display.c and Os/Display/Buffer.c

21 functions, `800a2f00` to `800a3a0c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800a2f00` | `DisplayStartCgc` | 56 | Data: `gpsCurrDisplay`, `bCgcOn` | — | — |
| `800a2f38` | `DisplayReadCgc` | 56 | Data: `gpsCurrDisplay`, `ulCgc` | — | — |
| `800a2f70` | `DisplayStopCgc` | 52 | Data: `gpsCurrDisplay`, `bCgcOn` | — | — |
| `800a2fa4` | `DisplayCheckCgc` | 64 | Data: `bCgcOn`, `ulCgc` | — | `DriverClocksOff` |
| `800a2fe4` | `DisplayEnableSeamlessTransitions` | 16 | Data: `gbSeamlessTransitions` | — | `AppSetParamLong` |
| `800a2ff4` | `DisplayOtgShutDown` | 284 | Data: `evDisplay`, `isrDisplayLine` | `_tx_event_flags_get`, `_tx_event_flags_set`, `_tx_thread_interrupt_control`, `_tx_isr_register`, `_tx_isr_unregister` +2 | `Off` |
| `800a3110` | `DisplayCveShutDown` | 212 | Data: `evDisplay`, `isrDisplayLine` | `_tx_event_flags_get`, `_tx_event_flags_set`, `_tx_thread_interrupt_control`, `_tx_isr_register`, `_tx_isr_unregister` | `Off`, `Off` |
| `800a31e4` | `DisplayHdeShutDown` | 220 | Data: `evDisplay`, `isrDisplayLine` | `_tx_event_flags_get`, `_tx_event_flags_set`, `_tx_thread_interrupt_control`, `_tx_isr_register`, `_tx_isr_unregister` | — |
| `800a32c0` | `DisplayVopuServerHold` | 28 | Short; only call is to `VOPU_ServerHold` | `VOPU_ServerHold` | `LayerQueueDisable`, `LayerQueueRelease`, `LayerQueueFlush`, `StillVideoStart` |
| `800a32dc` | `DisplayVopuServerRelease` | 8 | Short; only call is to `VOPU_ServerRelease` | `VOPU_ServerRelease` | `LayerQueueDisable`, `LayerQueueRelease`, `LayerQueueFlush`, `StillVideoStart` |
| `800a32e4` | `DisplayResumeSeamlessIsr` | 12 | Short; only call is to `_tx_isr_resume`. Data: `isrDisplayHandleSeamlessBuffer` | `_tx_isr_resume` | `DisplayHandleSeamless` |
| `800a32f0` | `DisplayHandleSeamless` | 116 |  | `_tx_thread_interrupt_control`, `DisplayResumeSeamlessIsr` | `FnVopuLine` |
| `800a3364` | `DisplayIsTopField` | 76 |  | `DisplayGetCurrentField` | — |
| `800a33b0` | `Init` | 632 | Data: `uwOtgProg`, `uiDvdatRate`, `LCD_SEL_ID` +2 | `GpioGroupSelect`, `GpioGroupConfig`, `DriverClocksOn`, `DisplayGetCaps`, `DriverClocksOff` | in a table: `sDisplay` |
| `800a3628` | `On` | 848 | Data: `LCD_SEL_ID`, `uiFormatConvertMode`, `uwFormatConvertMatrix` +2 | `CguClkConfig`, `DriverClocksOn`, `DriverLineTiming`, `DriverCalculateLcdMult`, `DisplayGetCaps` +3 | in a table: `sDisplay` |
| `800a3978` | `Off` | 32 | Short; only call is to `DisplayOtgShutDown` | `DisplayOtgShutDown` | in a table: `sDisplay` |
| `800a3998` | `Connect` | 8 | Always returns 1 | — | in a table: `sDisplay` |
| `800a39a0` | `GetCaps` | 8 | Short; only call is to `DriverGetCaps` | `DriverGetCaps` | in a table: `sDisplay` |
| `800a39a8` | `SetCaps` | 28 | Short; only call is to `DriverSetCaps` | `DriverSetCaps` | in a table: `sDisplay` |
| `800a39c4` | `DisplayRegisterUnipacUps051b25i` | 72 | Data: `guiDisplayDriverCount`, `gpsDisplays`, `sDisplay` | — | `HceRegisterLcd` |
| `800a3a0c` | `LCDMtxWrite` | 56 | Data: `uwFormatConvertMatrix` | `DriverWriteReg` | — |

## Os/Display/Buffer.c

5 functions, `800a3a44` to `800a3e14`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800a3a44` | `LayerQueueCreate` | 348 | Texts: `Frame buffers for display queue`, `Free frame buffers queue` | `PoolAllocEx`, `_tx_queue_create` | `StillPreviewActive`, `Filter`, `StillVideoStart`, `BrowseScaleStart`, `StillEncoderMain` +1 |
| `800a3ba0` | `LayerQueueDestroy` | 228 |  | `_tx_queue_delete`, `PoolFreeEx`, `_tx_isr_unregister` | `StillPreviewStop`, `Filter`, `StillVideoStop`, `BrowseScaleDisplayClose`, `StillEncoderMain` +1 |
| `800a3c84` | `LayerQueuePop` | 88 |  | `_tx_queue_receive` | `StillPreviewLDCMain`, `StillPreviewFreeYUVBuffers`, `StillPreviewStop`, `Filter`, `StillVideoStop` +7 |
| `800a3cdc` | `LayerQueuePush` | 312 | Data: `evDisplay` | `_tx_queue_send`, `_tx_event_flags_set` | `DirectBufferUnlock`, `StillPreviewAbortSequence`, `StillPreviewLDCMain`, `StillPreviewCreateYUVBuffers`, `StillPreviewActive` +7 |
| `800a3e14` | `LayerQueueEnable` | 188 | Texts: `Failed assertion '%s' at line %d of '%s'.`, `ulFrameRate != 0` | `_tx_isr_resume`, `DisplayGetCaps`, `__udivdi3`, `__assfail` | `StillPreviewCreateYUVBuffers`, `StillPreviewActive`, `Filter`, `StillVideoStart`, `BrowseScaleStart` +3 |

## Between Os/Display/Buffer.c and Ip/Vopu/Vopu.c

8 functions, `800a3ed0` to `800a424c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800a3ed0` | `LayerQueueDisable` | 88 | Calls through a pointer | `DisplayVopuServerHold`, `_tx_isr_suspend`, `DisplayVopuServerRelease` | `ConfigImageLayer`, `IsrOsd`, `StillPreviewFreeYUVBuffers`, `StillPreviewStop`, `Filter` +5 |
| `800a3f28` | `LayerQueueContinue` | 36 |  | — | `StillPreviewFreeYUVBuffers`, `StillPreviewStop`, `StillPreviewMain`, `Filter`, `StillVideoStop` +6 |
| `800a3f4c` | `LayerQueueResume` | 36 |  | — | `IfUnfreezeDisplayLayer` |
| `800a3f70` | `LayerQueueFreeze` | 20 |  | — | `IfGetDisplayTimestamp` |
| `800a3f84` | `LayerQueueRequestFreeze` | 16 |  | — | `IfFreezeDisplayLayer` |
| `800a3f94` | `LayerQueueRelease` | 312 |  | `_tx_isr_suspend`, `_tx_queue_send`, `_tx_queue_receive`, `DisplayVopuServerRelease`, `_tx_isr_resume` +1 | — |
| `800a40cc` | `LayerQueueFlush` | 384 | Data: `evDisplay`, `txVopuIsr` | `_tx_isr_suspend`, `_tx_queue_flush`, `_tx_queue_send`, `_tx_queue_receive`, `_tx_event_flags_set` +3 | `StillPreviewFreeYUVBuffers`, `StillPreviewStop`, `Filter`, `IfGetDisplayTimestamp`, `IfFlushDisplayLayer` +5 |
| `800a424c` | `LayerResetFrameDuration` | 12 |  | — | `IfGetDisplayTimestamp` |

## Ip/Vopu/Vopu.c

28 functions, `800a5aa0` to `800a96d0`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800a5aa0` | `VOPU_Init` | 664 | Texts: `No such module - %d!`, `Vopu`, `txRtQueue`. Data: `uiFirstTime.0`, `byInUse`, `byDirty` +14 | `Printf_B`, `_tx_isr_register`, `_tx_isr_unmask`, `DeinitOppClients`, `DcuClientOpen` +4 | `VOPU_InitAll` |
| `800a5d38` | `VOPU_GetInputParams` | 68 | Data: `sTerminals`, `byCurrMode` | — | `_VOPU_LoadAll` |
| `800a5d7c` | `VOPU_SetInputParams` | 140 | Data: `sTerminals`, `byRecalcNeeded` | `memcmp` | `_VOPU_CommitAll`, `VOPU_SetInputParamsToDefaults` |
| `800a5e08` | `VOPU_Enable` | 120 | Texts: `No such module - %d!` | `Printf_B` | `VOPU_RunRtChain`, `VOPU_RunNonRtChain` |
| `800a5e80` | `VOPU_Go` | 196 | Texts: `No such module - %d!`. Data: `byInProgress`, `uiOppIsrCnt`, `uiOmuIsrCnt` +1 | `Printf_B` | `VOPU_RunRtChain`, `VOPU_RunNonRtChain`, `VOPU_RunNonRtChainOnce`, `Go` |
| `800a5f44` | `VOPU_GetMode` | 12 | Returns `byCurrMode` | — | `FnVopuNonRtLine`, `FnVopuLine`, `VOPU_RunRtChain`, `VOPU_RunNonRtChain`, `VOPU_StopRtChain` +4 |
| `800a5f50` | `VOPU_Cleanup` | 612 | Texts: `No such module - %d!`. Data: `txVopuEvent`, `ulOppFlags`, `byActiveLayers` +12 | `Printf_B`, `_tx_event_flags_get`, `VOPU_GetMode`, `DcuClientStop` | `VOPU_RunNonRtChainOnce`, `Wait` |
| `800a61b4` | `VOPU_Disable` | 116 | Texts: `No such module - %d!` | `Printf_B` | `VOPU_StopRtChain`, `VOPU_StopNonRtChain` |
| `800a6228` | `VOPU_Destroy` | 236 | Texts: `No such module - %d!`. Data: `hImage1Client`, `hImage1BlockClient`, `hImage2Client` +6 | `Printf_B`, `DcuClientClose` | — |
| `800a6314` | `VOPU_SetBuffer` | 388 | Texts: `No such buffer!`. Data: `sLatchedHwBuffer2`, `sImage1`, `sImage2` +6 | `Printf_B` | `FnVopuNonRtLine`, `FnVopuLine`, `Go` |
| `800a6498` | `VOPU_GetBuffer` | 316 | Texts: `No such buffer!`. Data: `sLatchedHwBuffer2`, `_fx_directory_free_search`, `sImage1` +7 | `Printf_B` | `FnVopuLine`, `IsrDisplayHandleSeamlessBuffer` |
| `800a65d4` | `VOPU_SetMode` | 184 | Data: `sTerminals`, `byCurrMode`, `byOutputClientOwner` +1 | — | `DisplayVopuOn`, `Go` |
| `800a668c` | `IsrOppVsync` | 416 | Texts: `VOPU Catastrophe - can't send to message queue!`. Data: `uiOppIsrCnt`, `byCurrMode`, `txVopuEvent` +4 | `_tx_event_flags_set`, `memset`, `_tx_queue_send`, `PoolAllocEx`, `_tx_queue_receive` +2 | via pointer: `VOPU_Init` |
| `800a682c` | `IsrOmuVsync` | 420 | Texts: `VOPU Catastrophe - can't send to message queue!`. Data: `uiOmuIsrCnt`, `byCurrMode`, `txVopuEvent` +4 | `_tx_event_flags_set`, `memset`, `_tx_queue_send`, `PoolAllocEx`, `_tx_queue_receive` +2 | via pointer: `VOPU_Init` |
| `800a69d0` | `IsrOfpVsync` | 56 | Data: `uiOfpIsrCnt`, `txVopuEvent` | `_tx_event_flags_set` | via pointer: `VOPU_Init` |
| `800a6a08` | `OPP_IM1_PIXEL_SIZE` | 24 | Data: `sTerminals` | — | `FnVopuNonRtLine`, `FnVopuLine`, `VOPU_HandleLine` |
| `800a6a20` | `OPP_IM2_PIXEL_SIZE` | 24 | Data: `sTerminals` | — | `FnVopuNonRtLine`, `FnVopuLine`, `VOPU_HandleLine` |
| `800a6a38` | `VOPU_WriteOppRegs` | 3224 | Data: `sVariables` | — | `VOPU_RunRtChain`, `VOPU_RunNonRtChain`, `VOPU_Submit` |
| `800a76d0` | `VOPU_WriteOmuRegs` | 2584 | Data: `sVariables` | — | `VOPU_RunRtChain`, `VOPU_RunNonRtChain`, `VOPU_Submit` |
| `800a80e8` | `VOPU_WriteOfpRegs` | 160 | Data: `sVariables` | — | `VOPU_RunRtChain`, `VOPU_Submit` |
| `800a8188` | `VOPU_Submit` | 3592 | Texts: `No such module - %d!`, `VOPU Catastrophe - can't find first message!`. Data: `byCurrMode`, `sImage1`, `sImage2` +29 | `Printf_B`, `VOPU_WriteOppRegs`, `VOPU_WriteOmuRegs`, `VOPU_GetMode`, `memset` +10 | `VOPU_NonRtLine`, `VOPU_HandleLine` |
| `800a8f90` | `VOPU_NonRtLine` | 164 | Data: `byCurrMode`, `txVopuEvent` | `VOPU_Submit`, `_tx_event_flags_set` | `FnVopuNonRtLine`, `Go` |
| `800a9034` | `VOPU_HandleLine` | 756 | Texts: `VOPU Catastrophe - can't send to message queue!`. Data: `byCurrMode`, `sNewMessage`, `sVariables` +6 | `memset`, `OPP_IM1_PIXEL_SIZE`, `OPP_IM2_PIXEL_SIZE`, `_tx_queue_send`, `VOPU_Submit` +5 | `VopuServerMain`, `Go` |
| `800a9328` | `VOPU_CalcVars` | 472 | Data: `byRecalcNeeded`, `sVariables`, `sTerminals` +1 | `doTheExcel`, `DisplayGetInterlaced` | `_VOPU_CommitAll`, `VOPU_RunRtChain`, `VOPU_RunNonRtChain` |
| `800a9500` | `VOPU_SetInputParamsToDefaults` | 152 | Texts: `VOPU: Over precision!!!` | `VOPU_GetBackgroundColor`, `VOPU_SetInputParams` | `VOPU_InitAll`, `DisplayVopuOff` |
| `800a9598` | `_VOPU_SetActiveLayers` | 152 | Data: `byActiveLayers` | — | `FnVopuNonRtLine`, `FnVopuLine`, `Go` |
| `800a9630` | `VOPU_CleanupWritebackBuffers` | 160 | Data: `ppbyLastBuffer`, `uiLastBufferIndex` | `PoolFreeEx` | `VOPU_StopRtChain` |
| `800a96d0` | `VOPU_CreateDummyFrame` | 304 | Data: `sNewMessage`, `sTerminals`, `uiLastBufferIndex` +3 | `memset`, `PoolAllocEx`, `_tx_queue_send` | `VOPU_RunRtChain` |

## Between Ip/Vopu/Vopu.c and Ip/Vopu/AutoExcel.c

19 functions, `800a9800` to `800a9b78`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800a9800` | `OFP_PIXEL_SIZE` | 8 | Always returns 3 | — | — |
| `800a9808` | `OMU_PIXEL_SIZE` | 24 | Data: `sTerminals` | — | — |
| `800a9820` | `OSD_PIXEL_SIZE` | 40 | Data: `sTerminals` | — | — |
| `800a9848` | `VOPU_SetTopField` | 12 | Sets `bTopField` | — | `IsrDisplay` |
| `800a9854` | `VOPU_GetTopField` | 12 | Returns `bTopField` | — | — |
| `800a9860` | `VOPU_SetVerScale` | 20 | Data: `uiMif2Numerator`, `uiMif2Denominator` | — | `FnVopuNonRtLine`, `FnVopuLine` |
| `800a9874` | `VOPU_SetFirstBuffer` | 12 | Sets `bFirstBuffer` | — | `Show` |
| `800a9880` | `_VOPU_SetBackGroundColor` | 36 | Data: `sTerminals`, `sVariables` | — | `VOPU_SetBackgroundColor` |
| `800a98a4` | `VOPU_SetNormalMode` | 20 | Data: `bNormalMode` | — | `AppSetVopuMode` |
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

1 function, `800a9b94` to `800a9b94`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800a9b94` | `divFixFix` | 180 | Texts: `VOPU: Over precision!!!`. Data: `bNormalMode` | `OsSysHaltEx`, `__divdi3` | `doTheExcel` |

## Between Ip/Vopu/AutoExcel.c and Ip/Vopu/VOPUExcelFixPt.c

3 functions, `800a9c48` to `800a9dac`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800a9c48` | `minOverArrayFloat` | 180 |  | `__fixunssfsi`, `__ltsf2` | — |
| `800a9cfc` | `maxOverArrayFloat` | 176 |  | `__fixunssfsi`, `__gtsf2` | — |
| `800a9dac` | `sumOverArrayFloat` | 144 |  | `__fixunssfsi`, `__addsf3` | — |

## Ip/Vopu/VOPUExcelFixPt.c

1 function, `800a9e3c` to `800a9e3c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800a9e3c` | `doTheExcelInit` | 92 | Data: `psVopuData` | `PoolAllocEx` | `doTheExcel` |

## Between Ip/Vopu/VOPUExcelFixPt.c and Os/Fs/Fx/fx\_fwb.c

1 function, `800a9e98` to `800a9e98`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800a9e98` | `doTheExcel` | 78728 | Data: `psVopuData`, `StripID` | `doTheExcelInit`, `divFixFix`, `memset`, `minOverArray`, `power` +2 | `VOPU_CalcVars` |

## GDI: graphics primitives

12 functions, `800da888` to `800db75c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800da888` | `SetPixel` | 60 |  | — | in a table: `sDcOsd8` |
| `800da8c4` | `GetPixel` | 68 |  | — | in a table: `sDcOsd8` |
| `800da908` | `FillRect` | 248 |  | `memset` | in a table: `sDcOsd8` |
| `800daa00` | `FloodFill` | 172 |  | — | in a table: `sDcOsd8` |
| `800daaac` | `DrawLine` | 576 |  | `memset` | in a table: `sDcOsd8` |
| `800dacec` | `BlitFont` | 552 |  | — | in a table: `sDcOsd8` |
| `800daf14` | `StretchBlitFont` | 752 |  | — | in a table: `sDcOsd8` |
| `800db204` | `SelectPalette` | 8 | Empty: does nothing | — | in a table: `sDcOsd8` |
| `800db20c` | `Blit` | 588 |  | `memmove` | in a table: `sDcOsd8` |
| `800db458` | `StretchBlit` | 572 |  | — | in a table: `sDcOsd8` |
| `800db694` | `Flip` | 200 |  | — | in a table: `sDcOsd8` |
| `800db75c` | `DrawPoly` | 240 |  | — | in a table: `sDcOsd8` |

## Os/Gdi/FileFormat/Zbm.c

4 functions, `800db84c` to `800dbfe8`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800db84c` | `GdiLoadZbmEx` | 1232 |  | `memset`, `_fx_directory_information_get`, `PoolAllocEx`, `_fx_file_open`, `_fx_file_read` +4 | `GdiDrawZbm`, `DirectLoadBitmapEx` |
| `800dbd1c` | `GdiDrawZbmEx` | 576 | Calls through a pointer | `GdiMapAllPoints`, `GdiMapOriginPoints`, `GdiMapVirtualCoord`, `GdiMapInvisibleFrame`, `GdiFlipRect` +3 | `GdiDrawZbm`, `GdiDrawZbmBuffer`, `DirectDrawBitmap`, `DirectDrawBitmapEx` |
| `800dbf5c` | `GdiDrawZbm` | 140 |  | `GdiLoadZbmEx`, `GdiDrawZbmEx`, `GdiDeleteBitmap` | `AppOsdDrawFile` |
| `800dbfe8` | `GdiParseZbmBuffer` | 876 |  | `memset`, `memcpy`, `PoolAllocEx`, `GdiCreateBitmapEx`, `CPU_FlushDCacheRegion` | `GdiDrawZbmBuffer` |

## Between Os/Gdi/FileFormat/Zbm.c and Os/Gdi/Gdi.c

43 functions, `800dc354` to `800df1e0`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800dc354` | `GdiDrawZbmBuffer` | 120 |  | `GdiParseZbmBuffer`, `GdiDrawZbmEx`, `GdiDeleteBitmap` | `DirectDrawBitmapBuffer` |
| `800dc3cc` | `GdiStringLength` | 100 |  | `strlen` | `GdiTextOut`, `GdiDrawText`, `GdiGetTextExtentPoint`, `GdiGetTextRect` |
| `800dc430` | `GdiSetDoubleByte` | 24 |  | — | `GdiSetDoubleByteByZst`, `GdiGetTextExtentPointById`, `GdiTextOutId`, `GdiDrawTextId` |
| `800dc448` | `GdiSetDoubleByteByZst` | 44 |  | `GdiSetDoubleByte` | `GdiGetTextExtentPointById`, `GdiTextOutId`, `GdiDrawTextId` |
| `800dc474` | `ConvertDBTextEncodeFormat` | 2548 | Texts: `UNICODE`, `GBK`, `Hangual` | `strcmp`, `memset`, `strlen`, `strcpy` | `GdiTextOutDB` |
| `800dce68` | `GdiTextOutDB` | 916 | Texts: `Incorrect database font format`, `Unable to recognize the text decode format value…`, `UNICODE` +5. Data: `ulParamZLightLTable` | `GdiMapAllPoints`, `Printf_B`, `ConvertDBTextEncodeFormat`, `strcmp`, `strcpy` +1 | `AppDBTextOut` |
| `800dd1fc` | `GdiTextOut` | 252 | Calls through a pointer | `GdiMapAllPoints`, `CPU_FlushDCacheRegion`, `GdiStringLength` | `GdiTextOutId`, `AppOsdTextOut`, `AppGrDrawText`, `MonitorGStabilizerCapture`, `MonitorTranscoderCapture` |
| `800dd2f8` | `GdiDrawText` | 516 | Calls through a pointer | `GdiMapAllPoints`, `CPU_FlushDCacheRegion`, `GdiStringLength` | `GdiDrawTextId`, `AppOsdDrawText`, `IndexSelect`, `IndexDrawScreen`, `StillCaptureStampDateEx` +3 |
| `800dd4fc` | `GdiGetTextExtentPoint` | 144 | Calls through a pointer | `GdiStringLength` | `GdiGetTextExtentPointById`, `DirectGetTextExtent`, `StillCaptureStampDateQuickPreview` |
| `800dd58c` | `GdiGetTextExtentPointById` | 204 |  | `GdiSetDoubleByteByZst`, `GdiGetTextExtentPoint`, `GdiSetDoubleByte` | `DirectGetTextExtentById` |
| `800dd658` | `GdiTextOutId` | 224 |  | `GdiSetDoubleByteByZst`, `GdiTextOut`, `GdiSetDoubleByte` | `AppOsdTextOutId`, `AppGrDrawTextId` |
| `800dd738` | `GdiDrawTextId` | 228 |  | `GdiSetDoubleByteByZst`, `GdiDrawText`, `GdiSetDoubleByte` | `AppOsdDrawTextId` |
| `800dd81c` | `GdiGetTextRect` | 400 | Calls through a pointer | `GdiStringLength` | `GetDateStampRect`, `GetDateStampRectLdc` |
| `800dd9ac` | `FillRect` | 64 | Calls through a pointer | — | `DrawFrame`, `GdiDrawFilledRoundFrame`, `GdiDrawRoundFrame`, `GdiFillRect`, `GdiDrawRectFrame` |
| `800dd9ec` | `DrawFrame` | 280 |  | `GdiCopyRect`, `FillRect`, `GdiDeflateRect` | `GdiDrawFrame`, `GdiDrawRectFrame` |
| `800ddb04` | `GdiInvertRect` | 8 | Empty: does nothing | — | — |
| `800ddb0c` | `GdiMoveTo` | 40 |  | — | — |
| `800ddb34` | `GdiMapVirtualCoord` | 124 |  | — | `GdiDrawZbmEx`, `GdiMapVirtualPoint`, `GdiDrawFilledCircle`, `GdiDrawCircle`, `GdiSelectFont` +10 |
| `800ddbb0` | `GdiScaleByInvisibleFrame` | 92 |  | — | `GdiDrawFilledCircle`, `GdiDrawCircle`, `GdiSelectFont`, `GdiSetTextCharacterExtra`, `GdiSetTextSize` +3 |
| `800ddc0c` | `DrawFilledCircle` | 352 | Calls through a pointer | — | `GdiDrawFilledRoundFrame`, `GdiDrawFilledCircle` |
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
| `800de228` | `GdiStretchBlt` | 260 | Calls through a pointer | `GdiMapAllPoints`, `CPU_FlushDCacheRegion` | — |
| `800de32c` | `GdiBitBlt` | 228 | Calls through a pointer | `GdiMapAllPoints`, `CPU_FlushDCacheRegion` | — |
| `800de410` | `GdiDrawFilledRoundFrame` | 468 |  | `GdiSetRect`, `GdiMapAllPoints`, `DrawFilledCircle`, `FillRect`, `CPU_FlushDCacheRegion` | `AppOsdDrawShape`, `AppGrDrawShape` |
| `800de5e4` | `GdiDrawRoundFrame` | 1132 | Calls through a pointer | `GdiSetRect`, `GdiMapAllPoints`, `FillRect`, `CPU_FlushDCacheRegion`, `GdiInflateRect` | `AppOsdDrawShape`, `AppGrDrawShape` |
| `800dea50` | `GdiDrawFilledCircle` | 176 |  | `GdiMapAllPoints`, `GdiMapVirtualCoord`, `GdiScaleByInvisibleFrame`, `DrawFilledCircle`, `CPU_FlushDCacheRegion` | `AppOsdDrawShape`, `AppGrDrawShape` |
| `800deb00` | `GdiDrawCircle` | 688 | Calls through a pointer | `GdiMapAllPoints`, `GdiMapVirtualCoord`, `GdiScaleByInvisibleFrame`, `CPU_FlushDCacheRegion` | `AppOsdDrawShape`, `AppGrDrawShape` |
| `800dedb0` | `GdiFloodFill` | 296 | Calls through a pointer | `GdiMapAllPoints`, `CPU_FlushDCacheRegion` | — |
| `800deed8` | `GdiFillRect` | 156 |  | `GdiMapAllPoints`, `FillRect`, `CPU_FlushDCacheRegion` | `AppOsdDrawShape`, `AppOsdCleanup`, `IndexDrawScreen`, `BrowseMenuStart`, `AppGrDrawShape` |
| `800def74` | `GdiDrawFrame` | 176 |  | `GdiCopyRect`, `GdiMapAllPoints`, `DrawFrame`, `CPU_FlushDCacheRegion` | `PipDrawRect`, `AppOsdDrawShape`, `IndexSelect`, `AppGrDrawShape` |
| `800df024` | `GdiDrawRectFrame` | 228 |  | `GdiSetRect`, `GdiMapAllPoints`, `DrawFrame`, `GdiDeflateRect`, `FillRect` +1 | `AppOsdDrawShape`, `AppGrDrawShape` |
| `800df108` | `GdiGetPixel` | 76 | Calls through a pointer | `GdiMapAllPoints` | — |
| `800df154` | `GdiSetPixel` | 140 | Calls through a pointer | `GdiMapAllPoints`, `CPU_FlushDCacheRegion` | `AppGrDrawGraphics` |
| `800df1e0` | `GdiScaleByInvisibleFrameInv` | 84 |  | — | `GdiDrawZbmEx`, `GdiDrawPngEx`, `GdiDrawJpeg`, `AppGrDrawAlpha` |

## Os/Gdi/Gdi.c

3 functions, `800df234` to `800df918`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800df234` | `ResizeScanTable` | 472 |  | `PoolAllocEx`, `PoolFreeEx` | `ScanLinePoints`, `GdiDrawPoly` |
| `800df40c` | `ScanLinePoints` | 1292 |  | `ResizeScanTable` | `GdiDrawPoly` |
| `800df918` | `GdiDrawPoly` | 1448 | Data: `sScanTable.0` | `GdiMapAllPoints`, `PoolFreeEx`, `PoolAllocEx`, `ScanLinePoints`, `CPU_FlushDCacheRegion` +1 | `DrawThickLine`, `AppGrDrawGraphics` |

## Between Os/Gdi/Gdi.c and Os/Gdi/FileFormat/Zst.c

4 functions, `800dfec0` to `800e037c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800dfec0` | `DrawThickLine` | 648 |  | `__floatsidf`, `sqrt`, `__gtdf2`, `__divdf3`, `__muldf3` +4 | `GdiDrawLine`, `GdiLineTo` |
| `800e0148` | `GdiDrawLine` | 256 | Calls through a pointer | `DrawThickLine`, `CPU_FlushDCacheRegion`, `GdiMapAllPoints` | `AppGrDrawGraphics` |
| `800e0248` | `GdiLineTo` | 308 | Calls through a pointer | `DrawThickLine`, `CPU_FlushDCacheRegion`, `GdiMapAllPoints` | — |
| `800e037c` | `GdiSetOsdTransparentOpaque` | 56 | Data: `sDcOsd8` | — | `AppSetParamLong` |

## Os/Gdi/FileFormat/Zst.c

2 functions, `800e03b4` to `800e043c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800e03b4` | `GdiFreeZst` | 136 |  | `PoolFreeEx` | `GdiLoadZstFile`, `AppLoadStringFile`, `AppGrStringPreLoadConfig`, `AppGrPreLoadStringFile`, `AppGrUsePreLoadedString` |
| `800e043c` | `GdiLoadZstFile` | 816 | Data: `GraphGetEvent` | `memset`, `_fx_directory_information_get`, `PoolAllocEx`, `_fx_file_open`, `_fx_file_read` +4 | `AppLoadStringFile`, `AppGrPreLoadStringFile` |

## Between Os/Gdi/FileFormat/Zst.c and Os/Gdi/Display.c

2 functions, `800e076c` to `800e0774`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800e076c` | `GdiSetPreloadStatus` | 8 |  | — | `AppLoadStringFile`, `AppGrPreLoadStringFile` |
| `800e0774` | `GdiGetPreloadStatus` | 8 |  | — | `AppLoadStringFile`, `AppGrUsePreLoadedString` |

## Os/Gdi/Display.c

6 functions, `800e077c` to `800e096c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800e077c` | `GdiCreateDisplayContextEx` | 140 |  | `PoolAllocEx` | `PipLayerCreate`, `PipLayerCustomCreate`, `PipDrawRect`, `AppOsdCreateBufferEx`, `AppOsdScaleSetMode` +13 |
| `800e0808` | `GdiCopyDisplayContext` | 76 |  | — | `AppOsdDuplicateBuffer`, `AppOsdDuplicateAttr`, `AppOsdStretchToDisplay`, `StillCaptureStampDateEx` |
| `800e0854` | `GdiDeleteDisplayContext` | 140 |  | `PipLayerClearSavedDisplayContext`, `PoolFreeEx`, `GdiDeleteBitmap` | `PipLayerDestroy`, `PipDrawRect`, `AppOsdDestroyBufferEx`, `AppOsdDeleteBuffers`, `BrowseIndexEnd` +10 |
| `800e08e0` | `GdiGetDisplayContext` | 132 |  | `PoolAllocEx` | `GdiBeginPaint` |
| `800e0964` | `GdiGetDisplayMemoryBuffer` | 8 |  | — | `AppOsdSelectDisplayContext`, `IndexSelect`, `BrowseIndexDisplayScreen`, `IndexDrawScreen`, `BrowseMenuShowBuffer` +2 |
| `800e096c` | `GdiReleaseDisplayContext` | 44 | Short; only call is to `PoolFreeEx` | `PoolFreeEx` | `GdiEndPaint` |
