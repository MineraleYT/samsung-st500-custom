# Capture and saving

[Home](../README.md)

The capture sequence: memory, sensor readout, processing, compression, EXIF, maker note and file writing.

**384 functions**, 188 KB of code.

## Most called functions

`CaptureGetCaps` (95), `CaptureSetCaps` (58), `I43_ConfigCapture` (34), `CProfileGetAttrib` (18), `CaptureUpdateState` (15), `ApsFreeFileProp` (14), `TiffGetDataSize` (11), `JpegClose` (10), `TiffClose` (10), `TiffGetTag` (10), `StillCaptureSetEvent` (9), `CaptureWaitForState` (9)

## Largest functions

`StillCreateFile` (9,568 bytes), `ApsJpegLoad` (9,156 bytes), `StillCaptureFrame` (5,544 bytes), `StillCaptureImageProcess` (5,316 bytes), `StillCaptureAllocEmulationBuffer` (5,284 bytes), `ApsExifCreateJpeg` (4,920 bytes), `ApsTiffCreate` (4,208 bytes), `StillCreateThumbnails` (4,036 bytes), `CaptureVirtualSendEvent` (3,980 bytes), `CaptureOnImageCompress` (3,412 bytes), `ApsTiffLoad` (3,040 bytes), `ApsJpegDecode` (3,004 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| Maker note | deduced | 5 | `80752490`–`80753000` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/MakerNote/Read\_MakerNote.c | certain | 1 | `80752bc0`–`80752bc0` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/StillImageCompress.c | certain | 9 | `807be03c`–`807c32ac` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zcapture/Capture/StillImageCompress.c and Zcam/Zcapture/Services/ApsJpeg.c | deduced | 5 | `807c4000`–`807c4394` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Services/ApsJpeg.c | certain | 6 | `807c43a0`–`807c7868` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zcapture/Services/ApsJpeg.c and Zcam/Zcapture/Services/ApsTiff.c | deduced | 5 | `807c7cc8`–`807c81f0` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Services/ApsTiff.c | certain | 3 | `807c82f0`–`807c9514` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zcapture/Services/ApsTiff.c and Zcam/Zcapture/Capture/StillTimeStamp.c | deduced | 6 | `807ca0f4`–`807cae48` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/StillTimeStamp.c | certain | 8 | `807cb1c4`–`807cc84c` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zcapture/Capture/StillTimeStamp.c and Zcam/Zcapture/Commands/AppCapture.c | deduced | 3 | `807ccae8`–`807ccb54` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Commands/AppCapture.c | certain | 8 | `807ccb68`–`807cd43c` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zcapture/Commands/AppCapture.c and Zcam/Zcapture/Capture/StillCaptureUtils.c | deduced | 14 | `807cd4d4`–`807cd768` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/StillCaptureUtils.c | certain | 11 | `807cd8d0`–`807ce238` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zcapture/Capture/StillCaptureUtils.c and Zcam/Zcapture/Capture/CaptureProfile.c | deduced | 6 | `807ce2e0`–`807ce5d8` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/CaptureProfile.c | certain | 1 | `807ce634`–`807ce634` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zcapture/Capture/CaptureProfile.c and Zcam/Zcapture/Capture/StillEmulation.c | deduced | 25 | `807ce67c`–`807cf1f4` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/StillEmulation.c | certain | 27 | `807cf278`–`807d46ac` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zcapture/Capture/StillEmulation.c and Zcam/Zcapture/Capture/CaptureVirtual.c | deduced | 3 | `807d4f80`–`807d5a0c` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/CaptureVirtual.c | certain | 9 | `807d5b7c`–`807d7688` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zcapture/Capture/CaptureVirtual.c and Zcam/Zcapture/Commands/AppExif.c | deduced | 7 | `807d7778`–`807d7960` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Commands/AppExif.c | certain | 4 | `807d79a8`–`807d7ae4` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/AudioAnnotation.c | certain | 8 | `807d7dc4`–`807d84e4` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zcapture/Capture/AudioAnnotation.c and Zcam/Zcapture/Capture/StillCaptureAlloc.c | deduced | 3 | `807d88a4`–`807d8aa8` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/StillCaptureAlloc.c | certain | 12 | `807d8b7c`–`807dad08` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Services/ApsExif.c | certain | 10 | `807dae30`–`807ddb78` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/StillCaptureConfig.c | certain | 8 | `807ddc24`–`807de03c` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zcapture/Capture/StillCaptureConfig.c and Zcam/Zcapture/Capture/StillCapture.c | deduced | 22 | `807de5c8`–`807dfce0` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/StillCapture.c | certain | 6 | `807dfd2c`–`807e1908` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zcapture/Capture/StillCapture.c and Zcam/Zcapture/Capture/StillDraft.c | deduced | 2 | `807e1d34`–`807e1f7c` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/StillDraft.c | certain | 1 | `807e1ffc`–`807e1ffc` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zcapture/Capture/StillDraft.c and Zcam/Zcapture/Store/StillStore.c | deduced | 1 | `807e24bc`–`807e24bc` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Store/StillStore.c | certain | 4 | `807e250c`–`807e28f4` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zcapture/Store/StillStore.c and Zcam/Zcapture/Services/ApsSave.c | deduced | 2 | `807e2cb0`–`807e2d58` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Services/ApsSave.c | certain | 25 | `807e2d78`–`807e3f24` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zcapture/Services/ApsSave.c and Zcam/Zcapture/Capture/StillCapId.c | deduced | 13 | `807e3f98`–`807e4168` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/StillCapId.c | certain | 3 | `807e4188`–`807e4c74` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zcapture/Capture/StillCapId.c and Zcam/Zcapture/Capture/StillImageProcess.c | deduced | 2 | `807e5280`–`807e58b8` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/StillImageProcess.c | certain | 3 | `807e58d8`–`807e7170` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zcapture/Capture/StillImageProcess.c and Zcam/Zcapture/Capture/CaptureDphc.c | deduced | 4 | `807e7c04`–`807e7d0c` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/CaptureDphc.c | certain | 8 | `807e7d58`–`807e8ab4` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zcapture/Capture/CaptureDphc.c and Zcam/Zcapture/Capture/MovieEmulation.c | deduced | 2 | `807e8b58`–`807e8b64` | [funzioni-01](funzioni-01.md) |
| Zcam/Zcapture/Capture/MovieEmulation.c | certain | 5 | `807e8b74`–`807e8f6c` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zcapture/Capture/MovieEmulation.c and Zcam/Zagents/Agents/Ptp/Standard/PtpStandard.c | deduced | 7 | `807e904c`–`807e9830` | [funzioni-01](funzioni-01.md) |
| Os/Jpeg/Write.c | certain | 3 | `808b353c`–`808b36ec` | [funzioni-01](funzioni-01.md) |
| Between Os/Jpeg/Write.c and Os/Jpeg/Open.c | deduced | 5 | `808b37d8`–`808b38b4` | [funzioni-01](funzioni-01.md) |
| Os/Jpeg/Open.c | certain | 3 | `808b38c0`–`808b3988` | [funzioni-01](funzioni-01.md) |
| Between Os/Jpeg/Open.c and Os/Jpeg/Read.c | deduced | 1 | `808b39f0`–`808b39f0` | [funzioni-01](funzioni-01.md) |
| Os/Jpeg/Read.c | certain | 1 | `808b3ac0`–`808b3ac0` | [funzioni-01](funzioni-01.md) |
| Between Os/Jpeg/Read.c and Os/Riff/Chunk.c | deduced | 9 | `808b3da8`–`808b4310` | [funzioni-01](funzioni-01.md) |
| TIFF files | deduced | 16 | `808b52bc`–`808b5d94` | [funzioni-01](funzioni-01.md) |
| Os/Tiff/Direct.c | certain | 9 | `808b5e0c`–`808b65c8` | [funzioni-01](funzioni-01.md) |
| Between Os/Tiff/Direct.c and Os/Tiff/Database.c | deduced | 5 | `808b67c0`–`808b69d8` | [funzioni-01](funzioni-01.md) |
| Os/Tiff/Database.c | certain | 5 | `808b69e0`–`808b6e04` | [funzioni-01](funzioni-01.md) |
| Between Os/Tiff/Database.c and Zcam/Zagents/Api/ApiDpof.c | deduced | 10 | `808b6f5c`–`808b72f0` | [funzioni-01](funzioni-01.md) |
