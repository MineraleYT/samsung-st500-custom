# Sistema operativo e hardware: funzioni, parte 1 di 3

[Inizio](../README.md) · [Sistema operativo e hardware](README.md) · [successiva](funzioni-02.md)

## Funzioni sparse

7 funzioni, da `8000026c` a `bfc089ec`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8000026c` | `_tx_increment_compare` | 52 | Dati: `gulTimerQuantum` | `_tx_thread_context_restore` | — |
| `800002a0` | `_tx_not_interrupt_5` | 48 |  | `_tx_isr_handle_interrupt`, `_tx_thread_context_restore` | — |
| `800002d0` | `_tx_error_exceptions` | 76 |  | `_tx_isr_handle_exception`, `_tx_thread_context_restore` | — |
| `80000754` | `CopRtosDone` | 24 | Breve; unica chiamata a `main`. Dati: `IPC_ProcForBoot` | `main` | — |
| `80093610` | `CopCopy` | 456 | Testi: `Invalid copy method %d`, `CopCopy - no dma handle for address 0x%x`, `CopCopy - No more available dma channels (%d)`. Dati: `hCopDma` | `Printf_B`, `DmaGetHandleByAddress`, `DmaWrite`, `memcpy`, `DmaRead` | `CopInit` |
| `80751bd0` | `UartInit` | 36 |  | — | — |
| `bfc089ec` | `tx_counter_get_scratchpad` | 16 |  | — | — |

## Inizializzazione periferiche

8 funzioni, da `800069b0` a `80007778`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800069b0` | `IpConfigComponent` | 8 | Restituisce sempre 1 | — | `DrcProcessImage`, `ChromaticAberrationWriteRegisterBlock`, `Go`, `Go`, `PathSetCodecOwnerId` +1 |
| `800069b8` | `IpComponentConfiguration` | 8 | Vuota: non fa nulla | — | — |
| `80007288` | `IsrAdc` | 500 | Dati: `psAdcParams`, `bFirst.0` | `READ_HW_VER_C10`, `_tx_event_flags_set` | via puntatore: `AdcInit`, `CopAdcInit` |
| `8000747c` | `AdcInit` | 264 | Testi: `AdcCpu`. Dati: `psAdcParams`, `sAdcParams` | `_tx_thread_interrupt_control`, `_tx_event_flags_create`, `_tx_isr_register`, `_tx_isr_unmask` | `AppInitAdc` |
| `80007584` | `CopAdcInit` | 148 | Testi: `AdcCop`. Dati: `psAdcParams` | `_tx_thread_interrupt_control`, `_tx_event_flags_create`, `_tx_isr_register` | `CopPrimaryBoot` |
| `80007618` | `AdcUnitEnable` | 200 | Dati: `psAdcParams` | `_tx_thread_interrupt_control` | `DirectAdcUnitEnable`, `Init` |
| `800076e0` | `AdcSetDelay` | 152 | Dati: `gulChipFreq`, `psAdcParams` | `_tx_thread_interrupt_control` | `AdcMode`, `AppSetParamLong` |
| `80007778` | `AdcMode` | 340 | Dati: `psAdcParams` | `_tx_thread_interrupt_control`, `AdcSetDelay` | `AppInitAdc`, `AppSetParamLong`, `Init` |

## Os/Adc/Adc.c

5 funzioni, da `800078cc` a `80007cc0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800078cc` | `AdcRead` | 852 | Testi: `Failed to create inter-processor mutex`. Dati: `ulAdcInterProcMutex`, `psAdcParams`, `sStaticOsThreadTable_Cop` | `InterProcessorMutexGetEx`, `_tx_thread_interrupt_control`, `InterProcessorMutexPutEx`, `InterProcessorMutexCreate`, `READ_HW_VER_C10` +3 | `AdcReadDirect`, `Read` |
| `80007c20` | `AdcReadDirect` | 68 | Dati: `psAdcParams` | `AdcRead` | `AppGetParamLong` |
| `80007c64` | `AdcSetFlags` | 76 | Dati: `psAdcParams` | `_tx_thread_interrupt_control` | `AppSetParamLong` |
| `80007cb0` | `AdcGetDelay` | 16 | Dati: `psAdcParams` | — | — |
| `80007cc0` | `AdcCreateInterProcessorMutex` | 96 | Testi: `Failed to create inter-processor mutex`. Dati: `ulAdcInterProcMutex` | `InterProcessorMutexCreate`, `OsSysHaltEx` | `AppInitCop` |

## Tra Os/Adc/Adc.c e Os/Allocator/Virtual/Virtual.c

1 funzioni, da `80007d20` a `80007d20`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80007d20` | `AdcStoreScrpInfo` | 68 | Dati: `psAdcParams`, `ulScrpAdcConfig` | — | `ScratchpadModeThread` |

## Os/Allocator/Virtual/Virtual.c

8 funzioni, da `80007e90` a `800080bc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80007e90` | `Alloc` | 168 | Dati: `sVirtualChunks` | `PoolAllocEx`, `DcuVirtualGetAddress`, `ListAddHead` | in tabella: `gsVirtualProc` |
| `80007f38` | `Free` | 196 | Dati: `sVirtualChunks`, `gsGpioIsr` | `ListGetHead`, `ListGetNext`, `ListRemove`, `DcuVirtualSpaceUnmap`, `PoolFreeEx` | in tabella: `gsVirtualProc` |
| `80007ffc` | `Get` | 8 | Restituisce sempre 0 | — | in tabella: `gsVirtualProc` |
| `80008004` | `Calloc` | 8 | Restituisce sempre 0 | — | in tabella: `gsVirtualProc` |
| `8000800c` | `Realloc` | 8 | Restituisce sempre 0 | — | in tabella: `gsVirtualProc` |
| `80008014` | `CreateDirect` | 160 | Testi: `***************************`. Dati: `gsVirtualProc` | `PoolCallocEx`, `DcuVirtualSpaceOpenDirect` | in tabella: `gsVirtualProc` |
| `800080b4` | `Create` | 8 | Restituisce sempre 0 | — | in tabella: `gsVirtualProc` |
| `800080bc` | `Destroy` | 68 |  | `DcuVirtualSpaceClose`, `PoolFreeEx` | in tabella: `gsVirtualProc` |

## Tra Os/Allocator/Virtual/Virtual.c e Os/Allocator/Page/Page.c

10 funzioni, da `80008100` a `800087c4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80008100` | `Dump` | 292 | Testi: `************************************************…`, `******************** ALLOCATED VIRTUAL CHUNKS **…`, `Chunk 0x%X - 0x%x %4d %d` +4. Dati: `sVirtualChunks`, `byGammaLut.13`, `_libc_data` | `Printf_B`, `ListGetHead`, `fprintf`, `ListGetNext`, `DcuVirtualDump` +1 | in tabella: `gsVirtualProc` |
| `80008224` | `LeakDetectReset` | 8 | Vuota: non fa nulla | — | in tabella: `gsVirtualProc` |
| `8000822c` | `Commit` | 168 | Testi: `ERROR`. Dati: `sVirtualChunks`, `byGammaLut.13` | `ListGetHead`, `ListGetNext`, `Printf_B`, `DcuVirtualSpaceMap` | in tabella: `gsVirtualProc` |
| `800082d4` | `Alloc` | 140 |  | `_tx_thread_interrupt_control` | `Calloc`, `Realloc` |
| `80008360` | `Free` | 408 | Testi: `Free for non-allocated area`, `Release memory is not a page`, `Free for freed area` +1 | `OsSysHaltEx`, `_tx_thread_interrupt_control` | `Realloc` |
| `800084f8` | `Get` | 304 | Testi: `Get for non-allocated page`, `unknown`, `Get for non-page memory` | `OsSysHaltEx`, `_tx_thread_interrupt_control` | in tabella: `gsPageProc` |
| `80008628` | `Calloc` | 84 |  | `Alloc`, `memset` | in tabella: `gsPageProc` |
| `8000867c` | `Realloc` | 124 |  | `Alloc`, `Free` | in tabella: `gsPageProc` |
| `800086f8` | `Init` | 204 | Dati: `gsPageProc` | `memset` | `CreateDirect`, `Create` |
| `800087c4` | `CreateDirect` | 100 |  | `Init` | in tabella: `gsPageProc` |

## Os/Allocator/Page/Page.c

2 funzioni, da `80008828` a `80008924`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80008828` | `Create` | 252 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `FALSE` | `PoolAllocEx`, `Init`, `PoolCallocEx`, `__assfail` | in tabella: `gsPageProc` |
| `80008924` | `Destroy` | 60 |  | `PoolFreeEx` | in tabella: `gsPageProc` |

## Tra Os/Allocator/Page/Page.c e Os/Allocator/Statistics.c

13 funzioni, da `80008960` a `800097a4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80008960` | `Dump` | 60 | Testi: `Total pages %d`, `Allocated pages %d` | `Printf_B` | in tabella: `gsPageProc` |
| `8000899c` | `LeakDetectReset` | 8 | Vuota: non fa nulla | — | in tabella: `gsPageProc` |
| `800089a4` | `PoolInfoInit` | 96 | Dati: `sMallocInfo`, `ulPseudoMallocLastDramAddr`, `ulBadAddr` | `memset` | `tx_application_define` |
| `80008a04` | `PoolInfoLock` | 8 | Vuota: non fa nulla | — | `OsSysBoostPriority` |
| `80008a0c` | `PoolInfoUnlock` | 8 | Vuota: non fa nulla | — | `OsSysRestorePriority` |
| `80008a14` | `PoolGetPoolId` | 48 | Dati: `hGlobalPool`, `hSmallGlobalPool` | — | `PoolInfoStore`, `PoolInfoFree` |
| `80008a44` | `PoolGetPoolStatOffset` | 32 |  | — | `PoolInfoStore`, `PoolInfoFree`, `PoolInfoDump`, `PoolInfoCheckOverflow` |
| `80008a64` | `PoolInfoStore` | 536 | Testi: `Not enough space for holding malloc info`, `Malloc info is not checked for pool %d`. Dati: `sMallocInfo`, `uiMaxAllocations`, `ulCurrPoolSize` +3 | `PoolGetPoolId`, `PoolGetPoolStatOffset`, `_tx_thread_interrupt_control`, `GetAllocSize`, `fwrite` +1 | `ChunkRemoveAndSplit`, `Alloc`, `Realloc` |
| `80008c7c` | `PoolInfoPrintEntry` | 272 | Testi: `%03d. Address: 0x%08X, Size: %8d, Gap: %8d, Flag…`, `File: %s,`, `Line: %d`. Dati: `_libc_data` | `_tx_thread_interrupt_control`, `fprintf` | `PoolInfoFree`, `PoolInfoDump`, `PoolInfoCheckOverflow` |
| `80008d8c` | `PoolInfoFree` | 556 | Testi: `Thread name: %s`, `Address = 0x%08X`, `Free for freed area` +1. Dati: `sMallocInfo`, `uiMaxAllocations`, `ulCurrPoolSize` +3 | `PoolGetPoolId`, `PoolGetPoolStatOffset`, `_tx_thread_interrupt_control`, `GetAllocSize`, `OsSysBoostPriority` +5 | `Free`, `Realloc` |
| `80008fb8` | `PoolInfoDump` | 1040 | Testi: `Current free space in pool - Unknown!!!`. Dati: `uiMaxAllocations`, `hGlobalPool`, `bInfoOverflowed` +3 | `_tx_thread_interrupt_control`, `PoolGetPoolStatOffset`, `fwrite`, `fprintf`, `GetAllocSize` +2 | `OsSysDump`, `MonitorPoolInfoDump` |
| `800093c8` | `PoolInfoCheckOverflow` | 988 | Testi: `Bad address was overflowed!`, `Value in bad address:`, `0x%08X 0x%08X` +8. Dati: `bFirst.1`, `ulNullData.0`, `ulBadAddr` +4 | `OsSysBoostPriority`, `fwrite`, `fprintf`, `memcmp`, `PoolGetPoolStatOffset` +2 | `OsSysCheckMemoryOverflow` |
| `800097a4` | `PoolPseudoAllocSortTable` | 156 |  | — | `PoolPseudoAllocStartEx`, `PoolPseudoAlloc` |

