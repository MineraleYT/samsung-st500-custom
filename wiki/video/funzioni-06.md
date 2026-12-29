# Video: functions, part 6 of 6

[Home](../README.md) · [Video](README.md) · [previous](funzioni-05.md)

## Zcam/Zmovie/Browse/Movie.c

10 functions, `803299a4` to `8032a900`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `803299a4` | `BrowseMovieStart` | 728 | Texts: `BrowseMovieStart`, `Browse AVI jpegs`, `empty frames` +7. Data: `uiBrowseMode`, `txDecodeThread` | `BrowseMovieGetJpegQueueSize`, `Printf_B`, `MovieSetCaps`, `PoolAllocEx`, `MovieGetCaps` +4 | `BrowseStartMode` |
| `80329c7c` | `BrowseMovieEnd` | 172 | Texts: `BrowseMovieEnd` | `Printf_B`, `MovieGetCaps`, `_tx_queue_delete`, `PoolFreeEx`, `_tx_event_flags_delete` | `BrowseEndMode` |
| `80329d28` | `BrowseMovieInit` | 236 |  | `MovieGetCaps`, `MovieSetCaps`, `memset` | `AppInitMovie` |
| `80329e14` | `BrowseMovieSetState` | 2168 | Texts: `Skip 0x%d!`, `Seek too big!!!`, `Change Direction to %d` +2. Data: `bAviAudioEnabled`, `txDecodeThread` | `MovieGetCaps`, `ApsAviGetCaps`, `Printf_B`, `ApsAviIsChunkVideo`, `MovieSetCaps` +10 | `BrowseAbortMode`, `BrowseServer`, `BrowseDecoderMain`, `BrowseMovieAutoStarter` |
| `8032a68c` | `BrowseMovieAutoStarter` | 188 | Texts: `autostarter aborted 1`, `autostarter aborted 2`. Data: `bBrowseAbort` | `MovieGetCaps`, `_tx_event_flags_get`, `BrowseMovieSetState`, `Printf_B` | via pointer: `BrowseMovieStart` |
| `8032a748` | `BrowseSetMjpegParam` | 168 | Data: `sBrowseMjpegParams` | `ApsCreateHuffmanTablesFromArray` | `BrowseServer` |
| `8032a7f0` | `BrowseGetMjpegParam` | 64 | Data: `sBrowseMjpegParams` | — | — |
| `8032a830` | `BrowseGetMjpegDecodeFlags` | 60 | Data: `sBrowseMjpegParams` | — | `DirectAviGetYUVFrame`, `LoadAvi`, `BrowseDecoderMain` |
| `8032a86c` | `BrowseMovieZoom` | 148 | Texts: `Zooming` | `MovieGetCaps`, `Printf_B`, `_tx_event_flags_set` | `BrowseOnImageZoom` |
| `8032a900` | `BrowseMjpegTrim` | 1908 | Texts: `BM: Error Opening file %s!`, `The start time is over file's length %s!`, `Source does not have valid video / audio data` +7. Data: `guwMjpegFormat`, `ulJpegApp0Offset`, `hGlobalPool` | `PoolFreeEx`, `ApsAviResetChunkId`, `MovieSetCaps`, `AppMediaGetCurrentIdFunc`, `AppGetCurrentObject` +22 | via pointer: `ApsEditMovie` |

## Between Zcam/Zmovie/Browse/Movie.c and Zcam/Zmovie/Browse/Mpeg4/BrowseMpeg4.c

4 functions, `8032b074` to `8032b0d8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8032b074` | `AppPlaybackClipCmd` | 52 |  | `ApsPipePost` | `MonitorPlaybackClipCmd`, `I43_PlaybackClipCmd`, `OnPlaybackClipCmd` |
| `8032b0a8` | `GraphGetStatus` | 36 | Data: `hGrBrowseMpeg4`, `uiGraphStatus` | — | `BrowseMpeg4AbortRoutine`, `BrowseMpeg4Main`, `BrowseMpeg4End` |
| `8032b0cc` | `GraphSetStatus` | 12 | Sets `uiGraphStatus` | — | `BrowseMpeg4AbortRoutine`, `BrowseMpeg4Main`, `BrowseMpeg4Init`, `BrowseMpeg4End`, `BrowseMpeg4AbortThread` |
| `8032b0d8` | `PlayerProc` | 492 | Texts: `APP_ERROR_AUDIO`. Data: `evBrowseMpeg4Event` | `DirectMovieGetGraphDefaultProc`, `HostPostMessage`, `AppSetStatusEvent`, `_tx_event_flags_set`, `Printf_B` +1 | via pointer: `BrowseMpeg4Main` |

## Zcam/Zmovie/Browse/Mpeg4/BrowseMpeg4.c

