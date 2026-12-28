import re,sys
from lib import *
t=open(sys.argv[1]).read()
def look(a):
    try:
        s=cstr(a)
        if len(s)>0 and all(32<=ord(c)<127 or c in '\n\r\t\x1b' for c in s): return '"'+s[:90].replace('\n','\\n').replace('\x1b[31m','').replace('\x1b[0m','')+'"'
    except Exception: pass
def r(m):
    a=int(m.group(1),16)
    if not BASE<=a<END: return m.group(0)
    s=look(a)
    n=seen[a][-1][1] if a in seen else None
    if n and not re.match(r'[._$]*LC\d|__FUNC|__func',n): return n
    return s or nm(a)
t=re.sub(r'&?_?STR_([89a][0-9a-f]{7})',r,t)
t=re.sub(r'&?(?:FUN|DAT|LAB|PTR_DAT|s_\w*?|func_0x|uRam|iRam|cRam|bRam|pcRam|sRam|puRam|piRam|_DAT|UNK)_?(?:0x)?([89a][0-9a-f]{7})',r,t)
t=re.sub(r'0x([89a][0-9a-f]{7})\b',r,t)
t=re.sub(r'\n\s*/\* WARNING[^\n]*','',t); t=re.sub(r'\n\s*\n+','\n',t); t=t.replace('(*(code *)&','(').replace('(undefined *)','')
open(sys.argv[2],'w').write(t)
