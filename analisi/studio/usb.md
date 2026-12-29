# USB remote control

Global ST500 firmware 1008241. Enabling, reading, shooting, downloading and writing to RAM have been tested on the camera: see [prove-usb.md](prove-usb.md). The rest is read from the code.

**Seen** in the code · **deduced** · **unknown**. Facts without a mark are seen in the code.

Read-only client: [`st500_usb.py`](st500_usb.py). Scripts that do more: [prove-usb/](prove-usb/README.md).

## Summary

1. In USB mode 0 the camera accepts vendor requests on the control endpoint and passes them to 209 commands.
2. The bulk endpoints are `0x01` (to the camera) and `0x81` (to the computer).
3. Leave a short pause between commands: the camera may clear the length of the next one.
4. Photos reread curve, matrix and tint at every shot, so writing them to RAM is enough. Everything is lost at power off.

## 1. Enabling it

With **custom firmware 0.6 or later**: USB menu on **Computer**, card inserted, cable connected with the camera off, power on with ▶ (Play).

With the **original firmware**: the same, but the USB menu on **Auto** and an empty file `WDM.txt` on the card. Path in the code:

| Step | Function | What happens |
|--:|---|---|
| 1 | `S_CheckMode` `80002f4c` | If `IsUsbConnected` is not 0, chooses mode `0x23` |
| 2 | `MountMedia` `80740a68` | With an external card and mode `0x23`, looks for `WDM.txt` or `TestForte.txt` and sets `TryConnectWDM` and `bWDMPCmode` |
| 3 | `HCE_ChangeHCEMode4Bootup` `80738d40` | Disconnects USB, returns to the saved mode, sets USB mode 0 and reconnects |
| 4 | same function | Starts white balance and exposure, **opens the lens**, goes to preview `0x40` |

Conditions:

- The card must be **external** (`sSMediaStatus+0x52` = 1).
- The file is not looked for in demo mode (`ConfigGet(0xd1)` = 1) or if `S_info+0x25` is not 0.
- `FWUP.TXT`, `up.grade` and adjustment scripts are checked first. **The card must hold only `WDM.txt`** and photos.
- Do not touch the keys during power on: Tele + half shutter can start `RestoreADJData`.
- The lens opens: keep the front clear.

### How requests arrive

1. `UsbAgent` `80802630` (mode 0) registers vendor requests only, with `UsbRegisterReadSetupTransfers(phy, 4)`.
2. `UsbDeviceOnSetup` `802bce0c` signals event `0x200` for vendor requests.
3. `UsbDeviceReadSetup` `802bd258` copies the 8 bytes to `sSetup` `80a2a3e8`.
4. `UsbClientCommand` `80802c60` splits command and parameter.
5. `CmdDispatcher` and `CommandDispatch` `807fb748` look the command up in `sAppCmd` `809abd88`.

The listening thread starts only **after `SET_CONFIGURATION`**, normally sent by the computer. Do not repeat it needlessly. The other `UsbAgent`, at `807fa5b0`, is mode 6 (disk and control).

### Descriptors

| Field | Value in mode 0 |
|---|---|
| VID, PID | `1fab`, `4343` |
| Configuration | 1 |
| Interface | 0, class 0/0/0 |
| Endpoints | `0x01` bulk OUT, `0x81` bulk IN |
| Packet | 512 bytes at high speed, 64 at full speed |

`UsbCreateEndpointDesc` `802c01b8` converts internal numbers: address = `(n & 1) << 7 | n >> 1`, so 2 → `0x01`, 3 → `0x81`, 5 → `0x82`. `0x82` is opened but **not declared** in the descriptor.

macOS works with libusb. Linux should too; Windows should need WinUSB (deduced).

## 2. Request format

| Field | Value |
|---|---|
| `bmRequestType` | `0x40` to the camera, `0xC0` to the computer |
| `bRequest` | ignored; use 0 |
| `wValue` | high byte = command, low byte = parameter |
| `wIndex` | 2-byte input, only with `0xC0` |
| `wLength` | data length in the request; 0 = data over bulk |

Numbers are little-endian.

| Case | Input | Reply |
|---|---|---|
| `0xC0`, `wLength` ≠ 0 | the 2 bytes of `wIndex` | on endpoint 0 |
| `0x40`, `wLength` ≠ 0 | the `wLength` bytes sent | if the command replies, on **bulk `0x81`** |
| `wLength` = 0 | bulk `0x01`, first block at most 64 bytes | bulk `0x81`, after an empty confirmation packet |

Seen in `UsbClientRead` `80802e68` and `UsbClientWrite` `80802d70`.

Files, thumbnails and images (`93`, `99`, `98`) and memory sectors (`f3` types 2–8) send several blocks: ask for them with `wLength` = 0.

### Pitfalls

