# Disco delle risorse

[Inizio](README.md)

Dentro il firmware, alla posizione `0xa44840`, c'è un piccolo disco FAT16 chiamato `RESOURCE_A`, che la macchina vede come `a:`. Contiene 67 file. Le descrizioni vengono dal nome e, dove indicato nella wiki, dal contenuto.

Copia dei file: `analisi/risorse/`, non inclusa nella copia pubblica (file Samsung).

| File | Byte | Contenuto |
|---|--:|---|
| `ADC.BIN` | 3.586 | Convertitore del sensore |
| `AE.BIN` | 190 | Esposizione |
| `AF.BIN` | 72 | Messa a fuoco |
| `AGC.BIN` | 1.049 | Amplificazione del segnale |
| `AGCCFG.BIN` | 13 | Amplificazione del segnale |
| `AVIMODELSTR.BIN` | 16 | Testi inseriti nei video |
| `AVISTRLSTR.BIN` | 38 | Testi inseriti nei video |
| `AVISTRNSTR.BIN` | 24 | Testi inseriti nei video |
| `AWBCFG.BIN` | 54 | Bilanciamento del bianco |
| `AWBSETTINGS.BIN` | 24 | Bilanciamento del bianco |
| `B.BIN` | 4.592 | Microcodice video (dal nome) |
| `COPMASKING.BIN` | 7.082 | Programma del coprocessore per l'audio AAC (vedi [Codice ausiliario](codice-ausiliario.md)) |
| `COPNMRLOOP1.BIN` | 7.413 | Programma del coprocessore per l'audio AAC (vedi [Codice ausiliario](codice-ausiliario.md)) |
| `COPQTTABLE.BIN` | 6.277 | Programma del coprocessore per l'audio AAC (vedi [Codice ausiliario](codice-ausiliario.md)) |
| `COPTRANSFORM.BIN` | 5.282 | Programma del coprocessore per l'audio AAC (vedi [Codice ausiliario](codice-ausiliario.md)) |
| `CTLUT1.BIN` | 7.844 | Bilanciamento del bianco |
| `DLUT.BIN` | 64 | Curva o tabella per lo schermo o la luminanza (dal nome) |
| `EPS_GCP0.BIN` | 124 | Tabella di ridimensionamento (dal nome) |
| `EPS_XSCL.BIN` | 64 | Tabella di ridimensionamento (dal nome) |
| `GAMMADDE1.BIN` | 256 | Curva o tabella per lo schermo o la luminanza (dal nome) |
| `GPP.BIN` | 4.252 | Microcodice del processore ausiliario |
| `H264BCODEC10.BIN` | 16.384 | Microcodice del codificatore video |
| `H264BSHUTTLECODE.BIN` | 16.384 | Microcodice del codificatore video |
| `H264BVOCODEC10.BIN` | 16.384 | Microcodice del codificatore video |
| `H264GPPCABACC10.BIN` | 16.384 | Microcodice del codificatore video |
| `H264GPPCABACSHUTTLECODE.BIN` | 16.384 | Microcodice del codificatore video |
| `H264ICODEC10.BIN` | 16.384 | Microcodice del codificatore video |
| `H264ISHUTTLECODE.BIN` | 16.384 | Microcodice del codificatore video |
| `H264IVOCODEC10.BIN` | 16.384 | Microcodice del codificatore video |
| `H264PCODEC10.BIN` | 16.384 | Microcodice del codificatore video |
| `H264PSHUTTLECODE.BIN` | 16.384 | Microcodice del codificatore video |
| `H264PV0CODEC10.BIN` | 16.384 | Microcodice del codificatore video |
| `H264VLDCODEC10.BIN` | 2.352 | Microcodice del codificatore video |
| `I.BIN` | 928 | Microcodice video (dal nome) |
| `LCLUT0.BIN` | 1.028 | Tabella di correzione, dal nome per lo schermo |
| `LCLUT1.BIN` | 1.028 | Tabella di correzione, dal nome per lo schermo |
| `LCLUT2.BIN` | 1.028 | Tabella di correzione, dal nome per lo schermo |
| `LCLUT3.BIN` | 1.028 | Tabella di correzione, dal nome per lo schermo |
| `LCLUT4.BIN` | 1.028 | Tabella di correzione, dal nome per lo schermo |
| `LCLUT5.BIN` | 1.028 | Tabella di correzione, dal nome per lo schermo |
| `MAIN.SORT.TXT` | 1.182.141 | Elenco dei simboli del firmware: è da qui che vengono i nomi della wiki |
| `MEDIAFORMAT.BIN` | 67 | Nomi scritti formattando una memoria |
| `MPG1BCODEC10.BIN` | 16.384 | Microcodice del codificatore video |
| `MPG1GPPCODEC10.BIN` | 16.384 | Microcodice del codificatore video |
| `MPG1ICODEC10.BIN` | 16.384 | Microcodice del codificatore video |
| `MPG1PCODEC10.BIN` | 16.384 | Microcodice del codificatore video |
| `MPG1VLCECODEMEMORYC10.BIN` | 2.372 | Microcodice del codificatore video |
| `MPG1VLDCODEMEMORYC10.BIN` | 2.116 | Microcodice del codificatore video |
| `MPG4BCODEC10.BIN` | 16.384 | Microcodice del codificatore video |
| `MPG4GPPCODEC10.BIN` | 16.384 | Microcodice del codificatore video |
| `MPG4ICODEC10.BIN` | 16.384 | Microcodice del codificatore video |
| `MPG4ISHUTTLECODEC10.BIN` | 16.384 | Microcodice del codificatore video |
| `MPG4PCODEC10.BIN` | 16.384 | Microcodice del codificatore video |
| `MPG4PSHUTTLECODEC10.BIN` | 16.384 | Microcodice del codificatore video |
| `MPG4VLCECODEMEMORYC10.BIN` | 3.380 | Microcodice del codificatore video |
| `MPG4VLDCODEMEMORYC10.BIN` | 1.944 | Microcodice del codificatore video |
| `P.BIN` | 3.320 | Microcodice video (dal nome) |
| `PW_RES.BIN` | 3.582.640 | Grafica dei menu Planetweb: 1388 immagini e 895 testi in 26 lingue, [decodificati](../analisi/studio/interfaccia.md) |
| `TG.BIN` | 2.574 | Temporizzazione del sensore |
| `TGCFG.BIN` | 12 | Temporizzazione del sensore |
| `USBDEVDESC.BIN` | 6 | VID e classe USB |
| `USBMODEDESC.BIN` | 60 | PID per ogni modalità USB |
| `USBMSINQSTR.BIN` | 28 | Testi USB |
| `USBSTRINGS.BIN` | 62 | Testi USB |
| `VIDSIZE.BIN` | 2 | Dimensione video, vuota |
| `WAVEXIF.BIN` | 44 | Testi inseriti nei file audio |
| `YLUT.BIN` | 64 | Curva o tabella per lo schermo o la luminanza (dal nome) |

## Unità

[`AppResourceGetPath`](piattaforma/funzioni-03.md) riconosce queste lettere: `A:` risorse, `B:` `C:` `S:` partizioni interne, `I:` memoria in uso, `R:` `E:` `D:` altre unità. La taratura della singola macchina sta in `C:` e **non è contenuta nel firmware**.
