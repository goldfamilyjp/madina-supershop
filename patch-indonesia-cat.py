#!/usr/bin/env python3
import json,sys
path=sys.argv[1]
d=json.load(open(path,encoding='utf-8'))
cats=d.setdefault('categories',[])
if not any(c.get('id')=='indonesia-special' for c in cats):
    cats.append({"id":"indonesia-special","en":"Indonesia Special","jp":"インドネシア・スペシャル","icon":"🇮🇩"})
for p in d.get('products',[]):
    name=(p.get('en') or '').lower()
    if 'indomie' in name or 'indonesia' in name:
        cs=p.get('cats') or ([p['cat']] if p.get('cat') else [])
        if 'indonesia-special' not in cs: cs.append('indonesia-special')
        p['cats']=cs
json.dump(d,open(path,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('patched OK',path)
