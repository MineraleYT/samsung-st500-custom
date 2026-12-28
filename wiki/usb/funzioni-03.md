# USB, PTP e stampa: funzioni, parte 3 di 4

[Inizio](../README.md) · [USB, PTP e stampa](README.md) · [precedente](funzioni-02.md) · [successiva](funzioni-04.md)

## Tra Zcam/Zagents/Commands/AppDpof.c e Zcam/Zagents/Agents/Ptp/Standard/PtpStandardEvent.c

30 funzioni, da `807f87c0` a `807fa8f8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807f87c0` | `AppDpofGetImgFmt` | 204 | Testi: `jpg`, `tif` | `strncpy`, `strcasecmp`, `AppDpofSetLastError` | `AppDpofAddJob`, `AppDpofAddSrcToJob`, `AppDpofAddJobByName` |
| `807f888c` | `AppDpofAddJob` | 828 | Testi: `JPG`. Dati: `hDpof` | `DpofDbReserveId`, `DpofGetPool`, `DpofJCreateJob`, `AppDpofGetFilePath`, `strcmp` +15 | `OnDpofAddJobRead`, `I43_DPOFAddJob` |
| `807f8bc8` | `AppDpofRemoveJob` | 244 | Dati: `hDpof` | `DpofRemoveJob`, `AppDpofSetLastError`, `DpofJGetJobType`, `DpofJGetJobId`, `DpofDbFreeId` +5 | `OnDpofRemoveJob`, `I43_DPOFRemoveJob` |
| `807f8cbc` | `AppDpofGetFirstJobInFile` | 64 | Dati: `hDpof` | `DpofGetFirstJobDb`, `AppDpofSetLastError` | `AppDpofRemoveImage`, `AppDpofGetImageData`, `AppDpofRemoveImageByName`, `AppDpofGetImageDataByName`, `OnDpofGetFirstJobInFile` +1 |
| `807f8cfc` | `AppDpofGetNextJob` | 52 |  | `DpofJGetNextJob`, `AppDpofSetLastError` | `AppDpofRemoveImage`, `AppDpofGetNextSearchJob`, `AppDpofGetImageData`, `AppDpofRemoveImageByName`, `AppDpofGetImageDataByName` +2 |
| `807f8d30` | `AppDpofGetPrevJob` | 52 |  | `DpofJGetPrevJob`, `AppDpofSetLastError` | `OnDpofGetPrevJobRead`, `I43_DPOFGetPrevJob` |
| `807f8d64` | `AppDpofSetJobParamInt` | 172 |  | `AppDpofSetLastError`, `DpofJGetJobType`, `DpofJob2FileType`, `DpofSetChangedFile`, `DpofGetPool` +1 | `OnDpofSetJobParamInt`, `I43_DPOFSetJobParamInt` |
| `807f8e10` | `AppDpofGetJobParamInt` | 48 |  | `DpofJGetParam`, `AppDpofSetLastError` | `OnDpofGetJobParamIntRead`, `I43_DPOFGetJobParamInt` |
| `807f8e40` | `AppDpofSetJobParamStr` | 348 | Dati: `hDpof` | `AppDpofSetLastError`, `DpofJGetJobType`, `DpofJob2FileType`, `DpofSetChangedFile`, `DpofJGetParam` +4 | `OnDpofSetJobParamStr`, `I43_DPOFSetJobParamStr` |
| `807f8f9c` | `AppDpofGetJobParamStr` | 252 | Dati: `hDpof` | `DpofJGetParam`, `DpofGetVuq`, `DpofVuqGetParam`, `strcpy`, `AppDpofSetLastError` | `OnDpofGetJobParamStr`, `I43_DPOFGetJobParamStr` |
| `807f9098` | `AppDpofGetFirstSrc` | 52 |  | `DpofJGetFirstSrc`, `AppDpofSetLastError` | `AppDpofRemoveImage`, `AppDpofGetImageData`, `AppDpofRemoveImageByName`, `AppDpofGetImageDataByName`, `OnDpofGetFirstSrcRead` +1 |
| `807f90cc` | `AppDpofGetNextSrc` | 52 |  | `DpofSGetNextSrc`, `AppDpofSetLastError` | `AppDpofRemoveImage`, `AppDpofGetImageData`, `AppDpofRemoveImageByName`, `AppDpofGetImageDataByName`, `OnDpofGetNextSrcRead` +1 |
| `807f9100` | `AppDpofGetPrevSrc` | 52 |  | `DpofSGetPrevSrc`, `AppDpofSetLastError` | `OnDpofGetPrevSrcRead`, `I43_DPOFGetPrevSrc` |
| `807f9134` | `AppDpofAddSrcToJob` | 460 | Testi: `JPG`. Dati: `hDpof` | `AppDpofGetFilePath`, `strcmp`, `AppDpofGetImgFmt`, `DpofGetPool`, `DpofGetLookups` +9 | `OnDpofAddSrcToJobRead`, `I43_DPOFAddSrcToJob` |
| `807f9300` | `AppDpofRemoveSrc` | 184 |  | `DpofJRemoveSrc`, `AppDpofSetLastError`, `DpofGetPool`, `DpofSDestroySrc`, `DpofJGetJobType` +3 | `AppDpofRemoveImage`, `AppDpofRemoveImageByName`, `OnDpofRemoveSrc`, `I43_DPOFRemoveSrc` |
| `807f93b8` | `AppDpofRemoveImage` | 400 | Dati: `hDpof` | `AppDpofGetFilePath`, `AppDpofGetFirstSrc`, `AppDpofGetNextSrc`, `DpofGetLookups`, `DpofSContainsImage` +8 | `OnDpofRemoveImage`, `I43_DPOFRemoveImage` |
| `807f9548` | `AppDpofIsContainsImage` | 96 | Dati: `hDpof` | `AppDpofGetFilePath`, `DpofGetLookups`, `DpofSContainsImage`, `AppDpofSetLastError` | `OnDpofIsContImageRead`, `I43_DPOFIsContImage` |
| `807f95a8` | `AppDpofGetNextSearchJob` | 80 |  | `AppDpofGetNextJob` | `AppDpofGetImageData` |
| `807f95f8` | `AppDpofGetImageData` | 676 | Dati: `uiLastDbNumber.2`, `hPrevSearchResJob.0`, `hPrevSearchResSrc.1` +1 | `AppDpofGetFilePath`, `DpofGetLookups`, `DpofSContainsImage`, `AppDpofGetNextSrc`, `AppDpofGetNextJob` +4 | `OnDpofGetImageData`, `I43_DPOFGetImageData`, `I43_DPOFGetImageDataEx` |
| `807f989c` | `AppDpofSetSrcParam` | 204 | Dati: `hDpof` | `DpofSetChangedFile`, `DpofGetPool`, `DpofGetLookups`, `DpofSSetParam`, `AppDpofSetLastError` | `OnDpofSetSrcParam`, `I43_DPOFSetSrcParam` |
| `807f9968` | `AppDpofGetSrcParam` | 124 | Dati: `hDpof` | `DpofGetPool`, `DpofGetLookups`, `DpofSGetParam`, `AppDpofSetLastError` | `OnDpofGetSrcParam`, `I43_DPOFGetSrcParam` |
| `807f99e4` | `AppDpofGetSrcIdx` | 8 | Restituisce sempre 0 | — | — |
| `807f99ec` | `AppDpofInitFileNames` | 280 | Testi: `\MISC\AUTPRINT.MRK`, `C\AUTPRINT.MRK`, `TPRINT.MRK` +9 | `AgentsGetCaps`, `AppDpofSetLastError` | `AppInitAgents` |
| `807f9b04` | `AppDpofChangeFileName` | 308 | Testi: `\MISC\AUTPLAY0.MRK`, `\MISC\AUTPRINT.MRK`, `\MISC\AUTXFER.MRK`. Dati: `byDpofFileNameChanged` | `AppDpofSetLastError`, `AgentsGetCaps`, `strlen`, `strcpy` | `I43_DPOFChangeFileName` |
| `807f9c38` | `AppDpofGetFilePathByName` | 704 | Testi: `../DCIM/`. Dati: `_ctype` | `strchr`, `strlen`, `strstr`, `memcpy`, `AppDpofSetLastError` +2 | `AppDpofAddJobByName`, `AppDpofRemoveImageByName`, `AppDpofGetImageDataByName` |
| `807f9ef8` | `AppDpofAddJobByName` | 784 | Dati: `hDpof` | `DpofDbReserveId`, `DpofGetPool`, `DpofJCreateJob`, `AppDpofGetFilePathByName`, `ApsGetImageExif` +14 | `I43_DPOFAddJobByName` |
| `807fa208` | `AppDpofRemoveImageByName` | 452 | Dati: `hDpof` | `AppDpofSetLastError`, `AppDpofGetFilePathByName`, `AppDpofGetFirstSrc`, `AppDpofGetNextSrc`, `DpofGetLookups` +8 | `I43_DPOFRemoveImageByName` |
| `807fa3cc` | `AppDpofGetImageDataByName` | 484 | Dati: `hDpof` | `AppDpofSetLastError`, `AppDpofGetFilePathByName`, `AppDpofGetFirstJobInFile`, `AppDpofGetFirstSrc`, `DpofGetLookups` +3 | `I43_DPOFGetImageDataByName` |
| `807fa5b0` | `UsbAgent` | 840 | Testi: `Usb Agent: Disconnect Event`, `Usb Agent: Device Suspend Event`, `Usb Agent: Device Closed Event`. Dati: `bFirst.0`, `bBulkEpThreadAlive`, `pfsMsMedia` | `AppGetUsbPhy`, `UsbRegisterReadSetupTransfers`, `UsbDeviceWaitEvent`, `UsbDeviceGetStatus`, `HostPostMessage` +10 | via puntatore: `WdmMassStorageInit` |
| `807fa8f8` | `WdmMassStorageInit` | 76 | Testi: `UsbAgent` | `OsThreadCreateEx` | `AgentOnSetUsbMode` |

## Zcam/Zagents/Agents/Ptp/Standard/PtpStandardEvent.c

5 funzioni, da `807fa944` a `807faf7c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807fa944` | `PtpSendEvent` | 280 | Testi: `txPtpEventManagerQueue overflowed`. Dati: `bEventManagerStopped`, `bEventManagerOperating`, `bEventSenderOperating` +2 | `PoolAllocEx`, `PoolFreeEx`, `_tx_queue_send`, `OsSysHaltEx` | `DpsPtpSendObject`, `AppPtpSendEvent` |
| `807faa5c` | `PtpEventManager` | 676 | Testi: `PtpEventManager start`, `Event Manager finished`, `PtpEventManager  sending event %X %X` +2. Dati: `bEventManagerOperating`, `txPtpEventManagerQueue`, `bStopEventSending` +2 | `Printf_PTP`, `_tx_queue_receive`, `_tx_queue_info_get`, `_tx_queue_send`, `OsSysHaltEx` +5 | via puntatore: `PtpEventManagerInit` |
| `807fad00` | `PtpEventSender` | 288 | Testi: `PtpEventSender  received event %X %X`, `Event Sender finished`, `Event Sender PtpSendNonDataContainer Failed`. Dati: `bStopEventSending`, `txPtpEventSenderQueue`, `bEventSenderOperating` | `OsThreadSleepMS`, `_tx_queue_receive`, `Printf_PTP`, `PoolFreeEx`, `PtpSendNonDataContainer` | via puntatore: `PtpEventManagerInit` |
| `807fae20` | `PtpEventManagerInit` | 348 | Testi: `PtpEventManagerQueue`, `PtpEventSenderQueue`, `PtpEventManager` +1. Dati: `bSendingPtpEvent`, `bEventSenderOperating`, `bEventManagerOperating` +6 | `PoolCallocEx`, `_tx_queue_create`, `OsThreadCreateEx` | `PtpUsbAgent`, `PtpMultiConfig` |
| `807faf7c` | `PtpEventManagerFinalize` | 360 | Dati: `bEventManagerStopped`, `bStopEventSending`, `bSendingPtpEvent` +6 | `OsThreadSleepMS`, `PoolFreeEx`, `_tx_queue_receive`, `_tx_queue_delete`, `AppGetUsbPhy` +1 | `PtpUsbAgent`, `PtpMultiDisconnect` |

