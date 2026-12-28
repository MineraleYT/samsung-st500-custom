# Video: funzioni, parte 2 di 6

[Inizio](../README.md) · [Video](README.md) · [precedente](funzioni-01.md) · [successiva](funzioni-03.md)

## Tra DirectMovie/Graphs/Recorder.c e DirectMovie/Filters/Transform/AudioDecompressor.c

10 funzioni, da `80230fb4` a `802315cc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80230fb4` | `DirectMovieApiRecorderSetUserAtom` | 48 |  | `GraphFindFilterById`, `IfSetWriterUserAtom` | via puntatore: `DirectMovieRegisterApi` |
| `80230fe4` | `GraphProc` | 336 | Chiama tramite puntatore | `GraphGetUserData`, `FilterGetId`, `IfCloseFile`, `GraphSendEvent`, `GraphFindFilterById` +3 | via puntatore: `DirectMovieApiCreateFragmenterGraph` |
| `80231134` | `DirectMovieApiCreateFragmenterGraph` | 296 | Testi: `Fragmenter`, `Reader`, `Splitter` +3. Dati: `mpa_huffbits_13` | `GraphCreate`, `CreateReaderSourceFilter`, `CreateSplitterFilter`, `CreateMultiplexerFilter`, `CreateWriterRendererFilter` +4 | via puntatore: `DirectMovieRegisterApi` |
| `8023125c` | `DirectMovieApiFragmenterCapture` | 520 | Testi: `Failed to open file %s` | `GraphFindFilterById`, `IfRemoveStream`, `IfGetReaderUserAtom`, `IfSetWriterUserAtom`, `IfSetOutputFormat` +8 | via puntatore: `DirectMovieRegisterApi` |
| `80231464` | `DirectMovieApiFragmenterStop` | 80 |  | `GraphStop`, `_tx_event_flags_get` | via puntatore: `DirectMovieRegisterApi` |
| `802314b4` | `DirectMovieApiFragmenterDestroy` | 64 |  | `_tx_event_flags_delete`, `GraphDestroy` | via puntatore: `DirectMovieRegisterApi` |
| `802314f4` | `DirectMovieApiFragmenterSetFileName` | 112 |  | `GraphFindFilterById`, `IfSetInputFile` | via puntatore: `DirectMovieRegisterApi` |
| `80231564` | `DirectMovieApiFragmenterSetFreeSpace` | 52 |  | `GraphFindFilterById`, `IfSetFreeSpaceThreshold` | via puntatore: `DirectMovieRegisterApi` |
| `80231598` | `DirectMovieApiFragmenterSetMaxFileSize` | 52 |  | `GraphFindFilterById`, `IfSetMaxFileSizeThreshold` | via puntatore: `DirectMovieRegisterApi` |
| `802315cc` | `DirectMovieApiFragmenterForceStop` | 20 |  | — | via puntatore: `DirectMovieRegisterApi` |

## DirectMovie/Filters/Transform/AudioDecompressor.c

5 funzioni, da `802315e0` a `802319a8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802315e0` | `DecodeLastFrames` | 492 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `iAudioSize <= MAX_AUDIO_FRAME_SIZE` | `IsNeedConvert`, `MediaSampleInit`, `PoolReallocEx`, `__divdi3`, `PinDeliver` +4 | `Filter` |
| `802317cc` | `AudioDecAllocSampleBuffer` | 140 |  | `IsNeedConvert`, `PoolAllocEx` | `Filter` |
| `80231858` | `AudioDecDecodeFrame` | 160 | Chiama tramite puntatore | `IsNeedConvert`, `AvGetCodecDecodeAudioFn`, `memcpy` | `Filter` |
| `802318f8` | `AudioDecGetSampleDuration` | 176 |  | `IsNeedConvert`, `__divdi3` | `Filter` |
| `802319a8` | `Filter` | 716 | Chiama tramite puntatore | `MediaSampleInit`, `FilterIsActive`, `PinReceive`, `FilterSendEvent`, `AudioDecAllocSampleBuffer` +10 | via puntatore: `CreateAudioDecompressorFilter` |

## Tra DirectMovie/Filters/Transform/AudioDecompressor.c e DirectMovie/Filters/Renderer/SnapshotStore.c

26 funzioni, da `80231c74` a `80232efc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80231c74` | `CreateAudioDecompressorFilter` | 156 | Testi: `Out` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateAudioPlayerGraph`, `DirectMovieApiCreateAudioTranscoderGraph`, `DirectMovieApiCreatePlayerGraph` |
| `80231d10` | `GraphProc` | 508 | Chiama tramite puntatore | `FilterGetId`, `GraphFindFilterById`, `IfGetCodec`, `IfUpdateStream`, `IfCloseFile` +5 | via puntatore: `DirectMovieApiCreateGStabilizerGraph` |
| `80231f0c` | `DirectMovieApiCreateGStabilizerGraph` | 760 | Testi: `GStabilizer`, `Reader`, `Splitter` +11. Dati: `sSlotMachine` | `DcuSlotMachineLoad`, `GraphCreate`, `CreateReaderSourceFilter`, `CreateSplitterFilter`, `CreateVideoDecompressorFilter` +15 | via puntatore: `DirectMovieRegisterApi` |
| `80232204` | `DirectMovieApiGStabilizerSetFileName` | 240 | Testi: `Format context is NULL` | `GraphFindFilterById`, `IfSetInputFile`, `IfGetStreamCodec`, `IfCloseCodec`, `IfOpenCodec` +1 | via puntatore: `DirectMovieRegisterApi` |
| `802322f4` | `DirectMovieApiGStabilizerSetMaxBFrames` | 108 |  | `GraphFindFilterById`, `IfSetCodecMaxBFrames` | via puntatore: `DirectMovieRegisterApi` |
| `80232360` | `GStabilizerSetFlags` | 584 |  | `GraphFindFilterById`, `IfSetCodecFlags` | `DirectMovieApiGStabilizerSetBrcMode`, `DirectMovieApiGStabilizerSetFlags` |
| `802325a8` | `DirectMovieApiGStabilizerSetBrcMode` | 264 |  | `GraphFindFilterById`, `IfSetCodecBrcMode`, `GStabilizerSetFlags` | via puntatore: `DirectMovieRegisterApi` |
| `802326b0` | `DirectMovieApiGStabilizerSetBrcScales` | 256 |  | `GraphFindFilterById`, `IfSetCodecScales` | via puntatore: `DirectMovieRegisterApi` |
| `802327b0` | `DirectMovieApiGStabilizerSetMeRange` | 124 |  | `GraphFindFilterById`, `IfSetCodecMeRange` | via puntatore: `DirectMovieRegisterApi` |
| `8023282c` | `DirectMovieApiGStabilizerSetFlags` | 8 | Breve; unica chiamata a `GStabilizerSetFlags` | `GStabilizerSetFlags` | via puntatore: `DirectMovieRegisterApi` |
| `80232834` | `DirectMovieApiGStabilizerSetCompressionRatio` | 52 |  | `GraphFindFilterById`, `IfSetCodecCompressionRatio` | via puntatore: `DirectMovieRegisterApi` |
| `80232868` | `DirectMovieApiGStabilizerSetGopSize` | 108 |  | `GraphFindFilterById`, `IfSetCodecGopSize` | via puntatore: `DirectMovieRegisterApi` |
| `802328d4` | `DirectMovieApiGStabilizerSetBrcWindowSize` | 48 |  | `GraphFindFilterById`, `IfSetBrcWindowSize` | via puntatore: `DirectMovieRegisterApi` |
| `80232904` | `DirectMovieApiGStabilizerSetMepCode` | 76 | Chiama tramite puntatore | `AvGetMepSetCodeBufFn` | via puntatore: `DirectMovieRegisterApi` |
| `80232950` | `DirectMovieApiGStabilizerSetConversionRate` | 100 |  | `GraphFindFilterById`, `IfSetCodecCaptureRate`, `IfSetCoversionRate` | via puntatore: `DirectMovieRegisterApi` |
| `802329b4` | `DirectMovieApiGStabilizerStabilizerEnable` | 100 |  | `GraphFindFilterById`, `IfStabilizerEnable`, `IfSetStabilzeState` | via puntatore: `DirectMovieRegisterApi` |
| `80232a18` | `DirectMovieApiGStabilizerSetWindowMargin` | 36 |  | — | via puntatore: `DirectMovieRegisterApi` |
| `80232a3c` | `GStabilizerSetFrameSize` | 112 |  | `GraphFindFilterById`, `IfSetCodecFrameSize`, `IfSetScalerSize` | `DirectMovieApiGStabilizerSetFrameSize`, `DirectMovieApiGStabilizerCapture` |
| `80232aac` | `DirectMovieApiGStabilizerSetFrameSize` | 8 | Breve; unica chiamata a `GStabilizerSetFrameSize` | `GStabilizerSetFrameSize` | via puntatore: `DirectMovieRegisterApi` |
| `80232ab4` | `DirectMovieApiGStabilizerCapture` | 632 | Testi: `avi`, `mpeg1video`, `No video codec` +1 | `GraphFindFilterById`, `IfRemoveStream`, `IfSetOutputFormat`, `IfGetStreamCodec`, `GStabilizerSetFrameSize` +11 | via puntatore: `DirectMovieRegisterApi` |
| `80232d2c` | `DirectMovieApiGStabilizerSetInputFrameSize` | 128 |  | `GraphFindFilterById`, `IfSetCodecFrameSize`, `IfGetCodec`, `IfUpdateStreamCodec` | via puntatore: `DirectMovieRegisterApi` |
| `80232dac` | `DirectMovieApiGStabilizerSetMode` | 8 |  | — | via puntatore: `DirectMovieRegisterApi` |
| `80232db4` | `DirectMovieApiGStabilizerSetCodec` | 144 | Chiama tramite puntatore | `GraphFindFilterById`, `IfSetCodecId` | via puntatore: `DirectMovieRegisterApi` |
| `80232e44` | `DirectMovieApiGStabilizerVlcCodingSet` | 96 |  | `GraphFindFilterById`, `IfVlcCodingSet` | via puntatore: `DirectMovieRegisterApi` |
| `80232ea4` | `DirectMovieApiGStabilizerSetZeroCoeff` | 88 |  | `GraphFindFilterById`, `IfAcCrop` | via puntatore: `DirectMovieRegisterApi` |
| `80232efc` | `DirectMovieApiGStabilizerSetFrameRate` | 60 |  | `GraphFindFilterById`, `IfSetCodecCaptureRate` | via puntatore: `DirectMovieRegisterApi` |

## DirectMovie/Filters/Renderer/SnapshotStore.c

1 funzioni, da `80232f38` a `80232f38`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80232f38` | `Filter` | 664 | Testi: `Writer` | `memset`, `FilterIsActive`, `PinReceive`, `FilterGetGraph`, `GraphFindFilterByName` +12 | via puntatore: `CreateSnapshotStoreFilter` |

