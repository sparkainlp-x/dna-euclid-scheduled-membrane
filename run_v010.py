# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
from euclid import mean_arm
def evaluate(seeds):
    kw=dict(f=0.11,steps_per=6)
    cross=mean_arm(seeds,metric='cross',**kw)['cryst']
    r1=mean_arm(seeds,metric='euclid_r1',**kw)['cryst']
    r2=mean_arm(seeds,metric='euclid_r2',**kw)['cryst']
    eu=mean_arm(seeds,metric='euclid',**kw)['cryst']
    rnd=mean_arm(seeds,metric='euclid',schedule='random_order',**kw)['cryst']
    abr=mean_arm(seeds,metric='euclid',schedule='abrupt',**kw)['cryst']
    shu=mean_arm(seeds,metric='euclid',schedule='shuffled_target',**kw)['cryst']
    sta=mean_arm(seeds,metric='euclid',schedule='static_final',**kw)['cryst']
    wk=mean_arm(seeds,metric='euclid',repair='weak',**kw)['cryst']
    rr=mean_arm(seeds,metric='euclid',repair='random',**kw)['cryst']
    f0=mean_arm(seeds,metric='euclid',f=0,steps_per=6)['cryst']
    vals=dict(cross=cross,r1=r1,r2=r2,euclid=eu,random_order=rnd,abrupt=abr,shuffled=shu,static=sta,weak_repair=wk,random_repair=rr,f0=f0)
    claims={
     'E1':cross-eu>=0.02,'E2':(cross>=r1-0.005 and r1>=r2-0.005 and r2>=eu-0.005),
     'E3':eu-rnd>=0.01,'E4':eu-abr>=0.01,'E5':eu-shu>=0.02,'E6':wk-rr>=0.01,
     'E7':eu-f0>=0.03,'E8':sta>=eu-0.01}
    return vals,claims
if __name__=='__main__':
    out={}
    for name,seeds in [('primary',range(10000,10048)),('robustness',range(20000,20048))]:
        v,c=evaluate(seeds); out[name]=dict(values=v,claims=c,passed=sum(c.values()))
        print(name, {k:round(x,3) for k,x in v.items()}, c, sum(c.values()),'/8')
    json.dump(out,open('results_v0.1.0.json','w'),indent=1)
