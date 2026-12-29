# USB, PTP and printing: functions, part 2 of 4

[Home](../README.md) · [USB, PTP and printing](README.md) · [previous](funzioni-01.md) · [next](funzioni-03.md)

## Between Coach/OpenFW/10p/HcePtp.c and Coach/OpenFW/10p/HcePtpPacket.c

42 functions, `80703b00` to `80703fb8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80703b00` | `HcePtpSendObjectInfo` | 8 | Empty: does nothing | — | — |
| `80703b08` | `HcePtpDbInit` | 60 |  | `I43_GetUsbMode`, `MtpExtDBInit` | `PtpDbReinit` |
| `80703b44` | `HcePtpDBDestroy` | 60 |  | `I43_GetUsbMode`, `MtpExtDBFini` | `PtpDbDestroy` |
| `80703b80` | `HcePtpExit` | 88 |  | `I43_GetUsbMode`, `DestroyPtpDevice`, `HceMtpExit` | `PtpUsbAgent` |
| `80703bd8` | `HcePtpInit` | 88 |  | `I43_GetUsbMode`, `InitPtpDevice`, `HceMtpInit` | `PtpInit`, `PtpMultiInit` |
| `80703c30` | `HcePtpIsMediaWriteProtected` | 8 | Always returns 0 | — | `PtpDeleteObjectHandler`, `PtpDbInitDcf` |
| `80703c38` | `HcePtpOperationHasDataPhase` | 8 | Always returns 0 | — | `PtpOperationHasDataPhase` |
| `80703c40` | `HcePtpVerifyDeleteObject` | 8 | Always returns 1 | — | `PtpDbDestroy` |
| `80703c48` | `HcePtpVendorDevicePropHandler` | 16 |  | — | — |
| `80703c58` | `HceIsDeviceBusy` | 8 | Always returns 0 | — | `PtpResponder`, `PtpFormatStoreHandler` |
| `80703c60` | `HcePtpPowerDown` | 8 | Empty: does nothing | — | — |
| `80703c68` | `HcePtpMediaFormatCb` | 76 |  | `I43_FormatStorageMedia`, `I43_MountStorageMedia` | `PtpFormatStoreHandler` |
| `80703cb4` | `HceIsPtpMediaWriteProtected` | 8 | Always returns 0 | — | — |
| `80703cbc` | `HceGetNewImagePath` | 8 | Always returns 0 | — | — |
| `80703cc4` | `HcePtpNewObjectAdded` | 8 | Empty: does nothing | — | — |
| `80703ccc` | `HcePtpGetNewFileName` | 8 | Always returns 0 | — | — |
| `80703cd4` | `HceDirectoryCreated` | 16 | Short; only call is to `Printf_B`. Texts: `New dir created %s` | `Printf_B` | — |
| `80703ce4` | `HcePtpBuildFileDataBase` | 8 | Empty: does nothing | — | — |
| `80703cec` | `HcePtpFileDataBaseBuilt` | 8 | Empty: does nothing | — | — |
| `80703cf4` | `HcePtpCloseFileDataBase` | 8 | Empty: does nothing | — | — |
| `80703cfc` | `HceMovEmptyFrameHandler` | 8 | Always returns 1 | — | — |
| `80703d04` | `HceSkipStatHandler` | 8 | Always returns 1 | — | — |
| `80703d0c` | `HceCBHmPccFinished` | 8 | Empty: does nothing | — | — |
| `80703d14` | `HceCBSpWriteFalse` | 8 | Empty: does nothing | — | — |
| `80703d1c` | `HceGetFreeImageCount` | 8 | Always returns 0 | — | — |
| `80703d24` | `HceCBPtpFileAccess` | 8 | Empty: does nothing | — | — |
| `80703d2c` | `HcePtpDetectCardStatus` | 8 | Always returns 1 | — | — |
| `80703d34` | `HcePtpObjectDeleted` | 40 | Short; only call is to `Printf_B`. Texts: `HCE Ptp Obj Deleted %s` | `Printf_B` | `PtpDbPhysicallyDeleteObject` |
| `80703d5c` | `HcePtpIsStallAllowed` | 8 | Always returns 1 | — | `PtpReportError`, `PtpEPControlListener` |
| `80703d64` | `HcePtpMediaRemountRequest` | 60 |  | `I43_DisMountStorageMedia`, `I43_MountStorageMedia` | `PtpDbInitDcf` |
| `80703da0` | `HcePtpIsDbInitialized` | 8 | Always returns 0 | — | `PtpOpenSessionHandler` |
| `80703da8` | `HcePtpDbRemoveObj` | 116 |  | `I43_GetUsbMode`, `MtpDbRemoveObj` | `PtpDbPhysicallyDeleteObject` |
| `80703e1c` | `HcePtpIsMediaLogicallyAvailable` | 8 | Always returns 1 | — | `SetObjectProtection`, `PtpGetStorageIDsHandler`, `PtpGetNumObjectsHandler`, `PtpGetObjectHandlesHandler`, `PtpSendObjectInfoHandler` +4 |
| `80703e24` | `HcePtpValidateSendObjectInfoDataSet` | 8 | Always returns 0 | — | `PtpSendObjectInfoHandler` |
| `80703e2c` | `HcePtpValidateSendObjectInfoFilePath` | 8 | Always returns 0 | — | `PtpSendObjectInfoHandler` |
| `80703e34` | `initList` | 20 |  | — | `InitDeviceStores`, `GetObjectPropertyList`, `addStoreMtpDevice`, `__addObjMtpStore`, `initMtpObjPropDesc` +3 |
| `80703e48` | `__appendNode` | 92 |  | — | `addStoreMtpDevice`, `__addObjMtpStore`, `__addPropValueMtpObj`, `appendMtpObjPropList`, `addEnumValueObjPropDescByPtr` +1 |
| `80703ea4` | `__removeNode` | 136 |  | — | — |
| `80703f2c` | `enumerateObjectsMtpStore` | 8 | Always returns 0 | — | — |
| `80703f34` | `__findStore` | 60 |  | — | `addStoreMtpDevice`, `getObjRef`, `getObjPropValue`, `pGetStoreInfo`, `updateObjRef` +2 |
| `80703f70` | `__findObj` | 72 |  | — | `getObjRef`, `getObjPropValue`, `__addObjMtpStore` |
| `80703fb8` | `__findPropValue` | 76 |  | — | `getObjPropValue`, `__addPropValueMtpObj` |

## Coach/OpenFW/10p/HcePtpPacket.c

