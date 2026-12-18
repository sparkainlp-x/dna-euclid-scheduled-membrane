# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from euclid import run, kernel, WEAK
def test_kernel_sizes():
    assert len(kernel('cross'))==4
    assert len(kernel('euclid'))>len(kernel('euclid_r1'))
def test_weak_fraction():
    assert 0.3<WEAK.mean()<0.6
def test_deterministic():
    assert run(7)==run(7)
def test_range():
    r=run(8); assert 0<=r['cryst']<=1
def test_carriers_help():
    assert run(9,f=0.22)['cryst']>=run(9,f=0)['cryst']-0.05
from euclid import run_program, program_arm, evolve_schedules
def test_program_efficiency():
    r=run_program(11,((0,1,2,3),(2,2,2,4),0.18))
    assert r['dose']==0.18*10 and r['efficiency']>=0
def test_program_deterministic():
    p=((0,2,1,3),(2,2,2,4),0.18); assert run_program(12,p)==run_program(12,p)
def test_evolve_small():
    out=evolve_schedules(999000,popn=8,gens=2)
    assert out['champion'][0][-1]==3 and 0<out['unique_fraction']<=1
from euclid import run_tracked, pattern_symmetry, population_snapshot
def test_tracked_matches_program():
    p=((0,2,1,3),(2,2,2,4),0.18)
    a=run_program(13,p); b=run_tracked(13,p)
    assert a['cryst']==b['cryst'] and a['efficiency']==b['efficiency']
    assert len(b['traj'])==1+sum(p[1]) and b['inter_end']==sum(p[1][:3])
def test_pattern_symmetry():
    ps=pattern_symmetry()
    assert all(abs(ps[i]['refl_corr']+1)<1e-9 for i in range(3))
    assert abs(ps[3]['refl_corr'])<=0.05
def test_history_tracked():
    out=evolve_schedules(999000,popn=8,gens=2)
    assert len(out['history'])==3 and out['history'][0]['gen']==0
    assert 0<out['history'][-1]['unique_fraction']<=1
from euclid import run_stress
def test_stress_reflection_exact():
    p=((0,1,2,3),(2,2,2,4),0.18)
    a=run_stress(21,p); b=run_stress(21,p,transform='fliplr',reflect_world=True)
    assert abs(a['cryst']-b['cryst'])<=1e-12
def test_stress_drop_program():
    r=run_stress(22,((3,),(10,),0.18)); assert 0<=r['cryst']<=1 and abs(r['dose']-1.8)<1e-9
from euclid import run_event, crystallize_event
def test_event_definition():
    assert crystallize_event([0.4,0.56,0.57,0.6])==(True,2)
    assert crystallize_event([0.56,0.4,0.57])==(False,None)
    assert crystallize_event([0.9])==(False,None)
def test_event_matches_program():
    p=((0,1,2,3),(2,2,2,4),0.18)
    a=run_program(31,p); b=run_event(31,p)
    assert a['cryst']==b['cryst'] and len(b['traj'])==sum(p[1])
    assert b['confirmed_efficiency']<=b['unconfirmed_efficiency']+1e-12
    assert (b['confirmed_efficiency']>0)==(b['event'] and b['cryst']>0.5)
from euclid import event_metrics
def test_event_metrics_duration_reentry():
    assert event_metrics([0.56,0.57,0.4,0.6],dur=2)['dip'] is True
    assert event_metrics([0.56,0.57,0.4,0.6],dur=2)['reentry'] is True
    assert event_metrics([0.56,0.4,0.57],dur=2)['event'] is False
    assert event_metrics([0.6,0.6,0.6],dur=3)['latency']==1
    assert event_metrics([0.6,0.6],dur=5)['event'] is False
from euclid import run_decay
def test_decay_control_and_shock():
    p=((0,1,2,3),(2,2,2,4),0.18)
    c=run_decay(41,p,'control'); s=run_decay(41,p,'common_mode')
    assert len(c['post'])==10 and c['pre_cryst']==run_event(41,p)['cryst']
    assert 0<=s['final']<=1 and s['dip'] in (True,False)
from euclid import distribution_stats
def test_distribution_stats_unimodal_vs_bimodal():
    import numpy as np
    rng=np.random.default_rng(7)
    uni=distribution_stats(rng.normal(0.52,0.03,400))
    bi=distribution_stats(np.concatenate([rng.normal(0.40,0.02,200),
                                          rng.normal(0.64,0.02,200)]))
    assert uni['bimodality_coefficient']<bi['bimodality_coefficient']
    assert bi['bic_2comp']<bi['bic_1comp']-10
    assert sum(uni['hist_counts'])==400 and uni['iqr']>0
