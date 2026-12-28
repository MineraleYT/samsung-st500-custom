# Video: funzioni, parte 3 di 6

[Inizio](../README.md) · [Video](README.md) · [precedente](funzioni-02.md) · [successiva](funzioni-04.md)

## Os/Avf/movdec.c

35 funzioni, da `8025baac` a `8025f6b0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8025baac` | `mov_read_ctab` | 236 |  | `avf_realloc_ex`, `get_be32`, `get_be16`, `avf_malloc_ex`, `get_buffer` | in tabella: `mov_default_parse_table` |
| `8025bb98` | `mov_read_hdlr` | 532 |  | `get_byte`, `get_le32`, `get_be32`, `url_fskip` | in tabella: `mov_default_parse_table` |
| `8025bdac` | `mov_mp4_read_descr` | 124 |  | `get_byte` | `mov_read_esds` |
| `8025be28` | `mov_read_esds` | 500 |  | `url_ftell`, `get_be32`, `mov_mp4_read_descr`, `get_be16`, `url_fskip` +4 | in tabella: `mov_default_parse_table` |
| `8025c01c` | `mov_dec_put32` | 32 |  | — | — |
| `8025c03c` | `mov_dec_get32` | 44 |  | — | — |
| `8025c068` | `mov_read_avcc` | 576 |  | `url_ftell`, `get_byte`, `avf_mallocz_ex`, `url_fskip`, `get_be16` +2 | in tabella: `mov_default_parse_table` |
| `8025c2a8` | `mov_read_mdat` | 140 |  | `url_fskip` | `mov_read_wide` |
| `8025c334` | `mov_read_moov` | 92 |  | `mov_read_default` | in tabella: `mov_default_parse_table` |
| `8025c390` | `mov_read_udta` | 216 |  | `avf_malloc_ex`, `get_buffer` | in tabella: `mov_default_parse_table` |
| `8025c468` | `mov_read_skip` | 152 |  | `avf_malloc_ex`, `get_buffer` | in tabella: `mov_default_parse_table` |
| `8025c500` | `mov_read_mdhd` | 164 |  | `get_byte`, `get_be32`, `get_be16` | in tabella: `mov_default_parse_table` |
| `8025c5a4` | `mov_read_mvhd` | 264 |  | `get_byte`, `get_be32`, `get_be16`, `url_fskip` | in tabella: `mov_default_parse_table` |
| `8025c6ac` | `mov_read_smi` | 228 | Testi: `SVQ3` | `__avf_freep`, `get_buffer`, `url_fskip`, `avf_mallocz_ex` | in tabella: `mov_default_parse_table` |
| `8025c790` | `mov_read_stco` | 332 |  | `get_byte`, `get_be32`, `avf_malloc_ex`, `Printf_B` | in tabella: `mov_default_parse_table` |
| `8025c8dc` | `mov_read_stsd` | 1884 | Testi: `CODECID %d  %d  %.4s`. Dati: `mov_audio_tags`, `mov_video_tags`, `sample_rates.0` | `get_byte`, `get_be32`, `url_ftell`, `mov_read_default`, `get_le32` +8 | in tabella: `mov_default_parse_table` |
| `8025d038` | `mov_read_stsc` | 316 |  | `get_byte`, `get_be32`, `avf_malloc_ex`, `__avf_freep` | in tabella: `mov_default_parse_table` |
| `8025d174` | `mov_read_stsz` | 348 |  | `get_byte`, `get_be32`, `avf_malloc_ex` | in tabella: `mov_default_parse_table` |
| `8025d2d0` | `mov_read_stts` | 968 |  | `get_byte`, `get_be32`, `avf_malloc_ex`, `__divdi3`, `__avf_freep` | in tabella: `mov_default_parse_table` |
| `8025d698` | `mov_read_trak` | 296 |  | `Avf_new_stream`, `avf_mallocz_ex`, `__divdi3`, `mov_read_default`, `__avf_freep` | in tabella: `mov_default_parse_table` |
| `8025d7c0` | `mov_read_tkhd` | 392 |  | `get_byte`, `get_be32`, `__divdi3`, `get_be16`, `url_fskip` | in tabella: `mov_default_parse_table` |
| `8025d948` | `mov_read_stss` | 284 |  | `get_byte`, `get_be32`, `avf_malloc_ex` | in tabella: `mov_default_parse_table` |
| `8025da64` | `mov_read_wide` | 284 |  | `get_be32`, `url_fskip`, `get_le32`, `mov_read_mdat` | in tabella: `mov_default_parse_table` |
| `8025db80` | `mov_read_uuid` | 1100 |  | `get_be32`, `url_fskip`, `get_buffer`, `get_be16`, `get_byte` | in tabella: `mov_default_parse_table` |
| `8025dfcc` | `mov_read_ftyp` | 184 |  | `url_fskip`, `get_buffer` | in tabella: `mov_default_parse_table` |
| `8025e084` | `mov_probe` | 400 | Testi: `tag %X` | `Printf_B` | in tabella: `mov_iformat` |
| `8025e214` | `mov_read_drop_audio` | 12 | Restituisce `bDropAudioOnPlayback` | — | `mov_read_header` |
| `8025e220` | `mov_read_header` | 884 | Testi: `mov: header not found !!! (err:%d, moov:%d, mdat…`. Dati: `mov_default_parse_table`, `_libc_data` | `memset`, `mov_read_default`, `url_ftell`, `fprintf`, `url_fileno` +4 | in tabella: `mov_iformat` |
| `8025e594` | `mov_is_key_frame` | 256 |  | — | `mov_read_packet` |
| `8025e694` | `mov_read_packet` | 1728 | Testi: `skipping non-ffmpeg stream`, `skipping meta`, `frame rate == 0 for stream number %d` | `Avf_url_fseek`, `av_new_packet`, `memcpy`, `get_buffer`, `__avf_freep` +4 | in tabella: `mov_iformat` |
| `8025ed54` | `mov_read_close` | 340 |  | `__avf_freep` | in tabella: `mov_iformat` |
| `8025eea8` | `mov_read_seek` | 1268 |  | `__divdi3`, `Avf_url_fseek` | `mov_read_seek_key` |
| `8025f39c` | `mov_read_seek_key` | 440 | Testi: `usupported option !` | `Printf_B`, `__divdi3`, `mov_read_seek` | in tabella: `mov_iformat` |
| `8025f554` | `mov_read_text_stream` | 348 |  | `memset`, `Avf_url_fseek`, `get_buffer`, `avf_mallocz_ex`, `memcpy` | in tabella: `mov_iformat` |
| `8025f6b0` | `aac_read_header` | 184 |  | `avf_mallocz_ex`, `AvApi_avcodec_get_context_defaults` | in tabella: `aac_iformat` |

## Tra Os/Avf/movdec.c e Os/Avf/exif.c

4 funzioni, da `8025f768` a `8025f808`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8025f768` | `aac_read_packet` | 104 |  | `av_new_packet`, `get_buffer` | in tabella: `aac_iformat` |
| `8025f7d0` | `aac_read_close` | 8 | Restituisce sempre 0 | — | in tabella: `aac_iformat` |
| `8025f7d8` | `Avf_movdec_init` | 48 | Breve; unica chiamata a `av_register_input_format`. Dati: `mov_iformat`, `aac_iformat` | `av_register_input_format` | `AvfApi_movdec_init` |
| `8025f808` | `mov_set_drop_audio` | 12 | Imposta `bDropAudioOnPlayback` | — | — |

## Os/Avf/exif.c

1 funzioni, da `8025f814` a `8025f814`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8025f814` | `exif_read_header` | 124 |  | `avf_mallocz_ex`, `AvApi_avcodec_get_context_defaults` | in tabella: `exif_decode` |

## Tra Os/Avf/exif.c e Os/Avf/asf.c

