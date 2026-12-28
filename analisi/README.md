# Materiale di analisi

**Non inclusi nella copia pubblica**: `pseudocodice.c.xz`, i file di `risorse/` e i dati di `strumenti/`, perché derivano dal firmware Samsung. `strumenti/prepara.py` ricrea solo quelli che servono a costruire il firmware custom; quasi tutti gli altri script di `strumenti/` vogliono anche i file mancanti.

- `pseudocodice.c.xz`: codice C ricostruito di tutte le funzioni del firmware 1008241. Per sfogliarlo: `xzcat pseudocodice.c.xz | less`. È un'approssimazione automatica: utile per capire, non ricompilabile.
- `risorse/`: i 67 file del disco interno, descritti in [Disco delle risorse](../wiki/risorse.md).
- `strumenti/`: script e dati con cui è costruita la [wiki](../wiki/README.md). Da dentro la cartella:
  - `python3 show.py NOME…` mostra il codice di una o più funzioni;
  - `python3 w.py NOME…` mostra indirizzo e chiamanti;
  - `python3 write.py` **riscrive da zero** la cartella `wiki/`: le modifiche fatte a mano lì dentro si perdono.
- `studio/`: approfondimenti per area, elencati qui sotto.

## Studi

| Pagina | Argomento |
|---|---|
| [aggiornamento.md](studio/aggiornamento.md) | Avvio, memoria, recupero e **diario di tutte le installazioni** |
| [usb.md](studio/usb.md) | Protocollo di controllo USB |
| [prove-usb.md](studio/prove-usb.md) | Prime prove USB riuscite sulla macchina |
| [prove-usb/](studio/prove-usb/README.md) | Script USB, con l'elenco di quelli rischiosi |
| [colore.md](studio/colore.md) | Curve, bianco, resa e RAW |
| [stili-nuovi.md](studio/stili-nuovi.md) | Come funzionano i tre stili aggiunti |
| [esposizione.md](studio/esposizione.md) | Esposizione, flash, scatto e scene |
| [ottica-hardware.md](studio/ottica-hardware.md) | Fuoco, zoom, stabilizzatore, volti e hardware |
| [interfaccia.md](studio/interfaccia.md) | Menu, modi, riproduzione, video e audio |
| [configurazione.md](studio/configurazione.md) | Taratura, impostazioni e file speciali |
| [messaggi-parametri.md](studio/messaggi-parametri.md) | Messaggi interni e parametri |

Programmi: [raw_st500.py](studio/raw_st500.py) converte i RAW, [pw_res.py](studio/pw_res.py) estrae testi e icone dal firmware, [st500_usb.py](studio/st500_usb.py) è il client USB di sola lettura.
