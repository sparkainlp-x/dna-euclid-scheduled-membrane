# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import numpy as np
from euclid import evolve_schedules, program_arm, tracked_arm, pattern_symmetry
SINGLE=((0,1,2,3),(6,6,6,6),0.11); STATIC=((3,3,3,3),(6,6,6,6),0.11)
def evaluate(base,eval_seeds):
    plain=evolve_schedules(base,preserve=False)
    champ=plain['champion']; hist=plain['history']
    arms=dict(champion=tracked_arm(eval_seeds,champ),
        champion_shuffled=tracked_arm(eval_seeds,champ,shuffled=True),
        single=tracked_arm(eval_seeds,SINGLE),
        single_shuffled=tracked_arm(eval_seeds,SINGLE,shuffled=True),
        static=program_arm(eval_seeds,STATIC),
        gen0_best=program_arm(eval_seeds,plain['gen0_best']))
    ps=pattern_symmetry()
    ch,sh,si,sish=(arms[k] for k in
        ('champion','champion_shuffled','single','single_shuffled'))
    ie=ch['inter_end']
    refl_inter=ch['traj'][ie]['refl']; refl_final=ch['traj'][-1]['refl']
    breaking=next((h['gen'] for h in hist if h['mean_early_dwell']<=9),None)
    corr_asym=float(np.corrcoef(ch['carrier_asym'],ch['cryst_per_seed'])[0,1])
    corr_frac=float(np.corrcoef(ch['carrier_frac'],ch['cryst_per_seed'])[0,1])
    trans2_peak=max(s['trans2'] for s in ch['traj'])
    claims={
     'J1':all(abs(ps[i]['refl_corr']+1)<1e-9 for i in range(3))
          and abs(ps[3]['refl_corr'])<=0.05,
     'J2':refl_inter<=-0.30 and refl_inter-sh['traj'][ie]['refl']<=-0.30,
     'J3':refl_final>=0.05 and refl_final-refl_inter>=0.40,
     'J4':(ch['traj'][-1]['order']>=0.65 and ch['traj'][-1]['overlap']>=0.30
           and abs(ch['traj'][ie]['overlap'])<=0.08),
     'J5':(hist[4]['mean_early_dwell']<=0.55*hist[0]['mean_early_dwell']
           and breaking is not None and breaking<=4),
     'J6':(trans2_peak>=0.55 and ch['traj'][ie]['trans2']<=trans2_peak-0.30
           and ch['traj'][ie]['lr_asym']>=0.35),
     'J7':(ch['efficiency']-sh['efficiency']<=0.015 and
           (si['cryst']-sish['cryst'])-(ch['cryst']-sh['cryst'])>=0.003),
     'J8':(ch['cryst']>=0.58 and ch['dose']<=si['dose']
           and ch['efficiency']>=2*si['efficiency']),
     'J9':(hist[-1]['mean_early_dwell']<=hist[0]['mean_early_dwell']-5
           and hist[-1]['mean_f']>=hist[0]['mean_f']+0.04),
     'J10':abs(corr_asym)<=0.35 and corr_frac>=0.25}
    detail=dict(pattern_symmetry=ps,refl_inter=refl_inter,refl_final=refl_final,
        refl_shuffled_inter=sh['traj'][ie]['refl'],
        trans2_inter=ch['traj'][ie]['trans2'],
        trans2_shuffled_inter=sh['traj'][ie]['trans2'],
        order_final=ch['traj'][-1]['order'],
        overlap_inter=ch['traj'][ie]['overlap'],
        overlap_final=ch['traj'][-1]['overlap'],
        content_eff_diff=ch['efficiency']-sh['efficiency'],
        content_interaction_cryst=(si['cryst']-sish['cryst'])
                                  -(ch['cryst']-sh['cryst']),
        breaking_generation=breaking,trans2_peak=trans2_peak,lr_asym_inter=ch['traj'][ie]['lr_asym'],early_dwell_gen4_ratio=hist[4]['mean_early_dwell']/hist[0]['mean_early_dwell'],corr_carrier_asym=corr_asym,
        corr_carrier_frac=corr_frac,history=hist,
        champion_traj=ch['traj'])
    slim={k:{kk:vv for kk,vv in v.items()
             if kk in ('cryst','dose','efficiency')} for k,v in arms.items()}
    meta=dict(champion=str(champ),gen0_best=str(plain['gen0_best']),
              unique_plain=plain['unique_fraction'])
    return slim,claims,meta,detail
if __name__=='__main__':
    out={}
    for name,base,seeds in [('primary',900000,range(910000,910048)),
                            ('robustness',1000000,range(1010000,1010048))]:
        arms,claims,meta,detail=evaluate(base,seeds)
        out[name]=dict(arms=arms,claims=claims,passed=sum(claims.values()),
                       meta=meta,detail=detail)
        print(name,meta)
        print({k:(round(v['cryst'],3),round(v['efficiency'],4))
               for k,v in arms.items()})
        print({k:(round(v,4) if isinstance(v,float) else v)
               for k,v in detail.items()
               if k not in ('history','champion_traj','pattern_symmetry')})
        print('history',[(h['gen'],round(h['mean_early_dwell'],2),
              round(h['mean_f'],3),round(h['unique_fraction'],3),
              round(h['mean_dwell_symmetry'],3)) for h in detail['history']])
        print(claims,sum(claims.values()),'/10')
    json.dump(out,open('results_v0.5.0.json','w'),indent=1)
