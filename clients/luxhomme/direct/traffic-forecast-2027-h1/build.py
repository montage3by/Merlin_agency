"""Прогноз трафика Директа на сайт, январь–июнь 2027. Клики = расход с НДС / цена клика. Цены клика — факт 08–27.12 (после перехода на оплату за заказ)."""
import openpyxl
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter
M = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь"]
# строка: (цена клика с НДС, источник цены, расход по месяцам с НДС)
L = [("Бренд", "34 ₽ янв, далее 36–38 ₽", [34500, 60000, 62000, 52000, 45000, 48000], [34, 38, 36, 36, 36, 36]),
     ("Бренд Caffio (ручные ставки)", "54 ₽, факт декабря", [4500, 0, 0, 0, 0, 0], [54]*6),
     ("Товарная, новинки, праздничные группы", "59 ₽ на клик при оплате за заказ, факт 08–27.12", [9760, 75000, 95000, 45000, 38000, 42000], [59]*6),
     ("Ретаргетинг", "37 ₽ на клик при оплате за заказ, факт 08–27.12", [4392, 15000, 20000, 17000, 15000, 16000], [37]*6),
     ("Небрендовый поиск по категориям (новая)", "55 ₽, гипотеза: нет истории", [0, 0, 45000, 35000, 30000, 32000], [55]*6),
     ("Смарт-баннеры и РСЯ по фиду (новая)", "20 ₽, тест РСЯ декабря на 94 кликах", [0, 5000, 15000, 15000, 13000, 14000], [20]*6)]
VIS = 0.38  # визитов в Метрике на клик, 08–27.12: 727 / 1 926 (счётчик после согласия на cookie)
wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Клики"
H = PatternFill("solid", fgColor="DDD7C1"); B = Font(bold=True)
ws.append(["Прогноз кликов Директа на сайт, январь–июнь 2027. Клики = расход / цена клика. Серые ячейки можно менять."]); ws["A1"].font = Font(bold=True, size=12)
ws.append(["Строка", "Цена клика: откуда"] + [f"{m}: расход с НДС" for m in M] + [f"{m}: цена клика" for m in M] + [f"{m}: клики" for m in M] + ["Клики за 6 мес."])
for c in ws[2]: c.font = B; c.fill = H
G = PatternFill("solid", fgColor="EEEEEE")
for name, src, sp, cpc in L:
    r = ws.max_row + 1
    clk = [f"=IF({get_column_letter(9+i)}{r}>0,ROUND({get_column_letter(3+i)}{r}/{get_column_letter(9+i)}{r},0),0)" for i in range(6)]
    ws.append([name, src] + sp + cpc + clk + [f"=SUM(O{r}:T{r})"])
    for i in range(3, 15): ws.cell(r, i).fill = G
s, e = 3, ws.max_row; r = e + 1
ws.append(["Итого клики", ""] + [f"=SUM({get_column_letter(c)}{s}:{get_column_letter(c)}{e})" for c in range(3, 9)] + [""]*6 + [f"=SUM({get_column_letter(c)}{s}:{get_column_letter(c)}{e})" for c in range(15, 22)])
ws.append(["Визиты в Метрике (≈38% кликов)", ""] + [""]*12 + [f"=ROUND({get_column_letter(c)}{r}*0.38,0)" for c in range(15, 22)])
for row in (r, r+1):
    for c in ws[row]: c.font = B
ws.column_dimensions["A"].width = 40; ws.column_dimensions["B"].width = 44
for c in range(3, 22): ws.column_dimensions[get_column_letter(c)].width = 12
wb.save("Luxhomme_Direct_trafik_2027-01_06.xlsx")
# итоги для md
tot = [0]*6; per = []
for name, src, sp, cpc in L:
    k = [round(sp[i]/cpc[i]) if sp[i] else 0 for i in range(6)]; per.append((name, k)); tot = [a+b for a, b in zip(tot, k)]
spend = [sum(l[2][i] for l in L) for i in range(6)]
print(spend, tot, sum(tot), [round(t*VIS) for t in tot], round(sum(tot)*VIS))
for n, k in per: print(n, k, sum(k))