## Os/Allocator/Statistics.c

4 funzioni, da `80009840` a `80009b3c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80009840` | `PoolPseudoAllocStartEx` | 368 | Dati: `sMallocInfo`, `ulPseudoMallocLastDramAddr` | `PoolAllocEx`, `_tx_thread_interrupt_control`, `GetAllocSize`, `PoolPseudoAllocSortTable` | `PoolPseudoAllocStart`, `PoolGetMaxFreeBufferSize` |
| `800099b0` | `PoolPseudoAllocStart` | 36 | Breve; unica chiamata a `PoolPseudoAllocStartEx`. Dati: `psPseudoAllocTable` | `PoolPseudoAllocStartEx` | `StillCanCaptureImage` |
| `800099d4` | `PoolPseudoAlloc` | 360 | Dati: `psPseudoAllocTable` | `GetAllocSize`, `PoolPseudoAllocSortTable` | `StillCanCaptureImage` |
| `80009b3c` | `PoolPseudoAllocEndEx` | 108 |  | `PoolFreeEx` | `PoolPseudoAllocEnd`, `PoolGetMaxFreeBufferSize` |

## Tra Os/Allocator/Statistics.c e Os/Allocator/Allocator.c

10 funzioni, da `80009ba8` a `8000a260`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80009ba8` | `PoolPseudoAllocEnd` | 48 | Breve; unica chiamata a `PoolPseudoAllocEndEx`. Dati: `psPseudoAllocTable` | `PoolPseudoAllocEndEx` | `StillCanCaptureImage` |
| `80009bd8` | `PoolGetMaxFreeBufferSize` | 168 |  | `PoolPseudoAllocStartEx`, `PoolPseudoAllocEndEx` | `AppGetParamLong` |
| `80009c80` | `PoolGetPoolBySize` | 36 | Dati: `hSmallGlobalPool`, `hGlobalPool` | — | `PoolCreateEx`, `PoolAllocPagesEx`, `PoolAllocEx`, `PoolCallocEx`, `PoolReallocEx` |
| `80009ca4` | `PoolGetPoolByPointer` | 204 | Testi: `***Allocator - pool not found ***`. Dati: `sPools` | `ListGetHead`, `ListGetNext`, `OsSysHaltEx` | `PoolFreeEx`, `PoolReallocEx`, `PoolGetEx` |
| `80009d70` | `PoolHandleFlags` | 684 | Testi: `Thread Name = %s`, `Failed to alloc %d bytes`, `in file %s` +9. Dati: `_libc_data` | `CPU_FlushDCacheRegion`, `_tx_thread_identify`, `fprintf`, `_tx_event_flags_get`, `OsSysBoostPriority` +2 | `PoolAllocEx`, `PoolCallocEx`, `PoolReallocEx` |
| `8000a01c` | `PoolInit` | 40 | Breve; unica chiamata a `ListReset`. Dati: `sPools`, `sVirtualChunks` | `ListReset` | `tx_application_define` |
| `8000a044` | `PoolCreateDirect` | 196 | Testi: `Free Mem`. Dati: `sPools`, `PoolHook`, `gsVirtualProc` +2 | `_tx_event_flags_create`, `ListAddHead` | `tx_application_define`, `CaptureVirtualInit` |
| `8000a108` | `PoolCreateEx` | 260 | Testi: `Free Mem`. Dati: `sPools`, `gsFixedProc`, `gsByteProc` +1 | `_tx_event_flags_create`, `ListAddHead`, `GetAllocSize`, `PoolGetPoolBySize` | `PoolCreateSubPools`, `DebugInit`, `PwmTimerSetMaxObjects`, `DirectPoolCreateTypeEx`, `StabilizerContextAlloc` +14 |
| `8000a20c` | `PoolDestroy` | 84 | Dati: `sPools` | `ListRemove`, `_tx_event_flags_delete` | `PwmTimerSetMaxObjects`, `StabilizerContextFree`, `SensorCleanQueues`, `DcfInit`, `DirectPoolDestroy` +11 |
| `8000a260` | `PoolFreePagesEx` | 224 | Chiama tramite puntatore | `_tx_event_flags_set` | `PoolCallocPagesEx`, `PoolAllocPagesEx`, `PoolFreeEx`, `PoolReallocEx`, `StillCreateFile` +4 |

## Os/Allocator/Allocator.c

9 funzioni, da `8000a340` a `8000b1f0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8000a340` | `PoolCallocPagesEx` | 692 | Testi: `***Allocator - out of memory***`, `Thread name: %s`, `Failed to alloc %d pages` +6 | `CPU_FlushDCacheRegion`, `_tx_thread_identify`, `OsSysHaltEx`, `fprintf`, `_tx_event_flags_get` +1 | `PoolCallocEx` |
| `8000a5f4` | `PoolAllocPagesEx` | 488 | Testi: `***Allocator - out of memory***`, `Failed to alloc %d pages` | `CPU_FlushDCacheRegion`, `_tx_thread_identify`, `OsSysHaltEx`, `fprintf`, `_tx_event_flags_get` +3 | `PoolAllocEx`, `PoolReallocEx`, `StillCreateFile`, `CaptureVirtualInit`, `CaptureVirtualGetAddress` +3 |
| `8000a7dc` | `PoolFreeEx` | 376 | Dati: `ulBadAddr`, `gsVirtualProc`, `hSmallGlobalPool` +1 | `PoolGetPoolByPointer`, `PoolFreePagesEx`, `_tx_event_flags_set` | `Free`, `Destroy`, `Destroy`, `PoolPseudoAllocEndEx`, `PoolAllocEx` +778 |
| `8000a954` | `PoolAllocEx` | 464 | Dati: `gsByteProc` | `PoolAllocPagesEx`, `PoolHandleFlags`, `PoolFreeEx`, `GetAllocSize`, `PoolGetPoolBySize` | `Alloc`, `Create`, `PoolPseudoAllocStartEx`, `PoolCallocEx`, `PoolReallocEx` +688 |
| `8000ab24` | `PoolCallocEx` | 496 | Dati: `gsByteProc` | `PoolAllocEx`, `PoolCallocPagesEx`, `PoolHandleFlags`, `PoolFreeEx`, `GetAllocSize` +1 | `CreateDirect`, `Create`, `Create`, `Create`, `DcuVirtualSpaceInit` +167 |
| `8000ad14` | `PoolReallocEx` | 944 | Testi: `***Allocator - asking to realloc from virtual to…`, `***Allocator - asking to realloc from non-virtua…` | `PoolGetPoolByPointer`, `PoolAllocEx`, `memcpy`, `PoolAllocPagesEx`, `PoolFreeEx` +6 | `LightLogReInit`, `DirectPoolReallocEx`, `DrcProcessImageOld`, `PathSetLdcTimeStampCfg`, `SensorAeCalcWindowSize` +35 |
| `8000b0c4` | `PoolCreateSubPools` | 92 | Dati: `hGlobalPool`, `hSmallGlobalPool` | `PoolCreateEx` | `tx_application_define` |
| `8000b120` | `PoolGetPagesEx` | 208 | Chiama tramite puntatore | — | `PoolGetEx`, `CaptureVirtualSendEvent` |
| `8000b1f0` | `PoolGetEx` | 272 | Testi: `**Get option is not applicable for virtual pool*…` | `PoolGetPoolByPointer`, `OsSysHaltEx`, `PoolGetPagesEx` | `ThrInternalGo`, `IfOpenCodec`, `MediaSampleClone`, `Filter`, `Filter` +2 |

## Tra Os/Allocator/Allocator.c e Os/Allocator/Byte/Byte.c

28 funzioni, da `8000b300` a `8000c3ac`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8000b300` | `PoolCommit` | 84 | Dati: `gsVirtualProc` | — | — |
| `8000b354` | `PoolCommitPages` | 36 | Dati: `gsVirtualProc` | — | `StillCreateFile`, `CaptureVirtualInit`, `CaptureVirtualGetAddress`, `CaptureVirtualSendEvent`, `ApsSaveWritePartitionObjectCB` |
| `8000b378` | `PoolGetPagesList` | 40 |  | — | — |
| `8000b3a0` | `PoolDump` | 120 | Dati: `hGlobalPool`, `hSmallGlobalPool` | — | `PoolDumpAll`, `MonitorPoolDump` |
| `8000b418` | `PoolLeakDetectReset` | 120 | Dati: `hGlobalPool`, `hSmallGlobalPool` | — | `PoolLeakDetectResetAll` |
| `8000b490` | `PoolLeakDetectResetAll` | 76 | Dati: `sPools` | `ListGetHead`, `PoolLeakDetectReset`, `ListGetNext` | `AppSetParamLong`, `MonitorPoolStartLeakDetection` |
| `8000b4dc` | `PoolDumpAll` | 168 | Testi: `************************************************…`, `****************** PoolDumpAll *****************…`, `Global pool %X` +1. Dati: `hGlobalPool`, `hSmallGlobalPool`, `sPools` | `Printf_B`, `ListGetHead`, `PoolDump`, `ListGetNext` | `OsSysDump`, `AppGetParamLong`, `MonitorPoolDump`, `MonitorPoolStopLeakDetection` |
| `8000b584` | `PoolIsAllocFromSmallPool` | 40 | Breve; unica chiamata a `GetAllocSize` | `GetAllocSize` | `StillCaptureCreateExtraPools`, `memory_alloc` |
| `8000b5ac` | `IndexToBin` | 16 |  | — | `BinGet`, `Alloc`, `Free`, `Realloc`, `Init` |
| `8000b5bc` | `BinGet` | 84 | Dati: `gsBinsGroups` | `IndexToBin` | `Alloc`, `Free` |
| `8000b610` | `ChunkGetPredecessor` | 12 |  | — | `Free`, `Realloc` |
| `8000b61c` | `ChunkGetSuccessor` | 20 |  | — | `ChunkIsInuse`, `ChunkToMemory`, `CheckChunk`, `ChunkSplit`, `ChunkRemoveAndSplit` +5 |
| `8000b630` | `ChunkIsInuse` | 36 | Breve; unica chiamata a `ChunkGetSuccessor` | `ChunkGetSuccessor` | `CheckChunkInUse`, `Free`, `Realloc`, `Dump`, `LeakDetectReset` |
| `8000b654` | `ChunkToMemory` | 56 |  | `ChunkGetSuccessor` | `ChunkRemoveAndSplit`, `Alloc`, `Realloc` |
| `8000b68c` | `CheckChunk` | 316 | Chiama tramite puntatore | `ChunkGetSuccessor` | `ChunkInsert`, `ChunkFind`, `CheckChunkInUse`, `Alloc`, `Free` +2 |
| `8000b7c8` | `ChunkInsert` | 180 |  | `CheckChunk` | `ChunkSplit`, `ChunkRemoveAndSplit`, `Alloc`, `Free`, `Init` |
| `8000b87c` | `ChunkFind` | 216 |  | `CheckChunk` | `Alloc` |
| `8000b954` | `ChunkRemove` | 20 |  | — | `ChunkRemoveAndSplit`, `Alloc`, `Free`, `Realloc` |
| `8000b968` | `ChunkSplit` | 184 |  | `ChunkGetSuccessor`, `ChunkInsert` | `ChunkRemoveAndSplit`, `Alloc`, `Realloc` |
| `8000ba20` | `GetAllocSize` | 16 |  | — | `PoolInfoStore`, `PoolInfoFree`, `PoolInfoDump`, `PoolPseudoAllocStartEx`, `PoolPseudoAlloc` +8 |
| `8000ba30` | `PutMarker` | 220 |  | `CPU_FlushDCacheRegion`, `DcuMemoryProtectionConfig`, `DcuMemoryProtectionEnable` | `ChunkRemoveAndSplit`, `Alloc`, `Realloc` |
| `8000bb0c` | `ChunkDebugSetInfo` | 32 |  | — | `ChunkRemoveAndSplit`, `Alloc`, `Realloc`, `Init` |
| `8000bb2c` | `CheckChunkInUse` | 152 | Chiama tramite puntatore | `CheckChunk`, `ChunkIsInuse` | `Free`, `Realloc`, `Get` |
| `8000bbc4` | `ChunkRemoveAndSplit` | 388 |  | `ChunkRemove`, `ChunkGetSuccessor`, `ChunkInsert`, `ChunkToMemory`, `ChunkDebugSetInfo` +3 | `Alloc` |
| `8000bd48` | `BinSearchChunkAddress` | 104 |  | — | `Alloc` |
| `8000bdb0` | `Alloc` | 912 |  | `_tx_thread_interrupt_control`, `GetAllocSize`, `BinGet`, `IndexToBin`, `BinSearchChunkAddress` +10 | `Calloc`, `Realloc` |
| `8000c140` | `Free` | 620 |  | `_tx_thread_interrupt_control`, `CheckChunkInUse`, `ChunkGetSuccessor`, `CheckChunk`, `ChunkGetPredecessor` +6 | `Realloc` |
| `8000c3ac` | `Calloc` | 96 |  | `Alloc`, `memset` | in tabella: `gsByteProc` |