## Tra Zcam/Zagents/Agents/Ptp/Standard/PtpStandardEvent.c e Zcam/Zagents/Agents/Common/Dispatch.c

13 funzioni, da `807fb0e4` a `807fb6b0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807fb0e4` | `AppGetUsbMode` | 8 | Breve; unica chiamata a `AgentGetUsbMode` | `AgentGetUsbMode` | `I43_GetUsbMode` |
| `807fb0ec` | `AppSetUsbMode` | 48 | Breve; unica chiamata a `ApsPipeSend` | `ApsPipeSend` | `MonitorChmod`, `I43_SetUsbMode`, `OnSetUsbMode` |
| `807fb11c` | `AppUsbConnect` | 52 |  | `ApsPipeSend` | `MonitorUsbConnect`, `I43_UsbConnect`, `OnUsbConnect` |
| `807fb150` | `AppGetUsbPhy` | 52 |  | `AgentsGetCaps` | `VideoWriterMain`, `StillWriterEnd`, `PtpSendNonDataContainer`, `PtpUsbDeviceReadUncached`, `PtpStreamSendData` +34 |
| `807fb184` | `AppGetUsbPhyType` | 52 |  | `AgentsGetCaps`, `UsbDeviceGetPhyType` | `PtpGetInterface`, `MassStorageGetInterface`, `CustomGetInterface`, `UsbAgentGetInterface` |
| `807fb1b8` | `AppSetUsbPhy` | 64 |  | `AgentsGetCaps` | `AgentOnSetUsbMode`, `MultiAgentInit` |
| `807fb1f8` | `AppUsbMultiResetConfiguration` | 8 | Breve; unica chiamata a `MultiResetConfiguration` | `MultiResetConfiguration` | `I43_UsbMultiResetConfiguration` |
| `807fb200` | `AppUsbMultiAddConfiguration` | 36 | Breve; unica chiamata a `MultiAddConfiguration` | `MultiAddConfiguration` | `MonitorAddMultiConfig`, `I43_UsbMultiAddConfiguration` |
| `807fb224` | `UartClientCommand` | 252 |  | `UartGetUserId`, `UartReadFifo`, `UartWriteFifo` | `UartAgent` |
| `807fb320` | `UartClientWrite` | 392 |  | `UartGetUserId`, `UartWriteFifo`, `UartReadFifo` | `HostClientWrite` |
| `807fb4a8` | `UartClientRead` | 376 |  | `UartGetUserId`, `UartReadFifo`, `UartWriteFifo` | `HostClientRead` |
| `807fb620` | `HostClientRead` | 144 |  | `UartGetActivePort`, `UartClientRead`, `UsbClientRead` | `CommandDispatch`, `OnSetParamArray`, `OnUartLibWrite`, `OnSetFreeParams`, `OnSetCustomExposure` +13 |
| `807fb6b0` | `HostClientWrite` | 152 |  | `UartGetActivePort`, `UartClientWrite`, `UsbClientWrite` | `CommandDispatch`, `OnUartLibRead`, `OnGetFreeParams`, `OnGetSubWindowsAf`, `OnGetDcfInfo` +6 |

## Zcam/Zagents/Agents/Common/Dispatch.c

1 funzioni, da `807fb748` a `807fb748`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807fb748` | `CommandDispatch` | 328 | Esegue un comando del [controllo remoto](../controllo-remoto-usb.md). Testi: `Unknown API command ID=0x%x`. Dati: `sAppCmd` | `Printf_B`, `PoolAllocEx`, `PoolFreeEx`, `HostClientRead`, `HostClientWrite` | `UartAgent`, `UsbVendorCommandThread`, `UsbCmdDispatcher` |

## Tra Zcam/Zagents/Agents/Common/Dispatch.c e Zcam/Zagents/Agents/Ptp/Standard/PtpStandardHandlers.c

5 funzioni, da `807fb890` a `807fb9bc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807fb890` | `PtpGetHandler` | 60 | Dati: `sPtpHandlers` | — | `PtpOperationHasDataPhase`, `PtpResponder`, `PtpInstallHandler`, `PtpDuplicateHandler`, `PtpSetHandler` |
| `807fb8cc` | `PtpGetNumHandlerFunctions` | 60 | Dati: `sPtpHandlers` | — | `PtpGetDeviceInfoHandler` |
| `807fb908` | `PtpGetHandlerFunctions` | 64 | Dati: `sPtpHandlers` | — | `PtpGetDeviceInfoHandler` |
| `807fb948` | `PtpMakeHandle` | 116 | Dati: `sPtpHandlers` | — | `PtpMakeHandler`, `PtpInstallHandler`, `PtpDuplicateHandler` |
| `807fb9bc` | `PtpMakeHandler` | 48 | Breve; unica chiamata a `PtpMakeHandle` | `PtpMakeHandle` | `PtpSetHandler` |

## Zcam/Zagents/Agents/Ptp/Standard/PtpStandardHandlers.c

21 funzioni, da `807fb9ec` a `807fe014`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807fb9ec` | `PtpHandlersDetroy` | 88 | Dati: `sPtpHandlers` | `PoolFreeEx` | `PtpUsbAgent` |
| `807fba44` | `PtpHandlersInit` | 548 | Testi: `Initializing PTP Handler table`. Dati: `sPtpHandlers` | `PoolAllocEx`, `Printf_PTP`, `memset` | `PtpInit`, `PtpMultiInit`, `PtpInstallHandler`, `PtpDuplicateHandler`, `PtpSetHandler` |
| `807fbc68` | `PtpInstallHandler` | 148 |  | `PtpHandlersInit`, `PtpGetHandler`, `PtpMakeHandle` | `AppPtpInstallHandler` |
| `807fbcfc` | `PtpDuplicateHandler` | 100 |  | `PtpHandlersInit`, `PtpGetHandler`, `PtpMakeHandle` | `AppPtpDuplicateHandler` |
| `807fbd60` | `PtpSetHandler` | 112 |  | `PtpHandlersInit`, `PtpGetHandler`, `PtpMakeHandler` | `AppPtpSetHandler` |
| `807fbdd0` | `PtpGetDeviceInfoHandler` | 412 |  | `memset`, `PtpGetNumHandlerFunctions`, `PoolAllocEx`, `PtpGetHandlerFunctions`, `HcePtpDeviceInfoManipulation` +2 | via puntatore: `PtpHandlersInit` |
| `807fbf6c` | `PtpOpenSessionHandler` | 192 | Dati: `sPtpSessionData` | `HcePtpIsDbInitialized`, `PtpDbInit` | via puntatore: `PtpHandlersInit` |
| `807fc02c` | `PtpCloseSessionHandler` | 44 | Dati: `sPtpSessionData` | — | via puntatore: `PtpHandlersInit` |
| `807fc058` | `PtpGetStorageIDsHandler` | 204 |  | `HcePtpIsMediaLogicallyAvailable`, `PoolAllocEx`, `PtpPackSIDs`, `PoolFreeEx` | via puntatore: `PtpHandlersInit` |
| `807fc124` | `PtpGetNumObjectsHandler` | 312 |  | `HcePtpIsMediaLogicallyAvailable`, `PtpDbGetObject`, `PtpDbGetNumObjects` | via puntatore: `PtpHandlersInit` |
| `807fc25c` | `PtpGetObjectHandlesHandler` | 480 |  | `HcePtpIsMediaLogicallyAvailable`, `PtpDbGetObject`, `PtpDbGetNumObjects`, `PoolAllocEx`, `PtpDbGetObjectHandles` +2 | via puntatore: `PtpHandlersInit` |
| `807fc43c` | `PtpGetObjectInfoHandler` | 1360 | Testi: `GetObjInfo : %s , type 0x%x`, `Get Imgattr res %d name % s`, `can't open file %s to check for thumbnail!` +2. Dati: `szAccessFileName`, `gbAccessByName` | `memset`, `PtpDbGetObject`, `PtpGetShortFileName`, `strlen`, `PoolAllocEx` +16 | via puntatore: `PtpHandlersInit` |
| `807fc98c` | `PtpGetObjectHandler` | 1196 | Testi: `Sending file <%s> [%dB]`, `error! aborting file read`, `Incomplete Transfer!` +2 | `PtpDbGetObject`, `PtpDbGetObjectSize`, `PtpDbIsVirtual`, `PtpSendDataContainer`, `memset` +12 | via puntatore: `PtpHandlersInit` |
| `807fce38` | `PtpSendObjectInfoHandler` | 952 | Gestisce i comandi 0x100C e 0x9005. Testi: `Send ObjectInfo : Filename - %s`, `ile %s to check for thumbnail!`, `File Create Error %d` +2. Dati: `psLastSOI` | `HcePtpIsMediaLogicallyAvailable`, `HcePtpValidateSendObjectInfoDataSet`, `PoolAllocEx`, `PtpUnpackOI`, `Printf_PTP` +17 | via puntatore: `PtpHandlersInit` |
| `807fd1f0` | `PtpSendObjectHandler` | 1348 | Gestisce i comandi 0x100D e 0x9006. Testi: `* PtpSendObjectHandler => read USB error !`, `File Write Error %d`, `Incomplete Transfer!` +2. Dati: `psLastSOI` | `PtpFilenameToType`, `PtpDbIsVirtual`, `memset`, `PtpDbAddObjectByName`, `AppMediaGetCurrentHandle` +26 | via puntatore: `PtpHandlersInit` |
| `807fd734` | `PtpDeleteObjectHandler` | 176 |  | `HcePtpIsMediaWriteProtected`, `PtpDbDeleteObject` | via puntatore: `PtpHandlersInit` |
| `807fd7e4` | `PtpPrintArray` | 100 | Testi: `%02X` | `Printf_PTP` | `PtpSendNonDataContainer`, `PtpSendDataContainer`, `PtpEPBulkListener`, `PtpEPControlListener` |
| `807fd848` | `PtpGetStorageInfoHandler` | 996 | Testi: `Compact Flash -- 16bit`, `act Flash -- 16bit`, `Flash -- 16bit` +23 | `HcePtpIsMediaLogicallyAvailable`, `AppMediaGetCurrentIdFunc`, `AppMediaGetCurrentHandle`, `AppMediaGetFlashType`, `strlen` +7 | via puntatore: `PtpHandlersInit` |
| `807fdc2c` | `PtpGetThumbHandler` | 860 | Testi: `PtpGetThumbHandler avi load %s failed`, `PtpGetThumbHandler file open %s failed`, `PtpGetThumbHandler ApsExifSeek %s failed` +2 | `PtpDbGetObject`, `PoolCallocEx`, `AppMediaGetCurrentHandle`, `_fx_file_open`, `_fx_file_close` +8 | via puntatore: `PtpHandlersInit` |
| `807fdf88` | `PtpSetObjectProtectionHandler` | 140 |  | `HcePtpIsMediaLogicallyAvailable`, `PtpDbSetProtected` | via puntatore: `PtpHandlersInit` |
| `807fe014` | `PtpFormatStoreHandler` | 440 | Testi: `PtpFormatStoreHandler : %x %x %x`, `Format ok !!!`, `Device is busy !!!` +1 | `Printf_PTP`, `HcePtpIsMediaLogicallyAvailable`, `HceIsDeviceBusy`, `PtpSetCurrOpStatus`, `AppMediaGetCurrentIdFunc` +7 | via puntatore: `PtpHandlersInit` |

## Tra Zcam/Zagents/Agents/Ptp/Standard/PtpStandardHandlers.c e Zcam/Zagents/Agents/Ptp/Standard/PtpStandardDb.c

