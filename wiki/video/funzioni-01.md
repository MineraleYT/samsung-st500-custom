# Video: functions, part 1 of 6

[Home](../README.md) · [Video](README.md) · [next](funzioni-02.md)

## Scattered functions

1 function, `80087a0c` to `80087a0c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80087a0c` | `AvfApi_media_set` | 8 | Short; only call is to `Avf_media_set` | `Avf_media_set` | via pointer: `AvfLibRegister` |

## Zcam/Services/DirectMovie/ApsAvAudio.c

7 functions, `80185bf4` to `801869e8`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80185bf4` | `ThreadAvAudioPlayDecoder` | 1328 | Texts: `Codec found`, `Failed to open %s file`, `PAUSE` +4 | `memset`, `gettimeofday`, `AvGetCodecFindDecoderFn`, `Printf_B`, `ApsDcfGetAvInfo` +23 | via pointer: `AvAudioPlayReader` |
| `80186124` | `ThreadAvAudioPlayDecoderToDram` | 532 | Texts: `Codec not found!`, `Codec found`, `decompressed space filled` +1 | `memset`, `AvGetCodecFindDecoderFn`, `Printf_B`, `AvGetCodecAllocContextFn`, `AvGetCodecOpenFn` +8 | via pointer: `AvAudioPlayReader` |
| `80186338` | `AvAudioPlayReader` | 832 | Texts: `Open file %s for reading`, `AvAudio Decoder`, `End playing` +3. Data: `AppConfigMemAccess`, `AppReadI2cBurst` | `Printf_B`, `PoolAllocEx`, `_fx_file_open`, `_fx_file_read`, `AvAudioPlaying` +9 | `ApsAvAudioPlay`, `ApsAvAudioDecompress` |
| `80186678` | `AvAudioDestroyInfo` | 184 |  | `PoolFreeEx`, `_tx_queue_delete`, `_tx_event_flags_delete` | `ApsAvAudioPlay`, `ApsAvAudioDecompress` |
| `80186730` | `AvAudioInitInfo` | 560 | Texts: `AvAudEncReadyBuff`, `AvAudEmptyBuff`, `AvAudioEvent` | `PoolAllocEx`, `_tx_queue_create`, `_tx_queue_send`, `_tx_event_flags_create`, `PoolFreeEx` +1 | `ApsAvAudioPlay`, `ApsAvAudioDecompress` |
| `80186960` | `ApsAvAudioPlay` | 136 |  | `AvAudioInitInfo`, `OsSysCheckAccuracy`, `AvAudioPlayReader`, `AvAudioDestroyInfo` | via pointer: `ApsAvRegister` |
| `801869e8` | `ApsAvAudioDecompress` | 276 | Texts: `hAvPlayInfo init failed` | `AvAudioInitInfo`, `PoolAllocEx`, `OsSysCheckAccuracy`, `AvAudioPlayReader`, `AvAudioDestroyInfo` +3 | `DirectDecompressAudioFile` |

## DirectMovie/Filters/Transform/CodecFilter.c

1 function, `802244e8` to `802244e8`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802244e8` | `IfOpenCodec` | 272 | Calls through a pointer | `PoolGetEx`, `AvGetCodecFindEncoderFn`, `AvGetCodecOpenFn`, `AvGetCodecFindDecoderFn` | `DirectMovieApiAudioPlayerSetFileName`, `DirectMovieApiRecorderCapture`, `DirectMovieApiGStabilizerSetFileName`, `DirectMovieApiGStabilizerCapture`, `DirectMovieApiAudioTranscoderCapture` +5 |

## Between DirectMovie/Filters/Transform/CodecFilter.c and DirectMovie/Engine/Filter.c

