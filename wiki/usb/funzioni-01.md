# USB, PTP and printing: functions, part 1 of 4

[Home](../README.md) · [USB, PTP and printing](README.md) · [next](funzioni-02.md)

## Os/Dpof/DpofJob.c

15 functions, `802b2c5c` to `802b397c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802b2c5c` | `DpofJCreateJob` | 372 |  | `PoolAllocEx`, `ListReset`, `DpofJob2FileType` | `DpofPParseJob`, `AppDpofAddJob`, `AppDpofAddJobByName` |
| `802b2dd0` | `DpofJGetJobType` | 24 |  | — | `DpofJDestroyJob`, `DpofJAddSrc`, `DpofJSetParam`, `DpofJGetParam`, `DpofJFlushJob` +13 |
| `802b2de8` | `DpofJDestroyJob` | 308 |  | `ListGetHead`, `ListRemove`, `DpofSDestroySrc`, `DpofJGetJobType`, `PoolFreeEx` +1 | `DpofPParseJob`, `DpofLoadJobs`, `DpofDbRelease`, `AppDpofAddJob`, `AppDpofRemoveJob` +1 |
| `802b2f1c` | `DpofJAddSrc` | 148 |  | `ListGetHead`, `DpofJGetJobType`, `ListAddTail` | `DpofPParseJobLine`, `AppDpofAddJob`, `AppDpofAddSrcToJob`, `AppDpofAddJobByName` |
| `802b2fb0` | `DpofJGetFirstSrc` | 28 |  | `ListGetHead` | `DpofJRemoveSrc`, `DpofJSortSrcByDcfAsc`, `DpofSortJobByFirstImgSrcDcfAsc`, `AppDpofGetFirstSrc` |
| `802b2fcc` | `DpofJRemoveSrc` | 152 |  | `DpofJGetFirstSrc`, `DpofSGetNextSrc`, `ListRemove` | `AppDpofRemoveSrc` |
| `802b3064` | `DpofJCheckParamBounds` | 132 | Data: `DPOF_JOBPARAM_BOUNDS` | — | `DpofJCheckParam`, `DpofJCheckJob` |
| `802b30e8` | `DpofJCheckParam` | 72 | Data: `DPOF_JOBPARAM_BOUNDS` | `DpofJCheckParamBounds` | `DpofJSetParam` |
| `802b3130` | `DpofJCheckJob` | 420 |  | `ListGetHead`, `DpofJCheckParamBounds` | `DpofJFlushJob`, `DpofPParseJob` |
| `802b32d4` | `DpofJSetParam` | 900 | Calls through a pointer | `DpofJCheckParam`, `DpofJGetJobType`, `DpofStrAllocCpy`, `DpofStrAttachCpy`, `DpofJCnvRot` | `DpofPParseJobLine`, `DpofLoadJobs`, `DpofDbAssignNewJobId`, `AppDpofSetJobParamInt`, `AppDpofSetJobParamStr` |
| `802b3658` | `DpofJGetParam` | 732 | Calls through a pointer | `DpofJGetJobType`, `DpofStrCpy`, `DpofJCnvRot` | `DpofWrite`, `DpofDbAssignNewJobId`, `DpofVuqReorderJobs`, `AppDpofGetJobParamInt`, `AppDpofSetJobParamStr` +1 |
| `802b3934` | `DpofJGetPrevJob` | 24 |  | `ListGetPrev` | `AppDpofGetPrevJob` |
| `802b394c` | `DpofJGetNextJob` | 24 |  | `ListGetNext` | `DpofSortJobByFirstImgSrcDcfAsc`, `DpofRenumberJobs`, `AppDpofGetNextJob` |
| `802b3964` | `DpofJGetJobId` | 24 |  | — | `DpofJFlushJob`, `DpofLoadJobs`, `AppDpofAddJob`, `AppDpofRemoveJob`, `AppDpofAddJobByName` |
| `802b397c` | `DpofJSortSrcByDcfAsc` | 552 |  | `DpofJGetFirstSrc`, `DpofSGetNextSrc`, `PoolAllocEx`, `ListRemove`, `ListInsert` +1 | `DpofSortJobByFirstImgSrcDcfAsc` |

## Os/Dpof/DpofSrc.c

4 functions, `802b3ba4` to `802b3f2c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802b3ba4` | `DpofSDestroySrc` | 140 |  | `PoolFreeEx` | `DpofJDestroyJob`, `DpofPParseJobLine`, `AppDpofAddJob`, `AppDpofAddSrcToJob`, `AppDpofRemoveSrc` +1 |
| `802b3c30` | `DpofSrcSetImagePath` | 200 | Texts: `../DCIM/%3d%5s/%4s%4d.%3s` | `sscanf`, `DpofSetImagePath`, `DpofSetDcfFile` | `DpofSSetParam` |
| `802b3cf8` | `DpofSSetParam` | 564 |  | `DpofCheckLen`, `strncpy`, `PoolAllocEx`, `DpofSrcSetImagePath`, `PoolFreeEx` | `DpofSCreateSrc`, `DpofPParseJobLine`, `AppDpofSetSrcParam` |
| `802b3f2c` | `DpofSCreateSrc` | 180 |  | `PoolAllocEx`, `DpofSetDcfFile`, `DpofSSetParam` | `DpofPParseJobLine`, `AppDpofAddJob`, `AppDpofAddSrcToJob`, `AppDpofAddJobByName` |

## Between Os/Dpof/DpofSrc.c and Os/Dpof/DpofFile.c

16 functions, `802b3fe0` to `802b505c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802b3fe0` | `DpofSGetParam` | 264 |  | `strcpy`, `DpofComposePath` | `AppDpofGetSrcParam` |
| `802b40e8` | `DpofSContainsImage` | 268 |  | `DpofLookupGet`, `strncasecmp` | `AppDpofRemoveImage`, `AppDpofIsContainsImage`, `AppDpofGetImageData`, `AppDpofRemoveImageByName`, `AppDpofGetImageDataByName` |
| `802b41f4` | `DpofSGetNextSrc` | 24 |  | `ListGetNext` | `DpofJRemoveSrc`, `DpofJSortSrcByDcfAsc`, `AppDpofGetNextSrc` |
| `802b420c` | `DpofSGetPrevSrc` | 24 |  | `ListGetPrev` | `AppDpofGetPrevSrc` |
| `802b4224` | `DpofSGetFmt` | 12 |  | — | `DpofJFlushSrcList` |
| `802b4230` | `PutCharAtEnd` | 64 |  | `strlen` | `DpofStrWrapAndCat`, `DpofWriteLine`, `DpofFlushHeader`, `DpofSFlushSrc`, `DpofJFlushJob` +1 |
| `802b4270` | `DpofStrWrapAndCat` | 252 |  | `PutCharAtEnd`, `strlen`, `DpofStrCpy`, `strcpy` | `DpofOpenVuqReg`, `DpofFlushHeader`, `DpofSFlushSrc`, `DpofJFlushJob`, `DpofStrAttachCpy` |
| `802b436c` | `DpofWriteLine` | 332 | Texts: `VUQ` | `strcat`, `PutCharAtEnd`, `strcmp`, `DpofFilePuts`, `strcpy` | `DpofOpenVuqReg`, `DpofFlushHeader`, `DpofCloseVuqReg`, `DpofPrintListStr`, `DpofSFlushSrc` +2 |
| `802b44b8` | `DpofOpenVuqReg` | 292 | Texts: `VUQ`, `RGN`, `BGN` +2 | `DpofWriteLine`, `DpofStrWrapAndCat`, `strcat` | `DpofFlushHeader`, `DpofMarkVuqRegion` |
| `802b45dc` | `DpofFlushHeader` | 1156 | Texts: `[HDR]`, `GEN`, `REV` +7 | `DpofOpenVuqReg`, `DpofWriteLine`, `DpofStrCpy`, `PutCharAtEnd`, `strlen` +2 | `DpofWrite` |
| `802b4a60` | `DpofCloseVuqReg` | 56 | Texts: `END`, `VUQ`, `RGN` | `DpofWriteLine` | `DpofFlushFooter`, `DpofMarkVuqRegion` |
| `802b4a98` | `DpofFlushFooter` | 52 |  | `DpofCloseVuqReg` | `DpofWrite` |
| `802b4acc` | `DpofPrintListStr` | 252 |  | `DpofWriteLine`, `strtok` | `DpofJFlushJob` |
| `802b4bc8` | `DpofSFlushSrc` | 708 | Texts: `IMG`, `SRC`, `CFG` +5 | `DpofComposePath`, `DpofWriteLine`, `DpofStrWrapAndCat`, `strcat`, `strlen` +1 | `DpofJFlushSrcList` |
| `802b4e8c` | `DpofJFlushSrcList` | 464 |  | `ListGetHead`, `DpofSGetFmt`, `DpofStrGetFmt`, `DpofWriteLine`, `DpofSFlushSrc` +1 | `DpofJFlushJob` |
| `802b505c` | `DpofJFlushJob` | 1932 | Texts: `[JOB]`, `%03d`, `PLY` +19 | `DpofJCheckJob`, `DpofJGetJobType`, `DpofJob2FileType`, `DpofWriteLine`, `DpofJGetJobId` +9 | `DpofWrite` |

## Os/Dpof/DpofFile.c

