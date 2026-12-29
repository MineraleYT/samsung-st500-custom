# Video: functions, part 2 of 6

[Home](../README.md) · [Video](README.md) · [previous](funzioni-01.md) · [next](funzioni-03.md)

## Between DirectMovie/Graphs/Recorder.c and DirectMovie/Filters/Transform/AudioDecompressor.c

10 functions, `80230fb4` to `802315cc`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80230fb4` | `DirectMovieApiRecorderSetUserAtom` | 48 |  | `GraphFindFilterById`, `IfSetWriterUserAtom` | via pointer: `DirectMovieRegisterApi` |
| `80230fe4` | `GraphProc` | 336 | Calls through a pointer | `GraphGetUserData`, `FilterGetId`, `IfCloseFile`, `GraphSendEvent`, `GraphFindFilterById` +3 | via pointer: `DirectMovieApiCreateFragmenterGraph` |
| `80231134` | `DirectMovieApiCreateFragmenterGraph` | 296 | Texts: `Fragmenter`, `Reader`, `Splitter` +3. Data: `mpa_huffbits_13` | `GraphCreate`, `CreateReaderSourceFilter`, `CreateSplitterFilter`, `CreateMultiplexerFilter`, `CreateWriterRendererFilter` +4 | via pointer: `DirectMovieRegisterApi` |
| `8023125c` | `DirectMovieApiFragmenterCapture` | 520 | Texts: `Failed to open file %s` | `GraphFindFilterById`, `IfRemoveStream`, `IfGetReaderUserAtom`, `IfSetWriterUserAtom`, `IfSetOutputFormat` +8 | via pointer: `DirectMovieRegisterApi` |
| `80231464` | `DirectMovieApiFragmenterStop` | 80 |  | `GraphStop`, `_tx_event_flags_get` | via pointer: `DirectMovieRegisterApi` |
| `802314b4` | `DirectMovieApiFragmenterDestroy` | 64 |  | `_tx_event_flags_delete`, `GraphDestroy` | via pointer: `DirectMovieRegisterApi` |
| `802314f4` | `DirectMovieApiFragmenterSetFileName` | 112 |  | `GraphFindFilterById`, `IfSetInputFile` | via pointer: `DirectMovieRegisterApi` |
| `80231564` | `DirectMovieApiFragmenterSetFreeSpace` | 52 |  | `GraphFindFilterById`, `IfSetFreeSpaceThreshold` | via pointer: `DirectMovieRegisterApi` |
| `80231598` | `DirectMovieApiFragmenterSetMaxFileSize` | 52 |  | `GraphFindFilterById`, `IfSetMaxFileSizeThreshold` | via pointer: `DirectMovieRegisterApi` |
| `802315cc` | `DirectMovieApiFragmenterForceStop` | 20 |  | — | via pointer: `DirectMovieRegisterApi` |

## DirectMovie/Filters/Transform/AudioDecompressor.c

5 functions, `802315e0` to `802319a8`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802315e0` | `DecodeLastFrames` | 492 | Texts: `Failed assertion '%s' at line %d of '%s'.`, `iAudioSize <= MAX_AUDIO_FRAME_SIZE` | `IsNeedConvert`, `MediaSampleInit`, `PoolReallocEx`, `__divdi3`, `PinDeliver` +4 | `Filter` |
| `802317cc` | `AudioDecAllocSampleBuffer` | 140 |  | `IsNeedConvert`, `PoolAllocEx` | `Filter` |
| `80231858` | `AudioDecDecodeFrame` | 160 | Calls through a pointer | `IsNeedConvert`, `AvGetCodecDecodeAudioFn`, `memcpy` | `Filter` |
| `802318f8` | `AudioDecGetSampleDuration` | 176 |  | `IsNeedConvert`, `__divdi3` | `Filter` |
| `802319a8` | `Filter` | 716 | Calls through a pointer | `MediaSampleInit`, `FilterIsActive`, `PinReceive`, `FilterSendEvent`, `AudioDecAllocSampleBuffer` +10 | via pointer: `CreateAudioDecompressorFilter` |

## Between DirectMovie/Filters/Transform/AudioDecompressor.c and DirectMovie/Filters/Renderer/SnapshotStore.c

26 functions, `80231c74` to `80232efc`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80231c74` | `CreateAudioDecompressorFilter` | 156 | Texts: `Out` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateAudioPlayerGraph`, `DirectMovieApiCreateAudioTranscoderGraph`, `DirectMovieApiCreatePlayerGraph` |
| `80231d10` | `GraphProc` | 508 | Calls through a pointer | `FilterGetId`, `GraphFindFilterById`, `IfGetCodec`, `IfUpdateStream`, `IfCloseFile` +5 | via pointer: `DirectMovieApiCreateGStabilizerGraph` |
| `80231f0c` | `DirectMovieApiCreateGStabilizerGraph` | 760 | Texts: `GStabilizer`, `Reader`, `Splitter` +11. Data: `sSlotMachine` | `DcuSlotMachineLoad`, `GraphCreate`, `CreateReaderSourceFilter`, `CreateSplitterFilter`, `CreateVideoDecompressorFilter` +15 | via pointer: `DirectMovieRegisterApi` |
| `80232204` | `DirectMovieApiGStabilizerSetFileName` | 240 | Texts: `Format context is NULL` | `GraphFindFilterById`, `IfSetInputFile`, `IfGetStreamCodec`, `IfCloseCodec`, `IfOpenCodec` +1 | via pointer: `DirectMovieRegisterApi` |
| `802322f4` | `DirectMovieApiGStabilizerSetMaxBFrames` | 108 |  | `GraphFindFilterById`, `IfSetCodecMaxBFrames` | via pointer: `DirectMovieRegisterApi` |
| `80232360` | `GStabilizerSetFlags` | 584 |  | `GraphFindFilterById`, `IfSetCodecFlags` | `DirectMovieApiGStabilizerSetBrcMode`, `DirectMovieApiGStabilizerSetFlags` |
| `802325a8` | `DirectMovieApiGStabilizerSetBrcMode` | 264 |  | `GraphFindFilterById`, `IfSetCodecBrcMode`, `GStabilizerSetFlags` | via pointer: `DirectMovieRegisterApi` |
| `802326b0` | `DirectMovieApiGStabilizerSetBrcScales` | 256 |  | `GraphFindFilterById`, `IfSetCodecScales` | via pointer: `DirectMovieRegisterApi` |
| `802327b0` | `DirectMovieApiGStabilizerSetMeRange` | 124 |  | `GraphFindFilterById`, `IfSetCodecMeRange` | via pointer: `DirectMovieRegisterApi` |
| `8023282c` | `DirectMovieApiGStabilizerSetFlags` | 8 | Short; only call is to `GStabilizerSetFlags` | `GStabilizerSetFlags` | via pointer: `DirectMovieRegisterApi` |
| `80232834` | `DirectMovieApiGStabilizerSetCompressionRatio` | 52 |  | `GraphFindFilterById`, `IfSetCodecCompressionRatio` | via pointer: `DirectMovieRegisterApi` |
| `80232868` | `DirectMovieApiGStabilizerSetGopSize` | 108 |  | `GraphFindFilterById`, `IfSetCodecGopSize` | via pointer: `DirectMovieRegisterApi` |
| `802328d4` | `DirectMovieApiGStabilizerSetBrcWindowSize` | 48 |  | `GraphFindFilterById`, `IfSetBrcWindowSize` | via pointer: `DirectMovieRegisterApi` |
| `80232904` | `DirectMovieApiGStabilizerSetMepCode` | 76 | Calls through a pointer | `AvGetMepSetCodeBufFn` | via pointer: `DirectMovieRegisterApi` |
| `80232950` | `DirectMovieApiGStabilizerSetConversionRate` | 100 |  | `GraphFindFilterById`, `IfSetCodecCaptureRate`, `IfSetCoversionRate` | via pointer: `DirectMovieRegisterApi` |
| `802329b4` | `DirectMovieApiGStabilizerStabilizerEnable` | 100 |  | `GraphFindFilterById`, `IfStabilizerEnable`, `IfSetStabilzeState` | via pointer: `DirectMovieRegisterApi` |
| `80232a18` | `DirectMovieApiGStabilizerSetWindowMargin` | 36 |  | — | via pointer: `DirectMovieRegisterApi` |
| `80232a3c` | `GStabilizerSetFrameSize` | 112 |  | `GraphFindFilterById`, `IfSetCodecFrameSize`, `IfSetScalerSize` | `DirectMovieApiGStabilizerSetFrameSize`, `DirectMovieApiGStabilizerCapture` |
| `80232aac` | `DirectMovieApiGStabilizerSetFrameSize` | 8 | Short; only call is to `GStabilizerSetFrameSize` | `GStabilizerSetFrameSize` | via pointer: `DirectMovieRegisterApi` |
| `80232ab4` | `DirectMovieApiGStabilizerCapture` | 632 | Texts: `avi`, `mpeg1video`, `No video codec` +1 | `GraphFindFilterById`, `IfRemoveStream`, `IfSetOutputFormat`, `IfGetStreamCodec`, `GStabilizerSetFrameSize` +11 | via pointer: `DirectMovieRegisterApi` |
| `80232d2c` | `DirectMovieApiGStabilizerSetInputFrameSize` | 128 |  | `GraphFindFilterById`, `IfSetCodecFrameSize`, `IfGetCodec`, `IfUpdateStreamCodec` | via pointer: `DirectMovieRegisterApi` |
| `80232dac` | `DirectMovieApiGStabilizerSetMode` | 8 |  | — | via pointer: `DirectMovieRegisterApi` |
| `80232db4` | `DirectMovieApiGStabilizerSetCodec` | 144 | Calls through a pointer | `GraphFindFilterById`, `IfSetCodecId` | via pointer: `DirectMovieRegisterApi` |
| `80232e44` | `DirectMovieApiGStabilizerVlcCodingSet` | 96 |  | `GraphFindFilterById`, `IfVlcCodingSet` | via pointer: `DirectMovieRegisterApi` |
| `80232ea4` | `DirectMovieApiGStabilizerSetZeroCoeff` | 88 |  | `GraphFindFilterById`, `IfAcCrop` | via pointer: `DirectMovieRegisterApi` |
| `80232efc` | `DirectMovieApiGStabilizerSetFrameRate` | 60 |  | `GraphFindFilterById`, `IfSetCodecCaptureRate` | via pointer: `DirectMovieRegisterApi` |

