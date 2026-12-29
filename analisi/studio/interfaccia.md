# Interface, modes, menus, playback, video, audio and album

Global ST500 firmware 1008241. Read from the code; the menu lists come from running the menu, setting and video functions in a small emulator. ISO 6400 and the hidden modes were later tested in RAM: see [prove-usb.md](prove-usb.md).

Mode, entry and message numbers are hexadecimal. Facts without a mark are seen in the code; *(deduced)* and *(unknown)* are marked. Messages and parameters: [messaggi-parametri.md](messaggi-parametri.md).

## Summary

- The original menu hides **ISO 6400**: the exposure code accepts it, the menu stops at 3200.
- Two complete shooting modes are not reachable from any menu: **Self-portrait** (`13`) and **Guide** (`17`).
- 60 fps video only at 320 × 240. Videos are limited to 20 minutes and 4 GB.
- `PW_RES.BIN` is decoded: 1388 images, 895 texts in 26 languages, one TrueType font. Extractor: [pw_res.py](pw_res.py).

## 1. Main flow

### Start-up

1. `HceProc` @800879a8 creates the thread `HceMain`.
2. `HceMain` @800869e8 waits for the first boot parts, loads the resources and sets the first mode.
3. `S_CheckMode` @80002f4c chooses that mode.
4. `HCE_ChangeHCEMode4Bootup` @80738d40 enters it and checks card, full memory and USB cable. With the cable it goes through `26` before `23`.

| Condition | First mode |
|---|---|
| USB cable connected | `23` |
| Entries `5b` = `51` and `5c` = `ae` | `25`, production test |
| Switched on with Play | `1f` |
| Otherwise | the last mode, entry `3c`, if between `2` and `18` or `1b` and `1d` |
| Invalid saved value | `2`, Auto |
| Entry `d1` = 1 | `2`, with the front display demo |

### Main loop

`HceMain` repeats these steps:

1. If a new mode was requested, calls `HCE_ChangeHCEMode` @807380f4.
2. Passes the keys to the mode's handler, with `HCE_PrimOnButtonNotification` @80735934.
3. Reads messages with `DequeueingHMQ` @8072efec and calls the right handler.

State is in `gModeStatus`: `+4` previous mode, `+6` current, `+8` next, `+b` change requested, `+d` power off.

`HCE_ChangeHCEMode` stops the flash charge, calls the old mode's exit function, loads the new row from `asHCEModes` and calls its entry function. Each row has **five** addresses: start, entry, exit, main key table, secondary key table. `HCE_Call` @8072d9fc skips empty ones.

### Keys, touch and motion

| Input | Path |
|---|---|
| Keys | messages `4300`, `5400`, `5700` → `HandleButtonMessage` @8072432c → bits in `sCurrButtons` → mode handler |
| Touch | `TSP_PostMessage` @80743320 → message `f600` → `UI_Input_TouchScreen` |
| Accelerometer | `Accel_PostMessage` @8074688c → message `ff00` → `Accel_MessageHandler` @807469a4 |

### Gestures

In playback `TSP_GestureJudge` @80745de8 recognizes 11 signs drawn with a finger. Not in shooting modes, nor with a TV connected.

| Sign | Single photo | Zoomed photo |
|---|---|---|
| → and ← | change photo | move the view |
| ↑ and ↓ | nothing | move the view |
| Four diagonals | sound only | move the view diagonally |
| X | asks to delete | nothing |
| Circle, two versions | rotates the photo, one direction each *(deduced)* | nothing |

With thumbnails only → and ← work and change page. Handlers: `UI_PB_Draft_Gesture` @807ac61c, `UI_PB_Zoom_Gesture` @807afd40, `UI_PB_Thumbnail_Gesture` @807b00c0.

### Tilt shortcuts ("Air UI")

Hold an on-screen button and tilt the camera. `Air_UI_Set_Push_Operation` @807a4694 enables it, `Air_UI_Input_Event` @807a4bb8 runs the choice. Actions are fixed in the code; which real direction gives each value is unknown.

| Accelerometer value | Shooting | Playback |
|---|---|---|
| 8 | Video (`18`) | Favorite on/off |
| 1 | Smart Auto (`5`) | Slideshow |
| 4 | Program (`3`) | Protection on/off |

In playback, with "Gesture View" on, values 2–5 scroll the photos.