10 functions, `802b57e8` to `802b5cf0`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802b57e8` | `DpofFileOpen` | 576 | Texts: `\MISC` | `strcmp`, `PoolAllocEx`, `_fx_directory_create`, `_fx_file_delete`, `_fx_file_create` +3 | `DpofFopen` |
| `802b5a28` | `DpofFopen` | 8 | Short; only call is to `DpofFileOpen` | `DpofFileOpen` | `DpofWrite`, `DpofLoad` |
| `802b5a30` | `DpofFileEof` | 16 |  | — | `DpofPGoToNextSection` |
| `802b5a40` | `DpofFileError` | 8 |  | — | `DpofPGoToNextSection` |
| `802b5a48` | `DpofFileClose` | 116 |  | `_fx_file_close`, `_fx_media_flush`, `PoolFreeEx` | `DpofWrite`, `DpofLoad` |
| `802b5abc` | `DpofFileTell` | 8 |  | — | `DpofFileGets`, `DpofPGetNextLine`, `DpofPCustomParseJob` |
| `802b5ac4` | `DpofFilePuts` | 80 |  | `strlen`, `_fx_file_write` | `DpofWriteLine`, `DpofFlushVuqJob` |
| `802b5b14` | `DpofFileSeek` | 64 |  | `_fx_file_seek` | `DpofFileGets`, `DpofPGetNextLine`, `DpofLoadHeader`, `DpofPCustomParseJob` |
| `802b5b54` | `DpofFileGets` | 412 |  | `DpofFileTell`, `_fx_file_read`, `strchr`, `strncpy`, `DpofFileSeek` | `DpofDumpFile`, `DpofPGoToNextSection`, `DpofPGetNextLine` |
| `802b5cf0` | `DpofDumpFile` | 328 | Texts: `DUMPING DPOF FILE %s...`, `%d: %s`, `DPOF: END OF DPOF FILE %s` | `PoolAllocEx`, `Printf_B`, `_fx_file_open`, `DpofFileGets`, `_fx_file_close` +1 | — |

## Between Os/Dpof/DpofFile.c and Os/Dpof/DpofReader.c

11 functions, `802b5e38` to `802b694c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802b5e38` | `DpofDBInitFileInfo` | 172 | Data: `DPOF_FILE_HEADER_DEFAULT_REV`, `DPOF_FILE_HEADER_DEFAULT_CRT` | `strcpy`, `DpofStrAllocCpy` | `DpofDbInit` |
| `802b5ee4` | `DpofDBReleaseFileInfo` | 200 |  | `DpofStrRelease` | `DpofDbRelease` |
| `802b5fac` | `DpofGetHeader` | 320 | Calls through a pointer | `DpofDbGetDb`, `strncpy`, `DpofStrCpy` | `AppDpofHeaderParam` |
| `802b60ec` | `DpofSetHeader` | 632 | Data: `DPOF_FILE_HEADER_DEFAULT_REV`, `DPOF_FILE_HEADER_DEFAULT_CRT` | `DpofDbGetDb`, `strncpy`, `DpofStrAllocCpy` | `DpofPParseHeader`, `AppDpofHeaderParam` |
| `802b6364` | `isNewSection` | 152 | Texts: `[HDR]`, `[JOB]`, `VUQ RGN` | `strcmp`, `strncmp` | `DpofPGoToNextSection`, `DpofPGetNextLine`, `DpofPCustomParseJob` |
| `802b63fc` | `DpofPGoToNextSection` | 268 |  | `isNewSection`, `DpofFileGets`, `DpofStrTrimEnd`, `DpofStrTrimStart`, `DpofFileEof` +2 | `DpofLoadHeader`, `DpofLoadJobs` |
| `802b6508` | `DpofPGetNextLine` | 196 |  | `DpofFileTell`, `DpofFileGets`, `DpofStrTrimEnd`, `isNewSection`, `DpofFileSeek` | `DpofPParseVuqReg`, `DpofLoadHeader`, `DpofPParseJob`, `DpofPCustomParseJob` |
| `802b65cc` | `DpofPGetTokenId` | 248 | Texts: `%7[^ ]`. Data: `DPOF_PARSER_TOKENS` | `sscanf`, `strcmp`, `DpofCnvFileType2InUse` | `DpofLoadHeader`, `DpofPParseJob` |
| `802b66c4` | `DpofPRemoveEmptyStr` | 172 |  | `strstr`, `strlen` | `DpofPParseHeader`, `DpofPParseJobLine` |
| `802b6770` | `DpofPParseVuqReg` | 476 | Texts: `VUQ RGN = %3s`, `END`, `BGN` +2 | `sscanf`, `strcmp`, `DpofPGetNextLine`, `strncmp`, `strchr` +3 | `DpofLoadHeader`, `DpofLoadJobs` |
| `802b694c` | `DpofPParseHeader` | 964 | Calls through a pointer | `DpofCnvFileType2InUse`, `DpofPRemoveEmptyStr`, `DpofStrTrimEnd`, `sscanf`, `DpofSetHeader` | `DpofLoadHeader` |

## Os/Dpof/DpofReader.c

6 functions, `802b6d10` to `802b77ac`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802b6d10` | `DpofLoadHeader` | 652 | Texts: `VUQ RGN`, `[HDR]`. Data: `DPOF_MANDATORY_MASK` | `DpofCnvFileType2InUse`, `DpofFileSeek`, `DpofPGoToNextSection`, `strncmp`, `strcmp` +7 | `DpofLoad` |
| `802b6f9c` | `getMaskId` | 64 |  | — | `DpofPParseJob` |
| `802b6fdc` | `align4` | 12 |  | — | `DpofPParseJobLine` |
| `802b6fe8` | `DpofPParseJobLine` | 1396 | Texts: `HTM`. Data: `hStatLastSrc`, `uiStatLastFmt` | `align4`, `DpofPRemoveEmptyStr`, `DpofStrTrimEnd`, `sscanf`, `DpofJSetParam` +9 | `DpofPParseJob` |
| `802b755c` | `DpofPParseJob` | 592 | Data: `uiStatLastFmt`, `hStatLastSrc`, `DPOF_MANDATORY_MASK` | `DpofGetPool`, `DpofFileType2Job`, `DpofJCreateJob`, `DpofPGetNextLine`, `DpofPGetTokenId` +6 | `DpofLoadJobs` |
| `802b77ac` | `DpofPCustomParseJob` | 496 | Calls through a pointer | `DpofDbGetDb`, `DpofFileTell`, `memcpy`, `DpofPGetNextLine`, `strlen` +4 | `DpofLoadJobs` |

## Between Os/Dpof/DpofReader.c and Os/Dpof/DpofDb.c

3 functions, `802b799c` to `802b7d98`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802b799c` | `DpofLoadJobs` | 972 | Texts: `VUQ RGN`, `[JOB]` | `DpofCnvFileType2InUse`, `PoolAllocEx`, `DpofPGoToNextSection`, `strncmp`, `strcmp` +13 | `DpofLoad` |
| `802b7d68` | `DpofDbResetJobId` | 48 |  | — | `DpofDbInit`, `DpofVuqReorderJobs` |
| `802b7d98` | `DpofDbInit` | 232 |  | `DpofCnvFileType2InUse`, `ListReset`, `DpofDBInitFileInfo`, `DpofDbResetJobId`, `DpofInitDbVuq` | `DpofInit`, `AppDpofReadWriteFile` |

## Os/Dpof/DpofDb.c

30 functions, `802b7e80` to `802b9478`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802b7e80` | `DpofInit` | 476 | Texts: `DpofSetGet`. Data: `bDpofSetGetMutex`, `txDpofSetGetMutex` | `DpofCheckLen`, `PoolAllocEx`, `DpofInitVuq`, `DpofDbInit`, `_tx_mutex_create` | `AppDpofInit` |
| `802b805c` | `DpofDbGetDb` | 56 |  | — | `DpofGetHeader`, `DpofSetHeader`, `DpofPCustomParseJob`, `DpofIsDbInUse`, `DpofIsChangedFile` +15 |
| `802b8094` | `DpofIsDbInUse` | 56 |  | `DpofDbGetDb` | `DpofWrite`, `AppDpofRemoveImage`, `AppDpofRemoveImageByName` |
| `802b80cc` | `DpofSetDbInUse` | 144 |  | — | `AppDpofReadWriteFile` |
| `802b815c` | `DpofDbRelease` | 184 |  | `DpofDBReleaseFileInfo`, `ListRemove`, `DpofJDestroyJob`, `ListGetHead` | `DpofRelease`, `AppDpofReadWriteFile` |
| `802b8214` | `DpofRelease` | 120 |  | `DpofDbRelease`, `DpofReleaseVuq`, `PoolDestroy`, `PoolFreeEx` | `AppDpofRelease` |
| `802b828c` | `DpofIsChangedFile` | 68 |  | `DpofDbGetDb` | `AppDpofReadWriteFile` |
| `802b82d0` | `DpofSetChangedFile` | 56 |  | `DpofDbGetDb` | `AppDpofReadWriteFile`, `AppDpofHeaderParam`, `AppDpofAddJob`, `AppDpofRemoveJob`, `AppDpofSetJobParamInt` +7 |
| `802b8308` | `DpofDbIsEmpty` | 76 |  | `DpofDbGetDb` | `DpofWrite` |
| `802b8354` | `DpofDbGetParam` | 208 |  | `DpofDbGetDb` | `AppDpofReadWriteFile`, `AppDpofGetParam` |
| `802b8424` | `DpofDbSetParam` | 444 |  | `DpofDbGetDb`, `DpofVuqUpdateEntry`, `DpofVuqReleaseEntry` | `DpofLoadHeader`, `AppDpofSetParam` |
| `802b85e0` | `DpofGetPool` | 20 |  | — | `DpofPParseJob`, `DpofLoadJobs`, `DpofDbAssignNewJobId`, `AppDpofReadWriteFile`, `AppDpofAddJob` +8 |
| `802b85f4` | `DpofGetVuq` | 8 |  | — | `DpofMarkVuqRegion`, `DpofFlushVuqJob`, `DpofWrite`, `AppDpofGetJobParamStr` |
| `802b85fc` | `DpofMarkVuqRegion` | 188 | Data: `byCurrentVuqRegId.0` | `DpofCloseVuqReg`, `DpofGetVuq`, `DpofOpenVuqReg` | `DpofFlushVuqJob`, `DpofWrite` |
| `802b86b8` | `DpofFlushVuqJob` | 280 | Calls through a pointer | `DpofGetVuq`, `DpofVuqGetParam`, `DpofMarkVuqRegion`, `DpofFilePuts` | `DpofWrite` |
| `802b87d0` | `DpofGetLookups` | 8 |  | — | `DpofPParseJob`, `DpofWrite`, `AppDpofAddJob`, `AppDpofAddSrcToJob`, `AppDpofRemoveImage` +7 |
| `802b87d8` | `DpofWrite` | 936 | Texts: `\MISC` | `DpofDbIsEmpty`, `DpofDbGetDb`, `PoolAllocEx`, `DpofFopen`, `DpofGetVuq` +16 | `AppDpofReadWriteFile` |
| `802b8b80` | `DpofLoad` | 432 |  | `DpofDbGetDb`, `DpofFopen`, `PoolAllocEx`, `DpofLoadHeader`, `DpofFileClose` +2 | `AppDpofReadWriteFile` |
| `802b8d30` | `DpofAddJob` | 248 | Calls through a pointer | `DpofJGetJobType`, `ListAddTail` | `DpofLoadJobs`, `AppDpofAddJob`, `AppDpofAddJobByName` |
| `802b8e28` | `DpofRemoveJob` | 260 | Calls through a pointer | `DpofJGetJobType`, `ListRemove` | `AppDpofRemoveJob` |
| `802b8f2c` | `DpofGetFirstJobDb` | 68 |  | `DpofDbGetDb`, `ListGetHead` | `DpofSortJobByFirstImgSrcDcfAsc`, `DpofRenumberJobs`, `AppDpofGetFirstJobInFile` |
| `802b8f70` | `DpofGetNumOfJobs` | 112 | Calls through a pointer | — | — |
| `802b8fe0` | `DpofDbUpdateMaxJobId` | 68 |  | — | `DpofDbReserveId`, `DpofDbTryReserveId`, `DpofDbFreeId` |
| `802b9024` | `DpofDbReserveId` | 188 |  | `DpofJob2FileType`, `DpofDbGetDb`, `DpofDbUpdateMaxJobId` | `DpofLoadJobs`, `DpofDbAssignNewJobId`, `AppDpofAddJob`, `AppDpofAddJobByName` |
| `802b90e0` | `DpofDbAssignNewJobId` | 148 |  | `DpofJGetParam`, `DpofDbReserveId`, `DpofGetPool`, `DpofJSetParam` | `DpofVuqReorderJobs`, `DpofRenumberJobs` |
| `802b9174` | `DpofVuqReorderJobs` | 352 |  | `DpofDbGetDb`, `DpofDbResetJobId`, `ListGetHead`, `DpofJGetParam`, `ListGetPrev` +4 | `AppDpofReadWriteFile` |
| `802b92d4` | `DpofDbTryReserveId` | 148 |  | `DpofJob2FileType`, `DpofDbGetDb`, `DpofDbUpdateMaxJobId` | `DpofLoadJobs` |
| `802b9368` | `DpofDbFreeId` | 132 |  | `DpofJob2FileType`, `DpofDbGetDb`, `DpofDbUpdateMaxJobId` | `DpofLoadJobs`, `AppDpofAddJob`, `AppDpofRemoveJob`, `AppDpofAddJobByName` |
| `802b93ec` | `DpofDbUpdateSourceCnt` | 140 |  | `DpofDbGetDb` | `AppDpofReadWriteFile`, `AppDpofAddJob`, `AppDpofRemoveJob`, `AppDpofAddSrcToJob`, `AppDpofRemoveSrc` +1 |
| `802b9478` | `DpofSortJobByFirstImgSrcDcfAsc` | 684 |  | `DpofDbGetDb`, `DpofGetFirstJobDb`, `DpofJSortSrcByDcfAsc`, `DpofJGetNextJob`, `PoolAllocEx` +5 | `AppDpofReadWriteFile` |

