"""SEO-проверка живого сайта luxhomme.store (только чтение): контрольные тесты задач ТЗ 25.11 и обход страниц.
usage: python3 -I check.py  ->  check_tests.json, crawl.json"""
import json, re, subprocess, html as H, concurrent.futures as cf, urllib.request

BASE = "https://luxhomme.store"
UA_Y = "Mozilla/5.0 (compatible; YandexBot/3.0; +http://yandex.com/bots)"
UA_M = "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148 Safari/604.1"


def fetch(u, ua=UA_Y, follow=False, head=False):
    cmd = ["curl", "-sS", "-m", "40", "-A", ua, "-D", "-", "-w", "\n__META__%{http_code} %{time_starttransfer} %{size_download} %{redirect_url}"]
    if follow: cmd.append("-L")
    if head: cmd += ["-o", "/dev/null"]
    r = subprocess.run(cmd + [u], capture_output=True)
    s = r.stdout.decode("utf-8", "ignore")
    body, _, meta = s.rpartition("\n__META__")
    parts = meta.split(" ", 3) + ["", "", "", ""]
    hdr_end = body.find("\r\n\r\n")
    headers, html = (body[:hdr_end], body[hdr_end + 4:]) if hdr_end >= 0 else ("", body)
    return dict(code=int(parts[0] or 0), ttfb=float(parts[1] or 0), size=int(parts[2] or 0), redirect=parts[3].strip(), headers=headers, html=html)


one = lambda rx, s: (H.unescape(m.group(1)).strip() if (m := re.search(rx, s, re.S | re.I)) else "")


def meta(s, name):
    for rx in (rf'<meta[^>]+(?:name|property)="{name}"[^>]+content="([^"]*)"', rf'<meta[^>]+content="([^"]*)"[^>]+(?:name|property)="{name}"'):
        if v := one(rx, s): return v
    return ""


def page(u):
    r = fetch(u)
    s = r["html"]
    h1 = [re.sub(r"<[^>]+>", " ", x).strip() for x in re.findall(r"<h1[^>]*>(.*?)</h1>", s, re.S | re.I)]
    ld = []
    for blk in re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', s, re.S | re.I):
        try:
            j = json.loads(blk)
        except Exception:
            continue
        stack = j if isinstance(j, list) else [j]
        while stack:
            x = stack.pop()
            if isinstance(x, dict):
                if "@type" in x: ld.append(x)
                stack += [v for v in x.values() if isinstance(v, (dict, list))]
            elif isinstance(x, list):
                stack += x
    types = sorted({t for x in ld for t in ([x["@type"]] if isinstance(x["@type"], str) else x["@type"])})
    prod = next((x for x in ld if x.get("@type") == "Product"), {})
    art = next((x for x in ld if x.get("@type") in ("Article", "BlogPosting")), {})
    org = next((x for x in ld if x.get("@type") == "Organization"), {})
    text = re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S | re.I))))
    og = meta(s, "og:image")
    return dict(url=u, code=r["code"], ttfb=round(r["ttfb"], 2), redirect=r["redirect"], title=one(r"<title[^>]*>(.*?)</title>", s),
                description=meta(s, "description"), h1=h1, canonical=one(r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"', s),
                robots=meta(s, "robots"), og_image=og, og_type=meta(s, "og:type"), og_url=meta(s, "og:url"), ld_types=types,
                product_brand=bool(prod.get("brand")), product_rating=bool(prod.get("aggregateRating")), product_review=bool(prod.get("review")),
                article_author=bool(art.get("author")), org_sameas=len(org.get("sameAs") or []), words=len(text.split()),
                faq_text="Часто задаваемые вопросы" in text or "Вопросы и ответы" in text)


tests = {}
# 1. 404 и мусорные адреса
for u in ["/nesushchestvuyushchaya-stranica-xyz", "/blog/xyz-net-takoj", "/products/test-123", "/catalog/xyz-123",
          "/products/white-wooden-chair", "/my-account-2", "/vi", "/product/coffee", "/id", "/products/podarochnyj-sertifikat-1",
          "/catalog/vibroplatformy", "/catalog/roboty-mojshhiki-okon", "/llms.txt", "/comments/feed/", "/blog/aerogril-ili-duhovka",
          "/catalog?series=kitchen", "/?utm_source=test", "/about", "/delivery", "/service", "/contacts", "/guarantee", "/garantiya", "/oplata"]:
    r = fetch(BASE + u)
    tests[u] = dict(code=r["code"], redirect=r["redirect"], title=one(r"<title[^>]*>(.*?)</title>", r["html"])[:90],
                    canonical=one(r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"', r["html"]), robots=meta(r["html"], "robots"),
                    ctype=one(r"content-type:\s*([^\r\n]+)", r["headers"]), xrobots=one(r"x-robots-tag:\s*([^\r\n]+)", r["headers"]))
# 2. зеркала
for u in ["http://luxhomme.store/", "https://www.luxhomme.store/", "http://www.luxhomme.store/", "https://luxhomme.ru/", "https://luxhomme.store/catalog/"]:
    r = fetch(u)
    tests["mirror " + u] = dict(code=r["code"], redirect=r["redirect"])
# 3. robots, sitemap
rob = fetch(BASE + "/robots.txt")["html"]
sm = fetch(BASE + "/sitemap.xml")["html"]
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
tests["robots.txt"] = rob
tests["sitemap"] = dict(count=len(locs), blog=sum("/blog/" in x for x in locs), lastmod=len(re.findall(r"<lastmod>", sm)), sub=[x for x in locs if x.endswith(".xml")])
# 4. мобильная главная: H1 и шрифт видны только в браузере, здесь отдаём HTML
mob = fetch(BASE + "/", ua=UA_M)
tests["mobile_home_h1"] = [re.sub(r"<[^>]+>", " ", x).strip() for x in re.findall(r"<h1[^>]*>(.*?)</h1>", mob["html"], re.S | re.I)]
json.dump(tests, open("check_tests.json", "w"), ensure_ascii=False, indent=1)

# 5. обход: sitemap + все статьи блога из WP API + категории
posts = json.load(urllib.request.urlopen(urllib.request.Request(BASE + "/wp-json/wp/v2/posts?per_page=100&_fields=slug", headers={"User-Agent": "Mozilla/5.0"}), timeout=60))
urls = sorted(set([x for x in locs if not x.endswith(".xml")] + [f"{BASE}/blog/{p['slug']}" for p in posts] +
                  [BASE + "/catalog/" + c for c in ("kofemashiny", "aerogrili", "parovye-shvabry", "moyushchie-pylesosy", "pylesosy")]))
with cf.ThreadPoolExecutor(6) as ex:
    crawl = list(ex.map(page, urls))
# превью (og:image) выборочно
ogs = sorted({c["og_image"] for c in crawl if c["og_image"]})[:40]
og_codes = {}
with cf.ThreadPoolExecutor(6) as ex:
    for u, r in zip(ogs, ex.map(lambda u: fetch(u, head=True), ogs)):
        og_codes[u] = r["code"]
json.dump(dict(crawl=crawl, og_codes=og_codes, posts=len(posts)), open("crawl.json", "w"), ensure_ascii=False, indent=1)
print("тесты", len(tests), "| страниц", len(crawl), "| статей в WP", len(posts), "| в sitemap", len(locs))
