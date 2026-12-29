# USB, PTP and printing

[Home](../README.md)

Computer connection (PTP and mass storage), PictBridge and DPOF print orders. See also [USB and PTP](../usb-ptp.md).

**1,178 functions**, 233 KB of code.

## Functions studied by hand

| Function | What it does | Page |
|---|---|---|
| `PtpSendObjectInfoHandler` | Handles commands 0x100C and 0x9005 | [funzioni-03](funzioni-03.md) |
| `PtpSendObjectHandler` | Handles commands 0x100D and 0x9006 | [funzioni-03](funzioni-03.md) |
| `UsbClientCommand` | Reads a USB request: command and parameter in `wValue` | [funzioni-03](funzioni-03.md) |
| `UsbVendorCommandThread` | Receives [remote control](../controllo-remoto-usb.md) commands | [funzioni-03](funzioni-03.md) |
| `CommandDispatch` | Runs a [remote control](../controllo-remoto-usb.md) command | [funzioni-03](funzioni-03.md) |
| `OnMonitorCmd` | Passes text to the debug monitor | [funzioni-03](funzioni-03.md) |
| `OnUpgradeFlashFromCard` | **Starts writing the firmware from the card** | [funzioni-03](funzioni-03.md) |

## Most called functions

`AppGetUsbPhy` (39), `AppDpofSetLastError` (33), `Printf_PTP` (29), `PtpDbGetObject` (23), `DpofDbGetDb` (20), `AgentsGetCaps` (19), `DpofJGetJobType` (18), `HostClientRead` (18), `UsbDeviceWrite` (17), `UsbHostControlTransfer` (16), `PtpDbLock` (16), `PtpDbUnlock` (16)

## Largest functions

