<img src="assets/icon.svg" width="64" height="64" alt="">

# Samsung ST500: firmware custom e documentazione

Firmware modificato e mappa completa del firmware 1008241 della Samsung ST500, una compatta del 2010 (processore Zoran COACH, MIPS).

*English: custom firmware and reverse-engineering notes for the Samsung ST500 (Zoran COACH, 2010): RAW from the menu, ISO 6400, extra photo styles, faster menus, USB control. Docs are in Italian. No Samsung firmware or manuals are included; you bring the official firmware. Flashing can permanently brick the camera: never rename the built images to `.elf` or put them on the SD card.*

## Cosa aggiunge (versione 1.0)

- **RAW dal menu**: MENU > Fn, in tutti i modi foto (modi verificati nell'emulatore). I file si convertono con [raw_st500.py](analisi/studio/raw_st500.py).
- **ISO 6400**.
- **Tre stili nuovi**: Flashback, Pellicola, Anni 2000.
- **Più veloce**: da MENU a Program 0,26 s invece di 0,68; foto successiva 0,20 s invece di 0,47. Con pose fra 1/4 e 1/2 s, dallo scatto a macchina pronta circa 1 s invece di 2 (4000×3000, Quick View spento): manca la seconda ripresa contro il rumore.
- **Controllo dal computer via USB**, senza file speciali sulla scheda: USB su **Computer**, scheda inserita, cavo collegato a macchina spenta, accensione con ▶.

Misure, limiti e stato di ogni versione: [firmware-custom](firmware-custom/README.md).

## Prima di installare: leggere tutto

> **Si può rendere la macchina inutilizzabile per sempre.** Nessuna garanzia, tutto a proprio rischio.

- È stato installato su **una sola ST500**, con il firmware globale **1008241**. Altre versioni e altri modelli, TL220 e ST550 compresi, **non sono provati**.
- Il recupero con scatto a fondo + Play (senza Power) **non esiste sulle macchine originali**: funziona solo dopo aver modificato il blocco 0. Se quel passaggio va male e la macchina si spegne, non c'è recupero noto.
- `installa_custom.py --installa` si ferma se nel blocco 0 non trova il recupero o se l'immagine non è fra quelle provate. **Non basta**: prima di installare, il recupero va provato davvero, da macchina spenta. Il programma va inviato subito: dopo circa 20 s la macchina non lo ha più accettato.
- Serve una **copia completa della propria memoria**. Quella di un'altra macchina non va bene: taratura e blocchi difettosi sono diversi. Conservare la prima, fatta con il firmware ufficiale: serve per tornare indietro.
- **Non pubblicare la propria copia**: contiene numero di serie, taratura e foto interne.
- **0.1 e 0.2 bloccano l'avvio.** Non vanno mai installate.
- L'aggiornamento ufficiale Samsung riscrive il blocco 0, quindi toglie il recupero (dedotto dal codice).
- **Non toccare lo zoom insieme al mezzo scatto mentre si accende o si spegne.** Secondo i tasti e il momento, il codice azzera le impostazioni, cancella le foto interne, formatta la memoria interna o tenta di sostituire la taratura. Elenco: [Modi](wiki/modi.md).
- Alcuni script scrivono nella memoria permanente e altri comandano subito la macchina, senza chiedere conferma: leggere prima l'[elenco](analisi/studio/prove-usb/README.md).

Non c'è una procedura guidata. La storia completa, errori compresi, è in [aggiornamento.md](analisi/studio/aggiornamento.md).

## Costruire le immagini

Il firmware Samsung **non è incluso**. Basta Python 3.9 o successivo; questi comandi non toccano la macchina.

1. Mettere `ST500_FW_1008241.zip` in [firmware-st500-globale](firmware-st500-globale/LEGGIMI.md).
2. `python3 analisi/strumenti/prepara.py`
3. `python3 firmware-custom/costruisci.py`

L'immagine finisce in `firmware-custom/uscita/`. La 1.0 deve avere questo SHA-256:

`f8efdbd52c71c7a6904f24cdd4fa2eea9395d61285246b1162135481c0929a71`

> **Non rinominare l'immagine in `.elf` e non metterla sulla scheda.** Dal codice, l'aggiornamento Samsung la accetterebbe senza controllarla: cancella prima di leggere tutto, riscrive il blocco 0 (quindi toglie il recupero) e cancella le foto interne. Questa strada non è mai stata provata. `NON-INSTALLARE` nel nome serve a ricordarlo.

Per il resto servono:

| Cosa | Dipendenze |
|---|---|
| Collaudi | `unicorn` (provato con 2.1.4) |
| Script USB | `pyusb` e la libreria `libusb`. Provati solo su Mac Apple Silicon con Homebrew |
| `raw_st500.py tiff` | `numpy` |
| `stili-mac` | `uv`, che scarica da solo `pillow` e `numpy` |

## Cosa c'è

| Dove | Contenuto |
|---|---|
| [wiki](wiki/README.md) | Mappa delle 21.669 funzioni con nome |
| [analisi](analisi/README.md) | Studi su colore, esposizione, interfaccia, USB, avvio e recupero, con indice |
| [firmware-note.md](firmware-note.md) | Note iniziali in breve, con i file da non mettere sulla scheda |
| [firmware-custom](firmware-custom/README.md) | Costruzione, collaudi e misure |
| [carica-stili.command](carica-stili.command) | Carica gli stili in RAM su una macchina con firmware Samsung. [Come si usa](analisi/studio/stili-nuovi.md) |
| [stili-mac](stili-mac) | Gli stessi stili applicati alle foto sul Mac |
| [preset-st500.md](preset-st500.md) | Regolazioni colore senza modificare il firmware |
| [azzurri](azzurri) | Tinte piatte su cui misurare il bianco, usate nei preset |
| [local-research](local-research/README.md) | Prime prove USB in sola lettura |

I documenti citano a volte foto, registri, copie della memoria ed emulatori (`emu_*.py`) che **non sono pubblicati**: alcuni sono privati, altri contengono materiale Samsung.

## Note

Progetto indipendente, non legato a Samsung, Zoran o Flashback. I marchi sono dei rispettivi proprietari.

Codice e testi originali: licenza [MIT](LICENSE). Non copre il firmware Samsung né ciò che ne deriva, comprese le immagini costruite. Restano dei rispettivi titolari anche i nomi di funzioni, i testi, le tabelle numeriche e le schermate del firmware citati in `wiki/`, `analisi/` e `firmware-custom/`.
