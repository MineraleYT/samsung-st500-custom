# Autofocus

[Inizio](../README.md)

Motori dell'obiettivo, scansione del contrasto (`Af_Saf…`), fuoco continuo (`Af_Caf…`) e procedure di taratura (`Adj_Af…`, `Adj_Tilt…`). **Le funzioni `Adj_` sono di fabbrica.**

**473 funzioni**, 117 KB di codice.

## Funzioni più richiamate

`Af_Control_Main` (34), `FcsDrv_Get_CurPos` (25), `AF_GetZoomLevel` (25), `Af_Get_OutInfo` (24), `AF_GetZoomStatus` (18), `Af_Set_OutInfo` (15), `PWM_ZoomDrive` (12), `Af_Caf_Get_CurPos` (12), `FcsDrv_Move` (10), `Af_Fcs_Get_ChgDir` (10), `Af_CheckSmartAutoMode` (9), `Zoom_Get_ZPIA` (9)

## Funzioni più grandi

`Af_Get_AreaInfo` (4.080 byte), `AfMakerNoteDebugSerialize` (3.996 byte), `Af_Dbg_DataPrtTXT` (2.820 byte), `Af_Calc_Adj_InfPos` (2.404 byte), `Af_Calc_FcsPos2Dis` (2.176 byte), `Af_Set_Para` (2.004 byte), `Af_Dbg_Save_MakerNoteInfo` (1.740 byte), `CHK_Zoom_Error` (1.680 byte), `Af_Calc_Dis2FcsPos` (1.668 byte), `AfCmd_GetAfInfo` (1.652 byte), `Af_Dbg_DataPrtOSD` (1.444 byte), `Af_Saf_MainSequence` (1.440 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Autofocus e motori | dedotto | 218 | `80062a38`–`8006c630` | [funzioni-01](funzioni-01.md) |
| Autofocus: scansione e taratura | dedotto | 94 | `80708b34`–`80711fb0` | [funzioni-01](funzioni-01.md) |
| Hce/3A/AF/Driver/Adjust/Af\_Adjust.c | file certo | 1 | `8070b4f4`–`8070b4f4` | [funzioni-01](funzioni-01.md) |
| Funzioni sparse | dedotto | 1 | `807284e8`–`807284e8` | [funzioni-01](funzioni-01.md) |
| Algoritmi autofocus (contrasto e AF continuo) | dedotto | 159 | `80811504`–`8081ba14` | [funzioni-02](funzioni-02.md) |
