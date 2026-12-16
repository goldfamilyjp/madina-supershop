import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
# sale message + validation
s=s.replace('else if(price>0)items[id]=','else if(!(price>0)){m.textContent="⚠️ Discount % or Sale price দিন";m.style.background="#f8d7da";return;}else items[id]=',1)
s=s.replace('document.getElementById("saleMsg").textContent="Saved ✓ "+id+" "+(items[id]||"OFF");',
'var mm=document.getElementById("saleMsg");mm.textContent="Saved ✓ "+sel.options[sel.selectedIndex].text+" → "+(items[id]?items[id].price+" yen SALE ON":"OFF");mm.style.background="#d4edda";mm.style.fontSize="24px";',1)
# delete button with confirmation, hide locally
old="""  return html + '</div>';
}
function restaurantSectionHtml"""
new="""  var key=row.join("|").slice(0,200);
  var del=JSON.parse(localStorage.getItem("madina_deleted_rows")||"[]");
  if(del.indexOf(key)>=0) return "";
  html+='<button type="button" onclick="deleteRestRow(this)" data-key="'+esc(key)+'" style="margin-top:10px;background:#c62828;color:#fff;border:none;border-radius:10px;padding:12px 20px;font-size:18px;font-weight:900;cursor:pointer">🗑 Delete</button>';
  return html + '</div>';
}
window.deleteRestRow=function(btn){if(!confirm("Delete this entry? / 削除しますか？"))return;var k=btn.getAttribute("data-key");var del=JSON.parse(localStorage.getItem("madina_deleted_rows")||"[]");del.push(k);localStorage.setItem("madina_deleted_rows",JSON.stringify(del));btn.parentElement.remove();alert("Deleted ✓");};
function restaurantSectionHtml"""
assert old in s; s=s.replace(old,new,1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
