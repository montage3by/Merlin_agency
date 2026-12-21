"""Все каналы по товарам 14–20.12: Директ (весь расход разложен по доходу заказов с меткой Директа) + медийка Ozon по артикулу."""
import json, os, sys
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import importlib.util
spec = importlib.util.spec_from_file_location("a", os.path.join(HERE, "alloc.py")); A = importlib.util.module_from_spec(spec)
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(A)
O, OZ = A.O, json.load(open(os.path.join(HERE, "ozon.json")))["by_sku"]
drev = defaultdict(lambda: [0, 0])
for c, d in O["by_campaign"].items():
    for k, (n, p) in d.items(): drev[k][0] += n; drev[k][1] += p
rows = [(k, v[0], v[1]) for k, v in drev.items()]
out, lost = A.alloc(A.BRAND + A.MANUAL + A.FEED + A.RET, rows)
assert lost < 0.01, lost
MAP = {"AEROGRIL55L": "AEROGRIL55L2", "SHVPAREKCHB": "SHVPAREKCHB2"}
ch = defaultdict(lambda: {"d_sp": 0.0, "d_n": 0, "d_p": 0, "o_sp": 0.0, "o_n": 0, "o_p": 0})
for k, n, p in rows: ch[k].update(d_sp=round(out[k], 2), d_n=n, d_p=p)
for k, a in OZ.items():
    t = ch[MAP.get(k, k)]; t["o_sp"] = round(t["o_sp"] + a[2], 2); t["o_n"] += a[3]; t["o_p"] += round(a[4])
res = sorted(ch.items(), key=lambda t: -(t[1]["d_sp"] + t[1]["o_sp"]))
for k, v in res:
    sp = v["d_sp"] + v["o_sp"]; p = v["d_p"] + v["o_p"]
    print(f"{k:16s} Д {v['d_sp']:>9,.2f} {v['d_n']:>2} {v['d_p']:>7,}  O {v['o_sp']:>9,.2f} {v['o_n']:>2} {v['o_p']:>7,}  итого {sp:>9,.2f} {v['d_n']+v['o_n']:>2} {p:>8,} ДРР {sp/p*100 if p else 0:.2f}%")
ts = sum(v["d_sp"] + v["o_sp"] for _, v in res); tp = sum(v["d_p"] + v["o_p"] for _, v in res); tn = sum(v["d_n"] + v["o_n"] for _, v in res)
print(f"ИТОГО {ts:,.2f} {tn} {tp:,} ДРР {ts/tp*100:.2f}%")
json.dump(dict(res), open(os.path.join(HERE, "allch.json"), "w"), ensure_ascii=False, indent=1)
