# Monitor di debug

[Inizio](../README.md)

Una riga di comando interna per sviluppatori. L'elenco completo dei comandi è in [Comandi monitor](../comandi-monitor.md).

**369 funzioni**, 95 KB di codice.

## Funzioni studiate a mano

| Funzione | Cosa fa | Pagina |
|---|---|---|
| `MonitorFuncCall` | Chiama una funzione a un indirizzo scelto | [funzioni-01](funzioni-01.md) |

## Funzioni più richiamate

`PowerInitCfg` (21), `MonitorDlcd` (14), `MonitorSetMode` (11), `MonitorFlashRead` (10), `MonitorImageSize` (8), `MonitorParse` (7), `MemoryDump` (7), `MonitorPowerKillall` (6), `FileOp` (6), `PowerEnterSpMode` (4), `MonitorFlashFlush2` (4), `MoveFocusMotor` (4)

## Funzioni più grandi

`MonitorCacheTest` (2.756 byte), `MonitorGStabilizerCapture` (1.916 byte), `MonitorTranscoderCapture` (1.880 byte), `MonitorTimeCheck` (1.676 byte), `MonitorFuncCall` (1.668 byte), `MonitorC2CCalibrate` (1.616 byte), `MonitorSonyPhase` (1.584 byte), `SonyTgNormalDllPhase` (1.276 byte), `MonitorAudioTranscoderCapture` (1.268 byte), `MonitorExtraFlush` (1.228 byte), `MonitorFlashFlush2` (1.164 byte), `MonitorPowerConfig_TestSequence` (1.148 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Comandi monitor | dedotto | 16 | `802edad8`–`802ee1f0` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/GStabilizer.c | file certo | 1 | `802ee2a8`–`802ee2a8` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zmisc/Monitor/GStabilizer.c e Zcam/Zmisc/Monitor/Custom.c | dedotto | 18 | `802eea24`–`802ef240` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/Custom.c | file certo | 1 | `802ef264`–`802ef264` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zmisc/Monitor/Custom.c e Zcam/Zmisc/Monitor/Power.c | dedotto | 1 | `802ef378`–`802ef378` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/Power.c | file certo | 35 | `802ef440`–`802f0d84` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zmisc/Monitor/Power.c e Zcam/Zmisc/Monitor/Fs.c | dedotto | 14 | `802f1200`–`802f1d20` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/Fs.c | file certo | 50 | `802f1d3c`–`802f4f54` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zmisc/Monitor/Fs.c e Zcam/Zmisc/Monitor/Player.c | dedotto | 1 | `802f5224`–`802f5224` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/Player.c | file certo | 1 | `802f5320`–`802f5320` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zmisc/Monitor/Player.c e Zcam/Zmisc/Monitor/Sensor.c | dedotto | 21 | `802f55a8`–`802f6a84` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/Sensor.c | file certo | 1 | `802f6b60`–`802f6b60` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zmisc/Monitor/Sensor.c e Zcam/Zmisc/Monitor/SymbolUtils.c | dedotto | 34 | `802f6e80`–`802f9668` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/SymbolUtils.c | file certo | 1 | `802f9ae4`–`802f9ae4` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zmisc/Monitor/SymbolUtils.c e Zcam/Zmisc/Monitor/Basic.c | dedotto | 36 | `802f9f48`–`802fc14c` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/Basic.c | file certo | 55 | `802fc15c`–`802ff79c` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zmisc/Monitor/Basic.c e Zcam/Zmisc/Monitor/Memory.c | dedotto | 26 | `802ff978`–`80300fa0` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/Memory.c | file certo | 4 | `80301034`–`80301308` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zmisc/Monitor/Memory.c e Zcam/Zmisc/Monitor/Sdio.c | dedotto | 13 | `80301468`–`8030214c` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/Sdio.c | file certo | 8 | `803024e4`–`80302d70` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zmisc/Monitor/Sdio.c e Zcam/Zmisc/Monitor/Transcoder.c | dedotto | 4 | `80302f58`–`80303210` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/Transcoder.c | file certo | 18 | `803032c8`–`803041e0` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zmisc/Monitor/Transcoder.c e Zcam/Zmisc/Monitor/MonitorCache.c | dedotto | 5 | `803046d4`–`803048e8` | [funzioni-01](funzioni-01.md) |
| Zcam/Zmisc/Monitor/MonitorCache.c | file certo | 1 | `80304970`–`80304970` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zmisc/Monitor/MonitorCache.c e Zcam/Zmovie/Services/ApsAv.c | dedotto | 4 | `80305434`–`803055bc` | [funzioni-01](funzioni-01.md) |
