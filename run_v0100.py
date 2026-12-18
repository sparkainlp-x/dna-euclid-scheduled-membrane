# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import numpy as np
from euclid import run_event, event_metrics
CHAMP=((0,1,2,3),(2,2,2,4),0.18); SINGLE=((0,1,2,3),(6,6,6,6),0.11)
ALLOC=((0,1,2,3),(2,2,2,4),0.11)
def rate(rs,theta=0.55,dur=2):
    return float(np.mean([event_metrics(r['traj'],theta,dur)['event'] for r in rs]))
def evaluate(seeds):
    seeds=list(seeds)
    champ=[run_event(s,CHAMP) for s in seeds]
    champ_sh=[run_event(s,CHAMP,shuffled=True) for s in seeds]
    single=[run_event(s,SINGLE) for s in seeds]
    single_sh=[run_event(s,SINGLE,shuffled=True) for s in seeds]
    alloc=[run_event(s,ALLOC) for s in seeds]
    sweep={}
    for f in (0.0,0.05,0.09,0.11,0.14,0.18):
        rs=alloc if f==0.11 else champ if f==0.18 else [run_event(s,((0,1,2,3),(2,2,2,4),f)) for s in seeds]
        sweep[str(f)]=rate(rs)
    thetas={str(t):rate(champ,t,2) for t in (0.50,0.53,0.55,0.57,0.60)}
    durs={str(d):rate(champ,0.55,d) for d in (1,2,3,5)}
    mets=[event_metrics(r['traj']) for r in champ]
    ev=[m for m in mets if m['event']]
    dip_frac=float(np.mean([m['dip'] for m in ev])) if ev else 0.0
    reentry_frac=float(np.mean([m['reentry'] for m in ev])) if ev else 0.0
    locked_frac=float(np.mean([m['final']>=0.55 for m in ev])) if ev else 0.0
    gains=np.array([c['cryst']-a['cryst'] for c,a in zip(champ,alloc)])
    rng=np.random.default_rng(424242)
    signs=np.where(rng.random(len(gains))<0.5,1.0,-1.0)
    perm_gain=float(np.mean(signs*gains))
    base=np.array([a['cryst'] for a in alloc]); med=np.median(base)
    bottom_gain=float(np.mean(gains[base<=med]))
    corr=float(np.corrcoef(base,gains)[0,1]) if np.std(base)>0 and np.std(gains)>0 else 0.0
    def conf(rs): return float(np.mean([r['confirmed_efficiency'] for r in rs]))
    detail=dict(theta_rates=thetas,duration_rates=durs,carrier_sweep=sweep,
        dip_frac=dip_frac,reentry_frac=reentry_frac,locked_frac=locked_frac,
        champ_rate=rate(champ),champ_sh_rate=rate(champ_sh),
        single_rate=rate(single),single_sh_rate=rate(single_sh),
        alloc_rate=rate(alloc),mean_alloc_gain=float(np.mean(gains)),
        permuted_gain=perm_gain,bottom_half_gain=bottom_gain,
        gain_baseline_corr=corr,
        champ_conf_eff=conf(champ),champ_sh_conf_eff=conf(champ_sh),
        single_conf_eff=conf(single),single_sh_conf_eff=conf(single_sh),
        champ_cryst=float(np.mean([r['cryst'] for r in champ])),
        alloc_cryst=float(np.mean([r['cryst'] for r in alloc])))
    tr=[thetas[str(t)] for t in (0.50,0.53,0.55,0.57,0.60)]
    dr=[durs[str(d)] for d in (1,2,3,5)]
    sw=[sweep[str(f)] for f in (0.0,0.05,0.09,0.11,0.14,0.18)]
    claims={
     'S1':all(tr[i]>=tr[i+1]-0.001 for i in range(4)) and tr[1]-tr[3]>=0.10 and tr[3]-tr[4]>=0.20,
     'S2':all(dr[i]>=dr[i+1]-0.001 for i in range(3)) and dr[1]-dr[2]>=0.05 and dr[3]<=0.05,
     'S3':dip_frac<=0.25,
     'S4':locked_frac>=0.90,
     'S5':all(sw[i+1]>=sw[i]-0.03 for i in range(5)) and sw[5]-sw[2]>=0.40,
     'S6':sw[0]==0.0 and sw[3]<=0.35 and sw[5]>=0.85,
     'S7':detail['mean_alloc_gain']>=0.05 and detail['champ_rate']-detail['alloc_rate']>=0.50,
     'S8':abs(perm_gain)<=0.03 and bottom_gain>=0.03,
     'S9':detail['champ_sh_rate']>=0.50 and detail['champ_sh_rate']<=detail['champ_rate']-0.10 and detail['single_sh_rate']<=detail['single_rate']-0.15,
     'S10':detail['champ_sh_conf_eff']<=detail['champ_conf_eff']-0.003 and sw[0]==0.0}
    return claims,detail
if __name__=='__main__':
    out={}
    for name,seeds in [('primary',range(2000000,2000096)),('robustness',range(2100000,2100096))]:
        claims,detail=evaluate(seeds)
        out[name]=dict(claims=claims,passed=sum(claims.values()),detail=detail)
        print(name,detail); print(claims,sum(claims.values()),'/10')
    json.dump(out,open('results_v0.10.0.json','w'),indent=1)
