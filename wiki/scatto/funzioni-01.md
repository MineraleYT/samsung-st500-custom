# Scatto e salvataggio: funzioni, parte 1 di 1

[Inizio](../README.md) · [Scatto e salvataggio](README.md)

## Maker note

5 funzioni, da `80752490` a `80753000`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80752490` | `Write_MakerNote` | 1280 | Testi: `end_makernote_IFD pbyBuffer: %p`, `end_of_makernote_IFD : 0x%x`, `mn_offset_start : 0x%x`. Dati: `mn_ifd_offset`, `start_mn_offset`, `color_id` +1 | `GetAeMakerNoteCount`, `GetAeMakerNoteBuffer`, `memcpy`, `GetAfMakerNoteCount`, `GetAfMakerNoteBuffer` +10 | `HceCreateMakerNote` |
| `80752990` | `MakerNote_Get_EXIF` | 408 | Dati: `gCurrentImage` | `I43_SetMemLocationPtr`, `I43_GetImageEXIF`, `FAVORITE_ReadExifInfo`, `FR_DCM_IsOnTheFR` | `ViewImage_InitThumbnailData`, `PB_SetFileAttr`, `FR_Favorite_GetExifInfo` |
| `80752b28` | `reverse_file_info` | 152 | Dati: `gEndian` | — | `get_maker_note_tag` |
| `80752fdc` | `MakerNote_Read` | 36 | Breve; unica chiamata a `get_maker_note_tag`. Dati: `gCurrentImage` | `get_maker_note_tag` | `FAVORITE_ReadExifInfo`, `FR_ReadExifInfo` |
| `80753000` | `MakerNote_Update` | 48 | Breve; unica chiamata a `get_maker_note_tag`. Dati: `gCurrentImage`, `update_value` | `get_maker_note_tag` | `FAVORITE_UpdateExifInfo`, `FR_UpdateExifInfo` |

## Hce/System/Columbus/MakerNote/Read\_MakerNote.c

1 funzioni, da `80752bc0` a `80752bc0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80752bc0` | `get_maker_note_tag` | 1052 | Dati: `tag_count`, `gEndian`, `gMaker_Note_Buffer` +2 | `DirectFsFileOpen`, `DirectFsFileSeek`, `DirectFsFileRead`, `reverse_file_info`, `DirectFsFileClose` +3 | `MakerNote_Read`, `MakerNote_Update` |

## Zcam/Zcapture/Capture/StillImageCompress.c

9 funzioni, da `807be03c` a `807c32ac`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807be03c` | `StillHandleQuickPreview` | 2964 | Testi: `[BIG_DISP-SCALE-DISP] - Start`, `[BIG_DISP-SCALE-DISP] - End`, `[SCALE-DISP] - Start` +7. Dati: `uiAppImageProcessingEnable`, `gpsPhotoFrameSetting`, `pbyNin1Buffer` +8 | `CaptureGetCaps`, `StillCaptureGetDisplayFrame`, `LayerGetHandle`, `LayerQueuePop`, `CaptureUpdateState` +29 | `StillHandleQuickPreviewFirstField`, `StillHandleQuickPreviewYUV`, `StillCreateFile`, `CaptureOnImageCompress`, `CaptureOnFileCreate` |
| `807bebd0` | `StillHandleQuickPreviewFirstField` | 1352 | Testi: `<FQP> receive first Field`, `[FQP Field] create FQP - start`, `[FQP Field] create FQP - end` +10. Dati: `sAwb` | `memset`, `CaptureGetCaps`, `SensorWaitForField`, `TimingMark`, `CProfileGetSensorReadoutType` +11 | via puntatore: `StillCaptureFrame` |
| `807bf118` | `StillCreateThumbnails` | 4036 | Testi: `[SCALE-THUMB] - Start`, `[SCALE-THUMB] - End`, `[SCALE-SCREENNAIL] - Start` +18. Dati: `uiAppImageProcessingEnable`, `byBigThumbCreate`, `byScreennailCreate` | `CaptureGetCaps`, `memset`, `ApsCleanYuvBuffer`, `TimingMark`, `StillCaptureImageProcess` +20 | `StillHandleQuickPreviewYUV`, `StillCreateFile`, `CaptureOnImageCompress` |
| `807c00dc` | `StillHandleQuickPreviewYUV` | 500 | Testi: `[QPYUV] Start`, `[QPYUV] End - NO STORE`, `QP Thread Wait Exif Buf Alloc` +5 | `TimingMark`, `StillHandleQuickPreview`, `CaptureUpdateState`, `CaptureWaitForState`, `StillCreateThumbnails` +1 | via puntatore: `StillCreateFile` |
| `807c02d0` | `StillImageStoreStrip` | 460 | Testi: `StoreStrip: Invalid OP!`. Dati: `ulMaxCustomMarkerSize`, `uiInternalExifHeaderAllocation` | `PoolCallocEx`, `ApsFilePropPartitionAllocAndAdd`, `Printf_B`, `ApsFreeFileProp`, `PoolFreeEx` +3 | `StillImageCompressStripStart`, `StillCreateFile` |
| `807c049c` | `StillImageCompressStripStart` | 2172 | Testi: `_USB_COMPUTER`, `Failed to allocate PATH`, `_10MIN` +3. Dati: `uiAppImageProcessingEnable` | `_tx_event_flags_set`, `memset`, `StillResourceLock`, `CaptureFileStripListGetFirst`, `ApsCmpGetDqt` +42 | via puntatore: `StillCreateFile` |
| `807c0d18` | `StillImageCompressStripWait` | 52 |  | `CaptureWaitForState` | `StillCreateFile` |
| `807c0d4c` | `StillCreateFile` | 9568 | Testi: `[MAIN-CMP] - Start`, `StillHandleQuickPreviewYUV Start`, `LDC QP YUV` +24. Dati: `uiAppImageProcessingEnable`, `uwLastScaleFactor.1`, `sLastBrcContext.3` +16 | `ApsCmpAllocDqt`, `CProfileGetBrcOperation`, `CProfileUseMbcv`, `CalcMBCV`, `CProfileCreateDc` +80 | `CaptureOnImageCompress` |
| `807c32ac` | `CaptureOnImageCompress` | 3412 | Testi: `[PRE-YUV-MANIP] - Start`, `[PRE-YUV-MANIP] - End`, `Thumb 6` +8. Dati: `uiNin1SizeY`, `pbyNin1Buffer`, `uiNin1SizeX` +12 | `CaptureGetCaps`, `SensorGetExposure`, `SensorGetGain`, `TimingMark`, `HceCapturePreYUVManipulation` +29 | `StillFileCompressorMain`, `StillCaptureOnceMain` |

## Tra Zcam/Zcapture/Capture/StillImageCompress.c e Zcam/Zcapture/Services/ApsJpeg.c

5 funzioni, da `807c4000` a `807c4394`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807c4000` | `StillFileCompressorMain` | 144 |  | `ApsPipeReceive`, `CaptureOnImageCompress`, `ApsPipePost` | via puntatore: `StillFileCompressorStart` |
| `807c4090` | `StillFileCompressorStart` | 168 | Testi: `FileCompressor`. Dati: `txStillCompressMutex` | `_tx_mutex_get`, `ApsPipeIsOpen`, `_tx_mutex_put`, `ApsPipeOpen`, `OsThreadCreateEx` | `DirectImageSave`, `StillOnActive` |
| `807c4138` | `StillFileCompressorStop` | 32 | Breve; unica chiamata a `ApsPipeClose` | `ApsPipeClose` | `StillOnFileCompressExit` |
| `807c4158` | `CaptureInit` | 572 | Testi: `Still Capture Events`, `StillStore`, `StillCompress` +1. Dati: `txCaptureEvents`, `txStillStoreMutex`, `txStillCompressMutex` +1 | `CaptureGetCaps`, `ServerActivate`, `AppSetBootEvent`, `CaptureSetCaps`, `SensorGetCaps` +4 | `StillCaptureInit` |
| `807c4394` | `ApsSwJpegDecodeFnGet` | 12 | Restituisce `pfApsSwJpegDecode` | — | `LoadJpeg`, `ApsJpegDecode` |

## Zcam/Zcapture/Services/ApsJpeg.c

6 funzioni, da `807c43a0` a `807c7868`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807c43a0` | `ApsJpegLoadAppn` | 628 | Dati: `uwAPPnSize` | `JpegFindNextMarker`, `JpegRead`, `HceParseAPPn`, `PoolFreeEx`, `PoolCallocEx` | `ApsJpegLoad` |
| `807c4614` | `ApsJpegLoad` | 9156 | Testi: `Exif`, `MPF`, `ulNumberOfImages = 0x%x` +3. Dati: `uwAPPnSize`, `HceCaptureYUVManipulation` | `memset`, `PathGetJpegCodeSafetyMargin`, `PoolAllocEx`, `_fx_file_open`, `JpegClose` +26 | `LoadJpeg` |
| `807c69d8` | `ApsJpegFindEOIMarker` | 140 |  | — | `DirectDecompressEx`, `ApsJpegDecode` |
| `807c6a64` | `ApsCreateHuffmanTablesFromArray` | 584 | Dati: `ulHuffmanCustomDataSize`, `pbyHuffmanCustomData`, `byDht` +3 | `memcpy`, `PoolAllocEx`, `PoolFreeEx` | `BrowseSetMjpegParam` |
| `807c6cac` | `ApsJpegDecode` | 3004 | Testi: `Wrong compression format!!!`, `Not enough memory %d!!!`, `Bad quantization tables (3) !!!` +3. Dati: `ulCoachDhtOffset`, `byDht`, `pbyHuffmanCustomSize` +1 | `memset`, `ApsJpegFindEOIMarker`, `JpegOpen`, `JpegFindMarker`, `JpegGetMarkerAttrib` +16 | `DirectImageOpen`, `DirectAviGetYUVFrame`, `LoadAvi`, `ApsProcessJpeg`, `ApsEditMovieGetFrameData` +2 |
| `807c7868` | `ApsJpegCreateMarkers` | 1120 | Testi: `TEXT`, `EXIF size too small`. Dati: `pbyHuffmanCustomData`, `byDht`, `bySof` +5 | `JpegUserDataSubmit`, `JpegAddMarker`, `JpegSetMarkerAttrib`, `JpegGetCurrPos`, `JpegGetBuffer` +6 | `ApsJpegCreate`, `ApsExifCreateJpeg` |

## Tra Zcam/Zcapture/Services/ApsJpeg.c e Zcam/Zcapture/Services/ApsTiff.c

5 funzioni, da `807c7cc8` a `807c81f0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807c7cc8` | `ApsJpegCreateCodeWait` | 180 |  | `PathWait`, `PathGetCodeSize`, `PathDestroy`, `PathJpegCondense` | `StillCreateFile`, `ApsJpegCreateCode` |
| `807c7d7c` | `ApsJpegCreateCodeGo` | 596 | Dati: `pbyHuffmanCustomCode`, `pbyHuffmanCustomSize` | `memset`, `ApsCmpGetDqt`, `PathCreate`, `PathSetJpegFlags`, `PathSetJpegMinTime` +5 | `StillCreateFile`, `ApsJpegCreateCode` |
| `807c7fd0` | `ApsJpegCreateCode` | 176 |  | `ApsJpegCreateCodeGo`, `ApsJpegCreateCodeWait` | `DrcProcessImage`, `ApsJpegCreate`, `ApsExifCreateJpeg` |
| `807c8080` | `ApsJpegCreate` | 368 |  | `ApsJpegCreateMarkers`, `ApsJpegCreateCode` | `DirectCreateMovieFrame`, `DirectUpdateThumbnail`, `DirectAviCreateFrame`, `StillEncoderMain`, `StillCaptureImageTuneJpegEnc` +3 |
| `807c81f0` | `ApsJpegUpdateApp0` | 256 | Dati: `byApp0`, `ulJpegApp0Offset` | `memcpy` | `ApsAviWriteChunk` |

## Zcam/Zcapture/Services/ApsTiff.c

3 funzioni, da `807c82f0` a `807c9514`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807c82f0` | `ApsTiffCreateMPF` | 436 | Testi: `0100` | `TiffDbAddTag`, `PoolCallocEx` | `ApsTiffCreate`, `AppLoadFileExif`, `ApsExifCreateJpeg` |
| `807c84a4` | `ApsTiffCreate` | 4208 | Testi: `Zoran Corporation`, `n Corporation`, `rporation` +23. Dati: `ulAppMakerNoteSize`, `pbyAppMakerNoteBuff` | `TiffDbCreate`, `TiffDbAddTag`, `PoolAllocEx`, `PoolCallocEx`, `ApsTiffCreateMPF` | `AppInit` |
| `807c9514` | `ApsTiffLoad` | 3040 |  | `PoolAllocEx`, `_fx_file_open`, `PoolFreeEx`, `TiffOpenFile`, `TiffGetTag` +14 | `ApsLoadObject` |

## Tra Zcam/Zcapture/Services/ApsTiff.c e Zcam/Zcapture/Capture/StillTimeStamp.c

6 funzioni, da `807ca0f4` a `807cae48`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807ca0f4` | `GetDateStampIdealStripHeight` | 76 |  | — | `StillCaptureImageProcess` |
| `807ca140` | `StillCaptureGetStampBottomLine` | 12 | Restituisce `sDateStampRect+0xc` | — | `StillCaptureImageProcess` |
| `807ca14c` | `GetDateStampFormat` | 724 | Testi: `%02d:%02d:%02d%s`, `%04d%c%02d%c%02d`, `%s %02d:%02d%s` +2 | `RtcGetUserTime`, `localtime`, `sprintf`, `RtcGetBaseYear` | `StillCaptureStampDateEx`, `StillCaptureStampDateQuickPreview`, `StillCaptureDrawDateStamp`, `StillCaptureGetTimeStampLdc` |
| `807ca420` | `StillCaptureStampDateEx` | 972 | Dati: `sDcYuv`, `gszDateStamp`, `sDcYuv4` +1 | `GdiCreateDisplayContextEx`, `GdiCopyDisplayContext`, `GdiGetDeviceCaps`, `GdiCreateBitmapEx`, `GdiSelectBitmap` +14 | `StillCaptureStampDate`, `StillStampDateOnFrame`, `StillCaptureDrawDateStamp` |
| `807ca7ec` | `PasteDateStamp` | 1628 | Dati: `sDcYuv` | `GdiCreateDisplayContextEx`, `HcePreDateImprintManipulation`, `GdiGetDeviceCaps`, `GdiCreateBitmapEx`, `GdiSelectBitmap` +3 | `StillCaptureDrawDateStamp` |
| `807cae48` | `GetDateStampRect` | 892 | Dati: `sDcYuv` | `GdiCreateDisplayContextEx`, `CaptureGetCaps`, `GdiSetRect`, `GdiMapVirtualCoord`, `GdiDeflateRect` +4 | `StillCaptureDrawDateStamp` |

