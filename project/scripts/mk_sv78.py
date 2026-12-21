import json,datetime as dt
TODAY=dt.date(2026,12,21)
c101=json.load(open('curve101.json'))
# Методика v1.7, п. 2.1: выручка — по своей кривой (curve.py пишет curve{W}_r.json)
r101=json.load(open('curve101_r.json'))
share=lambda c,W,ev,day:c[str(max((ev-day).days,0))] if (ev-day).days<=W else 0
PN=share(c101,101,dt.date(2026,12,26),TODAY)*6382;PR=share(r101,101,dt.date(2026,12,26),TODAY)*53913800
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
BS85=mkbs(85,7329,7329)+[["Новые пригласительные: секторы 100","102, 103, 105, 106, 108–110, 112 · 20.12, 11:05–12:21","271 место"],["Новые пригласительные: партер","ряды 2–17 и 24 · 20.12, 10:15–17:47","125 мест"],["Новые пригласительные: премиум-боксы","123 и 125 · 20.12, 10:53–10:59","64 места"],["Вне продажи всего","было 1 315; 200 мест отданы пригласительным, 103 снято","1 216 мест"],["Привязки групп к каналам","без изменений","—"]]
SM=dict(min_t=5212,min_r=43913800,prev="prev/",cur="cur/",data="data85.json",prev_data="data85_prev.json",perf=85,GT=6382,GR=53913800,
 exp_date="21.12.2026",last_dm_hm="21.12 07:13",days_left=5,inv=1066,ret=241,plan_n=PN,plan_r=round(PR),
 period_sv="20.12 00:15 → 21.12 07:13",sv_bs_when="цены не менялись; 20–21.12 сняты с продажи 103 места секторов 300 (время в выгрузке не фиксируется)",
 sv_bs_rows=BS85,
 sv_title="Сводка — Стас Михайлов, выгрузка 21.12.2026",out_pdf="out/Сводка — Стас Михайлов, выгрузка 21.12.2026.pdf",out_pages="svodka_pages_85.json",
 out_html="svodka_85.html",out_png="svodka_85.png",event_line="Стас Михайлов, 26.12.2026, Live Арена, Основной зал, id 85",artist="Стас Михайлов",
 inv_line="Новых пригласительных 460 (20.12), всего 1 066. 412 из них — на местах с ценой, планы уменьшены на 412 билетов и 4 274 200 ₽ (Методика, п. 2.9): цель 6 382 / 53 913 800 ₽, минплан 5 212 / 43 913 800 ₽. Если не считать 618 пригласительных, уменьшивших планы (19–20.12), реализовано 3 958: 75,9% минплана, 62,0% цели. Возвратов за период 3 (29 000 ₽), всего 241. Брони нет.")
json.dump(SM,open("svcfg_85.json","w"),ensure_ascii=False,indent=1)
