# Camera logic

[Home](../README.md)

The Samsung program that sits on top of the platform: main loop `HceMain`, state (`GetSys…`/`SetSys…`), settings (`Config…`), card, flash, and the `Hce…` hooks the platform uses to call Samsung code.

**783 functions**, 80 KB of code.

## Functions studied by hand

| Function | What it does | Page |
|---|---|---|
| `HceCaptureDramManipulation` | Hook run at each shot on the data in memory: white balance, exposure, rendering | [funzioni-01](funzioni-01.md) |
| `MountMedia` | Mounts the card and checks for special files (see [Files on the card](../file-su-scheda.md)) | [funzioni-03](funzioni-03.md) |
| `SetPhotoStylePicker` | Saves the chosen style and resets RGB, saturation and effect to center | [funzioni-03](funzioni-03.md) |
| `HceMain` | Main loop: receives messages and dispatches them | [funzioni-01](funzioni-01.md) |

## Most called functions

`ConfigSet` (129), `GetHceStatus` (107), `HCE_WaitForMsg` (106), `GetTotalPicNum` (92), `GetCurrentModeStatus` (80), `SetHceStatus` (76), `HCE_SetDisplayMode` (69), `SetIsGoThroughIdle` (55), `PwmTimerLedDisable` (51), `SetSystemTimer` (47), `PwmTimerLedEnable` (35), `GetSysSelfTimer` (30)

## Largest functions

`InitPreBootProc2` (5,460 bytes), `HCE_WaitForMsg` (4,988 bytes), `HceMain` (4,032 bytes), `TimerHandler` (3,288 bytes), `SystemTimer` (2,868 bytes), `S_UpgradeFW` (2,432 bytes), `MountMedia` (1,532 bytes), `HCE_OnNewMode` (1,360 bytes), `HCE_OnBkgStoreComplete` (1,220 bytes), `CheckAdjData` (1,064 bytes), `ViewModeInit` (992 bytes), `HceCaptureYUVManipulation` (872 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| Coach/OpenFW/10p/Custom.c | certain | 1 | `80000c68`–`80000c68` | [funzioni-01](funzioni-01.md) |
| Camera hardware: LCD, FPGA, pins | deduced | 37 | `80003a0c`–`80004ec8` | [funzioni-01](funzioni-01.md) |
| Configuration, flash and I2C | deduced | 16 | `8005a57c`–`8005adb4` | [funzioni-01](funzioni-01.md) |
| Platform hooks (Hce) | deduced | 142 | `80084b20`–`80700c44` | [funzioni-01](funzioni-01.md) |
| Coach/OpenFW/10p/HceCallbacks.c | certain | 2 | `8070087c`–`80700894` | [funzioni-01](funzioni-01.md) |
| Interrupts and monitor | deduced | 15 | `80707f98`–`80708a48` | [funzioni-01](funzioni-01.md) |
| Coach/OpenFW/10p/HceMain.c | certain | 4 | `807080b4`–`80708288` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/Button/ButtonCaptureProcess.c | certain | 1 | `80726fe4`–`80726fe4` | [funzioni-01](funzioni-01.md) |
| System state (GetSys/SetSys) | deduced | 362 | `8072db8c`–`807305c4` | [funzioni-02](funzioni-02.md) |
| Hce/System/Columbus/Common/SystemCommon.c | certain | 1 | `807305d0`–`807305d0` | [funzioni-02](funzioni-02.md) |
| Settings and configuration | deduced | 160 | `8073070c`–`80736678` | [funzioni-03](funzioni-03.md) |
| Hce/System/Columbus/Mode/ModeInterface/M\_ShakeFree.c | certain | 1 | `8073dc5c`–`8073dc5c` | [funzioni-03](funzioni-03.md) |
| Hce/System/Columbus/Mode/ModeInterface/M\_VoiceREC.c | certain | 1 | `8073eb68`–`8073eb68` | [funzioni-03](funzioni-03.md) |
| Card, flash and timers | deduced | 32 | `807400cc`–`807424e8` | [funzioni-03](funzioni-03.md) |
| Hce/System/Columbus/Tsp/TspControl.c | certain | 8 | `80743320`–`807434b8` | [funzioni-03](funzioni-03.md) |
