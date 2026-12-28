# Video: funzioni, parte 4 di 6

[Inizio](../README.md) · [Video](README.md) · [precedente](funzioni-03.md) · [successiva](funzioni-05.md)

## Os/Avf/AvfLibApiDef.c

58 funzioni, da `802764f8` a `80278508`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802764f8` | `AvGetPictureFillFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetPictureFillFn`, `function not initialized %d`. Dati: `g_pfnAvpicture_fill`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `80276588` | `AvGetCodecAvNewStreamFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetCodecAvNewStreamFn`, `function not initialized %d`. Dati: `g_pfnAv_new_stream`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `80276618` | `AvGetAviEncInitFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetAviEncInitFn`, `function not initialized %d`. Dati: `g_pfnAvienc_init`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvRegister` |
| `802766a8` | `AvGetAviDecInitFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetAviDecInitFn`, `function not initialized %d`. Dati: `g_pfnAvidec_init`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvRegister` |
| `80276738` | `AvGetMovEncInitFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetMovEncInitFn`, `function not initialized %d`. Dati: `g_pfnMovenc_init`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvRegister` |
| `802767c8` | `AvGetMovDecInitFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetMovDecInitFn`, `function not initialized %d`. Dati: `g_pfnMovdec_init`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvRegister` |
| `80276858` | `AvGetMpegPsInitFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetMpegPsInitFn`, `function not initialized %d`. Dati: `g_pfnMpegps_init`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvRegister` |
| `802768e8` | `AvGetMpegTInitFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetMpegTInitFn`, `function not initialized %d`. Dati: `g_pfnMpegts_init`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvRegister` |
| `80276978` | `AvGetRawInitFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetRawInitFn`, `function not initialized %d`. Dati: `g_pfnRaw_init`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvRegister` |
| `80276a08` | `AvGetAsfInitFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetAsfInitFn`, `function not initialized %d`. Dati: `g_pfnAsf_init`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvRegister` |
| `80276a98` | `AvGetRmInitFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetRmInitFn`, `function not initialized %d`. Dati: `g_pfnRm_init`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `80276b28` | `AvGetWavInitFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetWavInitFn`, `function not initialized %d`. Dati: `g_pfnWav_init`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvRegister` |
| `80276bb8` | `AvGetAuInitFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetAuInitFn`, `function not initialized %d`. Dati: `g_pfnAu_init`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `80276c48` | `AvGetJpegInitFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetJpegInitFn`, `function not initialized %d`. Dati: `g_pfnJpeg_init`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `80276cd8` | `AvGetExifInitFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetExifInitFn`, `function not initialized %d`. Dati: `g_pfnExif_init`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvRegister` |
| `80276d68` | `AvGetImgInitFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetImgInitFn`, `function not initialized %d`. Dati: `g_pfnImg_init`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvRegister` |
| `80276df8` | `AvGetRegisterImageFormatFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetRegisterImageFormatFn`, `function not initialized %d`. Dati: `g_pfnAv_register_image_format`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvRegister` |
| `80276e88` | `AvGetRegisterProtocolFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetRegisterProtocolFn`, `function not initialized %d`. Dati: `g_pfnRegister_protocol`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvRegister`, `StillCaptureImageTuneMovie` |
| `80276f18` | `AvGetOpenInputFileFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetOpenInputFileFn`, `function not initialized %d`. Dati: `g_pfnAv_open_input_file`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `IfSetInputFile`, `ApsDcfGetAvInfo`, `ApsAvGetFirstFrame`, `ApsAviOpenFileRead` |
| `80276fa8` | `AvGetCloseInputFileFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetCloseInputFileFn`, `function not initialized %d`. Dati: `g_pfnAv_close_input_file`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `IfCloseInputFile`, `ApsDcfGetAvInfo`, `ApsAvGetFirstFrame`, `ApsAviClose` |
| `80277038` | `AvGetFindInputFormatFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetFindInputFormatFn`, `function not initialized %d`. Dati: `g_pfnAv_find_input_format`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `802770c8` | `AvGetReadPacketFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetReadPacketFn`, `function not initialized %d`. Dati: `g_pfnAv_read_packet`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `Filter`, `ApsAvGetFirstFrame`, `ApsAviReadChunk`, `ApsAviReadChunkByIndex` |
| `80277158` | `AvGetFreePacketFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetFreePacketFn`, `function not initialized %d`. Dati: `g_pfnAv_free_packet`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `Filter`, `ApsAvGetFirstFrame` |
| `802771e8` | `AvGetSetParametersFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetSetParametersFn`, `function not initialized %d`. Dati: `g_pfnAv_set_parameters`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `IfOpenFile`, `ApsAviSetAtomContent`, `ApsAviOpenFileWrite` |
| `80277278` | `AvGetGetParametersFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetGetParametersFn`, `function not initialized %d`. Dati: `g_pfnAv_get_parameters`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `Filter` |
| `80277308` | `AvGetSetStreamContentInfoFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetSetStreamContentInfoFn`, `function not initialized %d`. Dati: `g_pfnAv_set_stream_content_info`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `AppSetParamArray` |
| `80277398` | `AvGetWriteHeaderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetWriteHeaderFn`, `function not initialized %d`. Dati: `g_pfnAv_write_header`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `IfOpenFile`, `ApsAviOpenFileWrite` |
| `80277428` | `AvGetWriteTrailerFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetWriteTrailerFn`, `function not initialized %d`. Dati: `g_pfnAv_write_trailer`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `IfCloseFile`, `ApsAviCloseMov`, `ApsAviCloseWrite` |
| `802774b8` | `AvGetWriteFrameFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetWriteFrameFn`, `function not initialized %d`. Dati: `g_pfnAv_write_frame`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `Filter`, `ApsAviWriteChunk` |
| `80277548` | `AvGetGuessFormatFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetGuessFormatFn`, `function not initialized %d`. Dati: `g_pfnGuess_format`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `IfSetOutputFormat`, `ApsAviOpenFileWrite`, `ApsOpenMovieOnModify` |
| `802775d8` | `AvGetDumpFormatFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetDumpFormatFn`, `function not initialized %d`. Dati: `g_pfnDump_format`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `80277668` | `AvGetUrlFOpenFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetUrlFOpenFn`, `function not initialized %d`. Dati: `g_pfnUrl_fopen`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `IfOpenFile`, `IfCloseFile`, `IfOpenFileOnResume`, `ApsAviCloseMov`, `ApsAviOpenFileOnResume` +3 |
| `802776f8` | `AvGetUrlFCloseFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetUrlFCloseFn`, `function not initialized %d`. Dati: `g_pfnUrl_fclose`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `IfOpenFile`, `IfCloseFile`, `IfCloseFileOnPause`, `ApsAviCloseMov`, `ApsAviCloseFileOnPause` +2 |
| `80277788` | `AvGetUrlFSeekFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetUrlFSeekFn`, `function not initialized %d`. Dati: `g_pfnUrl_fseek`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAviGetLastStreamChunkPos`, `ApsAviSetLastStreamChunkPos` |
| `80277818` | `AvGetUrlFSeekEndFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetUrlFSeekEndFn`, `function not initialized %d`. Dati: `g_pfnUrl_fseek_end`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `IfOpenFileOnResume` |
| `802778a8` | `AvGetReadSeekFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetReadSeekFn`, `function not initialized %d`. Dati: `g_pfnAv_read_seek`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ReaderPerformSeek`, `ApsAvGetFirstFrame`, `ApsAviReadChunk` |
| `80277938` | `AvGetReadSeekIdxFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetReadSeekIdxFn`, `function not initialized %d`. Dati: `g_pfnAv_read_seek_idx`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ReaderPerformSeek`, `ApsAviReadChunk`, `ApsAviReadChunkByIndex` |
| `802779c8` | `AvGetMediaSetFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetMediaSetFn`, `function not initialized %d`. Dati: `g_pfnAv_media_set`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `AppSetParamLong`, `AppMediaSetCurrentId`, `AppIsVideoFilePlaybackEnabled`, `AppGetImageAttributes`, `BrowseMpeg4Main` |
| `80277a58` | `AvGetMediaGetFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetMediaGetFn`, `function not initialized %d`. Dati: `g_pfnAv_media_get`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `Filter`, `StillMpeg4Main`, `ApsEditMovieCmdFragment` |
| `80277ae8` | `AvGetDrmFileFunctionsSetFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetDrmFileFunctionsSetFn`, `function not initialized %d`. Dati: `g_pfnAv_drm_file_functions_set`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvRegisterDrmFileFuncs` |
| `80277b78` | `AvGetEstimateTrailerSizeFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetEstimateTrailerSizeFn`, `function not initialized %d`. Dati: `g_pfnAv_estimate_trailer_size`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `Filter` |
| `80277c08` | `AvGetSeekLastChunkEndPosFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetSeekLastChunkEndPosFn`, `function not initialized %d`. Dati: `g_pfnAv_seek_last_chunk_end_pos`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `80277c98` | `AvGetParseTrailerInfoFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetParseTrailerInfoFn`, `function not initialized %d`. Dati: `g_pfnAv_parse_trailer_info`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsOpenMovieOnModify` |
| `80277d28` | `AvGetDeletePacketFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetDeletePacketFn`, `function not initialized %d`. Dati: `g_pfnAv_delete_packet`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsEditMovieGetChapterListForMerge`, `ApsEditMovieDelFrameOnExistMovie` |
| `80277db8` | `AvGetSetCustomTagInfoFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetSetCustomTagInfoFn`, `function not initialized %d`. Dati: `g_pfnAv_set_custom_tag_info`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvSetMovAtom` |
| `80277e48` | `AvGetGetCustomTagInfoFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetGetCustomTagInfoFn`, `function not initialized %d`. Dati: `g_pfnAv_get_custom_tag_info`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `IfOpenFile`, `ApsAvGetMovAtom` |
| `80277ed8` | `AvGetAddStreamFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetAddStreamFn`, `function not initialized %d`. Dati: `g_pfnAv_add_stream`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsEditMovieAddTextStream` |
| `80277f68` | `AvGetGetStreamFramesNumberFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetGetStreamFramesNumberFn`, `function not initialized %d`. Dati: `g_pfnAv_get_stream_frames_number`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsEditMovieReadChapterList`, `ApsEditMovieGetChapterListForMerge` |
| `80277ff8` | `AvGetReadTextStreamFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetReadTextStreamFn`, `function not initialized %d`. Dati: `g_pfnAv_read_text_stream`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsEditMovieReadTextStream` |
| `80278088` | `AvGetVideoToTextFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetVideoToTextFn`, `function not initialized %d`. Dati: `g_pfnAv_video_to_text`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsEditMovieGetChapterListForMerge` |
| `80278118` | `AvGetYuvImageFormatFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetYuvImageFormatFn`, `function not initialized %d`. Dati: `g_pfnAVGetYuvImageFormat`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvRegister` |
| `802781a8` | `AvGetFileProtocolFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetFileProtocolFn`, `function not initialized %d`. Dati: `g_pfnAvGetFileProtocol`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvRegister` |
| `80278238` | `AvGetRegisterOutputFormatCallbackFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetRegisterOutputFormatCallbackFn`, `function not initialized %d`. Dati: `g_pfnAv_register_output_format_callback`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `StillMpeg4SetParam` |
| `802782c8` | `AvGetRegisterInputFormatErrorCallbackFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetRegisterInputFormatErrorCallbackFn`, `function not initialized %d`. Dati: `g_pfnAv_register_input_format_error_callback`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4SetErrorCallback` |
| `80278358` | `AvGetGetTotalWrittenVideoFramesNumberFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetGetTotalWrittenVideoFramesNumberFn`, `function not initialized %d`. Dati: `g_pfnGet_total_written_video_frames_number`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `IfGetTotalFramesNumber` |
| `802783e8` | `AvGetGetTotalPresentVideoFramesNumberFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetGetTotalPresentVideoFramesNumberFn`, `function not initialized %d`. Dati: `g_pfnGet_total_present_video_frames_number`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `IfReaderSourceGetTotalFramesNumber` |
| `80278478` | `AvGetRegisterInputFormatCustomProbeCallbackFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetRegisterInputFormatCustomProbeCallbackFn`, `function not initialized %d`. Dati: `g_pfnAv_register_input_format_custom_probe_callback`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `BrowseMpeg4SetProbeCallback` |
| `80278508` | `AvGetCodecAvFindStreamInfoFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetCodecAvFindStreamInfoFn`, `function not initialized %d`. Dati: `g_pfnAv_find_stream_info`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |

