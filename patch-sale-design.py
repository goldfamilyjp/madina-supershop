import sys,re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
css='''<style id="sale-design-fix">
#saleSearch,#saleItem,#salePct,#salePrice,#saleBadge{border:3px solid #0a7a42!important;border-radius:14px!important;background:#fff!important;color:#111!important}
#saleSaveBtn{font-size:26px!important;padding:18px!important;width:100%!important;border-radius:16px!important}
#saleOffBtn{font-size:20px!important;padding:14px!important;width:100%!important;border-radius:16px!important;margin-top:10px}
#saleMsg{border-radius:14px!important}
</style>
<script>
document.addEventListener("DOMContentLoaded",function(){
 var prev=document.createElement("div");prev.id="salePreview";prev.style.cssText="font-size:24px;font-weight:900;padding:16px;background:#e8f7ee;border:3px dashed #0a7a42;border-radius:14px;margin:12px 0";
 var btn=document.getElementById("saleSaveBtn");if(btn)btn.parentElement.insertBefore(prev,btn);
 function upd(){var sel=document.getElementById("saleItem");if(!sel)return;var base=Number(sel.options[sel.selectedIndex].dataset.price);var pct=Number(document.getElementById("salePct").value);var price=Number(document.getElementById("salePrice").value);if(pct>0)price=Math.round(base*(100-pct)/100/10)*10;prev.textContent=price>0?("👀 "+sel.options[sel.selectedIndex].text.split("(")[0]+" : "+base+"円 → "+price+"円 SALE"):"👀 Discount % অথবা Sale price দিন";}
 ["saleItem","salePct","salePrice"].forEach(function(id){var e=document.getElementById(id);if(e){e.addEventListener("input",upd);e.addEventListener("change",upd);}});upd();
});
</script>'''
assert 'sale-design-fix' not in s
s=s.replace('</head>',css+'</head>',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
