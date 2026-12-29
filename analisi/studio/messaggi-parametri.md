# Internal messages and platform parameters

Global ST500 firmware 1008241, read from the code. Numbers are hexadecimal unless noted. **Seen** in the code · **deduced** from names and context · **unknown**.

51 parameters were also read on the camera: see [letture-usb.md](letture-usb.md).

## How messages work

- A message is a number plus a value, queued by `HostPostMessage` or `I43_SendHCEMessage`.
- `HceMain` @800869e8 reads the queue and calls the right handler.
- While the interface waits for one event, `HCE_WaitForMsg` @80736678 sorts the others into five separate queues. `DequeueingHMQ` @8072efec empties them in this order: touch (4), USB (0), keys and TV (2), accelerometer (5), focus (1), then the normal queue.
- A message can be blocked: parameter `165` blocks, `164` unblocks. `HostSetMsgBlocked` @801a4808 looks only at the high part of the number (value >> 8).
- "Handled by" lists the handlers found. "—" means none was found: it may be only a notice.

## Messages

| Number | Meaning | Sent by | Handled by | Certainty |
|---|---|---|---|---|
| `3` | Sent once when opening the thumbnails | `HCE_ThumbnailsConstructor` @80346cfc | — | unknown |
| `bc` | Sent once while the interface is created | `Init_HmCreate` @807224c0 | — | unknown |
| `100` | Notice for the user. The value is the notice number (3 = zoom error) | `CHK_Zoom_Error` @80067240 | `HCE_OnUserMsg` @80736354 | seen |
| `400` | Auto exposure stable (1) or not (0) | `AeVerdict` @8016d4b0 | — | seen |
| `500` | Interface ready to start | `HostInit` @801a4ad8 | `Init_HmCreate` @807224c0 | seen |
| `600` | New exposure data from the preview | `AePreviewProcess` @80187ddc | `NFS_Handler` @8072b640 | seen |
| `700` | Card inserted (1) or removed (0) | `AppInit` @80049784, `SendMessage` @8018205c | `HCE_FlashCardDetect` @80735a78 | seen |
| `800` | The Coach platform changed mode. The value is the new mode | `IndexDrawScreen` @8016faa0 | `HCE_OnNewMode` @807353e4, `HCE_WaitForCoachMode` @80737bd0 | seen |
| `a00` | Image operation done (thumbnails, zoom, editing) | `EditImageRunPath` @8016c168, `EditImageProcess` @8016c898 | `ImageDZoom_Out` @8033d780, `ImageEdit_Command` @80334890 | seen |
| `b00` | New white balance data | `AwbPreviewProcess` @801a3810 | — | seen |
| `c00` | Transition animation done. In preview: framing guide ready | `BrowseIndexDoPip` @80170788, `BrowseMenuDoPip` @801787d4 | `Animation_Show` @80335f98, `Slideshow_NextImage` @8034e964 | seen |
| `f00` | Flash needed (1) or not (0) | `AeVerdict` @8016d4b0 | — | seen |
| `1000` | USB disconnected or suspended | `PtpUsbAgent` @807ea560, `UsbAgent` (two functions: @807fa5b0 and @80802630) | `HCE_PCConstructor` @8032d95c | seen |
| `1300` | The platform accepts a new mode | `AppSetMode` @801b04f4 | — | seen |
| `1400` | Saving starts | `StillStoreMain` @807e28f4 | — | seen |
| `1500` | Memory full | `ApsWavRecCheckMedia` @801634b8, `ApsAviOpenFileWrite` @803139b8 | `HCE_OnHmNotEnoughFlashMemory` @8072b9f4 | seen |
| `1600` | No image left waiting to be saved | — | `HCE_OnBkgStoreComplete` @80735e90, `CaptureImageSingle` @80728f70 | seen |
| `1800` | A sound starts playing | `ApsWavPlay` @801627cc | — | seen |
| `1900` | Time to print the date on the photo | `StillCaptureStampDateEx` @807ca420, `GetDateStampRectLdc` @807cc538 | `LoadImagePrint` @8075f1b0 | seen |
| `1a00` | Image opened: valid or not | `BrowseImageMain` @801925b8, `BrowseReaderMain` @80328328 | `HCE_OnValidImage` @80735b04 | seen |
| `1b00` | Audio present (1) or absent (0) | `ApsWavPlay` @801627cc, `ApsWavPlayPreloadedEx` @80164914 | `HCE_OnValidAudio` @80735b0c | seen |
| `1c00` | Result of opening the memory: 0 good, 2 and 90 errors | `MediaMount` @801aa84c | — | seen |
| `1d00` | Memory open and photo folders ready | `MediaMount` @801aa84c | — | seen |
| `1e00` | USB cable connected (1) or removed (0) | `CheckDirectUsbConnected` @80350ddc | `HCE_OnUsbModeChange` @807352a8 | seen |
| `2200` | First image ready for the display | `StillPreviewMain` @80197630, `BrowseScalerMain` @80321a88 | `HceMain` @800869e8 | seen |
| `2300` | File operation: 0 good, 4 and f2 errors | `FileOperation` @8018a228 | — | seen |
| `2800` | Command from a computer using the camera as a disk | `UfiCmdHandler` @807f5f8c | `MassStorageMsg` @8032ccd0 | seen |
| `2900` | Autofocus windows updated | `AfWinPreviewProcess` @8016e1c4 | — | seen |
| `2a00` | Sharpness measurement ready | `AfStatPreviewProcess` @8016dbc8 | `DspDrv_Wait_AfVal` @80062a64 | seen |
| `2c00` | Timer expired. The value is the timer number (table below) | — | `HCE_PrimOnTimer` @8072b5d0, `HCE_WaitForTimerMsg` @80737a60 | seen |
| `4200` | Periodic job: battery and flash charge | `TimerHandler` @807424e8 | `BatteryCheckLevel` @80721910 | seen |
| `4300` | Zoom lever: 1 = tele, 5 = wide, other = released | `SendButtonMsg` @80721004, `TautologyThread` @807202cc | `HandleButtonMessage` @8072432c | seen |
| `4400` | Opens the zoom in playback | `HCE_PZoomConstructor` @8033e7bc | — | seen |
| `4600` | Test command from `Tautology.txt` (values b and ff). No effect found in `HceMain` | `TautologyThread` @807202cc | — | deduced |
| `5000` | Another number accepted for keys. No sender found | — | `HandleButtonMessage` @8072432c | seen |
| `5100` | Keys simulated by the face test (141 and 101 imitate the shutter) | `FR_test_main` @80714d68 | — | seen |
| `5400` | Power and Play keys (bits below) | `SendButtonMsg` @80721004 | `HandleButtonMessage` @8072432c | seen |
| `5700` | Shutter button: half and full press (bits below) | `SendButtonMsg` @80721004, `HandleButtonMessage` @8072432c | `HandleButtonMessage` @8072432c | seen |
| `5a00` | Message expected in the queues. No sender found | — | `HCE_WaitForMsg` @80736678 | unknown |
| `5b00` | USB configured: 1 as a disk, 2 as a printer, 0 not ready | `PtpUsbAgent` @807ea560, `MassStorageAgent` @807f29f4, `CustomUsbAgent` @807f3d04 | `HCE_PCConstructor` @8032d95c | seen |
| `5c00` | Display window ready | `BrowseOnDisplayWindow` @80173c54, `StillPreviewLDCMain` @80195254 | — | seen |
| `5d00` | Sensor exposure done | `StillCaptureFrame` @807e01d8, `StillCalibrationMain` @8018b020 | `AeOpenShutter` @80005d54 | seen |
| `5f00` | Power off: takes the interface to mode 1 | — | `HceMain` @800869e8 | seen |
| `6000` | Video playback done | — | `Avi_Complete` @80341c04, `Cmd_Movie` @80356804 | seen |
| `6100` | Sound or audio recording done | `ApsWavPlay` @801627cc, `ApsWavPlayPreloadedEx` @80164914 | `HCE_OnWavOperationComplete` @80735c40 | seen |
| `6400` | SCSI request from the computer, to be run in the interface | `UfiCmdHandler` @807f5f8c | `HCE_OnUFICommand` @80735e2c | seen |
| `6500` | Quick photo preview shown | `StillShowQuickPreview` @807bdd68, `StillCaptureSequenceMain` @807e1908 | `SetQuickViewStatus` @807259e0 | seen |
| `6600` | Data from the serial port | — | — | deduced |
| `6a00` | The computer asked to eject the disk | `UfiCmdHandler` @807f5f8c | `Hce_OnMSMediaEjected` @8072b8b8 | seen |
| `6b00` | PictBridge event | — | `HCE_MsgBridge` @8034043c | seen |
| `6c00` | Photo saved (0 = good) | `StillOnStoreEnd` @8019e9e0 | `HCE_OnStoreComplete` @80735afc | seen |
| `6d00` | Audio or video command done | `BrowseServer` @80175514, `PlayerProc` @8032b0d8 | `AudioComm_PowerCtrl` @8071c438, `SlideMusic_Control` @8034e6ac | seen |
| `6e00` | Position reached in the video | `BrowseScalerMain` @80321a88, `PlayerProc` @8032b0d8 | `Avi_CurrentChunk` @80341344 | seen |
| `6f00` | Video decoder ready | `BrowseDecoderMain` @8032734c | — | deduced |
| `7000` | PictBridge printer: service status | `DpsRespondNotifyDeviceStatus` @807ee84c | `SetServiceStatus` @80345ef0 | seen |
| `7100` | PictBridge printer: error | `DpsRespondNotifyDeviceStatus` @807ee84c | `SetErrorStatus` @80345efc | seen |
| `7200` | PictBridge printer: error reason | `DpsRespondNotifyDeviceStatus` @807ee84c | `SetErrorReason` @80345f14 | seen |
| `7300` | PictBridge printer: reason the job ended | `DpsRespondNotifyDeviceStatus` @807ee84c | `SetJobEndReason` @80345f08 | seen |
| `7400` | PictBridge printer: result of a data exchange | `DpsInitiatorTransaction` @807edb44 | — | seen |
| `7500` | Cannot create a new file: numbering exhausted or error | `AppDcfCreateFile` @8018466c, `FileOperation` @8018a228 | — | seen |
| `7600` | Video recording done | `RecorderProc` @80318454 | `OnMpegCatpureComplete` @80735dfc | seen |
| `7700` | Video audio done | `BrowseAudioPlayAvAudio` @80186ed8 | `Avi_Complete` @80341c04 | seen |
| `7800` | Photo exposure starts | `StillCaptureFrame` @807e01d8 | — | seen |
| `7a00` | Card too slow | `ApsWavDoRecording` @801650e4, `DefaultWriterMain` @8031c138 | — | seen |
| `8200` | PictBridge printer: another status field, not identified | `DpsRespondNotifyDeviceStatus` @807ee84c | — | unknown |
| `8300` | PictBridge printer: another status field, not identified | `DpsRespondNotifyDeviceStatus` @807ee84c | — | unknown |
| `8400` | PictBridge printer: another status field, not identified | `DpsRespondNotifyDeviceStatus` @807ee84c | — | unknown |
| `8500` | Video editing done (trim, thumbnail, frame) | `ApsEditMovieCreateThm` @80320068, `ApsEditMovieAddFrame` @80320438 | `AVI_Trimming` @803414c8 | seen |
| `8600` | USB communication stuck: wrong connection | `ProcessBOStall` @807f1da0 | `WrongConnect` @8032cd38 | seen |
| `8700` | Recorder event `0x90000` | `RecorderProc` @80318454 | — | unknown |
| `8800` | PTP command to pass to the interface | `PtpResponder` @807eacdc | — | seen |
| `8900` | Result of the PTP data phase | `PtpHceMultiDataPhaseHandle` @807ea9e8, `PtpResponder` @807eacdc | — | seen |
| `8a00` | Object received over PTP | `PtpSendObjectHandler` @807fd1f0 | — | seen |
| `8b00` | File writer event | `DefaultWriterMain` @8031c138 | — | unknown |
| `8d00` | Write error during video | `RecorderProc` @80318454 | `HCE_FlashIOError` @80735a70 | seen |
| `8e00` | Printer answer too large | — | — | seen |
| `8f00` | Computer disconnected | `AgentUsbHostDisconnect` @807f05a4, `AgentOnUsbDetect` @807f07f0 | — | seen |
| `9000` | Video playback done (other path) | `PlayerProc` @8032b0d8 | `Avi_Complete` @80341c04 | seen |
| `9100` | Video paused or resumed | `StillMpeg4Main` @80319abc | `CapturePauseAVI` @80727f00 | seen |
| `9300` | Video file closed | `ApsCloseAVIFileAndHandle` @8031f03c | — | seen |
| `9400` | Recorder event `0xf0000`, with a value | `RecorderProc` @80318454 | — | unknown |
| `9500` | Fast sequence photo compressed and queued | `StillEncoderMain` @80324f1c | `Hce_OnMotionCapJpegQueued` @8072b648 | seen |
| `9600` | Fast sequence photo not saved | `JpgWriterMain` @8031d980 | — | seen |
| `9900` | Video near the size limit. Above `0x180000` the interface stops recording | `RecorderProc` @80318454 | `CaptureVideoClip` @80727a6c | deduced |
| `9a00` | One boot part is done | `AppSetBootEventBySection` @80048440, `AppLoadFinish` @800484b0 | — | seen |
| `9b00` | First boot complete | `AppBootPrimary` @800492d4 | — | seen |
| `9c00` | DCF folders opened | `ApsDcfMount` @801a58b0 | — | seen |
| `9d00` | Reading files: 1 started, 0 done | `ApsDcfStartScan` @801a5088, `DcfEventManager` @801a56c0 | — | seen |
| `9e00` | DCF file window: 1 being prepared, 0 ready | `ApsDcfMakeWindow` @801a52e4, `DcfEventManager` @801a56c0 | — | seen |
| `9f00` | Opening the memory finished or abandoned | `MediaMount` @801aa84c | — | deduced |
| `a000` | Video reached the maximum size | `ApsAviCheckReachedMaxFileSize` @803130b0, `RecorderProc` @80318454 | — | seen |
| `a200` | The encoder closed the recording | `StillEncoderMain` @80324f1c | — | seen |
| `a300` | Preview memory reorganized | `StillPreviewDefragmentRawBuffer` @80193a0c | — | seen |
| `a400` | Frame number during recording | `StillVideoFrameCounterHandler` @80324e7c | — | seen |
| `a500` | A PictBridge printer introduced itself (`HDISCVRY.DPS`) | `PtpSendObjectInfoHandler` @807fce38 | — | seen |
| `a600` | PTP packet received | `PtpEPBulkListener` @807eb848 | — | seen |
| `a800` | TV cable inserted or removed (bit 4) | `HandleButtonMessage` @8072432c, `SendButtonMsg` @80721004 | `HandleButtonMessage` @8072432c | seen |
| `a900` | Mask of the cards present. Sent together with `700` | `SendMessage` @8018205c | — | seen |
| `ad00` | No memory for the photo's raw data | `StillCaptureFrame` @807e01d8 | — | seen |
| `ae00` | Player event `0x120000`, with a value | `PlayerProc` @8032b0d8 | — | unknown |
| `af00` | Extra capture memory freed: sequence done | `StillCaptureSequenceMain` @807e1908 | — | seen |
| `b000` | One video frame converted | `ApsEditMovieConvertMovieFrame` @80320870 | — | seen |
| `b100` | Recorder event, similar to `8700` | `RecorderProc` @80318454 | — | unknown |
| `b500` | Video error: 1 interrupted, 2 decoder error | `BrowseMpeg4ErrorHandler` @8032c324 | `HceMain` @800869e8 | seen |
| `b900` | Quick preview on screen | `StillShowQuickPreview` @807bdd68 | `CaptureImageSingle` @80728f70 | seen |
| `ba00` | Quick preview done | `StillPreviewLDCMain` @80195254 | `CaptureImageSingle` @80728f70, `HCE_OnBkgStoreComplete` @80735e90 | seen |
| `bb00` | Player event `0x210000`, with a value | `PlayerProc` @8032b0d8 | — | unknown |
| `c100` | Shot requested during power on | `CheckBootupCapture` @80721dcc | `HceMain` @800869e8 | seen |
| `e100` | Empty message, used to drain the queue and wait | `HCE_PowerOff` @807386c0, `Prepare_Mode_Change` @80342608 | `HCE_WaitForMsg` @80736678 | seen |
| `e300` | Wait used by exposure tests | `AeHWWait` @801bf69c | — | seen |
| `e700` | Sensor vertical sync | `DspDrv_Zoran_VdMsg_Send` @800637d0 | `DspDrv_Wait_VSub` @80062a38 | seen |
| `e900` | Digital zoom: one step in | `PreviewDZoomIn` @8005a22c | `PreviewDZoomIn` @8005a22c | seen |
| `ea00` | Digital zoom: one step out | `PreviewDZoomOut` @8005a0a4 | `PreviewDZoomOut` @8005a0a4 | seen |
| `eb00` | Zoom: update position | — | `HceMain` @800869e8 | deduced |
| `ed00` | Zoom: focus tracking | — | `HceMain` @800869e8 | deduced |
| `ee00` | Zoom: braking position reached | `AfZoomDrv_SetZoomBrakePos` @80065a48, `Zoom_Tracking_DRV` @80067a9c, `ZPI_Counter` @80068274 | `HceMain` @800869e8 | seen |
| `ef00` | Zoom: focus tracking | — | `HceMain` @800869e8 | deduced |
| `f400` | Zoom stopped: hides the indicator | `AfZoomDrv_WaitZoomRelease_STS` @80065b6c | `HceMain` @800869e8 | seen |
| `f600` | Touch event: position, type and gesture | `TSP_PostMessage` @80743320, `TautologyThread` @807202cc | `UI_Input_TouchScreen` @807a4100 | seen |
| `f700` | Automatic test command | `TautologyThread` @807202cc | `Tautology_MsgHandle` @80720ec8 | seen |
| `f800` | Automatic shot for a smile or closed eyes | — | `SD_CaptureHandling` @80719300 | seen |
| `fa00` | Empty messages when switched on in playback, to wake the queue | `HostGetMsgAccelerator` @80721bf4 | — | deduced |
| `fb00` | Redraws the interface: faces or recognized scene | `HCE_SendUIMsg` @807353d0, `SmartAuto_SetScene_OnPreview` @8073ddc4 | `HCE_UIMsgHandler` @80735384 | seen |
| `fc00` | First boot part ready | `HcePreBootProc` @80003b64 | `S_SetBootEvent` @80721a7c | seen |
| `ff00` | Accelerometer event: tilt or tap | `Accel_PostMessage` @8074688c | `Accel_MessageHandler` @807469a4 | seen |