- **Length must be exact.** With `0xC0` the camera sends all it has, ignoring `wLength`.
- **Pause between commands.** With `0x40` the camera confirms and *then* clears `wLength` in the only global copy. The client waits 20 ms, a cautious choice.
- **Never two requests at once.**
- **Errors are silent.** An unknown command, or one without a reply, just times out.
- **After an error, stop.** A waiting command blocks all the following ones.
- **The queue holds 100 items.** If it fills, the camera halts (`OsSysHaltEx`).
- **The buffer is not cleared.** End texts with a zero byte.
- Always use `0x40` and `0xC0`: bit 0 of `bmRequestType` makes the camera treat the request as a disk command.

## 3. The 209 commands

- **Input**: bytes read. "par" = uses the low byte of `wValue`. "then…" = a second block. "own read" = the handler reads its data by itself.
- **Reply**: bytes returned. "text+0" = text ending in zero. "—" = none.
- **Risk**, my judgment: **L** low · **M** medium, changes state, usually until power off · **H** high: permanent memory, hardware, files, hangs.
- "struct": the fields were not worked out.
- Wrong addresses, pointers or numbers can hang the camera with any command.

| Command | Function | Input | Reply | Effect | Risk |
|---|---|---|---|---|:-:|
| `01` | `OnTransactionCompleted` `80802fd4` | — | — | Nothing: empty function | L |
| `02` | `OnTransactionAborted` `80802fdc` | — | — | Cancels the current bulk transfer (`bUsbTxAbort`=1). The only one run at once, without the queue | L |
| `03` | `OnGetParamLong` `8080369c` | 2: number | 4 | Reads a 32-bit parameter | L |
| `04` | `OnSetParamArray` `808031d4` | 6: number, index, count; then block ≤1000 | — | Writes a multi-value parameter | M |
| `05` | `OnGetParamArray` `8080324c` | 6: number, index, bytes | as requested | Reads a multi-value parameter | L |
| `06` | `OnRestoreUsp` `8080325c` | — | — | `AppCsRestore(1)`: restores the user settings | H |
| `07` | `OnUpdateUsp` `8080327c` | — | 2 | Saves the user settings permanently | H |
| `08` | `OnUpdateFsp` `808032a8` | — | 2 | Saves the factory settings permanently | H |
| `09` | `OnRevertFsp` `808032d4` | — | — | `AppCsRestore(0)`: restores the factory settings | H |
| `0a` | `OnGetFreeParams` `80803488` | 2: first; par = n | 2n | Reads n free parameters | L |
| `0b` | `OnSetFreeParams` `8080353c` | 2: first; par = n; then 2n | — | Writes n free parameters | M |
| `0c` | `OnSetParam` `808035f0` | 4: number, value | — | Sets a 16-bit parameter | M |
| `0d` | `OnGetParam` `80803618` | 2: number | 2 | Reads a 16-bit parameter | L |
| `0e` | `OnSendHceMsg` `8080304c` | 2: message; par = data | — | Puts a message in the HCE queue (keys included) | H |
| `0f` | `OnSetTimer` `80803124` | 2: time; par = timer and type | — | Creates an HCE timer | M |
| `10` | `OnPowerOff` `80807b10` | — | — | Powers off | M |
| `11` | `OnConfigSys` `808036cc` | 1; par = 0/1/2 | — | Visible layer (0), display (1), display standard (2) | M |
| `12` | `OnSetParamLong` `80803648` | 6: number, 32-bit value | — | Sets a 32-bit parameter | M |
| `14` | `OnUartLibConfig` `808032f4` | 6: speed and format; par 0 = close | — | Opens or closes the serial port | H |
| `15` | `OnUartLibRead` `80803348` | 2: n | n | Reads from the serial port; may wait | M |
| `16` | `OnUartLibWrite` `808033f0` | 2: n; then n bytes | — | Writes to the serial port | H |
| `17` | `OnLoadAwbCtLut` `808038dc` | par | — | Loads a color temperature table | M |
| `18` | `OnI2cSend` `808053b4` | 4: register, value | — | Writes to I2C | H |
| `19` | `OnI2cGet` `808053dc` | 2: register | 2 | Reads an I2C register | H |
| `1a` | `OnI2cConfig` `80805400` | 2; par = bit fields | — | Configures I2C access | H |
| `1b` | `OnI2cWriteBurst` `80805430` | 4+n: address, n, data | — | Writes several bytes to I2C | H |
| `1c` | `OnI2cReadBurst` `80805458` | 4: address, n | n × width | Reads several bytes from I2C | H |
| `1e` | `OnSetWbValues` `808038fc` | 6: three gains | — | Sets the white balance | M |
| `1f` | `OnSetMode` `8080378c` | par = mode | — | Changes mode; some values restart the camera, see [aggiornamento.md](aggiornamento.md) | M |
| `20` | `OnSetAeMode` `808037c8` | par | — | Exposure mode; with bit 7, automatic gain | M |
| `21` | `OnSetMeanBlackNoise` `80803810` | 2; par | — | Mean black noise | M |
| `22` | `OnEnableIsspuBlock` `80803834` | 4: block, on/off | — | Turns a processing block on or off | M |
| `23` | `OnInitSensor` `8080385c` | par | — | Restarts the sensor | H |
| `24` | `OnSetBle` `8080740c` | struct | — | Black compensation | M |
| `25` | `OnEdgeEnhancement` `80803894` | 2; par ff = filter | — | Edges | M |
| `26` | `OnSetWbMode` `8080392c` | par | — | White balance mode | M |
| `27` | `OnGetWhiteBalance` `8080394c` | — | 6 | Reads the three white balance gains | L |
| `28` | `OnConfigAf` `80803974` | 8 or 4; par | — | AF window (par 0) or thresholds | M |
| `29` | `OnSetActiveTable` `80803b1c` | 4: type, table; par | — | Active table: 0 gamma, 1 edges, 3 lens, 4 lens color | M |
| `2a` | `OnGetAfValue` `80803ac8` | — | 8 | Two AF values, high word first | L |
| `2b` | `OnConfigBlackLevel` `80807430` | 48, struct | — | Black level, preview or photo | M |
| `2c` | `OnGetLumaHistogram` `80803bcc` | par | 2n+2 | Histogram | L |
| `2d` | `OnGetWeightedLuma` `80803bf0` | — | 2 | Weighted brightness | L |
| `2e` | `OnGetExposureValueStep` `80803c1c` | — | 2 | Exposure step | L |
| `2f` | `OnSetExposureDeviation` `80803c48` | par | — | Exposure compensation | M |
| `30` | `OnPlaybackZoom` `80803d2c` | 8: rectangle | — | Playback zoom | M |
| `31` | `OnLoadFontFile` `80807178` | name | — | Loads a font | M |
| `32` | `OnTuneDisplay` `80807b30` | 5 | — | Adjusts the display | M |
| `33` | `OnDisplayWindow` `808073cc` | 10; par | — | Display window | M |
| `35` | `OnConfigCounter` `80807198` | 8; par = channel, type | — | Configures a PWM counter | H |
| `36` | `OnSetCounter` `80807214` | par = channel, on/off | — | Starts or stops a PWM counter | H |
| `37` | `OnGpioSelect` `80805308` | 1: pin; par = port | — | Chooses a pin's function | H |
| `38` | `OnGpioConfig` `80805334` | 1; par | — | Pin direction | H |
| `39` | `OnGpioGet` `80805360` | 1; par | 2 | Reads a pin | M |
| `3a` | `OnGpioSet` `80805388` | 1; par bit 7 = value | — | Changes a pin | H |
| `3b` | `OnDrawText` `80803dcc` | 4: x, y; par = n; then n bytes | — | Draws text | M |
| `3c` | `OnDrawFile` `80803e78` | 48: name[40], rectangle; par | — | Draws a file | M |
| `3d` | `OnSetGda` `80803d94` | 8; par | — | Graphics attributes (not pins) | M |
| `3e` | `OnDrawShape` `80803d5c` | 8: rectangle; par = shape | — | Draws a shape | M |
| `3f` | `OnDrawTextId` `80803efc` | 6: text, x, y; par | — | Draws a numbered text | M |
| `40` | `OnSetSensorWindow` `8080560c` | 10: window | — | Changes the sensor window | H |
| `41` | `OnConfigThumbnail` `80803f78` | struct | — | Configures the on-screen thumbnails | M |
| `42` | `OnThumbnailShiftUp` `80803f34` | par = n | — | Scrolls the thumbnails | M |
| `43` | `OnThumbnailShiftDown` `80803f54` | par = n | — | Scrolls the thumbnails back | M |
| `44` | `OnGetFirstThumbnail` `80803fa4` | 2 (ignored) | 2 | First thumbnail shown | L |
| `45` | `OnSetOsdCLut` `808044f4` | 4: color; par = entry | — | OSD palette | M |
| `46` | `OnSetImageSize` `80805644` | 4: width, height; par | — | Image size | M |
| `47` | `OnSetFormatConvert` `80805694` | 24: variant, 9 coefficients, offsets | — | **Color matrix and offset**, applied at once (section 5) | M |
| `48` | `OnConfigSubWindowsAf` `808039c8` | 14; par | — | AF zones | M |
| `49` | `OnGetSubWindowsAf` `80803a18` | par | 4+4·a·b | Edges per AF zone | L |
| `4a` | `OnConfigHlRect` `8080557c` | 10; par | — | Configures an OSD frame | M |
| `4b` | `OnSetHlRect` `808055c8` | 8; par | — | Moves an OSD frame | M |
| `4c` | `OnShowHlRect` `8080554c` | par | — | Shows or hides a frame | M |
| `4d` | `OnLoadStringFile` `80804b3c` | name | — | Loads a file of interface texts | M |
| `4e` | `OnSetChromaCorrection` `80805908` | 4 | — | Chroma correction in preview; turns enhancement off | M |
| `4f` | `OnSetChromaEnhancement` `80805984` | 10 | — | Chroma enhancement in preview; turns correction off | M |
| `50` | `OnCaptureAudioMessage` `80803fd0` | — | — | Records a voice message (creates data) | M |
| `51` | `OnStopRecording` `80803ff0` | 4 (ignored) | 4: duration | **Stops** recording and returns its length | M |
| `52` | `OnAudioConfig` `80804024` | 6; par | — | Configures audio | M |
| `53` | `OnPlayAudioMessage` `80804054` | — | — | Plays the voice message | M |
| `54` | `OnRecordPlayAudio` `80804074` | par | — | Records or plays audio | M |
| `55` | `OnBeep` `80807c24` | 4: tone, duration | — | Beeps | L |
| `57` | `OnDpofAddJobRead` `80807550` | 4+text | — | DPOF: adds a print; result with `58` | M |
| `58` | `OnDpofAddJobWrite` `80807584` | — | 4 | DPOF: result of `57` | L |
| `59` | `OnDpofReadWriteFile` `808075d4` | 2; par = read/write | — | DPOF: reads or writes the print file | H |
| `5a` | `OnDpofRelease` `808075f8` | par | — | DPOF: closes | M |
| `5b` | `OnDpofRemoveJob` `80807618` | 4: job | — | DPOF: removes a print | M |
| `5c` | `OnDpofGetFirstJobInFile` `8080763c` | par | 4 | DPOF: first job | L |
| `5d` | `OnDpofGetNextJobRead` `8080766c` | 4: job | — | DPOF: finds the next job; result with `5e` | L |
| `5e` | `OnDpofGetNextJobWrite` `80807698` | — | 4 | DPOF: result of `5d` | L |
| `5f` | `OnDpofInit` `80807598` | 12 | — | DPOF: prepares | M |
| `60` | `OnSetPreviewExposure` `808040a4` | par | — | Preview exposure; bit 7 = different step | M |
| `61` | `OnSetCaptureExposure` `808040e0` | par | — | Photo exposure; like `60` | M |
| `62` | `OnConfigAeParams` `8080411c` | 6 | — | Automatic exposure parameters | M |
| `63` | `OnSetCcd` `80807b78` | par; own read ≤1000 | — | Sensor timing data | H |
| `64` | `OnGetPreviewExposure` `80804184` | par bit 7 | 2 | Preview exposure | L |
| `65` | `OnGetCaptureExposure` `808041c4` | par bit 7 | 2 | Photo exposure | L |
| `66` | `OnSetPreviewExpLimit` `80804204` | 2: minimum, maximum | — | Preview exposure limits | M |
| `67` | `OnSetCaptureExpLimit` `80804278` | 4: two pairs | — | Photo exposure limits | M |
| `68` | `OnPipModeActivate` `80804978` | 2; par | — | Picture in picture | M |
| `69` | `OnGetDramImgParams` `80807ae0` | par | 16 | Address and size of an image in RAM | L |
| `6a` | `OnSetAwbCtc` `80804304` | struct | — | Color temperature matrices of auto white balance | M |
| `6b` | `OnSetAwbWeightLuts` `80804330` | 64, then a second block of 64 | — | Auto white balance weights | M |
| `6c` | `OnPipLayerCreate` `808047f4` | 16; par | — | Creates a layer | M |
| `6d` | `OnPipLayerDestroy` `80804868` | par (ignored) | — | Deletes a layer | M |
| `6e` | `OnPipLayerShow` `808048a4` | 2; par | — | Shows a layer | M |
| `6f` | `OnPipSetAttrib` `808048f4` | 20; par | — | Layer attributes | M |
| `70` | `OnSensorShutterConfig` `80803020` | 4; par | — | Shutter timing | H |
| `71` | `OnConfigStrobePin` `80804388` | 12 | — | Flash pins | H |
| `72` | `OnConfigRER` `8080441c` | 8; par | — | Red-eye reduction | H |
| `73` | `OnEnableRER` `80804494` | par | — | Red-eye on/off | M |
| `74` | `OnConfigFlashTrigger` `808043d4` | 4 | — | Flash timing | H |
| `75` | `OnSetFlashTrigger` `808043fc` | par | — | Flash mode | H |
| `76` | `OnSetCustomExposure` `80803c68` | 3; par; then ≤100 | — | Custom exposure | M |
| `77` | `OnSetOsdDisplayAttr` `808044bc` | 10 | — | OSD attributes | M |
| `78` | `OnOsdDrawFile` `80804564` | 50: window, name[40], rectangle | — | Draws a file on the OSD | M |
| `79` | `OnOsdDrawShape` `8080452c` | 10 | — | Draws a shape on the OSD | M |
| `7a` | `OnOsdTextOutId` `808046a0` | 8 | — | Numbered text on the OSD | M |
| `7b` | `OnOsdTextOut` `808045f0` | 6: x, y, n; then n | — | Text on the OSD | M |
| `7c` | `OnOsdDrawTextId` `808047a0` | 16 | — | Numbered text with colors | M |
| `7d` | `OnOsdDrawText` `808046d0` | 14 (n in fifth position); then n | — | Text with colors | M |
| `7e` | `OnDPOFSetHeaderParam` `808076ac` | 4+text | — | DPOF: writes the header | M |
| `7f` | `OnDPOFGetHeaderParam` `808076dc` | 2; par | text+0 | DPOF: reads the header | L |
| `80` | `OnDpofGetPrevJobRead` `8080771c` | 4: job | — | DPOF: finds the previous job; result with `81` | L |
| `81` | `OnDpofGetPrevJobWrite` `80807748` | — | 4 | DPOF: result of `80` | L |
| `82` | `OnDpofSetJobParamInt` `8080775c` | 10: job, field, value | — | DPOF: changes a number | M |
| `83` | `OnDpofGetJobParamIntRead` `8080779c` | 6: job, field | — | DPOF: finds a number; result with `84` | L |
| `84` | `OnDpofGetJobParamIntWrite` `808077d4` | — | 4 | DPOF: result of `83` | L |
| `85` | `OnDpofSetJobParamStr` `808077e8` | 6+text | — | DPOF: changes a text | M |
| `86` | `OnDpofAddSrcToJobRead` `80807820` | 6+text | — | DPOF: adds an image; result with `87` | M |
| `87` | `OnDpofAddSrcToJobWrite` `80807860` | — | 4 | DPOF: result of `86` | L |
| `88` | `OnDpofRemoveSrc` `80807874` | 8: job, image | — | DPOF: removes an image | M |
| `89` | `OnDpofRemoveImage` `8080789c` | 6: job, number | — | DPOF: removes an image by number | M |
| `8a` | `OnDpofGetImageData` `808078cc` | 2; par | 8 | DPOF: data of an image | L |
| `8b` | `OnDpofSetSrcParam` `80807910` | 6+text | — | DPOF: changes a field of an image | M |
| `8c` | `OnDpofGetFirstSrcRead` `80807948` | 4: job | — | DPOF: first image; result with `8d` | L |
| `8d` | `OnDpofGetFirstSrcWrite` `80807974` | — | 4 | DPOF: result of `8c` | L |
| `8e` | `OnDpofGetNextSrcRead` `80807988` | 4 | — | DPOF: next image; result with `8f` | L |
| `8f` | `OnDpofGetNextSrcWrite` `808079b4` | — | 4 | DPOF: result of `8e` | L |
| `90` | `OnDpofGetPrevSrcRead` `808079c8` | 4 | — | DPOF: previous image; result with `91` | L |
| `91` | `OnDpofGetPrevSrcWrite` `808079f4` | — | 4 | DPOF: result of `90` | L |
| `92` | `OnGetCaptureImageSize` `80805504` | 2; par 1/2/3 | 4, 2, 4n | Sizes: 1 photo, 2 number of video sizes, 3 list | L |
| `93` | `OnXmtFile` `80806a04` | par bit 0 (section 4) | whole file, bulk only | **Sends a file** in 4096-byte blocks | L |
| `95` | `OnRcvFile` `80806c60` | 4: size, high word first; then the file | — | **Deletes and rewrites** the file chosen with `b1` | H |
| `96` | `OnDpofGetJobParamStr` `80807a08` | 4; par | text+0 | DPOF: text of a job | L |
| `97` | `OnDpofGetSrcParam` `80807a44` | 4; par | text+0 | DPOF: text of an image | L |
| `98` | `OnGetImage` `80806e7c` | — | image, bulk only | Waits **forever** for an image in RAM: can block the channel | M |
| `99` | `OnXmtThumbnail` `80806754` | par bit 0 | thumbnail, bulk only | Sends the EXIF thumbnail | L |
| `9a` | `OnGetVideo` `8080723c` | anything | — | Nothing: only prints a message | L |
| `9b` | `OnDpofIsContImageRead` `80807a80` | 8: job, ?, image at +4 | — | DPOF: finds an image; result with `9c` | L |
| `9c` | `OnDpofIsContImageWrite` `80807acc` | — | 2 | DPOF: result of `9b` | L |
| `9d` | `OnGetAudioOverUsbCaps` `80807c4c` | — | 10 | USB audio capabilities | L |
| `ab` | `OnSetDcfFreeChars` `808049c8` | text; par = which | — | Changes the free letters of DCF names; may start a new folder | M |
| `ac` | `OnSetNextDcfKey` `80804a04` | 4: folder, file | — | Changes the next numbering | M |
| `ad` | `OnGetDcfInfo` `80804a48` | 2: object | 8 | Folder, file and type of an object | L |
| `ae` | `OnSetFileType` `80804b18` | 2 | — | Current file type | M |
| `b0` | `OnSetStatisticsPattern` `808072e4` | 2+data | — | Statistics pattern | M |
| `b1` | `OnSetFileName` `80804b78` | text | — | Current file name; copied without a limit | M |
| `b2` | `OnSetCurrentImage` `80804bb4` | 2: number | — | Chooses the current object | M |
| `b3` | `OnGetCurrentImage` `80804bd8` | — | 2 | Current object | L |
| `b4` | `OnStatisticsEnable` `80807d10` | 12; par | — | Turns statistics on or off | M |
| `b5` | `OnRegisterMedia` `80804c04` | 6 | — | Registers a memory type | H |
| `b6` | `OnGetStorageMediaStatus` `80804c30` | par 0/1 | 10 | 0: photos, shots left, space; 1: geometry. Other values: no reply | L |
| `b7` | `OnFormatStorageMedia` `80804d1c` | par | 2 | **Formats the current memory** | H |
| `b8` | `OnSetPath` `80804d8c` | text | — | Current path; **may create folders** | M |
| `b9` | `OnGetFileAttributes` `80804dac` | par bit 0 | 28 | Name, attributes, size and date of a file | L |
| `ba` | `OnFileOperation` `80804e40` | 2: operation | 2 | Protects, deletes, copies or renames; one operation deletes everything | H |
| `bb` | `OnSetStatistics` `80807d3c` | own read ≤4096 | — | Statistics settings | M |
| `bc` | `OnGetFirstFileAttributes` `80804ea0` | — | 28 | First file in the folder | L |
| `bd` | `OnGetNextFileAttributes` `80804f1c` | — | 28 | Next file | L |
| `be` | `OnSetStatisticsGeometry` `80807d84` | 12+data | — | Statistics geometry | M |
| `bf` | `OnMountStorageMedia` `80804f98` | par = memory | 2 | Mounts a memory and makes it current | H |
| `c1` | `OnSetImageProcessing` `80807c9c` | own read ≤8192 | — | **Loads a curve, matrix or filter** (section 5) | M |
| `c2` | `OnSetImageProcessingEnable` `80807ce4` | 12: filter, mode, index; par | — | Turns a filter on or off | M |
| `c7` | `OnSetCustomQTs` `808051b8` | own read ≤129; par | — | JPEG compression tables | M |
| `c8` | `OnSetEmulationParams` `80807c54` | own read ≤8192 | — | Emulation parameters | M |
| `cb` | `OnSetClock` `8080730c` | 12: six frequencies | — | Changes the clocks | H |
| `cc` | `OnGetClock` `80807384` | — | 14 | Reads the clocks | L |
| `cf` | `OnButtonConfig` `80805464` | 6; par | — | Configures the buttons | M |
| `d0` | `OnQueryStatus` `80805028` | — | 4 | Status and warnings; **reading clears** some warning bits | L |
| `d2` | `OnUsbConnect` `8080552c` | par | — | Connects or disconnects USB (cuts the channel) | M |
| `d3` | `OnSetUsbMode` `8080550c` | par = mode | — | Changes USB mode (cuts the channel) | M |
| `e0` | `OnPlaybackClipCmd` `8080315c` | 2; par | — | Video playback commands | M |
| `e1` | `OnSetCompressionRatio` `80805064` | par | — | JPEG compression | M |
| `e2` | `OnSetSequenceLength` `80805084` | 2; par | — | Number of shots in a sequence | M |
| `e3` | `OnGetSequenceLength` `808050a8` | — | 2 | Number of shots in a sequence | L |
| `e4` | `OnSetImageExif` `808050d4` | 10; then ≤1000 | — | Sets an EXIF field | M |
| `e5` | `OnGetImageExif` `808070ac` | 6: three fields | n | Reads an EXIF field | L |
| `e6` | `OnGetImageAttributes` `80805198` | — | 14 | Attributes of the current image | L |
| `e7` | `OnConfigMovie` `80805258` | 4; par | — | Configures video | M |
| `e8` | `OnGetImageExifReadCount` `80807164` | — | 4 | Length of the last `e5` read | L |
| `e9` | `OnGetImageDateTime` `80805210` | — | 20 | EXIF date | L |
| `ea` | `OnConfigDramCapture` `8080527c` | par | 4 | Configures capture to RAM and returns the result | M |
| `eb` | `OnConfigCapture` `80805230` | 2; par = item | — | Configures the shot | M |
| `ec` | `OnConfigNin1Mode` `8080566c` | 8; par | — | Several images in one | M |
| `ed` | `OnConfirmStore` `8080529c` | par | — | Confirms or refuses saving | M |
| `ee` | `OnGetCaptureStatus` `808052bc` | par | 4 | Capture status; tries to reserve memory | L |
| `ef` | `OnMonitorCmd` `80803104` | text ≤64 ending in zero | — | Runs a monitor command | H |
| `f0` | `OnSetPcVideoStreamCfg` `80807260` | par | — | Video stream for the computer | M |
| `f1` | `OnConfigMemAccess` `808054a0` | 8: address, length; par = type | — | Prepares `f2`/`f3`; transfers nothing by itself | L |
| `f2` | `OnSetMem` `80805f08` | length from `f1` | — | Writes to RAM or **to sectors**; type 11 = monitor | H |
| `f3` | `OnGetMem` `80806590` | — | length from `f1` | Reads RAM (type 1), sectors (2–8) or resources (10) | L |
| `f8` | `OnGetCoachVersion` `808052e4` | — | 10 | Version | L |
| `f9` | `OnUpgradeFlashFromCard` `80807b58` | par | — | **Updates the firmware** from the card | H |
| `fa` | `OnSetLong` `80803074` | 8: address, value | — | Writes one word to any address | H |
| `fb` | `OnHostPostMessage` `80803088` | 8: message, data | — | Like `0e`, with 32-bit numbers | H |
| `fd` | `OnEditImage` `80807280` | 8; par | — | Edits the current image | M |
| `fe` | `OnGetLongRead` `808030d8` | 4: address | — | Reads one word; take the value with `ff`. Wrong address = hang | L |
| `ff` | `OnGetLongWrite` `808030f0` | — | 4 | Value read with `fe` | L |

