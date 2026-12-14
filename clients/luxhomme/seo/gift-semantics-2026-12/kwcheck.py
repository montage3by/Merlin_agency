import re, sys, json, html
import pymorphy3
M = pymorphy3.MorphAnalyzer()
STOP = {'на','в','для','из','до','что','и','с','к','по','от','как','ли','можно','а','какой','какую','какая','какие','во'}
SYN = {'подарить':'подарок','подарочный':'подарок','дарить':'подарок'}
def lem(w):
    w = w.lower().replace('ё','е')
    if w.isdigit(): return w
    l = M.parse(w)[0].normal_form.replace('ё','е')
    return SYN.get(l, l)
def lems(text):
    text = re.sub(r'(\d)[\s  ](\d{3})', r'\1\2', text)
    return [lem(w) for w in re.findall(r'[а-яёa-z0-9]+', text.lower())]
def qset(q):
    return {lem(w) for w in re.findall(r'[а-яёa-z0-9]+', q.lower()) if w not in STOP}
def strip(s): return html.unescape(re.sub(r'<[^>]+>', ' ', s))
def zones(path):
    src = open(path, encoding='utf-8').read()
    desc = re.search(r'Отрывок \(description\)</b></td><td>(.*?)</td>', src, re.S).group(1)
    body = src.split('<h1>',1)[1]
    h1 = strip(body.split('</h1>',1)[0])
    body = body.split('</h1>',1)[1]
    p1 = strip(re.search(r'<p>(.*?)</p>', body, re.S).group(1))
    h2 = [strip(x) for x in re.findall(r'<h2>(.*?)</h2>', body, re.S)]
    h3 = [strip(x) for x in re.findall(r'<h3>(.*?)</h3>', body, re.S)]
    txt = strip(body)
    sents = [s for s in re.split(r'(?<=[.!?])\s+|\n+', txt) if s.strip()]
    return {'title': [h1], 'desc': [strip(desc)], 'p1': [p1], 'h2': h2, 'h3/faq': h3, 'text': sents}
def check(path, queries):
    Z = {k: [set(lems(u)) for u in v] for k, v in zones(path).items()}
    out = []
    for q, f in queries:
        need = qset(q)
        hit = [k for k, units in Z.items() if any(need <= u for u in units)]
        cnt = sum(1 for u in Z['text'] if need <= u)
        out.append((q, f, hit, cnt))
    return out
if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1], encoding='utf-8'))
    for n, item in cfg.items():
        print(f"\n## {n} {item['file']}")
        for q, f, hit, cnt in check(item['file'], item['q']):
            mark = ', '.join(hit) if hit else 'НЕТ'
            print(f"{f:>7} | {q} | {mark} | в тексте предложений: {cnt}")
