# Styles and color

[Home](README.md) · [White balance and color](bianco/README.md) · [Image rendering](resa/README.md)

How the Photo Styler builds its styles. Values come from the firmware tables; contrast −2, saturation −2 and the RGB tint agree with measurements on photos. More details and a '70s look: [color study](../analisi/studio/colore.md).

## What each style changes

[`SetPhotoStylePicker`](camera/funzioni-03.md) saves the style in configuration entry `0x8a`. For every style but 9 it centers RGB (8/8/8), sets saturation to level 2 and the effect to 0. Then [`AwbPhotoStyler`](bianco/funzioni-01.md) applies curve, matrix, offset and color enhancement.

| No. | Style | Photo curve | Preview and video curve | Matrix | Cb / Cr offset | Saturation | Other |
|--:|---|--:|--:|---|---|---|---|
| 0 | Normal | 0 | 8 | Normal | 0 / 0 | menu |  |
| 1 | Soft | 3 | 9 | Normal | 0 / 0 | −1 | Half sharpness |
| 2 | Vivid | 0 | 8 | Normal | 0 / 0 | +2 |  |
| 3 | Forest | 3 | 9 | Normal | -3 / -3 | +1 | "Forest" color enhancement |
| 4 | Retro | 3 | 9 | Normal | -9 / 14 | −2 |  |
| 5 | Cool | 0 | 8 | Normal | 12 / 0 | 0 |  |
| 6 | Calm | 0 | 8 | Normal | 0 / 0 | −1 | "Calm" color enhancement |
| 7 | Classic (black and white) | 4 | 10 | Black and white | 0 / 0 | — |  |
| 8 | Negative | 0 | 8 | Negative | 0 / 0 | menu | Contrast forced to 5 (inverted) |
| 9 | Custom RGB | 0 | 8 | Normal | sliders | menu, reset to 0 |  |

Names are matched by the order of the internal texts and by behavior (deduced). The code calls Retro "Sepia" and Classic "Black & White". `IPC_forPhotoStyler_Soft` is empty. Normal photos also have a color enhancement ("Capture"); all enhancements switch off from about ISO 400.

[`AeSetPhotoStylerGamma`](esposizione/funzioni-02.md) loads curves 8, 9 and 10, used for preview and video. At every shot [`AeSetGammaCapture`](esposizione/funzioni-02.md) loads **0, 3 or 4** instead, or 5, 6 or 7 in Beauty Shot. Changing only 8, 9 and 10 does not change photos.

A contrast chosen before the style stays active, except with Negative. With flash, white balance presets and Custom Set are ignored; tint and style still work.

## The RGB sliders

The three sliders do not change brightness: they only shift the tint by the same amount over the whole photo. With R, G and B measured as distance from the center:

- ΔCb = −((44·R + 85·G − 128·B + 32) / 64)
- ΔCr = (128·R − 108·G − 21·B + 32) / 64

So one step of R is about −0.7 Cb and +2 Cr. A built-in style can go where the sliders cannot, because it also changes the curve and the color enhancement.

## RGB to YCbCr matrices

Table `awbsColorConversion`, values divided by 512.

| No. | Use | Y | Cb | Cr | Address |
|--:|---|---|---|---|---|
| 0 | Photo, low ISO | 154, 300, 58 | -111, -210, 321 | 340, -280, -60 | `801feb08` |
| 1 | Black and white | 154, 300, 58 | 0, 0, 0 | 0, 0, 0 | `801febbc` |
| 2 | Negative | 154, 300, 58 | 111, 210, -321 | -340, 280, 60 | `801fea68` |
| 3 | Photo with flash | 154, 300, 58 | -111, -210, 321 | 340, -280, -60 | `801feacc` |
| 4 | Video | 154, 300, 58 | -111, -210, 321 | 340, -280, -60 | `801feae0` |
| 5 | Preview | 154, 300, 58 | -111, -210, 321 | 340, -280, -60 | `801feaf4` |
| 6 | Use not found | 154, 300, 58 | -111, -210, 321 | 340, -280, -60 | `801feab8` |
| 7 | Photo, about ISO 280–565 | 154, 300, 58 | -111, -210, 321 | 340, -280, -60 | `801feaa4` |
| 8 | Photo, about ISO 565–1130 | 154, 300, 58 | -111, -210, 321 | 340, -280, -60 | `801fea90` |
| 9 | Photo, above about ISO 1130 | 154, 300, 58 | -111, -210, 321 | 340, -280, -60 | `801fea7c` |
| 10 | Photo, color chart ("Fnac") | 154, 300, 58 | -111, -210, 321 | 340, -280, -60 | `801fea54` |