## Os/Allocator/Byte/Byte.c

6 funzioni, da `8000c40c` a `8000cc0c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8000c40c` | `Realloc` | 1380 | Testi: `Can't split chunk from top - top or bottom is to…`, `Failed assertion '%s' at line %d of '%s'.`, `psChunk->psPrev == (PSCHUNKHDR)0` | `_tx_thread_interrupt_control`, `PoolInfoFree`, `CheckChunkInUse`, `ChunkGetSuccessor`, `CheckChunk` +15 | in tabella: `gsByteProc` |
| `8000c970` | `Get` | 144 |  | `_tx_thread_interrupt_control`, `CheckChunkInUse` | in tabella: `gsByteProc` |
| `8000ca00` | `Init` | 300 | Dati: `gsByteProc` | `IndexToBin`, `ChunkInsert`, `ChunkGetSuccessor`, `ChunkDebugSetInfo` | `CreateDirect`, `Create` |
| `8000cb2c` | `CreateDirect` | 44 | Breve; unica chiamata a `Init` | `Init` | in tabella: `gsByteProc` |
| `8000cb58` | `Create` | 180 |  | `PoolCallocEx`, `Init`, `PoolAllocEx` | in tabella: `gsByteProc` |
| `8000cc0c` | `Destroy` | 60 |  | `PoolFreeEx` | in tabella: `gsByteProc` |

## Tra Os/Allocator/Byte/Byte.c e Os/Allocator/Fix/Fix.c

11 funzioni, da `8000cc48` a `8000dbf4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8000cc48` | `Dump` | 2124 | Testi: `Pool's header is corruped or bad pool address`, `SUMMARY:`, `Pool total size     : %d` +18. Dati: `_libc_data` | `_tx_thread_interrupt_control`, `fwrite`, `ChunkGetSuccessor`, `ChunkIsInuse`, `fputc` +4 | in tabella: `gsByteProc` |
| `8000d494` | `LeakDetectReset` | 308 | Chiama tramite puntatore | `_tx_thread_interrupt_control`, `ChunkGetSuccessor`, `CheckChunk`, `ChunkIsInuse` | in tabella: `gsByteProc` |
| `8000d5c8` | `PoolHook` | 760 | Testi: `POOL (0x%08x) ERROR WAS DETECTED!!!`, `The error occured in: %s %d`, `Current thread: %s` +14. Dati: `_libc_data`, `hGlobalPool`, `hSmallGlobalPool` +1 | `fwrite`, `fprintf`, `_tx_thread_identify`, `ListGetHead`, `ListGetNext` +3 | via puntatore: `PoolCreateDirect`, `PoolCreateEx` |
| `8000d8c0` | `Alloc` | 92 |  | `_tx_thread_interrupt_control` | `Calloc`, `Realloc` |
| `8000d91c` | `Free` | 236 | Testi: `Free for non-allocated area`, `Free for freed area` | `OsSysHaltEx`, `_tx_thread_interrupt_control` | `Realloc` |
| `8000da08` | `Get` | 8 | Restituisce sempre 1 | — | in tabella: `gsFixedProc` |
| `8000da10` | `Calloc` | 92 |  | `Alloc`, `memset` | in tabella: `gsFixedProc` |
| `8000da6c` | `Realloc` | 120 |  | `Alloc`, `Free` | in tabella: `gsFixedProc` |
| `8000dae4` | `Init` | 204 | Dati: `gsFixedProc` | `CPU_FlushDCacheRegion` | `CreateDirect`, `Create` |
| `8000dbb0` | `CreateDirect` | 68 |  | `Init` | in tabella: `gsFixedProc` |
| `8000dbf4` | `Create` | 216 |  | `PoolCallocEx`, `Init`, `PoolAllocEx` | in tabella: `gsFixedProc` |

## Os/Allocator/Fix/Fix.c

1 funzioni, da `8000dccc` a `8000dccc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8000dccc` | `Destroy` | 60 |  | `PoolFreeEx` | in tabella: `gsFixedProc` |

## Tra Os/Allocator/Fix/Fix.c e Os/Cgu/Cgu.c

4 funzioni, da `8000dd08` a `8000de70`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8000dd08` | `Dump` | 8 | Vuota: non fa nulla | — | in tabella: `gsFixedProc` |
| `8000dd10` | `LeakDetectReset` | 8 | Vuota: non fa nulla | — | in tabella: `gsFixedProc` |
| `8000de48` | `CguGetFrequency` | 40 | Dati: `ulCguClkFrequency` | — | `FcuNandOperationEx`, `FcuClockGetFrequency`, `FcuOneNandOperation` |
| `8000de70` | `CguUpdateShadow` | 76 | Dati: `byCguClkEnCount`, `byCguUnitEnCount` | — | `CguClkSetEnabled` |

## Os/Cgu/Cgu.c

9 funzioni, da `8000debc` a `8000f8b4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8000debc` | `CguUnitSetEnabled` | 528 | Testi: `wrong unitid %d`, `0x%08x - 0x%08X`, `unitid is invalid`. Dati: `_libc_data`, `byCguUnitEnCount`, `ulCguUnitMask` | `fprintf`, `_tx_thread_interrupt_control`, `PowerSendData`, `OsSysHaltEx` | `CguClkConfig`, `FcuLock`, `FcuUnlock`, `FcuInit`, `FsDetectCardStatus` +96 |
| `8000e0cc` | `CguClkSetEnabled` | 1196 | Testi: `0x%08x - 0x%08X`. Dati: `ulCguDtoEnable`, `ulCguUnitMask`, `byCguUnitEnCount` | `_tx_thread_interrupt_control`, `PowerSendData`, `CguUpdateShadow` | `SensorSetCclkout`, `CguClkConfig`, `DriverClocksOn`, `DriverClocksOff`, `MonitorPowerKillall` +8 |
| `8000e578` | `CguUnitGetEnabled` | 124 | Dati: `byCguUnitEnCount`, `ulCguUnitMask` | — | `CguClkConfig`, `FsDetectCardStatus`, `BlockingPrint`, `MonitorPowerCguUnitOff`, `MonitorPowerCguAllUnitsOff` +4 |
| `8000e5f4` | `CguClkGetEnabled` | 24 | Dati: `byCguClkEnCount` | — | `SensorSetCclkout`, `CguClkConfig` |
| `8000e60c` | `CguPrintStatistics` | 384 | Testi: `CLCKS`, `*******************************`, `********** CGU %s **********` +2. Dati: `byCguClkEnCount`, `_libc_data`, `ulCguUnitMask` +1 | `_tx_thread_interrupt_control`, `memcpy`, `fwrite`, `fprintf`, `fputc` | `OsSysDump`, `MonitorCguStat` |
| `8000e78c` | `CguQueryGeneral` | 308 | Dati: `ulCguClkFrequency` | — | `CguFreqQuery` |
| `8000e8c0` | `CguFreqQuery` | 1336 | Dati: `ulCguClkFrequency` | `CguQueryGeneral`, `DcuCoreFreqQuery`, `__divdi3`, `__udivdi3` | `CguClkConfig` |
| `8000edf8` | `CguClkConfig` | 2748 | Dati: `byCguClkEnCount`, `ulCguClkFrequency`, `uiCguFcuClockMode` +1 | `_tx_thread_interrupt_control`, `CguClkGetEnabled`, `CguClkSetEnabled`, `CguUnitSetEnabled`, `CguUnitGetEnabled` +3 | `SensorSetCclkout`, `CguInit`, `FcuClockSetFrequency`, `On`, `On` +2 |
| `8000f8b4` | `CguInit` | 428 | Testi: `Failed configuring clock frequency!`. Dati: `ulCguClkFrequency`, `ulCguUnitMask`, `byCguUnitEnCount` | `DmaCfgShadowRead`, `CguClkConfig`, `OsSetChipFrequency`, `OsSysHaltEx` | `main` |

## Tra Os/Cgu/Cgu.c e Os/Dcu/Set.c

6 funzioni, da `8000fa60` a `8000fc7c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8000fa60` | `CguGetMainOscFrequency` | 12 |  | — | `AppCpuChangeFrequency` |
| `8000fa6c` | `PowerInit` | 100 |  | — | in tabella: `sSectionInit` |
| `8000fad0` | `PowerOff` | 204 |  | `_tx_thread_interrupt_control` | `ApsPowerOff`, `DoReboot`, `LedStop` |
| `8000fb9c` | `PwrcResetFf` | 60 | Dati: `uiOnTrigger.0` | — | `PwrcPowerOnEnable`, `Read` |
| `8000fbd8` | `PwrcPowerOnEnable` | 164 |  | `_tx_thread_interrupt_control`, `PwrcResetFf` | `ApsButtonsSetCaps` |
| `8000fc7c` | `PwrcGetPowerOnSource` | 40 |  | — | `DirectPwrcGetPowerOnSource`, `AppGetParamLong` |

## Os/Dcu/Set.c

3 funzioni, da `8000fd6c` a `8000ff78`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8000fd6c` | `DcuClientSet` | 424 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `FALSE` | `memcpy`, `__assfail` | `IsrDmaLineEnd`, `IsrDmaBlockEnd`, `MotorSet`, `VOPU_Submit`, `Go` +34 |
| `8000ff14` | `DcuClientGet` | 100 |  | `memcpy` | `AudioSwitchCodecBuffers`, `AudioPlayPriority` |
| `8000ff78` | `DcuClientGetStatus` | 148 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `FALSE` | `__assfail` | `StatisticsPathDcuSubmit`, `HandleInterrupt` |

## Tra Os/Dcu/Set.c e Os/Dcu/Start.c

2 funzioni, da `8001000c` a `80010078`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8001000c` | `DcuClientStart` | 108 |  | — | `DcuInit`, `IsrDmaLineEnd`, `IsrDmaBlockEnd`, `FcuOperation`, `MotorSet` +26 |
| `80010078` | `DcuClientStop` | 148 |  | — | `DcuInit`, `FcuOperationFail`, `FcuOperation`, `IsrEosLmcCommon`, `MotorStop` +19 |

## Os/Dcu/Start.c

1 funzioni, da `8001010c` a `8001010c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8001010c` | `DcuClientWaitComplete` | 228 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `FALSE` | `OsThreadSleepMS`, `__assfail` | `SensorStopTransaction`, `AudioResetHWBuffers` |

## Tra Os/Dcu/Start.c e Os/Dcu/Slotmac.c

5 funzioni, da `800101f0` a `80010290`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800101f0` | `DcuClientOpen` | 100 | Dati: `gpsClients` | `memcpy` | `DcuInit`, `DmaInit`, `FcuOperation`, `MotorConfig`, `InitOsd` +15 |
| `80010254` | `DcuClientClose` | 12 |  | — | `FcuOperationFail`, `FcuOperation`, `IsrEosLmcCommon`, `MotorStop`, `DeinitOppClients` +18 |
| `80010260` | `DcuClientCloseById` | 36 | Dati: `gpsClients` | — | — |
| `80010284` | `DcuGetDebugInfoBuffer` | 12 | Restituisce `pbyDcuRoundInfo` | — | — |
| `80010290` | `READ_HW_VER_C10` | 96 |  | — | `main`, `IsrAdc`, `AdcRead`, `DcuInit`, `Printf_B` +130 |