### Front display

- When shooting, a tap on the camera (accelerometer event `100`) calls `Front_LCD_Self_Shot_Action` @807a5f48.
- In "Children" it can show an animation: `Front_LCD_Children_Mode_Action` @807a5bb8.
- The menu is inside "Display Set": Off, On, Function Info, Shutter Info.
- Entry `d1` = 1 starts the demo; half shutter stops it.

## 2. Modes

| Mode | Name | Reached from |
|---|---|---|
| `1` | Power off | power key |
| `2` | Auto | mode menu |
| `3` | Program | mode menu |
| `4` | DUAL IS | mode menu |
| `5` | Smart Auto | mode menu |
| `6`–`12` | Beauty, Frame Guide, Night, Portrait, Children, Landscape, Close Up, Text, Sunset, Dawn, Backlight, Fireworks, Beach & Snow | scene menu |
| `13` | Self-portrait | **no menu** |
| `14`–`16` | empty | — |
| `17` | Guide | **no menu** |
| `18` | Video | mode menu |
| `19` | Voice recorder | "Voice" → Record *(deduced)* |
| `1a`–`1e` | empty | — |
| `1f` | Playback | Play key |
| `20` | Thumbnails and multiple selection | playback |
| `21` | Zoomed photo | zoom lever in playback |
| `22` | Video playback | playback |
| `23` | USB connection | cable |
| `24` | Settings | menu |
| `25` | Production test setup | entries `5b` and `5c` |
| `26` | Factory tests | factory code |
| `27` | empty, but still checked by the code | — |

### Modes `20` to `26`

- **`20`**, `HCE_ViewImageConstructor` @80333dd8. Grids of 9 or 16 photos and multiple choice for deleting, protecting and printing.
- **`21`**, `HCE_PZoomConstructor` @8033e7bc. `ImageDzoom_Trimming` @8033ed80 saves the crop.
- **`22`**, `HCE_PAviConstructor` @80341ba4. `AVI_Trimming` @803414c8 cuts a piece.
- **`23`**, `HCE_PCConstructor` @8032d95c. Turns the sensor off, closes the lens and checks entry `18`: 0 automatic, 1 computer, 2 printer. Automatic waits 10 seconds, then asks. If `9d` = 1 it also shows the PC software disk, `C:\cd.iso`.
- **`24`**, `HCE_SetupConstructor` @8073d68c. First checks for `i:\qa.txt`, which starts a language test.
- **`25`**, `HCE_SetupTestConstructor` @8073d8ac. Clears language and TV, then goes to `24`. Entries `5b`/`5c` call it at every power on.
- **`26`**, `HCE_TestConstructor` @80367140. Moves the lens, tests the stabilizer and looks for factory scripts. **Do not open it.**

### Hidden modes

- **Self-portrait** (`13`, `HCE_SelfshotConstructor` @8073d11c) and **Guide** (`17`, `HCE_GuideConstructor` @8073c450) are complete. Guide uses the same base scene as Program. Both opened and took photos in the RAM test.
- `HCE_ManualConstructor` @8073c534, `HCE_FoodConstructor` @8073c86c and `HCE_RestaurantConstructor` @8073caa8 exist, but nothing calls them. `HCE_FunConstructor` @8073c400 is empty.
- "Manual" here is a copy of the base mode, without manual times and apertures.
- Entry `3c` accepts `13` and `17` at power on, but also `14`–`16` and `1b`–`1d`, which are empty rows. **Do not use those:** the camera might start without an interface.

## 3. Menu map

`ui_make_menu_data_level1` @80762eb0 chooses the items, `ui_make_menu_data_level2` @80765d58 the values. `ui_make_menu_data_setup1` @8076902c and `ui_make_menu_data_setup2` @8076a180 do the same for the settings. Tables `PreviewSetHandlerFunction` @80634c6c and `MenuSetupHandlerFunction` @806355ac link items to the functions that apply them.

**Mind the numbers:** menu values start from 1, configuration values from 0.

### Items per mode

Every mode has Focus, Timer and Display Set, unless noted.

