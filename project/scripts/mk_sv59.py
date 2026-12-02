import json,datetime as dt
TODAY=dt.date(2026,12,2)
c101=json.load(open('curve101.json'))
# Методика v1.7, п. 2.1: выручка — по своей кривой (curve.py пишет curve{W}_r.json)
r101=json.load(open('curve101_r.json'))
share=lambda c,W,ev,day:c[str(max((ev-day).days,0))] if (ev-day).days<=W else 0
PN=share(c101,101,dt.date(2026,12,26),TODAY)*6994;PR=share(r101,101,dt.date(2026,12,26),TODAY)*59934000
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
BS85=mkbs(85,4916,5002)
SM=dict(min_t=5824,min_r=49934000,prev="prev/",cur="cur/",data="data85.json",prev_data="data85_prev.json",perf=85,GT=6994,GR=59934000,
 exp_date="02.12.2026",last_dm_hm="02.12 08:59",days_left=24,inv=345,ret=128,plan_n=PN,plan_r=round(PR),
 period_sv="01.12 07:15 → 02.12 08:59",sv_bs_when="01.12 → 02.12, до 22:05 01.12",
 sv_bs_rows=BS85,
 sv_title="Сводка — Стас Михайлов, выгрузка 02.12.2026",out_pdf="out/Сводка — Стас Михайлов, выгрузка 02.12.2026.pdf",out_pages="svodka_pages_85.json",
 out_html="svodka_85.html",out_png="svodka_85.png",event_line="Стас Михайлов, 26.12.2026, Live Арена, Основной зал, id 85",artist="Стас Михайлов",
 inv_line="Новые пригласительные — 6 (партер, ряд 23, места 10–12 и 23–25, группа 11000; 01.12 в 18:08–18:14), всего 345; поправка планов −6 билетов / −66 000 ₽ (цель 6 994 / 59 934 000 ₽, минплан 5 824 / 49 934 000 ₽). Возвраты — Кассир.ру, заказ 16.10; всего 128. Активных броней — 1 (сектор 105, истекает 02.12 в 09:01).")
json.dump(SM,open("svcfg_85.json","w"),ensure_ascii=False,indent=1)