21 funzioni, da `8025f890` a `80262438`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8025f890` | `exif_read_packet` | 216 |  | `url_ftell`, `Avf_url_fseek`, `av_new_packet`, `get_buffer`, `Avf_free_packet` | in tabella: `exif_decode` |
| `8025f968` | `exif_probe` | 80 |  | — | in tabella: `exif_decode` |
| `8025f9b8` | `exif_read_close` | 8 | Restituisce sempre 0 | — | in tabella: `exif_decode` |
| `8025f9c0` | `exif_read_seek` | 8 | Restituisce sempre 0 | — | in tabella: `exif_decode` |
| `8025f9c8` | `Avf_exif_init` | 36 | Breve; unica chiamata a `av_register_input_format`. Dati: `exif_decode` | `av_register_input_format` | `AvfApi_exif_init` |
| `8025f9ec` | `strptime_internal` | 6096 | Testi: `%Y-%m-%d`, `%H:%M`, `%H:%M:%S` +3. Dati: `_ctype`, `__mon_yday`, `weekday_name` +3 | `strlen`, `strncasecmp`, `localtime` | `strptime` |
| `802611bc` | `strptime` | 44 | Breve; unica chiamata a `strptime_internal` | `strptime_internal` | `parse_date` |
| `802611e8` | `AvfLibRegister` | 916 | Dati: `g_pfnAv_new_stream`, `g_pfnAvienc_init`, `g_pfnAvidec_init` +54 | — | `RegisterAvf` |
| `8026157c` | `strstart` | 68 |  | — | `file_open` |
| `802615c0` | `stristart` | 160 |  | `toupper` | — |
| `80261660` | `pstrcpy` | 64 |  | — | `pstrcat`, `url_get_filename`, `Avf_open_input_file`, `url_split` |
| `802616a0` | `pstrcat` | 120 |  | `strlen`, `pstrcpy` | — |
| `80261718` | `put_guid` | 120 |  | `put_le32`, `put_le16`, `put_byte` | `put_header`, `asf_write_header1`, `asf_write_trailer` |
| `80261790` | `put_str16_nolen` | 80 |  | `put_le16` | `asf_write_header1` |
| `802617e0` | `put_header` | 108 |  | `url_ftell`, `put_guid`, `put_le64` | `asf_write_header1` |
| `8026184c` | `end_header` | 160 |  | `url_ftell`, `Avf_url_fseek`, `put_le64` | `asf_write_header1` |
| `802618ec` | `put_chunk` | 136 |  | `put_le16`, `put_le32` | `asf_write_header1`, `flush_packet`, `asf_write_trailer` |
| `80261974` | `asf_write_header1` | 2404 | Dati: `asf_header`, `file_header`, `head1_guid` +11 | `put_guid`, `put_le64`, `put_le32`, `put_byte`, `url_ftell` +11 | `asf_write_header`, `asf_write_trailer` |
| `802622d8` | `asf_write_header` | 336 | Dati: `last_video_pts` | `av_set_pts_info`, `asf_write_header1`, `put_flush_packet`, `init_put_byte` | `asf_write_stream_header` |
| `80262428` | `asf_write_stream_header` | 16 | Breve; unica chiamata a `asf_write_header` | `asf_write_header` | in tabella: `asf_stream_oformat` |
| `80262438` | `flush_packet` | 488 |  | `put_byte`, `put_le16`, `put_le32`, `memset`, `put_buffer` +3 | `asf_write_packet`, `asf_write_trailer` |

## Os/Avf/asf.c

19 funzioni, da `80262620` a `802652bc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80262620` | `asf_write_packet` | 1036 | Dati: `last_video_pts` | `AvApi_rescale`, `put_byte`, `put_le32`, `put_le16`, `avf_realloc_ex` +3 | in tabella: `asf_oformat`, `asf_stream_oformat` |
| `80262a2c` | `asf_write_trailer` | 620 | Dati: `index_guid`, `my_guid` | `flush_packet`, `put_flush_packet_end`, `url_fileno`, `url_filesize`, `Avf_url_fseek` +8 | in tabella: `asf_oformat`, `asf_stream_oformat` |
| `80262c98` | `asf_estimate_trailer_size` | 24 |  | — | in tabella: `asf_oformat` |
| `80262cb0` | `get_guid` | 116 |  | `get_le32`, `get_le16`, `get_byte` | `get_simple_index`, `asf_read_header` |
| `80262d24` | `get_str16_nolen` | 132 |  | `get_le16` | `asf_read_header` |
| `80262da8` | `asf_probe` | 192 | Dati: `asf_header` | `memcmp` | in tabella: `asf_iformat` |
| `80262e68` | `get_simple_index` | 616 | Testi: `ASF WARNING: file is possibly corrupted`. Dati: `index_guid`, `mpa_huffcodes_15` | `url_ftell`, `Avf_url_fseek`, `get_guid`, `memcmp`, `get_le64` +5 | `asf_read_header` |
| `802630d0` | `asf_get_packet` | 784 | Testi: `ff asf bad header %x  at:%Ld`, `ff asf bad non zero` | `url_ftell`, `get_byte`, `get_le16`, `get_le32`, `url_feof` +1 | `asf_read_packet`, `asf_read_seek`, `asf_get_next_entry` |
| `802633e0` | `asf_read_packet` | 1796 | Testi: `ff asf parser skips: %d - %d     o:%d - %d    %d…`, `ff asf parser skiping %db`, `ff asf skip %d  %d`. Dati: `mpa_huffbits_13` | `get_byte`, `url_fskip`, `asf_get_packet`, `url_feof`, `Printf_B` +8 | `asf_read_header` |
| `80263ae4` | `asf_read_close` | 204 | Dati: `asf_actual_max_table_size` | `avf_free_ex` | in tabella: `asf_iformat` |
| `80263bb0` | `asf_read_seek` | 1332 | Testi: `startcode: %3X`, `picture`, `ict_type != B_TYPE` +7 | `__divdi3`, `url_ftell`, `Avf_url_fseek`, `asf_get_packet`, `get_byte` +4 | `asf_read_header`, `asf_read_seek_key` |
| `802640e4` | `asf_read_header` | 2324 | Dati: `asf_header`, `file_header`, `stream_header` +5 | `get_simple_index`, `av_set_pts_info`, `get_guid`, `memcmp`, `get_le64` +18 | in tabella: `asf_iformat` |
| `802649f8` | `asf_get_cur_entry` | 92 |  | — | `asf_find_current_location` |
| `80264a54` | `asf_read_seek_key` | 192 | Testi: `usupported option !` | `Printf_B`, `asf_read_seek` | `asf_build_local_index_table` |
| `80264b14` | `asf_restore_context` | 108 |  | `Avf_url_fseek` | `asf_build_local_index_table`, `asf_find_current_location`, `asf_read_seek_key1` |
| `80264b80` | `asf_store_context` | 80 |  | — | `asf_build_local_index_table`, `asf_find_current_location` |
| `80264bd0` | `asf_get_next_entry` | 1044 |  | `url_fskip`, `url_ftell`, `asf_get_packet`, `url_feof`, `get_byte` +3 | `asf_build_local_index_table`, `asf_find_current_location` |
| `80264fe4` | `asf_build_local_index_table` | 728 | Dati: `asf_actual_max_table_size` | `asf_read_seek_key`, `url_ftell`, `asf_restore_context`, `asf_get_next_entry`, `asf_store_context` +3 | `asf_find_current_location`, `asf_read_seek_key1` |
| `802652bc` | `asf_find_current_location` | 424 | Dati: `direction.0` | `url_ftell`, `asf_store_context`, `asf_restore_context`, `asf_get_next_entry`, `asf_build_local_index_table` +2 | `asf_read_seek_key1` |

## Tra Os/Avf/asf.c e Os/Avf/avienc.c

14 funzioni, da `80265464` a `80266570`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80265464` | `asf_read_seek_key1` | 568 | Testi: `unsupported option !` | `Printf_B`, `asf_find_current_location`, `asf_restore_context`, `asf_build_local_index_table` | in tabella: `asf_iformat` |
| `8026569c` | `Avf_asf_init` | 72 | Dati: `wmv_oformat`, `asf_iformat`, `asf_oformat` +1 | `av_register_output_format`, `av_register_input_format` | `AvfApi_asf_init` |
| `802656e4` | `start_tag` | 52 |  | `put_tag`, `put_le32`, `url_ftell` | `avi_start_new_riff`, `avi_write_header`, `avi_write_idx1`, `wav_write_header` |
| `80265718` | `end_tag` | 144 |  | `url_ftell`, `Avf_url_fseek`, `put_le32` | `avi_write_header`, `avi_write_idx1`, `avi_write_packet`, `avi_write_trailer`, `wav_write_header` +1 |
| `802657a8` | `codec_get_tag` | 52 |  | — | `asf_write_header1`, `codec_get_bmp_tag`, `put_wav_header` |
| `802657dc` | `codec_get_id` | 40 |  | — | `avi_read_header`, `mov_read_stsd`, `asf_read_header`, `wav_codec_get_id` |
| `80265804` | `codec_get_bmp_tag` | 16 | Breve; unica chiamata a `codec_get_tag`. Dati: `codec_bmp_tags` | `codec_get_tag` | `avi_write_header` |
| `80265814` | `put_bmp_header` | 476 |  | `put_le32`, `put_le16`, `put_buffer`, `put_byte` | `asf_write_header1`, `avi_write_header` |
| `802659f0` | `parse_specific_params` | 148 | Dati: `ConvertTableTagTofccHandler` | — | `avi_write_header`, `avi_write_idx1` |
| `80265a84` | `avi_start_new_riff` | 164 | Testi: `RIFF`, `LIST` | `start_tag`, `put_tag` | `avi_write_header`, `avi_write_packet` |
| `80265b28` | `avi_stream2fourcc` | 76 |  | — | `avi_write_ix`, `avi_write_idx1`, `avi_write_packet` |
| `80265b74` | `avi_write_header` | 1864 | Testi: `AVI`, `hdrl`, `avih` +5. Dati: `first_packet_position`, `mpa_huffcodes_13`, `ConvertTableTagTofccHandler` +2 | `avi_start_new_riff`, `put_tag`, `put_le32`, `__divdi3`, `url_ftell` +11 | in tabella: `avi_oformat` |
| `802662bc` | `avi_write_ix` | 692 | Testi: `ix00`. Dati: `first_packet_position` | `avi_stream2fourcc`, `url_ftell`, `put_tag`, `put_le32`, `put_le16` +5 | `avi_write_packet`, `avi_write_trailer` |
| `80266570` | `avi_write_idx1` | 764 | Testi: `idx1`. Dati: `first_packet_position` | `start_tag`, `avi_stream2fourcc`, `put_tag`, `put_le32`, `end_tag` +3 | `avi_write_packet`, `avi_write_trailer` |

