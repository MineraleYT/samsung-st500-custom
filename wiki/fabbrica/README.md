# Factory, calibration and logging

[Home](../README.md)

Production tests, adjustments, event log and FPGA programming. **Do not activate these functions:** they can change the calibration.

**409 functions**, 143 KB of code.

## Most called functions

`TM_DrawMessage` (65), `TM_DrawMessagePos` (64), `StringCmp_ParamValue` (64), `dp_display_text` (43), `dp_goto_state` (41), `dp_shift_in` (39), `dp_wait_cycles` (33), `TM_AdjFailure` (27), `Cmd_Delay_4_UserOSDCheck` (24), `dp_delay` (24), `dp_shift_in_out` (23), `dp_get_bytes` (21)

## Largest functions

`LogFile_CheckScript` (7,588 bytes), `Adj_OIS` (3,348 bytes), `PM_OIS_Centering` (3,172 bytes), `TautologyThread` (2,652 bytes), `Adj_AccelSelfTest` (2,056 bytes), `dp_check_device_ID` (2,004 bytes), `dp_check_security_settings` (1,916 bytes), `PM_Load` (1,892 bytes), `Tautology_ReceiveMsg_ForRecording` (1,720 bytes), `TM_FileWritingforDefectPixel` (1,632 bytes), `PM_CheckMCPError` (1,512 bytes), `Sub_Wait_Touch` (1,472 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| Event log on NAND (LogFile) | deduced | 47 | `8005dcb0`–`80060238` | [funzioni-01](funzioni-01.md) |
| Hce/3A/AE/AeInterface/AeProductionMode.c | certain | 3 | `801c6df4`–`801c6ed4` | [funzioni-01](funzioni-01.md) |
| Production adjustments | deduced | 52 | `80353524`–`80358224` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/Production/PM\_Command.c | certain | 25 | `803583a0`–`8035add0` | [funzioni-01](funzioni-01.md) |
| Between Hce/System/Columbus/Production/PM\_Command.c and Hce/System/Columbus/Production/PM\_System.c | deduced | 62 | `8035b1ac`–`8035ef04` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/Production/PM\_System.c | certain | 16 | `8035ef74`–`803609c0` | [funzioni-01](funzioni-01.md) |
| Between Hce/System/Columbus/Production/PM\_System.c and Hce/System/Columbus/Production/PM\_OIS.c | deduced | 11 | `80360bdc`–`803610a4` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/Production/PM\_OIS.c | certain | 21 | `80361274`–`803632e4` | [funzioni-01](funzioni-01.md) |
| Between Hce/System/Columbus/Production/PM\_OIS.c and Hce/System/Columbus/Production/PM\_AccelerMeter.c | deduced | 4 | `80363f48`–`80364d70` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/Production/PM\_AccelerMeter.c | certain | 8 | `80365058`–`80366bd8` | [funzioni-01](funzioni-01.md) |
| Between Hce/System/Columbus/Production/PM\_AccelerMeter.c and Hce/System/Columbus/Production/TestCommon.c | deduced | 12 | `80366f80`–`803678a8` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/Production/TestCommon.c | certain | 1 | `80367e3c`–`80367e3c` | [funzioni-01](funzioni-01.md) |
| Between Hce/System/Columbus/Production/TestCommon.c and Hce/System/Columbus/Common/Upgrade.c | deduced | 13 | `8036849c`–`803687a8` | [funzioni-01](funzioni-01.md) |
| Automated tests (TestForte, Tautology) | deduced | 24 | `8071f450`–`8072118c` | [funzioni-01](funzioni-01.md) |
| FPGA programming (JTAG) | deduced | 105 | `8074a244`–`80752368` | [funzioni-02](funzioni-02.md) |
| Hce/System/Columbus/Jtag\_Downloader/dpuser.c | certain | 1 | `80751c5c`–`80751c5c` | [funzioni-02](funzioni-02.md) |
| Scattered functions | deduced | 4 | `80753030`–`80754f54` | [funzioni-02](funzioni-02.md) |
