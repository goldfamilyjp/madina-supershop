import sys,json
# products.json categories
p=sys.argv[1]
if p.endswith('.json'):
    d=json.load(open(p,encoding='utf-8'))
    have={c['id'] for c in d['categories']}
    add=[
     ("bangladeshi","🇧🇩 Bangladeshi Special","バングラデシュ特集","🇧🇩"),
     ("indian","🇮🇳 Indian Special","インド特集","🇮🇳"),
     ("pakistani","🇵🇰 Pakistani Special","パキスタン特集","🇵🇰"),
     ("sri-lankan","🇱🇰 Sri Lankan Special","スリランカ特集","🇱🇰"),
     ("nepali","🇳🇵 Nepali Special","ネパール特集","🇳🇵"),
     ("japanese","🇯🇵 Japanese Corner","日本のコーナー","🇯🇵"),
     ("bbq","BBQ & Grill","バーベキュー・グリル","🍖"),
     ("bakery","Bakery & Baking","ベーカリー・製菓材料","🥖"),
     ("dairy","Dairy & Eggs","乳製品・卵","🥛"),
     ("household","Household Essentials","日用品・家庭用品","🧺"),
     ("baby","Baby & Kids","ベビー・キッズ","🍼"),
     ("islamic","Prayer & Islamic Items","礼拝・イスラム用品","🕌"),
     ("combo","Combo Packs","お得なセット","🎁"),
     ("new-arrival","New Arrivals","新入荷","🆕"),
    ]
    # insert country specials after indonesia-special
    idx=1 if d['categories'] and d['categories'][0]['id']=='indonesia-special' else 0
    for i,(cid,en,jp,icon) in enumerate(add):
        if cid not in have:
            d['categories'].insert(idx+i,{"id":cid,"en":en,"jp":jp,"icon":icon})
    json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
    print('categories',len(d['categories']))
else:
    s=open(p,encoding='utf-8').read()
    s=s.replace('.wrap>#chips{grid-column:1;grid-row:1/span 30;position:sticky;top:14px;',
                '.wrap>#chips{grid-column:1;grid-row:1/span 30;position:sticky;top:14px;align-self:start;')
    open(p,'w',encoding='utf-8').write(s); print('patched OK')
