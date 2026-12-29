# USB tests on the camera (28 December 2026)

Every test in this table changed only temporary memory, on firmware 1008241. **Proven** means checked on a downloaded photo.

| Test | How | Result |
|---|---|---|
| Leave computer mode | `fa`: word `0x01000000 + mode` to `80006ff4`, then message `5700` with `0c` | Proven: lens open, preview active, USB still alive |
| Shoot | message `5700` with `08`, `00`, `0c` | Proven |
| Download | `b3`, `b9`, `93`; `b2` selects another photo | Proven |
| Tint | pair 0 at `801fea3c` = +40/−20 | Proven: blue photo |
| '70s look | curve 0 at `801d6b04`, pair 0 = −11/+9, matrices 0, 3, 7–10 less saturated | Proven (SAM_0005 normal, SAM_0006 look) |
| ISO 6400 | `sSysSet+0x8a` (`80006b1a`) = 8 | Proven: the photo data says 6400 |
| Hidden modes | mode `13` Self-portrait and `17` Guide | Proven: they open and shoot |
| Manual | scene 18 at `801dafe4`; shutter time `sSysSet+0x28`, aperture `sSysSet+0xac` | Proven: 1/15, 1/125, 1/2 s; f/3.5 and f/9.1 |
| "ISO 3200" → "ISO 6400" in the menu | pointers to texts 86 and 719, slot 7 of the table at `800815e0` | Superseded: ISO 6400 is in the menu since custom 0.3 |

Notes:

- The first shot after leaving computer mode came out black 2 times out of 2. Cause unknown: discard it.
- After power off, the curve and color tables were back to the originals: verified.
- The camera stopped responding once, after a few minutes without commands. Cause unknown.
- The effect on the camera's screen was not checked: the computer only sees the photos.

Scripts: [prove-usb/](prove-usb/README.md). **Warning: five of them write to permanent memory.** Read the list first. Later tests are in [aggiornamento.md](aggiornamento.md).
