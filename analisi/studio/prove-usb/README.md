# Script USB: leggere prima di lanciarli

Provati su **una sola ST500** con firmware 1008241. Quasi nessuno chiede conferma. Vogliono `pyusb` e `libusb`; quelli di emergenza anche [prepara.py](../../strumenti/prepara.py). Vanno lanciati dalla cartella principale. Dove l'uso chiede `UFFICIALE.elf`, è `analisi/strumenti/fw.bin`.

## Scrivono nella memoria permanente

**Un errore può rendere la macchina inutilizzabile.** Se il cavo o la macchina si staccano durante la scrittura, non c'è ripristino automatico: non spegnere.

| Script | Cosa scrive |
|---|---|
| `installa_avvio.py --scrivi` | Blocco 0 (tasto di emergenza). `--prova` usa il blocco 600 |
| `soccorso_blocco0.py --originale` | Blocco 0, solo finché il programma è ancora acceso |
| `installa_custom.py --installa`, `--togli` | I blocchi del firmware. `--installa` si ferma se manca il tasto di emergenza o se un'immagine non è fra quelle provate (elenco `BUONE` nel file). `--togli` avvisa soltanto, perché serve a recuperare |
| `prova_scrittura.py`, `ripristino.py` | Blocco 600, se è vuoto. **Senza opzione esplicita**: bastano gli argomenti |

## Comandano subito la macchina, solo in RAM

- `riavvio_usb.py`: la porta in emergenza.
- `look70.py`, `menuiso.py`, `manuale.py`, `modi.py`: cambiano la RAM e scattano.
- `scatto.py`: scatta una foto. `cam.py`: apre l'USB anche solo se importato.
- `pulita.py`: vuole i file che `look70.py` salva in `originali/`.

## Leggono dati privati

`leggi_nand.py`, `leggi_avvio.py`, `salva_taratura.py`: le copie contengono numero di serie, taratura o foto interne. **Non pubblicarle.**

La storia delle prove è in [aggiornamento.md](../aggiornamento.md).
