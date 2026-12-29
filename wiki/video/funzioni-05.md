# Video: functions, part 5 of 6

[Home](../README.md) · [Video](README.md) · [previous](funzioni-04.md) · [next](funzioni-06.md)

## Os/Av/mpeg4z.c

22 functions, `80296cbc` to `8029cbac`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80296cbc` | `decoder_get_buffer` | 280 | Data: `hGlobalPool` | `PoolAllocEx`, `MepGetBufferSize` | via pointer: `mpeg4z_decode_init` |
| `80296dd4` | `decoder_release_buffer` | 152 |  | `PoolFreeEx` | via pointer: `mpeg4z_decode_init` |
| `80296e6c` | `find_unused_picture` | 100 | Texts: `Failed assertion '%s' at line %d of '%s'.`, `i<MEP_MAX_PICTURE_COUNT`, `UNT` | `__assfail` | `mpeg4z_frame_start`, `mpeg4z_encode_picture` |
| `80296ed0` | `alloc_picture` | 96 | Texts: `get_buffer() failed %d`. Data: `_libc_data` | `fprintf` | `mpeg4z_frame_start`, `mpeg4z_encode_picture` |
| `80296f30` | `free_picture` | 32 | Calls through a pointer | — | `mpeg4z_common_end`, `mpeg4z_decode_frame_actual` |
| `80296f50` | `mpeg4z_common_end` | 80 |  | `free_picture` | `mpeg4z_decode_end`, `mpeg4z_encode_end` |
| `80296fa0` | `mpeg4z_common_init` | 160 |  | `toupper` | `mpeg4z_decode_init`, `mpeg4z_encode_init` |
| `80297040` | `mpeg4z_frame_start` | 792 | Texts: `warning: first frame is no keyframe`, `releasing zombie picture`, `Failed assertion '%s' at line %d of '%s'.` +1. Data: `_libc_data` | `find_unused_picture`, `alloc_picture`, `fwrite`, `__assfail` | `mpeg4z_decode_frame_actual`, `mpeg4z_encode_picture` |
| `80297358` | `mpeg4z_frame_end` | 156 | Calls through a pointer | `PoolFreeEx` | `mpeg4z_decode_frame_actual`, `mpeg4z_encode_picture` |
| `802973f4` | `mpeg4z_decode_init` | 256 | Data: `hGlobalPool` | `mpeg4z_common_init`, `MepGetBufferGeometry`, `Mpg4DecoderInit` | in a table: `mpeg4z_decoder` |
| `802974f4` | `mpeg4z_decode_end` | 40 |  | `mpeg4z_common_end`, `Mpg4DecoderEnd` | in a table: `mpeg4z_decoder` |
| `8029751c` | `mpeg4z_find_frame_end` | 172 |  | — | `mpeg4z_decode_frame_actual`, `mpeg4z_decode_frame` |
| `802975c8` | `mpeg4z_decode_picture_header` | 4540 | Texts: `startcode: %3X`, `Video Object Start`, `Video Object Layer Start` +40. Data: `mpa_huffbits_13`, `pixel_aspect`, `ff_log2_tab` +2 | `align_get_bits`, `Printf_B`, `show_bits_long`, `__assfail` | `mpeg4z_decode_frame_actual` |
| `80298784` | `mpeg4z_decode_frame_actual` | 1396 | Texts: `Returning since avctx->hurry_up>=5`, `mpeg4z_decode_frame returning - no supplementary…`, `header damaged`. Data: `mpa_huffbits_13` | `free_picture`, `init_get_bits`, `mpeg4z_decode_picture_header`, `Printf_B`, `mpeg4z_find_frame_end` +7 | `mpeg4z_decode_frame` |
| `80298cf8` | `mpeg4z_decode_frame` | 236 |  | `mpeg4z_decode_frame_actual`, `mpeg4z_find_frame_end` | in a table: `mpeg4z_decoder` |
| `80298de4` | `mpeg4z_encode_vol_header` | 5496 | Texts: `Zoran`, `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)` +1. Data: `pixel_aspect` | `ff_mpeg4_stuffing`, `put_string_without_zero`, `put_string`, `__assfail` | `mpeg4z_encode_picture_header` |
| `8029a35c` | `mpeg4z_encode_picture_header` | 3576 | Texts: `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)`, `Os/Av/Include/common.h`. Data: `mpa_huffbits_13` | `__divdi3`, `__moddi3`, `ff_mpeg4_stuffing`, `mpeg4z_encode_vol_header`, `flush_put_bits` +1 | `mpeg4z_encode_picture` |
| `8029b154` | `mpeg4z_set_fcode` | 96 | Data: `uiMpg4FCodeSizes` | — | `mpeg4z_encode_picture` |
| `8029b1b4` | `mpeg4_encode_skip_frame` | 252 |  | `ff_mpeg4_stuffing`, `flush_put_bits` | `mpeg4z_encode_picture` |
| `8029b2b0` | `mpeg4z_encode_picture` | 1540 | Data: `ff_log2_tab` | `init_put_bits`, `find_unused_picture`, `alloc_picture`, `BrcGetTargetRatio`, `mpeg4z_frame_start` +10 | in a table: `mpeg4z_encoder` |
| `8029b8b4` | `mpeg4z_encode_init` | 4856 | Texts: `RE_COUNT`, `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)` +1. Data: `ff_log2_tab`, `hGlobalPool` | `mpeg4z_common_init`, `BrcInit`, `BrcDebugStart`, `MepGetBufferGeometry`, `Mpg4EncoderInit` +8 | in a table: `mpeg4z_encoder` |
| `8029cbac` | `mpeg4z_encode_end` | 228 |  | `BrcDebugEnd`, `Mpg4EncoderEnd`, `mpeg4z_common_end`, `PoolFreeEx` | in a table: `mpeg4z_encoder` |

## Between Os/Av/mpeg4z.c and Os/Av/AvLibRegister.c

1 function, `8029cc90` to `8029cc90`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8029cc90` | `AvLibRegister` | 1092 | Data: `g_pfnAvcodec_init`, `g_pfnAvcodec_open`, `g_pfnAvcodec_close` +65 | — | `RegisterAv` |

## Os/Av/AvLibRegister.c

1 function, `8029d0d4` to `8029d0d4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8029d0d4` | `AvGetCodecInitFn` | 144 | Texts: `function %s in file %s not initialized %d`, `AvGetCodecInitFn`, `function not initialized %d`. Data: `g_pfnAvcodec_init`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `AvLibInitCall`, `ApsAvRegister` |

## Between Os/Av/AvLibRegister.c and Os/Avz/aacencz.c

6 functions, `8029d164` to `8029d204`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8029d164` | `AvLibInitCall` | 32 | Calls through a pointer | `AvGetCodecInitFn` | — |
| `8029d184` | `AvzSetTablesPermanency` | 32 |  | `AvzUnMarkTablesPermanency`, `AvzMarkTablesPermanency` | — |
| `8029d1a4` | `AvzLoadTablesCodec` | 76 | Texts: `Error during loading AVZ tables 0x%08X`. Data: `_libc_data` | `AvzLoadTablesList4Codec`, `fprintf` | — |
| `8029d1f0` | `AvzFreeTablesOfCodec` | 8 | Short; only call is to `AvzFreeTablesListOfCodec` | `AvzFreeTablesListOfCodec` | — |
| `8029d1f8` | `AvzTablesLoad` | 12 | Short; only call is to `AvzInitTablesList2Load` | `AvzInitTablesList2Load` | — |
| `8029d204` | `AvzSetReadResourceCallback` | 8 | Short; only call is to `AvzReadResourceRegisterCallback` | `AvzReadResourceRegisterCallback` | `AvzTablesInit` |

## Os/Avz/aacencz.c

4 functions, `8029dde4` to `8029e1d4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8029dde4` | `aac_encode_init` | 796 | Texts: `Could not malloc config`, `Could not malloc ancillary`, `SAMPLE RATE: %d` +5 | `PoolAllocEx`, `AacInitDefaultConfig`, `Printf_B`, `AacEncOpen`, `memcpy` | in a table: `aacz_encoder` |
| `8029e100` | `aac_encode_end` | 152 | Texts: `aac_encode_end` | `Printf_B`, `AacEncClose`, `PoolFreeEx` | in a table: `aacz_encoder` |
| `8029e198` | `aac_encode_frame_thread` | 60 |  | `AacEncEncodeFrame` | via pointer: `aac_encode_frame` |
| `8029e1d4` | `aac_encode_frame` | 364 | Texts: `psAacEncData failed` | `READ_HW_VER_C10`, `AacEncEncodeFrame`, `PoolAllocEx`, `RunThreadOnCop`, `PoolFreeEx` +1 | in a table: `aacz_encoder` |

## Between Os/Avz/aacencz.c and Os/Avz/Codec10/Drivers/H264/H264Decoder.c

1 function, `8029e340` to `8029e340`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8029e340` | `H264DecoderReset` | 1404 | Data: `uwDecoderSequence`, `uwQpChromaLUT`, `uwDecoderCabacIMbTypeLUT` +1 | `avcodec_decoder_mutex_get`, `PathSetCodecOwnerId`, `CguUnitSetEnabled`, `AvzGetH264GppCabacCode`, `MepLoadCode` +3 | `H264DecoderInit`, `H264DecodeFrame` |

## Os/Avz/Codec10/Drivers/H264/H264Decoder.c

