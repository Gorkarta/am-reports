import json,datetime as dt
TODAY=dt.date(2026,12,20)
c101=json.load(open('curve101.json'))
# Методика v1.7, п. 2.1: выручка — по своей кривой (curve.py пишет curve{W}_r.json)
r101=json.load(open('curve101_r.json'))
share=lambda c,W,ev,day:c[str(max((ev-day).days,0))] if (ev-day).days<=W else 0
PN=share(c101,101,dt.date(2026,12,26),TODAY)*6794;PR=share(r101,101,dt.date(2026,12,26),TODAY)*58188000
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
BS85=mkbs(85,7329,7329)+[["Новые пригласительные: танцпол","19.12, 15:27–15:32","100 мест"],["Новые пригласительные: партер","ряды 5–14 и 18 · 19.12, 17:37–19:33","93 места"],["Новые пригласительные: секторы 100","112 ряд 6 — 4; 103 ряд 15 — 1 · 19.12","5 мест"],["Вне продажи всего","было 1 348; 33 места отданы пригласительным","1 315 мест"],["Привязки групп к каналам","без изменений","—"]]
SM=dict(min_t=5624,min_r=48188000,prev="prev/",cur="cur/",data="data85.json",prev_data="data85_prev.json",perf=85,GT=6794,GR=58188000,
 exp_date="20.12.2026",last_dm_hm="20.12 00:15",days_left=6,inv=606,ret=238,plan_n=PN,plan_r=round(PR),
 period_sv="19.12 08:49 → 20.12 00:15",sv_bs_when="цены и состав мест в продаже не менялись",
 sv_bs_rows=BS85,
 sv_title="Сводка — Стас Михайлов, выгрузка 20.12.2026",out_pdf="out/Сводка — Стас Михайлов, выгрузка 20.12.2026.pdf",out_pages="svodka_pages_85.json",
 out_html="svodka_85.html",out_png="svodka_85.png",event_line="Стас Михайлов, 26.12.2026, Live Арена, Основной зал, id 85",artist="Стас Михайлов",
 inv_line="Новых пригласительных 198 (19.12), всего 606. 196 из них — на местах с ценой, планы уменьшены на 196 билетов и 1 638 000 ₽ (Методика, п. 2.9): цель 6 794 / 58 188 000 ₽, минплан 5 624 / 48 188 000 ₽. Если не считать 206 пригласительных, уменьшивших планы, реализовано 3 809: 67,7% минплана, 56,1% цели. Возвратов всего 238 (за период новых нет). В брони 1 место.")
json.dump(SM,open("svcfg_85.json","w"),ensure_ascii=False,indent=1)