63 functions, `802245f8` to `80225600`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802245f8` | `IfCloseCodec` | 60 | Calls through a pointer | `AvGetCodecCloseFn` | `GraphProc`, `RecorderCaptureStop`, `Filter`, `GraphProc`, `DirectMovieApiGStabilizerSetFileName` +7 |
| `80224634` | `IfSetCodecGopSize` | 24 |  | — | `DirectMovieApiRecorderSetGopSize`, `DirectMovieApiGStabilizerSetGopSize`, `DirectMovieApiTranscoderSetGopSize` |
| `8022464c` | `IfSetCodecHrdIgnoreOverflow` | 24 |  | — | `DirectMovieApiRecorderSetHrdIgnoreOverf…`, `DirectMovieApiTranscoderSetHrdIgnoreOve…` |
| `80224664` | `IfSetCodecHrdInputRate` | 24 |  | — | `DirectMovieApiRecorderSetHrdInputRate`, `DirectMovieApiTranscoderSetHrdInputRate` |
| `8022467c` | `IfSetCodecHrdEnable` | 24 |  | — | `DirectMovieApiRecorderSetHrdEnable`, `DirectMovieApiTranscoderSetHrdEnable` |
| `80224694` | `IfSetCodecHrdBufferSize` | 24 |  | — | `DirectMovieApiRecorderSetHrdBufferSize`, `DirectMovieApiTranscoderSetHrdBufferSize` |
| `802246ac` | `IfSetCodecMaxBFrames` | 24 |  | — | `RecorderSetMaxBFrames`, `DirectMovieApiGStabilizerSetMaxBFrames`, `DirectMovieApiTranscoderSetMaxBFrames` |
| `802246c4` | `IfSetCodecFrameSize` | 28 |  | — | `DirectMovieApiRecorderSetFrameSize`, `GStabilizerSetFrameSize`, `DirectMovieApiGStabilizerSetInputFrameS…`, `TranscoderSetFrameSize`, `DirectMovieApiTranscoderSetInputFrameSi…` |
| `802246e0` | `IfSetCodecCaptureRate` | 28 |  | — | `DirectMovieApiRecorderSetCaptureRate`, `DirectMovieApiGStabilizerSetConversionR…`, `DirectMovieApiGStabilizerSetFrameRate`, `DirectMovieApiTranscoderSetConversionRa…`, `DirectMovieApiTranscoderSetFrameRate` |
| `802246fc` | `IfSetCodecBitRate` | 24 |  | — | `DirectMovieApiRecorderRun`, `DirectMovieApiRecorderCapture`, `DirectMovieApiGStabilizerCapture`, `DirectMovieApiAudioTranscoderSetCompres…`, `DirectMovieApiTranscoderCapture` +1 |
| `80224714` | `IfSetCodecCompressionRatio` | 24 |  | — | `DirectMovieApiRecorderSetCompressionRat…`, `DirectMovieApiGStabilizerSetCompression…`, `DirectMovieApiTranscoderSetCompressionR…` |
| `8022472c` | `IfSetCodecBrcMode` | 24 |  | — | `DirectMovieApiRecorderSetBrcMode`, `DirectMovieApiGStabilizerSetBrcMode`, `DirectMovieApiTranscoderSetBrcMode` |
| `80224744` | `IfGetCodecBrcMode` | 20 |  | — | `GraphProc`, `GraphProc` |
| `80224758` | `IfSetCodecScales` | 112 |  | — | `DirectMovieApiRecorderSetBrcScales`, `DirectMovieApiGStabilizerSetBrcScales`, `DirectMovieApiTranscoderSetBrcScales` |
| `802247c8` | `IfSetCodecFlags` | 68 |  | — | `DirectMovieApiRecorderCapture`, `RecorderSetFlags`, `DirectMovieApiRecorderStabilizerEnable`, `DirectMovieApiRecorderSetOptimizationLe…`, `GStabilizerSetFlags` +4 |
| `8022480c` | `IfSetCodecOptimizationLevel` | 140 | Texts: `Codec doesn't exist!` | `Printf_B` | `DirectMovieApiPlayerSetFileName` |
| `80224898` | `IfSetCodecMeRange` | 64 |  | — | `DirectMovieApiRecorderSetMeRange`, `DirectMovieApiGStabilizerSetMeRange`, `DirectMovieApiTranscoderSetMeRange` |
| `802248d8` | `IfSetCodecId` | 24 |  | — | `DirectMovieApiRecorderCapture`, `DirectMovieApiRecorderSetCodec`, `DirectMovieApiGStabilizerCapture`, `DirectMovieApiGStabilizerSetCodec`, `DirectMovieApiAudioTranscoderSetCompres…` +4 |
| `802248f0` | `IfGetCodecId` | 20 |  | — | `DirectMovieApiRecorderRun`, `DirectMovieApiRecorderCapture`, `DirectMovieApiGStabilizerCapture`, `DirectMovieApiTranscoderCapture`, `DirectMovieApiPlayerSetFileName` |
| `80224904` | `IfSetCodecType` | 24 |  | — | `DirectMovieApiRecorderRun`, `DirectMovieApiCreateAudioTranscoderGraph`, `DirectMovieApiTapeRecorderCapture` |
| `8022491c` | `IfSetCodecHurryUp` | 24 |  | — | `DirectMovieApiPlayerSetMode` |
| `80224934` | `IfSetCodecChannels` | 24 |  | — | `DirectMovieApiRecorderRun`, `DirectMovieApiRecorderSetAudioChannels`, `DirectMovieApiAudioTranscoderCapture`, `DirectMovieApiPlayerSetFileName`, `DirectMovieApiTapeRecorderCapture` +1 |
| `8022494c` | `IfSetCodecSampleRate` | 24 |  | — | `DirectMovieApiRecorderRun`, `DirectMovieApiRecorderSetAudioRate`, `DirectMovieApiAudioTranscoderCapture`, `DirectMovieApiPlayerSetFileName`, `DirectMovieApiTapeRecorderCapture` +1 |
| `80224964` | `IfSetCodecAviRiffTagStrn` | 28 |  | — | `DirectMovieApiRecorderSetAviRiffTagStrn` |
| `80224980` | `IfSetCodecAviUserData` | 24 |  | — | `DirectMovieApiRecorderSetAviUserData` |
| `80224998` | `IfGetCodecBitRate` | 20 |  | — | `DirectMovieApiRecorderCapture`, `DirectMovieApiAudioTranscoderCapture`, `DirectMovieApiTapeRecorderCapture` |
| `802249ac` | `IfGetCodecFrameSize` | 20 |  | — | `DirectMovieApiRecorderCapture`, `DirectMovieApiAudioTranscoderCapture`, `DirectMovieApiTapeRecorderCapture` |
| `802249c0` | `IfGetCodecFrameBufferSize` | 36 |  | — | `DirectMovieApiPlayerPlay` |
| `802249e4` | `IfGetCodec` | 12 |  | — | `GraphProc`, `RecorderCaptureStop`, `GraphProc`, `DirectMovieApiGStabilizerSetInputFrameS…`, `GraphProc` +3 |
| `802249f0` | `IfGetCodecSampleRate` | 20 |  | — | `DirectMovieApiRecorderRun`, `DirectMovieApiRecorderCapture`, `DirectMovieApiAudioTranscoderCapture`, `DirectMovieApiTapeRecorderCapture` |
| `80224a04` | `IfAcCrop` | 32 |  | — | `DirectMovieApiGStabilizerSetZeroCoeff`, `DirectMovieApiTranscoderSetZeroCoeff` |
| `80224a24` | `IfVlcCodingSet` | 40 |  | — | `DirectMovieApiGStabilizerVlcCodingSet`, `DirectMovieApiTranscoderVlcCodingSet` |
| `80224a4c` | `IfBrcActiveToolLevel` | 24 |  | — | — |
| `80224a64` | `IfSetCodecBrcQscaleMax` | 28 |  | — | `DirectMovieApiRecorderSetBrcQscaleMax`, `DirectMovieApiTranscoderSetBrcQscaleMax` |
| `80224a80` | `IfSetCodecBrcQscaleMin` | 28 |  | — | `DirectMovieApiRecorderSetBrcQscaleMin`, `DirectMovieApiTranscoderSetBrcQscaleMin` |
| `80224a9c` | `IsNeedConvert` | 24 |  | — | `DecodeLastFrames`, `AudioDecAllocSampleBuffer`, `AudioDecDecodeFrame`, `AudioDecGetSampleDuration`, `AudioAllocCodecSampleBuffer` +2 |
| `80224ab4` | `IfSetMutexInVideoCompressor` | 8 |  | — | `DirectMovieApiCreateRecorderGraph` |
| `80224abc` | `IfYieldCodec` | 52 | Calls through a pointer | `AvGetCodecCloseFn` | `Filter` |
| `80224af0` | `IfRepossessCodec` | 104 | Calls through a pointer | `AvGetCodecFindEncoderFn`, `AvGetCodecOpenFn` | `Filter` |
| `80224b58` | `IfSetCodecHeader` | 24 |  | — | `DirectMovieApiRecorderSetAudioHeader` |
| `80224b70` | `IfCodecDisable` | 28 |  | — | `PlayerDisableDecoding` |
| `80224b8c` | `IfSetCodecErrorHandler` | 76 | Calls through a pointer | `AvGetCodecRegisterErrorCallbackFn` | `PlayerSetErrorHandler` |
| `80224bd8` | `IfSetCodecMpeg4SyntaxElements` | 24 |  | — | `DirectMovieApiRecorderSetMpeg4SyntaxEle…` |
| `80224bf0` | `GraphProc` | 72 |  | `GraphSendEvent` | via pointer: `DirectMovieApiCreateAudioPlayerGraph` |
| `80224c38` | `DirectMovieApiCreateAudioPlayerGraph` | 296 | Texts: `Audio`, `Reader`, `Splitter` +1. Data: `hGlobalPool` | `GraphCreate`, `CreateReaderSourceFilter`, `CreateSplitterFilter`, `CreateAudioDecompressorFilter`, `CreateAudioRendererFilter` +2 | via pointer: `DirectMovieRegisterApi` |
| `80224d60` | `DirectMovieApiAudioPlayerSetFileName` | 172 |  | `GraphFindFilterById`, `IfSetInputFile`, `IfGetStreamCodec`, `IfOpenCodec` | via pointer: `DirectMovieRegisterApi` |
| `80224e0c` | `DirectMovieApiAudioPlayerStop` | 64 |  | `FilterStop` | via pointer: `DirectMovieRegisterApi` |
| `80224e4c` | `DirectMovieApiAudioPlayerRun` | 64 |  | `FilterPause` | via pointer: `DirectMovieRegisterApi` |
| `80224e8c` | `DirectMovieApiAudioPlayerPlay` | 204 | Texts: `Play segment [0x%08x%08x,0x%08x%08x]` | `Printf_B`, `GraphFindFilterById`, `IfStartRead`, `FilterRun` | via pointer: `DirectMovieRegisterApi` |
| `80224f58` | `DirectMovieApiAudioPlayerGoToTime` | 128 | Texts: `Seek to 0x%08x%08x` | `Printf_B`, `GraphFindFilterById`, `IfSeek` | via pointer: `DirectMovieRegisterApi` |
| `80224fd8` | `FilterConnectSize` | 268 |  | `PinConnectSize` | `FilterConnect`, `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreatePlayerGraph` |
| `802250e4` | `FilterConnect` | 28 | Short; only call is to `FilterConnectSize` | `FilterConnectSize` | `DirectMovieApiCreateAudioPlayerGraph`, `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateFragmenterGraph`, `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateAudioTranscoderGraph` +4 |
| `80225100` | `FilterDisconnect` | 100 |  | `_tx_thread_wait_abort`, `PinDisconnect` | — |
| `80225164` | `FilterRun` | 212 |  | `_tx_mutex_get`, `_tx_thread_resume_api`, `_tx_mutex_put`, `PinActive` | `DirectMovieApiAudioPlayerPlay`, `GraphRun`, `DirectMovieApiFragmenterCapture`, `DirectMovieApiGStabilizerCapture`, `DirectMovieApiAudioTranscoderCapture` +6 |
| `80225238` | `FilterPause` | 216 |  | `_tx_mutex_get`, `_tx_event_flags_set`, `_tx_thread_resume_api`, `_tx_mutex_put`, `PinActive` | `DirectMovieApiAudioPlayerRun`, `GraphPause`, `GraphProc`, `ChannelInactive`, `DirectMovieApiPlayerPause` +6 |
| `80225310` | `FilterStop` | 152 |  | `_tx_mutex_get`, `PinInactive`, `_tx_thread_resume_api`, `_tx_event_flags_set`, `_tx_mutex_put` | `DirectMovieApiAudioPlayerStop`, `GraphStop`, `GraphProc`, `GraphProc`, `GraphProc` +3 |
| `802253a8` | `FilterSuspend` | 96 |  | `_tx_mutex_get`, `_tx_thread_suspend_api`, `_tx_mutex_put` | — |
| `80225408` | `FilterChangePriority` | 44 |  | `_tx_thread_priority_change` | `DirectMovieApiRecorderCapture`, `DirectMovieApiTapeRecorderCapture` |
| `80225434` | `FilterFindPinByName` | 188 |  | `strcmp` | — |
| `802254f0` | `FilterFindPinByIndex` | 80 |  | — | `GraphProc`, `ChannelActive`, `ChannelInactive`, `DirectMovieApiPlayerDump` |
| `80225540` | `FilterPostEvent` | 96 |  | `_tx_queue_send` | `PinPostEvent` |
| `802255a0` | `FilterSendEvent` | 96 |  | `GraphSendEvent` | `FilterIsActive`, `FilterDestroy`, `FilterCreate`, `FilterDeliverNewSegment`, `Filter` +19 |
| `80225600` | `FilterIsActive` | 280 |  | `_tx_mutex_get`, `_tx_event_flags_set`, `_tx_mutex_put`, `FilterSendEvent`, `_tx_thread_suspend_api` | `Filter`, `Filter`, `Filter`, `Filter`, `Filter` +25 |

## DirectMovie/Engine/Filter.c