75 functions, `80704004` to `807073d4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80704004` | `addStoreMtpDevice` | 296 |  | `__findStore`, `PoolAllocEx`, `initList`, `__appendNode`, `PoolFreeEx` | `InitDeviceStores` |
| `8070412c` | `getObjRef` | 92 |  | `__findStore`, `__findObj` | `GetObjectRef` |
| `80704188` | `getObjPropValue` | 104 |  | `__findStore`, `__findObj`, `__findPropValue` | `GetObjectPropertyValue` |
| `807041f0` | `deinitPtpData` | 92 |  | `PoolFreeEx` | `MtpGetObjectRefHandle`, `MtpGetObjectPropsSupportedHandle`, `deInitStoreInfo`, `copyPtpData`, `updateObjRef` +1 |
| `8070424c` | `deInitStoreInfo` | 52 |  | `deinitPtpData` | `PtpGetStorageInfoHandle`, `GetStorageInfo`, `destroyStore` |
| `80704280` | `pGetStoreInfo` | 40 | Short; only call is to `__findStore` | `__findStore` | `getStoreInfo` |
| `807042a8` | `__initPtpData` | 228 | Calls through a pointer | `PoolAllocEx` | `initPtpData`, `allocPtpData`, `__growPtpData` |
| `8070438c` | `initPtpData` | 8 | Short; only call is to `__initPtpData` | `__initPtpData` | `MtpGetObjectRefHandle`, `InitDeviceStores`, `__addObjMtpStore`, `getStoreInfo`, `getObjectSuppoprtedObjectProperty` |
| `80704394` | `__addObjMtpStore` | 252 |  | `__findObj`, `PoolAllocEx`, `initList`, `initPtpData`, `__appendNode` +1 | `updateObjRef`, `updateObjPropValue` |
| `80704490` | `allocPtpData` | 116 |  | `PoolAllocEx`, `__initPtpData` | `setSDataByPtr`, `copySData`, `setRegExDesc` |
| `80704504` | `packPtpData` | 264 | Calls through a pointer | `memcpy` | `MtpGetObjectRefHandle`, `MtpGetObjectPropsSupportedHandle`, `packSData`, `packMtpObjPropDesc`, `packMtpDevPropDesc` +2 |
| `8070460c` | `sizeInBytesPtpData` | 112 | Calls through a pointer | — | `MtpGetObjectRefHandle`, `MtpGetObjectPropsSupportedHandle`, `sizeInBytesSData`, `sizeInBytesMtpObjPropDesc`, `packMtpObjPropDesc` +4 |
| `8070467c` | `GetUnitSizeByPTPDataType` | 164 |  | — | `sizeInBytesSData`, `packSData`, `initMtpObjPropDesc`, `setSDataByPtr`, `copySData` +1 |
| `80704720` | `sizeInBytesSData` | 32 |  | `GetUnitSizeByPTPDataType`, `sizeInBytesPtpData` | `sizeInBytesMtpObjPropDesc`, `packMtpObjPropDesc`, `sizeInBytesMtpObjPropValue`, `sizeInBytesMtpDevPropValue`, `sizeInBytesMtpDevPropDesc` +1 |
| `80704740` | `packSData` | 136 |  | `packPtpData`, `GetUnitSizeByPTPDataType`, `memcpy` | `packMtpObjPropDesc`, `packMtpObjPropValue`, `packMtpDevPropValue`, `packMtpDevPropDesc` |
| `807047c8` | `__growPtpData` | 248 | Calls through a pointer | `PoolReallocEx`, `__initPtpData` | `appendElementPtpDataByPtr`, `growPtpData` |
| `807048c0` | `appendElementPtpDataByPtr` | 448 | Calls through a pointer | `__growPtpData` | `InitDeviceStores`, `copyPtpData`, `updateObjRef`, `setSDataByPtr`, `setRegExDesc` +1 |
| `80704a80` | `copyPtpData` | 132 |  | `deinitPtpData`, `appendElementPtpDataByPtr` | `GetObjectRef`, `getStoreInfo`, `copySData` |
| `80704b04` | `getStoreInfo` | 192 |  | `pGetStoreInfo`, `initPtpData`, `copyPtpData` | `GetStorageInfo` |
| `80704bc4` | `updateObjRef` | 192 |  | `__findStore`, `__addObjMtpStore`, `deinitPtpData`, `appendElementPtpDataByPtr` | `SetObjectRef` |
| `80704c84` | `growPtpData` | 28 | Short; only call is to `__growPtpData` | `__growPtpData` | — |
| `80704ca0` | `destroyPtpData` | 168 |  | `PoolFreeEx` | `setSDataByPtr`, `deinitSData`, `setRegExDesc`, `deInitMtpObjPropDesc` |
| `80704d48` | `initSData` | 32 |  | — | `initMtpObjPropDesc`, `initMtpDevPropDesc`, `addEnumValueObjPropDescByPtr` |
| `80704d68` | `initMtpObjPropDesc` | 256 |  | `initSData`, `GetUnitSizeByPTPDataType`, `initList` | `initMtpObjTypePropDesc` |
| `80704e68` | `setSDataByPtr` | 308 |  | `GetUnitSizeByPTPDataType`, `destroyPtpData`, `allocPtpData`, `appendElementPtpDataByPtr`, `memcpy` +1 | `setObjPropValuebyPtr`, `setDefaultValueObjPropDescByPtr`, `setDefaultValueDevPropDescByPtr`, `setDevPropValuebyPtr`, `addEnumValueObjPropDescByPtr` |
| `80704f9c` | `setObjPropValuebyPtr` | 32 | Short; only call is to `setSDataByPtr` | `setSDataByPtr` | `GetObjectPropertyValueImageExif`, `GetObjectPropertyValueAvi`, `GetObjectPropertyValueWav`, `GetObjectPropertyValue`, `updateObjPropValue` |
| `80704fbc` | `copySData` | 236 |  | `allocPtpData`, `copyPtpData`, `GetUnitSizeByPTPDataType`, `memcpy` | `initMtpObjPropValue`, `copyMtpObjPropValue` |
| `807050a8` | `deinitSData` | 76 |  | `destroyPtpData` | `deinitMtpObjPropValue`, `destroyEnumData`, `deInitMtpObjPropDesc`, `deInitMtpDevPropDesc`, `destroyObjectPropQuad` |
| `807050f4` | `setDefaultValueObjPropDescByPtr` | 28 | Short; only call is to `setSDataByPtr` | `setSDataByPtr` | `setObjTypePropDescDefaultValuebyPtr` |
| `80705110` | `setRegExDesc` | 244 |  | `allocPtpData`, `wcslen`, `appendElementPtpDataByPtr`, `destroyPtpData` | `setObjTypePropDescFormValuebyPtr` |
| `80705204` | `sizeInBytesMtpObjPropDesc` | 380 |  | `sizeInBytesSData`, `sizeInBytesPtpData` | `MtpGetObjectPropDescHandle`, `packMtpObjPropDesc` |
| `80705380` | `packMtpObjPropDesc` | 784 |  | `sizeInBytesMtpObjPropDesc`, `memcpy`, `sizeInBytesSData`, `packSData`, `sizeInBytesPtpData` +1 | `MtpGetObjectPropDescHandle` |
| `80705690` | `sizeInBytesMtpObjPropValue` | 28 |  | `sizeInBytesSData` | `MtpGetObjectPropValueHandle`, `packMtpObjPropValue` |
| `807056ac` | `packMtpObjPropValue` | 164 |  | `sizeInBytesMtpObjPropValue`, `packSData` | `MtpGetObjectPropValueHandle` |
| `80705750` | `initMtpObjPropValue` | 28 | Short; only call is to `copySData` | `copySData` | `GetObjectPropertyValue`, `allocMtpObjPropValue` |
| `8070576c` | `allocMtpObjPropValue` | 100 |  | `PoolAllocEx`, `initMtpObjPropValue` | `__addPropValueMtpObj` |
| `807057d0` | `__addPropValueMtpObj` | 212 |  | `__findPropValue`, `PoolAllocEx`, `allocMtpObjPropValue`, `__appendNode`, `PoolFreeEx` | `updateObjPropValue` |
| `807058a4` | `updateObjPropValue` | 232 |  | `__findStore`, `__addObjMtpStore`, `__addPropValueMtpObj`, `setObjPropValuebyPtr` | `SetObjectProtection`, `updateObjPropValuebyReqData` |
| `8070598c` | `updateObjPropValuebyReqData` | 448 |  | `updateObjPropValue`, `PoolFreeEx`, `PoolAllocEx`, `memcpy` | `SetObjectPropertyValue` |
| `80705b4c` | `copyMtpObjPropValue` | 32 | Short; only call is to `copySData` | `copySData` | `GetObjectPropertyValue` |
| `80705b6c` | `deinitMtpObjPropValue` | 16 | Short; only call is to `deinitSData` | `deinitSData` | `MtpGetObjectPropValueHandle`, `destroyMtpObjPropValue` |
| `80705b7c` | `destroyMtpObjPropValue` | 56 |  | `deinitMtpObjPropValue`, `PoolFreeEx` | `destroyObj` |
| `80705bb4` | `destroyObj` | 208 | Texts: `########%s`, `destroyObj` | `deinitPtpData`, `PoolFreeEx`, `destroyMtpObjPropValue`, `Printf_B` | `destroyObjsInStore` |
| `80705c84` | `destroyObjsInStore` | 344 |  | `destroyObj`, `PoolFreeEx` | `destroyStore`, `removeObjectInStore` |
| `80705ddc` | `destroyStore` | 96 | Texts: `########%s`, `destroyStore` | `destroyObjsInStore`, `deInitStoreInfo`, `PoolFreeEx`, `Printf_B` | `destroyStoreInDevice` |
| `80705e3c` | `destroyStoreInDevice` | 344 |  | `destroyStore`, `PoolFreeEx` | `MtpExtDBFini` |
| `80705f94` | `destroyEnumData` | 72 |  | `deinitSData`, `PoolFreeEx` | `deInitMtpObjPropDesc`, `deInitMtpDevPropDesc` |
| `80705fdc` | `deInitMtpObjPropDesc` | 336 |  | `deinitSData`, `destroyPtpData`, `PoolFreeEx`, `destroyEnumData` | `destroyMtpObjPropDesc` |
| `8070612c` | `initMtpDevPropDesc` | 112 |  | `initSData`, `GetUnitSizeByPTPDataType`, `initList` | `InitDevicePropertiesMtpDevice` |
| `8070619c` | `setDefaultValueDevPropDescByPtr` | 28 | Short; only call is to `setSDataByPtr` | `setSDataByPtr` | `InitDevicePropertiesMtpDevice` |
| `807061b8` | `setDevPropValuebyPtr` | 28 | Short; only call is to `setSDataByPtr` | `setSDataByPtr` | `InitDevicePropertiesMtpDevice`, `setDevPropValuebyReqData` |
| `807061d4` | `setDevPropValuebyReqData` | 396 |  | `setDevPropValuebyPtr`, `PoolFreeEx`, `PoolAllocEx`, `memcpy` | `SetMtpDevicePropValue` |
| `80706360` | `sizeInBytesMtpDevPropValue` | 24 |  | `sizeInBytesSData` | `PtpGetDevicePropValueHandle`, `packMtpDevPropValue` |
| `80706378` | `sizeInBytesMtpDevPropDesc` | 320 |  | `sizeInBytesSData` | `PtpGetDevicePropDescHandle`, `packMtpDevPropDesc` |
| `807064b8` | `packMtpDevPropValue` | 160 |  | `sizeInBytesMtpDevPropValue`, `packSData` | `PtpGetDevicePropValueHandle` |
| `80706558` | `packMtpDevPropDesc` | 684 |  | `sizeInBytesMtpDevPropDesc`, `memcpy`, `sizeInBytesSData`, `packSData`, `sizeInBytesPtpData` +1 | `PtpGetDevicePropDescHandle` |
| `80706804` | `pGetMtpDevPropDesc` | 52 | Data: `DEVICE_PROPERTY_LIST` | — | `SetMtpDevicePropValue`, `getMtpDevPropDesc` |
| `80706838` | `getMtpDevPropDesc` | 132 |  | `pGetMtpDevPropDesc` | `PtpGetDevicePropDescHandle`, `PtpGetDevicePropValueHandle` |
| `807068bc` | `deInitMtpDevPropDesc` | 252 |  | `deinitSData`, `PoolFreeEx`, `destroyEnumData` | `DestroyDevicePropertiesMtpDevice` |
| `807069b8` | `sizeInBytesMtpObjPropList` | 68 |  | — | `MtpGetObjectPropListHandle`, `packMtpObjPropList` |
| `807069fc` | `packMtpObjPropList` | 408 |  | `sizeInBytesMtpObjPropList`, `memcpy`, `packPtpData` | `MtpGetObjectPropListHandle` |
| `80706b94` | `appendMtpObjPropList` | 448 |  | `PoolAllocEx`, `__appendNode`, `memcpy`, `sizeInBytesPtpData` | `AppendObjPropList` |
| `80706d54` | `destroyObjectPropQuad` | 84 |  | `deinitSData`, `PoolFreeEx` | `deinitMtpObjPropList` |
| `80706da8` | `deinitMtpObjPropList` | 164 |  | `PoolFreeEx`, `destroyObjectPropQuad` | `MtpGetObjectPropListHandle` |
| `80706e4c` | `countMtpObjPropList` | 20 |  | — | — |
| `80706e60` | `addEnumValueObjPropDescByPtr` | 336 |  | `PoolAllocEx`, `initSData`, `setSDataByPtr`, `__appendNode`, `PoolFreeEx` | `setObjTypePropDescFormValuebyPtr` |
| `80706fb0` | `sizeInBytesStorageInfo` | 64 |  | `sizeInBytesPtpData` | `PtpGetStorageInfoHandle`, `packStorageInfo` |
| `80706ff0` | `packStorageInfo` | 296 |  | `sizeInBytesStorageInfo`, `sizeInBytesPtpData`, `packPtpData` | `PtpGetStorageInfoHandle` |
| `80707118` | `createMtpObjTypePropDescList` | 120 | Data: `pObjTypePropDescList` | `PoolAllocEx`, `initList` | `InitSupportedPropertiesMtpObject` |
| `80707190` | `destroyMtpObjPropDesc` | 56 |  | `deInitMtpObjPropDesc`, `PoolFreeEx` | `destroyMtpObjPropDescList` |
| `807071c8` | `destroyMtpObjPropDescList` | 172 |  | `PoolFreeEx`, `destroyMtpObjPropDesc` | `destroyMtpObjTypePropDescList` |
| `80707274` | `destroyMtpObjTypePropDescList` | 216 | Data: `pObjTypePropDescList` | `PoolFreeEx`, `destroyMtpObjPropDescList` | `MtpExtDBFini` |
| `8070734c` | `__findFormatMtpObjPropDescList` | 68 |  | — | `initMtpObjTypePropDesc`, `pGetMtpObjPropDesc`, `pGetMtpObjectPropDescList`, `getObjectSuppoprtedObjectProperty` |
| `80707390` | `__findFormatMtpObjPropDesc` | 68 |  | — | `initMtpObjTypePropDesc`, `pGetMtpObjPropDesc` |
| `807073d4` | `initMtpObjTypePropDesc` | 496 | Data: `pObjTypePropDescList` | `__findFormatMtpObjPropDescList`, `__findFormatMtpObjPropDesc`, `PoolAllocEx`, `initMtpObjPropDesc`, `__appendNode` +2 | `InitBasicMtpObjProperties`, `InitSupportedPropertiesMtpObject` |

## Between Coach/OpenFW/10p/HcePtpPacket.c and Coach/OpenFW/10p/HceUfi.c

