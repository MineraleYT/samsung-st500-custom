# Schermi e disegno: funzioni, parte 2 di 2

[Inizio](../README.md) · [Schermi e disegno](README.md) · [precedente](funzioni-01.md)

## Tra Os/Gdi/Display.c e Os/Gdi/Font/Font.c

36 funzioni, da `800e0998` a `800e1f6c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800e0998` | `GdiBeginPaint` | 8 | Breve; unica chiamata a `GdiGetDisplayContext` | `GdiGetDisplayContext` | — |
| `800e09a0` | `GdiEndPaint` | 68 |  | `GdiEmptyRect`, `GdiReleaseDisplayContext` | — |
| `800e09e4` | `GdiSelectBitmap` | 68 |  | — | `PipLayerCreate`, `PipLayerCustomCreate`, `PipDrawRect`, `AppOsdCreateBufferEx`, `AppOsdStretchToDisplay` +14 |
| `800e0a28` | `GdiSelectFont` | 144 |  | `GdiMapVirtualCoord`, `GdiScaleByInvisibleFrame` | `GdiLoadFontEx`, `PipLayerSetGdi`, `AppLoadFont`, `AppOsdCreateBufferEx`, `AppOsdDuplicateBuffer` +17 |
| `800e0ab8` | `GdiDeselectFont` | 16 |  | — | `GdiLoadFontEx`, `DirectDestroyFont` |
| `800e0ac8` | `GdiSetBrushColor` | 12 |  | — | `AppOsdSetAttribute`, `AppGrSetGdaEx` |
| `800e0ad4` | `GdiGetBrushColor` | 8 |  | — | `AppOsdDrawShape`, `AppGrDrawShape`, `AppGrDrawGraphics` |
| `800e0adc` | `GdiSetPenColor` | 12 |  | — | `AppOsdSetAttribute`, `AppGrSetGdaEx` |
| `800e0ae8` | `GdiGetPenColor` | 8 |  | — | `AppOsdDrawShape`, `AppGrDrawShape`, `AppGrDrawGraphics` |
| `800e0af0` | `GdiSelectPalette` | 12 |  | — | `AppOsdDuplicateBuffer`, `AppOsdDuplicateAttr`, `AppOsdStretchToDisplay` |
| `800e0afc` | `GdiSetTextColor` | 36 |  | — | `AppOsdSetAttribute`, `IndexSelect`, `IndexDrawScreen`, `AppGrSetGdaEx` |
| `800e0b20` | `GdiGetTextBkColor` | 8 |  | — | `FntDrawText`, `FntDrawTextEx`, `FntDrawText`, `FntDrawTextEx` |
| `800e0b28` | `GdiSetBkMode` | 12 |  | — | `AppOsdSetAttribute`, `AppGrSetGdaEx`, `MonitorGStabilizerCapture`, `MonitorTranscoderCapture` |
| `800e0b34` | `GdiSetProportionalMode` | 12 |  | — | `AppOsdSetAttribute`, `AppGrSetGdaEx` |
| `800e0b40` | `GdiSetTextCharacterExtra` | 76 |  | `GdiMapVirtualCoord`, `GdiScaleByInvisibleFrame` | `AppOsdSetAttribute`, `AppGrSetGdaEx` |
| `800e0b8c` | `GdiSetTextSize` | 132 |  | `GdiMapVirtualCoord`, `GdiScaleByInvisibleFrame` | `AppOsdSetAttribute`, `IndexDrawScreen`, `AppGrSetGdaEx` |
| `800e0c10` | `GdiGetTextSize` | 20 |  | — | `StillCaptureStampDateEx`, `GetDateStampRect`, `GenerateDateStamp`, `StillCaptureStampDateQuickPreview`, `GetDateStampRectLdc` +1 |
| `800e0c24` | `GdiGetDeviceCaps` | 116 | Chiama tramite puntatore | `GdiMapVirtualCoordInv` | `AppGetParamLong`, `PipLayerCreate`, `PipLayerCustomCreate`, `AppOsdSelectDisplayContext`, `AppOsdDuplicateBuffer` +9 |
| `800e0c98` | `GdiSetBorder` | 132 |  | `GdiMapVirtualCoord`, `GdiScaleByInvisibleFrame` | `PipDrawRect`, `AppOsdSetAttribute`, `IndexSelect`, `AppGrSetGdaEx` |
| `800e0d1c` | `GdiSetBlend` | 12 |  | — | — |
| `800e0d28` | `GdiSetCenter` | 12 |  | — | `AppOsdSetAttribute`, `AppGrSetGdaEx` |
| `800e0d34` | `GdiSetFlipping` | 12 |  | — | `AppOsdSetAttribute` |
| `800e0d40` | `GdiFlip` | 92 | Chiama tramite puntatore | `CPU_FlushDCacheRegion` | `AppOsdSetAttribute` |
| `800e0d9c` | `GdiSetBitmapColor` | 36 |  | — | `AppOsdSetAttribute` |
| `800e0dc0` | `GdiSetVirtualMode` | 96 |  | — | `PipLayerCreate`, `PipLayerCustomCreate`, `AppOsdDuplicateBuffer`, `AppOsdScaleSetMode`, `AppOsdSetAttribute` +3 |
| `800e0e20` | `GdiSetInvisibleFrame` | 16 |  | — | `AppOsdSetAttribute` |
| `800e0e30` | `FntGetTextSize` | 68 |  | — | `FntDrawText`, `FntDrawTextEx` |
| `800e0e74` | `FntDrawText` | 812 | Chiama tramite puntatore | `GdiFlipRect`, `FntGetTextSize`, `GdiGetTextBkColor` | in tabella: `sFontFixProc` |
| `800e11a0` | `FntDrawTextEx` | 804 | Chiama tramite puntatore | `GdiFlipRect`, `FntGetTextSize`, `GdiGetTextBkColor` | in tabella: `sFontFixProc` |
| `800e14c4` | `GdiSetHlRect` | 508 | Dati: `uiThkX0`, `uiThkY0`, `uiThkX1` +1 | `LayerGetHandle`, `LayerHold`, `LayerSetFrameBuffer`, `LayerMove`, `LayerRelease` | `AppOsdSetHlRect`, `AppOsdShowHlr` |
| `800e16c0` | `GdiConfigHlRect` | 340 | Dati: `uiThkY0`, `uiThkX0`, `uiThkX1` +1 | `LayerGetHandle`, `LayerSetBgColor`, `LayerGetBlending`, `LayerSetBlending` | `AppOsdConfigHlRect`, `AppOsdShowHlr` |
| `800e1814` | `GdiShowHlRect` | 364 | Dati: `uiHlEnable.0` | `LayerGetHandle`, `LayerShow` | `AppOsdShowHlRect`, `AppOsdShowHlr` |
| `800e1980` | `FntGetTextSize` | 204 |  | — | `FntDrawText` |
| `800e1a4c` | `FntDrawText` | 976 | Chiama tramite puntatore | `GdiFlipRect`, `FntGetTextSize`, `GdiGetTextBkColor` | in tabella: `sFontVarProc` |
| `800e1e1c` | `FntGetTextSizeEx` | 336 |  | — | `FntDrawTextEx` |
| `800e1f6c` | `FntDrawTextEx` | 1008 | Chiama tramite puntatore | `GdiFlipRect`, `FntGetTextSizeEx`, `GdiGetTextBkColor` | in tabella: `sFontVarProc` |

