# Three new styles in the menu, originals untouched

Script: [stili_nuovi.py](prove-usb/stili_nuovi.py). This page describes the RAM version. Since 0.4 the styles are **in the [custom firmware](../../firmware-custom/README.md)**, where the curves and exposure code sit in other functions.

- Tested in a MIPS emulator with the firmware's own code.
- **Loaded on the camera on 28 December 2026**: 18 hooks read back, style 10 selected from the menu, photos checked (see below).

| No. | Name on the camera | Tint Cb/Cr | Curve |
|--:|---|---|---|
| 10 | Flashback | −6 / +2 | Blacks at 0.185, lighter midtones |
| 11 | Pellicola (film) | 0 / +3 | Blacks at 0.125, more contrast |
| 12 | Anni 2000 (2000s) | +5 / −3 | Normal |

## Everyday use

With custom firmware 0.4 or later nothing is needed: the styles are already there.

With Samsung's firmware:

1. Once: install `pyusb` and `libusb`, run `prepara.py`, and put `WDM.txt` on the card.
2. Double-click [carica-stili.command](../../carica-stili.command) in the project folder.
3. It waits for the camera, loads the styles, reads them back and says when you can unplug the cable ([carica_stili.py](prove-usb/carica_stili.py)).

Repeat steps 2 and 3 after every power on. How to connect: [usb.md](usb.md#1-enabling-it).

## How it works

- The menu structure (`ui_make_menu_data_level2` `80765d58`, case `0x15`) has 15 places. The styles use 10.
- Names and icons go through pointers (`809a5f4c`, `809a6b84`), which now point to longer tables.
- Code, curves and tables sit in `MultiLangaugaeSetEng` (`80791f80`, 25 KB), called only by the factory language test. About 7 KB are used.
- Each hook changes a single word:

| Address | Function | Effect |
|---|---|---|
| `801bead8` | `SetIPUnGamma` | 16-bit curve index: it can point outside the table |
| `801bcf64` | `AeSetGammaCapture` | Photo curve |
| `801bd000` | `AeSetPhotoStylerGamma` | Preview and video curve |
| `801e3f78` | `AwbPhotoStyler` | Tint |
| `807673ec` | menu, level 2 | Adds items 11–13 |
| `80761620` | `OSD_Get_Data_ColorStyle` | Limit from 10 to 13 |
| `8079c804`, `8079c990`, `8079ce10` | `OsdSwSystemStateDraw` | Retro icon on the shooting screen |
| `80060860` | entry `8a` | Maximum from 9 to 12 |

## Good to know

- Style 10–12 may stay saved at power off. The original firmware treats it as out of range and goes back to Normal (deduced from the code).
- Do not change the language while the RAM change is active: the names are outside the memory that the firmware frees.
- The new styles use the saturation of the Normal style.

## Limit found on the camera: 12 slots

The structure holds 13 items, but `ui_osd_level2_menu_draw` `8077972c` and touch (`ui_osd_level2_touch_push` `80775074`) handle 12 slots. With contrast and saturation at the center, the thirteenth, Anni 2000, is left out.

`ui_osd_level2_get_item_id` `80778fb0` reads a starting number (structure +8), so the menu can show the items from a different point. Nothing changes it for the styles. Possible solution: an "Others" slot that moves it. Not done.

## Test photos over USB (28 December 2026)

The script [serie_stili.py](prove-usb/serie_stili.py) sets the style (entry `8a` and `sSysSet+0xdc`), goes back to Program, shoots, waits for the save to finish and downloads. Photos SAM_0037–0041, same indoor scene.

| Style | Black (1st percentile) | Median | White (99th) |
|---|--:|--:|--:|
| Normal | 10 | 70 | 210 |
| Flashback | 52 | 107 | 224 |
| Pellicola | 37 | 93 | 217 |
| Anni 2000 | 10 | 71 | 209 |
| Original Retro | 10 | 71 | 230 |

SAM_0042 (Normal, the last one) has different light and cannot be compared. Still to be tested: outdoors, skin, sky, video.
