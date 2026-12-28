# Modi di scatto

[Inizio](../README.md)

Ogni modo ha di solito un gruppo `HCE_<modo>Init/Constructor/Destructor` e gestori per tasti e timer. Qui ci sono anche Smart Auto, autoscatto, scatto a tocco e registrazione vocale.

**368 funzioni**, 51 KB di codice.

## Funzioni studiate a mano

| Funzione | Cosa fa | Pagina |
|---|---|---|
| `HCE_PowerOff` | Spegne; con grandangolo e mezzo scatto premuti **azzera impostazioni e memoria interna** | [funzioni-01](funzioni-01.md) |
| `HCE_ChangeHCEMode` | Cambia modo della macchina | [funzioni-01](funzioni-01.md) |

## Funzioni più richiamate

`HCE_SetVirtualHCEMode` (93), `HCE_WaitForCoachMode` (53), `HCE_PowerOff` (35), `LoadSystemSet` (24), `CaptureConstructor` (23), `CaptureDestructor` (22), `PowerOffCoach` (17), `SetAdvancedShotToShot` (12), `rearrange_ListInfo2OSD` (10), `SetDisplayOn` (10), `GetAngleShotStatus` (10), `AFSoundnMark` (9)

## Funzioni più grandi

`LoadSystemSet` (5.792 byte), `CaptureImageSingle` (3.036 byte), `HCE_ChangeHCEMode4Bootup` (2.872 byte), `HCE_PowerOff` (1.664 byte), `Capture_Shutter2` (1.604 byte), `CaptureConstructor` (1.352 byte), `HCE_ChangeHCEMode` (1.268 byte), `AviCaptureConstructor` (1.144 byte), `AFSoundnMark` (1.036 byte), `CaptureImage_MotionTimer` (1.016 byte), `HCE_SetupDestructor` (976 byte), `CaptureDestructor` (884 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Autoscatto, collage, volti e scatto a tocco | dedotto | 109 | `80728410`–`8072da94` | [funzioni-01](funzioni-01.md) |
| Modi di scatto | dedotto | 259 | `807379f4`–`8073f260` | [funzioni-01](funzioni-01.md) |
