# Custom RGB presets for the Samsung ST500

Color settings that need no firmware changes.

To set one: **Program** mode → **▲** at the bottom → **>** → brush icon → **RGB** → adjust → **OK**.
The center of each slider is neutral. There are about 8 steps per side.

| Look | R (red) | G (green) | B (blue) | Tint (Cb, Cr) | Status |
|---|---|---|---|---|---|
| '70s amber | +4 (halfway to +) | center | -4 (halfway to -) | (-11, +9) | **verified** |
| Light '70s | +3 (just under halfway to +) | center | -3 (just under halfway to -) | (-8, +7) | calculated, to be tested |
| 2000s compact | -1 (just toward -) | center | +2 (a quarter toward +) | (+5, -3) | calculated, to be tested |
| Faded film (tint only) | +1 (just toward +) | center | -2 (a quarter toward -) | (-5, +3) | calculated, to be tested |

To go back to normal colors: brush icon → **NOR**.

Rejected: R +2, B -8 (-18, +7). The camera reproduces it exactly, but grays and blacks turn olive green.

## Full '70s look

Verified on the camera:

- With Custom RGB active, image adjustment is **locked**. With **NOR** it works.
- Contrast -2 and saturation -2 give colors about **27% less saturated**, much more open shadows (22 → 38, 47 → 73) and softer highlights (200 → 174). Full black stays black.
- **With flash, white balance does not warm the photo.** Neither Cloudy nor a Custom Set measured on a light blue sheet or image changes the tint of the grays. The camera probably uses a fixed balance for flash (hypothesis). Leave it on **AWB**.

### With flash, full version

1. **▲** → **>** → brush icon → **NOR**. White balance on **AWB**.
2. **▲** → **>** twice → image adjustment → Contrast **-2**, Saturation **-2** → **OK**. Take the photo.
3. In Playback: edit (rectangle with an E) → brush icon → **RGB** → R +4, G center, B -4 → **OK** (manual, p. 75). This saves a copy at 2560×1920 (about 5 MP) instead of 4000×3000. **Verified**: the tint is exactly (-11, +9).
4. Optional grain: edit → special effects → **Add Noise** (manual, p. 76).

### With flash, quick version

Shoot directly with the "'70s amber" Custom RGB. The photo is warm at once, but without muted colors or open shadows.

### Without flash (to be tested)

Use NOR, contrast -2, saturation -2 and a Custom Set measured on a light blue sheet or image. Here the warmth might already work while shooting.
