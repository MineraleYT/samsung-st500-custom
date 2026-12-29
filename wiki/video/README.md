# Video

[Home](../README.md)

Movie recording, playback and editing; container formats (`Avf`), codecs (`Av`) and hardware codecs (`Avz`).

**1,968 functions**, 589 KB of code.

## Most called functions

`GraphFindFilterById` (147), `MovieGetCaps` (92), `url_ftell` (48), `Avf_url_fseek` (47), `MovieSetCaps` (46), `get_buffer` (32), `FilterIsActive` (30), `FilterCreate` (30), `PinCreate` (30), `get_byte` (29), `FilterNotifyAbort` (28), `MediaSampleFreeData` (27)

## Largest functions

`decode_nal_units` (7,920 bytes), `adpcm_decode_frame` (6,708 bytes), `H264EncodeFrame` (6,276 bytes), `strptime_internal` (6,096 bytes), `StillStreamMain` (6,040 bytes), `adpcm_encode_frame` (6,032 bytes), `mpeg4z_encode_vol_header` (5,496 bytes), `mov_write_trailer` (5,472 bytes), `ApsAviOpenFileWrite` (5,360 bytes), `flush_packet` (5,308 bytes), `StillEncoderMain` (5,216 bytes), `mpeg4z_encode_init` (4,856 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| Scattered functions | deduced | 1 | `80087a0c`–`80087a0c` | [funzioni-01](funzioni-01.md) |
| Zcam/Services/DirectMovie/ApsAvAudio.c | certain | 7 | `80185bf4`–`801869e8` | [funzioni-01](funzioni-01.md) |
| DirectMovie/Filters/Transform/CodecFilter.c | certain | 1 | `802244e8`–`802244e8` | [funzioni-01](funzioni-01.md) |
| Between DirectMovie/Filters/Transform/CodecFilter.c and DirectMovie/Engine/Filter.c | deduced | 63 | `802245f8`–`80225600` | [funzioni-01](funzioni-01.md) |
| DirectMovie/Engine/Filter.c | certain | 2 | `80225718`–`802257fc` | [funzioni-01](funzioni-01.md) |
| Between DirectMovie/Engine/Filter.c and DirectMovie/Engine/MediaSample.c | deduced | 24 | `8022591c`–`8022639c` | [funzioni-01](funzioni-01.md) |
| DirectMovie/Engine/MediaSample.c | certain | 2 | `802263c0`–`80226504` | [funzioni-01](funzioni-01.md) |
| Between DirectMovie/Engine/MediaSample.c and DirectMovie/Engine/Graph.c | deduced | 19 | `802265fc`–`80226a64` | [funzioni-01](funzioni-01.md) |
| DirectMovie/Engine/Graph.c | certain | 6 | `80226b8c`–`80226d70` | [funzioni-01](funzioni-01.md) |
| Between DirectMovie/Engine/Graph.c and DirectMovie/Filters/Transform/StabilizerFilter.c | deduced | 15 | `80226e28`–`80227140` | [funzioni-01](funzioni-01.md) |
| DirectMovie/Filters/Transform/StabilizerFilter.c | certain | 1 | `8022714c`–`8022714c` | [funzioni-01](funzioni-01.md) |
| Between DirectMovie/Filters/Transform/StabilizerFilter.c and DirectMovie/Engine/DirectMovieApiDef.c | deduced | 8 | `80227740`–`80227970` | [funzioni-01](funzioni-01.md) |
| DirectMovie/Engine/DirectMovieApiDef.c | certain | 184 | `8022798c`–`8022e07c` | [funzioni-01](funzioni-01.md) |
| DirectMovie/Graphs/Recorder.c | certain | 60 | `8022e10c`–`802306e4` | [funzioni-01](funzioni-01.md) |
| Between DirectMovie/Graphs/Recorder.c and DirectMovie/Filters/Transform/AudioDecompressor.c | deduced | 10 | `80230fb4`–`802315cc` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Transform/AudioDecompressor.c | certain | 5 | `802315e0`–`802319a8` | [funzioni-02](funzioni-02.md) |
| Between DirectMovie/Filters/Transform/AudioDecompressor.c and DirectMovie/Filters/Renderer/SnapshotStore.c | deduced | 26 | `80231c74`–`80232efc` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Renderer/SnapshotStore.c | certain | 1 | `80232f38`–`80232f38` | [funzioni-02](funzioni-02.md) |
| Between DirectMovie/Filters/Renderer/SnapshotStore.c and DirectMovie/Filters/Source/SensorSource.c | deduced | 10 | `802331d0`–`802339f4` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Source/SensorSource.c | certain | 11 | `80233a9c`–`80234484` | [funzioni-02](funzioni-02.md) |
| Between DirectMovie/Filters/Source/SensorSource.c and DirectMovie/Filters/Source/MicrophoneSource.c | deduced | 12 | `802344ec`–`80234e04` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Source/MicrophoneSource.c | certain | 1 | `80234e58`–`80234e58` | [funzioni-02](funzioni-02.md) |
| Between DirectMovie/Filters/Source/MicrophoneSource.c and DirectMovie/Graphs/Transcoder.c | deduced | 10 | `8023512c`–`802352cc` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Graphs/Transcoder.c | certain | 1 | `8023534c`–`8023534c` | [funzioni-02](funzioni-02.md) |
| Between DirectMovie/Graphs/Transcoder.c and DirectMovie/Filters/Renderer/WriterRenderer.c | deduced | 39 | `802355e0`–`80237034` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Renderer/WriterRenderer.c | certain | 16 | `802370f0`–`80237a5c` | [funzioni-02](funzioni-02.md) |
| Between DirectMovie/Filters/Renderer/WriterRenderer.c and DirectMovie/Filters/Transform/VideoDecompressor.c | deduced | 6 | `802382a0`–`802383bc` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Transform/VideoDecompressor.c | certain | 2 | `80238424`–`802389d0` | [funzioni-02](funzioni-02.md) |
| Between DirectMovie/Filters/Transform/VideoDecompressor.c and DirectMovie/Graphs/Player.c | deduced | 10 | `80238ad0`–`80239b58` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Graphs/Player.c | certain | 1 | `80239d14`–`80239d14` | [funzioni-02](funzioni-02.md) |
| Between DirectMovie/Graphs/Player.c and DirectMovie/Filters/Source/ReaderSource.c | deduced | 47 | `8023a0c0`–`8023c3d8` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Source/ReaderSource.c | certain | 21 | `8023c4b0`–`8023cd54` | [funzioni-02](funzioni-02.md) |
| Between DirectMovie/Filters/Source/ReaderSource.c and DirectMovie/Filters/Transform/AudioCompressor.c | deduced | 6 | `8023d33c`–`8023d44c` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Transform/AudioCompressor.c | certain | 2 | `8023d4e8`–`8023d5b4` | [funzioni-02](funzioni-02.md) |
| Between DirectMovie/Filters/Transform/AudioCompressor.c and DirectMovie/Filters/Transform/DcFilter.c | deduced | 3 | `8023d68c`–`8023db30` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Transform/DcFilter.c | certain | 1 | `8023db48`–`8023db48` | [funzioni-02](funzioni-02.md) |
| Between DirectMovie/Filters/Transform/DcFilter.c and DirectMovie/Filters/Renderer/VideoRenderer.c | deduced | 6 | `8023dd50`–`8023ea50` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Renderer/VideoRenderer.c | certain | 1 | `8023eac8`–`8023eac8` | [funzioni-02](funzioni-02.md) |
| Between DirectMovie/Filters/Renderer/VideoRenderer.c and DirectMovie/Filters/Renderer/AudioRenderer.c | deduced | 21 | `8023f770`–`8023fd98` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Renderer/AudioRenderer.c | certain | 1 | `8023fdb4`–`8023fdb4` | [funzioni-02](funzioni-02.md) |
| Between DirectMovie/Filters/Renderer/AudioRenderer.c and DirectMovie/Filters/Transform/VideoCompressor.c | deduced | 19 | `80240128`–`80240e10` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Transform/VideoCompressor.c | certain | 1 | `80240ebc`–`80240ebc` | [funzioni-02](funzioni-02.md) |
| Between DirectMovie/Filters/Transform/VideoCompressor.c and DirectMovie/Engine/Pin.c | deduced | 5 | `802414c8`–`802416b8` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Engine/Pin.c | certain | 6 | `80241718`–`80241bc0` | [funzioni-02](funzioni-02.md) |
| Between DirectMovie/Engine/Pin.c and DirectMovie/Filters/Transform/MovieFrameSnapshotFilter.c | deduced | 29 | `80241c10`–`80242a28` | [funzioni-02](funzioni-02.md) |
| DirectMovie/Filters/Transform/MovieFrameSnapshotFilter.c | certain | 1 | `80242a7c`–`80242a7c` | [funzioni-02](funzioni-02.md) |
| Between DirectMovie/Filters/Transform/MovieFrameSnapshotFilter.c and Independent/Xml/xmlparse.c | deduced | 34 | `80242cb0`–`8024599c` | [funzioni-02](funzioni-02.md) |
| AVI player | deduced | 3 | `80259c9c`–`8025a36c` | [funzioni-02](funzioni-02.md) |
| Os/Avf/avidec.c | certain | 3 | `8025a4ac`–`8025b154` | [funzioni-02](funzioni-02.md) |
| Between Os/Avf/avidec.c and Os/Avf/movdec.c | deduced | 6 | `8025b1fc`–`8025b708` | [funzioni-02](funzioni-02.md) |
| Os/Avf/movdec.c | certain | 35 | `8025baac`–`8025f6b0` | [funzioni-03](funzioni-03.md) |
| Between Os/Avf/movdec.c and Os/Avf/exif.c | deduced | 4 | `8025f768`–`8025f808` | [funzioni-03](funzioni-03.md) |
| Os/Avf/exif.c | certain | 1 | `8025f814`–`8025f814` | [funzioni-03](funzioni-03.md) |
| Between Os/Avf/exif.c and Os/Avf/asf.c | deduced | 21 | `8025f890`–`80262438` | [funzioni-03](funzioni-03.md) |
| Os/Avf/asf.c | certain | 19 | `80262620`–`802652bc` | [funzioni-03](funzioni-03.md) |
| Between Os/Avf/asf.c and Os/Avf/avienc.c | deduced | 14 | `80265464`–`80266570` | [funzioni-03](funzioni-03.md) |
| Os/Avf/avienc.c | certain | 2 | `8026686c`–`80266bc0` | [funzioni-03](funzioni-03.md) |
| Between Os/Avf/avienc.c and Os/Avf/movenc.c | deduced | 27 | `80266e30`–`8026ad90` | [funzioni-03](funzioni-03.md) |
| Os/Avf/movenc.c | certain | 8 | `8026aef8`–`8026d894` | [funzioni-03](funzioni-03.md) |
| Between Os/Avf/movenc.c and Os/Avf/img.c | deduced | 10 | `8026da2c`–`8026dc50` | [funzioni-03](funzioni-03.md) |
| Os/Avf/img.c | certain | 1 | `8026dc70`–`8026dc70` | [funzioni-03](funzioni-03.md) |
| Between Os/Avf/img.c and Os/Avf/aviobuf.c | deduced | 49 | `8026def0`–`8026f484` | [funzioni-03](funzioni-03.md) |
| Os/Avf/aviobuf.c | certain | 16 | `8026f48c`–`8026fb74` | [funzioni-03](funzioni-03.md) |
| Between Os/Avf/aviobuf.c and Os/Avf/mpegts.c | deduced | 63 | `8026fbd0`–`80270074` | [funzioni-03](funzioni-03.md) |
| Os/Avf/mpegts.c | certain | 1 | `80270478`–`80270478` | [funzioni-03](funzioni-03.md) |
| Between Os/Avf/mpegts.c and Os/Avf/mpeg.c | deduced | 3 | `802704d4`–`80270500` | [funzioni-03](funzioni-03.md) |
| Os/Avf/mpeg.c | certain | 1 | `80270508`–`80270508` | [funzioni-03](funzioni-03.md) |
| Between Os/Avf/mpeg.c and Os/Avf/avio.c | deduced | 10 | `80270810`–`802728ac` | [funzioni-03](funzioni-03.md) |
| Os/Avf/avio.c | certain | 5 | `802728dc`–`80272b40` | [funzioni-03](funzioni-03.md) |
| Between Os/Avf/avio.c and Os/Avf/utils.c | deduced | 5 | `80272b90`–`80272cc0` | [funzioni-03](funzioni-03.md) |
| Os/Avf/utils.c | certain | 59 | `80272cd8`–`80275fac` | [funzioni-03](funzioni-03.md) |
| Between Os/Avf/utils.c and Os/Avf/AvfLibApiDef.c | deduced | 8 | `8027607c`–`8027646c` | [funzioni-03](funzioni-03.md) |
| Os/Avf/AvfLibApiDef.c | certain | 58 | `802764f8`–`80278508` | [funzioni-04](funzioni-04.md) |
| Between Os/Avf/AvfLibApiDef.c and Os/Avf/raw.c | deduced | 5 | `80278598`–`802786c0` | [funzioni-04](funzioni-04.md) |
| Os/Avf/raw.c | certain | 8 | `8027872c`–`80278f5c` | [funzioni-04](funzioni-04.md) |
| Between Os/Avf/raw.c and Os/Avf/filex.c | deduced | 7 | `8027901c`–`80279210` | [funzioni-04](funzioni-04.md) |
| Os/Avf/filex.c | certain | 5 | `80279234`–`802795a4` | [funzioni-04](funzioni-04.md) |
| Between Os/Avf/filex.c and Os/Avf/wav.c | deduced | 4 | `80279670`–`80279b38` | [funzioni-04](funzioni-04.md) |
| Os/Avf/wav.c | certain | 2 | `80279b94`–`80279cd4` | [funzioni-04](funzioni-04.md) |
| Between Os/Avf/wav.c and Os/Av/pcm.c | deduced | 27 | `80279dc8`–`8027e9d8` | [funzioni-04](funzioni-04.md) |
| Os/Av/pcm.c | certain | 2 | `8027ead4`–`8027ebf4` | [funzioni-04](funzioni-04.md) |
| Between Os/Av/pcm.c and Os/Av/AvLibApiDef.c | deduced | 19 | `8027ecac`–`8027f290` | [funzioni-04](funzioni-04.md) |
| Os/Av/AvLibApiDef.c | certain | 72 | `8027f29c`–`80281a8c` | [funzioni-04](funzioni-04.md) |
| Between Os/Av/AvLibApiDef.c and Os/Av/common.c | deduced | 12 | `80281b1c`–`8028222c` | [funzioni-04](funzioni-04.md) |
| Os/Av/common.c | certain | 3 | `802822a0`–`8028266c` | [funzioni-04](funzioni-04.md) |
| Between Os/Av/common.c and Os/Av/mpegaudiodec.c | deduced | 11 | `80282680`–`80282a48` | [funzioni-04](funzioni-04.md) |
| Os/Av/mpegaudiodec.c | certain | 24 | `80282b94`–`80288614` | [funzioni-04](funzioni-04.md) |
| Between Os/Av/mpegaudiodec.c and Os/Av/mem.c | deduced | 3 | `802886e4`–`80288754` | [funzioni-04](funzioni-04.md) |
| Os/Av/mem.c | certain | 1 | `8028876c`–`8028876c` | [funzioni-04](funzioni-04.md) |
| Between Os/Av/mem.c and Os/Av/h264z.c | deduced | 3 | `80288784`–`802887c4` | [funzioni-04](funzioni-04.md) |
| Os/Av/h264z.c | certain | 41 | `802887cc`–`80291f28` | [funzioni-04](funzioni-04.md) |
| Between Os/Av/h264z.c and Os/Av/utils.c | deduced | 19 | `802926a8`–`80292738` | [funzioni-04](funzioni-04.md) |
| Os/Av/utils.c | certain | 20 | `80292790`–`8029332c` | [funzioni-04](funzioni-04.md) |
| Between Os/Av/utils.c and Os/Av/mpeg4z.c | deduced | 45 | `80293538`–`80296cb4` | [funzioni-04](funzioni-04.md) |
| Os/Av/mpeg4z.c | certain | 22 | `80296cbc`–`8029cbac` | [funzioni-05](funzioni-05.md) |
| Between Os/Av/mpeg4z.c and Os/Av/AvLibRegister.c | deduced | 1 | `8029cc90`–`8029cc90` | [funzioni-05](funzioni-05.md) |
| Os/Av/AvLibRegister.c | certain | 1 | `8029d0d4`–`8029d0d4` | [funzioni-05](funzioni-05.md) |
| Between Os/Av/AvLibRegister.c and Os/Avz/aacencz.c | deduced | 6 | `8029d164`–`8029d204` | [funzioni-05](funzioni-05.md) |
| Os/Avz/aacencz.c | certain | 4 | `8029dde4`–`8029e1d4` | [funzioni-05](funzioni-05.md) |
| Between Os/Avz/aacencz.c and Os/Avz/Codec10/Drivers/H264/H264Decoder.c | deduced | 1 | `8029e340`–`8029e340` | [funzioni-05](funzioni-05.md) |
| Os/Avz/Codec10/Drivers/H264/H264Decoder.c | certain | 3 | `8029e8bc`–`8029f948` | [funzioni-05](funzioni-05.md) |
| Between Os/Avz/Codec10/Drivers/H264/H264Decoder.c and Os/Avz/mpeg1z.c | deduced | 19 | `8029f9ec`–`802a115c` | [funzioni-05](funzioni-05.md) |
| Os/Avz/mpeg1z.c | certain | 19 | `802a1164`–`802a3f78` | [funzioni-05](funzioni-05.md) |
| Os/Avz/Codec10/Drivers/Mpeg1/Mpg1Encoder.c | certain | 6 | `802a4020`–`802a55a8` | [funzioni-05](funzioni-05.md) |
| Os/Avz/Codec10/Drivers/Mpeg4/Mpg4Encoder.c | certain | 6 | `802a5608`–`802a71a8` | [funzioni-05](funzioni-05.md) |
| Os/Avz/aacdecz.c | certain | 4 | `802a7220`–`802a7480` | [funzioni-05](funzioni-05.md) |
| Between Os/Avz/aacdecz.c and Os/Avz/jpegz.c | deduced | 1 | `802a78e8`–`802a78e8` | [funzioni-05](funzioni-05.md) |
| Os/Avz/jpegz.c | certain | 2 | `802a7900`–`802a7c88` | [funzioni-05](funzioni-05.md) |
| Between Os/Avz/jpegz.c and Os/Avz/AvzResource.c | deduced | 6 | `802a7cc8`–`802a8a94` | [funzioni-05](funzioni-05.md) |
| Os/Avz/AvzResource.c | certain | 4 | `802a8ad4`–`802a8c84` | [funzioni-05](funzioni-05.md) |
| Between Os/Avz/AvzResource.c and Os/Avz/Codec10/Drivers/Mpeg1/Mpg1Decoder.c | deduced | 6 | `802a8d0c`–`802a8e80` | [funzioni-05](funzioni-05.md) |
| Os/Avz/Codec10/Drivers/Mpeg1/Mpg1Decoder.c | certain | 2 | `802a9068`–`802a90fc` | [funzioni-05](funzioni-05.md) |
| Between Os/Avz/Codec10/Drivers/Mpeg1/Mpg1Decoder.c and Os/Avz/Codec10/Drivers/Mpeg4/Mpg4Decoder.c | deduced | 2 | `802a9704`–`802a972c` | [funzioni-05](funzioni-05.md) |
| Os/Avz/Codec10/Drivers/Mpeg4/Mpg4Decoder.c | certain | 2 | `802a99b0`–`802a9a44` | [funzioni-05](funzioni-05.md) |
| Between Os/Avz/Codec10/Drivers/Mpeg4/Mpg4Decoder.c and Os/Avz/brcz.c | deduced | 1 | `802aa258`–`802aa258` | [funzioni-05](funzioni-05.md) |
| Os/Avz/brcz.c | certain | 1 | `802aa280`–`802aa280` | [funzioni-05](funzioni-05.md) |
| Between Os/Avz/brcz.c and Os/Avz/Codec10/Drivers/H264/H264Encoder.c | deduced | 4 | `802aa3a4`–`802aa46c` | [funzioni-05](funzioni-05.md) |
| Os/Avz/Codec10/Drivers/H264/H264Encoder.c | certain | 4 | `802aa48c`–`802ac860` | [funzioni-05](funzioni-05.md) |
| Between Os/Avz/Codec10/Drivers/H264/H264Encoder.c and Os/Avz/BrcCbr.c | deduced | 32 | `802ac920`–`802ad99c` | [funzioni-05](funzioni-05.md) |
| Os/Avz/BrcCbr.c | certain | 1 | `802ada00`–`802ada00` | [funzioni-05](funzioni-05.md) |
| Between Os/Avz/BrcCbr.c and Os/Dpof/DpofJob.c | deduced | 9 | `802adff8`–`802af95c` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Services/ApsAv.c | certain | 4 | `8030effc`–`8030f8c4` | [funzioni-05](funzioni-05.md) |
| Between Zcam/Zmovie/Services/ApsAv.c and Zcam/Zmovie/Still/Video.c | deduced | 10 | `8030fccc`–`8030fe38` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Still/Video.c | certain | 14 | `8030fe58`–`80310d0c` | [funzioni-05](funzioni-05.md) |
| Between Zcam/Zmovie/Still/Video.c and Zcam/Zmovie/Services/ApsAvi.c | deduced | 14 | `803114b4`–`80311a80` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Services/ApsAvi.c | certain | 50 | `80311b00`–`80317f34` | [funzioni-05](funzioni-05.md) |
| Between Zcam/Zmovie/Services/ApsAvi.c and Zcam/Zmovie/Still/Mpeg4/StillMpeg4.c | deduced | 13 | `80318104`–`803189e4` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Still/Mpeg4/StillMpeg4.c | certain | 10 | `80318b04`–`80319abc` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Movie/MovieCapId.c | certain | 3 | `8031aa0c`–`8031aeb4` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Still/Writer.c | certain | 11 | `8031b3f0`–`8031d364` | [funzioni-05](funzioni-05.md) |
| Between Zcam/Zmovie/Still/Writer.c and Zcam/Zmovie/Still/AudioStream.c | deduced | 3 | `8031d980`–`8031dce8` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Still/AudioStream.c | certain | 1 | `8031dd78`–`8031dd78` | [funzioni-05](funzioni-05.md) |
| Between Zcam/Zmovie/Still/AudioStream.c and Zcam/Zmovie/Services/ApsEditMovie.c | deduced | 2 | `8031e018`–`8031e1dc` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Services/ApsEditMovie.c | certain | 32 | `8031e2b0`–`80320b10` | [funzioni-05](funzioni-05.md) |
| Between Zcam/Zmovie/Services/ApsEditMovie.c and Zcam/Zmovie/Browse/Scaler.c | deduced | 5 | `80320d34`–`80321630` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Browse/Scaler.c | certain | 3 | `803219d8`–`80322160` | [funzioni-05](funzioni-05.md) |
| Between Zcam/Zmovie/Browse/Scaler.c and Zcam/Zmovie/Commands/AppMovie.c | deduced | 1 | `8032249c`–`8032249c` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Commands/AppMovie.c | certain | 1 | `803224d0`–`803224d0` | [funzioni-05](funzioni-05.md) |
| Between Zcam/Zmovie/Commands/AppMovie.c and Zcam/Zmovie/Still/Stream.c | deduced | 6 | `80322b3c`–`80323134` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Still/Stream.c | certain | 1 | `803231f8`–`803231f8` | [funzioni-05](funzioni-05.md) |
| Between Zcam/Zmovie/Still/Stream.c and Zcam/Zmovie/Commands/AppPcVideo.c | deduced | 1 | `80324990`–`80324990` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Commands/AppPcVideo.c | certain | 1 | `803249d8`–`803249d8` | [funzioni-05](funzioni-05.md) |
| Between Zcam/Zmovie/Commands/AppPcVideo.c and Zcam/Zmovie/Still/Encoder.c | deduced | 5 | `80324b80`–`80324d20` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Still/Encoder.c | certain | 4 | `80324d68`–`80324f1c` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Still/Ldc.c | certain | 8 | `8032637c`–`8032688c` | [funzioni-05](funzioni-05.md) |
| Between Zcam/Zmovie/Still/Ldc.c and Zcam/Zmovie/Still/Multiplexer.c | deduced | 1 | `80326c08`–`80326c08` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Still/Multiplexer.c | certain | 4 | `80326c50`–`803270e8` | [funzioni-05](funzioni-05.md) |
| Between Zcam/Zmovie/Still/Multiplexer.c and Zcam/Zmovie/Browse/Decoder.c | deduced | 3 | `803272e8`–`8032731c` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Browse/Decoder.c | certain | 1 | `8032734c`–`8032734c` | [funzioni-05](funzioni-05.md) |
| Between Zcam/Zmovie/Browse/Decoder.c and Zcam/Zmovie/Browse/Reader.c | deduced | 2 | `80327ce4`–`80327da8` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Browse/Reader.c | certain | 4 | `80327fc4`–`80328328` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Services/ApsSnapshot.c | certain | 4 | `80328d94`–`80329780` | [funzioni-05](funzioni-05.md) |
| Between Zcam/Zmovie/Services/ApsSnapshot.c and Zcam/Zmovie/Browse/Movie.c | deduced | 1 | `8032996c`–`8032996c` | [funzioni-05](funzioni-05.md) |
| Zcam/Zmovie/Browse/Movie.c | certain | 10 | `803299a4`–`8032a900` | [funzioni-06](funzioni-06.md) |
| Between Zcam/Zmovie/Browse/Movie.c and Zcam/Zmovie/Browse/Mpeg4/BrowseMpeg4.c | deduced | 4 | `8032b074`–`8032b0d8` | [funzioni-06](funzioni-06.md) |
| Zcam/Zmovie/Browse/Mpeg4/BrowseMpeg4.c | certain | 4 | `8032b2c4`–`8032b3d4` | [funzioni-06](funzioni-06.md) |
| Between Zcam/Zmovie/Browse/Mpeg4/BrowseMpeg4.c and Hce/Playback/Touch/Dcm/Category.c | deduced | 23 | `8032bc50`–`8032c3a4` | [funzioni-06](funzioni-06.md) |
| Os/Riff/Chunk.c | certain | 7 | `808b4354`–`808b5098` | [funzioni-06](funzioni-06.md) |
| Between Os/Riff/Chunk.c and Os/Riff/Open.c | deduced | 1 | `808b5114`–`808b5114` | [funzioni-06](funzioni-06.md) |
| Os/Riff/Open.c | certain | 4 | `808b511c`–`808b5260` | [funzioni-06](funzioni-06.md) |
