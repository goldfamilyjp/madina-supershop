import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
css='''<style id="pc-sidebar-fix">
@media(min-width:1024px){
 .wrap{max-width:1280px;display:grid;grid-template-columns:240px 1fr;column-gap:22px;align-items:start}
 .wrap>*{grid-column:2}
 .wrap>#chips{grid-column:1;grid-row:1/span 20;position:sticky;top:14px;flex-direction:column;overflow:visible;max-height:calc(100vh - 28px);overflow-y:auto;padding-right:6px}
 .wrap>#chips .chip{width:100%;justify-content:flex-start;text-align:left;border-radius:14px}
 .grid{grid-template-columns:repeat(auto-fill,minmax(220px,1fr))}
}
</style>'''
assert 'pc-sidebar-fix' not in s
s=s.replace('</head>',css+'</head>',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
