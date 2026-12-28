# Librerie generiche: funzioni, parte 4 di 6

[Inizio](../README.md) · [Librerie generiche](README.md) · [precedente](funzioni-03.md) · [successiva](funzioni-05.md)

## FreeType e gestione font

400 funzioni, da `80854750` a `80869408`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80854750` | `SingleRotateWithLeft` | 172 |  | — | `OTLMgr_InsertNode` |
| `808547fc` | `SingleRotateWithRight` | 172 |  | — | `OTLMgr_InsertNode` |
| `808548a8` | `OTLMgr_InsertNode` | 624 |  | `SingleRotateWithLeft`, `SingleRotateWithRight`, `DPM_MallocMemory`, `memcpy` | `OTLMgr_Shape` |
| `80854b18` | `OTLMgr_GetNumGlyphs` | 76 |  | — | `OTLMgr_Shape` |
| `80854b64` | `OTLMgr_SwapChildren` | 112 |  | — | `OTLMgr_Shape` |
| `80854bd4` | `OTLMgr_BuildGlyphArray` | 136 |  | `memcpy` | `OTLMgr_Shape` |
| `80854c5c` | `OTLMgr_DeleteTree` | 116 |  | `DPM_FreeMemory` | `OTLMgr_Shape` |
| `80854cd0` | `FT_Stream_Seek` | 116 | Chiama tramite puntatore | — | `_sw_ft_seek`, `FT_Raccess_Guess`, `FT_Stream_Skip`, `FT_Raccess_Get_HeaderInfo`, `FT_Raccess_Get_DataOffsets` +16 |
| `80854d44` | `_sw_ft_seek` | 24 |  | `FT_Stream_Seek` | `_sw_ftglue_face_goto_table`, `HB_Load_Keep_Table` |
| `80854d5c` | `_sw_ft_pos` | 8 |  | — | `HB_Load_Keep_Table` |
| `80854d64` | `FT_Stream_GetLong` | 84 |  | — | `_sw_ftglue_face_goto_table`, `HB_Load_Keep_Table`, `tt_face_load_font_dir`, `sfnt_init_face`, `tt_face_vary_cvt` +3 |
| `80854db8` | `FT_Stream_GetShort` | 56 |  | — | `_sw_ftglue_face_goto_table`, `HB_Load_Keep_Table`, `tt_face_load_gasp`, `ft_var_readpackedpoints`, `ft_var_readpackeddeltas` +6 |
| `80854df0` | `HB_Done_Keep_Table` | 80 |  | `_hb_free` | `FTMgr_ResetCache` |
| `80854e40` | `UNICODE_Properties` | 160 | Dati: `uc_property_trie`, `uc_properties`, `t1_standard_encoding` | — | `HB_GetGraphemeClass`, `HB_GetWordClass`, `HB_GetSentenceClass`, `HB_GetLineBreakClass`, `HB_GetGraphemeAndLineBreakClass` +4 |
| `80854ee0` | `HB_GetGraphemeClass` | 32 | Breve; unica chiamata a `UNICODE_Properties` | `UNICODE_Properties` | — |
| `80854f00` | `HB_GetWordClass` | 32 | Breve; unica chiamata a `UNICODE_Properties` | `UNICODE_Properties` | — |
| `80854f20` | `HB_GetSentenceClass` | 32 | Breve; unica chiamata a `UNICODE_Properties` | `UNICODE_Properties` | — |
| `80854f40` | `HB_GetLineBreakClass` | 44 | Breve; unica chiamata a `UNICODE_Properties` | `UNICODE_Properties` | — |
| `80854f6c` | `HB_GetGraphemeAndLineBreakClass` | 64 |  | `UNICODE_Properties` | `HB_GetCharAttributes` |
| `80854fac` | `HB_GetUnicodeCharProperties` | 64 |  | `UNICODE_Properties` | `HB_HeuristicSetGlyphAttributes`, `HB_HebrewShape` |
| `80854fec` | `HB_GetUnicodeCharCategory` | 32 | Breve; unica chiamata a `UNICODE_Properties` | `UNICODE_Properties` | `arabicGroup`, `HB_IndicShape`, `HB_ArabicShape` |
| `8085500c` | `HB_GetUnicodeCharCombiningClass` | 32 | Breve; unica chiamata a `UNICODE_Properties` | `UNICODE_Properties` | `HB_ArabicShape` |
| `8085502c` | `HB_GetMirroredChar` | 52 |  | `UNICODE_Properties` | `HB_ArabicShape` |
| `80855060` | `getChar` | 112 |  | — | `hb_stringToGlyphs`, `hb_canRender` |
| `808550d0` | `FT_Load_Sfnt_Table` | 236 | Testi: `sfnt-table` | — | `hb_getSFntTable` |
| `808551bc` | `hb_getSFntTable` | 92 |  | `FT_Load_Sfnt_Table` | via puntatore: `OTLMgr_GetFontFace` |
| `80855218` | `FT_Get_Char_Index` | 68 | Chiama tramite puntatore | — | `hb_stringToGlyphs`, `hb_canRender`, `FT_Get_First_Char`, `FT_Load_Char`, `af_face_globals_new` +7 |
| `8085525c` | `hb_stringToGlyphs` | 368 |  | `getChar`, `FT_Get_Char_Index` | in tabella: `hb_fontClass` |
| `808553cc` | `hb_getAdvances` | 32 |  | — | in tabella: `hb_fontClass` |
| `808553ec` | `hb_canRender` | 228 |  | `getChar`, `FT_Get_Char_Index` | in tabella: `hb_fontClass` |
| `808554d0` | `hb_getGlyphMetrics` | 28 |  | — | in tabella: `hb_fontClass` |
| `808554ec` | `hb_getFontMetric` | 8 | Restituisce sempre 0 | — | in tabella: `hb_fontClass` |
| `808554f4` | `OTL_GetCharType` | 676 |  | — | `OTL_GetSubString` |
| `80855798` | `OTL_GetSubString` | 256 |  | `SW_strlen`, `OTL_GetCharType` | `OTLMgr_Shape` |
| `80855898` | `OTLMgr_ReverseGlyphs` | 80 |  | — | `OTLMgr_Shape` |
| `808558e8` | `OTLMgr_GetFontFace` | 152 |  | `HB_FreeFace`, `HB_NewFace` | `OTLMgr_Shape` |
| `80855980` | `af_sort_pos` | 92 |  | — | `af_latin_metrics_init` |
| `808559dc` | `af_sort_widths` | 152 |  | — | `af_latin_metrics_init_widths` |
| `80855a74` | `FT_Get_Next_Char` | 108 | Chiama tramite puntatore | — | `FT_Get_First_Char`, `af_face_globals_new` |
| `80855ae0` | `FT_Set_Charmap` | 84 |  | — | `af_face_globals_new`, `af_cjk_metrics_init`, `af_latin_metrics_init`, `FTC_CMapCache_Lookup` |
| `80855b34` | `ft_mem_free` | 28 | Chiama tramite puntatore | — | `FT_Stream_ExitFrame`, `af_face_globals_free`, `af_glyph_hints_done`, `FT_GlyphLoader_Reset`, `FT_GlyphLoader_Done` +69 |
| `80855b50` | `FT_Stream_ExitFrame` | 88 |  | `ft_mem_free` | `_sw_ft_forget_frame`, `FT_Stream_ReadFields`, `tt_face_load_font_dir`, `tt_face_load_name`, `tt_face_load_gasp` +9 |
| `80855ba8` | `_sw_ft_forget_frame` | 32 | Breve; unica chiamata a `FT_Stream_ExitFrame` | `FT_Stream_ExitFrame` | `_sw_ftglue_face_goto_table`, `HB_Load_Keep_Table` |
| `80855bc8` | `af_face_globals_free` | 188 | Dati: `af_script_classes` | `ft_mem_free` | via puntatore: `af_loader_reset` |
| `80855c84` | `af_glyph_hints_dump_points` | 8 | Vuota: non fa nulla | — | — |
| `80855c8c` | `af_glyph_hints_dump_segments` | 8 | Vuota: non fa nulla | — | — |
| `80855c94` | `af_glyph_hints_dump_edges` | 8 | Vuota: non fa nulla | — | — |
| `80855c9c` | `af_direction_compute` | 188 |  | — | `af_glyph_hints_reload` |
| `80855d58` | `ft_corner_orientation` | 352 |  | — | `ps_hints_apply` |
| `80855eb8` | `af_glyph_hints_init` | 60 |  | `memset` | `af_loader_init`, `af_latin_metrics_init_widths` |
| `80855ef4` | `af_glyph_hints_done` | 192 |  | `ft_mem_free` | `af_loader_done`, `af_latin_metrics_init_widths` |
| `80855fb4` | `af_glyph_hints_rescale` | 16 |  | — | `af_dummy_hints_init`, `af_latin_hints_init`, `af_cjk_hints_init`, `af_latin_metrics_init_widths` |
| `80855fc4` | `FT_MulFix` | 160 |  | — | `af_latin_hints_compute_blue_edges`, `FT_Vector_Transform`, `FT_Matrix_Invert`, `af_glyph_hints_align_strong_points`, `af_latin_metrics_scale_dim` +24 |
| `80856064` | `ft_corner_is_flat` | 112 |  | — | `af_glyph_hints_reload`, `ps_hints_apply` |
| `808560d4` | `af_glyph_hints_save` | 148 |  | — | `af_cjk_hints_apply`, `af_latin_hints_apply` |
| `80856168` | `af_glyph_hints_align_edge_points` | 220 |  | — | `af_latin_hints_apply` |
| `80856244` | `af_dummy_hints_init` | 32 | Breve; unica chiamata a `af_glyph_hints_rescale` | `af_glyph_hints_rescale` | in tabella: `af_dummy_script_class` |
| `80856264` | `af_dummy_hints_apply` | 8 | Restituisce sempre 0 | — | in tabella: `af_dummy_script_class` |
| `8085626c` | `af_latin_hints_link_segments` | 432 |  | — | `af_latin_hints_detect_features`, `af_latin_metrics_init_widths` |
| `8085641c` | `af_latin_hints_compute_blue_edges` | 440 |  | `FT_MulFix` | `af_latin_hints_apply` |
| `808565d4` | `af_latin_hints_init` | 200 |  | `af_glyph_hints_rescale` | in tabella: `af_latin_script_class` |
| `8085669c` | `af_latin_compute_stem_width` | 628 |  | — | `af_latin_align_linked_edge`, `af_latin_hint_edges` |
| `80856910` | `af_latin_align_linked_edge` | 84 |  | `af_latin_compute_stem_width` | `af_latin_hint_edges` |
| `80856964` | `af_cjk_metrics_scale_dim` | 60 |  | — | `af_cjk_metrics_scale` |
| `808569a0` | `af_cjk_metrics_scale` | 120 |  | `af_cjk_metrics_scale_dim` | `af_indic_metrics_scale` |
| `80856a18` | `af_cjk_hints_init` | 160 |  | `af_glyph_hints_rescale` | `af_indic_hints_init` |
| `80856ab8` | `af_cjk_compute_stem_width` | 540 |  | — | `af_hint_normal_stem`, `af_cjk_hints_apply` |
| `80856cd4` | `af_cjk_align_serif_edge` | 28 |  | — | `af_cjk_hints_apply` |
| `80856cf0` | `af_hint_normal_stem` | 788 |  | `af_cjk_compute_stem_width` | `af_cjk_hints_apply` |
| `80857004` | `af_indic_metrics_scale` | 8 | Breve; unica chiamata a `af_cjk_metrics_scale` | `af_cjk_metrics_scale` | in tabella: `af_indic_script_class` |
| `8085700c` | `af_indic_hints_init` | 8 | Breve; unica chiamata a `af_cjk_hints_init` | `af_cjk_hints_init` | in tabella: `af_indic_script_class` |
| `80857014` | `FT_GlyphLoader_Rewind` | 84 |  | — | `FT_GlyphLoader_Reset`, `af_loader_reset`, `af_loader_load_g`, `TT_Load_Glyph` |
| `80857068` | `FT_Vector_Transform` | 164 |  | `FT_MulFix` | `FT_Outline_Transform`, `FT_Load_Glyph`, `af_loader_load_g`, `FT_Glyph_Transform`, `load_truetype_glyph` |
| `8085710c` | `FT_Outline_Translate` | 72 |  | — | `af_loader_load_g`, `ft_outline_glyph_transform`, `ft_smooth_transform`, `ft_smooth_render_generic`, `TT_Load_Glyph` |
| `80857154` | `FT_Outline_Transform` | 148 |  | `FT_Vector_Transform` | `af_loader_load_g`, `ft_outline_glyph_transform`, `ft_smooth_transform` |
| `808571e8` | `FT_Outline_Get_CBox` | 224 |  | — | `af_loader_load_g`, `ft_outline_glyph_bbox`, `ft_smooth_get_cbox`, `ft_smooth_render_generic`, `TT_Load_Glyph` |
| `808572c8` | `FT_RoundFix` | 52 |  | — | — |
| `808572fc` | `FT_CeilFix` | 52 |  | — | — |
| `80857330` | `FT_FloorFix` | 40 |  | — | — |
| `80857358` | `ft_div64by32` | 104 |  | — | `FT_DivFix`, `FT_MulDiv`, `FT_MulDiv_No_Round` |
| `808573c0` | `FT_DivFix` | 184 |  | `ft_div64by32` | `FT_Matrix_Invert`, `af_glyph_hints_align_strong_points`, `FT_Select_Metrics`, `FT_Request_Metrics`, `FT_Tan` +8 |
| `80857478` | `FT_Matrix_Invert` | 184 |  | `FT_MulFix`, `FT_DivFix` | `af_loader_load_g` |
| `80857530` | `af_glyph_hints_align_strong_points` | 708 |  | `FT_MulFix`, `FT_DivFix` | `af_cjk_hints_apply`, `af_latin_hints_apply` |
| `808577f4` | `FT_MulDiv` | 348 |  | `ft_div64by32` | `FT_Outline_Get_Orientation`, `af_latin_hint_edges`, `af_latin_metrics_scale_dim`, `af_iup_interp`, `FT_Request_Metrics` +16 |
| `80857950` | `FT_Outline_Get_Orientation` | 876 |  | `FT_MulDiv` | `FT_Outline_Embolden`, `af_glyph_hints_reload` |
| `80857cbc` | `af_latin_hint_edges` | 1896 |  | `af_latin_compute_stem_width`, `af_latin_align_linked_edge`, `FT_MulDiv` | `af_latin_hints_apply` |
| `80858424` | `af_latin_metrics_scale_dim` | 740 |  | `FT_MulFix`, `FT_MulDiv` | `af_latin_metrics_scale` |
| `80858708` | `af_latin_metrics_scale` | 80 |  | `af_latin_metrics_scale_dim` | in tabella: `af_latin_script_class` |
| `80858758` | `af_iup_interp` | 444 |  | `FT_MulDiv` | `af_glyph_hints_align_weak_points` |
| `80858914` | `af_glyph_hints_align_weak_points` | 760 |  | `af_iup_interp` | `af_cjk_hints_apply`, `af_latin_hints_apply` |
| `80858c0c` | `FT_MulDiv_No_Round` | 312 |  | `ft_div64by32` | `TT_RunIns` |
| `80858d44` | `FT_SqrtFixed` | 84 |  | — | `load_truetype_glyph` |
| `80858d98` | `FT_GlyphLoader_Reset` | 144 |  | `ft_mem_free`, `FT_GlyphLoader_Rewind` | `FT_GlyphLoader_Done` |
| `80858e28` | `FT_GlyphLoader_Done` | 64 |  | `FT_GlyphLoader_Reset`, `ft_mem_free` | `af_loader_done`, `ft_glyphslot_done`, `FT_Remove_Module`, `FT_Add_Module` |
| `80858e68` | `af_loader_done` | 60 |  | `af_glyph_hints_done`, `FT_GlyphLoader_Done` | `af_autofitter_done` |
| `80858ea4` | `af_autofitter_done` | 8 | Breve; unica chiamata a `af_loader_done` | `af_loader_done` | in tabella: `autofit_module_class` |
| `80858eac` | `FT_GlyphLoader_Adjust_Points` | 108 |  | — | `FT_GlyphLoader_Prepare`, `FT_GlyphLoader_CheckPoints`, `FT_GlyphLoader_CopyPoints`, `FT_GlyphLoader_CreateExtra` |
| `80858f18` | `FT_GlyphLoader_Adjust_Subglyphs` | 28 |  | — | `FT_GlyphLoader_Prepare`, `FT_GlyphLoader_CheckSubGlyphs` |
| `80858f34` | `FT_GlyphLoader_Prepare` | 56 |  | `FT_GlyphLoader_Adjust_Points`, `FT_GlyphLoader_Adjust_Subglyphs` | `FT_GlyphLoader_Add` |
| `80858f6c` | `FT_GlyphLoader_Add` | 136 |  | `FT_GlyphLoader_Prepare` | `af_loader_load_g`, `load_truetype_glyph` |
| `80858ff4` | `FT_Get_Sfnt_Name_Count` | 40 |  | — | — |
| `8085901c` | `ft_service_list_lookup` | 148 |  | `strcmp` | `psnames_get_service`, `sfnt_get_interface`, `tt_get_interface` |
| `808590b0` | `ft_validator_init` | 24 |  | — | `tt_face_build_cmaps` |
| `808590c8` | `ft_validator_run` | 8 | Restituisce sempre -1 | — | — |
| `808590d0` | `ft_validator_error` | 24 | Breve; unica chiamata a `longjmp` | `longjmp` | `tt_cmap0_validate`, `tt_cmap2_validate`, `tt_cmap4_validate`, `tt_cmap6_validate`, `tt_cmap8_validate` +2 |
| `808590e8` | `FT_Stream_OpenMemory` | 28 |  | — | `FT_Stream_New`, `open_face_from_buffer` |
| `80859104` | `FT_Stream_Close` | 36 | Chiama tramite puntatore | — | `FT_Stream_Free`, `open_face_from_buffer` |
| `80859128` | `FT_Stream_Free` | 108 |  | `FT_Stream_Close`, `ft_mem_free` | `destroy_face`, `raccess_guess_linux_double_from_file_na…`, `FT_Attach_Stream`, `FT_Open_Face` |
| `80859194` | `ft_glyphslot_free_bitmap` | 108 |  | `ft_mem_free` | `ft_glyphslot_set_bitmap`, `ft_glyphslot_done`, `FT_Load_Glyph` |
| `80859200` | `ft_glyphslot_set_bitmap` | 52 |  | `ft_glyphslot_free_bitmap` | — |
| `80859234` | `ft_glyphslot_done` | 208 | Chiama tramite puntatore | `ft_glyphslot_free_bitmap`, `ft_mem_free`, `FT_GlyphLoader_Done` | `FT_Done_GlyphSlot`, `FT_New_GlyphSlot` |
| `80859304` | `FT_Done_GlyphSlot` | 160 |  | `ft_glyphslot_done`, `ft_mem_free` | `destroy_face` |
| `808593a4` | `FT_Set_Transform` | 220 |  | — | — |
| `80859480` | `FT_Outline_Check` | 140 |  | — | `FT_Load_Glyph` |
| `8085950c` | `destroy_size` | 196 | Chiama tramite puntatore | `ft_mem_free` | `FT_Done_Size` |
| `808595d0` | `ft_cmap_done_internal` | 112 | Chiama tramite puntatore | `ft_mem_free` | `destroy_charmaps`, `FT_CMap_New`, `FT_CMap_Done` |
| `80859640` | `destroy_charmaps` | 148 |  | `ft_cmap_done_internal`, `ft_mem_free` | `destroy_face`, `open_face` |
| `808596d4` | `FT_List_Finalize` | 152 | Chiama tramite puntatore | `ft_mem_free` | `destroy_face`, `FT_Remove_Module` |
| `8085976c` | `destroy_face` | 308 | Chiama tramite puntatore | `FT_Done_GlyphSlot`, `FT_List_Finalize`, `destroy_charmaps`, `FT_Stream_Free`, `ft_mem_free` | `FT_Done_Face` |
| `808598a0` | `find_unicode_charmap` | 184 |  | — | `FT_Select_Charmap`, `open_face` |
| `80859958` | `FT_Select_Charmap` | 124 |  | `find_unicode_charmap` | `af_face_globals_new`, `af_cjk_metrics_init`, `af_latin_metrics_init`, `FTMgr_FaceRequester` |
| `808599d4` | `memory_stream_close` | 56 |  | `ft_mem_free` | via puntatore: `open_face_from_buffer` |
| `80859a0c` | `FT_Get_Module` | 152 |  | `strcmp` | `FT_Get_Module_Interface`, `FT_Get_TrueType_Engine_Type`, `open_face_from_buffer`, `tt_get_interface` |
| `80859aa4` | `FT_Stream_ReadLong` | 232 | Chiama tramite puntatore | — | `raccess_guess_apple_generic`, `FT_Raccess_Get_DataOffsets`, `IsMacResource`, `tt_face_load_font_dir`, `sfnt_init_face` |
| `80859b8c` | `FT_Stream_ReadShort` | 208 | Chiama tramite puntatore | — | `raccess_guess_apple_generic`, `FT_Raccess_Get_HeaderInfo`, `FT_Raccess_Get_DataOffsets`, `IsMacResource`, `tt_face_get_metrics` +1 |
| `80859c5c` | `FT_Raccess_Guess` | 300 | Dati: `uc_property_trie` | `FT_Stream_Seek` | `FT_Open_Face` |
| `80859d88` | `FT_List_Add` | 40 |  | — | `FT_New_Size`, `FT_Add_Module`, `FT_Open_Face` |
| `80859db0` | `FT_List_Find` | 44 |  | — | `FT_Done_Face`, `FT_Done_Size`, `FT_Set_Renderer`, `FT_Remove_Module` |
| `80859ddc` | `FT_List_Remove` | 44 |  | — | `FT_Done_Face`, `FT_Done_Size`, `FT_Remove_Module` |
| `80859e08` | `FT_Done_Face` | 204 |  | `FT_List_Find`, `FT_List_Remove`, `ft_mem_free`, `destroy_face` | `FT_Done_Library`, `FT_Open_Face`, `ftc_face_node_done` |
| `80859ed4` | `FT_Done_Size` | 272 |  | `FT_List_Find`, `FT_List_Remove`, `ft_mem_free`, `destroy_size` | `ftc_scaler_lookup_size`, `ftc_size_node_done`, `ftc_size_node_reset`, `ftc_face_node_init` |
| `80859fe4` | `FT_Match_Size` | 324 |  | — | `FT_Request_Size`, `tt_face_set_sbit_strike` |
| `8085a128` | `ft_synthesize_vertical_metrics` | 160 |  | — | — |
| `8085a1c8` | `ft_recompute_scaled_metrics` | 160 |  | `FT_MulFix` | `FT_Select_Metrics`, `FT_Request_Metrics` |
| `8085a268` | `FT_Select_Metrics` | 220 |  | `FT_DivFix`, `ft_recompute_scaled_metrics` | `FT_Select_Size`, `tt_size_select` |
| `8085a344` | `FT_Request_Metrics` | 804 | Dati: `uc_property_trie` | `FT_DivFix`, `FT_MulDiv`, `ft_recompute_scaled_metrics`, `FT_MulFix` | `FT_Request_Size`, `tt_size_request` |
| `8085a668` | `FT_Select_Size` | 116 | Chiama tramite puntatore | `FT_Select_Metrics` | `FT_Request_Size` |
| `8085a6dc` | `FT_Request_Size` | 228 | Chiama tramite puntatore | `FT_Request_Metrics`, `FT_Match_Size`, `FT_Select_Size` | `FT_Set_Char_Size`, `FT_Set_Pixel_Sizes` |
| `8085a7c0` | `FT_Set_Char_Size` | 128 |  | `FT_Request_Size` | `ftc_scaler_lookup_size` |
| `8085a840` | `FT_Set_Pixel_Sizes` | 208 |  | `FT_Request_Size` | `ftc_scaler_lookup_size` |
| `8085a910` | `FT_Get_Kerning` | 316 | Chiama tramite puntatore | `FT_MulFix`, `FT_MulDiv` | `FTMgr_DrawChar`, `FTMgr_CalcLineWidth`, `FTMgr_CalcGlyphRect` |
| `8085aa4c` | `FT_Get_Track_Kerning` | 176 | Testi: `kerning` | — | — |
| `8085aafc` | `FT_Get_Charmap_Index` | 56 |  | — | — |
| `8085ab34` | `FT_Get_First_Char` | 136 |  | `FT_Get_Char_Index`, `FT_Get_Next_Char` | — |
| `8085abbc` | `FT_Get_Name_Index` | 212 | Testi: `glyph-dict` | — | — |
| `8085ac90` | `FT_Get_Glyph_Name` | 280 | Testi: `glyph-dict` | — | — |
| `8085ada8` | `FT_Get_Postscript_Name` | 208 | Testi: `postscript-font-name` | — | — |
| `8085ae78` | `FT_Get_Sfnt_Table` | 144 | Testi: `sfnt-table` | — | — |
| `8085af08` | `FT_Sfnt_Table_Info` | 212 | Testi: `sfnt-table` | — | — |
| `8085afdc` | `FT_Get_CMap_Language_ID` | 152 | Testi: `tt-cmaps` | — | — |
| `8085b074` | `FT_Get_CMap_Format` | 164 | Testi: `tt-cmaps` | — | — |
| `8085b118` | `FT_Activate_Size` | 52 |  | — | `ftc_scaler_lookup_size`, `ftc_size_node_compare` |
| `8085b14c` | `FT_Lookup_Renderer` | 92 |  | — | `ft_set_current_renderer`, `FT_Get_Renderer`, `FT_Render_Glyph_Internal`, `FT_Load_Glyph`, `FT_Outline_Render` +1 |
| `8085b1a8` | `ft_set_current_renderer` | 52 |  | `FT_Lookup_Renderer` | `FT_Remove_Module`, `FT_Add_Module` |
| `8085b1dc` | `FT_Get_Renderer` | 8 | Breve; unica chiamata a `FT_Lookup_Renderer` | `FT_Lookup_Renderer` | — |
| `8085b1e4` | `FT_List_Up` | 64 |  | — | `FT_Set_Renderer` |
| `8085b224` | `FT_Set_Renderer` | 212 | Chiama tramite puntatore | `FT_List_Find`, `FT_List_Up` | `FT_Render_Glyph_Internal`, `FT_Outline_Render` |
| `8085b2f8` | `FT_Render_Glyph_Internal` | 284 | Chiama tramite puntatore | `FT_Lookup_Renderer`, `FT_Set_Renderer` | `FT_Render_Glyph`, `FT_Glyph_To_Bitmap` |
| `8085b414` | `FT_Render_Glyph` | 36 |  | `FT_Render_Glyph_Internal` | `FT_Load_Glyph` |
| `8085b438` | `FT_Load_Glyph` | 1232 | Chiama tramite puntatore | `ft_glyphslot_free_bitmap`, `FT_Lookup_Renderer`, `FT_Vector_Transform`, `FT_Render_Glyph`, `FT_MulDiv` +1 | `FT_Load_Char`, `hb_getPointInOutline`, `af_loader_load_g`, `af_latin_metrics_init_widths`, `af_latin_metrics_init` +2 |
| `8085b908` | `FT_Load_Char` | 140 |  | `FT_Load_Glyph`, `FT_Get_Char_Index` | — |
| `8085b994` | `hb_getPointInOutline` | 176 |  | `FT_Load_Glyph` | in tabella: `hb_fontClass` |
| `8085ba44` | `FT_Remove_Module` | 544 | Chiama tramite puntatore | `ft_mem_free`, `FT_List_Finalize`, `FT_GlyphLoader_Done`, `FT_List_Find`, `FT_List_Remove` +1 | `FT_Done_Library`, `FT_Add_Module` |
| `8085bc64` | `FT_Get_Module_Interface` | 48 |  | `FT_Get_Module` | `sfnt_init_face`, `tt_face_init` |
| `8085bc94` | `ft_module_get_service` | 212 | Chiama tramite puntatore | — | `FT_Get_TrueType_Engine_Type`, `sfnt_init_face` |
| `8085bd68` | `FT_Library_Version` | 60 |  | — | — |
| `8085bda4` | `FT_Done_Library` | 288 | Chiama tramite puntatore | `FT_Done_Face`, `FT_Remove_Module`, `ft_mem_free` | `FT_Done_FreeType` |
| `8085bec4` | `FT_Set_Debug_Hook` | 44 |  | — | — |
| `8085bef0` | `FT_Get_TrueType_Engine_Type` | 88 | Testi: `truetype`, `truetype-engine` | `FT_Get_Module`, `ft_module_get_service` | — |
| `8085bf48` | `FT_Get_SubGlyph_Info` | 136 |  | — | — |
| `8085bfd0` | `FT_Outline_Decompose` | 1116 | Chiama tramite puntatore | — | `gray_convert_glyph_inner` |
| `8085c42c` | `FT_Outline_Done_Internal` | 184 | Dati: `null_outline` | `ft_mem_free` | `FT_Outline_Done`, `FT_Outline_New_Internal` |
| `8085c4e4` | `FT_Outline_Copy` | 204 |  | `memcpy` | `ft_outline_glyph_init`, `ft_outline_glyph_copy` |
| `8085c5b0` | `FT_Outline_Done` | 24 |  | `FT_Outline_Done_Internal` | `ft_outline_glyph_done` |
| `8085c5c8` | `FT_Outline_Reverse` | 236 |  | — | — |
| `8085c6b4` | `FT_Outline_Render` | 260 | Chiama tramite puntatore | `FT_Lookup_Renderer`, `FT_Set_Renderer` | `FT_Outline_Get_Bitmap` |
| `8085c7b8` | `FT_Outline_Get_Bitmap` | 104 |  | `FT_Outline_Render` | — |
| `8085c820` | `FT_Angle_Diff` | 80 |  | — | `FT_Outline_Embolden` |
| `8085c870` | `FT_Stream_Skip` | 12 | Breve; unica chiamata a `FT_Stream_Seek` | `FT_Stream_Seek` | `raccess_guess_apple_generic`, `FT_Raccess_Get_HeaderInfo`, `FT_Raccess_Get_DataOffsets` |
| `8085c87c` | `raccess_guess_apple_generic` | 344 |  | `FT_Stream_ReadLong`, `FT_Stream_Skip`, `FT_Stream_ReadShort` | `raccess_guess_apple_double`, `raccess_guess_apple_single` |
| `8085c9d4` | `raccess_guess_apple_double` | 16 | Breve; unica chiamata a `raccess_guess_apple_generic` | `raccess_guess_apple_generic` | `raccess_guess_linux_double_from_file_na…` |
| `8085c9e4` | `raccess_guess_apple_single` | 16 | Breve; unica chiamata a `raccess_guess_apple_generic` | `raccess_guess_apple_generic` | in tabella: `uc_property_trie` |
| `8085c9f4` | `FT_Stream_Pos` | 8 |  | — | `tt_face_load_font_dir`, `tt_face_load_name`, `tt_face_load_hmtx`, `sfnt_init_face`, `tt_face_load_sbit_image` +4 |
| `8085c9fc` | `FT_Stream_ReadAt` | 164 | Chiama tramite puntatore | `memcpy` | `FT_Stream_Read`, `tt_face_load_any` |
| `8085caa0` | `FT_Stream_Read` | 20 | Breve; unica chiamata a `FT_Stream_ReadAt` | `FT_Stream_ReadAt` | `FT_Raccess_Get_HeaderInfo`, `FT_Get_Sfnt_Name`, `FT_Open_Face`, `IsMacResource`, `tt_face_get_name` +2 |
| `8085cab4` | `FT_Raccess_Get_HeaderInfo` | 512 |  | `FT_Stream_Seek`, `FT_Stream_Read`, `FT_Stream_Skip`, `FT_Stream_ReadShort` | `IsMacResource` |
| `8085ccb4` | `FT_Stream_TryRead` | 156 | Chiama tramite puntatore | `memcpy` | — |
| `8085cd50` | `FT_Stream_ReleaseFrame` | 76 |  | `ft_mem_free` | `tt_face_done_kern`, `tt_face_free_bdf_props`, `sfnt_done_face`, `tt_face_load_eblc`, `tt_face_free_eblc` +6 |
| `8085cd9c` | `ft_mem_qalloc` | 152 | Chiama tramite puntatore | — | `ft_mem_alloc`, `FT_Stream_EnterFrame`, `ft_mem_dup`, `FT_Bitmap_Copy` |
| `8085ce34` | `ft_mem_alloc` | 148 |  | `ft_mem_qalloc`, `memset` | `raccess_make_file_name`, `raccess_guess_darwin_hfsplus`, `FT_New_Library`, `FT_New_Size`, `open_face` +27 |
| `8085cec8` | `raccess_make_file_name` | 232 |  | `strlen`, `ft_mem_alloc`, `strrchr`, `strncpy`, `strcat` | `raccess_guess_linux_cap`, `raccess_guess_vfat`, `raccess_guess_linux_netatalk`, `raccess_guess_linux_double`, `raccess_guess_darwin_ufs_export` |
| `8085cfb0` | `raccess_guess_linux_cap` | 80 | Testi: `.resource/` | `raccess_make_file_name` | in tabella: `uc_property_trie` |
| `8085d000` | `raccess_guess_vfat` | 80 | Testi: `resource.frk/` | `raccess_make_file_name` | in tabella: `uc_property_trie` |
| `8085d050` | `raccess_guess_darwin_hfsplus` | 220 | Testi: `/rsrc` | `strlen`, `ft_mem_alloc`, `memcpy` | in tabella: `uc_property_trie` |
| `8085d12c` | `FT_New_Library` | 196 |  | `ft_mem_alloc`, `ft_mem_free` | `FT_Init_FreeType` |
| `8085d1f0` | `FT_New_Size` | 304 | Chiama tramite puntatore | `ft_mem_alloc`, `ft_mem_free`, `FT_List_Add` | `FT_Open_Face`, `ftc_scaler_lookup_size` |
| `8085d320` | `open_face` | 360 | Chiama tramite puntatore | `ft_mem_alloc`, `destroy_charmaps`, `ft_mem_free`, `find_unicode_charmap` | `FT_Open_Face` |
| `8085d488` | `ft_glyphslot_alloc_bitmap` | 172 |  | `ft_mem_alloc`, `ft_mem_free` | `tt_sbit_decoder_alloc_bitmap` |
| `8085d534` | `FT_GlyphLoader_New` | 76 |  | `ft_mem_alloc` | `FT_Add_Module`, `FT_New_GlyphSlot`, `af_loader_init` |
| `8085d580` | `FT_Add_Module` | 788 | Chiama tramite puntatore | `strcmp`, `ft_mem_alloc`, `FT_Remove_Module`, `FT_List_Add`, `ft_set_current_renderer` +3 | `FT_Add_Default_Modules` |
| `8085d894` | `FT_New_GlyphSlot` | 400 | Chiama tramite puntatore | `ft_mem_alloc`, `FT_GlyphLoader_New`, `ft_glyphslot_done`, `ft_mem_free` | `FT_Open_Face` |
| `8085da24` | `af_loader_init` | 76 |  | `memset`, `af_glyph_hints_init`, `FT_GlyphLoader_New` | `af_autofitter_init` |
| `8085da70` | `af_autofitter_init` | 16 | Breve; unica chiamata a `af_loader_init` | `af_loader_init` | in tabella: `autofit_module_class` |
| `8085da80` | `af_face_globals_get_metrics` | 388 | Dati: `af_script_classes` | `ft_mem_alloc`, `ft_mem_free` | `af_loader_load_glyph` |
| `8085dc04` | `af_face_globals_new` | 600 | Dati: `af_script_classes` | `ft_mem_alloc`, `memset`, `FT_Select_Charmap`, `FT_Get_Char_Index`, `FT_Get_Next_Char` +1 | `af_loader_reset` |
| `8085de5c` | `af_loader_reset` | 148 |  | `FT_GlyphLoader_Rewind`, `af_face_globals_new` | `af_loader_load_glyph` |
| `8085def0` | `FT_Stream_EnterFrame` | 336 | Chiama tramite puntatore | `ft_mem_qalloc`, `ft_mem_free` | `FT_Stream_ExtractFrame`, `_sw_ft_access_frame`, `FT_Stream_ReadFields`, `tt_face_load_font_dir`, `tt_face_load_name` +10 |
| `8085e040` | `FT_Stream_ExtractFrame` | 68 |  | `FT_Stream_EnterFrame` | `tt_face_load_cmap`, `tt_face_load_kern`, `tt_face_load_eblc`, `tt_sbit_decoder_load_image`, `tt_face_find_bdf_prop` +4 |
| `8085e084` | `_sw_ft_access_frame` | 40 |  | `FT_Stream_EnterFrame` | `_sw_ftglue_face_goto_table`, `HB_Load_Keep_Table` |
| `8085e0ac` | `_sw_ftglue_face_goto_table` | 412 |  | `_sw_ft_seek`, `_sw_ft_access_frame`, `FT_Stream_GetLong`, `_sw_ft_forget_frame`, `FT_Stream_GetShort` | `HB_Load_Keep_Table` |
| `8085e248` | `HB_Load_Keep_Table` | 396 |  | `_hb_alloc`, `_sw_ftglue_face_goto_table`, `_sw_ft_pos`, `_sw_ft_seek`, `_sw_ft_access_frame` +3 | `FTMgr_FaceRequester` |
| `8085e3d4` | `FT_Stream_GetChar` | 40 |  | — | `ft_var_readpackedpoints`, `ft_var_readpackeddeltas` |
| `8085e3fc` | `FT_Stream_GetShortLE` | 56 |  | — | — |
| `8085e434` | `FT_Stream_GetOffset` | 72 |  | — | — |
| `8085e47c` | `FT_Stream_GetLongLE` | 84 |  | — | — |
| `8085e4d0` | `FT_Stream_ReadChar` | 180 | Chiama tramite puntatore | — | — |
| `8085e584` | `FT_Stream_ReadShortLE` | 208 | Chiama tramite puntatore | — | — |
| `8085e654` | `FT_Stream_ReadOffset` | 220 | Chiama tramite puntatore | — | — |
| `8085e730` | `FT_Stream_ReadLongLE` | 232 | Chiama tramite puntatore | — | — |
| `8085e818` | `FT_Stream_ReadFields` | 620 | Dati: `uc_property_trie` | `FT_Stream_EnterFrame`, `FT_Stream_ExitFrame`, `memcpy` | `tt_face_load_font_dir`, `tt_face_load_generic_header`, `tt_face_load_maxp`, `tt_face_load_name`, `tt_face_load_os2` +6 |
| `8085ea84` | `ft_trig_downscale` | 108 |  | — | `FT_Vector_Rotate`, `FT_Vector_Length`, `FT_Vector_Polarize` |
| `8085eaf0` | `ft_trig_prenorm` | 208 |  | — | `FT_Atan2`, `FT_Vector_Rotate`, `FT_Vector_Length`, `FT_Vector_Polarize` |
| `8085ebc0` | `ft_trig_pseudo_rotate` | 268 | Dati: `ft_trig_arctan_table` | — | `FT_Cos`, `FT_Tan`, `FT_Vector_Unit`, `FT_Vector_Rotate` |
| `8085eccc` | `FT_Cos` | 68 |  | `ft_trig_pseudo_rotate` | `FT_Sin`, `FT_Outline_Embolden` |
| `8085ed10` | `ft_trig_pseudo_polarize` | 276 | Dati: `ft_trig_arctan_table` | — | `FT_Atan2`, `FT_Vector_Length`, `FT_Vector_Polarize` |
| `8085ee24` | `FT_Atan2` | 84 |  | `ft_trig_prenorm`, `ft_trig_pseudo_polarize` | `FT_Outline_Embolden` |
| `8085ee78` | `FT_Sin` | 12 | Breve; unica chiamata a `FT_Cos` | `FT_Cos` | — |
| `8085ee84` | `FT_Tan` | 60 |  | `ft_trig_pseudo_rotate`, `FT_DivFix` | — |
| `8085eec0` | `FT_Vector_Unit` | 76 |  | `ft_trig_pseudo_rotate` | — |
| `8085ef0c` | `FT_Vector_Rotate` | 220 |  | `ft_trig_prenorm`, `ft_trig_pseudo_rotate`, `ft_trig_downscale` | `FT_Vector_From_Polar` |
| `8085efe8` | `FT_Vector_From_Polar` | 16 | Breve; unica chiamata a `FT_Vector_Rotate` | `FT_Vector_Rotate` | `FT_Outline_Embolden` |
| `8085eff8` | `FT_Outline_Embolden` | 696 |  | `FT_Outline_Get_Orientation`, `FT_Atan2`, `FT_Angle_Diff`, `FT_Cos`, `FT_DivFix` +1 | — |
| `8085f2b0` | `FT_Vector_Length` | 168 |  | `ft_trig_prenorm`, `ft_trig_pseudo_polarize`, `ft_trig_downscale` | `TT_VecLen` |
| `8085f358` | `FT_Vector_Polarize` | 160 |  | `ft_trig_prenorm`, `ft_trig_pseudo_polarize`, `ft_trig_downscale` | — |
| `8085f3f8` | `ft_mem_qrealloc` | 260 | Chiama tramite puntatore | `ft_mem_alloc`, `ft_mem_free` | `ft_mem_realloc`, `FT_Bitmap_Copy`, `FT_Bitmap_Convert`, `FT_Bitmap_Embolden` |
| `8085f4fc` | `ft_mem_realloc` | 196 |  | `ft_mem_qrealloc`, `memset` | `FT_Raccess_Get_DataOffsets`, `FT_Outline_New_Internal`, `FT_CMap_New`, `FT_CMap_Done`, `FT_Get_Sfnt_Name` +33 |
| `8085f5c0` | `FT_Raccess_Get_DataOffsets` | 544 |  | `FT_Stream_Seek`, `FT_Stream_ReadShort`, `FT_Stream_ReadLong`, `ft_mem_realloc`, `FT_Stream_Skip` +1 | `IsMacResource` |
| `8085f7e0` | `FT_Outline_New_Internal` | 324 | Dati: `null_outline` | `ft_mem_realloc`, `FT_Outline_Done_Internal` | `FT_Outline_New` |
| `8085f924` | `FT_Outline_New` | 24 |  | `FT_Outline_New_Internal` | `ft_outline_glyph_init`, `ft_outline_glyph_copy` |
| `8085f93c` | `FT_CMap_New` | 368 | Chiama tramite puntatore | `ft_mem_alloc`, `ft_mem_realloc`, `ft_cmap_done_internal` | `tt_face_build_cmaps` |
| `8085faac` | `FT_CMap_Done` | 312 |  | `ft_mem_realloc`, `ft_cmap_done_internal` | — |
| `8085fbe4` | `FT_Get_Sfnt_Name` | 364 |  | `ft_mem_realloc`, `FT_Stream_Seek`, `ft_mem_free`, `FT_Stream_Read` | — |
| `8085fd50` | `FT_GlyphLoader_CheckSubGlyphs` | 196 |  | `ft_mem_realloc`, `FT_GlyphLoader_Adjust_Subglyphs` | `af_loader_load_g`, `TT_Load_Composite_Glyph` |
| `8085fe14` | `FT_GlyphLoader_CheckPoints` | 472 |  | `ft_mem_realloc`, `FT_GlyphLoader_Adjust_Points`, `memmove` | `FT_GlyphLoader_CopyPoints`, `af_loader_load_g`, `TT_Load_Simple_Glyph`, `load_truetype_glyph` |
| `8085ffec` | `FT_GlyphLoader_CopyPoints` | 324 |  | `FT_GlyphLoader_CheckPoints`, `memcpy`, `FT_GlyphLoader_Adjust_Points` | `af_loader_load_g` |
| `80860130` | `af_loader_load_g` | 2276 | Chiama tramite puntatore | `FT_Load_Glyph`, `FT_MulFix`, `FT_Outline_Get_CBox`, `FT_GlyphLoader_Rewind`, `FT_GlyphLoader_CopyPoints` +8 | `af_loader_load_glyph` |
| `80860a14` | `af_loader_load_glyph` | 324 | Chiama tramite puntatore | `af_loader_reset`, `af_face_globals_get_metrics`, `af_loader_load_g` | `af_autofitter_load_glyph` |
| `80860b58` | `af_autofitter_load_glyph` | 20 | Breve; unica chiamata a `af_loader_load_glyph` | `af_loader_load_glyph` | in tabella: `af_autofitter_service` |
| `80860b6c` | `FT_GlyphLoader_CreateExtra` | 136 |  | `ft_mem_realloc`, `FT_GlyphLoader_Adjust_Points` | `tt_slot_init` |
| `80860bf4` | `af_glyph_hints_reload` | 1192 |  | `FT_Outline_Get_Orientation`, `FT_MulFix`, `af_direction_compute`, `ft_mem_realloc`, `ft_corner_is_flat` | `af_cjk_hints_apply`, `af_latin_hints_apply`, `af_latin_metrics_init_widths` |
| `8086109c` | `af_axis_hints_new_edge` | 528 |  | `ft_mem_realloc` | `af_latin_hints_compute_edges`, `af_cjk_hints_detect_features` |
| `808612ac` | `af_latin_hints_compute_edges` | 1044 |  | `FT_DivFix`, `FT_MulFix`, `af_axis_hints_new_edge` | `af_latin_hints_detect_features` |
| `808616c0` | `af_axis_hints_new_segment` | 284 |  | `ft_mem_realloc` | `af_latin_hints_compute_segments` |
| `808617dc` | `af_latin_hints_compute_segments` | 1196 |  | `af_axis_hints_new_segment` | `af_cjk_hints_detect_features`, `af_latin_hints_detect_features`, `af_latin_metrics_init_widths` |
| `80861c88` | `af_cjk_hints_detect_features` | 2100 |  | `af_latin_hints_compute_segments`, `FT_DivFix`, `FT_MulFix`, `af_axis_hints_new_edge` | `af_cjk_hints_apply` |
| `808624bc` | `af_cjk_hints_apply` | 1628 |  | `af_glyph_hints_reload`, `af_glyph_hints_save`, `af_hint_normal_stem`, `af_cjk_align_serif_edge`, `af_cjk_compute_stem_width` +4 | `af_indic_hints_apply` |
| `80862b18` | `af_indic_hints_apply` | 8 | Breve; unica chiamata a `af_cjk_hints_apply` | `af_cjk_hints_apply` | in tabella: `af_indic_script_class` |
| `80862b20` | `af_latin_hints_detect_features` | 100 |  | `af_latin_hints_compute_segments`, `af_latin_hints_link_segments`, `af_latin_hints_compute_edges` | `af_latin_hints_apply` |
| `80862b84` | `af_latin_hints_apply` | 332 |  | `af_glyph_hints_reload`, `af_glyph_hints_save`, `af_latin_hints_detect_features`, `af_latin_hint_edges`, `af_glyph_hints_align_edge_points` +3 | in tabella: `af_latin_script_class` |
| `80862cd0` | `af_latin_metrics_init_widths` | 576 |  | `af_glyph_hints_init`, `FT_Get_Char_Index`, `FT_Load_Glyph`, `memset`, `af_glyph_hints_rescale` +5 | `af_cjk_metrics_init`, `af_latin_metrics_init` |
| `80862f10` | `af_cjk_metrics_init` | 124 |  | `FT_Select_Charmap`, `af_latin_metrics_init_widths`, `FT_Set_Charmap` | `af_indic_metrics_init` |
| `80862f8c` | `af_indic_metrics_init` | 8 | Breve; unica chiamata a `af_cjk_metrics_init` | `af_cjk_metrics_init` | in tabella: `af_indic_script_class` |
| `80862f94` | `af_latin_metrics_init` | 1332 | Dati: `latin_encodings.14`, `af_latin_blue_chars` | `FT_Select_Charmap`, `FT_Set_Charmap`, `af_latin_metrics_init_widths`, `FT_Get_Char_Index`, `FT_Load_Glyph` +1 | in tabella: `af_latin_script_class` |
| `808634c8` | `ft_mem_dup` | 168 |  | `ft_mem_qalloc`, `memcpy` | `ft_mem_strdup` |
| `80863570` | `ft_mem_strdup` | 92 |  | `strlen`, `ft_mem_dup` | — |
| `808635cc` | `ft_mem_strcpyn` | 64 |  | — | — |
| `8086360c` | `FT_List_Insert` | 40 |  | — | — |
| `80863634` | `FT_List_Iterate` | 96 | Chiama tramite puntatore | — | — |
| `80863694` | `ft_highpow2` | 44 |  | — | — |
| `808636c0` | `FT_Bitmap_New` | 60 | Dati: `null_bitmap` | — | `FT_Bitmap_Embolden`, `ft_bitmap_glyph_init` |
| `808636fc` | `FT_Bitmap_Copy` | 352 |  | `ft_mem_qrealloc`, `memcpy`, `ft_mem_qalloc` | `ft_bitmap_glyph_init`, `ft_bitmap_glyph_copy` |
| `8086385c` | `FT_Bitmap_Convert` | 988 |  | `memcpy`, `ft_mem_qrealloc` | `FT_Bitmap_Embolden` |
| `80863c38` | `FT_Bitmap_Done` | 120 | Dati: `null_bitmap` | `ft_mem_free` | `FT_Bitmap_Embolden`, `ft_bitmap_glyph_done` |
| `80863cb0` | `FT_Bitmap_Embolden` | 1476 | Dati: `latin_encodings.14` | `FT_Bitmap_New`, `FT_Bitmap_Convert`, `FT_Bitmap_Done`, `memset`, `ft_mem_qrealloc` +2 | `FTMgr_Embolden` |
| `80864274` | `FT_Matrix_Multiply` | 288 |  | `FT_MulFix` | — |
| `80864394` | `ft_bitmap_glyph_init` | 276 |  | `FT_Bitmap_New`, `FT_Bitmap_Copy` | `FT_Glyph_To_Bitmap` |
| `808644a8` | `ft_bitmap_glyph_copy` | 40 | Breve; unica chiamata a `FT_Bitmap_Copy` | `FT_Bitmap_Copy` | in tabella: `ft_bitmap_glyph_class` |
| `808644d0` | `ft_bitmap_glyph_done` | 16 | Breve; unica chiamata a `FT_Bitmap_Done` | `FT_Bitmap_Done` | in tabella: `ft_bitmap_glyph_class` |
| `808644e0` | `ft_bitmap_glyph_bbox` | 60 |  | — | in tabella: `ft_bitmap_glyph_class` |
| `8086451c` | `ft_outline_glyph_init` | 148 |  | `FT_Outline_New`, `FT_Outline_Copy` | in tabella: `ft_outline_glyph_class` |
| `808645b0` | `ft_outline_glyph_done` | 16 | Breve; unica chiamata a `FT_Outline_Done` | `FT_Outline_Done` | in tabella: `ft_outline_glyph_class` |
| `808645c0` | `ft_outline_glyph_copy` | 128 |  | `FT_Outline_New`, `FT_Outline_Copy` | in tabella: `ft_outline_glyph_class` |
| `80864640` | `ft_outline_glyph_transform` | 96 |  | `FT_Outline_Transform`, `FT_Outline_Translate` | in tabella: `ft_outline_glyph_class` |
| `808646a0` | `ft_outline_glyph_bbox` | 8 | Breve; unica chiamata a `FT_Outline_Get_CBox` | `FT_Outline_Get_CBox` | in tabella: `ft_outline_glyph_class` |
| `808646a8` | `ft_outline_glyph_prepare` | 68 |  | — | in tabella: `ft_outline_glyph_class` |
| `808646ec` | `ft_new_glyph` | 112 |  | `ft_mem_alloc` | `FT_Glyph_Copy`, `FT_Get_Glyph`, `FT_Glyph_To_Bitmap` |
| `8086475c` | `FT_Done_Glyph` | 92 | Chiama tramite puntatore | `ft_mem_free` | `FT_Glyph_Copy`, `FT_Get_Glyph`, `FT_Glyph_To_Bitmap`, `ftc_inode_free`, `FTMgr_DrawChar` +1 |
| `808647b8` | `FT_Glyph_Copy` | 236 | Chiama tramite puntatore | `ft_new_glyph`, `FT_Done_Glyph` | `FTMgr_DrawChar`, `FTMgr_CalcCharRect` |
| `808648a4` | `FT_Get_Glyph` | 260 | Dati: `ft_bitmap_glyph_class`, `ft_outline_glyph_class` | `FT_Lookup_Renderer`, `ft_new_glyph`, `FT_Done_Glyph` | `ftc_basic_family_load_glyph` |
| `808649a8` | `FT_Glyph_Transform` | 152 | Chiama tramite puntatore | `FT_Vector_Transform` | `FT_Glyph_To_Bitmap`, `FTMgr_DrawChar`, `FTMgr_CalcCharRect` |
| `80864a40` | `FT_Glyph_Get_CBox` | 256 | Chiama tramite puntatore | — | `FTMgr_CalcCharRect` |
| `80864b40` | `FT_Glyph_To_Bitmap` | 560 | Dati: `ft_bitmap_glyph_class` | `memset`, `ft_new_glyph`, `FT_Glyph_Transform`, `ft_bitmap_glyph_init`, `FT_Done_Glyph` +1 | `FTMgr_DrawChar` |
| `80864d70` | `ft_face_get_mm_service` | 224 | Testi: `multi-masters` | — | `FT_Get_Multi_Master`, `FT_Get_MM_Var`, `FT_Set_MM_Design_Coordinates`, `FT_Set_Var_Design_Coordinates`, `FT_Set_MM_Blend_Coordinates` +1 |
| `80864e50` | `FT_Get_Multi_Master` | 112 | Chiama tramite puntatore | `ft_face_get_mm_service` | — |
| `80864ec0` | `FT_Get_MM_Var` | 112 | Chiama tramite puntatore | `ft_face_get_mm_service` | — |
| `80864f30` | `FT_Set_MM_Design_Coordinates` | 132 | Chiama tramite puntatore | `ft_face_get_mm_service` | — |
| `80864fb4` | `FT_Set_Var_Design_Coordinates` | 132 | Chiama tramite puntatore | `ft_face_get_mm_service` | — |
| `80865038` | `FT_Set_MM_Blend_Coordinates` | 132 | Chiama tramite puntatore | `ft_face_get_mm_service` | — |
| `808650bc` | `FT_Set_Var_Blend_Coordinates` | 132 | Chiama tramite puntatore | `ft_face_get_mm_service` | — |
| `80865140` | `ft_alloc` | 8 | Breve; unica chiamata a `DPM_MallocMemory` | `DPM_MallocMemory` | via puntatore: `FT_New_Memory` |
| `80865148` | `ft_realloc` | 12 | Breve; unica chiamata a `DPM_ReallocMemory` | `DPM_ReallocMemory` | via puntatore: `FT_New_Memory` |
| `80865154` | `ft_free` | 8 | Breve; unica chiamata a `DPM_FreeMemory` | `DPM_FreeMemory` | via puntatore: `FT_New_Memory` |
| `8086515c` | `FTMgr_SW_FClose` | 32 | Breve; unica chiamata a `DPM_FreeMemory` | `DPM_FreeMemory` | `ft_ansi_stream_close` |
| `8086517c` | `ft_ansi_stream_close` | 52 |  | `FTMgr_SW_FClose` | via puntatore: `FT_Stream_Open` |
| `808651b0` | `FTMgr_SW_FSeek` | 60 |  | — | `ft_ansi_stream_io`, `FT_Stream_Open` |
| `808651ec` | `FTMgr_SW_FRead` | 204 | Chiama tramite puntatore | `memcpy` | `ft_ansi_stream_io` |
| `808652b8` | `ft_ansi_stream_io` | 84 |  | `FTMgr_SW_FSeek`, `FTMgr_SW_FRead` | via puntatore: `FT_Stream_Open` |
| `8086530c` | `FTMgr_SW_FOpen` | 8 |  | — | `FT_Stream_Open` |
| `80865314` | `FTMgr_SW_FTell` | 8 |  | — | `FT_Stream_Open` |
| `8086531c` | `FT_Stream_Open` | 180 |  | `FTMgr_SW_FOpen`, `FTMgr_SW_FSeek`, `FTMgr_SW_FTell` | `FT_Stream_New` |
| `808653d0` | `FT_Stream_New` | 280 |  | `ft_mem_alloc`, `ft_mem_free`, `FT_Stream_OpenMemory`, `FT_Stream_Open` | `raccess_guess_linux_double_from_file_na…`, `FT_Attach_Stream`, `FT_Open_Face` |
| `808654e8` | `raccess_guess_linux_double_from_file_name` | 176 |  | `FT_Stream_New`, `raccess_guess_apple_double`, `FT_Stream_Free` | `raccess_guess_linux_netatalk`, `raccess_guess_linux_double`, `raccess_guess_darwin_ufs_export` |
| `80865598` | `raccess_guess_linux_netatalk` | 156 | Testi: `.AppleDouble/` | `raccess_make_file_name`, `raccess_guess_linux_double_from_file_na…`, `ft_mem_free` | in tabella: `uc_property_trie` |
| `80865634` | `raccess_guess_linux_double` | 156 |  | `raccess_make_file_name`, `raccess_guess_linux_double_from_file_na…`, `ft_mem_free` | in tabella: `uc_property_trie` |
| `808656d0` | `raccess_guess_darwin_ufs_export` | 156 |  | `raccess_make_file_name`, `raccess_guess_linux_double_from_file_na…`, `ft_mem_free` | in tabella: `uc_property_trie` |
| `8086576c` | `FT_Attach_Stream` | 176 | Chiama tramite puntatore | `FT_Stream_New`, `FT_Stream_Free` | `FT_Attach_File` |
| `8086581c` | `FT_Attach_File` | 56 |  | `FT_Attach_Stream` | — |
| `80865854` | `FT_Open_Face` | 1524 |  | `FT_Stream_New`, `open_face`, `FT_Stream_Seek`, `FT_Stream_Read`, `FT_Stream_Free` +8 | `open_face_from_buffer`, `FT_New_Memory_Face`, `FT_New_Face` |
| `80865e48` | `open_face_from_buffer` | 392 |  | `ft_mem_alloc`, `FT_Stream_OpenMemory`, `FT_Get_Module`, `FT_Open_Face`, `ft_mem_free` +1 | `IsMacResource` |
| `80865fd0` | `IsMacResource` | 1304 | Testi: `type1`, `truetype`, `cff` | `FT_Raccess_Get_HeaderInfo`, `FT_Raccess_Get_DataOffsets`, `FT_Stream_Seek`, `FT_Stream_ReadLong`, `ft_mem_alloc` +4 | `FT_Open_Face` |
| `808664e8` | `FT_New_Memory_Face` | 72 |  | `FT_Open_Face` | — |
| `80866530` | `FT_New_Face` | 52 |  | `FT_Open_Face` | `FTMgr_FaceRequester` |
| `80866564` | `FT_New_Memory` | 72 |  | `DPM_MallocMemory` | `FT_Init_FreeType` |
| `808665ac` | `FT_Done_Memory` | 12 | Chiama tramite puntatore | — | `FT_Init_FreeType`, `FT_Done_FreeType` |
| `808665b8` | `FTC_MruNode_Prepend` | 52 |  | — | `FTC_MruList_New`, `FTC_Cache_NewNode` |
| `808665ec` | `FTC_MruNode_Up` | 60 |  | — | `FTC_MruList_New`, `FTC_Manager_LookupSize`, `FTC_Manager_LookupFace`, `FTC_CMapCache_Lookup`, `FTC_ImageCache_Lookup` +3 |
| `80866628` | `FTC_MruNode_Remove` | 56 |  | — | `FTC_MruList_Remove`, `FTC_MruList_New`, `ftc_node_mru_unlink` |
| `80866660` | `FTC_MruList_Init` | 68 |  | — | `FTC_Manager_New`, `ftc_gcache_init` |
| `808666a4` | `FTC_MruList_Remove` | 144 | Chiama tramite puntatore | `FTC_MruNode_Remove`, `ft_mem_free` | `FTC_MruList_Reset`, `FTC_MruList_RemoveSelection`, `FTC_GNode_UnselectFamily`, `FTC_ImageCache_Lookup`, `FTC_ImageCache_LookupScaler` +2 |
| `80866734` | `FTC_MruList_Reset` | 60 |  | `FTC_MruList_Remove` | `FTC_MruList_Done`, `FTC_Manager_Reset` |
| `80866770` | `FTC_MruList_Done` | 8 | Breve; unica chiamata a `FTC_MruList_Reset` | `FTC_MruList_Reset` | `FTC_Manager_Done`, `ftc_gcache_done` |
| `80866778` | `FTC_MruList_New` | 428 | Chiama tramite puntatore | `ft_mem_alloc`, `memset`, `FTC_MruNode_Prepend`, `FTC_MruNode_Remove`, `ft_mem_free` +1 | `FTC_Manager_LookupSize`, `FTC_Manager_LookupFace`, `FTC_ImageCache_Lookup`, `FTC_ImageCache_LookupScaler`, `FTC_SBitCache_Lookup` +1 |
| `80866924` | `FTC_Manager_LookupSize` | 240 |  | `ftc_size_node_compare`, `FTC_MruList_New`, `FTC_MruNode_Up` | `OTLMgr_Shape`, `ftc_basic_family_load_bitmap`, `ftc_basic_family_load_glyph`, `FTMgr_GetLineHeight`, `FTMgr_GetOutlineSize` +7 |
| `80866a14` | `OTLMgr_Shape` | 1364 | Dati: `hb_fontClass` | `FTC_Manager_LookupSize`, `SW_strlen`, `OTLMgr_GetFontFace`, `DPM_MallocMemory`, `OTLMgr_InsertNode` +9 | `FTMgr_CalcStringRect`, `FTMgr_GetStringIndicies`, `FTMgr_DrawString` |
| `80866f68` | `FTC_MruList_RemoveSelection` | 220 | Chiama tramite puntatore | `FTC_MruList_Remove` | `ftc_face_node_done`, `FTC_Manager_RemoveFaceID` |
| `80867044` | `FTC_Manager_LookupFace` | 244 |  | `ftc_face_node_compare`, `FTC_MruList_New`, `FTC_MruNode_Up` | `ftc_scaler_lookup_size`, `FTC_CMapCache_Lookup`, `ftc_basic_family_get_count` |
| `80867138` | `ftc_scaler_lookup_size` | 192 |  | `FTC_Manager_LookupFace`, `FT_New_Size`, `FT_Activate_Size`, `FT_Set_Char_Size`, `FT_Done_Size` +1 | `ftc_size_node_init`, `ftc_size_node_reset` |
| `808671f8` | `ftc_size_node_done` | 28 |  | `FT_Done_Size` | in tabella: `ftc_size_list_class` |
| `80867214` | `ftc_size_node_compare` | 160 |  | `FT_Activate_Size` | `FTC_Manager_LookupSize` |
| `808672b4` | `ftc_size_node_init` | 64 |  | `ftc_scaler_lookup_size` | in tabella: `ftc_size_list_class` |
| `808672f4` | `ftc_size_node_reset` | 124 |  | `FT_Done_Size`, `ftc_scaler_lookup_size` | in tabella: `ftc_size_list_class` |
| `80867370` | `ftc_size_node_compare_faceid` | 16 |  | — | via puntatore: `ftc_face_node_done` |
| `80867380` | `ftc_face_node_init` | 136 | Chiama tramite puntatore | `FT_Done_Size` | in tabella: `ftc_face_list_class` |
| `80867408` | `ftc_face_node_done` | 68 |  | `FTC_MruList_RemoveSelection`, `FT_Done_Face` | in tabella: `ftc_face_list_class` |
| `8086744c` | `ftc_face_node_compare` | 16 |  | — | `FTC_Manager_LookupFace` |
| `8086745c` | `FTC_Manager_New` | 256 | Dati: `ftc_face_list_class`, `ftc_size_list_class` | `ft_mem_alloc`, `FTC_MruList_Init` | `FTMgr_Initialize` |
| `8086755c` | `FTC_Manager_Done` | 208 | Chiama tramite puntatore | `ft_mem_free`, `FTC_MruList_Done` | `FTMgr_Shutdown` |
| `8086762c` | `FTC_Manager_Reset` | 68 |  | `FTC_MruList_Reset` | `FTMgr_ResetCache` |
| `80867670` | `FTC_Manager_RegisterCache` | 340 | Chiama tramite puntatore | `ft_mem_alloc`, `ft_mem_free` | `FTC_CMapCache_New`, `FTC_GCache_New` |
| `808677c4` | `FTC_Node_Unref` | 48 |  | — | — |
| `808677f4` | `ftc_node_mru_unlink` | 56 |  | `FTC_MruNode_Remove` | `FTC_Cache_RemoveFaceID`, `ftc_node_destroy`, `ftc_cache_done` |
| `8086782c` | `ftc_cache_resize` | 520 |  | `ft_mem_realloc` | `FTC_Cache_RemoveFaceID`, `ftc_node_destroy`, `ftc_cache_done`, `FTC_Cache_NewNode` |
| `80867a34` | `FTC_Cache_RemoveFaceID` | 316 | Chiama tramite puntatore | `ftc_node_mru_unlink`, `ftc_cache_resize` | `FTC_Manager_RemoveFaceID` |
| `80867b70` | `FTC_Manager_RemoveFaceID` | 124 |  | `FTC_MruList_RemoveSelection`, `FTC_Cache_RemoveFaceID` | `FTMgr_ResetCache` |
| `80867bec` | `ftc_node_destroy` | 252 | Chiama tramite puntatore | `ftc_node_mru_unlink`, `ftc_cache_resize` | `FTC_Manager_FlushN`, `FTC_Manager_Compress` |
| `80867ce8` | `FTC_Manager_FlushN` | 156 |  | `ftc_node_destroy` | `FTC_Cache_NewNode`, `ftc_snode_compare` |
| `80867d84` | `FTC_Manager_Compress` | 164 |  | `ftc_node_destroy` | `FTC_Cache_NewNode` |
| `80867e28` | `ftc_cache_init` | 92 |  | `ft_mem_realloc` | `FTC_Cache_Init` |
| `80867e84` | `FTC_Cache_Init` | 8 | Breve; unica chiamata a `ftc_cache_init` | `ftc_cache_init` | `ftc_gcache_init` |
| `80867e8c` | `ftc_cache_done` | 292 | Chiama tramite puntatore | `ftc_node_mru_unlink`, `ftc_cache_resize`, `ft_mem_free` | `FTC_Cache_Done` |
| `80867fb0` | `FTC_Cache_Done` | 8 | Breve; unica chiamata a `ftc_cache_done` | `ftc_cache_done` | `ftc_gcache_done` |
| `80867fb8` | `FTC_Cache_NewNode` | 524 | Chiama tramite puntatore | `FTC_Manager_FlushN`, `ftc_cache_resize`, `FTC_MruNode_Prepend`, `FTC_Manager_Compress` | `FTC_CMapCache_Lookup`, `FTC_ImageCache_Lookup`, `FTC_ImageCache_LookupScaler`, `FTC_SBitCache_Lookup`, `FTC_SBitCache_LookupScaler` |
| `808681c4` | `ftc_cmap_node_free` | 36 | Breve; unica chiamata a `ft_mem_free` | `ft_mem_free` | in tabella: `ftc_cmap_cache_class` |
| `808681e8` | `ftc_cmap_node_new` | 144 |  | `ft_mem_alloc` | in tabella: `ftc_cmap_cache_class` |
| `80868278` | `ftc_cmap_node_weight` | 8 | Restituisce sempre 20 | — | in tabella: `ftc_cmap_cache_class` |
| `80868280` | `ftc_cmap_node_compare` | 64 |  | — | via puntatore: `FTC_CMapCache_Lookup` |
| `808682c0` | `ftc_cmap_node_remove_faceid` | 16 |  | — | in tabella: `ftc_cmap_cache_class` |
| `808682d0` | `FTC_CMapCache_New` | 16 | Breve; unica chiamata a `FTC_Manager_RegisterCache`. Dati: `ftc_cmap_cache_class` | `FTC_Manager_RegisterCache` | — |
| `808682e0` | `FTC_CMapCache_Lookup` | 624 | Chiama tramite puntatore | `FTC_Cache_NewNode`, `FTC_Manager_LookupFace`, `FT_Set_Charmap`, `FT_Get_Char_Index`, `FTC_MruNode_Up` | — |
| `80868550` | `FTC_GNode_Init` | 24 |  | — | `FTC_INode_New`, `FTC_SNode_New` |
| `80868568` | `FTC_GNode_UnselectFamily` | 52 |  | `FTC_MruList_Remove` | `FTC_GNode_Done`, `ftc_basic_gnode_compare_faceid` |
| `8086859c` | `FTC_GNode_Done` | 8 | Breve; unica chiamata a `FTC_GNode_UnselectFamily` | `FTC_GNode_UnselectFamily` | `ftc_inode_free`, `ftc_snode_free` |
| `808685a4` | `ftc_gnode_compare` | 52 |  | — | `FTC_GNode_Compare` |
| `808685d8` | `FTC_GNode_Compare` | 28 | Breve; unica chiamata a `ftc_gnode_compare` | `ftc_gnode_compare` | via puntatore: `FTC_ImageCache_Lookup`, `FTC_ImageCache_LookupScaler` |
| `808685f4` | `FTC_Family_Init` | 24 |  | — | `ftc_basic_family_init` |
| `8086860c` | `ftc_gcache_init` | 112 |  | `FTC_Cache_Init`, `FTC_MruList_Init` | in tabella: `ftc_basic_image_cache_class`, `ftc_basic_sbit_cache_class` |
| `8086867c` | `ftc_gcache_done` | 40 |  | `FTC_Cache_Done`, `FTC_MruList_Done` | in tabella: `ftc_basic_image_cache_class`, `ftc_basic_sbit_cache_class` |
| `808686a4` | `FTC_GCache_New` | 8 | Breve; unica chiamata a `FTC_Manager_RegisterCache` | `FTC_Manager_RegisterCache` | `FTC_ImageCache_New`, `FTC_SBitCache_New` |
| `808686ac` | `ftc_inode_free` | 164 |  | `FTC_GNode_Done`, `ft_mem_free`, `FT_Done_Glyph` | `FTC_INode_Free` |
| `80868750` | `FTC_INode_Free` | 8 | Breve; unica chiamata a `ftc_inode_free` | `ftc_inode_free` | `FTC_INode_New` |
| `80868758` | `FTC_INode_New` | 200 | Chiama tramite puntatore | `ft_mem_alloc`, `FTC_GNode_Init`, `FTC_INode_Free` | `ftc_inode_new` |
| `80868820` | `ftc_inode_new` | 8 | Breve; unica chiamata a `FTC_INode_New` | `FTC_INode_New` | in tabella: `ftc_basic_image_cache_class` |
| `80868828` | `ftc_inode_weight` | 116 |  | — | in tabella: `ftc_basic_image_cache_class` |
| `8086889c` | `ftc_snode_free` | 136 |  | `ft_mem_free`, `FTC_GNode_Done` | `FTC_SNode_Free` |
| `80868924` | `FTC_SNode_Free` | 8 | Breve; unica chiamata a `ftc_snode_free` | `ftc_snode_free` | `FTC_SNode_New` |
| `8086892c` | `ftc_snode_load` | 564 | Chiama tramite puntatore | `ft_mem_alloc`, `memcpy` | `FTC_SNode_New`, `ftc_snode_compare` |
| `80868b60` | `FTC_SNode_New` | 296 | Chiama tramite puntatore | `ft_mem_alloc`, `FTC_GNode_Init`, `ftc_snode_load`, `FTC_SNode_Free` | `ftc_snode_new` |
| `80868c88` | `ftc_snode_new` | 8 | Breve; unica chiamata a `FTC_SNode_New` | `FTC_SNode_New` | in tabella: `ftc_basic_sbit_cache_class` |
| `80868c90` | `ftc_snode_weight` | 72 |  | — | in tabella: `ftc_basic_sbit_cache_class` |
| `80868cd8` | `ftc_snode_compare` | 348 |  | `ftc_snode_load`, `FTC_Manager_FlushN` | `FTC_SNode_Compare` |
| `80868e34` | `FTC_SNode_Compare` | 28 | Breve; unica chiamata a `ftc_snode_compare` | `ftc_snode_compare` | via puntatore: `FTC_SBitCache_Lookup`, `FTC_SBitCache_LookupScaler` |
| `80868e50` | `ftc_basic_family_compare` | 144 |  | — | `FTC_ImageCache_Lookup`, `FTC_ImageCache_LookupScaler`, `FTC_SBitCache_Lookup`, `FTC_SBitCache_LookupScaler` |
| `80868ee0` | `ftc_basic_family_init` | 112 |  | `FTC_Family_Init` | in tabella: `ftc_basic_image_family_class`, `ftc_basic_sbit_family_class` |
| `80868f50` | `ftc_basic_family_get_count` | 72 |  | `FTC_Manager_LookupFace` | in tabella: `ftc_basic_sbit_family_class` |
| `80868f98` | `ftc_basic_family_load_bitmap` | 136 |  | `FTC_Manager_LookupSize`, `FT_Load_Glyph` | in tabella: `ftc_basic_sbit_family_class` |
| `80869020` | `ftc_basic_family_load_glyph` | 200 |  | `FTC_Manager_LookupSize`, `FT_Load_Glyph`, `FT_Get_Glyph` | in tabella: `ftc_basic_image_family_class` |
| `808690e8` | `ftc_basic_gnode_compare_faceid` | 84 |  | `FTC_GNode_UnselectFamily` | in tabella: `ftc_basic_image_cache_class`, `ftc_basic_sbit_cache_class` |
| `8086913c` | `FTC_ImageCache_New` | 16 | Breve; unica chiamata a `FTC_GCache_New`. Dati: `ftc_basic_image_cache_class` | `FTC_GCache_New` | `FTMgr_Initialize` |
| `8086914c` | `FTC_ImageCache_Lookup` | 700 | Chiama tramite puntatore | `ftc_basic_family_compare`, `FTC_MruList_New`, `FTC_Cache_NewNode`, `FTC_MruNode_Up`, `FTC_MruList_Remove` | `FTMgr_DrawChar`, `FTMgr_CalcCharRect` |
| `80869408` | `FTC_ImageCache_LookupScaler` | 768 | Chiama tramite puntatore | `ftc_basic_family_compare`, `FTC_MruList_New`, `FTC_Cache_NewNode`, `FTC_MruNode_Up`, `FTC_MruList_Remove` | — |
