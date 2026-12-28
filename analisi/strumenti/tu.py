import pickle,re,collections
G=pickle.load(open('G.pkl','rb')); FA=sorted(G)
rx=re.compile(r'^(\.\./|Os/|Zcam/|Ip/|DirectMovie/|Independent/|Zburn/|/cygdrive).*\.(c|cc|cpp)$')
spans={}
for a in FA:
    for s in G[a]['st']:
        if rx.match(s):
            if s.endswith('ApsLoadObject.c') and a>0x80200000: continue
            if s.endswith('AvLibApiDef.c') and False: pass
            spans.setdefault(s,[]).append(a)
