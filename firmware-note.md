# Firmware ST500 1008241: note di analisi

Analisi statica di `firmware-st500-globale/ST500_FW_1008241.zip`. Sono le note iniziali: prove e firmware installato sono in [firmware-custom](firmware-custom/README.md) e [aggiornamento](analisi/studio/aggiornamento.md).

Mappa di tutte le funzioni: [wiki](wiki/README.md).

## Struttura
- Processore MIPS little-endian, piattaforma Zoran COACH, sistema ThreadX.
- Non cifrato; circa 39.000 simboli leggibili.
- Unità: `i:\` = memoria esterna in uso, `a:\` = risorse interne, `c:\` = dati interni e taratura.

## RAW (provato, funziona)
- **Provato il 28 dicembre 2026**: 7 scatti, 7 RAW accanto alle JPEG, letti e sviluppati correttamente con `analisi/studio/raw_st500.py`. File in `local-research/raw-2026-12-28/`.
- Dimensioni viste: 3664×2304 con JPEG 3840×2160 (16.884.112 byte), 3680×2856 con JPEG 4000×3000 (21.020.560 byte). Ordine RGGB, circa 10 bit effettivi, nero già sottratto. Dettagli: [studio](analisi/studio/colore.md).
- All'inizio dell'anteprima, una sola volta, `IPC_GetInfoDebug` legge il file `i:\ipc_d` (senza estensione, massimo 32 byte).
- Contenuto esatto `save raw mode`, senza a capo: attiva il salvataggio RAW.
- `IPC_RawSave` scrive `DCIM\<cartella>\RAW_nnnn.srw`: dati del sensore in un contenitore a 12 bit, in parole da 16 bit big-endian, più 400 byte di informazioni. Senza intestazione: serve un convertitore.
- `load raw mode` ricarica invece `i:\test.raw`. Non serve.

## Controllo remoto USB (scoperta principale)
- Con un file `WDM.txt` sulla scheda e la macchina accesa a cavo già collegato, il firmware attiva un canale di controllo nativo: parametri, scatto, lettura e scrittura della memoria. **Provati**: versione, stato e 16 MB di memoria di lavoro.
- Con `WDM.txt` serve il menu USB su **Auto**. Con il custom dalla 0.6 in poi serve invece **Computer**, senza file. Con Printer il controllo si perde dopo pochi secondi. Con Auto ha risposto fino a 40 s; a circa 46 s si è scollegata, causa non nota.
- Curve, matrici e spostamenti letti dalla macchina sono identici a quelli del firmware.
- Permetterebbe di provare curve e matrici personalizzate **senza modificare il firmware**: spariscono allo spegnimento.
- **Provati via USB**, solo in memoria temporanea: scatto, scaricamento, look anni '70, ISO 6400, modi nascosti e Manuale. Vedi [Prove via USB](analisi/studio/prove-usb.md).
- Formato e comandi: [Controllo remoto USB](wiki/controllo-remoto-usb.md).

## Modalità debug esposizione
- Richiede `i:\aedebug.txt`; altri file scelgono la funzione (es. `aeshowyrgb.txt`, `aelscoff.txt`, `aesuboff.txt`).
- Sono strumenti di fabbrica. **Non usare** `aesetlscbin.txt`: carica dati di correzione dell'obiettivo.

## Colore
- `AwbGetRGB2YUV_CCGaimMatrixFromSDCard` legge `i:\AWBRGB2YUV.txt` (`RGB2RGB`, `Rgb2YuvDefault`, `UV_Offset`, `ChromaEnhace`).
- Non ho trovato nessun punto che la chiami: senza modificare il firmware il file viene probabilmente ignorato.

- Curve, matrici e valori di ogni stile: [Stili e colore](wiki/stili-colore.md).
- Le foto usano le curve 0, 3 e 4; le 8, 9 e 10 servono solo ad anteprima e video.
- Look anni '70 senza modifiche, da provare: contrasto −2, **poi** stile Retrò. Vedi lo [studio](analisi/studio/colore.md).
- I cursori RGB sono solo uno spostamento di tinta: non cambiano luminosità né curva.

## USB
- I comandi 0x9005 e 0x9006 sono varianti dell'invio di un file (0x100C e 0x100D), non comandi di controllo. Non provati.

## File da NON mettere sulla scheda
`up.grade`, `RESET_ONECARD.TXT`, `SampleProductOn.txt`, `ani_upgrade.txt`, `DEFECTIVEPIXEL*.BIN`, `LSCLUT*.BIN`, `COLUMBUS_IEL_ADJ.TXT`, `Tautology.txt`, `aeconfirmtable.txt`, `aeflashtable.txt`, `aeiso100*.txt`, `aelinearity*.txt`, `aesetlscbin.txt`, `default_BG.b18`, `C_IELOIS.HEX`: avviano aggiornamenti, serie di scatti e lampi, test o modifiche a configurazione e taratura.
Non accendere con zoom tele + scatto premuti e scheda inserita: richiama `RestoreADJData`.
Non accendere con mezzo scatto + zoom grandangolo premuti: apre un menu di servizio che può aggiornare subito.
Non spegnere con zoom grandangolo + mezzo scatto premuti: nel codice azzera le impostazioni e cancella le foto dalla memoria interna.
Non accendere con Play + mezzo scatto + zoom grandangolo senza scheda: nel codice formatta la memoria interna.

## Aggiornamento
- `FirmwareUpgradeStandard` prende il primo file `.elf` della scheda e ne legge il nome (modello, tipo, versione, `up`/`full`/`smt`).
- Percorso letto per intero: nessuna firma né somma di controllo. La macchina cancella **prima** di leggere tutti i dati. Dal codice, un firmware modificato verrebbe accettato: **non installarlo dalla scheda**. Le versioni 0.3–0.8 sono state scritte via USB, un blocco per volta. Il recupero esiste solo dopo la modifica del blocco 0.
- L'aggiornamento normale cancella le foto nella memoria interna. La taratura resta.
- Le varianti complete copiano prima i dati di taratura sulla scheda. Cercarli e salvarli prima di cancellare o formattare.
- Le 1000 voci di configurazione e taratura lette dalla macchina e i file della partizione `C:` (pixel difettosi, obiettivo) sono in una copia privata, non pubblicata.
- Come salvare la taratura: [studio](analisi/studio/configurazione.md).
- Dettagli: [Aggiornamento](wiki/aggiornamento.md).
