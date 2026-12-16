import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
old="""  (data.rows || []).forEach(function(row){"""
new="""  var _del=JSON.parse(localStorage.getItem("madina_deleted_rows")||"[]");
  (data.rows || []).filter(function(row){return _del.indexOf(row.join("|").slice(0,200))<0;}).forEach(function(row){"""
assert old in s; s=s.replace(old,new,1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