3 functions, `8029e8bc` to `8029f948`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8029e8bc` | `H264DecoderInit` | 400 | Texts: `Error during loading AVZ tables by %s 0x%08X`. Data: `_libc_data`, `pbyVlcBuffer`, `pbyIntraPred` +2 | `AvzLoadTablesList4Codec`, `fprintf`, `avcodec_decoder_mutex_get`, `PoolAllocEx`, `MepCommonInit` +2 | `h264z_decode_frame` |
| `8029ea4c` | `H264DecodeFrame` | 3836 | Texts: `Picture type %d is not defined`, `Mep for frame %d ended due to CABAC decoding err…`, `Mep for frame %d ended due to VLC decoding error…`. Data: `mpa_huffbits_13`, `pbyVlcBuffer`, `hClientVlcIn` +16 | `PathGetCodecOwnerId`, `avcodec_decoder_mutex_get`, `H264DecoderReset`, `CguUnitSetEnabled`, `Printf_B` +12 | `h264z_decode_frame` |
| `8029f948` | `H264DecoderEnd` | 164 | Data: `pbyVlcBuffer`, `pbyIntraPred`, `pbySideInfoBuffer` +1 | `avcodec_decoder_mutex_get`, `MepCommonEnd`, `PoolFreeEx`, `AvzFreeTablesListOfCodec`, `avcodec_decoder_mutex_put` | `h264z_decode_end` |

## Between Os/Avz/Codec10/Drivers/H264/H264Decoder.c and Os/Avz/mpeg1z.c

19 functions, `8029f9ec` to `802a115c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8029f9ec` | `Avz_mep_set_code_buf` | 48 | Data: `sMepCode` | — | via pointer: `AvLibRegister` |
| `8029fa1c` | `IsrMepFrameComplete` | 20 | Short; only call is to `_tx_event_flags_set`. Data: `txMepEvents` | `_tx_event_flags_set` | via pointer: `MepCommonInit` |
| `8029fa30` | `MepLoadCode` | 124 |  | `GetMepCurrentCode`, `SetMepCurrentCode` | `H264DecoderReset`, `Mpg1EncodeFrame`, `Mpg4EncodeFrame`, `Mpg1DecoderReset`, `Mpg4DecoderReset` +1 |
| `8029faac` | `MepLoadQuantizationTable` | 148 |  | — | `Mpg1EncoderInit`, `Mpg4EncoderInit`, `Mpg1DecoderReset`, `Mpg4DecoderReset` |
| `8029fb40` | `MepLoadVlmTable` | 108 |  | — | `H264DecoderReset`, `Mpg1EncoderInit`, `Mpg4EncoderInit`, `Mpg1DecoderReset`, `Mpg4DecoderReset` |
| `8029fbac` | `MepCodeClientsInit` | 292 | Data: `hClientCode`, `hClientConverter` | `DcuClientOpen` | `H264DecodeFrame`, `Mpg1EncodeFrame`, `Mpg4EncodeFrame`, `Mpg1DecodeFrame`, `Mpg4DecodeFrame` +1 |
| `8029fcd0` | `MepCommonInit` | 1896 | Texts: `Mep Events`. Data: `ulMepFrameCounter`, `hClientReconstructedY`, `hClientReconstructedC` +20 | `SetMepCurrentCode`, `DcuClientOpen`, `_tx_isr_register`, `_tx_isr_unmask`, `_tx_event_flags_create` | `H264DecoderInit`, `Mpg1EncoderInit`, `Mpg4EncoderInit`, `Mpg1DecoderInit`, `Mpg4DecoderInit` +1 |
| `802a0438` | `MepGoAndWait` | 496 | Texts: `MEP_EVENT_FRAME_COMPLETE failed!`, `ret = 0x%X, flags = 0x%X, waited for = %uus, fra…`, `Mep wait aborted, assuming no error!`. Data: `gulChipFreq`, `txMepEvents`, `bUnpredictableState.1` +2 | `_tx_counter_get`, `_tx_event_flags_get`, `fwrite`, `fprintf` | `H264DecodeFrame`, `Mpg1EncodeFrame`, `Mpg4EncodeFrame`, `Mpg1DecodeFrame`, `Mpg4DecodeFrame` +1 |
| `802a0628` | `MepCodeClientsEnd` | 40 | Short; only call is to `DcuClientClose`. Data: `hClientConverter`, `hClientCode` | `DcuClientClose` | `H264DecodeFrame`, `Mpg1EncodeFrame`, `Mpg4EncodeFrame`, `Mpg1DecodeFrame`, `Mpg4DecodeFrame` +1 |
| `802a0650` | `MepCommonEnd` | 368 | Data: `hClientForwardRefY`, `hClientBackwardRefY`, `hClientForwardRefC` +19 | `DcuClientClose`, `_tx_isr_unregister`, `_tx_isr_mask`, `_tx_event_flags_delete` | `H264DecoderEnd`, `Mpg1EncoderEnd`, `Mpg4EncoderEnd`, `Mpg1DecoderEnd`, `Mpg4DecoderEnd` +1 |
| `802a07c0` | `MepTemplateInitFrameI` | 436 | Data: `psMepMbStageFrameI` | — | `Mpg1EncoderInit`, `Mpg4EncoderInit`, `H264EncoderInit` |
| `802a0974` | `MepTemplateInitFramePB` | 856 | Data: `psMepMbStageFramePB` | — | `Mpg1EncoderInit`, `Mpg4EncoderInit`, `H264EncoderInit` |
| `802a0ccc` | `MepWriteCodeFifo` | 164 |  | — | `Mpg1EncodeFrame`, `Mpg4EncodeFrame`, `H264EncodeFrame` |
| `802a0d70` | `MepVlmTmemUpdateOffset` | 100 |  | — | — |
| `802a0dd4` | `MepGetBufferSize` | 96 |  | — | `h264z_encode_init`, `h264z_decode_frame`, `decoder_get_buffer`, `mpeg4z_encode_init`, `decoder_get_buffer` +1 |
| `802a0e34` | `MepGetBufferGeometry` | 440 |  | `DcuGetOptimizedWidth` | `h264z_encode_init`, `h264z_decode_init`, `h264z_decode_frame`, `mpeg4z_decode_init`, `mpeg4z_encode_init` +2 |
| `802a0fec` | `put_header` | 360 | Texts: `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)`, `Os/Include/..\Av\Include\/common.h` | `align_put_bits`, `__assfail` | `mpeg1z_encode_picture_header` |
| `802a1154` | `encoder_get_buffer` | 8 | Always returns 0 | — | via pointer: `mpeg1z_encode_init` |
| `802a115c` | `encoder_release_buffer` | 8 |  | — | via pointer: `mpeg1z_encode_init` |

## Os/Avz/mpeg1z.c

19 functions, `802a1164` to `802a3f78`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802a1164` | `decoder_get_buffer` | 280 | Data: `hGlobalPool` | `PoolAllocEx`, `MepGetBufferSize` | via pointer: `mpeg1z_decode_init` |
| `802a127c` | `decoder_release_buffer` | 152 |  | `PoolFreeEx` | via pointer: `mpeg1z_decode_init` |
| `802a1314` | `find_unused_picture` | 100 | Texts: `Failed assertion '%s' at line %d of '%s'.`, `i<MEP_MAX_PICTURE_COUNT`, `E_COUNT` | `__assfail` | `mpeg1z_frame_start`, `mpeg1z_encode_picture` |
| `802a1378` | `alloc_picture` | 96 | Texts: `get_buffer() failed %d`. Data: `_libc_data` | `fprintf` | `mpeg1z_frame_start`, `mpeg1z_encode_picture` |
| `802a13d8` | `free_picture` | 32 | Calls through a pointer | — | `mpeg1z_common_end`, `mpeg1z_decode_frame` |
| `802a13f8` | `mpeg1z_common_end` | 80 |  | `free_picture` | `mpeg1z_decode_end`, `mpeg1z_encode_end` |
| `802a1448` | `mpeg1z_common_init` | 160 |  | `toupper` | `mpeg1z_decode_init`, `mpeg1z_encode_init` |
| `802a14e8` | `mpeg1z_frame_start` | 792 | Texts: `warning: first frame is no keyframe`, `releasing zombie picture`, `Failed assertion '%s' at line %d of '%s'.` +1. Data: `_libc_data` | `find_unused_picture`, `alloc_picture`, `fwrite`, `__assfail` | `mpeg1z_decode_frame`, `mpeg1z_encode_picture` |
| `802a1800` | `mpeg1z_frame_end` | 156 | Calls through a pointer | `PoolFreeEx` | `mpeg1z_decode_frame`, `mpeg1z_encode_picture` |
| `802a189c` | `mpeg1z_decode_init` | 256 | Data: `hGlobalPool` | `mpeg1z_common_init`, `MepGetBufferGeometry`, `Mpg1DecoderInit` | in a table: `mpeg1z_decoder` |
| `802a199c` | `mpeg1z_decode_end` | 40 |  | `mpeg1z_common_end`, `Mpg1DecoderEnd` | in a table: `mpeg1z_decoder` |
| `802a19c4` | `mpeg1z_decode_picture_header` | 2276 | Texts: `startcode: %3X`, `Picture Start Code`, `Slice Start Code` +17 | `align_get_bits`, `Printf_B`, `show_bits_long`, `__assfail` | `mpeg1z_decode_frame` |
| `802a22a8` | `mpeg1z_decode_frame` | 1588 | Texts: `Returning since avctx->hurry_up>=5`, `mpeg1z_decode_frame returning - no supplementary…`, `header damaged` +1. Data: `mpa_huffbits_13` | `free_picture`, `init_get_bits`, `mpeg1z_decode_picture_header`, `Printf_B`, `mpeg1z_frame_start` +6 | in a table: `mpeg1z_decoder` |
| `802a28dc` | `mpeg1z_encode_picture_header` | 3672 | Texts: `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)`, `Os/Include/..\Av\Include\/common.h`. Data: `frame_rate_tab` | `put_header`, `__udivdi3`, `__umoddi3`, `Printf_B`, `__assfail` | `mpeg1z_encode_picture` |
| `802a3734` | `mpeg1z_set_fcode` | 96 | Data: `uiMpg1FCodeSizes` | — | `mpeg1z_encode_picture` |
| `802a3794` | `mpeg1_encode_skip_frame` | 252 |  | `align_put_bits`, `flush_put_bits` | — |
| `802a3890` | `mpeg1z_encode_picture` | 796 |  | `init_put_bits`, `find_unused_picture`, `alloc_picture`, `BrcGetTargetRatio`, `mpeg1z_frame_start` +6 | in a table: `mpeg1z_encoder` |
| `802a3bac` | `mpeg1z_encode_init` | 972 | Data: `frame_rate_tab`, `hGlobalPool` | `mpeg1z_common_init`, `BrcInit`, `BrcDebugStart`, `__divdi3`, `MepGetBufferGeometry` +4 | in a table: `mpeg1z_encoder` |
| `802a3f78` | `mpeg1z_encode_end` | 168 |  | `mpeg1z_common_end`, `PoolFreeEx`, `BrcDebugEnd`, `Mpg1EncoderEnd` | in a table: `mpeg1z_encoder` |

## Os/Avz/Codec10/Drivers/Mpeg1/Mpg1Encoder.c

6 functions, `802a4020` to `802a55a8`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802a4020` | `Mpg1EncoderInit` | 1152 | Texts: `Error during loading AVZ tables by %s 0x%08X`. Data: `_libc_data`, `byMotionPenaltyDmvCost`, `bUnpredictableState.1` +12 | `AvzLoadTablesList4Codec`, `fprintf`, `PathSetCodecOwnerId`, `CguUnitSetEnabled`, `MepCommonInit` +7 | `mpeg1z_encode_init` |
| `802a44a0` | `Mpg1EncodeConfigFrameI` | 136 | Data: `psMepMbStageFrameI`, `hClientFifoRead2` | `DcuClientSet` | `Mpg1EncodeFrame` |
| `802a4528` | `Mpg1EncodeConfigFrameP` | 700 | Data: `uiMpg1FCodeSizes`, `hClientFifoRead2`, `psMepMbStageFramePB` | `DcuClientSet` | `Mpg1EncodeFrame` |
| `802a47e4` | `Mpg1EncodeConfigFrameB` | 760 | Data: `uiMpg1FCodeSizes`, `hClientFifoRead2`, `psMepMbStageFramePB` | `DcuClientSet` | `Mpg1EncodeFrame` |
| `802a4adc` | `Mpg1EncodeFrame` | 2764 | Texts: `CaptAV(%x), PreFAV(%x)`. Data: `gulChipFreq`, `hClientConverter`, `hClientReconstructedY` +10 | `PathGetCodecOwnerId`, `CguUnitSetEnabled`, `MepWriteCodeFifo`, `MepCodeClientsInit`, `DcuClientSet` +14 | `mpeg1z_encode_picture` |
| `802a55a8` | `Mpg1EncoderEnd` | 96 | Data: `psMepMbStageFrameI`, `psMepMbStageFramePB` | `MepCommonEnd`, `PoolFreeEx`, `AvzFreeTablesListOfCodec` | `mpeg1z_encode_end` |

## Os/Avz/Codec10/Drivers/Mpeg4/Mpg4Encoder.c

6 functions, `802a5608` to `802a71a8`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802a5608` | `Mpg4EncoderInit` | 1752 | Texts: `Error during loading AVZ tables by %s 0x%08X`. Data: `gulChipFreq`, `uiMbCycleTime`, `byMotionPenaltyDmvCost` +21 | `AvzLoadTablesList4Codec`, `PathSetCodecOwnerId`, `CguUnitSetEnabled`, `MepCommonInit`, `MepLoadQuantizationTable` +7 | `mpeg4z_encode_init` |
| `802a5ce0` | `Mpg4EncodeConfigFrameI` | 148 | Data: `psMepMbStageFrameI`, `hClientFifoRead2` | `DcuClientSet` | `Mpg4EncodeFrame` |
| `802a5d74` | `Mpg4EncodeConfigFrameP` | 940 | Data: `uiMpg4FCodeSizes`, `psMepMbStageFramePB`, `hClientFifoRead2` | `DcuClientSet` | `Mpg4EncodeFrame` |
| `802a6120` | `Mpg4EncodeConfigFrameB` | 916 | Data: `uiMpg4FCodeSizes`, `psMepMbStageFramePB`, `hClientFifoRead2` | `DcuClientSet` | `Mpg4EncodeFrame` |
| `802a64b4` | `Mpg4EncodeFrame` | 3316 | Data: `mpa_huffbits_8`, `psMepMbStageFrameIQuarter`, `mpa_huffbits_13` +18 | `PathGetCodecOwnerId`, `CguUnitSetEnabled`, `MepWriteCodeFifo`, `MepCodeClientsInit`, `DcuClientSet` +13 | `mpeg4z_encode_picture` |
| `802a71a8` | `Mpg4EncoderEnd` | 120 | Data: `psMepMbStageFrameIFull`, `psMepMbStageFramePB`, `psMepMbStageFrameIQuarter` | `MepCommonEnd`, `PoolFreeEx`, `AvzFreeTablesListOfCodec` | `mpeg4z_encode_end` |

## Os/Avz/aacdecz.c

4 functions, `802a7220` to `802a7480`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802a7220` | `aac_decode_init` | 348 |  | `PoolAllocEx`, `CreateBitStream`, `memset`, `CAacDecoderOpen` | in a table: `aacz_decoder` |
| `802a737c` | `aac_decode_end` | 184 |  | `DeleteBitStream`, `PoolFreeEx`, `closeSBR` | in a table: `aacz_decoder` |
| `802a7434` | `aac_decode_frame_thread` | 76 |  | `CAacDecoder_DecodeFrame` | via pointer: `aac_decode_frame` |
| `802a7480` | `aac_decode_frame` | 1128 | Texts: `psAacDecData failed`, `AAC error: ADTS header detected, ignoring` | `FeedBuffer`, `READ_HW_VER_C10`, `CAacDecoder_DecodeFrame`, `interleaveSamples`, `CAacDecoderInit` +7 | in a table: `aacz_decoder` |

## Between Os/Avz/aacdecz.c and Os/Avz/jpegz.c

1 function, `802a78e8` to `802a78e8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802a78e8` | `jpegz_decode_init` | 24 |  | — | in a table: `jpegz_decoder` |

## Os/Avz/jpegz.c

2 functions, `802a7900` to `802a7c88`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802a7900` | `jpegz_decode_frame` | 904 | Texts: `Failed assertion '%s' at line %d of '%s'.`, `(bBaseline == TRUE) && (uwSize[0] != 0) && (uwSi…`, `ine == TRUE) && (uwSize[0] != 0) && (uwSize[1] !…` +1. Data: `mpa_huffbits_13` | `memset`, `__assfail`, `Printf_B`, `PathCreate`, `PathSubmit` +4 | in a table: `jpegz_decoder` |
| `802a7c88` | `jpegz_decode_end` | 64 |  | `PoolFreeEx` | in a table: `jpegz_decoder` |

## Between Os/Avz/jpegz.c and Os/Avz/AvzResource.c

6 functions, `802a7cc8` to `802a8a94`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802a7cc8` | `BrcV1Init` | 284 |  | — | — |
| `802a7de4` | `BrcV1GetTargetRatio` | 2684 |  | — | `BrcGetTargetRatio` |
| `802a8860` | `BrcV1Feedback` | 540 |  | `Log2` | `BrcFeedback` |
| `802a8a7c` | `AvzGetReadResourceFunction` | 12 | Returns `g_ResourceReadCallback` | — | `AvzReadResource` |
| `802a8a88` | `AvzGetMemoryPoolMode` | 12 | Returns `g_bPoolAllocationMode` | — | `AvzGetMemoryPool`, `AvzPoolCreate`, `AvzPoolDestroy` |
| `802a8a94` | `AvzGetMemoryPool` | 64 | Data: `hGlobalPool`, `hResourcePool` | `AvzGetMemoryPoolMode` | `AvzFreeResource`, `AvzReadResource` |

## Os/Avz/AvzResource.c

4 functions, `802a8ad4` to `802a8c84`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802a8ad4` | `AvzFreeResource` | 72 | Data: `allocatedSize4Tables` | `AvzGetMemoryPool`, `PoolFreeEx` | `AvzFreeTablesList`, `AvzFreeTablesListOfCodec` |
| `802a8b1c` | `AvzReadResource` | 348 | Texts: `Error during reading file %s, read %d bytes`. Data: `allocatedSize4Tables`, `_libc_data` | `AvzGetReadResourceFunction`, `AvzGetMemoryPool`, `PoolAllocEx`, `memset`, `fprintf` | `AvzInitTablesList2Load`, `AvzLoadTablesList4Codec` |
| `802a8c78` | `AvzSetMemoryPoolMode` | 12 | Sets `g_bPoolAllocationMode` | — | `AvzPoolCreate`, `AvzResourceAllocPoolMode` |
| `802a8c84` | `AvzPoolCreate` | 136 | Data: `hGlobalPool`, `hResourcePool` | `AvzGetMemoryPoolMode`, `PoolCreateEx`, `AvzSetMemoryPoolMode` | `AvzInitTablesList2Load` |

## Between Os/Avz/AvzResource.c and Os/Avz/Codec10/Drivers/Mpeg1/Mpg1Decoder.c

