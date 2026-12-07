# Оплаченные заказы Директа: UTM заказа WooCommerce (отчет виджета) против последнего значимого источника Метрики (logs_visits.tsv).
# Запуск: python3 -I attr_orders.py <отчет виджета .md> logs_visits.tsv
import csv,re,sys,datetime as dt,collections
f,logs=sys.argv[1],sys.argv[2]
orders=[]
for l in open(f):
    if not l.startswith('| 568'): continue
    c=[x.strip() for x in l.strip().strip('|').split('|')]
    d,m=c[1].split('.'); h,mi=c[2].split(':')
    m_=re.search(r'_(\d{9})$',c[11])
    orders.append(dict(t=dt.datetime(2026,int(m),int(d),int(h),int(mi)),n=c[0],st=c[3],s=int(c[4]),wc=m_.group(1) if c[9]=='yandex' and m_ else None,ym=None))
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
# 06.12 Direct order from previous widget report: feed, paid, 3832, UTM in order and in Metrika
orders.append(dict(t=dt.datetime(2026,12,6,14,34),n='06.12',st='Выполнен',s=3832,wc='716703431',ym='716703431'))
paid=lambda o:o['st']!='Не удался' and o['s']>=100
camps={'716703308':'Бренд','716703431':'Товарная','716705252':'Ретаргетинг','716887296':'РСЯ НГ'}
spend={'w':{'716703308':4841.94,'716703431':24510.29,'716705252':41041.39,'716887296':1495.35},
       'm':{'716703308':4032.96,'716703431':18300.00,'716705252':41041.39,'716887296':1495.35}}
for per in ('m','w'):
    print('==== ', '01-06.12' if per=='m' else '30.11-06.12')
    res=collections.defaultdict(lambda:collections.defaultdict(lambda:[0,0]))
    for o in orders:
        if per=='m' and o['t'].date()<dt.date(2026,12,1): continue
        if not paid(o): continue
        for method,cid in (('wc',o['wc']),('ym',o['ym']),('union',o['wc'] or o['ym'])):
            if cid: res[method][cid][0]+=1; res[method][cid][1]+=o['s']
        if o['wc'] and o['ym'] and o['wc']!=o['ym']: print('CONFLICT',o)
    for method in ('wc','ym','union'):
        tot=[0,0]
        for cid,nm in camps.items():
            n,s=res[method][cid]; tot[0]+=n; tot[1]+=s
            print(method,nm,n,s,'ДРР %.1f%%'%(spend[per][cid]/s*100) if s else '-')
        sp=sum(spend[per].values())
        print(method,'ИТОГО',tot[0],tot[1],'расход %.2f'%sp,'ДРР %.1f%%'%(sp/tot[1]*100))