## Tra Os/Avf/AvfLibApiDef.c e Os/Avf/raw.c

5 funzioni, da `80278598` a `802786c0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80278598` | `raw_write_header` | 8 | Restituisce sempre 0 | — | in tabella: `ac3_oformat`, `h263_oformat` |
| `802785a0` | `raw_write_packet` | 60 |  | `put_buffer`, `put_flush_packet` | in tabella: `ac3_oformat`, `h263_oformat` |
| `802785dc` | `raw_write_trailer` | 32 | Breve; unica chiamata a `put_flush_packet_end` | `put_flush_packet_end` | in tabella: `ac3_oformat`, `h263_oformat` |
| `802785fc` | `raw_read_header` | 196 |  | `Avf_new_stream` | in tabella: `pcm_alaw_iformat`, `pcm_mulaw_iformat` |
| `802786c0` | `yuv422_read_header` | 108 |  | `Avf_new_stream` | in tabella: `yuv422video_iformat` |

## Os/Avf/raw.c

8 funzioni, da `8027872c` a `80278f5c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8027872c` | `yuv422_read_packet` | 204 | Testi: `Abort at %s:%d`. Dati: `_libc_data` | `avpicture_get_size`, `av_new_packet`, `get_buffer`, `Avf_free_packet`, `fprintf` +1 | in tabella: `yuv422video_iformat` |
| `802787f8` | `raw_read_packet` | 176 |  | `av_new_packet`, `get_buffer`, `Avf_free_packet` | in tabella: `ac3_iformat`, `h264_iformat` |
| `802788a8` | `raw_read_close` | 8 | Restituisce sempre 0 | — | in tabella: `ac3_iformat`, `h264_iformat` |
| `802788b0` | `mp3_read_header` | 1328 | Testi: `ID3` | `strncmp`, `Avf_url_fseek`, `get_buffer`, `Avf_new_stream` | in tabella: `mp3_iformat` |
| `80278de0` | `ac3_read_header` | 60 |  | `Avf_new_stream` | in tabella: `ac3_iformat` |
| `80278e1c` | `video_read_header` | 196 |  | `Avf_new_stream` | in tabella: `h264_iformat`, `m4v_iformat` |
| `80278ee0` | `mpegvideo_probe` | 124 |  | — | in tabella: `mpegvideo_iformat` |
| `80278f5c` | `rawvideo_read_packet` | 192 | Testi: `Abort at %s:%d`. Dati: `_libc_data` | `avpicture_get_size`, `av_new_packet`, `get_buffer`, `Avf_free_packet`, `fprintf` +1 | in tabella: `rawvideo_iformat` |

## Tra Os/Avf/raw.c e Os/Avf/filex.c

7 funzioni, da `8027901c` a `80279210`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8027901c` | `null_write_packet` | 8 | Restituisce sempre 0 | — | in tabella: `null_oformat` |
| `80279024` | `Avf_raw_init` | 440 | Dati: `mp3_iformat`, `mp2_oformat`, `ac3_iformat` +31 | `av_register_input_format`, `av_register_output_format` | `AvfApi_raw_init` |
| `802791dc` | `AvfAvioSetLastError` | 16 | Dati: `giLastAvioError` | — | `Avf_set_parameters`, `file_open`, `file_read`, `file_write`, `file_seek` +2 |
| `802791ec` | `AvfAvioGetLastError` | 12 | Restituisce `giLastAvioError` | — | `Avf_write_header`, `Avf_write_frame`, `Avf_write_trailer`, `file_close` |
| `802791f8` | `Avf_media_set` | 12 | Imposta `hAvMedia` | — | `AvfApi_media_set` |
| `80279204` | `Avf_media_get` | 12 | Restituisce `hAvMedia` | — | `AvfApi_media_get` |
| `80279210` | `Avf_drm_file_functions_set` | 36 | Dati: `FileOpen`, `FileClose`, `FileRead` +1 | — | `AvfApi_drm_file_functions_set` |

## Os/Avf/filex.c

5 funzioni, da `80279234` a `802795a4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80279234` | `file_open` | 416 | Testi: `file:`, `FsFileDelete failed %s ( %d, 0x%X )`, `FsFileCreate failed %s ( %d, 0x%X )`. Dati: `FileOpen`, `hAvMedia` | `avf_malloc_ex`, `strstart`, `_fx_file_delete`, `Printf_B`, `avf_free_ex` +2 | in tabella: `file_protocol` |
| `802793d4` | `file_read` | 104 | Dati: `FileRead` | `AvfAvioSetLastError` | in tabella: `file_protocol` |
| `8027943c` | `file_write` | 84 |  | `_fx_file_write`, `AvfAvioSetLastError` | in tabella: `file_protocol` |
| `80279490` | `file_seek` | 276 | Dati: `FileRelSeek` | `AvfAvioSetLastError` | in tabella: `file_protocol` |
| `802795a4` | `file_close` | 204 | Dati: `FileClose`, `hAvMedia` | `AvfAvioSetLastError`, `avf_free_ex`, `AvfAvioGetLastError`, `_fx_media_flush` | in tabella: `file_protocol` |

## Tra Os/Avf/filex.c e Os/Avf/wav.c

4 funzioni, da `80279670` a `80279b38`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80279670` | `file_size` | 60 |  | `AvfAvioSetLastError` | in tabella: `file_protocol` |
| `802796ac` | `Avf_AvGetFileProtocol` | 12 | Dati: `file_protocol` | — | `AvfApi_AvGetFileProtocol` |
| `802796b8` | `put_wav_header` | 1152 | Dati: `codec_wav_tags` | `codec_get_tag`, `put_le16`, `put_le32`, `put_be32` | `asf_write_header1`, `avi_write_header`, `mov_write_stbl_tag`, `wav_write_header` |
| `80279b38` | `wav_codec_get_id` | 92 | Dati: `codec_wav_tags` | `codec_get_id` | `get_wav_header` |

## Os/Avf/wav.c

2 funzioni, da `80279b94` a `80279cd4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80279b94` | `get_wav_header` | 320 |  | `get_le16`, `get_le32`, `wav_codec_get_id`, `avf_mallocz_ex`, `get_buffer` +1 | `avi_read_header`, `asf_read_header`, `wav_read_header` |
| `80279cd4` | `wav_write_header` | 244 | Testi: `RIFF`, `WAVE`, `fmt` +1 | `put_tag`, `put_le32`, `start_tag`, `put_wav_header`, `end_tag` +2 | in tabella: `wav_oformat` |

