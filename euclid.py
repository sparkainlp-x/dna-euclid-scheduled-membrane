# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""DNA-Euclid scheduled-pattern membrane. Classical toy only.
No DNA chemistry/genetics/life claim. Euclid = geometry of neighbourhoods.
Weak sites: sites with <=1 same-bit 4-neighbour in target pattern (dna-fecundity law).
Carriers emit current scheduled target locally; signal diffuses with chosen metric kernel.
"""
import numpy as np
N=24
def patterns():
    y,x=np.mgrid[0:N,0:N]
    A=np.where(x<N//2,1.,-1.)                      # halves
    B=np.where((x//6)%2==0,1.,-1.)                 # wide stripes
    C=np.where((x//3)%2==0,1.,-1.)                 # medium stripes
    D=np.where(x<N//2,np.where(x%2==0,1.,-1.),np.where((x//4)%2==0,1.,-1.))  # hybrid final: fine|coarse
    return [A,B,C,D]
PATS=patterns(); FINAL=PATS[-1]
def weak_mask(pat):
    same=np.zeros_like(pat)
    for dy,dx in [(1,0),(-1,0),(0,1),(0,-1)]:
        same+= (np.roll(pat,(dy,dx),(0,1))==pat)
    return same<=2  # boundary/weak sites in square geometry
WEAK=weak_mask(FINAL)
def kernel(metric):
    # offsets radius2, weights; dose-normalised in apply
    offs=[]
    for dy in range(-3,4):
        for dx in range(-3,4):
            if dy==0 and dx==0: continue
            if metric=='euclid' and dy*dy+dx*dx<=9: w=1.0
            elif metric=='euclid_decay' and dy*dy+dx*dx<=9: w=1.0/(1+dy*dy+dx*dx)
            elif metric=='manhattan' and abs(dy)+abs(dx)<=3: w=1.0
            elif metric=='chebyshev' and max(abs(dy),abs(dx))<=3: w=1.0
            elif metric=='cross' and abs(dy)+abs(dx)==1: w=1.0
            elif metric=='euclid_r1' and dy*dy+dx*dx<=2: w=1.0
            elif metric=='euclid_r2' and dy*dy+dx*dx<=4: w=1.0
            else: continue
            offs.append((dy,dx,w))
    return offs
def apply_kernel(a,metric):
    offs=kernel(metric); out=np.zeros_like(a); tw=0
    for dy,dx,w in offs:
        out+=w*np.roll(a,(dy,dx),(0,1)); tw+=w
    return out/tw
def broadcast(carriers,target,metric,steps=4):
    b=carriers*target
    for _ in range(steps): b=0.5*b+0.5*apply_kernel(b,metric)
    # dose match: scale so mean |b| over carriers region comparable; fixed gain in run
    return b
def run(seed,metric='euclid',schedule='scheduled',f=0.14,repair='none',steps_per=10,final='hybrid'):
    rng=np.random.default_rng(seed)
    # independent substreams
    r_init=np.random.default_rng(seed+1000003); r_car=np.random.default_rng(seed+2000003); r_rep=np.random.default_rng(seed+3000003); r_sched=np.random.default_rng(seed+4000003)
    x=r_init.normal(0,0.1,(N,N))
    carriers=(r_car.random((N,N))<f).astype(float)
    yv,xv=np.mgrid[0:N,0:N]
    if final=='coarse': fin=np.where((xv//6)%2==0,1.,-1.); seqp=[PATS[0],fin,fin,fin]
    elif final=='fine': fin=np.where(xv%2==0,1.,-1.); seqp=[PATS[0],PATS[1],PATS[2],fin]
    else: fin=FINAL; seqp=PATS
    weak=weak_mask(fin)
    beta=np.where(weak,1.1,1.8)
    if repair in ('weak','random'):
        k=int(weak.sum()*0.7)
        if repair=='weak':
            idx=np.argwhere(weak); sel=idx[r_rep.permutation(len(idx))[:k]]
        else:
            idx=np.argwhere(~weak); sel=idx[r_rep.permutation(len(idx))[:k]]
        for yy,xx in sel: beta[yy,xx]=1.8
    if schedule=='scheduled': seq=[0,1,2,3]
    elif schedule=='random_order':
        seq=list(r_sched.permutation(3))+[3]
    elif schedule=='static_final': seq=[3,3,3,3]
    elif schedule=='abrupt': seq=[0,0,0,3]
    elif schedule=='shuffled_target':
        seq=[0,1,2,3]
    else: raise ValueError(schedule)
    for pi in seq:
        target=seqp[pi].copy()
        if schedule=='shuffled_target' and pi!=3:
            target=r_sched.permutation(target.ravel()).reshape(N,N)
        b=broadcast(carriers,target,metric)
        for t in range(steps_per):
            field=1.1*apply_kernel(x,metric)+3.0*b
            x=np.tanh(beta*field)
            x=np.where(carriers>0,target,x)  # carriers pinned to scheduled target
    cryst=float(np.mean((np.sign(x)==fin)&(np.abs(x)>0.5)))
    agree=float(np.mean(np.sign(x)==fin))
    order=float(np.mean(np.abs(x)))
    return dict(cryst=cryst,agree=agree,order=order,weak_frac=float(weak.mean()))
def mean_arm(seeds,**kw):
    rs=[run(s,**kw) for s in seeds]
    return {k:float(np.mean([r[k] for r in rs])) for k in rs[0]}

# --- v0.3.0 competing schedule programs (toy only) ---
FS=[0.05,0.07,0.09,0.11,0.14,0.18]
def run_program(seed,prog,metric='cross',repair='none',shuffled=False):
    seq,dwell,f=prog
    r_init=np.random.default_rng(seed+1000003); r_car=np.random.default_rng(seed+2000003)
    r_rep=np.random.default_rng(seed+3000003); r_sh=np.random.default_rng(seed+4000003)
    x=r_init.normal(0,0.1,(N,N)); carriers=(r_car.random((N,N))<f).astype(float)
    weak=weak_mask(FINAL); beta=np.where(weak,1.1,1.8)
    if repair in ('weak','random'):
        k=int(weak.sum()*0.7)
        idx=np.argwhere(weak if repair=='weak' else ~weak)
        sel=idx[r_rep.permutation(len(idx))[:k]]
        for yy,xx in sel: beta[yy,xx]=1.8
    for pi,steps in zip(seq,dwell):
        target=PATS[pi].copy()
        if shuffled and pi!=3:
            target=r_sh.permutation(target.ravel()).reshape(N,N)
        b=broadcast(carriers,target,metric)
        for _ in range(steps):
            x=np.tanh(beta*(1.1*apply_kernel(x,metric)+3.0*b))
            x=np.where(carriers>0,target,x)
    cryst=float(np.mean((np.sign(x)==FINAL)&(np.abs(x)>0.5)))
    dose=float(f*sum(dwell))
    return dict(cryst=cryst,dose=dose,efficiency=max(0.0,cryst-0.50)/dose)
def program_arm(seeds,prog,**kw):
    rs=[run_program(s,prog,**kw) for s in seeds]
    cryst=float(np.mean([r['cryst'] for r in rs])); dose=rs[0]['dose']
    return dict(cryst=cryst,dose=dose,efficiency=max(0.0,cryst-0.50)/dose)
def _rand_prog(rng):
    return (tuple(rng.permutation(3).tolist()+[3]),
            tuple(rng.integers(2,9,4).tolist()),FS[int(rng.integers(len(FS)))])
def _mutate(p,rng,rate):
    seq,dwell,f=list(p[0]),list(p[1]),p[2]
    if rng.random()<rate:
        i,j=rng.choice(3,2,replace=False); seq[i],seq[j]=seq[j],seq[i]
    for i in range(4):
        if rng.random()<rate: dwell[i]=int(np.clip(dwell[i]+rng.integers(-3,4),2,12))
    if rng.random()<rate:
        i=FS.index(f); f=FS[int(np.clip(i+rng.integers(-1,2),0,len(FS)-1))]
    return (tuple(seq),tuple(dwell),f)
def _crossover(a,b,rng):
    seq=a[0] if rng.random()<0.5 else b[0]
    dwell=tuple(a[1][i] if rng.random()<0.5 else b[1][i] for i in range(4))
    return (seq,dwell,a[2] if rng.random()<0.5 else b[2])
def evolve_schedules(base,preserve=False,popn=24,gens=8):
    rng=np.random.default_rng(base)
    pop=[_rand_prog(rng) for _ in range(popn)]
    def validate(population):
        seeds=[base+2000+i for i in range(16)]
        fit=np.array([program_arm(seeds,p)['efficiency'] for p in population])
        return population[int(np.argmax(fit))]
    gen0_best=validate(pop)
    history=[dict(gen=0,**population_snapshot(pop))]
    for g in range(gens):
        seeds=[base+1000+g*100+i for i in range(4)]
        fit=np.array([program_arm(seeds,p)['efficiency'] for p in pop])
        order=np.argsort(-fit)
        new=[pop[order[0]],pop[order[1]]]
        parents=[pop[i] for i in order[:max(2,popn//4)]] if not preserve else pop
        pfit=fit[order[:max(2,popn//4)]] if not preserve else fit
        while len(new)<popn:
            def tourney():
                idx=rng.choice(len(parents),min(3,len(parents)),replace=False)
                return parents[idx[int(np.argmax(pfit[idx]))]]
            child=_mutate(_crossover(tourney(),tourney(),rng),rng,0.45 if preserve else 0.25)
            if preserve and child in new and rng.random()<0.9:
                child=_mutate(child,rng,0.8)
            new.append(child)
        pop=new
        history.append(dict(gen=g+1,**population_snapshot(pop)))
    return dict(champion=validate(pop),gen0_best=gen0_best,
                unique_fraction=len(set(pop))/popn,history=history)

# --- v0.4.0 symmetry tracking (toy only) ---
def _sym_ratio(x,y):
    return float(np.mean(x*y)/max(np.mean(x*x),1e-12))
def pattern_symmetry():
    out=[]
    for p in PATS:
        out.append(dict(refl_corr=float(np.mean(p*np.fliplr(p))),
                        trans2_corr=float(np.mean(p*np.roll(p,2,axis=1))),
                        mean=float(p.mean())))
    return out
def run_tracked(seed,prog,metric='cross',shuffled=False):
    """run_program with per-step symmetry trajectory. Same RNG substreams and
    dynamics as run_program, so cryst/dose/efficiency match exactly."""
    seq,dwell,f=prog
    r_init=np.random.default_rng(seed+1000003); r_car=np.random.default_rng(seed+2000003)
    r_sh=np.random.default_rng(seed+4000003)
    x=r_init.normal(0,0.1,(N,N)); carriers=(r_car.random((N,N))<f).astype(float)
    weak=weak_mask(FINAL); beta=np.where(weak,1.1,1.8)
    traj=[]
    def snap(stage):
        traj.append(dict(stage=int(stage),order=float(np.mean(np.abs(x))),
            overlap=float(np.mean(x*FINAL)),refl=_sym_ratio(x,np.fliplr(x)),
            trans2=_sym_ratio(x,np.roll(x,2,axis=1)),
            lr_asym=float(abs(x[:,:N//2].mean()-x[:,N//2:].mean()))))
    snap(-1)
    for pi,steps in zip(seq,dwell):
        target=PATS[pi].copy()
        if shuffled and pi!=3:
            target=r_sh.permutation(target.ravel()).reshape(N,N)
        b=broadcast(carriers,target,metric)
        for _ in range(steps):
            x=np.tanh(beta*(1.1*apply_kernel(x,metric)+3.0*b))
            x=np.where(carriers>0,target,x); snap(pi)
    cryst=float(np.mean((np.sign(x)==FINAL)&(np.abs(x)>0.5)))
    dose=float(f*sum(dwell))
    # snapshot index at end of intermediate stages: init snap 0 + dwell[:3] steps
    inter_end=sum(dwell[:3])
    return dict(cryst=cryst,dose=dose,efficiency=max(0.0,cryst-0.50)/dose,
        traj=traj,inter_end=inter_end,
        carrier_asym=float(abs(carriers[:,:N//2].mean()-carriers[:,N//2:].mean())),
        carrier_frac=float(carriers.mean()),
        carrier_refl=float(np.mean(carriers*np.fliplr(carriers))))
def tracked_arm(seeds,prog,**kw):
    rs=[run_tracked(s,prog,**kw) for s in seeds]
    cryst=float(np.mean([r['cryst'] for r in rs])); dose=rs[0]['dose']
    n=len(rs[0]['traj'])
    traj=[{k:float(np.mean([r['traj'][j][k] for r in rs])) for k in
           ('order','overlap','refl','trans2','lr_asym')} for j in range(n)]
    return dict(cryst=cryst,dose=dose,efficiency=max(0.0,cryst-0.50)/dose,
        traj=traj,inter_end=rs[0]['inter_end'],
        carrier_asym=[r['carrier_asym'] for r in rs],
        carrier_frac=[r['carrier_frac'] for r in rs],
        cryst_per_seed=[r['cryst'] for r in rs])
def population_snapshot(pop):
    orders={}
    for p in pop: orders[p[0]]=orders.get(p[0],0)+1
    return dict(mean_early_dwell=float(np.mean([sum(p[1][:3]) for p in pop])),
        mean_final_dwell=float(np.mean([p[1][3] for p in pop])),
        mean_f=float(np.mean([p[2] for p in pop])),
        unique_fraction=len(set(pop))/len(pop),
        mean_dwell_symmetry=float(np.mean(
            [1-np.std(p[1])/np.mean(p[1]) for p in pop])),
        modal_order_share=max(orders.values())/len(pop))

# --- v0.6.0 stress tests (toy only) ---
def run_stress(seed,prog,metric='cross',shuffled=False,transform=None,
               reflect_world=False,reflect_intermediates=False):
    """transform: None|'fliplr'|'transpose' applied to all patterns+final.
    reflect_world also reflects init+carriers (exact equivariance check).
    reflect_intermediates: fliplr intermediate targets only, final unchanged."""
    seq,dwell,f=prog
    pats=[p.copy() for p in PATS]; fin=FINAL.copy()
    if transform=='fliplr': pats=[np.fliplr(p) for p in pats]; fin=np.fliplr(fin)
    elif transform=='transpose': pats=[p.T.copy() for p in pats]; fin=fin.T.copy()
    r_init=np.random.default_rng(seed+1000003); r_car=np.random.default_rng(seed+2000003)
    r_sh=np.random.default_rng(seed+4000003)
    x=r_init.normal(0,0.1,(N,N)); carriers=(r_car.random((N,N))<f).astype(float)
    if reflect_world: x=np.fliplr(x); carriers=np.fliplr(carriers)
    weak=weak_mask(fin); beta=np.where(weak,1.1,1.8)
    for pi,steps in zip(seq,dwell):
        target=pats[pi].copy()
        if reflect_intermediates and pi!=3: target=np.fliplr(target)
        if shuffled and pi!=3:
            target=r_sh.permutation(target.ravel()).reshape(N,N)
        b=broadcast(carriers,target,metric)
        for _ in range(steps):
            x=np.tanh(beta*(1.1*apply_kernel(x,metric)+3.0*b))
            x=np.where(carriers>0,target,x)
    cryst=float(np.mean((np.sign(x)==fin)&(np.abs(x)>0.5)))
    dose=float(f*sum(dwell))
    return dict(cryst=cryst,dose=dose,efficiency=max(0.0,cryst-0.50)/dose)
def stress_arm(seeds,prog,**kw):
    rs=[run_stress(s,prog,**kw) for s in seeds]
    cryst=float(np.mean([r['cryst'] for r in rs])); dose=rs[0]['dose']
    return dict(cryst=cryst,dose=dose,efficiency=max(0.0,cryst-0.50)/dose,
                cryst_per_seed=[r['cryst'] for r in rs])

# --- v0.7.0 crystallize event / fecundity confirmation (toy only) ---
EVENT_THETA=0.55
def crystallize_event(traj,theta=EVENT_THETA):
    """Sustained crossing: cryst(t)>=theta and cryst(t+1)>=theta.
    Returns (event_bool, latency_t_1based_or_None)."""
    for i in range(len(traj)-1):
        if traj[i]>=theta and traj[i+1]>=theta:
            return True,i+1
    return False,None
def run_event(seed,prog,metric='cross',shuffled=False):
    """run_program dynamics + per-step cryst trajectory + event metrics.
    Same RNG substreams as run_program, so final cryst matches exactly."""
    seq,dwell,f=prog
    r_init=np.random.default_rng(seed+1000003); r_car=np.random.default_rng(seed+2000003)
    r_sh=np.random.default_rng(seed+4000003)
    x=r_init.normal(0,0.1,(N,N)); carriers=(r_car.random((N,N))<f).astype(float)
    weak=weak_mask(FINAL); beta=np.where(weak,1.1,1.8); traj=[]
    for pi,steps in zip(seq,dwell):
        target=PATS[pi].copy()
        if shuffled and pi!=3:
            target=r_sh.permutation(target.ravel()).reshape(N,N)
        b=broadcast(carriers,target,metric)
        for _ in range(steps):
            x=np.tanh(beta*(1.1*apply_kernel(x,metric)+3.0*b))
            x=np.where(carriers>0,target,x)
            traj.append(float(np.mean((np.sign(x)==FINAL)&(np.abs(x)>0.5))))
    cryst=traj[-1]; dose=float(f*sum(dwell)); T=sum(dwell)
    event,lat=crystallize_event(traj)
    base=max(0.0,cryst-0.50)/dose if dose>0 else 0.0
    return dict(cryst=cryst,dose=dose,traj=traj,event=bool(event),
        latency=lat,censored_latency=float(lat if event else T+5),
        confirmed_efficiency=float(base if event else 0.0),
        unconfirmed_efficiency=float(base))
def event_arm(seeds,prog,**kw):
    rs=[run_event(s,prog,**kw) for s in seeds]
    conf=[r['cryst'] for r in rs if r['event']]
    unconf=[r['cryst'] for r in rs if not r['event']]
    return dict(cryst=float(np.mean([r['cryst'] for r in rs])),
        dose=rs[0]['dose'],
        event_rate=float(np.mean([r['event'] for r in rs])),
        censored_latency=float(np.mean([r['censored_latency'] for r in rs])),
        confirmed_efficiency=float(np.mean([r['confirmed_efficiency'] for r in rs])),
        unconfirmed_efficiency=float(np.mean([r['unconfirmed_efficiency'] for r in rs])),
        confirmed_final=conf,unconfirmed_final=unconf)

# --- v0.9.0 event boundary stress (toy only) ---
def event_metrics(traj,theta=EVENT_THETA,dur=2):
    """First run of dur consecutive cryst>=theta; dip/re-entry after event."""
    run=0; start=None
    for i,v in enumerate(traj):
        run=run+1 if v>=theta else 0
        if run>=dur:
            start=i-dur+1; break
    if start is None:
        return dict(event=False,latency=None,dip=False,reentry=False,
                    final=float(traj[-1]) if traj else 0.0)
    after=traj[start+dur:]
    dip=any(v<theta for v in after)
    reentry=False; seen_dip=False
    for v in after:
        if v<theta: seen_dip=True
        elif seen_dip and v>=theta: reentry=True
    return dict(event=True,latency=start+1,dip=bool(dip),reentry=bool(reentry),
                final=float(traj[-1]))

# --- v0.11.0 decay / ratchet-vs-artifact (toy only) ---
def run_decay(seed,prog,shock='control',metric='cross',extra=10):
    """Champion dynamics, then continue extra final-target steps under shock.
    shock: control|flip30|noise1|common_mode|carrier_removal.
    Same RNG substreams as run_event for the pre-shock phase."""
    seq,dwell,f=prog
    r_init=np.random.default_rng(seed+1000003); r_car=np.random.default_rng(seed+2000003)
    r_shock=np.random.default_rng(seed+5000003)
    x=r_init.normal(0,0.1,(N,N)); carriers=(r_car.random((N,N))<f).astype(float)
    weak=weak_mask(FINAL); beta=np.where(weak,1.1,1.8); traj=[]
    def cryst_of(xx):
        return float(np.mean((np.sign(xx)==FINAL)&(np.abs(xx)>0.5)))
    for pi,steps in zip(seq,dwell):
        target=PATS[pi].copy(); b=broadcast(carriers,target,metric)
        for _ in range(steps):
            x=np.tanh(beta*(1.1*apply_kernel(x,metric)+3.0*b))
            x=np.where(carriers>0,target,x); traj.append(cryst_of(x))
    pre_event,_=crystallize_event(traj); pre_cryst=traj[-1]
    if shock=='flip30':
        mask=(r_shock.random((N,N))<0.30)&(carriers==0); x=np.where(mask,-x,x)
    elif shock=='noise1':
        x=x+r_shock.normal(0,1.0,(N,N))
    post=[]
    b=broadcast(carriers,FINAL,metric)
    for t in range(extra):
        if shock=='carrier_removal':
            x=np.tanh(beta*(1.1*apply_kernel(x,metric)))
        elif shock=='common_mode' and t<5:
            x=np.tanh(beta*(1.1*apply_kernel(x,metric)+3.0*b-2.0*FINAL))
            x=np.where(carriers>0,FINAL,x)
        else:
            x=np.tanh(beta*(1.1*apply_kernel(x,metric)+3.0*b))
            x=np.where(carriers>0,FINAL,x)
        post.append(cryst_of(x))
    return dict(pre_event=bool(pre_event),pre_cryst=float(pre_cryst),
        traj=traj,post=post,final=float(post[-1]),
        dip=bool(any(v<EVENT_THETA for v in post)),
        recovered=bool(post[-1]>=EVENT_THETA))

# --- v0.13.0 recovery distribution audit (toy only) ---
def _gmm_bic(x,k):
    """Deterministic EM Gaussian mixture BIC (1D). Init means at quantiles."""
    x=np.asarray(x,float); n=len(x)
    if k==1:
        mu,sd=float(x.mean()),float(x.std(ddof=0)) or 1e-9
        ll=float(np.sum(-0.5*np.log(2*np.pi*sd**2)-((x-mu)**2)/(2*sd**2)))
        return -2*ll+2*np.log(n)
    mu=np.quantile(x,[0.25,0.75]).astype(float); sd=np.array([x.std()]*2)+1e-6
    w=np.array([0.5,0.5])
    for _ in range(300):
        dens=np.stack([w[j]*np.exp(-((x-mu[j])**2)/(2*sd[j]**2))/(sd[j]*np.sqrt(2*np.pi))
                       for j in range(2)])
        resp=dens/np.maximum(dens.sum(axis=0),1e-300); nk=resp.sum(axis=1)
        w=nk/n; mu=(resp*x).sum(axis=1)/nk
        sd=np.sqrt((resp*(x-mu[:,None])**2).sum(axis=1)/nk)+1e-9
    dens=np.stack([w[j]*np.exp(-((x-mu[j])**2)/(2*sd[j]**2))/(sd[j]*np.sqrt(2*np.pi))
                   for j in range(2)])
    ll=float(np.sum(np.log(np.maximum(dens.sum(axis=0),1e-300))))
    return -2*ll+5*np.log(n)
def distribution_stats(x):
    x=np.asarray(x,float); mu,sd=float(x.mean()),float(x.std(ddof=1))
    z=(x-mu)/(x.std(ddof=0) or 1e-9); skew=float(np.mean(z**3)); kurt=float(np.mean(z**4))
    bins=[0,0.40,0.45,0.50,0.525,0.55,0.575,0.60,1.0]
    hist,_=np.histogram(x,bins=bins)
    qs=[5,10,25,50,75,90,95]
    return dict(n=int(len(x)),mean=mu,sd=sd,
        quantiles={str(q):float(np.percentile(x,q)) for q in qs},
        iqr=float(np.percentile(x,75)-np.percentile(x,25)),
        skew=skew,kurtosis=kurt,bimodality_coefficient=float((skew**2+1)/kurt),
        hist_bins=bins,hist_counts=[int(c) for c in hist],
        hist_frac=[float(c/len(x)) for c in hist],
        bic_1comp=float(_gmm_bic(x,1)),bic_2comp=float(_gmm_bic(x,2)))
