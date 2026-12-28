# Schermi e disegno

[Inizio](../README.md)

Uscita video, LCD, HDMI (CEC), disegno di base (GDI) e schermo frontale comandato da FPGA.

**539 funzioni**, 199 KB di codice.

## Funzioni più richiamate

`DisplayGetCaps` (62), `LayerGetHandle` (53), `LayerShow` (25), `DisplayResourceLock` (25), `DisplayResourceUnlock` (24), `GdiMapAllPoints` (22), `GdiSelectFont` (22), `LayerSetFrameBuffer` (20), `GdiSelectBitmap` (19), `GdiCreateDisplayContextEx` (18), `LayerWaitEvent` (17), `LayerMove` (16)

## Funzioni più grandi

`doTheExcel` (78.728 byte), `VOPU_Submit` (3.592 byte), `VOPU_WriteOppRegs` (3.224 byte), `GdiLoadPngEx` (2.908 byte), `VOPU_WriteOmuRegs` (2.584 byte), `ConvertDBTextEncodeFormat` (2.548 byte), `FnVopuNonRtLine` (2.056 byte), `FnVopuLine` (1.948 byte), `CecReceiveOnGpioInterrupt` (1.908 byte), `Bitmap_Convert24bitRGBTo18Data` (1.664 byte), `CecSendOnTimer` (1.564 byte), `GdiDrawPoly` (1.448 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Os/Display/VopuDisplay.c | file certo | 42 | `80096bb8`–`8009970c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Display/VopuDisplay.c e Os/Display/Driver/Hd/CecSm.c | dedotto | 8 | `800997a4`–`8009a0a8` | [funzioni-01](funzioni-01.md) |
| Os/Display/Driver/Hd/CecSm.c | file certo | 5 | `8009a0c0`–`8009a7c4` | [funzioni-01](funzioni-01.md) |
| Tra Os/Display/Driver/Hd/CecSm.c e Os/Display/Driver/Hd/Cec.c | dedotto | 81 | `8009a954`–`8009f99c` | [funzioni-01](funzioni-01.md) |
| Os/Display/Driver/Hd/Cec.c | file certo | 2 | `8009fde4`–`800a0180` | [funzioni-01](funzioni-01.md) |
| Tra Os/Display/Driver/Hd/Cec.c e Os/Display/Driver/Hd/CecDbg.c | dedotto | 2 | `800a0384`–`800a0398` | [funzioni-01](funzioni-01.md) |
| Os/Display/Driver/Hd/CecDbg.c | file certo | 7 | `800a03b8`–`800a0674` | [funzioni-01](funzioni-01.md) |
| Tra Os/Display/Driver/Hd/CecDbg.c e Os/Display/Driver/Driver.c | dedotto | 39 | `800a06f4`–`800a1e24` | [funzioni-01](funzioni-01.md) |
| Os/Display/Driver/Driver.c | file certo | 1 | `800a1e44`–`800a1e44` | [funzioni-01](funzioni-01.md) |
| Tra Os/Display/Driver/Driver.c e Os/Display/Display.c | dedotto | 5 | `800a1ec4`–`800a1f20` | [funzioni-01](funzioni-01.md) |
| Os/Display/Display.c | file certo | 22 | `800a21c0`–`800a2be4` | [funzioni-01](funzioni-01.md) |
| Tra Os/Display/Display.c e Os/Display/Buffer.c | dedotto | 21 | `800a2f00`–`800a3a0c` | [funzioni-01](funzioni-01.md) |
| Os/Display/Buffer.c | file certo | 5 | `800a3a44`–`800a3e14` | [funzioni-01](funzioni-01.md) |
| Tra Os/Display/Buffer.c e Ip/Vopu/Vopu.c | dedotto | 8 | `800a3ed0`–`800a424c` | [funzioni-01](funzioni-01.md) |
| Ip/Vopu/Vopu.c | file certo | 28 | `800a5aa0`–`800a96d0` | [funzioni-01](funzioni-01.md) |
| Tra Ip/Vopu/Vopu.c e Ip/Vopu/AutoExcel.c | dedotto | 19 | `800a9800`–`800a9b78` | [funzioni-01](funzioni-01.md) |
| Ip/Vopu/AutoExcel.c | file certo | 1 | `800a9b94`–`800a9b94` | [funzioni-01](funzioni-01.md) |
| Tra Ip/Vopu/AutoExcel.c e Ip/Vopu/VOPUExcelFixPt.c | dedotto | 3 | `800a9c48`–`800a9dac` | [funzioni-01](funzioni-01.md) |
| Ip/Vopu/VOPUExcelFixPt.c | file certo | 1 | `800a9e3c`–`800a9e3c` | [funzioni-01](funzioni-01.md) |
| Tra Ip/Vopu/VOPUExcelFixPt.c e Os/Fs/Fx/fx\_fwb.c | dedotto | 1 | `800a9e98`–`800a9e98` | [funzioni-01](funzioni-01.md) |
| GDI: primitive grafiche | dedotto | 12 | `800da888`–`800db75c` | [funzioni-01](funzioni-01.md) |
| Os/Gdi/FileFormat/Zbm.c | file certo | 4 | `800db84c`–`800dbfe8` | [funzioni-01](funzioni-01.md) |
| Tra Os/Gdi/FileFormat/Zbm.c e Os/Gdi/Gdi.c | dedotto | 43 | `800dc354`–`800df1e0` | [funzioni-01](funzioni-01.md) |
| Os/Gdi/Gdi.c | file certo | 3 | `800df234`–`800df918` | [funzioni-01](funzioni-01.md) |
| Tra Os/Gdi/Gdi.c e Os/Gdi/FileFormat/Zst.c | dedotto | 4 | `800dfec0`–`800e037c` | [funzioni-01](funzioni-01.md) |
| Os/Gdi/FileFormat/Zst.c | file certo | 2 | `800e03b4`–`800e043c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Gdi/FileFormat/Zst.c e Os/Gdi/Display.c | dedotto | 2 | `800e076c`–`800e0774` | [funzioni-01](funzioni-01.md) |
| Os/Gdi/Display.c | file certo | 6 | `800e077c`–`800e096c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Gdi/Display.c e Os/Gdi/Font/Font.c | dedotto | 36 | `800e0998`–`800e1f6c` | [funzioni-02](funzioni-02.md) |
| Os/Gdi/Font/Font.c | file certo | 2 | `800e235c`–`800e2604` | [funzioni-02](funzioni-02.md) |
| Tra Os/Gdi/Font/Font.c e Os/Gdi/Bitmap.c | dedotto | 1 | `800e2640`–`800e2640` | [funzioni-02](funzioni-02.md) |
| Os/Gdi/Bitmap.c | file certo | 4 | `800e270c`–`800e2a34` | [funzioni-02](funzioni-02.md) |
| Tra Os/Gdi/Bitmap.c e Os/Gdi/FileFormat/Png.c | dedotto | 24 | `800e2a94`–`800e2f28` | [funzioni-02](funzioni-02.md) |
| Os/Gdi/FileFormat/Png.c | file certo | 3 | `800e2f34`–`800e2f78` | [funzioni-02](funzioni-02.md) |
| Tra Os/Gdi/FileFormat/Png.c e Ip/ImgProcess.c | dedotto | 33 | `800e3ad4`–`800e61e8` | [funzioni-02](funzioni-02.md) |
| LCD frontale (FPGA) | dedotto | 58 | `80748484`–`8074a120` | [funzioni-02](funzioni-02.md) |
| Hce/System/Columbus/FrontLCD/FpgaSPI.c | file certo | 1 | `80748b80`–`80748b80` | [funzioni-02](funzioni-02.md) |