## Between Os/Dpof/DpofDb.c and Os/Dpof/DpofUtil.c

3 functions, `802b9724` to `802b9838`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802b9724` | `DpofRenumberJobs` | 200 |  | `DpofDbGetDb`, `DpofGetFirstJobDb`, `DpofDbAssignNewJobId`, `DpofJGetNextJob` | `AppDpofReadWriteFile` |
| `802b97ec` | `DpofCheckLen` | 76 |  | — | `DpofSSetParam`, `DpofInit`, `DpofStrAllocCpy` |
| `802b9838` | `DpofStrCpy` | 140 |  | `strncpy`, `strcpy` | `DpofJGetParam`, `DpofStrWrapAndCat`, `DpofFlushHeader`, `DpofJFlushJob`, `DpofGetHeader` |

## Os/Dpof/DpofUtil.c

28 functions, `802b98c4` to `802bab4c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802b98c4` | `DpofStrRelease` | 144 |  | `PoolFreeEx` | `DpofJDestroyJob`, `DpofDBReleaseFileInfo`, `DpofStrAllocCpy` |
| `802b9954` | `DpofStrAllocCpy` | 432 |  | `DpofStrRelease`, `DpofCheckLen`, `strncpy`, `PoolAllocEx` | `DpofJSetParam`, `DpofDBInitFileInfo`, `DpofSetHeader`, `DpofStrAttachCpy` |
| `802b9b04` | `DpofStrAttachCpy` | 496 |  | `strlen`, `DpofStrWrapAndCat`, `strncpy`, `PoolFreeEx`, `PoolAllocEx` +1 | `DpofJSetParam` |
| `802b9cf4` | `DpofLookUpItem` | 204 |  | `strncmp`, `strncpy` | `DpofSetDcfFile` |
| `802b9dc0` | `DpofLookupGet` | 148 |  | `strncasecmp` | `DpofSContainsImage` |
| `802b9e54` | `DpofSetImagePath` | 108 |  | `strncpy` | `DpofSrcSetImagePath`, `DpofPParseJobLine` |
| `802b9ec0` | `DpofSetDcfFile` | 252 |  | `DpofLookUpItem`, `strncpy` | `DpofSrcSetImagePath`, `DpofSCreateSrc` |
| `802b9fbc` | `DpofComposePath` | 280 | Texts: `"../%s/%03d%s/%s%04d.%s"`, `DCIM` | `strncpy`, `sprintf` | `DpofSGetParam`, `DpofSFlushSrc` |
| `802ba0d4` | `DpofCnvFileType2InUse` | 56 |  | — | `DpofPGetTokenId`, `DpofPParseHeader`, `DpofLoadHeader`, `DpofLoadJobs`, `DpofDbInit` |
| `802ba10c` | `DpofCnvInUse2FileType` | 64 |  | — | — |
| `802ba14c` | `DpofJob2FileType` | 64 |  | — | `DpofJCreateJob`, `DpofJFlushJob`, `DpofDbReserveId`, `DpofDbTryReserveId`, `DpofDbFreeId` +9 |
| `802ba18c` | `DpofFileType2Job` | 56 |  | — | `DpofPParseJob` |
| `802ba1c4` | `DpofJCnvRot` | 108 |  | — | `DpofJSetParam`, `DpofJGetParam`, `DpofJFlushJob` |
| `802ba230` | `DpofUintGetFmt` | 128 | Data: `DPOF_FMT_STR_TABLE` | `strcmp` | `DpofPParseJobLine` |
| `802ba2b0` | `DpofStrGetFmt` | 44 | Data: `DPOF_FMT_STR_TABLE` | — | `DpofJFlushSrcList` |
| `802ba2dc` | `DpofUintDscType` | 116 | Texts: `DTM`, `FID`, `CMT` | `strcmp` | `DpofPParseJobLine` |
| `802ba350` | `DpofPUintJobType` | 132 | Data: `DPOF_JOBTYPE_STR_TABLE` | `strcmp` | `DpofPParseJobLine` |
| `802ba3d4` | `DpofStrGetJobType` | 276 | Texts: `%02d`, `%04d`. Data: `DPOF_JOBTYPE_STR_TABLE` | `strcpy`, `PutCharAtEnd`, `strlen`, `sprintf` | `DpofJFlushJob` |
| `802ba4e8` | `DpofStrTrimEnd` | 116 |  | `strlen` | `DpofPGoToNextSection`, `DpofPGetNextLine`, `DpofPParseHeader`, `DpofPParseJobLine` |
| `802ba55c` | `DpofStrTrimStart` | 72 |  | — | `DpofPGoToNextSection` |
| `802ba5a4` | `DpofSetGetParam` | 192 | Data: `txDpofSetGetMutex`, `bDelEmptyMiscFolder.0` | `_tx_mutex_get`, `_tx_mutex_put` | `AppSetParamLong`, `DpofWrite` |
| `802ba664` | `DpofPrintfStr` | 200 |  | `strlen`, `Printf_B` | — |
| `802ba72c` | `DpofVuqGetParam` | 128 |  | — | `DpofFlushVuqJob`, `AppDpofGetJobParamStr` |
| `802ba7ac` | `DpofVuqUpdateEntry` | 732 |  | `strlen`, `PoolReallocEx`, `strcpy`, `strcmp`, `memset` +1 | `DpofPParseVuqReg`, `DpofDbSetParam`, `AppDpofSetJobParamStr` |
| `802baa88` | `DpofVuqReleaseEntry` | 148 |  | `PoolFreeEx` | `DpofDbSetParam`, `DpofReleaseVuq`, `AppDpofSetJobParamStr` |
| `802bab1c` | `DpofInitDbVuq` | 24 |  | — | `DpofDbInit` |
| `802bab34` | `DpofInitVuq` | 24 |  | — | `DpofInit` |
| `802bab4c` | `DpofReleaseVuq` | 148 |  | `PoolFreeEx`, `DpofVuqReleaseEntry` | `DpofRelease` |

## Between Os/Dpof/DpofUtil.c and Os/Usb/Usb2\_0/Device/DriverWired.c

11 functions, `802babe0` to `802bbc80`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802babe0` | `DpofGetObjectSize` | 8 | Always returns 40 | — | `AppDpofInit` |
| `802bae78` | `UsbDcSubmitTransaction` | 464 | Data: `gsUsbPhys`, `gsDqh`, `gsDtd` | `_tx_thread_interrupt_control` | `UsbDcTransferComplete`, `UsbDcEpTransfer` |
| `802bb048` | `UsbDcTransferComplete` | 152 | Data: `gsUsbPhys`, `lActualBytesDone` | `UsbDcSubmitTransaction` | `UsbDcMmuIsr`, `UsbDcIsr` |
| `802bb0e0` | `UsbDcMmuIsr` | 36 | Data: `iMmuEp` | `UsbDcTransferComplete`, `_tx_isr_mask` | via pointer: `UsbDcIsrsRegister` |
| `802bb104` | `UsbDcEpCancelTransfer` | 304 | Data: `gsDtd`, `gsUsbPhys`, `gsDqh` | — | `UsbDcIsr`, `UsbDcEpStall` |
| `802bb234` | `UsbDcTrapIsr` | 144 | Data: `gulChipFreq` | — | via pointer: `UsbDcIsrsRegister` |
| `802bb2c4` | `UsbDcInit` | 644 | Data: `gulChipFreq`, `hClient`, `ulDcSpeedRequest` +5 | `DcuClientStop`, `DcuClientStart`, `memset`, `DcuClientOpen` | `UsbDcIsr`, `UsbDeviceConnectWired` |
| `802bb548` | `UsbDcIsr` | 1416 | Data: `gsUsbPhys`, `gulChipFreq`, `gsDtd` +2 | `UsbDcInit`, `UsbDcTransferComplete`, `_tx_isr_unmask`, `UsbDcEpCancelTransfer` | via pointer: `UsbDcIsrsRegister` |
| `802bbad0` | `UsbDcEpDeinit` | 176 | Data: `gsUsbPhys` | — | `UsbDcDeinit` |
| `802bbb80` | `UsbDcDeinit` | 256 | Data: `bDcInitalized`, `gsUsbPhys`, `bDcSpeedChangeOK` +1 | `UsbDcEpDeinit`, `DcuClientClose` | `UsbDeviceConnectWired` |
| `802bbc80` | `UsbDcEpInit` | 428 | Data: `gsUsbPhys`, `gsDqh` | — | via pointer: `UsbInit` |

## Os/Usb/Usb2\_0/Device/DriverWired.c

1 function, `802bbe2c` to `802bbe2c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802bbe2c` | `UsbDcEpTransfer` | 252 | Texts: `Failed assertion '%s' at line %d of '%s'.`. Data: `gsUsbPhys` | `UsbDcSubmitTransaction`, `__assfail` | via pointer: `UsbInit` |

## Between Os/Usb/Usb2\_0/Device/DriverWired.c and Os/Usb/Usb2\_0/Device/Scan.c

