import sys,re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
# dedupe identical sale scripts
parts=re.findall(r'<script>document\.addEventListener\("DOMContentLoaded",function\(\)\{function cur\(\).*?</script>',s,re.S)
if len(parts)>1:
    for extra in parts[1:]: s=s.replace(extra,'',1)
s=s.replace('if(b)b.onclick=function(){save(false)};',
'if(b)b.onclick=function(){if(confirm("Live করে দিব? OK = SALE LIVE"))save(false)};',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK',len(parts))