6 functions, `802a8d0c` to `802a8e80`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802a8d0c` | `AvzPoolDestroy` | 52 | Data: `hResourcePool` | `AvzGetMemoryPoolMode`, `PoolDestroy` | — |
| `802a8d40` | `AvzReadResourceRegisterCallback` | 12 | Sets `g_ResourceReadCallback` | — | `AvzSetReadResourceCallback` |
| `802a8d4c` | `CabacLoadTable` | 52 |  | — | `H264DecodeFrame`, `H264EncodeFrame` |
| `802a8d80` | `Clip` | 28 |  | — | `CabacCreateTable` |
| `802a8d9c` | `CabacCreateTable` | 228 | Data: `sCabacMN` | `Clip` | `H264DecodeFrame`, `H264EncodeFrame` |
| `802a8e80` | `Mpg1DecoderReset` | 488 | Data: `wMpeg1QtIntra`, `byMpeg1DqtIntra`, `wMpeg1QtInter` +3 | `PathSetCodecOwnerId`, `CguUnitSetEnabled`, `MepLoadQuantizationTable`, `AvzGetMpg1GppCode`, `MepLoadCode` +2 | `Mpg1DecoderInit`, `Mpg1DecodeFrame` |

## Os/Avz/Codec10/Drivers/Mpeg1/Mpg1Decoder.c

2 functions, `802a9068` to `802a90fc`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802a9068` | `Mpg1DecoderInit` | 148 | Texts: `Error during loading AVZ tables by %s 0x%08X`. Data: `_libc_data` | `AvzLoadTablesList4Codec`, `fprintf`, `MepCommonInit`, `Mpg1DecoderReset` | `mpeg1z_decode_init` |
| `802a90fc` | `Mpg1DecodeFrame` | 1544 | Texts: `Mep for frame %d ended due to VLC decoding error…`. Data: `gulChipFreq`, `hClientReconstructedY`, `hClientReconstructedC` +6 | `PathGetCodecOwnerId`, `Mpg1DecoderReset`, `CguUnitSetEnabled`, `MepCodeClientsInit`, `DcuClientSet` +8 | `mpeg1z_decode_frame` |

## Between Os/Avz/Codec10/Drivers/Mpeg1/Mpg1Decoder.c and Os/Avz/Codec10/Drivers/Mpeg4/Mpg4Decoder.c

2 functions, `802a9704` to `802a972c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802a9704` | `Mpg1DecoderEnd` | 40 |  | `MepCommonEnd`, `AvzFreeTablesListOfCodec` | `mpeg1z_decode_end` |
| `802a972c` | `Mpg4DecoderReset` | 644 | Data: `wMpeg4QtIntra`, `byMpeg4DqtIntra`, `wMpeg4QtInter` +6 | `PathSetCodecOwnerId`, `CguUnitSetEnabled`, `MepLoadQuantizationTable`, `AvzGetMpg4GppCode`, `MepLoadCode` +2 | `Mpg4DecoderInit`, `Mpg4DecodeFrame` |

## Os/Avz/Codec10/Drivers/Mpeg4/Mpg4Decoder.c

2 functions, `802a99b0` to `802a9a44`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802a99b0` | `Mpg4DecoderInit` | 148 | Texts: `Error during loading AVZ tables by %s 0x%08X`. Data: `_libc_data` | `AvzLoadTablesList4Codec`, `fprintf`, `MepCommonInit`, `Mpg4DecoderReset` | `mpeg4z_decode_init` |
| `802a9a44` | `Mpg4DecodeFrame` | 2068 | Texts: `Mep for frame %d ended due to VLC decoding error…`. Data: `hClientConverter`, `hClientReconstructedY`, `hClientReconstructedC` +7 | `PathGetCodecOwnerId`, `Mpg4DecoderReset`, `CguUnitSetEnabled`, `MepCodeClientsInit`, `DcuClientSet` +8 | `mpeg4z_decode_frame_actual` |

## Between Os/Avz/Codec10/Drivers/Mpeg4/Mpg4Decoder.c and Os/Avz/brcz.c

1 function, `802aa258` to `802aa258`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802aa258` | `Mpg4DecoderEnd` | 40 |  | `MepCommonEnd`, `AvzFreeTablesListOfCodec` | `mpeg4z_decode_end` |

## Os/Avz/brcz.c

1 function, `802aa280` to `802aa280`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802aa280` | `BrcInit` | 292 | Texts: `V1 algorithm is not supported` | `OsSysHaltEx`, `BrcCbrInit` | `h264z_encode_init`, `mpeg4z_encode_init`, `mpeg1z_encode_init` |

## Between Os/Avz/brcz.c and Os/Avz/Codec10/Drivers/H264/H264Encoder.c

4 functions, `802aa3a4` to `802aa46c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802aa3a4` | `BrcGetTargetRatio` | 108 |  | `BrcV1GetTargetRatio`, `BrcCbrGetTargetRatio` | `h264z_encode_picture`, `mpeg4z_encode_picture`, `mpeg1z_encode_picture` |
| `802aa410` | `BrcFeedback` | 60 |  | `BrcV1Feedback`, `BrcCbrFeedback` | `h264z_encode_picture`, `mpeg4z_encode_picture`, `mpeg1z_encode_picture` |
| `802aa44c` | `BrcDebugStart` | 32 |  | `BrcCbrDebugStart` | `h264z_encode_init`, `mpeg4z_encode_init`, `mpeg1z_encode_init` |
| `802aa46c` | `BrcDebugEnd` | 32 |  | `BrcCbrDebugEnd` | `h264z_encode_end`, `mpeg4z_encode_end`, `mpeg1z_encode_end` |

## Os/Avz/Codec10/Drivers/H264/H264Encoder.c

4 functions, `802aa48c` to `802ac860`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802aa48c` | `H264EncoderInit` | 1992 | Texts: `Error during loading AVZ tables by %s 0x%08X`. Data: `gulChipFreq`, `uiMbCycleTime`, `byMotionPenaltyDmvCost` +24 | `AvzLoadTablesList4Codec`, `PathSetCodecOwnerId`, `CguUnitSetEnabled`, `MepCommonInit`, `PoolAllocEx` +4 | `h264z_encode_init` |
| `802aac54` | `H264EncodeConfigFrameB` | 904 | Data: `psMepMbStageFramePB`, `hClientFifoRead2` | `DcuClientSet` | `H264EncodeFrame` |
| `802aafdc` | `H264EncodeFrame` | 6276 | Texts: `[VCLD] - Start`, `[VCLD] - Stop`, `pore` +1. Data: `psMepMbStageFrameIFull`, `psMepMbStageFrameI`, `uwQpChromaLUT` +25 | `PathGetCodecOwnerId`, `CguUnitSetEnabled`, `CabacCreateTable`, `CabacLoadTable`, `MepWriteCodeFifo` +18 | `h264z_encode_picture` |
| `802ac860` | `H264EncoderEnd` | 192 | Data: `psMepMbStageFrameIFull`, `psMepMbStageFrameIQuarter`, `psMepMbStageFramePB` +3 | `MepCommonEnd`, `PoolFreeEx`, `AvzFreeTablesListOfCodec` | `h264z_encode_end` |

## Between Os/Avz/Codec10/Drivers/H264/H264Encoder.c and Os/Avz/BrcCbr.c

32 functions, `802ac920` to `802ad99c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802ac920` | `_AvzMarkTableLoaded` | 20 | Data: `uiCodecsTableInMemory` | — | `AvzInitTablesList2Load`, `AvzLoadTablesList4Codec` |
| `802ac934` | `_AvzMarkTableUnLoaded` | 24 | Data: `uiCodecsTableInMemory` | — | `AvzFreeTablesListOfCodec` |
| `802ac94c` | `_AvzIsTableAlreadyLoaded` | 20 | Data: `uiCodecsTableInMemory` | — | `AvzLoadTablesList4Codec`, `AvzFreeTablesListOfCodec` |
| `802ac960` | `AvzMarkTablesPermanency` | 20 | Data: `guiTablesPermanency` | — | `AvzSetTablesPermanency` |
| `802ac974` | `AvzUnMarkTablesPermanency` | 24 | Data: `guiTablesPermanency` | — | `AvzSetTablesPermanency` |
| `802ac98c` | `AvzResourceAllocPoolMode` | 8 | Short; only call is to `AvzSetMemoryPoolMode` | `AvzSetMemoryPoolMode` | — |
| `802ac994` | `_AvzIsTablePermanent` | 20 | Data: `guiTablesPermanency` | — | `AvzFreeTablesListOfCodec` |
| `802ac9a8` | `AvzInitTablesList2Load` | 132 | Data: `g_ulTableSizes`, `g_pulTablesList`, `g_szFileNameList` | `AvzPoolCreate`, `AvzReadResource`, `_AvzMarkTableLoaded` | `AvzTablesLoad` |
| `802aca2c` | `AvzLoadTablesList4Codec` | 1080 | Texts: `AvzTableLoad: Error code 0x%08X`. Data: `g_ulTableSizesH264Enc`, `g_pulTablesListH264Enc`, `g_szFileNameListH264Enc` +16 | `_AvzIsTableAlreadyLoaded`, `AvzReadResource`, `_AvzMarkTableLoaded`, `fprintf` | `AvzLoadTablesCodec`, `H264DecoderInit`, `Mpg1EncoderInit`, `Mpg4EncoderInit`, `Mpg1DecoderInit` +2 |
| `802ace64` | `AvzFreeTablesList` | 112 | Data: `g_ulTableSizes`, `g_pulTablesList` | `AvzFreeResource` | — |
| `802aced4` | `AvzFreeTablesListOfCodec` | 840 | Data: `g_ulTableSizesMpeg4Dec`, `g_pulTablesListMpeg4Dec`, `g_ulTableSizesH264Enc` +9 | `_AvzIsTableAlreadyLoaded`, `_AvzIsTablePermanent`, `AvzFreeResource`, `_AvzMarkTableUnLoaded` | `AvzFreeTablesOfCodec`, `H264DecoderEnd`, `Mpg1EncoderEnd`, `Mpg4EncoderEnd`, `Mpg1DecoderEnd` +2 |
| `802ad21c` | `AvzGetH264BCode` | 96 | Texts: `Uninitialized table %s %d`, `AvzGetH264BCode`. Data: `gpulH264BCode`, `_libc_data` | `fprintf` | `H264EncodeFrame` |
| `802ad27c` | `AvzGetH264BV0Code` | 96 | Texts: `Uninitialized table %s %d`, `AvzGetH264BV0Code`. Data: `gpulH264BV0Code`, `_libc_data` | `fprintf` | `H264EncodeFrame` |
| `802ad2dc` | `AvzGetH264GppCabacCode` | 96 | Texts: `Uninitialized table %s %d`, `AvzGetH264GppCabacCode`. Data: `gpulH264GppCabacCode`, `_libc_data` | `fprintf` | `H264DecoderReset` |
| `802ad33c` | `AvzGetH264ICode` | 96 | Texts: `Uninitialized table %s %d`, `AvzGetH264ICode`. Data: `gpulH264ICode`, `_libc_data` | `fprintf` | `H264EncodeFrame` |
| `802ad39c` | `AvzGetH264IV0Code` | 96 | Texts: `Uninitialized table %s %d`, `AvzGetH264IV0Code`. Data: `gpulH264IV0Code`, `_libc_data` | `fprintf` | `H264EncodeFrame` |
| `802ad3fc` | `AvzGetH264PCode` | 96 | Texts: `Uninitialized table %s %d`, `AvzGetH264PCode`. Data: `gpulH264PCode`, `_libc_data` | `fprintf` | `H264EncodeFrame` |
| `802ad45c` | `AvzGetH264PV0Code` | 96 | Texts: `Uninitialized table %s %d`, `AvzGetH264PV0Code`. Data: `gpulH264PV0Code`, `_libc_data` | `fprintf` | `H264EncodeFrame` |
| `802ad4bc` | `AvzGetH264VldCodeMemory` | 96 | Texts: `Uninitialized table %s %d`, `AvzGetH264VldCodeMemory`. Data: `gpulH264VldCodeMemory`, `_libc_data` | `fprintf` | `H264DecoderReset` |
| `802ad51c` | `AvzGetMpg1BCode` | 96 | Texts: `Uninitialized table %s %d`, `AvzGetMpg1BCode`. Data: `gpulMpg1BCode`, `_libc_data` | `fprintf` | `Mpg1EncodeFrame` |
| `802ad57c` | `AvzGetMpg1GppCode` | 96 | Texts: `Uninitialized table %s %d`, `AvzGetMpg1GppCode`. Data: `gpulMpg1GppCode`, `_libc_data` | `fprintf` | `Mpg1DecoderReset` |
| `802ad5dc` | `AvzGetMpg1ICode` | 96 | Texts: `Uninitialized table %s %d`, `AvzGetMpg1ICode`. Data: `gpulMpg1ICode`, `_libc_data` | `fprintf` | `Mpg1EncodeFrame` |
| `802ad63c` | `AvzGetMpg1VldCodeMemory` | 96 | Texts: `Uninitialized table %s %d`, `AvzGetMpg1VldCodeMemory`. Data: `gpulMpg1VldCodeMemory`, `_libc_data` | `fprintf` | `Mpg1DecoderReset` |
| `802ad69c` | `AvzGetMpg1VlceCodeMemory` | 96 | Texts: `Uninitialized table %s %d`, `AvzGetMpg1VlceCodeMemory`. Data: `gpulMpg1VlceCodeMemory`, `_libc_data` | `fprintf` | `Mpg1EncoderInit` |
| `802ad6fc` | `AvzGetMpg1PCode` | 96 | Texts: `Uninitialized table %s %d`, `AvzGetMpg1PCode`. Data: `gpulMpg1PCode`, `_libc_data` | `fprintf` | `Mpg1EncodeFrame` |
| `802ad75c` | `AvzGetMpg4GppCode` | 96 | Texts: `Uninitialized table %s %d`, `AvzGetMpg4GppCode`. Data: `gpulMpg4GppCode`, `_libc_data` | `fprintf` | `Mpg4DecoderReset` |
| `802ad7bc` | `AvzGetMpg4ICode` | 96 | Texts: `Uninitialized table %s %d`, `AvzGetMpg4ICode`. Data: `gpulMpg4ICode`, `_libc_data` | `fprintf` | `Mpg4EncodeFrame` |
| `802ad81c` | `AvzGetMpg4VldCodeMemory` | 96 | Texts: `Uninitialized table %s %d`, `AvzGetMpg4VldCodeMemory`. Data: `gpulMpg4VldCodeMemory`, `_libc_data` | `fprintf` | `Mpg4DecoderReset` |
| `802ad87c` | `AvzGetMpg4BCode` | 96 | Texts: `Uninitialized table %s %d`, `AvzGetMpg4BCode`. Data: `gpulMpg4BCode`, `_libc_data` | `fprintf` | `Mpg4EncodeFrame` |
| `802ad8dc` | `AvzGetMpg4VlceCodeMemory` | 96 | Texts: `Uninitialized table %s %d`, `AvzGetMpg4VlceCodeMemory`. Data: `gpulMpg4VlceCodeMemory`, `_libc_data` | `fprintf` | `Mpg4EncoderInit` |
| `802ad93c` | `AvzGetMpg4PCode` | 96 | Texts: `Uninitialized table %s %d`, `AvzGetMpg4PCode`. Data: `gpulMpg4PCode`, `_libc_data` | `fprintf` | `Mpg4EncodeFrame` |
| `802ad99c` | `GetQstep` | 100 | Data: `iQp2Qstep.0` | — | `BrcCbrInit` |

