import html, pathlib
src = pathlib.Path("/root/.claude/uploads/406b24ea-72cb-55f5-9c24-1fa2c327f848/d4f0e6d9-PRICE_LIST_PLU_12.9.txt")
items = {}
for line in src.read_text(encoding="utf-16").splitlines():
    f = line.split("\t")
    if len(f) > 3 and f[0].strip():
        items[f[0].strip()] = (f[1].strip(), float(f[2]))

HE = {
"1001":"אוסובוקו (שריר עם עצם)","1002":"קוביות בקר לתבשיל","1003":"חזה בקר – חתך ראשון","1004":"חזה בקר – חתך שני",
"1005":"סטייק צוואר – יומיומי","1006":"פילה מיניון","1007":"בשר טחון","1008":"לונדון ברויל","1009":"צלי מינוט",
"1010":"כתף מרכזי (מוק טנדר)","1011":"סטייק סינטה (ניו יורק)","1012":"פיקניה","1013":"צלי אנטריקוט מרעה – יומיומי",
"1014":"סטייק אנטריקוט מרעה – יומיומי","1015":"שפונדרה עם עצם (פלנקן)","1016":"צלי סילבר טיפ","1018":"צלי צלע עליון",
"1019":"צלעות דינו (3 עצמות)","1020":"צלי כתף בקר","1021":"פקון / פלייט בקר","1022":"אסאדו ללא עצם – רזרב",
"1023":"סטייק צוואר – רזרב","1024":"אסאדו ללא עצם – יומיומי","1025":"פרנץ' רוסט","1026":"האנגר סטייק",
"1027":"סטייק אויסטר","1028":"סטייק אנטריקוט – רזרב","1029":"צלי אנטריקוט – רזרב","1030":"סקירט סטייק",
"1031":"טומהוק אמריקאי","1032":"חזה בקר שלם (בריסקט)","1094":"צלי צוואר","1095":"צלע אסאדו בודדת",
"1096":"פלנקן 2 עצמות","1100":"רצועות בקר (פפר סטייק)","1105":"תערובת מיוחדת לחמין","1106":"בשר טחון לגריל",
"1033":"טלה טחון","1034":"צוואר טלה","1035":"קרה טלה","1036":"צלעות טלה","1037":"אסאדו טלה (חזה)","1038":"שוק טלה",
"1039":"יד טלה שלמה (כתף ושוק)","1040":"קוביות טלה לתבשיל","1041":"רבע קדמי טלה","1097":"אסאדו טלה ללא עצם","1102":"צלי כתף טלה",
"1042":"חזה עוף","1043":"שוקיים","1044":"ירכיים עם עצם","1045":"כנפיים","1046":"פרגיות","1047":"רבעי עוף",
"1048":"עצמות עוף למרק","1049":"עוף שלם","1050":"ברווז שלם","1051":"לבבות עוף","1052":"כבד עוף (לצלייה)",
"1098":"עוף שלם חתוך ל-8","1099":"חזה עוף דק","1101":"שניצל",
"1053":"לחי בקר","1054":"שיפודי לב בקר","1055":"כבד בקר","1056":"עצמות מח","1057":"זנב שור","1058":"שקדי בקר",
"1059":"לשון בקר","1060":"ראש טלה","1061":"כבד טלה","1062":"טחול בקר","1063":"שקדי עגל",
"1064":"רוסטביף הבית","1065":"פסטרמה הודו כהה","1066":"חזה הודו צלוי בתנור","1067":"חזה הודו מעושן","1068":"פסטרמה עוף",
"1069":"פסטרמה בקר – חזה ראשון","1070":"פסטרמה בקר – פרנץ' רוסט","1071":"קורנביף – חזה ראשון","1073":"פסטרמה כתף בקר",
"1074":"ערייס פופס","1075":"ערייס פופס חריף","1076":"המבורגר בקר הבית","1077":"קבב-בורגר","1078":"קבב בקר",
"1079":"קבב מתפוצץ (עם טחינה)","1080":"מרגז בקר","1081":"קבב טלה","1082":"מרגז טלה","1083":"מרגז כבד",
"1084":"שיפודי פרגיות במרינדה","1085":"שיפודי אנטריקוט",
"1086":"זיתי טסוס מרוקאים","1087":"זיתים סוריים","1088":"זיתי סנטה","1089":"זיתים מעורבים","1103":"זיתים חריפים של הבית","1104":"זיתי קלמטה",
"1090":"פשטידת בשר צמחונית","1091":"אגרול צמחוני","1092":"קובה טבעונית","1093":"קובה צמחונית",
}
CATS = [
 ("BEEF","בקר",[str(c) for c in list(range(1001,1033))+[1094,1095,1096,1100,1105,1106]]),
 ("LAMB","טלה",[str(c) for c in list(range(1033,1042))+[1097,1102]]),
 ("CHICKEN & POULTRY","עוף ועופות",[str(c) for c in list(range(1042,1053))+[1098,1099,1101]]),
 ("OFFAL","איברים פנימיים",[str(c) for c in range(1053,1064)]),
 ("DELI","מעדנייה",[str(c) for c in range(1064,1074)]),
 ("GRILL & READY TO COOK","מוכן לגריל ולבישול",[str(c) for c in range(1074,1086)]),
 ("OLIVES","זיתים",[str(c) for c in list(range(1086,1090))+[1103,1104]]),
 ("VEGETARIAN","צמחוני",[str(c) for c in range(1090,1094)]),
]
used = set()
rows = []
for en, he, codes in CATS:
    codes = sorted(c for c in codes if c in items)
    rows.append(("h", en, he))
    for c in codes:
        used.add(c); rows.append(("i", c, items[c][0], HE[c], items[c][1]))