## Tra DirectMovie/Filters/Renderer/SnapshotStore.c e DirectMovie/Filters/Source/SensorSource.c

10 funzioni, da `802331d0` a `802339f4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802331d0` | `CreateSnapshotStoreFilter` | 124 |  | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph` |
| `8023324c` | `IfSetMutexAndCodecInSnapshotStore` | 12 |  | — | `DirectMovieApiCreateRecorderGraph` |
| `80233258` | `Filter` | 936 | Chiama tramite puntatore | `memset`, `FilterGetPinCount`, `FilterIsActive`, `PinGetCount`, `PinGetFirstSampleTime` +7 | via puntatore: `CreateMultiplexerFilter` |
| `80233600` | `CreateMultiplexerFilter` | 192 | Testi: `In0`, `In1`, `Out` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateFragmenterGraph` |
| `802336c0` | `IfSetMuxInterleaving` | 24 |  | — | — |
| `802336d8` | `IfSetMuxMasterStream` | 24 |  | — | `RecorderSetFlags`, `DirectMovieApiCreateRecorderGraph` |
| `802336f0` | `Statistics` | 352 |  | `AePreviewOpen`, `FilterGetState`, `StatisticsGetNextType`, `AwbPreviewProcess`, `AwbIsEnabled` +8 | via puntatore: `Filter` |
| `80233850` | `StatisticsAwb` | 216 |  | `AwbPreviewOpen`, `FilterGetState`, `StatisticsGetNextType`, `AwbPreviewProcess`, `AwbIsEnabled` +3 | via puntatore: `Filter` |
| `80233928` | `StatisticsAf` | 204 |  | `AfStatPreviewOpen`, `FilterGetState`, `StatisticsGetNextType`, `AfWinPreviewProcess`, `AfStatPreviewClose` +2 | via puntatore: `Filter` |
| `802339f4` | `StatisticsAwb1` | 168 |  | `Awb1PreviewOpen`, `FilterGetState`, `StatisticsGetNextType`, `Awb1PreviewProcess`, `Awb1PreviewClose` +1 | via puntatore: `Filter` |

## DirectMovie/Filters/Source/SensorSource.c

11 funzioni, da `80233a9c` a `80234484`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80233a9c` | `Filter` | 1952 | Testi: `Snapshot Type Not Supported`, `SensorSourceEvents`, `Statistics` +4 | `memset`, `SensorGetCaps`, `SensorSetCaps`, `SensorSetDramWindow`, `SensorSetPowerMode` +29 | via puntatore: `CreateSensorSourceFilter` |
| `8023423c` | `CreateSensorSourceFilter` | 148 | Testi: `Capture` | `FilterCreate`, `PinCreate`, `PinSetCategory` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateLiveGraph` |
| `802342d0` | `IfSetSensorWindow` | 40 |  | — | — |
| `802342f8` | `IfSetVideoMode` | 24 |  | — | — |
| `80234310` | `IfSetRawBufferNumber` | 24 |  | — | `DirectMovieApiRecorderStabilizerEnable` |
| `80234328` | `IfStartCapture` | 112 |  | `FilterDeliverNewSegment`, `FilterControlStream` | `DirectMovieApiRecorderCaptureResume`, `DirectMovieApiRecorderCapture`, `DirectMovieApiTapeRecorderCapture` |
| `80234398` | `IfStopCapture` | 96 |  | `FilterDeliverEndOfStream`, `FilterControlStream` | `GraphProc`, `RecorderCaptureStop`, `DirectMovieApiRecorderCapturePause`, `GraphProc` |
| `802343f8` | `IfGetSensorFrameSize` | 88 |  | `SensorGetCaps` | — |
| `80234450` | `IfSetSensorCaptureRate` | 28 |  | — | `DirectMovieApiRecorderSetCaptureRate` |
| `8023446c` | `IfSetYuvSnapshotType` | 24 |  | — | `DirectMovieApiRecorderSetSnapshotParams` |
| `80234484` | `IfSetSensorDcFormat` | 104 | Testi: `Not supported DC format` | `OsSysHaltEx` | `DirectMovieApiRecorderRun` |

## Tra DirectMovie/Filters/Source/SensorSource.c e DirectMovie/Filters/Source/MicrophoneSource.c

12 funzioni, da `802344ec` a `80234e04`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802344ec` | `GraphProc` | 340 |  | `GraphDumpEvent`, `FilterGetId`, `GraphFindFilterById`, `IfGetCodec`, `IfUpdateStream` +5 | via puntatore: `DirectMovieApiCreateAudioTranscoderGraph` |
| `80234640` | `DirectMovieApiCreateAudioTranscoderGraph` | 356 | Testi: `AudioTranscoder`, `Reader`, `Splitter` +4 | `GraphCreate`, `CreateReaderSourceFilter`, `CreateSplitterFilter`, `CreateAudioDecompressorFilter`, `CreateAudioCompressorFilter` +5 | via puntatore: `DirectMovieRegisterApi` |
| `802347a4` | `DirectMovieApiAudioTranscoderCapture` | 544 | Testi: `IfSetOutputFormat Failed`, `Failed to add new stream`, `wmv` +3 | `GraphFindFilterById`, `IfRemoveStream`, `IfSetOutputFormat`, `IfGetStreamCodec`, `IfSetCodecSampleRate` +12 | via puntatore: `DirectMovieRegisterApi` |
| `802349c4` | `DirectMovieApiAudioTranscoderDestroy` | 40 |  | `GraphDestroy` | via puntatore: `DirectMovieRegisterApi` |
| `802349ec` | `DirectMovieApiAudioTranscoderRun` | 36 |  | `GraphRun` | via puntatore: `DirectMovieRegisterApi` |
| `80234a10` | `DirectMovieApiAudioTranscoderSetFileName` | 244 | Testi: `IfOpenCodec Failed %d` | `GraphFindFilterById`, `IfSetInputFile`, `IfGetStreamCodec`, `IfCloseCodec`, `IfOpenCodec` +1 | via puntatore: `DirectMovieRegisterApi` |
| `80234b04` | `DirectMovieApiAudioTranscoderSetCompressorCodec` | 72 |  | `GraphFindFilterById`, `IfSetCodecId` | via puntatore: `DirectMovieRegisterApi` |
| `80234b4c` | `DirectMovieApiAudioTranscoderSetCompressorBitRate` | 72 |  | `GraphFindFilterById`, `IfSetCodecBitRate` | via puntatore: `DirectMovieRegisterApi` |
| `80234b94` | `DirectMovieApiAudioTranscoderSetWriterBitRateControl` | 72 |  | `GraphFindFilterById`, `IfSetBitrateControl` | via puntatore: `DirectMovieRegisterApi` |
| `80234bdc` | `Filter` | 344 |  | `memset`, `FilterIsActive`, `PinReceive`, `PinIsConnected`, `PinCheckMediaType` +4 | via puntatore: `CreateSplitterFilter` |
| `80234d34` | `CreateSplitterFilter` | 208 | Testi: `Video`, `Audio`, `Still` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateAudioPlayerGraph`, `DirectMovieApiCreateFragmenterGraph`, `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateAudioTranscoderGraph`, `DirectMovieApiCreateTranscoderGraph` +1 |
| `80234e04` | `IfGetBufferSizeByBytes` | 84 |  | — | `Filter` |

## DirectMovie/Filters/Source/MicrophoneSource.c

