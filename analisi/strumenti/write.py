from gen import *
assert not os.path.exists(W_) or os.path.exists(W_+'/funzioni.csv')
if os.path.exists(W_): shutil.rmtree(W_)
os.makedirs(W_+'/indice')
def put(p,t):
    os.makedirs(os.path.dirname(W_+'/'+p),exist_ok=True); open(W_+'/'+p,'w').write(t.rstrip()+'\n')
corti=lambda l:[x if len(x)<=48 else x[:47]+'…' for x in (re.sub(r'(AceDB Created By).*',r'\1…',s,flags=re.S) for s in l[:3])]
it=lambda n:f'{n:,}'
sure=lambda c:c in('certo','certain') # old and new label from areas.py
clean=lambda s:re.sub(r'^(\.\./)+','',s)
page={}; stats={}
for k,d_,t,txt in AREE:
    fs=[a for a in FA if info[a][0]==k]
    sec=collections.OrderedDict()
    for a in fs: sec.setdefault((clean(info[a][1]),info[a][2]),[]).append(a)
    pages=[[]];cnt=0
    for key,l in sec.items():
        for i in range(0,len(l),400):
            ch=l[i:i+400]
            if cnt and cnt+len(ch)>400: pages.append([]);cnt=0
            pages[-1].append((key,ch,i>0));cnt+=len(ch)
    loc=[]
    for pi,p in enumerate(pages,1):
        pn=f'funzioni-{pi:02d}.md'
        o=[f'# {t}: functions, part {pi} of {len(pages)}\n',f'[Home](../README.md) · [{t}](README.md)'+(f' · [previous](funzioni-{pi-1:02d}.md)' if pi>1 else '')+(f' · [next](funzioni-{pi+1:02d}.md)' if pi<len(pages) else '')+'\n']
        for (title,conf),l,cont in p:
            o.append(f"## {esc(title)}{' (continued)' if cont else ''}\n")
            o.append(f"{it(len(l))} function{'s' if len(l)>1 else ''}, `{l[0]:08x}` to `{l[-1]:08x}`. "+('Source file certain.' if sure(conf) else 'Grouping deduced.')+'\n')
            o.append('| Address | Function | Bytes | Seen in the code | Calls | Called by |\n|---|---|--:|---|---|---|')
            for a in l:
                g=G[a]; nn=' = '.join(code(dem.get(x,x)[:110]) for x in g['names'][:3])
                o.append(f"| `{a:08x}` | {nn} | {g['n']*4} | {seen_(a)} | {lst([c for c in g['calls'] if c in fn]) or '—'} | {callers_(a)} |"); page[a]=(d_,pn)
            o.append('')
        put(f'{d_}/{pn}','\n'.join(o))
        for (title,conf),l,cont in p: loc.append((title,conf,l,pn,cont))
    by=sum(G[a]['n'] for a in fs)*4; stats[k]=(len(fs),by,len(pages))
    kn=[(n,inv[n]) for n in NOTE if n in inv and info[inv[n]][0]==k]
    top=sorted(fs,key=lambda a:-len(G[a]['callers']))[:12]; big=sorted(fs,key=lambda a:-G[a]['n'])[:12]
    o=[f'# {t}\n','[Home](../README.md)\n',txt+'\n',f'**{it(len(fs))} functions**, {it(by//1024)} KB of code.\n']
    if kn: o+=['## Functions studied by hand\n','| Function | What it does | Page |\n|---|---|---|']+[f"| `{n}` | {NOTE[n]} | [{page[a][1][:-3]}]({page[a][1]}) |" for n,a in kn]+['']
    o+=['## Most called functions\n',', '.join(f"{code(short(a,50))} ({len(G[a]['callers'])})" for a in top if G[a]['callers'])+'\n','## Largest functions\n',', '.join(f"{code(short(a,50))} ({it(G[a]['n']*4)} bytes)" for a in big)+'\n']
    o+=['## Contents\n','| Group | Origin | Functions | Addresses | Page |\n|---|---|--:|---|---|']
    for title,conf,l,pn,cont in loc: o.append(f"| {esc(title)}{' (continued)' if cont else ''} | {'certain' if sure(conf) else 'deduced'} | {len(l)} | `{l[0]:08x}`–`{l[-1]:08x}` | [{pn[:-3]}]({pn}) |")
    put(f'{d_}/README.md','\n'.join(o))