missing = set(items) - used
assert not missing, missing
assert len(used) == len(items)
rows.append(("h", "NEW PRODUCTS", "מוצרים חדשים"))
rows += [("b",)] * 10

def w(r):
    return 1.45 if r[0]=="i" and (len(r[2].strip())>27 or len(r[3])>22) else 1.0
tot = sum(map(w, rows)); acc = 0; half = 0
while acc + w(rows[half]) <= tot/2: acc += w(rows[half]); half += 1
if rows[half-1][0] == "h": half -= 1
cols = [rows[:half], rows[half:]]
# continue header at top of second column
if cols[1][0][0] != "h":
    for r in reversed(cols[0]):
        if r[0] == "h":
            cols[1].insert(0, ("h", r[1] + " (cont.)", r[2] + " (המשך)")); break

e = html.escape
def sz(t,a,b): return 's2' if len(t)>b else ('s1' if len(t)>a else '')
def table(rs):
    out = ['<table><colgroup><col class="c-plu"><col class="c-en"><col class="c-he"><col class="c-pr"></colgroup>',
           '<thead><tr><th>PLU</th><th>Product</th><th class="he">שם המוצר</th><th class="pr">Price</th></tr></thead><tbody>']
    for r in rs:
        if r[0] == "h":
            out.append(f'<tr class="cat"><td colspan="2">{e(r[1])}</td><td colspan="2" class="he">{e(r[2])}</td></tr>')
        elif r[0] == "i":
            out.append(f'<tr><td class="plu">{r[1]}</td><td class="en {sz(r[2].strip(),27,32)}">{e(r[2].strip())}</td><td class="he {sz(r[3],22,26)}">{e(r[3])}</td><td class="pr">${r[4]:.2f}</td></tr>')
        else:
            out.append('<tr class="blank"><td class="plu"></td><td></td><td></td><td class="pr">$</td></tr>')
    out.append("</tbody></table>")
    return "".join(out)

doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Price List PLU 12.9</title>
<style>
@page {{ size: 11in 17in; margin: 0.35in; }}
* {{ box-sizing: border-box; }}
body {{ margin:0; font-family: "Liberation Sans","DejaVu Sans",Arial,sans-serif; color:#111; }}
header {{ display:flex; justify-content:space-between; align-items:flex-end; border-bottom:3px solid #111; padding-bottom:6px; margin-bottom:10px; }}
header h1 {{ margin:0; font-size:26pt; letter-spacing:1px; }}
header .he {{ font-size:24pt; font-weight:bold; direction:rtl; }}
header .sub {{ font-size:10pt; color:#444; }}
.cols {{ display:flex; gap:0.22in; }}
.cols > div {{ flex:1; }}
table {{ width:100%; border-collapse:collapse; table-layout:fixed; font-size:10.5pt; }}
col.c-plu {{ width:0.52in; }} col.c-pr {{ width:0.68in; }} col.c-he {{ width:1.82in; }}
td.s1, td.s2 {{ font-size:9.5pt; white-space:normal; padding-top:2px; padding-bottom:2px; }}
th {{ background:#111; color:#fff; font-size:9.5pt; padding:4px 5px; text-align:left; }}
td {{ padding:0 5px; height:0.232in; border-bottom:1px solid #bbb; white-space:nowrap; line-height:1.1; }}
td.plu {{ font-weight:bold; font-size:11.5pt; font-variant-numeric:tabular-nums; }}
.he {{ direction:rtl; text-align:right; }}
th.he {{ text-align:right; }}
.pr {{ text-align:right; font-weight:bold; font-variant-numeric:tabular-nums; }}
tbody tr:nth-child(even):not(.cat) td {{ background:#f2f2f2; }}
tr.cat td {{ background:#d9d9d9 !important; font-weight:bold; font-size:10pt; letter-spacing:.5px; border-bottom:1.5px solid #111; border-top:1.5px solid #111; }}
tr.blank td {{ background:#fff !important; border-bottom:1px solid #666; }}
tr.blank td.plu, tr.blank td + td {{ border-right:1px dotted #999; }}
tr.blank td.pr {{ color:#999; font-weight:normal; text-align:left; }}
</style></head><body>
<header><div><h1>PRICE LIST · PLU</h1><div class="sub">{len(items)} products · List 12.9</div></div><div class="he">מחירון וקודי PLU</div></header>
<div class="cols"><div>{table(cols[0])}</div><div>{table(cols[1])}</div></div>
</body></html>"""
out = pathlib.Path(__file__).with_name("price-list.html")
out.write_text(doc)
print(len(items), len(rows), half)
