# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import numpy as np
from euclid import event_arm
CHAMP=((0,1,2,3),(2,2,2,4),0.18); SINGLE=((0,1,2,3),(6,6,6,6),0.11)
def evaluate(seeds):
    arms=dict(
      champion=event_arm(seeds,CHAMP),
      champion_shuffled=event_arm(seeds,CHAMP,shuffled=True),
      single=event_arm(seeds,SINGLE),
      single_shuffled=event_arm(seeds,SINGLE,shuffled=True),
      drop=event_arm(seeds,((3,),(10,),0.18)),
      alloc_low=event_arm(seeds,((0,1,2,3),(2,2,2,4),0.11)),
      no_carrier=event_arm(seeds,((0,1,2,3),(2,2,2,4),0.0)))
    ch=arms['champion']; cs=arms['champion_shuffled']
    s=arms['single']; ss=arms['single_shuffled']
    interaction=(s['event_rate']-ss['event_rate'])-(ch['event_rate']-cs['event_rate'])
    conf=ch['confirmed_final']+s['confirmed_final']
    unconf=ch['unconfirmed_final']+s['unconfirmed_final']
    conf_gap=float(np.mean(conf)-np.mean(unconf)) if conf and unconf else 0.0
    gate_ok=all(a['confirmed_efficiency']<=a['unconfirmed_efficiency']+1e-12 for a in arms.values())
    claims={
     'E1':ch['event_rate']>=0.85,
     'E2':ch['event_rate']>=s['event_rate']+0.15,
     'E3':ch['censored_latency']<=s['censored_latency']-5,
     'E4':arms['drop']['event_rate']>=0.95 and arms['drop']['censored_latency']<=ch['censored_latency']-3,
     'E5':arms['alloc_low']['event_rate']<=ch['event_rate']-0.40,
     'E6':arms['no_carrier']['event_rate']<=0.05,
     'E7':(s['event_rate']-ss['event_rate']>=0.15 and ch['event_rate']-cs['event_rate']<=0.30),
     'E8':ch['confirmed_efficiency']>=2*s['confirmed_efficiency'],
     'E9':cs['confirmed_efficiency']<=ch['confirmed_efficiency']-0.003,
     'E10':conf_gap>=0.02 and gate_ok}
    detail=dict(event_interaction=interaction,confirmed_final_gap=conf_gap,gate_never_inflates=gate_ok)
    slim={k:{kk:vv for kk,vv in v.items() if kk not in ('confirmed_final','unconfirmed_final')} for k,v in arms.items()}
    return slim,claims,detail
if __name__=='__main__':
    out={}
    for name,seeds in [('primary',range(1600000,1600096)),('robustness',range(1700000,1700096))]:
        arms,claims,detail=evaluate(seeds)
        out[name]=dict(arms=arms,claims=claims,passed=sum(claims.values()),detail=detail)
        for k,v in arms.items():
            print(name,k,'cryst',round(v['cryst'],3),'rate',round(v['event_rate'],3),'lat',round(v['censored_latency'],2),'conf_eff',round(v['confirmed_efficiency'],4))
        print(detail); print(claims,sum(claims.values()),'/10')
    json.dump(out,open('results_v0.8.0.json','w'),indent=1)