7 functions, `807075c4` to `80707824`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807075c4` | `pGetMtpObjPropDesc` | 80 | Data: `pObjTypePropDescList` | `__findFormatMtpObjPropDescList`, `__findFormatMtpObjPropDesc` | `MtpGetObjectPropDescHandle`, `SetObjectProtection`, `GetObjectPropertyValue`, `SetObjectPropertyValue`, `setObjTypePropDescDefaultValuebyPtr` +1 |
| `80707614` | `pGetMtpObjectPropDescList` | 16 | Short; only call is to `__findFormatMtpObjPropDescList`. Data: `pObjTypePropDescList` | `__findFormatMtpObjPropDescList` | `GetObjectPropertyList` |
| `80707624` | `appendPropIDFromObjPropDesc` | 20 | Short; only call is to `appendElementPtpDataByPtr` | `appendElementPtpDataByPtr` | `getObjectSuppoprtedObjectProperty` |
| `80707638` | `getObjectSuppoprtedObjectProperty` | 144 | Data: `pObjTypePropDescList` | `initPtpData`, `__findFormatMtpObjPropDescList`, `appendPropIDFromObjPropDesc` | `MtpGetObjectPropsSupportedHandle` |
| `807076c8` | `setObjTypePropDescDefaultValuebyPtr` | 100 |  | `pGetMtpObjPropDesc`, `setDefaultValueObjPropDescByPtr` | `InitBasicMtpObjProperties`, `InitSupportedPropertiesMtpObject` |
| `8070772c` | `setObjTypePropDescFormValuebyPtr` | 248 |  | `pGetMtpObjPropDesc`, `addEnumValueObjPropDescByPtr`, `setRegExDesc` | `InitBasicMtpObjProperties`, `InitSupportedPropertiesMtpObject` |
| `80707824` | `removeObjectInStore` | 84 |  | `__findStore`, `destroyObjsInStore` | `MtpDbRemoveObj` |

## Coach/OpenFW/10p/HceUfi.c

1 function, `80707878` to `80707878`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80707878` | `Built_in_PC_SW` | 912 | Texts: `C:\cd.iso`, `d.iso`, `I43_RegisterMsMlunMedia fail` +9. Data: `pbyCDBuffer`, `ulCDSectorsNum`, `uiCDLunNum` +1 | `M_DrawErrorMsg`, `I43_UsbConnect`, `I43_SetParam`, `I43_RegisterMsMlunMedia`, `Printf_B` +12 | `ConnectComputer`, `HCE_PCConstructor`, `ui_pictbridge_popup_connecting_usb` |

## Mass storage

6 functions, `80707c08` to `80707f90`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80707c08` | `LBAToMSF` | 112 |  | — | `HceUsbMSCustomAction` |
| `80707c78` | `HceUsbMSCutomValidateOpCode` | 108 | Data: `TheUfiCmd` | — | `UfiCmdHandler` |
| `80707ce4` | `HceUsbMSCustomAction` | 552 | Data: `TheUfiCmd`, `ulCDSectorsNum` | `LBAToMSF` | `UfiCmdHandler` |
| `80707f0c` | `HceUfiInquiryManipulation` | 40 | Data: `uiCDLunNum` | — | `UfiCmdHandler` |
| `80707f34` | `HceUfiReadHandler` | 92 | Data: `pbyCDBuffer` | `memcpy` | `UfiCmdHandler` |
| `80707f90` | `HceUfiWriteHandler` | 8 | Always returns 0 | — | `UfiCmdHandler` |

## Zcam/Zagents/Agents/Ptp/Standard/PtpStandard.c

15 functions, `807e9838` to `807eacdc`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807e9838` | `PtpSendNonDataContainer` | 388 | Texts: `Sent bytes (nonData):` | `PoolAllocEx`, `memcpy`, `AppGetUsbPhy`, `UsbDeviceWrite`, `UsbDeviceGetEpPacketSize` +2 | `PtpReportError`, `PtpResponder`, `PtpEventSender` |
| `807e99bc` | `PtpUsbDeviceReadUncached` | 208 |  | `PoolAllocEx`, `AppGetUsbPhy`, `UsbDeviceRead`, `memcpy`, `PoolFreeEx` | `PtpStreamGetData`, `PtpHceMultiDataPhaseHandle`, `PtpResponder`, `PtpEPBulkListener`, `PtpSendObjectHandler` |
| `807e9a8c` | `PtpStartStreamer` | 180 | Texts: `PtpStreamGetData`, `PtpStreamSendData`. Data: `psPtpStreamInfo`, `bTransactionCancelled` | `OsThreadCreateEx` | `PtpGetObjectHandler`, `PtpSendObjectHandler` |
| `807e9b40` | `PtpEndStreamer` | 44 | Data: `psPtpStreamInfo`, `bTransactionCancelled` | — | `PtpGetObjectHandler`, `PtpSendObjectHandler` |
| `807e9b6c` | `PtpCreateStreamQueues` | 140 | Texts: `PtpTransceiver`, `PtpHandler` | `PoolAllocEx`, `_tx_queue_create` | `PtpGetObjectHandler`, `PtpSendObjectHandler` |
| `807e9bf8` | `PtpDeleteStreamQueues` | 68 |  | `_tx_queue_delete`, `PoolFreeEx` | `PtpGetObjectHandler`, `PtpSendObjectHandler` |
| `807e9c3c` | `PtpCancelStream` | 28 | Data: `psPtpStreamInfo` | — | — |
| `807e9c58` | `Printf_PTP` | 64 | Data: `bPTPPrintfEnable` | `Printf_B` | `PtpStreamSendData`, `PtpStreamGetData`, `PtpSendDataContainer`, `PtpUsbAgent`, `PtpReportError` +24 |
| `807e9c98` | `PtpStreamSendData` | 924 | Texts: `Total Transfer time: %d ms => %.2f MB/s`, `Transmission error!` | `PoolAllocEx`, `_tx_queue_send`, `_tx_counter_get`, `_tx_queue_receive`, `AppGetUsbPhy` +8 | via pointer: `PtpStartStreamer` |
| `807ea034` | `PtpStreamGetData` | 892 | Texts: `Total Transfer time: %d ms => %.2f MB/s`, `Transmitter Error!` | `PoolAllocEx`, `_tx_queue_send`, `_tx_counter_get`, `_tx_queue_receive`, `PtpUsbDeviceReadUncached` +6 | via pointer: `PtpStartStreamer` |
| `807ea3b0` | `PtpSendDataContainer` | 432 | Texts: `Sent bytes (Data):`, `Send bytes (Data) length %d` | `PoolAllocEx`, `memcpy`, `AppGetUsbPhy`, `UsbDeviceWrite`, `PoolFreeEx` +3 | `PtpResponder`, `PtpGetObjectHandler` |
| `807ea560` | `PtpUsbAgent` | 852 | Texts: `Vendor listener`, `Bulk listener`, `PTP: Device Closed Event` +2. Data: `uiPtpState`, `sPtpSessionData` | `AppGetUsbPhy`, `UsbRegisterReadSetupTransfers`, `UsbDeviceWaitEvent`, `PtpIsDisconnected`, `OsThreadCreateEx` +14 | via pointer: `PtpInit` |
| `807ea8b4` | `PtpReportError` | 308 | Texts: `Report error command %X Errcode  %X` | `Printf_PTP`, `PtpOperationHasDataPhase`, `PtpSendNonDataContainer`, `HcePtpIsStallAllowed`, `PtpSetStatus` +2 | `PtpResponder` |
| `807ea9e8` | `PtpHceMultiDataPhaseHandle` | 756 | Texts: `PTP - could not write data phase...`, `PTP - could not read data phase...` | `PoolFreeEx`, `ApsPipeReceive`, `AppGetUsbPhy`, `UsbDeviceWrite`, `Printf_PTP` +3 | `PtpResponder` |
| `807eacdc` | `PtpResponder` | 2924 | Texts: `Invalid container type !`, `PTP: got request - 0x%X. Params:`, `PtpIsTransactionIdValid curr Id(0x%x), req(0x%x)…` +9. Data: `uiPtpState`, `sPtpSessionData`, `bTransactionCancelled` +1 | `Printf_PTP`, `PtpSetStatus`, `PtpIsDisconnected`, `HceIsDeviceBusy`, `PtpGetCurrOpStatus` +18 | `PtpEPBulkListener` |

## Between Zcam/Zagents/Agents/Ptp/Standard/PtpStandard.c and Zcam/Zagents/Agents/Ptp/Standard/PtpStandardVendor.c

9 functions, `807eb848` to `807ebec4`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807eb848` | `PtpEPBulkListener` | 340 | Texts: `ERROR. Read-usb failed!`, `Ptp received msg on BULK. Header:`, `Ptp - responder error!` | `PtpUsbDeviceReadUncached`, `AppGetUsbPhy`, `UsbDeviceGetTransferStatus`, `Printf_PTP`, `DpsSendHostMsg` +3 | via pointer: `PtpUsbAgent`, `PtpMultiConfig` |
| `807eb99c` | `PtpFilenameToType` | 340 | Texts: `MOV`. Data: `sExtensions` | `strupr`, `strlen`, `strcmp`, `AppDcfGetFileType`, `strchr` +1 | `PtpSendObjectInfoHandler`, `PtpSendObjectHandler`, `PtpDbSetObjectAttributes`, `PtpDbInitDcf` |
| `807ebaf0` | `PtpAddExtension` | 172 | Data: `sExtensions` | `strncpy`, `strupr` | `PtpInit`, `PtpMultiInit`, `AppPtpRegisterExtension` |
| `807ebb9c` | `PtpInit` | 236 | Texts: `DPS`, `MRK`, `JPG` +4 | `HcePtpInit`, `PtpHandlersInit`, `PtpDbPreInit`, `ApsPipeOpen`, `PtpAddExtension` +1 | `AgentPtpInit` |
| `807ebc88` | `PtpSetUsbMaxDataLen` | 16 | Data: `ulPtpUsbMaxDataLen` | — | `AppSetParamLong` |
| `807ebc98` | `PtpGetUsbMaxDataLen` | 12 | Returns `ulPtpUsbMaxDataLen` | — | `PtpSendObjectHandler` |
| `807ebca4` | `PtpMultiInit` | 172 | Texts: `DPS`, `MRK`, `JPG` +3 | `HcePtpInit`, `PtpHandlersInit`, `ApsPipeOpen`, `PtpAddExtension` | via pointer: `MultiAddConfiguration` |
| `807ebd50` | `PtpMultiConfig` | 372 | Texts: `Bulk listener`, `Control listener`. Data: `sPtpSessionData`, `uiPtpState`, `PtpEPBulkListener` | `AppGetUsbPhy`, `UsbDeviceEpClose`, `UsbDeviceEpOpen`, `OsThreadCreateDynamic`, `PtpEventManagerInit` +1 | via pointer: `MultiAddConfiguration` |
| `807ebec4` | `PtpMultiDisconnect` | 56 | Texts: `PTP: Disconnect Event` | `PtpEndControlThread`, `Printf_PTP`, `DpsEnd`, `PtpDbDestroy`, `PtpEventManagerFinalize` | via pointer: `MultiAddConfiguration` |

## Zcam/Zagents/Agents/Ptp/Standard/PtpStandardVendor.c

1 function, `807ebefc` to `807ebefc`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807ebefc` | `PtpVendorEPControlListener` | 688 | Texts: `VendorEPControlListener ended` | `PoolCallocEx`, `AppGetUsbPhy`, `UsbDeviceRead`, `HcePtpVendor`, `PoolFreeEx` +5 | via pointer: `PtpUsbAgent` |

## Between Zcam/Zagents/Agents/Ptp/Standard/PtpStandardVendor.c and Zcam/Zagents/Commands/AppDps.c