## DirectMovie/Filters/Renderer/SnapshotStore.c

1 function, `80232f38` to `80232f38`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80232f38` | `Filter` | 664 | Texts: `Writer` | `memset`, `FilterIsActive`, `PinReceive`, `FilterGetGraph`, `GraphFindFilterByName` +12 | via pointer: `CreateSnapshotStoreFilter` |

## Between DirectMovie/Filters/Renderer/SnapshotStore.c and DirectMovie/Filters/Source/SensorSource.c

10 functions, `802331d0` to `802339f4`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802331d0` | `CreateSnapshotStoreFilter` | 124 |  | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph` |
| `8023324c` | `IfSetMutexAndCodecInSnapshotStore` | 12 |  | — | `DirectMovieApiCreateRecorderGraph` |
| `80233258` | `Filter` | 936 | Calls through a pointer | `memset`, `FilterGetPinCount`, `FilterIsActive`, `PinGetCount`, `PinGetFirstSampleTime` +7 | via pointer: `CreateMultiplexerFilter` |
| `80233600` | `CreateMultiplexerFilter` | 192 | Texts: `In0`, `In1`, `Out` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateFragmenterGraph` |
| `802336c0` | `IfSetMuxInterleaving` | 24 |  | — | — |
| `802336d8` | `IfSetMuxMasterStream` | 24 |  | — | `RecorderSetFlags`, `DirectMovieApiCreateRecorderGraph` |
| `802336f0` | `Statistics` | 352 |  | `AePreviewOpen`, `FilterGetState`, `StatisticsGetNextType`, `AwbPreviewProcess`, `AwbIsEnabled` +8 | via pointer: `Filter` |
| `80233850` | `StatisticsAwb` | 216 |  | `AwbPreviewOpen`, `FilterGetState`, `StatisticsGetNextType`, `AwbPreviewProcess`, `AwbIsEnabled` +3 | via pointer: `Filter` |
| `80233928` | `StatisticsAf` | 204 |  | `AfStatPreviewOpen`, `FilterGetState`, `StatisticsGetNextType`, `AfWinPreviewProcess`, `AfStatPreviewClose` +2 | via pointer: `Filter` |
| `802339f4` | `StatisticsAwb1` | 168 |  | `Awb1PreviewOpen`, `FilterGetState`, `StatisticsGetNextType`, `Awb1PreviewProcess`, `Awb1PreviewClose` +1 | via pointer: `Filter` |

## DirectMovie/Filters/Source/SensorSource.c

11 functions, `80233a9c` to `80234484`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80233a9c` | `Filter` | 1952 | Texts: `Snapshot Type Not Supported`, `SensorSourceEvents`, `Statistics` +4 | `memset`, `SensorGetCaps`, `SensorSetCaps`, `SensorSetDramWindow`, `SensorSetPowerMode` +29 | via pointer: `CreateSensorSourceFilter` |
| `8023423c` | `CreateSensorSourceFilter` | 148 | Texts: `Capture` | `FilterCreate`, `PinCreate`, `PinSetCategory` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateLiveGraph` |
| `802342d0` | `IfSetSensorWindow` | 40 |  | — | — |
| `802342f8` | `IfSetVideoMode` | 24 |  | — | — |
| `80234310` | `IfSetRawBufferNumber` | 24 |  | — | `DirectMovieApiRecorderStabilizerEnable` |
| `80234328` | `IfStartCapture` | 112 |  | `FilterDeliverNewSegment`, `FilterControlStream` | `DirectMovieApiRecorderCaptureResume`, `DirectMovieApiRecorderCapture`, `DirectMovieApiTapeRecorderCapture` |
| `80234398` | `IfStopCapture` | 96 |  | `FilterDeliverEndOfStream`, `FilterControlStream` | `GraphProc`, `RecorderCaptureStop`, `DirectMovieApiRecorderCapturePause`, `GraphProc` |
| `802343f8` | `IfGetSensorFrameSize` | 88 |  | `SensorGetCaps` | — |
| `80234450` | `IfSetSensorCaptureRate` | 28 |  | — | `DirectMovieApiRecorderSetCaptureRate` |
| `8023446c` | `IfSetYuvSnapshotType` | 24 |  | — | `DirectMovieApiRecorderSetSnapshotParams` |
| `80234484` | `IfSetSensorDcFormat` | 104 | Texts: `Not supported DC format` | `OsSysHaltEx` | `DirectMovieApiRecorderRun` |

## Between DirectMovie/Filters/Source/SensorSource.c and DirectMovie/Filters/Source/MicrophoneSource.c

12 functions, `802344ec` to `80234e04`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802344ec` | `GraphProc` | 340 |  | `GraphDumpEvent`, `FilterGetId`, `GraphFindFilterById`, `IfGetCodec`, `IfUpdateStream` +5 | via pointer: `DirectMovieApiCreateAudioTranscoderGraph` |
| `80234640` | `DirectMovieApiCreateAudioTranscoderGraph` | 356 | Texts: `AudioTranscoder`, `Reader`, `Splitter` +4 | `GraphCreate`, `CreateReaderSourceFilter`, `CreateSplitterFilter`, `CreateAudioDecompressorFilter`, `CreateAudioCompressorFilter` +5 | via pointer: `DirectMovieRegisterApi` |
| `802347a4` | `DirectMovieApiAudioTranscoderCapture` | 544 | Texts: `IfSetOutputFormat Failed`, `Failed to add new stream`, `wmv` +3 | `GraphFindFilterById`, `IfRemoveStream`, `IfSetOutputFormat`, `IfGetStreamCodec`, `IfSetCodecSampleRate` +12 | via pointer: `DirectMovieRegisterApi` |
| `802349c4` | `DirectMovieApiAudioTranscoderDestroy` | 40 |  | `GraphDestroy` | via pointer: `DirectMovieRegisterApi` |
| `802349ec` | `DirectMovieApiAudioTranscoderRun` | 36 |  | `GraphRun` | via pointer: `DirectMovieRegisterApi` |
| `80234a10` | `DirectMovieApiAudioTranscoderSetFileName` | 244 | Texts: `IfOpenCodec Failed %d` | `GraphFindFilterById`, `IfSetInputFile`, `IfGetStreamCodec`, `IfCloseCodec`, `IfOpenCodec` +1 | via pointer: `DirectMovieRegisterApi` |
| `80234b04` | `DirectMovieApiAudioTranscoderSetCompressorCodec` | 72 |  | `GraphFindFilterById`, `IfSetCodecId` | via pointer: `DirectMovieRegisterApi` |
| `80234b4c` | `DirectMovieApiAudioTranscoderSetCompressorBitRate` | 72 |  | `GraphFindFilterById`, `IfSetCodecBitRate` | via pointer: `DirectMovieRegisterApi` |
| `80234b94` | `DirectMovieApiAudioTranscoderSetWriterBitRateControl` | 72 |  | `GraphFindFilterById`, `IfSetBitrateControl` | via pointer: `DirectMovieRegisterApi` |
| `80234bdc` | `Filter` | 344 |  | `memset`, `FilterIsActive`, `PinReceive`, `PinIsConnected`, `PinCheckMediaType` +4 | via pointer: `CreateSplitterFilter` |
| `80234d34` | `CreateSplitterFilter` | 208 | Texts: `Video`, `Audio`, `Still` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateAudioPlayerGraph`, `DirectMovieApiCreateFragmenterGraph`, `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateAudioTranscoderGraph`, `DirectMovieApiCreateTranscoderGraph` +1 |
| `80234e04` | `IfGetBufferSizeByBytes` | 84 |  | — | `Filter` |

## DirectMovie/Filters/Source/MicrophoneSource.c