| Mode | Other items |
|---|---|
| Smart Auto | Flash, Photo Size. No Focus |
| Auto | Flash, Focus Area, Face Detection, Photo Size, Quality, Photo Style, OIS, Voice |
| Program | as Auto, plus EV, White Balance, ISO, ACB, Metering, Drive, Image Adjust |
| DUAL IS | Flash, EV, White Balance, Focus Area, Face Detection, Photo Size, Quality, Metering, Photo Style, Voice |
| Video | EV, White Balance, Movie Size, Frame Rate, Metering, Photo Style, OIS, Voice |
| Beauty | Flash, Face Tone, Face Retouch, Focus Area, Face Detection, Photo Size, Quality, OIS, Voice |
| Frame Guide | Flash, Photo Size, Voice |
| Night | Flash, Focus Area, Photo Size, Quality, Long Time Shutter, OIS, Voice |
| Portrait | Flash, Focus Area, Face Detection, Photo Size, Quality, Photo Style, OIS, Voice |
| Children | as Portrait, plus Drive (Single, Continuous) |
| Landscape, Close Up | Flash, Focus Area, Photo Size, Quality, Photo Style, OIS, Voice |
| Text, Sunset, Dawn, Backlight | Flash, Focus Area, Photo Size, Quality, OIS, Voice |
| Fireworks | Flash, Focus Area, Photo Size, Quality, Voice |
| Beach & Snow | Flash, Focus Area, Face Detection, Photo Size, Quality, OIS, Voice |

### Shooting items

"Entry" is the configuration number.

| Menu | Values, in menu order | Entry | Function |
|---|---|---|---|
| Scene | the 13 scenes | `8` | `SetSceneMode` @80732fc8 |
| Flash | Off, Auto, Red-eye, Fill in, Slow Sync, Red-eye Fix | `34` | `SetFlashMode` @807329ac |
| Focus | Normal, Auto Macro, Macro, Super Macro | `7b` | `SetFocusZone` @807327c8 |
| Timer | Off, 10 s, 2 s, Double, Motion | RAM only | `SetSelfTimer` @80732a8c |
| Display Set | information and front display | `6e`; front part RAM only | `SetOSDMode` @807333bc, `SetFrontDisplayInfo` @80732e08 |
| Face Tone | 3 levels | RAM only | `Set_FD_Tone_Level` @8073397c |
| Face Retouch | 3 levels | RAM only | `Set_FD_Retouch_Level` @8073396c |
| EV | −2 to +2 *(deduced)* | `29` | `SetExposure` @80732904 |
| White Balance | Auto, Daylight, Cloudy, Fluorescent H, Fluorescent L, Tungsten, Custom | `28` | `SetWhiteBalance` @807328ec |
| ISO | Auto, 80, 100, 200, 400, 800, 1600, 3200 | `27` | `SetISO` @807328b8 |
| Focus Area | Center, Multi, One Touch, Smart Touch | `1f` | `SetAutoFocus` @80732f00 |
| Face Detection | Off, Normal, Smile Shot, Blink Detection, Smart Face Recognition, Face List, My Star | `90`, copy in `9f` | `Set_FDMode` @8073379c |
| Photo Size | 4000×3000, 3984×2656, 3840×2160, 3264×2448, 2560×1920, 2048×1536, 1920×1080, 1024×768 | `2a` | `SetSize` @80732400 |
| Quality | Super Fine, Fine, Normal | `2b` | `SetQuality` @807326bc |
| ACB | Off, On | `8c` | `SetACB` @807339c4 |
| Metering | Multi, Spot, Center-weighted | `2c` | `SetMeter` @8073277c |
| Drive | Single, Continuous, Motion Capture, AEB | `83`; in Children `94` | `SetShootMode` @807334c0 |
| Photo Style | Normal, Soft, Vivid, Forest, Retro, Cool, Calm, Classic, Negative, Custom RGB | `8a`; R, G, B in `24`, `25`, `26` | `SetPhotoStylePicker` @807339f0, `SetRGB_Red` @807331e8, `SetRGB_Green` @80733220, `SetRGB_Blue` @80733258 |
| Image Adjust | sharpness, contrast, saturation | `2e`, `6a`, `6b` | `SetSharpness` @80732884, `Set_Contrast` @807331ac, `SetSaturation_Level` @8073452c |
| OIS | Off, On | `8f` | `SetOISStatus` @80732b9c |
| Voice (photo) | Off, Memo, Record | RAM only | `SetVoiceMemo` @80732ad8 |
| Movie Size | 1280×720 HQ, 1280×720, 640×480, 320×240 | `9` | `SetVideoSize` @80732fd8 |
| Frame Rate | 60, 30, 15 | `a` | `SetFrameRate` @807330dc |
| Voice (video) | Off, On | `c` | `SetVoiceMute` @80733b38 |
| Long Time Shutter | aperture and time, up to 16 s | `59` and `58` | `SetIrisIndex` @80733290, `SetShSpeedIndex` @80733b8c |

