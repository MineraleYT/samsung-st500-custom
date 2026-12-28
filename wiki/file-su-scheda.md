# File letti o scritti sulle memorie

[Inizio](README.md)

Tutti i percorsi scritti in chiaro nel codice. `i:` è la memoria in uso (di norma la scheda), `c:` è la memoria interna, `a:` contiene le risorse. `%d` e simili vengono sostituiti con un numero o un nome.

**Attenzione** segnala nomi collegati ad aggiornamento, taratura, configurazione o prove di fabbrica: non mettere quei file sulla scheda. L'assenza dell'avviso **non** garantisce che un file sia innocuo. `aeconfirmtable.txt` fa partire almeno 150 lampi, `default_BG.b18` cancella la memoria dello schermo frontale, `ANI_UPGRADE.TXT` cancella prima di controllare le immagini. `aegetlscbin.txt` e `aegetdefectbin.txt` copiano la taratura verso la scheda; `aesetlscbin.txt` fa il contrario.

## Scheda o memoria in uso (`i:`)

| Percorso | Avviso | Funzioni che lo usano |
|---|---|---|
| `I:/DATABASE` |  | [`DCMSync::createDB()`](album/funzioni-06.md) |
| `I:/DATABASE/ace.dat` |  | [`DCMSync::createDB()`](album/funzioni-06.md) |
| `I:/DATABASE/ace.log` |  | [`DCMSync::createDB()`](album/funzioni-06.md) |
| `i:\` |  | [`Sub_MakeFullPathName`](fabbrica/funzioni-01.md), [`PM_WavInteractiveTest`](fabbrica/funzioni-01.md) |
| `I:\` |  | [`Ola_Engine_SetupParams`](volti/funzioni-02.md) |
| `I:\%03d_%s_%03d_%03d.raw` |  | [`Ola_ByteImage_WriteData`](volti/funzioni-02.md), [`Ola_ByteImage_ReadData`](volti/funzioni-02.md) |
| `i:\%s` |  | [`Cmd_DataCopy`](fabbrica/funzioni-01.md) |
| `i:\%s_%s_%s_%s_%s_%s.prl` |  | [`AeDebugProgramLine_SP`](esposizione/funzioni-03.md) |
| `i:\%s_FLASH.CSV` | **Attenzione** | [`AeAdjustFileWritingforStrobo`](esposizione/funzioni-02.md) |
| `i:\%s_IRcheck.CSV` | **Attenzione** | [`IRCheckAdjustFileWriting`](bianco/funzioni-01.md) |
| `i:\%s_IRIS_SHIFT.csv` | **Attenzione** | [`AeAdjustFileWritingforMultiIrisShift`](esposizione/funzioni-02.md) |
| `i:\%s_LENS_SHADING.CSV` | **Attenzione** | [`AeAdjustFileWritingforLensShading_GB`](esposizione/funzioni-02.md) |
| `i:\%s_OB.csv` | **Attenzione** | [`AeAdjustFileWritingforOB`](esposizione/funzioni-02.md) |
| `i:\%s_SH_CLOSE.CSV` |  | [`AeAdjustFileWritingforShutter`](esposizione/funzioni-02.md) |
| `i:\adjust6.txt` | **Attenzione** | [`Cmd_RTCCheck`](fabbrica/funzioni-01.md), [`PM_Load`](fabbrica/funzioni-01.md), [`CheckScriptOnDisconnedUSB`](fabbrica/funzioni-01.md) |
| `i:\ADS_TEXT%d_%d.raw` |  | [`ADS_TEXT_YUVSAVE`](scene/funzioni-01.md) |
| `i:\aeblackshutter.txt` | **Attenzione** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aeconfirmtable.txt` | **Attenzione** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aedebug.txt` | **Attenzione** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aedebuglog.txt` |  | [`AeDebugLogWrite`](esposizione/funzioni-01.md) |
| `i:\AeDebugLscRatio.csv` | **Attenzione** | [`AeDebugFindLSCRatioWideReleaseKey`](esposizione/funzioni-03.md) |
| `i:\AeDebugLscRatio_Zoom%d.csv` | **Attenzione** | [`AeDebugFindLSCRatioS1`](esposizione/funzioni-03.md) |
| `i:\aedefecttest.txt` | **Attenzione** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aefindlscratio.txt` | **Attenzione** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aefindlscratioAuto.txt` | **Attenzione** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aeflashtable.txt` | **Attenzione** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aegetdefectbin.txt` | **Attenzione** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aegetflashtime.txt` | **Attenzione** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aegetlscbin.txt` | **Attenzione** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aeiso100.txt` | **Attenzione** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aeiso100confirm.txt` | **Attenzione** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aelinaerity_result.csv` |  | [`AeAutoLinearityShutterCapt`](esposizione/funzioni-03.md), [`AeAutoLinearityGainCapt`](esposizione/funzioni-03.md) |
| `i:\aelinearity_gain_capt.txt` | **Attenzione** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aelinearity_gain_live.txt` | **Attenzione** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aelinearity_shutter_capt.txt` | **Attenzione** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aelinearity_shutter_live.txt` | **Attenzione** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aelogwrite.txt` |  | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aelscoff.txt` | **Attenzione** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aelsctest.txt` | **Attenzione** | [`AeDebugLSCTestFileRead`](esposizione/funzioni-03.md), [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aeprogramline.txt` |  | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aeprogramline1.txt` |  | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aesetlscbin.txt` | **Attenzione** | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aeshowyrgb.txt` |  | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\aesuboff.txt` |  | [`AeDebugInit`](esposizione/funzioni-03.md) |
| `i:\AF%d.CSV` |  | [`Af_Dbg_DataPrtTXT`](fuoco/funzioni-01.md) |
| `i:\ani_upgrade.txt` | **Attenzione** | [`Fpga_BMP_Write`](fabbrica/funzioni-01.md) |
| `i:\ANI_UPGRADE.TXT` | **Attenzione** | [`MountMedia`](camera/funzioni-03.md) |
| `i:\AWBRGB2YUV.txt` |  | [`AwbGetRGB2YUV_CCGaimMatrixFromSDCard`](bianco/funzioni-01.md) |
| `i:\C_IELOIS.HEX` | **Attenzione** | [`OIS_Download`](ottica/funzioni-01.md), [`Init_HmCreate`](comandi/funzioni-01.md) |
| `i:\CHECK_AFSTEP.TXT` | **Attenzione** | [`Card_CheckADJscript`](camera/funzioni-03.md) |
| `i:\COLUMBUS_IEL.ELF` | **Attenzione** | [`Cmd_Upgrade_FirmWare`](fabbrica/funzioni-01.md), [`TM_MainFCTUpgradeFirmware`](fabbrica/funzioni-01.md), [`FirmwareUpgrade`](aggiornamento/funzioni-01.md), [`MountMedia`](camera/funzioni-03.md) |
| `i:\COLUMBUS_IEL_ACCEL_CHECK` | **Attenzione** | [`FileWriteForCheck`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_ACCEL_OFFSET.CSV` | **Attenzione** | [`FileWriteForOffset`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_ACCEL_SELFTEST.CSV` | **Attenzione** | [`Adj_AccelSelfTest`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_ACCEL_SENSITIVITY.CSV` | **Attenzione** | [`Sub_Accel_CalibrationSensitivity`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_ADJ.TXT` | **Attenzione** | [`PM_Load`](fabbrica/funzioni-01.md), [`TM_FormatExtMedia`](fabbrica/funzioni-01.md), [`Card_CheckADJscript`](camera/funzioni-03.md) |
| `i:\COLUMBUS_IEL_AFSTEP.CSV` |  | [`Adj_Af_Cmd_LogFile`](fuoco/funzioni-01.md) |
| `i:\COLUMBUS_IEL_AuxLED_LV.CSV` |  | [`Adj_Led_Cmd_LogFile`](fuoco/funzioni-01.md) |
| `i:\COLUMBUS_IEL_BACKLASH.CSV` |  | [`Adj_Backlash_LogFile`](fuoco/funzioni-01.md) |
| `i:\COLUMBUS_IEL_BAT.CSV` |  | [`TM_SetBatLevel_Check`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_BURN.CSV` |  | [`FileWritingforBurninCount`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_CCD_GAIN.CSV` |  | [`AeAdjustFileWritingforCCDGain`](esposizione/funzioni-02.md) |
| `i:\COLUMBUS_IEL_Configdata.txt` | **Attenzione** | [`Cmd_ConfigData_Read`](fabbrica/funzioni-01.md), [`Cmd_ConfigData_Write`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_DAT2.TXT` |  | [`PM_Load`](fabbrica/funzioni-01.md), [`SaveDefocusValue`](fabbrica/funzioni-01.md), [`CheckDefocusFile`](fabbrica/funzioni-01.md), [`CheckScriptOnDisconnedUSB`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_DEFECT.CSV` | **Attenzione** | [`TM_FileWritingforDefectPixel`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_E2PC.CSV` | **Attenzione** | [`TM_CheckE2P`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_E2PR.CSV` | **Attenzione** | [`TM_CheckE2PREAD`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_OIS_CENTERING.CSV` | **Attenzione** | [`PM_OIS_Centering`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_OIS_EEP.CSV` | **Attenzione** | [`PM_OIS_EEPROMRead`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_OIS_READ_HALLCENTER.CSV` | **Attenzione** | [`PM_OIS_write_hallcenter`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_OIS_SYS_CHECK.CSV` | **Attenzione** | [`PM_OIS_Check`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_PUNT.CSV` | **Attenzione** | [`Cmd_RtcCheck`](fabbrica/funzioni-01.md), [`Cmd_RTCCheck`](fabbrica/funzioni-01.md), [`Adj_Punt_LogFile`](fuoco/funzioni-01.md) |
| `i:\COLUMBUS_IEL_RTC.CSV` |  | [`Cmd_RTCCheckByManual`](fabbrica/funzioni-01.md), [`Cmd_RtcCheck`](fabbrica/funzioni-01.md), [`Cmd_RTCCheck`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_RTC.TXT` |  | [`Cmd_RtcCheck`](fabbrica/funzioni-01.md), [`PM_Load`](fabbrica/funzioni-01.md), [`SaveDefocusValue`](fabbrica/funzioni-01.md), [`CheckDefocusFile`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_TILT.CSV` | **Attenzione** | [`Adj_Tilt_ScriptLogFile`](fuoco/funzioni-01.md) |
| `i:\COLUMBUS_IEL_TOUCH.CSV` |  | [`TM_CheckTouchTest`](fabbrica/funzioni-01.md) |
| `i:\COLUMBUS_IEL_VERT.CSV` |  | [`Adj_VertLog`](resa/funzioni-01.md) |
| `i:\COLUMBUS_IELF.ELF` | **Attenzione** | [`Cmd_Upgrade_FirmWare`](fabbrica/funzioni-01.md), [`TM_MainFCTUpgradeFirmware`](fabbrica/funzioni-01.md), [`FirmwareUpgrade`](aggiornamento/funzioni-01.md) |
| `i:\COLUMBUS_IELSMT.ELF` | **Attenzione** | [`FirmwareUpgrade`](aggiornamento/funzioni-01.md) |
| `i:\config.txt` | **Attenzione** | [`Cmd_BackupConfigData`](fabbrica/funzioni-01.md) |
| `i:\config_data.txt` | **Attenzione** | [`CheckAdjData`](camera/funzioni-03.md) |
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
| `i:\default_BG.b18` | **Attenzione** | [`FpgaBmpWrite`](display/funzioni-02.md) |
| `I:\DEFECTIVEPIXEL` | **Attenzione** | [`AeDebugGetDefectBin`](esposizione/funzioni-03.md) |
| `I:\DEFECTIVEPIXEL0.BIN` | **Attenzione** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`CopyDirectFsFile`](aggiornamento/funzioni-01.md), [`DefectBin_Get`](aggiornamento/funzioni-01.md), [`DefectBin_Set`](aggiornamento/funzioni-01.md) +1 |
| `I:\DEFECTIVEPIXEL1.BIN` | **Attenzione** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`CopyDirectFsFile`](aggiornamento/funzioni-01.md), [`DefectBin_Get`](aggiornamento/funzioni-01.md), [`DefectBin_Set`](aggiornamento/funzioni-01.md) |
| `I:\DEFECTIVEPIXVD` | **Attenzione** | [`AeDebugGetDefectBin`](esposizione/funzioni-03.md) |
| `I:\DEFECTIVEPIXVD0.BIN` | **Attenzione** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`DefectBin_Get`](aggiornamento/funzioni-01.md), [`DefectBin_Set`](aggiornamento/funzioni-01.md), [`RestoreADJData`](aggiornamento/funzioni-01.md) |
| `I:\DEFECTIVEPIXVD2.BIN` | **Attenzione** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`DefectBin_Set`](aggiornamento/funzioni-01.md), [`RestoreADJData`](aggiornamento/funzioni-01.md) |
| `i:\DSC_Log.txt` |  | [`LogFile_CheckScript`](fabbrica/funzioni-02.md) |
| `i:\FWUP.TXT` | **Attenzione** | [`MountMedia`](camera/funzioni-03.md) |
| `i:\gun.bmp` |  | [`Bitmap_Convert24bitRGBTo18Data`](display/funzioni-02.md) |
| `i:\ipc_d` |  | [`IPC_LoadDebugScript`](resa/funzioni-01.md) |
| `I:\LSCLUT` | **Attenzione** | [`AeDebugSetLscBin`](esposizione/funzioni-03.md), [`AeDebugGetLscBin`](esposizione/funzioni-03.md) |
| `I:\LSCLUT%d.BIN` | **Attenzione** | [`LscLutBinFileSave`](aggiornamento/funzioni-01.md) |
| `I:\LSCLUT0.BIN` | **Attenzione** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`CopyDirectFsFile`](aggiornamento/funzioni-01.md), [`DefectBin_Set`](aggiornamento/funzioni-01.md) |
| `I:\Main.sort.txt` |  | [`ExtractMainSort`](camera/funzioni-02.md) |
| `i:\MISC\Autprint.mrk` |  | [`DPOF_Init`](riproduzione/funzioni-01.md) |
| `i:\nand_test.jpg` |  | [`PM_CheckMCPError`](fabbrica/funzioni-01.md) |
| `i:\ND%d.CSV` |  | [`Af_Dbg_DataPrtND`](fuoco/funzioni-01.md) |
| `i:\PUNT_INFO.CSV` | **Attenzione** | [`Adj_Af_LogSaveCurrentPuntInfo`](fuoco/funzioni-01.md) |
| `i:\qa.txt` | **Attenzione** | [`UI_Check_OSD_Language`](interfaccia/funzioni-03.md) |
| `i:\RESET_ONECARD.TXT` | **Attenzione** | [`Adj_OneCard`](fabbrica/funzioni-01.md) |
| `I:\rfstest.bin` | **Attenzione** | [`MonitorReadFs`](monitor/funzioni-01.md) |
| `i:\SampleProductOff.txt` | **Attenzione** | [`MountMedia`](camera/funzioni-03.md) |
| `i:\SampleProductOn.txt` | **Attenzione** | [`MountMedia`](camera/funzioni-03.md) |
| `i:\SAMSUNG_DSC_LOG_FILE.TXT` |  | [`LogFile_CheckScript`](fabbrica/funzioni-02.md) |
| `i:\Tautology.txt` | **Attenzione** | [`Tautology_StartThread`](fabbrica/funzioni-01.md) |
| `i:\test.raw` |  | [`IPC_RawLoad`](resa/funzioni-01.md) |
| `i:\test.wav` |  | [`Cmd_Play`](fabbrica/funzioni-01.md) |
| `i:\test.WAV` |  | [`TM_FormatExtMedia`](fabbrica/funzioni-01.md) |
| `i:\TestForte.txt` | **Attenzione** | [`MountMedia`](camera/funzioni-03.md) |
| `i:\Thumb_%d.RAW` |  | [`FR_test_main`](volti/funzioni-03.md) |
| `i:\TILTDIFF.CSV` | **Attenzione** | [`Adj_Tilt_StepDiffLogFile`](fuoco/funzioni-01.md) |
| `i:\TOP.dat` |  | [`read_file_sram`](fabbrica/funzioni-02.md) |
| `i:\up.grade` | **Attenzione** | [`MountMedia`](camera/funzioni-03.md) |
| `i:\userarea_dump.csv` |  | [`NAND_DumpMirroredBlock`](fabbrica/funzioni-01.md) |
| `i:\userarea_dump.txt` |  | [`Cmd_UserArea_CompareFile`](fabbrica/funzioni-01.md) |
| `i:\WDM.txt` | **Attenzione** | [`MountMedia`](camera/funzioni-03.md) |
| `I:\wfstest1.bin` | **Attenzione** | [`MonitorWriteFs`](monitor/funzioni-01.md) |

## Memoria interna (`c:`)

| Percorso | Avviso | Funzioni che lo usano |
|---|---|---|
| `c:\` |  | [`Sub_MakeFullPathName`](fabbrica/funzioni-01.md) |
| `C:\%s\%s\%s%04d.JPG` |  | [`Recycle_DeleteFile`](riproduzione/funzioni-01.md) |
| `C:\cd.iso` |  | [`Built_in_PC_SW`](usb/funzioni-02.md) |
| `C:\DefectivePixel` | **Attenzione** | [`DpcCalib`](piattaforma/funzioni-03.md), [`ApsPreLoadDpcResFile`](piattaforma/funzioni-03.md), [`ApsReleaseDpcResFile`](piattaforma/funzioni-03.md), [`RebuildDpcTable`](piattaforma/funzioni-03.md) +1 |
| `C:\DEFECTIVEPIXEL` | **Attenzione** | [`AeDebugGetDefectBin`](esposizione/funzioni-03.md) |
| `C:\DefectivePixel.BIN` | **Attenzione** | [`CaptureDphcLoad`](scatto/funzioni-01.md) |
| `c:\DEFECTIVEPIXEL0.BIN` | **Attenzione** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`SystemInfoDisplay`](aggiornamento/funzioni-01.md), [`Init_LoadResource`](comandi/funzioni-01.md) |
| `C:\DEFECTIVEPIXEL0.BIN` | **Attenzione** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`CopyDirectFsFile`](aggiornamento/funzioni-01.md), [`DefectBin_Get`](aggiornamento/funzioni-01.md), [`DefectBin_Set`](aggiornamento/funzioni-01.md) |
| `C:\DefectivePixel1.bin` | **Attenzione** | [`TM_CheckDefectPixel`](esposizione/funzioni-02.md) |
| `c:\DEFECTIVEPIXEL1.BIN` | **Attenzione** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`SystemInfoDisplay`](aggiornamento/funzioni-01.md), [`Init_LoadResource`](comandi/funzioni-01.md) |
| `C:\DEFECTIVEPIXEL1.BIN` | **Attenzione** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`CopyDirectFsFile`](aggiornamento/funzioni-01.md), [`DefectBin_Get`](aggiornamento/funzioni-01.md), [`DefectBin_Set`](aggiornamento/funzioni-01.md) |
| `C:\DefectivePixVd` | **Attenzione** | [`DpcCalib`](piattaforma/funzioni-03.md), [`ApsPreLoadDpcResFile`](piattaforma/funzioni-03.md), [`ApsReleaseDpcResFile`](piattaforma/funzioni-03.md), [`RebuildDpcTable`](piattaforma/funzioni-03.md) |
| `C:\DEFECTIVEPIXVD` | **Attenzione** | [`AeDebugGetDefectBin`](esposizione/funzioni-03.md) |
| `C:\DEFECTIVEPIXVD%d.BIN` | **Attenzione** | [`AeModifyDefectBin`](esposizione/funzioni-03.md) |
| `C:\DefectivePixVd0.bin` | **Attenzione** | [`TM_CheckDefectPixel`](esposizione/funzioni-02.md) |
| `c:\DEFECTIVEPIXVD0.BIN` | **Attenzione** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`SystemInfoDisplay`](aggiornamento/funzioni-01.md), [`Init_LoadResource`](comandi/funzioni-01.md) |
| `C:\DEFECTIVEPIXVD0.BIN` | **Attenzione** | [`DefectBin_Get`](aggiornamento/funzioni-01.md), [`DefectBin_Set`](aggiornamento/funzioni-01.md) |
| `C:\DefectivePixVd2.bin` | **Attenzione** | [`TM_CheckDefectPixel`](esposizione/funzioni-02.md) |
| `c:\DEFECTIVEPIXVD2.BIN` | **Attenzione** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`SystemInfoDisplay`](aggiornamento/funzioni-01.md), [`Init_LoadResource`](comandi/funzioni-01.md) |
| `C:\DEFECTIVEPIXVD2.BIN` | **Attenzione** | [`DefectBin_Get`](aggiornamento/funzioni-01.md), [`DefectBin_Set`](aggiornamento/funzioni-01.md) |
| `C:\FSP.BIN` | **Attenzione** | [`AppCsUpdateFsp`](piattaforma/funzioni-02.md), [`AppCsRestore`](piattaforma/funzioni-02.md) |
| `C:\LSCLUT` | **Attenzione** | [`WriteLscRes`](immagine/funzioni-01.md), [`AppLoadLscLut`](piattaforma/funzioni-04.md), [`AeDebugSetLscBin`](esposizione/funzioni-03.md), [`AeDebugGetLscBin`](esposizione/funzioni-03.md) |
| `C:\LSCLUT%d,BIN` | **Attenzione** | [`TM_CheckLensShading`](esposizione/funzioni-02.md) |
| `C:\LSCLUT%d.BIN` | **Attenzione** | [`AeAddLoadPercentToLSCBin`](esposizione/funzioni-02.md), [`AeHWReadLensShadingLutFile`](esposizione/funzioni-02.md), [`AeCheckLensShadingLut`](esposizione/funzioni-02.md) |
| `c:\LSCLUT%d.BIN` | **Attenzione** | [`Init_LoadResource`](comandi/funzioni-01.md) |
| `c:\LSCLUT0.BIN` | **Attenzione** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`SystemInfoDisplay`](aggiornamento/funzioni-01.md) |
| `C:\LSCLUT0.BIN` | **Attenzione** | [`fwup_show_diaglogue`](aggiornamento/funzioni-01.md), [`CopyDirectFsFile`](aggiornamento/funzioni-01.md), [`LscLutBinFileSave`](aggiornamento/funzioni-01.md), [`DefectBin_Set`](aggiornamento/funzioni-01.md) |

## Risorse (`a:`)

| Percorso | Avviso | Funzioni che lo usano |
|---|---|---|
| `A:\ADC.BIN` | **Attenzione** | [`Init`](piattaforma/funzioni-01.md) |
| `A:\ADC.CamonG.BIN` | **Attenzione** | [`Init`](piattaforma/funzioni-01.md) |
| `A:\AE.BIN` | **Attenzione** | [`AeInit`](piattaforma/funzioni-03.md) |
| `A:\AF.BIN` | **Attenzione** | [`AfInit`](piattaforma/funzioni-01.md) |
| `A:\AGC.BIN` | **Attenzione** | [`AppSensorLoadTables`](piattaforma/funzioni-02.md) |
| `A:\AGC1.BIN` | **Attenzione** | [`AppSensorLoadTables`](piattaforma/funzioni-02.md) |
| `A:\AGCCFG.BIN` | **Attenzione** | [`AppSensorLoadTables`](piattaforma/funzioni-02.md) |
| `A:\AviModelStr.BIN` | **Attenzione** | [`ApsAviCloseMov`](video/funzioni-05.md), [`ApsAviOpenFileRead`](video/funzioni-05.md) |
| `A:\AviStrlStr.BIN` | **Attenzione** | [`ApsAviOpenFileRead`](video/funzioni-05.md) |
| `A:\AviStrnStr.BIN` | **Attenzione** | [`ApsAviOpenFileRead`](video/funzioni-05.md) |
| `A:\AWBCFG.BIN` | **Attenzione** | [`AwbInit`](piattaforma/funzioni-04.md) |
| `A:\AWBSETTINGS.BIN` | **Attenzione** | [`AwbInit`](piattaforma/funzioni-04.md) |
| `A:\b2u.dat` |  | [`DirectLoadDatabaseConvertEx`](piattaforma/funzioni-02.md) |
| `A:\BASENLGF` |  | [`ConvertImgProcStructToPathParam`](piattaforma/funzioni-03.md) |
| `A:\CTLUT` |  | [`AwbLoadCtcTable`](piattaforma/funzioni-04.md) |
| `A:\DLUT.BIN` | **Attenzione** | [`AwbInit`](piattaforma/funzioni-04.md) |
| `A:\Eps_GCPN.BIN` | **Attenzione** | [`AppLoadEpsonGcpXscl`](piattaforma/funzioni-03.md) |
| `A:\Eps_XSCL.BIN` | **Attenzione** | [`AppLoadEpsonGcpXscl`](piattaforma/funzioni-03.md) |
| `A:\g2u.dat` |  | [`DirectLoadDatabaseConvertEx`](piattaforma/funzioni-02.md) |
| `A:\GAMMADDE1.BIN` | **Attenzione** | [`AppLoadDdeGamma`](piattaforma/funzioni-03.md) |
| `A:\GAMMALUT` |  | [`AppLoadAndConvertGamma`](piattaforma/funzioni-04.md) |
| `A:\gbk2u.dat` |  | [`DirectLoadDatabaseConvertEx`](piattaforma/funzioni-02.md) |
| `A:\han2u.dat` |  | [`DirectLoadDatabaseConvertEx`](piattaforma/funzioni-02.md) |
| `A:\JPEG\` |  | [`MonitorGdiDrawJpeg`](camera/funzioni-01.md) |
| `A:\Jpeg\` |  | [`MonitorPframe`](camera/funzioni-01.md) |
| `A:\LCLUT` |  | [`AppLoadLcLutResource`](piattaforma/funzioni-04.md) |
| `A:\Main.sort.txt` |  | [`MonitorGetSymbolAddress`](monitor/funzioni-01.md), [`ExtractMainSort`](camera/funzioni-02.md) |
| `A:\MEDIAFORMAT.BIN` | **Attenzione** | [`AppMediaFormat`](piattaforma/funzioni-04.md) |
| `A:\PW_Res.bin` | **Attenzione** | [`_osd_init_essential`](interfaccia/funzioni-01.md) |
| `A:\sjis2u.dat` |  | [`DirectLoadDatabaseConvertEx`](piattaforma/funzioni-02.md) |
| `A:\TG.BIN` | **Attenzione** | [`AppSensorLoadTables`](piattaforma/funzioni-02.md) |
| `A:\TG1.BIN` | **Attenzione** | [`AppSensorLoadTables`](piattaforma/funzioni-02.md) |
| `A:\TGCFG.BIN` | **Attenzione** | [`AppSensorLoadTables`](piattaforma/funzioni-02.md) |
| `A:\u2b.dat` |  | [`DirectLoadDatabaseConvertEx`](piattaforma/funzioni-02.md) |
| `A:\UsbDevDesc.BIN` | **Attenzione** | [`AgentCreateUsbDescriptor`](usb/funzioni-02.md) |
| `A:\UsbModeDesc.BIN` | **Attenzione** | [`AgentCreateUsbDescriptor`](usb/funzioni-02.md) |
| `A:\UsbMSInqStr.BIN` | **Attenzione** | [`UfiCmdHandler`](usb/funzioni-02.md) |
| `A:\UsbStrings.BIN` | **Attenzione** | [`AgentLoadUsbString`](usb/funzioni-02.md) |
| `A:\VidSize.BIN` | **Attenzione** | [`AppPcVideoGetCapImgSize`](video/funzioni-05.md), [`AppPcVideoSetStreamConfig`](video/funzioni-05.md) |
| `A:\WavExif.BIN` | **Attenzione** | [`ApsWavReadResourceWavExif`](piattaforma/funzioni-01.md) |
| `A:\YLUT.BIN` | **Attenzione** | [`AwbInit`](piattaforma/funzioni-04.md) |
