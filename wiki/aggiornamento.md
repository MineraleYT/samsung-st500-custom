# Firmware update

[Home](README.md)

## Path

1. [`MountMedia`](camera/funzioni-03.md) looks for `i:\FWUP.TXT`. First line `upgrade dsp`, `ois`, `tsp` or `fpga`; second line `keep` to keep the `FWUP.TXT` file after use. The settings are reset anyway.
2. [`FirmwareUpgradeStandard`](aggiornamento/funzioni-01.md) takes the first `.elf` in the card root and reads its name: model, type, version, variant.
3. [`FirmwareUpgrade`](aggiornamento/funzioni-01.md) checks the battery. With the full variants it first copies the calibration to the card ([`DefectBin_Get`](aggiornamento/funzioni-01.md)).
4. [`I43_UpgradeFlashFromCard`](piattaforma/funzioni-03.md) → [`AppUpgradeFlashFromCard`](piattaforma/funzioni-04.md) → [`BurnUfcMain`](aggiornamento/funzioni-01.md) → [`DownloadCard`](aggiornamento/funzioni-01.md) → [`BurnNand`](aggiornamento/funzioni-01.md) writes the memory and reads it back to compare.

## Checks

| Check | Present |
|---|---|
| Model name | Yes |
| Partition sizes | Yes |
| Available space | Yes |
| Reading back after writing | Yes |
| Data integrity before erasing | **No** |
| Checksum or signature of the file | **No**, the whole path was read |

The camera **erases before reading all the data**: a truncated file or a faulty card can leave it without firmware. The normal update also deletes the **photos in the internal memory**; the calibration stays.

A modified firmware would be accepted, but on original cameras recovery after a bad write is **not proven**. After block 0 was modified, recovery worked on one camera. There are signs of a USB or card path in the processor's boot ROM: see the [study](../analisi/studio/aggiornamento.md).

## Calibration

The files `DEFECTIVEPIXEL0.BIN`, `DEFECTIVEPIXEL1.BIN`, `DEFECTIVEPIXVD0.BIN`, `DEFECTIVEPIXVD2.BIN` and `LSCLUT….BIN` belong to one single camera: defective pixels and lens correction. If they appear on the card, copy them to a safe place before formatting it. How to save them: [configuration study](../analisi/studio/configurazione.md#1-saving-the-calibration).