## Os/Dcu/Slotmac.c

11 funzioni, da `800102f0` a `80010b3c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800102f0` | `DcuSlotMachineLoadEx` | 784 | Testi: `uiBurstEntries == 2`. Dati: `psCurrSlotMachine.0`, `uiDummySlot`, `gpsClients` | `_tx_thread_interrupt_control`, `__assfail` | `DcuSlotMachineLoad`, `DcuSlotMachineDiffLoad` |
| `80010600` | `DcuSlotMachineLoad` | 36 | Breve; unica chiamata a `DcuSlotMachineLoadEx` | `DcuSlotMachineLoadEx` | `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateLiveGraph` |
| `80010624` | `DcuSlotMachineDiffLoad` | 40 | Breve; unica chiamata a `DcuSlotMachineLoadEx` | `DcuSlotMachineLoadEx` | — |
| `8001064c` | `DcuSlotMachineMerge` | 148 |  | — | — |
| `800106e0` | `DcuSlotMachinePages` | 8 | Restituisce sempre 2 | — | `SmdbInit` |
| `800106e8` | `DcuSlotMachineActivePage` | 144 | Testi: `Failed to get active slot machine page.` | `OsSysHaltEx` | `DcuSlotMachineGetDummy`, `DcuSlotMachineSwitchToPage`, `DcuCacheAllowGet`, `DcuCacheAllowSet`, `SmdbGetActiveSlotMacId` +3 |
| `80010778` | `DcuSlotMachineGetDummy` | 76 | Testi: `%ddw`. Dati: `uiDummySlot` | `DcuSlotMachineActivePage`, `PowerSendData` | `PowerStateStart` |
| `800107c4` | `DcuSlotMachineLoadToPage` | 508 | Testi: `Invalid page index (%d)!`, `NULL slot machine!`. Dati: `psCacheAllowData`, `uiDummySlot`, `_libc_data` | `_tx_thread_interrupt_control`, `fprintf`, `fwrite` | `SmdbLoadToSlotMacPage`, `SmdbSwitchToBootSlotMac`, `SmdbSwitchToSlotMac` |
| `800109c0` | `DcuSlotMachineSwitchToPage` | 208 | Dati: `psCacheAllowData` | `DcuSlotMachineActivePage`, `_tx_thread_interrupt_control` | `SmdbSwitchToSlotMacPage`, `SmdbSwitchToBootSlotMac`, `SmdbSwitchToSlotMac` |
| `80010a90` | `DcuCacheAllowGet` | 172 | Testi: `DcuCacheAllowGet: Invalid CacheAllow type!`. Dati: `psCacheAllowData` | `DcuSlotMachineActivePage`, `OsSysHaltEx` | `MonitorCacheTest` |
| `80010b3c` | `DcuCacheAllowSet` | 256 | Testi: `DcuCacheAllowSet: Invalid CacheAllow type!`. Dati: `psCacheAllowData` | `DcuSlotMachineActivePage`, `OsSysHaltEx` | — |

## Os/Dcu/Virtual.c

5 funzioni, da `80010c3c` a `8001103c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80010c3c` | `DcuVirtualSpaceInit` | 268 | Dati: `hGlobalVirtualSpace`, `psVirtualBases`, `DcuClientGetStatus` | `PoolCallocEx`, `PoolAllocEx` | `DcuInit` |
| `80010d48` | `DcuConfigVirtualBase` | 76 |  | — | `DcuVirtualSpaceOpenDirect` |
| `80010d94` | `DcuVirtualSpaceOpenDirect` | 672 | Testi: `Base cannot be used`, `Space does not fit in global space`, `Entry %d is used` +1. Dati: `psVirtualBases`, `hGlobalVirtualSpace` | `Printf_B`, `PoolCallocEx`, `DcuConfigVirtualBase` | `CreateDirect` |
| `80011034` | `DcuVirtualSpaceOpen` | 8 | Restituisce sempre 0 | — | — |
| `8001103c` | `DcuVirtualSpaceClose` | 304 | Dati: `hGlobalVirtualSpace` | `PoolFreeEx` | `Destroy` |

## Tra Os/Dcu/Virtual.c e Os/Dcu/Submit.c

8 funzioni, da `8001116c` a `800116a4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8001116c` | `DcuConfigVirtualMap` | 52 |  | — | `DcuVirtualSpaceMap` |
| `800111a0` | `DcuVirtualGetAddress` | 140 | Testi: `Page offset of %d in a 2D space? Really????` | `Printf_B` | `Alloc`, `DcuVirtualSpaceMap` |
| `8001122c` | `DcuVirtualSpaceMap` | 392 | Testi: `DcuVirtualSpaceMap Page %d is in use`, `cuVirtualSpaceMap Page %d is in use`, `DcuVirtualSpaceMap Offset %d Size %d don't fit. …` | `DcuConfigVirtualMap`, `DcuVirtualGetAddress`, `Printf_B` | `Commit` |
| `800113b4` | `DcuVirtualGetPage` | 24 |  | — | `DcuVirtualSpaceUnmap` |
| `800113cc` | `DcuVirtualSpaceUnmap` | 124 |  | `DcuVirtualGetPage` | `Free` |
| `80011448` | `DcuVirtualSpaceDump` | 240 | Testi: `Dumping %s at 0x%x`, `[%4d-%4d] %4d %s`, `USED` +1. Dati: `_libc_data` | `fprintf` | `Dump`, `DcuVirtualDump` |
| `80011538` | `DcuVirtualDump` | 364 | Testi: `Dumping General Virtual Info`, `Bases:`, `Base Id %d:` +3. Dati: `_libc_data`, `psVirtualBases`, `hGlobalVirtualSpace` | `fwrite`, `fprintf`, `DcuVirtualSpaceDump` | `Dump` |
| `800116a4` | `DcuVirtualGetNumOfPages` | 12 |  | — | — |

## Os/Dcu/Submit.c

2 funzioni, da `800116b0` a `8001260c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800116b0` | `DcuClientSubmit` | 3932 | Testi: `#%02d - %ddw`, `Failed assertion '%s' at line %d of '%s'.`, `psMultiBlock->ulBlockJump < uiBlockJumpSizeMax &…` +1. Dati: `gpsClients`, `byGammaLut.13` | `PowerSendData`, `DcuConfig`, `__assfail` | `DcuClientResubmit`, `DcuInit`, `IsrDmaLineEnd`, `IsrDmaBlockEnd`, `FcuOperation` +27 |
| `8001260c` | `DcuClientResubmit` | 228 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `FALSE` | `DcuClientSubmit`, `__assfail` | — |

## Tra Os/Dcu/Submit.c e Os/Dcu/Dram.c

6 funzioni, da `800126f0` a `80012bcc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800126f0` | `DcuSetBlockScaling` | 452 |  | — | `VOPU_Submit` |
| `800128b4` | `DcuGetScaleRatio` | 292 | Dati: `sScaleFactors` | — | `GetScaleRatio` |
| `800129d8` | `DcuGetDramAttributes` | 172 | Chiama tramite puntatore | — | `PowerStateParse`, `AppPrintVersion`, `tx_application_define`, `MonitorDramSize` |
| `80012a84` | `DcuSetDramParams` | 116 | Testi: `Bank number is not a power of two!`, `Bank width is not a power of two!`. Dati: `uiDramBankNumber`, `uiDramBankWidth` | `Printf_B` | `DcuInit` |
| `80012af8` | `DcuGetOptimizedHgap` | 212 | Testi: `Illegal Optimization Level!`. Dati: `uiDramBankWidth`, `uiDramBankNumber` | `Printf_B` | `DcuGetOptimizedWidth` |
| `80012bcc` | `DcuGetOptimizedWidth` | 80 |  | `DcuGetOptimizedHgap` | `Filter`, `IfGetScalerDramSize`, `MepGetBufferGeometry` |

## Os/Dcu/Dram.c

1 funzioni, da `80012c1c` a `80012c1c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80012c1c` | `DcuSetAttr` | 100 | Testi: `DcuSetAttr: Invalid DCU attribute.` | `OsSysHaltEx` | `tx_application_define`, `StillPreviewMain` |

## Tra Os/Dcu/Dram.c e Os/Dcu/Init.c

9 funzioni, da `80012c80` a `80012f74`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80012c80` | `DcuConfig` | 404 | Dati: `uiTicks.1`, `txDcuConfig`, `gulChipFreq` +1 | `_tx_counter_get`, `_tx_timer_deactivate_api`, `_tx_timer_change`, `_tx_timer_activate_api` | `DcuClientSubmit`, `DcuConfig0` |
| `80012e14` | `DcuConfig0` | 68 | Dati: `uiDcuConfig0` | `DcuConfig` | `SensorSetData` |
| `80012e58` | `DcuGetPlatformCfgC11e` | 12 | Dati: `sC11eCfg` | — | — |
| `80012e64` | `DcuGetPlatformCfgC11s` | 12 | Dati: `sC11sCfg` | — | — |
| `80012e70` | `DcuGetPlatformCfgC11m` | 12 | Dati: `sC11mCfg` | — | — |
| `80012e7c` | `DcuGetCurrentPlatformCfg` | 12 | Restituisce `psPlatformCfg` | — | — |
| `80012e88` | `DcuSetCurrentPlatformCfg` | 12 | Imposta `psPlatformCfg` | — | — |
| `80012e94` | `DcuCoreFreqQuery` | 224 |  | — | `CguFreqQuery`, `DcuCoreFreqConfig` |
| `80012f74` | `DcuCoreFreqConfig` | 204 |  | `DcuCoreFreqQuery`, `_tx_thread_interrupt_control` | `CguClkConfig`, `DcuInit` |

## Os/Dcu/Init.c

1 funzioni, da `80013040` a `80013040`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80013040` | `DcuInit` | 1192 | Testi: `SysTimer`. Dati: `txDcuConfig`, `gsClientInfo`, `gpsClients` +3 | `READ_HW_VER_C10`, `_tx_counter_get`, `_tx_timer_create`, `IpCompsInit`, `PoolAllocEx` +8 | in tabella: `sSectionInit` |

## Tra Os/Dcu/Init.c e Os/Dcu/MemoryProtection.c

3 funzioni, da `800134e8` a `80013774`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800134e8` | `DcuMemoryProtectionConfig` | 632 | Testi: `%s`, `Memory Protection features not available`. Dati: `ulProtectedStartAddr`, `ulProtectedSize`, `gsClientInfo` +1 | `Printf_B`, `CPU_FlushDCacheRegion` | `PutMarker`, `AppBootSectionInit`, `MonitorSetMemoryProtectionPA`, `MonitorSetMemoryProtectionVA` |
| `80013760` | `DcuMemoryProtectionIsEnabled` | 20 |  | — | `FcuNandOperationEx`, `BootTlGetCacheData` |
| `80013774` | `DcuMemoryProtectionSetHandler` | 16 | Dati: `pfnCustomMemoryViolationHandler` | — | `AppBootSectionInit`, `MonitorSetMemoryProtectionPA`, `MonitorSetMemoryProtectionVA` |

## Os/Dcu/MemoryProtection.c

1 funzioni, da `80013784` a `80013784`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80013784` | `HandleMemoryProtectionInterrupt` | 340 | Testi: `virtual`, `physical`, `FATAL: Memory protection violated, by client %d …`. Dati: `gsClientInfo`, `pfnCustomMemoryViolationHandler` | `snprintf`, `OsSysHaltEx` | via puntatore: `DcuMemoryProtectionEnable` |

## Tra Os/Dcu/MemoryProtection.c e Os/Dcu/Clients.c

1 funzioni, da `800138d8` a `800138d8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800138d8` | `DcuMemoryProtectionEnable` | 256 | Dati: `bMpInitialized`, `sIsrMp`, `ulProtectedSize` +1 | `_tx_isr_register`, `_tx_isr_unmask`, `CPU_FlushDCacheRegion` | `PutMarker`, `FcuNandOperationEx`, `AppBootSectionInit`, `BootTlGetCacheData`, `MonitorSetMemoryProtectionPA` +2 |

