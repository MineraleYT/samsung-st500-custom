import pickle,struct,collections
from lib import *
raw=bytes(im)
F,jt,ptr=pickle.load(open('F.pkl','rb')); FS={f[0]:f for f in F}
# FDE: len, cieptr, pc, range : find records where pc is symbol & range small & chain by len
fd={}; locs=[]
for i in range(len(W)-3):
    if W[i+2] in seen and 12<=W[i]<4096 and W[i]&3==0 and 4<=W[i+3]<0x20000 and W[i+3]&3==0 and 0<W[i+1]<0x400000:
        # cie check
        c=i-W[i+1]//4+1
        if W[i+1]&3==0 and c>=0 and W[c+1]==0 and 8<=W[c]<64: fd[W[i+2]]=W[i+3]; locs.append(BASE+i*4)
print('fde',len(fd),hex(min(locs)),hex(max(locs)))
print('in F not fde',len([a for a in FS if a not in fd]),'fde not in F',len([a for a in fd if a not in FS]))
print([(hex(a),FS[a][3][0],FS[a][1]) for a in FS if a not in fd][::40])
print([(hex(a),seen[a][-1][1],fd[a]) for a in fd if a not in FS][::60])
dif=[(hex(a),FS[a][3][0],FS[a][1]*4,fd[a]) for a in fd if a in FS and abs(FS[a][1]*4-fd[a])>8]; print('size diff',len(dif),dif[:15])
# FDEs whose pc is no symbol
un=0;ul=[]
lo,hi=min(locs),max(locs)
p=(lo-BASE)//4
n=0
while BASE+p*4<=hi+4096 and W[p]:
    if W[p+1]!=0:
        n+=1
        if W[p+2] not in seen: un+=1; ul.append((hex(W[p+2]),hex(W[p+3])))
    p+=W[p]//4+1
print('walk',n,'nosym',un,ul[:10],hex(BASE+p*4))
pickle.dump(fd,open('fde.pkl','wb'))
