# Debug monitor

[Home](../README.md)

An internal command line for developers. The full command list is in [Monitor commands](../comandi-monitor.md).

**369 functions**, 95 KB of code.

## Functions studied by hand

| Function | What it does | Page |
|---|---|---|
| `MonitorFuncCall` | Calls a function at a chosen address | [funzioni-01](funzioni-01.md) |

## Most called functions

`PowerInitCfg` (21), `MonitorDlcd` (14), `MonitorSetMode` (11), `MonitorFlashRead` (10), `MonitorImageSize` (8), `MonitorParse` (7), `MemoryDump` (7), `MonitorPowerKillall` (6), `FileOp` (6), `PowerEnterSpMode` (4), `MonitorFlashFlush2` (4), `MoveFocusMotor` (4)

## Largest functions

`MonitorCacheTest` (2,756 bytes), `MonitorGStabilizerCapture` (1,916 bytes), `MonitorTranscoderCapture` (1,880 bytes), `MonitorTimeCheck` (1,676 bytes), `MonitorFuncCall` (1,668 bytes), `MonitorC2CCalibrate` (1,616 bytes), `MonitorSonyPhase` (1,584 bytes), `SonyTgNormalDllPhase` (1,276 bytes), `MonitorAudioTranscoderCapture` (1,268 bytes), `MonitorExtraFlush` (1,228 bytes), `MonitorFlashFlush2` (1,164 bytes), `MonitorPowerConfig_TestSequence` (1,148 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| Monitor commands | deduced | 16 | `802edad8`–`802ee1f0` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/GStabilizer.c | certain | 1 | `802ee2a8`–`802ee2a8` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zmisc/Monitor/GStabilizer.c and Zcam/Zmisc/Monitor/Custom.c | deduced | 18 | `802eea24`–`802ef240` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/Custom.c | certain | 1 | `802ef264`–`802ef264` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zmisc/Monitor/Custom.c and Zcam/Zmisc/Monitor/Power.c | deduced | 1 | `802ef378`–`802ef378` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/Power.c | certain | 35 | `802ef440`–`802f0d84` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zmisc/Monitor/Power.c and Zcam/Zmisc/Monitor/Fs.c | deduced | 14 | `802f1200`–`802f1d20` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/Fs.c | certain | 50 | `802f1d3c`–`802f4f54` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zmisc/Monitor/Fs.c and Zcam/Zmisc/Monitor/Player.c | deduced | 1 | `802f5224`–`802f5224` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/Player.c | certain | 1 | `802f5320`–`802f5320` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zmisc/Monitor/Player.c and Zcam/Zmisc/Monitor/Sensor.c | deduced | 21 | `802f55a8`–`802f6a84` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/Sensor.c | certain | 1 | `802f6b60`–`802f6b60` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zmisc/Monitor/Sensor.c and Zcam/Zmisc/Monitor/SymbolUtils.c | deduced | 34 | `802f6e80`–`802f9668` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/SymbolUtils.c | certain | 1 | `802f9ae4`–`802f9ae4` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zmisc/Monitor/SymbolUtils.c and Zcam/Zmisc/Monitor/Basic.c | deduced | 36 | `802f9f48`–`802fc14c` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/Basic.c | certain | 55 | `802fc15c`–`802ff79c` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zmisc/Monitor/Basic.c and Zcam/Zmisc/Monitor/Memory.c | deduced | 26 | `802ff978`–`80300fa0` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/Memory.c | certain | 4 | `80301034`–`80301308` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zmisc/Monitor/Memory.c and Zcam/Zmisc/Monitor/Sdio.c | deduced | 13 | `80301468`–`8030214c` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/Sdio.c | certain | 8 | `803024e4`–`80302d70` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zmisc/Monitor/Sdio.c and Zcam/Zmisc/Monitor/Transcoder.c | deduced | 4 | `80302f58`–`80303210` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/Transcoder.c | certain | 18 | `803032c8`–`803041e0` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zmisc/Monitor/Transcoder.c and Zcam/Zmisc/Monitor/MonitorCache.c | deduced | 5 | `803046d4`–`803048e8` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/MonitorCache.c | certain | 1 | `80304970`–`80304970` | [funzioni-01](funzioni-01.md) |
| Between Zcam/Zmisc/Monitor/MonitorCache.c and Zcam/Zmovie/Services/ApsAv.c | deduced | 4 | `80305434`–`803055bc` | [funzioni-01](funzioni-01.md) |