1 function, `80234e58` to `80234e58`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80234e58` | `Filter` | 724 | Texts: `AudioOpen failed!!!` | `memset`, `MediaSampleInit`, `AudioGetBuffer`, `_tx_mutex_get`, `AudioQuery` +18 | via pointer: `CreateMicrophoneSourceFilter` |

## Between DirectMovie/Filters/Source/MicrophoneSource.c and DirectMovie/Graphs/Transcoder.c

10 functions, `8023512c` to `802352cc`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8023512c` | `CreateMicrophoneSourceFilter` | 172 | Texts: `Capture`, `MicMutex` | `FilterCreate`, `PinCreate`, `PinSetCategory`, `_tx_mutex_create` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateTapeRecorderGraph` |
| `802351d8` | `IfSetCaptureAudioChannels` | 24 |  | — | `DirectMovieApiRecorderRun`, `DirectMovieApiRecorderSetAudioChannels`, `DirectMovieApiCreateTapeRecorderGraph`, `DirectMovieApiTapeRecorderCapture`, `DirectMovieApiTapeRecorderSetAudioChann…` |
| `802351f0` | `IfSetCaptureAudioRate` | 24 |  | — | `DirectMovieApiRecorderRun`, `DirectMovieApiRecorderSetAudioRate`, `DirectMovieApiTapeRecorderCapture`, `DirectMovieApiTapeRecorderSetAudioRate` |
| `80235208` | `IfSetCaptureAudioSamplesPerFrame` | 24 |  | — | `DirectMovieApiRecorderRun`, `DirectMovieApiTapeRecorderCapture`, `TapeRecorderSetAudioSamplesPerFrame` |
| `80235220` | `IfGetCaptureAudioChannels` | 20 |  | — | `DirectMovieApiRecorderRun`, `DirectMovieApiTapeRecorderCapture` |
| `80235234` | `IfGetMicMutex` | 56 |  | `_tx_mutex_get` | `DirectMovieApiRecorderCaptureResume` |
| `8023526c` | `IfSetCaptureAudioCodecId` | 24 |  | — | `DirectMovieApiRecorderSetCodec`, `DirectMovieApiTapeRecorderCapture` |
| `80235284` | `IfPutMicMutex` | 52 |  | `_tx_mutex_put` | `DirectMovieApiRecorderCaptureResume` |
| `802352b8` | `IfGetSourceCodecId` | 20 |  | — | `DirectMovieApiRecorderRun` |
| `802352cc` | `IfInitAudioCodecValue` | 128 |  | — | `DirectMovieApiRecorderCapture` |

## DirectMovie/Graphs/Transcoder.c

1 function, `8023534c` to `8023534c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8023534c` | `GraphProc` | 660 | Texts: `V1 brc algorithm is not supported` | `FilterGetId`, `GraphFindFilterById`, `IfGetCodec`, `IfUpdateStream`, `IfCloseFile` +9 | via pointer: `DirectMovieApiCreateTranscoderGraph` |

## Between DirectMovie/Graphs/Transcoder.c and DirectMovie/Filters/Renderer/WriterRenderer.c

39 functions, `802355e0` to `80237034`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802355e0` | `DirectMovieApiCreateTranscoderGraph` | 808 | Texts: `Transcoder`, `Reader`, `Splitter` +10 | `SmdbModePhaseToId`, `SmdbSwitchToSlotMac`, `GraphCreate`, `CreateReaderSourceFilter`, `CreateSplitterFilter` +17 | via pointer: `DirectMovieRegisterApi` |
| `80235908` | `DirectMovieApiTranscoderSetFileName` | 240 | Texts: `Format context is NULL` | `GraphFindFilterById`, `IfSetInputFile`, `IfGetStreamCodec`, `IfCloseCodec`, `IfOpenCodec` +1 | via pointer: `DirectMovieRegisterApi` |
| `802359f8` | `DirectMovieApiTranscoderSetMaxBFrames` | 108 |  | `GraphFindFilterById`, `IfSetCodecMaxBFrames` | via pointer: `DirectMovieRegisterApi` |
| `80235a64` | `TranscoderSetFlags` | 808 |  | `GraphFindFilterById`, `IfSetCodecFlags`, `IfSetScalerProperties` | `DirectMovieApiTranscoderSetBrcMode`, `DirectMovieApiTranscoderSetFlags` |
| `80235d8c` | `DirectMovieApiTranscoderSetBrcMode` | 264 |  | `GraphFindFilterById`, `IfSetCodecBrcMode`, `TranscoderSetFlags` | via pointer: `DirectMovieRegisterApi` |
| `80235e94` | `DirectMovieApiTranscoderSetBrcScales` | 256 |  | `GraphFindFilterById`, `IfSetCodecScales` | via pointer: `DirectMovieRegisterApi` |
| `80235f94` | `DirectMovieApiTranscoderSetMeRange` | 124 |  | `GraphFindFilterById`, `IfSetCodecMeRange` | via pointer: `DirectMovieRegisterApi` |
| `80236010` | `DirectMovieApiTranscoderSetFlags` | 8 | Short; only call is to `TranscoderSetFlags` | `TranscoderSetFlags` | via pointer: `DirectMovieRegisterApi` |
| `80236018` | `DirectMovieApiTranscoderSetCompressionRatio` | 52 |  | `GraphFindFilterById`, `IfSetCodecCompressionRatio` | via pointer: `DirectMovieRegisterApi` |
| `8023604c` | `DirectMovieApiTranscoderSetGopSize` | 108 |  | `GraphFindFilterById`, `IfSetCodecGopSize` | via pointer: `DirectMovieRegisterApi` |
| `802360b8` | `DirectMovieApiTranscoderSetBrcWindowSize` | 48 |  | `GraphFindFilterById`, `IfSetBrcWindowSize` | via pointer: `DirectMovieRegisterApi` |
| `802360e8` | `DirectMovieApiTranscoderSetMepCode` | 76 | Calls through a pointer | `AvGetMepSetCodeBufFn` | via pointer: `DirectMovieRegisterApi` |
| `80236134` | `DirectMovieApiTranscoderSetConversionRate` | 100 |  | `GraphFindFilterById`, `IfSetCodecCaptureRate`, `IfSetCoversionRate` | via pointer: `DirectMovieRegisterApi` |
| `80236198` | `DirectMovieApiTranscoderStabilizerEnable` | 48 |  | `GraphFindFilterById`, `IfStabilizerEnable` | via pointer: `DirectMovieRegisterApi` |
| `802361c8` | `DirectMovieApiTranscoderSetWindowMargin` | 36 |  | — | via pointer: `DirectMovieRegisterApi` |
| `802361ec` | `TranscoderSetFrameSize` | 112 |  | `GraphFindFilterById`, `IfSetCodecFrameSize`, `IfSetScalerSize` | `DirectMovieApiTranscoderSetFrameSize`, `DirectMovieApiTranscoderCapture` |
| `8023625c` | `DirectMovieApiTranscoderSetFrameSize` | 8 | Short; only call is to `TranscoderSetFrameSize` | `TranscoderSetFrameSize` | via pointer: `DirectMovieRegisterApi` |
| `80236264` | `DirectMovieApiTranscoderCapture` | 656 | Texts: `avi`, `mpeg1video`, `m4v` +1 | `GraphFindFilterById`, `IfRemoveStream`, `IfSetOutputFormat`, `IfGetStreamCodec`, `TranscoderSetFrameSize` +11 | via pointer: `DirectMovieRegisterApi` |
| `802364f4` | `DirectMovieApiTranscoderSetInputFrameSize` | 128 |  | `GraphFindFilterById`, `IfSetCodecFrameSize`, `IfGetCodec`, `IfUpdateStreamCodec` | via pointer: `DirectMovieRegisterApi` |
| `80236574` | `DirectMovieApiTranscoderSetMode` | 8 |  | — | via pointer: `DirectMovieRegisterApi` |
| `8023657c` | `DirectMovieApiTranscoderSetCodec` | 176 | Calls through a pointer | `GraphFindFilterById`, `IfSetCodecId` | via pointer: `DirectMovieRegisterApi` |
| `8023662c` | `DirectMovieApiTranscoderVlcCodingSet` | 96 |  | `GraphFindFilterById`, `IfVlcCodingSet` | via pointer: `DirectMovieRegisterApi` |
| `8023668c` | `DirectMovieApiTranscoderSetZeroCoeff` | 88 |  | `GraphFindFilterById`, `IfAcCrop` | via pointer: `DirectMovieRegisterApi` |
| `802366e4` | `DirectMovieApiTranscoderSetFrameRate` | 60 |  | `GraphFindFilterById`, `IfSetCodecCaptureRate` | via pointer: `DirectMovieRegisterApi` |
| `80236720` | `DirectMovieApiTranscoderSetHrdIgnoreOverflow` | 48 |  | `GraphFindFilterById`, `IfSetCodecHrdIgnoreOverflow` | via pointer: `DirectMovieRegisterApi` |
| `80236750` | `DirectMovieApiTranscoderSetHrdEnable` | 48 |  | `GraphFindFilterById`, `IfSetCodecHrdEnable` | via pointer: `DirectMovieRegisterApi` |
| `80236780` | `DirectMovieApiTranscoderSetHrdInputRate` | 48 |  | `GraphFindFilterById`, `IfSetCodecHrdInputRate` | via pointer: `DirectMovieRegisterApi` |
| `802367b0` | `DirectMovieApiTranscoderSetHrdBufferSize` | 48 |  | `GraphFindFilterById`, `IfSetCodecHrdBufferSize` | via pointer: `DirectMovieRegisterApi` |
| `802367e0` | `DirectMovieApiTranscoderSetUserPath` | 68 |  | `GraphFindFilterById`, `IfSetUserPath` | via pointer: `DirectMovieRegisterApi` |
| `80236824` | `DirectMovieApiTranscoderSetBrcQscaleMax` | 48 |  | `GraphFindFilterById`, `IfSetCodecBrcQscaleMax` | via pointer: `DirectMovieRegisterApi` |
| `80236854` | `DirectMovieApiTranscoderSetBrcQscaleMin` | 48 |  | `GraphFindFilterById`, `IfSetCodecBrcQscaleMin` | via pointer: `DirectMovieRegisterApi` |
| `80236884` | `DirectMovieApiTranscoderEnableIBIorPBISequence` | 48 |  | `GraphFindFilterById`, `IfSetIBIorPBISequenceEnable` | via pointer: `DirectMovieRegisterApi` |
| `802368b4` | `DirectMovieApiTranscoderAllowDuplicateFrame` | 72 |  | `GraphFindFilterById`, `IfSetBrcAllowDuplicate` | via pointer: `DirectMovieRegisterApi` |
| `802368fc` | `DirectMovieApiTranscoderAllowInsert` | 72 |  | `GraphFindFilterById`, `IfSetBrcAllowInsert` | via pointer: `DirectMovieRegisterApi` |
| `80236944` | `Filter` | 1480 | Texts: `VideoOut`, `VideoIn`, `AudioOut` +1. Data: `ulFirstVideoFrame.1`, `bFirstVideoFrame.3`, `bFirstAudioFrame.2` +1 | `memset`, `FilterGetPin`, `FilterIsActive`, `PinReceive`, `PinDeliver` +6 | via pointer: `CreateSyncFilter` |
| `80236f0c` | `CreateSyncFilter` | 216 | Texts: `VideoIn`, `AudioIn`, `VideoOut` +1 | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph` |
| `80236fe4` | `IfSetNearDelta` | 24 |  | — | — |
| `80236ffc` | `IfHandleIoError` | 56 |  | `MediaSampleFreeData`, `FilterSendEvent` | `Filter` |
| `80237034` | `CreateWriterRendererFilter` | 188 | Texts: `WriterFileProtect` | `FilterCreate`, `PinCreate`, `_tx_mutex_create` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateFragmenterGraph`, `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateAudioTranscoderGraph`, `DirectMovieApiCreateTranscoderGraph` +1 |

## DirectMovie/Filters/Renderer/WriterRenderer.c

