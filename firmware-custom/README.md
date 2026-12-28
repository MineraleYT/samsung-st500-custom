# Firmware custom ST500

Base: ufficiale 1008241. **Versione attuale: 1.0.** È la 0.8 provata sulla macchina, stessi byte: cambia solo il numero, scelto per la prima versione pubblica. Le tappe 0.x sono la storia del lavoro.

> **Non installare 0.1 e 0.2: bloccano l'avvio.** La 0.1 è stata installata e tolta il 28 dicembre 2026 con il tasto di emergenza. Causa molto probabile: codice nuovo in una parte del firmware non ancora caricata. Dettagli in [aggiornamento.md](../analisi/studio/aggiornamento.md).

## Versioni corrette, una tappa per volta

Ognuna contiene le precedenti. Si installa solo con consenso, si prova, poi si passa alla successiva.

| Versione | Aggiunge | Blocchi diversi dall'ufficiale | Stato |
|---|---|--:|---|
| 0.3 | ISO 6400 nel menu | 3 | **Installata: l'utente conferma che funziona** |
| 0.4 | Flashback, Pellicola, Anni 2000 | 16 | **Installata: l'utente conferma che funziona** |
| 0.5 | Voce RAW Off/On nella barra di Program | 20 | **Installata: l'utente conferma che funziona** |
| 0.6 | RAW spostato in MENU > Fn; controllo USB senza `WDM.txt` | 22 | **Installata: RAW e controllo USB funzionano** |
| 0.7 | Velocità: RAW a blocchi, doppia ripresa solo oltre 1/2 s | 22 | **Provata in RAM tre volte: più veloce**, RAW separati e interi, foto scura con RAW corretta. **Installata il 28 dicembre 2026** (blocchi 8, 14, 16 riletti e uguali), **confermata dall'utente: funziona tutto** |
| **1.0** (prima 0.8) | Menu svelti: 8 pause fisse più corte, bip del fuoco senza attesa | 24 | Provata in RAM; collaudi e installazione simulata superati. **Installata il 29 dicembre 2026**, riletta due volte; l'utente conferma che è molto più veloce |
| manuale | 0.6 + Manuale (tempo e diaframma), messo da parte | 22 | Collaudi sul Mac superati, mai installata |

- Curve, tinte ed esposizione stanno ora nella parte 2, in due funzioni Samsung che nessuno chiama (`LscSetParameters`, `DrcProcessImageOld`).
- `costruisci.py` rifiuta un aggancio che porta a una parte forse non caricata.
- `collauda_avvio.py` esegue le funzioni di accensione senza le parti 3 e 4: l'ufficiale passa, 0.1 e 0.2 falliscono, 0.3–1.0 e `manuale` passano. **Non è un avvio completo.**

## RAW (0.5 e 0.6)

0.5: nella barra in basso di **Program**, seconda pagina. 0.6: in **MENU > Fn**, sotto Qualità, in tutti i modi foto; la barra torna quella di Samsung. Il salvataggio è quello di Samsung, già riuscito sulla macchina con il file `ipc_d`.

![Anteprima](anteprima-0.6.png)

*Icone e interfaccia originali © Samsung, riprodotte a scopo illustrativo; non coperte dalla licenza MIT. Vale anche per l'altra anteprima.*

- **On**: ogni foto salva la JPEG e un `RAW_nnnn.srw` nella stessa cartella, da 17 a 21 MB. **Off** è il valore di fabbrica.
- La scelta usa un'impostazione libera (`0x9E`), quindi dovrebbe restare dopo lo spegnimento e tornare Off con il ripristino.
- Vale per tutti i modi foto. Con la 0.5 si cambia solo da Program.
- Con meno di 40 MB liberi salva solo la JPEG, senza avvisare. Il contatore delle foto rimaste non conta i RAW.
- Lo scatto è più lento; nelle raffiche conviene Off.
- `ipc_d` sulla scheda continua a funzionare, anche con la voce su Off.
- Il `.srw` non ha intestazione: si converte sul Mac con [raw_st500.py](../analisi/studio/raw_st500.py).

## Manuale (immagine `manuale`, mai installata)