## Zcam/Zcapture/Capture/StillTimeStamp.c

8 funzioni, da `807cb1c4` a `807cc84c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807cb1c4` | `GenerateDateStamp` | 344 | Dati: `sDcYuv` | `GdiCreateDisplayContextEx`, `PoolAllocEx`, `memset`, `GdiGetTextSize`, `GdiSelectFont` +2 | `StillCaptureDrawDateStamp` |
| `807cb31c` | `DestroyDateStamp` | 44 | Breve; unica chiamata a `PoolFreeEx` | `PoolFreeEx` | `StillCaptureDrawDateStamp` |
| `807cb348` | `StillCaptureStampDateQuickPreview` | 2684 | Testi: `ABCD`. Dati: `sDcYuv` | `memset`, `CaptureGetCaps`, `GdiCreateDisplayContextEx`, `GetDateStampFormat`, `GdiGetTextSize` +9 | `StillHandleQuickPreview`, `StillCreateThumbnails` |
| `807cbdc4` | `StillCaptureStampDate` | 244 |  | `CaptureGetCaps`, `StillCaptureStampDateEx` | `StillHandleQuickPreview`, `StillCreateThumbnails`, `CaptureOnImageCompress` |
| `807cbeb8` | `StillStampDateOnFrame` | 160 | Dati: `hAppGrFont`, `AppSetParamArray` | `CaptureGetCaps`, `StillCaptureStampDateEx` | via puntatore: `StillMpeg4Main` |
| `807cbf58` | `StillCaptureDrawDateStamp` | 1504 | Testi: `[STAMP] - Start`, `[STAMP] - End`, `_VIDEO_OUT_NTSC` +2. Dati: `sDateStampExtRect`, `sDateStampRect`, `trace_record_file` | `CaptureGetCaps`, `CProfileGetProcessingMode`, `CProfileGetAttrib`, `TimingMark`, `GetDateStampFormat` +14 | `CaptureOnImageCompress` |
| `807cc538` | `GetDateStampRectLdc` | 788 | Dati: `sDcYuv` | `GdiCreateDisplayContextEx`, `CaptureGetCaps`, `GdiSetRect`, `GdiMapVirtualCoord`, `GdiDeflateRect` +5 | `StillCaptureGetTimeStampLdc` |
| `807cc84c` | `StillCaptureGetTimeStampLdc` | 668 | Dati: `sDateStampRect`, `sDateStampExtRect`, `sDcYuv` | `CaptureGetCaps`, `GetDateStampFormat`, `GetDateStampRectLdc`, `GdiCreateDisplayContextEx`, `PoolAllocEx` +5 | `StillImageCompressStripStart` |

## Tra Zcam/Zcapture/Capture/StillTimeStamp.c e Zcam/Zcapture/Commands/AppCapture.c

