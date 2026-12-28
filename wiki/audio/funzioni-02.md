# Audio: funzioni, parte 2 di 2

[Inizio](../README.md) · [Audio](README.md) · [precedente](funzioni-01.md)

## AAC e SBR

353 funzioni, da `808b9d70` a `808e2ec0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808b9d70` | `CreateBitStream` | 112 | Testi: `hBitStream = NULL`, `hBitStream->hBitBuf = NULL` | `Printf_B`, `__CreateBitBuffer` | `aac_decode_init`, `AacEncOpen`, `InitHuffCodeBook`, `applySBR` |
| `808b9de0` | `InitBitStream` | 56 |  | `__InitBitBuffer` | `applySBR` |
| `808b9e18` | `ResetBitbuffer` | 64 |  | `__ResetBitBuffer` | `CAacDecoder_DecodeFrame` |
| `808b9e94` | `ReadBits` | 212 | Dati: `BitMask` | `__get` | `UpdateHuffCodeBook`, `applySBR`, `sbrGetHeaderData`, `sbrGetSyntheticCodedData`, `extractExtendedData` +34 |
| `808b9f68` | `WriteBits` | 188 | Dati: `BitMask` | `__put` | `WriteAdif`, `WriteAdtsHeader`, `encodeIcsInfo`, `encodeSectionData`, `encodeScaleFactorData` +9 |
| `808ba024` | `SyncCache` | 104 |  | `__pushBack`, `__put` | `AdtsCrcStartReg`, `AdtsCrcCheckCrc` |
| `808ba08c` | `ByteAlign` | 120 |  | `__pushBack`, `__byteAlign`, `__put` | `CAacDecoder_DecodeFrame`, `CProgramConfig_Read`, `CDataStreamElement_Read` |
| `808ba104` | `PushBackCache` | 16 |  | — | — |
| `808ba114` | `PushBack` | 184 |  | `__put`, `__pushBack` | `SbrCrcCheck`, `IsDecodableFrame` |
| `808ba1cc` | `PushFor` | 184 |  | `__put`, `__pushForward`, `__pushBack` | — |
| `808ba284` | `PushBiDirectional` | 304 |  | `__put`, `__pushForward`, `__pushBack` | `UpdateHuffCodeBook`, `CAdifHeader_Read`, `AdtsCrcCheckCrc`, `CBlock_DecodeHuffmanWord`, `AdtsDiscardFrames` +1 |
| `808ba3b4` | `GetValidBits` | 112 |  | `__pushBack`, `__getValidBits`, `__put` | `AacEncEncodeFrame`, `WriteAdif`, `CrcSetBegin`, `CrcSetEnd`, `encodeSpectralData` +13 |
| `808ba424` | `FeedBuffer` | 8 | Breve; unica chiamata a `__Feed` | `__Feed` | `aac_decode_frame`, `InitHuffCodeBook` |
| `808ba42c` | `FetchBuffer` | 160 |  | `__pushBack`, `__Fetch`, `__put` | `AacEncEncodeFrame` |
| `808ba4cc` | `__InitBitBuffer` | 40 |  | — | `InitBitStream`, `__CreateBitBuffer` |
| `808ba4f4` | `__CreateBitBuffer` | 172 | Testi: `hBitBuffer = NULL`, `*hBitBuffer = NULL`. Dati: `InverseSquareRoot` | `Printf_B`, `__InitBitBuffer` | `CreateBitStream` |
| `808ba5b8` | `__ResetBitBuffer` | 24 |  | — | `ResetBitbuffer` |
| `808ba5d0` | `__get` | 220 |  | — | `ReadBits` |
| `808ba6ac` | `__put` | 376 | Dati: `BitMask` | — | `WriteBits`, `SyncCache`, `ByteAlign`, `PushBack`, `PushFor` +4 |
| `808ba824` | `__pushBack` | 100 |  | — | `SyncCache`, `ByteAlign`, `PushBack`, `PushFor`, `PushBiDirectional` +2 |
| `808ba888` | `__pushForward` | 100 |  | — | `PushFor`, `PushBiDirectional`, `__byteAlign` |
| `808ba8ec` | `__byteAlign` | 112 |  | `__pushForward`, `__put` | `ByteAlign` |
| `808ba95c` | `__getValidBits` | 8 |  | — | `GetValidBits` |
| `808ba964` | `__Feed` | 204 |  | — | `FeedBuffer` |
| `808baa30` | `__Fetch` | 188 |  | — | `FetchBuffer` |
| `808baaec` | `AacInitDefaultConfig` | 108 |  | `memset`, `InitLdInt`, `InitInvSqrtTab` | `aac_encode_init` |
| `808bab58` | `InitCheckAncillary` | 248 |  | — | `AacEncOpen` |
| `808bc8b4` | `DetermineBandWidth` | 648 | Dati: `bandWidthTable` | `__floatsidf`, `__divdf3`, `__gtdf2`, `__muldf3`, `__fixdfsi` | `AacEncOpen` |
| `808bcb3c` | `WriteAdif` | 1276 | Dati: `sampleRates`, `pceComment` | `GetValidBits`, `WriteBits` | `WriteBitstream` |
| `808bd190` | `WriteAdtsHeader` | 560 |  | `WriteBits`, `CrcSetBegin`, `CrcSetEnd` | `WriteBitstream` |
| `808bd3c0` | `InitCrc` | 112 |  | — | `InitAdts` |
| `808bd430` | `CrcSetBegin` | 120 |  | `GetValidBits` | `WriteAdtsHeader`, `WriteBitstream` |
| `808bd4a8` | `CrcSetEnd` | 56 |  | `GetValidBits` | `WriteAdtsHeader`, `WriteBitstream` |
| `808bd4e0` | `InitCrcTab` | 32 |  | — | `WriteBitstream` |
| `808bd500` | `calcCrc` | 104 |  | — | `DoCrc` |
| `808bd568` | `DoCrc` | 616 | Dati: `checkBytes` | `memcpy`, `calcCrc` | `AacEncEncodeFrame` |
| `808bda34` | `psyMainInit` | 472 |  | `InitPsyConfiguration`, `InitTnsConfiguration`, `InitInputBuffer`, `InitBlockSwitching`, `InitPreEchoControl` +1 | `AacEncOpen` |
| `808bdc0c` | `psyFeedInputBuffer` | 252 |  | `FeedInputBuffer` | `AacEncEncodeFrame` |
| `808bdd08` | `psyMain` | 7828 | Dati: `blockType2windowShape` | `AccessInputBuffer`, `BlockSwitching`, `SyncBlockSwitching`, `Transform_Real`, `CalcSfbMaxScaleSpec` +22 | `AacEncEncodeFrame` |
| `808bfb9c` | `CalcSfbTonality` | 400 |  | `fixmuldiv2_DD`, `CalcLdData_short` | `CalculateFullTonality` |
| `808bfd2c` | `CalculateFullTonality` | 600 |  | `CalculateChaosMeasure`, `CalcSfbTonality`, `fixmuldiv2_DD`, `fMultAdd` | `psyMain` |
| `808bff84` | `SpreadingMax` | 284 |  | `fixmuldiv2_DD` | `psyMain` |
| `808c00a0` | `mdct` | 144 | Dati: `sineTable512_SGL` | `preModulation_short`, `dit_fft_short`, `postModulation_short` | `Transform_Real` |
| `808c0130` | `Transform_Real` | 1180 | Dati: `LongWindowKBD`, `ShortWindowSine`, `LongWindowSine` +1 | `fMultDiv2_short_short`, `fixmuldiv2_SS`, `fixmuldiv2_DD`, `mdct` | `psyMain` |
| `808c05cc` | `DetermineEncoderMode` | 72 |  | — | `AacEncOpen` |
| `808c0614` | `initElement` | 248 | Dati: `channel_assignment` | — | `InitChannelMapping` |
| `808c08c8` | `InitElementBits` | 648 |  | `__floatsisf`, `__mulsf3`, `__fixsfsi`, `__floatsidf`, `__muldf3` +2 | `QCInit` |
| `808c0d24` | `calcFrameLen` | 72 |  | — | `AdjustBitrate` |
| `808c0f68` | `QCInit` | 256 |  | `InitElementBits`, `AdjThrInit` | `AacEncOpen` |
| `808c1068` | `QCMain` | 1200 | Testi: `WARNING: too many dynamic bits!! => solution in…`, `too little bits in bitres` | `countStaticBitdemand`, `CalcFormFactor`, `AdjustThresholds`, `EstimateScaleFactors`, `fixmuldiv2_DD` +4 | `AacEncEncodeFrame` |
| `808c1518` | `updateBitres` | 176 |  | — | `AacEncEncodeFrame` |
| `808c15c8` | `FinalizeBitConsumption` | 788 | Testi: `buffer fullness underflow`, `too many bits used in Q&C`. Dati: `InverseSquareRoot` | `CDKprintfErr` | `AacEncEncodeFrame` |
| `808c18dc` | `AdjustBitrate` | 376 |  | `calcFrameLen`, `__floatsisf`, `__mulsf3`, `__fixsfsi` | `AacEncEncodeFrame` |
| `808c1a54` | `InitInputBuffer` | 44 |  | — | `psyMainInit` |
| `808c1a80` | `FeedInputBuffer` | 72 |  | — | `psyFeedInputBuffer` |
| `808c1ac8` | `AccessInputBuffer` | 60 |  | — | `psyMain` |
| `808c1b04` | `InvalidateInputBuffer` | 12 |  | — | `psyMain` |
| `808c1b10` | `bits2pe` | 32 | Breve; unica chiamata a `__mulsf3` | `__mulsf3` | `AdjustThresholds`, `InitPsyConfiguration` |
| `808c1b30` | `calcPe` | 200 |  | `calcSfbPe` | `AdjustThresholds` |
| `808c1bf8` | `reduceThresholds` | 532 |  | `CalcLdData_short` | `AdjustThresholds` |
| `808c1ecc` | `AdjThrInit` | 508 |  | `__mulsf3`, `__fixsfsi`, `__floatsisf`, `__subsf3`, `__ltsf2` | `QCInit` |
| `808c20c8` | `AdjustThresholds` | 6088 | Dati: `InverseSquareRoot` | `prepareSfbPe`, `calcPe`, `__floatsisf`, `__divsf3`, `__gtsf2` +13 | `QCMain` |
| `808c38fc` | `InitBitstreamEncoder` | 64 |  | — | `AacEncOpen` |
| `808c393c` | `encodeSpectralData` | 276 |  | `GetValidBits`, `codeValues` | `writeIndividualChannelStream` |
| `808c3a50` | `encodeIcsInfo` | 280 |  | `WriteBits` | `writeIndividualChannelStream`, `WriteBitstream` |
| `808c3b68` | `encodeSectionData` | 344 |  | `GetValidBits`, `WriteBits` | `writeIndividualChannelStream` |
| `808c3cc0` | `encodeScaleFactorData` | 548 | Testi: `LAV for pns violated` | `GetValidBits`, `codeScalefactorDelta`, `WriteBits`, `CDKprintfErr` | `writeIndividualChannelStream` |
| `808c3ee4` | `encodeMSInfo` | 372 |  | `WriteBits` | `WriteBitstream` |
| `808c4058` | `encodeTnsData` | 900 | Dati: `rmask.0` | `WriteBits` | `writeIndividualChannelStream` |
| `808c43dc` | `encodeGainControlData` | 12 | Breve; unica chiamata a `WriteBits` | `WriteBits` | `writeIndividualChannelStream` |
| `808c43e8` | `encodePulseData` | 12 | Breve; unica chiamata a `WriteBits` | `WriteBits` | `writeIndividualChannelStream` |
| `808c43f4` | `writeIndividualChannelStream` | 448 | Testi: `ERROR writing sectionData`, `ERROR writing scalefacData`, `ERROR writing spectralData` | `WriteBits`, `encodeSectionData`, `CDKprintfErr`, `encodeScaleFactorData`, `encodePulseData` +4 | `WriteBitstream` |
| `808c45b4` | `writeFillElement` | 304 |  | `WriteBits` | `WriteBitstream` |
| `808c46e4` | `WriteBitstream` | 1980 | Testi: `writeDataStreamElement failed!`, `No of written frame bits != expected Bits !!!` | `GetValidBits`, `WriteAdtsHeader`, `WriteBits`, `writeIndividualChannelStream`, `CrcSetEnd` +8 | `AacEncEncodeFrame` |
| `808c4ea0` | `prepareSfbPe` | 376 |  | `CalcLdInt`, `CalcInvLdData_short` | `AdjustThresholds` |
| `808c5018` | `calcSfbPe` | 560 |  | `fixmuldiv2_DD`, `fMultI` | `calcPe` |
| `808c5248` | `CalcFormFactor` | 372 |  | `sqrtFixp`, `CalcLdData_short` | `QCMain` |
| `808c53bc` | `EstimateScaleFactors` | 1144 |  | `fixmuldiv2_DD`, `CalcLdData_short` | `QCMain` |
| `808c5834` | `QuantizeSpectrum` | 616 | Dati: `quantTableQ` | `fixmuldiv2_DD` | `QCMain` |
| `808c5a9c` | `FreqToBandWithRounding` | 152 |  | — | `InitTnsConfiguration`, `GetPnsParam` |
| `808c5b34` | `TnsSync` | 348 |  | `__mulsf3`, `__subsf3`, `__gesf2`, `__ltsf2` | `psyMain` |
| `808c5c90` | `Index2Parcor` | 112 | Dati: `tnsEncCoeff4`, `tnsEncCoeff3` | — | `TnsEncode` |
| `808c5d00` | `InitTnsConfiguration` | 1044 | Dati: `defMaxOrder`, `defMaxFilters`, `defTnsStartFreq` +2 | `GetTnsParam`, `__floatsisf`, `__mulsf3`, `__divsf3`, `__extendsfdf2` +11 | `psyMainInit` |
| `808c6114` | `ParcorToLpc` | 472 |  | `fixmuldiv2_DD`, `CountLeadingBits` | `TnsEncode` |
| `808c62ec` | `AnalysisFilter` | 340 |  | `memset`, `fixmuldiv2_DD` | `TnsEncode` |
| `808c6440` | `CalcTnsFilter` | 908 |  | `CountLeadingBits`, `fixmuldiv2_DD`, `schur_div`, `__floatsisf`, `__divsf3` | `TnsDetect` |
| `808c67cc` | `TnsDetect` | 1228 |  | `CalcInvLdData_short`, `CountLeadingBits`, `fixmuldiv2_DD`, `CalcTnsFilter`, `__ltsf2` | `psyMain` |
| `808c6c98` | `Parcor2Index` | 152 | Dati: `tnsCoeff3Borders`, `tnsCoeff4Borders` | — | `TnsEncode` |
| `808c6d30` | `TnsEncode` | 1048 |  | `Parcor2Index`, `Index2Parcor`, `ParcorToLpc`, `AnalysisFilter` | `psyMain` |
| `808c7148` | `ApplyTnsMultTableToRatios` | 120 |  | `fixmuldiv2_DD` | `psyMain` |
| `808c71c0` | `CalculateChaosMeasure` | 408 |  | `CountLeadingBits`, `schur_div`, `fixmuldiv2_DD` | `CalculateFullTonality` |
| `808c7358` | `BarcLineValue` | 316 |  | `__floatsisf`, `__mulsf3`, `__divsf3`, `__extendsfdf2`, `atan` +3 | `InitPsyConfiguration` |
| `808c7494` | `InitPsyConfiguration` | 5260 | Dati: `sfbInfoTab`, `BARC_THR_QUIET`, `InverseSquareRoot` | `BarcLineValue`, `__addsf3`, `__mulsf3`, `__ltsf2`, `__fixsfsi` +18 | `psyMainInit` |
| `808c8920` | `InitPnsConfiguration` | 88 |  | `GetPnsParam` | `psyMainInit` |
| `808c8978` | `PnsDetect` | 1020 |  | `__lesf2`, `noiseDetect` | `psyMain` |
| `808c8d74` | `CodePnsChannel` | 368 |  | — | `psyMain` |
| `808c8ee4` | `PreProcessPnsChannelPair` | 460 |  | `CalcLdData_short`, `CalcInvLdData_short` | `psyMain` |
| `808c90b0` | `PostProcessPnsChannelPair` | 252 |  | — | `psyMain` |
| `808c91ac` | `MsStereoProcessing` | 1068 |  | — | `psyMain` |
| `808c95d8` | `CalcSfbMaxScaleSpec` | 136 |  | — | `psyMain` |
| `808c9660` | `CheckBandEnergyOptim` | 488 |  | `fixmuldiv2_DD`, `CalcLdData_short` | `psyMain` |
| `808c9848` | `CalcBandEnergyOptimLong` | 832 |  | `fixmuldiv2_DD`, `LdDataVector_short` | `psyMain` |
| `808c9b88` | `CalcBandEnergyOptimShort` | 340 |  | `fixmuldiv2_DD` | `psyMain` |
| `808c9cdc` | `CalcBandNrgMSOpt` | 888 |  | `fixmuldiv2_DD`, `LdDataVector_short` | `psyMain` |
| `808ca054` | `countTnsBits` | 468 |  | — | `countStaticBitdemand` |
| `808ca228` | `countStaticBitdemand` | 460 |  | `countTnsBits` | `QCMain` |
| `808ca3f4` | `InitPreEchoControl` | 48 |  | — | `psyMainInit` |
| `808ca424` | `PreEchoControl` | 548 |  | `fixmuldiv2_SD` | `psyMain` |
| `808ca648` | `InitBlockSwitching` | 108 |  | — | `psyMainInit` |
| `808ca6b4` | `BlockSwitching` | 832 | Dati: `suggestedGroupingTable` | `fMultDiv2_short_long`, `fixmuldiv2_SD`, `fixmuldiv2_DD`, `fMultAdd`, `fixmuldiv2_DS` | `psyMain` |
| `808ca9f4` | `SyncBlockSwitching` | 404 | Dati: `synchronizedBlockTypeTable` | — | `psyMain` |
| `808cab88` | `findBestBook` | 60 |  | — | `dynBitCount` |
| `808cabc4` | `mergeBitLookUp` | 68 |  | — | `dynBitCount` |
| `808cac08` | `CalcMergeGain` | 188 |  | — | `dynBitCount` |
| `808cacc4` | `dynBitCount` | 2592 | Dati: `sideInfoTabLong`, `sideInfoTabShort` | `bitCount`, `mergeBitLookUp`, `CalcMergeGain`, `findBestBook`, `bitCountScalefactorDelta` | `QCMain` |
| `808cb780` | `GetPnsParam` | 1212 | Dati: `pnsInfoTab` | `FreqToBandWithRounding`, `__gtsf2`, `__mulsf3`, `__addsf3`, `__fixsfsi` +12 | `InitPnsConfiguration` |
| `808cbc3c` | `BuildInterface` | 284 |  | — | `psyMain` |
| `808cbd58` | `groupShortData` | 1436 |  | — | `psyMain` |
| `808cc2f4` | `fuzzyIsSmaller` | 80 |  | `fixmuldiv2_DD` | `noiseDetect` |
| `808cc344` | `noiseDetect` | 796 |  | `fixmuldiv2_DD`, `CountLeadingBits`, `fMultDiv2_long_short`, `fuzzyIsSmaller` | `PnsDetect` |
| `808cc75c` | `UpdateHuffCodeBook` | 152 |  | `GetValidBits`, `ReadBits`, `PushBiDirectional` | `WriteBitstream` |
| `808cc7f4` | `count1_2_3_4_5_6_7_8_9_10_11` | 796 | Dati: `huff_ltab11`, `huff_ltab5_6`, `huff_ltab7_8` +3 | — | in tabella: `countFuncTable` |
| `808ccb10` | `count3_4_5_6_7_8_9_10_11` | 700 | Dati: `huff_ltab11`, `huff_ltab5_6`, `huff_ltab7_8` +2 | — | in tabella: `countFuncTable` |
| `808ccdcc` | `count5_6_7_8_9_10_11` | 396 | Dati: `huff_ltab5_6`, `huff_ltab7_8`, `huff_ltab9_10` +1 | — | in tabella: `countFuncTable` |
| `808ccf58` | `count7_8_9_10_11` | 324 | Dati: `huff_ltab7_8`, `huff_ltab9_10`, `huff_ltab11` | — | in tabella: `countFuncTable` |
| `808cd09c` | `count9_10_11` | 248 | Dati: `huff_ltab9_10`, `huff_ltab11` | — | in tabella: `countFuncTable` |
| `808cd194` | `count11` | 180 | Dati: `huff_ltab11` | — | in tabella: `countFuncTable` |
| `808cd248` | `countEsc` | 300 | Dati: `huff_ltab11` | — | in tabella: `countFuncTable` |
| `808cd374` | `bitCount` | 136 | Dati: `countFuncTable` | — | `dynBitCount` |
| `808cd3fc` | `codeValues` | 2576 | Dati: `huff_ltab3_4`, `huff_ctab4`, `huff_ltab11` +14 | `WriteBits` | `encodeSpectralData` |
| `808cde0c` | `bitCountScalefactorDelta` | 20 | Dati: `huff_ltabscf` | — | `dynBitCount` |
| `808cde20` | `codeScalefactorDelta` | 104 | Dati: `huff_ltabscf`, `huff_ctabscf` | `WriteBits` | `encodeScaleFactorData` |
| `808cde88` | `GetTnsParam` | 248 | Dati: `tnsInfoTab` | — | `InitTnsConfiguration` |
| `808cdf80` | `GetTnsMaxBands` | 84 | Dati: `tnsMaxBandsTab` | — | `InitTnsConfiguration` |
| `808ced84` | `initHeaderData` | 120 | Dati: `sbr_defaultHeader` | — | `openSBR`, `applySBR` |
| `808cedfc` | `initSbrPrevFrameData` | 88 |  | — | `createSbrDec` |
| `808cee54` | `sbrGetHeaderData` | 520 |  | `ReadBits` | `applySBR` |
| `808cf05c` | `sbrGetSyntheticCodedData` | 212 |  | `ReadBits` | `sbrGetChannelPairElement`, `sbrGetSingleChannelElement` |
| `808cf130` | `extractExtendedData` | 280 |  | `ReadBits` | `sbrGetChannelPairElement`, `sbrGetSingleChannelElement` |
| `808cf248` | `checkFrameInfo` | 412 |  | — | `sbrGetChannelPairElement`, `sbrGetSingleChannelElement` |
| `808cf3e4` | `sbrGetDirectionControlData` | 164 |  | `ReadBits` | `sbrGetChannelPairElement`, `sbrGetSingleChannelElement` |
| `808cf488` | `sbrGetEnvelope` | 672 | Dati: `sbr_huffBook_EnvLevel11T`, `sbr_huffBook_EnvLevel11F`, `sbr_huffBook_EnvLevel10T` +5 | `ReadBits`, `DecodeHuffmanCW` | `sbrGetChannelPairElement`, `sbrGetSingleChannelElement` |
| `808cf728` | `sbrGetNoiseFloorData` | 416 | Dati: `sbr_huffBook_EnvLevel11F`, `sbr_huffBook_NoiseLevel11T`, `sbr_huffBook_EnvBalance11F` +1 | `ReadBits`, `DecodeHuffmanCW` | `sbrGetChannelPairElement`, `sbrGetSingleChannelElement` |
| `808cf8c8` | `extractFrameInfo` | 1480 | Dati: `sbr_frame_info1_16`, `sbr_frame_info4_16`, `sbr_frame_info2_16` | `ReadBits`, `CountLeadingBits` | `sbrGetChannelPairElement`, `sbrGetSingleChannelElement` |
| `808cfe90` | `sbrGetChannelPairElement` | 796 |  | `ReadBits`, `extractFrameInfo`, `checkFrameInfo`, `sbrGetDirectionControlData`, `sbrGetEnvelope` +3 | `applySBR` |
| `808d01ac` | `sbrGetSingleChannelElement` | 340 |  | `ReadBits`, `extractFrameInfo`, `checkFrameInfo`, `sbrGetDirectionControlData`, `sbrGetEnvelope` +3 | `applySBR` |
| `808d0300` | `calcCRC` | 104 |  | — | `SbrCrcCheck` |
| `808d0368` | `SbrCrcCheck` | 280 | Testi: `decoder 2: call PushBack with some number` | `ReadBits`, `GetValidBits`, `CDK_divideInt`, `calcCRC`, `Printf_B` +1 | `applySBR` |
| `808d0480` | `CAacDecoderOpen` | 348 | Testi: `CAacDecoderOpen`, `CAacDecoderOpen - done`. Dati: `OnlyLongWindowSine`, `OnlyShortWindowSine`, `OnlyLongWindowKBD` +1 | `Printf_B`, `AdtsCrcOpen`, `IsDecodableFrameInit`, `CAdifHeaderOpen`, `CDataStreamElementOpen` +1 | `aac_decode_init` |
| `808d05dc` | `CAacDecoderInit` | 188 | Testi: `CAacDecoderInit %d %d %d`. Dati: `SamplingRateInfoTable` | `Printf_B` | `aac_decode_frame` |
| `808d0698` | `CAacDecoder_IsDecodable` | 580 | Testi: `CAacDecoder_IsDecodable: return %d`. Dati: `SamplingRateInfoTable`, `InverseSquareRoot` | `CAdifHeader_Read`, `synchronizationAdts`, `IsDecodableFrame`, `Printf_B` | `CAacDecoder_DecodeFrame` |
| `808d08dc` | `CAacDecoder_DecodeFrame` | 1808 | Testi: `error: aacChannels <= 0 ( = %d )`. Dati: `InverseSquareRoot` | `CProgramConfigOpen`, `CAacDecoder_IsDecodable`, `CPns_InitPns`, `CPns_InitInterChannelData`, `ByteAlign` +18 | `aac_decode_frame_thread`, `aac_decode_frame` |
| `808d0fec` | `interleaveSamples` | 144 |  | `memcpy` | `aac_decode_frame` |
| `808d107c` | `CAdifHeaderOpen` | 44 |  | — | `CAacDecoderOpen` |
| `808d10a8` | `CAdifHeader_Read` | 424 | Testi: `ADIF DECODING start at 0` | `Printf_B`, `ReadBits`, `CProgramConfig_Read`, `PushBiDirectional` | `CAacDecoder_IsDecodable` |
| `808d1250` | `sbr_dec` | 948 |  | `cplxAnalysisQmfFiltering`, `expSubbandSamples`, `memset`, `lppTransposer`, `calculateSbrEnvelope` +2 | `applySBR` |
| `808d1604` | `createSbrDec` | 408 |  | `createSbrEnvelopeCalc`, `createCplxAnalysisQmfBank`, `createCplxSynthesisQmfBank`, `initSbrPrevFrameData`, `createLppTransposer` | `openSBR` |
| `808d179c` | `resetSbrDec` | 744 |  | `resetSbrEnvelopeCalc`, `expSubbandSamples`, `rescaleSubbandSamples`, `scaleValues`, `resetLppTransposer` +1 | `applySBR` |
| `808d1a84` | `mapLowResEnergyVal` | 140 |  | — | `deltaToLinearPcmEnvelopeDecoding` |
| `808d1b10` | `deltaToLinearPcmEnvelopeDecoding` | 448 |  | `mapLowResEnergyVal` | `decodeEnvelope` |
| `808d1cd0` | `decodeNoiseFloorlevels` | 464 |  | — | `decodeSbrData` |
| `808d1ea0` | `decodeEnvelope` | 1296 |  | `deltaToLinearPcmEnvelopeDecoding`, `CDK_getNumOctavesDiv8` | `decodeSbrData` |
| `808d23b0` | `decodeSbrData` | 776 |  | `decodeEnvelope`, `decodeNoiseFloorlevels`, `CDK_add_MantExp`, `CDK_divide_MantExp`, `fixmuldiv2_SS` | `applySBR` |
| `808d26b8` | `CDK_Init` | 1104 | Dati: `InverseSquareRoot` | `PoolAllocEx`, `__muldf3`, `__adddf3`, `__fixdfsi`, `__floatsisf` +7 | `openSBR` |
| `808d2b08` | `CDK_divideInt` | 76 |  | — | `SbrCrcCheck`, `shellsort`, `sbrdecDownSampleLoRes` |
| `808d2b54` | `CDK_getNumOctavesDiv8` | 40 |  | — | `decodeEnvelope`, `numberOfBands`, `resetFreqBandTables`, `ResetLimiterBands` |
| `808d2b7c` | `CDK_add_MantExp` | 188 |  | — | `decodeSbrData`, `calculateSbrEnvelope` |
| `808d2c38` | `CDK_divide_MantExp` | 192 |  | `fMultDiv2_short_short` | `decodeSbrData`, `calculateSbrEnvelope` |
| `808d2cf8` | `CDK_sqrt_MantExp` | 200 |  | `fixmuldiv2_SS` | `calculateSbrEnvelope` |
| `808d2dc0` | `IsDecodableFrameInit` | 20 |  | — | `CAacDecoderOpen` |
| `808d2dd4` | `IsDecodableFrame` | 612 | Testi: `AAC_DEC_ADTS_SYNCWORD_ERROR 2, readbitsres = 0x%…`, `AAC_DEC_ADTS_SYNCWORD_ERROR 3`. Dati: `LongWindowSine` | `GetValidBits`, `AdtsCrcClean`, `AdtsCrcStartReg`, `ReadBits`, `AdtsCrcEndReg` +3 | `CAacDecoder_IsDecodable` |
| `808d3038` | `cplxAnalysisQmfFiltering` | 824 |  | `getScalefactorShort`, `getScalefactor_SGL`, `scaleValues_SGL`, `memset`, `fMultDiv2_long_short` +2 | `sbr_dec` |
| `808d3370` | `cplxSynthesisQmfFiltering` | 1020 |  | `dct_II`, `synCompactPrototypeFir`, `getScalefactor_DBL`, `scaleValues` | `sbr_dec` |
| `808d376c` | `createCplxAnalysisQmfBank` | 128 | Dati: `sbr_qmf_64` | `memset` | `createSbrDec` |
| `808d37ec` | `createCplxSynthesisQmfBank` | 132 | Dati: `sbr_qmf_64` | `memset` | `createSbrDec` |
| `808d3870` | `DecodeHuffmanCW` | 96 |  | `ReadBits` | `sbrGetEnvelope`, `sbrGetNoiseFloorData` |
| `808d38d0` | `CPns_InitInterChannelData` | 36 |  | — | `CAacDecoder_DecodeFrame` |
| `808d38f4` | `CPns_InitPns` | 44 |  | — | `CAacDecoder_DecodeFrame` |
| `808d3920` | `CPns_IsPnsUsed` | 24 |  | — | `CPns_Apply`, `MapMidSideMaskToPnsCorrelation` |
| `808d3938` | `CPns_SetCorrelation` | 24 |  | — | `MapMidSideMaskToPnsCorrelation` |
| `808d3950` | `CPns_IsCorrelated` | 28 |  | — | `CPns_Apply` |
| `808d396c` | `CPns_Read` | 240 |  | `CBlock_DecodeHuffmanWord`, `ReadBits` | `CShortBlock_ReadScaleFactorData`, `CLongBlock_ReadScaleFactorData` |
| `808d3a5c` | `GenerateRandomVector` | 336 | Dati: `InverseSquareRoot` | `fixmuldiv2_DD` | `CPns_Apply` |
| `808d3bac` | `ScaleBand` | 168 | Dati: `pow2_025.0` | `fixmuldiv2_DD` | `CPns_Apply` |
| `808d3c54` | `CPns_Apply` | 544 |  | `GetScaleFactorBandOffsets`, `GetWindowGroups`, `GetWindowGroupLength`, `GetScaleFactorBandsTransmitted`, `CPns_IsPnsUsed` +3 | `ApplyTools` |
| `808d3e74` | `getStartBand` | 216 | Dati: `sbr_start_freq_32`, `sbr_start_freq_24`, `sbr_start_freq_48` +3 | — | `sbrdecUpdateFreqScale` |
| `808d3f4c` | `cumSum` | 60 |  | — | `sbrdecUpdateFreqScale` |
| `808d3f88` | `calcFactorPerBand` | 228 |  | `fixmuldiv2_DD` | `CalcBands` |
| `808d406c` | `numberOfBands` | 144 |  | `CDK_getNumOctavesDiv8`, `fixmuldiv2_SS` | `sbrdecUpdateFreqScale` |
| `808d40fc` | `CalcBands` | 168 |  | `calcFactorPerBand`, `fixmuldiv2_SS` | `sbrdecUpdateFreqScale` |
| `808d41a4` | `sbrdecUpdateHiRes` | 76 |  | — | `resetFreqBandTables` |
| `808d41f0` | `sbrdecUpdateLoRes` | 168 |  | — | `resetFreqBandTables` |
| `808d4298` | `shellsort` | 212 |  | `CDK_divideInt` | `sbrdecUpdateFreqScale`, `ResetLimiterBands` |
| `808d436c` | `sbrdecUpdateFreqScale` | 1276 | Testi: `(1) sbrdecUpdateFreqScale return -1`, `(6) sbrdecUpdateFreqScale return -1`, `(7) sbrdecUpdateFreqScale return -1` +7. Dati: `InverseSquareRoot` | `getStartBand`, `Printf_B`, `numberOfBands`, `CalcBands`, `shellsort` +1 | `resetFreqBandTables` |
| `808d4868` | `sbrdecDownSampleLoRes` | 196 |  | `CDK_divideInt` | `resetFreqBandTables` |
| `808d492c` | `resetFreqBandTables` | 456 | Testi: `(1) resetFreqBandTables, return -1, err = %d`, `(2) resetFreqBandTables, return -1`, `(3) resetFreqBandTables, return -1` +1 | `sbrdecUpdateFreqScale`, `Printf_B`, `sbrdecUpdateHiRes`, `sbrdecUpdateLoRes`, `sbrdecDownSampleLoRes` +1 | `applySBR`, `createSbrEnvelopeCalc` |
| `808d4af4` | `AdtsCrcOpen` | 184 |  | `memset` | `CAacDecoderOpen` |
| `808d4bac` | `AdtsCrcClean` | 76 |  | `memset` | `IsDecodableFrame` |
| `808d4bf8` | `AdtsCrcStartReg` | 188 |  | `GetValidBits`, `SyncCache` | `CAacDecoder_DecodeFrame`, `IsDecodableFrame`, `CChannelPairElement_Read` |
| `808d4cb4` | `AdtsCrcEndReg` | 64 |  | `GetValidBits` | `CAacDecoder_DecodeFrame`, `IsDecodableFrame`, `CChannelPairElement_Read` |
| `808d4cf4` | `AdtsCrcSetFileValue` | 8 |  | — | `IsDecodableFrame` |
| `808d4cfc` | `AdtsCrcAppendBits` | 244 |  | — | `AdtsCrcCheckCrc` |
| `808d4df0` | `AdtsCrcFastCrc` | 44 |  | — | `AdtsCrcCheckCrc` |
| `808d4e1c` | `AdtsCrcCheckCrc` | 668 | Testi: `2 PushBiDirectional`, `3 PushBiDirectional` | `GetValidBits`, `Printf_B`, `PushBiDirectional`, `SyncCache`, `ReadBits` +3 | `CAacDecoder_DecodeFrame` |
| `808d50b8` | `IsValid` | 8 |  | — | `ReadICS` |
| `808d50c0` | `IsLongBlock` | 16 |  | — | `CAacDecoder_DecodeFrame`, `GetMaximumTnsBands`, `GetScaleFactorBandOffsets`, `IcsRead`, `ReadICS` +3 |
| `808d50d0` | `IsShortBlock` | 16 |  | — | — |
| `808d50e0` | `IsMainProfile` | 12 |  | — | — |
| `808d50ec` | `GetProfile` | 8 |  | — | `GetMaximumTnsBands` |
| `808d50f4` | `GetWindowShape` | 8 |  | — | `CShortBlock_FrequencyToTime`, `CLongBlock_FrequencyToTime` |
| `808d50fc` | `GetWindowSequence` | 8 |  | — | `CShortBlock_FrequencyToTime`, `CLongBlock_FrequencyToTime` |
| `808d5104` | `GetWindowsPerFrame` | 24 |  | — | `CTns_Read`, `CTns_Apply` |
| `808d511c` | `GetWindowGroups` | 8 |  | — | `CPns_Apply`, `CChannelPairElement_Read`, `CChannelPairElement_Decode`, `CShortBlock_ReadSectionData`, `CShortBlock_ReadScaleFactorData` +2 |
| `808d5124` | `GetWindowGroupLength` | 12 |  | — | `CPns_Apply`, `CShortBlock_ScaleSpectralData`, `CShortBlock_ReadSpectralData` |
| `808d5130` | `GetWindowGroupLengthTable` | 8 |  | — | `CChannelPairElement_Decode` |
| `808d5138` | `GetScaleFactorBandsTransmitted` | 8 |  | — | `CPns_Apply`, `CChannelPairElement_Read`, `CChannelPairElement_Decode`, `CShortBlock_ReadSectionData`, `CShortBlock_ReadScaleFactorData` +5 |
| `808d5140` | `GetScaleFactorBandsTotal` | 8 |  | — | `CShortBlock_ReadSectionData`, `CShortBlock_ScaleSpectralData`, `CLongBlock_ReadSectionData`, `CLongBlock_ScaleSpectralData`, `CLongBlock_ReadSpectralData` +1 |
| `808d5148` | `SamplingRateFromIndex` | 32 | Dati: `SamplingRateInfoTable` | — | `GetSamplingFrequency` |
| `808d5168` | `GetSamplingFrequency` | 8 | Breve; unica chiamata a `SamplingRateFromIndex` | `SamplingRateFromIndex` | — |
| `808d5170` | `GetMaximumTnsBands` | 96 | Dati: `tns_max_bands_tbl` | `IsLongBlock`, `GetProfile` | `CTns_Apply` |
| `808d51d0` | `GetScaleFactorBandOffsets` | 120 | Dati: `SamplingRateInfoTable` | `IsLongBlock` | `CPns_Apply`, `CChannelPairElement_Decode`, `CShortBlock_ScaleSpectralData`, `CShortBlock_ReadSpectralData`, `CLongBlock_ScaleSpectralData` +2 |
| `808d5248` | `IcsReset` | 28 |  | — | `CSingleChannelElement_Read`, `CChannelPairElement_Read` |
| `808d5264` | `IcsRead` | 412 | Dati: `SamplingRateInfoTable` | `ReadBits`, `IsLongBlock` | `ReadICS`, `CChannelPairElement_Read` |
| `808d5400` | `synCompactPrototypeFir` | 592 |  | `fixmul`, `fixmuldiv2_DD` | `cplxSynthesisQmfFiltering` |
| `808d5650` | `rescaleNoiseLevels` | 104 |  | — | `calculateSbrEnvelope` |
| `808d56b8` | `rescaleSubbandSamples` | 188 |  | — | `sbr_dec`, `resetSbrDec`, `calculateSbrEnvelope` |
| `808d5774` | `resetSbrEnvelopeCalc` | 20 |  | — | `resetSbrDec`, `createSbrEnvelopeCalc` |
| `808d5788` | `createSbrEnvelopeCalc` | 224 |  | `resetSbrEnvelopeCalc`, `resetFreqBandTables` | `createSbrDec` |
| `808d5868` | `expSubbandSamples` | 140 |  | — | `sbr_dec`, `resetSbrDec`, `calculateSbrEnvelope` |
| `808d58f4` | `calculateSbrEnvelope` | 9524 | Dati: `sbr_limGains_m`, `sbr_limGains_e`, `sbr_invIntTable` +1 | `CountLeadingBits`, `expSubbandSamples`, `fixmuldiv2_SS`, `CDK_add_MantExp`, `CDK_divide_MantExp` +8 | `sbr_dec` |
| `808d7e28` | `ResetLimiterBands` | 784 | Dati: `sbr_limiterBandsPerOctaveDiv4` | `shellsort`, `CDK_getNumOctavesDiv8`, `fixmuldiv2_DS` | `resetSbrDec` |
| `808d8138` | `CProgramConfigOpen` | 12 |  | — | `CAacDecoder_DecodeFrame` |
| `808d8144` | `CProgramConfig_Read` | 932 |  | `ReadBits`, `ByteAlign` | `CAacDecoder_DecodeFrame`, `CAdifHeader_Read` |
| `808d84e8` | `CProgramConfig_AddChannel` | 208 |  | — | `CAacDecoder_DecodeFrame` |
| `808d85b8` | `ReadICS` | 184 |  | `ReadBits`, `IsValid`, `IcsRead`, `IsLongBlock`, `CShortBlock_Init` +2 | `CSingleChannelElement_Read`, `CChannelPairElement_Read` |
| `808d8670` | `CSingleChannelElement_Read` | 120 |  | `IcsReset`, `ReadBits`, `ReadICS` | `CAacDecoder_DecodeFrame` |
| `808d86e8` | `CChannelPairElement_Read` | 464 |  | `ReadBits`, `IcsReset`, `IcsRead`, `GetWindowGroups`, `GetScaleFactorBandsTransmitted` +4 | `CAacDecoder_DecodeFrame` |
| `808d88b8` | `CSingleChannelElement_Decode` | 192 |  | `IsLongBlock`, `CLongBlock_ScaleSpectralData`, `ApplyTools`, `CShortBlock_ScaleSpectralData` | `CAacDecoder_DecodeFrame` |
| `808d8978` | `MapMidSideMaskToPnsCorrelation` | 312 |  | `CPns_SetCorrelation`, `CPns_IsPnsUsed` | `CChannelPairElement_Decode` |
| `808d8ab0` | `CChannelPairElement_Decode` | 400 |  | `MapMidSideMaskToPnsCorrelation`, `GetScaleFactorBandOffsets`, `GetWindowGroupLengthTable`, `GetWindowGroups`, `GetScaleFactorBandsTransmitted` +6 | `CAacDecoder_DecodeFrame` |
| `808d8c40` | `SBR_checkForPayload` | 448 |  | `ReadBits` | `CAacDecoder_DecodeFrame` |
| `808d8e00` | `CStreamInfoOpen` | 44 |  | — | `CAacDecoderOpen` |
| `808d8e2c` | `dctIV_f` | 984 | Dati: `sineTable16` | `fixmuldiv2_DD`, `dit_fft` | `dct_IV` |
| `808d9204` | `dstIV_f` | 992 | Dati: `sineTable16` | `fixmuldiv2_DD`, `dit_fft` | `dst_IV` |
| `808d95e4` | `dct_III` | 2580 | Dati: `sin_twiddle_L32_III` | `fixmuldiv2_DD`, `fMultDiv2_short_long`, `fixmuldiv2_SD` | `cplxAnalysisQmfFiltering` |
| `808d9ff8` | `dct_II` | 2732 | Dati: `sinTab.0`, `sin_twiddle_L64_II` | `fMultDiv2_short_long`, `fixmuldiv2_DD`, `fixmuldiv2_SD` | `cplxSynthesisQmfFiltering` |
| `808daaa4` | `dct_IV` | 120 | Dati: `cos_twiddle_L32_IV`, `sin_twiddle_L32_IV`, `cos_twiddle_L64_IV` +3 | `dctIV_f` | — |
| `808dab1c` | `dst_IV` | 120 | Dati: `cos_twiddle_L32_IV`, `sin_twiddle_L32_IV`, `cos_twiddle_L64_IV` +3 | `dstIV_f` | — |
| `808dab94` | `CShortBlock_Init` | 80 |  | — | `ReadICS` |
| `808dabe4` | `CShortBlock_ReadSectionData` | 444 |  | `GetWindowGroups`, `GetScaleFactorBandsTransmitted`, `ReadBits`, `GetScaleFactorBandsTotal` | `CShortBlock_Read` |
| `808dada0` | `CShortBlock_ReadScaleFactorData` | 432 | Dati: `HuffmanCodeBooks` | `GetWindowGroups`, `GetScaleFactorBandsTransmitted`, `CBlock_DecodeHuffmanWord`, `CPns_Read` | `CShortBlock_Read` |
| `808daf50` | `CShortBlock_ScaleSpectralData` | 776 |  | `GetScaleFactorBandOffsets`, `GetWindowGroups`, `GetWindowGroupLength`, `GetScaleFactorBandsTotal` | `CSingleChannelElement_Decode`, `CChannelPairElement_Decode` |
| `808db258` | `CShortBlock_ReadSpectralData` | 1372 | Dati: `HuffmanCodeBooks` | `GetScaleFactorBandOffsets`, `memset`, `GetWindowGroups`, `GetScaleFactorBandsTransmitted`, `GetWindowGroupLength` +6 | `CShortBlock_Read` |
| `808db7b4` | `LongShortLapIllegalShort` | 2124 |  | `fixmuldiv2_DD` | `CShortBlock_FrequencyToTime` |
| `808dc000` | `CShortBlock_FrequencyToTime` | 1036 |  | `GetWindowShape`, `CShortBlock_InverseTransform`, `Lap1`, `Lap2`, `GetWindowSequence` +1 | `CAacDecoder_DecodeFrame` |
| `808dc40c` | `CDataStreamElementOpen` | 8 | Vuota: non fa nulla | — | `CAacDecoderOpen` |
| `808dc414` | `CDataStreamElement_Read` | 220 |  | `ReadBits`, `ByteAlign` | `CAacDecoder_DecodeFrame` |
| `808dc4f0` | `CBlock_GetEscape` | 264 |  | `ReadBits` | `CShortBlock_ReadSpectralData`, `CLongBlock_ReadSpectralData` |
| `808dc5f8` | `CLongBlock_Read` | 196 |  | `CLongBlock_ReadSectionData`, `CLongBlock_ReadScaleFactorData`, `CPulseData_Read`, `CTns_ReadDataPresentFlag`, `CTns_Read` +2 | `ReadICS` |
| `808dc6bc` | `CShortBlock_Read` | 196 |  | `CShortBlock_ReadSectionData`, `CShortBlock_ReadScaleFactorData`, `CPulseData_Read`, `CTns_ReadDataPresentFlag`, `CTns_Read` +2 | `ReadICS` |
| `808dc780` | `ApplyTools` | 60 |  | `CPns_Apply`, `CTns_Apply` | `CSingleChannelElement_Decode`, `CChannelPairElement_Decode` |
| `808dc7bc` | `Lap1` | 488 |  | `fixmul`, `fixmuldiv2_DD` | `CShortBlock_FrequencyToTime`, `CLongBlock_FrequencyToTime` |
| `808dc9a4` | `Lap2` | 372 |  | `fixmuldiv2_DD` | `CShortBlock_FrequencyToTime` |
| `808dcb18` | `EvaluatePower43` | 308 | Dati: `InverseQuantTable`, `MantissaTable`, `ExponentTable` | `fixmuldiv2_DD` | — |
| `808dcc4c` | `GetScaleFromValue` | 232 | Dati: `InverseQuantTable`, `MantissaTable`, `ExponentTable` +1 | `fixmuldiv2_DD` | `CShortBlock_ReadSpectralData`, `CLongBlock_ReadSpectralData` |
| `808dcd34` | `InverseQuantize` | 380 | Dati: `InverseQuantTable`, `MantissaTable`, `ExponentTable` | `fixmuldiv2_DD` | `CShortBlock_ReadSpectralData`, `CLongBlock_ReadSpectralData` |
| `808dceb0` | `CBlock_UnpackIndex` | 132 |  | — | `CShortBlock_ReadSpectralData`, `CLongBlock_ReadSpectralData` |
| `808dcf34` | `CBlock_DecodeHuffmanWord` | 164 |  | `ReadBits`, `PushBiDirectional` | `CPns_Read`, `CShortBlock_ReadScaleFactorData`, `CShortBlock_ReadSpectralData`, `CLongBlock_ReadScaleFactorData`, `CLongBlock_ReadSpectralData` |
| `808dcfd8` | `CLongBlock_ReadSectionData` | 392 |  | `GetScaleFactorBandsTransmitted`, `ReadBits`, `GetScaleFactorBandsTotal` | `CLongBlock_Read` |
| `808dd160` | `CLongBlock_ReadScaleFactorData` | 352 | Dati: `HuffmanCodeBooks` | `GetScaleFactorBandsTransmitted`, `CBlock_DecodeHuffmanWord`, `CPns_Read` | `CLongBlock_Read` |
| `808dd2c0` | `CLongBlock_ScaleSpectralData` | 308 |  | `GetScaleFactorBandOffsets`, `GetScaleFactorBandsTotal` | `CSingleChannelElement_Decode`, `CChannelPairElement_Decode` |
| `808dd3f4` | `CLongBlock_ReadSpectralData` | 972 | Dati: `HuffmanCodeBooks` | `GetScaleFactorBandOffsets`, `memset`, `GetScaleFactorBandsTotal`, `GetScaleFactorBandsTransmitted`, `CPulseData_Apply` +6 | `CLongBlock_Read` |
| `808dd7c0` | `NoLap1` | 48 |  | — | `CLongBlock_FrequencyToTime` |
| `808dd7f0` | `NoLap2` | 88 |  | — | `CLongBlock_FrequencyToTime` |
| `808dd848` | `StartLap` | 112 |  | — | `CLongBlock_FrequencyToTime` |
| `808dd8b8` | `StopLap` | 424 |  | `fixmuldiv2_DD` | `CLongBlock_FrequencyToTime` |
| `808dda60` | `ShortLongLapIllegal` | 692 |  | `fixmuldiv2_DD` | `CLongBlock_FrequencyToTime` |
| `808ddd14` | `LongShortLapIllegalLong` | 700 |  | `fixmuldiv2_DD` | `CLongBlock_FrequencyToTime` |
| `808ddfd0` | `CLongBlock_FrequencyToTime` | 1172 |  | `CLongBlock_InverseTransform`, `GetWindowSequence`, `GetWindowShape`, `ShortLongLapIllegal`, `NoLap1` +5 | `CAacDecoder_DecodeFrame` |
| `808de464` | `AdtsDiscardFrames` | 176 |  | `PushBiDirectional`, `ReadBits`, `GetValidBits` | `synchronizationAdts` |
| `808de514` | `synchronizationAdtsInint` | 40 |  | — | — |
| `808de53c` | `synchronizationAdts` | 648 |  | `ReadBits`, `GetValidBits`, `PushBiDirectional`, `AdtsDiscardFrames` | `CAacDecoder_IsDecodable` |
| `808de7c4` | `CLongBlock_InverseTransform` | 140 | Dati: `OnlyLongWindowSine`, `sineTable512` | `preModulation`, `dit_fft`, `postModulation` | `CLongBlock_FrequencyToTime` |
| `808de850` | `CShortBlock_InverseTransform` | 140 | Dati: `OnlyShortWindowSine`, `sineTable512` | `preModulation`, `dit_fft`, `postModulation` | `CShortBlock_FrequencyToTime` |
| `808de8dc` | `CJointStereo_Read` | 380 |  | `ReadBits` | `CChannelPairElement_Read` |
| `808dea58` | `CJointStereo_ApplyMS` | 464 |  | — | `CChannelPairElement_Decode` |
| `808dec28` | `CJointStereo_ApplyIS` | 696 | Dati: `specExpMantTableComb` | `fixmuldiv2_DD` | `CChannelPairElement_Decode` |
| `808deee0` | `Minimum` | 24 |  | — | — |
| `808deef8` | `CTns_ReadDataPresentFlag` | 44 | Breve; unica chiamata a `ReadBits` | `ReadBits` | `CLongBlock_Read`, `CShortBlock_Read` |
| `808def24` | `CTns_Read` | 596 | Dati: `neg_mask.1`, `sgn_mask.0` | `GetWindowsPerFrame`, `IsLongBlock`, `ReadBits`, `GetScaleFactorBandsTotal` | `CLongBlock_Read`, `CShortBlock_Read` |
| `808df178` | `Filter` | 328 |  | `fixmuldiv2_DD` | `CTns_Apply` |
| `808df2c0` | `CTns_Apply` | 612 |  | `GetWindowsPerFrame`, `GetMaximumTnsBands`, `GetScaleFactorBandsTransmitted`, `GetScaleFactorBandOffsets`, `Filter` | `ApplyTools` |
| `808df524` | `lppTransposer` | 3440 |  | `fixmuldiv2_DD`, `memset`, `fMultDiv2_short_long`, `fixmuldiv2_SS`, `schur_div` | `sbr_dec` |
| `808e0294` | `findClosestEntry` | 124 |  | — | `resetLppTransposer` |
| `808e0310` | `resetLppTransposer` | 928 | Dati: `sbr_whFactorsIndex`, `sbr_whFactorsTable` | `findClosestEntry` | `resetSbrDec`, `createLppTransposer` |
| `808e06b0` | `createLppTransposer` | 204 |  | `resetLppTransposer` | `createSbrDec` |
| `808e077c` | `CPulseData_Read` | 204 |  | `ReadBits` | `CLongBlock_Read`, `CShortBlock_Read` |
| `808e0848` | `CPulseData_Apply` | 120 |  | — | `CLongBlock_ReadSpectralData` |
| `808e09c4` | `PrepareTable` | 96 |  | — | `scramble512` |
| `808e0a24` | `scramble512` | 196 | Dati: `bFirst.0`, `piTable.1` | `PrepareTable` | — |
| `808e0ae8` | `scramble` | 124 |  | — | `dit_fft`, `dit_fft_short`, `dit_ifft` |
| `808e0b64` | `dit_fft` | 924 |  | `scramble`, `fixmuldiv2_DD` | `dctIV_f`, `dstIV_f`, `CLongBlock_InverseTransform`, `CShortBlock_InverseTransform` |
| `808e0f00` | `dit_fft_short` | 920 |  | `scramble`, `fMultDiv2_short_long`, `fixmuldiv2_DD`, `fixmuldiv2_SD` | `mdct` |
| `808e1298` | `dit_ifft` | 928 |  | `scramble`, `fixmuldiv2_DD` | — |
| `808e1638` | `memclear_CDK` | 52 |  | — | — |
| `808e166c` | `memcpy_CDK` | 80 |  | — | — |
| `808e16bc` | `memmove_CDK` | 204 |  | `malloc`, `free` | — |
| `808e1788` | `scaleValues_SGL` | 180 |  | — | `cplxAnalysisQmfFiltering` |
| `808e183c` | `scaleValues` | 264 |  | — | `resetSbrDec`, `cplxSynthesisQmfFiltering` |
| `808e1944` | `getScalefactorShort` | 88 |  | — | `cplxAnalysisQmfFiltering` |
| `808e199c` | `getScalefactor_DBL` | 136 |  | — | `cplxSynthesisQmfFiltering` |
| `808e1a24` | `getScalefactor_SGL` | 92 |  | — | `cplxAnalysisQmfFiltering` |
| `808e1a80` | `preModulation` | 376 |  | `fixmuldiv2_DD` | `CLongBlock_InverseTransform`, `CShortBlock_InverseTransform` |
| `808e1bf8` | `preModulation_short` | 376 |  | `fMultDiv2_short_long`, `fixmuldiv2_DD`, `fixmuldiv2_SD` | `mdct` |
| `808e1d70` | `postModulation` | 372 |  | `fixmuldiv2_DD` | `CLongBlock_InverseTransform`, `CShortBlock_InverseTransform` |
| `808e1ee4` | `postModulation_short` | 424 |  | `fMultDiv2_short_long`, `fixmuldiv2_DD`, `fixmuldiv2_SD` | `mdct` |
| `808e208c` | `CDKprintf` | 36 | Breve; unica chiamata a `Printf_B` | `Printf_B` | — |
| `808e20b0` | `CDKprintfErr` | 56 | Dati: `_libc_data` | `fprintf` | `AacEncOpen`, `QCMain`, `FinalizeBitConsumption`, `encodeScaleFactorData`, `writeIndividualChannelStream` +5 |
| `808e20e8` | `CalcLdData` | 284 | Testi: `Error!!! negative Source Operand in CalcLdData`. Dati: `ldCoeff` | `fixmuldiv2_DD`, `CDKprintfErr` | `LdDataVector` |
| `808e2204` | `CalcLdData_short` | 288 | Testi: `Error!!! negative Source Operand in CalcLdData`. Dati: `ldCoeff_SGL` | `fixmuldiv2_DD`, `CDKprintfErr` | `CalcSfbTonality`, `reduceThresholds`, `AdjustThresholds`, `CalcFormFactor`, `EstimateScaleFactors` +3 |
| `808e2324` | `LdDataVector` | 88 |  | `CalcLdData` | — |
| `808e237c` | `LdDataVector_short` | 88 |  | `CalcLdData_short` | `psyMain`, `CalcBandEnergyOptimLong`, `CalcBandNrgMSOpt` |
| `808e23d4` | `mul_dbl_sgl_rnd` | 52 | Dati: `accu_r` | — | `CalcInvLdData`, `CalcInvLdData_short` |
| `808e2408` | `CalcInvLdData` | 308 | Dati: `pow2Coeff` | `fixmuldiv2_DD`, `mul_dbl_sgl_rnd` | `InvLdDataVector` |
| `808e253c` | `CalcInvLdData_short` | 312 | Dati: `pow2Coeff_SGL` | `fixmuldiv2_DD`, `mul_dbl_sgl_rnd` | `AdjustThresholds`, `prepareSfbPe`, `TnsDetect`, `PreProcessPnsChannelPair` |
| `808e2674` | `InvLdDataVector` | 88 |  | `CalcInvLdData` | — |
| `808e26cc` | `InitLdInt` | 464 | Dati: `ldIntCoeff` | `log`, `__muldf3`, `__truncdfsf2`, `__mulsf3`, `__addsf3` +5 | `AacInitDefaultConfig` |
| `808e289c` | `CalcLdInt` | 100 | Testi: `Error!!! negative or zero Source Operand in ldLD…`, `Error!!! Source Operand in ldLD_DATA_SCALING gre…`. Dati: `ldIntCoeff` | `CDKprintfErr` | `AdjustThresholds`, `prepareSfbPe` |
| `808e2900` | `InitInvSqrtTab` | 464 | Dati: `invSqrtTab` | `sqrt`, `__divdf3`, `__muldf3`, `__adddf3`, `__fixdfsi` +4 | `AacInitDefaultConfig` |
| `808e2ad0` | `invSqrtNorm2` | 276 | Testi: `Error!!! negative Source Operand in invSqrtNorm2…`. Dati: `invSqrtTab` | `fixmuldiv2_DD`, `CDKprintfErr` | `sqrtFixp`, `invFixp` |
| `808e2be4` | `sqrtFixp` | 64 |  | `invSqrtNorm2`, `fixmuldiv2_DD` | `CalcFormFactor` |
| `808e2c24` | `invFixp` | 60 |  | `invSqrtNorm2`, `fixmuldiv2_DD` | `AdjustThresholds` |
| `808e2c60` | `schur_div` | 84 |  | — | `CalcTnsFilter`, `CalculateChaosMeasure`, `lppTransposer` |
| `808e2cb4` | `CountLeadingBits` | 36 |  | — | `psyMain`, `ParcorToLpc`, `CalcTnsFilter`, `TnsDetect`, `CalculateChaosMeasure` +3 |
| `808e2cd8` | `fixmuldiv2_DD` | 12 |  | — | `psyMain`, `CalcSfbTonality`, `CalculateFullTonality`, `SpreadingMax`, `Transform_Real` +60 |
| `808e2ce4` | `fixmul` | 16 |  | — | `synCompactPrototypeFir`, `Lap1`, `fMultAbs` |
| `808e2cf4` | `fixmuldiv2_SD` | 16 |  | — | `PreEchoControl`, `BlockSwitching`, `dct_III`, `dct_II`, `dit_fft_short` +2 |
| `808e2d04` | `fixmuldiv2_DS` | 16 |  | — | `BlockSwitching`, `calculateSbrEnvelope`, `ResetLimiterBands` |
| `808e2d14` | `fixmuldiv2_SS` | 20 |  | — | `Transform_Real`, `decodeSbrData`, `CDK_sqrt_MantExp`, `numberOfBands`, `CalcBands` +2 |
| `808e2d28` | `fMultAbs` | 8 | Breve; unica chiamata a `fixmul` | `fixmul` | — |
| `808e2d30` | `fMultI` | 36 | Breve; unica chiamata a `fixmuldiv2_DD` | `fixmuldiv2_DD` | `AdjustThresholds`, `calcSfbPe` |
| `808e2d54` | `fMultDiv2_short_short` | 20 |  | — | `Transform_Real`, `CDK_divide_MantExp`, `calculateSbrEnvelope` |
| `808e2d68` | `fMultDiv2_short_long` | 16 |  | — | `BlockSwitching`, `calculateSbrEnvelope`, `dct_III`, `dct_II`, `lppTransposer` +3 |
| `808e2d78` | `fMultDiv2_long_short` | 16 |  | — | `noiseDetect`, `cplxAnalysisQmfFiltering`, `calculateSbrEnvelope` |
| `808e2d88` | `fMultDiv2Abs` | 8 | Breve; unica chiamata a `fixmuldiv2_DD` | `fixmuldiv2_DD` | — |
| `808e2d90` | `fMultAdd` | 32 | Breve; unica chiamata a `fixmadd_DD` | `fixmadd_DD` | `CalculateFullTonality`, `BlockSwitching` |
| `808e2db0` | `fMultSub` | 32 | Breve; unica chiamata a `fixmsub_DD` | `fixmsub_DD` | — |
| `808e2dd0` | `fixmadd_DD` | 48 | Breve; unica chiamata a `fixmuldiv2_DD` | `fixmuldiv2_DD` | `fMultAdd` |
| `808e2e00` | `fixmadd_SD` | 48 | Breve; unica chiamata a `fixmuldiv2_DD` | `fixmuldiv2_DD` | — |
| `808e2e30` | `fixmadd_DS` | 48 | Breve; unica chiamata a `fixmuldiv2_DD` | `fixmuldiv2_DD` | — |
| `808e2e60` | `fixmsub_DD` | 48 | Breve; unica chiamata a `fixmuldiv2_DD` | `fixmuldiv2_DD` | `fMultSub` |
| `808e2e90` | `fixmsub_SD` | 48 | Breve; unica chiamata a `fixmuldiv2_DD` | `fixmuldiv2_DD` | — |
| `808e2ec0` | `fixmsub_DS` | 48 | Breve; unica chiamata a `fixmuldiv2_DD` | `fixmuldiv2_DD` | — |