16 functions, `802370f0` to `80237a5c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802370f0` | `IfSetOutputFormat` | 220 | Calls through a pointer | `PoolFreeEx`, `PoolCallocEx`, `AvGetGuessFormatFn`, `strcpy` | `DirectMovieApiRecorderCapture`, `DirectMovieApiFragmenterCapture`, `DirectMovieApiGStabilizerCapture`, `DirectMovieApiAudioTranscoderCapture`, `DirectMovieApiTranscoderCapture` +1 |
| `802371cc` | `IfAddStream` | 324 |  | `PoolCallocEx`, `PoolGetEx` | `DirectMovieApiRecorderCapture`, `DirectMovieApiFragmenterCapture`, `DirectMovieApiGStabilizerCapture`, `DirectMovieApiAudioTranscoderCapture`, `DirectMovieApiTranscoderCapture` +1 |
| `80237310` | `IfRemoveStream` | 176 |  | `PoolFreeEx` | `DirectMovieApiRecorderCapture`, `DirectMovieApiFragmenterCapture`, `DirectMovieApiGStabilizerCapture`, `DirectMovieApiAudioTranscoderCapture`, `DirectMovieApiTranscoderCapture` +1 |
| `802373c0` | `IfUpdateStream` | 104 |  | — | `GraphProc`, `RecorderCaptureStop`, `GraphProc`, `GraphProc`, `GraphProc` +1 |
| `80237428` | `IfOpenFile` | 412 | Calls through a pointer | `_tx_mutex_get`, `_tx_mutex_put`, `AvGetSetParametersFn`, `AvGetUrlFOpenFn`, `AvGetGetCustomTagInfoFn` +2 | `DirectMovieApiRecorderCapture`, `DirectMovieApiFragmenterCapture`, `DirectMovieApiGStabilizerCapture`, `DirectMovieApiAudioTranscoderCapture`, `DirectMovieApiTranscoderCapture` +1 |
| `802375c4` | `IfCloseFile` | 268 | Calls through a pointer | `_tx_mutex_get`, `AvGetUrlFOpenFn`, `_tx_mutex_put`, `AvGetWriteTrailerFn`, `AvGetUrlFCloseFn` | `GraphProc`, `RecorderCaptureStop`, `GraphProc`, `GraphProc`, `GraphProc` +2 |
| `802376d0` | `IfSetFreeSpaceThreshold` | 24 |  | — | `DirectMovieApiRecorderSetFreeSpace`, `DirectMovieApiFragmenterSetFreeSpace` |
| `802376e8` | `IfSetMaxFileSizeThreshold` | 24 |  | — | `DirectMovieApiRecorderSetMaxFileSize`, `DirectMovieApiFragmenterSetMaxFileSize` |
| `80237700` | `IfSetBitrateControl` | 24 |  | — | `DirectMovieApiAudioTranscoderSetWriterB…` |
| `80237718` | `IfGetBurstEnabled` | 84 |  | `_tx_mutex_get`, `_tx_mutex_put` | — |
| `8023776c` | `IfBurstsEnable` | 180 |  | `_tx_mutex_get`, `_tx_mutex_put`, `_tx_thread_suspend_api`, `_tx_thread_identify` | `DirectMovieApiRecorderBurstEnable`, `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateFragmenterGraph`, `DirectMovieApiCreateGStabilizerGraph`, `Filter` +3 |
| `80237820` | `IfCloseFileOnPause` | 104 | Calls through a pointer | `AvGetUrlFCloseFn` | `GraphProc`, `IfReopenFile` |
| `80237888` | `IfOpenFileOnResume` | 268 | Calls through a pointer | `_tx_mutex_get`, `AvGetUrlFOpenFn`, `AvGetUrlFSeekEndFn`, `_tx_mutex_put` | `DirectMovieApiRecorderCaptureResume`, `IfReopenFile` |
| `80237994` | `IfReopenFile` | 84 |  | `IfCloseFileOnPause`, `IfOpenFileOnResume` | `Filter` |
| `802379e8` | `IfGetTotalFramesNumber` | 116 | Data: `uiTotalFramesNumber.0` | `AvGetGetTotalWrittenVideoFramesNumberFn` | `Filter` |
| `80237a5c` | `Filter` | 2116 | Texts: `Msg : EC_APP_MAX_FILESIZE`. Data: `uiCalibrationVideo`, `uiCalibrationAudio` | `memset`, `FilterIsActive`, `_tx_mutex_get`, `_tx_mutex_put`, `PinReceive` +19 | via pointer: `CreateWriterRendererFilter` |

## Between DirectMovie/Filters/Renderer/WriterRenderer.c and DirectMovie/Filters/Transform/VideoDecompressor.c

6 functions, `802382a0` to `802383bc`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802382a0` | `IfSetMaxGopSize` | 28 |  | — | `DirectMovieApiRecorderSetGopSize` |
| `802382bc` | `IfSetReportRecordTime` | 28 |  | — | `DirectMovieApiRecorderSetReportRecordTi…` |
| `802382d8` | `IfSetWriterMpeg4SyntaxElements` | 32 |  | — | `DirectMovieApiRecorderSetMpeg4SyntaxEle…`, `DirectMovieApiFragmenterCapture` |
| `802382f8` | `IfSetWriterUserAtom` | 24 |  | — | `DirectMovieApiRecorderSetUserAtom`, `DirectMovieApiFragmenterCapture` |
| `80238310` | `CreateVideoDecompressorFilter` | 172 | Texts: `Out` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateTranscoderGraph`, `DirectMovieApiCreatePlayerGraph` |
| `802383bc` | `CodecRecover` | 104 |  | `CguUnitSetEnabled` | `Filter` |

## DirectMovie/Filters/Transform/VideoDecompressor.c

2 functions, `80238424` to `802389d0`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80238424` | `Filter` | 1452 | Texts: `[VD] - Start`, `[VD] - Stop` | `MediaSampleInit`, `FilterIsActive`, `PinReceive`, `PoolFreeEx`, `FilterSendEvent` +9 | via pointer: `CreateVideoDecompressorFilter` |
| `802389d0` | `DecompressorPrivateFilterDestroy` | 256 | Calls through a pointer | `FilterSendEvent`, `PinDestroy`, `AvGetCodecDecoderMutexGetFn`, `_tx_thread_wait_abort`, `AvGetCodecDecoderMutexPutFn` +6 | via pointer: `CreateVideoDecompressorFilter` |

## Between DirectMovie/Filters/Transform/VideoDecompressor.c and DirectMovie/Graphs/Player.c

10 functions, `80238ad0` to `80239b58`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80238ad0` | `IfVideoDecResetLastFrameEOS` | 8 |  | — | `IfReaderFlushOldMessages` |
| `80238ad8` | `RunIfReady` | 280 |  | `FilterRun`, `GraphSendEvent` | `GraphProc`, `DirectMovieApiPlayerRun` |
| `80238bf0` | `GraphProc` | 1836 | Calls through a pointer | `RunIfReady`, `GraphGetUserData`, `FilterGetId`, `FilterSendEvent`, `FilterFindPinByIndex` +10 | via pointer: `DirectMovieApiCreatePlayerGraph` |
| `8023931c` | `ChannelActive` | 296 |  | `GraphFindFilterById`, `FilterFindPinByIndex`, `PinGetMediaType`, `FilterGetPinCount`, `PinActive` | `DirectMovieApiPlayerPlay`, `DirectMovieApiPlayerSetMode` |
| `80239444` | `ChannelInactive` | 316 |  | `GraphFindFilterById`, `FilterFindPinByIndex`, `PinGetMediaType`, `FilterGetPinCount`, `FilterPause` +1 | `DirectMovieApiPlayerPlay`, `DirectMovieApiPlayerSetMode` |
| `80239580` | `DirectMovieApiCreatePlayerGraph` | 844 | Texts: `Main`, `Player`, `PlayerMutex` +9. Data: `hGlobalPool` | `SmdbModePhaseToId`, `SmdbSwitchToSlotMac`, `GraphCreate`, `GraphGetUserData`, `_tx_mutex_create` +20 | via pointer: `DirectMovieRegisterApi` |
| `802398cc` | `DirectMovieApiPlayerPause` | 288 |  | `GraphFindFilterById`, `GraphPause`, `IfFreezeDisplayLayer`, `IfAudioPause`, `GraphSendEvent` +1 | via pointer: `DirectMovieRegisterApi` |
| `802399ec` | `DirectMovieApiPlayerStop` | 232 |  | `GraphFindFilterById`, `GraphStop`, `_tx_event_flags_get`, `IfFlushDisplayLayer`, `IfUnfreezeDisplayLayer` +1 | via pointer: `DirectMovieRegisterApi` |
| `80239ad4` | `DirectMovieApiPlayerDestroy` | 132 |  | `_tx_event_flags_delete`, `_tx_mutex_delete`, `GraphDestroy`, `PoolDestroy` | via pointer: `DirectMovieRegisterApi` |
| `80239b58` | `DirectMovieApiPlayerSetFileName` | 444 |  | `GraphFindFilterById`, `IfSetInputFile`, `IfGetStreamCodec`, `IfSetCodecOptimizationLevel`, `IfCloseCodec` +6 | via pointer: `DirectMovieRegisterApi` |

## DirectMovie/Graphs/Player.c

