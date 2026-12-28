# Wiki del firmware ST500 1008241

Mappa delle **21.669 funzioni** con nome presenti nel firmware globale della Samsung ST500. È ricavata leggendo il codice: le prove sulla macchina sono negli [studi](../analisi/studio/prove-usb.md) e in [firmware-custom](../firmware-custom/README.md).

## Da dove partire

- [Architettura](architettura.md): strati, accensione, percorso di uno scatto, thread
- [File sulla scheda](file-su-scheda.md): i file che il firmware cerca, compreso quello del RAW
- [USB e PTP](usb-ptp.md): i comandi accettati dal computer
- [Controllo remoto USB](controllo-remoto-usb.md): il protocollo nascosto, provato anche per scatto e scrittura in RAM
- [Stili e colore](stili-colore.md): curve, matrici e valori del Photo Styler
- [Modi della macchina](modi.md): modi e combinazioni di tasti da evitare
- [Aggiornamento](aggiornamento.md): come viene scritto il firmware
- [Comandi monitor](comandi-monitor.md): la riga di comando interna
- [Parametri](parametri.md) e [messaggi interni](messaggi.md)
- [Risorse](risorse.md) e [codice ausiliario](codice-ausiliario.md)
- [Voci di configurazione](configurazione.md): chi legge e scrive ogni impostazione
- [Indice alfabetico](indice/README.md): per trovare una funzione dal nome
- [funzioni.csv](funzioni.csv): tutto in tabella, con gli elenchi completi delle chiamate

Per personalizzare la resa: [Resa immagine](resa/README.md), [Bianco e colore](bianco/README.md), [Esposizione](esposizione/README.md). Le conclusioni pratiche sono nelle [note](../firmware-note.md).

## Studi approfonditi

- [Prove via USB sulla macchina](../analisi/studio/prove-usb.md): cosa funziona davvero
- [Colore, bianco e RAW](../analisi/studio/colore.md)
- [Esposizione e flash](../analisi/studio/esposizione.md)
- [Ottica e hardware](../analisi/studio/ottica-hardware.md)
- [Interfaccia e menu](../analisi/studio/interfaccia.md)
- [Messaggi e parametri](../analisi/studio/messaggi-parametri.md)
- [USB, tutti i comandi](../analisi/studio/usb.md)
- [Avvio, aggiornamento e recupero](../analisi/studio/aggiornamento.md)
- [Taratura e configurazione](../analisi/studio/configurazione.md)

## Aree

| Area | Funzioni | Codice |
|---|--:|--:|
| [Avvio e accensione](avvio/README.md) | 149 | 27 KB |
| [Sistema operativo e hardware](sistema/README.md) | 916 | 217 KB |
| [Logica della fotocamera](camera/README.md) | 783 | 80 KB |
| [Modi di scatto](modi/README.md) | 368 | 51 KB |
| [Tasti, tocco, movimento e vibrazione](comandi/README.md) | 782 | 189 KB |
| [Menu e schermate](interfaccia/README.md) | 1.848 | 461 KB |
| [Schermi e disegno](display/README.md) | 539 | 199 KB |
| [Sensore](sensore/README.md) | 308 | 102 KB |
| [Stabilizzatore ottico e zoom](ottica/README.md) | 132 | 29 KB |
| [Autofocus](fuoco/README.md) | 473 | 117 KB |
| [Esposizione automatica](esposizione/README.md) | 771 | 136 KB |
| [Bilanciamento del bianco e colore](bianco/README.md) | 228 | 66 KB |
| [Scene, inseguimento e stabilizzazione digitale](scene/README.md) | 257 | 47 KB |
| [Volti](volti/README.md) | 945 | 314 KB |
| [Resa immagine (IPC)](resa/README.md) | 186 | 42 KB |
| [Pipeline immagine](immagine/README.md) | 588 | 305 KB |
| [Scatto e salvataggio](scatto/README.md) | 384 | 188 KB |
| [Video](video/README.md) | 1.968 | 589 KB |
| [Audio](audio/README.md) | 621 | 215 KB |
| [Riproduzione e modifica foto](riproduzione/README.md) | 922 | 151 KB |
| [Database degli album](album/README.md) | 2.902 | 703 KB |
| [File e memorie](file/README.md) | 371 | 159 KB |
| [USB, PTP e stampa](usb/README.md) | 1.178 | 233 KB |
| [Servizi della piattaforma Zoran](piattaforma/README.md) | 1.509 | 354 KB |
| [Monitor di debug](monitor/README.md) | 369 | 95 KB |
| [Fabbrica, taratura e registro](fabbrica/README.md) | 409 | 143 KB |
| [Aggiornamento del firmware](aggiornamento/README.md) | 70 | 57 KB |
| [Librerie generiche](librerie/README.md) | 1.693 | 515 KB |
| **Totale** | **21.669** | **5.796 KB** |

## Come leggere le tabelle

- **Cosa si vede nel codice** contiene solo fatti: dati usati, testi citati, e il comportamento delle funzioni più semplici (4.704), ricavato dalle istruzioni. Le poche funzioni studiate a mano hanno una descrizione vera. Per le altre il nome è l'indizio principale, ma un nome può ingannare.
- **Chiama** e **Chiamata da** mostrano i primi cinque nomi; `+N` indica quanti ne mancano. Gli elenchi completi sono nel CSV. "Via puntatore" vuol dire che l'indirizzo viene preso, non necessariamente eseguito.
- **File certo**: il file sorgente è citato nel codice (4.424 funzioni). **Dedotto**: area assegnata da posizione e nome (17.245 funzioni), quindi qualche assegnazione può essere sbagliata.

## Limiti

- **Funzioni senza riferimenti noti:** 2.961 hanno "—" in *Chiamata da*. Possono essere inutilizzate, oppure chiamate in un modo che l'analisi non vede.
- **Dimensioni:** 21.138 sono esatte, prese dalle tabelle del compilatore; 531 sono stimate.
- **Codice fuori dal totale:** caricatore (952 funzioni riconosciute su 975) e coprocessore audio (61) sono in [Codice ausiliario](codice-ausiliario.md).
- **Contenuto delle funzioni:** tutte hanno nome, posizione e collegamenti, ma solo una piccola parte è stata letta e capita a fondo. Il [codice ricostruito](../analisi/README.md) non è incluso nella copia pubblica.
- Le funzioni inserite dal compilatore dentro altre non compaiono come voci separate.
- Gli indirizzi valgono **solo per la versione 1008241 globale**.
