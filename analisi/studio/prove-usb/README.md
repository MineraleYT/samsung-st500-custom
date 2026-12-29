# USB scripts: read before running

Tested on **one ST500 only**, with firmware 1008241. Almost none ask for confirmation.

- They need `pyusb` and `libusb`. The emergency scripts also need [prepara.py](../../strumenti/prepara.py).
- Run them from the main project folder.
- Where the usage asks for `UFFICIALE.elf`, use `analisi/strumenti/fw.bin`.

## They write to permanent memory

**A mistake can make the camera unusable.** If the cable or the camera disconnects during a write, nothing is restored automatically: do not power off.

| Script | What it writes |
|---|---|
| `installa_avvio.py --scrivi` | Block 0 (emergency key). `--prova` uses block 600 |
| `soccorso_blocco0.py --originale` | Block 0, only while the program is still running on the camera |
| `installa_custom.py --installa`, `--togli` | The firmware blocks. `--installa` stops if the emergency key is missing or the image is not one of the tested ones (list `BUONE` in the file). `--togli` only warns, because it is used for recovery |
| `prova_scrittura.py`, `ripristino.py` | Block 600, if it is empty. **No explicit option needed**: the arguments are enough |

## They control the camera at once, RAM only

- `riavvio_usb.py`: puts it in emergency mode.
- `look70.py`, `menuiso.py`, `manuale.py`, `modi.py`: change RAM and shoot.
- `serie_stili.py`: changes the style and shoots a series.
- `preset_menu.py`, `carica_stili.py`: write styles to RAM. `preset_menu.py --controlla` only reads.
- `scatto.py`: takes a photo. `cam.py`: opens USB even if only imported.
- `pulita.py`: needs the files that `look70.py` saves in `originali/`.
- `leggi_rom.py`: only reads, but **the first ROM word freezes the camera**. Do not run it again.

## They read private data

`leggi_nand.py`, `leggi_avvio.py`, `salva_taratura.py`: the copies contain the serial number, calibration or internal photos. **Do not publish them.**

## Read-only

`leggi_parametri.py`: reads single parameters with commands `f8`, `03` and `0d`. It has no write commands.

- `--list-safe` lists the parameters already read on the camera. `--dry-run` shows the requests without opening USB.
- Avoid `--allow-unverified`: some reads can have side effects.

Results: [letture-usb.md](../letture-usb.md).

The scripts not listed here are mostly recovery experiments. Read the notes at the top of each file first. The history of the tests is in [aggiornamento.md](../aggiornamento.md).
