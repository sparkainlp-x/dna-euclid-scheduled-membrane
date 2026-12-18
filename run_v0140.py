# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
from run_v0130 import evaluate
if __name__=='__main__':
    out={}
    for name,seeds in [('primary',range(3600000,3600192)),
                       ('robustness',range(3700000,3700192))]:
        claims,detail=evaluate(seeds)
        claims['T10']=detail['corr_carrier_frac_final']>=0.10 and \
            abs(detail['corr_weak_coverage_final'])<=0.15
        out[name]=dict(claims=claims,passed=sum(claims.values()),detail=detail)
        d={k:v for k,v in detail.items() if k!='final_per_seed'}
        print(name,json.dumps(d,indent=1)); print(claims,sum(claims.values()),'/10')
    json.dump(out,open('results_v0.14.0.json','w'),indent=1)
