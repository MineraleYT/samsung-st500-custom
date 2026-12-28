# Avvio e accensione

[Inizio](../README.md)

Il percorso dall'accensione al sistema pronto: vettori della CPU, caricatore, avvio rapido, inizializzazione dello schermo e del sensore, codice a basso consumo. `_start` passa a `main`, che avvia ThreadX; da lì `tx_application_define` crea il thread `AppBootPrimary`.

**149 funzioni**, 27 KB di codice.

## Funzioni studiate a mano

| Funzione | Cosa fa | Pagina |
|---|---|---|
| `S_CheckMode` | Sceglie il modo all'accensione (vedi [Modi](../modi.md)) | [funzioni-01](funzioni-01.md) |

## Funzioni più richiamate

`IsUsbConnected` (20), `BatteryConfigGet` (11), `GetSF_Values` (9), `S_GetFastBootEvent` (9), `AppSetBootEvent` (9), `HceGetResidentMemoryType` (8), `HceIsCamonG` (8), `HceGetResourceTable` (7), `HceDlcdSetPins` (7), `S_SetFastBootEvent` (7), `AppGetBootEvent` (7), `_libc_private_storage` (6)

## Funzioni più grandi

`HceDlcdInit` (3.844 byte), `InitPreBootProc1` (1.304 byte), `AppBootSectionInit` (1.008 byte), `HceGetResourceTable` (808 byte), `AppPreInit` (712 byte), `AppFbLoader` (680 byte), `AppElfLoadFile` (564 byte), `HceScratchpadModeHandler` (564 byte), `AppAfbLoader` (544 byte), `BootTlMediaRead` (540 byte), `AppPrintVersion` (492 byte), `AppLoadPartition` (480 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Vettori ed entry point | dedotto | 3 | `80000600`–`8000076c` | [funzioni-01](funzioni-01.md) |
| Configurazione scheda e LCD all'accensione | dedotto | 41 | `80000bb4`–`80002c78` | [funzioni-01](funzioni-01.md) |
| Avvio rapido e batteria | dedotto | 16 | `80002d28`–`8000395c` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/Boot/fastbootP1.c | file certo | 1 | `80003430`–`80003430` | [funzioni-01](funzioni-01.md) |
| Zcam/Zboot/Boot.c | file certo | 48 | `800476e4`–`80049488` | [funzioni-01](funzioni-01.md) |
| Zcam/Zboot/Init.c | file certo | 1 | `800494bc`–`800494bc` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zboot/Init.c e Zcam/Zboot/Loader/BootTl.c | dedotto | 9 | `80049784`–`80049df4` | [funzioni-01](funzioni-01.md) |
| Zcam/Zboot/Loader/BootTl.c | file certo | 2 | `80049f4c`–`8004a010` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zboot/Loader/BootTl.c e Zcam/Zboot/Main.c | dedotto | 2 | `8004a070`–`8004a28c` | [funzioni-01](funzioni-01.md) |
| Zcam/Zboot/Main.c | file certo | 1 | `8004a29c`–`8004a29c` | [funzioni-01](funzioni-01.md) |
| Tra Zcam/Zboot/Main.c e Zcam/Zprimary/Commands/AppGeneralPrimary.c | dedotto | 2 | `8004a47c`–`8004ac28` | [funzioni-01](funzioni-01.md) |
| Codice in scratchpad (basso consumo) | dedotto | 23 | `bfc08000`–`bfc09254` | [funzioni-01](funzioni-01.md) |
