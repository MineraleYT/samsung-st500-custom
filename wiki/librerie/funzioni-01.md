# Librerie generiche: funzioni, parte 1 di 6

[Inizio](../README.md) · [Librerie generiche](README.md) · [successiva](funzioni-02.md)

## Libreria C: primitive

16 funzioni, da `800008e0` a `80000bac`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800008e0` | `__fb_section_1_start` = `__profiler_start` = `open` | 16 |  | — | via puntatore: `HceFastBootSectionMarkers`, `AppPrintVersion` |
| `800008f0` | `close` | 8 | Restituisce sempre 1 | — | `fclose` |
| `800008f8` | `read` | 320 |  | `DebugGetMonitorType`, `UartGetUserId`, `UartReadFifo`, `BlockingPrint` | `fread` |
| `80000a38` | `write` | 272 |  | `DebugGetMonitorType`, `UartGetUserId`, `UartWritePollingFifo` | `_flsbuf`, `_flspbuf`, `to_fs` |
| `80000b48` | `lseek` | 12 |  | — | `_fflush`, `fseek`, `fsetpos` |
| `80000b54` | `fstat` | 8 | Restituisce sempre 0 | — | — |
| `80000b5c` | `ioctl` | 16 |  | — | `isatty` |
| `80000b6c` | `flockfile` | 8 | Vuota: non fa nulla | — | `vfprintf`, `fclose`, `fflush`, `fgets`, `fputc` +6 |
| `80000b74` | `funlockfile` | 8 | Vuota: non fa nulla | — | `vfprintf`, `_flockfree`, `fclose`, `fflush`, `_flsobuf` +9 |
| `80000b7c` | `ftrylockfile` | 8 | Restituisce sempre 0 | — | `_flsobuf`, `_flslbuf` |
| `80000b84` | `_exit` | 8 |  | — | `exit` |
| `80000b8c` | `malloc` | 8 | Restituisce sempre 0 | — | `_ioballoc`, `png_create_struct_2`, `png_malloc_default`, `zcalloc`, `sdic_Resize_Image2LBP` +7 |
| `80000b94` | `free` | 8 | Vuota: non fa nulla | — | `png_destroy_struct_2`, `png_free_default`, `zcfree`, `acedbparse`, `median_filter` +4 |
| `80000b9c` | `realloc` | 8 | Restituisce sempre 0 | — | `_flsbuf` |
| `80000ba4` | `getenv` | 8 | Restituisce sempre 0 | — | — |
| `80000bac` | `pthread_mutex_lock` | 8 | Restituisce sempre 0 | — | `_ioballoc`, `atexit`, `exit` |

## Libreria C: stringhe e memoria

25 funzioni, da `80052020` a `800535d4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80052020` | `memchr` | 48 |  | — | `to_io`, `tt_face_find_bdf_prop` |
| `80052050` | `memcmp` | 152 |  | — | `PoolInfoCheckOverflow`, `ConfigImageData`, `VOPU_SetInputParams`, `VOPU_Submit`, `LscSetParameters` +21 |
| `800520e8` | `memcpy` | 360 |  | — | `PoolReallocEx`, `Realloc`, `CguPrintStatistics`, `DcuClientSet`, `DcuClientGet` +342 |
| `80052250` | `memmove` | 116 |  | `memcpy` | `CecRspQueueGet`, `Blit`, `XML_GetBuffer`, `flush_packet`, `filter` +6 |
| `800522c4` | `memset` | 168 |  | — | `main`, `Calloc`, `Init`, `PoolInfoInit`, `Calloc` +605 |
| `80052584` | `offtime` | 108 | Dati: `_libc_storage_key_offtime.1`, `tm.0` | `_libc_private_storage` | — |
| `800525f0` | `sscanf` | 104 |  | `strlen` | `PowerStateParse`, `PowerStateTime`, `Adj_Af_Punt`, `Adj_Af_Zoom`, `Adj_Af_Etc` +237 |
| `80052658` | `vsscanf` | 108 |  | `strlen` | — |
| `800526c4` | `strcasecmp` | 128 | Dati: `charmap` | — | `DcfGetExtensionCode`, `DcfFilterMatch`, `DcfRemoveExcluded`, `DcfCheckFilesForDelete`, `AppDcfGetFileType` +9 |
| `80052744` | `strncasecmp` | 96 | Dati: `charmap` | — | `DcfMatchExtension`, `DcfFilterMatch`, `DcfListFindForDirInsert`, `AppResourceGetPathEx`, `AppResourceGetPath` +5 |
| `800527a4` | `strcat` | 156 | Dati: `PtpCheckFileMatch` | `strcpy` | `PowerStateParse`, `OsDumpThreadTable`, `AppFbLoader`, `CopPrimaryBoot`, `CecDbgBufAdd` +49 |
| `80052840` | `strchr` | 144 | Dati: `PtpCheckFileMatch` | — | `AppDcfGetHandleByPath`, `AppDcfGetFileType`, `AppFoFileCopy`, `AppFileGetAttributes`, `DpofFileGets` +6 |
| `800528d0` | `strcmp` | 288 |  | — | `SmdbSelectModeConfig`, `SmdbModePhaseToId`, `SmdbDumpSlotMac`, `SmdbInit`, `TimingDumpToOutput` +111 |
| `800529f0` | `strcpy` | 416 |  | — | `Printf_NB`, `PowerSendData`, `PowerPrepareData`, `AppFbLoader`, `strcat` +95 |
| `80052b90` | `strlen` | 36 |  | — | `AeDebugLogWrite`, `AeDebugFileWrite`, `Dump`, `strupr`, `Printf_B` +187 |
| `80052bb4` | `strncat` | 172 | Dati: `PtpCheckFileMatch` | — | `PCString::Concate(char*, char const*, u…` |
| `80052c60` | `strncmp` | 216 | Dati: `PtpCheckFileMatch` | — | `TlMountUnits`, `ApsWavRiffSetChunkData`, `ApsWavPrepareRiffFile`, `DirectFsDirectoryChange`, `DirectDcfGetDirInfo` +23 |
| `80052d38` | `strncpy` | 208 | Dati: `PtpCheckFileMatch` | — | `BlockingPrint`, `Printf_B`, `TimingMark`, `TimingDumpToOutput`, `TimingCreateTimeScript` +42 |
| `80052e08` | `strrchr` | 32 |  | — | `yuv_read`, `yuv_write`, `match_ext`, `MonitorGStabilizerCapture`, `MonitorGetSymbolAddress` +4 |
| `80052e28` | `strstr` | 84 |  | — | `PowerStateParse`, `CecDbgBufDump`, `DcfRemoveExcluded`, `AeAdjustGetIrisAdjustRange`, `AeGetValueString` +14 |
| `80052f98` | `Z2cSetParam` | 220 | Dati: `uiZ2cSwDataHoldTimeAdjustment`, `uiZ2cSwClkAdjustment`, `uiZ2cSwPullupCircuitDelay` +2 | — | `AppSetParamLong` |
| `80053074` | `IsrZ2cRead` | 656 | Dati: `hZ2cActive`, `uiAddrIndex.1`, `evZ2c` +3 | `_tx_event_flags_set`, `_tx_isr_suspend`, `CguUnitSetEnabled` | via puntatore: `Z2cInit` |
| `80053304` | `IsrZ2cWrite` | 388 | Dati: `hZ2cActive`, `evZ2c`, `isrZ2cWrite` +2 | `_tx_event_flags_set`, `_tx_isr_suspend`, `CguUnitSetEnabled` | via puntatore: `Z2cInit` |
| `80053488` | `thrZ2cWriteByte` | 332 | Dati: `evZ2c`, `hZ2cActive` | `_tx_event_flags_get`, `_tx_thread_sleep` | via puntatore: `Z2cInit` |
| `800535d4` | `Z2cInit` | 304 | Testi: `Z2c`, `Z2C`, `Z2c Writer`. Dati: `evZ2c`, `hZ2cActive`, `txZ2cMutex` +7 | `_tx_event_flags_create`, `_tx_mutex_create`, `_tx_isr_register`, `_tx_isr_unmask`, `GpioGroupSelect` +2 | in tabella: `sSectionInit` |

## Libreria C: printf e stdio

27 funzioni, da `801b94d8` a `801bb808`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801b94d8` | `__udivdi3` | 28 |  | — | `PoolInfoDump`, `CguFreqQuery`, `CguClkConfig`, `PwmCalcHighLowEx`, `OsDumpThreadTable` +40 |
| `801b94f4` | `__umoddi3` | 40 |  | — | `StillPreviewLDCConvToPreview`, `vfprintf`, `av_rescale`, `mpeg1z_encode_picture_header`, `RemainTimeCalc` |
| `801b951c` | `__divdi3` | 176 |  | — | `CguFreqQuery`, `divFixFix`, `LdcDfTranslatorVertical`, `LdcDfTranslatorCaller`, `ChromaticAberrationCalculation` +41 |
| `801b95cc` | `__moddi3` | 176 |  | — | `av_frac_init`, `av_frac_add`, `ff_gcd`, `mpeg4z_encode_picture_header` |
| `801b9a00` | `vfprintf` | 5620 | Testi: `NaN`, `-Inf`, `+Inf` +1. Dati: `errno`, `spaceData`, `lLineBuffer` +1 | `flockfile`, `fflush`, `funlockfile`, `_flsbuf`, `__umoddi3` +9 | `PowerStatePrintf`, `vprintf`, `fprintf`, `printf`, `__vsnprintf` +1 |
| `801baff4` | `vprintf` | 44 | Breve; unica chiamata a `vfprintf`. Dati: `_libc_data` | `vfprintf` | `DebugPrint`, `M_Print(char const*, ...)` |
| `801bb020` | `fprintf` | 36 | Breve; unica chiamata a `vfprintf` | `vfprintf` | `Dump`, `PoolInfoStore`, `PoolInfoPrintEntry`, `PoolInfoFree`, `PoolInfoDump` +470 |
| `801bb044` | `printf` | 56 | Dati: `_libc_data` | `vfprintf` | — |
| `801bb07c` | `abort` | 12 |  | — | `doCdataSection`, `appendAttributeValue`, `prologProcessor`, `avi_write_header`, `mpeg_mux_init` +7 |
| `801bb088` | `_flsbuf` | 488 | Dati: `errno` | `realloc`, `_o_init`, `write`, `_flspbuf` | `vfprintf`, `putc_unlocked`, `fwrite` |
| `801bb270` | `_flspbuf` | 168 | Dati: `errno` | `write` | `_flsbuf`, `_fflush`, `to_io`, `fwrite` |
| `801bb318` | `__vsnprintf` | 84 |  | `vfprintf` | `vsprintf`, `__snprintf`, `sprintf`, `vsnprintf`, `snprintf` |
| `801bb36c` | `vsprintf` | 44 | Breve; unica chiamata a `__vsnprintf` | `__vsnprintf` | `AeDebugLogWrite`, `AeDebugFileWrite`, `TimingMarkF`, `TimingMarkFEx`, `TimingFprintf` +7 |
| `801bb398` | `__snprintf` | 32 | Breve; unica chiamata a `__vsnprintf` | `__vsnprintf` | — |
| `801bb3b8` | `sprintf` | 52 |  | `__vsnprintf` | `TimingDumpToOutput`, `TimingGetNextString`, `LightLogDump`, `PowerStateParse`, `OsSysCheckThreadStack` +217 |
| `801bb3ec` | `vsnprintf` | 28 | Breve; unica chiamata a `__vsnprintf` | `__vsnprintf` | `Printf_B`, `Printf_NB`, `url_fprintf`, `_PRINT(char const*, ...)`, `AppMgr_Printf` |
| `801bb408` | `snprintf` | 32 | Breve; unica chiamata a `__vsnprintf` | `__vsnprintf` | `HandleMemoryProtectionInterrupt`, `AeGetOSDTvInfo`, `AeGetOSDAvInfo`, `mpjpeg_write_header`, `mpjpeg_write_packet` +34 |
| `801bb428` | `modf` | 28 |  | — | `vfprintf` |
| `801bb444` | `_i_init` | 148 |  | `_bufalloc`, `isatty` | `fread` |
| `801bb4d8` | `_cleanup` | 32 | Breve; unica chiamata a `_fwalk` | `_fwalk` | via puntatore: `_o_init` |
| `801bb4f8` | `_o_init` | 164 | Dati: `_libc_data` | `_bufalloc`, `isatty` | `_flsbuf`, `fwrite` |
| `801bb59c` | `_ioballoc` | 280 | Dati: `iob_mx`, `_libc_data` | `pthread_mutex_lock`, `malloc`, `pthread_mutex_unlock`, `memset` | — |
| `801bb6b4` | `_iobfree` | 12 |  | — | `fclose` |
| `801bb6c0` | `_fwalk` | 144 | Dati: `_libc_data` | — | `_cleanup`, `fflush`, `fread` |
| `801bb750` | `_flockfree` = `_weak__flockfree` | 28 | Breve; unica chiamata a `funlockfile` | `funlockfile` | `fclose` |
| `801bb76c` | `fclose` | 156 | Dati: `errno` | `flockfile`, `funlockfile`, `fflush`, `close`, `_buffree` +2 | via puntatore: `_cleanup` |
| `801bb808` | `isatty` | 44 | Breve; unica chiamata a `ioctl` | `ioctl` | `_i_init`, `_o_init` |

## Independent/Xml/xmlparse.c

79 funzioni, da `802459b4` a `8024ab94`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802459b4` | `destroyBindings` | 112 |  | `PoolFreeEx` | `XML_ParserFree` |
| `80245a24` | `poolDestroy` | 156 |  | `PoolFreeEx` | `XML_ParserFree` |
| `80245ac0` | `XML_UseParserAsHandlerArg` | 8 |  | — | — |
| `80245ac8` | `XML_SetUserData` | 32 |  | — | `XmlStartParser` |
| `80245ae8` | `XML_GetBase` | 8 |  | — | — |
| `80245af0` | `XML_GetSpecifiedAttributeCount` | 8 |  | — | — |
| `80245af8` | `XML_GetIdAttributeIndex` | 8 |  | — | — |
| `80245b00` | `XML_SetElementHandler` | 12 |  | — | `XmlStartParser` |
| `80245b0c` | `XML_SetCharacterDataHandler` | 8 |  | — | `XmlStartParser` |
| `80245b14` | `XML_SetProcessingInstructionHandler` | 8 |  | — | — |
| `80245b1c` | `XML_SetCommentHandler` | 8 |  | — | — |
| `80245b24` | `XML_SetCdataSectionHandler` | 12 |  | — | — |
| `80245b30` | `XML_SetDefaultHandler` | 12 |  | — | — |
| `80245b3c` | `XML_SetDefaultHandlerExpand` | 16 |  | — | — |
| `80245b4c` | `XML_SetDoctypeDeclHandler` | 12 |  | — | — |
| `80245b58` | `XML_SetUnparsedEntityDeclHandler` | 8 |  | — | — |
| `80245b60` | `XML_SetExternalParsedEntityDeclHandler` | 8 |  | — | — |
| `80245b68` | `XML_SetInternalParsedEntityDeclHandler` | 8 |  | — | — |
| `80245b70` | `XML_SetNotationDeclHandler` | 8 |  | — | — |
| `80245b78` | `XML_SetNamespaceDeclHandler` | 12 |  | — | — |
| `80245b84` | `XML_SetNotStandaloneHandler` | 8 |  | — | — |
| `80245b8c` | `XML_SetExternalEntityRefHandler` | 8 |  | — | — |
| `80245b94` | `XML_SetExternalEntityRefHandlerArg` | 12 |  | — | — |
| `80245ba0` | `XML_SetUnknownEncodingHandler` | 12 |  | — | — |
| `80245bac` | `XML_SetParamEntityParsing` | 8 |  | — | — |
| `80245bb4` | `XML_ParseBuffer` | 196 | Chiama tramite puntatore | — | `XML_Parse` |
| `80245c78` | `XML_GetBuffer` | 328 |  | `PoolAllocEx`, `memmove`, `memcpy`, `PoolFreeEx` | `XML_Parse` |
| `80245dc0` | `XML_Parse` | 572 | Chiama tramite puntatore | `XML_GetBuffer`, `memcpy`, `XML_ParseBuffer`, `PoolReallocEx`, `PoolAllocEx` | `XmlStartParser` |
| `80245ffc` | `XML_GetErrorCode` | 8 |  | — | `XmlStartParser` |
| `80246004` | `XML_GetCurrentByteIndex` | 36 |  | — | — |
| `80246028` | `XML_GetCurrentByteCount` | 36 |  | — | — |
| `8024604c` | `XML_GetCurrentLineNumber` | 108 | Chiama tramite puntatore | — | `XmlStartParser` |
| `802460b8` | `XML_GetCurrentColumnNumber` | 100 | Chiama tramite puntatore | — | — |
| `8024611c` | `reportDefault` | 252 | Chiama tramite puntatore | — | `XML_DefaultCurrent`, `doCdataSection`, `processXmlDecl`, `reportProcessingInstruction`, `reportComment` +3 |
| `80246218` | `XML_DefaultCurrent` | 60 |  | `reportDefault` | — |
| `80246254` | `XML_ErrorString` | 44 | Dati: `message.0` | — | `XmlStartParser` |
| `80246280` | `poolClear` | 104 |  | — | `reportProcessingInstruction`, `reportComment`, `doContent`, `prologProcessor` |
| `802462e8` | `addBinding` | 516 | Chiama tramite puntatore | `memcpy`, `PoolAllocEx`, `PoolReallocEx`, `PoolFreeEx` | `setContext`, `storeAtts` |
| `802464ec` | `poolGrow` | 544 |  | `PoolAllocEx`, `memcpy`, `PoolReallocEx` | `poolCopyString`, `poolAppend`, `poolStoreString`, `setContext`, `XML_ExternalEntityParserCreate` +7 |
| `8024670c` | `poolCopyString` | 148 |  | `poolGrow` | `XML_SetBase`, `XML_SetEncoding`, `XML_ParserCreate`, `setContext`, `XML_ExternalEntityParserCreate` +1 |
| `802467a0` | `XML_SetBase` | 76 |  | `poolCopyString` | — |
| `802467ec` | `XML_SetEncoding` | 80 |  | `poolCopyString` | — |
| `8024683c` | `doCdataSection` | 688 | Chiama tramite puntatore | `abort`, `reportDefault` | `doContent`, `cdataSectionProcessor` |
| `80246aec` | `handleUnknownEncoding` | 288 | Chiama tramite puntatore | `XmlSizeOfUnknownEncoding`, `PoolAllocEx`, `XmlInitUnknownEncoding` | `initializeEncoding`, `processXmlDecl` |
| `80246c0c` | `initializeEncoding` | 80 |  | `XmlInitEncoding`, `handleUnknownEncoding` | `externalEntityInitProcessor`, `prologInitProcessor` |
| `80246c5c` | `normalizePublicId` | 156 |  | — | `prologProcessor` |
| `80246cf8` | `defineAttribute` | 420 |  | `PoolReallocEx`, `PoolAllocEx` | `prologProcessor` |
| `80246e9c` | `errorProcessor` | 8 |  | — | via puntatore: `XML_ParseBuffer`, `XML_Parse` |
| `80246ea4` | `poolAppend` | 208 | Chiama tramite puntatore | `poolGrow` | `poolStoreString`, `appendAttributeValue`, `prologProcessor` |
| `80246f74` | `poolStoreString` | 104 |  | `poolAppend`, `poolGrow` | `processXmlDecl`, `reportProcessingInstruction`, `reportComment`, `getAttributeId`, `appendAttributeValue` +3 |
| `80246fdc` | `processXmlDecl` | 392 | Chiama tramite puntatore | `XmlParseXmlDecl`, `reportDefault`, `poolStoreString`, `handleUnknownEncoding` | `externalEntityInitProcessor3`, `prologProcessor` |
| `80247164` | `normalizeLines` | 132 |  | — | `reportProcessingInstruction`, `reportComment` |
| `802471e8` | `reportProcessingInstruction` | 308 | Chiama tramite puntatore | `reportDefault`, `poolStoreString`, `normalizeLines`, `poolClear` | `epilogProcessor`, `doContent`, `prologProcessor` |
| `8024731c` | `reportComment` | 188 | Chiama tramite puntatore | `reportDefault`, `poolStoreString`, `normalizeLines`, `poolClear` | `epilogProcessor`, `doContent`, `prologProcessor` |
| `802473d8` | `epilogProcessor` | 416 | Chiama tramite puntatore | `reportDefault`, `reportComment`, `reportProcessingInstruction` | `doContent` |
| `80247578` | `hashTableIterInit` | 28 |  | — | `XML_ParserFree`, `XML_ExternalEntityParserCreate`, `doContent` |
| `80247594` | `hashTableIterNext` | 56 |  | — | `XML_ParserFree`, `XML_ExternalEntityParserCreate`, `doContent` |
| `802475cc` | `hashTableInit` | 20 |  | — | `XML_ParserCreate` |
| `802475e0` | `hashTableDestroy` | 184 |  | `PoolFreeEx` | `XML_ParserFree` |
| `80247698` | `XML_ParserFree` | 480 | Chiama tramite puntatore | `PoolFreeEx`, `destroyBindings`, `poolDestroy`, `hashTableIterInit`, `hashTableIterNext` +1 | `XML_ParserCreate`, `XML_ParserCreateNS`, `XML_ExternalEntityParserCreate`, `XmlStartParser` |
| `80247878` | `XML_ParserCreate` | 660 |  | `PoolAllocEx`, `XmlPrologStateInit`, `poolInit`, `poolCopyString`, `hashTableInit` +3 | `XML_ParserCreateNS`, `XML_ExternalEntityParserCreate`, `XmlStartParser` |
| `80247b0c` | `hash` | 52 |  | — | `lookup` |
| `80247b40` | `lookup` | 836 |  | `PoolCallocEx`, `hash`, `PoolFreeEx` | `setContext`, `XML_ExternalEntityParserCreate`, `setElementTypePrefix`, `getAttributeId`, `appendAttributeValue` +3 |
| `80247e84` | `setContext` | 700 |  | `lookup`, `poolGrow`, `addBinding`, `poolCopyString` | `XML_ParserCreateNS`, `XML_ExternalEntityParserCreate` |
| `80248140` | `XML_ParserCreateNS` | 140 | Dati: `implicitContext.1` | `XML_ParserCreate`, `XmlInitEncoding`, `XmlGetUtf8InternalEncoding`, `setContext`, `XML_ParserFree` | `XML_ExternalEntityParserCreate` |
| `802481cc` | `XML_ExternalEntityParserCreate` | 1576 |  | `XML_ParserCreateNS`, `hashTableIterInit`, `hashTableIterNext`, `poolCopyString`, `lookup` +5 | — |
| `802487f4` | `setElementTypePrefix` | 340 |  | `poolGrow`, `lookup` | `storeAtts`, `prologProcessor` |
| `80248948` | `getAttributeId` | 624 |  | `poolStoreString`, `lookup`, `poolGrow` | `storeAtts`, `prologProcessor` |
| `80248bb8` | `appendAttributeValue` | 1004 | Dati: `implicitContext.1` | `abort`, `XmlUtf8Encode`, `poolGrow`, `poolAppend`, `poolStoreString` +1 | `storeAttributeValue` |
| `80248fa4` | `storeAttributeValue` | 180 |  | `appendAttributeValue`, `poolGrow` | `storeAtts`, `prologProcessor` |
| `80249058` | `storeAtts` | 2180 | Chiama tramite puntatore | `lookup`, `getAttributeId`, `storeAttributeValue`, `poolStoreString`, `PoolReallocEx` +7 | `doContent` |
| `802498dc` | `doContent` | 3908 | Testi: `of memory`. Dati: `implicitContext.1`, `cdataSectionProcessor`, `normal_skipS` | `reportDefault`, `storeAtts`, `PoolReallocEx`, `memcpy`, `epilogProcessor` +12 | `externalEntityInitProcessor3`, `contentProcessor`, `externalEntityContentProcessor` |
| `8024a820` | `externalEntityInitProcessor3` | 284 | Chiama tramite puntatore | `doContent`, `processXmlDecl` | `externalEntityInitProcessor2` |
| `8024a93c` | `externalEntityInitProcessor2` | 224 | Chiama tramite puntatore | `externalEntityInitProcessor3` | `externalEntityInitProcessor` |
| `8024aa1c` | `externalEntityInitProcessor` | 132 |  | `initializeEncoding`, `externalEntityInitProcessor2` | via puntatore: `XML_ExternalEntityParserCreate` |
| `8024aaa0` | `contentProcessor` | 48 | Breve; unica chiamata a `doContent` | `doContent` | `cdataSectionProcessor`, `prologProcessor` |
| `8024aad0` | `cdataSectionProcessor` | 148 |  | `doCdataSection`, `contentProcessor` | via puntatore: `doContent` |
| `8024ab64` | `externalEntityContentProcessor` | 48 | Breve; unica chiamata a `doContent` | `doContent` | via puntatore: `externalEntityInitProcessor3` |
| `8024ab94` | `prologProcessor` | 3064 | Dati: `implicitContext.1` | `processXmlDecl`, `reportDefault`, `PoolAllocEx`, `storeAttributeValue`, `defineAttribute` +14 | `prologInitProcessor` |

## Tra Independent/Xml/xmlparse.c e Independent/Xml/Xml.c

3 funzioni, da `8024b78c` a `8024b880`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8024b78c` | `prologInitProcessor` | 132 |  | `initializeEncoding`, `prologProcessor` | via puntatore: `XML_ParserCreate` |
| `8024b810` | `XmlInit` | 112 | Testi: `XmlParse%d`. Dati: `txXmlParserMutex` | `sprintf`, `_tx_mutex_create` | `DpsInit` |
| `8024b880` | `XmlDeInit` | 72 | Dati: `txXmlParserMutex`, `uiBlock.1` | `_tx_mutex_delete` | — |

## Independent/Xml/Xml.c

4 funzioni, da `8024b8c8` a `8024bc04`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8024b8c8` | `startElement` | 376 | Testi: `ERROR ! XML_MAX_ELEMENTS exceeded - %d!`. Dati: `parsers` | `strlen`, `PoolAllocEx`, `strcpy`, `Printf_B` | via puntatore: `XmlStartParser` |
| `8024ba40` | `endElement` | 32 | Dati: `parsers` | — | via puntatore: `XmlStartParser` |
| `8024ba60` | `contentHandler` | 420 | Dati: `parsers` | `strlen`, `PoolAllocEx`, `memcpy`, `PoolFreeEx` | via puntatore: `XmlStartParser` |
| `8024bc04` | `XmlFreeParser` | 252 | Dati: `parsers`, `txXmlParserMutex` | `PoolFreeEx`, `_tx_mutex_put` | `AppDpsPrint`, `AppDpsGetPrinterCapability`, `AppDpsAbort`, `AppDpsContinue`, `AppDpsGetDeviceStatus` +7 |

## Tra Independent/Xml/Xml.c e Ip/CA\_Calibration/CA\_apifunc.cc

132 funzioni, da `8024bd00` a `80253e04`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8024bd00` | `XmlStartParser` | 372 | Testi: `%s at line %d`. Dati: `txXmlParserMutex`, `parsers`, `iParserIndex` | `_tx_mutex_get`, `XML_ParserCreate`, `XML_SetElementHandler`, `XML_SetCharacterDataHandler`, `XML_SetUserData` +6 | `AppDpsPrint`, `AppDpsGetPrinterCapability`, `AppDpsAbort`, `AppDpsContinue`, `AppDpsGetDeviceStatus` +7 |
| `8024be74` | `StringTrim` | 224 |  | `strlen` | `XmlGetContentByMarkup`, `XmlGetIndexByMarkup`, `StringGetTokenCount`, `StringGetToken`, `DpsResponderTransaction` +1 |
| `8024bf54` | `XmlGetContentByMarkup` | 256 | Dati: `parsers` | `StringTrim`, `strcmp` | `AppDpsPrint`, `AppDpsGetPrinterCapability`, `AppDpsAbort`, `AppDpsContinue`, `AppDpsGetDeviceStatus` +5 |
| `8024c054` | `XmlGetIndexByMarkup` | 244 | Dati: `parsers` | `StringTrim`, `strcmp` | `DpsInitiatorTransaction`, `DpsResponderTransaction` |
| `8024c148` | `XmlGetElementByIndex` | 92 | Dati: `parsers` | — | `DpsResponderTransaction` |
| `8024c1a4` | `XmlPrintAll` | 204 | Testi: `%s - %s`. Dati: `parsers` | `Printf_B` | — |
| `8024c270` | `StringGetTokenCount` | 184 |  | `StringTrim`, `strlen` | `AppDpsGetPrinterCapability` |
| `8024c328` | `StringGetToken` | 292 |  | `StringTrim`, `strlen`, `memcpy` | `AppDpsGetPrinterCapability` |
| `8024c44c` | `StringFromInt` | 148 |  | `strcat`, `sprintf` | `DpsRespondGetFileID`, `DpsJobConfigString`, `DpsInitiateStartJob` |
| `8024c4e0` | `isNever` | 8 | Restituisce sempre 0 | — | in tabella: `ascii_encoding`, `internal_utf8_encoding` |
| `8024c4e8` | `utf8_isName2` | 92 | Dati: `namePages`, `namingBitmap` | — | in tabella: `internal_utf8_encoding`, `utf8_encoding` |
| `8024c544` | `utf8_isName3` | 108 | Dati: `namePages`, `namingBitmap` | — | in tabella: `internal_utf8_encoding`, `utf8_encoding` |
| `8024c5b0` | `utf8_isNmstrt2` | 92 | Dati: `nmstrtPages`, `namingBitmap` | — | in tabella: `internal_utf8_encoding`, `utf8_encoding` |
| `8024c60c` | `utf8_isNmstrt3` | 108 | Dati: `nmstrtPages`, `namingBitmap` | — | in tabella: `internal_utf8_encoding`, `utf8_encoding` |
| `8024c678` | `utf8_isInvalid3` | 92 |  | — | in tabella: `internal_utf8_encoding`, `utf8_encoding` |
| `8024c6d4` | `utf8_isInvalid4` | 48 |  | — | in tabella: `internal_utf8_encoding`, `utf8_encoding` |
| `8024c704` | `sb_byteType` | 16 |  | — | in tabella: `ascii_encoding`, `internal_utf8_encoding` |
| `8024c714` | `sb_byteToAscii` | 8 |  | — | in tabella: `ascii_encoding`, `internal_utf8_encoding` |
| `8024c71c` | `sb_charMatches` | 16 |  | — | in tabella: `ascii_encoding`, `internal_utf8_encoding` |
| `8024c72c` | `normal_scanComment` | 452 | Dati: `internal_utf8_encoding` | — | `normal_contentTok`, `normal_prologTok` |
| `8024c8f0` | `normal_checkPiTarget` | 292 | Chiama tramite puntatore | — | `normal_scanPi` |
| `8024ca14` | `normal_scanPi` | 976 | Dati: `internal_utf8_encoding` | `normal_checkPiTarget` | `normal_contentTok`, `normal_prologTok` |
| `8024cde4` | `normal_cdataSectionTok` | 840 | Dati: `internal_utf8_encoding` | — | in tabella: `ascii_encoding`, `big2_encoding` |
| `8024d12c` | `normal_scanRef` | 912 | Dati: `internal_utf8_encoding` | — | `normal_contentTok`, `normal_attributeValueTok`, `normal_entityValueTok` |
| `8024d4bc` | `normal_contentTok` | 3664 | Dati: `CDATA_LSQB.0` | `normal_scanRef`, `normal_scanComment`, `normal_scanPi` | in tabella: `ascii_encoding`, `big2_encoding` |
| `8024e30c` | `normal_scanPercent` | 592 | Dati: `CDATA_LSQB.0` | — | `normal_prologTok`, `normal_entityValueTok` |
| `8024e55c` | `normal_scanLit` | 436 | Dati: `CDATA_LSQB.0` | — | `normal_prologTok` |
| `8024e710` | `normal_prologTok` | 2400 | Dati: `CDATA_LSQB.0` | `normal_scanLit`, `normal_scanPercent`, `normal_scanPi`, `normal_scanComment` | in tabella: `ascii_encoding`, `big2_encoding` |
| `8024f070` | `normal_attributeValueTok` | 436 | Dati: `CDATA_LSQB.0` | `normal_scanRef` | in tabella: `ascii_encoding`, `big2_encoding` |
| `8024f224` | `normal_entityValueTok` | 456 | Dati: `CDATA_LSQB.0` | `normal_scanPercent`, `normal_scanRef` | in tabella: `ascii_encoding`, `big2_encoding` |
| `8024f3ec` | `normal_isPublicId` | 336 | Chiama tramite puntatore | — | in tabella: `ascii_encoding`, `big2_encoding` |
| `8024f53c` | `normal_getAtts` | 880 | Dati: `CDATA_LSQB.0` | — | in tabella: `ascii_encoding`, `big2_encoding` |
| `8024f8ac` | `checkCharRefNumber` | 116 | Dati: `latin1_encoding` | — | `normal_charRefNumber`, `unknown_isInvalid`, `XmlInitUnknownEncoding` |
| `8024f920` | `normal_charRefNumber` | 416 | Dati: `CDATA_LSQB.0` | `checkCharRefNumber` | in tabella: `ascii_encoding`, `big2_encoding` |
| `8024fac0` | `normal_predefinedEntityName` | 520 | Chiama tramite puntatore | — | in tabella: `ascii_encoding`, `big2_encoding` |
| `8024fcc8` | `normal_sameName` | 416 | Dati: `CDATA_LSQB.0` | — | in tabella: `ascii_encoding`, `big2_encoding` |
| `8024fe68` | `normal_nameMatchesAscii` | 172 | Chiama tramite puntatore | — | in tabella: `ascii_encoding`, `big2_encoding` |
| `8024ff14` | `normal_nameLength` | 152 | Dati: `CDATA_LSQB.0` | — | in tabella: `ascii_encoding`, `big2_encoding` |
| `8024ffac` | `normal_skipS` | 128 | Chiama tramite puntatore | — | in tabella: `ascii_encoding`, `big2_encoding` |
| `8025002c` | `normal_updatePosition` | 336 | Dati: `CDATA_LSQB.0` | — | `initUpdatePosition` |
| `8025017c` | `utf8_toUtf8` | 128 |  | — | in tabella: `internal_utf8_encoding`, `utf8_encoding` |
| `802501fc` | `utf8_toUtf16` | 368 |  | — | in tabella: `internal_utf8_encoding`, `utf8_encoding` |
| `8025036c` | `latin1_toUtf8` | 148 |  | — | in tabella: `latin1_encoding` |
| `80250400` | `latin1_toUtf16` | 72 |  | — | in tabella: `ascii_encoding`, `latin1_encoding` |
| `80250448` | `ascii_toUtf8` | 76 |  | — | in tabella: `ascii_encoding` |
| `80250494` | `unicode_byte_type` | 92 | Dati: `CDATA_LSQB.0` | — | `little2_byteType`, `big2_byteType` |
| `802504f0` | `little2_toUtf8` | 396 |  | — | in tabella: `internal_little2_encoding`, `little2_encoding` |
| `8025067c` | `little2_toUtf16` | 128 |  | — | in tabella: `internal_little2_encoding`, `little2_encoding` |
| `802506fc` | `big2_toUtf8` | 396 |  | — | in tabella: `big2_encoding`, `internal_big2_encoding` |
| `80250888` | `big2_toUtf16` | 128 |  | — | in tabella: `big2_encoding`, `internal_big2_encoding` |
| `80250908` | `little2_byteType` | 40 |  | `unicode_byte_type` | in tabella: `internal_little2_encoding`, `little2_encoding` |
| `80250930` | `little2_byteToAscii` | 24 |  | — | in tabella: `internal_little2_encoding`, `little2_encoding` |
| `80250948` | `little2_charMatches` | 36 |  | — | in tabella: `internal_little2_encoding`, `little2_encoding` |
| `8025096c` | `little2_isNameMin` | 76 | Dati: `namePages`, `namingBitmap` | — | in tabella: `internal_little2_encoding`, `little2_encoding` |
| `802509b8` | `little2_isNmstrtMin` | 76 | Dati: `nmstrtPages`, `namingBitmap` | — | in tabella: `internal_little2_encoding`, `little2_encoding` |
| `80250a04` | `big2_byteType` | 40 |  | `unicode_byte_type` | in tabella: `big2_encoding`, `internal_big2_encoding` |
| `80250a2c` | `big2_byteToAscii` | 24 |  | — | in tabella: `big2_encoding`, `internal_big2_encoding` |
| `80250a44` | `big2_charMatches` | 36 |  | — | in tabella: `big2_encoding`, `internal_big2_encoding` |
| `80250a68` | `big2_isNameMin` | 76 | Dati: `namePages`, `namingBitmap` | — | in tabella: `big2_encoding`, `internal_big2_encoding` |
| `80250ab4` | `big2_isNmstrtMin` | 76 | Dati: `nmstrtPages`, `namingBitmap` | — | in tabella: `big2_encoding`, `internal_big2_encoding` |
| `80250b00` | `streqci` | 88 |  | — | `getEncodingIndex`, `findEncoding` |
| `80250b58` | `initUpdatePosition` | 12 | Breve; unica chiamata a `normal_updatePosition`. Dati: `utf8_encoding` | `normal_updatePosition` | via puntatore: `XmlInitEncoding` |
| `80250b64` | `toAscii` | 84 | Chiama tramite puntatore | — | `parsePseudoAttribute`, `XmlParseXmlDecl` |
| `80250bb8` | `isSpace` | 56 |  | — | `parsePseudoAttribute`, `XmlParseXmlDecl` |
| `80250bf0` | `parsePseudoAttribute` | 652 |  | `toAscii`, `isSpace` | `XmlParseXmlDecl` |
| `80250e7c` | `XmlUtf8Encode` | 240 |  | — | `appendAttributeValue`, `doContent`, `prologProcessor`, `unknown_toUtf8`, `XmlInitUnknownEncoding` |
| `80250f6c` | `XmlUtf16Encode` | 100 |  | — | — |
| `80250fd0` | `XmlSizeOfUnknownEncoding` | 8 | Restituisce sempre 1928 | — | `handleUnknownEncoding` |
| `80250fd8` | `unknown_isName` | 124 | Dati: `namePages`, `namingBitmap` | — | via puntatore: `XmlInitUnknownEncoding` |
| `80251054` | `unknown_isNmstrt` | 124 | Dati: `nmstrtPages`, `namingBitmap` | — | via puntatore: `XmlInitUnknownEncoding` |
| `802510d0` | `unknown_isInvalid` | 92 | Chiama tramite puntatore | `checkCharRefNumber` | via puntatore: `XmlInitUnknownEncoding` |
| `8025112c` | `unknown_toUtf8` | 256 | Chiama tramite puntatore | `XmlUtf8Encode` | via puntatore: `XmlInitUnknownEncoding` |
| `8025122c` | `unknown_toUtf16` | 236 | Chiama tramite puntatore | — | via puntatore: `XmlInitUnknownEncoding` |
| `80251318` | `XmlInitUnknownEncoding` | 772 | Dati: `latin1_encoding`, `latin1_toUtf8`, `nmstrtPages` +2 | `checkCharRefNumber`, `XmlUtf8Encode` | `handleUnknownEncoding` |
| `8025161c` | `getEncodingIndex` | 136 | Dati: `encodingNames.1` | `streqci` | `XmlInitEncoding`, `findEncoding` |
| `802516a4` | `initScan` | 648 | Chiama tramite puntatore | — | `initScanProlog`, `initScanContent` |
| `8025192c` | `XmlGetUtf8InternalEncoding` | 12 | Dati: `internal_utf8_encoding` | — | `XML_ParserCreate`, `XML_ParserCreateNS` |
| `80251938` | `XmlGetUtf16InternalEncoding` | 44 | Dati: `internal_little2_encoding`, `internal_big2_encoding` | — | — |
| `80251964` | `initScanProlog` | 60 | Dati: `encodings` | `initScan` | via puntatore: `XmlInitEncoding` |
| `802519a0` | `initScanContent` | 60 | Dati: `encodings` | `initScan` | via puntatore: `XmlInitEncoding` |
| `802519dc` | `XmlInitEncoding` | 124 |  | `getEncodingIndex` | `initializeEncoding`, `XML_ParserCreate`, `XML_ParserCreateNS` |
| `80251a58` | `findEncoding` | 220 | Dati: `KW_UTF_16`, `encodings` | `streqci`, `getEncodingIndex` | `XmlParseXmlDecl` |
| `80251b34` | `XmlParseXmlDecl` | 812 | Dati: `KW_version`, `KW_encoding`, `KW_standalone` +2 | `parsePseudoAttribute`, `toAscii`, `isSpace`, `findEncoding` | `processXmlDecl` |
| `80251e60` | `common` | 20 |  | — | `prolog0`, `prolog1`, `prolog2`, `doctype0`, `doctype1` +39 |
| `80251e74` | `prolog0` | 264 | Dati: `KW_NDATA`, `KW_DOCTYPE` | `common` | via puntatore: `XmlPrologStateInit` |
| `80251f7c` | `prolog1` | 224 | Dati: `KW_NDATA`, `KW_DOCTYPE` | `common` | via puntatore: `prolog0` |
| `8025205c` | `prolog2` | 92 |  | `common` | via puntatore: `doctype1`, `doctype4`, `doctype5` |
| `802520b8` | `doctype0` | 72 |  | `common` | via puntatore: `prolog0`, `prolog1` |
| `80252100` | `doctype1` | 352 | Dati: `KW_SYSTEM`, `KW_PUBLIC` | `common` | via puntatore: `doctype0` |
| `80252260` | `doctype2` | 52 |  | `common` | via puntatore: `doctype1` |
| `80252294` | `doctype3` | 52 |  | `common` | via puntatore: `doctype1`, `doctype2` |
| `802522c8` | `doctype4` | 96 |  | `common` | via puntatore: `doctype3` |
| `80252328` | `doctype5` | 52 |  | `common` | via puntatore: `internalSubset` |
| `8025235c` | `internalSubset` | 472 | Dati: `KW_NDATA`, `KW_ENTITY`, `KW_ATTLIST` +4 | `common` | via puntatore: `doctype1`, `doctype4`, `entity5` +3 |
| `80252534` | `entity0` | 96 |  | `common` | via puntatore: `internalSubset` |
| `80252594` | `entity1` | 52 |  | `common` | via puntatore: `entity0` |
| `802525c8` | `entity2` | 324 | Dati: `KW_SYSTEM`, `KW_PUBLIC` | `common` | via puntatore: `entity0` |
| `8025270c` | `entity3` | 52 |  | `common` | via puntatore: `entity2` |
| `80252740` | `entity4` | 52 |  | `common` | via puntatore: `entity2`, `entity3` |
| `80252774` | `entity5` | 192 | Dati: `KW_NDATA` | `common` | via puntatore: `entity4` |
| `80252834` | `entity6` | 52 |  | `common` | via puntatore: `entity5` |
| `80252868` | `entity7` | 324 | Dati: `KW_SYSTEM`, `KW_PUBLIC` | `common` | via puntatore: `entity1` |
| `802529ac` | `entity8` | 52 |  | `common` | via puntatore: `entity7` |
| `802529e0` | `entity9` | 52 |  | `common` | via puntatore: `entity7`, `entity8` |
| `80252a14` | `notation0` | 52 |  | `common` | via puntatore: `internalSubset` |
| `80252a48` | `notation1` | 244 | Dati: `KW_SYSTEM`, `KW_PUBLIC` | `common` | via puntatore: `notation0` |
| `80252b3c` | `notation2` | 52 |  | `common` | via puntatore: `notation1` |
| `80252b70` | `notation3` | 52 |  | `common` | via puntatore: `notation1` |
| `80252ba4` | `notation4` | 96 |  | `common` | via puntatore: `notation2` |
| `80252c04` | `attlist0` | 72 |  | `common` | via puntatore: `internalSubset` |
| `80252c4c` | `attlist1` | 108 |  | `common` | via puntatore: `attlist0`, `attlist8`, `attlist9` |
| `80252cb8` | `attlist2` | 384 | Dati: `types.0`, `KW_NOTATION` | `common` | via puntatore: `attlist1` |
| `80252e38` | `attlist3` | 72 |  | `common` | via puntatore: `attlist2`, `attlist4` |
| `80252e80` | `attlist4` | 84 |  | `common` | via puntatore: `attlist3` |
| `80252ed4` | `attlist5` | 48 |  | `common` | via puntatore: `attlist2` |
| `80252f04` | `attlist6` | 52 |  | `common` | via puntatore: `attlist5`, `attlist7` |
| `80252f38` | `attlist7` | 84 |  | `common` | via puntatore: `attlist6` |
| `80252f8c` | `attlist8` | 324 | Dati: `KW_IMPLIED`, `KW_REQUIRED`, `KW_FIXED` | `common` | via puntatore: `attlist2`, `attlist4`, `attlist7` |
| `802530d0` | `attlist9` | 52 |  | `common` | via puntatore: `attlist8` |
| `80253104` | `element0` | 72 |  | `common` | via puntatore: `internalSubset` |
| `8025314c` | `element1` | 284 | Dati: `KW_EMPTY`, `KW_ANY` | `common` | via puntatore: `element0` |
| `80253268` | `element2` | 272 | Dati: `KW_NDATA`, `KW_PCDATA` | `common` | via puntatore: `element1` |
| `80253378` | `element3` | 108 |  | `common` | via puntatore: `element2` |
| `802533e4` | `element4` | 72 |  | `common` | via puntatore: `element3`, `element5` |
| `8025342c` | `element5` | 96 |  | `common` | via puntatore: `element4` |
| `8025348c` | `element6` | 172 | Dati: `KW_NDATA` | `common` | via puntatore: `element2`, `element7` |
| `80253538` | `element7` | 268 | Dati: `KW_NDATA` | `common` | via puntatore: `element2`, `element6` |
| `80253644` | `declClose` | 48 |  | `common` | via puntatore: `entity2`, `entity6`, `entity7` +7 |
| `80253674` | `error` | 8 | Restituisce sempre 0 | — | via puntatore: `common`, `prolog0`, `prolog1` +1 |
| `8025367c` | `XmlPrologStateInit` | 16 |  | — | `XML_ParserCreate` |
| `80253744` | `CA_findpeak(double**, int, int, int, int, double*, double*, double*)` | 1728 |  | `__gtdf2`, `__floatsidf`, `CA_least_squares_9_6(double (*) [6], do…`, `__muldf3`, `__adddf3` +2 | `CA_analyze_distortion_threadfunc(unsign…` |
| `80253e04` | `CaAnalyzeDistortion` | 60 |  | `CA_analyze_distortion(CA_INPUT_IMAGE*, …` | `StillImageTuneAnalyzeDistortion` |

## Independent/Cpp/gthr-ztx.c

1 funzioni, da `802c55e0` a `802c55e0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802c55e0` | `__gthr_ztx_mutex_init_function` | 72 | Testi: `CppLock`, `__gthr_ztx_mutex_init_function failed` | `_tx_mutex_create`, `OsSysHaltEx` | `init_object_mutex`, `emergency_mutex_init()` |

## Runtime C++: eccezioni

56 funzioni, da `802c5628` a `802c9ce4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802c5628` | `__gthr_ztx_mutex_lock` | 32 | Breve; unica chiamata a `_tx_mutex_get` | `_tx_mutex_get` | `__register_frame_info_bases`, `__register_frame_info_table_bases`, `__deregister_frame_info_bases`, `_Unwind_Find_FDE`, `__cxa_allocate_exception` +1 |
| `802c5648` | `__gthr_ztx_mutex_trylock` | 32 | Breve; unica chiamata a `_tx_mutex_get` | `_tx_mutex_get` | — |
| `802c5668` | `__gthr_ztx_mutex_unlock` | 32 | Breve; unica chiamata a `_tx_mutex_put` | `_tx_mutex_put` | `__register_frame_info_bases`, `__register_frame_info_table_bases`, `__deregister_frame_info_bases`, `_Unwind_Find_FDE`, `__cxa_allocate_exception` +1 |
| `802c5688` | `get_cie` | 16 |  | — | `get_fde_encoding`, `classify_object_over_fdes`, `add_fdes`, `linear_search_fdes` |
| `802c5698` | `next_fde` | 16 |  | — | `classify_object_over_fdes`, `add_fdes`, `linear_search_fdes` |
| `802c56a8` | `last_fde` | 20 |  | — | `classify_object_over_fdes`, `add_fdes`, `linear_search_fdes` |
| `802c56bc` | `size_of_encoded_value` | 136 | Testi: `Independent/Cpp/unwind-pe.h`, `Abort` | `OsSysHaltEx` | `classify_object_over_fdes`, `add_fdes`, `linear_search_fdes` |
| `802c5744` | `read_uleb128` | 52 |  | — | `read_encoded_value_with_base`, `get_cie_encoding` |
| `802c5778` | `read_sleb128` | 84 |  | — | `read_encoded_value_with_base`, `get_cie_encoding` |
| `802c57cc` | `read_encoded_value_with_base` | 420 | Testi: `Abort`, `Independent/Cpp/unwind-pe.h` | `OsSysHaltEx`, `read_sleb128`, `read_uleb128` | `get_cie_encoding`, `fde_single_encoding_compare`, `fde_mixed_encoding_compare`, `classify_object_over_fdes`, `add_fdes` +4 |
| `802c5970` | `init_object_mutex` | 12 | Breve; unica chiamata a `__gthr_ztx_mutex_init_function`. Dati: `object_mutex` | `__gthr_ztx_mutex_init_function` | via puntatore: `init_object_mutex_once` |
| `802c597c` | `init_object_mutex_once` | 20 | Breve; unica chiamata a `__gthr_ztx_once`. Dati: `once.0` | `__gthr_ztx_once` | `__register_frame_info_bases`, `__register_frame_info_table_bases`, `__deregister_frame_info_bases`, `_Unwind_Find_FDE` |
| `802c5990` | `__register_frame_info_bases` | 148 | Dati: `object_mutex`, `unseen_objects` | `init_object_mutex_once`, `__gthr_ztx_mutex_lock`, `__gthr_ztx_mutex_unlock` | `__register_frame_info` |
| `802c5a24` | `__register_frame_info` | 12 | Breve; unica chiamata a `__register_frame_info_bases` | `__register_frame_info_bases` | `__register_frame` |
| `802c66c8` | `classify_object_over_fdes` | 368 |  | `last_fde`, `next_fde`, `get_cie`, `get_cie_encoding`, `base_from_object` +2 | `init_object` |
| `802c6838` | `add_fdes` | 352 |  | `base_from_object`, `last_fde`, `next_fde`, `get_cie`, `get_cie_encoding` +3 | `init_object` |
| `802c6998` | `init_object` | 344 |  | `classify_object_over_fdes`, `start_fde_sort`, `add_fdes`, `end_fde_sort` | `search_object` |
| `802c6af0` | `linear_search_fdes` | 428 |  | `base_from_object`, `last_fde`, `next_fde`, `get_cie`, `get_cie_encoding` +2 | `search_object` |
| `802c6c9c` | `binary_search_unencoded_fdes` | 108 |  | — | `search_object` |
| `802c6d08` | `binary_search_single_encoding_fdes` | 308 |  | `base_from_object`, `read_encoded_value_with_base` | `search_object` |
| `802c6e3c` | `binary_search_mixed_encoding_fdes` | 296 |  | `get_fde_encoding`, `base_from_object`, `read_encoded_value_with_base` | `search_object` |
| `802c6f64` | `search_object` | 304 |  | `linear_search_fdes`, `binary_search_unencoded_fdes`, `init_object`, `binary_search_mixed_encoding_fdes`, `binary_search_single_encoding_fdes` | `_Unwind_Find_FDE` |
| `802c7094` | `_Unwind_Find_FDE` | 424 | Dati: `object_mutex`, `seen_objects`, `unseen_objects` +1 | `init_object_mutex_once`, `__gthr_ztx_mutex_lock`, `search_object`, `__gthr_ztx_mutex_unlock`, `base_from_object` +2 | `_Unwind_FindEnclosingFunction`, `uw_frame_state_for` |
| `802c723c` | `get_cie` | 16 |  | — | `uw_frame_state_for` |
| `802c724c` | `next_fde` | 16 |  | — | `uw_frame_state_for` |
| `802c725c` | `size_of_encoded_value` | 136 | Testi: `Independent/Cpp/unwind-pe.h`, `Abort` | `OsSysHaltEx` | `uw_frame_state_for` |
| `802c72e4` | `_Unwind_GetTextRelBase` | 8 |  | — | `base_of_encoded_value`, `base_of_encoded_value(unsigned char, _U…` |
| `802c72ec` | `_Unwind_GetDataRelBase` | 8 |  | — | `base_of_encoded_value`, `base_of_encoded_value(unsigned char, _U…` |
| `802c72f4` | `_Unwind_GetRegionStart` | 8 |  | — | `base_of_encoded_value`, `base_of_encoded_value(unsigned char, _U…`, `parse_lsda_header(_Unwind_Context*, uns…` |
| `802c72fc` | `base_of_encoded_value` | 172 | Testi: `Abort`, `Independent/Cpp/unwind-pe.h` | `OsSysHaltEx`, `_Unwind_GetTextRelBase`, `_Unwind_GetDataRelBase`, `_Unwind_GetRegionStart` | `read_encoded_value` |
| `802c73a8` | `read_uleb128` | 52 |  | — | `read_encoded_value_with_base`, `extract_cie_info`, `execute_stack_op`, `execute_cfa_program`, `uw_frame_state_for` +1 |
| `802c73dc` | `read_sleb128` | 84 |  | — | `read_encoded_value_with_base`, `extract_cie_info`, `execute_stack_op`, `execute_cfa_program` |
| `802c7430` | `read_encoded_value_with_base` | 420 | Testi: `Abort`, `Independent/Cpp/unwind-pe.h` | `OsSysHaltEx`, `read_sleb128`, `read_uleb128` | `read_encoded_value` |
| `802c75d4` | `read_encoded_value` | 84 |  | `base_of_encoded_value`, `read_encoded_value_with_base` | `extract_cie_info`, `execute_cfa_program`, `uw_frame_state_for` |
| `802c7628` | `read_pointer` | 12 |  | — | `extract_cie_info`, `execute_stack_op` |
| `802c7634` | `read_1u` | 8 |  | — | `execute_stack_op`, `execute_cfa_program` |
| `802c763c` | `read_1s` | 8 |  | — | `execute_stack_op` |
| `802c7644` | `read_2u` | 20 |  | — | `execute_stack_op`, `execute_cfa_program` |
| `802c7658` | `read_2s` | 24 |  | — | `execute_stack_op` |
| `802c7670` | `read_4u` | 12 |  | — | `execute_stack_op`, `execute_cfa_program` |
| `802c767c` | `read_4s` | 12 |  | — | `execute_stack_op` |
| `802c7688` | `read_8u` | 16 |  | — | `execute_stack_op` |
| `802c7698` | `read_8s` | 16 |  | — | `execute_stack_op` |
| `802c8f7c` | `uw_install_context_1` | 256 | Dati: `dwarf_reg_size_table` | `_Unwind_GetGRPtr`, `memcpy`, `_Unwind_SetSpColumn`, `_Unwind_GetPtr` | `_Unwind_RaiseException`, `_Unwind_ForcedUnwind`, `_Unwind_Resume`, `_Unwind_Resume_or_Rethrow` |
| `802c907c` | `uw_identify_context` | 8 | Breve; unica chiamata a `_Unwind_GetIP` | `_Unwind_GetIP` | `_Unwind_RaiseException_Phase2`, `_Unwind_RaiseException` |
| `802c98a8` | `_Unwind_DeleteException` | 32 | Chiama tramite puntatore | — | `__cxa_end_catch`, `get_globals_dtor(void*)` |
| `802c98c8` | `_Unwind_Backtrace` | 268 | Chiama tramite puntatore | `uw_init_context_1`, `uw_update_context`, `uw_frame_state_for` | — |
| `802c99d4` | `__cxxabiv1::__get_exception_header_from_obj(void*)` | 8 |  | — | `__cxa_throw` |
| `802c99dc` | `__cxxabiv1::__get_exception_header_from_ue(_Unwind_Exception*)` | 8 |  | — | `__gxx_exception_cleanup(_Unwind_Reason_…` |
| `802c99e4` | `__gxx_exception_cleanup(_Unwind_Reason_Code, _Unwind_Exception*)` | 104 | Chiama tramite puntatore | `__cxxabiv1::__get_exception_header_from…`, `__cxa_free_exception`, `__cxxabiv1::__terminate(void (*)())` | via puntatore: `__cxa_throw` |
| `802c9a4c` | `__cxa_throw` | 148 | Dati: `_ZN10__cxxabiv120__unexpected_handlerE`, `_ZN10__cxxabiv119__terminate_handlerE`, `_Z23__gxx_exception_cleanup19_Unwind_Reason_CodeP17_Unwind_Exception` | `__cxxabiv1::__get_exception_header_from…`, `__cxa_get_globals`, `_Unwind_RaiseException`, `__cxa_begin_catch`, `std::terminate()` | `__cxa_call_unexpected` |
| `802c9ae0` | `__cxa_rethrow` | 116 |  | `__cxa_get_globals`, `_Unwind_Resume_or_Rethrow`, `__cxa_begin_catch`, `std::terminate()` | `__gnu_cxx::__verbose_terminate_handler()`, `__cxa_call_unexpected` |
| `802c9b54` | `__cxxabiv1::__get_exception_header_from_ue(_Unwind_Exception*)` | 8 |  | — | `__cxa_begin_catch` |
| `802c9b5c` | `__cxa_begin_catch` | 200 |  | `__cxa_get_globals`, `__cxxabiv1::__get_exception_header_from…`, `std::terminate()`, `_Unwind_Resume`, `__cxa_call_unexpected` | `__cxa_throw`, `__cxa_rethrow`, `__gnu_cxx::__verbose_terminate_handler()`, `__gxx_personality_v0`, `__cxa_call_unexpected` +1 |
| `802c9c24` | `__cxa_end_catch` | 192 |  | `__cxa_get_globals_fast`, `_Unwind_DeleteException`, `std::terminate()` | `__gnu_cxx::__verbose_terminate_handler()`, `__gxx_personality_v0`, `__cxa_call_unexpected::end_catch_protec…`, `__cxa_call_unexpected`, `__cxxabiv1::__terminate(void (*)())` |
| `802c9ce4` | `std::uncaught_exception()` | 36 | Breve; unica chiamata a `__cxa_get_globals` | `__cxa_get_globals` | — |

## Independent/Cpp/unwind-dw2-fde.c

20 funzioni, da `802c5a30` a `802c657c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802c5a30` | `__register_frame` | 96 |  | `PoolAllocEx`, `__register_frame_info` | — |
| `802c5a90` | `__register_frame_info_table_bases` | 116 | Dati: `object_mutex`, `unseen_objects` | `init_object_mutex_once`, `__gthr_ztx_mutex_lock`, `__gthr_ztx_mutex_unlock` | `__register_frame_info_table` |
| `802c5b04` | `__register_frame_info_table` | 12 | Breve; unica chiamata a `__register_frame_info_table_bases` | `__register_frame_info_table_bases` | `__register_frame_table` |
| `802c5b10` | `__register_frame_table` | 72 |  | `PoolAllocEx`, `__register_frame_info_table` | — |
| `802c5b58` | `__deregister_frame_info_bases` | 388 | Testi: `Frame deregistration failure`. Dati: `object_mutex`, `unseen_objects`, `seen_objects` | `init_object_mutex_once`, `__gthr_ztx_mutex_lock`, `__gthr_ztx_mutex_unlock`, `OsSysHaltEx`, `PoolFreeEx` | `__deregister_frame_info` |
| `802c5cdc` | `__deregister_frame_info` | 8 | Breve; unica chiamata a `__deregister_frame_info_bases` | `__deregister_frame_info_bases` | `__deregister_frame` |
| `802c5ce4` | `__deregister_frame` | 68 |  | `__deregister_frame_info`, `PoolFreeEx` | — |
| `802c5d28` | `base_from_object` | 160 |  | `OsSysHaltEx` | `fde_single_encoding_compare`, `fde_mixed_encoding_compare`, `classify_object_over_fdes`, `add_fdes`, `linear_search_fdes` +3 |
| `802c5dc8` | `get_cie_encoding` | 252 |  | `strlen`, `read_uleb128`, `read_sleb128`, `read_encoded_value_with_base` | `get_fde_encoding`, `classify_object_over_fdes`, `add_fdes`, `linear_search_fdes` |
| `802c5ec4` | `get_fde_encoding` | 32 |  | `get_cie`, `get_cie_encoding` | `fde_mixed_encoding_compare`, `binary_search_mixed_encoding_fdes`, `_Unwind_Find_FDE` |
| `802c5ee4` | `fde_unencoded_compare` | 40 |  | — | via puntatore: `end_fde_sort` |
| `802c5f0c` | `fde_single_encoding_compare` | 168 |  | `base_from_object`, `read_encoded_value_with_base` | via puntatore: `end_fde_sort` |
| `802c5fb4` | `fde_mixed_encoding_compare` | 188 |  | `get_fde_encoding`, `base_from_object`, `read_encoded_value_with_base` | via puntatore: `end_fde_sort` |
| `802c6070` | `start_fde_sort` | 172 |  | `PoolAllocEx` | `init_object` |
| `802c611c` | `fde_insert` | 44 |  | — | `add_fdes` |
| `802c6148` | `fde_split` | 348 | Dati: `marker.1` | — | `end_fde_sort` |
| `802c62a4` | `frame_downheap` | 288 | Chiama tramite puntatore | — | `frame_heapsort` |
| `802c63c4` | `frame_heapsort` | 188 |  | `frame_downheap` | `end_fde_sort` |
| `802c6480` | `fde_merge` | 252 | Chiama tramite puntatore | — | `end_fde_sort` |
| `802c657c` | `end_fde_sort` | 332 | Testi: `end_fde_sort`, `erratic fde sort` | `OsSysHaltEx`, `fde_split`, `frame_heapsort`, `fde_merge`, `PoolFreeEx` | `init_object` |

## Independent/Cpp/unwind-dw2.c

20 funzioni, da `802c76a8` a `802c8e84`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802c76a8` | `_Unwind_GetGR` | 180 | Testi: `_Unwind_GetGR`. Dati: `dwarf_reg_size_table` | `OsSysHaltEx` | `_Unwind_GetPtr`, `execute_stack_op` |
| `802c775c` | `_Unwind_GetPtr` | 8 | Breve; unica chiamata a `_Unwind_GetGR` | `_Unwind_GetGR` | `uw_update_context_1`, `uw_update_context`, `uw_install_context_1` |
| `802c7764` | `_Unwind_GetCFA` | 8 |  | — | — |
| `802c776c` | `_Unwind_SetGR` | 184 | Testi: `_Unwind_SetGR`. Dati: `dwarf_reg_size_table` | `OsSysHaltEx` | `__gxx_personality_v0` |
| `802c7824` | `_Unwind_GetGRPtr` | 16 |  | — | `uw_update_context_1`, `uw_install_context_1` |
| `802c7834` | `_Unwind_SetGRPtr` | 16 |  | — | `_Unwind_SetSpColumn`, `uw_update_context_1` |
| `802c7844` | `_Unwind_GetIP` | 8 |  | — | `uw_identify_context`, `__gxx_personality_v0` |
| `802c784c` | `_Unwind_SetIP` | 8 |  | — | `__gxx_personality_v0` |
| `802c7854` | `_Unwind_GetLanguageSpecificData` | 8 |  | — | `__gxx_personality_v0` |
| `802c785c` | `_Unwind_FindEnclosingFunction` | 44 | Breve; unica chiamata a `_Unwind_Find_FDE` | `_Unwind_Find_FDE` | — |
| `802c7888` | `extract_cie_info` | 464 |  | `strlen`, `read_uleb128`, `read_sleb128`, `read_encoded_value`, `read_pointer` | `uw_frame_state_for` |
| `802c7a58` | `execute_stack_op` | 2004 | Testi: `execute_stack_op`, `invalid distances set` | `read_2s`, `OsSysHaltEx`, `read_4s`, `read_8u`, `read_8s` +8 | `uw_update_context_1` |
| `802c822c` | `execute_cfa_program` | 1312 | Testi: `execute_cfa_program` | `OsSysHaltEx`, `read_uleb128`, `read_4u`, `read_2u`, `read_1u` +2 | `uw_frame_state_for` |
| `802c874c` | `uw_frame_state_for` | 360 |  | `memset`, `_Unwind_Find_FDE`, `get_cie`, `extract_cie_info`, `next_fde` +4 | `__frame_state_for`, `uw_init_context_1`, `_Unwind_RaiseException_Phase2`, `_Unwind_RaiseException`, `_Unwind_ForcedUnwind_Phase2` +1 |
| `802c88b4` | `__frame_state_for` | 264 |  | `memset`, `uw_frame_state_for` | — |
| `802c89bc` | `_Unwind_SetSpColumn` | 140 | Testi: `_Unwind_SetSpColumn`. Dati: `dwarf_reg_size_table` | `OsSysHaltEx`, `_Unwind_SetGRPtr` | `uw_update_context_1`, `uw_init_context_1`, `uw_install_context_1` |
| `802c8a48` | `uw_update_context_1` | 484 | Testi: `uw_update_context_1` | `_Unwind_GetGRPtr`, `_Unwind_SetGRPtr`, `OsSysHaltEx`, `read_uleb128`, `execute_stack_op` +2 | `uw_update_context`, `uw_init_context_1` |
| `802c8c2c` | `uw_update_context` | 72 |  | `uw_update_context_1`, `_Unwind_GetPtr` | `_Unwind_RaiseException_Phase2`, `_Unwind_RaiseException`, `_Unwind_ForcedUnwind_Phase2`, `_Unwind_Backtrace` |
| `802c8c74` | `init_dwarf_reg_size_table` | 528 | Dati: `dwarf_reg_size_table` | — | `uw_init_context_1` |
| `802c8e84` | `uw_init_context_1` | 248 | Testi: `uw_init_context_1`. Dati: `once_regsizes.1`, `dwarf_reg_size_table` | `memset`, `uw_frame_state_for`, `__gthr_ztx_once`, `init_dwarf_reg_size_table`, `_Unwind_SetSpColumn` +2 | `_Unwind_RaiseException`, `_Unwind_ForcedUnwind`, `_Unwind_Resume`, `_Unwind_Resume_or_Rethrow`, `_Unwind_Backtrace` |

## Independent/Cpp/unwind.c

6 funzioni, da `802c9084` a `802c9750`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802c9084` | `_Unwind_RaiseException_Phase2` | 308 | Testi: `Abort` | `uw_frame_state_for`, `uw_identify_context`, `uw_update_context`, `OsSysHaltEx` | `_Unwind_RaiseException`, `_Unwind_Resume` |
| `802c91b8` | `_Unwind_RaiseException` | 480 | Chiama tramite puntatore | `uw_init_context_1`, `uw_frame_state_for`, `uw_update_context`, `uw_identify_context`, `_Unwind_RaiseException_Phase2` +1 | `_Unwind_Resume_or_Rethrow`, `__cxa_throw` |
| `802c9398` | `_Unwind_ForcedUnwind_Phase2` | 332 | Chiama tramite puntatore | `uw_frame_state_for`, `uw_update_context` | `_Unwind_ForcedUnwind`, `_Unwind_Resume`, `_Unwind_Resume_or_Rethrow` |
| `802c94e4` | `_Unwind_ForcedUnwind` | 332 |  | `uw_init_context_1`, `_Unwind_ForcedUnwind_Phase2`, `uw_install_context_1` | — |
| `802c9630` | `_Unwind_Resume` | 288 | Testi: `Abort` | `uw_init_context_1`, `_Unwind_RaiseException_Phase2`, `OsSysHaltEx`, `uw_install_context_1`, `_Unwind_ForcedUnwind_Phase2` | `__cxa_begin_catch`, `__gnu_cxx::__verbose_terminate_handler()`, `__gxx_personality_v0`, `__cxa_call_unexpected`, `__cxa_get_globals_fast` +20 |
| `802c9750` | `_Unwind_Resume_or_Rethrow` | 344 | Testi: `Abort` | `_Unwind_RaiseException`, `uw_init_context_1`, `_Unwind_ForcedUnwind_Phase2`, `OsSysHaltEx`, `uw_install_context_1` | `__cxa_rethrow` |

## Independent/Cpp/libsupc++/vterminate.cc

1 funzioni, da `802c9d08` a `802c9d08`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802c9d08` | `__gnu_cxx::__verbose_terminate_handler()` | 324 | Testi: `terminate called without an active exception`, `Unhandled exception`, `Independent/Cpp/libsupc++/vterminate.cc` +3. Dati: `_ZZN9__gnu_cxx27__verbose_terminate_handlerEvE11terminating` | `__cxa_current_exception_type`, `Printf_B`, `OsThreadSleepMS`, `OsSysHaltEx`, `std::type_info::name() const` +4 | in tabella: `_ZN10__cxxabiv119__terminate_handlerE` |