All color matrices are the same, except Negative, which flips the signs. To change every photo, edit 0, 3, 7, 8, 9 and 10.

## Tone curves

`ulCapGamma`, address `801d6b04`, holds 14 curves of 256 words (1024 bytes each). Input and output go from 0 to 4095.

Each word holds the output value (bits 13 and up) and the slope (low 13 bits, divided by 256, per input unit). The order in memory is not the order of the curve:

| Input | Step | Positions in the table |
|---|--:|---|
| 0–15 | 1 | 0–15 |
| 16–127 | 4 | 132–159 |
| 128–511 | 8 | 16–63 |
| 512–2047 | 16 | 160–255 |
| 2048–4095 | 32 | 64–127 |

Positions 128–131 are not used. The layout comes from [`AppConvertGammaLut`](piattaforma/funzioni-04.md). Read this way, the curves are continuous where the pieces meet.

Output for some input values:

| Curve | 32 | 64 | 128 | 256 | 512 | 1024 | 2048 | 3072 | 4095 | Used by |
|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|---|
| 0 | 94 | 296 | 648 | 1202 | 1955 | 2770 | 3600 | 3939 | 4095 | Photo: Normal, Vivid, Cool, Calm, Negative, Custom RGB |
| 1 | 76 | 255 | 594 | 1152 | 1955 | 2837 | 3615 | 3939 | 4095 |  |
| 2 | 42 | 163 | 524 | 1124 | 1955 | 2837 | 3615 | 3939 | 4095 |  |
| 3 | 100 | 304 | 640 | 1216 | 2112 | 3248 | 3840 | 4016 | 4082 | Photo: Soft, Forest, Retro |
| 4 | 61 | 192 | 448 | 944 | 1968 | 3440 | 3968 | 4048 | 4080 | Photo: Classic |
| 5 | 95 | 300 | 650 | 1262 | 2129 | 3005 | 3676 | 3954 | 4095 | Photo: Beauty Shot |
| 6 | 95 | 300 | 651 | 1324 | 2225 | 3096 | 3723 | 3986 | 4095 | Photo: Beauty Shot |
| 7 | 95 | 300 | 651 | 1370 | 2334 | 3173 | 3787 | 4033 | 4095 | Photo: Beauty Shot |
| 8 | 41 | 184 | 460 | 903 | 1574 | 2408 | 3412 | 3916 | 4095 | Preview and video, same styles as 0 |
| 9 | 38 | 179 | 439 | 913 | 1628 | 2757 | 3720 | 3999 | 4095 | Preview and video, same styles as 3 |
| 10 | 23 | 110 | 292 | 661 | 1396 | 2813 | 3896 | 4048 | 4095 | Preview and video, same styles as 4 |
| 11 | 41 | 186 | 461 | 948 | 1714 | 2551 | 3470 | 3931 | 4094 |  |
| 12 | 41 | 186 | 462 | 995 | 1791 | 2628 | 3514 | 3963 | 4095 |  |
| 13 | 41 | 186 | 462 | 1029 | 1879 | 2693 | 3574 | 4009 | 4095 |  |

## Ways to get a custom look

| Way | What it changes | Risk | Status |
|---|---|---|---|
| Camera menu | Tint, saturation, contrast, sharpness | None | Available now |
| [USB control](controllo-remoto-usb.md), writing to memory | Curve, matrix, offset; lost at power off | Medium | Tested |
| [Modified firmware](../firmware-custom/README.md) | Everything, permanently | High: can make the camera unusable | Installed on one camera only |

For a '70s look the menus are enough: contrast −2, then Retro. For custom values the tables are curve 3 (photo, `801d7704`), curve 9 (preview and video) and pair 4 of `awbCbCrOffset` (`801fea4c`: two 16-bit values, Cb and Cr). Retro saturation is already −2. Curves 3 and 9 are shared with Soft and Forest.