Three numbers in the wiki's automatic list are not messages but misread values: `0`, `4734` and `ffff`.

## Important values

### Keys

`HandleButtonMessage` @8072432c turns messages into bits of `sCurrButtons`. In messages `5400`, `5700` and `a800` a bit at **zero** means "pressed".

| `sCurrButtons` bit | Key | Message |
|---|---|---|
| `20` | zoom wide | `4300`, value 5 |
| `40` | zoom tele | `4300`, value 1 |
| `400` | Play | `5400`, bit 8 at zero |
| `800` | half shutter | `5700`, bit 4 at zero |
| `1000` | full shutter | `5700`, bit 8 at zero |
| `2000` | TV cable present | `a800`, bit 4 at zero |
| `4000` | power | `5400`, bit 4 at zero |

Bits `1`–`10`, `80` and `100` are directions, OK, Fn and similar, for models without a touch screen (deduced). `IsOisButtonPressed`, `IsFdButtonPressed` and `IsSlideButtonPressed` always answer "no".

### Timers (`2c00`, function `TimerHandler`)

| Timer | Use |
|---|---|
| 0 | playback volume, slideshow effects, Motion Capture wait, self-portrait sound |
| 1 | battery check |
| 2 | motion self-timer |
| 3 | progress of audio, zoom, slideshow and trimming |
| 4 | on-screen controls of videos and slideshows; 10-second USB wait |
| 5 | seconds of video and voice recording |
| 6 | slideshow music and video trimming |
| 7 | PictBridge (deduced) |