# alphabetical index
let=collections.defaultdict(list)
for a in FA:
    for n in G[a]['names']:
        d=dem.get(n,n); c=d.lstrip('_~')[:1].upper(); let[c if c in string.ascii_uppercase and c else '0-9'].append((d,a))
for c,l in let.items():
    l.sort(key=lambda x:(x[0].lstrip('_').lower(),x[1])); parts=[l[i:i+1500] for i in range(0,len(l),1500)]
    for i,p in enumerate(parts,1):
        fnm=f"{c}{'' if len(parts)==1 else '-%d'%i}.md"
        nav=' · '.join(f"[{j}]({c}-{j}.md)" for j in range(1,len(parts)+1)) if len(parts)>1 else ''
        put(f'indice/{fnm}',f'# Index: {c}\n\n[Home](../README.md) · [Index](README.md) {nav}\n\n| Function | Address | Area |\n|---|---|---|\n'+'\n'.join(f"| {code(d[:140])} | `{a:08x}` | [{AT[info[a][0]]}](../{page[a][0]}/{page[a][1]}) |" for d,a in p))
    let[c]=(len(l),len(parts))
put('indice/README.md','# Alphabetical index\n\n[Home](../README.md)\n\nLeading underscores are ignored when sorting.\n\n| Letter | Names | Pages |\n|---|--:|---|\n'+'\n'.join(f"| {c} | {it(n)} | "+(' '.join(f'[{j}]({c}-{j}.md)' for j in range(1,p+1)) if p>1 else f'[{c}]({c}.md)')+' |' for c,(n,p) in sorted(let.items())))
# CSV
with open(W_+'/funzioni.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow('address,name,symbol_name,bytes,area,group,group_origin,visibility,bounds,behavior,calls,called_by,pointer_in,tables,indirect_calls,data,texts,page'.split(','))
    J=lambda l:' '.join(G[c]['names'][0] for c in l if c in fn)
    for a in FA:
        g=G[a]; w.writerow([f'{a:08x}',disp(a),' = '.join(g['names']),g['n']*4,info[a][0],clean(info[a][1]),'certain' if sure(info[a][2]) else 'deduced',{'statica':'static','debole':'weak','globale':'global'}.get(g['bind'],g['bind']),'exact' if g['src']=='fde' else 'estimated',(B[a] or '').replace('`',''),J(g['calls']),J(g['callers']),J(g['taken']),' '.join(g['tab']),g['ind'],' '.join(g['gl']),' ¦ '.join(corti(g['st'])),'/'.join(page[a])])
def link(a,up=''): return f"[{code(short(a))}]({up}{page[a][0]}/{page[a][1]})"
# monitor
o=['# Debug monitor commands\n','[Home](README.md)\n',"The firmware contains a command line for developers. The descriptions are the original ones written in the firmware.\n","Commands reach the code from three places: the `MonitorMain` thread, the function `I43_MonitorCmd` and the internal USB command `OnMonitorCmd`. The easiest way seems to be [USB remote control](controllo-remoto-usb.md), command `ef`; it has **not been tested**, and the printed text does not come back to the computer. The serial console is not available in normal use: `MonitorMain` exits when `HceMain` starts. Some commands write straight to memory or move the motors: do not use them blindly. Which commands only read and which to avoid: [monitor study](../analisi/studio/monitor.md).\n"]
tot=0
for sa in sorted(seen):
    for t,n in seen[sa]:
        if n.startswith('sMonitor'):
            rows=[]
            j=0
            while True:
                v=[rd(sa+j*16+x*4) for x in range(4)]
                if None in v or not v[0] or v[3] not in fn: break
                rows.append((cstr(v[0]) or raw(v[0],1).decode('latin1'),*( (cstr(x) or '') if x else '' for x in v[1:3]),v[3])); j+=1
            if rows:
                tot+=len(rows); o+=[f'## {n[8:]}\n','| Command | Parameters | Original description | Function |\n|---|---|---|---|']+[f'| {code(c)} | {code(p)} | {esc(x.strip())} | {link(f)} |' for c,p,x,f in rows]+['']
put('comandi-monitor.md','\n'.join(o)); print('monitor',tot)
# card files
card=collections.defaultdict(list)
for a in FA:
    for s in G[a]['st']:
        if re.match(r'(?i)^[iac]:[\\/]',s): card[s.strip()].append(a)
KN={'ipc_d':'Enables RAW if it contains `save raw mode`','test.raw':'Image loaded by `load raw mode`',
'aedebug.txt':'Needed by all the other `ae….txt` files; alone it changes nothing','aegetlscbin.txt':'Copies the lens shading tables **to** the card','aegetdefectbin.txt':'Copies the defective pixel maps **to** the card','aesetlscbin.txt':'Copies the lens shading tables from the card **into** the camera',
'aeconfirmtable.txt':'At least 150 flashes in a row','aeflashtable.txt':'At least 150 flashes in a row','aeiso100.txt':'Starts a series of shots','aeiso100confirm.txt':'Shoots with fixed values','aelinearity_gain_capt.txt':'Starts a series of shots','aelinearity_shutter_capt.txt':'Starts a series of shots','aelinearity_gain_live.txt':'Only shows a text','aelinearity_shutter_live.txt':'Only shows a text','aegetflashtime.txt':'Records flash timing',
'awbrgb2yuv.txt':'No effect: nothing calls the function that reads it','c_ielois.hex':'Rewrites the stabilizer program; also at power on (`HCE_OnCreate`) if test point `TEST_TP1` is high','default_bg.b18':'`FpgaBmpWrite` erases the whole front display memory','ani_upgrade.txt':'Erases the front display memory before checking the images','qa.txt':'Read when the settings open: starts a language test','wdm.txt':'Enables [USB remote control](controllo-remoto-usb.md)','testforte.txt':'Same as `WDM.txt`'}
SAFE={'aedebug.txt','aegetlscbin.txt','aegetdefectbin.txt','aelinearity_gain_live.txt','aelinearity_shutter_live.txt','aegetflashtime.txt'} # match RISK by name only
def warn(s):
    b=s.replace('/','\\').split('\\')[-1].lower() if s[0].lower()=='i' else ''
    return '. '.join(x for x in('**Caution**' if RISK.search(s) and b not in SAFE else '',KN.get(b,'')) if x)
RISK=re.compile(r'(?i)up\.grade|\.elf|fwup|ani_upgrade|DEFECT|LSC|ADJ|RESET|SampleProduct|Tautology|TestForte|WDM|aesetlsc|OneCard|e2p|config|burnin|serial|mcu|flash|OIS|\.hex|CHECK|\.bin|aedebug\.txt|ACCEL|adjust|aeconfirm|aeiso100|aelinearity|aeflash|default_BG|qa\.txt|LENS|IRIS|SHUTTER|_OB|TILT|punt')
o=['# Files read or written on the memories\n','[Home](README.md)\n',"All the paths written in plain text in the code. `i:` is the memory in use (normally the card), `c:` is the internal memory, `a:` holds the resources. `%d` and similar are replaced by a number or a name.\n","**Caution** marks names linked to updating, calibration, configuration or factory tests: do not put those files on the card. No mark does **not** mean a file is harmless. The `ae….txt` files work only together with `aedebug.txt`. More details: [special card files](../analisi/studio/configurazione.md#6-special-files-on-the-card) and [exposure debug files](../analisi/studio/esposizione.md#6-debug-files-aetxt).\n"]
for u,tt in(('i','Card or memory in use'),('c','Internal memory'),('a','Resources')):
    l=sorted((s for s in card if s[0].lower()==u),key=str.lower)
    if l: o+=[f'## {tt} (`{u}:`)\n','| Path | Notes | Functions that use it |\n|---|---|---|']+[f"| {code(s)} | {warn(s)} | {', '.join(link(a) for a in card[s][:4])}{' +%d'%(len(card[s])-4) if len(card[s])>4 else ''} |" for s in l]+['']
put('file-su-scheda.md','\n'.join(o)); print('paths',len(card))
# config
cf=collections.defaultdict(lambda:(set(),set())); unk=0
for i,n in enumerate(('ConfigGet','ConfigSet')):
    for c,_,r,_ in callsites(n):
        if r[0] is None: unk+=1
        else: cf[r[0]][i].add(c)
CN={0:'First validity byte (`51`). The reads listed here are wrong',6:'Last file number, also used for RAW files',8:'Selected scene',9:'Video size',0xe:'Auto power off',0x10:'Date format',0x13:'AF lamp',0x15:'Display brightness',0x17:'Review after the shot: 0, 0.5, 1, 3 s',0x18:'USB connection: 0 Auto, 1 Computer, 2 Printer',0x19:'Start image',0x1c:'Display power save',0x1e:'AF sound',0x23:'Self-timer sound',0x24:'Custom red',0x25:'Custom green',0x26:'Custom blue',0x27:'ISO, 0–8',0x28:'White balance',0x29:'Exposure compensation',0x2a:'Photo size. `Cmd_Set` writes it only in factory scripts',0x2b:'Photo quality',0x2c:'Metering: multi, spot, center',0x34:'Flash in Program',0x35:'Flash in Night',0x3c:'Last mode used',0x58:'Long exposure time',0x59:'Long exposure aperture',0x5b:'Production test, first key',0x5c:'Production test, second key',0x69:'Saturation switch',0x6b:'Saturation level',0x79:'Flash in Smart Auto',0x7c:'Flash in Portrait',0x7d:'Flash in Auto (Easy)',0x7f:'Flash in Children',0x83:'Drive (single, burst…)',0x8a:'Photo Styler style',0x8d:'Flash in Beauty Shot',0x94:'Drive in Children',0x95:'Flash in Frame Guide',0x9d:'Built-in PC software',0xd1:'Front display demo',400:'One of the 11 defocus values. The reads listed here are wrong',0x2f9:'Zoom backlash',0x32b:'Sample product mode',**{k:'Accelerometer' for k in range(0x32c,0x332)},**{k:'Touch' for k in range(0xc1,0xd1)}}
o=['# Configuration entries\n','[Home](README.md)\n',f"Saved settings are numbered and go through `ConfigGet` and `ConfigSet`. This page shows who reads and who writes each number. In {unk} places the number is computed at run time, so it is not listed.\n","The list is incomplete. It misses functions that jump to `ConfigSet` instead of calling it (for example for entries `8`, `e`, `10`, `13`, `15`, `18`, `19`, `1c`, `1e`, `23`, `28`, `29` and `34`), and accesses through `AeHWGetConfig` and `AeHWSetConfig`. All known entries, with defaults and limits: [configuration study](../analisi/studio/configurazione.md#4-the-entries). Menu values: [interface study](../analisi/studio/interfaccia.md#3-menu-map).\n",'| Entry | Hex | Known meaning | Written by | Read by |\n|--:|---|---|---|---|']
for k in sorted(cf): o.append(f"| {k} | `0x{k:x}` | {CN.get(k,'')} | {lst(sorted(cf[k][1]),4) or '—'} | {lst(sorted(cf[k][0]),4) or '—'} |")
put('configurazione.md','\n'.join(o)); print('config',len(cf),unk,[ (k,[G[x]['names'][0] for x in cf[k][1]][:3]) for k in CN])
# thread
th=[]
for n in('OsThreadCreateEx','OsThreadCreateStatic','OsThreadCreateDynamic','OsThreadCreateExSilent'):
    for c,_,r,_ in callsites(n):
        if r[1] in fn: th.append((cstr(r[0]) if r[0] and r[0]>=0x80000180 and cstr(r[0]) else (raw(r[0],8).split(b'\0')[0].decode('latin1') if r[0] and r[0]>=0x80000180 else ''),r[1],c))
th=list(dict.fromkeys(th)); print('thread',len(th))
import json; json.dump(dict(stats=stats,threads=th),open('stats.json','w'))
T='| Name | Function | Created by |\n|---|---|---|\n'+'\n'.join(f'| {code(n) or "—"} | {link(f)} | {link(c)} |' for n,f,c in sorted(th,key=lambda x:x[0].lower()))
code_b=sum(G[a]['n'] for a in FA)*4
put('architettura.md',f'''# Architecture

[Home](README.md)

32-bit little-endian MIPS processor, Zoran COACH 10 platform, ThreadX operating system. Code name of the camera: COLUMBUS_IEL.

## Layers

| Layer | Typical prefixes | Written by |
|---|---|---|
| Interface and camera logic | `HCE_`, `UI_`, `ui_osd_`, `Af_`, `Ae`, `Awb`, `IPC_` | Samsung |
| Link between the two | `Hce…` (the platform calls Samsung), `I43_…` (Samsung calls the platform) | both |
| Services | `App…`, `Still…`, `Browse…`, `DirectMovie…` | Zoran |
| System and drivers | `Os…`, `Path…`, `Sensor…`, `Vopu…`, `_tx_…`, `_fx_…` | Zoran, Express Logic |
| External components | `FT_`, `HB_`, `png_`, `ImmVibe…`, `MC…`, `dio…` | third parties |

The layers are deduced from names and paths.

## Power on

`_start` → `main` → ThreadX → `tx_application_define` → thread `AppBootPrimary` → `AppBootSectionInit`, which loads the other parts and starts display and sensor → `HceProc` creates the `HceMain` thread → `HCE_ChangeHCEMode4Bootup` enters the first mode.

## One shot, image side

`CaptureOnFileCreate` uses the pointer to `HceCaptureDramManipulation`, which works on the data in memory in this order: end of optical stabilization, vertical lines, white balance (`AwbDramManipulationCapture`), anti-shake filter, exposure (`AeDramManipulationCapture`), and last `IPC_Setting`. RAW saving also happens here. A custom look in the firmware would go in these places. Full list: [color study](../analisi/studio/colore.md#1-from-sensor-to-jpeg).

## Parts of the update file

| Position in the file | Content | Mapped |
|---|---|---|
| `0x000200` | Loader for external boot, starts at `80010040` | [Almost all](codice-ausiliario.md), by comparison |
| `0x100640` | Second boot at `81000400`, about 3 KB | [Yes](../analisi/studio/aggiornamento.md) |
| `0x102640` | Resident code, from `80000180` | Yes |
| `0x1a0240` | Platform, 3A and image processing, from `80084b20` | Yes |
| `0x33fc48` | Video, USB, playback, faces and database, from `802244e8` | Yes |
| `0x735ce4` | Camera logic, menus and shooting, from `8061a540`, and data from `809a1130` | Yes |
| `0xa44840` | Resource disk | [Yes](risorse.md) |
| `0xa4f240` – `0xa54a40` | Four audio programs for the coprocessor, at `bfc08000`, stored in the disk | [Yes](codice-ausiliario.md) |

## Threads

{len(th)} threads whose function is clear in the code. Others are created with computed parameters and are not listed. `UartAgent` serves no commands in this version: bit 2 of the fixed setting `0x29` is 0 ([debug serial port](../analisi/studio/ottica-hardware.md#debug-serial-port)).

{T}
''')
put('usb-ptp.md',f'''# USB and PTP

[Home](README.md) · [USB area](usb/README.md)

Table built by `PtpHandlersInit`. In PTP mode the camera announces the same codes.

| Code | Operation | Function |
|---|---|---|
'''+'\n'.join(f'| `{c}` | {n} | {link(inv[h])} |' for c,n,h in [
('0x1001','Device information','PtpGetDeviceInfoHandler'),('0x1002','Open session','PtpOpenSessionHandler'),('0x1003','Close session','PtpCloseSessionHandler'),('0x1004','List of memories','PtpGetStorageIDsHandler'),('0x1005','Memory information','PtpGetStorageInfoHandler'),('0x1006','Number of objects','PtpGetNumObjectsHandler'),('0x1007','List of objects','PtpGetObjectHandlesHandler'),('0x1008','Object information','PtpGetObjectInfoHandler'),('0x1009','Download object','PtpGetObjectHandler'),('0x100A','Download thumbnail','PtpGetThumbHandler'),('0x100B','Delete object','PtpDeleteObjectHandler'),('0x100C','Announce a file','PtpSendObjectInfoHandler'),('0x100D','Send a file','PtpSendObjectHandler'),('0x100F','Format memory','PtpFormatStoreHandler'),('0x1012','Protect object','PtpSetObjectProtectionHandler'),('0x101B','Download part of an object','PtpGetObjectHandler'),('0x9005','Like 0x100C, "EK" variant','PtpSendObjectInfoHandler'),('0x9006','Like 0x100D, "EK" variant','PtpSendObjectHandler')])+'''

## What it means

- **`0x9005` and `0x9006` are not hidden control commands:** they point to the same functions that receive a file. `0x9005` also checks that the name is not empty and that the file does not exist yet.
- **Shooting from the computer (`0x100E`) is not in the table**, and the camera does not announce it.
- `HcePtpVendorDevicePropHandler`, meant for custom properties, is empty.
- `0x1014`–`0x1016` (properties) are announced by the camera but not registered in this function; the camera declares zero properties.
''')
exec(open('extra.py').read())
nf=len(FA); cert=sum(sure(info[a][2]) for a in FA); ex=sum(G[a]['src']=='fde' for a in FA); nor=sum(callers_(a)=='—' for a in FA); ele=sum(b is not None for b in B.values())
put('README.md',f'''# ST500 firmware 1008241 wiki

Map of the **{it(nf)} named functions** in the global Samsung ST500 firmware. It comes from reading the code; tests on the camera are in the [studies](../analisi/studio/prove-usb.md) and in [firmware-custom](../firmware-custom/README.md).

## Where to start

- [Architecture](architettura.md): layers, power on, path of a shot, threads
- [Files on the card](file-su-scheda.md): the files the firmware looks for, including the RAW one
- [USB and PTP](usb-ptp.md): the commands accepted from the computer
- [USB remote control](controllo-remoto-usb.md): the hidden protocol, also tested for shooting and writing to RAM
- [Styles and color](stili-colore.md): curves, matrices and values of the Photo Styler
- [Camera modes](modi.md): modes, and key combinations to avoid
- [Firmware update](aggiornamento.md): how the firmware is written
- [Monitor commands](comandi-monitor.md): the internal command line
- [Parameters](parametri.md) and [internal messages](messaggi.md)
- [Resources](risorse.md) and [auxiliary code](codice-ausiliario.md)
- [Configuration entries](configurazione.md): who reads and writes each setting
- [Alphabetical index](indice/README.md): find a function by name
- [funzioni.csv](funzioni.csv): everything in one table, with the full call lists

To customize the look: [Image rendering](resa/README.md), [White balance and color](bianco/README.md), [Exposure](esposizione/README.md). Practical conclusions are in the [notes](../firmware-note.md).

## In-depth studies

- [USB tests on the camera](../analisi/studio/prove-usb.md): what really works
- [Color, white balance and RAW](../analisi/studio/colore.md)
- [Exposure and flash](../analisi/studio/esposizione.md)
- [Optics and hardware](../analisi/studio/ottica-hardware.md)
- [Interface and menus](../analisi/studio/interfaccia.md)
- [Messages and parameters](../analisi/studio/messaggi-parametri.md)
- [USB, all commands](../analisi/studio/usb.md)
- [Values read over USB](../analisi/studio/letture-usb.md)
- [Monitor commands](../analisi/studio/monitor.md)
- [Boot, update and recovery](../analisi/studio/aggiornamento.md)
- [Calibration and configuration](../analisi/studio/configurazione.md)

## Areas

| Area | Functions | Code |
|---|--:|--:|
'''+'\n'.join(f'| [{t}]({d}/README.md) | {it(stats[k][0])} | {it(stats[k][1]//1024)} KB |' for k,d,t,_ in AREE)+f'''
| **Total** | **{it(nf)}** | **{it(code_b//1024)} KB** |

## How to read the tables

- **Seen in the code** holds only facts: data used, texts quoted, and what the simplest functions do ({it(ele)}), taken from their instructions. The few functions studied by hand have a real description. For the others the name is the main clue, and a name can mislead.
- **Calls** and **Called by** show the first five names; `+N` says how many are missing. The full lists are in the CSV. "Via pointer" means the address is taken, not necessarily run.
- **Certain**: the source file is named in the code ({it(cert)} functions). **Deduced**: area chosen from position and name ({it(nf-cert)} functions), so some may be wrong.

## Limits

- **Functions with no known reference:** {it(nor)} have "—" under *Called by*. They may be unused, or called in a way the analysis does not see.
- **Sizes:** {it(ex)} are exact, from the compiler's tables; {it(nf-ex)} are estimated.
- **Code not in the total:** the loader ({it(EXTRA['lr'])} functions recognized out of {it(EXTRA['lo'])}) and the audio coprocessor ({it(EXTRA['cop'])}) are in [Auxiliary code](codice-ausiliario.md).
- **What functions do:** all have a name, a position and links, but only a small part was read and fully understood. The [reconstructed code](../analisi/README.md) is not included in the public copy.
- Functions the compiler placed inside others are not listed separately.
- Addresses are valid **only for global version 1008241**.
''')