Tempo e diaframma. Il menu è provato **solo nell'emulatore**. Tempo e diaframma imposti via USB, in RAM, hanno funzionato sulla macchina ([prove](../analisi/studio/prove-usb.md)).

![Anteprima](anteprima-0.2.png)

In **Program**, il menu in basso comincia con due voci nuove, TIME e F:

| TIME | F | Risultato |
|---|---|---|
| Auto | Auto | Program normale, identico all'originale |
| Auto | scelto | Il diaframma resta fisso, il tempo si adatta |
| scelto | Auto | Il tempo è una preferenza: se la luce non basta o è troppa, la macchina lo cambia |
| scelto | scelto | **Manuale**: tempo e diaframma restano fissi |

- Tempi: 1/1000, 1/500, 1/250, 1/125, 1/60, 1/30, 1/15, 1/8, 1/4, 1/2, 1 secondo.
- Diaframmi: due, aperto e chiuso. L'obiettivo non ne ha altri; il numero cambia con lo zoom (F3.5 e F9.1 senza zoom).
- In Manuale ISO Auto vale 80 e la compensazione EV non ha effetto.
- Le scelte non si salvano: a ogni accensione si riparte da Auto.

## Dalla 0.1

| Funzione | Come si usa | Stato |
|---|---|---|
| Flashback, Pellicola, Anni 2000 | In fondo a Photo Style; i 10 originali restano | **Installati dalla 0.4.** Resta il limite di 12 caselle: Anni 2000 si vede solo con contrasto o saturazione regolati |
| ISO 6400 | Nona voce del menu ISO | **Installato dalla 0.3.** In RAM: voce visibile e selezionabile, foto a 6400 |
| Controllo USB senza `WDM.txt` | Menu USB su **Computer**, scheda inserita, accendere con ▶ e il cavo già collegato | **Provato sulla macchina con la 0.6** |

- Con USB su **Auto** e **Printer** il collegamento resta quello di Samsung. Collegando il cavo a macchina già accesa, **Computer** apre ancora il disco (dedotto dal codice).
- `WDM.txt` continua a valere. Con il controllo attivo la voce USB viene ignorata.
- I nomi degli stili occupano testi senza riferimenti (357, 359, 361) e lo spazio del 778. In cinese il terzo si chiama `Y2K`, per spazio.

## Prova della 0.1 sulla macchina, in RAM (28 dicembre 2026)

Caricata con `prova_ram.py`: 24 agganci riletti, ancora attivi dopo aver staccato e ricollegato il cavo. Foto in `local-research/prova-custom-0.1/`.

| Foto | ISO | Tempo | Flash | Note |
|---|--:|---|---|---|
| SAM_0043, 0044 | 6400, 3200 | 1/45 | Sì | |
| SAM_0045, 0046 | 3200, 6400 | 1/15, 1/30 | No | Stessa scena: tempo dimezzato, rumore molto più forte e ombre violacee |
| SAM_0047, 0048 | 400 | 1/6, 1/4 | No | Flashback (dedotto dai neri) e Pellicola (stile attivo riletto); mosse |

## File

| File | Compito |
|---|---|
| `costruisci.py` | Crea in `uscita/` la 1.0; con `--tutte` anche le tappe |
| `collauda_installa.py` | Prova l'installatore su una macchina finta: 17 prove, niente USB |
| `collauda_avvio.py` | `[IMMAGINE.bin …]`. Prova l'accensione con le parti 3 e 4 mancanti |
| `icone.py` | Disegna le icone nuove nello stile di Samsung |
| `collauda.py` | `[TAPPA]`, fino a 34 prove: file, testi, menu, RAW e USB nell'emulatore, a confronto con l'originale |
| `schermo.py` | `CARTELLA [TAPPA]`, fino a 16 prove con l'interfaccia vera: schermate, tocchi ed esposizione. **Non funziona nella copia pubblica**: usa codice decompilato non incluso |
| `prova_ram.py` | Carica la 0.7 **in RAM** (non la 1.0). Si collega davvero alla macchina, se c'è |
| `collauda_ram.py` | Prova il caricatore su una macchina finta |

## Mancano