### Interface state (`GetHceStatus`)

| Value | State |
|---|---|
| 0 | free |
| 2 | recording video |
| 3 | video paused |
| 4 | recording voice |
| 8 | playing a sound |
| c | sound paused |
| 2a | closing the video |
| 2b | USB or printer connection |

## Parameters

`AppSetParamLong` @8004c3ac and `AppGetParamLong` @8004eab0 were run in a small emulator. The columns show the function called or the variable written. "—" under "When written" means that writing it **does nothing**.

**Do not try** `159` and `165`: they can make the camera deaf to its keys until restart. Avoid `1a6`, `163` and `187` too: they touch sensor, defective pixels and card.

| Number | Meaning | When written | When read | Certainty |
|---|---|---|---|---|
| `0` | No effect: the number is below `46` | — | — | seen |
| `32` | No effect, so `AudioComm_CtrlMicMute` does not mute the microphone with it | — | — | seen |
| `4a` | Converter channel 1: battery voltage | — | `AdcReadDirect` | seen |
| `4b` | Converter channel 2: used at power on, quantity unknown | — | `AdcReadDirect` | seen |
| `4d` | Converter channel 4: sensor temperature | — | `AdcReadDirect` | seen |
| `50` | Analog reading kept in memory, channel 0 | — | — | deduced |
| `51` | Analog reading kept in memory, channel 1 | — | — | deduced |
| `52` | Analog reading kept in memory, channel 2 | — | — | deduced |
| `53` | Analog reading kept in memory, channel 3 (long-press keys) | — | — | deduced |
| `54` | Analog reading kept in memory, channel 4 | — | — | deduced |
| `55` | Analog reading kept in memory, channel 5 | — | — | deduced |
| `56` | Analog reading kept in memory, channel 6 | — | — | deduced |
| `5c` | An autofocus field (`sAf+1e`) | `sAf+1e` | — | unknown |
| `5e` | A white balance field (`sAwb+2c`) | `sAwb+2c` | — | unknown |
| `78` | Audio volume | `AudioSetVolume` | `AudioGetVolume` | seen |
| `7a` | No effect in this firmware | — | — | seen |
| `89` | Read-only: display width | — | `DisplayGetCaps` | seen |
| `8a` | Read-only: display height | — | `DisplayGetCaps` | seen |
| `8f` | Thumbnails: cell width | `sIndexCfg+18` | — | deduced |
| `90` | Thumbnails: cell height | `sIndexCfg+18` | — | deduced |
| `91` | Thumbnails: number of columns | `sIndexCfg+1e` | — | deduced |
| `92` | Thumbnails: number of rows | `sIndexCfg+1c` | — | deduced |
| `95` | Thumbnails: horizontal spacing | `sIndexCfg+24` | — | deduced |
| `96` | Thumbnails: vertical spacing | `sIndexCfg+24` | — | deduced |
| `97` | Thumbnails: horizontal margins (two fields together) | `sIndexCfg+2c`, `sIndexCfg+28` | — | deduced |
| `98` | Thumbnails: vertical margins (two fields together) | `sIndexCfg+2c`, `sIndexCfg+28` | — | deduced |
| `99` | Thumbnails: horizontal position | `sIndexCfg+30` | — | deduced |
| `9a` | Thumbnails: vertical position | `sIndexCfg+30` | — | deduced |
| `9b` | Thumbnails: switch (`sIndexCfg+3d`), use not found | `sIndexCfg+3d` | — | unknown |
| `9c` | Thumbnails: switch (`sIndexCfg+3e`), use not found | `sIndexCfg+3e` | — | unknown |
| `9d` | Starts a video by itself when opened | `BrowseOnAviSetAutoPlay` | — | seen |
| `9e` | Date printed on the photo: position, first value | `CaptureGetCaps`, `0x2` | `CaptureGetCaps` | seen |
| `9f` | Date printed on the photo: position, second value | `CaptureGetCaps`, `0x4` | `CaptureGetCaps` | seen |
| `a2` | Destination memory for copying | `uiFoDstDrive` | — | seen |
| `a3` | Thumbnails: switch (`sIndexCfg+3f`), use not found | `sIndexCfg+3f` | — | unknown |
| `a5` | Uses the internal clock | `RtcUse` | — | seen |
| `a9` | Thumbnails: switch (`sIndexCfg+3c`), use not found | `sIndexCfg+3c` | — | unknown |
| `aa` | Opens the memory without stopping the rest | `bAsyncMount` | — | seen |
| `ad` | Capture capability `31` | `CaptureSetCaps` | `CaptureGetCaps` | unknown |
| `ae` | Maximum number of defective pixels | `uiMaxNumOfDefPix` | — | seen |
| `bb` | Width of the menu and slideshow area | `BrowseOnMenuSetWidth` | — | seen |
| `bc` | Height of the menu and slideshow area | `BrowseOnMenuSetHeight` | — | seen |
| `c8` | No effect in this firmware | — | — | seen |
| `c9` | Enables shading calibration (`uiLscCalib`) | `uiLscCalib` | — | deduced |
| `cb` | No effect in this firmware | — | — | seen |
| `ec` | Display capability `1f` | `DisplaySetCaps` | — | unknown |
| `102` | USB: which memory to show to the computer | `ApsPipeSend` | — | deduced |
| `109` | Read-only: one size of the drawing area | — | `GdiGetDeviceCaps` | seen |
| `10a` | Read-only: the other size of the drawing area | — | `GdiGetDeviceCaps` | seen |
| `110` | Replaces the MakerNote block in the EXIF data | `AppTiffGetDbHandle`, `AppTiffReplaceMakerNote` | — | seen |
| `115` | Capture capability `2e` | `CaptureSetCaps` | — | unknown |
| `11f` | How the menu is redrawn | `bMenuRedrawMode` | — | seen |
| `122` | Space reserved for the DPOF print file, in KB | `ulDpofFileSizeInK` | — | seen |
| `125` | Keeps the display on during the shot | `bStillDisplayInCapture` | — | seen |
| `126` | First year of the clock | `RtcSetBaseYear` | `RtcGetBaseYear` | seen |
| `128` | Compression of the small image (QVGA) | `AppConfigCapture` | — | deduced |
| `12a` | Thumbnail compression | `AppConfigCapture` | — | deduced |
| `12e` | Writes the disk name when formatting | `bSetVolumeLabel` | — | seen |
| `136` | Display capability `36` | `DisplaySetCaps` | — | unknown |
| `139` | Quick format | `TlTurnQuickFormat` | — | seen |
| `151` | Checks the orientation written in the photo | `bCheckExifOrientation` | — | seen |
| `152` | Orientation used to draw the photo | `byImageOrientation` | — | seen |
| `153` | Long format of internal messages | `bLongHostMsgs` | — | seen |
| `154` | Capture capability `32` | `CaptureSetCaps` | — | unknown |
| `158` | Card formatting rule (`TlTurnMsFormatLogicSet`) | `TlTurnMsFormatLogicSet` | — | deduced |
| `159` | Ignores internal messages | `bIgnoreHceMsgs` | — | seen |
| `163` | Defective pixel correction and loading of its tables | `ApsDefPixPreloadTables`, `uiStillFixDefPixel` | — | seen |
| `164` | **Unblocks** the given internal message | `HostSetMsgBlocked` | — | seen |
| `165` | **Blocks** the given internal message: it no longer reaches the queue | `HostSetMsgBlocked` | — | seen |
| `17c` | Special commands when the camera is a USB disk | `gbUfiCustomInterfaceSupport` | — | seen |
| `17d` | Audio, attribute 3 | `AudioSetAttribute` | — | seen |
| `17e` | Audio, attribute 4 (video uses `600`) | `AudioSetAttribute` | — | seen |
| `17f` | Audio, attribute 5 | `AudioSetAttribute` | — | seen |
| `180` | Audio, attribute 6 | `AudioSetAttribute` | — | seen |
| `181` | Audio, attribute 7 | `AudioSetAttribute` | — | seen |
| `182` | Audio, attribute 8 | `AudioSetAttribute` | — | seen |
| `183` | Audio, attribute 9 | `AudioSetAttribute` | — | seen |
| `184` | Audio, attribute a | `AudioSetAttribute` | — | seen |
| `187` | Tells the system whether the external card is present | `FsSetExternalCardStatus` | — | seen |
| `188` | Attribute 5 of the camera profile. The shot uses 2 | `CProfileSetAttrib` | `CProfileGetAttrib` | seen |
| `1a2` | Turns all debug prints on or off | `DebugEnableAllPrints` | — | seen |
| `1a6` | Sensor amplification | `SensorSetAmplification` | — | seen |
| `1a9` | Opens files by name | `gbAccessByName` | — | seen |
| `1aa` | Profile attribute 1b | `CProfileSetAttrib` | — | unknown |
| `1ab` | Capture capability `33` | `CaptureSetCaps` | — | unknown |
| `1ac` | Capture capability `2a`, tied to the sensor | `CaptureSetCaps`, `CaptureGetCaps`, `SensorSetCaps` | — | deduced |
| `1ad` | Audio, attribute c | `AudioSetAttribute` | — | seen |
| `1ae` | Capture capability `2b`, tied to the sensor | `CaptureSetCaps`, `CaptureGetCaps`, `SensorSetCaps` | — | deduced |
| `1ba` | Mode of the analog converter | `AdcMode` | — | seen |
| `1bf` | Audio, attribute d | `AudioSetAttribute` | — | seen |
| `1c0` | Threshold for shrinking the image in playback | `ulBrowseDownscaleThreshold` | — | seen |
| `1e1` | PTP profile | `PtpDbSetProfile` | — | seen |
| `1e6` | Display width above which to scale (480 by default) | `uwDisplayHSizeToScaleThresh` | — | seen |
| `1e8` | Tight memory allocation for the image | `ApsSetImageTightAlloc` | — | seen |
| `207` | Thumbnails: another horizontal size (`sIndexCfg+34`) | `sIndexCfg+34` | — | deduced |
| `208` | Thumbnails: another vertical size (`sIndexCfg+34`) | `sIndexCfg+34` | — | deduced |
| `215` | Extra border around the photo | `SensorSetCaps`, `SensorSetCaps`, `bStillPaddingEnable` | — | seen |
| `21f` | Compression of the screen image | `AppConfigCapture` | — | deduced |
| `221` | Width of the screen image | `uwStillScreennailHSize` | — | seen |
| `235` | How to show several disks to the computer | `MassStorageSwitchLunMode` | — | seen |
| `270` | Read-only: what switched the camera on | — | `PwrcGetPowerOnSource` | seen |
| `271` | Reuses the same memory for several images | `ApsSetImageOverlappedBufferEnable` | — | seen |
| `273` | Seamless display transitions | `DisplayEnableSeamlessTransitions` | — | seen |
| `28d` | Noise reduction in the preview | `uiPreviewNrEnabled` | — | seen |
| `290` | Capture capability `5b` | `CaptureSetCaps` | — | unknown |
| `2ad` | How the shading curve is calculated | `AppSetLscCurveFitMethod` | — | seen |
| `508` | Same as `188`: profile attribute 5 | `CProfileSetAttrib` | `CProfileGetAttrib` | seen |

## Open questions

- What do the video events `8700`, `9400`, `ae00`, `b100` and `bb00` mean?
- Do messages `3` and `bc` have any effect?
- What do capture capabilities `2e`, `31`, `32`, `33` and `5b` change?
- What does converter channel 2 (`4b`) measure?
- Who sends `5000` and `5a00`? Maybe nobody on this model.
