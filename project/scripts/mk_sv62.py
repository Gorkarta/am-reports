import json,datetime as dt
TODAY=dt.date(2026,12,5)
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
BS85=mkbs(85,5046,5067)
SM=dict(min_t=5820,min_r=49826000,prev="prev/",cur="cur/",data="data85.json",prev_data="data85_prev.json",perf=85,GT=6990,GR=59826000,
 exp_date="05.12.2026",last_dm_hm="05.12 08:56",days_left=21,inv=349,ret=151,plan_n=PN,plan_r=round(PR),
 period_sv="04.12 00:15 → 05.12 08:56",sv_bs_when="04.12 → 05.12 (точного времени в выгрузке нет)",
 sv_bs_rows=BS85,
 sv_title="Сводка — Стас Михайлов, выгрузка 05.12.2026",out_pdf="out/Сводка — Стас Михайлов, выгрузка 05.12.2026.pdf",out_pages="svodka_pages_85.json",
 out_html="svodka_85.html",out_png="svodka_85.png",event_line="Стас Михайлов, 26.12.2026, Live Арена, Основной зал, id 85",artist="Стас Михайлов",
 inv_line="Новых пригласительных нет, всего 349; планы без изменений (цель 6 990 / 59 826 000 ₽, минплан 5 820 / 49 826 000 ₽). Возвраты за период — 17 билетов на 43 600 ₽ (ЯАфиша — 15: сектор 305, ряд 12, места 17–22 и сектор 308, ряд 12, места 12–17 — заказы 24.09; сектор 308, ряд 16, места 5–6 — заказ 03.10; танцпол — заказ 18.11; LA — балкон 402, ряд 2, места 12–13 — заказ 30.10; оформлены 04.12), всего 151. Места 305 р12 и 308 р16 перепроданы в тот же день. Броней на момент выгрузки нет.")
json.dump(SM,open("svcfg_85.json","w"),ensure_ascii=False,indent=1)
