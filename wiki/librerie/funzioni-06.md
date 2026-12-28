# Librerie generiche: funzioni, parte 6 di 6

[Inizio](../README.md) · [Librerie generiche](README.md) · [precedente](funzioni-05.md)

## HarfBuzz (scritture complesse)

163 funzioni, da `80883728` a `8089f488`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80883728` | `HB_HeuristicPosition` | 1796 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `nmarks > 0`. Dati: `basic_features` | `__assfail` | `HB_OpenTypePosition`, `HB_HebrewShape`, `HB_BasicShape`, `HB_ArabicShape` |
| `80883e2c` | `HB_HeuristicSetGlyphAttributes` | 1304 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `item->num_glyphs <= length` | `HB_GetUnicodeCharProperties`, `__assfail` | `HB_HebrewShape`, `HB_BasicShape`, `HB_ArabicShape` |
| `80884344` | `HB_ConvertStringToGlyphIndices` | 132 | Chiama tramite puntatore | — | `HB_HebrewShape`, `HB_BasicShape`, `HB_ArabicShape` |
| `808843c8` | `tag_to_string` | 44 | Dati: `string.0` | — | — |
| `808843f4` | `_hb_close_stream` | 64 |  | `DPM_FreeMemory` | `getTableStream`, `HB_NewFace` |
| `80884434` | `getTableStream` | 232 | Chiama tramite puntatore | `DPM_MallocMemory`, `DPM_FreeMemory`, `_hb_close_stream` | `HB_NewFace` |
| `8088451c` | `_hb_free` | 24 |  | `DPM_FreeMemory` | `HB_Done_Keep_Table`, `hb_buffer_free`, `HB_GPOS_Query_Features`, `HB_SelectScript`, `Free_AttachPoint` +65 |
| `80884534` | `hb_buffer_free` | 136 |  | `_hb_free` | `HB_FreeFace` |
| `808845bc` | `hb_buffer_clear` | 36 |  | — | `hb_buffer_new`, `HB_OpenTypeShape` |
| `808845e0` | `form` | 76 | Dati: `indicForms` | — | `indic_nextSyllableBoundary`, `HB_IndicShape` |
| `8088462c` | `indic_position` | 40 | Dati: `indicPosition` | — | `splitMatra`, `HB_IndicShape` |
| `80884654` | `splitMatra` | 360 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `*split == matra_uc`. Dati: `split_matras` | `indic_position`, `memmove`, `__assfail` | `HB_IndicShape` |
| `808847bc` | `indic_nextSyllableBoundary` | 696 | Dati: `basic_features` | `form` | `HB_IndicAttributes`, `HB_IndicShape` |
| `80884a74` | `HB_IndicAttributes` | 304 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `i == boundary` | `indic_nextSyllableBoundary`, `__assfail` | `HB_GetCharAttributes` |
| `80884ba4` | `tibetan_nextSyllableBoundary` | 176 | Dati: `tibetanForm`, `basic_features` | — | `HB_TibetanAttributes`, `HB_TibetanShape` |
| `80884c54` | `HB_TibetanAttributes` | 284 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `i == boundary` | `tibetan_nextSyllableBoundary`, `__assfail` | `HB_GetCharAttributes` |
| `80884d70` | `getKhmerCharClass` | 68 | Dati: `khmerCharClasses` | — | `khmer_nextSyllableBoundary`, `HB_KhmerShape` |
| `80884db4` | `khmer_nextSyllableBoundary` | 248 | Dati: `khmerStateTable` | `getKhmerCharClass` | `HB_KhmerAttributes`, `HB_KhmerShape` |
| `80884eac` | `HB_KhmerAttributes` | 284 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `i == boundary` | `khmer_nextSyllableBoundary`, `__assfail` | `HB_GetCharAttributes` |
| `80884fc8` | `arabicGroup` | 104 | Dati: `arabic_group` | `HB_GetUnicodeCharCategory` | `getArabicProperties` |
| `80885030` | `getArabicProperties` | 748 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `FALSE`. Dati: `joining_for_group`, `joining_table`, `basic_features` +1 | `arabicGroup`, `__assfail` | `HB_ArabicShape` |
| `8088531c` | `hangul_type` | 144 |  | — | `HB_HangulShape` |
| `808853ac` | `getMyanmarCharClass` | 68 | Dati: `mymrCharClasses` | — | `myanmar_nextSyllableBoundary`, `HB_MyanmarShape` |
| `808853f0` | `myanmar_nextSyllableBoundary` | 224 | Dati: `mymrStateTable` | `getMyanmarCharClass` | `HB_MyanmarAttributes`, `HB_MyanmarShape` |
| `808854d0` | `HB_MyanmarAttributes` | 308 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `i == boundary` | `myanmar_nextSyllableBoundary`, `__assfail` | `HB_GetCharAttributes` |
| `80885604` | `HB_GetCharAttributes` | 1120 | Dati: `graphemeTable`, `breakTable`, `basic_features` | `HB_GetGraphemeAndLineBreakClass`, `HB_KhmerAttributes`, `HB_MyanmarAttributes`, `HB_TibetanAttributes`, `HB_IndicAttributes` | — |
| `80885a64` | `_hb_buffer_clear_output` | 24 |  | — | `HB_GSUB_Apply_String` |
| `80885a7c` | `_hb_buffer_swap` | 68 |  | — | `HB_GSUB_Apply_String` |
| `80885ac0` | `_hb_buffer_allocate_ligid` | 44 |  | — | `GSUB_Do_Glyph_Lookup` |
| `80885aec` | `_hb_err` | 8 |  | — | `_hb_realloc`, `_hb_alloc`, `HB_GPOS_Clear_Features`, `HB_GPOS_Add_Feature`, `HB_GPOS_Query_Features` +41 |
| `80885af4` | `_hb_realloc` | 156 |  | `DPM_ReallocMemory`, `_hb_err`, `DPM_MallocMemory` | `hb_buffer_ensure`, `Make_ClassRange` |
| `80885b90` | `hb_buffer_ensure` | 284 |  | `_hb_realloc` | `_hb_buffer_copy_output_glyph`, `hb_buffer_add_glyph`, `_hb_buffer_add_output_glyphs` |
| `80885cac` | `_hb_buffer_copy_output_glyph` | 184 |  | `hb_buffer_ensure` | `_hb_buffer_replace_output_glyph`, `HB_GSUB_Apply_String`, `Do_ContextSubst` |
| `80885d64` | `hb_buffer_add_glyph` | 160 |  | `hb_buffer_ensure` | `HB_OpenTypeShape` |
| `80885e04` | `_hb_alloc` | 200 |  | `DPM_MallocMemory`, `memset`, `_hb_err` | `HB_Load_Keep_Table`, `_hb_buffer_add_output_glyphs`, `_hb_buffer_clear_positions`, `hb_buffer_new`, `HB_GPOS_Query_Features` +29 |
| `80885ecc` | `_hb_buffer_add_output_glyphs` | 444 |  | `hb_buffer_ensure`, `_hb_alloc`, `memcpy` | `_hb_buffer_add_output_glyph`, `GSUB_Do_Glyph_Lookup` |
| `80886088` | `_hb_buffer_add_output_glyph` | 56 |  | `_hb_buffer_add_output_glyphs` | `_hb_buffer_replace_output_glyph`, `GSUB_Do_Glyph_Lookup` |
| `808860c0` | `_hb_buffer_replace_output_glyph` | 132 |  | `_hb_buffer_add_output_glyph`, `_hb_buffer_copy_output_glyph` | `GSUB_Do_Glyph_Lookup` |
| `80886144` | `_hb_buffer_clear_positions` | 116 |  | `_hb_alloc`, `memset` | `HB_GPOS_Apply_String` |
| `808861b8` | `hb_buffer_new` | 128 |  | `_hb_alloc`, `hb_buffer_clear` | `HB_NewFace` |
| `80886238` | `HB_GPOS_Clear_Features` | 68 |  | `_hb_err` | `HB_SelectScript` |
| `8088627c` | `HB_GPOS_Add_Feature` | 228 |  | `_hb_err` | `HB_SelectScript` |
| `80886360` | `HB_GPOS_Query_Features` | 368 |  | `_hb_err`, `_hb_alloc`, `_hb_free` | `HB_SelectScript` |
| `808864d0` | `HB_GPOS_Select_Feature` | 236 |  | `_hb_err` | `HB_SelectScript` |
| `808865bc` | `HB_GPOS_Select_Script` | 108 |  | `_hb_err` | `HB_SelectScript`, `HB_NewFace` |
| `80886628` | `HB_GSUB_Clear_Features` | 68 |  | `_hb_err` | `HB_SelectScript` |
| `8088666c` | `HB_GSUB_Add_Feature` | 228 |  | `_hb_err` | `HB_SelectScript` |
| `80886750` | `HB_GSUB_Select_Feature` | 236 |  | `_hb_err` | `HB_SelectScript` |
| `8088683c` | `HB_GSUB_Select_Script` | 108 |  | `_hb_err` | `HB_SelectScript`, `HB_NewFace` |
| `808868a8` | `HB_SelectScript` | 556 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `script < HB_ScriptCount`. Dati: `ot_scripts` | `HB_GPOS_Clear_Features`, `HB_GPOS_Select_Script`, `HB_GPOS_Query_Features`, `HB_GPOS_Select_Feature`, `HB_GPOS_Add_Feature` +6 | `HB_MyanmarShape`, `HB_HebrewShape`, `HB_KhmerShape`, `HB_TibetanShape`, `HB_IndicShape` +3 |
| `80886ad4` | `HB_New_GDEF_Table` | 140 |  | `_hb_alloc`, `_hb_err` | `HB_Load_GDEF_Table` |
| `80886b60` | `_hb_stream_pos` | 8 |  | — | `Load_ValueRecord`, `Load_Anchor`, `Load_MarkArray`, `_HB_OPEN_Load_ScriptList`, `_HB_OPEN_Load_FeatureList` +13 |
| `80886b68` | `_hb_stream_seek` | 56 |  | `_hb_err` | `Load_ValueRecord`, `Load_Anchor`, `Load_MarkArray`, `_HB_OPEN_Load_ScriptList`, `_HB_OPEN_Load_FeatureList` +14 |
| `80886ba0` | `_hb_stream_frame_enter` | 108 |  | `_hb_err` | `_HB_OPEN_Load_Device`, `Load_ValueRecord`, `Load_Anchor`, `Load_MarkArray`, `Load_LangSys` +16 |
| `80886c0c` | `_hb_stream_frame_exit` | 8 |  | — | `_HB_OPEN_Load_Device`, `Load_ValueRecord`, `Load_Anchor`, `Load_MarkArray`, `Load_LangSys` +16 |
| `80886c14` | `Free_AttachPoint` | 72 |  | `_hb_free` | `Free_AttachList`, `HB_Load_GDEF_Table` |
| `80886c5c` | `_HB_OPEN_Load_Device` | 468 |  | `_hb_stream_frame_enter`, `_hb_stream_frame_exit`, `_hb_alloc`, `_hb_free` | `Load_ValueRecord`, `Load_Anchor`, `HB_Load_GDEF_Table` |
| `80886e30` | `_HB_OPEN_Free_Device` | 72 |  | `_hb_free` | `Free_CaretValue`, `Load_ValueRecord`, `Free_ValueRecord`, `Load_Anchor`, `Free_Anchor` |
| `80886e78` | `Free_CaretValue` | 36 |  | `_HB_OPEN_Free_Device` | `Free_LigGlyph`, `HB_Load_GDEF_Table` |
| `80886e9c` | `Free_LigGlyph` | 188 |  | `Free_CaretValue`, `_hb_free` | `Free_LigCaretList`, `HB_Load_GDEF_Table` |
| `80886f58` | `Make_ClassRange` | 196 |  | `_hb_realloc` | `HB_GDEF_Build_ClassDefinition` |
| `8088701c` | `HB_GDEF_Build_ClassDefinition` | 1096 |  | `_hb_alloc`, `Make_ClassRange`, `_hb_err`, `_hb_free` | — |
| `80887464` | `Free_Sequence` | 72 |  | `_hb_free` | `_HB_GSUB_Free_SubTable`, `_HB_GSUB_Load_SubTable` |
| `808874ac` | `Free_AlternateSet` | 72 |  | `_hb_free` | `_HB_GSUB_Free_SubTable`, `_HB_GSUB_Load_SubTable` |
| `808874f4` | `Free_Ligature` | 72 |  | `_hb_free` | `Free_LigatureSet`, `_HB_GSUB_Load_SubTable` |
| `8088753c` | `Free_LigatureSet` | 172 |  | `Free_Ligature`, `_hb_free` | `_HB_GSUB_Free_SubTable`, `_HB_GSUB_Load_SubTable` |
| `808875e8` | `Free_SubRule` | 100 |  | `_hb_free` | `Free_SubRuleSet`, `Load_ContextSubst` |
| `8088764c` | `Free_SubRuleSet` | 188 |  | `Free_SubRule`, `_hb_free` | `_HB_GSUB_Free_SubTable`, `Load_ContextSubst` |
| `80887708` | `Free_SubClassRule` | 100 |  | `_hb_free` | `Free_SubClassSet`, `Load_ContextSubst` |
| `8088776c` | `Free_SubClassSet` | 188 |  | `Free_SubClassRule`, `_hb_free` | `_HB_GSUB_Free_SubTable`, `Load_ContextSubst` |
| `80887828` | `Free_ChainSubRule` | 156 |  | `_hb_free` | `Free_ChainSubRuleSet`, `Load_ChainContextSubst` |
| `808878c4` | `Free_ChainSubRuleSet` | 172 |  | `Free_ChainSubRule`, `_hb_free` | `_HB_GSUB_Free_SubTable`, `Load_ChainContextSubst` |
| `80887970` | `Free_ChainSubClassRule` | 156 |  | `_hb_free` | `Free_ChainSubClassSet`, `Load_ChainContextSubst` |
| `80887a0c` | `Free_ChainSubClassSet` | 172 |  | `Free_ChainSubClassRule`, `_hb_free` | `_HB_GSUB_Free_SubTable`, `Load_ChainContextSubst` |
| `80887ab8` | `HB_GSUB_Select_Language` | 164 |  | `_hb_err` | — |
| `80887b5c` | `HB_GSUB_Query_Scripts` | 236 |  | `_hb_err`, `_hb_alloc` | — |
| `80887c48` | `HB_GSUB_Query_Languages` | 236 |  | `_hb_err`, `_hb_alloc` | — |
| `80887d34` | `HB_GSUB_Query_Features` | 368 |  | `_hb_err`, `_hb_alloc`, `_hb_free` | — |
| `80887ea4` | `HB_GSUB_Register_Alternate_Function` | 36 |  | `_hb_err` | — |
| `80887ec8` | `default_mmfunc` | 8 | Breve; unica chiamata a `_hb_err` | `_hb_err` | via puntatore: `HB_Load_GPOS_Table` |
| `80887ed0` | `Load_ValueRecord` | 1492 |  | `_hb_stream_frame_enter`, `_hb_stream_frame_exit`, `_hb_stream_pos`, `_hb_stream_seek`, `_HB_OPEN_Load_Device` +1 | `Load_PairPos`, `_HB_GPOS_Load_SubTable` |
| `808884a4` | `Free_ValueRecord` | 160 |  | `_HB_OPEN_Free_Device` | `Free_PairSet`, `_HB_GPOS_Free_SubTable`, `Load_PairPos`, `_HB_GPOS_Load_SubTable` |
| `80888544` | `_HB_OPEN_Get_Device` | 216 |  | — | `Get_ValueRecord`, `Get_Anchor` |
| `8088861c` | `Get_ValueRecord` | 852 | Chiama tramite puntatore | `_HB_OPEN_Get_Device` | `GPOS_Do_Glyph_Lookup` |
| `80888970` | `Load_Anchor` | 836 |  | `_hb_stream_pos`, `_hb_stream_frame_enter`, `_hb_stream_frame_exit`, `_hb_err`, `_HB_OPEN_Free_Device` +2 | `Load_MarkArray`, `Load_MarkMarkPos`, `_HB_GPOS_Load_SubTable` |
| `80888cb4` | `Free_Anchor` | 76 |  | `_HB_OPEN_Free_Device` | `Load_MarkArray`, `Free_MarkArray`, `Free_LigatureAttach`, `Load_MarkMarkPos`, `_HB_GPOS_Free_SubTable` +1 |
| `80888d00` | `Get_Anchor` | 656 | Chiama tramite puntatore | `_HB_OPEN_Get_Device` | `GPOS_Do_Glyph_Lookup` |
| `80888f90` | `Load_MarkArray` | 576 |  | `_hb_stream_pos`, `_hb_stream_frame_enter`, `_hb_stream_frame_exit`, `_hb_alloc`, `_hb_stream_seek` +3 | `Load_MarkMarkPos`, `_HB_GPOS_Load_SubTable` |
| `808891d0` | `Free_MarkArray` | 196 |  | `Free_Anchor`, `_hb_free` | `Load_MarkMarkPos`, `_HB_GPOS_Free_SubTable`, `_HB_GPOS_Load_SubTable` |
| `80889294` | `Free_PairSet` | 264 |  | `Free_ValueRecord`, `_hb_free` | `_HB_GPOS_Free_SubTable`, `Load_PairPos` |
| `8088939c` | `Free_LigatureAttach` | 248 |  | `_hb_free`, `Free_Anchor` | `_HB_GPOS_Free_SubTable`, `_HB_GPOS_Load_SubTable` |
| `80889494` | `Free_PosRule` | 100 |  | `_hb_free` | `Free_PosRuleSet`, `Load_ContextPos` |
| `808894f8` | `Free_PosRuleSet` | 188 |  | `Free_PosRule`, `_hb_free` | `_HB_GPOS_Free_SubTable`, `Load_ContextPos` |
| `808895b4` | `Free_PosClassRule` | 100 |  | `_hb_free` | `Free_PosClassSet`, `Load_ContextPos` |
| `80889618` | `Free_PosClassSet` | 188 |  | `Free_PosClassRule`, `_hb_free` | `_HB_GPOS_Free_SubTable`, `Load_ContextPos` |
| `808896d4` | `Free_ChainPosRule` | 156 |  | `_hb_free` | `Free_ChainPosRuleSet`, `Load_ChainContextPos` |
| `80889770` | `Free_ChainPosRuleSet` | 172 |  | `Free_ChainPosRule`, `_hb_free` | `_HB_GPOS_Free_SubTable`, `Load_ChainContextPos` |
| `8088981c` | `Free_ChainPosClassRule` | 156 |  | `_hb_free` | `Free_ChainPosClassSet`, `Load_ChainContextPos` |
| `808898b8` | `Free_ChainPosClassSet` | 172 |  | `Free_ChainPosClassRule`, `_hb_free` | `_HB_GPOS_Free_SubTable`, `Load_ChainContextPos` |
| `80889964` | `HB_GPOS_Select_Language` | 164 |  | `_hb_err` | — |
| `80889a08` | `HB_GPOS_Query_Scripts` | 236 |  | `_hb_err`, `_hb_alloc` | — |
| `80889af4` | `HB_GPOS_Query_Languages` | 236 |  | `_hb_err`, `_hb_alloc` | — |
| `80889be0` | `HB_GPOS_Register_MM_Function` | 36 |  | `_hb_err` | — |
| `80889c04` | `Load_LangSys` | 372 |  | `_hb_stream_frame_enter`, `_hb_stream_frame_exit`, `_hb_alloc`, `_hb_free` | `_HB_OPEN_Load_ScriptList` |
| `80889d78` | `Free_LangSys` | 72 |  | `_hb_free` | `Free_Script`, `_HB_OPEN_Load_ScriptList` |
| `80889dc0` | `Free_Script` | 188 |  | `Free_LangSys`, `_hb_free` | `_HB_OPEN_Free_ScriptList`, `_HB_OPEN_Load_ScriptList` |
| `80889e7c` | `_HB_OPEN_Free_ScriptList` | 196 |  | `Free_Script`, `_hb_free` | `HB_Done_GPOS_Table`, `HB_Done_GSUB_Table`, `HB_Load_GPOS_Table`, `HB_Load_GSUB_Table` |
| `80889f40` | `_HB_OPEN_Load_ScriptList` | 1332 |  | `_hb_stream_pos`, `_hb_stream_frame_enter`, `_hb_stream_frame_exit`, `_hb_alloc`, `_hb_stream_seek` +4 | `HB_Load_GPOS_Table`, `HB_Load_GSUB_Table` |
| `8088a474` | `Free_Feature` | 72 |  | `_hb_free` | `_HB_OPEN_Free_FeatureList`, `_HB_OPEN_Load_FeatureList` |
| `8088a4bc` | `_HB_OPEN_Free_FeatureList` | 240 |  | `Free_Feature`, `_hb_free` | `HB_Done_GPOS_Table`, `HB_Done_GSUB_Table`, `HB_Load_GPOS_Table`, `HB_Load_GSUB_Table` |
| `8088a5ac` | `_HB_OPEN_Load_FeatureList` | 888 |  | `_hb_stream_pos`, `_hb_stream_frame_enter`, `_hb_stream_frame_exit`, `_hb_alloc`, `_hb_stream_seek` +2 | `HB_Load_GPOS_Table`, `HB_Load_GSUB_Table` |
| `8088a924` | `_HB_OPEN_Load_Coverage` | 824 |  | `_hb_stream_frame_enter`, `_hb_stream_frame_exit`, `_hb_err`, `_hb_alloc`, `_hb_free` | `Load_MarkMarkPos`, `Load_PairPos`, `Load_ContextPos`, `Load_ContextSubst`, `HB_Load_GDEF_Table` +4 |
| `8088ac5c` | `_HB_OPEN_Free_Coverage` | 96 |  | `_hb_free` | `Load_MarkMarkPos`, `Free_LigCaretList`, `Free_AttachList`, `_HB_GPOS_Free_SubTable`, `Load_PairPos` +8 |
| `8088acbc` | `Load_MarkMarkPos` | 1364 |  | `_hb_stream_pos`, `_hb_stream_frame_enter`, `_hb_stream_frame_exit`, `_hb_stream_seek`, `_HB_OPEN_Load_Coverage` +7 | `_HB_GPOS_Load_SubTable` |
| `8088b210` | `Free_LigCaretList` | 208 |  | `_HB_OPEN_Free_Coverage`, `_hb_free`, `Free_LigGlyph` | `HB_Done_GDEF_Table`, `HB_Load_GDEF_Table` |
| `8088b2e0` | `Free_AttachList` | 208 |  | `_HB_OPEN_Free_Coverage`, `_hb_free`, `Free_AttachPoint` | `HB_Done_GDEF_Table`, `HB_Load_GDEF_Table` |
| `8088b3b0` | `_HB_OPEN_Coverage_Index` | 364 |  | `_hb_err` | `GPOS_Do_Glyph_Lookup`, `GSUB_Do_Glyph_Lookup` |
| `8088b51c` | `_HB_OPEN_Load_ClassDefinition` | 1100 |  | `_hb_alloc`, `_hb_stream_frame_enter`, `_hb_stream_frame_exit`, `_hb_err`, `_hb_free` | `_HB_GDEF_LoadMarkAttachClassDef_From_Lo…`, `Load_PairPos`, `Load_ContextPos`, `Load_ContextSubst`, `HB_Load_GDEF_Table` +1 |
| `8088b968` | `_HB_GDEF_LoadMarkAttachClassDef_From_LookupFlags` | 180 |  | `_hb_stream_seek`, `_HB_OPEN_Load_ClassDefinition` | `HB_Load_GPOS_Table`, `HB_Load_GSUB_Table` |
| `8088ba1c` | `_HB_OPEN_Free_ClassDefinition` | 216 |  | `_hb_free` | `_HB_GPOS_Free_SubTable`, `Load_PairPos`, `Load_ContextPos`, `_HB_GSUB_Free_SubTable`, `Load_ContextSubst` +4 |
| `8088baf4` | `_HB_GPOS_Free_SubTable` | 2132 | Dati: `basic_features` | `_hb_free`, `_HB_OPEN_Free_Coverage`, `Free_ValueRecord`, `Free_MarkArray`, `Free_Anchor` +7 | `Free_SubTable` |
| `8088c348` | `Load_PairPos` | 2284 |  | `_hb_stream_pos`, `_hb_stream_frame_enter`, `_hb_stream_frame_exit`, `_hb_stream_seek`, `_HB_OPEN_Load_Coverage` +9 | `_HB_GPOS_Load_SubTable` |
| `8088cc34` | `Load_ContextPos` | 3804 |  | `_hb_stream_frame_enter`, `_hb_stream_frame_exit`, `_hb_err`, `_hb_stream_pos`, `_hb_alloc` +10 | `_HB_GPOS_Load_SubTable` |
| `8088db10` | `_HB_GSUB_Free_SubTable` | 1588 | Dati: `basic_features` | `_hb_free`, `_HB_OPEN_Free_Coverage`, `Free_Sequence`, `Free_LigatureSet`, `Free_ChainSubRuleSet` +5 | `Free_SubTable` |
| `8088e144` | `Free_SubTable` | 24 |  | `_HB_GSUB_Free_SubTable`, `_HB_GPOS_Free_SubTable` | `Free_Lookup`, `_HB_OPEN_Load_LookupList` |
| `8088e15c` | `Free_Lookup` | 236 |  | `Free_SubTable`, `_hb_free` | `_HB_OPEN_Free_LookupList`, `_HB_OPEN_Load_LookupList` |
| `8088e248` | `_HB_OPEN_Free_LookupList` | 240 |  | `Free_Lookup`, `_hb_free` | `HB_Done_GPOS_Table`, `HB_Done_GSUB_Table`, `HB_Load_GPOS_Table`, `HB_Load_GSUB_Table` |
| `8088e338` | `HB_Done_GPOS_Table` | 80 |  | `_HB_OPEN_Free_LookupList`, `_HB_OPEN_Free_FeatureList`, `_HB_OPEN_Free_ScriptList`, `_hb_free` | `HB_FreeFace` |
| `8088e388` | `HB_Done_GSUB_Table` | 80 |  | `_HB_OPEN_Free_LookupList`, `_HB_OPEN_Free_FeatureList`, `_HB_OPEN_Free_ScriptList`, `_hb_free` | `HB_FreeFace` |
| `8088e3d8` | `Load_ContextSubst` | 3832 |  | `_hb_stream_frame_enter`, `_hb_stream_frame_exit`, `_hb_err`, `_hb_stream_pos`, `_hb_alloc` +10 | `_HB_GSUB_Load_SubTable` |
| `8088f2d0` | `HB_Done_GDEF_Table` | 232 |  | `Free_LigCaretList`, `Free_AttachList`, `_HB_OPEN_Free_ClassDefinition`, `_hb_free` | `HB_FreeFace` |
| `8088f3b8` | `HB_FreeFace` | 256 |  | `DPM_FreeMemory`, `HB_Done_GPOS_Table`, `HB_Done_GSUB_Table`, `HB_Done_GDEF_Table`, `hb_buffer_free` | `OTLMgr_GetFontFace`, `FTMgr_Shutdown` |
| `8088f4b8` | `HB_Load_GDEF_Table` | 2928 |  | `HB_New_GDEF_Table`, `_hb_err`, `_hb_stream_pos`, `_hb_stream_seek`, `_hb_stream_frame_enter` +13 | `HB_NewFace` |
| `80890028` | `_HB_OPEN_Load_EmptyOrClassDefinition` | 320 |  | `_hb_stream_pos`, `_hb_stream_seek`, `_hb_alloc`, `_HB_OPEN_Load_ClassDefinition`, `_hb_free` | `Load_ChainContextPos`, `Load_ChainContextSubst` |
| `80890168` | `Load_ChainContextPos` | 5668 |  | `_hb_stream_frame_enter`, `_hb_stream_frame_exit`, `_hb_err`, `_hb_stream_pos`, `_hb_alloc` +10 | `_HB_GPOS_Load_SubTable` |
| `8089178c` | `_HB_GPOS_Load_SubTable` | 4368 | Dati: `basic_features` | `_hb_err`, `Load_ChainContextPos`, `_hb_stream_pos`, `_hb_stream_frame_enter`, `Load_PairPos` +15 | `_HB_OPEN_Load_LookupList` |
| `8089289c` | `Load_ChainContextSubst` | 5692 |  | `_hb_stream_frame_enter`, `_hb_stream_frame_exit`, `_hb_err`, `_hb_stream_pos`, `_hb_alloc` +10 | `_HB_GSUB_Load_SubTable` |
| `80893ed8` | `_HB_GSUB_Load_SubTable` | 4664 | Dati: `basic_features` | `_hb_err`, `_hb_stream_pos`, `_hb_stream_frame_enter`, `_hb_stream_frame_exit`, `_hb_stream_seek` +10 | `_HB_OPEN_Load_LookupList` |
| `80895110` | `_HB_OPEN_Load_LookupList` | 1288 |  | `_hb_stream_pos`, `_hb_stream_frame_enter`, `_hb_stream_frame_exit`, `_hb_alloc`, `_hb_free` +5 | `HB_Load_GPOS_Table`, `HB_Load_GSUB_Table` |
| `80895618` | `HB_Load_GPOS_Table` | 812 |  | `_hb_stream_pos`, `_hb_alloc`, `_hb_err`, `_hb_stream_seek`, `_hb_stream_frame_enter` +9 | `HB_NewFace` |
| `80895944` | `HB_Load_GSUB_Table` | 800 |  | `_hb_stream_pos`, `_hb_alloc`, `_hb_err`, `_hb_stream_seek`, `_hb_stream_frame_enter` +9 | `HB_NewFace` |
| `80895c64` | `HB_NewFace` | 680 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `script < HB_ScriptCount`. Dati: `ot_scripts` | `DPM_MallocMemory`, `getTableStream`, `HB_Load_GDEF_Table`, `HB_Load_GSUB_Table`, `_hb_close_stream` +5 | `OTLMgr_GetFontFace` |
| `80895f0c` | `_HB_OPEN_Get_Class` | 320 |  | `_hb_err` | `_HB_GDEF_Add_Glyph_Property`, `HB_GDEF_Get_Glyph_Property`, `GPOS_Do_Glyph_Lookup`, `GSUB_Do_Glyph_Lookup` |
| `8089604c` | `_HB_GDEF_Add_Glyph_Property` | 448 | Dati: `basic_features` | `_HB_OPEN_Get_Class`, `_hb_err` | `GSUB_Do_Glyph_Lookup` |
| `8089620c` | `HB_GDEF_Get_Glyph_Property` | 576 |  | `_hb_err`, `_HB_OPEN_Get_Class` | `_HB_GDEF_Check_Property`, `GPOS_Do_Glyph_Lookup` |
| `8089644c` | `_HB_GDEF_Check_Property` | 196 |  | `HB_GDEF_Get_Glyph_Property` | `GPOS_Do_Glyph_Lookup`, `GSUB_Do_Glyph_Lookup` |
| `80896510` | `GPOS_Do_Glyph_Lookup` | 9412 | Dati: `basic_features` | `_hb_err`, `_HB_GDEF_Check_Property`, `_HB_OPEN_Coverage_Index`, `HB_GDEF_Get_Glyph_Property`, `Get_Anchor` +5 | `HB_GPOS_Apply_String`, `Do_ContextPos` |
| `808989d4` | `HB_GPOS_Apply_String` | 888 |  | `GPOS_Do_Glyph_Lookup`, `_hb_err`, `_hb_buffer_clear_positions` | `HB_OpenTypePosition` |
| `80898d4c` | `HB_OpenTypePosition` | 1152 | Chiama tramite puntatore | `memset`, `HB_GPOS_Apply_String`, `HB_HeuristicPosition` | `HB_MyanmarShape`, `HB_HebrewShape`, `HB_KhmerShape`, `HB_TibetanShape`, `HB_IndicShape` +3 |
| `808991cc` | `Do_ContextPos` | 224 |  | `GPOS_Do_Glyph_Lookup` | `GPOS_Do_Glyph_Lookup` |
| `808992ac` | `GSUB_Do_Glyph_Lookup` | 8000 | Dati: `basic_features` | `_hb_err`, `_HB_GDEF_Check_Property`, `_HB_OPEN_Coverage_Index`, `_HB_GDEF_Add_Glyph_Property`, `_hb_buffer_add_output_glyphs` +7 | `HB_GSUB_Apply_String`, `Do_ContextSubst` |
| `8089b1ec` | `HB_GSUB_Apply_String` | 836 |  | `_hb_err`, `GSUB_Do_Glyph_Lookup`, `_hb_buffer_clear_output`, `_hb_buffer_copy_output_glyph`, `_hb_buffer_swap` | `HB_OpenTypeShape` |
| `8089b530` | `HB_OpenTypeShape` | 376 |  | `hb_buffer_clear`, `DPM_MallocMemory`, `hb_buffer_add_glyph`, `DPM_ReallocMemory`, `HB_GSUB_Apply_String` | `HB_MyanmarShape`, `HB_HebrewShape`, `HB_KhmerShape`, `HB_TibetanShape`, `HB_IndicShape` +3 |
| `8089b6a8` | `HB_MyanmarShape` | 1996 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `item->item.length < 32`, `item->item.script == HB_Script_Myanmar`. Dati: `myanmar_features` | `HB_SelectScript`, `myanmar_nextSyllableBoundary`, `getMyanmarCharClass`, `HB_OpenTypeShape`, `HB_OpenTypePosition` +1 | `HB_ShapeItem` |
| `8089be74` | `HB_HebrewShape` | 1228 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `shaper_item->item.script == HB_Script_Hebrew`. Dati: `hebrew_features` | `HB_SelectScript`, `HB_GetUnicodeCharProperties`, `DPM_FreeMemory`, `DPM_MallocMemory`, `HB_ConvertStringToGlyphIndices` +5 | `HB_ShapeItem` |
| `8089c340` | `HB_KhmerShape` | 2144 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `item->item.length < 13`, `item->item.script == HB_Script_Khmer`. Dati: `khmer_features` | `HB_SelectScript`, `khmer_nextSyllableBoundary`, `getKhmerCharClass`, `HB_OpenTypeShape`, `HB_OpenTypePosition` +1 | `HB_ShapeItem` |
| `8089cba0` | `HB_TibetanShape` | 968 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `item->item.script == HB_Script_Tibetan`. Dati: `tibetan_features` | `HB_SelectScript`, `tibetan_nextSyllableBoundary`, `DPM_FreeMemory`, `DPM_MallocMemory`, `HB_OpenTypeShape` +3 | `HB_ShapeItem` |
| `8089cf68` | `HB_IndicShape` | 5588 | Testi: `script >= HB_Script_Devanagari && script <= HB_S…`, `Failed assertion '%s' at line %d of '%s'.`, `item->item.script >= HB_Script_Devanagari && ite…`. Dati: `indic_features`, `scriptProperties`, `indic_order` | `HB_SelectScript`, `indic_nextSyllableBoundary`, `memcpy`, `form`, `indic_position` +8 | `HB_ShapeItem` |
| `8089e53c` | `HB_BasicShape` | 188 | Dati: `basic_features` | `HB_ConvertStringToGlyphIndices`, `HB_HeuristicSetGlyphAttributes`, `HB_SelectScript`, `HB_OpenTypeShape`, `HB_OpenTypePosition` +1 | `HB_HangulShape`, `HB_ArabicShape`, `HB_ShapeItem` |
| `8089e5f8` | `HB_HangulShape` | 1384 | Testi: `item->item.script == HB_Script_Hangul`, `Failed assertion '%s' at line %d of '%s'.`. Dati: `hangul_features`, `basic_features` | `HB_BasicShape`, `HB_SelectScript`, `hangul_type`, `HB_OpenTypeShape`, `HB_OpenTypePosition` +3 | `HB_ShapeItem` |
| `8089eb60` | `HB_ArabicShape` | 2064 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `item->item.script == HB_Script_Arabic ¦¦ item->i…`, `stringLength >= from + len`. Dati: `arabic_features`, `syriac_features`, `basic_features` +4 | `HB_SelectScript`, `DPM_FreeMemory`, `getArabicProperties`, `HB_GetUnicodeCharCategory`, `HB_GetUnicodeCharCombiningClass` +9 | `HB_ShapeItem` |
| `8089f370` | `HB_ShapeItem` | 280 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `shaper_item->item.script < HB_ScriptCount`. Dati: `basic_features` | `HB_BasicShape`, `HB_KhmerShape`, `HB_HebrewShape`, `HB_ArabicShape`, `HB_IndicShape` +4 | `OTLMgr_Shape` |
| `8089f488` | `Do_ContextSubst` | 268 |  | `_hb_buffer_copy_output_glyph`, `GSUB_Do_Glyph_Lookup` | `GSUB_Do_Glyph_Lookup` |

## Libreria C: matematica

25 funzioni, da `808b7c88` a `808b9afc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808b7c88` | `setjmp` | 56 |  | `sigprocmask` | `png_create_read_struct_2`, `tt_face_build_cmaps`, `gray_convert_glyph_inner` |
| `808b7cc0` | `_setjmp` | 56 |  | — | — |
| `808b7cf8` | `longjmp` | 32 | Breve; unica chiamata a `sigprocmask` | `sigprocmask` | `png_error`, `ft_validator_error`, `gray_record_cell` |
| `808b7d18` | `_longjmp` | 52 |  | — | — |
| `808b7d70` | `sigprocmask` | 20 |  | — | `setjmp`, `longjmp` |
| `808b7d84` | `rand_r` | 40 |  | — | `rand` |
| `808b7dac` | `rand` | 72 | Dati: `_libc_storage_key_rand`, `next` | `_libc_private_storage`, `rand_r` | `BurnSetUniqueId`, `BurnGetSectionsMap`, `BurnGetDualMBRSectionsMap`, `SlideShow_EffectDraw`, `PCMath::Random(unsigned long)` |
| `808b7df4` | `srand` | 64 | Dati: `_libc_storage_key_rand`, `next` | `_libc_private_storage` | `BurnSetUniqueId`, `BurnGetSectionsMap`, `BurnGetDualMBRSectionsMap`, `PCMath::Random(unsigned long)` |
| `808b7e34` | `ldexp` | 28 |  | — | `log`, `exp`, `fmod`, `atan2` |
| `808b7e50` | `_bufalloc` | 96 |  | `malloc` | `_i_init`, `_o_init` |
| `808b7eb0` | `_buffree` | 100 |  | `free` | `fclose` |
| `808b7f14` | `fread` | 736 | Dati: `errno` | `flockfile`, `fflush`, `funlockfile`, `_i_init`, `memcpy` +2 | `png_default_read_data` |
| `808b81f4` | `asin` | 440 |  | `__ledf2`, `__subdf3`, `__adddf3`, `__muldf3`, `sqrt` +1 | `PCMath::Asin(double)` |
| `808b83ac` | `acos` | 304 |  | `atan2`, `__adddf3`, `__subdf3`, `__divdf3`, `sqrt` | `PCMath::Acos(double)` |
| `808b84dc` | `atan` | 16 | Breve; unica chiamata a `atan2` | `atan2` | `SDIC_FaceAngle`, `PCMath::Atan(double)`, `BarcLineValue` |
| `808b84ec` | `exp` | 940 |  | `__ledf2`, `ldexp`, `__gedf2`, `__muldf3`, `__adddf3` +4 | `sdic_nn_eye_left_fixed`, `sdic_fe_is_smile_fixed`, `PCMath::Exp(double)`, `InitTnsConfiguration` |
| `808b8898` | `fmod` | 488 |  | `__eqdf2`, `__muldf3`, `__divdf3`, `__gedf2`, `ldexp` +2 | `PCMath::Fmod(double, double)` |
| `808b8a80` | `atan2` | 2344 | Dati: `big.3` | `__eqdf2`, `__ltdf2`, `__ledf2`, `__muldf3`, `__adddf3` +6 | `PCMath::Atan2(double, double)`, `asin`, `acos`, `atan` |
| `808b93a8` | `__fixdfdi` | 272 |  | — | `LscSetParameters`, `CA_create_imagetune_block(unsigned char…`, `InverseHessian`, `Object_Tracking_LK_Cop` |
| `808b94b8` | `__floatdidf` | 784 |  | — | `CA_point_normxcorr2_fixed(unsigned long…`, `MCValue::ConvertType(long)`, `MCFunc_ADD::calculate(MSTValue**, long*)`, `MCFunc_SUB::calculate(MSTValue**, long*)`, `MCFunc_MUL::calculate(MSTValue**, long*)` +5 |
| `808b97c8` | `__floatdisf` | 620 |  | — | `MCValue::ConvertType(long)`, `MCFunc_ADD::calculate(MSTValue**, long*)`, `MCFunc_SUB::calculate(MSTValue**, long*)`, `MCFunc_MUL::calculate(MSTValue**, long*)`, `MCFunc_DIV::calculate(MSTValue**, long*)` +1 |
| `808b9a34` | `__ledf2` | 104 |  | — | `CA_analyze_distortion_threadfunc(unsign…`, `CA_elliptic_model_opt(double (*) [2], d…`, `png_handle_sCAL`, `sdic_ed_find`, `sdic_affine_trans_left_eye` +9 |
| `808b9a9c` | `__eqsf2` | 48 |  | — | `LscCalibFindMaxP`, `ImageDZoom__OnProcessKeys`, `M_CompareFloat(long, long, void*, void*)`, `MCFunc_DIV::calculate(MSTValue**, long*)` |
| `808b9acc` | `__nesf2` | 48 |  | — | `png_init_read_transformations`, `MCColorExtractor::getScore(int*, int)` |
| `808b9afc` | `__lesf2` | 48 |  | — | `AeAdjustLSCRatio`, `MCColorExtractor::determineIdBySaturati…`, `PnsDetect` |
