import sys,os,csv,shutil,re,subprocess,string
from args import *
import areas
from areas import info,G as _G
W_=__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'../../wiki'))
G=areas.G
BIND={'statica':'static','debole':'weak','globale':'global'} # G.pkl made by older versions
for _g in G.values(): _g['bind']=BIND.get(_g['bind'],_g['bind'])
raws=[n for a in FA for n in G[a]['names'] if n.startswith('_Z')]
dem=dict(zip(raws,subprocess.run(['c++filt'],input='\n'.join(raws),capture_output=True,text=True).stdout.split('\n')))
def disp(a): return dem.get(G[a]['names'][0],G[a]['names'][0])
def esc(s): return s.replace('\\','\\\\').replace('|','\\|').replace('<','&lt;').replace('*','\\*').replace('_','\\_').replace('[','\\[').replace('`',"'")
def code(s): 
    s=re.sub(r'\x1b?\[[0-9;]*m','',s); s=re.sub(r'[\r\n\t\x1b]+',' ',s).replace('`',"'").replace('|','¦').strip(); return f'`{s}`' if s else ''
def short(a,n=60):
    d=disp(a); return d if len(d)<=n else d[:n-1]+'…'
AREE=[ # key, folder (Italian slug, kept stable), title, text
('avvio','avvio','Boot and power-on',"The path from power-on to a ready system: CPU vectors, loader, fast boot, screen and sensor initialization, low-power code. `_start` jumps to `main`, which starts ThreadX; from there `tx_application_define` creates the `AppBootPrimary` thread."),
('sistema','sistema','Operating system and hardware',"ThreadX, memory, clocks, DMA, interrupts, coprocessor, serial ports, motors and timers. This is Zoran's `Os/` layer, plus Samsung's FPilot adapter."),
('camera','camera','Camera logic',"The Samsung program that sits on top of the platform: main loop `HceMain`, state (`GetSys…`/`SetSys…`), settings (`Config…`), card, flash, and the `Hce…` hooks the platform uses to call Samsung code."),
('modi','modi','Shooting modes',"Each mode usually has an `HCE_<mode>Init/Constructor/Destructor` group and handlers for buttons and timers. Smart Auto, self-timer, touch shutter and voice recording are also here."),
('comandi','comandi','Buttons, touch, motion and vibration',"Buttons, touch screen, accelerometer, recognition of drawn gestures (`dio…`, `pair_…`) and Immersion VibeTonz vibration."),
('interfaccia','interfaccia','Menus and screens',"The screens (`ui_osd_…`, `UI_…`, `OSD_Get_Data_…`) and the Planetweb graphics engine that draws them (`OSDMgr_…`, `PLayout_…`)."),
('display','display','Displays and drawing',"Video output, LCD, HDMI (CEC), basic drawing (GDI) and the front screen driven by an FPGA."),
('sensore','sensore','Sensor',"CCD setup and readout, frame queues, and collection of the statistics used by exposure, focus and white balance."),
('ottica','ottica','Optical stabilizer and zoom',"Optical stabilizer (`OIS_…`), CCD timing generator and zoom steps."),
('fuoco','fuoco','Autofocus',"Lens motors, contrast scan (`Af_Saf…`), continuous focus (`Af_Caf…`) and calibration procedures (`Adj_Af…`, `Adj_Tilt…`). **The `Adj_` functions are for factory use.**"),
('esposizione','esposizione','Auto exposure',"Light metering, program line, aperture, shutter, ISO, gamma and lens shading correction (LSC). `AeSetPhotoStylerGamma` picks the Photo Styler tone curve. `AeDebugInit` reads the debug files from the card. `AeSystemShutterIndexToAV` and `AeSystemLTShutterIndexToAV` return shutter times (Tv), despite the \"AV\" in the name."),
('bianco','bianco','White balance and color',"Calculation of the gains and the color matrix. `AwbSetColorConvert` applies saturation and RGB shift, the controls used by the '70s preset. It is also called by `AwbPhotoStyler`."),
('scene','scene','Scenes, tracking and anti-shake filter',"Automatic scene recognition (`ADS_…`), subject tracking (`OBJTracking_…`) and the anti-shake filter (`AD_SWDIS_…`): despite its name it is not a stabilizer but a noise filter on a single photo."),
('volti','volti','Faces',"Face detection and recognition, smile, closed eyes, skin retouching and red-eye."),
('resa','resa','Image rendering (IPC)',"Samsung's `IPC_…` module: it picks noise reduction, sharpness, chroma suppression and distortion correction based on ISO and scene. It contains the **RAW** switch (`IPC_LoadDebugScript`)."),
('immagine','immagine','Image pipeline',"The hardware blocks that turn sensor data into an image: gamma, color, noise, scaling, rotation, distortion, JPEG."),
('scatto','scatto','Capture and saving',"The capture sequence: memory, sensor readout, processing, compression, EXIF, maker note and file writing."),
('video','video','Video',"Movie recording, playback and editing; container formats (`Avf`), codecs (`Av`) and hardware codecs (`Avz`)."),
('audio','audio','Audio',"Playback, recording, system sounds, AAC."),
('riproduzione','riproduzione','Photo playback and editing',"Viewing, albums, slideshows, cropping, filters, trash, protection and print orders."),
('album','album','Album database',"A complete SQL database in C++ (classes `MC…`, `MI…`, `CC…`) used to sort photos by date, color, theme and person. It is large but does not affect how photos look."),
('file','file','Files and storage',"File system, SD card, internal NAND memory, sector translation, DCIM folders and user area."),
('usb','usb','USB, PTP and printing',"Computer connection (PTP and mass storage), PictBridge and DPOF print orders. See also [USB and PTP](../usb-ptp.md)."),
('zcam','piattaforma','Zoran platform services',"The `Zcam/` layer: `I43_…` functions (public interface), `App…` (commands), and the preview, capture and playback servers."),
('monitor','monitor','Debug monitor',"An internal command line for developers. The full command list is in [Monitor commands](../comandi-monitor.md)."),
('fabbrica','fabbrica','Factory, calibration and logging',"Production tests, adjustments, event log and FPGA programming. **Do not activate these functions:** they can change the calibration."),
('aggiornamento','aggiornamento','Firmware update',"Reading the `.elf` file from the card, writing flash memory, and copying and restoring calibration data."),
('librerie','librerie','Generic libraries',"Code not specific to the camera: C library, C++, libpng, zlib, XML, FreeType and HarfBuzz."),
]
AD={k:d for k,d,_,_ in AREE}; AT={k:t for k,_,t,_ in AREE}
NOTE={
'IPC_LoadDebugScript':"Reads `i:\\ipc_d`: `save raw mode` turns on RAW, `load raw mode` loads `i:\\test.raw`",
'IPC_GetInfoDebug':"Where the RAW mode check starts",
'IPC_RawSave':"Writes `RAW_nnnn.srw` with 16-bit data",
'IPC_Setting':"Rendering settings for each shot; RAW mode also goes through here",
'HceCaptureDramManipulation':"Hook run at each shot on the data in memory: white balance, exposure, rendering",
'AwbGetRGB2YUV_CCGaimMatrixFromSDCard':"Reads the color matrix from `i:\\AWBRGB2YUV.txt`; **no caller found**",
'AeDebugInit':"Turns on exposure debugging based on the `i:\\ae….txt` files",
'MountMedia':"Mounts the card and checks for special files (see [Files on the card](../file-su-scheda.md))",
'FirmwareUpgradeStandard':"Recognizes the update file by its name",
'RestoreADJData':"**Restores the calibration from the card**",
'PtpSendObjectInfoHandler':"Handles commands 0x100C and 0x9005",
'PtpSendObjectHandler':"Handles commands 0x100D and 0x9006",
'AeSetPhotoStylerGamma':"Picks the Photo Styler tone curve",
'AwbSetColorConvert':"Applies color matrix, saturation and RGB shift",
'AwbPhotoStyler':"Applies curve, contrast, matrix, shift and boost for the chosen style (see [Styles and color](../stili-colore.md))",
'SetPhotoStylePicker':"Saves the chosen style and resets RGB, saturation and effect to center",
'AeGetAE_SMEAR_CHANGE':"Always returns 1: this is why the Photo Styler uses curves 8, 9 and 10",
'AppConvertGammaLut':"Converts a tone curve to the processor's format",
'S_CheckMode':"Picks the mode at power-on (see [Modes](../modi.md))",
'HCE_PowerOff':"Powers off; with wide zoom and half-shutter held, it **erases settings and internal memory**",
'UsbClientCommand':"Reads a USB request: command and parameter in `wValue`",
'UsbVendorCommandThread':"Receives [remote control](../controllo-remoto-usb.md) commands",
'CommandDispatch':"Runs a [remote control](../controllo-remoto-usb.md) command",
'OnMonitorCmd':"Passes text to the debug monitor",
'OnUpgradeFlashFromCard':"**Starts writing the firmware from the card**",
'DefectBin_Get':"Copies the camera's calibration to the card",
'HceMain':"Main loop: receives messages and dispatches them",
'HCE_ChangeHCEMode':"Changes the camera mode",
'MonitorFuncCall':"Calls a function at a chosen address",
}
def behav(a):
    g=G[a]; ws=[w for w in words(a,g['n']) if w]; n=len(ws)
    if not ws: return None
    if ws==[0x03e00008]: return 'Empty: does nothing'
    if n<=5 and 0x03e00008 in ws and not g['calls']:
        o=[w for w in ws if w!=0x03e00008]
        if len(o)==1:
            w=o[0]
            if w>>16==0x2402: v=w&0xffff; return f"Always returns {v-65536 if v&32768 else v}"
            if w==0x00001021: return 'Always returns 0'
        r={}; tgt=None;st=[];ok=True
        for w in ws:
            op=w>>26; rs=w>>21&31; rt=w>>16&31; im=w&0xffff; si=im-65536 if im&32768 else im
            if op==15: r[rt]=im<<16
            elif w==0x03e00008: pass
            elif op in(32,33,35,36,37) and (rs in r or rs==28): 
                st.append(('L',(r.get(rs,GP)+si)&0xffffffff,rt))
            elif op in(40,41,43) and (rs in r or rs==28): st.append(('S',(r.get(rs,GP)+si)&0xffffffff,rt))
            else: ok=False
        if ok and len(st)==1:
            q=sym(st[0][1])
            if q:
                nme=q[0]+(f'+0x{q[1]:x}' if q[1] else '')
                if st[0][0]=='L' and st[0][2]==2: return f'Returns `{nme}`'
                if st[0][0]=='S' and st[0][2]==4: return f'Sets `{nme}`'
                if st[0][0]=='S' and st[0][2]==0: return f'Clears `{nme}`'
    if n<=12 and len(g['calls'])==1 and g['calls'][0] in fn and not g['br'] and not g['ind']: return f"Short; only call is to {code(short(g['calls'][0]))}"
    return None