## Os/Avf/avienc.c

2 funzioni, da `8026686c` a `80266bc0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8026686c` | `avi_write_packet` | 852 | Testi: `AVIX`, `movi`. Dati: `first_packet_position` | `url_ftell`, `avi_write_ix`, `end_tag`, `avi_start_new_riff`, `avi_stream2fourcc` +7 | in tabella: `avi_oformat` |
| `80266bc0` | `avi_write_trailer` | 624 | Testi: `LIST` | `put_flush_packet_end`, `url_fileno`, `url_filesize`, `Avf_url_fseek`, `avi_write_ix` +7 | in tabella: `avi_oformat` |

## Tra Os/Avf/avienc.c e Os/Avf/movenc.c

27 funzioni, da `80266e30` a `8026ad90`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80266e30` | `avi_estimate_trailer_size` | 16 |  | — | in tabella: `avi_oformat` |
| `80266e40` | `Avf_avienc_init` | 36 | Breve; unica chiamata a `av_register_output_format`. Dati: `avi_oformat` | `av_register_output_format` | `AvfApi_avienc_init` |
| `80266e64` | `Avf_ModifyDefaultTag` | 44 | Dati: `codec_bmp_tags` | — | `StillMpeg4Main` |
| `80266e90` | `mov_set_vprf_frame_rate` | 16 | Dati: `s_vprf_frame_rate_value` | — | — |
| `80266ea0` | `updateSize` | 148 |  | `url_ftell`, `Avf_url_fseek`, `put_be32` | `mov_write_stco_tag`, `mov_write_stsz_tag`, `mov_write_stsc_tag`, `mov_write_cslg_tag`, `mov_write_ctts_tag` +9 |
| `80266f34` | `mov_write_stco_tag` | 228 | Testi: `stco` | `url_ftell`, `put_be32`, `put_tag`, `updateSize` | `mov_write_stbl_tag` |
| `80267018` | `mov_write_stsz_tag` | 572 | Testi: `stsz` | `url_ftell`, `put_be32`, `put_tag`, `updateSize` | `mov_write_stbl_tag` |
| `80267254` | `mov_write_stsc_tag` | 512 | Testi: `stsc` | `url_ftell`, `put_be32`, `put_tag`, `Avf_url_fseek`, `updateSize` | `mov_write_stbl_tag` |
| `80267454` | `mov_write_cslg_tag` | 180 | Testi: `cslg` | `url_ftell`, `put_be32`, `put_tag`, `updateSize` | `mov_write_stbl_tag` |
| `80267508` | `mov_write_ctts_tag` | 764 | Testi: `ctts` | `url_ftell`, `put_be32`, `put_tag`, `updateSize`, `Avf_url_fseek` | `mov_write_stbl_tag` |
| `80267804` | `mov_write_sdtp_tag` | 220 | Testi: `sdtp` | `url_ftell`, `put_be32`, `put_tag`, `put_byte`, `updateSize` | `mov_write_stbl_tag` |
| `802678e0` | `mov_enc_put32` | 32 |  | — | — |
| `80267900` | `mov_enc_get32` | 44 |  | — | — |
| `8026792c` | `h264_find_startcode` | 92 |  | — | `mov_write_packet` |
| `80267988` | `descrLength` | 56 |  | — | `mov_write_esds_tag` |
| `802679c0` | `putDescr` | 220 |  | `put_byte` | `mov_write_esds_tag` |
| `80267a9c` | `mov_write_esds_tag` | 848 | Testi: `esds`, `mp4` | `descrLength`, `url_ftell`, `put_be32`, `put_tag`, `putDescr` +5 | `mov_write_stbl_tag` |
| `80267dec` | `mov_write_stss_tag_ex` | 600 | Testi: `stss`. Dati: `atom` | `url_ftell`, `put_be32`, `put_tag`, `Avf_url_fseek`, `updateSize` | `mov_write_stbl_tag` |
| `80268044` | `mov_write_stbl_tag` | 4536 | Testi: `mp4`, `stbl`, `stsd` +30 | `url_ftell`, `strcmp`, `put_be32`, `put_tag`, `updateSize` +17 | `mov_write_trak_tag` |
| `802691fc` | `mov_write_uuid_usmt` | 540 | Testi: `uuid`, `USMT`, `MTDF` +1 | `url_ftell`, `put_be32`, `put_tag`, `updateSize`, `put_be16` | `mov_write_trak_tag` |
| `80269418` | `mov_write_trak_tag` | 3844 | Testi: `trak`, `tkhd`, `mp4` +27. Dati: `mpa_huffcodes_12`, `mpa_huffbits_13` | `url_ftell`, `put_be32`, `put_tag`, `strcmp`, `__divdi3` +8 | `mov_write_trailer` |
| `8026a31c` | `mov_write_mdat_tag` | 88 | Testi: `mdat` | `url_ftell`, `put_be32`, `put_tag` | `mov_write_packet` |
| `8026a374` | `mov_write_ftyp_tag` | 396 | Testi: `ftyp`, `MSNV`, `mp4` +5 | `url_ftell`, `put_be32`, `put_tag`, `strcmp`, `updateSize` | `mov_write_header` |
| `8026a500` | `mov_write_header` | 1884 | Testi: `3gp`, `mp4`, `ERROR: mov_write_uuid_prof_tag: Invalid input da…` +8. Dati: `si_P_frame_num`, `s_vprf_frame_rate_value` | `strcmp`, `put_flush_packet`, `mov_write_ftyp_tag`, `url_ftell`, `Printf_B` +5 | in tabella: `_3gp_oformat`, `mov_oformat` |
| `8026ac5c` | `mov_estimate_trailer_size` | 148 |  | — | in tabella: `mov_oformat`, `mp4_oformat` |
| `8026acf0` | `mov_set_parameters` | 160 | Dati: `atom`, `fnMovSkipAtomCb` | — | in tabella: `mov_oformat` |
| `8026ad90` | `mov_seek_last_chunk_end_pos` | 360 |  | `put_flush_packet_end`, `Avf_url_fseek` | `mov_write_packet`, `mov_write_trailer` |

## Os/Avf/movenc.c

8 funzioni, da `8026aef8` a `8026d894`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8026aef8` | `mov_write_packet` | 2704 | Testi: `mp4`. Dati: `ff_golomb_vlc_len`, `ff_ue_golomb_vlc_code`, `si_P_frame_num` +2 | `strcmp`, `avf_malloc_ex`, `put_buffer`, `avf_free_ex`, `Avf_url_fseek` +10 | in tabella: `_3gp_oformat`, `mov_oformat` |
| `8026b988` | `mov_write_audio_mute_end` | 640 |  | `put_flush_packet_end`, `Avf_url_fseek`, `put_byte`, `OsSysHaltEx` | `mov_write_trailer` |
| `8026bc08` | `mov_write_trailer` | 5472 | Testi: `moov`, `mvhd`, `free` +14. Dati: `fnMovSkipAtomCb`, `mpa_huffbits_13`, `mpa_huffcodes_12` | `url_ftell`, `avf_free_ex`, `put_flush_packet_end`, `Avf_url_fseek`, `url_fileno` +21 | in tabella: `_3gp_oformat`, `mov_oformat` |
| `8026d168` | `mov_parse_private_context` | 1140 |  | `avf_malloc_ex`, `memcpy`, `Printf_B` | in tabella: `mov_oformat` |
| `8026d5dc` | `mov_delete_packet` | 292 |  | — | in tabella: `mov_oformat` |
| `8026d700` | `mov_add_stream` | 264 | Testi: `Streams number inconsistency!!!` | `Printf_B` | in tabella: `mov_oformat` |
| `8026d808` | `mov_video_to_text` | 140 |  | — | in tabella: `mov_oformat` |
| `8026d894` | `mov_read_text_stream` | 408 |  | `memset`, `Avf_url_fseek`, `get_buffer`, `avf_mallocz_ex`, `memcpy` | in tabella: `mov_oformat` |