1 function, `80239d14` to `80239d14`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80239d14` | `DirectMovieApiPlayerPlay` | 940 |  | `GraphFindFilterById`, `IfGetStreamCodec`, `ChannelInactive`, `IfGetStreamTimeLength`, `PoolCreateEx` +8 | via pointer: `DirectMovieRegisterApi` |

## Between DirectMovie/Graphs/Player.c and DirectMovie/Filters/Source/ReaderSource.c

47 functions, `8023a0c0` to `8023c3d8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8023a0c0` | `PlayerSeek` | 436 |  | `GraphFindFilterById`, `IfCleanPreviousPlayDirection`, `IfSeek`, `IfReaderFlushOldMessages`, `IfGetDisplayTimestamp` +4 | `DirectMovieApiPlayerGoToTime` |
| `8023a274` | `DirectMovieApiPlayerGoToTime` | 68 |  | `PlayerSeek` | via pointer: `DirectMovieRegisterApi` |
| `8023a2b8` | `DirectMovieApiPlayerSetFFRate` | 140 |  | `GraphFindFilterById`, `IfSetFFRate`, `GraphSendEvent` | via pointer: `DirectMovieRegisterApi` |
| `8023a344` | `PlayerSetDuration` | 112 |  | `GraphFindFilterById`, `IfSetDuration` | — |
| `8023a3b4` | `DirectMovieApiPlayerBufferingControl` | 148 |  | `FilterGetType`, `FilterSetBufferControl` | via pointer: `DirectMovieRegisterApi` |
| `8023a448` | `DirectMovieApiPlayerSetSyncThreshold` | 24 |  | — | via pointer: `DirectMovieRegisterApi` |
| `8023a460` | `PlayerGetStepType` | 104 | Calls through a pointer | — | `DirectMovieApiPlayerStep` |
| `8023a4c8` | `PlayerStreamOn` | 156 |  | `GraphFindFilterById`, `IfSetDisplayOn`, `IfSetAudioOn` | — |
| `8023a564` | `DirectMovieApiPlayerSetRate` | 32 |  | — | via pointer: `DirectMovieRegisterApi` |
| `8023a584` | `DirectMovieApiPlayerSubclass` | 36 |  | `GraphSubclass` | via pointer: `DirectMovieRegisterApi` |
| `8023a5a8` | `DirectMovieApiPlayerSetScale` | 128 |  | `GraphFindFilterById`, `IfSetScalerSize` | via pointer: `DirectMovieRegisterApi` |
| `8023a628` | `DirectMovieApiPlayerZoom` | 152 |  | `GraphFindFilterById`, `IfSetScalerWindow` | via pointer: `DirectMovieRegisterApi` |
| `8023a6c0` | `DirectMovieApiPlayerSetDisplayWindow` | 112 |  | `GraphFindFilterById`, `IfSetDisplayWindow` | via pointer: `DirectMovieRegisterApi` |
| `8023a730` | `DirectMovieApiPlayerDump` | 664 | Texts: `UNKNOWN`, `PLAYER_STATE_CREATED`, `Player user state %s` +5 | `Printf_B`, `GraphFindFilterById`, `FilterDump`, `FilterFindPinByIndex`, `PinDump` +1 | via pointer: `DirectMovieRegisterApi` |
| `8023a9c8` | `DirectMovieApiPlayerGetFramesNumber` | 48 |  | `GraphFindFilterById`, `IfReaderSourceGetTotalFramesNumber` | via pointer: `DirectMovieRegisterApi` |
| `8023a9f8` | `DirectMovieApiPlayerSetHistorySize` | 8 | Empty: does nothing | — | via pointer: `DirectMovieRegisterApi` |
| `8023aa00` | `DirectMovieApiPlayerGetCurrentFrame` | 184 |  | `GraphFindFilterById`, `IfGetFrameRate`, `IfGetCurrentFrameTimestamp`, `__divdi3`, `__udivdi3` | via pointer: `DirectMovieRegisterApi` |
| `8023aab8` | `IsPlayerModeChanged` | 132 |  | `GraphFindFilterById`, `IfReaderGetRate` | `DirectMovieApiPlayerSetMode` |
| `8023ab3c` | `PlayerIsFlushNeeded` | 220 |  | `GraphFindFilterById`, `IfReaderGetRate` | `PlayerSetPlaybackState` |
| `8023ac18` | `PlayerSetPlaybackState` | 948 | Texts: `*** %d -> %d`, `*** renderer: %d, display: %d` | `GraphFindFilterById`, `IfGetStreamId`, `Printf_B`, `PlayerIsFlushNeeded`, `IfGetDisplayTimestamp` +8 | `DirectMovieApiPlayerStep`, `DirectMovieApiPlayerSetMode`, `DirectMovieApiPlayerRun` |
| `8023afcc` | `DirectMovieApiPlayerStep` | 256 |  | `GraphFindFilterById`, `PlayerGetStepType`, `PlayerSetPlaybackState`, `IfUnfreezeDisplayLayer`, `FilterPause` +1 | via pointer: `DirectMovieRegisterApi` |
| `8023b0cc` | `DirectMovieApiPlayerSetMode` | 688 | Data: `ulDefaultDuration` | `GraphFindFilterById`, `IsPlayerModeChanged`, `IfGetStreamCodec`, `IfSetRateControl`, `IfAudioMute` +7 | via pointer: `DirectMovieRegisterApi` |
| `8023b37c` | `DirectMovieApiPlayerRun` | 540 | Calls through a pointer | `GraphSendEvent`, `GraphFindFilterById`, `IfUnfreezeDisplayLayer`, `IfAudioResume`, `RunIfReady` +2 | via pointer: `DirectMovieRegisterApi` |
| `8023b598` | `DirectMovieApiPlayerGetMovieHandle` | 52 |  | `GraphFindFilterById`, `IfReaderGetMovieHandle` | via pointer: `DirectMovieRegisterApi` |
| `8023b5cc` | `DirectMovieApiPlayerSetPlaybackMode` | 12 |  | — | via pointer: `DirectMovieRegisterApi` |
| `8023b5d8` | `DirectMovieApiPlayerGetFrameDimensions` | 108 |  | `GraphFindFilterById`, `IfGetStreamCodec` | via pointer: `DirectMovieRegisterApi` |
| `8023b644` | `DirectMovieApiPlayerSetOptimizationLevel` | 16 |  | — | via pointer: `DirectMovieRegisterApi` |
| `8023b654` | `DirectMovieApiPlayerSetRewSendPlayComplete` | 48 |  | `GraphFindFilterById`, `IfSetRewSendPlayComplete` | via pointer: `DirectMovieRegisterApi` |
| `8023b684` | `DirectMovieApiPlayerSetIpbSendFlag` | 52 |  | `GraphFindFilterById`, `IfSetDisplayFlags` | via pointer: `DirectMovieRegisterApi` |
| `8023b6b8` | `PlayerSetDisplayBufferKeep` | 48 |  | `GraphFindFilterById`, `IfSetDisplayBufferKeep` | `BrowseMpeg4End`, `BrowseMpeg4AbortThread` |
| `8023b6e8` | `PlayerSetErrorHandler` | 116 |  | `GraphFindFilterById`, `IfSetCodecErrorHandler` | `BrowseMpeg4Main` |
| `8023b75c` | `PlayerDisableDecoding` | 116 |  | `GraphFindFilterById`, `IfCodecDisable` | `BrowseMpeg4ErrorHandler` |
| `8023b7d0` | `DirectMovieApiPlayerSetAutoSeek` | 20 |  | — | via pointer: `DirectMovieRegisterApi` |
| `8023b7e4` | `DirectMovieApiPlayerSetStartFromEnd` | 32 |  | `GraphFindFilterById`, `IfSetReaderStartFromEnd` | via pointer: `DirectMovieRegisterApi` |
| `8023b804` | `Filter` | 280 |  | `memset`, `FilterIsActive`, `PinReceive`, `MediaSampleClone`, `PinDeliver` +2 | via pointer: `CreateSmartTeeFilter` |
| `8023b91c` | `CreateSmartTeeFilter` | 208 | Texts: `Out1`, `Out2`, `Out3` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateTranscoderGraph` |
| `8023b9ec` | `GraphProc` | 256 | Texts: `IfCloseFile` | `GraphDumpEvent`, `FilterGetId`, `GraphFindFilterById`, `IfGetCodec`, `IfUpdateStream` +5 | via pointer: `DirectMovieApiCreateTapeRecorderGraph` |
| `8023baec` | `DirectMovieApiCreateTapeRecorderGraph` | 252 | Texts: `TapeRecorder`, `Mic`, `Compressor` +1. Data: `hGlobalPool` | `AudioQuery`, `GraphCreate`, `CreateMicrophoneSourceFilter`, `CreateAudioCompressorFilter`, `CreateWriterRendererFilter` +4 | via pointer: `DirectMovieRegisterApi` |
| `8023bbe8` | `DirectMovieApiTapeRecorderCapture` | 1188 | Texts: `IfSetOutputFormat Failed`, `wmv`, `mp2` +7 | `GraphFindFilterById`, `IfRemoveStream`, `IfSetOutputFormat`, `IfSetCaptureAudioCodecId`, `strcmp` +19 | via pointer: `DirectMovieRegisterApi` |
| `8023c08c` | `DirectMovieApiTapeRecorderDestroy` | 40 |  | `GraphDestroy` | via pointer: `DirectMovieRegisterApi` |
| `8023c0b4` | `DirectMovieApiTapeRecorderRun` | 36 |  | `GraphRun` | via pointer: `DirectMovieRegisterApi` |
| `8023c0d8` | `DirectMovieApiTapeRecorderSetAudioChannels` | 84 |  | `GraphFindFilterById`, `IfSetCaptureAudioChannels`, `IfSetCodecChannels` | via pointer: `DirectMovieRegisterApi` |
| `8023c12c` | `DirectMovieApiTapeRecorderSetAudioRate` | 84 |  | `GraphFindFilterById`, `IfSetCaptureAudioRate`, `IfSetCodecSampleRate` | via pointer: `DirectMovieRegisterApi` |
| `8023c180` | `TapeRecorderSetAudioSamplesPerFrame` | 48 |  | `GraphFindFilterById`, `IfSetCaptureAudioSamplesPerFrame` | — |
| `8023c1b0` | `Filter` | 372 |  | `memset`, `FilterIsActive`, `PinReceive`, `PinDeliver`, `FilterNotifyAbort` +4 | via pointer: `CreateSelectiveSmartTeeFilter` |
| `8023c324` | `CreateSelectiveSmartTeeFilter` | 180 | Texts: `Out1`, `Out2` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph` |
| `8023c3d8` | `ReaderPerformSeek` | 216 | Calls through a pointer | `AvGetReadSeekFn`, `AvGetReadSeekIdxFn` | `Filter` |

## DirectMovie/Filters/Source/ReaderSource.c

21 functions, `8023c4b0` to `8023cd54`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8023c4b0` | `ProcessKeyFrame` | 400 |  | `PoolFreeEx` | `Filter` |
| `8023c640` | `IfCloseInputFile` | 120 | Texts: `Closing file %s` | `Printf_B`, `AvGetCloseInputFileFn` | `IfSetInputFile` |
| `8023c6b8` | `IfSetInputFile` | 148 | Texts: `IfSetInputFile %s` | `Printf_B`, `AvGetOpenInputFileFn`, `IfCloseInputFile` | `DirectMovieApiAudioPlayerSetFileName`, `DirectMovieApiFragmenterSetFileName`, `DirectMovieApiGStabilizerSetFileName`, `DirectMovieApiAudioTranscoderSetFileName`, `DirectMovieApiTranscoderSetFileName` +2 |
| `8023c74c` | `IfGetStreamCodec` | 72 |  | — | `DirectMovieApiAudioPlayerSetFileName`, `DirectMovieApiFragmenterCapture`, `DirectMovieApiGStabilizerSetFileName`, `DirectMovieApiGStabilizerCapture`, `DirectMovieApiAudioTranscoderCapture` +7 |
| `8023c794` | `IfGetStreamTimeLength` | 84 |  | — | `DirectMovieApiPlayerPlay` |
| `8023c7e8` | `IfUpdateStreamCodec` | 112 |  | — | `DirectMovieApiGStabilizerSetInputFrameS…`, `DirectMovieApiTranscoderSetInputFrameSi…` |
| `8023c858` | `IfGetStreamId` | 76 |  | — | `PlayerSetPlaybackState` |
| `8023c8a4` | `IfStartRead` | 96 |  | `FilterDeliverNewSegment` | `DirectMovieApiAudioPlayerPlay`, `DirectMovieApiFragmenterCapture`, `DirectMovieApiGStabilizerCapture`, `DirectMovieApiAudioTranscoderCapture`, `DirectMovieApiTranscoderCapture` +1 |
| `8023c904` | `IfSetDuration` | 24 |  | — | `DirectMovieApiCreatePlayerGraph`, `PlayerSetDuration`, `DirectMovieApiPlayerSetMode` |
| `8023c91c` | `IfReaderSourceGetTotalFramesNumber` | 84 | Calls through a pointer | `AvGetGetTotalPresentVideoFramesNumberFn` | `DirectMovieApiPlayerGetFramesNumber` |
| `8023c970` | `IfReaderFlushOldMessages` | 104 |  | `IfVideoDecResetLastFrameEOS`, `FilterDeliverNewSegment`, `FilterSendEvent` | `PlayerSeek`, `IfSetReadMode` |
| `8023c9d8` | `IfGetFrameRate` | 76 |  | — | `DirectMovieApiPlayerGetCurrentFrame` |
| `8023ca24` | `IfReaderGetRate` | 8 |  | — | `IsPlayerModeChanged`, `PlayerIsFlushNeeded` |
| `8023ca2c` | `IfReaderGetMovieHandle` | 16 |  | — | `DirectMovieApiPlayerGetMovieHandle` |
| `8023ca3c` | `ReaderSourceLock` | 36 |  | `_tx_mutex_get` | `ResetFilter`, `IfSetReadMode`, `IfSeek`, `CreateReaderSourceFilter`, `Filter` |
| `8023ca60` | `ReaderSourceUnlock` | 32 |  | `_tx_mutex_put` | `ResetFilter`, `IfSetReadMode`, `IfSeek`, `CreateReaderSourceFilter`, `Filter` |
| `8023ca80` | `ResetFilter` | 88 |  | `ReaderSourceLock`, `ReaderSourceUnlock` | `IfSetReadMode`, `CreateReaderSourceFilter` |
| `8023cad8` | `IfSetReadMode` | 292 | Calls through a pointer | `ReaderSourceLock`, `IfReaderFlushOldMessages`, `ResetFilter`, `ReaderSourceUnlock` | `PlayerSetPlaybackState` |
| `8023cbfc` | `IfSeek` | 148 |  | `ReaderSourceLock`, `ReaderSourceUnlock` | `DirectMovieApiAudioPlayerGoToTime`, `DirectMovieApiFragmenterCapture`, `PlayerSeek`, `Filter` |
| `8023cc90` | `CreateReaderSourceFilter` | 196 | Texts: `Out`, `ReaderSource` | `FilterCreate`, `PinCreate`, `_tx_mutex_create`, `ReaderSourceLock`, `ReaderSourceUnlock` +1 | `DirectMovieApiCreateAudioPlayerGraph`, `DirectMovieApiCreateFragmenterGraph`, `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateAudioTranscoderGraph`, `DirectMovieApiCreateTranscoderGraph` +1 |
| `8023cd54` | `Filter` | 1512 | Texts: `AvPacketRead < 0`, `Failed assertion '%s' at line %d of '%s'.`, `( psCodecContext->frame_rate_base != 0 ) && ( ps…` +1. Data: `hGlobalPool` | `memset`, `MediaSampleInit`, `FilterStop`, `PoolFreeEx`, `FilterIsActive` +18 | via pointer: `CreateReaderSourceFilter` |