2 functions, `807ec1ac` to `807ec1b8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807ec1ac` | `AppDpsExtendedPrintConfigEnabled` | 12 | Returns `bDspExtendedPrintConfig` | — | `AppGetParamLong`, `AppDpsPrint`, `AppDpsSetValueToMemPtr`, `AppDpsGetPrinterCapability`, `DpsIsProperSpecified` +2 |
| `807ec1b8` | `AppDpsConfig` | 48 | Data: `sJobConfig` | — | `AppDpsConfigIfEnabled`, `AppDpsPrint`, `MonitorI43_DpsConfig` |

## Zcam/Zagents/Commands/AppDps.c

8 functions, `807ec1e8` to `807ec99c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807ec1e8` | `AppDpsPrint` | 336 | Texts: `result`. Data: `sImagesToPrint` | `DpsIfPrinterConfigured`, `DpsFreeFilesToPrint`, `ListGetHead`, `AppDpsExtendedPrintConfigEnabled`, `AppDpsConfig` +6 | `AppDpsPrintIfEnabled`, `MonitorI43_DpsPrint` |
| `807ec338` | `AppDpsAddImage` | 308 | Texts: `DPS: Exceeded max. number of images!`. Data: `hDpsPool`, `gulDpsMaxJobSize`, `gulDpsNumOfObject` +1 | `Printf_B`, `PoolAllocEx`, `ListAddTail` | `AppDpsAddImageIfEnabled`, `MonitorI43_DpsAddImage` |
| `807ec46c` | `AppDpsAddImageByName` | 8 | Always returns 0 | — | `AppDpsAddImageByNameIfEnabled` |
| `807ec474` | `AppDpsSetValueToMemPtr` | 80 |  | `AppDpsExtendedPrintConfigEnabled` | `AppDpsGetPrinterCapability` |
| `807ec4c4` | `AppDpsGetPrinterCapability` | 688 | Texts: `result`, `croppings`, `qualities` +8 | `AppDpsExtendedPrintConfigEnabled`, `DpsIfPrinterConfigured`, `XmlStartParser`, `PoolFreeEx`, `XmlGetContentByMarkup` +6 | `AppDpsGetPrinterCapabilityIfEnabled`, `MonitorI43_DpsGetPrinterCapability` |
| `807ec774` | `AppDpsAbort` | 276 | Texts: `result` | `DpsIfPrinterConfigured`, `DpsInitiateAbortJob`, `XmlStartParser`, `PoolFreeEx`, `XmlFreeParser` +2 | `AppDpsAbortIfEnabled` |
| `807ec888` | `AppDpsContinue` | 276 | Texts: `result` | `DpsIfPrinterConfigured`, `DpsInitiateContinueJob`, `XmlStartParser`, `PoolFreeEx`, `XmlFreeParser` +2 | `AppDpsContinueIfEnabled` |
| `807ec99c` | `AppDpsGetDeviceStatus` | 584 | Texts: `result`, `errorStatus`, `errorReason` +4 | `DpsIfPrinterConfigured`, `DpsInitiateGetDeviceStatus`, `XmlStartParser`, `PoolFreeEx`, `XmlGetContentByMarkup` +2 | `AppDpsGetDeviceStatusIfEnabled` |

## Between Zcam/Zagents/Commands/AppDps.c and Zcam/Zagents/Services/DpsStandard.c

8 functions, `807ecbe4` to `807ecdd0`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807ecbe4` | `AppDpsSetString` | 292 | Data: `gszDpsVendorSpecificVersion`, `gszPtpManufacturer`, `gszPtpModel` +6 | `memcpy` | `AppDpsSetStringIfEnabled` |
| `807ecd08` | `AppDpsSetExtendedPrintConfig` | 60 | Data: `bDspExtendedPrintConfig` | `DpsIfPrinterConfigured` | `AppSetParamLong` |
| `807ecd44` | `DpsSetState` | 52 | Data: `uiDpsState` | `_tx_thread_interrupt_control` | `DpsManager` |
| `807ecd78` | `DpsGetCurrState` | 12 | Returns `uiDpsState` | — | `DpsInit`, `DpsManager`, `DpsPtpNotifyScriptSent`, `DpsEnd`, `DpsPackDeviceStatusMsg` |
| `807ecd84` | `DpsPrinterConfigured` | 12 | Sets `bPrinterConfigured` | — | `DpsEnd`, `DpsConfigurePrinter` |
| `807ecd90` | `DpsIfPrinterConfigured` | 12 | Returns `bPrinterConfigured` | — | `AppDpsPrint`, `AppDpsGetPrinterCapability`, `AppDpsAbort`, `AppDpsContinue`, `AppDpsGetDeviceStatus` +1 |
| `807ecd9c` | `DpsBuildMessage` | 52 |  | `_tx_time_get` | `DpsInit`, `DpsSendData`, `DpsManager`, `DpsPtpReceiveObject`, `DpsPtpNotifyScriptSent` +4 |
| `807ecdd0` | `DpsPrintMsg` | 8 | Empty: does nothing | — | — |

## Zcam/Zagents/Services/DpsStandard.c

33 functions, `807ecdd8` to `807f0170`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807ecdd8` | `DpsQueueSend` | 68 | Texts: `NOTE: DPS queue is full, a message will be disca…` | `_tx_queue_send`, `OsSysHaltEx` | `DpsInit`, `DpsSendData`, `DpsManager`, `DpsPtpReceiveObject`, `DpsPtpNotifyScriptSent` +4 |
| `807ece1c` | `DpsQueueReceive` | 8 | Short; only call is to `_tx_queue_receive` | `_tx_queue_receive` | `DpsManager`, `DpsInitiatorTransaction`, `DpsResponderTransaction` |
| `807ece24` | `DpsInit` | 728 | Texts: `DPS Manager`, `DPS Initiator`, `DPS Responder` +4. Data: `bDpsInitOnGoing`, `pbyDpsQueueBuffer`, `txDpsMngrMsgQueue` +10 | `DpsGetCurrState`, `_tx_queue_create`, `TimerCreate`, `ListReset`, `OsThreadCreateEx` +6 | `PtpSendObjectInfoHandler` |
| `807ed0fc` | `DpsSendData` | 280 | Texts: `\DREQUEST.DPS`, `\DRSPONSE.DPS`, `QUEST.DPS` +2. Data: `txDpsMngrMsgQueue` | `PtpDbRemoveObjectFromPath`, `PtpDbAddObject`, `DpsBuildMessage`, `DpsQueueSend` | `DpsInitiatorTransaction`, `DpsRespondGetFileID`, `DpsRespondOperationNotRecognized`, `DpsRespondNotifyDeviceStatus`, `DpsRespondNotifyJobStatus` |
| `807ed214` | `DpsPtpSendObject` | 68 |  | `PtpSendEvent` | `DpsManager` |
| `807ed258` | `DpsManager` | 1320 | Texts: `DpsManager`, `Collision 6 - State machine is corrupted unexpec…`, `Collision 4 - State machine is corrupted unexpec…` +6. Data: `bMngrThrActive`, `txDpsMngrMsgQueue`, `iTimeoutTimer` +5 | `DpsSetState`, `DpsQueueReceive`, `DpsGetCurrState`, `TimerDeactivate`, `DpsBuildMessage` +8 | via pointer: `DpsInit` |
| `807ed780` | `DpsPtpReceiveObject` | 244 | Texts: `\HREQUEST.DPS`, `\HRSPONSE.DPS`, `DpsPtpReceiveObject`. Data: `txDpsMngrMsgQueue` | `PtpDbGetObject`, `strlen`, `strcpy`, `strcmp`, `DpsBuildMessage` +1 | `PtpSendObjectHandler` |
| `807ed874` | `DpsPtpNotifyScriptSent` | 140 | Texts: `DpsPtpNotifyScriptSent`. Data: `txDpsMngrMsgQueue` | `DpsGetCurrState`, `DpsBuildMessage`, `DpsQueueSend` | `PtpResponder` |
| `807ed900` | `DpsTimeoutExpired` | 92 | Texts: `DpsTimeoutExpired`. Data: `iTimeoutTimer`, `txDpsMngrMsgQueue` | `TimerDeactivate`, `DpsBuildMessage`, `DpsQueueSend` | via pointer: `DpsInit` |
| `807ed95c` | `DpsPrintArray` | 28 |  | — | `DpsInitiatorTransaction` |
| `807ed978` | `DpsSendHostMsg` | 16 | Short; only call is to `HostPostMessage` | `HostPostMessage` | `PtpEPBulkListener`, `DpsEnd`, `DpsConfigurePrinter`, `DpsRespondOperationNotRecognized`, `DpsRespondNotifyDeviceStatus` +1 |
| `807ed988` | `DpsEnd` | 444 | Texts: `DpsEnd`. Data: `bDpsInitOnGoing`, `txDpsMngrMsgQueue`, `bMngrThrActive` +5 | `DpsGetCurrState`, `DpsPrinterConfigured`, `DpsSendHostMsg`, `DpsBuildMessage`, `DpsQueueSend` +5 | `PtpUsbAgent`, `PtpResponder`, `PtpMultiDisconnect`, `PtpEPControlListener` |
| `807edb44` | `DpsInitiatorTransaction` | 580 | Texts: `\HRSPONSE.DPS`, `DpsInitiatorTransaction`, `output`. Data: `bInitThrActive`, `txDpsInitMsgQueue`, `txDpsMngrMsgQueue` | `strlen`, `DpsPrintArray`, `HostPostMessage`, `PtpDbRemoveObjectFromPath`, `DpsSendData` +10 | `DpsInitiateConfigurePrintService`, `DpsInitiateAbortJob`, `DpsInitiateContinueJob`, `DpsInitiateGetDeviceStatus`, `DpsInitiateStartJob` +1 |
| `807edd88` | `DpsInitiateConfigurePrintService` | 564 | Texts: `<?xml version="1.0"?> <dps xmlns="http://www.cip…`, `<input>`, `<configurePrintService>` +13. Data: `gszDpsVersions`, `gszDpsVendorName`, `gszDpsVendorSpecificVersion` +2 | `PoolAllocEx`, `memset`, `strcat`, `DpsInitiatorTransaction` | `DpsConfigurePrinter` |
| `807edfbc` | `DpsConfigurePrinter` | 292 | Texts: `result`, `printServiceAvailable` | `DpsInitiateConfigurePrintService`, `DpsSendHostMsg`, `PoolFreeEx`, `XmlStartParser`, `XmlFreeParser` +3 | via pointer: `DpsManager` |
| `807ee0e0` | `DpsInitiateAbortJob` | 228 | Texts: `<?xml version="1.0"?> <dps xmlns="http://www.cip…`, `<input>`, `<abortJob>` +5 | `PoolAllocEx`, `memset`, `strcat`, `DpsInitiatorTransaction` | `AppDpsAbort` |
| `807ee1c4` | `DpsInitiateContinueJob` | 196 | Texts: `<?xml version="1.0"?> <dps xmlns="http://www.cip…`, `<input>`, `<continueJob/>` +3 | `PoolAllocEx`, `memset`, `strcat`, `DpsInitiatorTransaction` | `AppDpsContinue` |
| `807ee288` | `DpsInitiateGetDeviceStatus` | 196 | Texts: `<?xml version="1.0"?> <dps xmlns="http://www.cip…`, `<input>`, `<getDeviceStatus/>` +3 | `PoolAllocEx`, `memset`, `strcat`, `DpsInitiatorTransaction` | `AppDpsGetDeviceStatus` |
| `807ee34c` | `DpsEstimateJobXMLSize` | 60 |  | — | `DpsInitiateStartJob` |
| `807ee388` | `DpsRespondGetFileID` | 696 | Texts: `\HREQUEST.DPS`, `filePath`, `<?xml version="1.0"?> <dps xmlns="http://www.cip…` +11 | `PtpDbGetObjectFromPath`, `PtpDbGetObjectSize`, `XmlStartParser`, `XmlGetContentByMarkup`, `strlen` +8 | `DpsResponderTransaction` |
| `807ee640` | `DpsRespondOperationNotRecognized` | 200 | Texts: `<?xml version="1.0"?> <dps xmlns="http://www.cip…`, `<output>`, `<result>10030000</result>` +2 | `PoolAllocEx`, `memset`, `strcat`, `strlen`, `DpsSendData` +1 | `DpsResponderTransaction` |
| `807ee708` | `DpsValidateNotifyDeviceStatus` | 324 | Texts: `\HREQUEST.DPS`, `dpsPrintServiceStatus`, `errorStatus` +2 | `PtpDbGetObjectFromPath`, `PtpDbGetObjectSize`, `XmlStartParser`, `XmlFreeParser`, `XmlGetContentByMarkup` +1 | `DpsRespondNotifyDeviceStatus` |
| `807ee84c` | `DpsRespondNotifyDeviceStatus` | 1348 | Texts: `<?xml version="1.0"?> <dps xmlns="http://www.cip…`, `<output>`, `<result>10020002</result>` +12. Data: `curPrintServiceStatus.2`, `prevPrintServiceStatus.1`, `pulDpsDSPackedMsg` +1 | `PoolAllocEx`, `memset`, `DpsValidateNotifyDeviceStatus`, `strcat`, `strlen` +9 | `DpsResponderTransaction` |
| `807eed90` | `DpsRespondNotifyJobStatus` | 400 | Texts: `<?xml version="1.0"?> <dps xmlns="http://www.cip…`, `<output>`, `<result>10000000</result>` +6 | `PoolAllocEx`, `memset`, `strcat`, `PtpDbGetObjectFromPath`, `PtpDbGetObjectSize` +7 | `DpsResponderTransaction` |
| `807eef20` | `DpsResponderTransaction` | 520 | Texts: `DpsResponderTransaction`, `input`, `\HREQUEST.DPS` +4. Data: `bRespThrActive`, `txDpsRespMsgQueue`, `txDpsMngrMsgQueue` | `DpsQueueReceive`, `PtpDbGetObjectFromPath`, `PtpDbGetObjectSize`, `XmlStartParser`, `XmlGetIndexByMarkup` +10 | via pointer: `DpsInit` |
| `807ef128` | `DpsFreeFilesToPrint` | 200 | Data: `sImagesToPrint`, `hDpsPool`, `gulDpsNumOfObject` | `ListGetHead`, `ListGetNext`, `ListRemove`, `PoolFreeEx`, `ListReset` | `AppDpsPrint` |
| `807ef1f0` | `DpsGetCurrentDate` | 1036 | Texts: `PictBridge: Date type %d is unknown !!!`. Data: `sJobConfig` | `Printf_B`, `AppGetCurrentObject`, `AppGetImageExif`, `strcpy`, `strcat` | `DpsInitiateStartJob` |
| `807ef5fc` | `DpsSetXMLBufferSize` | 24 | Data: `ulXMLBufferSize` | — | `AppSetParamLong` |
| `807ef614` | `DpsIsProperSpecified` | 112 |  | `AppDpsExtendedPrintConfigEnabled` | `DpsInitiateGetCapability` |
| `807ef684` | `DpsJobConfigString` | 140 |  | `AppDpsExtendedPrintConfigEnabled`, `StringFromInt` | `DpsInitiateStartJob`, `DpsInitiateGetCapability` |
| `807ef710` | `DpsInitiateStartJob` | 2128 | Texts: `<?xml version="1.0"?> <dps xmlns="http://www.cip…`, `<input>`, `<startJob>` +45. Data: `sImagesToPrint`, `sJobConfig`, `ulXMLBufferSize` +1 | `ListGetHead`, `AppGetCurrentObject`, `PoolAllocEx`, `memset`, `strcat` +17 | `AppDpsPrint` |
| `807eff60` | `DpsInitiateGetCapability` | 528 | Texts: `<?xml version="1.0"?> <dps xmlns="http://www.cip…`, `<input>`, `<getCapability>` +7 | `PoolAllocEx`, `memset`, `strcat`, `DpsIsProperSpecified`, `DpsInitiatorTransaction` +1 | `AppDpsGetPrinterCapability` |
| `807f0170` | `DpsPackDeviceStatusMsg` | 164 | Data: `pulDpsDSPackedMsg` | `DpsGetCurrState`, `PoolAllocEx`, `PoolFreeEx` | `AppSetParamLong` |

