# USB, PTP e stampa

[Inizio](../README.md)

Collegamento al computer (PTP e archivio di massa), PictBridge e ordini di stampa DPOF. Vedi anche [USB e PTP](../usb-ptp.md).

**1.178 funzioni**, 233 KB di codice.

## Funzioni studiate a mano

| Funzione | Cosa fa | Pagina |
|---|---|---|
| `PtpSendObjectInfoHandler` | Gestisce i comandi 0x100C e 0x9005 | [funzioni-03](funzioni-03.md) |
| `PtpSendObjectHandler` | Gestisce i comandi 0x100D e 0x9006 | [funzioni-03](funzioni-03.md) |
| `UsbClientCommand` | Legge una richiesta USB: comando e parametro in `wValue` | [funzioni-03](funzioni-03.md) |
| `UsbVendorCommandThread` | Riceve i comandi del [controllo remoto](../controllo-remoto-usb.md) | [funzioni-03](funzioni-03.md) |
| `CommandDispatch` | Esegue un comando del [controllo remoto](../controllo-remoto-usb.md) | [funzioni-03](funzioni-03.md) |
| `OnMonitorCmd` | Passa un testo al monitor di debug | [funzioni-03](funzioni-03.md) |
| `OnUpgradeFlashFromCard` | **Avvia la scrittura del firmware dalla scheda** | [funzioni-03](funzioni-03.md) |

## Funzioni più richiamate

`AppGetUsbPhy` (39), `AppDpofSetLastError` (33), `Printf_PTP` (29), `PtpDbGetObject` (23), `DpofDbGetDb` (20), `AgentsGetCaps` (19), `DpofJGetJobType` (18), `HostClientRead` (18), `UsbDeviceWrite` (17), `UsbHostControlTransfer` (16), `PtpDbLock` (16), `PtpDbUnlock` (16)

## Funzioni più grandi

