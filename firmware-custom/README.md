# ST500 custom firmware

Base: official global firmware 1008241. **Current version: 1.0.** It has the same bytes as 0.8, which was tested on the camera. Only the number changed, for the first public release. The 0.x versions are the steps that led to it.

> **Never install 0.1 or 0.2: they block startup.** 0.1 was installed on December 28, 2026 and removed with the emergency key. 0.2 was never installed, but fails the same startup test. Very likely cause: new code placed in a part of the firmware that was not loaded yet. Details in [aggiornamento.md](../analisi/studio/aggiornamento.md).
>
> **Read the warnings in the [main README](../README.md) before installing anything.** Recovery has been proven on one camera only, and only with block 0 modified.

**Proven** on the camera · **seen** in the code · **deduced** · **unknown**.

## What 1.0 adds

| Feature | How to use it | Status |
|---|---|---|
| RAW | **MENU > Fn**, below Quality: Off / On | Proven |
| ISO 6400 | Ninth item of the ISO menu | Proven |
| Flashback, Pellicola (film), Anni 2000 (2000s) | At the end of Photo Style; the 10 original styles stay | Proven, with a limit: see below |
| USB control without `WDM.txt` | USB menu on **Computer**, see below | Proven |
| Speed | Nothing to set | Proven, see the measurements |

### RAW

![RAW in MENU > Fn](anteprima-0.6.png)

*Original icons and interface © Samsung, shown for illustration only; not covered by the MIT license. This also applies to the other preview.*

- **On**: every photo saves the JPEG and a `RAW_nnnn.srw` in the same folder, 17 to 21 MB. **Off** is the default.
- It applies to all photo modes. Saving uses Samsung's own code.
- The `.srw` has no header. Convert it on a computer with [raw_st500.py](../analisi/studio/raw_st500.py).
- With less than 40 MB free, only the JPEG is saved, **with no warning**. The counter of remaining photos ignores RAW files.
- Shooting is slower. Turn RAW off for bursts.
- The choice uses a free setting (`0x9E`). It should survive power off and return to Off after a reset (deduced).
- An `ipc_d` file on the card still works, even with RAW set to Off.

### ISO 6400 and styles

- ISO 6400, same scene as 3200: half the exposure time (1/30 instead of 1/15), much stronger noise, purplish shadows.
- The menu can show only 12 slots, and there are 13 items. **Anni 2000 appears only when contrast or saturation is adjusted.**
- In Chinese the third style is called `Y2K`, for lack of space.

### USB control

Set the USB menu to **Computer**, insert a card, connect the cable with the camera off, then power on with ▶ (Play).

- On **Auto** and **Printer** the connection stays Samsung's. `WDM.txt` still works.
- While control is active, the USB menu setting is ignored.
- If the cable is connected when the camera is already on, **Computer** still opens the disk (deduced).

## Versions

From 0.3 to 1.0, each one contains the previous ones.

| Version | Adds | Blocks different from official | Status |
|---|---|--:|---|
| 0.1, 0.2 | First attempts | – | **Do not install: they block startup** |
| 0.3 | ISO 6400 | 3 | Installed, confirmed in use |
| 0.4 | Three styles | 16 | Installed, confirmed in use |
| 0.5 | RAW in the Program bar | 20 | Installed, confirmed in use |
| 0.6 | RAW moved to MENU > Fn; USB control without `WDM.txt` | 22 | Installed, both confirmed in use |
| 0.7 | RAW written in blocks; second exposure only above 1/2 s | 22 | Tested in RAM, installed, confirmed in use |
| **1.0** (formerly 0.8) | Faster menus: 8 shorter fixed waits, no wait for the focus beep | 24 | Tested in RAM, installed December 29, 2026, read back twice, confirmed in use |
| `manuale` | 0.6 + Manual (time and aperture) | 22 | Tests on the computer passed, **never installed** |

- Curves, tints and exposure code are in part 2, inside two Samsung functions that nothing calls (`LscSetParameters`, `DrcProcessImageOld`).
- `costruisci.py` rejects a hook that leads to a part that may not be loaded yet.
- `collauda_avvio.py` runs the startup functions without parts 3 and 4. The official firmware passes, 0.1 and 0.2 fail, 0.3–1.0 and `manuale` pass. **This is not a full startup.**

## Speed

**Shooting, 0.6 and 0.7**, on the camera: dim room, 4000×3000, Quick View Off, similar light. 0.7 was in RAM, 9 shots without errors.

| Step | 0.6 | 0.7 |
|---|--:|--:|
| Full press → camera ready | 1.9–2.0 s | 1.0–1.1 s |
| Two photos in a row without RAW, from the first half press | 5.6–5.7 s | 3.7–3.8 s |
| Two photos in a row with RAW | 8.4–8.6 s | 5.1 s |

With RAW, the wait moved from the focus to the shot of the second photo (2.7 s).

**Menus and focus, 0.7 and 1.0**, on the camera: simulated finger, 1.0 values in RAM, 9 rounds.

| Step | 0.7 | 1.0 |
|---|--:|--:|
| Program → MENU | 0.56 s | 0.36–0.40 s |
| MENU → Program | 0.68 s | 0.25–0.27 s |
| Program → photo | 0.72 s | 0.49–0.56 s |
| Photo → Program | 0.87 s | 0.48 s |
| Next / previous photo | 0.47 / 0.51 s | 0.20 / 0.24 s |
| Half press: focus ready | 0.71 s | 0.51 s |

Pages and tabs inside MENU already took 55–90 ms and were not changed. Not measured: return from ISO/EV with the short waits, video, scenes.