## Between Zcam/Zagents/Services/DpsStandard.c and Zcam/Zagents/Server/Agent.c

18 functions, `807f0214` to `807f09bc`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807f0214` | `MonitorI43_DpsPrint` | 48 |  | `sscanf`, `AppDpsPrint` | — |
| `807f0244` | `MonitorI43_DpsAddImage` | 124 | Texts: `%d %d %d %d %d %d %d` | `sscanf`, `AppDpsAddImage` | — |
| `807f02c0` | `MonitorI43_DpsConfig` | 52 | Texts: `%d %d` | `sscanf`, `AppDpsConfig` | — |
| `807f02f4` | `MonitorI43_DpsGetPrinterCapability` | 172 | Texts: `%d %d` | `sscanf`, `AppDpsExtendedPrintConfigEnabled`, `AppDpsGetPrinterCapability` | — |
| `807f03a0` | `MonitorChmod` | 44 |  | `sscanf`, `AppSetUsbMode` | — |
| `807f03cc` | `MonitorUsbConnect` | 44 |  | `sscanf`, `AppUsbConnect` | — |
| `807f03f8` | `AgentGetUsbMode` | 8 | Short; only call is to `AgentsGetCaps` | `AgentsGetCaps` | `AppGetUsbMode` |
| `807f0400` | `AgentOnInit` | 136 |  | `AgentsSetCaps`, `HceUsbGetDefaultAllowConnection`, `MassStorageSyncInit`, `MassStorageSwitchLunMode`, `MassStorageMlunInit` +3 | `AgentServer` |
| `807f0488` | `AgentOnExit` | 36 | Short; only call is to `Printf_B`. Texts: `AgentOnExit` | `Printf_B` | `AgentServer` |
| `807f04ac` | `AgentGetUsbDetectionRequirements` | 32 | Short; only call is to `AgentsGetCaps` | `AgentsGetCaps` | `AgentOnUsbConnect`, `AgentOnUsbDetect`, `AgentOnSetUsbMode` |
| `807f04cc` | `AgentSetUsbDetectionRequirements` | 12 | Short; only call is to `AgentsSetCaps` | `AgentsSetCaps` | `AgentServer` |
| `807f04d8` | `AgentUsbHostConnect` | 204 | Texts: `USB: A Connected` | `Printf_B`, `UsbHostOpen`, `UsbHostPortConnect`, `OsThreadSleepMS`, `UsbHostPortReset` +7 | `AgentOnUsbDetect` |
| `807f05a4` | `AgentUsbHostDisconnect` | 132 |  | `AgentsGetCaps`, `UsbHostGetFirstDescriptor`, `UsbHostGetNextDescriptor`, `UsbHostClose`, `HostMassStorageClose` +1 | `AgentOnUsbDetect` |
| `807f0628` | `AgentOnSetMsMedia` | 112 | Texts: `AgentOnSetMsMedia - %d` | `MassStorageIfSupportMlun`, `Printf_B`, `AgentsSetCaps`, `AgentsGetCaps`, `MassStorageSetMedia` | `AgentServer` |
| `807f0698` | `AgentRegisterMsMlunMedia` | 152 | Texts: `AgentRegisterMsMlunMedia - %d` | `MassStorageIfSupportMlun`, `AgentsGetCaps`, `Printf_B`, `MassStorageMlunSetMedia` | `I43_RegisterMsMlunMedia` |
| `807f0730` | `AgentOnUsbConnect` | 192 | Texts: `AgentOnUsbConnect` | `AgentGetUsbDetectionRequirements`, `AgentsGetCaps`, `Printf_B`, `UsbDeviceConnect`, `AgentsSetCaps` | `AgentServer` |
| `807f07f0` | `AgentOnUsbDetect` | 460 | Texts: `USB: B Connected`, `USB disconnection` | `AgentsGetCaps`, `AgentGetUsbDetectionRequirements`, `AgentsSetCaps`, `Printf_B`, `UsbDeviceConnect` +3 | `AgentServer` |
| `807f09bc` | `AgentOnCardDetect` | 192 | Texts: `AgentOnCardDetect` | `FsSetExternalCardStatus`, `AgentsGetCaps`, `Printf_B`, `MassStorageIfSupportMlun`, `MassStorageMlunEjectMedia` +2 | `AgentServer` |

## Zcam/Zagents/Server/Agent.c

3 functions, `807f0a7c` to `807f0d78`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807f0a7c` | `AgentLoadUsbString` | 480 | Texts: `A:\UsbStrings.BIN` | `PoolAllocEx`, `AppResourceRead`, `strlen`, `PoolFreeEx` | `AgentCreateUsbDescriptor` |
| `807f0c5c` | `AgentConfigDescAddInterface` | 284 | Calls through a pointer | `CustomGetInterface`, `UsbAddDesc`, `HceUsbWdmConfigEP2WRITE`, `UsbAgentGetInterface`, `MassStorageGetInterface` +1 | `AgentCreateUsbDescriptor`, `MultiAddConfigDesc` |
| `807f0d78` | `AgentCreateUsbDescriptor` | 940 | Texts: `A:\UsbDevDesc.BIN`, `A:\UsbModeDesc.BIN` | `AgentsGetCaps`, `AppResourceRead`, `UsbCreateDeviceDesc`, `UsbCreateStringDesc`, `UsbAddStringDesc` +6 | `AgentOnSetUsbMode` |

## Between Zcam/Zagents/Server/Agent.c and Zcam/Zagents/Agents/Common/AgentsCapId.c