## Independent/Aac/Common/CDK\_tools/CDK\_bitstream.c

1 funzioni, da `808b9e58` a `808b9e58`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808b9e58` | `DeleteBitStream` | 60 |  | `__DeleteBitBuffer`, `PoolFreeEx` | `aac_decode_end`, `AacEncClose` |

## Independent/Aac/Common/CDK\_tools/CDK\_bitbuffer.c

1 funzioni, da `808ba5a0` a `808ba5a0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808ba5a0` | `__DeleteBitBuffer` | 24 | Breve; unica chiamata a `PoolFreeEx` | `PoolFreeEx` | `DeleteBitStream` |

## Independent/Aac/Encoder/fastaacenc/aacenc.c

4 funzioni, da `808bac50` a `808bc4c8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808bac50` | `AacEncOpen` | 5128 | Testi: `Configuration not allowed!`. Dati: `InverseSquareRoot` | `PoolAllocEx`, `CDKprintfErr`, `__floatsisf`, `__mulsf3`, `__fixsfsi` +25 | `aac_encode_init` |
| `808bc058` | `CountDSEbits` | 108 |  | — | `AacEncEncodeFrame` |
| `808bc0c4` | `AacEncEncodeFrame` | 1028 |  | `psyFeedInputBuffer`, `psyMain`, `CountDSEbits`, `AdjustBitrate`, `QCMain` +6 | `aac_encode_frame_thread`, `aac_encode_frame` |
| `808bc4c8` | `AacEncClose` | 1004 |  | `PoolFreeEx`, `DeleteBitStream` | `aac_encode_end` |

## Independent/Aac/Encoder/fastaacenc/trans\_headers.c

1 funzioni, da `808bd038` a `808bd038`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808bd038` | `InitAdts` | 344 | Dati: `sampleRates`, `mode2config` | `PoolAllocEx`, `InitCrc` | `AacEncOpen` |