`UfiCmdHandler` (6,004 bytes), `UsbDeviceOnStdSetup` (3,872 bytes), `PtpResponder` (2,924 bytes), `HCE_PCConstructor` (2,464 bytes), `UsbHostDeviceOpen` (2,400 bytes), `DpsInitiateStartJob` (2,128 bytes), `DpofJFlushJob` (1,932 bytes), `WusbDeviceOnStdMmcReceive` (1,524 bytes), `GetObjectPropertyValue` (1,420 bytes), `UsbDcIsr` (1,416 bytes), `DpofPParseJobLine` (1,396 bytes), `PtpEPControlListener` (1,380 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| Os/Dpof/DpofJob.c | certain | 15 | `802b2c5c`–`802b397c` | [funzioni-01](funzioni-01.md) |
| Os/Dpof/DpofSrc.c | certain | 4 | `802b3ba4`–`802b3f2c` | [funzioni-01](funzioni-01.md) |
| Between Os/Dpof/DpofSrc.c and Os/Dpof/DpofFile.c | deduced | 16 | `802b3fe0`–`802b505c` | [funzioni-01](funzioni-01.md) |
| Os/Dpof/DpofFile.c | certain | 10 | `802b57e8`–`802b5cf0` | [funzioni-01](funzioni-01.md) |
| Between Os/Dpof/DpofFile.c and Os/Dpof/DpofReader.c | deduced | 11 | `802b5e38`–`802b694c` | [funzioni-01](funzioni-01.md) |
| Os/Dpof/DpofReader.c | certain | 6 | `802b6d10`–`802b77ac` | [funzioni-01](funzioni-01.md) |
| Between Os/Dpof/DpofReader.c and Os/Dpof/DpofDb.c | deduced | 3 | `802b799c`–`802b7d98` | [funzioni-01](funzioni-01.md) |
| Os/Dpof/DpofDb.c | certain | 30 | `802b7e80`–`802b9478` | [funzioni-01](funzioni-01.md) |
| Between Os/Dpof/DpofDb.c and Os/Dpof/DpofUtil.c | deduced | 3 | `802b9724`–`802b9838` | [funzioni-01](funzioni-01.md) |
| Os/Dpof/DpofUtil.c | certain | 28 | `802b98c4`–`802bab4c` | [funzioni-01](funzioni-01.md) |
| Between Os/Dpof/DpofUtil.c and Os/Usb/Usb2\_0/Device/DriverWired.c | deduced | 11 | `802babe0`–`802bbc80` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Device/DriverWired.c | certain | 1 | `802bbe2c`–`802bbe2c` | [funzioni-01](funzioni-01.md) |
| Between Os/Usb/Usb2\_0/Device/DriverWired.c and Os/Usb/Usb2\_0/Device/Scan.c | deduced | 8 | `802bbf28`–`802bc1cc` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Device/Scan.c | certain | 2 | `802bc204`–`802bc470` | [funzioni-01](funzioni-01.md) |
| Between Os/Usb/Usb2\_0/Device/Scan.c and Os/Usb/Usb2\_0/Device/Transfer.c | deduced | 10 | `802bc6e4`–`802bd054` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Device/Transfer.c | certain | 6 | `802bd080`–`802bd53c` | [funzioni-01](funzioni-01.md) |
| Between Os/Usb/Usb2\_0/Device/Transfer.c and Os/Usb/Usb2\_0/Device/Standard.c | deduced | 10 | `802bd614`–`802bd8d8` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Device/Standard.c | certain | 14 | `802bd928`–`802be47c` | [funzioni-01](funzioni-01.md) |
| Between Os/Usb/Usb2\_0/Device/Standard.c and Os/Usb/Usb2\_0/Device/Descriptor.c | deduced | 5 | `802bf39c`–`802bfc00` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Device/Descriptor.c | certain | 14 | `802bfc54`–`802c0a14` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Device/Usb.c | certain | 1 | `802c0ab0`–`802c0ab0` | [funzioni-01](funzioni-01.md) |
| Between Os/Usb/Usb2\_0/Device/Usb.c and Os/Usb/Usb2\_0/Device/Device.c | deduced | 11 | `802c0d28`–`802c1224` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Device/Device.c | certain | 1 | `802c1258`–`802c1258` | [funzioni-01](funzioni-01.md) |
| Between Os/Usb/Usb2\_0/Device/Device.c and Os/Usb/Usb2\_0/Device/OpenWired.c | deduced | 5 | `802c13b8`–`802c163c` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Device/OpenWired.c | certain | 1 | `802c16b0`–`802c16b0` | [funzioni-01](funzioni-01.md) |
| Between Os/Usb/Usb2\_0/Device/OpenWired.c and Os/Usb/Usb2\_0/Host/Transfer.c | deduced | 12 | `802c17a4`–`802c20cc` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Host/Transfer.c | certain | 1 | `802c2170`–`802c2170` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Host/Open.c | certain | 9 | `802c22e0`–`802c2a54` | [funzioni-01](funzioni-01.md) |
| Between Os/Usb/Usb2\_0/Host/Open.c and Os/Usb/Usb2\_0/Host/Utility.c | deduced | 3 | `802c33b4`–`802c33d8` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Host/Utility.c | certain | 1 | `802c3450`–`802c3450` | [funzioni-01](funzioni-01.md) |
| Between Os/Usb/Usb2\_0/Host/Utility.c and Os/Usb/Usb2\_0/Host/Driver.c | deduced | 12 | `802c34f4`–`802c3ed0` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Host/Driver.c | certain | 1 | `802c40d8`–`802c40d8` | [funzioni-01](funzioni-01.md) |
| Between Os/Usb/Usb2\_0/Host/Driver.c and Os/Usb/Usb2\_0/Host/ControlTransfer.c | deduced | 12 | `802c4234`–`802c48c8` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Host/ControlTransfer.c | certain | 1 | `802c4914`–`802c4914` | [funzioni-01](funzioni-01.md) |
| USB host: standard requests | deduced | 16 | `802c4c5c`–`802c558c` | [funzioni-01](funzioni-01.md) |
| PC and printer connection | deduced | 16 | `8032c944`–`8032d95c` | [funzioni-01](funzioni-01.md) |
| Scattered functions | deduced | 9 | `806ff740`–`806ff870` | [funzioni-01](funzioni-01.md) |
| Coach/OpenFW/10p/HceMtp.c | certain | 21 | `80700c80`–`80702280` | [funzioni-01](funzioni-01.md) |
| Between Coach/OpenFW/10p/HceMtp.c and Coach/OpenFW/10p/HceMtpPtpDb.c | deduced | 15 | `807022e0`–`807025ec` | [funzioni-01](funzioni-01.md) |
| Coach/OpenFW/10p/HceMtpPtpDb.c | certain | 9 | `807026a8`–`807032cc` | [funzioni-01](funzioni-01.md) |
| Between Coach/OpenFW/10p/HceMtpPtpDb.c and Coach/OpenFW/10p/HcePtp.c | deduced | 3 | `807034b0`–`80703564` | [funzioni-01](funzioni-01.md) |
| Coach/OpenFW/10p/HcePtp.c | certain | 3 | `807035f4`–`80703a9c` | [funzioni-01](funzioni-01.md) |
| Between Coach/OpenFW/10p/HcePtp.c and Coach/OpenFW/10p/HcePtpPacket.c | deduced | 42 | `80703b00`–`80703fb8` | [funzioni-02](funzioni-02.md) |
| Coach/OpenFW/10p/HcePtpPacket.c | certain | 75 | `80704004`–`807073d4` | [funzioni-02](funzioni-02.md) |
| Between Coach/OpenFW/10p/HcePtpPacket.c and Coach/OpenFW/10p/HceUfi.c | deduced | 7 | `807075c4`–`80707824` | [funzioni-02](funzioni-02.md) |
| Coach/OpenFW/10p/HceUfi.c | certain | 1 | `80707878`–`80707878` | [funzioni-02](funzioni-02.md) |
| Mass storage | deduced | 6 | `80707c08`–`80707f90` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Agents/Ptp/Standard/PtpStandard.c | certain | 15 | `807e9838`–`807eacdc` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Zagents/Agents/Ptp/Standard/PtpStandard.c and Zcam/Zagents/Agents/Ptp/Standard/PtpStandardVendor.c | deduced | 9 | `807eb848`–`807ebec4` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Agents/Ptp/Standard/PtpStandardVendor.c | certain | 1 | `807ebefc`–`807ebefc` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Zagents/Agents/Ptp/Standard/PtpStandardVendor.c and Zcam/Zagents/Commands/AppDps.c | deduced | 2 | `807ec1ac`–`807ec1b8` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Commands/AppDps.c | certain | 8 | `807ec1e8`–`807ec99c` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Zagents/Commands/AppDps.c and Zcam/Zagents/Services/DpsStandard.c | deduced | 8 | `807ecbe4`–`807ecdd0` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Services/DpsStandard.c | certain | 33 | `807ecdd8`–`807f0170` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Zagents/Services/DpsStandard.c and Zcam/Zagents/Server/Agent.c | deduced | 18 | `807f0214`–`807f09bc` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Server/Agent.c | certain | 3 | `807f0a7c`–`807f0d78` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Zagents/Server/Agent.c and Zcam/Zagents/Agents/Common/AgentsCapId.c | deduced | 3 | `807f1124`–`807f1684` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Agents/Common/AgentsCapId.c | certain | 3 | `807f1770`–`807f1a18` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Agents/MassStorage/Usb2\_0/DeviceMassStorage.c | certain | 9 | `807f1c68`–`807f2410` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Zagents/Agents/MassStorage/Usb2\_0/DeviceMassStorage.c and Zcam/Zagents/Agents/MassStorage/Usb2\_0/HostMassStorage.c | deduced | 20 | `807f27ec`–`807f342c` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Agents/MassStorage/Usb2\_0/HostMassStorage.c | certain | 1 | `807f3478`–`807f3478` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Zagents/Agents/MassStorage/Usb2\_0/HostMassStorage.c and Zcam/Zagents/Agents/Ptp/Standard/PtpStandardDataset.c | deduced | 44 | `807f3634`–`807f4270` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Agents/Ptp/Standard/PtpStandardDataset.c | certain | 13 | `807f42b4`–`807f503c` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Zagents/Agents/Ptp/Standard/PtpStandardDataset.c and Zcam/Zagents/Agents/MassStorage/Usb2\_0/Ufi.c | deduced | 9 | `807f50e4`–`807f541c` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Agents/MassStorage/Usb2\_0/Ufi.c | certain | 17 | `807f5460`–`807f7ac0` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Zagents/Agents/MassStorage/Usb2\_0/Ufi.c and Zcam/Zagents/Commands/AppDpof.c | deduced | 16 | `807f7c30`–`807f808c` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Commands/AppDpof.c | certain | 8 | `807f8098`–`807f863c` | [funzioni-02](funzioni-02.md) |
| Between Zcam/Zagents/Commands/AppDpof.c and Zcam/Zagents/Agents/Ptp/Standard/PtpStandardEvent.c | deduced | 30 | `807f87c0`–`807fa8f8` | [funzioni-03](funzioni-03.md) |
| Zcam/Zagents/Agents/Ptp/Standard/PtpStandardEvent.c | certain | 5 | `807fa944`–`807faf7c` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Zagents/Agents/Ptp/Standard/PtpStandardEvent.c and Zcam/Zagents/Agents/Common/Dispatch.c | deduced | 13 | `807fb0e4`–`807fb6b0` | [funzioni-03](funzioni-03.md) |
| Zcam/Zagents/Agents/Common/Dispatch.c | certain | 1 | `807fb748`–`807fb748` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Zagents/Agents/Common/Dispatch.c and Zcam/Zagents/Agents/Ptp/Standard/PtpStandardHandlers.c | deduced | 5 | `807fb890`–`807fb9bc` | [funzioni-03](funzioni-03.md) |
| Zcam/Zagents/Agents/Ptp/Standard/PtpStandardHandlers.c | certain | 21 | `807fb9ec`–`807fe014` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Zagents/Agents/Ptp/Standard/PtpStandardHandlers.c and Zcam/Zagents/Agents/Ptp/Standard/PtpStandardDb.c | deduced | 10 | `807fe1cc`–`807fe37c` | [funzioni-03](funzioni-03.md) |
| Zcam/Zagents/Agents/Ptp/Standard/PtpStandardDb.c | certain | 39 | `807fe438`–`80800bb4` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Zagents/Agents/Ptp/Standard/PtpStandardDb.c and Zcam/Zagents/Agents/Ptp/Standard/PtpStandardControl.c | deduced | 4 | `80800c94`–`80800cd8` | [funzioni-03](funzioni-03.md) |
| Zcam/Zagents/Agents/Ptp/Standard/PtpStandardControl.c | certain | 1 | `80800e4c`–`80800e4c` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Zagents/Agents/Ptp/Standard/PtpStandardControl.c and Zcam/Zagents/Commands/AppPtp.c | deduced | 1 | `808013b0`–`808013b0` | [funzioni-03](funzioni-03.md) |
| Zcam/Zagents/Commands/AppPtp.c | certain | 1 | `80801468`–`80801468` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Zagents/Commands/AppPtp.c and Zcam/Zagents/Agents/Usb/Usb.c | deduced | 43 | `8080151c`–`808023f8` | [funzioni-03](funzioni-03.md) |
| Zcam/Zagents/Agents/Usb/Usb.c | certain | 4 | `80802448`–`8080257c` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Zagents/Agents/Usb/Usb.c and Zcam/Zagents/Agents/Common/OnCmd.c | deduced | 29 | `80802630`–`808032f4` | [funzioni-03](funzioni-03.md) |
| Zcam/Zagents/Agents/Common/OnCmd.c | certain | 185 | `80803348`–`80807b78` | [funzioni-03](funzioni-03.md) |
| Between Zcam/Zagents/Agents/Common/OnCmd.c and Zcam/Zagents/Agents/Ptp/Standard/PtpStandardUtil.c | deduced | 8 | `80807c24`–`80807d84` | [funzioni-03](funzioni-03.md) |
| Zcam/Zagents/Agents/Ptp/Standard/PtpStandardUtil.c | certain | 4 | `80807db4`–`80808128` | [funzioni-04](funzioni-04.md) |
| Between Zcam/Zagents/Agents/Ptp/Standard/PtpStandardUtil.c and Hce/3A/ADScene/ADScene\_Tripod.c | deduced | 1 | `808082f0`–`808082f0` | [funzioni-04](funzioni-04.md) |
| Zcam/Zagents/Api/ApiDpof.c | certain | 18 | `808b7318`–`808b7768` | [funzioni-04](funzioni-04.md) |
| Between Zcam/Zagents/Api/ApiDpof.c and Zcam/Zagents/Api/ApiDps.c | deduced | 11 | `808b77ec`–`808b7a8c` | [funzioni-04](funzioni-04.md) |
| Zcam/Zagents/Api/ApiDps.c | certain | 3 | `808b7ad4`–`808b7c0c` | [funzioni-04](funzioni-04.md) |
