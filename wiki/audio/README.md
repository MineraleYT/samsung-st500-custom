# Audio

[Home](../README.md)

Playback, recording, system sounds, AAC.

**621 functions**, 215 KB of code.

## Most called functions

`fixmuldiv2_DD` (65), `ReadBits` (39), `AudioComm_SoundOn` (36), `AudioComm_SoundOff` (27), `AudioQuery` (26), `PlaySound_WaitComplete` (22), `AudioComm_DirectPlayWav` (21), `AudioSetBuffer` (20), `GetValidBits` (18), `AudioComm_CtrlMicPower` (14), `AudioComm_CtrlMicMute` (14), `AudioClose` (14)

## Largest functions

`calculateSbrEnvelope` (9,524 bytes), `psyMain` (7,828 bytes), `AdjustThresholds` (6,088 bytes), `InitPsyConfiguration` (5,260 bytes), `AacEncOpen` (5,128 bytes), `lppTransposer` (3,440 bytes), `dct_II` (2,732 bytes), `dynBitCount` (2,592 bytes), `dct_III` (2,580 bytes), `codeValues` (2,576 bytes), `AudioDataProcessing` (2,148 bytes), `LongShortLapIllegalShort` (2,124 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| System audio and sounds | deduced | 72 | `8071c00c`–`808afcf4` | [funzioni-01](funzioni-01.md) |
| ASC codec | deduced | 15 | `807b42b4`–`807b48d8` | [funzioni-01](funzioni-01.md) |
| Os/Audio/Codec/Asc/Asc.c | certain | 1 | `807b47a0`–`807b47a0` | [funzioni-01](funzioni-01.md) |
| Os/Audio/Open.c | certain | 16 | `807b4a18`–`807b59ac` | [funzioni-01](funzioni-01.md) |
| Between Os/Audio/Open.c and Os/Audio/Query.c | deduced | 3 | `807b5c74`–`807b5d5c` | [funzioni-01](funzioni-01.md) |
| Os/Audio/Query.c | certain | 2 | `807b5ea4`–`807b60a0` | [funzioni-01](funzioni-01.md) |
| Between Os/Audio/Query.c and Os/Audio/DataProcessing.c | deduced | 21 | `807b64b0`–`807b729c` | [funzioni-01](funzioni-01.md) |
| Os/Audio/DataProcessing.c | certain | 1 | `807b72bc`–`807b72bc` | [funzioni-01](funzioni-01.md) |
| Between Os/Audio/DataProcessing.c and Os/Audio/Compress/Mulaw/Mulaw.c | deduced | 15 | `807b7b20`–`807b82cc` | [funzioni-01](funzioni-01.md) |
| Os/Audio/Compress/Mulaw/Mulaw.c | certain | 1 | `807b82d8`–`807b82d8` | [funzioni-01](funzioni-01.md) |
| Between Os/Audio/Compress/Mulaw/Mulaw.c and Os/Audio/Buffer.c | deduced | 12 | `807b8384`–`807b8b38` | [funzioni-01](funzioni-01.md) |
| Os/Audio/Buffer.c | certain | 8 | `807b8df4`–`807b9218` | [funzioni-01](funzioni-01.md) |
| Between Os/Audio/Buffer.c and Os/Audio/Volume.c | deduced | 13 | `807b938c`–`807b97f0` | [funzioni-01](funzioni-01.md) |
| Os/Audio/Volume.c | certain | 1 | `807b9804`–`807b9804` | [funzioni-01](funzioni-01.md) |
| Between Os/Audio/Volume.c and Os/Audio/SampleRateFilter.c | deduced | 8 | `807b9980`–`807ba1f4` | [funzioni-01](funzioni-01.md) |
| Os/Audio/SampleRateFilter.c | certain | 3 | `807ba458`–`807ba6f0` | [funzioni-01](funzioni-01.md) |
| Between Os/Audio/SampleRateFilter.c and Os/Audio/Play.c | deduced | 18 | `807ba778`–`807bad54` | [funzioni-01](funzioni-01.md) |
| Os/Audio/Play.c | certain | 16 | `807bae80`–`807bcdbc` | [funzioni-01](funzioni-01.md) |
| Between Os/Audio/Play.c and Os/Audio/Record.c | deduced | 10 | `807bcf54`–`807bdafc` | [funzioni-01](funzioni-01.md) |
| Os/Audio/Record.c | certain | 1 | `807bdc0c`–`807bdc0c` | [funzioni-01](funzioni-01.md) |
| Between Os/Audio/Record.c and Zcam/Zcapture/Capture/StillImageCompress.c | deduced | 2 | `807bdd34`–`807bdd68` | [funzioni-01](funzioni-01.md) |
| AAC and SBR | deduced | 353 | `808b9d70`–`808e2ec0` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Common/CDK\_tools/CDK\_bitstream.c | certain | 1 | `808b9e58`–`808b9e58` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Common/CDK\_tools/CDK\_bitbuffer.c | certain | 1 | `808ba5a0`–`808ba5a0` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Encoder/fastaacenc/aacenc.c | certain | 4 | `808bac50`–`808bc4c8` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Encoder/fastaacenc/trans\_headers.c | certain | 1 | `808bd038`–`808bd038` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Encoder/fastaacenc/psy\_main.c | certain | 2 | `808bd7d0`–`808bd938` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Encoder/fastaacenc/channel\_map.c | certain | 1 | `808c070c`–`808c070c` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Encoder/fastaacenc/aacEnc\_ram.c | certain | 9 | `808c0b50`–`808c0cf0` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Encoder/fastaacenc/qc\_main.c | certain | 3 | `808c0d6c`–`808c0e80` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Encoder/fastaacenc/adj\_thr.c | certain | 1 | `808c1e0c`–`808c1e0c` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Encoder/fastaacenc/bitenc.c | certain | 1 | `808c3890`–`808c3890` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Encoder/fastaacenc/dyn\_bits.c | certain | 1 | `808cb6e4`–`808cb6e4` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Encoder/fastaacenc/bit\_cnt.c | certain | 1 | `808cc660`–`808cc660` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Decoder/Sbr/sbrdecoder.c | certain | 3 | `808cdfd4`–`808cea58` | [funzioni-02](funzioni-02.md) |
