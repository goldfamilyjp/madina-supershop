import sys,re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
css='''<style id="sidebar-fixed-fix">
@media(min-width:1024px){
 .wrap{padding-left:262px!important}
 .wrap>#chips{position:fixed!important;left:max(12px,calc(50vw - 640px));top:14px;width:230px;max-height:calc(100vh - 28px);overflow:visible;z-index:50;background:#fff;border-radius:16px;padding:10px;box-shadow:0 4px 18px rgba(0,0,0,.12)}
}
 .wrap>#chips .chip{padding:5px 8px!important;font-size:12px!important}
</style>'''
assert 'sidebar-fixed-fix' not in s
s=s.replace('</head>',css+'</head>',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
