# USB remote control

[Home](README.md)

The firmware already contains the Zoran platform's control protocol: 209 commands to read and change exposure, color, mode, files and memory. **No modified firmware is needed.** Enabling it, version, status, reading memory, shooting, downloading and writing to RAM were **tested on the camera** ([tests](../analisi/studio/prove-usb.md)); the rest is read from the code. Details of every command: [USB study](../analisi/studio/usb.md).

## How to enable it

With **custom firmware 0.6 or later** no file is needed: set USB to **Computer**, insert a card, connect the cable with the camera off, then power on with ▶ (Play).

With the **original firmware**:

1. Put a file `WDM.txt` in the card root. It only has to exist; `TestForte.txt` also works.
2. Set USB to **Auto** in the settings (entry `0x18` = 0). With **Printer** the camera drops the control channel after a few seconds and switches to PTP (seen).
3. Power on **with the USB cable already connected**; the successful tests used the ▶ key (`S_CheckMode` picks mode `0x23`).
4. [`MountMedia`](camera/funzioni-03.md) finds the file and sets `bWDMPCmode`.
5. [`HCE_ChangeHCEMode4Bootup`](modi/funzioni-01.md) returns to the last mode used, sets USB mode 0 and connects. From the code, the preview should start and the **lens should open**; in the tests with ▶ the camera ended in mode `23` (computer) instead, with platform mode `0` and no preview. From the code this also happens when powering on with the Power key while the cable is connected, and the normal keys do not return to shooting.

The card must be external and hold no update or calibration files. The file is not looked for in front display demo mode (entry `0xd1` = 1).

## Tests on the camera

The first tests. Later ones are in [USB tests](../analisi/studio/prove-usb.md) and [values read over USB](../analisi/studio/letture-usb.md).

| Test | Result |
|---|---|
| Power on with `WDM.txt` | `1fab:4343` appears |
| `f8` | `b1 10 00 00 01 11 f1 a1 79 04`, as expected |
| `d0` | `00 30 00 00` |
| `f1` + `f3`, RAM | Three full 16 MB copies. Curves, matrices and offsets identical to the firmware |
| USB on Printer | Control lost after a few seconds, then PTP `1026` |
| USB on Auto | Regular answers up to 40 s; disconnected at about 46 s, **cause unknown**. At a later power on it stayed active for over a minute |
| `fa`, 4 bytes at `801fea4c` | Retro tint from −9/+14 to +40/−20, still correct when read back after 15 s; nearby values unchanged. Effect on photos checked later |

The computer sees a device with **VID `1fab`, PID `4343`** (8107 and 17219 in decimal), different from the normal one:

| USB mode | PID | Use |
|--:|---|---|
| 0 | `4343` | Remote control |
| 4 | `1026` | PTP, seen on the camera |
| 5 | `1025` | USB disk, seen on the camera |
| 6 | `2016` | Disk and control together; only internal commands were found to enable it |
| 7 | `3011` | PTP agent |
| 8 | `1027` | Multiple: disk and PTP |
| 9 | `1337` | Custom |

The table comes from `USBMODEDESC.BIN`. The PIDs seen for modes 4 and 5 confirm it. In a normal connection (modes 4, 5 and 8) the control channel is not active.

## Command format

USB control request on endpoint 0, read by [`UsbClientCommand`](usb/funzioni-03.md):

| Field | Value |
|---|---|
| `bmRequestType` | `0x40` to the camera, `0xC0` to the computer. Bit 0 must be 0, or the request is treated as a USB disk command |
| `bRequest` | ignored |
| `wValue` | command in the high byte, parameter in the low byte |
| `wIndex` | 16-bit input when the request is `0xC0` |
| `wLength` | 0: data goes through the bulk endpoints. Not 0: data goes in the request itself |

The bulk endpoints are `0x01` to the camera and `0x81` to the computer (internal numbers 2 and 3 in the code). A third one, `0x82` (internal number 5), is opened but not declared in the descriptor.