## Tra Os/Avf/wav.c e Os/Av/pcm.c

27 funzioni, da `80279dc8` a `8027e9d8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80279dc8` | `wav_write_packet` | 40 | Breve; unica chiamata a `put_buffer` | `put_buffer` | in tabella: `wav_oformat` |
| `80279df0` | `wav_write_trailer` | 188 |  | `end_tag`, `url_ftell`, `Avf_url_fseek`, `put_le32`, `put_flush_packet` | in tabella: `wav_oformat` |
| `80279eac` | `find_tag` | 172 |  | `get_le32`, `Avf_url_fseek`, `url_feof` | `wav_read_header` |
| `80279f58` | `wav_probe` | 160 |  | — | in tabella: `wav_iformat` |
| `80279ff8` | `wav_read_header` | 220 |  | `get_le32`, `find_tag`, `Avf_new_stream`, `get_wav_header` | in tabella: `wav_iformat` |
| `8027a0d4` | `wav_read_packet` | 144 |  | `url_feof`, `av_new_packet`, `get_buffer`, `Avf_free_packet` | in tabella: `wav_iformat` |
| `8027a164` | `wav_read_close` | 8 | Restituisce sempre 0 | — | in tabella: `wav_iformat` |
| `8027a16c` | `Avf_wav_init` | 48 | Dati: `wav_iformat`, `wav_oformat` | `av_register_input_format`, `av_register_output_format` | `AvfApi_wav_init` |
| `8027b614` | `MPA_encode_init` | 2392 | Dati: `mpa_freq_tab`, `mpa_bitrate_tab`, `nb_scale_factors` +10 | `__floatsisf`, `__extendsfdf2`, `__floatsidf`, `__muldf3`, `__divdf3` +10 | in tabella: `mp2_encoder` |
| `8027bf6c` | `idct32_part1` | 692 |  | — | `idct32` |
| `8027c220` | `idct32_part2` | 1020 |  | — | `idct32` |
| `8027c61c` | `idct32_part3` | 140 | Dati: `bitinv32` | — | `idct32` |
| `8027c6a8` | `idct32` | 748 | Dati: `costab32` | `idct32_part1`, `idct32_part2`, `idct32_part3` | `filter` |
| `8027c994` | `filter` | 1292 | Dati: `filter_bank` | `idct32`, `memmove` | `MPA_encode_frame` |
| `8027cea0` | `compute_scale_factors` | 1184 | Dati: `scale_factor_table`, `nb_scale_factors`, `scale_diff_table` +1 | `av_log2`, `__assfail`, `fprintf`, `abort` | `MPA_encode_frame` |
| `8027d340` | `av_log2` | 160 | Dati: `ff_log2_tab` | — | `compute_scale_factors` |
| `8027d3e0` | `psycho_acoustic_model` | 164 | Dati: `fixed_smr10` | `__fixsfsi` | `MPA_encode_frame` |
| `8027d484` | `compute_bit_allocation` | 1520 | Dati: `nb_scale_factors`, `total_quant_bits`, `quant_snr` | `memcpy`, `memset`, `__assfail` | `MPA_encode_frame` |
| `8027da74` | `encode_frame` | 2644 | Dati: `quant_steps`, `scale_factor_shift`, `scale_factor_mult` +2 | `put_bits`, `__assfail`, `flush_put_bits` | `MPA_encode_frame` |
| `8027e4c8` | `put_bits` | 432 | Dati: `nb_scale_factors` | `__assfail` | `encode_frame` |
| `8027e678` | `MPA_encode_frame_envelope` | 88 |  | `MPA_encode_frame` | in tabella: `mp2_encoder` |
| `8027e6d0` | `MPA_encode_frame` | 540 |  | `filter`, `compute_scale_factors`, `psycho_acoustic_model`, `compute_bit_allocation`, `init_put_bits` +2 | `MPA_encode_frame_envelope` |
| `8027e8ec` | `pbBufPtr` | 44 |  | — | `MPA_encode_frame` |
| `8027e918` | `MPA_encode_close` | 76 |  | `__av_freep` | in tabella: `mp2_encoder` |
| `8027e964` | `alaw2linear` | 60 |  | — | `pcm_decode_init` |
| `8027e9a0` | `ulaw2linear` | 56 |  | — | `pcm_decode_init` |
| `8027e9d8` | `build_xlaw_table` | 252 | Chiama tramite puntatore | — | `pcm_encode_init` |

## Os/Av/pcm.c

2 funzioni, da `8027ead4` a `8027ebf4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8027ead4` | `pcm_encode_init` | 288 | Dati: `linear_to_ulaw_ref`, `linear_to_alaw_ref`, `linear_to_ulaw` +1 | `avcodec_alloc_frame`, `av_malloc_ex`, `build_xlaw_table` | in tabella: `pcm_alaw_encoder`, `pcm_mulaw_encoder` |
| `8027ebf4` | `pcm_encode_close` | 184 | Dati: `linear_to_ulaw_ref`, `linear_to_ulaw`, `linear_to_alaw` | `__av_freep`, `av_free_ex` | in tabella: `pcm_alaw_encoder`, `pcm_mulaw_encoder` |

## Tra Os/Av/pcm.c e Os/Av/AvLibApiDef.c