10 funzioni, da `807fe1cc` a `807fe37c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807fe1cc` | `PtpDbLock` | 136 | Dati: `txPtpDbMutex`, `psPtpDb` | `_tx_mutex_get`, `_tx_mutex_put` | `PtpDbGetObject`, `PtpDbGetNextFreeSlot`, `PtpDbGetObjectFromDcfIndex`, `PtpDbDestroy`, `PtpDbGetNumObjects` +11 |
| `807fe254` | `PtpDbUnlock` | 12 | Breve; unica chiamata a `_tx_mutex_put`. Dati: `txPtpDbMutex` | `_tx_mutex_put` | `PtpDbGetObject`, `PtpDbGetNextFreeSlot`, `PtpDbGetObjectFromDcfIndex`, `PtpDbDestroy`, `PtpDbGetNumObjects` +11 |
| `807fe260` | `PtpDbGetDbSize` | 72 | Dati: `uiPtpDbSize` | `HceGetDcfMaxObjectsNumber` | `PtpDbGetObject`, `PtpDbGetNextFreeSlot`, `PtpDbGetObjectFromDcfIndex`, `PtpDbDestroy`, `PtpDbGetNumObjects` +10 |
| `807fe2a8` | `PtpDbSetDbSize` | 132 | Testi: `PTP DB: Cannot change DB size anymore!!!`. Dati: `psPtpDb`, `uiPtpDbSize`, `_libc_data` | `fwrite`, `HceGetDcfMaxObjectsNumber` | `AppSetParamLong` |
| `807fe32c` | `PtpDbSetAbort` | 12 | Imposta `bPtpDbAbort` | — | `PtpDbDestroy`, `PtpDbInit` |
| `807fe338` | `PtpDbIsAbort` | 12 | Restituisce `bPtpDbAbort` | — | `PtpDbInitDcf` |
| `807fe344` | `PtpDbSetInitStatus` | 12 | Imposta `bOnPtpDbInit` | — | `PtpDbReinit` |
| `807fe350` | `PtpDbSetDcfMountSync` | 12 | Imposta `uiMediaDcfSyncNeed` | — | `PtpSendObjectHandler`, `PtpFormatStoreHandler`, `PtpDbPhysicallyDeleteObject` |
| `807fe35c` | `PtpDbResetDcfMountSync` | 32 | Dati: `uiMediaDcfSyncNeed` | — | `AppMediaDismount`, `PtpDbInitDcf` |
| `807fe37c` | `PtpDbGetObject` | 188 | Dati: `psPtpDb` | `PtpDbLock`, `PtpDbGetDbSize`, `PtpDbUnlock` | `PtpResponder`, `DpsPtpReceiveObject`, `DpsInitiateStartJob`, `PtpGetNumObjectsHandler`, `PtpGetObjectHandlesHandler` +18 |

## Zcam/Zagents/Agents/Ptp/Standard/PtpStandardDb.c

39 funzioni, da `807fe438` a `80800bb4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807fe438` | `PtpDbSetProtected` | 380 |  | `PtpDbGetObject`, `memset`, `AppDcfGetCurrentHandle`, `AppMediaGetCurrentHandle`, `_fx_directory_information_get` +5 | `PtpSetObjectProtectionHandler`, `AppPtpSetProtectionStatus`, `AppPtpSetObjectProtection` |
| `807fe5b4` | `PtpDbGetNextFreeSlot` | 184 | Dati: `bOnPtpDbInit`, `uiUsedDbSlot` | `PtpDbLock`, `PtpDbUnlock`, `PtpDbGetDbSize` | `PtpDbAddObjectByName`, `PtpDbAddObject`, `PtpDbInitDps`, `PtpDbCreateAncillaryDirIfNeed`, `PtpDbInitDcf` |
| `807fe66c` | `PtpDbObjectMatch` | 172 |  | — | `PtpDbGetObjectFromDcfIndex`, `PtpDbGetNumObjects`, `PtpDbGetObjectHandles`, `__PtpDbGetObjectHandlesByArg`, `PtpDbDeleteObject` |
| `807fe718` | `PtpDbGetObjectFromDcfIndex` | 212 | Dati: `psPtpDb` | `PtpDbLock`, `PtpDbGetDbSize`, `PtpDbObjectMatch`, `PtpDbUnlock` | `DpsInitiateStartJob` |
| `807fe7ec` | `PtpDbFull` | 12 | Breve; unica chiamata a `HostPostMessage` | `HostPostMessage` | `PtpDbAddObject`, `PtpDbInitDps`, `PtpDbCreateAncillaryDirIfNeed`, `PtpDbInitDcf` |
| `807fe7f8` | `PtpDbIfAncillaryDataEnabled` | 12 | Restituisce `bPtpDbSupportAncillaryData` | — | `PtpDbCreateAncillaryDirIfNeed`, `PtpDbInitDcf` |
| `807fe804` | `PtpDbPreInit` | 84 | Testi: `PtpDBMutex`. Dati: `bPtpDbMutexCreated.0`, `txPtpDbMutex` | `_tx_mutex_create` | `PtpInit` |
| `807fe858` | `PtpDbSetProfile` | 16 | Dati: `uiProfile` | — | `AppSetParamLong`, `MonitorTestPtpDb`, `MonitorPtpDbSetProfile` |
| `807fe868` | `PtpDbSetObjectAttributes` | 176 | Testi: `<%s> is an association` | `memset`, `AppMediaGetCurrentHandle`, `_fx_directory_information_get`, `PtpFilenameToType`, `Printf_PTP` | `PtpDbAddObjectByName`, `PtpDbAddObject` |
| `807fe918` | `PtpDbIsVirtual` | 8 |  | — | `PtpGetObjectHandler`, `PtpSendObjectHandler`, `PtpDbDestroy`, `PtpDbPhysicallyDeleteObject` |
| `807fe920` | `PtpDbIsDps` | 8 |  | — | `PtpResponder`, `PtpSendObjectInfoHandler`, `PtpSendObjectHandler`, `PtpDbDestroy` |
| `807fe928` | `PtpDbDestroy` | 384 | Dati: `psPtpDb`, `uiNumObjects` | `PtpDbSetAbort`, `PtpDbLock`, `HcePtpDBDestroy`, `PtpDbGetDbSize`, `PtpDbIsVirtual` +5 | `PtpUsbAgent`, `PtpResponder`, `PtpMultiDisconnect`, `PtpFormatStoreHandler`, `PtpEPControlListener` +1 |
| `807feaa8` | `PtpDbGetNumObjects` | 216 | Dati: `psPtpDb` | `PtpDbLock`, `PtpDbGetDbSize`, `PtpDbObjectMatch`, `PtpDbUnlock` | `PtpGetNumObjectsHandler`, `PtpGetObjectHandlesHandler` |
| `807feb80` | `PtpDbGetObjectHandles` | 252 | Dati: `psPtpDb` | `PtpDbLock`, `PtpDbGetDbSize`, `PtpDbObjectMatch`, `PtpDbUnlock` | `PtpGetObjectHandlesHandler` |
| `807fec7c` | `PtpDbGetObjectModCreateDate` | 280 | Testi: `%04d%02d%02dT%02d%02d%02d` | `PtpDbGetObject`, `memset`, `AppMediaGetCurrentIdFunc`, `AppMediaGetHandle`, `_fx_directory_information_get` +1 | `PtpGetObjectInfoHandler`, `AppPtpGetObjectModCreateDate` |
| `807fed94` | `PtpDbGetParentHandle` | 60 |  | `PtpDbGetObject` | `AppPtpGetParentHandle` |
| `807fedd0` | `PtpDbGetProtectionStatus` | 64 |  | `PtpDbGetObject` | `AppPtpGetProtectionStatus` |
| `807fee10` | `__PtpDbGetObjectHandlesByArg` | 360 | Dati: `psPtpDb` | `PtpDbGetDbSize`, `PtpDbObjectMatch`, `PtpDbGetObject` | `PtpDbGetObjectHandlesByArg` |
| `807fef78` | `PtpDbGetObjectHandlesByArg` | 148 |  | `PtpDbLock`, `PtpDbUnlock`, `__PtpDbGetObjectHandlesByArg` | `AppPtpGetObjectHandlesByArg` |
| `807ff00c` | `PtpDbGetObjectFromPath` | 180 | Dati: `psPtpDb` | `PtpDbLock`, `strcmp`, `PtpDbGetDbSize`, `PtpDbUnlock` | `DpsInitiatorTransaction`, `DpsRespondGetFileID`, `DpsValidateNotifyDeviceStatus`, `DpsRespondNotifyDeviceStatus`, `DpsRespondNotifyJobStatus` +4 |
| `807ff0c0` | `PtpDbGetObjectSize` | 124 |  | `memset`, `AppMediaGetCurrentHandle`, `_fx_directory_information_get` | `PtpResponder`, `DpsInitiatorTransaction`, `DpsRespondGetFileID`, `DpsValidateNotifyDeviceStatus`, `DpsRespondNotifyDeviceStatus` +5 |
| `807ff13c` | `PtpDbGetNextFreeHandle` | 112 | Dati: `uiNumObjects`, `uiNextObject` | `PtpDbLock`, `PtpDbGetDbSize`, `PtpDbUnlock` | `PtpSendObjectInfoHandler`, `PtpDbClaimNextFreeHandle` |
| `807ff1ac` | `PtpDbClaimNextFreeHandle` | 68 | Dati: `uiNextObject`, `uiNumObjects` | `PtpDbGetNextFreeHandle` | `PtpDbAddObjectByName`, `PtpDbAddObject`, `PtpDbInitDps`, `PtpDbCreateAncillaryDirIfNeed`, `PtpDbInitDcf` |
| `807ff1f0` | `PtpDbAddObjectByName` | 516 | Dati: `uiNumObjects`, `psPtpDb` | `memset`, `PtpDbGetObject`, `PtpDbGetDbSize`, `strlen`, `strcat` +7 | `PtpSendObjectInfoHandler`, `PtpSendObjectHandler` |
| `807ff3f4` | `PtpDbAddObject` | 604 | Dati: `uiNumObjects`, `psPtpDb` | `memset`, `PtpDbGetDbSize`, `strcpy`, `PtpDbClaimNextFreeHandle`, `PtpDbSetObjectAttributes` +10 | `DpsSendData`, `PtpDbInitDpof`, `PtpDbInitDcf`, `AppPtpAddFileByPath` |
| `807ff650` | `PtpDbInitDpof` | 188 | Testi: `\MISC\AUTPRINT.MRK`, `\MISC` | `memset`, `AppMediaGetCurrentHandle`, `_fx_directory_information_get`, `PtpDbAddObject` | `PtpDbReinit` |
| `807ff70c` | `PtpDbInitDps` | 164 | Testi: `\DDISCVRY.DPS`, `SCVRY.DPS`, `Y.DPS`. Dati: `psPtpDb` | `PtpDbGetNextFreeSlot`, `PtpDbClaimNextFreeHandle`, `PtpDbFull` | `PtpDbReinit` |
| `807ff7b0` | `PtpDbIsAncillary` | 8 |  | — | `PtpGetObjectInfoHandler`, `PtpDbPhysicallyDeleteObject`, `PtpDbUpdateObjectFileName` |
| `807ff7b8` | `PtpDbPhysicallyDeleteObject` | 788 | Testi: `Object delete error: <%s> %d`, `PTP physically delete object %s`, `Dcf remove error` +1. Dati: `uiNumObjects` | `PtpDbIsVirtual`, `HcePtpDbRemoveObj`, `memset`, `PtpDbIsAncillary`, `AppMediaGetCurrentHandle` +17 | `PtpDbDeleteObject` |
| `807ffacc` | `PtpDbDeleteObject` | 1104 | Testi: `object is an orphan`, `checking if object [%d] matches...`, `o check for thumbnail!` +3. Dati: `uiNumObjects`, `psPtpDb` | `memset`, `PtpDbLock`, `PoolAllocEx`, `PtpDbGetDbSize`, `PtpDbPhysicallyDeleteObject` +4 | `PtpDeleteObjectHandler`, `PtpDbRemoveObject`, `PtpDbRemoveObjectFromPath` |
| `807fff1c` | `PtpDbRemoveObject` | 32 | Breve; unica chiamata a `PtpDbDeleteObject` | `PtpDbDeleteObject` | `AppPtpDeleteFileByHandle` |
| `807fff3c` | `PtpDbRemoveObjectFromPath` | 224 | Dati: `psPtpDb` | `PtpDbLock`, `strcmp`, `PtpDbGetDbSize`, `PtpDbUnlock`, `PtpDbDeleteObject` | `DpsSendData`, `DpsInitiatorTransaction`, `PtpSendObjectHandler` |
| `8080001c` | `PtpDbDump` | 216 | Testi: `[%04x:%04x] %s¦0x%08X  %dB (%d)`. Dati: `psPtpDb` | `PtpDbLock`, `PtpDbGetDbSize`, `PtpDbUnlock`, `Printf_B` | `MonitorDumpPtpDb` |
| `808000f4` | `PtpDbUpdateObjectFileName` | 720 | Testi: `PTP object %d renamed :`, `<Original> %s`, `<New> %s` +1 | `PtpDbGetObject`, `AppMediaGetCurrentHandle`, `memset`, `PtpUnpackString`, `strlen` +10 | `AppPtpUpdateFileName` |
| `808003c4` | `PtpDbSupportAncillaryData` | 104 | Dati: `psPtpDb`, `bPtpDbSupportAncillaryData`, `uwPtpDbAncillaryGroup` | — | `AppPtpSupportAncillaryData` |
| `8080042c` | `PtpDbCreateAncillaryDirIfNeed` | 572 | Testi: `\ANCI%04d`, `Adding ancillary data %04x: <%s>`. Dati: `uwPtpDbAncillaryGroup`, `psPtpDb` | `memset`, `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfGetRootHandle`, `PtpDbIfAncillaryDataEnabled` +9 | `PtpDbInitDcf` |
| `80800668` | `PtpDbInitDcf` | 1060 | Testi: `No DCF root folder!`, `Adding item %04x: <%s>`. Dati: `uiMediaDcfSyncNeed`, `psPtpDb` | `memset`, `HcePtpIsMediaWriteProtected`, `AppMediaGetCurrentIdFunc`, `AppMediaIsMounted`, `PtpDbResetDcfMountSync` +19 | `PtpDbReinit` |
| `80800a8c` | `PtpDbReinit` | 296 | Testi: `PTP DB INIT (%d mSec).`. Dati: `psPtpDb`, `uiProfile`, `gulChipFreq` | `PtpDbSetInitStatus`, `_tx_counter_get`, `Printf_B`, `PtpDbInitDcf`, `PtpDbInitDpof` +2 | `PtpDbInit` |
| `80800bb4` | `PtpDbInit` | 224 | Dati: `psPtpDb`, `uiNextObject`, `uiNumObjects` +1 | `PtpDbSetAbort`, `PtpDbLock`, `PtpDbGetDbSize`, `memset`, `PtpDbUnlock` +4 | `MonitorTestPtpDb`, `PtpOpenSessionHandler`, `PtpFormatStoreHandler`, `AppPtpDbInit` |

