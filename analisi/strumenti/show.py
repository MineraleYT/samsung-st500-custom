import re,sys,pickle,os
if not os.path.exists('alln.pkl') or os.path.getmtime('alln.pkl')<os.path.getmtime('alln.c'):
    t=open('alln.c').read(); D={}
    for m in re.finditer(r'// ==== (\S+) @(\S+)\n(.*?)(?=\n// ==== |\Z)',t,re.S): D.setdefault(m[1],m[3])
    pickle.dump(D,open('alln.pkl','wb'))
D=pickle.load(open('alln.pkl','rb'))
if __name__=='__main__':
    for n in sys.argv[1:]:
        b=D.get(n,'(manca)'); b=re.sub(r'\n  (undefined\d?|int|uint|char|short|ushort|byte|bool|longlong|ulonglong|code|void) [^=;(]*;','',b)
        print('=== '+n); print(b)
