# Image pipeline

[Home](../README.md)

The hardware blocks that turn sensor data into an image: gamma, color, noise, scaling, rotation, distortion, JPEG.

**588 functions**, 305 KB of code.

## Most called functions

`PathCreate` (67), `PathDestroy` (65), `PathSubmit` (63), `PathGo` (57), `PathWait` (57), `PathSetImageProcessing` (34), `PipGetLayerById` (34), `PathImageProcessingCreate` (27), `PathSetImageProcConf` (24), `PathSetScale` (17), `PathSetBufferById` (17), `ApsCmpGetScaleFactor` (14)

## Largest functions

`Go` (12,412 bytes), `DrcProcessImage` (9,204 bytes), `LensShadingCalculation` (8,320 bytes), `ScaleCalculation` (7,132 bytes), `Go` (7,128 bytes), `Stabilize` (7,068 bytes), `LdcDfTranslatorCaller` (6,928 bytes), `LdcDfTranslatorVertical` (6,696 bytes), `ThrInternalGo` (6,668 bytes), `CalcRegistersByGeometry` (5,132 bytes), `ChromaticAberrationCalculation` (4,912 bytes), `ScaleCalculationY` (3,808 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| Ip/ImgProcess.c | certain | 5 | `800e6240`–`800e732c` | [funzioni-01](funzioni-01.md) |
| Between Ip/ImgProcess.c and Ip/ApsJpegUserData.c | deduced | 1 | `800e76bc`–`800e76bc` | [funzioni-01](funzioni-01.md) |
| Ip/ApsJpegUserData.c | certain | 5 | `800e7728`–`800e7a4c` | [funzioni-01](funzioni-01.md) |
| Between Ip/ApsJpegUserData.c and Ip/Drc.c | deduced | 6 | `800e7abc`–`800e81dc` | [funzioni-01](funzioni-01.md) |
| Ip/Drc.c | certain | 13 | `800e83b8`–`800e9f20` | [funzioni-01](funzioni-01.md) |
| Between Ip/Drc.c and Ip/LrmeFilter.c | deduced | 4 | `800ea134`–`800ea68c` | [funzioni-01](funzioni-01.md) |
| Ip/LrmeFilter.c | certain | 1 | `800eca80`–`800eca80` | [funzioni-01](funzioni-01.md) |
| Between Ip/LrmeFilter.c and Ip/Ldc.c | deduced | 3 | `800ed344`–`800ed438` | [funzioni-01](funzioni-01.md) |
| Ip/Ldc.c | certain | 1 | `800ed440`–`800ed440` | [funzioni-01](funzioni-01.md) |
| Between Ip/Ldc.c and Ip/Cmp.c | deduced | 1 | `800ed7e8`–`800ed7e8` | [funzioni-01](funzioni-01.md) |
| Ip/Cmp.c | certain | 11 | `800ed8d4`–`800ee3bc` | [funzioni-01](funzioni-01.md) |
| Between Ip/Cmp.c and Ip/Lsc.c | deduced | 20 | `800ee594`–`800f18bc` | [funzioni-01](funzioni-01.md) |
| Ip/Lsc.c | certain | 11 | `800f1924`–`800f32b0` | [funzioni-01](funzioni-01.md) |
| Between Ip/Lsc.c and Ip/IpDebug.c | deduced | 4 | `800f3850`–`800f3880` | [funzioni-01](funzioni-01.md) |
| Ip/IpDebug.c | certain | 1 | `800f3890`–`800f3890` | [funzioni-01](funzioni-01.md) |
| Between Ip/IpDebug.c and Ip/Awb.c | deduced | 6 | `800f38d4`–`800f44dc` | [funzioni-01](funzioni-01.md) |
| Ip/Awb.c | certain | 1 | `800f4678`–`800f4678` | [funzioni-01](funzioni-01.md) |
| Between Ip/Awb.c and Ip/StabilizerC10.c | deduced | 11 | `800f4a84`–`800f5444` | [funzioni-01](funzioni-01.md) |
| Ip/StabilizerC10.c | certain | 16 | `800f5518`–`800f8fd8` | [funzioni-01](funzioni-01.md) |
| Between Ip/StabilizerC10.c and Ip/BrcFilter.c | deduced | 2 | `800f938c`–`800f93b4` | [funzioni-01](funzioni-01.md) |
| Ip/BrcFilter.c | certain | 1 | `800f9418`–`800f9418` | [funzioni-01](funzioni-01.md) |
| Between Ip/BrcFilter.c and Os/Path/Ldc/LdcTrans.c | deduced | 5 | `800f9e28`–`800f9f70` | [funzioni-01](funzioni-01.md) |
| Os/Path/Ldc/LdcTrans.c | certain | 4 | `80108a7c`–`8010c21c` | [funzioni-01](funzioni-01.md) |
| Between Os/Path/Ldc/LdcTrans.c and Os/Path/ImageProcess.c | deduced | 4 | `8010c4b8`–`8010dfbc` | [funzioni-01](funzioni-01.md) |
| Os/Path/ImageProcess.c | certain | 4 | `8010e080`–`8010e52c` | [funzioni-01](funzioni-01.md) |
| Between Os/Path/ImageProcess.c and Os/Path/Convert/ConvertPath.c | deduced | 19 | `8010e560`–`8010ff54` | [funzioni-01](funzioni-01.md) |
| Os/Path/Convert/ConvertPath.c | certain | 1 | `80110238`–`80110238` | [funzioni-01](funzioni-01.md) |
| Between Os/Path/Convert/ConvertPath.c and Os/Path/Jpeg.c | deduced | 24 | `801132b4`–`8011450c` | [funzioni-01](funzioni-01.md) |
| Os/Path/Jpeg.c | certain | 1 | `80114578`–`80114578` | [funzioni-01](funzioni-01.md) |
| Between Os/Path/Jpeg.c and Os/Path/ConvertHQ/FlowCalculations.c | deduced | 47 | `801146e8`–`80115cf4` | [funzioni-01](funzioni-01.md) |
| Os/Path/ConvertHQ/FlowCalculations.c | certain | 2 | `80115da0`–`801171ac` | [funzioni-01](funzioni-01.md) |
| Between Os/Path/ConvertHQ/FlowCalculations.c and Os/Path/Ldc.c | deduced | 8 | `801173e0`–`80118244` | [funzioni-01](funzioni-01.md) |
| Os/Path/Ldc.c | certain | 3 | `80118350`–`80118440` | [funzioni-01](funzioni-01.md) |
| Os/Path/Rotate/RotatePath.c | certain | 2 | `801187ac`–`80118ba4` | [funzioni-01](funzioni-01.md) |
| Between Os/Path/Rotate/RotatePath.c and Os/Path/Statistics/StatisticsPath.c | deduced | 9 | `80118bd4`–`8011976c` | [funzioni-01](funzioni-01.md) |
| Os/Path/Statistics/StatisticsPath.c | certain | 25 | `8011985c`–`8011ba8c` | [funzioni-01](funzioni-01.md) |
| Between Os/Path/Statistics/StatisticsPath.c and Os/Path/Statistics.c | deduced | 10 | `8011baf8`–`8011e250` | [funzioni-01](funzioni-01.md) |
| Os/Path/Statistics.c | certain | 25 | `8011e484`–`8011f0d8` | [funzioni-01](funzioni-01.md) |
| Between Os/Path/Statistics.c and Os/Path/Jpeg/JpegPath.c | deduced | 5 | `8011f478`–`8011f548` | [funzioni-01](funzioni-01.md) |
| Os/Path/Jpeg/JpegPath.c | certain | 11 | `8011f550`–`80120ad4` | [funzioni-01](funzioni-01.md) |
| Between Os/Path/Jpeg/JpegPath.c and Os/Path/Lrme.c | deduced | 1 | `801214c0`–`801214c0` | [funzioni-01](funzioni-01.md) |
| Os/Path/Lrme.c | certain | 1 | `801214cc`–`801214cc` | [funzioni-01](funzioni-01.md) |
| Between Os/Path/Lrme.c and Os/Path/Scale/ImageConfigC10.c | deduced | 6 | `8012176c`–`80121fc0` | [funzioni-01](funzioni-01.md) |
| Os/Path/Scale/ImageConfigC10.c | certain | 6 | `801220c0`–`80126bbc` | [funzioni-01](funzioni-01.md) |
| Between Os/Path/Scale/ImageConfigC10.c and Os/Path/Create.c | deduced | 29 | `80128798`–`80129f78` | [funzioni-01](funzioni-01.md) |
| Os/Path/Create.c | certain | 2 | `80129f90`–`8012a0e8` | [funzioni-01](funzioni-01.md) |
| Between Os/Path/Create.c and Os/Path/Scale.c | deduced | 11 | `8012a19c`–`8012b410` | [funzioni-01](funzioni-01.md) |
| Os/Path/Scale.c | certain | 18 | `8012b4dc`–`8012bc34` | [funzioni-02](funzioni-02.md) |
| Between Os/Path/Scale.c and Os/Path/Init.c | deduced | 6 | `8012c0c0`–`8012c384` | [funzioni-02](funzioni-02.md) |
| Os/Path/Init.c | certain | 1 | `8012c424`–`8012c424` | [funzioni-02](funzioni-02.md) |
| Between Os/Path/Init.c and Os/Path/Scale/ScalePath.c | deduced | 1 | `8012c660`–`8012c660` | [funzioni-02](funzioni-02.md) |
| Os/Path/Scale/ScalePath.c | certain | 1 | `8012c8e0`–`8012c8e0` | [funzioni-02](funzioni-02.md) |
| Between Os/Path/Scale/ScalePath.c and Os/Path/Ldc/LdcPath.c | deduced | 9 | `8012c94c`–`8012df08` | [funzioni-02](funzioni-02.md) |
| Os/Path/Ldc/LdcPath.c | certain | 8 | `8012dff0`–`8012e60c` | [funzioni-02](funzioni-02.md) |
| Between Os/Path/Ldc/LdcPath.c and Os/Path/Jpeg/JpegVlc.c | deduced | 9 | `8012e698`–`8012f5ec` | [funzioni-02](funzioni-02.md) |
| Os/Path/Jpeg/JpegVlc.c | certain | 4 | `8012f61c`–`8013043c` | [funzioni-02](funzioni-02.md) |
| Between Os/Path/Jpeg/JpegVlc.c and Os/Path/ConvertHQ/ConvertPathHQ.c | deduced | 17 | `8013058c`–`801315f8` | [funzioni-02](funzioni-02.md) |
| Os/Path/ConvertHQ/ConvertPathHQ.c | certain | 21 | `80131880`–`80135800` | [funzioni-02](funzioni-02.md) |
| Between Os/Path/ConvertHQ/ConvertPathHQ.c and Os/Sensor/Driver/ConfigSensorC10.c | deduced | 7 | `801358b4`–`8013bea0` | [funzioni-02](funzioni-02.md) |
| Os/Effect/PipHwRender.c | certain | 2 | `80155cd8`–`801561d0` | [funzioni-02](funzioni-02.md) |
| Between Os/Effect/PipHwRender.c and Os/Effect/PipSwRender.c | deduced | 5 | `80156cd8`–`80158428` | [funzioni-02](funzioni-02.md) |
| Os/Effect/PipSwRender.c | certain | 1 | `801584a0`–`801584a0` | [funzioni-02](funzioni-02.md) |
| Between Os/Effect/PipSwRender.c and Os/Effect/PipData.c | deduced | 10 | `801588a4`–`80158e14` | [funzioni-02](funzioni-02.md) |
| Os/Effect/PipData.c | certain | 36 | `80158ea8`–`8015ae78` | [funzioni-02](funzioni-02.md) |
| Between Os/Effect/PipData.c and Os/Dcf/Utils.c | deduced | 1 | `8015afc4`–`8015afc4` | [funzioni-02](funzioni-02.md) |
| Ip/CA\_Calibration/CA\_apifunc.cc | certain | 1 | `80253e40`–`80253e40` | [funzioni-02](funzioni-02.md) |
| Between Ip/CA\_Calibration/CA\_apifunc.cc and Ip/CA\_Calibration/CA\_memory.cc | deduced | 26 | `80253f3c`–`80257914` | [funzioni-02](funzioni-02.md) |
| Ip/CA\_Calibration/CA\_memory.cc | certain | 4 | `80257998`–`80257bac` | [funzioni-02](funzioni-02.md) |
| Between Ip/CA\_Calibration/CA\_memory.cc and Ip/CA\_Calibration/CA\_fit\_model.cc | deduced | 1 | `80257c38`–`80257c38` | [funzioni-02](funzioni-02.md) |
| Ip/CA\_Calibration/CA\_fit\_model.cc | certain | 2 | `80257fd8`–`80258144` | [funzioni-02](funzioni-02.md) |
| Between Ip/CA\_Calibration/CA\_fit\_model.cc and Ip/CA\_Calibration/CA\_lin\_eq\_sol.cc | deduced | 2 | `802581b4`–`8025847c` | [funzioni-02](funzioni-02.md) |
| Ip/CA\_Calibration/CA\_lin\_eq\_sol.cc | certain | 2 | `80258758`–`80258bd0` | [funzioni-02](funzioni-02.md) |
| Between Ip/CA\_Calibration/CA\_lin\_eq\_sol.cc and Os/Avf/avidec.c | deduced | 4 | `80259060`–`80259c44` | [funzioni-02](funzioni-02.md) |
