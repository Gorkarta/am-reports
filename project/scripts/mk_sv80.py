import json,datetime as dt
TODAY=dt.date(2026,12,23)
c101=json.load(open('curve101.json'))
# Методика v1.7, п. 2.1: выручка — по своей кривой (curve.py пишет curve{W}_r.json)
r101=json.load(open('curve101_r.json'))
share=lambda c,W,ev,day:c[str(max((ev-day).days,0))] if (ev-day).days<=W else 0
PN=share(c101,101,dt.date(2026,12,26),TODAY)*6310;PR=share(r101,101,dt.date(2026,12,26),TODAY)*53251800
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
BS85=mkbs(85,7329,7329)+[["Новые пригласительные","секторы 102, 305, партер, ММГН","74 места"],["Вне продажи всего","было 1 216","1 233 места"],["Привязки групп к каналам","без изменений","—"]]
SM=dict(min_t=5140,min_r=43251800,prev="prev/",cur="cur/",data="data85.json",prev_data="data85_prev.json",perf=85,GT=6310,GR=53251800,
 exp_date="23.12.2026",last_dm_hm="23.12 02:06",days_left=3,inv=1140,ret=250,plan_n=PN,plan_r=round(PR),
 period_sv="22.12 08:03 → 23.12 02:06",sv_bs_when="22.12 (время в выгрузке не отмечается): сняты с продажи 108 мест партера; цены и привязки к каналам — без изменений",
 sv_bs_rows=BS85,
 sv_title="Сводка — Стас Михайлов, выгрузка 23.12.2026",out_pdf="out/Сводка — Стас Михайлов, выгрузка 23.12.2026.pdf",out_pages="svodka_pages_85.json",
 out_html="svodka_85.html",out_png="svodka_85.png",event_line="Стас Михайлов, 26.12.2026, Live Арена, Основной зал, id 85",artist="Стас Михайлов",
 inv_line="Новых пригласительных 74 (22.12: сектор 102 — 40, сектор 305 — 17, партер — 16, ММГН — 1), всего 1 140; 72 из них — на местах с ценой: планы уменьшены на 72 билета и 662 000 ₽ — цель 6 310 / 53 251 800 ₽, минплан 5 140 / 43 251 800 ₽ (Методика, п. 2.9). Если не считать 690 пригласительных, уменьшивших планы (19–22.12), реализовано 4 112: 80,0% минплана, 65,2% цели. Возвратов за период 7 (47 800 ₽), всего 250. Брони нет.")
json.dump(SM,open("svcfg_85.json","w"),ensure_ascii=False,indent=1)
