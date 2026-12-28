# Comandi del monitor: analisi statica, non output USB

Analisi statica del firmware ST500 1008241. **Non sono stati eseguiti comandi del monitor tramite USB.** Il comando `ef` chiama `OnMonitorCmd`, che restituisce `0`: il testo stampato dal monitor non è la risposta del comando al PC.

`BlockingPrint` può indirizzare il debug alla seriale/GDB oppure, con determinate impostazioni, all'endpoint USB interno 5 (`0x82`), però `HceUsbWdmConfigEP2WRITE` restituisce `0` e l'endpoint `0x82` non compare nel descrittore USB. Quindi questi comandi **non sono una via pratica per leggere output dal PC via USB**; la tabella seguente serve solo ad analisi statica e pianificazione.

## Letture nel codice (non da usare via `ef`)

| Comando | Percorso nel codice | Cosa legge/stampa | Note |
|---|---|---|---|
| `ver` | `MonitorVersion` → `AppPrintVersion` | versioni boot/HCE/IP, chip, DRAM e altri dati di versione | solo stampa/lettura nel corpo esaminato |
| `ls [prefix]` | `MonitorList` | elenco dell'help dei comandi | stampa; il prefix viene confrontato con le tabelle di help |
| `getp <prmid>` | `MonitorGetParam` → `I43_GetParamLong` → `AppGetParamLong` | valore di un parametro a 32 bit | stesso getter dei comandi USB `03`; alcuni parametri dipendono dallo stato |
| `wbg` | `MonitorGetWbScalers` → `AppGetWhiteBalance` | tre guadagni del bilanciamento del bianco | lettura; non modificarli |
| `getexp [0-3]` | `MonitorGetExposure` → `AppGetExposure` | esposizione/gain per preview o capture | senza argomento legge i valori 0, 2, 1, 3 in ordine |
| `afwinget` | `MonitorSetAfGetWindowValues` → `AppAfWinGetValues` | valori della finestra AF | nonostante il nome, il corpo legge e stampa |
| `gci [indice]` | `MonitorGetCurrentImage` → `I43_GetCurrentImage` → `AppGetCurrentObject` | oggetto/image corrente | nonostante il parametro, il corpo esaminato legge il corrente |
| `gcii` | `MonitorGetCurrentImageIndices` → `I43_GetCurrentImageIndices` | indici cartella/file correnti e tempo di lettura | lettura DCF; dipende da media montata |
| `le` | `MonitorGetLastError` → `LastErrorGet` | ultimo errore | stampa; non azzera esplicitamente l'errore nel corpo visto |
| `rl <indirizzo>` | `MonitorReadLong` → `MonitorReadLongEx(...,4)` | parola a 32 bit in memoria | indirizzo arbitrario: usare solo indirizzi noti e validi |
| `rv <nome> ...` | `MonitorReadVar` → `MonitorReadVarEx` | variabile o elemento di array | richiede il nome esatto della variabile |
| `dump[c/u] <addr> <size>` | `MonitorDump` → `MemoryDump` | dump di memoria | lettura, ma addr/size arbitrari possono causare fault |
| `dumpx <addr> <size>` | `MonitorDumpX` → `MemoryDump` | dump DRAM esadecimale | come sopra |
| `dramsize` | `MonitorDramSize` → `DcuGetDramAttributes` | dimensione DRAM in byte/MB/Mbit | lettura attributi DRAM |
| `getsr` | `MonitorGetStatusRegister` → `I43_QueryStatus` → `AppGetStatus(1/2)` | SR1/SR2 | **cautela**: `AppGetStatus(2)` maschera gli avvisi, come `d0` |
| `tt`, `txt`, `tmrt`, `qt`, `et`, `smt`, `isrt` | dump delle tabelle ThreadX/timer/queue/eventi/semafori/ISR | stato interno del kernel | lettura/stampa, ma output potenzialmente molto lungo |
| `mt`, `mxt` | informazioni pool/allocazioni | stato della memoria | lettura/stampa; non usare `ldstart`/`ldstop` |
| `cgut` | `MonitorCguStat` → `CguPrintStatistics` | contatori dei clock CGU | legge statistica; disattiva temporaneamente le interrupt durante la copia |
| `mid`, `mtype`, `mwp`, `mst`, `gms`, `goms` | stato media | tipo/stato/scratch/write-protect/media | dipendono da media montata; verificare il corpo prima di provarli |
| `dcfdump`, `dir` | dump DCF/directory | elenco file/cartelle | lettura, ma stato filesystem corrente |

## Comandi da escludere

- **`rfstest`**: `MonitorReadFs` apre il file fisso `I:\rfstest.bin` e poi esegue un ciclo `do ... while (lettura < 0x8000)`. Se il file è più piccolo di 32 KB, al EOF la lettura non fornisce più un blocco pieno: il ciclo può non terminare e bloccare il canale USB. Non usarlo come comando di lettura.
- **`mi`**: `MonitorMaxAlloc` non è una semplice lettura. Parte con blocchi di 32 MB (`0x2000000`) e prova allocazioni via via più piccole, liberando i blocchi allocati con successo. Va escluso dalle prove di sola lettura.
- **`rg <indirizzo>`**: prima di leggere la parola GPP RAM scrive un registro hardware. Non è una lettura pura e va escluso dalle prove di sola lettura.
- `fc` (`MonitorFuncCall`): chiama una funzione a un indirizzo scelto.
- `wl`, `wv`, `mf`, `wrs`, `setp`, `mode`, `cc`, `cm`, `cp`, `cis`, `sci`, `format`, `delete`, `delall`, `ren`, `mkdir`, `copy`, `move`, `mount`, `flush`, `nandwritep`, `cfwrite`, `atawrite`, `nandimg`, `cmdcr`, `cmdex`, `hmpp`, `hmpv`, `hmpoff`, `runlocked`.
- `pwr*`, `g*`, `gs*`, `tr*`, `accel_*`, `adj_*`, `strobe`, `motor_*`, `fh`, `fmove`, `fs`, `fm`, `zhome`, `zmove`, `zmanual`, `emanual`, `lens_open`, `sp`, `spsharp`, `gpioset` e comandi analoghi: possono muovere motori, accendere lampi, scrivere register o cambiare configurazione.
- `repeat` può ripetere anche un comando pericoloso; non usarlo per esplorare.

## Limiti del percorso USB

`OnMonitorCmd` accetta al massimo 64 byte di testo con terminatore zero nel buffer. Il buffer non viene azzerato e un comando sconosciuto o senza risposta può lasciare il canale in attesa. Anche un comando apparentemente di lettura può dipendere da stato media, thread o hardware. Inoltre l'output di debug non arriva come risposta `ef`: non confondere il testo seriale/USB con i dati richiesti al PC.

## Fonti

- `analisi/pseudocodice.c.xz` e simboli `analisi/strumenti/syms.txt`.
- `wiki/comandi-monitor.md` per l'elenco originale dei comandi.
- `analisi/studio/usb.md`, sezioni su endpoint e `OnMonitorCmd`.
