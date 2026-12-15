import sys,re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
s=re.sub(r'<style id="pc-sidebar-fix">.*?</style>','',s,flags=re.S)
css='''<style id="pc-sidebar-fix">
@media(min-width:1024px){
 html,body{overflow-x:hidden!important}
 .wrap{max-width:1280px;width:100%;box-sizing:border-box;display:grid;grid-template-columns:230px minmax(0,1fr);column-gap:20px;align-items:start}
 .wrap>*{grid-column:2;min-width:0;max-width:100%}
 .wrap>#chips{grid-column:1;grid-row:1/span 30;position:sticky;top:14px;flex-direction:column;max-height:calc(100vh - 28px);overflow-y:auto;overflow-x:hidden;padding-right:6px}
 .wrap>#chips .chip{width:100%;box-sizing:border-box;justify-content:flex-start;text-align:left;border-radius:14px;white-space:normal}
 .grid{grid-template-columns:repeat(auto-fill,minmax(200px,1fr))}
 img{max-width:100%}
}
</style>'''
s=s.replace('</head>',css+'</head>',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