## Os/Dcu/Clients.c

1 funzioni, da `800139d8` a `800139d8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800139d8` | `DcuSetClientControls` | 268 | Testi: `FALSE`, `Failed assertion '%s' at line %d of '%s'.`. Dati: `gpsClients` | `__assfail` | `DcuInit`, `FcuOperationFail`, `FcuOperation`, `Go`, `Wait` +3 |

## Tra Os/Dcu/Clients.c e Os/SMDB/SMDB.c

2 funzioni, da `80013ae4` a `80013f1c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80013ae4` | `DcuSetClientDataConfig` | 36 | Dati: `gpsClients` | — | `Wait`, `Go` |
| `80013f1c` | `ModeType2Str` | 144 | Testi: `<Unknown Mode Type>`, `MODE_TYPE_POST_PROC`, `MODE_TYPE_NOP` +6 | — | `SmdbSelectModeConfig`, `SmdbModePhaseToId`, `SmdbDumpDb`, `SmdbDumpSlotMac` |

## Os/SMDB/SMDB.c

11 funzioni, da `80013fac` a `80014c9c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80013fac` | `SmdbSelectModeConfig` | 492 | Testi: `SmdbSelectModeConfig`, `%s:%d::%s(): Mode configuration %s is unknown!`, `%s:%d::%s(): No mode configuration is available …` +2. Dati: `sModeConfigs`, `_libc_data` | `strcmp`, `fprintf`, `ModeType2Str`, `OsSysHaltEx` | `AppSelectModeConfig` |
| `80014198` | `SmdbModePhaseToId` | 456 | Testi: `SmdbModePhaseToId`, `%s:%d::%s(): No mode configuration is available …`, `=============================================` +4. Dati: `sModeConfigs`, `_libc_data` | `strcmp`, `ModeType2Str`, `fprintf`, `Printf_B`, `OsSysHaltEx` | `Reboot`, `BrowseOnActive`, `BrowseImageStart`, `StillPreviewStart`, `DirectMovieApiCreateRecorderGraph` +6 |
| `80014360` | `SmdbGetActiveSlotMacId` | 128 | Testi: `Failed to read active slot machine page`. Dati: `piSlotMacLoaded` | `DcuSlotMachineActivePage`, `OsSysHaltEx` | — |
| `800143e0` | `SmdbGetActiveSlotMacPage` | 8 | Breve; unica chiamata a `DcuSlotMachineActivePage` | `DcuSlotMachineActivePage` | `Reboot` |
| `800143e8` | `SmdbLoadToSlotMacPage` | 140 | Dati: `psSlotMachines`, `piSlotMacLoaded` | `DcuSlotMachineLoadToPage` | — |
| `80014474` | `SmdbSwitchToSlotMacPage` | 8 | Breve; unica chiamata a `DcuSlotMachineSwitchToPage` | `DcuSlotMachineSwitchToPage` | — |
| `8001447c` | `SmdbSwitchToBootSlotMac` | 340 | Testi: `SmdbDumpSlotMac`, `Failed to read active slot machine page`, `Failed loading slot machine` +1. Dati: `iNumOfSlotMacPages`, `byGammaLut.13` | `DcuSlotMachineActivePage`, `DcuSlotMachineLoadToPage`, `DcuSlotMachineSwitchToPage`, `OsSysHaltEx` | `AppInitSlotMachine` |
| `800145d0` | `SmdbDumpDb` | 296 | Testi: `SMDB dump:`, `<NULL>`, `===== SMDB end =====`. Dati: `sModeConfigs` | `Printf_B`, `ModeType2Str` | `MonitorSmdbDump` |
| `800146f8` | `SmdbDumpSlotMac` | 596 | Testi: `SmdbDumpSlotMac`, `%s:%d::%s(): No mode configuration is available …`, `%s:%d::%s(): Uknown mode configuration (%s)` +7. Dati: `sModeConfigs`, `_libc_data`, `byGammaLut.13` | `ModeType2Str`, `fprintf`, `strcmp`, `Printf_B` | `MonitorSmdbDump` |
| `8001494c` | `SmdbInit` | 848 | Testi: `BuildDb`, `SmdbInit: Sys. Halt!`, `SmdbInit: Failed allocating psSlotMacData` +3. Dati: `iNumOfSlotMacPages`, `piSlotMacLoaded`, `psSlotMachines` +4 | `DcuSlotMachinePages`, `PoolAllocEx`, `strcmp`, `fprintf`, `OsSysHaltEx` | in tabella: `sSectionInit` |
| `80014c9c` | `SmdbSwitchToSlotMac` | 408 | Testi: `Failed to read active slot machine page`, `Failed loading slot machine`, `SmdbSwitchToSlotMac` +1. Dati: `piSlotMacLoaded`, `iNumOfSlotMacPages`, `psSlotMachines` +1 | `DcuSlotMachineActivePage`, `PathLock`, `DcuSlotMachineLoadToPage`, `DcuSlotMachineSwitchToPage`, `PathUnlock` +2 | `Reboot`, `BrowseOnActive`, `BrowseImageStart`, `StillPreviewStart`, `DirectMovieApiCreateRecorderGraph` +6 |

## Os/Dma/FastCopy.c

21 funzioni, da `80015aa4` a `80016808`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80015aa4` | `DmaAllocateTransactionBuffer` | 280 | Testi: `[ERR]: %s(%d): Assert Failed`. Dati: `g_sTransactions` | `PoolAllocEx`, `Printf_B`, `memset` | `CaptureInsertProgressiveField`, `CaptureInsertField` |
| `80015bbc` | `DmaFreeTransactionBuffer` | 120 | Testi: `[ERR]: %s(%d): Assert Failed`. Dati: `g_sTransactions` | `Printf_B`, `PoolFreeEx` | `CaptureInsertField` |
| `80015c34` | `DmaFastCopyGetDataSize` | 8 | Restituisce sempre 6144 | — | `DmaMemCopy`, `DmaBlockCopyBottomUp`, `DmaBlockCopy`, `CaptureInsertProgressiveField`, `CaptureSwapBufferEx` +1 |
| `80015c3c` | `DmaAddTransaction` | 360 | Testi: `[ERR]: %s(%d): Transactions buffer was n…`, `[ERR]: %s(%d): Can't append a transactio…`. Dati: `g_sTransactions` | `Printf_B` | `CaptureInsertProgressiveField`, `CaptureInsertField` |
| `80015da4` | `DmaSetBankControl` | 128 | Dati: `byRamConfigCodes`, `pScratchPadDB` | — | `DmaInit`, `IsrDmaLineEnd`, `IsrDmaBlockEnd`, `DmaHandleSetControl`, `Reboot` +2 |
| `80015e24` | `ScratchPadInit` | 368 | Testi: `SpMutex`, `SPBankMutex`. Dati: `pScratchPadDB`, `uiBankSizeLUT`, `ulOffsetLUT` | `PoolAllocEx`, `_tx_mutex_create`, `PoolCallocEx` | `DmaInit` |
| `80015f94` | `ScratchPadGetMap` | 100 | Dati: `pScratchPadDB` | `_tx_mutex_get`, `_tx_mutex_put` | `DirectScratchPadGetInfo` |
| `80015ff8` | `IsScratchpadBankLocked` | 84 | Dati: `pScratchPadDB` | `_tx_mutex_info_get` | `DmaIsLocked`, `ScratchPadGetBankMutex` |
| `8001604c` | `DmaIsLocked` | 144 | Dati: `uiBankMaskLUT` | `IsScratchpadBankLocked` | `DirectScratchPadIsLocked` |
| `800160dc` | `ScratchPadGetBankMutex` | 160 | Dati: `pScratchPadDB` | `IsScratchpadBankLocked`, `_tx_mutex_get` | `ScratchPadLock` |
| `8001617c` | `ScratchPadConfigRamControl` | 220 | Dati: `pScratchPadDB`, `uiBankIDLUT` | `_tx_mutex_get`, `_tx_mutex_put` | `ScratchPadLock`, `ScratchPadUnlock` |
| `80016258` | `ScratchPadLock` | 204 | Dati: `uiBankIDLUT`, `uiBankMaskLUT` | `ScratchPadGetBankMutex`, `ScratchPadConfigRamControl` | `DmaLock`, `BackupScratchpad`, `RestoreScratchpad`, `DmaMemCopy`, `DmaBlockCopyBottomUp` +8 |
| `80016324` | `DmaLock` | 8 | Breve; unica chiamata a `ScratchPadLock` | `ScratchPadLock` | `DirectScratchPadLock` |
| `8001632c` | `ScratchPadPutBankMutex` | 52 | Dati: `pScratchPadDB` | `_tx_mutex_put` | `ScratchPadUnlock` |
| `80016360` | `ScratchPadUnlock` | 176 | Dati: `uiBankIDLUT`, `uiBankMaskLUT` | `ScratchPadConfigRamControl`, `ScratchPadPutBankMutex` | `DmaUnlock`, `BackupScratchpad`, `RestoreScratchpad`, `DmaMemCopy`, `DmaBlockCopyBottomUp` +8 |
| `80016410` | `DmaUnlock` | 8 | Breve; unica chiamata a `ScratchPadUnlock` | `ScratchPadUnlock` | `DirectScratchPadUnLock` |
| `80016418` | `BackupScratchpad` | 276 | Dati: `pScratchPadDB`, `sPreFastCopyScratchPads`, `__spd0_end` +2 | `ScratchPadLock`, `PoolAllocEx`, `ScratchPadUnlock` | `DmaInit`, `DirectScratchPadBackup` |
| `8001652c` | `RestoreScratchpad` | 240 | Dati: `pbyPreFastCopyScratchPads`, `__spd0_end`, `sPreFastCopyScratchPads` +1 | `ScratchPadLock`, `ScratchPadUnlock` | `DirectScratchPadRestore`, `AppScratchpadMode` |
| `8001661c` | `IsrFastDmaCopySequence` | 204 | Dati: `ulDmaFastCopySequenceLength`, `gtxDmaEvent`, `ulDirection.0` +3 | `_tx_event_flags_set` | via puntatore: `DmaFastCopySequence` |
| `800166e8` | `DmaFastCopySequence` | 288 | Dati: `pScratchPadDB`, `gsIsrDmaBlockEnd`, `pulDmaFastCopySequence` +3 | `_tx_isr_unregister`, `_tx_isr_register`, `_tx_event_flags_get` | `DmaExecutePendingTransactions`, `DmaMemCopy`, `DmaBlockCopyBottomUp`, `DmaBlockCopy`, `CaptureSwapBufferEx` |
| `80016808` | `DmaExecutePendingTransactions` | 280 | Testi: `[ERR]: %s(%d): Assert Failed`, `tting CID info. pfxSdInfo = %x, uwSize = %d`. Dati: `g_sTransactions` | `memcpy`, `DmaFastCopySequence`, `Printf_B` | `CaptureInsertProgressiveField`, `CaptureInsertField` |

## Tra Os/Dma/FastCopy.c e Os/Fs/Fcu/FcuMediaInfo.c

