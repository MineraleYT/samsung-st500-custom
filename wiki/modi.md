# Camera modes

[Home](README.md)

Table `asHCEModes`: each row has five addresses. This page shows three: start, entry and exit function. The other two are the key tables, described in the [interface study](../analisi/studio/interfaccia.md) together with the menus. The last mode used is saved in configuration entry `0x3c`.

| Mode | Start | Entry | Exit | Note |
|---|---|---|---|---|
| `01` | — | [`HCE_PowerOff`](modi/funzioni-01.md) | — | Power off |
| `02` | [`HCE_EasyInit`](modi/funzioni-01.md) | [`HCE_EasyConstructor`](modi/funzioni-01.md) | [`HCE_EasyDestructor`](modi/funzioni-01.md) |  |
| `03` | [`HCE_ProgramInit`](modi/funzioni-01.md) | [`HCE_ProgramConstructor`](modi/funzioni-01.md) | [`HCE_ProgramDestructor`](modi/funzioni-01.md) |  |
| `04` | [`HCE_ShakeFreeInit`](modi/funzioni-01.md) | [`HCE_ShakeFreeConstructor`](modi/funzioni-01.md) | [`HCE_ShakeFreeDestructor`](modi/funzioni-01.md) |  |
| `05` | [`HCE_SmartAutoInit`](modi/funzioni-01.md) | [`HCE_SmartAutoConstructor`](modi/funzioni-01.md) | [`HCE_SmartAutoDestructor`](modi/funzioni-01.md) |  |
| `06` | [`HCE_BeautyShotInit`](modi/funzioni-01.md) | [`HCE_BeautyShotConstructor`](modi/funzioni-01.md) | [`HCE_BeautyShotDestructor`](modi/funzioni-01.md) |  |
| `07` | [`HCE_AngleShotInit`](modi/funzioni-01.md) | [`HCE_AngleShotConstructor`](modi/funzioni-01.md) | [`HCE_AngleShotDestructor`](modi/funzioni-01.md) |  |
| `08` | [`HCE_NightSceneInit`](modi/funzioni-01.md) | [`HCE_NightSceneConstructor`](modi/funzioni-01.md) | [`HCE_NightSceneDestructor`](modi/funzioni-01.md) |  |
| `09` | [`HCE_PortSceneInit`](modi/funzioni-01.md) | [`HCE_PortSceneConstructor`](modi/funzioni-01.md) | [`HCE_PortSceneDestructor`](modi/funzioni-01.md) |  |
| `0a` | [`HCE_ChildrenInit`](modi/funzioni-01.md) | [`HCE_ChildrenConstructor`](modi/funzioni-01.md) | [`HCE_ChildrenDestructor`](modi/funzioni-01.md) |  |
| `0b` | [`HCE_LandscapeInit`](modi/funzioni-01.md) | [`HCE_LandscapeConstructor`](modi/funzioni-01.md) | [`HCE_LandscapeDestructor`](modi/funzioni-01.md) |  |
| `0c` | [`HCE_Close_upInit`](modi/funzioni-01.md) | [`HCE_Close_upConstructor`](modi/funzioni-01.md) | [`HCE_Close_upDestructor`](modi/funzioni-01.md) |  |
| `0d` | [`HCE_TextInit`](modi/funzioni-01.md) | [`HCE_TextConstructor`](modi/funzioni-01.md) | [`HCE_TextDestructor`](modi/funzioni-01.md) |  |
| `0e` | [`HCE_SunsetInit`](modi/funzioni-01.md) | [`HCE_SunsetConstructor`](modi/funzioni-01.md) | [`HCE_SunsetDestructor`](modi/funzioni-01.md) |  |
| `0f` | [`HCE_DawnInit`](modi/funzioni-01.md) | [`HCE_DawnConstructor`](modi/funzioni-01.md) | [`HCE_DawnDestructor`](modi/funzioni-01.md) |  |
| `10` | [`HCE_BacklightInit`](modi/funzioni-01.md) | [`HCE_BacklightConstructor`](modi/funzioni-01.md) | [`HCE_BacklightDestructor`](modi/funzioni-01.md) |  |
| `11` | [`HCE_FireworksInit`](modi/funzioni-01.md) | [`HCE_FireworksConstructor`](modi/funzioni-01.md) | [`HCE_FireworksDestructor`](modi/funzioni-01.md) |  |
| `12` | [`HCE_BeachSnowInit`](modi/funzioni-01.md) | [`HCE_BeachSnowConstructor`](modi/funzioni-01.md) | [`HCE_BeachSnowDestructor`](modi/funzioni-01.md) |  |
| `13` | [`HCE_SelfshotInit`](modi/funzioni-01.md) | [`HCE_SelfshotConstructor`](modi/funzioni-01.md) | [`HCE_SelfshotDestructor`](modi/funzioni-01.md) | Self-portrait, hidden |
| `17` | [`HCE_GuideInit`](modi/funzioni-01.md) | [`HCE_GuideConstructor`](modi/funzioni-01.md) | [`HCE_GuideDestructor`](modi/funzioni-01.md) | Guide, hidden |
| `18` | [`HCE_VideoClipInit`](modi/funzioni-01.md) | [`HCE_VideoClipConstructor`](modi/funzioni-01.md) | [`HCE_VideoClipDestructor`](modi/funzioni-01.md) |  |
| `19` | [`HCE_VoiceRECInit`](modi/funzioni-01.md) | [`HCE_VoiceRECConstructor`](modi/funzioni-01.md) | [`HCE_VoiceRECDestructor`](modi/funzioni-01.md) | Voice recorder |
| `1f` | [`HCE_PlaybackInit`](riproduzione/funzioni-02.md) | [`HCE_PlaybackConstructor`](riproduzione/funzioni-02.md) | [`HCE_PlaybackDestructor`](riproduzione/funzioni-02.md) | Playback |
| `20` | [`HCE_ViewImageInit`](riproduzione/funzioni-01.md) | [`HCE_ViewImageConstructor`](riproduzione/funzioni-01.md) | [`HCE_ViewImageDestructor`](riproduzione/funzioni-01.md) | Thumbnails and multiple selection |
| `21` | — | [`HCE_PZoomConstructor`](riproduzione/funzioni-02.md) | [`HCE_PZoomDestructor`](riproduzione/funzioni-02.md) | Zoomed photo |
| `22` | — | [`HCE_PAviConstructor`](riproduzione/funzioni-02.md) | [`HCE_PAviDestructor`](riproduzione/funzioni-02.md) | Video playback |
| `23` | — | [`HCE_PCConstructor`](usb/funzioni-01.md) | [`HCE_PCDestructor`](usb/funzioni-01.md) | Computer connection |
| `24` | [`HCE_SetupInit`](modi/funzioni-01.md) | [`HCE_SetupConstructor`](modi/funzioni-01.md) | [`HCE_SetupDestructor`](modi/funzioni-01.md) | Settings |
| `25` | [`HCE_SetupTestInit`](modi/funzioni-01.md) | [`HCE_SetupTestConstructor`](modi/funzioni-01.md) | [`HCE_SetupTestDestructor`](modi/funzioni-01.md) | Production test setup |
| `26` | — | [`HCE_TestConstructor`](fabbrica/funzioni-01.md) | — | Factory tests: do not open |

