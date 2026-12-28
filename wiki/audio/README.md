# Audio

[Inizio](../README.md)

Riproduzione, registrazione, suoni di sistema, AAC.

**621 funzioni**, 215 KB di codice.

## Funzioni più richiamate

`fixmuldiv2_DD` (65), `ReadBits` (39), `AudioComm_SoundOn` (36), `AudioComm_SoundOff` (27), `AudioQuery` (26), `PlaySound_WaitComplete` (22), `AudioComm_DirectPlayWav` (21), `AudioSetBuffer` (20), `GetValidBits` (18), `AudioComm_CtrlMicPower` (14), `AudioComm_CtrlMicMute` (14), `AudioClose` (14)

## Funzioni più grandi

`calculateSbrEnvelope` (9.524 byte), `psyMain` (7.828 byte), `AdjustThresholds` (6.088 byte), `InitPsyConfiguration` (5.260 byte), `AacEncOpen` (5.128 byte), `lppTransposer` (3.440 byte), `dct_II` (2.732 byte), `dynBitCount` (2.592 byte), `dct_III` (2.580 byte), `codeValues` (2.576 byte), `AudioDataProcessing` (2.148 byte), `LongShortLapIllegalShort` (2.124 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Audio di sistema e suoni | dedotto | 72 | `8071c00c`–`808afcf4` | [funzioni-01](funzioni-01.md) |
| Codec ASC | dedotto | 15 | `807b42b4`–`807b48d8` | [funzioni-01](funzioni-01.md) |
| Os/Audio/Codec/Asc/Asc.c | file certo | 1 | `807b47a0`–`807b47a0` | [funzioni-01](funzioni-01.md) |
| Os/Audio/Open.c | file certo | 16 | `807b4a18`–`807b59ac` | [funzioni-01](funzioni-01.md) |
| Tra Os/Audio/Open.c e Os/Audio/Query.c | dedotto | 3 | `807b5c74`–`807b5d5c` | [funzioni-01](funzioni-01.md) |
| Os/Audio/Query.c | file certo | 2 | `807b5ea4`–`807b60a0` | [funzioni-01](funzioni-01.md) |
| Tra Os/Audio/Query.c e Os/Audio/DataProcessing.c | dedotto | 21 | `807b64b0`–`807b729c` | [funzioni-01](funzioni-01.md) |
| Os/Audio/DataProcessing.c | file certo | 1 | `807b72bc`–`807b72bc` | [funzioni-01](funzioni-01.md) |
| Tra Os/Audio/DataProcessing.c e Os/Audio/Compress/Mulaw/Mulaw.c | dedotto | 15 | `807b7b20`–`807b82cc` | [funzioni-01](funzioni-01.md) |
| Os/Audio/Compress/Mulaw/Mulaw.c | file certo | 1 | `807b82d8`–`807b82d8` | [funzioni-01](funzioni-01.md) |
| Tra Os/Audio/Compress/Mulaw/Mulaw.c e Os/Audio/Buffer.c | dedotto | 12 | `807b8384`–`807b8b38` | [funzioni-01](funzioni-01.md) |
| Os/Audio/Buffer.c | file certo | 8 | `807b8df4`–`807b9218` | [funzioni-01](funzioni-01.md) |
| Tra Os/Audio/Buffer.c e Os/Audio/Volume.c | dedotto | 13 | `807b938c`–`807b97f0` | [funzioni-01](funzioni-01.md) |
| Os/Audio/Volume.c | file certo | 1 | `807b9804`–`807b9804` | [funzioni-01](funzioni-01.md) |
| Tra Os/Audio/Volume.c e Os/Audio/SampleRateFilter.c | dedotto | 8 | `807b9980`–`807ba1f4` | [funzioni-01](funzioni-01.md) |
| Os/Audio/SampleRateFilter.c | file certo | 3 | `807ba458`–`807ba6f0` | [funzioni-01](funzioni-01.md) |
| Tra Os/Audio/SampleRateFilter.c e Os/Audio/Play.c | dedotto | 18 | `807ba778`–`807bad54` | [funzioni-01](funzioni-01.md) |
| Os/Audio/Play.c | file certo | 16 | `807bae80`–`807bcdbc` | [funzioni-01](funzioni-01.md) |
| Tra Os/Audio/Play.c e Os/Audio/Record.c | dedotto | 10 | `807bcf54`–`807bdafc` | [funzioni-01](funzioni-01.md) |
| Os/Audio/Record.c | file certo | 1 | `807bdc0c`–`807bdc0c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Audio/Record.c e Zcam/Zcapture/Capture/StillImageCompress.c | dedotto | 2 | `807bdd34`–`807bdd68` | [funzioni-01](funzioni-01.md) |
| AAC e SBR | dedotto | 353 | `808b9d70`–`808e2ec0` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Common/CDK\_tools/CDK\_bitstream.c | file certo | 1 | `808b9e58`–`808b9e58` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Common/CDK\_tools/CDK\_bitbuffer.c | file certo | 1 | `808ba5a0`–`808ba5a0` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Encoder/fastaacenc/aacenc.c | file certo | 4 | `808bac50`–`808bc4c8` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Encoder/fastaacenc/trans\_headers.c | file certo | 1 | `808bd038`–`808bd038` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Encoder/fastaacenc/psy\_main.c | file certo | 2 | `808bd7d0`–`808bd938` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Encoder/fastaacenc/channel\_map.c | file certo | 1 | `808c070c`–`808c070c` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Encoder/fastaacenc/aacEnc\_ram.c | file certo | 9 | `808c0b50`–`808c0cf0` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Encoder/fastaacenc/qc\_main.c | file certo | 3 | `808c0d6c`–`808c0e80` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Encoder/fastaacenc/adj\_thr.c | file certo | 1 | `808c1e0c`–`808c1e0c` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Encoder/fastaacenc/bitenc.c | file certo | 1 | `808c3890`–`808c3890` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Encoder/fastaacenc/dyn\_bits.c | file certo | 1 | `808cb6e4`–`808cb6e4` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Encoder/fastaacenc/bit\_cnt.c | file certo | 1 | `808cc660`–`808cc660` | [funzioni-02](funzioni-02.md) |
| Independent/Aac/Decoder/Sbr/sbrdecoder.c | file certo | 3 | `808cdfd4`–`808cea58` | [funzioni-02](funzioni-02.md) |
