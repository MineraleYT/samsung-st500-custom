# Displays and drawing

[Home](../README.md)

Video output, LCD, HDMI (CEC), basic drawing (GDI) and the front screen driven by an FPGA.

**539 functions**, 199 KB of code.

## Most called functions

`DisplayGetCaps` (62), `LayerGetHandle` (53), `LayerShow` (25), `DisplayResourceLock` (25), `DisplayResourceUnlock` (24), `GdiMapAllPoints` (22), `GdiSelectFont` (22), `LayerSetFrameBuffer` (20), `GdiSelectBitmap` (19), `GdiCreateDisplayContextEx` (18), `LayerWaitEvent` (17), `LayerMove` (16)

## Largest functions

`doTheExcel` (78,728 bytes), `VOPU_Submit` (3,592 bytes), `VOPU_WriteOppRegs` (3,224 bytes), `GdiLoadPngEx` (2,908 bytes), `VOPU_WriteOmuRegs` (2,584 bytes), `ConvertDBTextEncodeFormat` (2,548 bytes), `FnVopuNonRtLine` (2,056 bytes), `FnVopuLine` (1,948 bytes), `CecReceiveOnGpioInterrupt` (1,908 bytes), `Bitmap_Convert24bitRGBTo18Data` (1,664 bytes), `CecSendOnTimer` (1,564 bytes), `GdiDrawPoly` (1,448 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| Os/Display/VopuDisplay.c | certain | 42 | `80096bb8`–`8009970c` | [funzioni-01](funzioni-01.md) |
| Between Os/Display/VopuDisplay.c and Os/Display/Driver/Hd/CecSm.c | deduced | 8 | `800997a4`–`8009a0a8` | [funzioni-01](funzioni-01.md) |
| Os/Display/Driver/Hd/CecSm.c | certain | 5 | `8009a0c0`–`8009a7c4` | [funzioni-01](funzioni-01.md) |
| Between Os/Display/Driver/Hd/CecSm.c and Os/Display/Driver/Hd/Cec.c | deduced | 81 | `8009a954`–`8009f99c` | [funzioni-01](funzioni-01.md) |
| Os/Display/Driver/Hd/Cec.c | certain | 2 | `8009fde4`–`800a0180` | [funzioni-01](funzioni-01.md) |
| Between Os/Display/Driver/Hd/Cec.c and Os/Display/Driver/Hd/CecDbg.c | deduced | 2 | `800a0384`–`800a0398` | [funzioni-01](funzioni-01.md) |
| Os/Display/Driver/Hd/CecDbg.c | certain | 7 | `800a03b8`–`800a0674` | [funzioni-01](funzioni-01.md) |
| Between Os/Display/Driver/Hd/CecDbg.c and Os/Display/Driver/Driver.c | deduced | 39 | `800a06f4`–`800a1e24` | [funzioni-01](funzioni-01.md) |
| Os/Display/Driver/Driver.c | certain | 1 | `800a1e44`–`800a1e44` | [funzioni-01](funzioni-01.md) |
| Between Os/Display/Driver/Driver.c and Os/Display/Display.c | deduced | 5 | `800a1ec4`–`800a1f20` | [funzioni-01](funzioni-01.md) |
| Os/Display/Display.c | certain | 22 | `800a21c0`–`800a2be4` | [funzioni-01](funzioni-01.md) |
| Between Os/Display/Display.c and Os/Display/Buffer.c | deduced | 21 | `800a2f00`–`800a3a0c` | [funzioni-01](funzioni-01.md) |
| Os/Display/Buffer.c | certain | 5 | `800a3a44`–`800a3e14` | [funzioni-01](funzioni-01.md) |
| Between Os/Display/Buffer.c and Ip/Vopu/Vopu.c | deduced | 8 | `800a3ed0`–`800a424c` | [funzioni-01](funzioni-01.md) |
| Ip/Vopu/Vopu.c | certain | 28 | `800a5aa0`–`800a96d0` | [funzioni-01](funzioni-01.md) |
| Between Ip/Vopu/Vopu.c and Ip/Vopu/AutoExcel.c | deduced | 19 | `800a9800`–`800a9b78` | [funzioni-01](funzioni-01.md) |
| Ip/Vopu/AutoExcel.c | certain | 1 | `800a9b94`–`800a9b94` | [funzioni-01](funzioni-01.md) |
| Between Ip/Vopu/AutoExcel.c and Ip/Vopu/VOPUExcelFixPt.c | deduced | 3 | `800a9c48`–`800a9dac` | [funzioni-01](funzioni-01.md) |
| Ip/Vopu/VOPUExcelFixPt.c | certain | 1 | `800a9e3c`–`800a9e3c` | [funzioni-01](funzioni-01.md) |
| Between Ip/Vopu/VOPUExcelFixPt.c and Os/Fs/Fx/fx\_fwb.c | deduced | 1 | `800a9e98`–`800a9e98` | [funzioni-01](funzioni-01.md) |
| GDI: graphics primitives | deduced | 12 | `800da888`–`800db75c` | [funzioni-01](funzioni-01.md) |
| Os/Gdi/FileFormat/Zbm.c | certain | 4 | `800db84c`–`800dbfe8` | [funzioni-01](funzioni-01.md) |
| Between Os/Gdi/FileFormat/Zbm.c and Os/Gdi/Gdi.c | deduced | 43 | `800dc354`–`800df1e0` | [funzioni-01](funzioni-01.md) |
| Os/Gdi/Gdi.c | certain | 3 | `800df234`–`800df918` | [funzioni-01](funzioni-01.md) |
| Between Os/Gdi/Gdi.c and Os/Gdi/FileFormat/Zst.c | deduced | 4 | `800dfec0`–`800e037c` | [funzioni-01](funzioni-01.md) |
| Os/Gdi/FileFormat/Zst.c | certain | 2 | `800e03b4`–`800e043c` | [funzioni-01](funzioni-01.md) |
| Between Os/Gdi/FileFormat/Zst.c and Os/Gdi/Display.c | deduced | 2 | `800e076c`–`800e0774` | [funzioni-01](funzioni-01.md) |
| Os/Gdi/Display.c | certain | 6 | `800e077c`–`800e096c` | [funzioni-01](funzioni-01.md) |
| Between Os/Gdi/Display.c and Os/Gdi/Font/Font.c | deduced | 36 | `800e0998`–`800e1f6c` | [funzioni-02](funzioni-02.md) |
| Os/Gdi/Font/Font.c | certain | 2 | `800e235c`–`800e2604` | [funzioni-02](funzioni-02.md) |
| Between Os/Gdi/Font/Font.c and Os/Gdi/Bitmap.c | deduced | 1 | `800e2640`–`800e2640` | [funzioni-02](funzioni-02.md) |
| Os/Gdi/Bitmap.c | certain | 4 | `800e270c`–`800e2a34` | [funzioni-02](funzioni-02.md) |
| Between Os/Gdi/Bitmap.c and Os/Gdi/FileFormat/Png.c | deduced | 24 | `800e2a94`–`800e2f28` | [funzioni-02](funzioni-02.md) |
| Os/Gdi/FileFormat/Png.c | certain | 3 | `800e2f34`–`800e2f78` | [funzioni-02](funzioni-02.md) |
| Between Os/Gdi/FileFormat/Png.c and Ip/ImgProcess.c | deduced | 33 | `800e3ad4`–`800e61e8` | [funzioni-02](funzioni-02.md) |
| Front LCD (FPGA) | deduced | 58 | `80748484`–`8074a120` | [funzioni-02](funzioni-02.md) |
| Hce/System/Columbus/FrontLCD/FpgaSPI.c | certain | 1 | `80748b80`–`80748b80` | [funzioni-02](funzioni-02.md) |