- If a `0x40` command receives data and also has to reply, the reply always comes out of bulk. Only `0xC0` commands with at most 2 bytes of input, and `0x40` commands without a reply, never use bulk.
- `wLength` must be **exactly** the length of the data.
- After a `0x40` with data, wait about 10–20 ms.
- After a missing reply, stop and restart the camera.

[`CommandDispatch`](usb/funzioni-03.md) reads the input if the *Input* column says "yes", runs the function and sends back as many bytes as its return value says. The code can serve the same commands on the internal serial port, but this is off in this version.

## First command

`f8` ([`OnGetCoachVersion`](usb/funzioni-03.md)) only reads. Request: `bmRequestType=C0`, `wValue=F800`, `wLength=10`.

## Useful commands

| Command | Data | Effect, from the code |
|---|---|---|
| `f8` | 10-byte reply | Platform version |
| `d0` | 4-byte reply | Status: two 16-bit values. Reading clears some warnings |
| `ee` | 4-byte reply | Capture status |
| `1f` | parameter = mode | Changes mode: `40` preview, `50` shot, `30` idle, `90` playback, `10` restart |
| `0d` | 16-bit number → 16-bit value | Reads a [parameter](parametri.md) |
| `0c` | number and value, 16+16 bits | Sets a parameter |
| `fe` then `ff` | 32-bit address → 32-bit value | Reads one memory word |
| `fa` | address and value, 32+32 bits | Writes one memory word |
| `f1` | parameter = type; address and length, 32+32 bits | Prepares a memory transfer |
| `f3` / `f2` | length set with `f1` | Reads / writes the block |
| `c1` | image processing block | Loads curves and matrices directly |
| `ef` | text | Runs a [monitor command](comandi-monitor.md). Its output does not come back |

Types for `f1`: `1` RAM; `2` internal photos, `3` partition A, `4` partition B, `5` partition C (calibration), `7` card, all by sectors; `10` resources; `11` monitor command (write only). The code also accepts `6` and `8`; what they are is unknown. **Writes to types `2`–`8` change sectors: they can make the camera unusable.**

`fe`/`ff` and `f1`/`f3` can copy the memory of the running camera. `fa` can change matrices and curves of the [Photo Styler](stili-colore.md) **until power off**, without touching the firmware. Photos reread the tables at every shot; the preview does not, so choose the style again. Writing and the effect on photos were tested.

## All commands

The *Effect* column is a judgment based on the name and, where studied, on the code. "Change" does not mean harmless. Commands `63`, `bb`, `c1`, `c7` and `c8` read data by themselves even though the column says "no".

