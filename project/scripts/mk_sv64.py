import json,datetime as dt
TODAY=dt.date(2026,12,7)
c101=json.load(open('curve101.json'))
# Методика v1.7, п. 2.1: выручка — по своей кривой (curve.py пишет curve{W}_r.json)
r101=json.load(open('curve101_r.json'))
share=lambda c,W,ev,day:c[str(max((ev-day).days,0))] if (ev-day).days<=W else 0
PN=share(c101,101,dt.date(2026,12,26),TODAY)*6990;PR=share(r101,101,dt.date(2026,12,26),TODAY)*59826000
def pl(n,a,b,c):
    return f"{n} {a if n%10==1 and n%100!=11 else (b if 2<=n%10<=4 and not 12<=n%100<=14 else c)}"
fm=lambda v:f"{int(v):,}".replace(',',' ')
def mkbs(P,out_prev,out_now):
    d=json.load(open(f'data{P}.json'));rows=[]
    sx=lambda t:(('секторы ' if ',' in t else 'сектор ')+t) if all(x.strip().isdigit() for x in t.split(',')) else t
    for r in sorted(d['diff'],key=lambda r:(str(r['z']),(r['p0'] if r['p0']==r['p0'] else 0),(r['p1'] if r['p1']==r['p1'] else 0))):
        a,b,k=r['p0'],r['p1'],int(r['n']);secs=r['secs']
        if a!=a: rows.append([f"Выведено в продажу · {fm(b)} ₽",sx(secs),'+'+pl(k,'место','места','мест')])
        elif b!=b: rows.append([f"Снято с продажи · {fm(a)} ₽",sx(secs),pl(k,'место','места','мест')])
        else: rows.append([f"{fm(a)} → {fm(b)} ₽ · {('+' if b>a else '−')}{round(abs(b/a-1)*100)}%",sx(secs),pl(k,'место','места','мест')])
    rows.append(['Выведено мест','было '+fm(out_prev),fm(out_now)])
    return rows
BS85=[["Переоценки, вывода и снятия мест нет","тарифы и состав групп не менялись","—"]]+mkbs(85,5067,5067)
SM=dict(min_t=5820,min_r=49826000,prev="prev/",cur="cur/",data="data85.json",prev_data="data85_prev.json",perf=85,GT=6990,GR=59826000,
 exp_date="07.12.2026",last_dm_hm="07.12 08:42",days_left=19,inv=349,ret=154,plan_n=PN,plan_r=round(PR),
 period_sv="06.12 02:53 → 07.12 08:42",sv_bs_when="06.12 → 07.12: изменений нет",
 sv_bs_rows=BS85,
 sv_title="Сводка — Стас Михайлов, выгрузка 07.12.2026",out_pdf="out/Сводка — Стас Михайлов, выгрузка 07.12.2026.pdf",out_pages="svodka_pages_85.json",
 out_html="svodka_85.html",out_png="svodka_85.png",event_line="Стас Михайлов, 26.12.2026, Live Арена, Основной зал, id 85",artist="Стас Михайлов",
 inv_line="Новых пригласительных нет, всего 349; планы без изменений (цель 6 990 / 59 826 000 ₽, минплан 5 820 / 49 826 000 ₽). Возвраты за период — 2 билета на 7 000 ₽ (ЯАфиша: Балкон 402, ряд 2, места 12–13 — заказ 05.12; оформлен 06.12 в 09:38; оба места в тот же день проданы снова), всего 154. Броней на момент выгрузки — 4 места.")
json.dump(SM,open("svcfg_85.json","w"),ensure_ascii=False,indent=1)