### Details of the useful ones

**`f8` version.** 10 bytes. Read on the camera: `b1 10 00 00 01 11 f1 a1 79 04`, i.e. processor `10b1`, platform `1101.a1f1.0479`.

**`d0` status.** Two 16-bit numbers. Codes in the low byte of the first:

| Code | Meaning |
|---|---|
| `01` / `02` | memory transfer done / failed |
| `0a` | sending |
| `0b` / `0c` | sending done / failed |
| `19` / `1a` | I2C done / failed |
| `1b` / `1c` | path valid / not valid |

Reading clears some bits of the second number (mask `0xaf00`).

**`fe` and `ff`.** `fe` takes an address and keeps the value; `ff` returns it. The address must be valid and a multiple of 4.

**`f1` and `f3`.** `f1` takes address and length, with the memory type in the parameter. Type 1 is RAM. With `0xC0`, `wLength` must equal the length given to `f1`.

**`b9`, `bc`, `bd`: 28 bytes.**

| Offset | Content |
|--:|---|
| 0 | result, 16 bits |
| 4 | name |
| 18 | attributes |
| 20 | size, 32 bits |
| 24 | DOS time |
| 26 | DOS date |

**`ee` capture status.** Two 16-bit numbers: whether it can shoot, and `CaptureGetCaps(0x2d)`.

