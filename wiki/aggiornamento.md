# Aggiornamento del firmware

[Inizio](README.md)

## Percorso

1. [`MountMedia`](camera/funzioni-03.md) cerca `i:\FWUP.TXT`. Prima riga `upgrade dsp`, `ois`, `tsp` o `fpga`; seconda riga `keep` per non cancellare `FWUP.TXT` dopo l'uso. Le impostazioni vengono comunque azzerate.
2. [`FirmwareUpgradeStandard`](aggiornamento/funzioni-01.md) prende il primo `.elf` nella cartella principale e ne legge il nome: modello, tipo, versione, variante.
3. [`FirmwareUpgrade`](aggiornamento/funzioni-01.md) controlla la batteria. Con le varianti complete copia prima la taratura sulla scheda ([`DefectBin_Get`](aggiornamento/funzioni-01.md)).
4. [`I43_UpgradeFlashFromCard`](piattaforma/funzioni-03.md) → [`AppUpgradeFlashFromCard`](piattaforma/funzioni-04.md) → [`BurnUfcMain`](aggiornamento/funzioni-01.md) → [`DownloadCard`](aggiornamento/funzioni-01.md) → [`BurnNand`](aggiornamento/funzioni-01.md) scrive la memoria e rilegge per confronto.

## Controlli

| Controllo | Presente |
|---|---|
| Nome del modello | Sì |
| Dimensioni delle partizioni | Sì |
| Spazio disponibile | Sì |
| Rilettura dopo la scrittura | Sì |
| Integrità dei dati prima di cancellare | **No** |
| Somma di controllo o firma del file | **No**, percorso letto per intero |

La macchina **cancella prima di leggere tutti i dati**: un file troncato o una scheda guasta la possono lasciare senza firmware. L'aggiornamento normale cancella anche le **foto nella memoria interna**; la taratura resta.

Un firmware modificato verrebbe accettato, ma sulle macchine originali il recupero dopo una scrittura sbagliata **non è dimostrato**. Dopo la modifica del blocco 0 è riuscito su una macchina. Esistono indizi di una via USB o scheda nella memoria di avvio del processore: vedi lo [studio](../analisi/studio/aggiornamento.md).

## Taratura

I file `DEFECTIVEPIXEL0.BIN`, `DEFECTIVEPIXEL1.BIN`, `DEFECTIVEPIXVD0.BIN`, `DEFECTIVEPIXVD2.BIN` e `LSCLUT….BIN` sono specifici della singola macchina: pixel difettosi e correzione dell'obiettivo. Se compaiono sulla scheda vanno copiati al sicuro prima di formattarla. Come salvarli: [studio su configurazione e taratura](../analisi/studio/configurazione.md).