## Tra Zcam/Zagents/Agents/Ptp/Standard/PtpStandardDb.c e Zcam/Zagents/Agents/Ptp/Standard/PtpStandardControl.c

4 funzioni, da `80800c94` a `80800cd8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80800c94` | `PtpSetStatus` | 28 | Breve; unica chiamata a `Printf_PTP`. Testi: `Status: 0x%02x`. Dati: `uwLastStatus` | `Printf_PTP` | `PtpReportError`, `PtpResponder`, `PtpEPControlListener` |
| `80800cb0` | `PtpSetCurrOpStatus` | 28 | Breve; unica chiamata a `Printf_PTP`. Testi: `CurrOpStatus: 0x%02x`. Dati: `uwCurrentOpStatus` | `Printf_PTP` | `PtpFormatStoreHandler` |
| `80800ccc` | `PtpGetCurrOpStatus` | 12 | Restituisce `uwCurrentOpStatus` | — | `PtpResponder` |
| `80800cd8` | `PtpStall` | 372 | Testi: `stalling.`, `Stalls NOT cleared`, `Stalls cleared`. Dati: `uiPtpState` | `Printf_PTP`, `AppGetUsbPhy`, `UsbDeviceGetTransferStatus`, `_tx_thread_interrupt_control`, `UsbDeviceStall` +3 | `PtpReportError`, `PtpResponder`, `PtpEPControlListener` |

## Zcam/Zagents/Agents/Ptp/Standard/PtpStandardControl.c

1 funzioni, da `80800e4c` a `80800e4c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80800e4c` | `PtpEPControlListener` | 1380 | Testi: `Control Request:`, `Got  UNKNOWN Class request%X`, `PtpEPControlListener ended` +8. Dati: `bEndPtpCntlEpThread`, `bControlThreadAlive`, `uwCurrentOpStatus` +2 | `PoolAllocEx`, `PoolCallocEx`, `AppGetUsbPhy`, `UsbDeviceReadSetup`, `PtpPrintArray` +12 | via puntatore: `PtpUsbAgent`, `PtpMultiConfig` |

## Tra Zcam/Zagents/Agents/Ptp/Standard/PtpStandardControl.c e Zcam/Zagents/Commands/AppPtp.c

1 funzioni, da `808013b0` a `808013b0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808013b0` | `PtpEndControlThread` | 184 | Dati: `bControlThreadAlive`, `bEndPtpCntlEpThread` | `AppGetUsbPhy`, `UsbDeviceCancelReadSetup`, `OsThreadSleepMS` | `PtpMultiDisconnect` |

## Zcam/Zagents/Commands/AppPtp.c