**`ef` monitor.** The printed text does not come back to the computer: see [monitor commands](monitor.md).

## 4. Shooting and downloading

Tested; ready scripts are in [prove-usb/](prove-usb/README.md).

### Shooting

Message `0x5700` simulates the shutter button. Bits are active when 0 (`HandleButtonMessage` `8072432c`):

| Parameter | Meaning |
|--:|---|
| `0c` | released |
| `08` | half pressed |
| `00` | fully pressed |

Every request is `bmRequestType` = `40`, `wLength` = 2, data `00 57`:

1. Check that the camera is in preview and that `ee` says it can shoot.
2. `wValue` = `0E08`: half shutter. Wait about 1.5 s for focus.
3. `wValue` = `0E00`: shoot.
4. After about 0.3 s, `wValue` = `0E0C`: release.
5. Wait for saving. Ask `d0` at most twice a second.

Some functions read the **physical** button (`IsSh1ButtonPressed`, `IsSh2ButtonPressed`), so burst and quick review may behave differently. `1f` with parameter `50` also shoots, but skips focus and exposure.

### Downloading

1. `b3`: number of the current object, normally the new photo.
2. `b9` with parameter 0: check name and size.
3. `93` with parameter 0 and `wLength` = 0.
4. Read from bulk `0x81` **exactly** the size given by `b9`. The camera sends 4096-byte blocks and **does not mark the end**.
5. `d0`: `0b` = done, `0c` = error.

