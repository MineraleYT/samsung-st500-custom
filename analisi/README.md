# Analysis material

**Not in the public copy**: `pseudocodice.c.xz`, the files in `risorse/` and the data in `strumenti/`, because they derive from Samsung's firmware. `strumenti/prepara.py` recreates only what is needed to build the custom firmware. Almost all the other scripts in `strumenti/` also need the missing files.

- `pseudocodice.c.xz`: reconstructed C code of every function in firmware 1008241. To browse it: `xzcat pseudocodice.c.xz | less`. It is an automatic approximation: useful for understanding, not for compiling.
- `risorse/`: the 67 files of the internal disk, described in [the resource disk](../wiki/risorse.md).
- `strumenti/`: scripts and data used to build the [wiki](../wiki/README.md). From inside the folder:
  - `python3 show.py NAME…` shows the code of one or more functions.
  - `python3 w.py NAME…` shows address and callers.
  - `python3 write.py` **rewrites the whole `wiki/` folder**: manual changes there are lost.
- `studio/`: studies by area, listed below.

## Studies

| Page | Topic |
|---|---|
| [aggiornamento.md](studio/aggiornamento.md) | Boot, memory, recovery and the **log of every install** |
| [usb.md](studio/usb.md) | USB control protocol |
| [prove-usb.md](studio/prove-usb.md) | First successful USB tests on the camera |
| [letture-usb.md](studio/letture-usb.md) | First parameter readings over USB |
| [prove-usb/](studio/prove-usb/README.md) | USB scripts, with the list of the risky ones |
| [monitor.md](studio/monitor.md) | Debug monitor commands |
| [colore.md](studio/colore.md) | Curves, white balance, rendering and RAW |
| [stili-nuovi.md](studio/stili-nuovi.md) | How the three added styles work |
| [esposizione.md](studio/esposizione.md) | Exposure, flash, shooting and scenes |
| [ottica-hardware.md](studio/ottica-hardware.md) | Focus, zoom, stabilizer, faces and hardware |
| [interfaccia.md](studio/interfaccia.md) | Menus, modes, playback, video and audio |
| [configurazione.md](studio/configurazione.md) | Calibration, settings and special files |
| [messaggi-parametri.md](studio/messaggi-parametri.md) | Internal messages and parameters |

Programs:

- [raw_st500.py](studio/raw_st500.py) converts RAW files.
- [pw_res.py](studio/pw_res.py) extracts texts and icons from the firmware.
- [st500_usb.py](studio/st500_usb.py) is the read-only USB client.
