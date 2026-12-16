import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
s=s.replace('    data.rows.forEach(function(row){\n      try {',
'    var _del=JSON.parse(localStorage.getItem("madina_deleted_rows")||"[]");\n    data.rows.filter(function(row){return _del.indexOf(row.join("|").slice(0,200))<0;}).forEach(function(row){\n      try {',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