`02` stops the transfer. Bit 0 of the parameter: 0 = current object, 1 = the name set with `b1`.

Careful:

- With no memory mounted, some file commands halt the camera ("NO MEDIA WAS SELECTED").
- `98` waits forever for an image and can block the channel.
- `b8` can create folders. `95` deletes the file before receiving the new one.

## 5. Changing colors in RAM

### Photos and preview use different curves

`AeSetPhotoStylerGamma` `801bcff4` loads curve 8, 9 or 10 when a style is chosen. The shot then replaces it: `CaptureOnFileCreate` `807e7170` → `HceCaptureDramManipulation` `806ffc5c` → `AeDramManipulationCapture` `801cf700` → `AeSetGammaCapture` `801bcf64`.

| Style | Preview and video | **Photo** |
|---|--:|--:|
| 0, 2, 5, 6, 8, 9 | 8 | **0** |
| 1, 3, 4 | 9 | **3** |
| 7 | 10 | **4** |
| Beauty mode (state 6), levels 0/1/2 | — | **5 / 6 / 7** |

In one branch (shot field `+0x192` not 0) this step is skipped and curve 0 should remain; when that happens is unknown.

### Matrix and tint

Also reread at every photo: `AwbDramManipulationCapture` `801e7dc0` → `AwbISOColorReproduction` `801e4ecc` → `AwbSetColorConvert` `801e3748`, which reads `awbsColorConversion` and `awbCbCrOffset`.

