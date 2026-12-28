# Librerie generiche: funzioni, parte 5 di 6

[Inizio](../README.md) · [Librerie generiche](README.md) · [precedente](funzioni-04.md) · [successiva](funzioni-06.md)

## FreeType e gestione font (continua)

288 funzioni, da `80869708` a `808836f4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80869708` | `FTC_SBitCache_New` | 16 | Breve; unica chiamata a `FTC_GCache_New`. Dati: `ftc_basic_sbit_cache_class` | `FTC_GCache_New` | — |
| `80869718` | `FTC_SBitCache_Lookup` | 728 | Chiama tramite puntatore | `ftc_basic_family_compare`, `FTC_MruList_New`, `FTC_Cache_NewNode`, `FTC_MruNode_Up`, `FTC_MruList_Remove` | — |
| `808699f0` | `FTC_SBitCache_LookupScaler` | 796 | Chiama tramite puntatore | `ftc_basic_family_compare`, `FTC_MruList_New`, `FTC_Cache_NewNode`, `FTC_MruNode_Up`, `FTC_MruList_Remove` | — |
| `80869d0c` | `ps_mask_ensure` | 172 |  | `ft_mem_realloc` | `ps_mask_set_bit`, `ps_dimension_set_mask_bits`, `ps_dimension_end` |
| `80869db8` | `ps_mask_test_bit` | 60 |  | — | `ps_hints_t1stem3` |
| `80869df4` | `ps_mask_set_bit` | 144 |  | `ps_mask_ensure` | `ps_dimension_add_t1stem`, `ps_hints_t1stem3` |
| `80869e84` | `ps_mask_table_done` | 196 |  | `ft_mem_free` | `ps_dimension_done` |
| `80869f48` | `ps_mask_table_alloc` | 264 |  | `ft_mem_realloc` | `ps_mask_table_last`, `ps_dimension_reset_mask`, `ps_hints_t1stem3` |
| `8086a050` | `ps_mask_table_last` | 116 |  | `ps_mask_table_alloc` | `ps_dimension_set_mask_bits`, `ps_dimension_add_t1stem` |
| `8086a0c4` | `ps_dimension_done` | 88 |  | `ps_mask_table_done`, `ft_mem_free` | `ps_hints_done` |
| `8086a11c` | `ps_dimension_init` | 16 |  | — | `ps_hints_open` |
| `8086a12c` | `ps_dimension_end_mask` | 36 |  | — | `ps_dimension_reset_mask`, `ps_dimension_end` |
| `8086a150` | `ps_dimension_reset_mask` | 64 |  | `ps_dimension_end_mask`, `ps_mask_table_alloc` | `ps_dimension_set_mask_bits`, `ps_hints_t1reset` |
| `8086a190` | `ps_dimension_set_mask_bits` | 268 |  | `ps_dimension_reset_mask`, `ps_mask_table_last`, `ps_mask_ensure` | `ps_hints_t2mask`, `ps_hints_t2counter` |
| `8086a29c` | `ps_dimension_add_t1stem` | 504 |  | `ps_mask_table_last`, `ps_mask_set_bit`, `ft_mem_realloc` | `ps_hints_stem`, `ps_hints_t1stem3` |
| `8086a494` | `ps_dimension_end` | 692 |  | `ps_dimension_end_mask`, `memmove`, `ps_mask_ensure` | `ps_hints_close` |
| `8086a748` | `ps_hints_done` | 76 |  | `ps_dimension_done` | `ps_hinter_done` |
| `8086a794` | `ps_hints_init` | 64 |  | `memset` | `ps_hinter_init` |
| `8086a7d4` | `ps_hints_open` | 92 |  | `ps_dimension_init` | `t1_hints_open`, `t2_hints_open` |
| `8086a830` | `ps_hints_stem` | 164 |  | `ps_dimension_add_t1stem` | `t1_hints_stem`, `t2_hints_stems` |
| `8086a8d4` | `ps_hints_t1stem3` | 480 |  | `ps_dimension_add_t1stem`, `ps_mask_test_bit`, `ps_mask_table_alloc`, `ps_mask_set_bit` | via puntatore: `t1_hints_funcs_init` |
| `8086aab4` | `ps_hints_t1reset` | 144 |  | `ps_dimension_reset_mask` | via puntatore: `t1_hints_funcs_init` |
| `8086ab44` | `ps_hints_t2mask` | 184 |  | `ps_dimension_set_mask_bits` | via puntatore: `t2_hints_funcs_init` |
| `8086abfc` | `ps_hints_t2counter` | 180 |  | `ps_dimension_set_mask_bits` | via puntatore: `t2_hints_funcs_init` |
| `8086acb0` | `ps_hints_close` | 108 |  | `ps_dimension_end` | via puntatore: `t1_hints_funcs_init`, `t2_hints_funcs_init` |
| `8086ad1c` | `t1_hints_open` | 8 | Breve; unica chiamata a `ps_hints_open` | `ps_hints_open` | via puntatore: `t1_hints_funcs_init` |
| `8086ad24` | `t1_hints_stem` | 12 | Breve; unica chiamata a `ps_hints_stem` | `ps_hints_stem` | via puntatore: `t1_hints_funcs_init` |
| `8086ad30` | `t1_hints_funcs_init` | 80 |  | — | `ps_hinter_init` |
| `8086ad80` | `t2_hints_open` | 8 | Breve; unica chiamata a `ps_hints_open` | `ps_hints_open` | via puntatore: `t2_hints_funcs_init` |
| `8086ad88` | `t2_hints_stems` | 232 |  | `ps_hints_stem` | via puntatore: `t2_hints_funcs_init` |
| `8086ae70` | `t2_hints_funcs_init` | 80 |  | — | `ps_hinter_init` |
| `8086aec0` | `psh_globals_scale_widths` | 208 |  | `FT_MulFix` | `psh_globals_set_scale` |
| `8086af90` | `psh_blues_set_zones_0` | 408 |  | — | `psh_blues_set_zones` |
| `8086b128` | `psh_blues_set_zones` | 560 |  | `psh_blues_set_zones_0` | `psh_globals_new` |
| `8086b358` | `psh_blues_snap_stem` | 256 |  | — | `psh_hint_align` |
| `8086b458` | `psh_globals_destroy` | 64 |  | `ft_mem_free` | via puntatore: `psh_globals_funcs_init` |
| `8086b498` | `psh_globals_new` | 368 |  | `ft_mem_alloc`, `psh_blues_set_zones` | via puntatore: `psh_globals_funcs_init` |
| `8086b608` | `psh_globals_set_scale` | 744 |  | `psh_globals_scale_widths`, `FT_MulFix` | `ps_hints_apply` |
| `8086b8f0` | `psh_globals_funcs_init` | 40 |  | — | `ps_hinter_init` |
| `8086b918` | `psh_hint_table_done` | 112 |  | `ft_mem_free` | `ps_hints_apply` |
| `8086b988` | `psh_hint_table_record` | 188 |  | — | `psh_hint_table_init` |
| `8086ba44` | `psh_hint_table_init` | 552 |  | `ft_mem_realloc`, `psh_hint_table_record` | `ps_hints_apply` |
| `8086bc6c` | `psh_hint_table_activate_mask` | 320 |  | — | `ps_hints_apply` |
| `8086bdac` | `psh_hint_align` | 1232 |  | `FT_MulFix`, `psh_blues_snap_stem` | `ps_hints_apply` |
| `8086c27c` | `psh_compute_dir` | 124 |  | — | `ps_hints_apply` |
| `8086c2f8` | `psh_glyph_load_points` | 108 |  | — | `ps_hints_apply` |
| `8086c364` | `psh_hint_table_find_strong_points` | 632 |  | — | `ps_hints_apply` |
| `8086c5dc` | `ps_hints_apply` | 4584 |  | `memset`, `ft_mem_realloc`, `FT_MulFix`, `psh_glyph_load_points`, `FT_DivFix` +11 | via puntatore: `t1_hints_funcs_init`, `t2_hints_funcs_init` |
| `8086d7c4` | `ps_hinter_done` | 16 | Breve; unica chiamata a `ps_hints_done` | `ps_hints_done` | in tabella: `pshinter_module_class` |
| `8086d7d4` | `ps_hinter_init` | 92 |  | `ps_hints_init`, `psh_globals_funcs_init`, `t1_hints_funcs_init`, `t2_hints_funcs_init` | in tabella: `pshinter_module_class` |
| `8086d830` | `pshinter_get_globals_funcs` | 8 |  | — | in tabella: `pshinter_interface` |
| `8086d838` | `pshinter_get_t1_funcs` | 8 |  | — | in tabella: `pshinter_interface` |
| `8086d840` | `pshinter_get_t2_funcs` | 8 |  | — | in tabella: `pshinter_interface` |
| `8086d848` | `ps_get_macintosh_name` | 44 | Dati: `ft_mac_names`, `ft_standard_glyph_names` | — | in tabella: `pscmaps_interface` |
| `8086d874` | `ps_get_standard_strings` | 52 | Dati: `ft_sid_names`, `ft_standard_glyph_names` | — | in tabella: `pscmaps_interface` |
| `8086d8a8` | `psnames_get_service` | 12 | Breve; unica chiamata a `ft_service_list_lookup`. Dati: `pscmaps_services` | `ft_service_list_lookup` | in tabella: `psnames_module_class` |
| `8086d8b4` | `tt_face_lookup_table` | 88 |  | — | `tt_face_goto_table`, `tt_face_load_any`, `sfnt_load_face` |
| `8086d90c` | `tt_face_goto_table` | 88 |  | `tt_face_lookup_table`, `FT_Stream_Seek` | `tt_face_find_bdf_prop` |
| `8086d964` | `tt_face_load_font_dir` | 844 | Dati: `offset_table_fields.12` | `FT_Stream_Pos`, `FT_Stream_ReadLong`, `FT_Stream_ReadFields`, `ft_mem_realloc`, `FT_Stream_Seek` +3 | in tabella: `sfnt_interface` |
| `8086dcb0` | `tt_face_load_any` | 184 |  | `FT_Stream_ReadAt`, `tt_face_lookup_table` | in tabella: `sfnt_interface`, `sfnt_service_sfnt_table` |
| `8086dd68` | `tt_face_load_generic_header` | 92 | Dati: `header_fields.11` | `FT_Stream_ReadFields` | `tt_face_load_head`, `tt_face_load_bhed` |
| `8086ddc4` | `tt_face_load_head` | 12 | Breve; unica chiamata a `tt_face_load_generic_header` | `tt_face_load_generic_header` | in tabella: `sfnt_interface` |
| `8086ddd0` | `tt_face_load_bhed` | 12 | Breve; unica chiamata a `tt_face_load_generic_header` | `tt_face_load_generic_header` | in tabella: `sfnt_interface` |
| `8086dddc` | `tt_face_load_maxp` | 408 | Dati: `header_fields.11` | `FT_Stream_ReadFields` | in tabella: `sfnt_interface` |
| `8086df74` | `tt_face_load_name` | 548 | Dati: `name_table_fields.9`, `name_record_fields.10` | `FT_Stream_Pos`, `FT_Stream_ReadFields`, `ft_mem_realloc`, `FT_Stream_EnterFrame`, `FT_Stream_ExitFrame` | in tabella: `sfnt_interface` |
| `8086e198` | `tt_face_free_name` | 164 |  | `ft_mem_free` | in tabella: `sfnt_interface` |
| `8086e23c` | `tt_face_load_cmap` | 96 | Chiama tramite puntatore | `FT_Stream_ExtractFrame` | in tabella: `sfnt_interface` |
| `8086e29c` | `tt_face_load_os2` | 444 | Dati: `name_record_fields.10` | `FT_Stream_ReadFields` | in tabella: `sfnt_interface` |
| `8086e458` | `tt_face_load_post` | 132 | Dati: `post_fields.8` | `FT_Stream_ReadFields` | in tabella: `sfnt_interface` |
| `8086e4dc` | `tt_face_load_pclt` | 96 | Dati: `pclt_fields.7` | `FT_Stream_ReadFields` | in tabella: `sfnt_interface` |
| `8086e53c` | `tt_face_load_gasp` | 336 | Chiama tramite puntatore | `FT_Stream_EnterFrame`, `FT_Stream_GetShort`, `FT_Stream_ExitFrame`, `ft_mem_realloc` | in tabella: `sfnt_interface` |
| `8086e68c` | `tt_face_load_hmtx` | 148 | Chiama tramite puntatore | `FT_Stream_Pos` | in tabella: `sfnt_interface` |
| `8086e720` | `tt_face_load_hhea` | 288 | Dati: `pclt_fields.7` | `FT_Stream_ReadFields` | in tabella: `sfnt_interface` |
| `8086e840` | `tt_face_get_metrics` | 392 |  | `FT_Stream_Seek`, `FT_Stream_ReadShort` | in tabella: `sfnt_interface` |
| `8086e9c8` | `tt_cmap_init` | 12 |  | — | in tabella: `tt_cmap0_class_rec`, `tt_cmap10_class_rec` |
| `8086e9d4` | `tt_cmap0_validate` | 204 |  | `ft_validator_error` | in tabella: `tt_cmap0_class_rec` |
| `8086eaa0` | `tt_cmap0_char_index` | 32 |  | — | in tabella: `tt_cmap0_class_rec` |
| `8086eac0` | `tt_cmap0_char_next` | 92 |  | — | in tabella: `tt_cmap0_class_rec` |
| `8086eb1c` | `tt_cmap0_get_info` | 40 |  | — | in tabella: `tt_cmap0_class_rec` |
| `8086eb44` | `tt_cmap2_validate` | 668 |  | `ft_validator_error` | in tabella: `tt_cmap2_class_rec` |
| `8086ede0` | `tt_cmap2_get_subheader` | 140 |  | — | `tt_cmap2_char_index`, `tt_cmap2_char_next` |
| `8086ee6c` | `tt_cmap2_char_index` | 192 |  | `tt_cmap2_get_subheader` | in tabella: `tt_cmap2_class_rec` |
| `8086ef2c` | `tt_cmap2_char_next` | 388 |  | `tt_cmap2_get_subheader` | in tabella: `tt_cmap2_class_rec` |
| `8086f0b0` | `tt_cmap2_get_info` | 44 |  | — | in tabella: `tt_cmap2_class_rec` |
| `8086f0dc` | `tt_cmap4_init` | 48 |  | — | in tabella: `tt_cmap4_class_rec` |
| `8086f10c` | `tt_cmap4_set_range` | 196 |  | — | `tt_cmap4_next`, `tt_cmap4_char_map_binary` |
| `8086f1d0` | `tt_cmap4_next` | 284 |  | `tt_cmap4_set_range` | `tt_cmap4_char_map_binary`, `tt_cmap4_char_next` |
| `8086f2ec` | `tt_cmap4_validate` | 1384 |  | `ft_validator_error` | in tabella: `tt_cmap4_class_rec` |
| `8086f854` | `tt_cmap4_char_map_linear` | 424 |  | — | `tt_cmap4_char_index`, `tt_cmap4_char_next` |
| `8086f9fc` | `tt_cmap4_char_map_binary` | 1048 |  | `tt_cmap4_set_range`, `tt_cmap4_next` | `tt_cmap4_char_index`, `tt_cmap4_char_next` |
| `8086fe14` | `tt_cmap4_char_index` | 92 |  | `tt_cmap4_char_map_linear`, `tt_cmap4_char_map_binary` | in tabella: `tt_cmap4_class_rec` |
| `8086fe70` | `tt_cmap4_char_next` | 156 |  | `tt_cmap4_char_map_binary`, `tt_cmap4_char_map_linear`, `tt_cmap4_next` | in tabella: `tt_cmap4_class_rec` |
| `8086ff0c` | `tt_cmap4_get_info` | 44 |  | — | in tabella: `tt_cmap4_class_rec` |
| `8086ff38` | `tt_cmap6_validate` | 276 |  | `ft_validator_error` | in tabella: `tt_cmap6_class_rec` |
| `8087004c` | `tt_cmap6_char_index` | 92 |  | — | in tabella: `tt_cmap6_class_rec` |
| `808700a8` | `tt_cmap6_char_next` | 176 |  | — | in tabella: `tt_cmap6_class_rec` |
| `80870158` | `tt_cmap6_get_info` | 44 |  | — | in tabella: `tt_cmap6_class_rec` |
| `80870184` | `tt_cmap8_validate` | 944 |  | `ft_validator_error` | in tabella: `tt_cmap8_class_rec` |
| `80870534` | `tt_cmap8_char_index` | 232 |  | — | in tabella: `tt_cmap8_class_rec` |
| `8087061c` | `tt_cmap8_char_next` | 256 |  | — | in tabella: `tt_cmap8_class_rec` |
| `8087071c` | `tt_cmap8_get_info` | 68 |  | — | in tabella: `tt_cmap8_class_rec` |
| `80870760` | `tt_cmap10_validate` | 312 |  | `ft_validator_error` | in tabella: `tt_cmap10_class_rec` |
| `80870898` | `tt_cmap10_char_index` | 140 |  | — | in tabella: `tt_cmap10_class_rec` |
| `80870924` | `tt_cmap10_char_next` | 184 |  | — | in tabella: `tt_cmap10_class_rec` |
| `808709dc` | `tt_cmap10_get_info` | 68 |  | — | in tabella: `tt_cmap10_class_rec` |
| `80870a20` | `tt_cmap12_init` | 64 |  | — | in tabella: `tt_cmap12_class_rec` |
| `80870a60` | `tt_cmap12_validate` | 616 |  | `ft_validator_error` | in tabella: `tt_cmap12_class_rec` |
| `80870cc8` | `tt_cmap12_next` | 268 |  | — | `tt_cmap12_char_map_binary`, `tt_cmap12_char_next` |
| `80870dd4` | `tt_cmap12_char_map_binary` | 452 |  | `tt_cmap12_next` | `tt_cmap12_char_index`, `tt_cmap12_char_next` |
| `80870f98` | `tt_cmap12_char_index` | 36 | Breve; unica chiamata a `tt_cmap12_char_map_binary` | `tt_cmap12_char_map_binary` | in tabella: `tt_cmap12_class_rec` |
| `80870fbc` | `tt_cmap12_char_next` | 144 |  | `tt_cmap12_char_map_binary`, `tt_cmap12_next` | in tabella: `tt_cmap12_class_rec` |
| `8087104c` | `tt_cmap12_get_info` | 68 |  | — | in tabella: `tt_cmap12_class_rec` |
| `80871090` | `tt_face_build_cmaps` | 740 | Dati: `tt_cmap_classes` | `ft_validator_init`, `setjmp`, `FT_CMap_New` | `sfnt_load_face` |
| `80871374` | `tt_get_cmap_info` | 16 | Chiama tramite puntatore | — | in tabella: `tt_service_get_cmap_info` |
| `80871384` | `tt_face_load_kern` | 520 | Chiama tramite puntatore | `FT_Stream_ExtractFrame` | in tabella: `sfnt_interface` |
| `8087158c` | `tt_face_done_kern` | 60 |  | `FT_Stream_ReleaseFrame` | `sfnt_done_face` |
| `808715c8` | `tt_face_get_kerning` | 500 |  | — | in tabella: `sfnt_interface` |
| `808717bc` | `tt_name_entry_ascii_from_utf16` | 180 |  | `ft_mem_realloc` | via puntatore: `tt_face_get_name` |
| `80871870` | `tt_name_entry_ascii_from_other` | 164 |  | `ft_mem_realloc` | via puntatore: `tt_face_get_name` |
| `80871914` | `tt_face_get_name` | 736 | Chiama tramite puntatore | `ft_mem_realloc`, `FT_Stream_Seek`, `ft_mem_free`, `FT_Stream_Read` | `sfnt_load_face` |
| `80871bf4` | `sfnt_init_face` | 688 | Testi: `postscript-cmaps`, `sfnt`. Dati: `ttc_header_fields.6` | `ft_module_get_service`, `FT_Stream_Pos`, `FT_Stream_ReadLong`, `FT_Stream_Seek`, `ft_mem_alloc` +6 | in tabella: `sfnt_interface` |
| `80871ea4` | `sfnt_load_face` | 1620 | Dati: `tt_encodings.5` | `tt_face_lookup_table`, `tt_face_get_name`, `tt_face_build_cmaps`, `ft_mem_realloc` | in tabella: `sfnt_interface` |
| `808724f8` | `tt_face_free_bdf_props` | 96 |  | `FT_Stream_ReleaseFrame` | `sfnt_done_face` |
| `80872558` | `sfnt_done_face` | 512 | Chiama tramite puntatore | `tt_face_free_bdf_props`, `tt_face_done_kern`, `ft_mem_free`, `FT_Stream_ReleaseFrame` | in tabella: `sfnt_interface` |
| `80872758` | `get_sfnt_table` | 160 | Dati: `tt_encodings.5` | — | in tabella: `sfnt_service_sfnt_table` |
| `808727f8` | `sfnt_table_info` | 76 |  | — | in tabella: `sfnt_service_sfnt_table` |
| `80872844` | `sfnt_get_ps_name` | 680 |  | `ft_mem_alloc`, `FT_Stream_Seek`, `FT_Stream_EnterFrame`, `FT_Stream_Read`, `ft_mem_free` +1 | in tabella: `sfnt_service_ps_name` |
| `80872aec` | `sfnt_get_interface` | 12 | Breve; unica chiamata a `ft_service_list_lookup`. Dati: `sfnt_services` | `ft_service_list_lookup` | in tabella: `sfnt_interface`, `sfnt_module_class` |
| `80872af8` | `tt_face_load_eblc` | 412 | Chiama tramite puntatore | `FT_Stream_ExtractFrame`, `FT_Stream_ReleaseFrame` | in tabella: `sfnt_interface` |
| `80872c94` | `tt_face_free_eblc` | 52 |  | `FT_Stream_ReleaseFrame` | in tabella: `sfnt_interface` |
| `80872cc8` | `tt_face_set_sbit_strike` | 12 | Breve; unica chiamata a `FT_Match_Size` | `FT_Match_Size` | in tabella: `sfnt_interface` |
| `80872cd4` | `tt_face_load_strike_metrics` | 128 |  | — | in tabella: `sfnt_interface` |
| `80872d54` | `tt_sbit_decoder_alloc_bitmap` | 260 |  | `ft_glyphslot_alloc_bitmap` | `tt_sbit_decoder_load_byte_aligned`, `tt_sbit_decoder_load_bit_aligned` |
| `80872e58` | `tt_sbit_decoder_load_metrics` | 172 |  | — | `tt_sbit_decoder_load_image` |
| `80872f04` | `tt_sbit_decoder_load_byte_aligned` | 536 |  | `tt_sbit_decoder_alloc_bitmap` | via puntatore: `tt_sbit_decoder_load_image` |
| `8087311c` | `tt_sbit_decoder_load_bit_aligned` | 592 |  | `tt_sbit_decoder_alloc_bitmap` | via puntatore: `tt_sbit_decoder_load_image` |
| `8087336c` | `tt_sbit_decoder_load_image` | 1600 | Dati: `tt_encodings.5` | `tt_sbit_decoder_load_metrics`, `FT_Stream_Seek`, `FT_Stream_ExtractFrame`, `tt_sbit_decoder_load_compound`, `FT_Stream_ReleaseFrame` | `tt_sbit_decoder_load_compound`, `tt_face_load_sbit_image` |
| `808739ac` | `tt_sbit_decoder_load_compound` | 304 |  | `tt_sbit_decoder_load_image` | `tt_sbit_decoder_load_image` |
| `80873adc` | `tt_face_load_sbit_image` | 432 | Chiama tramite puntatore | `FT_Stream_Pos`, `tt_sbit_decoder_load_image` | in tabella: `sfnt_interface` |
| `80873c8c` | `tt_face_find_bdf_prop` | 1032 |  | `strlen`, `tt_face_goto_table`, `FT_Stream_ExtractFrame`, `strncmp`, `memchr` +1 | `sfnt_get_charset_id` |
| `80874094` | `sfnt_get_charset_id` | 192 | Testi: `CHARSET_REGISTRY`, `CHARSET_ENCODING` | `tt_face_find_bdf_prop` | in tabella: `sfnt_service_bdf` |
| `80874154` | `gray_record_cell` | 224 |  | `longjmp` | `gray_set_cell`, `gray_move_to`, `gray_convert_glyph_inner` |
| `80874234` | `gray_set_cell` | 200 |  | `gray_record_cell` | `gray_render_scanline`, `gray_render_line`, `gray_move_to` |
| `808742fc` | `gray_render_scanline` | 668 |  | `gray_set_cell` | `gray_render_line` |
| `80874598` | `gray_render_line` | 772 |  | `gray_render_scanline`, `gray_set_cell` | `gray_line_to`, `gray_conic_to`, `gray_cubic_to` |
| `8087489c` | `gray_move_to` | 180 |  | `gray_record_cell`, `gray_set_cell` | in tabella: `func_interface.0` |
| `80874950` | `gray_line_to` | 48 | Breve; unica chiamata a `gray_render_line` | `gray_render_line` | in tabella: `func_interface.0` |
| `80874980` | `gray_conic_to` | 792 |  | `gray_render_line` | in tabella: `func_interface.0` |
| `80874c98` | `gray_cubic_to` | 1088 |  | `gray_render_line` | in tabella: `func_interface.0` |
| `808750d8` | `gray_render_span` | 248 | Dati: `tt_encodings.5` | `memset` | via puntatore: `gray_raster_render` |
| `808751d0` | `gray_hline` | 472 | Chiama tramite puntatore | — | `gray_raster_render` |
| `808753a8` | `gray_convert_glyph_inner` | 112 | Dati: `func_interface.0` | `setjmp`, `FT_Outline_Decompose`, `gray_record_cell` | `gray_raster_render` |
| `80875418` | `gray_raster_render` | 2048 | Chiama tramite puntatore | `gray_convert_glyph_inner`, `gray_hline` | in tabella: `ft_grays_raster` |
| `80875c18` | `gray_raster_new` | 80 |  | `ft_mem_alloc` | in tabella: `ft_grays_raster` |
| `80875c68` | `gray_raster_done` | 32 | Breve; unica chiamata a `ft_mem_free` | `ft_mem_free` | in tabella: `ft_grays_raster` |
| `80875c88` | `gray_raster_reset` | 88 |  | — | in tabella: `ft_grays_raster` |
| `80875ce0` | `ft_smooth_init` | 56 | Chiama tramite puntatore | — | in tabella: `ft_smooth_lcd_renderer_class`, `ft_smooth_lcdv_renderer_class` |
| `80875d18` | `ft_smooth_set_mode` | 20 | Chiama tramite puntatore | — | in tabella: `ft_smooth_lcd_renderer_class`, `ft_smooth_lcdv_renderer_class` |
| `80875d2c` | `ft_smooth_transform` | 144 |  | `FT_Outline_Transform`, `FT_Outline_Translate` | in tabella: `ft_smooth_lcd_renderer_class`, `ft_smooth_lcdv_renderer_class` |
| `80875dbc` | `ft_smooth_get_cbox` | 56 |  | `FT_Outline_Get_CBox` | in tabella: `ft_smooth_lcd_renderer_class`, `ft_smooth_lcdv_renderer_class` |
| `80875df4` | `ft_smooth_render_generic` | 856 | Chiama tramite puntatore | `FT_Outline_Translate`, `FT_Outline_Get_CBox`, `ft_mem_alloc`, `memcpy`, `ft_mem_free` | `ft_smooth_render`, `ft_smooth_render_lcd`, `ft_smooth_render_lcd_v` |
| `8087614c` | `ft_smooth_render` | 36 | Breve; unica chiamata a `ft_smooth_render_generic` | `ft_smooth_render_generic` | in tabella: `ft_smooth_renderer_class` |
| `80876170` | `ft_smooth_render_lcd` | 56 |  | `ft_smooth_render_generic` | in tabella: `ft_smooth_lcd_renderer_class` |
| `808761a8` | `ft_smooth_render_lcd_v` | 56 |  | `ft_smooth_render_generic` | in tabella: `ft_smooth_lcdv_renderer_class` |
| `808761e0` | `tt_get_kerning` | 68 | Chiama tramite puntatore | — | in tabella: `tt_driver_class` |
| `80876224` | `tt_size_reset` | 456 |  | `FT_MulDiv`, `FT_DivFix`, `FT_MulFix` | `tt_size_select`, `tt_size_request` |
| `808763ec` | `tt_size_select` | 148 | Chiama tramite puntatore | `FT_Select_Metrics`, `tt_size_reset` | `tt_size_request` |
| `80876480` | `tt_size_request` | 200 | Chiama tramite puntatore | `FT_Request_Metrics`, `tt_size_reset`, `tt_size_select` | in tabella: `tt_driver_class` |
| `80876548` | `tt_get_interface` | 140 | Testi: `sfnt`. Dati: `tt_services` | `ft_service_list_lookup`, `FT_Get_Module` | in tabella: `tt_driver_class` |
| `808765d4` | `tt_face_load_loca` | 204 | Chiama tramite puntatore | `FT_Stream_ExtractFrame` | `tt_face_init` |
| `808766a0` | `tt_face_get_location` | 296 |  | — | `load_truetype_glyph` |
| `808767c8` | `tt_face_done_loca` | 48 | Breve; unica chiamata a `FT_Stream_ReleaseFrame` | `FT_Stream_ReleaseFrame` | `tt_face_done` |
| `808767f8` | `tt_face_load_fpgm` | 136 | Chiama tramite puntatore | `FT_Stream_ExtractFrame` | `tt_face_init` |
| `80876880` | `tt_face_load_prep` | 136 | Chiama tramite puntatore | `FT_Stream_ExtractFrame` | `tt_face_init` |
| `80876908` | `tt_face_load_hdmx` | 532 | Chiama tramite puntatore | `FT_Stream_ExtractFrame`, `FT_Stream_ReleaseFrame`, `ft_mem_realloc` | `tt_face_init` |
| `80876b1c` | `tt_face_free_hdmx` | 68 |  | `ft_mem_free`, `FT_Stream_ReleaseFrame` | `tt_face_done` |
| `80876b60` | `tt_face_get_device_metrics` | 100 |  | — | `TT_Load_Glyph` |
| `80876bc4` | `translate_array` | 96 |  | — | `TT_Hint_Glyph`, `load_truetype_glyph` |
| `80876c24` | `TT_Access_Glyph_Frame` | 152 |  | `FT_Stream_Seek`, `FT_Stream_EnterFrame` | via puntatore: `TT_Init_Glyph_Loading` |
| `80876cbc` | `TT_Forget_Glyph_Frame` | 8 | Breve; unica chiamata a `FT_Stream_ExitFrame` | `FT_Stream_ExitFrame` | via puntatore: `TT_Init_Glyph_Loading` |
| `80876cc4` | `TT_Load_Glyph_Header` | 156 |  | — | via puntatore: `TT_Init_Glyph_Loading` |
| `80876d60` | `TT_Load_Simple_Glyph` | 1116 |  | `FT_GlyphLoader_CheckPoints`, `memcpy` | via puntatore: `TT_Init_Glyph_Loading` |
| `808771bc` | `TT_Load_Composite_Glyph` | 740 |  | `FT_GlyphLoader_CheckSubGlyphs`, `FT_Stream_Pos` | via puntatore: `TT_Init_Glyph_Loading` |
| `808774a0` | `TT_Init_Glyph_Loading` | 64 |  | — | `tt_face_init` |
| `808774e0` | `tt_prepare_zone` | 100 |  | — | `load_truetype_glyph` |
| `80877544` | `TT_Set_CodeRange` | 24 |  | — | `TT_Hint_Glyph`, `tt_size_run_prep`, `tt_size_run_fpgm` |
| `8087755c` | `tt_glyphzone_done` | 148 |  | `ft_mem_free` | `tt_glyphzone_new`, `tt_size_done_bytecode` |
| `808775f0` | `tt_glyphzone_new` | 344 |  | `ft_mem_realloc`, `tt_glyphzone_done` | `tt_size_ready_bytecode` |
| `80877748` | `tt_done_blend` | 216 |  | `ft_mem_free` | `tt_face_done` |
| `80877820` | `tt_face_done` | 196 | Chiama tramite puntatore | `tt_face_done_loca`, `tt_face_free_hdmx`, `ft_mem_free`, `FT_Stream_ReleaseFrame`, `tt_done_blend` | in tabella: `tt_driver_class` |
| `808778e4` | `TT_Clear_CodeRange` | 24 |  | — | `tt_size_run_prep`, `tt_size_run_fpgm` |
| `808778fc` | `TT_Goto_CodeRange` | 40 |  | — | `TT_Run_Context`, `tt_size_run_prep`, `tt_size_run_fpgm` |
| `80877924` | `TT_Run_Context` | 332 | Chiama tramite puntatore | `TT_Goto_CodeRange` | `TT_Hint_Glyph` |
| `80877a70` | `TT_Hint_Glyph` | 500 |  | `TT_Set_CodeRange`, `TT_Run_Context`, `memcpy`, `translate_array` | `load_truetype_glyph` |
| `80877c64` | `TT_Save_Context` | 92 |  | — | `tt_size_run_prep`, `tt_size_run_fpgm` |
| `80877cc0` | `tt_size_done_bytecode` | 176 |  | `ft_mem_free`, `tt_glyphzone_done` | `tt_size_done`, `tt_size_ready_bytecode` |
| `80877d70` | `tt_size_init` | 28 |  | — | in tabella: `tt_driver_class` |
| `80877d8c` | `tt_size_done` | 72 |  | `tt_size_done_bytecode` | in tabella: `tt_driver_class` |
| `80877dd4` | `TT_Done_Context` | 140 |  | `ft_mem_free` | `tt_driver_done`, `TT_New_Context` |
| `80877e60` | `tt_driver_done` | 72 |  | `TT_Done_Context` | in tabella: `tt_driver_class` |
| `80877ea8` | `tt_slot_init` | 12 | Breve; unica chiamata a `FT_GlyphLoader_CreateExtra` | `FT_GlyphLoader_CreateExtra` | in tabella: `tt_driver_class` |
| `80877eb4` | `TT_New_Context` | 252 |  | `ft_mem_alloc`, `ft_mem_realloc`, `TT_Done_Context`, `ft_mem_free` | `tt_driver_init` |
| `80877fb0` | `tt_driver_init` | 40 | Breve; unica chiamata a `TT_New_Context` | `TT_New_Context` | in tabella: `tt_driver_class` |
| `80877fd8` | `Update_Max` | 132 |  | `ft_mem_realloc` | `TT_Load_Context` |
| `8087805c` | `TT_Load_Context` | 796 |  | `Update_Max` | `tt_size_run_prep`, `tt_size_run_fpgm`, `TT_Load_Glyph` |
| `80878378` | `tt_size_run_prep` | 300 | Chiama tramite puntatore | `TT_Load_Context`, `TT_Set_CodeRange`, `TT_Clear_CodeRange`, `TT_Save_Context`, `TT_Goto_CodeRange` | `tt_size_ready_bytecode`, `TT_Load_Glyph` |
| `808784a4` | `tt_size_run_fpgm` | 328 | Chiama tramite puntatore | `TT_Load_Context`, `TT_Set_CodeRange`, `TT_Clear_CodeRange`, `TT_Save_Context`, `TT_Goto_CodeRange` | `tt_size_ready_bytecode` |
| `808785ec` | `tt_size_ready_bytecode` | 808 | Dati: `tt_default_graphics_state` | `ft_mem_realloc`, `tt_size_done_bytecode`, `FT_MulFix`, `tt_size_run_prep`, `tt_glyphzone_new` +1 | `TT_Load_Glyph` |
| `80878914` | `TT_MulFix14` | 96 |  | — | `TT_RunIns` |
| `80878974` | `TT_DotFix14` | 152 |  | — | `Project`, `Dual_Project` |
| `80878a0c` | `TT_VecLen` | 36 | Breve; unica chiamata a `FT_Vector_Length` | `FT_Vector_Length` | `Current_Ratio`, `Normalize` |
| `80878a30` | `Current_Ratio` | 164 |  | `FT_MulDiv`, `TT_VecLen` | `Current_Ppem`, `Read_CVT_Stretched`, `Write_CVT_Stretched`, `Move_CVT_Stretched` |
| `80878ad4` | `Current_Ppem` | 44 |  | `Current_Ratio`, `FT_MulFix` | `Ins_DELTAP`, `Ins_DELTAC`, `TT_RunIns` |
| `80878b00` | `Read_CVT` | 20 |  | — | via puntatore: `TT_RunIns` |
| `80878b14` | `Read_CVT_Stretched` | 56 |  | `Current_Ratio`, `FT_MulFix` | via puntatore: `TT_RunIns` |
| `80878b4c` | `Write_CVT` | 20 |  | — | via puntatore: `TT_RunIns` |
| `80878b60` | `Write_CVT_Stretched` | 88 |  | `Current_Ratio`, `FT_DivFix` | via puntatore: `TT_RunIns` |
| `80878bb8` | `Move_CVT` | 28 |  | — | via puntatore: `TT_RunIns` |
| `80878bd4` | `Move_CVT_Stretched` | 80 |  | `Current_Ratio`, `FT_DivFix` | via puntatore: `TT_RunIns` |
| `80878c24` | `GetShortIns` | 48 |  | — | `TT_RunIns` |
| `80878c54` | `Ins_Goto_CodeRange` | 124 |  | — | `Ins_UNKNOWN`, `TT_RunIns` |
| `80878cd0` | `Direct_Move` | 264 |  | `FT_MulDiv` | via puntatore: `Compute_Funcs` |
| `80878dd8` | `Direct_Move_Orig` | 224 |  | `FT_MulDiv` | via puntatore: `Compute_Funcs` |
| `80878eb8` | `Direct_Move_X` | 52 |  | — | via puntatore: `Compute_Funcs` |
| `80878eec` | `Direct_Move_Y` | 52 |  | — | via puntatore: `Compute_Funcs` |
| `80878f20` | `Direct_Move_Orig_X` | 32 |  | — | via puntatore: `Compute_Funcs` |
| `80878f40` | `Direct_Move_Orig_Y` | 32 |  | — | via puntatore: `Compute_Funcs` |
| `80878f60` | `Round_None` | 60 |  | — | `TT_RunIns` |
| `80878f9c` | `Round_To_Grid` | 88 |  | — | via puntatore: `TT_RunIns` |
| `80878ff4` | `Round_To_Half_Grid` | 88 |  | — | via puntatore: `TT_RunIns` |
| `8087904c` | `Round_Down_To_Grid` | 80 |  | — | via puntatore: `TT_RunIns` |
| `8087909c` | `Round_Up_To_Grid` | 88 |  | — | via puntatore: `TT_RunIns` |
| `808790f4` | `Round_To_Double_Grid` | 88 |  | — | via puntatore: `TT_RunIns` |
| `8087914c` | `Round_Super` | 120 |  | — | via puntatore: `TT_RunIns` |
| `808791c4` | `Round_Super_45` | 136 |  | — | via puntatore: `TT_RunIns` |
| `8087924c` | `SetSuperRound` | 332 |  | — | `TT_RunIns` |
| `80879398` | `Project` | 24 | Breve; unica chiamata a `TT_DotFix14` | `TT_DotFix14` | via puntatore: `Compute_Funcs` |
| `808793b0` | `Dual_Project` | 24 | Breve; unica chiamata a `TT_DotFix14` | `TT_DotFix14` | via puntatore: `Compute_Funcs` |
| `808793c8` | `Project_x` | 8 |  | — | via puntatore: `Compute_Funcs` |
| `808793d0` | `Project_y` | 8 |  | — | via puntatore: `Compute_Funcs` |
| `808793d8` | `Compute_Funcs` | 584 |  | — | `TT_RunIns` |
| `80879620` | `Normalize` | 528 |  | `TT_VecLen`, `FT_MulDiv` | `Ins_SxVTL`, `TT_RunIns` |
| `80879830` | `Ins_SxVTL` | 172 |  | `Normalize` | `TT_RunIns` |
| `808798dc` | `SkipCode` | 152 | Dati: `opcode_length` | — | `TT_RunIns` |
| `80879974` | `Compute_Point_Displacement` | 524 | Chiama tramite puntatore | `FT_MulDiv` | `TT_RunIns` |
| `80879b80` | `Move_Zp2_Point` | 256 |  | — | `TT_RunIns` |
| `80879c80` | `Ins_ISECT` | 676 |  | `FT_MulDiv` | `TT_RunIns` |
| `80879f24` | `Ins_ALIGNPTS` | 252 | Chiama tramite puntatore | — | `TT_RunIns` |
| `8087a020` | `Ins_IP` | 788 | Chiama tramite puntatore | `FT_MulDiv` | `TT_RunIns` |
| `8087a334` | `_iup_worker_interpolate` | 524 |  | `FT_MulFix`, `FT_MulDiv` | `Ins_IUP` |
| `8087a540` | `Ins_IUP` | 664 |  | `_iup_worker_interpolate` | `TT_RunIns` |
| `8087a7d8` | `Ins_DELTAP` | 456 | Chiama tramite puntatore | `Current_Ppem` | `TT_RunIns` |
| `8087a9a0` | `Ins_DELTAC` | 468 | Chiama tramite puntatore | `Current_Ppem` | `TT_RunIns` |
| `8087ab74` | `Ins_GETINFO` | 88 |  | — | `TT_RunIns` |
| `8087abcc` | `Ins_UNKNOWN` | 228 |  | `Ins_Goto_CodeRange` | `TT_RunIns` |
| `8087acb0` | `TT_RunIns` | 11028 | Dati: `func_interface.0`, `opcode_length`, `Pop_Push_Count` +2 | `Compute_Funcs`, `Round_None`, `TT_MulFix14`, `Ins_Goto_CodeRange`, `GetShortIns` +19 | via puntatore: `tt_size_ready_bytecode` |
| `8087d7c4` | `ft_var_readpackedpoints` | 452 |  | `FT_Stream_GetChar`, `ft_mem_realloc`, `FT_Stream_GetShort` | `TT_Vary_Get_Glyph_Deltas`, `tt_face_vary_cvt` |
| `8087d988` | `ft_var_readpackeddeltas` | 492 |  | `ft_mem_realloc`, `FT_Stream_GetChar`, `FT_Stream_GetShort`, `ft_mem_free` | `TT_Vary_Get_Glyph_Deltas`, `tt_face_vary_cvt` |
| `8087db74` | `ft_var_apply_tuple` | 440 |  | `FT_MulDiv` | `TT_Vary_Get_Glyph_Deltas`, `tt_face_vary_cvt` |
| `8087dd2c` | `TT_Vary_Get_Glyph_Deltas` | 1548 |  | `ft_mem_realloc`, `FT_Stream_Seek`, `FT_Stream_EnterFrame`, `ft_mem_free`, `FT_Stream_ExitFrame` +6 | `load_truetype_glyph` |
| `8087e338` | `load_truetype_glyph` | 3596 | Chiama tramite puntatore | `tt_face_get_location`, `TT_Vary_Get_Glyph_Deltas`, `ft_mem_free`, `FT_MulFix`, `FT_GlyphLoader_Add` +11 | `TT_Load_Glyph` |
| `8087f144` | `TT_Load_Glyph` | 1612 | Dati: `tt_default_graphics_state` | `memset`, `TT_Load_Context`, `FT_MulFix`, `tt_size_run_prep`, `load_truetype_glyph` +7 | `Load_Glyph` |
| `8087f790` | `Load_Glyph` | 84 |  | `TT_Load_Glyph` | in tabella: `tt_driver_class` |
| `8087f7e4` | `tt_face_vary_cvt` | 1292 | Chiama tramite puntatore | `ft_mem_free`, `FT_Stream_EnterFrame`, `FT_Stream_GetLong`, `FT_Stream_ExitFrame`, `ft_mem_realloc` +5 | `tt_face_load_cvt`, `TT_Set_MM_Blend` |
| `8087fcf0` | `tt_face_load_cvt` | 364 | Chiama tramite puntatore | `ft_mem_realloc`, `FT_Stream_EnterFrame`, `FT_Stream_ExitFrame`, `FT_Stream_GetShort`, `tt_face_vary_cvt` | `tt_face_init`, `TT_Set_MM_Blend` |
| `8087fe5c` | `tt_face_init` | 612 | Testi: `sfnt`. Dati: `trick_names.4` | `FT_Get_Module_Interface`, `FT_Stream_Seek`, `tt_face_load_hdmx`, `strstr`, `TT_Init_Glyph_Loading` +4 | in tabella: `tt_driver_class` |
| `808800c0` | `TT_Get_MM_Var` | 1340 | Testi: `Slant`, `Weight`, `Width` +1. Dati: `fvar_fields.2`, `fvaraxis_fields.3` | `ft_mem_alloc`, `memcpy`, `FT_Stream_Pos`, `FT_Stream_ReadFields`, `FT_Stream_Seek` +4 | `TT_Set_MM_Blend`, `TT_Set_Var_Design` |
| `808805fc` | `TT_Set_MM_Blend` | 1252 | Dati: `gvar_fields.1` | `memcpy`, `TT_Get_MM_Var`, `FT_Stream_Pos`, `FT_Stream_ReadFields`, `ft_mem_realloc` +8 | `TT_Set_Var_Design` |
| `80880ae0` | `TT_Set_Var_Design` | 1164 | Chiama tramite puntatore | `ft_mem_free`, `ft_mem_realloc`, `FT_MulDiv`, `TT_Get_MM_Var`, `TT_Set_MM_Blend` +4 | in tabella: `tt_service_gx_multi_masters` |
| `80880f6c` | `FTMgr_FaceRequester` | 324 | Testi: `Error loading KEEP table %d` | `DPM_MallocMemory`, `FT_New_Face`, `FT_Select_Charmap`, `HB_Load_Keep_Table`, `AppMgr_Printf` | via puntatore: `FTMgr_Initialize` |
| `808810b0` | `FTMgr_ResetCache` | 144 |  | `FTC_Manager_RemoveFaceID`, `FTC_Manager_Reset`, `HB_Done_Keep_Table` | `FTMgr_Shutdown` |
| `80881140` | `FTMgr_Initialize` | 148 |  | `FT_Init_FreeType`, `FTC_Manager_New`, `FTC_ImageCache_New` | `FontMgr_Initialize` |
| `808811d4` | `FTMgr_Shutdown` | 104 |  | `FTMgr_ResetCache`, `FTC_Manager_Done`, `FT_Done_FreeType`, `HB_FreeFace` | `FontMgr_Shutdown` |
| `8088123c` | `FTMgr_GetLineHeight` | 156 |  | `FTC_Manager_LookupSize` | `FontMgr_GetLineHeight`, `FTMgr_CalcGlyphRect`, `FTMgr_DrawString` |
| `808812d8` | `FTMgr_GetOutlineSize` | 180 |  | `FTC_Manager_LookupSize`, `FT_MulFix` | `FontMgr_CalcStartPos` |
| `8088138c` | `FTMgr_BlitGlyph` | 1728 | Chiama tramite puntatore | — | `FTMgr_DrawChar` |
| `80881a4c` | `FTMgr_IsColorLowLuma` | 88 | Chiama tramite puntatore | — | `FTMgr_DrawChar` |
| `80881aa4` | `FTMgr_Embolden` | 60 |  | `FT_Bitmap_Embolden` | `FTMgr_DrawChar` |
| `80881ae0` | `FTMgr_DrawChar` | 2784 | Chiama tramite puntatore | `FTC_Manager_LookupSize`, `FTC_ImageCache_Lookup`, `FT_Glyph_Copy`, `FT_MulFix`, `OSDMgr_DrawHLine` +8 | `FTMgr_DrawString` |
| `808825c0` | `FTMgr_CalcCharRect` | 496 |  | `FTC_Manager_LookupSize`, `FTC_ImageCache_Lookup`, `FT_Glyph_Copy`, `FT_Done_Glyph`, `FT_Get_Char_Index` +2 | `FTMgr_CalcLineWidth`, `FTMgr_CalcGlyphRect` |
| `808827b0` | `FTMgr_CalcLineWidth` | 504 |  | `FTC_Manager_LookupSize`, `FT_Get_Char_Index`, `FT_Get_Kerning`, `FTMgr_CalcCharRect` | `FTMgr_DrawString` |
| `808829a8` | `FTMgr_CalcGlyphRect` | 1088 |  | `FTMgr_GetLineHeight`, `FTC_Manager_LookupSize`, `FT_Get_Char_Index`, `FTMgr_CalcCharRect`, `FT_Get_Kerning` | `FTMgr_CalcStringRect`, `FTMgr_DrawString` |
| `80882de8` | `FTMgr_CalcStringRect` | 264 |  | `FTC_Manager_LookupSize`, `OTLMgr_Shape`, `FTMgr_CalcGlyphRect`, `DPM_FreeMemory` | `FontMgr_CalcStringRect` |
| `80882ef0` | `FTMgr_GetStringIndicies` | 312 |  | `FTC_Manager_LookupSize`, `OTLMgr_Shape`, `DPM_FreeMemory` | `FontMgr_GetStringIndicies` |
| `80883028` | `FTMgr_DrawString` | 1520 |  | `FTMgr_GetLineHeight`, `PW_ASSERT`, `OSDMgr_GetTransColor`, `FTC_Manager_LookupSize`, `FT_Get_Char_Index` +6 | `FontMgr_DrawString` |
| `80883618` | `FT_Add_Default_Modules` | 76 | Dati: `ft_default_modules` | `FT_Add_Module` | `FT_Init_FreeType` |
| `80883664` | `FT_Init_FreeType` | 144 |  | `FT_New_Memory`, `FT_New_Library`, `FT_Done_Memory`, `FT_Add_Default_Modules` | `FTMgr_Initialize` |
| `808836f4` | `FT_Done_FreeType` | 52 |  | `FT_Done_Library`, `FT_Done_Memory` | `FTMgr_Shutdown` |