## Os/Avz/BrcCbr.c

1 function, `802ada00` to `802ada00`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802ada00` | `BrcCbrInit` | 1528 | Texts: `CR: %d, BR: %d, FR: %d, T0: %d, SIZE: %dx%d`, `Unknown HRD mode in BrcInit. Unexpected results.…`, `uwLpfMaxIndex[3*iIndex] != 0` | `Printf_B`, `GetQstep`, `__assfail` | `BrcInit` |

## Between Os/Avz/BrcCbr.c and Os/Dpof/DpofJob.c

9 functions, `802adff8` to `802af95c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802adff8` | `BrcCbrLimitQuant` | 92 |  | — | `BrcCbrSetQuantiser` |
| `802ae054` | `BrcCbrInterpolate` | 176 |  | `Log2` | `BrcCbrCalcQuantiser` |
| `802ae104` | `BrcCbrSortSizes` | 120 |  | — | `BrcCbrCalcQuantiser` |
| `802ae17c` | `BrcCbrCalcQuantiser` | 416 |  | `BrcCbrSortSizes`, `BrcCbrInterpolate` | `BrcCbrSetQuantiser` |
| `802ae31c` | `BrcCbrSetQuantiser` | 832 |  | `BrcCbrLimitQuant`, `BrcCbrCalcQuantiser`, `__udivdi3` | `BrcCbrGetTargetRatio` |
| `802ae65c` | `BrcCbrGetTargetRatio` | 2648 | Texts: `Unknown frame type` | `BrcCbrSetQuantiser`, `__divdi3`, `Printf_B` | `BrcGetTargetRatio` |
| `802af0b4` | `BrcCbrFeedback` | 2208 |  | `__divdi3` | `BrcFeedback` |
| `802af954` | `BrcCbrDebugStart` | 8 | Empty: does nothing | — | `BrcDebugStart` |
| `802af95c` | `BrcCbrDebugEnd` | 8 | Empty: does nothing | — | `BrcDebugEnd` |

## Zcam/Zmovie/Services/ApsAv.c

4 functions, `8030effc` to `8030f8c4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8030effc` | `ApsDcfAccessCachedAvInfo` | 524 | Texts: `Failed assertion '%s' at line %d of '%s'.`, `psAvInfo != NULL`, `puiFileType != NULL`. Data: `uiCacheTime.2`, `szCachedName.0`, `sAvInfo.1` +1 | `_tx_counter_get`, `strcpy`, `PoolFreeEx`, `strcmp`, `__assfail` | `ApsDcfGetAvInfo` |
| `8030f208` | `ApsDcfGetAvInfo` | 1716 | Texts: `mov`, `AvInputOpenFile failed to open %s`. Data: `gbMp3SupportMpeg25` | `memset`, `ApsDcfAccessCachedAvInfo`, `AvGetOpenInputFileFn`, `HceIsMpegSupported`, `__udivdi3` +6 | `IndexDrawObject`, `DirectDecompressAudioFile`, `DirectAudioFileInfoGet`, `AppDcfGetFileType`, `ThreadAvAudioPlayDecoder` +2 |
| `8030f8bc` | `ApsAvLoadMepCodeBuf` | 8 | Always returns 0 | — | `ApsAvGetFirstFrame`, `StillMpeg4Main`, `ApsEditMovieConvertMovieFrame`, `BrowseMpeg4Main` |
| `8030f8c4` | `ApsAvGetFirstFrame` | 1032 | Texts: `zoom` | `ApsAvLoadMepCodeBuf`, `AvGetMepSetCodeBufFn`, `AvGetOpenInputFileFn`, `AvGetReadSeekFn`, `AvGetCodecFindDecoderFn` +7 | `ApsLoadObject`, `ApsQuasiLoadObject` |

## Between Zcam/Zmovie/Services/ApsAv.c and Zcam/Zmovie/Still/Video.c

10 functions, `8030fccc` to `8030fe38`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8030fccc` | `ApsAvLoadCopCodeBuf` | 8 | Always returns 0 | — | `MonitorTapeRecorder`, `StillMpeg4Main` |
| `8030fcd4` | `StillVideoDramCaptureInit` | 56 |  | `MovieGetCaps`, `MovieSetCaps` | `StillVideoInit` |
| `8030fd0c` | `StillDramVideoSetDataSizeToWrite` | 44 | Short; only call is to `MovieGetCaps` | `MovieGetCaps` | `StillVideoStart`, `MemoryWriterToFile`, `MemoryWriterAudioToDram`, `StillEncoderMain` |
| `8030fd38` | `StillDramVideoGetDataSizeToWrite` | 32 | Short; only call is to `MovieGetCaps` | `MovieGetCaps` | `MemoryWriterToFile`, `MemoryWriterAudioToDram`, `StillEncoderMain` |
| `8030fd58` | `StillDramVideoSetVideoPool` | 44 | Short; only call is to `MovieGetCaps` | `MovieGetCaps` | `StillVideoDramCreatePool`, `StillVideoDramReleasePool` |
| `8030fd84` | `StillDramVideoGetVideoPool` | 32 | Short; only call is to `MovieGetCaps` | `MovieGetCaps` | `StillVideoDramReleasePool`, `MemoryWriterAudioToDram`, `StillEncoderMain` |
| `8030fda4` | `StillDramVideoSetVideoPoolSize` | 44 | Short; only call is to `MovieGetCaps` | `MovieGetCaps` | `ApsAviSetDramVideoPoolSize` |
| `8030fdd0` | `StillDramVideoGetVideoPoolSize` | 32 | Short; only call is to `MovieGetCaps` | `MovieGetCaps` | `StillDramVideoGetQueBufferSize`, `StillVideoDramCreatePool`, `ApsAviSetDramVideoPoolSize`, `ApsAviGetDramVideoPoolSize` |
| `8030fdf0` | `StillDramVideoGetQueBufferSize` | 72 |  | `StillDramVideoGetVideoPoolSize` | `StillDramVideoCreateAudioQue`, `StillVideoStart` |
| `8030fe38` | `IsDramVideoMode` | 32 | Short; only call is to `MovieGetCaps` | `MovieGetCaps` | `StillDramVideoCreateAudioQue`, `StillVideoStop`, `StillVideoStart`, `ApsAviWriteChunk`, `StillWriterStart` +2 |

## Zcam/Zmovie/Still/Video.c

14 functions, `8030fe58` to `80310d0c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8030fe58` | `StillDramVideoCreateAudioQue` | 160 | Texts: `AudioFramesQueue` | `MovieGetCaps`, `IsDramVideoMode`, `StillDramVideoGetQueBufferSize`, `PoolAllocEx`, `_tx_queue_create` | `StillVideoStart` |
| `8030fef8` | `StillVideoDramCreatePool` | 156 | Texts: `video pool create successfully!`, `video pool create fail!`. Data: `hGlobalPool` | `StillDramVideoGetVideoPoolSize`, `PoolCreateEx`, `Printf_B`, `StillDramVideoSetVideoPool` | `StillVideoStart` |
| `8030ff94` | `StillVideoDramReleasePool` | 84 |  | `StillDramVideoGetVideoPool`, `PoolDestroy`, `StillDramVideoSetVideoPool` | `StillVideoStop` |
| `8030ffe8` | `VideoTimeout` | 88 | Data: `bAviAudioDummy`, `bStillVideoAbort` | `MovieGetCaps`, `MovieSetCaps` | via pointer: `StillVideoProcessTimer` |
| `80310040` | `StillVideoSetDisplayWindow` | 296 |  | `MovieGetCaps` | `StillOnDisplayWindow` |
| `80310168` | `StillVideoUpdateDisplayWindow` | 984 |  | `LayerGetHandle`, `MovieGetCaps`, `LayerHold`, `LayerGetScaleRatio`, `DisplayGetCaps` +3 | `StillVideoStart`, `StillStreamMain`, `StillEncoderMain` |
| `80310540` | `StillGetVideoCompressedQueueSize` | 152 |  | `MovieGetCaps` | `StillVideoStart`, `DefaultWriterMain`, `VideoWriterMain`, `StillEncoderMain` |
| `803105d8` | `StillVideoProcessTimer` | 140 | Texts: `VideoTimer` | `MovieGetCaps`, `TimerCreate`, `MovieSetCaps` | `StillVideoStart`, `StillVideoSetParam` |
| `80310664` | `StillVideoStop` | 1228 | Data: `txProcessedFramesQueue`, `pbyFramesQueueBuffer`, `txEmptyFramesQueue` +6 | `MovieGetCaps`, `LayerGetHandle`, `TimerDestroy`, `_tx_queue_receive`, `PoolFreeEx` +23 | `StillOnModeEnd` |
| `80310b30` | `StillVideoInit` | 408 | Data: `guwMjpegFormat` | `MovieGetCaps`, `MovieSetCaps`, `StillVideoDramCaptureInit` | `AppInitMovie` |
| `80310cc8` | `StillVideoFrameInit` | 8 |  | — | `StillEncoderMain` |
| `80310cd0` | `StillVideoSetFrameAttr` | 44 |  | — | `StillEncoderMain` |
| `80310cfc` | `StillVideoGetFrameAttr` | 16 |  | — | `MemoryWriterToFile` |
| `80310d0c` | `StillVideoStart` | 1960 | Texts: `ProcessedFramesQueue`, `EmptyFramesQueue`, `LdcFramesQueue` +6. Data: `txProcessedFramesQueue`, `pbyFramesQueueBuffer`, `txEmptyFramesQueue` +13 | `StillRawVideoStart`, `LayerGetHandle`, `MovieGetCaps`, `MovieSetCaps`, `StillGetVideoCompressedQueueSize` +35 | `StillStartMode` |

## Between Zcam/Zmovie/Still/Video.c and Zcam/Zmovie/Services/ApsAvi.c

14 functions, `803114b4` to `80311a80`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `803114b4` | `StillVideoSetMicroStepRes` | 52 |  | `MovieSetCaps` | `StillOnSetImageSize` |
| `803114e8` | `StillVideoGetMicroStepRes` | 68 |  | `MovieGetCaps` | `ApsAviOpenFileWrite` |
| `8031152c` | `StillVideoSetAudioEndMuteSec` | 12 | Short; only call is to `MovieSetCaps` | `MovieSetCaps` | `StillVideoSetParam` |
| `80311538` | `StillVideoGetAudioEndMuteSec` | 44 | Short; only call is to `MovieGetCaps` | `MovieGetCaps` | — |
| `80311564` | `StillVideoSetParam` | 652 | Data: `uiStillMode`, `bAviPause`, `sVideoParam` | `MovieGetCaps`, `MovieSetCaps`, `StillVideoProcessTimer`, `StillVideoSetAudioEndMuteSec` | `StillOnModeStart`, `StillOnSetMJPEGParam`, `ClipWriterMain` |
| `803117f0` | `StillVideoGetParam` | 208 | Data: `bAviPause`, `sVideoParam` | `MovieGetCaps` | `StillGetMjpegEncodeFlags`, `StoreAviResumeData`, `GetAviResumeData`, `VideoOpenFileAppend`, `ClipWriterMain` +1 |
| `803118c0` | `StillGetMjpegEncodeFlags` | 40 | Short; only call is to `StillVideoGetParam` | `StillVideoGetParam` | `DirectCreateMovieFrame`, `DirectAviCreateFrame`, `StillEncoderMain` |
| `803118e8` | `ApsAviSetMaxFileSizeMargin` | 12 | Sets `ulMaxFileSizeMargin` | — | `AppSetParamLong` |
| `803118f4` | `ApsAviGetMaxFileSizeMargin` | 12 | Returns `ulMaxFileSizeMargin` | — | `ApsSetFileSizeLimit` |
| `80311900` | `ApsSetFileSizeLimit` | 124 | Data: `guiAppMaxFileSizeInK`, `uiAviFileSizeLimitInK` | `ApsAviGetMaxFileSizeMargin` | `ApsAviCheckReachedMaxFileSize` |
| `8031197c` | `ApsSetSpecialHandleFlag` | 16 | Data: `ulAviSpecialHandleFlag` | — | `AppSetParamLong` |
| `8031198c` | `ApsAviIsVideoExists` | 140 | Data: `uwOpenedMjpegFormat` | — | `DirectAviGetYUVFrame`, `AppGetImageAttributes`, `ApsAviGetClipTime`, `ApsAviGetCaps`, `ApsAviOpenFileRead` +5 |
| `80311a18` | `ApsAviIsChunkVideo` | 104 | Data: `uwOpenedMjpegFormat` | — | `DirectAviSearchVideoIndex`, `ApsAviIsChunkAudio`, `ApsAviGetCaps`, `ApsAviLoad`, `ApsEditMovieGetFrameData` +4 |
| `80311a80` | `ApsAviAssumeStreamNumber` | 128 |  | — | `ApsAviGetStreamId`, `ApsAviCloseWrite`, `ApsAviWriteChunk` |

## Zcam/Zmovie/Services/ApsAvi.c