## Tra Os/Avf/movenc.c e Os/Avf/img.c

10 funzioni, da `8026da2c` a `8026dc50`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8026da2c` | `Avf_movenc_init` | 60 | Dati: `mov_oformat`, `_3gp_oformat`, `mp4_oformat` | `av_register_output_format` | `AvfApi_movenc_init` |
| `8026da68` | `mpjpeg_write_header` | 100 | Testi: `ffserver`, `--%s` | `snprintf`, `strlen`, `put_buffer`, `put_flush_packet` | in tabella: `mpjpeg_format` |
| `8026dacc` | `mpjpeg_write_packet` | 184 | Testi: `Content-type: image/jpeg`, `ffserver`, `--%s` | `snprintf`, `strlen`, `put_buffer`, `put_flush_packet` | in tabella: `mpjpeg_format` |
| `8026db84` | `mpjpeg_write_trailer` | 8 | Restituisce sempre 0 | — | in tabella: `mpjpeg_format` |
| `8026db8c` | `single_jpeg_write_header` | 8 | Restituisce sempre 0 | — | in tabella: `single_jpeg_format` |
| `8026db94` | `single_jpeg_write_packet` | 60 |  | `put_buffer`, `put_flush_packet` | in tabella: `single_jpeg_format` |
| `8026dbd0` | `single_jpeg_write_trailer` | 8 | Restituisce sempre 0 | — | in tabella: `single_jpeg_format` |
| `8026dbd8` | `Avf_jpeg_init` | 48 | Breve; unica chiamata a `av_register_output_format`. Dati: `mpjpeg_format`, `single_jpeg_format` | `av_register_output_format` | `AvfApi_jpeg_init` |
| `8026dc08` | `image_probe` | 72 |  | `filename_number_test`, `guess_image_format` | in tabella: `image_iformat` |
| `8026dc50` | `read_header_alloc_cb` | 32 |  | — | via puntatore: `img_read_header` |

## Os/Avf/img.c

1 funzioni, da `8026dc70` a `8026dc70`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8026dc70` | `img_read_header` | 640 |  | `Avf_new_stream`, `strcpy`, `get_frame_filename`, `Avf_url_fopen`, `avf_free_ex` +5 | in tabella: `image_iformat`, `imagepipe_iformat` |

## Tra Os/Avf/img.c e Os/Avf/aviobuf.c

49 funzioni, da `8026def0` a `8026f484`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8026def0` | `read_packet_alloc_cb` | 100 |  | `Avf_avpicture_fill` | via puntatore: `img_read_packet` |
| `8026df54` | `img_read_packet` | 412 |  | `get_frame_filename`, `Avf_url_fopen`, `av_new_packet`, `av_read_image`, `AvApi_rescale` +4 | in tabella: `image_iformat`, `imagepipe_iformat` |
| `8026e0f0` | `img_read_close` | 8 | Restituisce sempre 0 | — | in tabella: `image_iformat`, `imagepipe_iformat` |
| `8026e0f8` | `img_set_parameters` | 196 |  | `guess_image_format` | in tabella: `image_oformat`, `imagepipe_oformat` |
| `8026e1bc` | `img_write_header` | 88 |  | `strcpy` | in tabella: `image_oformat`, `imagepipe_oformat` |
| `8026e214` | `img_write_packet` | 320 |  | `av_write_image`, `Avf_url_fclose`, `get_frame_filename`, `Avf_url_fopen` | in tabella: `image_oformat`, `imagepipe_oformat` |
| `8026e354` | `img_write_trailer` | 8 | Restituisce sempre 0 | — | in tabella: `image_oformat`, `imagepipe_oformat` |
| `8026e35c` | `Avf_img_init` | 72 | Dati: `image_iformat`, `image_oformat`, `imagepipe_iformat` +1 | `av_register_input_format`, `av_register_output_format` | `AvfApi_img_init` |
| `8026e3a4` | `yuv_read` | 448 | Dati: `sizes` | `url_fileno`, `url_seek`, `url_get_filename`, `strrchr`, `get_buffer` +2 | in tabella: `yuv_image_format` |
| `8026e564` | `yuv_write` | 392 | Dati: `ext.0` | `url_fileno`, `url_get_filename`, `strrchr`, `Avf_url_fopen`, `put_buffer` +2 | in tabella: `yuv_image_format` |
| `8026e6ec` | `yuv_probe` | 48 | Breve; unica chiamata a `match_ext` | `match_ext` | in tabella: `yuv_image_format` |
| `8026e71c` | `Avf_AVGetYuvImageFormat` | 12 | Dati: `yuv_image_format` | — | `AvfApi_AVGetYuvImageFormat` |
| `8026e728` | `AvfApi_avcodec_init` | 8 | Restituisce sempre 1 | — | in tabella: `sSectionInit` |
| `8026e730` | `init_put_byte` | 176 |  | — | `asf_write_header`, `flush_packet`, `url_fdopen`, `url_open_buf`, `url_open_dyn_buf_internal` |
| `8026e7e0` | `flush_buffer` | 264 | Chiama tramite puntatore | `url_get_max_packet_size` | `put_byte`, `put_buffer`, `put_flush_packet`, `put_flush_packet_end`, `Avf_url_fseek` |
| `8026e8e8` | `put_byte` | 48 |  | `flush_buffer` | `put_guid`, `asf_write_header1`, `flush_packet`, `asf_write_packet`, `put_bmp_header` +17 |
| `8026e918` | `put_buffer` | 164 |  | `memcpy`, `flush_buffer` | `flush_packet`, `asf_write_packet`, `put_bmp_header`, `avi_write_packet`, `mov_write_esds_tag` +15 |
| `8026e9bc` | `put_flush_packet` | 44 | Breve; unica chiamata a `flush_buffer` | `flush_buffer` | `asf_write_header`, `flush_packet`, `avi_write_header`, `avi_write_ix`, `avi_write_packet` +10 |
| `8026e9e8` | `put_flush_packet_end` | 44 | Breve; unica chiamata a `flush_buffer` | `flush_buffer` | `asf_write_trailer`, `avi_write_trailer`, `mov_seek_last_chunk_end_pos`, `mov_write_audio_mute_end`, `mov_write_trailer` +4 |
| `8026ea14` | `url_fileno` | 8 |  | — | `mov_read_header`, `asf_write_trailer`, `avi_write_trailer`, `mov_write_trailer`, `yuv_read` +3 |
| `8026ea1c` | `Avf_url_fseek` | 680 | Chiama tramite puntatore | `flush_buffer` | `avi_read_header`, `avi_read_seek`, `avi_read_seek_key`, `mov_read_default`, `mov_read_stsd` +42 |
| `8026ecc4` | `Avf_url_fseek_end` | 64 |  | `url_fileno`, `url_filesize`, `Avf_url_fseek` | — |
| `8026ed04` | `url_fskip` | 32 | Breve; unica chiamata a `Avf_url_fseek` | `Avf_url_fseek` | `avi_read_header`, `avi_read_packet`, `mov_read_leaf`, `mov_read_default`, `mov_read_hdlr` +18 |
| `8026ed24` | `url_ftell` | 40 | Breve; unica chiamata a `Avf_url_fseek` | `Avf_url_fseek` | `get_riff`, `avi_read_header`, `avi_read_packet`, `mov_read_esds`, `mov_read_avcc` +43 |
| `8026ed4c` | `url_feof` | 8 |  | — | `avi_read_header`, `avi_read_packet`, `mov_read_default`, `asf_get_packet`, `asf_read_packet` +6 |
| `8026ed54` | `put_le32` | 80 |  | `put_byte` | `put_guid`, `put_chunk`, `asf_write_header1`, `flush_packet`, `asf_write_packet` +16 |
| `8026eda4` | `put_be32` | 84 |  | `put_byte` | `updateSize`, `mov_write_stco_tag`, `mov_write_stsz_tag`, `mov_write_stsc_tag`, `mov_write_cslg_tag` +14 |
| `8026edf8` | `put_be64` | 72 |  | `put_be32` | `mov_write_stbl_tag`, `mov_write_trailer`, `put_be64_double` |
| `8026ee40` | `put_be64_double` | 8 | Breve; unica chiamata a `put_be64` | `put_be64` | — |
| `8026ee48` | `put_strz` | 88 |  | `strlen`, `put_buffer`, `put_byte` | — |
| `8026eea0` | `put_le64` | 72 |  | `put_le32` | `put_header`, `end_header`, `asf_write_header1`, `asf_write_trailer`, `avi_write_ix` |
| `8026eee8` | `put_le16` | 56 |  | `put_byte` | `put_guid`, `put_str16_nolen`, `put_chunk`, `asf_write_header1`, `flush_packet` +8 |
| `8026ef20` | `put_be16` | 60 |  | `put_byte` | `mov_write_esds_tag`, `mov_write_stbl_tag`, `mov_write_uuid_usmt`, `mov_write_trak_tag`, `mov_write_header` +2 |
| `8026ef5c` | `put_tag` | 72 |  | `put_byte` | `start_tag`, `avi_start_new_riff`, `avi_write_header`, `avi_write_ix`, `avi_write_idx1` +17 |
| `8026efa4` | `fill_buffer` | 156 | Chiama tramite puntatore | — | `get_byte`, `url_fgetc`, `get_buffer` |
| `8026f040` | `get_byte` | 108 |  | `fill_buffer` | `avi_read_header`, `avi_read_packet`, `mov_read_hdlr`, `mov_mp4_read_descr`, `mov_read_esds` +24 |
| `8026f0ac` | `url_fgetc` | 108 |  | `fill_buffer` | `url_fgets` |
| `8026f118` | `get_buffer` | 188 |  | `fill_buffer`, `memcpy` | `get_index`, `avi_read_header`, `avi_read_packet`, `mov_read_ctab`, `mov_read_esds` +27 |
| `8026f1d4` | `get_le16` | 64 |  | `get_byte` | `avi_read_header`, `get_guid`, `get_str16_nolen`, `get_simple_index`, `asf_get_packet` +5 |
| `8026f214` | `get_le32` | 96 |  | `get_byte` | `get_riff`, `get_index`, `avi_read_header`, `avi_read_packet`, `mov_read_default` +14 |
| `8026f274` | `get_le64` | 92 |  | `get_le32` | `get_simple_index`, `asf_read_header` |
| `8026f2d0` | `get_be16` | 60 |  | `get_byte` | `mov_read_ctab`, `mov_read_esds`, `mov_read_avcc`, `mov_read_mdhd`, `mov_read_mvhd` +5 |
| `8026f30c` | `get_be32` | 92 |  | `get_byte` | `mov_read_default`, `mov_read_ctab`, `mov_read_hdlr`, `mov_read_esds`, `mov_read_mdhd` +11 |
| `8026f368` | `get_be64` | 88 |  | `get_be32` | `mov_read_default`, `get_be64_double` |
| `8026f3c0` | `get_be64_double` | 28 | Breve; unica chiamata a `get_be64` | `get_be64` | — |
| `8026f3dc` | `get_strz` | 152 |  | `get_byte` | — |
| `8026f474` | `url_write_packet` | 8 | Breve; unica chiamata a `url_write` | `url_write` | via puntatore: `url_fdopen` |
| `8026f47c` | `url_read_packet` | 8 | Breve; unica chiamata a `url_read` | `url_read` | via puntatore: `url_fdopen` |
| `8026f484` | `url_seek_packet` | 8 | Breve; unica chiamata a `url_seek` | `url_seek` | via puntatore: `url_fdopen` |

## Os/Avf/aviobuf.c

16 funzioni, da `8026f48c` a `8026fb74`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8026f48c` | `url_fdopen` | 264 |  | `url_get_max_packet_size`, `avf_malloc_ex`, `init_put_byte`, `avf_free_ex` | `Avf_url_fopen` |
| `8026f594` | `url_setbufsize` | 152 |  | `avf_malloc_ex`, `avf_free_ex` | `Avf_open_input_file` |
| `8026f62c` | `Avf_url_fopen` | 144 |  | `url_open`, `url_fdopen`, `url_seek`, `url_close` | `img_read_header`, `img_read_packet`, `img_write_packet`, `yuv_read`, `yuv_write` +2 |
| `8026f6bc` | `url_close_buf` | 48 | Breve; unica chiamata a `put_flush_packet_end` | `put_flush_packet_end` | `Avf_url_fclose` |
| `8026f6ec` | `Avf_url_fclose` | 88 |  | `url_close_buf`, `av_free_ex`, `memset`, `url_close` | `img_read_header`, `img_read_packet`, `img_write_packet`, `yuv_read`, `yuv_write` +3 |
| `8026f744` | `url_fprintf` | 100 |  | `vsnprintf`, `strlen`, `put_buffer` | — |
| `8026f7a8` | `url_fgets` | 216 |  | `url_fgetc` | — |
| `8026f880` | `url_fget_max_packet_size` | 8 |  | — | — |
| `8026f888` | `url_open_buf` | 44 | Breve; unica chiamata a `init_put_byte` | `init_put_byte` | — |
| `8026f8b4` | `dyn_buf_write` | 240 |  | `memcpy`, `avf_realloc_ex` | `dyn_packet_buf_write` |
| `8026f9a4` | `dyn_packet_buf_write` | 112 |  | `dyn_buf_write` | via puntatore: `url_open_dyn_buf_internal` |
| `8026fa14` | `dyn_buf_seek` | 124 |  | — | via puntatore: `url_open_dyn_buf_internal` |
| `8026fa90` | `url_open_dyn_buf_internal` | 196 |  | `avf_malloc_ex`, `init_put_byte` | `url_open_dyn_buf`, `url_open_dyn_packet_buf` |
| `8026fb54` | `url_open_dyn_buf` | 8 | Breve; unica chiamata a `url_open_dyn_buf_internal` | `url_open_dyn_buf_internal` | — |
| `8026fb5c` | `url_open_dyn_packet_buf` | 24 |  | `url_open_dyn_buf_internal` | — |
| `8026fb74` | `url_close_dyn_buf` | 92 |  | `put_flush_packet_end`, `avf_free_ex` | — |

