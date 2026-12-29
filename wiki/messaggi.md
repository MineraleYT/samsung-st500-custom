# Internal messages

[Home](README.md)

Numbered events the parts of the firmware use to talk to each other: keys, end of a shot, card, USB. Numbers are hexadecimal. For example `800` signals a mode change, `1e00` the USB cable, `5400` the Power and Play keys, `5700` the shutter button, `5b00` the USB configuration. Other meanings are in the [study](../analisi/studio/messaggi-parametri.md#messages). `0`, `4734` and `ffff` are not messages but misread values. In rows `700`, `1e00` and `a900`, `SendMessage` is the card reader function at `8018205c`, not a generic send. In 32 places the number is computed at run time, so it is not listed.

| Number | Fixed values used | `HostPostMessage` | `I43_SendHCEMessage` | `HCE_WaitForMsg` |
|---|---|---|---|---|
| `0` | `0` | `DpsInitiateStartJob` | — | — |
| `3` | `0` | — | `HCE_ThumbnailsConstructor` | — |
| `bc` | `0` | — | `Init_HmCreate` | — |
| `100` | `3`, `1d`, `39`, `3a`, `3b`, `3d`, `3e`, `40` +4 | — | `CHK_Zoom_Error`, `HceViewYUVManipulation`, `SdiModeStill`, `TM_CaptureImage` +7 | `HCE_WaitForUserMsg` |
| `400` | `1` | `AeVerdict` | — | — |
| `500` | `0` | `HostInit` | — | — |
| `600` |  | `AePreviewProcess` | — | — |
| `700` |  | `AppInit`, `SendMessage` | — | — |
| `800` | `0`, `30`, `40`, `50`, `60`, `70`, `80`, `90` +5 | `IndexDrawScreen`, `BrowseMenuStart`, `StillCalibrationMain`, `BrowseImageMain` +15 | — | `HCE_WaitForCoachMode` |
| `a00` | `0`, `1` | `EditImageRunPath`, `EditImageProcess`, `BrowseIndexShift`, `BrowseOnImageZoom` +12 | — | `ImageEdit_Command`, `ImageDZoom_Out`, `refresh_zoom`, `ctrl_speedy_shift` |
| `b00` |  | `AwbPreviewProcess` | — | — |
| `c00` | `ff` | `BrowseIndexDoPip`, `BrowseMenuDoPip`, `BrowseImageDoPip` | — | `Animation_Show`, `temp_code`, `Animation_Destory_Normal`, `Animation_Destory_Fast` +3 |
| `f00` | `0`, `1` | `AeVerdict` | — | — |
| `1000` | `0` | `PtpUsbAgent`, `UsbAgent`, `MultiUsbAgent`, `UsbAgent` | — | — |
| `1400` | `0` | `StillStoreMain` | — | — |
| `1500` | `0` | `ApsWavRecCheckMedia`, `ApsAviOpenFileWrite`, `ApsAviWriteChunk`, `RecorderProc` +2 | — | — |
| `1600` |  | — | — | `CaptureImage1ofAEB`, `CaptureImageSingle`, `WaitBKGStoreComplete` |
| `1800` | `0` | `ApsWavPlay` | — | — |
| `1900` | `0` | `StillCaptureStampDateEx`, `GetDateStampRectLdc` | — | — |
| `1a00` | `0`, `1` | `BrowseImageExitOnError`, `BrowseImageMain`, `BrowseReaderMain`, `BrowseMpeg4Main` | — | `ImageEdit_Command`, `display_image`, `Cmd_Movie` |
| `1b00` | `0`, `1` | `ApsWavPlay`, `ApsWavPlayPreloadedEx` | — | — |
| `1c00` | `0`, `2`, `90` | `MediaMount` | — | — |
| `1d00` | `0` | `MediaMount` | — | — |
| `1e00` | `1` | `SendMessage` | `CheckDirectUsbConnected`, `Cmd_Usb` | — |
| `2200` | `0` | `StillPreviewMain`, `RecorderProc`, `BrowseScalerMain` | — | — |
| `2300` | `0`, `4`, `f2` | `FileOperation` | — | — |
| `2800` |  | `UfiCmdHandler` | — | — |
| `2900` | `0` | `AfWinPreviewProcess` | — | — |
| `2a00` | `0` | `AfStatPreviewProcess` | — | `DspDrv_Wait_AfVal` |
| `2c00` |  | — | — | `HCE_WaitForTimerMsg` |
| `4200` | `0` | — | `TimerHandler` | — |
| `4300` | `1` | — | `TautologyThread`, `SendButtonMsg` | `AfZoomDrv_WaitZoomRelease_STS` |
| `4400` | `1` | — | `HCE_PZoomConstructor` | — |
| `4600` | `b`, `ff` | — | `TautologyThread` | — |
| `4734` | `0` | `FragmenterProc` | — | — |
| `5100` | `101`, `141`, `1c1` | — | `FR_test_main` | — |
| `5400` |  | — | `SendButtonMsg` | `PM_Param_Err`, `PM_Load`, `PM_Dummy` |
| `5700` | `0`, `8`, `c` | `AfCmd_DoS1` | `SendButtonMsg`, `HandleButtonMessage`, `PostProcessStopQP`, `OTS_DoAction` | — |
| `5b00` |  | `PtpUsbAgent`, `MassStorageAgent`, `CustomUsbAgent`, `UsbAgent` +2 | — | — |
| `5c00` | `0` | `BrowseOnDisplayWindow`, `StillPreviewLDCMain`, `BrowseScalerMain`, `StillStreamMain` | — | — |
| `5d00` | `0` | `StillCalibrationMain`, `StillCaptureFrame` | — | — |
| `6000` |  | — | — | `Cmd_Movie` |
| `6100` | `0`, `1` | `ApsWavPlay`, `ApsWavPlayPreloadedEx`, `ApsWavPlayPriority`, `BrowseAudioPlayMain` +1 | — | `VoiceMemo_StopRec`, `wav_stop`, `WavFile_Close`, `SlideMusic_Control` +13 |
| `6400` |  | `UfiCmdHandler` | — | — |
| `6500` | `0` | `StillShowQuickPreview`, `StillCaptureSequenceMain` | — | — |
| `6a00` | `0` | `UfiCmdHandler` | — | — |
| `6c00` | `0` | `StillOnStoreEnd` | — | — |
| `6d00` | `1` | `BrowseServer`, `PlayerProc`, `BrowseMpeg4Main` | — | `avi_pause`, `avi_ffrew`, `avi_play`, `HCE_PAviDestructor` +6 |
| `6e00` | `c0` | `BrowseScalerMain`, `PlayerProc` | — | `avi_play`, `Cmd_Movie` |
| `6f00` |  | `BrowseDecoderMain` | — | `avi_play` |
| `7000` |  | `DpsRespondNotifyDeviceStatus` | — | — |
| `7100` |  | `DpsRespondNotifyDeviceStatus` | — | — |
| `7200` |  | `DpsRespondNotifyDeviceStatus` | — | — |
| `7300` |  | `DpsRespondNotifyDeviceStatus` | — | — |
| `7400` |  | `DpsInitiatorTransaction` | — | — |
| `7500` |  | `AppDcfCreateFile`, `FileOperation` | — | — |
| `7600` | `0` | `RecorderProc` | — | — |
| `7700` | `1` | `BrowseAudioPlayAvAudio` | — | `Cmd_Movie` |
| `7800` | `0` | `StillCaptureFrame` | — | — |
| `7a00` | `0` | `ApsWavDoRecording`, `DefaultWriterMain` | — | — |
| `8200` |  | `DpsRespondNotifyDeviceStatus` | — | — |
| `8300` |  | `DpsRespondNotifyDeviceStatus` | — | — |
| `8400` |  | `DpsRespondNotifyDeviceStatus` | — | — |
| `8500` | `0`, `1` | `ApsEditMovieCreateThm`, `ApsEditMovieAddFrame`, `ApsEditMovieGetFrameYuvData`, `ApsEditMovie` +1 | — | `AVI_Trimming` |
| `8600` | `0` | `ProcessBOStall` | — | — |
| `8700` |  | `RecorderProc` | — | — |
| `8800` |  | `PtpResponder` | — | — |
| `8900` | `0`, `2`, `3`, `4`, `5`, `c` | `PtpHceMultiDataPhaseHandle`, `PtpResponder`, `PtpSendObjectHandler` | — | — |
| `8a00` |  | `PtpSendObjectHandler` | — | — |
| `8b00` |  | `DefaultWriterMain` | — | — |
| `8d00` | `0` | `RecorderProc` | — | — |
| `8f00` | `0` | `AgentUsbHostDisconnect`, `AgentOnUsbDetect` | — | — |
| `9000` | `0` | `PlayerProc` | — | — |
| `9100` | `0` | `StillMpeg4Main` | — | `CapturePauseAVI` |
| `9300` | `0` | `ApsCloseAVIFileAndHandle` | — | — |
| `9400` |  | `RecorderProc` | — | — |
| `9500` | `0` | `StillEncoderMain` | — | — |
| `9600` | `0` | `JpgWriterMain` | — | — |
| `9900` |  | `RecorderProc` | — | — |
| `9a00` | `0` | `AppSetBootEventBySection` | — | — |
| `9b00` | `0` | `AppBootPrimary` | — | — |
| `9c00` | `1` | `ApsDcfMount` | — | — |
| `9d00` | `0`, `1` | `ApsDcfStartScan`, `DcfEventManager` | — | — |
| `9e00` | `0`, `1` | `ApsDcfMakeWindow`, `DcfEventManager` | — | — |
| `9f00` | `0` | `MediaMount` | — | — |
| `a000` | `0` | `ApsAviCheckReachedMaxFileSize`, `RecorderProc` | — | — |
| `a200` | `0` | `StillEncoderMain` | — | — |
| `a300` | `1` | `StillPreviewDefragmentRawBuffer` | — | — |
| `a500` | `0` | `PtpSendObjectInfoHandler` | — | — |
| `a600` |  | `PtpEPBulkListener` | — | — |
| `a800` | `8` | — | `HandleButtonMessage` | — |
| `a900` |  | `SendMessage` | — | — |
| `ad00` | `1` | `StillCaptureFrame` | — | — |
| `ae00` |  | `PlayerProc` | — | — |
| `af00` | `0` | `StillCaptureSequenceMain` | — | — |
| `b000` | `0` | `ApsEditMovieConvertMovieFrame` | — | — |
| `b100` | `0` | `RecorderProc` | — | — |
| `b500` |  | `BrowseMpeg4ErrorHandler` | — | — |
| `b900` | `0` | `StillShowQuickPreview` | — | `CaptureImage1ofAEB`, `CaptureImageSingle` |
| `ba00` |  | — | — | `HceMain`, `CaptureImage1ofAEB`, `CaptureImageSingle`, `HCE_OnBkgStoreComplete` |
| `bb00` |  | `PlayerProc` | — | — |
| `c100` | `1` | — | `CheckBootupCapture` | — |
| `e100` | `0` | — | `AfZoomDrv_WaitZoomRelease_STS`, `AfZoomDrv_SMacroZoomMoveWide`, `AeHWScreenTextOut`, `SeqforFlashTableFindFullDistance` +44 | `AfZoomDrv_WaitZoomRelease_STS`, `AfZoomDrv_SMacroZoomMoveWide`, `AeHWScreenTextOut`, `SeqforFlashTableFindFullDistance` +46 |
| `e700` |  | — | — | `DspDrv_Wait_VSub` |
| `e900` |  | — | — | `PreviewDZoomIn` |
| `ea00` |  | — | — | `PreviewDZoomOut` |
| `f600` |  | — | `TautologyThread`, `TSP_PostMessage` | — |
| `fa00` |  | — | `HostGetMsgAccelerator` | — |
| `fc00` |  | — | — | `S_SetBootEvent` |
| `ff00` |  | — | `Accel_PostMessage` | — |
| `ffff` | `0` | `StillStoreMain` | — | — |

## Numbers found by hand

The automatic list above misses these.

| Number | Meaning | Sent by | Handled by |
|---|---|---|---|
| `1300` | The platform accepts a new mode | [`AppSetMode`](piattaforma/funzioni-04.md) | — |
| `5000` | Another number accepted for keys. No sender found | — | [`HandleButtonMessage`](comandi/funzioni-01.md) |
| `5a00` | Expected in the queues. No sender found (unknown) | — | [`HCE_WaitForMsg`](camera/funzioni-03.md) |
| `5f00` | Power off: takes the interface to mode 1 | — | [`HceMain`](camera/funzioni-01.md) |
| `6600` | Data from the serial port (deduced) | — | — |
| `6b00` | PictBridge event | — | [`HCE_MsgBridge`](riproduzione/funzioni-02.md) |
| `8e00` | Printer answer too large | — | — |
| `a400` | Frame number during recording | [`StillVideoFrameCounterHandler`](video/funzioni-05.md) | — |
| `e300` | Wait used by exposure tests | [`AeHWWait`](esposizione/funzioni-02.md) | — |
| `eb00` | Zoom: update position (deduced) | — | [`HceMain`](camera/funzioni-01.md) |
| `ed00` | Zoom: focus tracking (deduced) | — | [`HceMain`](camera/funzioni-01.md) |
| `ee00` | Zoom: braking position reached | [`AfZoomDrv_SetZoomBrakePos`](fuoco/funzioni-01.md), [`Zoom_Tracking_DRV`](fuoco/funzioni-01.md), [`ZPI_Counter`](fuoco/funzioni-01.md) | [`HceMain`](camera/funzioni-01.md) |
| `ef00` | Zoom: focus tracking (deduced) | — | [`HceMain`](camera/funzioni-01.md) |
| `f400` | Zoom stopped: hides the indicator | [`AfZoomDrv_WaitZoomRelease_STS`](fuoco/funzioni-01.md) | [`HceMain`](camera/funzioni-01.md) |
| `f700` | Automatic test command | [`TautologyThread`](fabbrica/funzioni-01.md) | [`Tautology_MsgHandle`](fabbrica/funzioni-01.md) |
| `f800` | Automatic shot for a smile or closed eyes | — | [`SD_CaptureHandling`](volti/funzioni-04.md) |
| `fb00` | Redraws the interface: faces or recognized scene | [`HCE_SendUIMsg`](camera/funzioni-03.md), [`SmartAuto_SetScene_OnPreview`](modi/funzioni-01.md) | [`HCE_UIMsgHandler`](camera/funzioni-03.md) |