Some values appear only under certain conditions:

- **Face Detection.** Smart Face Recognition and My Star need a card; My Star also needs room for at least 5 photos; Face List at least one registered face. With "One Touch" only Off and Normal remain.
- **Smart Touch.** Needs no digital zoom, Normal style, single shot and no advanced face recognition.
- **Drive.** Motion Capture needs room for 30 photos, AEB for 3. Power off sets entry `83` back to 0, so bursts are not remembered.
- **Photo Style.** Soft and Vivid need centered saturation, Negative centered contrast. Applying a style other than Custom sets R, G and B back to 8.

### Settings

| Group | Menu | Values | Entry | Function |
|---|---|---|---|---|
| Sound | Volume | Off, Low, Medium, High | `14` | `SetSound` @80732d30 |
| | Haptic Strength | Low, Medium, High | `93` | `SetHapticStrength` @80732d18 |
| | Haptic & Sound | Off, Haptic, Sound, All | `1d` | `SetBeepSound` @80732ee0 |
| | Shutter Sound | Off, 1, 2, 3 | `1b` | `SetShutterSound` @80732e90 |
| | Start Sound | Off, 1, 2, 3 | `1a` | `SetStartUpSound` @80732e34 |
| | AF Sound | Off, On | `1e` | `SetAFSound` @80732d94 |
| Display | Language | 25 languages | `f` | `SetLanguage` @80732c58 |
| | Function Description | Off, On | `92` | `SetFnDescription` @8073398c |
| | Start Image | Off, Logo, User Image | `19` | `SetStartUpImage` @80732e24 |
| | Grid Line | 2×2, 3×3, +, X | `98` | `SetgGrideLine` @80732e14 |
| | Display Brightness | Auto, Dark, Normal, Bright | `15` | `SetLCDBrightness` @80732d54 |
| | Quick View | Off, 0.5 s, 1 s, 3 s | `17` | `SetQuickView` @80732da4 |
| | Power Save | Off, On | `1c` | `SetLCDSave` @807333d4 |
| Camera | Format, Reset | No, Yes | — | `SetFormat` @80734280, `SetResetAll` @80733e2c |
| | Date & Time | date and format | `2`, `10` | `SetSysDateYear` @8073005c, `SetDateType` @80732c68 |
| | Time Zone | zone and daylight saving | `b7`, `b8` | `SetWorldTime` @80733ae0, `SetSummerTime` @80732d84 |
| | File No. | Reset, Series | `d` | `SetFileName` @80732c08 |
| | Auto Rotate | Off, On | `99` | `SetAutoRotate` @807332f8 |
| | Imprint | Off, Date, Date & Time | `11` | `SetImprint` @80732c78 |
| | Auto Power Off | Off, 1, 3, 5, 10 min | `e` | `SetAutoPowerOff` @80732c48 |
| | AF Lamp | Off, On | `13` | `SetAFAux` @807332d8 |
| | Video Out | NTSC, PAL | `16` | `SetVideoOut` @80733cc4 |
| | USB | Auto, Computer, Printer | `18` | `SetUSB` @807332e8 |
| | PC Software | Off, On | `9d` | `SetBuiltinPC` @80733308 |
| | Calibration | touch | — | — |
| Playback | Smart Album | Single, 9, 16 | — | — |
| | Delete, Protect | Select, All | — | — |
| | Recycle Bin | on, off, empty | `b9` | `SetRecycleBin` @8033c404 |
| | Voice memo, DPOF, Copy to Card | — | — | — |
| | Gesture View | Off, On | `a1` | `SetGestureView` @807344e4 |

The first start shows only Language, Date & Time, Time Zone and Calibration.

### Items in the code but not in the menus