## Tra Os/Avf/aviobuf.c e Os/Avf/mpegts.c

63 funzioni, da `8026fbd0` a `80270074`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8026fbd0` | `put_pascal_str` | 152 |  | `strlen`, `put_byte`, `put_buffer` | `mov_write_stbl_tag`, `mov_write_trailer` |
| `8026fc68` | `Avf_avpicture_fill` | 68 |  | — | `read_packet_alloc_cb`, `avpicture_get_size`, `AvfApi_avpicture_fill` |
| `8026fcac` | `avpicture_get_size` | 44 | Breve; unica chiamata a `Avf_avpicture_fill` | `Avf_avpicture_fill` | `img_read_header`, `yuv422_read_packet`, `rawvideo_read_packet` |
| `8026fcd8` | `AvfApi_asf_init` | 8 | Breve; unica chiamata a `Avf_asf_init` | `Avf_asf_init` | via puntatore: `AvfLibRegister` |
| `8026fce0` | `AvfApi_avidec_init` | 8 | Breve; unica chiamata a `Avf_avidec_init` | `Avf_avidec_init` | via puntatore: `AvfLibRegister` |
| `8026fce8` | `AvfApi_avienc_init` | 8 | Breve; unica chiamata a `Avf_avienc_init` | `Avf_avienc_init` | via puntatore: `AvfLibRegister` |
| `8026fcf0` | `AvfApi_register_protocol` | 8 | Breve; unica chiamata a `Avf_register_protocol` | `Avf_register_protocol` | via puntatore: `AvfLibRegister` |
| `8026fcf8` | `AvfApi_url_fseek_end` | 64 |  | `url_fileno`, `url_filesize`, `Avf_url_fseek` | via puntatore: `AvfLibRegister` |
| `8026fd38` | `AvfApi_url_fseek` | 8 | Breve; unica chiamata a `Avf_url_fseek` | `Avf_url_fseek` | via puntatore: `AvfLibRegister` |
| `8026fd40` | `AvfApi_url_fopen` | 8 | Breve; unica chiamata a `Avf_url_fopen` | `Avf_url_fopen` | via puntatore: `AvfLibRegister` |
| `8026fd48` | `AvfApi_url_fclose` | 8 | Breve; unica chiamata a `Avf_url_fclose` | `Avf_url_fclose` | via puntatore: `AvfLibRegister` |
| `8026fd50` | `AvfApi_exif_init` | 8 | Breve; unica chiamata a `Avf_exif_init` | `Avf_exif_init` | via puntatore: `AvfLibRegister` |
| `8026fd58` | `AvfApi_media_get` | 8 | Breve; unica chiamata a `Avf_media_get` | `Avf_media_get` | via puntatore: `AvfLibRegister` |
| `8026fd60` | `AvfApi_drm_file_functions_set` | 8 | Breve; unica chiamata a `Avf_drm_file_functions_set` | `Avf_drm_file_functions_set` | via puntatore: `AvfLibRegister` |
| `8026fd68` | `AvfApi_AvGetFileProtocol` | 8 | Breve; unica chiamata a `Avf_AvGetFileProtocol` | `Avf_AvGetFileProtocol` | via puntatore: `AvfLibRegister` |
| `8026fd70` | `AvfApi_img_init` | 8 | Breve; unica chiamata a `Avf_img_init` | `Avf_img_init` | via puntatore: `AvfLibRegister` |
| `8026fd78` | `AvfApi_avpicture_fill` | 8 | Breve; unica chiamata a `Avf_avpicture_fill` | `Avf_avpicture_fill` | `rawz_decode` |
| `8026fd80` | `AvfApi_movdec_init` | 8 | Breve; unica chiamata a `Avf_movdec_init` | `Avf_movdec_init` | via puntatore: `AvfLibRegister` |
| `8026fd88` | `AvfApi_movenc_init` | 32 | Breve; unica chiamata a `Avf_movenc_init` | `Avf_movenc_init` | via puntatore: `AvfLibRegister` |
| `8026fda8` | `AvfApi_mpegps_init` | 8 | Breve; unica chiamata a `Avf_mpegps_init` | `Avf_mpegps_init` | via puntatore: `AvfLibRegister` |
| `8026fdb0` | `AvfApi_mpegts_init` | 8 | Breve; unica chiamata a `Avf_mpegts_init` | `Avf_mpegts_init` | via puntatore: `AvfLibRegister` |
| `8026fdb8` | `AvfApi_rm_init` | 8 | Breve; unica chiamata a `Avf_rm_init` | `Avf_rm_init` | via puntatore: `AvfLibRegister` |
| `8026fdc0` | `AvfApi_au_init` | 8 | Breve; unica chiamata a `Avf_au_init` | `Avf_au_init` | via puntatore: `AvfLibRegister` |
| `8026fdc8` | `AvfApi_jpeg_init` | 8 | Breve; unica chiamata a `Avf_jpeg_init` | `Avf_jpeg_init` | via puntatore: `AvfLibRegister` |
| `8026fdd0` | `AvfApi_raw_init` | 8 | Breve; unica chiamata a `Avf_raw_init` | `Avf_raw_init` | via puntatore: `AvfLibRegister` |
| `8026fdd8` | `AvfApi_register_input_format_error_callback` | 8 | Breve; unica chiamata a `Avf_register_input_format_error_callback` | `Avf_register_input_format_error_callback` | via puntatore: `AvfLibRegister` |
| `8026fde0` | `AvfApi_register_output_format_callback` | 8 | Breve; unica chiamata a `Avf_register_output_format_callback` | `Avf_register_output_format_callback` | via puntatore: `AvfLibRegister` |
| `8026fde8` | `AvfApi_guess_format` | 8 | Breve; unica chiamata a `Avf_guess_format` | `Avf_guess_format` | via puntatore: `AvfLibRegister` |
| `8026fdf0` | `AvfApi_find_input_format` | 8 | Breve; unica chiamata a `Avf_find_input_format` | `Avf_find_input_format` | via puntatore: `AvfLibRegister` |
| `8026fdf8` | `AvfApi_free_packet` | 8 | Breve; unica chiamata a `Avf_free_packet` | `Avf_free_packet` | via puntatore: `AvfLibRegister` |
| `8026fe00` | `AvfApi_open_input_file` | 8 | Breve; unica chiamata a `Avf_open_input_file` | `Avf_open_input_file` | via puntatore: `AvfLibRegister` |
| `8026fe08` | `AvfApi_read_packet` | 8 | Breve; unica chiamata a `Avf_read_packet` | `Avf_read_packet` | via puntatore: `AvfLibRegister` |
| `8026fe10` | `AvfApi_read_seek_idx` | 8 | Breve; unica chiamata a `Avf_read_seek_idx` | `Avf_read_seek_idx` | via puntatore: `AvfLibRegister` |
| `8026fe18` | `AvfApi_read_seek` | 8 | Breve; unica chiamata a `Avf_read_seek` | `Avf_read_seek` | via puntatore: `AvfLibRegister` |
| `8026fe20` | `AvfApi_close_input_file` | 8 | Breve; unica chiamata a `Avf_close_input_file` | `Avf_close_input_file` | via puntatore: `AvfLibRegister` |
| `8026fe28` | `AvfApi_new_stream` | 8 | Breve; unica chiamata a `Avf_new_stream` | `Avf_new_stream` | via puntatore: `AvfLibRegister` |
| `8026fe30` | `AvfApi_set_parameters` | 8 | Breve; unica chiamata a `Avf_set_parameters` | `Avf_set_parameters` | via puntatore: `AvfLibRegister` |
| `8026fe38` | `AvfApi_get_parameters` | 8 | Breve; unica chiamata a `Avf_get_parameters` | `Avf_get_parameters` | via puntatore: `AvfLibRegister` |
| `8026fe40` | `AvfApi_write_header` | 8 | Breve; unica chiamata a `Avf_write_header` | `Avf_write_header` | via puntatore: `AvfLibRegister` |
| `8026fe48` | `AvfApi_write_frame` | 8 | Breve; unica chiamata a `Avf_write_frame` | `Avf_write_frame` | via puntatore: `AvfLibRegister` |
| `8026fe50` | `AvfApi_estimate_trailer_size` | 8 | Breve; unica chiamata a `Avf_estimate_trailer_size` | `Avf_estimate_trailer_size` | via puntatore: `AvfLibRegister` |
| `8026fe58` | `AvfApi_write_trailer` | 8 | Breve; unica chiamata a `Avf_write_trailer` | `Avf_write_trailer` | via puntatore: `AvfLibRegister` |
| `8026fe60` | `AvfApi_parse_trailer_info` | 8 | Breve; unica chiamata a `Avf_parse_trailer_info` | `Avf_parse_trailer_info` | via puntatore: `AvfLibRegister` |
| `8026fe68` | `AvfApi_delete_packet` | 8 | Breve; unica chiamata a `Avf_delete_packet` | `Avf_delete_packet` | via puntatore: `AvfLibRegister` |
| `8026fe70` | `AvfApi_dump_format` | 8 | Breve; unica chiamata a `Avf_dump_format` | `Avf_dump_format` | via puntatore: `AvfLibRegister` |
| `8026fe78` | `AvfApi_register_image_format` | 8 | Breve; unica chiamata a `Avf_register_image_format` | `Avf_register_image_format` | via puntatore: `AvfLibRegister` |
| `8026fe80` | `AvfApi_get_total_written_video_frames_number` | 8 | Breve; unica chiamata a `Avf_get_total_written_video_frames_number` | `Avf_get_total_written_video_frames_numb…` | via puntatore: `AvfLibRegister` |
| `8026fe88` | `AvfApi_get_total_present_video_frames_number` | 8 | Breve; unica chiamata a `Avf_get_total_present_video_frames_number` | `Avf_get_total_present_video_frames_numb…` | via puntatore: `AvfLibRegister` |
| `8026fe90` | `AvfApi_set_stream_content_info` | 28 | Breve; unica chiamata a `Avf_set_stream_content_info` | `Avf_set_stream_content_info` | via puntatore: `AvfLibRegister` |
| `8026feac` | `AvfApi_set_custom_tag_info` | 28 | Breve; unica chiamata a `Avf_set_custom_tag_info` | `Avf_set_custom_tag_info` | via puntatore: `AvfLibRegister` |
| `8026fec8` | `AvfApi_get_custom_tag_info` | 28 | Breve; unica chiamata a `Avf_get_custom_tag_info` | `Avf_get_custom_tag_info` | via puntatore: `AvfLibRegister` |
| `8026fee4` | `AvfApi_add_stream` | 8 | Breve; unica chiamata a `Avf_add_stream` | `Avf_add_stream` | via puntatore: `AvfLibRegister` |
| `8026feec` | `AvfApi_seek_last_chunk_end_pos` | 8 | Breve; unica chiamata a `Avf_seek_last_chunk_end_pos` | `Avf_seek_last_chunk_end_pos` | via puntatore: `AvfLibRegister` |
| `8026fef4` | `AvfApi_get_stream_frames_number` | 8 | Breve; unica chiamata a `Avf_get_stream_frames_number` | `Avf_get_stream_frames_number` | via puntatore: `AvfLibRegister` |
| `8026fefc` | `AvfApi_read_text_stream` | 8 | Breve; unica chiamata a `Avf_read_text_stream` | `Avf_read_text_stream` | via puntatore: `AvfLibRegister` |
| `8026ff04` | `AvfApi_video_to_text` | 8 | Breve; unica chiamata a `Avf_video_to_text` | `Avf_video_to_text` | via puntatore: `AvfLibRegister` |
| `8026ff0c` | `AvfApi_wav_init` | 8 | Breve; unica chiamata a `Avf_wav_init` | `Avf_wav_init` | via puntatore: `AvfLibRegister` |
| `8026ff14` | `AvfApi_AVGetYuvImageFormat` | 8 | Breve; unica chiamata a `Avf_AVGetYuvImageFormat` | `Avf_AVGetYuvImageFormat` | via puntatore: `AvfLibRegister` |
| `8026ff1c` | `AvfApi_find_stream_info` | 8 | Breve; unica chiamata a `Avf_find_stream_info` | `Avf_find_stream_info` | — |
| `8026ff24` | `get_packet_size` | 108 |  | — | `mpegts_probe`, `mpegts_read_header` |
| `8026ff90` | `mpegts_probe` | 44 | Breve; unica chiamata a `get_packet_size` | `get_packet_size` | in tabella: `mpegts_demux` |
| `8026ffbc` | `mpegts_read_header` | 184 |  | `url_ftell`, `get_buffer`, `get_packet_size`, `Avf_url_fseek` | in tabella: `mpegts_demux` |
| `80270074` | `mpegts_read_packet` | 1028 | Chiama tramite puntatore | `get_buffer`, `memcpy`, `Avf_new_stream`, `avf_mallocz_ex`, `av_new_packet` | in tabella: `mpegts_demux` |

## Os/Avf/mpegts.c

1 funzioni, da `80270478` a `80270478`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80270478` | `mpegts_read_close` | 92 |  | `avf_free_ex` | in tabella: `mpegts_demux` |

