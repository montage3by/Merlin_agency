"""Мини-клиент API Директа: токен подставляет прокси окружения Merlin_agency."""
import json, urllib.request
API = "https://api.direct.yandex.com/json/"


def call(service, method, params, v="v501"):
    req = urllib.request.Request(API + v + "/" + service, data=json.dumps({"method": method, "params": params}).encode(),
                                 headers={"Authorization": "Bearer x", "Accept-Language": "ru", "Content-Type": "application/json"})
    r = json.load(urllib.request.urlopen(req, timeout=180))
    if "error" in r:
        raise SystemExit(f"{service}.{method}: {r['error']}")
    return r["result"]


def check(res, key):
    out = []
    for x in res[key]:
        if x.get("Errors"):
            raise SystemExit(f"{key}: {x['Errors']}")
        if x.get("Warnings"):
            print("  warning:", [w.get("Message") for w in x["Warnings"]])
        out.append(x.get("Id"))
    return out