8 functions, `802bbf28` to `802bc1cc`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802bbf28` | `UsbDcSetAddress` | 24 |  | — | via pointer: `UsbInit` |
| `802bbf40` | `UsbDcEpStall` | 336 | Data: `gsUsbPhys` | `UsbDcEpCancelTransfer` | via pointer: `UsbInit` |
| `802bc090` | `UsbDcSetTestMode` | 44 |  | — | `OnStdStatus` |
| `802bc0bc` | `UsbDcSetSpeed` | 52 | Data: `bDcSpeedChangeOK`, `ulDcSpeedRequest` | — | via pointer: `UsbInit` |
| `802bc0f0` | `UsbDcGetSpeed` | 12 | Returns `ulDcSpeed` | — | via pointer: `UsbInit` |
| `802bc0fc` | `UsbDcIsrsRegister` | 140 | Data: `sIsrUsbDc`, `sIsrUsbDcTrap`, `sIsrUsbDcMmu` | `_tx_isr_register`, `_tx_isr_unmask` | `UsbDeviceOpenWired` |
| `802bc188` | `UsbDcIsrsUnregister` | 68 | Data: `sIsrUsbDc`, `sIsrUsbDcTrap`, `sIsrUsbDcMmu` | `_tx_isr_mask`, `_tx_isr_unregister` | `UsbDeviceCloseWired` |
| `802bc1cc` | `UsbSearchLanguage` | 56 |  | — | `UsbGetDesc` |

## Os/Usb/Usb2\_0/Device/Scan.c

2 functions, `802bc204` to `802bc470`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802bc204` | `UsbDeleteDescCb` | 620 | Calls through a pointer | `PoolFreeEx` | via pointer: `UsbDeleteDesc` |
| `802bc470` | `UsbSubmitDescCb` | 628 | Data: `byStringIndex`, `pbyEnumData` | `memcpy`, `PoolAllocEx` | via pointer: `UsbSubmitDesc` |

## Between Os/Usb/Usb2\_0/Device/Scan.c and Os/Usb/Usb2\_0/Device/Transfer.c

10 functions, `802bc6e4` to `802bd054`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802bc6e4` | `UsbScanDescTree` | 1020 | Calls through a pointer | — | `UsbSubmitDesc`, `UsbDeleteDesc` |
| `802bcae0` | `UsbGetDesc` | 480 | Calls through a pointer | `UsbSearchLanguage` | `UsbDeviceOnStdSetup`, `UsbDeviceOnResetComplete` |
| `802bccc0` | `UsbSubmitDesc` | 28 | Short; only call is to `UsbScanDescTree`. Data: `byStringIndex` | `UsbScanDescTree` | `UsbDeviceOpenWired` |
| `802bccdc` | `UsbDeleteDesc` | 16 | Short; only call is to `UsbScanDescTree` | `UsbScanDescTree` | `AgentOnSetUsbMode` |
| `802bccec` | `UsbSetReadSetupEvent` | 148 | Data: `gsUsbPhys` | `_tx_thread_interrupt_control`, `_tx_event_flags_set` | `UsbDeviceOnSetup` |
| `802bcd80` | `UsbRegisterReadSetupTransfers` | 140 | Data: `gsUsbPhys` | `_tx_thread_interrupt_control` | `PtpUsbAgent`, `MassStorageAgent`, `CustomUsbAgent`, `UsbAgent`, `MultiUsbAgent` +1 |
| `802bce0c` | `UsbDeviceOnSetup` | 300 |  | `UsbDeviceGetEpStatus`, `UsbSetReadSetupEvent`, `UsbDeviceOnStdSetup` | via pointer: `UsbDeviceOpenWired` |
| `802bcf38` | `UsbDeviceOnTransfer` | 180 | Data: `gsUsbPhys` | `UsbDeviceGetEpStatus`, `UsbDeviceOnStdTransferComplete`, `_tx_event_flags_set` | via pointer: `UsbDeviceRead`, `UsbDeviceWrite` |
| `802bcfec` | `UsbDeviceEpOpen` | 104 | Data: `gsUsbPhys` | — | `PtpUsbAgent`, `PtpMultiConfig`, `MassStorageAgent`, `MassStorageMultiConfig`, `CustomUsbAgent` +3 |
| `802bd054` | `UsbDeviceEpClose` | 44 | Data: `gsUsbPhys` | — | `PtpUsbAgent`, `PtpMultiConfig`, `MassStorageAgent`, `MassStorageMultiConfig`, `CustomUsbAgent` +3 |

## Os/Usb/Usb2\_0/Device/Transfer.c

6 functions, `802bd080` to `802bd53c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802bd080` | `UsbDeviceRead` | 472 | Data: `gsUsbPhys` | `PoolAllocEx`, `_tx_event_flags_get`, `CPU_FlushDCacheRegion`, `memcpy`, `PoolFreeEx` | `PtpUsbDeviceReadUncached`, `PtpVendorEPControlListener`, `ProcessBOStall`, `MassStorageHandleClassCommand`, `MassStorageBulkEpThread` +5 |
| `802bd258` | `UsbDeviceReadSetup` | 248 | Data: `gsUsbPhys` | `_tx_event_flags_get`, `UsbDeviceGetEpStatus`, `UsbDeviceGetSetupPacket` | `PtpVendorEPControlListener`, `ControlEpThread`, `CustomControlThread`, `PtpEPControlListener`, `UsbClientCommand` |
| `802bd350` | `TimerUsbWriteTimeout` | 32 | Short; only call is to `_tx_event_flags_set`. Data: `gsUsbPhys` | `_tx_event_flags_set` | via pointer: `UsbInit` |
| `802bd370` | `UsbDeviceWrite` | 376 | Data: `gsUsbPhys` | `_tx_event_flags_get`, `UsbDeviceGetEpStatus`, `TimerDeactivate`, `TimerChange`, `TimerActivate` +1 | `BlockingPrint`, `VideoWriterMain`, `PtpSendNonDataContainer`, `PtpStreamSendData`, `PtpSendDataContainer` +12 |
| `802bd4e8` | `UsbDeviceCancelTransfer` | 84 | Data: `gsUsbPhys` | — | `StillWriterEnd`, `MassStorageAgent`, `PtpEventManager`, `PtpEventManagerFinalize`, `PtpEPControlListener` +1 |
| `802bd53c` | `UsbDeviceGetTransferStatus` | 216 | Data: `gsUsbPhys` | `_tx_event_flags_get`, `memcpy`, `PoolFreeEx` | `PtpEPBulkListener`, `ProcessBOStall`, `MassStorageBulkEpThread`, `UfiCmdHandler`, `PtpStall` |

## Between Os/Usb/Usb2\_0/Device/Transfer.c and Os/Usb/Usb2\_0/Device/Standard.c

10 functions, `802bd614` to `802bd8d8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802bd614` | `UsbDeviceWaitEvent` | 116 | Data: `gsUsbPhys` | `_tx_event_flags_get` | `PtpUsbAgent`, `MassStorageAgent`, `CustomUsbAgent`, `UsbAgent`, `MultiUsbAgent` +1 |
| `802bd688` | `UsbDeviceWaitEventNoClear` | 112 | Data: `gsUsbPhys` | `_tx_event_flags_get` | `UsbDeviceConnectWired` |
| `802bd6f8` | `UsbDeviceStall` | 88 | Data: `gsUsbPhys` | — | `PtpVendorEPControlListener`, `ProcessBOStall`, `PtpStall` |
| `802bd750` | `UsbDeviceCancelReadSetup` | 100 | Data: `gsUsbPhys` | `_tx_event_flags_set` | `MassStorageMultiDisconnect`, `PtpEndControlThread`, `UsbMultiDisconnect` |
| `802bd7b4` | `WusbDeviceDnCountSet` | 168 |  | `_tx_thread_interrupt_control` | `WusbDeviceDnSchedule`, `UsbDeviceOnStdTransferComplete`, `UsbDeviceOnStdSetup`, `OnStdWusbDnTransferComplete`, `WusbDeviceOnStdMmcReceive` +2 |
| `802bd85c` | `WusbDeviceDnCountGet` | 28 |  | — | `OnStdWusbDnTransferComplete`, `WusbDeviceOnStdMmcReceive` |
| `802bd878` | `WusbDeviceDnTimeSet` | 28 |  | — | `OnStdWusbDnTransferComplete` |
| `802bd894` | `WusbDeviceDnTimeGet` | 28 |  | — | `WusbDeviceOnStdMmcReceive` |
| `802bd8b0` | `WusbDeviceDnObjectGet` | 40 |  | — | `WusbDeviceDnSchedule`, `OnStdWusbDnTransferComplete`, `WusbDeviceOnStdMmcReceive` |
| `802bd8d8` | `WusbDeviceDnSizeGet` | 80 | Calls through a pointer | — | `WusbDeviceDnsAlloc`, `WusbDeviceOnStdMmcReceive` |

## Os/Usb/Usb2\_0/Device/Standard.c

14 functions, `802bd928` to `802be47c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802bd928` | `WusbDeviceDnsAlloc` | 148 | Texts: `oom` | `WusbDeviceDnSizeGet`, `PoolCallocEx` | — |
| `802bd9bc` | `WusbDeviceDnSchedule` | 380 | Calls through a pointer | `_tx_event_flags_set`, `WusbDeviceDnCountSet`, `WusbDeviceDnObjectGet` | — |
| `802bdb38` | `UsbDeviceOnStdTransferComplete` | 148 | Data: `gsUsbPhys` | `_tx_counter_get`, `WusbDeviceDnCountSet` | `UsbDeviceOnTransfer`, `OnStdStatus` |
| `802bdbcc` | `OnStdStatus` | 292 | Data: `bDoTestMode`, `wTestMode`, `uwTestPacket` +1 | `UsbDcSetTestMode`, `UsbDeviceOnStdTransferComplete` | `OnSetAddressStatus`, `OnSetConfigurationStatus`, `OnSetWusbDataTxPowerStatus`, `OnSetConnectionContextStatus` |
| `802bdcf0` | `OnSetAddressStatus` | 236 | Data: `gsUsbPhys` | `TimerDeactivate`, `OnStdStatus` | `TimerUsbSetAddressTimeout` |
| `802bdddc` | `OnSetConfigurationStatus` | 144 | Data: `gsUsbPhys` | `_tx_event_flags_set`, `OnStdStatus` | via pointer: `OnSetConfigurationSetup` |
| `802bde6c` | `OnSetWusbDataTxPowerStatus` | 68 | Data: `gsUsbPhys` | `OnStdStatus` | via pointer: `UsbDeviceOnStdSetup` |
| `802bdeb0` | `OnSetConnectionContextStatus` | 168 | Data: `gsUsbPhys` | `OnStdStatus` | via pointer: `UsbDeviceOnStdSetup` |
| `802bdf58` | `OnSetKeyReadComplete` | 84 | Data: `gsUsbPhys` | — | via pointer: `OnSetDescriptorSetup` |
| `802bdfac` | `TimerUsbSetAddressTimeout` | 56 | Data: `gsUsbPhys` | `OnSetAddressStatus` | — |
| `802bdfe4` | `OnSetDescriptorSetup` | 464 | Data: `gsUsbPhys` | `PoolFreeEx`, `PoolCallocEx` | `UsbDeviceOnStdSetup` |
| `802be1b4` | `OnSetConfigurationSetup` | 544 | Data: `bInSetConfigProcess`, `gsUsbPhys`, `UsbCreateInterfaceDesc` +1 | `_tx_event_flags_set` | `UsbDeviceOnStdSetup` |
| `802be3d4` | `OnGetConfigurationSetup` | 168 | Data: `gsUsbPhys` | — | `UsbDeviceOnStdSetup` |
| `802be47c` | `UsbDeviceOnStdSetup` | 3872 | Texts: `UsbWrite`. Data: `gsUsbPhys`, `UsbCreateInterfaceDesc`, `bDoTestMode` +1 | `TimerActivate`, `OnSetConfigurationSetup`, `OnGetConfigurationSetup`, `OnSetDescriptorSetup`, `UsbGetDesc` +5 | `UsbDeviceOnSetup` |

## Between Os/Usb/Usb2\_0/Device/Standard.c and Os/Usb/Usb2\_0/Device/Descriptor.c

5 functions, `802bf39c` to `802bfc00`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802bf39c` | `OnStdWusbDnTransferComplete` | 204 | Data: `gsUsbPhys` | `WusbDeviceDnObjectGet`, `WusbDeviceDnCountGet`, `WusbDeviceDnCountSet`, `_tx_counter_get`, `WusbDeviceDnTimeSet` +1 | via pointer: `WusbDeviceOnStdMmcReceive` |
| `802bf468` | `WusbDeviceOnStdMmcReceive` | 1524 | Data: `gsUsbPhys`, `gulChipFreq` | `WusbDeviceDnCountSet`, `_tx_event_flags_set`, `memcmp`, `WusbDeviceDnCountGet`, `WusbDeviceDnObjectGet` +3 | — |
| `802bfa5c` | `TimerWusbTrustTimeoutCheck` | 168 | Data: `gsUsbPhys`, `gulChipFreq` | `_tx_counter_get`, `WusbDeviceDnCountSet`, `_tx_event_flags_set` | — |
| `802bfb04` | `WusbDeviceEventsListner` | 252 | Data: `DcuSlotMachineLoadToPage` | `_tx_event_flags_get`, `UsbDeviceOnReset`, `_tx_event_flags_set`, `UsbDeviceConnect` | — |
| `802bfc00` | `UsbDeviceSetConfigSendStatus` | 84 | Data: `bInSetConfigProcess`, `gsUsbPhys` | — | `PtpUsbAgent`, `MassStorageAgent`, `CustomUsbAgent`, `MultiUsbAgent`, `UsbAgent` |