41 funzioni, da `80016920` a `8001a03c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80016920` | `DmaMemCopy` | 692 |  | `memcpy`, `CPU_InvalidateDCacheRegion`, `CPU_FlushDCacheRegion`, `ScratchPadLock`, `DmaFastCopyGetDataSize` +2 | `DmaBlockCopyBottomUp`, `DmaBlockCopy`, `PipSwMixing`, `BrowseIndexDoPip`, `StretchBltImage` +5 |
| `80016bd4` | `DmaBlockCopyBottomUp` | 692 | Testi: `Couldn't allocate sequence memory.` | `DmaMemCopy`, `DmaFastCopyGetDataSize`, `PoolAllocEx`, `ScratchPadLock`, `ScratchPadUnlock` +3 | `EditImageOverlappedBufferCopy` |
| `80016e88` | `DmaBlockCopy` | 716 | Testi: `Couldn't allocate sequence memory.` | `DmaMemCopy`, `DmaFastCopyGetDataSize`, `PoolAllocEx`, `ScratchPadLock`, `ScratchPadUnlock` +3 | `PipSwMixing`, `DirectDmaBlockCopy`, `CopyBlock` |
| `80017154` | `DmaAdjustFillConst` | 36 |  | — | `DirectDmaFillLine` |
| `80017178` | `DmaUnregisterDmaLineClients` | 12 | Breve; unica chiamata a `_tx_isr_unregister`. Dati: `gsIsrDmaLineEnd` | `_tx_isr_unregister` | — |
| `80017184` | `DmaUnregisterDmaBlockClients` | 12 | Breve; unica chiamata a `_tx_isr_unregister`. Dati: `gsIsrDmaBlockEnd` | `_tx_isr_unregister` | — |
| `80017190` | `DmaRestoreDmaLineClients` | 76 | Dati: `gsIsrDmaLineEnd` | `_tx_isr_unregister`, `_tx_isr_register` | — |
| `800171dc` | `DmaRestoreDmaBlockClients` | 76 | Dati: `gsIsrDmaBlockEnd` | `_tx_isr_unregister`, `_tx_isr_register` | — |
| `80017228` | `DmaCreateBankOffsets` | 48 | Dati: `ulDmaBankOffsets` | — | `DmaInit` |
| `80017258` | `DmaCfgShadowRead` | 108 | Dati: `ulCfgShadow.0`, `__spd1_end` | `_tx_thread_interrupt_control` | `HceGetResourceLocation`, `CguInit`, `DmaInit`, `PowerStateParse`, `AppPrintVersion` |
| `800172c4` | `DmaInit` | 724 | Testi: `DmaEvents`, `DmaCopyMutex`. Dati: `bInitialized.1`, `gtxDmaEvent`, `txDmaCopyMutex` +23 | `ScratchPadInit`, `ScratchPadLock`, `DmaSetBankControl`, `DmaCfgShadowRead`, `ScratchPadUnlock` +8 | in tabella: `sSectionInit` |
| `80017598` | `IsrDmaLineEnd` | 480 | Dati: `gpsDmaLineLastServedRequest`, `gsDmaChannels`, `gulDmaLineTotalWords` +3 | `_tx_event_flags_set`, `ListRemove`, `DcuClientSet`, `DcuClientSubmit`, `DcuClientStart` +1 | via puntatore: `DmaRestoreDmaLineClients`, `DmaInit` |
| `80017778` | `IsrDmaBlockEnd` | 472 | Dati: `gpsDmaBlockLastServedRequest`, `gsDmaChannels`, `gulDmaBlockTotalWords` +3 | `_tx_event_flags_set`, `ListRemove`, `DcuClientSet`, `DcuClientSubmit`, `DcuClientStart` +1 | via puntatore: `DmaFastCopySequence`, `DmaRestoreDmaBlockClients`, `DmaInit` |
| `80017950` | `SubmitRequest` | 452 | Dati: `gsDmaLineRequestQueue`, `gpsDmaLineLastServedRequest`, `gulDmaLineTotalWords` +4 | `_tx_thread_interrupt_control`, `DmaListFind`, `ListInsert` | `DmaFill`, `DmaWrite`, `DmaRead` |
| `80017b14` | `DmaWaitComplete` | 64 | Dati: `gtxDmaEvent` | `_tx_event_flags_get` | `DmaFill`, `DmaWrite`, `DmaRead`, `CopWaitForDma`, `DirectDmaWait` |
| `80017b54` | `DmaFill` | 136 |  | `SubmitRequest`, `DmaWaitComplete` | `DirectDmaFillLine`, `DirectDmaFillBlock` |
| `80017bdc` | `DmaWrite` | 136 |  | `SubmitRequest`, `DmaWaitComplete` | `CopCopy` |
| `80017c64` | `DmaRead` | 132 |  | `SubmitRequest`, `DmaWaitComplete` | `CopCopy` |
| `80017ce8` | `DmaOpen` | 876 | Dati: `gsDmaChannels`, `ulDmaBankOffsets`, `byCurrentBankAllocation` +7 | `_tx_thread_interrupt_control`, `_tx_event_flags_get` | `DirectDmaFillLine`, `DirectDmaFillBlock` |
| `80018054` | `DmaHandleSetControl` | 56 |  | `DmaSetBankControl` | — |
| `8001808c` | `DmaClose` | 240 | Dati: `byCurrentBankAllocation`, `hDmaOwners`, `gtxDmaEvent` | `_tx_thread_interrupt_control`, `_tx_event_flags_set` | `DirectDmaClose` |
| `8001817c` | `DmaGetAddress` | 8 |  | — | — |
| `80018184` | `DmaGetHandleByAddress` | 72 | Dati: `hDmaOwners`, `ulDmaBankOffsets` | — | `CopCopy` |
| `800181cc` | `DmaListFind` | 148 | Dati: `gsDmaChannels` | `ListGetTail`, `ListGetPrev` | `SubmitRequest` |
| `80018260` | `DmaListDelete` | 8 | Breve; unica chiamata a `ListReset` | `ListReset` | — |
| `80018338` | `EccCalc` | 548 |  | — | `EccCheckAndFix` |
| `8001855c` | `EccFix` | 644 | Testi: `ECC error was corrected (error in data)`, `Unrecoverable ECC error!!!`, `ECC error was corrected (error in ECC)` | `Printf_B` | `EccCheckAndFix`, `FcuNandOperationEx` |
| `800187e0` | `EccCheckAndFix` | 68 |  | `EccCalc`, `EccFix` | `TlFcuOperation`, `TlMountUnits` |
| `80019b70` | `IsrFcuEot` | 20 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `sUnitStatus` | `_tx_event_flags_set` | in tabella: `gUnitParams` |
| `80019b84` | `IsrFcuErr` | 20 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `sUnitStatus` | `_tx_event_flags_set` | in tabella: `gUnitParams` |
| `80019b98` | `IsrSfcuErr` | 20 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `sUnitStatus` | `_tx_event_flags_set` | in tabella: `gUnitParams` |
| `80019bac` | `IsrSfcuEot` | 20 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `sUnitStatus` | `_tx_event_flags_set` | in tabella: `gUnitParams` |
| `80019bc0` | `IsrSfcuMmuEnd` | 20 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `sUnitStatus` | `_tx_event_flags_set` | in tabella: `gUnitParams` |
| `80019bd4` | `TimerSfcuTimeout` | 20 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `sUnitStatus` | `_tx_event_flags_set` | in tabella: `gUnitParams` |
| `80019be8` | `TimerSfcuBurstTimeout` | 20 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `sUnitStatus` | `_tx_event_flags_set` | in tabella: `gUnitParams` |
| `80019bfc` | `IsrFcuMmuEnd` | 20 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `sUnitStatus` | `_tx_event_flags_set` | in tabella: `gUnitParams` |
| `80019c10` | `TimerFcuTimeout` | 20 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `sUnitStatus` | `_tx_event_flags_set` | in tabella: `gUnitParams` |
| `80019c24` | `TimerFcuBurstTimeout` | 20 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `sUnitStatus` | `_tx_event_flags_set` | in tabella: `gUnitParams` |
| `80019ed0` | `FsDetectCardStatus` | 240 |  | `_tx_thread_interrupt_control`, `CguUnitGetEnabled`, `CguUnitSetEnabled` | `AppMediaDetectCardStatus` |
| `80019fc0` | `FsSetExternalCardStatus` | 124 | Dati: `sUnitStatus` | `FcuMsproSetExternalCardStatus`, `_tx_event_flags_set` | `AppSetParamLong`, `AgentOnCardDetect` |
| `8001a03c` | `FsGetExternalCardStatus` | 32 | Dati: `sUnitStatus` | — | `TlFcuOperation`, `TlMediaOperation`, `TlReadSectorsInUnit`, `TlMountUnits`, `TlFindFreeUnit` +4 |

## Tra Os/Fs/Fcu/Nand\_/Fcu\_nand.c e Os/Misc/Debug.c

27 funzioni, da `8001e7d0` a `80028fbc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8001e7d0` | `perf_eval_reset` | 28 |  | — | — |
| `8001e7ec` | `perf_eval_start` | 16 |  | — | — |
| `8001e7fc` | `perf_eval_stop` | 12 |  | — | — |
| `8001e808` | `perf_eval_get_tick` | 8 |  | — | — |
| `8001e810` | `perf_eval_get_size` | 8 |  | — | — |
| `8001e818` | `perf_eval_figure_head` | 44 | Breve; unica chiamata a `_tx_time_get` | `_tx_time_get` | — |
| `8001e844` | `perf_eval_figure_tail` | 44 | Breve; unica chiamata a `_tx_time_get` | `_tx_time_get` | — |
| `8001e870` | `perf_eval_figure_measure` | 60 |  | — | — |
| `80027ee8` | `GpioInit` | 276 | Dati: `sGpioInfo`, `bGpioIsrUsed`, `ulGpioIntEnable` +4 | `_tx_isr_unmask` | in tabella: `sSectionInit` |
| `80027ffc` | `GpioGroupSelect` | 296 | Dati: `sGpioInfo` | — | `SensorSetCclkout`, `SensorSetFunctionalPins`, `FcuInit`, `FcuNandOperationEx`, `Reboot` +19 |
| `80028124` | `GpioGroupGetFunctionals` | 96 | Dati: `sGpioInfo` | `_tx_thread_interrupt_control` | — |
| `80028184` | `GpioGroupConfig` | 392 | Dati: `sGpioInfo` | `_tx_thread_interrupt_control` | `FcuNandOperationEx`, `Reboot`, `AppGpioConfig`, `Z2cSwStart`, `Z2cSwStop` +14 |
| `8002830c` | `GpioGroupSet` | 124 | Dati: `sGpioInfo` | — | `S_SPI_SetCS`, `FrontLCDSetDCLK`, `FrontLCDSetCS`, `MDIC_Serial_Write`, `FcuNandOperationEx` +32 |
| `80028388` | `GpioGroupGet` | 116 | Dati: `sGpioInfo` | — | `S_InitializeGPIO`, `InitPreBootProc1`, `ReadGpioButton`, `AppGpioGet`, `Z2cSwWait` +24 |
| `800283fc` | `GpioInterruptIndex` | 44 | Dati: `byIndexMap` | — | `GpioGroupHandlerSetWithPriority`, `GpioGroupHandlerEnable` |
| `80028428` | `GpioSetIntPolarity` | 184 | Dati: `byGroupVectorIndexMap`, `ulGpioIntPolarity`, `sGpioInfo` | — | `GpioGroupHandlerSetWithPriority`, `AppSetParamLong` |
| `800284e0` | `GpioGroupHandlerSetWithPriority` | 512 | Dati: `bGpioIsrUsed`, `gsGpioIsr` | `GpioInterruptIndex`, `_tx_isr_clear`, `GpioSetIntPolarity`, `_tx_isr_register`, `_tx_isr_unregister` | `GpioGroupHandlerSet`, `CecInitEnter` |
| `800286e0` | `GpioGroupHandlerSet` | 48 | Breve; unica chiamata a `GpioGroupHandlerSetWithPriority` | `GpioGroupHandlerSetWithPriority` | `AppGpioFunctionConfig` |
| `80028710` | `GpioGroupHandlerEnable` | 420 | Dati: `byGroupVectorIndexMap`, `ulGpioIntEnable` | `GpioInterruptIndex`, `_tx_thread_interrupt_control`, `_tx_isr_mask` | `AppGpioFunctionEnable`, `CecCommonExit`, `CecIdleEnter`, `CecIdleExit`, `CecReceiveOnTimer` +3 |
| `800288b4` | `GpioPowerOnEnable` | 332 | Dati: `byGroupVectorIndexMap`, `ulGpioPowerOnPrevVal`, `ulGpioPowerOnEnable` | `_tx_thread_interrupt_control` | `AppGpioWakeupEnable` |
| `80028a00` | `GpioThresholdConfig` | 128 | Dati: `ulGpioThresholdConfig` | — | `AppGpioThresholdConfig` |
| `80028a80` | `GpioWritePuPdPins` | 36 | Dati: `sPuPdInfoPins` | — | `HceDirectInitPins`, `HceDirectModPuPdPinRegister` |
| `80028aa4` | `GpioWritePuPdGroups` | 36 | Dati: `sPuPdInfoGroups` | — | `HceDirectInitPins`, `HceDirectModPuPdGroupRegister` |
| `80028ac8` | `GpioReadPuPdPins` | 24 | Dati: `sPuPdInfoPins` | — | `AppInitPin`, `HceDirectModPuPdPinRegister`, `HceDirectGetPuPdPinRegister` |
| `80028ae0` | `GpioReadPuPdGroups` | 24 | Dati: `sPuPdInfoGroups` | — | `AppInitPin`, `HceDirectModPuPdGroupRegister`, `HceDirectGetPuPdGroupRegister` |
| `80028af8` | `GpioStoreScrpInfo` | 172 | Dati: `__spd3_start`, `sGpioInfo` | — | `ScratchpadModeThread` |
| `80028fbc` | `itoa` | 104 |  | — | `ConvertImgProcStructToPathParam`, `AwbLoadCtcTable`, `AppLoadAndConvertGamma`, `AppLoadLscLut`, `AppLoadLcLutResource` |

