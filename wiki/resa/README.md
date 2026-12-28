# Resa immagine (IPC)

[Inizio](../README.md)

Il modulo `IPC_…` di Samsung: sceglie riduzione del rumore, nitidezza, soppressione cromatica e correzione della distorsione in base a ISO e scena. Contiene l'interruttore **RAW** (`IPC_LoadDebugScript`).

**186 funzioni**, 42 KB di codice.

## Funzioni studiate a mano

| Funzione | Cosa fa | Pagina |
|---|---|---|
| `IPC_LoadDebugScript` | Legge `i:\ipc_d`: `save raw mode` attiva il RAW, `load raw mode` carica `i:\test.raw` | [funzioni-01](funzioni-01.md) |
| `IPC_GetInfoDebug` | Punto da cui parte il controllo della modalità RAW | [funzioni-01](funzioni-01.md) |
| `IPC_RawSave` | Scrive `RAW_nnnn.srw` con dati a 16 bit | [funzioni-01](funzioni-01.md) |
| `IPC_Setting` | Impostazioni di resa a ogni scatto; passa anche dalla modalità RAW | [funzioni-01](funzioni-01.md) |

## Funzioni più richiamate

`AeSetSystemSceneMode` (26), `IPC_SetParamIndex` (19), `IPC_GetParamIndex` (18), `IPC_SetUpdateState` (16), `IPC_SetI43Header` (12), `IPC_GetI43IpMode` (12), `IPC_SetI43Param` (11), `IPC_GetISOIndex` (11), `IPC_GetLvIndex` (9), `IPC_GetCamInfo` (7), `IPC_GetInfoMode` (6), `IPC_GetInfoSv` (6)

## Funzioni più grandi

`IPC_GetStatisticData` (4.024 byte), `IPC_GetRectOnLDC` (2.840 byte), `IPC_VertLineComp` (1.516 byte), `IPC_RawLoad` (1.044 byte), `IsrCop` (1.032 byte), `IPC_SetMazeNoiseParam` (840 byte), `IPC_SaveDebugInfo` (764 byte), `Adj_VertLine` (724 byte), `IPC_GetInfoZoom` (676 byte), `IPC_DetectRC` (672 byte), `IPC_GetZLightIndex` (652 byte), `IPC_GetPosition` (624 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| IPC: resa immagine (parte 1) | dedotto | 63 | `800879a8`–`800937d8` | [funzioni-01](funzioni-01.md) |
| Funzioni sparse | dedotto | 19 | `801ff754`–`801ffeec` | [funzioni-01](funzioni-01.md) |
| IPC: resa immagine (parte 2) | dedotto | 104 | `801fff8c`–`80208138` | [funzioni-01](funzioni-01.md) |