## Between DirectMovie/Filters/Source/ReaderSource.c and DirectMovie/Filters/Transform/AudioCompressor.c

6 functions, `8023d33c` to `8023d44c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8023d33c` | `IfReaderSetVideoDecompressorHandle` | 8 |  | — | `DirectMovieApiCreatePlayerGraph` |
| `8023d344` | `IfSetPlayerStepping` | 8 |  | — | `DirectMovieApiCreatePlayerGraph` |
| `8023d34c` | `IfSetReaderStartFromEnd` | 12 |  | — | `DirectMovieApiPlayerSetStartFromEnd` |
| `8023d358` | `IfGetReaderUserAtom` | 28 |  | — | `DirectMovieApiFragmenterCapture` |
| `8023d374` | `Filter` | 216 |  | `memset`, `FilterIsActive`, `PinReceive`, `PinDeliver`, `FilterNotifyAbort` +1 | via pointer: `CreateBitstreamPostprocessorFilter` |
| `8023d44c` | `CreateBitstreamPostprocessorFilter` | 156 | Texts: `Out` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateTranscoderGraph` |

## DirectMovie/Filters/Transform/AudioCompressor.c

2 functions, `8023d4e8` to `8023d5b4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8023d4e8` | `AudioAllocCodecSampleBuffer` | 204 |  | `IsNeedConvert`, `PoolAllocEx` | `Filter` |
| `8023d5b4` | `AudioCompressFrame` | 216 | Calls through a pointer | `IsNeedConvert`, `AvGetCodecEncodeAudioFn`, `PoolReallocEx`, `memcpy` | `Filter` |

## Between DirectMovie/Filters/Transform/AudioCompressor.c and DirectMovie/Filters/Transform/DcFilter.c

3 functions, `8023d68c` to `8023db30`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8023d68c` | `Filter` | 984 | Data: `uiErasesound` | `MediaSampleInit`, `FilterIsActive`, `PinReceive`, `AudioAllocCodecSampleBuffer`, `AudioCompressFrame` +10 | via pointer: `CreateAudioCompressorFilter` |
| `8023da64` | `CreateAudioCompressorFilter` | 204 | Texts: `Out` | `FilterCreate`, `PinCreate`, `AvGetCodecGetContextDefaultsFn` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateAudioTranscoderGraph`, `DirectMovieApiCreateTapeRecorderGraph` |
| `8023db30` | `IfSetPacketSize` | 24 |  | — | `DirectMovieApiRecorderCapture`, `DirectMovieApiAudioTranscoderCapture`, `DirectMovieApiTapeRecorderCapture` |

## DirectMovie/Filters/Transform/DcFilter.c

1 function, `8023db48` to `8023db48`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8023db48` | `Filter` | 520 | Data: `hGlobalPool` | `memset`, `FilterIsActive`, `PinReceive`, `PoolAllocEx`, `CPU_FlushDCacheRegion` +3 | via pointer: `CreateDcFilter` |

## Between DirectMovie/Filters/Transform/DcFilter.c and DirectMovie/Filters/Renderer/VideoRenderer.c

6 functions, `8023dd50` to `8023ea50`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8023dd50` | `CreateDcFilter` | 152 | Texts: `Out` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateGStabilizerGraph` |
| `8023dde8` | `IfSetDcWindow` | 40 |  | — | `DirectMovieApiRecorderSetFrameSize` |
| `8023de10` | `Filter` | 212 |  | `memset`, `FilterIsActive`, `PinReceive`, `MediaSampleFreeData`, `FilterNotifyAbort` +1 | via pointer: `CreateNullRendererFilter` |
| `8023dee4` | `CreateNullRendererFilter` | 120 |  | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateAudioTranscoderGraph`, `DirectMovieApiCreateTranscoderGraph` |
| `8023df5c` | `DirectMovieRegisterApi` | 2804 | Data: `gpDirectMovieApiGraphDestroy`, `gpDirectMovieApiGraphRun`, `gpDirectMovieApiGraphStop` +172 | — | `DirectMovieRegister` |
| `8023ea50` | `VideoNotify` | 120 |  | `__udivdi3`, `FilterSendEvent` | via pointer: `Filter` |

## DirectMovie/Filters/Renderer/VideoRenderer.c

1 function, `8023eac8` to `8023eac8`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8023eac8` | `Filter` | 3240 | Texts: `MPEG unable to perform Seamless Transition` | `LayerGetHandle`, `DisplayGetCaps`, `memset`, `LayerQueueCreate`, `LayerQueueEnable` +27 | via pointer: `CreateVideoRendererFilter` |

## Between DirectMovie/Filters/Renderer/VideoRenderer.c and DirectMovie/Filters/Renderer/AudioRenderer.c

21 functions, `8023f770` to `8023fd98`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8023f770` | `CreateVideoRendererFilter` | 188 |  | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateTranscoderGraph`, `DirectMovieApiCreatePlayerGraph`, `DirectMovieApiCreateLiveGraph` |
| `8023f82c` | `IfSetDisplayClipWindow` | 40 |  | — | `DirectMovieApiCreatePlayerGraph`, `DirectMovieApiCreateLiveGraph` |
| `8023f854` | `IfSetWindowPos` | 168 |  | — | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateTranscoderGraph`, `DirectMovieApiCreatePlayerGraph`, `IfSetDisplayWindow` +2 |
| `8023f8fc` | `IfSetDisplayWindow` | 352 |  | `IfSetWindowPos`, `DisplayGetCaps` | `DirectMovieApiRecorderSetDisplayWindow`, `DirectMovieApiPlayerSetDisplayWindow` |
| `8023fa5c` | `IfSetDisplayOn` | 68 |  | `IfSetWindowPos` | `PlayerStreamOn` |
| `8023faa0` | `IfStep` | 40 |  | `FilterRun` | `PlayerSeek`, `DirectMovieApiPlayerStep` |
| `8023fac8` | `IfSetDisplayFlags` | 68 |  | — | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreatePlayerGraph`, `DirectMovieApiPlayerSetIpbSendFlag` |
| `8023fb0c` | `IfGetQueueSize` | 12 |  | — | `DirectMovieApiPlayerPlay` |
| `8023fb18` | `IfGetDisplayTimestamp` | 104 |  | `LayerGetHandle`, `LayerQueueFreeze`, `LayerGetTimeStamp`, `LayerQueueFlush`, `LayerResetFrameDuration` | `PlayerSeek`, `PlayerSetPlaybackState` |
| `8023fb80` | `IfSetBackwardsPlayback` | 36 |  | — | — |
| `8023fba4` | `IsValidSampleToPlayNow` | 300 |  | — | — |
| `8023fcd0` | `IfFreezeDisplayLayer` | 36 |  | `LayerGetHandle`, `LayerQueueRequestFreeze` | `DirectMovieApiPlayerPause` |
| `8023fcf4` | `IfUnfreezeDisplayLayer` | 36 |  | `LayerGetHandle`, `LayerQueueResume` | `DirectMovieApiPlayerStop`, `PlayerSeek`, `DirectMovieApiPlayerStep`, `DirectMovieApiPlayerRun` |
| `8023fd18` | `IfFlushDisplayLayer` | 36 |  | `LayerGetHandle`, `LayerQueueFlush` | `DirectMovieApiPlayerStop` |
| `8023fd3c` | `IfCleanPreviousPlayDirection` | 12 |  | — | `PlayerSeek` |
| `8023fd48` | `IfSetRateControl` | 8 |  | — | `DirectMovieApiPlayerSetMode` |
| `8023fd50` | `IfSetFFRate` | 24 |  | — | `DirectMovieApiCreatePlayerGraph`, `DirectMovieApiPlayerSetFFRate` |
| `8023fd68` | `IfGetCurrentFrameTimestamp` | 32 |  | `LayerGetHandle`, `LayerGetTimeStamp` | `DirectMovieApiPlayerGetCurrentFrame` |
| `8023fd88` | `IfSetRewSendPlayComplete` | 8 |  | — | `DirectMovieApiPlayerSetRewSendPlayCompl…` |
| `8023fd90` | `IfSetDisplayBufferKeep` | 8 |  | — | `PlayerSetDisplayBufferKeep` |
| `8023fd98` | `IfSetFileFrameRate` | 28 |  | — | `DirectMovieApiRecorderSetCaptureRate` |