19 funzioni, da `8027ecac` a `8027f290`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8027ecac` | `pcm_encode_frame` | 540 | Dati: `linear_to_alaw`, `linear_to_ulaw` | — | in tabella: `pcm_alaw_encoder`, `pcm_mulaw_encoder` |
| `8027eec8` | `pcm_decode_init` | 188 |  | `ulaw2linear`, `alaw2linear` | in tabella: `pcm_alaw_decoder`, `pcm_mulaw_decoder` |
| `8027ef84` | `pcm_decode_frame` | 600 | Chiama tramite puntatore | — | in tabella: `pcm_alaw_decoder`, `pcm_mulaw_decoder` |
| `8027f1dc` | `AvGetCodecPcmS16leEncoder` | 12 | Dati: `pcm_s16le_encoder` | — | via puntatore: `AvLibRegister` |
| `8027f1e8` | `AvGetCodecPcmS16leDecoder` | 12 | Dati: `pcm_s16le_decoder` | — | via puntatore: `AvLibRegister` |
| `8027f1f4` | `AvGetCodecPcmS16beEncoder` | 12 | Dati: `pcm_s16be_encoder` | — | via puntatore: `AvLibRegister` |
| `8027f200` | `AvGetCodecPcmS16beDecoder` | 12 | Dati: `pcm_s16be_decoder` | — | via puntatore: `AvLibRegister` |
| `8027f20c` | `AvGetCodecPcmU16leEncoder` | 12 | Dati: `pcm_u16le_encoder` | — | via puntatore: `AvLibRegister` |
| `8027f218` | `AvGetCodecPcmU16leDecoder` | 12 | Dati: `pcm_u16le_decoder` | — | via puntatore: `AvLibRegister` |
| `8027f224` | `AvGetCodecPcmUu16beEncoder` | 12 | Dati: `pcm_u16be_encoder` | — | via puntatore: `AvLibRegister` |
| `8027f230` | `AvGetCodecPcmU16beDecoder` | 12 | Dati: `pcm_u16be_decoder` | — | via puntatore: `AvLibRegister` |
| `8027f23c` | `AvGetCodecPcmS8Encoder` | 12 | Dati: `pcm_s8_encoder` | — | via puntatore: `AvLibRegister` |
| `8027f248` | `AvGetCodecPcmS8Decoder` | 12 | Dati: `pcm_s8_decoder` | — | via puntatore: `AvLibRegister` |
| `8027f254` | `AvGetCodecPcmU8Encoder` | 12 | Dati: `pcm_u8_encoder` | — | via puntatore: `AvLibRegister` |
| `8027f260` | `AvGetCodecPcmU8Decoder` | 12 | Dati: `pcm_u8_decoder` | — | via puntatore: `AvLibRegister` |
| `8027f26c` | `AvGetCodecPcmAlawEncoder` | 12 | Dati: `pcm_alaw_encoder` | — | via puntatore: `AvLibRegister` |
| `8027f278` | `AvGetCodecPcmAlawDecoder` | 12 | Dati: `pcm_alaw_decoder` | — | via puntatore: `AvLibRegister` |
| `8027f284` | `AvGetCodecPcmMulawEncoder` | 12 | Dati: `pcm_mulaw_encoder` | — | via puntatore: `AvLibRegister` |
| `8027f290` | `AvGetCodecPcmMulawDecoder` | 12 | Dati: `pcm_mulaw_decoder` | — | via puntatore: `AvLibRegister` |

## Os/Av/AvLibApiDef.c

72 funzioni, da `8027f29c` a `80281a8c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8027f29c` | `AvGetCodecGetContextDefaultsFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetCodecGetContextDefaultsFn`, `function not initialized %d`. Dati: `g_pfnAvcodec_get_context_defaults`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `CreateLrmeFilter`, `CreateAudioCompressorFilter`, `FilterDefault` |
| `8027f32c` | `AvGetCodecRegisterErrorCallbackFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetCodecRegisterErrorCallbackFn`, `function not initialized %d`. Dati: `g_pfnAvcodec_register_error_callback`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `IfSetCodecErrorHandler` |
| `8027f3bc` | `AvGetCodecDecoderMutexGetFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetCodecDecoderMutexGetFn`, `function not initialized %d`. Dati: `g_pfnAvcodec_decoder_mutex_get`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `DecompressorPrivateFilterDestroy` |
| `8027f44c` | `AvGetCodecDecoderMutexPutFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetCodecDecoderMutexPutFn`, `function not initialized %d`. Dati: `g_pfnAvcodec_decoder_mutex_put`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `DecompressorPrivateFilterDestroy` |
| `8027f4dc` | `AvGetMepSetCodeBufFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetMepSetCodeBufFn`, `function not initialized %d`. Dati: `g_pfnAv_mep_set_code_buf`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `DirectMovieApiGStabilizerSetMepCode`, `DirectMovieApiTranscoderSetMepCode`, `ApsAvGetFirstFrame`, `StillMpeg4Main`, `ApsEditMovieConvertMovieFrame` +1 |
| `8027f56c` | `AvGetCodecOpenFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetCodecOpenFn`, `function not initialized %d`. Dati: `g_pfnAvcodec_open`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ThreadAvAudioPlayDecoder`, `ThreadAvAudioPlayDecoderToDram`, `IfOpenCodec`, `IfRepossessCodec`, `ApsAvGetFirstFrame` +1 |
| `8027f5fc` | `AvGetCodecCloseFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetCodecCloseFn`, `function not initialized %d`. Dati: `g_pfnAvcodec_close`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ThreadAvAudioPlayDecoder`, `ThreadAvAudioPlayDecoderToDram`, `IfCloseCodec`, `IfYieldCodec`, `ApsAvGetFirstFrame` +1 |
| `8027f68c` | `AvGetCodecRegisterFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetCodecRegisterFn`, `function not initialized %d`. Dati: `g_pfnRegister_avcodec`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvCodecRegisterAacEnc82`, `ApsAvCodecRegisterAacDec82`, `ApsAvRegister`, `ApsAvCodecRegisterVideo72`, `ApsAvCodecRegisterAudio72` +1 |
| `8027f71c` | `AvGetCodecFindEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetCodecFindEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvcodec_find_encoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `IfOpenCodec`, `IfRepossessCodec` |
| `8027f7ac` | `AvGetCodecFindEcoderByNameFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetCodecFindEcoderByNameFn`, `function not initialized %d`. Dati: `g_pfnAvcodec_find_encoder_by_name`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8027f83c` | `AvGetCodecFindDecoderByNameFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetCodecFindDecoderByNameFn`, `function not initialized %d`. Dati: `g_pfnAvcodec_find_decoder_by_name`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8027f8cc` | `AvGetCodecFindDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetCodecFindDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvcodec_find_decoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ThreadAvAudioPlayDecoder`, `ThreadAvAudioPlayDecoderToDram`, `IfOpenCodec`, `ApsAvGetFirstFrame`, `ApsEditMovieConvertMovieFrame` |
| `8027f95c` | `AvGetCodecAllocContextFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetCodecAllocContextFn`, `function not initialized %d`. Dati: `g_pfnAvcodec_alloc_context`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ThreadAvAudioPlayDecoder`, `ThreadAvAudioPlayDecoderToDram` |
| `8027f9ec` | `AvGetCodecAllocFrameFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetCodecAllocFrameFn`, `function not initialized %d`. Dati: `g_pfnAvcodec_alloc_frame`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `Filter` |
| `8027fa7c` | `AvGetCodecEncodeVideoFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetCodecEncodeVideoFn`, `function not initialized %d`. Dati: `g_pfnAvcodec_encode_video`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `Filter` |
| `8027fb0c` | `AvGetCodecDecodeVideoFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetCodecDecodeVideoFn`, `function not initialized %d`. Dati: `g_pfnAvcodec_decode_video`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `Filter`, `ApsAvGetFirstFrame`, `ApsEditMovieConvertMovieFrame` |
| `8027fb9c` | `AvGetCodecEncodeAudioFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetCodecEncodeAudioFn`, `function not initialized %d`. Dati: `g_pfnAvcodec_encode_audio`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `AudioCompressFrame`, `Filter` |
| `8027fc2c` | `AvGetCodecDecodeAudioFn` | 144 | Testi: `function %s in file %s not initialized %d`, `AvGetCodecDecodeAudioFn`, `function not initialized %d`. Dati: `g_pfnAvcodec_decode_audio`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `AvAudioDecodeBuffer`, `DecodeLastFrames`, `AudioDecDecodeFrame` |
| `8027fcbc` | `GetAvGetAaczEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAaczEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAaczEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8027fd4c` | `GetAvGetAaczDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAaczDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAaczDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8027fddc` | `GetAvGetMpeg1zDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetMpeg1zDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetMpeg1zDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvCodecRegisterVideo82` |
| `8027fe6c` | `GetAvGetH264zDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetH264zDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetH264zDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvCodecRegisterVideo82` |
| `8027fefc` | `GetAvGetRawzDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetRawzDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetRawzDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvCodecRegisterVideo72` |
| `8027ff8c` | `GetAvGetRawzEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetRawzEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetRawzEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvCodecRegisterVideo72` |
| `8028001c` | `GetAvGetJpegzDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetJpegzDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetJpegzDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `802800ac` | `GetAvGetMpeg4zDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetMpeg4zDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetMpeg4zDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvCodecRegisterVideo72` |
| `8028013c` | `GetAvGetMp2DecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetMp2DecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetMp2Decoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvCodecRegisterVideo72` |
| `802801cc` | `GetAvGetMjpegDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetMjpegDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetMjpegDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8028025c` | `GetAvGetMpeg1zEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetMpeg1zEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetMpeg1zEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvCodecRegisterVideo82` |
| `802802ec` | `GetAvGetPcmH264zEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetPcmH264zEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetPcmH264zEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvCodecRegisterVideo82` |
| `8028037c` | `GetAvGetMpeg2zEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetMpeg2zEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetMpeg2zEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8028040c` | `GetAvGetMpeg4zEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetMpeg4zEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetMpeg4zEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvCodecRegisterVideo72` |
| `8028049c` | `GetAvGetMjpegEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetMjpegEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetMjpegEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8028052c` | `GetAvGetMp2EncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetMp2EncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetMp2Encoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvCodecRegisterVideo72` |
| `802805bc` | `GetAvGetAdpcmImaQtEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcmImaQtEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcmImaQtEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvCodecRegisterAudio72` |
| `8028064c` | `GetAvGetAdpcmImaQtDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcmImaQtDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcmImaQtDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvCodecRegisterAudio72` |
| `802806dc` | `GetAvGetAdpcmImaWavEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcmImaWavEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcmImaWavEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvCodecRegisterAudio72` |
| `8028076c` | `GetAvGetAdpcmImaWavDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcmImaWavDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcmImaWavDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvCodecRegisterAudio72` |
| `802807fc` | `GetAvGetAdpcmImaDk3EncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcmImaDk3EncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcmImaDk3Encoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8028088c` | `GetAvGetAdpcmImaDk3DecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcmImaDk3DecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcmImaDk3Decoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8028091c` | `GetAvGetAdpcmImaDk4EncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcmImaDk4EncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcmImaDk4Encoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `802809ac` | `GetAvGetAdpcmImaDk4DecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcmImaDk4DecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcmImaDk4Decoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `80280a3c` | `GetAvGetAdpcmImaWsEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcmImaWsEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcmImaWsEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `80280acc` | `GetAvGetAdpcmImaWsDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcmImaWsDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcmImaWsDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `80280b5c` | `GetAvGetAdpcmImaSmjpegEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcmImaSmjpegEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcmImaSmjpegEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `80280bec` | `GetAvGetAdpcmImaSmjpegDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcmImaSmjpegDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcmImaSmjpegDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `80280c7c` | `GetAvGetAdpcmMsEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcmMsEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcmMsEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvCodecRegisterAudio72` |
| `80280d0c` | `GetAvGetAdpcmMsDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcmMsDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcmMsDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvCodecRegisterAudio72` |
| `80280d9c` | `GetAvGetAdpcm4xmEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcm4xmEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcm4xmEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `80280e2c` | `GetAvGetAdpcm4xmDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcm4xmDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcm4xmDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `80280ebc` | `GetAvGetAdpcmXaEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcmXaEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcmXaEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `80280f4c` | `GetAvGetAdpcmXaDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcmXaDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcmXaDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `80280fdc` | `GetAvGetAdpcmAdxEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcmAdxEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcmAdxEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8028106c` | `GetAvGetAdpcmAdxDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcmAdxDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcmAdxDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `802810fc` | `GetAvGetAdpcmEaEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcmEaEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcmEaEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8028118c` | `GetAvGetAdpcmEaDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetAdpcmEaDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetAdpcmEaDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8028121c` | `GetAvGetPcmS16leEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetPcmS16leEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetPcmS16leEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvCodecRegisterAudio72` |
| `802812ac` | `GetAvGetPcmS16leDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetPcmS16leDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetPcmS16leDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvCodecRegisterAudio72` |
| `8028133c` | `GetAvGetPcmS16beEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetPcmS16beEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetPcmS16beEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `802813cc` | `GetAvGetPcmS16beDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetPcmS16beDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetPcmS16beDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8028145c` | `GetAvGetPcmU16leEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetPcmU16leEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetPcmU16leEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `802814ec` | `GetAvGetPcmU16leDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetPcmU16leDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetPcmU16leDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8028157c` | `GetAvGetPcmUu16beEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetPcmUu16beEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetPcmUu16beEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8028160c` | `GetAvGetPcmU16beDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetPcmU16beDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetPcmU16beDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8028169c` | `GetAvGetPcmS8EncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetPcmS8EncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetPcmS8Encoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8028172c` | `GetAvGetPcmS8DecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetPcmS8DecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetPcmS8Decoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `802817bc` | `GetAvGetPcmU8EncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetPcmU8EncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetPcmU8Encoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvCodecRegisterAudio72` |
| `8028184c` | `GetAvGetPcmU8DecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetPcmU8DecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetPcmU8Decoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | `ApsAvCodecRegisterAudio72` |
| `802818dc` | `GetAvGetPcmAlawEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetPcmAlawEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetPcmAlawEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `8028196c` | `GetAvGetPcmAlawDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetPcmAlawDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetPcmAlawDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `802819fc` | `GetAvGetPcmMulawEncoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetPcmMulawEncoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetPcmMulawEncoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |
| `80281a8c` | `GetAvGetPcmMulawDecoderFn` | 144 | Testi: `function %s in file %s not initialized %d`, `GetAvGetPcmMulawDecoderFn`, `function not initialized %d`. Dati: `g_pfnAvGetPcmMulawDecoder`, `_libc_data` | `fprintf`, `OsSysHaltEx` | — |

## Tra Os/Av/AvLibApiDef.c e Os/Av/common.c

12 funzioni, da `80281b1c` a `8028222c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80281b1c` | `init_put_bits` | 124 | Testi: `write Data callback is not supported`. Dati: `_libc_data` | `fwrite` | `flush_packet`, `MPA_encode_frame`, `h264z_encode_sei_message`, `h264z_encode_picture`, `mpeg4z_encode_picture` +2 |
| `80281b98` | `get_bit_count` | 100 |  | — | `ff_h264_stuffing`, `ffff_h264_stuffing`, `cabac_alignment`, `ff_mpeg4_stuffing` |
| `80281bfc` | `put_bits_count` | 32 |  | — | `h264z_encode_sei_message` |
| `80281c1c` | `align_put_bits` | 184 | Testi: `n == 32 ¦¦ value < (1U << n)`, `Os/Av/Include/common.h` | `__assfail` | `put_header`, `mpeg1_encode_skip_frame` |
| `80281cd4` | `flush_put_bits` | 96 |  | — | `flush_packet`, `encode_frame`, `h264z_encode_sei_message`, `h264_encode_skip_frame`, `mpeg4z_encode_picture_header` +3 |
| `80281d34` | `put_string` | 376 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)`, `Os/Av/Include/common.h` | `__assfail` | `mpeg4z_encode_vol_header` |
| `80281eac` | `put_string_without_zero` | 240 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)`, `Os/Av/Include/common.h` | `__assfail` | `mpeg4z_encode_vol_header` |
| `80281f9c` | `init_get_bits` | 36 |  | — | `mov_write_packet`, `mpegps_read_header`, `seek_to_maindata`, `mp_decode_frame`, `decode_nal_units` +2 |
| `80281fc0` | `get_bits_long` | 348 |  | — | `show_bits_long` |
| `8028211c` | `show_bits_long` | 240 |  | `get_bits_long` | `mpeg4z_decode_picture_header`, `mpeg1z_decode_picture_header` |
| `8028220c` | `align_get_bits` | 32 |  | — | `mpeg4z_decode_picture_header`, `mpeg1z_decode_picture_header` |
| `8028222c` | `check_marker` | 116 | Testi: `Marker bit missing %s` | `Printf_B` | — |

## Os/Av/common.c

3 funzioni, da `802822a0` a `8028266c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802822a0` | `build_table` | 832 | Testi: `incorrect codes`. Dati: `_libc_data` | `fwrite`, `exit`, `av_realloc_ex` | `init_vlc` |
| `802825e0` | `init_vlc` | 140 |  | `build_table`, `av_free_ex` | `decode_init` |
| `8028266c` | `free_vlc` | 20 | Breve; unica chiamata a `av_free_ex` | `av_free_ex` | `decode_end` |

## Tra Os/Av/common.c e Os/Av/mpegaudiodec.c

11 funzioni, da `80282680` a `80282a48`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80282680` | `ff_gcd` | 112 |  | `__moddi3` | `av_reduce` |
| `802826f0` | `rawz_init_decoder` | 88 |  | `avcodec_alloc_frame` | in tabella: `rawz_decoder` |
| `80282748` | `rawz_decode` | 168 |  | `av_mem_lock`, `AvfApi_avpicture_fill` | in tabella: `rawz_decoder` |
| `802827f0` | `rawz_close_decoder` | 32 | Breve; unica chiamata a `__av_freep` | `__av_freep` | in tabella: `rawz_decoder` |
| `80282810` | `rawz_init_encoder` | 56 |  | `avcodec_alloc_frame` | in tabella: `rawz_encoder` |
| `80282848` | `rawz_encode` | 48 | Breve; unica chiamata a `memcpy` | `memcpy` | in tabella: `rawz_encoder` |
| `80282878` | `l1_unscale` | 196 | Dati: `scale_factor_modshift`, `scale_factor_mult` | — | — |
| `8028293c` | `l2_unscale_group` | 108 | Dati: `scale_factor_modshift`, `scale_factor_mult2` | — | — |
| `802829a8` | `l3_unscale` | 8 | Restituisce sempre 0 | — | — |
| `802829b0` | `int_pow_init` | 152 | Dati: `dev_4_3_coefs` | `__divdi3` | `decode_init` |
| `80282a48` | `int_pow` | 332 | Dati: `dev_4_3_coefs`, `pow_mult3` | — | `decode_init` |

