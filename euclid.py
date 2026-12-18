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