2 functions, `80225718` to `802257fc`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80225718` | `FilterDestroy` | 228 |  | `FilterSendEvent`, `PinDestroy`, `_tx_thread_wait_abort`, `_tx_thread_resume_api`, `_tx_event_flags_get` +4 | `GraphDestroy` |
| `802257fc` | `FilterCreate` | 288 | Texts: `StateProtect`, `FilterEvents` | `PoolCallocEx`, `_tx_mutex_create`, `_tx_event_flags_create`, `OsThreadCreateEx`, `GraphJoinFilter` +1 | `CreateLrmeFilter`, `CreateBrcFilter`, `CreateTypeFilter`, `CreateSnapshotTakerFilter`, `CreateStabilizerFilter` +25 |

## Between DirectMovie/Engine/Filter.c and DirectMovie/Engine/MediaSample.c

24 functions, `8022591c` to `8022639c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8022591c` | `FilterGetPin` | 260 |  | `strcmp` | `Filter`, `Filter` |
| `80225a20` | `FilterDeliverNewSegment` | 252 |  | `PinDeliverNewSegment`, `FilterSendEvent` | `Filter`, `IfStartCapture`, `IfStartRead`, `IfReaderFlushOldMessages` |
| `80225b1c` | `FilterDeliverEndOfStream` | 104 |  | `PinEndOfStream` | `Filter`, `Filter`, `Filter`, `Filter`, `Filter` +21 |
| `80225b84` | `FilterDeliverFlushOfStream` | 104 |  | `PinFlushStream` | `GraphStop` |
| `80225bec` | `FilterGetId` | 20 |  | — | `GraphProc`, `GraphProc`, `GraphProc`, `GraphProc`, `GraphProc` +2 |
| `80225c00` | `FilterSetBufferControl` | 136 |  | `PinSetBufferControl` | `DirectMovieApiPlayerBufferingControl` |
| `80225c88` | `FilterGetType` | 20 |  | — | `GraphProc`, `DirectMovieApiPlayerBufferingControl` |
| `80225c9c` | `FilterGetState` | 124 |  | `_tx_mutex_get`, `_tx_mutex_put`, `_tx_event_flags_get` | `GraphStop`, `Statistics`, `StatisticsAwb`, `StatisticsAf`, `StatisticsAwb1` |
| `80225d18` | `FilterGetName` | 20 |  | — | — |
| `80225d2c` | `FilterGetPinCount` | 88 |  | — | `Filter`, `ChannelActive`, `ChannelInactive`, `DirectMovieApiPlayerDump` |
| `80225d84` | `FilterGetGraph` | 20 |  | — | `Filter` |
| `80225d98` | `FilterIsStopped` | 92 |  | `_tx_mutex_get`, `_tx_mutex_put` | — |
| `80225df4` | `FilterGetStreamTime` | 28 |  | — | `PlayerSeek`, `PlayerSetPlaybackState` |
| `80225e10` | `FilterSetPool` | 24 |  | — | `DirectMovieApiCreateAudioPlayerGraph`, `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreatePlayerGraph`, `DirectMovieApiPlayerPlay`, `DirectMovieApiCreateTapeRecorderGraph` |
| `80225e28` | `FilterIgnoreSegment` | 148 |  | `PinIgnoreSegment` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateLiveGraph` |
| `80225ebc` | `FilterControlStream` | 272 |  | `PinControlStream`, `PinIsIgnoreSegment` | `IfStartCapture`, `IfStopCapture` |
| `80225fcc` | `FilterNotifyAbort` | 40 | Short; only call is to `_tx_event_flags_set` | `_tx_event_flags_set` | `Filter`, `Filter`, `Filter`, `Filter`, `Filter` +23 |
| `80225ff4` | `FilterForceStop` | 8 |  | — | `Filter` |
| `80225ffc` | `Filter` | 348 | Calls through a pointer | `MediaSampleInit`, `FilterIsActive`, `PinReceive`, `PinDeliver`, `_tx_event_flags_set` +1 | via pointer: `CreateTypeFilter` |
| `80226158` | `CreateTypeFilter` | 164 | Texts: `Out` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateGStabilizerGraph` |
| `802261fc` | `IfCaptureNextFrame` | 20 |  | — | `DirectMovieApiRecorderCaptureNextFrame` |
| `80226210` | `Filter` | 240 |  | `memset`, `FilterIsActive`, `PinReceive`, `MediaSampleFreeData`, `FilterNotifyAbort` +2 | via pointer: `CreateSnapshotTakerFilter` |
| `80226300` | `CreateSnapshotTakerFilter` | 156 | Texts: `Out` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph` |
| `8022639c` | `MediaSampleInit` | 36 | Short; only call is to `memset` | `memset` | `Filter`, `Filter`, `Filter`, `Filter`, `DecodeLastFrames` +9 |

## DirectMovie/Engine/MediaSample.c

2 functions, `802263c0` to `80226504`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802263c0` | `MediaSampleClone` | 324 |  | `PoolGetEx` | `Filter`, `Filter`, `Filter`, `Filter`, `Filter` +2 |
| `80226504` | `MediaSampleFreeData` | 248 |  | `PoolFreeEx` | `Filter`, `Filter`, `Filter`, `Filter`, `Filter` +22 |

## Between DirectMovie/Engine/MediaSample.c and DirectMovie/Engine/Graph.c

19 functions, `802265fc` to `80226a64`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802265fc` | `MediaSampleSetFlag` | 32 |  | — | — |
| `8022661c` | `MediaSampleSetType` | 24 |  | — | — |
| `80226634` | `MediaSampleSetLength` | 24 |  | — | — |
| `8022664c` | `MediaSampleSetTime` | 28 |  | — | — |
| `80226668` | `MediaSampleSetDuration` | 24 |  | — | — |
| `80226680` | `MediaSampleSetSegment` | 24 |  | — | — |
| `80226698` | `MediaSampleGetType` | 20 |  | — | `Filter` |
| `802266ac` | `MediaSampleGetFlag` | 20 |  | — | — |
| `802266c0` | `MediaSampleGetSegment` | 20 |  | — | — |
| `802266d4` | `MediaSampleGetTime` | 28 |  | — | — |
| `802266f0` | `MediaSampleGetDuration` | 20 |  | — | — |
| `80226704` | `MediaSampleIsPreroll` | 28 |  | — | `PinReceive`, `PinSynchronize` |
| `80226720` | `MediaSampleIsEndOfStream` | 24 |  | — | — |
| `80226738` | `MediaSampleIsKey` | 24 |  | — | `Filter` |
| `80226750` | `MediaSampleDump` | 108 | Texts: `Sample :`, `Type         : %d`, `Segment      : %d` +2 | `Printf_B` | — |
| `802267bc` | `PinDump` | 224 | Texts: `Pin : %s`, `Filter    : %s`, `Graph     : %s` +2 | `Printf_B` | `DirectMovieApiPlayerDump` |
| `8022689c` | `FilterDump` | 448 | Texts: `FILTER_STATE_UNKNOWN`, `FILTER_STATE_SUSPENDED`, `Filter : %s` +6 | `Printf_B` | `DirectMovieApiPlayerDump` |
| `80226a5c` | `GraphDump` | 8 | Empty: does nothing | — | — |
| `80226a64` | `GraphDumpEvent` | 296 | Texts: `EC_UNKNOWN`, `%-20s (%3d): %d %s %d %d`, `%-20s (%3d): %s %d %d` +11 | `Printf_B` | `GraphProc`, `GraphProc` |

## DirectMovie/Engine/Graph.c

6 functions, `80226b8c` to `80226d70`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80226b8c` | `GraphCreate` | 240 | Texts: `Message` | `PoolCallocEx`, `PoolAllocEx`, `_tx_queue_create`, `OsThreadCreateEx` | `DirectMovieApiCreateAudioPlayerGraph`, `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateFragmenterGraph`, `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateAudioTranscoderGraph` +4 |
| `80226c7c` | `GraphJoinFilter` | 72 |  | — | `FilterCreate` |
| `80226cc4` | `GraphRemoveFilter` | 8 | Always returns 1 | — | `FilterDestroy`, `DecompressorPrivateFilterDestroy` |
| `80226ccc` | `GraphFindFilterByName` | 108 |  | `strcmp` | `Filter` |
| `80226d38` | `GraphFindFilterById` | 56 |  | — | `DirectMovieApiAudioPlayerSetFileName`, `DirectMovieApiAudioPlayerPlay`, `DirectMovieApiAudioPlayerGoToTime`, `GraphProc`, `RecorderCaptureStop` +142 |
| `80226d70` | `GraphDestroy` | 184 | Calls through a pointer | `FilterDestroy`, `_tx_thread_terminate`, `_tx_queue_delete`, `PoolFreeEx` | `DirectMovieApiGraphDestroy`, `DirectMovieApiRecorderDestroy`, `DirectMovieApiFragmenterDestroy`, `DirectMovieApiAudioTranscoderDestroy`, `DirectMovieApiPlayerDestroy` +1 |

## Between DirectMovie/Engine/Graph.c and DirectMovie/Filters/Transform/StabilizerFilter.c

15 functions, `80226e28` to `80227140`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80226e28` | `DirectMovieApiGraphDestroy` | 28 | Short; only call is to `GraphDestroy` | `GraphDestroy` | via pointer: `DirectMovieRegisterApi` |
| `80226e44` | `GraphRun` | 88 |  | `_tx_counter_get`, `FilterRun` | `DirectMovieApiGraphRun`, `DirectMovieApiRecorderRun`, `DirectMovieApiAudioTranscoderRun`, `DirectMovieApiTapeRecorderRun` |
| `80226e9c` | `DirectMovieApiGraphRun` | 28 | Short; only call is to `GraphRun` | `GraphRun` | via pointer: `DirectMovieRegisterApi` |
| `80226eb8` | `GraphPause` | 112 |  | `FilterPause` | `GraphProc`, `DirectMovieApiPlayerPause` |
| `80226f28` | `GraphStop` | 152 |  | `FilterStop`, `FilterGetState`, `FilterDeliverFlushOfStream` | `DirectMovieApiGraphStop`, `DirectMovieApiRecorderStop`, `DirectMovieApiFragmenterStop`, `DirectMovieApiPlayerStop` |
| `80226fc0` | `DirectMovieApiGraphStop` | 28 | Short; only call is to `GraphStop` | `GraphStop` | via pointer: `DirectMovieRegisterApi` |
| `80226fdc` | `GraphGetEvent` | 56 |  | `_tx_queue_receive` | `GraphManager` |
| `80227014` | `GraphManager` | 112 | Calls through a pointer | `GraphGetEvent` | via pointer: `GraphCreate` |
| `80227084` | `GraphDefaultProc` | 12 | Calls through a pointer | — | `DirectMovieApiGraphDefaultProc` |
| `80227090` | `DirectMovieApiGraphDefaultProc` | 8 | Short; only call is to `GraphDefaultProc` | `GraphDefaultProc` | via pointer: `DirectMovieRegisterApi` |
| `80227098` | `GraphSendEvent` | 96 | Calls through a pointer | — | `GraphProc`, `FilterSendEvent`, `GraphProc`, `DirectMovieApiRecorderCapturePause`, `DirectMovieApiRecorderCaptureResume` +12 |
| `802270f8` | `GraphGetName` | 20 |  | — | — |
| `8022710c` | `GraphSubclass` | 24 |  | — | `DirectMovieApiGraphSublass`, `DirectMovieApiRecorderSubclass`, `DirectMovieApiPlayerSubclass` |
| `80227124` | `DirectMovieApiGraphSublass` | 28 | Short; only call is to `GraphSubclass` | `GraphSubclass` | via pointer: `DirectMovieRegisterApi` |
| `80227140` | `GraphGetUserData` | 12 |  | — | `GraphProc`, `RecorderCaptureStop`, `DirectMovieApiRecorderStop`, `DirectMovieApiRecorderDestroy`, `DirectMovieApiRecorderRun` +17 |

