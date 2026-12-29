# Files read or written on the memories

[Home](README.md)

All the paths written in plain text in the code. `i:` is the memory in use (normally the card), `c:` is the internal memory, `a:` holds the resources. `%d` and similar are replaced by a number or a name.

**Caution** marks names linked to updating, calibration, configuration or factory tests: do not put those files on the card. No mark does **not** mean a file is harmless. The `ae….txt` files work only together with `aedebug.txt`. More details: [special card files](../analisi/studio/configurazione.md#6-special-files-on-the-card) and [exposure debug files](../analisi/studio/esposizione.md#6-debug-files-aetxt).

## Card or memory in use (`i:`)

| Path | Notes | Functions that use it |
|---|---|---|
| `I:/DATABASE` |  | [`DCMSync::createDB()`](album/funzioni-06.md) |
| `I:/DATABASE/ace.dat` |  | [`DCMSync::createDB()`](album/funzioni-06.md) |
| `I:/DATABASE/ace.log` |  | [`DCMSync::createDB()`](album/funzioni-06.md) |
| `i:\` |  | [`Sub_MakeFullPathName`](fabbrica/funzioni-01.md), [`PM_WavInteractiveTest`](fabbrica/funzioni-01.md) |
| `I:\` |  | [`Ola_Engine_SetupParams`](volti/funzioni-02.md) |
| `I:\%03d_%s_%03d_%03d.raw` |  | [`Ola_ByteImage_WriteData`](volti/funzioni-02.md), [`Ola_ByteImage_ReadData`](volti/funzioni-02.md) |
| `i:\%s` |  | [`Cmd_DataCopy`](fabbrica/funzioni-01.md) |
| `i:\%s_%s_%s_%s_%s_%s.prl` |  | [`AeDebugProgramLine_SP`](esposizione/funzioni-03.md) |
| `i:\%s_FLASH.CSV` | **Caution** | [`AeAdjustFileWritingforStrobo`](esposizione/funzioni-02.md) |
| `i:\%s_IRcheck.CSV` | **Caution** | [`IRCheckAdjustFileWriting`](bianco/funzioni-01.md) |
| `i:\%s_IRIS_SHIFT.csv` | **Caution** | [`AeAdjustFileWritingforMultiIrisShift`](esposizione/funzioni-02.md) |
| `i:\%s_LENS_SHADING.CSV` | **Caution** | [`AeAdjustFileWritingforLensShading_GB`](esposizione/funzioni-02.md) |
| `i:\%s_OB.csv` | **Caution** | [`AeAdjustFileWritingforOB`](esposizione/funzioni-02.md) |
| `i:\%s_SH_CLOSE.CSV` |  | [`AeAdjustFileWritingforShutter`](esposizione/funzioni-02.md) |
| `i:\adjust6.txt` | **Caution** | [`Cmd_RTCCheck`](fabbrica/funzioni-01.md), [`PM_Load`](fabbrica/funzioni-01.md), [`CheckScriptOnDisconnedUSB`](fabbrica/funzioni-01.md) |
| `i:\ADS_TEXT%d_%d.raw` |  | [`ADS_TEXT_YUVSAVE`](scene/funzioni-01.md) |
| `i:\aeblackshutter.txt` | **Caution** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aeconfirmtable.txt` | **Caution**. At least 150 flashes in a row | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aedebug.txt` | Needed by all the other `ae….txt` files; alone it changes nothing | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aedebuglog.txt` |  | [`AeDebugLogWrite`](esposizione/funzioni-01.md) |
| `i:\AeDebugLscRatio.csv` | **Caution** | [`AeDebugFindLSCRatioWideReleaseKey`](esposizione/funzioni-03.md) |
| `i:\AeDebugLscRatio_Zoom%d.csv` | **Caution** | [`AeDebugFindLSCRatioS1`](esposizione/funzioni-03.md) |
| `i:\aedefecttest.txt` | **Caution** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aefindlscratio.txt` | **Caution** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aefindlscratioAuto.txt` | **Caution** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aeflashtable.txt` | **Caution**. At least 150 flashes in a row | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aegetdefectbin.txt` | Copies the defective pixel maps **to** the card | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aegetflashtime.txt` | Records flash timing | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aegetlscbin.txt` | Copies the lens shading tables **to** the card | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aeiso100.txt` | **Caution**. Starts a series of shots | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aeiso100confirm.txt` | **Caution**. Shoots with fixed values | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aelinaerity_result.csv` |  | [`AeAutoLinearityShutterCapt`](esposizione/funzioni-03.md), [`AeAutoLinearityGainCapt`](esposizione/funzioni-03.md) |
| `i:\aelinearity_gain_capt.txt` | **Caution**. Starts a series of shots | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aelinearity_gain_live.txt` | Only shows a text | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aelinearity_shutter_capt.txt` | **Caution**. Starts a series of shots | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aelinearity_shutter_live.txt` | Only shows a text | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aelogwrite.txt` |  | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aelscoff.txt` | **Caution** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aelsctest.txt` | **Caution** | [`AeDebugLSCTestFileRead`](esposizione/funzioni-03.md), [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aeprogramline.txt` |  | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aeprogramline1.txt` |  | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aesetlscbin.txt` | **Caution**. Copies the lens shading tables from the card **into** the camera | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aeshowyrgb.txt` |  | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aesuboff.txt` |  | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\AF%d.CSV` |  | [`Af_Dbg_DataPrtTXT`](fuoco/funzioni-01.md) |
| `i:\ani_upgrade.txt` | **Caution**. Erases the front display memory before checking the images | [`Fpga_BMP_Write`](fabbrica/funzioni-01.md) |
| `i:\ANI_UPGRADE.TXT` | **Caution**. Erases the front display memory before checking the images | [`MountMedia`](camera/funzioni-03.md) |
| `i:\AWBRGB2YUV.txt` | No effect: nothing calls the function that reads it | [`AwbGetRGB2YUV_CCGaimMatrixFromSDCard`](bianco/funzioni-01.md) |
| `i:\C_IELOIS.HEX` | **Caution**. Rewrites the stabilizer program; also at power on (`HCE_OnCreate`) if test point `TEST_TP1` is high | [`OIS_Download`](ottica/funzioni-01.md), [`Init_HmCreate`](comandi/funzioni-01.md) |
| `i:\CHECK_AFSTEP.TXT` | **Caution** | [`Card_CheckADJscript`](camera/funzioni-03.md) |
| `i:\COLUMBUS_IEL.ELF` | **Caution** | [`Cmd_Upgrade_FirmWare`](fabbrica/funzioni-01.md), [`TM_MainFCTUpgradeFirmware`](fabbrica/funzioni-01.md), [`FirmwareUpgrade`](aggiornamento/funzioni-01.md), [`MountMedia`](camera/funzioni-03.md) |
| `i:\COLUMBUS_IEL_ACCEL_CHECK` | **Caution** | [`FileWriteForCheck`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_ACCEL_OFFSET.CSV` | **Caution** | [`FileWriteForOffset`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_ACCEL_SELFTEST.CSV` | **Caution** | [`Adj_AccelSelfTest`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_ACCEL_SENSITIVITY.CSV` | **Caution** | [`Sub_Accel_CalibrationSensitivity`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_ADJ.TXT` | **Caution** | [`PM_Load`](fabbrica/funzioni-01.md), [`TM_FormatExtMedia`](fabbrica/funzioni-01.md), [`Card_CheckADJscript`](camera/funzioni-03.md) |
| `i:\COLUMBUS_IEL_AFSTEP.CSV` |  | [`Adj_Af_Cmd_LogFile`](fuoco/funzioni-01.md) |
| `i:\COLUMBUS_IEL_AuxLED_LV.CSV` |  | [`Adj_Led_Cmd_LogFile`](fuoco/funzioni-01.md) |
| `i:\COLUMBUS_IEL_BACKLASH.CSV` |  | [`Adj_Backlash_LogFile`](fuoco/funzioni-01.md) |
| `i:\COLUMBUS_IEL_BAT.CSV` |  | [`TM_SetBatLevel_Check`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_BURN.CSV` |  | [`FileWritingforBurninCount`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_CCD_GAIN.CSV` |  | [`AeAdjustFileWritingforCCDGain`](esposizione/funzioni-02.md) |
| `i:\COLUMBUS_IEL_Configdata.txt` | **Caution** | [`Cmd_ConfigData_Read`](fabbrica/funzioni-01.md), [`Cmd_ConfigData_Write`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_DAT2.TXT` |  | [`PM_Load`](fabbrica/funzioni-01.md), [`SaveDefocusValue`](fabbrica/funzioni-01.md), [`CheckDefocusFile`](fabbrica/funzioni-01.md), [`CheckScriptOnDisconnedUSB`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_DEFECT.CSV` | **Caution** | [`TM_FileWritingforDefectPixel`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_E2PC.CSV` | **Caution** | [`TM_CheckE2P`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_E2PR.CSV` | **Caution** | [`TM_CheckE2PREAD`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_OIS_CENTERING.CSV` | **Caution** | [`PM_OIS_Centering`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_OIS_EEP.CSV` | **Caution** | [`PM_OIS_EEPROMRead`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_OIS_READ_HALLCENTER.CSV` | **Caution** | [`PM_OIS_write_hallcenter`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_OIS_SYS_CHECK.CSV` | **Caution** | [`PM_OIS_Check`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_PUNT.CSV` | **Caution** | [`Cmd_RtcCheck`](fabbrica/funzioni-01.md), [`Cmd_RTCCheck`](fabbrica/funzioni-01.md), [`Adj_Punt_LogFile`](fuoco/funzioni-01.md) |
| `i:\COLUMBUS_IEL_RTC.CSV` |  | [`Cmd_RTCCheckByManual`](fabbrica/funzioni-01.md), [`Cmd_RtcCheck`](fabbrica/funzioni-01.md), [`Cmd_RTCCheck`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_RTC.TXT` |  | [`Cmd_RtcCheck`](fabbrica/funzioni-01.md), [`PM_Load`](fabbrica/funzioni-01.md), [`SaveDefocusValue`](fabbrica/funzioni-01.md), [`CheckDefocusFile`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_TILT.CSV` | **Caution** | [`Adj_Tilt_ScriptLogFile`](fuoco/funzioni-01.md) |
| `i:\COLUMBUS_IEL_TOUCH.CSV` |  | [`TM_CheckTouchTest`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_VERT.CSV` |  | [`Adj_VertLog`](resa/funzioni-01.md) |
| `i:\COLUMBUS_IELF.ELF` | **Caution** | [`Cmd_Upgrade_FirmWare`](fabbrica/funzioni-01.md), [`TM_MainFCTUpgradeFirmware`](fabbrica/funzioni-01.md), [`FirmwareUpgrade`](aggiornamento/funzioni-01.md) |
| `i:\COLUMBUS_IELSMT.ELF` | **Caution** | [`FirmwareUpgrade`](aggiornamento/funzioni-01.md) |
| `i:\config.txt` | **Caution** | [`Cmd_BackupConfigData`](fabbrica/funzioni-01.md) |
| `i:\config_data.txt` | **Caution** | [`CheckAdjData`](camera/funzioni-03.md) |
| `i:\DATABASE` |  | [`DCM_DeleteFolder`](riproduzione/funzioni-01.md) |
| `i:\DATABASE\ACE.DAT` |  | [`DCM_DeleteFolder`](riproduzione/funzioni-01.md) |
| `i:\DATABASE\ACE.LOG` |  | [`DCM_DeleteFolder`](riproduzione/funzioni-01.md) |
| `I:\DCIM\` |  | [`Ola_Engine_SetupParams`](volti/funzioni-02.md), [`FR_Init`](volti/funzioni-03.md) |
| `i:\DCIM\%03d%5s\RAW_%04d.srw` |  | [`IPC_RawSave`](resa/funzioni-01.md) |
| `I:\DCIM\%03dPHOTO\SAM_%04d.JPG` |  | [`FR_GetFilename`](volti/funzioni-03.md) |
| `I:\DCIM\%03dSSCAM\SDC1%04d.JPG` |  | [`FR_GetFilename`](volti/funzioni-03.md) |
| `I:\DCIM\100SSCAM\SI850001.JPG` |  | [`TM_MainFCTFormatResidentMem`](fabbrica/funzioni-01.md) |
| `I:\DCIM\100SSCAM\SI850002.JPG` |  | [`TM_MainFCTFormatResidentMem`](fabbrica/funzioni-01.md) |
| `I:\DCIM\frdb.db` |  | [`FR_GetFaceNum_WithoutEngine`](volti/funzioni-03.md) |
| `i:\default_BG.b18` | **Caution**. `FpgaBmpWrite` erases the whole front display memory | [`FpgaBmpWrite`](display/funzioni-02.md) |
| `I:\DEFECTIVEPIXEL` | **Caution** | [`AeDebugGetDefectBin`](esposizione/funzioni-03.md) |
| `I:\DEFECTIVEPIXEL0.BIN` | **Caution** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`CopyDirectFsFile`](aggiornamento/funzioni-01.md), [`DefectBin_Get`](aggiornamento/funzioni-01.md), [`DefectBin_Set`](aggiornamento/funzioni-01.md) +1 |
| `I:\DEFECTIVEPIXEL1.BIN` | **Caution** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`CopyDirectFsFile`](aggiornamento/funzioni-01.md), [`DefectBin_Get`](aggiornamento/funzioni-01.md), [`DefectBin_Set`](aggiornamento/funzioni-01.md) |
| `I:\DEFECTIVEPIXVD` | **Caution** | [`AeDebugGetDefectBin`](esposizione/funzioni-03.md) |
| `I:\DEFECTIVEPIXVD0.BIN` | **Caution** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`DefectBin_Get`](aggiornamento/funzioni-01.md), [`DefectBin_Set`](aggiornamento/funzioni-01.md), [`RestoreADJData`](aggiornamento/funzioni-01.md) |
| `I:\DEFECTIVEPIXVD2.BIN` | **Caution** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`DefectBin_Set`](aggiornamento/funzioni-01.md), [`RestoreADJData`](aggiornamento/funzioni-01.md) |
| `i:\DSC_Log.txt` |  | [`LogFile_CheckScript`](fabbrica/funzioni-02.md) |
| `i:\FWUP.TXT` | **Caution** | [`MountMedia`](camera/funzioni-03.md) |
| `i:\gun.bmp` |  | [`Bitmap_Convert24bitRGBTo18Data`](display/funzioni-02.md) |
| `i:\ipc_d` | Enables RAW if it contains `save raw mode` | [`IPC_LoadDebugScript`](resa/funzioni-01.md) |
| `I:\LSCLUT` | **Caution** | [`AeDebugSetLscBin`](esposizione/funzioni-03.md), [`AeDebugGetLscBin`](esposizione/funzioni-03.md) |
| `I:\LSCLUT%d.BIN` | **Caution** | [`LscLutBinFileSave`](aggiornamento/funzioni-01.md) |
| `I:\LSCLUT0.BIN` | **Caution** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`CopyDirectFsFile`](aggiornamento/funzioni-01.md), [`DefectBin_Set`](aggiornamento/funzioni-01.md) |
| `I:\Main.sort.txt` |  | [`ExtractMainSort`](camera/funzioni-02.md) |
| `i:\MISC\Autprint.mrk` |  | [`DPOF_Init`](riproduzione/funzioni-01.md) |
| `i:\nand_test.jpg` |  | [`PM_CheckMCPError`](fabbrica/funzioni-01.md) |
| `i:\ND%d.CSV` |  | [`Af_Dbg_DataPrtND`](fuoco/funzioni-01.md) |
| `i:\PUNT_INFO.CSV` | **Caution** | [`Adj_Af_LogSaveCurrentPuntInfo`](fuoco/funzioni-01.md) |
| `i:\qa.txt` | **Caution**. Read when the settings open: starts a language test | [`UI_Check_OSD_Language`](interfaccia/funzioni-03.md) |
| `i:\RESET_ONECARD.TXT` | **Caution** | [`Adj_OneCard`](fabbrica/funzioni-01.md) |
| `I:\rfstest.bin` | **Caution** | [`MonitorReadFs`](monitor/funzioni-01.md) |
| `i:\SampleProductOff.txt` | **Caution** | [`MountMedia`](camera/funzioni-03.md) |
| `i:\SampleProductOn.txt` | **Caution** | [`MountMedia`](camera/funzioni-03.md) |
| `i:\SAMSUNG_DSC_LOG_FILE.TXT` |  | [`LogFile_CheckScript`](fabbrica/funzioni-02.md) |
| `i:\Tautology.txt` | **Caution** | [`Tautology_StartThread`](fabbrica/funzioni-01.md) |
| `i:\test.raw` | Image loaded by `load raw mode` | [`IPC_RawLoad`](resa/funzioni-01.md) |
| `i:\test.wav` |  | [`Cmd_Play`](fabbrica/funzioni-01.md) |
| `i:\test.WAV` |  | [`TM_FormatExtMedia`](fabbrica/funzioni-01.md) |
| `i:\TestForte.txt` | **Caution**. Same as `WDM.txt` | [`MountMedia`](camera/funzioni-03.md) |
| `i:\Thumb_%d.RAW` |  | [`FR_test_main`](volti/funzioni-03.md) |
| `i:\TILTDIFF.CSV` | **Caution** | [`Adj_Tilt_StepDiffLogFile`](fuoco/funzioni-01.md) |
| `i:\TOP.dat` |  | [`read_file_sram`](fabbrica/funzioni-02.md) |
| `i:\up.grade` | **Caution** | [`MountMedia`](camera/funzioni-03.md) |
| `i:\userarea_dump.csv` |  | [`NAND_DumpMirroredBlock`](fabbrica/funzioni-01.md) |
| `i:\userarea_dump.txt` |  | [`Cmd_UserArea_CompareFile`](fabbrica/funzioni-01.md) |
| `i:\WDM.txt` | **Caution**. Enables [USB remote control](controllo-remoto-usb.md) | [`MountMedia`](camera/funzioni-03.md) |
| `I:\wfstest1.bin` | **Caution** | [`MonitorWriteFs`](monitor/funzioni-01.md) |

## Internal memory (`c:`)

| Path | Notes | Functions that use it |
|---|---|---|
| `c:\` |  | [`Sub_MakeFullPathName`](fabbrica/funzioni-01.md) |
| `C:\%s\%s\%s%04d.JPG` |  | [`Recycle_DeleteFile`](riproduzione/funzioni-01.md) |
| `C:\cd.iso` |  | [`Built_in_PC_SW`](usb/funzioni-02.md) |
| `C:\DefectivePixel` | **Caution** | [`DpcCalib`](piattaforma/funzioni-03.md), [`ApsPreLoadDpcResFile`](piattaforma/funzioni-03.md), [`ApsReleaseDpcResFile`](piattaforma/funzioni-03.md), [`RebuildDpcTable`](piattaforma/funzioni-03.md) +1 |
| `C:\DEFECTIVEPIXEL` | **Caution** | [`AeDebugGetDefectBin`](esposizione/funzioni-03.md) |
| `C:\DefectivePixel.BIN` | **Caution** | [`CaptureDphcLoad`](scatto/funzioni-01.md) |
| `c:\DEFECTIVEPIXEL0.BIN` | **Caution** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`SystemInfoDisplay`](aggiornamento/funzioni-01.md), [`Init_LoadResource`](comandi/funzioni-01.md) |
| `C:\DEFECTIVEPIXEL0.BIN` | **Caution** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`CopyDirectFsFile`](aggiornamento/funzioni-01.md), [`DefectBin_Get`](aggiornamento/funzioni-01.md), [`DefectBin_Set`](aggiornamento/funzioni-01.md) |
| `C:\DefectivePixel1.bin` | **Caution** | [`TM_CheckDefectPixel`](esposizione/funzioni-02.md) |
| `c:\DEFECTIVEPIXEL1.BIN` | **Caution** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`SystemInfoDisplay`](aggiornamento/funzioni-01.md), [`Init_LoadResource`](comandi/funzioni-01.md) |
| `C:\DEFECTIVEPIXEL1.BIN` | **Caution** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`CopyDirectFsFile`](aggiornamento/funzioni-01.md), [`DefectBin_Get`](aggiornamento/funzioni-01.md), [`DefectBin_Set`](aggiornamento/funzioni-01.md) |
| `C:\DefectivePixVd` | **Caution** | [`DpcCalib`](piattaforma/funzioni-03.md), [`ApsPreLoadDpcResFile`](piattaforma/funzioni-03.md), [`ApsReleaseDpcResFile`](piattaforma/funzioni-03.md), [`RebuildDpcTable`](piattaforma/funzioni-03.md) |
| `C:\DEFECTIVEPIXVD` | **Caution** | [`AeDebugGetDefectBin`](esposizione/funzioni-03.md) |
| `C:\DEFECTIVEPIXVD%d.BIN` | **Caution** | [`AeModifyDefectBin`](esposizione/funzioni-03.md) |
| `C:\DefectivePixVd0.bin` | **Caution** | [`TM_CheckDefectPixel`](esposizione/funzioni-02.md) |
| `c:\DEFECTIVEPIXVD0.BIN` | **Caution** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`SystemInfoDisplay`](aggiornamento/funzioni-01.md), [`Init_LoadResource`](comandi/funzioni-01.md) |
| `C:\DEFECTIVEPIXVD0.BIN` | **Caution** | [`DefectBin_Get`](aggiornamento/funzioni-01.md), [`DefectBin_Set`](aggiornamento/funzioni-01.md) |
| `C:\DefectivePixVd2.bin` | **Caution** | [`TM_CheckDefectPixel`](esposizione/funzioni-02.md) |
| `c:\DEFECTIVEPIXVD2.BIN` | **Caution** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`SystemInfoDisplay`](aggiornamento/funzioni-01.md), [`Init_LoadResource`](comandi/funzioni-01.md) |
| `C:\DEFECTIVEPIXVD2.BIN` | **Caution** | [`DefectBin_Get`](aggiornamento/funzioni-01.md), [`DefectBin_Set`](aggiornamento/funzioni-01.md) |
| `C:\FSP.BIN` | **Caution** | [`AppCsUpdateFsp`](piattaforma/funzioni-02.md), [`AppCsRestore`](piattaforma/funzioni-02.md) |
| `C:\LSCLUT` | **Caution** | [`WriteLscRes`](immagine/funzioni-01.md), [`AppLoadLscLut`](piattaforma/funzioni-04.md), [`AeDebugSetLscBin`](esposizione/funzioni-03.md), [`AeDebugGetLscBin`](esposizione/funzioni-03.md) |
| `C:\LSCLUT%d,BIN` | **Caution** | [`TM_CheckLensShading`](esposizione/funzioni-02.md) |
| `C:\LSCLUT%d.BIN` | **Caution** | [`AeAddLoadPercentToLSCBin`](esposizione/funzioni-02.md), [`AeHWReadLensShadingLutFile`](esposizione/funzioni-02.md), [`AeCheckLensShadingLut`](esposizione/funzioni-02.md) |
| `c:\LSCLUT%d.BIN` | **Caution** | [`Init_LoadResource`](comandi/funzioni-01.md) |
| `c:\LSCLUT0.BIN` | **Caution** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`SystemInfoDisplay`](aggiornamento/funzioni-01.md) |
| `C:\LSCLUT0.BIN` | **Caution** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`CopyDirectFsFile`](aggiornamento/funzioni-01.md), [`LscLutBinFileSave`](aggiornamento/funzioni-01.md), [`DefectBin_Set`](aggiornamento/funzioni-01.md) |

## Resources (`a:`)

| Path | Notes | Functions that use it |
|---|---|---|
| `A:\ADC.BIN` | **Caution** | [`Init`](piattaforma/funzioni-01.md) |
| `A:\ADC.CamonG.BIN` | **Caution** | [`Init`](piattaforma/funzioni-01.md) |
| `A:\AE.BIN` | **Caution** | [`AeInit`](piattaforma/funzioni-03.md) |
| `A:\AF.BIN` | **Caution** | [`AfInit`](piattaforma/funzioni-01.md) |
| `A:\AGC.BIN` | **Caution** | [`AppSensorLoadTables`](piattaforma/funzioni-02.md) |
| `A:\AGC1.BIN` | **Caution** | [`AppSensorLoadTables`](piattaforma/funzioni-02.md) |
| `A:\AGCCFG.BIN` | **Caution** | [`AppSensorLoadTables`](piattaforma/funzioni-02.md) |
| `A:\AviModelStr.BIN` | **Caution** | [`ApsAviCloseMov`](video/funzioni-05.md), [`ApsAviOpenFileRead`](video/funzioni-05.md) |
| `A:\AviStrlStr.BIN` | **Caution** | [`ApsAviOpenFileRead`](video/funzioni-05.md) |
| `A:\AviStrnStr.BIN` | **Caution** | [`ApsAviOpenFileRead`](video/funzioni-05.md) |
| `A:\AWBCFG.BIN` | **Caution** | [`AwbInit`](piattaforma/funzioni-04.md) |
| `A:\AWBSETTINGS.BIN` | **Caution** | [`AwbInit`](piattaforma/funzioni-04.md) |
| `A:\b2u.dat` |  | [`DirectLoadDatabaseConvertEx`](piattaforma/funzioni-02.md) |
| `A:\BASENLGF` |  | [`ConvertImgProcStructToPathParam`](piattaforma/funzioni-03.md) |
| `A:\CTLUT` |  | [`AwbLoadCtcTable`](piattaforma/funzioni-04.md) |
| `A:\DLUT.BIN` | **Caution** | [`AwbInit`](piattaforma/funzioni-04.md) |
| `A:\Eps_GCPN.BIN` | **Caution** | [`AppLoadEpsonGcpXscl`](piattaforma/funzioni-03.md) |
| `A:\Eps_XSCL.BIN` | **Caution** | [`AppLoadEpsonGcpXscl`](piattaforma/funzioni-03.md) |
| `A:\g2u.dat` |  | [`DirectLoadDatabaseConvertEx`](piattaforma/funzioni-02.md) |
| `A:\GAMMADDE1.BIN` | **Caution** | [`AppLoadDdeGamma`](piattaforma/funzioni-03.md) |
| `A:\GAMMALUT` |  | [`AppLoadAndConvertGamma`](piattaforma/funzioni-04.md) |
| `A:\gbk2u.dat` |  | [`DirectLoadDatabaseConvertEx`](piattaforma/funzioni-02.md) |
| `A:\han2u.dat` |  | [`DirectLoadDatabaseConvertEx`](piattaforma/funzioni-02.md) |
| `A:\JPEG\` |  | [`MonitorGdiDrawJpeg`](camera/funzioni-01.md) |
| `A:\Jpeg\` |  | [`MonitorPframe`](camera/funzioni-01.md) |
| `A:\LCLUT` |  | [`AppLoadLcLutResource`](piattaforma/funzioni-04.md) |
| `A:\Main.sort.txt` |  | [`MonitorGetSymbolAddress`](monitor/funzioni-01.md), [`ExtractMainSort`](camera/funzioni-02.md) |
| `A:\MEDIAFORMAT.BIN` | **Caution** | [`AppMediaFormat`](piattaforma/funzioni-04.md) |
| `A:\PW_Res.bin` | **Caution** | [`_osd_init_essential`](interfaccia/funzioni-01.md) |
| `A:\sjis2u.dat` |  | [`DirectLoadDatabaseConvertEx`](piattaforma/funzioni-02.md) |
| `A:\TG.BIN` | **Caution** | [`AppSensorLoadTables`](piattaforma/funzioni-02.md) |
| `A:\TG1.BIN` | **Caution** | [`AppSensorLoadTables`](piattaforma/funzioni-02.md) |
| `A:\TGCFG.BIN` | **Caution** | [`AppSensorLoadTables`](piattaforma/funzioni-02.md) |
| `A:\u2b.dat` |  | [`DirectLoadDatabaseConvertEx`](piattaforma/funzioni-02.md) |
| `A:\UsbDevDesc.BIN` | **Caution** | [`AgentCreateUsbDescriptor`](usb/funzioni-02.md) |
| `A:\UsbModeDesc.BIN` | **Caution** | [`AgentCreateUsbDescriptor`](usb/funzioni-02.md) |
| `A:\UsbMSInqStr.BIN` | **Caution** | [`UfiCmdHandler`](usb/funzioni-02.md) |
| `A:\UsbStrings.BIN` | **Caution** | [`AgentLoadUsbString`](usb/funzioni-02.md) |
| `A:\VidSize.BIN` | **Caution** | [`AppPcVideoGetCapImgSize`](video/funzioni-05.md), [`AppPcVideoSetStreamConfig`](video/funzioni-05.md) |
| `A:\WavExif.BIN` | **Caution** | [`ApsWavReadResourceWavExif`](piattaforma/funzioni-01.md) |
| `A:\YLUT.BIN` | **Caution** | [`AwbInit`](piattaforma/funzioni-04.md) |