## Os/Av/mpegaudiodec.c

24 funzioni, da `80282b94` a `80288614`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80282b94` | `decode_init` | 2692 | Dati: `scale_factor_modshift`, `scale_factor_mult`, `window` +18 | `__divdi3`, `init_vlc`, `av_mallocz_ex`, `int_pow_init`, `int_pow` +13 | in tabella: `mp2_decoder` |
| `80283618` | `BF` | 68 |  | — | `dct32` |
| `8028365c` | `dct32` | 2480 |  | `BF` | `synth_filter` |
| `8028400c` | `synth_filter` | 1100 | Dati: `window` | `dct32` | `mp_decode_frame` |
| `80284458` | `imdct12` | 1136 |  | — | `compute_imdct` |
| `802848c8` | `imdct36` | 1840 | Dati: `icos36`, `icos72` | — | `compute_imdct` |
| `80284ff8` | `check_header` | 56 |  | — | `decode_frame` |
| `80285030` | `decode_header` | 640 | Dati: `mpa_freq_tab`, `mpa_bitrate_tab` | — | `decode_frame` |
| `802852b0` | `mp_decode_layer1` | 1976 | Dati: `scale_factor_modshift`, `scale_factor_mult` | — | `mp_decode_frame` |
| `80285a68` | `l2_select_table` | 120 |  | — | `MPA_encode_init`, `mp_decode_layer2` |
| `80285ae0` | `mp_decode_layer2` | 4588 | Dati: `sblimit_table`, `alloc_tables`, `quant_bits` +4 | `l2_select_table` | `mp_decode_frame` |
| `80286ccc` | `seek_to_maindata` | 204 |  | `memcpy`, `init_get_bits` | — |
| `80286d98` | `lsf_sf_expand` | 124 |  | — | — |
| `80286e14` | `exponents_from_scale_factors` | 364 | Dati: `band_size_long`, `mpa_pretab`, `band_size_short` | — | — |
| `80286f80` | `get_bitsz` | 132 |  | — | — |
| `80287004` | `huffman_decode` | 1504 | Dati: `huff_quad_vlc`, `mpa_huff_data`, `huff_code_table` +1 | — | — |
| `802875e4` | `reorder_block` | 364 | Dati: `band_size_short` | `av_malloc_ex`, `av_free_ex`, `memcpy` | — |
| `80287750` | `compute_stereo` | 1188 | Dati: `is_table_lsf`, `band_size_short`, `band_size_long` | — | — |
| `80287bf4` | `compute_antialias` | 252 | Dati: `csa_table` | — | — |
| `80287cf0` | `compute_imdct` | 952 | Dati: `mdct_win` | `imdct36`, `imdct12` | — |
| `802880a8` | `mp_decode_layer3` | 8 | Restituisce sempre 0 | — | `mp_decode_frame` |
| `802880b0` | `mp_decode_frame` | 340 |  | `init_get_bits`, `mp_decode_layer3`, `synth_filter`, `mp_decode_layer1`, `mp_decode_layer2` | `decode_frame` |
| `80288204` | `decode_frame` | 1040 |  | `memcpy`, `check_header`, `decode_header`, `mp_decode_frame` | in tabella: `mp2_decoder` |
| `80288614` | `decode_end` | 208 | Dati: `huff_code_table`, `huff_vlc`, `huff_quad_vlc` +2 | `free_vlc`, `av_free_ex` | in tabella: `mp2_decoder` |

## Tra Os/Av/mpegaudiodec.c e Os/Av/mem.c

3 funzioni, da `802886e4` a `80288754`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802886e4` | `av_malloc_ex` | 60 | Dati: `hGlobalPool` | `PoolAllocEx` | `pcm_encode_init`, `reorder_block`, `av_mallocz_ex`, `av_fast_realloc` |
| `80288720` | `av_realloc_ex` | 52 |  | `PoolReallocEx` | `build_table`, `av_fast_realloc` |
| `80288754` | `av_free_ex` | 24 | Breve; unica chiamata a `PoolFreeEx` | `PoolFreeEx` | `img_read_header`, `Avf_url_fclose`, `pcm_encode_close`, `init_vlc`, `free_vlc` +4 |

