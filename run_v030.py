# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
from euclid import evolve_schedules, program_arm
SINGLE=((0,1,2,3),(6,6,6,6),0.11); STATIC=((3,3,3,3),(6,6,6,6),0.11)
def evaluate(base,eval_seeds):
    plain=evolve_schedules(base,preserve=False)
    pres=evolve_schedules(base,preserve=True)
    champ=plain['champion']
    arms=dict(champion=program_arm(eval_seeds,champ),
        preserved_champion=program_arm(eval_seeds,pres['champion']),
        single=program_arm(eval_seeds,SINGLE),static=program_arm(eval_seeds,STATIC),
        shuffled=program_arm(eval_seeds,champ,shuffled=True),
        gen0_best=program_arm(eval_seeds,plain['gen0_best']),
        champion_euclid=program_arm(eval_seeds,champ,metric='euclid'),
        champion_weak=program_arm(eval_seeds,champ,repair='weak'),
        champion_random_repair=program_arm(eval_seeds,champ,repair='random'))
    e=lambda k: arms[k]['efficiency']
    claims={'G1':e('champion')-e('single')>=0.02,'G2':e('champion')-e('static')>=0.01,
     'G3':e('champion')-e('shuffled')>=0.02,'G4':e('champion')-e('gen0_best')>=0.01,
     'G5':(pres['unique_fraction']-plain['unique_fraction']>=0.05 and e('preserved_champion')>=e('champion')-0.01),
     'G6':e('champion_weak')-e('champion_random_repair')>=0.008,
     'G7':e('champion')-e('champion_euclid')>=0.015,
     'G8':(arms['champion']['cryst']>=0.58 and arms['champion']['dose']<=0.8*arms['single']['dose'])}
    meta=dict(champion=str(champ),preserved_champion=str(pres['champion']),
        gen0_best=str(plain['gen0_best']),unique_plain=plain['unique_fraction'],
        unique_preserved=pres['unique_fraction'])
    return arms,claims,meta
if __name__=='__main__':
    out={}
    for name,base,seeds in [('primary',500000,range(510000,510048)),
                            ('robustness',600000,range(610000,610048))]:
        arms,claims,meta=evaluate(base,seeds)
        out[name]=dict(arms=arms,claims=claims,passed=sum(claims.values()),meta=meta)
        print(name,meta)
        print({k:(round(v['cryst'],3),round(v['efficiency'],4)) for k,v in arms.items()})
        print(claims,sum(claims.values()),'/8')
    json.dump(out,open('results_v0.3.0.json','w'),indent=1)