## Os/Usb/Usb2\_0/Device/Descriptor.c

14 functions, `802bfc54` to `802c0a14`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802bfc54` | `UsbCreateDeviceDesc` | 556 |  | `PoolAllocEx`, `PoolCallocEx` | `AgentCreateUsbDescriptor` |
| `802bfe80` | `UsbCreateConfigDesc` | 296 |  | `PoolAllocEx`, `PoolCallocEx` | `AgentCreateUsbDescriptor`, `MultiAddConfigDesc` |
| `802bffa8` | `UsbCreateInterfaceAssociationDesc` | 252 |  | `PoolAllocEx`, `PoolCallocEx` | — |
| `802c00a4` | `UsbCreateInterfaceDesc` | 276 |  | `PoolAllocEx`, `PoolCallocEx` | `PtpGetInterface`, `MassStorageGetInterface`, `CustomGetInterface`, `UsbAgentGetInterface` |
| `802c01b8` | `UsbCreateEndpointDesc` | 352 | Texts: `Failed assertion '%s' at line %d of '%s'.`, `byInterval >= 6 && byInterval <= 16` | `PoolAllocEx`, `__assfail` | `PtpGetInterface`, `MassStorageGetInterface`, `CustomGetInterface`, `UsbAgentGetInterface` |
| `802c0318` | `UsbCreateStringDesc` | 152 |  | `PoolAllocEx`, `memcpy` | `AgentCreateUsbDescriptor` |
| `802c03b0` | `UsbAddDesc` | 404 | Calls through a pointer | — | `PtpGetInterface`, `AgentConfigDescAddInterface`, `AgentCreateUsbDescriptor`, `MassStorageGetInterface`, `AgentPtpAddDesc` +3 |
| `802c0544` | `UsbAddStringDesc` | 236 | Calls through a pointer | — | `AgentCreateUsbDescriptor` |
| `802c0630` | `UsbProduceDeviceQualifiers` | 212 |  | — | `UsbDeviceOpenWired` |
| `802c0704` | `WusbCreateDevCapUwbDesc` | 252 |  | `PoolAllocEx` | — |
| `802c0800` | `WusbCreateBosDesc` | 156 |  | `PoolAllocEx` | — |
| `802c089c` | `WusbCreateEpCompanionDesc` | 240 |  | `PoolAllocEx` | — |
| `802c098c` | `WusbCreateEncTypeDesc` | 136 |  | `PoolAllocEx` | — |
| `802c0a14` | `WusbCreateSecurityDesc` | 156 |  | `PoolAllocEx` | — |

## Os/Usb/Usb2\_0/Device/Usb.c

1 function, `802c0ab0` to `802c0ab0`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802c0ab0` | `UsbInit` | 632 | Texts: `ocus`, `Err : %s`, `UsbDevice` +1. Data: `gsUsbPhys` | `memset`, `PoolCallocEx`, `PoolAllocEx`, `_tx_event_flags_create`, `TimerCreate` +1 | in a table: `sSectionInit` |

## Between Os/Usb/Usb2\_0/Device/Usb.c and Os/Usb/Usb2\_0/Device/Device.c

11 functions, `802c0d28` to `802c1224`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802c0d28` | `UsbDeviceGetPhy` | 24 | Data: `gsUsbPhys` | — | `AgentOnSetUsbMode`, `MultiAgentInit` |
| `802c0d40` | `UsbDeviceGetPhyType` | 28 |  | — | `AgentOnSetUsbMode`, `AppGetUsbPhyType` |
| `802c0d5c` | `UsbDeviceOpen` | 216 | Data: `gsUsbPhys` | `UsbDeviceControlStateInit`, `_tx_event_flags_set` | `AgentOnSetUsbMode` |
| `802c0e34` | `UsbDeviceClose` | 164 | Data: `gsUsbPhys` | `TimerDeactivate`, `_tx_event_flags_set`, `UsbDeviceControlStateInit` | `AgentOnSetUsbMode` |
| `802c0ed8` | `UsbForceVbus` | 116 |  | — | `UsbDeviceConnect` |
| `802c0f4c` | `UsbDeviceConnect` | 400 | Data: `gsUsbPhys`, `bRunning.0` | `_tx_thread_interrupt_control`, `UsbForceVbus`, `_tx_event_flags_set`, `OsThreadSleepMS`, `UsbDeviceControlStateInit` | `Reboot`, `WusbDeviceEventsListner`, `AgentOnUsbConnect`, `AgentOnUsbDetect`, `AgentOnSetUsbMode` |
| `802c10dc` | `UsbDeviceGetStatus` | 116 |  | — | `PtpUsbAgent`, `MassStorageAgent`, `CustomUsbAgent`, `UsbAgent`, `MultiUsbAgent` +4 |
| `802c1150` | `UsbDeviceSetSpeed` | 88 | Data: `gsUsbPhys` | — | `AppSetParamLong` |
| `802c11a8` | `UsbDeviceGetSpeed` | 52 | Calls through a pointer | — | `AppGetParamLong`, `CustomUsbAgent` |
| `802c11dc` | `UsbDeviceGetEpStatus` | 72 |  | — | `UsbDeviceOnSetup`, `UsbDeviceOnTransfer`, `UsbDeviceReadSetup`, `UsbDeviceWrite`, `UsbDeviceOnStdSetup` |
| `802c1224` | `UsbDeviceGetEpPacketSize` | 52 |  | — | `VideoWriterMain`, `PtpSendNonDataContainer`, `PtpStreamSendData`, `PtpSendDataContainer`, `PtpHceMultiDataPhaseHandle` +2 |

## Os/Usb/Usb2\_0/Device/Device.c

1 function, `802c1258` to `802c1258`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802c1258` | `UsbDeviceControlStateInit` | 352 | Data: `gsUsbPhys` | `TimerDeactivate`, `memset`, `PoolFreeEx`, `WusbDeviceDnCountSet` | `UsbInit`, `UsbDeviceOpen`, `UsbDeviceClose`, `UsbDeviceConnect`, `UsbDeviceOnReset` |

## Between Os/Usb/Usb2\_0/Device/Device.c and Os/Usb/Usb2\_0/Device/OpenWired.c

5 functions, `802c13b8` to `802c163c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802c13b8` | `UsbDeviceOnResetComplete` | 364 | Data: `gsUsbPhys` | `UsbGetDesc`, `_tx_event_flags_set` | via pointer: `UsbDeviceOpenWired` |
| `802c1524` | `UsbDeviceOnSuspend` | 36 | Data: `gsUsbPhys` | `_tx_event_flags_set` | via pointer: `UsbDeviceOpenWired` |
| `802c1548` | `UsbDeviceOnReset` | 208 | Data: `gsUsbPhys` | `UsbDeviceControlStateInit`, `_tx_event_flags_set` | `WusbDeviceEventsListner` |
| `802c1618` | `UsbDeviceGetSetupPacket` | 36 |  | — | `UsbDeviceReadSetup` |
| `802c163c` | `UsbDeviceInstallDcCallback` | 116 | Data: `gsUsbPhys` | — | `UsbDeviceOpenWired` |

## Os/Usb/Usb2\_0/Device/OpenWired.c

1 function, `802c16b0` to `802c16b0`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802c16b0` | `UsbDeviceOpenWired` | 244 | Texts: `Failed assertion '%s' at line %d of '%s'.`, `uiDeviceDescNum == 2`. Data: `gsUsbPhys` | `CguUnitSetEnabled`, `UsbDcIsrsRegister`, `UsbDeviceInstallDcCallback`, `UsbSubmitDesc`, `UsbProduceDeviceQualifiers` +1 | via pointer: `UsbInit` |

## Between Os/Usb/Usb2\_0/Device/OpenWired.c and Os/Usb/Usb2\_0/Host/Transfer.c

12 functions, `802c17a4` to `802c20cc`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802c17a4` | `UsbDeviceCloseWired` | 44 |  | `UsbDcIsrsUnregister`, `CguUnitSetEnabled` | via pointer: `UsbInit` |
| `802c17d0` | `UsbDeviceConnectWired` | 160 | Texts: `HIGH SPEED`, `USB: %s`, `FULL SPEED`. Data: `gsUsbPhys` | `UsbDcInit`, `UsbDeviceWaitEventNoClear`, `Printf_B`, `UsbDcDeinit` | via pointer: `UsbInit` |
| `802c1ab4` | `UsbHostHubClearFeature` | 184 |  | `UsbHostControlTransfer` | `UsbHostHubMain`, `UsbHostPortReset` |
| `802c1b6c` | `UsbHostHubSetFeature` | 236 | Texts: `port %d` | `Printf_B`, `UsbHostControlTransfer` | `UsbHostHubMain`, `UsbHostPortReset` |
| `802c1c58` | `UsbHostHubGetStatus` | 132 |  | `UsbHostControlTransfer` | `UsbHostHubMain`, `UsbHostPortReset` |
| `802c1cdc` | `UsbHostHubGetHubDescriptor` | 96 |  | `UsbHostControlTransfer` | `UsbHostHubMain` |
| `802c1d3c` | `UsbHostHubMain` | 708 | Texts: `Hub!!`. Data: `evHost`, `txPortQueue`, `hRootPort` +3 | `_tx_event_flags_get`, `OsThreadSleepMS`, `UsbHostPortReset`, `UsbHostDeviceOpen`, `UsbHostGetDefaultPipe` +8 | via pointer: `UsbHostOpen` |
| `802c2000` | `UsbHostOnConnect` | 20 | Short; only call is to `_tx_event_flags_set`. Data: `evHost` | `_tx_event_flags_set` | via pointer: `UsbHostOpen` |
| `802c2014` | `UsbHostOnResetComplete` | 60 | Data: `evHost`, `byHostRecentSpeed` | `_tx_event_flags_set` | via pointer: `UsbHostOpen` |
| `802c2050` | `UsbHostOnRemoteWakeup` | 48 | Texts: `UsbHostOnRemoteWakeup`. Data: `evHost` | `Printf_B`, `_tx_event_flags_set` | via pointer: `UsbHostOpen` |
| `802c2080` | `UsbHostOnTransferComplete` | 76 |  | `UsbHcEpGetStatus`, `_tx_event_flags_set` | via pointer: `UsbHostSend`, `UsbHostReceive` |
| `802c20cc` | `UsbHostSend` | 164 |  | `UsbHcTransfer`, `_tx_event_flags_get`, `UsbHcEpGetStatus` | `MassStorageDoReadWrite10`, `_fx_mass_storage_driver` |