- Prova del menu Manuale sulla macchina.
- Autoritratto e Guida nel menu dei modi.
- Tredicesima casella degli stili.
- Prima di ogni installazione: consenso esplicito. Il recupero è dimostrato solo su questa macchina e solo con il blocco 0 modificato.

## Velocità (installata con la 0.7)

- **Quick View** (`0x17`): 0, 500, 1000, 3000 ms (`809a2324`). `CaptureImageSingle` aspetta la fine dell'anteprima prima di continuare; con Off salta quell'attesa.
- **Scatti ravvicinati** (`SetAdvancedShotToShot` `8072852c`): solo con Quick View Off, e mai con dimensione 0, 1, 6, 7. **Dedotto**: 4000×3000, 3984×2656, 1920×1080, 1024×768. Motivo non noto, forse la memoria: non forzarli.
- **RAW** (`IPC_RawSave` `802042c8`): scrive il file una riga per volta, migliaia di chiamate. Si può raggruppare solo se le righe sono contigue in memoria: da misurare.
- **Tocco**: letto ogni 10 ms, servono due letture vicine. Non è lì il ritardo dei menu.
- `misura_tempi.py`: cronometra gli scatti via USB. La prima versione accendeva Quick View in RAM: lo scatto è rimasto in attesa (stato interfaccia 1) fino allo spegnimento. Ora non lo tocca.

Misure sulla macchina (0.6, 4000×3000, Quick View Off, stanza poco illuminata), dati in `local-research/tempi-*.json`:

| Tratto | Tempo |
|---|--:|
| Mezza corsa: fuoco | 0,35 s |
| Mezza corsa: attesa della fine del bip AF (`AF_SetAFSoundBeep`, impostazione `0x1E`) | 0,25 s |
| Scatto a fondo → macchina pronta | 1,9–2,0 s |
| di cui prima ripresa | 0,82 s |
| di cui seconda ripresa al buio (modo `53`) | 0,82 s |
| Con RAW: attesa in più al fuoco successivo | 3 s |

- La seconda ripresa parte in `AeSetNoiseSubtractionFlag` `801c27dc` con tempi più lunghi di 1/4 s (`TV_FRAME_SUB` = 32). Nella prova Tv era 30.
- **0.7**: `801c2834` porta la soglia a 1/2 s; `802043a0` porta a un ciclo che scrive 64 righe per volta (settori interi). Se le righe non sono contigue resta il metodo di prima. Sulla macchina il tempo è sceso, quindi i blocchi funzionano (**dedotto**); i RAW controllati dopo sono separati e interi (sotto).
- `prova_velocita.py` scrive la 0.7 solo in RAM sopra la 0.6.
- Ritardo dei menu: vedi "Menu svelti".

Prova della 0.7 in RAM, stessa luce (Tv 29 contro 30), 9 scatti senza errori:

| Tratto | 0.6 | 0.7 |
|---|--:|--:|
| Scatto a fondo → pronta | 1,9–2,0 s | 1,0–1,1 s |
| Due foto di fila senza RAW, dalla prima mezza corsa | 5,6–5,7 s | 3,7–3,8 s |
| Due foto di fila con RAW | 8,4–8,6 s | 5,1 s |

Con il RAW l'attesa si è spostata dal fuoco allo scatto della seconda foto (2,7 s).

Trovato dopo la prova, copiando le foto via USB (`scarica_usb.py`):

