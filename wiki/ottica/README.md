# Stabilizzatore ottico e zoom

[Inizio](../README.md)

Stabilizzatore ottico (`OIS_…`), generatore di tempi del CCD e passi dello zoom.

**132 funzioni**, 29 KB di codice.

## Funzioni più richiamate

`OIS_Run_Cmd` (22), `OIS_Run_Status` (22), `SensorConfigView` (15), `OIS_SetOISStatus` (14), `ZoomClose` (13), `SensorConfigCapture` (12), `InitDZoomStep` (10), `OIS_ReturntoCenter_1` (10), `OIS_GetOISStatus` (9), `OIS_Stop_Centering` (7), `NAND_MarkBadBlock` (6), `CCD_PowerOff` (5)

## Funzioni più grandi

`InitDZoomStep` (8.004 byte), `DZoomStep_12M_NormalSize` (3.832 byte), `SetDisplayWindow` (684 byte), `InitAVIDZoomStep` (668 byte), `OIS_Download` (664 byte), `OIS_Booting_PWMHandler` (536 byte), `SensorConfigView` (480 byte), `InitSensorWindow4VideoClip` (472 byte), `ChangeSizeAtDriveMode` (468 byte), `OIS_Centering` (464 byte), `PreviewDZoomIn` (456 byte), `CCD_InitializeGPIO` (448 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| CCD, generatore di tempi e zoom | dedotto | 58 | `80054ebc`–`8005a3f4` | [funzioni-01](funzioni-01.md) |
| Stabilizzatore ottico (OIS) | dedotto | 68 | `8005af10`–`8005c760` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/OIS/OIS.c | file certo | 1 | `8005c7d8`–`8005c7d8` | [funzioni-01](funzioni-01.md) |
| Tra Hce/System/Columbus/OIS/OIS.c e Hce/System/Columbus/UserArea/UserAreaInterface.c | dedotto | 5 | `8005ca70`–`8005cca4` | [funzioni-01](funzioni-01.md) |
