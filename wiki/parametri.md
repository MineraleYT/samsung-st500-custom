# Platform parameters

[Home](README.md)

Numbered parameters that Samsung code sets or reads in the Zoran platform. USB commands `0c` and `0d` use the same numbers. All numbers are hexadecimal. Many are explained in the [study](../analisi/studio/messaggi-parametri.md#parameters), and 51 were [read on the camera](../analisi/studio/letture-usb.md). Numbers `0`, `32`, `7a`, `c8` and `cb` do nothing in this version. `164` and `165` are not shooting settings: they unblock and block an internal message. In 8 places the number is computed at run time, so it is not listed.

| Number | Fixed values used | `I43_SetParam` | `I43_GetParam` |
|---|---|---|---|
| `0` | `19` | `InitPreBootProc2` | — |
| `32` |  | `AudioComm_CtrlMicMute` | — |
| `4a` |  | — | `S_GetBattLevel`, `BatteryGetLevel`, `Init_CheckBattLv`, `GetBatLevel` |
| `4b` |  | — | `InitPreBootProc1` |
| `4d` |  | — | `ReadSensorThermisterADCValue` |
| `50` |  | — | `GetAdcValue` |
| `51` |  | — | `GetAdcValue` |
| `52` |  | — | `GetAdcValue` |
| `53` |  | — | `GetAdcValue`, `CheckLongButtonPressed` |
| `54` |  | — | `GetAdcValue` |
| `55` |  | — | `GetAdcValue` |
| `56` |  | — | `GetAdcValue` |
| `5c` | `1` | `Af_Ram_Init` | — |
| `5e` | `1` | `AeHWStatisticsInit`, `HCE_StopRecordingVoiceMemo` | — |
| `78` | `100`, `1ae`, `1f4` | `Cmd_Capture`, `PM_SerialCheck`, `AudioComm_CtrlMicMute`, `Sh2ButtonPressedForVoiceMode` +2 | — |
| `7a` | `0` | `ViewModeInit` | — |
| `89` |  | — | `AeHWScreenTextOut`, `AeHWScreenClear`, `S_UpgradeFW`, `HCE_PowerOff` |
| `8a` |  | — | `AeHWScreenTextOut`, `AeHWScreenClear`, `S_UpgradeFW`, `HCE_PowerOff` |
| `8f` | `80` | `HCE_ThumbnailsConstructor` | — |
| `90` | `80` | `HCE_ThumbnailsConstructor` | — |
| `91` | `4` | `HCE_ThumbnailsConstructor` | — |
| `92` | `4` | `HCE_ThumbnailsConstructor` | — |
| `95` | `80` | `HCE_ThumbnailsConstructor` | — |
| `96` | `80` | `HCE_ThumbnailsConstructor` | — |
| `97` | `9708` | `HCE_ThumbnailsConstructor` | — |
| `98` | `97e7` | `HCE_ThumbnailsConstructor` | — |
| `99` | `f027` | `HCE_ThumbnailsConstructor` | — |
| `9a` | `f08e` | `HCE_ThumbnailsConstructor` | — |
| `9b` | `0` | `HCE_ThumbnailsConstructor` | — |
| `9c` | `1` | `HCE_ThumbnailsConstructor` | — |
| `9d` | `1` | `Cmd_Coach` | — |
| `9e` | `5a`, `b4`, `e1` | `SetImagePrint` | — |
| `9f` | `a9` | `SetImagePrint` | — |
| `a2` | `1` | `PB_CopyToCard`, `Restoration` | — |
| `a3` | `0` | `HCE_ThumbnailsConstructor` | — |
| `a5` | `1` | `InitPreBootProc1` | — |
| `a9` | `0` | `HCE_ThumbnailsConstructor` | — |
| `aa` | `0` | `MountMedia` | — |
| `ad` | `40` | `AeAdjustCapture`, `AwbCwbCapturemode` | — |
| `ae` |  | — | `AeAdjustCaptureForDP` |
| `bb` | `0`, `280`, `320`, `3c0` | `ViewImage_SetScreen`, `Set_SlideshowMode`, `SetMenuMode`, `Init_HmCreate` +3 | `SetMenuMode`, `SettingMenuMode`, `FdListEngineInit` |
| `bc` | `0`, `f0`, `3c0` | `ViewImage_SetScreen`, `Set_SlideshowMode`, `SetMenuMode`, `Init_HmCreate` +3 | `SetMenuMode`, `SettingMenuMode`, `FdListEngineInit` |
| `c8` | `2d0` | `Init_HmCreate` | — |
| `c9` |  | — | `AeHWGetCalibLSC` |
| `cb` | `0` | `MountMedia` | — |
| `ec` | `19` | `SetVideoOut` | — |
| `102` | `2` | `ConnectComputer`, `HCE_PCConstructor`, `Mount_P2`, `Cmd_Usb` +2 | — |
| `109` |  | — | `OSDClearGraphicLayer` |
| `10a` |  | — | `OSDClearGraphicLayer` |
| `110` | `0` | `HCE_OnUserMsg` | — |
| `115` |  | `CaptureImageSingle` | — |
| `11f` | `0`, `1` | `HCE_ViewImageDestructor`, `ViewImage_SetScreen` | — |
| `122` | `64` | `Init_HmCreate` | — |
| `125` | `0` | `CaptureConstructor` | — |
| `126` | `78c` | `InitPreBootProc1` | `HCE_CheckTime` |
| `128` | `d` | `ImageSettingForMotionCapture`, `HCE_OnUserMsg` | — |
| `12a` | `d` | `ImageSettingForMotionCapture`, `ViewModeInit`, `HCE_OnUserMsg` | — |
| `12e` | `0` | `Init_HmCreate` | — |
| `136` | `0`, `1` | `InitPreBootProc2` | — |
| `139` | `1` | `ViewModeInit` | — |
| `151` | `1` | `HCE_PlaybackInit` | — |
| `152` | `0` | `FR_DCM_draw_bar`, `ViewImage_DrawSingleImage`, `CaseOfErrorFile`, `HCE_PlaybackInit` +6 | — |
| `153` | `1` | `Init_HmCreate` | — |
| `154` | `0`, `a` | `TM_CaptureImage`, `CaptureImageContinuous`, `CaptureImageSingle`, `ViewModeInit` | — |
| `158` | `1` | `ViewModeInit` | — |
| `159` | `0`, `1` | `RestoreADJData`, `FirmwareUpgradeStandard`, `FpgaBmpWrite` | — |
| `163` | `0` | `TM_CheckDefectPixel` | — |
| `164` | `2a00`, `2c00`, `4200`, `5000`, `5400`, `5700`, `5f00`, `6400` +2 | `PreviewDZoomOut`, `PreviewDZoomIn`, `DspDrv_Wait_AfVal`, `HceMain` +17 | — |
| `165` | `0`, `400`, `600`, `b00`, `f00`, `2800`, `2a00`, `2c00` +8 | `PreviewDZoomOut`, `PreviewDZoomIn`, `InitPreBootProc2`, `HceMain` +21 | — |
| `17c` | `1` | `Built_in_PC_SW` | — |
| `17d` | `600` | `Audio_AudioIint` | — |
| `17e` | `600`, `c00` | `Audio_AudioIint`, `ConfigMPEGCapture` | — |
| `17f` | `1`, `c00` | `Cmd_Capture`, `Audio_AudioIint` | — |
| `180` | `6` | `Audio_AudioIint` | — |
| `181` | `f` | `Audio_AudioIint` | — |
| `182` | `5` | `Audio_AudioIint` | — |
| `183` | `5` | `Cmd_Capture`, `Audio_AudioIint` | — |
| `184` | `1` | `Cmd_Capture`, `Audio_AudioIint` | — |
| `187` |  | `HCE_FlashCardDetect`, `MountMedia` | — |
| `188` | `2` | `CaptureConstructor` | — |
| `1a2` | `1` | `Tautology_StartThread` | — |
| `1a6` | `100`, `1e6` | `SdiModeStill` | — |
| `1a9` | `0`, `1` | `HCE_PCConstructor`, `SetImage_FileName`, `SetImage_DCF` | — |
| `1aa` | `0`, `1` | `TM_CaptureImage`, `CaptureImageContinuous`, `CaptureImageSingle`, `CaptureDestructor` | — |
| `1ab` | `0` | `HCE_TestConstructor`, `SetAdvancedShotToShot`, `FrontLCD_SetQuickViewWaitFlag`, `FrontLCD_SetQuickViewIndefinitely` | — |
| `1ac` | `0` | `CaptureImageSingle` | — |
| `1ad` | `1` | `Sh2ButtonPressedForVoiceMode`, `HCE_OnVoiceRECProcessKeys` | — |
| `1ae` | `0` | `CaptureImageSingle` | — |
| `1ba` | `1`, `2` | `S_GetBattLevel`, `InitPreBootProc1` | — |
| `1bf` | `0` | `Audio_AudioIint` | — |
| `1c0` | `1` | `HCE_PZoomConstructor` | — |
| `1e1` | `3` | `HceMtpInit` | — |
| `1e6` | `3c0` | `SdiInit` | — |
| `1e8` | `0` | `ImageDZoom__OnProcessKeys` | — |
| `207` | `f027` | `HCE_ThumbnailsConstructor` | — |
| `208` | `f08e` | `HCE_ThumbnailsConstructor` | — |
| `215` | `1` | `S_SetSize` | — |
| `21f` | `d` | `ViewModeInit`, `SetNail` | — |
| `221` |  | `SetNail` | — |
| `235` | `1` | `Built_in_PC_SW` | — |
| `270` |  | — | `HCE_BeautyShotInit`, `HCE_ChildrenInit`, `HCE_PortSceneInit`, `HCE_RestaurantInit` +2 |
| `271` | `1` | `HCE_PlaybackInit` | — |
| `273` | `0`, `1` | `HCE_VideoClipConstructor`, `HCE_VideoClipDestructor` | — |
| `28d` | `3` | `IPC_SetYuvNoiseForBoot` | — |
| `290` | `1` | `CaptureImageSingle` | — |
| `2ad` | `0` | `TM_CheckLensShading` | — |
| `508` | `0` | `SetAdvancedShotToShot` | — |