3 functions, `807f1124` to `807f1684`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807f1124` | `AgentOnSetUsbMode` | 972 | Calls through a pointer | `AgentGetUsbDetectionRequirements`, `AgentsGetCaps`, `AgentsSetCaps`, `AgentCreateUsbDescriptor`, `UsbDeviceGetPhy` +19 | `AgentServer` |
| `807f14f0` | `AgentServer` | 404 | Texts: `Unknown message %d %d` | `Printf_B`, `ApsPipePost`, `ApsPipeReceive`, `AgentOnUsbDetect`, `AgentOnSetUsbMode` +6 | via pointer: `AgentServerInit` |
| `807f1684` | `AgentServerInit` | 236 | Texts: `AgentServer` | `AgentsInitCaps`, `AppSetLibLoaded`, `AgentsSetCaps`, `ApsPipeOpen`, `ApsPipePost` +1 | `AppInitAgents` |

## Zcam/Zagents/Agents/Common/AgentsCapId.c

3 functions, `807f1770` to `807f1a18`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807f1770` | `AgentsInitCaps` | 152 | Data: `psAgentsData` | `PoolCallocEx` | `AgentServerInit` |
| `807f1808` | `AgentsSetCaps` | 528 | Texts: `Unknown type %x`, `AgentsSetCaps failed`, `AgentsSetCaps: Array`. Data: `psAgentsData` | `Printf_B`, `OsSysHaltEx` | `AppSetParamLong`, `AppSetParamArray`, `AgentOnInit`, `AgentSetUsbDetectionRequirements`, `AgentUsbHostConnect` +5 |
| `807f1a18` | `AgentsGetCaps` | 592 | Texts: `Unknown type %x`, `AgentsGetCaps failed`. Data: `psAgentsData` | `Printf_B`, `OsSysHaltEx` | `AppSetParamArray`, `AgentGetUsbMode`, `AgentGetUsbDetectionRequirements`, `AgentUsbHostDisconnect`, `AgentOnSetMsMedia` +14 |

## Zcam/Zagents/Agents/MassStorage/Usb2\_0/DeviceMassStorage.c

9 functions, `807f1c68` to `807f2410`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807f1c68` | `MassStorageReleaseMedia` | 172 | Data: `pfsMsMedia`, `pbyCacheBuffer` | `PoolFreeEx` | `MassStorageSetMedia`, `MassStorageAgent`, `MassStorageMultiTerminator`, `UsbAgent` |
| `807f1d14` | `IsMassStorageCmdValid` | 140 | Texts: `InValidCBW : 0x%x, 0x%x, 0x%x` | `Printf_B`, `UfiCheckLun` | `MassStorageBulkEpThread` |
| `807f1da0` | `ProcessBOStall` | 284 | Texts: `BO Stall NOT cleared` | `AppGetUsbPhy`, `UsbDeviceStall`, `UsbDeviceGetTransferStatus`, `HostPostMessage`, `OsThreadSleepMS` +3 | `MassStorageBulkEpThread` |
| `807f1ebc` | `MassStorageHandleClassCommand` | 332 | Data: `puwData.0` | `PoolAllocEx`, `OsThreadSleepMS`, `UfiGetTotalLun`, `AppGetUsbPhy`, `UsbDeviceWrite` +1 | `ControlEpThread`, `UsbClientCommand` |
| `807f2008` | `ControlEpThread` | 160 | Data: `bEndMsCntlEpThread`, `bControlEpThreadAlive` | `AppGetUsbPhy`, `UsbDeviceReadSetup`, `MassStorageHandleClassCommand` | via pointer: `MassStorageAgent`, `MassStorageMultiConfig` |
| `807f20a8` | `MassStorageBulkEpThread` | 776 | Texts: `Mass Storage CBW read - failed`, `Illegal Mass Storage CBW!`, `Send CSW Error` +1. Data: `bFirstWrite`, `bBulkEpThreadAlive` | `PoolAllocEx`, `AppGetUsbPhy`, `UsbDeviceRead`, `UsbDeviceGetTransferStatus`, `Printf_B` +5 | via pointer: `MassStorageMultiConfig` |
| `807f23b0` | `MassStorageIfSupportMlun` | 20 | Data: `uiMsLUNMode` | — | `AgentOnSetMsMedia`, `AgentRegisterMsMlunMedia`, `AgentOnCardDetect`, `AgentOnSetUsbMode`, `MassStorageSetMedia` +10 |
| `807f23c4` | `MassStorageInit` | 76 | Texts: `MassStorage` | `OsThreadCreateEx` | `AgentOnSetUsbMode` |
| `807f2410` | `MassStorageSetMedia` | 988 | Texts: `FsMediaOpenDirect failure: status  %d`. Data: `pfsMsMedia`, `pbyCacheBuffer`, `sAppMediaParams` +1 | `AppMediaGetCurrentIdFunc`, `MassStorageIfSupportMlun`, `PoolCallocEx`, `PoolAllocEx`, `memset` +10 | `AgentOnInit`, `AgentOnSetMsMedia`, `AgentOnCardDetect`, `AgentOnSetUsbMode`, `MassStorageMlunOpenLu` +1 |

## Between Zcam/Zagents/Agents/MassStorage/Usb2\_0/DeviceMassStorage.c and Zcam/Zagents/Agents/MassStorage/Usb2\_0/HostMassStorage.c

20 functions, `807f27ec` to `807f342c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807f27ec` | `MassStorageGetMedia` | 12 | Returns `uiMsMediaId` | — | `AppMediaRefresh` |
| `807f27f8` | `MassStorageGetInterface` | 212 |  | `AppGetUsbPhyType`, `UsbCreateInterfaceDesc`, `UsbCreateEndpointDesc`, `UsbAddDesc` | `AgentConfigDescAddInterface` |
| `807f28cc` | `MassStorageSwitchLunMode` | 32 | Data: `uiMsLUNMode` | — | `AppSetParamLong`, `AgentOnInit` |
| `807f28ec` | `MassStorageMlunInit` | 8 | Short; only call is to `UfiMlunInit` | `UfiMlunInit` | `AgentOnInit` |
| `807f28f4` | `MassStorageMlunSetMedia` | 36 | Short; only call is to `UfiMlunRegisterMedia` | `UfiMlunRegisterMedia` | `AgentRegisterMsMlunMedia` |
| `807f2918` | `MassStorageMlunOpenLu` | 112 |  | `UfiMlunCheckRestore`, `UfiMlunGetInfo`, `MassStorageSetMedia` | `AgentOnSetUsbMode` |
| `807f2988` | `MassStorageMlunCloseLu` | 108 |  | `UfiMlunGetInfo`, `UfiMlunRelease`, `_fx_media_close` | `MassStorageAgent` |
| `807f29f4` | `MassStorageAgent` | 1076 | Texts: `Start Bulk-Only Mass Storage agent`, `cntl thread`. Data: `bBulkEpThreadAlive`, `bControlEpThreadAlive`, `pfsMsMedia` | `Printf_B`, `AppGetUsbPhy`, `UsbRegisterReadSetupTransfers`, `UsbDeviceWaitEvent`, `UsbDeviceSetConfigSendStatus` +13 | via pointer: `MassStorageInit` |
| `807f2e28` | `MassStorageMlunInsertMedia` | 64 |  | `UfiMlunGetLun`, `MassStorageSetMedia` | `AgentOnCardDetect` |
| `807f2e68` | `MassStorageMlunEjectMedia` | 140 |  | `UfiMlunGetLun`, `UfiMlunGetInfo`, `UfiSetMedia`, `_fx_media_close` | `AgentOnCardDetect` |
| `807f2ef4` | `MassStorageMlunSetParam` | 124 |  | `MassStorageIfSupportMlun`, `UfiSetMlunMediaParam` | `I43_UfiSetMlunMediaParam` |
| `807f2f70` | `MassStorageMlunGetParam` | 124 |  | `MassStorageIfSupportMlun`, `UfiGetMlunMediaParam` | `I43_UfiGetMlunMediaParam` |
| `807f2fec` | `MassStorageMultiConfig` | 428 | Texts: `cntl thread`, `bulk thread`. Data: `bBulkEpThreadAlive` | `AppGetUsbPhy`, `UsbDeviceEpOpen`, `MassStorageIfSupportMlun`, `UfiMlunReset`, `UfiReset` +3 | via pointer: `MultiAddConfiguration` |
| `807f3198` | `MassStorageMultiTerminator` | 108 | Texts: `Terminator Done`. Data: `bBulkEpThreadAlive`, `bControlEpThreadAlive`, `pfsMsMedia` | `OsThreadSleepMS`, `_fx_media_close`, `MassStorageReleaseMedia`, `Printf_B` | via pointer: `MassStorageMultiClose` |
| `807f3204` | `MassStorageMultiClose` | 72 | Texts: `MSMultiTerm` | `OsThreadCreateEx` | via pointer: `MultiAddConfiguration` |
| `807f324c` | `MassStorageMultiDisconnect` | 176 | Texts: `Mass storage disconnect event`. Data: `bControlEpThreadAlive`, `bEndMsCntlEpThread` | `Printf_B`, `AppGetUsbPhy`, `UsbDeviceCancelReadSetup`, `OsThreadSleepMS` | via pointer: `MultiAddConfiguration` |
| `807f32fc` | `AgentPtpAddDesc` | 48 |  | `PtpGetInterface`, `UsbAddDesc` | `AgentPtpAddDescIfEnabled` |
| `807f332c` | `AgentPtpInit` | 8 | Short; only call is to `PtpInit` | `PtpInit` | `AgentPtpInitIfEnabled` |
| `807f3334` | `UartAgent` | 248 | Texts: `Start uart agent` | `HceGetMonitorType`, `UartGetActivePort`, `Printf_B`, `IsUartOpened`, `CommandDispatch` +3 | via pointer: `UartAgentInit` |
| `807f342c` | `UartAgentInit` | 76 | Texts: `UartAgent` | `OsThreadCreateEx` | `AgentOnInit` |

## Zcam/Zagents/Agents/MassStorage/Usb2\_0/HostMassStorage.c

1 function, `807f3478` to `807f3478`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807f3478` | `HostMassStorageOpen` | 444 | Texts: `Opened Host Mass-Storage`. Data: `pfxMassStorage` | `UsbHostGetFirstDescriptor`, `UsbHostGetNextDescriptor`, `UsbHostPipeOpen`, `PoolAllocEx`, `UsbHostGetDefaultPipe` +2 | `AgentUsbHostConnect` |

## Between Zcam/Zagents/Agents/MassStorage/Usb2\_0/HostMassStorage.c and Zcam/Zagents/Agents/Ptp/Standard/PtpStandardDataset.c