## Tra Os/Avf/mpegts.c e Os/Avf/mpeg.c

3 funzioni, da `802704d4` a `80270500`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802704d4` | `Avf_mpegts_init` | 36 | Breve; unica chiamata a `av_register_input_format`. Dati: `mpegts_demux` | `av_register_input_format` | `AvfApi_mpegts_init` |
| `802704f8` | `Avf_rm_init` | 8 | Restituisce sempre 0 | — | `AvfApi_rm_init` |
| `80270500` | `Avf_au_init` | 8 | Restituisce sempre 0 | — | `AvfApi_au_init` |

## Os/Avf/mpeg.c

1 funzioni, da `80270508` a `80270508`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80270508` | `mpeg_mux_init` | 776 | Testi: `Abort at %s:%d`. Dati: `mpeg2vob_mux`, `mpeg1vcd_mux`, `_libc_data` | `avf_mallocz_ex`, `avf_free_ex`, `fprintf`, `abort` | in tabella: `mpeg1system_mux`, `mpeg1vcd_mux` |

## Tra Os/Avf/mpeg.c e Os/Avf/avio.c

10 funzioni, da `80270810` a `802728ac`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80270810` | `flush_packet` | 5308 |  | `put_buffer`, `put_be32`, `put_be16`, `put_byte`, `put_flush_packet` +3 | `mpeg_mux_write_packet`, `mpeg_mux_end` |
| `80271ccc` | `mpeg_mux_write_packet` | 344 |  | `memcpy`, `flush_packet` | in tabella: `mpeg1system_mux`, `mpeg1vcd_mux` |
| `80271e24` | `mpeg_mux_end` | 144 |  | `flush_packet` | in tabella: `mpeg1system_mux`, `mpeg1vcd_mux` |
| `80271eb4` | `mpegps_probe` | 176 |  | — | in tabella: `mpegps_demux` |
| `80271f64` | `get_pts` | 280 |  | `get_be16`, `get_byte` | `mpegps_read_packet` |
| `8027207c` | `mpegps_read_packet` | 1288 | Testi: `Encrypted multiplex not handled`. Dati: `lpcm_freq_tab.0` | `get_byte`, `url_feof`, `get_be16`, `Avf_new_stream`, `url_fskip` +4 | `mpegps_read_header` |
| `80272584` | `mpegps_read_header` | 728 |  | `mpegps_read_packet`, `init_get_bits`, `Avf_free_packet`, `Avf_url_fseek` | in tabella: `mpegps_demux` |
| `8027285c` | `mpegps_read_close` | 8 | Restituisce sempre 0 | — | in tabella: `mpegps_demux` |
| `80272864` | `Avf_mpegps_init` | 72 | Dati: `mpeg1system_mux`, `mpeg1vcd_mux`, `mpeg2vob_mux` +1 | `av_register_output_format`, `av_register_input_format` | `AvfApi_mpegps_init` |
| `802728ac` | `Avf_register_protocol` | 48 | Dati: `first_protocol` | — | `AvfApi_register_protocol` |

## Os/Avf/avio.c

5 funzioni, da `802728dc` a `80272b40`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802728dc` | `url_open` | 476 | Testi: `file`. Dati: `_ctype`, `first_protocol` | `strcmp`, `strlen`, `avf_malloc_ex`, `strcpy`, `avf_free_ex` | `Avf_url_fopen`, `url_exist` |
| `80272ab8` | `url_read` | 40 | Chiama tramite puntatore | — | `url_read_packet` |
| `80272ae0` | `url_write` | 60 | Chiama tramite puntatore | — | `url_write_packet` |
| `80272b1c` | `url_seek` | 36 | Chiama tramite puntatore | — | `yuv_read`, `url_seek_packet`, `Avf_url_fopen`, `url_filesize` |
| `80272b40` | `url_close` | 80 | Chiama tramite puntatore | `avf_free_ex` | `Avf_url_fopen`, `Avf_url_fclose`, `url_exist` |

