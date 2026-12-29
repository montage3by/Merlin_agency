"""Медиаплан и прогноз трафика Директа, январь–июнь 2027, сценарий с ростом бюджета каждый месяц. Все итоги формулами."""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.utils import get_column_letter as CL
M = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь"]
OL, SAND, LIGHT, GREY, WHITE = "6B743F", "DDD7C1", "F4F2EA", "EDEDED", "FFFFFF"
fill = lambda c: PatternFill("solid", fgColor=c)
thin = Side(style="thin", color="D8D3C4"); BOT = Border(bottom=thin)
# строка: имя, модель, расход по месяцам (₽ с НДС), ставка (цена клика или CPA с НДС), CR клик→заказ, средний чек
L = [("Бренд (поиск по названию)", "клик", [39000, 60000, 62000, 52000, 46000, 50000], [35, 38, 36, 36, 36, 36], 0.033, 12208),
     ("Товарная: фид, новинки, праздники", "CPA", [9760, 75000, 60000, 65000, 75000, 85000], [2440, 2440, 2440, 2440, 2440, 2440], 0.025, 13000),
     ("Ретаргетинг", "CPA", [4392, 15000, 18000, 20000, 22000, 25000], [2200]*6, 0.0135, 15917),
     ("Небрендовый поиск по категориям", "CPA", [0, 0, 35000, 53000, 67000, 75000], [2200]*6, 0.015, 12000),
     ("Смарт-баннеры и РСЯ по фиду", "CPA", [0, 5000, 15000, 30000, 40000, 45000], [2200]*6, 0.010, 12000)]
wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Медиаплан"
ws.sheet_view.showGridLines = False
ws["A1"] = "Luxhommè · Яндекс Директ на сайт · медиаплан и прогноз трафика, январь–июнь 2027"; ws["A1"].font = Font(bold=True, size=14, color=OL)
ws["A2"] = "Сценарий с ростом бюджета каждый месяц. Деньги с НДС. Серые ячейки — вводные, остальное считается формулами. Подготовлено 29.12.2026."
ws["A2"].font = Font(italic=True, size=9, color="77766C")
def header(r):
    for i, t in enumerate(["Показатель"] + M + ["Итого"], 1):
        c = ws.cell(r, i, t); c.font = Font(bold=True, color=WHITE); c.fill = fill(OL); c.alignment = Alignment(horizontal="center" if i > 1 else "left")
r = 4; header(r); r += 1
refs = {"sp": [], "clk": [], "ord": [], "rev": []}
for name, model, sp, rate, cr, chk in L:
    ws.cell(r, 1, name).font = Font(bold=True, color=OL); ws.cell(r, 1).fill = fill(LIGHT)
    for c in range(2, 9): ws.cell(r, c).fill = fill(LIGHT)
    r += 1; rs = r
    rows = [("Бюджет, ₽", sp, "#,##0", True), ("Цена клика, ₽" if model == "клик" else "Цена заказа (CPA), ₽", rate, "#,##0", True),
            ("Конверсия клик → заказ", [cr]*6, "0.00%", True), ("Средний чек, ₽", [chk]*6, "#,##0", True)]
    for lab, vals, fmt, inp in rows:
        ws.cell(r, 1, "   " + lab)
        for i, v in enumerate(vals):
            c = ws.cell(r, 2+i, v); c.number_format = fmt; c.fill = fill(GREY)
        r += 1
    b, p, k, a = rs, rs+1, rs+2, rs+3
    for lab, f, fmt in [("Клики", "clk", "#,##0"), ("Заказы (оценка)", "ord", "0.0"), ("Выручка, ₽", "rev", "#,##0"), ("ДРР с НДС", "drr", "0.0%")]:
        ws.cell(r, 1, "   " + lab).font = Font(bold=lab == "Клики")
        for i in range(6):
            x = CL(2+i)
            if f == "clk": e = f"=IF({x}{p}>0,ROUND({x}{b}/{x}{p},0),0)" if model == "клик" else f"=IF({x}{p}>0,ROUND({x}{b}/{x}{p}/{x}{k},0),0)"
            elif f == "ord": e = f"={x}{r-1}*{x}{k}"
            elif f == "rev": e = f"=ROUND({x}{r-1}*{x}{a},0)"
            else: e = f'=IF({x}{r-1}>0,{x}{b}/{x}{r-1},"—")'
            c = ws.cell(r, 2+i, e); c.number_format = fmt
        if f != "drr": refs[f].append(r)
        r += 1
    refs["sp"].append(b)
    for rr in range(rs, r):
        if ws.cell(rr, 2).number_format != "0.0%" or rr in (r-1,):
            pass
    for rr in (b, r-4, r-3, r-2):
        ws.cell(rr, 8, f"=SUM(B{rr}:G{rr})").number_format = ws.cell(rr, 2).number_format
    ws.cell(r-1, 8, f'=IF(H{r-2}>0,H{b}/H{r-2},"—")').number_format = "0.0%"
    r += 1