44 functions, `807f3634` to `807f4270`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807f3634` | `HostMassStorageClose` | 28 | Short; only call is to `AppMediaMassStorageDestroy` | `AppMediaMassStorageDestroy` | `AgentUsbHostDisconnect` |
| `807f3650` | `I43_PtpSendResponse` | 32 | Short; only call is to `AppPtpSendResponse` | `AppPtpSendResponse` | — |
| `807f3670` | `I43_PtpSendData` | 32 | Short; only call is to `AppPtpSendData` | `AppPtpSendData` | — |
| `807f3690` | `I43_PtpSendEvent` | 32 | Short; only call is to `AppPtpSendEvent` | `AppPtpSendEvent` | — |
| `807f36b0` | `I43_PtpGetData` | 32 | Short; only call is to `AppPtpGetData` | `AppPtpGetData` | — |
| `807f36d0` | `I43_PtpSendPartialData` | 32 | Short; only call is to `AppPtpSendPartialData` | `AppPtpSendPartialData` | — |
| `807f36f0` | `I43_PtpGetPartialData` | 32 | Short; only call is to `AppPtpGetPartialData` | `AppPtpGetPartialData` | — |
| `807f3710` | `I43_PtpStall` | 32 | Short; only call is to `AppPtpStall` | `AppPtpStall` | — |
| `807f3730` | `I43_PtpExecStandardHandler` | 32 | Short; only call is to `AppPtpExecStdHandler` | `AppPtpExecStdHandler` | — |
| `807f3750` | `I43_PtpSetHandler` | 48 | Short; only call is to `AppPtpSetHandler` | `AppPtpSetHandler` | — |
| `807f3780` | `I43_PtpAddFileByPath` | 48 | Short; only call is to `AppPtpAddFileByPath` | `AppPtpAddFileByPath` | — |
| `807f37b0` | `I43_PtpHandleToPath` | 40 | Short; only call is to `AppPtpHandleToPath` | `AppPtpHandleToPath` | `GetObjectPropertyValue` |
| `807f37d8` | `I43_PtpPathToHandle` | 40 | Short; only call is to `AppPtpPathToHandle` | `AppPtpPathToHandle` | — |
| `807f3800` | `I43_PtpRegisterExtension` | 32 | Short; only call is to `AppPtpRegisterExtension` | `AppPtpRegisterExtension` | `HceMtpInit` |
| `807f3820` | `I43_PtpDeleteFileByHandle` | 32 | Short; only call is to `AppPtpDeleteFileByHandle` | `AppPtpDeleteFileByHandle` | — |
| `807f3840` | `I43_PtpHandleToType` | 40 | Short; only call is to `AppPtpHandleToType` | `AppPtpHandleToType` | `SetObjectProtection`, `GetObjectPropertyValue`, `GetObjectRef`, `SetObjectRef`, `SetObjectPropertyValue` +1 |
| `807f3868` | `I43_PtpSetObjectProtection` | 32 | Short; only call is to `AppPtpSetObjectProtection` | `AppPtpSetObjectProtection` | — |
| `807f3888` | `I43_PtpGetObjectVirtualBuffer` | 40 | Short; only call is to `AppPtpGetObjectVirtualBuffer` | `AppPtpGetObjectVirtualBuffer` | — |
| `807f38b0` | `I43_PtpSetObjectVirtualBuffer` | 40 | Short; only call is to `AppPtpSetObjectVirtualBuffer` | `AppPtpSetObjectVirtualBuffer` | — |
| `807f38d8` | `I43_PtpSetDcfIndexByHandle` | 28 | Short; only call is to `AppPtpSetDcfIndexByHandle` | `AppPtpSetDcfIndexByHandle` | — |
| `807f38f4` | `I43_PtpGetDcfIndexByHandle` | 40 | Short; only call is to `AppPtpGetDcfIndexByHandle` | `AppPtpGetDcfIndexByHandle` | `GetObjectPropertyValueImageExif`, `GetObjectPropertyValueAvi`, `GetObjectPropertyValueWav` |
| `807f391c` | `I43_PtpInstallHandler` | 52 |  | `AppPtpInstallHandler` | `InitMtpDevice`, `InitPtpDevice` |
| `807f3950` | `I43_PtpDuplicateHandler` | 44 | Short; only call is to `AppPtpDuplicateHandler` | `AppPtpDuplicateHandler` | — |
| `807f397c` | `I43_PtpHandleToSize` | 40 | Short; only call is to `AppPtpHandleToSize` | `AppPtpHandleToSize` | `GetObjectPropertyValue` |
| `807f39a4` | `I43_PtpHandleIsValid` | 40 | Short; only call is to `AppPtpHandleIsValid` | `AppPtpHandleIsValid` | `GetObjectPropertyValue`, `SetObjectPropertyValue`, `GetObjectPropertyList` |
| `807f39cc` | `I43_PtpGetObjectModCreateDate` | 40 | Short; only call is to `AppPtpGetObjectModCreateDate` | `AppPtpGetObjectModCreateDate` | `GetObjectPropertyValue` |
| `807f39f4` | `I43_PtpGetProtectionStatus` | 40 | Short; only call is to `AppPtpGetProtectionStatus` | `AppPtpGetProtectionStatus` | `GetObjectPropertyValue`, `SetObjectPropertyValue` |
| `807f3a1c` | `I43_PtpSetProtectionStatus` | 40 | Short; only call is to `AppPtpSetProtectionStatus` | `AppPtpSetProtectionStatus` | `SetObjectProtection`, `SetObjectPropertyValue` |
| `807f3a44` | `I43_PtpGetParentHandle` | 40 | Short; only call is to `AppPtpGetParentHandle` | `AppPtpGetParentHandle` | `GetObjectPropertyValue` |
| `807f3a6c` | `I43_PtpDbGetObjectHandlesByArg` | 32 | Short; only call is to `AppPtpGetObjectHandlesByArg` | `AppPtpGetObjectHandlesByArg` | `GetObjectPropertyList` |
| `807f3a8c` | `I43_PtpDbInit` | 32 | Short; only call is to `AppPtpDbInit` | `AppPtpDbInit` | — |
| `807f3aac` | `I43_PtpUpdateFileName` | 40 | Short; only call is to `AppPtpUpdateFileName` | `AppPtpUpdateFileName` | `SetObjectPropertyValue` |
| `807f3ad4` | `I43_PtpDbDestroy` | 32 | Short; only call is to `AppPtpDbDestroy` | `AppPtpDbDestroy` | — |
| `807f3af4` | `I43_PtpConfigAncillaryData` | 48 | Short; only call is to `AppPtpSupportAncillaryData` | `AppPtpSupportAncillaryData` | — |
| `807f3b24` | `CustomUsbIsConnected` | 12 | Returns `bConfigured` | — | — |
| `807f3b30` | `CustomGetInterface` | 256 |  | `AppGetUsbPhyType`, `HceUsbGetInterface`, `UsbCreateInterfaceDesc`, `UsbCreateEndpointDesc`, `UsbAddDesc` | `AgentConfigDescAddInterface` |
| `807f3c30` | `CustomControlThread` | 152 |  | `AppGetUsbPhy`, `UsbDeviceReadSetup`, `HceUsbSetupPacketHandler`, `UsbDeviceWrite` | via pointer: `CustomUsbAgent` |
| `807f3cc8` | `CustomUsbProtocolThread` | 60 |  | `HceUsbProtocolThread` | via pointer: `CustomUsbAgent` |
| `807f3d04` | `CustomUsbAgent` | 964 | Data: `bWasDisconnected`, `bConfigured` | `AppGetUsbPhy`, `UsbRegisterReadSetupTransfers`, `UsbDeviceWaitEvent`, `UsbDeviceEpClose`, `UsbDeviceSetConfigSendStatus` +7 | via pointer: `CustomUsbInit` |
| `807f40c8` | `CustomUsbInit` | 72 | Texts: `CustomUsb` | `OsThreadCreateEx` | `AgentOnSetUsbMode` |
| `807f4110` | `PtpGetPackedStringLen` | 76 |  | `strlen` | `PtpPackDI`, `PtpPackOI` |
| `807f415c` | `PtpPackString` | 220 |  | `strlen`, `memset` | `PtpPackDI`, `PtpPackOI`, `PtpPackStorageInfo` |
| `807f4238` | `PtpPackArrayOfLongs` | 56 |  | — | `PtpPackSIDs`, `PtpPackOHs` |
| `807f4270` | `PtpPackArrayOfShorts` | 68 |  | — | `PtpPackDI` |

## Zcam/Zagents/Agents/Ptp/Standard/PtpStandardDataset.c

13 functions, `807f42b4` to `807f503c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807f42b4` | `PtpPackDI` | 672 |  | `PtpGetPackedStringLen`, `PoolAllocEx`, `memset`, `PtpPackString`, `PtpPackArrayOfShorts` | `PtpGetDeviceInfoHandler` |
| `807f4554` | `PtpGetShortFileName` | 104 |  | `strlen` | `DpsInitiateStartJob`, `PtpPackOI`, `PtpGetObjectInfoHandler` |
| `807f45bc` | `PtpPackOI` | 600 |  | `PtpGetShortFileName`, `PtpGetPackedStringLen`, `PoolAllocEx`, `memset`, `PtpPackString` | `PtpGetObjectInfoHandler` |
| `807f4814` | `PtpPackStorageInfo` | 336 |  | `strlen`, `PoolAllocEx`, `memset`, `PtpPackString` | `PtpGetStorageInfoHandler` |
| `807f4964` | `PtpPackSIDs` | 124 |  | `PoolAllocEx`, `PtpPackArrayOfLongs` | `PtpGetStorageIDsHandler` |
| `807f49e0` | `PtpPackOHs` | 124 |  | `PoolAllocEx`, `PtpPackArrayOfLongs` | `PtpGetObjectHandlesHandler` |
| `807f4a5c` | `PtpUnpackString` | 260 |  | `PoolAllocEx`, `memset` | `PtpUnpackDI`, `PtpUnpackOI`, `PtpDbUpdateObjectFileName` |
| `807f4b60` | `PtpUnpackArrayOfLongs` | 164 |  | `PoolAllocEx` | — |
| `807f4c04` | `PtpUnpackArrayOfShorts` | 168 |  | `PoolAllocEx` | `PtpUnpackDI` |
| `807f4cac` | `PtpUnpackDI` | 448 |  | `PtpUnpackString`, `PtpUnpackArrayOfShorts` | — |
| `807f4e6c` | `PtpUnpackOI` | 196 |  | `memcpy`, `PtpUnpackString` | `PtpSendObjectInfoHandler` |
| `807f4f30` | `PtpFreeDI` | 268 |  | `PoolFreeEx` | — |
| `807f503c` | `PtpFreeOI` | 168 |  | `PoolFreeEx` | `PtpSendObjectInfoHandler`, `PtpSendObjectHandler` |

## Between Zcam/Zagents/Agents/Ptp/Standard/PtpStandardDataset.c and Zcam/Zagents/Agents/MassStorage/Usb2\_0/Ufi.c

9 functions, `807f50e4` to `807f541c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807f50e4` | `FlushLock` | 16 | Short; only call is to `_tx_mutex_get`. Data: `txUfiFlushProtect` | `_tx_mutex_get` | `FlushThread`, `UfiCmdHandler` |
| `807f50f4` | `FlushUnLock` | 12 | Short; only call is to `_tx_mutex_put`. Data: `txUfiFlushProtect` | `_tx_mutex_put` | `FlushThread`, `UfiCmdHandler` |
| `807f5100` | `UfiSetMsWriteCallback` | 12 | Sets `pfWriteCallback` | — | `AppSetParamLong` |
| `807f510c` | `UfiMlunSetInfo` | 644 | Data: `sUfiMlunCntl` | — | `UfiSetClassError`, `UfiCmdHandler`, `UfiMlunReset`, `UfiSetMlunMediaParam` |
| `807f5390` | `UfiSetClassError` | 96 | Data: `sUfiCntl`, `uiActiveLu` | `MassStorageIfSupportMlun`, `UfiMlunSetInfo` | `UfiReset`, `IsMassStorageFsConsistent`, `UfiCmdHandler` |
| `807f53f0` | `UfiIsClassError` | 16 | Data: `sUfiCntl` | — | `UfiCmdHandler` |
| `807f5400` | `MassStorageLock` | 16 | Short; only call is to `_tx_mutex_get`. Data: `txMassStorageSync` | `_tx_mutex_get` | `DirectMassStorageLock`, `AppMediaRefresh`, `MassStorageGetFsStatus`, `MassStorageSetFsStatus`, `UfiCmdHandler` |
| `807f5410` | `MassStorageUnLock` | 12 | Short; only call is to `_tx_mutex_put`. Data: `txMassStorageSync` | `_tx_mutex_put` | `DirectMassStorageUnLock`, `AppMediaRefresh`, `MassStorageGetFsStatus`, `MassStorageSetFsStatus`, `UfiCmdHandler` |
| `807f541c` | `MassStorageGetFsStatus` | 68 | Data: `byMassStorageBusyFiles`, `byMassStorageModifiedFiles` | `MassStorageLock`, `MassStorageUnLock` | `IsMassStorageFsConsistent`, `UfiCmdHandler` |

## Zcam/Zagents/Agents/MassStorage/Usb2\_0/Ufi.c

17 functions, `807f5460` to `807f7ac0`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807f5460` | `UfiMlunGetInfo` | 916 | Data: `sUfiMlunCntl` | `PoolAllocEx`, `PoolCallocEx` | `MassStorageSetMedia`, `MassStorageMlunOpenLu`, `MassStorageMlunCloseLu`, `MassStorageMlunEjectMedia`, `IsMassStorageFsConsistent` +3 |
| `807f57f4` | `FlushThread` | 64 | Data: `sUfiCntl` | `FlushLock`, `FlushUnLock`, `_fx_media_flush` | via pointer: `MassStorageMediaFlush` |
| `807f5834` | `MassStorageMediaFlush` | 72 | Texts: `UfiFlushThread` | `OsThreadCreateEx` | via pointer: `MassStorageSyncInit` |
| `807f587c` | `MassStorageSyncInit` | 220 | Texts: `UfiMediaFlush`, `Ufi Flush Mutex`, `MassStorageFsSync` +1. Data: `uiMassStorageFlushId`, `txUfiFlushProtect`, `txMassStorageSync` +1 | `_tx_mutex_create`, `_tx_event_flags_create`, `TimerCreate` | `AgentOnInit` |
| `807f5958` | `MassStorageSyncDeInit` | 40 | Data: `txMassStorageEvent`, `txMassStorageSync` | `_tx_event_flags_delete`, `_tx_mutex_delete` | — |
| `807f5980` | `MassStorageSetFsStatus` | 232 | Data: `byMassStorageBusyFiles`, `byMassStorageModifiedFiles`, `txMassStorageEvent` | `MassStorageLock`, `MassStorageUnLock`, `_tx_event_flags_set` | `DirectFsDrmFileOpen`, `DirectFsDrmFileClose`, `AppMassStorageSetFsStatus`, `UfiMlunSetMedia`, `UfiReset` +1 |
| `807f5a68` | `UfiMlunSetMedia` | 600 | Data: `sUfiMlunCntl` | `MassStorageSetFsStatus`, `_fx_media_information_get`, `_fx_media_partition_bso_get`, `PoolCallocEx`, `PoolFreeEx` | `UfiSetMedia` |
| `807f5cc0` | `UfiReset` | 80 | Data: `sUfiCntl` | `UfiSetClassError`, `MassStorageSetFsStatus` | `MassStorageAgent`, `MassStorageMultiConfig`, `UfiSetMedia`, `UfiMlunReset`, `UsbAgent` |
| `807f5d10` | `UfiSetMedia` | 264 | Data: `sUfiCntl`, `ulHiddenSectors`, `ulFakedHiddenSectors` | `MassStorageIfSupportMlun`, `UfiMlunSetMedia`, `UfiReset`, `_fx_media_information_get`, `_fx_media_partition_bso_get` | `MassStorageSetMedia`, `MassStorageMlunEjectMedia` |
| `807f5e18` | `IsMassStorageFsConsistent` | 372 | Data: `bFirst.0` | `MassStorageGetFsStatus`, `MassStorageIfSupportMlun`, `AppMediaGetCurrentHandleEx`, `UfiMlunGetInfo`, `_fx_media_information_get` +2 | `UfiCmdHandler` |
| `807f5f8c` | `UfiCmdHandler` | 6004 | Texts: `A:\UsbMSInqStr.BIN`. Data: `sUfiCntl`, `txMassStorageEvent`, `gbUfiCustomInterfaceSupport` +19 | `MassStorageIfSupportMlun`, `MassStorageLock`, `_tx_event_flags_set`, `MassStorageUnLock`, `_tx_event_flags_get` +32 | `MassStorageBulkEpThread` |
| `807f7700` | `UfiMlunInit` | 84 | Data: `uiTotalLu`, `uiActiveLu`, `sUfiMlunCntl` | — | `MassStorageMlunInit` |
| `807f7754` | `UfiMlunReset` | 152 | Data: `uiTotalLu`, `sUfiCntl`, `uiActiveLu` | `UfiMlunGetInfo`, `UfiReset`, `UfiMlunSetInfo` | `MassStorageAgent`, `MassStorageMultiConfig` |
| `807f77ec` | `UfiMlunGetLun` | 100 | Data: `uiTotalLu`, `sUfiMlunCntl` | — | `MassStorageSetMedia`, `MassStorageMlunInsertMedia`, `MassStorageMlunEjectMedia`, `UfiMlunRegisterMedia` |
| `807f7850` | `UfiMlunRegisterMedia` | 412 | Texts: `ontainer Failed`. Data: `uiTotalLu`, `sUfiMlunCntl` | `UfiMlunGetLun`, `PoolCallocEx`, `PoolAllocEx` | `MassStorageMlunSetMedia` |
| `807f79ec` | `UfiMlunRelease` | 212 | Data: `sUfiMlunCntl`, `uiTotalLu` | `PoolFreeEx` | `MassStorageMlunCloseLu` |
| `807f7ac0` | `UfiMlunCheckRestore` | 368 | Data: `uiTotalLu`, `sUfiMlunCntl`, `delete_image` | `PoolCallocEx`, `PoolAllocEx` | `MassStorageMlunOpenLu` |