## Os/Usb/Usb2\_0/Host/Transfer.c

1 function, `802c2170` to `802c2170`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802c2170` | `UsbHostReceive` | 368 |  | `UsbHcTransfer`, `PoolAllocEx`, `_tx_event_flags_get`, `UsbHcEpGetStatus`, `memcpy` +1 | `MassStorageDoReadWrite10`, `_fx_mass_storage_driver` |

## Os/Usb/Usb2\_0/Host/Open.c

9 functions, `802c22e0` to `802c2a54`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802c22e0` | `UsbHostOpen` | 612 | Texts: `UsbHost`, `Usb ports queue`, `Usb Hub`. Data: `sIsrUsbHc`, `sIsrUsbHcTrap`, `sIsrUsbHcMmu` +10 | `CguUnitSetEnabled`, `_tx_isr_register`, `UsbHcInstallCallback`, `PoolAllocEx`, `_tx_event_flags_create` +4 | `AgentUsbHostConnect` |
| `802c2544` | `UsbHostPortConnect` | 60 | Data: `txPortQueue` | `_tx_queue_receive` | `AgentUsbHostConnect` |
| `802c2580` | `UsbHostPortDisconnect` | 8 | Always returns 1 | — | — |
| `802c2588` | `TimerUsbTimeout` | 64 | Texts: `Usb Timeout!` | `Printf_B`, `UsbHcEpCancelTransfer`, `_tx_event_flags_set` | via pointer: `UsbHostPipeOpen` |
| `802c25c8` | `UsbHostPipeOpen` | 356 | Texts: `UsbPipe`, `Usb Pipe Timer` | `PoolAllocEx`, `UsbHcPipeOpen`, `_tx_event_flags_create`, `_tx_timer_create`, `PoolFreeEx` | `UsbHostDeviceOpen`, `HostMassStorageOpen` |
| `802c272c` | `UsbHostPipeClose` | 164 |  | `UsbHcPipeClose`, `_tx_event_flags_delete`, `_tx_timer_delete`, `PoolFreeEx` | `UsbHostDeviceClose`, `UsbHostDeviceOpen` |
| `802c27d0` | `UsbHostDeviceClose` | 256 | Data: `uiHostDeviceCount`, `psHostDevices` | `UsbHostPipeClose`, `PoolFreeEx` | `UsbHostHubMain`, `UsbHostClose` |
| `802c28d0` | `UsbHostClose` | 388 | Data: `sIsrUsbHc`, `sIsrUsbHcMmu`, `sIsrUsbHcTrap` +8 | `_tx_isr_mask`, `_tx_isr_unregister`, `UsbHostDeviceClose`, `PoolFreeEx`, `_tx_queue_delete` +3 | `AgentUsbHostDisconnect` |
| `802c2a54` | `UsbHostDeviceOpen` | 2400 | Texts: `set address failed`, `USB: End enumeration`. Data: `byHostRecentSpeed`, `uiHostDeviceCount`, `psHostDevices` | `OsThreadSleepMS`, `PoolAllocEx`, `UsbHostPipeOpen`, `UsbHostControlTransfer`, `PoolCallocEx` +7 | `UsbHostHubMain`, `AgentUsbHostConnect` |

## Between Os/Usb/Usb2\_0/Host/Open.c and Os/Usb/Usb2\_0/Host/Utility.c

3 functions, `802c33b4` to `802c33d8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802c33b4` | `UsbHostGetDefaultPipe` | 8 |  | — | `UsbHostHubMain`, `UsbHostPortReset`, `AgentUsbHostConnect`, `HostMassStorageOpen` |
| `802c33bc` | `UsbHostGetFirstDescriptor` | 28 |  | — | `UsbHostHubMain`, `AgentUsbHostConnect`, `AgentUsbHostDisconnect`, `HostMassStorageOpen` |
| `802c33d8` | `UsbHostGetNextDescriptor` | 120 |  | — | `AgentUsbHostConnect`, `AgentUsbHostDisconnect`, `HostMassStorageOpen` |

## Os/Usb/Usb2\_0/Host/Utility.c

1 function, `802c3450` to `802c3450`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802c3450` | `UsbHostGetTransferStatus` | 164 |  | `_tx_event_flags_get`, `memcpy`, `PoolFreeEx` | `MassStorageDoReadWrite10`, `_fx_mass_storage_driver` |

## Between Os/Usb/Usb2\_0/Host/Utility.c and Os/Usb/Usb2\_0/Host/Driver.c

12 functions, `802c34f4` to `802c3ed0`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802c34f4` | `UsbHostCancelTransfer` | 32 | Short; only call is to `UsbHcEpCancelTransfer` | `UsbHcEpCancelTransfer` | — |
| `802c3514` | `UsbHostGetCurrentFrameNumber` | 8 | Always returns 1 | — | — |
| `802c351c` | `UsbHostGetStatus` | 24 |  | — | — |
| `802c3534` | `UsbHostPortReset` | 332 | Data: `evHost` | `UsbHcBusReset`, `UsbHostGetDefaultPipe`, `UsbHostHubSetFeature`, `UsbHostHubGetStatus`, `UsbHostHubClearFeature` +1 | `UsbHostHubMain`, `AgentUsbHostConnect` |
| `802c3680` | `UsbHostPortSuspend` | 32 | Short; only call is to `UsbHcBusSuspend` | `UsbHcBusSuspend` | — |
| `802c36a0` | `UsbHostPortResume` | 32 | Short; only call is to `UsbHcBusResume` | `UsbHcBusResume` | — |
| `802c36c0` | `UsbHcInit` | 476 | Data: `hClient`, `gsPfl`, `HceGetResourceTable` +9 | `DcuClientStop`, `DcuClientStart`, `memset`, `DcuClientOpen` | `UsbHostOpen` |
| `802c389c` | `UsbHcPipeClose` | 136 | Data: `gsPipes`, `iPipeCounter`, `bAsyncEmpty` | — | `UsbHostPipeClose`, `UsbHcDeinit` |
| `802c3924` | `UsbHcDeinit` | 208 | Data: `bHcInitalized`, `gsPipes`, `hClient` | `UsbHcPipeClose`, `DcuClientClose` | `UsbHostClose` |
| `802c39f4` | `UsbHcAllocateBw` | 432 | Data: `psFrameAlloc`, `gsQh`, `gsPfl` | — | `UsbHcPipeOpen` |
| `802c3ba4` | `UsbHcPipeOpen` | 812 | Data: `gsPipes`, `iPipeCounter`, `bAsyncEmpty` +1 | `UsbHcAllocateBw` | `UsbHostPipeOpen` |
| `802c3ed0` | `UsbHcSubmitTransaction` | 520 | Data: `gsQh`, `gsQtd`, `bAsyncEnable` +1 | — | `UsbHcTransfer`, `UsbHcTransactionComplete` |

## Os/Usb/Usb2\_0/Host/Driver.c

1 function, `802c40d8` to `802c40d8`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802c40d8` | `UsbHcTransfer` | 348 | Texts: `Failed assertion '%s' at line %d of '%s'.`, `((ULONG)pbyDataBuffer & 0x3) == 0 ¦¦ byTokenPid …` | `UsbHcSubmitTransaction`, `CPU_FlushDCacheRegion`, `__assfail` | `UsbHostSend`, `UsbHostReceive`, `UsbHostControlTransfer` |

## Between Os/Usb/Usb2\_0/Host/Driver.c and Os/Usb/Usb2\_0/Host/ControlTransfer.c

12 functions, `802c4234` to `802c48c8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802c4234` | `UsbHcTransactionComplete` | 76 | Data: `lActualBytesDone` | `UsbHcSubmitTransaction` | `UsbHcMmuIsr`, `UsbHcIsr` |
| `802c4280` | `UsbHcMmuIsr` | 36 | Data: `psMmuPipe` | `UsbHcTransactionComplete`, `_tx_isr_mask` | via pointer: `UsbHostOpen` |
| `802c42a4` | `UsbHcIsr` | 780 | Data: `gsPipes`, `gsQtd`, `fnResetCompCb` +3 | `UsbHcTransactionComplete`, `_tx_isr_unmask` | via pointer: `UsbHostOpen` |
| `802c45b0` | `UsbHcTrapIsr` | 80 | Data: `fnRemoteWakeup` | — | via pointer: `UsbHostOpen` |
| `802c4600` | `UsbHcEpGetStatus` | 24 |  | — | `UsbHostOnTransferComplete`, `UsbHostSend`, `UsbHostReceive`, `UsbHostDeviceOpen`, `UsbHostOnControlTransferComplete` +1 |
| `802c4618` | `UsbHcEpCancelTransfer` | 176 | Data: `gsQh` | — | `TimerUsbTimeout`, `UsbHostCancelTransfer` |
| `802c46c8` | `UsbHcBusReset` | 64 | Data: `bInReset` | — | `UsbHostPortReset` |
| `802c4708` | `UsbHcBusSuspend` | 104 |  | — | `UsbHostPortSuspend` |
| `802c4770` | `UsbHcBusResume` | 192 | Data: `gulChipFreq` | — | `UsbHostPortResume` |
| `802c4830` | `UsbHcInstallCallback` | 84 | Data: `fnRemoteWakeup`, `fnConnect`, `fnResetCompCb` | — | `UsbHostOpen` |
| `802c4884` | `UsbHostOnControlTransferComplete` | 68 |  | `_tx_timer_deactivate_api`, `UsbHcEpGetStatus`, `_tx_event_flags_set` | via pointer: `UsbHostControlTransfer` |
| `802c48c8` | `UsbHostOnControlPhaseComplete` | 76 |  | `UsbHcEpGetStatus`, `_tx_event_flags_set` | via pointer: `UsbHostControlTransfer` |

## Os/Usb/Usb2\_0/Host/ControlTransfer.c

1 function, `802c4914` to `802c4914`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802c4914` | `UsbHostControlTransfer` | 840 |  | `UsbHcTransfer`, `_tx_timer_change`, `_tx_timer_activate_api`, `_tx_event_flags_get`, `PoolAllocEx` +2 | `_fx_mass_storage_driver`, `UsbHostHubClearFeature`, `UsbHostHubSetFeature`, `UsbHostHubGetStatus`, `UsbHostHubGetHubDescriptor` +11 |

