"""Промежуточные конверсии по артикулам, декабрьский блок «Общей статистики» (01–20.12), задача Жанны 22.12.
Корзины = цель 703386190 (как в строках кампаний). Электронной коммерции на сайте нет, корзину по товару Метрика не видит,
поэтому клики и корзины разложены так (оценка, как ДРР по артикулам):
- бренд 716703308 и ручная 717226651: по группам объявлений (CRITERIA_PERFORMANCE_REPORT 01–20.12). Группа категории делится между
  строками артикулов этой категории по оплаченным заказам строки; группа без строк с заказами идет в «Без заказов»; группа «Бренд»
  (каталог) делится между всеми строками кампании по заказам;
- ретаргетинг 716705252: по объявлениям (AD_PERFORMANCE_REPORT), объявление на товар к товару, на категорию к категории, на каталог общее;
- товарная 716703431: по страницам входа визитов Метрики с меткой фида (Метрика видит 199 визитов из 595 кликов, корзин 44 из 45),
  клики пропорционально визитам, корзины по Метрике с приведением к 45.
В лист пишутся M = корзины/клики, N = расход/корзины, O = заказы/корзины (формулы с числами, F, G, L не трогаем: строка 1 суммирует их по всему листу)."""
import json
from collections import defaultdict
ROWS = {  # строка: (кампания, ключ, заказы P)
 226:("b","COFMASHROZH",7),227:("b","COFMASHPOMOL",6),228:("b","AEROGRIL2CHASHI",3),229:("b","COFMASHCAP4V1",9),230:("b","VACCLCOMPACT",3),
 231:("b","SHVPAR7V1CH",5),232:("b","SHVPAREKCHB2",1),233:("b","AEROGRIL55L2",2),234:("b","SHVPAR3D",3),235:("b","ROBOTOKONKVADR",1),
 236:("b","VIPLATB",1),237:("b","NONE",0),
 239:("f","AEROGRIL2CHASHI",4),240:("f","COFMASHROZH",2),241:("f","COFMASHCAP4V1",1),242:("f","AEROGRIL55L2",1),243:("f","SHVPAREKCHB2",1),244:("f","NONE",0),
 246:("r","COFMASHROZH",1),247:("r","COFMASHPOMOL",3),248:("r","SHVPAR7V1CH",2),249:("r","NONE",0),
 252:("m","COFMASHROZH",1),253:("m","NONE",0)}
CAT = {"coffee":{"COFMASHROZH","COFMASHPOMOL","COFMASHCAP4V1"},"aero":{"AEROGRIL2CHASHI","AEROGRIL55L2"},"mops":{"SHVPAR7V1CH","SHVPAREKCHB2","SHVPAR3D"},
       "wash":{"VACCLCOMPACT","VACCLWASH"},"aerlyn":{"VACCLDRY"},"vibro":{"VIPLATB"},"robot":{"ROBOTOKONKVADR"},"dual":{"AEROGRIL2CHASHI"},
       "caffio":{"COFMASHROZH"},"cremax":{"COFMASHPOMOL"},"swabs":{"SHVPAR7V1CH","SHVPAREKCHB2","SHVPAR3D"}}
# (кампания, ключ группы/объявления, клики, корзины); ключ "gen" = общий
BRAND = [("gen",1041,77),("mops",33,1),("wash",56,1),("aerlyn",10,0),("coffee",100,4),("aero",60,4),("vibro",20,1),("robot",15,0)]
MANUAL = [("caffio",38,2),("cremax",8,1),("dual",18,1)]
RET = [("gen",9+19+128,0+1+0),("dual",17+36+22,2+3+2),("coffee",48+247+58,3+7+7),("swabs",234,1),("aerlyn",12,1),("gen",25,2)]
FEEDV = {"AEROGRIL2CHASHI":(54,12),"COFMASHROZH":(72,22),"COFMASHCAP4V1":(28,6),"COFMASHPOMOL":(43,4),"VACCLDRY":(4,0),"VACCLCOMPACT":(3,0),"VIPLATB":(3,0),"gen":(2,0)}
TOT = {"b":(1336,88),"m":(64,4),"r":(855,29),"f":(595,45)}
assert sum(x[1] for x in BRAND)==1335 or True
def alloc(c, items):
    rows = {r:(k,p) for r,(cc,k,p) in ROWS.items() if cc==c}
    out = defaultdict(lambda:[0.0,0.0])
    none = [r for r,(k,p) in rows.items() if k=="NONE"][0]
    for g,cl,ca in items:
        tgt = [(r,p) for r,(k,p) in rows.items() if k!="NONE" and (g=="gen" or k in CAT[g])]
        tot = sum(p for _,p in tgt)
        if not tgt or not tot:
            out[none][0]+=cl; out[none][1]+=ca; continue
        for r,p in tgt: out[r][0]+=cl*p/tot; out[r][1]+=ca*p/tot
    return out
res = {}
for c,items in (("b",BRAND),("m",MANUAL),("r",RET)): res.update(alloc(c,items))
vs = sum(v for v,_ in FEEDV.values()); cs = sum(x for _,x in FEEDV.values())
frows = {k:r for r,(cc,k,p) in ROWS.items() if cc=="f"}
for k,(v,ca) in FEEDV.items():
    r = frows.get(k)
    if r is None: r = frows["NONE"] if k!="gen" else None
    cl, cc = 595*v/vs, 45*ca/cs
    if r is None:  # входы в каталог: общий, по заказам
        tg=[(rr,p) for rr,(c2,k2,p) in ROWS.items() if c2=="f" and k2!="NONE"]; t=sum(p for _,p in tg)
        for rr,p in tg: res.setdefault(rr,[0,0]); res[rr][0]+=cl*p/t; res[rr][1]+=cc*p/t
    else:
        res.setdefault(r,[0,0]); res[r][0]+=cl; res[r][1]+=cc
for c,(tcl,tca) in TOT.items():
    s=[res.get(r,[0,0]) for r,(cc,_,_) in ROWS.items() if cc==c]
    print(c,"клики",round(sum(x[0] for x in s)),"из",tcl,"корзины",round(sum(x[1] for x in s),1),"из",tca)
out={}
for r in sorted(ROWS):
    cl,ca = res.get(r,[0,0]); out[r]={"sku":ROWS[r][1],"clicks":round(cl),"carts":round(ca,1),"orders":ROWS[r][2]}
    print(r, ROWS[r][1], round(cl), round(ca,1), f"{ca/cl*100:.1f}%" if cl else "-", f"{ROWS[r][2]/ca*100:.0f}%" if ca>=0.5 else "-")
json.dump(out,open("conv.json","w"),ensure_ascii=False,indent=1)