## Independent/Aac/Encoder/fastaacenc/psy\_main.c

2 funzioni, da `808bd7d0` a `808bd938`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808bd7d0` | `PsyNew` | 360 | Dati: `PsyInputBufferInit`, `PsyStatic` | `PoolAllocEx`, `PsyDataInit`, `TnsDataInit`, `ScratchPsychInit`, `ChaosMeasureInit` +1 | `AacEncOpen` |
| `808bd938` | `PsyOutNew` | 252 | Dati: `PsyOutElements` | `PoolAllocEx`, `PsyOutChannelInit` | `AacEncOpen` |

## Independent/Aac/Encoder/fastaacenc/channel\_map.c

1 funzioni, da `808c070c` a `808c070c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808c070c` | `InitChannelMapping` | 444 | Dati: `channel_assignment` | `PoolAllocEx`, `initElement` | `AacEncOpen` |

## Independent/Aac/Encoder/fastaacenc/aacEnc\_ram.c

9 funzioni, da `808c0b50` a `808c0cf0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808c0b50` | `PsyDataInit` | 52 |  | `PoolAllocEx` | `PsyNew` |
| `808c0b84` | `ScratchPsychInit` | 52 |  | `PoolAllocEx` | `PsyNew` |
| `808c0bb8` | `TnsDataInit` | 52 |  | `PoolAllocEx` | `PsyNew` |
| `808c0bec` | `ChaosMeasureInit` | 52 |  | `PoolAllocEx` | `PsyNew` |
| `808c0c20` | `PnsDataInit` | 52 |  | `PoolAllocEx` | `PsyNew` |
| `808c0c54` | `PsyOutChannelInit` | 52 |  | `PoolAllocEx` | `PsyOutNew` |
| `808c0c88` | `BitLookUpInit` | 52 |  | `PoolAllocEx` | `BCNew` |
| `808c0cbc` | `MergeGainLookUpInit` | 52 |  | `PoolAllocEx` | `BCNew` |
| `808c0cf0` | `QCchannelInit` | 52 |  | `PoolAllocEx` | `QCOutNew` |

## Independent/Aac/Encoder/fastaacenc/qc\_main.c

3 funzioni, da `808c0d6c` a `808c0e80`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808c0d6c` | `QCOutNew` | 268 | Dati: `QCelement` | `PoolAllocEx`, `QCchannelInit` | `AacEncOpen` |
| `808c0e78` | `QCOutInit` | 8 | Restituisce sempre 0 | — | `AacEncOpen` |
| `808c0e80` | `QCNew` | 232 |  | `PoolAllocEx`, `AdjThrNew`, `BCNew` | `AacEncOpen` |