4 functions, `8032b2c4` to `8032b3d4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8032b2c4` | `BrowseMpeg4FreeCode` | 60 | Data: `pulCodeBuf` | `PoolFreeEx` | `BrowseMpeg4End`, `BrowseMpeg4AbortThread` |
| `8032b300` | `BrowseMpeg4AbortRoutine` | 168 | Data: `txBrowseMpeg4Mutex`, `hGrBrowseMpeg4` | `_tx_mutex_get`, `GraphGetStatus`, `_tx_mutex_put`, `DirectMovieGetPlayerStop`, `GraphSetStatus` | `BrowseMpeg4Main`, `BrowseMpeg4AbortThread` |
| `8032b3a8` | `BrowseMpeg4Abort` | 44 | Short; only call is to `ApsPipePost` | `ApsPipePost` | `BrowseMpeg4Main` |
| `8032b3d4` | `BrowseMpeg4Main` | 2172 | Data: `sBrowseZoomPreScale`, `evBrowseMpeg4Event`, `hGrBrowseMpeg4` +5 | `ApsPipeReceive`, `_tx_event_flags_set`, `DirectMovieGetPlayerGotoTime`, `_tx_event_flags_get`, `ApsPipePost` +37 | via pointer: `BrowseMpeg4Start` |

## Between Zcam/Zmovie/Browse/Mpeg4/BrowseMpeg4.c and Hce/Playback/Touch/Dcm/Category.c

