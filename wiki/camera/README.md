# Logica della fotocamera

[Inizio](../README.md)

Il programma Samsung che sta sopra la piattaforma: ciclo principale `HceMain`, stato (`GetSys…`/`SetSys…`), impostazioni (`Config…`), scheda, flash, e i ganci `Hce…` con cui la piattaforma chiama il codice Samsung.

**783 funzioni**, 80 KB di codice.

## Funzioni studiate a mano

| Funzione | Cosa fa | Pagina |
|---|---|---|
| `HceCaptureDramManipulation` | Gancio eseguito a ogni scatto sui dati in memoria: bianco, esposizione, resa | [funzioni-01](funzioni-01.md) |
| `MountMedia` | Monta la scheda e controlla i file speciali (vedi [File sulla scheda](../file-su-scheda.md)) | [funzioni-03](funzioni-03.md) |
| `SetPhotoStylePicker` | Salva lo stile scelto e riporta al centro RGB, saturazione ed effetto | [funzioni-03](funzioni-03.md) |
| `HceMain` | Ciclo principale: riceve i messaggi e li smista | [funzioni-01](funzioni-01.md) |

## Funzioni più richiamate

`ConfigSet` (129), `GetHceStatus` (107), `HCE_WaitForMsg` (106), `GetTotalPicNum` (92), `GetCurrentModeStatus` (80), `SetHceStatus` (76), `HCE_SetDisplayMode` (69), `SetIsGoThroughIdle` (55), `PwmTimerLedDisable` (51), `SetSystemTimer` (47), `PwmTimerLedEnable` (35), `GetSysSelfTimer` (30)

## Funzioni più grandi

`InitPreBootProc2` (5.460 byte), `HCE_WaitForMsg` (4.988 byte), `HceMain` (4.032 byte), `TimerHandler` (3.288 byte), `SystemTimer` (2.868 byte), `S_UpgradeFW` (2.432 byte), `MountMedia` (1.532 byte), `HCE_OnNewMode` (1.360 byte), `HCE_OnBkgStoreComplete` (1.220 byte), `CheckAdjData` (1.064 byte), `ViewModeInit` (992 byte), `HceCaptureYUVManipulation` (872 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Coach/OpenFW/10p/Custom.c | file certo | 1 | `80000c68`–`80000c68` | [funzioni-01](funzioni-01.md) |
| Hardware camera: LCD, FPGA, pin | dedotto | 37 | `80003a0c`–`80004ec8` | [funzioni-01](funzioni-01.md) |
| Configurazione, flash e I2C | dedotto | 16 | `8005a57c`–`8005adb4` | [funzioni-01](funzioni-01.md) |
| Ganci della piattaforma (Hce) | dedotto | 142 | `80084b20`–`80700c44` | [funzioni-01](funzioni-01.md) |
| Coach/OpenFW/10p/HceCallbacks.c | file certo | 2 | `8070087c`–`80700894` | [funzioni-01](funzioni-01.md) |
| Interruzioni e monitor | dedotto | 15 | `80707f98`–`80708a48` | [funzioni-01](funzioni-01.md) |
| Coach/OpenFW/10p/HceMain.c | file certo | 4 | `807080b4`–`80708288` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/Button/ButtonCaptureProcess.c | file certo | 1 | `80726fe4`–`80726fe4` | [funzioni-01](funzioni-01.md) |
| Stato del sistema (GetSys/SetSys) | dedotto | 362 | `8072db8c`–`807305c4` | [funzioni-02](funzioni-02.md) |
| Hce/System/Columbus/Common/SystemCommon.c | file certo | 1 | `807305d0`–`807305d0` | [funzioni-02](funzioni-02.md) |
| Impostazioni e configurazione | dedotto | 160 | `8073070c`–`80736678` | [funzioni-03](funzioni-03.md) |
| Hce/System/Columbus/Mode/ModeInterface/M\_ShakeFree.c | file certo | 1 | `8073dc5c`–`8073dc5c` | [funzioni-03](funzioni-03.md) |
| Hce/System/Columbus/Mode/ModeInterface/M\_VoiceREC.c | file certo | 1 | `8073eb68`–`8073eb68` | [funzioni-03](funzioni-03.md) |
| Scheda, flash e temporizzatori | dedotto | 32 | `807400cc`–`807424e8` | [funzioni-03](funzioni-03.md) |
| Hce/System/Columbus/Tsp/TspControl.c | file certo | 8 | `80743320`–`807434b8` | [funzioni-03](funzioni-03.md) |
