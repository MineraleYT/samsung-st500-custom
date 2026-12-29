# Optical stabilizer and zoom

[Home](../README.md)

Optical stabilizer (`OIS_…`), CCD timing generator and zoom steps.

**132 functions**, 29 KB of code.

## Most called functions

`OIS_Run_Cmd` (22), `OIS_Run_Status` (22), `SensorConfigView` (15), `OIS_SetOISStatus` (14), `ZoomClose` (13), `SensorConfigCapture` (12), `InitDZoomStep` (10), `OIS_ReturntoCenter_1` (10), `OIS_GetOISStatus` (9), `OIS_Stop_Centering` (7), `NAND_MarkBadBlock` (6), `CCD_PowerOff` (5)

## Largest functions

`InitDZoomStep` (8,004 bytes), `DZoomStep_12M_NormalSize` (3,832 bytes), `SetDisplayWindow` (684 bytes), `InitAVIDZoomStep` (668 bytes), `OIS_Download` (664 bytes), `OIS_Booting_PWMHandler` (536 bytes), `SensorConfigView` (480 bytes), `InitSensorWindow4VideoClip` (472 bytes), `ChangeSizeAtDriveMode` (468 bytes), `OIS_Centering` (464 bytes), `PreviewDZoomIn` (456 bytes), `CCD_InitializeGPIO` (448 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| CCD, timing generator and zoom | deduced | 58 | `80054ebc`–`8005a3f4` | [funzioni-01](funzioni-01.md) |
| Optical image stabilizer (OIS) | deduced | 68 | `8005af10`–`8005c760` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/OIS/OIS.c | certain | 1 | `8005c7d8`–`8005c7d8` | [funzioni-01](funzioni-01.md) |
| Between Hce/System/Columbus/OIS/OIS.c and Hce/System/Columbus/UserArea/UserAreaInterface.c | deduced | 5 | `8005ca70`–`8005cca4` | [funzioni-01](funzioni-01.md) |