## DirectMovie/Filters/Renderer/AudioRenderer.c

1 function, `8023fdb4` to `8023fdb4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8023fdb4` | `Filter` | 884 |  | `memset`, `FilterIsActive`, `PinReceive`, `AudioResume`, `AudioStop` +12 | via pointer: `CreateAudioRendererFilter` |

## Between DirectMovie/Filters/Renderer/AudioRenderer.c and DirectMovie/Filters/Transform/VideoCompressor.c

19 functions, `80240128` to `80240e10`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80240128` | `CreateAudioRendererFilter` | 128 |  | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateAudioPlayerGraph`, `DirectMovieApiCreatePlayerGraph` |
| `802401a8` | `IfSetAudioOn` | 28 |  | — | `PlayerStreamOn` |
| `802401c4` | `IfAudioMute` | 32 | Short; only call is to `AudioMute` | `AudioMute` | `DirectMovieApiPlayerSetMode` |
| `802401e4` | `IfAudioPause` | 28 | Short; only call is to `AudioPause` | `AudioPause` | `DirectMovieApiPlayerPause` |
| `80240200` | `IfAudioResume` | 28 | Short; only call is to `AudioResume` | `AudioResume` | `DirectMovieApiPlayerRun` |
| `8024021c` | `IfAudioQueueFlush` | 28 | Short; only call is to `AudioQueueFlush` | `AudioQueueFlush` | `DirectMovieApiPlayerStop`, `DirectMovieApiPlayerSetMode` |
| `80240238` | `IfAudioSetCodecId` | 24 |  | — | `DirectMovieApiPlayerSetFileName` |
| `80240250` | `PlaybackControllerFlagsSet` | 16 | Short; only call is to `_tx_event_flags_set` | `_tx_event_flags_set` | `Filter`, `PlaybackControllerSynchronize` |
| `80240260` | `PlaybackControllerFlagsClr` | 20 | Short; only call is to `_tx_event_flags_set` | `_tx_event_flags_set` | `Filter`, `PlaybackControllerSynchronize` |
| `80240274` | `PlaybackControllerFlagCheck` | 48 | Short; only call is to `_tx_event_flags_get` | `_tx_event_flags_get` | `Filter` |
| `802402a4` | `Filter` | 1584 |  | `memset`, `PinGetMediaType`, `_tx_event_flags_set`, `FilterIsActive`, `PlaybackControllerFlagsClr` +10 | via pointer: `CreatePlaybackControllerFilter` |
| `802408d4` | `CreatePlaybackControllerFilter` | 248 | Texts: `Creating PlaybackController`, `AIn`, `AOut` +2 | `Printf_B`, `FilterCreate`, `PinCreate` | `DirectMovieApiCreatePlayerGraph` |
| `802409cc` | `PlaybackControllerSynchronize` | 316 |  | `FilterPause`, `_tx_event_flags_get`, `_tx_event_flags_set`, `PlaybackControllerFlagsClr`, `PlaybackControllerFlagsSet` +1 | `PlayerSetPlaybackState` |
| `80240b08` | `PlaybackControllerWaitQueuesFull` | 72 |  | `_tx_event_flags_get` | — |
| `80240b50` | `Filter` | 524 | Calls through a pointer | `memset`, `FilterIsActive`, `PinReceive`, `PinDeliver`, `FilterNotifyAbort` +2 | via pointer: `CreateHceManipFilter` |
| `80240d5c` | `CreateHceManipFilter` | 164 | Texts: `Out` | `FilterCreate`, `PinCreate` | `CreateHceRawManipFilter`, `CreateHceYuvManipFilter` |
| `80240e00` | `CreateHceRawManipFilter` | 8 | Short; only call is to `CreateHceManipFilter` | `CreateHceManipFilter` | `DirectMovieApiCreateRecorderGraph` |
| `80240e08` | `CreateHceYuvManipFilter` | 8 | Short; only call is to `CreateHceManipFilter` | `CreateHceManipFilter` | `DirectMovieApiCreateRecorderGraph` |
| `80240e10` | `FilterDefault` | 172 | Calls through a pointer | `AvGetCodecGetContextDefaultsFn` | `CreateVideoCompressorFilter`, `IfResetMpegCodec` |

## DirectMovie/Filters/Transform/VideoCompressor.c

1 function, `80240ebc` to `80240ebc`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80240ebc` | `Filter` | 1548 | Texts: `[VC] - Start`, `[VC] - Stop`, `Failed assertion '%s' at line %d of '%s'.` +2 | `MediaSampleInit`, `AvGetCodecAllocFrameFn`, `FilterIsActive`, `PinReceive`, `PoolAllocEx` +13 | via pointer: `CreateVideoCompressorFilter` |

## Between DirectMovie/Filters/Transform/VideoCompressor.c and DirectMovie/Engine/Pin.c

5 functions, `802414c8` to `802416b8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802414c8` | `CreateVideoCompressorFilter` | 160 | Texts: `Out` | `FilterCreate`, `PinCreate`, `FilterDefault` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateTranscoderGraph` |
| `80241568` | `IfResetMpegCodec` | 8 | Short; only call is to `FilterDefault` | `FilterDefault` | — |
| `80241570` | `GraphProc` | 8 | Always returns 0 | — | via pointer: `DirectMovieApiCreateLiveGraph` |
| `80241578` | `DirectMovieApiCreateLiveGraph` | 320 | Texts: `Live`, `SensorSource`, `Scaler` +1. Data: `sSlotMachine` | `DcuSlotMachineLoad`, `GraphCreate`, `CreateSensorSourceFilter`, `CreateScalerFilter`, `CreateVideoRendererFilter` +6 | via pointer: `DirectMovieRegisterApi` |
| `802416b8` | `LiveSetCrop` | 96 |  | `GraphFindFilterById`, `IfSetScalerWindow` | — |

## DirectMovie/Engine/Pin.c

6 functions, `80241718` to `80241bc0`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80241718` | `PinCreate` | 292 |  | `PoolCallocEx` | `CreateLrmeFilter`, `CreateBrcFilter`, `CreateTypeFilter`, `CreateSnapshotTakerFilter`, `CreateStabilizerFilter` +25 |
| `8024183c` | `PinConnectSize` | 376 |  | `PoolAllocEx`, `_tx_queue_create` | `FilterConnectSize`, `PinConnect` |
| `802419b4` | `PinConnect` | 28 | Short; only call is to `PinConnectSize` | `PinConnectSize` | — |
| `802419d0` | `PinReconnect` | 284 | Texts: `PinQueue` | `_tx_queue_delete`, `PoolFreeEx`, `PoolAllocEx`, `_tx_queue_create` | — |
| `80241aec` | `PinDisconnect` | 212 |  | `MediaSampleFreeData`, `_tx_queue_receive`, `_tx_queue_delete`, `PoolFreeEx` | `FilterDisconnect`, `PinDestroy` |
| `80241bc0` | `PinDestroy` | 80 |  | `PinDisconnect`, `PoolFreeEx` | `FilterDestroy`, `DecompressorPrivateFilterDestroy` |

## Between DirectMovie/Engine/Pin.c and DirectMovie/Filters/Transform/MovieFrameSnapshotFilter.c

29 functions, `80241c10` to `80242a28`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80241c10` | `PinIsConnected` | 36 |  | — | `Filter` |
| `80241c34` | `PinQueryDirection` | 8 |  | — | — |
| `80241c3c` | `PinFlushStream` | 128 |  | `MediaSampleInit`, `_tx_queue_send` | `FilterDeliverFlushOfStream`, `PinReceive` |
| `80241cbc` | `PinActive` | 32 |  | — | `FilterRun`, `FilterPause`, `ChannelActive` |
| `80241cdc` | `PinInactive` | 36 |  | — | `FilterStop`, `DirectMovieApiCreateRecorderGraph`, `ChannelInactive` |
| `80241d00` | `PinSetMediaType` | 16 |  | — | — |
| `80241d10` | `PinGetMediaType` | 40 |  | — | `ChannelActive`, `ChannelInactive`, `Filter` |
| `80241d38` | `PinGetCount` | 96 |  | `_tx_queue_info_get` | `Filter`, `Filter` |
| `80241d98` | `PinGetConnected` | 20 |  | — | — |
| `80241dac` | `PinSendEvent` | 8 | Short; only call is to `FilterSendEvent` | `FilterSendEvent` | `PinEndOfStream`, `PinDeliverNewSegment`, `PinDeliver`, `PinReceive`, `PinSetBufferControl` |
| `80241db4` | `PinEndOfStream` | 156 |  | `MediaSampleInit`, `_tx_queue_send`, `PinSendEvent` | `FilterDeliverEndOfStream`, `Filter`, `Filter` |
| `80241e50` | `PinDeliverNewSegment` | 476 |  | `MediaSampleFreeData`, `_tx_queue_receive`, `PinSendEvent` | `FilterDeliverNewSegment` |
| `8024202c` | `PinPostEvent` | 8 | Short; only call is to `FilterPostEvent` | `FilterPostEvent` | `PinDeliver`, `PinReceive` |
| `80242034` | `PinDeliver` | 584 |  | `_tx_queue_send`, `MediaSampleFreeData`, `LastErrorSet`, `_tx_queue_info_get`, `PinSendEvent` +1 | `Filter`, `Filter`, `Filter`, `Filter`, `Filter` +20 |
| `8024227c` | `PinReceive` | 796 |  | `_tx_queue_receive`, `MediaSampleIsPreroll`, `MediaSampleFreeData`, `PinFlushStream`, `PinPostEvent` +1 | `Filter`, `Filter`, `Filter`, `Filter`, `Filter` +22 |
| `80242598` | `PinCurrentStartTime` | 28 |  | — | — |
| `802425b4` | `PinCurrentEndTime` | 28 |  | — | — |
| `802425d0` | `PinCurrentRate` | 44 |  | — | — |
| `802425fc` | `PinCanBlock` | 28 |  | — | `Filter`, `Filter` |
| `80242618` | `PinSetBufferControl` | 192 |  | `PinSendEvent` | `FilterSetBufferControl` |
| `802426d8` | `PinCurrentAccumulated` | 20 |  | — | — |
| `802426ec` | `PinCheckMediaType` | 136 |  | — | `Filter` |
| `80242774` | `PinSynchronize` | 472 |  | `MediaSampleFreeData`, `_tx_queue_receive`, `MediaSampleIsPreroll`, `_tx_queue_send` | `GraphProc` |
| `8024294c` | `PinGetFirstSampleTime` | 44 |  | — | `Filter`, `GraphProc` |
| `80242978` | `PinIgnoreSegment` | 56 |  | — | `FilterIgnoreSegment` |
| `802429b0` | `PinIsIgnoreSegment` | 12 |  | — | `FilterControlStream` |
| `802429bc` | `PinSetCategory` | 24 |  | — | `CreateSensorSourceFilter`, `CreateMicrophoneSourceFilter` |
| `802429d4` | `PinControlStream` | 84 |  | — | `FilterControlStream` |
| `80242a28` | `PinSetQueueControl` | 84 |  | — | — |