`UfiCmdHandler` (6.004 byte), `UsbDeviceOnStdSetup` (3.872 byte), `PtpResponder` (2.924 byte), `HCE_PCConstructor` (2.464 byte), `UsbHostDeviceOpen` (2.400 byte), `DpsInitiateStartJob` (2.128 byte), `DpofJFlushJob` (1.932 byte), `WusbDeviceOnStdMmcReceive` (1.524 byte), `GetObjectPropertyValue` (1.420 byte), `UsbDcIsr` (1.416 byte), `DpofPParseJobLine` (1.396 byte), `PtpEPControlListener` (1.380 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Os/Dpof/DpofJob.c | file certo | 15 | `802b2c5c`–`802b397c` | [funzioni-01](funzioni-01.md) |
| Os/Dpof/DpofSrc.c | file certo | 4 | `802b3ba4`–`802b3f2c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Dpof/DpofSrc.c e Os/Dpof/DpofFile.c | dedotto | 16 | `802b3fe0`–`802b505c` | [funzioni-01](funzioni-01.md) |
| Os/Dpof/DpofFile.c | file certo | 10 | `802b57e8`–`802b5cf0` | [funzioni-01](funzioni-01.md) |
| Tra Os/Dpof/DpofFile.c e Os/Dpof/DpofReader.c | dedotto | 11 | `802b5e38`–`802b694c` | [funzioni-01](funzioni-01.md) |
| Os/Dpof/DpofReader.c | file certo | 6 | `802b6d10`–`802b77ac` | [funzioni-01](funzioni-01.md) |
| Tra Os/Dpof/DpofReader.c e Os/Dpof/DpofDb.c | dedotto | 3 | `802b799c`–`802b7d98` | [funzioni-01](funzioni-01.md) |
| Os/Dpof/DpofDb.c | file certo | 30 | `802b7e80`–`802b9478` | [funzioni-01](funzioni-01.md) |
| Tra Os/Dpof/DpofDb.c e Os/Dpof/DpofUtil.c | dedotto | 3 | `802b9724`–`802b9838` | [funzioni-01](funzioni-01.md) |
| Os/Dpof/DpofUtil.c | file certo | 28 | `802b98c4`–`802bab4c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Dpof/DpofUtil.c e Os/Usb/Usb2\_0/Device/DriverWired.c | dedotto | 11 | `802babe0`–`802bbc80` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Device/DriverWired.c | file certo | 1 | `802bbe2c`–`802bbe2c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Usb/Usb2\_0/Device/DriverWired.c e Os/Usb/Usb2\_0/Device/Scan.c | dedotto | 8 | `802bbf28`–`802bc1cc` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Device/Scan.c | file certo | 2 | `802bc204`–`802bc470` | [funzioni-01](funzioni-01.md) |
| Tra Os/Usb/Usb2\_0/Device/Scan.c e Os/Usb/Usb2\_0/Device/Transfer.c | dedotto | 10 | `802bc6e4`–`802bd054` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Device/Transfer.c | file certo | 6 | `802bd080`–`802bd53c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Usb/Usb2\_0/Device/Transfer.c e Os/Usb/Usb2\_0/Device/Standard.c | dedotto | 10 | `802bd614`–`802bd8d8` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Device/Standard.c | file certo | 14 | `802bd928`–`802be47c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Usb/Usb2\_0/Device/Standard.c e Os/Usb/Usb2\_0/Device/Descriptor.c | dedotto | 5 | `802bf39c`–`802bfc00` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Device/Descriptor.c | file certo | 14 | `802bfc54`–`802c0a14` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Device/Usb.c | file certo | 1 | `802c0ab0`–`802c0ab0` | [funzioni-01](funzioni-01.md) |
| Tra Os/Usb/Usb2\_0/Device/Usb.c e Os/Usb/Usb2\_0/Device/Device.c | dedotto | 11 | `802c0d28`–`802c1224` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Device/Device.c | file certo | 1 | `802c1258`–`802c1258` | [funzioni-01](funzioni-01.md) |
| Tra Os/Usb/Usb2\_0/Device/Device.c e Os/Usb/Usb2\_0/Device/OpenWired.c | dedotto | 5 | `802c13b8`–`802c163c` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Device/OpenWired.c | file certo | 1 | `802c16b0`–`802c16b0` | [funzioni-01](funzioni-01.md) |
| Tra Os/Usb/Usb2\_0/Device/OpenWired.c e Os/Usb/Usb2\_0/Host/Transfer.c | dedotto | 12 | `802c17a4`–`802c20cc` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Host/Transfer.c | file certo | 1 | `802c2170`–`802c2170` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Host/Open.c | file certo | 9 | `802c22e0`–`802c2a54` | [funzioni-01](funzioni-01.md) |
| Tra Os/Usb/Usb2\_0/Host/Open.c e Os/Usb/Usb2\_0/Host/Utility.c | dedotto | 3 | `802c33b4`–`802c33d8` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Host/Utility.c | file certo | 1 | `802c3450`–`802c3450` | [funzioni-01](funzioni-01.md) |
| Tra Os/Usb/Usb2\_0/Host/Utility.c e Os/Usb/Usb2\_0/Host/Driver.c | dedotto | 12 | `802c34f4`–`802c3ed0` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Host/Driver.c | file certo | 1 | `802c40d8`–`802c40d8` | [funzioni-01](funzioni-01.md) |
| Tra Os/Usb/Usb2\_0/Host/Driver.c e Os/Usb/Usb2\_0/Host/ControlTransfer.c | dedotto | 12 | `802c4234`–`802c48c8` | [funzioni-01](funzioni-01.md) |
| Os/Usb/Usb2\_0/Host/ControlTransfer.c | file certo | 1 | `802c4914`–`802c4914` | [funzioni-01](funzioni-01.md) |
| USB host: richieste standard | dedotto | 16 | `802c4c5c`–`802c558c` | [funzioni-01](funzioni-01.md) |
| Collegamento a PC e stampante | dedotto | 16 | `8032c944`–`8032d95c` | [funzioni-01](funzioni-01.md) |
| Funzioni sparse | dedotto | 9 | `806ff740`–`806ff870` | [funzioni-01](funzioni-01.md) |
| Coach/OpenFW/10p/HceMtp.c | file certo | 21 | `80700c80`–`80702280` | [funzioni-01](funzioni-01.md) |
| Tra Coach/OpenFW/10p/HceMtp.c e Coach/OpenFW/10p/HceMtpPtpDb.c | dedotto | 15 | `807022e0`–`807025ec` | [funzioni-01](funzioni-01.md) |
| Coach/OpenFW/10p/HceMtpPtpDb.c | file certo | 9 | `807026a8`–`807032cc` | [funzioni-01](funzioni-01.md) |
| Tra Coach/OpenFW/10p/HceMtpPtpDb.c e Coach/OpenFW/10p/HcePtp.c | dedotto | 3 | `807034b0`–`80703564` | [funzioni-01](funzioni-01.md) |
| Coach/OpenFW/10p/HcePtp.c | file certo | 3 | `807035f4`–`80703a9c` | [funzioni-01](funzioni-01.md) |
| Tra Coach/OpenFW/10p/HcePtp.c e Coach/OpenFW/10p/HcePtpPacket.c | dedotto | 42 | `80703b00`–`80703fb8` | [funzioni-02](funzioni-02.md) |
| Coach/OpenFW/10p/HcePtpPacket.c | file certo | 75 | `80704004`–`807073d4` | [funzioni-02](funzioni-02.md) |
| Tra Coach/OpenFW/10p/HcePtpPacket.c e Coach/OpenFW/10p/HceUfi.c | dedotto | 7 | `807075c4`–`80707824` | [funzioni-02](funzioni-02.md) |
| Coach/OpenFW/10p/HceUfi.c | file certo | 1 | `80707878`–`80707878` | [funzioni-02](funzioni-02.md) |
| Archivio di massa | dedotto | 6 | `80707c08`–`80707f90` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Agents/Ptp/Standard/PtpStandard.c | file certo | 15 | `807e9838`–`807eacdc` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Zagents/Agents/Ptp/Standard/PtpStandard.c e Zcam/Zagents/Agents/Ptp/Standard/PtpStandardVendor.c | dedotto | 9 | `807eb848`–`807ebec4` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Agents/Ptp/Standard/PtpStandardVendor.c | file certo | 1 | `807ebefc`–`807ebefc` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Zagents/Agents/Ptp/Standard/PtpStandardVendor.c e Zcam/Zagents/Commands/AppDps.c | dedotto | 2 | `807ec1ac`–`807ec1b8` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Commands/AppDps.c | file certo | 8 | `807ec1e8`–`807ec99c` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Zagents/Commands/AppDps.c e Zcam/Zagents/Services/DpsStandard.c | dedotto | 8 | `807ecbe4`–`807ecdd0` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Services/DpsStandard.c | file certo | 33 | `807ecdd8`–`807f0170` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Zagents/Services/DpsStandard.c e Zcam/Zagents/Server/Agent.c | dedotto | 18 | `807f0214`–`807f09bc` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Server/Agent.c | file certo | 3 | `807f0a7c`–`807f0d78` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Zagents/Server/Agent.c e Zcam/Zagents/Agents/Common/AgentsCapId.c | dedotto | 3 | `807f1124`–`807f1684` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Agents/Common/AgentsCapId.c | file certo | 3 | `807f1770`–`807f1a18` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Agents/MassStorage/Usb2\_0/DeviceMassStorage.c | file certo | 9 | `807f1c68`–`807f2410` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Zagents/Agents/MassStorage/Usb2\_0/DeviceMassStorage.c e Zcam/Zagents/Agents/MassStorage/Usb2\_0/HostMassStorage.c | dedotto | 20 | `807f27ec`–`807f342c` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Agents/MassStorage/Usb2\_0/HostMassStorage.c | file certo | 1 | `807f3478`–`807f3478` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Zagents/Agents/MassStorage/Usb2\_0/HostMassStorage.c e Zcam/Zagents/Agents/Ptp/Standard/PtpStandardDataset.c | dedotto | 44 | `807f3634`–`807f4270` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Agents/Ptp/Standard/PtpStandardDataset.c | file certo | 13 | `807f42b4`–`807f503c` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Zagents/Agents/Ptp/Standard/PtpStandardDataset.c e Zcam/Zagents/Agents/MassStorage/Usb2\_0/Ufi.c | dedotto | 9 | `807f50e4`–`807f541c` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Agents/MassStorage/Usb2\_0/Ufi.c | file certo | 17 | `807f5460`–`807f7ac0` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Zagents/Agents/MassStorage/Usb2\_0/Ufi.c e Zcam/Zagents/Commands/AppDpof.c | dedotto | 16 | `807f7c30`–`807f808c` | [funzioni-02](funzioni-02.md) |
| Zcam/Zagents/Commands/AppDpof.c | file certo | 8 | `807f8098`–`807f863c` | [funzioni-02](funzioni-02.md) |
| Tra Zcam/Zagents/Commands/AppDpof.c e Zcam/Zagents/Agents/Ptp/Standard/PtpStandardEvent.c | dedotto | 30 | `807f87c0`–`807fa8f8` | [funzioni-03](funzioni-03.md) |
| Zcam/Zagents/Agents/Ptp/Standard/PtpStandardEvent.c | file certo | 5 | `807fa944`–`807faf7c` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Zagents/Agents/Ptp/Standard/PtpStandardEvent.c e Zcam/Zagents/Agents/Common/Dispatch.c | dedotto | 13 | `807fb0e4`–`807fb6b0` | [funzioni-03](funzioni-03.md) |
| Zcam/Zagents/Agents/Common/Dispatch.c | file certo | 1 | `807fb748`–`807fb748` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Zagents/Agents/Common/Dispatch.c e Zcam/Zagents/Agents/Ptp/Standard/PtpStandardHandlers.c | dedotto | 5 | `807fb890`–`807fb9bc` | [funzioni-03](funzioni-03.md) |
| Zcam/Zagents/Agents/Ptp/Standard/PtpStandardHandlers.c | file certo | 21 | `807fb9ec`–`807fe014` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Zagents/Agents/Ptp/Standard/PtpStandardHandlers.c e Zcam/Zagents/Agents/Ptp/Standard/PtpStandardDb.c | dedotto | 10 | `807fe1cc`–`807fe37c` | [funzioni-03](funzioni-03.md) |
| Zcam/Zagents/Agents/Ptp/Standard/PtpStandardDb.c | file certo | 39 | `807fe438`–`80800bb4` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Zagents/Agents/Ptp/Standard/PtpStandardDb.c e Zcam/Zagents/Agents/Ptp/Standard/PtpStandardControl.c | dedotto | 4 | `80800c94`–`80800cd8` | [funzioni-03](funzioni-03.md) |
| Zcam/Zagents/Agents/Ptp/Standard/PtpStandardControl.c | file certo | 1 | `80800e4c`–`80800e4c` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Zagents/Agents/Ptp/Standard/PtpStandardControl.c e Zcam/Zagents/Commands/AppPtp.c | dedotto | 1 | `808013b0`–`808013b0` | [funzioni-03](funzioni-03.md) |
| Zcam/Zagents/Commands/AppPtp.c | file certo | 1 | `80801468`–`80801468` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Zagents/Commands/AppPtp.c e Zcam/Zagents/Agents/Usb/Usb.c | dedotto | 43 | `8080151c`–`808023f8` | [funzioni-03](funzioni-03.md) |
| Zcam/Zagents/Agents/Usb/Usb.c | file certo | 4 | `80802448`–`8080257c` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Zagents/Agents/Usb/Usb.c e Zcam/Zagents/Agents/Common/OnCmd.c | dedotto | 29 | `80802630`–`808032f4` | [funzioni-03](funzioni-03.md) |
| Zcam/Zagents/Agents/Common/OnCmd.c | file certo | 185 | `80803348`–`80807b78` | [funzioni-03](funzioni-03.md) |
| Tra Zcam/Zagents/Agents/Common/OnCmd.c e Zcam/Zagents/Agents/Ptp/Standard/PtpStandardUtil.c | dedotto | 8 | `80807c24`–`80807d84` | [funzioni-03](funzioni-03.md) |
| Zcam/Zagents/Agents/Ptp/Standard/PtpStandardUtil.c | file certo | 4 | `80807db4`–`80808128` | [funzioni-04](funzioni-04.md) |
| Tra Zcam/Zagents/Agents/Ptp/Standard/PtpStandardUtil.c e Hce/3A/ADScene/ADScene\_Tripod.c | dedotto | 1 | `808082f0`–`808082f0` | [funzioni-04](funzioni-04.md) |
| Zcam/Zagents/Api/ApiDpof.c | file certo | 18 | `808b7318`–`808b7768` | [funzioni-04](funzioni-04.md) |
| Tra Zcam/Zagents/Api/ApiDpof.c e Zcam/Zagents/Api/ApiDps.c | dedotto | 11 | `808b77ec`–`808b7a8c` | [funzioni-04](funzioni-04.md) |
| Zcam/Zagents/Api/ApiDps.c | file certo | 3 | `808b7ad4`–`808b7c0c` | [funzioni-04](funzioni-04.md) |