## Os/Gdi/Font/Font.c

2 funzioni, da `800e235c` a `800e2604`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800e235c` | `GdiCreateFont` | 680 | Testi: `Font type %d not recognized`. Dati: `sFontVarProc`, `sFontFixProc` | `memset`, `_fx_directory_information_get`, `PoolAllocEx`, `_fx_file_open`, `_fx_file_read` +3 | `GdiLoadFontEx` |
| `800e2604` | `GdiDeleteFont` | 60 |  | `PoolFreeEx` | `GdiLoadFontEx`, `AppLoadFont`, `DirectDestroyFont` |

## Tra Os/Gdi/Font/Font.c e Os/Gdi/Bitmap.c

1 funzioni, da `800e2640` a `800e2640`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800e2640` | `GdiLoadFontEx` | 204 | Testi: `GdiLoadFont - %s NOT loaded`, `GdiLoadFont - %s` | `GdiCreateFont`, `Printf_B`, `GdiDeselectFont`, `GdiDeleteFont`, `GdiSelectFont` | `AppLoadFont`, `DirectLoadFontEx` |

## Os/Gdi/Bitmap.c

4 funzioni, da `800e270c` a `800e2a34`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800e270c` | `GdiCreateCompatibleBitmapEx` | 652 |  | `PoolAllocEx`, `CPU_FlushDCacheRegion`, `PoolCallocEx`, `VOPU_GetBackgroundColor` | `AppOsdCreateBufferEx`, `AppOsdScaleSetMode`, `BrowseIndexStart`, `BrowseMenuStart`, `BrowseMenuDoPip` +2 |
| `800e2998` | `GdiUpdateBitmap` | 28 |  | — | `GdiCreateBitmapEx`, `BrowseImageUpdate` |
| `800e29b4` | `GdiCreateBitmapEx` | 128 |  | `PoolAllocEx`, `GdiUpdateBitmap` | `GdiLoadZbmEx`, `GdiParseZbmBuffer`, `GdiLoadPngEx`, `PipLayerCreate`, `PipLayerCustomCreate` +5 |
| `800e2a34` | `GdiDeleteBitmap` | 96 |  | `PoolFreeEx` | `GdiDrawZbm`, `GdiDrawZbmBuffer`, `GdiDeleteDisplayContext`, `GdiDrawPng`, `AppOsdScaleSetMode` +5 |

## Tra Os/Gdi/Bitmap.c e Os/Gdi/FileFormat/Png.c

24 funzioni, da `800e2a94` a `800e2f28`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800e2a94` | `GdiSetBitmapBits` | 12 |  | — | `PipLayerDestroy`, `BrowseReleaseImageBuffer`, `StillCaptureStampDateEx`, `PasteDateStamp`, `StillCaptureDrawDateStamp` |
| `800e2aa0` | `GdiGetBitmapBits` | 8 |  | — | `BrowseMenuDoPip`, `BrowseMenuGetDisplayBuffer` |
| `800e2aa8` | `GdiGetBitmapWidth` | 20 |  | — | — |
| `800e2abc` | `GdiGetBitmapHeight` | 20 |  | — | — |
| `800e2ad0` | `GdiCopyRect` | 36 |  | — | `DrawFrame`, `GdiDrawFrame`, `IndexDrawScreen` |
| `800e2af4` | `GdiSetRect` | 24 |  | — | `GdiDrawFilledRoundFrame`, `GdiDrawRoundFrame`, `GdiDrawRectFrame`, `GdiSetJpegDrawOffset`, `GdiDrawJpeg` +8 |
| `800e2b0c` | `GdiOffsetRect` | 52 |  | — | `IndexSelect`, `IndexDrawScreen` |
| `800e2b40` | `GdiOrganizeRect` | 84 |  | — | — |
| `800e2b94` | `GdiInflateRect` | 52 |  | — | `GdiDrawRoundFrame`, `IndexDrawScreen` |
| `800e2bc8` | `GdiDeflateRect` | 52 |  | — | `DrawFrame`, `GdiDrawRectFrame`, `StillCaptureStampDateEx`, `GetDateStampRect`, `StillCaptureStampDateQuickPreview` +1 |
| `800e2bfc` | `GdiMoveRect` | 52 |  | — | — |
| `800e2c30` | `GdiResizeRect` | 28 |  | — | — |
| `800e2c4c` | `GdiEmptyRect` | 20 |  | — | `GdiEndPaint` |
| `800e2c60` | `GdiIsRectEmpty` | 40 |  | — | — |
| `800e2c88` | `GdiIntersectRect` | 136 |  | — | — |
| `800e2d10` | `GdiPtInRect` | 76 |  | — | — |
| `800e2d5c` | `GdiGetRectWidth` | 16 |  | — | `IndexSelect`, `BrowseIndexDisplayScreen`, `IndexDrawScreen`, `BrowseMenuStart` |
| `800e2d6c` | `GdiGetRectHeight` | 16 |  | — | `IndexSelect`, `BrowseIndexDisplayScreen`, `IndexDrawScreen`, `BrowseMenuStart` |
| `800e2d7c` | `GdiInit` | 8 | Restituisce sempre 1 | — | in tabella: `sSectionInit` |
| `800e2d84` | `CalcY` | 60 |  | — | `GdiLoadPngEx` |
| `800e2dc0` | `CalcU` | 120 |  | — | `GdiLoadPngEx` |
| `800e2e38` | `CalcV` | 108 |  | — | `GdiLoadPngEx` |
| `800e2ea4` | `png_read_data` | 132 | Testi: `Read Error` | `png_error`, `memcpy` | via puntatore: `GdiLoadPngEx` |
| `800e2f28` | `png_cexcept_error` | 12 | Breve; unica chiamata a `Printf_B`. Testi: `LIBPNG ERROR: %s` | `Printf_B` | via puntatore: `GdiLoadPngEx` |