B={a:behav(a) for a in FA}
srcrx=re.compile(r'^[\w./\\: -]*\.(c|cpp|cc|C)$')
def seen_(a):
    g=G[a]; p=[]
    n=next((NOTE[x] for x in g['names'] if x in NOTE),None)
    if n: p.append(n)
    if B[a]: p.append(B[a])
    st=[re.sub(r'(AceDB Created By).*',r'\1…',s,flags=re.S) for s in g['st'] if not srcrx.match(s) and len(s.strip())>2]
    if st: p.append('Texts: '+', '.join(code(s[:48]+('…' if len(s)>48 else '')) for s in st[:3])+(f' +{len(st)-3}' if len(st)>3 else ''))
    gl=[x for x in g['gl'] if not x.startswith(('__FUNC','__func'))]
    if gl and (not B[a] or B[a].startswith('Short')): p.append('Data: '+', '.join(code(x) for x in gl[:3])+(f' +{len(gl)-3}' if len(gl)>3 else ''))
    if not p and g['ind'] : p.append('Calls through a pointer')
    return '. '.join(p)
def lst(l,k=5): return ', '.join(code(short(x,40)) for x in l[:k])+(f' +{len(l)-k}' if len(l)>k else '')
def callers_(a):
    g=G[a]
    if g['callers']: return lst(g['callers'])
    if g['taken']: return 'via pointer: '+lst(g['taken'],3)
    if g['tab']: return 'in a table: '+', '.join(code(dem.get(x,x)[:40]) for x in g['tab'][:2])
    return '—'
