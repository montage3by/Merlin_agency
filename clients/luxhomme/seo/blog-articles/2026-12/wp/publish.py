"""Публикует черновик статьи (только по команде пользователя). Перед публикацией проверяет, что статус draft, адрес свободен
и обложка стоит. После публикации пишет состояние в draft_0X.json. usage: python3 -I publish.py <1-5>"""
import json
import os
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://luxhomme.store/wp-json/wp/v2/posts"
n = int(sys.argv[1])
sf = os.path.join(HERE, f"draft_{n:02d}.json")
st = json.load(open(sf))
pid, slug = st["id"], st["slug"]
cur = json.load(urllib.request.urlopen(f"{API}/{pid}?context=edit&_fields=status,slug,featured_media", timeout=60))
assert cur["status"] == "draft" and cur["slug"] == slug and cur["featured_media"], cur
busy = json.load(urllib.request.urlopen(f"{API}?slug={urllib.parse.quote(slug)}&status=publish&_fields=id", timeout=60))
assert not busy, f"адрес занят: {busy}"
req = urllib.request.Request(f"{API}/{pid}", method="POST", headers={"Content-Type": "application/json"},
                             data=json.dumps({"status": "publish"}).encode())
r = json.load(urllib.request.urlopen(req, timeout=120))
assert r["status"] == "publish" and r["slug"] == slug, (r["status"], r["slug"])
json.dump({"id": r["id"], "slug": r["slug"], "status": r["status"], "date": r["date"]}, open(sf, "w"))
print(n, r["id"], r["status"], r["date"], f"https://luxhomme.store/blog/{slug}")