| Item | What is seen | Notes |
|---|---|---|
| **ISO 6400** | `AeGetSystemISO` @801c5730 accepts 8 in entry `27`; `ui_make_menu_data_level2` stops at 3200. A help text exists | Works only in Program. Added to the menu by the custom firmware |
| Self-Portrait | `SetSelfShotSound` @80732ef0 writes entry `23`; the text exists, the menu does not | Guide sound for self-portraits |
| Video "For Sharing" | text only; `ConfigMPEGCapture` @8073a554 resets sizes above 3 | no use |
| 60 fps above 320×240 | the space estimate is zero | not advised |
| Simplified Chinese | shown only with entry `30f` on | extra language |
| Anynet+, HDMI Size | menu items `b8` and `b9`, without values | no use |
| GPS, Wireless, ISO 4800, Food and Café scenes | texts or icons only | no use |

Menu numbers and configuration numbers are different series: menu `b8` and `b9` are **not** entries `b8` (daylight saving) and `b9` (recycle bin).

## 4. `PW_RES.BIN`

`_osd_init_essential` @80757040 opens `A:\PW_Res.bin`; `ResMgr_LoadResources` @80845d9c reads its tables. Little-endian.

| Offset | Block | Content |
|---|---|---|
| `0` | header | size, version `11`, block offsets |
| `20` | images | 960×240 area, 256-color palette, 1388 images |
| `13c1dc` | texts | 26 languages × 895 texts, UTF-16 |
| `22664c` | font | TrueType "Arial Unicode MS-subset", 949,480 bytes, 3025 glyphs |
| `30e34c` | widgets | 2806: 317 pages, 1051 images, 1120 buttons, 318 texts |
| `35a66c` | frames | 63 |
| `35ae54` | names | 5361 keys, codes only |

**Images** have width, height, length and options; each point is a palette number (blue, green, red order). Almost all are compressed row by row: a byte below `80` repeats the next point, one from `80` up copies the following points. Points are wider than tall *(deduced)*, so the extractor doubles the rows.

**Languages:** English, Korean, French, German, Spanish, Italian, simplified and traditional Chinese, Japanese, Russian, Portuguese, Dutch, Danish, Swedish, Finnish, Thai, Indonesian, Arabic, Czech, Polish, Hungarian, Turkish, Estonian, Lithuanian, Latvian, Persian. Hindi and Tamil have only a name.

From `analisi/studio` (command names are Italian; the file itself is not included):

```
python3 pw_res.py info
python3 pw_res.py testi 0        # texts; 0 = English, 5 = Italian
python3 pw_res.py cerca ISO      # search
python3 pw_res.py widget 100
python3 pw_res.py foglio sheet.png
python3 pw_res.py immagine 1037 icon.png
python3 pw_res.py font font.ttf
```

## 5. Playback

| Internal type | Content |
|---|---|
| 1, 2 | voice-only recordings, two variants *(deduced)* |
| 3 | photo |
| 4 | TIFF |
| 5, 6 | video |
| 7 | WAV |

Conversion: `Change_DCFType` @807564c0. `ApsDcfGetExtension` @801a6d1c knows JPG, TIF, WAV, AVI, MOV, MP4, ASF, WMV, WMA, AAC and MPG, but that does **not** mean the camera can open them.

### Photo editing

| Menu | Choices |
|---|---|
| Resize | 2560×1920, 2048×1536, 1024×768, 2592×1728, 1776×1184, 2560×1440, 1920×1080, Start Image |
| Rotate | right, left, 180° |
| Photo Style | same as shooting |
| Special Effect | Colour Filter, Elegant, Add Noise |
| Face Effect | Face Retouch, Red-eye Fix, Snow, Mosaic, Highlight |
| Image Adjust | contrast, sharpness, saturation |

Functions: `ImageEdit_Resize` @80334a84, `ImageEdit_Rotate` @80334a54, `Edit_ImageEffect` @8034fd18, `Edit_ColorSave` @8034fd10, `Edit_ImageAdjust` @8034fe38.

### Slideshow

- Effects: Off, Calm, Shine, Relax, Lively, Sweet, each a list of transitions in `effectList`.
- Interval: 1, 3, 5 or 10 seconds. Relax has a fixed half-second timer.
- Music: Mist, Drops, Muse, Trip, Fall, from `B:\WAVE\Slideshow_*.wav`.

### Recycle bin

