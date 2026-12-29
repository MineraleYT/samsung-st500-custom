# Image rendering (IPC)

[Home](../README.md)

Samsung's `IPC_…` module: it picks noise reduction, sharpness, chroma suppression and distortion correction based on ISO and scene. It contains the **RAW** switch (`IPC_LoadDebugScript`).

**186 functions**, 42 KB of code.

## Functions studied by hand

| Function | What it does | Page |
|---|---|---|
| `IPC_LoadDebugScript` | Reads `i:\ipc_d`: `save raw mode` turns on RAW, `load raw mode` loads `i:\test.raw` | [funzioni-01](funzioni-01.md) |
| `IPC_GetInfoDebug` | Where the RAW mode check starts | [funzioni-01](funzioni-01.md) |
| `IPC_RawSave` | Writes `RAW_nnnn.srw` with 16-bit data | [funzioni-01](funzioni-01.md) |
| `IPC_Setting` | Rendering settings for each shot; RAW mode also goes through here | [funzioni-01](funzioni-01.md) |

## Most called functions

`AeSetSystemSceneMode` (26), `IPC_SetParamIndex` (19), `IPC_GetParamIndex` (18), `IPC_SetUpdateState` (16), `IPC_SetI43Header` (12), `IPC_GetI43IpMode` (12), `IPC_SetI43Param` (11), `IPC_GetISOIndex` (11), `IPC_GetLvIndex` (9), `IPC_GetCamInfo` (7), `IPC_GetInfoMode` (6), `IPC_GetInfoSv` (6)

## Largest functions

`IPC_GetStatisticData` (4,024 bytes), `IPC_GetRectOnLDC` (2,840 bytes), `IPC_VertLineComp` (1,516 bytes), `IPC_RawLoad` (1,044 bytes), `IsrCop` (1,032 bytes), `IPC_SetMazeNoiseParam` (840 bytes), `IPC_SaveDebugInfo` (764 bytes), `Adj_VertLine` (724 bytes), `IPC_GetInfoZoom` (676 bytes), `IPC_DetectRC` (672 bytes), `IPC_GetZLightIndex` (652 bytes), `IPC_GetPosition` (624 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| IPC: image rendering (part 1) | deduced | 63 | `800879a8`–`800937d8` | [funzioni-01](funzioni-01.md) |
| Scattered functions | deduced | 19 | `801ff754`–`801ffeec` | [funzioni-01](funzioni-01.md) |
| IPC: image rendering (part 2) | deduced | 104 | `801fff8c`–`80208138` | [funzioni-01](funzioni-01.md) |