## What decides the mode at power on

[`S_CheckMode`](avvio/funzioni-01.md):

- USB cable connected → `23` ([`HCE_ChangeHCEMode4Bootup`](modi/funzioni-01.md) goes through `26` first);
- configuration entries `0x5b` = `51` and `0x5c` = `ae` → `25`, production test;
- switched on with Play → `1f`;
- otherwise the last shooting mode (`02`–`18` or `1b`–`1d`), or `02` if not valid. The voice recorder (`19`) is not accepted;
- entry `0xd1` = 1 → `02`, with the front display demo.

## Key combinations to avoid

| When | Keys | Effect in the code |
|---|---|---|
| Power on with card | Tele + half shutter | [`RestoreADJData`](aggiornamento/funzioni-01.md): tries to replace the calibration with files from the card, then **deletes those files from the card** |
| Power on | Wide + half shutter | Service menu: it can update at once or change the calibration. See [configuration](../analisi/studio/configurazione.md#hidden-service-menu-avoid) |
| Power on with Play, no card | Wide + half shutter | **Formats the internal memory** |
| Power off | Wide + half shutter | [`HCE_PowerOff`](modi/funzioni-01.md): enables the production test, **resets the settings and deletes the photos in the internal memory** |
| Power off | Tele + half shutter | [`HCE_PowerOff`](modi/funzioni-01.md): turns off the front display demo |

The power off combinations do not work when the camera was switched on directly in playback (`gSYSTEM+0x14` = 4, deduced).