## DirectMovie/Filters/Transform/MovieFrameSnapshotFilter.c

1 function, `80242a7c` to `80242a7c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80242a7c` | `Filter` | 564 |  | `memset`, `FilterIsActive`, `PinReceive`, `MediaSampleFreeData`, `PoolFreeEx` +5 | via pointer: `CreateMovieFrameSnapshotFilter` |

## Between DirectMovie/Filters/Transform/MovieFrameSnapshotFilter.c and Independent/Xml/xmlparse.c

34 functions, `80242cb0` to `8024599c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80242cb0` | `CreateMovieFrameSnapshotFilter` | 124 |  | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph` |
| `80242d2c` | `Filter` | 3692 | Texts: `Not supported format`. Data: `sFineLumaFilters`, `sSlotMachine` | `memset`, `FilterIsActive`, `PinReceive`, `PathCreate`, `PoolAllocEx` +29 | via pointer: `CreateScalerFilter` |
| `80243b98` | `CreateScalerFilter` | 384 | Texts: `Out` | `FilterCreate`, `PinCreate`, `PathImageProcessingCreate` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateTranscoderGraph`, `DirectMovieApiCreatePlayerGraph`, `DirectMovieApiCreateLiveGraph` |
| `80243d18` | `IfSetScalerSize` | 28 |  | — | `DirectMovieApiRecorderSetFrameSize`, `GStabilizerSetFrameSize`, `TranscoderSetFrameSize`, `DirectMovieApiPlayerSetScale`, `DirectMovieApiCreateLiveGraph` |
| `80243d34` | `IfGetScalerSize` | 48 |  | — | `DirectMovieApiPlayerPlay` |
| `80243d64` | `IfSetScalerWindow` | 48 |  | — | `GraphProc`, `DirectMovieApiPlayerZoom`, `LiveSetCrop` |
| `80243d94` | `IfMoveScalerWindow` | 96 |  | `_tx_thread_interrupt_control` | `GraphProc`, `GraphProc` |
| `80243df4` | `IfSetLumaFilter` | 24 |  | — | `GraphProc`, `GraphProc` |
| `80243e0c` | `IfSetFormatConversion` | 96 |  | — | — |
| `80243e6c` | `IfSetUserPath` | 152 |  | `PathGetImageProcessing`, `memcpy` | `DirectMovieApiRecorderSetUserPath`, `DirectMovieApiTranscoderSetUserPath` |
| `80243f04` | `IfSetScalerProperties` | 68 |  | — | `DirectMovieApiRecorderRun`, `DirectMovieApiRecorderSetOptimizationLe…`, `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateTranscoderGraph`, `TranscoderSetFlags` +1 |
| `80243f48` | `IfSetScalerFormat` | 24 |  | — | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateTranscoderGraph` |
| `80243f60` | `IfGetScalerWindowOrigin` | 36 |  | — | — |
| `80243f84` | `IfGetScalerInSize` | 48 |  | — | — |
| `80243fb4` | `IfSetScaleQuality` | 24 |  | — | — |
| `80243fcc` | `IfCalibrationPathCreate` | 356 |  | `PathCreate`, `PathCopy`, `PathSetImageProcConf`, `PathImageProcessingCreate`, `PathSetImageProcessing` | — |
| `80244130` | `IfCalibrationPathDestroy` | 32 | Short; only call is to `PathDestroy` | `PathDestroy` | — |
| `80244150` | `IfCalibarationPathGetTime` | 132 |  | `PathSetScale`, `PathSetConversionMode`, `PathSubmit`, `PathGetEstimatedTime` | — |
| `802441d4` | `IfSetDcPool` | 24 |  | — | `DirectMovieApiCreateRecorderGraph` |
| `802441ec` | `IfSetDateStamp` | 32 |  | — | `DirectMovieApiRecorderEnableDateStamp` |
| `8024420c` | `IfGetScalerWindowPadding` | 56 |  | — | — |
| `80244244` | `IfGetScalerDramSize` | 124 |  | `DcuGetOptimizedWidth` | `DirectMovieApiRecorderGetYuvDramSize` |
| `802442c0` | `IfSetScalerSnapshotPool` | 24 |  | — | `DirectMovieApiRecorderSetSnapshotParams` |
| `802442d8` | `IfSetScalerDcScale` | 24 |  | — | — |
| `802442f0` | `IfSetScalerDcFormat` | 24 |  | — | `DirectMovieApiRecorderRun`, `DirectMovieApiCreateRecorderGraph` |
| `80244308` | `Filter` | 1112 | Texts: `Out`, `PostPoneTemp`, `Mpeg4 memory is not enough for truncate !` | `memset`, `FilterGetPin`, `PoolAllocEx`, `_tx_queue_create`, `FilterIsActive` +10 | via pointer: `CreatePostponeFilter` |
| `80244760` | `CreatePostponeFilter` | 156 | Texts: `Out` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph` |
| `802447fc` | `IfSetTruncateTime` | 64 | Texts: `2truncate %d %d MS` | `Printf_B` | `DirectMovieApiCreateRecorderGraph` |
| `8024483c` | `Filter` | 644 | Calls through a pointer | `memset`, `FilterIsActive`, `PinReceive`, `PinDeliver`, `MediaSampleClone` +3 | via pointer: `CreateRateFilter` |
| `80244ac0` | `CreateRateFilter` | 168 | Texts: `Capture` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph` |
| `80244b68` | `IfSetCoversionRate` | 28 |  | — | `DirectMovieApiRecorderSetCaptureRate`, `DirectMovieApiGStabilizerSetConversionR…`, `DirectMovieApiTranscoderSetConversionRa…` |
| `80244b84` | `IfSetFastForwardCaptureRate` | 24 |  | — | `DirectMovieApiRecorderSetFFCaptureRate` |
| `80244b9c` | `IfSetDisableRateFilter` | 28 |  | — | `DirectMovieApiRecorderSetDisableRateFil…` |
| `8024599c` | `poolInit` | 24 |  | — | `XML_ParserCreate` |

## AVI player

3 functions, `80259c9c` to `8025a36c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80259c9c` | `get_riff` | 272 | Calls through a pointer | `get_le32`, `url_ftell` | `avi_read_header`, `avi_read_packet` |
| `80259dac` | `get_index` | 1472 |  | `get_le32`, `get_buffer`, `__divdi3`, `avf_malloc_ex`, `__avf_freep` +1 | `avi_read_header` |
| `8025a36c` | `avi_match_key` | 320 | Calls through a pointer | — | `avi_read_packet`, `avi_read_seek_key` |

## Os/Avf/avidec.c

3 functions, `8025a4ac` to `8025b154`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8025a4ac` | `avi_read_header` | 2080 | Texts: `Total play time is %d seconds`, `Frame rate is %d`, `Audio: channels %d bps %d codec id %d, sample ra…` +1. Data: `codec_bmp_tags`, `mpa_huffcodes_15`, `mpa_huffbits_13` +1 | `get_riff`, `url_feof`, `get_le32`, `url_fskip`, `__avf_freep` +13 | in a table: `avi_iformat` |
| `8025accc` | `avi_read_packet` | 1160 |  | `memset`, `url_ftell`, `url_feof`, `get_byte`, `url_fskip` +6 | in a table: `avi_iformat` |
| `8025b154` | `avi_read_close` | 168 |  | `avf_free_ex`, `__avf_freep` | in a table: `avi_iformat` |

## Between Os/Avf/avidec.c and Os/Avf/movdec.c

6 functions, `8025b1fc` to `8025b708`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8025b1fc` | `avi_probe` | 300 | Calls through a pointer | — | in a table: `avi_iformat` |
| `8025b328` | `avi_read_seek` | 472 |  | `Avf_url_fseek` | in a table: `avi_iformat` |
| `8025b500` | `avi_read_seek_key` | 384 |  | `Avf_url_fseek`, `avi_match_key` | in a table: `avi_iformat` |
| `8025b680` | `Avf_avidec_init` | 36 | Short; only call is to `av_register_input_format`. Data: `avi_iformat` | `av_register_input_format` | `AvfApi_avidec_init` |
| `8025b6a4` | `mov_read_leaf` | 100 |  | `url_fskip` | `mov_read_stsd` |
| `8025b708` | `mov_read_default` | 932 | Calls through a pointer | `url_feof`, `get_be32`, `get_le32`, `url_fskip`, `Avf_url_fseek` +1 | `mov_read_moov`, `mov_read_stsd`, `mov_read_trak`, `mov_read_header` |
