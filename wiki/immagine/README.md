# Pipeline immagine

[Inizio](../README.md)

I blocchi hardware che trasformano i dati del sensore in immagine: gamma, colore, rumore, scala, rotazione, distorsione, JPEG.

**588 funzioni**, 305 KB di codice.

## Funzioni più richiamate

`PathCreate` (67), `PathDestroy` (65), `PathSubmit` (63), `PathGo` (57), `PathWait` (57), `PathSetImageProcessing` (34), `PipGetLayerById` (34), `PathImageProcessingCreate` (27), `PathSetImageProcConf` (24), `PathSetScale` (17), `PathSetBufferById` (17), `ApsCmpGetScaleFactor` (14)

## Funzioni più grandi

`Go` (12.412 byte), `DrcProcessImage` (9.204 byte), `LensShadingCalculation` (8.320 byte), `ScaleCalculation` (7.132 byte), `Go` (7.128 byte), `Stabilize` (7.068 byte), `LdcDfTranslatorCaller` (6.928 byte), `LdcDfTranslatorVertical` (6.696 byte), `ThrInternalGo` (6.668 byte), `CalcRegistersByGeometry` (5.132 byte), `ChromaticAberrationCalculation` (4.912 byte), `ScaleCalculationY` (3.808 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Ip/ImgProcess.c | file certo | 5 | `800e6240`–`800e732c` | [funzioni-01](funzioni-01.md) |
| Tra Ip/ImgProcess.c e Ip/ApsJpegUserData.c | dedotto | 1 | `800e76bc`–`800e76bc` | [funzioni-01](funzioni-01.md) |
| Ip/ApsJpegUserData.c | file certo | 5 | `800e7728`–`800e7a4c` | [funzioni-01](funzioni-01.md) |
| Tra Ip/ApsJpegUserData.c e Ip/Drc.c | dedotto | 6 | `800e7abc`–`800e81dc` | [funzioni-01](funzioni-01.md) |
| Ip/Drc.c | file certo | 13 | `800e83b8`–`800e9f20` | [funzioni-01](funzioni-01.md) |
| Tra Ip/Drc.c e Ip/LrmeFilter.c | dedotto | 4 | `800ea134`–`800ea68c` | [funzioni-01](funzioni-01.md) |
| Ip/LrmeFilter.c | file certo | 1 | `800eca80`–`800eca80` | [funzioni-01](funzioni-01.md) |
| Tra Ip/LrmeFilter.c e Ip/Ldc.c | dedotto | 3 | `800ed344`–`800ed438` | [funzioni-01](funzioni-01.md) |
| Ip/Ldc.c | file certo | 1 | `800ed440`–`800ed440` | [funzioni-01](funzioni-01.md) |
| Tra Ip/Ldc.c e Ip/Cmp.c | dedotto | 1 | `800ed7e8`–`800ed7e8` | [funzioni-01](funzioni-01.md) |
| Ip/Cmp.c | file certo | 11 | `800ed8d4`–`800ee3bc` | [funzioni-01](funzioni-01.md) |
| Tra Ip/Cmp.c e Ip/Lsc.c | dedotto | 20 | `800ee594`–`800f18bc` | [funzioni-01](funzioni-01.md) |
| Ip/Lsc.c | file certo | 11 | `800f1924`–`800f32b0` | [funzioni-01](funzioni-01.md) |
| Tra Ip/Lsc.c e Ip/IpDebug.c | dedotto | 4 | `800f3850`–`800f3880` | [funzioni-01](funzioni-01.md) |
| Ip/IpDebug.c | file certo | 1 | `800f3890`–`800f3890` | [funzioni-01](funzioni-01.md) |
| Tra Ip/IpDebug.c e Ip/Awb.c | dedotto | 6 | `800f38d4`–`800f44dc` | [funzioni-01](funzioni-01.md) |
| Ip/Awb.c | file certo | 1 | `800f4678`–`800f4678` | [funzioni-01](funzioni-01.md) |
| Tra Ip/Awb.c e Ip/StabilizerC10.c | dedotto | 11 | `800f4a84`–`800f5444` | [funzioni-01](funzioni-01.md) |
| Ip/StabilizerC10.c | file certo | 16 | `800f5518`–`800f8fd8` | [funzioni-01](funzioni-01.md) |
| Tra Ip/StabilizerC10.c e Ip/BrcFilter.c | dedotto | 2 | `800f938c`–`800f93b4` | [funzioni-01](funzioni-01.md) |
| Ip/BrcFilter.c | file certo | 1 | `800f9418`–`800f9418` | [funzioni-01](funzioni-01.md) |
| Tra Ip/BrcFilter.c e Os/Path/Ldc/LdcTrans.c | dedotto | 5 | `800f9e28`–`800f9f70` | [funzioni-01](funzioni-01.md) |
| Os/Path/Ldc/LdcTrans.c | file certo | 4 | `80108a7c`–`8010c21c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Path/Ldc/LdcTrans.c e Os/Path/ImageProcess.c | dedotto | 4 | `8010c4b8`–`8010dfbc` | [funzioni-01](funzioni-01.md) |
| Os/Path/ImageProcess.c | file certo | 4 | `8010e080`–`8010e52c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Path/ImageProcess.c e Os/Path/Convert/ConvertPath.c | dedotto | 19 | `8010e560`–`8010ff54` | [funzioni-01](funzioni-01.md) |
| Os/Path/Convert/ConvertPath.c | file certo | 1 | `80110238`–`80110238` | [funzioni-01](funzioni-01.md) |
| Tra Os/Path/Convert/ConvertPath.c e Os/Path/Jpeg.c | dedotto | 24 | `801132b4`–`8011450c` | [funzioni-01](funzioni-01.md) |
| Os/Path/Jpeg.c | file certo | 1 | `80114578`–`80114578` | [funzioni-01](funzioni-01.md) |
| Tra Os/Path/Jpeg.c e Os/Path/ConvertHQ/FlowCalculations.c | dedotto | 47 | `801146e8`–`80115cf4` | [funzioni-01](funzioni-01.md) |
| Os/Path/ConvertHQ/FlowCalculations.c | file certo | 2 | `80115da0`–`801171ac` | [funzioni-01](funzioni-01.md) |
| Tra Os/Path/ConvertHQ/FlowCalculations.c e Os/Path/Ldc.c | dedotto | 8 | `801173e0`–`80118244` | [funzioni-01](funzioni-01.md) |
| Os/Path/Ldc.c | file certo | 3 | `80118350`–`80118440` | [funzioni-01](funzioni-01.md) |
| Os/Path/Rotate/RotatePath.c | file certo | 2 | `801187ac`–`80118ba4` | [funzioni-01](funzioni-01.md) |
| Tra Os/Path/Rotate/RotatePath.c e Os/Path/Statistics/StatisticsPath.c | dedotto | 9 | `80118bd4`–`8011976c` | [funzioni-01](funzioni-01.md) |
| Os/Path/Statistics/StatisticsPath.c | file certo | 25 | `8011985c`–`8011ba8c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Path/Statistics/StatisticsPath.c e Os/Path/Statistics.c | dedotto | 10 | `8011baf8`–`8011e250` | [funzioni-01](funzioni-01.md) |
| Os/Path/Statistics.c | file certo | 25 | `8011e484`–`8011f0d8` | [funzioni-01](funzioni-01.md) |
| Tra Os/Path/Statistics.c e Os/Path/Jpeg/JpegPath.c | dedotto | 5 | `8011f478`–`8011f548` | [funzioni-01](funzioni-01.md) |
| Os/Path/Jpeg/JpegPath.c | file certo | 11 | `8011f550`–`80120ad4` | [funzioni-01](funzioni-01.md) |
| Tra Os/Path/Jpeg/JpegPath.c e Os/Path/Lrme.c | dedotto | 1 | `801214c0`–`801214c0` | [funzioni-01](funzioni-01.md) |
| Os/Path/Lrme.c | file certo | 1 | `801214cc`–`801214cc` | [funzioni-01](funzioni-01.md) |
| Tra Os/Path/Lrme.c e Os/Path/Scale/ImageConfigC10.c | dedotto | 6 | `8012176c`–`80121fc0` | [funzioni-01](funzioni-01.md) |
| Os/Path/Scale/ImageConfigC10.c | file certo | 6 | `801220c0`–`80126bbc` | [funzioni-01](funzioni-01.md) |
| Tra Os/Path/Scale/ImageConfigC10.c e Os/Path/Create.c | dedotto | 29 | `80128798`–`80129f78` | [funzioni-01](funzioni-01.md) |
| Os/Path/Create.c | file certo | 2 | `80129f90`–`8012a0e8` | [funzioni-01](funzioni-01.md) |
| Tra Os/Path/Create.c e Os/Path/Scale.c | dedotto | 11 | `8012a19c`–`8012b410` | [funzioni-01](funzioni-01.md) |
| Os/Path/Scale.c | file certo | 18 | `8012b4dc`–`8012bc34` | [funzioni-02](funzioni-02.md) |
| Tra Os/Path/Scale.c e Os/Path/Init.c | dedotto | 6 | `8012c0c0`–`8012c384` | [funzioni-02](funzioni-02.md) |
| Os/Path/Init.c | file certo | 1 | `8012c424`–`8012c424` | [funzioni-02](funzioni-02.md) |
| Tra Os/Path/Init.c e Os/Path/Scale/ScalePath.c | dedotto | 1 | `8012c660`–`8012c660` | [funzioni-02](funzioni-02.md) |
| Os/Path/Scale/ScalePath.c | file certo | 1 | `8012c8e0`–`8012c8e0` | [funzioni-02](funzioni-02.md) |
| Tra Os/Path/Scale/ScalePath.c e Os/Path/Ldc/LdcPath.c | dedotto | 9 | `8012c94c`–`8012df08` | [funzioni-02](funzioni-02.md) |
| Os/Path/Ldc/LdcPath.c | file certo | 8 | `8012dff0`–`8012e60c` | [funzioni-02](funzioni-02.md) |
| Tra Os/Path/Ldc/LdcPath.c e Os/Path/Jpeg/JpegVlc.c | dedotto | 9 | `8012e698`–`8012f5ec` | [funzioni-02](funzioni-02.md) |
| Os/Path/Jpeg/JpegVlc.c | file certo | 4 | `8012f61c`–`8013043c` | [funzioni-02](funzioni-02.md) |
| Tra Os/Path/Jpeg/JpegVlc.c e Os/Path/ConvertHQ/ConvertPathHQ.c | dedotto | 17 | `8013058c`–`801315f8` | [funzioni-02](funzioni-02.md) |
| Os/Path/ConvertHQ/ConvertPathHQ.c | file certo | 21 | `80131880`–`80135800` | [funzioni-02](funzioni-02.md) |
| Tra Os/Path/ConvertHQ/ConvertPathHQ.c e Os/Sensor/Driver/ConfigSensorC10.c | dedotto | 7 | `801358b4`–`8013bea0` | [funzioni-02](funzioni-02.md) |
| Os/Effect/PipHwRender.c | file certo | 2 | `80155cd8`–`801561d0` | [funzioni-02](funzioni-02.md) |
| Tra Os/Effect/PipHwRender.c e Os/Effect/PipSwRender.c | dedotto | 5 | `80156cd8`–`80158428` | [funzioni-02](funzioni-02.md) |
| Os/Effect/PipSwRender.c | file certo | 1 | `801584a0`–`801584a0` | [funzioni-02](funzioni-02.md) |
| Tra Os/Effect/PipSwRender.c e Os/Effect/PipData.c | dedotto | 10 | `801588a4`–`80158e14` | [funzioni-02](funzioni-02.md) |
| Os/Effect/PipData.c | file certo | 36 | `80158ea8`–`8015ae78` | [funzioni-02](funzioni-02.md) |
| Tra Os/Effect/PipData.c e Os/Dcf/Utils.c | dedotto | 1 | `8015afc4`–`8015afc4` | [funzioni-02](funzioni-02.md) |
| Ip/CA\_Calibration/CA\_apifunc.cc | file certo | 1 | `80253e40`–`80253e40` | [funzioni-02](funzioni-02.md) |
| Tra Ip/CA\_Calibration/CA\_apifunc.cc e Ip/CA\_Calibration/CA\_memory.cc | dedotto | 26 | `80253f3c`–`80257914` | [funzioni-02](funzioni-02.md) |
| Ip/CA\_Calibration/CA\_memory.cc | file certo | 4 | `80257998`–`80257bac` | [funzioni-02](funzioni-02.md) |
| Tra Ip/CA\_Calibration/CA\_memory.cc e Ip/CA\_Calibration/CA\_fit\_model.cc | dedotto | 1 | `80257c38`–`80257c38` | [funzioni-02](funzioni-02.md) |
| Ip/CA\_Calibration/CA\_fit\_model.cc | file certo | 2 | `80257fd8`–`80258144` | [funzioni-02](funzioni-02.md) |
| Tra Ip/CA\_Calibration/CA\_fit\_model.cc e Ip/CA\_Calibration/CA\_lin\_eq\_sol.cc | dedotto | 2 | `802581b4`–`8025847c` | [funzioni-02](funzioni-02.md) |
| Ip/CA\_Calibration/CA\_lin\_eq\_sol.cc | file certo | 2 | `80258758`–`80258bd0` | [funzioni-02](funzioni-02.md) |
| Tra Ip/CA\_Calibration/CA\_lin\_eq\_sol.cc e Os/Avf/avidec.c | dedotto | 4 | `80259060`–`80259c44` | [funzioni-02](funzioni-02.md) |
