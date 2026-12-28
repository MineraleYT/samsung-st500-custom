# Video: funzioni, parte 5 di 6

[Inizio](../README.md) · [Video](README.md) · [precedente](funzioni-04.md) · [successiva](funzioni-06.md)

## Os/Av/mpeg4z.c

22 funzioni, da `80296cbc` a `8029cbac`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80296cbc` | `decoder_get_buffer` | 280 | Dati: `hGlobalPool` | `PoolAllocEx`, `MepGetBufferSize` | via puntatore: `mpeg4z_decode_init` |
| `80296dd4` | `decoder_release_buffer` | 152 |  | `PoolFreeEx` | via puntatore: `mpeg4z_decode_init` |
| `80296e6c` | `find_unused_picture` | 100 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `i<MEP_MAX_PICTURE_COUNT`, `UNT` | `__assfail` | `mpeg4z_frame_start`, `mpeg4z_encode_picture` |
| `80296ed0` | `alloc_picture` | 96 | Testi: `get_buffer() failed %d`. Dati: `_libc_data` | `fprintf` | `mpeg4z_frame_start`, `mpeg4z_encode_picture` |
| `80296f30` | `free_picture` | 32 | Chiama tramite puntatore | — | `mpeg4z_common_end`, `mpeg4z_decode_frame_actual` |
| `80296f50` | `mpeg4z_common_end` | 80 |  | `free_picture` | `mpeg4z_decode_end`, `mpeg4z_encode_end` |
| `80296fa0` | `mpeg4z_common_init` | 160 |  | `toupper` | `mpeg4z_decode_init`, `mpeg4z_encode_init` |
| `80297040` | `mpeg4z_frame_start` | 792 | Testi: `warning: first frame is no keyframe`, `releasing zombie picture`, `Failed assertion '%s' at line %d of '%s'.` +1. Dati: `_libc_data` | `find_unused_picture`, `alloc_picture`, `fwrite`, `__assfail` | `mpeg4z_decode_frame_actual`, `mpeg4z_encode_picture` |
| `80297358` | `mpeg4z_frame_end` | 156 | Chiama tramite puntatore | `PoolFreeEx` | `mpeg4z_decode_frame_actual`, `mpeg4z_encode_picture` |
| `802973f4` | `mpeg4z_decode_init` | 256 | Dati: `hGlobalPool` | `mpeg4z_common_init`, `MepGetBufferGeometry`, `Mpg4DecoderInit` | in tabella: `mpeg4z_decoder` |
| `802974f4` | `mpeg4z_decode_end` | 40 |  | `mpeg4z_common_end`, `Mpg4DecoderEnd` | in tabella: `mpeg4z_decoder` |
| `8029751c` | `mpeg4z_find_frame_end` | 172 |  | — | `mpeg4z_decode_frame_actual`, `mpeg4z_decode_frame` |
| `802975c8` | `mpeg4z_decode_picture_header` | 4540 | Testi: `startcode: %3X`, `Video Object Start`, `Video Object Layer Start` +40. Dati: `mpa_huffbits_13`, `pixel_aspect`, `ff_log2_tab` +2 | `align_get_bits`, `Printf_B`, `show_bits_long`, `__assfail` | `mpeg4z_decode_frame_actual` |
| `80298784` | `mpeg4z_decode_frame_actual` | 1396 | Testi: `Returning since avctx->hurry_up>=5`, `mpeg4z_decode_frame returning - no supplementary…`, `header damaged`. Dati: `mpa_huffbits_13` | `free_picture`, `init_get_bits`, `mpeg4z_decode_picture_header`, `Printf_B`, `mpeg4z_find_frame_end` +7 | `mpeg4z_decode_frame` |
| `80298cf8` | `mpeg4z_decode_frame` | 236 |  | `mpeg4z_decode_frame_actual`, `mpeg4z_find_frame_end` | in tabella: `mpeg4z_decoder` |
| `80298de4` | `mpeg4z_encode_vol_header` | 5496 | Testi: `Zoran`, `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)` +1. Dati: `pixel_aspect` | `ff_mpeg4_stuffing`, `put_string_without_zero`, `put_string`, `__assfail` | `mpeg4z_encode_picture_header` |
| `8029a35c` | `mpeg4z_encode_picture_header` | 3576 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)`, `Os/Av/Include/common.h`. Dati: `mpa_huffbits_13` | `__divdi3`, `__moddi3`, `ff_mpeg4_stuffing`, `mpeg4z_encode_vol_header`, `flush_put_bits` +1 | `mpeg4z_encode_picture` |
| `8029b154` | `mpeg4z_set_fcode` | 96 | Dati: `uiMpg4FCodeSizes` | — | `mpeg4z_encode_picture` |
| `8029b1b4` | `mpeg4_encode_skip_frame` | 252 |  | `ff_mpeg4_stuffing`, `flush_put_bits` | `mpeg4z_encode_picture` |
| `8029b2b0` | `mpeg4z_encode_picture` | 1540 | Dati: `ff_log2_tab` | `init_put_bits`, `find_unused_picture`, `alloc_picture`, `BrcGetTargetRatio`, `mpeg4z_frame_start` +10 | in tabella: `mpeg4z_encoder` |
| `8029b8b4` | `mpeg4z_encode_init` | 4856 | Testi: `RE_COUNT`, `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)` +1. Dati: `ff_log2_tab`, `hGlobalPool` | `mpeg4z_common_init`, `BrcInit`, `BrcDebugStart`, `MepGetBufferGeometry`, `Mpg4EncoderInit` +8 | in tabella: `mpeg4z_encoder` |
| `8029cbac` | `mpeg4z_encode_end` | 228 |  | `BrcDebugEnd`, `Mpg4EncoderEnd`, `mpeg4z_common_end`, `PoolFreeEx` | in tabella: `mpeg4z_encoder` |

## Tra Os/Av/mpeg4z.c e Os/Av/AvLibRegister.c

1 funzioni, da `8029cc90` a `8029cc90`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8029cc90` | `AvLibRegister` | 1092 | Dati: `g_pfnAvcodec_init`, `g_pfnAvcodec_open`, `g_pfnAvcodec_close` +65 | — | `RegisterAv` |

## Os/Av/AvLibRegister.c

1 funzioni, da `8029d0d4` a `8029d0d4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8029d0d4` | `AvGetCodecInitFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetCodecInitFn`, `function not initialized %d`. Dati: `g_pfnAvcodec_init`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `AvLibInitCall`, `ApsAvRegister` |

## Tra Os/Av/AvLibRegister.c e Os/Avz/aacencz.c

6 funzioni, da `8029d164` a `8029d204`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8029d164` | `AvLibInitCall` | 32 | Chiama tramite puntatore | `AvGetCodecInitFn` | — |
| `8029d184` | `AvzSetTablesPermanency` | 32 |  | `AvzUnMarkTablesPermanency`, `AvzMarkTablesPermanency` | — |
| `8029d1a4` | `AvzLoadTablesCodec` | 76 | Testi: `Error during loading AVZ tables 0x%08X`. Dati: `_libc_data` | `AvzLoadTablesList4Codec`, `fprintf` | — |
| `8029d1f0` | `AvzFreeTablesOfCodec` | 8 | Breve; unica chiamata a `AvzFreeTablesListOfCodec` | `AvzFreeTablesListOfCodec` | — |
| `8029d1f8` | `AvzTablesLoad` | 12 | Breve; unica chiamata a `AvzInitTablesList2Load` | `AvzInitTablesList2Load` | — |
| `8029d204` | `AvzSetReadResourceCallback` | 8 | Breve; unica chiamata a `AvzReadResourceRegisterCallback` | `AvzReadResourceRegisterCallback` | `AvzTablesInit` |

## Os/Avz/aacencz.c

4 funzioni, da `8029dde4` a `8029e1d4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8029dde4` | `aac_encode_init` | 796 | Testi: `Could not malloc config`, `Could not malloc ancillary`, `SAMPLE RATE: %d` +5 | `PoolAllocEx`, `AacInitDefaultConfig`, `Printf_B`, `AacEncOpen`, `memcpy` | in tabella: `aacz_encoder` |
| `8029e100` | `aac_encode_end` | 152 | Testi: `aac_encode_end` | `Printf_B`, `AacEncClose`, `PoolFreeEx` | in tabella: `aacz_encoder` |
| `8029e198` | `aac_encode_frame_thread` | 60 |  | `AacEncEncodeFrame` | via puntatore: `aac_encode_frame` |
| `8029e1d4` | `aac_encode_frame` | 364 | Testi: `psAacEncData failed` | `READ_HW_VER_C10`, `AacEncEncodeFrame`, `PoolAllocEx`, `RunThreadOnCop`, `PoolFreeEx` +1 | in tabella: `aacz_encoder` |

## Tra Os/Avz/aacencz.c e Os/Avz/Codec10/Drivers/H264/H264Decoder.c

1 funzioni, da `8029e340` a `8029e340`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8029e340` | `H264DecoderReset` | 1404 | Dati: `uwDecoderSequence`, `uwQpChromaLUT`, `uwDecoderCabacIMbTypeLUT` +1 | `avcodec_decoder_mutex_get`, `PathSetCodecOwnerId`, `CguUnitSetEnabled`, `AvzGetH264GppCabacCode`, `MepLoadCode` +3 | `H264DecoderInit`, `H264DecodeFrame` |

## Os/Avz/Codec10/Drivers/H264/H264Decoder.c

3 funzioni, da `8029e8bc` a `8029f948`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8029e8bc` | `H264DecoderInit` | 400 | Testi: `Error during loading AVZ tables by %s 0x%08X`. Dati: `_libc_data`, `pbyVlcBuffer`, `pbyIntraPred` +2 | `AvzLoadTablesList4Codec`, `fprintf`, `avcodec_decoder_mutex_get`, `PoolAllocEx`, `MepCommonInit` +2 | `h264z_decode_frame` |
| `8029ea4c` | `H264DecodeFrame` | 3836 | Testi: `Picture type %d is not defined`, `Mep for frame %d ended due to CABAC decoding err…`, `Mep for frame %d ended due to VLC decoding error…`. Dati: `mpa_huffbits_13`, `pbyVlcBuffer`, `hClientVlcIn` +16 | `PathGetCodecOwnerId`, `avcodec_decoder_mutex_get`, `H264DecoderReset`, `CguUnitSetEnabled`, `Printf_B` +12 | `h264z_decode_frame` |
| `8029f948` | `H264DecoderEnd` | 164 | Dati: `pbyVlcBuffer`, `pbyIntraPred`, `pbySideInfoBuffer` +1 | `avcodec_decoder_mutex_get`, `MepCommonEnd`, `PoolFreeEx`, `AvzFreeTablesListOfCodec`, `avcodec_decoder_mutex_put` | `h264z_decode_end` |

## Tra Os/Avz/Codec10/Drivers/H264/H264Decoder.c e Os/Avz/mpeg1z.c