50 functions, `80311b00` to `80317f34`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80311b00` | `ApsAviClose` | 488 | Data: `uwOpenedMjpegFormat`, `guiOpenForRead`, `guwMjpegFormat` +1 | `AvGetCloseInputFileFn`, `_fx_file_close`, `PoolFreeEx`, `MovieSetCaps`, `RiffClose` +1 | `DirectAviFileClose`, `AppGetImageAttributes`, `ApsAviLoad`, `VideoCreateNewFile`, `VideoOpenFileAppend` +10 |
| `80311ce8` | `ApsAviIsAudioExists` | 140 | Data: `uwOpenedMjpegFormat` | — | `AppGetParamLong`, `DirectAviSearchVideoIndex`, `DirectAviDeleteFrame`, `AppGetImageAttributes`, `ApsAviIsChunkAudio` +13 |
| `80311d74` | `ApsAviGetClipTime` | 308 | Data: `uwOpenedMjpegFormat` | `__udivdi3`, `ApsAviIsVideoExists` | `AppGetImageAttributes` |
| `80311ea8` | `ApsAviGetChunkSize` | 64 |  | — | `AppGetImageAttributes`, `ApsAviReadChunk`, `ApsAviGetMutingParams`, `ApsAviAudioMuteEnd` |
| `80311ee8` | `ApsAviIsChunkAudio` | 112 | Data: `uwOpenedMjpegFormat` | `ApsAviIsAudioExists`, `ApsAviIsChunkVideo` | `ApsAviGetCaps`, `ApsAviGetMutingParams`, `ApsAviAudioMuteEnd`, `BrowseReaderGetSyncAudio`, `BrowseReaderMain` +1 |
| `80311f58` | `ApsAviResetChunkId` | 16 | Data: `lPrevIndex` | — | `ApsEditMovieGetFrameData`, `BrowseMjpegTrim` |
| `80311f68` | `ApsAviReadChunk` | 856 | Data: `uwOpenedMjpegFormat`, `lPrevIndex` | `ApsAviGetChunkSize`, `RiffChunkSeek`, `PoolCallocEx`, `ApsAviIsAudioExists`, `AvGetReadSeekIdxFn` +5 | `DirectAviGetYUVFrame`, `ApsAviDeleteChunk`, `ApsAviLoad`, `ApsEditMovieGetFrameData`, `BrowseReaderGetSyncAudio` +2 |
| `803122c0` | `ApsAviReadChunkByIndex` | 388 | Texts: `ERROR: the function works with files without aud…`, `Currently only support MOV format!`. Data: `uwOpenedMjpegFormat`, `hGlobalPool` | `ApsAviIsAudioExists`, `Printf_B`, `PoolCallocEx`, `AvGetReadSeekIdxFn`, `AvGetReadPacketFn` +1 | — |
| `80312444` | `ApsAviGetAudioCompressionType` | 120 | Texts: `Audio format %d not supported` | `Printf_B` | `ApsAviGetCaps` |
| `803124bc` | `ApsAviGetCaps` | 1136 | Texts: `Unsupported MOV Cap ID !!!`, `Unsupported AVI Cap ID!!!`. Data: `uwOpenedMjpegFormat` | `OsSysHaltEx`, `ApsAviIsAudioExists`, `ApsAviGetAudioCompressionType`, `MovieGetCaps`, `ApsAviIsChunkAudio` +2 | `AppGetParamLong`, `IMAAdpcmGetBlockAlign`, `DirectAviSearchVideoIndex`, `DirectAviFileClose`, `DirectAviGetCaps` +17 |
| `8031292c` | `ApsAviIsAVI2Supported` | 32 | Short; only call is to `MovieGetCaps` | `MovieGetCaps` | `ApsAviOpenFileWrite`, `ApsAviCloseWrite`, `ApsAviWriteChunk`, `StoreAviResumeData` |
| `8031294c` | `ApsAviGetMutingParams` | 308 | Data: `uiAudioRecordCompression` | `ApsAviGetCaps`, `MovieGetCaps`, `AudioQuery`, `ApsAviIsChunkAudio`, `ApsAviGetChunkSize` +1 | `ApsAviAudioMuteEnd` |
| `80312a80` | `ApsAviAudioMuteEnd` | 680 | Texts: `\AVI\movi`. Data: `uwOpenedMjpegFormat` | `MovieGetCaps`, `ApsAviGetMutingParams`, `_fx_file_tell`, `RiffChunkOpen`, `ApsAviIsChunkAudio` +6 | `ApsAviCloseMov`, `ApsAviCloseWrite` |
| `80312d28` | `ApsAviCloseMov` | 556 | Texts: `Failed to write MOV trailer !`, `Couldn't close MOV file !`, `A:\AviModelStr.BIN` +1 | `MovieGetCaps`, `ApsAviAudioMuteEnd`, `AvGetWriteTrailerFn`, `PoolFreeEx`, `MovieSetCaps` +4 | `ApsAviCloseWrite` |
| `80312f54` | `ApsAviUpdateChunk` | 228 | Texts: `Failed to open %s` | `RiffChunkOpen`, `Printf_B`, `RiffChunkSeek`, `RiffChunkWrite` | `DirectAviUpdateChunk`, `ApsAviUpdateSuperIndex`, `ApsAviWritePartialIndexes`, `ApsAviCloseWrite` |
| `80313038` | `ApsAviGetLastStreamChunkPos` | 120 | Data: `uwOpenedMjpegFormat` | `AvGetUrlFSeekFn`, `_fx_file_tell` | `ApsAviCheckReachedMaxFileSize` |
| `803130b0` | `ApsAviCheckReachedMaxFileSize` | 240 | Texts: `Reached to max filesize 0x%x`. Data: `uiAviFileSizeLimitInK` | `ApsAviGetLastStreamChunkPos`, `HostPostMessage`, `AppSetStatusEvent`, `Printf_B`, `ApsSetFileSizeLimit` | `ApsAviWriteChunk` |
| `803131a0` | `ApsAviCloseFileOnPause` | 104 | Data: `uwOpenedMjpegFormat` | `AvGetUrlFCloseFn`, `_fx_file_close`, `_fx_media_flush` | — |
| `80313208` | `ApsAviOpenFileOnResume` | 152 | Data: `uwOpenedMjpegFormat`, `bAviPause` | `AvGetUrlFOpenFn`, `_fx_file_open` | — |
| `803132a0` | `ApsAviSetLastStreamChunkPos` | 124 | Data: `uwOpenedMjpegFormat` | `AvGetUrlFSeekFn`, `_fx_file_seek` | — |
| `8031331c` | `ApsAviSetMjpegType` | 12 | Sets `guwMjpegFormat` | — | `ApsAvRegisterMovFormat` |
| `80313328` | `ApsAviConvertIndexTables` | 336 | Data: `uwOpenedMjpegFormat`, `hGlobalPool` | `PoolFreeEx`, `PoolAllocEx` | `ApsAviOpenFileOnModify` |
| `80313478` | `ApsAviDeleteChunk` | 404 | Texts: `ApsAviDeleteChunk: File must be opened by ApsAvi…`, `ApsAviDeleteChunk: custom chunk deleting is not …`. Data: `uwOpenedMjpegFormat`, `hGlobalPool` | `ApsAviGetCaps`, `Printf_B`, `ApsAviReadChunk`, `PoolFreeEx` | `DirectAviDeleteFrame` |
| `8031360c` | `ApsAviSetDramVideoPoolSize` | 64 | Texts: `StillOnSetVideoPoolSize %d, %d` | `StillDramVideoSetVideoPoolSize`, `StillDramVideoGetVideoPoolSize`, `Printf_B` | `AppSetParamLong` |
| `8031364c` | `ApsAviGetDramVideoPoolSize` | 32 | Short; only call is to `StillDramVideoGetVideoPoolSize` | `StillDramVideoGetVideoPoolSize` | `AppGetParamLong` |
| `8031366c` | `ApsAviGetMinMediaSizeNeeded` | 44 | Data: `ulDpofFileSizeInK`, `uiAppMediaKeepFree` | — | `MemoryWriterToFile` |
| `80313698` | `ApsAviSetAtomContent` | 180 | Calls through a pointer | `ApsAvGetMovAtom`, `AvGetSetParametersFn` | `ApsAviOpenFileWrite` |
| `8031374c` | `ApsAviReadRiffChunk` | 192 | Texts: `Failed to open %s` | `RiffChunkOpen`, `Printf_B`, `RiffChunkSeek`, `RiffChunkRead` | `DirectAviReadRiffChunk` |
| `8031380c` | `ApsAviGetStreamId` | 172 |  | `ApsAviAssumeStreamNumber` | `ApsAviWriteSuperIndex`, `ApsAviWritePartial` |
| `803138b8` | `ApsAviWriteSuperIndex` | 256 | Texts: `indx` | `PoolCallocEx`, `ApsAviGetStreamId`, `RiffChunkWrite`, `PoolFreeEx` | `ApsAviOpenFileWrite` |
| `803139b8` | `ApsAviOpenFileWrite` | 5360 | Texts: `Cannot open more than one MJPEG at a time!!`, `mov`, `No more space on device (%d)` +28. Data: `guwMjpegFormat`, `uwOpenedMjpegFormat`, `ulDpofFileSizeInK` +8 | `MovieGetCaps`, `PoolCallocEx`, `AvGetGuessFormatFn`, `AudioQuery`, `_fx_media_information_get` +27 | `DirectAviFileCreate`, `VideoCreateNewFile`, `VideoOpenFileAppend`, `ApsEditMovieAddFrameOnCreateMovie` |
| `80314ea8` | `ApsAviGetNextChunkNum` | 140 |  | — | `ApsAviWritePartial` |
| `80314f34` | `ApsAviWritePartial` | 616 | Texts: `ix01`, `oom`, `af_etc` +5 | `PoolCallocEx`, `ApsAviGetStreamId`, `ApsAviGetNextChunkNum`, `_fx_file_tell`, `RiffChunkWrite` +2 | `ApsAviWritePartialIndexes` |
| `8031519c` | `ApsAviUpdateSuperIndex` | 336 | Texts: `\AVI\hdrl\strl\indx`, `\AVI\hdrl\strl\.\strl\indx`, `Failed to update Super Index` | `Printf_B`, `ApsAviUpdateChunk` | `ApsAviWritePartialIndexes` |
| `803152ec` | `ApsAviWritePartialIndexes` | 1096 | Texts: `\AVI`, `Failed to update AVI`, `\AVI\hdrl\avih` +7 | `ApsAviGetCaps`, `ApsAviIsAudioExists`, `ApsAviWritePartial`, `_fx_file_tell`, `PoolCallocEx` +6 | `ApsAviCloseWrite`, `ApsAviWriteChunk` |
| `80315734` | `ApsAviCloseWrite` | 2520 | Texts: `Failed to write MOV trailer !`, `Couldn't close MOV file !`, `\AVI` +23. Data: `uwOpenedMjpegFormat`, `guwAviRiffFlags`, `gulAviRiffMaxCustomChunkSize` +1 | `MovieGetCaps`, `PoolFreeEx`, `MovieSetCaps`, `ApsAviCloseMov`, `AvGetWriteTrailerFn` +13 | `DirectAviFileClose`, `StillVideoCloseFileAndHandle`, `ApsCloseAVIFileAndHandle`, `ApsEditMovieDelFrameOnExistMovie` |
| `8031610c` | `ApsAviWriteChunk` | 1484 | Texts: `No more space on device (%d)`, `Index table reallocated 0x%x, %d`. Data: `uwOpenedMjpegFormat`, `ulDpofFileSizeInK`, `uiAppMediaKeepFree` +3 | `_fx_media_information_get`, `HostPostMessage`, `AppSetStatusEvent`, `Printf_B`, `ApsAviGetCaps` +13 | `DirectAviAddFrame`, `AudioWriteDummyFrame`, `MemoryWriterToFile`, `DefaultWriterMain`, `ApsEditMovieAddTextSample` +4 |
| `803166d8` | `ApsAviReadSuperEntries` | 256 | Texts: `\AVI\hdrl\strl\indx`, `\AVI\hdrl\strl\.\strl\indx` | `RiffChunkOpen`, `RiffChunkRead`, `PoolAllocEx` | `ApsAviOpenFileRead` |
| `803167d8` | `ApsAviCalculateNumOfMoviChunks` | 60 |  | — | `ApsAviOpenFileRead` |
| `80316814` | `ApsAviReadPartialEntries` | 344 |  | `PoolAllocEx`, `_fx_file_seek`, `_fx_file_read`, `PoolFreeEx`, `PoolCallocEx` | `ApsAviOpenFileRead` |
| `8031696c` | `ApsAviOpenFileRead` | 2920 | Texts: `\AVI\hdrl\avih`, `\AVI\hdrl\strl\strh`, `\AVI\idx1` +28. Data: `guwMjpegFormat`, `uwOpenedMjpegFormat`, `guiOpenForRead` +3 | `memset`, `_fx_directory_information_get`, `AvGetOpenInputFileFn`, `MovieGetCaps`, `PoolFreeEx` +19 | `DirectAviFileOpen`, `AppGetImageAttributes`, `ApsAviOpenFileOnModify`, `ApsAviLoad`, `ApsOpenMovieOnModify` +3 |
| `803174d4` | `ApsAviOpenFileOnModify` | 488 | Texts: `Cannot open more than one MJPEG at a time!!`, `Couldn't open MOV file !`, `Couldn't open AVI file!` +1. Data: `guwMjpegFormat`, `uwOpenedMjpegFormat` | `memset`, `_fx_directory_information_get`, `AvGetUrlFOpenFn`, `ApsAviOpenFileRead`, `Printf_B` +6 | `DirectAviFileOpen`, `DirectAviDeleteFrame`, `ApsOpenMovieOnModify` |
| `803176bc` | `ApsAviLoad` | 904 | Texts: `ApsAviLoad success at frame %d`. Data: `ulAviSpecialHandleFlag`, `uwOpenedMjpegFormat`, `hGlobalPool` | `ApsAviOpenFileRead`, `ApsAviIsVideoExists`, `ApsAviIsChunkVideo`, `ApsAviReadChunk`, `ApsAviClose` +7 | `LoadAvi`, `PtpGetThumbHandler` |
| `80317a44` | `StoreAviResumeData` | 424 | Data: `uwOpenedMjpegFormat`, `psAviResumeHandle`, `hGlobalPool` | `ApsAviIsAVI2Supported`, `RiffAllocateCopy`, `strcpy`, `memcpy`, `PoolAllocEx` +1 | `ClipWriterMain` |
| `80317bec` | `IsAviResumed` | 16 | Data: `psAviResumeHandle` | — | `ClipWriterMain` |
| `80317bfc` | `ReleaseAviResumeData` | 208 | Data: `psAviResumeHandle`, `hGlobalPool` | `PoolFreeEx`, `RiffReleaseCopy` | `GetAviResumeData`, `ClipWriterMain` |
| `80317ccc` | `GetAviResumeData` | 412 | Data: `psAviResumeHandle`, `hGlobalPool` | `StillVideoGetParam`, `PoolAllocEx`, `RiffAllocateCopy`, `ReleaseAviResumeData`, `PoolReallocEx` +2 | `ClipWriterMain` |
| `80317e68` | `GetAviResumeFileName` | 28 | Data: `psAviResumeHandle` | — | `ClipWriterMain` |
| `80317e84` | `ApsAviWriteResumeIndexTable` | 176 | Data: `psAviResumeHandle` | `_fx_file_write` | `ClipWriterMain` |
| `80317f34` | `ApsAviReadResumeIndexTable` | 464 | Texts: `hAvi->ulFirstIndex = %d, Indexes read: %d`, `Error re-opening file for truncation!`, `Error opening file for read: %s!`. Data: `psAviResumeHandle`, `hGlobalPool` | `_fx_file_open`, `_fx_file_seek`, `_fx_file_read`, `Printf_B`, `_fx_file_close` +3 | `VideoOpenFileAppend` |