`Recycle_DeleteFile` @8033d130 copies the photo to `C:\DCIM\100SSCAM`, in internal memory, before deleting it. Limits: **fewer than 50 files already there** and about **10.1 million bytes** in total. Only unprotected photos, and only with a card in use *(deduced)*. Videos are deleted at once.

## 6. Video

`ConfigMPEGCapture` sets everything. Sizes above 3 and rates above 2 go back to 0.

| Entry `9` | Size | 60 fps | 30 fps | 15 fps |
|---|---|---|---|---|
| 0 | 1280×720 HQ | — | 1,250,000 | 715,000 |
| 1 | 1280×720 | — | 1,100,000 | 518,400 |
| 2 | 640×480 | — | 445,935 | 250,000 |
| 3 | 320×240 | 213,000 | 122,000 | 71,000 |

These are **estimated bytes per second** for the remaining time, not the real bitrate. 720p HQ at 30 fps is about 10 Mbit/s.

- **Format:** MP4 with H.264 (H.264 is also in the user manual).
- **Audio:** mono, 44,100 Hz, 128,000 bit/s, AAC *(deduced)*.
- **Longest video:** `CaptureVideoClip` @80727a6c stops at 1200 seconds, 20 minutes.
- **Largest file:** `ReCalc_4_Max4GB_Limited` @8072f76c keeps it within 4 GB. Message `a000` reports the limit.
- **Pause:** `CapturePauseAVI` @80727f00.
- **Trim:** `AVI_Trimming` creates a new file, at least one second long.
- Capability 9 is 35, 40, 31 and 34 for the four sizes, maybe a compression level *(unknown)*.

## 7. Audio

| Function | Details |
|---|---|
| Voice memo on a photo | 10 seconds: `VoiceMemo_StartRec` @80347f94 |
| Recorder (`19`) | WAV, estimated 22,050 bytes per second, at most 10 hours: `RemainWaveTimeCalc` @8072f9d0 |
| Start sounds | `B:\wave\start1.wav`, `start2.wav`, `start3.wav` |
| End sounds | `st_end1.wav`, `st_end2.wav`, `st_end3.wav` |
| Vibration | `Haptic_*.wav` files, sent to the motor as sound *(deduced)* |
| Warnings | `Warning.wav` (lens), `batwarn.wav` (battery) |

## 8. Album and faces

### Smart Album

- `_ZN7DCMSync8createDBEv` @805d15e4 copies an empty database from `B:/ace.dat` and `B:/ACE.LOG` to `I:/DATABASE`. If damaged, `dcm_on` @805cf058 deletes and recreates it.
- The engine has SQL-like commands, but is not SQLite *(deduced)*.
- Fields: `uPathNum`, `uFileNum`, `uFileType`, `uCreationDate`, `uColorId`, `uColorScore`, `uWeekly`, `uFavorite`, `uLocation`, `uLastExtDate`, `uValidPeriod`.

`_ZN7DCMSync13selectClusterE8DCM_LIST` @805d18b8 sorts photos by:

| No. | Order | Field |
|---|---|---|
| 0 | Type | `uFileType` |
| 1 | Date | `uCreationDate` |
| 2 | Color | `uColorId`, then `uColorScore` |
| 3 | Week | `uWeekly` |
| 4 | Favorites | `uFavorite` |
| 5 | Place | `uLocation`, "UnKnown" on the ST500, which has no GPS |

The favorite mark is written **inside the photo**, in the MakerNote (`Favorite_Register` @8034f3f8), so it survives deleting `DATABASE`. Protected photos are refused.

### Face recognition

- Databases: `I:\DCIM\frdb.db`, `indexdb.db`, `previewdb.db`. **They hold biometric data**: remember it before lending the card. Formatting deletes them.
- `OSD_Get_Data_FR_List_Enable` @80761c3c reads the number of faces from the 4 bytes at offset 12 of `frdb.db`.
- "My Star" registers a person from up to **5 photos**.
- At most **5 faces** are recognized in one image: `Ola_DscRecogApp_SetMaxRecognizableFaces` @804648a4.
- `FR_Modify_Priority` @80716498 handles a list of 6 special people.

## Open questions

- Are Face Tone and Face Retouch really lost at power off? Their functions only write RAM.
- What do 35, 40, 31 and 34 mean in video?
- Which videos made on a computer can it play?
- Which real tilts give values 1, 4 and 8?
- How are the name codes in `PW_RES.BIN` calculated?
