# Stili e colore

[Inizio](README.md) · [Bianco e colore](bianco/README.md) · [Resa immagine](resa/README.md)

Come il Photo Styler costruisce i suoi stili. Valori letti dalle tabelle del firmware; contrasto −2, saturazione −2 e tinta RGB concordano con le misure già fatte sulle foto. Approfondimento e proposta anni '70: [studio colore](../analisi/studio/colore.md).

## Cosa cambia ogni stile

[`SetPhotoStylePicker`](camera/funzioni-03.md) salva lo stile nella voce di configurazione `0x8a`. Per ogni stile tranne il 9 riporta RGB al centro (8/8/8), la saturazione al livello 2 e l'effetto a 0. Poi [`AwbPhotoStyler`](bianco/funzioni-01.md) applica curva, matrice, spostamento e rinforzo.

| N. | Stile (nome dedotto) | Curva foto | Curva anteprima e video | Matrice | Spostamento Cb / Cr | Saturazione | Altro |
|--:|---|--:|--:|---|---|--:|---|
| 0 | Normale | 0 | 8 | Normale | 0 / 0 | — |  |
| 1 | Morbido | 3 | 9 | Normale | 0 / 0 | −1 |  |
| 2 | Vivace | 0 | 8 | Normale | 0 / 0 | +2 |  |
| 3 | Foresta | 3 | 9 | Normale | -3 / -3 | +1 | Rinforzo dei colori "Forest" |
| 4 | Retrò | 3 | 9 | Normale | -9 / 14 | −2 |  |
| 5 | Freddo | 0 | 8 | Normale | 12 / 0 | 0 |  |
| 6 | Calmo | 0 | 8 | Normale | 0 / 0 | −1 | Rinforzo dei colori "Calm" |
| 7 | Classico (bianco e nero) | 4 | 10 | Bianco e nero | 0 / 0 | 0 |  |
| 8 | Negativo | 0 | 8 | Negativo | 0 / 0 | — | Contrasto forzato a 5 |
| 9 | RGB personalizzato | 0 | 8 | Normale | 0 / 0 | — |  |

I nomi sono abbinati in base all'ordine dei testi interni e al comportamento. Retrò si chiama "Sepia", Classico "Black & White". Lo stile Morbido dimezza la nitidezza; `IPC_forPhotoStyler_Soft` è vuota. I rinforzi dei colori, compreso quello dello stile Normale, si spengono da ISO 400 circa.

[`AeSetPhotoStylerGamma`](esposizione/funzioni-02.md) carica le curve 8, 9 e 10, che servono ad anteprima e video. A ogni scatto [`AeSetGammaCapture`](esposizione/funzioni-02.md) carica invece **0, 3 o 4**, e in Beauty Shot 5, 6 o 7. Cambiare solo 8, 9 e 10 non cambia le foto.

Il contrasto scelto prima dello stile resta attivo, tranne con Negativo. Con il flash, i preset del bianco e il Custom Set vengono ignorati; tinta e stile funzionano.

## I cursori RGB

I tre cursori non cambiano la luminosità: diventano soltanto uno spostamento di tinta uguale in tutta la foto. Con R, G e B misurati come distanza dal centro:

- ΔCb = −((44·R + 85·G − 128·B + 32) / 64)
- ΔCr = (128·R − 108·G − 21·B + 32) / 64

Uno scatto di R vale quindi circa −0,7 Cb e +2 Cr. Uno stile predefinito può arrivare dove i cursori non arrivano perché cambia anche curva e rinforzo dei colori.

## Matrici da RGB a YCbCr

Tabella `awbsColorConversion`, valori divisi per 512.

| N. | Uso | Y | Cb | Cr | Indirizzo |
|--:|---|---|---|---|---|
| 0 | Normale | 154, 300, 58 | -111, -210, 321 | 340, -280, -60 | `801feb08` |
| 1 | Bianco e nero | 154, 300, 58 | 0, 0, 0 | 0, 0, 0 | `801febbc` |
| 2 | Negativo | 154, 300, 58 | 111, 210, -321 | -340, 280, 60 | `801fea68` |
| 3 | Foto con flash | 154, 300, 58 | -111, -210, 321 | 340, -280, -60 | `801feacc` |
| 4 | Video | 154, 300, 58 | -111, -210, 321 | 340, -280, -60 | `801feae0` |
| 5 | Anteprima | 154, 300, 58 | -111, -210, 321 | 340, -280, -60 | `801feaf4` |
| 6 | Uso non trovato | 154, 300, 58 | -111, -210, 321 | 340, -280, -60 | `801feab8` |
| 7 | Foto, ISO 400 circa | 154, 300, 58 | -111, -210, 321 | 340, -280, -60 | `801feaa4` |
| 8 | Foto, ISO 800 circa | 154, 300, 58 | -111, -210, 321 | 340, -280, -60 | `801fea90` |
| 9 | Foto, ISO 1600 e oltre | 154, 300, 58 | -111, -210, 321 | 340, -280, -60 | `801fea7c` |
| 10 | Foto, cartella colori ("Fnac") | 154, 300, 58 | -111, -210, 321 | 340, -280, -60 | `801fea54` |

