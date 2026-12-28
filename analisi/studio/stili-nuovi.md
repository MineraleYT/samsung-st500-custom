# Tre stili nuovi nel menu, senza toccare gli originali

Script: [stili_nuovi.py](prove-usb/stili_nuovi.py). Questa pagina descrive la versione in RAM; dalla 0.4 gli stili sono **nel [firmware custom](../../firmware-custom/README.md)**, dove curve e codice di esposizione stanno in altre funzioni. Collaudato in un emulatore MIPS con il codice del firmware. **Caricato sulla macchina il 28 dicembre 2026**: 18 ganci riletti, stile 10 selezionato dal menu. Foto controllate, vedi sotto.

| N. | Nome | Tinta Cb/Cr | Curva |
|--:|---|---|---|
| 10 | Flashback | −6 / +2 | Neri a 0,185, medi più chiari |
| 11 | Pellicola | 0 / +3 | Neri a 0,125, più contrasto |
| 12 | Anni 2000 | +5 / −3 | Normale |


**Uso quotidiano**: doppio clic su [carica-stili.command](../../carica-stili.command) nella cartella del progetto. Aspetta la macchina, carica gli stili con lo stesso codice, li rilegge e avvisa quando si può staccare il cavo ([carica_stili.py](prove-usb/carica_stili.py)). Va ripetuto a ogni accensione. Servono `WDM.txt` sulla scheda, `prepara.py` già eseguito, `pyusb` e `libusb`. Con il custom dalla 0.4 in poi non serve: gli stili ci sono già.

## Come funziona

- La struttura del menu (`ui_make_menu_data_level2` `80765d58`, caso `0x15`) ha 15 posti; gli stili ne usano 10.
- Nomi e icone passano da puntatori (`809a5f4c`, `809a6b84`): ora puntano a tabelle più lunghe.
- Codice, curve e tabelle stanno in `MultiLangaugaeSetEng` (`80791f80`, 25 KB), chiamata solo dal test delle lingue di fabbrica. Occupati circa 7 KB.
- Ogni gancio cambia una sola parola:

| Indirizzo | Funzione | Effetto |
|---|---|---|
| `801bead8` | `SetIPUnGamma` | Indice di curva a 16 bit: può stare fuori dalla tabella |
| `801bcf64` | `AeSetGammaCapture` | Curva della foto |
| `801bd000` | `AeSetPhotoStylerGamma` | Curva di anteprima e video |
| `801e3f78` | `AwbPhotoStyler` | Tinta |
| `807673ec` | menu, livello 2 | Aggiunge le voci 11–13 |
| `80761620` | `OSD_Get_Data_ColorStyle` | Limite da 10 a 13 |
| `8079c804`, `8079c990`, `8079ce10` | `OsdSwSystemStateDraw` | Icona di Retrò sullo schermo di scatto |
| `80060860` | voce `8a` | Massimo da 9 a 12 |

## Da sapere

- Allo spegnimento può restare salvato lo stile 10–12. Il firmware originale lo considera fuori limite e torna a Normale (dedotto dal codice).
- Non cambiare lingua con la modifica attiva: i nomi stanno fuori dalla memoria che il firmware libera.
- La saturazione dei nuovi stili è quella dello stile Normale.

## Limite trovato sulla macchina: 12 caselle

La struttura contiene 13 voci, ma `ui_osd_level2_menu_draw` `8077972c` e il tocco (`ui_osd_level2_touch_push` `80775074`) gestiscono 12 caselle. Con contrasto e saturazione al centro la tredicesima, Anni 2000, resta fuori.

`ui_osd_level2_get_item_id` `80778fb0` legge un numero di partenza (struttura +8): il menu può quindi mostrare le voci da un punto diverso. Per gli stili nessuno lo cambia. Strada possibile: una casella "Altri" che lo sposta. Non fatto.

## Foto di prova via USB (28 dicembre 2026)

Script [serie_stili.py](prove-usb/serie_stili.py): imposta lo stile (voce `8a` e `sSysSet+0xdc`), rientra in Program, scatta, aspetta la fine del salvataggio e scarica. SAM_0037–0041, stessa scena in interno.

| Stile | Nero (1° percentile) | Mediana | Bianco (99°) |
|---|--:|--:|--:|
| Normal | 10 | 70 | 210 |
| Flashback | 52 | 107 | 224 |
| Pellicola | 37 | 93 | 217 |
| Anni 2000 | 10 | 71 | 209 |
| Retro originale | 10 | 71 | 230 |

SAM_0042 (Normal, ultima) ha una luce diversa: non è confrontabile. Da provare: esterni, pelle, cielo, video.