## Os/Av/mem.c

1 funzioni, da `8028876c` a `8028876c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8028876c` | `av_mem_lock` | 24 | Breve; unica chiamata a `PoolGetEx` | `PoolGetEx` | `rawz_decode` |

## Tra Os/Av/mem.c e Os/Av/h264z.c

3 funzioni, da `80288784` a `802887c4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80288784` | `AvApi_avcodec_init` | 56 | Testi: `already initialized AvApi_avcodec_init`. Dati: `inited.0`, `_libc_data` | `fwrite` | via puntatore: `AvLibRegister` |
| `802887bc` | `encoder_get_buffer` | 8 | Restituisce sempre 0 | — | via puntatore: `h264z_encode_init` |
| `802887c4` | `encoder_release_buffer` | 8 |  | — | via puntatore: `h264z_encode_init` |

## Os/Av/h264z.c

41 funzioni, da `802887cc` a `80291f28`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802887cc` | `encoder_release_codec_buffer` | 96 |  | `PoolFreeEx` | `h264z_encode_end`, `h264z_decode_end` |
| `8028882c` | `find_unused_picture` | 100 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `i<MEP_MAX_PICTURE_COUNT`, `length() failed with value %d` | `__assfail` | `h264z_frame_start`, `h264z_encode_picture` |
| `80288890` | `alloc_picture` | 96 | Testi: `get_buffer() failed %d`. Dati: `_libc_data` | `fprintf` | `h264z_frame_start`, `h264z_encode_picture` |
| `802888f0` | `free_picture` | 32 | Chiama tramite puntatore | — | `h264z_common_end`, `h264z_decode_frame` |
| `80288910` | `h264z_common_end` | 80 |  | `free_picture` | `h264z_encode_end`, `h264z_decode_end` |
| `80288960` | `h264z_common_init` | 176 |  | `toupper`, `memset` | `h264z_encode_init`, `h264z_decode_init` |
| `80288a10` | `ff_h264_stuffing` | 328 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)`, `Os/Av/Include/common.h` | `get_bit_count`, `__assfail` | `h264z_encode_aud`, `h264z_encode_sps`, `h264z_encode_pps`, `h264z_encode_sei_message` |
| `80288b58` | `ffff_h264_stuffing` | 328 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)`, `Os/Av/Include/common.h` | `get_bit_count`, `__assfail` | `h264z_encode_sei_message` |
| `80288ca0` | `cabac_alignment` | 232 | Testi: `n == 32 ¦¦ value < (1U << n)`, `Os/Av/Include/common.h` | `get_bit_count`, `__assfail` | `h264z_encode_picture` |
| `80288d88` | `get_ue_value_length` | 112 | Testi: `Error: get_ue_value_length() failed with value %…`. Dati: `_libc_data` | `fprintf` | `put_ue_bits` |
| `80288df8` | `put_ue_bits` | 428 | Testi: `n == 32 ¦¦ value < (1U << n)`, `Os/Av/Include/common.h`. Dati: `ue_length` | `get_ue_value_length`, `__assfail` | `h264z_encode_hrd`, `h264z_encode_vui`, `h264z_encode_sps`, `h264z_encode_pps`, `h264z_encode_sei_buff_period` +2 |
| `80288fa4` | `put_se_bits` | 252 | Testi: `n == 32 ¦¦ value < (1U << n)`, `Os/Av/Include/common.h`. Dati: `ue_length` | `__assfail` | `h264z_encode_pps`, `h264z_encode_slice_header` |
| `802890a0` | `h264z_encode_get_gop_size` | 12 |  | — | `h264z_frame_start`, `h264z_encode_sei_picture_timing`, `h264z_encode_slice_header`, `h264z_encode_picture`, `h264z_encode_init` |
| `802890ac` | `h264z_frame_start` | 844 | Testi: `warning: first frame is no keyframe`, `releasing zombie picture`, `s->pict_type != B_TYPE`. Dati: `_libc_data` | `h264z_encode_get_gop_size`, `find_unused_picture`, `alloc_picture`, `fwrite`, `__assfail` | `h264z_encode_picture`, `h264z_decode_frame` |
| `802893f8` | `h264z_frame_end` | 220 | Chiama tramite puntatore | `PoolFreeEx` | `h264z_encode_picture`, `h264z_decode_frame` |
| `802894d4` | `h264z_encode_nal` | 668 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)`, `Os/Av/Include/common.h` | `__assfail` | `h264z_encode_aud`, `h264z_encode_sps`, `h264z_encode_pps`, `h264z_encode_slice_header` |
| `80289770` | `h264z_encode_aud` | 272 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)`, `Os/Av/Include/common.h` | `h264z_encode_nal`, `ff_h264_stuffing`, `__assfail` | `h264z_encode_picture` |
| `80289880` | `h264z_encode_hrd` | 1160 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)`, `Os/Av/Include/common.h` | `put_ue_bits`, `__assfail` | `h264z_encode_vui` |
| `80289d08` | `h264z_encode_vui` | 2052 |  | `h264z_encode_hrd`, `put_ue_bits` | `h264z_encode_sps` |
| `8028a50c` | `h264z_encode_sps` | 2200 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)`, `Os/Av/Include/common.h` | `h264z_encode_nal`, `put_ue_bits`, `h264z_encode_vui`, `ff_h264_stuffing`, `__assfail` | `h264z_encode_picture` |
| `8028ada4` | `h264z_encode_pps` | 1092 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)`, `Os/Av/Include/common.h` | `h264z_encode_nal`, `put_ue_bits`, `put_se_bits`, `ff_h264_stuffing`, `__assfail` | `h264z_encode_picture` |
| `8028b1e8` | `h264z_encode_sei_buff_period` | 888 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)`, `Os/Av/Include/common.h` | `put_ue_bits`, `__assfail` | `h264z_encode_sei_message` |
| `8028b560` | `h264z_encode_sei_picture_timing` | 1952 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)`, `Os/Av/Include/common.h` | `h264z_encode_get_gop_size`, `__assfail` | `h264z_encode_sei_message` |
| `8028bd00` | `h264z_encode_sei_recovery_point` | 520 |  | `put_ue_bits` | `h264z_encode_sei_message` |
| `8028bf08` | `h264z_encode_sei_message` | 2472 | Testi: `Error: Uknnown SEI Payload type (%d) encoding re…`, `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)` +1. Dati: `mpa_huffbits_13` | `init_put_bits`, `Printf_B`, `h264z_encode_sei_picture_timing`, `ff_h264_stuffing`, `h264z_encode_sei_buff_period` +5 | `h264z_encode_picture` |
| `8028c8b0` | `h264z_get_slice_type` | 160 | Testi: `h264z_get_slice_type: wrong picture type %d` | `Printf_B` | `h264z_encode_picture` |
| `8028c950` | `h264z_encode_slice_header` | 1808 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `n == 32 ¦¦ value < (1U << n)`, `Os/Av/Include/common.h` | `h264z_encode_get_gop_size`, `h264z_encode_nal`, `put_ue_bits`, `put_se_bits`, `__assfail` | `h264z_encode_picture` |
| `8028d060` | `h264_encode_skip_frame` | 524 | Testi: `%dx%d size is not supported for skip`, `Failed assertion '%s' at line %d of '%s'.`, `en new stream` +3. Dati: `bySkipFramePCode800x592`, `bySkipFramePCode720x480`, `mpa_huffbits_13` +4 | `Printf_B`, `__assfail`, `flush_put_bits` | `h264z_encode_picture` |
| `8028d26c` | `h264z_encode_picture` | 2460 |  | `h264z_encode_get_gop_size`, `init_put_bits`, `find_unused_picture`, `alloc_picture`, `BrcGetTargetRatio` +13 | in tabella: `h264z_encoder` |
| `8028dc08` | `h264z_encode_init` | 848 | Testi: `ERROR: unsupported level for H264`. Dati: `hGlobalPool` | `h264z_common_init`, `h264z_encode_get_gop_size`, `Printf_B`, `BrcInit`, `BrcDebugStart` +4 | in tabella: `h264z_encoder` |
| `8028df58` | `h264z_encode_end` | 112 |  | `BrcDebugEnd`, `h264z_common_end`, `encoder_release_codec_buffer`, `H264EncoderEnd` | in tabella: `h264z_encoder` |
| `8028dfc8` | `decoder_get_buffer` | 88 |  | `PoolAllocEx` | via puntatore: `h264z_decode_init` |
| `8028e020` | `decoder_release_buffer` | 12 |  | — | via puntatore: `h264z_decode_init` |
| `8028e02c` | `decode_h264z_hrd` | 1684 | Dati: `ff_golomb_vlc_len`, `ff_ue_golomb_vlc_code`, `ff_log2_tab` | — | `decode_nal_units` |
| `8028e6c0` | `decode_picture_parameter_set` | 2664 | Testi: `reference overflow (pps)`. Dati: `ff_golomb_vlc_len`, `ff_ue_golomb_vlc_code`, `mpa_huffbits_13` +2 | `Printf_B` | `decode_nal_units` |
| `8028f128` | `get_pict_type_char` | 56 |  | — | — |
| `8028f160` | `decode_slice_header` | 3424 | Testi: `pps_id out of range`, `non existing SPS referenced`, `non existing PPS referenced` +3. Dati: `ff_golomb_vlc_len`, `ff_ue_golomb_vlc_code`, `slice_type_map.4` +3 | `Printf_B` | `decode_nal_units` |
| `8028fec0` | `decode_nal_units` | 7920 | Testi: `Unknown NAL code: %d`, `too many reference frames`, `Picture too big: %dx%d (MAX: %dx%d)` +4. Dati: `pict_type_map.5`, `ff_golomb_vlc_len`, `ff_ue_golomb_vlc_code` +2 | `Printf_B`, `init_get_bits`, `decode_picture_parameter_set`, `decode_slice_header`, `decode_h264z_hrd` | `h264z_decode_frame` |
| `80291db0` | `h264z_decode_init` | 196 |  | `h264z_common_init`, `MepGetBufferGeometry` | in tabella: `h264z_decoder` |
| `80291e74` | `h264z_decode_end` | 180 |  | `h264z_common_end`, `av_free_ex`, `H264DecoderEnd`, `encoder_release_codec_buffer` | in tabella: `h264z_decoder` |
| `80291f28` | `h264z_decode_frame` | 1920 | Testi: `Returning since s->last_picture_ptr==NULL && s->…`, `Returning since avctx->hurry_up>=5`, `h264z_decode_frame returning - no supplementary …` +1. Dati: `before.0`, `hGlobalPool`, `lag.2` +4 | `_tx_counter_get`, `free_picture`, `decode_nal_units`, `MepGetBufferGeometry`, `PoolAllocEx` +10 | in tabella: `h264z_decoder` |