## Os/Gdi/FileFormat/Png.c

3 funzioni, da `800e2f34` a `800e2f78`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800e2f34` | `png_malloc_func` | 48 | Breve; unica chiamata a `PoolAllocEx` | `PoolAllocEx` | via puntatore: `GdiLoadPngEx` |
| `800e2f64` | `png_mfree_func` | 20 | Breve; unica chiamata a `PoolFreeEx` | `PoolFreeEx` | via puntatore: `GdiLoadPngEx` |
| `800e2f78` | `GdiLoadPngEx` | 2908 | Testi: `Error reading sig bytes, rSize = %d`, `Error reading file, rSize = %d`, `1.2.24` +5. Dati: `ulParamZLightLTable` | `memset`, `_fx_directory_information_get`, `PoolAllocEx`, `_fx_file_open`, `_fx_file_read` +26 | `GdiDrawPng`, `ApsLoadObject` |

## Tra Os/Gdi/FileFormat/Png.c e Ip/ImgProcess.c

33 funzioni, da `800e3ad4` a `800e61e8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800e3ad4` | `GdiDrawPngEx` | 520 | Chiama tramite puntatore | `GdiMapAllPoints`, `GdiMapOriginPoints`, `GdiMapVirtualCoord`, `GdiMapInvisibleFrame`, `GdiFlipRect` +3 | `GdiDrawPng` |
| `800e3cdc` | `GdiDrawPng` | 140 |  | `GdiLoadPngEx`, `GdiDrawPngEx`, `GdiDeleteBitmap` | `AppOsdDrawFile` |
| `800e3d68` | `GdiBitmapToImage` | 76 |  | — | `ApsLoadObject` |
| `800e3db4` | `GdiSetJpegDrawOffset` | 60 | Dati: `sJpegDrawOffset` | `GdiSetRect` | `AppGrSetGdaEx` |
| `800e3df0` | `GdiDrawJpeg` | 1116 | Dati: `sJpegDrawOffset`, `bDrawJpgKeepAR` | `GdiSetRect`, `GdiMapAllPoints`, `GdiMapVirtualCoord`, `GdiScaleByInvisibleFrame`, `CPU_FlushDCacheRegion` +3 | `AppGrDrawImageID`, `AppGrDrawFileEx`, `AppGrDrawYuvBuffer` |
| `800e424c` | `GdiDrawFileKeepAspectRatio` | 12 | Imposta `bDrawJpgKeepAR` | — | `AppSetParamLong` |
| `800e4258` | `GdiGetDrawFileKeepAspectRatio` | 12 | Restituisce `bDrawJpgKeepAR` | — | `AppGrDrawAlpha` |
| `800e4264` | `GdiGetJpegDrawOffset` | 12 | Dati: `sJpegDrawOffset` | — | `AppGrDrawAlpha` |
| `800e4270` | `SetPixel` | 80 |  | — | in tabella: `sDcYuv4` |
| `800e42c0` | `GetPixel` | 100 |  | — | in tabella: `sDcYuv4` |
| `800e4324` | `FillRect` | 188 |  | — | in tabella: `sDcYuv4` |
| `800e43e0` | `FloodFill` | 8 | Vuota: non fa nulla | — | in tabella: `sDcYuv4` |
| `800e43e8` | `DrawLine` | 8 | Vuota: non fa nulla | — | in tabella: `sDcYuv4` |
| `800e43f0` | `BlitFont` | 456 |  | — | in tabella: `sDcYuv4` |
| `800e45b8` | `StretchBlitFont` | 652 |  | — | in tabella: `sDcYuv4` |
| `800e4844` | `SelectPalette` | 8 | Vuota: non fa nulla | — | in tabella: `sDcYuv4` |
| `800e484c` | `StretchBlit` | 252 |  | `PathCreate`, `PathScaleBest`, `PathDestroy` | `Blit` |
| `800e4948` | `Blit` | 88 |  | `StretchBlit` | in tabella: `sDcYuv4` |
| `800e49a0` | `SetPixel` | 96 |  | — | in tabella: `sDcYuv` |
| `800e4a00` | `GetPixel` | 96 |  | — | in tabella: `sDcYuv` |
| `800e4a60` | `FillRect` | 204 |  | — | in tabella: `sDcYuv` |
| `800e4b2c` | `FloodFill` | 8 | Vuota: non fa nulla | — | in tabella: `sDcYuv` |
| `800e4b34` | `DrawLine` | 688 |  | — | in tabella: `sDcYuv` |
| `800e4de4` | `Convert422To444` | 240 |  | — | `BlitFont`, `StretchBlitFont` |
| `800e4ed4` | `Convert444To422` | 248 |  | — | `BlitFont`, `StretchBlitFont` |
| `800e4fcc` | `BlitFont` | 744 | Dati: `ulParamZLightLTable` | `PoolAllocEx`, `Convert422To444`, `Convert444To422`, `PoolFreeEx` | in tabella: `sDcYuv` |
| `800e52b4` | `StretchBlitFont` | 932 |  | `PoolAllocEx`, `Convert422To444`, `Convert444To422`, `PoolFreeEx` | in tabella: `sDcYuv` |
| `800e5658` | `SelectPalette` | 8 | Vuota: non fa nulla | — | in tabella: `sDcYuv` |
| `800e5660` | `StretchBlit` | 288 |  | `PathCreate`, `PathScaleBest`, `PathDestroy` | `Blit` |
| `800e5780` | `Blit` | 88 |  | `StretchBlit` | in tabella: `sDcYuv` |
| `800e57d8` | `DrawPoly` | 324 |  | — | in tabella: `sDcYuv` |
| `800e6120` | `_capture_prepareBuffer` | 200 |  | — | — |
| `800e61e8` | `_capture_getBlockPointer` | 88 |  | — | — |

## LCD frontale (FPGA)

58 funzioni, da `80748484` a `8074a120`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80748484` | `FpgaSetPower` | 84 |  | `I43_SetGPIOEx`, `FpgaSetRESET`, `OsThreadSleepMS`, `FpgaSetCS`, `FpgaSetDCLK` | `Fpga_get_version`, `Fpga_get_id`, `Fpga_display_test`, `Fpga_display_FrontLCD`, `fwup_show_diaglogue` +4 |
| `807484d8` | `FpgaDelaySPI` | 36 |  | — | `FpgaSendByte`, `FpgaSendAddress`, `FpgaReadnByte` |
| `807484fc` | `FpgaSendByte` | 124 |  | `FpgaSetDCLK`, `I43_SetGPIOEx`, `FpgaDelaySPI` | `FpgaWriteCmdData`, `FpgaSetIconview`, `FpgaCheckVersion`, `Fpga2RomWREN`, `Fpga2RomWRDI` +9 |
| `80748578` | `FpgaWriteCmdData` | 72 |  | `FpgaSetCS`, `FpgaSendByte` | `Fpga_display_FrontLCD`, `FpgaAnimationView`, `FpgaSetLiveview`, `FpgaSetIconview` |
| `807485c0` | `FpgaAnimationView` | 36 |  | `FpgaWriteCmdData` | `FrontLCD_SetFrontLCD_VideoOut` |
| `807485e4` | `FpgaSetLiveview` | 16 | Breve; unica chiamata a `FpgaWriteCmdData` | `FpgaWriteCmdData` | `SystemTimer`, `FrontLCD_SetFrontLCD_VideoOut` |
| `807485f4` | `FpgaSetIconview` | 100 |  | `FpgaWriteCmdData`, `FpgaSetCS`, `FpgaSendByte` | `Fpga_display_test`, `HCE_ChangeHCEMode4Bootup`, `SystemTimer`, `FpgaBmptest`, `FrontLCD_SetFrontLCD_VideoOut` |
| `80748658` | `FpgaSendAddress` | 124 |  | `FpgaSetDCLK`, `I43_SetGPIOEx`, `FpgaDelaySPI` | `Fpga2ReadDataBytes`, `Fpga2PageProgram`, `Fpga2SectorErase` |
| `807486d4` | `FpgaReadnByte` | 224 |  | `I43_ConfigGPIOEx`, `FpgaSetDCLK`, `FpgaDelaySPI`, `I43_GetGPIOEx` | `FpgaCheckVersion`, `Fpga2RomRDID`, `Fpga2RomRDSR`, `Fpga2ReadDataBytes` |
| `807487b4` | `FpgaCheckVersion` | 72 |  | `FpgaSetCS`, `FpgaSendByte`, `FpgaReadnByte` | `Fpga_get_version`, `fwup_show_diaglogue`, `SystemInfoDisplay` |
| `807487fc` | `Fpga2RomWREN` | 48 |  | `FpgaSetCS`, `FpgaSendByte` | `Fpga2RomWRSR`, `Fpga2PageProgram`, `Fpga2SectorErase`, `Fpga2ChipErase` |
| `8074882c` | `Fpga2RomWRDI` | 48 |  | `FpgaSetCS`, `FpgaSendByte` | — |
| `8074885c` | `Fpga2RomRDID` | 84 |  | `FpgaSetCS`, `FpgaSendByte`, `FpgaReadnByte` | `Fpga_get_id`, `FpgaBmpWrite` |
| `807488b0` | `Fpga2RomRDSR` | 84 |  | `FpgaSetCS`, `FpgaSendByte`, `FpgaReadnByte` | `Fpga2RomWRSR`, `Fpga2PageProgram`, `Fpga2SectorErase`, `Fpga2ChipErase` |
| `80748904` | `Fpga2RomWRSR` | 100 | Dati: `gSerialFalshRegisters` | `Fpga2RomWREN`, `FpgaSetCS`, `FpgaSendByte`, `Fpga2RomRDSR` | `FpgaBmpWrite` |
| `80748968` | `Fpga2ReadDataBytes` | 104 |  | `FpgaSetCS`, `FpgaSendByte`, `FpgaSendAddress`, `FpgaReadnByte` | — |
| `807489d0` | `Fpga2PageProgram` | 148 | Dati: `gSerialFalshRegisters` | `Fpga2RomWREN`, `FpgaSetCS`, `FpgaSendByte`, `FpgaSendAddress`, `Fpga2RomRDSR` | `FpgaBmpWrite` |
| `80748a64` | `Fpga2SectorErase` | 100 | Dati: `gSerialFalshRegisters` | `Fpga2RomWREN`, `FpgaSetCS`, `FpgaSendByte`, `FpgaSendAddress`, `Fpga2RomRDSR` | — |
| `80748ac8` | `Fpga2ChipErase` | 88 | Dati: `gSerialFalshRegisters` | `Fpga2RomWREN`, `FpgaSetCS`, `FpgaSendByte`, `Fpga2RomRDSR` | `FpgaBmpWrite` |
| `80748b20` | `Fpga2DeepPowerDown` | 48 |  | `FpgaSetCS`, `FpgaSendByte` | — |
| `80748b50` | `Fpga2ReleasePowerDown` | 48 |  | `FpgaSetCS`, `FpgaSendByte` | — |
| `80748f54` | `FpgaBmptest` | 88 |  | `FpgaSetIconview`, `OsThreadSleepMS` | — |
| `80748fac` | `FrontLCDBacklight` | 52 |  | `OsThreadSleepMS`, `I43_SetGPIOEx` | `Fpga_display_test`, `Fpga_display_FrontLCD`, `Btn_LcdOn_inSaveMode`, `HCE_ChangeHCEMode4Bootup`, `SystemTimer` +3 |
| `80748fe0` | `FrontLCDPower` | 60 |  | `I43_SetGPIOEx`, `FrontLCDSetCS`, `FrontLCDSetDCLK` | `Fpga_display_test`, `Fpga_display_FrontLCD`, `FrontLCD_SetPowerOn`, `FrontLCD_SetPowerOff` |
| `8074901c` | `FrontLCDDelaySPI` | 28 |  | — | `FrontLCDSendByte` |
| `80749038` | `FrontLCDSendByte` | 124 |  | `FrontLCDSetDCLK`, `GpioGroupSet`, `FrontLCDDelaySPI` | `FrontLCDSetData` |
| `807490b4` | `FrontLCDSetData` | 72 |  | `FrontLCDSetCS`, `FrontLCDSendByte` | `FrontLCDInit` |
| `807490fc` | `FrontLCDInit` | 88 |  | `FrontLCDSetData` | `Fpga_display_test`, `Fpga_display_FrontLCD`, `FrontLCD_SetPowerOn` |
| `80749154` | `Bitmap_Get4ByteValue` | 52 |  | — | — |
| `80749188` | `Bitmap_Debug_Binary_BYTE` | 8 | Vuota: non fa nulla | — | — |
| `80749190` | `Bitmap_SetConvertStatus` | 16 | Dati: `gBitmapConverting` | — | `Bitmap_Convert24bitRGBTo18Data` |
| `807491a0` | `Bitmap_GetConvertStatus` | 12 | Restituisce `gBitmapConverting` | — | `SystemTimer` |
| `807491ac` | `Bitmap_Print_Byte_Array` | 8 | Vuota: non fa nulla | — | — |
| `807491b4` | `Bitmap_SkipBitMapPadding` | 60 |  | — | `Bitmap_Convert24bitRGBTo18Data` |
| `807491f0` | `Bitmap_Convert24bitRGBTo18Data` | 1664 | Testi: `i:\gun.bmp`, `un.bmp`, `.b18` +1. Dati: `target_byte.1`, `source_byte.0` | `memset`, `sscanf`, `DirectFsFileOpen`, `Bitmap_SetConvertStatus`, `DirectPoolAllocEx` +9 | — |
| `80749870` | `FrontLCD_SetPowerOn` | 128 | Dati: `gFrontLCD_HW_Status` | `FpgaSetPower`, `FrontLCDPower`, `OsThreadSleepMS`, `FrontLCDInit` | `HCE_ChangeHCEMode4Bootup`, `FrontLCD_SetFrontLCD_VideoOut`, `UI_Front_LCD_LCD_Setting_Handler` |
| `807498f0` | `FrontLCD_SetBackLightOn` | 40 | Dati: `gFrontLCD_HW_Status` | `FrontLCDBacklight` | — |
| `80749918` | `FrontLCD_SetQuickViewWaitFlag` | 112 | Dati: `gQuickViewWait`, `guwQuickViewTimeMSec` | `I43_SetParam`, `I43_ConfigCapture`, `SetAdvancedShotToShot`, `ConfigGet` | `SetVoiceMemo`, `FrontLCD_SetFrontLCD_VideoOut_VoiceMemo…`, `FrontLCD_SetQuickViewStopForDoubleSelfT…`, `Front_LCD_Selftimer_Restart_Action`, `Front_LCD_Selftimer_Cancel_Action` +2 |
| `80749988` | `FrontLCD_SetQuickViewIndefinitely` | 84 | Dati: `gQuickViewWait` | `GetSysVoiceMemo`, `I43_SetParam`, `I43_ConfigCapture` | `CaptureImageSingle` |
| `807499dc` | `FrontLCD_GetQuickViewWaitFlag` | 12 | Restituisce `gQuickViewWait` | — | `HceMain`, `SecondaryButtonHandler`, `CaptureImageSingle`, `HCE_WaitForMsg`, `process_fr_main_special_release_operati…` +1 |
| `807499e8` | `FrontLCD_DrawPreviewOSD` | 164 | Dati: `drawed.1`, `gQuickViewWait` | `Front_LCD_UI_Event_Handler` | `SecondaryButtonHandler`, `CaptureImageSingle`, `HCE_WaitForMsg` |
| `80749a8c` | `FrontLCD_StopQuickViewWait` | 8 | Breve; unica chiamata a `DirectTerminateQp` | `DirectTerminateQp` | `UI_Front_LCD_QuickView_Display_Handler` |
| `80749a94` | `FrontLCD_SetFrontLCD_VideoOut` | 340 | Dati: `gFrontLCD_DISPLAY_Status`, `gModeStatus` | `For_UI_Set_FrontLCD_Enable`, `IsTVConnected`, `UI_Get_Capture_State`, `FrontLCD_SetPowerOn`, `FpgaSetIconview` +3 | `FrontLCD_DrawQuickViewStopButtonOSD`, `FrontLCD_SetPowerOff`, `FrontLCD_SetFrontLCD_VideoOut_FunctionI…`, `FrontLCD_DisplayIndexImageToFrontLCD`, `FrontLCD_SetFrontLCD_VideoOut_ShutterIn…` +6 |
| `80749be8` | `FrontLCD_DrawQuickViewStopButtonOSD` | 60 | Dati: `gQuickViewWait` | `Front_LCD_Quick_View_Stop_Button_Display`, `FrontLCD_SetFrontLCD_VideoOut` | `CaptureImageSingle` |
| `80749c24` | `FrontLCD_SetPowerOff` | 96 | Dati: `gFrontLCD_HW_Status` | `For_UI_Set_FrontLCD_Enable`, `FrontLCDPower`, `FrontLCDBacklight`, `FpgaSetPower`, `FrontLCD_SetFrontLCD_VideoOut` | `HandleButtonMessage`, `HCE_PowerOff`, `SystemTimer`, `FrontLCD_SetFrontLCD_VideoOut_VoiceMemo…`, `UI_Front_LCD_LCD_Setting_Handler` +1 |
| `80749c84` | `FrontLCD_SetFrontLCD_VideoOut_FunctionInfo` | 188 | Dati: `gModeStatus`, `sSysSet` | `GetSysFlashMode`, `FrontLCD_SetFrontLCD_VideoOut` | `FrontLCD_DisplayIndexImageToFrontLCD`, `FrontLCD_SetFrontLCD_VideoOut_VoiceMemo…` |
| `80749d40` | `FrontLCD_DisplayIndexImageToFrontLCD` | 68 |  | `FrontLCD_SetFrontLCD_VideoOut`, `FrontLCD_SetFrontLCD_VideoOut_FunctionI…` | `UI_Front_LCD_Image_Display_Handler` |
| `80749d84` | `FrontLCD_SetFrontLCD_VideoOut_ShutterInfo` | 168 | Dati: `gFrontLcdFlag`, `gModeStatus` | `GetSysVoiceMemo`, `FrontLCD_SetFrontLCD_VideoOut`, `GetHceStatus` | `CommonProcessForPressedShutter2`, `CommonProcessForReleasedShutter1`, `CommonProcessForPressedShutter1` |
| `80749e2c` | `FrontLCD_SetFrontLCD_VideoOut_VoiceMemoProcess` | 232 | Dati: `gFrontLCD_HW_Status`, `gFrontLcdFlag`, `gFrontLCD_DISPLAY_Status` +1 | `FrontLCD_SetFrontLCD_VideoOut`, `FrontLCD_SetFrontLCD_VideoOut_FunctionI…`, `FrontLCD_SetQuickViewWaitFlag`, `FrontLCD_SetPowerOff` | `VoiceMemo`, `HCE_OnNewMode` |
| `80749f14` | `FrontLCD_SetQuickViewStopForDoubleSelfTimer` | 68 | Dati: `gFrontLcdFlag` | `GetSysVoiceMemo`, `FrontLCD_SetQuickViewWaitFlag` | `Capture_Shutter2` |
| `80749f58` | `FrontLCD_Draw10sSelfTimerCountOSD` | 76 | Dati: `gSelfTimerCntForOSD`, `gFrontLcdFlag` | `FrontLCD_SetFrontLCD_VideoOut` | `LED_10s_self_on` |
| `80749fa4` | `FrontLCD_Draw2sSelfTimerCountOSD` | 92 | Dati: `gSelfTimerCntForOSD`, `gSelfTimerInternalCntFor2s`, `gFrontLcdFlag` | `FrontLCD_SetFrontLCD_VideoOut` | `LED_2s_self_on` |
| `8074a000` | `FrontLCD_Draw2sSelfTimer2sOSD` | 36 | Dati: `gFrontLcdFlag` | `FrontLCD_SetFrontLCD_VideoOut` | `SelfTimer_Process` |
| `8074a024` | `FrontLCD_DrawMotionTimerCountOSD` | 60 | Dati: `gFrontLcdFlag` | `FrontLCD_SetFrontLCD_VideoOut` | `CaptureImage_MotionTimer` |
| `8074a060` | `FrontLCD_ResetSelfTimerCountOSD` | 140 | Dati: `gSelfTimerInternalCntFor2s`, `gSelfTimerCntForOSD` | `GetSysSelfTimer` | `SelfTimer_Process`, `Front_LCD_Selftimer_Cancel_Action` |
| `8074a0ec` | `FrontLCD_SetSelfTimer` | 36 | Breve; unica chiamata a `GetSysSelfTimer`. Dati: `gSelfTimer` | `GetSysSelfTimer` | `Capture_Shutter2` |
| `8074a110` | `FrontLCD_GetSelfTimer` | 16 | Dati: `gSelfTimer` | — | — |
| `8074a120` | `FrontLCD_SetSelfFD` | 292 | Dati: `sSysSet`, `gModeStatus` | `FD_SetMode`, `UI_Check_Front_LCD_ColorStyle`, `UI_Check_AutoFocus`, `UI_Check_Drive`, `SetSysFlashMode` +5 | `UI_Front_LCD_Self_FD_Handler` |

## Hce/System/Columbus/FrontLCD/FpgaSPI.c

1 funzioni, da `80748b80` a `80748b80`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80748b80` | `FpgaBmpWrite` | 980 | Testi: `i:\default_BG.b18`, `default_BG.b18`, `ult_BG.b18` +9. Dati: `gSerialFalshRegisters` | `I43_SetParam`, `I43_SetTimer`, `ConfigSet`, `ConfigSaveAll`, `PWTouchClearScreen` +23 | `Fpga_BMP_Write` |