## Between Zcam/Zmovie/Services/ApsAvi.c and Zcam/Zmovie/Still/Mpeg4/StillMpeg4.c

13 functions, `80318104` to `803189e4`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80318104` | `I43_PlaybackClipCmd` | 80 | Texts: `I43_PlaybackClipCmd - 0x%x 0x%x` | `Printf_B`, `AppPlaybackClipCmd` | `avi_pause`, `avi_ffrew`, `avi_play`, `HCE_PAviDestructor`, `WavFile_Change_Direction` +8 |
| `80318154` | `I43_ConfigMovie` | 32 | Short; only call is to `AppConfigMovie` | `AppConfigMovie` | `reload_avi`, `HCE_RestoreCurrentImage`, `CaptureVideoClip`, `ConfigMPEGCapture` |
| `80318174` | `I43_CaptureClipCmd` | 36 | Short; only call is to `AppCaptureClipCmd` | `AppCaptureClipCmd` | — |
| `80318198` | `I43_EditMovie` | 36 | Short; only call is to `ApsEditMovie` | `ApsEditMovie` | `Avi_CancelEditMovie`, `AVI_Trimming` |
| `803181bc` | `GraphGetStatus` | 12 | Returns `uiGraphStatus` | — | `StillMpeg4CaptureSnapshot`, `RecorderProc`, `StillMpeg4End`, `StillMpeg4FreeSnapshotCustomPool`, `StillMpeg4Main` |
| `803181c8` | `GraphSetStatus` | 12 | Sets `uiGraphStatus` | — | `RecorderProc`, `StillMpeg4Init`, `StillMpeg4End`, `StillMpeg4Main` |
| `803181d4` | `StillMpeg4SetClipType` | 248 | Texts: `ASF`, `MOV`, `AVI` +2. Data: `szMovieExt`, `sMovieParam` | `strcmp` | `StillMpeg4Init`, `StillMpeg4SetParam` |
| `803182cc` | `StillMpeg4CalcStabMargins` | 256 |  | — | `StillMpeg4GetStabMaxWindow`, `StillMpeg4AddStabMargins`, `StillMpeg4Main` |
| `803183cc` | `StillMpeg4CaptureSnapshot` | 92 | Data: `hGrMovie` | `GraphGetStatus`, `DirectMovieGetRecorderCaptureNextFrame` | `StillOnModeStart` |
| `80318428` | `StillMpeg4Abort` | 44 | Short; only call is to `ApsPipePost` | `ApsPipePost` | `StillOnActive`, `StillOnModeStart`, `RecorderProc`, `StillMpeg4Main` |
| `80318454` | `RecorderProc` | 1016 | Texts: `No more space on device (%d %d)`, `IO error (%d %d)`, `Reached to max filesize (%d %d)`. Data: `hMoviePath`, `uiStillFixDefPixel` | `DirectMovieGetGraphDefaultProc`, `HostPostMessage`, `StillMpeg4Abort`, `AppSetStatusEvent`, `Printf_B` +9 | via pointer: `StillMpeg4Main` |
| `8031884c` | `StillMpeg4Init` | 408 | Data: `pvIpuHqImageProcessing`, `uiIpuHqImageProcessingEnable` | `StillMpeg4SetClipType`, `GraphSetStatus`, `PathImageProcessingCreate` | `AppInitMovie` |
| `803189e4` | `StillMpeg4Start` | 288 | Texts: `StillMpeg4Main`. Data: `uiStillMode` | `ApsPipeOpen`, `AppSetStatisticsPatternBeforeMpeg4`, `OsThreadCreateDynamic`, `ApsPipePost` | `StillStartMode` |

## Zcam/Zmovie/Still/Mpeg4/StillMpeg4.c

10 functions, `80318b04` to `80319abc`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80318b04` | `StillMpeg4End` | 276 | Data: `pulCodeBufs`, `pbyCopCodeBufs`, `hMoviePath` +1 | `GraphGetStatus`, `PoolFreeEx`, `ApsPipeClose`, `AppRestoreStatisticsPattern`, `DirectMovieGetRecorderDestroy` +2 | `StillOnModeEnd` |
| `80318c18` | `StillMpeg4SetParam` | 1308 | Texts: `Setting sMovieParam.uiFFCaptureRate to %d`. Data: `sMovieParam`, `hGrMovie`, `uiAudioCodecTypes` +1 | `PoolFreeEx`, `AvGetRegisterOutputFormatCallbackFn`, `DirectMovieGetRecorderStabilizerResume`, `Printf_B`, `ApsPipePost` +5 | `StillOnSetImageSize`, `StillOnSetVideoRate`, `StillOnSetRecordingTime`, `StillOnSetTruncateTime`, `StillOnSetDateStampEnable` +6 |
| `80319134` | `StillMpeg4GetParam` | 820 | Data: `sMovieParam` | — | `StillCaptureImageTuneMovie` |
| `80319468` | `StillMpeg4ImgProcessUpdate` | 148 | Data: `hMoviePath`, `uiStillImgProcessUpdate`, `uiStillImageProcessingEnable` +1 | `StillImgProcessUpdate`, `StillImgProcessUpdateHq` | `AppImageProcessingLoadLscForAnrTable`, `StillOnSetCsprFilter`, `StillOnFlipLr`, `StillOnFlipUd`, `StillOnSetImageProcessing` +1 |
| `803194fc` | `StillMpeg4GetStabMaxWindow` | 160 | Data: `sMovieParam` | `SensorGetCaps`, `StillMpeg4CalcStabMargins` | `AppGetParamLong` |
| `8031959c` | `StillMpeg4AddStabMargins` | 664 | Data: `sMovieParam`, `hGrMovie` | `SensorSetActiveWindow`, `DirectMovieGetRecorderSetWindowMargin`, `SensorGetCaps`, `StillMpeg4CalcStabMargins` | `StillPreviewSetSensorWindow`, `StillMpeg4Main` |
| `80319834` | `StillMpeg4RemoveStabMargins` | 188 | Data: `sMovieParam` | `DirectMovieGetRecorderGetWindowMargin`, `SensorSetActiveWindow` | `StillMpeg4Main` |
| `803198f0` | `StillMpeg4SetDisplayWindow` | 216 | Data: `hGrMovie`, `sMovieParam` | `HostPostMessage`, `DirectMovieGetRecorderSetDisplayWindow` | `StillOnDisplayWindow` |
| `803199c8` | `StillMpeg4FreeSnapshotCustomPool` | 244 | Data: `hGlobalPool` | `_tx_thread_interrupt_control`, `MovieGetCaps`, `GraphGetStatus`, `PoolAllocEx`, `MovieSetCaps` +1 | `DirectSnapshotFree`, `StillMpeg4Main` |
| `80319abc` | `StillMpeg4Main` | 3920 | Texts: `ERROR: Wrong params`, `ERROR: Failed to open capture`, `ERROR: Failed in get file name` +5. Data: `sMovieParam`, `hGrMovie`, `ulDpofFileSizeInK` +8 | `ApsPipeReceive`, `GraphGetStatus`, `DirectMovieGetRecorderDestroy`, `StillMpeg4FreeSnapshotCustomPool`, `GraphSetStatus` +86 | via pointer: `StillMpeg4Start` |

## Zcam/Zmovie/Movie/MovieCapId.c

3 functions, `8031aa0c` to `8031aeb4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8031aa0c` | `MovieInitCaps` | 152 | Data: `psMovieCap` | `PoolCallocEx` | `AppInitMovie` |
| `8031aaa4` | `MovieSetCaps` | 1040 | Texts: `Unknown type %x`, `MovieSet: Unknown type`, `type %x` +4. Data: `psMovieCap`, `_libc_data` | `Printf_B`, `OsSysHaltEx`, `fprintf` | `AppSetParamLong`, `AppSetParamArray`, `BrowseOnAviSetAutoPlay`, `DirectMovAtomUpdate`, `DirectUpdateThumbnail` +41 |
| `8031aeb4` | `MovieGetCaps` | 1340 | Texts: `Unknown type %x`, `MovieGet: Unknown type`, `type %x` +4. Data: `psMovieCap`, `_libc_data` | `Printf_B`, `OsSysHaltEx`, `fprintf`, `fwrite` | `AppGetParamLong`, `AppSetParamArray`, `AppGetParamArray`, `IMAAdpcmGetBlockAlign`, `BrowseOnEditImageSave` +87 |

## Zcam/Zmovie/Still/Writer.c

11 functions, `8031b3f0` to `8031d364`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8031b3f0` | `AudioWriteDummyFrame` | 276 | Texts: `Wr: Audio chunk not written!!!` | `PoolAllocEx`, `memset`, `ApsAviWriteChunk`, `Printf_B`, `PoolFreeEx` | `MemoryWriterToFile`, `DefaultWriterMain`, `WriteAudioDummyChunks` |
| `8031b504` | `VideoCreateNewFile` | 340 | Texts: `Avi file not created!!`, `Avi header created %s`. Data: `uiAppDcfNumberingMode` | `AppDcfCreateFile`, `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfMakePath`, `MovieGetCaps` +4 | `MemoryWriterToFile`, `ClipWriterPreCapture`, `ClipWriterMain`, `BrowseMjpegTrim` |
| `8031b658` | `VideoOpenFileAppend` | 260 | Texts: `Avi file not created!!`, `Avi opened for append %s` | `StillVideoGetParam`, `MovieGetCaps`, `ApsAviOpenFileWrite`, `Printf_B`, `ApsAviClose` +2 | `ClipWriterMain` |
| `8031b75c` | `StillVideoCloseFileAndHandle` | 176 |  | `MovieGetCaps`, `ApsAviCloseWrite`, `ApsAviClose`, `_fx_media_flush`, `HostPostMessage` | `MemoryWriterToFile`, `ClipWriterPreCapture`, `ClipWriterMain`, `BrowseMjpegTrim` |
| `8031b80c` | `MemoryWriterToFile` | 1520 | Texts: `-----start of MemoryWriterToFile`, `af_af`, `Dram write main end` +5. Data: `bAviAudioDummy`, `txCompressedQueue` | `AppMediaGetCurrentHandle`, `MovieGetCaps`, `Printf_B`, `VideoCreateNewFile`, `_tx_event_flags_set` +15 | via pointer: `MemoryWriterAudioToDram`, `StillWriterStart` |
| `8031bdfc` | `MemoryWriterAudioToDram` | 628 | Texts: `MemoryWriterToFile`, `alloc buffer for audio fail`, `Audio is not recording anymore...`. Data: `bStillVideoAbort`, `bAviAudioDummy`, `bAviPause` | `MovieGetCaps`, `OsThreadCreateEx`, `_tx_event_flags_get`, `AudioQuery`, `AudioGetBuffer` +11 | via pointer: `StillWriterStart` |
| `8031c070` | `StillDuplicateFrame` | 200 | Data: `hGlobalPool` | `PoolAllocEx`, `memcpy` | `DefaultWriterMain` |
| `8031c138` | `DefaultWriterMain` | 2960 | Texts: `Wr: Chunk not written!!!`, `Flushed video frame num %d`, `Empty frames: %d` +4. Data: `bStillVideoAbort`, `bAviAudioDummy`, `gulChipFreq` +1 | `MovieGetCaps`, `StillGetVideoCompressedQueueSize`, `memset`, `_tx_counter_get`, `_tx_mutex_get` +16 | `ClipWriterPreCapture`, `ClipWriterMain` |
| `8031ccc8` | `ClipWriterPreCapture` | 1140 | Data: `txCompressedQueue` | `AppMediaGetCurrentHandle`, `MovieGetCaps`, `_tx_event_flags_set`, `HostPostMessage`, `AppSetStatusMode` +20 | via pointer: `StillWriterStart` |
| `8031d13c` | `ClipWriterMain` | 552 | Texts: `File %s will be resumed at return to video mode`, `Failed to append to file!`, `Failed to create file!` +1 | `AppMediaGetCurrentHandle`, `MovieGetCaps`, `IsAviResumed`, `VideoCreateNewFile`, `_tx_event_flags_set` +17 | via pointer: `StillWriterStart` |
| `8031d364` | `VideoWriterMain` | 1564 | Texts: `Wr Skip %d`, `AudioStreamWriter`, `Audio is not recording anymore...`. Data: `bStillVideoAbort` | `PoolAllocEx`, `MovieGetCaps`, `StillGetVideoCompressedQueueSize`, `_tx_mutex_get`, `_tx_mutex_put` +18 | via pointer: `StillWriterStart` |

## Between Zcam/Zmovie/Still/Writer.c and Zcam/Zmovie/Still/AudioStream.c

3 functions, `8031d980` to `8031dce8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8031d980` | `JpgWriterMain` | 572 | Data: `txCompressedQueue`, `uiAppDcfNumberingMode`, `bStillVideoAbort` | `AppMediaGetCurrentHandle`, `MovieGetCaps`, `_tx_event_flags_set`, `HostPostMessage`, `AppSetStatusMode` +9 | via pointer: `StillWriterStart` |
| `8031dbbc` | `StillWriterStart` | 300 | Texts: `VideoStreamWriter` | `MovieGetCaps`, `OsThreadCreateEx`, `AppMediaGetCurrentHandle`, `AppDcfGetRootName`, `_fx_directory_create` +2 | `StillVideoStart` |
| `8031dce8` | `StillWriterEnd` | 144 |  | `MovieGetCaps`, `OsThreadSleepMS`, `AppGetUsbPhy`, `UsbDeviceCancelTransfer` | `StillEncoderMain` |

## Zcam/Zmovie/Still/AudioStream.c

1 function, `8031dd78` to `8031dd78`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8031dd78` | `StillPackAudioChunk` | 672 | Texts: `Unsupported File Codec in use for Audio Chunk Pa…`, `[PAK]bStillVideoAbort == TRUE`. Data: `bStillVideoAbort` | `MovieGetCaps`, `AudioQuery`, `_tx_event_flags_set`, `OsSysHaltEx`, `AudioPreparePackedBuffers` +9 | via pointer: `StillAudioStart` |