| Command | Function | Input | Effect |
|---|---|---|---|
| `01` | [`OnTransactionCompleted`](usb/funzioni-03.md) | no | Change |
| `02` | [`OnTransactionAborted`](usb/funzioni-03.md) | no | Change |
| `03` | [`OnGetParamLong`](usb/funzioni-03.md) | yes | Read |
| `04` | [`OnSetParamArray`](usb/funzioni-03.md) | yes | Change |
| `05` | [`OnGetParamArray`](usb/funzioni-03.md) | yes | Read |
| `06` | [`OnRestoreUsp`](usb/funzioni-03.md) | no | **Risk:** permanent settings |
| `07` | [`OnUpdateUsp`](usb/funzioni-03.md) | no | **Risk:** permanent settings |
| `08` | [`OnUpdateFsp`](usb/funzioni-03.md) | no | **Risk:** permanent settings |
| `09` | [`OnRevertFsp`](usb/funzioni-03.md) | no | **Risk:** permanent settings |
| `0a` | [`OnGetFreeParams`](usb/funzioni-03.md) | yes | Read |
| `0b` | [`OnSetFreeParams`](usb/funzioni-03.md) | yes | Change |
| `0c` | [`OnSetParam`](usb/funzioni-03.md) | yes | Change |
| `0d` | [`OnGetParam`](usb/funzioni-03.md) | yes | Read |
| `0e` | [`OnSendHceMsg`](usb/funzioni-03.md) | yes | **Risk:** simulates internal events |
| `0f` | [`OnSetTimer`](usb/funzioni-03.md) | yes | Change |
| `10` | [`OnPowerOff`](usb/funzioni-03.md) | no | Change |
| `11` | [`OnConfigSys`](usb/funzioni-03.md) | yes | Change |
| `12` | [`OnSetParamLong`](usb/funzioni-03.md) | yes | Change |
| `14` | [`OnUartLibConfig`](usb/funzioni-03.md) | yes | **Risk:** serial port |
| `15` | [`OnUartLibRead`](usb/funzioni-03.md) | yes | Change |
| `16` | [`OnUartLibWrite`](usb/funzioni-03.md) | yes | **Risk:** serial port |
| `17` | [`OnLoadAwbCtLut`](usb/funzioni-03.md) | no | Change |
| `18` | [`OnI2cSend`](usb/funzioni-03.md) | yes | **Risk:** writes to internal components |
| `19` | [`OnI2cGet`](usb/funzioni-03.md) | yes | **Risk:** reads internal components |
| `1a` | [`OnI2cConfig`](usb/funzioni-03.md) | yes | **Risk:** configures the internal bus |
| `1b` | [`OnI2cWriteBurst`](usb/funzioni-03.md) | yes | **Risk:** writes to internal components |
| `1c` | [`OnI2cReadBurst`](usb/funzioni-03.md) | yes | **Risk:** reads internal components |
| `1e` | [`OnSetWbValues`](usb/funzioni-03.md) | yes | Change |
| `1f` | [`OnSetMode`](usb/funzioni-03.md) | no | Change |
| `20` | [`OnSetAeMode`](usb/funzioni-03.md) | no | Change |
| `21` | [`OnSetMeanBlackNoise`](usb/funzioni-03.md) | yes | Change |
| `22` | [`OnEnableIsspuBlock`](usb/funzioni-03.md) | yes | Change |
| `23` | [`OnInitSensor`](usb/funzioni-03.md) | no | **Risk:** restarts the sensor |
| `24` | [`OnSetBle`](usb/funzioni-03.md) | yes | Change |
| `25` | [`OnEdgeEnhancement`](usb/funzioni-03.md) | yes | Change |
| `26` | [`OnSetWbMode`](usb/funzioni-03.md) | no | Change |
| `27` | [`OnGetWhiteBalance`](usb/funzioni-03.md) | no | Read |
| `28` | [`OnConfigAf`](usb/funzioni-03.md) | yes | Change |
| `29` | [`OnSetActiveTable`](usb/funzioni-03.md) | yes | Change |
| `2a` | [`OnGetAfValue`](usb/funzioni-03.md) | no | Read |
| `2b` | [`OnConfigBlackLevel`](usb/funzioni-03.md) | yes | Change |
| `2c` | [`OnGetLumaHistogram`](usb/funzioni-03.md) | no | Read |
| `2d` | [`OnGetWeightedLuma`](usb/funzioni-03.md) | no | Read |
| `2e` | [`OnGetExposureValueStep`](usb/funzioni-03.md) | no | Read |
| `2f` | [`OnSetExposureDeviation`](usb/funzioni-03.md) | no | Change |
| `30` | [`OnPlaybackZoom`](usb/funzioni-03.md) | yes | Change |
| `31` | [`OnLoadFontFile`](usb/funzioni-03.md) | yes | Change |
| `32` | [`OnTuneDisplay`](usb/funzioni-03.md) | yes | Change |
| `33` | [`OnDisplayWindow`](usb/funzioni-03.md) | yes | Change |
| `35` | [`OnConfigCounter`](usb/funzioni-03.md) | yes | **Risk:** processor counters |
| `36` | [`OnSetCounter`](usb/funzioni-03.md) | no | **Risk:** processor counters |
| `37` | [`OnGpioSelect`](usb/funzioni-03.md) | yes | **Risk:** processor pins |
| `38` | [`OnGpioConfig`](usb/funzioni-03.md) | yes | **Risk:** processor pins |
| `39` | [`OnGpioGet`](usb/funzioni-03.md) | yes | Change |
| `3a` | [`OnGpioSet`](usb/funzioni-03.md) | yes | **Risk:** processor pins |
| `3b` | [`OnDrawText`](usb/funzioni-03.md) | yes | Change |
| `3c` | [`OnDrawFile`](usb/funzioni-03.md) | yes | Change |
| `3d` | [`OnSetGda`](usb/funzioni-03.md) | yes | Change: graphics attributes, not pins |
| `3e` | [`OnDrawShape`](usb/funzioni-03.md) | yes | Change |
| `3f` | [`OnDrawTextId`](usb/funzioni-03.md) | yes | Change |
| `40` | [`OnSetSensorWindow`](usb/funzioni-03.md) | yes | **Risk:** sensor |
| `41` | [`OnConfigThumbnail`](usb/funzioni-03.md) | yes | Change |
| `42` | [`OnThumbnailShiftUp`](usb/funzioni-03.md) | no | Change |
| `43` | [`OnThumbnailShiftDown`](usb/funzioni-03.md) | no | Change |
| `44` | [`OnGetFirstThumbnail`](usb/funzioni-03.md) | yes | Read |
| `45` | [`OnSetOsdCLut`](usb/funzioni-03.md) | yes | Change |
| `46` | [`OnSetImageSize`](usb/funzioni-03.md) | yes | Change |
| `47` | [`OnSetFormatConvert`](usb/funzioni-03.md) | yes | Change |
| `48` | [`OnConfigSubWindowsAf`](usb/funzioni-03.md) | yes | Change |
| `49` | [`OnGetSubWindowsAf`](usb/funzioni-03.md) | no | Read |
| `4a` | [`OnConfigHlRect`](usb/funzioni-03.md) | yes | Change |
| `4b` | [`OnSetHlRect`](usb/funzioni-03.md) | yes | Change |
| `4c` | [`OnShowHlRect`](usb/funzioni-03.md) | no | Change |
| `4d` | [`OnLoadStringFile`](usb/funzioni-03.md) | yes | Change |
| `4e` | [`OnSetChromaCorrection`](usb/funzioni-03.md) | yes | Change |
| `4f` | [`OnSetChromaEnhancement`](usb/funzioni-03.md) | yes | Change |
| `50` | [`OnCaptureAudioMessage`](usb/funzioni-03.md) | no | Change |
| `51` | [`OnStopRecording`](usb/funzioni-03.md) | yes | Change: **stops** recording and returns its length |
| `52` | [`OnAudioConfig`](usb/funzioni-03.md) | yes | Change |
| `53` | [`OnPlayAudioMessage`](usb/funzioni-03.md) | no | Change |
| `54` | [`OnRecordPlayAudio`](usb/funzioni-03.md) | no | Change |
| `55` | [`OnBeep`](usb/funzioni-03.md) | yes | Change |
| `57` | [`OnDpofAddJobRead`](usb/funzioni-03.md) | yes | Change |
| `58` | [`OnDpofAddJobWrite`](usb/funzioni-03.md) | no | Change |
| `59` | [`OnDpofReadWriteFile`](usb/funzioni-03.md) | yes | **Risk:** reads or writes the print file |
| `5a` | [`OnDpofRelease`](usb/funzioni-03.md) | no | Change |
| `5b` | [`OnDpofRemoveJob`](usb/funzioni-03.md) | yes | Change |
| `5c` | [`OnDpofGetFirstJobInFile`](usb/funzioni-03.md) | no | Change |
| `5d` | [`OnDpofGetNextJobRead`](usb/funzioni-03.md) | yes | Change |
| `5e` | [`OnDpofGetNextJobWrite`](usb/funzioni-03.md) | no | Change |
| `5f` | [`OnDpofInit`](usb/funzioni-03.md) | yes | Change |
| `60` | [`OnSetPreviewExposure`](usb/funzioni-03.md) | no | Change |
| `61` | [`OnSetCaptureExposure`](usb/funzioni-03.md) | no | Change |
| `62` | [`OnConfigAeParams`](usb/funzioni-03.md) | yes | Change |
| `63` | [`OnSetCcd`](usb/funzioni-03.md) | no | **Risk:** sensor |
| `64` | [`OnGetPreviewExposure`](usb/funzioni-03.md) | no | Read |
| `65` | [`OnGetCaptureExposure`](usb/funzioni-03.md) | no | Read |
| `66` | [`OnSetPreviewExpLimit`](usb/funzioni-03.md) | yes | Change |
| `67` | [`OnSetCaptureExpLimit`](usb/funzioni-03.md) | yes | Change |
| `68` | [`OnPipModeActivate`](usb/funzioni-03.md) | yes | Change |
| `69` | [`OnGetDramImgParams`](usb/funzioni-03.md) | no | Read |
| `6a` | [`OnSetAwbCtc`](usb/funzioni-03.md) | yes | Change |
| `6b` | [`OnSetAwbWeightLuts`](usb/funzioni-03.md) | yes | Change |
| `6c` | [`OnPipLayerCreate`](usb/funzioni-03.md) | yes | Change |
| `6d` | [`OnPipLayerDestroy`](usb/funzioni-03.md) | no | Change |
| `6e` | [`OnPipLayerShow`](usb/funzioni-03.md) | yes | Change |
| `6f` | [`OnPipSetAttrib`](usb/funzioni-03.md) | yes | Change |
| `70` | [`OnSensorShutterConfig`](usb/funzioni-03.md) | yes | **Risk:** shutter |
| `71` | [`OnConfigStrobePin`](usb/funzioni-03.md) | yes | **Risk:** flash |
| `72` | [`OnConfigRER`](usb/funzioni-03.md) | yes | **Risk:** flash |
| `73` | [`OnEnableRER`](usb/funzioni-03.md) | no | Change |
| `74` | [`OnConfigFlashTrigger`](usb/funzioni-03.md) | yes | **Risk:** flash |
| `75` | [`OnSetFlashTrigger`](usb/funzioni-03.md) | no | **Risk:** flash |
| `76` | [`OnSetCustomExposure`](usb/funzioni-03.md) | yes | Change |
| `77` | [`OnSetOsdDisplayAttr`](usb/funzioni-03.md) | yes | Change |
| `78` | [`OnOsdDrawFile`](usb/funzioni-03.md) | yes | Change |
| `79` | [`OnOsdDrawShape`](usb/funzioni-03.md) | yes | Change |
| `7a` | [`OnOsdTextOutId`](usb/funzioni-03.md) | yes | Change |
| `7b` | [`OnOsdTextOut`](usb/funzioni-03.md) | yes | Change |
| `7c` | [`OnOsdDrawTextId`](usb/funzioni-03.md) | yes | Change |
| `7d` | [`OnOsdDrawText`](usb/funzioni-03.md) | yes | Change |
| `7e` | [`OnDPOFSetHeaderParam`](usb/funzioni-03.md) | yes | Change |
| `7f` | [`OnDPOFGetHeaderParam`](usb/funzioni-03.md) | yes | Change |
| `80` | [`OnDpofGetPrevJobRead`](usb/funzioni-03.md) | yes | Change |
| `81` | [`OnDpofGetPrevJobWrite`](usb/funzioni-03.md) | no | Change |
| `82` | [`OnDpofSetJobParamInt`](usb/funzioni-03.md) | yes | Change |
| `83` | [`OnDpofGetJobParamIntRead`](usb/funzioni-03.md) | yes | Change |
| `84` | [`OnDpofGetJobParamIntWrite`](usb/funzioni-03.md) | no | Change |
| `85` | [`OnDpofSetJobParamStr`](usb/funzioni-03.md) | yes | Change |
| `86` | [`OnDpofAddSrcToJobRead`](usb/funzioni-03.md) | yes | Change |
| `87` | [`OnDpofAddSrcToJobWrite`](usb/funzioni-03.md) | no | Change |
| `88` | [`OnDpofRemoveSrc`](usb/funzioni-03.md) | yes | Change |
| `89` | [`OnDpofRemoveImage`](usb/funzioni-03.md) | yes | Change |
| `8a` | [`OnDpofGetImageData`](usb/funzioni-03.md) | yes | Change |
| `8b` | [`OnDpofSetSrcParam`](usb/funzioni-03.md) | yes | Change |
| `8c` | [`OnDpofGetFirstSrcRead`](usb/funzioni-03.md) | yes | Change |
| `8d` | [`OnDpofGetFirstSrcWrite`](usb/funzioni-03.md) | no | Change |
| `8e` | [`OnDpofGetNextSrcRead`](usb/funzioni-03.md) | yes | Change |
| `8f` | [`OnDpofGetNextSrcWrite`](usb/funzioni-03.md) | no | Change |
| `90` | [`OnDpofGetPrevSrcRead`](usb/funzioni-03.md) | yes | Change |
| `91` | [`OnDpofGetPrevSrcWrite`](usb/funzioni-03.md) | no | Change |
| `92` | [`OnGetCaptureImageSize`](usb/funzioni-03.md) | yes | Read |
| `93` | [`OnXmtFile`](usb/funzioni-03.md) | no | Read |
| `95` | [`OnRcvFile`](usb/funzioni-03.md) | yes | **Risk:** deletes the chosen file, then receives the new one |
| `96` | [`OnDpofGetJobParamStr`](usb/funzioni-03.md) | yes | Change |
| `97` | [`OnDpofGetSrcParam`](usb/funzioni-03.md) | yes | Change |
| `98` | [`OnGetImage`](usb/funzioni-03.md) | no | Read, but can block the channel |
| `99` | [`OnXmtThumbnail`](usb/funzioni-03.md) | no | Read |
| `9a` | [`OnGetVideo`](usb/funzioni-03.md) | yes | Nothing: only prints a message |
| `9b` | [`OnDpofIsContImageRead`](usb/funzioni-03.md) | yes | Change |
| `9c` | [`OnDpofIsContImageWrite`](usb/funzioni-03.md) | no | Change |
| `9d` | [`OnGetAudioOverUsbCaps`](usb/funzioni-03.md) | no | Read |
| `ab` | [`OnSetDcfFreeChars`](usb/funzioni-03.md) | yes | Change |
| `ac` | [`OnSetNextDcfKey`](usb/funzioni-03.md) | yes | Change |
| `ad` | [`OnGetDcfInfo`](usb/funzioni-03.md) | yes | Read |
| `ae` | [`OnSetFileType`](usb/funzioni-03.md) | yes | Change |
| `b0` | [`OnSetStatisticsPattern`](usb/funzioni-03.md) | yes | Change |
| `b1` | [`OnSetFileName`](usb/funzioni-03.md) | yes | Change |
| `b2` | [`OnSetCurrentImage`](usb/funzioni-03.md) | yes | Change |
| `b3` | [`OnGetCurrentImage`](usb/funzioni-03.md) | no | Read |
| `b4` | [`OnStatisticsEnable`](usb/funzioni-03.md) | yes | Change |
| `b5` | [`OnRegisterMedia`](usb/funzioni-03.md) | yes | **Risk:** registers a memory |
| `b6` | [`OnGetStorageMediaStatus`](usb/funzioni-03.md) | no | Read |
| `b7` | [`OnFormatStorageMedia`](usb/funzioni-03.md) | no | **Risk:** formats the memory |
| `b8` | [`OnSetPath`](usb/funzioni-03.md) | yes | Change |
| `b9` | [`OnGetFileAttributes`](usb/funzioni-03.md) | no | Read |
| `ba` | [`OnFileOperation`](usb/funzioni-03.md) | yes | **Risk:** deletes or protects photos and folders |
| `bb` | [`OnSetStatistics`](usb/funzioni-03.md) | no | Change |
| `bc` | [`OnGetFirstFileAttributes`](usb/funzioni-03.md) | no | Read |
| `bd` | [`OnGetNextFileAttributes`](usb/funzioni-03.md) | no | Read |
| `be` | [`OnSetStatisticsGeometry`](usb/funzioni-03.md) | yes | Change |
| `bf` | [`OnMountStorageMedia`](usb/funzioni-03.md) | no | **Risk:** remounts the memory |
| `c1` | [`OnSetImageProcessing`](usb/funzioni-03.md) | no | Change |
| `c2` | [`OnSetImageProcessingEnable`](usb/funzioni-03.md) | yes | Change |
| `c7` | [`OnSetCustomQTs`](usb/funzioni-03.md) | no | Change |
| `c8` | [`OnSetEmulationParams`](usb/funzioni-03.md) | no | Change |
| `cb` | [`OnSetClock`](usb/funzioni-03.md) | yes | **Risk:** processor clocks |
| `cc` | [`OnGetClock`](usb/funzioni-03.md) | no | Read |
| `cf` | [`OnButtonConfig`](usb/funzioni-03.md) | yes | Change |
| `d0` | [`OnQueryStatus`](usb/funzioni-03.md) | no | Read, but clears some warnings |
| `d2` | [`OnUsbConnect`](usb/funzioni-03.md) | no | Change |
| `d3` | [`OnSetUsbMode`](usb/funzioni-03.md) | no | Change |
| `e0` | [`OnPlaybackClipCmd`](usb/funzioni-03.md) | yes | Change |
| `e1` | [`OnSetCompressionRatio`](usb/funzioni-03.md) | no | Change |
| `e2` | [`OnSetSequenceLength`](usb/funzioni-03.md) | yes | Change |
| `e3` | [`OnGetSequenceLength`](usb/funzioni-03.md) | no | Read |
| `e4` | [`OnSetImageExif`](usb/funzioni-03.md) | yes | Change |
| `e5` | [`OnGetImageExif`](usb/funzioni-03.md) | yes | Read |
| `e6` | [`OnGetImageAttributes`](usb/funzioni-03.md) | no | Read |
| `e7` | [`OnConfigMovie`](usb/funzioni-03.md) | yes | Change |
| `e8` | [`OnGetImageExifReadCount`](usb/funzioni-03.md) | no | Read |
| `e9` | [`OnGetImageDateTime`](usb/funzioni-03.md) | no | Read |
| `ea` | [`OnConfigDramCapture`](usb/funzioni-03.md) | no | Change |
| `eb` | [`OnConfigCapture`](usb/funzioni-03.md) | yes | Change |
| `ec` | [`OnConfigNin1Mode`](usb/funzioni-03.md) | yes | Change |
| `ed` | [`OnConfirmStore`](usb/funzioni-03.md) | no | Change |
| `ee` | [`OnGetCaptureStatus`](usb/funzioni-03.md) | no | Read; tries to reserve memory |
| `ef` | [`OnMonitorCmd`](usb/funzioni-03.md) | yes | **Risk:** runs a monitor command |
| `f0` | [`OnSetPcVideoStreamCfg`](usb/funzioni-03.md) | no | Change |
| `f1` | [`OnConfigMemAccess`](usb/funzioni-03.md) | yes | Change |
| `f2` | [`OnSetMem`](usb/funzioni-03.md) | no | **Risk:** writes to RAM or internal flash |
| `f3` | [`OnGetMem`](usb/funzioni-03.md) | no | Read |
| `f8` | [`OnGetCoachVersion`](usb/funzioni-03.md) | no | Read |
| `f9` | [`OnUpgradeFlashFromCard`](usb/funzioni-03.md) | no | **Risk:** updates the firmware from the card |
| `fa` | [`OnSetLong`](usb/funzioni-03.md) | yes | **Risk:** writes to any address |
| `fb` | [`OnHostPostMessage`](usb/funzioni-03.md) | yes | **Risk:** simulates internal events |
| `fd` | [`OnEditImage`](usb/funzioni-03.md) | yes | Change |
| `fe` | [`OnGetLongRead`](usb/funzioni-03.md) | yes | Read |
| `ff` | [`OnGetLongWrite`](usb/funzioni-03.md) | no | Read |
