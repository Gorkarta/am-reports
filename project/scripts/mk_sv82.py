import json,datetime as dt
TODAY=dt.date(2026,12,25)
c101=json.load(open('curve101.json'))
# Методика v1.7, п. 2.1: выручка — по своей кривой (curve.py пишет curve{W}_r.json)
r101=json.load(open('curve101_r.json'))
share=lambda c,W,ev,day:c[str(max((ev-day).days,0))] if (ev-day).days<=W else 0
PN=share(c101,101,dt.date(2026,12,26),TODAY)*5293;PR=share(r101,101,dt.date(2026,12,26),TODAY)*45730100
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
BS85=mkbs(85,7329,7329)+[["Время изменения цен","24.12 23:32","300 мест"],["Отметки «в продаже»","без изменений","—"],["Новые пригласительные","секторы 100 и 300, партер, балкон 302, танцпол","819 мест"],["Вне продажи всего","было 1 151","804 места"],["Схема зала","новая (24.12): партер +44 места, ряд 100","пригл."],["Сектор «Лаунж 113»","переименован в «JELAND Лаунж»","24.12"],["Привязки групп к каналам","без изменений","—"]]
SM=dict(min_t=4123,min_r=35730100,prev="prev/",cur="cur/",data="data85.json",prev_data="data85_prev.json",perf=85,GT=5293,GR=45730100,
 exp_date="25.12.2026",last_dm_hm="25.12 08:17",days_left=1,inv=2215,ret=260,plan_n=PN,plan_r=round(PR),
 period_sv="24.12 08:08 → 25.12 08:17",sv_bs_when="24.12 23:32 — снижены цены верхнего яруса",
 sv_bs_rows=BS85,
 sv_title="Сводка — Стас Михайлов, выгрузка 25.12.2026",out_pdf="out/Сводка — Стас Михайлов, выгрузка 25.12.2026.pdf",out_pages="svodka_pages_85.json",
 out_html="svodka_85.html",out_png="svodka_85.png",event_line="Стас Михайлов, 26.12.2026, Live Арена, Основной зал, id 85",artist="Стас Михайлов",
 inv_line="Новых пригласительных 819 (24.12 09:27 — 25.12 01:43: секторы 100 — 551, секторы 300 — 162, партер — 94, балкон 302 — 10, танцпол — 2), всего 2 215; 765 из них — на местах с ценой: планы уменьшены на 765 билетов и 4 929 500 ₽ — цель 5 293 / 45 730 100 ₽, минплан 4 123 / 35 730 100 ₽ (Методика, п. 2.9). Если не считать 1 707 пригласительных, уменьшивших планы (19–24.12), реализовано 4 320: 104,8% минплана, 81,6% цели. Возвратов за период 3 (48 000 ₽), всего 260. Брони нет.")
json.dump(SM,open("svcfg_85.json","w"),ensure_ascii=False,indent=1)