- **Difetto**: con due foto di fila i due RAW finivano nello stesso file (`RAW_0089` e `RAW_0091`, 42.041.120 byte = 2 × 21.020.560). Il numero viene da `ConfigGet(6)`+1, aggiornato solo a salvataggio finito. Nelle quattro foto della 0.6 non è successo perché erano più lente; con buona luce **può succedere anche lì** (dedotto).
- **Correzione**: se il file esiste si passa al numero dopo. Provata sulla macchina in RAM: 4 foto, 4 RAW separati da 21.020.560 byte.
- **Secondo difetto**: con RAW acceso la prima foto di ogni coppia usciva scura e contrastata (media 110–116 invece di 141–147), a parità di esposizione e con RAW quasi uguali. Nelle foto con RAW della 0.6 non si vede, in quella luce.
- Causa **dedotta** dal codice: `HceCaptureDramManipulation` carica curva e colori della foto, poi `IPC_Setting` salva il RAW. Intanto l'anteprima riparte e `AwbStart` → `AwbPhotoStyler` ricarica curva e colori suoi, anche per la foto (modo `50`).
- **Correzione**: `80204564` porta a un pezzo che salva il RAW e poi richiama `AwbISOColorReproduction` e `AeSetGammaCapture`. Provata sulla macchina in RAM (foto 102–110): media 131–133 con e senza RAW, prima foto delle coppie compresa.
- Resta una differenza piccola: la 110 (seconda di una coppia con RAW) ha media 137 con RAW uguale. Il guadagno scritto in coda al RAW è 165/128, il massimo della correzione automatica di Samsung (`AePostProcess` `801eb2c4`), contro 147–148/128 delle altre: circa 1/6 di stop. **Dedotto**: la misura dell'anteprima non era ancora assestata.
- Installazione simulata su 0.6: blocchi 8, 14, 16; casi di errore compresi, blocco 0 intatto.
- Puntini luminosi: 4 JPEG della 0.7 a 1/4 s, ISO 400: nessun puntino fisso nelle zone lisce. Tempi vicini a 1/2 s non provati.
- La macchina si è spenta da sola durante la copia. Causa non verificata.
- L'immagine `manuale` (prima chiamata 0.8) è la 0.6 più il Manuale: lo spazio di avvio non basta per tenerlo insieme alla 0.7.

## Menu svelti (1.0, prima 0.8)

Misure con `misura_menu.py` (dito simulato, tutto in RAM), 28–29 dicembre 2026. "1.0" = valori di 9 giri.

| Passaggio | 0.7 | 1.0 |
|---|--:|--:|
| Program → MENU | 0,56 s | 0,36–0,40 s |
| MENU → Program | 0,68 s | 0,25–0,27 s |
| Program → foto | 0,72 s | 0,49–0,56 s |
| Foto → Program | 0,87 s | 0,48 s |
| Foto successiva / precedente | 0,47 / 0,51 s | 0,20 / 0,24 s |
| Mezza corsa: fuoco pronto | 0,71 s | 0,51 s |

- Pagine e schede dentro MENU: 55–90 ms già prima, non toccate. Il disegno è veloce; il ritardo era nelle pause fisse ai cambi di modo.
- Pause e indirizzi: `PAUSE` in `costruisci.py`. Le attese di conferma (`HCE_WaitForMsg`, `HCE_WaitForCoachMode`) restano tutte.
- Bip del fuoco: `80728518`, secondo parametro di `8071ea18` da 1 (aspetta la fine) a 0. È una scelta già prevista da Samsung.
- Prove in RAM: 48 passaggi di fila senza errori, schermate di Program e MENU identiche; 4 scatti normali e 4 a fondo diretto riusciti (di questi, 2 e 4 col bip libero). L'utente ha provato i menu a mano: tutto funziona. Il suono del bip è da ascoltare.
- Non misurati: ritorno da ISO/EV con le pause corte, video, scene.
- Scatto: dal tasto a fondo alla posa circa 30 ms; il resto è posa e lettura del sensore (circa 0,41 s per ripresa a 1/4 s). Non accorciato.
- Non toccati: pause di accensione dello schermo, dell'obiettivo e dello stabilizzatore (servono all'hardware) e la frequenza del processore.
- Installazione simulata su 0.7: blocchi 27, 59, 60, 63; casi di errore compresi, blocco 0 intatto.

## Idee per le prossime versioni (solo lettura del codice, niente provato)

- Bracketing più ampio: tre numeri, vedi `analisi/studio/esposizione.md` §5.
- Video oltre 20 minuti: limite di 1200 s in `CaptureVideoClip`, confronto a `80727cbc` e valore a `80727cdc`. Resta il limite di 4 GB. Riscaldamento non noto.
- Modi nascosti Autoritratto (`13`) e Guida (`17`): completi ma quasi uguali a Program. Registratore vocale (`19`): già raggiungibile da Voice > Record (dedotto).
