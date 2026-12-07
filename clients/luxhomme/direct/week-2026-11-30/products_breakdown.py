# Разбивка оплаченных заказов 30.11-06.12 по товарам: весь сайт и Директ.
# Запуск: python3 -I products_breakdown.py <отчет UTM 30.11-05.12 .md> <отчет заказов 30.11-07.12 .md> logs_visits.tsv
import csv,re,sys,datetime as dt,collections
utm_md,day6_md,logs=sys.argv[1:4]
NAME={'AEROGRIL2CHASHI':'Аэрогриль на 2 чаши','AEROGRIL55L2':'Аэрогриль AirChef','COFMASHROZH':'Кофемашина Caffio Professional',
'COFMASHPOMOL':'Кофемашина CremaX','COFMASHCAP4V1':'Кофемашина CoffeeMaker Classic (капсульная)','VACCLWASH':'Пылесос Aqvion Pro (моющий)',
'VACCLCOMPACT':'Пылесос Cleneo Pro (моющий компактный)','SHVPAREKCHB2':'Паровая швабра EcoSteam Pro','SHVPAR7V1CH':'Паровая швабра 7в1',
'ROBOTOKONKVADR':'Робот-мойщик окон uClean Max','VIPLATB':'Виброплатформа','gift-certificate-1':'Подарочный сертификат'}
BYNAME={'Аэрогриль AirChef':'AEROGRIL55L2','Пылесос Aqvion Pro':'VACCLWASH','Паровая швабра EcoSteam Pro':'SHVPAREKCHB2',
'Кофемашина Caffio Professional':'COFMASHROZH','CremaX':'COFMASHPOMOL'}
orders=[]
for l in open(utm_md):
    if not l.startswith('| 568'): continue
    c=[x.strip() for x in l.strip().strip('|').split('|')]
    d,m=c[1].split('.'); h,mi=c[2].split(':'); m_=re.search(r'_(\d{9})$',c[11])
    orders.append(dict(t=dt.datetime(2026,int(m),int(d),int(h),int(mi)),n=c[0],paid=c[3]!='Не удался',s=int(c[4]),
        sku=c[5].split(' (')[0],via='web',wc=m_.group(1) if c[9]=='yandex' and m_ else None,ym=None))
sec=False
for l in open(day6_md):
    if l.startswith('## 2.'): sec=True
    elif l.startswith('## 3.'): sec=False
    if not(sec and l.startswith('| 568')): continue
    c=[x.strip() for x in l.strip().strip('|').split('|')]
    h,mi=c[1].split(':'); m_=re.search(r'_(\d{9})',c[9])
    orders.append(dict(t=dt.datetime(2026,12,6,int(h),int(mi)),n=c[0],paid=c[2]!='Отменен',s=int(c[3].replace(' ','')),
        sku=BYNAME[c[4].split(' (')[0]],via='YCP' if 'YCP' in c[8] else 'web',wc=m_.group(1) if m_ else None,ym=None))
ev=[]
for r in csv.DictReader(open(logs),delimiter='\t'):
    ids=[x.strip() for x in r['ym:s:goalsID'].strip('[]').split(',') if x.strip()]
    ts=re.findall(r"\d{4}-\d\d-\d\d \d\d:\d\d:\d\d",r['ym:s:goalsDateTime'])
    for g,t in zip(ids,ts):
        if g=='703386212':
            m_=re.search(r'_(\d{9})$',r['ym:s:lastsignUTMCampaign'])
            ev.append((dt.datetime.strptime(t,'%Y-%m-%d %H:%M:%S'),m_.group(1) if r['ym:s:lastsignUTMSource']=='yandex' and m_ else None))
ev.sort(); used=set()
for o in orders:
    best=None
    for i,e in enumerate(ev):
        if i in used: continue
        d=(e[0]-o['t']).total_seconds()
        if -60<=d<=150 and (best is None or abs(d)<abs(best[1])): best=(i,d)
    if best: used.add(best[0]); o['ym']=ev[best[0]][1]
CAMP={'716703308':'бренд','716703431':'товарная','716705252':'ретаргетинг'}
real=[o for o in orders if o['paid'] and o['s']>=100]
prize=[o for o in orders if o['paid'] and o['s']<100]
print('всего оплачено',len(real)+len(prize),sum(o['s'] for o in real+prize),'| реальные',len(real),sum(o['s'] for o in real),'| призовые',len(prize),sum(o['s'] for o in prize))
agg=collections.OrderedDict()
for o in sorted(real,key=lambda o:o['sku']):
    a=agg.setdefault(o['sku'],dict(n=0,s=0,dn=0,ds=0,camps=collections.Counter(),dm=0,dms=0,ycp=0))
    a['n']+=1; a['s']+=o['s']; a['ycp']+=o['via']=='YCP'
    cid=o['wc'] or o['ym']
    if cid:
        a['dn']+=1; a['ds']+=o['s']; a['camps'][CAMP.get(cid,cid)]+=1
        if o['t'].date()>=dt.date(2026,12,1): a['dm']+=1; a['dms']+=o['s']
rows=sorted(agg.items(),key=lambda kv:-kv[1]['s'])
print('| Товар | Артикул | Заказы сайт | Выручка сайт | из них Директ | Выручка Директ | Кампании Директа | Директ 01-06.12 |')
for k,a in rows:
    print(f"| {NAME[k]} | {k} | {a['n']}{' (YCP '+str(a['ycp'])+')' if a['ycp'] else ''} | {a['s']} | {a['dn']} | {a['ds']} | {', '.join(f'{c} {n}' for c,n in a['camps'].items())} | {a['dm']} / {a['dms']} |")
print('итого',sum(a['n'] for a in agg.values()),sum(a['s'] for a in agg.values()),sum(a['dn'] for a in agg.values()),sum(a['ds'] for a in agg.values()),sum(a['dm'] for a in agg.values()),sum(a['dms'] for a in agg.values()))
print('prize skus',collections.Counter(o['sku'] for o in prize))
print('failed/cancelled',collections.Counter(o['sku'] for o in orders if not o['paid']))
