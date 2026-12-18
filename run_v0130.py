# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import numpy as np
from euclid import run_decay, distribution_stats, weak_mask, FINAL, N
CHAMP=((0,1,2,3),(2,2,2,4),0.18)
WEAK=weak_mask(FINAL)
def corr(a,b):
    a=np.asarray(a,float); b=np.asarray(b,float)
    return float(np.corrcoef(a,b)[0,1]) if a.std()>0 and b.std()>0 else 0.0
def evaluate(seeds):
    seeds=list(seeds)
    rem=[run_decay(s,CHAMP,'carrier_removal') for s in seeds]
    ctl=[run_decay(s,CHAMP,'control') for s in seeds]
    idx=[i for i,r in enumerate(rem) if r['pre_event']]
    fin=np.array([rem[i]['final'] for i in idx])
    pre=np.array([rem[i]['pre_cryst'] for i in idx])
    feats=[]
    for i in idx:
        carriers=(np.random.default_rng(seeds[i]+2000003).random((N,N))<0.18)
        feats.append((float(carriers.mean()),float(carriers[WEAK].mean())))
    cfrac=np.array([f[0] for f in feats]); weak=np.array([f[1] for f in feats])
    stats=distribution_stats(fin)
    rec=fin>=0.55; col=fin<0.50; mid=(fin>=0.50)&(fin<0.55)
    detail=dict(n_pre_event=len(idx),pre_event_rate=float(len(idx)/len(seeds)),
        recovery_rate=float(rec.mean()),collapse_frac=float(col.mean()),
        middle_frac=float(mid.mean()),holdout_frac=float(rec.mean()),
        control_final_mean=float(np.mean([r['final'] for r in ctl])),
        distribution=stats,
        corr_pre_final=corr(pre,fin),corr_carrier_frac_final=corr(cfrac,fin),
        corr_weak_coverage_final=corr(weak,fin),
        recovered_pre_mean=float(pre[rec].mean()) if rec.any() else 0.0,
        collapse_pre_mean=float(pre[col].mean()) if col.any() else 0.0,
        recovered_weak_mean=float(weak[rec].mean()) if rec.any() else 0.0,
        collapse_weak_mean=float(weak[col].mean()) if col.any() else 0.0,
        final_per_seed=[float(v) for v in fin])
    claims={
     'T1':0.15<=detail['recovery_rate']<=0.45,
     'T2':0.47<=stats['mean']<=0.57 and stats['mean']<=detail['control_final_mean']-0.05,
     'T3':stats['sd']<=0.08,
     'T4':stats['iqr']<=0.10,
     'T5':stats['bimodality_coefficient']<=0.555,
     'T6':stats['bic_2comp']>=stats['bic_1comp']-10,
     'T7':detail['middle_frac']>=0.20,
     'T8':detail['collapse_frac']>=0.15 and detail['holdout_frac']>=0.15,
     'T9':detail['corr_pre_final']>=0.30,
     'T10':detail['corr_weak_coverage_final']>=0.10}
    return claims,detail
if __name__=='__main__':
    out={}
    for name,seeds in [('primary',range(3400000,3400192)),
                       ('robustness',range(3500000,3500192))]:
        claims,detail=evaluate(seeds)
        out[name]=dict(claims=claims,passed=sum(claims.values()),detail=detail)
        d={k:v for k,v in detail.items() if k!='final_per_seed'}
        print(name,json.dumps(d,indent=1)); print(claims,sum(claims.values()),'/10')
    json.dump(out,open('results_v0.13.0.json','w'),indent=1)
