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