23 functions, `8032bc50` to `8032c3a4`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8032bc50` | `BrowseMpeg4Start` | 136 | Texts: `BrowseMpeg4Main`. Data: `uiBrowseMode` | `ApsPipeOpen`, `OsThreadCreateDynamic`, `ApsPipePost` | `BrowseStartMode` |
| `8032bcd8` | `BrowseMpeg4Init` | 92 | Texts: `BrowseMpeg4`, `BrowseMpeg4Mutex`. Data: `evBrowseMpeg4Event`, `txBrowseMpeg4Mutex`, `sBrowseMpeg4DisplayWindow` | `_tx_event_flags_create`, `_tx_mutex_create`, `GraphSetStatus` | `AppInitMovie` |
| `8032bd34` | `BrowseMpeg4SetState` | 276 | Calls through a pointer | `ApsPipePost` | `BrowseAbortMode`, `BrowseServer` |
| `8032be48` | `BrowseMpeg4End` | 220 | Data: `txBrowseMpeg4Mutex`, `hGrBrowseMpeg4`, `bBrowseMpeg4DisplayBufferKeep` | `_tx_mutex_get`, `GraphGetStatus`, `BrowseMpeg4FreeCode`, `_tx_mutex_put`, `ApsPipeClose` +4 | `BrowseEndMode` |
| `8032bf24` | `BrowseMpeg4Zoom` | 100 | Data: `hGrBrowseMpeg4` | `DirectMovieGetPlayerZoom` | `BrowseOnImageZoom` |
| `8032bf88` | `BrowseMpeg4AutoPlay` | 16 | Data: `sBrowseMpeg4Param` | — | `BrowseOnAviSetAutoPlay` |
| `8032bf98` | `BrowseMpeg4Debug` | 44 | Data: `hGrBrowseMpeg4` | `DirectMovieGetPlayerDump` | `MonitorPlayerDump` |
| `8032bfc4` | `BrowseMpeg4GetVideoFramesNumber` | 40 | Data: `hGrBrowseMpeg4` | `DirectMovieGetPlayerGetFramesNumber` | `AppGetParamLong` |
| `8032bfec` | `BrowseMpeg4SetDisplayWindow` | 300 | Data: `sBrowseMpeg4Param`, `hGrBrowseMpeg4`, `sBrowseMpeg4DisplayWindow` | `HostPostMessage`, `DirectMovieGetPlayerSetDisplayWindow` | `BrowseOnDisplayWindow` |
| `8032c118` | `BrowseMpeg4SetHistorySize` | 12 | Sets `sBrowseMpeg4Param+0x4` | — | `AppSetParamLong` |
| `8032c124` | `BrowseMpeg4GetHistorySize` | 12 | Returns `sBrowseMpeg4Param+0x4` | — | `AppGetParamLong` |
| `8032c130` | `BrowseMpeg4GetCurrentFrameNumber` | 40 | Data: `hGrBrowseMpeg4` | `DirectMovieGetPlayerGetCurrentFrame` | `AppGetParamLong` |
| `8032c158` | `BrowseMpeg4GetMovieHandle` | 112 | Data: `hGrBrowseMpeg4` | `DirectMovieGetPlayerGetMovieHandle` | `BrowseGetMovieHandle` |
| `8032c1c8` | `BrowseMpeg4SetRatio` | 36 | Data: `sBrowseMpeg4Param` | — | `BrowseOnDownscaleRatio` |
| `8032c1ec` | `BrowseMpeg4SetErrorCallback` | 48 | Calls through a pointer | `AvGetRegisterInputFormatErrorCallbackFn` | `BrowseServer` |
| `8032c21c` | `BrowseMpeg4SetProbeCallback` | 48 | Calls through a pointer | `AvGetRegisterInputFormatCustomProbeCall…` | `BrowseServer` |
| `8032c24c` | `BrowseMpeg4SetRewSendPlayComplete` | 16 | Data: `sBrowseMpeg4Param` | — | `BrowseServer` |
| `8032c25c` | `BrowseMpeg4SetSendIpbFlag` | 12 | Sets `sBrowseMpeg4Param+0x11` | — | `BrowseOnSetIpbSendFlag` |
| `8032c268` | `BrowseMpeg4SetDisplayBufferKeep` | 40 | Data: `bBrowseMpeg4DisplayBufferKeep` | — | `BrowseOnModeStart`, `BrowseServer` |
| `8032c290` | `BrowseMpeg4AbortThread` | 148 | Data: `txBrowseMpeg4Mutex`, `hGrBrowseMpeg4` | `BrowseMpeg4AbortRoutine`, `_tx_mutex_get`, `_tx_mutex_put`, `PlayerSetDisplayBufferKeep`, `DirectMovieGetPlayerDestroy` +2 | via pointer: `BrowseMpeg4ErrorHandler` |
| `8032c324` | `BrowseMpeg4ErrorHandler` | 112 | Texts: `Mpeg4AbortRoutine`. Data: `hGrBrowseMpeg4` | `HostPostMessage`, `PlayerDisableDecoding`, `OsThreadCreateEx` | via pointer: `BrowseMpeg4Main` |
| `8032c394` | `BrowseMpeg4AutoSeek` | 16 | Data: `sBrowseMpeg4Param` | — | `BrowseServer` |
| `8032c3a4` | `BrowseMpeg4StartPbFromEnd` | 16 | Data: `sBrowseMpeg4Param` | — | `BrowseServer` |

## Os/Riff/Chunk.c

7 functions, `808b4354` to `808b5098`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `808b4354` | `RiffChunkOpen` | 1736 | Texts: `emdl`, `LIST` | `strlen`, `strchr`, `strncmp`, `Read`, `Seek` +2 | `ApsWavPlay`, `ApsWavCommitFile`, `ApsWavPreloadFile`, `DirectRiffChunkOpen`, `AppGetAudioFileAttributes` +6 |
| `808b4a1c` | `RiffChunkSeek` | 372 |  | `Seek` | `ApsWavPlay`, `ApsWavCommitFile`, `ApsAviReadChunk`, `ApsAviUpdateChunk`, `ApsAviReadRiffChunk` +2 |
| `808b4b90` | `RiffChunkRead` | 256 |  | `Read` | `ApsWavPlay`, `ApsWavPreloadFile`, `DirectRiffChunkRead`, `ApsAviReadChunk`, `ApsAviReadRiffChunk` +3 |
| `808b4c90` | `RiffChunkWrite` | 488 | Texts: `RIFF`, `LIST` | `strlen`, `strncpy`, `Write` | `ApsWavWriteChunk`, `ApsWavPrepareRiffFile`, `ApsWavCommitFile`, `ApsWavDoRecording`, `DirectRiffChunkWrite` +6 |
| `808b4e78` | `RiffChunkInfo` | 112 |  | `strncpy` | `ApsWavPlay`, `ApsWavPreloadFile`, `AppGetAudioFileAttributes`, `ApsAviOpenFileRead` |
| `808b4ee8` | `RiffAllocateCopy` | 432 |  | `PoolAllocEx`, `memcpy`, `PoolReallocEx` | `StoreAviResumeData`, `GetAviResumeData` |
| `808b5098` | `RiffReleaseCopy` | 124 |  | `PoolFreeEx` | `ReleaseAviResumeData` |

## Between Os/Riff/Chunk.c and Os/Riff/Open.c

1 function, `808b5114` to `808b5114`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `808b5114` | `RiffSetFile` | 8 |  | — | `ApsWavCommitFile`, `ApsAviOpenFileOnModify` |

## Os/Riff/Open.c

4 functions, `808b511c` to `808b5260`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `808b511c` | `Open` | 240 | Texts: `TOP` | `PoolAllocEx` | `RiffOpen`, `RiffOpenFile` |
| `808b520c` | `RiffOpen` | 44 | Short; only call is to `Open` | `Open` | — |
| `808b5238` | `RiffOpenFile` | 40 | Short; only call is to `Open` | `Open` | `ApsWavPlay`, `ApsWavPrepareWavFile`, `ApsWavPreloadFile`, `AppGetAudioFileAttributes`, `ApsAviOpenFileWrite` +1 |
| `808b5260` | `RiffClose` | 92 |  | `PoolFreeEx` | `ApsWavPlay`, `ApsWavPrepareRiffFile`, `ApsWavCommitFile`, `ApsWavPreloadFile`, `ApsWavOpenAudio` +2 |