1 funzioni, da `80234e58` a `80234e58`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80234e58` | `Filter` | 724 | Testi: `AudioOpen failed!!!` | `memset`, `MediaSampleInit`, `AudioGetBuffer`, `_tx_mutex_get`, `AudioQuery` +18 | via puntatore: `CreateMicrophoneSourceFilter` |

## Tra DirectMovie/Filters/Source/MicrophoneSource.c e DirectMovie/Graphs/Transcoder.c

10 funzioni, da `8023512c` a `802352cc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8023512c` | `CreateMicrophoneSourceFilter` | 172 | Testi: `Capture`, `MicMutex` | `FilterCreate`, `PinCreate`, `PinSetCategory`, `_tx_mutex_create` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateTapeRecorderGraph` |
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

1 funzioni, da `8023534c` a `8023534c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8023534c` | `GraphProc` | 660 | Testi: `V1 brc algorithm is not supported` | `FilterGetId`, `GraphFindFilterById`, `IfGetCodec`, `IfUpdateStream`, `IfCloseFile` +9 | via puntatore: `DirectMovieApiCreateTranscoderGraph` |

## Tra DirectMovie/Graphs/Transcoder.c e DirectMovie/Filters/Renderer/WriterRenderer.c

39 funzioni, da `802355e0` a `80237034`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802355e0` | `DirectMovieApiCreateTranscoderGraph` | 808 | Testi: `Transcoder`, `Reader`, `Splitter` +10 | `SmdbModePhaseToId`, `SmdbSwitchToSlotMac`, `GraphCreate`, `CreateReaderSourceFilter`, `CreateSplitterFilter` +17 | via puntatore: `DirectMovieRegisterApi` |
| `80235908` | `DirectMovieApiTranscoderSetFileName` | 240 | Testi: `Format context is NULL` | `GraphFindFilterById`, `IfSetInputFile`, `IfGetStreamCodec`, `IfCloseCodec`, `IfOpenCodec` +1 | via puntatore: `DirectMovieRegisterApi` |
| `802359f8` | `DirectMovieApiTranscoderSetMaxBFrames` | 108 |  | `GraphFindFilterById`, `IfSetCodecMaxBFrames` | via puntatore: `DirectMovieRegisterApi` |
| `80235a64` | `TranscoderSetFlags` | 808 |  | `GraphFindFilterById`, `IfSetCodecFlags`, `IfSetScalerProperties` | `DirectMovieApiTranscoderSetBrcMode`, `DirectMovieApiTranscoderSetFlags` |
| `80235d8c` | `DirectMovieApiTranscoderSetBrcMode` | 264 |  | `GraphFindFilterById`, `IfSetCodecBrcMode`, `TranscoderSetFlags` | via puntatore: `DirectMovieRegisterApi` |
| `80235e94` | `DirectMovieApiTranscoderSetBrcScales` | 256 |  | `GraphFindFilterById`, `IfSetCodecScales` | via puntatore: `DirectMovieRegisterApi` |
| `80235f94` | `DirectMovieApiTranscoderSetMeRange` | 124 |  | `GraphFindFilterById`, `IfSetCodecMeRange` | via puntatore: `DirectMovieRegisterApi` |
| `80236010` | `DirectMovieApiTranscoderSetFlags` | 8 | Breve; unica chiamata a `TranscoderSetFlags` | `TranscoderSetFlags` | via puntatore: `DirectMovieRegisterApi` |
| `80236018` | `DirectMovieApiTranscoderSetCompressionRatio` | 52 |  | `GraphFindFilterById`, `IfSetCodecCompressionRatio` | via puntatore: `DirectMovieRegisterApi` |
| `8023604c` | `DirectMovieApiTranscoderSetGopSize` | 108 |  | `GraphFindFilterById`, `IfSetCodecGopSize` | via puntatore: `DirectMovieRegisterApi` |
| `802360b8` | `DirectMovieApiTranscoderSetBrcWindowSize` | 48 |  | `GraphFindFilterById`, `IfSetBrcWindowSize` | via puntatore: `DirectMovieRegisterApi` |
| `802360e8` | `DirectMovieApiTranscoderSetMepCode` | 76 | Chiama tramite puntatore | `AvGetMepSetCodeBufFn` | via puntatore: `DirectMovieRegisterApi` |
| `80236134` | `DirectMovieApiTranscoderSetConversionRate` | 100 |  | `GraphFindFilterById`, `IfSetCodecCaptureRate`, `IfSetCoversionRate` | via puntatore: `DirectMovieRegisterApi` |
| `80236198` | `DirectMovieApiTranscoderStabilizerEnable` | 48 |  | `GraphFindFilterById`, `IfStabilizerEnable` | via puntatore: `DirectMovieRegisterApi` |
| `802361c8` | `DirectMovieApiTranscoderSetWindowMargin` | 36 |  | — | via puntatore: `DirectMovieRegisterApi` |
| `802361ec` | `TranscoderSetFrameSize` | 112 |  | `GraphFindFilterById`, `IfSetCodecFrameSize`, `IfSetScalerSize` | `DirectMovieApiTranscoderSetFrameSize`, `DirectMovieApiTranscoderCapture` |
| `8023625c` | `DirectMovieApiTranscoderSetFrameSize` | 8 | Breve; unica chiamata a `TranscoderSetFrameSize` | `TranscoderSetFrameSize` | via puntatore: `DirectMovieRegisterApi` |
| `80236264` | `DirectMovieApiTranscoderCapture` | 656 | Testi: `avi`, `mpeg1video`, `m4v` +1 | `GraphFindFilterById`, `IfRemoveStream`, `IfSetOutputFormat`, `IfGetStreamCodec`, `TranscoderSetFrameSize` +11 | via puntatore: `DirectMovieRegisterApi` |
| `802364f4` | `DirectMovieApiTranscoderSetInputFrameSize` | 128 |  | `GraphFindFilterById`, `IfSetCodecFrameSize`, `IfGetCodec`, `IfUpdateStreamCodec` | via puntatore: `DirectMovieRegisterApi` |
| `80236574` | `DirectMovieApiTranscoderSetMode` | 8 |  | — | via puntatore: `DirectMovieRegisterApi` |
| `8023657c` | `DirectMovieApiTranscoderSetCodec` | 176 | Chiama tramite puntatore | `GraphFindFilterById`, `IfSetCodecId` | via puntatore: `DirectMovieRegisterApi` |
| `8023662c` | `DirectMovieApiTranscoderVlcCodingSet` | 96 |  | `GraphFindFilterById`, `IfVlcCodingSet` | via puntatore: `DirectMovieRegisterApi` |
| `8023668c` | `DirectMovieApiTranscoderSetZeroCoeff` | 88 |  | `GraphFindFilterById`, `IfAcCrop` | via puntatore: `DirectMovieRegisterApi` |
| `802366e4` | `DirectMovieApiTranscoderSetFrameRate` | 60 |  | `GraphFindFilterById`, `IfSetCodecCaptureRate` | via puntatore: `DirectMovieRegisterApi` |
| `80236720` | `DirectMovieApiTranscoderSetHrdIgnoreOverflow` | 48 |  | `GraphFindFilterById`, `IfSetCodecHrdIgnoreOverflow` | via puntatore: `DirectMovieRegisterApi` |
| `80236750` | `DirectMovieApiTranscoderSetHrdEnable` | 48 |  | `GraphFindFilterById`, `IfSetCodecHrdEnable` | via puntatore: `DirectMovieRegisterApi` |
| `80236780` | `DirectMovieApiTranscoderSetHrdInputRate` | 48 |  | `GraphFindFilterById`, `IfSetCodecHrdInputRate` | via puntatore: `DirectMovieRegisterApi` |
| `802367b0` | `DirectMovieApiTranscoderSetHrdBufferSize` | 48 |  | `GraphFindFilterById`, `IfSetCodecHrdBufferSize` | via puntatore: `DirectMovieRegisterApi` |
| `802367e0` | `DirectMovieApiTranscoderSetUserPath` | 68 |  | `GraphFindFilterById`, `IfSetUserPath` | via puntatore: `DirectMovieRegisterApi` |
| `80236824` | `DirectMovieApiTranscoderSetBrcQscaleMax` | 48 |  | `GraphFindFilterById`, `IfSetCodecBrcQscaleMax` | via puntatore: `DirectMovieRegisterApi` |
| `80236854` | `DirectMovieApiTranscoderSetBrcQscaleMin` | 48 |  | `GraphFindFilterById`, `IfSetCodecBrcQscaleMin` | via puntatore: `DirectMovieRegisterApi` |
| `80236884` | `DirectMovieApiTranscoderEnableIBIorPBISequence` | 48 |  | `GraphFindFilterById`, `IfSetIBIorPBISequenceEnable` | via puntatore: `DirectMovieRegisterApi` |
| `802368b4` | `DirectMovieApiTranscoderAllowDuplicateFrame` | 72 |  | `GraphFindFilterById`, `IfSetBrcAllowDuplicate` | via puntatore: `DirectMovieRegisterApi` |
| `802368fc` | `DirectMovieApiTranscoderAllowInsert` | 72 |  | `GraphFindFilterById`, `IfSetBrcAllowInsert` | via puntatore: `DirectMovieRegisterApi` |
| `80236944` | `Filter` | 1480 | Testi: `VideoOut`, `VideoIn`, `AudioOut` +1. Dati: `ulFirstVideoFrame.1`, `bFirstVideoFrame.3`, `bFirstAudioFrame.2` +1 | `memset`, `FilterGetPin`, `FilterIsActive`, `PinReceive`, `PinDeliver` +6 | via puntatore: `CreateSyncFilter` |
| `80236f0c` | `CreateSyncFilter` | 216 | Testi: `VideoIn`, `AudioIn`, `VideoOut` +1 | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph` |
| `80236fe4` | `IfSetNearDelta` | 24 |  | — | — |
| `80236ffc` | `IfHandleIoError` | 56 |  | `MediaSampleFreeData`, `FilterSendEvent` | `Filter` |
| `80237034` | `CreateWriterRendererFilter` | 188 | Testi: `WriterFileProtect` | `FilterCreate`, `PinCreate`, `_tx_mutex_create` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateFragmenterGraph`, `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateAudioTranscoderGraph`, `DirectMovieApiCreateTranscoderGraph` +1 |

## DirectMovie/Filters/Renderer/WriterRenderer.c

16 funzioni, da `802370f0` a `80237a5c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802370f0` | `IfSetOutputFormat` | 220 | Chiama tramite puntatore | `PoolFreeEx`, `PoolCallocEx`, `AvGetGuessFormatFn`, `strcpy` | `DirectMovieApiRecorderCapture`, `DirectMovieApiFragmenterCapture`, `DirectMovieApiGStabilizerCapture`, `DirectMovieApiAudioTranscoderCapture`, `DirectMovieApiTranscoderCapture` +1 |
| `802371cc` | `IfAddStream` | 324 |  | `PoolCallocEx`, `PoolGetEx` | `DirectMovieApiRecorderCapture`, `DirectMovieApiFragmenterCapture`, `DirectMovieApiGStabilizerCapture`, `DirectMovieApiAudioTranscoderCapture`, `DirectMovieApiTranscoderCapture` +1 |
| `80237310` | `IfRemoveStream` | 176 |  | `PoolFreeEx` | `DirectMovieApiRecorderCapture`, `DirectMovieApiFragmenterCapture`, `DirectMovieApiGStabilizerCapture`, `DirectMovieApiAudioTranscoderCapture`, `DirectMovieApiTranscoderCapture` +1 |
| `802373c0` | `IfUpdateStream` | 104 |  | — | `GraphProc`, `RecorderCaptureStop`, `GraphProc`, `GraphProc`, `GraphProc` +1 |
| `80237428` | `IfOpenFile` | 412 | Chiama tramite puntatore | `_tx_mutex_get`, `_tx_mutex_put`, `AvGetSetParametersFn`, `AvGetUrlFOpenFn`, `AvGetGetCustomTagInfoFn` +2 | `DirectMovieApiRecorderCapture`, `DirectMovieApiFragmenterCapture`, `DirectMovieApiGStabilizerCapture`, `DirectMovieApiAudioTranscoderCapture`, `DirectMovieApiTranscoderCapture` +1 |
| `802375c4` | `IfCloseFile` | 268 | Chiama tramite puntatore | `_tx_mutex_get`, `AvGetUrlFOpenFn`, `_tx_mutex_put`, `AvGetWriteTrailerFn`, `AvGetUrlFCloseFn` | `GraphProc`, `RecorderCaptureStop`, `GraphProc`, `GraphProc`, `GraphProc` +2 |
| `802376d0` | `IfSetFreeSpaceThreshold` | 24 |  | — | `DirectMovieApiRecorderSetFreeSpace`, `DirectMovieApiFragmenterSetFreeSpace` |
| `802376e8` | `IfSetMaxFileSizeThreshold` | 24 |  | — | `DirectMovieApiRecorderSetMaxFileSize`, `DirectMovieApiFragmenterSetMaxFileSize` |
| `80237700` | `IfSetBitrateControl` | 24 |  | — | `DirectMovieApiAudioTranscoderSetWriterB…` |
| `80237718` | `IfGetBurstEnabled` | 84 |  | `_tx_mutex_get`, `_tx_mutex_put` | — |
| `8023776c` | `IfBurstsEnable` | 180 |  | `_tx_mutex_get`, `_tx_mutex_put`, `_tx_thread_suspend_api`, `_tx_thread_identify` | `DirectMovieApiRecorderBurstEnable`, `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateFragmenterGraph`, `DirectMovieApiCreateGStabilizerGraph`, `Filter` +3 |
| `80237820` | `IfCloseFileOnPause` | 104 | Chiama tramite puntatore | `AvGetUrlFCloseFn` | `GraphProc`, `IfReopenFile` |
| `80237888` | `IfOpenFileOnResume` | 268 | Chiama tramite puntatore | `_tx_mutex_get`, `AvGetUrlFOpenFn`, `AvGetUrlFSeekEndFn`, `_tx_mutex_put` | `DirectMovieApiRecorderCaptureResume`, `IfReopenFile` |
| `80237994` | `IfReopenFile` | 84 |  | `IfCloseFileOnPause`, `IfOpenFileOnResume` | `Filter` |
| `802379e8` | `IfGetTotalFramesNumber` | 116 | Dati: `uiTotalFramesNumber.0` | `AvGetGetTotalWrittenVideoFramesNumberFn` | `Filter` |
| `80237a5c` | `Filter` | 2116 | Testi: `Msg : EC_APP_MAX_FILESIZE`. Dati: `uiCalibrationVideo`, `uiCalibrationAudio` | `memset`, `FilterIsActive`, `_tx_mutex_get`, `_tx_mutex_put`, `PinReceive` +19 | via puntatore: `CreateWriterRendererFilter` |

## Tra DirectMovie/Filters/Renderer/WriterRenderer.c e DirectMovie/Filters/Transform/VideoDecompressor.c

6 funzioni, da `802382a0` a `802383bc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802382a0` | `IfSetMaxGopSize` | 28 |  | — | `DirectMovieApiRecorderSetGopSize` |
| `802382bc` | `IfSetReportRecordTime` | 28 |  | — | `DirectMovieApiRecorderSetReportRecordTi…` |
| `802382d8` | `IfSetWriterMpeg4SyntaxElements` | 32 |  | — | `DirectMovieApiRecorderSetMpeg4SyntaxEle…`, `DirectMovieApiFragmenterCapture` |
| `802382f8` | `IfSetWriterUserAtom` | 24 |  | — | `DirectMovieApiRecorderSetUserAtom`, `DirectMovieApiFragmenterCapture` |
| `80238310` | `CreateVideoDecompressorFilter` | 172 | Testi: `Out` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateTranscoderGraph`, `DirectMovieApiCreatePlayerGraph` |
| `802383bc` | `CodecRecover` | 104 |  | `CguUnitSetEnabled` | `Filter` |

