import sys,re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
m=re.search(r'<section class="panel" id="catTogglePanel">.*?</section>\s*<script>.*?</script>\s*',s,re.S)
assert m, 'panel not found'
panel=m.group(0); s=s.replace(panel,'',1)
s=s.replace('<div data-tabpage="products">','<div data-tabpage="products">\n'+panel,1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