## Tra Os/Avf/avio.c e Os/Avf/utils.c

5 funzioni, da `80272b90` a `80272cc0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80272b90` | `url_exist` | 60 |  | `url_open`, `url_close` | — |
| `80272bcc` | `url_filesize` | 216 | Chiama tramite puntatore | `url_seek` | `mov_read_header`, `asf_write_trailer`, `avi_write_trailer`, `mov_write_trailer`, `Avf_url_fseek_end` +1 |
| `80272ca4` | `url_get_max_packet_size` | 8 |  | — | `flush_buffer`, `url_fdopen` |
| `80272cac` | `url_get_filename` | 20 | Breve; unica chiamata a `pstrcpy` | `pstrcpy` | `yuv_read`, `yuv_write` |
| `80272cc0` | `avf_free_ex` | 24 | Breve; unica chiamata a `PoolFreeEx` | `PoolFreeEx` | `avi_read_close`, `asf_write_trailer`, `asf_read_packet`, `asf_read_close`, `asf_read_header` +22 |

## Os/Avf/utils.c

59 funzioni, da `80272cd8` a `80275fac`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80272cd8` | `__avf_freep` | 84 |  | `avf_free_ex` | `get_index`, `avi_read_header`, `avi_read_close`, `mov_read_esds`, `mov_read_avcc` +10 |
| `80272d2c` | `avf_malloc_ex` | 60 | Dati: `hGlobalPool` | `PoolAllocEx` | `get_index`, `avi_read_header`, `mov_read_ctab`, `mov_read_udta`, `mov_read_skip` +21 |
| `80272d68` | `avf_mallocz_ex` | 88 |  | `avf_malloc_ex`, `memset` | `avi_read_header`, `mov_read_esds`, `mov_read_avcc`, `mov_read_smi`, `mov_read_trak` +13 |
| `80272dc0` | `avf_realloc_ex` | 52 |  | `PoolReallocEx` | `get_index`, `mov_read_ctab`, `asf_write_packet`, `avi_write_packet`, `mov_write_packet` +2 |
| `80272df4` | `av_register_input_format` | 44 | Dati: `first_iformat` | — | `Avf_avidec_init`, `Avf_movdec_init`, `Avf_exif_init`, `Avf_asf_init`, `Avf_img_init` +4 |
| `80272e20` | `Avf_register_input_format_error_callback` | 32 | Dati: `first_iformat` | — | `AvfApi_register_input_format_error_call…` |
| `80272e40` | `Avf_register_input_format_custom_probe_callback` | 32 | Dati: `first_iformat` | — | via puntatore: `AvfLibRegister` |
| `80272e60` | `av_register_output_format` | 44 | Dati: `first_oformat` | — | `Avf_asf_init`, `Avf_avienc_init`, `Avf_movenc_init`, `Avf_jpeg_init`, `Avf_img_init` +3 |
| `80272e8c` | `Avf_register_output_format_callback` | 32 | Dati: `first_oformat` | — | `AvfApi_register_output_format_callback` |
| `80272eac` | `match_ext` | 192 |  | `strrchr`, `strcasecmp` | `yuv_probe`, `guess_image_format`, `av_probe_input_format`, `Avf_guess_format` |
| `80272f6c` | `guess_image_format` | 124 | Dati: `first_image_format` | `match_ext` | `image_probe`, `img_set_parameters`, `Avf_guess_format` |
| `80272fe8` | `Avf_find_input_format` | 104 | Dati: `first_iformat` | `strcmp` | `AvfApi_find_input_format` |
| `80273050` | `av_destruct_packet` | 60 |  | `avf_free_ex` | via puntatore: `av_new_packet` |
| `8027308c` | `av_new_packet` | 152 |  | `avf_malloc_ex`, `memset` | `avi_read_packet`, `mov_read_packet`, `aac_read_packet`, `exif_read_packet`, `asf_read_packet` +7 |
| `80273124` | `Avf_free_packet` | 12 | Chiama tramite puntatore | — | `exif_read_packet`, `asf_read_packet`, `img_read_packet`, `AvfApi_free_packet`, `mpegps_read_header` +6 |
| `80273130` | `fifo_init` | 100 |  | `avf_malloc_ex` | — |
| `80273194` | `fifo_free` | 20 | Breve; unica chiamata a `avf_free_ex` | `avf_free_ex` | — |
| `802731a8` | `fifo_size` | 44 |  | — | — |
| `802731d4` | `fifo_read` | 224 |  | `memcpy` | — |
| `802732b4` | `fifo_write` | 164 |  | `memcpy` | — |
| `80273358` | `av_probe_input_format` | 228 | Dati: `first_iformat` | `match_ext` | `Avf_open_input_file` |
| `8027343c` | `av_set_pts_info` | 16 |  | — | `asf_write_header`, `asf_read_header`, `Avf_write_header`, `Avf_open_input_file` |
| `8027344c` | `Avf_get_total_present_video_frames_number` | 40 | Dati: `f_num.0` | — | `AvfApi_get_total_present_video_frames_n…`, `Avf_open_input_file` |
| `80273474` | `Avf_read_packet` | 176 | Chiama tramite puntatore | `Avf_free_packet`, `avf_free_ex` | `AvfApi_read_packet` |
| `80273524` | `Avf_read_seek` | 32 | Chiama tramite puntatore | — | `AvfApi_read_seek` |
| `80273544` | `Avf_read_seek_idx` | 32 | Chiama tramite puntatore | — | `AvfApi_read_seek_idx` |
| `80273564` | `Avf_find_stream_info` | 1168 | Dati: `mpegts_demux` | `av_mallocz_ex`, `avcodec_find_decoder`, `avcodec_open`, `avcodec_close`, `avcodec_decode_audio` +1 | `AvfApi_find_stream_info` |
| `802739f4` | `Avf_close_input_file` | 296 | Chiama tramite puntatore | `avf_free_ex`, `Avf_free_packet`, `__avf_freep`, `Avf_url_fclose` | `AvfApi_close_input_file` |
| `80273b1c` | `Avf_new_stream` | 160 |  | `avf_mallocz_ex`, `AvApi_avcodec_get_context_defaults` | `mov_read_trak`, `img_read_header`, `AvfApi_new_stream`, `mpegts_read_packet`, `mpegps_read_packet` +7 |
| `80273bbc` | `Avf_set_parameters` | 376 | Dati: `custom_stream_info` | `avf_mallocz_ex`, `strcpy`, `AvfAvioSetLastError` | `AvfApi_set_parameters`, `Avf_parse_trailer_info` |
| `80273d34` | `Avf_get_parameters` | 164 |  | — | `AvfApi_get_parameters` |
| `80273dd8` | `av_frac_init` | 260 |  | `__divdi3`, `__moddi3` | `Avf_write_header` |
| `80273edc` | `Avf_write_header` | 332 | Chiama tramite puntatore | `av_set_pts_info`, `AvfAvioGetLastError`, `av_frac_init` | `AvfApi_write_header`, `Avf_parse_trailer_info` |
| `80274028` | `av_frac_add` | 424 |  | `__divdi3`, `__moddi3` | `Avf_write_frame` |
| `802741d0` | `Avf_write_frame` | 448 | Chiama tramite puntatore | `AvfAvioGetLastError`, `av_frac_add` | `AvfApi_write_frame` |
| `80274390` | `Avf_estimate_trailer_size` | 32 | Chiama tramite puntatore | — | `AvfApi_estimate_trailer_size` |
| `802743b0` | `Avf_write_trailer` | 52 | Chiama tramite puntatore | `__avf_freep`, `AvfAvioGetLastError` | `AvfApi_write_trailer` |
| `802743e4` | `Avf_parse_trailer_info` | 588 | Chiama tramite puntatore | `strcpy`, `avf_mallocz_ex`, `memcpy`, `Avf_set_parameters`, `Avf_write_header` | `AvfApi_parse_trailer_info` |
| `80274630` | `Avf_delete_packet` | 60 | Chiama tramite puntatore | — | `AvfApi_delete_packet` |
| `8027466c` | `get_frame_filename` | 496 | Dati: `_ctype` | `snprintf`, `strlen`, `memcpy` | `img_read_header`, `img_read_packet`, `img_write_packet`, `filename_number_test` |
| `8027485c` | `filename_number_test` | 40 | Breve; unica chiamata a `get_frame_filename` | `get_frame_filename` | `image_probe`, `Avf_open_input_file`, `Avf_guess_format` |
| `80274884` | `Avf_open_input_file` | 792 | Chiama tramite puntatore | `avf_malloc_ex`, `avf_mallocz_ex`, `pstrcpy`, `Avf_url_fopen`, `url_setbufsize` +9 | `AvfApi_open_input_file` |
| `80274b9c` | `Avf_guess_format` | 368 | Testi: `image`. Dati: `first_oformat` | `filename_number_test`, `guess_image_format`, `strcmp`, `match_ext` | `AvfApi_guess_format`, `guess_stream_format` |
| `80274d0c` | `guess_stream_format` | 92 | Testi: `%s_stream` | `Avf_guess_format`, `snprintf` | — |
| `80274d68` | `avfcodec_string` | 764 | Testi: `Audio: %s`, `%d channels`, `, %d Hz, %s` +9. Dati: `_libc_data` | `AvApi_avcodec_find_encoder`, `snprintf`, `sprintf`, `strlen`, `AvApi_avcodec_find_decoder` +5 | `Avf_dump_format` |
| `80275064` | `Avf_dump_format` | 444 | Testi: `Output`, `from`, `%s #%d, %s, %s '%s':` +5. Dati: `_libc_data` | `fprintf`, `avfcodec_string` | `AvfApi_dump_format` |
| `80275220` | `parse_image_size` | 272 | Dati: `sizes` | `strcmp`, `strtol` | — |
| `80275330` | `av_gettime` | 88 |  | `gettimeofday` | — |
| `80275388` | `parse_date` | 1296 | Dati: `date_fmt.1`, `time_fmt.2`, `_ctype` | `time`, `strlen`, `strptime`, `localtime`, `gmtime` +2 | — |
| `80275898` | `find_info_tag` | 464 |  | `strcmp` | — |
| `80275a68` | `av_hex_dump` | 340 | Testi: `%08x`, `%02x` | `Printf_B` | — |
| `80275bbc` | `url_split` | 480 |  | `pstrcpy`, `strtoul` | — |
| `80275d9c` | `av_frac_set` | 44 |  | — | — |
| `80275dc8` | `Avf_register_image_format` | 44 | Dati: `first_image_format` | — | `AvfApi_register_image_format` |
| `80275df4` | `av_probe_image_format` | 140 | Dati: `first_image_format` | — | `av_read_image` |
| `80275e80` | `av_read_image` | 192 | Chiama tramite puntatore | `url_ftell`, `get_buffer`, `Avf_url_fseek`, `av_probe_image_format` | `img_read_header`, `img_read_packet` |
| `80275f40` | `av_write_image` | 12 | Chiama tramite puntatore | — | `img_write_packet` |
| `80275f4c` | `Avf_get_total_written_video_frames_number` | 96 |  | — | `AvfApi_get_total_written_video_frames_n…` |
| `80275fac` | `Avf_set_stream_content_info` | 208 | Testi: `Custom content description field cannot be longe…`. Dati: `custom_stream_info` | `avf_realloc_ex`, `strcpy`, `Printf_B` | `AvfApi_set_stream_content_info` |

