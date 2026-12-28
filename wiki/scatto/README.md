# Scatto e salvataggio

[Inizio](../README.md)

La sequenza di scatto: memoria, lettura del sensore, elaborazione, compressione, EXIF, maker note e scrittura del file.

**384 funzioni**, 188 KB di codice.

## Funzioni più richiamate

`CaptureGetCaps` (95), `CaptureSetCaps` (58), `I43_ConfigCapture` (34), `CProfileGetAttrib` (18), `CaptureUpdateState` (15), `ApsFreeFileProp` (14), `TiffGetDataSize` (11), `JpegClose` (10), `TiffClose` (10), `TiffGetTag` (10), `StillCaptureSetEvent` (9), `CaptureWaitForState` (9)

## Funzioni più grandi

`StillCreateFile` (9.568 byte), `ApsJpegLoad` (9.156 byte), `StillCaptureFrame` (5.544 byte), `StillCaptureImageProcess` (5.316 byte), `StillCaptureAllocEmulationBuffer` (5.284 byte), `ApsExifCreateJpeg` (4.920 byte), `ApsTiffCreate` (4.208 byte), `StillCreateThumbnails` (4.036 byte), `CaptureVirtualSendEvent` (3.980 byte), `CaptureOnImageCompress` (3.412 byte), `ApsTiffLoad` (3.040 byte), `ApsJpegDecode` (3.004 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Maker note | dedotto | 5 | `80752490`–`80753000` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/MakerNote/Read\_MakerNote.c | file certo | 1 | `80752bc0`–`80752bc0` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/StillImageCompress.c | file certo | 9 | `807be03c`–`807c32ac` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zcapture/Capture/StillImageCompress.c e Zcam/Zcapture/Services/ApsJpeg.c | dedotto | 5 | `807c4000`–`807c4394` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Services/ApsJpeg.c | file certo | 6 | `807c43a0`–`807c7868` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zcapture/Services/ApsJpeg.c e Zcam/Zcapture/Services/ApsTiff.c | dedotto | 5 | `807c7cc8`–`807c81f0` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Services/ApsTiff.c | file certo | 3 | `807c82f0`–`807c9514` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zcapture/Services/ApsTiff.c e Zcam/Zcapture/Capture/StillTimeStamp.c | dedotto | 6 | `807ca0f4`–`807cae48` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/StillTimeStamp.c | file certo | 8 | `807cb1c4`–`807cc84c` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zcapture/Capture/StillTimeStamp.c e Zcam/Zcapture/Commands/AppCapture.c | dedotto | 3 | `807ccae8`–`807ccb54` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Commands/AppCapture.c | file certo | 8 | `807ccb68`–`807cd43c` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zcapture/Commands/AppCapture.c e Zcam/Zcapture/Capture/StillCaptureUtils.c | dedotto | 14 | `807cd4d4`–`807cd768` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/StillCaptureUtils.c | file certo | 11 | `807cd8d0`–`807ce238` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zcapture/Capture/StillCaptureUtils.c e Zcam/Zcapture/Capture/CaptureProfile.c | dedotto | 6 | `807ce2e0`–`807ce5d8` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/CaptureProfile.c | file certo | 1 | `807ce634`–`807ce634` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zcapture/Capture/CaptureProfile.c e Zcam/Zcapture/Capture/StillEmulation.c | dedotto | 25 | `807ce67c`–`807cf1f4` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/StillEmulation.c | file certo | 27 | `807cf278`–`807d46ac` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zcapture/Capture/StillEmulation.c e Zcam/Zcapture/Capture/CaptureVirtual.c | dedotto | 3 | `807d4f80`–`807d5a0c` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/CaptureVirtual.c | file certo | 9 | `807d5b7c`–`807d7688` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zcapture/Capture/CaptureVirtual.c e Zcam/Zcapture/Commands/AppExif.c | dedotto | 7 | `807d7778`–`807d7960` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Commands/AppExif.c | file certo | 4 | `807d79a8`–`807d7ae4` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/AudioAnnotation.c | file certo | 8 | `807d7dc4`–`807d84e4` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zcapture/Capture/AudioAnnotation.c e Zcam/Zcapture/Capture/StillCaptureAlloc.c | dedotto | 3 | `807d88a4`–`807d8aa8` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/StillCaptureAlloc.c | file certo | 12 | `807d8b7c`–`807dad08` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Services/ApsExif.c | file certo | 10 | `807dae30`–`807ddb78` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/StillCaptureConfig.c | file certo | 8 | `807ddc24`–`807de03c` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zcapture/Capture/StillCaptureConfig.c e Zcam/Zcapture/Capture/StillCapture.c | dedotto | 22 | `807de5c8`–`807dfce0` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/StillCapture.c | file certo | 6 | `807dfd2c`–`807e1908` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zcapture/Capture/StillCapture.c e Zcam/Zcapture/Capture/StillDraft.c | dedotto | 2 | `807e1d34`–`807e1f7c` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/StillDraft.c | file certo | 1 | `807e1ffc`–`807e1ffc` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zcapture/Capture/StillDraft.c e Zcam/Zcapture/Store/StillStore.c | dedotto | 1 | `807e24bc`–`807e24bc` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Store/StillStore.c | file certo | 4 | `807e250c`–`807e28f4` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zcapture/Store/StillStore.c e Zcam/Zcapture/Services/ApsSave.c | dedotto | 2 | `807e2cb0`–`807e2d58` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Services/ApsSave.c | file certo | 25 | `807e2d78`–`807e3f24` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zcapture/Services/ApsSave.c e Zcam/Zcapture/Capture/StillCapId.c | dedotto | 13 | `807e3f98`–`807e4168` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/StillCapId.c | file certo | 3 | `807e4188`–`807e4c74` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zcapture/Capture/StillCapId.c e Zcam/Zcapture/Capture/StillImageProcess.c | dedotto | 2 | `807e5280`–`807e58b8` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/StillImageProcess.c | file certo | 3 | `807e58d8`–`807e7170` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zcapture/Capture/StillImageProcess.c e Zcam/Zcapture/Capture/CaptureDphc.c | dedotto | 4 | `807e7c04`–`807e7d0c` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/CaptureDphc.c | file certo | 8 | `807e7d58`–`807e8ab4` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zcapture/Capture/CaptureDphc.c e Zcam/Zcapture/Capture/MovieEmulation.c | dedotto | 2 | `807e8b58`–`807e8b64` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/MovieEmulation.c | file certo | 5 | `807e8b74`–`807e8f6c` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zcapture/Capture/MovieEmulation.c e Zcam/Zagents/Agents/Ptp/Standard/PtpStandard.c | dedotto | 7 | `807e904c`–`807e9830` | [funzioni-01](funzioni-01.md) |
| Os/Jpeg/Write.c | file certo | 3 | `808b353c`–`808b36ec` | [funzioni-01](funzioni-01.md) |
| Tra Os/Jpeg/Write.c e Os/Jpeg/Open.c | dedotto | 5 | `808b37d8`–`808b38b4` | [funzioni-01](funzioni-01.md) |
| Os/Jpeg/Open.c | file certo | 3 | `808b38c0`–`808b3988` | [funzioni-01](funzioni-01.md) |
| Tra Os/Jpeg/Open.c e Os/Jpeg/Read.c | dedotto | 1 | `808b39f0`–`808b39f0` | [funzioni-01](funzioni-01.md) |
| Os/Jpeg/Read.c | file certo | 1 | `808b3ac0`–`808b3ac0` | [funzioni-01](funzioni-01.md) |
| Tra Os/Jpeg/Read.c e Os/Riff/Chunk.c | dedotto | 9 | `808b3da8`–`808b4310` | [funzioni-01](funzioni-01.md) |
| File TIFF | dedotto | 16 | `808b52bc`–`808b5d94` | [funzioni-01](funzioni-01.md) |
| Os/Tiff/Direct.c | file certo | 9 | `808b5e0c`–`808b65c8` | [funzioni-01](funzioni-01.md) |
| Tra Os/Tiff/Direct.c e Os/Tiff/Database.c | dedotto | 5 | `808b67c0`–`808b69d8` | [funzioni-01](funzioni-01.md) |
| Os/Tiff/Database.c | file certo | 5 | `808b69e0`–`808b6e04` | [funzioni-01](funzioni-01.md) |
| Tra Os/Tiff/Database.c e Zcam/Zagents/Api/ApiDpof.c | dedotto | 10 | `808b6f5c`–`808b72f0` | [funzioni-01](funzioni-01.md) |