## Between Zcam/Zmovie/Still/AudioStream.c and Zcam/Zmovie/Services/ApsEditMovie.c

2 functions, `8031e018` to `8031e1dc`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8031e018` | `StillAudioMain` | 452 | Data: `gulChipFreq`, `bStillVideoAbort` | `MovieGetCaps`, `_tx_counter_get`, `AudioRecord`, `_tx_event_flags_set`, `AudioQuery` +2 | via pointer: `StillAudioStart` |
| `8031e1dc` | `StillAudioStart` | 212 | Texts: `StreamAudio`, `PackAudio` | `MovieGetCaps`, `OsThreadCreateEx`, `AudioQuery` | `StillVideoStart` |

## Zcam/Zmovie/Services/ApsEditMovie.c

32 functions, `8031e2b0` to `80320b10`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8031e2b0` | `ApsEditMovieUpdateFileSize` | 272 |  | `PoolAllocEx`, `AppMediaGetCurrentHandle`, `_fx_file_open`, `PoolFreeEx`, `_fx_file_truncate_release` +1 | `ApsEditMovieDelFrameOnExistMovie`, `ApsEditMovieUpdateChapterList` |
| `8031e3c0` | `ApsEditMoviePrepareChapterList` | 56 |  | — | `ApsEditMovieReadTextStream` |
| `8031e3f8` | `ApsEditMovieReadTextStream` | 360 | Calls through a pointer | `PoolCallocEx`, `AvGetReadTextStreamFn`, `PoolFreeEx`, `ApsEditMoviePrepareChapterList` | `ApsEditMovieReadChapterList`, `ApsEditMovieGetChapterListForMerge` |
| `8031e560` | `ApsEditMovieFindTextStream` | 64 |  | — | `ApsEditMovieReadChapterList`, `ApsEditMovieAddTextStream` |
| `8031e5a0` | `ApsEditMovieReadChapterList` | 200 | Calls through a pointer | `ApsEditMovieFindTextStream`, `AvGetGetStreamFramesNumberFn`, `ApsEditMovieReadTextStream` | `ApsEditMovieRetreaveChapterList` |
| `8031e668` | `ApsEditMovieAddTextSample` | 152 |  | `AppMediaGetCurrentHandle`, `ApsAviWriteChunk` | `ApsEditMovieWriteChapterList`, `ApsEditMovieMergeChapterList` |
| `8031e700` | `ApsEditMovieWriteChapterList` | 172 |  | `ApsEditMovieAddTextSample` | `ApsEditMovieMergeChapterList` |
| `8031e7ac` | `ApsEditMovieMergeChapterList` | 668 | Texts: `CL: Delete non-existing sample: %d` | `ApsEditMovieAddTextSample`, `Printf_B`, `ApsEditMovieWriteChapterList`, `OsSysHaltEx` | `ApsEditMovieAddChapterList` |
| `8031ea48` | `ApsEditMovieGetChapterListForMerge` | 420 | Texts: `Couldn't open MOV file !` | `AvGetVideoToTextFn`, `AvGetGetStreamFramesNumberFn`, `PoolCallocEx`, `AvGetUrlFCloseFn`, `AvGetUrlFOpenFn` +3 | `ApsEditMovieAddChapterList` |
| `8031ebec` | `ApsEditMovieAddChapterList` | 408 |  | `PoolFreeEx`, `PoolCallocEx`, `ApsEditMovieMergeChapterList`, `ApsEditMovieGetChapterListForMerge` | `ApsEditMovieUpdateChapterList` |
| `8031ed84` | `ApsEditMovieAddTextStream` | 212 | Calls through a pointer | `ApsEditMovieFindTextStream`, `PoolCallocEx`, `AvGetAddStreamFn`, `PoolFreeEx` | `ApsEditMovieUpdateChapterList` |
| `8031ee58` | `ApsEditMovieGetDcfPath` | 180 |  | `AppGetCurrentObject`, `AppDcfGetObjectInfo`, `AppMediaGetCurrentIdFunc`, `ApsDcfGetFilePath` | `ApsEditMovieDelLastFrame`, `ApsEditMovieUpdateChapterList` |
| `8031ef0c` | `FragmenterProc` | 304 | Texts: `No more space on device (%d %d)`, `IO error (%d %d)`, `Reached to max filesize (%d %d)`. Data: `txFragmenterEvents` | `DirectMovieGetGraphDefaultProc`, `_tx_event_flags_set`, `HostPostMessage`, `AppSetStatusEvent`, `Printf_B` | via pointer: `ApsEditMovieCmdFragment` |
| `8031f03c` | `ApsCloseAVIFileAndHandle` | 176 |  | `ApsAviCloseWrite`, `ApsAviClose`, `HostPostMessage`, `_fx_media_flush` | `ApsEditMovieWriteFrame`, `ApsEditMovieUpdateChapterList` |
| `8031f0ec` | `ApsEditMovieWriteFrame` | 160 |  | `ApsAviWriteChunk`, `ApsCloseAVIFileAndHandle` | `ApsEditMovieAddFrameOnExistMovie`, `ApsEditMovieAddFrameOnCreateMovie` |
| `8031f18c` | `ApsOpenMovieOnModify` | 412 | Calls through a pointer | `AppMediaGetCurrentHandle`, `ApsAviOpenFileRead`, `PoolCallocEx`, `AvGetGuessFormatFn`, `AvGetParseTrailerInfoFn` +3 | `ApsEditMovieAddFrameOnExistMovie`, `ApsEditMovieDelFrameOnExistMovie`, `ApsEditMovieUpdateChapterList` |
| `8031f328` | `ApsEditMovieAddFrameOnExistMovie` | 780 | Data: `guwMjpegFormat` | `AppMediaGetCurrentHandle`, `PoolFreeEx`, `ApsEditMovieWriteFrame`, `AppMediaGetCurrentIdFunc`, `AppGetCurrentObject` +5 | `ApsEditMovieAddFrame` |
| `8031f634` | `ApsEditMovieAddFrameOnCreateMovie` | 768 | Texts: `ERROR: MJPEG AVI creation requires thumbnail!!`. Data: `uiAppDcfNumberingMode`, `guwMjpegFormat`, `hManualMjpegAudio` +1 | `AppMediaGetCurrentHandle`, `AppDcfCreateFile`, `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfMakePath` +9 | `ApsEditMovieAddFrame` |
| `8031f934` | `ApsEditMovieGetFrameData` | 732 | Texts: `Error in opening source file!`, `Decoder Error`, `Input frame is over total frames`. Data: `guwMjpegFormat`, `hGlobalPool` | `AppMediaGetCurrentHandle`, `AppMediaGetCurrentIdFunc`, `AppGetCurrentObject`, `AppDcfGetFilePath`, `ApsAviResetChunkId` +9 | `ApsEditMovieGetFrameYuvData` |
| `8031fc10` | `ApsEditMovieDelFrameOnExistMovie` | 276 | Calls through a pointer | `AppMediaGetCurrentHandle`, `ApsOpenMovieOnModify`, `ApsAviIsAudioExists`, `ApsAviClose`, `ApsAviGetCaps` +3 | `ApsEditMovieDelLastFrame` |
| `8031fd24` | `ApsEditMovieFragmenterEnded` | 52 |  | `AppSetStatusEvent`, `HostPostMessage` | `ApsEditMovieFragmenterMain`, `ApsEditMovieCmdFragment` |
| `8031fd58` | `ApsEditMovieFragmenterMain` | 104 | Data: `txFragmenterEvents`, `hFragmenterGraph` | `_tx_event_flags_get`, `DirectMovieGetFragmenterStop`, `DirectMovieGetFragmenterDestroy`, `ApsEditMovieFragmenterEnded` | via pointer: `ApsEditMovieCmdFragment` |
| `8031fdc0` | `ApsEditMovieCmdFragment` | 680 | Texts: `FragmenterEvents`, `ApsEditMovieFragmenterMain`. Data: `uiAppDcfNumberingMode`, `hFragmenterGraph`, `ulDpofFileSizeInK` +3 | `AppMediaGetCurrentIdFunc`, `AppGetCurrentObject`, `AppDcfGetFilePath`, `strrchr`, `AppDcfCreateFile` +16 | `ApsEditMovie` |
| `80320068` | `ApsEditMovieCreateThm` | 976 | Texts: `Can't allocate buffer!`. Data: `uiBrowseImageFormat` | `AppGetCurrentObject`, `AppDcfGetObjectInfo`, `ApsLoadObject`, `EditImageScale`, `PoolAllocEx` +5 | `ApsEditMovie` |
| `80320438` | `ApsEditMovieAddFrame` | 312 | Data: `guwMjpegFormat`, `hAviForAdd.0`, `szPathForAdd.1` | `ApsEditMovieAddFrameOnExistMovie`, `HostPostMessage`, `ApsEditMovieAddFrameOnCreateMovie`, `AppGetCurrentObject`, `AppDcfGetObjectInfo` | `ApsEditMovie` |
| `80320570` | `ApsEditMovieGetFrameYuvData` | 148 |  | `AppGetCurrentObject`, `AppDcfGetObjectInfo`, `HostPostMessage`, `ApsEditMovieGetFrameData` | `ApsEditMovie` |
| `80320604` | `ApsEditMovieDelLastFrame` | 92 |  | `ApsEditMovieGetDcfPath`, `ApsEditMovieDelFrameOnExistMovie` | `ApsEditMovie` |
| `80320660` | `ApsEditMovieUpdateChapterList` | 304 |  | `ApsEditMovieGetDcfPath`, `ApsOpenMovieOnModify`, `ApsEditMovieAddTextStream`, `ApsEditMovieAddChapterList`, `PoolFreeEx` +3 | `ApsEditMovie` |
| `80320790` | `ApsEditMovieRetreaveChapterList` | 184 |  | `BrowseGetMovieHandle`, `ApsEditMovieReadChapterList` | `ApsEditMovie` |
| `80320848` | `ApsEditMovieConfigAviAudio` | 40 | Short; only call is to `AudioHandleCreate`. Data: `hManualMjpegAudio` | `AudioHandleCreate` | `ApsEditMovie` |
| `80320870` | `ApsEditMovieConvertMovieFrame` | 672 | Texts: `Could not open codec`, `Could not retrieve codec` | `memset`, `ApsAvLoadMepCodeBuf`, `AvGetMepSetCodeBufFn`, `AvGetCodecFindDecoderFn`, `AvGetCodecOpenFn` +5 | `ApsEditMovie` |
| `80320b10` | `ApsEditMovie` | 548 | Texts: `GetDcfInfo - done`, `Unsupported format of Movie File!`, `Mjpeg Trim` +2. Data: `hFragmenterGraph` | `AppGetCurrentObject`, `AppDcfGetObjectInfo`, `Printf_B`, `PoolAllocEx`, `OsThreadCreateEx` +12 | `I43_EditMovie` |

## Between Zcam/Zmovie/Services/ApsEditMovie.c and Zcam/Zmovie/Browse/Scaler.c

5 functions, `80320d34` to `80321630`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80320d34` | `StillRawVideo` | 1208 | Data: `hGlobalPool`, `uiAppDcfNumberingMode` | `SensorGetCaps`, `PoolAllocEx`, `HostPostMessage`, `AppSetStatusMode`, `SensorQueueSet` +16 | via pointer: `StillRawVideoStart` |
| `803211ec` | `StillRawVideoStart` | 76 | Texts: `StreamRaw` | `OsThreadCreateEx` | `StillVideoStart` |
| `80321238` | `BrowseScaleGetDisplayWindow` | 504 | Data: `uwDisplayHSizeToScaleThresh`, `uwDisplayScaleFactor`, `uwDisplayVSizeToScaleThresh` | `MovieGetCaps`, `DisplayGetCaps` | `BrowseScaleStart`, `BrowseScalerMain`, `BrowseScaleDisplayUpdate` |
| `80321430` | `BrowseMovieSetDisplayWindow` | 512 | Data: `uiCurrTvStd` | `MovieGetCaps`, `DisplayGetHandle`, `DisplayGetCaps`, `DlcdGetHandle` | `BrowseOnDisplayWindow` |
| `80321630` | `BrowseScaleStart` | 936 | Data: `ulDisplayFlipConf` | `DisplayGetCaps`, `MovieGetCaps`, `AppDisplayGetCurrentType`, `BrowseScaleGetDisplayWindow`, `LayerGetHandle` +10 | `BrowseScalerMain` |

## Zcam/Zmovie/Browse/Scaler.c

3 functions, `803219d8` to `80322160`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `803219d8` | `BrowseScaleDisplayClose` | 176 | Data: `bBrowseDisplayBufferKeep` | `LayerGetHandle`, `LayerModeEnd`, `LayerWaitEvent`, `LayerQueueContinue`, `LayerQueueDisable` +5 | `BrowseScalerMain` |
| `80321a88` | `BrowseScalerMain` | 1752 | Data: `hGlobalPool`, `bBrowseAbort`, `bAviAudioEnabled` +2 | `MovieGetCaps`, `_tx_event_flags_get`, `BrowseScaleStart`, `PoolAllocEx`, `_tx_queue_send` +30 | via pointer: `BrowseMovieStart` |
| `80322160` | `BrowseScaleDisplayUpdate` | 828 | Data: `ulDisplayFlipConf` | `LayerGetHandle`, `DisplayGetCaps`, `MovieGetCaps`, `AppDisplayGetCurrentType`, `BrowseScaleGetDisplayWindow` +15 | `AppSelectDisplayEx` |

## Between Zcam/Zmovie/Browse/Scaler.c and Zcam/Zmovie/Commands/AppMovie.c

1 function, `8032249c` to `8032249c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8032249c` | `AppInitMovie` | 52 |  | `MovieInitCaps`, `BrowseMovieInit`, `StillVideoInit`, `BrowseMpeg4Init`, `StillMpeg4Init` | in a table: `sSectionInit` |

## Zcam/Zmovie/Commands/AppMovie.c

1 function, `803224d0` to `803224d0`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `803224d0` | `AppConfigMovie` | 1644 | Texts: `Snapshot Type not supported` | `ApsPipeSend`, `OsSysHaltEx` | `I43_RegisterHceCallback`, `MonitorConfigMovie`, `I43_ConfigMovie`, `OnConfigMovie` |

## Between Zcam/Zmovie/Commands/AppMovie.c and Zcam/Zmovie/Still/Stream.c

6 functions, `80322b3c` to `80323134`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80322b3c` | `AppCaptureClipCmd` | 212 | Calls through a pointer | `ApsPipeSend`, `ServerGetActive`, `ApsPipePost` | `I43_CaptureClipCmd` |
| `80322c10` | `StillImageProcessCheckUpdateFlag` | 212 | Data: `ulTable_StillFilter2ImgProcessUpdate`, `pvImageProcessing`, `ulTable_StillFilter2HqImgProcessUpdate` +1 | — | `StillStreamMain` |
| `80322ce4` | `StillStreamLDCPrevToCaptureRatio` | 296 |  | `SensorGetCaps` | `StillStreamLDCPrevToCapture` |
| `80322e0c` | `StillStreamLDCPrevToCapture` | 248 |  | `StillStreamLDCPrevToCaptureRatio` | `StillStreamSetSensorWindow`, `StillStreamMain` |
| `80322f04` | `StillStreamSetSensorWindow` | 560 | Texts: `%s`, `No valid LDC preview filter found`. Data: `uiAppImageProcessingEnable` | `memset`, `SensorSetActiveWindowEx`, `MovieGetCaps`, `StillOnGetImageProcessing`, `StillStreamLDCPrevToCapture` +2 | `StillStreamSetCurrentWindow` |
| `80323134` | `StillStreamSetCurrentWindow` | 196 |  | `SensorGetCaps`, `StillStreamSetSensorWindow` | `StillStreamMain` |