## Tra Os/Avf/utils.c e Os/Avf/AvfLibApiDef.c

8 funzioni, da `8027607c` a `8027646c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8027607c` | `Avf_set_custom_tag_info` | 208 | Dati: `pbCustomSkipAtomCbFuncPtr`, `custom_tag_content` | — | `AvfApi_set_custom_tag_info` |
| `8027614c` | `Avf_get_custom_tag_info` | 212 | Dati: `custom_tag_content`, `pbCustomSkipAtomCbFuncPtr` | — | `AvfApi_get_custom_tag_info` |
| `80276220` | `Avf_add_stream` | 176 | Chiama tramite puntatore | `Avf_new_stream` | `AvfApi_add_stream` |
| `802762d0` | `Avf_seek_last_chunk_end_pos` | 8 | Restituisce sempre 0 | — | `AvfApi_seek_last_chunk_end_pos` |
| `802762d8` | `Avf_get_stream_frames_number` | 20 |  | — | `AvfApi_get_stream_frames_number` |
| `802762ec` | `Avf_read_text_stream` | 352 | Chiama tramite puntatore | `url_ftell`, `Avf_url_fseek` | `AvfApi_read_text_stream` |
| `8027644c` | `Avf_video_to_text` | 32 | Chiama tramite puntatore | — | `AvfApi_video_to_text` |
| `8027646c` | `Avf_get_header_bytes` | 140 |  | `url_ftell`, `Avf_url_fseek`, `get_buffer` | `ApsDcfGetAvInfo` |
