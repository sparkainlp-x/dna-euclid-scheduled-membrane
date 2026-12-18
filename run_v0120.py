# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
from run_v0110 import evaluate
if __name__=='__main__':
    out={}
    for name,seeds in [('primary',range(3200000,3200192)),
                       ('robustness',range(3300000,3300192))]:
        claims,detail=evaluate(seeds)
        claims['R1']=abs(detail['auc_eff']-detail['auc_gate'])<=0.03 \
            and detail['margin_ci95'][0]>0.003
        claims['R9']=detail['cryst_decrease_step_frac']>=0.20 and abs(
            detail['decay']['common_mode']['final_cryst']
            -detail['decay']['control']['final_cryst'])>=0.02
        out[name]=dict(claims=claims,passed=sum(claims.values()),detail=detail)
        print(name,json.dumps(detail,indent=1)); print(claims,sum(claims.values()),'/10')
    json.dump(out,open('results_v0.12.0.json','w'),indent=1)