3 funzioni, da `807ccae8` a `807ccb54`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807ccae8` | `AppCaptureInit` | 32 | Breve; unica chiamata a `StillCaptureInit` | `StillCaptureInit` | in tabella: `sSectionInit` |
| `807ccb08` | `AppSetCaptureSequence` | 76 |  | `ApsPipeSend` | `I43_SetSequenceLength`, `OnSetSequenceLength` |
| `807ccb54` | `AppGetCaptureSequenceLength` | 20 | Breve; unica chiamata a `ApsPipeSend` | `ApsPipeSend` | `I43_GetSequenceLength`, `OnGetSequenceLength` |

## Zcam/Zcapture/Commands/AppCapture.c

8 funzioni, da `807ccb68` a `807cd43c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807ccb68` | `AppConfigCapture` | 1812 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `RANGE(ulOperand, APP_CONFIG_CAPTURE_JPEG_ROTATE_…`, `AUDIO: worng cmp format`. Dati: `uiStillScreennailCrIndex`, `uiStillQvgaCrIndex`, `uiStillThumbCrIndex` +3 | `ApsPipeSend`, `CaptureSetCaps`, `CProfileSetAttrib`, `ApsAudioWavSetRecSingleBufSize`, `__assfail` +2 | `AppSetParamLong`, `StillOnSetCompressionRatio`, `MonitorConfigCapture`, `I43_ConfigCapture`, `I43_ConfigCaptureEx` +1 |
| `807cd27c` | `AppConfigDramCapture` | 64 |  | `ApsPipeSend` | `I43_ConfigDRAMCapture`, `OnConfigDramCapture` |
| `807cd2bc` | `AppSetCompressionRatio` | 48 | Breve; unica chiamata a `ApsPipeSend` | `ApsPipeSend` | `MonitorSetCompressionRatio`, `I43_SetCompressionRatio`, `OnSetCompressionRatio` |
| `807cd2ec` | `AppConfirmStore` | 48 | Breve; unica chiamata a `ApsPipeSend` | `ApsPipeSend` | `I43_ConfirmStore`, `OnConfirmStore` |
| `807cd31c` | `AppGetCaptureStatus` | 28 | Breve; unica chiamata a `GetCaptureStatus` | `GetCaptureStatus` | `I43_GetCaptureStatus`, `OnGetCaptureStatus` |
| `807cd338` | `AppSetImageSize` | 216 |  | `ApsPipeSend` | `MonitorImageSize`, `AppPcVideoSetStreamConfig`, `I43_SetImageSize`, `OnSetImageSize` |
| `807cd410` | `AppSetCaptureDelay` | 44 | Breve; unica chiamata a `ApsPipeSend` | `ApsPipeSend` | — |
| `807cd43c` | `AppConfigNin1Mode` | 152 | Dati: `uiNin1SizeY`, `uiNin1SizeX` | `PoolFreeEx` | `I43_ConfigNin1Mode`, `OnConfigNin1Mode` |

## Tra Zcam/Zcapture/Commands/AppCapture.c e Zcam/Zcapture/Capture/StillCaptureUtils.c

14 funzioni, da `807cd4d4` a `807cd768`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807cd4d4` | `AppSetCustomQTs` | 32 | Breve; unica chiamata a `StillSetCustomQTs` | `StillSetCustomQTs` | `I43_SetCustomQTs`, `OnSetCustomQTs` |
| `807cd4f4` | `AppAudioAnnotationStop` | 8 | Breve; unica chiamata a `StillCaptureAAStop` | `StillCaptureAAStop` | `I43_AudioAnnotationStop` |
| `807cd4fc` | `AppSetYuvExtension` | 36 | Breve; unica chiamata a `StillSetYuvExtension` | `StillSetYuvExtension` | `I43_SetYuvExtension` |
| `807cd520` | `AppSetSensorDimensions` | 28 | Breve; unica chiamata a `StillCaptureSetSensorDimensions` | `StillCaptureSetSensorDimensions` | `I43_SetSensorDimensions` |
| `807cd53c` | `StillCreateAsynchAllocator` | 72 | Testi: `CaptAlloc` | `OsThreadCreateEx` | `StillCapturePrepareBuffers` |
| `807cd584` | `StillResourceLock` | 80 |  | `PathLock` | `DirectConvertRawToYuv`, `StillHandleQuickPreview`, `StillCreateThumbnails`, `StillImageCompressStripStart`, `StillCreateFile` +1 |
| `807cd5d4` | `StillResourceUnlock` | 76 |  | `PathUnlock` | `DirectConvertRawToYuv`, `StillHandleQuickPreview`, `StillCreateThumbnails`, `StillImageCompressStripStart`, `StillCreateFile` +1 |
| `807cd620` | `CaptureUpdateStateUnlock` | 16 | Breve; unica chiamata a `_tx_event_flags_set` | `_tx_event_flags_set` | `CaptureUpdateState`, `StillAsynchAllocator`, `StillCaptureCreate`, `StillCaptureDraftFrame` |
| `807cd630` | `StillCaptureSetEvent` | 20 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `txCaptureEvents` | `_tx_event_flags_set` | `StillOnModeEnd`, `StillOnConfirmStore`, `CaptureUpdateState`, `StillAsynchAllocator`, `StillCaptureReleaseYUV` +4 |
| `807cd644` | `StillCaptureClearEvent` | 20 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `txCaptureEvents` | `_tx_event_flags_set` | `StillShowQuickPreview`, `StillCaptureStampDateEx`, `StillCaptureSequenceMain`, `StillCaptureMain` |
| `807cd658` | `CaptureUpdateStateLock` | 48 | Breve; unica chiamata a `_tx_event_flags_get` | `_tx_event_flags_get` | `CaptureUpdateState`, `StillAsynchAllocator` |
| `807cd688` | `StillCaptureWaitForEvent` | 72 | Dati: `txCaptureEvents` | `_tx_event_flags_get` | `StillOnModeEnd`, `StillShowQuickPreview`, `StillCaptureStampDateEx`, `StillWaitPrevCapture`, `StillCapturePrepareBuffers` +3 |
| `807cd6d0` | `StillWaitPrevCapture` | 152 |  | `StillCaptureWaitForEvent`, `CProfileGetSensorDelay`, `OsThreadSleepMS` | `StillCapturePrepareDataBuffers` |
| `807cd768` | `CaptureUpdateState` | 360 |  | `CProfileGetBrcOperation`, `CProfileGetAttrib`, `CaptureUpdateStateLock`, `_tx_event_flags_set`, `_tx_event_flags_info_get` +3 | `StillHandleQuickPreview`, `StillHandleQuickPreviewYUV`, `StillImageCompressStripStart`, `StillCreateFile`, `CaptureOnImageCompress` +10 |

## Zcam/Zcapture/Capture/StillCaptureUtils.c

11 funzioni, da `807cd8d0` a `807ce238`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807cd8d0` | `StillYuvAllocator` | 168 | Testi: `Capture events have not been created` | `CaptureGetCaps`, `PoolAllocEx`, `CaptureUpdateState`, `OsSysHaltEx` | `StillCapturePrepareDataBuffers` |
| `807cd978` | `CaptureMemoryAllocate` | 1072 | Testi: `ORK_MENU_AF_LAMP_OFF`, `K_MENU_AF_LAMP_OFF`, `480P` +11. Dati: `uiInternalExifHeaderAllocation`, `ulMaxCustomMarkerSize`, `uiAppImageProcessingEnable` +8 | `memset`, `CaptureGetCaps`, `PoolAllocEx`, `PathGetDcGeometry`, `CaptureUpdateState` +1 | `StillCreateFile`, `CaptureOnImageCompress`, `StillJpegAllocator`, `StillAsynchAllocator`, `StillCapturePrepareExifBuffers` |
| `807cdda8` | `StillJpegAllocator` | 268 | Dati: `txAllocatorMutex` | `_tx_mutex_get`, `PoolAllocEx`, `CProfileCreateDc`, `_tx_mutex_put`, `StillCaptureCreateStripBuffer` +2 | `DirectImageSave`, `StillImageCompressStripStart`, `CaptureOnImageCompress`, `StillAsynchAllocator`, `StillCapturePrepareExifBuffers` +1 |
| `807cdeb4` | `StillAsynchAllocator` | 476 | Dati: `txAllocatorMutex`, `byBigThumbCreate`, `byScreennailCreate` +1 | `_tx_mutex_get`, `CaptureGetCaps`, `StillJpegAllocator`, `_tx_mutex_put`, `CaptureMemoryAllocate` +6 | via puntatore: `StillCreateAsynchAllocator` |
| `807ce090` | `CaptureWaitForState` | 88 |  | `_tx_event_flags_get` | `StillHandleQuickPreviewYUV`, `StillImageCompressStripStart`, `StillImageCompressStripWait`, `StillCreateFile`, `CaptureOnImageCompress` +4 |
| `807ce0e8` | `CaptureClearState` | 80 |  | `_tx_event_flags_set` | `StillImageCompressStripStart` |
| `807ce138` | `CaptureFileStripListInit` | 32 | Breve; unica chiamata a `ListReset` | `ListReset` | `StillImageCompressStripStart` |
| `807ce158` | `CaptureFileStripListGetCount` | 8 | Breve; unica chiamata a `ListGetCount` | `ListGetCount` | `StillImageCompressStripStart`, `StillCaptureFreeBuffers` |
| `807ce160` | `CaptureFileStripListAddObject` | 40 | Breve; unica chiamata a `ListAddTail` | `ListAddTail` | `StillImageCompressStripStart`, `StillCaptureCreateStripBuffer` |
| `807ce188` | `CaptureFileStripListRemoveObjectFromHead` | 176 |  | `ListGetHead`, `ListGetCount`, `ListRemove`, `PoolFreeEx` | `StillImageCompressStripStart`, `StillCaptureFreeBuffers` |
| `807ce238` | `CaptureFileStripListRemoveObjectFromTail` | 168 |  | `ListGetCount`, `ListGetTail`, `ListRemove`, `PoolFreeEx` | `StillImageCompressStripStart` |

## Tra Zcam/Zcapture/Capture/StillCaptureUtils.c e Zcam/Zcapture/Capture/CaptureProfile.c

6 funzioni, da `807ce2e0` a `807ce5d8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807ce2e0` | `CaptureFileStripListGetFirst` | 88 |  | `ListGetCount`, `ListGetHead` | `StillImageCompressStripStart`, `StillCreateFile` |
| `807ce338` | `CaptureFileStripListGetNext` | 8 | Breve; unica chiamata a `ListGetNext` | `ListGetNext` | `StillImageCompressStripStart` |
| `807ce340` | `CProfileInit` | 596 | Dati: `sProfiles` | — | `CaptureInit` |
| `807ce594` | `CProfileGet` | 16 | Dati: `psCurrProfile` | — | `AppGetParamLong`, `StillCreateFile`, `CProfileGetSensorReadoutType`, `StillCapturePrepareDataBuffers`, `StillCapturePrepareBuffers` +4 |
| `807ce5a4` | `CProfileSet` | 52 | Dati: `sProfiles`, `psCurrProfile` | — | `AppSetParamLong`, `StillCaptureStart` |
| `807ce5d8` | `CProfileSetCustom` | 92 | Testi: `Invalid profile ID, must be >= %d`. Dati: `psCurrProfile` | `Printf_B` | — |

## Zcam/Zcapture/Capture/CaptureProfile.c

1 funzioni, da `807ce634` a `807ce634`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807ce634` | `CProfileError` | 72 | Testi: `CProfileError: %d, %d!!!`, `CProfileErrror`. Dati: `_libc_data` | `fprintf`, `OsSysHaltEx` | `CProfileSetAttrib`, `CProfileGetAttrib` |

## Tra Zcam/Zcapture/Capture/CaptureProfile.c e Zcam/Zcapture/Capture/StillEmulation.c

25 funzioni, da `807ce67c` a `807cf1f4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807ce67c` | `CProfileSetAttrib` | 860 | Dati: `psCurrProfile` | `CProfileError` | `AppSetParamLong`, `AppConfigCapture` |
| `807ce9d8` | `CProfileGetAttrib` | 792 | Dati: `psCurrProfile` | `CProfileError` | `AppSetParamLong`, `AppGetParamLong`, `StillOnModeEnd`, `StillCreateFile`, `CaptureOnImageCompress` +13 |
| `807cecf0` | `CProfileGetNumOfRawBuffers` | 16 | Dati: `psCurrProfile` | — | `StillCapturePrepareDataBuffers` |
| `807ced00` | `CProfileGetSensorReadoutType` | 124 | Dati: `psCurrProfile` | `CaptureGetCaps`, `CProfileGet` | `StillCalibrationMain`, `StillHandleQuickPreviewFirstField`, `StillCaptureFrame`, `CaptureOnFileCreate` |
| `807ced7c` | `CProfileGetExtraCodeBufferPercent` | 16 | Dati: `psCurrProfile` | — | `StillCreateFile`, `StillCaptureGetFileSize` |
| `807ced8c` | `CProfileGetBrcOperation` | 212 | Dati: `psCurrProfile`, `bEnforceFullBRC` | `CaptureGetCaps` | `StillCreateFile`, `CaptureUpdateState`, `CProfileGetProcessingMode`, `CProfileIsProcessCompressParallel`, `StillCaptureImageTuneProcess` +1 |
| `807cee60` | `CProfileGetProcessingMode` | 112 | Dati: `psCurrProfile` | `CProfileGetBrcOperation` | `StillCreateFile`, `CaptureOnImageCompress`, `StillCaptureDrawDateStamp`, `CProfileGetCompressionDelayFromNow`, `StillCaptureImageProcess` |
| `807ceed0` | `CProfileUseMbcv` | 16 | Dati: `psCurrProfile` | — | `StillImageCompressStripStart`, `StillCreateFile`, `StillCaptureCreateStripBuffer` |
| `807ceee0` | `CProfileCreateDc` | 56 | Dati: `psCurrProfile` | — | `StillCreateFile`, `StillJpegAllocator`, `StillCaptureCreateExtraPools` |
| `807cef18` | `CProfileGetDisplayScheme` | 16 | Dati: `psCurrProfile` | — | `StillCaptureCreate` |
| `807cef28` | `CProfileGetThumbnailsScheme` | 16 | Dati: `psCurrProfile` | — | `StillCaptureCreate` |
| `807cef38` | `CProfileGetCompressionDelayFromNow` | 156 | Dati: `psCurrProfile` | `CProfileGetProcessingMode` | `StillCreateFile` |
| `807cefd4` | `CProfileGetSensorDelay` | 200 | Dati: `psCurrProfile`, `bEnforceFullBRC` | `CaptureGetCaps` | `StillWaitPrevCapture`, `StillCapturePrepareDataBuffers` |
| `807cf09c` | `CProfileGetMemoryMode` | 16 | Dati: `psCurrProfile` | — | `StillCreateFile`, `StillCapturePrepareExifBuffers`, `StillCapturePrepareDataBuffers`, `StillCaptureFreeRaw`, `StillCaptureFrame` +2 |
| `807cf0ac` | `CProfileGetRawReadMode` | 24 | Dati: `psCurrProfile` | — | `StillCalibrationMain`, `StillHandleQuickPreviewFirstField`, `StillCaptureImageProcess`, `CaptureOnFileCreate` |
| `807cf0c4` | `CProfileGetCompressorTimingMode` | 16 | Dati: `psCurrProfile` | — | `StillCreateFile` |
| `807cf0d4` | `CProfielGetCompressionMode` | 24 | Dati: `psCurrProfile` | — | `StillCreateFile` |
| `807cf0ec` | `CProfileIsProcessCompressParallel` | 80 | Dati: `psCurrProfile` | `CProfileGetBrcOperation` | `StillCreateFile`, `StillCaptureFrame`, `CaptureOnFileCreate` |
| `807cf13c` | `CProfileRawSpacingEnabled` | 28 | Dati: `psCurrProfile`, `sProfiles` | — | `StillCanCaptureImage`, `StillCaptureFrame`, `StillCaptureDraftFrame` |
| `807cf158` | `CProfileGetCodeAllocationMode` | 24 | Dati: `psCurrProfile` | — | `CaptureVirtualAllocJpgBuffer`, `StillCaptureFrame` |
| `807cf170` | `CProfileSetSensorExtraTiming` | 92 | Dati: `sProfiles` | — | `StillCaptureSequenceMain`, `CaptureOnFileCreate` |
| `807cf1cc` | `CProfileEnforceFullBrc` | 16 | Dati: `bEnforceFullBRC` | — | `AppSetParamLong` |
| `807cf1dc` | `CProfileGetPostDataStampEnabled` | 16 | Dati: `psCurrProfile` | — | `CaptureOnImageCompress` |
| `807cf1ec` | `StillEmulationParamsSetDefaults` | 8 |  | — | — |
| `807cf1f4` | `StillEmulationParamsCreate` | 132 | Testi: `**** EmulationParamsCreate()`, `**** size: %d`, `**** ulOperation: %d` | `Printf_B` | `StillOnSetEmulationParams` |

## Zcam/Zcapture/Capture/StillEmulation.c

27 funzioni, da `807cf278` a `807d46ac`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807cf278` | `StillEmulationParamsDestroy` | 44 |  | `PoolFreeEx` | `StillOnSetEmulationParams` |
| `807cf2a4` | `StillOnSetEmulationParams` | 232 | Testi: `StillOnSetEmulationParams`, `ulOperation: %d`, `ulVersion: %d` +1. Dati: `pvEmulationParams` | `Printf_B`, `StillEmulationParamsDestroy`, `StillEmulationParamsCreate`, `memcpy` | `AppSetEmulationParams` |
| `807cf38c` | `StillOnGetEmulationsParams` | 28 | Dati: `pvEmulationParams` | — | — |
| `807cf3a8` | `StillCaptureImageTuneImix` | 8 | Vuota: non fa nulla | — | — |
| `807cf3b0` | `StillCaptureImageTuneFaceDetection` | 8 | Vuota: non fa nulla | — | — |
| `807cf3b8` | `StillCaptureRawFromRawOut` | 436 |  | `CaptureGetCaps`, `SensorGetCaps`, `memcpy` | `StillCalibrationMain` |
| `807cf56c` | `StillCaptureRawFromRawIn` | 464 | Dati: `uiStillImageProcessingEnable`, `sStillSensorStartParam` | `CaptureGetCaps`, `SensorOpenCustom`, `StillImgProcessUpdate`, `SensorSetDramWindow`, `SensorSetActiveWindow` +12 | `StillCaptureFrame` |
| `807cf73c` | `StillCaptureAllocEmulationBuffer` | 5284 | Testi: `Emulation buffer (Face Detection) - 0x%x`, `Emulation buffer (Jpeg Decoding) - 0x%x %dx%d`, `Emulation buffer (Jpeg Decoding Input) - 0x%x %d…` +29. Dati: `pbyStillEmulationInAddr`, `pbyStillEmulationOutAddr`, `uiStillEmulationOutputWidth` +16 | `PoolAllocEx`, `Printf_B`, `PoolFreeEx`, `CaptureGetCaps`, `CaptureSetCaps` +4 | `StillOnConfigDramCapture` |
| `807d0be0` | `StillCaptureImageTuneScale` | 708 | Dati: `uiStillEmulationInputHeight`, `uiStillEmulationOutputWidth`, `uiStillEmulationOutputHeight` +6 | `CaptureSetCaps`, `StillCaptureImageProcessCreatePath`, `CaptureGetCaps`, `PathSetSubImageCfg`, `PathSubmit` +8 | `StillCaptureDramMain` |
| `807d0ea4` | `StillCaptureImageTuneProcess` | 868 | Testi: `*************  STILL_BLACK_LEVEL_CORRECTION_FILT…`, `address of data: 0x%x`, `*************  STILL_LENS_SHADING_CORRECTION_FIL…` +3. Dati: `pvImageProcessing` | `CProfileGetBrcOperation`, `CaptureSetCaps`, `StillCaptureImageProcessCreatePath`, `Printf_B`, `CaptureGetCaps` +12 | `CaptureOnFileCreate` |
| `807d1208` | `StillCaptureImageTuneSetEditImageParams` | 52 | Dati: `uwStillEmulationEditImageParams` | — | `AppEditImage` |
| `807d123c` | `StillCaptureImageTuneLdc` | 1448 | Testi: `Bypass Ldc path`. Dati: `uiAppImageProcessingEnable`, `uiStillEmulationInputWidth`, `uiStillEmulationOutputWidth` +4 | `CaptureSetCaps`, `memset`, `StillOnGetImageProcessing`, `PathGetLdcGeometry`, `PoolAllocEx` +15 | `StillCaptureDramMain` |
| `807d17e4` | `StillCaptureImageTuneDrc` | 248 | Dati: `uiStillEmulationInputWidth`, `pbyStillEmulationInAddr`, `uiStillEmulationInputHeight` +1 | `CaptureSetCaps`, `DrcProcessImage`, `CaptureGetCaps`, `OsThreadSleepMS` | `StillCaptureDramMain` |
| `807d18dc` | `StillCaptureImageTuneIpp` | 508 | Testi: `psInBuffer: %d %d %d %d %d %d 0x%X`, `psOutBuffer: %d %d %d %d %d %d 0x%X`. Dati: `_libc_data`, `uiStillEmulationInputWidth`, `uiStillEmulationInputHeight` +6 | `CaptureSetCaps`, `fprintf`, `AppImageProcessingSetIppGammaContext`, `AppImageProcessingSetLscForAnrContext`, `SensorSetSyncs` +9 | `StillCaptureDramMain` |
| `807d1ad8` | `StillCaptureImageTuneJpegEnc` | 1288 | Testi: `Failed to create flip path`, `Flip Path FAILED`, `Jpeg path SUCCESSFUL` +5. Dati: `uiStillImageCrIndex`, `uiStillEmulationInputHeight`, `uiStillEmulationInputWidth` +1 | `CaptureGetCaps`, `memset`, `CaptureSetCaps`, `PathCreate`, `PathSubmit` +12 | `StillCaptureDramMain` |
| `807d1fe0` | `StillCaptureImageTuneJpegDec` | 368 | Testi: `Decoding succeeded: Result Size is %d X %d`. Dati: `uiStillEmulationInputHeight`, `uiStillEmulationInputWidth`, `pbyStillEmulationInAddr` +3 | `CaptureSetCaps`, `ApsJpegDecode`, `Printf_B`, `CaptureGetCaps`, `OsThreadSleepMS` | `StillCaptureDramMain` |
| `807d2150` | `AnalyzeDistortionProgressFunc` | 148 | Testi: `point %4d / %4d` | `CaptureSetCaps`, `Printf_B` | via puntatore: `StillImageTuneAnalyzeDistortion` |
| `807d21e4` | `FitModelProgressFunc` | 188 | Testi: `fit-model %03d%%` | `__floatsidf`, `__muldf3`, `__divdf3`, `__adddf3`, `floor` +3 | `StillImageTuneFitCAModel` |
| `807d22a0` | `StillImageTuneAnalyzeDistortion` | 540 | Testi: `StillImageTuneAnalyzeDistortion: Invalid image d…`, `Analyze distortion: unknown or unsupported image…`, `StillImageTuneAnalyzeDistortion: Dot radius is 0…` +2. Dati: `pbyStillEmulationInAddr`, `uiStillEmulationInputWidth`, `uiStillEmulationInputHeight` +3 | `CaptureGetCaps`, `CaptureSetCaps`, `fwrite`, `OsSysHaltEx`, `PoolCallocEx` +3 | `StillCaptureDramMain` |
| `807d24bc` | `StillImageTuneFitCAModel` | 236 | Testi: `Fit Model: elliptic analysis = %s`, `true`, `false`. Dati: `pbyStillEmulationAuxiliaryInput`, `uiStillEmulationInputWidth`, `uiStillEmulationInputHeight` +1 | `CaptureSetCaps`, `CaptureGetCaps`, `Printf_B`, `CaFitModel`, `CaCreateImagetuneBlock` +2 | `StillCaptureDramMain` |
| `807d25a8` | `ActivateStatisticsImageProcessing` | 440 | Dati: `uiIpsImageProcessingEnable`, `pvIpsImageProcessing` | `PathSetImageProcessing`, `PathImageProcessingEnable` | `ActivaeStatisticsAwb2`, `StillImageTuneStatistics` |
| `807d2760` | `ActivaeStatisticsAwb2` | 324 |  | `PathStatisticsSetGeometry`, `PathStatisticsEnable`, `PathSetBufferById`, `ActivateStatisticsImageProcessing`, `PathStatisticsParamsCreate` +5 | `StillImageTuneStatisticsImage` |
| `807d28a4` | `ArrangeAwbImage` | 592 | Testi: `ulStartLine: %d`, `ulLineNum: %d`. Dati: `uiStillEmulationInputWidth` | `Printf_B` | `StillImageTuneStatisticsImage` |
| `807d2af4` | `StillImageTuneStatisticsImage` | 1956 | Testi: `AWB2 was called 4 times to construct output imag…`, `output image generating ended`. Dati: `uiStillEmulationInputFormat`, `uiStillEmulationInputWidth`, `uiStillEmulationInputHeight` +4 | `CaptureSetCaps`, `CaptureGetCaps`, `PathCreate`, `ActivaeStatisticsAwb2`, `Printf_B` +5 | `StillCaptureDramMain` |
| `807d3298` | `StillImageTuneStatistics` | 2976 | Testi: `*****************************`, `STILL_IMAGE_FORMAT_RAW_12`, `AWB2 Decimation summery:` +14. Dati: `uiStillEmulationInputFormat`, `sStatisticsEnable`, `uiStillEmulationInputWidth` +5 | `CaptureSetCaps`, `ApsStatisticsStructureLock`, `CaptureGetCaps`, `PathCreate`, `PathStatisticsSetInterruptState` +17 | `StillCaptureDramMain` |
| `807d3e38` | `StillImageTuneIpu` | 2164 | Testi: `sRawFrame.pbyBuffer 0x%x`, `sRawFrame.uiWidth %d`, `sRawFrame.uiHeight %d` +29. Dati: `uiStillEmulationOutputWidth`, `uiStillEmulationOutputHeight`, `uiStillImageProcessingEnable` +2 | `SensorGetCaps`, `PoolCallocEx`, `CaptureGetCaps`, `Printf_B`, `CaptureSetCaps` +16 | — |
| `807d46ac` | `StillImageTuneIpuC10` | 2260 | Testi: `[DBG]: %s(%d)(0x%08X): WORKAROUND - Vertical Sca…`, `Processing Sub Image = %d / %d`. Dati: `uiStillEmulationInputWidth`, `uiStillEmulationInputHeight`, `uiStillEmulationOutputHeight` +10 | `CaptureGetCaps`, `CaptureSetCaps`, `PathCreate`, `PathSetThreshold`, `DebugIsPrint` +18 | `StillCaptureDramMain` |

## Tra Zcam/Zcapture/Capture/StillEmulation.c e Zcam/Zcapture/Capture/CaptureVirtual.c

3 funzioni, da `807d4f80` a `807d5a0c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807d4f80` | `StillCaptureDramMain` | 748 | Testi: `uiStillEmulationOperation: %d`, `uiStillEmulationInputWidth: %d`, `uiStillEmulationInputHeight: %d` +7. Dati: `uiStillEmulationOperation`, `uiStillEmulationInputWidth`, `uiStillEmulationInputHeight` +5 | `HostPostMessage`, `AppSetStatusMode`, `Printf_B`, `CaptureGetCaps`, `ApsPipePost` +13 | via puntatore: `StillCaptureStart` |
| `807d526c` | `GetPagesOrder` | 1952 |  | `PoolAllocEx`, `PoolFreeEx` | `CaptureVirtualInit` |
| `807d5a0c` | `GetExtraPagesAmount` | 368 | Dati: `sConsumeOrder`, `sReleaseOrder` | — | `CaptureVirtualInit` |

## Zcam/Zcapture/Capture/CaptureVirtual.c

9 funzioni, da `807d5b7c` a `807d7688`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807d5b7c` | `CaptureVirtualInit` | 1820 | Dati: `bMemoryModeVirtual`, `uiStillImageProcessingEnable`, `sExtraBuffer` +11 | `SensorGetCaps`, `CaptureSetCaps`, `PoolAllocEx`, `SensorGetFields`, `CaptureGetCaps` +15 | `StillCaptureFrame` |
| `807d6298` | `CaptureVirtualStageEnd` | 116 | Dati: `sBuffers` | `PoolFreeEx` | `CaptureVirtualEnd`, `CaptureVirtualSendEvent` |
| `807d630c` | `CaptureVirtualGetAddress` | 412 | Testi: `Required buffer is not handled by virtual module…`, `FD_PB_SLIDE_SHOW_IMAGES`. Dati: `sBuffers`, `sExtraBuffer`, `sCodeExtraBuffer` +1 | `OsSysHaltEx`, `PoolAllocPagesEx`, `PoolAllocEx`, `PoolCommitPages` | `StillCapturePrepareDataBuffers`, `CaptureOnFileCreate` |
| `807d64a8` | `CaptureVirtualEnd` | 496 | Dati: `bMemoryModeVirtual`, `sBuffers`, `hPagePool` +4 | `CaptureVirtualStageEnd`, `PoolFreePagesEx`, `PoolDestroy`, `PoolFreeEx` | `CaptureVirtualSendEvent` |
| `807d6698` | `CaptureVirtualSendEvent` | 3980 | Testi: `!!!!!!!!!!!!!! OnEventCodeMemoryLack CMP`, `LAY_SET_FULL`, `CAP_DISPLAY_SET_BASIC` +2. Dati: `sBuffers`, `sReleaseOrder`, `hPagePool` +8 | `PoolFreePagesEx`, `CaptureVirtualStageEnd`, `PoolGetPagesEx`, `PoolAllocEx`, `PoolCommitPages` +8 | `StillCreateFile`, `StillCaptureFrame`, `StoreOnSave`, `StillStoreMain`, `StillCaptureImageProcess` |
| `807d7624` | `CaptureVirtualGetPagesPool` | 12 | Restituisce `hPagePool` | — | `CaptureVirtualAllocJpgBuffer`, `StillCaptureFrame` |
| `807d7630` | `CaptureVirtualGetBufferPool` | 40 | Dati: `sBuffers` | — | `StillCreateFile` |
| `807d7658` | `CaptureVirtualIsCodeMemoryLackRecoverable` | 48 | Dati: `uiMappingMode`, `sBuffers` | — | `CaptureVirtualAllocJpgBuffer` |
| `807d7688` | `CaptureVirtualAllocJpgBuffer` | 240 | Dati: `hGlobalPool` | `CaptureVirtualIsCodeMemoryLackRecoverab…`, `CProfileGetCodeAllocationMode`, `CaptureVirtualGetPagesPool`, `PoolAllocEx`, `PoolAllocPagesEx` | `StillCapturePrepareExifBuffers` |

## Tra Zcam/Zcapture/Capture/CaptureVirtual.c e Zcam/Zcapture/Commands/AppExif.c

7 funzioni, da `807d7778` a `807d7960`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807d7778` | `AppExifGetDateTime` | 124 | Dati: `gbAccessByName`, `szAccessFileName` | `memset`, `AppGetCurrentObject`, `ApsGetImageExif` | `I43_GetImageDateTime`, `OnGetImageDateTime` |
| `807d77f4` | `AppSetDbExif` | 60 |  | `ApsSetDbExif` | `I43_SetImageEXIF`, `OnSetImageExif` |
| `807d7830` | `AppUpdateImageExif` | 88 | Dati: `gbAccessByName`, `szAccessFileName` | `ApsUpdateImageExif` | `I43_UpdateImageEXIF` |
| `807d7888` | `AppGetImageExif` | 96 | Dati: `gbAccessByName`, `szAccessFileName` | `ApsGetImageExif` | `I43_GetImageEXIF`, `DpsGetCurrentDate`, `OnGetImageExif` |
| `807d78e8` | `AppUpdateImageExifByName` | 56 |  | `ApsUpdateImageExif` | `I43_UpdateImageEXIFByName` |
| `807d7920` | `AppGetImageExifByName` | 64 |  | `ApsGetImageExif` | `I43_GetImageEXIFByName` |
| `807d7960` | `AppGetImageExifByNameEx` | 72 |  | `ApsGetImageExifEx` | `I43_GetImageEXIFByNameEx` |

## Zcam/Zcapture/Commands/AppExif.c

4 funzioni, da `807d79a8` a `807d7ae4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807d79a8` | `AppTiffReplaceMakerNote` | 216 | Dati: `ulAppMakerNoteSize`, `pbyAppMakerNoteBuff`, `hSmallGlobalPool` | `TiffDbDeleteTag`, `PoolCallocEx`, `TiffDbAddTag` | `AppSetParamLong`, `EditImageSave`, `ApsSnapshotSnapshotSave` |
| `807d7a80` | `AppTiffSetDbHandle` | 88 | Dati: `hAppTiffDb`, `ulAppMakerNoteSize`, `pbyAppMakerNoteBuff` | `TiffDbGetTag` | `EditImageSave`, `ApsSnapshotSnapshotSave`, `ApsUpdateImageExif` |
| `807d7ad8` | `AppTiffGetDbHandle` | 12 | Restituisce `hAppTiffDb` | — | `AppSetParamLong`, `EditImageSave`, `EditImageSaveThm`, `ApsSnapshotSnapshotSave`, `ApsExifCreateJpeg` +3 |
| `807d7ae4` | `AppLoadFileExif` | 736 | Dati: `byScreennailCreate` | `PoolAllocEx`, `_fx_file_open`, `ApsExifGetTiffOffset`, `TiffOpenFile`, `TiffDbCreate` +9 | `EditImageSave`, `ApsSnapshotSnapshotSave`, `ApsUpdateImageExif` |

## Zcam/Zcapture/Capture/AudioAnnotation.c

8 funzioni, da `807d7dc4` a `807d84e4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807d7dc4` | `AAAddTask` | 176 | Dati: `psState`, `uwSecsAfterCapture`, `uwSecsBeforeCapture` | `PoolAllocEx`, `_tx_queue_send` | `StillCaptureMain` |
| `807d7e74` | `AAUpdateLastTaskFileName` | 136 | Testi: `wav`. Dati: `psState` | `PoolAllocEx`, `strcpy`, `strlen`, `_tx_queue_send` | `StoreOnSaveGetResource` |
| `807d7efc` | `AAMoveToNextTask` | 80 | Dati: `psState` | `_tx_queue_receive` | `AAThreadProc` |
| `807d7f4c` | `AAFlushCurrentTask` | 476 | Dati: `psState` | `_tx_queue_receive`, `AppMediaGetCurrentHandle`, `ApsWavPrepareWavFile`, `ApsWavPrepareRiffFile`, `ApsWavWriteChunk` +2 | `AACleanup`, `AAThreadProc` |
| `807d8128` | `AAFlushCurrentTaskConcurrently` | 396 | Dati: `psState` | `_tx_queue_receive`, `AppMediaGetCurrentHandle`, `ApsWavPrepareWavFile`, `ApsWavPrepareRiffFile`, `CaptureSetCaps` +4 | via puntatore: `AAThreadProc` |
| `807d82b4` | `AATerminate` | 28 | Dati: `psState` | — | `StillOnSetAudioAnnotationEnabled` |
| `807d82d0` | `AACleanup` | 532 | Dati: `psState` | `_tx_queue_receive`, `AAFlushCurrentTask`, `AudioStop`, `AudioWait`, `AudioGetBuffer` +3 | `AAPreInit`, `AAThreadProc` |
| `807d84e4` | `AAPreInit` | 960 | Testi: `Failed to initialize`, `AATaskQueue`, `AAFileNameQueue`. Dati: `psState`, `uwSecsAfterCapture`, `uwSecsBeforeCapture` +4 | `PoolCallocEx`, `AudioOpen`, `Printf_B`, `AACleanup`, `AudioQuery` +4 | `SpawnAudioAnnotationThread` |

## Tra Zcam/Zcapture/Capture/AudioAnnotation.c e Zcam/Zcapture/Capture/StillCaptureAlloc.c

3 funzioni, da `807d88a4` a `807d8aa8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807d88a4` | `AAThreadProc` | 488 | Testi: `AAFlushThread`. Dati: `psState` | `AudioGetBuffer`, `AudioSetBuffer`, `AAMoveToNextTask`, `AAFlushCurrentTask`, `AACleanup` +2 | via puntatore: `SpawnAudioAnnotationThread` |
| `807d8a8c` | `AAIsActive` | 28 | Dati: `psState` | — | `SpawnAudioAnnotationThread`, `StillCaptureMain`, `StoreOnSaveGetResource` |
| `807d8aa8` | `CalcAnrBufferSize` | 212 |  | `PathHqGetBufferGeometrybyId` | `StillCaptureCreateExtraPools`, `StillCaptureCreateIQBuffers` |

## Zcam/Zcapture/Capture/StillCaptureAlloc.c

12 funzioni, da `807d8b7c` a `807dad08`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807d8b7c` | `StillCaptureCreateExtraPools` | 1552 | Testi: `Waste of memory`, `_AREA_SMART_TOUCH_AF`. Dati: `uiInternalExifHeaderAllocation`, `ulMaxCustomMarkerSize`, `byBigThumbCreate` +8 | `CProfileGetAttrib`, `PoolAllocEx`, `CaptureSetCaps`, `CaptureGetCaps`, `StillCaptureGetFileSize` +7 | `StillCapturePrepareBuffers` |
| `807d918c` | `StillCaptureCreateStripBuffer` | 752 |  | `PoolFreeEx`, `CProfileUseMbcv`, `PoolAllocEx`, `CaptureFileStripListAddObject`, `CaptureWaitForState` +3 | `StillImageCompressStripStart`, `StillJpegAllocator` |
| `807d947c` | `StillCaptureCreateYUVBuffers` | 304 |  | `LayerGetHandle`, `DisplayGetCaps`, `PoolAllocEx`, `LayerQueuePush`, `LayerQueueEnable` +2 | `StillCapturePrepareBuffers` |
| `807d95ac` | `StillCaptureReleaseYUV` | 244 | Dati: `bStillDisplayBufferKeep` | `LayerGetHandle`, `LayerModeEnd`, `LayerWaitEvent`, `LayerQueueContinue`, `LayerQueueDisable` +6 | `StillCaptureReleaseExtraPools`, `StillCaptureFreeRaw`, `StillCaptureSequenceMain`, `StillCaptureMain` |
| `807d96a0` | `StillCaptureCreateIQBuffers` | 348 |  | `StillImgProcessHqNrMode`, `CaptureUpdateState`, `CaptureGetCaps`, `StillImgProcessHqNrConvertFilterSize2De…`, `CalcAnrBufferSize` +1 | `StillAsynchAllocator`, `StillCapturePrepareBuffers`, `StillCaptureRawFromSensorEx`, `StillCaptureImageProcess` |
| `807d97fc` | `StillCaptureReleaseIQBuffers` | 96 |  | `PoolFreeEx` | `StillCaptureImageProcess` |
| `807d985c` | `StillCaptureReleaseExtraPools` | 1132 |  | `CaptureGetCaps`, `CProfileGetAttrib`, `PoolAllocEx`, `PoolDestroy`, `CaptureSetCaps` +2 | `StillCaptureSequenceMain` |
| `807d9cc8` | `StillCapturePrepareExifBuffers` | 544 | Dati: `uiAppImageProcessingEnable`, `uiStillImageCrIndex` | `StillCaptureGetFileSize`, `UpdateNumOfPendingImages`, `CProfileGetMemoryMode`, `CaptureGetCaps`, `ApsFilePropPartitionFindByIndex` +5 | `StillCapturePrepareBuffers` |
| `807d9ee8` | `StillCapturePrepareDataBuffers` | 2128 | Testi: `[ERR]: %s(%d): Assert Failed`, `Yuv AsynchAlloc`, `Failed assertion '%s' at line %d of '%s'.` +2. Dati: `uiAppImageProcessingEnable`, `pbyNin1Buffer`, `uiNin1SizeX` +2 | `CProfileGetNumOfRawBuffers`, `SensorGetCaps`, `CaptureGetCaps`, `CaptureSetCaps`, `CProfileGetMemoryMode` +18 | `StillCapturePrepareBuffers` |
| `807da738` | `StillCapturePrepareBuffers` | 1012 | Dati: `hGlobalPool` | `CProfileGet`, `StillCapturePrepareDataBuffers`, `StillCaptureCreateYUVBuffers`, `CProfileGetAttrib`, `CaptureGetCaps` +7 | `StillCaptureFrame`, `StillCaptureDraftFrame` |
| `807dab2c` | `StillCaptureFreeBuffers` | 476 |  | `PoolFreeEx`, `CaptureFileStripListGetCount`, `CaptureFileStripListRemoveObjectFromHead`, `CaptureGetCaps`, `CProfileGet` +2 | `StillCreateFile`, `CaptureOnImageCompress`, `CaptureOnFileCreate` |
| `807dad08` | `StillCaptureFreeRaw` | 296 |  | `CProfileGetMemoryMode`, `PoolFreeEx`, `CProfileGetAttrib`, `CaptureGetCaps`, `StillCaptureReleaseYUV` | `StillCreateFile` |

## Zcam/Zcapture/Services/ApsExif.c

10 funzioni, da `807dae30` a `807ddb78`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807dae30` | `QvgaMakerNoteCreate` | 392 | Dati: `ulAppBigThumbnailSize`, `ulAppMakerNoteSize`, `pbyAppMakerNoteBuff` | `StillGetDqt`, `ApsJpegCreate`, `PoolFreeEx`, `HceCreateMakerNote` | `ApsExifCreateJpeg`, `ApsExifCreateTiff` |
| `807dafb8` | `ApsExifCreateJpeg` | 4920 | Testi: `%04d:%02d:%02d %02d:%02d:%02d`, `JPEG code size = %d`, `Actual file size - %d` +3. Dati: `uwAPPnSize`, `ulAppMakerNoteSize`, `uiInternalExifHeaderAllocation` +6 | `ListReset`, `JpegOpen`, `JpegAddMarker`, `AppTiffGetDbHandle`, `TiffDbLock` +32 | `EditImageSave`, `EditImageSaveThm`, `StillEncoderMain`, `ApsSnapshotImageCompress`, `StillCreateFile` |
| `807dc2f0` | `ApsExifCreateTiff` | 1888 | Testi: `0200`, `%04d:%02d:%02d %02d:%02d:%02d`, `Patched maker note with offset %d and size %d`. Dati: `ulAppMakerNoteSize` | `AppTiffGetDbHandle`, `TiffDbLock`, `TiffDbToFileSize`, `PoolAllocEx`, `TiffDbToFile` +15 | `StillCreateFile` |
| `807dca50` | `ApsExifSeek` | 764 | Testi: `ApsExifSeek`, `Exif` | `Printf_B`, `TiffOpenFile`, `TiffGetTag`, `TiffClose`, `_fx_file_seek` +6 | `PtpGetObjectInfoHandler`, `PtpGetThumbHandler`, `OnXmtThumbnail` |
| `807dcd4c` | `ApsSetDbExif` | 444 |  | `AppTiffGetDbHandle`, `TiffDbDeleteTag`, `TiffGetDataSize`, `TiffIsDataTag`, `TiffDbAddTag` +2 | `EditImageSaveThm`, `AppSetDbExif` |
| `807dcf08` | `ApsExifGetTiffOffset` | 192 |  | `JpegOpenFile`, `JpegCheckMarker`, `JpegFindMarker`, `JpegClose` | `AppLoadFileExif`, `ApsGetImageExif`, `ApsGetImageExifEx`, `ApsUpdateImageExif` |
| `807dcfc8` | `ApsGetImageExif` | 712 | Dati: `ulFileHandleOverride` | `AppMediaGetCurrentHandle`, `AppDcfGetObjectInfo`, `AppMediaGetCurrentIdFunc`, `AppDcfGetFilePath`, `AppResourceGetPath` +9 | `AppExifGetDateTime`, `AppGetImageExif`, `AppGetImageExifByName`, `AppDpofAddJob`, `AppDpofAddSrcToJob` +2 |
| `807dd290` | `ApsGetImageExifEx` | 384 |  | `AppMediaGetCurrentHandle`, `AppDcfGetObjectInfo`, `AppMediaGetCurrentIdFunc`, `AppDcfGetFilePath`, `AppResourceGetPath` +5 | `AppGetImageExifByNameEx` |
| `807dd410` | `ApsUpdateImageExif` | 1896 | Dati: `uiInternalExifHeaderAllocation`, `ulMaxCustomMarkerSize` | `PoolAllocEx`, `AppMediaGetCurrentHandle`, `AppDcfGetObjectInfo`, `AppMediaGetCurrentIdFunc`, `AppDcfGetFilePath` +30 | `AppUpdateImageExif`, `AppUpdateImageExifByName` |
| `807ddb78` | `ApsExifSplitScreenNail` | 172 |  | `ListGetTail`, `ListRemove`, `ApsFilePropPartitionAllocAndAdd`, `PoolFreeEx` | `StillCreateFile` |

## Zcam/Zcapture/Capture/StillCaptureConfig.c

8 funzioni, da `807ddc24` a `807de03c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807ddc24` | `StillCaptureSetImageSize` | 140 | Dati: `uiStillEmulationOutputWidth`, `uiStillEmulationOutputHeight` | `CaptureGetCaps` | `StillOnSetImageSize`, `StillCaptureSetSensorWindow` |
| `807ddcb0` | `StillCaptureSetSensorWindow` | 400 | Dati: `uiStillEmulationOutputWidth`, `uiStillEmulationInputWidth`, `uiStillEmulationInputHeight` +2 | `CaptureGetCaps`, `SensorQueryWindowPadding`, `StillCaptureSetImageSize` | `StillOnSetSensorWindow` |
| `807dde40` | `StillCaptureSetImageProcessingWindow` | 100 |  | `CaptureGetCaps` | `StillOnSetImageProcessingInputWindow` |
| `807ddea4` | `StillSetYuvExtension` | 164 |  | `CaptureGetCaps` | `AppSetYuvExtension` |
| `807ddf48` | `StillCaptureSetImageFormat` | 84 |  | `CaptureSetCaps` | `StillOnSetImageFormat` |
| `807ddf9c` | `StillCaptureSetCompressionFormat` | 80 |  | `CaptureSetCaps` | `StillOnSetStillCompressionFormat` |
| `807ddfec` | `StillCaptureSetSensorMode` | 80 |  | `CaptureSetCaps` | `StillOnSetCaptureSensorMode` |
| `807de03c` | `StillSetCustomQTs` | 1420 | Chiama tramite puntatore | `ApsCmpChangeBaseDqts`, `CaptureGetCaps`, `PoolFreeEx`, `CaptureSetCaps`, `ApsCmpAllocDqt` | `AppSetCustomQTs` |

## Tra Zcam/Zcapture/Capture/StillCaptureConfig.c e Zcam/Zcapture/Capture/StillCapture.c

22 funzioni, da `807de5c8` a `807dfce0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807de5c8` | `StillGetDqt` | 596 |  | `ApsCmpAllocDqt`, `CaptureGetCaps` | `DirectDecompressEx`, `DirectCompress`, `DirectCreateMovieFrame`, `DirectUpdateThumbnail`, `DirectAviCreateFrame` +3 |
| `807de81c` | `StillCaptureArmAATrigger` | 12 | Breve; unica chiamata a `CaptureSetCaps` | `CaptureSetCaps` | `AppSetParamLong` |
| `807de828` | `StillCaptureAAStop` | 12 | Breve; unica chiamata a `CaptureSetCaps` | `CaptureSetCaps` | `AppAudioAnnotationStop` |
| `807de834` | `StillCaptureAwbEnable` | 16 | Breve; unica chiamata a `CaptureSetCaps` | `CaptureSetCaps` | `StillOnSetWbMode` |
| `807de844` | `StillCaptureCalibrateWb` | 16 | Breve; unica chiamata a `CaptureSetCaps` | `CaptureSetCaps` | `StillOnSetWbMode` |
| `807de854` | `StillCaptureSetColorGain` | 36 | Breve; unica chiamata a `CaptureSetCaps` | `CaptureSetCaps` | `StillOnSetWbMode`, `StillOnSetWbScalers` |
| `807de878` | `IsNightModeHwAvailable` | 36 | Breve; unica chiamata a `CaptureGetCaps` | `CaptureGetCaps` | `StillCapturePrepareExifBuffers`, `StillCapturePrepareDataBuffers`, `StillCanCaptureImage`, `StillCaptureFrame`, `CaptureOnFileCreate` |
| `807de89c` | `StillCaptureLdcPadding` | 632 |  | `CaptureGetCaps`, `SensorGetCaps`, `SensorGetFields` | `StillCaptureLdcInit` |
| `807deb14` | `StillCaptureLdcInit` | 948 |  | `CaptureGetCaps`, `StillOnGetImageProcessing`, `PathGetLdcGeometry`, `StillCaptureLdcPadding` | `StillCaptureFrame` |
| `807deec8` | `StillPrepareCaptureRawFromSensor` | 136 |  | `CaptureGetCaps`, `SensorSetDramWindow`, `SensorSetActiveWindow`, `SensorStrobeTrigger`, `SensorSetMode` | `StillCalibrationMain`, `StillCaptureFrame` |
| `807def50` | `StillCaptureRawFromSensorEx` | 808 | Testi: `RAW RELEASED`, `RAW READY`, `Main` +7. Dati: `pvImageProcessing`, `uiStillFlip` | `CaptureGetCaps`, `SensorQueueSetStruct`, `TimingMark`, `SensorQueueGet`, `SmdbModePhaseToId` +11 | `StillCalibrationMain`, `StillCaptureFrame` |
| `807df278` | `StillCaptureSequenceSync` | 204 | Testi: `<C2CSYNC> INC`, `<C2CSYNC> DEC`, `<C2CSYNC> QUIT`. Dati: `txC2CShotSync` | `StillCaptureWaitForEvent`, `_tx_mutex_get`, `TimingMarkF`, `_tx_mutex_put` | via puntatore: `StillCaptureSequenceMain` |
| `807df344` | `UpdateNumOfPendingImages` | 156 | Dati: `txPendingImagesInfoMutex` | `_tx_mutex_get`, `CaptureGetCaps`, `CaptureSetCaps`, `_tx_mutex_put`, `HostPostMessage` +1 | `DirectImageSave`, `StillCreateFile`, `CaptureOnImageCompress`, `StillCapturePrepareExifBuffers`, `StillCaptureFrame` +2 |
| `807df3e0` | `StillCaptureStart` | 264 | Testi: `StillCaptMain`, `Capture Sequence`, `Capture DRAM`. Dati: `uiStillMode` | `CaptureSetCaps`, `CProfileSet`, `OsThreadCreateEx` | `StillStartMode` |
| `807df4e8` | `StillCaptureStop` | 8 | Restituisce sempre 1 | — | `StillOnModeEnd` |
| `807df4f0` | `StillCaptureAbort` | 8 | Restituisce sempre 1 | — | `StillOnModeEnd` |
| `807df4f8` | `StillCaptureInit` | 280 | Testi: `PendingImagesInfo`, `C2CSync`. Dati: `txPendingImagesInfoMutex`, `ulStillScrd`, `txC2CShotSync` | `CaptureInitCaps`, `SensorGetCaps`, `CaptureSetCaps`, `CaptureGetCaps`, `CaptureInit` +1 | `AppCaptureInit` |
| `807df610` | `StillCaptureRelease` | 40 | Breve; unica chiamata a `_tx_mutex_delete`. Dati: `txPendingImagesInfoMutex`, `txC2CShotSync` | `_tx_mutex_delete` | `StillOnReleaseSensor` |
| `807df638` | `StillCaptureGetFileSize` | 168 |  | `CaptureGetCaps`, `ApsCmpGetCodeSizeByCr`, `CProfileGetExtraCodeBufferPercent` | `EditImageSave`, `DirectImageSave`, `StillOnGetCaptureFileSize`, `CaptureOnImageCompress`, `CaptureMemoryAllocate` +3 |
| `807df6e0` | `StillCaptureGetFrame` | 100 |  | `CaptureGetCaps` | `StillCalibrationMain` |
| `807df744` | `StillCanCaptureImage` | 1436 | Testi: `%s`. Dati: `uiStillImageProcessingEnable`, `uiStillImageCrIndex`, `ulDisplayFlipConf` +12 | `CaptureGetCaps`, `SensorGetCaps`, `CProfileGetAttrib`, `CProfileRawSpacingEnabled`, `PoolPseudoAllocStart` +8 | `GetCaptureStatus`, `StillCaptureSequenceMain` |
| `807dfce0` | `GetCaptureStatus` | 76 |  | `StillCanCaptureImage`, `CaptureGetCaps` | `AppGetCaptureStatus` |

## Zcam/Zcapture/Capture/StillCapture.c

6 funzioni, da `807dfd2c` a `807e1908`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807dfd2c` | `StillCaptureCreate` | 772 | Testi: `with statistics still disabled`, `still disabled`, `sCapture with statistics still disabled` +33. Dati: `uwStillScreennailHSize`, `uwBigThumbHSize`, `uwStillScreennailVSize` +2 | `PoolCallocEx`, `CaptureGetCaps`, `_tx_event_flags_create`, `CProfileGetAttrib`, `CProfileGetDisplayScheme` +2 | `StillCalibrationMain`, `StillCaptureFrame` |
| `807e0030` | `StillCaptureDestroy` | 236 | Testi: `Capture Destroy`, `Destroying psCapture with statistics still disab…` | `TimingMark`, `PoolFreeEx`, `OsSysHaltEx`, `_tx_event_flags_delete`, `StillCaptureSetEvent` | `StillCalibrationMain`, `CaptureOnImageCompress`, `StillCaptureFrame`, `CaptureOnFileCreate` |
| `807e011c` | `StillCaptureSequenceAbort` | 188 |  | `HceCaptureSequenceExCB`, `PoolFreeEx`, `CaptureUpdateState` | `StillCapturePrepareDataBuffers` |
| `807e01d8` | `StillCaptureFrame` | 5544 | Testi: `<VIRTUAL_IMAGE_END>`, `RAW:`, `psRawFrame: %d %d %d %d %d %d 0x%X` +6. Dati: `uiAppImageProcessingEnable`, `uiStillImageProcessingEnable`, `uiStillFlip` +3 | `SensorGetCaps`, `CaptureGetCaps`, `CProfileGet`, `CaptureSetCaps`, `StillCaptureCreate` +70 | `StillCaptureOnceMain`, `StillCaptureSequenceMain`, `StillCaptureMain` |
| `807e1780` | `StillCaptureOnceMain` | 392 |  | `ApsPipeIgnoreErrors`, `CaptureGetCaps`, `CaptureSetCaps`, `StillCaptureFrame`, `PoolFreeEx` +3 | `Filter` |
| `807e1908` | `StillCaptureSequenceMain` | 1068 | Testi: `Main`, `CaptureCount`, `Capture error` | `SmdbModePhaseToId`, `CProfileGetAttrib`, `CProfileGet`, `CaptureGetCaps`, `SmdbSwitchToSlotMac` +21 | via puntatore: `StillCaptureStart` |

## Tra Zcam/Zcapture/Capture/StillCapture.c e Zcam/Zcapture/Capture/StillDraft.c

2 funzioni, da `807e1d34` a `807e1f7c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807e1d34` | `StillCaptureMain` | 584 | Dati: `gbStillQPPending` | `PipGetCaptureEffectNumber`, `CaptureGetCaps`, `HostPostMessage`, `AppSetStatusMode`, `StillCaptureClearEvent` +8 | via puntatore: `StillCaptureStart` |
| `807e1f7c` | `StillCaptureSetSensorDimensions` | 128 |  | `SensorGetCaps`, `CaptureSetCaps` | `AppSetSensorDimensions` |

## Zcam/Zcapture/Capture/StillDraft.c

1 funzioni, da `807e1ffc` a `807e1ffc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807e1ffc` | `StillCaptureDraftFrame` | 1216 | Testi: `YuvFrameEvent`. Dati: `uwBigThumbHSize`, `uwBigThumbVSize`, `uiStillImageProcessingEnable` +1 | `CaptureGetCaps`, `SensorGetCaps`, `PoolCallocEx`, `CaptureSetCaps`, `PipGetCaptureEffectNumber` +7 | `StillPreviewMain` |

## Tra Zcam/Zcapture/Capture/StillDraft.c e Zcam/Zcapture/Store/StillStore.c

1 funzioni, da `807e24bc` a `807e24bc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807e24bc` | `PrepareFileForUsbCopyToBufferCB` | 80 |  | `memcpy` | via puntatore: `PrepareFileForUsb` |

## Zcam/Zcapture/Store/StillStore.c

4 funzioni, da `807e250c` a `807e28f4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807e250c` | `PrepareFileForUsb` | 300 | Dati: `sGetImage` | `PoolAllocEx`, `ApsFilePropPartitionGetTotalSize`, `ListIterate`, `_tx_event_flags_set`, `_tx_event_flags_get` +1 | `StoreOnSave` |
| `807e2638` | `StoreOnSaveGetResource` | 240 | Dati: `uiAppDcfNumberingMode` | `AppResourceGetPath`, `AppDcfCreateFile`, `AppDcfGetCurrentHandle`, `DcfMakePath`, `AAIsActive` +3 | `StoreOnSave`, `StillStoreMain` |
| `807e2728` | `StoreOnSave` | 460 | Testi: `Start store`, `Finish store` | `HceCaptureStoreDcfDelay`, `AppMediaGetCurrentHandle`, `CaptureGetCaps`, `TimingMark`, `StoreOnSaveGetResource` +7 | `StillCaptureOnceMain`, `StillStoreMain` |
| `807e28f4` | `StillStoreMain` | 956 | Testi: `Finish store`, `Start store`, `Save to USB not supported with store strips mode…`. Dati: `HceCaptureYUVManipulation` | `ApsMultiSaveInit`, `ApsPipeReceive`, `ApsMultiSaveWrite`, `ApsMultiSaveGetError`, `ApsPipePost` +18 | via puntatore: `StillStoreStart` |

## Tra Zcam/Zcapture/Store/StillStore.c e Zcam/Zcapture/Services/ApsSave.c

2 funzioni, da `807e2cb0` a `807e2d58`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807e2cb0` | `StillStoreStart` | 168 | Testi: `Store`. Dati: `txStillStoreMutex` | `_tx_mutex_get`, `ApsPipeIsOpen`, `_tx_mutex_put`, `ApsPipeOpen`, `OsThreadCreateEx` | `StillOnActive`, `StillImageStoreStrip`, `StillCreateFile` |
| `807e2d58` | `StillStoreStop` | 32 | Breve; unica chiamata a `ApsPipeClose` | `ApsPipeClose` | `StillOnStoreExit` |

## Zcam/Zcapture/Services/ApsSave.c

25 funzioni, da `807e2d78` a `807e3f24`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807e2d78` | `ApsFilePropPartitionAlloc` | 60 |  | `PoolCallocEx` | `StillImageCompressStripStart`, `StillCreateFile`, `StillCapturePrepareExifBuffers`, `ApsExifCreateJpeg`, `ApsFilePropPartitionAllocAndAdd` |
| `807e2db4` | `ApsFilePropPartitionAddObject` | 88 |  | `ListAddTail` | `StillCreateFile`, `ApsExifCreateJpeg`, `ApsFilePropPartitionAllocAndAdd` |
| `807e2e0c` | `ApsFilePropPartitionAllocAndAdd` | 96 |  | `ApsFilePropPartitionAlloc`, `ApsFilePropPartitionAddObject` | `StillImageStoreStrip`, `ApsExifCreateJpeg`, `ApsExifCreateTiff`, `ApsExifSplitScreenNail`, `CaptureInitCaps` |
| `807e2e6c` | `ApsFilePropPartitionGetCount` | 8 | Breve; unica chiamata a `ListGetCount` | `ListGetCount` | `ApsFreeFileProp`, `ApsSaveWritePartitionObjectCB` |
| `807e2e74` | `PartitionGetTotalSizeCB` | 28 |  | — | via puntatore: `ApsFilePropPartitionGetTotalSize` |
| `807e2e90` | `ApsFilePropPartitionGetTotalSize` | 56 |  | `ListIterate` | `PrepareFileForUsb` |
| `807e2ec8` | `PartitionFindByIndexFilterCB` | 40 |  | — | via puntatore: `ApsFilePropPartitionFindByIndex` |
| `807e2ef0` | `ApsFilePropPartitionFindByIndex` | 56 |  | `ListFind` | `StillImageCompressStripStart`, `StillCreateFile`, `StillCapturePrepareExifBuffers`, `ApsExifCreateJpeg`, `StillStoreMain` |
| `807e2f28` | `ApsFreePartitionObjectCB` | 148 |  | `PoolFreeEx` | via puntatore: `ApsFreeFileProp` |
| `807e2fbc` | `ApsFreeFileProp` | 148 |  | `ApsFilePropPartitionGetCount`, `ListDeleteAndIterate`, `PoolFreeEx` | `EditImageSave`, `EditImageSaveThm`, `StillVideoStop`, `JpgWriterMain`, `StillEncoderMain` +9 |
| `807e3050` | `ApsFileSetSizeZero` | 44 | Breve; unica chiamata a `_fx_file_seek` | `_fx_file_seek` | `ApsSaveWritePartitionObjectCB`, `ApsSaveWrite` |
| `807e307c` | `ApsSaveOpen` | 396 |  | `_fx_file_create`, `PoolAllocEx`, `_fx_file_open`, `_fx_file_delete`, `ApsFreeFileProp` +2 | `ApsSaveFile`, `ApsMultiSaveCreateFile` |
| `807e3208` | `ApsSaveWritePartitionObjectCB` | 824 | Testi: `Failed to write data (1-%d) - 0x%x`. Dati: `psAppSaveFile` | `_fx_file_write`, `ApsFilePropPartitionGetCount`, `Printf_B`, `ApsFileSetSizeZero`, `_fx_file_close` +8 | via puntatore: `ApsSaveWrite` |
| `807e3540` | `ApsSaveWrite` | 528 | Testi: `Failed to write data (2) - 0x%x`. Dati: `psAppSaveFile` | `ListIterate`, `_fx_file_write`, `ApsFreeFileProp`, `Printf_B`, `ApsFileSetSizeZero` +4 | `ApsSaveFile`, `ApsMultiSaveWrite` |
| `807e3750` | `ApsSaveClose` | 140 |  | `_fx_file_close`, `PoolFreeEx`, `_fx_media_flush` | `ApsSaveFile`, `ApsMultiSaveCloseFile` |
| `807e37dc` | `ApsSaveUpdateStat` | 216 | Testi: `Store %d bytes in %d.%02d seconds (%d.%02d MB/se…`. Dati: `gulChipFreq`, `uiStoreTimeKbSec` | `Printf_B` | `ApsSaveFile`, `ApsMultiSaveCloseFile` |
| `807e38b4` | `ApsSaveFile` | 216 |  | `ApsSaveOpen`, `_tx_counter_get`, `ApsSaveWrite`, `ApsSaveClose`, `ApsSaveUpdateStat` | `EditImageSave`, `EditImageSaveThm`, `JpgWriterMain`, `ApsSnapshotSnapshotSave`, `StoreOnSave` |
| `807e398c` | `ApsMultiSaveInit` | 100 | Dati: `psAppSaveFile` | `PoolCallocEx` | `StillStoreMain` |
| `807e39f0` | `ApsMultiSaveCreateFile` | 296 | Testi: `File collision, handle already open`. Dati: `psAppSaveFile` | `ApsSaveOpen`, `OsSysHaltEx`, `strcpy` | `StillStoreMain` |
| `807e3b18` | `ApsMultiSaveWrite` | 484 | Dati: `psAppSaveFile` | `_tx_counter_get`, `ApsSaveWrite`, `_fx_file_tell`, `_fx_file_seek`, `ApsFreeFileProp` +1 | `StillStoreMain` |
| `807e3cfc` | `ApsMultiSaveCloseFile` | 344 | Testi: `file not open!`, `Truncate failed`, `Store in %d parts`. Dati: `psAppSaveFile` | `Printf_B`, `_tx_counter_get`, `_fx_file_truncate`, `ApsSaveClose`, `ApsSaveUpdateStat` | `StillStoreMain` |
| `807e3e54` | `ApsMultiSaveSeek` | 156 | Testi: `No active file open for seek, skipping`. Dati: `psAppSaveFile` | `_fx_file_seek`, `Printf_B` | `StillStoreMain` |
| `807e3ef0` | `ApsMultiSaveSetError` | 24 | Dati: `psAppSaveFile` | — | `StillStoreMain` |
| `807e3f08` | `ApsMultiSaveGetError` | 28 | Dati: `psAppSaveFile` | — | `StillStoreMain` |
| `807e3f24` | `ApsMultiSaveDeleteFile` | 116 |  | `AppMediaGetCurrentIdFunc`, `ApsDcfGetCurrPath`, `AppFoFileErase`, `AppDcfUpdateLastObject` | `StillStoreMain` |

## Tra Zcam/Zcapture/Services/ApsSave.c e Zcam/Zcapture/Capture/StillCapId.c

13 funzioni, da `807e3f98` a `807e4168`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807e3f98` | `I43_SetCompressionRatio` | 32 | Breve; unica chiamata a `AppSetCompressionRatio` | `AppSetCompressionRatio` | `ImageEdit_Save`, `SetCompression`, `ConfigMJPEGCapture` |
| `807e3fb8` | `I43_SetSequenceLength` | 32 | Breve; unica chiamata a `AppSetCaptureSequence` | `AppSetCaptureSequence` | `MonitorC2CCalibrate`, `CaptureImageContinuous` |
| `807e3fd8` | `I43_GetSequenceLength` | 44 | Breve; unica chiamata a `AppGetCaptureSequenceLength` | `AppGetCaptureSequenceLength` | — |
| `807e4004` | `I43_ConfigCapture` | 40 | Breve; unica chiamata a `AppConfigCapture` | `AppConfigCapture` | `HceMain`, `MonitorMpeg4Video`, `MonitorWmvVideo`, `MonitorWmvmVideo`, `MonitorMp4Video` +29 |
| `807e402c` | `I43_ConfigCaptureEx` | 32 | Breve; unica chiamata a `AppConfigCapture` | `AppConfigCapture` | `ConfigMPEGCapture` |
| `807e404c` | `I43_ConfigDRAMCapture` | 32 | Breve; unica chiamata a `AppConfigDramCapture` | `AppConfigDramCapture` | — |
| `807e406c` | `I43_ConfirmStore` | 60 | Testi: `I43_ConfirmStore - %d` | `AppConfirmStore`, `Printf_B` | `AeHWGobackToViewWithOutStoring`, `TM_CheckStrobe`, `CaptureImageSingle`, `LoadImagePrint` |
| `807e40a8` | `I43_GetCaptureStatus` | 44 | Breve; unica chiamata a `AppGetCaptureStatus` | `AppGetCaptureStatus` | `Adj_IRCheck_Capture`, `Adj_VertLineDetectCapture`, `TM_CaptureImage`, `Adj_Af_Cmd_S2`, `Adj_Af_Cmd_FlickerTest` +4 |
| `807e40d4` | `I43_SetImageSize` | 48 | Testi: `I43_SetImageSize - OK` | `AppSetImageSize`, `Printf_B` | `SensorConfigCapture`, `ChangeSizeAtDriveMode`, `AeHWLDCCropSensorConfigforLSC`, `MonitorSetImageSize`, `TM_MainFCTCaptureVideoClip` +4 |
| `807e4104` | `I43_ConfigNin1Mode` | 32 | Breve; unica chiamata a `AppConfigNin1Mode` | `AppConfigNin1Mode` | — |
| `807e4124` | `I43_SetCustomQTs` | 32 | Breve; unica chiamata a `AppSetCustomQTs` | `AppSetCustomQTs` | — |
| `807e4144` | `I43_SetYuvExtension` | 36 | Breve; unica chiamata a `AppSetYuvExtension` | `AppSetYuvExtension` | `MonitorSetYuvExtension` |
| `807e4168` | `I43_SetSensorDimensions` | 32 | Breve; unica chiamata a `AppSetSensorDimensions` | `AppSetSensorDimensions` | — |

## Zcam/Zcapture/Capture/StillCapId.c

3 funzioni, da `807e4188` a `807e4c74`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807e4188` | `CaptureInitCaps` | 132 | Dati: `psCaptureData` | `PoolCallocEx`, `ApsFilePropPartitionAllocAndAdd` | `StillCaptureInit` |
| `807e420c` | `CaptureSetCaps` | 2664 | Testi: `type %d not found`, `Invalid arg to CaptureSetCaps`. Dati: `psCaptureData` | `Printf_B`, `OsSysHaltEx` | `AppSetParamLong`, `StillOnSetCaptureSequence`, `StillOnSetCaptureDelay`, `StillOnSetCaptureHoldTime`, `StillOnSetShowQuickPreview` +53 |
| `807e4c74` | `CaptureGetCaps` | 1548 | Testi: `type %d not found`, `Invalid arg to CaptureGetCaps`. Dati: `psCaptureData` | `Printf_B`, `OsSysHaltEx` | `AppSetParamLong`, `AppGetParamLong`, `DirectImageSave`, `StillCalibrationHandler`, `StillCalibrationMain` +90 |

## Tra Zcam/Zcapture/Capture/StillCapId.c e Zcam/Zcapture/Capture/StillImageProcess.c

2 funzioni, da `807e5280` a `807e58b8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807e5280` | `StillCaptureImageProcessCreatePath` | 1592 | Dati: `pvImageProcessing`, `hStillPreviewPath`, `uiAppImageProcessingEnable` +3 | `PathCreate`, `PathSetFields`, `CaptureGetCaps`, `PathSetImageProcessing`, `PathSetImageProcConf` +8 | `StillCaptureImageTuneScale`, `StillCaptureImageTuneProcess`, `CaptureVirtualInit`, `StillCaptureImageProcess` |
| `807e58b8` | `StillCaptureImageProcessCreateDestroy` | 32 | Breve; unica chiamata a `PathDestroy` | `PathDestroy` | `StillCaptureImageTuneScale`, `StillCaptureImageTuneProcess`, `StillImageTuneIpu`, `CaptureVirtualInit`, `StillCaptureImageProcess` |

## Zcam/Zcapture/Capture/StillImageProcess.c

3 funzioni, da `807e58d8` a `807e7170`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807e58d8` | `StillCaptureImageProcess` | 5316 | Testi: `StillCaptureImageProcess`, `[%s] %d`, `[SIPU - SUB_IMAGE]` +8. Dati: `uiAppImageProcessingEnable`, `uiStillFlip`, `uiStillImageCrIndex` +1 | `CProfileGetRawReadMode`, `TimingMarkF`, `StillCaptureImageProcessCreatePath`, `SensorGetCaps`, `PathSetSensorDecimation` +45 | `StillHandleQuickPreview`, `StillCreateThumbnails`, `StillCreateFile`, `CaptureOnFileCreate` |
| `807e6d9c` | `StillCaptureGetDisplayFrame` | 980 | Dati: `uwDisplayHSizeToScaleThresh`, `uwDisplayScaleFactor`, `uwDisplayVSizeToScaleThresh` +4 | `CaptureGetCaps`, `DisplayGetCaps` | `StillShowQuickPreview`, `StillHandleQuickPreview`, `StillCreateFile`, `StillCanCaptureImage` |
| `807e7170` | `CaptureOnFileCreate` | 2708 | Testi: `S InsertProgressiveField`, `E InsertProgressiveField`, `[PRE-IPU] - Start` +9. Dati: `txStillImgMutex`, `uiStillFixDefPixel`, `uiStillImageProcessingEnable` +6 | `CaptureGetCaps`, `SensorGetCaps`, `_tx_mutex_get`, `_tx_mutex_put`, `CaptureUpdateState` +37 | `StillCaptureOnceMain`, `StillFileCreatorMain` |

## Tra Zcam/Zcapture/Capture/StillImageProcess.c e Zcam/Zcapture/Capture/CaptureDphc.c

4 funzioni, da `807e7c04` a `807e7d0c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807e7c04` | `StillFileCreatorMain` | 144 |  | `ApsPipeReceive`, `CaptureOnFileCreate`, `ApsPipePost` | via puntatore: `StillFileCreatorStart` |
| `807e7c94` | `StillFileCreatorStart` | 88 | Testi: `FileCreator` | `ApsPipeOpen`, `OsThreadCreateEx` | `StillOnActive` |
| `807e7cec` | `StillFileCreatorStop` | 32 | Breve; unica chiamata a `ApsPipeClose` | `ApsPipeClose` | `StillOnFileCreateExit` |
| `807e7d0c` | `ComparePixelAddr` | 76 |  | — | via puntatore: `CaptureDphcCreate` |

## Zcam/Zcapture/Capture/CaptureDphc.c

8 funzioni, da `807e7d58` a `807e8ab4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807e7d58` | `CaptureDphcUnLoad` | 112 | Dati: `gpsPixelTable`, `gbDphcLoaded` | `PoolFreeEx` | `CaptureDphcLoad` |
| `807e7dc8` | `CaptureDphcLoad` | 996 | Testi: `C:\DefectivePixel`, `efectivePixel`, `tivePixel` +10. Dati: `gbDphcLoaded`, `gbyDefPixResIndex`, `gulNumOfPixels` +5 | `memset`, `ApsGetDpcResData`, `PoolAllocEx`, `PoolFreeEx`, `DpcSetResourceIndexChar` +4 | `CaptureDphcCreate` |
| `807e81ac` | `CaptureDphcCreate` | 1252 | Testi: `Dphc only works with 16bpp`. Dati: `gbDphcCreated`, `gbDphcLoaded`, `gulCurrentPixelIndex` +14 | `memset`, `SensorGetCaps`, `OsSysHaltEx`, `CaptureDphcLoad`, `SensorGetFields` +3 | `StillCaptureFrame` |
| `807e8690` | `HandleDphc` | 780 | Dati: `gulCurrentPixelIndex`, `gulNumOfPixels`, `gpsPixelTable` +4 | — | `IsrHandleDphc`, `IsrHandleDphcEoi` |
| `807e899c` | `CaptureDphcGetReadoutStartFlag` | 12 | Restituisce `gbReadOutStarted` | — | `IsrHandleDphc`, `IsrHandleDphcEoi` |
| `807e89a8` | `IsrHandleDphc` | 144 | Dati: `gulCurrentPixelIndex`, `gulNumOfPixels`, `gulIsrFreq` | `CaptureDphcGetReadoutStartFlag`, `HandleDphc` | via puntatore: `CaptureDphcCreate` |
| `807e8a38` | `IsrHandleDphcEoi` | 124 | Dati: `gulCurrentField`, `gulCurrentPixelIndex`, `gulNumOfPixels` +1 | `CaptureDphcGetReadoutStartFlag`, `HandleDphc` | via puntatore: `CaptureDphcCreate` |
| `807e8ab4` | `CaptureDphcDestroy` | 164 | Testi: `Dphc destroyed twice!`. Dati: `gbDphcCreated`, `txIsrInt0`, `isrEoi` | `_tx_isr_mask`, `_tx_isr_unregister`, `OsSysHaltEx` | `StillCaptureFrame` |

## Tra Zcam/Zcapture/Capture/CaptureDphc.c e Zcam/Zcapture/Capture/MovieEmulation.c

2 funzioni, da `807e8b58` a `807e8b64`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807e8b58` | `CaptureDphcSetDefPixIndex` | 12 | Imposta `gbyDefPixResIndex` | — | `AppSetParamLong` |
| `807e8b64` | `CaptureDphcSetReadoutStartFlag` | 16 | Dati: `gbReadOutStarted` | — | `SdiModeStill` |

## Zcam/Zcapture/Capture/MovieEmulation.c

5 funzioni, da `807e8b74` a `807e8f6c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807e8b74` | `emulation_open` | 336 | Testi: `emulation_open with  URL_RDONLY`, `Unsupported option`, `emulation_open with  URL_WRONLY` | `OsSysHaltEx`, `PoolAllocEx`, `CaptureSetCaps`, `Printf_B` | in tabella: `emulation_protocol` |
| `807e8cc4` | `emulation_read` | 352 | Dati: `uiTransmittedChunk`, `uiStillEmulationMovieEncodingState`, `pbyStillEmulationInAddr` | `OsThreadSleepMS`, `memcpy` | in tabella: `emulation_protocol` |
| `807e8e24` | `emulation_write` | 280 | Dati: `uiStillEmulationOutputBufferSize`, `pbyStillEmulationOutAddr` | `memcpy`, `CaptureSetCaps`, `OsThreadSleepMS`, `CaptureGetCaps` | in tabella: `emulation_protocol` |
| `807e8f3c` | `emulation_seek` | 48 | Breve; unica chiamata a `Printf_B`. Testi: `emulation_seek: %d, %d` | `Printf_B` | in tabella: `emulation_protocol` |
| `807e8f6c` | `emulation_close` | 224 |  | `PoolFreeEx`, `CaptureSetCaps`, `OsThreadSleepMS`, `CaptureGetCaps` | in tabella: `emulation_protocol` |

## Tra Zcam/Zcapture/Capture/MovieEmulation.c e Zcam/Zagents/Agents/Ptp/Standard/PtpStandard.c

7 funzioni, da `807e904c` a `807e9830`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807e904c` | `EmulationProc` | 176 | Dati: `txMovieEmulationEvents` | `DirectMovieGetGraphDefaultProc`, `_tx_event_flags_set` | via puntatore: `StillCaptureImageTuneMovie` |
| `807e90fc` | `StillCaptureImageTuneMovie` | 1428 | Testi: `avi`, `StillCaptureImageTuneMovie`, `emulation:input.422` +12. Dati: `emulation_protocol`, `uiStillEmulationInputHeight`, `uiStillEmulationInputWidth` +1 | `StillMpeg4GetParam`, `Printf_B`, `AvGetRegisterProtocolFn`, `_tx_event_flags_create`, `DirectMovieGetCreateTranscoderGraph` +28 | `StillCaptureDramMain` |
| `807e9690` | `PtpIsDisconnected` | 12 | Restituisce `bWasDisconnected` | — | `PtpUsbAgent`, `PtpReportError`, `PtpResponder` |
| `807e969c` | `PtpSetDisconnect` | 12 | Imposta `bWasDisconnected` | — | `PtpUsbAgent` |
| `807e96a8` | `PtpOperationHasDataPhase` | 140 |  | `PtpGetHandler`, `HcePtpOperationHasDataPhase` | `PtpReportError` |
| `807e9734` | `PtpGetInterface` | 252 |  | `AppGetUsbPhyType`, `UsbCreateInterfaceDesc`, `UsbCreateEndpointDesc`, `UsbAddDesc` | `AgentPtpAddDesc` |
| `807e9830` | `PtpCardDetected` | 8 | Restituisce sempre 0 | — | `PtpCardDetectedIfEnabled` |

## Os/Jpeg/Write.c

3 funzioni, da `808b353c` a `808b36ec`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808b353c` | `JpegWrite` | 124 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `hJpeg->fhRead == NULL`, `(hJpeg->ulSize > (ulOffset + ulSize))` | `memcpy`, `__assfail` | `JpegAddMarker`, `JpegAppendMarker` |
| `808b35b8` | `JpegAddMarker` | 308 | Testi: `Fatal Error: EXIF marker size is too big` | `JpegWrite`, `OsSysHaltEx` | `JpegUserDataSubmit`, `ApsJpegCreateMarkers`, `ApsExifCreateJpeg` |
| `808b36ec` | `JpegAppendMarker` | 236 | Testi: `Fatal Error: APP1 size is too big, check MakerNo…` | `JpegWrite`, `OsSysHaltEx` | `JpegUserDataSubmit`, `ApsExifCreateJpeg` |

## Tra Os/Jpeg/Write.c e Os/Jpeg/Open.c

5 funzioni, da `808b37d8` a `808b38b4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808b37d8` | `JpegSetMarkerAttrib` | 148 |  | — | `ApsJpegCreateMarkers` |
| `808b386c` | `JpegGetCurrPos` | 28 |  | — | `ApsJpegCreateMarkers`, `ApsExifCreateJpeg` |
| `808b3888` | `JpegSetCurrPos` | 24 |  | — | `ApsJpegLoad`, `ApsJpegCreateMarkers` |
| `808b38a0` | `JpegGetBuffer` | 20 |  | — | `GetDescByType`, `AppGetImageFileAttributes`, `ApsJpegCreateMarkers` |
| `808b38b4` | `JpegSetUserData` | 12 |  | — | `JpegUserDataAddContainer`, `JpegUserDataRelease` |

## Os/Jpeg/Open.c

3 funzioni, da `808b38c0` a `808b3988`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808b38c0` | `JpegOpen` | 100 |  | `PoolAllocEx` | `DirectDecompressEx`, `ApsJpegLoad`, `ApsJpegDecode`, `ApsJpegCreateMarkers`, `ApsTiffLoad` +1 |
| `808b3924` | `JpegOpenFile` | 100 |  | `PoolAllocEx` | `AppGetImageFileAttributes`, `ApsJpegLoad`, `ApsExifSeek`, `ApsExifGetTiffOffset`, `ApsUpdateImageExif` |
| `808b3988` | `JpegClose` | 104 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `NULL == hJpeg->psZoranData` | `PoolFreeEx`, `__assfail` | `DirectDecompressEx`, `AppGetImageFileAttributes`, `ApsJpegLoad`, `ApsJpegDecode`, `ApsJpegCreateMarkers` +5 |

## Tra Os/Jpeg/Open.c e Os/Jpeg/Read.c

1 funzioni, da `808b39f0` a `808b39f0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808b39f0` | `JpegRead` | 208 |  | `memcpy`, `_fx_file_seek`, `_fx_file_read` | `ApsJpegLoadAppn`, `JpegSearchMarker`, `JpegFindMarker`, `JpegCheckMarker` |

## Os/Jpeg/Read.c

1 funzioni, da `808b3ac0` a `808b3ac0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808b3ac0` | `JpegSearchMarker` | 744 | Testi: `fer = NULL` | `PoolAllocEx`, `JpegRead`, `PoolFreeEx` | `AppGetImageFileAttributes`, `ApsJpegDecode`, `JpegFindMarker`, `JpegFindFirstMarker`, `JpegFindNextMarker` |

## Tra Os/Jpeg/Read.c e Os/Riff/Chunk.c

9 funzioni, da `808b3da8` a `808b4310`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808b3da8` | `JpegFindMarker` | 316 |  | `JpegSearchMarker`, `JpegRead` | `GetDescByType`, `AppGetImageFileAttributes`, `ApsJpegLoad`, `ApsJpegDecode`, `ApsTiffLoad` +2 |
| `808b3ee4` | `JpegFindFirstMarker` | 96 |  | `JpegSearchMarker` | — |
| `808b3f44` | `JpegFindNextMarker` | 96 |  | `JpegSearchMarker` | `ApsJpegLoadAppn`, `ApsUpdateImageExif` |
| `808b3fa4` | `JpegGetMarkerAttrib` | 204 |  | — | `ApsJpegLoad`, `ApsJpegDecode`, `ApsTiffLoad` |
| `808b4070` | `JpegCheckMarker` | 156 |  | `JpegRead` | `AppGetImageFileAttributes`, `ApsJpegLoad`, `ApsExifSeek`, `ApsExifGetTiffOffset` |
| `808b410c` | `JpegGetUserData` | 8 |  | — | `GetDescByType`, `JpegUserDataRelease`, `JpegUserDataSubmit` |
| `808b4114` | `Write` | 252 |  | `memcpy`, `_fx_file_write` | `RiffChunkWrite` |
| `808b4210` | `Read` | 256 |  | `memcpy`, `_fx_file_read` | `RiffChunkOpen`, `RiffChunkRead` |
| `808b4310` | `Seek` | 68 |  | `_fx_file_seek` | `RiffChunkOpen`, `RiffChunkSeek` |

## File TIFF

16 funzioni, da `808b52bc` a `808b5d94`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808b52bc` | `TiffDoDbToFile` | 1236 | Dati: `InverseSquareRoot` | `_tx_mutex_get`, `TiffGetTargetByteOrder`, `TiffWrite`, `_tx_mutex_put`, `ListGetHead` +5 | `TiffDbToFile`, `TiffDbToFileSize`, `TiffDbToTagOffset` |
| `808b5790` | `TiffDbToFile` | 36 | Breve; unica chiamata a `TiffDoDbToFile` | `TiffDoDbToFile` | `ApsExifCreateJpeg`, `ApsExifCreateTiff`, `ApsUpdateImageExif` |
| `808b57b4` | `TiffDbToFileSize` | 80 |  | `TiffDoDbToFile` | `ApsExifCreateTiff` |
| `808b5804` | `TiffDbToTagOffset` | 44 | Breve; unica chiamata a `TiffDoDbToFile` | `TiffDoDbToFile` | `ApsExifCreateJpeg`, `ApsExifCreateTiff` |
| `808b5830` | `TiffStampSetDb` | 12 | Imposta `hTiffStampDb` | — | `AppInit` |
| `808b583c` | `TiffStamp` | 248 | Dati: `hTiffStampDb` | `TiffDbAddTag`, `TiffDbSetTag` | `TiffStampLong`, `TiffStampString` |
| `808b5934` | `TiffStampLong` | 48 | Breve; unica chiamata a `TiffStamp` | `TiffStamp` | `TiffStampTagPair` |
| `808b5964` | `TiffStampString` | 88 |  | `strlen`, `TiffStamp` | `TiffStampTagPair` |
| `808b59bc` | `TiffStampTagPair` | 136 |  | `TiffStampString`, `TiffStampLong` | — |
| `808b5a44` | `TiffChooseTargetByteOrder` | 40 | Testi: `Byte Order:%X`. Dati: `uwTargetByteOrder` | `Printf_B` | `AppSetParamLong` |
| `808b5a6c` | `TiffGetTargetByteOrder` | 12 | Restituisce `uwTargetByteOrder` | — | `TiffDoDbToFile` |
| `808b5a78` | `TiffSwapData` | 132 |  | — | `TiffSwap` |
| `808b5afc` | `TiffGetDataSize` | 88 | Chiama tramite puntatore | — | `ApsSetDbExif`, `TiffDoDbToFile`, `TiffSwap`, `TiffGetTag`, `TiffSetTag` +6 |
| `808b5b54` | `TiffSwap` | 320 | Testi: `!!! Warning - Error type`, `!! Warning - Error type`, `Warning - Error type` | `TiffSwapData`, `Printf_B`, `TiffGetDataSize` | `ApsJpegLoad`, `TiffRead`, `TiffWrite` |
| `808b5c94` | `TiffRead` | 256 |  | `memcpy`, `_fx_file_seek`, `_fx_file_read`, `TiffSwap` | `TiffSetIfdAttrib`, `TiffOpenMPFile`, `TiffFindTag`, `TiffGetTag`, `TiffInit` +3 |
| `808b5d94` | `TiffSetIfdAttrib` | 120 |  | `TiffRead` | `TiffOpenMPFile`, `TiffInit` |

## Os/Tiff/Direct.c

9 funzioni, da `808b5e0c` a `808b65c8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808b5e0c` | `TiffOpenMPFile` | 368 |  | `PoolCallocEx`, `TiffRead`, `TiffSetIfdAttrib`, `PoolFreeEx` | `ApsJpegLoad` |
| `808b5f7c` | `TiffClose` | 48 | Breve; unica chiamata a `PoolFreeEx` | `PoolFreeEx` | `AppGetImageFileAttributes`, `ApsJpegLoad`, `ApsTiffLoad`, `AppLoadFileExif`, `ApsExifCreateJpeg` +5 |
| `808b5fac` | `TiffFindTag` | 248 |  | `TiffRead` | `TiffGetTag`, `TiffSetTag` |
| `808b60a4` | `TiffGetTag` | 356 |  | `TiffFindTag`, `TiffRead`, `TiffGetDataSize`, `memcpy` | `DirectUpdateImageEXIFBuffer`, `AppGetImageFileAttributes`, `ApsJpegLoad`, `ApsTiffLoad`, `AppLoadFileExif` +5 |
| `808b6208` | `TiffInit` | 440 |  | `TiffRead`, `TiffSetIfdAttrib`, `TiffGetTag` | `TiffOpen`, `TiffOpenFile` |
| `808b63c0` | `TiffOpen` | 164 |  | `PoolCallocEx`, `TiffInit`, `PoolFreeEx` | — |
| `808b6464` | `TiffOpenFile` | 164 |  | `PoolCallocEx`, `TiffInit`, `PoolFreeEx` | `AppGetImageFileAttributes`, `ApsJpegLoad`, `ApsTiffLoad`, `AppLoadFileExif`, `ApsExifSeek` +3 |
| `808b6508` | `TiffWrite` | 192 |  | `_fx_file_seek`, `_fx_file_write`, `memcpy`, `TiffSwap` | `TiffDoDbToFile`, `TiffSetTag` |
| `808b65c8` | `TiffSetTag` | 504 |  | `TiffFindTag`, `TiffRead`, `TiffGetDataSize`, `TiffWrite`, `memset` +5 | `DirectUpdateImageEXIFBuffer`, `ApsExifCreateJpeg`, `ApsExifCreateTiff`, `ApsUpdateImageExif`, `TiffDoDbToFile` |

## Tra Os/Tiff/Direct.c e Os/Tiff/Database.c

5 funzioni, da `808b67c0` a `808b69d8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808b67c0` | `TiffFindFirstTag` | 240 |  | `TiffRead`, `TiffGetDataSize` | `AppLoadFileExif` |
| `808b68b0` | `TiffFindNextTag` | 248 |  | `TiffRead`, `TiffGetDataSize` | `AppLoadFileExif` |
| `808b69a8` | `TiffGetTagsNumber` | 16 |  | — | — |
| `808b69b8` | `TiffIsDataTag` | 32 | Breve; unica chiamata a `TiffGetDataSize` | `TiffGetDataSize` | `ApsSetDbExif` |
| `808b69d8` | `TiffGetByteOrder` | 8 |  | — | `ApsJpegLoad`, `ApsTiffLoad` |

## Os/Tiff/Database.c

5 funzioni, da `808b69e0` a `808b6e04`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808b69e0` | `TiffDbCreate` | 204 | Testi: `TIFF DATABASE`. Dati: `hSmallGlobalPool` | `PoolCallocEx`, `_tx_mutex_create`, `ListReset`, `PoolCreateEx` | `ApsTiffCreate`, `AppLoadFileExif` |
| `808b6aac` | `TiffDbDelete` | 236 |  | `_tx_mutex_delete`, `ListGetHead`, `ListGetNext`, `PoolFreeEx`, `PoolDestroy` | `EditImageSave`, `ApsSnapshotSnapshotSave`, `AppLoadFileExif`, `ApsUpdateImageExif` |
| `808b6b98` | `TiffDbFindTag` | 180 |  | `ListGetTail`, `ListGetPrev` | `TiffDbAddTag`, `TiffDbDeleteTag`, `TiffDbGetTag`, `TiffDbSetTag` |
| `808b6c4c` | `TiffDbAddTag` | 440 |  | `_tx_mutex_get`, `TiffDbFindTag`, `PoolAllocEx`, `TiffGetDataSize`, `ListInsert` +2 | `ApsTiffCreateMPF`, `ApsTiffCreate`, `AppTiffReplaceMakerNote`, `AppLoadFileExif`, `ApsSetDbExif` +2 |
| `808b6e04` | `TiffDbDeleteTag` | 344 |  | `_tx_mutex_get`, `TiffDbFindTag`, `_tx_mutex_put`, `ListRemove`, `PoolFreeEx` | `AppTiffReplaceMakerNote`, `ApsExifCreateJpeg`, `ApsSetDbExif`, `ApsUpdateImageExif` |

## Tra Os/Tiff/Database.c e Zcam/Zagents/Api/ApiDpof.c

10 funzioni, da `808b6f5c` a `808b72f0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808b6f5c` | `TiffDbGetTag` | 360 |  | `_tx_mutex_get`, `TiffDbFindTag`, `_tx_mutex_put`, `TiffGetDataSize`, `memcpy` | `EditImageSave`, `AppTiffSetDbHandle`, `ApsUpdateImageExif` |
| `808b70c4` | `TiffDbSetTag` | 324 |  | `_tx_mutex_get`, `TiffDbFindTag`, `_tx_mutex_put`, `TiffGetDataSize`, `memcpy` | `TiffStamp` |
| `808b7208` | `TiffDbLock` | 12 | Breve; unica chiamata a `_tx_mutex_get` | `_tx_mutex_get` | `ApsExifCreateJpeg`, `ApsExifCreateTiff`, `ApsUpdateImageExif` |
| `808b7214` | `TiffDbUnlock` | 8 | Breve; unica chiamata a `_tx_mutex_put` | `_tx_mutex_put` | `ApsExifCreateJpeg`, `ApsExifCreateTiff`, `ApsUpdateImageExif` |
| `808b721c` | `I43_DPOFInit` | 56 |  | `AppDpofInit` | `DPOF_Init` |
| `808b7254` | `I43_DPOFReadWriteFile` | 40 | Breve; unica chiamata a `AppDpofReadWriteFile` | `AppDpofReadWriteFile` | `DPOF_Init` |
| `808b727c` | `I43_DPOFRelease` | 32 | Breve; unica chiamata a `AppDpofRelease` | `AppDpofRelease` | `DPOF_Init`, `DPOF_Release` |
| `808b729c` | `I43_DPOFSetHeaderParam` | 44 | Breve; unica chiamata a `AppDpofHeaderParam` | `AppDpofHeaderParam` | `DPOF_Init` |
| `808b72c8` | `I43_DPOFSetParam` | 40 | Breve; unica chiamata a `AppDpofSetParam` | `AppDpofSetParam` | — |
| `808b72f0` | `I43_DPOFGetParam` | 40 | Breve; unica chiamata a `AppDpofGetParam` | `AppDpofGetParam` | — |