## DirectMovie/Filters/Transform/VideoDecompressor.c

2 funzioni, da `80238424` a `802389d0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80238424` | `Filter` | 1452 | Testi: `[VD] - Start`, `[VD] - Stop` | `MediaSampleInit`, `FilterIsActive`, `PinReceive`, `PoolFreeEx`, `FilterSendEvent` +9 | via puntatore: `CreateVideoDecompressorFilter` |
| `802389d0` | `DecompressorPrivateFilterDestroy` | 256 | Chiama tramite puntatore | `FilterSendEvent`, `PinDestroy`, `AvGetCodecDecoderMutexGetFn`, `_tx_thread_wait_abort`, `AvGetCodecDecoderMutexPutFn` +6 | via puntatore: `CreateVideoDecompressorFilter` |

## Tra DirectMovie/Filters/Transform/VideoDecompressor.c e DirectMovie/Graphs/Player.c

10 funzioni, da `80238ad0` a `80239b58`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80238ad0` | `IfVideoDecResetLastFrameEOS` | 8 |  | — | `IfReaderFlushOldMessages` |
| `80238ad8` | `RunIfReady` | 280 |  | `FilterRun`, `GraphSendEvent` | `GraphProc`, `DirectMovieApiPlayerRun` |
| `80238bf0` | `GraphProc` | 1836 | Chiama tramite puntatore | `RunIfReady`, `GraphGetUserData`, `FilterGetId`, `FilterSendEvent`, `FilterFindPinByIndex` +10 | via puntatore: `DirectMovieApiCreatePlayerGraph` |
| `8023931c` | `ChannelActive` | 296 |  | `GraphFindFilterById`, `FilterFindPinByIndex`, `PinGetMediaType`, `FilterGetPinCount`, `PinActive` | `DirectMovieApiPlayerPlay`, `DirectMovieApiPlayerSetMode` |
| `80239444` | `ChannelInactive` | 316 |  | `GraphFindFilterById`, `FilterFindPinByIndex`, `PinGetMediaType`, `FilterGetPinCount`, `FilterPause` +1 | `DirectMovieApiPlayerPlay`, `DirectMovieApiPlayerSetMode` |
| `80239580` | `DirectMovieApiCreatePlayerGraph` | 844 | Testi: `Main`, `Player`, `PlayerMutex` +9. Dati: `hGlobalPool` | `SmdbModePhaseToId`, `SmdbSwitchToSlotMac`, `GraphCreate`, `GraphGetUserData`, `_tx_mutex_create` +20 | via puntatore: `DirectMovieRegisterApi` |
| `802398cc` | `DirectMovieApiPlayerPause` | 288 |  | `GraphFindFilterById`, `GraphPause`, `IfFreezeDisplayLayer`, `IfAudioPause`, `GraphSendEvent` +1 | via puntatore: `DirectMovieRegisterApi` |
| `802399ec` | `DirectMovieApiPlayerStop` | 232 |  | `GraphFindFilterById`, `GraphStop`, `_tx_event_flags_get`, `IfFlushDisplayLayer`, `IfUnfreezeDisplayLayer` +1 | via puntatore: `DirectMovieRegisterApi` |
| `80239ad4` | `DirectMovieApiPlayerDestroy` | 132 |  | `_tx_event_flags_delete`, `_tx_mutex_delete`, `GraphDestroy`, `PoolDestroy` | via puntatore: `DirectMovieRegisterApi` |
| `80239b58` | `DirectMovieApiPlayerSetFileName` | 444 |  | `GraphFindFilterById`, `IfSetInputFile`, `IfGetStreamCodec`, `IfSetCodecOptimizationLevel`, `IfCloseCodec` +6 | via puntatore: `DirectMovieRegisterApi` |

## DirectMovie/Graphs/Player.c

1 funzioni, da `80239d14` a `80239d14`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80239d14` | `DirectMovieApiPlayerPlay` | 940 |  | `GraphFindFilterById`, `IfGetStreamCodec`, `ChannelInactive`, `IfGetStreamTimeLength`, `PoolCreateEx` +8 | via puntatore: `DirectMovieRegisterApi` |

