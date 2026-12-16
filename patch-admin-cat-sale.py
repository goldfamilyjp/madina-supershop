import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
if 'admin.html' in p or 'catToggle' not in s and 'Restaurant Sale' in s:
    panel='''<section class="panel" id="catTogglePanel"><h2>🏷️ Categories ON / OFF</h2><p class="hint">Tap ON/OFF, then Save. OFF category will not show in shop.</p><div id="catToggleList"></div><button type="button" class="big-btn gold" id="catToggleSave">💾 Save Categories</button><div class="msg" id="catToggleMsg" style="font-size:22px;font-weight:900;padding:14px"></div></section>
<script>
document.addEventListener("DOMContentLoaded",function(){
 function render(){var box=document.getElementById("catToggleList");if(!box||typeof state==="undefined")return;box.innerHTML="";(state.categories||[]).forEach(function(c,i){var d=document.createElement("div");d.style.cssText="display:flex;justify-content:space-between;align-items:center;padding:12px;border-bottom:1px solid #ddd;font-size:20px;font-weight:700";var off=c.hidden===true;d.innerHTML="<span>"+(c.icon||"")+" "+(c.en||c.id)+"</span>";var b=document.createElement("button");b.type="button";b.textContent=off?"OFF":"ON";b.style.cssText="font-size:20px;font-weight:900;padding:10px 22px;border-radius:999px;border:none;color:#fff;background:"+(off?"#999":"#0a7a42");b.onclick=function(){c.hidden=!off;render();};d.appendChild(b);box.appendChild(d);});}
 var sv=document.getElementById("catToggleSave");if(sv)sv.onclick=function(){var m=document.getElementById("catToggleMsg");m.textContent="Saving...";m.style.background="#fff3cd";saveToGitHub().then(function(){m.textContent="Saved ✓ Categories updated";m.style.background="#d4edda";}).catch(function(e){m.textContent="Save failed: "+e.message;m.style.background="#f8d7da";});};
 setInterval(render,3000);render();
});
</script>
'''
    assert 'catTogglePanel' not in s
    s=s.replace('<section class="panel"><h2>⏰ Restaurant Sale',panel+'<section class="panel"><h2>⏰ Restaurant Sale',1)
    s=s.replace('m.textContent="Saved ✓ "+id+" "+(items[id]||"OFF");','m.textContent="Saved ✓ "+sel.options[sel.selectedIndex].text+" → "+(items[id]?items[id].price+" yen SALE ON":"OFF");m.style.background="#d4edda";')
else:
    s=s.replace('CATEGORIES.forEach(function(c){','CATEGORIES.forEach(function(c){ if(c.hidden) return;',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
