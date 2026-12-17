"""Прогноз сайта luxhomme.store на январь–июнь 2027: Директ (2 сценария) и SEO.
База: Директ 08–16.12.2026 (после перестройки кампаний), пересчет на 30 дней. Все допущения в A и SEASON.
Запуск: python3 -I model.py -> forecast.json и Luxhomme_prognoz_2027-01_06.xlsx (формулы)."""
import json, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

HERE = os.path.dirname(os.path.abspath(__file__))
M = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь"]
# Сезонность относительно базы 08–16.12 (пик подарков и −20% NEWYEAR20). ГИПОТЕЗА, проверить по Wordstat и заказам 2026.
SEASON = [0.55, 0.75, 0.85, 0.70, 0.60, 0.65]

# База Директа (факт 08–16.12, 9 дней -> 30 дней): заказы в месяц, средний чек, расход на 1 оплаченный заказ с НДС
BASE = {
    "Бренд (ЕПК + ручная)": dict(orders=70, aov=11550, cpo=839),     # 21 заказ, 242 545 ₽, 17 628,80 ₽
    "Товарная Dual Pro": dict(orders=13, aov=10941, cpo=1098),        # 4 заказа, 43 765 ₽, 4 392 ₽
    "Ретаргетинг": dict(orders=6, aov=15917, cpo=2135),              # консервативно: 6 в месяц, чек 01–16.12, 1 списание 2 135 ₽ за заказ
}
# Рычаги плана роста: заказы в месяц на полном ходу, чек, ДРР-потолок с НДС (через оплату за заказ), разгон по месяцам. ГИПОТЕЗЫ.
LEVERS = {
    "Товарная: кофемашины (CremaX, Caffio, CoffeeMaker)": dict(orders=20, aov=15000, drr=0.15, ramp=[0.5, 1, 1, 1, 1, 1]),
    "Небрендовый поиск по категориям, оплата за заказ": dict(orders=25, aov=13000, drr=0.18, ramp=[0, 0.5, 1, 1, 1, 1]),
    "Смарт-баннеры по фиду (РСЯ), оплата за заказ": dict(orders=12, aov=11000, drr=0.18, ramp=[0, 0.5, 1, 1, 1, 1]),
    "Праздники: 23 февраля и 8 марта": dict(orders=1, aov=12000, drr=0.15, ramp=[0, 15, 25, 0, 0, 0]),  # абсолютные заказы до сезонности
}
BRAND_UPLIFT = [0.10, 0.15, 0.20, 0.20, 0.20, 0.20]  # бренд на 100% показов + рост брендового спроса. ГИПОТЕЗА
CPO_SCALE = [1.0, 1.05, 1.10, 1.10, 1.10, 1.10]       # при росте объема заказ дорожает
# SEO: органика Метрики (видит не всех из-за cookie), база 4 600 визитов в месяц (темп 01–16.12: 2 459)
SEO = dict(base=4600, g_base=0.05, g_plan=0.12, cr=0.01, aov=11000)


def calc():
    out = {"months": M, "season": SEASON, "A": [], "B": [], "seo": []}
    for i in range(6):
        s = SEASON[i]
        a = {}
        for k, b in BASE.items():
            o = b["orders"] * s
            a[k] = dict(orders=o, rev=o * b["aov"], spend=o * b["cpo"])
        out["A"].append(a)
        bb = {}
        for k, b in BASE.items():
            up = BRAND_UPLIFT[i] if k.startswith("Бренд") else 0
            o = b["orders"] * s * (1 + up)
            bb[k] = dict(orders=o, rev=o * b["aov"], spend=o * b["cpo"] * CPO_SCALE[i])
        for k, l in LEVERS.items():
            o = l["orders"] * l["ramp"][i] * s
            bb[k] = dict(orders=o, rev=o * l["aov"], spend=o * l["aov"] * l["drr"])
        out["B"].append(bb)
        vb = SEO["base"] * (1 + SEO["g_base"]) ** (i + 1)
        vp = SEO["base"] * (1 + SEO["g_plan"]) ** (i + 1)
        out["seo"].append(dict(visits_base=vb, visits_plan=vp, orders_base=vb * SEO["cr"], orders_plan=vp * SEO["cr"],
                               rev_base=vb * SEO["cr"] * SEO["aov"], rev_plan=vp * SEO["cr"] * SEO["aov"]))
    return out


