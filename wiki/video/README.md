# Video

[Inizio](../README.md)

Registrazione, riproduzione e montaggio dei filmati; formati contenitore (`Avf`), codec (`Av`) e codec hardware (`Avz`).

**1.968 funzioni**, 589 KB di codice.

## Funzioni più richiamate

`GraphFindFilterById` (147), `MovieGetCaps` (92), `url_ftell` (48), `Avf_url_fseek` (47), `MovieSetCaps` (46), `get_buffer` (32), `FilterIsActive` (30), `FilterCreate` (30), `PinCreate` (30), `get_byte` (29), `FilterNotifyAbort` (28), `MediaSampleFreeData` (27)

## Funzioni più grandi

`decode_nal_units` (7.920 byte), `adpcm_decode_frame` (6.708 byte), `H264EncodeFrame` (6.276 byte), `strptime_internal` (6.096 byte), `StillStreamMain` (6.040 byte), `adpcm_encode_frame` (6.032 byte), `mpeg4z_encode_vol_header` (5.496 byte), `mov_write_trailer` (5.472 byte), `ApsAviOpenFileWrite` (5.360 byte), `flush_packet` (5.308 byte), `StillEncoderMain` (5.216 byte), `mpeg4z_encode_init` (4.856 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Funzioni sparse | dedotto | 1 | `80087a0c`–`80087a0c` | [funzioni-01](funzioni-01.md) |
| Zcam/Services/DirectMovie/ApsAvAudio.c | file certo | 7 | `80185bf4`–`801869e8` | [funzioni-01](funzioni-01.md) |
| DirectMovie/Filters/Transform/CodecFilter.c | file certo | 1 | `802244e8`–`802244e8` | [funzioni-01](funzioni-01.md) |
| Tra DirectMovie/Filters/Transform/CodecFilter.c e DirectMovie/Engine/Filter.c | dedotto | 63 | `802245f8`–`80225600` | [funzioni-01](funzioni-01.md) |
| DirectMovie/Engine/Filter.c | file certo | 2 | `80225718`–`802257fc` | [funzioni-01](funzioni-01.md) |
| Tra DirectMovie/Engine/Filter.c e DirectMovie/Engine/MediaSample.c | dedotto | 24 | `8022591c`–`8022639c` | [funzioni-01](funzioni-01.md) |
| DirectMovie/Engine/MediaSample.c | file certo | 2 | `802263c0`–`80226504` | [funzioni-01](funzioni-01.md) |
| Tra DirectMovie/Engine/MediaSample.c e DirectMovie/Engine/Graph.c | dedotto | 19 | `802265fc`–`80226a64` | [funzioni-01](funzioni-01.md) |
| DirectMovie/Engine/Graph.c | file certo | 6 | `80226b8c`–`80226d70` | [funzioni-01](funzioni-01.md) |
| Tra DirectMovie/Engine/Graph.c e DirectMovie/Filters/Transform/StabilizerFilter.c | dedotto | 15 | `80226e28`–`80227140` | [funzioni-01](funzioni-01.md) |
| DirectMovie/Filters/Transform/StabilizerFilter.c | file certo | 1 | `8022714c`–`8022714c` | [funzioni-01](funzioni-01.md) |
| Tra DirectMovie/Filters/Transform/StabilizerFilter.c e DirectMovie/Engine/DirectMovieApiDef.c | dedotto | 8 | `80227740`–`80227970` | [funzioni-01](funzioni-01.md) |
| DirectMovie/Engine/DirectMovieApiDef.c | file certo | 184 | `8022798c`–`8022e07c` | [funzioni-01](funzioni-01.md) |
| DirectMovie/Graphs/Recorder.c | file certo | 60 | `8022e10c`–`802306e4` | [funzioni-01](funzioni-01.md) |
| Tra DirectMovie/Graphs/Recorder.c e DirectMovie/Filters/Transform/AudioDecompressor.c | dedotto | 10 | `80230fb4`–`802315cc` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Transform/AudioDecompressor.c | file certo | 5 | `802315e0`–`802319a8` | [funzioni-02](funzioni-02.md) |
| Tra DirectMovie/Filters/Transform/AudioDecompressor.c e DirectMovie/Filters/Renderer/SnapshotStore.c | dedotto | 26 | `80231c74`–`80232efc` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Renderer/SnapshotStore.c | file certo | 1 | `80232f38`–`80232f38` | [funzioni-02](funzioni-02.md) |
| Tra DirectMovie/Filters/Renderer/SnapshotStore.c e DirectMovie/Filters/Source/SensorSource.c | dedotto | 10 | `802331d0`–`802339f4` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Source/SensorSource.c | file certo | 11 | `80233a9c`–`80234484` | [funzioni-02](funzioni-02.md) |
| Tra DirectMovie/Filters/Source/SensorSource.c e DirectMovie/Filters/Source/MicrophoneSource.c | dedotto | 12 | `802344ec`–`80234e04` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Source/MicrophoneSource.c | file certo | 1 | `80234e58`–`80234e58` | [funzioni-02](funzioni-02.md) |
| Tra DirectMovie/Filters/Source/MicrophoneSource.c e DirectMovie/Graphs/Transcoder.c | dedotto | 10 | `8023512c`–`802352cc` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Graphs/Transcoder.c | file certo | 1 | `8023534c`–`8023534c` | [funzioni-02](funzioni-02.md) |
| Tra DirectMovie/Graphs/Transcoder.c e DirectMovie/Filters/Renderer/WriterRenderer.c | dedotto | 39 | `802355e0`–`80237034` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Renderer/WriterRenderer.c | file certo | 16 | `802370f0`–`80237a5c` | [funzioni-02](funzioni-02.md) |
| Tra DirectMovie/Filters/Renderer/WriterRenderer.c e DirectMovie/Filters/Transform/VideoDecompressor.c | dedotto | 6 | `802382a0`–`802383bc` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Transform/VideoDecompressor.c | file certo | 2 | `80238424`–`802389d0` | [funzioni-02](funzioni-02.md) |
| Tra DirectMovie/Filters/Transform/VideoDecompressor.c e DirectMovie/Graphs/Player.c | dedotto | 10 | `80238ad0`–`80239b58` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Graphs/Player.c | file certo | 1 | `80239d14`–`80239d14` | [funzioni-02](funzioni-02.md) |
| Tra DirectMovie/Graphs/Player.c e DirectMovie/Filters/Source/ReaderSource.c | dedotto | 47 | `8023a0c0`–`8023c3d8` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Source/ReaderSource.c | file certo | 21 | `8023c4b0`–`8023cd54` | [funzioni-02](funzioni-02.md) |
| Tra DirectMovie/Filters/Source/ReaderSource.c e DirectMovie/Filters/Transform/AudioCompressor.c | dedotto | 6 | `8023d33c`–`8023d44c` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Transform/AudioCompressor.c | file certo | 2 | `8023d4e8`–`8023d5b4` | [funzioni-02](funzioni-02.md) |
| Tra DirectMovie/Filters/Transform/AudioCompressor.c e DirectMovie/Filters/Transform/DcFilter.c | dedotto | 3 | `8023d68c`–`8023db30` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Transform/DcFilter.c | file certo | 1 | `8023db48`–`8023db48` | [funzioni-02](funzioni-02.md) |
| Tra DirectMovie/Filters/Transform/DcFilter.c e DirectMovie/Filters/Renderer/VideoRenderer.c | dedotto | 6 | `8023dd50`–`8023ea50` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Renderer/VideoRenderer.c | file certo | 1 | `8023eac8`–`8023eac8` | [funzioni-02](funzioni-02.md) |
| Tra DirectMovie/Filters/Renderer/VideoRenderer.c e DirectMovie/Filters/Renderer/AudioRenderer.c | dedotto | 21 | `8023f770`–`8023fd98` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Renderer/AudioRenderer.c | file certo | 1 | `8023fdb4`–`8023fdb4` | [funzioni-02](funzioni-02.md) |
| Tra DirectMovie/Filters/Renderer/AudioRenderer.c e DirectMovie/Filters/Transform/VideoCompressor.c | dedotto | 19 | `80240128`–`80240e10` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Transform/VideoCompressor.c | file certo | 1 | `80240ebc`–`80240ebc` | [funzioni-02](funzioni-02.md) |
| Tra DirectMovie/Filters/Transform/VideoCompressor.c e DirectMovie/Engine/Pin.c | dedotto | 5 | `802414c8`–`802416b8` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Engine/Pin.c | file certo | 6 | `80241718`–`80241bc0` | [funzioni-02](funzioni-02.md) |
| Tra DirectMovie/Engine/Pin.c e DirectMovie/Filters/Transform/MovieFrameSnapshotFilter.c | dedotto | 29 | `80241c10`–`80242a28` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Transform/MovieFrameSnapshotFilter.c | file certo | 1 | `80242a7c`–`80242a7c` | [funzioni-02](funzioni-02.md) |
| Tra DirectMovie/Filters/Transform/MovieFrameSnapshotFilter.c e Independent/Xml/xmlparse.c | dedotto | 34 | `80242cb0`–`8024599c` | [funzioni-02](funzioni-02.md) |
| Lettore AVI | dedotto | 3 | `80259c9c`–`8025a36c` | [funzioni-02](funzioni-02.md) |
| Os/Avf/avidec.c | file certo | 3 | `8025a4ac`–`8025b154` | [funzioni-02](funzioni-02.md) |
| Tra Os/Avf/avidec.c e Os/Avf/movdec.c | dedotto | 6 | `8025b1fc`–`8025b708` | [funzioni-02](funzioni-02.md) |
| Os/Avf/movdec.c | file certo | 35 | `8025baac`–`8025f6b0` | [funzioni-03](funzioni-03.md) |
| Tra Os/Avf/movdec.c e Os/Avf/exif.c | dedotto | 4 | `8025f768`–`8025f808` | [funzioni-03](funzioni-03.md) |
| Os/Avf/exif.c | file certo | 1 | `8025f814`–`8025f814` | [funzioni-03](funzioni-03.md) |
| Tra Os/Avf/exif.c e Os/Avf/asf.c | dedotto | 21 | `8025f890`–`80262438` | [funzioni-03](funzioni-03.md) |
| Os/Avf/asf.c | file certo | 19 | `80262620`–`802652bc` | [funzioni-03](funzioni-03.md) |
| Tra Os/Avf/asf.c e Os/Avf/avienc.c | dedotto | 14 | `80265464`–`80266570` | [funzioni-03](funzioni-03.md) |
| Os/Avf/avienc.c | file certo | 2 | `8026686c`–`80266bc0` | [funzioni-03](funzioni-03.md) |
| Tra Os/Avf/avienc.c e Os/Avf/movenc.c | dedotto | 27 | `80266e30`–`8026ad90` | [funzioni-03](funzioni-03.md) |
| Os/Avf/movenc.c | file certo | 8 | `8026aef8`–`8026d894` | [funzioni-03](funzioni-03.md) |
| Tra Os/Avf/movenc.c e Os/Avf/img.c | dedotto | 10 | `8026da2c`–`8026dc50` | [funzioni-03](funzioni-03.md) |
| Os/Avf/img.c | file certo | 1 | `8026dc70`–`8026dc70` | [funzioni-03](funzioni-03.md) |
| Tra Os/Avf/img.c e Os/Avf/aviobuf.c | dedotto | 49 | `8026def0`–`8026f484` | [funzioni-03](funzioni-03.md) |
| Os/Avf/aviobuf.c | file certo | 16 | `8026f48c`–`8026fb74` | [funzioni-03](funzioni-03.md) |
| Tra Os/Avf/aviobuf.c e Os/Avf/mpegts.c | dedotto | 63 | `8026fbd0`–`80270074` | [funzioni-03](funzioni-03.md) |
| Os/Avf/mpegts.c | file certo | 1 | `80270478`–`80270478` | [funzioni-03](funzioni-03.md) |
| Tra Os/Avf/mpegts.c e Os/Avf/mpeg.c | dedotto | 3 | `802704d4`–`80270500` | [funzioni-03](funzioni-03.md) |
| Os/Avf/mpeg.c | file certo | 1 | `80270508`–`80270508` | [funzioni-03](funzioni-03.md) |
| Tra Os/Avf/mpeg.c e Os/Avf/avio.c | dedotto | 10 | `80270810`–`802728ac` | [funzioni-03](funzioni-03.md) |
| Os/Avf/avio.c | file certo | 5 | `802728dc`–`80272b40` | [funzioni-03](funzioni-03.md) |
| Tra Os/Avf/avio.c e Os/Avf/utils.c | dedotto | 5 | `80272b90`–`80272cc0` | [funzioni-03](funzioni-03.md) |
| Os/Avf/utils.c | file certo | 59 | `80272cd8`–`80275fac` | [funzioni-03](funzioni-03.md) |
| Tra Os/Avf/utils.c e Os/Avf/AvfLibApiDef.c | dedotto | 8 | `8027607c`–`8027646c` | [funzioni-03](funzioni-03.md) |
| Os/Avf/AvfLibApiDef.c | file certo | 58 | `802764f8`–`80278508` | [funzioni-04](funzioni-04.md) |
| Tra Os/Avf/AvfLibApiDef.c e Os/Avf/raw.c | dedotto | 5 | `80278598`–`802786c0` | [funzioni-04](funzioni-04.md) |
| Os/Avf/raw.c | file certo | 8 | `8027872c`–`80278f5c` | [funzioni-04](funzioni-04.md) |
| Tra Os/Avf/raw.c e Os/Avf/filex.c | dedotto | 7 | `8027901c`–`80279210` | [funzioni-04](funzioni-04.md) |
| Os/Avf/filex.c | file certo | 5 | `80279234`–`802795a4` | [funzioni-04](funzioni-04.md) |
| Tra Os/Avf/filex.c e Os/Avf/wav.c | dedotto | 4 | `80279670`–`80279b38` | [funzioni-04](funzioni-04.md) |
| Os/Avf/wav.c | file certo | 2 | `80279b94`–`80279cd4` | [funzioni-04](funzioni-04.md) |
| Tra Os/Avf/wav.c e Os/Av/pcm.c | dedotto | 27 | `80279dc8`–`8027e9d8` | [funzioni-04](funzioni-04.md) |
| Os/Av/pcm.c | file certo | 2 | `8027ead4`–`8027ebf4` | [funzioni-04](funzioni-04.md) |
| Tra Os/Av/pcm.c e Os/Av/AvLibApiDef.c | dedotto | 19 | `8027ecac`–`8027f290` | [funzioni-04](funzioni-04.md) |
| Os/Av/AvLibApiDef.c | file certo | 72 | `8027f29c`–`80281a8c` | [funzioni-04](funzioni-04.md) |
| Tra Os/Av/AvLibApiDef.c e Os/Av/common.c | dedotto | 12 | `80281b1c`–`8028222c` | [funzioni-04](funzioni-04.md) |
| Os/Av/common.c | file certo | 3 | `802822a0`–`8028266c` | [funzioni-04](funzioni-04.md) |
| Tra Os/Av/common.c e Os/Av/mpegaudiodec.c | dedotto | 11 | `80282680`–`80282a48` | [funzioni-04](funzioni-04.md) |
| Os/Av/mpegaudiodec.c | file certo | 24 | `80282b94`–`80288614` | [funzioni-04](funzioni-04.md) |
| Tra Os/Av/mpegaudiodec.c e Os/Av/mem.c | dedotto | 3 | `802886e4`–`80288754` | [funzioni-04](funzioni-04.md) |
| Os/Av/mem.c | file certo | 1 | `8028876c`–`8028876c` | [funzioni-04](funzioni-04.md) |
| Tra Os/Av/mem.c e Os/Av/h264z.c | dedotto | 3 | `80288784`–`802887c4` | [funzioni-04](funzioni-04.md) |
| Os/Av/h264z.c | file certo | 41 | `802887cc`–`80291f28` | [funzioni-04](funzioni-04.md) |
| Tra Os/Av/h264z.c e Os/Av/utils.c | dedotto | 19 | `802926a8`–`80292738` | [funzioni-04](funzioni-04.md) |
| Os/Av/utils.c | file certo | 20 | `80292790`–`8029332c` | [funzioni-04](funzioni-04.md) |
| Tra Os/Av/utils.c e Os/Av/mpeg4z.c | dedotto | 45 | `80293538`–`80296cb4` | [funzioni-04](funzioni-04.md) |
| Os/Av/mpeg4z.c | file certo | 22 | `80296cbc`–`8029cbac` | [funzioni-05](funzioni-05.md) |
| Tra Os/Av/mpeg4z.c e Os/Av/AvLibRegister.c | dedotto | 1 | `8029cc90`–`8029cc90` | [funzioni-05](funzioni-05.md) |
| Os/Av/AvLibRegister.c | file certo | 1 | `8029d0d4`–`8029d0d4` | [funzioni-05](funzioni-05.md) |
| Tra Os/Av/AvLibRegister.c e Os/Avz/aacencz.c | dedotto | 6 | `8029d164`–`8029d204` | [funzioni-05](funzioni-05.md) |
| Os/Avz/aacencz.c | file certo | 4 | `8029dde4`–`8029e1d4` | [funzioni-05](funzioni-05.md) |
| Tra Os/Avz/aacencz.c e Os/Avz/Codec10/Drivers/H264/H264Decoder.c | dedotto | 1 | `8029e340`–`8029e340` | [funzioni-05](funzioni-05.md) |
| Os/Avz/Codec10/Drivers/H264/H264Decoder.c | file certo | 3 | `8029e8bc`–`8029f948` | [funzioni-05](funzioni-05.md) |
| Tra Os/Avz/Codec10/Drivers/H264/H264Decoder.c e Os/Avz/mpeg1z.c | dedotto | 19 | `8029f9ec`–`802a115c` | [funzioni-05](funzioni-05.md) |
| Os/Avz/mpeg1z.c | file certo | 19 | `802a1164`–`802a3f78` | [funzioni-05](funzioni-05.md) |
| Os/Avz/Codec10/Drivers/Mpeg1/Mpg1Encoder.c | file certo | 6 | `802a4020`–`802a55a8` | [funzioni-05](funzioni-05.md) |
| Os/Avz/Codec10/Drivers/Mpeg4/Mpg4Encoder.c | file certo | 6 | `802a5608`–`802a71a8` | [funzioni-05](funzioni-05.md) |
| Os/Avz/aacdecz.c | file certo | 4 | `802a7220`–`802a7480` | [funzioni-05](funzioni-05.md) |
| Tra Os/Avz/aacdecz.c e Os/Avz/jpegz.c | dedotto | 1 | `802a78e8`–`802a78e8` | [funzioni-05](funzioni-05.md) |
| Os/Avz/jpegz.c | file certo | 2 | `802a7900`–`802a7c88` | [funzioni-05](funzioni-05.md) |
| Tra Os/Avz/jpegz.c e Os/Avz/AvzResource.c | dedotto | 6 | `802a7cc8`–`802a8a94` | [funzioni-05](funzioni-05.md) |
| Os/Avz/AvzResource.c | file certo | 4 | `802a8ad4`–`802a8c84` | [funzioni-05](funzioni-05.md) |
| Tra Os/Avz/AvzResource.c e Os/Avz/Codec10/Drivers/Mpeg1/Mpg1Decoder.c | dedotto | 6 | `802a8d0c`–`802a8e80` | [funzioni-05](funzioni-05.md) |
| Os/Avz/Codec10/Drivers/Mpeg1/Mpg1Decoder.c | file certo | 2 | `802a9068`–`802a90fc` | [funzioni-05](funzioni-05.md) |
| Tra Os/Avz/Codec10/Drivers/Mpeg1/Mpg1Decoder.c e Os/Avz/Codec10/Drivers/Mpeg4/Mpg4Decoder.c | dedotto | 2 | `802a9704`–`802a972c` | [funzioni-05](funzioni-05.md) |
| Os/Avz/Codec10/Drivers/Mpeg4/Mpg4Decoder.c | file certo | 2 | `802a99b0`–`802a9a44` | [funzioni-05](funzioni-05.md) |
| Tra Os/Avz/Codec10/Drivers/Mpeg4/Mpg4Decoder.c e Os/Avz/brcz.c | dedotto | 1 | `802aa258`–`802aa258` | [funzioni-05](funzioni-05.md) |
| Os/Avz/brcz.c | file certo | 1 | `802aa280`–`802aa280` | [funzioni-05](funzioni-05.md) |
| Tra Os/Avz/brcz.c e Os/Avz/Codec10/Drivers/H264/H264Encoder.c | dedotto | 4 | `802aa3a4`–`802aa46c` | [funzioni-05](funzioni-05.md) |
| Os/Avz/Codec10/Drivers/H264/H264Encoder.c | file certo | 4 | `802aa48c`–`802ac860` | [funzioni-05](funzioni-05.md) |
| Tra Os/Avz/Codec10/Drivers/H264/H264Encoder.c e Os/Avz/BrcCbr.c | dedotto | 32 | `802ac920`–`802ad99c` | [funzioni-05](funzioni-05.md) |
| Os/Avz/BrcCbr.c | file certo | 1 | `802ada00`–`802ada00` | [funzioni-05](funzioni-05.md) |
| Tra Os/Avz/BrcCbr.c e Os/Dpof/DpofJob.c | dedotto | 9 | `802adff8`–`802af95c` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Services/ApsAv.c | file certo | 4 | `8030effc`–`8030f8c4` | [funzioni-05](funzioni-05.md) |
| Tra Zcam/Zmovie/Services/ApsAv.c e Zcam/Zmovie/Still/Video.c | dedotto | 10 | `8030fccc`–`8030fe38` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Still/Video.c | file certo | 14 | `8030fe58`–`80310d0c` | [funzioni-05](funzioni-05.md) |
| Tra Zcam/Zmovie/Still/Video.c e Zcam/Zmovie/Services/ApsAvi.c | dedotto | 14 | `803114b4`–`80311a80` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Services/ApsAvi.c | file certo | 50 | `80311b00`–`80317f34` | [funzioni-05](funzioni-05.md) |
| Tra Zcam/Zmovie/Services/ApsAvi.c e Zcam/Zmovie/Still/Mpeg4/StillMpeg4.c | dedotto | 13 | `80318104`–`803189e4` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Still/Mpeg4/StillMpeg4.c | file certo | 10 | `80318b04`–`80319abc` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Movie/MovieCapId.c | file certo | 3 | `8031aa0c`–`8031aeb4` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Still/Writer.c | file certo | 11 | `8031b3f0`–`8031d364` | [funzioni-05](funzioni-05.md) |
| Tra Zcam/Zmovie/Still/Writer.c e Zcam/Zmovie/Still/AudioStream.c | dedotto | 3 | `8031d980`–`8031dce8` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Still/AudioStream.c | file certo | 1 | `8031dd78`–`8031dd78` | [funzioni-05](funzioni-05.md) |
| Tra Zcam/Zmovie/Still/AudioStream.c e Zcam/Zmovie/Services/ApsEditMovie.c | dedotto | 2 | `8031e018`–`8031e1dc` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Services/ApsEditMovie.c | file certo | 32 | `8031e2b0`–`80320b10` | [funzioni-05](funzioni-05.md) |
| Tra Zcam/Zmovie/Services/ApsEditMovie.c e Zcam/Zmovie/Browse/Scaler.c | dedotto | 5 | `80320d34`–`80321630` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Browse/Scaler.c | file certo | 3 | `803219d8`–`80322160` | [funzioni-05](funzioni-05.md) |
| Tra Zcam/Zmovie/Browse/Scaler.c e Zcam/Zmovie/Commands/AppMovie.c | dedotto | 1 | `8032249c`–`8032249c` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Commands/AppMovie.c | file certo | 1 | `803224d0`–`803224d0` | [funzioni-05](funzioni-05.md) |
| Tra Zcam/Zmovie/Commands/AppMovie.c e Zcam/Zmovie/Still/Stream.c | dedotto | 6 | `80322b3c`–`80323134` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Still/Stream.c | file certo | 1 | `803231f8`–`803231f8` | [funzioni-05](funzioni-05.md) |
| Tra Zcam/Zmovie/Still/Stream.c e Zcam/Zmovie/Commands/AppPcVideo.c | dedotto | 1 | `80324990`–`80324990` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Commands/AppPcVideo.c | file certo | 1 | `803249d8`–`803249d8` | [funzioni-05](funzioni-05.md) |
| Tra Zcam/Zmovie/Commands/AppPcVideo.c e Zcam/Zmovie/Still/Encoder.c | dedotto | 5 | `80324b80`–`80324d20` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Still/Encoder.c | file certo | 4 | `80324d68`–`80324f1c` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Still/Ldc.c | file certo | 8 | `8032637c`–`8032688c` | [funzioni-05](funzioni-05.md) |
| Tra Zcam/Zmovie/Still/Ldc.c e Zcam/Zmovie/Still/Multiplexer.c | dedotto | 1 | `80326c08`–`80326c08` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Still/Multiplexer.c | file certo | 4 | `80326c50`–`803270e8` | [funzioni-05](funzioni-05.md) |
| Tra Zcam/Zmovie/Still/Multiplexer.c e Zcam/Zmovie/Browse/Decoder.c | dedotto | 3 | `803272e8`–`8032731c` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Browse/Decoder.c | file certo | 1 | `8032734c`–`8032734c` | [funzioni-05](funzioni-05.md) |
| Tra Zcam/Zmovie/Browse/Decoder.c e Zcam/Zmovie/Browse/Reader.c | dedotto | 2 | `80327ce4`–`80327da8` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Browse/Reader.c | file certo | 4 | `80327fc4`–`80328328` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Services/ApsSnapshot.c | file certo | 4 | `80328d94`–`80329780` | [funzioni-05](funzioni-05.md) |
| Tra Zcam/Zmovie/Services/ApsSnapshot.c e Zcam/Zmovie/Browse/Movie.c | dedotto | 1 | `8032996c`–`8032996c` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Browse/Movie.c | file certo | 10 | `803299a4`–`8032a900` | [funzioni-06](funzioni-06.md) |
| Tra Zcam/Zmovie/Browse/Movie.c e Zcam/Zmovie/Browse/Mpeg4/BrowseMpeg4.c | dedotto | 4 | `8032b074`–`8032b0d8` | [funzioni-06](funzioni-06.md) |
| Zcam/Zmovie/Browse/Mpeg4/BrowseMpeg4.c | file certo | 4 | `8032b2c4`–`8032b3d4` | [funzioni-06](funzioni-06.md) |
| Tra Zcam/Zmovie/Browse/Mpeg4/BrowseMpeg4.c e Hce/Playback/Touch/Dcm/Category.c | dedotto | 23 | `8032bc50`–`8032c3a4` | [funzioni-06](funzioni-06.md) |
| Os/Riff/Chunk.c | file certo | 7 | `808b4354`–`808b5098` | [funzioni-06](funzioni-06.md) |
| Tra Os/Riff/Chunk.c e Os/Riff/Open.c | dedotto | 1 | `808b5114`–`808b5114` | [funzioni-06](funzioni-06.md) |
| Os/Riff/Open.c | file certo | 4 | `808b511c`–`808b5260` | [funzioni-06](funzioni-06.md) |