## Tra DirectMovie/Graphs/Player.c e DirectMovie/Filters/Source/ReaderSource.c

47 funzioni, da `8023a0c0` a `8023c3d8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8023a0c0` | `PlayerSeek` | 436 |  | `GraphFindFilterById`, `IfCleanPreviousPlayDirection`, `IfSeek`, `IfReaderFlushOldMessages`, `IfGetDisplayTimestamp` +4 | `DirectMovieApiPlayerGoToTime` |
| `8023a274` | `DirectMovieApiPlayerGoToTime` | 68 |  | `PlayerSeek` | via puntatore: `DirectMovieRegisterApi` |
| `8023a2b8` | `DirectMovieApiPlayerSetFFRate` | 140 |  | `GraphFindFilterById`, `IfSetFFRate`, `GraphSendEvent` | via puntatore: `DirectMovieRegisterApi` |
| `8023a344` | `PlayerSetDuration` | 112 |  | `GraphFindFilterById`, `IfSetDuration` | — |
| `8023a3b4` | `DirectMovieApiPlayerBufferingControl` | 148 |  | `FilterGetType`, `FilterSetBufferControl` | via puntatore: `DirectMovieRegisterApi` |
| `8023a448` | `DirectMovieApiPlayerSetSyncThreshold` | 24 |  | — | via puntatore: `DirectMovieRegisterApi` |
| `8023a460` | `PlayerGetStepType` | 104 | Chiama tramite puntatore | — | `DirectMovieApiPlayerStep` |
| `8023a4c8` | `PlayerStreamOn` | 156 |  | `GraphFindFilterById`, `IfSetDisplayOn`, `IfSetAudioOn` | — |
| `8023a564` | `DirectMovieApiPlayerSetRate` | 32 |  | — | via puntatore: `DirectMovieRegisterApi` |
| `8023a584` | `DirectMovieApiPlayerSubclass` | 36 |  | `GraphSubclass` | via puntatore: `DirectMovieRegisterApi` |
| `8023a5a8` | `DirectMovieApiPlayerSetScale` | 128 |  | `GraphFindFilterById`, `IfSetScalerSize` | via puntatore: `DirectMovieRegisterApi` |
| `8023a628` | `DirectMovieApiPlayerZoom` | 152 |  | `GraphFindFilterById`, `IfSetScalerWindow` | via puntatore: `DirectMovieRegisterApi` |
| `8023a6c0` | `DirectMovieApiPlayerSetDisplayWindow` | 112 |  | `GraphFindFilterById`, `IfSetDisplayWindow` | via puntatore: `DirectMovieRegisterApi` |
| `8023a730` | `DirectMovieApiPlayerDump` | 664 | Testi: `UNKNOWN`, `PLAYER_STATE_CREATED`, `Player user state %s` +5 | `Printf_B`, `GraphFindFilterById`, `FilterDump`, `FilterFindPinByIndex`, `PinDump` +1 | via puntatore: `DirectMovieRegisterApi` |
| `8023a9c8` | `DirectMovieApiPlayerGetFramesNumber` | 48 |  | `GraphFindFilterById`, `IfReaderSourceGetTotalFramesNumber` | via puntatore: `DirectMovieRegisterApi` |
| `8023a9f8` | `DirectMovieApiPlayerSetHistorySize` | 8 | Vuota: non fa nulla | — | via puntatore: `DirectMovieRegisterApi` |
| `8023aa00` | `DirectMovieApiPlayerGetCurrentFrame` | 184 |  | `GraphFindFilterById`, `IfGetFrameRate`, `IfGetCurrentFrameTimestamp`, `__divdi3`, `__udivdi3` | via puntatore: `DirectMovieRegisterApi` |
| `8023aab8` | `IsPlayerModeChanged` | 132 |  | `GraphFindFilterById`, `IfReaderGetRate` | `DirectMovieApiPlayerSetMode` |
| `8023ab3c` | `PlayerIsFlushNeeded` | 220 |  | `GraphFindFilterById`, `IfReaderGetRate` | `PlayerSetPlaybackState` |
| `8023ac18` | `PlayerSetPlaybackState` | 948 | Testi: `*** %d -> %d`, `*** renderer: %d, display: %d` | `GraphFindFilterById`, `IfGetStreamId`, `Printf_B`, `PlayerIsFlushNeeded`, `IfGetDisplayTimestamp` +8 | `DirectMovieApiPlayerStep`, `DirectMovieApiPlayerSetMode`, `DirectMovieApiPlayerRun` |
| `8023afcc` | `DirectMovieApiPlayerStep` | 256 |  | `GraphFindFilterById`, `PlayerGetStepType`, `PlayerSetPlaybackState`, `IfUnfreezeDisplayLayer`, `FilterPause` +1 | via puntatore: `DirectMovieRegisterApi` |
| `8023b0cc` | `DirectMovieApiPlayerSetMode` | 688 | Dati: `ulDefaultDuration` | `GraphFindFilterById`, `IsPlayerModeChanged`, `IfGetStreamCodec`, `IfSetRateControl`, `IfAudioMute` +7 | via puntatore: `DirectMovieRegisterApi` |
| `8023b37c` | `DirectMovieApiPlayerRun` | 540 | Chiama tramite puntatore | `GraphSendEvent`, `GraphFindFilterById`, `IfUnfreezeDisplayLayer`, `IfAudioResume`, `RunIfReady` +2 | via puntatore: `DirectMovieRegisterApi` |
| `8023b598` | `DirectMovieApiPlayerGetMovieHandle` | 52 |  | `GraphFindFilterById`, `IfReaderGetMovieHandle` | via puntatore: `DirectMovieRegisterApi` |
| `8023b5cc` | `DirectMovieApiPlayerSetPlaybackMode` | 12 |  | — | via puntatore: `DirectMovieRegisterApi` |
| `8023b5d8` | `DirectMovieApiPlayerGetFrameDimensions` | 108 |  | `GraphFindFilterById`, `IfGetStreamCodec` | via puntatore: `DirectMovieRegisterApi` |
| `8023b644` | `DirectMovieApiPlayerSetOptimizationLevel` | 16 |  | — | via puntatore: `DirectMovieRegisterApi` |
| `8023b654` | `DirectMovieApiPlayerSetRewSendPlayComplete` | 48 |  | `GraphFindFilterById`, `IfSetRewSendPlayComplete` | via puntatore: `DirectMovieRegisterApi` |
| `8023b684` | `DirectMovieApiPlayerSetIpbSendFlag` | 52 |  | `GraphFindFilterById`, `IfSetDisplayFlags` | via puntatore: `DirectMovieRegisterApi` |
| `8023b6b8` | `PlayerSetDisplayBufferKeep` | 48 |  | `GraphFindFilterById`, `IfSetDisplayBufferKeep` | `BrowseMpeg4End`, `BrowseMpeg4AbortThread` |
| `8023b6e8` | `PlayerSetErrorHandler` | 116 |  | `GraphFindFilterById`, `IfSetCodecErrorHandler` | `BrowseMpeg4Main` |
| `8023b75c` | `PlayerDisableDecoding` | 116 |  | `GraphFindFilterById`, `IfCodecDisable` | `BrowseMpeg4ErrorHandler` |
| `8023b7d0` | `DirectMovieApiPlayerSetAutoSeek` | 20 |  | — | via puntatore: `DirectMovieRegisterApi` |
| `8023b7e4` | `DirectMovieApiPlayerSetStartFromEnd` | 32 |  | `GraphFindFilterById`, `IfSetReaderStartFromEnd` | via puntatore: `DirectMovieRegisterApi` |
| `8023b804` | `Filter` | 280 |  | `memset`, `FilterIsActive`, `PinReceive`, `MediaSampleClone`, `PinDeliver` +2 | via puntatore: `CreateSmartTeeFilter` |
| `8023b91c` | `CreateSmartTeeFilter` | 208 | Testi: `Out1`, `Out2`, `Out3` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateTranscoderGraph` |
| `8023b9ec` | `GraphProc` | 256 | Testi: `IfCloseFile` | `GraphDumpEvent`, `FilterGetId`, `GraphFindFilterById`, `IfGetCodec`, `IfUpdateStream` +5 | via puntatore: `DirectMovieApiCreateTapeRecorderGraph` |
| `8023baec` | `DirectMovieApiCreateTapeRecorderGraph` | 252 | Testi: `TapeRecorder`, `Mic`, `Compressor` +1. Dati: `hGlobalPool` | `AudioQuery`, `GraphCreate`, `CreateMicrophoneSourceFilter`, `CreateAudioCompressorFilter`, `CreateWriterRendererFilter` +4 | via puntatore: `DirectMovieRegisterApi` |
| `8023bbe8` | `DirectMovieApiTapeRecorderCapture` | 1188 | Testi: `IfSetOutputFormat Failed`, `wmv`, `mp2` +7 | `GraphFindFilterById`, `IfRemoveStream`, `IfSetOutputFormat`, `IfSetCaptureAudioCodecId`, `strcmp` +19 | via puntatore: `DirectMovieRegisterApi` |
| `8023c08c` | `DirectMovieApiTapeRecorderDestroy` | 40 |  | `GraphDestroy` | via puntatore: `DirectMovieRegisterApi` |
| `8023c0b4` | `DirectMovieApiTapeRecorderRun` | 36 |  | `GraphRun` | via puntatore: `DirectMovieRegisterApi` |
| `8023c0d8` | `DirectMovieApiTapeRecorderSetAudioChannels` | 84 |  | `GraphFindFilterById`, `IfSetCaptureAudioChannels`, `IfSetCodecChannels` | via puntatore: `DirectMovieRegisterApi` |
| `8023c12c` | `DirectMovieApiTapeRecorderSetAudioRate` | 84 |  | `GraphFindFilterById`, `IfSetCaptureAudioRate`, `IfSetCodecSampleRate` | via puntatore: `DirectMovieRegisterApi` |
| `8023c180` | `TapeRecorderSetAudioSamplesPerFrame` | 48 |  | `GraphFindFilterById`, `IfSetCaptureAudioSamplesPerFrame` | — |
| `8023c1b0` | `Filter` | 372 |  | `memset`, `FilterIsActive`, `PinReceive`, `PinDeliver`, `FilterNotifyAbort` +4 | via puntatore: `CreateSelectiveSmartTeeFilter` |
| `8023c324` | `CreateSelectiveSmartTeeFilter` | 180 | Testi: `Out1`, `Out2` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph` |
| `8023c3d8` | `ReaderPerformSeek` | 216 | Chiama tramite puntatore | `AvGetReadSeekFn`, `AvGetReadSeekIdxFn` | `Filter` |

