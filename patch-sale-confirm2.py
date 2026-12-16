import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
s=s.replace('if(b)b.onclick=function(){if(confirm("Live করে দিব? OK = SALE LIVE"))save(false)};',
'if(b)b.onclick=function(){if(b.dataset.armed){b.dataset.armed="";b.textContent="💾 Save Sale";save(false);}else{b.dataset.armed="1";b.textContent="✅ Live করে দিব? আবার ট্যাপ করুন";setTimeout(function(){b.dataset.armed="";b.textContent="💾 Save Sale";},5000);}};',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
