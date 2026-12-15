import sys,re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
s=s.replace('max-height:calc(100vh - 28px);overflow-y:auto;overflow-x:hidden;','max-height:none;overflow:visible;')
open(p,'w',encoding='utf-8').write(s); print('patched OK')