## Tra Os/Av/h264z.c e Os/Av/utils.c

19 funzioni, da `802926a8` a `80292738`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802926a8` | `AvApi_register_avcodec` | 8 | Breve; unica chiamata a `register_avcodec` | `register_avcodec` | via puntatore: `AvLibRegister` |
| `802926b0` | `AvApi_avcodec_alloc_context` | 8 | Breve; unica chiamata a `avcodec_alloc_context` | `avcodec_alloc_context` | via puntatore: `AvLibRegister` |
| `802926b8` | `AvApi_avcodec_alloc_frame` | 8 | Breve; unica chiamata a `avcodec_alloc_frame` | `avcodec_alloc_frame` | via puntatore: `AvLibRegister` |
| `802926c0` | `AvApi_avcodec_open` | 8 | Breve; unica chiamata a `avcodec_open` | `avcodec_open` | via puntatore: `AvLibRegister` |
| `802926c8` | `AvApi_avcodec_encode_audio` | 8 | Breve; unica chiamata a `avcodec_encode_audio` | `avcodec_encode_audio` | via puntatore: `AvLibRegister` |
| `802926d0` | `AvApi_avcodec_encode_video` | 8 | Breve; unica chiamata a `avcodec_encode_video` | `avcodec_encode_video` | via puntatore: `AvLibRegister` |
| `802926d8` | `AvApi_avcodec_decode_video` | 8 | Breve; unica chiamata a `avcodec_decode_video` | `avcodec_decode_video` | via puntatore: `AvLibRegister` |
| `802926e0` | `AvApi_avcodec_decode_audio` | 8 | Breve; unica chiamata a `avcodec_decode_audio` | `avcodec_decode_audio` | via puntatore: `AvLibRegister` |
| `802926e8` | `AvApi_avcodec_close` | 8 | Breve; unica chiamata a `avcodec_close` | `avcodec_close` | via puntatore: `AvLibRegister` |
| `802926f0` | `AvApi_avcodec_find_encoder` | 8 | Breve; unica chiamata a `avcodec_find_encoder` | `avcodec_find_encoder` | `asf_write_header1`, `avfcodec_string` |
| `802926f8` | `AvApi_avcodec_find_encoder_by_name` | 8 | Breve; unica chiamata a `avcodec_find_encoder_by_name` | `avcodec_find_encoder_by_name` | via puntatore: `AvLibRegister` |
| `80292700` | `AvApi_avcodec_find_decoder` | 8 | Breve; unica chiamata a `avcodec_find_decoder` | `avcodec_find_decoder` | `mov_read_stsd`, `avfcodec_string` |
| `80292708` | `AvApi_avcodec_find_decoder_by_name` | 8 | Breve; unica chiamata a `avcodec_find_decoder_by_name` | `avcodec_find_decoder_by_name` | via puntatore: `AvLibRegister` |
| `80292710` | `AvApi_avcodec_get_context_defaults` | 8 | Breve; unica chiamata a `avcodec_get_context_defaults` | `avcodec_get_context_defaults` | `avi_read_header`, `aac_read_header`, `exif_read_header`, `asf_read_header`, `Avf_new_stream` |
| `80292718` | `AvApi_rescale` | 8 | Breve; unica chiamata a `av_rescale` | `av_rescale` | `asf_write_packet`, `img_read_packet` |
| `80292720` | `AvApi_avcodec_register_error_callback` | 8 | Breve; unica chiamata a `avcodec_register_error_callback` | `avcodec_register_error_callback` | via puntatore: `AvLibRegister` |
| `80292728` | `AvApi_avcodec_decoder_mutex_get` | 8 | Breve; unica chiamata a `avcodec_decoder_mutex_get` | `avcodec_decoder_mutex_get` | via puntatore: `AvLibRegister` |
| `80292730` | `AvApi_avcodec_decoder_mutex_put` | 8 | Breve; unica chiamata a `avcodec_decoder_mutex_put` | `avcodec_decoder_mutex_put` | via puntatore: `AvLibRegister` |
| `80292738` | `av_mallocz_ex` | 88 |  | `av_malloc_ex`, `memset` | `Avf_find_stream_info`, `decode_init`, `avcodec_alloc_context`, `avcodec_alloc_frame`, `avcodec_open` +1 |

## Os/Av/utils.c

20 funzioni, da `80292790` a `8029332c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80292790` | `av_fast_realloc` | 108 |  | `av_realloc_ex`, `av_malloc_ex` | `h264z_decode_frame`, `mpeg4z_decode_frame_actual`, `mpeg1z_decode_frame` |
| `802927fc` | `__av_freep` | 56 |  | `av_free_ex` | `MPA_encode_close`, `pcm_encode_close`, `rawz_close_decoder`, `avcodec_open`, `avcodec_close` +1 |
| `80292834` | `register_avcodec` | 52 | Dati: `first_avcodec` | — | `AvApi_register_avcodec` |
| `80292868` | `avcodec_get_context_defaults` | 60 |  | — | `AvApi_avcodec_get_context_defaults`, `avcodec_alloc_context` |
| `802928a4` | `avcodec_alloc_context` | 76 |  | `av_mallocz_ex`, `avcodec_get_context_defaults` | `AvApi_avcodec_alloc_context` |
| `802928f0` | `avcodec_alloc_frame` | 20 | Breve; unica chiamata a `av_mallocz_ex` | `av_mallocz_ex` | `MPA_encode_init`, `pcm_encode_init`, `rawz_init_decoder`, `rawz_init_encoder`, `AvApi_avcodec_alloc_frame` +1 |
| `80292904` | `avcodec_open` | 224 | Chiama tramite puntatore | `av_mallocz_ex`, `__av_freep` | `Avf_find_stream_info`, `AvApi_avcodec_open` |
| `802929e4` | `avcodec_encode_audio` | 56 | Chiama tramite puntatore | — | `AvApi_avcodec_encode_audio` |
| `80292a1c` | `avcodec_encode_video` | 152 | Testi: `Codec is in unusable state, aborting...`. Dati: `avcodec_decoder_usable` | `OsSysHaltEx` | `AvApi_avcodec_encode_video` |
| `80292ab4` | `avcodec_decode_video` | 168 | Testi: `Codec is in unusable state, aborting...`. Dati: `avcodec_decoder_usable` | `OsSysHaltEx` | `Avf_find_stream_info`, `AvApi_avcodec_decode_video` |
| `80292b5c` | `avcodec_decode_audio` | 64 | Chiama tramite puntatore | — | `Avf_find_stream_info`, `AvApi_avcodec_decode_audio` |
| `80292b9c` | `avcodec_close` | 124 | Chiama tramite puntatore | `__av_freep` | `Avf_find_stream_info`, `AvApi_avcodec_close` |
| `80292c18` | `avcodec_find_encoder` | 68 | Dati: `first_avcodec` | — | `AvApi_avcodec_find_encoder`, `avcodec_string` |
| `80292c5c` | `avcodec_find_encoder_by_name` | 116 | Dati: `first_avcodec` | `strcmp` | `AvApi_avcodec_find_encoder_by_name` |
| `80292cd0` | `avcodec_find_decoder` | 68 | Dati: `first_avcodec` | — | `Avf_find_stream_info`, `AvApi_avcodec_find_decoder`, `avcodec_string` |
| `80292d14` | `avcodec_find_decoder_by_name` | 116 | Dati: `first_avcodec` | `strcmp` | `AvApi_avcodec_find_decoder_by_name` |
| `80292d88` | `avcodec_find` | 48 | Dati: `first_avcodec` | — | — |
| `80292db8` | `avcodec_string` | 764 | Testi: `Audio: %s`, `%d channels`, `, %d Hz, %s` +9. Dati: `_libc_data` | `avcodec_find_encoder`, `snprintf`, `sprintf`, `strlen`, `avcodec_find_decoder` +5 | — |
| `802930b4` | `av_reduce` | 632 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `den != 0` | `ff_gcd`, `__divdi3`, `__assfail` | `mpeg4z_encode_picture`, `mpeg4z_encode_init` |
| `8029332c` | `av_rescale` | 524 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `c > 0`, `b >=0` | `__umoddi3`, `__udivdi3`, `__divdi3`, `__assfail` | `AvApi_rescale`, `mpeg4z_encode_picture` |

## Tra Os/Av/utils.c e Os/Av/mpeg4z.c

45 funzioni, da `80293538` a `80296cb4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80293538` | `avcodec_decoder_panic` | 212 | Testi: `Decoder encountered error and needs to close.`, `%s`, `Decoder encountered error and cannot be used unt…`. Dati: `_libc_data`, `avcodec_decoder_usable` | `fprintf` | `h264z_decode_frame`, `aac_decode_frame` |
| `8029360c` | `avcodec_register_error_callback` | 16 |  | — | `AvApi_avcodec_register_error_callback` |
| `8029361c` | `avcodec_decoder_mutex_get` | 108 | Testi: `txDecoderMutex`. Dati: `bFirstTime.0`, `txDecoderMutex` | `_tx_mutex_get`, `_tx_mutex_create` | `AvApi_avcodec_decoder_mutex_get`, `H264DecoderReset`, `H264DecoderInit`, `H264DecodeFrame`, `H264DecoderEnd` |
| `80293688` | `avcodec_decoder_mutex_put` | 12 | Breve; unica chiamata a `_tx_mutex_put`. Dati: `txDecoderMutex` | `_tx_mutex_put` | `AvApi_avcodec_decoder_mutex_put`, `H264DecoderReset`, `H264DecoderInit`, `H264DecodeFrame`, `H264DecoderEnd` |
| `80293694` | `adpcm_encode_init` | 260 | Testi: `ADPCM: codec adpcm_ima_qt unsupported for encodi…` | `avcodec_alloc_frame`, `Printf_B` | in tabella: `adpcm_4xm_encoder`, `adpcm_adx_encoder` |
| `80293798` | `adpcm_encode_close` | 32 | Breve; unica chiamata a `__av_freep` | `__av_freep` | in tabella: `adpcm_4xm_encoder`, `adpcm_adx_encoder` |
| `802937b8` | `adpcm_encode_frame` | 6032 | Dati: `AdaptCoeff1`, `AdaptCoeff2`, `AdaptationTable` +2 | — | in tabella: `adpcm_4xm_encoder`, `adpcm_adx_encoder` |
| `80294f48` | `adpcm_decode_init` | 88 | Testi: `avctx->frame_size = %d` | `Printf_B` | in tabella: `adpcm_4xm_decoder`, `adpcm_adx_decoder` |
| `80294fa0` | `adpcm_decode_frame` | 6708 | Testi: `unused byte should be null !!`, `ERROR: step_index = %i`. Dati: `xa_adpcm_table`, `step_table`, `index_table` +4 | `Printf_B` | in tabella: `adpcm_4xm_decoder`, `adpcm_adx_decoder` |
| `802969d4` | `AvGetCodecAdpcmImaQtEncoder` | 12 | Dati: `adpcm_ima_qt_encoder` | — | via puntatore: `AvLibRegister` |
| `802969e0` | `AvGetCodecAdpcmImaQtDecoder` | 12 | Dati: `adpcm_ima_qt_decoder` | — | via puntatore: `AvLibRegister` |
| `802969ec` | `AvGetCodecAdpcmImaWavEncoder` | 12 | Dati: `adpcm_ima_wav_encoder` | — | via puntatore: `AvLibRegister` |
| `802969f8` | `AvGetCodecAdpcmImaWavDecoder` | 12 | Dati: `adpcm_ima_wav_decoder` | — | via puntatore: `AvLibRegister` |
| `80296a04` | `AvGetCodecAdpcmImaDk3Encoder` | 12 | Dati: `adpcm_ima_dk3_encoder` | — | via puntatore: `AvLibRegister` |
| `80296a10` | `AvGetCodecAdpcmImaDk3Decoder` | 12 | Dati: `adpcm_ima_dk3_decoder` | — | via puntatore: `AvLibRegister` |
| `80296a1c` | `AvGetCodecAdpcmImaDk4Encoder` | 12 | Dati: `adpcm_ima_dk4_encoder` | — | via puntatore: `AvLibRegister` |
| `80296a28` | `AvGetCodecAdpcmImaDk4Decoder` | 12 | Dati: `adpcm_ima_dk4_decoder` | — | via puntatore: `AvLibRegister` |
| `80296a34` | `AvGetCodecAdpcmImaWsEncoder` | 12 | Dati: `adpcm_ima_ws_encoder` | — | via puntatore: `AvLibRegister` |
| `80296a40` | `AvGetCodecAdpcmImaWsDecoder` | 12 | Dati: `adpcm_ima_ws_decoder` | — | via puntatore: `AvLibRegister` |
| `80296a4c` | `AvGetCodecAdpcmImaSmjpegEncoder` | 12 | Dati: `adpcm_ima_smjpeg_encoder` | — | via puntatore: `AvLibRegister` |
| `80296a58` | `AvGetCodecAdpcmImaSmjpegDecoder` | 12 | Dati: `adpcm_ima_smjpeg_decoder` | — | via puntatore: `AvLibRegister` |
| `80296a64` | `AvGetCodecAdpcmMsEncoder` | 12 | Dati: `adpcm_ms_encoder` | — | via puntatore: `AvLibRegister` |
| `80296a70` | `AvGetCodecAdpcmMsDecoder` | 12 | Dati: `adpcm_ms_decoder` | — | via puntatore: `AvLibRegister` |
| `80296a7c` | `AvGetCodecAdpcm4xmEncoder` | 12 | Dati: `adpcm_4xm_encoder` | — | via puntatore: `AvLibRegister` |
| `80296a88` | `AvGetCodecAdpcm4xmDecoder` | 12 | Dati: `adpcm_4xm_decoder` | — | via puntatore: `AvLibRegister` |
| `80296a94` | `AvGetCodecAdpcmXaEncoder` | 12 | Dati: `adpcm_xa_encoder` | — | via puntatore: `AvLibRegister` |
| `80296aa0` | `AvGetCodecAdpcmXaDecoder` | 12 | Dati: `adpcm_xa_decoder` | — | via puntatore: `AvLibRegister` |
| `80296aac` | `AvGetCodecAdpcmAdxEncoder` | 12 | Dati: `adpcm_adx_encoder` | — | via puntatore: `AvLibRegister` |
| `80296ab8` | `AvGetCodecAdpcmAdxDecoder` | 12 | Dati: `adpcm_adx_decoder` | — | via puntatore: `AvLibRegister` |
| `80296ac4` | `AvGetCodecAdpcmEaEncoder` | 12 | Dati: `adpcm_ea_encoder` | — | via puntatore: `AvLibRegister` |
| `80296ad0` | `AvGetCodecAdpcmEaDecoder` | 12 | Dati: `adpcm_ea_decoder` | — | via puntatore: `AvLibRegister` |
| `80296adc` | `AvGetCodecMp2Encoder` | 12 | Dati: `mp2_encoder` | — | via puntatore: `AvLibRegister` |
| `80296ae8` | `AvGetCodecMpeg4zEncoder` | 12 | Dati: `mpeg4z_encoder` | — | via puntatore: `AvLibRegister` |
| `80296af4` | `AvGetCodecPcmH264zEncoder` | 12 | Dati: `h264z_encoder` | — | via puntatore: `AvLibRegister` |
| `80296b00` | `AvGetCodecMpeg1zEncoder` | 12 | Dati: `mpeg1z_encoder` | — | via puntatore: `AvLibRegister` |
| `80296b0c` | `AvGetCodecMp2Decoder` | 12 | Dati: `mp2_decoder` | — | via puntatore: `AvLibRegister` |
| `80296b18` | `AvGetCodecMpeg4zDecoder` | 12 | Dati: `mpeg4z_decoder` | — | via puntatore: `AvLibRegister` |
| `80296b24` | `AvGetCodecJpegzDecoder` | 12 | Dati: `jpegz_decoder` | — | via puntatore: `AvLibRegister` |
| `80296b30` | `AvGetCodecRawzEncoder` | 12 | Dati: `rawz_encoder` | — | via puntatore: `AvLibRegister` |
| `80296b3c` | `AvGetCodecRawzDecoder` | 12 | Dati: `rawz_decoder` | — | via puntatore: `AvLibRegister` |
| `80296b48` | `AvGetCodecH264zDecoder` | 12 | Dati: `h264z_decoder` | — | via puntatore: `AvLibRegister` |
| `80296b54` | `AvGetCodecMpeg1zDecoder` | 12 | Dati: `mpeg1z_decoder` | — | via puntatore: `AvLibRegister` |
| `80296b60` | `ff_mpeg4_stuffing` | 332 | Testi: `n == 32 ¦¦ value < (1U << n)`, `Os/Av/Include/common.h` | `get_bit_count`, `__assfail` | `mpeg4z_encode_vol_header`, `mpeg4z_encode_picture_header`, `mpeg4_encode_skip_frame`, `mpeg4z_encode_init` |
| `80296cac` | `encoder_get_buffer` | 8 | Restituisce sempre 0 | — | via puntatore: `mpeg4z_encode_init` |
| `80296cb4` | `encoder_release_buffer` | 8 |  | — | via puntatore: `mpeg4z_encode_init` |
