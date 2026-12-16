import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
css='''<style id="sale-pro-fix">
section.panel:has(#saleSaveBtn){background:linear-gradient(160deg,#063d22,#0a7a42)!important;border:4px solid #d4af37!important;border-radius:22px!important;padding:22px!important;color:#fff!important}
section.panel:has(#saleSaveBtn) h2{color:#ffd54f!important;font-size:34px!important;text-align:center}
section.panel:has(#saleSaveBtn) label{color:#fff!important;font-size:22px!important;font-weight:900;display:block;margin:16px 0}
section.panel:has(#saleSaveBtn) .hint{color:#e8f7ee!important;font-size:19px!important;text-align:center}
#saleSaveBtn{background:linear-gradient(90deg,#d4af37,#ffd54f)!important;color:#063d22!important;font-size:30px!important}
#saleOffBtn{background:#c62828!important;color:#fff!important}
#salePreview{background:#fff!important;color:#b3001b!important;text-align:center}
#saleList{color:#fff;font-size:20px;margin-top:14px}
</style>'''
assert 'sale-pro-fix' not in s
s=s.replace('</head>',css+'</head>',1)
s=s.replace('<h2>⏰ Restaurant Sale — Any Item</h2>','<h2>🔥 RESTAURANT SALE 🔥</h2>',1)
s=s.replace('1) Choose item 2) % OFF or sale price 3) SALE ON 4) Save. Menu label + old/sale price + cart calculation automatic.',
'STEP 1 Item বাছুন → STEP 2 Discount দিন → STEP 3 Save, Live!',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
