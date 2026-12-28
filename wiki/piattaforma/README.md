# Servizi della piattaforma Zoran

[Inizio](../README.md)

Lo strato `Zcam/`: funzioni `I43_…` (interfaccia pubblica), `App…` (comandi) e server di anteprima, scatto e riproduzione.

**1.509 funzioni**, 354 KB di codice.

## Funzioni studiate a mano

| Funzione | Cosa fa | Pagina |
|---|---|---|
| `AppConvertGammaLut` | Converte una curva di tono nel formato del processore | [funzioni-04](funzioni-04.md) |

## Funzioni più richiamate

`HostPostMessage` (143), `I43_SetParam` (132), `AppMediaGetCurrentHandle` (114), `DirectFsFileClose` (113), `I43_SetGPIOEx` (104), `DirectFsFileOpen` (104), `AppMediaGetCurrentIdFunc` (102), `DirectPoolFreeEx` (90), `I43_SetMemLocationPtr` (86), `DirectPoolAllocEx` (85), `I43_SendHCEMessage` (85), `ApsPipePost` (77)

## Funzioni più grandi

`AppSetParamLong` (9.956 byte), `StillPreviewMain` (8.568 byte), `StillOnSetImageProcessing` (4.992 byte), `AppGetParamLong` (4.716 byte), `ApsRotateYUV422Image` (3.896 byte), `ApsDefPixFix` (3.372 byte), `StillServer` (3.292 byte), `EditImageSave` (3.288 byte), `AppFoFileCopy` (2.864 byte), `AppSetMode` (2.784 byte), `ConvertImgProcStructToPathParam` (2.768 byte), `StretchBltImage` (2.652 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Zcam/Zprimary/Commands/AppGeneralPrimary.c | file certo | 1 | `8004aca4`–`8004aca4` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zprimary/Commands/AppGeneralPrimary.c e Zcam/Zprimary/Commands/HceDirectPrimary.c | dedotto | 24 | `8004af2c`–`8004b7bc` | [funzioni-01](funzioni-01.md) |
| Zcam/Zprimary/Commands/HceDirectPrimary.c | file certo | 23 | `8004b8e4`–`8004c164` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zprimary/Commands/HceDirectPrimary.c e Zcam/Zprimary/Commands/AppParam.c | dedotto | 4 | `8004c304`–`8004c38c` | [funzioni-01](funzioni-01.md) |
| Zcam/Zprimary/Commands/AppParam.c | file certo | 6 | `8004c3ac`–`80050674` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zprimary/Commands/AppParam.c e Zcam/Zprimary/Commands/AppMediaPrimary.c | dedotto | 3 | `80050c04`–`80050d0c` | [funzioni-01](funzioni-01.md) |
| Zcam/Zprimary/Commands/AppMediaPrimary.c | file certo | 1 | `80050ebc`–`80050ebc` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zprimary/Commands/AppMediaPrimary.c e Zcam/Zprimary/Commands/AppPrimary.c | dedotto | 30 | `80050f8c`–`80051724` | [funzioni-01](funzioni-01.md) |
| Zcam/Zprimary/Commands/AppPrimary.c | file certo | 5 | `8005178c`–`80051b7c` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zprimary/Commands/AppPrimary.c e Os/Z2c/Z2cHW.c | dedotto | 5 | `80051bac`–`80051fc4` | [funzioni-01](funzioni-01.md) |
| Comandi fuoco (AppAf) | dedotto | 9 | `8015fa08`–`8015fd14` | [funzioni-01](funzioni-01.md) |
| Zcam/Services/Button/Adc.c | file certo | 1 | `8015ff78`–`8015ff78` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Services/Button/Adc.c e Zcam/Services/Pipe/ApsPipe.c | dedotto | 5 | `801601f0`–`801602d0` | [funzioni-01](funzioni-01.md) |
| Zcam/Services/Pipe/ApsPipe.c | file certo | 5 | `801602e0`–`801605e4` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Services/Pipe/ApsPipe.c e Zcam/Services/Ip/ApsIpMisc.c | dedotto | 13 | `80160684`–`801614c4` | [funzioni-01](funzioni-01.md) |
| Zcam/Services/Ip/ApsIpMisc.c | file certo | 1 | `80161598`–`80161598` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Services/Ip/ApsIpMisc.c e Zcam/Api/ApiInit.c | dedotto | 1 | `801617a4`–`801617a4` | [funzioni-01](funzioni-01.md) |
| Zcam/Api/ApiInit.c | file certo | 14 | `801617c0`–`80161eb8` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Api/ApiInit.c e Zcam/Services/Wav/ApsWav.c | dedotto | 8 | `80161f90`–`80162268` | [funzioni-01](funzioni-01.md) |
| Zcam/Services/Wav/ApsWav.c | file certo | 39 | `80162274`–`80165784` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Services/Wav/ApsWav.c e Zcam/Commands/AppOsd.c | dedotto | 12 | `8016591c`–`80165d60` | [funzioni-01](funzioni-01.md) |
| Zcam/Commands/AppOsd.c | file certo | 4 | `80165ed0`–`801661f8` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Commands/AppOsd.c e Zcam/Commands/AppImageProcessing.c | dedotto | 33 | `801662f4`–`80167d44` | [funzioni-01](funzioni-01.md) |
| Zcam/Commands/AppImageProcessing.c | file certo | 37 | `80167f20`–`801698c4` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Commands/AppImageProcessing.c e Zcam/Servers/Browse/Image/EditImage.c | dedotto | 2 | `80169958`–`801699bc` | [funzioni-01](funzioni-01.md) |
| Zcam/Servers/Browse/Image/EditImage.c | file certo | 15 | `80169abc`–`8016c30c` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Servers/Browse/Image/EditImage.c e Zcam/Servers/Browse/Common/BrowseCommon.c | dedotto | 23 | `8016c69c`–`8016cde4` | [funzioni-01](funzioni-01.md) |
| Zcam/Servers/Browse/Common/BrowseCommon.c | file certo | 1 | `8016cecc`–`8016cecc` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Servers/Browse/Common/BrowseCommon.c e Zcam/Api/ApiSensor.c | dedotto | 32 | `8016cf44`–`8016e464` | [funzioni-01](funzioni-01.md) |
| Zcam/Api/ApiSensor.c | file certo | 16 | `8016e48c`–`8016e7fc` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Api/ApiSensor.c e Zcam/Servers/Browse/Index/Index.c | dedotto | 4 | `8016e8b8`–`8016ea64` | [funzioni-01](funzioni-01.md) |
| Zcam/Servers/Browse/Index/Index.c | file certo | 10 | `8016eb4c`–`80170520` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Servers/Browse/Index/Index.c e Zcam/Api/ApiPreCapt.c | dedotto | 14 | `8017060c`–`80170ca0` | [funzioni-02](funzioni-02.md) |
| Zcam/Api/ApiPreCapt.c | file certo | 5 | `80170cec`–`80170dc0` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Api/ApiPreCapt.c e Zcam/Api/ApiGraphic.c | dedotto | 14 | `80170e3c`–`8017102c` | [funzioni-02](funzioni-02.md) |
| Zcam/Api/ApiGraphic.c | file certo | 1 | `80171074`–`80171074` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Api/ApiGraphic.c e Zcam/Commands/AppStatistics.c | dedotto | 15 | `80171110`–`80171424` | [funzioni-02](funzioni-02.md) |
| Zcam/Commands/AppStatistics.c | file certo | 2 | `8017147c`–`80171508` | [funzioni-02](funzioni-02.md) |
| Zcam/Services/Ip/ApsFlip.c | file certo | 2 | `801716a4`–`80171b28` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Services/Ip/ApsFlip.c e Zcam/Servers/Still/Preview/PreviewInit.c | dedotto | 14 | `80171d2c`–`80172030` | [funzioni-02](funzioni-02.md) |
| Zcam/Servers/Still/Preview/PreviewInit.c | file certo | 1 | `80172058`–`80172058` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Servers/Still/Preview/PreviewInit.c e Zcam/Servers/Browse/Aaa/BrowseAaa.c | dedotto | 6 | `80172410`–`801724b8` | [funzioni-02](funzioni-02.md) |
| Zcam/Servers/Browse/Aaa/BrowseAaa.c | file certo | 1 | `801724ec`–`801724ec` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Servers/Browse/Aaa/BrowseAaa.c e Zcam/Commands/AppCs.c | dedotto | 3 | `80172624`–`80172710` | [funzioni-02](funzioni-02.md) |
| Zcam/Commands/AppCs.c | file certo | 5 | `80172728`–`80172cb4` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Commands/AppCs.c e Zcam/Servers/Browse/BrowseServer.c | dedotto | 17 | `80172d5c`–`801737d0` | [funzioni-02](funzioni-02.md) |
| Zcam/Servers/Browse/BrowseServer.c | file certo | 17 | `80173810`–`80174dfc` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Servers/Browse/BrowseServer.c e Zcam/Api/ApiOsd.c | dedotto | 32 | `80175050`–`80175f70` | [funzioni-02](funzioni-02.md) |
| Zcam/Api/ApiOsd.c | file certo | 4 | `80175fa0`–`801760c8` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Api/ApiOsd.c e Zcam/Commands/AppSensor.c | dedotto | 15 | `801761a8`–`8017702c` | [funzioni-02](funzioni-02.md) |
| Zcam/Commands/AppSensor.c | file certo | 16 | `80177060`–`80177c18` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Commands/AppSensor.c e Zcam/Algorithms/Hist/Hist.c | dedotto | 6 | `80177cb0`–`80177d94` | [funzioni-02](funzioni-02.md) |
| Zcam/Algorithms/Hist/Hist.c | file certo | 5 | `80177d9c`–`80177ed4` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Algorithms/Hist/Hist.c e Zcam/Commands/HceDirect.c | dedotto | 16 | `80177fb8`–`80179304` | [funzioni-02](funzioni-02.md) |
| Zcam/Commands/HceDirect.c | file certo | 157 | `8017933c`–`801802b8` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Commands/HceDirect.c e Zcam/Services/Ip/ApsRotate.c | dedotto | 10 | `8018042c`–`8018077c` | [funzioni-02](funzioni-02.md) |
| Zcam/Services/Ip/ApsRotate.c | file certo | 2 | `801807f0`–`80180a5c` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Services/Ip/ApsRotate.c e Zcam/Commands/AppEmulationParams.c | dedotto | 6 | `80181068`–`801820b8` | [funzioni-02](funzioni-02.md) |
| Zcam/Commands/AppEmulationParams.c | file certo | 1 | `801820d4`–`801820d4` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Commands/AppEmulationParams.c e Zcam/Api/ApiGeneral.c | dedotto | 12 | `80182154`–`801823d4` | [funzioni-02](funzioni-02.md) |
| Zcam/Api/ApiGeneral.c | file certo | 24 | `80182400`–`80182bc4` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Api/ApiGeneral.c e Zcam/Commands/AppDcf.c | dedotto | 8 | `80182c30`–`80182d44` | [funzioni-03](funzioni-03.md) |
| Zcam/Commands/AppDcf.c | file certo | 32 | `80182d5c`–`8018593c` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Commands/AppDcf.c e Zcam/Services/DirectMovie/ApsAvAudio.c | dedotto | 4 | `80185a3c`–`80185b74` | [funzioni-03](funzioni-03.md) |
| Audio in riproduzione | dedotto | 1 | `80186afc`–`80186afc` | [funzioni-03](funzioni-03.md) |
| Zcam/Servers/Browse/Audio/Audio.c | file certo | 4 | `80186b04`–`80186f90` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Servers/Browse/Audio/Audio.c e Zcam/Algorithms/Ae/Ae.c | dedotto | 17 | `8018712c`–`801879c8` | [funzioni-03](funzioni-03.md) |
| Zcam/Algorithms/Ae/Ae.c | file certo | 6 | `801879d0`–`80188138` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Algorithms/Ae/Ae.c e Zcam/Commands/AppIndex.c | dedotto | 16 | `801881a0`–`80188494` | [funzioni-03](funzioni-03.md) |
| Zcam/Commands/AppIndex.c | file certo | 1 | `801884ac`–`801884ac` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Commands/AppIndex.c e Zcam/Api/ApiMedia.c | dedotto | 26 | `80188538`–`80188c08` | [funzioni-03](funzioni-03.md) |
| Zcam/Api/ApiMedia.c | file certo | 15 | `80188c48`–`80189210` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Api/ApiMedia.c e Zcam/Commands/AppFo.c | dedotto | 2 | `801892e8`–`80189314` | [funzioni-03](funzioni-03.md) |
| Zcam/Commands/AppFo.c | file certo | 10 | `80189340`–`8018ac1c` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Commands/AppFo.c e Zcam/Commands/AppGraphic.c | dedotto | 10 | `8018ad14`–`8018b5d4` | [funzioni-03](funzioni-03.md) |
| Zcam/Commands/AppGraphic.c | file certo | 16 | `8018b6f4`–`8018c834` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Commands/AppGraphic.c e Zcam/Services/File/ApsLoadObject.c | dedotto | 27 | `8018c980`–`8018dac0` | [funzioni-03](funzioni-03.md) |
| Zcam/Services/File/ApsLoadObject.c | file certo | 5 | `8018dadc`–`8018e4ec` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Services/File/ApsLoadObject.c e Zcam/Services/Ip/ApsDefPix.c | dedotto | 5 | `8018e78c`–`8018e994` | [funzioni-03](funzioni-03.md) |
| Zcam/Services/Ip/ApsDefPix.c | file certo | 10 | `8018ecd8`–`80190cd4` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Services/Ip/ApsDefPix.c e Zcam/Servers/Browse/Image/Image.c | dedotto | 4 | `80190d24`–`80190ebc` | [funzioni-03](funzioni-03.md) |
| Zcam/Servers/Browse/Image/Image.c | file certo | 16 | `80190ee4`–`801925b8` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Servers/Browse/Image/Image.c e Zcam/Commands/AppRsrc.c | dedotto | 9 | `80192ae0`–`80192bcc` | [funzioni-03](funzioni-03.md) |
| Zcam/Commands/AppRsrc.c | file certo | 6 | `80192be8`–`801935ac` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Commands/AppRsrc.c e Zcam/Servers/Still/Preview/StillPreview.c | dedotto | 2 | `80193794`–`801937a0` | [funzioni-03](funzioni-03.md) |
| Zcam/Servers/Still/Preview/StillPreview.c | file certo | 38 | `80193a0c`–`80197630` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Servers/Still/Preview/StillPreview.c e Zcam/Services/Ip/ApsImgProc.c | dedotto | 5 | `801997a8`–`8019998c` | [funzioni-03](funzioni-03.md) |
| Zcam/Services/Ip/ApsImgProc.c | file certo | 6 | `80199994`–`8019a690` | [funzioni-03](funzioni-03.md) |
| Zcam/Services/VideoStabilizer/ApsVideoStabilizer.c | file certo | 3 | `8019a84c`–`8019a980` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Services/VideoStabilizer/ApsVideoStabilizer.c e Zcam/Commands/AppDisplay.c | dedotto | 4 | `8019aec0`–`8019af14` | [funzioni-03](funzioni-03.md) |
| Zcam/Commands/AppDisplay.c | file certo | 44 | `8019b0bc`–`8019d014` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Commands/AppDisplay.c e Zcam/Servers/Still/StillServer.c | dedotto | 9 | `8019d104`–`8019d25c` | [funzioni-03](funzioni-03.md) |
| Zcam/Servers/Still/StillServer.c | file certo | 99 | `8019d264`–`801a1e20` | [funzioni-04](funzioni-04.md) |
| Tra Zcam/Servers/Still/StillServer.c e Zcam/Algorithms/Awb/Awb.c | dedotto | 20 | `801a25d8`–`801a3afc` | [funzioni-04](funzioni-04.md) |
| Zcam/Algorithms/Awb/Awb.c | file certo | 1 | `801a3b04`–`801a3b04` | [funzioni-04](funzioni-04.md) |
| Tra Zcam/Algorithms/Awb/Awb.c e Zcam/Host/Host.c | dedotto | 17 | `801a3d44`–`801a48b4` | [funzioni-04](funzioni-04.md) |
| Zcam/Host/Host.c | file certo | 3 | `801a49cc`–`801a4ad8` | [funzioni-04](funzioni-04.md) |
| Tra Zcam/Host/Host.c e Zcam/Services/Dcf/ApsDcf.c | dedotto | 2 | `801a4c50`–`801a4cf4` | [funzioni-04](funzioni-04.md) |
| Zcam/Services/Dcf/ApsDcf.c | file certo | 37 | `801a4d4c`–`801a797c` | [funzioni-04](funzioni-04.md) |
| Tra Zcam/Services/Dcf/ApsDcf.c e Zcam/Commands/AppPip.c | dedotto | 6 | `801a7c30`–`801a8044` | [funzioni-04](funzioni-04.md) |
| Zcam/Commands/AppPip.c | file certo | 1 | `801a810c`–`801a810c` | [funzioni-04](funzioni-04.md) |
| Tra Zcam/Commands/AppPip.c e Zcam/Commands/AppPreview.c | dedotto | 5 | `801a827c`–`801a83a0` | [funzioni-04](funzioni-04.md) |
| Zcam/Commands/AppPreview.c | file certo | 18 | `801a8520`–`801aa0e0` | [funzioni-04](funzioni-04.md) |
| Tra Zcam/Commands/AppPreview.c e Zcam/Commands/AppMedia.c | dedotto | 9 | `801aa2a0`–`801aa520` | [funzioni-04](funzioni-04.md) |
| Zcam/Commands/AppMedia.c | file certo | 29 | `801aa544`–`801ac200` | [funzioni-04](funzioni-04.md) |
| Tra Zcam/Commands/AppMedia.c e Zcam/Services/Statistics/ApsStatistics.c | dedotto | 6 | `801ac380`–`801ac8dc` | [funzioni-04](funzioni-04.md) |
| Zcam/Services/Statistics/ApsStatistics.c | file certo | 10 | `801ac934`–`801ad0ec` | [funzioni-04](funzioni-04.md) |
| Tra Zcam/Services/Statistics/ApsStatistics.c e Zcam/Commands/AppGeneral.c | dedotto | 13 | `801ad218`–`801ad968` | [funzioni-04](funzioni-04.md) |
| Zcam/Commands/AppGeneral.c | file certo | 26 | `801adb04`–`801b04f4` | [funzioni-04](funzioni-04.md) |
| Tra Zcam/Commands/AppGeneral.c e Zcam/Commands/AppAudio.c | dedotto | 6 | `801b0fd4`–`801b117c` | [funzioni-04](funzioni-04.md) |
| Zcam/Commands/AppAudio.c | file certo | 23 | `801b11a4`–`801b1b68` | [funzioni-04](funzioni-04.md) |
| Statistiche AE/AF/AWB | dedotto | 7 | `801b1b98`–`801b22c4` | [funzioni-04](funzioni-04.md) |
