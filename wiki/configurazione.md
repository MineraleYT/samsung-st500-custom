# Configuration entries

[Home](README.md)

Saved settings are numbered and go through `ConfigGet` and `ConfigSet`. This page shows who reads and who writes each number. In 43 places the number is computed at run time, so it is not listed.

The list is incomplete. It misses functions that jump to `ConfigSet` instead of calling it (for example for entries `8`, `e`, `10`, `13`, `15`, `18`, `19`, `1c`, `1e`, `23`, `28`, `29` and `34`), and accesses through `AeHWGetConfig` and `AeHWSetConfig`. All known entries, with defaults and limits: [configuration study](../analisi/studio/configurazione.md#4-the-entries). Menu values: [interface study](../analisi/studio/interfaccia.md#3-menu-map).

| Entry | Hex | Known meaning | Written by | Read by |
|--:|---|---|---|---|
| 0 | `0x0` | First validity byte (`51`). The reads listed here are wrong | — | `FuncAf_Drv_MoveZoomStep_STS`, `Cmd_BackupConfigData`, `UI_Check_ColorStyle`, `UI_Check_Drive` |
| 2 | `0x2` |  | `Adj_SaveDefocus`, `SetSysDateYear` | `TM_CheckE2P`, `GetSysDateYear`, `HCE_CheckTime`, `HCE_SetupDestructor` |
| 4 | `0x4` |  | `DCF_SaveDCFKey`, `SetDCFInfo` | `IPC_RawSave`, `DCF_RecalculateDCFKey` |
| 6 | `0x6` | Last file number, also used for RAW files | `LscLutBinFileSave`, `Af_Dbg_DataPrtTXT` | `AwbGetDcfFileNum`, `IPC_RawSave`, `LscLutBinFileSave`, `Af_Dbg_DataPrtTXT` +4 |
| 8 | `0x8` | Selected scene | — | `GetSceneMode`, `HceModeInit` |
| 9 | `0x9` | Video size | `SetVideoSize`, `ConfigMPEGCapture` | `SetDisplayWindow`, `InitDZoomStep`, `InitSensorWindow4VideoClip`, `Af_GetMinZoomLevel` +14 |
| 10 | `0xa` |  | `SetVideoSize`, `SetFrameRate`, `ConfigMPEGCapture` | `HceEnableTVPreviewRgb2YuvPass`, `Sh1ButtonPressedForFuncMode`, `CaptureVideoClip`, `GetSysFrameRate` +8 |
| 11 | `0xb` |  | `SetStabilizer` | `InitDZoomStep`, `InitSensorWindow4VideoClip`, `HceDZoomInit`, `GetSysStabilizer` +4 |
| 12 | `0xc` |  | `SetResetAll` | `AudioComm_SoundOn`, `CaptureVideoClip`, `CapturePauseAVI`, `CaptureVideoClip_ZoomMute` +3 |
| 13 | `0xd` |  | `DCF_SetScheme` | `FR_SetNextDCF`, `DCF_SetDCFKeyToSys`, `DCF_RecalculateDCFKey`, `DCF_SetScheme` +2 |
| 14 | `0xe` | Auto power off | — | `Init_HceVariables`, `Btn_ResetTimerVariables`, `GetSysAutoPowerOff` |
| 15 | `0xf` |  | `S_CheckMode`, `HCE_SetupTestConstructor` | `GetSysLanguage`, `SetResetAll` |
| 16 | `0x10` | Date format | — | `HceMain`, `HCE_TestConstructor`, `GetSysDateType`, `UpdateDateTime` +3 |
| 17 | `0x11` |  | `SetImprint` | `HceMain`, `Cmd_Set`, `HCE_TestConstructor`, `Capture_Shutter2` +8 |
| 19 | `0x13` | AF lamp | — | `Af_Get_SysInfo`, `CaptureVideoClip`, `HCE_OnHmNotEnoughFlashMemory`, `GetSysAFAux` +3 |
| 20 | `0x14` |  | `SetSound`, `SetResetAll` | `SlideMusic_On`, `FD_AFSound`, `FD_PlayAFSound`, `AudioComm_GetSystemVol` +27 |
| 21 | `0x15` | Display brightness | — | `Display_LCDBacklightOn`, `HceMain`, `HandleButtonMessage`, `GetSysLCDBrightness` +1 |
| 22 | `0x16` |  | `S_UpgradeFW`, `SetVideoOut`, `HCE_SetupTestConstructor` | `SetDisplayWindow`, `ChangeSizeAtDriveMode`, `HceEnableTVPreviewRgb2YuvPass`, `InitPreBootProc2` +11 |
| 23 | `0x17` | Review after the shot: 0, 0.5, 1, 3 s | `SetQuickView` | `HceMain`, `HceCaptureYUVManipulation`, `CaptureImageContinuous`, `CaptureImage1ofAEB` +9 |
| 24 | `0x18` | USB connection: 0 Auto, 1 Computer, 2 Printer | — | `HCE_PCConstructor`, `GetSysUSB`, `ErrorHandling` |
| 25 | `0x19` | Start image | — | `InitPreBootProc2`, `HCE_PlaybackConstructor`, `Init_HmCreate`, `GetSysStartImage` +2 |
| 26 | `0x1a` |  | `SetStartUpSound` | `Init_HmCreate`, `GetSysStartsound`, `HCE_PowerOff` |
| 27 | `0x1b` |  | `SetShutterSound` | `AudioComm_DirectLoadWave`, `PlaySound_ShutterOnCapture`, `PlaySound_StartRec`, `GetSysShutterSound` |
| 28 | `0x1c` | Display power save | — | `Init_HceVariables`, `GetSysLCDSave`, `SystemTimer` |
| 29 | `0x1d` |  | `PlaySound_Beep` | `PlaySound_MenuInOut`, `PlaySound_UpDown`, `PlaySound_Gesture`, `PlaySound_MultiMedia` +13 |
| 30 | `0x1e` | AF sound | — | `FD_PlayAFSound`, `PlaySound_AF`, `OTS_PlayAFSound`, `GetSysAFSound` |
| 31 | `0x1f` |  | `SetAutoFocus`, `LoadSystemSet` | `InitPreBootProc2`, `LoadSystemSet`, `Front_LCD_On_Off_Action`, `UI_Check_AutoFocus` |
| 35 | `0x23` | Self-timer sound | — | `GetSysSelfShotSound`, `TimerHandler` |
| 36 | `0x24` | Custom red | `SetRGB_Red` | `InitPreBootProc2`, `SetEffect`, `LoadSystemSet`, `UI_Check_Front_LCD_ColorStyle` |
| 37 | `0x25` | Custom green | `SetRGB_Green` | `InitPreBootProc2`, `SetEffect`, `LoadSystemSet`, `UI_Check_Front_LCD_ColorStyle` |
| 38 | `0x26` | Custom blue | `SetRGB_Blue` | `InitPreBootProc2`, `SetEffect`, `LoadSystemSet`, `UI_Check_Front_LCD_ColorStyle` |
| 39 | `0x27` | ISO, 0–8 | `SetISO` | `InitPreBootProc2`, `AwbGetSyssetIso`, `LoadSystemSet`, `UI_Check_ISO` |
| 40 | `0x28` | White balance | — | `InitPreBootProc2`, `LoadSystemSet` |
| 41 | `0x29` | Exposure compensation | — | `InitPreBootProc2`, `SetExposure`, `LoadSystemSet` |
| 42 | `0x2a` | Photo size. `Cmd_Set` writes it only in factory scripts | `Cmd_Set`, `SetSize` | `ChangeSizeAtDriveMode`, `Af_GetPhotoSize`, `InitPreBootProc2`, `IsPrintSize_DZoom` +21 |
| 43 | `0x2b` | Photo quality | `SetQuality` | `InitPreBootProc2`, `LoadSystemSet` |
| 44 | `0x2c` | Metering: multi, spot, center | `SetMeter` | `InitPreBootProc2`, `LoadSystemSet` |
| 45 | `0x2d` |  | `SetEffect` | `InitPreBootProc2`, `Cmd_Effect`, `Init_HmCreate`, `LoadSystemSet` |
| 46 | `0x2e` |  | `SetSharpness` | `InitPreBootProc2`, `LoadSystemSet` |
| 47 | `0x2f` |  | `Cmd_Effect` | `InitPreBootProc2`, `Init_HceVariables`, `LoadSystemSet`, `HCE_SetupDestructor` |
| 48 | `0x30` |  | `Cmd_Effect` | `InitPreBootProc2`, `Init_HceVariables`, `LoadSystemSet`, `HCE_SetupDestructor` |
| 49 | `0x31` |  | `Cmd_Effect` | `InitPreBootProc2`, `Init_HceVariables`, `LoadSystemSet`, `HCE_SetupDestructor` |
| 52 | `0x34` | Flash in Program | — | `InitPreBootProc2`, `LoadSystemSet`, `UI_Check_FlashMode_For_FD` |
| 53 | `0x35` | Flash in Night | — | `InitPreBootProc2`, `LoadSystemSet` |
| 58 | `0x3a` |  | `TM_MainFCTUpgradeFirmware` | `GetNextMode`, `GetNextCaptureMode`, `HCE_SetupDestructor`, `HCE_SetupConstructor` |
| 60 | `0x3c` | Last mode used | — | `S_CheckMode`, `HCE_ChangeHCEMode4Bootup` |
| 61 | `0x3d` |  | — | `Get_PB_Volume_State`, `volume_set`, `PB_Volume_Contol_Mute`, `PB_Volume_Control` +1 |
| 62 | `0x3e` |  | — | `HCE_ShakeFreeDestructor` |
| 78 | `0x4e` |  | — | `AudioComm_CtrlSound` |
| 80 | `0x50` |  | — | `AudioComm_CtrlSound` |
| 87 | `0x57` |  | — | `AudioComm_CtrlSound` |
| 88 | `0x58` | Long exposure time | `SetShSpeedIndex` | `InitPreBootProc2`, `SetShSpeedIndex`, `LoadSystemSet` |
| 89 | `0x59` | Long exposure aperture | `SetIrisIndex` | `InitPreBootProc2`, `SetIrisIndex`, `LoadSystemSet` |
| 91 | `0x5b` | Production test, first key | `Cmd_Set`, `HCE_PowerOff`, `HCE_SetupDestructor` | `S_CheckMode`, `LogFile_Type_ForBootingParam`, `TestForte_Btn_Handle` |
| 92 | `0x5c` | Production test, second key | `Cmd_Set`, `TM_ResetToFactory`, `HCE_PowerOff`, `HCE_SetupDestructor` | `S_CheckMode`, `LogFile_Type_ForBootingParam`, `TestForte_Btn_Handle` |
| 95 | `0x5f` |  | `InitPreBootProc1`, `TM_SetBatLevel_Check` | `BatteryConfigGet`, `InitPreBootProc1` |
| 100 | `0x64` |  | — | `InitPreBootProc2`, `Init_HceVariables`, `DCF_SetDCFKeyToSys`, `LoadSystemSet` +1 |
| 104 | `0x68` |  | — | `InitPreBootProc2`, `Init_HceVariables`, `LoadSystemSet` |
| 105 | `0x69` | Saturation switch | `SetSaturation` | `InitPreBootProc2`, `SetSaturation`, `LoadSystemSet`, `UI_Check_Front_LCD_ColorStyle` |
| 106 | `0x6a` |  | `Set_Contrast` | `InitPreBootProc2`, `LoadSystemSet`, `UI_Check_ColorStyle`, `UI_Check_Contrast` |
| 107 | `0x6b` | Saturation level | `SetSaturation_Level` | `InitPreBootProc2`, `SetSaturation_Level`, `SetEffect`, `LoadSystemSet` +2 |
| 110 | `0x6e` |  | — | `CommonProcessForReleasedShutter1`, `Capture_Shutter2`, `GetSysOSDInfo`, `LoadSystemSet` |
| 112 | `0x70` |  | — | `InitPreBootProc2`, `LoadSystemSet` |
| 121 | `0x79` | Flash in Smart Auto | `InitPreBootProc2` | `LoadSystemSet` |
| 122 | `0x7a` |  | — | `InitPreBootProc2`, `LoadSystemSet` |
| 123 | `0x7b` |  | `SetFocusZone` | `InitPreBootProc2`, `SetMacroForSelfShotGuide`, `LoadSystemSet` |
| 124 | `0x7c` | Flash in Portrait | — | `InitPreBootProc2`, `LoadSystemSet` |
| 125 | `0x7d` | Flash in Auto (Easy) | — | `LoadSystemSet` |
| 126 | `0x7e` |  | — | `LoadSystemSet` |
| 127 | `0x7f` | Flash in Children | — | `InitPreBootProc2`, `LoadSystemSet` |
| 128 | `0x80` |  | — | `LoadSystemSet` |
| 129 | `0x81` |  | — | `LoadSystemSet` |
| 131 | `0x83` | Drive (single, burst…) | `SetShootMode`, `PowerOffCoach` | `SetDisplayWindow`, `SensorConfigView`, `OIS_Shutter1Press_Preprocess`, `OIS_CaptureEnd` +18 |
| 132 | `0x84` |  | — | `GetModeLocation` |
| 133 | `0x85` |  | — | `GetModeLocation` |
| 134 | `0x86` |  | — | `GetModeLocation` |
| 137 | `0x89` |  | — | `HceModeInit` |
| 138 | `0x8a` | Photo Styler style | `SetPhotoStylePicker`, `LoadSystemSet` | `InitPreBootProc2`, `LoadSystemSet`, `UI_Check_ColorStyle`, `UI_Check_Contrast` +2 |
| 140 | `0x8c` |  | `SetACB`, `SetResetAll` | `LoadSystemSet` |
| 141 | `0x8d` | Flash in Beauty Shot | — | `InitPreBootProc2`, `LoadSystemSet` |
| 143 | `0x8f` |  | — | `BatteryStartLvlChk`, `InitPreBootProc2`, `SetSysSelfTimer`, `GetOISStatus` |
| 144 | `0x90` |  | `InitPreBootProc2`, `GetFDStaus`, `Set_FDMode` | `InitPreBootProc2`, `GetFDStaus`, `LoadSystemSet` |
| 146 | `0x92` |  | `SetFnDescription` | `GetSysFnDescription`, `SetFnDescription` |
| 147 | `0x93` |  | — | `PlaySound_UpDown`, `PlaySound_Gesture`, `PlaySound_MultiMedia`, `PlaySound_Picture_Move` +10 |
| 148 | `0x94` | Drive in Children | `SetShootMode` | `LoadSystemSet`, `UI_Check_SelfTimer` |
| 149 | `0x95` | Flash in Frame Guide | — | `InitPreBootProc2`, `LoadSystemSet` |
| 152 | `0x98` |  | — | `GetSysGrid` |
| 153 | `0x99` |  | — | `GetSysAutoRotate` |
| 157 | `0x9d` | Built-in PC software | — | `MassStorageMsg`, `ConnectComputer`, `HCE_PCConstructor`, `GetSysBuiltinPC` |
| 159 | `0x9f` |  | — | `InitPreBootProc2`, `GetFaceDetectionBackup` |
| 161 | `0xa1` |  | — | `GetGestureView` |
| 175 | `0xaf` |  | `AWB_DefaultCWBGainWrite`, `AwbWriteE2promCwbGain` | `AwbReadE2prom` |
| 177 | `0xb1` |  | `AWB_DefaultCWBGainWrite`, `AwbWriteE2promCwbGain` | `AwbReadE2prom` |
| 179 | `0xb3` |  | `AWB_DefaultCWBGainWrite`, `AwbWriteE2promCwbGain` | `AwbReadE2prom` |
| 181 | `0xb5` |  | — | `AwbReadE2prom` |
| 183 | `0xb7` |  | `S_CheckMode`, `SetWorldTime` | `GetSysWorldTime`, `SetWorldTime`, `SetResetAll` |
| 184 | `0xb8` |  | — | `GetSysSummerTime`, `SetResetAll` |
| 185 | `0xb9` |  | `SetRecycleBin` | `GetRecycleBin`, `Get_Recycle_State` |
| 186 | `0xba` |  | — | `GetModeLocation` |
| 188 | `0xbc` |  | `HCE_SetupDestructor` | `fwup_show_diaglogue` |
| 190 | `0xbe` |  | `HCE_SetupDestructor` | `fwup_show_diaglogue` |
| 191 | `0xbf` |  | `HCE_SetupDestructor` | `fwup_show_diaglogue` |
| 193 | `0xc1` | Touch | `TSP_ConfigSet_Calibraion` | `TSP_ConfigGet_Calibraion` |
| 194 | `0xc2` | Touch | `TSP_ConfigSet_Calibraion` | `TSP_ConfigGet_Calibraion` |
| 195 | `0xc3` | Touch | `TSP_ConfigSet_Calibraion` | `TSP_ConfigGet_Calibraion` |
| 196 | `0xc4` | Touch | `TSP_ConfigSet_Calibraion` | `TSP_ConfigGet_Calibraion` |
| 197 | `0xc5` | Touch | `TSP_ConfigSet_Calibraion` | `TSP_ConfigGet_Calibraion` |
| 198 | `0xc6` | Touch | `TSP_ConfigSet_Calibraion` | `TSP_ConfigGet_Calibraion` |
| 199 | `0xc7` | Touch | `TSP_ConfigSet_Calibraion` | `TSP_ConfigGet_Calibraion` |
| 200 | `0xc8` | Touch | `TSP_ConfigSet_Calibraion` | `TSP_ConfigGet_Calibraion` |
| 201 | `0xc9` | Touch | `TSP_ConfigSet_Calibraion` | `TSP_ConfigGet_Calibraion` |
| 202 | `0xca` | Touch | `TSP_ConfigSet_Calibraion` | `TSP_ConfigGet_Calibraion` |
| 203 | `0xcb` | Touch | `TSP_ConfigSet_Calibraion` | `TSP_ConfigGet_Calibraion` |
| 204 | `0xcc` | Touch | `TSP_ConfigSet_Calibraion` | `TSP_ConfigGet_Calibraion` |
| 205 | `0xcd` | Touch | `TSP_ConfigSet_Calibraion` | `TSP_ConfigGet_Calibraion` |
| 206 | `0xce` | Touch | `TSP_ConfigSet_Calibraion` | `TSP_ConfigGet_Calibraion` |
| 207 | `0xcf` | Touch | `TSP_ConfigSet_Calibraion` | `TSP_ConfigGet_Calibraion` |
| 208 | `0xd0` | Touch | — | `TSP_ConfigGet_Calibraion` |
| 209 | `0xd1` | Front display demo | `S_CheckMode`, `PM_Init`, `HCE_PowerOff`, `UI_Confirm_main_handler` | `S_CheckMode`, `InitPreBootProc1`, `PM_Init`, `HandleButtonMessage` +3 |
| 210 | `0xd2` |  | `FpgaBmpWrite` | `HCE_ChangeHCEMode4Bootup` |
| 300 | `0x12c` |  | `Adj_Punt_Cmd_E2PRomWrite` | `AF_GetPuntData`, `AfCmd_GetAfInfo` |
| 301 | `0x12d` |  | — | `AF_GetPuntData`, `Adj_Af_LogSaveCurrentPuntInfo` |
| 391 | `0x187` |  | `Af_DefocusWrite2E2PRom` | `AF_GetDefocusStep`, `Adj_Af_DefocusStepDisplay` |
| 392 | `0x188` |  | `Af_DefocusWrite2E2PRom` | `AF_GetDefocusStep`, `Adj_Af_DefocusStepDisplay` |
| 393 | `0x189` |  | `Af_DefocusWrite2E2PRom` | `AF_GetDefocusStep`, `Adj_Af_DefocusStepDisplay` |
| 398 | `0x18e` |  | `Af_DefocusWrite2E2PRom` | — |
| 400 | `0x190` | One of the 11 defocus values. The reads listed here are wrong | — | `PM_SerialCheck` |
| 403 | `0x193` |  | — | `Adj_Af_DefocusStepDisplay` |
| 408 | `0x198` |  | `Zoom_Backlash_STS` | `FuncAf_SetBacklashValue`, `Adj_Af_BackLashDisplay`, `AfCmd_GetAfInfo` |
| 410 | `0x19a` |  | `Adj_VertLine` | `initVertLine` |
| 412 | `0x19c` |  | `Adj_VertLine` | `initVertLine` |
| 414 | `0x19e` |  | `Adj_VertLine` | `initVertLine` |
| 683 | `0x2ab` |  | `TM_OBCheck` | — |
| 684 | `0x2ac` |  | `Cmd_Upgrade_FirmWare`, `SystemInfoDisplay`, `DefectBin_Set`, `FirmwareUpgradeStandard` | `fwup_show_diaglogue`, `SystemInfoDisplay` |
| 686 | `0x2ae` |  | `Cmd_Upgrade_FirmWare`, `SystemInfoDisplay`, `FirmwareUpgrade`, `DefectBin_Set` +1 | `fwup_show_diaglogue`, `SystemInfoDisplay` |
| 720 | `0x2d0` |  | — | `AwbReadE2prom` |
| 721 | `0x2d1` |  | — | `AwbReadE2prom` |
| 723 | `0x2d3` |  | — | `AwbReadE2prom` |
| 725 | `0x2d5` |  | — | `AwbReadE2prom` |
| 740 | `0x2e4` |  | `PM_ControlInspectionMark` | `PM_ControlInspectionMark` |
| 742 | `0x2e6` |  | `Cmd_Upgrade_FirmWare`, `SaveOneCardStep`, `Adj_OneCard`, `FirmwareUpgrade` +2 | `Sub_GetStoredStepValue`, `Adj_OneCard`, `S_UpgradeFW` |
| 743 | `0x2e7` |  | `Cmd_Usb`, `Adj_OneCard`, `PM_RTCCheck` | `PM_OneCard_Save_BackUpStep` |
| 748 | `0x2ec` |  | `Adj_AdjDataHandle` | `Adj_AdjDataHandle` |
| 750 | `0x2ee` |  | `TM_ParamSettingLensShading` | — |
| 751 | `0x2ef` |  | `SystemInfoDisplay`, `DefectBin_Get` | `SystemInfoDisplay` |
| 752 | `0x2f0` |  | `Adj_SaveDefocus`, `PM_RTCCheckByManual` | `Cmd_RTCCheckByManual` |
| 754 | `0x2f2` |  | `Adj_SaveDefocus`, `PM_RTCCheckByManual` | `Cmd_RTCCheckByManual` |
| 755 | `0x2f3` |  | `Adj_SaveDefocus`, `PM_RTCCheckByManual` | `Cmd_RTCCheckByManual` |
| 756 | `0x2f4` |  | `Adj_SaveDefocus`, `PM_RTCCheckByManual` | `Cmd_RTCCheckByManual` |
| 761 | `0x2f9` | Zoom backlash | `Adj_Backlash_LogFile` | `FuncAf_SetBacklashValue`, `Adj_Af_BackLashDisplay` |
| 768 | `0x300` |  | `TM_SetBatLevel_Check` | `BatteryConfigGet`, `OIS_Download`, `BatReCheck`, `TimerHandler` +1 |
| 769 | `0x301` |  | `TM_SetBatLevel_Check` | `BatteryConfigGet`, `BatReCheck`, `TimerHandler` |
| 770 | `0x302` |  | `TM_SetBatLevel_Check` | `BatteryConfigGet`, `BatReCheck`, `TimerHandler` |
| 771 | `0x303` |  | `TM_SetBatLevel_Check` | `BatteryConfigGet`, `BatReCheck`, `FlashCharge`, `TimerRecording_CheckBat` +1 |
| 772 | `0x304` |  | `TM_SetBatLevel_Check` | `BatteryConfigGet` |
| 773 | `0x305` |  | `PM_OIS_Centering` | `PM_OIS_Check_HallData` |
| 775 | `0x307` |  | `PM_OIS_Centering` | `PM_OIS_Check_HallData` |
| 777 | `0x309` |  | `PM_OIS_Centering` | `PM_OIS_Check_HallData` |
| 779 | `0x30b` |  | `PM_OIS_Centering` | `PM_OIS_Check_HallData` |
| 781 | `0x30d` |  | `PM_OIS_Centering` | `PM_OIS_Check_HallData` |
| 783 | `0x30f` |  | — | `TM_CheckSupportChinese`, `GetChineseLanguageUseFlag` |
| 784 | `0x310` |  | — | `HCE_SetupTestConstructor` |
| 785 | `0x311` |  | — | `GetUseWiFiCountryChanelFlag` |
| 793 | `0x319` |  | — | `GetUseFWCountryFlag` |
| 795 | `0x31b` |  | `PM_SerialCheck` | — |
| 810 | `0x32a` |  | `PM_SerialCheck` | `PM_SerialCheck`, `SystemInfoDisplay` |
| 811 | `0x32b` | Sample product mode | `MountMedia` | `HCE_ChangeHCEMode4Bootup` |
| 812 | `0x32c` | Accelerometer | `Sub_Accel_CalibrationOffset`, `Adj_AccelCalibOffset` | `Sub_Accel_Check`, `Accel_GetAxisData` |
| 813 | `0x32d` | Accelerometer | `Sub_Accel_CalibrationOffset`, `Adj_AccelCalibOffset` | `Sub_Accel_Check`, `Accel_GetAxisData` |
| 814 | `0x32e` | Accelerometer | `Sub_Accel_CalibrationOffset`, `Adj_AccelCalibOffset` | `Sub_Accel_Check`, `Accel_GetAxisData` |
| 815 | `0x32f` | Accelerometer | `Sub_Accel_SensitivityGet`, `Sub_Accel_CalibrationSensitivity`, `Adj_AccelCalibSensitivity` | `Sub_Accel_Check`, `Sub_Accel_CalibrationOffset`, `Accel_GetRotateInfo`, `Accel_CheckShortCutEnable` +1 |
| 816 | `0x330` | Accelerometer | `Sub_Accel_SensitivityGet`, `Sub_Accel_CalibrationSensitivity`, `Adj_AccelCalibSensitivity` | `Sub_Accel_Check`, `Sub_Accel_CalibrationOffset`, `Accel_GetRotateInfo`, `Accel_CheckShortCutEnable` +1 |
| 817 | `0x331` | Accelerometer | `Sub_Accel_SensitivityGet`, `Adj_AccelCalibSensitivity` | `Sub_Accel_Check`, `Sub_Accel_CalibrationOffset`, `Accel_GetRotateInfo`, `Accel_CheckShortCutEnable` +1 |
| 820 | `0x334` |  | — | `PM_ConfigCheck_Area`, `ui_osd_setup_draw_level1` |
| 821 | `0x335` |  | — | `PM_ConfigCheck_Area`, `ui_osd_setup_draw_level1` |