# итог
header(r); ws.cell(r, 1, "Итого по Директу"); r += 1
T = {}
for lab, key, fmt in [("Бюджет, ₽", "sp", "#,##0"), ("Рост бюджета к прошлому месяцу", "g", "0%"), ("Клики", "clk", "#,##0"), ("Визиты в Метрике (≈38% кликов)", "vis", "#,##0"),
                      ("Средняя цена клика, ₽", "cpc", "#,##0"), ("Заказы (оценка)", "ord", "0"), ("Выручка (оценка), ₽", "rev", "#,##0"), ("ДРР с НДС", "drr", "0.0%")]:
    ws.cell(r, 1, lab).font = Font(bold=True)
    for i in range(7):
        x = CL(2+i)
        if key in refs: e = "=" + "+".join(f"{x}{q}" for q in refs[key])
        elif key == "g": e = "" if i in (0, 6) else f"={x}{T['sp']}/{CL(1+i)}{T['sp']}-1"
        elif key == "vis": e = f"=ROUND({x}{T['clk']}*0.38,0)"
        elif key == "cpc": e = f"={x}{T['sp']}/{x}{T['clk']}"
        else: e = f"={x}{T['sp']}/{x}{T['rev']}"
        c = ws.cell(r, 2+i, e); c.number_format = fmt; c.font = Font(bold=True); c.border = BOT
        if i == 6: c.fill = fill(SAND)
    T[key] = r; r += 1
ws.column_dimensions["A"].width = 40
for i in range(2, 9): ws.column_dimensions[CL(i)].width = 14
ws.freeze_panes = "B5"
# графики
ch = BarChart(); ch.title = "Бюджет по месяцам, ₽ с НДС"; ch.style = 10; ch.height = 7.5; ch.width = 16
ch.add_data(Reference(ws, min_col=2, max_col=7, min_row=T["sp"]), from_rows=True, titles_from_data=False); ch.set_categories(Reference(ws, min_col=2, max_col=7, min_row=4))
ch.legend = None; ch.series[0].graphicalProperties.solidFill = OL
ws.add_chart(ch, f"J4")
lc = BarChart(); lc.title = "Клики и визиты по месяцам"; lc.style = 10; lc.height = 7.5; lc.width = 16
lc.add_data(Reference(ws, min_col=1, max_col=7, min_row=T["clk"]), from_rows=True, titles_from_data=True)
lc.add_data(Reference(ws, min_col=1, max_col=7, min_row=T["vis"]), from_rows=True, titles_from_data=True)
lc.set_categories(Reference(ws, min_col=2, max_col=7, min_row=4)); lc.series[0].graphicalProperties.solidFill = OL; lc.series[1].graphicalProperties.solidFill = "B59A5B"
ws.add_chart(lc, f"J21")
# допущения
d = wb.create_sheet("Допущения"); d.sheet_view.showGridLines = False; d.column_dimensions["A"].width = 120
for t in ["Откуда цифры",
 "• Цена клика бренда 34–38 ₽ и конверсия 3,3%: факт 08–27.12 (1 313 кликов, 43 заказа). В феврале цена выше: бюджет бренда у потолка спроса.",
 "• Бренд ограничен спросом: около 1 930 кликов в месяц в декабре, сезонность к декабрю: янв 0,55, фев 0,75, мар 0,85, апр 0,70, май 0,60, июн 0,65, плюс 10% за счёт новинок. Рост бюджета идёт в другие строки.",
 "• Товарная, ретаргетинг, небрендовый поиск и смарт-баннеры на оплате за оплаченный заказ: заказы = бюджет / CPA, клики = заказы / конверсия.",
 "• Товарная: CPA 2 440 ₽ с НДС (2 000 ₽ без НДС), конверсия 2,5% по факту 08–27.12, чек 13 000 ₽ с учётом кофемашин и новинок в фиде.",
 "• Ретаргетинг: конверсия 1,35% и чек 15 917 ₽ по факту декабря, CPA 2 200 ₽ с НДС.",
 "• Небрендовый поиск и смарт-баннеры: своей истории нет, CPA, конверсия и чек — гипотезы. Пересчитать после 2 недель теста.",
 "• Визиты в Метрике около 38% кликов: 727 визитов на 1 926 кликов 08–27.12 (счётчик после согласия на cookie).",
 "• Январь и февраль — утверждённый план (direct/plan-2027-01-02). Март–июнь: бюджет растёт каждый месяц, ДРР держим до 20% с НДС.",
 "• На оплате за заказ система тратит бюджет, только если есть спрос: при слабом спросе расход и клики будут ниже плана, ДРР при этом не вырастет."]:
    d.append([t])
d["A1"].font = Font(bold=True, size=13, color=OL)
wb.save("Luxhomme_Direct_mediaplan_trafik_2027-01_06.xlsx")