### How it works

- **Second exposure**: Samsung takes a second, dark photo above 1/4 s to reduce noise (`AeSetNoiseSubtractionFlag` `801c27dc`). It took 0.82 s. The change at `801c2834` moves the threshold to 1/2 s. Four JPEGs at 1/4 s and ISO 400 showed no fixed bright dots in smooth areas; times close to 1/2 s are untested.
- **RAW in blocks**: `IPC_RawSave` `802042c8` wrote one row at a time. The hook at `802043a0` writes 64 rows at a time. If the rows are not contiguous in memory, the old method is used. That blocks are really used is deduced from the shorter time.
- **Fixed waits**: 8 waits at mode and photo changes are shorter. Addresses and values: `PAUSE` in `costruisci.py`. The waits for confirmation (`HCE_WaitForMsg`, `HCE_WaitForCoachMode`) all stay.
- **Focus beep**: at `80728518` the second parameter of `8071ea18` goes from 1 (wait for the end) to 0, a choice Samsung already provides for.
- **Not touched**: waits for turning on the display, lens and stabilizer, which the hardware needs, and the processor clock.
- **Quick View Off** also helps: `CaptureImageSingle` skips the wait for the preview (setting `0x17`, table `809a2324`: 0, 500, 1,000, 3,000 ms). Do not turn it on by writing to RAM: a shot then stayed waiting until power off.
- **Do not force** `SetAdvancedShotToShot` `8072852c`. Samsung uses it only with Quick View Off and never with sizes 0, 1, 6, 7 (deduced: 4000×3000, 3984×2656, 1920×1080, 1024×768). The reason is unknown, perhaps memory.

## Two RAW bugs found and fixed

Both fixes are in 0.7 and 1.0, and were tested on the camera in RAM.

1. **Two RAWs in one file.** With two photos in a row, the second RAW was added to the first file. The number comes from `ConfigGet(6)`+1, updated only when saving ends. Now, if the file exists, the next number is used. Result: 4 photos, 4 separate RAWs of 21,020,560 bytes. In good light the bug can also happen in 0.6 (deduced).
2. **Dark JPEG with RAW on.** The first photo of each pair came out dark and contrasty: average 110–116 instead of 141–147. Deduced cause: while the RAW is being saved, the preview restarts and loads its own curve and colors. Now the hook at `80204564` saves the RAW, then calls `AwbISOColorReproduction` and `AeSetGammaCapture` again. Result: average 131–133 with and without RAW.
   A small difference can remain: one second photo of a pair came out about 1/6 stop brighter. Deduced: the preview metering had not settled yet.

## Manual (`manuale` image, never installed)

Time and aperture in **Program**, as the first two items of the bottom menu. The menu has been tested **only in the emulator**. Time and aperture set over USB, in RAM, worked on the camera ([tests](../analisi/studio/prove-usb.md)).

![TIME and F in Program](anteprima-0.2.png)

| TIME | F | Result |
|---|---|---|
| Auto | Auto | Normal Program, same as the original |
| Auto | chosen | Aperture stays fixed, time adapts |
| chosen | Auto | Time is a preference: the camera changes it if there is too little or too much light |
| chosen | chosen | **Manual**: both stay fixed |

- Times: 1/1000, 1/500, 1/250, 1/125, 1/60, 1/30, 1/15, 1/8, 1/4, 1/2, 1 second.
- Apertures: open and closed only, as the lens has no others. The number changes with zoom (F3.5 and F9.1 without zoom).
- In Manual, ISO Auto means 80 and EV compensation has no effect.
- Choices are not saved: every power on starts from Auto.
- The image is based on 0.6 because the startup space cannot hold both Manual and the 0.7 changes.

## Files

| File | Purpose |
|---|---|
| `costruisci.py` | Builds 1.0 in `uscita/`; with `--tutte`, the other steps too |
| `collauda.py` | `[TAPPA]`. Up to 34 tests in the emulator: file, texts, menus, RAW and USB, compared with the original |
| `collauda_avvio.py` | `[IMMAGINE.bin …]`. Tests startup with parts 3 and 4 missing |
| `collauda_installa.py`, `collauda_ram.py` | Test the installer (17 tests) and `prova_ram.py` on a fake camera, no USB |
| `schermo.py` | `CARTELLA [TAPPA]`. Up to 16 tests with the real interface. **Does not work in the public copy**: it needs decompiled code that is not included |
| `icone.py` | Draws the new icons in Samsung's style |
| `prova_ram.py`, `prova_velocita.py` | **Use the camera.** Load 0.7 (not 1.0) in RAM; the second one only over 0.6 |
| `misura_tempi.py`, `misura_menu.py` | **Use the camera.** Time shots and menus |
| `scarica_usb.py` | **Uses the camera.** Copies chosen files from the card |

## Missing, and ideas for next versions

The ideas come only from reading the code. None has been tried.

- **Missing**: a test of the Manual menu on the camera, and a thirteenth style slot.
- **Wider bracketing**: three numbers to change, see [esposizione.md, section 5](../analisi/studio/esposizione.md#5-burst-bracketing-long-exposure-anti-shake-c).
- **Video over 20 minutes**: the limit is 1,200 s in `CaptureVideoClip` (comparison at `80727cbc`, value at `80727cdc`). The 4 GB limit stays. Heating is unknown.
- **Hidden modes**: Self-portrait (`13`) and Guide (`17`) are complete but not in the mode menu, and almost the same as Program. The voice recorder (`19`) can already be reached from Voice > Record (deduced).