## Independent/Aac/Encoder/fastaacenc/adj\_thr.c

1 funzioni, da `808c1e0c` a `808c1e0c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808c1e0c` | `AdjThrNew` | 192 |  | `PoolAllocEx` | `QCNew` |

## Independent/Aac/Encoder/fastaacenc/bitenc.c

1 funzioni, da `808c3890` a `808c3890`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808c3890` | `BSInitNew` | 108 |  | `PoolAllocEx`, `InitHuffCodeBook` | `AacEncOpen` |

## Independent/Aac/Encoder/fastaacenc/dyn\_bits.c

1 funzioni, da `808cb6e4` a `808cb6e4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808cb6e4` | `BCNew` | 156 |  | `PoolAllocEx`, `BitLookUpInit`, `MergeGainLookUpInit` | `QCNew` |

## Independent/Aac/Encoder/fastaacenc/bit\_cnt.c

1 funzioni, da `808cc660` a `808cc660`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808cc660` | `InitHuffCodeBook` | 252 | Dati: `huffCodeBook` | `PoolAllocEx`, `CreateBitStream`, `FeedBuffer` | `BSInitNew` |

## Independent/Aac/Decoder/Sbr/sbrdecoder.c

3 funzioni, da `808cdfd4` a `808cea58`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808cdfd4` | `openSBR` | 1296 |  | `PoolAllocEx`, `CDK_Init`, `initHeaderData`, `createSbrDec`, `memset` | `aac_decode_frame` |
| `808ce4e4` | `applySBR` | 1396 |  | `CreateBitStream`, `InitBitStream`, `ReadBits`, `initHeaderData`, `resetFreqBandTables` +9 | `aac_decode_frame` |
| `808cea58` | `closeSBR` | 812 |  | `PoolFreeEx` | `aac_decode_end` |