1 funzioni, da `80801468` a `80801468`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80801468` | `AppPtpSendResponse` | 180 |  | `PoolAllocEx`, `ApsPipePost` | `I43_PtpSendResponse` |

## Tra Zcam/Zagents/Commands/AppPtp.c e Zcam/Zagents/Agents/Usb/Usb.c

43 funzioni, da `8080151c` a `808023f8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8080151c` | `AppPtpSendData` | 40 | Breve; unica chiamata a `ApsPipePost` | `ApsPipePost` | `I43_PtpSendData` |
| `80801544` | `AppPtpGetData` | 40 | Breve; unica chiamata a `ApsPipePost` | `ApsPipePost` | `I43_PtpGetData` |
| `8080156c` | `AppPtpSendPartialData` | 40 | Breve; unica chiamata a `ApsPipePost` | `ApsPipePost` | `I43_PtpSendPartialData` |
| `80801594` | `AppPtpGetPartialData` | 40 | Breve; unica chiamata a `ApsPipePost` | `ApsPipePost` | `I43_PtpGetPartialData` |
| `808015bc` | `AppPtpSendEvent` | 28 | Breve; unica chiamata a `PtpSendEvent` | `PtpSendEvent` | `I43_PtpSendEvent` |
| `808015d8` | `AppPtpStall` | 44 | Breve; unica chiamata a `ApsPipePost` | `ApsPipePost` | `I43_PtpStall` |
| `80801604` | `AppPtpExecStdHandler` | 40 | Breve; unica chiamata a `ApsPipePost` | `ApsPipePost` | `I43_PtpExecStandardHandler` |
| `8080162c` | `AppPtpSetHandler` | 36 | Breve; unica chiamata a `PtpSetHandler` | `PtpSetHandler` | `I43_PtpSetHandler` |
| `80801650` | `AppPtpHandleToPath` | 68 |  | `PtpDbGetObject`, `strcpy` | `I43_PtpHandleToPath` |
| `80801694` | `AppPtpPathToHandle` | 64 |  | `PtpDbGetObjectFromPath` | `I43_PtpPathToHandle` |
| `808016d4` | `AppPtpRegisterExtension` | 32 | Breve; unica chiamata a `PtpAddExtension` | `PtpAddExtension` | `I43_PtpRegisterExtension` |
| `808016f4` | `AppPtpAddFileByPath` | 72 |  | `PtpDbAddObject` | `I43_PtpAddFileByPath` |
| `8080173c` | `AppPtpDeleteFileByHandle` | 8 | Breve; unica chiamata a `PtpDbRemoveObject` | `PtpDbRemoveObject` | `I43_PtpDeleteFileByHandle` |
| `80801744` | `AppPtpHandleToType` | 60 |  | `PtpDbGetObject` | `I43_PtpHandleToType` |
| `80801780` | `AppPtpHandleToSize` | 68 |  | `PtpDbGetObject`, `PtpDbGetObjectSize` | `I43_PtpHandleToSize` |
| `808017c4` | `AppPtpGetProtectionStatus` | 28 | Breve; unica chiamata a `PtpDbGetProtectionStatus` | `PtpDbGetProtectionStatus` | `I43_PtpGetProtectionStatus` |
| `808017e0` | `AppPtpSetProtectionStatus` | 32 | Breve; unica chiamata a `PtpDbSetProtected` | `PtpDbSetProtected` | `I43_PtpSetProtectionStatus` |
| `80801800` | `AppPtpGetObjectModCreateDate` | 28 | Breve; unica chiamata a `PtpDbGetObjectModCreateDate` | `PtpDbGetObjectModCreateDate` | `I43_PtpGetObjectModCreateDate` |
| `8080181c` | `AppPtpGetParentHandle` | 28 | Breve; unica chiamata a `PtpDbGetParentHandle` | `PtpDbGetParentHandle` | `I43_PtpGetParentHandle` |
| `80801838` | `AppPtpGetObjectHandlesByArg` | 8 | Breve; unica chiamata a `PtpDbGetObjectHandlesByArg` | `PtpDbGetObjectHandlesByArg` | `I43_PtpDbGetObjectHandlesByArg` |
| `80801840` | `AppPtpHandleIsValid` | 32 | Breve; unica chiamata a `PtpDbGetObject` | `PtpDbGetObject` | `I43_PtpHandleIsValid` |
| `80801860` | `AppPtpSetObjectProtection` | 8 | Breve; unica chiamata a `PtpDbSetProtected` | `PtpDbSetProtected` | `I43_PtpSetObjectProtection` |
| `80801868` | `AppPtpGetObjectVirtualBuffer` | 128 |  | `PtpDbGetObject` | `I43_PtpGetObjectVirtualBuffer` |
| `808018e8` | `AppPtpSetObjectVirtualBuffer` | 112 |  | `PtpDbGetObject` | `I43_PtpSetObjectVirtualBuffer` |
| `80801958` | `AppPtpSetDcfIndexByHandle` | 120 |  | `PtpDbGetObject`, `PtpCheckFileMatch` | `I43_PtpSetDcfIndexByHandle` |
| `808019d0` | `AppPtpGetDcfIndexByHandle` | 176 | Testi: `Fail to get DCF index by path` | `PtpDbGetObject`, `AppDcfGetHandleByPath`, `Printf_B` | `I43_PtpGetDcfIndexByHandle` |
| `80801a80` | `AppPtpInstallHandler` | 40 | Breve; unica chiamata a `PtpInstallHandler` | `PtpInstallHandler` | `I43_PtpInstallHandler` |
| `80801aa8` | `AppPtpDuplicateHandler` | 32 | Breve; unica chiamata a `PtpDuplicateHandler` | `PtpDuplicateHandler` | `I43_PtpDuplicateHandler` |
| `80801ac8` | `AppPtpDbInit` | 8 | Breve; unica chiamata a `PtpDbInit` | `PtpDbInit` | `I43_PtpDbInit` |
| `80801ad0` | `AppPtpUpdateFileName` | 28 | Breve; unica chiamata a `PtpDbUpdateObjectFileName` | `PtpDbUpdateObjectFileName` | `I43_PtpUpdateFileName` |
| `80801aec` | `AppPtpDbDestroy` | 8 | Breve; unica chiamata a `PtpDbDestroy` | `PtpDbDestroy` | `I43_PtpDbDestroy` |
| `80801af4` | `AppPtpSupportAncillaryData` | 36 | Breve; unica chiamata a `PtpDbSupportAncillaryData` | `PtpDbSupportAncillaryData` | `I43_PtpConfigAncillaryData` |
| `80801b18` | `MultiConfigAction` | 308 | Dati: `sConfigs` | — | `MultiAllUniqueConfigAction`, `MultiUsbAgent` |
| `80801c4c` | `MultiAllUniqueConfigAction` | 124 | Dati: `uiNumUniqueConfig`, `pbyUniqueConfig` | `MultiConfigAction` | `MultiUsbAgent`, `MultiAgentInit` |
| `80801cc8` | `MultiUsbAgent` | 436 | Testi: `Usb Multi - Device Suspended`, `Usb Multi - Device Closed` | `AppGetUsbPhy`, `UsbRegisterReadSetupTransfers`, `UsbDeviceWaitEvent`, `UsbDeviceGetStatus`, `HostPostMessage` +4 | via puntatore: `MultiAgentInit` |
| `80801e7c` | `MultiAgentInit` | 196 | Testi: `MultiUsbAgent`. Dati: `uiNumConfigs`, `sConfigs` | `UsbDeviceGetPhy`, `AppSetUsbPhy`, `MultiAllUniqueConfigAction`, `OsThreadCreateEx` | `AgentOnSetUsbMode` |
| `80801f40` | `MultiAddConfiguration` | 564 | Testi: `Reach limit of multi config.`, `The USB mode is not supported.`. Dati: `uiNumConfigs`, `uiNumUniqueConfig`, `pbyUniqueConfig` +1 | `Printf_B` | `AppUsbMultiAddConfiguration` |
| `80802174` | `MultiResetConfiguration` | 76 | Dati: `sConfigs`, `pbyUniqueConfig`, `uiNumConfigs` +1 | `memset` | `AppUsbMultiResetConfiguration` |
| `808021c0` | `MultiAddConfigDesc` | 216 | Dati: `uiNumConfigs`, `sConfigs` | `UsbCreateConfigDesc`, `AgentConfigDescAddInterface`, `UsbAddDesc` | `AgentCreateUsbDescriptor` |
| `80802298` | `MultiIsConfigAdded` | 88 | Dati: `uiNumConfigs`, `sConfigs` | — | `AgentOnSetUsbMode` |
| `808022f0` | `MultiGetNumConfig` | 12 | Restituisce `uiNumConfigs` | — | `AgentOnSetUsbMode` |
| `808022fc` | `MultiDebug` | 252 | Testi: `Configs:`, `[%d]: %u, %Xh, %u`, `Unique Configs:` +1. Dati: `uiNumConfigs`, `sConfigs`, `uiNumUniqueConfig` +1 | `Printf_B` | — |
| `808023f8` | `UsbCamCmdGetMessage` | 80 | Dati: `txUsbCamCmdQueue` | `_tx_queue_receive` | `UsbCmdDispatcher` |

## Zcam/Zagents/Agents/Usb/Usb.c

4 funzioni, da `80802448` a `8080257c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80802448` | `UsbCamCmdPostMessage` | 92 | Testi: `USB CamCmd queue overflowed`. Dati: `txUsbCamCmdQueue` | `_tx_queue_send`, `OsSysHaltEx` | `UsbVendorCommandThread` |
| `808024a4` | `UsbVendorCommandThread` | 172 | Riceve i comandi del [controllo remoto](../controllo-remoto-usb.md). Dati: `bUsbCntlThreadActive`, `bEndUsbCntlEpThread` | `UsbClientCommand`, `UsbCamCmdPostMessage`, `CommandDispatch` | via puntatore: `UsbMultiConfig` |
| `80802550` | `UsbCmdDispatcher` | 44 |  | `UsbCamCmdGetMessage`, `CommandDispatch` | via puntatore: `UsbCameraCommandDispatcherInit` |
| `8080257c` | `UsbCameraCommandDispatcherInit` | 180 | Testi: `UsbCamCmd`, `CmdDispatcher`. Dati: `bFirst.1`, `txUsbCamCmdQueue` | `PoolAllocEx`, `_tx_queue_create`, `OsThreadCreateEx` | `UsbAgent`, `UsbAgent`, `UsbMultiInit` |

## Tra Zcam/Zagents/Agents/Usb/Usb.c e Zcam/Zagents/Agents/Common/OnCmd.c

29 funzioni, da `80802630` a `808032f4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80802630` | `UsbAgent` | 652 | Testi: `Usb Agent: Disconnect Event`, `Usb Agent: Device Closed Event`. Dati: `bFirst.0` | `AppGetUsbPhy`, `UsbRegisterReadSetupTransfers`, `UsbDeviceWaitEvent`, `UsbDeviceGetStatus`, `HostPostMessage` +7 | via puntatore: `UsbAgentInit` |
| `808028bc` | `UsbAgentInit` | 76 | Testi: `UsbAgent` | `OsThreadCreateEx` | `AgentOnSetUsbMode` |
| `80802908` | `UsbAgentGetInterface` | 360 |  | `AppGetUsbPhyType`, `UsbCreateInterfaceDesc`, `UsbCreateEndpointDesc`, `UsbAddDesc` | `AgentConfigDescAddInterface` |
| `80802a70` | `UsbMultiInit` | 8 | Breve; unica chiamata a `UsbCameraCommandDispatcherInit` | `UsbCameraCommandDispatcherInit` | via puntatore: `MultiAddConfiguration` |
| `80802a78` | `UsbMultiConfig` | 292 | Testi: `vendor thread multi` | `AppGetUsbPhy`, `UsbDeviceEpOpen`, `DebugEnableUsbPrint`, `UsbDeviceEpClose`, `OsThreadCreateEx` | via puntatore: `MultiAddConfiguration` |
| `80802b9c` | `UsbMultiDisconnect` | 184 | Dati: `bUsbCntlThreadActive`, `bEndUsbCntlEpThread` | `AppGetUsbPhy`, `UsbDeviceCancelReadSetup`, `OsThreadSleepMS` | via puntatore: `MultiAddConfiguration` |
| `80802c54` | `UsbIfEndControlThread` | 12 | Restituisce `bEndUsbCntlEpThread` | — | `UsbClientCommand` |
| `80802c60` | `UsbClientCommand` | 272 | Legge una richiesta USB: comando e parametro in `wValue`. Dati: `sSetup` | `AppGetUsbPhy`, `UsbDeviceReadSetup`, `UsbIfEndControlThread`, `UsbDeviceWrite`, `MassStorageHandleClassCommand` | `UsbVendorCommandThread` |
| `80802d70` | `UsbClientWrite` | 248 | Dati: `sSetup` | `AppGetUsbPhy`, `UsbDeviceWrite`, `UsbDeviceRead` | `HostClientWrite` |
| `80802e68` | `UsbClientRead` | 364 | Dati: `sSetup` | `AppGetUsbPhy`, `UsbDeviceRead`, `UsbDeviceWrite` | `HostClientRead` |
| `80802fd4` | `OnTransactionCompleted` | 8 | Restituisce sempre 0 | — | in tabella: `sAppCmd` |
| `80802fdc` | `OnTransactionAborted` | 68 | Testi: `OnXmtFile aborted!`. Dati: `bUsbTxAbort` | `AppGetUsbPhy`, `UsbDeviceCancelTransfer`, `Printf_B` | in tabella: `sAppCmd` |
| `80803020` | `OnSensorShutterConfig` | 44 | Breve; unica chiamata a `SensorShutterConfig` | `SensorShutterConfig` | in tabella: `sAppCmd` |
| `8080304c` | `OnSendHceMsg` | 40 | Breve; unica chiamata a `HostPostMessage` | `HostPostMessage` | in tabella: `sAppCmd` |
| `80803074` | `OnSetLong` | 20 |  | — | in tabella: `sAppCmd` |
| `80803088` | `OnHostPostMessage` | 80 | Testi: `==> Posting HCE message 0x%x 0x%x` | `Printf_B`, `AppHostPostMessage` | in tabella: `sAppCmd` |
| `808030d8` | `OnGetLongRead` | 24 | Dati: `uiGetLongValue` | — | in tabella: `sAppCmd` |
| `808030f0` | `OnGetLongWrite` | 20 | Dati: `uiGetLongValue` | — | in tabella: `sAppCmd` |
| `80803104` | `OnMonitorCmd` | 32 | Passa un testo al monitor di debug. Breve; unica chiamata a `MonitorParse` | `MonitorParse` | in tabella: `sAppCmd` |
| `80803124` | `OnSetTimer` | 56 | Testi: `OnSetTimer` | `AppCreateHCETimer`, `Printf_B` | in tabella: `sAppCmd` |
| `8080315c` | `OnPlaybackClipCmd` | 80 | Testi: `OnPlaybackClipCmd %d - %d` | `AppPlaybackClipCmd`, `Printf_B` | in tabella: `sAppCmd` |
| `808031ac` | `OnSendHceMessage` | 40 | Breve; unica chiamata a `HostPostMessage` | `HostPostMessage` | — |
| `808031d4` | `OnSetParamArray` | 120 |  | `HostClientRead`, `AppSetParamArray` | in tabella: `sAppCmd` |
| `8080324c` | `OnGetParamArray` | 16 | Breve; unica chiamata a `AppGetParamArray` | `AppGetParamArray` | in tabella: `sAppCmd` |
| `8080325c` | `OnRestoreUsp` | 32 | Breve; unica chiamata a `AppCsRestore` | `AppCsRestore` | in tabella: `sAppCmd` |
| `8080327c` | `OnUpdateUsp` | 44 | Breve; unica chiamata a `AppCsUpdateUsp` | `AppCsUpdateUsp` | in tabella: `sAppCmd` |
| `808032a8` | `OnUpdateFsp` | 44 | Breve; unica chiamata a `AppCsUpdateFsp` | `AppCsUpdateFsp` | in tabella: `sAppCmd` |
| `808032d4` | `OnRevertFsp` | 32 | Breve; unica chiamata a `AppCsRestore` | `AppCsRestore` | in tabella: `sAppCmd` |
| `808032f4` | `OnUartLibConfig` | 84 |  | `AppUartLibClose`, `AppUartLibOpen` | in tabella: `sAppCmd` |

## Zcam/Zagents/Agents/Common/OnCmd.c

185 funzioni, da `80803348` a `80807b78`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80803348` | `OnUartLibRead` | 168 |  | `PoolAllocEx`, `AppUartLibRead`, `HostClientWrite`, `PoolFreeEx` | in tabella: `sAppCmd` |
| `808033f0` | `OnUartLibWrite` | 152 |  | `PoolAllocEx`, `HostClientRead`, `AppUartLibWrite`, `PoolFreeEx` | in tabella: `sAppCmd` |
| `80803488` | `OnGetFreeParams` | 180 |  | `PoolAllocEx`, `AppCsGetParam`, `HostClientWrite`, `PoolFreeEx` | in tabella: `sAppCmd` |
| `8080353c` | `OnSetFreeParams` | 180 |  | `PoolAllocEx`, `HostClientRead`, `AppCsSetParam`, `PoolFreeEx` | in tabella: `sAppCmd` |
| `808035f0` | `OnSetParam` | 40 | Breve; unica chiamata a `AppSetParam` | `AppSetParam` | in tabella: `sAppCmd` |
| `80803618` | `OnGetParam` | 48 | Breve; unica chiamata a `AppGetParam` | `AppGetParam` | in tabella: `sAppCmd` |
| `80803648` | `OnSetParamLong` | 84 |  | `AppSetParamLong` | in tabella: `sAppCmd` |
| `8080369c` | `OnGetParamLong` | 48 | Breve; unica chiamata a `AppGetParamLong` | `AppGetParamLong` | in tabella: `sAppCmd` |
| `808036cc` | `OnConfigSys` | 192 |  | `AppLayerShow`, `AppSelectDisplay` | in tabella: `sAppCmd` |
| `8080378c` | `OnSetMode` | 60 | Testi: `OnSetMode - %X` | `AppSetMode`, `Printf_B` | in tabella: `sAppCmd` |
| `808037c8` | `OnSetAeMode` | 72 |  | `AppSetAeMode`, `AppSetAgcMode` | in tabella: `sAppCmd` |
| `80803810` | `OnSetMeanBlackNoise` | 36 | Breve; unica chiamata a `AppSetMeanBlackNoise` | `AppSetMeanBlackNoise` | in tabella: `sAppCmd` |
| `80803834` | `OnEnableIsspuBlock` | 40 | Breve; unica chiamata a `AppEnableIsspuBlock` | `AppEnableIsspuBlock` | in tabella: `sAppCmd` |
| `8080385c` | `OnInitSensor` | 56 | Testi: `OnInitSensor` | `Printf_B`, `AppSensorInit` | in tabella: `sAppCmd` |
| `80803894` | `OnEdgeEnhancement` | 72 |  | `AppSetEdgeEnhancement`, `AppSetEdgeEnhancementLpf` | in tabella: `sAppCmd` |
| `808038dc` | `OnLoadAwbCtLut` | 32 | Breve; unica chiamata a `AppSetAwbCtLut` | `AppSetAwbCtLut` | in tabella: `sAppCmd` |
| `808038fc` | `OnSetWbValues` | 48 | Breve; unica chiamata a `AppWbSetValues` | `AppWbSetValues` | in tabella: `sAppCmd` |
| `8080392c` | `OnSetWbMode` | 32 | Breve; unica chiamata a `AppWbSetMode` | `AppWbSetMode` | in tabella: `sAppCmd` |
| `8080394c` | `OnGetWhiteBalance` | 40 | Breve; unica chiamata a `AppGetWhiteBalance` | `AppGetWhiteBalance` | in tabella: `sAppCmd` |
| `80803974` | `OnConfigAf` | 84 |  | `AppAfWinSetDimensions`, `AppAfSetThresholds` | in tabella: `sAppCmd` |
| `808039c8` | `OnConfigSubWindowsAf` | 80 |  | `AppConfigSubWindowsAF` | in tabella: `sAppCmd` |
| `80803a18` | `OnGetSubWindowsAf` | 176 |  | `PoolAllocEx`, `AppAfStatGetEdges`, `HostClientWrite`, `PoolFreeEx` | in tabella: `sAppCmd` |
| `80803ac8` | `OnGetAfValue` | 84 |  | `AppAfWinGetValues` | in tabella: `sAppCmd` |
| `80803b1c` | `OnSetActiveTable` | 176 |  | `AppLoadLcLutThruImgProc`, `AppLoadGammaLutThruImgProc`, `AppSetEeLutIndex`, `AppLoadLscLut` | in tabella: `sAppCmd` |
| `80803bcc` | `OnGetLumaHistogram` | 36 | Breve; unica chiamata a `AppGetLumaHistogram` | `AppGetLumaHistogram` | in tabella: `sAppCmd` |
| `80803bf0` | `OnGetWeightedLuma` | 44 | Breve; unica chiamata a `AppGetWeightedLuma` | `AppGetWeightedLuma` | in tabella: `sAppCmd` |
| `80803c1c` | `OnGetExposureValueStep` | 44 | Breve; unica chiamata a `AppGetExposureValueStep` | `AppGetExposureValueStep` | in tabella: `sAppCmd` |
| `80803c48` | `OnSetExposureDeviation` | 32 | Breve; unica chiamata a `AppSetExposureDeviation` | `AppSetExposureDeviation` | in tabella: `sAppCmd` |
| `80803c68` | `OnSetCustomExposure` | 196 |  | `PoolAllocEx`, `HostClientRead`, `AppSetCustomExposure`, `PoolFreeEx` | in tabella: `sAppCmd` |
| `80803d2c` | `OnPlaybackZoom` | 48 | Breve; unica chiamata a `AppPlaybackZoom` | `AppPlaybackZoom` | in tabella: `sAppCmd` |
| `80803d5c` | `OnDrawShape` | 56 |  | `AppGrDrawShape` | in tabella: `sAppCmd` |
| `80803d94` | `OnSetGda` | 56 |  | `AppGrSetGda` | in tabella: `sAppCmd` |
| `80803dcc` | `OnDrawText` | 172 |  | `PoolAllocEx`, `HostClientRead`, `AppGrDrawText`, `PoolFreeEx` | in tabella: `sAppCmd` |
| `80803e78` | `OnDrawFile` | 132 | Testi: `OnDrawFile - %d, %s, %d, %d, %d, %d` | `Printf_B`, `AppGrDrawFile` | in tabella: `sAppCmd` |
| `80803efc` | `OnDrawTextId` | 56 |  | `AppGrDrawTextId` | in tabella: `sAppCmd` |
| `80803f34` | `OnThumbnailShiftUp` | 32 | Breve; unica chiamata a `AppIndexShift` | `AppIndexShift` | in tabella: `sAppCmd` |
| `80803f54` | `OnThumbnailShiftDown` | 36 | Breve; unica chiamata a `AppIndexShift` | `AppIndexShift` | in tabella: `sAppCmd` |
| `80803f78` | `OnConfigThumbnail` | 44 | Testi: `OnConfigThumbnail` | `AppIndexConfig`, `Printf_B` | in tabella: `sAppCmd` |
| `80803fa4` | `OnGetFirstThumbnail` | 44 | Breve; unica chiamata a `AppIndexGetFirst` | `AppIndexGetFirst` | in tabella: `sAppCmd` |
| `80803fd0` | `OnCaptureAudioMessage` | 32 | Breve; unica chiamata a `AppAudioRecordMessage` | `AppAudioRecordMessage` | in tabella: `sAppCmd` |
| `80803ff0` | `OnStopRecording` | 52 |  | `AppAudioStop` | in tabella: `sAppCmd` |
| `80804024` | `OnAudioConfig` | 48 | Breve; unica chiamata a `AppAudioConfig` | `AppAudioConfig` | in tabella: `sAppCmd` |
| `80804054` | `OnPlayAudioMessage` | 32 | Breve; unica chiamata a `AppAudioPlayMessage` | `AppAudioPlayMessage` | in tabella: `sAppCmd` |
| `80804074` | `OnRecordPlayAudio` | 48 | Testi: `OnRecordPlayAudio` | `AppRecordPlayAudio`, `Printf_B` | in tabella: `sAppCmd` |
| `808040a4` | `OnSetPreviewExposure` | 60 |  | `AppSetExposure` | in tabella: `sAppCmd` |
| `808040e0` | `OnSetCaptureExposure` | 60 |  | `AppSetExposure` | in tabella: `sAppCmd` |
| `8080411c` | `OnConfigAeParams` | 104 | Testi: `OnConfigAeParams - %d %d %d` | `AppConfigAeParams`, `Printf_B` | in tabella: `sAppCmd` |
| `80804184` | `OnGetPreviewExposure` | 64 |  | `AppGetExposure` | in tabella: `sAppCmd` |
| `808041c4` | `OnGetCaptureExposure` | 64 |  | `AppGetExposure` | in tabella: `sAppCmd` |
| `80804204` | `OnSetPreviewExpLimit` | 116 | Testi: `OnSetPreviewExpLimit - %d %d` | `AppSetExpLimits`, `Printf_B` | in tabella: `sAppCmd` |
| `80804278` | `OnSetCaptureExpLimit` | 140 | Testi: `OnSetCaptureExpLimit - %d %d %d %d` | `AppSetExpLimits`, `Printf_B` | in tabella: `sAppCmd` |
| `80804304` | `OnSetAwbCtc` | 44 | Testi: `OnSetAwbCtc - OK` | `AppSetAwbCtc`, `Printf_B` | in tabella: `sAppCmd` |
| `80804330` | `OnSetAwbWeightLuts` | 88 |  | `HostClientRead`, `AppSetAwbWeightLuts` | in tabella: `sAppCmd` |
| `80804388` | `OnConfigStrobePin` | 76 | Testi: `OnConfigStrobePin - %d %d %d` | `Printf_B`, `AppSensorSetStrobePins` | in tabella: `sAppCmd` |
| `808043d4` | `OnConfigFlashTrigger` | 40 | Breve; unica chiamata a `AppSensorStrobeConfig` | `AppSensorStrobeConfig` | in tabella: `sAppCmd` |
| `808043fc` | `OnSetFlashTrigger` | 32 | Breve; unica chiamata a `AppSetStrobeMode` | `AppSetStrobeMode` | in tabella: `sAppCmd` |
| `8080441c` | `OnConfigRER` | 120 | Testi: `OnConfigRER - %d %d %d %d %d` | `AppSensorRerConfig`, `Printf_B` | in tabella: `sAppCmd` |
| `80804494` | `OnEnableRER` | 40 | Breve; unica chiamata a `AppSetRERMode` | `AppSetRERMode` | in tabella: `sAppCmd` |
| `808044bc` | `OnSetOsdDisplayAttr` | 56 |  | `AppOsdSetAttribute` | in tabella: `sAppCmd` |
| `808044f4` | `OnSetOsdCLut` | 56 |  | `AppOsdSetClut` | in tabella: `sAppCmd` |
| `8080452c` | `OnOsdDrawShape` | 56 |  | `AppOsdDrawShape` | in tabella: `sAppCmd` |
| `80804564` | `OnOsdDrawFile` | 140 | Testi: `OnOsdDrawFile - %d %d %s %d %d %d %d` | `Printf_B`, `AppOsdDrawFile` | in tabella: `sAppCmd` |
| `808045f0` | `OnOsdTextOut` | 176 |  | `PoolAllocEx`, `HostClientRead`, `AppOsdTextOut`, `PoolFreeEx` | in tabella: `sAppCmd` |
| `808046a0` | `OnOsdTextOutId` | 48 | Breve; unica chiamata a `AppOsdTextOutId` | `AppOsdTextOutId` | in tabella: `sAppCmd` |
| `808046d0` | `OnOsdDrawText` | 208 |  | `PoolAllocEx`, `HostClientRead`, `AppOsdDrawText`, `PoolFreeEx` | in tabella: `sAppCmd` |
| `808047a0` | `OnOsdDrawTextId` | 84 |  | `AppOsdDrawTextId` | in tabella: `sAppCmd` |
| `808047f4` | `OnPipLayerCreate` | 116 | Testi: `OnPipLayerCreate layer %d %d %d %d %d` | `AppPipLayerCreate`, `Printf_B` | in tabella: `sAppCmd` |
| `80804868` | `OnPipLayerDestroy` | 60 | Testi: `OnPipLayerDestroy layer %d` | `AppPipLayerDestroy`, `Printf_B` | in tabella: `sAppCmd` |
| `808048a4` | `OnPipLayerShow` | 80 | Testi: `OnPipLayerShow layer %d %d` | `AppPipLayerShow`, `Printf_B` | in tabella: `sAppCmd` |
| `808048f4` | `OnPipSetAttrib` | 132 | Testi: `OnPipSetAttrib %d %d %d %d %d %d` | `AppPipSetAttrib`, `Printf_B` | in tabella: `sAppCmd` |
| `80804978` | `OnPipModeActivate` | 80 | Testi: `OnPipModeActivate %d %d` | `AppPipModeActivate`, `Printf_B` | in tabella: `sAppCmd` |
| `808049c8` | `OnSetDcfFreeChars` | 60 | Testi: `OnSetDcfFreeChars - %s` | `AppDcfSetFreeChars`, `Printf_B` | in tabella: `sAppCmd` |
| `80804a04` | `OnSetNextDcfKey` | 68 | Testi: `OnSetNextDcfKey - %d/%d` | `AppDcfSetNextKey`, `Printf_B` | in tabella: `sAppCmd` |
| `80804a48` | `OnGetDcfInfo` | 208 | Testi: `OnGetDcfInfo - %d %d %d %d %d` | `PoolAllocEx`, `AppDcfGetObjectInfo`, `Printf_B`, `HostClientWrite`, `PoolFreeEx` | in tabella: `sAppCmd` |
| `80804b18` | `OnSetFileType` | 36 | Breve; unica chiamata a `AppSetCurrFileType` | `AppSetCurrFileType` | in tabella: `sAppCmd` |
| `80804b3c` | `OnLoadStringFile` | 60 | Testi: `AppLoadStringFile - %s` | `AppLoadStringFile`, `Printf_B` | in tabella: `sAppCmd` |
| `80804b78` | `OnSetFileName` | 60 | Testi: `OnSetFileName - %s` | `AppSetCurrentFileName`, `Printf_B` | in tabella: `sAppCmd` |
| `80804bb4` | `OnSetCurrentImage` | 36 | Breve; unica chiamata a `AppSetCurrentObject` | `AppSetCurrentObject` | in tabella: `sAppCmd` |
| `80804bd8` | `OnGetCurrentImage` | 44 | Breve; unica chiamata a `AppGetCurrentObject` | `AppGetCurrentObject` | in tabella: `sAppCmd` |
| `80804c04` | `OnRegisterMedia` | 44 | Breve; unica chiamata a `AppMediaRegister` | `AppMediaRegister` | in tabella: `sAppCmd` |
| `80804c30` | `OnGetStorageMediaStatus` | 236 | Testi: `OnGetStorageMediaStatus`, `OnGetStorageMediaGeometry` | `AppMediaGetStatus`, `Printf_B`, `AppMediaGetGeometry` | in tabella: `sAppCmd` |
| `80804d1c` | `OnFormatStorageMedia` | 112 | Testi: `OnFormatStorageMedia - %d` | `AppMediaFormat`, `Printf_B` | in tabella: `sAppCmd` |
| `80804d8c` | `OnSetPath` | 32 | Breve; unica chiamata a `AppSetCurrentPath` | `AppSetCurrentPath` | in tabella: `sAppCmd` |
| `80804dac` | `OnGetFileAttributes` | 148 | Testi: `OnGetFileAttributes - OK` | `AppMediaGetFilePath`, `AppMediaGetCurrentIdFunc`, `AppFileGetAttributes`, `Printf_B` | in tabella: `sAppCmd` |
| `80804e40` | `OnFileOperation` | 96 | Testi: `OnFileOperation FAIL - 0x%x` | `AppFileOperation`, `Printf_B` | in tabella: `sAppCmd` |
| `80804ea0` | `OnGetFirstFileAttributes` | 124 | Testi: `OnGetFirstFileAttributes - OK` | `AppMediaGetCurrentIdFunc`, `AppFileGetAttributes`, `Printf_B` | in tabella: `sAppCmd` |
| `80804f1c` | `OnGetNextFileAttributes` | 124 | Testi: `OnGetFirstFileAttributes - OK` | `AppMediaGetCurrentIdFunc`, `AppFileGetAttributes`, `Printf_B` | in tabella: `sAppCmd` |
| `80804f98` | `OnMountStorageMedia` | 144 | Testi: `OnMountStorageMedia - %d` | `AppMediaMount`, `Printf_B`, `AppMediaSetCurrentId` | in tabella: `sAppCmd` |
| `80805028` | `OnQueryStatus` | 60 |  | `AppGetStatus` | in tabella: `sAppCmd` |
| `80805064` | `OnSetCompressionRatio` | 32 | Breve; unica chiamata a `AppSetCompressionRatio` | `AppSetCompressionRatio` | in tabella: `sAppCmd` |
| `80805084` | `OnSetSequenceLength` | 36 | Breve; unica chiamata a `AppSetCaptureSequence` | `AppSetCaptureSequence` | in tabella: `sAppCmd` |
| `808050a8` | `OnGetSequenceLength` | 44 | Breve; unica chiamata a `AppGetCaptureSequenceLength` | `AppGetCaptureSequenceLength` | in tabella: `sAppCmd` |
| `808050d4` | `OnSetImageExif` | 196 |  | `PoolAllocEx`, `HostClientRead`, `AppSetDbExif`, `PoolFreeEx` | in tabella: `sAppCmd` |
| `80805198` | `OnGetImageAttributes` | 32 | Breve; unica chiamata a `AppGetImageAttributes` | `AppGetImageAttributes` | in tabella: `sAppCmd` |
| `808051b8` | `OnSetCustomQTs` | 88 |  | `HostClientRead`, `AppSetCustomQTs` | in tabella: `sAppCmd` |
| `80805210` | `OnGetImageDateTime` | 32 | Breve; unica chiamata a `AppExifGetDateTime` | `AppExifGetDateTime` | in tabella: `sAppCmd` |
| `80805230` | `OnConfigCapture` | 40 | Breve; unica chiamata a `AppConfigCapture` | `AppConfigCapture` | in tabella: `sAppCmd` |
| `80805258` | `OnConfigMovie` | 36 | Breve; unica chiamata a `AppConfigMovie` | `AppConfigMovie` | in tabella: `sAppCmd` |
| `8080527c` | `OnConfigDramCapture` | 32 | Breve; unica chiamata a `AppConfigDramCapture` | `AppConfigDramCapture` | in tabella: `sAppCmd` |
| `8080529c` | `OnConfirmStore` | 32 | Breve; unica chiamata a `AppConfirmStore` | `AppConfirmStore` | in tabella: `sAppCmd` |
| `808052bc` | `OnGetCaptureStatus` | 40 | Breve; unica chiamata a `AppGetCaptureStatus` | `AppGetCaptureStatus` | in tabella: `sAppCmd` |
| `808052e4` | `OnGetCoachVersion` | 36 | Breve; unica chiamata a `AppGetCoachVersion` | `AppGetCoachVersion` | in tabella: `sAppCmd` |
| `80805308` | `OnGpioSelect` | 44 | Breve; unica chiamata a `AppGpioSelect` | `AppGpioSelect` | in tabella: `sAppCmd` |
| `80805334` | `OnGpioConfig` | 44 | Breve; unica chiamata a `AppGpioConfig` | `AppGpioConfig` | in tabella: `sAppCmd` |
| `80805360` | `OnGpioGet` | 40 | Breve; unica chiamata a `AppGpioGet` | `AppGpioGet` | in tabella: `sAppCmd` |
| `80805388` | `OnGpioSet` | 44 | Breve; unica chiamata a `AppGpioSet` | `AppGpioSet` | in tabella: `sAppCmd` |
| `808053b4` | `OnI2cSend` | 40 | Breve; unica chiamata a `AppSendI2c` | `AppSendI2c` | in tabella: `sAppCmd` |
| `808053dc` | `OnI2cGet` | 36 | Breve; unica chiamata a `AppGetI2c` | `AppGetI2c` | in tabella: `sAppCmd` |
| `80805400` | `OnI2cConfig` | 48 | Breve; unica chiamata a `AppConfigI2CAccess` | `AppConfigI2CAccess` | in tabella: `sAppCmd` |
| `80805430` | `OnI2cWriteBurst` | 40 | Breve; unica chiamata a `AppWriteI2cBurst` | `AppWriteI2cBurst` | in tabella: `sAppCmd` |
| `80805458` | `OnI2cReadBurst` | 12 | Breve; unica chiamata a `AppReadI2cBurst` | `AppReadI2cBurst` | in tabella: `sAppCmd` |
| `80805464` | `OnButtonConfig` | 60 |  | `AppButtonConfig` | in tabella: `sAppCmd` |
| `808054a0` | `OnConfigMemAccess` | 100 | Testi: `OnConfigMemAccess - 0x%X 0x%X 0x%X` | `Printf_B`, `AppConfigMemAccess` | in tabella: `sAppCmd` |
| `80805504` | `OnGetCaptureImageSize` | 8 | Breve; unica chiamata a `AppPcVideoGetCapImgSize` | `AppPcVideoGetCapImgSize` | in tabella: `sAppCmd` |
| `8080550c` | `OnSetUsbMode` | 32 | Breve; unica chiamata a `AppSetUsbMode` | `AppSetUsbMode` | in tabella: `sAppCmd` |
| `8080552c` | `OnUsbConnect` | 32 | Breve; unica chiamata a `AppUsbConnect` | `AppUsbConnect` | in tabella: `sAppCmd` |
| `8080554c` | `OnShowHlRect` | 48 | Breve; unica chiamata a `AppOsdShowHlRect` | `AppOsdShowHlRect` | in tabella: `sAppCmd` |
| `8080557c` | `OnConfigHlRect` | 76 |  | `AppOsdConfigHlRect` | in tabella: `sAppCmd` |
| `808055c8` | `OnSetHlRect` | 68 |  | `AppOsdSetHlRect` | in tabella: `sAppCmd` |
| `8080560c` | `OnSetSensorWindow` | 56 |  | `AppSetSensorWindow` | in tabella: `sAppCmd` |
| `80805644` | `OnSetImageSize` | 40 | Breve; unica chiamata a `AppSetImageSize` | `AppSetImageSize` | in tabella: `sAppCmd` |
| `8080566c` | `OnConfigNin1Mode` | 40 | Breve; unica chiamata a `AppConfigNin1Mode` | `AppConfigNin1Mode` | in tabella: `sAppCmd` |
| `80805694` | `OnSetFormatConvert` | 628 | Chiama tramite puntatore | `AppSetFormatConvert`, `AppImageProcessingCreate`, `AppSetImageProcessing`, `AppSetImageProcessingStillAllModes` | in tabella: `sAppCmd` |
| `80805908` | `OnSetChromaCorrection` | 124 |  | `AppImageProcessingCreate`, `AppSetImageProcessingEnableActiveServer`, `AppSetImageProcessingActiveServer` | in tabella: `sAppCmd` |
| `80805984` | `OnSetChromaEnhancement` | 132 |  | `AppImageProcessingCreate`, `AppSetImageProcessingEnableActiveServer`, `AppSetImageProcessingActiveServer` | in tabella: `sAppCmd` |
| `80805a08` | `AppSetMemMedia` | 1280 | Testi: `FsMediaOpen failed ( 0x%x )`, `FsMediaWrite failed ( 0x%x )`, `FsMediaRead failed ( 0x%x )`. Dati: `sConfigMem`, `sAppMediaParams`, `pbyInternalBuffer.2` +3 | `PoolCallocEx`, `PoolAllocEx`, `_fx_media_open`, `memcpy`, `HostClientRead` +5 | `OnSetMem` |
| `80805f08` | `OnSetMem` | 544 | Testi: `OnSetMem - type 0x%X`, `SetMem (Usb) time: %d uSec, bw: %d MB/s`, `Monitor command: %s`. Dati: `sConfigMem`, `gulChipFreq` | `Printf_B`, `AppSetMemMedia`, `AppSetStatusInfo`, `CPU_FlushDCacheRegion`, `_tx_counter_get` +5 | in tabella: `sAppCmd` |
| `80806128` | `AppGetMemMedia` | 1128 | Testi: `FsMediaOpen failed ( 0x%x )`, `FsMediaRead failed ( 0x%x )`. Dati: `sConfigMem`, `sAppMediaParams`, `pbyInternalBuffer.0` +2 | `PoolAllocEx`, `PoolCallocEx`, `_fx_media_open`, `_fx_media_read`, `memcpy` +4 | `OnGetMem` |
| `80806590` | `OnGetMem` | 452 | Testi: `GetMem (Usb) time: %d uSec, bw: %d MB/s`. Dati: `sConfigMem`, `gulChipFreq` | `AppGetMemMedia`, `AppSetStatusInfo`, `CPU_FlushDCacheRegion`, `_tx_counter_get`, `HostClientWrite` +4 | in tabella: `sAppCmd` |
| `80806754` | `OnXmtThumbnail` | 688 | Testi: `OnXmtThumbnail - %s` | `AppMediaGetCurrentHandle`, `AppGetUsbPhy`, `UsbDeviceGetEpPacketSize`, `AppMediaGetFilePath`, `PoolAllocEx` +9 | in tabella: `sAppCmd` |
| `80806a04` | `OnXmtFile` | 604 | Testi: `byBuffer, OnXmtFile - %s`. Dati: `bUsbTxAbort` | `memset`, `AppMediaGetCurrentHandle`, `AppGetUsbPhy`, `UsbDeviceGetEpPacketSize`, `AppMediaGetFilePath` +10 | in tabella: `sAppCmd` |
| `80806c60` | `OnRcvFile` | 540 | Testi: `byBuffer, OnRcvFile - %s, Status %d` | `AppMediaGetCurrentHandle`, `AppMediaGetFilePath`, `_fx_file_delete`, `_fx_file_create`, `AppSetStatusInfo` +9 | in tabella: `sAppCmd` |
| `80806e7c` | `OnGetImage` | 560 | Dati: `sGetImage` | `_tx_event_flags_get`, `AppGetUsbPhy`, `UsbDeviceGetStatus`, `HostClientWrite`, `_tx_event_flags_set` +3 | in tabella: `sAppCmd` |
| `808070ac` | `OnGetImageExif` | 184 | Dati: `ulGetImageExifCount` | `PoolAllocEx`, `AppGetImageExif`, `HostClientWrite`, `PoolFreeEx` | in tabella: `sAppCmd` |
| `80807164` | `OnGetImageExifReadCount` | 20 | Dati: `ulGetImageExifCount` | — | in tabella: `sAppCmd` |
| `80807178` | `OnLoadFontFile` | 32 | Breve; unica chiamata a `AppLoadFont` | `AppLoadFont` | in tabella: `sAppCmd` |
| `80807198` | `OnConfigCounter` | 124 | Testi: `AppConfigCounter - %d, %d, %d, %d` | `Printf_B`, `AppPwmConfigCounter` | in tabella: `sAppCmd` |
| `80807214` | `OnSetCounter` | 40 | Breve; unica chiamata a `AppPwmSetCounter` | `AppPwmSetCounter` | in tabella: `sAppCmd` |
| `8080723c` | `OnGetVideo` | 36 | Breve; unica chiamata a `Printf_B`. Testi: `On Get Video` | `Printf_B` | in tabella: `sAppCmd` |
| `80807260` | `OnSetPcVideoStreamCfg` | 32 | Breve; unica chiamata a `AppPcVideoSetStreamConfig` | `AppPcVideoSetStreamConfig` | in tabella: `sAppCmd` |
| `80807280` | `OnEditImage` | 100 | Testi: `OnEditImage - %d %d %d %d %d` | `Printf_B`, `AppEditImage` | in tabella: `sAppCmd` |
| `808072e4` | `OnSetStatisticsPattern` | 40 | Breve; unica chiamata a `AppSetStatisticsPattern` | `AppSetStatisticsPattern` | in tabella: `sAppCmd` |
| `8080730c` | `OnSetClock` | 120 | Testi: `OnSetClock - %d %d %d %d %d %d` | `Printf_B`, `AppSetClock` | in tabella: `sAppCmd` |
| `80807384` | `OnGetClock` | 72 |  | `AppGetClock` | in tabella: `sAppCmd` |
| `808073cc` | `OnDisplayWindow` | 64 |  | `AppDisplayWindow` | in tabella: `sAppCmd` |
| `8080740c` | `OnSetBle` | 36 | Breve; unica chiamata a `AppSetBle` | `AppSetBle` | in tabella: `sAppCmd` |
| `80807430` | `OnConfigBlackLevel` | 288 |  | `AppSetBle` | in tabella: `sAppCmd` |
| `80807550` | `OnDpofAddJobRead` | 52 | Dati: `uiDpofOnCmdSharedVariable` | `AppDpofAddJob` | in tabella: `sAppCmd` |
| `80807584` | `OnDpofAddJobWrite` | 20 | Dati: `uiDpofOnCmdSharedVariable` | — | in tabella: `sAppCmd` |
| `80807598` | `OnDpofInit` | 60 |  | `AppDpofInit` | in tabella: `sAppCmd` |
| `808075d4` | `OnDpofReadWriteFile` | 36 | Breve; unica chiamata a `AppDpofReadWriteFile` | `AppDpofReadWriteFile` | in tabella: `sAppCmd` |
| `808075f8` | `OnDpofRelease` | 32 | Breve; unica chiamata a `AppDpofRelease` | `AppDpofRelease` | in tabella: `sAppCmd` |
| `80807618` | `OnDpofRemoveJob` | 36 | Breve; unica chiamata a `AppDpofRemoveJob` | `AppDpofRemoveJob` | in tabella: `sAppCmd` |
| `8080763c` | `OnDpofGetFirstJobInFile` | 48 | Breve; unica chiamata a `AppDpofGetFirstJobInFile` | `AppDpofGetFirstJobInFile` | in tabella: `sAppCmd` |
| `8080766c` | `OnDpofGetNextJobRead` | 44 | Breve; unica chiamata a `AppDpofGetNextJob`. Dati: `uiDpofOnCmdSharedVariable` | `AppDpofGetNextJob` | in tabella: `sAppCmd` |
| `80807698` | `OnDpofGetNextJobWrite` | 20 | Dati: `uiDpofOnCmdSharedVariable` | — | in tabella: `sAppCmd` |
| `808076ac` | `OnDPOFSetHeaderParam` | 48 | Breve; unica chiamata a `AppDpofHeaderParam` | `AppDpofHeaderParam` | in tabella: `sAppCmd` |
| `808076dc` | `OnDPOFGetHeaderParam` | 64 |  | `AppDpofHeaderParam`, `strlen` | in tabella: `sAppCmd` |
| `8080771c` | `OnDpofGetPrevJobRead` | 44 | Breve; unica chiamata a `AppDpofGetPrevJob`. Dati: `uiDpofOnCmdSharedVariable` | `AppDpofGetPrevJob` | in tabella: `sAppCmd` |
| `80807748` | `OnDpofGetPrevJobWrite` | 20 | Dati: `uiDpofOnCmdSharedVariable` | — | in tabella: `sAppCmd` |
| `8080775c` | `OnDpofSetJobParamInt` | 64 |  | `AppDpofSetJobParamInt` | in tabella: `sAppCmd` |
| `8080779c` | `OnDpofGetJobParamIntRead` | 56 | Dati: `uiDpofOnCmdSharedVariable` | `AppDpofGetJobParamInt` | in tabella: `sAppCmd` |
| `808077d4` | `OnDpofGetJobParamIntWrite` | 20 | Dati: `uiDpofOnCmdSharedVariable` | — | in tabella: `sAppCmd` |
| `808077e8` | `OnDpofSetJobParamStr` | 56 |  | `AppDpofSetJobParamStr` | in tabella: `sAppCmd` |
| `80807820` | `OnDpofAddSrcToJobRead` | 64 | Dati: `uiDpofOnCmdSharedVariable` | `AppDpofAddSrcToJob` | in tabella: `sAppCmd` |
| `80807860` | `OnDpofAddSrcToJobWrite` | 20 | Dati: `uiDpofOnCmdSharedVariable` | — | in tabella: `sAppCmd` |
| `80807874` | `OnDpofRemoveSrc` | 40 | Breve; unica chiamata a `AppDpofRemoveSrc` | `AppDpofRemoveSrc` | in tabella: `sAppCmd` |
| `8080789c` | `OnDpofRemoveImage` | 48 | Breve; unica chiamata a `AppDpofRemoveImage` | `AppDpofRemoveImage` | in tabella: `sAppCmd` |
| `808078cc` | `OnDpofGetImageData` | 68 |  | `AppDpofGetImageData` | in tabella: `sAppCmd` |
| `80807910` | `OnDpofSetSrcParam` | 56 |  | `AppDpofSetSrcParam` | in tabella: `sAppCmd` |
| `80807948` | `OnDpofGetFirstSrcRead` | 44 | Breve; unica chiamata a `AppDpofGetFirstSrc`. Dati: `uiDpofOnCmdSharedVariable` | `AppDpofGetFirstSrc` | in tabella: `sAppCmd` |
| `80807974` | `OnDpofGetFirstSrcWrite` | 20 | Dati: `uiDpofOnCmdSharedVariable` | — | in tabella: `sAppCmd` |
| `80807988` | `OnDpofGetNextSrcRead` | 44 | Breve; unica chiamata a `AppDpofGetNextSrc`. Dati: `uiDpofOnCmdSharedVariable` | `AppDpofGetNextSrc` | in tabella: `sAppCmd` |
| `808079b4` | `OnDpofGetNextSrcWrite` | 20 | Dati: `uiDpofOnCmdSharedVariable` | — | in tabella: `sAppCmd` |
| `808079c8` | `OnDpofGetPrevSrcRead` | 44 | Breve; unica chiamata a `AppDpofGetPrevSrc`. Dati: `uiDpofOnCmdSharedVariable` | `AppDpofGetPrevSrc` | in tabella: `sAppCmd` |
| `808079f4` | `OnDpofGetPrevSrcWrite` | 20 | Dati: `uiDpofOnCmdSharedVariable` | — | in tabella: `sAppCmd` |
| `80807a08` | `OnDpofGetJobParamStr` | 60 |  | `AppDpofGetJobParamStr`, `strlen` | in tabella: `sAppCmd` |
| `80807a44` | `OnDpofGetSrcParam` | 60 |  | `AppDpofGetSrcParam`, `strlen` | in tabella: `sAppCmd` |
| `80807a80` | `OnDpofIsContImageRead` | 76 | Dati: `uiDpofOnCmdSharedVariable` | `AppDpofIsContainsImage` | in tabella: `sAppCmd` |
| `80807acc` | `OnDpofIsContImageWrite` | 20 | Dati: `uiDpofOnCmdSharedVariable` | — | in tabella: `sAppCmd` |
| `80807ae0` | `OnGetDramImgParams` | 48 | Breve; unica chiamata a `AppGetDramImgParams` | `AppGetDramImgParams` | in tabella: `sAppCmd` |
| `80807b10` | `OnPowerOff` | 32 | Breve; unica chiamata a `ApsPowerOff` | `ApsPowerOff` | in tabella: `sAppCmd` |
| `80807b30` | `OnTuneDisplay` | 40 | Breve; unica chiamata a `AppTuneDisplay` | `AppTuneDisplay` | in tabella: `sAppCmd` |
| `80807b58` | `OnUpgradeFlashFromCard` | 32 | **Avvia la scrittura del firmware dalla scheda**. Breve; unica chiamata a `AppUpgradeFlashFromCard` | `AppUpgradeFlashFromCard` | in tabella: `sAppCmd` |
| `80807b78` | `OnSetCcd` | 172 |  | `PoolAllocEx`, `HostClientRead`, `AppSetCcd`, `PoolFreeEx` | in tabella: `sAppCmd` |