## DirectMovie/Filters/Transform/StabilizerFilter.c

1 function, `8022714c` to `8022714c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8022714c` | `Filter` | 1524 | Texts: `[STAB] - start`, `[STAB] - end`, `StabContext alloc failed` | `memset`, `StabilizerContextCreate`, `MediaSampleInit`, `FilterIsActive`, `PinReceive` +16 | via pointer: `CreateStabilizerFilter` |

## Between DirectMovie/Filters/Transform/StabilizerFilter.c and DirectMovie/Engine/DirectMovieApiDef.c

8 functions, `80227740` to `80227970`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80227740` | `CreateStabilizerFilter` | 156 | Texts: `Out` | `FilterCreate`, `PinCreate`, `StabilizerDefault` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateGStabilizerGraph` |
| `802277dc` | `IfStabilizerEnable` | 28 |  | — | `DirectMovieApiRecorderStabilizerEnable`, `DirectMovieApiGStabilizerStabilizerEnab…`, `DirectMovieApiTranscoderStabilizerEnable` |
| `802277f8` | `IfSetWindowSize` | 44 |  | — | — |
| `80227824` | `IfSetWindowMargin` | 156 |  | `SensorGetCaps` | `GraphProc` |
| `802278c0` | `IfAdjustWindowOrigin` | 76 |  | `MotionLimit` | — |
| `8022790c` | `IfSetStabilzeState` | 28 |  | — | `DirectMovieApiRecorderStabilizerEnable`, `DirectMovieApiRecorderStabilizerSuspend`, `DirectMovieApiRecorderStabilizerResume`, `DirectMovieApiGStabilizerStabilizerEnab…` |
| `80227928` | `IfSetStabilzerFlags` | 72 |  | — | `DirectMovieApiRecorderRun` |
| `80227970` | `IfSetStabilizerTrackingStrength` | 28 |  | — | `DirectMovieApiRecorderSetStabilizerTrac…` |

## DirectMovie/Engine/DirectMovieApiDef.c