## DirectMovie/Filters/Source/ReaderSource.c

21 funzioni, da `8023c4b0` a `8023cd54`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8023c4b0` | `ProcessKeyFrame` | 400 |  | `PoolFreeEx` | `Filter` |
| `8023c640` | `IfCloseInputFile` | 120 | Testi: `Closing file %s` | `Printf_B`, `AvGetCloseInputFileFn` | `IfSetInputFile` |
| `8023c6b8` | `IfSetInputFile` | 148 | Testi: `IfSetInputFile %s` | `Printf_B`, `AvGetOpenInputFileFn`, `IfCloseInputFile` | `DirectMovieApiAudioPlayerSetFileName`, `DirectMovieApiFragmenterSetFileName`, `DirectMovieApiGStabilizerSetFileName`, `DirectMovieApiAudioTranscoderSetFileName`, `DirectMovieApiTranscoderSetFileName` +2 |
| `8023c74c` | `IfGetStreamCodec` | 72 |  | — | `DirectMovieApiAudioPlayerSetFileName`, `DirectMovieApiFragmenterCapture`, `DirectMovieApiGStabilizerSetFileName`, `DirectMovieApiGStabilizerCapture`, `DirectMovieApiAudioTranscoderCapture` +7 |
| `8023c794` | `IfGetStreamTimeLength` | 84 |  | — | `DirectMovieApiPlayerPlay` |
| `8023c7e8` | `IfUpdateStreamCodec` | 112 |  | — | `DirectMovieApiGStabilizerSetInputFrameS…`, `DirectMovieApiTranscoderSetInputFrameSi…` |
| `8023c858` | `IfGetStreamId` | 76 |  | — | `PlayerSetPlaybackState` |
| `8023c8a4` | `IfStartRead` | 96 |  | `FilterDeliverNewSegment` | `DirectMovieApiAudioPlayerPlay`, `DirectMovieApiFragmenterCapture`, `DirectMovieApiGStabilizerCapture`, `DirectMovieApiAudioTranscoderCapture`, `DirectMovieApiTranscoderCapture` +1 |
| `8023c904` | `IfSetDuration` | 24 |  | — | `DirectMovieApiCreatePlayerGraph`, `PlayerSetDuration`, `DirectMovieApiPlayerSetMode` |
| `8023c91c` | `IfReaderSourceGetTotalFramesNumber` | 84 | Chiama tramite puntatore | `AvGetGetTotalPresentVideoFramesNumberFn` | `DirectMovieApiPlayerGetFramesNumber` |
| `8023c970` | `IfReaderFlushOldMessages` | 104 |  | `IfVideoDecResetLastFrameEOS`, `FilterDeliverNewSegment`, `FilterSendEvent` | `PlayerSeek`, `IfSetReadMode` |
| `8023c9d8` | `IfGetFrameRate` | 76 |  | — | `DirectMovieApiPlayerGetCurrentFrame` |
| `8023ca24` | `IfReaderGetRate` | 8 |  | — | `IsPlayerModeChanged`, `PlayerIsFlushNeeded` |
| `8023ca2c` | `IfReaderGetMovieHandle` | 16 |  | — | `DirectMovieApiPlayerGetMovieHandle` |
| `8023ca3c` | `ReaderSourceLock` | 36 |  | `_tx_mutex_get` | `ResetFilter`, `IfSetReadMode`, `IfSeek`, `CreateReaderSourceFilter`, `Filter` |
| `8023ca60` | `ReaderSourceUnlock` | 32 |  | `_tx_mutex_put` | `ResetFilter`, `IfSetReadMode`, `IfSeek`, `CreateReaderSourceFilter`, `Filter` |
| `8023ca80` | `ResetFilter` | 88 |  | `ReaderSourceLock`, `ReaderSourceUnlock` | `IfSetReadMode`, `CreateReaderSourceFilter` |
| `8023cad8` | `IfSetReadMode` | 292 | Chiama tramite puntatore | `ReaderSourceLock`, `IfReaderFlushOldMessages`, `ResetFilter`, `ReaderSourceUnlock` | `PlayerSetPlaybackState` |
| `8023cbfc` | `IfSeek` | 148 |  | `ReaderSourceLock`, `ReaderSourceUnlock` | `DirectMovieApiAudioPlayerGoToTime`, `DirectMovieApiFragmenterCapture`, `PlayerSeek`, `Filter` |
| `8023cc90` | `CreateReaderSourceFilter` | 196 | Testi: `Out`, `ReaderSource` | `FilterCreate`, `PinCreate`, `_tx_mutex_create`, `ReaderSourceLock`, `ReaderSourceUnlock` +1 | `DirectMovieApiCreateAudioPlayerGraph`, `DirectMovieApiCreateFragmenterGraph`, `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateAudioTranscoderGraph`, `DirectMovieApiCreateTranscoderGraph` +1 |
| `8023cd54` | `Filter` | 1512 | Testi: `AvPacketRead < 0`, `Failed assertion '%s' at line %d of '%s'.`, `( psCodecContext->frame_rate_base != 0 ) && ( ps…` +1. Dati: `hGlobalPool` | `memset`, `MediaSampleInit`, `FilterStop`, `PoolFreeEx`, `FilterIsActive` +18 | via puntatore: `CreateReaderSourceFilter` |

## Tra DirectMovie/Filters/Source/ReaderSource.c e DirectMovie/Filters/Transform/AudioCompressor.c

6 funzioni, da `8023d33c` a `8023d44c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8023d33c` | `IfReaderSetVideoDecompressorHandle` | 8 |  | — | `DirectMovieApiCreatePlayerGraph` |
| `8023d344` | `IfSetPlayerStepping` | 8 |  | — | `DirectMovieApiCreatePlayerGraph` |
| `8023d34c` | `IfSetReaderStartFromEnd` | 12 |  | — | `DirectMovieApiPlayerSetStartFromEnd` |
| `8023d358` | `IfGetReaderUserAtom` | 28 |  | — | `DirectMovieApiFragmenterCapture` |
| `8023d374` | `Filter` | 216 |  | `memset`, `FilterIsActive`, `PinReceive`, `PinDeliver`, `FilterNotifyAbort` +1 | via puntatore: `CreateBitstreamPostprocessorFilter` |
| `8023d44c` | `CreateBitstreamPostprocessorFilter` | 156 | Testi: `Out` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateTranscoderGraph` |

## DirectMovie/Filters/Transform/AudioCompressor.c

2 funzioni, da `8023d4e8` a `8023d5b4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8023d4e8` | `AudioAllocCodecSampleBuffer` | 204 |  | `IsNeedConvert`, `PoolAllocEx` | `Filter` |
| `8023d5b4` | `AudioCompressFrame` | 216 | Chiama tramite puntatore | `IsNeedConvert`, `AvGetCodecEncodeAudioFn`, `PoolReallocEx`, `memcpy` | `Filter` |

## Tra DirectMovie/Filters/Transform/AudioCompressor.c e DirectMovie/Filters/Transform/DcFilter.c

3 funzioni, da `8023d68c` a `8023db30`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8023d68c` | `Filter` | 984 | Dati: `uiErasesound` | `MediaSampleInit`, `FilterIsActive`, `PinReceive`, `AudioAllocCodecSampleBuffer`, `AudioCompressFrame` +10 | via puntatore: `CreateAudioCompressorFilter` |
| `8023da64` | `CreateAudioCompressorFilter` | 204 | Testi: `Out` | `FilterCreate`, `PinCreate`, `AvGetCodecGetContextDefaultsFn` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateAudioTranscoderGraph`, `DirectMovieApiCreateTapeRecorderGraph` |
| `8023db30` | `IfSetPacketSize` | 24 |  | — | `DirectMovieApiRecorderCapture`, `DirectMovieApiAudioTranscoderCapture`, `DirectMovieApiTapeRecorderCapture` |

## DirectMovie/Filters/Transform/DcFilter.c

1 funzioni, da `8023db48` a `8023db48`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8023db48` | `Filter` | 520 | Dati: `hGlobalPool` | `memset`, `FilterIsActive`, `PinReceive`, `PoolAllocEx`, `CPU_FlushDCacheRegion` +3 | via puntatore: `CreateDcFilter` |

## Tra DirectMovie/Filters/Transform/DcFilter.c e DirectMovie/Filters/Renderer/VideoRenderer.c

6 funzioni, da `8023dd50` a `8023ea50`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8023dd50` | `CreateDcFilter` | 152 | Testi: `Out` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateGStabilizerGraph` |
| `8023dde8` | `IfSetDcWindow` | 40 |  | — | `DirectMovieApiRecorderSetFrameSize` |
| `8023de10` | `Filter` | 212 |  | `memset`, `FilterIsActive`, `PinReceive`, `MediaSampleFreeData`, `FilterNotifyAbort` +1 | via puntatore: `CreateNullRendererFilter` |
| `8023dee4` | `CreateNullRendererFilter` | 120 |  | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateAudioTranscoderGraph`, `DirectMovieApiCreateTranscoderGraph` |
| `8023df5c` | `DirectMovieRegisterApi` | 2804 | Dati: `gpDirectMovieApiGraphDestroy`, `gpDirectMovieApiGraphRun`, `gpDirectMovieApiGraphStop` +172 | — | `DirectMovieRegister` |
| `8023ea50` | `VideoNotify` | 120 |  | `__udivdi3`, `FilterSendEvent` | via puntatore: `Filter` |

## DirectMovie/Filters/Renderer/VideoRenderer.c

1 funzioni, da `8023eac8` a `8023eac8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8023eac8` | `Filter` | 3240 | Testi: `MPEG unable to perform Seamless Transition` | `LayerGetHandle`, `DisplayGetCaps`, `memset`, `LayerQueueCreate`, `LayerQueueEnable` +27 | via puntatore: `CreateVideoRendererFilter` |

## Tra DirectMovie/Filters/Renderer/VideoRenderer.c e DirectMovie/Filters/Renderer/AudioRenderer.c

21 funzioni, da `8023f770` a `8023fd98`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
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

1 funzioni, da `8023fdb4` a `8023fdb4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8023fdb4` | `Filter` | 884 |  | `memset`, `FilterIsActive`, `PinReceive`, `AudioResume`, `AudioStop` +12 | via puntatore: `CreateAudioRendererFilter` |

## Tra DirectMovie/Filters/Renderer/AudioRenderer.c e DirectMovie/Filters/Transform/VideoCompressor.c

19 funzioni, da `80240128` a `80240e10`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80240128` | `CreateAudioRendererFilter` | 128 |  | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateAudioPlayerGraph`, `DirectMovieApiCreatePlayerGraph` |
| `802401a8` | `IfSetAudioOn` | 28 |  | — | `PlayerStreamOn` |
| `802401c4` | `IfAudioMute` | 32 | Breve; unica chiamata a `AudioMute` | `AudioMute` | `DirectMovieApiPlayerSetMode` |
| `802401e4` | `IfAudioPause` | 28 | Breve; unica chiamata a `AudioPause` | `AudioPause` | `DirectMovieApiPlayerPause` |
| `80240200` | `IfAudioResume` | 28 | Breve; unica chiamata a `AudioResume` | `AudioResume` | `DirectMovieApiPlayerRun` |
| `8024021c` | `IfAudioQueueFlush` | 28 | Breve; unica chiamata a `AudioQueueFlush` | `AudioQueueFlush` | `DirectMovieApiPlayerStop`, `DirectMovieApiPlayerSetMode` |
| `80240238` | `IfAudioSetCodecId` | 24 |  | — | `DirectMovieApiPlayerSetFileName` |
| `80240250` | `PlaybackControllerFlagsSet` | 16 | Breve; unica chiamata a `_tx_event_flags_set` | `_tx_event_flags_set` | `Filter`, `PlaybackControllerSynchronize` |
| `80240260` | `PlaybackControllerFlagsClr` | 20 | Breve; unica chiamata a `_tx_event_flags_set` | `_tx_event_flags_set` | `Filter`, `PlaybackControllerSynchronize` |
| `80240274` | `PlaybackControllerFlagCheck` | 48 | Breve; unica chiamata a `_tx_event_flags_get` | `_tx_event_flags_get` | `Filter` |
| `802402a4` | `Filter` | 1584 |  | `memset`, `PinGetMediaType`, `_tx_event_flags_set`, `FilterIsActive`, `PlaybackControllerFlagsClr` +10 | via puntatore: `CreatePlaybackControllerFilter` |
| `802408d4` | `CreatePlaybackControllerFilter` | 248 | Testi: `Creating PlaybackController`, `AIn`, `AOut` +2 | `Printf_B`, `FilterCreate`, `PinCreate` | `DirectMovieApiCreatePlayerGraph` |
| `802409cc` | `PlaybackControllerSynchronize` | 316 |  | `FilterPause`, `_tx_event_flags_get`, `_tx_event_flags_set`, `PlaybackControllerFlagsClr`, `PlaybackControllerFlagsSet` +1 | `PlayerSetPlaybackState` |
| `80240b08` | `PlaybackControllerWaitQueuesFull` | 72 |  | `_tx_event_flags_get` | — |
| `80240b50` | `Filter` | 524 | Chiama tramite puntatore | `memset`, `FilterIsActive`, `PinReceive`, `PinDeliver`, `FilterNotifyAbort` +2 | via puntatore: `CreateHceManipFilter` |
| `80240d5c` | `CreateHceManipFilter` | 164 | Testi: `Out` | `FilterCreate`, `PinCreate` | `CreateHceRawManipFilter`, `CreateHceYuvManipFilter` |
| `80240e00` | `CreateHceRawManipFilter` | 8 | Breve; unica chiamata a `CreateHceManipFilter` | `CreateHceManipFilter` | `DirectMovieApiCreateRecorderGraph` |
| `80240e08` | `CreateHceYuvManipFilter` | 8 | Breve; unica chiamata a `CreateHceManipFilter` | `CreateHceManipFilter` | `DirectMovieApiCreateRecorderGraph` |
| `80240e10` | `FilterDefault` | 172 | Chiama tramite puntatore | `AvGetCodecGetContextDefaultsFn` | `CreateVideoCompressorFilter`, `IfResetMpegCodec` |

## DirectMovie/Filters/Transform/VideoCompressor.c

1 funzioni, da `80240ebc` a `80240ebc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80240ebc` | `Filter` | 1548 | Testi: `[VC] - Start`, `[VC] - Stop`, `Failed assertion '%s' at line %d of '%s'.` +2 | `MediaSampleInit`, `AvGetCodecAllocFrameFn`, `FilterIsActive`, `PinReceive`, `PoolAllocEx` +13 | via puntatore: `CreateVideoCompressorFilter` |

## Tra DirectMovie/Filters/Transform/VideoCompressor.c e DirectMovie/Engine/Pin.c

5 funzioni, da `802414c8` a `802416b8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802414c8` | `CreateVideoCompressorFilter` | 160 | Testi: `Out` | `FilterCreate`, `PinCreate`, `FilterDefault` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateTranscoderGraph` |
| `80241568` | `IfResetMpegCodec` | 8 | Breve; unica chiamata a `FilterDefault` | `FilterDefault` | — |
| `80241570` | `GraphProc` | 8 | Restituisce sempre 0 | — | via puntatore: `DirectMovieApiCreateLiveGraph` |
| `80241578` | `DirectMovieApiCreateLiveGraph` | 320 | Testi: `Live`, `SensorSource`, `Scaler` +1. Dati: `sSlotMachine` | `DcuSlotMachineLoad`, `GraphCreate`, `CreateSensorSourceFilter`, `CreateScalerFilter`, `CreateVideoRendererFilter` +6 | via puntatore: `DirectMovieRegisterApi` |
| `802416b8` | `LiveSetCrop` | 96 |  | `GraphFindFilterById`, `IfSetScalerWindow` | — |

## DirectMovie/Engine/Pin.c

6 funzioni, da `80241718` a `80241bc0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80241718` | `PinCreate` | 292 |  | `PoolCallocEx` | `CreateLrmeFilter`, `CreateBrcFilter`, `CreateTypeFilter`, `CreateSnapshotTakerFilter`, `CreateStabilizerFilter` +25 |
| `8024183c` | `PinConnectSize` | 376 |  | `PoolAllocEx`, `_tx_queue_create` | `FilterConnectSize`, `PinConnect` |
| `802419b4` | `PinConnect` | 28 | Breve; unica chiamata a `PinConnectSize` | `PinConnectSize` | — |
| `802419d0` | `PinReconnect` | 284 | Testi: `PinQueue` | `_tx_queue_delete`, `PoolFreeEx`, `PoolAllocEx`, `_tx_queue_create` | — |
| `80241aec` | `PinDisconnect` | 212 |  | `MediaSampleFreeData`, `_tx_queue_receive`, `_tx_queue_delete`, `PoolFreeEx` | `FilterDisconnect`, `PinDestroy` |
| `80241bc0` | `PinDestroy` | 80 |  | `PinDisconnect`, `PoolFreeEx` | `FilterDestroy`, `DecompressorPrivateFilterDestroy` |

## Tra DirectMovie/Engine/Pin.c e DirectMovie/Filters/Transform/MovieFrameSnapshotFilter.c

29 funzioni, da `80241c10` a `80242a28`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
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
| `80241dac` | `PinSendEvent` | 8 | Breve; unica chiamata a `FilterSendEvent` | `FilterSendEvent` | `PinEndOfStream`, `PinDeliverNewSegment`, `PinDeliver`, `PinReceive`, `PinSetBufferControl` |
| `80241db4` | `PinEndOfStream` | 156 |  | `MediaSampleInit`, `_tx_queue_send`, `PinSendEvent` | `FilterDeliverEndOfStream`, `Filter`, `Filter` |
| `80241e50` | `PinDeliverNewSegment` | 476 |  | `MediaSampleFreeData`, `_tx_queue_receive`, `PinSendEvent` | `FilterDeliverNewSegment` |
| `8024202c` | `PinPostEvent` | 8 | Breve; unica chiamata a `FilterPostEvent` | `FilterPostEvent` | `PinDeliver`, `PinReceive` |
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

1 funzioni, da `80242a7c` a `80242a7c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80242a7c` | `Filter` | 564 |  | `memset`, `FilterIsActive`, `PinReceive`, `MediaSampleFreeData`, `PoolFreeEx` +5 | via puntatore: `CreateMovieFrameSnapshotFilter` |

## Tra DirectMovie/Filters/Transform/MovieFrameSnapshotFilter.c e Independent/Xml/xmlparse.c

34 funzioni, da `80242cb0` a `8024599c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80242cb0` | `CreateMovieFrameSnapshotFilter` | 124 |  | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph` |
| `80242d2c` | `Filter` | 3692 | Testi: `Not supported format`. Dati: `sFineLumaFilters`, `sSlotMachine` | `memset`, `FilterIsActive`, `PinReceive`, `PathCreate`, `PoolAllocEx` +29 | via puntatore: `CreateScalerFilter` |
| `80243b98` | `CreateScalerFilter` | 384 | Testi: `Out` | `FilterCreate`, `PinCreate`, `PathImageProcessingCreate` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateTranscoderGraph`, `DirectMovieApiCreatePlayerGraph`, `DirectMovieApiCreateLiveGraph` |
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
| `80244130` | `IfCalibrationPathDestroy` | 32 | Breve; unica chiamata a `PathDestroy` | `PathDestroy` | — |
| `80244150` | `IfCalibarationPathGetTime` | 132 |  | `PathSetScale`, `PathSetConversionMode`, `PathSubmit`, `PathGetEstimatedTime` | — |
| `802441d4` | `IfSetDcPool` | 24 |  | — | `DirectMovieApiCreateRecorderGraph` |
| `802441ec` | `IfSetDateStamp` | 32 |  | — | `DirectMovieApiRecorderEnableDateStamp` |
| `8024420c` | `IfGetScalerWindowPadding` | 56 |  | — | — |
| `80244244` | `IfGetScalerDramSize` | 124 |  | `DcuGetOptimizedWidth` | `DirectMovieApiRecorderGetYuvDramSize` |
| `802442c0` | `IfSetScalerSnapshotPool` | 24 |  | — | `DirectMovieApiRecorderSetSnapshotParams` |
| `802442d8` | `IfSetScalerDcScale` | 24 |  | — | — |
| `802442f0` | `IfSetScalerDcFormat` | 24 |  | — | `DirectMovieApiRecorderRun`, `DirectMovieApiCreateRecorderGraph` |
| `80244308` | `Filter` | 1112 | Testi: `Out`, `PostPoneTemp`, `Mpeg4 memory is not enough for truncate !` | `memset`, `FilterGetPin`, `PoolAllocEx`, `_tx_queue_create`, `FilterIsActive` +10 | via puntatore: `CreatePostponeFilter` |
| `80244760` | `CreatePostponeFilter` | 156 | Testi: `Out` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph` |
| `802447fc` | `IfSetTruncateTime` | 64 | Testi: `2truncate %d %d MS` | `Printf_B` | `DirectMovieApiCreateRecorderGraph` |
| `8024483c` | `Filter` | 644 | Chiama tramite puntatore | `memset`, `FilterIsActive`, `PinReceive`, `PinDeliver`, `MediaSampleClone` +3 | via puntatore: `CreateRateFilter` |
| `80244ac0` | `CreateRateFilter` | 168 | Testi: `Capture` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph` |
| `80244b68` | `IfSetCoversionRate` | 28 |  | — | `DirectMovieApiRecorderSetCaptureRate`, `DirectMovieApiGStabilizerSetConversionR…`, `DirectMovieApiTranscoderSetConversionRa…` |
| `80244b84` | `IfSetFastForwardCaptureRate` | 24 |  | — | `DirectMovieApiRecorderSetFFCaptureRate` |
| `80244b9c` | `IfSetDisableRateFilter` | 28 |  | — | `DirectMovieApiRecorderSetDisableRateFil…` |
| `8024599c` | `poolInit` | 24 |  | — | `XML_ParserCreate` |

## Lettore AVI

3 funzioni, da `80259c9c` a `8025a36c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80259c9c` | `get_riff` | 272 | Chiama tramite puntatore | `get_le32`, `url_ftell` | `avi_read_header`, `avi_read_packet` |
| `80259dac` | `get_index` | 1472 |  | `get_le32`, `get_buffer`, `__divdi3`, `avf_malloc_ex`, `__avf_freep` +1 | `avi_read_header` |
| `8025a36c` | `avi_match_key` | 320 | Chiama tramite puntatore | — | `avi_read_packet`, `avi_read_seek_key` |

## Os/Avf/avidec.c

3 funzioni, da `8025a4ac` a `8025b154`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8025a4ac` | `avi_read_header` | 2080 | Testi: `Total play time is %d seconds`, `Frame rate is %d`, `Audio: channels %d bps %d codec id %d, sample ra…` +1. Dati: `codec_bmp_tags`, `mpa_huffcodes_15`, `mpa_huffbits_13` +1 | `get_riff`, `url_feof`, `get_le32`, `url_fskip`, `__avf_freep` +13 | in tabella: `avi_iformat` |
| `8025accc` | `avi_read_packet` | 1160 |  | `memset`, `url_ftell`, `url_feof`, `get_byte`, `url_fskip` +6 | in tabella: `avi_iformat` |
| `8025b154` | `avi_read_close` | 168 |  | `avf_free_ex`, `__avf_freep` | in tabella: `avi_iformat` |

## Tra Os/Avf/avidec.c e Os/Avf/movdec.c

6 funzioni, da `8025b1fc` a `8025b708`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8025b1fc` | `avi_probe` | 300 | Chiama tramite puntatore | — | in tabella: `avi_iformat` |
| `8025b328` | `avi_read_seek` | 472 |  | `Avf_url_fseek` | in tabella: `avi_iformat` |
| `8025b500` | `avi_read_seek_key` | 384 |  | `Avf_url_fseek`, `avi_match_key` | in tabella: `avi_iformat` |
| `8025b680` | `Avf_avidec_init` | 36 | Breve; unica chiamata a `av_register_input_format`. Dati: `avi_iformat` | `av_register_input_format` | `AvfApi_avidec_init` |
| `8025b6a4` | `mov_read_leaf` | 100 |  | `url_fskip` | `mov_read_stsd` |
| `8025b708` | `mov_read_default` | 932 | Chiama tramite puntatore | `url_feof`, `get_be32`, `get_le32`, `url_fskip`, `Avf_url_fseek` +1 | `mov_read_moov`, `mov_read_stsd`, `mov_read_trak`, `mov_read_header` |