## Tra Zcam/Zagents/Agents/Common/OnCmd.c e Zcam/Zagents/Agents/Ptp/Standard/PtpStandardUtil.c

8 funzioni, da `80807c24` a `80807d84`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80807c24` | `OnBeep` | 40 | Breve; unica chiamata a `AppBeep` | `AppBeep` | in tabella: `sAppCmd` |
| `80807c4c` | `OnGetAudioOverUsbCaps` | 8 | Breve; unica chiamata a `AppGetAudioOverUsbCaps` | `AppGetAudioOverUsbCaps` | in tabella: `sAppCmd` |
| `80807c54` | `OnSetEmulationParams` | 72 |  | `HostClientRead`, `AppSetEmulationParams` | in tabella: `sAppCmd` |
| `80807c9c` | `OnSetImageProcessing` | 72 |  | `HostClientRead`, `AppSetImageProcessing` | in tabella: `sAppCmd` |
| `80807ce4` | `OnSetImageProcessingEnable` | 44 | Breve; unica chiamata a `AppSetImageProcessingEnable` | `AppSetImageProcessingEnable` | in tabella: `sAppCmd` |
| `80807d10` | `OnStatisticsEnable` | 44 | Breve; unica chiamata a `AppStatisticsEnable` | `AppStatisticsEnable` | in tabella: `sAppCmd` |
| `80807d3c` | `OnSetStatistics` | 72 |  | `HostClientRead`, `AppSetStatistics` | in tabella: `sAppCmd` |
| `80807d84` | `OnSetStatisticsGeometry` | 48 | Breve; unica chiamata a `AppSetStatisticsGeometry` | `AppSetStatisticsGeometry` | in tabella: `sAppCmd` |
