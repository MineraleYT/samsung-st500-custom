# USB and PTP

[Home](README.md) · [USB area](usb/README.md)

Table built by `PtpHandlersInit`. In PTP mode the camera announces the same codes.

| Code | Operation | Function |
|---|---|---|
| `0x1001` | Device information | [`PtpGetDeviceInfoHandler`](usb/funzioni-03.md) |
| `0x1002` | Open session | [`PtpOpenSessionHandler`](usb/funzioni-03.md) |
| `0x1003` | Close session | [`PtpCloseSessionHandler`](usb/funzioni-03.md) |
| `0x1004` | List of memories | [`PtpGetStorageIDsHandler`](usb/funzioni-03.md) |
| `0x1005` | Memory information | [`PtpGetStorageInfoHandler`](usb/funzioni-03.md) |
| `0x1006` | Number of objects | [`PtpGetNumObjectsHandler`](usb/funzioni-03.md) |
| `0x1007` | List of objects | [`PtpGetObjectHandlesHandler`](usb/funzioni-03.md) |
| `0x1008` | Object information | [`PtpGetObjectInfoHandler`](usb/funzioni-03.md) |
| `0x1009` | Download object | [`PtpGetObjectHandler`](usb/funzioni-03.md) |
| `0x100A` | Download thumbnail | [`PtpGetThumbHandler`](usb/funzioni-03.md) |
| `0x100B` | Delete object | [`PtpDeleteObjectHandler`](usb/funzioni-03.md) |
| `0x100C` | Announce a file | [`PtpSendObjectInfoHandler`](usb/funzioni-03.md) |
| `0x100D` | Send a file | [`PtpSendObjectHandler`](usb/funzioni-03.md) |
| `0x100F` | Format memory | [`PtpFormatStoreHandler`](usb/funzioni-03.md) |
| `0x1012` | Protect object | [`PtpSetObjectProtectionHandler`](usb/funzioni-03.md) |
| `0x101B` | Download part of an object | [`PtpGetObjectHandler`](usb/funzioni-03.md) |
| `0x9005` | Like 0x100C, "EK" variant | [`PtpSendObjectInfoHandler`](usb/funzioni-03.md) |
| `0x9006` | Like 0x100D, "EK" variant | [`PtpSendObjectHandler`](usb/funzioni-03.md) |

## What it means

- **`0x9005` and `0x9006` are not hidden control commands:** they point to the same functions that receive a file. `0x9005` also checks that the name is not empty and that the file does not exist yet.
- **Shooting from the computer (`0x100E`) is not in the table**, and the camera does not announce it.
- `HcePtpVendorDevicePropHandler`, meant for custom properties, is empty.
- `0x1014`–`0x1016` (properties) are announced by the camera but not registered in this function; the camera declares zero properties.
