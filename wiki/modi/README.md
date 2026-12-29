# Shooting modes

[Home](../README.md)

Each mode usually has an `HCE_<mode>Init/Constructor/Destructor` group and handlers for buttons and timers. Smart Auto, self-timer, touch shutter and voice recording are also here.

**368 functions**, 51 KB of code.

## Functions studied by hand

| Function | What it does | Page |
|---|---|---|
| `HCE_PowerOff` | Powers off; with wide zoom and half-shutter held, it **erases settings and internal memory** | [funzioni-01](funzioni-01.md) |
| `HCE_ChangeHCEMode` | Changes the camera mode | [funzioni-01](funzioni-01.md) |

## Most called functions

`HCE_SetVirtualHCEMode` (93), `HCE_WaitForCoachMode` (53), `HCE_PowerOff` (35), `LoadSystemSet` (24), `CaptureConstructor` (23), `CaptureDestructor` (22), `PowerOffCoach` (17), `SetAdvancedShotToShot` (12), `rearrange_ListInfo2OSD` (10), `SetDisplayOn` (10), `GetAngleShotStatus` (10), `AFSoundnMark` (9)

## Largest functions

`LoadSystemSet` (5,792 bytes), `CaptureImageSingle` (3,036 bytes), `HCE_ChangeHCEMode4Bootup` (2,872 bytes), `HCE_PowerOff` (1,664 bytes), `Capture_Shutter2` (1,604 bytes), `CaptureConstructor` (1,352 bytes), `HCE_ChangeHCEMode` (1,268 bytes), `AviCaptureConstructor` (1,144 bytes), `AFSoundnMark` (1,036 bytes), `CaptureImage_MotionTimer` (1,016 bytes), `HCE_SetupDestructor` (976 bytes), `CaptureDestructor` (884 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| Self-timer, collage, faces and touch shutter | deduced | 109 | `80728410`–`8072da94` | [funzioni-01](funzioni-01.md) |
| Shooting modes | deduced | 259 | `807379f4`–`8073f260` | [funzioni-01](funzioni-01.md) |
