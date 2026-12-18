# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json, itertools
from euclid import stress_arm
CHAMP=((0,1,2,3),(2,2,2,4),0.18); SINGLE=((0,1,2,3),(6,6,6,6),0.11)
def evaluate(seeds):
    arms=dict(
      champion=stress_arm(seeds,CHAMP),
      champ_shuffled=stress_arm(seeds,CHAMP,shuffled=True),
      champ_reversed=stress_arm(seeds,((2,1,0,3),(2,2,2,4),0.18)),
      drop_all=stress_arm(seeds,((3,),(10,),0.18)),
      drop_mid=stress_arm(seeds,((0,3),(2,8),0.18)),
      reflected_world=stress_arm(seeds,CHAMP,transform='fliplr',reflect_world=True),
      transposed=stress_arm(seeds,CHAMP,transform='transpose'),
      reflect_inter=stress_arm(seeds,CHAMP,reflect_intermediates=True),
      single=stress_arm(seeds,SINGLE),
      single_shuffled=stress_arm(seeds,SINGLE,shuffled=True),
      alloc_low_f=stress_arm(seeds,((0,1,2,3),(2,2,2,4),0.11)))
    perms={}
    for perm in itertools.permutations([0,1,2]):
        perms[str(perm)]=stress_arm(seeds,(perm+(3,),(2,2,2,4),0.18))['cryst']
    order_range=max(perms.values())-min(perms.values())
    alloc_gain=arms['champion']['cryst']-arms['alloc_low_f']['cryst']
    exact=max(abs(a-b) for a,b in zip(arms['champion']['cryst_per_seed'],
                                      arms['reflected_world']['cryst_per_seed']))
    ch=arms['champion']['cryst']
    claims={
     'K1':abs(ch-arms['champ_shuffled']['cryst'])<=0.03,
     'K2':abs(ch-arms['champ_reversed']['cryst'])<=0.04,
     'K3':arms['drop_all']['cryst']>=ch-0.02,
     'K4':arms['drop_mid']['cryst']>=ch-0.03,
     'K5':exact<=1e-12,
     'K6':abs(ch-arms['transposed']['cryst'])<=0.03,
     'K7':order_range<=0.04 and alloc_gain>=order_range,
     'K8':(ch>arms['single']['cryst'] and
           ch-0.05*arms['champion']['dose']>
           arms['single']['cryst']-0.05*arms['single']['dose']),
     'K9':(arms['single']['cryst']-arms['single_shuffled']['cryst']>=
           ch-arms['champ_shuffled']['cryst']+0.005),
     'K10':abs(ch-arms['reflect_inter']['cryst'])<=0.04}
    detail=dict(order_range=order_range,alloc_gain=alloc_gain,
      exact_reflection_maxdiff=exact,perm_cryst=perms,
      champ_shuffle_drop=ch-arms['champ_shuffled']['cryst'],
      single_shuffle_drop=arms['single']['cryst']-arms['single_shuffled']['cryst'])
    slim={k:{kk:vv for kk,vv in v.items() if kk!='cryst_per_seed'}
          for k,v in arms.items()}
    return slim,claims,detail
if __name__=='__main__':
    out={}
    for name,seeds in [('primary',range(1200000,1200048)),
                       ('robustness',range(1300000,1300048))]:
        arms,claims,detail=evaluate(seeds)
        out[name]=dict(arms=arms,claims=claims,passed=sum(claims.values()),detail=detail)
        print(name,{k:round(v['cryst'],3) for k,v in arms.items()})
        print({k:round(v,4) if isinstance(v,float) else v for k,v in detail.items() if k!='perm_cryst'})
        print('perms',{k:round(v,3) for k,v in detail['perm_cryst'].items()})
        print(claims,sum(claims.values()),'/10')
    json.dump(out,open('results_v0.6.0.json','w'),indent=1)
