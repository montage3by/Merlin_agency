"""Снимает блок NEWYEAR20 с опубликованных статей декабря после окончания акции (купон до 31.12).
Пересобирает каждую опубликованную статью из исходника с promo=False (цены из каталога на момент запуска)
и обновляет запись в WP через update_published: статус, адрес и дата не меняются.

usage:
  python3 -I remove_promo.py            проверка без изменений на сайте: что изменится, нет ли NEWYEAR20 после пересборки
  python3 -I remove_promo.py --apply    обновить записи на сайте (только по команде; раньше 01.01.2027 по МСК не запускается)"""
import datetime as dt
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_posts as bp  # noqa: E402
from lux_blog import catalog, update_published  # noqa: E402

API = "https://luxhomme.store/wp-json"
MSK = dt.timezone(dt.timedelta(hours=3))
apply = "--apply" in sys.argv

if apply:
    today = dt.datetime.now(MSK).date()
    assert today >= dt.date(2027, 1, 1), f"акция идёт до 31.12, сегодня {today}"
    cp = json.load(urllib.request.urlopen(f"{API}/wc/v3/coupons?code=newyear20&_fields=code,date_expires,status", timeout=60))
    print("купон:", cp)

published = []
for n in sorted(bp.A):
    sf = os.path.join(HERE, f"draft_{n:02d}.json")
    if os.path.exists(sf):
        st = json.load(open(sf))
        if st.get("status") == "publish":
            published.append((n, st["id"], st["slug"]))
print("опубликовано:", len(published))

backup = {}
for n, _, _ in published:
    pf = os.path.join(HERE, f"post_{n:02d}.json")
    backup[pf] = open(pf, "rb").read() if os.path.exists(pf) else None

cat = catalog()
skipped = []
try:
    for n, pid, slug in published:
        live = json.load(urllib.request.urlopen(f"{API}/wp/v2/posts/{pid}?context=edit&_fields=status,slug,content", timeout=60))
        assert live["status"] == "publish" and live["slug"] == slug, (n, live["status"], live["slug"])
        try:
            p = bp.build(n, cat, promo=False)
        except (AssertionError, KeyError) as e:  # 17.12: в конфиге модели, которых нет в каталоге (uFit 2D Pro, 3D в статьях 03 и 08)
            skipped.append((n, pid, slug, repr(e)[:120]))
            print(f"   {n:02d} {pid} /blog/{slug} | ПРОПУЩЕНА: не собирается ({repr(e)[:80]}), снять NEWYEAR20 вручную")
            continue
        assert "NEWYEAR20" not in p["content"] and "31 декабря" not in p["content"], f"{n:02d}: упоминание акции осталось"
        had = "NEWYEAR20" in live["content"]["raw"]
        print(f"   {n:02d} {pid} /blog/{slug} | на сайте NEWYEAR20: {'есть' if had else 'нет'}")
        if apply and had:
            r = update_published(pid, slug, p["title"], p["content"], p["excerpt"])
            print("   обновлено:", r["id"], r["modified"])
finally:
    if skipped:
        print("НЕ ОБНОВЛЕНЫ, снять NEWYEAR20 вручную:", [(n, pid, slug) for n, pid, slug, _ in skipped])
    if not apply:
        for pf, b in backup.items():
            if b is None:
                os.path.exists(pf) and os.remove(pf)
            else:
                open(pf, "wb").write(b)
