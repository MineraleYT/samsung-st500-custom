# USB e PTP

[Inizio](README.md) · [Area USB](usb/README.md)

Tabella costruita da `PtpHandlersInit`. Sulla macchina, in modalità PTP, sono annunciati gli stessi codici.

| Codice | Operazione | Funzione |
|---|---|---|
| `0x1001` | Informazioni sul dispositivo | [`PtpGetDeviceInfoHandler`](usb/funzioni-03.md) |
| `0x1002` | Apri sessione | [`PtpOpenSessionHandler`](usb/funzioni-03.md) |
| `0x1003` | Chiudi sessione | [`PtpCloseSessionHandler`](usb/funzioni-03.md) |
| `0x1004` | Elenco memorie | [`PtpGetStorageIDsHandler`](usb/funzioni-03.md) |
| `0x1005` | Informazioni memoria | [`PtpGetStorageInfoHandler`](usb/funzioni-03.md) |
| `0x1006` | Numero di oggetti | [`PtpGetNumObjectsHandler`](usb/funzioni-03.md) |
| `0x1007` | Elenco oggetti | [`PtpGetObjectHandlesHandler`](usb/funzioni-03.md) |
| `0x1008` | Informazioni oggetto | [`PtpGetObjectInfoHandler`](usb/funzioni-03.md) |
| `0x1009` | Scarica oggetto | [`PtpGetObjectHandler`](usb/funzioni-03.md) |
| `0x100A` | Scarica miniatura | [`PtpGetThumbHandler`](usb/funzioni-03.md) |
| `0x100B` | Elimina oggetto | [`PtpDeleteObjectHandler`](usb/funzioni-03.md) |
| `0x100C` | Annuncia invio file | [`PtpSendObjectInfoHandler`](usb/funzioni-03.md) |
| `0x100D` | Invia file | [`PtpSendObjectHandler`](usb/funzioni-03.md) |
| `0x100F` | Formatta memoria | [`PtpFormatStoreHandler`](usb/funzioni-03.md) |
| `0x1012` | Proteggi oggetto | [`PtpSetObjectProtectionHandler`](usb/funzioni-03.md) |
| `0x101B` | Scarica parte di oggetto | [`PtpGetObjectHandler`](usb/funzioni-03.md) |
| `0x9005` | Come 0x100C, variante "EK" | [`PtpSendObjectInfoHandler`](usb/funzioni-03.md) |
| `0x9006` | Come 0x100D, variante "EK" | [`PtpSendObjectHandler`](usb/funzioni-03.md) |

## Cosa significa

- **`0x9005` e `0x9006` non sono comandi segreti di controllo:** puntano alle stesse funzioni dell'invio di un file. `0x9005` controlla in più che il nome non sia vuoto e che il file non esista già.
- **Lo scatto da computer (`0x100E`) non è nella tabella** e non risulta annunciato dalla macchina.
- `HcePtpVendorDevicePropHandler`, che servirebbe a proprietà personalizzate, è vuota.
- `0x1014`–`0x1016` (proprietà) sono annunciati dalla macchina ma non registrati in questa funzione; la macchina dichiara zero proprietà.
