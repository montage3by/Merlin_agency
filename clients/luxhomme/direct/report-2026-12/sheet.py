import json
B = json.load(open("block.json"))
f = lambda x: "=" + (f"{x:.2f}".rstrip("0").rstrip(".") if isinstance(x, float) else str(x)).replace(".", ",")
rows, r = [], 225
def head(name, cid):
    global r
    n = len(B[cid]["rows"]); a, b = r + 1, r + n
    rows.append(["Декабрь", "Яндекс директ", "Сайт", name, f"=SUBTOTAL(9;E{a}:E{b})", f(B[cid]["imp"]), f"=SUBTOTAL(9;G{a}:G{b})", f"=(G{r}/F{r})*100%",
                 f"=E{r}/G{r}", f"=(E{r}/F{r})*1000", f"=P{r}/F{r}", f"=SUBTOTAL(9;L{a}:L{b})", f"=L{r}/G{r}", f"=E{r}/L{r}", f"=P{r}/L{r}",
                 f"=SUBTOTAL(9;P{a}:P{b})", f"=E{r}/P{r}", f"=SUBTOTAL(9;R{a}:R{b})"]); r += 1
    for x in B[cid]["rows"]:
        no = x["sku"] == "NONE"; L, P = x["carts"], x["orders"]
        rows.append(["Декабрь", "Яндекс директ", "Сайт", x["label"], f(x["cost"]), "-", f(x["clicks"]), "-", "-", "-", "-", f(L),
                     f"=L{r}/G{r}" if x["clicks"] else "-", f"=E{r}/L{r}" if L else "-", f"=P{r}/L{r}" if L and P else "-",
                     "-" if no else f(P), "-" if no else f"=E{r}/P{r}", "-" if no else f(int(x["rev"]))]); r += 1
head("Брендовая", "716703308"); head("Товарная (фид)", "716703431"); head("Ретаргетинг", "716705252")
R = B["716887296"]
rows.append(["Декабрь", "Яндекс директ", "Сайт", "РСЯ Новый год (на паузе с 07.12)", f(R["cost"]), f(R["imp"]), f(R["clicks"]), f"=(G{r}/F{r})*100%", f"=E{r}/G{r}",
             f"=(E{r}/F{r})*1000", "-", "=0", f"=L{r}/G{r}", "-", "-", "-", "-", "-"]); r += 1
head("Бренд: Caffio и CremaX (ручные ставки)", "717226651")
rows.append(["Декабрь", "Медийная реклама", "Ozon", "Общие компании (2 кабинета), 01–27.12", "=165989,27", "=741811", "=3491", f"=(G{r}/F{r})*100%", f"=E{r}/G{r}",
             f"=(E{r}/F{r})*1000", f"=P{r}/F{r}", "-", "-", "-", "-", "=19+111", f"=E{r}/$P${r}", "=227767+1360547"]); r += 1
print(r - 1, len(rows)); json.dump(rows, open("rows.json", "w"), ensure_ascii=False)
