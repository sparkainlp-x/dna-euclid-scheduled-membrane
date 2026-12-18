# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import numpy as np
from euclid import run_event, run_decay, weak_mask, FINAL, N
CHAMP=((0,1,2,3),(2,2,2,4),0.18)
WEAK=weak_mask(FINAL)
def auc(pos,neg):
    pos=np.asarray(pos,float); neg=np.asarray(neg,float)
    wins=sum(float(np.sum(p>neg)+0.5*np.sum(p==neg)) for p in pos)
    return float(wins/(len(pos)*len(neg)))
def features(seed):
    carriers=(np.random.default_rng(seed+2000003).random((N,N))<0.18)
    return dict(carrier_frac=float(carriers.mean()),
        weak_coverage=float(carriers[WEAK].mean()),
        carrier_asym=float(abs(carriers[:,:N//2].mean()-carriers[:,N//2:].mean())))
def evaluate(seeds):
    seeds=list(seeds)
    champ=[run_event(s,CHAMP) for s in seeds]
    sh=[run_event(s,CHAMP,shuffled=True) for s in seeds]
    ce=np.array([r['confirmed_efficiency'] for r in champ])
    se=np.array([r['confirmed_efficiency'] for r in sh])
    cg=np.array([r['event'] for r in champ],float)
    sg=np.array([r['event'] for r in sh],float)
    auc_gate=auc(cg,sg); auc_eff=auc(ce,se)
    roc={}
    for e in (0.0,0.04,0.05,0.055,0.0601,0.065):
        roc[str(e)]=dict(tp=float(np.mean((cg>0)&(ce>=e))),
                         fp=float(np.mean((sg>0)&(se>=e))))
    diff=ce-se
    rng=np.random.default_rng(777001)
    boots=np.array([np.mean(diff[rng.integers(0,len(diff),len(diff))])
                    for _ in range(4000)])
    ci=[float(np.percentile(boots,2.5)),float(np.percentile(boots,97.5))]
    # decay arms (pre-shock event runs only for dip/recovery denominators)
    decay={}
    for shock in ('control','flip30','noise1','common_mode','carrier_removal'):
        rs=[run_decay(s,CHAMP,shock) for s in seeds]
        ev=[r for r in rs if r['pre_event']]
        decay[shock]=dict(
            dip_rate=float(np.mean([r['dip'] for r in ev])) if ev else 0.0,
            recovery_rate=float(np.mean([r['recovered'] for r in ev])) if ev else 0.0,
            final_cryst=float(np.mean([r['final'] for r in rs])),
            pre_event_rate=float(np.mean([r['pre_event'] for r in rs])))
    dec_steps=[]
    for r in champ:
        t=r['traj']; dec_steps.append(np.mean([t[i+1]<t[i]-1e-12 for i in range(len(t)-1)]))
    dec_frac=float(np.mean(dec_steps))
    # structural signature: shuffled joint passers vs failers at eff>=0.055
    feats=[features(s) for s in seeds]
    pas=[i for i,r in enumerate(sh) if r['event'] and r['confirmed_efficiency']>=0.055]
    fai=[i for i in range(len(sh)) if i not in set(pas)]
    def sig(idxs,key,src):
        return float(np.mean([src[i][key] for i in idxs])) if idxs else 0.0
    lat=lambda idxs: float(np.mean([sh[i]['censored_latency'] for i in idxs])) if idxs else 0.0
    signature=dict(n_pass=len(pas),n_fail=len(fai),
        passer_latency=lat(pas),failer_latency=lat(fai),
        passer_cryst=sig(pas,'cryst',sh),failer_cryst=sig(fai,'cryst',sh),
        passer_carrier_frac=sig(pas,'carrier_frac',feats),
        failer_carrier_frac=sig(fai,'carrier_frac',feats),
        passer_weak_coverage=sig(pas,'weak_coverage',feats),
        failer_weak_coverage=sig(fai,'weak_coverage',feats),
        passer_carrier_asym=sig(pas,'carrier_asym',feats),
        failer_carrier_asym=sig(fai,'carrier_asym',feats))
    detail=dict(auc_gate=auc_gate,auc_eff=auc_eff,roc=roc,
        champ_eff_mean=float(ce.mean()),champ_eff_sd=float(ce.std(ddof=1)),
        champ_eff_se=float(ce.std(ddof=1)/np.sqrt(len(ce))),
        sh_eff_mean=float(se.mean()),sh_eff_sd=float(se.std(ddof=1)),
        sh_eff_se=float(se.std(ddof=1)/np.sqrt(len(se))),
        margin=float(diff.mean()),margin_ci95=ci,
        relative_margin=float(diff.mean()/se.mean()) if se.mean()>0 else 0.0,
        paired_win_rate=float(np.mean(diff>0)+0.5*np.mean(diff==0)),
        gate_tp=float(cg.mean()),gate_fp=float(sg.mean()),
        decay=decay,cryst_decrease_step_frac=dec_frac,signature=signature)
    claims={
     'R1':auc_eff>=auc_gate+0.05,
     'R2':roc['0.055']['fp']<=detail['gate_fp']-0.20 and roc['0.055']['tp']>=0.50,
     'R3':ci[0]>0.003,
     'R4':detail['relative_margin']>=0.10 and detail['paired_win_rate']>=0.60,
     'R5':decay['flip30']['dip_rate']>=0.30,
     'R6':decay['flip30']['recovery_rate']>=0.70,
     'R7':decay['common_mode']['dip_rate']>=0.50 and decay['control']['dip_rate']<=0.05,
     'R8':decay['carrier_removal']['final_cryst']<=decay['control']['final_cryst']-0.05,
     'R9':dec_frac<=0.20 and abs(decay['common_mode']['final_cryst']-decay['control']['final_cryst'])>=0.02,
     'R10':signature['passer_latency']<=signature['failer_latency']-1.0
           and signature['passer_cryst']>=signature['failer_cryst']+0.03}
    return claims,detail
if __name__=='__main__':
    out={}
    for name,seeds in [('primary',range(3000000,3000192)),
                       ('robustness',range(3100000,3100192))]:
        claims,detail=evaluate(seeds)
        out[name]=dict(claims=claims,passed=sum(claims.values()),detail=detail)
        print(name,json.dumps(detail,indent=1)); print(claims,sum(claims.values()),'/10')
    json.dump(out,open('results_v0.11.0.json','w'),indent=1)
