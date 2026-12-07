"""Оплаченные заказы Директа 17–30.11 по кампаниям и артикулам (метод как в декабре: UTM заказа или последний значимый переход в Метрике).
usage: python3 -I attr_nov.py <отчет виджета заказов 17–29.11 .md> logs_visits.tsv <отчет UTM 30.11–05.12 .md> <отчет заказов 30.11–07.12 .md>
- 17–29.11: заказы из отчета виджета, сверка с визитами Метрики по времени цели 703386212 (с 27.11) или 570909880 (до 27.11).
- 30.11: заказы и сверка из ../week-2026-11-30/products_breakdown.py.
Оплачен: любой статус, кроме «Не удался», «Отменён», «Возвращён». Не считаем: заказы до 100 ₽ (призовые коды, сертификаты 1 ₽) и тестовые (utm test / qa).
Пишет nov_orders.json и печатает разбивку."""
import contextlib, csv, collections, datetime as dt, io, json, os, re, runpy, sys

nov_md, logs, utm_md, day6_md = sys.argv[1:5]
HERE = os.path.dirname(os.path.abspath(__file__))
ROW = {'716703308': 'Брендовая', '716382798': 'Брендовая', '716703431': 'Товарная (фид)', '716479084': 'Товарная (фид)',
       '716479163': 'Товарная (фид)', '716501638': 'Товарная (фид)', '716705252': 'Ретаргетинг'}
UNPAID = ('Не удался', 'Отменён', 'Отменен', 'Возвращён')


def camp_id(source, campaign):
    m = re.search(r'_(\d{9})$', campaign or '')
    return m.group(1) if source in ('yandex', 'ya') and m else None


orders = []
for l in open(nov_md, encoding='utf-8'):
    if not re.match(r'\| 568\d{4} ', l):
        continue
    c = [x.strip() for x in l.strip().strip('|').split('|')]
    d, m = c[1].split('.'); h, mi = c[2].split(':')
    items = [re.match(r'(.+), (\S+) \((\d+)\)$', x.strip()).groups() for x in c[5].split('; ')]
    orders.append(dict(n=c[0], t=dt.datetime(2026, int(m), int(d), int(h), int(mi)), status=c[3], s=int(c[4]),
                       skus=[i[1] for i in items], promo=c[6], pay=c[7], via='YCP' if c[8] == 'пусто' else 'web',
                       src=c[9], med=c[10], wc=camp_id(c[9], c[11]), test=c[9] == 'test', ym=None))

ev = []  # (время, цель, кампания Директа по последнему значимому переходу)
for r in csv.DictReader(open(logs, encoding='utf-8'), delimiter='\t'):
    ids = [x.strip() for x in r['ym:s:goalsID'].strip('[]').split(',') if x.strip()]
    ts = re.findall(r"\d{4}-\d\d-\d\d \d\d:\d\d:\d\d", r['ym:s:goalsDateTime'])
    cid = camp_id(r['ym:s:lastsignUTMSource'], r['ym:s:lastsignUTMCampaign'])
    seen = set()
    for g, t in zip(ids, ts):
        if g in ('703386212', '570909880') and (g, t) not in seen:
            seen.add((g, t)); ev.append((dt.datetime.strptime(t, '%Y-%m-%d %H:%M:%S'), g, cid))
ev.sort()
used = set()
for o in sorted(orders, key=lambda o: o['t']):
    goal = '703386212' if o['t'] >= dt.datetime(2026, 11, 27) else '570909880'
    lo, hi = (-60, 150) if goal == '703386212' else (-120, 150)
    best = None
    for i, e in enumerate(ev):
        if i in used or e[1] != goal:
            continue
        d = (e[0] - o['t']).total_seconds()
        if lo <= d <= hi and (best is None or abs(d) < abs(best[1])):
            best = (i, d)
    if best:
        used.add(best[0]); o['ym'] = ev[best[0]][2]; o['ym_matched'] = True

# 30.11 из разбора недели
wk = os.path.join(HERE, '..', 'week-2026-11-30')
cwd = os.getcwd(); os.chdir(wk)
sys_argv = sys.argv; sys.argv = ['products_breakdown.py', utm_md, day6_md, 'logs_visits.tsv']
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path('products_breakdown.py')
sys.argv = sys_argv; os.chdir(cwd)
for o in g['real']:
    if o['t'].date() == dt.date(2026, 11, 30):
        orders.append(dict(n=o['n'], t=o['t'], status='оплачен', s=o['s'], skus=[o['sku']], promo='', pay='', via=o['via'],
                           src='', med='', wc=o['wc'], test=False, ym=o['ym']))

real = [o for o in orders if o['status'] not in UNPAID and o['s'] >= 100 and not o['test']]
for o in real:
    o['cid'] = o['wc'] or o['ym']
    o['row'] = ROW.get(o['cid']) if o['cid'] else None
    o['key'] = ' + '.join(o['skus'])
direct = [o for o in real if o['row']]

print('заказов в отчете 17–29.11:', sum(1 for o in orders if o['t'].date() < dt.date(2026, 11, 30)))
print('оплачено (без призовых и тестов) 17–30.11:', len(real), sum(o['s'] for o in real))
print('Директ:', len(direct), sum(o['s'] for o in direct))
print('  по UTM заказа:', sum(1 for o in direct if o['wc']), sum(o['s'] for o in direct if o['wc']),
      '| по Метрике:', sum(1 for o in direct if o['ym']), sum(o['s'] for o in direct if o['ym']),
      '| совпадают:', sum(1 for o in direct if o['wc'] and o['wc'] == o['ym']))
ids_seen = collections.Counter(o['cid'] for o in real if o['cid'])
print('кампании в заказах:', dict(ids_seen))
agg = collections.OrderedDict()
for row in ('Брендовая', 'Товарная (фид)', 'Ретаргетинг'):
    a = collections.defaultdict(lambda: [0, 0])
    for o in direct:
        if o['row'] == row:
            a[o['key']][0] += 1; a[o['key']][1] += o['s']
    agg[row] = sorted(a.items(), key=lambda kv: -kv[1][1])
    print(f"\n{row}: {sum(v[0] for _, v in agg[row])} / {sum(v[1] for _, v in agg[row])}")
    for k, v in agg[row]:
        print('  ', k, v)
print('\nзаказы Директа:')
for o in sorted(direct, key=lambda o: o['t']):
    print(' ', o['n'], o['t'].strftime('%d.%m %H:%M'), o['status'], o['s'], o['key'], 'wc', o['wc'], 'ym', o['ym'], o['row'])
site = collections.defaultdict(lambda: [0, 0])
for o in real:
    site[o['key']][0] += 1; site[o['key']][1] += o['s']
json.dump(dict(rows={k: v for k, v in agg.items()}, site=sorted(site.items(), key=lambda kv: -kv[1][1]),
               direct=[dict(n=o['n'], t=o['t'].isoformat(), s=o['s'], key=o['key'], wc=o['wc'], ym=o['ym'], row=o['row']) for o in direct]),
          open(os.path.join(HERE, 'nov_orders.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
