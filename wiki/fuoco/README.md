# Autofocus

[Home](../README.md)

Lens motors, contrast scan (`Af_Saf…`), continuous focus (`Af_Caf…`) and calibration procedures (`Adj_Af…`, `Adj_Tilt…`). **The `Adj_` functions are for factory use.**

**473 functions**, 117 KB of code.

## Most called functions

`Af_Control_Main` (34), `FcsDrv_Get_CurPos` (25), `AF_GetZoomLevel` (25), `Af_Get_OutInfo` (24), `AF_GetZoomStatus` (18), `Af_Set_OutInfo` (15), `PWM_ZoomDrive` (12), `Af_Caf_Get_CurPos` (12), `FcsDrv_Move` (10), `Af_Fcs_Get_ChgDir` (10), `Af_CheckSmartAutoMode` (9), `Zoom_Get_ZPIA` (9)

## Largest functions

`Af_Get_AreaInfo` (4,080 bytes), `AfMakerNoteDebugSerialize` (3,996 bytes), `Af_Dbg_DataPrtTXT` (2,820 bytes), `Af_Calc_Adj_InfPos` (2,404 bytes), `Af_Calc_FcsPos2Dis` (2,176 bytes), `Af_Set_Para` (2,004 bytes), `Af_Dbg_Save_MakerNoteInfo` (1,740 bytes), `CHK_Zoom_Error` (1,680 bytes), `Af_Calc_Dis2FcsPos` (1,668 bytes), `AfCmd_GetAfInfo` (1,652 bytes), `Af_Dbg_DataPrtOSD` (1,444 bytes), `Af_Saf_MainSequence` (1,440 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| Autofocus and motors | deduced | 218 | `80062a38`–`8006c630` | [funzioni-01](funzioni-01.md) |
| Autofocus: scanning and calibration | deduced | 94 | `80708b34`–`80711fb0` | [funzioni-01](funzioni-01.md) |
| Hce/3A/AF/Driver/Adjust/Af\_Adjust.c | certain | 1 | `8070b4f4`–`8070b4f4` | [funzioni-01](funzioni-01.md) |
| Scattered functions | deduced | 1 | `807284e8`–`807284e8` | [funzioni-01](funzioni-01.md) |
| Autofocus algorithms (contrast and continuous AF) | deduced | 159 | `80811504`–`8081ba14` | [funzioni-02](funzioni-02.md) |
