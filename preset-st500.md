# Preset Custom RGB per Samsung ST500

Come impostarli: modalità **Program** → **▲** in basso → **>** → pennellino → **RGB** → regola → **OK**.
Ogni cursore ha il centro come punto neutro e circa 8 passi per lato.

| Look | R (rosso) | G (verde) | B (blu) | Tinta (Cb, Cr) | Stato |
|---|---|---|---|---|---|
| Anni '70 ambra | +4 (metà verso +) | centro | -4 (metà verso -) | (-11, +9) | **verificato** (SAM_3300) |
| Anni '70 leggero | +3 (poco meno di metà verso +) | centro | -3 (poco meno di metà verso -) | (-8, +7) | calcolato, da provare |
| Compatta anni 2000 | -1 (appena verso -) | centro | +2 (un quarto verso +) | (+5, -3) | calcolato, da provare |
| Pellicola sbiadita (solo tinta) | +1 (appena verso +) | centro | -2 (un quarto verso -) | (-5, +3) | calcolato, da provare |

Per tornare ai colori normali: pennellino → **NOR**.

Scartato: R +2, B -8 (-18, +7). La macchina lo riproduce esattamente, ma grigi e neri diventano verde oliva.

## Anni '70 completo

Verificato sulla macchina (scatti 3293-3298):
- con Custom RGB attivo la regolazione immagine è **bloccata**; con **NOR** funziona;
- contrasto -2 e saturazione -2: colori circa **27% meno saturi**, ombre molto più aperte (22 → 38, 47 → 73), luci più morbide (200 → 174); il nero pieno resta nero;
- **con il flash il bilanciamento del bianco non scalda**: né Cloudy (3298) né Custom Set misurato su `azzurri/forte.png` (3299) cambiano la tinta dei grigi. Probabilmente la macchina usa un bilanciamento fisso per il flash (ipotesi). Lasciare **AWB**.

### Con il flash, versione completa
1. **▲** → **>** → pennellino → **NOR**; bilanciamento **AWB**.
2. **▲** → **>** due volte → regolazione immagine → Contrasto **-2**, Saturazione **-2** → **OK**. Scattare.
3. In Riproduzione: modifica (rettangolo con la E) → pennellino → **RGB** → R +4, G centro, B -4 → **OK** (p. 75). Salva una copia a 2560×1920 (circa 5 MP) invece di 4000×3000. **Verificato**: SAM_3300, tinta esatta (-11, +9). Esempio: `risultato-anni70.jpg` (non incluso).
4. Grana facoltativa: modifica → effetti speciali → **Add Noise** (p. 76).

### Con il flash, versione rapida
Custom RGB "Anni '70 ambra" direttamente in scatto: calda subito, ma senza colori spenti né ombre aperte.

### Senza flash (da provare)
NOR, -2/-2 e Custom Set misurato su un azzurro: qui il calore potrebbe funzionare già nello scatto.

Anteprima: `confronto-misurato.jpg`, non inclusa (la colonna "azzurro forte" con il flash non si ottiene).
