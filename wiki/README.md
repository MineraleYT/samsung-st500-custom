# ST500 firmware 1008241 wiki

Map of the **21,669 named functions** in the global Samsung ST500 firmware. It comes from reading the code; tests on the camera are in the [studies](../analisi/studio/prove-usb.md) and in [firmware-custom](../firmware-custom/README.md).

## Where to start

- [Architecture](architettura.md): layers, power on, path of a shot, threads
- [Files on the card](file-su-scheda.md): the files the firmware looks for, including the RAW one
- [USB and PTP](usb-ptp.md): the commands accepted from the computer
- [USB remote control](controllo-remoto-usb.md): the hidden protocol, also tested for shooting and writing to RAM
- [Styles and color](stili-colore.md): curves, matrices and values of the Photo Styler
- [Camera modes](modi.md): modes, and key combinations to avoid
- [Firmware update](aggiornamento.md): how the firmware is written
- [Monitor commands](comandi-monitor.md): the internal command line
- [Parameters](parametri.md) and [internal messages](messaggi.md)
- [Resources](risorse.md) and [auxiliary code](codice-ausiliario.md)
- [Configuration entries](configurazione.md): who reads and writes each setting
- [Alphabetical index](indice/README.md): find a function by name
- [funzioni.csv](funzioni.csv): everything in one table, with the full call lists

To customize the look: [Image rendering](resa/README.md), [White balance and color](bianco/README.md), [Exposure](esposizione/README.md). Practical conclusions are in the [notes](../firmware-note.md).

## In-depth studies

- [USB tests on the camera](../analisi/studio/prove-usb.md): what really works
- [Color, white balance and RAW](../analisi/studio/colore.md)
- [Exposure and flash](../analisi/studio/esposizione.md)
- [Optics and hardware](../analisi/studio/ottica-hardware.md)
- [Interface and menus](../analisi/studio/interfaccia.md)
- [Messages and parameters](../analisi/studio/messaggi-parametri.md)
- [USB, all commands](../analisi/studio/usb.md)
- [Values read over USB](../analisi/studio/letture-usb.md)
- [Monitor commands](../analisi/studio/monitor.md)
- [Boot, update and recovery](../analisi/studio/aggiornamento.md)
- [Calibration and configuration](../analisi/studio/configurazione.md)

## Areas

| Area | Functions | Code |
|---|--:|--:|
| [Boot and power-on](avvio/README.md) | 149 | 27 KB |
| [Operating system and hardware](sistema/README.md) | 916 | 217 KB |
| [Camera logic](camera/README.md) | 783 | 80 KB |
| [Shooting modes](modi/README.md) | 368 | 51 KB |
| [Buttons, touch, motion and vibration](comandi/README.md) | 782 | 189 KB |
| [Menus and screens](interfaccia/README.md) | 1,848 | 461 KB |
| [Displays and drawing](display/README.md) | 539 | 199 KB |
| [Sensor](sensore/README.md) | 308 | 102 KB |
| [Optical stabilizer and zoom](ottica/README.md) | 132 | 29 KB |
| [Autofocus](fuoco/README.md) | 473 | 117 KB |
| [Auto exposure](esposizione/README.md) | 771 | 136 KB |
| [White balance and color](bianco/README.md) | 228 | 66 KB |
| [Scenes, tracking and digital stabilization](scene/README.md) | 257 | 47 KB |
| [Faces](volti/README.md) | 945 | 314 KB |
| [Image rendering (IPC)](resa/README.md) | 186 | 42 KB |
| [Image pipeline](immagine/README.md) | 588 | 305 KB |
| [Capture and saving](scatto/README.md) | 384 | 188 KB |
| [Video](video/README.md) | 1,968 | 589 KB |
| [Audio](audio/README.md) | 621 | 215 KB |
| [Photo playback and editing](riproduzione/README.md) | 922 | 151 KB |
| [Album database](album/README.md) | 2,902 | 703 KB |
| [Files and storage](file/README.md) | 371 | 159 KB |
| [USB, PTP and printing](usb/README.md) | 1,178 | 233 KB |
| [Zoran platform services](piattaforma/README.md) | 1,509 | 354 KB |
| [Debug monitor](monitor/README.md) | 369 | 95 KB |
| [Factory, calibration and logging](fabbrica/README.md) | 409 | 143 KB |
| [Firmware update](aggiornamento/README.md) | 70 | 57 KB |
| [Generic libraries](librerie/README.md) | 1,693 | 515 KB |
| **Total** | **21,669** | **5,796 KB** |

## How to read the tables

- **Seen in the code** holds only facts: data used, texts quoted, and what the simplest functions do (4,704), taken from their instructions. The few functions studied by hand have a real description. For the others the name is the main clue, and a name can mislead.
- **Calls** and **Called by** show the first five names; `+N` says how many are missing. The full lists are in the CSV. "Via pointer" means the address is taken, not necessarily run.
- **Certain**: the source file is named in the code (4,424 functions). **Deduced**: area chosen from position and name (17,245 functions), so some may be wrong.

## Limits

- **Functions with no known reference:** 2,961 have "—" under *Called by*. They may be unused, or called in a way the analysis does not see.
- **Sizes:** 21,138 are exact, from the compiler's tables; 531 are estimated.
- **Code not in the total:** the loader (952 functions recognized out of 975) and the audio coprocessor (61) are in [Auxiliary code](codice-ausiliario.md).
- **What functions do:** all have a name, a position and links, but only a small part was read and fully understood. The [reconstructed code](../analisi/README.md) is not included in the public copy.
- Functions the compiler placed inside others are not listed separately.
- Addresses are valid **only for global version 1008241**.
