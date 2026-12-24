import json,sys,pandas as pd
sys.path.insert(0,'.')
from avail import M,zone
out=[]
def st(D,a):
    X=M(D,'85',a);g=X['g'].copy();t=X['t']
    for k in('sold','inv','book'):g[k]=g.seat_id.map(t[t.kind==k].groupby('seat_id').size()).fillna(0)
    g['free']=(g.n-g.sold-g.inv-g.book).clip(lower=0);g['on']=g.tar&g.chan&g.ins;g['z']=g.sec.map(zone);return X,g
X,g=st('cur/',sys.argv[1]);Y,h=st('prev/','2026-12-23 05:57:28')
on=g[g.on];off=g[g.tar&~g.on]
nm=X['tg'].set_index('id').name
r=on.groupby(['cg']).agg(p=('p','first'),cap=('n','sum'),sold=('sold','sum'),inv=('inv','sum'),book=('book','sum'),free=('free','sum'))
r['name']=r.index.map(nm);print(r.sort_values('p',ascending=False).to_string())
json.dump({k:dict(free=int(v.free),inv=int(v.inv),book=int(v.book)) for k,v in r.iterrows()},open('free85.json','w'))
print('OFF',off.free.sum(),(off.free*off.p).sum(),'prev',(lambda o:(o.free.sum(),(o.free*o.p).sum()))(h[h.tar&~h.on]))
print(off.assign(v=off.free*off.p).groupby('z').agg(f=('free','sum'),v=('v','sum'),inv=('inv','sum')))
print('ON rev',(on.free*on.p).sum());print(on.assign(v=on.free*on.p).groupby('z').agg(f=('free','sum'),v=('v','sum'),inv=('inv','sum'),sold=('sold','sum'),cap=('n','sum')))
m=g.merge(h[['seat_id','on','cg','p']],on='seat_id',how='outer',suffixes=('','0'));print('on changed',(m.on!=m.on0).sum(),'price chg',(m.p.fillna(-1)!=m.p0.fillna(-1)).sum(),'grp chg',(m.cg!=m.cg0).sum())
se=pd.read_csv('cur/seats.csv',dtype=str).set_index('id')
for _,s in g[g.book>0].iterrows():print('BOOK',s.sec,se.loc[s.seat_id,'row'],se.loc[s.seat_id,'num'],s.p)
t=X['t'];print(t[t.kind=='book'][['created_at','pay_till','price','sale_channel_id','viewer_id']])
bb=on[on.sec=='Партер'].join(se[['row']],on='seat_id').groupby(['row','p']).agg(cap=('n','sum'),s=('sold','sum'),i=('inv','sum'),f=('free','sum'));print(bb.to_string())