Le matrici a colori sono uguali. Per cambiare tutte le foto servono la 0, 3, 7, 8, 9 e 10.

## Curve di tono

`ulCapGamma`, indirizzo `801d6b04`, contiene 14 curve da 256 parole (1024 byte ciascuna). Ingresso e uscita vanno da 0 a 4095.

Ogni parola contiene il valore di uscita (bit 13 e superiori) e la pendenza (13 bit bassi, divisa per 256, per ogni unità d'ingresso). L'ordine in memoria non è quello della curva:

| Ingresso | Passo | Posizioni nella tabella |
|---|--:|---|
| 0–15 | 1 | 0–15 |
| 16–127 | 4 | 132–159 |
| 128–511 | 8 | 16–63 |
| 512–2047 | 16 | 160–255 |
| 2048–4095 | 32 | 64–127 |

Le posizioni 128–131 non sono usate. Lo schema viene da [`AppConvertGammaLut`](piattaforma/funzioni-04.md). Le curve lette così risultano continue nei punti di giunzione.

Uscita per alcuni valori d'ingresso:

| Curva | 32 | 64 | 128 | 256 | 512 | 1024 | 2048 | 3072 | 4095 | Usata da |
|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|---|
| 0 | 94 | 296 | 648 | 1202 | 1955 | 2770 | 3600 | 3939 | 4095 | Foto: Normale, Vivace, Freddo, Calmo, Negativo, RGB |
| 1 | 76 | 255 | 594 | 1152 | 1955 | 2837 | 3615 | 3939 | 4095 |  |
| 2 | 42 | 163 | 524 | 1124 | 1955 | 2837 | 3615 | 3939 | 4095 |  |
| 3 | 100 | 304 | 640 | 1216 | 2112 | 3248 | 3840 | 4016 | 4082 | Foto: Morbido, Foresta, Retrò |
| 4 | 61 | 192 | 448 | 944 | 1968 | 3440 | 3968 | 4048 | 4080 | Foto: Classico |
| 5 | 95 | 300 | 650 | 1262 | 2129 | 3005 | 3676 | 3954 | 4095 | Foto: Beauty Shot |
| 6 | 95 | 300 | 651 | 1324 | 2225 | 3096 | 3723 | 3986 | 4095 | Foto: Beauty Shot |
| 7 | 95 | 300 | 651 | 1370 | 2334 | 3173 | 3787 | 4033 | 4095 | Foto: Beauty Shot |
| 8 | 41 | 184 | 460 | 903 | 1574 | 2408 | 3412 | 3916 | 4095 | Anteprima e video, come 0 |
| 9 | 38 | 179 | 439 | 913 | 1628 | 2757 | 3720 | 3999 | 4095 | Anteprima e video, come 3 |
| 10 | 23 | 110 | 292 | 661 | 1396 | 2813 | 3896 | 4048 | 4095 | Anteprima e video, come 4 |
| 11 | 41 | 186 | 461 | 948 | 1714 | 2551 | 3470 | 3931 | 4094 |  |
| 12 | 41 | 186 | 462 | 995 | 1791 | 2628 | 3514 | 3963 | 4095 |  |
| 13 | 41 | 186 | 462 | 1029 | 1879 | 2693 | 3574 | 4009 | 4095 |  |

## Vie per un look personalizzato

| Via | Cosa cambia | Rischio | Stato |
|---|---|---|---|
| Menu della macchina | Tinta, saturazione, contrasto, nitidezza | Nessuno | Disponibile ora |
| [Controllo USB](controllo-remoto-usb.md), scrittura in memoria | Curva, matrice, spostamento; sparisce allo spegnimento | Medio | Provato |
| Firmware modificato | Tutto, in modo permanente | Alto: può rendere inutilizzabile la macchina | Installato su una sola macchina |

Per un look anni '70 basta partire dai menu: contrasto −2, poi Retrò. Per valori su misura le tabelle sono la curva 3 (foto, `801d7704`), la curva 9 (anteprima e video) e la voce 4 di `awbCbCrOffset` (`801fea4c`: due valori a 16 bit, Cb e Cr). La saturazione di Retrò è già −2. Le curve 3 e 9 valgono anche per Morbido e Foresta.
