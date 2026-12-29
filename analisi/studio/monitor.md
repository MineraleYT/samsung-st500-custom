# Monitor commands

The monitor is an internal command line for developers. Global ST500 firmware 1008241, read from the code only: **no command in these tables was tried over USB**.

**The printed text does not come back to the computer.** USB command `ef` calls `OnMonitorCmd`, which returns `0`. So the monitor is not a practical way to read data over USB; use `03`, `fe`/`ff` or `f1`/`f3` instead, see [usb.md](usb.md).

Where the text goes (seen): `BlockingPrint` sends it to the serial port or GDB or, with some settings, to internal USB endpoint 5 (`0x82`). But `HceUsbWdmConfigEP2WRITE` returns `0`, and `0x82` is not in the USB descriptor.

## Commands that read

Do not run them through `ef`: this table is only for studying the code.

| Command | Path in the code | What it prints | Notes |
|---|---|---|---|
| `ver` | `MonitorVersion` → `AppPrintVersion` | Boot, HCE and IP versions, chip, DRAM | Only reads, in the code examined |
| `ls [prefix]` | `MonitorList` | Command help | The prefix filters the list |
| `getp <prmid>` | `MonitorGetParam` → `I43_GetParamLong` → `AppGetParamLong` | A 32-bit parameter | Same function as USB command `03`. Some parameters are dangerous: see [letture-usb.md](letture-usb.md) |
| `wbg` | `MonitorGetWbScalers` → `AppGetWhiteBalance` | Three white balance gains | |
| `getexp [0-3]` | `MonitorGetExposure` → `AppGetExposure` | Exposure and gain, preview or photo | Without a number reads 0, 2, 1, 3 in this order |
| `afwinget` | `MonitorSetAfGetWindowValues` → `AppAfWinGetValues` | AF window values | Only reads, despite the function name |
| `gci [index]` | `MonitorGetCurrentImage` → `I43_GetCurrentImage` → `AppGetCurrentObject` | Current object | Reads the current one, despite the index |
| `gcii` | `MonitorGetCurrentImageIndices` → `I43_GetCurrentImageIndices` | Current folder and file numbers, read time | Needs a mounted memory |
| `le` | `MonitorGetLastError` → `LastErrorGet` | Last error | Does not seem to clear it |
| `rl <address>` | `MonitorReadLong` → `MonitorReadLongEx(...,4)` | One 32-bit word | Only known, valid addresses |
| `rv <name> ...` | `MonitorReadVar` → `MonitorReadVarEx` | A variable or array item | Needs the exact name |
| `dump[c/u] <addr> <size>` | `MonitorDump` → `MemoryDump` | Memory | A wrong address or size can cause a fault |
| `dumpx <addr> <size>` | `MonitorDumpX` → `MemoryDump` | DRAM in hexadecimal | Same risk |
| `dramsize` | `MonitorDramSize` → `DcuGetDramAttributes` | DRAM size in bytes, MB and Mbit | |
| `getsr` | `MonitorGetStatusRegister` → `I43_QueryStatus` → `AppGetStatus(1/2)` | SR1 and SR2 | **Careful**: `AppGetStatus(2)` masks the warnings, like `d0` |
| `tt`, `txt`, `tmrt`, `qt`, `et`, `smt`, `isrt` | ThreadX tables | Threads, timers, queues, events, semaphores, ISRs | Output can be very long |
| `mt`, `mxt` | Pools and allocations | Memory state | Do not use `ldstart` or `ldstop` |
| `cgut` | `MonitorCguStat` → `CguPrintStatistics` | CGU clock counters | Turns interrupts off for a moment while copying |
| `mid`, `mtype`, `mwp`, `mst`, `gms`, `goms` | Memory state | Type, state, scratch, write protection | Need a mounted memory; read the code before trying them |
| `dcfdump`, `dir` | DCF and folders | List of files and folders | Depend on the current file system |

## Commands to avoid

These look like reads but are not safe:

- **`rfstest`**: `MonitorReadFs` opens `I:\rfstest.bin` and loops while it has read less than `0x8000` bytes. With a file under 32 KB the loop may never end and block the USB channel.
- **`mi`**: `MonitorMaxAlloc` tries to allocate memory, from 32 MB (`0x2000000`) down, then frees it.
- **`rg <address>`**: writes a hardware register before reading GPP RAM.

These act on the camera:

- **`fc`** (`MonitorFuncCall`): calls a function at any address.
- **Memory, parameters, files and modes**: `wl`, `wv`, `mf`, `wrs`, `setp`, `mode`, `cc`, `cm`, `cp`, `cis`, `sci`, `format`, `delete`, `delall`, `ren`, `mkdir`, `copy`, `move`, `mount`, `flush`, `nandwritep`, `cfwrite`, `atawrite`, `nandimg`, `cmdcr`, `cmdex`, `hmpp`, `hmpv`, `hmpoff`, `runlocked`.
- **Hardware**: `pwr*`, `g*`, `gs*`, `tr*`, `accel_*`, `adj_*`, `strobe`, `motor_*`, `fh`, `fmove`, `fs`, `fm`, `zhome`, `zmove`, `zmanual`, `emanual`, `lens_open`, `sp`, `spsharp`, `gpioset` and similar. They can move motors, fire the flash, write registers or change settings.
- **`repeat`**: can repeat a dangerous command too.

## Limits over USB

- `OnMonitorCmd` accepts at most 64 bytes of text, ending in a zero byte.
- The buffer is not cleared between commands.
- An unknown command, or one without a reply, can leave the channel waiting.
- Even a read can depend on the memory, the threads or the hardware.

## Sources

- `pseudocodice.c.xz` and the symbols in `syms.txt`, not in the public copy: see [analisi/README.md](../README.md).
- [Full list of monitor commands](../../wiki/comandi-monitor.md) in the wiki.
- [usb.md](usb.md) for endpoints and `OnMonitorCmd`.
