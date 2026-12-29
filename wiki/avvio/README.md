# Boot and power-on

[Home](../README.md)

The path from power-on to a ready system: CPU vectors, loader, fast boot, screen and sensor initialization, low-power code. `_start` jumps to `main`, which starts ThreadX; from there `tx_application_define` creates the `AppBootPrimary` thread.

**149 functions**, 27 KB of code.

## Functions studied by hand

| Function | What it does | Page |
|---|---|---|
| `S_CheckMode` | Picks the mode at power-on (see [Modes](../modi.md)) | [funzioni-01](funzioni-01.md) |

## Most called functions

`IsUsbConnected` (20), `BatteryConfigGet` (11), `GetSF_Values` (9), `S_GetFastBootEvent` (9), `AppSetBootEvent` (9), `HceGetResidentMemoryType` (8), `HceIsCamonG` (8), `HceGetResourceTable` (7), `HceDlcdSetPins` (7), `S_SetFastBootEvent` (7), `AppGetBootEvent` (7), `_libc_private_storage` (6)

## Largest functions

`HceDlcdInit` (3,844 bytes), `InitPreBootProc1` (1,304 bytes), `AppBootSectionInit` (1,008 bytes), `HceGetResourceTable` (808 bytes), `AppPreInit` (712 bytes), `AppFbLoader` (680 bytes), `AppElfLoadFile` (564 bytes), `HceScratchpadModeHandler` (564 bytes), `AppAfbLoader` (544 bytes), `BootTlMediaRead` (540 bytes), `AppPrintVersion` (492 bytes), `AppLoadPartition` (480 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| Vectors and entry point | deduced | 3 | `80000600`–`8000076c` | [funzioni-01](funzioni-01.md) |
| Board and LCD setup at power-on | deduced | 41 | `80000bb4`–`80002c78` | [funzioni-01](funzioni-01.md) |
| Fast boot and battery | deduced | 16 | `80002d28`–`8000395c` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/Boot/fastbootP1.c | certain | 1 | `80003430`–`80003430` | [funzioni-01](funzioni-01.md) |
| Zcam/Zboot/Boot.c | certain | 48 | `800476e4`–`80049488` | [funzioni-01](funzioni-01.md) |
| Zcam/Zboot/Init.c | certain | 1 | `800494bc`–`800494bc` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zboot/Init.c and Zcam/Zboot/Loader/BootTl.c | deduced | 9 | `80049784`–`80049df4` | [funzioni-01](funzioni-01.md) |
| Zcam/Zboot/Loader/BootTl.c | certain | 2 | `80049f4c`–`8004a010` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zboot/Loader/BootTl.c and Zcam/Zboot/Main.c | deduced | 2 | `8004a070`–`8004a28c` | [funzioni-01](funzioni-01.md) |
| Zcam/Zboot/Main.c | certain | 1 | `8004a29c`–`8004a29c` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zboot/Main.c and Zcam/Zprimary/Commands/AppGeneralPrimary.c | deduced | 2 | `8004a47c`–`8004ac28` | [funzioni-01](funzioni-01.md) |
| Scratchpad code (low power) | deduced | 23 | `bfc08000`–`bfc09254` | [funzioni-01](funzioni-01.md) |