## Os/Misc/Debug.c

5 funzioni, da `80029480` a `80029a14`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80029480` | `Printf_FB` | 708 | Testi: `0123456789abcdef` | `strlen`, `_tx_thread_interrupt_control`, `UartWritePollingFifo`, `PoolAllocEx`, `memset` +2 | `HcePreBootProc`, `OsSysCheckNullHandler`, `_tx_isr_handle_exception_dump_fb`, `BootMemoryViolationHandler`, `PWM_GPIO_Dir_Set` +15 |
| `80029744` | `Printf_NB` | 476 | Dati: `bDebugInitiated`, `bPrintEnabled`, `hDebugPool` +2 | `READ_HW_VER_C10`, `vsnprintf`, `_tx_is_in_isr_handling`, `PoolAllocEx`, `strcpy` +4 | `AudioGetCurrentCodecType` |
| `80029920` | `PrintFlush` | 136 | Dati: `txFlushMutex`, `txDebugQueue` | `_tx_mutex_get`, `_tx_queue_info_get`, `OsThreadSleepMS`, `_tx_mutex_put` | — |
| `800299a8` | `NotBlockingMain` | 108 | Dati: `txDebugQueue`, `hDebugPool` | `_tx_queue_receive`, `strlen`, `BlockingPrint`, `PoolFreeEx` | via puntatore: `DebugInit` |
| `80029a14` | `DebugInit` | 488 | Testi: `Debug`, `Debug Blocking`, `UART Flush Mutex` +1. Dati: `uiMonitorType`, `txDebugQueue`, `txBlockingMutex` +5 | `IsUartOpened`, `PoolAllocEx`, `_tx_queue_create`, `_tx_mutex_create`, `PoolCreateEx` +2 | `AppInitDebug` |

## Tra Os/Misc/Debug.c e Os/Misc/Timing.c

7 funzioni, da `80029bfc` a `80029c48`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80029bfc` | `DebugEnableUsbPrint` | 12 | Imposta `gbUsbOn` | — | `UsbAgent`, `UsbAgent`, `UsbMultiConfig` |
| `80029c08` | `DebugEnableAllPrints` | 16 | Dati: `bPrintEnabled` | — | `main`, `HceGetMonitorType`, `AppInitEnablePrints`, `AppSetParamLong`, `MonitorPowerConsumptionGo` |
| `80029c18` | `DebugGetPrintCapability` | 12 | Restituisce `bPrintEnabled` | — | `OsSysCheckNullHandler`, `_tx_isr_handle_exception` |
| `80029c24` | `DebugGetMonitorType` | 12 | Restituisce `uiMonitorType` | — | `read`, `write`, `MonitorCommandGet`, `MonitorInit` |
| `80029c30` | `DebugIsPrint` | 12 | Restituisce `g_hhPrint` | — | `StillPreviewFreeRawBuffers`, `StillCaptureAllocEmulationBuffer`, `StillImageTuneIpuC10` |
| `80029c3c` | `DebugPrintOff` | 12 | Azzera `g_hhPrint` | — | — |
| `80029c48` | `DebugPrintOn` | 16 | Dati: `g_hhPrint` | — | — |

## Os/Misc/Timing.c