`awbsColorConversion` `801fe97c` has 11 entries. Each matrix takes 18 bytes, nine 16-bit numbers.

| No. | Use | Address |
|--:|---|---|
| 0 | Photo, low sensitivity (`SV` < `68`) | `801feb08` |
| 1 | Black and white | `801febbc` |
| 2 | Negative | `801fea68` |
| 3 | Photo with flash | `801feacc` |
| 4 | Video | `801feae0` |
| 5 | Preview | `801feaf4` |
| 6 | Use not found | `801feab8` |
| 7 | Photo, `SV` `68`–`77` | `801feaa4` |
| 8 | Photo, `SV` `78`–`87` | `801fea90` |
| 9 | Photo, `SV` from `88` | `801fea7c` |
| 10 | Photo, "Fnac" light | `801fea54` |

All color ones hold the same values. For the same look in every condition change **0, 3, 7, 8, 9 and 10** for photos, **4** for video, **5** for preview. With styles 7 and 8 the matrix is applied only when the style is chosen.

`awbCbCrOffset` `801fea3c` has six 16-bit Cb, Cr pairs: (0, 0), (−23, 20), (10, −5), (−3, −3), (−9, 14), (12, 0). Effects use pairs 1 and 2; styles 3, 4 and 5 use the pair with their number; the others use 0.