## USB host: standard requests

16 functions, `802c4c5c` to `802c558c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802c4c5c` | `UsbHostStdGetStatus` | 280 |  | `UsbHostControlTransfer` | — |
| `802c4d74` | `UsbHostStdClearFeature` | 208 |  | `UsbHostControlTransfer` | — |
| `802c4e44` | `UsbHostStdSetFeature` | 208 |  | `UsbHostControlTransfer` | — |
| `802c4f14` | `UsbHostStdGetDescriptor` | 200 |  | `UsbHostControlTransfer` | `UsbHostDeviceOpen` |
| `802c4fdc` | `UsbHostStdSetDescriptor` | 196 |  | `UsbHostControlTransfer` | — |
| `802c50a0` | `UsbHostStdGetConfiguration` | 96 |  | `UsbHostControlTransfer` | — |
| `802c5100` | `UsbHostStdSetConfiguration` | 116 |  | `UsbHostControlTransfer` | `UsbHostDeviceOpen` |
| `802c5174` | `UsbHostStdGetInterface` | 120 |  | `UsbHostControlTransfer` | — |
| `802c51ec` | `UsbHostStdSetInterface` | 156 |  | `UsbHostControlTransfer` | — |
| `802c5288` | `UsbHostStdSynchFrame` | 120 |  | `UsbHostControlTransfer` | — |
| `802c5318` | `__gthr_validate` | 128 | Texts: `GTHR Mutex`. Data: `bGthrMutexCreated`, `txGthrMutex` | `_tx_thread_interrupt_control`, `_tx_mutex_create` | `__gthr_ztx_once` |
| `802c5398` | `__gthr_ztx_once` | 152 | Data: `txGthrMutex` | `__gthr_validate`, `_tx_mutex_get`, `_tx_mutex_put` | `init_object_mutex_once`, `uw_init_context_1`, `get_globals_init_once()`, `__cxa_allocate_exception` |
| `802c5430` | `__gthr_ztx_key_create` | 168 |  | `_tx_thread_identify` | `get_globals_init()` |
| `802c54d8` | `__gthr_ztx_key_delete` | 96 |  | `_tx_thread_identify` | — |
| `802c5538` | `__gthr_ztx_getspecific` | 84 |  | `_tx_thread_identify` | `__cxa_get_globals_fast`, `__cxa_get_globals` |
| `802c558c` | `__gthr_ztx_setspecific` | 84 |  | `_tx_thread_identify` | `__cxa_get_globals` |

## PC and printer connection

16 functions, `8032c944` to `8032d95c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8032c944` | `HCE_PCDestructor` | 364 | Data: `gModeStatus`, `uiPrint_Spec`, `wPictbridge` +13 | `ReverseInitDPSVariable`, `I43_SetTimer`, `I43_SetParam`, `WaitForInt`, `SetIsStartAccess` +6 | in a table: `asHCEModes` |
| `8032cab0` | `PictCardCheck` | 544 | Data: `bUSBSuccess`, `wPictbridge`, `bHasPictValidImage` +14 | `InitDPSVariable`, `GetTotalPicNum`, `HCE_SetDisplayMode`, `dispatch`, `M_DrawErrorMsg` +12 | `ConnectPrinter`, `HCE_PCConstructor` |
| `8032ccd0` | `MassStorageMsg` | 104 | Data: `bWrongConnect`, `bUSBSuccess`, `bMassStorage` +1 | `FunctionLEDOn`, `ConfigGet`, `I43_SetParam` | `HceMain`, `ConnectComputer`, `HCE_PCConstructor` |
| `8032cd38` | `WrongConnect` | 76 | Data: `gAdjControl`, `bConfiguredMsg`, `bMassStorage` +2 | — | `HceMain`, `ConnectComputer`, `HCE_PCConstructor`, `HCE_WaitForMsg` |
| `8032cd84` | `HCE_OnPCSecondaryKeys` | 8 | Empty: does nothing | — | in a table: `psPCSecLoop` |
| `8032cd8c` | `HCE_PrimOnPCTimer` | 8 | Empty: does nothing | — | in a table: `psPCPrimLoop` |
| `8032cd94` | `HCE_SecOnPCTimer` | 8 | Empty: does nothing | — | in a table: `psPCSecLoop` |
| `8032cd9c` | `ProcessPowerBtnForUsbMode` | 72 |  | `I43_UsbConnect`, `PwmTimerLedDisable`, `GetCurrentModeStatus`, `SetPreviousModeStatus`, `HCE_PowerOff` | `ProcessFor_UFI_COMMAND_Check`, `ConnectComputer`, `USBCommunication_PRINTER`, `HCE_PCConstructor` |
| `8032cde4` | `CheckPowerOff` | 172 | Data: `gSYSTEM` | `IsUsbConnected`, `PwmTimerLedDisable`, `GetCurrentModeStatus`, `GetPreviousModeStatus`, `HCE_PowerOff` +1 | `ProcessFor_UFI_COMMAND_Check`, `ConnectComputer`, `USBCommunication_PRINTER`, `HCE_PCConstructor` |
| `8032ce90` | `ProcessFor_UFI_COMMAND_Check` | 400 | Data: `command_check_timer_cnt.1`, `gSYSTEM` | `I43_SetTimer`, `CheckPowerOff`, `FunctionLEDOn`, `HostGetMessage`, `FunctionLEDOff` +7 | `ConnectComputer`, `HCE_PCConstructor` |
| `8032d020` | `ConnectComputer` | 1128 | Texts: `Retry USB Connect!!!`. Data: `wPictbridge`, `gSYSTEM`, `bUSBSuccess` +7 | `GetIsMounted`, `HCE_SetVirtualHCEMode`, `GetDriveType`, `I43_SetParam`, `M_DrawErrorMsg` +30 | `HCE_OnPCProcessKeys`, `HCE_PCConstructor`, `ui_pictbridge_popup_connecting_usb` |
| `8032d488` | `GoToTheUsbMenu` | 76 | Data: `bConnetAutoToMenu` | `I43_SetTimer`, `I43_UsbConnect`, `PwmTimerLedDisable`, `OsThreadSleepMS`, `OSDDrawPictbridgeConfirmBox` | `USBCommunication_PRINTER`, `HCE_PCConstructor` |
| `8032d4d4` | `USBCommunication_PRINTER` | 420 | Data: `gSYSTEM`, `bUSBSuccess` | `I43_SetParam`, `CheckPowerOff`, `HostGetMessage`, `OsThreadSleepMS`, `SetIsSoundFinished` +5 | `ConnectPrinter`, `HCE_PCConstructor` |
| `8032d678` | `ConnectPrinter` | 456 | Data: `sCurrButtons`, `sOldButtons`, `sActionButtons` +11 | `GetMediaStatus`, `ReverseInitDPSVariable`, `OSDClearConfirmBox`, `M_DrawErrorMsg`, `I43_SetUsbMode` +16 | `HCE_OnPCProcessKeys`, `HCE_PCConstructor`, `ui_pictbridge_popup_connecting_usb` |
| `8032d840` | `HCE_OnPCProcessKeys` | 284 | Data: `wPictbridge`, `bUSBSuccess`, `bConnetAutoToMenu` +3 | `IsUsbConnected`, `CheckScriptOnDisconnedUSB`, `ConnectComputer`, `GetCurrentModeStatus`, `SetPreviousModeStatus` +4 | in a table: `psPCPrimLoop` |
| `8032d95c` | `HCE_PCConstructor` | 2464 | Texts: `hadingOff()`. Data: `sSysSet`, `bConnecting`, `bMassStorage` +33 | `AeIRISWaitOff`, `S_SetBootEvent`, `FD_SetMode`, `Accel_SetThreadStatus`, `I43_SetParam` +54 | in a table: `asHCEModes` |

## Scattered functions

9 functions, `806ff740` to `806ff870`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `806ff740` | `AppDpsPrintIfEnabled` | 28 | Short; only call is to `AppDpsPrint` | `AppDpsPrint` | `I43_DpsAction` |
| `806ff75c` | `AppDpsConfigIfEnabled` | 28 | Short; only call is to `AppDpsConfig` | `AppDpsConfig` | `I43_DpsConfig` |
| `806ff778` | `AppDpsAddImageIfEnabled` | 64 |  | `AppDpsAddImage` | `I43_DpsAddImage` |
| `806ff7b8` | `AppDpsAddImageByNameIfEnabled` | 68 |  | `AppDpsAddImageByName` | `I43_DpsAddImageByName` |
| `806ff7fc` | `AppDpsGetPrinterCapabilityIfEnabled` | 28 | Short; only call is to `AppDpsGetPrinterCapability` | `AppDpsGetPrinterCapability` | `I43_DpsGetPrinterCapability`, `I43_DpsGetExtendedPrinterCapability` |
| `806ff818` | `AppDpsGetDeviceStatusIfEnabled` | 28 | Short; only call is to `AppDpsGetDeviceStatus` | `AppDpsGetDeviceStatus` | `I43_DpsGetDeviceStatus` |
| `806ff834` | `AppDpsSetStringIfEnabled` | 32 | Short; only call is to `AppDpsSetString` | `AppDpsSetString` | `AppSetParamArray` |
| `806ff854` | `AppDpsAbortIfEnabled` | 28 | Short; only call is to `AppDpsAbort` | `AppDpsAbort` | `I43_DpsAction` |
| `806ff870` | `AppDpsContinueIfEnabled` | 28 | Short; only call is to `AppDpsContinue` | `AppDpsContinue` | `I43_DpsAction` |

## Coach/OpenFW/10p/HceMtp.c

