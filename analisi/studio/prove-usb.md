# Prove via USB sulla macchina (28 dicembre 2026)

Le prove di questa tabella sono tutte in memoria temporanea, firmware 1008241. **Provato** vuol dire controllato su una foto scaricata.

| Prova | Come | Risultato |
|---|---|---|
| Uscire dal modo computer | `fa`: parola `0x01000000 + modo` a `80006ff4`, poi messaggio `5700` con `0c` | Provato: obiettivo aperto, anteprima attiva, USB ancora vivo |
| Scatto | messaggio `5700` con `08`, `00`, `0c` | Provato |
| Scaricamento | `b3`, `b9`, `93`; `b2` sceglie un'altra foto | Provato |
| Tinta | coppia 0 a `801fea3c` = +40/−20 | Provato: foto blu |
| Look anni '70 | curva 0 a `801d6b04`, coppia 0 = −11/+9, matrici 0, 3, 7–10 meno sature | Provato (SAM_0005 normale, SAM_0006 look) |
| ISO 6400 | `sSysSet+0x8a` (`80006b1a`) = 8 | Provato: i dati della foto dicono 6400 |
| Modi nascosti | modo `13` Autoritratto e `17` Guida | Provato: entrano e scattano |
| Manuale | scena 18 a `801dafe4`; tempo `sSysSet+0x28`, diaframma `sSysSet+0xac` | Provato: 1/15, 1/125, 1/2 s; f/3,5 e f/9,1 |
| "ISO 3200" → "ISO 6400" nel menu | puntatori ai testi 86 e 719, casella 7 della tabella a `800815e0` | Superato: ISO 6400 è nel menu dalla 0.3 |

Note:

- Il primo scatto dopo il passaggio dal modo computer è uscito nero 2 volte su 2. Causa non nota: buttarlo.
- Allo spegnimento curva e tabelle dei colori sono tornate originali: verificato.
- La macchina ha smesso di rispondere una volta, dopo alcuni minuti senza comandi. Causa non nota.
- L'effetto sullo schermo non è stato verificato: dal computer si vedono solo le foto.

Script: [prove-usb/](prove-usb/README.md). **Attenzione: cinque scrivono nella memoria permanente**, vedi l'elenco. Le prove successive sono in [aggiornamento.md](aggiornamento.md).