184 functions, `8022798c` to `8022e07c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8022798c` | `DirectMovieGetGraphDestroy` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGraphDestroy`, `function not initialized %d`. Data: `gpDirectMovieApiGraphDestroy`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorGStabilizerCapture`, `MonitorGStabilizerKill`, `AudioPlayerThr`, `MonitorTranscoderCapture`, `MonitorTranscoderKill` +2 |
| `80227a1c` | `DirectMovieGetGraphRun` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGraphRun`, `function not initialized %d`. Data: `gpDirectMovieApiGraphRun`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorGStabilizerCapture`, `MonitorTranscoderCapture`, `MonitorAudioTranscoderCapture`, `ApsEditMovieCmdFragment`, `StillCaptureImageTuneMovie` |
| `80227aac` | `DirectMovieGetGraphStop` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGraphStop`, `function not initialized %d`. Data: `gpDirectMovieApiGraphStop`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorGStabilizerCapture`, `MonitorGStabilizerKill`, `MonitorTranscoderCapture`, `MonitorTranscoderKill`, `StillCaptureImageTuneMovie` |
| `80227b3c` | `DirectMovieGetGraphDefaultProc` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGraphDefaultProc`, `function not initialized %d`. Data: `gpDirectMovieApiGraphDefaultProc`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `GStabilizerProc`, `AudioPlayerProc`, `TapeProc`, `TranscoderProc`, `AudioTranscoderProc` +4 |
| `80227bcc` | `DirectMovieGetGraphSubclass` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGraphSubclass`, `function not initialized %d`. Data: `gpDirectMovieApiGraphSubclass`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorGStabilizerCapture`, `AudioPlayerThr`, `MonitorTapeRecorder`, `MonitorTranscoderCapture`, `MonitorAudioTranscoderCapture` +2 |
| `80227c5c` | `DirectMovieGetCreateAudioGraphApi` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetCreateAudioGraphApi`, `function not initialized %d`. Data: `gpDirectMovieApiCreateAudioGraph`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `AudioPlayerThr` |
| `80227cec` | `DirectMovieGetAudioPlayerSetFileName` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetAudioPlayerSetFileName`, `function not initialized %d`. Data: `gpDirectMovieApiAudioPlayerSetFileName`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `AudioPlayerThr` |
| `80227d7c` | `DirectMovieGetAudioPlayerRun` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetAudioPlayerRun`, `function not initialized %d`. Data: `gpDirectMovieApiAudioPlayerRun`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `AudioPlayerThr` |
| `80227e0c` | `DirectMovieGetAudioPlayerStop` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetAudioPlayerStop`, `function not initialized %d`. Data: `gpDirectMovieApiAudioPlayerStop`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorAudioStop` |
| `80227e9c` | `DirectMovieGetAudioPlayerPlay` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetAudioPlayerPlay`, `function not initialized %d`. Data: `gpDirectMovieApiAudioPlayerPlay`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `AudioPlayerThr` |
| `80227f2c` | `DirectMovieGetAudioPlayerGoToTime` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetAudioPlayerGoToTime`, `function not initialized %d`. Data: `gpDirectMovieApiAudioPlayerGoToTime`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `80227fbc` | `DirectMovieGetCreateAudioTranscoderGraph` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetCreateAudioTranscoderGraph`, `function not initialized %d`. Data: `gpDirectMovieApiCreateAudioTranscoderGraph`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorAudioTranscoderCapture` |
| `8022804c` | `DirectMovieGetAudioTranscoderRun` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetAudioTranscoderRun`, `function not initialized %d`. Data: `gpDirectMovieApiAudioTranscoderRun`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `802280dc` | `DirectMovieGetAudioTranscoderDestroy` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetAudioTranscoderDestroy`, `function not initialized %d`. Data: `gpDirectMovieApiAudioTranscoderDestroy`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022816c` | `DirectMovieGetAudioTranscoderCapture` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetAudioTranscoderCapture`, `function not initialized %d`. Data: `gpDirectMovieApiAudioTranscoderCapture`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorAudioTranscoderCapture` |
| `802281fc` | `DirectMovieGetAudioTranscoderSetFileName` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetAudioTranscoderSetFileName`, `function not initialized %d`. Data: `gpDirectMovieApiAudioTranscoderSetFileName`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorAudioTranscoderCapture` |
| `8022828c` | `DirectMovieGetAudioTranscoderSetCompressorCodec` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetAudioTranscoderSetCompressorCodec`, `function not initialized %d`. Data: `gpDirectMovieApiAudioTranscoderSetCompressorCodec`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorAudioTranscoderCapture` |
| `8022831c` | `DirectMovieGetAudioTranscoderSetCompressorBitRate` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetAudioTranscoderSetCompressorBitRat…`, `function not initialized %d`. Data: `gpDirectMovieApiAudioTranscoderSetCompressorBitRate`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorAudioTranscoderCapture` |
| `802283ac` | `DirectMovieGetAudioTranscoderSetWriterBitRateControl` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetAudioTranscoderSetWriterBitRateCon…`, `function not initialized %d`. Data: `gpDirectMovieApiAudioTranscoderSetWriterBitRateControl`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorAudioTranscoderCapture` |
| `8022843c` | `DirectMovieGetCreateFragmenterGraph` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetCreateFragmenterGraph`, `function not initialized %d`. Data: `gpDirectMovieApiCreateFragmenterGraph`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsEditMovieCmdFragment` |
| `802284cc` | `DirectMovieGetFragmenterCapture` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetFragmenterCapture`, `function not initialized %d`. Data: `gpDirectMovieApiFragmenterCapture`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsEditMovieCmdFragment` |
| `8022855c` | `DirectMovieGetFragmenterSetFileName` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetFragmenterSetFileName`, `function not initialized %d`. Data: `gpDirectMovieApiFragmenterSetFileName`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsEditMovieCmdFragment` |
| `802285ec` | `DirectMovieGetFragmenterStop` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetFragmenterStop`, `function not initialized %d`. Data: `gpDirectMovieApiFragmenterStop`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsEditMovieFragmenterMain`, `ApsEditMovieCmdFragment` |
| `8022867c` | `DirectMovieGetFragmenterDestroy` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetFragmenterDestroy`, `function not initialized %d`. Data: `gpDirectMovieApiFragmenterDestroy`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsEditMovieFragmenterMain`, `ApsEditMovieCmdFragment` |
| `8022870c` | `DirectMovieGetFragmenterSetFreeSpace` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetFragmenterSetFreeSpace`, `function not initialized %d`. Data: `gpDirectMovieApiFragmenterSetFreeSpace`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsEditMovieCmdFragment` |
| `8022879c` | `DirectMovieGetFragmenterSetMaxFileSize` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetFragmenterSetMaxFileSize`, `function not initialized %d`. Data: `gpDirectMovieApiFragmenterSetMaxFileSize`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsEditMovieCmdFragment` |
| `8022882c` | `DirectMovieGetFragmenterForceStop` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetFragmenterForceStop`, `function not initialized %d`. Data: `gpDirectMovieApiFragmenterForceStop`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsEditMovie` |
| `802288bc` | `DirectMovieGetCreateLiveGraph` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetCreateLiveGraph`, `function not initialized %d`. Data: `gpDirectMovieApiCreateLiveGraph`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022894c` | `DirectMovieGetCreatePlayerGraph` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetCreatePlayerGraph`, `function not initialized %d`. Data: `gpDirectMovieApiCreatePlayerGraph`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `802289dc` | `DirectMovieGetPlayerRun` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerRun`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerRun`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `80228a6c` | `DirectMovieGetPlayerPause` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerPause`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerPause`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `80228afc` | `DirectMovieGetPlayerStop` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerStop`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerStop`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4AbortRoutine` |
| `80228b8c` | `DirectMovieGetPlayerDestroy` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerDestroy`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerDestroy`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4End`, `BrowseMpeg4AbortThread` |
| `80228c1c` | `DirectMovieGetPlayerSetFileName` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerSetFileName`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerSetFileName`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `80228cac` | `DirectMovieGetPlayerPlay` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerPlay`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerPlay`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `80228d3c` | `DirectMovieGetPlayerGotoTime` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerGotoTime`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerGotoTime`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `80228dcc` | `DirectMovieGetPlayerBufferingControl` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerBufferingControl`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerBufferingControl`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `80228e5c` | `DirectMovieGetPlayerStep` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerStep`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerStep`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `80228eec` | `DirectMovieGetPlayerSetMode` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerSetMode`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerSetMode`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `80228f7c` | `DirectMovieGetPlayerSetFFRate` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerSetFFRate`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerSetFFRate`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `8022900c` | `DirectMovieGetPlayerSetSyncTreshold` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerSetSyncTreshold`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerSetSyncThreshold`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `8022909c` | `DirectMovieGetPlayerSetRate` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerSetRate`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerSetRate`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `8022912c` | `DirectMovieGetPlayerSubclass` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerSubclass`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerSubclass`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `802291bc` | `DirectMovieGetPlayerSetScale` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerSetScale`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerSetScale`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `8022924c` | `DirectMovieGetPlayerZoom` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerZoom`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerZoom`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Zoom` |
| `802292dc` | `DirectMovieGetPlayerSetDisplayWindow` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerSetDisplayWindow`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerSetDisplayWindow`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main`, `BrowseMpeg4SetDisplayWindow` |
| `8022936c` | `DirectMovieGetPlayerDump` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerDump`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerDump`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Debug` |
| `802293fc` | `DirectMovieGetPlayerGetFramesNumber` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerGetFramesNumber`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerGetFramesNumber`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4GetVideoFramesNumber` |
| `8022948c` | `DirectMovieGetPlayerSetHistorySize` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerSetHistorySize`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerSetHistorySize`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `8022951c` | `DirectMovieGetPlayerGetCurrentFrame` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerGetCurrentFrame`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerGetCurrentFrame`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4GetCurrentFrameNumber` |
| `802295ac` | `DirectMovieGetPlayerGetMovieHandle` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerGetMovieHandle`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerGetMovieHandle`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4GetMovieHandle` |
| `8022963c` | `DirectMovieGetPlayerSetPlaybackMode` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerSetPlaybackMode`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerSetPlaybackMode`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `802296cc` | `DirectMovieGetPlayerGetFrameDimensions` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerGetFrameDimensions`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerGetFrameDimensions`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `8022975c` | `DirectMovieGetPlayerSetOptimizationLevel` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerSetOptimizationLevel`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerSetOptimizationLevel`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `802297ec` | `DirectMovieGetPlayerSetRewSendPlayComplete` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerSetRewSendPlayComplete`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerSetRewSendPlayComplete`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `8022987c` | `DirectMovieGetPlayerSetIpbSendFlag` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetPlayerSetIpbSendFlag`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerSetIpbSendFlag`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `8022990c` | `DirectMoviePlayerSetAutoSeek` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMoviePlayerSetAutoSeek`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerSetAutoSeek`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `8022999c` | `DirectMoviePlayerSetStartFromEnd` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMoviePlayerSetStartFromEnd`, `function not initialized %d`. Data: `gpDirectMovieApiPlayerSetStartFromEnd`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4Main` |
| `80229a2c` | `DirectMovieGetCreateRecorderGraph` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetCreateRecorderGraph`, `function not initialized %d`. Data: `gpDirectMovieApiCreateRecorderGraph`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `80229abc` | `DirectMovieGetRecorderStop` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderStop`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderStop`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `80229b4c` | `DirectMovieGetRecorderRun` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderRun`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderRun`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `80229bdc` | `DirectMovieGetRecorderDestroy` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderDestroy`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderDestroy`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4End`, `StillMpeg4Main` |
| `80229c6c` | `DirectMovieGetRecorderCapture` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderCapture`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderCapture`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `80229cfc` | `DirectMovieGetRecorderCaptureStop` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderCaptureStop`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderCaptureStop`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `80229d8c` | `DirectMovieGetRecorderCaptureNextFrame` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderCaptureNextFrame`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderCaptureNextFrame`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4CaptureSnapshot` |
| `80229e1c` | `DirectMovieGetRecorderBurstEnable` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderBurstEnable`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderBurstEnable`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `80229eac` | `DirectMovieGetRecorderSetFrameSize` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetFrameSize`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetFrameSize`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `80229f3c` | `DirectMovieGetRecorderSetCaptureRate` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetCaptureRate`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetCaptureRate`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `80229fcc` | `DirectMovieGetRecorderSetDisplayWindow` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetDisplayWindow`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetDisplayWindow`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4SetDisplayWindow`, `StillMpeg4Main` |
| `8022a05c` | `DirectMovieGetRecorderSetBrcScales` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetBrcScales`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetBrcScales`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022a0ec` | `DirectMovieGetRecorderSetAudioBitRate` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetAudioBitRate`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetAudioBitRate`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022a17c` | `DirectMovieGetRecorderSetCompressionRatio` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetCompressionRatio`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetCompressionRatio`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022a20c` | `DirectMovieGetRecorderSetBrcMode` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetBrcMode`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetBrcMode`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022a29c` | `DirectMovieGetRecorderSetMaxBFrames` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetMaxBFrames`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetMaxBFrames`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022a32c` | `DirectMovieGetRecorderSetGopSize` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetGopSize`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetGopSize`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022a3bc` | `DirectMovieGetRecorderSetHrdIgnoreOverflow` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetHrdIgnoreOverflow`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetHrdIgnoreOverflow`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022a44c` | `DirectMovieGetRecorderSetHrdEnable` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetHrdEnable`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetHrdEnable`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022a4dc` | `DirectMovieGetRecorderSetHrdInputRate` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetHrdInputRate`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetHrdInputRate`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022a56c` | `DirectMovieGetRecorderSetHrdBufferSize` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetHrdBufferSize`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetHrdBufferSize`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022a5fc` | `DirectMovieGetRecorderSetFlags` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetFlags`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetFlags`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022a68c` | `DirectMovieGetRecorderSetMeRange` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetMeRange`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetMeRange`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022a71c` | `DirectMovieGetRecorderSetAudioChannels` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetAudioChannels`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetAudioChannels`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022a7ac` | `DirectMovieGetRecorderSetAudioRate` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetAudioRate`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetAudioRate`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022a83c` | `DirectMovieGetRecorderSubclass` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSubclass`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSubclass`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022a8cc` | `DirectMovieGetRecorderSetFreeSpace` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetFreeSpace`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetFreeSpace`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022a95c` | `DirectMovieGetRecorderSetMaxFileSize` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetMaxFileSize`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetMaxFileSize`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022a9ec` | `DirectMovieGetRecorderSetBrcWindowSize` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetBrcWindowSize`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetBrcWindowSize`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022aa7c` | `DirectMovieGetRecorderSetWindowMargin` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetWindowMargin`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetWindowMargin`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4AddStabMargins`, `StillMpeg4Main` |
| `8022ab0c` | `DirectMovieGetRecorderStabilizerEnable` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderStabilizerEnable`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderStabilizerEnable`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4SetParam`, `StillMpeg4Main` |
| `8022ab9c` | `DirectMovieGetRecorderSetUserPath` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetUserPath`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetUserPath`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022ac2c` | `DirectMovieGetRecorderCapturePause` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderCapturePause`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderCapturePause`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022acbc` | `DirectMovieGetRecorderCaptureResume` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderCaptureResume`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderCaptureResume`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022ad4c` | `DirectMovieGetRecorderGetWindowMargin` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderGetWindowMargin`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderGetWindowMargin`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4RemoveStabMargins` |
| `8022addc` | `DirectMovieGetRecorderSetCodec` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetCodec`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetCodec`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022ae6c` | `DirectMovieGetRecorderSetSourceMaxSize` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetSourceMaxSize`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetSourceMaxSize`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022aefc` | `DirectMovieGetRecorderGetTotalFramesNumber` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderGetTotalFramesNumber`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderGetTotalFramesNumber`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022af8c` | `DirectMovieGetRecorderStabilizerSuspend` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderStabilizerSuspend`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderStabilizerSuspend`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4SetParam` |
| `8022b01c` | `DirectMovieGetRecorderStabilizerResume` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderStabilizerResume`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderStabilizerResume`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4SetParam` |
| `8022b0ac` | `DirectMovieGetRecorderSetStabilizerQuality` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetStabilizerQuality`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetStabilizerQuality`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022b13c` | `DirectMovieGetRecorderSetBrcAlgorithm` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetBrcAlgorithm`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetBrcAlgorithm`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022b1cc` | `DirectMovieGetRecorderAllowDuplicateFrame` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderAllowDuplicateFrame`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderAllowDuplicateFrame`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022b25c` | `DirectMovieGetRecorderAllowInsert` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderAllowInsert`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderAllowInsert`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022b2ec` | `DirectMovieGetRecorderSetFFCaptureRate` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetFFCaptureRate`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetFFCaptureRate`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022b37c` | `DirectMovieGetRecorderSetDisableRateFilter` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetDisableRateFilter`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetDisableRateFilter`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022b40c` | `DirectMovieGetRecorderEnableDateStamp` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderEnableDateStamp`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderEnableDateStamp`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022b49c` | `DirectMovieGetRecorderSetBrcQscaleMax` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetBrcQscaleMax`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetBrcQscaleMax`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022b52c` | `DirectMovieGetRecorderSetBrcQscaleMin` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetBrcQscaleMin`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetBrcQscaleMin`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022b5bc` | `DirectMovieGetRecorderSetReportRecordTime` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetReportRecordTime`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetReportRecordTime`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022b64c` | `DirectMovieGetRecorderEnableIBIorPBISequence` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderEnableIBIorPBISequence`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderEnableIBIorPBISequence`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022b6dc` | `DirectMovieGetRecorderSetStabilizerTrackingStrength` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetStabilizerTrackingStren…`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetStabilizerTrackingStrength`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022b76c` | `DirectMovieGetRecorderSetAudioHeader` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetAudioHeader`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetAudioHeader`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022b7fc` | `DirectMovieGetRecorderSetOptimizationLevel` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetOptimizationLevel`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetOptimizationLevel`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022b88c` | `DirectMovieGetRecorderSetSnapshotParams` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetSnapshotParams`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetSnapshotParams`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022b91c` | `DirectMovieGetRecorderGetYuvDramSize` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderGetYuvDramSize`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderGetYuvDramSize`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022b9ac` | `DirectMovieGetRecorderSetAviRiffTagStrn` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetAviRiffTagStrn`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetAviRiffTagStrn`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022ba3c` | `DirectMovieGetRecorderSetAviUserData` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetAviUserData`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetAviUserData`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022bacc` | `DirectMovieGetRecorderSetMpeg4SyntaxElements` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetMpeg4SyntaxElements`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetMpeg4SyntaxElements`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022bb5c` | `DirectMovieGetRecorderSetUserAtom` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetRecorderSetUserAtom`, `function not initialized %d`. Data: `gpDirectMovieApiRecorderSetUserAtom`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4Main` |
| `8022bbec` | `DirectMovieGetCreateTapeRecorderGraph` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetCreateTapeRecorderGraph`, `function not initialized %d`. Data: `gpDirectMovieApiCreateTapeRecorderGraph`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorTapeRecorder` |
| `8022bc7c` | `DirectMovieGetTapeRecorderRun` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTapeRecorderRun`, `function not initialized %d`. Data: `gpDirectMovieApiTapeRecorderRun`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorTapeRecorder` |
| `8022bd0c` | `DirectMovieGetTapeRecorderDestroy` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTapeRecorderDestroy`, `function not initialized %d`. Data: `gpDirectMovieApiTapeRecorderDestroy`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorTapeRecorder` |
| `8022bd9c` | `DirectMovieGetTapeRecorderCapture` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTapeRecorderCapture`, `function not initialized %d`. Data: `gpDirectMovieApiTapeRecorderCapture`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorTapeRecorder` |
| `8022be2c` | `DirectMovieGetTapeRecorderCaptureStop` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTapeRecorderCaptureStop`, `function not initialized %d`. Data: `gpDirectMovieApiTapeRecorderCaptureStop`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022bebc` | `DirectMovieGetTapeRecorderSetAudioChannels` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTapeRecorderSetAudioChannels`, `function not initialized %d`. Data: `gpDirectMovieApiTapeRecorderSetAudioChannels`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022bf4c` | `DirectMovieGetTapeRecorderSetAudioRate` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTapeRecorderSetAudioRate`, `function not initialized %d`. Data: `gpDirectMovieApiTapeRecorderSetAudioRate`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022bfdc` | `DirectMovieGetTapeRecorderSubclass` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTapeRecorderSubclass`, `function not initialized %d`. Data: `gpDirectMovieApiTapeRecorderSubclass`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022c06c` | `DirectMovieGetTranscoderSetHrdIgnoreOverflow` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetHrdIgnoreOverflow`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetHrdIgnoreOverflow`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillCaptureImageTuneMovie` |
| `8022c0fc` | `DirectMovieGetTranscoderSetHrdEnable` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetHrdEnable`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetHrdEnable`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillCaptureImageTuneMovie` |
| `8022c18c` | `DirectMovieGetTranscoderSetHrdInputRate` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetHrdInputRate`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetHrdInputRate`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillCaptureImageTuneMovie` |
| `8022c21c` | `DirectMovieGetTranscoderSetHrdBufferSize` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetHrdBufferSize`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetHrdBufferSize`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillCaptureImageTuneMovie` |
| `8022c2ac` | `DirectMovieGetCreateTranscoderGraph` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetCreateTranscoderGraph`, `function not initialized %d`. Data: `gpDirectMovieApiCreateTranscoderGraph`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorTranscoderCapture`, `StillCaptureImageTuneMovie` |
| `8022c33c` | `DirectMovieGetTranscoderCapture` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderCapture`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderCapture`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorTranscoderCapture`, `StillCaptureImageTuneMovie` |
| `8022c3cc` | `DirectMovieGetTranscoderSetBrcScales` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetBrcScales`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetBrcScales`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorTranscoderCapture`, `StillCaptureImageTuneMovie` |
| `8022c45c` | `DirectMovieGetTranscoderSetBrcMode` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetBrcMode`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetBrcMode`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorTranscoderCapture`, `StillCaptureImageTuneMovie` |
| `8022c4ec` | `DirectMovieGetTranscoderSetMaxBFrames` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetMaxBFrames`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetMaxBFrames`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorTranscoderCapture`, `StillCaptureImageTuneMovie` |
| `8022c57c` | `DirectMovieGetTranscoderSetGopSize` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetGopSize`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetGopSize`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorTranscoderCapture`, `StillCaptureImageTuneMovie` |
| `8022c60c` | `DirectMovieGetTranscoderSetFileName` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetFileName`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetFileName`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorTranscoderCapture`, `StillCaptureImageTuneMovie` |
| `8022c69c` | `DirectMovieGetTranscoderSetFlags` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetFlags`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetFlags`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorTranscoderCapture`, `StillCaptureImageTuneMovie` |
| `8022c72c` | `DirectMovieGetTranscoderSetMeRange` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetMeRange`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetMeRange`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorTranscoderCapture`, `StillCaptureImageTuneMovie` |
| `8022c7bc` | `DirectMovieGetTranscoderSetCompressionRatio` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetCompressionRatio`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetCompressionRatio`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorTranscoderCapture`, `StillCaptureImageTuneMovie` |
| `8022c84c` | `DirectMovieGetTranscoderSetBrcWindowSize` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetBrcWindowSize`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetBrcWindowSize`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorTranscoderCapture` |
| `8022c8dc` | `DirectMovieGetTranscoderSetMepCode` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetMepCode`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetMepCode`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022c96c` | `DirectMovieGetTranscoderSetConversionRate` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetConversionRate`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetConversionRate`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorTranscoderCapture` |
| `8022c9fc` | `DirectMovieGetTranscoderStabilizerEnable` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderStabilizerEnable`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderStabilizerEnable`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022ca8c` | `DirectMovieGetTranscoderSetFrameSize` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetFrameSize`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetFrameSize`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillCaptureImageTuneMovie` |
| `8022cb1c` | `DirectMovieGetTranscoderSetWindowMargin` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetWindowMargin`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetWindowMargin`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022cbac` | `DirectMovieGetTranscoderApplyLpf` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderApplyLpf`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderApplyLpf`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022cc3c` | `DirectMovieGetTranscoderSetMode` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetMode`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetMode`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorTranscoderCapture` |
| `8022cccc` | `DirectMovieGetTranscoderSetBrcLevel` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetBrcLevel`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetBrcLevel`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorTranscoderCapture` |
| `8022cd5c` | `DirectMovieGetTranscoderSetCodec` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetCodec`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetCodec`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorTranscoderCapture`, `StillCaptureImageTuneMovie` |
| `8022cdec` | `DirectMovieGetTranscoderVlcCodingSet` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderVlcCodingSet`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderVlcCodingSet`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorTranscoderCapture` |
| `8022ce7c` | `DirectMovieGetTranscoderSetZeroCoeff` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetZeroCoeff`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetZeroCoeff`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022cf0c` | `DirectMovieGetTranscoderSetFrameRate` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetFrameRate`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetFrameRate`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillCaptureImageTuneMovie` |
| `8022cf9c` | `DirectMovieGetTranscoderSetInputFrameSize` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetInputFrameSize`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetInputFrameSize`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillCaptureImageTuneMovie` |
| `8022d02c` | `DirectMovieGetTranscoderSetUserPath` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetUserPath`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetUserPath`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022d0bc` | `DirectMovieGetTranscoderSetBrcQscaleMax` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetBrcQscaleMax`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetBrcQscaleMax`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillCaptureImageTuneMovie` |
| `8022d14c` | `DirectMovieGetTranscoderSetBrcQscaleMin` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderSetBrcQscaleMin`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderSetBrcQscaleMin`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillCaptureImageTuneMovie` |
| `8022d1dc` | `DirectMovieGetTranscoderEnableIBIorPBISequence` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderEnableIBIorPBISequence`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderEnableIBIorPBISequence`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillCaptureImageTuneMovie` |
| `8022d26c` | `DirectMovieGetTranscoderAllowDuplicateFrame` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderAllowDuplicateFrame`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderAllowDuplicateFrame`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillCaptureImageTuneMovie` |
| `8022d2fc` | `DirectMovieGetTranscoderAllowInsert` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetTranscoderAllowInsert`, `function not initialized %d`. Data: `gpDirectMovieApiTranscoderAllowInsert`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillCaptureImageTuneMovie` |
| `8022d38c` | `DirectMovieGetCreateGStabilizerGraph` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetCreateGStabilizerGraph`, `function not initialized %d`. Data: `gpDirectMovieApiCreateGStabilizerGraph`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorGStabilizerCapture` |
| `8022d41c` | `DirectMovieGetGStabilizerCapture` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerCapture`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerCapture`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorGStabilizerCapture` |
| `8022d4ac` | `DirectMovieGetGStabilizerSetBrcScales` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerSetBrcScales`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerSetBrcScales`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorGStabilizerCapture` |
| `8022d53c` | `DirectMovieGetGStabilizerSetBrcMode` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerSetBrcMode`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerSetBrcMode`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorGStabilizerCapture` |
| `8022d5cc` | `DirectMovieGetGStabilizerSetMaxBFrames` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerSetMaxBFrames`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerSetMaxBFrames`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorGStabilizerCapture` |
| `8022d65c` | `DirectMovieGetGStabilizerSetGopSize` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerSetGopSize`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerSetGopSize`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorGStabilizerCapture` |
| `8022d6ec` | `DirectMovieGetGStabilizerSetFileName` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerSetFileName`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerSetFileName`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorGStabilizerCapture` |
| `8022d77c` | `DirectMovieGetGStabilizerSetFlags` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerSetFlags`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerSetFlags`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorGStabilizerCapture` |
| `8022d80c` | `DirectMovieGetGStabilizerSetMeRange` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerSetMeRange`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerSetMeRange`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorGStabilizerCapture` |
| `8022d89c` | `DirectMovieGetGStabilizerSetCompressionRatio` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerSetCompressionRatio`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerSetCompressionRatio`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorGStabilizerCapture` |
| `8022d92c` | `DirectMovieGetGStabilizerSetBrcWindowSize` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerSetBrcWindowSize`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerSetBrcWindowSize`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorGStabilizerCapture` |
| `8022d9bc` | `DirectMovieGetGStabilizerSetMepCode` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerSetMepCode`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerSetMepCode`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022da4c` | `DirectMovieGetGStabilizerSetConversionRate` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerSetConversionRate`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerSetConversionRate`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorGStabilizerCapture` |
| `8022dadc` | `DirectMovieGetGStabilizerStabilizerEnable` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerStabilizerEnable`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerStabilizerEnable`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorGStabilizerCapture` |
| `8022db6c` | `DirectMovieGetGStabilizerSetFrameSize` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerSetFrameSize`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerSetFrameSize`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022dbfc` | `DirectMovieGetGStabilizerSetWindowMargin` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerSetWindowMargin`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerSetWindowMargin`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022dc8c` | `DirectMovieGetGStabilizerApplyLpf` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerApplyLpf`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerApplyLpf`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022dd1c` | `DirectMovieGetGStabilizerSetMode` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerSetMode`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerSetMode`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorGStabilizerCapture` |
| `8022ddac` | `DirectMovieGetGStabilizerSetBrcLevel` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerSetBrcLevel`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerSetBrcLevel`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorGStabilizerCapture` |
| `8022de3c` | `DirectMovieGetGStabilizerSetCodec` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerSetCodec`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerSetCodec`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorGStabilizerCapture` |
| `8022decc` | `DirectMovieGetGStabilizerVlcCodingSet` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerVlcCodingSet`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerVlcCodingSet`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `MonitorGStabilizerCapture` |
| `8022df5c` | `DirectMovieGetGStabilizerSetZeroCoeff` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerSetZeroCoeff`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerSetZeroCoeff`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022dfec` | `DirectMovieGetGStabilizerSetFrameRate` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerSetFrameRate`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerSetFrameRate`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8022e07c` | `DirectMovieGetGStabilizerSetInputFrameSize` | 144 | Texts: `function %s in file %s not initialized %d`, `DirectMovieGetGStabilizerSetInputFrameSize`, `function not initialized %d`. Data: `gpDirectMovieApiGStabilizerSetInputFrameSize`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |

## DirectMovie/Graphs/Recorder.c

60 functions, `8022e10c` to `802306e4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8022e10c` | `GraphProc` | 1256 | Calls through a pointer | `GraphGetUserData`, `FilterGetId`, `GraphFindFilterById`, `_tx_event_flags_set`, `GraphSendEvent` +13 | via pointer: `DirectMovieApiCreateRecorderGraph` |
| `8022e5f4` | `RecorderCaptureStop` | 408 |  | `GraphGetUserData`, `_tx_event_flags_set`, `_tx_event_flags_get`, `IfStopCapture`, `GraphFindFilterById` +4 | `DirectMovieApiRecorderStop`, `DirectMovieApiRecorderCaptureStop` |
| `8022e78c` | `DirectMovieApiRecorderStop` | 132 |  | `GraphGetUserData`, `GraphStop`, `_tx_event_flags_get`, `RecorderCaptureStop` | via pointer: `DirectMovieRegisterApi` |
| `8022e810` | `DirectMovieApiRecorderDestroy` | 164 |  | `GraphGetUserData`, `_tx_event_flags_delete`, `GraphDestroy`, `PoolDestroy`, `_tx_mutex_delete` +1 | via pointer: `DirectMovieRegisterApi` |
| `8022e8b4` | `DirectMovieApiRecorderRun` | 912 |  | `GraphGetUserData`, `GraphRun`, `GraphFindFilterById`, `IfGetCodecId`, `IfGetSourceCodecId` +16 | via pointer: `DirectMovieRegisterApi` |
| `8022ec44` | `DirectMovieApiRecorderCapturePause` | 184 |  | `GraphGetUserData`, `_tx_event_flags_set`, `_tx_event_flags_get`, `GraphSendEvent`, `IfStopCapture` | via pointer: `DirectMovieRegisterApi` |
| `8022ecfc` | `DirectMovieApiRecorderCaptureResume` | 212 |  | `GraphGetUserData`, `GraphFindFilterById`, `IfOpenFileOnResume`, `IfStartCapture`, `IfGetMicMutex` +2 | via pointer: `DirectMovieRegisterApi` |
| `8022edd0` | `DirectMovieApiRecorderCaptureNextFrame` | 32 |  | `GraphFindFilterById`, `IfCaptureNextFrame` | via pointer: `DirectMovieRegisterApi` |
| `8022edf0` | `DirectMovieApiRecorderBurstEnable` | 48 |  | `GraphFindFilterById`, `IfBurstsEnable` | via pointer: `DirectMovieRegisterApi` |
| `8022ee20` | `DirectMovieApiRecorderCaptureStop` | 8 | Short; only call is to `RecorderCaptureStop` | `RecorderCaptureStop` | via pointer: `DirectMovieRegisterApi` |
| `8022ee28` | `DirectMovieApiRecorderSetFrameSize` | 188 |  | `GraphGetUserData`, `GraphFindFilterById`, `IfSetScalerSize`, `IfSetCodecFrameSize`, `IfSetDcWindow` | via pointer: `DirectMovieRegisterApi` |
| `8022eee4` | `DirectMovieApiRecorderSetCaptureRate` | 176 |  | `GraphFindFilterById`, `IfSetCoversionRate`, `IfSetCodecCaptureRate`, `IfSetSensorCaptureRate`, `IfSetFileFrameRate` | via pointer: `DirectMovieRegisterApi` |
| `8022ef94` | `DirectMovieApiRecorderSetGopSize` | 132 |  | `GraphFindFilterById`, `IfSetCodecGopSize`, `IfSetMaxGopSize` | via pointer: `DirectMovieRegisterApi` |
| `8022f018` | `DirectMovieApiRecorderSetHrdIgnoreOverflow` | 48 |  | `GraphFindFilterById`, `IfSetCodecHrdIgnoreOverflow` | via pointer: `DirectMovieRegisterApi` |
| `8022f048` | `DirectMovieApiRecorderSetHrdEnable` | 48 |  | `GraphFindFilterById`, `IfSetCodecHrdEnable` | via pointer: `DirectMovieRegisterApi` |
| `8022f078` | `DirectMovieApiRecorderSetHrdInputRate` | 48 |  | `GraphFindFilterById`, `IfSetCodecHrdInputRate` | via pointer: `DirectMovieRegisterApi` |
| `8022f0a8` | `DirectMovieApiRecorderSetHrdBufferSize` | 48 |  | `GraphFindFilterById`, `IfSetCodecHrdBufferSize` | via pointer: `DirectMovieRegisterApi` |
| `8022f0d8` | `RecorderSetMaxBFrames` | 108 |  | `GraphFindFilterById`, `IfSetCodecMaxBFrames` | `DirectMovieApiRecorderCapture`, `DirectMovieApiRecorderSetMaxBFrames` |
| `8022f144` | `DirectMovieApiRecorderCapture` | 1160 | Texts: `No stream specified`, `Failed to open file %s`, `Failed to open audio codec` +7. Data: `mpa_huffbits_13` | `GraphGetUserData`, `_tx_event_flags_get`, `GraphFindFilterById`, `IfRemoveStream`, `IfSetOutputFormat` +17 | via pointer: `DirectMovieRegisterApi` |
| `8022f5cc` | `DirectMovieApiRecorderSetMaxBFrames` | 8 | Short; only call is to `RecorderSetMaxBFrames` | `RecorderSetMaxBFrames` | via pointer: `DirectMovieRegisterApi` |
| `8022f5d4` | `RecorderSetFlags` | 644 |  | `GraphFindFilterById`, `IfSetCodecFlags`, `GraphGetUserData`, `IfSetMuxMasterStream` | `DirectMovieApiRecorderSetBrcMode`, `DirectMovieApiRecorderSetFlags` |
| `8022f858` | `DirectMovieApiRecorderSetBrcMode` | 248 |  | `GraphFindFilterById`, `IfSetCodecBrcMode`, `RecorderSetFlags` | via pointer: `DirectMovieRegisterApi` |
| `8022f950` | `DirectMovieApiRecorderSetBrcScales` | 280 |  | `GraphFindFilterById`, `IfSetCodecScales` | via pointer: `DirectMovieRegisterApi` |
| `8022fa68` | `DirectMovieApiRecorderSetDisplayWindow` | 112 |  | `GraphFindFilterById`, `IfSetDisplayWindow` | via pointer: `DirectMovieRegisterApi` |
| `8022fad8` | `DirectMovieApiRecorderSetMeRange` | 124 |  | `GraphFindFilterById`, `IfSetCodecMeRange` | via pointer: `DirectMovieRegisterApi` |
| `8022fb54` | `DirectMovieApiRecorderSetFlags` | 8 | Short; only call is to `RecorderSetFlags` | `RecorderSetFlags` | via pointer: `DirectMovieRegisterApi` |
| `8022fb5c` | `DirectMovieApiRecorderSetAudioChannels` | 84 |  | `GraphFindFilterById`, `IfSetCaptureAudioChannels`, `IfSetCodecChannels` | via pointer: `DirectMovieRegisterApi` |
| `8022fbb0` | `DirectMovieApiRecorderSetAudioRate` | 84 |  | `GraphFindFilterById`, `IfSetCaptureAudioRate`, `IfSetCodecSampleRate` | via pointer: `DirectMovieRegisterApi` |
| `8022fc04` | `DirectMovieApiRecorderSubclass` | 36 |  | `GraphSubclass` | via pointer: `DirectMovieRegisterApi` |
| `8022fc28` | `DirectMovieApiRecorderSetFreeSpace` | 52 |  | `GraphFindFilterById`, `IfSetFreeSpaceThreshold` | via pointer: `DirectMovieRegisterApi` |
| `8022fc5c` | `DirectMovieApiRecorderSetMaxFileSize` | 52 |  | `GraphFindFilterById`, `IfSetMaxFileSizeThreshold` | via pointer: `DirectMovieRegisterApi` |
| `8022fc90` | `DirectMovieApiRecorderSetAudioBitRate` | 40 | Short; only call is to `GraphGetUserData` | `GraphGetUserData` | via pointer: `DirectMovieRegisterApi` |
| `8022fcb8` | `DirectMovieApiRecorderSetCompressionRatio` | 84 |  | `GraphGetUserData`, `GraphFindFilterById`, `IfSetCodecCompressionRatio` | via pointer: `DirectMovieRegisterApi` |
| `8022fd0c` | `DirectMovieApiRecorderSetBrcWindowSize` | 48 |  | `GraphFindFilterById`, `IfSetBrcWindowSize` | via pointer: `DirectMovieRegisterApi` |
| `8022fd3c` | `DirectMovieApiRecorderSetWindowMargin` | 124 |  | `GraphGetUserData` | via pointer: `DirectMovieRegisterApi` |
| `8022fdb8` | `DirectMovieApiRecorderGetWindowMargin` | 120 |  | `GraphGetUserData` | via pointer: `DirectMovieRegisterApi` |
| `8022fe30` | `DirectMovieApiRecorderStabilizerEnable` | 316 |  | `GraphGetUserData`, `GraphFindFilterById`, `IfSetRawBufferNumber`, `IfStabilizerEnable`, `IfSetCodecFlags` +1 | via pointer: `DirectMovieRegisterApi` |
| `8022ff6c` | `DirectMovieApiRecorderSetUserPath` | 108 |  | `GraphFindFilterById`, `IfSetUserPath` | via pointer: `DirectMovieRegisterApi` |
| `8022ffd8` | `DirectMovieApiRecorderSetCodec` | 388 | Calls through a pointer | `GraphFindFilterById`, `IfSetCaptureAudioCodecId`, `IfSetCodecId` | via pointer: `DirectMovieRegisterApi` |
| `8023015c` | `DirectMovieApiRecorderSetSourceMaxSize` | 84 |  | `GraphGetUserData` | via pointer: `DirectMovieRegisterApi` |
| `802301b0` | `DirectMovieApiRecorderStabilizerSuspend` | 56 |  | `GraphFindFilterById`, `IfSetStabilzeState` | via pointer: `DirectMovieRegisterApi` |
| `802301e8` | `DirectMovieApiRecorderStabilizerResume` | 56 |  | `GraphFindFilterById`, `IfSetStabilzeState` | via pointer: `DirectMovieRegisterApi` |
| `80230220` | `DirectMovieApiRecorderAllowDuplicateFrame` | 72 |  | `GraphFindFilterById`, `IfSetBrcAllowDuplicate` | via pointer: `DirectMovieRegisterApi` |
| `80230268` | `DirectMovieApiRecorderAllowInsert` | 72 |  | `GraphFindFilterById`, `IfSetBrcAllowInsert` | via pointer: `DirectMovieRegisterApi` |
| `802302b0` | `DirectMovieApiRecorderSetFFCaptureRate` | 64 |  | `GraphFindFilterById`, `IfSetFastForwardCaptureRate` | via pointer: `DirectMovieRegisterApi` |
| `802302f0` | `DirectMovieApiRecorderSetDisableRateFilter` | 64 |  | `GraphFindFilterById`, `IfSetDisableRateFilter` | via pointer: `DirectMovieRegisterApi` |
| `80230330` | `DirectMovieApiRecorderEnableDateStamp` | 80 |  | `GraphFindFilterById`, `IfSetDateStamp` | via pointer: `DirectMovieRegisterApi` |
| `80230380` | `DirectMovieApiRecorderSetReportRecordTime` | 48 |  | `GraphFindFilterById`, `IfSetReportRecordTime` | via pointer: `DirectMovieRegisterApi` |
| `802303b0` | `DirectMovieApiRecorderEnableIBIorPBISequence` | 48 |  | `GraphFindFilterById`, `IfSetIBIorPBISequenceEnable` | via pointer: `DirectMovieRegisterApi` |
| `802303e0` | `DirectMovieApiRecorderSetStabilizerTrackingStrength` | 68 |  | `GraphGetUserData`, `GraphFindFilterById`, `IfSetStabilizerTrackingStrength` | via pointer: `DirectMovieRegisterApi` |
| `80230424` | `DirectMovieApiRecorderSetAudioHeader` | 48 |  | `GraphFindFilterById`, `IfSetCodecHeader` | via pointer: `DirectMovieRegisterApi` |
| `80230454` | `DirectMovieApiRecorderSetOptimizationLevel` | 164 |  | `GraphFindFilterById`, `IfSetScalerProperties`, `IfSetCodecFlags` | via pointer: `DirectMovieRegisterApi` |
| `802304f8` | `DirectMovieApiRecorderSetBrcQscaleMax` | 48 |  | `GraphFindFilterById`, `IfSetCodecBrcQscaleMax` | via pointer: `DirectMovieRegisterApi` |
| `80230528` | `DirectMovieApiRecorderSetBrcQscaleMin` | 48 |  | `GraphFindFilterById`, `IfSetCodecBrcQscaleMin` | via pointer: `DirectMovieRegisterApi` |
| `80230558` | `DirectMovieApiRecorderGetYuvDramSize` | 64 |  | `GraphFindFilterById`, `IfGetScalerDramSize` | via pointer: `DirectMovieRegisterApi` |
| `80230598` | `DirectMovieApiRecorderSetSnapshotParams` | 96 |  | `GraphFindFilterById`, `IfSetYuvSnapshotType`, `IfSetScalerSnapshotPool` | via pointer: `DirectMovieRegisterApi` |
| `802305f8` | `DirectMovieApiRecorderSetAviRiffTagStrn` | 104 |  | `GraphFindFilterById`, `IfSetCodecAviRiffTagStrn` | via pointer: `DirectMovieRegisterApi` |
| `80230660` | `DirectMovieApiRecorderSetAviUserData` | 48 |  | `GraphFindFilterById`, `IfSetCodecAviUserData` | via pointer: `DirectMovieRegisterApi` |
| `80230690` | `DirectMovieApiRecorderSetMpeg4SyntaxElements` | 84 |  | `GraphFindFilterById`, `IfSetCodecMpeg4SyntaxElements`, `IfSetWriterMpeg4SyntaxElements` | `DirectMovieApiCreateRecorderGraph` |
| `802306e4` | `DirectMovieApiCreateRecorderGraph` | 2256 | Texts: `Legacy`, `Mux`, `Writer` +21. Data: `hGlobalPool` | `SmdbModePhaseToId`, `SmdbSwitchToSlotMac`, `GraphCreate`, `GraphGetUserData`, `PoolCreateEx` +43 | via pointer: `DirectMovieRegisterApi` |