def tot(d):
    return dict(orders=sum(x["orders"] for x in d.values()), rev=sum(x["rev"] for x in d.values()), spend=sum(x["spend"] for x in d.values()))


def xlsx(path):
    wb = Workbook()
    hd = Font(bold=True); fill = PatternFill("solid", fgColor="DDD7C1"); inp = PatternFill("solid", fgColor="EFEEEB")
    ws = wb.active; ws.title = "Допущения"
    ws["A1"] = "Допущения прогноза (менять серые ячейки, лист «Прогноз» пересчитается)"; ws["A1"].font = hd
    ws.append([]); ws.append(["Сезонность к базе 08–16.12"] + M); r_season = ws.max_row
    ws.append(["коэффициент"] + SEASON); r_s = ws.max_row
    ws.append(["Рост брендового спроса (план)"] + BRAND_UPLIFT); r_up = ws.max_row
    ws.append(["Удорожание заказа при масштабе (план)"] + CPO_SCALE); r_cpo = ws.max_row
    ws.append([])
    ws.append(["База Директа", "Заказов в месяц", "Средний чек, ₽", "Расход на заказ с НДС, ₽"]); hb = ws.max_row
    base_rows = {}
    for k, b in BASE.items():
        ws.append([k, b["orders"], b["aov"], b["cpo"]]); base_rows[k] = ws.max_row
    ws.append([])
    ws.append(["Рычаги плана", "Заказов в месяц на полном ходу", "Средний чек, ₽", "ДРР-потолок с НДС"] + [f"Разгон, {m}" for m in M]); hl = ws.max_row
    lev_rows = {}
    for k, l in LEVERS.items():
        ws.append([k, l["orders"], l["aov"], l["drr"]] + l["ramp"]); lev_rows[k] = ws.max_row
    ws.append([])
    ws.append(["SEO", "Визиты в месяц, база", "Рост в месяц, сохранить", "Рост в месяц, план", "Конверсия в оплаченный заказ", "Средний чек, ₽"]); hs = ws.max_row
    ws.append(["Органика (Метрика)", SEO["base"], SEO["g_base"], SEO["g_plan"], SEO["cr"], SEO["aov"]]); r_seo = ws.max_row
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
        for c in row:
            if c.row in (r_season, hb, hl, hs): c.font = hd; c.fill = fill
            elif c.column > 1 and c.value is not None and c.row not in (1,): c.fill = inp
    ws.column_dimensions["A"].width = 52
    for col in range(2, 11): ws.column_dimensions[get_column_letter(col)].width = 16

    P = wb.create_sheet("Прогноз")
    P.append(["Сценарий / канал", "Показатель"] + M + ["Итого 6 мес."])
    for c in P[1]: c.font = hd; c.fill = fill
    D = "Допущения!"
    mc = lambda i: get_column_letter(2 + i)  # колонка месяца на листе допущений (B..G)
    row_of = {}

    def line(name, metric, formulas, total="sum"):
        P.append([name, metric] + formulas)
        r = P.max_row
        if total == "sum": P.cell(r, 9, f"=SUM(C{r}:H{r})")
        row_of[(name, metric)] = r
        return r

    def block(scen, name, orders_f, aov_ref, spend_f):
        ro = line(f"{scen}: {name}", "Заказы", orders_f)
        rr = line(f"{scen}: {name}", "Выручка, ₽", [f"=C{ro}*{aov_ref}".replace("C", get_column_letter(3 + i), 1) for i in range(6)])
        rs = line(f"{scen}: {name}", "Расход с НДС, ₽", [spend_f(i, ro) for i in range(6)])
        return ro, rr, rs

    groups = {"A": [], "B": []}
    for k, b in BASE.items():
        br = base_rows[k]
        o = [f"={D}B{br}*{D}{mc(i)}{r_s}" for i in range(6)]
        groups["A"].append(block("Сохранить", k, o, f"{D}$C${br}", lambda i, ro, br=br: f"={get_column_letter(3+i)}{ro}*{D}$D${br}"))
    for k, b in BASE.items():
        br = base_rows[k]
        up = (lambda i: f"*(1+{D}{mc(i)}{r_up})") if k.startswith("Бренд") else (lambda i: "")
        o = [f"={D}B{br}*{D}{mc(i)}{r_s}{up(i)}" for i in range(6)]
        groups["B"].append(block("План роста", k, o, f"{D}$C${br}", lambda i, ro, br=br: f"={get_column_letter(3+i)}{ro}*{D}$D${br}*{D}{mc(i)}{r_cpo}"))
    for k, l in LEVERS.items():
        lr = lev_rows[k]
        o = [f"={D}B{lr}*{D}{get_column_letter(5+i)}{lr}*{D}{mc(i)}{r_s}" for i in range(6)]
        groups["B"].append(block("План роста", k, o, f"{D}$C${lr}", lambda i, ro, lr=lr: f"={get_column_letter(3+i)}{ro+1}*{D}$D${lr}"))
    for g, scen in (("A", "Сохранить"), ("B", "План роста")):
        rows = groups[g]
        ro = line(f"{scen}: Директ итого", "Заказы", ["=" + "+".join(f"{get_column_letter(3+i)}{x[0]}" for x in rows) for i in range(6)])
        rr = line(f"{scen}: Директ итого", "Выручка, ₽", ["=" + "+".join(f"{get_column_letter(3+i)}{x[1]}" for x in rows) for i in range(6)])
        rs = line(f"{scen}: Директ итого", "Расход с НДС, ₽", ["=" + "+".join(f"{get_column_letter(3+i)}{x[2]}" for x in rows) for i in range(6)])
        rd = line(f"{scen}: Директ итого", "ДРР с НДС", [f"=IFERROR({get_column_letter(3+i)}{rs}/{get_column_letter(3+i)}{rr},0)" for i in range(6)], total=None)
        P.cell(rd, 9, f"=IFERROR(I{rs}/I{rr},0)")
        for col in range(3, 10): P.cell(rd, col).number_format = "0.0%"
        for r in (ro, rr, rs):
            for c in P[r]: c.font = hd
    for scen, gcol in (("Сохранить", "C"), ("План роста", "D")):
        rv = line(f"SEO, {scen.lower()}", "Визиты (Метрика)", [f"={D}$B${r_seo}*(1+{D}${gcol}${r_seo})^{i+1}" for i in range(6)])
        ro = line(f"SEO, {scen.lower()}", "Заказы (оценка)", [f"={get_column_letter(3+i)}{rv}*{D}$E${r_seo}" for i in range(6)])
        line(f"SEO, {scen.lower()}", "Выручка (оценка), ₽", [f"={get_column_letter(3+i)}{ro}*{D}$F${r_seo}" for i in range(6)])
    for row in P.iter_rows(min_row=2, max_row=P.max_row, min_col=3, max_col=9):
        for c in row:
            if c.number_format != "0.0%": c.number_format = "# ##0"
    P.column_dimensions["A"].width = 62; P.column_dimensions["B"].width = 22
    for col in range(3, 10): P.column_dimensions[get_column_letter(col)].width = 13
    P.freeze_panes = "C2"
    wb.save(path)


if __name__ == "__main__":
    out = calc()
    json.dump(out, open(os.path.join(HERE, "forecast.json"), "w"), ensure_ascii=False, indent=1)
    xlsx(os.path.join(HERE, "Luxhomme_prognoz_2027-01_06.xlsx"))
    f = lambda x: f"{x:,.0f}".replace(",", " ")
    for scen in ("A", "B"):
        print("==", scen)
        T = dict(orders=0, rev=0, spend=0)
        for i, m in enumerate(M):
            t = tot(out[scen][i]); [T.__setitem__(k, T[k] + t[k]) for k in T]
            print(m, f(t["orders"]), f(t["rev"]), f(t["spend"]), f"{t['spend']/t['rev']*100:.1f}%")
        print("ИТОГО", f(T["orders"]), f(T["rev"]), f(T["spend"]), f"{T['spend']/T['rev']*100:.1f}%")
    for i, m in enumerate(M):
        s = out["seo"][i]; print(m, "SEO", f(s["visits_base"]), f(s["visits_plan"]), f(s["orders_base"]), f(s["orders_plan"]), f(s["rev_base"]), f(s["rev_plan"]))
    for i, m in enumerate(M):
        print(m, {k: f(v["orders"]) for k, v in out["B"][i].items()})