### Steps

With the camera idle in preview:

1. Choose the style from the menu, for example Retro (4).
2. Read and save the original values (`fe`/`ff` or `f1`/`f3`).
3. Write the new ones with `fa`, one word at a time: `40`, `wValue` = `FA00`, `wLength` = 8, then address and value.
4. Read them back, then shoot. The new values apply **from the next photo**.

| For Retro | Where | Size |
|---|---|--:|
| Photo curve (3) | `801d7704` | 1024 bytes |
| Preview and video curve (9) | `801d8f04` | 1024 bytes |
| Tint (pair 4) | `801fea4c` | 4 bytes |
| Matrices | table above | 18 bytes each |

- Matrices are not all 4-byte aligned: read the word, change the right half, write it back.
- Curve 3 is shared by styles 1, 3 and 4. The memory layout is in the [wiki](../../wiki/stili-colore.md).

### Refreshing the preview

| Way | How | Notes |
|---|---|---|
| Menu | Choose another style and come back | Safest, but centers RGB, saturation and effects, and saves the choices |
| Re-enter shooting | Playback, then shooting: `AwbStart` `801e70cc` calls `AwbPhotoStyler` | Good, keeps saved choices |
| USB | `ef` with text `fc 0x801E3EC8 0x4` and a zero byte | Risky: runs in a different thread |