## Zcam/Zmovie/Still/Stream.c

1 function, `803231f8` to `803231f8`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `803231f8` | `StillStreamMain` | 6040 | Texts: `ocus`, `af_focus`. Data: `uiAppImageProcessingEnable`, `uiStillImageProcessingEnable`, `uiIpuHqImageProcessingEnable` +13 | `SensorGetCaps`, `MovieGetCaps`, `memset`, `StillVideoGetParam`, `ApsVideoStabIsEnable` +57 | via pointer: `StillStreamStart` |

## Between Zcam/Zmovie/Still/Stream.c and Zcam/Zmovie/Commands/AppPcVideo.c

1 function, `80324990` to `80324990`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80324990` | `StillStreamStart` | 72 | Texts: `Stream` | `OsThreadCreateEx` | `StillVideoStart` |

## Zcam/Zmovie/Commands/AppPcVideo.c

1 function, `803249d8` to `803249d8`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `803249d8` | `AppPcVideoGetCapImgSize` | 424 | Texts: `A:\VidSize.BIN`, `AppPcVideoGetNoStreamSizes - %d` | `AppResourceRead`, `Printf_B`, `PoolAllocEx`, `PoolFreeEx` | `OnGetCaptureImageSize` |

## Between Zcam/Zmovie/Commands/AppPcVideo.c and Zcam/Zmovie/Still/Encoder.c

5 functions, `80324b80` to `80324d20`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80324b80` | `AppPcVideoSetStreamConfig` | 104 | Texts: `A:\VidSize.BIN` | `AppResourceRead`, `AppSetSensorWindow`, `AppSetImageSize` | `OnSetPcVideoStreamCfg` |
| `80324be8` | `StillEncoderScaleToThumbnail` | 232 |  | `PathCreate`, `PathSubmit`, `PathGo`, `PathWait`, `PathDestroy` | `DirectUpdateThumbnail`, `StillEncoderMain` |
| `80324cd0` | `StillEncoderIfNeedSkipFrame` | 68 |  | `IsDramVideoMode` | `StillEncoderMain` |
| `80324d14` | `StillVideoSetRecordingState` | 12 | Sets `byStillVideoRecordingState` | — | `StillVideoFrameCounterHandler`, `StillEncoderMain` |
| `80324d20` | `StillEncoderStart` | 72 | Texts: `StreamEncoder` | `OsThreadCreateEx` | `StillVideoStart` |

## Zcam/Zmovie/Still/Encoder.c

4 functions, `80324d68` to `80324f1c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80324d68` | `StillVideoFramesExpired` | 264 | Texts: `Could not send last video frame to writer`. Data: `txCompressedQueue` | `MovieGetCaps`, `_tx_queue_send`, `_tx_mutex_get`, `MovieSetCaps`, `_tx_mutex_put` +3 | `StillVideoFrameCounterHandler`, `StillEncoderMain` |
| `80324e70` | `StillVideoGetRecordingState` | 12 | Returns `byStillVideoRecordingState` | — | `StillVideoFrameCounterHandler` |
| `80324e7c` | `StillVideoFrameCounterHandler` | 160 |  | `MovieGetCaps`, `MovieSetCaps`, `StillVideoGetRecordingState`, `StillVideoFramesExpired`, `StillVideoSetRecordingState` +1 | `StillEncoderMain` |
| `80324f1c` | `StillEncoderMain` | 5216 | Texts: `Skipped %d frames from sensor`, `Filled in for %d frames`, `CMP Reset: ACV=%d, TRCV=%d, TCV=%d, TACV=%d, TTR…` +4. Data: `bStillVideoAbort`, `txEmptyFramesQueue`, `uiStillMode` +6 | `LayerGetHandle`, `MovieGetCaps`, `ApsCmpAllocDqt`, `StillGetVideoCompressedQueueSize`, `StillVideoSetRecordingState` +54 | via pointer: `StillEncoderStart` |

## Zcam/Zmovie/Still/Ldc.c

8 functions, `8032637c` to `8032688c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8032637c` | `ApsAvRegister` | 344 | Data: `pfApsAvAudioPlay` | `AvGetCodecInitFn`, `AvGetYuvImageFormatFn`, `AvGetRegisterImageFormatFn`, `HceRegisterSupportedCodecs`, `AvGetCodecRegisterFn` +13 | `HceRegisterAvCodec` |
| `803264d4` | `ApsAvRegisterDrmFileFuncs` | 168 | Calls through a pointer | `AvGetDrmFileFunctionsSetFn` | `HceRegisterAvCodec` |
| `8032657c` | `ApsAvCodecRegisterVideo72` | 224 | Calls through a pointer | `GetAvGetMpeg4zEncoderFn`, `AvGetCodecRegisterFn`, `GetAvGetMpeg4zDecoderFn`, `GetAvGetMp2EncoderFn`, `GetAvGetMp2DecoderFn` +2 | `HceRegisterSupportedCodecs` |
| `8032665c` | `ApsAvCodecRegisterAudio72` | 352 | Calls through a pointer | `GetAvGetAdpcmMsEncoderFn`, `AvGetCodecRegisterFn`, `GetAvGetAdpcmMsDecoderFn`, `GetAvGetAdpcmImaWavEncoderFn`, `GetAvGetAdpcmImaWavDecoderFn` +6 | `HceRegisterSupportedCodecs` |
| `803267bc` | `ApsAvCodecRegisterVideo82` | 160 | Calls through a pointer | `GetAvGetPcmH264zEncoderFn`, `AvGetCodecRegisterFn`, `GetAvGetH264zDecoderFn`, `GetAvGetMpeg1zEncoderFn`, `GetAvGetMpeg1zDecoderFn` | `HceRegisterSupportedCodecs` |
| `8032685c` | `ApsMpegImgProcessHqNrMode` | 12 | Short; only call is to `StillImgProcessHqNrMode` | `StillImgProcessHqNrMode` | `DirectMovieApiRecorderRun`, `RecorderProc` |
| `80326868` | `ApsMpegImgProcessHqEnable` | 36 | Short; only call is to `StillGetImgProcessHqEnable` | `StillGetImgProcessHqEnable` | `DirectMovieApiRecorderRun` |
| `8032688c` | `StillLDCMain` | 892 | Data: `txProcessedFramesQueue`, `txLdcFramesQueue` | `memset`, `_tx_queue_receive`, `PathDestroy`, `PathCreate`, `PathSetLdcDistortionFunction` +11 | via pointer: `StillLDCStart` |

## Between Zcam/Zmovie/Still/Ldc.c and Zcam/Zmovie/Still/Multiplexer.c

1 function, `80326c08` to `80326c08`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80326c08` | `StillLDCStart` | 72 | Texts: `StreamLDC` | `OsThreadCreateEx` | `StillVideoStart` |

## Zcam/Zmovie/Still/Multiplexer.c

4 functions, `80326c50` to `803270e8`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80326c50` | `WriteVideoChunks` | 568 | Data: `txCompressedQueue`, `sDummyVideoFrame`, `bAviPause` +1 | `MovieGetCaps`, `memset`, `_tx_queue_receive`, `ApsAviWriteChunk`, `PoolFreeEx` | `StillVideoMultiplexerMain` |
| `80326e88` | `WriteAudioChunks` | 460 | Data: `bAviAudioDummy`, `bAviPause`, `ulDummyAudioSize` | `MovieGetCaps`, `AudioQuery`, `AudioGetBuffer`, `ApsAviWriteChunk`, `AudioSetBuffer` +1 | `StillVideoMultiplexerMain` |
| `80327054` | `WriteAudioDummyChunks` | 148 | Data: `ulDummyAudioSize` | `MovieGetCaps`, `AudioWriteDummyFrame` | — |
| `803270e8` | `StillVideoMultiplexerMain` | 512 | Data: `ulDummyAudioSize`, `bStillVideoAbort`, `sDummyVideoFrame` | `MovieGetCaps`, `WriteVideoChunks`, `WriteAudioChunks`, `PoolFreeEx`, `_tx_event_flags_get` | `ClipWriterPreCapture`, `ClipWriterMain` |

## Between Zcam/Zmovie/Still/Multiplexer.c and Zcam/Zmovie/Browse/Decoder.c

3 functions, `803272e8` to `8032731c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `803272e8` | `ApsAvRegisterMovFormat` | 8 | Short; only call is to `ApsAviSetMjpegType` | `ApsAviSetMjpegType` | — |
| `803272f0` | `ApsAvSetMovAtom` | 44 | Calls through a pointer | `AvGetSetCustomTagInfoFn` | `DirectMovAtomUpdate` |
| `8032731c` | `ApsAvGetMovAtom` | 48 | Calls through a pointer | `AvGetGetCustomTagInfoFn` | `ApsAviSetAtomContent` |

## Zcam/Zmovie/Browse/Decoder.c

1 function, `8032734c` to `8032734c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8032734c` | `BrowseDecoderMain` | 2456 | Texts: `BM: Decoding error %d %d %d`, `BM: Aborting... (0x%X)`. Data: `bBrowseAbort` | `MovieGetCaps`, `_tx_event_flags_get`, `_tx_queue_receive`, `PoolFreeEx`, `_tx_queue_send` +11 | via pointer: `BrowseMovieStart` |

## Between Zcam/Zmovie/Browse/Decoder.c and Zcam/Zmovie/Browse/Reader.c

2 functions, `80327ce4` to `80327da8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80327ce4` | `BrowseReaderNearestVideoChunk` | 196 |  | `MovieGetCaps`, `ApsAviGetCaps`, `ApsAviIsChunkVideo` | `BrowseReaderNextChunk` |
| `80327da8` | `BrowseReaderNextChunk` | 540 | Data: `guwMjpegFormat`, `bAviAudioEnabled` | `MovieGetCaps`, `MovieSetCaps`, `ApsAviIsAudioExists`, `ApsAviIsVideoExists`, `ApsAviGetCaps` +1 | `BrowseReaderMain` |

## Zcam/Zmovie/Browse/Reader.c

4 functions, `80327fc4` to `80328328`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80327fc4` | `BrowseReaderAudioFlush` | 128 |  | `MovieGetCaps`, `_tx_thread_interrupt_control`, `PoolFreeEx`, `AudioGetBuffer` | `BrowseReaderAudioStop`, `BrowseReaderMain`, `BrowseMovieSetState` |
| `80328044` | `BrowseReaderGetSyncAudio` | 600 | Data: `hGlobalPool` | `MovieGetCaps`, `ApsAviGetCaps`, `ApsAviIsAudioExists`, `ApsAviIsChunkAudio`, `ApsAviReadChunk` +3 | `BrowseReaderMain` |
| `8032829c` | `BrowseReaderAudioStop` | 140 |  | `MovieGetCaps`, `AudioQuery`, `AudioStop`, `BrowseReaderAudioFlush`, `AudioWait` | `BrowseReaderMain`, `BrowseMovieSetState` |
| `80328328` | `BrowseReaderMain` | 2668 | Texts: `BM: Error Opening file %s!`, `Exiting the reader process`, `IMA Playback Not Aligned.` +1. Data: `gbAccessByName`, `szAccessFileName`, `bBrowseAbort` +3 | `MovieGetCaps`, `BrowseMovieGetJpegQueueSize`, `MovieSetCaps`, `AppSetStatusMode`, `HostPostMessage` +31 | via pointer: `BrowseMovieStart` |

## Zcam/Zmovie/Services/ApsSnapshot.c

4 functions, `80328d94` to `80329780`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80328d94` | `ApsSnapshotImageThumbCreate` | 812 |  | `PoolAllocEx`, `ApsCleanYuvBuffer`, `memset`, `PathCreate`, `PathSetImageProcConf` +3 | `ApsSnapshotImageCompress` |
| `803290c0` | `ApsSnapshotCaptureGetFileSize` | 72 |  | `ApsCmpGetCodeSizeByCr` | `ApsSnapshotImageCompress` |
| `80329108` | `ApsSnapshotImageCompress` | 1656 | Texts: `SnapshotImageSave - Failed to create thumbnail -…`, `SnapshotImageSave - Failed to create QVGA thumbn…`, `SnapshotImageSave - Failed to create Screennail …`. Data: `uwJpegCutThreshold`, `byBigThumbCreate`, `byScreennailCreate` +9 | `PoolAllocEx`, `memset`, `ApsCmpGetScaleFactor`, `ApsCmpGetCodeSizeByCr`, `ApsSnapshotImageThumbCreate` +6 | `Filter` |
| `80329780` | `ApsSnapshotSnapshotSave` | 492 | Texts: `SnapshotImageSave - Successfully stored the file…`, `SnapshotImageSave - Failed to store the file - 0…`. Data: `ulAppMakerNoteSize`, `uiAppDcfNumberingMode` | `AppTiffGetDbHandle`, `AppMediaGetCurrentIdFunc`, `AppGetCurrentObject`, `AppDcfGetFilePath`, `AppMediaGetCurrentHandle` +11 | `Filter` |

## Between Zcam/Zmovie/Services/ApsSnapshot.c and Zcam/Zmovie/Browse/Movie.c

1 function, `8032996c` to `8032996c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8032996c` | `BrowseMovieGetJpegQueueSize` | 56 |  | `MovieGetCaps` | `BrowseReaderMain`, `BrowseMovieStart` |
