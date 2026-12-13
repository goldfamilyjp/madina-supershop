#!/usr/bin/env python3
import json,sys
path=sys.argv[1]
d=json.load(open(path,encoding='utf-8'))
cats=d.get('categories',[])
ind=[c for c in cats if c.get('id')=='indonesia-special']
rest=[c for c in cats if c.get('id')!='indonesia-special']
d['categories']=ind+rest
json.dump(d,open(path,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('patched OK',path)
