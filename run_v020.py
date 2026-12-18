# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
from euclid import mean_arm
def evaluate(seeds):
    kw=dict(f=0.11,steps_per=6)
    cc=mean_arm(seeds,metric='cross',final='coarse',**kw)['cryst']
    ce=mean_arm(seeds,metric='euclid',final='coarse',**kw)['cryst']
    fc=mean_arm(seeds,metric='cross',final='fine',**kw)['cryst']
    fe=mean_arm(seeds,metric='euclid',final='fine',**kw)['cryst']
    cs=mean_arm(seeds,metric='cross',**kw)['cryst']
    cr=mean_arm(seeds,metric='cross',schedule='random_order',**kw)['cryst']
    es=mean_arm(seeds,metric='euclid',**kw)['cryst']
    eh=mean_arm(seeds,metric='euclid',schedule='shuffled_target',**kw)['cryst']
    wk=mean_arm(seeds,metric='cross',repair='weak',**kw)['cryst']
    rr=mean_arm(seeds,metric='cross',repair='random',**kw)['cryst']
    st=mean_arm(seeds,metric='cross',schedule='static_final',**kw)['cryst']
    vals=dict(coarse_cross=cc,coarse_euclid=ce,fine_cross=fc,fine_euclid=fe,cross_sched=cs,cross_random=cr,euclid_sched=es,euclid_shuffled=eh,weak=wk,random_repair=rr,static=st)
    claims={'F1':cc-ce>=0.08,'F2':(fc-fe>=0.02 and (cc-ce)>(fc-fe)+0.03),'F3':cs-cr>=0.01,'F4':es-eh>=0.02,'F5':wk-rr>=0.01,'F6':st>=cs-0.005}
    return vals,claims
if __name__=='__main__':
    out={}
    for name,seeds in [('primary',range(30000,30048)),('robustness',range(40000,40048))]:
        v,c=evaluate(seeds); out[name]=dict(values=v,claims=c,passed=sum(c.values()))
        print(name,{k:round(x,3) for k,x in v.items()},c,sum(c.values()),'/6')
    json.dump(out,open('results_v0.2.0.json','w'),indent=1)