`c1` and `c2` load a filter directly, without changing the tables:

| Filter | Structure for `c1`, 32-bit numbers |
|---|---|
| Curve | `414`, `0a`, 2, mode, 0, then 256 words |
| Matrix | `2c`, `0f`, 6, mode, 0, then 9 coefficients and 2 offsets, 16-bit |

Then `c2` with parameter 1 and {filter, mode, 0}. Modes: `40` preview, `50` photo, `b0` video. **Useless for photos**, since the shot reloads curve and matrix. The same goes for command `47`.

After power off the tables are original again (tested).

## 6. PTP `0x9005` and `0x9006`

These are not hidden control commands. Both go through `PtpSendObjectInfoHandler` `807fce38` and `PtpSendObjectHandler` `807fd1f0`.

| Code | Difference |
|---|---|
| `0x100C` | Announces a file |
| `0x9005` | The same, but refuses an empty name (`0xA001`) or an existing file (`0xA002`) |
| `0x100D` | Receives the content |
| `0x9006` | **None** from `0x100D` |

The check is `PtpCheckValidEKSendFileObject` `80808128`; "EK" suggests Eastman Kodak (deduced). When it adds a missing leading slash it reserves one byte too few: a real bug, **do not try it**.

Vendor requests on endpoint 0 in USB mode 4 end in `HcePtpVendor` `80703a14`, which does nothing outside mode 7.

## 7. The read-only client

[`st500_usb.py`](st500_usb.py) sends only `f8`, `d0`, `fe`, `ff`, `f1` with type 1, and `f3`. Its command names are Italian:

```
python3 st500_usb.py --simula prova                        self-test, no camera
python3 st500_usb.py elenco                                list connected Samsung devices
python3 st500_usb.py versione                              f8
python3 st500_usb.py stato                                 d0
python3 st500_usb.py leggi 0x801fea3c                      fe + ff
python3 st500_usb.py copia awbCbCrOffset -o offset.bin     f1 + f3
```

It accepts only one `1fab:4343` device, checks `f8` first, reads only the first 16 MB of RAM at addresses multiple of 4, waits 20 ms per command, stops at the first error and never overwrites files.

## Open questions

1. When is `HceCaptureDramManipulation` skipped?
2. Does the memory protection (`hmpp`, `hmpv`, `hmpoff`) cover the color tables in some state? Writing them worked.
3. Which memories are `f1` types 6 and 8? Where does type `10` get its name from?