## Between Zcam/Zagents/Agents/MassStorage/Usb2\_0/Ufi.c and Zcam/Zagents/Commands/AppDpof.c

16 functions, `807f7c30` to `807f808c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807f7c30` | `UfiGetTotalLun` | 52 | Data: `uiTotalLu` | `MassStorageIfSupportMlun` | `MassStorageHandleClassCommand` |
| `807f7c64` | `UfiCheckLun` | 84 | Data: `uiTotalLu` | `MassStorageIfSupportMlun` | `IsMassStorageCmdValid` |
| `807f7cb8` | `UfiSetMlunMediaParam` | 268 | Calls through a pointer | `UfiMlunSetInfo` | `MassStorageMlunSetParam` |
| `807f7dc4` | `UfiGetMlunMediaParam` | 348 | Calls through a pointer | `UfiMlunGetInfo` | `MassStorageMlunGetParam` |
| `807f7f20` | `I43_SetUsbMode` | 32 | Short; only call is to `AppSetUsbMode` | `AppSetUsbMode` | `MonitorSum`, `ConnectComputer`, `ConnectPrinter`, `HCE_PCConstructor`, `Mount_P2` +5 |
| `807f7f40` | `I43_UsbConnect` | 32 | Short; only call is to `AppUsbConnect` | `AppUsbConnect` | `ProcessPowerBtnForUsbMode`, `ConnectComputer`, `GoToTheUsbMenu`, `ConnectPrinter`, `HCE_PCConstructor` +8 |
| `807f7f60` | `I43_GetUsbMode` | 44 | Short; only call is to `AppGetUsbMode` | `AppGetUsbMode` | `HcePtpDeviceInfoManipulation`, `HcePtpVendor`, `HcePtpDbInit`, `HcePtpDBDestroy`, `HcePtpExit` +2 |
| `807f7f8c` | `I43_RegisterMsMlunMedia` | 36 | Short; only call is to `AgentRegisterMsMlunMedia` | `AgentRegisterMsMlunMedia` | `Built_in_PC_SW` |
| `807f7fb0` | `I43_UfiSetMlunMediaParam` | 40 | Short; only call is to `MassStorageMlunSetParam` | `MassStorageMlunSetParam` | `Built_in_PC_SW` |
| `807f7fd8` | `I43_UfiGetMlunMediaParam` | 40 | Short; only call is to `MassStorageMlunGetParam` | `MassStorageMlunGetParam` | — |
| `807f8000` | `I43_UsbMultiResetConfiguration` | 32 | Short; only call is to `AppUsbMultiResetConfiguration` | `AppUsbMultiResetConfiguration` | `HCE_PCConstructor` |
| `807f8020` | `I43_UsbMultiAddConfiguration` | 48 | Short; only call is to `AppUsbMultiAddConfiguration` | `AppUsbMultiAddConfiguration` | `HCE_PCConstructor` |
| `807f8050` | `AppDpofGetAndResetError` | 16 | Data: `eDpofError` | — | `AppGetParamLong` |
| `807f8060` | `AppDpofSetLastError` | 32 | Data: `eDpofError`, `eCurrentDpofStatus` | — | `AppDpofInit`, `AppDpofReadWriteFile`, `AppDpofHeaderParam`, `AppDpofRelease`, `AppDpofSetParam` +28 |
| `807f8080` | `AppDpofGetError` | 12 | Returns `eDpofError` | — | — |
| `807f808c` | `AppDpofGetCurrentStatus` | 12 | Returns `eCurrentDpofStatus` | — | `AppGetParamLong` |

## Zcam/Zagents/Commands/AppDpof.c

8 functions, `807f8098` to `807f863c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807f8098` | `AppDpofInit` | 300 | Data: `hDpof` | `AgentsGetCaps`, `DpofGetObjectSize`, `PoolCreateEx`, `DpofInit`, `AppDpofSetLastError` | `OnDpofInit`, `I43_DPOFInit` |
| `807f81c4` | `AppDpofGetFileName` | 68 |  | `AgentsGetCaps` | `AppDpofReadWriteFile` |
| `807f8208` | `AppDpofReadWriteFile` | 704 | Data: `hDpof` | `AppDpofSetLastError`, `DpofSetChangedFile`, `AppMediaGetCurrentHandle`, `DpofLoad`, `DpofIsChangedFile` +13 | `AppDpofRelease`, `OnDpofReadWriteFile`, `I43_DPOFReadWriteFile` |
| `807f84c8` | `AppDpofHeaderParam` | 156 | Data: `hDpof` | `DpofSetChangedFile`, `DpofSetHeader`, `AppDpofSetLastError`, `DpofGetHeader` | `OnDPOFSetHeaderParam`, `OnDPOFGetHeaderParam`, `I43_DPOFSetHeaderParam`, `I43_DPOFGetHeaderParam` |
| `807f8564` | `AppDpofRelease` | 112 | Data: `hDpof` | `DpofRelease`, `AppDpofSetLastError`, `AppDpofReadWriteFile` | `OnDpofRelease`, `I43_DPOFRelease` |
| `807f85d4` | `AppDpofSetParam` | 56 | Data: `hDpof` | `DpofDbSetParam`, `AppDpofSetLastError` | `I43_DPOFSetParam` |
| `807f860c` | `AppDpofGetParam` | 48 | Data: `hDpof` | `DpofDbGetParam`, `AppDpofSetLastError` | `I43_DPOFGetParam` |
| `807f863c` | `AppDpofGetFilePath` | 388 | Texts: `JPG;TIF;MOV` | `AppMediaGetCurrentIdFunc`, `AppDcfGetCurrPath`, `AppDcfSeek`, `AppDpofSetLastError`, `AppDcfGetCurrentHandle` +2 | `AppDpofAddJob`, `AppDpofAddSrcToJob`, `AppDpofRemoveImage`, `AppDpofIsContainsImage`, `AppDpofGetImageData` |
