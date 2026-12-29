# extra pages: run by write.py before the README
import pickle
from show import D as PC
nm={n:a for a in seen for t,n in seen[a]}
def s16(b): return struct.unpack('<%dh'%(len(b)//2),b)
L=lambda n: link(inv[n]) if n in inv else code(n)
# ---------- USB remote control
t=nm['sAppCmd']; cmds=[(i,rd(t+i*8),rd(t+i*8+4)) for i in range(256)]; cmds=[c for c in cmds if c[1]]
DANGER={0xf9:'updates the firmware from the card',0xf2:'writes to RAM or internal flash',0xfa:'writes to any address',0xb7:'formats the memory',0xb5:'registers a memory',0xba:'deletes or protects photos and folders',0x59:'reads or writes the print file',0x95:'deletes the chosen file, then receives the new one',0xef:'runs a monitor command',0x18:'writes to internal components',0x19:'reads internal components',0x1b:'writes to internal components',0x1c:'reads internal components',0x1a:'configures the internal bus',0x35:'processor counters',0x36:'processor counters',0x38:'processor pins',0x3a:'processor pins',0x37:'processor pins',0x70:'shutter',0x71:'flash',0x72:'flash',0x74:'flash',0x75:'flash',0xcb:'processor clocks',0x07:'permanent settings',0x08:'permanent settings',0x09:'permanent settings',0x06:'permanent settings',0xfb:'simulates internal events',0x0e:'simulates internal events',0x16:'serial port',0x14:'serial port',0xbf:'remounts the memory',0x23:'restarts the sensor',0x63:'sensor',0x40:'sensor'}
EFFECT={0x3d:'Change: graphics attributes, not pins',0x51:'Change: **stops** recording and returns its length',0x98:'Read, but can block the channel',0x9a:'Nothing: only prints a message',0xd0:'Read, but clears some warnings',0xee:'Read; tries to reserve memory'}
def cls(i,n):
    if i in DANGER: return f'**Risk:** {DANGER[i]}'
    if i in EFFECT: return EFFECT[i]
    if re.match(r'On(Get|Query|Xmt)',n): return 'Read'
    return 'Change'
rows=[]
for i,h,f in cmds:
    n=G[h]['names'][0]; rows.append(f"| `{i:02x}` | {link(h)} | {'yes' if f&1 else 'no'} | {cls(i,n)} |")
put('controllo-remoto-usb.md',f'''# USB remote control

[Home](README.md)

The firmware already contains the Zoran platform's control protocol: {len(cmds)} commands to read and change exposure, color, mode, files and memory. **No modified firmware is needed.** Enabling it, version, status, reading memory, shooting, downloading and writing to RAM were **tested on the camera** ([tests](../analisi/studio/prove-usb.md)); the rest is read from the code. Details of every command: [USB study](../analisi/studio/usb.md).

## How to enable it

With **custom firmware 0.6 or later** no file is needed: set USB to **Computer**, insert a card, connect the cable with the camera off, then power on with ▶ (Play).

With the **original firmware**:

1. Put a file `WDM.txt` in the card root. It only has to exist; `TestForte.txt` also works.
2. Set USB to **Auto** in the settings (entry `0x18` = 0). With **Printer** the camera drops the control channel after a few seconds and switches to PTP (seen).
3. Power on **with the USB cable already connected**; the successful tests used the ▶ key (`S_CheckMode` picks mode `0x23`).
4. {L('MountMedia')} finds the file and sets `bWDMPCmode`.
5. {L('HCE_ChangeHCEMode4Bootup')} returns to the last mode used, sets USB mode 0 and connects. From the code, the preview should start and the **lens should open**; in the tests with ▶ the camera ended in mode `23` (computer) instead, with platform mode `0` and no preview. From the code this also happens when powering on with the Power key while the cable is connected, and the normal keys do not return to shooting.

The card must be external and hold no update or calibration files. The file is not looked for in front display demo mode (entry `0xd1` = 1).

## Tests on the camera

The first tests. Later ones are in [USB tests](../analisi/studio/prove-usb.md) and [values read over USB](../analisi/studio/letture-usb.md).

| Test | Result |
|---|---|
| Power on with `WDM.txt` | `1fab:4343` appears |
| `f8` | `b1 10 00 00 01 11 f1 a1 79 04`, as expected |
| `d0` | `00 30 00 00` |
| `f1` + `f3`, RAM | Three full 16 MB copies. Curves, matrices and offsets identical to the firmware |
| USB on Printer | Control lost after a few seconds, then PTP `1026` |
| USB on Auto | Regular answers up to 40 s; disconnected at about 46 s, **cause unknown**. At a later power on it stayed active for over a minute |
| `fa`, 4 bytes at `801fea4c` | Retro tint from −9/+14 to +40/−20, still correct when read back after 15 s; nearby values unchanged. Effect on photos checked later |

The computer sees a device with **VID `1fab`, PID `4343`** (8107 and 17219 in decimal), different from the normal one:

| USB mode | PID | Use |
|--:|---|---|
| 0 | `4343` | Remote control |
| 4 | `1026` | PTP, seen on the camera |
| 5 | `1025` | USB disk, seen on the camera |
| 6 | `2016` | Disk and control together; only internal commands were found to enable it |
| 7 | `3011` | PTP agent |
| 8 | `1027` | Multiple: disk and PTP |
| 9 | `1337` | Custom |

The table comes from `USBMODEDESC.BIN`. The PIDs seen for modes 4 and 5 confirm it. In a normal connection (modes 4, 5 and 8) the control channel is not active.

## Command format

USB control request on endpoint 0, read by {L('UsbClientCommand')}:

| Field | Value |
|---|---|
| `bmRequestType` | `0x40` to the camera, `0xC0` to the computer. Bit 0 must be 0, or the request is treated as a USB disk command |
| `bRequest` | ignored |
| `wValue` | command in the high byte, parameter in the low byte |
| `wIndex` | 16-bit input when the request is `0xC0` |
| `wLength` | 0: data goes through the bulk endpoints. Not 0: data goes in the request itself |

The bulk endpoints are `0x01` to the camera and `0x81` to the computer (internal numbers 2 and 3 in the code). A third one, `0x82` (internal number 5), is opened but not declared in the descriptor.

- If a `0x40` command receives data and also has to reply, the reply always comes out of bulk. Only `0xC0` commands with at most 2 bytes of input, and `0x40` commands without a reply, never use bulk.
- `wLength` must be **exactly** the length of the data.
- After a `0x40` with data, wait about 10–20 ms.
- After a missing reply, stop and restart the camera.

{L('CommandDispatch')} reads the input if the *Input* column says "yes", runs the function and sends back as many bytes as its return value says. The code can serve the same commands on the internal serial port, but this is off in this version.

## First command

`f8` ({L('OnGetCoachVersion')}) only reads. Request: `bmRequestType=C0`, `wValue=F800`, `wLength=10`.

## Useful commands

| Command | Data | Effect, from the code |
|---|---|---|
| `f8` | 10-byte reply | Platform version |
| `d0` | 4-byte reply | Status: two 16-bit values. Reading clears some warnings |
| `ee` | 4-byte reply | Capture status |
| `1f` | parameter = mode | Changes mode: `40` preview, `50` shot, `30` idle, `90` playback, `10` restart |
| `0d` | 16-bit number → 16-bit value | Reads a [parameter](parametri.md) |
| `0c` | number and value, 16+16 bits | Sets a parameter |
| `fe` then `ff` | 32-bit address → 32-bit value | Reads one memory word |
| `fa` | address and value, 32+32 bits | Writes one memory word |
| `f1` | parameter = type; address and length, 32+32 bits | Prepares a memory transfer |
| `f3` / `f2` | length set with `f1` | Reads / writes the block |
| `c1` | image processing block | Loads curves and matrices directly |
| `ef` | text | Runs a [monitor command](comandi-monitor.md). Its output does not come back |

Types for `f1`: `1` RAM; `2` internal photos, `3` partition A, `4` partition B, `5` partition C (calibration), `7` card, all by sectors; `10` resources; `11` monitor command (write only). The code also accepts `6` and `8`; what they are is unknown. **Writes to types `2`–`8` change sectors: they can make the camera unusable.**

`fe`/`ff` and `f1`/`f3` can copy the memory of the running camera. `fa` can change matrices and curves of the [Photo Styler](stili-colore.md) **until power off**, without touching the firmware. Photos reread the tables at every shot; the preview does not, so choose the style again. Writing and the effect on photos were tested.

## All commands

The *Effect* column is a judgment based on the name and, where studied, on the code. "Change" does not mean harmless. Commands `63`, `bb`, `c1`, `c7` and `c8` read data by themselves even though the column says "no".

| Command | Function | Input | Effect |
|---|---|---|---|
'''+'\n'.join(rows))
# ---------- color
g0=nm['ulCapGamma']
SEG=[(0,16,1,0),(132,28,4,16),(16,48,8,128),(160,96,16,512),(64,64,32,2048)]
def curve(i):
    w=struct.unpack('<256I',raw(g0+i*0x400,0x400)); o=[]
    for st,n,step,x0 in SEG: o+=[(x0+k*step,w[st+k]>>13,w[st+k]&0x1fff,step) for k in range(n)]
    return o
def at(c,x):
    p=[k for k in c if k[0]<=x][-1]; return p[1]+(x-p[0])*p[2]/256
XS=(32,64,128,256,512,1024,2048,3072,4095)
cv=[curve(i) for i in range(14)]
for c in cv: assert all(b[1]-a[1]>=-8 for a,b in zip(c,c[1:])),'curve not monotonic'
M=nm['awbsColorConversion']; MN=['Photo, low ISO','Black and white','Negative','Photo with flash','Video','Preview','Use not found','Photo, about ISO 280–565','Photo, about ISO 565–1130','Photo, above about ISO 1130','Photo, color chart ("Fnac")']
mats=[s16(raw(rd(M+i*8),18)) for i in range(11)]
off=s16(raw(nm['awbCbCrOffset'],24)); assert off[:4]==(0,0,-23,20)
ST=[(0,'Normal','menu'),(1,'Soft','−1'),(2,'Vivid','+2'),(3,'Forest','+1'),(4,'Retro','−2'),(5,'Cool','0'),(6,'Calm','−1'),(7,'Classic (black and white)','—'),(8,'Negative','menu'),(9,'Custom RGB','menu, reset to 0')]
def gm(s): return '3 | 9' if s in(1,3,4) else '4 | 10' if s==7 else '0 | 8'
put('stili-colore.md',f'''# Styles and color

[Home](README.md) · [White balance and color](bianco/README.md) · [Image rendering](resa/README.md)

How the Photo Styler builds its styles. Values come from the firmware tables; contrast −2, saturation −2 and the RGB tint agree with measurements on photos. More details and a '70s look: [color study](../analisi/studio/colore.md).

## What each style changes

{L('SetPhotoStylePicker')} saves the style in configuration entry `0x8a`. For every style but 9 it centers RGB (8/8/8), sets saturation to level 2 and the effect to 0. Then {L('AwbPhotoStyler')} applies curve, matrix, offset and color enhancement.

| No. | Style | Photo curve | Preview and video curve | Matrix | Cb / Cr offset | Saturation | Other |
|--:|---|--:|--:|---|---|---|---|
'''+'\n'.join(f"| {n} | {t_} | {gm(n)} | {'Black and white' if n==7 else 'Negative' if n==8 else 'Normal'} | {('%d / %d'%(off[n*2],off[n*2+1])) if n in(3,4,5) else 'sliders' if n==9 else '0 / 0'} | {s} | {dict([(1,'Half sharpness'),(3,'"Forest" color enhancement'),(6,'"Calm" color enhancement'),(8,'Contrast forced to 5 (inverted)')]).get(n,'')} |" for n,t_,s in ST)+f'''

Names are matched by the order of the internal texts and by behavior (deduced). The code calls Retro "Sepia" and Classic "Black & White". `IPC_forPhotoStyler_Soft` is empty. Normal photos also have a color enhancement ("Capture"); all enhancements switch off from about ISO 400.

{L('AeSetPhotoStylerGamma')} loads curves 8, 9 and 10, used for preview and video. At every shot {L('AeSetGammaCapture')} loads **0, 3 or 4** instead, or 5, 6 or 7 in Beauty Shot. Changing only 8, 9 and 10 does not change photos.

A contrast chosen before the style stays active, except with Negative. With flash, white balance presets and Custom Set are ignored; tint and style still work.

## The RGB sliders

The three sliders do not change brightness: they only shift the tint by the same amount over the whole photo. With R, G and B measured as distance from the center:

- ΔCb = −((44·R + 85·G − 128·B + 32) / 64)
- ΔCr = (128·R − 108·G − 21·B + 32) / 64

So one step of R is about −0.7 Cb and +2 Cr. A built-in style can go where the sliders cannot, because it also changes the curve and the color enhancement.

## RGB to YCbCr matrices

Table `awbsColorConversion`, values divided by 512.

| No. | Use | Y | Cb | Cr | Address |
|--:|---|---|---|---|---|
'''+'\n'.join(f"| {i} | {MN[i]} | {m[0]}, {m[1]}, {m[2]} | {m[3]}, {m[4]}, {m[5]} | {m[6]}, {m[7]}, {m[8]} | `{rd(M+i*8):08x}` |" for i,m in enumerate(mats))+f'''

All color matrices are the same, except Negative, which flips the signs. To change every photo, edit 0, 3, 7, 8, 9 and 10.

## Tone curves

`ulCapGamma`, address `{g0:08x}`, holds 14 curves of 256 words (1024 bytes each). Input and output go from 0 to 4095.

Each word holds the output value (bits 13 and up) and the slope (low 13 bits, divided by 256, per input unit). The order in memory is not the order of the curve:

| Input | Step | Positions in the table |
|---|--:|---|
| 0–15 | 1 | 0–15 |
| 16–127 | 4 | 132–159 |
| 128–511 | 8 | 16–63 |
| 512–2047 | 16 | 160–255 |
| 2048–4095 | 32 | 64–127 |

Positions 128–131 are not used. The layout comes from {L('AppConvertGammaLut')}. Read this way, the curves are continuous where the pieces meet.

Output for some input values:

| Curve | '''+' | '.join(map(str,XS))+''' | Used by |
|--:|'''+'--:|'*len(XS)+'---|\n'+'\n'.join(f"| {i} | "+' | '.join(f'{at(c,x):.0f}' for x in XS)+f" | {dict([(0,'Photo: Normal, Vivid, Cool, Calm, Negative, Custom RGB'),(3,'Photo: Soft, Forest, Retro'),(4,'Photo: Classic'),(5,'Photo: Beauty Shot'),(6,'Photo: Beauty Shot'),(7,'Photo: Beauty Shot'),(8,'Preview and video, same styles as 0'),(9,'Preview and video, same styles as 3'),(10,'Preview and video, same styles as 4')]).get(i,'')} |" for i,c in enumerate(cv))+f'''

## Ways to get a custom look

| Way | What it changes | Risk | Status |
|---|---|---|---|
| Camera menu | Tint, saturation, contrast, sharpness | None | Available now |
| [USB control](controllo-remoto-usb.md), writing to memory | Curve, matrix, offset; lost at power off | Medium | Tested |
| [Modified firmware](../firmware-custom/README.md) | Everything, permanently | High: can make the camera unusable | Installed on one camera only |

For a '70s look the menus are enough: contrast −2, then Retro. For custom values the tables are curve 3 (photo, `{g0+0xc00:08x}`), curve 9 (preview and video) and pair 4 of `awbCbCrOffset` (`{nm['awbCbCrOffset']+16:08x}`: two 16-bit values, Cb and Cr). Retro saturation is already −2. Curves 3 and 9 are shared with Soft and Forest.
''')
# ---------- modes
H=nm['asHCEModes']; MD={1:'Power off',0x23:'Computer connection',0x24:'Settings',0x25:'Production test setup',0x26:'Factory tests: do not open',0x1f:'Playback',0x20:'Thumbnails and multiple selection',0x21:'Zoomed photo',0x22:'Video playback',0x13:'Self-portrait, hidden',0x17:'Guide, hidden',0x19:'Voice recorder'}
o=['# Camera modes\n','[Home](README.md)\n',"Table `asHCEModes`: each row has five addresses. This page shows three: start, entry and exit function. The other two are the key tables, described in the [interface study](../analisi/studio/interfaccia.md) together with the menus. The last mode used is saved in configuration entry `0x3c`.\n",'| Mode | Start | Entry | Exit | Note |\n|---|---|---|---|---|']
for i in range(40):
    v=[rd(H+i*20+j*4) for j in range(3)]
    if any(v): o.append(f"| `{i:02x}` | "+' | '.join(link(x) if x in fn else '—' for x in v)+f" | {MD.get(i,'')} |")
o.append(f'''
## What decides the mode at power on

{L('S_CheckMode')}:

- USB cable connected → `23` ({L('HCE_ChangeHCEMode4Bootup')} goes through `26` first);
- configuration entries `0x5b` = `51` and `0x5c` = `ae` → `25`, production test;
- switched on with Play → `1f`;
- otherwise the last shooting mode (`02`–`18` or `1b`–`1d`), or `02` if not valid. The voice recorder (`19`) is not accepted;
- entry `0xd1` = 1 → `02`, with the front display demo.

## Key combinations to avoid

| When | Keys | Effect in the code |
|---|---|---|
| Power on with card | Tele + half shutter | {L('RestoreADJData')}: tries to replace the calibration with files from the card, then **deletes those files from the card** |
| Power on | Wide + half shutter | Service menu: it can update at once or change the calibration. See [configuration](../analisi/studio/configurazione.md#hidden-service-menu-avoid) |
| Power on with Play, no card | Wide + half shutter | **Formats the internal memory** |
| Power off | Wide + half shutter | {L('HCE_PowerOff')}: enables the production test, **resets the settings and deletes the photos in the internal memory** |
| Power off | Tele + half shutter | {L('HCE_PowerOff')}: turns off the front display demo |

The power off combinations do not work when the camera was switched on directly in playback (`gSYSTEM+0x14` = 4, deduced).
''')
put('modi.md','\n'.join(o))
# ---------- parameters and messages
def idpage(p,title,intro,fns,after=''):
    tb=collections.defaultdict(lambda:[set() for _ in fns]); vals=collections.defaultdict(set); un=0
    for k,n in enumerate(fns):
        for c,_,r,_ in callsites(n):
            if r[0] is None: un+=1; continue
            tb[r[0]&0xffff][k].add(c)
            if r[1] is not None and r[1]<0x10000 and 'Get' not in n and 'Wait' not in n: vals[r[0]&0xffff].add(r[1])
    o=[f'# {title}\n','[Home](README.md)\n',intro+f' In {un} places the number is computed at run time, so it is not listed.\n','| Number | Fixed values used | '+' | '.join(code(n) for n in fns)+' |\n|---|---|'+'---|'*len(fns)]
    for k in sorted(tb): 
        vs=sorted(vals[k]); o.append(f"| `{k:x}` | {', '.join(f'`{v:x}`' for v in vs[:8])}{' +%d'%(len(vs)-8) if len(vs)>8 else ''} | "+' | '.join(lst(sorted(s),4) or '—' for s in tb[k])+' |')
    put(p,'\n'.join(o)+after); print(p,len(tb),un)
idpage('parametri.md','Platform parameters','Numbered parameters that Samsung code sets or reads in the Zoran platform. USB commands `0c` and `0d` use the same numbers. All numbers are hexadecimal. Many are explained in the [study](../analisi/studio/messaggi-parametri.md#parameters), and 51 were [read on the camera](../analisi/studio/letture-usb.md). Numbers `0`, `32`, `7a`, `c8` and `cb` do nothing in this version. `164` and `165` are not shooting settings: they unblock and block an internal message.',['I43_SetParam','I43_GetParam'])
MISS=[('1300','The platform accepts a new mode','AppSetMode',''),('5000','Another number accepted for keys. No sender found','','HandleButtonMessage'),('5a00','Expected in the queues. No sender found (unknown)','','HCE_WaitForMsg'),('5f00','Power off: takes the interface to mode 1','','HceMain'),('6600','Data from the serial port (deduced)','',''),('6b00','PictBridge event','','HCE_MsgBridge'),('8e00','Printer answer too large','',''),('a400','Frame number during recording','StillVideoFrameCounterHandler',''),('e300','Wait used by exposure tests','AeHWWait',''),('eb00','Zoom: update position (deduced)','','HceMain'),('ed00','Zoom: focus tracking (deduced)','','HceMain'),('ee00','Zoom: braking position reached','AfZoomDrv_SetZoomBrakePos Zoom_Tracking_DRV ZPI_Counter','HceMain'),('ef00','Zoom: focus tracking (deduced)','','HceMain'),('f400','Zoom stopped: hides the indicator','AfZoomDrv_WaitZoomRelease_STS','HceMain'),('f700','Automatic test command','TautologyThread','Tautology_MsgHandle'),('f800','Automatic shot for a smile or closed eyes','','SD_CaptureHandling'),('fb00','Redraws the interface: faces or recognized scene','HCE_SendUIMsg SmartAuto_SetScene_OnPreview','HCE_UIMsgHandler')]
idpage('messaggi.md','Internal messages','Numbered events the parts of the firmware use to talk to each other: keys, end of a shot, card, USB. Numbers are hexadecimal. For example `800` signals a mode change, `1e00` the USB cable, `5400` the Power and Play keys, `5700` the shutter button, `5b00` the USB configuration. Other meanings are in the [study](../analisi/studio/messaggi-parametri.md#messages). `0`, `4734` and `ffff` are not messages but misread values. In rows `700`, `1e00` and `a900`, `SendMessage` is the card reader function at `8018205c`, not a generic send.',['HostPostMessage','I43_SendHCEMessage','HCE_WaitForMsg'],
 '\n\n## Numbers found by hand\n\nThe automatic list above misses these.\n\n| Number | Meaning | Sent by | Handled by |\n|---|---|---|---|\n'+'\n'.join(f"| `{n}` | {m} | {', '.join(map(L,a.split())) or '—'} | {', '.join(map(L,b.split())) or '—'} |" for n,m,a,b in MISS))
# ---------- resources
R=pickle.load(open('res.pkl','rb'))
RD=[(r'^MAIN\.SORT','List of firmware symbols: the names in this wiki come from here'),(r'^PW_RES','Planetweb menu graphics: 1388 images and 895 texts in 26 languages, [decoded](../analisi/studio/interfaccia.md#4-pw_resbin)'),(r'^COP','Coprocessor program for AAC audio (see [Auxiliary code](codice-ausiliario.md))'),(r'^(H264|MPG|MPG4)','Video encoder microcode'),(r'^GPP','Auxiliary processor microcode'),(r'^LCLUT','Correction table, for the display judging by the name'),(r'^(CTLUT|AWB)','White balance'),(r'^AEB?\.','Exposure'),(r'^AF\.','Focus'),(r'^AGC','Signal gain'),(r'^ADC','Sensor converter'),(r'^TG','Sensor timing'),(r'^USBDEV','USB VID and class'),(r'^USBMODE','PID for each USB mode'),(r'^USB','USB texts'),(r'^MEDIAF','Names written when formatting a memory'),(r'^WAV','Texts put in audio files'),(r'^AVI','Texts put in videos'),(r'^(GAMMA|DLUT|YLUT)','Curve or table for display or brightness (from the name)'),(r'^VIDSIZE','Video size, empty'),(r'^EPS','Resizing table (from the name)'),(r'^[IPB]\.BIN','Video microcode (from the name)')]
put('risorse.md','''# Resource disk

[Home](README.md)

Inside the firmware, at position `0xa44840`, there is a small FAT16 disk named `RESOURCE_A`, which the camera sees as `a:`. It holds '''+f'{len(R)} files'+'''. Descriptions come from the name and, where the wiki says so, from the content.

Copy of the files: `analisi/risorse/`, not included in the public copy (Samsung files).

| File | Bytes | Content |
|---|--:|---|
'''+'\n'.join(f"| `{k}` | {it(len(v))} | {next((d for p,d in RD if re.search(p,k)),'Not identified')} |" for k,v in sorted(R.items()))+f'''

## Drives

{L('AppResourceGetPath')} recognizes these letters: `A:` resources, `B:` `C:` `S:` internal partitions, `I:` memory in use, `R:` `E:` `D:` other drives. The calibration of each camera is in `C:` and is **not part of the firmware**.
''')
# ---------- auxiliary code
MM=pickle.load(open('match.pkl','rb'))[(0x200,0x80010000)]; fd,rec=MM
cp=pickle.load(open('cop.pkl','rb'))
def cand(s):
    s=sorted(s,key=lambda x:(len(x),x)); 
    return ' or '.join(code(dem.get(x,x)[:80]) for x in s[:3])+(f' (+{len(s)-3})' if len(s)>3 else '')
u1=sum(len(v)==1 for v in rec.values())
o=[f'''# Auxiliary code

[Home](README.md)

## Loader

The first program in the file (position `0x200`, starts at `80010040`) is for booting from outside (card, USB, serial port), not for the update from the menu. It has its own table of 1,441 symbols, found after this list was made. The list comes from comparing its instructions with the main firmware: **{len(rec)} functions out of {len(fd)}** were recognized, {u1} of them without ambiguity. Where several functions have identical instructions, the candidates are listed.

A match means the code is the same apart from the addresses: for very short functions the name can be wrong.

| Address | Bytes | Matches |
|---|--:|---|''']+[f"| `{a:08x}` | {fd[a]*4} | {cand(rec[a]) if a in rec else 'not recognized'} |" for a in sorted(fd)]
o+=['''
## Block at `81000400`

About 3 KB at position `0x100640`, in compact MIPS16 instructions. It is the **second boot**: it reads the resident code from internal memory and starts it. Its 12 functions are described in the [update study](../analisi/studio/aggiornamento.md).

## Audio coprocessor

The four blocks that take turns at `bfc08000` are programs of the AAC encoder. Each one carries its own names.
''']
nc=0
for f,s in cp.items():
    fs=[x for x in s if x[2]==2 and x[4]]; nc+=len(fs)
    o+=[f'### {f}\n','| Address | Bytes | Function |\n|---|--:|---|']+[f"| `{a:08x}` | {z or '—'} | {code(n)} |" for a,z,_,_,n in sorted(fs)]+['']
put('codice-ausiliario.md','\n'.join(o)); print('loader',len(fd),len(rec),'cop',nc)
# ---------- update
put('aggiornamento.md',f'''# Firmware update

[Home](README.md)

## Path

1. {L('MountMedia')} looks for `i:\\FWUP.TXT`. First line `upgrade dsp`, `ois`, `tsp` or `fpga`; second line `keep` to keep the `FWUP.TXT` file after use. The settings are reset anyway.
2. {L('FirmwareUpgradeStandard')} takes the first `.elf` in the card root and reads its name: model, type, version, variant.
3. {L('FirmwareUpgrade')} checks the battery. With the full variants it first copies the calibration to the card ({L('DefectBin_Get')}).
4. {L('I43_UpgradeFlashFromCard')} → {L('AppUpgradeFlashFromCard')} → {L('BurnUfcMain')} → {L('DownloadCard')} → {L('BurnNand')} writes the memory and reads it back to compare.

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
''')
EXTRA=dict(cmd=len(cmds),lo=len(fd),lr=len(rec),cop=nc)
