# Registro delle letture USB `03` e `0d`

Data della sessione: 28 dicembre 2026.

## Origine e limiti

Le tabelle `03` e `0d` qui sotto sono una **trascrizione dei risultati** della sessione live iniziale, non l'output originale con gli orari. Le risposte sono state ottenute con chiamate `ctrl_transfer` dirette tramite pyusb; non sono state generate da `st500_usb.py`, il cui elenco `PERMESSI` non include `03` e `0d`. Lo script `leggi_parametri.py` è stato scritto dopo la sessione per rendere riproducibile il formato e non è stato usato per generare questi valori. La trascrizione da sola non è una prova indipendente: la conferma viene dalla **rilettura dal vivo** descritta in fondo, eseguita con lo script e con output originale salvato.

Richieste usate: `bmRequestType=0xC0`, `bRequest=0`, `wValue=cmd << 8`, parametro a 16 bit in `wIndex`, `wLength=4` per `03` e `2` per `0d`. Risposte little-endian. Pausa di circa 30 ms tra le richieste.

Prima risposta `f8` verificata: `b1 10 00 00 01 11 f1 a1 79 04`.

## Risposte `03` (32 bit)

| Parametro | Risposta esadecimale | Valore little-endian |
|---:|---:|---:|
| `0x049` | `00000002` | 2 |
| `0x04a` | `000000f9` | 249 |
| `0x04b` | `000000ff` | 255 |
| `0x04c` | `000000f8` | 248 |
| `0x04d` | `0000006a` | 106 |
| `0x04e` | `00000069` | 105 |
| `0x04f` | `000000ff` | 255 |
| `0x050` | `00000000` | 0 |
| `0x051` | `00000000` | 0 |
| `0x052` | `000000ff` | 255 |
| `0x053` | `00000000` | 0 |
| `0x054` | `00000000` | 0 |
| `0x055` | `00000000` | 0 |
| `0x056` | `00000000` | 0 |
| `0x05c` | `00000001` | 1 |
| `0x05d` | `00000001` | 1 |
| `0x05e` | `00000001` | 1 |
| `0x05f` | `00000005` | 5 |
| `0x061` | `0000000d` | 13 |
| `0x062` | `00000003` | 3 |
| `0x067` | `00000003` | 3 |
| `0x069` | `00000001` | 1 |
| `0x06a` | `00000004` | 4 |
| `0x06b` | `00000008` | 8 |
| `0x06c` | `00000005` | 5 |
| `0x06d` | `0000000a` | 10 |
| `0x070` | `0000000f` | 15 |
| `0x073` | `00000000` | 0 |
| `0x078` | `000001f4` | 500 |
| `0x085` | `00000001` | 1 |
| `0x086` | `00000003` | 3 |
| `0x089` | `000003c0` | 960 |
| `0x08a` | `000000f0` | 240 |
| `0x09e` | `00000050` | 80 |
| `0x09f` | `00000028` | 40 |
| `0x0a2` | `00000000` | 0 |
| `0x0ac` | `00000064` | 100 |
| `0x0ad` | `00000000` | 0 |
| `0x0af` | `00000000` | 0 |
| `0x0b0` | `00000000` | 0 |
| `0x0bb` | `00000140` | 320 |
| `0x0bc` | `000000f0` | 240 |
| `0x0c9` | `00000000` | 0 |
| `0x0d4` | `00000001` | 1 |
| `0x104` | `00000000` | 0 |
| `0x107` | `00000140` | 320 |
| `0x108` | `000000f0` | 240 |
| `0x10a` | `000000f0` | 240 |
| `0x112` | `000002d0` | 720 |
| `0x114` | `00000bd0` | 3024 |
| `0x117` | `00000064` | 100 |

## Verifica `0d` (16 bit)

| Comando | Parametro | Risposta esadecimale | Valore little-endian |
|---|---:|---:|---:|
| `0d` | `0x089` | `c0 03` | 960 |

## Timeout

La richiesta successiva al parametro `0x11c` è terminata con `Errno 60` (timeout USB). Il programma si è fermato e non ha ritentato. Non sono stati inviati altri comandi dopo quel punto.

## Riproduzione con lo script

```sh
cd st500
PYTHONPATH=local-research/.deps python3 local-research/leggi_parametri.py --param 0x89 --param 0x8a
PYTHONPATH=local-research/.deps python3 local-research/leggi_parametri.py --cmd 0d --param 0x89
```

Lo script verifica `f8`, accetta solo `03`/`0d`, controlla la lunghezza delle risposte e si ferma al primo errore. I parametri fuori whitelist richiedono `--allow-unverified`; alcuni getter hanno effetti collaterali o dipendono dallo stato della macchina. I parametri `0x103`, `0x11c`, `0x11d`, `0x12f`, `0x177`, `0x1a4`, `0x213` e `0x601` sono sempre rifiutati.

## Rilettura dal vivo con lo script (28 dicembre 2026, 12:30–12:31)

Macchina in modalità controllo (`1fab:4343`), risposta a `f8` accettata dallo script.

1. **12:30:41**, prova minima: `0x89 = 960` e `0x8a = 240`, come previsto.
2. **12:31:15–12:31:17**, tutti i 51 parametri con il comando `03`: 51 risposte, nessun errore. Output originale con orari e SHA-256 dello script: [`output-letture-03-2026-12-28-123115.txt`](output-letture-03-2026-12-28-123115.txt).

**48 valori su 51 sono identici** alla tabella sopra, che conserva i valori della prima sessione. Cambiano tre canali ADC:

| Parametro | Prima sessione | Rilettura | Nota |
|---|---:|---:|---|
| `0x04c` | 248 | 249 | ADC canale 3, non identificato |
| `0x04d` | 106 | 117 | ADC canale 4; termistore sensore secondo lo studio esistente |
| `0x04e` | 105 | 115 | ADC canale 5, non identificato |

Sono misure analogiche e possono variare. Che `0x04e` sia un secondo sensore di temperatura è solo un'ipotesi, basata sulla variazione simile a `0x04d`; non è noto se un valore più alto indichi più caldo o più freddo.

Il comando `0d` non è stato riletto in questa prova: resta valida solo la verifica della prima sessione.