19 funzioni, da `8029f9ec` a `802a115c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8029f9ec` | `Avz_mep_set_code_buf` | 48 | Dati: `sMepCode` | — | via puntatore: `AvLibRegister` |
| `8029fa1c` | `IsrMepFrameComplete` | 20 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `txMepEvents` | `_tx_event_flags_set` | via puntatore: `MepCommonInit` |
| `8029fa30` | `MepLoadCode` | 124 |  | `GetMepCurrentCode`, `SetMepCurrentCode` | `H264DecoderReset`, `Mpg1EncodeFrame`, `Mpg4EncodeFrame`, `Mpg1DecoderReset`, `Mpg4DecoderReset` +1 |
| `8029faac` | `MepLoadQuantizationTable` | 148 |  | — | `Mpg1EncoderInit`, `Mpg4EncoderInit`, `Mpg1DecoderReset`, `Mpg4DecoderReset` |
| `8029fb40` | `MepLoadVlmTable` | 108 |  | — | `H264DecoderReset`, `Mpg1EncoderInit`, `Mpg4EncoderInit`, `Mpg1DecoderReset`, `Mpg4DecoderReset` |
| `8029fbac` | `MepCodeClientsInit` | 292 | Dati: `hClientCode`, `hClientConverter` | `DcuClientOpen` | `H264DecodeFrame`, `Mpg1EncodeFrame`, `Mpg4EncodeFrame`, `Mpg1DecodeFrame`, `Mpg4DecodeFrame` +1 |
| `8029fcd0` | `MepCommonInit` | 1896 | Testi: `Mep Events`. Dati: `ulMepFrameCounter`, `hClientReconstructedY`, `hClientReconstructedC` +20 | `SetMepCurrentCode`, `DcuClientOpen`, `_tx_isr_register`, `_tx_isr_unmask`, `_tx_event_flags_create` | `H264DecoderInit`, `Mpg1EncoderInit`, `Mpg4EncoderInit`, `Mpg1DecoderInit`, `Mpg4DecoderInit` +1 |
| `802a0438` | `MepGoAndWait` | 496 | Testi: `MEP_EVENT_FRAME_COMPLETE failed!`, `ret = 0x%X, flags = 0x%X, waited for = %uus, fra…`, `Mep wait aborted, assuming no error!`. Dati: `gulChipFreq`, `txMepEvents`, `bUnpredictableState.1` +2 | `_tx_counter_get`, `_tx_event_flags_get`, `fwrite`, `fprintf` | `H264DecodeFrame`, `Mpg1EncodeFrame`, `Mpg4EncodeFrame`, `Mpg1DecodeFrame`, `Mpg4DecodeFrame` +1 |
| `802a0628` | `MepCodeClientsEnd` | 40 | Breve; unica chiamata a `DcuClientClose`. Dati: `hClientConverter`, `hClientCode` | `DcuClientClose` | `H264DecodeFrame`, `Mpg1EncodeFrame`, `Mpg4EncodeFrame`, `Mpg1DecodeFrame`, `Mpg4DecodeFrame` +1 |
| `802a0650` | `MepCommonEnd` | 368 | Dati: `hClientForwardRefY`, `hClientBackwardRefY`, `hClientForwardRefC` +19 | `DcuClientClose`, `_tx_isr_unregister`, `_tx_isr_mask`, `_tx_event_flags_delete` | `H264DecoderEnd`, `Mpg1EncoderEnd`, `Mpg4EncoderEnd`, `Mpg1DecoderEnd`, `Mpg4DecoderEnd` +1 |
| `802a07c0` | `MepTemplateInitFrameI` | 436 | Dati: `psMepMbStageFrameI` | — | `Mpg1EncoderInit`, `Mpg4EncoderInit`, `H264EncoderInit` |
| `802a0974` | `MepTemplateInitFramePB` | 856 | Dati: `psMepMbStageFramePB` | — | `Mpg1EncoderInit`, `Mpg4EncoderInit`, `H264EncoderInit` |
| `802a0ccc` | `MepWriteCodeFifo` | 164 |  | — | `Mpg1EncodeFrame`, `Mpg4EncodeFrame`, `H264EncodeFrame` |
| `802a0d70` | `MepVlmTmemUpdateOffset` | 100 |  | — | — |
| `802a0dd4` | `MepGetBufferSize` | 96 |  | — | `h264z_encode_init`, `h264z_decode_frame`, `decoder_get_buffer`, `mpeg4z_encode_init`, `decoder_get_buffer` +1 |
| `802a0e34` | `MepGetBufferGeometry` | 440 |  | `DcuGetOptimizedWidth` | `h264z_encode_init`, `h264z_decode_init`, `h264z_decode_frame`, `mpeg4z_decode_init`, `mpeg4z_encode_init` +2 |
| `802a0fec` | `put_header` | 360 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)`, `Os/Include/..\Av\Include\/common.h` | `align_put_bits`, `__assfail` | `mpeg1z_encode_picture_header` |
| `802a1154` | `encoder_get_buffer` | 8 | Restituisce sempre 0 | — | via puntatore: `mpeg1z_encode_init` |
| `802a115c` | `encoder_release_buffer` | 8 |  | — | via puntatore: `mpeg1z_encode_init` |

## Os/Avz/mpeg1z.c

19 funzioni, da `802a1164` a `802a3f78`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802a1164` | `decoder_get_buffer` | 280 | Dati: `hGlobalPool` | `PoolAllocEx`, `MepGetBufferSize` | via puntatore: `mpeg1z_decode_init` |
| `802a127c` | `decoder_release_buffer` | 152 |  | `PoolFreeEx` | via puntatore: `mpeg1z_decode_init` |
| `802a1314` | `find_unused_picture` | 100 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `i<MEP_MAX_PICTURE_COUNT`, `E_COUNT` | `__assfail` | `mpeg1z_frame_start`, `mpeg1z_encode_picture` |
| `802a1378` | `alloc_picture` | 96 | Testi: `get_buffer() failed %d`. Dati: `_libc_data` | `fprintf` | `mpeg1z_frame_start`, `mpeg1z_encode_picture` |
| `802a13d8` | `free_picture` | 32 | Chiama tramite puntatore | — | `mpeg1z_common_end`, `mpeg1z_decode_frame` |
| `802a13f8` | `mpeg1z_common_end` | 80 |  | `free_picture` | `mpeg1z_decode_end`, `mpeg1z_encode_end` |
| `802a1448` | `mpeg1z_common_init` | 160 |  | `toupper` | `mpeg1z_decode_init`, `mpeg1z_encode_init` |
| `802a14e8` | `mpeg1z_frame_start` | 792 | Testi: `warning: first frame is no keyframe`, `releasing zombie picture`, `Failed assertion '%s' at line %d of '%s'.` +1. Dati: `_libc_data` | `find_unused_picture`, `alloc_picture`, `fwrite`, `__assfail` | `mpeg1z_decode_frame`, `mpeg1z_encode_picture` |
| `802a1800` | `mpeg1z_frame_end` | 156 | Chiama tramite puntatore | `PoolFreeEx` | `mpeg1z_decode_frame`, `mpeg1z_encode_picture` |
| `802a189c` | `mpeg1z_decode_init` | 256 | Dati: `hGlobalPool` | `mpeg1z_common_init`, `MepGetBufferGeometry`, `Mpg1DecoderInit` | in tabella: `mpeg1z_decoder` |
| `802a199c` | `mpeg1z_decode_end` | 40 |  | `mpeg1z_common_end`, `Mpg1DecoderEnd` | in tabella: `mpeg1z_decoder` |
| `802a19c4` | `mpeg1z_decode_picture_header` | 2276 | Testi: `startcode: %3X`, `Picture Start Code`, `Slice Start Code` +17 | `align_get_bits`, `Printf_B`, `show_bits_long`, `__assfail` | `mpeg1z_decode_frame` |
| `802a22a8` | `mpeg1z_decode_frame` | 1588 | Testi: `Returning since avctx->hurry_up>=5`, `mpeg1z_decode_frame returning - no supplementary…`, `header damaged` +1. Dati: `mpa_huffbits_13` | `free_picture`, `init_get_bits`, `mpeg1z_decode_picture_header`, `Printf_B`, `mpeg1z_frame_start` +6 | in tabella: `mpeg1z_decoder` |
| `802a28dc` | `mpeg1z_encode_picture_header` | 3672 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)`, `Os/Include/..\Av\Include\/common.h`. Dati: `frame_rate_tab` | `put_header`, `__udivdi3`, `__umoddi3`, `Printf_B`, `__assfail` | `mpeg1z_encode_picture` |
| `802a3734` | `mpeg1z_set_fcode` | 96 | Dati: `uiMpg1FCodeSizes` | — | `mpeg1z_encode_picture` |
| `802a3794` | `mpeg1_encode_skip_frame` | 252 |  | `align_put_bits`, `flush_put_bits` | — |
| `802a3890` | `mpeg1z_encode_picture` | 796 |  | `init_put_bits`, `find_unused_picture`, `alloc_picture`, `BrcGetTargetRatio`, `mpeg1z_frame_start` +6 | in tabella: `mpeg1z_encoder` |
| `802a3bac` | `mpeg1z_encode_init` | 972 | Dati: `frame_rate_tab`, `hGlobalPool` | `mpeg1z_common_init`, `BrcInit`, `BrcDebugStart`, `__divdi3`, `MepGetBufferGeometry` +4 | in tabella: `mpeg1z_encoder` |
| `802a3f78` | `mpeg1z_encode_end` | 168 |  | `mpeg1z_common_end`, `PoolFreeEx`, `BrcDebugEnd`, `Mpg1EncoderEnd` | in tabella: `mpeg1z_encoder` |

## Os/Avz/Codec10/Drivers/Mpeg1/Mpg1Encoder.c

6 funzioni, da `802a4020` a `802a55a8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802a4020` | `Mpg1EncoderInit` | 1152 | Testi: `Error during loading AVZ tables by %s 0x%08X`. Dati: `_libc_data`, `byMotionPenaltyDmvCost`, `bUnpredictableState.1` +12 | `AvzLoadTablesList4Codec`, `fprintf`, `PathSetCodecOwnerId`, `CguUnitSetEnabled`, `MepCommonInit` +7 | `mpeg1z_encode_init` |
| `802a44a0` | `Mpg1EncodeConfigFrameI` | 136 | Dati: `psMepMbStageFrameI`, `hClientFifoRead2` | `DcuClientSet` | `Mpg1EncodeFrame` |
| `802a4528` | `Mpg1EncodeConfigFrameP` | 700 | Dati: `uiMpg1FCodeSizes`, `hClientFifoRead2`, `psMepMbStageFramePB` | `DcuClientSet` | `Mpg1EncodeFrame` |
| `802a47e4` | `Mpg1EncodeConfigFrameB` | 760 | Dati: `uiMpg1FCodeSizes`, `hClientFifoRead2`, `psMepMbStageFramePB` | `DcuClientSet` | `Mpg1EncodeFrame` |
| `802a4adc` | `Mpg1EncodeFrame` | 2764 | Testi: `CaptAV(%x), PreFAV(%x)`. Dati: `gulChipFreq`, `hClientConverter`, `hClientReconstructedY` +10 | `PathGetCodecOwnerId`, `CguUnitSetEnabled`, `MepWriteCodeFifo`, `MepCodeClientsInit`, `DcuClientSet` +14 | `mpeg1z_encode_picture` |
| `802a55a8` | `Mpg1EncoderEnd` | 96 | Dati: `psMepMbStageFrameI`, `psMepMbStageFramePB` | `MepCommonEnd`, `PoolFreeEx`, `AvzFreeTablesListOfCodec` | `mpeg1z_encode_end` |

## Os/Avz/Codec10/Drivers/Mpeg4/Mpg4Encoder.c

6 funzioni, da `802a5608` a `802a71a8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802a5608` | `Mpg4EncoderInit` | 1752 | Testi: `Error during loading AVZ tables by %s 0x%08X`. Dati: `gulChipFreq`, `uiMbCycleTime`, `byMotionPenaltyDmvCost` +21 | `AvzLoadTablesList4Codec`, `PathSetCodecOwnerId`, `CguUnitSetEnabled`, `MepCommonInit`, `MepLoadQuantizationTable` +7 | `mpeg4z_encode_init` |
| `802a5ce0` | `Mpg4EncodeConfigFrameI` | 148 | Dati: `psMepMbStageFrameI`, `hClientFifoRead2` | `DcuClientSet` | `Mpg4EncodeFrame` |
| `802a5d74` | `Mpg4EncodeConfigFrameP` | 940 | Dati: `uiMpg4FCodeSizes`, `psMepMbStageFramePB`, `hClientFifoRead2` | `DcuClientSet` | `Mpg4EncodeFrame` |
| `802a6120` | `Mpg4EncodeConfigFrameB` | 916 | Dati: `uiMpg4FCodeSizes`, `psMepMbStageFramePB`, `hClientFifoRead2` | `DcuClientSet` | `Mpg4EncodeFrame` |
| `802a64b4` | `Mpg4EncodeFrame` | 3316 | Dati: `mpa_huffbits_8`, `psMepMbStageFrameIQuarter`, `mpa_huffbits_13` +18 | `PathGetCodecOwnerId`, `CguUnitSetEnabled`, `MepWriteCodeFifo`, `MepCodeClientsInit`, `DcuClientSet` +13 | `mpeg4z_encode_picture` |
| `802a71a8` | `Mpg4EncoderEnd` | 120 | Dati: `psMepMbStageFrameIFull`, `psMepMbStageFramePB`, `psMepMbStageFrameIQuarter` | `MepCommonEnd`, `PoolFreeEx`, `AvzFreeTablesListOfCodec` | `mpeg4z_encode_end` |

## Os/Avz/aacdecz.c

4 funzioni, da `802a7220` a `802a7480`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802a7220` | `aac_decode_init` | 348 |  | `PoolAllocEx`, `CreateBitStream`, `memset`, `CAacDecoderOpen` | in tabella: `aacz_decoder` |
| `802a737c` | `aac_decode_end` | 184 |  | `DeleteBitStream`, `PoolFreeEx`, `closeSBR` | in tabella: `aacz_decoder` |
| `802a7434` | `aac_decode_frame_thread` | 76 |  | `CAacDecoder_DecodeFrame` | via puntatore: `aac_decode_frame` |
| `802a7480` | `aac_decode_frame` | 1128 | Testi: `psAacDecData failed`, `AAC error: ADTS header detected, ignoring` | `FeedBuffer`, `READ_HW_VER_C10`, `CAacDecoder_DecodeFrame`, `interleaveSamples`, `CAacDecoderInit` +7 | in tabella: `aacz_decoder` |

## Tra Os/Avz/aacdecz.c e Os/Avz/jpegz.c

1 funzioni, da `802a78e8` a `802a78e8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802a78e8` | `jpegz_decode_init` | 24 |  | — | in tabella: `jpegz_decoder` |

## Os/Avz/jpegz.c

