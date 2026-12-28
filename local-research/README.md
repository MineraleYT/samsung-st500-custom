# Ricerca locale ST500

Cartella di lavoro per lo studio delle funzioni e dei controlli della Samsung ST500.

Nella copia pubblica mancano registri, manuale Samsung, foto e copie della memoria.

## File

- `ricerca-2026-12-28.md`: risultati della sessione del 28 dicembre 2026, prove USB in sola lettura, analisi statica e riferimento al manuale ufficiale.
- `mappa-comandi-usb.md`: tabella estratta da `sAppCmd` nel firmware ST500 1008241, con i flag `HostClientRead` di ogni comando.
- `monitor-letture.md`: analisi statica dei comandi del monitor; output di debug e comandi da escludere.
- `leggi_parametri.py`: client limitato a `f8`, `03` e `0d`, con whitelist e stop al primo errore.
- `registro-letture-03-0d.md`: trascrizione dei 51 risultati `03` e della verifica `0d` della prima sessione, con il confronto della rilettura dal vivo.
- `output-letture-03-2026-12-28-123115.txt`: output originale, con orari, della rilettura dei 51 parametri.
- `fonti/ST500_ST510_English.pdf`: manuale utente ufficiale Samsung ST500/ST510 scaricato dalla pagina Samsung.
- `fonti/ST500_ST510_English_layout.txt`: testo estratto dal manuale per ricerca; non è una fonte primaria.
- `.deps/`: dipendenze Python installate solo in questa cartella per pyusb, pypdf e fonttools; ignorata dal `.gitignore` della radice.

## Convenzioni

- **Verificato live**: risposta effettivamente letta dalla macchina collegata.
- **Dal codice**: comportamento ricavato dal firmware, non necessariamente provato.
- **Dedotto**: interpretazione plausibile, da confermare.
- I valori grezzi dei parametri non vanno interpretati come unità fisiche senza una verifica del codice o di una misura.

## Stato e sicurezza

La sessione live iniziale è stata limitata a richieste di lettura (`f8`, `03`, `0d`) e ispezione dei descrittori USB. Non sono stati inviati comandi di scrittura, scatto, formato, aggiornamento, I2C/GPIO o esecuzione del monitor. Al parametro `0x11c` una richiesta di lettura è andata in timeout; non sono stati ritentati altri comandi in quella sessione.

Successivamente `analisi/studio/prove-usb.md` e i suoi script documentano operazioni riuscite (uscita dal modo computer, scatti, scaricamenti e altre prove). Quindi lo stato della macchina **non va dedotto dal solo timeout iniziale**: prima di nuove prove va verificata la risposta a `f8` e vanno seguite le note più recenti in `analisi/studio/aggiornamento.md` e `firmware-custom/README.md`. Il 28 dicembre 2026 alle 12:31 `leggi_parametri.py` ha riletto dal vivo tutti i 51 parametri `03` senza errori: 48 valori identici alla prima sessione, tre canali ADC (`0x04c`, `0x04d`, `0x04e`) variati. Il comando `0d` non è stato riletto.

Non riaccendere con le [combinazioni di tasti pericolose](../wiki/modi.md).

## Fonti principali

- Firmware locale: `firmware-st500-globale/ST500_FW_1008241.zip`.
- Documentazione già presente: `firmware-note.md`, `wiki/` e `analisi/`.
- Prove USB successive: `analisi/studio/prove-usb.md` e `analisi/studio/prove-usb/`.
- Manuale ufficiale Samsung ST500/ST510: pagina `https://www.samsung.com/it/support/model/EC-ST500ZBPSIT/` e file `ST500_ST510_English.pdf` scaricato da `org.downloadcenter.samsung.com`.