25 funzioni, da `80029c58` a `8002bc58`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80029c58` | `TimingAllocate` | 168 | Dati: `uiMaxEntries`, `puiTiming`, `pbyTimingString` +1 | `PoolAllocEx` | `TimingMarkEx`, `PowerStateStart`, `AeStoroboPreSet`, `MonitorC2CCalibrate`, `MonitorTimeCheck` +1 |
| `80029d00` | `TimingStart` | 256 | Testi: `Start`. Dati: `uiMaxEntries`, `pbyThreadName`, `uiActiveGroups` +3 | `memset`, `_tx_counter_get` | `TimingMarkEx`, `PowerStateStart`, `AeStoroboPreSet`, `MonitorC2CCalibrate`, `MonitorTimeCheck` +1 |
| `80029e00` | `TimingMark` | 396 | Testi: `Kernel`. Dati: `bTimingPaused`, `bTimingActive`, `uiActiveGroups` +6 | `_tx_thread_interrupt_control`, `_tx_thread_identify`, `_tx_counter_get`, `strncpy` | `TimingMarkF`, `TimingMarkEx`, `PowerSendData`, `PowerCommitData`, `PowerStateStart` +84 |
| `80029f8c` | `TimingMarkF` | 128 | Dati: `bTimingPaused`, `bTimingActive`, `uiActiveGroups` | `vsprintf`, `TimingMark` | `PowerStateStop`, `SpSend`, `SpReceive`, `CaptureSwapBufferEx`, `CaptureInsertField` +34 |
| `8002a00c` | `TimingMarkEx` | 164 | Dati: `uiMaxEntries`, `bTimingActive`, `uiActiveGroups` | `TimingMark`, `TimingAllocate`, `TimingStart` | `TimingMarkFEx` |
| `8002a0b0` | `TimingMarkFEx` | 64 |  | `vsprintf`, `TimingMarkEx` | — |
| `8002a0f0` | `TimingStop` | 12 | Azzera `bTimingActive` | — | `PowerStateStop`, `OsSysHaltEx`, `OsSysDump`, `_tx_isr_handle_exception_dump`, `AeDramManipulationCapture` +3 |
| `8002a0fc` | `TimingResume` | 12 | Azzera `bTimingPaused` | — | — |
| `8002a108` | `TimingPause` | 16 | Dati: `bTimingPaused` | — | — |
| `8002a118` | `TimingFprintf` | 76 |  | `vsprintf`, `strlen`, `_fx_file_write` | `TimingDumpToOutput`, `TimingCreateTimeScript`, `LightLogDump` |
| `8002a164` | `TimingDumpToOutput` | 1240 | Testi: `%08d %cs - %s`, `Thread: %s`. Dati: `gulChipFreq`, `uiTimingCount`, `uiTimingIndex` +5 | `memset`, `sprintf`, `fputs`, `PoolCallocEx`, `PoolFreeEx` +3 | `TimingDump`, `TimingDumpFile` |
| `8002a63c` | `TimingDump` | 36 | Dati: `uiTimingCount` | `TimingDumpToOutput` | `OsSysHaltEx`, `OsSysDump`, `_tx_isr_handle_exception_dump`, `AeDramManipulationCapture`, `MonitorTimeCheck` |
| `8002a660` | `TimingDumpFile` | 244 | Dati: `uiTimingCount` | `_fx_file_delete`, `_fx_file_create`, `PoolAllocEx`, `_fx_file_open`, `TimingDumpToOutput` +3 | `MonitorTimeCheck` |
| `8002a754` | `TimingDumpStatLastEntries` | 972 | Testi: `Timing statistics for [%s]-->[%s]:`, `Average: %u %cs (%u entries)`, `Max: %u %cs` +2. Dati: `gulChipFreq`, `uiTimingCount`, `uiMaxEntries` +2 | `fprintf`, `strcmp` | `TimingDumpStat` |
| `8002ab20` | `TimingDumpStat` | 16 | Breve; unica chiamata a `TimingDumpStatLastEntries`. Dati: `uiMaxEntries` | `TimingDumpStatLastEntries` | `MonitorMovieTimeMarkStop` |
| `8002ab30` | `TimingCreateTimeScript` | 1720 | Testi: `\DCIM\Default.sig`, `GROUP TIMING "Timing" %d`, `GROUP_END` +4. Dati: `uiMaxEntries`, `gulChipFreq`, `uiTimingIndex` +2 | `PoolCallocEx`, `_fx_file_delete`, `_fx_file_create`, `PoolAllocEx`, `_fx_file_open` +7 | `MonitorTimeCheck` |
| `8002b1e8` | `TimingFree` | 312 | Testi: `ERROR: TimingFree() called before TimingStop()`. Dati: `bTimingActive`, `puiTiming`, `pbyTimingString` +3 | `PoolFreeEx`, `OsSysHaltEx` | `PowerStateStop`, `AeDramManipulationCapture`, `MonitorC2CCalibrate`, `MonitorTimeCheck`, `MonitorMovieTimeMarkStop` |
| `8002b320` | `TimingFindNextLabel` | 344 | Dati: `gulChipFreq`, `puiTiming`, `uiTimingCount` +3 | `strcmp` | `PowerStateStop`, `MonitorC2CCalibrate` |
| `8002b478` | `TimingFindPrevLabel` | 376 | Dati: `gulChipFreq`, `puiTiming`, `uiTimingCount` +3 | `strcmp` | — |
| `8002b5f0` | `TimingGetNextString` | 288 | Testi: `%08d %cs - %s`, `08d %cs - %s`. Dati: `gulChipFreq`, `uiTimingCount`, `uiMaxEntries` +3 | `sprintf` | `PowerStateParse` |
| `8002b710` | `LightLogInit` | 164 | Testi: `LightLogMutex`. Dati: `puiLogTimeArr`, `puiLogDataArr`, `txLightLogMutex` +1 | `PoolCallocEx`, `_tx_mutex_create` | — |
| `8002b7b4` | `LightLogReInit` | 272 | Testi: `Reinit`. Dati: `_libc_data`, `txLightLogMutex`, `puiLogTimeArr` +2 | `fwrite`, `_tx_mutex_get`, `PoolReallocEx`, `memset`, `_tx_mutex_put` | — |
| `8002b8c4` | `LightLogDump` | 696 | Testi: `==================================`, `Small log: %d`, `%.8u %d` +4. Dati: `_libc_data`, `puiLogTimeArr`, `uiLogArrSize` +3 | `fwrite`, `fprintf`, `_tx_mutex_get`, `_tx_mutex_put`, `AppMediaGetCurrentHandle` +10 | — |
| `8002bb7c` | `LightLogItem` | 220 | Dati: `puiLogTimeArr`, `txLightLogMutex`, `uiIndex.0` +2 | `_tx_mutex_get`, `_tx_counter_get`, `_tx_mutex_put` | — |
| `8002bc58` | `LightLogUnint` | 100 | Dati: `txLightLogMutex`, `puiLogTimeArr`, `puiLogDataArr` | `_tx_mutex_delete`, `PoolFreeEx` | — |

## Os/Misc/Cpu.c

22 funzioni, da `8002bcbc` a `8002d4e8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8002bcbc` | `CpuCacheInfoGet` | 340 | Testi: `Invalid cache type!`. Dati: `sCopCacheResources`, `sCpuCacheResources` | `READ_HW_VER_C10`, `OsSysHaltEx` | `MonitorCacheTest` |
| `8002be10` | `DcacheGetSize` | 172 | Dati: `sCopCacheResources`, `sCpuCacheResources` | `READ_HW_VER_C10` | `CPU_InvalidateDCacheRegion`, `CPU_FlushDCacheRegion` |
| `8002bebc` | `InvalidateDcacheRegionByIndex` | 496 | Dati: `sCopCacheResources`, `sCpuCacheResources` | `READ_HW_VER_C10`, `_tx_thread_interrupt_control` | `CPU_InvalidateDCacheRegion`, `CPU_FlushDCacheRegion` |
| `8002c0ac` | `CPU_InvalidateDCacheRegion` | 296 | Testi: `%s(0x%08X, %d)`, `CPU_InvalidateDCacheRegion`, `Address range is outside of KSEG0!`. Dati: `_libc_data` | `DcacheGetSize`, `fprintf`, `OsSysHaltEx`, `InvalidateDcacheRegionByIndex`, `InvalidateDCacheRegionByAddr` | `DmaMemCopy`, `SensorAeProcessLine`, `DirectScaleYUV`, `DirectCompress`, `DirectImageProcessing` +2 |
| `8002c1d4` | `CPU_FlushDCacheRegion` | 312 | Testi: `CPU_FlushDCacheRegion`, `%s(0x%08X, %d)`, `Address range is outside of KSEG0!`. Dati: `_libc_data` | `DcacheGetSize`, `fprintf`, `OsSysHaltEx`, `InvalidateDcacheRegionByIndex`, `FlushDCacheRegionByAddr` +1 | `PoolHandleFlags`, `PoolCallocPagesEx`, `PoolAllocPagesEx`, `PutMarker`, `Init` +74 |
| `8002c30c` | `RomSetControl` | 44 |  | — | `Reboot` |
| `8002c338` | `CpuPreFetchInit` | 304 | Dati: `sCopCacheResources`, `sCpuCacheResources` | `READ_HW_VER_C10` | `CpuInit` |
| `8002c468` | `CpuPreFetchStart` | 708 | Dati: `sCopCacheResources`, `sCpuCacheResources` | `READ_HW_VER_C10`, `_tx_mutex_get`, `_tx_mutex_put` | `CpuEnableInstructionPreFetch`, `LdcDfTranslatorVertical`, `LdcDfTranslatorCaller`, `MonitorCacheTest` |
| `8002c72c` | `CpuPreFetchStop` | 412 | Testi: `Incorrect PF Buffer`. Dati: `sCopCacheResources`, `sCpuCacheResources` | `READ_HW_VER_C10`, `OsSysHaltEx`, `_tx_mutex_get`, `_tx_mutex_put` | `LdcDfTranslatorVertical`, `LdcDfTranslatorCaller`, `MonitorCacheTest` |
| `8002c8c8` | `CpuPreFetchFlush` | 336 | Dati: `sCopCacheResources`, `sCpuCacheResources` | `READ_HW_VER_C10`, `_tx_mutex_get`, `_tx_mutex_put` | — |
| `8002ca18` | `CpuEnableInstructionPreFetch` | 112 | Dati: `__fb_section_3_end` | `CpuPreFetchStart` | `tx_application_define` |
| `8002ca88` | `CustomIsrGetID` | 196 | Testi: `Incorrect Isr Id` | `OsSysHaltEx` | `CustomIsrStop`, `CustomIsrStart` |
| `8002cb4c` | `CustomIsrStop` | 104 | Dati: `isrCustomIntArray` | `_tx_isr_unregister`, `CustomIsrGetID`, `_tx_isr_get_status`, `_tx_isr_mask` | `CustomIsrStart`, `DirectStopVsyncInt`, `DirectSensorCustomIsrStop`, `DirectCustomIsrStop` |
| `8002cbb4` | `CustomIsrStart` | 216 | Dati: `isrCustomIntArray` | `CustomIsrGetID`, `_tx_isr_register`, `_tx_isr_clear`, `_tx_isr_unmask`, `CustomIsrStop` | `DirectStartVsyncInt`, `DirectSensorCustomIsrStart`, `DirectHandleIsr`, `DirectCustomIsrStart` |
| `8002cc8c` | `CustomIsrClear` | 44 | Dati: `isrCustomIntArray` | `memset` | `SensorInit` |
| `8002ccb8` | `CpuWdiDisable` | 84 |  | `_tx_thread_interrupt_control`, `_tx_isr_clear`, `_tx_isr_mask` | `AppWdiDisable` |
| `8002cd0c` | `CpuWdiEnable` | 76 |  | `_tx_thread_interrupt_control`, `_tx_isr_unmask` | `AppWdiEnable` |
| `8002cd58` | `CpuWdiConfigure` | 200 |  | `_tx_thread_interrupt_control`, `_tx_isr_clear` | `AppWdiConfigure` |
| `8002ce20` | `CpuCacheUnlock` | 524 | Dati: `sCopCacheResources`, `sCpuCacheResources` | `READ_HW_VER_C10`, `_tx_mutex_get`, `_tx_mutex_put`, `OsSysHaltEx` | `CpuCacheFetchLock`, `MonitorCacheTest`, `MonitorRunLocked` |
| `8002d02c` | `CpuCacheFetchLock` | 652 | Testi: `%s: Invalid address range [0x%08X:0x%08X]`, `CpuCacheFetchLock`, `%s: Locking resources exhauseted at 0x%08X` +1. Dati: `sCopCacheResources`, `sCpuCacheResources`, `_libc_data` | `READ_HW_VER_C10`, `fprintf`, `_tx_mutex_get`, `_tx_mutex_put`, `CpuCacheUnlock` | `MonitorCacheTest`, `MonitorRunLocked` |
| `8002d2b8` | `CpuCacheLockDump` | 560 | Testi: `Invalid cache type (%d).`, `COP`, `CPU` +2. Dati: `sCopCacheResources`, `sCpuCacheResources`, `_libc_data` | `READ_HW_VER_C10`, `fprintf`, `fputc` | `MonitorCacheTest` |
| `8002d4e8` | `CpuInit` | 684 | Testi: `CacheCpu`, `Icache error`, `Dcache error` +3. Dati: `sCpuCacheResources`, `sCopCacheResources`, `sMallocInfo` +1 | `READ_HW_VER_C10`, `_tx_mutex_create`, `OsSysHaltEx`, `memset`, `CpuPreFetchInit` | `main`, `tx_application_define` |

## Tra Os/Misc/Cpu.c e Os/Misc/List.c

35 funzioni, da `8002d794` a `8002e48c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8002d794` | `Reboot` | 636 | Testi: `Reboot`. Dati: `__spd1_end` | `SensorStop`, `DisplayOff`, `UsbDeviceConnect`, `_tx_thread_interrupt_control`, `READ_HW_VER_C10` +14 | `AppSetMode`, `DoReboot` |
| `8002da10` | `gettimeofday` | 8 | Restituisce sempre 0 | — | `ThreadAvAudioPlayDecoder`, `av_gettime`, `time` |
| `8002da18` | `LastErrorGet` | 12 | Restituisce `uiLastError` | — | `AppGetParamLong`, `MonitorGetLastError` |
| `8002da24` | `LastErrorSet` | 16 | Dati: `uiLastError` | — | `Dump`, `AppSetParamLong`, `SensorAcquireFreeBuffer`, `SensorAcquireDcFreeBuffer`, `PinDeliver` +3 |
| `8002da34` | `MemLeakCounterSet` | 52 | Dati: `uiMemLeakCounter` | — | `Dump`, `AppGetParamLong` |
| `8002da68` | `MemLeakCounterGet` | 12 | Restituisce `uiMemLeakCounter` | — | `AppGetParamLong` |
| `8002da74` | `wcslen` | 48 |  | — | `wcscasecmp`, `wcscmp`, `wcscpy`, `wcscat`, `wcsrchr` +5 |
| `8002daa4` | `wcsncasecmp` | 164 |  | — | `wcscasecmp` |
| `8002db48` | `wcscasecmp` | 112 |  | `wcslen`, `wcsncasecmp` | — |
| `8002dbb8` | `wcsncmp` | 76 |  | — | `wcsstr` |
| `8002dc04` | `wcscmp` | 160 |  | `wcslen` | — |
| `8002dca4` | `wcsncpy` | 120 |  | `memset` | `wcscpy` |
| `8002dd1c` | `wcscpy` | 64 |  | `wcslen`, `wcsncpy` | `wcscat` |
| `8002dd5c` | `wcscat` | 68 |  | `wcslen`, `wcscpy` | — |
| `8002dda0` | `wcsrchr` | 116 |  | `wcslen` | — |
| `8002de14` | `wcschr` | 116 |  | `wcslen` | — |
| `8002de88` | `wcsstr` | 172 |  | `wcslen`, `wcsncmp` | — |
| `8002df34` | `wcscapcase` | 56 |  | — | — |
| `8002df6c` | `wsrisasciistringn` | 76 |  | — | — |
| `8002dfb8` | `ListInsert` | 180 |  | `_tx_thread_interrupt_control` | `SubmitRequest`, `ListAddTail`, `ListSwapObjects`, `DcfScanDir`, `DcfRenameDir` +4 |
| `8002e06c` | `ListAddHead` | 136 |  | `_tx_thread_interrupt_control` | `Alloc`, `PoolCreateDirect`, `PoolCreateEx`, `ApsDcfCreateListForRemove` |
| `8002e0f4` | `ListAddTail` | 12 | Breve; unica chiamata a `ListInsert` | `ListInsert` | `PwmTimerPreallocate`, `PwmTimerAddObj`, `CecRegCmdListAdd`, `DcfRemoveEx`, `DpofJAddSrc` +5 |
| `8002e100` | `ListRemove` | 164 |  | `_tx_thread_interrupt_control` | `Free`, `PoolDestroy`, `IsrDmaLineEnd`, `IsrDmaBlockEnd`, `ListIterateAndDelete` +23 |
| `8002e1a4` | `ListGetTail` | 20 |  | — | `DmaListFind`, `DcfLockAll`, `DcfDeleteAll`, `DcfGetLast`, `DcfListFindForDirInsert` +4 |
| `8002e1b8` | `ListGetHead` | 20 |  | — | `Free`, `Dump`, `Commit`, `PoolGetPoolByPointer`, `PoolLeakDetectResetAll` +42 |
| `8002e1cc` | `ListGetNext` | 20 |  | — | `Free`, `Dump`, `Commit`, `PoolGetPoolByPointer`, `PoolLeakDetectResetAll` +35 |
| `8002e1e0` | `ListGetPrev` | 20 |  | — | `DmaListFind`, `ListSwapObjects`, `DcfLockAll`, `DcfDeleteAll`, `DcfGetPrev` +7 |
| `8002e1f4` | `ListReset` | 80 |  | `_tx_thread_interrupt_control` | `PoolInit`, `DmaInit`, `DmaListDelete`, `ListMove`, `PwmTimerCleanList` +16 |
| `8002e244` | `ListFind` | 128 | Chiama tramite puntatore | `ListGetHead`, `ListGetNext` | `ApsFilePropPartitionFindByIndex` |
| `8002e2c4` | `ListIterate` | 116 | Chiama tramite puntatore | `ListGetHead`, `ListGetNext` | `PrepareFileForUsb`, `ApsFilePropPartitionGetTotalSize`, `ApsSaveWrite` |
| `8002e338` | `ListIterateAndDelete` | 168 | Chiama tramite puntatore | `ListGetHead`, `ListGetNext`, `ListRemove` | — |
| `8002e3e0` | `ListDeleteAndIterate` | 132 | Chiama tramite puntatore | `ListGetHead`, `ListGetNext`, `ListRemove` | `ApsFreeFileProp` |
| `8002e464` | `ListGetCount` | 8 |  | — | `ListLimit`, `CaptureFileStripListGetCount`, `CaptureFileStripListRemoveObjectFromHead`, `CaptureFileStripListRemoveObjectFromTail`, `CaptureFileStripListGetFirst` +1 |
| `8002e46c` | `ListMove` | 32 | Breve; unica chiamata a `ListReset` | `ListReset` | — |
| `8002e48c` | `ListSwapObjects` | 300 |  | `_tx_thread_interrupt_control`, `ListGetPrev`, `ListRemove`, `ListInsert` | — |

## Os/Misc/List.c

1 funzioni, da `8002e5b8` a `8002e5b8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8002e5b8` | `ListLimit` | 244 |  | `ListGetCount`, `ListGetHead`, `ListGetNext`, `ListRemove`, `PoolFreeEx` | — |