21 functions, `80700c80` to `80702280`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80700c80` | `HceMtpExit` | 96 | Data: `pMtp_Device` | `DestroyMtpDevice`, `PoolFreeEx` | `HcePtpExit` |
| `80700ce0` | `MtpExtDBFini` | 76 | Data: `pMtp_Device` | `destroyMtpObjTypePropDescList`, `destroyStoreInDevice` | `HcePtpDBDestroy` |
| `80700d2c` | `HceMtpInit` | 320 | Texts: `WMA`. Data: `pMtp_Device`, `_ZTV8MCQPJoin` | `PoolAllocEx`, `InitMtpDevice`, `I43_SetParam`, `I43_PtpRegisterExtension`, `PoolFreeEx` | `HcePtpInit` |
| `80700e6c` | `HceMtpVendorExtension` | 280 | Texts: `microsoft.com: 1.0; microsoft.com/WMPPD: 10.0;`, `osoft.com: 1.0; microsoft.com/WMPPD: 10.0;`, `t.com: 1.0; microsoft.com/WMPPD: 10.0;` +2. Data: `pMtp_Device`, `_ZTV8MCQPJoin`, `DEVICE_PROPERTY_LIST` | `strlen`, `DirectPoolAllocEx`, `strcpy`, `PoolAllocEx` | `HcePtpDeviceInfoManipulation` |
| `80700f84` | `PtpSetObjectProtection` | 60 |  | `SetObjectProtection` | via pointer: `InitMtpDevice` |
| `80700fc0` | `PtpGetStorageInfoHandle` | 292 |  | `GetStorageInfo`, `sizeInBytesStorageInfo`, `PoolAllocEx`, `packStorageInfo`, `deInitStoreInfo` | via pointer: `InitMtpDevice` |
| `807010e4` | `MtpGetObjectPropListHandle` | 408 |  | `GetObjectPropertyList`, `sizeInBytesMtpObjPropList`, `PoolAllocEx`, `packMtpObjPropList`, `PoolFreeEx` +1 | via pointer: `InitMtpDevice` |
| `8070127c` | `MtpGetObjectRefHandle` | 376 |  | `initPtpData`, `GetObjectRef`, `sizeInBytesPtpData`, `PoolAllocEx`, `packPtpData` +2 | — |
| `807013f4` | `MtpSetObjectRefHandle` | 64 |  | `SetObjectRef` | — |
| `80701434` | `MtpSetObjectPropValueHandle` | 76 |  | `SetObjectPropertyValue` | via pointer: `InitMtpDevice` |
| `80701480` | `MtpGetObjectPropValueHandle` | 360 |  | `GetObjectPropertyValue`, `sizeInBytesMtpObjPropValue`, `PoolAllocEx`, `packMtpObjPropValue`, `PoolFreeEx` +1 | via pointer: `InitMtpDevice` |
| `807015e8` | `MtpGetObjectPropDescHandle` | 296 |  | `pGetMtpObjPropDesc`, `sizeInBytesMtpObjPropDesc`, `PoolAllocEx`, `packMtpObjPropDesc`, `PoolFreeEx` | via pointer: `InitMtpDevice` |
| `80701710` | `MtpGetObjectPropsSupportedHandle` | 236 |  | `getObjectSuppoprtedObjectProperty`, `deinitPtpData`, `sizeInBytesPtpData`, `PoolAllocEx`, `packPtpData` | via pointer: `InitMtpDevice` |
| `807017fc` | `PtpGetDevicePropDescHandle` | 280 |  | `getMtpDevPropDesc`, `sizeInBytesMtpDevPropDesc`, `PoolAllocEx`, `packMtpDevPropDesc`, `PoolFreeEx` | via pointer: `InitMtpDevice`, `InitPtpDevice` |
| `80701914` | `PtpGetDevicePropValueHandle` | 280 |  | `getMtpDevPropDesc`, `sizeInBytesMtpDevPropValue`, `PoolAllocEx`, `packMtpDevPropValue`, `PoolFreeEx` | via pointer: `InitMtpDevice`, `InitPtpDevice` |
| `80701a2c` | `PtpSetDevicePropValueHandle` | 64 |  | `SetMtpDevicePropValue` | via pointer: `InitMtpDevice`, `InitPtpDevice` |
| `80701a6c` | `InitBasicMtpObjProperties` | 580 | Data: `_ZN30_GLOBAL__N__ZNSt9type_infoD2Ev14adjust_pointerINS_13vtable_prefixEEEPKT_PKvl` | `initMtpObjTypePropDesc`, `setObjTypePropDescDefaultValuebyPtr`, `setObjTypePropDescFormValuebyPtr` | `InitSupportedPropertiesMtpObject` |
| `80701cb0` | `InitSupportedPropertiesMtpObject` | 1184 |  | `createMtpObjTypePropDescList`, `InitBasicMtpObjProperties`, `initMtpObjTypePropDesc`, `setObjTypePropDescDefaultValuebyPtr`, `setObjTypePropDescFormValuebyPtr` | `MtpExtDBInit` |
| `80702150` | `MtpExtDBInit` | 56 | Data: `pMtp_Device` | `InitDeviceStores`, `InitSupportedPropertiesMtpObject` | `HcePtpDbInit` |
| `80702188` | `InitPtpDevice` | 248 | Data: `pMtp_Device`, `_ZTV8MCQPJoin` | `PoolAllocEx`, `I43_PtpInstallHandler`, `InitDevicePropertiesMtpDevice`, `PoolFreeEx` | `HcePtpInit` |
| `80702280` | `DestroyPtpDevice` | 96 | Data: `pMtp_Device` | `DestroyDevicePropertiesMtpDevice`, `PoolFreeEx` | `HcePtpExit` |

## Between Coach/OpenFW/10p/HceMtp.c and Coach/OpenFW/10p/HceMtpPtpDb.c

15 functions, `807022e0` to `807025ec`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807022e0` | `HceMtpRegister` | 8 | Empty: does nothing | — | — |
| `807022e8` | `MtpGetSecureTimeChallenge` | 8 | Always returns 1 | — | — |
| `807022f0` | `MtpSetSecureTimeResponse` | 8 | Always returns 1 | — | — |
| `807022f8` | `MtpSetLicenseResponse` | 8 | Always returns 1 | — | — |
| `80702300` | `MtpGetSyncList` | 8 | Always returns 1 | — | — |
| `80702308` | `MTPSendMeterChallengeQuery` | 8 | Always returns 1 | — | — |
| `80702310` | `MTPGetMeterChallenge` | 8 | Always returns 1 | — | — |
| `80702318` | `MTPSetMeterResponse` | 8 | Always returns 1 | — | — |
| `80702320` | `MTPCleanDataStore` | 8 | Always returns 1 | — | — |
| `80702328` | `MTPGetLicenseState` | 8 | Always returns 1 | — | — |
| `80702330` | `MTPSendWMDRMPDCommand` | 8 | Always returns 1 | — | — |
| `80702338` | `MTPSendWMDRMPDRequest` | 8 | Always returns 1 | — | — |
| `80702340` | `InitDeviceStores` | 448 |  | `initList`, `I43_GetParamLong`, `initPtpData`, `wcslen`, `appendElementPtpDataByPtr` +2 | `MtpExtDBInit` |
| `80702500` | `GetStorageInfo` | 236 | Data: `pMtp_Device` | `getStoreInfo`, `I43_GetStorageMediaGeometryEx`, `deInitStoreInfo` | `PtpGetStorageInfoHandle` |
| `807025ec` | `SetObjectProtection` | 188 | Data: `pMtp_Device` | `HcePtpIsMediaLogicallyAvailable`, `I43_PtpHandleToType`, `pGetMtpObjPropDesc`, `updateObjPropValue`, `I43_PtpSetProtectionStatus` | `PtpSetObjectProtection` |

## Coach/OpenFW/10p/HceMtpPtpDb.c

9 functions, `807026a8` to `807032cc`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807026a8` | `GetObjectPropertyValueImageExif` | 356 |  | `I43_PtpGetDcfIndexByHandle`, `I43_SetCurrentImage`, `PoolAllocEx`, `I43_SetMemLocationPtr`, `setObjPropValuebyPtr` +2 | `GetObjectPropertyValue` |
| `8070280c` | `GetObjectPropertyValueAvi` | 288 |  | `memset`, `I43_PtpGetDcfIndexByHandle`, `I43_SetCurrentImage`, `I43_GetImageAttributes`, `setObjPropValuebyPtr` | `GetObjectPropertyValue` |
| `8070292c` | `GetObjectPropertyValueWav` | 368 |  | `memset`, `I43_PtpGetDcfIndexByHandle`, `I43_SetCurrentImage`, `I43_GetAudioFileAttr`, `setObjPropValuebyPtr` | `GetObjectPropertyValue` |
| `80702a9c` | `GetObjectPropertyValue` | 1420 | Texts: `%04ld%02ld%02ldT%02ld%02ld%02ld`. Data: `pMtp_Device` | `I43_PtpHandleIsValid`, `I43_PtpHandleToType`, `pGetMtpObjPropDesc`, `getObjPropValue`, `initMtpObjPropValue` +15 | `MtpGetObjectPropValueHandle`, `AppendObjPropList` |
| `80703028` | `GetObjectRef` | 136 | Data: `pMtp_Device` | `I43_PtpHandleToType`, `getObjRef`, `copyPtpData` | `MtpGetObjectRefHandle` |
| `807030b0` | `SetObjectRef` | 148 | Data: `pMtp_Device` | `I43_PtpHandleToType`, `updateObjRef` | `MtpSetObjectRefHandle` |
| `80703144` | `SetObjectPropertyValue` | 276 | Data: `pMtp_Device` | `I43_PtpHandleIsValid`, `I43_PtpHandleToType`, `I43_PtpGetProtectionStatus`, `pGetMtpObjPropDesc`, `updateObjPropValuebyReqData` +2 | `MtpSetObjectPropValueHandle` |
| `80703258` | `AppendObjPropList` | 116 |  | `GetObjectPropertyValue`, `appendMtpObjPropList` | `GetObjectPropertyList` |
| `807032cc` | `GetObjectPropertyList` | 484 |  | `initList`, `PoolAllocEx`, `I43_PtpDbGetObjectHandlesByArg`, `I43_PtpHandleToType`, `pGetMtpObjectPropDescList` +3 | `MtpGetObjectPropListHandle` |

## Between Coach/OpenFW/10p/HceMtpPtpDb.c and Coach/OpenFW/10p/HcePtp.c

3 functions, `807034b0` to `80703564`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807034b0` | `SetMtpDevicePropValue` | 104 |  | `pGetMtpDevPropDesc`, `setDevPropValuebyReqData` | `PtpSetDevicePropValueHandle` |
| `80703518` | `MtpDbRemoveObj` | 76 | Data: `pMtp_Device` | `removeObjectInStore` | `HcePtpDbRemoveObj` |
| `80703564` | `HceMtpVendor` | 144 | Texts: `&&&&&&&&&&&&&&&&psSetup->wIndex:0x%x`. Data: `Mtp_MSOS_Extended_Configuration` | `Printf_B`, `memcpy` | `HcePtpVendor` |

## Coach/OpenFW/10p/HcePtp.c

3 functions, `807035f4` to `80703a9c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807035f4` | `HcePtpDeviceInfoManipulation` | 1056 | Texts: `Samsung Camera`, `1.00`, `Samsung` +3 | `I43_GetUsbMode`, `strlen`, `DirectPoolAllocEx`, `strcpy`, `HceMtpVendorExtension` | `PtpGetDeviceInfoHandler` |
| `80703a14` | `HcePtpVendor` | 136 |  | `I43_GetUsbMode`, `HceMtpVendor` | `PtpVendorEPControlListener` |
| `80703a9c` | `HcePtpStorageInfoManipulation` | 100 | Data: `_ZTV8MCQPJoin` | `strlen`, `DirectPoolAllocEx`, `strcpy` | `PtpGetStorageInfoHandler` |