2 funzioni, da `802a7900` a `802a7c88`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802a7900` | `jpegz_decode_frame` | 904 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `(bBaseline == TRUE) && (uwSize[0] != 0) && (uwSi…`, `ine == TRUE) && (uwSize[0] != 0) && (uwSize[1] !…` +1. Dati: `mpa_huffbits_13` | `memset`, `__assfail`, `Printf_B`, `PathCreate`, `PathSubmit` +4 | in tabella: `jpegz_decoder` |
| `802a7c88` | `jpegz_decode_end` | 64 |  | `PoolFreeEx` | in tabella: `jpegz_decoder` |

## Tra Os/Avz/jpegz.c e Os/Avz/AvzResource.c

6 funzioni, da `802a7cc8` a `802a8a94`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802a7cc8` | `BrcV1Init` | 284 |  | — | — |
| `802a7de4` | `BrcV1GetTargetRatio` | 2684 |  | — | `BrcGetTargetRatio` |
| `802a8860` | `BrcV1Feedback` | 540 |  | `Log2` | `BrcFeedback` |
| `802a8a7c` | `AvzGetReadResourceFunction` | 12 | Restituisce `g_ResourceReadCallback` | — | `AvzReadResource` |
| `802a8a88` | `AvzGetMemoryPoolMode` | 12 | Restituisce `g_bPoolAllocationMode` | — | `AvzGetMemoryPool`, `AvzPoolCreate`, `AvzPoolDestroy` |
| `802a8a94` | `AvzGetMemoryPool` | 64 | Dati: `hGlobalPool`, `hResourcePool` | `AvzGetMemoryPoolMode` | `AvzFreeResource`, `AvzReadResource` |

## Os/Avz/AvzResource.c

4 funzioni, da `802a8ad4` a `802a8c84`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802a8ad4` | `AvzFreeResource` | 72 | Dati: `allocatedSize4Tables` | `AvzGetMemoryPool`, `PoolFreeEx` | `AvzFreeTablesList`, `AvzFreeTablesListOfCodec` |
| `802a8b1c` | `AvzReadResource` | 348 | Testi: `Error during reading file %s, read %d bytes`. Dati: `allocatedSize4Tables`, `_libc_data` | `AvzGetReadResourceFunction`, `AvzGetMemoryPool`, `PoolAllocEx`, `memset`, `fprintf` | `AvzInitTablesList2Load`, `AvzLoadTablesList4Codec` |
| `802a8c78` | `AvzSetMemoryPoolMode` | 12 | Imposta `g_bPoolAllocationMode` | — | `AvzPoolCreate`, `AvzResourceAllocPoolMode` |
| `802a8c84` | `AvzPoolCreate` | 136 | Dati: `hGlobalPool`, `hResourcePool` | `AvzGetMemoryPoolMode`, `PoolCreateEx`, `AvzSetMemoryPoolMode` | `AvzInitTablesList2Load` |

## Tra Os/Avz/AvzResource.c e Os/Avz/Codec10/Drivers/Mpeg1/Mpg1Decoder.c

6 funzioni, da `802a8d0c` a `802a8e80`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802a8d0c` | `AvzPoolDestroy` | 52 | Dati: `hResourcePool` | `AvzGetMemoryPoolMode`, `PoolDestroy` | — |
| `802a8d40` | `AvzReadResourceRegisterCallback` | 12 | Imposta `g_ResourceReadCallback` | — | `AvzSetReadResourceCallback` |
| `802a8d4c` | `CabacLoadTable` | 52 |  | — | `H264DecodeFrame`, `H264EncodeFrame` |
| `802a8d80` | `Clip` | 28 |  | — | `CabacCreateTable` |
| `802a8d9c` | `CabacCreateTable` | 228 | Dati: `sCabacMN` | `Clip` | `H264DecodeFrame`, `H264EncodeFrame` |
| `802a8e80` | `Mpg1DecoderReset` | 488 | Dati: `wMpeg1QtIntra`, `byMpeg1DqtIntra`, `wMpeg1QtInter` +3 | `PathSetCodecOwnerId`, `CguUnitSetEnabled`, `MepLoadQuantizationTable`, `AvzGetMpg1GppCode`, `MepLoadCode` +2 | `Mpg1DecoderInit`, `Mpg1DecodeFrame` |

## Os/Avz/Codec10/Drivers/Mpeg1/Mpg1Decoder.c

2 funzioni, da `802a9068` a `802a90fc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802a9068` | `Mpg1DecoderInit` | 148 | Testi: `Error during loading AVZ tables by %s 0x%08X`. Dati: `_libc_data` | `AvzLoadTablesList4Codec`, `fprintf`, `MepCommonInit`, `Mpg1DecoderReset` | `mpeg1z_decode_init` |
| `802a90fc` | `Mpg1DecodeFrame` | 1544 | Testi: `Mep for frame %d ended due to VLC decoding error…`. Dati: `gulChipFreq`, `hClientReconstructedY`, `hClientReconstructedC` +6 | `PathGetCodecOwnerId`, `Mpg1DecoderReset`, `CguUnitSetEnabled`, `MepCodeClientsInit`, `DcuClientSet` +8 | `mpeg1z_decode_frame` |

## Tra Os/Avz/Codec10/Drivers/Mpeg1/Mpg1Decoder.c e Os/Avz/Codec10/Drivers/Mpeg4/Mpg4Decoder.c

2 funzioni, da `802a9704` a `802a972c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802a9704` | `Mpg1DecoderEnd` | 40 |  | `MepCommonEnd`, `AvzFreeTablesListOfCodec` | `mpeg1z_decode_end` |
| `802a972c` | `Mpg4DecoderReset` | 644 | Dati: `wMpeg4QtIntra`, `byMpeg4DqtIntra`, `wMpeg4QtInter` +6 | `PathSetCodecOwnerId`, `CguUnitSetEnabled`, `MepLoadQuantizationTable`, `AvzGetMpg4GppCode`, `MepLoadCode` +2 | `Mpg4DecoderInit`, `Mpg4DecodeFrame` |

## Os/Avz/Codec10/Drivers/Mpeg4/Mpg4Decoder.c

2 funzioni, da `802a99b0` a `802a9a44`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802a99b0` | `Mpg4DecoderInit` | 148 | Testi: `Error during loading AVZ tables by %s 0x%08X`. Dati: `_libc_data` | `AvzLoadTablesList4Codec`, `fprintf`, `MepCommonInit`, `Mpg4DecoderReset` | `mpeg4z_decode_init` |
| `802a9a44` | `Mpg4DecodeFrame` | 2068 | Testi: `Mep for frame %d ended due to VLC decoding error…`. Dati: `hClientConverter`, `hClientReconstructedY`, `hClientReconstructedC` +7 | `PathGetCodecOwnerId`, `Mpg4DecoderReset`, `CguUnitSetEnabled`, `MepCodeClientsInit`, `DcuClientSet` +8 | `mpeg4z_decode_frame_actual` |

## Tra Os/Avz/Codec10/Drivers/Mpeg4/Mpg4Decoder.c e Os/Avz/brcz.c

1 funzioni, da `802aa258` a `802aa258`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802aa258` | `Mpg4DecoderEnd` | 40 |  | `MepCommonEnd`, `AvzFreeTablesListOfCodec` | `mpeg4z_decode_end` |

## Os/Avz/brcz.c

1 funzioni, da `802aa280` a `802aa280`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802aa280` | `BrcInit` | 292 | Testi: `V1 algorithm is not supported` | `OsSysHaltEx`, `BrcCbrInit` | `h264z_encode_init`, `mpeg4z_encode_init`, `mpeg1z_encode_init` |

## Tra Os/Avz/brcz.c e Os/Avz/Codec10/Drivers/H264/H264Encoder.c

4 funzioni, da `802aa3a4` a `802aa46c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802aa3a4` | `BrcGetTargetRatio` | 108 |  | `BrcV1GetTargetRatio`, `BrcCbrGetTargetRatio` | `h264z_encode_picture`, `mpeg4z_encode_picture`, `mpeg1z_encode_picture` |
| `802aa410` | `BrcFeedback` | 60 |  | `BrcV1Feedback`, `BrcCbrFeedback` | `h264z_encode_picture`, `mpeg4z_encode_picture`, `mpeg1z_encode_picture` |
| `802aa44c` | `BrcDebugStart` | 32 |  | `BrcCbrDebugStart` | `h264z_encode_init`, `mpeg4z_encode_init`, `mpeg1z_encode_init` |
| `802aa46c` | `BrcDebugEnd` | 32 |  | `BrcCbrDebugEnd` | `h264z_encode_end`, `mpeg4z_encode_end`, `mpeg1z_encode_end` |

## Os/Avz/Codec10/Drivers/H264/H264Encoder.c

4 funzioni, da `802aa48c` a `802ac860`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802aa48c` | `H264EncoderInit` | 1992 | Testi: `Error during loading AVZ tables by %s 0x%08X`. Dati: `gulChipFreq`, `uiMbCycleTime`, `byMotionPenaltyDmvCost` +24 | `AvzLoadTablesList4Codec`, `PathSetCodecOwnerId`, `CguUnitSetEnabled`, `MepCommonInit`, `PoolAllocEx` +4 | `h264z_encode_init` |
| `802aac54` | `H264EncodeConfigFrameB` | 904 | Dati: `psMepMbStageFramePB`, `hClientFifoRead2` | `DcuClientSet` | `H264EncodeFrame` |
| `802aafdc` | `H264EncodeFrame` | 6276 | Testi: `[VCLD] - Start`, `[VCLD] - Stop`, `pore` +1. Dati: `psMepMbStageFrameIFull`, `psMepMbStageFrameI`, `uwQpChromaLUT` +25 | `PathGetCodecOwnerId`, `CguUnitSetEnabled`, `CabacCreateTable`, `CabacLoadTable`, `MepWriteCodeFifo` +18 | `h264z_encode_picture` |
| `802ac860` | `H264EncoderEnd` | 192 | Dati: `psMepMbStageFrameIFull`, `psMepMbStageFrameIQuarter`, `psMepMbStageFramePB` +3 | `MepCommonEnd`, `PoolFreeEx`, `AvzFreeTablesListOfCodec` | `h264z_encode_end` |

## Tra Os/Avz/Codec10/Drivers/H264/H264Encoder.c e Os/Avz/BrcCbr.c

32 funzioni, da `802ac920` a `802ad99c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802ac920` | `_AvzMarkTableLoaded` | 20 | Dati: `uiCodecsTableInMemory` | — | `AvzInitTablesList2Load`, `AvzLoadTablesList4Codec` |
| `802ac934` | `_AvzMarkTableUnLoaded` | 24 | Dati: `uiCodecsTableInMemory` | — | `AvzFreeTablesListOfCodec` |
| `802ac94c` | `_AvzIsTableAlreadyLoaded` | 20 | Dati: `uiCodecsTableInMemory` | — | `AvzLoadTablesList4Codec`, `AvzFreeTablesListOfCodec` |
| `802ac960` | `AvzMarkTablesPermanency` | 20 | Dati: `guiTablesPermanency` | — | `AvzSetTablesPermanency` |
| `802ac974` | `AvzUnMarkTablesPermanency` | 24 | Dati: `guiTablesPermanency` | — | `AvzSetTablesPermanency` |
| `802ac98c` | `AvzResourceAllocPoolMode` | 8 | Breve; unica chiamata a `AvzSetMemoryPoolMode` | `AvzSetMemoryPoolMode` | — |
| `802ac994` | `_AvzIsTablePermanent` | 20 | Dati: `guiTablesPermanency` | — | `AvzFreeTablesListOfCodec` |
| `802ac9a8` | `AvzInitTablesList2Load` | 132 | Dati: `g_ulTableSizes`, `g_pulTablesList`, `g_szFileNameList` | `AvzPoolCreate`, `AvzReadResource`, `_AvzMarkTableLoaded` | `AvzTablesLoad` |
| `802aca2c` | `AvzLoadTablesList4Codec` | 1080 | Testi: `AvzTableLoad: Error code 0x%08X`. Dati: `g_ulTableSizesH264Enc`, `g_pulTablesListH264Enc`, `g_szFileNameListH264Enc` +16 | `_AvzIsTableAlreadyLoaded`, `AvzReadResource`, `_AvzMarkTableLoaded`, `fprintf` | `AvzLoadTablesCodec`, `H264DecoderInit`, `Mpg1EncoderInit`, `Mpg4EncoderInit`, `Mpg1DecoderInit` +2 |
| `802ace64` | `AvzFreeTablesList` | 112 | Dati: `g_ulTableSizes`, `g_pulTablesList` | `AvzFreeResource` | — |
| `802aced4` | `AvzFreeTablesListOfCodec` | 840 | Dati: `g_ulTableSizesMpeg4Dec`, `g_pulTablesListMpeg4Dec`, `g_ulTableSizesH264Enc` +9 | `_AvzIsTableAlreadyLoaded`, `_AvzIsTablePermanent`, `AvzFreeResource`, `_AvzMarkTableUnLoaded` | `AvzFreeTablesOfCodec`, `H264DecoderEnd`, `Mpg1EncoderEnd`, `Mpg4EncoderEnd`, `Mpg1DecoderEnd` +2 |
| `802ad21c` | `AvzGetH264BCode` | 96 | Testi: `Uninitialized table %s %d`, `AvzGetH264BCode`. Dati: `gpulH264BCode`, `_libc_data` | `fprintf` | `H264EncodeFrame` |
| `802ad27c` | `AvzGetH264BV0Code` | 96 | Testi: `Uninitialized table %s %d`, `AvzGetH264BV0Code`. Dati: `gpulH264BV0Code`, `_libc_data` | `fprintf` | `H264EncodeFrame` |
| `802ad2dc` | `AvzGetH264GppCabacCode` | 96 | Testi: `Uninitialized table %s %d`, `AvzGetH264GppCabacCode`. Dati: `gpulH264GppCabacCode`, `_libc_data` | `fprintf` | `H264DecoderReset` |
| `802ad33c` | `AvzGetH264ICode` | 96 | Testi: `Uninitialized table %s %d`, `AvzGetH264ICode`. Dati: `gpulH264ICode`, `_libc_data` | `fprintf` | `H264EncodeFrame` |
| `802ad39c` | `AvzGetH264IV0Code` | 96 | Testi: `Uninitialized table %s %d`, `AvzGetH264IV0Code`. Dati: `gpulH264IV0Code`, `_libc_data` | `fprintf` | `H264EncodeFrame` |
| `802ad3fc` | `AvzGetH264PCode` | 96 | Testi: `Uninitialized table %s %d`, `AvzGetH264PCode`. Dati: `gpulH264PCode`, `_libc_data` | `fprintf` | `H264EncodeFrame` |
| `802ad45c` | `AvzGetH264PV0Code` | 96 | Testi: `Uninitialized table %s %d`, `AvzGetH264PV0Code`. Dati: `gpulH264PV0Code`, `_libc_data` | `fprintf` | `H264EncodeFrame` |
| `802ad4bc` | `AvzGetH264VldCodeMemory` | 96 | Testi: `Uninitialized table %s %d`, `AvzGetH264VldCodeMemory`. Dati: `gpulH264VldCodeMemory`, `_libc_data` | `fprintf` | `H264DecoderReset` |
| `802ad51c` | `AvzGetMpg1BCode` | 96 | Testi: `Uninitialized table %s %d`, `AvzGetMpg1BCode`. Dati: `gpulMpg1BCode`, `_libc_data` | `fprintf` | `Mpg1EncodeFrame` |
| `802ad57c` | `AvzGetMpg1GppCode` | 96 | Testi: `Uninitialized table %s %d`, `AvzGetMpg1GppCode`. Dati: `gpulMpg1GppCode`, `_libc_data` | `fprintf` | `Mpg1DecoderReset` |
| `802ad5dc` | `AvzGetMpg1ICode` | 96 | Testi: `Uninitialized table %s %d`, `AvzGetMpg1ICode`. Dati: `gpulMpg1ICode`, `_libc_data` | `fprintf` | `Mpg1EncodeFrame` |
| `802ad63c` | `AvzGetMpg1VldCodeMemory` | 96 | Testi: `Uninitialized table %s %d`, `AvzGetMpg1VldCodeMemory`. Dati: `gpulMpg1VldCodeMemory`, `_libc_data` | `fprintf` | `Mpg1DecoderReset` |
| `802ad69c` | `AvzGetMpg1VlceCodeMemory` | 96 | Testi: `Uninitialized table %s %d`, `AvzGetMpg1VlceCodeMemory`. Dati: `gpulMpg1VlceCodeMemory`, `_libc_data` | `fprintf` | `Mpg1EncoderInit` |
| `802ad6fc` | `AvzGetMpg1PCode` | 96 | Testi: `Uninitialized table %s %d`, `AvzGetMpg1PCode`. Dati: `gpulMpg1PCode`, `_libc_data` | `fprintf` | `Mpg1EncodeFrame` |
| `802ad75c` | `AvzGetMpg4GppCode` | 96 | Testi: `Uninitialized table %s %d`, `AvzGetMpg4GppCode`. Dati: `gpulMpg4GppCode`, `_libc_data` | `fprintf` | `Mpg4DecoderReset` |
| `802ad7bc` | `AvzGetMpg4ICode` | 96 | Testi: `Uninitialized table %s %d`, `AvzGetMpg4ICode`. Dati: `gpulMpg4ICode`, `_libc_data` | `fprintf` | `Mpg4EncodeFrame` |
| `802ad81c` | `AvzGetMpg4VldCodeMemory` | 96 | Testi: `Uninitialized table %s %d`, `AvzGetMpg4VldCodeMemory`. Dati: `gpulMpg4VldCodeMemory`, `_libc_data` | `fprintf` | `Mpg4DecoderReset` |
| `802ad87c` | `AvzGetMpg4BCode` | 96 | Testi: `Uninitialized table %s %d`, `AvzGetMpg4BCode`. Dati: `gpulMpg4BCode`, `_libc_data` | `fprintf` | `Mpg4EncodeFrame` |
| `802ad8dc` | `AvzGetMpg4VlceCodeMemory` | 96 | Testi: `Uninitialized table %s %d`, `AvzGetMpg4VlceCodeMemory`. Dati: `gpulMpg4VlceCodeMemory`, `_libc_data` | `fprintf` | `Mpg4EncoderInit` |
| `802ad93c` | `AvzGetMpg4PCode` | 96 | Testi: `Uninitialized table %s %d`, `AvzGetMpg4PCode`. Dati: `gpulMpg4PCode`, `_libc_data` | `fprintf` | `Mpg4EncodeFrame` |
| `802ad99c` | `GetQstep` | 100 | Dati: `iQp2Qstep.0` | — | `BrcCbrInit` |

## Os/Avz/BrcCbr.c

1 funzioni, da `802ada00` a `802ada00`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802ada00` | `BrcCbrInit` | 1528 | Testi: `CR: %d, BR: %d, FR: %d, T0: %d, SIZE: %dx%d`, `Unknown HRD mode in BrcInit. Unexpected results.…`, `uwLpfMaxIndex[3*iIndex] != 0` | `Printf_B`, `GetQstep`, `__assfail` | `BrcInit` |

## Tra Os/Avz/BrcCbr.c e Os/Dpof/DpofJob.c

9 funzioni, da `802adff8` a `802af95c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802adff8` | `BrcCbrLimitQuant` | 92 |  | — | `BrcCbrSetQuantiser` |
| `802ae054` | `BrcCbrInterpolate` | 176 |  | `Log2` | `BrcCbrCalcQuantiser` |
| `802ae104` | `BrcCbrSortSizes` | 120 |  | — | `BrcCbrCalcQuantiser` |
| `802ae17c` | `BrcCbrCalcQuantiser` | 416 |  | `BrcCbrSortSizes`, `BrcCbrInterpolate` | `BrcCbrSetQuantiser` |
| `802ae31c` | `BrcCbrSetQuantiser` | 832 |  | `BrcCbrLimitQuant`, `BrcCbrCalcQuantiser`, `__udivdi3` | `BrcCbrGetTargetRatio` |
| `802ae65c` | `BrcCbrGetTargetRatio` | 2648 | Testi: `Unknown frame type` | `BrcCbrSetQuantiser`, `__divdi3`, `Printf_B` | `BrcGetTargetRatio` |
| `802af0b4` | `BrcCbrFeedback` | 2208 |  | `__divdi3` | `BrcFeedback` |
| `802af954` | `BrcCbrDebugStart` | 8 | Vuota: non fa nulla | — | `BrcDebugStart` |
| `802af95c` | `BrcCbrDebugEnd` | 8 | Vuota: non fa nulla | — | `BrcDebugEnd` |

## Zcam/Zmovie/Services/ApsAv.c

4 funzioni, da `8030effc` a `8030f8c4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8030effc` | `ApsDcfAccessCachedAvInfo` | 524 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `psAvInfo != NULL`, `puiFileType != NULL`. Dati: `uiCacheTime.2`, `szCachedName.0`, `sAvInfo.1` +1 | `_tx_counter_get`, `strcpy`, `PoolFreeEx`, `strcmp`, `__assfail` | `ApsDcfGetAvInfo` |
| `8030f208` | `ApsDcfGetAvInfo` | 1716 | Testi: `mov`, `AvInputOpenFile failed to open %s`. Dati: `gbMp3SupportMpeg25` | `memset`, `ApsDcfAccessCachedAvInfo`, `AvGetOpenInputFileFn`, `HceIsMpegSupported`, `__udivdi3` +6 | `IndexDrawObject`, `DirectDecompressAudioFile`, `DirectAudioFileInfoGet`, `AppDcfGetFileType`, `ThreadAvAudioPlayDecoder` +2 |
| `8030f8bc` | `ApsAvLoadMepCodeBuf` | 8 | Restituisce sempre 0 | — | `ApsAvGetFirstFrame`, `StillMpeg4Main`, `ApsEditMovieConvertMovieFrame`, `BrowseMpeg4Main` |
| `8030f8c4` | `ApsAvGetFirstFrame` | 1032 | Testi: `zoom` | `ApsAvLoadMepCodeBuf`, `AvGetMepSetCodeBufFn`, `AvGetOpenInputFileFn`, `AvGetReadSeekFn`, `AvGetCodecFindDecoderFn` +7 | `ApsLoadObject`, `ApsQuasiLoadObject` |

## Tra Zcam/Zmovie/Services/ApsAv.c e Zcam/Zmovie/Still/Video.c

10 funzioni, da `8030fccc` a `8030fe38`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8030fccc` | `ApsAvLoadCopCodeBuf` | 8 | Restituisce sempre 0 | — | `MonitorTapeRecorder`, `StillMpeg4Main` |
| `8030fcd4` | `StillVideoDramCaptureInit` | 56 |  | `MovieGetCaps`, `MovieSetCaps` | `StillVideoInit` |
| `8030fd0c` | `StillDramVideoSetDataSizeToWrite` | 44 | Breve; unica chiamata a `MovieGetCaps` | `MovieGetCaps` | `StillVideoStart`, `MemoryWriterToFile`, `MemoryWriterAudioToDram`, `StillEncoderMain` |
| `8030fd38` | `StillDramVideoGetDataSizeToWrite` | 32 | Breve; unica chiamata a `MovieGetCaps` | `MovieGetCaps` | `MemoryWriterToFile`, `MemoryWriterAudioToDram`, `StillEncoderMain` |
| `8030fd58` | `StillDramVideoSetVideoPool` | 44 | Breve; unica chiamata a `MovieGetCaps` | `MovieGetCaps` | `StillVideoDramCreatePool`, `StillVideoDramReleasePool` |
| `8030fd84` | `StillDramVideoGetVideoPool` | 32 | Breve; unica chiamata a `MovieGetCaps` | `MovieGetCaps` | `StillVideoDramReleasePool`, `MemoryWriterAudioToDram`, `StillEncoderMain` |
| `8030fda4` | `StillDramVideoSetVideoPoolSize` | 44 | Breve; unica chiamata a `MovieGetCaps` | `MovieGetCaps` | `ApsAviSetDramVideoPoolSize` |
| `8030fdd0` | `StillDramVideoGetVideoPoolSize` | 32 | Breve; unica chiamata a `MovieGetCaps` | `MovieGetCaps` | `StillDramVideoGetQueBufferSize`, `StillVideoDramCreatePool`, `ApsAviSetDramVideoPoolSize`, `ApsAviGetDramVideoPoolSize` |
| `8030fdf0` | `StillDramVideoGetQueBufferSize` | 72 |  | `StillDramVideoGetVideoPoolSize` | `StillDramVideoCreateAudioQue`, `StillVideoStart` |
| `8030fe38` | `IsDramVideoMode` | 32 | Breve; unica chiamata a `MovieGetCaps` | `MovieGetCaps` | `StillDramVideoCreateAudioQue`, `StillVideoStop`, `StillVideoStart`, `ApsAviWriteChunk`, `StillWriterStart` +2 |

## Zcam/Zmovie/Still/Video.c

14 funzioni, da `8030fe58` a `80310d0c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8030fe58` | `StillDramVideoCreateAudioQue` | 160 | Testi: `AudioFramesQueue` | `MovieGetCaps`, `IsDramVideoMode`, `StillDramVideoGetQueBufferSize`, `PoolAllocEx`, `_tx_queue_create` | `StillVideoStart` |
| `8030fef8` | `StillVideoDramCreatePool` | 156 | Testi: `video pool create successfully!`, `video pool create fail!`. Dati: `hGlobalPool` | `StillDramVideoGetVideoPoolSize`, `PoolCreateEx`, `Printf_B`, `StillDramVideoSetVideoPool` | `StillVideoStart` |
| `8030ff94` | `StillVideoDramReleasePool` | 84 |  | `StillDramVideoGetVideoPool`, `PoolDestroy`, `StillDramVideoSetVideoPool` | `StillVideoStop` |
| `8030ffe8` | `VideoTimeout` | 88 | Dati: `bAviAudioDummy`, `bStillVideoAbort` | `MovieGetCaps`, `MovieSetCaps` | via puntatore: `StillVideoProcessTimer` |
| `80310040` | `StillVideoSetDisplayWindow` | 296 |  | `MovieGetCaps` | `StillOnDisplayWindow` |
| `80310168` | `StillVideoUpdateDisplayWindow` | 984 |  | `LayerGetHandle`, `MovieGetCaps`, `LayerHold`, `LayerGetScaleRatio`, `DisplayGetCaps` +3 | `StillVideoStart`, `StillStreamMain`, `StillEncoderMain` |
| `80310540` | `StillGetVideoCompressedQueueSize` | 152 |  | `MovieGetCaps` | `StillVideoStart`, `DefaultWriterMain`, `VideoWriterMain`, `StillEncoderMain` |
| `803105d8` | `StillVideoProcessTimer` | 140 | Testi: `VideoTimer` | `MovieGetCaps`, `TimerCreate`, `MovieSetCaps` | `StillVideoStart`, `StillVideoSetParam` |
| `80310664` | `StillVideoStop` | 1228 | Dati: `txProcessedFramesQueue`, `pbyFramesQueueBuffer`, `txEmptyFramesQueue` +6 | `MovieGetCaps`, `LayerGetHandle`, `TimerDestroy`, `_tx_queue_receive`, `PoolFreeEx` +23 | `StillOnModeEnd` |
| `80310b30` | `StillVideoInit` | 408 | Dati: `guwMjpegFormat` | `MovieGetCaps`, `MovieSetCaps`, `StillVideoDramCaptureInit` | `AppInitMovie` |
| `80310cc8` | `StillVideoFrameInit` | 8 |  | — | `StillEncoderMain` |
| `80310cd0` | `StillVideoSetFrameAttr` | 44 |  | — | `StillEncoderMain` |
| `80310cfc` | `StillVideoGetFrameAttr` | 16 |  | — | `MemoryWriterToFile` |
| `80310d0c` | `StillVideoStart` | 1960 | Testi: `ProcessedFramesQueue`, `EmptyFramesQueue`, `LdcFramesQueue` +6. Dati: `txProcessedFramesQueue`, `pbyFramesQueueBuffer`, `txEmptyFramesQueue` +13 | `StillRawVideoStart`, `LayerGetHandle`, `MovieGetCaps`, `MovieSetCaps`, `StillGetVideoCompressedQueueSize` +35 | `StillStartMode` |

## Tra Zcam/Zmovie/Still/Video.c e Zcam/Zmovie/Services/ApsAvi.c

14 funzioni, da `803114b4` a `80311a80`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `803114b4` | `StillVideoSetMicroStepRes` | 52 |  | `MovieSetCaps` | `StillOnSetImageSize` |
| `803114e8` | `StillVideoGetMicroStepRes` | 68 |  | `MovieGetCaps` | `ApsAviOpenFileWrite` |
| `8031152c` | `StillVideoSetAudioEndMuteSec` | 12 | Breve; unica chiamata a `MovieSetCaps` | `MovieSetCaps` | `StillVideoSetParam` |
| `80311538` | `StillVideoGetAudioEndMuteSec` | 44 | Breve; unica chiamata a `MovieGetCaps` | `MovieGetCaps` | — |
| `80311564` | `StillVideoSetParam` | 652 | Dati: `uiStillMode`, `bAviPause`, `sVideoParam` | `MovieGetCaps`, `MovieSetCaps`, `StillVideoProcessTimer`, `StillVideoSetAudioEndMuteSec` | `StillOnModeStart`, `StillOnSetMJPEGParam`, `ClipWriterMain` |
| `803117f0` | `StillVideoGetParam` | 208 | Dati: `bAviPause`, `sVideoParam` | `MovieGetCaps` | `StillGetMjpegEncodeFlags`, `StoreAviResumeData`, `GetAviResumeData`, `VideoOpenFileAppend`, `ClipWriterMain` +1 |
| `803118c0` | `StillGetMjpegEncodeFlags` | 40 | Breve; unica chiamata a `StillVideoGetParam` | `StillVideoGetParam` | `DirectCreateMovieFrame`, `DirectAviCreateFrame`, `StillEncoderMain` |
| `803118e8` | `ApsAviSetMaxFileSizeMargin` | 12 | Imposta `ulMaxFileSizeMargin` | — | `AppSetParamLong` |
| `803118f4` | `ApsAviGetMaxFileSizeMargin` | 12 | Restituisce `ulMaxFileSizeMargin` | — | `ApsSetFileSizeLimit` |
| `80311900` | `ApsSetFileSizeLimit` | 124 | Dati: `guiAppMaxFileSizeInK`, `uiAviFileSizeLimitInK` | `ApsAviGetMaxFileSizeMargin` | `ApsAviCheckReachedMaxFileSize` |
| `8031197c` | `ApsSetSpecialHandleFlag` | 16 | Dati: `ulAviSpecialHandleFlag` | — | `AppSetParamLong` |
| `8031198c` | `ApsAviIsVideoExists` | 140 | Dati: `uwOpenedMjpegFormat` | — | `DirectAviGetYUVFrame`, `AppGetImageAttributes`, `ApsAviGetClipTime`, `ApsAviGetCaps`, `ApsAviOpenFileRead` +5 |
| `80311a18` | `ApsAviIsChunkVideo` | 104 | Dati: `uwOpenedMjpegFormat` | — | `DirectAviSearchVideoIndex`, `ApsAviIsChunkAudio`, `ApsAviGetCaps`, `ApsAviLoad`, `ApsEditMovieGetFrameData` +4 |
| `80311a80` | `ApsAviAssumeStreamNumber` | 128 |  | — | `ApsAviGetStreamId`, `ApsAviCloseWrite`, `ApsAviWriteChunk` |

## Zcam/Zmovie/Services/ApsAvi.c

50 funzioni, da `80311b00` a `80317f34`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80311b00` | `ApsAviClose` | 488 | Dati: `uwOpenedMjpegFormat`, `guiOpenForRead`, `guwMjpegFormat` +1 | `AvGetCloseInputFileFn`, `_fx_file_close`, `PoolFreeEx`, `MovieSetCaps`, `RiffClose` +1 | `DirectAviFileClose`, `AppGetImageAttributes`, `ApsAviLoad`, `VideoCreateNewFile`, `VideoOpenFileAppend` +10 |
| `80311ce8` | `ApsAviIsAudioExists` | 140 | Dati: `uwOpenedMjpegFormat` | — | `AppGetParamLong`, `DirectAviSearchVideoIndex`, `DirectAviDeleteFrame`, `AppGetImageAttributes`, `ApsAviIsChunkAudio` +13 |
| `80311d74` | `ApsAviGetClipTime` | 308 | Dati: `uwOpenedMjpegFormat` | `__udivdi3`, `ApsAviIsVideoExists` | `AppGetImageAttributes` |
| `80311ea8` | `ApsAviGetChunkSize` | 64 |  | — | `AppGetImageAttributes`, `ApsAviReadChunk`, `ApsAviGetMutingParams`, `ApsAviAudioMuteEnd` |
| `80311ee8` | `ApsAviIsChunkAudio` | 112 | Dati: `uwOpenedMjpegFormat` | `ApsAviIsAudioExists`, `ApsAviIsChunkVideo` | `ApsAviGetCaps`, `ApsAviGetMutingParams`, `ApsAviAudioMuteEnd`, `BrowseReaderGetSyncAudio`, `BrowseReaderMain` +1 |
| `80311f58` | `ApsAviResetChunkId` | 16 | Dati: `lPrevIndex` | — | `ApsEditMovieGetFrameData`, `BrowseMjpegTrim` |
| `80311f68` | `ApsAviReadChunk` | 856 | Dati: `uwOpenedMjpegFormat`, `lPrevIndex` | `ApsAviGetChunkSize`, `RiffChunkSeek`, `PoolCallocEx`, `ApsAviIsAudioExists`, `AvGetReadSeekIdxFn` +5 | `DirectAviGetYUVFrame`, `ApsAviDeleteChunk`, `ApsAviLoad`, `ApsEditMovieGetFrameData`, `BrowseReaderGetSyncAudio` +2 |
| `803122c0` | `ApsAviReadChunkByIndex` | 388 | Testi: `ERROR: the function works with files without aud…`, `Currently only support MOV format!`. Dati: `uwOpenedMjpegFormat`, `hGlobalPool` | `ApsAviIsAudioExists`, `Printf_B`, `PoolCallocEx`, `AvGetReadSeekIdxFn`, `AvGetReadPacketFn` +1 | — |
| `80312444` | `ApsAviGetAudioCompressionType` | 120 | Testi: `Audio format %d not supported` | `Printf_B` | `ApsAviGetCaps` |
| `803124bc` | `ApsAviGetCaps` | 1136 | Testi: `Unsupported MOV Cap ID !!!`, `Unsupported AVI Cap ID!!!`. Dati: `uwOpenedMjpegFormat` | `OsSysHaltEx`, `ApsAviIsAudioExists`, `ApsAviGetAudioCompressionType`, `MovieGetCaps`, `ApsAviIsChunkAudio` +2 | `AppGetParamLong`, `IMAAdpcmGetBlockAlign`, `DirectAviSearchVideoIndex`, `DirectAviFileClose`, `DirectAviGetCaps` +17 |
| `8031292c` | `ApsAviIsAVI2Supported` | 32 | Breve; unica chiamata a `MovieGetCaps` | `MovieGetCaps` | `ApsAviOpenFileWrite`, `ApsAviCloseWrite`, `ApsAviWriteChunk`, `StoreAviResumeData` |
| `8031294c` | `ApsAviGetMutingParams` | 308 | Dati: `uiAudioRecordCompression` | `ApsAviGetCaps`, `MovieGetCaps`, `AudioQuery`, `ApsAviIsChunkAudio`, `ApsAviGetChunkSize` +1 | `ApsAviAudioMuteEnd` |
| `80312a80` | `ApsAviAudioMuteEnd` | 680 | Testi: `\AVI\movi`. Dati: `uwOpenedMjpegFormat` | `MovieGetCaps`, `ApsAviGetMutingParams`, `_fx_file_tell`, `RiffChunkOpen`, `ApsAviIsChunkAudio` +6 | `ApsAviCloseMov`, `ApsAviCloseWrite` |
| `80312d28` | `ApsAviCloseMov` | 556 | Testi: `Failed to write MOV trailer !`, `Couldn't close MOV file !`, `A:\AviModelStr.BIN` +1 | `MovieGetCaps`, `ApsAviAudioMuteEnd`, `AvGetWriteTrailerFn`, `PoolFreeEx`, `MovieSetCaps` +4 | `ApsAviCloseWrite` |
| `80312f54` | `ApsAviUpdateChunk` | 228 | Testi: `Failed to open %s` | `RiffChunkOpen`, `Printf_B`, `RiffChunkSeek`, `RiffChunkWrite` | `DirectAviUpdateChunk`, `ApsAviUpdateSuperIndex`, `ApsAviWritePartialIndexes`, `ApsAviCloseWrite` |
| `80313038` | `ApsAviGetLastStreamChunkPos` | 120 | Dati: `uwOpenedMjpegFormat` | `AvGetUrlFSeekFn`, `_fx_file_tell` | `ApsAviCheckReachedMaxFileSize` |
| `803130b0` | `ApsAviCheckReachedMaxFileSize` | 240 | Testi: `Reached to max filesize 0x%x`. Dati: `uiAviFileSizeLimitInK` | `ApsAviGetLastStreamChunkPos`, `HostPostMessage`, `AppSetStatusEvent`, `Printf_B`, `ApsSetFileSizeLimit` | `ApsAviWriteChunk` |
| `803131a0` | `ApsAviCloseFileOnPause` | 104 | Dati: `uwOpenedMjpegFormat` | `AvGetUrlFCloseFn`, `_fx_file_close`, `_fx_media_flush` | — |
| `80313208` | `ApsAviOpenFileOnResume` | 152 | Dati: `uwOpenedMjpegFormat`, `bAviPause` | `AvGetUrlFOpenFn`, `_fx_file_open` | — |
| `803132a0` | `ApsAviSetLastStreamChunkPos` | 124 | Dati: `uwOpenedMjpegFormat` | `AvGetUrlFSeekFn`, `_fx_file_seek` | — |
| `8031331c` | `ApsAviSetMjpegType` | 12 | Imposta `guwMjpegFormat` | — | `ApsAvRegisterMovFormat` |
| `80313328` | `ApsAviConvertIndexTables` | 336 | Dati: `uwOpenedMjpegFormat`, `hGlobalPool` | `PoolFreeEx`, `PoolAllocEx` | `ApsAviOpenFileOnModify` |
| `80313478` | `ApsAviDeleteChunk` | 404 | Testi: `ApsAviDeleteChunk: File must be opened by ApsAvi…`, `ApsAviDeleteChunk: custom chunk deleting is not …`. Dati: `uwOpenedMjpegFormat`, `hGlobalPool` | `ApsAviGetCaps`, `Printf_B`, `ApsAviReadChunk`, `PoolFreeEx` | `DirectAviDeleteFrame` |
| `8031360c` | `ApsAviSetDramVideoPoolSize` | 64 | Testi: `StillOnSetVideoPoolSize %d, %d` | `StillDramVideoSetVideoPoolSize`, `StillDramVideoGetVideoPoolSize`, `Printf_B` | `AppSetParamLong` |
| `8031364c` | `ApsAviGetDramVideoPoolSize` | 32 | Breve; unica chiamata a `StillDramVideoGetVideoPoolSize` | `StillDramVideoGetVideoPoolSize` | `AppGetParamLong` |
| `8031366c` | `ApsAviGetMinMediaSizeNeeded` | 44 | Dati: `ulDpofFileSizeInK`, `uiAppMediaKeepFree` | — | `MemoryWriterToFile` |
| `80313698` | `ApsAviSetAtomContent` | 180 | Chiama tramite puntatore | `ApsAvGetMovAtom`, `AvGetSetParametersFn` | `ApsAviOpenFileWrite` |
| `8031374c` | `ApsAviReadRiffChunk` | 192 | Testi: `Failed to open %s` | `RiffChunkOpen`, `Printf_B`, `RiffChunkSeek`, `RiffChunkRead` | `DirectAviReadRiffChunk` |
| `8031380c` | `ApsAviGetStreamId` | 172 |  | `ApsAviAssumeStreamNumber` | `ApsAviWriteSuperIndex`, `ApsAviWritePartial` |
| `803138b8` | `ApsAviWriteSuperIndex` | 256 | Testi: `indx` | `PoolCallocEx`, `ApsAviGetStreamId`, `RiffChunkWrite`, `PoolFreeEx` | `ApsAviOpenFileWrite` |
| `803139b8` | `ApsAviOpenFileWrite` | 5360 | Testi: `Cannot open more than one MJPEG at a time!!`, `mov`, `No more space on device (%d)` +28. Dati: `guwMjpegFormat`, `uwOpenedMjpegFormat`, `ulDpofFileSizeInK` +8 | `MovieGetCaps`, `PoolCallocEx`, `AvGetGuessFormatFn`, `AudioQuery`, `_fx_media_information_get` +27 | `DirectAviFileCreate`, `VideoCreateNewFile`, `VideoOpenFileAppend`, `ApsEditMovieAddFrameOnCreateMovie` |
| `80314ea8` | `ApsAviGetNextChunkNum` | 140 |  | — | `ApsAviWritePartial` |
| `80314f34` | `ApsAviWritePartial` | 616 | Testi: `ix01`, `oom`, `af_etc` +5 | `PoolCallocEx`, `ApsAviGetStreamId`, `ApsAviGetNextChunkNum`, `_fx_file_tell`, `RiffChunkWrite` +2 | `ApsAviWritePartialIndexes` |
| `8031519c` | `ApsAviUpdateSuperIndex` | 336 | Testi: `\AVI\hdrl\strl\indx`, `\AVI\hdrl\strl\.\strl\indx`, `Failed to update Super Index` | `Printf_B`, `ApsAviUpdateChunk` | `ApsAviWritePartialIndexes` |
| `803152ec` | `ApsAviWritePartialIndexes` | 1096 | Testi: `\AVI`, `Failed to update AVI`, `\AVI\hdrl\avih` +7 | `ApsAviGetCaps`, `ApsAviIsAudioExists`, `ApsAviWritePartial`, `_fx_file_tell`, `PoolCallocEx` +6 | `ApsAviCloseWrite`, `ApsAviWriteChunk` |
| `80315734` | `ApsAviCloseWrite` | 2520 | Testi: `Failed to write MOV trailer !`, `Couldn't close MOV file !`, `\AVI` +23. Dati: `uwOpenedMjpegFormat`, `guwAviRiffFlags`, `gulAviRiffMaxCustomChunkSize` +1 | `MovieGetCaps`, `PoolFreeEx`, `MovieSetCaps`, `ApsAviCloseMov`, `AvGetWriteTrailerFn` +13 | `DirectAviFileClose`, `StillVideoCloseFileAndHandle`, `ApsCloseAVIFileAndHandle`, `ApsEditMovieDelFrameOnExistMovie` |
| `8031610c` | `ApsAviWriteChunk` | 1484 | Testi: `No more space on device (%d)`, `Index table reallocated 0x%x, %d`. Dati: `uwOpenedMjpegFormat`, `ulDpofFileSizeInK`, `uiAppMediaKeepFree` +3 | `_fx_media_information_get`, `HostPostMessage`, `AppSetStatusEvent`, `Printf_B`, `ApsAviGetCaps` +13 | `DirectAviAddFrame`, `AudioWriteDummyFrame`, `MemoryWriterToFile`, `DefaultWriterMain`, `ApsEditMovieAddTextSample` +4 |
| `803166d8` | `ApsAviReadSuperEntries` | 256 | Testi: `\AVI\hdrl\strl\indx`, `\AVI\hdrl\strl\.\strl\indx` | `RiffChunkOpen`, `RiffChunkRead`, `PoolAllocEx` | `ApsAviOpenFileRead` |
| `803167d8` | `ApsAviCalculateNumOfMoviChunks` | 60 |  | — | `ApsAviOpenFileRead` |
| `80316814` | `ApsAviReadPartialEntries` | 344 |  | `PoolAllocEx`, `_fx_file_seek`, `_fx_file_read`, `PoolFreeEx`, `PoolCallocEx` | `ApsAviOpenFileRead` |
| `8031696c` | `ApsAviOpenFileRead` | 2920 | Testi: `\AVI\hdrl\avih`, `\AVI\hdrl\strl\strh`, `\AVI\idx1` +28. Dati: `guwMjpegFormat`, `uwOpenedMjpegFormat`, `guiOpenForRead` +3 | `memset`, `_fx_directory_information_get`, `AvGetOpenInputFileFn`, `MovieGetCaps`, `PoolFreeEx` +19 | `DirectAviFileOpen`, `AppGetImageAttributes`, `ApsAviOpenFileOnModify`, `ApsAviLoad`, `ApsOpenMovieOnModify` +3 |
| `803174d4` | `ApsAviOpenFileOnModify` | 488 | Testi: `Cannot open more than one MJPEG at a time!!`, `Couldn't open MOV file !`, `Couldn't open AVI file!` +1. Dati: `guwMjpegFormat`, `uwOpenedMjpegFormat` | `memset`, `_fx_directory_information_get`, `AvGetUrlFOpenFn`, `ApsAviOpenFileRead`, `Printf_B` +6 | `DirectAviFileOpen`, `DirectAviDeleteFrame`, `ApsOpenMovieOnModify` |
| `803176bc` | `ApsAviLoad` | 904 | Testi: `ApsAviLoad success at frame %d`. Dati: `ulAviSpecialHandleFlag`, `uwOpenedMjpegFormat`, `hGlobalPool` | `ApsAviOpenFileRead`, `ApsAviIsVideoExists`, `ApsAviIsChunkVideo`, `ApsAviReadChunk`, `ApsAviClose` +7 | `LoadAvi`, `PtpGetThumbHandler` |
| `80317a44` | `StoreAviResumeData` | 424 | Dati: `uwOpenedMjpegFormat`, `psAviResumeHandle`, `hGlobalPool` | `ApsAviIsAVI2Supported`, `RiffAllocateCopy`, `strcpy`, `memcpy`, `PoolAllocEx` +1 | `ClipWriterMain` |
| `80317bec` | `IsAviResumed` | 16 | Dati: `psAviResumeHandle` | — | `ClipWriterMain` |
| `80317bfc` | `ReleaseAviResumeData` | 208 | Dati: `psAviResumeHandle`, `hGlobalPool` | `PoolFreeEx`, `RiffReleaseCopy` | `GetAviResumeData`, `ClipWriterMain` |
| `80317ccc` | `GetAviResumeData` | 412 | Dati: `psAviResumeHandle`, `hGlobalPool` | `StillVideoGetParam`, `PoolAllocEx`, `RiffAllocateCopy`, `ReleaseAviResumeData`, `PoolReallocEx` +2 | `ClipWriterMain` |
| `80317e68` | `GetAviResumeFileName` | 28 | Dati: `psAviResumeHandle` | — | `ClipWriterMain` |
| `80317e84` | `ApsAviWriteResumeIndexTable` | 176 | Dati: `psAviResumeHandle` | `_fx_file_write` | `ClipWriterMain` |
| `80317f34` | `ApsAviReadResumeIndexTable` | 464 | Testi: `hAvi->ulFirstIndex = %d, Indexes read: %d`, `Error re-opening file for truncation!`, `Error opening file for read: %s!`. Dati: `psAviResumeHandle`, `hGlobalPool` | `_fx_file_open`, `_fx_file_seek`, `_fx_file_read`, `Printf_B`, `_fx_file_close` +3 | `VideoOpenFileAppend` |

## Tra Zcam/Zmovie/Services/ApsAvi.c e Zcam/Zmovie/Still/Mpeg4/StillMpeg4.c

13 funzioni, da `80318104` a `803189e4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80318104` | `I43_PlaybackClipCmd` | 80 | Testi: `I43_PlaybackClipCmd - 0x%x 0x%x` | `Printf_B`, `AppPlaybackClipCmd` | `avi_pause`, `avi_ffrew`, `avi_play`, `HCE_PAviDestructor`, `WavFile_Change_Direction` +8 |
| `80318154` | `I43_ConfigMovie` | 32 | Breve; unica chiamata a `AppConfigMovie` | `AppConfigMovie` | `reload_avi`, `HCE_RestoreCurrentImage`, `CaptureVideoClip`, `ConfigMPEGCapture` |
| `80318174` | `I43_CaptureClipCmd` | 36 | Breve; unica chiamata a `AppCaptureClipCmd` | `AppCaptureClipCmd` | — |
| `80318198` | `I43_EditMovie` | 36 | Breve; unica chiamata a `ApsEditMovie` | `ApsEditMovie` | `Avi_CancelEditMovie`, `AVI_Trimming` |
| `803181bc` | `GraphGetStatus` | 12 | Restituisce `uiGraphStatus` | — | `StillMpeg4CaptureSnapshot`, `RecorderProc`, `StillMpeg4End`, `StillMpeg4FreeSnapshotCustomPool`, `StillMpeg4Main` |
| `803181c8` | `GraphSetStatus` | 12 | Imposta `uiGraphStatus` | — | `RecorderProc`, `StillMpeg4Init`, `StillMpeg4End`, `StillMpeg4Main` |
| `803181d4` | `StillMpeg4SetClipType` | 248 | Testi: `ASF`, `MOV`, `AVI` +2. Dati: `szMovieExt`, `sMovieParam` | `strcmp` | `StillMpeg4Init`, `StillMpeg4SetParam` |
| `803182cc` | `StillMpeg4CalcStabMargins` | 256 |  | — | `StillMpeg4GetStabMaxWindow`, `StillMpeg4AddStabMargins`, `StillMpeg4Main` |
| `803183cc` | `StillMpeg4CaptureSnapshot` | 92 | Dati: `hGrMovie` | `GraphGetStatus`, `DirectMovieGetRecorderCaptureNextFrame` | `StillOnModeStart` |
| `80318428` | `StillMpeg4Abort` | 44 | Breve; unica chiamata a `ApsPipePost` | `ApsPipePost` | `StillOnActive`, `StillOnModeStart`, `RecorderProc`, `StillMpeg4Main` |
| `80318454` | `RecorderProc` | 1016 | Testi: `No more space on device (%d %d)`, `IO error (%d %d)`, `Reached to max filesize (%d %d)`. Dati: `hMoviePath`, `uiStillFixDefPixel` | `DirectMovieGetGraphDefaultProc`, `HostPostMessage`, `StillMpeg4Abort`, `AppSetStatusEvent`, `Printf_B` +9 | via puntatore: `StillMpeg4Main` |
| `8031884c` | `StillMpeg4Init` | 408 | Dati: `pvIpuHqImageProcessing`, `uiIpuHqImageProcessingEnable` | `StillMpeg4SetClipType`, `GraphSetStatus`, `PathImageProcessingCreate` | `AppInitMovie` |
| `803189e4` | `StillMpeg4Start` | 288 | Testi: `StillMpeg4Main`. Dati: `uiStillMode` | `ApsPipeOpen`, `AppSetStatisticsPatternBeforeMpeg4`, `OsThreadCreateDynamic`, `ApsPipePost` | `StillStartMode` |

## Zcam/Zmovie/Still/Mpeg4/StillMpeg4.c

10 funzioni, da `80318b04` a `80319abc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80318b04` | `StillMpeg4End` | 276 | Dati: `pulCodeBufs`, `pbyCopCodeBufs`, `hMoviePath` +1 | `GraphGetStatus`, `PoolFreeEx`, `ApsPipeClose`, `AppRestoreStatisticsPattern`, `DirectMovieGetRecorderDestroy` +2 | `StillOnModeEnd` |
| `80318c18` | `StillMpeg4SetParam` | 1308 | Testi: `Setting sMovieParam.uiFFCaptureRate to %d`. Dati: `sMovieParam`, `hGrMovie`, `uiAudioCodecTypes` +1 | `PoolFreeEx`, `AvGetRegisterOutputFormatCallbackFn`, `DirectMovieGetRecorderStabilizerResume`, `Printf_B`, `ApsPipePost` +5 | `StillOnSetImageSize`, `StillOnSetVideoRate`, `StillOnSetRecordingTime`, `StillOnSetTruncateTime`, `StillOnSetDateStampEnable` +6 |
| `80319134` | `StillMpeg4GetParam` | 820 | Dati: `sMovieParam` | — | `StillCaptureImageTuneMovie` |
| `80319468` | `StillMpeg4ImgProcessUpdate` | 148 | Dati: `hMoviePath`, `uiStillImgProcessUpdate`, `uiStillImageProcessingEnable` +1 | `StillImgProcessUpdate`, `StillImgProcessUpdateHq` | `AppImageProcessingLoadLscForAnrTable`, `StillOnSetCsprFilter`, `StillOnFlipLr`, `StillOnFlipUd`, `StillOnSetImageProcessing` +1 |
| `803194fc` | `StillMpeg4GetStabMaxWindow` | 160 | Dati: `sMovieParam` | `SensorGetCaps`, `StillMpeg4CalcStabMargins` | `AppGetParamLong` |
| `8031959c` | `StillMpeg4AddStabMargins` | 664 | Dati: `sMovieParam`, `hGrMovie` | `SensorSetActiveWindow`, `DirectMovieGetRecorderSetWindowMargin`, `SensorGetCaps`, `StillMpeg4CalcStabMargins` | `StillPreviewSetSensorWindow`, `StillMpeg4Main` |
| `80319834` | `StillMpeg4RemoveStabMargins` | 188 | Dati: `sMovieParam` | `DirectMovieGetRecorderGetWindowMargin`, `SensorSetActiveWindow` | `StillMpeg4Main` |
| `803198f0` | `StillMpeg4SetDisplayWindow` | 216 | Dati: `hGrMovie`, `sMovieParam` | `HostPostMessage`, `DirectMovieGetRecorderSetDisplayWindow` | `StillOnDisplayWindow` |
| `803199c8` | `StillMpeg4FreeSnapshotCustomPool` | 244 | Dati: `hGlobalPool` | `_tx_thread_interrupt_control`, `MovieGetCaps`, `GraphGetStatus`, `PoolAllocEx`, `MovieSetCaps` +1 | `DirectSnapshotFree`, `StillMpeg4Main` |
| `80319abc` | `StillMpeg4Main` | 3920 | Testi: `ERROR: Wrong params`, `ERROR: Failed to open capture`, `ERROR: Failed in get file name` +5. Dati: `sMovieParam`, `hGrMovie`, `ulDpofFileSizeInK` +8 | `ApsPipeReceive`, `GraphGetStatus`, `DirectMovieGetRecorderDestroy`, `StillMpeg4FreeSnapshotCustomPool`, `GraphSetStatus` +86 | via puntatore: `StillMpeg4Start` |

## Zcam/Zmovie/Movie/MovieCapId.c

3 funzioni, da `8031aa0c` a `8031aeb4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8031aa0c` | `MovieInitCaps` | 152 | Dati: `psMovieCap` | `PoolCallocEx` | `AppInitMovie` |
| `8031aaa4` | `MovieSetCaps` | 1040 | Testi: `Unknown type %x`, `MovieSet: Unknown type`, `type %x` +4. Dati: `psMovieCap`, `_libc_data` | `Printf_B`, `OsSysHaltEx`, `fprintf` | `AppSetParamLong`, `AppSetParamArray`, `BrowseOnAviSetAutoPlay`, `DirectMovAtomUpdate`, `DirectUpdateThumbnail` +41 |
| `8031aeb4` | `MovieGetCaps` | 1340 | Testi: `Unknown type %x`, `MovieGet: Unknown type`, `type %x` +4. Dati: `psMovieCap`, `_libc_data` | `Printf_B`, `OsSysHaltEx`, `fprintf`, `fwrite` | `AppGetParamLong`, `AppSetParamArray`, `AppGetParamArray`, `IMAAdpcmGetBlockAlign`, `BrowseOnEditImageSave` +87 |

## Zcam/Zmovie/Still/Writer.c

11 funzioni, da `8031b3f0` a `8031d364`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8031b3f0` | `AudioWriteDummyFrame` | 276 | Testi: `Wr: Audio chunk not written!!!` | `PoolAllocEx`, `memset`, `ApsAviWriteChunk`, `Printf_B`, `PoolFreeEx` | `MemoryWriterToFile`, `DefaultWriterMain`, `WriteAudioDummyChunks` |
| `8031b504` | `VideoCreateNewFile` | 340 | Testi: `Avi file not created!!`, `Avi header created %s`. Dati: `uiAppDcfNumberingMode` | `AppDcfCreateFile`, `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfMakePath`, `MovieGetCaps` +4 | `MemoryWriterToFile`, `ClipWriterPreCapture`, `ClipWriterMain`, `BrowseMjpegTrim` |
| `8031b658` | `VideoOpenFileAppend` | 260 | Testi: `Avi file not created!!`, `Avi opened for append %s` | `StillVideoGetParam`, `MovieGetCaps`, `ApsAviOpenFileWrite`, `Printf_B`, `ApsAviClose` +2 | `ClipWriterMain` |
| `8031b75c` | `StillVideoCloseFileAndHandle` | 176 |  | `MovieGetCaps`, `ApsAviCloseWrite`, `ApsAviClose`, `_fx_media_flush`, `HostPostMessage` | `MemoryWriterToFile`, `ClipWriterPreCapture`, `ClipWriterMain`, `BrowseMjpegTrim` |
| `8031b80c` | `MemoryWriterToFile` | 1520 | Testi: `-----start of MemoryWriterToFile`, `af_af`, `Dram write main end` +5. Dati: `bAviAudioDummy`, `txCompressedQueue` | `AppMediaGetCurrentHandle`, `MovieGetCaps`, `Printf_B`, `VideoCreateNewFile`, `_tx_event_flags_set` +15 | via puntatore: `MemoryWriterAudioToDram`, `StillWriterStart` |
| `8031bdfc` | `MemoryWriterAudioToDram` | 628 | Testi: `MemoryWriterToFile`, `alloc buffer for audio fail`, `Audio is not recording anymore...`. Dati: `bStillVideoAbort`, `bAviAudioDummy`, `bAviPause` | `MovieGetCaps`, `OsThreadCreateEx`, `_tx_event_flags_get`, `AudioQuery`, `AudioGetBuffer` +11 | via puntatore: `StillWriterStart` |
| `8031c070` | `StillDuplicateFrame` | 200 | Dati: `hGlobalPool` | `PoolAllocEx`, `memcpy` | `DefaultWriterMain` |
| `8031c138` | `DefaultWriterMain` | 2960 | Testi: `Wr: Chunk not written!!!`, `Flushed video frame num %d`, `Empty frames: %d` +4. Dati: `bStillVideoAbort`, `bAviAudioDummy`, `gulChipFreq` +1 | `MovieGetCaps`, `StillGetVideoCompressedQueueSize`, `memset`, `_tx_counter_get`, `_tx_mutex_get` +16 | `ClipWriterPreCapture`, `ClipWriterMain` |
| `8031ccc8` | `ClipWriterPreCapture` | 1140 | Dati: `txCompressedQueue` | `AppMediaGetCurrentHandle`, `MovieGetCaps`, `_tx_event_flags_set`, `HostPostMessage`, `AppSetStatusMode` +20 | via puntatore: `StillWriterStart` |
| `8031d13c` | `ClipWriterMain` | 552 | Testi: `File %s will be resumed at return to video mode`, `Failed to append to file!`, `Failed to create file!` +1 | `AppMediaGetCurrentHandle`, `MovieGetCaps`, `IsAviResumed`, `VideoCreateNewFile`, `_tx_event_flags_set` +17 | via puntatore: `StillWriterStart` |
| `8031d364` | `VideoWriterMain` | 1564 | Testi: `Wr Skip %d`, `AudioStreamWriter`, `Audio is not recording anymore...`. Dati: `bStillVideoAbort` | `PoolAllocEx`, `MovieGetCaps`, `StillGetVideoCompressedQueueSize`, `_tx_mutex_get`, `_tx_mutex_put` +18 | via puntatore: `StillWriterStart` |

## Tra Zcam/Zmovie/Still/Writer.c e Zcam/Zmovie/Still/AudioStream.c

3 funzioni, da `8031d980` a `8031dce8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8031d980` | `JpgWriterMain` | 572 | Dati: `txCompressedQueue`, `uiAppDcfNumberingMode`, `bStillVideoAbort` | `AppMediaGetCurrentHandle`, `MovieGetCaps`, `_tx_event_flags_set`, `HostPostMessage`, `AppSetStatusMode` +9 | via puntatore: `StillWriterStart` |
| `8031dbbc` | `StillWriterStart` | 300 | Testi: `VideoStreamWriter` | `MovieGetCaps`, `OsThreadCreateEx`, `AppMediaGetCurrentHandle`, `AppDcfGetRootName`, `_fx_directory_create` +2 | `StillVideoStart` |
| `8031dce8` | `StillWriterEnd` | 144 |  | `MovieGetCaps`, `OsThreadSleepMS`, `AppGetUsbPhy`, `UsbDeviceCancelTransfer` | `StillEncoderMain` |

## Zcam/Zmovie/Still/AudioStream.c

1 funzioni, da `8031dd78` a `8031dd78`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8031dd78` | `StillPackAudioChunk` | 672 | Testi: `Unsupported File Codec in use for Audio Chunk Pa…`, `[PAK]bStillVideoAbort == TRUE`. Dati: `bStillVideoAbort` | `MovieGetCaps`, `AudioQuery`, `_tx_event_flags_set`, `OsSysHaltEx`, `AudioPreparePackedBuffers` +9 | via puntatore: `StillAudioStart` |

## Tra Zcam/Zmovie/Still/AudioStream.c e Zcam/Zmovie/Services/ApsEditMovie.c

2 funzioni, da `8031e018` a `8031e1dc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8031e018` | `StillAudioMain` | 452 | Dati: `gulChipFreq`, `bStillVideoAbort` | `MovieGetCaps`, `_tx_counter_get`, `AudioRecord`, `_tx_event_flags_set`, `AudioQuery` +2 | via puntatore: `StillAudioStart` |
| `8031e1dc` | `StillAudioStart` | 212 | Testi: `StreamAudio`, `PackAudio` | `MovieGetCaps`, `OsThreadCreateEx`, `AudioQuery` | `StillVideoStart` |

## Zcam/Zmovie/Services/ApsEditMovie.c

32 funzioni, da `8031e2b0` a `80320b10`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8031e2b0` | `ApsEditMovieUpdateFileSize` | 272 |  | `PoolAllocEx`, `AppMediaGetCurrentHandle`, `_fx_file_open`, `PoolFreeEx`, `_fx_file_truncate_release` +1 | `ApsEditMovieDelFrameOnExistMovie`, `ApsEditMovieUpdateChapterList` |
| `8031e3c0` | `ApsEditMoviePrepareChapterList` | 56 |  | — | `ApsEditMovieReadTextStream` |
| `8031e3f8` | `ApsEditMovieReadTextStream` | 360 | Chiama tramite puntatore | `PoolCallocEx`, `AvGetReadTextStreamFn`, `PoolFreeEx`, `ApsEditMoviePrepareChapterList` | `ApsEditMovieReadChapterList`, `ApsEditMovieGetChapterListForMerge` |
| `8031e560` | `ApsEditMovieFindTextStream` | 64 |  | — | `ApsEditMovieReadChapterList`, `ApsEditMovieAddTextStream` |
| `8031e5a0` | `ApsEditMovieReadChapterList` | 200 | Chiama tramite puntatore | `ApsEditMovieFindTextStream`, `AvGetGetStreamFramesNumberFn`, `ApsEditMovieReadTextStream` | `ApsEditMovieRetreaveChapterList` |
| `8031e668` | `ApsEditMovieAddTextSample` | 152 |  | `AppMediaGetCurrentHandle`, `ApsAviWriteChunk` | `ApsEditMovieWriteChapterList`, `ApsEditMovieMergeChapterList` |
| `8031e700` | `ApsEditMovieWriteChapterList` | 172 |  | `ApsEditMovieAddTextSample` | `ApsEditMovieMergeChapterList` |
| `8031e7ac` | `ApsEditMovieMergeChapterList` | 668 | Testi: `CL: Delete non-existing sample: %d` | `ApsEditMovieAddTextSample`, `Printf_B`, `ApsEditMovieWriteChapterList`, `OsSysHaltEx` | `ApsEditMovieAddChapterList` |
| `8031ea48` | `ApsEditMovieGetChapterListForMerge` | 420 | Testi: `Couldn't open MOV file !` | `AvGetVideoToTextFn`, `AvGetGetStreamFramesNumberFn`, `PoolCallocEx`, `AvGetUrlFCloseFn`, `AvGetUrlFOpenFn` +3 | `ApsEditMovieAddChapterList` |
| `8031ebec` | `ApsEditMovieAddChapterList` | 408 |  | `PoolFreeEx`, `PoolCallocEx`, `ApsEditMovieMergeChapterList`, `ApsEditMovieGetChapterListForMerge` | `ApsEditMovieUpdateChapterList` |
| `8031ed84` | `ApsEditMovieAddTextStream` | 212 | Chiama tramite puntatore | `ApsEditMovieFindTextStream`, `PoolCallocEx`, `AvGetAddStreamFn`, `PoolFreeEx` | `ApsEditMovieUpdateChapterList` |
| `8031ee58` | `ApsEditMovieGetDcfPath` | 180 |  | `AppGetCurrentObject`, `AppDcfGetObjectInfo`, `AppMediaGetCurrentIdFunc`, `ApsDcfGetFilePath` | `ApsEditMovieDelLastFrame`, `ApsEditMovieUpdateChapterList` |
| `8031ef0c` | `FragmenterProc` | 304 | Testi: `No more space on device (%d %d)`, `IO error (%d %d)`, `Reached to max filesize (%d %d)`. Dati: `txFragmenterEvents` | `DirectMovieGetGraphDefaultProc`, `_tx_event_flags_set`, `HostPostMessage`, `AppSetStatusEvent`, `Printf_B` | via puntatore: `ApsEditMovieCmdFragment` |
| `8031f03c` | `ApsCloseAVIFileAndHandle` | 176 |  | `ApsAviCloseWrite`, `ApsAviClose`, `HostPostMessage`, `_fx_media_flush` | `ApsEditMovieWriteFrame`, `ApsEditMovieUpdateChapterList` |
| `8031f0ec` | `ApsEditMovieWriteFrame` | 160 |  | `ApsAviWriteChunk`, `ApsCloseAVIFileAndHandle` | `ApsEditMovieAddFrameOnExistMovie`, `ApsEditMovieAddFrameOnCreateMovie` |
| `8031f18c` | `ApsOpenMovieOnModify` | 412 | Chiama tramite puntatore | `AppMediaGetCurrentHandle`, `ApsAviOpenFileRead`, `PoolCallocEx`, `AvGetGuessFormatFn`, `AvGetParseTrailerInfoFn` +3 | `ApsEditMovieAddFrameOnExistMovie`, `ApsEditMovieDelFrameOnExistMovie`, `ApsEditMovieUpdateChapterList` |
| `8031f328` | `ApsEditMovieAddFrameOnExistMovie` | 780 | Dati: `guwMjpegFormat` | `AppMediaGetCurrentHandle`, `PoolFreeEx`, `ApsEditMovieWriteFrame`, `AppMediaGetCurrentIdFunc`, `AppGetCurrentObject` +5 | `ApsEditMovieAddFrame` |
| `8031f634` | `ApsEditMovieAddFrameOnCreateMovie` | 768 | Testi: `ERROR: MJPEG AVI creation requires thumbnail!!`. Dati: `uiAppDcfNumberingMode`, `guwMjpegFormat`, `hManualMjpegAudio` +1 | `AppMediaGetCurrentHandle`, `AppDcfCreateFile`, `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfMakePath` +9 | `ApsEditMovieAddFrame` |
| `8031f934` | `ApsEditMovieGetFrameData` | 732 | Testi: `Error in opening source file!`, `Decoder Error`, `Input frame is over total frames`. Dati: `guwMjpegFormat`, `hGlobalPool` | `AppMediaGetCurrentHandle`, `AppMediaGetCurrentIdFunc`, `AppGetCurrentObject`, `AppDcfGetFilePath`, `ApsAviResetChunkId` +9 | `ApsEditMovieGetFrameYuvData` |
| `8031fc10` | `ApsEditMovieDelFrameOnExistMovie` | 276 | Chiama tramite puntatore | `AppMediaGetCurrentHandle`, `ApsOpenMovieOnModify`, `ApsAviIsAudioExists`, `ApsAviClose`, `ApsAviGetCaps` +3 | `ApsEditMovieDelLastFrame` |
| `8031fd24` | `ApsEditMovieFragmenterEnded` | 52 |  | `AppSetStatusEvent`, `HostPostMessage` | `ApsEditMovieFragmenterMain`, `ApsEditMovieCmdFragment` |
| `8031fd58` | `ApsEditMovieFragmenterMain` | 104 | Dati: `txFragmenterEvents`, `hFragmenterGraph` | `_tx_event_flags_get`, `DirectMovieGetFragmenterStop`, `DirectMovieGetFragmenterDestroy`, `ApsEditMovieFragmenterEnded` | via puntatore: `ApsEditMovieCmdFragment` |
| `8031fdc0` | `ApsEditMovieCmdFragment` | 680 | Testi: `FragmenterEvents`, `ApsEditMovieFragmenterMain`. Dati: `uiAppDcfNumberingMode`, `hFragmenterGraph`, `ulDpofFileSizeInK` +3 | `AppMediaGetCurrentIdFunc`, `AppGetCurrentObject`, `AppDcfGetFilePath`, `strrchr`, `AppDcfCreateFile` +16 | `ApsEditMovie` |
| `80320068` | `ApsEditMovieCreateThm` | 976 | Testi: `Can't allocate buffer!`. Dati: `uiBrowseImageFormat` | `AppGetCurrentObject`, `AppDcfGetObjectInfo`, `ApsLoadObject`, `EditImageScale`, `PoolAllocEx` +5 | `ApsEditMovie` |
| `80320438` | `ApsEditMovieAddFrame` | 312 | Dati: `guwMjpegFormat`, `hAviForAdd.0`, `szPathForAdd.1` | `ApsEditMovieAddFrameOnExistMovie`, `HostPostMessage`, `ApsEditMovieAddFrameOnCreateMovie`, `AppGetCurrentObject`, `AppDcfGetObjectInfo` | `ApsEditMovie` |
| `80320570` | `ApsEditMovieGetFrameYuvData` | 148 |  | `AppGetCurrentObject`, `AppDcfGetObjectInfo`, `HostPostMessage`, `ApsEditMovieGetFrameData` | `ApsEditMovie` |
| `80320604` | `ApsEditMovieDelLastFrame` | 92 |  | `ApsEditMovieGetDcfPath`, `ApsEditMovieDelFrameOnExistMovie` | `ApsEditMovie` |
| `80320660` | `ApsEditMovieUpdateChapterList` | 304 |  | `ApsEditMovieGetDcfPath`, `ApsOpenMovieOnModify`, `ApsEditMovieAddTextStream`, `ApsEditMovieAddChapterList`, `PoolFreeEx` +3 | `ApsEditMovie` |
| `80320790` | `ApsEditMovieRetreaveChapterList` | 184 |  | `BrowseGetMovieHandle`, `ApsEditMovieReadChapterList` | `ApsEditMovie` |
| `80320848` | `ApsEditMovieConfigAviAudio` | 40 | Breve; unica chiamata a `AudioHandleCreate`. Dati: `hManualMjpegAudio` | `AudioHandleCreate` | `ApsEditMovie` |
| `80320870` | `ApsEditMovieConvertMovieFrame` | 672 | Testi: `Could not open codec`, `Could not retrieve codec` | `memset`, `ApsAvLoadMepCodeBuf`, `AvGetMepSetCodeBufFn`, `AvGetCodecFindDecoderFn`, `AvGetCodecOpenFn` +5 | `ApsEditMovie` |
| `80320b10` | `ApsEditMovie` | 548 | Testi: `GetDcfInfo - done`, `Unsupported format of Movie File!`, `Mjpeg Trim` +2. Dati: `hFragmenterGraph` | `AppGetCurrentObject`, `AppDcfGetObjectInfo`, `Printf_B`, `PoolAllocEx`, `OsThreadCreateEx` +12 | `I43_EditMovie` |

## Tra Zcam/Zmovie/Services/ApsEditMovie.c e Zcam/Zmovie/Browse/Scaler.c

5 funzioni, da `80320d34` a `80321630`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80320d34` | `StillRawVideo` | 1208 | Dati: `hGlobalPool`, `uiAppDcfNumberingMode` | `SensorGetCaps`, `PoolAllocEx`, `HostPostMessage`, `AppSetStatusMode`, `SensorQueueSet` +16 | via puntatore: `StillRawVideoStart` |
| `803211ec` | `StillRawVideoStart` | 76 | Testi: `StreamRaw` | `OsThreadCreateEx` | `StillVideoStart` |
| `80321238` | `BrowseScaleGetDisplayWindow` | 504 | Dati: `uwDisplayHSizeToScaleThresh`, `uwDisplayScaleFactor`, `uwDisplayVSizeToScaleThresh` | `MovieGetCaps`, `DisplayGetCaps` | `BrowseScaleStart`, `BrowseScalerMain`, `BrowseScaleDisplayUpdate` |
| `80321430` | `BrowseMovieSetDisplayWindow` | 512 | Dati: `uiCurrTvStd` | `MovieGetCaps`, `DisplayGetHandle`, `DisplayGetCaps`, `DlcdGetHandle` | `BrowseOnDisplayWindow` |
| `80321630` | `BrowseScaleStart` | 936 | Dati: `ulDisplayFlipConf` | `DisplayGetCaps`, `MovieGetCaps`, `AppDisplayGetCurrentType`, `BrowseScaleGetDisplayWindow`, `LayerGetHandle` +10 | `BrowseScalerMain` |

## Zcam/Zmovie/Browse/Scaler.c

3 funzioni, da `803219d8` a `80322160`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `803219d8` | `BrowseScaleDisplayClose` | 176 | Dati: `bBrowseDisplayBufferKeep` | `LayerGetHandle`, `LayerModeEnd`, `LayerWaitEvent`, `LayerQueueContinue`, `LayerQueueDisable` +5 | `BrowseScalerMain` |
| `80321a88` | `BrowseScalerMain` | 1752 | Dati: `hGlobalPool`, `bBrowseAbort`, `bAviAudioEnabled` +2 | `MovieGetCaps`, `_tx_event_flags_get`, `BrowseScaleStart`, `PoolAllocEx`, `_tx_queue_send` +30 | via puntatore: `BrowseMovieStart` |
| `80322160` | `BrowseScaleDisplayUpdate` | 828 | Dati: `ulDisplayFlipConf` | `LayerGetHandle`, `DisplayGetCaps`, `MovieGetCaps`, `AppDisplayGetCurrentType`, `BrowseScaleGetDisplayWindow` +15 | `AppSelectDisplayEx` |

## Tra Zcam/Zmovie/Browse/Scaler.c e Zcam/Zmovie/Commands/AppMovie.c

1 funzioni, da `8032249c` a `8032249c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8032249c` | `AppInitMovie` | 52 |  | `MovieInitCaps`, `BrowseMovieInit`, `StillVideoInit`, `BrowseMpeg4Init`, `StillMpeg4Init` | in tabella: `sSectionInit` |

## Zcam/Zmovie/Commands/AppMovie.c

1 funzioni, da `803224d0` a `803224d0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `803224d0` | `AppConfigMovie` | 1644 | Testi: `Snapshot Type not supported` | `ApsPipeSend`, `OsSysHaltEx` | `I43_RegisterHceCallback`, `MonitorConfigMovie`, `I43_ConfigMovie`, `OnConfigMovie` |

## Tra Zcam/Zmovie/Commands/AppMovie.c e Zcam/Zmovie/Still/Stream.c

6 funzioni, da `80322b3c` a `80323134`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80322b3c` | `AppCaptureClipCmd` | 212 | Chiama tramite puntatore | `ApsPipeSend`, `ServerGetActive`, `ApsPipePost` | `I43_CaptureClipCmd` |
| `80322c10` | `StillImageProcessCheckUpdateFlag` | 212 | Dati: `ulTable_StillFilter2ImgProcessUpdate`, `pvImageProcessing`, `ulTable_StillFilter2HqImgProcessUpdate` +1 | — | `StillStreamMain` |
| `80322ce4` | `StillStreamLDCPrevToCaptureRatio` | 296 |  | `SensorGetCaps` | `StillStreamLDCPrevToCapture` |
| `80322e0c` | `StillStreamLDCPrevToCapture` | 248 |  | `StillStreamLDCPrevToCaptureRatio` | `StillStreamSetSensorWindow`, `StillStreamMain` |
| `80322f04` | `StillStreamSetSensorWindow` | 560 | Testi: `%s`, `No valid LDC preview filter found`. Dati: `uiAppImageProcessingEnable` | `memset`, `SensorSetActiveWindowEx`, `MovieGetCaps`, `StillOnGetImageProcessing`, `StillStreamLDCPrevToCapture` +2 | `StillStreamSetCurrentWindow` |
| `80323134` | `StillStreamSetCurrentWindow` | 196 |  | `SensorGetCaps`, `StillStreamSetSensorWindow` | `StillStreamMain` |

## Zcam/Zmovie/Still/Stream.c

1 funzioni, da `803231f8` a `803231f8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `803231f8` | `StillStreamMain` | 6040 | Testi: `ocus`, `af_focus`. Dati: `uiAppImageProcessingEnable`, `uiStillImageProcessingEnable`, `uiIpuHqImageProcessingEnable` +13 | `SensorGetCaps`, `MovieGetCaps`, `memset`, `StillVideoGetParam`, `ApsVideoStabIsEnable` +57 | via puntatore: `StillStreamStart` |

## Tra Zcam/Zmovie/Still/Stream.c e Zcam/Zmovie/Commands/AppPcVideo.c

1 funzioni, da `80324990` a `80324990`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80324990` | `StillStreamStart` | 72 | Testi: `Stream` | `OsThreadCreateEx` | `StillVideoStart` |

## Zcam/Zmovie/Commands/AppPcVideo.c

1 funzioni, da `803249d8` a `803249d8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `803249d8` | `AppPcVideoGetCapImgSize` | 424 | Testi: `A:\VidSize.BIN`, `AppPcVideoGetNoStreamSizes - %d` | `AppResourceRead`, `Printf_B`, `PoolAllocEx`, `PoolFreeEx` | `OnGetCaptureImageSize` |

## Tra Zcam/Zmovie/Commands/AppPcVideo.c e Zcam/Zmovie/Still/Encoder.c

5 funzioni, da `80324b80` a `80324d20`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80324b80` | `AppPcVideoSetStreamConfig` | 104 | Testi: `A:\VidSize.BIN` | `AppResourceRead`, `AppSetSensorWindow`, `AppSetImageSize` | `OnSetPcVideoStreamCfg` |
| `80324be8` | `StillEncoderScaleToThumbnail` | 232 |  | `PathCreate`, `PathSubmit`, `PathGo`, `PathWait`, `PathDestroy` | `DirectUpdateThumbnail`, `StillEncoderMain` |
| `80324cd0` | `StillEncoderIfNeedSkipFrame` | 68 |  | `IsDramVideoMode` | `StillEncoderMain` |
| `80324d14` | `StillVideoSetRecordingState` | 12 | Imposta `byStillVideoRecordingState` | — | `StillVideoFrameCounterHandler`, `StillEncoderMain` |
| `80324d20` | `StillEncoderStart` | 72 | Testi: `StreamEncoder` | `OsThreadCreateEx` | `StillVideoStart` |

## Zcam/Zmovie/Still/Encoder.c

4 funzioni, da `80324d68` a `80324f1c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80324d68` | `StillVideoFramesExpired` | 264 | Testi: `Could not send last video frame to writer`. Dati: `txCompressedQueue` | `MovieGetCaps`, `_tx_queue_send`, `_tx_mutex_get`, `MovieSetCaps`, `_tx_mutex_put` +3 | `StillVideoFrameCounterHandler`, `StillEncoderMain` |
| `80324e70` | `StillVideoGetRecordingState` | 12 | Restituisce `byStillVideoRecordingState` | — | `StillVideoFrameCounterHandler` |
| `80324e7c` | `StillVideoFrameCounterHandler` | 160 |  | `MovieGetCaps`, `MovieSetCaps`, `StillVideoGetRecordingState`, `StillVideoFramesExpired`, `StillVideoSetRecordingState` +1 | `StillEncoderMain` |
| `80324f1c` | `StillEncoderMain` | 5216 | Testi: `Skipped %d frames from sensor`, `Filled in for %d frames`, `CMP Reset: ACV=%d, TRCV=%d, TCV=%d, TACV=%d, TTR…` +4. Dati: `bStillVideoAbort`, `txEmptyFramesQueue`, `uiStillMode` +6 | `LayerGetHandle`, `MovieGetCaps`, `ApsCmpAllocDqt`, `StillGetVideoCompressedQueueSize`, `StillVideoSetRecordingState` +54 | via puntatore: `StillEncoderStart` |

## Zcam/Zmovie/Still/Ldc.c

8 funzioni, da `8032637c` a `8032688c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8032637c` | `ApsAvRegister` | 344 | Dati: `pfApsAvAudioPlay` | `AvGetCodecInitFn`, `AvGetYuvImageFormatFn`, `AvGetRegisterImageFormatFn`, `HceRegisterSupportedCodecs`, `AvGetCodecRegisterFn` +13 | `HceRegisterAvCodec` |
| `803264d4` | `ApsAvRegisterDrmFileFuncs` | 168 | Chiama tramite puntatore | `AvGetDrmFileFunctionsSetFn` | `HceRegisterAvCodec` |
| `8032657c` | `ApsAvCodecRegisterVideo72` | 224 | Chiama tramite puntatore | `GetAvGetMpeg4zEncoderFn`, `AvGetCodecRegisterFn`, `GetAvGetMpeg4zDecoderFn`, `GetAvGetMp2EncoderFn`, `GetAvGetMp2DecoderFn` +2 | `HceRegisterSupportedCodecs` |
| `8032665c` | `ApsAvCodecRegisterAudio72` | 352 | Chiama tramite puntatore | `GetAvGetAdpcmMsEncoderFn`, `AvGetCodecRegisterFn`, `GetAvGetAdpcmMsDecoderFn`, `GetAvGetAdpcmImaWavEncoderFn`, `GetAvGetAdpcmImaWavDecoderFn` +6 | `HceRegisterSupportedCodecs` |
| `803267bc` | `ApsAvCodecRegisterVideo82` | 160 | Chiama tramite puntatore | `GetAvGetPcmH264zEncoderFn`, `AvGetCodecRegisterFn`, `GetAvGetH264zDecoderFn`, `GetAvGetMpeg1zEncoderFn`, `GetAvGetMpeg1zDecoderFn` | `HceRegisterSupportedCodecs` |
| `8032685c` | `ApsMpegImgProcessHqNrMode` | 12 | Breve; unica chiamata a `StillImgProcessHqNrMode` | `StillImgProcessHqNrMode` | `DirectMovieApiRecorderRun`, `RecorderProc` |
| `80326868` | `ApsMpegImgProcessHqEnable` | 36 | Breve; unica chiamata a `StillGetImgProcessHqEnable` | `StillGetImgProcessHqEnable` | `DirectMovieApiRecorderRun` |
| `8032688c` | `StillLDCMain` | 892 | Dati: `txProcessedFramesQueue`, `txLdcFramesQueue` | `memset`, `_tx_queue_receive`, `PathDestroy`, `PathCreate`, `PathSetLdcDistortionFunction` +11 | via puntatore: `StillLDCStart` |

## Tra Zcam/Zmovie/Still/Ldc.c e Zcam/Zmovie/Still/Multiplexer.c

1 funzioni, da `80326c08` a `80326c08`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80326c08` | `StillLDCStart` | 72 | Testi: `StreamLDC` | `OsThreadCreateEx` | `StillVideoStart` |

## Zcam/Zmovie/Still/Multiplexer.c

4 funzioni, da `80326c50` a `803270e8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80326c50` | `WriteVideoChunks` | 568 | Dati: `txCompressedQueue`, `sDummyVideoFrame`, `bAviPause` +1 | `MovieGetCaps`, `memset`, `_tx_queue_receive`, `ApsAviWriteChunk`, `PoolFreeEx` | `StillVideoMultiplexerMain` |
| `80326e88` | `WriteAudioChunks` | 460 | Dati: `bAviAudioDummy`, `bAviPause`, `ulDummyAudioSize` | `MovieGetCaps`, `AudioQuery`, `AudioGetBuffer`, `ApsAviWriteChunk`, `AudioSetBuffer` +1 | `StillVideoMultiplexerMain` |
| `80327054` | `WriteAudioDummyChunks` | 148 | Dati: `ulDummyAudioSize` | `MovieGetCaps`, `AudioWriteDummyFrame` | — |
| `803270e8` | `StillVideoMultiplexerMain` | 512 | Dati: `ulDummyAudioSize`, `bStillVideoAbort`, `sDummyVideoFrame` | `MovieGetCaps`, `WriteVideoChunks`, `WriteAudioChunks`, `PoolFreeEx`, `_tx_event_flags_get` | `ClipWriterPreCapture`, `ClipWriterMain` |

## Tra Zcam/Zmovie/Still/Multiplexer.c e Zcam/Zmovie/Browse/Decoder.c

3 funzioni, da `803272e8` a `8032731c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `803272e8` | `ApsAvRegisterMovFormat` | 8 | Breve; unica chiamata a `ApsAviSetMjpegType` | `ApsAviSetMjpegType` | — |
| `803272f0` | `ApsAvSetMovAtom` | 44 | Chiama tramite puntatore | `AvGetSetCustomTagInfoFn` | `DirectMovAtomUpdate` |
| `8032731c` | `ApsAvGetMovAtom` | 48 | Chiama tramite puntatore | `AvGetGetCustomTagInfoFn` | `ApsAviSetAtomContent` |

## Zcam/Zmovie/Browse/Decoder.c

1 funzioni, da `8032734c` a `8032734c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8032734c` | `BrowseDecoderMain` | 2456 | Testi: `BM: Decoding error %d %d %d`, `BM: Aborting... (0x%X)`. Dati: `bBrowseAbort` | `MovieGetCaps`, `_tx_event_flags_get`, `_tx_queue_receive`, `PoolFreeEx`, `_tx_queue_send` +11 | via puntatore: `BrowseMovieStart` |

## Tra Zcam/Zmovie/Browse/Decoder.c e Zcam/Zmovie/Browse/Reader.c

2 funzioni, da `80327ce4` a `80327da8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80327ce4` | `BrowseReaderNearestVideoChunk` | 196 |  | `MovieGetCaps`, `ApsAviGetCaps`, `ApsAviIsChunkVideo` | `BrowseReaderNextChunk` |
| `80327da8` | `BrowseReaderNextChunk` | 540 | Dati: `guwMjpegFormat`, `bAviAudioEnabled` | `MovieGetCaps`, `MovieSetCaps`, `ApsAviIsAudioExists`, `ApsAviIsVideoExists`, `ApsAviGetCaps` +1 | `BrowseReaderMain` |

## Zcam/Zmovie/Browse/Reader.c

4 funzioni, da `80327fc4` a `80328328`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80327fc4` | `BrowseReaderAudioFlush` | 128 |  | `MovieGetCaps`, `_tx_thread_interrupt_control`, `PoolFreeEx`, `AudioGetBuffer` | `BrowseReaderAudioStop`, `BrowseReaderMain`, `BrowseMovieSetState` |
| `80328044` | `BrowseReaderGetSyncAudio` | 600 | Dati: `hGlobalPool` | `MovieGetCaps`, `ApsAviGetCaps`, `ApsAviIsAudioExists`, `ApsAviIsChunkAudio`, `ApsAviReadChunk` +3 | `BrowseReaderMain` |
| `8032829c` | `BrowseReaderAudioStop` | 140 |  | `MovieGetCaps`, `AudioQuery`, `AudioStop`, `BrowseReaderAudioFlush`, `AudioWait` | `BrowseReaderMain`, `BrowseMovieSetState` |
| `80328328` | `BrowseReaderMain` | 2668 | Testi: `BM: Error Opening file %s!`, `Exiting the reader process`, `IMA Playback Not Aligned.` +1. Dati: `gbAccessByName`, `szAccessFileName`, `bBrowseAbort` +3 | `MovieGetCaps`, `BrowseMovieGetJpegQueueSize`, `MovieSetCaps`, `AppSetStatusMode`, `HostPostMessage` +31 | via puntatore: `BrowseMovieStart` |

## Zcam/Zmovie/Services/ApsSnapshot.c

4 funzioni, da `80328d94` a `80329780`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80328d94` | `ApsSnapshotImageThumbCreate` | 812 |  | `PoolAllocEx`, `ApsCleanYuvBuffer`, `memset`, `PathCreate`, `PathSetImageProcConf` +3 | `ApsSnapshotImageCompress` |
| `803290c0` | `ApsSnapshotCaptureGetFileSize` | 72 |  | `ApsCmpGetCodeSizeByCr` | `ApsSnapshotImageCompress` |
| `80329108` | `ApsSnapshotImageCompress` | 1656 | Testi: `SnapshotImageSave - Failed to create thumbnail -…`, `SnapshotImageSave - Failed to create QVGA thumbn…`, `SnapshotImageSave - Failed to create Screennail …`. Dati: `uwJpegCutThreshold`, `byBigThumbCreate`, `byScreennailCreate` +9 | `PoolAllocEx`, `memset`, `ApsCmpGetScaleFactor`, `ApsCmpGetCodeSizeByCr`, `ApsSnapshotImageThumbCreate` +6 | `Filter` |
| `80329780` | `ApsSnapshotSnapshotSave` | 492 | Testi: `SnapshotImageSave - Successfully stored the file…`, `SnapshotImageSave - Failed to store the file - 0…`. Dati: `ulAppMakerNoteSize`, `uiAppDcfNumberingMode` | `AppTiffGetDbHandle`, `AppMediaGetCurrentIdFunc`, `AppGetCurrentObject`, `AppDcfGetFilePath`, `AppMediaGetCurrentHandle` +11 | `Filter` |

## Tra Zcam/Zmovie/Services/ApsSnapshot.c e Zcam/Zmovie/Browse/Movie.c

1 funzioni, da `8032996c` a `8032996c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8032996c` | `BrowseMovieGetJpegQueueSize` | 56 |  | `MovieGetCaps` | `BrowseReaderMain`, `BrowseMovieStart` |
