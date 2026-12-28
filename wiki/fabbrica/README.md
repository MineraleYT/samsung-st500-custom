# Fabbrica, taratura e registro

[Inizio](../README.md)

Prove di produzione, regolazioni, registro eventi e programmazione dell'FPGA. **Sono funzioni da non attivare:** possono cambiare la taratura.

**409 funzioni**, 143 KB di codice.

## Funzioni più richiamate

`TM_DrawMessage` (65), `TM_DrawMessagePos` (64), `StringCmp_ParamValue` (64), `dp_display_text` (43), `dp_goto_state` (41), `dp_shift_in` (39), `dp_wait_cycles` (33), `TM_AdjFailure` (27), `Cmd_Delay_4_UserOSDCheck` (24), `dp_delay` (24), `dp_shift_in_out` (23), `dp_get_bytes` (21)

## Funzioni più grandi

`LogFile_CheckScript` (7.588 byte), `Adj_OIS` (3.348 byte), `PM_OIS_Centering` (3.172 byte), `TautologyThread` (2.652 byte), `Adj_AccelSelfTest` (2.056 byte), `dp_check_device_ID` (2.004 byte), `dp_check_security_settings` (1.916 byte), `PM_Load` (1.892 byte), `Tautology_ReceiveMsg_ForRecording` (1.720 byte), `TM_FileWritingforDefectPixel` (1.632 byte), `PM_CheckMCPError` (1.512 byte), `Sub_Wait_Touch` (1.472 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Registro eventi su NAND (LogFile) | dedotto | 47 | `8005dcb0`–`80060238` | [funzioni-01](funzioni-01.md) |
| Hce/3A/AE/AeInterface/AeProductionMode.c | file certo | 3 | `801c6df4`–`801c6ed4` | [funzioni-01](funzioni-01.md) |
| Regolazioni di produzione | dedotto | 52 | `80353524`–`80358224` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/Production/PM\_Command.c | file certo | 25 | `803583a0`–`8035add0` | [funzioni-01](funzioni-01.md) |
| Tra Hce/System/Columbus/Production/PM\_Command.c e Hce/System/Columbus/Production/PM\_System.c | dedotto | 62 | `8035b1ac`–`8035ef04` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/Production/PM\_System.c | file certo | 16 | `8035ef74`–`803609c0` | [funzioni-01](funzioni-01.md) |
| Tra Hce/System/Columbus/Production/PM\_System.c e Hce/System/Columbus/Production/PM\_OIS.c | dedotto | 11 | `80360bdc`–`803610a4` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/Production/PM\_OIS.c | file certo | 21 | `80361274`–`803632e4` | [funzioni-01](funzioni-01.md) |
| Tra Hce/System/Columbus/Production/PM\_OIS.c e Hce/System/Columbus/Production/PM\_AccelerMeter.c | dedotto | 4 | `80363f48`–`80364d70` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/Production/PM\_AccelerMeter.c | file certo | 8 | `80365058`–`80366bd8` | [funzioni-01](funzioni-01.md) |
| Tra Hce/System/Columbus/Production/PM\_AccelerMeter.c e Hce/System/Columbus/Production/TestCommon.c | dedotto | 12 | `80366f80`–`803678a8` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/Production/TestCommon.c | file certo | 1 | `80367e3c`–`80367e3c` | [funzioni-01](funzioni-01.md) |
| Tra Hce/System/Columbus/Production/TestCommon.c e Hce/System/Columbus/Common/Upgrade.c | dedotto | 13 | `8036849c`–`803687a8` | [funzioni-01](funzioni-01.md) |
| Test automatici (TestForte, Tautology) | dedotto | 24 | `8071f450`–`8072118c` | [funzioni-01](funzioni-01.md) |
| Programmazione FPGA (JTAG) | dedotto | 105 | `8074a244`–`80752368` | [funzioni-02](funzioni-02.md) |
| Hce/System/Columbus/Jtag\_Downloader/dpuser.c | file certo | 1 | `80751c5c`–`80751c5c` | [funzioni-02](funzioni-02.md) |
| Funzioni sparse | dedotto | 4 | `80753030`–`80754f54` | [funzioni-02](funzioni-02.md) |
