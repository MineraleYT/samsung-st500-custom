# Zoran platform services

[Home](../README.md)

The `Zcam/` layer: `I43_…` functions (public interface), `App…` (commands), and the preview, capture and playback servers.

**1,509 functions**, 354 KB of code.

## Functions studied by hand

| Function | What it does | Page |
|---|---|---|
| `AppConvertGammaLut` | Converts a tone curve to the processor's format | [funzioni-04](funzioni-04.md) |

## Most called functions

`HostPostMessage` (143), `I43_SetParam` (132), `AppMediaGetCurrentHandle` (114), `DirectFsFileClose` (113), `I43_SetGPIOEx` (104), `DirectFsFileOpen` (104), `AppMediaGetCurrentIdFunc` (102), `DirectPoolFreeEx` (90), `I43_SetMemLocationPtr` (86), `DirectPoolAllocEx` (85), `I43_SendHCEMessage` (85), `ApsPipePost` (77)

## Largest functions

`AppSetParamLong` (9,956 bytes), `StillPreviewMain` (8,568 bytes), `StillOnSetImageProcessing` (4,992 bytes), `AppGetParamLong` (4,716 bytes), `ApsRotateYUV422Image` (3,896 bytes), `ApsDefPixFix` (3,372 bytes), `StillServer` (3,292 bytes), `EditImageSave` (3,288 bytes), `AppFoFileCopy` (2,864 bytes), `AppSetMode` (2,784 bytes), `ConvertImgProcStructToPathParam` (2,768 bytes), `StretchBltImage` (2,652 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| Zcam/Zprimary/Commands/AppGeneralPrimary.c | certain | 1 | `8004aca4`–`8004aca4` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zprimary/Commands/AppGeneralPrimary.c and Zcam/Zprimary/Commands/HceDirectPrimary.c | deduced | 24 | `8004af2c`–`8004b7bc` | [funzioni-01](funzioni-01.md) |
| Zcam/Zprimary/Commands/HceDirectPrimary.c | certain | 23 | `8004b8e4`–`8004c164` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zprimary/Commands/HceDirectPrimary.c and Zcam/Zprimary/Commands/AppParam.c | deduced | 4 | `8004c304`–`8004c38c` | [funzioni-01](funzioni-01.md) |
| Zcam/Zprimary/Commands/AppParam.c | certain | 6 | `8004c3ac`–`80050674` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zprimary/Commands/AppParam.c and Zcam/Zprimary/Commands/AppMediaPrimary.c | deduced | 3 | `80050c04`–`80050d0c` | [funzioni-01](funzioni-01.md) |
| Zcam/Zprimary/Commands/AppMediaPrimary.c | certain | 1 | `80050ebc`–`80050ebc` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zprimary/Commands/AppMediaPrimary.c and Zcam/Zprimary/Commands/AppPrimary.c | deduced | 30 | `80050f8c`–`80051724` | [funzioni-01](funzioni-01.md) |
| Zcam/Zprimary/Commands/AppPrimary.c | certain | 5 | `8005178c`–`80051b7c` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zprimary/Commands/AppPrimary.c and Os/Z2c/Z2cHW.c | deduced | 5 | `80051bac`–`80051fc4` | [funzioni-01](funzioni-01.md) |
| Focus commands (AppAf) | deduced | 9 | `8015fa08`–`8015fd14` | [funzioni-01](funzioni-01.md) |
| Zcam/Services/Button/Adc.c | certain | 1 | `8015ff78`–`8015ff78` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Services/Button/Adc.c and Zcam/Services/Pipe/ApsPipe.c | deduced | 5 | `801601f0`–`801602d0` | [funzioni-01](funzioni-01.md) |
| Zcam/Services/Pipe/ApsPipe.c | certain | 5 | `801602e0`–`801605e4` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Services/Pipe/ApsPipe.c and Zcam/Services/Ip/ApsIpMisc.c | deduced | 13 | `80160684`–`801614c4` | [funzioni-01](funzioni-01.md) |
| Zcam/Services/Ip/ApsIpMisc.c | certain | 1 | `80161598`–`80161598` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Services/Ip/ApsIpMisc.c and Zcam/Api/ApiInit.c | deduced | 1 | `801617a4`–`801617a4` | [funzioni-01](funzioni-01.md) |
| Zcam/Api/ApiInit.c | certain | 14 | `801617c0`–`80161eb8` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Api/ApiInit.c and Zcam/Services/Wav/ApsWav.c | deduced | 8 | `80161f90`–`80162268` | [funzioni-01](funzioni-01.md) |
| Zcam/Services/Wav/ApsWav.c | certain | 39 | `80162274`–`80165784` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Services/Wav/ApsWav.c and Zcam/Commands/AppOsd.c | deduced | 12 | `8016591c`–`80165d60` | [funzioni-01](funzioni-01.md) |
| Zcam/Commands/AppOsd.c | certain | 4 | `80165ed0`–`801661f8` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Commands/AppOsd.c and Zcam/Commands/AppImageProcessing.c | deduced | 33 | `801662f4`–`80167d44` | [funzioni-01](funzioni-01.md) |
| Zcam/Commands/AppImageProcessing.c | certain | 37 | `80167f20`–`801698c4` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Commands/AppImageProcessing.c and Zcam/Servers/Browse/Image/EditImage.c | deduced | 2 | `80169958`–`801699bc` | [funzioni-01](funzioni-01.md) |
| Zcam/Servers/Browse/Image/EditImage.c | certain | 15 | `80169abc`–`8016c30c` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Servers/Browse/Image/EditImage.c and Zcam/Servers/Browse/Common/BrowseCommon.c | deduced | 23 | `8016c69c`–`8016cde4` | [funzioni-01](funzioni-01.md) |
| Zcam/Servers/Browse/Common/BrowseCommon.c | certain | 1 | `8016cecc`–`8016cecc` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Servers/Browse/Common/BrowseCommon.c and Zcam/Api/ApiSensor.c | deduced | 32 | `8016cf44`–`8016e464` | [funzioni-01](funzioni-01.md) |
| Zcam/Api/ApiSensor.c | certain | 16 | `8016e48c`–`8016e7fc` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Api/ApiSensor.c and Zcam/Servers/Browse/Index/Index.c | deduced | 4 | `8016e8b8`–`8016ea64` | [funzioni-01](funzioni-01.md) |
| Zcam/Servers/Browse/Index/Index.c | certain | 10 | `8016eb4c`–`80170520` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Servers/Browse/Index/Index.c and Zcam/Api/ApiPreCapt.c | deduced | 14 | `8017060c`–`80170ca0` | [funzioni-02](funzioni-02.md) |
| Zcam/Api/ApiPreCapt.c | certain | 5 | `80170cec`–`80170dc0` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Api/ApiPreCapt.c and Zcam/Api/ApiGraphic.c | deduced | 14 | `80170e3c`–`8017102c` | [funzioni-02](funzioni-02.md) |
| Zcam/Api/ApiGraphic.c | certain | 1 | `80171074`–`80171074` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Api/ApiGraphic.c and Zcam/Commands/AppStatistics.c | deduced | 15 | `80171110`–`80171424` | [funzioni-02](funzioni-02.md) |
| Zcam/Commands/AppStatistics.c | certain | 2 | `8017147c`–`80171508` | [funzioni-02](funzioni-02.md) |
| Zcam/Services/Ip/ApsFlip.c | certain | 2 | `801716a4`–`80171b28` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Services/Ip/ApsFlip.c and Zcam/Servers/Still/Preview/PreviewInit.c | deduced | 14 | `80171d2c`–`80172030` | [funzioni-02](funzioni-02.md) |
| Zcam/Servers/Still/Preview/PreviewInit.c | certain | 1 | `80172058`–`80172058` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Servers/Still/Preview/PreviewInit.c and Zcam/Servers/Browse/Aaa/BrowseAaa.c | deduced | 6 | `80172410`–`801724b8` | [funzioni-02](funzioni-02.md) |
| Zcam/Servers/Browse/Aaa/BrowseAaa.c | certain | 1 | `801724ec`–`801724ec` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Servers/Browse/Aaa/BrowseAaa.c and Zcam/Commands/AppCs.c | deduced | 3 | `80172624`–`80172710` | [funzioni-02](funzioni-02.md) |
| Zcam/Commands/AppCs.c | certain | 5 | `80172728`–`80172cb4` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Commands/AppCs.c and Zcam/Servers/Browse/BrowseServer.c | deduced | 17 | `80172d5c`–`801737d0` | [funzioni-02](funzioni-02.md) |
| Zcam/Servers/Browse/BrowseServer.c | certain | 17 | `80173810`–`80174dfc` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Servers/Browse/BrowseServer.c and Zcam/Api/ApiOsd.c | deduced | 32 | `80175050`–`80175f70` | [funzioni-02](funzioni-02.md) |
| Zcam/Api/ApiOsd.c | certain | 4 | `80175fa0`–`801760c8` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Api/ApiOsd.c and Zcam/Commands/AppSensor.c | deduced | 15 | `801761a8`–`8017702c` | [funzioni-02](funzioni-02.md) |
| Zcam/Commands/AppSensor.c | certain | 16 | `80177060`–`80177c18` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Commands/AppSensor.c and Zcam/Algorithms/Hist/Hist.c | deduced | 6 | `80177cb0`–`80177d94` | [funzioni-02](funzioni-02.md) |
| Zcam/Algorithms/Hist/Hist.c | certain | 5 | `80177d9c`–`80177ed4` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Algorithms/Hist/Hist.c and Zcam/Commands/HceDirect.c | deduced | 16 | `80177fb8`–`80179304` | [funzioni-02](funzioni-02.md) |
| Zcam/Commands/HceDirect.c | certain | 157 | `8017933c`–`801802b8` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Commands/HceDirect.c and Zcam/Services/Ip/ApsRotate.c | deduced | 10 | `8018042c`–`8018077c` | [funzioni-02](funzioni-02.md) |
| Zcam/Services/Ip/ApsRotate.c | certain | 2 | `801807f0`–`80180a5c` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Services/Ip/ApsRotate.c and Zcam/Commands/AppEmulationParams.c | deduced | 6 | `80181068`–`801820b8` | [funzioni-02](funzioni-02.md) |
| Zcam/Commands/AppEmulationParams.c | certain | 1 | `801820d4`–`801820d4` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Commands/AppEmulationParams.c and Zcam/Api/ApiGeneral.c | deduced | 12 | `80182154`–`801823d4` | [funzioni-02](funzioni-02.md) |
| Zcam/Api/ApiGeneral.c | certain | 24 | `80182400`–`80182bc4` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Api/ApiGeneral.c and Zcam/Commands/AppDcf.c | deduced | 8 | `80182c30`–`80182d44` | [funzioni-03](funzioni-03.md) |
| Zcam/Commands/AppDcf.c | certain | 32 | `80182d5c`–`8018593c` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Commands/AppDcf.c and Zcam/Services/DirectMovie/ApsAvAudio.c | deduced | 4 | `80185a3c`–`80185b74` | [funzioni-03](funzioni-03.md) |
| Playback audio | deduced | 1 | `80186afc`–`80186afc` | [funzioni-03](funzioni-03.md) |
| Zcam/Servers/Browse/Audio/Audio.c | certain | 4 | `80186b04`–`80186f90` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Servers/Browse/Audio/Audio.c and Zcam/Algorithms/Ae/Ae.c | deduced | 17 | `8018712c`–`801879c8` | [funzioni-03](funzioni-03.md) |
| Zcam/Algorithms/Ae/Ae.c | certain | 6 | `801879d0`–`80188138` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Algorithms/Ae/Ae.c and Zcam/Commands/AppIndex.c | deduced | 16 | `801881a0`–`80188494` | [funzioni-03](funzioni-03.md) |
| Zcam/Commands/AppIndex.c | certain | 1 | `801884ac`–`801884ac` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Commands/AppIndex.c and Zcam/Api/ApiMedia.c | deduced | 26 | `80188538`–`80188c08` | [funzioni-03](funzioni-03.md) |
| Zcam/Api/ApiMedia.c | certain | 15 | `80188c48`–`80189210` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Api/ApiMedia.c and Zcam/Commands/AppFo.c | deduced | 2 | `801892e8`–`80189314` | [funzioni-03](funzioni-03.md) |
| Zcam/Commands/AppFo.c | certain | 10 | `80189340`–`8018ac1c` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Commands/AppFo.c and Zcam/Commands/AppGraphic.c | deduced | 10 | `8018ad14`–`8018b5d4` | [funzioni-03](funzioni-03.md) |
| Zcam/Commands/AppGraphic.c | certain | 16 | `8018b6f4`–`8018c834` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Commands/AppGraphic.c and Zcam/Services/File/ApsLoadObject.c | deduced | 27 | `8018c980`–`8018dac0` | [funzioni-03](funzioni-03.md) |
| Zcam/Services/File/ApsLoadObject.c | certain | 5 | `8018dadc`–`8018e4ec` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Services/File/ApsLoadObject.c and Zcam/Services/Ip/ApsDefPix.c | deduced | 5 | `8018e78c`–`8018e994` | [funzioni-03](funzioni-03.md) |
| Zcam/Services/Ip/ApsDefPix.c | certain | 10 | `8018ecd8`–`80190cd4` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Services/Ip/ApsDefPix.c and Zcam/Servers/Browse/Image/Image.c | deduced | 4 | `80190d24`–`80190ebc` | [funzioni-03](funzioni-03.md) |
| Zcam/Servers/Browse/Image/Image.c | certain | 16 | `80190ee4`–`801925b8` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Servers/Browse/Image/Image.c and Zcam/Commands/AppRsrc.c | deduced | 9 | `80192ae0`–`80192bcc` | [funzioni-03](funzioni-03.md) |
| Zcam/Commands/AppRsrc.c | certain | 6 | `80192be8`–`801935ac` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Commands/AppRsrc.c and Zcam/Servers/Still/Preview/StillPreview.c | deduced | 2 | `80193794`–`801937a0` | [funzioni-03](funzioni-03.md) |
| Zcam/Servers/Still/Preview/StillPreview.c | certain | 38 | `80193a0c`–`80197630` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Servers/Still/Preview/StillPreview.c and Zcam/Services/Ip/ApsImgProc.c | deduced | 5 | `801997a8`–`8019998c` | [funzioni-03](funzioni-03.md) |
| Zcam/Services/Ip/ApsImgProc.c | certain | 6 | `80199994`–`8019a690` | [funzioni-03](funzioni-03.md) |
| Zcam/Services/VideoStabilizer/ApsVideoStabilizer.c | certain | 3 | `8019a84c`–`8019a980` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Services/VideoStabilizer/ApsVideoStabilizer.c and Zcam/Commands/AppDisplay.c | deduced | 4 | `8019aec0`–`8019af14` | [funzioni-03](funzioni-03.md) |
| Zcam/Commands/AppDisplay.c | certain | 44 | `8019b0bc`–`8019d014` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Commands/AppDisplay.c and Zcam/Servers/Still/StillServer.c | deduced | 9 | `8019d104`–`8019d25c` | [funzioni-03](funzioni-03.md) |
| Zcam/Servers/Still/StillServer.c | certain | 99 | `8019d264`–`801a1e20` | [funzioni-04](funzioni-04.md) |
| Between Zcam/Servers/Still/StillServer.c and Zcam/Algorithms/Awb/Awb.c | deduced | 20 | `801a25d8`–`801a3afc` | [funzioni-04](funzioni-04.md) |
| Zcam/Algorithms/Awb/Awb.c | certain | 1 | `801a3b04`–`801a3b04` | [funzioni-04](funzioni-04.md) |
| Between Zcam/Algorithms/Awb/Awb.c and Zcam/Host/Host.c | deduced | 17 | `801a3d44`–`801a48b4` | [funzioni-04](funzioni-04.md) |
| Zcam/Host/Host.c | certain | 3 | `801a49cc`–`801a4ad8` | [funzioni-04](funzioni-04.md) |
| Between Zcam/Host/Host.c and Zcam/Services/Dcf/ApsDcf.c | deduced | 2 | `801a4c50`–`801a4cf4` | [funzioni-04](funzioni-04.md) |
| Zcam/Services/Dcf/ApsDcf.c | certain | 37 | `801a4d4c`–`801a797c` | [funzioni-04](funzioni-04.md) |
| Between Zcam/Services/Dcf/ApsDcf.c and Zcam/Commands/AppPip.c | deduced | 6 | `801a7c30`–`801a8044` | [funzioni-04](funzioni-04.md) |
| Zcam/Commands/AppPip.c | certain | 1 | `801a810c`–`801a810c` | [funzioni-04](funzioni-04.md) |
| Between Zcam/Commands/AppPip.c and Zcam/Commands/AppPreview.c | deduced | 5 | `801a827c`–`801a83a0` | [funzioni-04](funzioni-04.md) |
| Zcam/Commands/AppPreview.c | certain | 18 | `801a8520`–`801aa0e0` | [funzioni-04](funzioni-04.md) |
| Between Zcam/Commands/AppPreview.c and Zcam/Commands/AppMedia.c | deduced | 9 | `801aa2a0`–`801aa520` | [funzioni-04](funzioni-04.md) |
| Zcam/Commands/AppMedia.c | certain | 29 | `801aa544`–`801ac200` | [funzioni-04](funzioni-04.md) |
| Between Zcam/Commands/AppMedia.c and Zcam/Services/Statistics/ApsStatistics.c | deduced | 6 | `801ac380`–`801ac8dc` | [funzioni-04](funzioni-04.md) |
| Zcam/Services/Statistics/ApsStatistics.c | certain | 10 | `801ac934`–`801ad0ec` | [funzioni-04](funzioni-04.md) |
| Between Zcam/Services/Statistics/ApsStatistics.c and Zcam/Commands/AppGeneral.c | deduced | 13 | `801ad218`–`801ad968` | [funzioni-04](funzioni-04.md) |
| Zcam/Commands/AppGeneral.c | certain | 26 | `801adb04`–`801b04f4` | [funzioni-04](funzioni-04.md) |
| Between Zcam/Commands/AppGeneral.c and Zcam/Commands/AppAudio.c | deduced | 6 | `801b0fd4`–`801b117c` | [funzioni-04](funzioni-04.md) |
| Zcam/Commands/AppAudio.c | certain | 23 | `801b11a4`–`801b1b68` | [funzioni-04](funzioni-04.md) |
| AE/AF/AWB statistics | deduced | 7 | `801b1b98`–`801b22c4` | [funzioni-04](funzioni-04.md) |
